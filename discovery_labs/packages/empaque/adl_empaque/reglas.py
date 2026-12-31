"""Reglas fijas para un par título + texto de miniatura. Sin red ni modelos.

Dicen qué está mal, no qué es bueno: que un título pase no significa que alguien le vaya a dar clic.
"""
import csv
import re
from functools import lru_cache
from pathlib import Path

from .comun import P07, ErrorEmpaque, aplanar, duracion, guion, locucion, palabras, parecido, plano, raices, segundo_de

MOTIVOS = ("persona", "secreto", "misterio", "reto", "contraste", "espejo", "consecuencia", "anomalia", "decision", "promesa")
CAMPOS = ("id", "titulo", "texto", "idea_visual", "aporta", "linea_apertura", "linea_pago")
APERTURA_S = 30
CLICHES = ("no vas a creer", "no creeras", "nadie te cuenta", "nadie te dice", "lo que no te dicen", "la verdad sobre",
           "la verdad detras", "todo lo que debes saber", "todo lo que necesitas saber", "cambiara para siempre",
           "cambiara tu vida", "te va a sorprender", "te sorprendera", "increible", "impactante", "alucinante", "brutal",
           "el futuro ya esta aqui", "tendencia o ruido", "sin complicarte", "guia definitiva", "una mejor forma de explicar",
           "que vigilar", "revolucionara", "revolucionario")
ETIQUETAS = re.compile(r"(?i:[A-Za-z]+_[A-Za-z_]+|\{[^}]*\}|\[[^\]]*\]|<[^>]*>|(?-i:\bTODO:|\bTBD\b|\bQ-[A-Z])|\bBR-?\d|\btema clave\b|"
                       r"\b(?:evergreen|repackage|clickbait|hook|payoff|placeholder)\b)")


@lru_cache
def palabras_p07():
    """Las palabras que ya prohíbe P07. Se leen de su código para no tener dos listas."""
    m = re.search(r"/((?:[\wáéíóúñ]+\|){4,}[\wáéíóúñ]+)/iu\.test\(title", P07.read_text("utf-8"))
    if not m:
        raise ErrorEmpaque("no encontré la lista de palabras de P07 (story/index.cjs, función pack); ¿cambió?")
    return tuple(m[1].split("|"))


def titulos_reales(ruta):
    """Títulos publicados de ytb_history (latest_title_metrics.csv). Solo para detectar copias, no para predecir clics."""
    with Path(ruta).open(encoding="utf-8", newline="") as f:
        return [(fila["title"], fila.get("channel_name", "")) for fila in csv.DictReader(f) if fila.get("title")]


def _revisar_par(par, entrada, g, reales):
    e, a = [], []
    faltan = [c for c in CAMPOS if not str(par.get(c) or "").strip()]
    if faltan:
        return [f"faltan campos: {', '.join(faltan)}"], a, {}
    titulo, texto = par["titulo"].strip(), par["texto"].strip()
    junto = plano(f"{titulo} {texto}")
    if len(titulo) >= 60:
        e.append(f"el título mide {len(titulo)} caracteres; tiene que medir menos de 60")
    n = sum(any(c.isalnum() for c in w) for w in texto.split())  # «12.7» se lee como una palabra
    if not 1 <= n <= 4:
        e.append(f"el texto de la miniatura tiene {n} palabras; van de 1 a 4")
    if raices(texto) and raices(texto) <= raices(titulo) or aplanar(texto) == aplanar(titulo):
        e.append("el texto de la miniatura repite el título; tiene que agregar algo")
    m = ETIQUETAS.search(f"{titulo} {texto}")
    if m:
        e.append(f"se coló una etiqueta interna: «{m[0]}»")
    e += [f"suena a cliché: «{c}»" for c in CLICHES if c in junto]
    e += [f"P07 no permite «{w}»: promete de más" for w in palabras_p07() if re.search(rf"\b{plano(w)}\b", junto)]
    gritos = [w for w in palabras(titulo) if len(w) > 3 and w.isupper()]
    if gritos:
        e.append(f"mayúsculas de grito en el título: {', '.join(gritos)}")
    if entrada["modo"] == "pregunta" and not (re.fullmatch(r"¿.+\?", titulo) and re.fullmatch(r"¿.+\?", texto)):
        e.append("este episodio solo admite preguntas: título y texto van entre ¿ y ?")
    dicho = locucion(g) + "\n" + "\n".join(str(v) for c in g.claims.values() for v in c.values())
    e += [f"la cifra {c} no está en el guion" for c in guion._cifras(f"{titulo} {texto}") if not guion._respalda(c, [dicho])]
    for v in entrada.get("vetos", []):
        if re.search(plano(v["patron"]), junto):
            e.append(f"veto del episodio: {v['motivo']}")
    abre, paga, total = segundo_de(g, par["linea_apertura"]), segundo_de(g, par["linea_pago"]), duracion(g)
    if abre is None:
        e.append("la línea de apertura no está en el guion, palabra por palabra")
    elif abre > APERTURA_S:
        e.append(f"la apertura toca la promesa hasta el segundo {abre:.0f}; tiene que ser antes del {APERTURA_S}")
    if paga is None:
        e.append("la línea que paga la promesa no está en el guion, palabra por palabra")
    elif paga < 0.4 * total:
        a.append(f"se paga en el minuto {paga / 60:.1f} de {total / 60:.1f}; quien vino por eso se puede ir a la mitad")
    copia = max(((parecido(titulo, t), t, c) for t, c in reales), default=(0, "", ""))
    if copia[0] >= 0.75 and len(raices(titulo)) > 2:
        e.append(f"se parece demasiado a un título publicado: «{copia[1]}» ({copia[2]})")
    return e, a, {"apertura_s": abre, "pago_s": paga, "caracteres": len(titulo), "palabras_texto": n}


