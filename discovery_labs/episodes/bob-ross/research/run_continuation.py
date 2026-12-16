#!/usr/bin/env python3
"""Reproduce exploratory O1 under CONTINUATION_PROTOCOL.md."""
from __future__ import annotations

import csv
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np
import scipy
import sklearn
from scipy.cluster.hierarchy import cut_tree, linkage
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import pdist, squareform
from scipy.special import logsumexp
from scipy.stats import hypergeom
from sklearn.cluster import DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from run import FEATURES, load

SEED = 20261128
ZERO = {"S09E10", "S15E04", "S26E10"}
AUTHOR = {"GUEST", "STEVE_ROSS", "DIANE_ANDRE"}
BASE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "continuation_results"
FAMILIES = {**FEATURES, "cabana": ("CABIN",), "invierno": ("WINTER",)}
RULES = [
    ("TREES", "TREE"), ("MOUNTAINS", "MOUNTAIN"), ("SNOWY_MOUNTAIN", "MOUNTAIN"),
    ("SNOWY_MOUNTAIN", "SNOW"), ("WINTER", "SNOW"), ("CABIN", "STRUCTURE"),
    ("CIRRUS", "CLOUDS"), ("CUMULUS", "CLOUDS"), ("LAKES", "LAKE"),
]


def emit_json(name, data):
    (BASE / name).write_text(
        json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2) + "\n", encoding="utf-8"
    )


def emit_csv(name, header, rows):
    with (BASE / name).open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def binary(rows, definition):
    return np.array([[any(r["flags"][c] for c in cols) for cols in definition.values()]
                     for r in rows], dtype=np.int64)


def seasonal_blocks(season):
    return [np.flatnonzero(season == s) for s in np.unique(season)]


def dependencies(definition):
    """Connect shared raw flags and plausible codebook parent/subtype pairs."""
    sets = [set(v) for v in definition.values()]
    edges = RULES + [(c, "FRAMED") for cols in sets for c in cols
                     if c.endswith("_FRAME") or c == "WOOD_FRAMED"]
    return {(i, j) for i, j in itertools.combinations(range(len(sets)), 2)
            if sets[i] & sets[j] or any(
                (a in sets[i] and b in sets[j]) or (b in sets[i] and a in sets[j])
                for a, b in edges
            )}


def label_blocks(definition):
    groups = [{i} for i in range(len(definition))]
    for i, j in sorted(dependencies(definition)):
        left = next(g for g in groups if i in g)
        right = next(g for g in groups if j in g)
        if left is not right:
            left.update(right)
            groups.remove(right)
    return [sorted(g) for g in groups]


def shuffle(x, blocks, columns, rng):
    shuffled = x.copy()
    for idx in blocks:
        for col in columns:
            shuffled[np.ix_(idx, col)] = x[np.ix_(rng.permutation(idx), col)]
    return shuffled


def holm(raw):
    out = {}
    running = 0
    for rank, (key, p) in enumerate(sorted(raw.items(), key=lambda pair: pair[1])):
        running = max(running, min(1, p * (len(raw) - rank)))
        out[key] = running
    return out


def pairs(rows, season, rng):
    x = binary(rows, FAMILIES)
    names = list(FAMILIES)
    blocks = seasonal_blocks(season)
    excluded = dependencies(FAMILIES)
    boot = rng.integers(len(blocks), size=(399, len(blocks)))
    sizes = np.array([len(idx) for idx in blocks])
    output = []
    tests = {}
    for i, j in itertools.combinations(range(x.shape[1]), 2):
        a, b = x[:, i], x[:, j]
        n, na, nb = len(x), int(a.sum()), int(b.sum())
        obs_s = np.array([a[idx] @ b[idx] for idx in blocks])
        na_s = np.array([a[idx].sum() for idx in blocks])
        nb_s = np.array([b[idx].sum() for idx in blocks])
        exp_s = na_s * nb_s / sizes
        obs = int(obs_s.sum())
        expected = float(exp_s.sum())
        delta = obs_s - exp_s
        rate = float(delta.sum() * 100 / n)
        omitted = delta.sum() - delta
        overlap = (i, j) in excluded
        scarce = min(na, nb) < 12 or expected < 5
        informative = (na_s > 0) & (nb_s > 0) & (na_s < sizes) & (nb_s < sizes)
        sign_fraction = float(np.mean(np.sign(omitted[informative]) == np.sign(rate))) if informative.any() else 0
        certain = np.ones(1)
        if not overlap:
            for k, m, l in zip(sizes, na_s, nb_s):
                certain = np.convolve(certain, hypergeom.pmf(np.arange(min(m, l) + 1), k, m, l))
            tail = np.abs(np.arange(len(certain)) - expected) >= abs(obs - expected) - 1e-10
            tests[i, j] = float(min(1, certain[tail].sum()))
        output.append({
            "a": names[i], "b": names[j], "n": n, "a_count": na, "b_count": nb,
            "both": obs, "only_a": na-obs, "only_b": nb-obs, "neither": n-na-nb+obs,
            "global_expected": na*nb/n, "season_expected": expected,
            "lift": obs/expected if expected else None, "delta_per_100": rate,
            "interval": np.quantile(delta[boot].sum(axis=1)*100/sizes[boot].sum(axis=1), [.025, .975]).tolist(),
            "codebook_overlap": overlap, "scarce": scarce,
            "informative_seasons": int(informative.sum()), "leave_one_sign": sign_fraction,
            "p": tests.get((i, j)), "holm": None,
        })
    corrected = holm(tests)
    for ij, record in zip(itertools.combinations(range(x.shape[1]), 2), output):
        record["holm"] = corrected.get(ij)
    return output


