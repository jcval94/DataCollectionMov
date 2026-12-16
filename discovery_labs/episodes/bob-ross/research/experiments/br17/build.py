"""Presentation-only builder. Consume archived O1 results; no model fitting."""
import hashlib,json,html,sys
from pathlib import Path
from collections import defaultdict
HERE=Path(__file__).resolve().parent
EP=HERE.parents[2];REPO=EP.parents[2]; DATA=HERE/'data'
sys.path.insert(0,str(REPO/'discovery_labs/shared/visualization'))
from report_views import assets,scripts,figure,escape,json_text
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def table(rows,headers):
    return '<div class="tablewrap"><table><thead><tr>'+''.join(f'<th>{escape(h)}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{escape(v)}</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def pct(x):return f'{100*x:.1f}%'
def num(x):return 'No estimable' if x is None else f'{x:.5g}'
LABELS={'host_content':'29 motivos · 381 anfitrión','complete_content':'29 motivos · 378 sin tres ceros','guest_content':'29 motivos · 22 invitados, separados','host_families':'12 familias · 381 anfitrión','complete_families':'12 familias · 378 sin tres ceros','host_raw':'48 etiquetas · 381 anfitrión','complete_raw':'48 etiquetas · 378 sin tres ceros'}
def main():
    result=read(DATA/'results.json'); nuls=read(DATA/'null_diagnostics.json');rank=read(DATA/'nearest_hamming.json'); g=result['scenarios']['host_content']; n=nuls['host_content']
    atlasfile=EP/'research/visualization/atlas/data/atlas.json'; atlas=read(atlasfile); assert atlas['datasetHash']==result['dataset_sha256']
    atlasdata={r['id']:{k:r[k] for k in ['title','tags','author','zero']} for r in atlas['episodes']}
    charts=[]
    def chart(id,title,rows,fields,domain,unit,den,baseline,uncertainty,alt,adversarial=False):
        context=dict(population='BR-17 · población indicada en cada tabla',n=381,denominator=den,unit=unit,baseline=baseline,uncertainty=uncertainty,reference_value=0)
        c=dict(chart_id=id,title=title,question_id='BR-17',type='bar',chart_path='index.html',data_source='data/results.json',dataset_hash=sha(DATA/'results.json'),evidence_ref='data/results.json',code_ref='build.py',alt_text=alt,rights_status='DATA_ONLY',mobile_checked=False,desktop_checked=False,adversarial=adversarial,**{k:v for k,v in context.items() if k!='reference_value'})
        conf=dict(chart=c,spec=dict(type='bar',label='label',value='value',valueDomain=domain,valueLabel=unit),fields=[dict(key='id',label='ID')]+[dict(key=k,label=v) for k,v in fields],views=[dict(id='all',label='Censo / comparación',context=context,rows=rows)],inspectorFields=[k for k,_ in fields])
        charts.append(conf);return figure(conf)
    sens=chart('br17-representation','Cobertura con vecino Hamming = 1',[
        dict(id=k,label=LABELS[k],value=round(100*z['C'],3),covered=z['covered'],n=z['n'],edges=z['edges_count'],identical=z['identical_pairs']) for k,z in result['scenarios'].items()],
        [('label','Representación'),('value','Cobertura %'),('covered','Con vecino'),('n','N'),('edges','Aristas H1'),('identical','Pares H0')],[0,100],
        'Cobertura (%)','N por fila; invitados no se mezclan','0–100%','Censo exacto; diferente granularidad','El porcentaje crece al reducir las dimensiones. La comparación no valida similitud visual.',True)
    mrows=[dict(id=v['motif'],label=v['motif'],value=v['edges'],share=round(100*v['edges']/g['edges_count'],2),prev=v['prevalence_n']) for v in sorted(g['motifs'],key=lambda v:(-v['edges'],v['motif']))]
    motifs=chart('br17-motifs','Motivo discrepante por arista primaria',mrows,[('label','Motivo'),('value','Aristas'),('share','% de aristas'),('prev','Prevalencia n/381')],[0,max(v['value'] for v in mrows)],'Aristas H1',f"{g['edges_count']} aristas de 381 episodios",'Cero aristas','Conteos observados; aristas dependientes','Nubes, montañas, arbustos y pasto lideran. Motivos agrupados no son etiquetas originales independientes.')
    seasons=chart('br17-seasons','Cobertura H1 por temporada',[
        dict(id=str(z['season']),label='T'+str(z['season']).zfill(2),value=round(100*z['rate'],3),covered=z['covered'],n=z['n'],within=z['within_edges']) for z in g['seasons']],
        [('label','Temporada'),('value','% con vecino'),('covered','Con vecino'),('n','N'),('within','Aristas internas')],[0,100],'Cobertura (%)','N anfitrión elegible de cada temporada','0–100%','Censo, sin contraste de concentración O2','Cobertura global por temporada del episodio. No caracteriza años de creación.',True)
    # Histogram on a fixed x scale with observed line; exact null data, SVG responsive.
    hist={int(k):v for k,v in n['histogram'].items()};lo=min(hist)//5*5;hi=max(g['covered'],max(hist));maxY=max(hist.values());W=680;H=255
    def X(x):return 48+(W-76)*(x-lo)/(hi-lo+1)
    def Y(y):return 205-160*y/maxY
    bars=''.join(f'<rect x="{X(x):.2f}" y="{Y(cnt):.2f}" width="{(W-76)/(hi-lo+1)*.9:.3f}" height="{205-Y(cnt):.2f}" fill="#699a94"><title>{x} episodios: {cnt} muestras</title></rect>' for x,cnt in sorted(hist.items()))
    ticks=''.join(f'<text x="{X(v):.2f}" y="224" font-size="11" text-anchor="middle">{v}</text>' for v in range(lo,hi+1,20))
    nullfig=f'''<figure class="chart" id="br17-null"><figcaption><strong>Distribución nula de episodios con vecino</strong> · 10.000 matrices de 381 × 29; observado={g['covered']} (línea ámbar). Eje X: episodios con H1, eje Y: frecuencia de matrices.</figcaption><svg viewBox="0 0 {W} {H}" role="img" aria-label="Histograma del nulo, centrado cerca de {n['mean']:.1f}, observado {g['covered']} muy por encima"><line x1="48" x2="652" y1="205" y2="205" stroke="#17362d"/><line x1="48" x2="48" y1="45" y2="205" stroke="#17362d"/><text x="42" y="49" text-anchor="end" font-size="11">{maxY}</text><text x="42" y="209" text-anchor="end" font-size="11">0</text>{bars}{ticks}<line x1="{X(g['covered']):.2f}" x2="{X(g['covered']):.2f}" y1="35" y2="205" stroke="#b16e18" stroke-width="3"/><text x="{X(g['covered'])-3:.2f}" y="24" font-size="13" fill="#7b4e0b" text-anchor="end">Observado: {g['covered']}</text><text x="350" y="245" text-anchor="middle" font-size="12">Episodios con al menos un vecino H1</text></svg><p>Nulo: media {n['mean']:.1f}, centrales 95% [{n['q025']:.0f}, {n['q975']:.0f}], diferencia {n['delta_pp']:+.1f} pp. No es un intervalo de confianza del catálogo.</p><details><summary>Frecuencias exactas</summary>{table(sorted(hist.items()),['Episodios','Matrices'])}</details></figure>'''
    # Primary and sensitivity null table.
    nulltable=table([[LABELS.get(k.replace('_column_only',''),k)+(' · solo columnas' if 'column_only' in k else ''),v['observed'],f"{v['mean']:.2f}",f"{v['q025']:.0f}–{v['q975']:.0f}",f"{v['delta_pp']:+.2f}",num(v['p_two_sided']),f"{v['diagnostics']['ess']:.0f}",num(v['diagnostics']['rhat'])] for k,v in nuls.items()],['Modelo nulo / población','Obs.','Media','95% nulo','Δ pp','p bilateral','ESS','R̂'])
    data={'atlas':atlasdata,'scenarios':{}}
    for k,z in result['scenarios'].items():
        adj=defaultdict(list);same=defaultdict(list)
        for e in z['edges']:adj[e['a']].append(e['b']);adj[e['b']].append(e['a'])
        for e in z['identical_profiles']:
            for a in e['ids']:same[a]=[b for b in e['ids'] if a!=b]
        nodes=[]
        for node in z['nodes']:
            ident=node['id'];assert ident in atlasdata
            nodes.append({**node,'h1':adj[ident],'same':same[ident],'hamming_positive_ids':rank[k][ident]['hamming_positive_ids']})
        data['scenarios'][k]={**{a:z[a] for a in ['n','covered','edges_count','identical_pairs']},'label':LABELS[k],'nodes':nodes}
    summary=f"<p><strong>{g['covered']}/{g['n']} ({pct(g['C'])})</strong> de episodios sin invitado tienen al menos un vecino que difiere en exactamente uno de 29 motivos codificados. Hay {g['edges_count']:,} aristas H1 y {g['identical_pairs']} pares H0 aparte; {g['identical_episodes']} episodios tienen algún perfil idéntico. El nulo condicionado espera {n['mean']:.1f} de 381 ({pct(n['mean']/381)}): exceso de {n['delta_pp']:.1f} puntos porcentuales (p={num(n['p_two_sided'])}). La dirección se mantiene al retirar tres ceros; la magnitud cambia mucho con el diccionario: 186/381 con 48 etiquetas crudas y 380/381 con 12 familias, cuyo exceso nulo es solo 3.1 pp. No supera el umbral de 5 pp en la alternativa: evidencia de estructura local, no estilos validados ni gemelos visuales.</p>"
    cards=''.join(f'<div class="card"><span class="big">{v}</span>{escape(l)}<div class="small">{escape(sub)}</div></div>' for v,l,sub in [(f"{g['covered']}/{g['n']}",'Episodios con hermano H1','89.2% · 29 dimensiones'),(str(g['identical_pairs']),'Pares idénticos H0','No se cuentan como aristas H1'),(f"+{n['delta_pp']:.1f} pp",'Exceso sobre nulo condicionado','10.000 matrices, 4 cadenas')])
    top=sorted(g['nodes'],key=lambda r:(-r['degree'],r['id']))[:12]
    detail=f"<p>Red primaria: {len(g['components'])} componentes incluidos aislados; componente mayor {len(g['components'][0])}; {g['n']-g['covered']} aislados. {g['within_season_edges']} de {g['edges_count']} aristas son internas a una temporada. LOSO (omitir cada temporada) deja C entre {pct(min(s['loso_rate'] for s in g['seasons']))} y {pct(max(s['loso_rate'] for s in g['seasons']))}. Hay {g['jaccard_h1_overlap_count']} episodios con algún H1 entre sus vecinos Jaccard más próximos, pues los idénticos y la carga afectan el ranking.</p><h3>Más vecinos H1</h3>"+table([(r['id'],atlasdata[r['id']]['title'],r['degree'],r['identical_degree'],r['load']) for r in top],['ID','Título','Grado H1','Grado H0','Carga'])+"<h3>Contrastes secundarios por motivo (no O2)</h3>"+table([(v['motif'],v['observed'],f"{v['mean']:.2f}",num(v['p_two_sided']),num(v['q_BH'])) for v in sorted(n['secondary'],key=lambda v:-v['observed'])],['Motivo','Aristas observadas','Media nula','p bilateral','q BH'])
    values={'ASSETS':assets(),'SUMMARY':summary,'CARDS':cards,'FIG_SENS':sens,'NULL':nullfig,'NULLTABLE':nulltable,'FIG_MOTIFS':motifs,'FIG_SEASONS':seasons,'DETAIL':detail,'DATA':json_text(data),'INSPECTOR':(HERE/'inspector.js').read_text(),'SCRIPTS':scripts(charts)}
    page=(HERE/'template.html').read_text()
    for k,v in values.items():page=page.replace('__'+k+'__',v)
    (HERE/'index.html').write_text(page)
    # Shared schema metadata for custom evidence visual and inspector.
    cm=dict(charts[0]['chart']);cm.update(chart_id='br17-null',title='Distribución nula C',type='histogram',data_source='data/null_host_content.csv',dataset_hash=sha(DATA/'null_host_content.csv'),evidence_ref='data/null_diagnostics.json',unit='Matrices por cobertura',denominator='10000 matrices × 381 episodios',baseline='C observado',uncertainty='Cuantiles del nulo; no IC de censo',alt_text='Histograma con línea observada a 340',adversarial=True)
    gm=dict(charts[0]['chart']);gm.update(chart_id='br17-egonet',title='Red local e inspector por par',type='network',population='Siete vistas separadas; seleccionar una',n=381,denominator='N depende de vista; grados por episodio',unit='Aristas según clase de distancia',baseline='Hamming=1; Hamming=0 separado',uncertainty='Layout radial no representa distancia; etiquetas, no apariencia',alt_text='Episodio focal y vecinos seleccionables; alternativa lista/CSV y atlas',code_ref='inspector.js')
    manifest={'episode_id':'bob-ross','module_id':'br17','source_commit':'77af440ab8efb83ef2e7fe7957412589c985b298','status':'DRAFT','charts':[c['chart'] for c in charts]+[cm,gm],'limitations':['O1 autorizada por encargo explícito. HF-02 PENDING, O2/O3 no activados, audiovisual BLOCKED. No aprobación científica.','Contenido agrupado OR, pierde tipos; sensibilidad 12 familias y crudas. Datos tabulares CC BY 4.0 solamente.','QA navegador real pendiente si no hay ejecutable. Integración lector pendiente integrador.'],'dataset_sha256':result['dataset_sha256'],'atlas_sha256':sha(atlasfile),'parameters':read(HERE/'design.json'),'files':{str(p.relative_to(HERE)):sha(p) for p in sorted(HERE.rglob('*')) if p.is_file() and p.name!='manifest.json' and '__pycache__' not in p.parts}}
    (HERE/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
