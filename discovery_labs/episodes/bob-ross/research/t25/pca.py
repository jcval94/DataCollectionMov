"""T25 B: isolated PCA only, based on the frozen audit protocol. No network."""
import argparse
import csv
import hashlib
import itertools
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.stats import rankdata

from temporal import read_inputs, write_csv, digest, ZERO

FAMILIES={"arboles":["TREE","TREES"],"montanas":["MOUNTAIN","MOUNTAINS","SNOWY_MOUNTAIN"],"lagos":["LAKE","LAKES"],"rios":["RIVER"],"mar":["OCEAN"],"nieve":["SNOW","SNOWY_MOUNTAIN"],"cascadas":["WATERFALL"],"estructuras":["STRUCTURE"],"nubes":["CLOUDS"],"rocas":["ROCKS"],"sol":["SUN"],"flores":["FLOWERS"]}
AUTHOR={'GUEST','STEVE_ROSS','DIANE_ANDRE'}
EXCLUDED={'LAKES','PORTRAIT','BUILDING','PERSON'}
RULES=[("TREES","TREE"),("MOUNTAINS","MOUNTAIN"),("SNOWY_MOUNTAIN","MOUNTAIN"),("SNOWY_MOUNTAIN","SNOW"),("WINTER","SNOW"),("CABIN","STRUCTURE"),("CIRRUS","CLOUDS"),("CUMULUS","CLOUDS"),("LAKES","LAKE")]

def matrix(rows,definition):
    return np.array([[int(any(int(r[c]) for c in cols)) for cols in definition.values()] for r in rows],float)

def blocks(definition):
    sets=[set(v) for v in definition.values()]
    edges=RULES+[(c,'FRAMED') for cols in sets for c in cols if c.endswith('_FRAME') or c=='WOOD_FRAMED']
    groups=[{i} for i in range(len(sets))]
    for i,j in itertools.combinations(range(len(sets)),2):
        if sets[i]&sets[j] or any((a in sets[i] and b in sets[j]) or (b in sets[i] and a in sets[j]) for a,b in edges):
            left=next(g for g in groups if i in g);right=next(g for g in groups if j in g)
            if left is not right: left.update(right);groups.remove(right)
    return [sorted(g) for g in groups]

def norm(x,std):
    avg=x.mean(axis=0);sd=x.std(axis=0)
    scale=np.where(sd>0,sd,1) if std else np.ones_like(avg)
    return (x-avg)/scale,avg,scale,sd

def fit(x,std,direct=False):
    z,avg,scale,sd=norm(x,std)
    if direct:
        _,d,vt=np.linalg.svd(z,full_matrices=False)
        eig=d*d/(len(x)-1);v=vt
        reference=np.linalg.eigvalsh(z.T@z/(len(x)-1))[::-1]
        np.testing.assert_allclose(eig,reference,rtol=1e-10,atol=1e-12)
    else:
        eig,v=np.linalg.eigh(z.T@z/(len(x)-1));eig=np.maximum(eig[::-1],0);v=v[:,::-1].T.copy()
    v*=np.sign(v[np.arange(len(v)),np.argmax(abs(v),axis=1)])[:,None]
    return eig,v,z@v.T,avg,scale,sd

def pearson(a,b):
    a=a-a.mean();b=b-b.mean();den=np.linalg.norm(a)*np.linalg.norm(b)
    return float(a@b/den) if den>1e-12 else None

def fit_null(x,std,groups,seasons,rng,n):
    null=[]
    for _ in range(n):
        y=x.copy()
        for idx in seasons:
            for cols in groups:
                y[np.ix_(idx,cols)]=x[np.ix_(rng.permutation(idx),cols)]
        z,*_=norm(y,std)
        eig=np.linalg.eigvalsh(z.T@z/(len(y)-1))[::-1]
        null.append(eig[:4]/eig.sum())
    return np.array(null)

