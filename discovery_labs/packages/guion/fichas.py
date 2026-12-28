"""Escribe un guion escena por escena, con una ficha corta cada vez. Pensado para modelos sencillos.

    python discovery_labs/packages/guion/fichas.py validar PLAN.json
    python discovery_labs/packages/guion/fichas.py siguiente PLAN.json CARPETA
    python discovery_labs/packages/guion/fichas.py unir PLAN.json CARPETA -o guion.md

El plan lo decide JC o un modelo avanzado: el hilo, las escenas y los datos de cada una. Después el trabajo es un ciclo:
`siguiente` muestra una ficha; se escribe CARPETA/<id>.txt con solo la locución; se repite. Si algo falla, muestra la
corrección exacta de esa escena. Tras tres versiones fallidas de una escena, manda pedir ayuda en vez de insistir.

No usa red ni modelos. Que una escena pase quiere decir que respeta su ficha, no que sea buena ni que esté aprobada.
"""
import argparse
import contextlib
import hashlib
import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
spec = importlib.util.spec_from_file_location("guion_fichas", AQUI / "skill/scripts/guion.py")
G = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = G
spec.loader.exec_module(G)

INTENTOS = 3
MARGEN = 0.2
VOZ = ("Habla como en una plática: español de México, «tú», frases cortas y de largo distinto.",
       "Escribe solo lo que se dice en voz alta. Sin títulos, listas, acotaciones ni comillas alrededor.",
       "Usa únicamente los datos de esta ficha. Si te falta uno, no lo inventes: escribe sin él.",
       "No anuncies la estructura («ahora veremos», «en esta parte»). No expliques la moraleja.",
       "Un dato lo dice quien lo dijo. No se lo pases a otra persona.")

NUM = {p: i for i, p in enumerate(
    "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete "
    "dieciocho diecinueve veinte veintiuno veintidos veintitres veinticuatro veinticinco veintiseis veintisiete "
    "veintiocho veintinueve".split())}
NUM.update({p: 10 * i for i, p in enumerate("treinta cuarenta cincuenta sesenta setenta ochenta noventa".split(), 3)})
NUM.update({p: 100 * i for i, p in enumerate(
    "cien doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos".split(), 1)})
NUM.update(un=1, una=1, veintiun=21, ciento=100, doscientas=200, trescientas=300, cuatrocientas=400, quinientas=500,
           seiscientas=600, setecientas=700, ochocientas=800, novecientas=900)


def numeros(texto):
    """Las cantidades del texto, con cifras o con letras, como números."""
    plano = re.sub(r"\bpor cien(to)?\b", " % ", G._plano(texto))
    lista, total, parte, abierto, tras_y = [], 0, 0, False, False
    fichas = re.findall(r"\d+(?:[.,]\d+)*|[^\W\d_]+|[.;:?!]", plano)
    for k, f in enumerate([*fichas, ""]):
        v = NUM.get(f)
        if v is not None and abierto and parte and not ((parte % 100 == 0 and v < 100) or (tras_y and v < 10)):
            lista.append(total + parte)          # «uno. Noventa»: son dos cantidades, no una
            total, parte = 0, 0
        if v is not None:
            parte, abierto, tras_y = parte + v, True, False
        elif f == "mil":
            total, parte, abierto = total + (parte or 1) * 1000, 0, True
        elif f == "y" and abierto and parte % 100 >= 30 and parte % 10 == 0 and NUM.get(fichas[k + 1:k + 2][0] if
                                                                                      fichas[k + 1:] else "", 99) < 10:
            tras_y = True
        else:
            if abierto:
                lista.append(total + parte)
            total, parte, abierto, tras_y = 0, 0, False, False
            if f[:1].isdigit():
                f = re.sub(r",(?=\d{3}(?:\D|$))", "", f).replace(",", ".")
                with contextlib.suppress(ValueError):
                    lista.append(float(f))
            else:
                lista.append(f)
    salida = set()
    for k, x in enumerate(lista):
        if isinstance(x, str):
            continue
        if k + 2 < len(lista) and lista[k + 1] == "punto" and not isinstance(lista[k + 2], str):
            salida.add(float(f"{x:g}.{lista[k + 2]:g}"))
        elif not (k > 1 and lista[k - 1] == "punto" and not isinstance(lista[k - 2], str)):
            salida.add(float(x))
    return salida


