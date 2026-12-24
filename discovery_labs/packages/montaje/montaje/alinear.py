"""Alinea las anclas del guion con lo que de verdad se dijo en el primer corte, sin modelos y sin retranscribir.

Cada escena del guion trae un `ancla` (la frase con que empieza en la locución). Este script la busca en
`*_cortado.palabras.json` (las palabras con tiempos del video ya cortado que deja harness) y devuelve, por escena,
el intervalo en segundos del primer corte, la confianza, las palabras del ancla que no se dijeron (omisiones), las
que se dijeron de más (improvisación) y si el ancla aparece en más de un lugar (ambigüedad).

    python -m montaje.alinear guion.json corte_cortado.palabras.json -o escenas.json
    python -m montaje.alinear guion.json corte_cortado.palabras.json -o escenas.json --conocidos t.json

Cómo compara: minúsculas, sin acentos ni puntuación, y las cifras en una sola forma («setenta y tres por ciento»,
«73 %» y «73%» son lo mismo; «2.400», «2,400» y «dos mil cuatrocientos» también). Busca cada ancla completa
dentro de la transcripción (coincidencia local: el ancla entera, la transcripción por tramos) y luego elige, para
todas las escenas a la vez, la combinación en orden que mejor coincide. Así una frase repetida se resuelve por el
orden del guion cuando se puede.

Reglas:
- Una cifra dicha distinta a la del guion no cuenta como coincidencia.
- Si el ancla aparece dos veces seguidas (una retoma que quedó en el corte), se usa la última, como en T03.
- Si aparece en dos lugares que el orden no separa, es ambigua. Una escena crítica (cifra, revelación, cita,
  con claims, o marcada `critica`) ambigua, con la cifra omitida o dicha distinta, queda en «revisar» y sin
  tiempos, para que `intencion` la bloquee. Las demás se alinean y el aviso queda en el informe.
- Para resolver una a mano: `"ancla_en": 312.5` en la escena elige la aparición más cercana a ese segundo.
- Una escena con `inicio` escrito a mano no se toca.

Tiempos: todo sale en segundos del PRIMER CORTE, antes de poner el gancho al inicio (lo que lee `armar`). Además se
escribe `tiempos.montaje` (con el gancho ya puesto: primer corte + duración del gancho) para revisar en el MP4, y
si el ancla cae dentro del gancho se anota también dónde suena en la apertura. La apertura puede traer
`gancho_ancla` (la frase del gancho) en lugar de `gancho`; entonces el gancho es el intervalo de esa frase.

Salida: el mismo documento con `tiempos.primer_corte` y `alineacion` en cada escena, y `<salida>.alineacion.json`
con el detalle. Con `--conocidos` (`{"e3": 95.4, ...}`) mide la desviación mediana y p95 en milisegundos.
"""
from __future__ import annotations

import difflib
import json
import re
import statistics
import unicodedata
from pathlib import Path

from montaje._base import A, cargar_palabras, cli, registrar_salida

FICHA = dict(area="Combinaciones", nombre="Alinear la locución con el primer corte (guion → segundos reales)",
             nivel="Script", diferencial=True,
             resolve="Deja escenas.json con los segundos del primer corte; de ahí intencion, armar y ejecutar.",
             que="Busca la frase de cada escena en las palabras del video ya cortado y devuelve su intervalo, "
                 "confianza, omisiones y ambigüedades; una escena crítica dudosa queda para revisar.",
             prueba="montaje/ejemplos/guion_anclas.json "
                    "montaje/ejemplos/primer_corte.palabras.json -o {O}/escenas_alineadas.json")

CRITICAS = ("cifra", "revelacion", "cita")
MAX_ANCLA = 14            # palabras que se toman de `locucion` si la escena no trae `ancla`
CONFIANZA_MIN = 0.5       # por debajo, el ancla se da por no encontrada
PARECIDO = 0.85           # una segunda aparición con este puntaje relativo cuenta como alternativa
VENTANA_RETOMA = 20.0     # dos apariciones seguidas a menos de esto se tratan como retoma
CANDIDATOS = 6

