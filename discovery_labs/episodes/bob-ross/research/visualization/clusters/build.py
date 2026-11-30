#!/usr/bin/env python3
"""Build the missing cluster review companion from frozen O1 only.

No fitting, distance calculation, new silhouette, ARI, or O2 ingestion.
Existing profiles/matrices/atlas/HF are linked, not regenerated here.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[2]
REPO = EPISODE.parents[2]
RESEARCH = EPISODE / "research"
CORE = REPO / "discovery_labs/shared/visualization"
sys.path.insert(0, str(CORE))
from report_views import assets, escape, figure, scripts
from validate_manifest import read_json

BASE = "14e5be757bc7002c3b1490370df9d0e3e705f93c"
RAW_SHA = "42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"
O1 = RESEARCH / "results/o1_results.json"
ASSIGNMENTS = RESEARCH / "results/cluster_assignments.csv"
ATLAS = RESEARCH / "visualization/atlas/data/atlas.json"
REGISTRY = RESEARCH / "execution_registry.json"
RUN = RESEARCH / "results/run_manifest.json"
ATLAS_MANIFEST = RESEARCH / "visualization/atlas/manifest.json"
CATALOG = HERE / "methods.json"
ZERO_IDS = {"S09E10", "S15E04", "S26E10"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repo_ref(path):
    return "repo:" + path.relative_to(REPO).as_posix()


def validate_gate(reg):
    br = reg["executions"]["BR-09"]
    require(reg["HF02"] == "PENDING" and reg["approval"] == "PENDING"
            and reg["audiovisual"] == "BLOCKED"
            and br["o1_status"] == "EXECUTED_PARTIAL"
            and br["o2_publication_status"] == "WITHHELD_PENDING_HF02",
            "Gate changed: review explicit authorization and update design; fail closed.")


def validate_catalog(doc):
    require(set(doc) == {"schema", "methods"} and doc["schema"] == "adl-cluster-method-catalog-1.0",
            "Invalid methods catalog")
    fields = {"id", "name", "status", "representation", "metric", "parameters", "comparison", "artifact"}
    seen = set()
    for method in doc["methods"]:
        require(set(method) == fields, "Unknown/missing method field; measured metrics forbidden")
        require(all(isinstance(method[key], str) and method[key].strip() for key in fields - {"artifact"}),
                "Method text fields required")
        require(method["id"] not in seen, "Duplicate method ID")
        seen.add(method["id"])
        if method["id"] == "kmedoids":
            require(method["status"] == "O1_ARCHIVED" and method["artifact"] == "research/results/o1_results.json#/BR-09",
                    "Only known O1 artifact can be referenced")
        else:
            require(method["status"] == "PLAN_ONLY" and method["artifact"] is None,
                    "New method results blocked until human approval and reviewed adapter")
    require({"kmedoids", "hierarchical", "bernoulli", "density"} <= seen, "Required methods absent")
    return doc["methods"]


def validate_evidence(o1, atlas, assignments):
    """Validate a projection of archived data; no statistical estimation."""
    require(o1["source_sha256"] == RAW_SHA == atlas["datasetHash"], "Raw source mismatch")
    episodes = atlas["episodes"]
    require(len(episodes) == 403 and len({r["id"] for r in episodes}) == 403, "Invalid atlas roster")
    host = {r["id"]: r for r in episodes if r["author"] == "host"}
    require(len(host) == 381 and not any(r["clusters"] is not None for r in episodes if r["author"] != "host"),
            "Invalid population or guest assignment")
    require({r["id"] for r in host.values() if r["zero"]} == ZERO_IDS, "Zero audit mismatch")
    br = o1["BR-09"]
    require(br["n"] == 381 and set(br["feature_names"]) == set(atlas["familyDefinitions"]), "Feature/population mismatch")
    grid = br["k_grid"]
    require([r["k"] for r in grid] == list(range(2, 7)), "Unexpected archived k grid")
    for row in grid:
        k = row["k"]
        require(type(k) is int and len(row["sizes"]) == len(row["medoids"]) == k
                and all(type(x) is int and x > 0 for x in row["sizes"]) and sum(row["sizes"]) == 381,
                "Bad group sizes")
        require(len(set(row["medoids"])) == k and set(row["medoids"]) <= set(host), "Invalid representatives")
        sil = row["silhouette_same_jaccard_space"]
        require(type(sil) in (float, int) and math.isfinite(sil) and -1 <= sil <= 1, "Invalid archived silhouette")
    by_id = {r["episode"]: r for r in assignments}
    require(len(assignments) == len(by_id) == 381 and set(by_id) == set(host), "Assignment roster mismatch")
    k4 = grid[2]
    require(atlas["cluster"]["medoids"] == k4["medoids"], "k4 representative mismatch")
    count = Counter()
    for ident, ep in host.items():
        a = by_id[ident]
        g = int(a["jaccard_k4"])
        require(g in range(4) and int(a["season"]) == ep["season"] and ep["clusters"]["jaccard"] == g,
                "k4 assignment mismatch")
        require((a["is_jaccard_medoid"] == "True") == (ident in k4["medoids"]) == ep["clusters"]["medoid"],
                "k4 representative flag mismatch")
        require(type(ep["profileSupport"]) is int and 1 <= ep["profileSupport"] <= 403, "Invalid archived support")
        for key in ("euclidean", "without_tree"):
            require(ep["clusters"][key] == int(a[key+"_k4"]), "Alternative assignment mismatch")
        count[g] += 1
    require([count[i] for i in range(4)] == k4["sizes"], "k4 group sizes mismatch")
    for g, ident in enumerate(k4["medoids"]):
        require(host[ident]["clusters"]["jaccard"] == g, "Representative not in archived group")
    return grid, host


def load():
    validate_gate(read_json(REGISTRY))
    run = read_json(RUN)
    require(sha(EPISODE / "data/elements-by-episode.csv") == RAW_SHA == run["source_sha256"], "Dataset hash mismatch")
    for p in (O1, ASSIGNMENTS):
        require(sha(p) == run["output_sha256"][p.name], "Frozen result hash mismatch: "+p.name)
    atlas_manifest = read_json(ATLAS_MANIFEST)
    require(all(c["dataset_hash"] == sha(ATLAS) for c in atlas_manifest["charts"]), "Atlas hash mismatch")
    with ASSIGNMENTS.open(encoding="utf-8", newline="") as f:
        assignments = list(csv.DictReader(f))
    grid, host = validate_evidence(read_json(O1), read_json(ATLAS), assignments)
    methods = validate_catalog(read_json(CATALOG))
    return grid, host, methods


def make_configs(grid):
    # Use the canonical renderer for charts, exact fallback tables, inspector
    # and export. This module merely selects known fields from archived O1.
    def chart(ident, title, spec, columns, views, alt):
        ctx = views[0]["context"]
        meta = {"chart_id": ident, "title": title, "question_id": "BR-09", "type": spec["type"],
                "chart_path": "index.html", "data_source": repo_ref(O1), "dataset_hash": sha(O1),
                "evidence_ref": repo_ref(O1)+"#/BR-09/k_grid", "code_ref": "build.py",
                **{k:v for k,v in ctx.items() if k != "reference_value"}, "alt_text": alt,
                "rights_status": "DATA_ONLY", "desktop_checked": False, "mobile_checked": False,
                "adversarial": True}
        return {"chart": meta, "spec": spec, "fields": [{"key": k, "label": name} for k, name in columns],
                "views": views, "inspectorFields": [k for k, _ in columns if k != "id"]}
    def ctx(den, unit, baseline, uncertainty):
        return {"population": "381 episodios GUEST=0; 12 familias, k-medoids Jaccard archivado",
                "n": 381, "denominator": den, "unit": unit, "baseline": baseline,
                "uncertainty": uncertainty, "reference_value": 0}
    sil_rows = [{"id": f"k{g['k']}", "label": f"k={g['k']}", "value": g["silhouette_same_jaccard_space"],
                 "minimum": min(g["sizes"]), "n": sum(g["sizes"])} for g in grid]
    sil = chart("ross-clusters-o1-silhouette", "¿Qué dice realmente el silhouette archivado?",
                {"type": "bar", "label": "label", "value": "value", "valueLabel": "Silhouette", "valueDomain": [-1, 1]},
                [("id", "ID"), ("label", "k"), ("value", "Silhouette"), ("minimum", "Grupo menor"), ("n", "N")],
                [{"id": "all", "label": "k=2…6 · Jaccard", "context": ctx("381 episodios por configuración", "silhouette (−1 a 1)",
                 "Cero; solo comparaciones dentro del espacio Jaccard", "Valores O1 exactos archivados, sin IC de reajuste. No criterio de estilo."),
                  "rows": sil_rows}],
                "Silhouette compara cohesión y separación en la misma métrica; las cinco configuraciones conservan un grupo de tamaño tres cuyo representante tiene 67 ceros; pertenencia por ID archivada solo para k=4. No elegir un k verdadero por el máximo.")
    views = []
    for g in grid:
        k = g["k"]
        views.append({"id": f"k{k}", "label": f"k={k}", "context": ctx(f"381 episodios; {k} grupos", "episodios",
                     "Tamaño 0; suma de grupos 381", "Tamaños y representantes archivados; asignación por ID únicamente k=4."),
                      "rows": [{"id": f"k{k}-g{i}", "label": f"Grupo local {i}", "value": size, "medoid": m}
                               for i, (size, m) in enumerate(zip(g["sizes"], g["medoids"]), 1)]})
    sizes = chart("ross-clusters-o1-group-sizes", "¿Cómo cambia el tamaño de todos los grupos al variar k?",
                  {"type": "bar", "label": "label", "value": "value", "valueLabel": "Episodios", "valueDomain": [0, 381]},
                  [("id", "ID"), ("label", "Grupo local"), ("value", "Episodios"), ("medoid", "Representante")],
                  views, "Misma escala de 0 a 381 al cambiar k. Etiquetas de grupo locales, no una correspondencia entre k; no se inventan pertenencias de k diferentes de 4.")
    return [sil, sizes]


def episode_link(ident, title=None):
    return f'<a href="../atlas/index.html#observation={escape(ident)}">{escape(ident if title is None else title)}</a>'


def build():
    grid, host, methods = load()
    configs = make_configs(grid)
    representatives = []
    for g in grid:
        for i, (size, ident) in enumerate(zip(g["sizes"], g["medoids"]), 1):
            ep = host[ident]
            representatives.append(f'<tr><td>{g["k"]}</td><td>{i}</td><td>{size}</td><td>{episode_link(ident)}</td><td>{escape(ep["title"])}</td></tr>')
    # Existing atlas already computes profileSupport across all 403 episodes.
    # Filter its exact stored values; do not invent an anomaly model or distance.
    unique = sorted((ep for ep in host.values() if ep["profileSupport"] == 1), key=lambda x: x["id"])
    rare = "".join(f'<tr><td>{episode_link(ep["id"])}</td><td>{escape(ep["title"])}</td><td>{ep["clusters"]["jaccard"]+1}</td><td>1/403</td></tr>' for ep in unique)
    zero = "".join(f'<li>{episode_link(ident)} · {escape(host[ident]["title"])}</li>' for ident in sorted(ZERO_IDS))
    method_table = "".join("<tr>"+ "".join(f"<td>{escape(m[key])}</td>" for key in ("name", "status", "representation", "metric", "parameters", "comparison"))+"</tr>" for m in methods)
    styles = '''<style>:root{color-scheme:light}body{margin:0;background:#f8f5ee;color:#15323a;font:16px/1.6 system-ui,sans-serif}main{max-width:1100px;margin:auto;padding:clamp(12px,3vw,32px)}header{margin-bottom:24px}h1,h2,h3{line-height:1.18}a{color:#16586b}nav ul{display:flex;gap:12px;flex-wrap:wrap;list-style:none;padding:0}.notice{padding:12px;background:#f9ebce;border-left:5px solid #9a502f}.panel{background:#fff;border:1px solid #bfcac5;padding:16px;border-radius:8px;margin:20px 0;min-width:0}table{width:100%;border-collapse:collapse}th,td{text-align:left;border-bottom:1px solid #bfcac5;padding:8px;vertical-align:top}.scroll{overflow:auto;max-width:100%}.scroll table{min-width:0;overflow-wrap:anywhere}details{margin:12px 0}summary{cursor:pointer;font-weight:bold}:focus-visible{outline:3px solid #a34b2d;outline-offset:3px}code{overflow-wrap:anywhere}.skip{position:absolute;left:-999px}.skip:focus{position:static}.scroll .method-table{min-width:760px}</style>'''
    page = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Laboratorio de agrupamientos · Bob Ross</title>{styles}{assets()}</head><body><a class="skip" href="#main">Saltar al contenido</a><main id="main">
<header><p>AI Discovery Labs · BR-09 · laboratorio complementario</p><h1>¿Cuatro estilos o cuatro decisiones de medición?</h1><p>Ross transformó paisajes en un formato televisivo; el catálogo describe motivos anotados, no las pinturas físicas.</p><p class="notice"><strong>DRAFT · O1 parcial.</strong> Reconstrucción del complemento faltante; no es el parche original recuperado. No se reajusta ningún modelo. HF-02 PENDING, O2 retenida y nuevos métodos PLAN_ONLY.</p><p>El grupo de tres registros con todas las etiquetas en cero exige revisión de datos. Un grupo estadístico no valida un estilo artístico.</p></header>
<nav aria-label="Explorar laboratorio"><ul><li><a href="#perfiles">Perfiles y cambios</a></li><li><a href="#grid">Tamaños y silhouette</a></li><li><a href="#episodios">Representantes y episodios</a></li><li><a href="#estabilidad">Estabilidad</a></li><li><a href="#metodos">Métodos</a></li></ul></nav>
<section class="panel" id="perfiles"><h2>Perfiles y matrices existentes</h2><p>Reutiliza el módulo de integración: perfiles con denominador, tamaños k=4 y matrices de coasignación sin alinear nombres. No se duplican cálculos ni visualizaciones.</p><ul><li><a href="../integration/cluster_review.html#cluster-profile">Perfiles de doce familias</a></li><li><a href="../integration/cluster_review.html#cluster-transition-euclidean">Jaccard frente a Euclídea</a></li><li><a href="../integration/cluster_review.html#cluster-transition-without_tree">Jaccard frente a Jaccard sin árbol</a></li><li><a href="../integration/cluster_review.html#ross-o1-k4">Tamaños k=4 y advertencia</a></li></ul><p>La diagonal de las matrices no corresponde a acuerdo alineado; los IDs de grupo son locales.</p></section>
<section id="grid"><h2>Comparar las cinco configuraciones archivadas</h2><p>El silhouette tiene rango −1 a 1; resume cohesión/separación según la métrica. Un valor superior no prueba que los grupos representen estilos reales. El control del grupo de tres es necesario antes de interpretar cualquier máximo.</p>{figure(configs[0])}{figure(configs[1])}</section>
<section class="panel" id="episodios"><h2>Representantes y episodios a revisar</h2><p>No hay imágenes; sigue cada ID al inspector compartido del atlas. Los medoids de todas las k son los valores archivados. Los grupos solo conservan asignación por episodio para k=4.</p><details open><summary>Representantes por k</summary><div class="scroll" tabindex="0" aria-label="Tabla representantes"><table><thead><tr><th scope="col">k</th><th scope="col">Grupo local</th><th scope="col">Tamaño</th><th scope="col">EPISODE</th><th scope="col">Título</th></tr></thead><tbody>{''.join(representatives)}</tbody></table></div></details>
<h3>Ceros registrados (3)</h3><ul>{zero}</ul><p>No equivalen a pinturas vacías ni a valores imputados.</p>
<details><summary>Perfiles únicos archivados · {len(unique)} episodios GUEST=0</summary><p>Soporte de perfil exacto de 12 familias = 1 entre los 403 episodios, según atlas. Un perfil único no es necesariamente un outlier de distancia ni una pintura visualmente rara.</p><div class="scroll" tabindex="0" aria-label="Perfiles únicos"><table><thead><tr><th scope="col">EPISODE</th><th scope="col">Título</th><th scope="col">Grupo Jaccard k=4</th><th scope="col">Soporte</th></tr></thead><tbody>{rare}</tbody></table></div></details><p><a href="../atlas/index.html">Explorar los 381 anfitriones en el atlas</a> (filtro autoría GUEST=0; soporte de perfil exacto, métrica, grupo y selección persistente). El atlas incluye además los 22 invitados sin asignación.</p></section>
<section class="panel" id="estabilidad"><h2>Estabilidad y perturbaciones: revisión humana pendiente</h2><p>Silhouette, acuerdo entre particiones (ARI) y estabilidad al omitir temporadas responden preguntas diferentes. Las cifras históricas de matching, remuestreo, representación, omisión de temporada y comparación excluyendo ceros están <strong>retenidas</strong>. No se copian en este HTML, su JSON ni sus exportaciones.</p><p><a href="../../../human_feedback/HF-02/v02/report.html">Consultar HF-02 v02 · DRAFT/PENDING</a> para los controles históricos; no es aprobación. La repetición de modelos con otras semillas/algoritmos permanece sin ejecutar.</p></section>
<section class="panel" id="metodos"><h2>Comparación extensible de mecanismos</h2><p>Catálogo de métodos, no selector de métricas simuladas. No se admite una salida cuantitativa de métodos no aprobados.</p><div class="scroll" tabindex="0" aria-label="Comparación de métodos"><table class="method-table"><thead><tr><th scope="col">Método</th><th scope="col">Estado</th><th scope="col">Representación</th><th scope="col">Métrica</th><th scope="col">Parámetros</th><th scope="col">Comparabilidad</th></tr></thead><tbody>{method_table}</tbody></table></div><p>Para avanzar: aprobación explícita, bundle revisado con IDs exactos, n/ruido, representación, métrica, semillas, asignaciones y código; comparación sobre universo compatible. Este build rechaza estados distintos de PLAN_ONLY para métodos adicionales.</p></section>
<section class="panel" id="evidencia"><h2>Procedencia y límites</h2><p><a href="../../results/o1_results.json">O1 archivada</a> · <a href="../../results/cluster_assignments.csv">Asignaciones k=4</a> · <a href="../atlas/data/atlas.json">Datos de atlas</a> · <a href="manifest.json">Manifiesto</a> · <a href="methods.json">Catálogo</a> · <a href="../../../research_guide.html">Guía científica</a> · <a href="README.md">Reproducción</a>.</p><p>Snapshot original CC BY 4.0 (Walt Hickey/FiveThirtyEight), solo datos. SHA-256 <code>{RAW_SHA}</code>. QA real de navegador pendiente; no se afirma aprobación científica ni visualización de arte protegido.</p></section></main>{scripts(configs)}</body></html>\n'''
    manifest = {"episode_id": "bob-ross", "module_id": "clusters", "source_commit": BASE, "status": "DRAFT",
                "charts": [c["chart"] for c in configs],
                "limitations": ["Reconstrucción: no se recuperó el parche original.",
                                "No nuevos ajustes, O2 retenida; solo vínculo a HF-02 v02.",
                                "Asignaciones por episodio solo k=4; perfiles exactos provienen del atlas.",
                                "QA de navegador pendiente; sin imágenes."],
                "inputs": {repo_ref(p): sha(p) for p in (O1, ASSIGNMENTS, ATLAS, REGISTRY, RUN, ATLAS_MANIFEST,
                                                         CATALOG, HERE/"build.py", CORE/"report_views.py", CORE/"adl-visual.js", CORE/"adl-visual.css")}}
    return {"index.html": page, "manifest.json": json.dumps(manifest, ensure_ascii=False, indent=2, allow_nan=False)+"\n"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare generated results without writing")
    args = parser.parse_args()
    for name, content in build().items():
        p = HERE / name
        if args.check:
            require(p.read_text(encoding="utf-8") == content, "Stale output: "+name)
        else:
            p.write_text(content, encoding="utf-8")
    print("PASS clusters companion: archived O1, no O2 quantities or new fits")


if __name__ == "__main__":
    main()
