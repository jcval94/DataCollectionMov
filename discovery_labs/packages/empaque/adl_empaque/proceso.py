"""Encadena los pasos. Cada paso deja un archivo; `seguir` mira qué falta y hace todo lo que no necesita criterio."""
import base64
import json
import shutil
import zlib
from pathlib import Path

from . import VERSION, pedidos, rondas, votacion
from .comun import RAIZ, ErrorEmpaque, aplanar, canonico, escribir_json, huella, leer_json
from .entrada import abrir
from .reglas import elegir, revisar, revisar_angulos, titulos_reales

RUBRICA = {"claridad": 25, "curiosidad": 25, "complementariedad": 20, "legibilidad": 20, "voz": 10}
VETOS = ("falsedad", "derechos", "promesa", "ilegible")
META, LECTURAS, ENTIENDEN = 80, 4, 3
INTENTOS = 2


def _revisar_ronda(carpeta, corpus):
    """Segunda ronda en adelante: opciones nuevas y las que gustaron, sin otra línea base."""
    entrada, g = abrir(carpeta)
    propuestas, arrastre = leer_json(carpeta / "propuestas.json"), leer_json(carpeta / "arrastre.json")
    pares = propuestas["pares"]
    por_par, generales = rondas.revisar_pares(pares, arrastre)
    filas = revisar(entrada, g, pares, titulos_reales(corpus) if corpus else [])
    for f in filas:
        f["errores"] += por_par.get(f["id"], [])
    linaje = {v["id"]: v["origen"] for v in arrastre["votados"]}
    grupo = {p["id"]: linaje.get(p.get("viene_de"), "sistema") for p in pares}
    errores = generales + [f"{f['id']}: {e}" for f in filas for e in f["errores"]]
    escribir = {"entrada_sha256": entrada["sha256"], "ronda": arrastre["ronda"], "autores": {"sistema": propuestas.get("autor")}, "angulos": generales,
                **{o: [f for f in filas if grupo[f["id"]] == o] for o in ("sistema", "base")},
                "elegidos": None if errores else {o: [p for p in pares if grupo[p["id"]] == o] for o in ("sistema", "base")}}
    escribir_json(carpeta / "revision.json", escribir)
    return escribir, errores


def revisar_titulos(carpeta, corpus=None):
    """Aplica las reglas a los dos grupos y escribe revision.json. Devuelve (revision, errores que hay que corregir)."""
    carpeta = Path(carpeta)
    if (carpeta / "arrastre.json").is_file():
        return _revisar_ronda(carpeta, corpus)
    entrada, g = abrir(carpeta)
    sistema, base = leer_json(carpeta / "propuestas.json"), leer_json(carpeta / "base.json")
    reales = titulos_reales(corpus) if corpus else []
    f_base = revisar(entrada, g, base["pares"], reales)
    escribir = {"entrada_sha256": entrada["sha256"], "comparados_con": len(reales) or None,
                "autores": {"sistema": sistema.get("autor"), "base": base.get("autor")}, "base": f_base}
    errores = revisar_angulos(sistema["pares"])
    try:
        elegidos_base = elegir(base["pares"], f_base, 2)
    except ErrorEmpaque as error:
        raise ErrorEmpaque(f"línea base: {error}") from error
    f_sistema = revisar(entrada, g, sistema["pares"], reales, contra=elegidos_base)
    errores += [f"{f['id']}: {e}" for f in f_sistema for e in f["errores"]]
    escribir["sistema"], escribir["angulos"] = f_sistema, revisar_angulos(sistema["pares"])
    try:
        if escribir["angulos"]:
            raise ErrorEmpaque("los seis ángulos no son distintos entre sí")
        escribir["elegidos"] = {"sistema": elegir(sistema["pares"], f_sistema, 3), "base": elegidos_base}
    except ErrorEmpaque as error:
        errores.append(str(error))
        escribir["elegidos"] = None
    escribir_json(carpeta / "revision.json", escribir)
    return escribir, errores


def _con_modelo(carpeta, comando, nombre, pedido, destino, corregir=None):
    """Pide, guarda y, si hay cómo comprobarlo, devuelve los errores al modelo hasta INTENTOS veces."""
    respuesta = pedidos.llamar(comando, pedido, carpeta, nombre)
    escribir_json(carpeta / destino, respuesta)
    for i in range(INTENTOS):
        errores = corregir() if corregir else []
        if not errores:
            break
        respuesta = pedidos.llamar(comando, pedidos.pedido_correccion(pedido, respuesta, errores), carpeta, f"{nombre}_correccion{i + 1}")
        escribir_json(carpeta / destino, respuesta)


