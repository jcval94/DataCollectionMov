"""Offline visual adapter for reviewed PCA evidence; does not fit a model."""
import argparse
import csv
import hashlib
import json
import math
import re
from pathlib import Path

MODULE = Path(__file__).resolve().parent
RESEARCH = MODULE.parents[1]
ZERO_IDS = {"S09E10", "S15E04", "S26E10"}
FORBIDDEN = {"EPISODE","TITLE","GUEST","STEVE_ROSS","DIANE_ANDRE"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(x):
    return type(x) in (int,float) and math.isfinite(x)


def text(x):
    return isinstance(x,str) and bool(x.strip())


def close(x,y):
    return math.isclose(x,y,abs_tol=1e-5,rel_tol=1e-5)


def validate_bundle(b, *, fixture=False, preview=False):
    require(not (fixture and preview),"Fixture and preview are distinct modes")
    expected = "TEST_FIXTURE" if fixture else "MEASURED_PENDING_REVIEW" if preview else "MEASURED_REVIEWED"
    require(b.get("status") == expected,"Only reviewed evidence, explicit review preview or isolated fixtures")
    if preview:
        require(b.get("approval_ref") == "PENDING","Preview cannot carry a review approval")
        require(all(c.get("interpretation_status") != "REVIEWED_INTERPRETABLE"
                    for v in b["variants"] for c in v["components"]),"Preview cannot assert reviewed interpretation")
    require(b.get("method")=="PCA","PCA variance cannot be mixed with MCA inertia")
    require(re.fullmatch("[0-9a-f]{40}",b["source_commit"]) and re.fullmatch("[0-9a-f]{64}",b["dataset_hash"]),"Invalid source hashes")
    require(all(text(b.get(k)) for k in ("approval_ref","evidence_ref","code_ref","licence")),"Provenance required")
    variants=b["variants"]; lookup={v["id"]:v for v in variants}
    require(variants and len(lookup)==len(variants) and b["reference_id"] in lookup,"Unique variants and reference required")
    for v in variants:
        validate_variant(v, fixture)
    ref=lookup[b["reference_id"]]
    if not fixture:
        require((ref["representation"],ref["scaling"],ref["n"])==("labels","centered",381),"Reference is centered labels, 381 host episodes")
    seen=set()
    for c in b.get("comparisons",[]):
        vid=c["variant_id"]
        require(vid in lookup and vid!=b["reference_id"] and vid not in seen,"Invalid comparison variant")
        seen.add(vid)
        var=lookup[vid]; a={r["episode_id"]:r for r in ref["scores"]}; d={r["episode_id"]:r for r in var["scores"]}
        common=sorted(a.keys() & d.keys())
        require(c["common_n"]==len(common) and len(common)>1,"Comparison n mismatch")
        require(text(c["method"]) and text(c["limitation"]),"Matching method and limitation required")
        for m in c.get("matches",[]):
            require(m["reference_pc"] in {p["id"] for p in ref["components"]},"Unknown reference PC")
            require(m["variant_pc"] in {p["id"] for p in var["components"]},"Unknown variant PC")
            require(m["orientation"] in (-1,1) and isinstance(m["identified"],bool),"Orientation and identification required")
            x=[a[k]["scores"][m["reference_pc"]] for k in common]; y=[m["orientation"]*d[k]["scores"][m["variant_pc"]] for k in common]
            x=[z-sum(x)/len(x) for z in x]; y=[z-sum(y)/len(y) for z in y]
            den=math.sqrt(sum(z*z for z in x)*sum(z*z for z in y))
            require(den>0 and number(m["score_correlation"]) and -1<=m["score_correlation"]<=1 and close(sum(i*j for i,j in zip(x,y))/den,m["score_correlation"]),"Matched correlation inconsistent")
        for s in c.get("subspaces",[]):
            require(set(s["reference_pcs"])<={p["id"] for p in ref["components"]} and set(s["variant_pcs"])<={p["id"] for p in var["components"]},"Invalid subspace PC")
            require(len(s["angles_deg"])==min(len(s["reference_pcs"]),len(s["variant_pcs"]))>0 and all(number(x) and 0<=x<=90 for x in s["angles_deg"]) and text(s["geometry"]),"Invalid subspace angles or geometry")
    return b


def validate_variant(v,fixture):
    require(all(text(v.get(k)) for k in ("id","label","population","period","transformation","redundancies","sign_rule")),"Variant metadata missing")
    require(v["representation"] in ("labels","families") and v["scaling"] in ("centered","standardized"),"Unknown representation or scale")
    require(isinstance(v["excluded_variables"],list) and all(text(x) for x in v["excluded_variables"]),"Declare exclusions")
    variables=v["variables"]; names=[x["id"] for x in variables]; comps=v["components"]; rows=v["scores"]; n=v["n"]
    require(names and len(set(names))==len(names) and not FORBIDDEN.intersection(names) and len(names)<=(64 if v["representation"]=="labels" else 12),"Invalid motif variables")
    require(type(n) is int and n==len(rows)>=2,"Score denominator mismatch")
    require(len(comps)==min(len(names),n-1),"Complete spectrum required")
    require(all(text(x["definition"]) and number(x["prevalence"]) and 0<x["prevalence"]<1 for x in variables),"Definition and nonconstant prevalence required")
    require(number(v["total_variance"]) and v["total_variance"]>0,"Invalid total variance")
    dirs=[]; eigen=[]
    for i,c in enumerate(comps,1):
        require(c["id"]==f"PC{i}" and number(c["eigenvalue"]) and c["eigenvalue"]>=0,"Invalid component or eigenvalue")
        require(number(c["variance_ratio"]) and close(c["variance_ratio"],c["eigenvalue"]/v["total_variance"]),"Explained variance inconsistent")
        require(set(c["weights"])==set(names) and all(number(w) for w in c["weights"].values()),"All weights required")
        w=[c["weights"][k] for k in names]
        require(close(sum(z*z for z in w),1),"Direction not unit norm")
        require(all(close(sum(a*b for a,b in zip(w,d)),0) for d in dirs),"Directions not orthogonal")
        dirs.append(w); eigen.append(c["eigenvalue"])
        status=c["interpretation_status"]
        require(status in ("PENDING","UNSTABLE","REVIEWED_INTERPRETABLE"),"Invalid interpretation state")
        if status=="REVIEWED_INTERPRETABLE":
            require(all(text(c.get(k)) for k in ("interpretation","rival","stability_note")) and c.get("stability"),"Reviewed meaning requires stability and rival")
        else:
            require(not c.get("interpretation"),"Do not name a pending or unstable axis")
        if c.get("parallel_q95") is not None:
            require(number(c["parallel_q95"]) and 0<=c["parallel_q95"]<=1 and text(v.get("parallel_method")),"Document parallel null")
        if c.get("stability") is not None:
            s=c["stability"]
            require(text(s["method"]) and type(s["resamples"]) is int and s["resamples"]>0 and all(number(s[k]) for k in ("low","median","high")) and 0<=s["low"]<=s["median"]<=s["high"]<=1,"Invalid stability")
    require(close(sum(eigen),v["total_variance"]) and all(a+1e-5>=b for a,b in zip(eigen,eigen[1:])),"Invalid spectrum order or sum")
    ids=[r["episode_id"] for r in rows]; pcs={c["id"] for c in comps}
    require(len(set(ids))==n,"Duplicate episode ID")
    for r in rows:
        require(text(r["episode_id"]) and text(r["title"]) and type(r["season"]) is int,"Missing observation metadata")
        require(set(r["scores"])==pcs and all(number(x) for x in r["scores"].values()),"Invalid scores")
        require(set(r["motifs"])<=set(names) and len(set(r["motifs"]))==len(r["motifs"]),"Invalid motifs")
        require(type(r["label_count"]) is int and 0<=r["label_count"]<=64 and type(r["zero_record"]) is bool and r["zero_record"]==(r["label_count"]==0),"Invalid label count/zero flag")
        require(not r.get("image_url"),"No painting images allowed")
        if v["representation"]=="labels": require(len(r["motifs"])<=r["label_count"],"Count below positives")
        for m in r.get("memberships",[]): require(m.get("status")=="MEASURED_REVIEWED" and all(text(m.get(k)) for k in ("method","group","evidence_ref")),"Only reviewed memberships")
        if not fixture:
            match=re.fullmatch(r"S(\d\d)E(\d\d)",r["episode_id"])
            require(match and int(match[1])==r["season"] and 1<=r["season"]<=31 and 1<=int(match[2])<=13,"Invalid episode ID")
    if not fixture:
        require(n in (381,378) and {r["episode_id"] for r in rows if r["zero_record"]}==(ZERO_IDS if n==381 else set()),"Invalid population/zero sensitivity")
    for var in variables:
        require(close(var["prevalence"],sum(var["id"] in r["motifs"] for r in rows)/n),"Prevalence inconsistent")
    vectors=[]
    for c in comps:
        vals=[]
        for r in rows:
            score=0
            for var in variables:
                p=var["prevalence"]; z=int(var["id"] in r["motifs"])-p
                if v["scaling"]=="standardized": z/=math.sqrt(p*(1-p))
                score+=z*c["weights"][var["id"]]
            require(close(score,r["scores"][c["id"]]),"Score inconsistent with direction/scaling")
            vals.append(score)
        require(close(sum(x*x for x in vals)/(n-1),c["eigenvalue"]),"Score variance mismatch")
        require(all(close(sum(a*b for a,b in zip(vals,w))/(n-1),0) for w in vectors),"Score covariance not diagonal")
        vectors.append(vals)


def load_reviewed(path):
    registry=json.loads((RESEARCH/"execution_registry.json").read_text())
    entry=registry["executions"]["BR-09"]
    require(registry.get("HF02")=="APPROVED" and registry.get("O2_future_activation")!="BLOCKED_PENDING_HF02" and entry.get("pca_status")=="EXECUTED_REVIEWED" and text(entry.get("pca_approval_ref")),"PCA PLAN_ONLY: recorded HF02 approval and reviewed PCA required")
    raw=path.read_bytes(); b=validate_bundle(json.loads(raw))
    require(b["approval_ref"]==entry["pca_approval_ref"] and hashlib.sha256(raw).hexdigest()==entry.get("pca_bundle_sha256"),"Approval or bundle hash mismatch")
    audit=json.loads((RESEARCH/"evidence/data_audit.json").read_text())
    require(b["dataset_hash"]==audit["sha256"],"Audited dataset hash mismatch")
    with (RESEARCH/"evidence/episode_audit.csv").open(newline="") as f:
        roster={r["episode"]:r for r in csv.DictReader(f) if r["guest"]=="0"}
    for v in b["variants"]:
        expected=set(roster)-(ZERO_IDS if v["n"]==378 else set())
        require({r["episode_id"] for r in v["scores"]}==expected,"Audited host roster mismatch")
        for r in v["scores"]:
            a=roster[r["episode_id"]]; marks=int(a["positive_marks"])-sum(int(a[k]) for k in ("guest","steve_ross","diane_andre"))
            require(r["title"]==a["title"] and r["label_count"]==marks,"Audit title or count mismatch")
    return b


def render(bundle=None, *, preview=False):
    if bundle is not None:
        require((bundle.get("status")=="MEASURED_PENDING_REVIEW")==preview,
                "Pending evidence requires explicit preview mode")
    payload=json.dumps(bundle,ensure_ascii=False,allow_nan=False).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    return (MODULE/"template.html").read_text().replace("/*__CSS__*/",(MODULE/"style.css").read_text()).replace("/*__JS__*/",(MODULE/"viewer.js").read_text()).replace("__PAYLOAD__",payload)


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--bundle",type=Path); p.add_argument("--output",type=Path,default=MODULE/"index.html")
    args=p.parse_args(); args.output.write_text(render(load_reviewed(args.bundle) if args.bundle else None),encoding="utf-8")


if __name__=="__main__": main()
