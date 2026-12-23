"""Render an initial question round. Python 3.10+, standard library only."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit


ALG_CATALOG = Path(__file__).resolve().parents[2] / 'methodology' / 'forge' / 'catalog.json'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def field(obj, key):
    value = obj.get(key)
    require(isinstance(value, str) and value.strip(), f"Falta {key}")
    return value.strip()


def valid_url(value):
    parsed = urlsplit(value)
    return parsed.scheme in {"https", "http"} and bool(parsed.netloc) and bool(parsed.hostname)


def v2_catalog(data):
    raw = ALG_CATALOG.read_bytes().replace(b"\r\n", b"\n")
    require(field(data, "catalogo_sha256") == hashlib.sha256(raw).hexdigest(),
            "Catálogo ALG cambiado: recuperar revisión fijada")
    return {entry["id"]: entry for entry in json.loads(raw)}


def v2_coverage(data, sources):
    cov = data.get("cobertura")
    require(isinstance(cov, dict), "Falta cobertura")
    field(cov, "unidad_inventario")
    total = cov.get("total_catalogado")
    require(total is None or (type(total) is int and total >= 1), "Total de catálogo inválido")
    reviewed = cov.get("revisadas")
    require(isinstance(reviewed, list) and bool(reviewed) and len(set(reviewed)) == len(reviewed)
            and all(x in sources for x in reviewed), "Cobertura sin fuentes revisadas válidas")
    # Cada revisión documental se cuenta por registro, no por transcripciones/fragmentos.
    reviewed_regs = {sources[x]["registro"] for x in reviewed if sources[x]["origen"] == "catalogo"}
    require(total is None or len(reviewed_regs) <= total, "Revisiones exceden inventario catalogado")
    field(cov, "seleccion_y_huecos")
    expansions = cov.get("ampliaciones")
    require(isinstance(expansions, list), "Falta registro de ampliaciones (puede ser vacío)")
    for e in expansions:
        for k in ("hueco", "insumo", "fuente_candidata", "parada"):
            field(e, k)
        require(field(e, "estado") in {"pendiente", "localizado", "recuperado", "descartado"},
                "Estado de ampliación inválido")
    return cov, len(reviewed_regs)


def v2_question(q, catalog, sources, status, refs):
    origin = field(q, "origen_pregunta")
    require(origin in {"catalogo", "libre"}, "Origen de pregunta inválido")
    alg = q.get("algoritmo_id")
    require(alg is None or (isinstance(alg, str) and alg in catalog), "ALG no existe en catálogo")
    require(origin != "catalogo" or alg is not None, "Pregunta de catálogo sin ALG")
    method, rationale = field(q, "metodo"), field(q, "por_que_metodo")
    require(not re.search(r"/100|/5\b", method), "Puntaje en el método visible")
    field(q, "unidad")
    speculative = q.get("especulativa")
    require(type(speculative) is bool, "Declarar si la pregunta es especulativa")
    if speculative:
        field(q, "supuestos")
    needs = q.get("insumos")
    require(isinstance(needs, list) and needs, "Faltan insumos explícitos")
    for item in needs:
        field(item, "dato")
        need_status = field(item, "estado")
        require(need_status in {"disponible", "pendiente", "no_accesible"}, "Estado de insumo inválido")
        ref = item.get("fuente")
        require(ref is None or (ref in sources and ref in refs), "Fuente del insumo no declarada en pregunta")
        scope = field(item, "tipo")
        levels = {"metadatos": 0, "pasaje": 1, "texto_completo": 2, "original_cotejado": 3}
        require(scope in levels, "Tipo de insumo inválido")
        if need_status == "disponible":
            require(ref in sources and sources[ref]["estado"] != "no_accesible",
                    "Insumo disponible sin fuente accesible")
            require(levels.get(sources[ref]["estado"], -1) >= levels[scope],
                    "Fuente no alcanza el nivel de acceso requerido")
        else:
            require(status != "viable", "Viable con insumo requerido pendiente")
    return origin, alg, method, rationale, speculative, needs


def render(data):
    require(data.get("version") in {1, 2}, "Versión desconocida")
    v2 = data["version"] == 2
    catalog = v2_catalog(data) if v2 else None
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
        if v2:
            require(valid_url(source["url"]), "URL de fuente no válida")
            require(field(source, "origen") in {"catalogo", "externa"}, "Origen de fuente inválido")
            field(source, "registro")
            field(source, "grupo")
        sources[key] = source
    questions = data["preguntas"]
    require(isinstance(questions, list) and questions, "No hay preguntas")
    if v2:
        cov, n_reviewed = v2_coverage(data, sources)
        counts = {"catalogo": 0, "libre": 0}
        speculative_count = 0
    ids, texts = set(), set()
    menu = ["# APRENDIZAJE_02_PREGUNTAS · ¿Qué quieres descubrir?", "",
            "Cada escena abre una historia. Elige antes de consultar sus pruebas.", ""]
    annex = ["# APRENDIZAJE_02_PRUEBAS · Qué habría que comprobar", "",
             "Diseños preliminares. No hay hallazgos ni permisos inferidos.", "",
             f"Dataset: {data['dataset_id']} · Revisión: {data['revision']}", ""]
    if v2:
        annex += [f"Catálogo ALG SHA-256: {data['catalogo_sha256']}",
                  f"Inventario ({cov['unidad_inventario']}): {cov['total_catalogado'] if cov['total_catalogado'] is not None else 'desconocido'}; registros catalogados revisados: {n_reviewed}",
                  f"Fuentes revisadas: {', '.join(cov['revisadas'])}",
                  f"Selección y huecos: {cov['seleccion_y_huecos']}", "", "## Ampliaciones acotadas", ""]
        for e in cov["ampliaciones"]:
            annex.append(f"- {e['estado']} · {e['hueco']} · Insumo: {e['insumo']} · Candidata: {e['fuente_candidata']} · Parada: {e['parada']}")
        if not cov["ampliaciones"]:
            annex.append("- Ninguna ampliación necesaria declarada.")
        annex.append("")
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
        if v2:
            origin, alg, method, rationale, speculative, needs = v2_question(q, catalog, sources, status, refs)
            counts[origin] += 1
            speculative_count += int(speculative)
            menu[-1:] = [f"**Método previsto:** {method} (sin ejecutar).", ""]
            annex += [f"- Origen: {origin} · ALG: {alg or 'no aplica (ruta libre)'}",
                      f"- Método: {method} · Razón: {rationale}",
                      f"- Unidad: {q['unidad']}",
                      f"- Especulativa: {'sí' if speculative else 'no'}"]
            if speculative:
                annex.append(f"- Supuestos: {q['supuestos']}")
            annex += ["- Insumos requeridos:"] + [
                f"  - {x['dato']} · {x['tipo']} · {x['estado']} · fuente: {x.get('fuente') or 'por localizar'}"
                for x in needs] + [""]
    if v2:
        normal = (6 <= len(questions) <= 8 and 2 <= counts["libre"] <= 3
                  and counts["catalogo"] > counts["libre"] and speculative_count >= 1)
        if not normal:
            exception = field(data, "excepcion_composicion")
            annex += ["## Excepción de composición", "", exception, ""]
        annex += [f"Composición: {counts['catalogo']} desde ALG, {counts['libre']} libres, {speculative_count} especulativas.", ""]
    menu += ["Puntúa cada pregunta del 1 al 5. Puedes proponer otra o descartar todas.", "",
             "[Consultar pruebas y límites después de votar](APRENDIZAJE_02_PRUEBAS.md)"]
    annex += ["## Fuentes", ""]
    for key, source in sources.items():
        annex.append(f"- {key} · {source['estado']} · {source['localizador']} · {source['url']}")
        if v2:
            annex.append(f"  - Origen: {source['origen']} · Registro: {source['registro']} · Grupo: {source['grupo']}")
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
