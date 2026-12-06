"""Follow-up sensitivity to a documented author-flag discrepancy; immutable Bronze."""
import json
from collections import defaultdict
from pathlib import Path
from analyze import load, summarize, FEATURES, ERAS, ZERO_IDS

ID = "S29E06"
def result():
    rows,sha=load()
    host=[r for r in rows if not r["guest"]]
    assert len(host)==381 and any(r["id"]==ID for r in host)
    def water(rs):
        g=defaultdict(list)
        for r in rs:g[r["season"]].append(r["motifs"])
        a=sum(r["motifs"]["lagos"] for r in rs)
        b=sum(r["motifs"]["rios"] for r in rs)
        both=[r for r in rs if r["motifs"]["lagos"] and r["motifs"]["rios"]]
        return {"n":len(rs),"lake":a,"river":b,"both_ids":[r["id"] for r in both],
          "both_with_waterfall":sum(r["motifs"]["cascadas"] for r in both),
          "expected_global":a*b/len(rs),
          "expected_by_season":sum(sum(x["lagos"] for x in xs)*sum(x["rios"] for x in xs)/len(xs) for xs in g.values())}
    def temporal(rs):
        return {name:{k:d[k] for k in ["n","diversity","mean_indicators","counts"]}
                for name,ss in ERAS for d in [summarize([r for r in rs if r["season"] in ss],list(FEATURES),"motifs")]}
    quarantine=[r for r in host if r["id"]!=ID]
    return {"source_sha256":sha,"status":"DOCUMENTARY_FLAG_DISCREPANCY; sensitivity only",
        "episode":ID,"flags_original":next({k:r["flags"][k] for k in ("GUEST","STEVE_ROSS")} for r in host if r["id"]==ID),
        "source":"https://cdn.aptonline.org/Sites/APTWW/LIVE/Joy_of_Painting_with_Bob_Ross_The/The_Joy_of_Painting_with_Bob_Ross_-_Episode_Descriptions_-_Seasons_2_-_31_20241209100000.pdf",
        "source_locator":"Season 29, episode 2906; APT names Steve Ross",
        "water":{"flag381":water(host),"quarantine380":water(quarantine)},
        "temporal":{"flag381":temporal(host),"quarantine380":temporal(quarantine),
                    "quarantine377_no_zeros":temporal([r for r in quarantine if r["id"] not in ZERO_IDS])}}
if __name__=="__main__":
    r=result()
    assert r["water"]["flag381"]["both_ids"]==["S07E06","S25E04","S29E06"]
    assert r["water"]["quarantine380"]["both_ids"]==["S07E06","S25E04"]
    Path(__file__).with_name("author_sensitivity.json").write_text(json.dumps(r,ensure_ascii=False,indent=2)+"\n")
