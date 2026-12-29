"""Datos reales para las animaciones (solo lectura del repo). Misma receta de familias que research/t25/pca.py."""
import csv, json
from pathlib import Path
import numpy as np
import os
EP = Path(os.environ.get('ROSS_EPISODIO', Path(__file__).resolve().parents[4]))
FAMILIES={"arboles":["TREE","TREES"],"montanas":["MOUNTAIN","MOUNTAINS","SNOWY_MOUNTAIN"],"lagos":["LAKE","LAKES"],"rios":["RIVER"],"mar":["OCEAN"],"nieve":["SNOW","SNOWY_MOUNTAIN"],"cascadas":["WATERFALL"],"estructuras":["STRUCTURE"],"nubes":["CLOUDS"],"rocas":["ROCKS"],"sol":["SUN"],"flores":["FLOWERS"]}
ETIQ={"arboles":"árboles","montanas":"montañas","lagos":"lagos","rios":"ríos","mar":"mar","nieve":"nieve","cascadas":"cascadas","estructuras":"construcciones","nubes":"nubes","rocas":"rocas","sol":"sol","flores":"flores"}
def rows():
    with (EP/'data/elements-by-episode.csv').open(newline='',encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def motifs29():
    d={}
    with (EP/'research/experiments/br17/data/content_dictionary.csv').open(newline='') as f:
        for r in csv.DictReader(f):
            if r['primary']: d.setdefault(r['primary'],[]).append(r['original'])
    return dict(sorted(d.items()))
def title(r): return r['TITLE'].strip('"')
def matrix(rs,defs): return np.array([[int(any(int(r[c]) for c in cols)) for cols in defs.values()] for r in rs],float)
def fit(x,std=True):
    avg=x.mean(0); sd=x.std(0); scale=np.where(sd>0,sd,1) if std else np.ones_like(avg)
    z=(x-avg)/scale
    eig,v=np.linalg.eigh(z.T@z/(len(x)-1)); eig=np.maximum(eig[::-1],0); v=v[:,::-1].T.copy()
    v*=np.sign(v[np.arange(len(v)),np.argmax(abs(v),axis=1)])[:,None]
    return eig,v,z@v.T
def host(rs): return [r for r in rs if not any(r.get(c)=='1' for c in ('GUEST','STEVE_ROSS','DIANE_ANDRE'))]
if __name__=='__main__':
    rs=rows(); h=host(rs); print('total',len(rs),'host',len(h))
    print('PERSON=1',[ (r['EPISODE'],title(r)) for r in rs if r['PERSON']=='1'])
    t=[r for r in rs if r['TREE']=='1']; print('TREE',len(t),'with TREES',sum(r['TREES']=='1' for r in t), sum(r['TREES']=='1' for r in t)/len(t))
    x=matrix(h,FAMILIES); eig,v,s=fit(x,True)
    print('var',np.round(eig/eig.sum(),3)[:6])
    for i in range(5): print('PC',i+1,sorted(zip(np.round(v[i],2),list(FAMILIES)),key=lambda z:z[0]))
    m=motifs29(); X=matrix(rs,m).astype(bool)
    inter=X.astype(int)@X.T.astype(int); un=X.sum(1)[:,None]+X.sum(1)[None,:]-inter
    D=np.where(un>0,1-inter/np.maximum(un,1),0.0); mean=D.mean(1); o=np.argsort(mean)
    print('medoid 403',[(rs[i]['EPISODE'],title(rs[i]),round(mean[i],4)) for i in o[:5]])
    hi=[i for i,r in enumerate(rs) if r in h]; Dh=D[np.ix_(hi,hi)].mean(1); oh=np.argsort(Dh)
    print('medoid host',[(rs[hi[i]]['EPISODE'],title(rs[hi[i]]),round(Dh[i],4)) for i in oh[:5]])
    for e in ('S02E01','S04E02','S03E10','S17E11','S03E08'):
        r=next(r for r in rs if r['EPISODE']==e); print(e,title(r),[k for k,c in m.items() if any(int(r[q]) for q in c)])