# Puntajes de la coincidencia
IGUAL, PARECIDA, DISTINTA, CIFRA_DISTINTA = 2.0, 1.0, -1.0, -1.2
HUECO_ANCLA, HUECO_DICHO = -1.0, -0.4      # palabra del guion que no se dijo / palabra dicha de más

# ---------- normalización ----------

UNIDADES = {"cero": 0, "un": 1, "uno": 1, "una": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6,
            "siete": 7, "ocho": 8, "nueve": 9, "diez": 10, "once": 11, "doce": 12, "trece": 13, "catorce": 14,
            "quince": 15, "dieciseis": 16, "diecisiete": 17, "dieciocho": 18, "diecinueve": 19, "veinte": 20,
            "veintiun": 21, "veintiuno": 21, "veintiuna": 21, "veintidos": 22, "veintitres": 23,
            "veinticuatro": 24, "veinticinco": 25, "veintiseis": 26, "veintisiete": 27, "veintiocho": 28,
            "veintinueve": 29}
DECENAS = {"treinta": 30, "cuarenta": 40, "cincuenta": 50, "sesenta": 60, "setenta": 70, "ochenta": 80,
           "noventa": 90}
CENTENAS = {"cien": 100, "ciento": 100, "doscientos": 200, "doscientas": 200, "trescientos": 300,
            "trescientas": 300, "cuatrocientos": 400, "cuatrocientas": 400, "quinientos": 500, "quinientas": 500,
            "seiscientos": 600, "seiscientas": 600, "setecientos": 700, "setecientas": 700, "ochocientos": 800,
            "ochocientas": 800, "novecientos": 900, "novecientas": 900}
MILES = {"mil": 1000, "millon": 1_000_000, "millones": 1_000_000}
NUMERICAS = set(UNIDADES) | set(DECENAS) | set(CENTENAS) | set(MILES)


