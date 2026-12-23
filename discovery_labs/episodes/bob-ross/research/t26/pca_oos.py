"""Additional PCA utility: reconstruction and neighborhood preservation on later seasons."""
import argparse, json, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'t25'))
from temporal import read_inputs, block_interval
from pca import FAMILIES,matrix,fit

SEED=20261222
def error(z,v):
    return float(np.sum((z-(z@v.T)@v)**2)/np.sum(z*z))
def topk(a,b,k=10):
    d=((a[:,None,:]-b[None,:,:])**2).sum(axis=2)
    # deterministic index ties; rows sorted by episode ID.
    return np.argsort(np.round(d,12),axis=1,kind='stable')[:,:k]
def jaccard(a,b):
    return float(np.mean([len(set(u)&set(v))/len(set(u)|set(v)) for u,v in zip(a,b)]))
def run(root,out):
    started=time.monotonic(); rows,_=read_inputs(root)
    rows=sorted([r for r in rows if r['GUEST']=='0'],key=lambda r:r['EPISODE'])
    seasons=np.array([int(r['EPISODE'][1:3]) for r in rows]); x=matrix(rows,FAMILIES)
    records=[]
    for t in range(11,32):
        train=x[seasons<t];test=x[seasons==t]
        for std in (False,True):
            eig,v,_,mean,scale,_=fit(train,std,direct=True)
            tr=(train-mean)/scale; te=(test-mean)/scale
            nearest=topk(te,tr); rng=np.random.default_rng(SEED+t)
            for k in (2,3):
                vk=v[:k]; observed=error(te,vk); random=[]
                for _ in range(100):
                    q,_=np.linalg.qr(rng.normal(size=(x.shape[1],k)))
                    random.append(error(te,q.T))
                records.append({'origin':t,'n_train':len(train),'n_test':len(test),'standardized':std,'rank':k,
                                'normalized_error':observed,'random_error':float(np.mean(random)),
                                'neighbor_jaccard':jaccard(nearest,topk(te@vk.T,tr@vk.T)),
                                'train_variance':float(eig[:k].sum()/eig.sum())})
    aggregate=[]
    for std in (False,True):
        for k in (2,3):
            r=[v for v in records if v['origin']<31 and v['rank']==k and v['standardized']==std]
            a=np.array([v['normalized_error'] for v in r]);b=np.array([v['random_error'] for v in r])
            j=float(np.mean([v['neighbor_jaccard'] for v in r]));improvement=float((b.mean()-a.mean())/b.mean());ci=block_interval(b-a)
            aggregate.append({'standardized':std,'rank':k,'error':float(a.mean()),'random_error':float(b.mean()),'relative_gain':improvement,'diff_ci':ci,'neighbor_jaccard':j,
                              'pass_reconstruction':bool(improvement>=.10 and ci[0]>0),'pass_neighborhood':j>=.30})
    data={'records':records,'aggregate':aggregate,'runtime_seconds':time.monotonic()-started,'population':'381 GUEST=0 (episodic flag, not verified authorship)','baseline':'training mean / 100 random orthonormal subspaces'}
    out.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n'); print(json.dumps(aggregate,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);a=p.parse_args();run(a.root,a.out)
