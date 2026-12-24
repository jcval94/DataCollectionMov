"""Revisa un plan de efectos antes de renderizar: avisa qué combinaciones chocan y en qué orden aplicarlas.

No corre ninguna receta ni toca tu video. Lee un plan en JSON (qué receta, en qué segundo, cuánto dura y con qué
opciones), lo compara con las reglas de combinación (un protagonista a la vez, respiro tras una transición,
efectos de tiempo sólo sin voz, pocos estilos de transición, nada de looks retro junto a los textos editoriales…)
y, si lo pides, escribe los comandos en el orden correcto para que tú los corras cuando quieras.

    python -m montaje.plan mi_plan.json
    python -m montaje.plan mi_plan.json --palabras crudo.palabras.json
    python -m montaje.plan mi_plan.json --comandos armar.sh          # o armar.bat en Windows
    python -m montaje.plan mi_plan.json --comandos armar.sh --capas  # textos como capas .mov para Resolve

Forma del plan (los segundos son del video YA cortado, porque los cortes mueven todo):

    {"video": "crudo_cortado.mp4", "marca": "senal", "subtitulos": "crudo.srt",
     "momentos": [
       {"receta": "combinaciones.titulo_letras_raya", "inicio": 0, "duracion": 3.5,
        "args": {"texto": "DATOS", "abajo": "lo que nadie revisa"}},
       {"receta": "cortes.voz_antes_del_clip", "inicio": 3.5, "duracion": 0.6},
       {"receta": "texto.cita", "inicio": 42, "duracion": 4.5, "args": {"texto": "...", "autor": "George Box"}}]}

Un momento sin "duracion" dura todo el video (sirve para la marca de agua o la barra de progreso).
En "args", la clave "_pos" lleva los argumentos sin nombre (p. ej. la música y los clips de cortes_al_ritmo).
Además de las reglas generales, revisa tus preferencias de preferencias.json (la revisión a ciegas).
Para armar el plan desde una descripción de los momentos: python -m montaje.armar.
"""
import json
import shlex
from copy import copy
from pathlib import Path

from montaje._base import desplazar, validar_gancho
from montaje._base import A, cargar_palabras, cli, info
from montaje import _reglas as R

FICHA = dict(area="Combinaciones", nombre="Revisar un plan de efectos (qué choca y en qué orden)", nivel="Script",
             diferencial=True,
             resolve="Sirve igual para Resolve: con --capas te dice qué capa .mov va en qué segundo y en qué pista.",
             que="Antes de renderizar: avisa si dos textos se pisan, si falta respiro tras una transición, si un "
                 "efecto de tiempo cae sobre tu voz o si mezclas estilos, y da el orden correcto de las recetas.",
             prueba="montaje/ejemplos/plan.json")

# recetas cuyo --inicio y --duracion ya se revisaron en su código
CON_TIEMPO = {"texto.cita", "texto.frase_destacada", "texto.texto_linea_revela", "texto.definicion_tarjeta",
              "texto.texto_con_video_dentro", "combinaciones.titulo_letras_raya", "texto.contador", "texto.lower_third",
              "texto.explicador_lateral", "encuadre.insertar_medio"} | \
             {r for r in R.ROTULO if r.startswith("graficos.")}
# recetas que de verdad dejan una capa .mov con --solo-capa (la cita todavía no: siempre quema sobre el video)
CAPA_OK = {"texto.frase_destacada", "texto.texto_linea_revela", "texto.definicion_tarjeta", "texto.lower_third"} | \
          {r for r in R.ROTULO if r.startswith("graficos.")}
# recetas que ya llevan su momento en sus propias opciones (--tiempos, --inicio/--fin)
TIEMPO_PROPIO = {"encuadre.zoom_enfasis", "texto.texto_detras_persona", "texto.palabra_clave_pop"}
SUBTITULOS_QUEMADOS = {"subtitulos.quemar_subtitulos", "subtitulos.subtitulos_shorts", "subtitulos.subtitulos_karaoke"}
CLAVES_TEXTO = ("texto", "frase", "definicion", "abajo", "termino", "autor")
_PREF = Path(__file__).with_name("preferencias.json")
PREF = json.loads(_PREF.read_text(encoding="utf-8")) if _PREF.exists() else {"reglas": {}}
TITULOS = {"combinaciones.titulo_letras_raya", "texto.texto_linea_revela", "texto.texto_con_video_dentro",
           "texto.titulo_seccion"}


