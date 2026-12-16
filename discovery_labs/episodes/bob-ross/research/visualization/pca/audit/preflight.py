#!/usr/bin/env python3
"""Schema-only PCA preflight and exact recovery verification; no fit, no publication."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from pathlib import Path
from collections import Counter
from audit_pr20 import BASE, HEAD, HASH, MANIFEST, git_blob

HERE = Path(__file__).resolve().parent
PLAN = HERE / "redundancy_plan.json"
AUTHOR = {"GUEST", "STEVE_ROSS", "DIANE_ANDRE"}
METADATA = {"EPISODE", "TITLE"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def validate_plan(plan, tags):
    require(plan["status"] == "PROPOSED_NOT_EXECUTED", "Not a plan")
    require(plan["dataset_sha256"] == HASH, "Wrong frozen source")
    require(len(tags) == 64 and len(set(tags)) == 64, "Expected exactly 64 raw motif labels")
    classified = list(plan["excluded"]) + [k for group in plan["groups"].values() for k in group] + plan["singletons"]
    require(Counter(classified) == Counter(tags), "Every raw tag must be classified once; no overlaps or omissions")
    require(all(len(g) >= 2 for g in plan["groups"].values()), "Empty or singleton group")
    require(not set(plan["groups"]) & set(plan["singletons"]), "Output name collision")
    require(set(plan["excluded"]) == {"BUILDING", "PERSON", "LAKES", "PORTRAIT"}, "Do not change historical exclusions")
    require(plan["groups"]["MOUNTAIN_ANY"].count("SNOWY_MOUNTAIN") == 1 and
            "SNOWY_MOUNTAIN" not in plan["groups"]["SNOW_WINTER_ANY"], "Snow must not be counted twice")
    require(plan["scales"] == ["centered", "standardized"], "Unexpected scales")
    ids = [v["id"] for v in plan["variants"]]
    require(len(ids) == len(set(ids)) == 2 and
            {v["id"]: v["drop"] for v in plan["variants"]} ==
            {"reduced_with_frame": [], "reduced_without_frame": ["FRAME_ANY"]}, "Unplanned variant")
    return plan


def definitions(plan, variant):
    """Mapping for a future authorised runner; all raw source flags disjoint."""
    matches = [v for v in plan["variants"] if v["id"] == variant]
    require(len(matches) == 1, "Unknown variant")
    return {k: tuple(v) for k, v in {**plan["groups"], **{s:[s] for s in plan["singletons"]}}.items()
            if k not in matches[0]["drop"]}


def encode_flags(flags, definition):
    require(all(k in flags and flags[k] in (0, 1) for cols in definition.values() for k in cols),
            "Incomplete or non-binary flags")
    return {name: int(any(flags[k] for k in cols)) for name, cols in definition.items()}


def preflight():
    # Pinned branch contents, not live current CSV or editable atlas; schema only.
    raw = git_blob(BASE, "data/elements-by-episode.csv")
    require(sha(raw) == HASH, "Dataset mismatch")
    reader = csv.DictReader(raw.decode("utf-8-sig").splitlines())
    require(len(reader.fieldnames) == 69, "Unexpected CSV schema")
    tags = [c for c in reader.fieldnames if c not in AUTHOR | METADATA]
    plan = validate_plan(json.loads(PLAN.read_text()), tags)
    rows = list(reader)
    require(len(rows) == 403 and len({r["EPISODE"] for r in rows}) == 403, "Unexpected roster")
    hosts = [r for r in rows if r["GUEST"] == "0"]
    zeros = sorted(r["EPISODE"] for r in hosts if all(r[k] == "0" for k in tags))
    require(len(hosts) == plan["population"]["reference"] and zeros == sorted(plan["population"]["zero_ids"])
            and len(hosts) - len(zeros) == plan["population"]["sensitivity"], "Population mismatch")
    require(all(r[c] in ("0", "1") for r in rows for c in [*tags, *AUTHOR]), "Non-binary source")
    # Verify stated historical exclusion reasons; don't transform data or fit anything.
    for k in ("LAKES","PORTRAIT"):
        require(all(r[k] == "0" for r in hosts), f"Historical constant {k} no longer holds")
    for k, v in (("BUILDING","APPLE_FRAME"), ("PERSON","FIRE")):
        require(all(r[k] == r[v] for r in hosts), f"Historical duplicate {k} no longer holds")
    return {"status":"SCHEMA_ONLY_NOT_EXECUTED","dataset_sha256":HASH,
            "plan_sha256":sha(PLAN.read_bytes()), "tags_classified":len(tags),
            "historical_exclusions_verified":list(plan["excluded"]),
            "planned_columns_before_constant_duplicate_filter":{v["id"]:len(definitions(plan,v["id"])) for v in plan["variants"]},
            "population_contract_verified":True,"pca_models_fitted":0,"outputs_released":False}


def verify_originals(directory, expected):
    """Verify exact original bytes, never infer a match from a reconstructed HTML.

    A nonempty report is not recovery; all declared files must match before acceptance.
    """
    require(directory.is_dir() and not directory.is_symlink(), "Recovery directory missing or symlink")
    require(isinstance(expected, dict) and expected and
            all(Path(k).name == k and k not in (".","..","manifest.json") and
                isinstance(v,str) and len(v)==64 and all(c in "0123456789abcdef" for c in v)
                for k,v in expected.items()), "Unsafe or invalid manifest")
    valid, missing, mismatched = [], [], []
    for name, wanted in sorted(expected.items()):
        p = directory/name
        if p.is_symlink() or (p.exists() and not p.is_file()):
            mismatched.append(name)
        elif not p.is_file():
            missing.append(name)
        elif sha(p.read_bytes()) != wanted:
            mismatched.append(name)
        else:
            valid.append(name)
    unexpected = sorted(p.name for p in directory.iterdir() if p.name not in expected and p.name != "manifest.json")
    return {"status":"ALL_EXPECTED_BYTES_MATCH" if not (missing or mismatched or unexpected) else "INCOMPLETE_OR_MISMATCH",
            "expected":len(expected), "valid":valid, "missing":missing,"mismatched":mismatched,"unexpected":unexpected,
            "scientific_approval":False}


def build_manifest():
    files = ("redundancy_plan.json","preflight.py","test_preflight.py","HANDOFF.md")
    return {"kind":"SCHEMA_ONLY_NO_MODEL", "source_commit":BASE, "historical_head":HEAD,
            "check":preflight(), "files_sha256":{f:sha((HERE/f).read_bytes()) for f in files},
            "execution_registry_changed":False, "research_approval":False}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    modes=p.add_mutually_exclusive_group()
    modes.add_argument("--verify-originals", type=Path, help="Directory with recovered original outputs, strictly read-only")
    modes.add_argument("--check-manifest", action="store_true", help="Verify committed preflight manifest")
    modes.add_argument("--print-manifest", action="store_true", help="Print reproducible preflight manifest, no file write")
    args=p.parse_args()
    if args.verify_originals:
        expected=json.loads(git_blob(HEAD,MANIFEST))["files"]
        require(len(expected)==43,"Historical manifest changed")
        result=verify_originals(args.verify_originals,expected)
    elif args.check_manifest:
        require(build_manifest() == json.loads((HERE/"preflight_manifest.json").read_text()), "Preflight manifest stale")
        result={"status":"PREFLIGHT_MANIFEST_MATCH"}
    elif args.print_manifest:
        result=build_manifest()
    else:
        result=preflight()
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return int(result.get("status")=="INCOMPLETE_OR_MISMATCH")


if __name__=="__main__":
    raise SystemExit(main())
