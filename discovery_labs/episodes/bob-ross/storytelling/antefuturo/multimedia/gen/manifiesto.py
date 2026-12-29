"""Arma manifest.csv/json, cobertura.json y COBERTURA.html a partir de las fichas .json junto a cada archivo."""
import json, csv, hashlib, subprocess, re, sys, base64, io
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from escenas_guion import escenas
from PIL import Image
ROOT=Path(sys.argv[1]); MAN=Path(sys.argv[2]); QA=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
IDS=['INTRO']+['B%02d'%i for i in range(1,19)]+['CREDITOS']
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def probe(p):
    j=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels:format=duration','-of','json',str(p)],capture_output=True,text=True).stdout)
    v=[s for s in j.get('streams',[]) if s['codec_type']=='video']; a=[s for s in j.get('streams',[]) if s['codec_type']=='audio']
    r={'duracion_s':round(float(j.get('format',{}).get('duration',0) or 0),3)}
    if v and p.suffix!='.png':
        n,d=v[0]['r_frame_rate'].split('/'); r.update(resolucion=f"{v[0]['width']}x{v[0]['height']}",fps=round(int(n)/int(d),3),codec=v[0]['codec_name'])
    if p.suffix=='.png': r.update(resolucion='x'.join(map(str,Image.open(p).size)),duracion_s=None)
    r['audio_en_archivo']=bool(a); 
    if a: r.update(muestreo=int(a[0]['sample_rate']),canales=a[0]['channels'])
    return r
def scenes_of(s):
    out=set()
    for tok in re.findall(r'INTRO|CREDITOS|B\d\d(?:[–-]B\d\d)?|Todas|varias',s):
        if '–' in tok or ('-' in tok and tok.count('B')==2):
            a,b=re.split('[–-]',tok); out.update('B%02d'%i for i in range(int(a[1:]),int(b[1:])+1))
        elif tok in ('Todas','varias'): pass
        else: out.add(tok)
    return sorted(out,key=IDS.index)
def publicable(tipo):
    return {'PROPIO_DATOS':'PENDIENTE: cifras de investigación sin RESEARCH_APPROVED','PROPIO_GRAFICA_SIMULADA':'SÍ, propio (rotulado como simulación)','ILUSTRACION_IA_CON_MOVIMIENTO':'NO por defecto: parecido de personas reales y obra derivada sin revisar','ILUSTRACION_IA':'NO por defecto: obra derivada y parecido sin revisar'}.get(tipo,'SÍ, propio (revisión editorial de JC)')
rows=[]
for p in sorted(ROOT.rglob('*')):
    if p.suffix not in ('.mp4','.mov','.wav','.flac','.png') or p.parent.name in ('hojas','qa') or p.parent==ROOT: continue
    mj=p.with_suffix('.json'); m=json.loads(mj.read_text()) if mj.exists() else {}
    r=dict(id=p.stem,archivo=str(p.relative_to(ROOT)),carpeta=p.parent.name,**probe(p))
    r['formato']={'.mp4':'video','.mov':'video_alfa','.wav':'audio','.flac':'audio','.png':'imagen_alfa'}[p.suffix]
    r.update({k:m.get(k,'') for k in ('escena','frase','descripcion','tipo','autor','derechos')})
    r['escenas']=scenes_of(r['escena']) or (IDS if 'Todas' in r['escena'] else [])
    r['fuente']=m.get('fuente_datos') or m.get('origen') or 'Generado por código en esta biblioteca (gen/)'
    r['sha256']=sha(p); r['bytes']=p.stat().st_size
    r['estado_encontrado']='sí'; r['estado_descargado']='sí (archivo en la biblioteca)'; r['estado_listo_editar']='sí'; r['estado_publicable']=publicable(r['tipo'])
    r['limites']=m.get('descripcion','') if 'no ' in m.get('descripcion','') else ''
    if p.suffix in ('.wav','.flac'):
        q=QA.get(p.name,{}); r['verificacion']=f"Espectrograma revisado; {q.get('lufs_integrado')} LUFS, pico {q.get('pico_real_dbtp')} dBTP; no escuchado por una persona"
    else: r['verificacion']='Fotogramas al 20/55/92 % revisados en hoja de contactos'
    for k in ('id_original','resolucion_fuente','estado_ciencia'):
        if k in m: r[k]=m[k]
    rows.append(r)