class Momento:
    def __init__(self, k: int, d: dict, total: float):
        self.k = k
        self.receta = d["receta"].removeprefix("recetas.")
        self.inicio = float(d.get("inicio", 0.0))
        self.duracion = float(d["duracion"]) if d.get("duracion") is not None else max(0.0, total - self.inicio)
        self.args = d.get("args", {}) or {}
        self.papel = R.papel(self.receta)
        self.etapa = R.etapa(self.receta)

    @property
    def fin(self) -> float:
        return self.inicio + self.duracion

    def se_pisa(self, otro: "Momento", margen: float = 0.0) -> bool:
        return self.inicio < otro.fin + margen and otro.inicio < self.fin + margen

    def texto(self) -> str:
        return " ".join(str(self.args[c]).replace("*", "") for c in CLAVES_TEXTO if self.args.get(c))

    @property
    def posicionales(self) -> list[str]:
        return [str(x) for x in self.args.get("_pos", []) or [] if x is not None]

    def __str__(self):
        return f"#{self.k + 1} {self.receta} ({self.inicio:g}–{self.fin:g} s)"


def revisar(momentos: list[Momento], palabras: list[dict] | None, subtitulos: bool) -> list[tuple[str, str]]:
    """Devuelve [(nivel, mensaje)] con nivel 'choca', 'cuidado' o 'nota'."""
    out = []
    prot = [m for m in momentos if m.papel in ("fondo", "rotulo")]
    # 1. un protagonista a la vez
    for i, a in enumerate(prot):
        for b in prot[i + 1:]:
            juntos = {a.receta, b.receta}
            if "texto.explicador_lateral" in juntos and any(r.startswith("graficos.") for r in juntos):
                continue  # el gráfico es uno de los medios del explicador: van juntos a propósito
            if a.se_pisa(b):
                out.append(("choca", f"{a} y {b} se pisan: dos textos protagonistas a la vez. Deja uno o sepáralos."))
    # 1b. insertos (T15): una foto o un clip a pantalla completa no comparte la pantalla con otro protagonista
    insertos = [m for m in momentos if m.papel == "inserto"]
    for i, a in enumerate(insertos):
        for b in insertos[i + 1:] + [m for m in momentos if m.papel in ("fondo", "rotulo", "persona", "enfasis")]:
            if a.se_pisa(b):
                out.append(("choca", f"{a} y {b} se pisan: el inserto tapa la pantalla completa. Sepáralos."))
    # 2. efectos sobre la persona
    pers = [m for m in momentos if m.papel == "persona"]
    buena_pareja = {"efectos.desenfoque_fondo", "texto.texto_detras_persona"}
    for i, a in enumerate(pers):
        for b in pers[i + 1:]:
            if a.se_pisa(b) and {a.receta, b.receta} != buena_pareja:
                out.append(("choca", f"{a} y {b}: dos efectos de silueta juntos se estorban. Usa uno."))
        for f in prot:
            if f.papel == "fondo" and a.se_pisa(f) and a.receta != "texto.texto_detras_persona":
                out.append(("cuidado", f"{a} queda bajo {f}: el fondo desenfocado esconde el efecto de silueta."))
    # 3. énfasis
    for e in (m for m in momentos if m.papel == "enfasis"):
        for f in prot:
            if f.papel == "fondo" and e.se_pisa(f):
                out.append(("choca", f"{e} cae durante {f}: bajo el desenfoque el zoom no se ve y suma un segundo movimiento."))
            elif f.papel == "rotulo" and abs(e.inicio - f.inicio) < 0.2:
                out.append(("cuidado", f"{e} arranca junto con {f}: dos cosas se mueven a la vez. Pon el zoom 0.25 s "
                                       "antes de la palabra y el texto después."))
    # 4. respiro tras una transición
    puentes = [m for m in momentos if m.papel == "puente"]
    for p in puentes:
        for f in prot:
            if p.inicio - 0.05 < f.inicio < p.fin + R.RESPIRO_TRAS_PUENTE:
                out.append(("cuidado", f"{f} entra durante o justo tras {p}. Deja unos {R.RESPIRO_TRAS_PUENTE} s de "
                                       "respiro para que el ojo se asiente en la toma nueva."))
    # 5. textos de fondo muy seguidos
    fondos = sorted((m for m in prot if m.papel == "fondo"), key=lambda m: m.inicio)
    for a, b in zip(fondos, fondos[1:]):
        hueco = b.inicio - a.fin
        if (a.receta, b.receta) == ("texto.explicador_lateral", "texto.definicion_tarjeta"):
            continue  # explicar y luego nombrar: es una sola idea en dos tiempos (tu elección en ex01)
        if 0 <= hueco < R.SEPARACION_FONDOS:
            igual = " (la misma receta: la segunda pierde fuerza)" if a.receta == b.receta else ""
            out.append(("cuidado", f"{a} y {b} están a {hueco:.1f} s: dos veces el fondo apagado tan seguido se "
                                   f"siente repetido{igual}. Mejor {R.SEPARACION_FONDOS:g} s o más, o cambia uno por un rótulo."))
    # 6. transiciones vistosas
    vistosas = sorted((p for p in puentes if p.receta not in R.DISCRETAS), key=lambda m: m.inicio)
    for a, b in zip(vistosas, vistosas[1:]):
        if b.inicio - a.fin < R.SEPARACION_PUENTES:
            out.append(("cuidado", f"{a} y {b} están muy cerca: dos transiciones vistosas seguidas cansan."))
    tipos = sorted({p.receta for p in vistosas})
    if len(tipos) > R.MAX_PUENTES_DISTINTOS:
        out.append(("cuidado", f"Usas {len(tipos)} transiciones vistosas distintas ({', '.join(tipos)}). Elige una o "
                               "dos y repítelas: así se vuelven tu forma de cambiar de sección."))
    # 7. tiempo y voz
    for t in (m for m in momentos if m.papel == "tiempo"):
        if palabras:
            dentro = [p["palabra"] for p in palabras if p["inicio"] < t.fin and p["fin"] > t.inicio]
            if dentro:
                out.append(("choca", f"{t} cae sobre tu voz («{' '.join(dentro[:5])}…»): la voz se deforma. "
                                     "Muévelo a un tramo sin palabras."))
        else:
            out.append(("nota", f"{t}: sin --palabras no puedo comprobar que no caiga sobre tu voz."))
        for p in pers:
            if p.se_pisa(t):
                out.append(("choca", f"{p} y {t} juntos: al cambiar la velocidad la silueta tiembla."))
    for p in pers:
        for v in vistosas:
            if p.se_pisa(v):
                out.append(("cuidado", f"{p} durante {v}: con la imagen en movimiento la silueta falla."))
    # 8. cortes a media palabra
    if palabras:
        for p in puentes:
            for w in palabras:
                if w["inicio"] + R.MARGEN_PALABRA < p.inicio < w["fin"] - R.MARGEN_PALABRA:
                    out.append(("cuidado", f"{p} corta a media palabra («{w['palabra']}»). Muévelo a la pausa más cercana."))
                    break
    # 9. cosas fijas en pantalla
    fijos = [m for m in momentos if m.papel == "fijo"]
    for m in fijos:
        a_la_vez = [x for x in fijos if x.se_pisa(m)]
        if len(a_la_vez) > R.MAX_FIJOS:
            out.append(("cuidado", f"{len(a_la_vez)} cosas fijas a la vez cerca de {m}: la orilla de la pantalla se llena."))
            break
    if any(m.receta == "texto.barra_progreso" for m in momentos):
        out.append(("nota", "Pediste menos barra de progreso: considera quitarla o dejarla sólo en tutoriales largos."))
    # 10. estilos
    looks = sorted({m.receta for m in momentos if R.epoca(m.receta)})
    epocas = {R.epoca(r) for r in looks}
    chocan = sorted(r for r in looks if R.epoca(r) in ("tv", "digital", "otro"))
    editoriales = [m for m in momentos if m.receta in R.EDITORIAL]
    if chocan and editoriales:
        out.append(("cuidado", f"Mezclas looks retro o digitales ({', '.join(chocan)}) con textos editoriales: son dos "
                               "estilos distintos en un video. Con la marca Señal, mejor dejarlos fuera o en un "
                               "solo momento que lo pida (un recuerdo, un error)."))
    if len(epocas) > 1:
        out.append(("cuidado", f"Looks de épocas distintas en el mismo video ({', '.join(looks)}): elige una."))
    # 11. tiempo de lectura
    for m in prot:
        t = m.texto()
        if t and m.duracion > 0 and len(t) / m.duracion > 17:
            out.append(("cuidado", f"{m}: {len(t)} letras en {m.duracion:g} s no se alcanzan a leer (más de 17 por "
                                   f"segundo). Dale unos {len(t) / 15:.1f} s o acorta el texto."))
    # 12. subtítulos quemados
    if (subtitulos or any(m.receta in SUBTITULOS_QUEMADOS for m in momentos)) and prot:
        out.append(("nota", "Con subtítulos quemados, quítalos mientras haya un texto grande: "
                            f"python -m recetas.subtitulos.subtitulos_con_huecos tu.srt --huecos {huecos(prot)}"))
    # 14. tus preferencias (revisión a ciegas)
    out += revisar_preferencias(momentos)
    # 13. recetas que no conozco
    for m in momentos:
        if m.etapa[0] >= len(R.ETAPAS):
            out.append(("nota", f"{m}: no sé en qué etapa va; revísalo a mano."))
    return out


