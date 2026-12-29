"""Utilidades de render para recursos propios (PIL + numpy -> ffmpeg). Marca A · Sobria."""
import subprocess, math, json, hashlib, os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1920,1080,30
BG=(5,13,10); AMBER=(253,170,62); CREAM=(243,234,216); GREY=(150,166,158); DIM=(60,74,68); RED=(214,86,64); BLUE=(120,170,220)
FD=Path(os.environ.get('ROSS_FUENTES',Path(__file__).resolve().parent/'fuentes'))
def font(size,w='bold'):
    f={'bold':'PlusJakartaSans-ExtraBold.ttf','med':'PlusJakartaSans-Medium.ttf','mono':'JetBrainsMono-Medium.ttf','monob':'JetBrainsMono-Bold.ttf','serif':'Fraunces-SemiBold.ttf','serifb':'Fraunces-Black.ttf'}[w]
    try: return ImageFont.truetype(str(FD/f),size)
    except OSError: return ImageFont.load_default(size)  # sin las fuentes de marca: tipografía por defecto
OUT=Path(os.environ.get('ROSS_SALIDA','salida_biblioteca'))
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def eout(t): t=min(max(t,0),1); return 1-(1-t)**3
def ein(t): t=min(max(t,0),1); return t**3
def lerp(a,b,t): return a+(b-a)*t
def mix(c1,c2,t): return tuple(int(lerp(a,b,t)) for a,b in zip(c1,c2))
def seg(t,a,b): return min(max((t-a)/(b-a),0),1) if b>a else float(t>=a)
def text(d,xy,s,f,fill=CREAM,anchor='mm',**k): d.text(xy,s,font=f,fill=fill,anchor=anchor,**k)
def tag(d,s,pos='br'):
    """Rótulo de procedencia pequeño y legible."""
    f=font(22,'med'); x,y=(W-40,H-34) if pos=='br' else (40,H-34)
    d.text((x,y),s,font=f,fill=GREY,anchor='rs' if pos=='br' else 'ls')
def render(name,draw,dur,folder='04_propios_animaciones',fps=FPS,size=(W,H),audio=None,meta=None,alpha=False):
    out=OUT/folder; out.mkdir(parents=True,exist_ok=True); path=out/(name+('.mov' if alpha else '.mp4'))
    n=int(round(dur*fps))
    if alpha:
        cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{size[0]}x{size[1]}','-r',str(fps),'-i','-','-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le',str(path)]
    else:
        cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r',str(fps),'-i','-']
        if audio: cmd+=['-i',str(audio),'-c:a','aac','-b:a','192k','-shortest']
        cmd+=['-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(path)]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(n):
        im=draw(i/fps,i)
        if isinstance(im,np.ndarray): im=Image.fromarray(im)
        im=im.convert('RGBA' if alpha else 'RGB')
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); assert p.returncode==0,name
    if meta is not None:
        (out/(name+'.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=1))
    return path
def canvas(c=BG): return Image.new('RGB',(W,H),c)
def vignette(im,strength=0.35):
    a=np.asarray(im).astype(np.float32); y,x=np.ogrid[:a.shape[0],:a.shape[1]]
    r=np.sqrt(((x-a.shape[1]/2)/(a.shape[1]/2))**2+((y-a.shape[0]/2)/(a.shape[0]/2))**2)
    m=1-strength*np.clip(r-0.4,0,1); return Image.fromarray((a*m[...,None]).clip(0,255).astype(np.uint8))
