import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent))
from lib import *
from anim_escenas import meta, ILU, scan
rng=np.random.default_rng(5)
def plaza():
    crowd=[(rng.uniform(0,W),rng.uniform(820,1060),rng.uniform(10,22),rng.uniform(0,6.28)) for _ in range(900)]; crowd.sort(key=lambda c:c[1])
    def draw(t,i):
        im=canvas((10,14,16)); d=ImageDraw.Draw(im)
        for y in range(0,800,6): d.rectangle([0,y,W,y+6],fill=mix((18,24,28),(40,46,52),y/800))
        d.rectangle([380,90,1540,820],fill=(28,32,36))
        for k in range(14):
            for j in range(6):
                if (k+j)%3: d.rectangle([400+k*82,600+j*30,430+k*82,615+j*30],fill=(50,56,60))
        d.rectangle([500,130,1420,580],fill=(0,255,0))
        d.polygon([(0,820),(W,820),(W,H),(0,H)],fill=(22,26,28))
        for x,y,s,ph in crowd:
            yy=y+2*math.sin(t*1.5+ph); c=mix((12,14,15),(40,44,46),(y-820)/240)
            d.ellipse([x-s*0.5,yy-s*2.2,x+s*0.5,yy-s*1.2],fill=c); d.rectangle([x-s*0.6,yy-s*1.2,x+s*0.6,yy+s],fill=c)
        return im
    render('INTRO_plaza_inmensa_pantalla_gigante_PLACA_VERDE',draw,12,meta=meta('INTRO','Un montaje terriblemente serio, como si fuera un discurso de Gran Hermano. La voz resuena en una plaza inmensa.','Placa de plaza nocturna con multitud en silueta y una pantalla gigante en verde puro (#00FF00, 920×450 px en x 500–1420, y 130–580) para incrustar a JC o la tipografía del discurso con clave de color.','PROPIO_ILUSTRACION_CODIGO'))
def mar():
    def draw(t,i):
        im=canvas((120,150,175)); d=ImageDraw.Draw(im)
        for y in range(0,520,6): d.rectangle([0,y,W,y+6],fill=mix((70,100,140),(200,210,220),y/520))
        for k in range(14):
            y=520+k*40; amp=6+k*3; c=mix((60,95,125),(30,60,80),k/14)
            pts=[(x,y+amp*math.sin(x*0.006*(1+k*0.1)+t*(0.8+k*0.12)+k)) for x in range(0,W+40,40)]
            d.polygon(pts+[(W,H),(0,H)],fill=c)
            for x in range(0,W,160):
                fx=x+80*math.sin(t*0.7+k)
                if (k+int(t*0.7*3+x/160))%5==0: d.line([(fx,y-4),(fx+70,y-4)],fill=(220,230,235),width=3)
        d.polygon([(0,H),(0,760),(220,690),(380,740),(560,860),(700,H)],fill=(40,36,34)); d.polygon([(1500,H),(1660,830),(1820,780),(W,800),(W,H)],fill=(34,30,30))
        tag(d,ILU)
        return im
    render('B07_rocas_mar_abierto_olas',draw,12,meta=meta('B07','Y al oeste, terminamos aquí. Rocas. Mar abierto. Olas.','Marina con rocas en primer plano y 14 capas de olas en movimiento. Generado por código.','PROPIO_ILUSTRACION_CODIGO'))
def bosque_a_mar():
    trees=[(rng.uniform(-200,W+200),rng.uniform(700,1000),rng.uniform(300,700)) for _ in range(70)]; trees.sort(key=lambda z:z[1])
    def draw(t,i):
        im=canvas((140,175,200)); d=ImageDraw.Draw(im)
        u=ease(seg(t,1.5,6.5))
        d.rectangle([0,560,W,H],fill=(50,90,120))
        for k in range(8):
            y=600+k*55; d.line([(x,y+5*math.sin(x*0.01+t*1.5+k)) for x in range(0,W+30,30)],fill=(90,130,160),width=3)
        for x,by,h in trees:
            side=-1 if x<W/2 else 1; dx=side*u*(W*0.8)
            c=mix((30,60,40),(15,30,22),(by-700)/300); w=h*0.25
            d.polygon([(x+dx,by-h),(x+dx-w,by),(x+dx+w,by)],fill=c)
        tag(d,ILU)
        return im
    render('B13_se_acaba_el_bosque_y_aparece_el_mar',draw,8,meta=meta('B13','Después de seis cuadros rodeado de árboles, por fin se acaba el bosque. Y aparece el mar.','Los árboles se abren hacia los lados y descubren el mar. Transición generada por código (sirve entre el cuadro 6 y el 7 de la galería).','PROPIO_ILUSTRACION_CODIGO'))
def sol_luna():
    def draw(t,i):
        u=ease(seg(t,1,6)); sky=mix((230,150,90),(10,16,40),u)
        im=canvas(sky); d=ImageDraw.Draw(im)
        sy=lerp(420,900,u); d.ellipse([W*0.3-90,sy-90,W*0.3+90,sy+90],fill=(255,200,110))
        my=lerp(900,330,u); d.ellipse([W*0.7-70,my-70,W*0.7+70,my+70],fill=(235,238,245)); d.ellipse([W*0.7-40,my-80,W*0.7+90,my+50],fill=sky)
        d.rectangle([0,760,W,H],fill=mix((60,70,90),(8,12,25),u))
        for k in range(10):
            y=780+k*30; d.line([(x,y+6*math.sin(x*0.01+t*2+k)) for x in range(0,W+40,40)],fill=mix((200,150,110),(80,100,140),u),width=3)
        a=seg(t,6.5,7.3)
        if a>0: text(d,(W/2,120),'Bob lo hizo a la luz de la luna',font(52),fill=mix(sky,CREAM,a))
        tag(d,ILU)
        return im
    render('B15_yo_pinte_el_sol_bob_la_luna',draw,9,meta=meta('B15','Nada más que yo pinté el sol y Bob lo hizo a la luz de la luna.','Atardecer sobre el mar: el sol baja y sale una luna creciente. Generado por código.','PROPIO_ILUSTRACION_CODIGO'))
if __name__=='__main__':
    for f in (plaza,mar,bosque_a_mar,sol_luna): print(f.__name__,flush=True); f()
