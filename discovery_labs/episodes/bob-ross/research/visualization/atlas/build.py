#!/usr/bin/env python3
"""Build an offline atlas from frozen, audited inputs. No scientific model fitting."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[2]
BASE = "ed37bcbda1b8d98003fb0b9c4f5488b35e9cb9e9"
sys.path.insert(0, str(EPISODE))
from run import FEATURES, load  # noqa: E402: canonical OR definitions and frozen CSV validation

AUTHOR = {"GUEST", "STEVE_ROSS", "DIANE_ANDRE"}
FILES = [
    "data/elements-by-episode.csv", "data/manifest.json", "run.py",
    "research/evidence/episode_audit.csv", "research/evidence/data_audit.json",
    "research/results/cluster_assignments.csv", "research/results/associations.csv",
    "research/results/o1_results.json", "research/results/run_manifest.json",
    "research/execution_registry.json", "research/context_intro.html",
]
LABELS = dict(zip(FEATURES, ("Árboles", "Montañas", "Lagos", "Ríos", "Mar", "Nieve",
                           "Cascadas", "Estructuras", "Nubes", "Rocas", "Sol", "Flores")))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def index(rows, key):
    result = {r[key]: r for r in rows}
    if len(result) != len(rows):
        raise ValueError(f"Duplicate {key}")
    return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def optional_pca(manifest_path, source_hash, eligible):
    """Explicit review-time import; do not auto-discover draft PRs or run PCA.

    Manifest provides a reviewed source ref, dataset hash, eligibility, score CSV
    hash, column definitions and human authorization reference. No pickle/JS/external URL.
    This validates integrity/shape, not the scientific review itself.
    """
    if manifest_path is None:
        return None
    meta = read_json(manifest_path)
    require(meta.get("dataset_hash") == source_hash, "PCA dataset hash mismatch")
    require(meta.get("status") == "REVIEWED_FOR_ATLAS" and isinstance(meta.get("review_ref"), str)
            and meta["review_ref"].strip(), "PCA needs explicit review reference")
    for k in ("source_ref", "model", "population"):
        require(isinstance(meta.get(k), str) and meta[k].strip(), f"PCA missing {k}")
    columns = meta.get("components")
    require(isinstance(columns, list) and columns and all(isinstance(c, str) and c.startswith("PC") and c[2:].isdigit() for c in columns)
            and len(set(columns)) == len(columns), "PCA component IDs")
    path = manifest_path.parent / meta["scores_file"]
    require(path.resolve().parent == manifest_path.parent.resolve(), "PCA CSV must be adjacent to manifest")
    require(sha(path) == meta.get("scores_sha256"), "PCA scores hash mismatch")
    rows = index(read_csv(path), "episode")
    ids = meta.get("eligible_ids")
    require(isinstance(ids, list) and len(ids) == len(set(ids)) and set(ids) <= set(eligible)
            and set(rows) == set(ids) and len(rows) == meta.get("n") and rows, "PCA coverage mismatch")
    for row in rows.values():
        require(set(row) == {"episode", *columns}, "PCA scores columns mismatch")
    scores = {ident: {c: float(row[c]) for c in columns} for ident, row in rows.items()}
    require(all(math.isfinite(v) for r in scores.values() for v in r.values()), "PCA nonfinite score")
    public = {k: meta[k] for k in ("source_ref", "model", "population", "review_ref", "n", "components", "scores_sha256")}
    return {**public, "scores": scores, "manifest_sha256": sha(manifest_path)}


def build_data(pca_manifest=None, source_commit=BASE):
    rows, digest = load()
    audit = read_json(EPISODE / FILES[4])
    provenance = read_json(EPISODE / FILES[1])
    require(audit["sha256"] == digest == provenance["sha256"], "Source / audit hash mismatch")
    checks = index(read_csv(EPISODE / FILES[3]), "episode")
    clusters = index(read_csv(EPISODE / FILES[5]), "episode")
    run_manifest = read_json(EPISODE / FILES[8])
    registry = read_json(EPISODE / FILES[9])
    o1 = read_json(EPISODE / FILES[7])
    require(run_manifest["source_sha256"] == digest == o1["source_sha256"], "O1 input hash mismatch")
    for name in ("cluster_assignments.csv", "associations.csv", "o1_results.json"):
        require(sha(EPISODE / "research/results" / name) == run_manifest["output_sha256"][name], f"Changed O1: {name}")
    require(registry["executions"]["BR-09"]["o1_status"] == "EXECUTED_PARTIAL", "Review BR-09 registry before rebuilding")
    require(registry["executions"]["BR-07"]["o1_status"] == "EXECUTED_PARTIAL", "Review BR-07 registry before rebuilding")
    ids = {r["id"] for r in rows}
    expected_ids = {f"S{s:02}E{e:02}" for s in range(1, 32) for e in range(1, 14)}
    hosts = {r["id"] for r in rows if not r["guest"]}
    require(ids == expected_ids == set(checks) and hosts == set(clusters) and len(hosts) == 381, "Coverage mismatch")
    flags = [c for c in rows[0]["flags"] if c not in AUTHOR]
    vectors = Counter(tuple(r["motifs"].values()) for r in rows)
    hierarchy = defaultdict(list)
    for rule in audit["hierarchy_checks"]:
        for ident in rule["exceptions"]:
            hierarchy[ident].append(f'{rule["child"]}=1 / {rule["parent"]}=0')
    duplicates = {ident: ids for ids in audit["duplicate_title_groups"].values() for ident in ids}
    profiles = []
    for r in sorted(rows, key=lambda item: item["id"]):
        i = r["id"]
        a = checks[i]
        f = r["flags"]
        zero = not any(f.values())
        require(a["title"] == r["title"] and int(a["season"]) == r["season"] and int(a["episode_num"]) == int(i[-2:])
                and all(int(a[k.lower()]) == f[k] for k in AUTHOR)
                and int(a["positive_marks"]) == sum(f.values()) and bool(int(a["vignette_incomplete"])) == zero
                and int(a["person"]) == f["PERSON"] and (i in audit["zero_positive_rows"]) == zero, f"Audit mismatch: {i}")
        c = clusters.get(i)
        assignments = None if c is None else {
            "jaccard": int(c["jaccard_k4"]), "euclidean": int(c["euclidean_k4"]),
            "without_tree": int(c["without_tree_k4"]), "medoid": c["is_jaccard_medoid"] == "True",
        }
        require(c is None or (int(c["season"]) == r["season"] and all(0 <= assignments[k] < 4 for k in ("jaccard", "euclidean", "without_tree"))), f"Invalid cluster {i}")
        profiles.append({
            "id": i, "title": r["title"], "season": r["season"], "number": int(i[-2:]),
            "author": "host" if not f["GUEST"] else "steve" if f["STEVE_ROSS"] else "diane" if f["DIANE_ANDRE"] else "unknown",
            "tags": [k for k in flags if f[k]], "families": [k for k in FEATURES if r["motifs"][k]],
            "zero": zero, "profileSupport": vectors[tuple(r["motifs"].values())],
            "hierarchy": hierarchy[i], "duplicateTitle": duplicates.get(i, []), "clusters": assignments,
        })
    pairs = []
    host_profiles = [r for r in profiles if r["author"] == "host"]
    for a in read_csv(EPISODE / FILES[6]):
        x, y = a["motif_a"], a["motif_b"]
        counts = Counter((x in r["families"], y in r["families"]) for r in host_profiles)
        require([counts[k] for k in ((True, True), (True, False), (False, True), (False, False))]
                == [int(a[k]) for k in ("n11", "n10", "n01", "n00")], "Pair support mismatch")
        require(int(a["n"]) == 381, "Pair denominator mismatch")
        pairs.append({"a": x, "b": y, "n": 381, "observed": int(a["n11"]),
                      "expected": float(a["expected_n11"]), "lift": float(a["lift"]) if a["lift"] else None,
                      "q": float(a["q_bh_66"]), "shared": a["shared_input_columns"]})
    require(len(pairs) == 66 and len({(p["a"], p["b"]) for p in pairs}) == 66, "Pair coverage mismatch")
    pca = optional_pca(pca_manifest, digest, hosts)
    return {
        "datasetId": "bob-ross", "unit": "episodio", "datasetHash": digest, "sourceCommit": source_commit,
        "sourceUrl": provenance["source_url"], "license": provenance["license"], "licenseUrl": provenance["license_url"],
        "sources": {p: sha(EPISODE / p) for p in FILES},
        "familyDefinitions": {k: {"label": LABELS[k], "columns": list(v)} for k, v in FEATURES.items()},
        "tags": flags, "episodes": profiles, "pairs": sorted(pairs, key=lambda p: (p["observed"], p["a"], p["b"])),
        "cluster": {"method": "k-medoids exploratorio, k=4, 12 familias", "n": 381,
                    "medoids": next(g["medoids"] for g in o1["BR-09"]["k_grid"] if g["k"] == 4),
                    "status": "O1 parcial, revisión científica pendiente"},
        "pca": pca,
    }


def write(data, output=HERE):
    output.mkdir(parents=True, exist_ok=True)
    (output / "data").mkdir(exist_ok=True)
    serialized = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    (output / "data/atlas.json").write_text(serialized + "\n", encoding="utf-8")
    # Escape HTML-script delimiter characters (including untrusted text), not just quotes.
    escaped = serialized.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    template = (HERE / "template.html").read_text(encoding="utf-8")
    html = template.replace("/*__ATLAS_CSS__*/", (HERE / "atlas.css").read_text())
    html = html.replace("/*__SELECTION_JS__*/", (EPISODE.parents[1] / "shared/visualization/observation-selection.js").read_text())
    html = html.replace("/*__ATLAS_JS__*/", (EPISODE.parents[1] / "shared/visualization/adl-visual.js").read_text()+"\n"+(HERE / "atlas.js").read_text())
    html = html.replace("__ATLAS_DATA__", escaped)
    (output / "index.html").write_text(html, encoding="utf-8")
    manifest = read_json(HERE / "manifest.template.json")
    manifest.update(source_commit=data["sourceCommit"], input_sha256=data["sources"],
                    output_sha256={p: sha(output / p) for p in ("index.html", "data/atlas.json")},
                    qa={"browser": "PENDING", "notes": "Build does not certify browser QA."})
    if data["pca"]:
        p = data["pca"]
        manifest["charts"].append({
            "chart_id": "BR-ATLAS-06", "title": "Scores de componentes principales por episodio",
            "question_id": "BR-09", "type": "interactive diverging observation matrix",
            "chart_path": "index.html", "data_source": "data/atlas.json", "evidence_ref": p["source_ref"],
            "code_ref": "build.py; atlas.js", "population": p["population"], "n": p["n"],
            "denominator": "Cobertura declarada en manifiesto de scores; sin score = no medido",
            "unit": "score del componente en la escala del modelo: " + p["model"],
            "baseline": "Score cero; escala divergente simétrica por componente; absoluta máxima en población medida",
            "uncertainty": "Coordenadas exploratorias; signo arbitrario; no calidad artística ni estabilidad demostrada",
            "alt_text": "Mosaico de scores reales de un modelo revisado, negativo/positivo y valor exacto en inspector",
            "rights_status": "DATA_ONLY",
        })
        manifest["limitations"][1] = "PCA importado mediante manifiesto revisado; no se infiere aprobación científica global."
        manifest["pca_input"] = {k:v for k,v in p.items() if k != "scores"}
    for chart in manifest["charts"]:
        chart.update(dataset_hash=sha(output / "data/atlas.json"), mobile_checked=False, desktop_checked=False)
        chart["code_ref"]="build.py"
        if chart["chart_id"] != "BR-ATLAS-06":
            evidence={"BR-ATLAS-01":"research/evidence/episode_audit.csv","BR-ATLAS-02":"research/results/associations.csv",
                      "BR-ATLAS-03":"data/elements-by-episode.csv","BR-ATLAS-04":"research/results/cluster_assignments.csv",
                      "BR-ATLAS-05":"research/evidence/data_audit.json"}[chart["chart_id"]]
            chart["evidence_ref"]="repo:discovery_labs/episodes/bob-ross/"+evidence
        else:
            # The reviewed input is already checked by optional_pca; manifest references derivative.
            chart["evidence_ref"]="data/atlas.json"
    manifest["raw_dataset_sha256"]=data["datasetHash"]
    (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-commit", default=BASE)
    parser.add_argument("--pca-manifest", type=Path)
    parser.add_argument("--output", type=Path, default=HERE)
    args = parser.parse_args()
    data = build_data(args.pca_manifest, args.source_commit)
    write(data, args.output)
    print(f'Atlas: {len(data["episodes"])} episodes · {len(data["pairs"])} measured pairs · PCA {"imported" if data["pca"] else "not integrated"}')


if __name__ == "__main__":
    main()