def revisar_preferencias(momentos: list[Momento]) -> list[tuple[str, str]]:
    """Lo que elegiste en la revisión a ciegas, como avisos. Nunca 'choca': son tus gustos, no errores."""
    out, por = [], {}
    for m in momentos:
        por.setdefault(m.receta, []).append(m)
    # concepto: explicar primero, nombrar al final (ex01)
    for d in por.get("texto.definicion_tarjeta", []):
        for e in por.get("texto.explicador_lateral", []):
            if d.inicio <= e.inicio + 1 and e.inicio - d.fin < 60:
                out.append(("nota", f"{d} nombra el concepto antes de {e}. Elegiste explicar primero y poner la "
                                    "tarjeta del nombre al final (ex01)."))
    # títulos de sección: la misma animación en todas, también en la apertura (ap01, se01)
    usados = {r for r in TITULOS if r in por}
    preferido = PREF["reglas"].get("titulo_de_seccion")
    sin_broll = PREF["reglas"].get("titulo_de_seccion_sin_broll")
    if len(usados - {sin_broll}) > 1 or (preferido and usados - {preferido, sin_broll}):
        otros = ", ".join(sorted(usados - {preferido}))
        out.append(("nota", f"Usas {otros} como título. Pediste que todas las secciones, la apertura incluida, tengan "
                            f"la misma animación ({preferido}); la de la raya sola sólo donde no hay b-roll."))
    # montaje: cada golpe, un medio distinto del tema (ap03)
    for m in por.get("cortes.cortes_al_ritmo", []):
        clips = m.posicionales[1:]
        if len(set(clips)) < len(clips):
            out.append(("cuidado", f"{m} repite medios. Pediste que cada cambio traiga un medio distinto y sobre el tema."))
    # profundidad: desenfoque y texto detrás a la vez (pe01)
    for d in por.get("efectos.desenfoque_fondo", []):
        for t in por.get("texto.texto_detras_persona", []):
            if d.se_pisa(t) and abs(d.inicio - t.inicio) > 0.5:
                out.append(("nota", f"{d} y {t} entran escalonados; elegiste que entren a la vez (pe01)."))
    # cierre: la conclusión sobre el negro, no antes del fundido (cr01)
    for f in por.get("transiciones.fundido_negro", []):
        for x in por.get("texto.frase_destacada", []):
            if x.fin <= f.inicio + 0.1 and f.inicio - x.fin < 3:
                out.append(("nota", f"{x} termina justo antes de {f}. En el cierre elegiste la conclusión sola sobre "
                                    "el negro, después del fundido (cr01)."))
    # frase destacada: no repetirla en silencio después (ci02)
    vistas = {}
    for x in por.get("texto.frase_destacada", []):
        clave = x.texto().strip().lower()
        if clave and clave in vistas:
            out.append(("nota", f"{x} repite la frase de {vistas[clave]}. Elegiste escribirla una vez, mientras la "
                                "dices (ci02)."))
        vistas.setdefault(clave, x)
    return out


