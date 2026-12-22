"""Reproduce T25's frozen fits for a private, scientifically unapproved atlas.

No resampling, tuning, images or external calls. The public build stays guarded.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path
import numpy as np

import build

T25 = build.RESEARCH / "t25"
sys.path.insert(0, str(T25))
from pca import AUTHOR, EXCLUDED, FAMILIES, fit, matrix, score_match

ROOT = build.RESEARCH.parent
REFERENCE = "etiquetas_centrado_381"
DEFAULT = "familias_estandarizado_381"
SOURCE_COMMIT = "2287920b8f5978a2d0221bf88dc354cd2ef44156"
DATA_HASH = "42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"


def require_fit(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=1e-8, rtol=1e-7)


def assemble(root=ROOT):
    root = Path(root)
    research = root / "research"
    dataset = root / "data/elements-by-episode.csv"
    build.require(hashlib.sha256(dataset.read_bytes()).hexdigest() == DATA_HASH, "Unexpected dataset")
    # read_inputs checks the repository evidence and requires the audited roster.
    # The preview uses exactly the frozen dataset bytes; no re-approval implied.
    import csv
    with dataset.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    hosts = [r for r in rows if r["GUEST"] == "0"]
    build.require(len(rows)==403 and len(hosts)==381, "Population mismatch")
    planfile = research / "visualization/pca/audit/redundancy_plan.json"
    build.require(hashlib.sha256(planfile.read_bytes()).hexdigest()=="521d5c1a0249655d534b724269dd0fa90c9c8c84468c6fdf450941307aca520e", "Unexpected redundancy plan")
    plan = json.loads(planfile.read_text())
    report = json.loads((research / "t25/results/pca_summary.json").read_text())
    build.require(report["status"]=="EXECUTED_ISOLATED_NOT_REVIEWED", "Unexpected source status")
    tags = {c:[c] for c in rows[0] if c not in {"EPISODE","TITLE"} | AUTHOR}
    reduced = {**plan["groups"], **{c:[c] for c in plan["singletons"]}}
    definitions = {"familias":FAMILIES, "etiquetas":{c:v for c,v in tags.items() if c not in EXCLUDED},
                   "reduced_with_frame":reduced,"reduced_without_frame":{k:v for k,v in reduced.items() if k!="FRAME_ANY"}}
    labels = {"familias":"12 familias","etiquetas":"Etiquetas históricas","reduced_with_frame":"Reducida con marco","reduced_without_frame":"Reducida sin marco"}
    variants, models = [], {}
    for key, evidence in report["variants"].items():
        rep, scale, n = key.rsplit("_", 2)
        n = int(n); std = scale == "estandarizado"
        roster = hosts if n==381 else [r for r in hosts if r["EPISODE"] not in build.ZERO_IDS]
        ids = [r["EPISODE"] for r in roster]
        names = evidence["variables"]
        defs = {k:definitions[rep][k] for k in names}
        x = matrix(roster, defs)
        counts = matrix(roster, tags).sum(axis=1)
        eigen, directions, scores, avg, _, _ = fit(x, std, True)
        ratios = eigen / eigen.sum()
        require_fit(ratios, evidence["variance_ratios"])
        components = []
        for i, direction in enumerate(directions):
            c = {"id":f"PC{i+1}","eigenvalue":float(eigen[i]),"variance_ratio":float(ratios[i]),
                 "weights":dict(zip(names, map(float,direction))),"interpretation_status":"PENDING"}
            if i < len(evidence["axes"]):
                a = evidence["axes"][i]
                require_fit(ratios[i],a["variance"])
                for w in a["weights"]:
                    require_fit(c["weights"][w["motif"]],w["weight"])
                    require_fit(avg[names.index(w["motif"])],w["prevalence"])
                for cases in a["cases"].values():
                    for case in cases:
                        j = ids.index(case["episode"])
                        require_fit(scores[j,i],case["score"])
                        build.require(set(case["positive"])=={k for k,on in zip(names,x[j]) if on},"Case labels differ")
                c.update(parallel_q95=a["null_p95"],
                         stability={"method":"Bootstrap de temporadas (coseno absoluto, P10/P50/P90)","resamples":evidence["enhanced_boot_count"],
                                    "low":a["cosine_p10"],"median":a["cosine_median"],"high":a["cosine_p90"]},
                         interpretation_status="PENDING" if a["passes_geometry"] else "UNSTABLE",
                         review_note="Supera los criterios geométricos predefinidos de T25; falta revisión." if a["passes_geometry"] else "Falla al menos un criterio geométrico de T25; no nombrar como estilo.")
            components.append(c)
        obs = [{"episode_id":r["EPISODE"],"title":r["TITLE"].strip('"'),"season":int(r["EPISODE"][1:3]),
                "scores":dict(zip([c["id"] for c in components],map(float,scores[j]))),
                "motifs":[k for k,on in zip(names,x[j]) if on],"label_count":int(counts[j]),"zero_record":bool(counts[j]==0)} for j,r in enumerate(roster)]
        variants.append({"id":key,"label":f"{labels[rep]} · {scale} · {n}",
                         "population":"Fichas sin GUEST"+(" sin tres ceros" if n==378 else ""),
                         "period":"Temporadas 1–31","representation":"families" if rep=="familias" else "labels",
                         "scaling":"standardized" if std else "centered","n":n,
                         "transformation":"OR de etiquetas por variable; "+scale,
                         "redundancies":labels[rep]+"; representación congelada en T25",
                         "sign_rule":"Peso de máximo valor absoluto positivo","excluded_variables":sorted((set(tags)-set(names) if rep=="etiquetas" else set()) | set(evidence["dropped"])),
                         "variables":[{"id":name,"definition":" OR ".join(defs[name]),"prevalence":float(avg[j])} for j,name in enumerate(names)],
                         "total_variance":float(eigen.sum()),"components":components,"scores":obs,
                         "parallel_method":f"{evidence['null_count']} réplicas nulas por permutación en bloques de temporada y etiquetas relacionadas; sólo PC1–4."})
        models[key] = {"ids":ids,"scores":scores}
    build.require(len(variants)==16, "Expected 16 frozen variants")
    # Verify every existing cross-variant comparison from T25.
    for key, old in report["selected_comparisons"].items():
        a,b = key.split(" -> "); new = score_match(models[a],models[b])
        build.require(new["n_common"]==old["n_common"],"Common population differs")
        for x,y in zip(new["pairs"],old["pairs"]):
            build.require((x["pc"],x["other_pc"])==(y["pc"],y["other_pc"]),"Matched axes differ")
            require_fit(x["r"],y["r"])
        require_fit(new["top4_subspace_cosines"],old["top4_subspace_cosines"])
    comparisons=[]
    for key in models:
        if key == REFERENCE: continue
        # Adapter-only geometry against the reader's predeclared reference.
        m = score_match(models[REFERENCE],models[key])
        comparisons.append({"variant_id":key,"common_n":m["n_common"],
          "method":"Asignación húngara por correlación absoluta de scores (4 × 6); ángulos por QR/SVD",
          "limitation":"Correspondencia matemática, sin identidad semántica ni revisión; orientación alineada al signo de referencia.",
          "matches":[{"reference_pc":f"PC{p['pc']}","variant_pc":f"PC{p['other_pc']}","orientation":1 if p["r"]>=0 else -1,
                      "identified":False,"score_correlation":abs(p["r"])} for p in m["pairs"]],
          "subspaces":[{"reference_pcs":[f"PC{i}" for i in range(1,5)],"variant_pcs":[f"PC{i}" for i in range(1,5)],
                        "angles_deg":np.degrees(np.arccos(np.clip(m["top4_subspace_cosines"],0,1))).tolist(),"geometry":"Subespacios de scores sobre episodios comunes"}]})
    return build.validate_bundle({"status":"MEASURED_PENDING_REVIEW","method":"PCA","source_commit":SOURCE_COMMIT,"dataset_hash":DATA_HASH,
          "approval_ref":"PENDING","evidence_ref":"research/t25/results/pca_summary.json","code_ref":"research/t25/pca.py + research/visualization/pca/review.py",
          "licence":"Datos tabulares del repositorio; no incluye imágenes ni derechos audiovisuales.",
          "reference_id":REFERENCE,"preview_default_id":DEFAULT,"variants":variants,"comparisons":comparisons},preview=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True,help="Private HTML outside the published reader")
    args=p.parse_args()
    if args.output.resolve()==(build.MODULE/"index.html").resolve():
        p.error("Review cannot overwrite official index.html")
    bundle=assemble()
    args.output.write_text(build.render(bundle,preview=True),encoding="utf-8")
    print(f"Validated {len(bundle['variants'])} variants; private preview: {args.output}")


if __name__=="__main__": main()
