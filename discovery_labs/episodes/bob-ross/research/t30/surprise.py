"""Frozen T30 contrast. CPU only and deterministic. No learning target or paid APIs."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr, rankdata

ROOT=Path(__file__).resolve().parents[2]
METHODS=("independent","tree","jaccard5","count")
ZERO={"S09E10","S15E04","S26E10"}
SEED=20261222


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def fit(train):
    n,p=train.shape
    positive=train.sum(0)
    marginal=(positive+.5)/(n+1)
    joint=train.T@train
    # Coherent pairwise categorical smoothing.
    cells=np.stack([n-positive[:,None]-positive[None,:]+joint,
                    positive[None,:]-joint, positive[:,None]-joint, joint],axis=-1)+.5
    prob=cells/(n+2)
    marg_i=prob[...,0]+prob[...,1]
    marg_j=prob[...,0]+prob[...,2]
    product=np.stack([marg_i*marg_j,marg_i*(1-marg_j),(1-marg_i)*marg_j,(1-marg_i)*(1-marg_j)],axis=-1)
    mi=(prob*np.log(prob/product)).sum(-1)
    np.fill_diagonal(mi,-np.inf)
    # Prim: max MI tree, fixed root 0, row-major tie rule.
    chosen=np.zeros(p,dtype=bool);chosen[0]=True
    parent=np.full(p,-1,int)
    for _ in range(p-1):
        i,j=np.unravel_index(np.argmax(np.where(chosen[:,None]&~chosen[None,:],mi,-np.inf)),mi.shape)
        parent[j]=i;chosen[j]=True
    child=np.arange(1,p);par=parent[child]
    cond1=(joint[par,child]+.5)/(positive[par]+1)
    cond0=(positive[child]-joint[par,child]+.5)/(n-positive[par]+1)
    count=(np.bincount(train.sum(1).astype(int),minlength=p+1)+.5)/(n+(p+1)*.5)
    return marginal,par,cond0,cond1,count


def scores(train,query,params=None,neighbor=True):
    m,par,c0,c1,count=fit(train) if params is None else params
    independent=-(query*np.log(m)+(1-query)*np.log1p(-m)).sum(1)
    c=np.where(query[:,par]>0,c1,c0)
    tree=-(query[:,0]*np.log(m[0])+(1-query[:,0])*np.log1p(-m[0]))-(query[:,1:]*np.log(c)+(1-query[:,1:])*np.log1p(-c)).sum(1)
    out={"independent":independent,"tree":tree,"count":-np.log(count[query.sum(1).astype(int)])}
    if neighbor:
        both=query@train.T
        union=query.sum(1)[:,None]+train.sum(1)[None,:]-both
        d=np.divide(both,union,out=np.ones_like(both),where=union!=0)
        k=min(5,len(train))
        out["jaccard5"]=(1-np.partition(d,len(train)-k,axis=1)[:,-k:]).mean(1)
    return out


def synthetic(query,m,rng):
    p=len(query); on=np.flatnonzero(query);off=np.flatnonzero(1-query);k=len(on)
    null=np.zeros((5,p),float)
    for row in null:
        row[rng.choice(p,k,replace=False,p=m/m.sum())]=1
    swap=np.tile(query,(5,1)) if k and k<p else np.empty((0,p))
    for row in swap:
        row[rng.choice(on)]=0;row[rng.choice(off,p=m[off]/m[off].sum())]=1
    return null,swap


def win(a,b):
    return float(np.mean((a>b+1e-12)+.5*(abs(a-b)<=1e-12)))


def rank_top(values,ids):
    return sorted(range(len(ids)),key=lambda i:(-round(float(values[i]),10),ids[i]))[:10]


def read(root):
    data=root/"data/elements-by-episode.csv"
    plan=root/"research/visualization/pca/audit/redundancy_plan.json"
    assert digest(data)=="42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"
    assert digest(plan)=="521d5c1a0249655d534b724269dd0fa90c9c8c84468c6fdf450941307aca520e"
    with data.open(newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
    plan=json.loads(plan.read_text())
    raw={k:[k] for k in rows[0] if k not in {"EPISODE","TITLE","GUEST","STEVE_ROSS","DIANE_ANDRE"}}
    reduced={**{k:v for k,v in plan["groups"].items() if k!="FRAME_ANY"},**{k:[k] for k in plan["singletons"]}}
    assert len(rows)==403 and len(raw)==64 and len(reduced)==26
    h=[r for r in rows if r["GUEST"]=="0"]
    clean=[r for r in h if r["EPISODE"] not in ZERO]
    assert len(h)==381 and len(clean)==378
    return [("clean_reduced",clean,reduced),("host_reduced",h,reduced),("all_reduced",rows,reduced),("clean_raw",clean,raw)]


def analyze(rows,defs,seed,do_stability=False):
    rng=np.random.default_rng(seed)
    ids=[r["EPISODE"] for r in rows]; seasons=np.array([int(i[1:3]) for i in ids])
    x=np.array([[int(any(int(r[k]) for k in features)) for features in defs.values()] for r in rows],float)
    n,p=x.shape
    v={m:np.empty(n) for m in METHODS}; wins={s:{m:np.full(n,np.nan) for m in METHODS} for s in ("independent_null","single_swap")}
    for i in range(n):
        train=np.delete(x,i,axis=0);q=x[i];params=fit(train);a,b=synthetic(q,params[0],rng)
        s=scores(train,np.vstack([q,a,b]),params)
        for m in METHODS:
            v[m][i]=s[m][0]
            wins["independent_null"][m][i]=win(s[m][1:6],s[m][0])
            if len(b): wins["single_swap"][m][i]=win(s[m][6:],s[m][0])
    # Paired block bootstrap: equal episode weighting, sampled seasons preserve internal dependence.
    gen=np.random.default_rng(20261223)
    groups=[np.flatnonzero(seasons==j) for j in sorted(set(seasons))]
    indices=[np.concatenate([groups[j] for j in gen.integers(len(groups),size=len(groups))]) for _ in range(1000)]
    metric={}
    for fam,w in wins.items():
        valid=int(np.isfinite(w["tree"]).sum())
        metrics={m:float(np.nanmean(a)) for m,a in w.items()}
        improvements={}
        for m in ("independent","jaccard5","count"):
            d=w["tree"]-w[m]
            dif=float(np.nanmean(d))
            ci=np.quantile([np.nanmean(d[idx]) for idx in indices],[.025,.975]).tolist()
            improvements[m]={"delta":dif,"ci95":ci,"passes":bool(dif>=.03 and ci[0]>0)}
        metric[fam]={"n_pairs":valid*5,"n_real":valid,"scores":metrics,"tree_advantage":improvements}
    tops={}; counts=x.sum(1).astype(int)
    for m in METHODS:
        vals=v[m]; percent=(rankdata(vals,method="average")-1)/(n-1)
        top=rank_top(vals,ids)
        corr=spearmanr(vals,counts).statistic
        tops[m]={"count_spearman":float(corr) if np.isfinite(corr) else None,"top10":[{"episode":ids[i],"title":rows[i]["TITLE"].strip('"'),"count":int(counts[i]),"score":float(vals[i]),"percentile":float(percent[i]),"motifs":[k for k,on in zip(defs,x[i]) if on],"tied_at_score":int(np.isclose(vals,vals[i],atol=1e-10,rtol=0).sum())} for i in top]}
    paths={}
    if do_stability:
        base=scores(x,x,neighbor=False)
        ref={m:set(rank_top(base[m],ids)) for m in ("tree","independent")}
        loo={m:rank_top(v[m],ids) for m in ref}; hits={m:np.zeros(n,int) for m in ref};overlap={m:[] for m in ref}
        for _ in range(100):
            idx=np.concatenate([groups[j] for j in gen.integers(len(groups),size=len(groups))]); train=x[idx]
            s=scores(train,x,neighbor=False)
            for m in ref:
                top=rank_top(s[m],ids);hits[m][top]+=1;overlap[m].append(len(set(top)&ref[m]))
        for m in ref:
            winner=loo[m][0]
            paths[m]={"median_overlap_with_full":float(np.median(overlap[m])),
                      "min_overlap":int(min(overlap[m])),"loo_full_overlap":len(set(loo[m])&ref[m]),
                      "loo_winner_top10_fraction":float(hits[m][winner]/100),
                      "loo_top10_frequencies":{ids[j]:float(hits[m][j]/100) for j in loo[m]},
                      "passes":bool(np.median(overlap[m])>=6 and hits[m][winner]>=70)}
    # Cross-method overlap is descriptive, not confirmation of an anomalous ground truth.
    overlap={f"{m}/{k}":len(set(rank_top(v[m],ids))&set(rank_top(v[k],ids))) for i,m in enumerate(METHODS) for k in METHODS[i+1:]}
    return {"n":n,"variables":list(defs),"metrics":metric,"tops":tops,"stability":paths,"top10_overlap":overlap,
            "tree_passes":all(a["passes"] for m in metric.values() for a in m["tree_advantage"].values())}


def main(root,output):
    data=read(root)
    variants={name:analyze(rows,defs,np.random.SeedSequence(SEED,spawn_key=(i,)),i==0) for i,(name,rows,defs) in enumerate(data)}
    main=variants["clean_reduced"]
    cross={}
    for k,r in variants.items():
        if k=="clean_reduced":continue
        cross[k]={m:len({a["episode"] for a in r["tops"][m]["top10"]}&{a["episode"] for a in main["tops"][m]["top10"]}) for m in METHODS}
    report={"status":"EXECUTED_ISOLATED_NOT_REVIEWED","protocol_sha256":digest(Path(__file__).parent/"PROTOCOL.md"),
            "primary":"clean_reduced","seed":SEED,"numpy":np.__version__,"variants":variants,"cross_representation_overlap":cross,
            "tree_promoted":bool(main["tree_passes"] and main["stability"]["tree"]["passes"])}
    output.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--root",type=Path,default=ROOT);p.add_argument("--output",type=Path,required=True);a=p.parse_args();main(a.root,a.output)