def fit_pca(x, standardized):
    avg = x.mean(axis=0)
    sd = x.std(axis=0)
    scale = np.where(sd > 0, sd, 1) if standardized else np.ones_like(avg)
    z = (x - avg) / scale
    eigenvalues, vectors = np.linalg.eigh(z.T @ z / (len(x)-1))
    values = np.maximum(eigenvalues[::-1], 0)
    vec = vectors[:, ::-1].T.copy()
    sign = np.sign(vec[np.arange(len(vec)), np.argmax(abs(vec), axis=1)])
    vec *= sign[:, None]
    return values, vec, z @ vec.T, avg, scale


def finite_correlation(a, b):
    a = a - a.mean()
    b = b - b.mean()
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a @ b / denom) if denom > 1e-12 else None


def names_weights(names, weights, prevalence):
    order = np.argsort(weights)
    return {
        "negative": [[names[i], float(weights[i]), float(prevalence[i])] for i in order[:4] if weights[i] < 0],
        "positive": [[names[i], float(weights[i]), float(prevalence[i])] for i in order[::-1][:4] if weights[i] > 0],
    }


def pca(rows, x, season, definition, standardized, name, rng, independent_snow=None):
    names = list(definition)
    blocks = seasonal_blocks(season)
    columns = label_blocks(definition)
    eig, vec, scores, avg, scale = fit_pca(x, standardized)
    fraction = eig / eig.sum()
    n_axes = min(4, len(names))
    null = []
    for _ in range(99):
        eig_null, *_ = fit_pca(shuffle(x, blocks, columns, rng), standardized)
        null.append(eig_null[:n_axes] / eig_null.sum())
    null95 = np.quantile(null, .95, axis=0)
    cosines, subspaces, matches, overlap = [], [], [], []
    for _ in range(199):
        idx = np.concatenate([blocks[i] for i in rng.integers(len(blocks), size=len(blocks))])
        _, vboot, *_ = fit_pca(x[idx], standardized)
        similarities = vec[:n_axes] @ vboot[:min(len(names), n_axes+2)].T
        ii, jj = linear_sum_assignment(-abs(similarities))
        cosines.append(abs(similarities[ii, jj]))
        matches.append(ii == jj)
        overlap.append([len(set(np.argsort(abs(vec[i]))[-3:]) &
                            set(np.argsort(abs(vboot[j]))[-3:])) for i, j in zip(ii, jj)])
        subspaces.append(np.linalg.svd(vec[:2] @ vboot[:2].T, compute_uv=False)[-1])
    ratings = []
    sensitivity = None
    if independent_snow is not None:
        _, alternate, *_ = fit_pca(independent_snow, standardized)
        sensitivity = abs(np.sum(vec * alternate, axis=1))
    for j in range(n_axes):
        neighbors = eig[max(0, j-1):j+2]
        gap = float(min(abs(neighbors[np.arange(len(neighbors)) != min(j, 1)] - eig[j])) / eig[j])
        q10 = float(np.quantile(np.asarray(cosines)[:, j], .10))
        ordered = np.argsort(scores[:, j], kind="stable")
        ratings.append({
            "pc": j+1, "variance": float(fraction[j]), "null_p95": float(null95[j]),
            "gap": gap, "bootstrap_cosine_p10": q10,
            "bootstrap_same_rank": float(np.mean(np.asarray(matches)[:, j])),
            "bootstrap_top3_overlap_mean": float(np.mean(np.asarray(overlap)[:, j])),
            "count_corr": finite_correlation(scores[:, j], x.sum(axis=1)),
            "snow_variant_same_rank_cosine": float(sensitivity[j]) if sensitivity is not None else None,
            "loadings": names_weights(names, vec[j], avg),
            "low": [rows[i]["id"] for i in ordered[:3]],
            "high": [rows[i]["id"] for i in ordered[-3:][::-1]],
            "middle": [rows[i]["id"] for i in np.argsort(abs(scores[:, j]), kind="stable")[:2]],
            "passes_internal": bool(fraction[j] > null95[j] and q10 >= .80 and gap >= .10),
        })
    correlations = [[finite_correlation(x[:, i], scores[:, k]) for i in range(len(names))]
                    for k in range(len(names))]
    emit_csv(name + "_directions.csv", ["pc", *names], ([k+1, *v] for k, v in enumerate(vec)))
    emit_csv(name + "_scores.csv", ["episode", *[f"PC{i+1}" for i in range(len(names))]],
             ([r["id"], *v] for r, v in zip(rows, scores)))
    emit_csv(name + "_eigenvalues.csv", ["pc", "eigenvalue", "variance_ratio", "cumulative_ratio"],
             ([i+1, val, ratio, cum] for i, (val, ratio, cum) in
              enumerate(zip(eig, fraction, fraction.cumsum()))))
    emit_csv(name + "_correlations.csv", ["pc", *names],
             ([k+1, *v] for k, v in enumerate(correlations)))
    emit_csv(name + "_transform.csv", ["variable", "mean", "divisor"],
             ([key, a, s] for key, a, s in zip(names, avg, scale)))
    return {
        "name": name, "n": len(x), "variables": names, "null_blocks": [[names[i] for i in g] for g in columns],
        "pca": ratings, "top2_subspace_cosine_p10": float(np.quantile(subspaces, .10)),
        "total_variance": float(eig.sum()), "variance_ratios": fraction.tolist(),
    }, scores, vec


