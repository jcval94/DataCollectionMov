"""J32 offline: evidence contract and frozen values, NOT scientific approval."""
import csv
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[1]
CLAIM_FIELDS = {
    "id", "topic", "wording", "refs", "scope", "counterexample_or_limit",
    "certainty", "decision", "visual_permission", "alternative_without_artwork",
    "exclude", "consulted",
}
CERTAINTIES = {"DOCUMENTED", "DOCUMENTED_WITH_LIMIT", "REPO_RESULT_NOT_APPROVED", "PENDING"}
DECISIONS = {"REVIEW_SCIENCE", "REVIEW_EDITORIAL", "HOLD"}
RIGHTS = {"PENDING_RIGHTS", "NO_THIRD_PARTY_ART_REQUIRED"}
ACCESS = {"TEXT_READ", "INDEXED_TEXT", "INDEXED_ONLY_OPEN_FAILED", "INACCESSIBLE",
          "TEXT_PARTIAL", "CONNECTOR_READ", "PINNED_LOCAL"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def csv_rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def validate(data, episode=EPISODE):
    require(data["schema_version"] == "1.0", "schema")
    require(re.fullmatch(r"[0-9a-f]{40}", data["base_commit"]), "base SHA")
    require(data["scientific_approval"] == "PENDING" and data["t19"] == "BLOCKED"
            and data["media_acquired"] is False, "gate")
    require(data["source_access_date"] == "2026-12-23", "cut")
    sources = {}
    for s in data["sources"]:
        require(s["id"] not in sources, "duplicate source ID")
        sources[s["id"]] = s
        require(s["access"] in ACCESS and s["consulted"] == data["source_access_date"], "source state/date")
        require(all(s.get(k) for k in ("kind","locator","observation")), "source metadata")
        if s["access"] == "PINNED_LOCAL":
            p = (episode / s["path"]).resolve()
            require(p.is_relative_to(episode.resolve()) and p.is_file(), "local reference missing or escapes episode")
            require(hashlib.sha256(p.read_bytes()).hexdigest() == s["sha256"], f"changed frozen reference: {s['id']}")
        else:
            url = urlsplit(s["url"])
            require(url.scheme == "https" and url.hostname and not url.username and not url.password,
                    "external HTTPS reference")
    claims = {}
    for c in data["claims"]:
        require(set(c) == CLAIM_FIELDS, "claim fields")
        require(re.fullmatch(r"J32-\d{2}", c["id"]) and c["id"] not in claims, "claim ID")
        claims[c["id"]] = c
        require(all(c[k] for k in CLAIM_FIELDS), "empty claim field")
        require(c["consulted"] == data["source_access_date"], "claim date")
        require(c["certainty"] in CERTAINTIES and c["decision"] in DECISIONS, "claim status")
        require(c["visual_permission"] in RIGHTS, "rights promotion")
        require(c["certainty"] != "PENDING" or c["decision"] == "HOLD", "pending claim not held")
        require(len(c["refs"]) == len(set(c["refs"])) and set(c["refs"]) <= sources.keys(), "missing/duplicate source ref")
        require(any(sources[r]["access"] not in {"INACCESSIBLE","INDEXED_ONLY_OPEN_FAILED"}
                    for r in c["refs"]), "only inaccessible evidence")
    require(set(claims) == {f"J32-{i:02}" for i in range(1,22)}, "claim inventory")
    require(set(sources) == {r for c in claims.values() for r in c["refs"]}, "unused source")
    for id in ("J32-13","J32-20","J32-21"):
        require(claims[id]["decision"] == "HOLD", "required hold")
    require(all(claims[id]["visual_permission"] == "PENDING_RIGHTS"
                for id in ("J32-01","J32-03","J32-05","J32-06","J32-08","J32-09","J32-14","J32-16","J32-18","J32-19")), "unlicensed media")
    return len(claims), len(sources)

def crosscheck(episode=EPISODE):
    # Check existing recorded counts and frozen summaries; do not run new models.
    rows = csv_rows(episode/"data/elements-by-episode.csv")
    ep = {r["EPISODE"]:r for r in rows}
    require(len(rows)==len(ep)==403 and sum(r["GUEST"]=="0" for r in rows)==381, "population")
    require([r["EPISODE"] for r in rows if r["PERSON"]=="1"]==["S03E10"], "Campfire")
    require(ep["S03E10"]["FIRE"]=="1" and ep["S17E11"]["PERSON"]=="0", "person contrast")
    require(ep["S29E06"]["GUEST"]==ep["S29E06"]["STEVE_ROSS"]=="0", "guest discrepancy")
    require([r["EPISODE"] for r in rows if r["LIGHTHOUSE"]=="1"]==["S03E08"], "lighthouse")
    t25=read_json(episode/"research/t25/results/temporal_summary.json")["results"]["all"]
    require(t25["rule_pass"] is False and round(100*t25["relative_improvement"]["previous"],1)==12.9
            and round(100*t25["relative_improvement"]["historical"],1)==5.9, "T25 gate")
    pca=next(x for x in read_json(episode/"research/t26/results/pca_oos.json")["aggregate"]
             if x["standardized"] and x["rank"]==3)
    require(round(100*pca["relative_gain"],1)==28.2, "T26 PCA")
    order=read_json(episode/"research/t28/results/report.json")["host"]
    require(order["interior_n"]==225 and round(100*order["rank"],2)==50.24 and not order["passed"], "T28")
    rare=read_json(episode/"research/t30/results/report.json")
    v=rare["variants"]["clean_reduced"]
    require(v["n"]==378 and not rare["tree_promoted"], "T30 scope")
    require([v["tops"][k]["top10"][0]["episode"] for k in ("tree","jaccard5","independent")]
            ==["S03E08","S03E08","S24E10"], "T30 ranking")
    cards=csv_rows(episode/"research/t25/figures/curatorial_cards.csv")
    require(len(cards)==13 and {c["source_tag"] for c in cards} >= {"AURORA_BOREALIS","LIGHTHOUSE","CACTUS"}, "T25 reference cards")
    quotas=read_json(episode/"research/t26/results/scenario32.json")["combined_expected_counts"]
    require(len(quotas)==29 and sum(round(v) for v in quotas.values())==62
            and sum(round(v)>0 for v in quotas.values())==21, "#93 quota")
    require(round(quotas["AURORA_BOREALIS"])==round(quotas["CACTUS"])==0 and "LIGHTHOUSE" not in quotas, "T25 vs #93")
    md=(episode/"research/season32/Temporada_32_Bob_Ross.md").read_text(encoding="utf-8")
    require(len(re.findall(r"^## \d{2} ·",md,re.M))==13, "#93 prompt count")
    inv=csv_rows(episode/"research/t31/sources.csv")
    source_map={s["id"]:s for s in read_json(HERE/"evidence.json")["sources"]}
    require(all(source_map["PBS-"+r["series_episode"]]["url"]==r["source_url"] for r in inv), "T31 URL registry mismatch")
    require([r["series_episode"] for r in inv if r["underlying_design_attribution"]=="HANKINS_DOCUMENTED"]==["113"], "T31 historical state")
    require(next(r for r in inv if r["series_episode"]=="109")["underlying_design_attribution"]=="HANKINS_GROUP_INFERRED", "T31 historical discrepancy changed")
    template=csv_rows(episode/"research/t31/annotation_template.csv")
    require(len(template)==203 and all(not any(v for k,v in r.items() if k not in {"series_episode","motif"}) for r in template), "T31 blank")
    votes=read_json(episode/"storytelling/votos_r02.json")["votos"]
    require({v[0]:v[2] for v in votes}=={"05":4.8,"06":5,"07":3.8,"08":4.5,"09":4.5,"10":4.6,"11":4.4}, "R02 votes")

if __name__ == "__main__":
    n,m=validate(read_json(HERE/"evidence.json"))
    crosscheck()
    print(f"PASS J32: {n} claims, {m} references; frozen facts and gates intact; no live or visual validation")
