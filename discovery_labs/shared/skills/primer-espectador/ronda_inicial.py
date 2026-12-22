"""Render an initial question round. Python 3.10+, standard library only."""
import argparse
import json
import re
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def field(obj, key):
    value = obj.get(key)
    require(isinstance(value, str) and value.strip(), f"Falta {key}")
    return value.strip()


def render(data):
    require(data.get("version") == 1, "Versión desconocida")
    for key in ("episodio", "dataset_id", "revision"):
        field(data, key)
    sources = {}
    for source in data["fuentes"]:
        key = field(source, "id")
        require(key not in sources, "Fuente duplicada")
        require(field(source, "estado") in {
            "metadatos", "pasaje", "texto_completo", "original_cotejado", "no_accesible"
        }, "Estado de fuente inválido")
        for name in ("url", "localizador"):
            field(source, name)
        sources[key] = source
    questions = data["preguntas"]
    require(isinstance(questions, list) and questions, "No hay preguntas")
    ids, texts = set(), set()
    menu = ["# APRENDIZAJE_02_PREGUNTAS · ¿Qué quieres descubrir?", "",
            "Cada escena abre una historia. Elige antes de consultar sus pruebas.", ""]
    annex = ["# APRENDIZAJE_02_PRUEBAS · Qué habría que comprobar", "",
             "Diseños preliminares. No hay hallazgos ni permisos inferidos.", "",
             f"Dataset: {data['dataset_id']} · Revisión: {data['revision']}", ""]
    for q in questions:
        key, title, scene = [field(q, k) for k in ("id", "pregunta", "escena")]
        require(re.fullmatch(r"[0-9]{2,3}", key), "ID de pregunta inválido")
        require(key not in ids and title.casefold() not in texts, "Pregunta duplicada")
        require(title.startswith("¿") and title.endswith("?"), "Pregunta incompleta")
        require(not re.search(r"/100|/5\b|HF-\d|BR-\d", title + " " + scene),
                "Notas o identificadores internos en la escena")
        ids.add(key)
        texts.add(title.casefold())
        status = field(q, "viabilidad")
        require(status in {"viable", "condicional", "bloqueada"}, "Viabilidad inválida")
        refs = q.get("fuentes")
        require(isinstance(refs, list) and refs and len(refs) == len(set(refs))
                and all(x in sources for x in refs), "Fuente ausente, duplicada o desconocida")
        scope = field(q, "alcance")
        require(scope in {"catalogo", "contenido", "mixto"}, "Alcance inválido")
        if scope != "catalogo" and all(sources[x]["estado"] in {"metadatos", "no_accesible"} for x in refs):
            require(status != "viable", "Solo metadatos: justificar como condicional o bloqueada")
        a, b, test, limit, visual = [field(q, k) for k in
            ("respuesta_a", "respuesta_b", "prueba", "limite", "visual")]
        require(a.casefold() != b.casefold(), "Falta un desenlace rival")
        heading = f"## {key} · {title}"
        menu += [heading, "", scene, ""]
        annex += [heading, "", f"- Si se confirma: {a}", f"- Si ocurre lo contrario: {b}",
                  f"- Prueba: {test}", f"- Límite: {limit}", f"- Visual: {visual}",
                  f"- Viabilidad: {status} · Alcance: {scope}", "- Fuentes: " + ", ".join(refs), ""]
    menu += ["Puntúa cada pregunta del 1 al 5. Puedes proponer otra o descartar todas.", "",
             "[Consultar pruebas y límites después de votar](APRENDIZAJE_02_PRUEBAS.md)"]
    annex += ["## Fuentes", ""]
    for key, source in sources.items():
        annex.append(f"- {key} · {source['estado']} · {source['localizador']} · {source['url']}")
    return {name + ".md": "\n".join(lines).rstrip() + "\n" for name, lines in [
        ("APRENDIZAJE_02_PREGUNTAS", menu), ("APRENDIZAJE_02_PRUEBAS", annex)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("round", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads(args.round.read_text(encoding="utf-8"))
    for name, text in render(data).items():
        dest = args.round.parent / name
        if args.check:
            require(dest.read_bytes() == text.encode("utf-8"), f"Diferencia: {name}")
        else:
            dest.write_bytes(text.encode("utf-8"))
        print(name)


if __name__ == "__main__":
    main()