def jaccard(x):
    return squareform(pdist(x.astype(bool), metric="jaccard"))


def compare_restarts(labels):
    if len(labels) < 2:
        return None
    return float(np.median([adjusted_rand_score(a, b) for a, b in itertools.combinations(labels, 2)]))


def medoids(d, k, starts, rng):
    starts_labels, objectives = [], []
    distinct = np.unique(d, axis=0, return_index=True)[1]
    for _ in range(starts):
        centers = np.sort(rng.choice(distinct, size=k, replace=False))
        for _ in range(40):
            labels = np.argmin(d[:, centers], axis=1)
            next_centers = []
            for g in range(k):
                members = np.flatnonzero(labels == g)
                next_centers.append(members[np.argmin(d[np.ix_(members, members)].sum(axis=1))])
            if np.array_equal(centers, next_centers):
                break
            centers = np.asarray(next_centers)
        labels = np.argmin(d[:, centers], axis=1)
        starts_labels.append(labels)
        objectives.append(float(np.min(d[:, centers], axis=1).sum()))
    best = int(np.argmin(objectives))
    return starts_labels[best], {"objective": objectives[best], "initialization_ari": compare_restarts(starts_labels)}


def bernoulli(x, k, starts, rng):
    best = None
    orders = []
    for _ in range(starts):
        parameters = np.clip(.25 * x.mean(axis=0) + .65 * x[rng.choice(len(x), k, replace=False)] + .05, .001, .999)
        weights = np.full(k, 1/k)
        previous = -np.inf
        for iteration in range(160):
            log_zero = np.log1p(-parameters)
            logp = x @ (np.log(parameters) - log_zero).T + log_zero.sum(axis=1) + np.log(weights)
            denominator = logsumexp(logp, axis=1)
            responsibility = np.exp(logp - denominator[:, None])
            ll = float(denominator.sum())
            converged = abs(ll - previous) < 1e-5
            if converged:
                break
            previous = ll
            counts = responsibility.sum(axis=0)
            weights = np.maximum(counts, 1e-10)
            weights /= weights.sum()
            parameters = np.clip((responsibility.T @ x) / np.maximum(counts[:, None], 1e-10), .001, .999)
        labels = responsibility.argmax(axis=1)
        orders.append(labels)
        if best is None or ll > best[0]:
            best = ll, labels, responsibility.max(axis=1), converged, iteration+1
    ll, labels, confidence, converged, iterations = best
    return labels, {
        "bic": float(-2*ll+(k*x.shape[1]+k-1)*np.log(len(x))),
        "log_likelihood": ll, "initialization_ari": compare_restarts(orders),
        "confidence": confidence, "converged": bool(converged), "iterations": iterations,
    }


