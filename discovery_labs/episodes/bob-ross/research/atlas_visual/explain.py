"""Rebuild the atlas contributions with python -B explain.py NEW_OUTPUT.json"""
import sys,json
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'research/t30'))
import surprise as t
report=json.loads((root/'research/t30/results/report.json').read_text(encoding='utf8'))
D={'rare':{key:{m:[(a['title'],a['episode'],a['score']) for a in data['top10']]
                 for m,data in val['tops'].items()}
           for key,val in report['variants'].items()}}
out={}
checks=0
for key,rows,defs in t.read(root):
    mat=np.array([[float(any(int(r[c]) for c in cs)) for cs in defs.values()] for r in rows])
    ids=[r['EPISODE'] for r in rows]
    info={'labels':list(defs),'items':{}}
    for code in sorted({'S03E10'}|{item[1] for l in D['rare'][key].values() for item in l}):
        j=ids.index(code)
        q=mat[j]
        data=np.delete(mat,j,axis=0)
        m,parent,c0,c1,_=t.fit(data)
        prob=np.r_[m[0],np.where(q[parent],c1,c0)]
        tree=-np.log(np.where(q,prob,1-prob))
        ind=-np.log(np.where(q,m,1-m))
        both=mat@q
        union=mat.sum(1)+q.sum()-both
        dist=1-np.divide(both,union,out=np.ones_like(both),where=union!=0)
        near=sorted([k for k in range(len(rows)) if k!=j],key=lambda k:(dist[k],ids[k]))[:5]
        scores={'tree':tree.sum(),'independent':ind.sum(),'jaccard5':dist[near].mean()}
        for method,items in D['rare'][key].items():
            if method=='count': continue
            for _,episode,value in items:
                if episode==code:
                    assert abs(scores[method]-value)<1e-8,(key,code,method,scores[method],value)
                    checks+=1
        info['items'][code]=dict(title=rows[j]['TITLE'].strip('"').title(),q=q.astype(int).tolist(),
            parent=[-1]+parent.tolist(),tree=tree.round(10).tolist(),independent=ind.round(10).tolist(),
            near=[[ids[k],rows[k]['TITLE'].strip('"').title(),int(both[k]),int(union[k]),dist[k],np.flatnonzero(mat[k]).tolist()] for k in near])
    out[key]=info
assert checks==120
print(checks)
with Path(sys.argv[1]).open("x",encoding="utf8") as f:
    json.dump(out,f,allow_nan=False,sort_keys=True,separators=(',',':'))
