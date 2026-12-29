"""Reporte visual de cobertura (HTML autocontenido + PNG)."""
import json, sys, base64, io, subprocess, html
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(sys.argv[1]); MAN=Path(sys.argv[2]); OUTH=Path(sys.argv[3]); OUTP=Path(sys.argv[4])
rows=json.load(open(MAN/'manifest.json')); cov=json.load(open(MAN/'cobertura.json')); org=json.load(open(MAN/'originales.json'))
def thumb(r):
    p=ROOT/r['archivo']
    if not p.exists(): return ''
    if p.suffix in ('.mp4','.mov'):
        t=(r.get('duracion_s') or 2)*0.55
        b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',str(p),'-frames:v','1','-vf','scale=240:-1','-f','image2pipe','-vcodec','mjpeg','-q:v','6','-'],capture_output=True).stdout
    elif p.suffix=='.png':
        im=Image.open(p).convert('RGBA'); bg=Image.new('RGBA',im.size,(40,40,40,255)); bg.alpha_composite(im); im=bg.convert('RGB'); im.thumbnail((240,240)); s=io.BytesIO(); im.save(s,'JPEG',quality=60); b=s.getvalue()
    else:
        b=subprocess.run(['ffmpeg','-v','error','-i',str(p),'-lavfi','showwavespic=s=240x60:colors=#fdaa3e','-f','image2pipe','-vcodec','mjpeg','-'],capture_output=True).stdout
    return 'data:image/jpeg;base64,'+base64.b64encode(b).decode() if b else ''
T={}
for r in rows: T[r['id']]=thumb(r)
by={r['id']:r for r in rows}
def fmt_count():
    c={}
    for r in rows: c.setdefault((r['formato'],r['tipo']),0); c[(r['formato'],r['tipo'])]+=1
    return c
tot=sum(c['segundos_estimados'] for c in cov); cub=sum(min(c['segundos_video_unico'],c['segundos_estimados']) for c in cov)
own=[r for r in rows if not r['carpeta'].startswith('(')]
nv=sum(r['formato']=='video' for r in own); na=sum(r['formato']=='audio' for r in own); nalfa=sum(r['formato'] in ('video_alfa','imagen_alfa') for r in own)
segv=sum(r['duracion_s'] or 0 for r in own if r['formato'].startswith('video')); sega=sum(r['duracion_s'] or 0 for r in own if r['formato']=='audio')
css="""body{background:#050d0a;color:#f3ead8;font-family:'Plus Jakarta Sans',system-ui,sans-serif;margin:0;padding:32px;line-height:1.45}h1,h2,h3{margin:.2em 0}a{color:#fdaa3e}.k{display:inline-block;margin:6px 16px 6px 0;padding:12px 16px;border:1px solid #2a3a33;border-radius:12px}.k b{font-size:28px;color:#fdaa3e;display:block}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid #1d2a25;padding:6px 8px;vertical-align:top;text-align:left}.bar{background:#13201b;height:14px;border-radius:7px;width:220px}.bar i{display:block;height:14px;border-radius:7px;background:#fdaa3e}.g{display:flex;flex-wrap:wrap;gap:10px}.c{width:240px;font-size:12px;color:#c9c2b2}.c img{width:240px;border-radius:6px;display:block}.t{font-size:11px;color:#96a69e}.no{color:#d65640}.si{color:#7fc79a}details{margin:8px 0}summary{cursor:pointer;font-weight:700}"""
h=[f"<!doctype html><html lang='es'><meta charset='utf-8'><title>Cobertura multimedia · El universo de Bob Ross</title><style>{css}</style><body>"]
h.append("<h1>El universo de Bob Ross · Antefuturo perfecto</h1><p>Biblioteca multimedia ampliada el 29 de diciembre de 2026. Guion medido: <code>guion.md</code> (SHA LF 91d12879…). Duraciones por escena estimadas a 2.5 palabras por segundo más 2 s por indicación de montaje; son estimaciones, no la grabación real.</p>")
h.append(f"<div class='k'><b>{len(own)}</b>archivos nuevos en esta biblioteca</div><div class='k'><b>{nv}</b>clips de video ({segv/60:.1f} min)</div><div class='k'><b>{na}</b>audios ({sega/60:.1f} min)</div><div class='k'><b>{nalfa}</b>capas con transparencia</div><div class='k'><b>0 de 15</b>originales pendientes recuperados</div><div class='k'><b>{cub/tot:.0%}</b>de los {tot/60:.0f} min estimados con video asignado (propio, IA o contextual)</div>")
h.append("<h2>Cobertura por escena</h2><table><tr><th>Escena</th><th>Seg. estimados</th><th>Video asignado (seg.)</th><th>Cobertura</th><th>Video</th><th>Imagen</th><th>Audio</th><th>IA</th><th>Contextual/original</th></tr>")
for c in cov:
    p=c['cobertura_video']; h.append(f"<tr><td><a href='#{c['id']}'>{c['id']}</a></td><td>{c['segundos_estimados']}</td><td>{c['segundos_video_unico']:.0f}</td><td><div class='bar'><i style='width:{p*100:.0f}%'></i></div>{p:.0%}</td><td>{c['videos']}</td><td>{c['imagenes']}</td><td>{c['audios']}</td><td>{c['ilustraciones_ia']}</td><td>{c['contextuales']+c['originales_exactos']}</td></tr>")