def clustering_score(d, labels):
    included = labels >= 0
    _, counts = np.unique(labels[included], return_counts=True)
    sub = d[np.ix_(included, included)]
    silhouette = float(silhouette_score(sub, labels[included], metric="precomputed")) if 1 < len(counts) < len(sub) else None
    return {
        "sizes": sorted(counts.tolist(), reverse=True), "coverage": float(included.mean()),
        "noise": int((~included).sum()), "silhouette": silhouette,
    }


FIXED = (("medoids", 3), ("average", 3), ("complete", 3), ("bernoulli", 3), ("density", (.40, 5)))


def fit_group(x, d, method, params, rng, starts):
    if method == "medoids":
        return medoids(d, params, starts, rng)
    if method == "bernoulli":
        return bernoulli(x, params, starts, rng)
    if method == "density":
        eps, minimum = params
        return DBSCAN(eps=eps, min_samples=minimum, metric="precomputed").fit_predict(d), {}
    tree = linkage(squareform(d, checks=False), method=method)
    return cut_tree(tree, n_clusters=params).ravel(), {}


def adjusted(a, b):
    common = (a >= 0) & (b >= 0)
    if common.sum() < 2 or min(len(np.unique(a[common])), len(np.unique(b[common]))) < 2:
        return None, int(common.sum())
    return float(adjusted_rand_score(a[common], b[common])), int(common.sum())


def groups(x, season, definition, rng, include_reference):
    d = jaccard(x)
    grid = [(m, k) for m in ("medoids", "average", "complete", "bernoulli") for k in range(2, 6)]
    grid += [("bernoulli", 1)] + [("density", (r, n)) for r in (.25, .40, .55) for n in (5, 10)]
    fits, labels_by_method, posteriors = {}, {}, {}
    for method, params in grid:
        labels, extras = fit_group(x, d, method, params, rng, 8 if params != 1 else 1)
        confidence = extras.pop("confidence", None)
        key = (method, params)
        fits[key] = {"method": method, "params": params, **clustering_score(d, labels), **extras}
        if confidence is not None:
            fits[key]["confidence_median"] = float(np.median(confidence))
        if key in FIXED:
            labels_by_method[method] = labels
            if confidence is not None:
                posteriors[method] = confidence
    agreements = []
    for a, b in itertools.combinations(labels_by_method, 2):
        ari, n = adjusted(labels_by_method[a], labels_by_method[b])
        agreements.append({"a": a, "b": b, "ari": ari, "n": n})
    reference = {}
    if include_reference:
        seq = seasonal_blocks(season)
        cols = label_blocks(definition)
        trial_scores = {method: [] for method, _ in FIXED}
        for _ in range(19):
            simulated = shuffle(x, seq, cols, rng)
            dd = jaccard(simulated)
            for method, params in FIXED:
                null_labels, _ = fit_group(simulated, dd, method, params, rng, 8)
                trial_scores[method].append(clustering_score(dd, null_labels)["silhouette"])
        for method, params in FIXED:
            observed = fits[method, params]
            values = [v for v in trial_scores[method] if v is not None]
            holdout = []
            for block in np.array_split(np.unique(season), 6):
                keep = ~np.isin(season, block)
                refit, _ = fit_group(x[keep], d[np.ix_(keep, keep)], method, params, rng, 8)
                holdout.append(adjusted(labels_by_method[method][keep], refit)[0])
            visible = [v for v in holdout if v is not None]
            reference[method] = {
                **observed, "null_p95": float(np.quantile(values, .95)) if values else None,
                "null_valid": len(values), "null_silhouettes": trial_scores[method],
                "refit_median_ari": float(np.median(visible)) if visible else None, "refit_ari": holdout,
            }
    return {"grid": list(fits.values()), "fixed_agreement": agreements, "reference": reference}, labels_by_method, posteriors


