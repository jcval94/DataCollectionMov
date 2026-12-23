"""T26: nested rolling prediction, dependency tree and 13-step simulation."""
import argparse, csv, json, sys, time
from pathlib import Path
import numpy as np
from scipy.special import expit, logit
from scipy.stats import betabinom
from sklearn.linear_model import LogisticRegression
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'t25'))
from temporal import read_inputs, block_interval, digest

SEED=20261222
N=1000
CONFIGS=[(w,c) for w in [(13,), (3,6,13)] for c in [.05,.2]]
WEIGHTS=[.25,.5,.75]
MODELS=['episode','season','combo25','combo50','combo75','iid25','iid50','iid75','empirical']
def read(root):
    rows, defs=read_inputs(root)
    rows=sorted(rows,key=lambda r:r['EPISODE'])
    return np.array([[int(any(int(r[c]) for c in cols)) for cols in defs.values()] for r in rows],dtype=np.uint8),list(defs)
def features(history, pos, windows):
    return np.column_stack([history[:,-1,:],*[history[:,-w:,:].mean(axis=1) for w in windows],np.full(len(history),pos/12)])
def design(y,windows):
    return np.vstack([features(y[i-13:i][None],i%13,windows) for i in range(13,len(y))])
def fit(y,cfg):
    windows,C=cfg; X=design(y,windows); Y=y[13:]; k=Y.sum(axis=0); prior=(k+.5)/(len(Y)+1)
    coef=np.zeros((X.shape[1],Y.shape[1])); intercept=logit(prior)
    for j in range(Y.shape[1]):
        if min(k[j],len(Y)-k[j])<5: continue
        m=LogisticRegression(C=C,solver='liblinear',max_iter=300,random_state=SEED).fit(X,Y[:,j])
        coef[:,j]=m.coef_[0];intercept[j]=m.intercept_[0]
    return windows,coef,intercept
def ep_prob(model,h,pos):
    w,b,a=model
    return expit(features(h,pos,w)@b+a)
def season_params(y,decay):
    s=y.reshape(-1,13,y.shape[1])
    old=s[:-6].reshape(-1,y.shape[1]); prior=(old.sum(axis=0)+.5)/(len(old)+1)
    weights=decay**np.arange(5,-1,-1)
    a=13*prior+(s[-6:].sum(axis=1)*weights[:,None]).sum(axis=0)
    b=13*(1-prior)+13*weights.sum()-(s[-6:].sum(axis=1)*weights[:,None]).sum(axis=0)
    return a,b
def count_mae(pred, observed):
    return float(np.abs(np.asarray(pred,dtype=float)-np.asarray(observed,dtype=float)).mean())
def season_candidates(y):
    # Warm-up before 7 seasons: all past estimates; evaluated external origins always have >=10.
    if len(y)<7*13:
        k=y.sum(axis=0);return [(k+.5,len(y)-k+.5)]*2
    return [season_params(y,d) for d in [1.,.75]]
def losses(p,y,rare):
    p=np.clip(p,1e-8,1-1e-8); d=(p-y)**2
    ll=-(y*np.log(p)+(1-y)*np.log1p(-p))
    bins=np.minimum((p*10).astype(int),9)
    ece=sum(abs((p-y)[bins==b].sum()) for b in range(10))/p.size
    return {'brier':float(d.mean()),'log_loss':float(ll.mean()),'rare_brier':float(d[:,rare].mean()) if rare.any() else None,'ece':float(ece)}
def tree(y):
    # Maximum spanning tree via deterministic Prim.
    d=y.shape[1]; yy=y.astype(float); n=len(y)
    a=yy.T@yy+.5; b=yy.sum(0)[:,None]-(a-.5)+.5; c=b.T
    dd=n-yy.sum(0)[:,None]-yy.sum(0)[None,:]+(a-.5)+.5
    mi=np.zeros((d,d))
    for count,other1,other2 in [(a,b,c),(b,a,dd),(c,dd,a),(dd,c,b)]:
        mi+=count/(n+2)*np.log(count*(n+2)/((count+other1)*(count+other2)))
    prob=(yy.sum(0)+.5)/(n+1); root=int(np.argmax(prob*(1-prob)))
    selected=[root]; edges=[]; remain=set(range(d))-{root}
    while remain:
        _,u,v=max((mi[u,v],-u,-v) for u in selected for v in remain);u=-u;v=-v
        edges.append((u,v,float(a[u,v]*dd[u,v]/(b[u,v]*c[u,v])))); selected.append(v);remain.remove(v)
    return root,edges
