#!/usr/bin/env python3
"""Integrate only frozen O1/legacy gated evidence and audit; no model fitting."""
from __future__ import annotations
import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
E=HERE.parents[2]
REPO=E.parents[2]
R=E/"research"
CORE=REPO/"discovery_labs/shared/visualization"
sys.path.insert(0,str(CORE))
from report_views import assets, figure, scripts, escape

BASE="ed37bcbda1b8d98003fb0b9c4f5488b35e9cb9e9"
DATE="2026-11-28"
CODE=Path(__file__).resolve()
def read(p):return json.loads(p.read_text(encoding="utf-8"))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
def pathref(p):return "repo:"+str(p.relative_to(REPO))
def context(pop,n,den,unit,baseline,uncertainty,ref=None):
    return dict(population=pop,n=n,denominator=den,unit=unit,baseline=baseline,uncertainty=uncertainty,reference_value=ref)
def fields(*pairs):return [{"key":k,"label":v} for k,v in pairs]
def view(id,label,ctx,rows):return dict(id=id,label=label,context=ctx,rows=rows)
def rows(keys,seq):return [dict(zip(keys.split(),r)) for r in seq]
def config(cid,title,q,spec,cols,views,source,alt,adversarial=False):
    c=views[0]["context"]
    meta=dict(chart_id=cid,title=title,question_id=q,type=spec["type"],chart_path="research_guide.html",
              data_source=pathref(source),dataset_hash=sha(source),evidence_ref=pathref(source),
              code_ref=pathref(CODE),**{k:c[k] for k in ("population","n","denominator","unit","baseline","uncertainty")},
              alt_text=alt,rights_status="DATA_ONLY",mobile_checked=False,desktop_checked=False,adversarial=adversarial)
    return dict(chart=meta,spec=spec,fields=cols,views=views,inspectorFields=[f["key"] for f in cols if f["key"]!="id"])
