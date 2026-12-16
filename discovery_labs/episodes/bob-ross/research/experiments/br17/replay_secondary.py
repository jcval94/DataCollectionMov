"""Reproduce per-motif primary null traces using the frozen C++ sampler; verify C trace."""
import csv, subprocess, tempfile, pathlib
from analyze import D, DATA, HERE, load, vectors, dictionary, csvout, check_gate
def main():
    check_gate()
    rows,_=load();rows=sorted(rows,key=lambda r:r['id']);defs,_=dictionary(rows)
    rows=[r for r in rows if not r['guest']];xs=vectors(rows,defs);o=sum(x.bit_count() for x in xs)
    n,m=len(xs),len(defs);cfg=D['null']
    with (DATA/'null_host_content.csv').open() as f:trace=list(csv.DictReader(f))
    out=[]
    with tempfile.TemporaryDirectory() as t:
        exe=pathlib.Path(t)/'null'
        subprocess.run(['g++','-O3','-std=c++17',str(HERE/'null.cpp'),'-o',str(exe)],check=True)
        for chain in range(cfg['chains']):
            inp=f'{n} {m} {D["seed"]+chain} {cfg["draws_per_chain"]} {o*10} {o} 0\n'+''.join(f'{r["season"]} {x}\n' for r,x in zip(rows,xs))
            proc=subprocess.run([str(exe)],input=inp,text=True,capture_output=True,check=True)
            for i,line in enumerate(proc.stdout.splitlines()):
                c,a,b,*v=map(int,line.split(','));row=trace[len(out)]
                assert (int(row['covered']),int(row['attempted']),int(row['accepted']))==(c,a,b)
                out.append({'chain':chain+1,'draw':i+1,**dict(zip(defs,v))})
    assert len(out)==10000
    csvout(DATA/'null_primary_motif_edges.csv',['chain','draw',*defs],out)
if __name__=='__main__':main()