def huecos(prot: list[Momento]) -> str:
    return " ".join(f"{m.inicio:g}-{m.fin:g}" for m in sorted(prot, key=lambda m: m.inicio))


def banderas(m: Momento) -> list[str]:
    out = list(m.posicionales)
    if m.receta in CON_TIEMPO:
        out += ["--inicio", f"{m.inicio:g}", "--duracion", f"{m.duracion:g}"]
    for k, v in m.args.items():
        if k == "_pos":
            continue
        bandera = "--" + k.replace("_", "-")
        if v is True:
            out.append(bandera)
        elif v is False or v is None:
            continue
        elif isinstance(v, list):
            out += [bandera, *map(str, v)]
        else:
            out += [bandera, str(v)]
    return out


def gancho_del_plan(momentos, total=None):
    ganchos = [m for m in momentos if m.receta == "cortes.cold_open"]
    if not ganchos:
        return None
    m = ganchos[0]
    if len(ganchos) != 1 or m.inicio != 0 or m.args.get("efecto") != "directo":
        raise ValueError("Se requiere un solo gancho directo en cero. Regenera el plan con armar.")
    dur = validar_gancho(m.args["desde"], m.args["hasta"], total)
    if not abs(dur - m.duracion) <= 0.005001:
        raise ValueError("La duración del gancho no coincide con el plan.")
    return m


