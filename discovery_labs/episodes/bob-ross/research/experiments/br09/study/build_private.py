#!/usr/bin/env python3
"""Build a private, data-only Spanish HTML/PDF from the scoped O2 JSON."""
from __future__ import annotations
import argparse, base64, html, json, math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

PALETTE=["#235b4b","#cf814b","#55799a"]
INK="#19342C"; PAPER="#fbfaf5"; GRAY="#58675f"; GREEN="#235b4b"
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                     "axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,"text.color":INK,
                     "figure.facecolor":"white","axes.facecolor":"white"})
def pct(x): return "N/D" if x is None else f"{100*x:.1f}%"
def num(x): return "N/D" if x is None else f"{x:.3f}"
def save(fig,path):
    fig.tight_layout();fig.savefig(path,dpi=175,bbox_inches="tight");plt.close(fig)
def titles(d):
    return {r["core"]:f"N{r['core']} · {r['size']} episodios" for r in d["historical_cores"]}

def charts(d,out):
    h=d["historical_cores"]; label=titles(d)
    fig,ax=plt.subplots(figsize=(8.6,4.8))
    y=np.arange(len(h)); offsets=(-.22,0,.22)
    for j,(key,name) in enumerate([("refit_survival","20 celdas nuevas"),("temporal_median","Omisión de temporadas"),("dropout_median","Pérdida de etiquetas")]):
        values=[r[key] if r[key] is not None else np.nan for r in h]
        ax.barh(y+offsets[j],values,height=.20,label=name,color=PALETTE[j])
    ax.axvline(.7,color="#a43e31",ls="--",lw=1.4,label="Criterio 70%")
    ax.set(yticks=y,yticklabels=[label[r["core"]] for r in h],xlim=(0,1.03),xlabel="Fracción de pares históricos que siguen juntos")
    ax.set_xticks(np.arange(0,1.01,.2),[f"{int(v*100)}%" for v in np.arange(0,1.01,.2)])
    ax.invert_yaxis(); ax.legend(loc="lower center",bbox_to_anchor=(.5,-.35),ncol=2,frameon=False,fontsize=9)
    save(fig,out/"survival.png")
    # Null figure: use only valid realizations; retain count of invalid.
    val=[v["T"]*100 for v in d["nulls"] if v["valid"]]
    fig,ax=plt.subplots(figsize=(8.6,3.6))
    if val:
        ax.hist(val,bins=np.linspace(0,100,21),color="#b1c7be",edgecolor="white")
        ax.axvline(d["baseline_378"]["T"]*100,color="#a64631",lw=2.6,label=f"Observado: {pct(d['baseline_378']['T'])}")
        ax.legend(frameon=False,loc="upper left")
    else: ax.text(.5,.5,"No hay réplicas nulas válidas",transform=ax.transAxes,ha="center")
    ax.set(xlim=(0,100),xlabel="Episodios en núcleos ≥20 (% de 378)",ylabel="Réplicas nulas válidas")
    save(fig,out/"null.png")
    # Prevalence contrast by profile, first all hosts excluding 3, then nuclei.
    vars=list(d["dictionary"]["families"])
    vals=np.array([[h[0]["baseline_prevalences"][v] for v in vars]]+[[r["motifs"][v] for v in vars] for r in h])
    fig,ax=plt.subplots(figsize=(10,3.8))
    im=ax.imshow(vals,aspect="auto",vmin=0,vmax=1,cmap=LinearSegmentedColormap.from_list("forest",["#f7f4eb","#90b9a7","#235b4b"]))
    for i in range(vals.shape[0]):
        for j in range(vals.shape[1]): ax.text(j,i,f"{vals[i,j]*100:.0f}",ha="center",va="center",fontsize=8,color="white" if vals[i,j]>.67 else INK)
    ax.set_xticks(list(range(len(vars))),vars,rotation=40,ha="right")
    ax.set_yticks(range(len(vals)),["Población 378"]+[f"N{r['core']} ({r['size']})" for r in h])
    ax.set_title("Porcentaje con motivo registrado",loc="left",fontsize=11);fig.colorbar(im,ax=ax,shrink=.7)
    save(fig,out/"profiles.png")
    fig,ax=plt.subplots(figsize=(8.6,3.5))
    for i,r in enumerate(h):
        a=r["pc1_archive"];ax.hlines(i,a["min"],a["max"],color="#a9c3b9",lw=5);ax.plot(a["median"],i,"o",color=GREEN)
    ax.set_yticks(range(len(h)),[f"N{r['core']} ({r['size']})" for r in h]);ax.invert_yaxis()
    ax.set_xlabel("Score PC1 (12 familias centradas; archivo PR20)")
    ax.axvline(0,color="#9ba8a2",ls="--",lw=1)
    save(fig,out/"pc1.png")
    return ["survival.png","null.png","profiles.png","pc1.png"]