# existentes (no reempaquetados)
EXT=json.load(open(MAN/'existentes.json'))
for e in EXT:
    rows.append(dict(id=e['id']+'·'+Path(e['archivo']).stem[:40],archivo=e['archivo'],carpeta='(entrega anterior en Drive: '+e['zip']+')',formato=e['formato'],resolucion=e.get('resolucion',''),duracion_s=e.get('duracion_s'),escena=e['escena'],frase=e['frase'],tipo=e['tipo'],escenas=scenes_of(e['escena']),fuente='Entrega del 28 dic (Jake), ver MULTIMEDIA_STATUS.md',autor='',derechos='ver ficha de la entrega anterior',sha256=e.get('sha256',''),estado_encontrado='sí',estado_descargado='en Drive (no reempaquetado aquí)' if 'Drive' in e['zip'] or e['zip'].endswith('.zip') else 'no',estado_listo_editar='sí' if e['tipo']!='ORIGINAL_EXACTO' else 'condicionado',estado_publicable=publicable(e['tipo']) if e['tipo']!='CONTEXTUAL' else 'SÍ con atribución de licencia',limites=e.get('rotulo',''),verificacion='Verificado por la entrega anterior; no re-verificado aquí (ZIP > 10 MB para el conector)'))
json.dump(rows,open(MAN/'manifest.json','w'),ensure_ascii=False,indent=1)
cols=['id','archivo','carpeta','formato','tipo','escena','frase','resolucion','duracion_s','fps','audio_en_archivo','fuente','autor','derechos','sha256','bytes','estado_encontrado','estado_descargado','estado_listo_editar','estado_publicable','verificacion','limites']
with open(MAN/'manifest.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader(); [w.writerow({**r,'escena':r['escena']}) for r in rows]
# cobertura
E={e['id']:e for e in escenas()}; cov=[]
for sid in IDS:
    rs=[r for r in rows if sid in r['escenas']]
    vid=[r for r in rs if r['formato'] in ('video','video_alfa')]; img=[r for r in rs if r['formato'].startswith('imagen')]; aud=[r for r in rs if r['formato']=='audio']
    own_v=[r for r in vid if r['tipo'].startswith('PROPIO') or r['tipo']=='ILUSTRACION_IA_CON_MOVIMIENTO']
    secs=sum(min(r['duracion_s'] or 0,E[sid]['segundos_estimados']) for r in vid if r['formato']=='video')
    need=E[sid]['segundos_estimados']; c=min(secs/need,1) if need else 1
    cov.append(dict(id=sid,segundos_estimados=need,segundos_video_unico=round(secs,1),cobertura_video=round(c,3),videos=len(vid),imagenes=len(img),audios=len(aud),originales_exactos=sum(r['tipo']=='ORIGINAL_EXACTO' for r in rs),contextuales=sum(r['tipo']=='CONTEXTUAL' for r in rs),ilustraciones_ia=sum(r['tipo'].startswith('ILUSTRACION_IA') for r in rs),propios=sum(r['tipo'].startswith('PROPIO') for r in rs),recursos=[r['id'] for r in rs]))
json.dump(cov,open(MAN/'cobertura.json','w'),ensure_ascii=False,indent=1)
tot=sum(c['segundos_estimados'] for c in cov); cub=sum(min(c['segundos_video_unico'],c['segundos_estimados']) for c in cov)
print('filas',len(rows),'propios',sum(1 for r in rows if 'PROPIO' in r['tipo'] or r['tipo']=='ILUSTRACION_IA_CON_MOVIMIENTO'),'cobertura s',round(cub),'/',tot)
for c in cov: print(c['id'],c['segundos_estimados'],c['segundos_video_unico'],c['videos'],c['imagenes'],c['audios'])