def bootstrap(x,std,v,seasons,rng,n):
    cosine=[];rank=[];overlap=[];signs=[];sub=[];constant=[];matches=[]
    for _ in range(n):
        idx=np.concatenate([seasons[i] for i in rng.integers(len(seasons),size=len(seasons))])
        _,w,_,_,_,sd=fit(x[idx],std)
        sim=v[:4]@w[:min(len(w),6)].T
        ii,jj=linear_sum_assignment(-abs(sim)); cosine.append(abs(sim[ii,jj]))
        rank.append(ii==jj); matches.append(jj.tolist())
        shared=[];compatible=[]
        for i,j in zip(ii,jj):
            a=set(np.argsort(abs(v[i]))[-3:]);b=set(np.argsort(abs(w[j]))[-3:]);common=a&b
            aligned=w[j]*np.sign(sim[i,j]);shared.append(len(common))
            compatible.append(bool(common and all(np.sign(v[i,k])==np.sign(aligned[k]) for k in common)))
        overlap.append(shared);signs.append(compatible);constant.append(np.where(sd==0)[0].tolist())
        sub.append([float(np.linalg.svd(v[:k]@w[:k].T,compute_uv=False)[-1]) for k in (2,3,4)])
    return {'cosine':np.array(cosine),'same_rank':np.array(rank),'overlap':np.array(overlap),'signs':np.array(signs),'subspace_cosine':np.array(sub),'constant_cols':constant,'matches':matches}

def serialize_boot(b):
    return {k:v.tolist() if isinstance(v,np.ndarray) else v for k,v in b.items()}

def axis_gap(eig,i):
    if eig[i]<1e-12: return 0.
    return min(abs(eig[j]-eig[i]) for j in (i-1,i+1) if 0<=j<len(eig))/eig[i]

def top_cases(rows,x,s,names,v):
    order=sorted(range(len(rows)),key=lambda i:(s[i],rows[i]['EPISODE']))
    low=order[:3]; high=list(reversed(order[-3:]))
    middle=sorted(set(order)-set(low)-set(high),key=lambda i:(abs(s[i]),rows[i]['EPISODE']))[:3]
    def item(i):
        return {'episode':rows[i]['EPISODE'],'title':rows[i]['TITLE'].strip('"'),'score':float(s[i]),'positive':[c for c,on in zip(names,x[i]) if on]}
    return {k:[item(i) for i in v] for k,v in [('low',low),('high',high),('middle',middle)]}

def score_match(a,b):
    common=sorted(set(a['ids'])&set(b['ids']))
    i=[a['ids'].index(x) for x in common];j=[b['ids'].index(x) for x in common]
    x=a['scores'][i,:4];y=b['scores'][j,:6]
    corr=np.array([[pearson(u,w) or 0 for w in y.T] for u in x.T])
    ii,jj=linear_sum_assignment(-abs(corr))
    qa=np.linalg.qr(x-x.mean(axis=0))[0]
    qb=np.linalg.qr(y[:,:4]-y[:,:4].mean(axis=0))[0]
    return {'n_common':len(common),'pairs':[{'pc':int(i+1),'other_pc':int(j+1),'r':float(corr[i,j])} for i,j in zip(ii,jj)],'top4_subspace_cosines':np.linalg.svd(qa.T@qb,compute_uv=False).tolist()}