def body(d):
    h=d["historical_cores"]; ns=d["null_summary"]; a=d["baseline_378"]; s=d["baseline_20_cells"]
    passn=sum(r["criterion_pass"] for r in h)
    validt=sum(r["valid"] for r in d["temporal"]);validd=sum(r["valid"] for r in d["dropout"])
    pr=(f"p Monte Carlo = {ns['p']:.3f}" if ns["p"] is not None else f"No se informa p confirmatoria: {ns['valid']}/{ns['n']} réplicas válidas.")
    q=ns["T_quantiles"]; null_text=(f"Mediana nula {pct(q[1])}; percentiles 5–95: {pct(q[0])}–{pct(q[2])}." if q else "Sin nulos válidos.")
    if ns["p"] is not None and ns["p"]<=.05:
        inference="La masa de núcleos supera la referencia nula elegida; esto apoya estructura compositiva adicional a las dependencias conservadas, no clases artísticas."
    elif ns["p"] is not None:
        inference="La masa de núcleos no supera de forma convincente la referencia nula; no afirmar clases por el mero hecho de encontrar grupos."
    else: inference="El contraste inferencial queda inconcluso por el criterio de validez fijado antes de calcular. La comparación nula es descriptiva."
    headline=f"De {len(h)} núcleos históricos, {passn} cumplen el criterio prospectivo de persistencia"
    summary=f"Con la misma colección congelada de 403 episodios (381 anfitrión; 378 tras separar tres registros sin etiquetas), se reajustaron cuatro mecanismos sin optimizar el número de grupos. {headline}. En la línea base nueva, {s['large_n']}/378 episodios quedan en núcleos ≥20 bajo las 20 celdas. El contraste sobre 10 celdas y {ns['n']} nulos arroja {pr}. {inference} El propósito es preservar composiciones recurrentes y casos frontera, no bautizar estilos."
    desc=f"Se conservaron 12 familias y 60 etiquetas; se excluyeron autoría, constantes y coincidencias exactas. El conjunto de los tres ceros no es evidencia de lienzos vacíos. Las 20 celdas contienen cuatro mecanismos (los dos enlaces jerárquicos son variantes), dos representaciones y dos poblaciones; k=3 para medoids, jerárquico y Bernoulli; DBSCAN ε=.40 y 5 vecinos. Ocho inicios en los modelos estocásticos. No se eligió k a posteriori. Reajustes totales: {d['new_model_fits']:,} celdas, incluidas réplicas; no son experimentos independientes ni otros k."
    context="Ross sirvió veinte años en la Fuerza Aérea de EE. UU.; recibió formación pictórica durante su destino en Alaska. Con el óleo húmedo sobre húmedo, aprendido de William Alexander, convirtió la pintura en un proceso televisivo. The Joy of Painting se emitió originalmente entre 1983 y 1994 (cronología Smithsonian). El catálogo registra 22 episodios con invitados; Steve Ross participó. Ross murió de linfoma en 1995; ni enfermedad ni emociones se observan en el CSV. El Smithsonian identifica tres versiones de On a Clear Day (S14E08), de estudio, grabación y libro. Un episodio no equivale a un lienzo único. Colección, exposición y licencia son distintas; no se reproducen obras."
    method=f"Referencia nula: {len(d['dictionary']['null_blocks'])} bloques conectados de etiquetas; se permutan conjuntamente dentro de temporada, se conservan marginales y dependencias internas y se rompen relaciones entre bloques. No mantiene carga exacta de motivos por fila. El estadístico primario es la fracción de los 378 episodios en núcleos ≥20; el ruido cuenta en denominador. {ns['valid']}/{ns['n']} nulos válidos. {null_text} {pr}"
    stability=f"En seis reajustes se omiten bloques contiguos de temporadas; se evalúa en episodios retenidos, no en los omitidos ni fuera de muestra. En 20 perturbaciones se retiran bloques de motivos con probabilidad 5% por episodio (supuesto de estrés, no error estimado). {validt}/6 y {validd}/20 réplicas válidas. Umbral fijado: 70% de supervivencia en refit, mediana temporal y mediana dropout; mínimo 5 y 18 réplicas válidas. Se evalúa por pares históricos; el par no asignado es fracaso."
    from collections import Counter
    invalid=Counter(x for r in d["nulls"] for x in r["invalid"])
    null_fail=(" Celdas inválidas por método: "+", ".join(f"{k} ({v})" for k,v in sorted(invalid.items()))+". Conservar las réplicas válidas puede introducir sesgo de selección; no sustituye el contraste preregistrado.") if invalid else ""
    method+=null_fail
    conclusions="No hay apoyo para tratar los seis conjuntos como clases robustas bajo este protocolo. La supervivencia de pares y las afinidades graduales sirven como evidencia descriptiva, no como prueba de que un modelo continuo sea superior. No reajustar el umbral, los inicios ni la referencia nula después del resultado."
    return dict(conclusions=conclusions,headline=headline,summary=summary,context=context,desc=desc,method=method,stability=stability,inference=inference,null_text=null_text,pr=pr,passn=passn)

