#!/usr/bin/env python3
"""BR-09 scoped O2; local controlled research; never modifies repo or reader.
Accepts explicitly pinned sources. Reuses PR20's fixed fitting functions only.
"""
from __future__ import annotations
import argparse
import ast
import csv
import hashlib
import itertools
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
import sys
from statistics import median
import numpy as np
import scipy
import sklearn
from scipy.cluster.hierarchy import cut_tree, linkage
from scipy.spatial.distance import pdist, squareform
from scipy.special import logsumexp
from sklearn.cluster import DBSCAN
from sklearn.metrics import adjusted_rand_score, silhouette_score
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from audit_pr20 import audit, parse_payload, sha, require, ZERO, FIXED
from diagnose_pr20 import unpack
from comparison_contract import compare

DATA_SHA="42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"
RUN_SHA="8dadb05dafbc2fd4a2ebdcc47270af9d2cde2e94b3ab1d5d17ebed2a34cd174e"
METHODS=list(FIXED)
REPS=("familias","etiquetas")
AUTHOR={"GUEST","STEVE_ROSS","DIANE_ANDRE"}
SEED=20261129
B_NULL=199
B_DROP=20
MIN_CORE=20

def check_decision():
    d=json.loads((HERE/"DECISION.json").read_text())
    require(d["decision_id"]=="BR09-HF02-LOCAL-2026-11-29" and d["question_id"]=="BR-09" and d["scope"].startswith("O2_ACTIVATION_REVIEWED_BR09_ONLY:"),"scoped execution decision required")

def rng(key):
    return np.random.default_rng(int.from_bytes(hashlib.sha256(f"{SEED}:{key}".encode()).digest()[:8],"little"))

def load_defs(source):
    # Recover exact historical dictionary and function definitions without
    # running unrelated source top-level statements or analysis.
    require(sha(source/"run.py")==RUN_SHA,"dictionary source hash")
    tree=ast.parse((source/"run.py").read_text())
    families=next(ast.literal_eval(t.value) for t in tree.body if isinstance(t,ast.Assign) and any(isinstance(x,ast.Name) and x.id=="FEATURES" for x in t.targets))
    tree=ast.parse((source/"pr20_run.py").read_text())
    rules=next(ast.literal_eval(t.value) for t in tree.body if isinstance(t,ast.Assign) and any(isinstance(x,ast.Name) and x.id=="RULES" for x in t.targets))
    names={"jaccard","compare_restarts","medoids","bernoulli","clustering_score","fit_group"}
    fns=[t for t in tree.body if isinstance(t,ast.FunctionDef) and t.name in names]
    require({t.name for t in fns}==names,"historical functions not found")
    env=dict(np=np,itertools=itertools,adjusted_rand_score=adjusted_rand_score,
             squareform=squareform,pdist=pdist,logsumexp=logsumexp,DBSCAN=DBSCAN,
             linkage=linkage,cut_tree=cut_tree,silhouette_score=silhouette_score)
    exec(compile(ast.Module(body=fns,type_ignores=[]),"pinned_pr20_functions","exec"),env)
    return families,rules,env

