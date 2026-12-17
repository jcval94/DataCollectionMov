"""Reproduce the editorial examples from the archived catalog. No model or writes."""
import csv
import json
from pathlib import Path
from itertools import combinations

episode = Path(__file__).resolve().parents[1]
data = episode / "research/experiments/br17/data"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check(condition, label):
    if not condition:
        raise ValueError(label)


rows = read(episode / "data/elements-by-episode.csv")
host = {r["EPISODE"]: r for r in rows if r["GUEST"] == "0"}
check((len(rows), len(host)) == (403, 381), "catalog")
mapping = {r["original"]: r["primary"] for r in read(data / "content_dictionary.csv")
           if r["primary"]}
raw = {k: {c for c in mapping if r[c] == "1"} for k, r in host.items()}
grouped = {k: {mapping[c] for c in tags} for k, tags in raw.items()}
check(not ({"LAKE", "LAKES"} & raw["S01E02"]), "Mt. McKinley")
quartet = {"S01E07": ("DECIDUOUS", 1), "S03E07": ("DECIDUOUS", 0),
           "S21E01": ("CONIFER", 1), "S31E01": ("CONIFER", 0)}
profile = {"ARBOLES", "MONTANAS", "LAGOS"}
check({k for k, tags in grouped.items() if tags == profile} == set(quartet), "quartet")
archived = json.loads((data / "identical_profiles.json").read_text(encoding="utf-8"))
check(any(set(x["ids"]) == set(quartet) and set(x["profile"]) == profile
          for x in archived), "archived profiles")
for k, (tree, snow) in quartet.items():
    base = {"TREE", "TREES", "MOUNTAIN", "MOUNTAINS", "LAKE", tree}
    check(raw[k] == (base | ({"SNOWY_MOUNTAIN"} if snow else set())), k)
    print(k, host[k]["TITLE"], tree, snow)
for profiles, expected in [(raw, 186), (grouped, 340)]:
    covered = set()
    for a, b in combinations(profiles, 2):
        if len(profiles[a] ^ profiles[b]) == 1:
            covered.update((a, b))
    check(len(covered) == expected, "one-tag neighbors")
    print("One-tag neighbors", len(covered), "/", len(host))
for omit, target in [(set(), 37.53), ({"S29E06"}, 36.91)]:
    ids = set(host) - omit
    matches = {k for k in ids if {"LAKE", "RIVER"} <= raw[k]}
    check(matches == {"S07E06", "S25E04", "S29E06"} - omit, "lake and river")
    check(all("WATERFALL" in raw[k] for k in matches), "waterfall")
    expected = 0
    for season in range(1, 32):
        group = [raw[k] for k in ids if k.startswith(f"S{season:02}E")]
        expected += (sum("LAKE" in t for t in group) *
                     sum("RIVER" in t for t in group) / len(group))
    check(round(expected, 2) == target, "seasonal expectation")
    print("Lake and river", len(ids), sorted(matches), round(expected, 2))

# Descriptive cross-tabulation only. No image classification.
for omit, counts in [(set(), (125, 0, 6, 3)), ({"S29E06"}, (125, 0, 5, 2))]:
    lakes = {k for k in set(host) - omit if host[k]["LAKE"] == "1"}
    observed = []
    for flag in ("0", "1"):
        subset = {k for k in lakes if host[k]["WATERFALL"] == flag}
        observed.extend([len(subset), sum(host[k]["RIVER"] == "1" for k in subset)])
    check(tuple(observed) == counts, "river among lake records by waterfall")
    print("Lake records (total, with river), without and with waterfall", observed)

controls = {"S02E11": ("BLACK WATERFALL", "0", "1"),
            "S02E12": ("MOUNTAIN WATERFALL", "1", "0")}
for k, (title, lake, river) in controls.items():
    row = host[k]
    check(row["TITLE"].strip('"') == title and row["WATERFALL"] == "1"
          and (row["LAKE"], row["RIVER"]) == (lake, river), k)
print("Single-label comparisons", sorted(controls))
