"""BR-15: functions only; execution is gated by runner.py. No network or writes."""
from __future__ import annotations
from itertools import product

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import ElasticNet, Ridge
from sklearn.model_selection import GridSearchCV, GroupKFold, LeaveOneGroupOut
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from audit import FEATURES, PLAN

FAMILIES = list(FEATURES)
# Explicit tags of painting content; no metadata, author or frame flags.
# Retain general tags when subtype does not exhaust the parent; plural
# flags TREES/MOUNTAINS/LAKES are excluded as refinements.
CONTENT_TAGS = [
    "AURORA_BOREALIS", "BARN", "BEACH", "BOAT", "BRIDGE", "BUILDING", "BUSHES",
    "CABIN", "CACTUS", "CIRRUS", "CLIFF", "CLOUDS", "CONIFER", "CUMULUS",
    "DECIDUOUS", "DOCK", "FARM", "FENCE", "FIRE", "FLOWERS", "FOG", "GRASS",
    "HILLS", "LAKE", "LIGHTHOUSE", "MILL", "MOON", "MOUNTAIN", "NIGHT", "OCEAN",
    "PALM_TREES", "PATH", "PERSON", "PORTRAIT", "RIVER", "ROCKS", "SNOW",
    "SNOWY_MOUNTAIN", "STRUCTURE", "SUN", "TREE", "WATERFALL", "WAVES",
    "WINDMILL", "WINTER",
]
# General labels retained when subtype does not exhaust parent. This is a
# hierarchy-aware sensitivity, not a claim of independence.
SEED = PLAN["seed"]


def matrix(df, representation="families"):
    if representation == "families":
        x = df[FAMILIES].copy()
    elif representation == "expanded":
        x = df[FAMILIES].copy()
        x["cardinality"] = x.sum(axis=1)
        x["cabin_winter"] = df.CABIN * df.WINTER
        x["lake_river"] = x.lagos * x.rios
    elif representation == "tags":
        x = df[CONTENT_TAGS].copy()
        # Consolidate singular/plural without losing discordant positive marks.
        for generic, plural in (("TREE","TREES"),("MOUNTAIN","MOUNTAINS"),("LAKE","LAKES")):
            x[generic] = df[[generic,plural]].max(axis=1)
    else:
        raise ValueError(representation)
    if not np.isfinite(x.to_numpy(dtype=float)).all():
        raise ValueError("Missing content")
    return x.astype(float)


def eligible(df, min_host=PLAN["minimum_host"], min_seasons=PLAN["minimum_seasons"]):
    return len(df) >= min_host and df.season.nunique() >= min_seasons


def season_blocks(groups):
    return [np.flatnonzero(groups == g) for g in np.unique(groups)]


def stratified_diff(y, x, blocks):
    terms = []
    for idx in blocks:
        z = x[idx].astype(bool)
        if z.any() and (~z).any():
            terms.append((len(idx), y[idx][z].mean() - y[idx][~z].mean()))
    return (sum(n * d for n, d in terms) / sum(n for n, d in terms), len(terms)) if terms else (None, 0)


def bh(p_values):
    # Include all predeclared comparisons; untestable hypotheses contribute p=1.
    p = np.asarray([1 if p is None else p for p in p_values])
    order = np.argsort(p)
    q = np.empty_like(p, dtype=float)
    q[order] = np.minimum(1, np.minimum.accumulate((p[order] * len(p) / np.arange(1, len(p)+1))[::-1])[::-1])
    return [None if raw is None else float(adj) for raw, adj in zip(p_values, q)]