def bar():return dict(type="bar",label="label",value="value",valueLabel="Valor · unidad en contexto")
def make_configs():
    o1=read(R/"results/o1_results.json");o2=read(R/"progressive_results/br09_o2.json")
    audit=read(R/"visualization/hf-audit/evidence/numerical_checks.json")
    reg=read(R/"execution_registry.json")
    assert reg["HF02"]=="PENDING" and reg["approval"]=="PENDING" and reg["audiovisual"]=="BLOCKED"
    assert reg["executions"]["BR-09"]["o2_publication_status"]=="WITHHELD_PENDING_HF02"
    assert audit["dataset_sha256"]==sha(E/"data/elements-by-episode.csv")==o1["source_sha256"]==o2["source_sha256"]
    a_path=R/"visualization/hf-audit/evidence/numerical_checks.json"
    o1_path=R/"results/o1_results.json";o2_path=R/"progressive_results/br09_o2.json"
    raw_pairs=list(csv.DictReader((R/"results/associations.csv").open(encoding="utf-8")))
    assert len(raw_pairs)==66
    lr=next(r for r in raw_pairs if (r["motif_a"],r["motif_b"])==("lagos","rios"))
    cw=o1["BR-07"]["cabin_winter"]
    assert int(lr["n"])==cw["n"]==381 and int(lr["n11"])==3 and cw["n11"]==28
    assoc=context("Episodios GUEST=0",381,"381 episodios; márgenes de cada pareja","episodios","Esperado por independencia global; no control estacional general","Esperados descriptivos; cabaña–invierno sí tiene control estacional separado.")
    acols=fields(("id","ID"),("label","Categoría"),("value","Episodios"),("pair","Pareja"),("note","Comparación"))
    assoc_rows=rows("id label value pair note",[("cw-o","Cabaña/invierno · obs.",cw["n11"],"CABIN/WINTER","Observado"),("cw-e","Cabaña/invierno · esp.",cw["expected_n11"],"CABIN/WINTER","Independencia"),("lr-o","Lago/río · obs.",int(lr["n11"]),"LAKE/RIVER","Observado"),("lr-e","Lago/río · esp.",float(lr["expected_n11"]),"LAKE/RIVER","Independencia")])
    contrasts=config("ross-o1-contrasts","Dos relaciones, direcciones opuestas","BR-07",bar(),acols,[view("all","Comparación global",assoc,assoc_rows)],a_path,
         "Cabaña–invierno supera la expectativa global; lago–río aparece mucho menos. No se infiere exclusión deliberada ni causalidad.")
    liftctx=context("Episodios GUEST=0",381,"381 episodios; bootstrap de temporadas (2,000 réplicas)","lift (razón)","Independencia = 1","IC percentil 95% por temporadas; no aplica a todas las parejas.",1)
    lo,hi=cw["lift_season_bootstrap_interval_95"]
    lift=config("ross-o1-cw-lift","Cabaña–invierno: incertidumbre del lift","BR-07",dict(type="interval",label="label",value="value",lower="lo",upper="hi",valueLabel="Lift"),
      fields(("id","ID"),("label","Pareja"),("value","Lift"),("lo","P2.5"),("hi","P97.5"),("support","Coincidencias"),("expected","Esperado")),
      [view("all","381 episodios",liftctx,rows("id label value lo hi support expected",[("cw","Cabaña/invierno",cw["lift"],lo,hi,cw["n11"],cw["expected_n11"])]))],o1_path,
      "Lift 2.34; intervalo de temporadas 1.80–2.90. Excluir los tres registros de ceros da lift 2.32. No es evidencia causal.")
    cluster=o1["BR-09"]["k_grid"];k4=next(r for r in cluster if r["k"]==4)
    kctx=context("Episodios GUEST=0",381,"381 observaciones en k-medoids Jaccard; k=4","episodios","Tamaño 0; suma de grupos=381","Tamaños exactos del cálculo archivado; no categorías artísticas.")
    size=config("ross-o1-k4","¿Un grupo minúsculo es un estilo?","BR-09",bar(),
       fields(("id","ID"),("label","Grupo"),("value","Episodios"),("medoid","Representante / medoid")),
       [view("all","k=4 · Jaccard",kctx,rows("id label value medoid",[(f"g{i}",f"Grupo {i}"+(" · ceros" if n==3 else ""),n,m) for i,(n,m) in enumerate(zip(k4["sizes"],k4["medoids"]),1)]))],o1_path,
       "Tres registros con 67 ceros forman un grupo; no son cuadros vacíos comprobados.",True)
    kgrid=config("ross-o1-grid","El grupo de tres persiste en todas las k archivadas","BR-09",bar(),fields(("id","ID"),("label","k"),("value","Tamaño menor"),("medoid","Medoid de grupo menor")),
        [view("all","k=2…6",context("Episodios GUEST=0",381,"381 observaciones por configuración","episodios","Mínimo tamaño de grupo; no es silhouette","Grid archivado; pertenencia completa solo guardada para k=4."),
        rows("id label value medoid",[(f"k{g['k']}",f"k={g['k']}",min(g["sizes"]),g["medoids"][g["sizes"].index(min(g["sizes"]))]) for g in cluster]))],o1_path,
        "El mínimo tamaño es tres en los cinco valores de k; no se afirma identidad completa de miembros salvo k=4.",True)
    seq=[r for r in o1["BR-14"]["results"] if r["population"]=="all"]
    assert len(seq)==4
    seqconfig=config("ross-o1-sequence","Cero repeticiones no demuestra evitación","BR-14",dict(type="interval",label="label",value="value",lower="lo",upper="hi",valueLabel="Adyacencias 1→1"),
      fields(("id","ID"),("label","Motivo"),("value","Esperanza nula"),("lo","P2.5 nulo"),("hi","P97.5 nulo"),("obs","Observado"),("p","p Holm")),
      [view("all","Todos",context("403 episodios",403,"372 transiciones contiguas dentro de 31 temporadas","adyacencias","Esperanza exacta condicionada; observado en tabla/inspector","Percentiles 95% del nulo, no IC de efecto; ajuste Holm de cuatro motivos."),
      rows("id label value lo hi obs p",[(r["motif"],r["motif"],r["expected_11_exact"],*r["null_interval_95"],r["observed_11"],r["p_inhibition_holm"]) for r in seq]))],o1_path,
      "Punto=esperanza, banda=percentiles del nulo; la tabla muestra observado y p Holm. Ninguna prueba respalda inhibición.",True)
    # HF00: normalized denominators, fixed axes across both views
    tagcols=fields(("id","ID"),("label","Etiqueta"),("value","Prevalencia (%)"),("numerator","Numerador"),("denominator","Denominador"))
    views=[]
    for key,n,label in [("host",381,"GUEST=0"),("guest",22,"GUEST=1")]:
        ctx=context(label,n,f"{n} episodios del grupo","porcentaje","Cero; mismo dominio en ambas vistas","Conteos exactos del catálogo; no inferencia poblacional.")
        views.append(view(key,label,ctx,rows("id label value numerator denominator",[(r["tag"],r["tag"],r[key+"_pct"],r[key+"_n"],r[key+"_N"]) for r in audit["top_tags"]])))
    tags=config("hf00-prevalence","Prevalencias, no conteos brutos","BR-05",dict(type="bar",label="label",value="value",valueLabel="Prevalencia (%)",valueDomain=[0,100]),tagcols,views,a_path,
      "Doce etiquetas por conteo global; se comparan n/N entre grupos desiguales. Etiquetas no aditivas; invitado no certifica identidad.")
    cov=config("hf00-coverage","¿Qué parte del registro se revisó?","BR-11",bar(),fields(("id","ID"),("label","Estado"),("value","Registros")),
      [view("all","54 registros",context("Matriz de afirmaciones",54,"54 registros de evidencia; no fuentes independientes","registros","Cero; estados del proceso","Revisado no significa confirmado."),
        rows("id label value",[(k,{"reviewed":"Revisados","partial":"Parciales","pending":"Pendientes"}[k],n) for k,n in audit["source_coverage_grouped"].items()]))],a_path,
      "17 revisados, 1 parcial y 36 pendientes. No son 54 fuentes independientes.",True)
    # HF02: only a review of O2 historical evidence; never used in guide.
    gridcols=fields(("id","ID"),("k","k"),("score","Silhouette"),("sizes","Tamaños"))
    gridviews=[]
    for id,n,g in [("all",381,cluster),("without-zero",378,o2["complete_case_grid"])]:
        gridviews.append(view(id,f"n={n}",context("GUEST=0"+(" sin tres ceros" if n==378 else ""),n,f"{n} episodios por k","silhouette (−1 a 1)","Misma métrica Jaccard; mayor separación interna no valida estilos","Sensibilidad histórica retenida; resultados de grid, no IC."),
        rows("id k score sizes",[(f"k{x['k']}",x["k"],x["silhouette_same_jaccard_space"]," / ".join(map(str,x["sizes"]))) for x in g])))
    grid=config("hf02-grid","Sensibilidad del máximo de silhouette (revisión retenida)","BR-09",dict(type="line",x="k",y="score",xLabel="k",yLabel="Silhouette"),gridcols,gridviews,o2_path,
       "Máximo del grid k=2 para 381 registros y k=3 al retirar los tres ceros. No selecciona estilos.",True)
    changes=o2["aligned_changes_k4"]
    change=config("hf02-matching","Cambios de asignación tras alinear nombres (revisión retenida)","BR-09",bar(),
      fields(("id","ID"),("label","Perturbación"),("value","Cambios"),("ari","ARI"),("den","Denominador")),
      [view("all","Comparaciones archivadas",context("381 GUEST=0",381,"381 episodios en cada comparación; matching exacto","episodios reasignados","Jaccard k=4 como referencia","ARI descriptivo para particiones calculadas; IC condicional se explica en texto."),
       rows("id label value ari den",[(k,l,changes[k]["changed_n"],changes[k]["ari"],381) for k,l in [("euclidean","Euclídea"),("without_tree","Sin árbol")]]))],o2_path,
      "179/381 cambian por métrica, 75/381 al retirar árbol. Los 31 reajustes por temporada son otra perturbación y no otra barra comparable.",True)
    return {"guide":[contrasts,lift,size,kgrid,seqconfig],"HF-00":[tags,cov],"HF-01":[contrasts,lift,kgrid,seqconfig],"HF-02":[grid,change]}

