"""Protocol diagnostics only; no change to frozen fits or decision criteria."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
from pca import matrix, fit, pearson, FAMILIES, AUTHOR, EXCLUDED, ZERO, axis_gap
from temporal import read_inputs

def readcsv(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))

def main(root,out):
    rows,_=read_inputs(root);hosts=[r for r in rows if r['GUEST']=='0']
    plan=json.loads((root/'research/visualization/pca/audit/redundancy_plan.json').read_text())
    tags={c:[c] for c in rows[0] if c not in {'EPISODE','TITLE'}|AUTHOR}
    reduced={**plan['groups'],**{c:[c] for c in plan['singletons']}}
    defs={'familias':FAMILIES,'etiquetas':{c:v for c,v in tags.items() if c not in EXCLUDED},'reduced_with_frame':reduced,'reduced_without_frame':{k:v for k,v in reduced.items() if k!='FRAME_ANY'}}
    pca=json.loads((out/'summary.json').read_text())['variants']
    seeds=np.random.SeedSequence(20261130).spawn(64); result={}
    for pidx,n in enumerate((381,378)):
        rr=hosts if n==381 else [r for r in hosts if r['EPISODE'] not in ZERO]
        ss=np.array([int(r['EPISODE'][1:3]) for r in rr]);seasons=[np.flatnonzero(ss==i) for i in range(1,32)]
        counts=matrix(rr,tags).sum(axis=1)
        for didx,(name,d) in enumerate(defs.items()):
            for std in (False,True):
                key=f'{name}_{"estandarizado" if std else "centrado"}_{n}'
                names=pca[key]['variables'];definition={k:d[k] for k in names};x=matrix(rr,definition)
                eig,v,scores,*_=fit(x,std,True); report={}
                # Evaluate close-eigenvalue blocks including adjacent axes beyond PC4.
                pairs=[i for i in range(min(5,len(eig)-1)) if eig[i]>0 and (eig[i]-eig[i+1])/eig[i]<.10]
                groups=[]
                for i in pairs:
                    if groups and groups[-1][-1]==i: groups[-1].append(i+1)
                    else: groups.append([i,i+1])
                if groups:
                    rng=np.random.default_rng(seeds[16+(pidx*4+didx)*2+int(std)])
                    values=[[] for _ in groups]
                    for _ in range(399):
                        idx=np.concatenate([seasons[i] for i in rng.integers(31,size=31)])
                        _,w,*_=fit(x[idx],std)
                        for ii,g in enumerate(groups):values[ii].append(float(np.linalg.svd(v[g]@w[g].T,compute_uv=False)[-1]))
                    report['close_blocks']=[{'pcs':[i+1 for i in g],'subspace_cosine_p10':float(np.quantile(val,.1)),'min':min(val)} for g,val in zip(groups,values)]
                else:report['close_blocks']=[]
                if name=='familias':
                    a=matrix(rr,{**definition,'nieve':['SNOW']});_,w,snow,*_=fit(a,std,True)
                    report['snow_only_same_rank_cosine']=abs(np.sum(v*w,axis=1)).tolist()
                report['axes']=[]
                for i in range(4):
                    s=scores[:,i]; ranked=np.argsort(s,kind='stable');m=max(1,len(x)//10)
                    # The strongest coefficient may have either sign; use separately strongest positive and negative.
                    hi=int(np.argmax(v[i]));lo=int(np.argmin(v[i]))
                    def record(indices,motif,opposite):
                        return {'n':len(indices),'dominant':names[motif],'missing_dominant':[rr[j]['EPISODE'] for j in indices if x[j,motif]==0],
                                'opposite':names[opposite],'with_opposite':[rr[j]['EPISODE'] for j in indices if x[j,opposite]==1]}
                    report['axes'].append({'pc':i+1,'high_decile':record(ranked[-m:],hi,lo),'low_decile':record(ranked[:m],lo,hi),
                                          'by_count':[{'count':int(c),'n':int(sum(counts==c)),'mean_score':float(s[counts==c].mean())} for c in np.unique(counts)],
                                          'by_season':[{'season':int(j),'n':int(sum(ss==j)),'mean_score':float(s[ss==j].mean()),'score_count_r':pearson(s[ss==j],counts[ss==j])} for j in np.unique(ss)]})
                result[key]=report
    (out/'diagnostics.json').write_text(json.dumps(result,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.root,a.out)
