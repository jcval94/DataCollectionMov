#!/usr/bin/env python3
"""Read-only integrity audit of the pinned PR #20 HTML (no model imports/fits).

Outputs only structural check counts and status, never the held-back values,
assignments, posterior scores, raw data or alternative scientific estimates.
Extract pinned files via git show following README. Do not run PR #20.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import itertools
import json
import math
from pathlib import Path
import re

MAIN = "77af440ab8efb83ef2e7fe7957412589c985b298"
PR20 = "5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb"
FILES = {
    "pr20_guide.html": "0a5f59babbded2065054f12497654b7baf73863f274df0a59dd84e646913aa61",
    "pr20_protocol.md": "e47417755cb2359fbb6d302f3b5772f9574e1e314901bed2601c3c72b7397904",
    "pr20_run.py": "654a770ec51df2f76dff70cce1b4ff1138d6c77b9e1c4955a8e2a9001a2b85df",
    "pr20_manifest.json": "03d62461a844f6c8654686f7e3a35224ac7d3c0e89370f935404f52c4cb937e7",
}
FIXED = {"medoids": 3, "average": 3, "complete": 3, "bernoulli": 3, "density": [.40, 5]}
KEYS = ("familias_381", "etiquetas_381", "familias_378", "etiquetas_378")
ZERO = {"S09E10", "S15E04", "S26E10"}
GRID = [(m, k) for m in ("medoids", "average", "complete", "bernoulli")
        for k in range(2, 6)] + [("bernoulli", 1)] + [
        ("density", [r, n]) for r in (.25, .40, .55) for n in (5, 10)]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ari(a, b):
    """Partition agreement independent of label names, using exact counts.

    For identical degenerate partitions the conventional ARI is 1.
    The PR20 wrapper deliberately returns None for <2 assigned clusters.
    """
    require(len(a) == len(b), "unequal partition length")
    require(len(a) >= 2, "ARI needs >=2 rows")
    pairs = lambda c: sum(math.comb(v, 2) for v in c.values())
    from fractions import Fraction
    total = math.comb(len(a), 2)
    joined = pairs(Counter(zip(a, b)))
    pa, pb = pairs(Counter(a)), pairs(Counter(b))
    expected = Fraction(pa * pb, total)
    maximum = Fraction(pa + pb, 2)
    return 1.0 if maximum == expected else float((joined - expected) / (maximum - expected))


def archived_pair(a, b):
    common = [(x, y) for x, y in zip(a, b) if x >= 0 and y >= 0]
    n = len(common)
    if n < 2:
        return None, n
    u, v = zip(*common)
    if min(len(set(u)), len(set(v))) < 2:
        return None, n
    return ari(u, v), n


def parse_payload(text):
    # HTML is data, not executable. No script execution or model fitting.
    matches = re.findall(r'<script type="application/json" id="results">(.*?)</script>', text, re.S)
    require(len(matches) == 1, "missing or duplicate PR20 payload")
    return json.loads(matches[0])


def audit(directory):
    d = Path(directory)
    for name, expected in FILES.items():
        require(sha(d / name) == expected, f"unexpected source hash: {name}")
    manifest = json.loads((d / "pr20_manifest.json").read_text(encoding="utf-8"))
    require(manifest["code_sha256"] == FILES["pr20_run.py"], "code manifest mismatch")
    require(manifest["protocol_sha256"] == FILES["pr20_protocol.md"], "protocol manifest mismatch")
    require(len(manifest["files"]) == 43, "manifest inventory changed")
    p = parse_payload((d / "pr20_guide.html").read_text(encoding="utf-8"))
    require(tuple(p["clustering"]) == KEYS, "scenario ordering changed")
    episodes = p["episodes"]
    require(len(episodes) == len({e["id"] for e in episodes}) == 403, "episode keys")
    hosts = {e["id"] for e in episodes if not e["guest"]}
    require(len(hosts) == 381 and ZERO <= hosts, "host population")
    require({e["id"] for e in episodes if not e["guest"] and not e["labels"]} == ZERO, "zero IDs")
    omitted = None
    columns_by_rep = {}
    config_count = pair_count = fixed_size_checks = references = 0
    for i, (key, item) in enumerate(p["clustering"].items()):
        representation, n_suffix = key.split("_")
        n = int(n_suffix)
        universe = hosts if n == 381 else hosts - ZERO
        view = {e["id"]: e["groups"][i] for e in episodes if e["groups"][i] is not None}
        require(set(view) == universe, "incorrect membership universe")
        require(all(len(v) == 6 and all(type(x) is int and x >= -1 for x in v[:5])
                    and 0 <= v[5] <= 1 for v in view.values()), "invalid membership encoding")
        model = p["pca"][f"{representation}_centrado_{n}"]
        require(model["n"] == n, "matrix population")
        require(len(model["variables"]) == (12 if representation == "familias" else 60), "matrix size")
        if representation in columns_by_rep:
            require(model["variables"] == columns_by_rep[representation], "same representation columns required")
        else:
            columns_by_rep[representation] = model["variables"]
        if representation == "etiquetas":
            if omitted is None:
                omitted = model["removed"]
            require(omitted == model["removed"], "same-column sensitivity not satisfied")
        models = item["grid"]
        require([(r["method"], r["params"]) for r in models] == GRID, "unexpected grid")
        for r in models:
            require(sum(r["sizes"]) + r["noise"] == n, "grid counts do not close")
            require(math.isclose(r["coverage"], 1-r["noise"]/n, abs_tol=1e-12), "coverage inconsistent")
            require(r["silhouette"] is None or -1 <= r["silhouette"] <= 1, "invalid silhouette")
            config_count += 1
        columns = {m: [v[j] for v in view.values()] for j, m in enumerate(FIXED)}
        for m, params in FIXED.items():
            r = next(r for r in models if r["method"] == m and r["params"] == params)
            labels = columns[m]
            require(sorted(Counter(x for x in labels if x >= 0).values(), reverse=True)
                    == r["sizes"], "fixed sizes disagree with IDs")
            require(labels.count(-1) == r["noise"], "fixed noise disagree with IDs")
            fixed_size_checks += 1
        require([(r["a"], r["b"]) for r in item["fixed_agreement"]]
                == list(itertools.combinations(FIXED, 2)), "pair grid incomplete")
        for r in item["fixed_agreement"]:
            value, common = archived_pair(columns[r["a"]], columns[r["b"]])
            require(common == r["n"], "archived common support mismatch")
            require((value is None and r["ari"] is None) or (value is not None and
                    r["ari"] is not None and math.isclose(value, r["ari"], abs_tol=1e-12)),
                    "archived ARI mismatch")
            pair_count += 1
        if n == 381:
            require(item["reference"] == {}, "unexpected references on 381")
        else:
            require(set(item["reference"]) == set(FIXED), "reference coverage")
            for row in item["reference"].values():
                require("null_silhouettes" not in row, "renderer changed")
                require(0 <= row["null_valid"] <= 19 and len(row["refit_ari"]) == 6, "reference budget")
                references += 1
    return {
        "status": "READ_ONLY_STRUCTURAL_AUDIT_NOT_SCIENTIFIC_APPROVAL",
        "main_base": MAIN, "draft_pr20_head": PR20,
        "source_hash_checks": len(FILES), "manifest_entries": len(manifest["files"]),
        "scenario_membership_checks": len(KEYS), "grid_count_checks": config_count,
        "fixed_size_checks": fixed_size_checks, "archived_ari_checks": pair_count,
        "reference_structure_checks": references,
        "raw_derived_files_verified": False, "new_real_data_models": 0,
        "publication": "WITHHELD_PENDING_HF02",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="immutable sources outside experiment folder")
    args = parser.parse_args()
    print(json.dumps(audit(args.directory), indent=2))
