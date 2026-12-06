#!/usr/bin/env python3
"""O1-only descriptive evidence; stdlib, no inferential reruns."""
import csv,itertools,json,hashlib,math,argparse
from pathlib import Path
HERE=Path(__file__).resolve().parent
EP=HERE.parents[2]
RAW="42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"
BASE="77af440ab8efb83ef2e7fe7957412589c985b298"
ZERO={"S09E10","S15E04","S26E10"}
AUTH={"GUEST","STEVE_ROSS","DIANE_ANDRE"}
SELECT=[("lagos","rios"),("rios","cascadas"),("montanas","lagos"),("arboles","mar"),("lagos","mar"),("cabin","winter"),("montanas","nieve"),("estructuras","sol")]
TRIPLES=[("cabin","winter","montanas"),("rios","cascadas","rocas"),("mar","nubes","rocas"),("lagos","rios","cascadas"),("montanas","nieve","arboles")]
RULES=[("TREES","TREE"),("MOUNTAINS","MOUNTAIN"),("SNOWY_MOUNTAIN","MOUNTAIN"),("SNOWY_MOUNTAIN","SNOW"),("WINTER","SNOW"),("CABIN","STRUCTURE"),("CIRRUS","CLOUDS"),("CUMULUS","CLOUDS"),("LAKES","LAKE")]
INPUTS=["data/elements-by-episode.csv","research/results/associations.csv","research/results/o1_results.json","research/visualization/associations/data/associations.json","research/visualization/atlas/data/atlas.json","research/execution_registry.json","human_feedback/HF-02/v02/checkpoint.json","DICCIONARIO.md","data/manifest.json","research/results/run_manifest.json"]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding="utf8"))
def csv_read(p):
    with p.open(newline="",encoding="utf8") as f:return list(csv.DictReader(f))
def check(x,msg):
    if not x:raise ValueError(msg)
def eq(a,b):return math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-12)
def table(rows,a,b):
    d={k:0 for k in ("n11","n10","n01","n00")}
    for r in rows:d[f"n{r['m'][a]}{r['m'][b]}"]+=1
    n=len(rows);na=d["n11"]+d["n10"];nb=d["n11"]+d["n01"];e=na*nb/n if n else None
    return dict(n=n,**d,na=na,nb=nb,expected=e,lift=d["n11"]/e if e else None,
                delta100=(d["n11"]-e)*100/n if n else None,support=d["n11"]/n if n else None)
def season_table(rows,a,b):
    out=[]
    for s in range(1,32):
        t=table([r for r in rows if r["season"]==s],a,b)
        out.append(dict(season=s,**t,informative=0<t["na"]<t["n"] and 0<t["nb"]<t["n"],delta=t["n11"]-t["expected"] if t["n"] else None))
    return out
def shared(defs,a,b):return sorted(set(defs[a])&set(defs[b]))
def hierarchy(defs,a,b):
    return [x+"→"+y for x,y in RULES if (x in defs[a] and y in defs[b]) or (x in defs[b] and y in defs[a])]
def loaded():
    gate=read(EP/INPUTS[5])
    check(gate["HF02"]=="PENDING" and gate["O2_future_activation"]=="BLOCKED_PENDING_HF02" and gate["audiovisual"]=="BLOCKED","gate")
    check(sha(EP/INPUTS[0])==RAW,"raw hash")
    hf=read(EP/INPUTS[6]);check(hf["decision_status"]=="PENDING" and hf["human_approval_ref"] is None,"HF decision")
    archived=read(EP/INPUTS[-1])["output_sha256"]
    for name in INPUTS[1:3]:check(sha(EP/name)==archived[Path(name).name],"archived hash "+name)
    hist=read(EP/INPUTS[3]); atlas=read(EP/INPUTS[4])
    check(hist["raw_sha256"]==atlas["datasetHash"]==RAW,"source")
    defs={f["key"]:f["columns"] for f in hist["families"]+hist["extra_labels"]}
    check(all(defs[k]==v["columns"] for k,v in atlas["familyDefinitions"].items()),"definitions")
    raw=csv_read(EP/INPUTS[0]); idx={e["id"]:e for e in atlas["episodes"]}
    check(len(raw)==len(idx)==403,"coverage")
    rows=[]
    for r in raw:
        check(len(r)==69 and all(v in {"0","1"} for k,v in r.items() if k not in {"EPISODE","TITLE"}),"binary")
        tags={k for k,v in r.items() if k not in {"EPISODE","TITLE",*AUTH} and v=="1"}
        a=idx[r["EPISODE"]];m={k:int(any(r[c]=="1" for c in cols)) for k,cols in defs.items()}
        check(tags==set(a["tags"]) and a["title"]==r["TITLE"].strip('"') and a["season"]==int(r["EPISODE"][1:3]),"atlas "+a["id"])
        check(set(a["families"])=={k for k in atlas["familyDefinitions"] if m[k]} and (a["author"]=="host")== (r["GUEST"]=="0"),"atlas family/author")
        rows.append(dict(id=a["id"],title=a["title"],season=a["season"],guest=r["GUEST"]=="1",zero=not tags,tags=tags,m=m))
    check(len({r["id"] for r in rows})==403 and {r["id"] for r in rows if not r["guest"] and r["zero"]}==ZERO,"IDs/zeros")
    host=[r for r in rows if not r["guest"]];complete=[r for r in host if not r["zero"]];guest=[r for r in rows if r["guest"]]
    check((len(host),len(complete),len(guest))==(381,378,22),"population")
    original=csv_read(EP/INPUTS[1])
    check(len(original)==len(hist["pairs"])==66,"66 pairs")
    for c,p in zip(original,hist["pairs"]):
        check((c["motif_a"],c["motif_b"])==(p["motif_a"],p["motif_b"]),"order")
        for k in ("n","n11","n10","n01","n00","expected_n11","lift","p_fisher_two_sided","q_bh_66"):check(math.isclose(float(c[k]),p[k],rel_tol=1e-12,abs_tol=0.),"archive "+k)
    check(all(hist["cabin_winter"][k]==v for k,v in read(EP/INPUTS[2])["BR-07"]["cabin_winter"].items()),"cabin")
    return defs,hist,host,complete,guest