def sin_acentos(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def _cifra(texto: str) -> str:
    """«2.400», «2,400», «2400» → 2400; «3,5» y «3.5» → 3.5."""
    partes = re.split(r"[.,]", texto)
    if len(partes) > 1 and all(len(p) == 3 for p in partes[1:]):
        return str(int("".join(partes)))
    if len(partes) == 2:
        return _canon(float(f"{partes[0]}.{partes[1]}"))
    return str(int("".join(partes)))


def _canon(v: float) -> str:
    return str(int(v)) if float(v).is_integer() else f"{v:g}"


def _palabras_crudas(texto: str) -> list[str]:
    t = sin_acentos(texto.lower()).replace("%", " % ")
    t = t.replace("*", "")
    return re.findall(r"\d+(?:[.,]\d+)*|%|[a-zñ]+", t)


def _numero(palabras: list[str], i: int) -> tuple[float | None, int]:
    """Lee un número escrito con palabras desde i. Devuelve (valor, palabras usadas)."""
    total, actual, j, usado = 0, 0, i, 0
    ultimo = None   # tipo de la última pieza: u, d, c, m
    while j < len(palabras):
        w = palabras[j]
        if w == "y" and ultimo == "d" and j + 1 < len(palabras) and palabras[j + 1] in UNIDADES:
            j += 1
            continue
        if w in UNIDADES and ultimo in (None, "d", "c", "m"):
            if ultimo == "d" and UNIDADES[w] >= 10:
                break
            actual += UNIDADES[w]
            ultimo = "u"
        elif w in DECENAS and ultimo in (None, "c", "m"):
            actual += DECENAS[w]
            ultimo = "d"
        elif w in CENTENAS and ultimo in (None, "m"):
            actual += CENTENAS[w]
            ultimo = "c"
        elif w in MILES and ultimo != "m" or (w in ("millon", "millones") and ultimo == "m"):
            base = MILES[w]
            if base == 1000:
                total += (actual or 1) * 1000
            else:
                total = (total + (actual or 1)) * base
            actual = 0
            ultimo = "m"
        else:
            break
        j += 1
        usado = j - i
    if not usado:
        return None, 0
    return total + actual, usado


def tokens_con_origen(piezas: list[str]) -> list[tuple[str, int, int]]:
    """Tokens comparables de varias piezas de texto (p. ej. las palabras de la transcripción), cada uno con la
    primera y la última pieza de donde sale: «setenta» «y» «tres» «por» «ciento» → ('73', 0, 2), ('%', 3, 4)."""
    crudas, de = [], []
    for k, pieza in enumerate(piezas):
        for w in _palabras_crudas(pieza):
            crudas.append(w)
            de.append(k)
    salida, i = [], 0
    while i < len(crudas):
        w, a = crudas[i], de[i]
        if w == "por" and i + 1 < len(crudas) and crudas[i + 1] == "ciento":
            salida.append(("%", a, de[i + 1]))
            i += 2
            continue
        if w == "porciento":
            salida.append(("%", a, a))
            i += 1
            continue
        if w[0].isdigit():
            valor, i = _cifra(w), i + 1
        elif w in NUMERICAS:
            # «un» suelto es artículo, salvo que siga algo numérico («un millón», «un mil»)
            if w in ("un", "una", "uno") and not (i + 1 < len(crudas) and crudas[i + 1] in MILES):
                salida.append((w, a, a))
                i += 1
                continue
            v, n = _numero(crudas, i)
            i += n
            valor = _canon(v)
        else:
            salida.append((w, a, a))
            i += 1
            continue
        # decimales dichos: «tres coma cinco», «tres punto cinco»
        if i + 1 < len(crudas) and crudas[i] in ("coma", "punto") and (crudas[i + 1][0].isdigit()
                                                                        or crudas[i + 1] in NUMERICAS):
            dec, n = (crudas[i + 1], 1) if crudas[i + 1][0].isdigit() else (None, 1)
            if dec is None:
                v, n = _numero(crudas, i + 1)
                dec = _canon(v)
            valor = _canon(float(f"{valor}.{dec}"))
            i += 1 + n
        salida.append((valor, a, de[i - 1]))
    return salida


def tokens(texto: str) -> list[str]:
    """Palabras comparables: sin acentos, cifras en una sola forma ('73', '%', '3.5')."""
    return [t for t, _, _ in tokens_con_origen([texto])]


def es_cifra(t: str) -> bool:
    return bool(t) and t[0].isdigit()


def parecido(a: str, b: str) -> float:
    if a == b:
        return IGUAL
    if es_cifra(a) or es_cifra(b):
        return CIFRA_DISTINTA if es_cifra(a) and es_cifra(b) else DISTINTA
    if min(len(a), len(b)) >= 4 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.8:
        return PARECIDA
    return DISTINTA


# ---------- coincidencia de un ancla ----------

def coincidencias(ancla: list[str], dicho: list[str]) -> list[dict]:
    """El ancla completa contra cualquier tramo de lo dicho. Devuelve las mejores apariciones que no se pisan."""
    m, n = len(ancla), len(dicho)
    if not m or not n:
        return []
    # D[i][j]: mejor puntaje alineando ancla[:i] con un tramo de dicho que termina en j
    D = [[0.0] * (n + 1) for _ in range(m + 1)]
    P = [[0] * (n + 1) for _ in range(m + 1)]     # 1 diagonal, 2 hueco del ancla, 3 dicho de más
    for i in range(1, m + 1):
        D[i][0] = D[i - 1][0] + HUECO_ANCLA
        P[i][0] = 2
        a = ancla[i - 1]
        fila, previa = D[i], D[i - 1]
        for j in range(1, n + 1):
            diag = previa[j - 1] + parecido(a, dicho[j - 1])
            arriba = previa[j] + HUECO_ANCLA
            izq = fila[j - 1] + HUECO_DICHO
            if diag >= arriba and diag >= izq:
                fila[j], P[i][j] = diag, 1
            elif arriba >= izq:
                fila[j], P[i][j] = arriba, 2
            else:
                fila[j], P[i][j] = izq, 3
    finales = sorted(range(1, n + 1), key=lambda j: -D[m][j])
    vistas, salida = [], []
    for j in finales:
        if D[m][j] <= 0 or len(salida) >= CANDIDATOS:
            break
        detalle = _recorrer(P, ancla, dicho, m, j)
        if detalle is None:
            continue
        a, b = detalle["desde"], detalle["hasta"]
        if any(a < y and x < b for x, y in vistas):
            continue
        vistas.append((a, b))
        detalle["puntaje"] = D[m][j]
        detalle["confianza"] = round(max(0.0, D[m][j]) / (IGUAL * m), 3)
        salida.append(detalle)
    return salida


def _recorrer(P, ancla, dicho, i, j) -> dict | None:
    omitidas, de_mas, distintas, hasta = [], [], [], None
    primero = None
    while i > 0:
        p = P[i][j]
        if p == 1:
            if es_cifra(ancla[i - 1]) and dicho[j - 1] != ancla[i - 1]:
                distintas.append({"guion": ancla[i - 1], "dicho": dicho[j - 1]})
            elif parecido(ancla[i - 1], dicho[j - 1]) < 0:
                omitidas.append(ancla[i - 1])
                de_mas.append(dicho[j - 1])
            primero = j - 1
            if hasta is None:
                hasta = j
            i, j = i - 1, j - 1
        elif p == 2:
            omitidas.append(ancla[i - 1])
            i -= 1
        else:
            if hasta is not None:          # lo dicho de más al final no forma parte del ancla
                de_mas.append(dicho[j - 1])
            j -= 1
    if primero is None:
        return None
    return dict(desde=primero, hasta=hasta, omitidas=omitidas[::-1], de_mas=de_mas[::-1], distintas=distintas[::-1])


# ---------- todas las escenas a la vez ----------

def elegir_en_orden(listas: list[list[dict]]) -> list[int | None]:
    """Para cada ancla, el índice de su aparición elegida (o None) tal que todas queden en orden y sumen más."""
    items = [(k, c) for k, cands in enumerate(listas) for c in range(len(cands))]
    mejor, previo = {}, {}
    for k, c in items:
        cand = listas[k][c]
        base, de = 0.0, None
        for (k2, c2), v in mejor.items():
            if k2 < k and listas[k2][c2]["hasta"] <= cand["desde"] and v > base:
                base, de = v, (k2, c2)
        mejor[(k, c)] = base + cand["confianza"]
        previo[(k, c)] = de
    elegidas: list[int | None] = [None] * len(listas)
    if not mejor:
        return elegidas
    actual = max(mejor, key=lambda x: (mejor[x], -x[0]))
    while actual is not None:
        elegidas[actual[0]] = actual[1]
        actual = previo[actual]
    return elegidas


class Alineador:
    def __init__(self, doc: dict, palabras: list[dict]):
        self.doc = doc
        self.palabras = palabras
        # cada palabra dicha puede dar 0, 1 o más tokens («73%» → 73, %); se guarda de qué palabra viene cada uno
        trio = tokens_con_origen([p["palabra"] for p in palabras])
        self.dicho = [t for t, _, _ in trio]
        self.origen = [(a, b) for _, a, b in trio]
        self.avisos: list[str] = []

    def ancla_de(self, e: dict) -> tuple[str | None, str]:
        """El ancla del cuerpo de la escena (también la apertura: su cuerpo se dice en orden como las demás).
        El gancho (`gancho_ancla`) se alinea aparte."""
        if e.get("ancla"):
            return e["ancla"], "ancla"
        if e.get("locucion"):
            return " ".join(str(e["locucion"]).split()[:MAX_ANCLA]), "locucion"
        return None, ""

    @staticmethod
    def critica(e: dict, gancho: bool = False) -> bool:
        return gancho or bool(e.get("critica")) or e.get("intencion") in CRITICAS or bool(e.get("claims"))

    def intervalo(self, c: dict) -> tuple[float, float]:
        a = self.palabras[self.origen[c["desde"]][0]]
        b = self.palabras[self.origen[c["hasta"] - 1][1]]
        return round(a["inicio"], 3), round(b["fin"], 3)

    def alinear(self) -> tuple[dict, list[dict]]:
        escenas = self.doc.get("escenas") or []
        ids = [e.get("id") for e in escenas]
        if len(set(ids)) != len(ids) or None in ids:
            raise ValueError("Cada escena necesita un id único.")
        pendientes, aperturas = [], []      # (posición en escenas, tokens del ancla)
        for pos, e in enumerate(escenas):
            texto, _ = self.ancla_de(e)
            if texto and "inicio" not in e:
                pendientes.append((pos, tokens(texto)))
            if e.get("intencion") == "apertura" and e.get("gancho_ancla"):
                # el gancho se toma de cualquier punto del video: no entra en el orden de las escenas
                aperturas.append((pos, tokens(e["gancho_ancla"])))
        listas = [coincidencias(t, self.dicho) for _, t in pendientes]
        listas = [[c for c in cands if c["confianza"] >= CONFIANZA_MIN] for cands in listas]
        elegidas = elegir_en_orden(listas)

        # límites que deja el orden: cada ancla puede moverse entre la anterior y la siguiente elegidas
        resultado = {pos: None for pos, _ in pendientes}
        for k, (pos, toks) in enumerate(pendientes):
            antes = max((listas[x][elegidas[x]]["hasta"] for x in range(k) if elegidas[x] is not None), default=0)
            despues = min((listas[x][elegidas[x]]["desde"] for x in range(k + 1, len(pendientes))
                           if elegidas[x] is not None), default=len(self.dicho))
            resultado[pos] = self._decidir(escenas[pos], toks, listas[k], elegidas[k], antes, despues)
        self.ganchos = {}
        for pos, toks in aperturas:
            cands = [c for c in coincidencias(toks, self.dicho) if c["confianza"] >= CONFIANZA_MIN]
            mejor = max(range(len(cands)), key=lambda c: cands[c]["confianza"]) if cands else None
            self.ganchos[pos] = self._decidir(escenas[pos], toks, cands, mejor, 0, len(self.dicho), gancho=True)

        informe = []
        gancho = self._gancho(escenas, resultado)
        for pos, e in enumerate(escenas):
            info = self._escribir(e, resultado.get(pos), pos, escenas, resultado, gancho)
            informe.append(info)
        return self.doc, informe

    def _decidir(self, e, toks, cands, elegida, antes, despues, gancho=False) -> dict:
        r = dict(tokens=len(toks), candidatos=[dict(zip(("inicio", "fin"), self.intervalo(c)),
                                                    confianza=c["confianza"]) for c in cands])
        if elegida is None:
            r.update(estado="no_encontrada", motivo="el ancla no aparece en el primer corte con confianza suficiente")
            return r
        c = cands[elegida]
        posibles = [x for x in cands if x["desde"] >= antes and x["hasta"] <= despues and x is not c
                    and x["confianza"] >= PARECIDO * c["confianza"]]
        manual = e.get("ancla_en")
        if manual is not None:
            todas = [c] + posibles
            c = min(todas, key=lambda x: abs(self.intervalo(x)[0] - float(manual)))
            r.update(estado="resuelta", motivo=f"elegida a mano cerca de {float(manual):.1f} s")
            posibles = []
        elif posibles:
            grupo = sorted([c] + posibles, key=lambda x: x["desde"])
            seguidas = all(self.intervalo(b)[0] - self.intervalo(a)[1] <= VENTANA_RETOMA
                           for a, b in zip(grupo, grupo[1:]))
            if seguidas:
                c = max(grupo, key=lambda x: x["desde"])
                r.update(estado="alineada", motivo=f"se dijo {len(grupo)} veces seguidas (retoma): se usa la última",
                         retoma=True)
                posibles = []
            else:
                r.update(estado="ambigua", motivo="aparece en " + ", ".join(
                    f"{self.intervalo(x)[0]:.1f} s" for x in grupo) + "; el orden del guion no decide")
        if "estado" not in r:
            r.update(estado="alineada", motivo="")
        ini, fin = self.intervalo(c)
        r.update(ancla=[ini, fin], confianza=c["confianza"],
                 omisiones=c["omitidas"], dichas_de_mas=c["de_mas"], cifras_distintas=c["distintas"])
        if r["estado"] == "ambigua":
            r["confianza"] = round(c["confianza"] * 0.5, 3)
        problemas = []
        if r["estado"] == "ambigua":
            problemas.append("ambigua")
        if any(es_cifra(t) for t in c["omitidas"]):
            problemas.append("se omitió la cifra " + ", ".join(t for t in c["omitidas"] if es_cifra(t)))
        if c["distintas"]:
            problemas.append("la cifra se dijo distinta (" + ", ".join(
                f"guion {d['guion']}, dicho {d['dicho']}" for d in c["distintas"]) + ")")
        if problemas and self.critica(e, gancho):
            r.update(estado="revisar", motivo="escena crítica: " + "; ".join(problemas)
                     + (f" ({r['motivo']})" if r["motivo"] and "ambigua" in problemas else ""))
        elif problemas and r["estado"] != "ambigua":
            r["motivo"] = "; ".join(problemas)
        return r

    def _gancho(self, escenas, resultado) -> tuple[float, float] | None:
        for pos, e in enumerate(escenas):
            if e.get("intencion") != "apertura":
                continue
            r = getattr(self, "ganchos", {}).get(pos)
            if r and r.get("estado") in ("alineada", "resuelta"):
                return tuple(r["ancla"])
            if e.get("gancho"):
                return float(e["gancho"][0]), float(e["gancho"][1])
        return None

    def _escribir(self, e, r, pos, escenas, resultado, gancho) -> dict:
        info = dict(id=e["id"], intencion=e.get("intencion"))
        rg = getattr(self, "ganchos", {}).get(pos)
        if rg is not None:                     # el gancho de la apertura, aparte de su cuerpo
            info["gancho_alineacion"] = {k: v for k, v in rg.items() if k != "tokens"}
            e["gancho_alineacion"] = dict(estado=rg["estado"], confianza=rg.get("confianza", 0.0),
                                          motivo=rg["motivo"])
            if rg["estado"] in ("alineada", "resuelta"):
                e["gancho"] = list(rg["ancla"])
                info["gancho"] = list(rg["ancla"])
            else:
                e.pop("gancho", None)
        if "inicio" in e:
            info.update(estado="manual", motivo="trae inicio escrito a mano; no se toca")
            return info
        if r is None:
            if e.get("intencion") != "apertura":
                info.update(estado="sin_ancla", motivo="no trae ancla ni locución")
            elif rg is not None:
                info.update(estado=rg["estado"], motivo="gancho: " + (rg["motivo"] or "alineado"))
            else:
                info.update(estado="sin_ancla", motivo="la apertura sin ancla va al inicio; no necesita tiempos")
            return info
        info.update({k: v for k, v in r.items() if k != "tokens"})
        al = dict(estado=r["estado"], confianza=r.get("confianza", 0.0), motivo=r["motivo"])
        for k in ("omisiones", "dichas_de_mas", "cifras_distintas"):
            if r.get(k):
                al[k] = r[k]
        e["alineacion"] = al
        tiempos = e.setdefault("tiempos", {})
        if r["estado"] not in ("alineada", "resuelta", "ambigua"):
            tiempos.pop("primer_corte", None)
            tiempos.pop("montaje", None)
            return info
        ini = r["ancla"][0]
        fin = self._fin(e, pos, escenas, resultado)
        tiempos["primer_corte"] = [ini, fin]
        info["primer_corte"] = [ini, fin]
        if gancho:
            dur = round(gancho[1] - gancho[0], 3)
            tiempos["montaje"] = [round(ini + dur, 3), round(fin + dur, 3) if fin is not None else None]
            info["montaje"] = tiempos["montaje"]
            if gancho[0] <= ini < gancho[1] and e.get("intencion") != "apertura":
                tiempos["en_gancho"] = round(ini - gancho[0], 3)
                info["en_gancho"] = tiempos["en_gancho"]
                self.avisos.append(f"{e['id']}: su ancla está dentro del gancho; también suena en la apertura, "
                                   f"a {tiempos['en_gancho']:.2f} s del inicio")
        return info

    def _fin(self, e, pos, escenas, resultado) -> float | None:
        """Hasta donde empieza la siguiente escena alineada (o el fin de lo dicho)."""
        if e.get("ancla_fin"):
            toks = tokens(e["ancla_fin"])
            ini_ancla = resultado[pos]["ancla"][1]
            cands = [c for c in coincidencias(toks, self.dicho) if c["confianza"] >= CONFIANZA_MIN
                     and self.intervalo(c)[0] >= ini_ancla]
            if cands:
                return self.intervalo(min(cands, key=lambda c: c["desde"]))[1]
            self.avisos.append(f"{e['id']}: no encontré su ancla_fin; la escena llega hasta la siguiente")
        for sig in escenas[pos + 1:]:
            if sig.get("intencion") == "apertura":
                continue
            if "inicio" in sig:
                return float(sig["inicio"])
            r = resultado.get(escenas.index(sig))
            if r and r.get("estado") in ("alineada", "resuelta", "ambigua"):
                return r["ancla"][0]
        return round(self.palabras[-1]["fin"], 3) if self.palabras else None


def desviaciones(informe: list[dict], conocidos: dict) -> dict:
    ms = []
    por_escena = {}
    for i in informe:
        if i["id"] in conocidos and i.get("primer_corte"):
            d = abs(i["primer_corte"][0] - float(conocidos[i["id"]])) * 1000
            ms.append(d)
            por_escena[i["id"]] = round(d, 1)
    if not ms:
        return dict(n=0)
    orden = sorted(ms)
    p95 = orden[min(len(orden) - 1, int(round(0.95 * (len(orden) - 1))))]
    return dict(n=len(ms), mediana_ms=round(statistics.median(ms), 1), p95_ms=round(p95, 1),
                maxima_ms=round(max(ms), 1), por_escena=por_escena)


def resumen(informe: list[dict]) -> dict:
    cuenta = {}
    for i in informe:
        cuenta[i["estado"]] = cuenta.get(i["estado"], 0) + 1
    return cuenta


def main(argv=None):
    a = cli(__doc__, A("guion", help="escenas con anclas (contrato escenas/0)"),
            A("palabras", help="*_cortado.palabras.json del primer corte"),
            A("-o", "--salida", default="escenas_alineadas.json"),
            A("--conocidos", help="JSON {id: segundo real} para medir la desviación"), argv=argv)
    doc = json.loads(Path(a.guion).read_text(encoding="utf-8"))
    palabras = cargar_palabras(a.palabras)
    al = Alineador(doc, palabras)
    salida_doc, informe = al.alinear()
    salida = Path(a.salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    for i in informe:
        t = i.get("primer_corte") or i.get("gancho")
        tt = f"{t[0]:7.2f}–{t[1]:7.2f}" if t and t[1] is not None else (f"{t[0]:7.2f}–   fin " if t else " " * 15)
        print(f"  {i['id']:<6} {i['estado']:<13} {tt}  {i.get('confianza', ''):<5} {i.get('motivo', '')}")
    for x in al.avisos:
        print("! " + x)
    res = resumen(informe)
    datos = dict(palabras=str(a.palabras), resumen=res, escenas=informe, avisos=al.avisos,
                 costo=dict(llamadas_a_modelos=0, retranscripcion=False))
    if a.conocidos:
        datos["desviacion"] = desviaciones(informe, json.loads(Path(a.conocidos).read_text(encoding="utf-8")))
        d = datos["desviacion"]
        if d["n"]:
            print(f"\nDesviación sobre {d['n']} tiempos conocidos: mediana {d['mediana_ms']} ms, p95 {d['p95_ms']} ms")
    salida.write_text(json.dumps(salida_doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    det = salida.with_name(salida.stem + ".alineacion.json")
    det.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("\n" + ", ".join(f"{k}: {v}" for k, v in res.items()))
    print(registrar_salida(str(salida)))
    print(registrar_salida(str(det)))
    if res.get("revisar"):
        print("Hay escenas para revisar: quedan sin tiempos y `intencion` las bloquea hasta resolverlas "
              "(con `ancla_en` o `inicio`).")


if __name__ == "__main__":
    main()
