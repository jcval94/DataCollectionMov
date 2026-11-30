#!/usr/bin/env python3
"""Assemble visual derivatives from frozen O1 results; no experiment execution."""
from __future__ import annotations
import csv
import hashlib
import html
import itertools
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[2]
RESEARCH = EPISODE / "research"
sys.path.insert(0, str(EPISODE))
from run import FEATURES, load  # canonical transformation, not run.study

SOURCE_COMMIT = "ed37bcbda1b8d98003fb0b9c4f5488b35e9cb9e9"
NAMES = dict(zip(FEATURES, ("Árboles", "Montañas", "Lagos", "Ríos", "Mar", "Nieve", "Cascadas",
                            "Estructuras", "Nubes", "Rocas", "Sol", "Flores")))
NAMES.update(cabin="Cabaña", winter="Invierno")
SOURCES = ("research/results/associations.csv", "research/results/o1_results.json",
           "research/evidence/episode_audit.csv", "data/elements-by-episode.csv",
           "research/audit.py", "run.py")
NUMERIC = ("expected_n11", "lift", "odds_ratio", "p_fisher_two_sided", "q_bh_66")
COUNTS = ("n", "n11", "n10", "n01", "n00")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def close(a, b):
    return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)


def validate_pair(p, episodes):
    """Independent QA of displayed counts/references; do not rerun Fisher/BH."""
    a, b = p["motif_a"], p["motif_b"]
    counts = {k: 0 for k in ("n11", "n10", "n01", "n00")}
    for e in episodes:
        counts["n" + str(e["motifs"][a]) + str(e["motifs"][b])] += 1
    check(p["n"] == len(episodes) and all(p[k] == v for k, v in counts.items()), f"2x2 {a}/{b}")
    expected = (p["n11"] + p["n10"]) * (p["n11"] + p["n01"]) / p["n"]
    check(close(p["expected_n11"], expected) and close(p["lift"], p["n11"] / expected), f"baseline {a}/{b}")
    denominator = p["n10"] * p["n01"]
    check(p["or_boundary"] == (denominator == 0), f"OR boundary {a}/{b}")
    check((p["odds_ratio"] is None if not denominator else
           close(p["odds_ratio"], p["n11"] * p["n00"] / denominator)), f"OR {a}/{b}")


def assemble():
    rows, rawhash = load()
    with (RESEARCH / "evidence/episode_audit.csv").open(encoding="utf8", newline="") as fh:
        audit = {r["episode"]: r for r in csv.DictReader(fh)}
    check(len(rows) == len(audit) == 403 and {r["id"] for r in rows} == set(audit), "audit coverage")
    episodes = []
    for r in rows:
        x = audit[r["id"]]
        check(r["title"] == x["title"] and r["guest"] == int(x["guest"]), "audit identity")
        if r["guest"]:
            continue
        episodes.append({"id": r["id"], "title": r["title"], "season": r["season"],
                         "zero_record": not any(r["flags"].values()),
                         "vignette_incomplete": bool(int(x["vignette_incomplete"])),
                         "motifs": {**r["motifs"], "cabin": r["flags"]["CABIN"], "winter": r["flags"]["WINTER"]}})
    check(len(episodes) == 381, "host size")
    pairs = []
    with (RESEARCH / "results/associations.csv").open(encoding="utf8", newline="") as fh:
        source_pairs = list(csv.DictReader(fh))
    for r in source_pairs:
        p = {**r, **{k: int(r[k]) for k in COUNTS},
             **{k: float(r[k]) if r[k] else None for k in NUMERIC},
             "or_boundary": r["or_boundary"] == "True"}
        p["id"] = p["motif_a"] + "--" + p["motif_b"]
        check(set(p["shared_input_columns"].split(";") if p["shared_input_columns"] else []) ==
              set(FEATURES[p["motif_a"]]) & set(FEATURES[p["motif_b"]]), "shared input")
        validate_pair(p, episodes)
        pairs.append(p)
    check([(p["motif_a"], p["motif_b"]) for p in pairs] == list(itertools.combinations(FEATURES, 2)), "66 canonical pairs")
    o1 = json.loads((RESEARCH / "results/o1_results.json").read_text())
    br = o1["BR-07"]
    check(o1["source_sha256"] == rawhash and br["tested_pairs"] == len(pairs), "O1 provenance")
    check(sum(p["q_bh_66"] < .05 for p in pairs) == br["fdr_bh_below_05"], "BH source count")
    cw = {"id": "cabin--winter", "motif_a": "cabin", "motif_b": "winter",
          "q_bh_66": None, "shared_input_columns": "", **br["cabin_winter"]}
    validate_pair(cw, episodes)
    complete = [e for e in episodes if not e["vignette_incomplete"]]
    validate_pair({**cw, **cw["complete_case_sensitivity"]}, complete)
    check(len(complete) == 378, "sensitivity size")
    return {"source_commit": SOURCE_COMMIT, "raw_sha256": rawhash,
            "source_hashes": {p: sha(EPISODE / p) for p in SOURCES},
            "n": len(episodes), "all_n": len(rows), "guest_n": len(rows)-len(episodes),
            "families": [{"key": k, "name": NAMES[k], "columns": list(v),
                          "count": sum(e["motifs"][k] for e in episodes)} for k, v in FEATURES.items()],
            "extra_labels": [{"key": k, "name": NAMES[k], "columns": [k.upper()],
                              "count": sum(e["motifs"][k] for e in episodes)} for k in ("cabin", "winter")],
            "pairs": pairs, "cabin_winter": cw, "episodes": episodes,
            "significance_count": br["fdr_bh_below_05"], "permutations": o1["permutations"],
            "bootstrap_replicates": o1["bootstrap_replicates"], "seed": o1["seed"],
            "status": "EXECUTED_O1_EXPLORATORY_NOT_APPROVED"}