def leer_plan(ruta):
    plan = json.loads(Path(ruta).read_text(encoding="utf-8"))
    plan["_ejemplos"] = json.loads((AQUI / "ejemplos/movimientos.json").read_text(encoding="utf-8"))
    return plan


def material(e):
    """Todo lo que la escena tiene permitido usar."""
    hechos = [h["dato"] + " " + h.get("quien", "") for h in e.get("hechos", [])]
    return " ".join(hechos + e.get("debe_decir", []) + [e.get("haz", ""), e.get("deja", ""), e.get("texto_fijo", ""),
                                                        e["titulo"], str(e.get("tabla", ""))])


def instrucciones_hilo(plan, ident):
    ln = []
    if "hilo" in plan:
        hilo = plan["hilo"]
        pasos = [u["escena"] for u in hilo["unidades"] if u["tipo"] == "paso"]
        if ident == pasos[0]:
            ln += ["**Arranque.** " + hilo["hook"]["primera"], "Abre la pregunta sin resolverla.", ""]
        for t in hilo["transiciones"]:
            if t["a"] == ident:
                ln += ["**Puente de trabajo.** " + t["literal"], "Dilo con naturalidad, sin leer el conector como rótulo.", ""]
            if t["de"] == ident:
                ln += ["**Queda pendiente.** " + t["pendiente"], ""]
        if ident == pasos[-1]:
            ln += ["**Última frase antes del CTA.** " + hilo["cierre"]["ultima"], ""]
    return ln


def validar(plan):
    """Problemas del plan. Se arreglan antes de pedir la primera escena."""
    mal, escenas, claims = [], plan["escenas"], plan["afirmaciones"]
    if "hilo" in plan or str(plan["encabezado"].get("hilo")) == "1":
        mal += G.hilo.revisar(plan.get("hilo"), escenas, claims, plan["encabezado"].get("pregunta"))
    hilo_valido = not mal
    ids = [e["id"] for e in escenas]
    if len(set(ids)) != len(ids):
        mal.append("hay ids de escena repetidos")
    for k, e in enumerate(escenas):
        if "texto_fijo" in e:
            continue
        for clave in ("haz", "palabras", "movimiento", "hechos"):
            if clave not in e:
                mal.append(f"{e['id']}: falta «{clave}»")
        if e.get("movimiento") not in plan["_ejemplos"]:
            mal.append(f"{e['id']}: no hay ejemplo para el movimiento «{e.get('movimiento')}»")
        for h in e.get("hechos", []):
            if h.get("claim") not in claims:
                mal.append(f"{e['id']}: el dato «{h['dato'][:40]}…» no tiene una afirmación del plan")
            elif h["claim"] not in e.get("meta", {}).get("claims", ""):
                mal.append(f"{e['id']}: usa «{h['claim']}» y no la declara en claims")
        if k + 1 < len(escenas) and escenas[k + 1]["intencion"] == "seccion" and not e.get("deja"):
            mal.append(f"{e['id']}: va antes de un rótulo y no dice qué deja pendiente")
        if k == 0 and "pregunta del video" in e.get("haz", "") and any(
                G._plano(x) in G._plano(plan["encabezado"]["pregunta"]) for x in e.get("no_digas", [])):
            mal.append(f"{e['id']}: pide decir la pregunta del video y prohíbe una de sus palabras")
        guia = instrucciones_hilo(plan, e["id"]) if hilo_valido else []
        for palabra in e.get("no_digas", []):
            if G._plano(palabra) in G._plano(material(e) + " " + " ".join(guia)):
                mal.append(f"{e['id']}: prohíbe «{palabra}» y a la vez lo trae en la ficha")
    for c, d in claims.items():
        for clave in ("texto", "fuente", "limites"):
            if not d.get(clave):
                mal.append(f"{c}: falta «{clave}»")
    return mal


