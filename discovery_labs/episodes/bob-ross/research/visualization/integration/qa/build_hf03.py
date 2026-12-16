"""Build HF-02 v03 from archived evidence; never run or promote an experiment."""
from copy import deepcopy
import hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = HERE.parents[3]
CORE = E.parents[2] / 'discovery_labs/shared/visualization'
sys.path.insert(0, str(CORE))
from report_views import assets, figure, scripts, escape
D = E/'human_feedback/HF-02/v03'
OLD = D.parent/'v02'
BASE = '77af440ab8efb83ef2e7fe7957412589c985b298'

def read(p): return json.loads(p.read_text())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p, d): p.write_text(json.dumps(d, ensure_ascii=False, indent=2, allow_nan=False)+'\n')
def configs(p):
    return json.loads(re.search(r'<script type="application/json" id="adl-report-charts">(.*?)</script>', p.read_text(), re.S)[1])

def build():
    reg = read(E/'research/execution_registry.json')
    assert reg['HF02']==reg['approval']=='PENDING' and reg['audiovisual']=='BLOCKED'
    assert reg['executions']['BR-09']['o2_publication_status']=='WITHHELD_PENDING_HF02'
    cp=deepcopy(read(OLD/'checkpoint.json'))
    assert cp['decision_status']=='PENDING' and cp['human_approval_ref'] is None
    previous=configs(OLD/'report.html')
    source=E/'research/visualization/clusters/index.html'
    grid_source=configs(source)[1]
    # Only k=4, because per-episode membership for other k is not archived.
    size=deepcopy(grid_source)
    size['views']=[v for v in size['views'] if v['id']=='k4']
    assert len(size['views'])==1 and sum(r['value'] for r in size['views'][0]['rows'])==381
    size['chart'].update(chart_id='hf02-v03-k4', title='¿Un grupo de tres es una familia artística?',
                         denominator='381 episodios; k=4', alt_text='Cuatro grupos: 236, 106, 36 y 3 registros. El menor contiene tres filas de 67 ceros; no son cuadros vacíos verificados.')
    grid=deepcopy(previous[0])
    # Fixed theoretical axis rather than magnifying the small differences by line scale.
    grid['spec']={'type':'bar','label':'label','value':'score','valueLabel':'Silhouette (−1 a 1)','valueDomain':[-1,1]}
    for v in grid['views']:
        for r in v['rows']: r['label']=f"k={r['k']}"
    grid['fields'].append({'key':'label','label':'Configuración'})
    grid['chart'].update(chart_id='hf02-v03-grid',type='bar', title='El máximo cambia al retirar tres registros (evidencia histórica retenida)')
    matching=deepcopy(previous[1])
    matching['chart']['chart_id']='hf02-v03-matching'
    matching['spec']['valueDomain']=[0,381]
    charts=[size,grid,matching]
    D.joinpath('data').mkdir(parents=True,exist_ok=True)
    write(D/'data/visual_data.json', {
        'source_commit':BASE,'scope':'O1 archivada y sensibilidad histórica de HF-02 v02 exclusivamente para revisión; sin resultados promovidos',
        'source_sha256':{str(p.relative_to(E)):sha(p) for p in [OLD/'report.html',OLD/'data/visual_data.json',source,E/'research/execution_registry.json']},
        'raw_dataset_sha256':cp['dataset_hash'],'source_charts':charts})
    digest=sha(D/'data/visual_data.json')
    for c in charts:
        ctx=c['views'][0]['context']
        c['chart'].update({k:ctx[k] for k in ('population','n','denominator','unit','baseline','uncertainty')})
        c['chart'].update(chart_path='report.html',data_source='data/visual_data.json',dataset_hash=digest,evidence_ref='data/visual_data.json',
                          code_ref='../../../research/visualization/integration/qa/build_hf03.py',mobile_checked=False,desktop_checked=False,adversarial=True)
    summary=('No hemos descubierto cuatro estilos artísticos. El catálogo de 403 episodios contiene 381 registros sin invitado; '
             'el agrupamiento archivado de estos 381 en cuatro grupos incluye uno de solo tres registros con todas sus etiquetas en cero. '
             'El laboratorio recuperado añade los tamaños y representantes de cinco configuraciones (k=2 a 6, donde k es el número de grupos). '
             'La sensibilidad histórica de segundo orden, todavía retenida, muestra que al retirar esos tres registros el máximo de separación cambia de k=2 a k=3; '
             'cambiar la métrica reasigna 179 de 381 episodios. V03 mejora la lectura y verifica trazabilidad; no calcula nuevos modelos. '
             'Recomendamos resolver la anotación y comparar representaciones antes de decidir si profundizar en agrupamientos y componentes principales (PCA). '
             'La QA en navegador real sigue pendiente; no hay aprobación científica ni permiso de publicación.')
    delta=('V02 mostraba dos controles históricos; V03 incorpora el complemento #29 (O1: primer análisis exploratorio), '
           'explicita tamaños y representantes, recupera el insumo histórico V4 por hash y separa evidencia/decisión/QA. '
           'El banco contiene 17 preguntas; BR-15 a BR-17 siguen como planes. No se incorporan experimentos de ramas paralelas ni del PR #20.')
    surprise=('VERIFIED en datos archivados: a k=4, 236+106+36+3=381. Las tres observaciones S09E10, S15E04 y S26E10 '
              'tienen 67 indicadores en cero. Es una señal de medición, no una categoría artística ni prueba de que la anotación sea errónea.')
    limit=('El CSV codifica etiquetas binarias, no píxeles, colores, emociones, coordenadas ni cuadros físicos. '
           'Solo k=4 dispone de pertenencias por ID; los tamaños de otros k no prueban que los mismos miembros permanezcan juntos. '
           'Las etiquetas de agrupamiento no están alineadas automáticamente. PCA PLAN_ONLY; la sensibilidad O2 anterior sigue retenida. '
           'Sin imágenes autorizadas ni evidencia visual independiente; no certificamos accesibilidad ni interacción mientras falte Chromium.')
    recommendation='Revisar primero las tres anotaciones; después decidir un protocolo acotado de comparación de algoritmos y PCA sin dar por válidos los estilos.'
    questions=[
      dict(id='HF-02-Q1',question='¿Qué línea priorizamos para decidir si hay familias o gradientes?',options=['Auditar ceros y representación; después comparar BR-09/PCA','Priorizar asociaciones BR-07','Aplazar'],
           recommended_option='Auditar ceros y representación; después comparar BR-09/PCA',reason='Bajo esfuerzo inicial; reduce riesgo de confundir codificación y estilo. Los reajustes requieren alcance explícito.',impact_if_postponed='Sin promover O2 ni interpretar vectores PCA.'),
      dict(id='HF-02-Q2',question='¿Autorizamos iniciar búsqueda documental de imágenes o episodios con permisos explícitos para auditar los tres registros?',options=['Buscar evidencia autorizada (sin reutilizar imágenes)','Mantener análisis tabular'],
           recommended_option='Buscar evidencia autorizada (sin reutilizar imágenes)',reason='Esfuerzo moderado y derechos inciertos; distinguir discrepancia de anotación de ausencia real.',impact_if_postponed='Ceros permanecen ambiguos; no se concluye error de anotación.'),
      dict(id='HF-02-Q3',question='Una vez resuelta la QA real, ¿autorizas actualizar el lector privado con este borrador exacto?',options=['Autorizar solo tras QA documentada de la versión exacta','Mantener lector actual'],
           recommended_option='Autorizar solo tras QA documentada de la versión exacta',reason='Bajo esfuerzo técnico posterior; conservar acceso privado, fuentes y versiones; no equivale a RESEARCH_APPROVED.',impact_if_postponed='El lector existente conserva su versión sin sincronizar.')
    ]
    for q in questions:q.update(human_response=None,responded_at=None)
    cp.update(version=3,created_at='2026-11-29',source_commit=BASE,previous_checkpoint='HF-02/v02',status='DRAFT',decision_status='PENDING',human_approval_ref=None,
              executive_summary=dict(summary=summary,delta=delta,surprise=surprise,recommendation=recommendation,limitation=limit),
              changes_since_prior=[dict(description=delta,previous='HF-02/v02',current='HF-02/v03',impact='Revisión de presentación y procedencia, sin nuevo experimento.',evidence_ref='data/visual_data.json')],
              insights=[dict(id='HF-02-I1',headline='Grupo de tres registros sin marcas',status='VERIFIED',how='Contraste de tamaños y pertenencias k=4 con CSV y evidencia O1 archivada.',why='Medimos anotaciones, no estilos.',what_for='Priorizar auditoría de medición antes de ajustar modelos.',limitations=limit,evidence_refs=['data/visual_data.json'])],
              charts=[c['chart'] for c in charts],user_questions=questions,
              recommendation=dict(proposed_action=recommendation,default_action='Mantener evidencia y lector sin cambios. O2/O3 y audiovisual no se activan.',next_action='Resolver QA real y recibir decisiones explícitas.',prerequisites=['QA 360/1280, teclado, tacto, descarga y accesibilidad','Alcance de investigación autorizado por JC','Permisos explícitos para imágenes o sincronizar lector']))
    cp['qa'].update(mobile_checked=False,desktop_checked=False,keyboard_checked=False,references_resolve=True)
    write(D/'checkpoint.json',cp)
    qs=''.join(f'<li><strong>{escape(q["question"])}</strong><p>Opciones: {escape(" / ".join(q["options"]))}. Recomendación: {escape(q["recommended_option"])}. {escape(q["reason"])} Si se pospone: {escape(q["impact_if_postponed"])}</p></li>' for q in questions)
    page=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>HF-02 v03 · Bob Ross · revisión científica</title><style>
    body{{margin:0;background:#f8f5ee;color:#152e34;font:16px/1.6 system-ui,sans-serif}}main{{max-width:1040px;margin:auto;padding:16px}}h1,h2,h3{{line-height:1.25}}h2{{margin-top:32px}}a{{color:#17576a;overflow-wrap:anywhere}}.notice{{background:#f8e7c7;padding:12px;border-left:4px solid #9a502f}}.lead{{font-size:1.1rem}}nav ul{{display:flex;flex-wrap:wrap;gap:12px 20px;list-style:none;padding:0}}:focus-visible{{outline:3px solid #a34b2d}}code{{overflow-wrap:anywhere}}.scroll{{overflow:auto}}table{{border-collapse:collapse;width:100%}}td,th{{padding:7px;border-bottom:1px solid #c3cec8;text-align:left}}
    </style>{assets()}</head><body><main>
    <h1>Bob Ross: ¿familias de paisajes o efecto de cómo los medimos?</h1><p class="notice">HF-02 v03 · 29 noviembre 2026 · DRAFT / decisión humana PENDING · NO publicación</p>
    <section aria-labelledby="summary-title"><p class="lead">Antes de enseñar óleo húmedo sobre húmedo en programas de media hora, Ross sirvió veinte años en la Fuerza Aérea y conoció Alaska. Los paisajes de montañas y nieve tienen un antecedente biográfico, no una ubicación real probada. <em>The Joy of Painting</em> (1983–1994) incluyó invitados como su hijo Steve. El Smithsonian conserva tres versiones de <em>On a Clear Day</em> (1988): estudio, grabación y libro; por eso estudiamos episodios, no todos los lienzos. Ross murió de linfoma en 1995, sin una cronología que permita atribuir cambios pictóricos a enfermedad. La colección, posesión, marca y licencia de reproducción son asuntos distintos. <a href="../../../research/CONTEXT_BRIEF.md">Contexto y fuentes documentadas</a>.</p>
    <h2 id="summary-title">Resumen ejecutivo</h2><p>{escape(summary)}</p></section>
    <nav aria-label="Secciones del informe"><ul><li><a href="#delta">Avances</a></li><li><a href="#sorpresa">Hallazgo</a></li><li><a href="#limites">Límites</a></li><li><a href="#evidencia">Figuras</a></li><li><a href="#decisiones">Decisiones</a></li></ul></nav>
    <section id="delta"><h2>Qué cambió desde v02</h2><p>{escape(delta)}</p><ul><li><a href="../v02/report.html">HF-02 v02, intacta</a> · <a href="../v01/report.html">v01 histórica</a></li><li><a href="../../../research/visualization/clusters/index.html">Laboratorio reconstruido #29</a> · tamaños y representantes reales para k=2…6.</li><li><a href="../../../research/visualization/integration/qa/report.html">Auditoría visual y técnica</a> · evidencia numérica, límites de QA y pruebas.</li></ul></section>
    <section id="sorpresa"><h2>El hallazgo sorprendente</h2><p>{escape(surprise)} Inspecciona <a href="../../../research/visualization/atlas/index.html#observation=S09E10">S09E10</a>, <a href="../../../research/visualization/atlas/index.html#observation=S15E04">S15E04</a> y <a href="../../../research/visualization/atlas/index.html#observation=S26E10">S26E10</a> en el atlas.</p><p>Otra señal archivada: cabañas–invierno coinciden 28 veces de 381 frente a 11.96 bajo independencia global (lift 2.34). Lago–río coincide 3 veces frente a 42.64 esperadas; el control intratemporada de cabañas no se generaliza al resto. <a href="../../../research/visualization/associations/index.html">Ver pares, soporte y contraejemplos</a>. No demuestra intención.</p></section>
    <section id="limites"><h2>Limitaciones y cautelas</h2><p>{escape(limit)}</p><p>Resultado secuencial negativo: ninguna de cuatro pruebas aporta evidencia de evitar repeticiones tras ajuste por comparaciones múltiples (Holm); no probar ausencia de intención.</p></section>
    <section id="evidencia"><h2>Evidencia: cómo, por qué y para qué</h2><p>La primera figura es O1 archivada. Las dos siguientes son <strong>O2 histórica retenida, solo para revisión de JC</strong>: no se autorizan ni se difunden como conclusiones.</p>
    {''.join(figure(c) for c in charts)}
    <p>Silhouette mide cohesión y separación interna (−1 a 1), no exactitud. La comparación utiliza dos poblaciones (381/378) y una escala común. El índice Rand ajustado (ARI, acuerdo de particiones corregido por azar) de Jaccard frente a Euclídea es 0.109; el intervalo bootstrap condicional de particiones fijas es 0.069–0.163. Retirar árbol reasigna 75 de 381. Los 31 reajustes omitiendo temporada (ARI=1 en cada uno) son otra perturbación, no validación independiente ni una barra comparable. Las 12 familias frente a 64 etiquetas dan ARI 0.308. No nombrar un estilo o eje PCA por intuición.</p></section>
    <section id="decisiones"><h2>Hasta tres decisiones para JC</h2><ol>{qs}</ol><p class="notice">Sin respuesta: conservar los cálculos y el lector anterior. HF-02 PENDING; O2/O3 no activadas, HF-03/HF-04 sin iniciar, producción audiovisual BLOCKED.</p></section>
    <section><h2>Procedencia y reproducibilidad</h2><p><a href="checkpoint.json">Metadatos</a> · <a href="data/visual_data.json">Datos de figuras</a> · <a href="feedback.md">Decisiones</a> · <a href="../../../research/visualization/integration/qa/build_hf03.py">Generador</a> · <a href="../../../research_guide.html">Guía científica V5</a>. Fuente: Walt Hickey/FiveThirtyEight, CC BY 4.0 del CSV; sin reproducción de cuadros ni video.</p><p>Base auditada: <code>{BASE}</code> · SHA-256 de datos de revisión: <code>{digest}</code>.</p></section></main>{scripts(charts)}</body></html>'''
    (D/'report.html').write_text(page,encoding='utf-8')
    (D/'feedback.md').write_text('# HF-02 v03 · decisión pendiente\n\nDRAFT / PENDING. Ninguna respuesta registrada.\n\n'+ '\n\n'.join(f'**{q["id"]}** {q["question"]}\n\n- Recomendación: {q["recommended_option"]}\n- Riesgo y esfuerzo: {q["reason"]}\n- Posponer: {q["impact_if_postponed"]}\n- Respuesta: PENDING' for q in questions)+'\n\nNo activar O2/O3, HF-03, HF-04, audiovisual ni sincronización del lector por inferencia.\n')
if __name__=='__main__':build()