def voz_del_plan(palabras, gancho):
    if not palabras or gancho is None:
        return palabras
    a, b = gancho.args["desde"], gancho.args["hasta"]
    copia = [dict(p, inicio=max(a, p["inicio"]) - a, fin=min(b, p["fin"]) - a)
             for p in palabras if p["fin"] > a and p["inicio"] < b]
    return copia + desplazar(palabras, b - a)


def comandos(plan: dict, momentos: list[Momento], capas: bool, windows: bool) -> list[str]:
    """Líneas del guion, en orden de etapa y de tiempo. No se ejecuta nada aquí."""
    q = (lambda s: f'"{s}"' if (" " in s or not s) else s) if windows else shlex.quote
    rem = "REM " if windows else "# "
    marca = ["--marca", plan["marca"]] if plan.get("marca") else []
    entrada, n, lineas = plan.get("video", "crudo_cortado.mp4"), 0, []
    lineas.append(f"{rem}Guion generado por montaje.plan. Revisa antes de correr.")
    lineas.append(f"{rem}Los tiempos ya incluyen el gancho previsto. Usa el primer corte como entrada.")
    gancho = gancho_del_plan(momentos, plan.get("duracion_video"))
    if gancho:
        sal = "paso_00_gancho.mp4"
        fuentes = {m.args["palabras"] for m in momentos if m.args.get("palabras")}
        if len(fuentes) > 1:
            raise ValueError("Usa una sola transcripción del primer corte.")
        args = ["python", "-m", "recetas.cortes.cold_open", entrada, "--efecto", "directo",
                "--desde", str(gancho.args["desde"]), "--hasta", str(gancho.args["hasta"]), "-o", sal]
        if fuentes:
            args.extend(["--palabras", str(next(iter(fuentes)))])
        lineas.append(" ".join(map(q, args)) + (" || exit /b 1" if windows else " || exit 1"))
        entrada = sal
    etapa_actual = None
    for m in sorted(momentos, key=lambda m: (m.etapa[0], m.inicio)):
        if m is gancho:
            continue
        if gancho:
            m = copy(m)
            m.args = dict(m.args)
            if m.args.get("palabras"):
                m.args["palabras"] = "paso_00_gancho.cuerpo.json"
            if m.receta == "audio.efectos_de_sonido":
                m.args["_pos"] = [entrada]
            if m.receta == "canal.pantalla_final":
                m.args["video"] = entrada
        if m.etapa[1] != etapa_actual:
            etapa_actual = m.etapa[1]
            lineas.append(f"\n{rem}--- {etapa_actual}")
        mod = f"recetas.{m.receta}"
        if m.papel == "puente":
            a, b = m.args.get("a"), m.args.get("b")
            if m.posicionales:
                lineas.append(f"{rem}{m}: " + " ".join(["python", "-m", mod, *banderas(m)]))
            elif a and b:
                resto = [x for x in banderas(m) if x not in (a, b, "--a", "--b")]
                lineas.append(" ".join(q(x) for x in ["python", "-m", mod, a, b, *resto, *marca]))
            else:
                lineas.append(f"{rem}{m}: transición en el corte del segundo {m.inicio:g}; une las dos tomas con "
                              f"python -m {mod} A.mp4 B.mp4 --duracion {m.duracion:g} (o ponla en Resolve).")
            continue
        if m.etapa[0] == 0 or m.etapa[0] >= 7:
            lineas.append(f"{rem}{m}: " + " ".join(["python", "-m", mod, *banderas(m)]))
            continue
        if capas and m.receta in CAPA_OK:
            n += 1
            sal = f"capa_{n:02d}_{m.receta.split('.')[-1]}.mov"
            dims = ["--ancho", str(plan.get("ancho", 1920)), "--alto", str(plan.get("alto", 1080))]
            if m.receta not in CON_TIEMPO:
                lineas.append(f"{rem}  ojo: revisa cuánto dura la capa (python -m {mod} --help); en el plan dura {m.duracion:g} s")
            lineas.append(" ".join(q(x) for x in ["python", "-m", mod, "--solo-capa", *banderas(m), *dims, *marca,
                                                  "-o", sal]))
            lineas.append(f"{rem}  -> {sal} va en V2 desde el segundo {m.inicio:g}"
                          + (" con un Adjustment Clip de Blur debajo" if m.papel == "fondo" else ""))
            continue
        n += 1
        sal = f"paso_{n:02d}_{m.receta.split('.')[-1]}.mp4"
        if m.receta == "efectos.desenfoque_fondo":
            lineas.append(f"{rem}  ojo: esta receta desenfoca todo lo que le des; corta el tramo {m.inicio:g}–{m.fin:g} s, "
                          "aplícala ahí y vuelve a unir (o usa Magic Mask en Resolve)")
        elif m.receta not in CON_TIEMPO | TIEMPO_PROPIO and m.etapa[0] in (3, 4, 5):
            lineas.append(f"{rem}  ojo: pon en \"args\" el momento ({m.inicio:g}–{m.fin:g} s) con las opciones de esta "
                          f"receta (python -m {mod} --help)")
        lineas.append(" ".join(q(x) for x in ["python", "-m", mod, entrada, *banderas(m), *marca, "-o", sal]))
        entrada = sal
    lineas.append(f"\n{rem}Resultado: {entrada}")
    lineas.append(f"{rem}Para un MP4 de revisión en un solo paso: python -m recetas.combinaciones.ejecutar PLAN.json -o revision.mp4")
    return lineas