def leer_textos(plan, carpeta):
    textos = {}
    for e in plan["escenas"]:
        p = Path(carpeta) / f"{e['id']}.txt"
        if "texto_fijo" in e:
            textos[e["id"]] = e["texto_fijo"]
        elif p.is_file() and p.read_text(encoding="utf-8").strip():
            textos[e["id"]] = p.read_text(encoding="utf-8").strip()
    return textos


def a_markdown(plan, textos):
    ln = ["---", *(f"{k}: {v}" for k, v in plan["encabezado"].items()), "---", "", f"# {plan['titulo']}", ""]
    for e in plan["escenas"]:
        ln += [f"## [{e['intencion']}] {e['titulo']}", f"> id: {e['id']}"]
        for k, v in e.get("meta", {}).items():
            ln += [f"> {k}: {x}" for x in (v if isinstance(v, list) else [v])]
        if e.get("tabla"):
            filas = [[str(c) for c in f] for f in e["tabla"]]
            ln += ["| " + " | ".join(filas[0]) + " |", "|" + "---|" * len(filas[0])]
            ln += ["| " + " | ".join(f) + " |" for f in filas[1:]]
        ln += ["", textos.get(e["id"], "Pendiente."), ""]
    ln += ["## Mapa de capítulos", *plan["mapa"], "", "## Afirmaciones"]
    ln += [f"- {c}: {d['texto']} | fuente: {d['fuente']} | estado: {d.get('estado', 'borrador')} | limites: {d['limites']}"
           for c, d in plan["afirmaciones"].items()]
    return "\n".join(ln) + "\n"


def revisar_guion(plan, textos):
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "guion.md"
        p.write_text(a_markdown(plan, textos), encoding="utf-8")
        g = G.leer(p)
    return G.revisar(g, adl=True, plan=plan.get("hilo"))


def revisar_escena(plan, ident, textos):
    """Correcciones para una escena, en órdenes que se pueden seguir sin interpretar."""
    k = next(i for i, e in enumerate(plan["escenas"]) if e["id"] == ident)
    e, texto = plan["escenas"][k], textos[ident]
    plano, mal = G._plano(texto), []
    n, meta = len(G._palabras(texto)), e["palabras"]
    if n > meta * (1 + MARGEN):
        mal.append(f"Tiene {n} palabras y caben {round(meta * (1 + MARGEN))}. Quita al menos {n - round(meta * (1 + MARGEN))}; empieza por lo que se repite.")
    if n < meta * (1 - MARGEN):
        mal.append(f"Tiene {n} palabras y el mínimo es {round(meta * (1 - MARGEN))}. Añade una imagen o una reacción, no datos nuevos.")
    if re.search(r"^\s*(#|>|[-*]\s|\||\[)", texto, re.M):
        mal.append("Quita títulos, listas, tablas y acotaciones. Deja solo lo que se dice.")
    for f in e.get("debe_decir", []):
        if " ".join(G._plano(f).split()) not in " ".join(plano.split()):
            mal.append(f"Falta esta frase, tal cual: «{f}»")
    for p in e.get("no_digas", []):
        if re.search(rf"(?<!\w){re.escape(G._plano(p))}", plano):
            mal.append(f"Quita «{p}». Se revela después y aquí arruina la sorpresa.")
    antes = " ".join([plan["encabezado"].get("pregunta", "")] + [material(x) for x in plan["escenas"][:k + 1]])
    sobran = sorted(x for x in numeros(texto) - numeros(antes) if x > 3)
    if sobran:
        mal.append("Estas cantidades no están en la ficha: " + ", ".join(f"{x:g}" for x in sobran) + ". Quítalas.")
    conocidos = {G._plano(w) for w in G._palabras(antes)}
    nombres = sorted(w for w in G._nombres(texto) if G._plano(w) not in conocidos)
    if nombres:
        mal.append("Estos nombres no están en la ficha: " + ", ".join(nombres) + ". Quítalos o escríbelos en minúscula.")
    if e.get("deja"):
        cola = " ".join(G._frases(texto)[-2:])
        if "?" not in cola and len(G._raices(cola) & G._raices(e["deja"])) < 2:
            mal.append(f"Termina dejando esto pendiente, con tus palabras: {e['deja']}")
    ejemplo, _ = ejemplo_de(plan, e)
    propio = plano
    for f in e.get("debe_decir", []):          # lo obligatorio puede coincidir con el ejemplo
        propio = propio.replace(G._plano(f), " ")
    a, b = G._plano(ejemplo).split(), propio.split()
    trozos = {tuple(a[i:i + 7]) for i in range(len(a) - 6)}
    for i in range(len(b) - 6):
        if tuple(b[i:i + 7]) in trozos:
            mal.append(f"Copiaste el ejemplo: «{' '.join(b[i:i + 7])}…». Dilo de otra manera.")
            break
    informe = revisar_guion(plan, textos)
    for m in informe["bloqueos"] + informe["avisos"]:
        if m.startswith(f"{ident} [") and re.search(r"voseo|frase de plástico|no es una palabra suya|se pronuncia la "
                                                    r"estructura|explícalo en palabras|difícil de decir|abre como noticiero|"
                                                    r"arranca con|el cierre hace|el cierre no vuelve", m):
            mal.append(m.split("): ", 1)[1])
    return mal


