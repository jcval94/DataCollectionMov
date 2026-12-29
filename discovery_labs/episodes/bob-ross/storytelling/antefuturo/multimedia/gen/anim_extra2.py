import sys, math, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lib import *
from anim_escenas import meta, ILU, scan, kinetic
import anim_datos as AD
rng=np.random.default_rng(11)
def grandes_ligas():
    racks=[(160+k*200,300) for k in range(9)]
    def draw(t,i):
        im=canvas((2,6,5)); d=ImageDraw.Draw(im)
        for k,(x,y) in enumerate(racks):
            a=seg(t,0.2+k*0.25,0.6+k*0.25); d.rectangle([x,y,x+150,y+520],outline=mix(BG,DIM,a),width=3)
            for j in range(26):
                on=(math.sin(t*9+j*1.7+k*3)>0.2) and a>0.9
                d.rectangle([x+14,y+14+j*19,x+30,y+24+j*19],fill=AMBER if on else (20,30,26)); d.rectangle([x+40,y+16+j*19,x+136,y+22+j*19],fill=(14,22,19))
        p=eout(seg(t,3,9)); d.rectangle([160,900,1760,940],outline=GREY,width=2); d.rectangle([162,902,162+1596*p,938],fill=AMBER)
        d.text((160,880),f'Entrenando · época {int(120*p)} de 120',font=font(30,'mono'),fill=CREAM,anchor='ls')
        d.text((1760,880),f'GPU {min(99,int(40+60*p))} %',font=font(30,'mono'),fill=RED if p>0.6 else CREAM,anchor='rs')
        if t<3: text(d,(W/2,140),'Vamos a las grandes ligas',font(64),fill=mix(BG,CREAM,seg(t,0,0.8)))
        return scan(im,0.08)
    render('B02_vamos_a_las_grandes_ligas_despliegue',draw,10,meta=meta('B02','Así que dije, ¿saben qué? Vamos a las grandes ligas. Un despliegue absolutamente desproporcionado para la tarea…','Nueve bastidores de servidores que se encienden, barra de entrenamiento hasta 120 épocas y «GPU 99 %». Exageración humorística: el ensayo real corrió en CPU (deep_order/BITACORA.md).'))
def pasado_futuro():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); u=ease(seg(t,0.5,3))
        d.line([(300,H/2),(W-300,H/2)],fill=DIM,width=4)
        for s,(x,lab) in enumerate([(300,'PASADO'),(W-300,'FUTURO')]):
            text(d,(x,H/2+70),lab,font(48),fill=mix(BG,CREAM,u))
        cx=W/2+math.sin(t*2.2)*500*u; d.rectangle([cx-80,H/2-160,cx+80,H/2-40],fill=(236,232,220)); text(d,(cx,H/2-200),'?',font(60),fill=AMBER)
        return im
    render('B02_pasado_o_futuro',draw,6,meta=meta('B02','ahora nos preguntábamos si el cuadro estaba en el pasado o en el futuro...','Un lienzo que oscila entre «PASADO» y «FUTURO» sin decidirse.'))
def mapa_centro_borde():
    P=AD.P; S=AD.SC; HI=AD.HI
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); x=W/2+P[:,0]*S; y=H/2+30-P[:,1]*S
        AD.draw_pts(d,x,y,np.zeros(len(x)),alpha=1)
        for k,(e,lab,t0,ox,oy) in enumerate([('S02E01','Meadow Lake',1,40,20),('S04E02','Tranquil Valley',2,40,-60),('S03E08','Night Light',4,30,-40),('S03E10','Campfire',6,-250,-70)]):
            j=HI.get(e)
            if j is None or t<t0: continue
            a=seg(t,t0,t0+0.6); r=18+6*math.sin(t*4)
            d.ellipse([x[j]-r,y[j]-r,x[j]+r,y[j]+r],outline=mix(BG,AMBER,a),width=4)
            d.line([(x[j],y[j]),(x[j]+ox+(0 if ox>0 else 200),y[j]+oy+20)],fill=mix(BG,AMBER,a),width=2); d.text((x[j]+ox,y[j]+oy),lab,font=font(34,'bold'),fill=mix(BG,AMBER,a))
        tag(d,AD.FUENTE+' · PCA estandarizado (ejes 1 y 2)')
        return im
    render('B08_B11_mapa_centro_borde_y_faro',draw,9,meta=meta('B08 / B09 / B11','Tenemos un mapa de este universo, donde conocemos el centro y el borde… y hasta encontramos un faro.','Mapa real de 381 cuadros con Meadow Lake y Tranquil Valley, luego Night Light y Campfire marcados en su posición.','PROPIO_DATOS',{'fuente_datos':'discovery_labs/episodes/bob-ross/data/elements-by-episode.csv (FiveThirtyEight, CC BY 4.0)'}))
