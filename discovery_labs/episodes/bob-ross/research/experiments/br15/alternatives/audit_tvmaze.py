"""BR-15 alternative: one documented TVmaze API snapshot, no scraping.
Only episode identities and rating coverage are retained. No model is fitted.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import re
import unicodedata
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
CATALOG = HERE.parents[3] / "data/elements-by-episode.csv"
CATALOG_SHA = "42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"
SOURCE = "https://api.tvmaze.com/shows/7222/episodes"
SHOW_SOURCE = "https://api.tvmaze.com/shows/7222"
LICENSE = "CC BY-SA; TVmaze API attribution and ShareAlike; https://www.tvmaze.com/api#licensing"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s.casefold()) if c.isalnum())


def read_catalog(path):
    raw = path.read_bytes()
    if sha(raw) != CATALOG_SHA:
        raise ValueError("Ross catalogue hash changed")
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def fetch(url):
    # One request per documented API endpoint, no webpage scraping.
    req = Request(url, headers={"User-Agent": "AI-Discovery-Labs-BR15-source-audit/1.0",
                                "Accept": "application/json"})
    with urlopen(req, timeout=45) as response:
        if response.status != 200:
            raise ValueError("Non-200 API response")
        raw = response.read()
        return raw, {"url":url, "final_url":response.url, "http_status":response.status,
                     "retrieved_utc":datetime.now(timezone.utc).isoformat(),
                     "bytes":len(raw), "sha256":sha(raw)}


def receipt(raw, url, stamp):
    return {"url":url, "retrieved_utc":stamp, "bytes":len(raw), "sha256":sha(raw),
            "http_status":200, "mode":"previous successful direct API response"}


def run(catalog, show, episodes):
    if (show.get("id"), show.get("name"), show.get("premiered"), show.get("ended")) != (
        7222, "The Joy of Painting", "1983-01-11", "1994-05-17"):
        raise ValueError("Series identity/chronology disagree")
    if not isinstance(episodes, list):
        raise ValueError("Not an episode list")
    key_to_rows = {}
    ids = []
    for row in episodes:
        if not isinstance(row,dict) or not isinstance(row.get("id"),int):
            raise ValueError("Invalid episode identifier")
        k = (row.get("season"),row.get("number"))
        if not all(isinstance(v,int) and v>0 for v in k) or row.get("type")!="regular":
            raise ValueError("Unexpected season/episode or special")
        key_to_rows.setdefault(k,[]).append(row)
        ids.append(row["id"])
    if len(ids)!=len(set(ids)):
        raise ValueError("Duplicate TVmaze episode IDs")
    links=[]
    matched_keys=set()
    for item in catalog:
        eid=item["EPISODE"]
        if not re.fullmatch(r"S[0-9]{2}E[0-9]{2}",eid):
            raise ValueError("Unexpected catalogue episode ID")
        k=(int(eid[1:3]),int(eid[4:]))
        if k in matched_keys:
            raise ValueError("Duplicate local key")
        matched_keys.add(k)
        options=key_to_rows.get(k,[])
        src=options[0] if len(options)==1 else None
        rating=None if src is None else src.get("rating")
        val=rating.get("average") if isinstance(rating,dict) else None
        valid=type(val) in (int,float) and 1<=val<=10
        if src is None:
            status="AMBIGUOUS_KEY" if options else "NO_EPISODE"
        elif norm(item["TITLE"])!=norm(src["name"]):
            status="TITLE_MISMATCH"
        elif val is None:
            status="NO_RATING"
        elif not valid:
            status="INVALID_RATING"
        else:
            status="VALID"
        links.append({"episode":eid,"guest":int(item["GUEST"]),"season":k[0],
                      "catalogue_title":item["TITLE"].strip('"'),
                      "tvmaze_id":src["id"] if src else None,
                      "tvmaze_title":src["name"] if src else None,
                      "status":status,"rating_average":val,
                      # No episode-level vote count is exposed by this endpoint.
                      "votes":None})
    host=[x for x in links if x["guest"]==0]
    good=[x for x in host if x["status"]=="VALID"]
    good_seasons=len({x["season"] for x in good})
    null_count=sum(isinstance(r.get("rating"),dict) and r["rating"].get("average") is None for r in episodes)
    source_rated=sum(type(r.get("rating",{}).get("average")) in (int,float) and 1<=r["rating"]["average"]<=10
                     for r in episodes if isinstance(r.get("rating"),dict))
    by_season=[]
    for s in sorted({x["season"] for x in links}):
        rr=[x for x in links if x["season"]==s]
        by_season.append({"season":s,"candidates":len(rr),"host":sum(x["guest"]==0 for x in rr),
                          "matched_positions":sum(x["tvmaze_id"] is not None for x in rr),
                          "valid_ratings":sum(x["status"]=="VALID" for x in rr),
                          "title_mismatches":sum(x["status"]=="TITLE_MISMATCH" for x in rr)})
    # Model requires both coverage and votes for original support analyses.
    # Future coverage passing the threshold still requires manual review and a new decision.
    summary={"source":"TVmaze","licence":LICENSE,"show_url":show.get("url"),"show_id":7222,
             "start":show["premiered"],"end":show["ended"],
             "series_rating_NOT_episode_target":show["rating"]["average"],
             "source_episode_rows":len(episodes),"source_unique_ids":len(set(ids)),
             "source_rating_null":null_count,"source_valid_numeric_ratings":source_rated,
             "source_extra_positions":len(set(key_to_rows)-matched_keys),
             "catalogue_candidates":len(links),"host_candidates":len(host),
             "guest_candidates":len(links)-len(host),
             "matched_positions":sum(x["tvmaze_id"] is not None for x in links),
             "title_matches":sum(x["status"] not in ("TITLE_MISMATCH","NO_EPISODE","AMBIGUOUS_KEY") for x in links),
             "statuses":dict(Counter(x["status"] for x in links)),
             "host_statuses":dict(Counter(x["status"] for x in host)),
             "valid_host_ratings":len(good),"valid_host_seasons":good_seasons,
             "vote_count_available":False,
             "numeric_coverage_gate":len(good)>=200 and good_seasons>=20,
             "train_status":"BLOCKED_NO_EPISODE_TARGET" if not good else "BLOCKED_PENDING_SUPPORT_AND_MANUAL_REVIEW",
             "models_executed":False, "by_season":by_season}
    return summary,links


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalog",type=Path,default=CATALOG)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    p.add_argument("--episodes",type=Path)
    p.add_argument("--show",type=Path)
    args=p.parse_args()
    if args.fetch:
        if args.episodes or args.show:
            p.error("Use either --fetch or both local API response files")
        sr,show_receipt=fetch(SHOW_SOURCE)
        er,episode_receipt=fetch(SOURCE)
    else:
        if not args.episodes or not args.show:
            p.error("Use --fetch or both response files")
        sr=args.show.read_bytes(); er=args.episodes.read_bytes()
        show_receipt=receipt(sr,SHOW_SOURCE,datetime.fromtimestamp(args.show.stat().st_mtime,timezone.utc).isoformat())
        episode_receipt=receipt(er,SOURCE,datetime.fromtimestamp(args.episodes.stat().st_mtime,timezone.utc).isoformat())
    summary,links=run(read_catalog(args.catalog), json.loads(sr), json.loads(er))
    args.output.mkdir(parents=True,exist_ok=True)
    evidence={"catalogue_sha256":CATALOG_SHA,"source_receipts":{"show":show_receipt,"episodes":episode_receipt},
              "retained_fields":"Minimum metadata and coverage only; no summaries, artwork, video, users, or web extraction",
              **summary}
    for file,data in [("actual_audit.json",evidence),("episode_crosswalk.json",{
        "source_attribution":"TVmaze, https://www.tvmaze.com/shows/7222/the-joy-of-painting",
        "licence":LICENSE,"catalogue_source":"FiveThirtyEight CC BY 4.0",
        "episode_response_sha256":sha(er),"links":links})]:
        (args.output/file).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in evidence.items() if k not in ("by_season",)},ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
