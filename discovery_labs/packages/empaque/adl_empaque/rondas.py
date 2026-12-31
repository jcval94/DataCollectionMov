"""Lo que JC ya eligió, y la siguiente ronda.

`aprender` pasa los votos de una carpeta a gustos.json: solo rasgos (estilo, foto, motivo, forma), nunca el título. De ahí
salen el reparto de estilos y lo que se le dice al modelo. `nueva` archiva la ronda votada y prepara otra.
"""
import shutil
from pathlib import Path

from .comun import PAQUETE, ErrorEmpaque, escribir_json, leer_json, parecido
from .entrada import abrir
from .votacion import CLIC, leer_votos

GUSTOS = PAQUETE / "gustos.json"
PUNTOS = dict(zip(CLIC, (1, .5, 0)))
FAMILIAS = {"C": "cine", "F": "cine"}  # la foto con luz de cine es el mismo gusto que el cinemático dibujado
RASGOS = {"familia": "estilo", "motivo": "ángulo", "forma": "forma del título"}
NOMBRES = {"cine": "cinemático (C o F)", "A": "arte contemporáneo (A)", "B": "meme (B)", "D": "cartel (D)", "senal": "plantilla Señal"}
MINIMO = 3               # con menos votos solo es una pista
OPCIONES = (4, 6)
RONDA = ("propuestas.json", "revision.json", "bocetos.json", "bocetos", "clave_titulos.json", "votos_titulos.json", "votacion_titulos",
         "eleccion_titulos.json", "fichas.json", "piezas", "arrastre.json")


def cargar(entrada=None, ruta=GUSTOS):
    """Los gustos guardados. El canal inventado de las pruebas no aprende ni usa nada."""
    if entrada and entrada.get("canal") == "Ejemplo" or not Path(ruta).is_file():
        return {"pedidos": [], "votos": []}
    return leer_json(ruta)


def numero(carpeta):
    ruta = Path(carpeta) / "arrastre.json"
    return leer_json(ruta)["ronda"] if ruta.is_file() else 1


def _votadas(carpeta, etapa="titulos"):
    """Cada opción con lo que contestó JC. No hace falta que haya elegido una."""
    clave = leer_json(carpeta / f"clave_{etapa}.json")
    votos, _ = leer_votos(leer_json(carpeta / f"votos_{etapa}.json"))
    elegidos = leer_json(carpeta / "revision.json")["elegidos"]
    pares = {p["id"]: p for g in elegidos.values() for p in g}
    unico = leer_json(carpeta / "eleccion_titulos.json")["par"] if etapa == "miniaturas" else None
    filas = []
    for pid, origen in clave["piezas"].items():
        clic = (votos.get(pid) or {}).get("clic")
        if clic in PUNTOS:
            filas.append({**origen, "par": unico or pares[origen["id"]], "clic": clic})
    if not filas:
        raise ErrorEmpaque(f"{carpeta.name} no tiene votos de {etapa} que leer")
    return filas


def aprender(carpeta, ruta=GUSTOS):
    """Agrega a gustos.json los votos de la ronda actual. Correrlo dos veces no los duplica."""
    carpeta = Path(carpeta)
    entrada, _ = abrir(carpeta)
    if entrada["canal"] == "Ejemplo" and Path(ruta) == GUSTOS:
        raise ErrorEmpaque("el episodio inventado no enseña nada de JC")
    g, n, nuevas = cargar(ruta=ruta), numero(carpeta), []
    for etapa in ("titulos", "miniaturas"):
        if not (carpeta / f"votos_{etapa}.json").is_file():
            continue
        for f in _votadas(carpeta, etapa):
            nuevas.append({"episodio": entrada["episodio"], "ronda": n, "etapa": etapa, "opcion": f["id"], "estilo": f["estilo"],
                           "motivo": f["par"].get("motivo"), "forma": "pregunta" if f["par"]["titulo"].startswith("¿") else "afirmación",
                           "clic": f["clic"]})
    if not nuevas:
        raise ErrorEmpaque(f"{carpeta.name} todavía no tiene votos")
    otras = [v for v in g["votos"] if (v["episodio"], v["ronda"]) != (entrada["episodio"], n)]
    escribir_json(ruta, {**g, "votos": otras + nuevas})
    return nuevas


def resumen(g):
    """{rasgo: {valor: {votos, sies, promedio, estado}}}. Es la opinión de una persona, no clics."""
    salida = {}
    for rasgo in RASGOS:
        grupos = {}
        for v in g["votos"]:
            valor = FAMILIAS.get(v["estilo"], v["estilo"]) if rasgo == "familia" else v.get(rasgo)
            if valor and not (rasgo != "familia" and v["etapa"] == "miniaturas"):
                grupos.setdefault(valor, []).append(PUNTOS[v["clic"]])
        salida[rasgo] = {}
        for valor, p in sorted(grupos.items(), key=lambda x: (-sum(x[1]) / len(x[1]), -len(x[1]))):
            media = sum(p) / len(p)
            estado = "a favor" if media >= .75 and len(p) >= MINIMO else "en contra" if media <= .25 and len(p) >= MINIMO else \
                     "pista a favor" if media >= .75 else "pista en contra" if media <= .25 else "sin decidir"
            salida[rasgo][valor] = {"votos": len(p), "sies": p.count(1), "promedio": round(media, 2), "estado": estado}
    return salida


