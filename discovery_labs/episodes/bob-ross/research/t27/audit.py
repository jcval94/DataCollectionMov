"""Run from research/t27, passing the episode root and a new output folder."""
import random, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'t25'))
from temporal import read_inputs, write_csv
rows,_=read_inputs(Path(sys.argv[1]))
rows.sort(key=lambda r:r['EPISODE'])
out=Path(sys.argv[2]);out.mkdir()
direct='BOAT BUILDING STRUCTURE BRIDGE DOCK FENCE FARM CABIN BARN MILL WINDMILL LIGHTHOUSE'.split()
ambiguous=['PATH','FIRE']
def has(r,cols):
    return any(int(r[k]) for k in cols)
def report(group):
    return dict(n=len(group),counts={k:sum(int(r[k]) for r in group) for k in direct+ambiguous+['PERSON','PORTRAIT']},
        traces=sum(has(r,direct) for r in group),
        traces_without_figures=sum(has(r,direct) and not has(r,['PERSON','PORTRAIT']) for r in group),
        inclusive=sum(has(r,direct+ambiguous) for r in group))
eligible=[r for r in rows if not has(r,['PERSON','PORTRAIT'])]
assert len(eligible)==399
rng=random.Random(20261222)
sample=[]; key=[]
for flag in (True,False):
    pool=[r for r in eligible if has(r,direct+ambiguous)==flag]
    for r in rng.sample(pool,min(30,len(pool))):
        sample.append(r['EPISODE']);key.append([r['EPISODE'],int(flag),len(pool),min(30,len(pool))/len(pool)])
rng.shuffle(sample)
assert len(set(sample))==60
write_csv(out/'sample.csv',['episode','version','time','figure','source','notes'],[[i,'','','','',''] for i in sample])
write_csv(out/'key.csv',['episode','stratum','N','inclusion_probability'],key)
result={'program':report(rows),'guest_zero':report([r for r in rows if r['GUEST']=='0']),'known_in_sample':'S17E11' in sample}
(out/'counts.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