def load_data(source):
    require(sha(source/"data.csv")==DATA_SHA,"snapshot hash")
    with (source/"data.csv").open(encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        fields=reader.fieldnames
        rows=list(reader)
    require(len(rows)==403 and len(fields)==69 and fields[:2]==["EPISODE","TITLE"],"snapshot grain")
    require(len({r["EPISODE"] for r in rows})==403 and all(r[k] in ("0","1") for r in rows for k in fields[2:]),"ID/binary validation")
    hosts=sorted([r for r in rows if r["GUEST"]=="0"],key=lambda r:r["EPISODE"])
    require(len(hosts)==381 and {r["EPISODE"] for r in hosts if all(r[k]=="0" for k in fields[2:])}==ZERO,"host/zero check")
    tags=[k for k in fields[2:] if k not in AUTHOR]
    raw=np.array([[int(r[k]) for k in tags] for r in hosts],dtype=np.int64)
    ids=np.array([r["EPISODE"] for r in hosts])
    season=np.array([int(k[1:3]) for k in ids])
    return hosts,ids,season,tags,raw

def freeze_columns(raw,tags):
    keep=[]; omitted={}
    for j,k in enumerate(tags):
        col=raw[:,j]
        dupe=next((i for i in keep if np.array_equal(col,raw[:,i])),None)
        if col.min()==col.max(): omitted[k]=f"constant:{col[0]}"
        elif dupe is not None: omitted[k]=f"duplicate:{tags[dupe]}"
        else: keep.append(j)
    require(len(keep)==60,"retained tag count")
    return keep,omitted

def raw_blocks(tags,families,rules,omitted):
    # Include same-family parents/subtypes AND exact duplicates: each connected
    # group moves jointly. R1 and R2 derive from one permuted raw matrix.
    groups=[{i} for i in range(len(tags))]
    edges=list(rules)+[(t,"FRAMED") for t in tags if t.endswith("_FRAME") or t=="WOOD_FRAMED"]
    edges += [(a,b) for cols in families.values() for a,b in itertools.combinations(cols,2)]
    edges += [(a,v.split(":",1)[1]) for a,v in omitted.items() if v.startswith("duplicate:")]
    for a,b in edges:
        if a not in tags or b not in tags: continue
        i,j=tags.index(a),tags.index(b)
        left=next(g for g in groups if i in g); right=next(g for g in groups if j in g)
        if left is not right: left.update(right); groups.remove(right)
    return [sorted(g) for g in groups]

def represent(raw, tags, families, keep):
    return {"familias":np.column_stack([raw[:,[tags.index(t) for t in cols]].any(axis=1) for cols in families.values()]).astype(np.int64),
            "etiquetas":raw[:,keep]}

def permute(raw,season,blocks,random):
    out=raw.copy()
    for s in np.unique(season):
        idx=np.flatnonzero(season==s)
        for cols in blocks:
            out[np.ix_(idx,cols)]=raw[np.ix_(random.permutation(idx),cols)]
    return out

def dropout(raw,blocks,random):
    out=raw.copy()
    for cols in blocks:
        rows=np.flatnonzero((raw[:,cols].any(axis=1)) & (random.random(len(raw))<.05))
        out[np.ix_(rows,cols)]=0
    return out

def fit_all(raw,ids,tags,families,keep,env,key,details=False):
    cells={}; stats={}
    for rep,x in represent(raw,tags,families,keep).items():
        d=env["jaccard"](x)
        for method,param in FIXED.items():
            k=f"{rep}:{method}"
            param=tuple(param) if isinstance(param,list) else param
            try:
                labels,extra=env["fit_group"](x,d,method,param,rng(key+":"+k),8)
                valid=bool(extra.get("converged",True))
                cells[k]=dict(zip(ids.tolist(),labels.astype(int).tolist()))
                row={"valid":valid,"sizes":sorted(Counter(int(v) for v in labels if v>=0).values(),reverse=True),"noise":int((labels<0).sum())}
                if details: row.update(env["clustering_score"](d,labels))
                row.update({a:extra[a] for a in ("objective","initialization_ari","bic","log_likelihood","converged","iterations") if a in extra})
                if "confidence" in extra and details: row["pmax_median"]=float(np.median(extra["confidence"]))
                stats[k]=row
            except (ValueError,IndexError,FloatingPointError) as e:
                # Keep the failure, not fabricated memberships.
                cells[k]={eid:-1 for eid in ids.tolist()}
                stats[k]={"valid":False,"error":str(e),"sizes":[],"noise":len(ids)}
    return cells,stats

def partition_cores(cells):
    universe=sorted(set.intersection(*(set(v) for v in cells.values())))
    supported=[eid for eid in universe if all(m[eid]>=0 for m in cells.values())]
    groups=defaultdict(list)
    for e in supported: groups[tuple(m[e] for m in cells.values())].append(e)
    groups=sorted(groups.values(),key=lambda g:(-len(g),g[0]))
    return universe,supported,groups

def core_stat(cells):
    universe,supported,groups=partition_cores(cells)
    n=len(universe);pairs=math.comb(n,2)
    cnt=sum(len(g) for g in groups if len(g)>=MIN_CORE)
    together=sum(math.comb(len(g),2) for g in groups)
    return {"n":n,"assigned":len(supported),"n_cores":len(groups),"sizes":[len(g) for g in groups],
            "large_n":cnt,"T":cnt/n,"same_pairs":together,"pair_rate":together/pairs if pairs else None}

def compare_cores(cells,historical):
    universe,supported,groups=partition_cores(cells)
    all_ids=set(universe);assigned=set(supported);grp=[set(g) for g in groups]
    out=[]
    for i,core in enumerate(historical):
        ref=set(core)&all_ids
        nc=len(ref);den=math.comb(nc,2)
        pairs=sum(math.comb(len(g & ref),2) for g in grp)
        out.append({"core":i+1,"retained":nc,"assigned":len(ref & assigned),"pair_den":den,"pair_same":pairs,
                    "survival":pairs/den if den else None,
                    "best_jaccard":max((len(g&ref)/len(g|ref) for g in grp if g|ref),default=0.)})
    return out

def valid(stats):
    return all(v["valid"] for v in stats.values())

def median_valid(rows):
    a=[v for v in rows if v is not None]
    return (median(a) if a else None,len(a))

def fronteras(cells,historical,rows,families):
    universe,_,_=partition_cores(cells)
    used=set().union(*(set(g) for g in historical))
    candidates=[]
    for eid in universe:
        if eid in used: continue
        scores=[]
        for j,core in enumerate(historical):
            den=0; matches=0; total=len(core)*len(cells)
            for m in cells.values():
                for e in core:
                    if m.get(eid,-1)>=0 and m.get(e,-1)>=0:
                        den+=1; matches+=m[eid]==m[e]
            scores.append({"core":j+1,"affinity":matches/den if den else 0.,"support":den/total,"den":den})
        ranks=sorted(scores,key=lambda s:(-s["affinity"],s["core"]))
        if ranks[0]["affinity"]>=.5 and min(ranks[0]["support"],ranks[1]["support"])>=.8:
            candidates.append({"id":eid,"title":rows[eid]["TITLE"].strip('"'),
                               "motifs":[k for k,cols in families.items() if any(rows[eid][c]=="1" for c in cols)],
                               "best":ranks[0],"second":ranks[1],"gap":ranks[0]["affinity"]-ranks[1]["affinity"]})
    return sorted(candidates,key=lambda x:(x["gap"],-x["best"]["affinity"],x["id"]))[:5]

def main(source,out):
    check_decision()
    audit(source)
    payload=parse_payload((source/"pr20_guide.html").read_text())
    _,old,_,scores=unpack(payload)
    old20={f"{s}:{m}":a for s,mm in old.items() for m,a in mm.items()}
    _,_,historic=partition_cores(old20)
    historic=[g for g in historic if len(g)>=MIN_CORE]
    families,rules,env=load_defs(source)
    rows,ids,season,tags,raw=load_data(source)
    by_id={r["EPISODE"]:r for r in rows}
    keep,omitted=freeze_columns(raw,tags)
    require([tags[i] for i in keep]==payload["pca"]["etiquetas_centrado_381"]["variables"],"frozen representation differs")
    blocks=raw_blocks(tags,families,rules,omitted)
    clean=np.array([e not in ZERO for e in ids])
    x=raw[clean]; eids=ids[clean]; seasons=season[clean]
    common={}; baseline_metrics={}; comparison={}
    for n,a,e in [(381,raw,ids),(378,x,eids)]:
        c,stats=fit_all(a,e,tags,families,keep,env,f"baseline-{n}",True)
        for key,m in c.items():
            rep,method=key.split(":")
            full=f"{rep}_{n}:{method}"; common[full]=m
            v=compare(old[f"{rep}_{n}"][method],m)
            comparison[full]={"ari":v["assigned_ari"],"n_both":v["assigned_both"],"noise_disagreement":v["noise_disagreement"]}
            baseline_metrics[full]=stats[key]
    clean_cells={k:v for k,v in common.items() if "_378:" in k}
    base=core_stat(clean_cells); strict=core_stat(common)
    reference=compare_cores(common,historic)
    clean_valid=valid({k:v for k,v in baseline_metrics.items() if "_378:" in k})
    print(f"baseline done, 20 cells valid={valid(baseline_metrics)}, clean={clean_valid}",flush=True)
    nulls=[]
    for b in range(B_NULL):
        perm=permute(x,seasons,blocks,rng(f"null-data-{b}"))
        # Independent check, per season and column. Linked row vectors permute
        # together; families defined from same permuted source.
        for s in np.unique(seasons):
            q=seasons==s; require(np.array_equal(x[q].sum(axis=0),perm[q].sum(axis=0)),"null margins changed")
        c,stats=fit_all(perm,eids,tags,families,keep,env,f"null-fit-{b}")
        nulls.append({"replicate":b,"valid":valid(stats),"invalid":[k for k,v in stats.items() if not v["valid"]],**core_stat(c)})
        if (b+1)%20==0: print(f"null {b+1}/{B_NULL}",flush=True)
    temporal=[]
    for b,sblock in enumerate(np.array_split(np.unique(seasons),6)):
        mask=~np.isin(seasons,sblock)
        c,stats=fit_all(x[mask],eids[mask],tags,families,keep,env,f"temporal-{b}")
        temporal.append({"replicate":b,"omitted_seasons":sblock.tolist(),"valid":valid(stats),"invalid":[k for k,v in stats.items() if not v["valid"]],**core_stat(c),"survival":compare_cores(c,historic)})
    perturb=[]
    for b in range(B_DROP):
        test=dropout(x,blocks,rng(f"drop-data-{b}"))
        c,stats=fit_all(test,eids,tags,families,keep,env,f"drop-fit-{b}")
        perturb.append({"replicate":b,"valid":valid(stats),"invalid":[k for k,v in stats.items() if not v["valid"]],"positive_removed":float((x.sum()-test.sum())/x.sum()),"zero_rows":int((test.sum(axis=1)==0).sum()),**core_stat(c),"survival":compare_cores(c,historic)})
    profiles=[]
    for i,g in enumerate(historic):
        rep=[by_id[e] for e in g]
        motifs={name:sum(any(r[k]=="1" for k in cols) for r in rep)/len(g) for name,cols in families.items()}
        background={name:sum(any(by_id[e][k]=="1" for k in cols) for e in eids)/len(eids) for name,cols in families.items()}
        a,na=median_valid([r["survival"][i]["survival"] for r in temporal if r["valid"]])
        b,nb=median_valid([r["survival"][i]["survival"] for r in perturb if r["valid"]])
        ref=reference[i]["survival"]
        passes=valid(baseline_metrics) and na>=5 and nb>=18 and ref>=.7 and a>=.7 and b>=.7
        pc1=[scores["familias_centrado_378"][e][0] for e in g]
        profiles.append({"core":i+1,"size":len(g),"ids":g,"motifs":motifs,"baseline_prevalences":background,
                         "examples":[{"id":e,"title":by_id[e]["TITLE"].strip('"')} for e in g[:3]],
                         "refit_survival":ref,"temporal_median":a,"temporal_valid":na,"dropout_median":b,"dropout_valid":nb,
                         "criterion_pass":bool(passes),"pc1_archive":{"min":min(pc1),"median":median(pc1),"max":max(pc1)}})
    usable=[r for r in nulls if r["valid"]]
    exceed=sum(r["T"]>=base["T"] for r in usable)
    result={"status":"EXECUTED_SCOPED_O2_PRIVATE_REVIEW_NOT_SCIENTIFIC_APPROVAL","source_sha":DATA_SHA,
       "seed":SEED,"versions":{"python":sys.version.split()[0],"numpy":np.__version__,"scipy":scipy.__version__,"sklearn":sklearn.__version__},
       "population":{"catalogue":403,"host":381,"eligible":378,"zero":sorted(ZERO)},
       "dictionary":{"families":families,"retained":[tags[i] for i in keep],"omitted":omitted,"null_blocks":[[tags[i] for i in block] for block in blocks]},
       "baseline_378":base,"baseline_20_cells":strict,"baseline_valid":valid(baseline_metrics),"primary_valid":clean_valid,
       "baseline_metrics":baseline_metrics,"archive_comparison":comparison,"historical_cores":profiles,"reference_survival":reference,
       "nulls":nulls,"null_summary":{"n":len(nulls),"valid":len(usable),"exceedances":exceed,
         "p":(1+exceed)/(len(usable)+1) if clean_valid and len(usable)==B_NULL else None,
         "T_quantiles":np.quantile([r["T"] for r in usable],[.05,.5,.95]).tolist() if usable else None},
       "temporal":temporal,"dropout":perturb,"frontiers":fronteras(common,historic,by_id,families),
       "new_model_fits":20+10*(len(nulls)+len(temporal)+len(perturb)),"publication":"WITHHELD_PENDING_HF02_GLOBAL_REVIEW"}
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
    print("complete",out,flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args()
    if HERE in a.out.resolve().parents: raise SystemExit("Write results to private output, not tracked study directory")
    with threadpool_limits(limits=1):
        main(a.source,a.out)