def block(page,start,end,replacement):
    a=page.index(start);b=page.index(end,a)+len(end)
    return page[:a]+replacement+page[b:]

def section(page,ident,replacement):
    return block(page,f'<section id="{ident}"','</section>',replacement)

def render_guide(configs):
    page=(E/"research_guide.v4.html").read_text(encoding="utf-8")
    page=page.replace("Guía científica V4","Guía científica V5 · revisión integrada").replace("· V4 · resultados","· V5 · resultados")
    # Short opening, then summary, full sourced historical context preserved in a disclosure.
    raw=(R/"context_intro.html").read_text(encoding="utf-8")
    title=raw[:raw.index('<p class="intro">')]
    paras=re.findall(r'<p(?: [^>]*)?>[\s\S]*?</p>',raw)
    context=title+paras[0]+paras[1]+'<details><summary>Continuar contexto histórico: técnica, obras, enfermedad, legado y derechos</summary>'+''.join(paras[2:])+'</details></section>'
    assert raw.strip() in page
    page=page.replace(raw.strip(),context)
    summary='''<section id="resumen"><h2>Resumen ejecutivo · qué cambió</h2>
<p>En los paisajes televisivos de Ross, cabañas e invierno coinciden 28 veces en 381 episodios sin indicador de invitado, frente a 11.96 esperadas; lago y río coinciden solo 3 veces frente a 42.64 esperadas bajo independencia global. No son reglas causales. Tres registros de 67 ceros forman un grupo aparente en k-medoids; esto enseña que un algoritmo puede descubrir codificación, no estilos. Cuatro pruebas de secuencia no sustentan evitación deliberada. La revisión V5 integra figuras y exploradores sobre los cálculos archivados, sin nuevos experimentos.</p><p><strong>Recomendación:</strong> revisar las anotaciones y la asociación lago–río antes de profundizar; PCA, nuevos algoritmos y geografía real continúan como diseños. Los cálculos O2 históricos permanecen retenidos, HF-02 y aprobación de Fase 1 siguen PENDING. No hay autorización audiovisual ni publicación aprobada.</p></section>'''
    page=section(page,"resumen",summary)
    page=page.replace('<a href="#preguntas">Investigaciones</a>','<a href="#escenas">Descubrimientos</a><a href="#preguntas">Banco canónico</a>')
    by={c["chart"]["chart_id"]:c for c in configs}
    def fig(id,caption=""):return figure(by[id],caption)
    scenes='''<section id="escenas"><h2>Laboratorio guiado · 45 minutos</h2><p>5 min de contexto y medición; 15 min asociaciones; 12 min agrupamiento; 8 min atlas y diseños; 5 min de cierre adversarial y decisiones. Los títulos son preguntas, las cifras conservan su universo.</p>
<h3>1 · La gramática de los paisajes</h3>
<p>Independencia global = lo que esperaríamos si ambos motivos se combinaran según sus prevalencias. Cabaña–invierno: lift 2.34 (28/11.96); bajo permutación intratemporada, p≈0.0001. Lago–río: lift 0.070 (3/42.64), q BH≈1.02e−22; este contraste no tiene control estacional general ni IC disponible. Montaña–nieve comparte una columna y no es evidencia independiente. De 66 pares, 34 tienen q&lt;.05; no son 34 descubrimientos independientes.</p>'''+fig("ross-o1-contrasts")+fig("ross-o1-cw-lift")+'''
<p>Explora los 66 pares, soporte, tabla 2×2, cero explícito, dependencias y episodios concretos: <a href="research/visualization/associations/index.html">abrir explorador de asociaciones</a>. <a href="research/visualization/associations/charts/heatmap.svg">Matriz estática alternativa</a>.</p>
<h3>2 · Cuando la medición crea un grupo</h3><p>Los grupos de Jaccard k=4 tienen tamaños 236, 106, 36 y 3; las tres observaciones son S09E10, S15E04 y S26E10. No se observaron directamente sus pinturas; 67 ceros son registros, no ausencia visual demostrada. El grid archivado prueba cinco k; no valida géneros artísticos.</p>'''+fig("ross-o1-k4")+fig("ross-o1-grid")+'''
<p>El contraste completo de representación y los cálculos de segundo orden previos al protocolo se conservan para decisión humana, <strong>no se promueven</strong> como descubrimientos: <a href="human_feedback/HF-02/v02/report.html">HF-02 v02 (DRAFT)</a>. PCA y otros algoritmos permanecen pendientes. <a href="research/visualization/integration/cluster_review.html">Laboratorio de revisión de agrupamientos existentes</a>.</p>
<h3>3 · Negativo útil: una secuencia no demuestra estrategia</h3><p>372 transiciones dentro de temporada, sin puentear huecos. La expectativa exacta de océano es 1.38; observar cero es compatible con esta prueba. El ajuste Holm controla cuatro pruebas; ninguna sustenta inhibición.</p>'''+fig("ross-o1-sequence")+'''
<p>La secuencia se conserva como microejercicio, no como línea principal. <a href="research/results/sequence.csv">Las tres poblaciones calculadas</a>.</p>
</section>'''
    page=page.replace('<section id="preguntas">',scenes+'<section id="preguntas">')
    # Keep single canonical bank and link measured figures rather than duplicating old visual implementations.
    for q,link,txt in [("br-07","#escenas","Resultados O1 medidos, matriz y soporte en el laboratorio."),("br-09","#escenas","Tamaños y control de ceros en el laboratorio; sensibilidad histórica retenida en HF-02."),("br-14","#escenas","Resultado nulo y tabla de datos en el laboratorio.")]:
        start=page.index(f'<details class="story-arc" id="{q}" open>')
        result_start=page.index('<div class="result">',start)
        result_end=page.index('<p><a href="entry_pack/questions_master.json">',result_start)
        page=page[:result_start]+f'<p><a href="{link}">{txt}</a></p>'+page[result_end:]
        page=page.replace(f'<details class="story-arc" id="{q}" open>',f'<details class="story-arc" id="{q}">',1)
    # Extend the live bank from current canonical records; historical V4 stays frozen.
    bank=read(E/"entry_pack/questions_master.json")["questions"]
    existing=set(re.findall(r'<details class="story-arc" id="([^"]+)"',page))
    additions=[]
    for q in bank:
        if q["id"].lower() in existing: continue
        assert q["design_status"]=="PLAN_ONLY" and not q.get("execution"), q["id"]
        source_links=" · ".join(f'<a href="{escape(ref.split("#")[0].removeprefix("../"))}">{escape(Path(ref.split("#")[0]).name)}</a>' for ref in q.get("evidence_refs",[]))
        extra=" · ".join(f'<a href="{escape(x["source_url"])}">Documentación externa (no datos)</a>' for x in q.get("external_context",[]))
        if q.get("methodology_ref"):
            method_ref=q["methodology_ref"].removeprefix("../")
            extra += (' · ' if extra else '')+f'<a href="{escape(method_ref)}">Protocolo metodológico detallado (PLAN_ONLY)</a>'
        items=[("Pregunta",q["root"]),("Por qué importa",q["motivation"]),("Evidencia de partida",q["evidence_context"]),("O1 planificado",q["o1"]),("Denominador",q["estimand"]["denominator"]),("Modelo del diseño",q["model"]+" · "+q["model_name"]+". "+q["model_why"]),("Contraste del diseño",q["stat"]),("Datos y puertas",q["data"]),("Visualización prevista",q["visual"]),("Advertencia",q["note"])]
        additions.append(f'<details class="story-arc" id="{escape(q["id"].lower())}"><summary><span>{escape(q["id"])} · PLAN_ONLY / {escape(q["status"])} · {escape(q["origin"])}</span><br>{escape(q["title"])}</summary>'+''.join(f'<p><strong>{escape(label)}:</strong> {escape(value)}</p>' for label,value in items)+f'<p>{source_links}{" · "+extra if extra else ""} · <a href="entry_pack/questions_master.json">Ficha canónica y planes internos</a></p></details>')
    start=page.index('<section id="preguntas">')
    end=page.index('</section>',start)
    page=page[:end]+''.join(additions)+page[end:]
    page=re.sub(r'Un banco · \d+ investigaciones',f'Un banco · {len(bank)} investigaciones',page,count=1)
    inspector='''<section id="inspector"><h2>Atlas de observaciones · 403 episodios</h2><p>31 temporadas × 13 episodios; 381 GUEST=0 y 22 GUEST=1. El atlas conserva ID estable, selección persistente, atributos permitidos y asignaciones exploratorias existentes; invitados no tienen asignación O1 ni scores PCA inventados. No hay imágenes de obras.</p>
<p><a href="research/visualization/atlas/index.html">Abrir atlas interactivo y seleccionar episodios</a> · <a href="research/visualization/pca/index.html">Laboratorio PCA (PLAN_ONLY; sin figuras cuantitativas)</a> · <a href="research/visualization/hf-audit/index.html">Auditoría de visualización V4/HF v01</a>.</p><p>IDs de los tres registros sin marcas: S09E10, S15E04, S26E10. La llave es EPISODE; hay títulos repetidos. <a href="research/visualization/atlas/data/atlas.json">Datos derivados del atlas</a>.</p></section>'''
    page=section(page,"inspector",inspector)
    page=section(page,"limites",'''<section id="limites"><h2>Lo que no sabemos todavía</h2><p>Las etiquetas no verifican presencia visual, causa, intención, emoción, fecha de rodaje, estilo ni identificación geográfica real. El caso Alaska plantea una pregunta comparativa, no una prueba biográfica. No confundir composición, exposición televisiva y obra física. Color e imágenes requieren permisos.</p><p>El control histórico de sensibilidad O2 se conserva en <a href="human_feedback/HF-02/v02/report.html">HF-02 v02</a> para decisión explícita. PCA y métodos jerárquico, Bernoulli y densidad son planes; no se publican cifras de ramas en revisión. Fase 1 PENDING; DR-04, DR-05b, HF-03/HF-04 no activados; audiovisual BLOQUEADO.</p></section>''')
    page=page.replace('V3 era estática con rutas superiores expuestas. V4 ofrece resultados trazables y cálculos de sensibilidad pendientes de HF-02. Historial anterior en Git.','V4 archivada: <a href="research_guide.v4.html">versión histórica</a>. V5 añade visualizaciones reutilizables, sin cambiar los resultados ni aprobar HF-02.')
    # Do not recommend re-running experiments as part of this integration.
    page=page.replace("python research/audit.py\npython research/reconcile.py\npython research/experiments.py\npython research/progressive.py\npython research/render_guide.py","python research/render_guide.py")
    page=page.replace('Falta QA visual de navegador, móvil y teclado.','Falta QA visual de navegador, móvil y teclado.')
    page=page[:page.index('<script type="application/json" id="research-data">')]+scripts(configs)+"</body></html>\n"
    page=page.replace("</head>",assets()+"</head>")
    (E/"research_guide.html").write_text(page,encoding="utf-8")
    return page