def joint(p,q,theta):
    B=1+(theta-1)*(p+q); C=theta*p*q
    # Stable quadratic root, including theta=1.
    x=2*C/(B+np.sqrt(np.maximum(B*B-4*(theta-1)*C,0)))
    return np.clip(x,np.maximum(0,p+q-1),np.minimum(p,q))
def sample_tree(p,u,dep):
    p=np.clip(p,.000001,.999999); y=np.zeros(p.shape,dtype=np.uint8)
    root,edges=dep;y[:,root]=u[:,root]<p[:,root]
    for a,b,theta in edges:
        j=joint(p[:,a],p[:,b],theta)
        prob=np.where(y[:,a]>0,j/p[:,a],(p[:,b]-j)/(1-p[:,a]))
        y[:,b]=u[:,b]<prob
    return y
def simulate(y,ep,sprob,dep,uniform,mode,w=.5):
    n,steps,d=uniform.shape
    h=np.broadcast_to(y[-13:],(n,13,d)).copy(); out=np.empty((n,steps,d),np.uint8)
    cumulative=np.zeros((n,d))
    for i in range(steps):
        if mode=='empirical':
            x=y[np.minimum((uniform[:,i,0]*len(y)).astype(int),len(y)-1)]
        else:
            if mode=='season': p=np.broadcast_to(sprob,(n,d))
            else:
                pe=ep_prob(ep,h,i)
                if mode=='episode': p=pe
                else:
                    target=np.clip((13*sprob-cumulative)/(13-i),.005,.995)
                    ps=np.clip(sprob+.25*(target-sprob),.005,.995)
                    p=expit(w*logit(np.clip(pe,.005,.995))+(1-w)*logit(ps))
            x=(uniform[:,i,:]<p).astype(np.uint8) if mode=='iid' else sample_tree(p,uniform[:,i,:],dep)
        out[:,i]=x;h=np.concatenate([h[:,1:],x[:,None]],axis=1); cumulative+=x
    assert out.shape==(n,13,d) and np.all((out==0)|(out==1))
    return out
def diversity(x):
    z=x.astype(float); dot=z@z.transpose(0,2,1)
    sums=z.sum(axis=2); union=sums[:,:,None]+sums[:,None,:]-dot
    sim=np.divide(dot,union,out=np.ones_like(dot),where=union>0)
    a,b=np.triu_indices(x.shape[1],1)
    return float(sim[:,a,b].mean())
