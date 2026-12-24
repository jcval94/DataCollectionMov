"""Arma el plan de efectos de un video aplicando tus preferencias: le dices qué pasa y cuándo, y elige las recetas,
el orden y los tiempos.

Tú describes los momentos del video (apertura, secciones, conceptos, datos, citas, frases, cierre) en un JSON
corto; el script los convierte en un plan con las combinaciones que elegiste en la revisión a ciegas
(preferencias.json) y lo deja listo para `montaje.plan`, que revisa choques y escribe los comandos.
No corre ninguna receta.

    python -m montaje.armar momentos.json -o plan.json
    python -m montaje.armar momentos.json --palabras crudo.palabras.json -o plan.json
    python -m montaje.plan plan.json --palabras crudo.palabras.json --comandos armar.bat --capas

Forma de momentos.json (segundos del video ya cortado, ANTES de poner el gancho al inicio: el script corre todo
lo que viene después lo que dure el gancho):

    {"video": "crudo_cortado.mp4", "tema": "mediana", "formato": "horizontal",
     "nombre": "José Carlos", "rol": "Ciencia de datos", "musica": "musica.mp3",
     "medios": [{"ruta": "broll/mercado.mp4", "tema": "mediana"}, {"ruta": "broll/tacos.mp4", "tema": "mediana"}],
     "momentos": [
       {"tipo": "apertura", "gancho": [312, 320], "titulo": "DATOS", "promesa": "lo que nadie revisa"},
       {"tipo": "seccion", "inicio": 60, "titulo": "PARTE 2", "subtitulo": "la mediana"},
       {"tipo": "concepto", "inicio": 120, "fin": 200, "termino": "Mediana", "definicion": "...",
        "imagen": "foto.jpg", "medios": ["grafica.png@0", "clip.mp4@20"]},
       {"tipo": "dato", "inicio": 230.5, "valor": 73, "sufijo": "%"},
       {"tipo": "cita", "inicio": 260, "texto": "Todos los modelos están mal...", "autor": "George Box"},
       {"tipo": "frase", "inicio": 300, "frase": "Los datos no *deciden*: te ayudan a *decidir*"},
       {"tipo": "profundidad", "inicio": 320, "fin": 325, "texto": "DATOS"},
       {"tipo": "cierre", "inicio": 580, "frase": "La mediana no se deja *engañar*"}]}

Para un short vertical: {"tipo": "short", "frase": "El error que *todos* cometen"} al principio.
Un gráfico de datos: {"tipo": "grafico", "inicio": 95, "duracion": 7, "grafico": "barras",
                      "args": {"csv": "ventas.csv", "titulo": "La tienda sigue mandando"}}
(lo escribe montaje.intencion a partir de un archivo de parámetros de recetas.graficos.spec).
"""
import json
import re
from pathlib import Path

from montaje._base import validar_gancho
from montaje._base import A, cargar_palabras, cli, registrar_salida

FICHA = dict(area="Combinaciones", nombre="Armar el plan de efectos con tus preferencias", nivel="Script",
             diferencial=True,
             resolve="El plan sale en el orden de tu línea de tiempo; con montaje.plan --capas te dice qué "
                     "capa va en qué segundo.",
             que="Describes los momentos del video y elige las combinaciones que preferiste en la revisión a ciegas: "
                 "gancho primero, tu voz antes de aparecer, tarjetas y título en cada sección, explicar y luego "
                 "nombrar, cita según el guion, conclusión sobre negro.",
             prueba="montaje/ejemplos/momentos.json -o {O}/plan.json")

PREF = json.loads((Path(__file__).with_name("preferencias.json")).read_text(encoding="utf-8"))
ANUNCIA = re.compile(r"\b(como (lo )?dijo|como dec[ií]a|seg[uú]n|en palabras de|lo dijo|cito|una frase de|"
                     r"escribi[oó]|afirm[oó]|dec[ií]a)\b", re.I)


def M(receta, ini, dura=None, nota="", **args):
    m = {"receta": receta, "inicio": round(ini, 2), "args": {k: v for k, v in args.items() if v not in (None, "", [])}}
    if dura is not None:
        m["duracion"] = round(dura, 2)
    if nota:
        m["nota"] = nota
    return m