def triad(rows,a,b,c):
    cnt={"".join(bits):0 for bits in itertools.product("01",repeat=3)}
    for r in rows:cnt["".join(str(r["m"][k]) for k in (a,b,c))]+=1
    n=len(rows);na,nb,nc=[sum(r["m"][k] for r in rows) for k in (a,b,c)]
    ab=cnt["110"]+cnt["111"];obs=cnt["111"];eab=ab*nc/n
    return dict(n=n,na=na,nb=nb,nc=nc,n_ab=ab,independent=na*nb*nc/n**2,pair_expected=eab,
                delta100=(obs-eab)*100/n,p_c=nc/n,p_c_given_ab=obs/ab if ab else None,**{"n"+k:v for k,v in cnt.items()})
def audit_pr20(host,defs,pairs):
    snap=read(HERE/"pr20_audit_input.json")
    check(snap["status"]=="OPEN_DRAFT_UNMERGED" and len(snap["pairs"])==91,"draft")
    alias={"cabana":"cabin","invierno":"winter"};audit=[];eligible=candidates=0
    for p in snap["pairs"]:
        a,b=[alias.get(p[k],p[k]) for k in ("a","b")];t=table(host,a,b)
        for k,l in (("both","n11"),("only_a","n10"),("only_b","n01"),("neither","n00"),("a_count","na"),("b_count","nb")):check(p[k]==t[l],f"PR20 {a}/{b} {k}")
        e=sum(s["expected"] for s in season_table(host,a,b))
        check(eq(p["global_expected"],t["expected"]) and eq(p["season_expected"],e),"PR20 expected")
        check(p["codebook_overlap"]==bool(shared(defs,a,b) or hierarchy(defs,a,b)),"PR20 dependency")
        eligible+=p["p"] is not None;candidates+=p["candidate"]
        if (a,b) in pairs:audit.append(dict(id=a+"--"+b,season_expected=p["season_expected"],delta100=p["delta_per_100"],interval_lo=p["interval"][0],interval_hi=p["interval"][1],holm_draft=p["holm"],informative_seasons=p["informative_seasons"],leave_one_sign=p["leave_one_sign"],candidate_draft=p["candidate"]))
    check((eligible,candidates,len(audit))==(88,22,67),"draft counts")
    return dict(head_sha=snap["head_sha"],guide_blob_sha=snap["guide_blob_sha"],guide_url=snap["guide_url"],pairs_checked=91,counts_and_expected_matched=91,main_pairs_matched=67,eligible_draft=eligible,candidates_draft=candidates,scope="Only 381 embedded; 378 not independently audited. No p/CI recalculation or promotion.",matched_pairs=audit)