def main():
    BASE.mkdir(parents=True, exist_ok=True)
    all_rows, digest = load()
    hosts = [r for r in all_rows if not r["flags"]["GUEST"]]
    clean = [r for r in hosts if r["id"] not in ZERO]
    zero_flags = {r["id"] for r in hosts if not any(r["flags"].values())}
    assert len(hosts) == 381 and len(clean) == 378 and zero_flags == ZERO
    seeds = iter(np.random.SeedSequence(SEED).spawn(30))

    def rng():
        return np.random.default_rng(next(seeds))

    association = {}
    for rows in (hosts, clean):
        season = np.array([int(r["id"][1:3]) for r in rows])
        association[str(len(rows))] = pairs(rows, season, rng())
    for first, second in zip(association["381"], association["378"]):
        decisive = (first["holm"] is not None and first["holm"] <= .05 and not first["scarce"]
                    and abs(first["delta_per_100"]) >= 2 and first["leave_one_sign"] >= .75
                    and first["delta_per_100"] * second["delta_per_100"] > 0)
        first["candidate"] = bool(decisive)
    assert len(association["381"]) == 91
    emit_json("association.json", association)

    families = dict(FEATURES)
    tags = {k: (k,) for k in hosts[0]["flags"] if k not in AUTHOR}
    pca_summary, cluster_summary, vectors = {}, {}, {}
    episode_fields = {r["id"]: {"pca": {}, "groups": {}} for r in all_rows}
    for rows in (hosts, clean):
        season = np.array([int(r["id"][1:3]) for r in rows])
        for label, features in (("familias", families), ("etiquetas", tags)):
            matrix = binary(rows, features)
            definition, offsets, omitted = {}, [], {}
            for i, (key, flags) in enumerate(features.items()):
                col = matrix[:, i]
                duplicate = next((list(definition)[j] for j, off in enumerate(offsets)
                                  if np.array_equal(col, matrix[:, off])), None)
                if col.min() == col.max():
                    omitted[key] = f"constant:{col[0]}"
                elif duplicate is not None:
                    omitted[key] = f"duplicate:{duplicate}"
                else:
                    definition[key] = flags
                    offsets.append(i)
            x = matrix[:, offsets]
            snowy = binary(rows, {**definition, "nieve": ("SNOW",)}) if label == "familias" else None
            for scaling, standardized in (("centrado", False), ("estandarizado", True)):
                key = f"{label}_{scaling}_{len(rows)}"
                result, scores, vec = pca(rows, x, season, definition, standardized, key, rng(), snowy)
                pca_summary[key] = {**result, "removed": omitted}
                vectors[key] = vec
                for row, values in zip(rows, scores):
                    episode_fields[row["id"]]["pca"][key] = values[:4].round(6).tolist()
            key = f"{label}_{len(rows)}"
            cluster_summary[key], groups_by_method, confidence = groups(x, season, definition, rng(), len(rows) == 378)
            for i, row in enumerate(rows):
                target = episode_fields[row["id"]]["groups"][key] = {k: int(v[i]) for k, v in groups_by_method.items()}
                target["bernoulli_probability"] = round(float(confidence["bernoulli"][i]), 6)
    for key, report in pca_summary.items():
        prefix, n = key.rsplit("_", 1)
        if n == "381":
            other = prefix + "_378"
            common = [v for v in report["variables"] if v in pca_summary[other]["variables"]]
            index = [report["variables"].index(v) for v in common]
            alt_index = [pca_summary[other]["variables"].index(v) for v in common]
            for pc in report["pca"]:
                j = pc["pc"] - 1
                pc["zero_sensitivity_same_rank_cosine"] = float(abs(vectors[key][j, index] @ vectors[other][j, alt_index]))
    alaska = {}
    for rows in (hosts, clean, [r for r in all_rows if r["flags"]["GUEST"]]):
        x = binary(rows, families)
        trees, mountain, snow = (list(families).index(k) for k in ("arboles", "montanas", "nieve"))
        common = (x[:, trees] == 1) & (x[:, mountain] == 1)
        plain_snow = np.array([r["flags"]["SNOW"] for r in rows])
        alaska[str(len(rows))] = {
            "trees_mountain": int(common.sum()), "trees_mountain_snow": int((common & (x[:, snow] == 1)).sum()),
            "trees_mountain_snow_raw": int((common & (plain_snow == 1)).sum()),
        }
    episodes = [{"id": r["id"], "title": r["title"], "guest": bool(r["flags"]["GUEST"]),
                 "labels": [k for k, val in r["flags"].items() if val and k not in AUTHOR],
                 "motifs": [k for k, flags in FAMILIES.items() if any(r["flags"][c] for c in flags)],
                 **episode_fields[r["id"]]} for r in all_rows]
    emit_json("summary.json", {"alaska": alaska, "pca": pca_summary, "clustering": cluster_summary})
    emit_json("episodes.json", episodes)
    files = sorted(p for p in BASE.iterdir() if p.name != "manifest.json" and p.suffix in {".json", ".csv"})
    emit_json("manifest.json", {
        "input_sha256": digest, "seed": SEED, "python": sys.version.split()[0], "numpy": np.__version__,
        "scipy": scipy.__version__, "scikit_learn": sklearn.__version__,
        "protocol_sha256": hashlib.sha256((HERE / "CONTINUATION_PROTOCOL.md").read_bytes()).hexdigest(),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "files": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
    })


if __name__ == "__main__":
    with threadpool_limits(1):
        main()
