"""Check the inventory and blank review template without reaching external sources."""
import csv
from pathlib import Path

HERE=Path(__file__).resolve().parent
DICT=HERE.parent/"experiments/br17/data/content_dictionary.csv"
COLS=["series_episode","motif","original_version_ref","original_timestamp","reviewer_a_id","reviewer_a_value","reviewer_b_id","reviewer_b_value","adjudicated_value","review_ref","notes"]

def read(p):
    with p.open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))

def keys():
    return sorted({r["primary"] for r in read(DICT) if r["primary"]})

def validate():
    inventory=read(HERE/"sources.csv");assert [int(r["series_episode"]) for r in inventory]==list(range(101,114))
    assert len({r["source_url"] for r in inventory})==13
    assert all(r["source_url"].startswith("https://www.pbs.org/video/") for r in inventory)
    assert sum(r["underlying_design_attribution"]=="ROSS_PREPARED" for r in inventory)==7
    assert sum(r["underlying_design_attribution"]=="HANKINS_GROUP_INFERRED" for r in inventory)==5
    assert sum(r["underlying_design_attribution"]=="HANKINS_DOCUMENTED" for r in inventory)==1
    assert all(r["visual_verified"]=="NO" and r["media_permission"]=="PENDING" for r in inventory)
    motifs=keys();assert len(motifs)==29
    expected={(r["series_episode"],m) for r in inventory if r["underlying_design_attribution"]=="ROSS_PREPARED" for m in motifs}
    template=read(HERE/"annotation_template.csv")
    assert len(template)==203 and {(r["series_episode"],r["motif"]) for r in template}==expected
    assert all(not any(r[k] for k in COLS[2:]) for r in template),"Blank form must never include annotation or permission"
    print("PASS: 13 source links, seven direct Ross attributions, 203 blank independent annotations; no visual permission asserted")

if __name__=="__main__":validate()