def tab_data(d):
    cores=[["Núcleo","n","Refit","Temporada","Dropout","Criterio"]]+[
        [f"N{r['core']}",str(r["size"]),pct(r["refit_survival"]),pct(r["temporal_median"]),pct(r["dropout_median"]),"Cumple" if r["criterion_pass"] else "No cumple"] for r in d["historical_cores"]]
    bounds=[["Episodio / título","Motivos registrados","1.º","2.º","Brecha"]]+[
        [f"{r['id']} · {r['title']}",", ".join(r["motifs"]),f"N{r['best']['core']} {pct(r['best']['affinity'])}",f"N{r['second']['core']} {pct(r['second']['affinity'])}",pct(r["gap"])] for r in d["frontiers"]]
    examples=[["Núcleo","Motivos en ≥80%","Ejemplo (no medoid)"]]+[
        [f"N{r['core']} · {r['size']}",", ".join(f"{k} {pct(v)}" for k,v in r["motifs"].items() if v>=.8) or "Ninguno",r["examples"][0]["id"]+" · "+r["examples"][0]["title"]] for r in d["historical_cores"]]
    return cores,bounds,examples

def mechanism_table(d):
    labels={"medoids":"k-medoids","average":"Jerárquico promedio","complete":"Jerárquico completo","bernoulli":"Bernoulli","density":"DBSCAN"}
    rows=[["Variante","12 familias · 381 / 378","60 etiquetas · 381 / 378"]]
    def formatfit(v):
        return "/".join(map(str,v["sizes"]))+f" (+{v['noise']} ruido)"
    for method,name in labels.items():
        cells=[name]
        for rep in ("familias","etiquetas"):
            cells.append(" → ".join(formatfit(d["baseline_metrics"][f"{rep}_{n}:{method}"]) for n in (381,378)))
        rows.append(cells)
    return rows

