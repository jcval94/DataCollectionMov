"""Offline source gate and join. Never downloads or publishes IMDb data."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
from datetime import date

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
EPISODE_ROOT = HERE.parents[2]
sys.path.insert(0, str(EPISODE_ROOT))
from run import load, FEATURES  # existing pinned source gate

PLAN = json.loads((HERE / "plan.json").read_text())
PARENT = PLAN["parent_tconst_candidate"]
ZERO_IDS = {"S09E10", "S15E04", "S26E10"}
AUTHOR = {"GUEST", "STEVE_ROSS", "DIANE_ANDRE"}
FILES = {
    "episodes": ("title.episode.tsv.gz", ["tconst", "parentTconst", "seasonNumber", "episodeNumber"]),
    "basics": ("title.basics.tsv.gz", ["tconst", "titleType", "primaryTitle", "originalTitle", "startYear", "endYear"]),
    "ratings": ("title.ratings.tsv.gz", ["tconst", "averageRating", "numVotes"]),
}
TCONST = re.compile(r"tt[0-9]{7,}")
REPO_ROOT = HERE.parents[5]


def external(path):
    path = Path(path).expanduser().resolve()
    if path == REPO_ROOT or REPO_ROOT in path.parents:
        raise ValueError("Private input/output must be outside the repository")
    return path


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def require_gate(permission, scope):
    """Fail closed; human evidence is an operator responsibility, not self-certifying."""
    if permission.get("scope") != "BR-15" or permission.get("decision") != "AUTHORIZED":
        raise PermissionError("No explicit BR-15 decision")
    required = ["rights_reference", "scientific_approval_reference", "reviewer", "snapshot_date"]
    if any(not isinstance(permission.get(k), str) or not permission[k].strip() for k in required):
        raise PermissionError("Missing referenced human authorization / provenance")
    date.fromisoformat(permission["snapshot_date"])
    if permission.get("permissions", {}).get(scope) is not True:
        raise PermissionError(f"Not authorized: {scope}")
    if scope == "train" and permission["permissions"].get("audit_local") is not True:
        raise PermissionError("Train requires data audit permission")


def verify_inputs(folder, permission):
    require_gate(permission, "audit_local")
    paths = {}
    for key, (name, _) in FILES.items():
        p = external(folder / name)
        digest = permission.get("files", {}).get(name, {}).get("sha256")
        source = permission.get("files", {}).get(name, {}).get("url")
        if source != f"https://datasets.imdbws.com/{name}" or not digest or sha256(p) != digest:
            raise ValueError(f"Unverified provenance or hash: {name}")
        paths[key] = p
    return paths


def normalize(title):
    # Strict normalized comparison only: accents and punctuation ignored, no fuzzy match.
    return "".join(c for c in unicodedata.normalize("NFKD", str(title).casefold()) if c.isalnum())


def read_filtered(path, fields, predicate):
    # Local files only, chunk filtering avoids loading global IMDb tables into RAM.
    chunks = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False,
                         na_filter=False, compression="gzip", usecols=fields,
                         chunksize=250_000, quoting=3)
    return pd.concat([chunk.loc[predicate(chunk), fields] for chunk in chunks], ignore_index=True)


def read_imdb(paths):
    episodes = read_filtered(paths["episodes"], FILES["episodes"][1],
                             lambda x: x.parentTconst.eq(PARENT))
    ids = set(episodes.tconst) | {PARENT}
    basics = read_filtered(paths["basics"], FILES["basics"][1], lambda x: x.tconst.isin(ids))
    ratings = read_filtered(paths["ratings"], FILES["ratings"][1], lambda x: x.tconst.isin(ids - {PARENT}))
    return episodes, basics, ratings


def ross_frame():
    rows, digest = load()
    if digest != PLAN["ross_sha256"]:
        raise ValueError("Unexpected Ross snapshot")
    return pd.DataFrame([{"episode": r["id"], "title": r["title"], "season": r["season"],
                          "episode_number": int(r["id"][-2:]), "guest": r["guest"],
                          **r["flags"], **r["motifs"]} for r in rows])


def join(ross, episodes, basics, ratings, parent=PARENT):
    """All Ross candidates survive; ambiguity quarantined, never resolved by rating."""
    if ross.episode.duplicated().any() or ross.duplicated(["season", "episode_number"]).any():
        raise ValueError("Ross candidates not one-to-one")
    series = basics.loc[basics.tconst.eq(parent)]
    if len(series) != 1 or series.iloc[0].titleType != "tvSeries" or not (
        {normalize(series.iloc[0].primaryTitle), normalize(series.iloc[0].originalTitle)}
        & {"thejoyofpainting", "bobrossthejoyofpainting"}
    ) or str(series.iloc[0].startYear) != "1983" or str(series.iloc[0].endYear) != "1994":
        raise ValueError("Parent series identity/chronology not verified")
    e = episodes.loc[episodes.parentTconst.eq(parent)].copy()
    for col in ("seasonNumber", "episodeNumber"):
        e[col] = pd.to_numeric(e[col], errors="coerce")
    dup_id = set(e.loc[e.tconst.duplicated(keep=False), "tconst"])
    b = {k: v for k, v in basics.groupby("tconst")}
    r = {k: v for k, v in ratings.groupby("tconst")}
    results = []
    for row in ross.itertuples(index=False):
        record = {"episode": row.episode, "tconst": None, "status": "NO_EPISODE",
                  "rating": np.nan, "votes": np.nan, "imdb_primary_title": None,
                  "imdb_original_title": None, "candidate_tconsts": None}
        candidates = e.loc[e.seasonNumber.eq(row.season) & e.episodeNumber.eq(row.episode_number)]
        record["candidate_tconsts"] = ";".join(sorted(candidates.tconst.astype(str)))
        if len(candidates) > 1:
            record["status"] = "AMBIGUOUS_EPISODE"
        elif len(candidates) == 1:
            ident = candidates.iloc[0].tconst
            record["tconst"] = ident
            titles = b.get(ident)
            rr = r.get(ident)
            if titles is not None and len(titles) == 1:
                record["imdb_primary_title"] = str(titles.iloc[0].primaryTitle)
                record["imdb_original_title"] = str(titles.iloc[0].originalTitle)
            if ident in dup_id or not TCONST.fullmatch(ident) or ident == parent:
                record["status"] = "AMBIGUOUS_EPISODE"
            elif titles is None or len(titles) != 1 or titles.iloc[0].titleType != "tvEpisode":
                record["status"] = "BASICS_MISSING_OR_AMBIGUOUS"
            elif normalize(row.title) not in {normalize(titles.iloc[0].primaryTitle), normalize(titles.iloc[0].originalTitle)}:
                record["status"] = "TITLE_MISMATCH"
            elif rr is None:
                record["status"] = "NO_RATING"
            elif len(rr) != 1:
                record["status"] = "DUPLICATE_RATING"
            else:
                v = rr.iloc[0]
                try:
                    rating, votes = float(v.averageRating), int(v.numVotes)
                    if not 1 <= rating <= 10 or votes < 1:
                        raise ValueError
                except (ValueError, TypeError, OverflowError):
                    record["status"] = "INVALID_RATING_OR_VOTES"
                else:
                    record.update(status="VALID", rating=rating, votes=votes)
        results.append(record)
    out = ross.merge(pd.DataFrame(results), on="episode", validate="one_to_one")
    if out.loc[out.status.eq("VALID"), "tconst"].duplicated().any():
        raise ValueError("IMDb ID reused across Ross candidates")
    known = set(zip(ross.season, ross.episode_number))
    other = sum((a,b) not in known for a,b in zip(e.seasonNumber,e.episodeNumber))
    out.attrs["imdb_episode_audit"] = {"series_episode_rows":int(len(e)),
                                     "outside_catalogue_or_unpositioned":int(other),
                                     "duplicate_tconsts":len(dup_id)}
    return out


def review_sample(joined):
    valid = joined.loc[joined.status.eq("VALID"), ["episode", "tconst"]].sort_values("episode")
    return valid.sample(n=min(len(valid), PLAN["manual_sample_n"]), random_state=PLAN["seed"]).sort_values("episode")


def require_review(joined, review):
    # Require exact confirmed pairs in sample; all discrepancies must be reviewed,
    # but they remain quarantined for this frozen design.
    needed = set(zip(review_sample(joined).episode, review_sample(joined).tconst))
    confirmed = {(v["episode"], v["tconst"]) for v in review["confirmed_sample"] if v.get("confirmed") is True and v.get("reference")}
    if not needed <= confirmed:
        raise PermissionError("Manual match review incomplete")
    ambiguous = set(joined.loc[joined.status.isin(["AMBIGUOUS_EPISODE", "BASICS_MISSING_OR_AMBIGUOUS",
                         "TITLE_MISMATCH", "DUPLICATE_RATING", "INVALID_RATING_OR_VOTES"]), "episode"])
    reviewed = {v["episode"] for v in review["quarantine"] if v.get("reason") and v.get("reference")}
    if not ambiguous <= reviewed:
        raise PermissionError("Ambiguous/invalid matches not reviewed")


def coverage(joined, features=tuple(FEATURES)):
    host = joined.loc[joined.guest.eq(0)]
    valid = host.loc[host.status.eq("VALID")]
    missing = host.loc[~host.status.eq("VALID")]
    def count(df):
        return {"n_candidates": len(df), "valid": int(df.status.eq("VALID").sum()),
                "statuses": df.status.value_counts().to_dict()}
    return {"imdb_episode_audit": joined.attrs.get("imdb_episode_audit", {}), "all": count(joined), "host": count(host), "guest": count(joined.loc[joined.guest.eq(1)]),
            "host_complete": count(host.loc[~host.episode.isin(ZERO_IDS)]),
            "season": {str(s): count(g) for s, g in joined.groupby("season")},
            "host_season": {str(s): count(g) for s, g in host.groupby("season")},
            "host_vote_quantiles": valid.votes.quantile([0, .25, .5, .75, 1]).tolist() if len(valid) else [],
            "host_rating_summary": {"n": len(valid), "mean": float(valid.rating.mean()),
                "sd": float(valid.rating.std(ddof=1)) if len(valid)>1 else None,
                "quantiles": valid.rating.quantile([0,.25,.5,.75,1]).tolist()} if len(valid) else None,
            "coverage_by_motif": {f: {"covered_n": int(valid[f].sum()), "covered_N": len(valid),
                                     "uncovered_n": int(missing[f].sum()), "uncovered_N": len(missing)}
                                  for f in features},
            "n_host_seasons": int(valid.season.nunique()),
            "train_feasible": len(valid) >= PLAN["minimum_host"] and valid.season.nunique() >= PLAN["minimum_seasons"]}
