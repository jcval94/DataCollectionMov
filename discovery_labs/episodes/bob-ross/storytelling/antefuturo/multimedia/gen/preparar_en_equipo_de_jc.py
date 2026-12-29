"""Completa en el equipo de JC lo que el conector de Drive no pudo bajar (archivos > 10 MB).

Uso (Python 3.11+, ffmpeg en el PATH, `pip install pillow numpy`):
  python preparar_en_equipo_de_jc.py --recreaciones Ross_Recreaciones_IA.zip [--final Ross_Multimedia_Final.zip] --salida biblioteca_local

1. Comprueba el SHA-256 de cada ZIP contra el registrado en MULTIMEDIA_STATUS.md (PR #133).
2. Descomprime cada ZIP en su propia carpeta, sin tocar el original.
3. Para las 8 recreaciones de paisaje crea un clip de movimiento lento 1920×1080 con el rótulo
   «Recreación con IA · no es la obra original» quemado. Campfire y Morning Walk tienen dos versiones:
   cuadro completo y acercamiento al punto indicado con --foco-campfire / --foco-caminantes (x,y en 0–1,
   revísalos mirando la imagen; los valores por defecto son una suposición, no una medición).
No sube nada a internet, no cambia permisos y no reescala más allá de lo que pide el encuadre: el
manifiesto anota la resolución de origen.
"""
import argparse, hashlib, json, subprocess, zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ESPERADO={'Ross_Recreaciones_IA.zip':'b2d126b22c0de77019d92f3445e1ee02ebefc36a108313236a524449f973a1f1','Ross_Multimedia_Final.zip':'6686a9adb41f58eee085a400851b0285ff62dd5e89e7853582424ce37e9feda8','Ross_Escenas_IA.zip':'658f4fb8c1cb5da4efab0f01ccab5d37e0950e01de06c03055229928a7ea9e58'}
W,H,FPS=1920,1080,30
def sha(p):
    h=hashlib.sha256(); f=open(p,'rb')
    for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def clip(src,dst,dur,z0,z1,c0,c1,label):
    im=Image.open(src).convert('RGB'); sw,sh=im.size
    try: f=ImageFont.truetype(str(Path(__file__).parent/'fuentes'/'PlusJakartaSans-ExtraBold.ttf'),30)
    except OSError: f=ImageFont.load_default(30)
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',str(dst)]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(int(dur*FPS)):
        u=ease(i/(dur*FPS)); z=z0+(z1-z0)*u; cx=(c0[0]+(c1[0]-c0[0])*u)*sw; cy=(c0[1]+(c1[1]-c0[1])*u)*sh
        w=sw/z; h=w*9/16
        if h>sh: h=sh; w=h*16/9
        x=min(max(cx-w/2,0),sw-w); y=min(max(cy-h/2,0),sh-h)
        fr=im.resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h)); d=ImageDraw.Draw(fr)
        d.rounded_rectangle([40,H-90,40+720,H-36],radius=14,fill=(5,13,10)); d.text((60,H-63),label,font=f,fill=(253,170,62),anchor='lm')
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    return dict(archivo=dst.name,origen=src.name,resolucion_fuente=f'{sw}x{sh}',sha256=sha(dst),duracion_s=dur)
def main():
    a=argparse.ArgumentParser(); a.add_argument('--recreaciones'); a.add_argument('--final'); a.add_argument('--salida',required=True)
    a.add_argument('--foco-campfire',default='0.5,0.6'); a.add_argument('--foco-caminantes',default='0.5,0.55'); o=a.parse_args()
    out=Path(o.salida); out.mkdir(parents=True,exist_ok=True); reg=[]
    for z in filter(None,[o.recreaciones,o.final]):
        z=Path(z); s=sha(z); ok=ESPERADO.get(z.name)==s; print(z.name,'SHA-256 coincide' if ok else 'SHA-256 DISTINTO: revisa el archivo antes de seguir'); 
        if not ok: raise SystemExit(1)
        dest=out/z.stem; dest.mkdir(exist_ok=True)
        with zipfile.ZipFile(z) as zz:
            bad=zz.testzip(); assert bad is None, bad
            for n in zz.namelist(): assert not n.startswith('/') and '..' not in Path(n).parts, n
            zz.extractall(dest)
    rec=out/'Ross_Recreaciones_IA'
    if rec.exists():
        L='Recreación con IA · no es la obra original'; mv=out/'clips_recreaciones'; mv.mkdir(exist_ok=True)
        fc=tuple(map(float,o.foco_campfire.split(','))); fw=tuple(map(float,o.foco_caminantes.split(',')))
        for png in sorted(rec.rglob('*_RECREACION_IA.png')):
            n=png.stem
            reg.append(clip(png,mv/f'{n}_movimiento_lento.mp4',8,1.0,1.18,(0.5,0.5),(0.52,0.5),L))
            if n.startswith('Campfire'): reg.append(clip(png,mv/f'{n}_del_fuego_al_arbol.mp4',10,1.0,2.2,(0.5,0.5),fc,L))
            if n.startswith('Morning_Walk'): reg.append(clip(png,mv/f'{n}_acercamiento_caminantes.mp4',10,1.0,2.6,(0.5,0.5),fw,L))
    (out/'clips_locales.json').write_text(json.dumps(reg,ensure_ascii=False,indent=1)); print(len(reg),'clips creados; detalle en clips_locales.json')
if __name__=='__main__': main()
