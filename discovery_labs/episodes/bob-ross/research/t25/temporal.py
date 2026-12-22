"""T25 A: exact temporal design from T23. No network."""
import csv
import hashlib
import json
from pathlib import Path
import argparse
import numpy as np
from scipy.stats import betabinom

ZERO = {'S09E10','S15E04','S26E10'}
HASHES = {'data/elements-by-episode.csv':'42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf',
          'research/experiments/br17/data/content_dictionary.csv':'ad7d6e54677e242886bdb6907b91b86ff438f44bb9fb542834fefb387378a791'}
MODELS = ('beta_binomial','previous','historical')
SEED = 20261222
ORIGINS = tuple(range(11,31))
POPULATIONS = ('all','host_flag','host_without_disputed','host_without_zero','all_without_person_portrait')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read_inputs(root):
    for path, expected in HASHES.items():
        if digest(root/path)!=expected: raise ValueError('Hash mismatch: '+path)
    with (root/'research/experiments/br17/data/content_dictionary.csv').open(newline='') as f:
        definitions={}
        for r in csv.DictReader(f):
            if r['primary']: definitions.setdefault(r['primary'],[]).append(r['original'])
    assert len(definitions)==29
    with (root/'data/elements-by-episode.csv').open(newline='',encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
    assert sorted(r['EPISODE'] for r in rows)==[f'S{s:02}E{i:02}' for s in range(1,32) for i in range(1,14)]
    return rows,dict(sorted(definitions.items()))

def counts(rows, defs, pop, first=1,last=31):
    names=list(defs)
    if pop=='all_without_person_portrait':
        names=[n for n in names if not set(defs[n]) & {'PERSON','PORTRAIT'}]
    k=np.zeros((last-first+1,len(names)),int); n=np.zeros(last-first+1,int)
    for r in rows:
        ident=r['EPISODE']; s=int(ident[1:3])
        if not first<=s<=last: continue
        if pop.startswith('host') and r['GUEST']=='1': continue
        if pop=='host_without_disputed' and ident=='S29E06': continue
        if pop=='host_without_zero' and ident in ZERO: continue
        n[s-first]+=1
        k[s-first]+=[any(int(r[c]) for c in defs[name]) for name in names]
    if np.any(n==0): raise ValueError('empty season in sensitivity')
    return k,n,names

def predict(k,n,t):
    # t is 1-based target; no input at index t-1 or later.
    old_k=k[:t-6].sum(axis=0); old_n=n[:t-6].sum()
    p=(old_k+.5)/(old_n+1)
    a=13*p+k[t-6:t-1].sum(axis=0)
    b=13*(1-p)+n[t-6:t-1].sum()-k[t-6:t-1].sum(axis=0)
    pred=np.array([13*a/(a+b),13*k[t-2]/n[t-2],13*k[:t-1].sum(axis=0)/n[:t-1].sum()])
    low=betabinom.ppf(.025,13,a,b); high=betabinom.ppf(.975,13,a,b)
    return pred,low,high

def block_interval(d):
    rng=np.random.default_rng(SEED)
    starts=rng.integers(0,len(d),size=(2000,(len(d)+2)//3))
    idx=(starts[:,:,None]+np.arange(3))%len(d)
    return np.quantile(d[idx.reshape(2000,-1)[:,:len(d)]].mean(axis=1),[.025,.975]).tolist()

def write_csv(path, names, data):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(names);w.writerows(data)

def main(root,out):
    rows,defs=read_inputs(root)
    out.mkdir(parents=True,exist_ok=False)
    results={}; predictions=[]; errors=[]; observation=[]; packs={}
    # Derive only training counts; freeze S31 predictions and backtest before observing S31.
    for pop in POPULATIONS:
        k,n,names=counts(rows,defs,pop,last=30)
        origin_losses=[]
        for t in (*ORIGINS,31):
            pred,lo,hi=predict(k,n,t)
            for j,name in enumerate(names):
                predictions.append([pop,t,name,*pred[:,j],lo[j],hi[j]])
            if t==31: packs[pop]=(pred,lo,hi,names); continue
            y=13*k[t-1]/n[t-1]; loss=abs(pred-y)
            origin_losses.append(loss.mean(axis=1))
            for j,name in enumerate(names): errors.append([pop,t,name,n[t-1],y[j],*loss[:,j],int(lo[j]<=y[j]<=hi[j]),hi[j]-lo[j]])
        a=np.array(origin_losses); m=a.mean(axis=0)
        results[pop]={'n_motifs':len(names),'backtest_mae':dict(zip(MODELS,m.tolist())),
                      'relative_improvement':{key:float((m[i]-m[0])/m[i]) if m[i]>0 else None for i,key in enumerate(MODELS) if i},
                      'diff_ci':{key:block_interval(a[:,i]-a[:,0]) for i,key in enumerate(MODELS) if i},
                      'wins':{key:int(np.sum(a[:,0]<a[:,i])) for i,key in enumerate(MODELS) if i}}
    write_csv(out/'predict.csv',['population','season','motif',*MODELS,'lo','hi'],predictions)
    pred_hash=digest(out/'predict.csv')
    # Single evaluation of S31 for frozen primary + predeclared diagnostics; no tuning.
    for pop,(pred,lo,hi,names) in packs.items():
        k,n,check_names=counts(rows,defs,pop,first=31,last=31)
        assert names==check_names
        y=13*k[0]/n[0]; loss=abs(pred-y)
        for j,name in enumerate(names):
            observation.append([pop,31,name,n[0],y[j]])
            errors.append([pop,31,name,n[0],y[j],*loss[:,j],int(lo[j]<=y[j]<=hi[j]),hi[j]-lo[j]])
        res=results[pop]; m=loss.mean(axis=1)
        res['holdout_mae']=dict(zip(MODELS,m.tolist()))
        res['holdout_exposure']=int(n[0]); res['coverage_31']=float(np.mean((lo<=y)&(y<=hi)))
        res['rule_pass']=all(v is not None and v>=.10 for v in res['relative_improvement'].values()) and all(v[0]>0 for v in res['diff_ci'].values()) and all(m[0]<m[1:])
        previous_errors=[r for r in errors if r[0]==pop and r[1]<31]
        res['backtest_coverage']=float(np.mean([r[-2] for r in previous_errors]))
        res['backtest_mean_interval_width']=float(np.mean([r[-1] for r in previous_errors]))
    write_csv(out/'observed31.csv',['population','season','motif','episodes','nominal_count'],observation)
    write_csv(out/'errors.csv',['population','season','motif','episodes','nominal_count',*MODELS,'covered','width'],errors)
    summary={'predict_sha256_before_holdout':pred_hash,'results':results,'rule':'all and both baselines: >=10% backtest, positive lower CI, strictly smaller S31 MAE',
             'primary_pass':bool(results['all']['rule_pass']),'seed':SEED}
    (out/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    # S32 distribution is a scenario, not exact pictures; only after frozen holdout.
    k,n,names=counts(rows,defs,'all')
    pred,lo,hi=predict(k,n,32)
    write_csv(out/'scenario32.csv',['motif',*MODELS,'lo','hi'],[[name,*pred[:,j],lo[j],hi[j]] for j,name in enumerate(names)])
    print(json.dumps(results['all'],indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path); a=p.parse_args();main(a.root,a.out)