def main(argv=None):
    a = cli(__doc__, A("plan"), A("--palabras", help="palabras.json del video cortado, para revisar la voz"),
            A("--comandos", help="escribe aquí los comandos en orden (.sh, o .bat para Windows)"),
            A("--capas", action="store_true", help="los textos que lo permiten salen como capas .mov para Resolve"),
            A("--estricto", action="store_true", help="termina con error si algo choca"), argv=argv)
    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    total = float(plan.get("duracion_video") or 0)
    if not total and plan.get("video") and Path(plan["video"]).exists():
        total = info(plan["video"]).duracion
    gancho = gancho_del_plan([Momento(k, d, total) for k, d in enumerate(plan["momentos"])], total or None)
    if gancho and total:
        total += gancho.args["hasta"] - gancho.args["desde"]
    total = total or max((float(d.get("inicio", 0)) + float(d.get("duracion") or 0) for d in plan["momentos"]), default=0)
    momentos = [Momento(k, d, total) for k, d in enumerate(plan["momentos"])]
    palabras = cargar_palabras(a.palabras) if a.palabras else None
    hallazgos = revisar(momentos, voz_del_plan(palabras, gancho), bool(plan.get("subtitulos")))
    manuales = [m for m in momentos if m.papel == "puente" or m.receta == "cortes.cortes_al_ritmo"]
    if manuales:
        hallazgos.append(("cuidado", f"{len(manuales)} transiciones o montajes sin integrar en la pista base. "
                           "Conserva la duración de la pista al colocarlos o recalcula los tiempos. "
                           "python -m recetas.combinaciones.ejecutar integra las transiciones sin mover el audio."))
    if gancho and plan.get("subtitulos"):
        hallazgos.append(("cuidado", "El SRT del primer corte requiere ajuste tras insertar el gancho."))

    print("Orden para aplicarlas:")
    for m in sorted(momentos, key=lambda m: (m.etapa[0], m.inicio)):
        print(f"  {m.etapa[1]:<22} {m}  [{m.papel}]")
    print()
    if not hallazgos:
        print("Nada choca. Revisa igual a ojo el primer render.")
    for nivel in ("choca", "cuidado", "nota"):
        for n, msg in hallazgos:
            if n == nivel:
                print({"choca": "✗ CHOCA  ", "cuidado": "! CUIDADO", "nota": "· nota   "}[n], msg)
    if a.comandos:
        windows = a.comandos.lower().endswith((".bat", ".cmd"))
        Path(a.comandos).write_text("\n".join(comandos(plan, momentos, a.capas, windows)) + "\n", encoding="utf-8")
        print(f"\nComandos en {a.comandos} (no se corrió nada).")
    if a.estricto and any(n == "choca" for n, _ in hallazgos):
        raise SystemExit(1)


if __name__ == "__main__":
    from montaje._base import correr
    correr(main)
