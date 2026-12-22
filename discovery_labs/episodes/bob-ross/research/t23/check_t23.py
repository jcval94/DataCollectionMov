"""T23 preflight: identity, source bytes and plan only. Never fit or evaluate a model."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def check(root=ROOT):
    m = json.loads((root / "research/t23/manifest.json").read_text(encoding="utf-8"))
    assert m["schema_version"] == "1.0.0"
    assert m["status"] == "PLAN_ONLY_PENDING_HUMAN_SCOPE"
    for path, digest in m["files_sha256"].items():
        assert hashlib.sha256((root / path).read_bytes()).hexdigest() == digest, path
    with (root / "data/elements-by-episode.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)
    assert len(fields) == 69 and len(rows) == 403
    assert all(set(r) == set(fields) and all(r[k] in ("0","1") for k in fields[2:]) for r in rows)
    indexed = {r["EPISODE"]:r for r in rows}
    assert len(indexed) == 403
    assert set(indexed) == {f"S{s:02}E{e:02}" for s in range(1,32) for e in range(1,14)}
    d = m["dataset"]
    assert (d["seasons"],d["episodes_per_season"],d["rows"],d["columns"]) == (31,13,403,69)
    assert Counter(r["GUEST"] for r in rows) == {"0":381,"1":22}
    assert d["guest_flag"] == 22 and d["no_guest_flag"] == 381
    assert {r["EPISODE"] for r in rows if r["PERSON"]=="1"} == {"S03E10"}
    assert {r["EPISODE"] for r in rows if r["PORTRAIT"]=="1"} == {"S05E12","S07E05","S16E06"}
    assert (d["person"],d["portrait"],d["person_no_guest"],d["portrait_no_guest"]) == (1,3,1,0)
    assert {x["episode_id"] for x in m["records"]} == {"S03E10","S17E11","S05E12","S07E05","S16E06"} and len(m["records"]) == 5
    for x in m["records"]:
        r=indexed[x["episode_id"]]
        assert x["title_raw"] == r["TITLE"]
        assert x["positive_tags"] == sorted(k for k,v in r.items() if v=="1")
        assert [x["person"],x["portrait"],x["guest"]] == [int(r[k]) for k in ("PERSON","PORTRAIT","GUEST")]
        assert x["timestamp_s"] is None and x["observed_frame"] is False
    assert indexed["S17E11"]["PERSON"]=="0"
    assert all(indexed[k]["GUEST"]=="1" for k in ("S05E12","S07E05","S16E06"))
    v=json.loads((root/"storytelling/votos_r02.json").read_text(encoding="utf-8"))
    votes={x[0]:x[2] for x in v["votos"]}
    assert votes == {"05":4.8,"06":5,"07":3.8,"08":4.5,"09":4.5,"10":4.6,"11":4.4}
    assert m["votes"]=={"03":4.5,"05":votes["05"],"06":votes["06"],"10":votes["10"]}
    t=m["temporal"]
    with (root/t["motif_dictionary"]).open(encoding="utf-8", newline="") as f:
        dictionary=list(csv.DictReader(f))
    assert len(dictionary)==69 and {r["original"] for r in dictionary}==set(fields)
    assert len({r["primary"] for r in dictionary if r["primary"]})==t["motif_count"]==29
    assert t["backtest_origins"]==list(range(11,31)) and t["holdout_season"]==31 and t["future_scenario"]==32
    assert t["recent_seasons"]==5 and t["prior_strength"]==13
    assert t["baselines"]==["previous_season","historical_pooled"]
    assert t["model_has_run"] is False and m["pca"]["model_has_run"] is False
    assert m["pca"]["reported_missing_original_files"]==43
    assert m["season32_context"]["external_validation"]=="NOT_AUTHORIZED_NOT_USED"
    assert all(value is False for value in m["permissions"].values())
    assert set(m["permissions"])=={"new_models","research_approved","story_approved","media_downloaded"}
    return {"episodes": len(rows), "seasons":31,"slots_per_season":13,
            "checked_records":5,"motifs":29,"pinned_inputs":len(m["files_sha256"]),
            "models_fit":0,"holdout_evaluated":False}

if __name__ == "__main__":
    print(json.dumps(check(), ensure_ascii=False))