def ejemplo_de(plan, e):
    m = plan["_ejemplos"][e["movimiento"]]
    g = G.leer(RAIZ / m["guion"])
    texto = next(x.texto for x in g.escenas if x.id == m["escena"])
    if m.get("desde"):
        texto = texto[texto.index(m["desde"]):]
    if m.get("hasta"):
        texto = texto[:texto.index(m["hasta"]) + len(m["hasta"])]
    return texto, m["porque"]


def ficha(plan, ident, textos):
    k = next(i for i, e in enumerate(plan["escenas"]) if e["id"] == ident)
    e = plan["escenas"][k]
    ejemplo, porque = ejemplo_de(plan, e)
    pedir = [x["id"] for x in plan["escenas"] if "texto_fijo" not in x]     # los rótulos se ponen solos
    ln = [f"# Escena {pedir.index(ident) + 1} de {len(pedir)} · {e['titulo']}", "",
          f"**El video** pregunta: {plan['encabezado']['pregunta']}", "", f"**Haz esto.** {e['haz']}", "",
          f"**Largo.** {round(e['palabras'] * (1 - MARGEN))} a {round(e['palabras'] * (1 + MARGEN))} palabras.", ""]
    ln += instrucciones_hilo(plan, ident)
    previo = [textos[x["id"]] for x in plan["escenas"][:k] if x["id"] in textos]
    if previo:
        ln += ["**Lo último que oyó el público.** Sigue desde aquí, sin repetirlo:", "",
               "> " + " ".join(G._frases(" ".join(previo[-2:]))[-4:]), ""]
    if e["hechos"]:
        ln += ["**Datos que puedes usar.** Ninguno más:", ""]
        for h in e["hechos"]:
            ln.append(f"- {h['dato']}" + (f" Lo dice: {h['quien']}." if h.get("quien") else "")
                      + (f" Cuidado: {h['cuidado']}" if h.get("cuidado") else ""))
        ln.append("")
    if e.get("debe_decir"):
        ln += ["**Tiene que decir, tal cual:** " + " · ".join(f"«{f}»" for f in e["debe_decir"]), ""]
    if e.get("no_digas"):
        ln += ["**No digas todavía:** " + ", ".join(e["no_digas"]) + ".", ""]
    if e.get("deja"):
        ln += [f"**Termina dejando pendiente:** {e['deja']}", ""]
    ln += ["**Cómo se hizo en otro guion.** Copia el movimiento, no las palabras:", "",
           *("> " + x if x else ">" for x in ejemplo.splitlines()), "", f"Funciona porque {porque}", "",
           "**Reglas de voz**", "", *(f"- {v}" for v in VOZ)]
    return "\n".join(ln) + "\n"


