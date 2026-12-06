#!/usr/bin/env python3
"""BR-16 O1 only; no network or external images. Frozen design.json."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import gzip
from itertools import combinations
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
import scipy
from scipy.optimize import minimize
from scipy.special import logsumexp
import sklearn
from sklearn.model_selection import GroupKFold
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[2]
RESEARCH = EPISODE/'research'
REPO = EPISODE.parents[2]
sys.path[:0] = [str(RESEARCH), str(EPISODE)]
from audit import audit, INCOMPLETE
from run import FEATURES, EXPECTED_SHA
from experiments import adjust

DESIGN=json.loads((HERE/'design.json').read_text())
METHODS=('marginal','cardinality','joint')
PAIRS=list(combinations(range(12),2))
STATES=((np.arange(4096)[:,None] >> np.arange(11,-1,-1))&1).astype(np.uint8)
PHI=np.column_stack((STATES,*[STATES[:,i]*STATES[:,j] for i,j in PAIRS])).astype(float)


def encode(x):
    return x.astype(np.uint64) @ (np.uint64(1)<<np.arange(x.shape[-1]-1,-1,-1,dtype=np.uint64))


def decode(k,d):
    return [int((int(k)>>i)&1) for i in range(d-1,-1,-1)]


def load_data():
    registry=json.loads((RESEARCH/'execution_registry.json').read_text())
    if not (registry['HF02']=='PENDING' and registry['O2_future_activation']=='BLOCKED_PENDING_HF02'
            and registry['approval']=='PENDING' and registry['audiovisual']=='BLOCKED'):
        raise ValueError('Gate changed: review authorization before rebuilding')
    a, rows=audit()
    assert a['sha256']==EXPECTED_SHA and a['host']==381 and a['guest']==22
    spec=DESIGN['representations']['content']
    labels=list(rows[0]['flags'])
    assert set(spec['exclude']) <= set(labels)
    content=[k for k in labels if k not in spec['exclude']]
    assert len(content)<64
    return rows, {'families':list(FEATURES),'content':content}, a


def matrix(rows, names, rep):
    if rep=='families':
        return np.array([[r['motifs'][k] for k in names] for r in rows],dtype=np.uint8)
    agg=DESIGN['representations']['content']['aggregate']
    return np.array([[any(r['flags'][c] for c in agg.get(k,[k])) for k in names] for r in rows],dtype=np.uint8)


def reference(x,names):
    n,d=x.shape
    counts=x.sum(0)
    k=int(np.median(x.sum(1)))
    marginal=(counts*2>n).astype(np.uint8)
    cardinal=np.zeros(d,dtype=np.uint8)
    cardinal[sorted(range(d),key=lambda i:(-int(counts[i]),names[i]))[:k]]=1
    freq=Counter(map(int,encode(x)))
    top=max(freq.values())
    modes=sorted(c for c,v in freq.items() if v==top)
    return [marginal,cardinal,np.array(decode(modes[0],d),dtype=np.uint8)], modes, top


def distances(x,p):
    h=np.count_nonzero(x!=p,axis=1)
    union=np.count_nonzero(x|p,axis=1)
    inter=np.count_nonzero(x&p,axis=1)
    j=np.divide(union-inter,union,out=np.zeros(len(x)),where=union!=0)
    return h,j


def profile_info(x,p,rows,names):
    h,j=distances(x,p)
    def neighbor(i):
        return {'episode':rows[i]['id'],'title':rows[i]['title'],'hamming':int(h[i]),'jaccard':float(j[i]),
                'missing':[k for a,b,k in zip(x[i],p,names) if b and not a],
                'extra':[k for a,b,k in zip(x[i],p,names) if a and not b],
                'all_zero_pair':bool(not x[i].any() and not p.any())}
    # Separately preserve nearest nonexact neighbors, even when exact matches exist.
    def closest(metric,nonexact=False):
        sel=np.flatnonzero(h>0) if nonexact else np.arange(len(x))
        if not len(sel): return []
        return [neighbor(i) for i in sel[np.isclose(metric[sel],metric[sel].min(),rtol=0,atol=1e-12)]]
    return {'bits':p.tolist(),'active':[k for k,a in zip(names,p) if a],'cardinality':int(p.sum()),
            'support':int((h==0).sum()),'n':len(x),'exact_ids':[rows[i]['id'] for i in np.flatnonzero(h==0)],
            'hamming_distribution':dict(sorted(Counter(map(int,h)).items())),
            'jaccard_distribution':[{'distance':float(v),'count':int((j==v).sum())} for v in np.unique(j)],
            'nearest_hamming':closest(h),'nearest_jaccard':closest(j),'nearest_nonexact_hamming':closest(h,True),
            'nearest_nonexact_jaccard':closest(j,True)}


def describe(x,rows,names):
    refs,modes,top=reference(x,names)
    return {'n':len(x),'names':names,'prevalence_counts':x.sum(0).tolist(),
            'cardinality_distribution':dict(sorted(Counter(map(int,x.sum(1))).items())),
            'distinct_profiles':len(set(map(int,encode(x)))),
            'mode_ties':[{'active':[k for k,v in zip(names,decode(c,len(names))) if v],
                          'bits':decode(c,len(names)),'support':top,
                          'ids':[r['id'] for r,z in zip(rows,encode(x)) if int(z)==c]} for c in modes],
            'profiles':{m:profile_info(x,p,rows,names) for m,p in zip(METHODS,refs)}}


def held_profiles(x,rows,names):
    season=np.array([r['season'] for r in rows])
    folds=[]; episode=[]
    for s in np.unique(season):
        train=season!=s; test=~train
        refs,modes,top=reference(x[train],names)
        fold={'season':int(s),'train_n':int(train.sum()),'test_n':int(test.sum()),'joint_ties':len(modes),'joint_train_support':top,'profiles':{}}
        for m,p in zip(METHODS,refs):
            h,j=distances(x[test],p)
            fold['profiles'][m]={'bits':p.tolist(),'support':int((h==0).sum()),'mean_hamming':float(h.mean()),'mean_jaccard':float(j.mean())}
            episode.extend({'episode':r['id'],'season':int(s),'prototype':m,'bit_profile':p.tolist(),'hamming':int(a),'jaccard':float(b)}
                           for r,a,b in zip(np.array(rows,dtype=object)[test],h,j))
        folds.append(fold)
    return {'folds':folds,'episodes':episode,'summary':{m:{
        'support':sum(f['profiles'][m]['support'] for f in folds),'n':len(x),
        'mean_hamming':float(np.mean([e['hamming'] for e in episode if e['prototype']==m])),
        'mean_jaccard':float(np.mean([e['jaccard'] for e in episode if e['prototype']==m])),
        'trained_profiles':dict(Counter(''.join(map(str,f['profiles'][m]['bits'])) for f in folds))
    } for m in METHODS}}


def mode_batch(codes):
    """Row-wise lexicographic mode (uint64); no large state-space enumeration."""
    z=np.sort(codes,axis=1)
    positions=np.arange(z.shape[1])
    boundary=np.column_stack((np.ones(len(z),bool),z[:,1:]!=z[:,:-1]))
    starts=np.maximum.accumulate(np.where(boundary,positions,0),axis=1)
    lengths=positions-starts+1
    return z[np.arange(len(z)),lengths.argmax(axis=1)]


def support_batch(xs,seasons,names):
    """Exact held-season reconstruction for every null replicate and all three references."""
    B,n,d=xs.shape
    codes=encode(xs)
    counts=xs.sum(1,dtype=np.int32)
    cards=xs.sum(2,dtype=np.int32)
    order=np.argsort(names)
    out=np.zeros((B,3),np.int32)
    for s in np.unique(seasons):
        train=seasons!=s; test=~train
        ntr=int(train.sum())
        c=counts-xs[:,test].sum(1,dtype=np.int32)
        marginal=encode(c*2>ntr)
        k=np.median(cards[:,train],axis=1).astype(np.int32)
        rank=np.argsort(-c[:,order],axis=1,kind='stable')
        choose=np.zeros((B,d),bool)
        choose[np.arange(B)[:,None],order[rank]]=np.arange(d)[None,:]<k[:,None]
        cardinal=encode(choose)
        joint=mode_batch(codes[:,train])
        for i,p in enumerate((marginal,cardinal,joint)):
            out[:,i]+=(codes[:,test]==p[:,None]).sum(1)
    return out


def permute_batches(x,seasons,names,rng,B):
    out=[]
    groups=[np.flatnonzero(seasons==s) for s in np.unique(seasons)]
    for start in range(0,B,64):
        b=min(B-start,64)
        xs=np.broadcast_to(x,(b,*x.shape)).copy()
        for g in groups:
            order=rng.random((b,len(g),x.shape[1])).argsort(axis=1)
            xs[:,g,:]=np.take_along_axis(np.broadcast_to(x[g],(b,len(g),x.shape[1])),order,axis=1)
        out.append(support_batch(xs,seasons,names))
    return np.concatenate(out)


def summarize_null(draws,obs,valid=None):
    result={}
    B=len(draws)
    for i,m in enumerate(METHODS):
        v=draws[:,i]
        low=(1+int((v<=obs[i]).sum()))/(B+1); high=(1+int((v>=obs[i]).sum()))/(B+1)
        tail=min(low,high)
        ok=(valid is None or valid[i]) and np.ptp(v)>0
        result[m]={'observed':int(obs[i]),'mean':float(v.mean()),'delta':float(obs[i]-v.mean()),
                   'interval95':np.quantile(v,[.025,.975]).tolist(),
                   'p_two_sided':min(1.,2*tail) if ok else None,
                   'mc_se_tail_iid':math.sqrt(tail*(1-tail)/(B+1)) if valid is None else None,
                   'histogram':dict(sorted(Counter(map(int,v)).items())),'replicates':B}
    ps=[result[m]['p_two_sided'] for m in METHODS[1:]]
    if all(p is not None for p in ps):
        for m,p in zip(METHODS[1:],adjust(ps)): result[m]['p_holm_secondary']=p
    return result


def log_prob(params):
    v=PHI@params
    return v-logsumexp(v)


def fit(x,lam):
    emp=PHI[encode(x).astype(int)].sum(0)
    n=len(x)
    def objective(theta):
        eta=PHI@theta
        z=logsumexp(eta)
        prob=np.exp(eta-z)
        return n*z-emp@theta+lam/2*(theta@theta), n*(prob@PHI)-emp+lam*theta
    res=minimize(objective,np.zeros(PHI.shape[1]),method='L-BFGS-B',jac=True,
                 options={'maxiter':2000,'ftol':1e-12,'gtol':1e-7})
    if not res.success or np.max(np.abs(res.jac))>0.005:
        raise RuntimeError(f'fit not converged: {res.message}, gradient={np.max(np.abs(res.jac))}')
    return res.x


def baseline_log_prob(x):
    p=(x.sum(0)+.5)/(len(x)+1)
    return STATES@np.log(p)+(1-STATES)@np.log1p(-p)


def model_oof(x,rows,rng):
    seasons=np.array([r['season'] for r in rows])
    codes=encode(x).astype(int)
    losses=np.zeros((len(x),2)); probabilities=np.zeros((len(x),2)); folds=[]; masses=[]
    with threadpool_limits(limits=1):
        for s in np.unique(seasons):
            tr=np.flatnonzero(seasons!=s); te=np.flatnonzero(seasons==s)
            scores={}
            for lam in DESIGN['model']['lambdas']:
                loss=0.
                for a,b in GroupKFold(n_splits=5).split(x[tr],groups=seasons[tr]):
                    lp=log_prob(fit(x[tr[a]],lam))
                    loss-=lp[codes[tr[b]]].sum()
                scores[lam]=float(loss/len(tr))
            minimum=min(scores.values())
            chosen=max(k for k,v in scores.items() if v<=minimum+1e-10)
            theta=fit(x[tr],chosen)
            lps=np.column_stack((baseline_log_prob(x[tr]),log_prob(theta)))
            losses[te]=-lps[codes[te]]
            probabilities[te]=np.exp(lps[codes[te]])
            folds.append({'season':int(s),'train_n':len(tr),'test_n':len(te),'lambda':chosen,
                          'inner_loss':scores,'mean_losses':losses[te].mean(0).tolist(),'theta':theta.tolist()})
            # Bins of profile probability, defined independently for each model, exhaustive states.
            edges=np.array([0,.0001,.001,.01,.05,.1,1.00000001])
            for model in range(2):
                prob=np.exp(lps[:,model]); bin_code=np.digitize(prob,edges)-1
                for b in range(len(edges)-1):
                    mask=bin_code==b
                    masses.append({'season':int(s),'model':model,'bin':b,'lo':float(edges[b]),'hi':float(edges[b+1]),
                                   'expected':float(prob[mask].sum()*len(te)),'observed':int(mask[codes[te]].sum())})
    delta=losses[:,0]-losses[:,1]
    groups=[np.flatnonzero(seasons==s) for s in np.unique(seasons)]
    boot=[float(delta[np.concatenate([groups[i] for i in rng.integers(0,len(groups),len(groups))])].mean())
          for _ in range(DESIGN['bootstrap'])]
    return {'mean_losses':losses.mean(0).tolist(),'delta_baseline_minus_model':float(delta.mean()),
            'delta_bootstrap95':np.quantile(boot,[.025,.975]).tolist(),'bootstrap_replicates':len(boot),
            'folds':folds,'calibration':masses,'episode_scores':[{'episode':r['id'],'season':r['season'],
            'baseline_log_loss':float(a),'model_log_loss':float(b),'baseline_probability':float(c),'model_probability':float(d)}
            for r,(a,b),(c,d) in zip(rows,losses,probabilities)]}


def chain_diagnostics(chains):
    # Split-Rhat on raw scalar statistic and initial-positive sequence ESS.
    split=np.concatenate([chains[:,:chains.shape[1]//2],chains[:,chains.shape[1]//2:]],axis=0)
    M,N,D=split.shape
    results=[]
    for k in range(D):
        a=split[:,:,k].astype(float); w=a.var(axis=1,ddof=1).mean()
        between=N*a.mean(1).var(ddof=1)
        var=(N-1)/N*w+between/N
        if w==0 or var==0:
            results.append({'rhat':None,'ess':None,'valid':False});continue
        rhat=float(np.sqrt(var/w))
        cent=a-a.mean(axis=1,keepdims=True)
        ac=np.fft.irfft(np.abs(np.fft.rfft(cent,n=2*N,axis=1))**2,n=2*N,axis=1)[:,:N]/N
        rho=1-(w-ac.mean(0))/var
        pairs=[]
        for i in range(1,N-1,2):
            pair=rho[i]+rho[i+1]
            if pair<=0: break
            pairs.append(min(pair,pairs[-1]) if pairs else pair)
        ess=float(min(M*N,M*N/(1+2*sum(pairs))))
        results.append({'rhat':rhat,'ess':ess,'valid':bool(rhat<=1.05 and ess>=1000)})
    return results


def swaps(x,seasons,names,rng,exe):
    # Executable emits raw successive matrices; assert fixed margins on every sample.
    groups=[np.flatnonzero(seasons==s) for s in np.unique(seasons)]
    order=np.concatenate(groups); inverse=np.argsort(order)
    inp=' '.join(map(str,[len(x),x.shape[1],len(groups),*[len(g) for g in groups],*x[order].ravel()]))
    chains=[]; diagnostics=[]
    for _ in range(4):
        seed=int(rng.integers(0,2**32))
        proc=subprocess.run([str(exe),str(seed),'2500'],input=inp.encode(),capture_output=True,check=True)
        data=np.frombuffer(proc.stdout,dtype=np.uint8).reshape(2500,*x.shape)[:,inverse,:]
        assert np.all(data.sum(2)==x.sum(1))
        for g in groups: assert np.all(data[:,g,:].sum(1)==x[g].sum(0))
        chains.append(np.concatenate([support_batch(data[i:i+64],seasons,names) for i in range(0,2500,64)]))
        diagnostics.append({'seed':seed,**json.loads(proc.stderr)})
    chains=np.array(chains)
    diag=chain_diagnostics(chains)
    return chains.reshape(-1,3),diag,diagnostics


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--execute-o1',action='store_true',required=True,help='explicit BR-16 O1 requested; no later gates')
    args=ap.parse_args()
    rows,names,audit_report=load_data()
    rngs=[np.random.default_rng(s) for s in np.random.SeedSequence(DESIGN['seed']).spawn(8)]
    result={'source_sha256':EXPECTED_SHA,'design_sha256':hashlib.sha256((HERE/'design.json').read_bytes()).hexdigest(),
            'versions':{'python':sys.version.split()[0],'numpy':np.__version__,'scipy':scipy.__version__,'sklearn':sklearn.__version__},
            'populations':{},'gates':DESIGN['authorization'],'hierarchy_checks':audit_report['hierarchy_checks']}
    null_raw={}
    populations={'host':[r for r in rows if not r['guest']], 'host_complete':[r for r in rows if not r['guest'] and r['id'] not in INCOMPLETE],
                 'guest':[r for r in rows if r['guest']], 'all':rows}
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'swaps'
        subprocess.run(['g++','-O3','-std=c++17',str(HERE/'swaps.cpp'),'-o',str(exe)],check=True)
        for ri,(rep,nm) in enumerate(names.items()):
            for pi,(pop,rr) in enumerate(populations.items()):
                x=matrix(rr,nm,rep); key=rep+'_'+pop
                item={'description':describe(x,rr,nm)}
                # Check primary prototypes against all 403, distinguishing guests.
                if pop=='host':
                    refs,_,_=reference(x,nm)
                    item['catalogue_check']={m:{p:profile_info(matrix(r,nm,rep),v,r,nm) for p,r in populations.items() if p in ('guest','all')} for m,v in zip(METHODS,refs)}
                if pop.startswith('host'):
                    season=np.array([r['season'] for r in rr])
                    item['oof']=held_profiles(x,rr,nm)
                    obs=np.array([item['oof']['summary'][m]['support'] for m in METHODS])
                    assert np.array_equal(support_batch(x[None,...],season,nm)[0],obs)
                    perm=permute_batches(x,season,nm,rngs[ri*2+pi],DESIGN['permutations'])
                    item['permutation']=summarize_null(perm,obs)
                    null_raw[key+'_perm']=perm.tolist()
                    if rep=='families':
                        sw,diag,attempts=swaps(x,season,nm,rngs[6+pi],exe)
                        item['swap']={'statistics':summarize_null(sw,obs,[d['valid'] for d in diag]),
                                      'diagnostics':dict(zip(METHODS,diag)),'chains':attempts}
                        null_raw[key+'_swap']=sw.tolist()
                        item['model']=model_oof(x,rr,rngs[4+pi])
                result['populations'][key]=item
                print(key, 'done',flush=True)
    (HERE/'results.json.gz').write_bytes(gzip.compress((json.dumps(result,ensure_ascii=False,indent=1,allow_nan=False)+'\n').encode(),mtime=0))
    (HERE/'null_draws.json.gz').write_bytes(gzip.compress((json.dumps(null_raw,separators=(',',':'))+'\n').encode(),mtime=0))
    print('O1 complete')

if __name__=='__main__': main()
