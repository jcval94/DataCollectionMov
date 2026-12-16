"""Read-only checks of current merged visual modules and v03; no model fitting."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import hashlib, json, re, sys
from build_hf03 import E, HERE, configs, read, sha

ROOT=E.parents[2]
V=E/'research/visualization'
PAGES=[E/'research_guide.html',V/'integration/cluster_review.html',
       *(V/m/'index.html' for m in ('associations','atlas','clusters','pca','hf-audit')),
       *(E/'human_feedback'/f'HF-{x}/v02/report.html' for x in ('00','01','02')),
       E/'human_feedback/HF-02/v03/report.html', HERE/'report.html',
       E/'research/experiments/br09/annotation_audit/report.html',
       *(ROOT/'discovery_labs/shared/visualization/fixtures'/m/'index.html' for m in ('commerce','mobility'))]
class Page(HTMLParser):
    def __init__(self,file):
        super().__init__();self.ids=[];self.links=[];self.a11y=[];self.lang=None;self.viewport=False
        self.feed(file.read_text())
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='html':self.lang=a.get('lang')
        if tag=='meta' and a.get('name')=='viewport':self.viewport=True
        if tag=='img' and not a.get('alt'):self.a11y.append('image without alt: '+str(a.get('src')))
        if tag in ('a','img','script','link'):
            for key in ('href','src'):
                if a.get(key):self.links.append((tag,a[key]))
        if tag=='img' and a.get('src','').startswith(('http:','https:')):self.a11y.append('remote image '+a['src'])
def resolve_ref(base,ref):
    path=ref.split('#',1)[0];return ROOT/path[5:] if path.startswith('repo:') else base/path
def audit():
    atlas=read(V/'atlas/data/atlas.json')
    known={x['id'] for x in atlas['episodes']}
    records=[];issues=[];external=set()
    for file in PAGES:
        p=Page(file)
        rel=str(file.relative_to(ROOT));bad=[]
        if len(p.ids)!=len(set(p.ids)):bad.append('duplicate IDs')
        if not p.lang or not p.viewport:bad.append('lang or viewport missing')
        bad.extend(p.a11y)
        n=0
        for tag,link in p.links:
            u=urlsplit(link)
            if u.scheme in ('http','https'):
                if tag=='a':external.add(link)
                else:bad.append('external resource: '+link)
                continue
            if u.scheme or u.netloc:continue
            target=(file.parent/unquote(u.path)).resolve() if u.path else file
            n+=1
            if not target.is_file() and not target.is_dir():bad.append('missing: '+link);continue
            if u.fragment and target.suffix=='.html':
                f=unquote(u.fragment)
                if f.startswith('observation=') and target==V/'atlas/index.html':
                    if f.split('=',1)[1] not in known:bad.append('unknown observation: '+link)
                elif f not in Page(target).ids:bad.append('missing anchor: '+link)
        records.append(dict(document=rel,local_links=n,static_issues=bad))
        issues.extend((rel,x) for x in bad)
    manifests=[V/m/'manifest.json' for m in ('associations','atlas','clusters','pca','hf-audit')]
    manifests += [V/'integration/cluster_review_manifest.json',*(E/'human_feedback'/f'HF-{x}/v02/checkpoint.json' for x in ('00','01','02')),E/'human_feedback/HF-02/v03/checkpoint.json']
    manifests += [E/'research/experiments/br09/annotation_audit/manifest.json']
    manifests += list((ROOT/'discovery_labs/shared/visualization/fixtures').glob('*/manifest.json'))
    meta=[]
    for f in manifests:
        m=read(f);bad=[]
        for c in m['charts']:
            target=resolve_ref(f.parent,c['data_source'])
            if not target.is_file() or sha(target)!=c['dataset_hash']:bad.append(c['chart_id']+' hash/source')
            for key in ('chart_path','evidence_ref','code_ref'):
                if not resolve_ref(f.parent,c[key]).is_file():bad.append(c['chart_id']+' '+key)
        meta.append(dict(manifest=str(f.relative_to(ROOT)),charts=len(m['charts']),issues=bad))
    # Compare v03 declared metadata to actual payload; no inferred approvals.
    cp=read(E/'human_feedback/HF-02/v03/checkpoint.json')
    assert cp['charts']==[c['chart'] for c in configs(E/'human_feedback/HF-02/v03/report.html')]
    assert cp['decision_status']=='PENDING' and cp['status']=='DRAFT' and cp['human_approval_ref'] is None
    assert len(cp['user_questions'])==3 and all(q['human_response'] is None for q in cp['user_questions'])
    reg=read(E/'research/execution_registry.json')
    assert reg['HF02']==reg['approval']=='PENDING' and reg['audiovisual']=='BLOCKED'
    assert reg['executions']['BR-09']['o2_publication_status']=='WITHHELD_PENDING_HF02'
    assert read(V/'pca/manifest.json')['charts']==[]
    return dict(scope='STATIC_ONLY; external URLs enumerated, not HTTP-checked; dynamic controls not certified',pages=records,manifests=meta,
                local_issues=issues,external_links=sorted(external),browser='PENDING',reader='NOT_UPDATED')
if __name__=='__main__':
    a=audit();print(json.dumps(a,ensure_ascii=False,indent=2))
    if a['local_issues'] or any(x['issues'] for x in a['manifests']):sys.exit(1)