def pdf(d,b,out):
    BASE="/usr/share/fonts/truetype/dejavu/"
    pdfmetrics.registerFont(TTFont("DVS",BASE+"DejaVuSans.ttf"));pdfmetrics.registerFont(TTFont("DVB",BASE+"DejaVuSans-Bold.ttf"))
    pdfmetrics.registerFontFamily("DVS",normal="DVS",bold="DVB",italic="DVS",boldItalic="DVB")
    sty={k:ParagraphStyle(k,fontName=f,fontSize=size,leading=lead,textColor=colors.HexColor(color),spaceAfter=sp)
         for k,f,size,lead,color,sp in [("title","DVB",24,29,INK,13),("h","DVB",18,23,INK,10),("sub","DVB",12,16,GREEN,7),("p","DVS",10,14,INK,8),("small","DVS",8.2,11,GRAY,5),("cell","DVS",8.1,11,INK,0),("thead","DVB",8.2,11,"#ffffff",0)]}
    p=lambda t,k="p":Paragraph(html.escape(str(t)),sty[k])
    doc=SimpleDocTemplate(str(out/"Bob-Ross-BR09-estudio-privado.pdf"),title="BR-09 · Núcleos persistentes y paisajes fronterizos",author="AI Discovery Labs · revisión privada",pagesize=A4,rightMargin=39,leftMargin=39,topMargin=43,bottomMargin=43)
    flow=[]
    def section(num,title): flow.extend([p(f"{num}  {title}","h")])
    def img(name,maxh):
        from PIL import Image as PI
        w,h=PI.open(out/name).size
        ww=min(510,maxh*w/h);flow.append(Image(str(out/name),width=ww,height=ww*h/w));flow.append(Spacer(1,5))
    def table(rows,widths):
        data=[[p(x,"thead" if i==0 else "cell") for x in row] for i,row in enumerate(rows)]
        t=Table(data,colWidths=widths,repeatRows=1,hAlign="LEFT")
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor(GREEN)),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.HexColor("#f2f5ef"),colors.white]),("VALIGN",(0,0),(-1,-1),"TOP"),("BOTTOMPADDING",(0,0),(-1,-1),7),("TOPPADDING",(0,0),(-1,-1),7),("LINEBELOW",(0,-1),(-1,-1),.5,colors.HexColor("#b4c1b9"))]))
        flow.extend([t,Spacer(1,8)])
    cores,bounds,examples=tab_data(d)
    flow.extend([p("AI DISCOVERY LABS   /   BR-09   /   REVISIÓN PRIVADA","sub"),p("Los núcleos persistentes\ny los paisajes fronterizos","title"),p("29 de noviembre de 2026 · Ejecución científica acotada, no aprobación de resultados","small"),
                 p("Contexto histórico","sub"),p(b["context"]),p("Resumen ejecutivo","sub"),p(b["summary"]),p("Qué cambió","sub"),p("Antes: 20 configuraciones archivadas sugerían seis núcleos grandes. Ahora: reajustes nuevos, referencias nulas, omisiones de temporadas y estrés de anotaciones permiten distinguir persistencia de una clasificación frágil."),p("Lectura recomendada","sub"),p("Un núcleo es una intersección de asignaciones, no un estilo o una categoría geográfica. El análisis conserva casos frontera y clasificaciones no concluyentes."),p(b["conclusions"])])
    flow.append(PageBreak());section("01","¿Qué núcleos persisten?")
    img("survival.png",260)
    flow.extend([p("Figura 1. Referencia: pares de los seis núcleos históricos de ≥20 episodios. Medianas entre réplicas válidas; no intervalos de confianza. La línea muestra el criterio prospectivo del 70%.","small"),p(b["stability"])])
    table(cores,[65,35,88,104,98,111])
    flow.append(PageBreak());section("02","¿Basta el azar condicionado?")
    img("null.png",190)
    flow.extend([p("Figura 2. Distribución de T en los nulos válidos y valor observado. Población fija: 378. Las frecuencias de motivos y dependencias internas siguen presentes.","small"),p(b["method"]),p(b["inference"],"sub"),p(b["desc"]),p("Advertencia: no tratar la ausencia de evidencia de estructura adicional como evidencia de ausencia de motivos recurrentes. El nulo evalúa una hipótesis de codificación concreta.")])
    flow.append(PageBreak());section("03","¿Qué contienen los núcleos?")
    img("profiles.png",190)
    flow.append(p("Figura 3. Prevalencias en seis núcleos históricos y la población de 378. Nombres de motivos según la familia binaria; no equivalen a objetos comprobados de una pintura. Escala 0–100%.","small"))
    table(examples,[78,260,165])
    flow.append(PageBreak());section("04","Gradientes y paisajes frontera")
    img("pc1.png",175)
    flow.extend([p("Figura 4. Rango mínimo–máximo y mediana de scores PC1 archivados, familias centradas. Proyección de la misma matriz, no validación independiente; scores redondeados en PR20.","small"),p("Casos frontera: menor diferencia entre las dos mejores afinidades, con afinidad ≥50% y soporte conjunto ≥80%. Afinidad es la proporción de coasignaciones con los miembros del núcleo en celdas donde ambos fueron asignados; no probabilidad de estilo.")])
    table(bounds,[151,141,72,72,67])
    flow.extend([p("Interpretación","sub"),p("Las composiciones que conectan núcleos son prioritarias para contrastar explicaciones por motivos. Revisar anotaciones o imágenes sólo con permisos; no inferir escena, emoción ni intención.")])
    flow.append(PageBreak());section("05","¿Qué cambia entre mecanismos?")
    flow.extend([p("Tamaños de grupos ordenados de mayor a menor; 381 → 378 episodios. El número de grupos es un parámetro fijo en las tres familias de métodos con k; DBSCAN decide densidades y ruido.", "small")])
    table(mechanism_table(d),[116,193,194])
    flow.extend([p("Sensibilidad a los registros sin etiquetas","sub"),p("S09E10, S15E04 y S26E10 se separan de la población analítica. La comparación de tamaños sirve para examinar sensibilidad, no equivale a comparar pertenencias episodio a episodio. La evidencia JSON contiene las métricas de acuerdo con el archivo del PR20, siluetas y convergencia."),
                 p("El consenso estricto de diez celdas (378) y veinte celdas (ambas poblaciones) difiere. Episodios en núcleos ≥20: "+str(d["baseline_378"]["large_n"])+" frente a "+str(d["baseline_20_cells"]["large_n"])+". Es una intersección de restricciones adicionales, no efecto causal aislado de los tres ceros."),
                 p("Decisión","sub"),p(b["conclusions"])])
    flow.append(PageBreak());section("06","Método, procedencia y decisión")
    flow.extend([p("Fuentes y reproducibilidad","sub"),p("CSV congelado FiveThirtyEight/data, CC BY 4.0, 403 episodios × 69 columnas. SHA-256: "+d["source_sha"],"small"),
                 p("Código PR20 fijado: 5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb; protocolo preregistrado PR31: 5045526ac9b1857100ba99385477ce3dac561940. Semilla raíz 20261129; subsemillas por clave. Versiones: "+", ".join(f"{k} {v}" for k,v in d["versions"].items()),"small"),
                 p("Fuentes históricas: VA (2016), news.va.gov/29031/air-force-veteran-bob-ross/; Bob Ross Inc. (biografía), bobross.com/about-bob-ross/; Smithsonian, objeto 2019.0078.05, americanhistory.si.edu/collections/object/nmah_1934709; informe institucional 2019 p. 39. Las tres fichas fueron recuperadas indexadas en la revisión histórica; no se ha reconciliado todo el inventario físico. Litigio RSR Art v. Bob Ross Inc. (2019): no presupone proceso judicial abierto ni propiedad individual actual. No reproducimos pinturas.","small"),
                 p("Qué no concluye","sub"),p("Estilos artísticos, emociones, ubicaciones geográficas o causalidad. No se valida con un evaluador humano independiente, no se prueban nuevas k, no se mide error de anotación real. Los nulos mantienen bloques de dependencias y no consumen referencias geográficas. Un patrón estable puede deberse a la ontología."),
                 p("Estado de decisión","sub"),p("JC autorizó concretar BR-09. El alcance específico permite ejecución privada. El HF-02 global, promoción editorial, HF-03, HF-04 y audiovisual permanecen pendientes o bloqueados. El lector no se sincroniza sin su autorización y QA. Datos y resultados detallados se conservan por separado para revisión.")])
    def footer(canvas,doc):
        canvas.saveState();canvas.setStrokeColor(colors.HexColor("#bac8be"));canvas.line(39,34,A4[0]-39,34);canvas.setFont("DVS",8);canvas.setFillColor(colors.HexColor(GRAY));canvas.drawString(39,22,"AI Discovery Labs · BR-09 · revisión privada / datos solamente");canvas.drawRightString(A4[0]-39,22,str(doc.page));canvas.restoreState()
    doc.build(flow,onFirstPage=footer,onLaterPages=footer)