def revisar(entrada, g, pares, reales=(), contra=()):
    """Una fila por par con errores, avisos y medidas. `contra` son pares ya aceptados con los que no puede coincidir."""
    filas, vistos = [], [(p["titulo"], f"{p['id']} de la línea base") for p in contra]
    ids = [p.get("id") for p in pares]
    for par in pares:
        errores, avisos, medidas = _revisar_par(par, entrada, g, reales)
        if ids.count(par.get("id")) > 1:
            errores.append(f"id repetido: {par.get('id')}")
        for otro, quien in vistos:
            if par.get("titulo") and parecido(par["titulo"], otro) > 0.6:
                errores.append(f"dice casi lo mismo que {quien}: «{otro}»")
        if par.get("titulo"):
            vistos.append((par["titulo"], par.get("id")))
        filas.append({"id": par.get("id"), "titulo": par.get("titulo"), "texto": par.get("texto"), "errores": errores,
                      "avisos": avisos, **medidas})
    return filas


def revisar_angulos(pares):
    """Que los seis ángulos sean de verdad distintos, no el mismo con otras palabras."""
    errores = []
    if len(pares) != 6:
        errores.append(f"son {len(pares)} ángulos; tienen que ser 6")
    raros = [p.get("motivo") for p in pares if p.get("motivo") not in MOTIVOS]
    if raros:
        errores.append(f"motivo desconocido: {', '.join(map(str, raros))}. Usa: {', '.join(MOTIVOS)}")
    if len({p.get("motivo") for p in pares}) < 5:
        errores.append("se repiten los motivos: hacen falta al menos 5 distintos entre los 6 ángulos")
    for i, p in enumerate(pares):
        for q in pares[:i]:
            if parecido(p.get("pregunta", ""), q.get("pregunta", "")) > 0.5:
                errores.append(f"{p['id']} y {q['id']} le hacen la misma pregunta al espectador")
            if p.get("linea_pago") and p.get("linea_pago") == q.get("linea_pago"):
                errores.append(f"{p['id']} y {q['id']} se pagan con la misma línea")
    return errores


def elegir(pares, filas, cuantos):
    """Los que pasan, primero los que no tienen avisos y luego en el orden en que los puso su autor, sin repetir motivo."""
    por_id = {f["id"]: f for f in filas}
    limpios = [p for p in pares if not por_id[p["id"]]["errores"]]
    limpios.sort(key=lambda p: len(por_id[p["id"]]["avisos"]))
    elegidos = []
    for p in limpios:
        if len(elegidos) < cuantos and (not p.get("motivo") or p["motivo"] not in {x.get("motivo") for x in elegidos}):
            elegidos.append(p)
    if len(elegidos) < cuantos:
        raise ErrorEmpaque(f"solo pasan {len(elegidos)} pares y hacen falta {cuantos}; corrige los errores y repite")
    return elegidos