def _titulos(carpeta, modelo, corpus):
    def corregir():
        revision, errores = revisar_titulos(carpeta, corpus)
        return [] if revision["elegidos"] else errores  # con tres pares buenos no hace falta otra llamada

    entrada, g = abrir(carpeta)
    faltan, gustos = [], rondas.en_palabras(rondas.cargar(entrada))
    if (carpeta / "arrastre.json").is_file():
        arrastre = leer_json(carpeta / "arrastre.json")
        pasos = [("ronda", "propuestas.json", lambda e, g: pedidos.pedido_ronda(e, g, arrastre, gustos))]
    else:  # la línea base se pide sin lo aprendido
        pasos = [("base", "base.json", pedidos.pedido_base), ("titulos", "propuestas.json", lambda e, g: pedidos.pedido_titulos(e, g, gustos))]
    for nombre, destino, pedido in pasos:
        if (carpeta / destino).is_file():
            continue
        p = pedido(entrada, g)
        if modelo:
            _con_modelo(carpeta, modelo, nombre, p, destino,
                        corregir if nombre != "base" else None)
        else:
            faltan.append((pedidos.guardar(carpeta, nombre, p), destino))
    return faltan


def _bocetos(carpeta, modelo):
    from . import dibujo
    entrada, _ = abrir(carpeta)
    elegidos = leer_json(carpeta / "revision.json")["elegidos"]
    p = pedidos.pedido_bocetos(entrada, elegidos["sistema"] + elegidos["base"], dibujo.catalogo(), rondas.en_palabras(rondas.cargar(entrada)))
    if not modelo:
        return pedidos.guardar(carpeta, "bocetos", p)
    _con_modelo(carpeta, modelo, "bocetos", p, "bocetos.json", lambda: _errores(dibujo.bocetar(carpeta)))


def _errores(dibujadas):
    return [f"{p['id']}: {e}" for p in dibujadas["piezas"] for e in p["errores"]] + dibujadas["errores"]


def _fichas(carpeta, modelo):
    from . import dibujo
    entrada, g = abrir(carpeta)
    par = leer_json(carpeta / "eleccion_titulos.json")["par"]
    boceto = leer_json(carpeta / "bocetos.json")["piezas"].get(par["id"])
    p = pedidos.pedido_fichas(entrada, g, par, dibujo.catalogo(), boceto, rondas.en_palabras(rondas.cargar(entrada)))
    if not modelo:
        return pedidos.guardar(carpeta, "fichas", p)
    _con_modelo(carpeta, modelo, "fichas", p, "fichas.json",
                lambda: _errores(dibujo.dibujar(carpeta)))


def _apartar_revision_vieja(carpeta):
    """Si las fichas cambiaron después de calificarlas, esas lecturas ya no valen: se guardan aparte y se piden otras."""
    aparto = False
    for nombre in ("lecturas", "rubrica"):
        ruta = carpeta / f"{nombre}.json"
        if ruta.is_file() and ruta.stat().st_mtime < (carpeta / "fichas.json").stat().st_mtime:
            ruta.replace(carpeta / f"{nombre}_anterior.json")
            aparto = True
    return aparto


def _revision_ajena(carpeta, modelo):
    """Cuatro lecturas y una rúbrica, cada una en su propia llamada: quien lee no sabe quién dibujó."""
    entrada, _ = abrir(carpeta)
    par = leer_json(carpeta / "eleccion_titulos.json")["par"]
    piezas = leer_json(carpeta / "piezas/piezas.json")["piezas"]
    vistas = [{"id": p["id"], "jpg": str((carpeta / "piezas" / p["jpg"]).resolve()), "mini": str((carpeta / "piezas" / p["mini"]).resolve())} for p in piezas]
    faltan = []
    if not (carpeta / "lecturas.json").is_file():
        lectura = [pedidos.pedido_lectura(par["titulo"], vistas[i % len(vistas)]["jpg"]) for i in range(LECTURAS)]
        if modelo:
            filas = [{**pedidos.llamar(modelo, p, carpeta, f"lectura{i + 1}"), "lector": f"modelo {i + 1}", "tipo": "ia",
                      "pieza": vistas[i % len(vistas)]["id"]} for i, p in enumerate(lectura)]
            juicio = pedidos.llamar(modelo, pedidos.pedido_juicio(par, filas), carpeta, "juicio")["entendio"]
            if len(juicio) != len(filas):
                raise ErrorEmpaque("el juicio de las lecturas no trae una respuesta por lector")
            filas = [{**f, "entendio": bool(j)} for f, j in zip(filas, juicio)]
            escribir_json(carpeta / "lecturas.json", filas)
        else:
            faltan += [pedidos.guardar(carpeta, f"lectura{i + 1}", p) for i, p in enumerate(lectura)]
    if not (carpeta / "rubrica.json").is_file():
        p = pedidos.pedido_rubrica(entrada, par, vistas)
        if modelo:
            escribir_json(carpeta / "rubrica.json", pedidos.llamar(modelo, p, carpeta, "rubrica"))
        else:
            faltan.append(pedidos.guardar(carpeta, "rubrica", p))
    return faltan


