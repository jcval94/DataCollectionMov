#!/usr/bin/env python3
"""Shared ADL renderer + static attribute strips; only consumes measured O1."""
import argparse
import hashlib
import gzip
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
EPISODE=HERE.parents[2]
REPO=EPISODE.parents[2]
CORE=REPO/'discovery_labs/shared/visualization'
sys.path.insert(0,str(CORE))
from report_views import assets, escape as e, figure, scripts
from validate_manifest import read_json

METHODS=['marginal','cardinality','joint']
LABELS={'marginal':'Marginal (>50%)','cardinality':'Cardinalidad típica','joint':'Moda conjunta'}
DISPLAY={'arboles':'Árboles','montanas':'Montañas','lagos':'Lagos','rios':'Ríos','mar':'Mar','nieve':'Nieve','cascadas':'Cascadas','estructuras':'Estructuras','nubes':'Nubes','rocas':'Rocas','sol':'Sol','flores':'Flores'}
VIEWS=[('families_host','12 familias · 381'),('families_host_complete','12 familias · 378'),
       ('content_host','41 etiquetas · 381'),('content_host_complete','41 etiquetas · 378')]
LIMITS=['O1 ejecutada a petición específica de JC, no aprobación científica. O2 retenida hasta HF-02 y O3 no activada.',
        'Presencia codificada por episodio; no imagen ni prueba de ausencia visual o de imposibilidad.',
        'Las 12 familias se solapan, por ejemplo SNOWY_MOUNTAIN; 41 etiquetas colapsan jerarquías conocidas, no toda dependencia semántica.',
        'La comparación adversarial conserva también la cardinalidad por episodio; el contraste marginal no superó ESS >=1000: no se informa p.',
        'Sin permiso de reproducción de pinturas; no se dibujan ni generan cuadros. QA del lector integrado pendiente.']
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def ref(p): return 'repo:'+p.relative_to(REPO).as_posix()
def table(headers,rows):
    return '<div class="scroll" tabindex="0" aria-label="Tabla"><table><thead><tr>'+''.join(f'<th scope="col">{e(h)}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def fmt(x,places=2): return f'{x:.{places}f}' if x is not None else 'No válido'
def names(v): return ', '.join(DISPLAY.get(k,k) for k in v) or 'Sin positivos en esta representación'
def atlas(row):
    return f'<a href="../../visualization/atlas/index.html#observation={e(row["episode"])}">{e(row["episode"])}</a> · {e(row["title"])}'
def ids(v):
    return ', '.join(f'<a href="../../visualization/atlas/index.html#observation={e(i)}">{e(i)}</a>' for i in v) or 'Ninguno'
def context(pop,n,denominator,unit,baseline,uncertainty):
    return dict(population=pop,n=n,denominator=denominator,unit=unit,baseline=baseline,uncertainty=uncertainty)
def config(chart_id,title,view_list,fields,value,label,alt,adversarial=False):
    c=dict(chart_id=chart_id,title=title,question_id='BR-16',type='bar',chart_path='index.html',
           data_source='results.json.gz',dataset_hash=sha(HERE/'results.json.gz'),evidence_ref='results.json.gz#/populations',
           code_ref='analyze.py',rights_status='DATA_ONLY',mobile_checked=False,desktop_checked=False,
           adversarial=adversarial,alt_text=alt,**view_list[0]['context'])
    return dict(chart=c,spec=dict(type='bar',label=label,value=value,valueLabel=next(v['label'] for v in fields if v['key']==value)),
                idKey='id',fields=fields,inspectorFields=[f['key'] for f in fields if f['key']!='id'],views=view_list)
def view(key,label,ctx,rows):return dict(id=key,label=label,context=ctx,rows=rows)
def fields(*pairs):return [dict(key=k,label=v) for k,v in pairs]
def build_configs(pop):
    support=[]; null=[]; models=[]
    for key,label in VIEWS:
        v=pop[key]; n=v['description']['n']
        support.append(view(key,label,context(label,n,f'{n} episodios GUEST=0','episodios con coincidencia exacta',
            'Tres referencias definidas sobre el censo; OOF en tabla/inspector','Conteo exacto de perfiles, sin IC muestral.'),
            [dict(id=m,method=LABELS[m],support=v['description']['profiles'][m]['support'],oof=v['oof']['summary'][m]['support'],
                  motifs=names(v['description']['profiles'][m]['active'])) for m in METHODS]))
        u=v['permutation']['marginal']; hist=u['histogram']
        null.append(view(key,label,context(label,n,f'{u["replicates"]:,} réplicas; T sobre {n} episodios OOF','réplicas del nulo',
            f'T observado={u["observed"]}; media nula={fmt(u["mean"])}',
            f'Intervalo nulo 95% [{fmt(u["interval95"][0],0)}, {fmt(u["interval95"][1],0)}]; p bilateral={fmt(u["p_two_sided"],3)}.'),
            [dict(id=str(t),label=str(t)+(' *' if int(t)==u['observed'] else ''),count=c,stat=int(t)) for t,c in sorted(hist.items(),key=lambda p:int(p[0]))]))
        if 'model' in v:
            m=v['model']; models.append(view(key,label,context(label,n,f'{n} episodios OOF en 31 temporadas','nats/episodio (menor mejor)',
                'Producto Bernoulli suavizado; penalización seleccionada en train',
                f'Mejora pareada={fmt(m["delta_baseline_minus_model"],3)}; intervalo bootstrap de temporadas [{fmt(m["delta_bootstrap95"][0],3)}, {fmt(m["delta_bootstrap95"][1],3)}]'),
                [dict(id=k,model=k,loss=float(score)) for k,score in zip(['Bernoulli independiente','Log-lineal L2'],m['mean_losses'])]))
    return [
      config('BR16-SUPPORT','¿Cuántos episodios tienen exactamente cada perfil?',support,
             fields(('id','Referencia'),('method','Prototipo'),('support','Coincidencias en censo'),('oof','Coincidencias OOF'),('motifs','Motivos activos')),
             'support','method','Barras desde cero; seleccione representación y población. La tabla añade las coincidencias fuera de muestra.'),
      config('BR16-NULL','¿Es anormal el soporte marginal?',null,fields(('id','ID'),('label','T (coincidencias OOF)'),('count','Frecuencia'),('stat','T')),
             'count','label','Número de réplicas por conteo T; el asterisco (*) identifica el estadístico real. Preserva márgenes por temporada, rompe coocurrencias.',True),
      config('BR16-MODEL','¿Ayuda modelar las interacciones?',models,fields(('id','ID'),('model','Modelo'),('loss','Log-score negativo medio')),
             'loss','model','Menor pérdida es mejor; cada temporada se retuvo completa, regularización elegida solo sobre entrenamiento.',True)]
def strips(desc):
    profiles=desc['profiles']; n=desc['n']
    rows=[]
    for i,k in enumerate(desc['names']):
        bits=[profiles[m]['bits'][i] for m in METHODS]
        rows.append([e(DISPLAY.get(k,k)),e(f'{desc["prevalence_counts"][i]}/{n} · {100*desc["prevalence_counts"][i]/n:.1f}%'),
                     *[f'<span class="bit {"on" if b else "off"}">{b}</span>' for b in bits]])
    return table(['Motivo','Prevalencia',*map(LABELS.get,METHODS)],rows)
def neighbors(desc):
    result=''
    for m,p in desc['profiles'].items():
        result+=f'<h3>{e(LABELS[m])} · {p["support"]}/{p["n"]} exactos</h3><p>{e(names(p["active"]))} · cardinalidad {p["cardinality"]}. IDs exactos: {ids(p["exact_ids"])}.</p>'
        for key,label in [('nearest_hamming','Hamming mínimo (todos los empates)'),('nearest_jaccard','Jaccard mínimo (todos los empates)'),('nearest_nonexact_hamming','Hamming mínimo excluyendo exactos'),('nearest_nonexact_jaccard','Jaccard mínimo excluyendo exactos')]:
            nn=p[key]
            result+=f'<details {"open" if not p["support"] and key=="nearest_hamming" else ""}><summary>{e(label)} · {len(nn)} episodios</summary>'+table(
                ['Episodio / atlas','Hamming','Jaccard','Falta respecto al prototipo','Extra respecto al prototipo','Ambos cero'],
                [[atlas(r),e(r['hamming']),e(fmt(r['jaccard'],4)),e(', '.join(r['missing']) or '—'),e(', '.join(r['extra']) or '—'),e('Sí' if r['all_zero_pair'] else 'No')] for r in nn])+'</details>'
        result+='<details><summary>Distribuciones completas de distancia</summary>'+table(['Hamming','n'],[[e(k),e(v)] for k,v in p['hamming_distribution'].items()])+table(['Jaccard','n'],[[e(fmt(r['distance'],6)),e(r['count'])] for r in p['jaccard_distribution']])+'</details>'
    result+='<h3>Todos los perfiles modales empatados</h3>'+table(['Motivos activos','Soporte','IDs'],[[e(names(r['active'])),e(r['support']),ids(r['ids'])] for r in desc['mode_ties']])
    return result
def build():
    r=json.loads(gzip.decompress((HERE/'results.json.gz').read_bytes())); des=read_json(HERE/'design.json'); p=r['populations']; h=p['families_host']; c=p['content_host']
    assert r['design_sha256']==sha(HERE/'design.json') and r['gates']==des['authorization']
    configs=build_configs(p)
    model=h['model']; score=model['mean_losses']; delta=model['delta_baseline_minus_model']; ci=model['delta_bootstrap95']
    main=[]
    main.append(f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>BR-16 · El paisaje típico de Bob Ross</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#f4f6f2;color:#182f2b;font:16px/1.6 system-ui,sans-serif}}
main{{max-width:1120px;padding:24px clamp(12px,4vw,48px) 48px;margin:auto}}h1,h2,h3{{line-height:1.2}}h1{{font-size:clamp(2rem,5vw,3.8rem);margin:8px 0 12px;letter-spacing:-.035em}}h2{{font-size:clamp(1.45rem,3vw,2.15rem)}}h3{{font-size:1.16rem}}p{{margin:.7em 0}}a{{color:#075f68;overflow-wrap:anywhere}}a:focus-visible,summary:focus-visible{{outline:3px solid #b97212;outline-offset:3px}}
.hero{{padding:clamp(14px,3vw,32px);background:#173e38;color:#fff;border-radius:16px}}.hero a{{color:#ddf6e6}}.eyebrow{{font-weight:700;letter-spacing:.1em;text-transform:uppercase;font-size:.75rem}}.pill{{display:inline-block;background:#e5ecdf;color:#153d38;border-radius:20px;padding:3px 12px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:14px;margin:20px 0}}.card{{border:1px solid #b8cbc0;background:white;border-radius:12px;padding:16px;min-width:0}}.number{{font-weight:760;letter-spacing:-.05em;font-size:2.5rem;color:#0c625e}}
section{{margin:28px 0;padding:20px 0;border-top:1px solid #becbc4}}section:first-of-type{{border:none}}.scroll{{overflow:auto;max-width:100%}}table{{border-collapse:collapse;width:100%;font-size:.92rem;background:white}}td,th{{text-align:left;padding:8px 10px;border-bottom:1px solid #d4e0d9;vertical-align:top;overflow-wrap:anywhere}}th{{background:#e7efe8}}.bit{{display:inline-grid;place-items:center;border-radius:7px;min-width:32px;height:28px;font-weight:bold}}.on{{background:#16766e;color:white}}.off{{background:#edf0ec;color:#385149;border:1px solid #ccd8d2}}details{{margin:10px 0;background:white;border:1px solid #cbd8d1;border-radius:8px;padding:10px}}summary{{font-weight:650;cursor:pointer}}.note{{background:#fff3da;border-left:4px solid #ad6f17;padding:14px 18px;border-radius:4px}}code{{overflow-wrap:anywhere}}nav a{{display:inline-block;margin:6px 12px 6px 0}}.small{{font-size:.88rem;color:#455e57}}@media(max-width:500px){{th,td{{padding:6px;font-size:.78rem}}.hero{{padding:16px}}section{{padding:12px 0}}}}
</style>{assets()}</head><body><main><header class="hero"><p class="eyebrow">AI Discovery Labs · Bob Ross · BR-16 · O1</p>
<h1>¿Existe el paisaje típico de Bob Ross?</h1><p>Un bosque, las montañas o un lago: ¿puede armarse el arquetipo de una obra escogiendo los motivos más habituales uno a uno?</p><span class="pill">Evidencia preliminar · revisión científica pendiente</span>
<h2>Contexto humano</h2><p>Ross sirvió veinte años en la Fuerza Aérea de EE. UU., incluido un destino en Alaska. Aprendió de William Alexander el óleo húmedo sobre húmedo, técnica adecuada para enseñar un paisaje en una sesión. <i>The Joy of Painting</i> (1983–1994 según Smithsonian) reunió 403 episodios en 31 temporadas; 22 llevan etiqueta de invitado, incluido Steve Ross. El Smithsonian conserva tres versiones de <i>On a Clear Day</i> (S14E08): estudio, grabación y libro. Ross murió de linfoma en 1995; no conocemos el estado emocional ni la fecha de creación de cada episodio. En 2019 se incorporaron cuatro pinturas al Smithsonian; propiedad de lienzos, marca y reproducción son derechos distintos. No se afirma titularidad actual ni exposición vigente.</p><p>Fuentes verificadas en <a href="../../CONTEXT_BRIEF.md">el contexto del episodio</a>: <a href="https://news.va.gov/29031/air-force-veteran-bob-ross/">Veterans Affairs</a>, <a href="https://www.bobross.com/about-bob-ross/">biografía BRI</a>, <a href="https://americanhistory.si.edu/collections/object/nmah_1934709">Smithsonian</a>.</p></header>
<section><h2>Resumen ejecutivo</h2><p><strong>El paisaje marginal sí existe si resumimos la obra en 12 familias; deja de existir si exigimos una coincidencia en 41 etiquetas de contenido.</strong> El único motivo que supera 50% en las 12 familias es árboles ({h["description"]["prevalence_counts"][0]}/381). Los tres perfiles de 12 familias aparecen en el catálogo: {h["description"]["profiles"]["marginal"]["support"]}, {h["description"]["profiles"]["cardinality"]["support"]} y {h["description"]["profiles"]["joint"]["support"]} episodios de anfitrión. En detalle, los dos prototipos construidos por prevalencias no aparecen ni entre los 403; el modal observado tiene dos empates de cinco episodios cada uno. No es evidencia de imposibilidad: el nulo estacional espera menos de una coincidencia del marginal de 41 etiquetas. El log-lineal mejora el log-score negativo de {fmt(score[0],3)} a {fmt(score[1],3)}; hay dependencia predictiva en la codificación, no prueba de reglas creativas. HF-02 pendiente: no activar segundo orden (O2), ni tercero (O3), ni audiovisual.</p>
<div class="cards"><div class="card"><div class="eyebrow">Marginal · 12 familias</div><div class="number">{h["description"]["profiles"]["marginal"]["support"]}/381</div>Árboles; coincidencias exactas.</div><div class="card"><div class="eyebrow">Cardinalidad típica</div><div class="number">{h["description"]["profiles"]["cardinality"]["support"]}/381</div>Árboles, montañas, nieve, nubes.</div><div class="card"><div class="eyebrow">Moda conjunta · 12</div><div class="number">{h["description"]["profiles"]["joint"]["support"]}/381</div>Árboles, montañas, lagos, nieve.</div></div>
<p class="note">«Árboles solamente» significa ausencia registrada de las otras 11 familias, no ausencia de todo otro objeto. Cero etiquetas no significa pintura vacía.</p>
<nav><a href="#perfiles">Perfiles</a><a href="#vecinos">Vecinos reales</a><a href="#nulo">Contraste nulo</a><a href="#modelo">Modelo</a><a href="#decision">Decisión</a></nav></section>""")
    main.append('<section id="perfiles"><h2>1 · Tres maneras de definir «típico»</h2><p>Marginal: activar lo que aparece en más del 50%; cardinalidad: escoger las familias más frecuentes hasta la mediana de la cantidad activa; moda conjunta: elegir el perfil completo más repetido, desempate lexicográfico. Los 1 y 0 son etiquetas de presencia y ausencia registrada; no son un cuadro artificial. El denominador primario es 381 episodios GUEST=0. Comprobamos los perfiles así definidos contra todos los 403.</p>'+strips(h['description']))
    main.append(figure(configs[0],'Selector: cambiar representación o retirar tres registros con 67 ceros. La escala es común; OOF = fuera de muestra, temporada retenida.'))
    rows=[]
    for key,label in VIEWS:
        item=p[key]; dd=item['description']
        for m in METHODS:
            u=dd['profiles'][m]; o=item['oof']['summary'][m]
            rows.append([e(label),e(LABELS[m]),e(names(u['active'])),e(u['cardinality']),e(f'{u["support"]}/{u["n"]}'),e(f'{o["support"]}/{o["n"]}'),e(fmt(o['mean_hamming'])),e(fmt(o['mean_jaccard'],3))])
    main.append('<h3>Soportes y distancias fuera de muestra</h3>'+table(['Representación','Referencia','Activos','k','Censo','OOF','Hamming media','Jaccard media'],rows))
    rows=[]
    for item,label in [(h,'12 familias'),(c,'41 etiquetas')]:
        for m in METHODS:
            v=item['catalogue_check'][m]
            rows.append([e(label),e(LABELS[m]),e(f'{item["description"]["profiles"][m]["support"]}/381'),e(f'{v["guest"]["support"]}/22'),e(f'{v["all"]["support"]}/403')])
    main.append('<h3>¿Existe entre los 403?</h3><p>Se comprueba la misma referencia definida en anfitrión, sin reajustarla en invitados. Los 22 invitados no se tratan como obras verificadas de Ross.</p>'+table(['Representación','Prototipo','Anfitrión','Invitados','Total'],rows))
    main.append('<details><summary>41 etiquetas: tira de atributos completa y prevalencias</summary>'+strips(c['description'])+'</details><p class="small">Sensibilidad: excluir S09E10, S15E04 y S26E10 deja 378; no se modifica el CSV. Invitados por separado y perfiles reajustados al conjunto mixto se conservan en results.json.gz. En 41 etiquetas el modo conjunto del conjunto mixto es cero (incluye casos de contenido no representado al excluir formato): no equivale a un paisaje.</p></section>')
    main.append('<section id="vecinos"><h2>2 · Los episodios reales más cercanos</h2><p>Hamming cuenta cuántas etiquetas difieren. Jaccard mide la fracción de la unión de motivos positivos que difiere (0 igual, 1 sin intersección). Si ambos vectores tienen cero positivos se define 0 matemático, no semejanza visual. Los enlaces abren la ficha del atlas por ID; no se copian sus funciones ni se reproducen pinturas.</p><p class="note"><strong>El casi-arquetipo existe:</strong> Copper Winter (S30E05) coincide con coníferas, caducifolios y árboles, con un único motivo extra registrado: LAKE. En cardinalidad típica de 41 etiquetas, Graceful Mountains, Mystic Mountain y Under Pastel Skies distan un bit; los dos primeros agregan río/lago, el tercero carece de DECIDUOUS.</p>')
    for item,label in [(h,'12 familias'),(c,'41 etiquetas')]:
        main.append(f'<details {"open" if item is c else ""}><summary>{label}: fichas y todos los empates</summary>'+neighbors(item['description'])+'</details>')
    main.append('</section><section id="nulo"><h2>3 · ¿Es una ausencia extraña?</h2><p>Se retiene una temporada entera de las 31; los prototipos se reconstruyen solo en las otras temporadas. Simulamos 10,000 matrices por variante permutando cada columna dentro de su temporada (conserva prevalencias por temporada, rompe combinaciones). Repetimos todo el procedimiento, no usamos los perfiles del censo como referencia test.</p>'+figure(configs[1],'Eje vertical de categorías = número total T de coincidencias en temporadas retenidas; * marca el observado. Longitud horizontal = réplicas. El intervalo es del nulo, no un intervalo de confianza del soporte.'))
    rows=[]
    for key,label in VIEWS:
        item=p[key]
        for m in METHODS:
            u=item['permutation'][m]
            rows.append([e(label),e(LABELS[m]),e(u['observed']),e(fmt(u['mean'],3)),e(f'{u["interval95"]}'),e(fmt(u['p_two_sided'],4)),e(fmt(u.get('p_holm_secondary'),4) if m!='marginal' else 'Primaria'),e(fmt(u['mc_se_tail_iid'],4))])
    main.append(table(['Variante','Referencia','T observado','Media nula','Intervalo nulo 95%','p bilateral','p Holm','SE MC cola'],rows))
    main.append('<p>En 12 familias el marginal aparece 10 veces OOF frente a 13.96 esperadas bajo el nulo: p≈0.294. En 41 etiquetas el conteo 0 se compara con una media de apenas 0.563; el contraste tiene soporte limitado y p=1. La ausencia es descriptiva, no una señal de incompatibilidad. La moda detallada del censo tiene dos empates de 5; el modelo de elección modal aprendido en otras temporadas logra 0 coincidencias OOF.</p><h3>Nulo adversarial: conservar también el número de motivos por episodio</h3><p>Cuatro cadenas de 2,500 muestras mediante cambios 2×2 dentro de temporada; se mantienen todos los márgenes de filas y columnas. ESS (tamaño efectivo de muestra) ≥1000 y R̂ ≤1.05 exigidos. No publicar p si no se alcanza mezcla suficiente.</p>')
    rows=[]
    for key,label in VIEWS[:2]:
        item=p[key]
        for m in METHODS:
            u=item['swap']['statistics'][m]; diag=item['swap']['diagnostics'][m]
            rows.append([e(label),e(LABELS[m]),e(u['observed']),e(fmt(u['mean'],3)),e(str(u['interval95'])),e(fmt(diag['rhat'],3)),e(fmt(diag['ess'],0)),e(fmt(u['p_two_sided'],4)),e(fmt(u.get('p_holm_secondary'),4) if m!='marginal' else 'Primaria')])
    main.append(table(['Variante','Referencia','T','Media nula','Intervalo descriptivo','R̂','ESS','p si válido','p Holm'],rows)+'<p class="note">Las cadenas del marginal no pasan el ESS predefinido; su media y cuantiles son solamente diagnósticos, no una prueba válida. No se ejecutó swap en 41 etiquetas: esa representación reduce jerarquías pero los perfiles son muy dispersos; el contraste intratemporada sí se ejecutó. No convertir resultados secundarios en confirmación.</p></section>')
    main.append(f'<section id="modelo"><h2>4 · Capturar combinaciones, no solo prevalencias</h2><p>El producto de Bernoulli supone independencia y usa suavizado Beta(½,½). El modelo log-lineal exacto asigna P(x) proporcional a exp(Σβⱼxⱼ + Σγᵢⱼxᵢxⱼ); normaliza sobre 2¹²=4096 perfiles. Penalización L2 en 78 parámetros; λ ∈ {{0.1, 1, 10}}, seleccionada por cinco folds agrupados internos. Intercepto constante cancela en la normalización; no se predicen píxeles ni se sintetizan imágenes.</p>'+figure(configs[2],f'Mejora media de {fmt(delta,3)} nats/episodio ({fmt(100*delta/score[0],1)}%); bootstrap pareado de temporadas, IC 95% [{fmt(ci[0],3)}, {fmt(ci[1],3)}]. No es incertidumbre de reajuste ni causalidad.'))
    rows=[]
    for key,label in VIEWS[:2]:
        m=p[key]['model']; rows.append([e(label),e(fmt(m['mean_losses'][0],4)),e(fmt(m['mean_losses'][1],4)),e(fmt(m['delta_baseline_minus_model'],4)),e(str([round(x,4) for x in m['delta_bootstrap95']]))])
    main.append(table(['Variante','Bernoulli','Log-lineal','Mejora','IC 95% bootstrap'],rows))
    main.append('<h3>Calibración de masa de perfiles</h3><p>Las probabilidades se agrupan por intervalos fijos; la masa prevista suma 381 y se compara con episodios observados en todos los folds. No implica medición de calidad artística.</p>')
    rows=[]
    for model_idx,l in enumerate(('Bernoulli','Log-lineal')):
        for b in range(6):
            q=[z for z in model['calibration'] if z['model']==model_idx and z['bin']==b]
            rows.append([e(l),e(f'[{q[0]["lo"]:.4g}, {min(1,q[0]["hi"]):.4g})'),e(fmt(sum(z['expected'] for z in q))),e(sum(z['observed'] for z in q))])
    main.append(table(['Modelo','Intervalo de probabilidad de perfil','Episodios esperados','Episodios observados'],rows))
    main.append('</section><section id="decision"><h2>5 · ¿Qué dependencias dificultan el arquetipo?</h2><p>El modelo mejora la probabilidad asignada a perfiles completos no vistos. Sin embargo, parte de esa ventaja puede proceder del diccionario: SNOWY_MOUNTAIN activa por construcción montañas y nieve; TREE/TREES se fusionan. Al pasar a 41 etiquetas consolidamos árboles, montaña, nieve, nubes y lago, y quitamos autoría y formato, conservando otras dependencias semánticas. El antecedente archivado de BR-07 (anfitrión 381) muestra 28 cabaña–invierno frente a 11.96 esperadas, y 3 lago–río frente a 42.64 bajo independencia global, no prueba de BR-16. Los vecinos (p. ej. Copper Winter con lago adicional) plantean hipótesis, no demuestran que el agua sea requisito. La descomposición de contribuciones de interacciones a la discrepancia sería O2, no está autorizada por HF-02.</p><p><strong>Decisión recomendada:</strong> cerrar O1 como respuesta descriptiva robusta en 381/378; no promover el «paisaje imposible». El contraste primario no satisface p&lt;0.05 ni demuestra discrepancia estable entre representaciones. O2 retenida (HF-02 y Deep Research pertinentes), O3 no activada (requiere O2 comprobada y rival ontológico/visual con permisos). El log-lineal es un ejemplo didáctico separado: dependencia estadística útil, no regla de pintura.</p><p>Fuentes: FiveThirtyEight / Walt Hickey, CSV fijado CC BY 4.0 para etiquetas; <a href="https://github.com/fivethirtyeight/data/tree/4c1ff5e3aef1816ae04af63218015066e186c147/bob-ross">origen</a>. Hash SHA-256: <code>'+e(r['source_sha256'])+'</code>. <a href="summary.json">Resumen numérico</a> · <a href="results.json.gz">Resultados exactos (JSON gzip)</a> · <a href="null_draws.json.gz">Réplicas</a> · <a href="design.json">Diseño congelado</a> · <a href="manifest.json">Manifiesto</a> · <a href="README.md">Método y pruebas</a>. No aprobación científica; sin imágenes de terceros.</p></section>'+scripts(configs)+'</main></body></html>\n')
    html=''.join(main)
    charts=[x['chart'] for x in configs]
    manifest={'episode_id':'bob-ross','module_id':'br16','source_commit':des['source_commit'],'status':'DRAFT',
              'charts':charts,'limitations':LIMITS,'gates':r['gates'],'analysis_design_commit':'6fcad5be4d4e68e3cb728b98e0997a4e200b5496',
              'github_record_of_frozen_local_design':'7a5785e64552abb9336884c5fc9295c7f2f052b4',
              'dataset_sha256':r['source_sha256'],
              'inputs':{ref(k):sha(k) for k in [EPISODE/'data/elements-by-episode.csv',EPISODE/'DICCIONARIO.md',
                EPISODE/'research/PROTOCOL_BR15_BR17.md',EPISODE/'research/execution_registry.json',
                HERE/'design.json',HERE/'analyze.py',HERE/'swaps.cpp',HERE/'results.json.gz',HERE/'null_draws.json.gz',
                CORE/'report_views.py',CORE/'adl-visual.js',CORE/'adl-visual.css',HERE/'build.py']},
              'html_sha256':hashlib.sha256(html.encode()).hexdigest()}
    summary={'source_sha256':r['source_sha256'],'gates':r['gates'],'populations':{}}
    for key,item in p.items():
        desc=item['description']
        entry={'n':desc['n'],'n_features':len(desc['names']),'distinct_profiles':desc['distinct_profiles'],
               'profiles':{m:{k:v[k] for k in ('active','cardinality','support','exact_ids')} for m,v in desc['profiles'].items()},
               'mode_ties':desc['mode_ties']}
        if 'catalogue_check' in item: entry['catalogue_support']={m:{key:v['support'] for key,v in vv.items()} for m,vv in item['catalogue_check'].items()}
        if 'oof' in item:
            entry['oof']=item['oof']['summary']
            entry['permutation']={m:{k:v for k,v in u.items() if k!='histogram'} for m,u in item['permutation'].items()}
        if 'model' in item:
            entry['model']={k:item['model'][k] for k in ('mean_losses','delta_baseline_minus_model','delta_bootstrap95','bootstrap_replicates')}
            entry['swap']={'statistics':{m:{k:v for k,v in u.items() if k!='histogram'} for m,u in item['swap']['statistics'].items()},'diagnostics':item['swap']['diagnostics']}
        summary['populations'][key]=entry
    summary_text=json.dumps(summary,ensure_ascii=False,indent=2)+'\n'
    manifest['summary_sha256']=hashlib.sha256(summary_text.encode()).hexdigest()
    manifest['uncompressed_sha256']={f:hashlib.sha256(gzip.decompress((HERE/f).read_bytes())).hexdigest() for f in ('results.json.gz','null_draws.json.gz')}
    return html,json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',summary_text
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');a=ap.parse_args()
    html,manifest,summary=build()
    for name,content in [('index.html',html),('manifest.json',manifest),('summary.json',summary)]:
        path=HERE/name
        if a.check:
            assert path.read_text()==content, f'{name} differs'
        else:path.write_text(content)
if __name__=='__main__':main()