def compute():
    defs,hist,host,complete,guest=loaded();pairs=[];seasons=[];cases=[]
    for p in hist["pairs"]+[hist["cabin_winter"]]:
        a,b=p["motif_a"],p["motif_b"];key=a+"--"+b;t=table(host,a,b);s=season_table(host,a,b);e=sum(x["expected"] for x in s)
        check(all(t[k]==p[k] for k in ("n","n11","n10","n01","n00")) and eq(t["expected"],p["expected_n11"]) and eq(t["lift"],p["lift"]),"O1 "+key)
        alt=table(complete,a,b);g=table(guest,a,b);mech=bool(shared(defs,a,b) or hierarchy(defs,a,b));sig=p["q_bh_66"] if p["q_bh_66"] is not None else p["p_fisher_two_sided"]
        cand=not mech and abs(t["delta100"])>=2 and max(t["n11"],t["expected"])>=10 and sig<.05
        decision="CODEBOOK" if mech else "REVIEW_CANDIDATE" if cand else "NO_SIGNAL" if sig>=.05 else "SMALL_OR_SCARCE"
        pairs.append(dict(id=key,a=a,b=b,**t,q_bh66=p["q_bh_66"],p_fisher=p["p_fisher_two_sided"],shared=";".join(shared(defs,a,b)),hierarchy=";".join(hierarchy(defs,a,b)),season_expected=e,season_delta100=(t["n11"]-e)*100/t["n"],season_positive=sum(x["informative"] and x["delta"]>1e-10 for x in s),season_negative=sum(x["informative"] and x["delta"]<-1e-10 for x in s),season_tie=sum(x["informative"] and abs(x["delta"])<=1e-10 for x in s),season_informative=sum(x["informative"] for x in s),season_both=sum(x["n11"]>0 for x in s),n378=alt["n"],n11_378=alt["n11"],expected_378=alt["expected"],lift_378=alt["lift"],delta100_378=alt["delta100"],n11_guest=g["n11"],na_guest=g["na"],nb_guest=g["nb"],n_guest=g["n"],decision=decision))
        seasons.extend(dict(pair=key,**x) for x in s)
        if (a,b) in SELECT:cases.extend(dict(pair=key,cell=f"{r['m'][a]}{r['m'][b]}",episode=r["id"],title=r["title"],zero_record=r["zero"]) for r in host)
    ont=[]
    for a,b in RULES:
        pos=[r for r in host if a in r["tags"]];v=[r["id"] for r in pos if b not in r["tags"]]
        ont.append(dict(child=a,parent=b,child_n=len(pos),both_n=len(pos)-len(v),violations_n=len(v),violation_ids=";".join(v)))
    overlap=[r for r in host if r["m"]["montanas"] and r["m"]["nieve"]];snowy=sum("SNOWY_MOUNTAIN" in r["tags"] for r in overlap)
    tr=[]
    for a,b,c in TRIPLES:
        t=triad(host,a,b,c);alt=triad(complete,a,b,c);mech=any(shared(defs,x,y) or hierarchy(defs,x,y) for x,y in itertools.combinations((a,b,c),2))
        keep=not mech and t["n111"]>=10 and t["pair_expected"]>=5 and abs(t["delta100"])>=2 and t["delta100"]*alt["delta100"]>0
        tr.append(dict(a=a,b=b,c=c,**t,n111_378=alt["n111"],delta100_378=alt["delta100"],decision="CODEBOOK" if mech else "REVIEW_CANDIDATE" if keep else "SMALL_OR_SCARCE",example_ids=";".join(r["id"] for r in host if all(r["m"][k] for k in (a,b,c)))))
    return dict(base=BASE,gates={"HF02":"PENDING","O2":"BLOCKED_PENDING_HF02","O3":"CONDITIONAL","audiovisual":"BLOCKED"},defs=defs,populations=[381,378,22],pairs=pairs,seasons=seasons,cases=cases,ontology=ont,triples=tr,overlap=dict(both=len(overlap),shared_flag=snowy,without_shared_flag=len(overlap)-snowy),cabin_archive=hist["cabin_winter"],audit_pr20=audit_pr20(host,defs,{(p["a"],p["b"]) for p in pairs}))
def write_csv(path,rows):
    with path.open("w",encoding="utf8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
def write_json(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,allow_nan=False,indent=2)+"\n",encoding="utf8")
def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,default=HERE);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);d=compute()
    for name in ("pairs","seasons","cases","ontology","triples"):write_csv(a.out/(name+".csv"),d[name])
    write_json(a.out/"audit_report.json",d["audit_pr20"])
    print("67 pairs, 2077 season cells, 5 O1 triads; no inferential reruns.",d["overlap"])
    for x in d["pairs"]:
        if (x["a"],x["b"]) in SELECT:print(x["id"],x["n11"],round(x["expected"],2),round(x["season_expected"],2),x["season_positive"],x["season_negative"],x["season_tie"],x["season_informative"],x["decision"])
    for x in d["triples"]:print(x["a"],x["b"],x["c"],x["n111"],round(x["independent"],2),round(x["pair_expected"],2),round(x["delta100"],2),x["decision"])
if __name__=="__main__":main()