def main(root,out):
    started=time.monotonic()
    rows,_=read_inputs(root);hosts=[r for r in rows if r['GUEST']=='0']
    assert len(hosts)==381 and {r['EPISODE'] for r in hosts if not any(int(r[c]) for c in r if c not in ('EPISODE','TITLE'))}==ZERO
    plan_path=root/'research/visualization/pca/audit/redundancy_plan.json'
    assert digest(plan_path)=='521d5c1a0249655d534b724269dd0fa90c9c8c84468c6fdf450941307aca520e'
    plan=json.loads(plan_path.read_text())
    tags={c:[c] for c in rows[0] if c not in {'EPISODE','TITLE'}|AUTHOR}
    hist={c:v for c,v in tags.items() if c not in EXCLUDED}
    reduced={**plan['groups'],**{c:[c] for c in plan['singletons']}}
    definitions={'familias':FAMILIES,'etiquetas':hist,'reduced_with_frame':reduced,'reduced_without_frame':{k:v for k,v in reduced.items() if k!='FRAME_ANY'}}
    assert len(hist)==60 and len(reduced)==27
    out.mkdir(parents=True,exist_ok=False); reports={}; models={}; boot_archive={}
    hist_seeds=np.random.SeedSequence(20261128).spawn(30)
    enhanced_seeds=np.random.SeedSequence(20261130).spawn(64)
    # Freeze exclusions in 381 before sensitivity; never pick by result.
    omit={}
    for name,d in definitions.items():
        x=matrix(hosts,d);keep=[];removed={}
        for i,k in enumerate(d):
            if x[:,i].min()==x[:,i].max(): removed[k]='constant'
            elif any(np.array_equal(x[:,i],x[:,j]) for j in keep): removed[k]='duplicate'
            else: keep.append(i)
        omit[name]=removed
        definitions[name]={k:d[k] for k in list(d) if k not in removed}
    for pidx,n in enumerate([381,378]):
        rr=hosts if n==381 else [r for r in hosts if r['EPISODE'] not in ZERO]
        seasons=[np.flatnonzero(np.array([int(r['EPISODE'][1:3]) for r in rr])==j) for j in range(1,32)]
        rawcount=matrix(rr,tags).sum(axis=1)
        for didx,(name,definition) in enumerate(definitions.items()):
            x=matrix(rr,definition);names=list(definition);groups=blocks(definition)
            for std in (False,True):
                key=f'{name}_{"estandarizado" if std else "centrado"}_{n}'
                idnum=(pidx*4+didx)*2+int(std)
                eig,v,scores,avg,scale,sd=fit(x,std,True)
                assert not (std and np.any(sd==0)),f'constant standardized {key}'
                np.testing.assert_allclose(v@v.T,np.eye(len(v)),atol=1e-10)
                z=(x-avg)/scale;np.testing.assert_allclose(scores@v,z,atol=1e-10)
                np.testing.assert_allclose(scores.T@scores/(len(x)-1),np.diag(eig),atol=1e-10)
                hist_run=didx<2
                if hist_run:
                    rng=np.random.default_rng(hist_seeds[2+pidx*6+didx*3+int(std)])
                    null=fit_null(x,std,groups,seasons,rng,99)
                    legacy=bootstrap(x,std,v,seasons,rng,199)
                else:
                    null=fit_null(x,std,groups,seasons,np.random.default_rng(enhanced_seeds[idnum]),999)
                    legacy=None
                enhanced=bootstrap(x,std,v,seasons,np.random.default_rng(enhanced_seeds[16+idnum]),399)
                # sensitivity: frozen rarity on 381, retain same columns on 378
                prevalence=matrix(hosts,definition).mean(axis=0);keep=(prevalence>=5/381)&(prevalence<=1-5/381)
                rare_fit=fit(x[:,keep],std,True) if np.sum(keep)>=4 else None
                rare_corr=[max(abs(pearson(scores[:,i],r) or 0) for r in rare_fit[2][:,:6].T) for i in range(4)] if rare_fit else None
                loo=[]
                for idx in seasons:
                    mask=np.ones(n,bool);mask[idx]=False
                    _,w,*_=fit(x[mask],std)
                    sim=v[:4]@w[:6].T;ii,jj=linear_sum_assignment(-abs(sim))
                    loo.append(abs(sim[ii,jj]).tolist())
                variance=eig/eig.sum(); p95=np.quantile(null,.95,axis=0)
                axes=[]
                for i in range(4):
                    p10=float(np.quantile(enhanced['cosine'][:,i],.1))
                    overlap=float(np.mean(enhanced['overlap'][:,i]>=2));sign=float(np.mean(enhanced['signs'][:,i]))
                    weights=[{'motif':names[j],'weight':float(v[i,j]),'prevalence':float(avg[j])} for j in np.argsort(abs(v[i]))[::-1][:5]]
                    cases=top_cases(rr,x,scores[:,i],names,v[i])
                    gap=axis_gap(eig,i)
                    axes.append({'pc':i+1,'variance':float(variance[i]),'null_p95':float(p95[i]),
                                 'null_p_mc':float((1+sum(null[:,i]>=variance[i]))/(len(null)+1)),
                                 'gap':gap,'cosine_p10':p10,'cosine_median':float(np.median(enhanced['cosine'][:,i])),
                                 'cosine_p90':float(np.quantile(enhanced['cosine'][:,i],.9)),
                                 'same_rank':float(np.mean(enhanced['same_rank'][:,i])),'top3_at_least2':overlap,'signs_agree':sign,
                                 'count_pearson':pearson(scores[:,i],rawcount),'count_spearman':pearson(rankdata(scores[:,i]),rankdata(rawcount)),
                                 'rare_sensitivity_r':rare_corr[i] if rare_corr else None,'weights':weights,'cases':cases,
                                 'passes_internal':bool(variance[i]>p95[i] and p10>=.80 and gap>=.10 and overlap>=.80 and sign>=.80)})
                models[key]={'scores':scores,'ids':[r['EPISODE'] for r in rr],'x':x,'v':v,'avg':avg,'scale':scale}
                report={'n':n,'variables':names,'dropped':omit[name],'null_blocks':[[names[i] for i in group] for group in groups],
                        'null_count':len(null),'enhanced_boot_count':399,'legacy_boot_count':199 if hist_run else 0,
                        'axes':axes,'variance_ratios':variance.tolist(),
                        'subspace_p10':np.quantile(enhanced['subspace_cosine'],.1,axis=0).tolist(),
                        'loo_min_cosine':np.min(loo,axis=0).tolist(),
                        'nonconstant_coverage':[1-sum(j in c for c in enhanced['constant_cols'])/399 for j in range(len(names))]}
                if hist_run:
                    report['legacy_p10']=np.quantile(legacy['cosine'],.10,axis=0).tolist()
                reports[key]=report
                folder=out/key;folder.mkdir()
                write_csv(folder/'transform.csv',['variable','mean','divisor'],zip(names,avg,scale))
                write_csv(folder/'directions.csv',['pc',*names],[[i+1,*row] for i,row in enumerate(v)])
                write_csv(folder/'scores.csv',['episode',*[f'PC{i+1}' for i in range(len(names))]],[[r['EPISODE'],*row] for r,row in zip(rr,scores)])
                write_csv(folder/'eigenvalues.csv',['pc','eigenvalue','variance_ratio','cumulative_ratio'],[[i+1,a,b,c] for i,(a,b,c) in enumerate(zip(eig,variance,variance.cumsum()))])
                write_csv(folder/'loadings.csv',['pc',*names],[[i+1,*row] for i,row in enumerate(v*np.sqrt(eig[:,None]))])
                write_csv(folder/'correlations.csv',['pc',*names],[[i+1,*[pearson(q,scores[:,i]) if eig[i]>1e-12 else None for q in x.T]] for i in range(len(v))])
                (folder/'resampling.json').write_text(json.dumps({'null':null.tolist(),'enhanced':serialize_boot(enhanced),'legacy':serialize_boot(legacy) if legacy else None,'leave_one':loo},allow_nan=False,separators=(',',':'))+'\n')
                print(key, 'seconds',round(time.monotonic()-started,1),flush=True)
    comparisons={}
    for k,a in models.items():
        for l,b in models.items():
            if k!=l: comparisons[k+' -> '+l]=score_match(a,b)
    # Orthogonal score-space comparisons across representations; no comparing mismatched loadings.
    for k,r in reports.items():
        name,scale,n=k.rsplit('_',2);other=f'{name}_{scale}_{378 if n=="381" else 381}'
        red=f'reduced_with_frame_{scale}_{n}'
        if name=='reduced_with_frame': red=f'reduced_without_frame_{scale}_{n}'
        for ax in r['axes']:
            i=ax['pc']-1
            ax['r_population']=comparisons[k+' -> '+other]['pairs'][i]['r']
            ax['r_reduced']=comparisons[k+' -> '+red]['pairs'][i]['r'] if red!=k else 1.
            ax['passes_geometry']=bool(ax['passes_internal'] and abs(ax['r_population'])>=.80 and abs(ax['r_reduced'])>=.80)
    for k,a in models.items():
        if k.endswith('_381'):
            b=models[k[:-3]+'378'];ix=[a['ids'].index(v) for v in b['ids']]
            fixed=(a['x'][ix]-a['avg'])/a['scale']@a['v'].T
            reports[k]['fixed_vs_refit_378']=[pearson(fixed[:,i],b['scores'][:,i]) for i in range(4)]
    summary={'status':'EXECUTED_ISOLATED_NOT_REVIEWED','variants':reports,'comparisons':comparisons}
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False,indent=2)+'\n')
    print('variants',len(reports),'seconds',round(time.monotonic()-started,1))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.root,a.out)