def html_report(d,b,out):
    esc=html.escape
    def t(rows):
        return "<div class='scroll'><table>"+"".join("<tr>"+"".join(f"<{'th' if i==0 else 'td'}>{esc(str(v))}</{'th' if i==0 else 'td'}>" for v in row)+"</tr>" for i,row in enumerate(rows))+"</table></div>"
    def fig(name,alt,cap):
        data=base64.b64encode((out/name).read_bytes()).decode()
        return f"<figure><img alt='{esc(alt)}' src='data:image/png;base64,{data}'><figcaption>{esc(cap)}</figcaption></figure>"
    c,fr,ex=tab_data(d)
    content=f"""<!doctype html><html lang='es'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>BR-09 estudio privado</title><style>body{{font-family:system-ui;color:#19342c;background:#fbfaf5;margin:auto;max-width:920px;padding:24px;line-height:1.58}}h1{{font-size:clamp(30px,5vw,52px);line-height:1.12}}h2{{border-top:2px solid #235b4b;padding-top:20px}}.tag{{color:#235b4b;font-weight:700}}figure{{margin:12px 0;background:white;padding:10px;border:1px solid #cfd8ce}}img{{width:100%;height:auto}}figcaption{{font-size:.9em;color:#58675f}}table{{border-collapse:collapse;min-width:550px;width:100%;background:#fff}}td,th{{padding:10px;text-align:left;border-bottom:1px solid #cfd8ce}}th{{background:#235b4b;color:white}}.scroll{{overflow:auto}}.notice{{padding:18px;background:#e7eee9;border-left:5px solid #235b4b}}a{{color:#235b4b}}</style></head><body><p class='tag'>AI DISCOVERY LABS · BR-09 · REVISIÓN PRIVADA</p><h1>Los núcleos persistentes y los paisajes fronterizos</h1><p>29 de noviembre de 2026 · No aprobación científica</p><h2>Contexto</h2><p>{esc(b['context'])}</p><h2>Resumen ejecutivo</h2><div class='notice'>{esc(b['summary'])}</div><h2>01 · ¿Qué núcleos persisten?</h2>{fig('survival.png','Supervivencia de pares por núcleo y perturbación','Figura 1. Fracción de pares históricos juntos, medias no inferidas: medianas de réplicas válidas. Umbral 70%.')}{t(c)}<p>{esc(b['stability'])}</p><h2>02 · ¿Basta el azar condicionado?</h2>{fig('null.png','Histograma de masa en núcleos bajo referencia nula y dato observado','Figura 2. Sólo réplicas válidas; denominador 378.') }<p>{esc(b['method'])}</p><p><strong>{esc(b['inference'])}</strong></p><p>{esc(b['desc'])}</p><h2>03 · ¿Qué contienen los núcleos?</h2>{fig('profiles.png','Mapa de calor de prevalencias por núcleo y población','Figura 3. Frecuencias porcentuales de motivos registrados; no objetos visualmente confirmados.')}{t(ex)}<h2>04 · Gradientes y casos frontera</h2>{fig('pc1.png','Rangos de PC1 histórico por núcleo','Figura 4. Rango y mediana de PC1 familias centradas. Misma matriz; no corroboración externa.')}{t(fr)}<p>Se muestran hasta cinco casos según brecha de afinidad y cobertura, no estilos. No se incluyen imágenes de las pinturas.</p><h2>05 · ¿Qué cambia entre mecanismos?</h2><p>Tamaños de grupos ordenados; 381 → 378 episodios. Número fijado salvo DBSCAN.</p>{t(mechanism_table(d))}<p>S09E10, S15E04 y S26E10 se separan de la población analítica. La diferencia entre 10 y 20 celdas es acumulación de restricciones, no efecto causal aislado de los tres ceros.</p><p>{esc(b['conclusions'])}</p><h2>06 · Reproducibilidad y límites</h2><p>CSV SHA-256 {d['source_sha']}; semilla {d['seed']}; versiones {esc(str(d['versions']))}. <a href='https://github.com/jcval94/DataCollectionMov/pull/31'>PR31</a>. El protocolo se fijó antes de calcular, commit 5045526ac9b1857100ba99385477ce3dac561940. Fuentes históricas: <a href='https://news.va.gov/29031/air-force-veteran-bob-ross/'>VA</a>, <a href='https://www.bobross.com/about-bob-ross/'>Bob Ross Inc.</a>, <a href='https://americanhistory.si.edu/collections/object/nmah_1934709'>Smithsonian</a>. Derechos: datos solamente, no imágenes. El contraste no conserva la carga de motivos por fila; antecedentes de codificación, no estilos. HF-02 global y promoción editorial pendientes, audiovisual bloqueado.</p></body></html>"""
    (out/"Bob-Ross-BR09-estudio-privado.html").write_text(content,encoding="utf-8")
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("data",type=Path);ap.add_argument("out",type=Path);a=ap.parse_args()
    a.out.mkdir(parents=True,exist_ok=True);d=json.loads(a.data.read_text());charts(d,a.out);b=body(d);pdf(d,b,a.out);html_report(d,b,a.out)