SUMMARIES={
"HF-00":("El catálogo distingue 403 episodios, 381 sin indicador de invitado y 22 con invitado; 3,221 marcas incluyen 34 flags de autoría (3,187 restantes). V02 mejora la comparación visual de prevalencias: 98/381 frente a 11/22 para montaña nevada, en lugar de comparar volúmenes brutos. Los 54 registros de evidencia incluyen 36 pendientes, 1 parcial y 17 revisados; revisado no equivale a confirmado. Aún no hay un insight sorprendente confirmado en este checkpoint de auditoría. Recomendamos priorizar asociaciones y calidad de las anotaciones; la repetición consecutiva pierde prioridad conforme al reenfoque de noviembre. No se añadieron observaciones ni experimentos. No se han verificado todas las escenas, y la revisión humana sigue pendiente.",
"V01: conteos brutos → V02: tasas con denominador por autoría y cobertura de registros; sin cambio del snapshot.","Aún no hay un insight sorprendente confirmado en este checkpoint de auditoría.","Priorizar asociaciones y medición; conservar el nulo secuencial.","Comparaciones descriptivas; créditos incompletos y QA visual integral pendiente."),
"HF-01":("El resultado más interesante de composición ya medido es 28 cabañas–invierno frente a 11.96 esperadas en 381 episodios; el lift 2.34 conserva una señal bajo los controles archivados. Lago–río coincide 3 veces frente a 42.64 bajo independencia global, sin control estacional general. No son mecanismos causales. Tres registros con 67 ceros forman un grupo de tamaño tres en el grid k=2…6; las asignaciones exactas se conservan para k=4. Las cuatro pruebas de secuencia siguen sin sustentar evitación. V02 visualiza resultados previos y anomalías con trazabilidad, sin nuevos contrastes. Recomendamos revisar primero anotaciones y la exclusión lago–río como pregunta descriptiva. No hay aprobación científica ni certificación visual de navegador.",
"V01: nulo secuencial y k=4 → V02: asociación O/E, intervalo, grid y nulo; mismos experimentos.","Cabañas e invierno 28 frente a 11.96; tres ceros registrados producen un grupo aparente.","Auditar registros de ceros y contraste descriptivo lago–río.","Sin validación de anotaciones ni control estacional de todos los pares."),
"HF-02":("La sensibilidad calculada antes del protocolo humano sigue retenida. Cambiar Jaccard por Euclídea reasigna 179/381 episodios tras alinear las etiquetas; retirar árbol reasigna 75/381. El índice Rand ajustado (ARI), acuerdo corregido por azar, para Jaccard–Euclídea es 0.109, intervalo bootstrap condicional 0.069–0.163. El cambio de métrica no es comparable con 31 reajustes omitiendo una temporada: en cada uno el ARI registrado es 1. Al retirar tres filas de 67 ceros el máximo de silhouette cambia de k=2 a k=3. V02 separa perturbaciones, muestra denominadores y conserva el carácter retenido; no ejecuta PCA ni nuevos algoritmos. Recomendamos decidir una revisión acotada de anotación y representación antes de aceptar estilos. HF-02 PENDING: sin autorización nueva, sin aprobación audiovisual.",
"V01: controles históricos en una vista → V02: comparaciones diferenciadas y contexto explícito; no avance de gate.","Las perturbaciones de representación y de muestra responden preguntas diferentes; no validan estilos.","Decidir revisión BR-09 y PCA, sin promover O2 mientras falte respuesta.","Bootstrap condicional de particiones fijas; no validación humana ni QA real completa.")
}
def hf_pages(all_configs):
    for ident in ("HF-00","HF-01","HF-02"):
        old=E/"human_feedback"/ident/"v01";dest=old.parent/"v02";dest.mkdir(exist_ok=True)
        cp=read(old/"checkpoint.json");assert cp["status"]=="DRAFT" and cp["decision_status"]=="PENDING"
        cp.update(version=2,created_at=DATE,source_commit=BASE,previous_checkpoint=ident+"/v01",status="DRAFT",decision_status="PENDING",human_approval_ref=None)
        sm=dict(zip(("summary","delta","surprise","recommendation","limitation"),SUMMARIES[ident]))
        cp["executive_summary"]=sm
        # Retain question IDs, opt-in decisions and original gate; add BR-07 where newly visible.
        if ident=="HF-01":cp["question_ids"]=sorted(set(cp["question_ids"]+["BR-07"]))
        cp["changes_since_prior"]=[dict(description=sm["delta"],previous=ident+"/v01",current=ident+"/v02",impact="Mejora de comunicación y trazabilidad; sin nuevo experimento ni decisión humana.",evidence_ref="data/visual_data.json")]
        configs=json.loads(json.dumps(all_configs[ident]))
        write(dest/"data/visual_data.json",{"source_commit":BASE,"raw_dataset_sha256":cp["dataset_hash"],"source_charts":configs,
             "scope":"Datos derivados de resultados archivados; no nuevos ajustes ni aprobación"})
        digest=sha(dest/"data/visual_data.json")
        for c in configs:
            c["chart"].update(chart_path="report.html",data_source="data/visual_data.json",dataset_hash=digest,
                 evidence_ref="data/visual_data.json",code_ref="../../../research/visualization/integration/build.py")
        cp["charts"]=[c["chart"] for c in configs]
        for insight in cp["insights"]:
            insight["evidence_refs"]=["data/visual_data.json"]
        if ident=="HF-01":
            cp["insights"].append(dict(id="HF-01-I2",headline="Cabañas–invierno supera la expectativa; lago–río aparece poco",status="VERIFIED",
              how="Contrastar coincidencias observadas frente a independencia global; control intratemporada solo para cabaña–invierno.",why="Diferencias de prevalencia no explican por sí solas la pareja.",what_for="Auditar motivos y rivales antes de ampliar.",limitations=sm["limitation"],evidence_refs=["data/visual_data.json"]))
        # Reframe the choices in v02, preserving the question IDs and prior version.
        q=cp["user_questions"][0]
        if ident=="HF-00":
            q.update(question="¿Priorizamos asociaciones descriptivas y calidad de anotaciones antes de color?",options=["Asociaciones y anotación","Reorientar prioridades"],recommended_option="Asociaciones y anotación")
        if ident=="HF-01":
            q.update(question="¿Qué revisamos primero: los tres registros de ceros, lago–río o cabañas–invierno?",options=["Registros de ceros","Lago–río","Cabañas–invierno"],recommended_option="Registros de ceros")
        q.update(reason=sm["recommendation"],human_response=None,responded_at=None)
        cp["recommendation"]["proposed_action"]=sm["recommendation"]
        cp["recommendation"]["next_action"]="Revisar evidencia, resolver QA visual y registrar decisión humana explícita."
        for k in ("mobile_checked","desktop_checked","keyboard_checked"):cp["qa"][k]=False
        cp["qa"]["summary_first"]=True
        write(dest/"checkpoint.json",cp)
        questions="".join(f'<li>{escape(q["question"])}<br>Opciones: {escape(" / ".join(q["options"]))}. Recomendación v02: {escape(q["recommended_option"])}. Si se pospone: {escape(q["impact_if_postponed"])}.</li>' for q in cp["user_questions"])
        extra={"HF-00":"Contexto: Ross sirvió en la Fuerza Aérea y estuvo destinado en Alaska; el catálogo de televisión es una tabla de episodios, no un inventario físico de obras. No inferir autoría individual por GUEST.",
               "HF-01":"Cómo: comparación de observados y esperados, bootstrap de temporadas y controles archivados. Por qué: distinguir prevalencia, volumen y codificación. Para qué: seleccionar una pregunta falsable. El q de lago–río no implica control de temporada ni causalidad.",
               "HF-02":"Cálculos O2 retenidos: no se incorporan a descubrimientos promovidos en la guía. ARI = acuerdo entre particiones corregido por azar, no verdad artística. Doce familias vs 64 etiquetas: ARI 0.308; 31 reajustes de temporada: ARI 1 en cada uno. PCA PLAN_ONLY; nuevos algoritmos no ejecutados en esta integración."}[ident]
        page=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{ident} v02 · Bob Ross · revisión científica</title><style>body{{margin:0;background:#f8f5ee;color:#152e34;font:16px/1.6 system-ui,sans-serif}}main{{max-width:1000px;margin:auto;padding:16px}}h1{{line-height:1.2}}h2{{margin-top:24px}}a{{color:#17576a}}table{{width:100%;border-collapse:collapse}}td,th{{border-bottom:1px solid #c3cec8;text-align:left;padding:7px}}.status{{padding:12px;background:#f9ebce;border-left:4px solid #9a502f}}.scroll{{overflow:auto}}code{{overflow-wrap:anywhere}}:focus-visible{{outline:3px solid #a34b2d}}</style>{assets()}</head><body><main>
<h1>{ident} · revisión v02</h1><p class="status">{DATE} · DRAFT · PENDING · resultados archivados, no aprobación</p>
<section aria-labelledby="summary-title"><h2 id="summary-title">Resumen ejecutivo</h2><p>{escape(sm["summary"])}</p></section>
<section><h2>Desde v01</h2><p>{escape(sm["delta"])}</p><p>{escape(extra)}</p><p><a href="../v01/report.html">Versión anterior, intacta</a></p></section>
<section><h2>Evidencia y controles</h2>{''.join(figure(c) for c in configs)}</section>
<section><h2>Decisiones para revisión, no aprobadas</h2><p>{escape(sm["recommendation"])}</p><ul>{questions}</ul><p>Por defecto: conservar cálculos, esperar HF-02, no activar O2/O3 ni audiovisual.</p></section>
<section><h2>Límites, evidencia y reproducibilidad</h2><p>{escape(sm["limitation"])}</p><p><a href="checkpoint.json">Metadatos</a> · <a href="data/visual_data.json">Datos derivados y procedencia</a> · <a href="feedback.md">Decisión registrada</a> · <a href="../../../research_guide.html">Guía científica</a> · <a href="../../../research/visualization/hf-audit/README.md">Auditoría</a>.</p><p>Fuente: Walt Hickey/FiveThirtyEight, CC BY 4.0. Sin obras, imágenes ni video. SHA-256 del snapshot: <code>{escape(cp["dataset_hash"])}</code>; datos de esta revisión: <code>{digest}</code>.</p></section>
</main>{scripts(configs)}</body></html>'''
        (dest/"report.html").write_text(page,encoding="utf-8")
        (dest/"feedback.md").write_text(f"# {ident} v02 · {DATE}\n\n**DRAFT / PENDING.** Sin respuesta humana o aprobación nueva.\n\n- Antes: [v01](../v01/report.html).\n- Cambio: {sm['delta']}\n- Recomendación: {sm['recommendation']}\n- Decisión requerida: {cp['user_questions'][0]['question']}\n- Si se pospone: conservar evidencia, sin promover O2/O3 ni audiovisual.\n- QA de navegador pendiente; ver integración.\n",encoding="utf-8")

def cluster_review(configs):
    """Presentation-only fallback for the unlocated cluster PR; no scientific refits."""
    from collections import Counter
    source=R/"visualization/atlas/data/atlas.json"
    d=read(source); assert d["pca"] is None
    host=[r for r in d["episodes"] if r["author"]=="host"]
    assert len(host)==381 and all(r["clusters"] is not None for r in host)
    medoids=d["cluster"]["medoids"]
    groups=sorted({r["clusters"]["jaccard"] for r in host})
    assert groups==list(range(4))
    family=list(d["familyDefinitions"]); labels={k:v["label"] for k,v in d["familyDefinitions"].items()}
    def profile(records):
        n=len(records)
        return rows("id label value count denom overall",[(k,labels[k],100*sum(k in x["families"] for x in records)/n,
            sum(k in x["families"] for x in records),n,100*sum(k in x["families"] for x in host)/381) for k in family])
    views=[]
    for i,records in [("all",host)]+[(str(g),[r for r in host if r["clusters"]["jaccard"]==g]) for g in groups]:
        n=len(records); lab="Todos" if i=="all" else f"Grupo {int(i)+1}"
        views.append(view(i,lab,context("381 GUEST=0; subconjunto por asignación archivada",n,f"{n} registros de la vista","prevalencia (%)","Prevalencia global por familia en tabla; no contraste inferencial","Agregado de presentación; etiquetas no independientes."),profile(records)))
    pc=config("cluster-profile","¿Qué atributos predominan en cada grupo?","BR-09",dict(type="bar",label="label",value="value",valueLabel="Prevalencia (%)",valueDomain=[0,100]),
     fields(("id","ID"),("label","Familia"),("value","% en vista"),("count","n"),("denom","N"),("overall","% global")),views,source,
     "Perfiles de 12 familias por grupo de Jaccard k=4; el filtro cambia denominador. No estilos validados.")
    cs=[pc]
    for method,label in [("euclidean","Euclídea"),("without_tree","Sin árbol")]:
        ct=Counter((r["clusters"]["jaccard"],r["clusters"][method]) for r in host)
        assert sum(ct.values())==381
        m=config("cluster-transition-"+method,"Coasignación Jaccard / "+label,"BR-09",dict(type="heatmap",x="x",y="y",value="value",xLabel=label+" · grupo",yLabel="Jaccard · grupo"),
          fields(("id","ID"),("x","Grupo alternativo"),("y","Grupo Jaccard"),("value","Episodios")),
          [view("all","381 episodios",context("GUEST=0, asignaciones O1 archivadas",381,"381 episodios con ambas asignaciones","episodios","Conteo de coasignación; números locales no alineados","Descriptivo, no tasa de cambio ni evidencia de estilos."),
          rows("id x y value",[(f"{a}-{b}",f"G{b+1}",f"G{a+1}",ct[a,b]) for a in groups for b in groups]))],source,
          "Los grupos tienen nombres locales: no interpretar diagonal como acuerdo alineado. La comparación con matching permanece retenida en HF-02.",True)
        cs.append(m)
    cs=[configs["guide"][2],configs["guide"][3],*cs]
    for c in cs: c["chart"]["chart_path"]="cluster_review.html"
    # Do not mutate guide/HF config objects outside this call.
    representatives="".join(f'<li>Grupo {i+1}: <a href="../atlas/index.html#observation={escape(mid)}">{escape(mid)}</a> · {escape(next(r["title"] for r in host if r["id"]==mid))}</li>' for i,mid in enumerate(medoids))
    page=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Revisión de agrupamientos · Bob Ross</title>
<style>body{{margin:0;background:#f8f5ee;color:#152e34;font:16px/1.6 system-ui}}main{{max-width:1050px;padding:16px;margin:auto}}a{{color:#17576a}}table{{border-collapse:collapse;width:100%}}td,th{{padding:7px;text-align:left;border-bottom:1px solid #bccbc6}}.scroll{{overflow:auto}}.notice{{background:#f8e7c7;padding:12px;border-left:4px solid #9a502f}}</style>{assets()}</head><body><main>
<h1>Revisión del agrupamiento existente</h1><p class="notice">DRAFT · asignaciones O1 archivadas, sin nuevo modelo. Vista inicial de #28; no sustituye una revisión científica independiente. El complemento reconstruido se enlaza abajo; no se recuperó el original.</p>
<p>381 registros sin invitado; tres de 67 ceros (S09E10, S15E04, S26E10). El resultado relevante es la sensibilidad a codificación, no una clasificación de estilos. El valor k es el número de grupos; medoid = observación representativa de un grupo.</p>
{''.join(figure(c) for c in cs)}
<h2>Representantes observados</h2><ul>{representatives}</ul>
<p>Los tres registros de ceros requieren inspección independiente; no etiquetarlos como cuadros vacíos. <a href="../atlas/index.html">Atlas de los 403 episodios</a>. No se dispone de validación visual de estilos.</p>
<h2>Comparación de mecanismos: plan pendiente</h2><ul><li>K-medoids: O1 parcial; otras inicializaciones pendientes.</li><li>Jerárquico: enlaces promedio/completo, plan.</li><li>Clases latentes Bernoulli: plan.</li><li>DBSCAN sobre Jaccard: plan.</li></ul>
<p><a href="../clusters/index.html">Abrir el complemento de agrupamientos</a>: silhouette O1, todos los tamaños y representantes para k=2–6, perfiles únicos y comparación de métodos PLAN_ONLY.</p>
<p>Los cálculos de sensibilidad históricos O2 (silhouette al excluir ceros, matching, ARI y omisión de temporada) se revisan únicamente en <a href="../../../human_feedback/HF-02/v02/report.html">HF-02 v02, DRAFT</a>. No se importan configuraciones de PR #20 ni se ejecutan otras O2/O3. <a href="../pca/index.html">PCA PLAN_ONLY</a>.</p>
<p><a href="cluster_review_manifest.json">Manifiesto</a> · <a href="../../results/cluster_assignments.csv">Asignaciones archivadas</a> · <a href="../atlas/data/atlas.json">Perfiles derivados</a> · <a href="../../../research_guide.html">Guía científica</a>.</p></main>{scripts(cs)}</body></html>'''
    (HERE/"cluster_review.html").write_text(page,encoding="utf-8")
    write(HERE/"cluster_review_manifest.json",{"episode_id":"bob-ross","module_id":"cluster_review","source_commit":BASE,"status":"DRAFT",
      "charts":[c["chart"] for c in cs],"limitations":["Vista inicial de #28; el complemento reconstruido está en ../clusters/index.html. Parche original no recuperado.","No nuevos ajustes ni promoción O2; HF-02 sigue PENDING.","QA navegador pendiente; datos de etiquetas, no imágenes."]})


def main():
    configs=make_configs()
    render_guide(configs["guide"])
    hf_pages(configs)
    cluster_review(json.loads(json.dumps(configs)))
    inputs=[E/"research_guide.v4.html",E/"entry_pack/questions_master.json",R/"PROTOCOL_BR15_BR17.md",R/"context_intro.html",R/"execution_registry.json",R/"results/o1_results.json",
            R/"results/associations.csv",R/"progressive_results/br09_o2.json",R/"visualization/hf-audit/evidence/numerical_checks.json",E/"data/elements-by-episode.csv",R/"visualization/atlas/data/atlas.json",CODE,
            *(E/"human_feedback").glob("HF-*/v01/checkpoint.json")]
    # Shared resource references outside episode are named explicitly.
    outputs=[E/"research_guide.html",*(R/"figures").glob("*.svg"),HERE/"cluster_review.html",HERE/"cluster_review_manifest.json",
             *(p for p in (E/"human_feedback").glob("HF-*/v02/**/*") if p.is_file())]
    write(R/"guide_build.json",{"version":"V5-integration-draft","renderer_sha256":sha(CODE),"inputs":{str(p.relative_to(E)):sha(p) for p in sorted(inputs)},
      "shared_inputs":{str(p.relative_to(REPO)):sha(p) for p in (CORE/"report_views.py",CORE/"adl-visual.js",CORE/"adl-visual.css")},
      "outputs":{str(p.relative_to(E)):sha(p) for p in sorted(outputs)},
      "gate":"HF-02 PENDING; O2 WITHHELD; PCA PLAN_ONLY; F1 PENDING"})
    print("V5 integrated guide, HF-00/01/02 v02 DRAFT; no experiments or approvals changed")
if __name__=="__main__":main()