def favorita(g):
    """La familia de estilo que ya ganó con votos suficientes, o None."""
    return next((v for v, d in resumen(g)["familia"].items() if d["estado"] == "a favor"), None)


def revisar_reparto(estilos_usados, g):
    """Más de lo que funcionó, sin dejar de probar. Devuelve errores."""
    n, gana, errores = len(estilos_usados), favorita(g), []
    familias = [FAMILIAS.get(e, e) for e in estilos_usados]
    if gana and familias.count(gana) * 2 < n:
        errores.append(f"JC prefiere {NOMBRES[gana]}: al menos la mitad de las opciones van en ese estilo")
    if not gana and len(set(estilos_usados)) < min(4, n):
        errores.append("usa los cuatro estilos entre las opciones del episodio")
    malos = [v for v, d in resumen(g)["familia"].items() if "en contra" in d["estado"]]
    errores += [f"{NOMBRES[v]} lleva puros «no»: una opción como máximo" for v in malos if familias.count(v) > 1]
    if any(p.get("regla") == "foto_real" for p in g["pedidos"]) and estilos_usados.count("F") * 2 < n:
        errores.append("JC pidió multimedia real: al menos la mitad de las opciones usan una foto registrada (estilo F)")
    return errores


def en_palabras(g):
    """Lo aprendido, listo para pegarse en un pedido. Vacío si no hay nada."""
    if not g["votos"] and not g["pedidos"]:
        return ""
    lineas = [f"- {p['fecha']}: {p['dice']}" for p in g["pedidos"]]
    for rasgo, valores in resumen(g).items():
        for valor, d in valores.items():
            if d["estado"] != "sin decidir":
                lineas.append(f"- {RASGOS[rasgo].capitalize()} {NOMBRES.get(valor, valor)}: {d['estado']} ({d['sies']} sí de {d['votos']} votos)")
    return ("Lo que JC ha pedido y votado hasta hoy. Úsalo para inclinar las opciones, no para repetir la misma; son pocos votos y de una "
            "sola persona:\n" + "\n".join(lineas))


def nueva(carpeta):
    """Archiva la ronda votada en ronda_N/ y deja arrastre.json con lo que dijo JC de cada opción."""
    carpeta = Path(carpeta)
    entrada, _ = abrir(carpeta)
    n, filas = numero(carpeta), _votadas(carpeta)
    aparte = carpeta / f"ronda_{n}"
    if aparte.exists():
        raise ErrorEmpaque(f"ya existe {aparte.name}/: esa ronda ya se archivó")
    aparte.mkdir()
    for nombre in (*RONDA, *(p.name for p in carpeta.glob("clave_titulos_*.json"))):
        if (carpeta / nombre).exists():
            shutil.move(str(carpeta / nombre), aparte / nombre)
    votados = [{"id": f["id"], "origen": f["origen"], "estilo": f["estilo"], "clic": f["clic"], "par": f["par"]} for f in filas]
    previos = leer_json(aparte / "arrastre.json")["votados"] if (aparte / "arrastre.json").is_file() else []
    escribir_json(carpeta / "arrastre.json", {"episodio": entrada["episodio"], "ronda": n + 1, "votados": votados,
                                               "descartados": [v["par"]["titulo"] for v in votados if v["clic"] == "no"]
                                               + (leer_json(aparte / "arrastre.json")["descartados"] if previos else [])})
    return n + 1, votados


def revisar_pares(pares, arrastre):
    """Lo que una segunda ronda no puede hacer. {id: [errores]} y errores generales."""
    votados = {v["id"]: v for v in arrastre["votados"]}
    por_par, generales = {}, []
    if not OPCIONES[0] <= len(pares) <= OPCIONES[1]:
        generales.append(f"son {len(pares)} opciones; van de {OPCIONES[0]} a {OPCIONES[1]}")
    if sum(not p.get("viene_de") for p in pares) * 2 < len(pares):
        generales.append("al menos la mitad de las opciones tienen que ser nuevas")
    for p in pares:
        e, padre = [], p.get("viene_de")
        if padre and padre not in votados:
            e.append(f"viene_de «{padre}» no está en la ronda anterior")
        elif padre and votados[padre]["clic"] == "no":
            e.append(f"JC ya dijo que no a {padre}")
        elif padre and not p.get("cambia"):
            e.append("falta «cambia»: qué se prueba distinto esta vez")
        parecidos = [t for t in arrastre["descartados"] if parecido(p.get("titulo", ""), t) > .6]
        if not padre and parecidos:
            e.append(f"dice casi lo mismo que uno que JC descartó: «{parecidos[0]}»")
        por_par[p.get("id")] = e
    return por_par, generales
