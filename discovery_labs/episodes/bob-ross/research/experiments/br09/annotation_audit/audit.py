"""Read-only audit of frozen annotations and the existing 12-family mapping.

No model fitting, media download, imputation, or recoding.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = HERE.parents[3]
EXPECTED_SHA = "42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"

def audit():
    src = E / "data/elements-by-episode.csv"
    assert hashlib.sha256(src.read_bytes()).hexdigest() == EXPECTED_SHA
    with src.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 403 and len(rows[0]) == 69
    assert len({r["EPISODE"] for r in rows}) == 403
    # Mapping is frozen in the existing atlas derivative, not a new feature design.
    atlas_path = E / "research/visualization/atlas/data/atlas.json"
    atlas = json.loads(atlas_path.read_text())
    definitions = atlas["familyDefinitions"]
    tags = atlas["tags"]
    raw_columns = [k for k in rows[0] if k not in ("EPISODE", "TITLE")]
    assert len(raw_columns) == 67 and len(tags) == 64 and len(definitions) == 12
    assert all(r[k] in ("0", "1") for r in rows for k in raw_columns)
    observations = []
    for r in rows:
        raw = [k for k in tags if r[k] == "1"]
        fam = [k for k, d in definitions.items() if any(r[c] == "1" for c in d["columns"])]
        observations.append(dict(id=r["EPISODE"], title=r["TITLE"].strip('"'), guest=int(r["GUEST"]),
                                 raw_zero=all(r[k]=="0" for k in raw_columns), tags=raw, families=fam))
    def summarize(obs):
        n=len(obs)
        return dict(n=n, raw_zero=sum(r["raw_zero"] for r in obs),
                    empty_12_families=sum(not r["families"] for r in obs),
                    distinct_64_tag_profiles=len({tuple(r["tags"]) for r in obs}),
                    distinct_12_family_profiles=len({tuple(r["families"]) for r in obs}))
    host=[r for r in observations if r["guest"]==0]
    selected=[r for r in observations if not r["families"]]
    result=dict(source_sha256=EXPECTED_SHA, atlas_data_sha256=hashlib.sha256(atlas_path.read_bytes()).hexdigest(),
                design="descriptive only; 64 motif tags exclude GUEST, STEVE_ROSS, DIANE_ANDRE; 67 raw binary fields include all three",
                all=summarize(observations), host=summarize(host),
                host_without_raw_zeros=summarize([r for r in host if not r["raw_zero"]]),
                empty_family_observations=selected,
                family_overlap={k:v for k,v in sorted(Counter(c for d in definitions.values() for c in d["columns"]).items()) if v>1},
                status="DOCUMENTARY_DISCREPANCY_NOT_RECODED")
    assert result["all"]["raw_zero"]==3 and len(selected)==6
    return result

if __name__ == "__main__":
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