def contrast(df, x, *, permutations=PLAN["permutations"], bootstrap=PLAN["bootstrap"], seed=SEED, min_side=PLAN["minimum_per_side"]):
    y = df.rating.to_numpy(float)
    x = np.asarray(x, dtype=bool)
    blocks = season_blocks(df.season.to_numpy())
    a, b = int(x.sum()), int((~x).sum())
    out = {"n": len(y), "present_n": a, "absent_n": b, "unadjusted": None,
           "adjusted": None, "informative_seasons": 0, "excluded_seasons": len(blocks),
           "p": None, "interval_95": None, "bootstrap_valid": 0, "bootstrap_failed": 0}
    if min(a, b) < min_side:
        out["status"] = "LOW_SUPPORT"
        return out
    out["unadjusted"] = float(y[x].mean() - y[~x].mean())
    obs, k = stratified_diff(y, x, blocks)
    out.update(adjusted=obs, informative_seasons=k, excluded_seasons=len(blocks)-k)
    if obs is None:
        out["status"] = "NO_WITHIN_SEASON_OVERLAP"
        return out
    # Linear contrast weights fixed by the within-season support.
    weights = np.zeros(len(y))
    total = sum(len(idx) for idx in blocks if x[idx].any() and (~x[idx]).any())
    for idx in blocks:
        z = x[idx]
        if z.any() and (~z).any():
            weights[idx[z]] = len(idx) / total / z.sum()
            weights[idx[~z]] = -len(idx) / total / (~z).sum()
    rng = np.random.default_rng(seed)
    exceed = 0
    for _ in range(permutations):
        shuffled = y.copy()
        for idx in blocks:
            shuffled[idx] = rng.permutation(y[idx])
        exceed += abs(weights @ shuffled) >= abs(obs) - 1e-12
    p = (1 + exceed) / (permutations + 1)
    boot = []
    for _ in range(bootstrap):
        selected = [blocks[j] for j in rng.integers(0, len(blocks), len(blocks))]
        value, _ = stratified_diff(y, x, selected)
        if value is not None:
            boot.append(value)
    out.update(status="MEASURED", p=p, mc_se=float(np.sqrt(p*(1-p)/(permutations+1))),
               interval_95=np.quantile(boot, [.025,.975]).tolist() if boot else None,
               bootstrap_valid=len(boot), bootstrap_failed=bootstrap-len(boot))
    return out


def describe(df, representation="families", **kwargs):
    x = matrix(df, representation)
    tests = {f: x[f] for f in FAMILIES} if representation != "tags" else {f: x[f] for f in CONTENT_TAGS}
    pairs = {"cabin_winter": df.CABIN * df.WINTER,
             "lake_river": df.lagos * df.rios}
    results = {}
    for family, vals in [("motifs", tests), ("pairs", pairs)]:
        rr = [{"feature": name, **contrast(df, vec, **kwargs)} for name, vec in vals.items()]
        for item, q in zip(rr, bh([v["p"] for v in rr])):
            item["q_bh"] = q
        results[family] = rr
    def summary(g):
        return {"n": len(g), "mean": float(g.rating.mean()) if len(g) else None,
                "median": float(g.rating.median()) if len(g) else None}
    results["lake_river_classes"] = [
        {"lake": a, "river": b, **summary(df.loc[df.lagos.eq(a) & df.rios.eq(b)])}
        for a, b in product([0,1], repeat=2)]
    fam = matrix(df)
    prob = (fam.sum()+.5)/(len(fam)+1)
    # Descriptive catalogue rarity only; not a model feature.
    rarity = -(fam*np.log(prob)+(1-fam)*np.log1p(-prob)).mean(axis=1)
    results["cardinality"] = [{"families": int(k), **summary(df.loc[g.index])}
                              for k,g in fam.groupby(fam.sum(axis=1))]
    results["rarity_description"] = [{"episode": e, "surprisal": float(v)} for e,v in zip(df.episode,rarity)]
    results["rarity_rating_spearman"] = (float(rarity.corr(df.rating,method="spearman"))
                                          if rarity.nunique()>1 and df.rating.nunique()>1 else None)
    results["cabin_winter_classes"] = [
        {"cabin": a, "winter": b, **summary(df.loc[df.CABIN.eq(a) & df.WINTER.eq(b)])}
        for a,b in product([0,1], repeat=2)]
    return results


