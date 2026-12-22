"""Chronology of broadcast seasons. Usage: python -B chronology.py EPISODE NEW_OUTPUT"""
import sys,json,itertools
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'t25'))
from temporal import read_inputs,write_csv
from pca import matrix,FAMILIES
rows,defs=read_inputs(Path(sys.argv[1]))
out=Path(sys.argv[2]);out.mkdir()
blocks=np.array_split(np.arange(1,32),5)
def ridge(x,y,z,a):
    u=x-x.mean(0)
    return y.mean()+(z-x.mean(0))@np.linalg.solve(u.T@u+a*np.eye(x.shape[1]),u.T@(y-y.mean()))
def bootstrap(a):
    rng=np.random.default_rng(20261222)
    idx=(rng.integers(0,len(a),(2000,(len(a)+2)//3,1))+np.arange(3))%len(a)
    return np.quantile(np.asarray(a)[idx.reshape(2000,-1)[:,:len(a)]].mean(1),[.025,.975]).tolist()
def test(data,cols):
    x=matrix(data,cols);y=np.array([int(r['EPISODE'][1:3]) for r in data])
    folds=[];pred=[];pairs=[];gains=[];interior=[]
    for i,b in enumerate(blocks):
        te=np.isin(y,b);tr=~te
        def loss(a):
            return np.mean([np.abs(ridge(x[tr&~v],y[tr&~v],x[v],a)-y[v]).mean() for j,bb in enumerate(blocks) if j!=i for v in [np.isin(y,bb)]])
        a=min([.1,1,10,100,1000],key=loss)
        p=ridge(x[tr],y[tr],x[te],a);t=y[te];ref=np.median(y[tr])
        ranks=[]
        for s,h in itertools.combinations(b,2):
            d=p[t==h,None]-p[t==s]
            ranks.append(float(((d>1e-10)+.5*(abs(d)<=1e-10)).mean()))
        if 0<i<4:
            pairs.extend(ranks);interior.extend(zip(t,p,np.full(len(t),ref)))
            gains.extend([np.mean(abs(t[t==s]-ref)-abs(t[t==s]-p[t==s])) for s in b])
        folds.append([int(b[0]),int(b[-1]),a,float(abs(p-t).mean()),float(abs(t-ref).mean()),float(np.mean(ranks)),float(spearmanr(t,p).statistic)])
        pred.extend([[data[j]['EPISODE'],i+1,int(yy),float(pp),float(ref)] for j,yy,pp in zip(np.where(te)[0],t,p)])
    t,p,ref=np.array(interior).T
    gain=1-abs(t-p).mean()/abs(t-ref).mean()
    # Resample entire held-out folds, retaining the dependence between pairs.
    rng=np.random.default_rng(20261222)
    ci=np.quantile(np.array([v[5] for v in folds[1:4]])[rng.integers(0,3,(2000,3))].mean(1),[.025,.975])
    cm=np.zeros((3,3),int)
    np.add.at(cm,(np.digitize(t,[10.5,20.5]),np.digitize(p,[10.5,20.5])),1)
    return dict(n=len(y),folds=folds,interior_n=len(t),mae=float(abs(t-p).mean()),median_mae=float(abs(t-ref).mean()),gain=float(gain),gain_ci_seasons=bootstrap(gains),rank=float(np.mean(pairs)),rank_ci=ci.tolist(),matrix=cm.tolist(),passed=bool(gain>=.10 and np.mean(pairs)>=.6 and ci[0]>.5)),pred
host=[r for r in rows if r['GUEST']=='0']
result={}
for label,data,cols in [('host',host,defs),('all',rows,defs),('credit',[r for r in host if r['EPISODE']!='S29E06'],defs),('zeros',[r for r in host if r['EPISODE'] not in ('S09E10','S15E04','S26E10')],defs),('families',host,FAMILIES)]:
    result[label],pred=test(data,cols)
    write_csv(out/(label+'.csv'),['episode','fold','season','prediction','median'],pred)
    print(label,result[label]['gain'],result[label]['rank'])
x=matrix(host,FAMILIES); seasons=np.array([int(r['EPISODE'][1:3]) for r in host])
for std in (True,False):
    z=(x-x.mean(0))/(x.std(0) if std else 1)
    v=np.linalg.svd(z,full_matrices=False)[2][:3]
    c=np.array([z[seasons==i].mean(0)@v.T for i in range(1,32)])
    d=np.linalg.norm(c[:,None]-c[None,:],axis=2)
    def contrast(m):
        return m[np.triu_indices(31,10)].mean()-np.diag(m,1).mean()
    rng=np.random.default_rng(20261222)
    null=np.array([contrast(d[np.ix_(p,p)]) for p in (rng.permutation(31) for _ in range(1000))])
    result['centroids_'+str(std)]=dict(diff=float(contrast(d)),p=float((1+(null>=contrast(d)).sum())/1001),null95=float(np.quantile(null,.95)),points=c.tolist())
(out/'report.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(result['host'],[(k,v['diff'],v['p']) for k,v in result.items() if 'centroids' in k])
