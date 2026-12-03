#!/usr/bin/env python3
"""Read-only independent checks of stored evidence; no model refits/permutation runs."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
from statistics import quantiles
import argparse
import csv
import hashlib
import json
import math
import re
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
E = HERE.parents[2]
R = E / 'research'
MF = 'http://www.w3.org/2000/svg'
NS = {'s': MF}
FAMILIES = {
    'arboles': ('TREE', 'TREES'), 'montanas': ('MOUNTAIN','MOUNTAINS','SNOWY_MOUNTAIN'),
    'lagos': ('LAKE','LAKES'), 'rios': ('RIVER',), 'mar': ('OCEAN',),
    'nieve': ('SNOW','SNOWY_MOUNTAIN'), 'cascadas': ('WATERFALL',),
    'estructuras': ('STRUCTURE',), 'nubes': ('CLOUDS',), 'rocas': ('ROCKS',),
    'sol': ('SUN',), 'flores': ('FLOWERS',),
}

def j(path):
    return json.loads(path.read_text())

def rows(path):
    with path.open(newline='', encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def near(a, b):
    assert math.isclose(float(a), float(b), abs_tol=1e-10, rel_tol=1e-9), (a,b)

def pair(pop, a, b):
    return Counter((a(r), b(r)) for r in pop)

def adjusted_rand(a,b):
    # Hubert-Arabie adjusted Rand, using the contingency table.
    n=len(a)
    choose2=lambda x: x*(x-1)/2
    both=sum(choose2(n) for n in Counter(zip(a,b)).values())
    sa=sum(choose2(n) for n in Counter(a).values())
    sb=sum(choose2(n) for n in Counter(b).values())
    expect=sa*sb/choose2(n)
    return (both-expect)/((sa+sb)/2-expect)

def svg_text(path):
    return [t.text for t in ET.parse(path).findall('.//s:text', NS)]

def chart_bars(path, counts, maximum):
    root=ET.parse(path)
    bars=[r for r in root.findall('.//s:rect',NS) if r.get('height')=='13']
    assert len(bars)==len(counts), path
    for mark,val in zip(bars,counts):
        near(mark.get('width'),550*val/maximum)
    for c in set(counts):
        assert str(c) in svg_text(path)

def run():
    csvpath=E/'data/elements-by-episode.csv'
    raw=rows(csvpath)
    cols=list(raw[0])[2:]
    assert len(raw)==403 and len(cols)==67
    assert all(r[c] in ('0','1') for r in raw for c in cols)
    host=[r for r in raw if r['GUEST']=='0']
    guest=[r for r in raw if r['GUEST']=='1']
    zeros=[r['EPISODE'] for r in raw if not any(r[c]=='1' for c in cols)]
    assert (len(host),len(guest),len({r['EPISODE'] for r in raw}))==(381,22,403)
    assert zeros==['S09E10','S15E04','S26E10']
    marks=sum(int(r[c]) for r in raw for c in cols)
    assert marks==3221
    non_author=[c for c in cols if c not in ('GUEST','STEVE_ROSS','DIANE_ANDRE')]
    assert sum(int(r[c]) for r in raw for c in non_author)==3187
    assert Counter(r['EPISODE'][:3] for r in raw)=={f'S{s:02}':13 for s in range(1,32)}
    aud=j(R/'evidence/data_audit.json')
    assert sha(csvpath)==aud['sha256']
    def packet(h,filename): return E/'human_feedback'/h/'v01'/filename
    hf00=j(packet('HF-00','data/evidence.json'))
    hf01=j(packet('HF-01','data/evidence.json'))
    hf02=j(packet('HF-02','data/evidence.json'))
    o1=j(R/'results/o1_results.json')
    o2=j(R/'progressive_results/br09_o2.json')
    assert hf01['sequence']==o1['BR-14'] and hf01['cluster_k_grid']==o1['BR-09']['k_grid']
    assert hf01['cabin_winter']==o1['BR-07']['cabin_winter']
    assert hf02['legacy_computed_o2']==o2
    top=[]
    ordered=sorted(cols,key=lambda c: -sum(int(r[c]) for r in raw))[:12]
    assert ordered==hf00['columns']
    for i,c in enumerate(ordered):
        h=sum(int(r[c]) for r in host); g=sum(int(r[c]) for r in guest)
        assert h==hf00['host_counts'][i] and g==hf00['guest_counts'][i]
        top.append(dict(tag=c,host_n=h,host_N=381,host_pct=100*h/381,guest_n=g,guest_N=22,guest_pct=100*g/22))
    coverage=Counter(r['independent_status'] for r in rows(R/'evidence/source_claim_matrix.csv'))
    cov=[sum(n for k,n in coverage.items() if k!='PENDING_INDEPENDENT_VERIFICATION' and 'PARTIAL' not in k),
         sum(n for k,n in coverage.items() if 'PARTIAL' in k),coverage['PENDING_INDEPENDENT_VERIFICATION']]
    assert cov==[17,1,36]==[hf00['review_coverage'][k] for k in ['REVISADA','PARCIAL','PENDIENTE']]
    chart_bars(packet('HF-00','charts/top_tags.svg'),[v for t in top for v in (t['host_n'],t['guest_n'])],400)
    chart_bars(packet('HF-00','charts/review_coverage.svg'),cov,54)
    cabin=o1['BR-07']['cabin_winter']
    tab=pair(host,lambda r:int(r['CABIN']),lambda r:int(r['WINTER']))
    aa,bb,cc,dd=(tab[key] for key in ((1,1),(1,0),(0,1),(0,0)))
    assert [aa,bb,cc,dd]==[cabin[k] for k in ('n11','n10','n01','n00')]==[28,40,39,274]
    expected=(aa+bb)*(aa+cc)/len(host)
    near(cabin['expected_n11'],expected)
    near(cabin['lift'],aa/expected); near(cabin['odds_ratio'],aa*dd/(bb*cc))
    # Compare the same fixed snapshot without the three zero rows, not a new analysis.
    near(cabin['complete_case_sensitivity']['lift'],aa/((aa+bb)*(aa+cc)/378))
    by_season=[[r for r in host if r['EPISODE'].startswith(f'S{s:02}')] for s in range(1,32)]
    near(cabin['expected_n11_within_season'],sum(sum(int(r['CABIN']) for r in group)*sum(int(r['WINTER']) for r in group)/len(group) for group in by_season))
    associations=rows(R/'results/associations.csv')
    assert len(associations)==66 and {frozenset([r['motif_a'],r['motif_b']]) for r in associations}=={frozenset(x) for x in combinations(FAMILIES,2)}
    for r in associations:
        a,b=r['motif_a'],r['motif_b']
        f=lambda r,k:int(any(r[c]=='1' for c in FAMILIES[k]))
        t=pair(host,lambda r:f(r,a),lambda r:f(r,b))
        x,y,z,w=(t[k] for k in ((1,1),(1,0),(0,1),(0,0)))
        assert [x,y,z,w]==[int(r[k]) for k in ('n11','n10','n01','n00')]
        assert int(r['n'])==381
        expect=(x+y)*(x+z)/381
        near(r['expected_n11'],expect); near(r['lift'],x/expect)
        assert set(filter(None,r['shared_input_columns'].split(';')))==set(FAMILIES[a])&set(FAMILIES[b])
    # BH q-values reconstructed from saved Fisher p-values; no new inferential fits.
    q=1.0
    for i,r in reversed(list(enumerate(sorted(associations,key=lambda r:float(r['p_fisher_two_sided'])),1))):
        q=min(q,66*float(r['p_fisher_two_sided'])/i)
        near(r['q_bh_66'],q)
    assert sum(float(r['q_bh_66'])<.05 for r in associations)==34

    seq=o1['BR-14']['results']
    seq_checked=[]
    for pop,sel in [('all',raw),('host',host),('host_complete',[r for r in host if r['EPISODE'] not in zeros])]:
        null=rows(R/f'results/sequence_null_{pop}.csv')
        assert len(null)==10000
        stats=[r for r in seq if r['population']==pop]
        by_id={r['EPISODE']:r for r in sel}
        edges=[(r,by_id[following]) for r in sel if int(r['EPISODE'][-2:])<13
               and (following:=r['EPISODE'][:-2]+f"{int(r['EPISODE'][-2:])+1:02}") in by_id]
        for r in stats:
            m=r['motif']
            assert (r['episodes'],r['eligible_edges'])==(len(sel),len(edges))
            t=Counter((a[m],b[m]) for a,b in edges)
            assert [t[k] for k in [('0','0'),('0','1'),('1','0'),('1','1')]]==r['transition_counts_00_01_10_11']
            assert t['1','1']==r['observed_11']
            ex=0.0
            for s in range(1,32):
                prefix=f'S{s:02}'
                rr=[x for x in sel if x['EPISODE'].startswith(prefix)]
                k=sum(int(x[m]) for x in rr); n=len(rr)
                nedge=sum(a['EPISODE'].startswith(prefix) for a,b in edges)
                if n>1: ex+=nedge*k*(k-1)/(n*(n-1))
            near(ex,r['expected_11_exact'])
            samples=[int(x[m]) for x in null]
            near((1+sum(x<=r['observed_11'] for x in samples))/10001,r['p_inhibition'])
            cuts=quantiles(samples,n=40,method='inclusive')
            near(cuts[0],r['null_interval_95'][0]); near(cuts[-1],r['null_interval_95'][1])
        adj=0
        for i,r in enumerate(sorted(stats,key=lambda r:r['p_inhibition'])):
            adj=max(adj,min(1,(4-i)*r['p_inhibition']))
            near(adj,r['p_inhibition_holm'])
            assert not r['supports_H8_inhibition']
        seq_checked.extend(stats)
    seq_path=packet('HF-01','charts/sequence_null.svg')
    seq_svg=ET.parse(seq_path)
    for mark,r in zip([e for e in seq_svg.findall('.//s:line',NS) if e.get('stroke-width')=='12'],seq[:4]):
        near(mark.get('x1'),210+35*r['null_interval_95'][0]); near(mark.get('x2'),210+35*r['null_interval_95'][1])
    for mark,r in zip(seq_svg.findall('.//s:circle',NS),seq[:4]):
        near(mark.get('cx'),210+35*r['expected_11_exact'])
    for mark,r in zip(seq_svg.findall('.//s:path',NS),seq[:4]):
        near(re.match(r'M([0-9.]+),',mark.get('d')).group(1),210+35*r['observed_11'])

    assignments=rows(R/'results/cluster_assignments.csv')
    assert {r['episode'] for r in assignments}=={r['EPISODE'] for r in host}
    a=[int(r['jaccard_k4']) for r in assignments]
    sizes=[Counter(a)[k] for k in range(4)]
    assert sizes==o1['BR-09']['k_grid'][2]['sizes']==[236,106,36,3]
    assert {r['episode'] for r in assignments if r['jaccard_k4']=='3'}==set(zeros)
    chart_bars(packet('HF-01','charts/empty_group.svg'),sizes,250)
    assert all(3 in row['sizes'] and 'S09E10' in row['medoids'] for row in o1['BR-09']['k_grid'])
    changes={}
    for name,col in [('euclidean','euclidean_k4'),('without_tree','without_tree_k4')]:
        b=[int(r[col]) for r in assignments]
        min_changes=min(sum(x!=p[y] for x,y in zip(a,b)) for p in permutations(range(4)))
        ref=o2['aligned_changes_k4'][name]
        assert min_changes==ref['changed_n'] and len(ref['changed_ids'])==min_changes
        mapping=ref['mapping_to_primary']
        assert {r['episode'] for r,x,y in zip(assignments,a,b) if x!=mapping[y]}==set(ref['changed_ids'])
        near(adjusted_rand(a,b),ref['ari']); changes[name]={'changed_n':min_changes,'n':381,'ari':ref['ari']}
    loso=rows(R/'progressive_results/leave_one_season_out.csv')
    assert len(loso)==31 and {int(x['omitted_season']) for x in loso}==set(range(1,32))
    assert all(int(x['changed_n_all_381'])==0 and float(x['ari_all_381'])==1 for x in loso)
    chart_bars(packet('HF-02','charts/assignment_changes.svg'),[179,75,0],381)
    g1=o1['BR-09']['k_grid']; g2=o2['complete_case_grid']
    assert max(g1,key=lambda r:r['silhouette_same_jaccard_space'])['k']==2
    assert max(g2,key=lambda r:r['silhouette_same_jaccard_space'])['k']==3
    cluster_path=packet('HF-02','charts/cluster_sensitivity.svg')
    bars=[x for x in ET.parse(cluster_path).findall('.//s:rect',NS) if x.get('width')=='28']
    for mark,r in zip(bars,g1+g2): near(mark.get('height'),600*r['silhouette_same_jaccard_space'])
    assert seq_path.read_bytes()==(R/'figures/sequence_null.svg').read_bytes()
    assert cluster_path.read_bytes()==(R/'figures/cluster_sensitivity.svg').read_bytes()
    guide=j(R/'guide_build.v4.json')
    # The V4 manifest is immutable; PR #28 expanded the canonical bank.
    # Resolve the original input by its archived bytes, never by the live bank.
    archived = {'research_guide.html': 'research_guide.v4.html',
                'entry_pack/questions_master.json': 'research/visualization/hf-audit/evidence/questions_master.v4.json'}
    for rel,h in (guide['inputs']|guide['outputs']).items():
        assert sha(E/archived.get(rel,rel))==h,rel
    assert sha(R/'render_guide_v4.py')==guide['renderer_sha256']
    for manifest,folder,key in [(j(R/'results/run_manifest.json'),R/'results','output_sha256'),
                                (j(R/'progressive_results/manifest.json'),R/'progressive_results','outputs')]:
        for rel,h in manifest[key].items(): assert sha(folder/rel)==h,rel
    for ident in ('HF-00','HF-01','HF-02'):
        cp=j(packet(ident,'checkpoint.json'))
        assert cp['status']=='DRAFT' and cp['decision_status']=='PENDING' and cp['human_approval_ref'] is None
        assert not any(cp['qa'][x] for x in ('mobile_checked','desktop_checked','keyboard_checked'))
        for c in cp['charts']:
            assert c['dataset_hash']==sha(csvpath)
            assert (packet(ident,'checkpoint.json').parent/c['chart_path']).is_file()
    reg=j(R/'execution_registry.json')
    assert reg['approval']=='PENDING' and reg['HF02']=='PENDING' and reg['audiovisual']=='BLOCKED'
    guide_html=(E/'research_guide.v4.html').read_text()
    points=json.loads(re.search(r'<script type="application/json" id="research-data">(.*?)</script>',guide_html,re.S).group(1))
    assert len(points)==381 and {p['id'] for p in points}=={r['EPISODE'] for r in host}
    assign_by_id={r['episode']:r for r in assignments}
    for p in points:
        r=assign_by_id[p['id']]
        for name in ('jaccard','euclidean','without_tree'):
            assert p[name]==int(r[name+'_k4'])+1
    selected=[r for r in associations if (r['motif_a'],r['motif_b']) in [('lagos','rios'),('rios','cascadas'),('mar','rocas'),('mar','sol'),('montanas','nieve'),('lagos','mar'),('rios','mar'),('mar','flores')]]
    return {'scope':'Independent audit of existing snapshot, stored null draws and assignments; no new experiments, no artistic validation',
            'dataset_sha256':sha(csvpath),'episodes':{'total':403,'host':381,'guest':22,'zero_rows':zeros},
            'positive_marks':{'all_67':marks,'non_author_64':3187},'top_tags':top,'source_coverage_raw_statuses':dict(coverage),
            'source_coverage_grouped':{'reviewed':17,'partial':1,'pending':36},'cabin_winter':cabin,
            'associations':{'n_pairs':66,'q_lt_0_05':34,'selected_examples':selected},
            'sequence':seq_checked,'clusters':{'sizes_k4':sizes,'matching':changes,'loso_runs':31,'loso_changes_each':0,
                'max_k_all':2,'max_k_without_zeros':3,'grid_all':g1,'grid_without_zeros':g2},
            'checked':['CSV counts and IDs','66 pair tables, expected counts, lifts and BH from stored p-values',
                       '12 sequence comparisons from CSV and saved null draws (95% quantiles, Holm)',
                       'k=4 membership and exact matching + ARI from assignments; grid and LOSO recorded values',
                       'six SVG mark geometries against evidence; two guide SVGs identical','guide, O1/O2 output manifest hashes',
                       'HF evidence equality and pending gates','381 inspector payload IDs and assignment values'],
            'not_checked':['bootstrap replicate recomputation','model/permutation refits','historical sources beyond repository','human/visual approval']}

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true',help='Save audit results within evidence/')
    args=parser.parse_args()
    result=run()
    if args.write:
        (HERE/'evidence/numerical_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('PASS: '+ '; '.join(result['checked']))
