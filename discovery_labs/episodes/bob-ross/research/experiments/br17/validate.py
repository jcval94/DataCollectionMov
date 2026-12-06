"""Independent census verification, nearest rankings, and trace reconciliation."""
import csv,itertools,json,math
from fractions import Fraction
from pathlib import Path
import numpy as np
from analyze import HERE,DATA,D,EP,load,dictionary,FEATURES,sha,dump
def verify(save=False):
    rows,_=load();rows=sorted(rows,key=lambda r:r['id'])
    x=json.loads((DATA/'results.json').read_text());null=json.loads((DATA/'null_diagnostics.json').read_text())
    nearest={}
    for key,g in x['scenarios'].items():
        sub=[r for r in rows if (bool(r['guest'])==(key.startswith('guest'))) and (not key.startswith('complete') or r['id'] not in D['zero_ids'])]
        defs=x['definitions'][key.split('_')[-1]]
        # Independent set representation and ordered pair distances.
        prof={r['id']:{k for k,cols in defs.items() if any(r['flags'][c] for c in cols)} for r in sub}
        assert len(prof)==g['n']
        edges=set();same=set();rank={}
        for a,b in itertools.combinations(prof,2):
            dd=prof[a]^prof[b]
            if len(dd)==1:edges.add((a,b,next(iter(dd))))
            if not dd:same.add((a,b))
        assert edges=={(r['a'],r['b'],r['motif']) for r in g['edges']}
        assert len(same)==g['identical_pairs']
        assert len({a for e in edges for a in e[:2]})==g['covered']
        for node in g['nodes']:
            a=node['id']; ds=[(b,len(prof[a]^prof[b]),Fraction(len(prof[a]^prof[b]),len(prof[a]|prof[b])) if prof[a]|prof[b] else Fraction(0)) for b in prof if a!=b]
            h=min(h for _,h,_ in ds); hp=min((h for _,h,_ in ds if h>0),default=None)
            j=min(j for _,_,j in ds)
            jp=min((j for _,h,j in ds if h>0),default=None)
            hn=[b for b,d,_ in ds if d==h]; hpn=[b for b,d,_ in ds if d==hp]
            jn=[b for b,_,d in ds if d==j]; jpn=[b for b,h,d in ds if h and d==jp]
            assert math.isclose(float(j),node['nearest_jaccard']) and jn==node['nearest_ids']
            assert jpn==node['nonidentical_nearest_ids']
            assert node['degree']==sum(d==1 for _,d,_ in ds)
            assert node['identical_degree']==sum(d==0 for _,d,_ in ds)
            rank[a]={'hamming_min':h,'hamming_ids':hn,'hamming_positive_min':hp,'hamming_positive_ids':hpn,'nearest_overlap':bool(set(hn)&set(jn)),'positive_overlap':bool(set(hpn)&set(jpn))}
        nearest[key]=rank
        assert sum(len(c) for c in g['components'])==g['n']
        for s in g['seasons']:
            e=[r for r in g['edges'] if s['season'] not in (r['season_a'],r['season_b'])]
            assert s['loso_covered']==len({a for r in e for a in (r['a'],r['b'])})
    for key,s in null.items():
        with (DATA/f'null_{key}.csv').open() as f:trace=list(csv.DictReader(f))
        vals=np.array([int(r['covered']) for r in trace]);assert len(vals)==10000
        assert math.isclose(vals.mean(),s['mean']) and list(np.quantile(vals,[.025,.975]))==[s['q025'],s['q975']]
        p=min(1,2*min((1+sum(vals<=s['observed']))/(len(vals)+1),(1+sum(vals>=s['observed']))/(len(vals)+1)))
        assert (math.isclose(p,s['p_two_sided']) if s['quality'] else s['p_two_sided'] is None)
    if save:dump(DATA/'nearest_hamming.json',nearest)
    return nearest
if __name__=='__main__':
    z=verify(True)
    for k,r in z.items():print(k,'nearest overlap',sum(v['nearest_overlap'] for v in r.values()),'positive overlap',sum(v['positive_overlap'] for v in r.values()),'N',len(r))
