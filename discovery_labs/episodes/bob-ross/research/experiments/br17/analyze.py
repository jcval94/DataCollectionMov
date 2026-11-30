#!/usr/bin/env python3
"""BR17 O1, deterministic offline, no O2/O3. Run from any directory."""
import argparse, csv, hashlib, itertools, json, math, statistics, subprocess, sys, tempfile
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
EP=HERE.parents[2]
sys.path.insert(0,str(EP))
from run import load, FEATURES
D=json.loads((HERE/'design.json').read_text())
RAW=EP/'data/elements-by-episode.csv'
DATA=HERE/'data'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.write_text(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n')
def csvout(p,fields,rows):
    with p.open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def check_gate():
    reg=json.loads((EP/'research/execution_registry.json').read_text())
    assert reg['approval']=='PENDING' and reg['HF02']=='PENDING' and reg['audiovisual']=='BLOCKED'
    assert sha(RAW)==D['dataset_sha256']
def dictionary(rows):
    labels=list(rows[0]['flags'])
    groups=D['groups']
    claimed=[v for vals in groups.values() for v in vals]+D['excluded_author']+D['excluded_format']
    assert len(set(claimed))==len(claimed) and set(claimed)<=set(labels)
    content={**groups,**{k:[k] for k in labels if k not in claimed}}
    raw={k:[k] for k in labels if k not in D['excluded_author']+D['excluded_format']}
    return content,raw
def vectors(rows,defs):
    return [sum((1<<j) for j,cols in enumerate(defs.values()) if any(r['flags'][k] for k in cols)) for r in rows]
def jaccard(x,y):
    return Fraction((x^y).bit_count(),(x|y).bit_count()) if x|y else Fraction(0)
def graph(rows,defs):
    labels=list(defs); xs=vectors(rows,defs); n=len(xs)
    ids=[r['id'] for r in rows]; degree=[0]*n; same=[0]*n
    nearest=[None]*n; ties=[[] for _ in xs]; hedges=[]; adj=[set() for _ in xs]
    prev=[sum(bool(x&(1<<k)) for x in xs) for k in range(len(labels))]
    byprofile=defaultdict(list)
    for i,x in enumerate(xs):byprofile[x].append(ids[i])
    for i,j in itertools.combinations(range(n),2):
        h=(xs[i]^xs[j]).bit_count(); d=jaccard(xs[i],xs[j])
        for a,b in ((i,j),(j,i)):
            if nearest[a] is None or d<nearest[a]:nearest[a]=d;ties[a]=[ids[b]]
            elif d==nearest[a]:ties[a].append(ids[b])
        if h==0:same[i]+=1;same[j]+=1
        if h!=1:continue
        k=(xs[i]^xs[j]).bit_length()-1
        degree[i]+=1;degree[j]+=1;adj[i].add(j);adj[j].add(i)
        hedges.append(dict(a=ids[i],b=ids[j],motif=labels[k],prevalence_n=prev[k],prevalence_N=n,jaccard=float(d),season_a=rows[i]['season'],season_b=rows[j]['season'],guest_a=rows[i]['guest'],guest_b=rows[j]['guest']))
    seen=set(); comps=[]
    for i in range(n):
        if i in seen:continue
        comp={i};queue=[i];seen.add(i)
        for j in queue:
            for k in sorted(adj[j]-seen):seen.add(k);comp.add(k);queue.append(k)
        comps.append(sorted(ids[k] for k in comp))
    comps.sort(key=lambda a:(-len(a),a))
    node=[]
    for i,r in enumerate(rows):
        node.append({'id':ids[i],'season':r['season'],'guest':r['guest'],'degree':degree[i],'identical_degree':same[i],'load':xs[i].bit_count(),'zero_source':ids[i] in D['zero_ids'],'profile':[k for j,k in enumerate(labels) if xs[i]&(1<<j)],'nearest_jaccard':float(nearest[i]) if nearest[i] is not None else None,'nearest_ids':ties[i],'nearest_jaccard_has_h1':bool(set(ties[i])&{ids[j] for j in adj[i]}),'nonidentical_nearest_jaccard':None})
        # closest nonidentical also reported: ties exclude identical vectors.
        ds=[(jaccard(xs[i],x),ids[j]) for j,x in enumerate(xs) if x!=xs[i]]
        if ds:
            best=min(v for v,_ in ds); node[-1]['nonidentical_nearest_jaccard']=float(best);node[-1]['nonidentical_nearest_ids']=[k for v,k in ds if v==best]
        else:node[-1]['nonidentical_nearest_ids']=[]
    counts=Counter(e['motif'] for e in hedges)
    seasons=[]
    for s in sorted({r['season'] for r in rows}):
        ii=[i for i,r in enumerate(rows) if r['season']==s]
        covered=sum(degree[i]>0 for i in ii)
        remaining=set(range(n))-set(ii)
        n_loso=len(remaining);covered_loso=sum(bool(adj[i]&remaining) for i in remaining)
        seasons.append({'season':s,'n':len(ii),'covered':covered,'rate':covered/len(ii),'within_edges':sum(e['season_a']==s==e['season_b'] for e in hedges),'loso_n':n_loso,'loso_covered':covered_loso,'loso_rate':covered_loso/n_loso if n_loso else None})
    covered=sum(d>0 for d in degree)
    out={'n':n,'columns':labels,'m':len(labels),'covered':covered,'C':covered/n,'edges_count':len(hedges),'possible_pairs':n*(n-1)//2,
         'identical_pairs':sum(d for d in same)//2,'identical_episodes':sum(d>0 for d in same),'distinct_profiles':len(byprofile),'components':comps,
         'motifs':[{'motif':k,'edges':counts[k],'prevalence_n':prev[i],'prevalence_N':n} for i,k in enumerate(labels)],'seasons':seasons,
         'jaccard_h1_overlap_count':sum(v['nearest_jaccard_has_h1'] for v in node),
         'within_season_edges':sum(e['season_a']==e['season_b'] for e in hedges),'edges':hedges,
         'identical_profiles':[{'ids':v,'profile':[k for j,k in enumerate(labels) if x&(1<<j)]} for x,v in sorted(byprofile.items()) if len(v)>1],'nodes':node}
    assert sum(degree)==2*len(hedges) and sum(counts.values())==len(hedges)
    return out,xs
def diagnostics(chains):
    c=np.asarray(chains,dtype=float); m,n=c.shape
    if np.all(c==c[0,0]):return {'ess':0,'rhat':None,'chain_means':c.mean(1).tolist(),'quality':False,'reason':'statistic constant'}
    halves=np.concatenate([c[:,:n//2],c[:,-n//2:]],axis=0); k=halves.shape[1]
    w=float(np.var(halves,axis=1,ddof=1).mean()); b=k*float(np.var(halves.mean(1),ddof=1)); var=(k-1)/k*w+b/k
    rhat=math.sqrt(var/w) if w>0 else None
    # Geyer initial positive paired autocorrelations across chains (using split-chain variance).
    ac=[]
    for row in halves:
        centered=row-row.mean(); z=np.correlate(centered,centered,'full')[k-1:]/k;ac.append(z)
    ac=np.mean(ac,axis=0); rho=1-(w-ac)/var if var else np.zeros(k);rho[0]=1
    pairs=[]
    for i in range(0,k-1,2):
        pair=float(rho[i]+rho[i+1])
        if pair<=0:break
        pairs.append(min(pair,pairs[-1]) if pairs else pair)
    tau=max(1.,-1+2*sum(pairs));ess=min(m*n,m*n/tau)
    quality=bool(rhat is not None and rhat<=D['null']['rhat_max'] and ess>=D['null']['ess_min'])
    return {'ess':ess,'rhat':rhat,'chain_means':c.mean(1).tolist(),'quality':quality}
def summary(c,obs,n,accepted=True):
    d=diagnostics(c); a=np.array(c).ravel(); quality=d['quality'] and accepted
    p=min(1.,2*min((1+int((a<=obs).sum()))/(len(a)+1),(1+int((a>=obs).sum()))/(len(a)+1))) if quality else None
    return {'observed':obs,'mean':float(a.mean()),'q025':float(np.quantile(a,.025)),'q975':float(np.quantile(a,.975)),'delta':obs-float(a.mean()),'p_two_sided':p,'quality':quality,'diagnostics':d,'n':n}
def bh(items):
    # Include all hypotheses in family; untestable variables get p=1 for adjustment but q remains null.
    order=sorted(range(len(items)),key=lambda i:items[i]['p_two_sided'] if items[i]['p_two_sided'] is not None else 1)
    q=1.
    for rank,i in reversed(list(enumerate(order,1))):
        p=items[i]['p_two_sided'];q=min(q,(p if p is not None else 1)*len(items)/rank)
        items[i]['q_BH']=q if p is not None else None
def null_run(exe,rows,xs,g,seed,mode,key):
    n=len(xs);m=g['m'];o=sum(x.bit_count() for x in xs); cfg=D['null']
    chain=[];accept=[];out=[]
    for c in range(cfg['chains']):
        inputs=f'{n} {m} {seed+c} {cfg["draws_per_chain"]} {o*cfg["burnin_per_one"]} {o*cfg["thin_per_one"]} {mode}\n'+''.join(f'{r["season"]} {x}\n' for r,x in zip(rows,xs))
        proc=subprocess.run([str(exe)],input=inputs,text=True,capture_output=True,check=True)
        a=np.array([[int(v) for v in l.split(',')] for l in proc.stdout.splitlines()],dtype=np.int64)
        assert a.shape==(cfg['draws_per_chain'],3+m)
        if mode==0:accept.append({'attempted':int(a[-1,1]),'accepted':int(a[-1,2]),'rate':float(a[-1,2]/a[-1,1])})
        chain.append(a)
        for t,row in enumerate(a):out.append({'chain':c+1,'draw':t+1,'covered':int(row[0]),'attempted':int(row[1]),'accepted':int(row[2])})
    csvout(DATA/f'null_{key}.csv',['chain','draw','covered','attempted','accepted'],out)
    arr=np.array(chain); valid=(mode==1 or all(a['rate']>=cfg['acceptance_min'] for a in accept))
    result=summary(arr[:,:,0],g['covered'],n,valid)
    result.update({'mode':'fixed-row-column-season' if mode==0 else 'column-season-only','seed':seed,'acceptance':accept,'burnin_attempts':o*cfg['burnin_per_one'] if mode==0 else 0,'thinning_attempts':o if mode==0 else 0,'draws':len(out),'histogram':dict(sorted(Counter(arr[:,:,0].ravel().tolist()).items())),'delta_pp':100*result['delta']/n})
    if key=='host_content':
        secondary=[]
        for j,mo in enumerate(g['motifs']):
            s=summary(arr[:,:,3+j],mo['edges'],n,valid);s['motif']=mo['motif'];secondary.append(s)
        bh(secondary);result['secondary']=secondary
    return result
def audit_labels(rows,defs,raw):
    labels=list(rows[0]['flags']); mapping={c:k for k,cols in defs.items() for c in cols}
    records=[]
    for c in ['EPISODE','TITLE']+labels:
        reason='metadato; no motivo' if c in ['EPISODE','TITLE'] else 'autoría, no contenido' if c in D['excluded_author'] else 'marco/formato, no contenido' if c in D['excluded_format'] else 'agrupación semántica OR predefinida' if mapping[c]!=c else 'contenido conservado'
        records.append({'original':c,'primary':mapping.get(c,''),'reason':reason,'support_403':sum(r['flags'][c] for r in rows) if c in labels else ''})
    csvout(DATA/'content_dictionary.csv',list(records[0]),records)
    audits=[]
    for a,b in itertools.combinations(labels,2):
        ca=sum(r['flags'][a] for r in rows);cb=sum(r['flags'][b] for r in rows);ab=sum(r['flags'][a] and r['flags'][b] for r in rows)
        if ab==ca or ab==cb or (max(ca,cb)>0 and ab/max(ca,cb)>=.9):
            audits.append({'a':a,'b':b,'a_n':ca,'b_n':cb,'both_n':ab,'a_implies_b':ca>0 and ab==ca,'b_implies_a':cb>0 and ab==cb,'equal_nonconstant':0<ca<len(rows) and ca==cb==ab,'note':'No implica sinonimia ni dependencia causal; no eliminar por dato observado.'})
    csvout(DATA/'redundancy_audit.csv',list(audits[0]),audits)
    return records
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--authorize-o1',action='store_true',required=True);args=parser.parse_args()
    check_gate();rows,digest=load();assert digest==D['dataset_sha256']
    rows=sorted(rows,key=lambda r:r['id']);host=[r for r in rows if not r['guest']];guest=[r for r in rows if r['guest']];complete=[r for r in host if r['id'] not in D['zero_ids']]
    assert (len(rows),len(host),len(complete),len(guest))==(403,381,378,22)
    defs,raw=dictionary(rows);DATA.mkdir(exist_ok=True);audit_labels(rows,defs,raw)
    scenarios=[('host_content',host,defs),('complete_content',complete,defs),('guest_content',guest,defs),('host_families',host,FEATURES),('complete_families',complete,FEATURES),('host_raw',host,raw),('complete_raw',complete,raw)]
    results={};nulls={}
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'null'; subprocess.run(['g++','-O3','-std=c++17',str(HERE/'null.cpp'),'-o',str(exe)],check=True)
        for i,(key,pop,representation) in enumerate(scenarios):
            graph_data,xs=graph(pop,representation);results[key]=graph_data
            print(key,graph_data['covered'],graph_data['n'],graph_data['edges_count'],flush=True)
            if key in ('host_content','complete_content','host_families','complete_families'):
                nulls[key]=null_run(exe,pop,xs,graph_data,D['seed']+100*i,0,key)
                print('null',key,nulls[key]['delta_pp'],nulls[key]['p_two_sided'],nulls[key]['diagnostics'],flush=True)
            if key in ('host_content','complete_content'):
                alt=key+'_column_only';nulls[alt]=null_run(exe,pop,xs,graph_data,D['seed']+100*i+50,1,alt)
    # CSV of every primary edge, all exact classes, and node degrees. Full JSON keeps all sensitivities.
    g=results['host_content'];csvout(DATA/'unique_edges.csv',list(g['edges'][0]),g['edges'])
    csvout(DATA/'nodes.csv',['id','season','guest','degree','identical_degree','load','zero_source','nearest_jaccard','nearest_ids'],[{k:(';'.join(v) if isinstance(v,list) else v) for k,v in r.items() if k in ['id','season','guest','degree','identical_degree','load','zero_source','nearest_jaccard','nearest_ids']} for r in g['nodes']])
    dump(DATA/'identical_profiles.json',g['identical_profiles']);dump(DATA/'null_diagnostics.json',nulls)
    dump(DATA/'results.json',{'dataset_sha256':digest,'definitions':{'content':defs,'families':FEATURES,'raw':raw},'scenarios':results})
if __name__=='__main__':main()