h.append("</table><p class='t'>Un clip puede servir a más de una escena cuando el guion vuelve a la misma imagen (por ejemplo, «Vuelven las imágenes de la introducción»). La cobertura suma la duración de los clips asignados, con tope en la duración de la escena; no indica que el montaje esté resuelto.</p>")
h.append("<h2>Los 15 originales pendientes</h2><table><tr><th>ID</th><th>Qué pide el guion</th><th>Por qué no se obtuvo</th><th>Rutas nuevas probadas hoy</th><th>Resultado</th><th>Alternativa en esta biblioteca</th></tr>")
for o in org: h.append(f"<tr><td>{o['id']}</td><td>{html.escape(o['necesidad'])}</td><td>{html.escape(o['causa'])}</td><td>{'<br>'.join(html.escape(x) for x in o['rutas_nuevas'])}</td><td class='{'no' if 'NO' in o['resultado'] else ''}'>{html.escape(o['resultado'])}</td><td>{html.escape(o['alternativa'])}</td></tr>")
h.append("</table>")
h.append("<h2>Recursos por escena</h2>")
for c in cov:
    h.append(f"<details id='{c['id']}' {'open' if c['id'] in ('INTRO','B01') else ''}><summary>{c['id']} · {c['segundos_estimados']} s estimados · {len(c['recursos'])} recursos</summary><div class='g'>")
    for rid in c['recursos']:
        r=by[rid]; im=T.get(rid,'')
        pub=r['estado_publicable']; cls='si' if pub.startswith('SÍ') else 'no'
        h.append(f"<div class='c'>{'<img src='+chr(39)+im+chr(39)+'>' if im else ''}<b>{html.escape(rid)}</b><br>{r['formato']} · {html.escape(r['tipo'])} · {r.get('resolucion') or ''} {str(r.get('duracion_s') or '')+' s' if r.get('duracion_s') else ''}<br><span class='t'>«{html.escape(r['frase'][:160])}»</span><br><span class='{cls}'>Publicable: {html.escape(pub)}</span></div>")
    h.append("</div></details>")
h.append("<h2>Fallos y límites</h2><ul><li>Los ZIP Ross_Recreaciones_IA.zip (20.9 MB) y Ross_Multimedia_Final.zip (55.9 MB) superan el límite de 10 MB del conector de Drive: no se reempaquetaron ni se re-verificaron aquí. <code>gen/preparar_en_equipo_de_jc.py</code> crea sus clips de movimiento en tu equipo.</li><li>Desde este entorno solo hay salida a GitHub y PyPI: Wikimedia Commons, Internet Archive, Pexels, Pixabay, NASA, Openverse, PBS y Smithsonian rechazan la conexión (403 del proxy). Las fichas de Commons tampoco se pudieron leer con la herramienta web. No se rodeó el bloqueo con otros servicios.</li><li>Las 13 imágenes de JC para B13 no están en la carpeta de Drive; B13 y B15 dependen de ellas.</li><li>Ningún audio fue escuchado por una persona: se revisaron espectrogramas, sonoridad (LUFS) y picos.</li><li>Las gráficas con cifras de investigación usan resultados sin RESEARCH_APPROVED; no publicarlas antes de esa aprobación.</li><li>Las escenas IA muestran a personas reales (Bob Ross, Nicholas Hankins): no publicables por defecto.</li></ul></body></html>")
OUTH.write_text(''.join(h),encoding='utf-8')
# PNG
sys.path.insert(0,str(Path(__file__).resolve().parent)); from lib import font as _f
F=lambda s,b=True: _f(s,'bold' if b else 'med')
im=Image.new('RGB',(1600,1100),(5,13,10)); d=ImageDraw.Draw(im)
d.text((40,30),'Cobertura de video por escena · El universo de Bob Ross',font=F(40),fill=(243,234,216))
d.text((40,85),f'{len(own)} archivos nuevos · {nv} clips · {na} audios · 0 de 15 originales recuperados · {cub/tot:.0%} de {tot/60:.0f} min estimados',font=F(26,False),fill=(150,166,158))
for k,c in enumerate(cov):
    y=150+k*46; d.text((40,y),c['id'],font=F(24),fill=(243,234,216)); w=c['cobertura_video']
    d.rounded_rectangle([200,y+4,1300,y+32],radius=14,fill=(19,32,27)); d.rounded_rectangle([200,y+4,200+max(28,1100*w),y+32],radius=14,fill=(253,170,62))
    d.text((1320,y),f"{w:.0%} · {c['segundos_video_unico']:.0f}/{c['segundos_estimados']} s",font=F(22,False),fill=(150,166,158))
im.save(OUTP)
print('ok',OUTH.stat().st_size)
