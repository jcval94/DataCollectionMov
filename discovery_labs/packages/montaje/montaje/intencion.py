"""Elige los efectos por la intención narrativa de cada escena, sin modelos: escenas.json → momentos.json (+ motivos).

Cada escena dice qué quiere lograr (abrir, dar una cifra, explicar, definir, revelar, citar, cerrar) y en qué segundos
del primer corte ocurre. Este script decide con reglas fijas qué momento de `armar` le toca, respeta las preferencias
de José Carlos (preferencias.json) y la marca Señal, limita la densidad (un protagonista a la vez, textos de fondo
separados), quita textos repetidos, simplifica cuando falta un recurso opcional y BLOQUEA cuando falta la evidencia
que una afirmación necesita. La misma entrada da siempre el mismo resultado, y cada elección queda con su motivo.

    python -m montaje.intencion escenas.json -o momentos.json
    python -m montaje.intencion escenas.json -o momentos.json --plan plan.json --palabras corte.palabras.json
    python -m montaje.intencion escenas.json --validar          # sólo revisa, no escribe

Salida: `momentos.json` (el mismo formato que ya lee `armar`), `momentos.decisiones.json` (qué se usó, qué se
simplificó u omitió y por qué) y, con `--plan`, el plan listo para `plan` y `ejecutar`.

Forma de escenas.json (contrato provisional «escenas/0», ver docs/CONTRATO_ESCENAS.md):

    {"contrato": "escenas/0", "revision": "guion-r3", "video": "corte.mp4", "tema": "bob-ross",
     "claims": {"c1": {"texto": "Pintó 381 cuadros en el programa", "estado": "aprobado"}},
     "recursos": {"r1": {"ruta": "medios/lago.jpg", "permiso": "autorizado", "credito": "...", "sha256": "...",
                         "opcional": true, "alternativa": "r2"}},
     "escenas": [
       {"id": "e1", "intencion": "apertura", "gancho": [312, 320], "titulo": "BOB ROSS"},
       {"id": "e2", "intencion": "cifra", "inicio": 95.4, "valor": 381, "claims": ["c1"],
        "grafico": {"tipo": "barras", "tabla": [["Temporada", "Cuadros"], ["1", "13"], ["2", "13"]]}},
       {"id": "e3", "intencion": "explicacion", "inicio": 120, "fin": 200, "recursos": ["r1"]},
       {"id": "e4", "intencion": "definicion", "inicio": 194, "termino": "Mediana", "definicion": "..."},
       {"id": "e5", "intencion": "revelacion", "inicio": 300, "frase": "El lago *no* es casualidad", "claims": ["c1"]},
       {"id": "e6", "intencion": "cierre", "inicio": 580, "frase": "Pinta lo que *ves*"}]}
"""
from __future__ import annotations

import colorsys
import hashlib
import json
import re
import unicodedata
from pathlib import Path

from montaje._base import A, cli, registrar_salida
from montaje import _reglas as R

FICHA = dict(area="Combinaciones", nombre="Elegir efectos por intención narrativa (escenas → momentos)", nivel="Script",
             diferencial=True,
             resolve="Deja momentos.json; de ahí armar, plan --capas y Resolve, o ejecutar para el MP4 de revisión.",
             que="Cada escena del guion dice qué quiere (abrir, cifra, explicar, definir, revelar, cerrar) y el script "
                 "elige con reglas fijas el efecto, con su motivo; simplifica si falta un recurso opcional y bloquea "
                 "si falta la evidencia de una afirmación.",
             prueba="montaje/ejemplos/escenas.json -o {O}/momentos_intencion.json")

CONTRATO = "escenas/0"
NOMBRE_MOMENTO = {"seccion": "el título", "frase": "la frase destacada", "grafico": "el gráfico", "dato": "el contador",
                  "cita": "la cita", "concepto": "el explicador", "profundidad": "el texto de fondo",
                  "apertura": "la apertura", "cierre": "el cierre"}
MIN_INSERTO = 1.5         # s: un inserto más corto no se alcanza a ver
INTENCIONES = ("apertura", "seccion", "cifra", "explicacion", "definicion", "revelacion", "cita", "profundidad",
               "cierre")
# menor = más importante cuando dos escenas compiten por la pantalla
PRIORIDAD = {"apertura": 0, "cierre": 0, "seccion": 1, "cifra": 2, "revelacion": 3, "definicion": 4, "cita": 5,
             "profundidad": 6, "explicacion": 7}
NECESITA_EVIDENCIA = {"cifra", "revelacion", "cita"}       # afirman algo: sin claim aprobado no salen
ESTADOS_OK = {"aprobado", "verificado"}
PERMISOS_OK = {"autorizado", "propio", "dominio_publico", "licenciado"}
MAX_ROTULOS_POR_MINUTO = 4
DUR = {"frase_min": 2.5, "cita": 4.5, "tarjeta": 5.5, "dato": 2.2, "grafico": 7.0, "titulo": 3.8, "explicador_min": 10.0}
COLORES = ("acento", "papel", "tinta", "color")


