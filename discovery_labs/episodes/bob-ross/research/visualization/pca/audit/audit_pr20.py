#!/usr/bin/env python3
"""Read-only inspection of the archived PR #20 HTML. Never imports or fits PCA.

Run in a git checkout with the pinned PR head available. Writes audit artifacts
only, not the measured viewer bundle, the atlas, or the execution registry.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import re
import statistics as st
import subprocess

HERE = Path(__file__).resolve().parent
EPISODE = "discovery_labs/episodes/bob-ross"
BASE = "77af440ab8efb83ef2e7fe7957412589c985b298"
HEAD = "5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb"
ZERO = {"S09E10", "S15E04", "S26E10"}
HASH = "42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"
ATLAS = "research/visualization/atlas/data/atlas.json"
GUIDE = "research/continuation_guide.html"
REGISTRY = "research/execution_registry.json"
MANIFEST = "research/continuation_manifest.json"


def git_blob(ref, file):
    return subprocess.check_output(["git", "show", f"{ref}:{EPISODE}/{file}"], cwd=HERE)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def corr(a, b):
    if st.pstdev(a) == 0 or st.pstdev(b) == 0:
        return None
    return st.correlation(a, b)


def close(a, b, tol=1e-8):
    return math.isclose(a, b, abs_tol=tol, rel_tol=tol)


def best_match(matrix):
    """Four-by-four maximum absolute correlation; ties lexicographic, not rank."""
    return max(itertools.permutations(range(4)),
               key=lambda p: sum(abs(matrix[i][j]) for i, j in enumerate(p)))


def audit():
    registry = json.loads(git_blob(BASE, REGISTRY))
    require(registry["HF02"] == "PENDING" and registry["O2_future_activation"] == "BLOCKED_PENDING_HF02",
            "Historical gate changed; review before rerunning this audit")
    atlas_raw = git_blob(BASE, ATLAS)
    atlas = json.loads(atlas_raw)
    manifest_raw = git_blob(HEAD, MANIFEST)
    manifest = json.loads(manifest_raw)
    guide_raw = git_blob(HEAD, GUIDE)
    source = {f: digest(git_blob(HEAD, f)) for f in
              (GUIDE, MANIFEST, "research/run_continuation.py", "research/CONTINUATION_PROTOCOL.md",
               "data/elements-by-episode.csv")}
    require(source["research/run_continuation.py"] == manifest["code_sha256"], "Code hash mismatch")
    require(source["research/CONTINUATION_PROTOCOL.md"] == manifest["protocol_sha256"], "Protocol hash mismatch")
    require(source["data/elements-by-episode.csv"] == manifest["input_sha256"] == atlas["datasetHash"] == HASH ==
            digest(git_blob(BASE, "data/elements-by-episode.csv")), "Dataset hash mismatch")
    # The report embeds only a lossy presentation derivative, not the 43 original output files.
    files = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", HEAD, f"{EPISODE}/research/continuation_results"],
                                    cwd=HERE).decode().splitlines()
    payload = json.loads(re.search(r'<script type="application/json" id="results">(.*?)</script>',
                                  guide_raw.decode(), re.S)[1])
    by_id = {r["id"]: r for r in atlas["episodes"]}
    rows = {r["id"]: r for r in payload["episodes"]}
    require(len(by_id) == len(rows) == len(payload["episodes"]) == 403 and by_id.keys() == rows.keys(), "Roster differs")
    for ident, r in rows.items():
        a = by_id[ident]
        require(r["title"] == a["title"] and r["guest"] == (a["author"] != "host"), f"Metadata differs {ident}")
        require(set(payload["labels"][i] for i in r["labels"]) == set(a["tags"]), f"Tags differ {ident}")
        require(set(r["motifs"]) - {"cabana", "invierno"} == set(a["families"]), f"Families differ {ident}")
    hosts = {i for i, a in by_id.items() if a["author"] == "host"}
    require(len(hosts) == 381 and {i for i in hosts if by_id[i]["zero"]} == ZERO, "Host/zero roster differs")
    variants, scores = {}, {}
    models = payload["pca"]
    expected = {f"{r}_{s}_{n}" for r in ("familias", "etiquetas") for s in ("centrado", "estandarizado") for n in (381, 378)}
    require(set(models) == expected, "Incomplete variant grid")
    for index, (key, model) in enumerate(models.items()):
        rep, scaling, n = key.split("_")
        n = int(n)
        col = "families" if rep == "familias" else "tags"
        names = model["variables"]
        ids = sorted(i for i, r in rows.items() if r["pca"][index] is not None)
        require(set(ids) == hosts - (ZERO if n == 378 else set()) and model["n"] == n, "PCA population differs")
        require(len(names) == (12 if col == "families" else 60), "Unexpected dimension")
        matrix = {k: [int(k in by_id[i][col]) for i in ids] for k in names}
        p = {k: st.mean(v) for k, v in matrix.items()}
        require(all(0 < p[k] < 1 for k in names), "Constant retained")
        candidates = list(atlas["familyDefinitions"] if col == "families" else atlas["tags"])
        require(set(candidates) == set(names) | set(model["removed"]), "Exclusions incomplete")
        for k, reason in model["removed"].items():
            v = [int(k in by_id[i][col]) for i in ids]
            typ, arg = reason.split(":")
            require((typ == "constant" and all(x == int(arg) for x in v)) or
                    (typ == "duplicate" and v == matrix[arg]), f"Bad exclusion {k}")
        require(len(set(tuple(v) for v in matrix.values())) == len(names), "Duplicates retained")
        total = sum(n/(n-1)*(1 if scaling == "estandarizado" else q*(1-q)) for q in p.values())
        require(close(total, model["total_variance"]), "Trace differs from binary variance")
        spectrum = model["variance_ratios"]
        require(len(spectrum) == len(names) and close(sum(spectrum), 1) and all(a >= b >= 0 for a,b in zip(spectrum, spectrum[1:])),
                "Invalid spectrum")
        score = {i: rows[i]["pca"][index] for i in ids}
        require(all(len(v) == 4 and all(math.isfinite(x) for x in v) for v in score.values()), "Invalid score")
        scores[key] = score
        axes = []
        for j, pc in enumerate(model["pca"]):
            values = [score[i][j] for i in ids]
            require(pc["pc"] == j+1 and close(pc["variance"], spectrum[j]), "Rank/variance mismatch")
            eigenvalue = spectrum[j]*total
            require(abs(st.mean(values)) < .00011 and close(st.variance(values), eigenvalue, .00025), "Rounded score moments mismatch")
            for k in range(j):
                require(abs(st.covariance(values, [score[i][k] for i in ids])) < .00025, "Rounded score covariance mismatch")
            denom = [sum(k in by_id[i][col] for k in names) for i in ids]
            raw_counts = [len(by_id[i]["tags"]) for i in ids]
            require(close(corr(values, denom), pc["count_corr"], .0003), "Reported count correlation differs")
            for sign, weights in pc["loadings"].items():
                for label, weight, prevalence in weights:
                    require(label in names and close(prevalence, p[label]) and ((weight > 0) == (sign == "positive")), "Bad signed weight/prevalence")
            pass_rule = pc["variance"] > pc["null_p95"] and pc["bootstrap_cosine_p10"] >= .8 and pc["gap"] >= .1
            require(pass_rule == pc["passes_internal"], "Internal decision rule differs")
            lo = sorted(ids, key=lambda i:(score[i][j], i))
            hi = sorted(ids, key=lambda i:(-score[i][j], i))
            center = sorted(ids, key=lambda i:(abs(score[i][j]), i))
            def item(i):
                a = by_id[i]
                return {"id": i, "title": a["title"], "score_rounded": score[i][j],
                        "tags": a["tags"], "families": a["families"], "zero": a["zero"]}
            cases = {}
            for region, ordering in [("low",lo), ("high",hi), ("middle",center)]:
                reported = pc[region]
                criterion = lambda i: -score[i][j] if region == "high" else abs(score[i][j]) if region == "middle" else score[i][j]
                require(len(set(reported)) == len(reported) and set(reported) <= set(ids) and
                        max(map(criterion, reported)) <= criterion(ordering[len(reported)-1]) + .00011, f"{key} PC{j+1} {region} not near reported extreme")
                cases[region] = [item(i) for i in reported]
            # Explicit rivals: among top/bottom 10%, find a case lacking the dominant
            # same-pole tag, or containing the dominant opposite-pole tag. No claims about visual absences.
            tail_n = math.ceil(n*.10)
            rivals = []
            for pole, ordering, opposite in [("high", hi, "negative"), ("low", lo, "positive")]:
                same = "positive" if pole == "high" else "negative"
                w = pc["loadings"][same]
                other = pc["loadings"][opposite]
                for relation, label, predicate in ([("sin etiqueta dominante propia", w[0][0], lambda a,l: l not in a[col])] if w else []) + ([("con etiqueta dominante opuesta",other[0][0], lambda a,l:l in a[col])] if other else []):
                    matches = [i for i in ordering[:tail_n] if not by_id[i]["zero"] and predicate(by_id[i], label)]
                    rivals.append({"pole":pole,"rule":relation,"label":label,"tail_n":tail_n,"count":len(matches),
                                   "case": item(matches[0]) if matches else None})
            axes.append({**pc, "eigenvalue_from_trace": eigenvalue,
                         "raw64_count_corr_from_rounded":corr(values,raw_counts),
                         "cases": cases, "rivals":rivals})
        variants[key] = {"n":n,"variables":names,"removed":model["removed"],"null_blocks":model["null_blocks"],
                         "total_variance":total,"spectrum":spectrum,
                         "top2_subspace_cosine_p10":model["top2_subspace_cosine_p10"],"axes":axes}
    # Comparable score-space, not direct dot products between unlike feature spaces.
    comparisons = []
    for a,b in itertools.combinations(variants,2):
        # Retain all pairwise comparisons as audit diagnostics, not re-fitted models.
        common = sorted(scores[a].keys() & scores[b].keys())
        m = [[corr([scores[a][k][i] for k in common], [scores[b][k][j] for k in common])
              for j in range(4)] for i in range(4)]
        p = best_match(m)
        comparisons.append({"a":a,"b":b,"n":len(common),"correlations":m,
                            "matches":[{"a_pc":i+1,"b_pc":j+1,"r":m[i][j]} for i,j in enumerate(p)]})
    return {"status":"ARCHIVE_AUDIT_ONLY_NOT_REVIEWED","question":"BR-09","main_commit":BASE,"pr20_head":HEAD,
            "gate":"HF02_PENDING — PCA PLAN_ONLY","dataset_hash":HASH,"atlas_sha256":digest(atlas_raw),
            "source_sha256":source,"manifest_file_count":len(manifest["files"]),"tracked_result_files":files,
            "checks":{"roster_tags_families":403,"variants":8,"axes_with_partial_weights_scores":32,
                      "full_direction_score_csv_verified":False,"null_and_bootstrap_reproduced":False,"models_fitted":0},
            "variants":variants,"comparisons":comparisons}


def write_report(out):
    from render_audit import render
    result = audit()
    raw = json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2)+"\n"
    (out/"audit.json").write_text(raw, encoding="utf-8")
    (out/"index.html").write_text(render(result),encoding="utf-8")
    paths = ["audit_pr20.py","render_audit.py","PROTOCOL.md","README.md","test_audit.py"]
    manifest = {"status":result["status"],"question_id":"BR-09","base_commit":BASE,"pr20_head":HEAD,
                "dataset_hash":HASH,"sources":result["source_sha256"],"atlas_sha256":result["atlas_sha256"],
                "gate_unchanged":True,"charts":[],
                "audit_figures":[{"id":"BR09-PCA-AUDIT-01","data":"audit.json#/variants","kind":"archived variance vs archived null P95",
                                  "n":"381 or 378","unit":"fraction of total variance","status":"UNREVIEWED ARCHIVE",
                                  "uncertainty":"Null P95, not confidence interval; not rerun","rights":"DATA_ONLY"},
                                 {"id":"BR09-PCA-AUDIT-02","data":"audit.json#/comparisons","kind":"matched rounded score correlation",
                                  "n":"common IDs","unit":"Pearson r","status":"ARCHIVE DIAGNOSTIC",
                                  "uncertainty":"First four archived components only; not bootstrap","rights":"DATA_ONLY"}],
                "files":{p:digest((out/p).read_bytes()) for p in ("audit.json","index.html")},
                "code":{p:digest((HERE/p).read_bytes()) for p in paths},
                "qa":{"scientific_approval":False,"browser_checked":False,"full_csv_verified":False}}
    (out/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check",action="store_true")
    args = ap.parse_args()
    if args.check:
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            write_report(out)
            for name in ("audit.json","index.html","manifest.json"):
                require((out/name).read_bytes() == (HERE/name).read_bytes(), f"Stale {name}")
    else:
        write_report(HERE)