def puntuar(carpeta):
    """Suma la rúbrica. Un veto deja la pieza fuera aunque tenga buena nota."""
    r = leer_json(Path(carpeta) / "rubrica.json")
    if r.get("revisor") and r.get("revisor") == r.get("autor"):
        raise ErrorEmpaque("quien revisa no puede ser quien dibujó")
    salida = {}
    for pid, p in r["piezas"].items():
        raros = [v for v in p.get("vetos", []) if v.split(":")[0].strip() not in VETOS]
        if raros:
            raise ErrorEmpaque(f"{pid}: veto que no conozco: {raros[0]}. Usa {', '.join(VETOS)}")
        for c, tope in RUBRICA.items():
            if not isinstance(p.get(c), (int, float)) or not 0 <= p[c] <= tope:
                raise ErrorEmpaque(f"{pid}: «{c}» va de 0 a {tope}")
        salida[pid] = {"total": sum(p[c] for c in RUBRICA), "vetos": p.get("vetos", []), "razon": p.get("razon")}
    return {"revisor": r.get("revisor"), "tipo": r.get("tipo"), "piezas": salida}


def seguir(carpeta, modelo=None, corpus=None):
    """Avanza todo lo posible. Devuelve (hechos, siguiente) donde siguiente = {quien, que, archivos}."""
    carpeta, hechos = Path(carpeta), []
    entrada, _ = abrir(carpeta)

    def existe(nombre):
        return (carpeta / nombre).is_file()

    def toca(quien, que, archivos=()):
        return hechos, {"quien": quien, "que": que, "archivos": [str(a) for a in archivos]}

    def pagina(ronda):
        return [r for r in [carpeta / f"votacion_{ronda}/index.html"] if r.is_file()]

    if not (existe("propuestas.json") and (existe("base.json") or existe("arrastre.json"))):
        faltan = _titulos(carpeta, modelo, corpus)
        if faltan:
            return toca("modelo", "contestar los pedidos y guardar " + ", ".join(d for _, d in faltan), [r for r, _ in faltan])
        hechos.append("títulos y línea base pedidos al modelo")
    if not existe("votos_titulos.json"):
        from . import dibujo

        def fecha(nombre):
            return (carpeta / nombre).stat().st_mtime if existe(nombre) else 0

        if not existe("clave_titulos.json") or max(fecha("propuestas.json"), fecha("bocetos.json")) > fecha("clave_titulos.json"):
            revision, errores = revisar_titulos(carpeta, corpus)
            if not revision["elegidos"]:
                return toca("modelo", "corregir propuestas.json: " + " · ".join(errores[:8]), [carpeta / "revision.json"])
            hechos.append(f"reglas aplicadas; {sum(len(x) for x in revision['elegidos'].values())} pares van a votación")
            if not existe("bocetos.json"):
                pedido = _bocetos(carpeta, modelo)
                if pedido:
                    return toca("modelo", "dibujar una miniatura por opción y guardar bocetos.json", [pedido])
            malas = _errores(dibujo.bocetar(carpeta))
            if malas:
                return toca("modelo", "corregir bocetos.json: " + " · ".join(malas[:8]), [carpeta / "bocetos/bocetos.json"])
            hechos.append("una miniatura dibujada y medida por opción")
            votacion.armar([carpeta], "titulos", carpeta / "votacion_titulos", rehacer=True)
            hechos.append("votación de título e imagen armada")
        return toca("JC", "votar título e imagen juntos; publica la página y guarda sus respuestas en votos_titulos.json", pagina("titulos"))
    if not existe("eleccion_titulos.json"):
        try:
            r = votacion.abrir_votos(carpeta, "titulos")
        except votacion.SinEleccion as error:
            return toca("modelo", f"{error}. Corre `aprender {carpeta}` y `ronda {carpeta}` para armar otras opciones", [carpeta / "votos_titulos.json"])
        if r["gana"] == "ninguna":
            return toca("modelo", f"JC no eligió ninguno: corre `aprender {carpeta}` y `ronda {carpeta}`, y propón otros", [carpeta / "votos_titulos.json"])
        grupos = leer_json(carpeta / "revision.json")["elegidos"]
        r["par"] = next(p for p in grupos[r["elegida"]["origen"]] if p["id"] == r["elegida"]["id"])
        escribir_json(carpeta / "eleccion_titulos.json", r)
        hechos.append(f"clave abierta: {'el único sí de JC es' if r['deducida'] else 'JC eligió'} «{r['par']['titulo']}» ({'línea base' if r['gana'] == 'base' else 'sistema nuevo'})")
    if not existe("fichas.json"):
        pedido = _fichas(carpeta, modelo)
        if pedido:
            return toca("modelo", "diseñar las composiciones y guardar fichas.json", [pedido])
        hechos.append("composiciones pedidas al modelo")
    if not existe("votos_miniaturas.json"):
        from . import dibujo
        piezas = dibujo.dibujar(carpeta)
        malas = _errores(piezas)
        hechos.append(f"{len(piezas['piezas'])} miniaturas dibujadas y medidas")
        if malas:
            return toca("modelo", "corregir fichas.json: " + " · ".join(malas[:8]), [carpeta / "piezas/piezas.json"])
        if _apartar_revision_vieja(carpeta):
            hechos.append("las fichas cambiaron: las lecturas y la rúbrica anteriores se apartaron")
        faltan = _revision_ajena(carpeta, modelo)
        if faltan:
            return toca("lectores", "leer y calificar sin haber hecho las piezas; guarda lecturas.json y rubrica.json", faltan)
        puntuar(carpeta)
        if not existe("clave_miniaturas.json") or (carpeta / "clave_miniaturas.json").stat().st_mtime < (carpeta / "fichas.json").stat().st_mtime:
            votacion.armar([carpeta], "miniaturas", carpeta / "votacion_miniaturas", rehacer=True)
            hechos.append("votación de miniaturas armada")
        return toca("JC", "votar las miniaturas; publica la página y guarda sus respuestas en votos_miniaturas.json", pagina("miniaturas"))
    r = votacion.abrir_votos(carpeta, "miniaturas")
    escribir_json(carpeta / "eleccion_miniaturas.json", r)
    (carpeta / "informe.md").write_text(informe(carpeta), "utf-8")
    hechos.append("informe escrito")
    return toca("nadie", f"terminado; sube los resultados con `entregar {carpeta}`", [carpeta / "informe.md"])