def eval_sim(x,truth,past,sprob):
    n,steps,d=x.shape; p=x.mean(axis=0); counts=x.sum(axis=1)
    a,b=np.triu_indices(d,1)
    # all 406 marginal pairs, no selection by observed result
    q=np.einsum('nsi,nsj->ij',x.astype(float),x.astype(float))/(n*steps)
    z=truth.astype(float); qobs=z.T@z/steps
    # novelty over 29-bit profiles (exact and nearest normalized Hamming)
    code=np.left_shift(np.uint64(1),np.arange(d,dtype=np.uint64))
    codes=x@code; known=past@code
    unique=np.unique(codes,axis=None)
    matches=np.isin(codes,known).mean()
    # Compute distance once per generated distinct profile, chunks avoid large memory.
    uniques, freq=np.unique(codes,return_counts=True)
    minima=[]
    for u in np.array_split(uniques,max(1,(len(uniques)+255)//256)):
        bits=((u[:,None]&code)>0).astype(np.float32)
        ref=past.astype(np.float32)
        dist=bits.sum(1)[:,None]+ref.sum(1)[None,:]-2*(bits@ref.T)
        minima.extend(dist.min(axis=1)/d)
    return {'mae':float(np.abs(counts.mean(axis=0)-truth.sum(axis=0)).mean()),
            'brier':float(((p-truth)**2).mean()),
            'pair_mae':float(np.abs(q[a,b]-qobs[a,b]).mean()),
            'diversity_error':abs(diversity(x)-diversity(truth[None])),
            'mean_jaccard':diversity(x),
            'exact_training_profile':float(matches),
            'neighbor_hamming':float(np.average(minima,weights=freq)),
            'distinct_per_season':float(np.mean([len(np.unique(v)) for v in codes])),
            'budget_error':float(np.abs(counts.mean(axis=0)-13*sprob).mean()),
            'coverage':float(np.mean((np.quantile(counts,.025,axis=0)<=truth.sum(0))&(truth.sum(0)<=np.quantile(counts,.975,axis=0))))}
def choose(hist,key):
    if len(hist)<3:return 0
    return int(np.argmin(np.mean([h[key] for h in hist[-3:]],axis=0)))
def aggregate(rows,section):
    return {model:{k:float(np.mean([r[section][model][k] for r in rows if r[section][model][k] is not None])) for k in rows[0][section][model]} for model in rows[0][section]}
def comparison(rows, section, candidate, refs, metric):
    result={}
    for ref in refs:
        a=np.array([r[section][candidate][metric] for r in rows]);b=np.array([r[section][ref][metric] for r in rows])
        result[ref]={'improvement':float((b.mean()-a.mean())/b.mean()) if b.mean()!=0 else None,'diff_ci':block_interval(b-a)}
    return result
def run(root,out):
    start=time.monotonic(); y,names=read(root);history=[]; forecasts=[]; per_motif=[]
    out.mkdir(parents=True,exist_ok=False)
    # Hash checked by reader. Each target is accessed only after candidate fits/selection.
    for t in range(5,33):
        past=y[:13*(t-1)]; ep_i=choose(history,'inner_episode'); s_i=choose(history,'inner_season'); w_i=choose(history,'inner_combo')
        eps=[fit(past,c) for c in CONFIGS]; ss=season_candidates(past); aa,bb=ss[s_i]; sp=aa/(aa+bb)
        dep=tree(past)
        rng=np.random.default_rng(SEED+t);u=rng.random((N,13,len(names)))
        sims={'episode':simulate(past,eps[ep_i],sp,dep,u,'episode'),'season':simulate(past,eps[ep_i],sp,dep,u,'season'),
              'empirical':simulate(past,eps[ep_i],sp,dep,u,'empirical')}
        for w in WEIGHTS:
            for m in ['combo','iid']:
                sims[m+str(int(w*100))]=simulate(past,eps[ep_i],sp,dep,u,m,w)
        chosen='combo'+str(int(WEIGHTS[w_i]*100));iid=chosen.replace('combo','iid')
        pmodels={**{key:sim.mean(axis=0) for key,sim in sims.items()},'selected_combo':sims[chosen].mean(axis=0)}
        # independent of actual t contents: output marginal predictions with 13-position rows
        if t>=11:
            for model,p in pmodels.items():
                for i in range(13):
                    for j,name in enumerate(names): forecasts.append((t,i+1,model,name,round(float(p[i,j]),6)))
        if t==32:
            # A single illustrative trajectory (fixed seed and index, not picked for pretty outcomes).
            x=sims[chosen][0]; result={'ep_config':str(CONFIGS[ep_i]),'season_decay':[1.,.75][s_i],'weight_episode':WEIGHTS[w_i],
                  'marginal_expected_counts':dict(zip(names,(13*sp).tolist())),'first_next_episode':dict(zip(names,ep_prob(eps[ep_i],past[-13:][None],0)[0].tolist())),
                  'combined_expected_counts':dict(zip(names,sims[chosen].mean(axis=0).sum(0).tolist())),
                  'illustrative_profiles':[{'episode':i+1,'motifs':[name for name,flag in zip(names,row) if flag]} for i,row in enumerate(x)],
                  'warning':'Exploratory hypothetical annotated profiles; not predicted paintings or attribution.'}
            (out/'scenario32.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n');break
        target=y[13*(t-1):13*t]
        rare=past.mean(0)<.05
        # One-step predictions only use rows before each target episode, unlike rollout.
        context=np.stack([y[13*(t-1)+i-13:13*(t-1)+i] for i in range(13)])
        fixed=np.broadcast_to((past.sum(0)+.5)/(len(past)+1),target.shape); moving=(context.sum(1)+.5)/14
        pp=[np.vstack([ep_prob(m,context[i:i+1],i)[0] for i in range(13)]) for m in eps]
        ps={'logistic':pp[ep_i],'historical':fixed,'last13':moving}
        e={k:losses(p,target,rare) for k,p in ps.items()}
        ycount=target.sum(0); preds={'six':13*sp,'historical':13*past.mean(0),'previous':past[-13:].sum(0)}
        lo=betabinom.ppf(.025,13,aa,bb);hi=betabinom.ppf(.975,13,aa,bb)
        season={k:{'mae':count_mae(v,ycount)} for k,v in preds.items()}
        if t>=11:
            for j,name in enumerate(names):
                per_motif.append((t,name,*[round(float(((v[:,j]-target[:,j])**2).mean()),8) for v in ps.values()],int(ycount[j]),*[round(float(v[j]),8) for v in preds.values()]))
        sim_scores={k:eval_sim(v,target,past,sp) for k,v in sims.items()}
        sim_scores['selected_combo']=sim_scores[chosen];sim_scores['selected_iid']=sim_scores[iid]
        row={'season_id':t,'selected':{'episode':ep_i,'season':s_i,'weight':w_i},'episode':e,'season':season,'rollout':sim_scores,
             'season_interval':{'coverage':float(np.mean((lo<=ycount)&(hi>=ycount))),'width':float((hi-lo).mean())},
             'inner_episode':[losses(p,target,rare)['brier'] for p in pp],
             'inner_season':[float(np.abs(13*a/(a+b)-ycount).mean()) for a,b in ss],
             'inner_combo':[sim_scores['combo'+str(int(w*100))]['mae'] for w in WEIGHTS]}
        history.append(row);print(f'S{t:02}: episode {ep_i} / season {s_i} / mix {w_i} ({time.monotonic()-start:.1f}s)',flush=True)
    outer=[r for r in history if 11<=r['season_id']<=30]; s31=history[-1]
    agg={k:aggregate(outer,k) for k in ['episode','season','rollout']}
    checks={}
    for sect,cand,refs,metric,threshold in [('episode','logistic',['historical','last13'],'brier',.05),('season','six',['historical','previous'],'mae',.10),('rollout','selected_combo',['episode','season'],'mae',.05)]:
        cmp=comparison(outer,sect,cand,refs,metric);passed=all(v['improvement'] is not None and v['improvement']>=threshold and v['diff_ci'][0]>0 for v in cmp.values())
        checks[sect]={'primary':cmp,'primary_pass':passed}
    e=agg['episode']; rr=agg['rollout'];s=agg['season']
    checks['episode']['secondary_pass']=bool(all(e['logistic'][m]<=1.05*min(e[k][m] for k in ['historical','last13']) for m in ['log_loss','rare_brier']))
    checks['season']['s31_pass']=bool(all(s31['season']['six']['mae']<s31['season'][k]['mae'] for k in ['historical','previous']))
    co=rr['selected_combo']; emp=rr['empirical']; iid=rr['selected_iid']
    checks['rollout']['brier_pass']=bool(co['brier']<=1.02*min(rr[k]['brier'] for k in ['episode','season']))
    checks['generator']={'pair_pass':bool(co['pair_mae']<=.95*iid['pair_mae'] and co['pair_mae']<=1.05*emp['pair_mae']),
                        'diversity_pass':bool(co['diversity_error']<=emp['diversity_error']+.02)}
    checks['episode']['pass']=checks['episode']['primary_pass'] and checks['episode']['secondary_pass']
    checks['season']['pass']=checks['season']['primary_pass'] and checks['season']['s31_pass']
    checks['rollout']['pass']=checks['rollout']['primary_pass'] and checks['rollout']['brier_pass']
    checks['generator']['pass']=all(checks['generator'].values())
    summary={'outer_origins':20,'simulations_per_origin_model':N,'aggregate':agg,'checks':checks,'season_interval':{m:float(np.mean([r['season_interval'][m] for r in outer])) for m in ['coverage','width']},'holdout31':s31,'all_origins':history,'runtime_seconds':time.monotonic()-start}
    (out/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    for file,header,rows in [('forecast.csv',['season','position','model','motif','probability'],forecasts),('loss_by_motif.csv',['season','motif','brier_logistic','brier_historical','brier_last13','observed_count','season_six','season_historical','season_previous'],per_motif)]:
        with (out/file).open('w',newline='') as f: writer=csv.writer(f,lineterminator='\n');writer.writerow(header);writer.writerows(rows)
    print(json.dumps({'aggregate':agg,'checks':checks,'runtime_seconds':summary['runtime_seconds']},indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);a=p.parse_args();run(a.root,a.out)