def _hueco(a: float, dur: float, otros: list, tope, minimo: float):
    """Primer tramo libre desde a (de dur s, o lo que quepa si es al menos minimo) que no pisa ningún tramo de otros
    ni pasa de tope. None si no hay."""
    hueco = 0.2
    for _ in range(len(otros) + 1):
        lim = min([x0 for x0, x1 in otros if x1 > a + 1e-6 and x0 >= a - 1e-6] + ([tope] if tope is not None else []),
                  default=a + dur)
        pisa = [x1 for x0, x1 in otros if x0 < a + 1e-6 < x1]
        if pisa:
            a = max(pisa) + hueco
            continue
        b = min(a + dur, lim - (hueco if lim != tope else 0.0))
        if b - a >= minimo - 1e-6:
            return round(a, 3), round(b, 3)
        nxt = [x1 for x0, x1 in otros if x0 >= a - 1e-6]
        if not nxt:
            return None
        a = min(nxt) + hueco
    return None


class Bloqueo(Exception):
    pass


def normalizar_texto(t: str) -> str:
    t = unicodedata.normalize("NFKD", str(t).replace("*", "").lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9ñ]+", " ", t).strip()


def es_verde(color: str) -> bool:
    """True si un color #rrggbb (o un nombre) cae en verdes: la marca Señal nunca usa verde."""
    c = str(color).strip().lower()
    if c in ("verde", "green", "lime", "teal", "verde_claro"):
        return True
    m = re.fullmatch(r"#?([0-9a-f]{6})", c)
    if not m:
        return False
    r, g, b = (int(m.group(1)[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return s > 0.25 and v > 0.15 and 75 <= h * 360 <= 170


def _sha256(ruta: Path) -> str:
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


class Traductor:
    def __init__(self, doc: dict, base: Path, salida_dir: Path):
        self.doc, self.base, self.salida_dir = doc, base, salida_dir
        self.decisiones: list[dict] = []
        self.bloqueos: list[str] = []
        self.avisos: list[str] = []
        self.textos: dict[str, str] = {}
        self.huella = hashlib.sha256(json.dumps(doc, ensure_ascii=False, sort_keys=True).encode()).hexdigest()

    # ---------------------------------------------------------------------------------- registro
    def decidir(self, e: dict, decision: str, motivo: str, regla: str, tipo: str | None = None):
        self.decisiones.append(dict(escena=e.get("id"), intencion=e.get("intencion"), decision=decision,
                                    momento=tipo, motivo=motivo, regla=regla))

    def bloquear(self, e: dict, motivo: str, regla: str):
        self.bloqueos.append(f"{e.get('id')}: {motivo}")
        self.decidir(e, "bloquear", motivo, regla)

    # --------------------------------------------------------------------------------- validación
    def tiempos(self, e: dict) -> tuple[float | None, float | None]:
        if "inicio" in e:
            return float(e["inicio"]), (float(e["fin"]) if e.get("fin") is not None else None)
        t = e.get("tiempos") or {}
        if t.get("primer_corte"):
            a, b = t["primer_corte"]
            return float(a), (float(b) if b is not None else None)
        alineacion = e.get("alineacion") or {}
        if alineacion.get("estado") in ("revisar", "no_encontrada"):
            raise Bloqueo("la alineación con el primer corte pide revisión: " + str(alineacion.get("motivo") or
                          alineacion["estado"]) + " (resuélvela con «ancla_en» o «inicio» y vuelve a alinear)")
        if e.get("intencion") == "apertura":       # la apertura va al inicio; su gancho trae sus propios segundos
            pc = t.get("primer_corte")
            return (float(pc[0]), float(pc[1])) if pc else (0.0, None)
        if t.get("estimado"):
            raise Bloqueo("sólo trae tiempos estimados; el plan necesita los segundos del primer corte (T14 los alinea)")
        raise Bloqueo("no dice en qué segundo del primer corte ocurre")

    def evidencia(self, e: dict):
        claims = self.doc.get("claims") or {}
        refs = e.get("claims") or []
        for c in refs:
            if c not in claims:
                raise Bloqueo(f"cita el claim «{c}», que no existe en el documento")
            estado = str(claims[c].get("estado", "")).lower()
            if estado not in ESTADOS_OK:
                raise Bloqueo(f"el claim «{c}» está «{estado or 'sin estado'}»; sólo entra lo aprobado o verificado")
        if e["intencion"] in NECESITA_EVIDENCIA and not refs:
            raise Bloqueo(f"una escena de {e['intencion']} afirma algo y no trae ningún claim aprobado")

    def recurso(self, ref: str, vistos=()) -> tuple[str | None, str]:
        """Ruta usable del recurso (o de su alternativa) y el motivo si no hay ninguna."""
        recs = self.doc.get("recursos") or {}
        if ref not in recs:
            raise Bloqueo(f"usa el recurso «{ref}», que no existe en el documento")
        r = recs[ref]
        motivo = ""
        permiso = str(r.get("permiso", "")).lower()
        ruta = self.base / str(r.get("ruta", ""))
        if permiso not in PERMISOS_OK:
            motivo = f"«{ref}» tiene permiso «{permiso or 'sin permiso'}»"
        elif str(r.get("ruta", "")).startswith(("http://", "https://")):
            motivo = f"«{ref}» es una ruta externa; el montaje sólo usa archivos locales"
        elif not ruta.is_file():
            motivo = f"«{ref}» no está en disco ({r.get('ruta')})"
        elif r.get("sha256") and _sha256(ruta) != str(r["sha256"]).lower():
            motivo = f"«{ref}» no coincide con su huella sha256 (cambió el archivo)"
        if not motivo:
            return str(ruta.resolve()), ""
        alt = r.get("alternativa")
        if alt and alt not in vistos and alt != ref:
            ruta_alt, motivo_alt = self.recurso(alt, (*vistos, ref))
            if ruta_alt:
                return ruta_alt, f"{motivo}; se usa su alternativa «{alt}»"
            motivo += f"; su alternativa tampoco sirve ({motivo_alt})"
        return None, motivo

    def recursos_de(self, e: dict) -> tuple[list[str], list[str]]:
        """Rutas usables y motivos de lo que se dejó fuera; bloquea si un recurso obligatorio no sirve."""
        recs = self.doc.get("recursos") or {}
        rutas, notas = [], []
        for ref in e.get("recursos") or []:
            ruta, motivo = self.recurso(ref)
            if ruta:
                rutas.append(ruta)
                if motivo:
                    notas.append(motivo)
            elif recs.get(ref, {}).get("opcional", False):
                notas.append(f"{motivo}: es opcional, sale sin él")
            else:
                raise Bloqueo(f"{motivo}, y no es opcional")
        return rutas, notas

    def texto_unico(self, e: dict, texto: str) -> bool:
        k = normalizar_texto(texto)
        if not k:
            return True
        if k in self.textos:
            self.decidir(e, "omitir", f"el texto ya sale en {self.textos[k]}", "sin texto repetido (ci02)")
            return False
        self.textos[k] = e["id"]
        return True

    # --------------------------------------------------------------------------------- candidatos
    def candidatos(self) -> list[dict]:
        escenas = self.doc.get("escenas")
        if not isinstance(escenas, list) or not escenas:
            raise Bloqueo("el documento no trae «escenas»")
        ids = [e.get("id") for e in escenas]
        if any(not isinstance(i, str) or not i for i in ids) or len(set(ids)) != len(ids):
            raise Bloqueo("cada escena necesita un «id» único")
        orden = []
        for e in escenas:
            if e.get("intencion") not in INTENCIONES:
                self.bloquear(e, f"intención «{e.get('intencion')}» desconocida; usa {', '.join(INTENCIONES)}",
                              "intenciones conocidas")
                continue
            try:
                ini, fin = self.tiempos(e)
                self.evidencia(e)
                rutas, notas = self.recursos_de(e)
            except Bloqueo as b:
                self.bloquear(e, str(b), "evidencia, recursos y tiempos")
                continue
            orden.append((ini, e["id"], e, ini, fin, rutas, notas))
        orden.sort(key=lambda x: (x[0], x[1]))
        aperturas = [x for x in orden if x[2]["intencion"] == "apertura"]
        if len(aperturas) > 1:
            for x in aperturas[1:]:
                self.bloquear(x[2], "hay más de una apertura; el gancho va una sola vez", "ap01")
            orden = [x for x in orden if x not in aperturas[1:]]
        # definiciones que caen dentro o justo después de una explicación: explicar y luego nombrar (ex01)
        explicaciones = [x for x in orden if x[2]["intencion"] == "explicacion"]
        unidas = {}
        for d in (x for x in orden if x[2]["intencion"] == "definicion"):
            for x in explicaciones:
                fin_x = x[4] if x[4] is not None else x[3] + 30
                if x[3] < d[3] <= fin_x + 10 and x[1] not in unidas.values():
                    unidas[d[1]] = x[1]
                    break
        out = []
        for ini, _, e, _, fin, rutas, notas in orden:
            for n in notas:
                self.decidir(e, "simplificar", n, "recurso opcional o alternativa")
            f = getattr(self, f"_c_{e['intencion']}")
            c = f(e, float(e.get("se_dice_en", ini)), fin, rutas, unidas)   # sincronia.py: cuando se dice
            try:
                insertos = self._insertos(e, c, ini, fin) + self._grafico_extra(e, c, ini, fin)
            except Bloqueo as b:
                self.bloquear(e, str(b), "recursos")
                continue
            if c and not c.get("cede"):
                c.update(escena=e["id"], intencion=e["intencion"],
                         prioridad=(PRIORIDAD[e["intencion"]], int(e.get("prioridad", 5)), ini, e["id"]))
                out.append(c)
            out += insertos
        return out

    def obligatorio_grafico(self, e) -> bool:
        """El gráfico de la escena es obligatorio si el guion (T13) tiene un cue de gráfico obligatorio."""
        return bool(e.get("grafico_obligatorio")) or any(
            c.get("role") == "chart" and c.get("required") for c in e.get("cues") or [] if isinstance(c, dict))

    def _colocar(self, e, nombre, a, b, principal, ini, fin, obligatorio, minimo=MIN_INSERTO):
        """Lugar para un medio o un gráfico que no puede taparse con el momento principal de su escena.

        Un elemento obligatorio (cue obligatorio del guion) manda: se queda donde lo puso `vincular` y el título de
        sección se corre a un lado; si el principal no se puede correr y no es obligatorio, cede su lugar. Un
        elemento opcional se corre él (después o antes, dentro de la escena; un gráfico principal largo se acorta,
        no menos de 4 s) o se omite. Devuelve (a, b) o None; lanza Bloqueo si dos obligatorios no caben."""
        if not (principal and not principal.get("cede") and principal["tramo"][0] < b and a < principal["tramo"][1]):
            return a, b
        p0, p1 = principal["tramo"]
        dur, hueco = b - a, 0.2
        tope = fin if fin is not None else p1 + hueco + dur
        desde = ini if ini is not None else 0.0
        tipo = principal["momento"]["tipo"]
        el = NOMBRE_MOMENTO.get(tipo, f"el momento {tipo}")
        movible = not principal.get("fija") and not principal.get("obligatorio")
        if obligatorio and movible and tipo == "seccion":
            largo = p1 - p0
            for nuevo0 in (b + hueco, a - hueco - largo):
                if nuevo0 >= desde - 1e-6 and nuevo0 + largo <= tope + 1e-6:
                    self._correr(principal, nuevo0 - p0)
                    self.decidir(e, "simplificar", f"el título se corre a {nuevo0:g} s para dejar {nombre} en su "
                                 "lugar", "lo obligatorio primero")
                    return a, b
            # La sección es decoración, no evidencia. Ni el título ni su
            # transición pueden desplazar/acortar un cue obligatorio para caber.
            principal["cede"] = True
            self.decidir(e, "omitir", "el título y su transición ceden su lugar para conservar el intervalo obligatorio",
                         "lo obligatorio primero", "seccion")
            return a, b
        if tope - (p1 + hueco) >= minimo:
            a, b = p1 + hueco, min(tope, p1 + hueco + dur)
        elif (p0 - hueco) - desde >= minimo:
            a, b = max(desde, p0 - hueco - dur), p0 - hueco
        elif tipo == "grafico" and fin is not None and fin - p0 - hueco - minimo >= 4.0:
            nuevo = round(max(4.0, fin - p0 - hueco - min(dur, fin - p0 - hueco - 4.0)), 2)
            principal["momento"]["duracion"] = nuevo
            principal["tramo"] = (p0, p0 + nuevo)
            self.decidir(e, "simplificar", f"el gráfico se acorta a {nuevo:g} s para que quepa {nombre}",
                         "un protagonista a la vez")
            a, b = p0 + nuevo + hueco, fin
        elif obligatorio and movible:
            principal["cede"] = True
            self.decidir(e, "omitir", f"{el} cede su lugar a {nombre}, que es obligatorio",
                         "lo obligatorio primero")
            return a, b
        elif obligatorio:
            raise Bloqueo(f"{nombre} es obligatorio y no cabe junto a {el} de la escena; alarga la escena o "
                          "quita uno")
        else:
            self.decidir(e, "omitir", f"{nombre} no cabe junto a {el} de la escena", "un protagonista a la vez")
            return None
        self.decidir(e, "simplificar", f"{nombre} se corre a {a:g}–{b:g} s para no tapar {el} de la escena",
                     "un protagonista a la vez")
        return round(a, 3), round(b, 3)

    @staticmethod
    def _correr(c, delta):
        m = c["momento"]
        for k in ("inicio", "fin"):
            if isinstance(m.get(k), (int, float)):
                m[k] = round(m[k] + delta, 3)
        c["tramo"] = (c["tramo"][0] + delta, c["tramo"][1] + delta)

    def _insertos(self, e, principal=None, ini=None, fin=None) -> list[dict]:
        """Fotos y clips a pantalla completa que `vincular` dejó en la escena (T15), cada uno en su intervalo; si
        choca con el momento principal de la escena, `_colocar` decide. Un medio obligatorio nunca se pierde en
        silencio: entra o bloquea."""
        out = []
        recs = self.doc.get("recursos") or {}
        lista = e.get("insertos") or []
        for k, ins in enumerate(lista):
            ruta, motivo = self.recurso(ins["recurso"])
            obligatorio = not recs.get(ins["recurso"], {}).get("opcional")
            if not ruta:
                if not obligatorio:
                    self.decidir(e, "simplificar", f"{motivo}: es opcional, sale sin él", "recurso opcional")
                    continue
                raise Bloqueo(f"{motivo}, y no es opcional")
            lugar = self._colocar(e, f"«{ins['recurso']}»", float(ins["inicio"]), float(ins["fin"]), principal,
                                  ini, fin, obligatorio)
            if lugar is None:
                continue
            a, b = lugar
            if (a, b) != (round(float(ins["inicio"]), 3), round(float(ins["fin"]), 3)) and not obligatorio:
                # corrido por el título: que no caiga encima de otro inserto de la escena (ya puesto o por poner)
                otros = [o["tramo"] for o in out] + [(float(x["inicio"]), float(x["fin"])) for x in lista[k + 1:]]
                lugar = _hueco(a, b - a, otros, fin, MIN_INSERTO)
                if lugar is None:
                    self.decidir(e, "omitir", f"«{ins['recurso']}» no tiene hueco tras el título sin tapar otro "
                                 "medio de la escena", "un protagonista a la vez")
                    continue
                a, b = lugar
            m = {"tipo": "inserto", "inicio": a, "fin": b, "medio": ruta, "desde": float(ins.get("desde", 0.0)),
                 "ajuste": ins.get("ajuste", "auto"), "credito": ins.get("credito", ""), "recurso": ins["recurso"],
                 "escena": e["id"], "propuesto": [float(ins["inicio"]), float(ins["fin"])]}
            if ins.get("volumen"):
                m["volumen"] = float(ins["volumen"])
            self.decidir(e, "usar", f"«{ins['recurso']}» a pantalla completa de {a:g} a {b:g} s, tu voz sigue",
                         "inserto (T15)", "inserto")
            out.append(dict(momento=m, papel="inserto", tramo=(a, b), escena=e["id"], intencion=e["intencion"],
                            obligatorio=obligatorio,
                            prioridad=((-1 if obligatorio else PRIORIDAD[e["intencion"]]),
                                       int(e.get("prioridad", 5)) + 1, a, f"{e['id']}·{k}")))
        return out

    def _grafico_extra(self, e, principal, ini, fin) -> list[dict]:
        """El gráfico inline de una escena que no es cifra (p. ej. una revelación con un cue de gráfico, T13): va
        además del momento principal, colocado sin taparlo."""
        if e["intencion"] == "cifra" or not e.get("grafico"):
            return []
        obligatorio = self.obligatorio_grafico(e)
        try:
            g = self._grafico(e, ini, fin)
        except Bloqueo as b:
            if obligatorio:
                raise Bloqueo(f"el gráfico obligatorio no se puede hacer: {b}")
            self.decidir(e, "omitir", f"gráfico descartado ({b})", "graficos.spec")
            return []
        a, b = g["tramo"]
        if fin is not None and b > fin:
            b = max(a + 4.0, fin)
        lugar = self._colocar(e, "el gráfico", a, b, principal, ini, fin, obligatorio, minimo=4.0)
        if lugar is None:
            return []
        a, b = lugar
        if b - a < 4.0 and obligatorio:
            raise Bloqueo("el gráfico obligatorio tendría menos de 4 s en pantalla; alarga la escena")
        g["momento"].update(inicio=a, duracion=round(b - a, 2), escena=e["id"])
        g.update(tramo=(a, b), escena=e["id"], intencion=e["intencion"], obligatorio=obligatorio,
                 prioridad=((-1 if obligatorio else PRIORIDAD[e["intencion"]]), int(e.get("prioridad", 5)) + 1, a,
                            f"{e['id']}·grafico"))
        self.decidir(e, "usar", f"gráfico de los datos del guion de {a:g} a {b:g} s", "gráfico inline (T15)",
                     "grafico")
        return [g]

    def _c_apertura(self, e, ini, fin, rutas, unidas):
        m = {"tipo": "apertura"}
        if e.get("gancho"):
            a, b = e["gancho"]
            m["gancho"] = [float(a), float(b)]
        if e.get("titulo") and self.texto_unico(e, e["titulo"]):
            m["titulo"] = e["titulo"]
            if e.get("promesa"):
                m["promesa"] = e["promesa"]
        if e.get("montaje"):
            self.decidir(e, "simplificar", "el montaje con música todavía no lo integra el ejecutor (T15)", "ap03")
        m["montaje"] = False
        self.decidir(e, "usar", "gancho primero y título con la animación de sección" if m.get("gancho") else
                     "apertura sin gancho: el título abre", "ap01, ap02", "apertura")
        return dict(momento=m, papel="fondo", tramo=(0.0, 3.8 if m.get("titulo") else 0.0), fija=True)

    def _c_seccion(self, e, ini, fin, rutas, unidas):
        if not (e.get("titulo") or e.get("subtitulo")):
            self.decidir(e, "omitir", "sección sin título editorial: conserva la locución y sus medios", "se01")
            return None
        if not self.texto_unico(e, e.get("titulo", "")):
            return None
        m = {"tipo": "seccion", "inicio": ini, "titulo": e.get("titulo", ""), "broll": bool(e.get("broll", True))}
        if e.get("subtitulo"):
            m["subtitulo"] = e["subtitulo"]
        self.decidir(e, "usar", "tarjetas en la pausa y el título de siempre", "se01", "seccion")
        return dict(momento=m, papel="fondo", tramo=(ini, ini + 1.4 + DUR["titulo"]))

    def _c_cifra(self, e, ini, fin, rutas, unidas):
        if "valor" not in e and not e.get("grafico"):
            self.bloquear(e, "una cifra necesita «valor» o «grafico»", "cifra")
            return None
        alterno = None
        if "valor" in e:
            alterno = dict(momento={"tipo": "dato", "inicio": ini, "valor": e["valor"],
                                    **{k: e[k] for k in ("prefijo", "sufijo") if e.get(k)}},
                           papel="rotulo", tramo=(ini, ini + DUR["dato"]),
                           motivo="la cifra con su contador y el zoom 0.25 s antes", regla="da01")
        if e.get("grafico"):
            try:
                g = self._grafico(e, ini, fin)
            except Bloqueo as b:
                if self.obligatorio_grafico(e):
                    self.bloquear(e, f"el gráfico obligatorio no se puede hacer: {b}", "cue obligatorio (T13)")
                    return None
                if alterno:
                    self.decidir(e, "simplificar", f"gráfico descartado ({b}); queda el contador", "salida sencilla")
                    self.decidir(e, "usar", alterno["motivo"], alterno["regla"], "dato")
                    return alterno
                self.bloquear(e, f"gráfico inválido: {b}", "graficos.spec")
                return None
            self.decidir(e, "usar", "la cifra con su contexto: gráfico animado 16:9", "favoritas: gráfico animado",
                         "grafico")
            if self.obligatorio_grafico(e):
                g["obligatorio"] = True       # un gráfico obligatorio no se cambia por el contador
            else:
                g["alterno"] = alterno
            return g
        self.decidir(e, "usar", alterno["motivo"], alterno["regla"], "dato")
        return alterno

    def _grafico(self, e, ini, fin) -> dict:
        from montaje import _graficos as S
        spec = json.loads(json.dumps(e["grafico"]))     # copia: no tocar el documento de entrada
        for k in ("origen", "respaldo", "datos"):       # datos de procedencia (T15), no opciones del gráfico
            spec.pop(k, None)
        quitados = []
        for donde in (spec, spec.get("opciones") or {}, spec.get("efectos") or {}):
            for k in COLORES:
                if k in donde and es_verde(donde[k]):
                    quitados.append(f"{k}={donde.pop(k)}")
            if isinstance(donde.get("paleta"), list) and any(es_verde(c) for c in donde["paleta"]):
                quitados.append("paleta con verde")
                donde.pop("paleta")
        if quitados:
            self.decidir(e, "simplificar", f"colores fuera de la marca Señal ({', '.join(quitados)}): usa los de la "
                                            "marca", "Señal: nunca verde")
        # los ids de T13 traen «:» (b:s3), que Windows no acepta en un nombre de carpeta
        carpeta = self.salida_dir / (re.sub(r"[^\w.-]+", "_", str(e["id"])) + "_grafico")
        carpeta.mkdir(parents=True, exist_ok=True)
        try:
            tipo, argv = S.argv_de(spec, carpeta=carpeta, base=self.base)
        except S.SpecError as err:
            raise Bloqueo(str(err))
        args, k = {}, 0
        while k < len(argv):
            clave = argv[k].lstrip("-").replace("-", "_")
            if k + 1 < len(argv) and not argv[k + 1].startswith("--"):
                args[clave] = argv[k + 1]
                k += 2
            else:
                args[clave] = True
                k += 1
        if "csv" in args:
            args["csv"] = str(Path(args["csv"]).resolve())
        args.pop("inicio", None)
        args.pop("duracion", None)
        dur = float(e.get("duracion") or ((fin - ini) if fin else DUR["grafico"]))
        dur = min(max(dur, 4.0), 12.0)
        return dict(momento={"tipo": "grafico", "inicio": ini, "duracion": round(dur, 2), "grafico": tipo,
                             "args": args}, papel="rotulo", tramo=(ini, ini + dur))

    def _c_explicacion(self, e, ini, fin, rutas, unidas):
        fin = fin if fin is not None else ini + 30
        definicion = next((d for d, x in unidas.items() if x == e["id"]), None)
        if definicion:
            self.decidir(e, "usar", f"se une con la definición {definicion}: explicar primero, nombrar al final",
                         "ex01", "concepto")
            return None          # el concepto lo arma la definición
        if not rutas:
            self.decidir(e, "omitir", "explicación sin medios ni nombre que poner: la cuenta tu voz", "pocos efectos")
            return None
        m = {"tipo": "concepto", "inicio": ini, "fin": fin, "medios": [f"{r}@{k * 20}" for k, r in enumerate(rutas)]}
        self.decidir(e, "usar", "explicador con los medios de la escena", "ex01", "concepto")
        return dict(momento=m, papel="fondo", tramo=(ini, ini + max(4.0, fin - ini)))

    def _c_definicion(self, e, ini, fin, rutas, unidas):
        if not (e.get("termino") and e.get("definicion")):
            self.bloquear(e, "una definición necesita «termino» y «definicion»", "definicion")
            return None
        if not self.texto_unico(e, f"{e['termino']} {e['definicion']}"):
            return None
        m = {"tipo": "concepto", "termino": e["termino"], "definicion": e["definicion"]}
        imagen = next((r for r in rutas if Path(r).suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")), None)
        if imagen:
            m["imagen"] = imagen
        x = unidas.get(e["id"])
        if x:
            ex = next(d for d in self.doc["escenas"] if d.get("id") == x)
            ex_ini, _ = self.tiempos(ex)
            m["inicio"], m["fin"] = ex_ini, ini + DUR["tarjeta"]
            medios = self.recursos_de(ex)[0]
            if medios:
                m["medios"] = [f"{r}@{k * 20}" for k, r in enumerate(medios)]
                tramo = (ex_ini, ini + DUR["tarjeta"])
            else:          # sin medios sólo se ve la tarjeta del final
                tramo = (ini, ini + DUR["tarjeta"])
            self.decidir(e, "usar", f"nombre al final de la explicación {x}, con la tarjeta de siempre"
                         + (" e imagen" if imagen else ""), "ex01", "concepto")
        else:
            m["inicio"], m["fin"] = ini, ini + DUR["tarjeta"]
            tramo = (ini, ini + DUR["tarjeta"])
            self.decidir(e, "usar", "tarjeta de definición" + (" con imagen" if imagen else " sin imagen (no hay "
                         "una autorizada)"), "favoritas: definición con imagen de fondo", "concepto")
        return dict(momento=m, papel="fondo", tramo=tramo, pareja=x)

    def _c_revelacion(self, e, ini, fin, rutas, unidas):
        frase = e.get("frase") or e.get("locucion")
        if not frase:
            self.bloquear(e, "una revelación necesita la «frase» que se dice", "revelacion")
            return None
        if not self.texto_unico(e, frase):
            return None
        dur = max(DUR["frase_min"], 0.35 * len(frase.split()) + 1.2)
        m = {"tipo": "frase", "inicio": ini, "frase": frase}
        self.decidir(e, "usar", "frase destacada escrita mientras la dices", "ci02, favoritas", "frase")
        # la receta asoma el texto 0.35 s antes de la primera palabra, y armar lo pone de ini a ini + dur: el tramo
        # ocupado cubre ambos, o un gráfico corrido «tras la frase» la pisa en el plan
        return dict(momento=m, papel="fondo", tramo=(ini - 0.35, ini + dur))

    def _c_cita(self, e, ini, fin, rutas, unidas):
        if not e.get("texto"):
            self.bloquear(e, "una cita necesita su «texto»", "cita")
            return None
        if not self.texto_unico(e, e["texto"]):
            return None
        m = {"tipo": "cita", "inicio": ini, "texto": e["texto"], "autor": e.get("autor", "")}
        if "anunciada" in e:
            m["anunciada"] = bool(e["anunciada"])
        self.decidir(e, "usar", "cita con fondo desenfocado, según cómo la presenta el guion", "ci01, favoritas", "cita")
        return dict(momento=m, papel="fondo", tramo=(ini, ini + DUR["cita"]))

    def _c_profundidad(self, e, ini, fin, rutas, unidas):
        texto = e.get("texto", "")
        if not texto or len(texto.split()) > 2 or not self.texto_unico(e, texto):
            self.decidir(e, "omitir", "el texto detrás de ti es de una o dos palabras", "pe01")
            return None
        fin = fin if fin is not None else ini + 4.5
        m = {"tipo": "profundidad", "inicio": ini, "fin": fin, "texto": texto}
        self.decidir(e, "usar", "desenfoque y texto detrás a la vez", "pe01", "profundidad")
        return dict(momento=m, papel="fondo", tramo=(ini, fin))

    def _c_cierre(self, e, ini, fin, rutas, unidas):
        m = {"tipo": "cierre", "inicio": ini}
        frase = e.get("frase")
        if frase and self.texto_unico(e, frase):
            m["frase"] = frase
        self.decidir(e, "usar", "fundido a negro, la conclusión sobre el negro y la pantalla final", "cr01", "cierre")
        dur = self.doc.get("duracion_video")
        if dur is not None and float(dur) + 1e-6 < ini + (4.65 if frase else 0.8):
            self.bloquear(e, "el cierre no cabe antes del final medido del primer corte", "cr01")
            return None
        return dict(momento=m, papel="fondo", tramo=(ini + 1.15, ini + 4.65), fija=True)

    # ------------------------------------------------------------------------------------ densidad
    def densidad(self, cands: list[dict]) -> list[dict]:
        """Acepta por prioridad: un protagonista a la vez, textos de fondo separados y pocos rótulos por minuto."""
        aceptados: list[dict] = []
        for c in sorted(cands, key=lambda c: (not c.get("fija"), c["prioridad"])):
            while c is not None:
                motivo = self._choque(c, aceptados)
                if not motivo:
                    aceptados.append(c)
                    break
                e = {"id": c["escena"], "intencion": c["intencion"]}
                if c.get("alterno"):
                    self.decidir(e, "simplificar", f"{motivo}; queda la versión sencilla", "densidad")
                    c = dict(c["alterno"], escena=c["escena"], intencion=c["intencion"], prioridad=c["prioridad"])
                    self.decidir(e, "usar", c.get("motivo", "versión sencilla"), c.get("regla", "densidad"),
                                 c["momento"]["tipo"])
                    continue
                if c.get("obligatorio"):
                    self.bloquear(e, f"un elemento obligatorio no cabe: {motivo}", "cue obligatorio (T13)")
                else:
                    self.decidir(e, "omitir", motivo, "densidad")
                c = None
        return sorted(aceptados, key=lambda c: (c["tramo"][0] if c["momento"]["tipo"] != "apertura" else -1,
                                                c["escena"]))

    def _choque(self, c, aceptados) -> str:
        a0, a1 = c["tramo"]
        if a1 <= a0:
            return ""
        otros = [o for o in aceptados if o["tramo"][1] > o["tramo"][0] and o.get("pareja") != c["escena"]
                 and c.get("pareja") != o["escena"]]
        for o in otros:            # primero lo más grave: dos protagonistas a la vez
            b0, b1 = o["tramo"]
            if a0 < b1 and b0 < a1:
                return f"se pisa con {o['escena']} ({o['intencion']}), que tiene prioridad"
        for o in otros:
            b0, b1 = o["tramo"]
            if c["papel"] == "fondo" and o["papel"] == "fondo" and not (c.get("fija") or o.get("fija")):
                hueco = max(b0 - a1, a0 - b1)
                if hueco < R.SEPARACION_FONDOS:
                    return (f"queda a {hueco:.1f} s del texto de fondo de {o['escena']}; dos fondos tan seguidos se "
                            f"sienten repetidos (mínimo {R.SEPARACION_FONDOS:g} s)")
        if c["papel"] == "rotulo":
            cerca = [o for o in aceptados if o["papel"] == "rotulo" and abs(o["tramo"][0] - a0) < 30]
            if len(cerca) >= MAX_ROTULOS_POR_MINUTO:
                return f"ya hay {len(cerca)} rótulos en ese minuto"
        return ""

    def resumen(self) -> dict:
        """Lo que quedó de cada escena, en el orden del documento."""
        out = {}
        for e in self.doc.get("escenas") or []:
            ds = [d for d in self.decisiones if d["escena"] == e.get("id")]
            if any(d["decision"] == "bloquear" for d in ds):
                out[e.get("id")] = "bloqueada: " + next(d["motivo"] for d in ds if d["decision"] == "bloquear")
            elif ds and ds[-1]["decision"] == "omitir":
                out[e.get("id")] = "omitida: " + ds[-1]["motivo"]
            else:
                usados = [d["momento"] for d in ds if d["decision"] == "usar" and d["momento"]]
                simples = [d for d in ds if d["decision"] == "simplificar"]
                out[e.get("id")] = (f"{usados[-1]}" if usados else "sin capa") + (" (simplificada)" if simples else "")
        return out

    # -------------------------------------------------------------------------------------- salida
    def traducir(self) -> dict:
        if self.doc.get("contrato") != CONTRATO:
            raise Bloqueo(f"contrato «{self.doc.get('contrato')}» no soportado; este script lee «{CONTRATO}»")
        cands = self.candidatos()
        elegidos = self.densidad(cands)
        momentos = []
        for c in elegidos:
            m = dict(c["momento"])
            momentos.append(m)
        out = {k: self.doc[k] for k in ("video", "tema", "nombre", "rol", "formato", "musica", "duracion_video")
               if k in self.doc}
        out["marca"] = "senal"
        out["momentos"] = momentos
        out["escenas"] = {"contrato": CONTRATO, "revision": self.doc.get("revision"), "sha256": self.huella}
        return out


def traducir(doc: dict, base: Path, salida_dir: Path) -> tuple[dict | None, Traductor]:
    t = Traductor(doc, base, salida_dir)
    try:
        momentos = t.traducir()
    except Bloqueo as b:
        t.bloqueos.append(str(b))
        return None, t
    return (None if t.bloqueos else momentos), t


def main(argv=None):
    a = cli(__doc__, A("escenas", help="escenas.json (contrato escenas/0)"), A("-o", "--salida", default="momentos.json"),
            A("--plan", help="además arma el plan con armar y lo escribe aquí"),
            A("--palabras", help="palabras.json del primer corte (para armar: citas anunciadas)"),
            A("--validar", action="store_true", help="sólo revisa; no escribe momentos ni plan"), argv=argv)
    ruta = Path(a.escenas).resolve()
    doc = json.loads(ruta.read_text(encoding="utf-8"))
    salida = Path(a.salida).resolve()
    salida.parent.mkdir(parents=True, exist_ok=True)
    momentos, t = traducir(doc, ruta.parent, salida.parent)
    for d in t.decisiones:
        print(f"  {d['escena'] or '-':<6} {d['decision']:<12} {d['momento'] or '':<12} {d['motivo']}")
    for x in t.avisos:
        print("! " + x)
    resumen = t.resumen()
    print("\nResumen por escena:")
    for k, v in resumen.items():
        print(f"  {k:<6} {v}")
    informe = dict(ok=momentos is not None, escenas=str(ruta), sha256=t.huella, resumen=resumen,
                   decisiones=t.decisiones, bloqueos=t.bloqueos, avisos=t.avisos, costo=dict(llamadas_a_modelos=0))
    if not a.validar:
        dec = salida.with_name(salida.stem + ".decisiones.json")
        dec.write_text(json.dumps(informe, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(registrar_salida(str(dec)))
    if momentos is None:
        print("\n✗ Bloqueado:\n  " + "\n  ".join(t.bloqueos))
        raise SystemExit(1)
    if a.validar:
        print("\nTodo se puede traducir.")
        return
    salida.write_text(json.dumps(momentos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(registrar_salida(str(salida)))
    if a.plan:
        from montaje._base import cargar_palabras
        from montaje.armar import Armador
        d = dict(momentos)
        if a.palabras:
            d["palabras"] = a.palabras
        plan = Armador(d, cargar_palabras(a.palabras) if a.palabras else None).armar()
        Path(a.plan).write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(registrar_salida(a.plan))
        print("Siguiente paso: python -m recetas.combinaciones.ejecutar", a.plan, "--vista-previa")


if __name__ == "__main__":
    from montaje._base import correr
    correr(main)