def criterios(carpeta):
    """Los criterios de listo que se pueden comprobar con archivos. None = todavía no hay con qué."""
    carpeta = Path(carpeta)

    def dato(nombre):
        return leer_json(carpeta / nombre) if (carpeta / nombre).is_file() else None

    t, m, lecturas = dato("eleccion_titulos.json"), dato("eleccion_miniaturas.json"), dato("lecturas.json")
    notas = puntuar(carpeta)["piezas"] if (carpeta / "rubrica.json").is_file() else None
    elegida = notas.get(m["elegida"]["id"]) if notas and m and m["elegida"] else None
    leyeron = [x for x in lecturas or [] if x.get("entendio") is not None]
    return {
        "JC prefiere un par del sistema nuevo": None if not t else t["gana"] == "sistema",
        "La pieza elegida no tiene vetos": None if not elegida else not elegida["vetos"],
        f"La pieza elegida llega a {META} de 100": None if not elegida else elegida["total"] >= META,
        f"{ENTIENDEN} de {LECTURAS} lecturas entienden la promesa":
            None if len(leyeron) < LECTURAS else sum(bool(x["entendio"]) for x in leyeron) >= ENTIENDEN,
    }


def informe(carpeta):
    carpeta = Path(carpeta)
    entrada, _ = abrir(carpeta)
    marcas = {True: "sí", False: "**no**", None: "sin datos"}
    c = criterios(carpeta)
    t = leer_json(carpeta / "eleccion_titulos.json")
    lineas = [f"# Empaque de {entrada['episodio']}", "", f"Guion `{entrada['ruta']}`, SHA-256 `{entrada['sha256']}`. Estado: {entrada['estado']}.",
              "", "| Criterio | Resultado |", "|---|---|", *[f"| {k} | {marcas[v]} |" for k, v in c.items()], "",
              f"**{'Este episodio cumple los cuatro' if all(v is True for v in c.values()) else 'No está listo para producción'}.** Un episodio y un juez no predicen clics.",
              "", "## Título e imagen", "", f"Elegido: «{t['par']['titulo']}», con el texto «{t['par']['texto']}»."
              + (" JC no marcó una final; fue su único «sí»." if t.get("deducida") else ""), ""]
    for ronda in ("titulos", "miniaturas"):
        ruta = carpeta / f"eleccion_{ronda}.json"
        if not ruta.is_file():
            continue
        r = leer_json(ruta)
        lineas += [f"### Votos de {'título e imagen' if ronda == 'titulos' else ronda}", "", f"Huella de la clave: `{r['clave_sha256']}`.", "", "| Pieza | Origen | ¿Clic? | Nota | Motivo |", "|---|---|---|---|---|"]
        lineas += [f"| {v['id']} | {'línea base' if v['origen'] == 'base' else 'sistema'} | {v['clic'] or '—'} | {v['nota'] if v['nota'] is not None else '—'} | "
                   f"{(v['motivo'] or '—').replace('|', '/').replace(chr(10), ' ')} |" for v in r["votos"]] + [""]
    autores = leer_json(carpeta / "revision.json")["autores"]
    lineas += ["## Procedencia", "", f"Paquete empaque {VERSION}."]
    for quien, a in autores.items():
        a = a or {}
        lineas.append(f"- {'Línea base' if quien == 'base' else 'Sistema'}: {a.get('modelo', 'modelo sin declarar')}, "
                      f"{'sesión limpia' if a.get('aislado') else 'sin aislar de la otra versión'}; costo {a.get('costo_usd') if a.get('costo_usd') is not None else 'sin medir'}.")
    lecturas = leer_json(carpeta / "lecturas.json") if (carpeta / "lecturas.json").is_file() else []
    fotos = {f["id"]: f for n in ("bocetos/bocetos.json", "piezas/piezas.json") if (carpeta / n).is_file() for p in leer_json(carpeta / n)["piezas"] for f in p.get("fotos") or []}
    lineas += [f"- Foto {f['id']}: {f['autor']}, {f['licencia']}, {f['pagina']}" for f in fotos.values()]
    if lecturas:
        lineas.append(f"- Lecturas: {sum(x.get('tipo') == 'ia' for x in lecturas)} de IA y {sum(x.get('tipo') == 'persona' for x in lecturas)} de personas.")
    return "\n".join(lineas) + "\n"