def pipeline(name, cfg):
    if name in {"M12", "M12_CTX"}:
        return (Pipeline([("scale", StandardScaler()), ("model", ElasticNet(max_iter=20000,
                         random_state=SEED))]),
                {"model__alpha": cfg["elastic_alpha"], "model__l1_ratio": cfg["elastic_l1_ratio"]})
    if name == "M11":
        return (Pipeline([("model", RandomForestRegressor(n_estimators=cfg["rf_trees"],
                         random_state=SEED, n_jobs=1))]),
                {"model__max_depth": cfg["rf_depth"], "model__min_samples_leaf": cfg["rf_leaf"],
                 "model__max_features": cfg["rf_max_features"]})
    if name == "B1":
        return (Pipeline([("scale", StandardScaler()), ("model", Ridge())]),
                {"model__alpha": cfg["ridge_alpha"]})
    raise ValueError(name)


def clipped_mae(estimator, x, y):
    return -float(np.abs(y - np.clip(estimator.predict(x), 1, 10)).mean())


def select_model(name, x, y, groups, cfg):
    est, grid = pipeline(name, cfg)
    n_splits = min(cfg["inner_folds"], len(np.unique(groups)))
    if n_splits < 3:
        raise ValueError("At least 3 inner season groups required")
    # Explicit tie-break, not selection by arbitrary hyperparameter order.
    def refit(cv):
        scores = cv["mean_test_score"]
        candidates = np.flatnonzero(np.isclose(scores, np.max(scores), atol=1e-12, rtol=0))
        def simplicity(i):
            p = cv["params"][i]
            if name == "M11":
                return (p["model__max_depth"], -p["model__min_samples_leaf"], p["model__max_features"])
            return (-p["model__alpha"], -p.get("model__l1_ratio", 0))
        return int(min(candidates, key=simplicity))
    search = GridSearchCV(est, grid, scoring=clipped_mae, refit=refit,
                          cv=GroupKFold(n_splits=n_splits), error_score="raise", n_jobs=1)
    search.fit(x, y, groups=groups)
    return search.best_estimator_, search.best_params_, float(search.cv_results_["mean_test_score"][search.best_index_])


def oof(df, representation="families", cfg=PLAN):
    df = df.sort_values("episode").reset_index(drop=True)
    if df.guest.ne(0).any() or df.status.ne("VALID").any():
        raise ValueError("Only valid host episodes eligible")
    content = matrix(df, representation)
    ctx = df[["season"]].astype(float)
    matrices = {"B1": ctx, "M12": content, "M11": content,
                "M12_CTX": pd.concat([content, ctx], axis=1)}
    y = df.rating.to_numpy(float)
    groups = df.season.to_numpy()
    if len(np.unique(groups)) < 4 or df.episode.duplicated().any():
        raise ValueError("Insufficient independent groups or duplicate episodes")
    pred = pd.DataFrame({"episode": df.episode, "season": groups, "rating": y, "votes": df.votes})
    names = ["B0", *matrices]
    for name in names:
        pred[name] = np.nan
    folds, coefficients, importance = [], [], []
    rng = np.random.default_rng(cfg["seed"] + 41)
    for train, test in LeaveOneGroupOut().split(content, y, groups):
        held = int(groups[test[0]])
        assert not set(groups[train]) & set(groups[test])
        pred.loc[test, "B0"] = np.clip(y[train].mean(), 1, 10)
        for name, x in matrices.items():
            model, params, score = select_model(name, x.iloc[train], y[train], groups[train], cfg)
            held_x = x.iloc[test]
            p = np.clip(model.predict(held_x), 1, 10)
            pred.loc[test, name] = p
            folds.append({"model": name, "held_season": held, "n_train": len(train), "n_test": len(test),
                          "train_seasons": sorted(set(map(int, groups[train]))),
                          "test_episodes": df.episode.iloc[test].tolist(), "params": params,
                          "inner_cv_mae": -score, "test_mae": float(np.abs(y[test]-p).mean())})
            if name == "M12":
                coefficients.extend({"season": held, "feature": f, "standardized_coef": float(c),
                                     "train_sd": float(s)}
                                    for f,c,s in zip(x.columns,model.named_steps["model"].coef_,
                                                     model.named_steps["scale"].scale_))
            if name == "M11":
                baseline = float(np.abs(y[test]-p).mean())
                # Single-column and prespecified correlated-family groups, all on held-out data.
                sets = [(f,[f]) for f in x.columns]
                if "montanas" in x and "nieve" in x:
                    sets.append(("montanas+nieve", ["montanas","nieve"]))
                if "MOUNTAIN" in x and "SNOWY_MOUNTAIN" in x and "SNOW" in x:
                    sets.append(("mountain_snow_group", ["MOUNTAIN","SNOWY_MOUNTAIN","SNOW"]))
                for label, cols in sets:
                    delta = []
                    for _ in range(cfg["rf_permutation_repeats"]):
                        shuffled = held_x.copy()
                        shuffled.loc[:,cols] = held_x[cols].to_numpy()[rng.permutation(len(test))]
                        delta.append(-clipped_mae(model, shuffled, y[test])-baseline)
                    importance.append({"season": held, "feature": label, "n_test": len(test),
                                       "delta_mae": float(np.mean(delta)),
                                       "varying": bool((held_x[cols].nunique()>1).any())})
        folds.append({"model": "B0", "held_season": held, "n_train": len(train), "n_test": len(test),
                      "train_seasons": sorted(set(map(int, groups[train]))),
                      "test_episodes": df.episode.iloc[test].tolist(),
                      "test_mae": float(np.abs(y[test]-pred.loc[test,"B0"]).mean())})
    if pred[names].isna().any().any():
        raise AssertionError("Incomplete OOF predictions")
    return pred, pd.DataFrame(folds), pd.DataFrame(coefficients), pd.DataFrame(importance)