class Armador:
    def __init__(self, d, palabras):
        self.d, self.palabras = d, palabras
        self.plan, self.sonidos, self.avisos = [], {"whoosh": [], "impacto": []}, []
        self.medios_tema = [x["ruta"] if isinstance(x, dict) else x for x in d.get("medios", [])
                            if not isinstance(x, dict) or x.get("tema") in (None, d.get("tema"))]
        self.corrimiento = 0.0     # lo que dura el gancho que se pone al inicio
        self.titulo_seccion = PREF["reglas"]["titulo_de_seccion"]

    def t(self, s):
        return float(s) + self.corrimiento

    def add(self, *ms):
        self.plan.extend(ms)

    # ----------------------------------------------------------------- momentos
    def apertura(self, m):
        """ap01 + ap02 + ap03: el gancho primero, el montaje del tema, el título como primera sección y tu voz antes."""
        t = 0.0
        if m.get("gancho"):
            a, b = m["gancho"]
            self.corrimiento = validar_gancho(a, b, self.d.get("duracion_video"))
            self.add(M("cortes.cold_open", 0, self.corrimiento, "el momento más fuerte primero (tu elección en ap01)",
                       _pos=[self.d.get("video", "crudo_cortado.mp4")], desde=a, hasta=b, efecto="directo"))
            t = b - a
        if self.d.get("musica") and m.get("montaje", True) and len(self.medios_tema) >= 2:
            dur = float(m.get("montaje_segundos", 5))
            clips = self.medios_tema[:max(2, int(dur / 0.6))]
            self.add(M("cortes.cortes_al_ritmo", t, dur, "cada golpe, un medio distinto del tema (tu nota en ap03)",
                       _pos=[self.d["musica"], *clips], duracion=dur, cada=1))
            self.sonidos["impacto"].append(round(t + dur, 2))
            t += dur
        elif m.get("montaje"):
            self.avisos.append("Apertura: para el montaje hacen falta «musica» y al menos 2 medios del tema.")
        if m.get("titulo"):
            self.add(M(self.titulo_seccion, t, 3.8, "la misma animación que tendrán las secciones (ap01)",
                       texto=m["titulo"], abajo=m.get("promesa", "")))
            self.sonidos["whoosh"].append(round(t + 3.0, 2))
            t += 3.8
        if m.get("titulo"):
            self.add(M("cortes.voz_antes_del_clip", t - 0.8, 0.8, "tu voz entra antes de que aparezcas (ap02): "
                       "une el clip del título y tu primera toma", _pos=["titulo.mp4", "primera_toma.mp4"],
                       modo="jcut", adelanto=0.8))
        if self.d.get("nombre"):
            self.add(M("texto.lower_third", t + 1.7, 3.5, "la primera vez que hablas a cámara",
                       nombre=self.d["nombre"], rol=self.d.get("rol", "")))

    def seccion(self, m):
        """se01: tarjetas en la pausa y luego el título, con la misma animación que la apertura."""
        t = self.t(m["inicio"])
        self.add(M("transiciones.tarjetas", t, 1.0, "cambio de sección (se01)"))
        self.sonidos["whoosh"].append(round(t - 0.15, 2))
        receta = self.titulo_seccion if m.get("broll", True) else PREF["reglas"]["titulo_de_seccion_sin_broll"]
        args = {"texto": m["titulo"], "abajo": m.get("subtitulo", "")}
        self.add(M(receta, t + 1.4, 3.8 if receta == self.titulo_seccion else 3.5,
                   "misma animación que la apertura" if receta == self.titulo_seccion else "sin b-roll: sólo la raya",
                   **args))

    def concepto(self, m):
        """ex01 (tu elección): primero la explicación, al final el nombre con la tarjeta de definición."""
        t0, t1 = self.t(m["inicio"]), self.t(m.get("fin", m["inicio"] + 30))
        if m.get("medios"):
            self.add(M("texto.explicador_lateral", t0, max(4.0, t1 - t0 - (6.0 if m.get("termino") else 0.0)),
                       "explicar primero (ex01)", medios=m["medios"], lado=m.get("lado", "izquierda")))
        if not m.get("termino"):   # una explicación sin nombre que poner: sólo el explicador
            return
        self.add(M("texto.definicion_tarjeta", t1 - 5.5, 5.5, "el nombre al final, con la tarjeta de siempre (ex01)",
                   termino=m["termino"], definicion=m["definicion"], imagen=m.get("imagen")))

    def dato(self, m):
        """da01: el zoom un instante antes de la cifra, la cifra que cuenta y un golpe."""
        t = self.t(m["inicio"])
        antes = PREF["reglas"]["zoom_antes_de_cifra"]
        self.add(M("encuadre.zoom_enfasis", t - antes, 0.8, "0.25 s antes de la cifra (da01)", tiempos=[round(t - antes, 2)]))
        self.add(M("texto.contador", t, 2.2, hasta=m["valor"], prefijo=m.get("prefijo", ""), sufijo=m.get("sufijo", "")))
        self.sonidos["impacto"].append(round(t, 2))

    def cita(self, m):
        """ci01: según el guion. Si la anuncias, entra en la pausa siguiente; si no, va primero y luego la comentas."""
        t = self.t(m["inicio"])
        anunciada = m.get("anunciada")
        if anunciada is None and self.palabras:
            ventana = [p for p in self.palabras if t - 6 <= p["inicio"] + self.corrimiento <= t + 1]
            anunciada = bool(ANUNCIA.search(" ".join(p["palabra"] for p in ventana)))
        if anunciada and self.palabras:
            t = self.pausa_despues(t)
        nota = "la anunciaste: entra en la pausa (ci01)" if anunciada else "va primero y luego la comentas (ci01)"
        self.add(M("texto.cita", t, 4.5, nota, texto=m["texto"], autor=m.get("autor", "")))

    def frase(self, m):
        """ci02: la frase se escribe mientras la dices; sin subtítulos encima."""
        t = self.t(m["inicio"])
        dur = m.get("duracion") or max(2.5, 0.35 * len(m["frase"].split()) + 1.2)
        self.add(M("texto.frase_destacada", t, dur, "mientras la dices (ci02)", frase=m["frase"],
                   palabras=self.d.get("palabras")))

    def profundidad(self, m):
        """pe01 (tu elección): desenfoque de fondo y texto detrás de ti a la vez."""
        t0, t1 = self.t(m["inicio"]), self.t(m.get("fin", m["inicio"] + 4.5))
        self.add(M("efectos.desenfoque_fondo", t0, t1 - t0, "sólo en este tramo: recórtalo o ponlo en Resolve (pe01)"))
        self.add(M("texto.texto_detras_persona", t0, t1 - t0, "a la vez que el desenfoque (pe01)",
                   texto=m.get("texto", "DATOS"), inicio=round(t0, 2), fin=round(t1, 2)))

    def cierre(self, m):
        """cr01 (tu elección): fundido a negro, la conclusión sola sobre el negro y la pantalla final."""
        t = self.t(m["inicio"])
        self.add(M("transiciones.fundido_negro", t, 0.8, "cr01"))
        if m.get("frase"):
            self.add(M("texto.frase_destacada", t + 1.15, 3.5, "sobre negro (cr01); como capa sobre un clip negro",
                       frase=m["frase"], fondo="ninguno"))
        # La pantalla final es un anexo: empieza en el final medido, no a
        # una distancia fija de las palabras del cierre.
        dur = self.d.get("duracion_video")
        fin = self.t(dur) if dur is not None else t + 4.9
        if fin + 1e-6 < t + (4.65 if m.get("frase") else 0.8):
            raise ValueError("El cierre no cabe antes del final medido del primer corte.")
        self.add(M("canal.pantalla_final", fin, 20, video=self.d.get("video")))

    def grafico(self, m):
        """Gráfico animado de datos (16:9) como capa con su tiempo: la cifra con su contexto, sin zoom encima."""
        t = self.t(m["inicio"])
        tipo = str(m["grafico"])
        if not re.fullmatch(r"[a-z_]+", tipo):
            raise ValueError(f"Gráfico «{tipo}»: usa un tipo de recetas.graficos (barras, linea, ...).")
        args = {k: v for k, v in (m.get("args") or {}).items() if k not in ("inicio", "duracion")}
        self.add(M(f"graficos.{tipo}", t, float(m.get("duracion", 6)), m.get("nota", "la cifra con su contexto"),
                   **args))
        self.sonidos["impacto"].append(round(t, 2))

    def short(self, m):
        """sh01: el gancho escrito en grande sin subtítulos; los subtítulos después."""
        self.add(M("texto.frase_destacada", 0, 2.6, "gancho sin subtítulos (sh01)", frase=m["frase"]))
        self.add(M("subtitulos.subtitulos_shorts", 2.7, None, "desde que termina el gancho (sh01)",
                   _pos=[self.d.get("video", "crudo_cortado.mp4"), self.d.get("palabras", "crudo.palabras.json")]))

    def inserto(self, m):
        """T15: la foto o el clip a pantalla completa mientras tu voz sigue, con su crédito en la esquina."""
        t0 = self.t(m["inicio"])
        args = dict(medio=m["medio"], desde=m.get("desde", 0.0), ajuste=m.get("ajuste", "auto"))
        if m.get("credito"):
            args["credito"] = m["credito"]
        if m.get("volumen"):
            args["volumen_medio"] = m["volumen"]
        self.add(M("encuadre.insertar_medio", t0, round(float(m["fin"]) - float(m["inicio"]), 3),
                   "la imagen de lo que dices; tu voz no se corta", **args))

    def montaje(self, m):
        """ap03: cada golpe, un medio distinto sobre el tema."""
        t, dur = self.t(m["inicio"]), float(m.get("duracion", 6))
        clips = [x for x in m.get("medios", self.medios_tema)]
        if len(set(clips)) < len(clips):
            self.avisos.append(f"Montaje en {t:g} s: hay medios repetidos; pediste uno distinto en cada cambio.")
        self.add(M("cortes.cortes_al_ritmo", t, dur, "un medio distinto del tema en cada golpe (ap03)",
                   _pos=[m.get("musica", self.d.get("musica")), *clips], duracion=dur, cada=m.get("cada", 1)))

    # ----------------------------------------------------------------- utilidades
    def pausa_despues(self, t):
        """Primer hueco de al menos 0.3 s entre palabras después de t (en segundos del plan)."""
        ws = [p for p in self.palabras if p["inicio"] + self.corrimiento >= t - 6]
        for a, b in zip(ws, ws[1:]):
            if a["fin"] + self.corrimiento >= t - 1 and b["inicio"] - a["fin"] >= 0.3:
                return round(a["fin"] + self.corrimiento + 0.1, 2)
        return t

    def armar(self):
        items = self.d["momentos"]
        if any(m.get("gancho") for m in items):
            if [i for i, m in enumerate(items) if m["tipo"] == "apertura"] != [0] or not items[0].get("gancho"):
                raise ValueError("El gancho requiere una única apertura al principio.")
            if any(m["tipo"] == "short" for m in items):
                raise ValueError("Un short ya tiene su propio gancho.")
        for m in items:
            getattr(self, m["tipo"])(m)
        if self.sonidos["whoosh"] or self.sonidos["impacto"]:
            self.add(M("audio.efectos_de_sonido", 0, None, "unos 9 dB bajo la voz y nunca sobre una palabra",
                       _pos=[self.d.get("video", "crudo_cortado.mp4")],
                       whoosh=sorted(self.sonidos["whoosh"]), impacto=sorted(self.sonidos["impacto"])))
        plan = {"video": self.d.get("video", "crudo_cortado.mp4"), "marca": self.d.get("marca", "senal"),
                "momentos": sorted(self.plan, key=lambda x: x["inicio"]), "preferencias": PREF["fuente"]}
        for k in ("ancho", "alto", "subtitulos", "duracion_video"):
            if k in self.d:
                plan[k] = self.d[k]
        return plan