RESPALDO = ("entrada.json", "arrastre.json", "propuestas.json", "base.json", "revision.json", "bocetos.json", "clave_titulos.json", "eleccion_titulos.json",
            "fichas.json", "lecturas.json", "rubrica.json", "clave_miniaturas.json", "registro.json")


def respaldar(carpeta):
    """Lo que haría falta para seguir en otro equipo, comprimido y sin nada legible: la clave no se ve por accidente."""
    carpeta = Path(carpeta)
    entrada, _ = abrir(carpeta)
    archivos = {n: (carpeta / n).read_text("utf-8") for n in RESPALDO if (carpeta / n).is_file()}
    crudo = canonico(archivos).encode("utf-8")
    return {"episodio": entrada["episodio"], "aviso": "Trae la clave: no abrir antes de votar.", "sha256": huella(crudo),
            "datos": base64.b64encode(zlib.compress(crudo, 9)).decode("ascii")}


def recuperar(respaldo, ruta_guion, carpeta):
    """Rehace la carpeta de trabajo. El guion no viaja en el respaldo: se comprueba que sea el mismo."""
    crudo = zlib.decompress(base64.b64decode(respaldo["datos"]))
    if huella(crudo) != respaldo["sha256"]:
        raise ErrorEmpaque("el respaldo está dañado")
    archivos, carpeta = json.loads(crudo), Path(carpeta)
    entrada, guion = json.loads(archivos["entrada.json"]), Path(ruta_guion).read_bytes()
    if huella(guion) != entrada["sha256"]:
        raise ErrorEmpaque("ese guion no es el que se congeló")
    if carpeta.exists() and any(carpeta.iterdir()):
        raise ErrorEmpaque(f"{carpeta} no está vacía")
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / entrada["archivo"]).write_bytes(guion)
    for nombre in RESPALDO:  # en orden, para que las fechas digan qué salió de qué
        if nombre in archivos:
            (carpeta / nombre).write_text(archivos[nombre], "utf-8")
    return sorted(archivos)


