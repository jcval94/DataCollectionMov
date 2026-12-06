#!/usr/bin/env python3
"""Two gated offline phases. No fetching, publishing or shared registry writes."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import platform
import subprocess
import sys

import matplotlib
import numpy as np
import pandas as pd
import sklearn

from audit import (PLAN, HERE, ZERO_IDS, external, require_gate, sha256,
                   verify_inputs, read_imdb, ross_frame, join, review_sample,
                   require_review, coverage)
from analysis import describe, eligible, oof, metrics, interpretation, FAMILIES, CONTENT_TAGS


def write_json(path, data):
    def convert(x):
        if isinstance(x, np.generic):
            return x.item()
        raise TypeError(type(x).__name__)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, default=convert, allow_nan=False)+"\n")


def run(args):
    # Check human rights/science gates *before* accessing snapshot files.
    permission_path = external(args.permission)
    perm = json.loads(permission_path.read_text())
    require_gate(perm, "audit_local")
    if args.phase == "train":
        require_gate(perm, "train")
        if not args.review:
            raise PermissionError("Manual review reference required")
        review = json.loads(external(args.review).read_text())
        if review.get("snapshot_sha256") != {k:v["sha256"] for k,v in perm["files"].items()}:
            raise PermissionError("Manual review not bound to the exact snapshot")
    folder = external(args.snapshot)
    paths = verify_inputs(folder, perm)
    result = join(ross_frame(), *read_imdb(paths))
    report = coverage(result)
    if args.phase == "train":
        require_review(result, review)
    out = external(args.output)
    out.mkdir(parents=True, exist_ok=False)
    write_json(out/"audit_join.json", report)
    from figures import coverage_plot
    coverage_plot(out,report)
    result[["episode","season","guest","title","tconst","candidate_tconsts","imdb_primary_title","imdb_original_title","status","rating","votes"]].to_csv(out/"join_private.csv",index=False)
    review_sample(result).to_csv(out/"manual_sample_private.csv",index=False)
    manifest = {"question":"BR-15", "status":"AUDITED_PRIVATE", "snapshot_date":perm["snapshot_date"],
                "parent_tconst":PLAN["parent_tconst_candidate"],
                "files":{p.name:{**perm["files"][p.name], "bytes":p.stat().st_size} for p in paths.values()},
                "rights_reference":perm["rights_reference"], "science_reference":perm["scientific_approval_reference"],
                "permission_sha256":sha256(permission_path), "ross_sha256":PLAN["ross_sha256"],
                "source_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=HERE,text=True).strip(),
                "config_sha256":sha256(HERE/"plan.json"), "config":PLAN,
                "versions":{"python":platform.python_version(), "numpy":np.__version__, "pandas":pd.__version__,
                            "sklearn":sklearn.__version__, "matplotlib":matplotlib.__version__},
                "publication":"PRIVATE_ONLY; no implicit permission to share"}
    write_json(out/"manifest.json",manifest)
    if args.phase == "train":
        valid = result.loc[result.status.eq("VALID")]
        host = valid.loc[valid.guest.eq(0)].copy()
        guest = valid.loc[valid.guest.eq(1)]
        manifest["manual_review_sha256"] = sha256(external(args.review))
        if not report["train_feasible"]:
            # Descriptions only, no inferential tests or models below the threshold.
            manifest["status"] = "BLOCKED_LOW_COVERAGE"
            write_json(out/"manifest.json",manifest)
            return
        regimes = [
            ("primary",host,"families"),
            ("without_three_zero_records",host.loc[~host.episode.isin(ZERO_IDS)],"families"),
            ("votes_ge_10",host.loc[host.votes.ge(10)],"families"),
            ("votes_ge_25",host.loc[host.votes.ge(25)],"families"),
            ("expanded",host,"expanded"), ("content_tags",host,"tags")
        ]
        if not guest.empty:
            # Small guest population separate; no mixed model or inferential promotion.
            write_json(out/"guest_descriptive.json", {"n":len(guest),
                       "mean":float(guest.rating.mean()),"motif_counts":{f:int(guest[f].sum()) for f in FAMILIES}})
        for name, rows, rep in regimes:
            d = out/name
            d.mkdir()
            if not eligible(rows):
                write_json(d/"status.json",{"status":"BLOCKED_LOW_COVERAGE","n":len(rows),"seasons":int(rows.season.nunique())})
                continue
            write_json(d/"ratings_associations.json",describe(rows,rep))
            pred, folds, coef, importance = oof(rows,rep)
            pred.assign(residual_M12=pred.rating-pred.M12).to_csv(d/"oof_predictions_private.csv",index=False)
            folds.to_json(d/"fold_metrics.json",orient="records",indent=2)
            coef.to_csv(d/"coefficients_by_fold.csv",index=False)
            importance.to_csv(d/"importance_by_fold.csv",index=False)
            coef_summary, imp_summary = interpretation(coef,importance)
            coef_summary.to_csv(d/"coefficients_summary.csv",index=False)
            imp_summary.to_csv(d/"importance_summary.csv",index=False)
            write_json(d/"model_comparison.json",metrics(pred))
            from figures import render
            render(d, pred, coef_summary, imp_summary)
        manifest["status"] = "EXECUTED_PRIVATE_PENDING_REVIEW"
        write_json(out/"manifest.json",manifest)


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("phase",choices=["audit","train"])
    for name in ["permission","snapshot","output"]:
        p.add_argument("--"+name,required=True,type=Path)
    p.add_argument("--review",type=Path)
    run(p.parse_args())