def color(lift):
    if lift == 0:
        return "#6a3c80"
    t = min(abs(math.log2(lift))/3, 1)
    base = (249, 247, 238)
    end = (14, 108, 110) if lift > 1 else (188, 77, 22)
    return "#" + "".join(f"{round(a+(b-a)*t):02x}" for a,b in zip(base,end))


def svg(data):
    """Static, legible fallback: same values and color mapping as interactive matrix."""
    keys = [f["key"] for f in data["families"]]
    pairs = {(p["motif_a"], p["motif_b"]): p for p in data["pairs"]}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 990 900" role="img" aria-labelledby="t d">',
           '<title id="t">Afinidades pictóricas: lift de 66 pares</title><desc id="d">Matriz triangular de doce familias, con lift cero explícito y columnas compartidas señaladas. 381 episodios sin invitados.</desc>',
           '<rect width="990" height="900" fill="#fffdf8"/>',
           '<g font-family="sans-serif" font-size="13" fill="#233d35">',
           '<text x="24" y="32" font-size="23" font-weight="bold">Afinidades y exclusiones anotadas · 381 episodios</text>',
           '<text x="24" y="58">Lift = observado / esperado; 1 = independencia. * q BH &lt; 0,05 · † etiqueta compartida.</text>']
    for i,k in enumerate(keys):
        x=155+i*68
        out.append(f'<text transform="translate({x+31},153) rotate(-55)" text-anchor="start">{NAMES[k]}</text>')
        y=170+i*51
        out.append(f'<text x="145" y="{y+29}" text-anchor="end">{NAMES[k]}</text>')
        for j in range(i+1,len(keys)):
            p=pairs[k,keys[j]]; lift=p["lift"]; xx=155+j*68
            fill=color(lift)
            rgb=tuple(int(fill[z:z+2],16)/255 for z in (1,3,5))
            lum=sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722),rgb))
            fg="#000" if lum>.179 else "#fff"
            mark=("*" if p["q_bh_66"]<.05 else "")+("†" if p["shared_input_columns"] else "")
            out.append(f'<rect x="{xx}" y="{y}" width="65" height="48" rx="4" fill="{fill}"/><text x="{xx+32}" y="{y+29}" text-anchor="middle" fill="{fg}">{lift:.2f}{mark}</text>')
    out += ['<text x="24" y="828">Morado: cero observado · naranja: menor a 1 · verde petróleo: mayor a 1; intensidad |log₂(lift)|, saturada en ±3.</text>',
            '<text x="24" y="852">Fuente: FiveThirtyEight / Walt Hickey, CC BY 4.0; asociaciones O1. Etiquetas, no presencia visual verificada.</text>',
            '<text x="24" y="876">Sin control estacional general; no causalidad. Cabaña–invierno es un contraste separado.</text></g></svg>']
    return "\n".join(out)


def main():
    data=assemble()
    (HERE/"data").mkdir(exist_ok=True)
    (HERE/"charts").mkdir(exist_ok=True)
    payload=json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    (HERE/"data/associations.json").write_text(payload+"\n", encoding="utf8")
    (HERE/"charts/heatmap.svg").write_text(svg(data)+"\n", encoding="utf8")
    template=(HERE/"template.html").read_text(encoding="utf8")
    template=template.replace("/*__ADL_VISUAL__*/",(EPISODE.parents[1]/"shared/visualization/adl-visual.js").read_text())
    page=template.replace("__PAYLOAD__", payload.replace("<", "\\u003c")).replace("__STATIC_SVG__",svg(data))
    (HERE/"index.html").write_text(page, encoding="utf8")
    manifest=json.loads((HERE/"manifest.json").read_text())
    manifest["raw_dataset_sha256"]=data["raw_sha256"]
    digest=hashlib.sha256((HERE/"data/associations.json").read_bytes()).hexdigest()
    for chart in manifest["charts"]:
        chart["dataset_hash"]=digest
        chart["code_ref"]="build.py"
        evidence=("research/results/o1_results.json" if chart["chart_id"]=="BR07-V7-ROBUST"
                  else "research/evidence/episode_audit.csv" if chart["chart_id"]=="BR07-V7-EPISODES"
                  else "research/results/associations.csv")
        chart["evidence_ref"]="repo:discovery_labs/episodes/bob-ross/"+evidence
    (HERE/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    print(f"Rendered {len(data['pairs'])} frozen pairs and {data['n']} episode profiles; no inferential tests rerun.")

if __name__ == "__main__":
    main()