PUBLICOS = ("entrada.json", "arrastre.json", "base.json", "propuestas.json", "revision.json", "bocetos.json", "eleccion_titulos.json", "fichas.json", "lecturas.json",
            "rubrica.json", "eleccion_miniaturas.json", "clave_titulos.json", "clave_miniaturas.json", "registro.json", "informe.md")


def contrato_p07(carpeta):
    """El empaque en el sobre que ya usan los demás módulos (contracts.json, tipo packaging). Siempre en borrador: aprobar es de JC."""
    carpeta = Path(carpeta)
    entrada, g = abrir(carpeta)
    par = leer_json(carpeta / "eleccion_titulos.json")["par"]
    elegida = leer_json(carpeta / "eleccion_miniaturas.json")["elegida"]
    escena = next(i for i, e in enumerate(g.escenas, 1) if aplanar(par["linea_pago"]) in aplanar(e.texto))
    ideas = {f"m-{c.lower()}": f for c, f in leer_json(carpeta / "fichas.json")["piezas"].items()}
    return {"schema_version": "1.0.0", "artifact_type": "packaging", "artifact_id": f"{entrada['episodio']}:empaque", "episode_id": entrada["episodio"],
            "owner": "P07", "revision": 1, "status": "draft", "synthetic": entrada["canal"] == "Ejemplo",
            "payload": {"beat_id": f"{entrada['episodio']}:{g.escenas[escena - 1].meta.get('id') or f's{escena}'}",
                        "mode": "early" if entrada["modo"] == "pregunta" else "final", "title": par["titulo"],
                        "thumbnail_concept": f"{par['texto']} | {ideas[elegida['id']]['idea']}" if elegida else par["texto"]}}


def entregar(carpeta, destino=None):
    """Copia al repo lo que ya se puede enseñar, con sus huellas. Nada antes de que JC termine de votar."""
    carpeta = Path(carpeta)
    entrada, _ = abrir(carpeta)
    if not (carpeta / "informe.md").is_file():
        raise ErrorEmpaque("todavía no hay informe: faltan votos. Corre `seguir` para ver qué sigue.")
    destino = Path(destino) if destino else RAIZ / "discovery_labs/packages/empaque/resultados" / entrada["episodio"]
    # El repo es público; una elección no autoriza divulgar los votos ni la clave.
    real = entrada["canal"] != "Ejemplo"
    if real and destino.exists() and any(destino.iterdir()):
        raise ErrorEmpaque("la entrega pública exige un destino vacío; revisa las copias anteriores")
    if real:
        final = leer_json(carpeta / "eleccion_miniaturas.json").get("elegida")
        if not final:
            raise ErrorEmpaque("falta una miniatura elegida; no se exporta una votación incompleta")
    destino.mkdir(parents=True, exist_ok=True)
    copiados = []
    for nombre in (("entrada.json",) if real else PUBLICOS):
        if (carpeta / nombre).is_file():
            shutil.copyfile(carpeta / nombre, destino / nombre)
            copiados.append(nombre)
    if real:
        elegidas = [p for p in leer_json(carpeta / "piezas/piezas.json")["piezas"] if p["id"] == final["id"]]
        if len(elegidas) != 1 or elegidas[0]["errores"] or not elegidas[0]["jpg"]:
            raise ErrorEmpaque("la pieza elegida no tiene un render válido")
        escribir_json(destino / "procedencia.json", {k: elegidas[0][k] for k in ("id", "svg", "jpg", "chica", "mini", "sha256", "fotos")})
        copiados.append("procedencia.json")
    for grupo, prefijo in (("piezas", ""), ("bocetos", "opcion_")):
        for ruta in sorted((carpeta / grupo).glob("*.*")):
            if real and (grupo != "piezas" or ruta.stem not in {final["id"], final["id"] + "_320", final["id"] + "_168"}):
                continue
            if ruta.suffix in (".svg", ".jpg") or grupo == "piezas":
                shutil.copyfile(ruta, destino / f"{prefijo}{ruta.name}")
                copiados.append(f"{prefijo}{ruta.name}")
    escribir_json(destino / "packaging.json", contrato_p07(carpeta))
    copiados.append("packaging.json")
    escribir_json(destino / "huellas.json", {n: huella((destino / n).read_bytes()) for n in sorted(copiados)})
    return destino, copiados