def metrics(pred, bootstrap=PLAN["bootstrap"], seed=SEED+19):
    y = pred.rating.to_numpy()
    ycenter = np.sum((y-y.mean())**2)
    blocks = season_blocks(pred.season.to_numpy())
    errors = {n: pred[n].to_numpy()-y for n in ["B0","B1","M12","M11","M12_CTX"]}
    rng = np.random.default_rng(seed)
    samples = [np.concatenate([blocks[j] for j in rng.integers(0,len(blocks),len(blocks))]) for _ in range(bootstrap)]
    reference = np.sum(errors["B0"]**2)
    def interval(a,b):
        delta = np.abs(errors[a])-np.abs(errors[b])
        return {"delta_mae": float(delta.mean()),
                "ci95": np.quantile([delta[s].mean() for s in samples],[.025,.975]).tolist(),
                "bootstrap_replicates": len(samples)}
    scores = {}
    for name, err in errors.items():
        sse = np.sum(err**2)
        scores[name] = {"n": len(y), "mae": float(np.abs(err).mean()),
                        "rmse": float(np.sqrt(np.mean(err**2))), "r2": float(1-sse/ycenter) if ycenter else None,
                        "skill_vs_b0": float(1-sse/reference) if reference else None,
                        "macro_season_mae": float(np.mean([np.abs(err[b]).mean() for b in blocks])),
                        "season_mae": {str(pred.season.iloc[b[0]]): float(np.abs(err[b]).mean()) for b in blocks},
                        "delta_vs_b0": interval("B0", name), "delta_vs_b1": interval("B1", name)}
    return {"scores": scores, "rf_vs_elastic": interval("M12","M11"),
            "incremental_vs_context": interval("B1","M12_CTX")}


def interpretation(coefs, importance):
    a = coefs.groupby("feature").standardized_coef.agg(
        median="median", minimum="min", maximum="max",
        positive_fraction=lambda x: (x>0).mean(), negative_fraction=lambda x: (x<0).mean(),
        zero_fraction=lambda x: (x==0).mean()).reset_index()
    b = pd.DataFrame([{"feature": f, "weighted_delta_mae": float(np.average(g.delta_mae, weights=g.n_test)),
                             "varying_seasons": int(g.varying.sum()), "n_seasons": len(g)}
                      for f,g in importance.groupby("feature")])
    return a, b
