#!/usr/bin/env python3
"""Render the continuation report from calculated evidence and the historical introduction."""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REFERENCE = "https://github.com/jcval94/DataCollectionMov/blob/main/discovery_labs/episodes/bob-ross/"


def render(results, output):
    summary = json.loads((results / "summary.json").read_text(encoding="utf-8"))
    pair_sets = json.loads((results / "association.json").read_text(encoding="utf-8"))
    episodes = json.loads((results / "episodes.json").read_text(encoding="utf-8"))
    pca_keys = list(summary["pca"])
    cluster_keys = list(summary["clustering"])
    labels = sorted({label for episode in episodes for label in episode["labels"]})
    label_ids = {value: i for i, value in enumerate(labels)}
    for episode in episodes:
        episode["labels"] = [label_ids[value] for value in episode["labels"]]
        episode["pca"] = [[round(v, 4) for v in episode["pca"][key]] if key in episode["pca"] else None
                          for key in pca_keys]
        episode["groups"] = [list(episode["groups"][key].values()) if key in episode["groups"] else None
                             for key in cluster_keys]
    for item in summary["clustering"].values():
        for row in item["reference"].values():
            row.pop("null_silhouettes")
    payload = json.dumps(
        {**summary, "labels": labels, "pairs": pair_sets["381"], "episodes": episodes},
        ensure_ascii=False, allow_nan=False, separators=(",", ":"),
    ).replace("<", "\\u003c")
    template = (HERE / "continuation_template.html").read_text(encoding="utf-8")
    intro = (HERE / "context_intro.html").read_text(encoding="utf-8")
    for folder in ("research/", "entry_pack/"):
        intro = intro.replace(f'href="{folder}', f'href="{REFERENCE}{folder}')
    intro = intro.replace(
        " Los resultados siguientes corresponden a la ejecución anterior; el reenfoque no añade experimentos nuevos.",
        " La continuación que sigue agrega resultados exploratorios del 28 de noviembre.",
    )
    output.write_text(template.replace("<!-- HISTORICAL_CONTEXT -->", intro)
                      .replace("<!-- CALCULATED_DATA -->", payload), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=HERE / "continuation_results")
    parser.add_argument("--output", type=Path, default=HERE / "continuation_guide.html")
    args = parser.parse_args()
    render(args.results, args.output)
