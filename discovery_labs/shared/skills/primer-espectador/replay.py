"""Render a frozen editorial round locally. Python 3.10+, standard library."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def render(path):
    root = path.parent
    d = json.loads(path.read_text(encoding="utf-8"))
    require(d["version"] == 1, "Versión desconocida")
    data = root / d["dataset"]
    content = data.read_text(encoding="utf-8-sig")
    require(hashlib.sha256(content.encode()).hexdigest() == d["sha256"], "Cambió la fuente")
    with data.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = [r[d["id"]] for r in rows]
    require(rows and all(ids) and len(set(ids)) == len(ids), "Identificadores inválidos")
    prev = (root / d["anterior"]).read_text(encoding="utf-8")
    questions = [l[4:] for l in prev.splitlines() if l.startswith("### ")]
    require(questions == [v[1] for v in d["votos"]], "Revisar correspondencia de votos")
    items = d["votos"] + d["escenas"]
    for position in (0, 1):
        require(len(set(v[position] for v in items)) == len(items), "ID o pregunta duplicada")
    menu = ["# APRENDIZAJE_02_PREGUNTAS_R02 · ¿Qué quieres descubrir?", "",
            "Cada escena abre un episodio independiente. También puedes descartar todas.", ""]
    review = ["# APRENDIZAJE_03_DECISION_R02 · ¿Qué tendríamos que comprobar?", "",
              "Ronda exploratoria. Las notas de interés pertenecen a las escenas anteriores. "
              "Ninguna propuesta nueva está aprobada ni tiene una nota heredada.", "",
              "## Lo que decidiste", ""]
    for key, question, vote, note in d["votos"]:
        require(type(vote) in (int, float) and 1 <= vote <= 5, "Voto fuera de escala")
        review.append(f"- {key} · {question} **{vote}/5** {note}".rstrip())
    review += ["", d["lectura"], "", "Idea original de JC", "", "> " + d["idea_JC"], ""]
    for key, question, scene, origin, test in d["escenas"]:
        require(all(x.strip() for x in (key, question, scene, origin, test)), "Escena incompleta")
        title = f"## {key} · {question}"
        menu += [title, "", scene, ""]
        review += [title, "", test, "", f"*{origin}*", ""]
    menu += ["**¿Qué escena seguirías viendo?** Puntúa del 1 al 5. Si una te confunde, indica dónde.",
             "", "[Ver pruebas y límites después de votar](APRENDIZAJE_03_DECISION_R02.md)"]
    lex = ["# APRENDIZAJE_01_LENGUAJE · " + d["gancho"], "", d["ejemplo"], "",
           "## Vocabulario de las fuentes", "",
           "Traducciones y paráfrasis. La aplicación de cada expresión es una propuesta del equipo. "
           "Ninguna fila se debe entrecomillar como cita del protagonista.", ""]
    for code, label in d["fuentes"].items():
        lex.append(f"- {code} · {label}")
    lex += ["", "| Fuente | Expresión o gesto | Uso posible |", "|---|---|---|"]
    seen = set()
    for code, term, use in d["lenguaje"]:
        require(code in d["fuentes"] and term.casefold() not in seen and use.strip(),
                "Fuente, término o uso inválido")
        seen.add(term.casefold())
        lex.append(f"| {code} | {term} | {use} |")
    lex += ["", "## Palabras que salen del archivo", "",
            f"Sobre {len(rows)} registros, incluidos invitados. Primera aparición según el orden del CSV. "
            "La marca describe la ficha. Una ausencia de marca no demuestra ausencia visual.", "",
            "| Motivo | Campo | Fichas | Primer ejemplo |", "|---|---|---:|---|"]
    for field, word in d["motivos"].items():
        require(all(r.get(field) in ("0", "1") for r in rows), f"Revisar {field}")
        hits = [r for r in rows if r[field] == "1"]
        example = "Sin marca"
        if hits:
            example = hits[0][d["id"]] + " · " + hits[0][d["titulo"]].strip('"')
        lex.append(f"| {word} | {field} | {len(hits)} | {example} |")
    lex += ["", "## Frases originales del narrador", "", "No atribuir al protagonista.", ""]
    for concept, line in d["puentes"]:
        lex.append(f"- **{concept}** · {line}")
    return {name + ".md": "\n".join(lines).rstrip() + "\n" for name, lines in [
        ("APRENDIZAJE_01_LENGUAJE", lex), ("APRENDIZAJE_02_PREGUNTAS_R02", menu),
        ("APRENDIZAJE_03_DECISION_R02", review)]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("round", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for filename, content in render(args.round).items():
        target = args.round.parent / filename
        if args.check:
            require(target.read_text(encoding="utf-8") == content, f"Diferencia en {filename}")
        else:
            target.write_text(content, encoding="utf-8", newline="\n")
        print(filename)