def reportaje():
    def draw(t,i):
        im=canvas((30,28,24)); d=ImageDraw.Draw(im); z=1+0.25*ease(seg(t,2,8))
        pg=Image.new('RGB',(1100,1400),(236,230,214)); pd=ImageDraw.Draw(pg)
        pd.text((60,60),'DIARIO DE EJEMPLO',font=font(64,'serifb'),fill=(30,30,30)); pd.line([(60,150),(1040,150)],fill=(30,30,30),width=4)
        for k in range(30):
            y=200+k*38; w=900 if k%7 else 600
            pd.rectangle([60,y,60+w,y+14],fill=(150,145,135))
        hl=seg(t,4,5); pd.rectangle([60,200+12*38-6,60+760,200+12*38+24],fill=(253,170,62) if hl>0 else (150,145,135))
        pd.text((70,200+12*38+9),'«Temporada diecisiete. Episodio once.»' if hl>0 else '',font=font(28,'serif'),fill=(20,20,20),anchor='lm')
        pg=pg.resize((int(1100*z*0.8),int(1400*z*0.8))); im.paste(pg,(int(W/2-pg.width/2),int(H/2-pg.height*0.42)))
        d=ImageDraw.Draw(im); tag(d,'Ilustración propia · periódico genérico, no reproduce el reportaje real (WRAL 2019)')
        return im
    render('B17_viejo_reportaje_recorte',draw,8,meta=meta('B17','Y en un viejo reportaje encontré una referencia a otro cuadro. Temporada diecisiete. Episodio once.','Página de periódico genérica que se acerca y resalta la línea «Temporada diecisiete. Episodio once.». No reproduce el reportaje real.'))
def sendero():
    trees=[(rng.uniform(0,W),rng.uniform(500,1000),rng.uniform(250,600)) for _ in range(60)]; trees.sort(key=lambda z:z[1])
    def draw(t,i):
        im=canvas((170,190,205)); d=ImageDraw.Draw(im)
        for y in range(0,H,8): d.rectangle([0,y,W,y+8],fill=mix((150,175,200),(215,222,226),y/H))
        d.polygon([(W/2-30,560),(W/2+30,560),(W/2+420,H),(W/2-420,H)],fill=(190,170,140))
        for x,by,h in trees:
            if abs(x-W/2)<(by-560)*0.5+60: continue
            c=mix((120,140,150),(30,50,40),(by-500)/500); w=h*0.27; d.polygon([(x,by-h),(x-w,by),(x+w,by)],fill=c)
        u=seg(t,0,14)
        for k,dx in enumerate((-22,22)):
            s=lerp(1.0,0.55,u); y=lerp(930,720,u); x=W/2+dx*s*1.5+4*math.sin(t*4+k)
            c=[(150,40,40),(60,80,150)][k]
            d.ellipse([x-12*s,y-110*s,x+12*s,y-86*s],fill=(60,45,40)); d.rectangle([x-14*s,y-86*s,x+14*s,y-30*s],fill=c); d.rectangle([x-11*s,y-30*s,x+11*s,y],fill=(40,40,50))
        fog=Image.new('RGB',(W,H),(225,230,235)); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rectangle([0,450,W,760],fill=70); m=m.filter(ImageFilter.GaussianBlur(60)); im=Image.composite(fog,im,m)
        d=ImageDraw.Draw(im); tag(d,ILU)
        return im
    render('B18_sendero_dos_caminantes_ilustracion',draw,14,meta=meta('B17 / B18','Ve a tu ritmo, disfruta el camino… Dejar a los dos caminantes en pantalla.','Sendero en un bosque con niebla y dos figuras pequeñas que caminan alejándose. Generado por código; no reproduce Morning Walk ni prueba nada sobre el cuadro.','PROPIO_ILUSTRACION_CODIGO'))
if __name__=='__main__':
    kinetic('B02_texto_bob_ross_es_atemporal','B02','Bob Roos es atemporal',['Bob Ross','es atemporal'],5,'titulo')
    kinetic('B05_texto_pero_no_esta_vez','B05','Pero no esta vez.',['Pero no esta vez.'],3.5,'titulo')
    kinetic('B11_texto_y_si_ese_era_el_problema','B11','¿Y si ese era el problema?',['¿Y si ese era','el problema?'],4.5,'titulo')
    kinetic('B14_texto_porque_bob_ya_los_habia_pintado','B14','¿Y él cómo sabía qué iba a pintar Bob? Porque Bob ya los había pintado.',['Porque Bob','ya los había pintado.'],5,'calido')
    for f in (grandes_ligas,pasado_futuro,mapa_centro_borde,reportaje,sendero): print(f.__name__,flush=True); f()
