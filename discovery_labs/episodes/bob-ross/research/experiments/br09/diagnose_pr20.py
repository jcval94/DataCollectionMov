#!/usr/bin/env python3
"""Inspect archived, fixed PR20 assignments; no refit or hypothesis test.

This is private diagnostic audit of a draft, not O2 activation/publication.
Default stdout is inventory only. --private-review emits ephemeral summaries
and IDs for human review; do not redirect to a tracked file or reader.
All numerical inputs are pinned to the historical PR20 HTML and validated by
audit_pr20. Full posteriors, replicates and original derived CSV are NOT recovered.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import math
from statistics import median

from audit_pr20 import audit, parse_payload, FIXED, KEYS, require, PR20
from comparison_contract import compare

PRIMARY = ("medoids", "average", "bernoulli", "density")
SCENARIOS = ("familias_378", "etiquetas_378")
MIN_CANDIDATES = 20


def unpack(payload):
    require(tuple(payload["clustering"]) == KEYS, "unexpected assignment order")
    pca_keys = list(payload["pca"])
    rows = {r["id"]: r for r in payload["episodes"]}
    matrices = {}
    confidence = {}
    scores = {}
    for j, key in enumerate(KEYS):
        matrices[key] = {m: {} for m in FIXED}
        confidence[key] = {}
        for eid, row in rows.items():
            group = row["groups"][j]
            if group is None:
                continue
            for k, method in enumerate(FIXED):
                matrices[key][method][eid] = group[k]
            confidence[key][eid] = group[-1]
    for j, key in enumerate(pca_keys):
        scores[key] = {eid: row["pca"][j] for eid, row in rows.items() if row["pca"][j] is not None}
    return rows, matrices, confidence, scores


def inventory(payload):
    rows, matrices, conf, scores = unpack(payload)
    return {
        "source_commit": PR20,
        "status": "DRAFT_READ_ONLY_RECOVERY_NOT_SCIENTIFIC_APPROVAL",
        "n_catalogue": len(rows),
        "fixed_assignment_rows": {key: len(conf[key]) for key in KEYS},
        "archived_fixed_methods": list(FIXED),  # exactly five variants / four mechanisms
        "pca_score_rows": {key: len(scores[key]) for key in scores},
        "pca_components_per_row": sorted({len(v) for m in scores.values() for v in m.values()}),
        "full_grid_memberships_recovered": False,
        "full_bernoulli_posteriors_recovered": False,
        "original_derived_files_verified": False,
        "new_real_data_models": 0,
        "publication": "WITHHELD_PENDING_HF02",
    }


def agreement_subset(partitions):
    """Intersect explicitly assigned IDs. Noise is not a cluster."""
    require(len(partitions) >= 2, "need two or more partitions")
    universe = set.intersection(*(set(m) for m in partitions.values()))
    complete = sorted(e for e in universe if all(m[e] >= 0 for m in partitions.values()))
    return sorted(universe), complete


def pair_votes(partitions, ids):
    """For a supplied fully assigned universe, count equal-label votes per pair."""
    for eid in ids:
        require(all(eid in m and m[eid] >= 0 for m in partitions.values()), "not fully assigned")
    for i, j in combinations(ids, 2):
        yield i, j, sum(m[i] == m[j] for m in partitions.values())


def neighborhood(partitions, min_candidates=MIN_CANDIDATES):
    """Strict agreement over representations/methods, one vote per mechanism-cell.

    Per-episode ratio = unanimous same / at least one same. All-different pairs
    do not inflate agreement; complete-support selection explicitly reported.
    """
    universe, ids = agreement_subset(partitions)
    n_votes = len(partitions)
    counts = Counter()
    near = defaultdict(Counter)
    for i, j, v in pair_votes(partitions, ids):
        status = "all_same" if v == n_votes else "all_different" if v == 0 else "disputed"
        counts[status] += 1
        for eid in (i, j):
            near[eid][status] += 1
    records = []
    for eid in ids:
        c = near[eid]
        positive = c["all_same"] + c["disputed"]
        records.append({
            "id":eid,"unanimous_neighbors":c["all_same"],"disputed_neighbors":c["disputed"],
            "candidate_neighbors":positive,"all_different":c["all_different"],
            "strict_neighbor_fraction":c["all_same"]/positive if positive else None,
        })
    enough = [r for r in records if r["candidate_neighbors"] >= min_candidates]
    return {
        "universe_n":len(universe),"fully_assigned_n":len(ids),
        "excluded_by_noise":sorted(set(universe)-set(ids)),
        "vote_count":n_votes,"pairs":math.comb(len(ids),2),
        "categories":{k:counts[k] for k in ("all_same","all_different","disputed")},
        "eligible_examples":len(enough),
        "stable_examples": sorted(enough, key=lambda r:(-r["strict_neighbor_fraction"],-r["unanimous_neighbors"],r["id"]))[:5],
        "ambiguous_examples": sorted(enough,key=lambda r:(r["strict_neighbor_fraction"],-r["disputed_neighbors"],r["id"]))[:5],
        "by_episode":records,
    }


def unanimous_cores(partitions, rows, min_size=MIN_CANDIDATES):
    """Recover equivalence classes of joint cluster labels, not a fitted model.

    A core contains episodes assigned to the same group in every supplied
    partition. They are intersections, not independently discovered styles.
    """
    universe, ids = agreement_subset(partitions)
    grouped = defaultdict(list)
    for eid in ids:
        grouped[tuple(m[eid] for m in partitions.values())].append(eid)
    groups = sorted(grouped.values(), key=lambda group:(-len(group),group[0]))
    # Check the identity with exhaustive coassignments without materializing
    # a new affinity matrix. This protects against accidental label matching.
    pair_count = sum(math.comb(len(g),2) for g in groups)
    examples=[]
    for group in groups:
        if len(group) < min_size:
            continue
        prevalences = Counter(m for eid in group for m in rows[eid]["motifs"])
        examples.append({"size":len(group),
                         "unanimous_motifs":sorted(m for m,count in prevalences.items() if count==len(group)),
                         "motifs_at_least_80_percent":{m:round(count/len(group),4) for m,count in sorted(prevalences.items()) if count/len(group)>=.8},
                         "first_three_ids":group[:3]})
    return {"universe_n":len(universe),"fully_assigned_n":len(ids),
            "partitions":len(partitions),"core_sizes":[len(g) for g in groups],
            "cores":len(groups),"singletons":sum(len(g)==1 for g in groups),
            "min_core_size":min_size,"episodes_in_large_cores":sum(len(g) for g in groups if len(g)>=min_size),
            "unanimous_pairs":pair_count,"examples":examples}


def near_far_projection(partitions, scores, n_components=1):
    """Descriptive score-distance comparison, not independent validation.

    Euclidean distance on first k archived PC scores (no refit). Four-PC
    comparisons include axes that may fail stability and are only sensitivity.
    Split sorted distances into equal-count quartiles; report boundary ties
    (ordering ID deterministic), never treat dependent episode pairs as iid.
    """
    _, ids = agreement_subset(partitions)
    require(all(e in scores and len(scores[e]) >= n_components for e in ids), "missing score")
    pairs = []
    for i,j,v in pair_votes(partitions, ids):
        dist = math.sqrt(sum((a-b)**2 for a,b in zip(scores[i][:n_components],scores[j][:n_components])))
        pairs.append((dist, i,j,v))
    require(len(pairs) >= 4, "need at least four pairs")
    pairs.sort()
    out = []
    for q in range(4):
        low, high = q*len(pairs)//4, (q+1)*len(pairs)//4
        group = pairs[low:high]
        counts = Counter("all_same" if v==len(partitions) else "all_different" if v==0 else "disputed" for _,_,_,v in group)
        out.append({"quartile":q+1,"n_pairs":len(group),"min_distance":group[0][0],"max_distance":group[-1][0],
                    "strict_same_rate":counts["all_same"]/len(group),
                    "strict_diff_rate":counts["all_different"]/len(group),
                    "disputed_rate":counts["disputed"]/len(group),
                    "boundary_tied":low>0 and pairs[low-1][0]==group[0][0]})
    return out


def summarize(payload):
    rows, models, confidence, scores = unpack(payload)
    # Cross-perturbation sensitivity, matching episode IDs; no new fitting.
    sensitivity = {}
    for rep in ("familias","etiquetas"):
        sensitivity[rep+"_remove_zeros"] = {
            m:compare(models[rep+"_381"][m],models[rep+"_378"][m])
            for m in FIXED
        }
    for n in (381,378):
        sensitivity[f"representation_{n}"] = {
            m:compare(models[f"familias_{n}"][m],models[f"etiquetas_{n}"][m])
            for m in FIXED
        }
    # Do not give hierarchy double weight (average primary; complete sensitivity).
    cells = {f"{key}:{m}":models[key][m] for key in SCENARIOS for m in PRIMARY}
    alt_cells = {f"{key}:{m}":models[key]["complete" if m=="average" else m]
                 for key in SCENARIOS for m in PRIMARY}
    consensus = neighborhood(cells)
    sensitivity_linkage = neighborhood(alt_cells)
    # Add only sensitivity constraints; both linkage variants are deliberately
    # not counted as independent mechanisms in the eight-vote comparison.
    all_population_cells = {f"{key}:{m}":models[key][m] for key in KEYS for m in PRIMARY}
    both_linkages = {f"{key}:{m}":models[key][m] for key in KEYS for m in FIXED}
    cores = {"primary_378":unanimous_cores(cells,rows),
             "complete_378":unanimous_cores(alt_cells,rows),
             "both_populations":unanimous_cores(all_population_cells,rows),
             "both_populations_and_linkages":unanimous_cores(both_linkages,rows)}
    require(cores["primary_378"]["unanimous_pairs"] == consensus["categories"]["all_same"], "core pair identity")
    require(cores["complete_378"]["unanimous_pairs"] == sensitivity_linkage["categories"]["all_same"], "core pair identity")
    # Limit output to prespecified examples, not full recovered payload.
    for record in (consensus, sensitivity_linkage):
        record.pop("by_episode")
        for label in ("stable_examples","ambiguous_examples"):
            for item in record[label]:
                item["title"] = rows[item["id"]]["title"]
                item["motifs"] = rows[item["id"]]["motifs"]
    # Primary PC1 because it passes PR20's internal rule across all 4 settings
    # checked below. Rounded archived coordinates only. No inferential claims.
    projections={}
    for key in ("familias_centrado_378","familias_estandarizado_378",
                "etiquetas_centrado_378","etiquetas_estandarizado_378"):
        require(payload["pca"][key]["pca"][0]["passes_internal"], "PC1 archived internal check changed")
        projections[key]={"pc1":near_far_projection(cells,scores[key],1),
                          "pc1_to_4_sensitivity":near_far_projection(cells,scores[key],4)}
    posterior = {key:{"n":len(confidence[key]),
                      "under_0_70":sum(p<.7 for p in confidence[key].values()),
                      "median_pmax":median(confidence[key].values())}
                 for key in SCENARIOS}
    return {"inventory":inventory(payload),"sensitivity":sensitivity,
            "cross_cell_neighborhood":consensus,"complete_linkage_sensitivity":sensitivity_linkage,
            "unanimous_cores":cores,
            "projection_distance":projections,"bernoulli_rounded_pmax":posterior,
            "limits":["Read-only derived audit of old assignments; no refit, inferential test, O2 activation or promotion.",
                      "Strict complete support conditions on non-noise only; excluded IDs remain visible.",
                      "Cluster and PCA use same labels; pair distances dependent, not iid, no p-values.",
                      "Only fixed configurations, not all 92; 4 PCs rounded, pmax rounded; no posterior reconstruction."]}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory",type=Path)
    ap.add_argument("--private-review",action="store_true",
                    help="local human-review diagnostic stdout; do not publish or commit outputs")
    args=ap.parse_args()
    audit(args.directory)
    payload=parse_payload((args.directory/"pr20_guide.html").read_text(encoding="utf-8"))
    result=summarize(payload) if args.private_review else inventory(payload)
    print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))


if __name__=="__main__":
    main()