def contar_intentos(carpeta, ident, texto):
    """Cuántas versiones distintas de esta escena han fallado."""
    p = Path(carpeta) / "intentos.json"
    datos = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}
    h = hashlib.sha256(texto.encode()).hexdigest()[:12]
    if h not in datos.setdefault(ident, []):
        datos[ident].append(h)
        p.write_text(json.dumps(datos, indent=1), encoding="utf-8")
    return len(datos[ident])


def siguiente(plan, carpeta):
    """(estado, mensaje). Estados: escribir, corregir, ayuda, listo."""
    textos = leer_textos(plan, carpeta)
    for e in plan["escenas"]:
        if "texto_fijo" in e:
            continue
        destino = Path(carpeta) / f"{e['id']}.txt"
        if e["id"] not in textos:
            return "escribir", ficha(plan, e["id"], textos) + f"\nGuarda solo la locución en {destino} y repite el comando.\n"
        mal = revisar_escena(plan, e["id"], textos)
        if mal:
            n = contar_intentos(carpeta, e["id"], textos[e["id"]])
            lista = "\n".join(f"{i}. {m}" for i, m in enumerate(mal, 1))
            if n >= INTENTOS:
                return "ayuda", (f"ALTO. «{e['id']}» ya falló {n} veces. No sigas intentando: pide a JC o a un modelo "
                                 f"avanzado que revise la ficha.\n\n{lista}\n")
            return "corregir", (f"Corrige {destino} (intento {n} de {INTENTOS}). Cambia solo esto:\n\n{lista}\n\n"
                                "No reescribas lo que ya está bien. Después repite el comando.\n")
    # Lo que solo se ve con el guion entero. Si toca al cierre, lo arregla quien escribe; lo demás es del plan.
    faltan = revisar_guion(plan, textos)["bloqueos"]
    cierre = plan["escenas"][-1]["id"]
    if faltan and all("no se retoma la pregunta" in b for b in faltan):
        n = contar_intentos(carpeta, "guion completo", textos[cierre])
        orden = (f"El cierre no contesta con claridad la pregunta del video. Empieza {Path(carpeta) / (cierre + '.txt')} "
                 f"con la respuesta y usa las palabras de la pregunta: «{plan['encabezado']['pregunta']}»")
        if n < INTENTOS:
            return "corregir", f"Las escenas pasan por separado. Falta una cosa (intento {n} de {INTENTOS}):\n\n1. {orden}\n"
        return "ayuda", f"ALTO. El cierre ya falló {n} veces.\n\n1. {orden}\n"
    if faltan:
        return "ayuda", "ALTO. El problema está en el plan, no en tu texto. Pide ayuda:\n\n" + "\n".join(f"- {b}" for b in faltan) + "\n"
    return "listo", "Todas las escenas pasan su ficha y el guion completo también. Ahora usa «unir».\n"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("orden", choices=("validar", "siguiente", "unir"))
    p.add_argument("plan", type=Path)
    p.add_argument("carpeta", type=Path, nargs="?")
    p.add_argument("-o", "--salida", type=Path)
    a = p.parse_args()
    plan = leer_plan(a.plan)
    mal = validar(plan)
    if mal or a.orden == "validar":
        print("\n".join(mal) or "Plan completo: se puede pedir la primera escena.")
        return 1 if mal else 0
    if not a.carpeta:
        p.error("falta la carpeta de las escenas")
    a.carpeta.mkdir(parents=True, exist_ok=True)
    estado, mensaje = siguiente(plan, a.carpeta)
    if a.orden == "siguiente" or estado != "listo":
        print(mensaje)
        return {"escribir": 0, "listo": 0, "corregir": 2, "ayuda": 3}[estado]
    if not a.salida:
        p.error("falta -o guion.md")
    textos = leer_textos(plan, a.carpeta)
    a.salida.write_text(a_markdown(plan, textos), encoding="utf-8")
    informe = revisar_guion(plan, textos)
    print(f"{a.salida}: {informe['duracion_s'] / 60:.1f} min, {informe['veredicto']}")
    for b in informe["bloqueos"]:
        print("  bloquea:", b)
    return 0 if informe["veredicto"] == "GO" else 2


if __name__ == "__main__":
    raise SystemExit(main())