def main(argv=None):
    a = cli(__doc__, A("momentos"), A("--palabras", help="palabras.json del video cortado: para saber si anuncias una cita"),
            A("-o", "--salida", default="plan.json"), argv=argv)
    d = json.loads(Path(a.momentos).read_text(encoding="utf-8"))
    if a.palabras:
        d.setdefault("palabras", a.palabras)
    tipos = {"apertura", "seccion", "concepto", "dato", "cita", "frase", "profundidad", "cierre", "short", "montaje",
             "grafico", "inserto"}
    malos = [m.get("tipo") for m in d.get("momentos", []) if m.get("tipo") not in tipos]
    if malos:
        raise SystemExit(f"Tipos de momento que no conozco: {', '.join(map(str, malos))}. Usa: {', '.join(sorted(tipos))}.")
    arm = Armador(d, cargar_palabras(a.palabras) if a.palabras else None)
    plan = arm.armar()
    Path(a.salida).write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for m in plan["momentos"]:
        print(f"{m['inicio']:>8g} s  {m['receta']:<38} {m.get('nota', '')}")
    for x in arm.avisos:
        print("! " + x)
    print(registrar_salida(a.salida))
    print("Siguiente paso: python -m montaje.plan", a.salida, "--comandos armar.bat --capas")


if __name__ == "__main__":
    from montaje._base import correr
    correr(main)
