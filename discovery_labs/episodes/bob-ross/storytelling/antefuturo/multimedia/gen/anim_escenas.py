"""Escenas propias: tipografía cinética, ilustraciones generadas por código, gráficas simuladas, movimiento sobre escenas IA y rótulos."""
import sys, math, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent))
from lib import *
rng=np.random.default_rng(29)
ILU='Ilustración generada por código · AI Discovery Labs · no es una obra de Bob Ross'
SIM='Datos simulados · ilustrativo · gráfica propia AI Discovery Labs'
def meta(esc,frase,desc,tipo='PROPIO_ANIMACION',extra=None):
    m={'escena':esc,'frase':frase,'descripcion':desc,'tipo':tipo,'autor':'AI Discovery Labs (generado con código, Claude)','derechos':'Propio; uso libre en el canal'}
    if extra: m.update(extra)
    return m
def scan(im,amt=0.10):
    a=np.asarray(im).astype(np.float32); a[::3]*=1-amt; return Image.fromarray(a.clip(0,255).astype(np.uint8))
# ---------------- tipografía cinética ----------------
def kinetic(name,esc,frase,lines,dur,style='solemne',sub=None):
    fs={'solemne':font(108),'titulo':font(120),'calido':font(86)}[style]
    def draw(t,i):
        im=canvas((3,8,6) if style=='solemne' else BG); d=ImageDraw.Draw(im)
        n=len(lines); slot=(dur-0.6)/n
        for k,s in enumerate(lines):
            a=seg(t,0.3+k*slot,0.3+k*slot+0.7)
            if a<=0: continue
            if style=='solemne' and k<n-1: a*= 1-0.7*seg(t,0.3+(k+1)*slot,0.3+(k+1)*slot+0.5)
            y=H/2+(k-(n-1)/2)*150
            z=1+0.04*seg(t,0,dur)
            col=AMBER if (style!='solemne' and k==n-1) else CREAM
            f=font(int(fs.size*z),'bold')
            text(d,(W/2,y),s,f,fill=mix(BG,col,a))
        if sub: text(d,(W/2,H-150),sub,font(36,'med'),fill=mix(BG,GREY,seg(t,dur*0.5,dur*0.5+1)))
        if style=='solemne': im=scan(vignette(im,0.5))
        return im
    render(name,draw,dur,meta=meta(esc,frase,'Tipografía cinética de marca (Plus Jakarta Sans, negro/crema/ámbar) para sincronizar con la locución: '+' / '.join(lines),'PROPIO_TIPOGRAFIA'))
def stamp(name,esc,frase,words,dur):
    def draw(t,i):
        im=canvas((3,8,6)); d=ImageDraw.Draw(im)
        for k,s in enumerate(words):
            t0=0.4+k*0.9; a=seg(t,t0,t0+0.12)
            if a<=0: continue
            sc=lerp(1.6,1.0,eout(seg(t,t0,t0+0.25)))
            text(d,(W/2,310+k*230),s,font(int(130*sc)),fill=mix(BG,CREAM if k<len(words)-1 else AMBER,a))
        return scan(vignette(im,0.5))
    render(name,draw,dur,meta=meta(esc,frase,'Palabras que golpean una tras otra: '+' / '.join(words),'PROPIO_TIPOGRAFIA'))
# ---------------- intro: conceptos ----------------
def yo5():
    f=font(40,'med'); fb=font(56)
    def person(d,x,y,s,c,w=6):
        d.ellipse([x-38*s,y-230*s,x+38*s,y-154*s],outline=c,width=w); d.rounded_rectangle([x-62*s,y-140*s,x+62*s,y+40*s],radius=40*s,outline=c,width=w)
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        xs=[W*0.2,W*0.5,W*0.8]; labs=['hace 5 años','hoy','dentro de 5 años']; bars=[0.35,0.6,0.9]
        for k in range(3):
            a=seg(t,0.4+k*1.3,1.2+k*1.3); c=mix(BG,AMBER if k==2 else CREAM,a)
            person(d,xs[k],620,1.0,c); text(d,(xs[k],760),labs[k],f,fill=c)
            b=eout(seg(t,4.6+k*0.4,6+k*0.4)); d.rectangle([xs[k]-140,840,xs[k]+140,868],outline=mix(BG,DIM,a),width=2); d.rectangle([xs[k]-138,842,xs[k]-138+276*bars[k]*b,866],fill=c)
        if t>7: text(d,(W/2,140),'«seguramente esperarías encontrar a alguien mejor»',fb,fill=mix(BG,CREAM,seg(t,7,8)))
        return im
    render('INTRO_tu_hace_5_anios_y_dentro_de_5',draw,10,meta=meta('INTRO','Si vieras a tu yo de hace cinco años, verías a alguien más imperfecto. Y si pudieras ver a tu yo de dentro de cinco años, seguramente esperarías encontrar a alguien mejor.','Tres siluetas (hace 5 años, hoy, dentro de 5) con una barra de «perfección» que sube.'))
def meta_carrera():
    f=font(44); fm=font(30,'mono')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        lap=t/2.4; k=int(lap); u=lap-k
        off=-ease(min(max((u-0.75)/0.25,0),1))*W*0.6
        for j in range(-1,3):
            x0=W*0.8+(j)*W*0.6+off
            d.line([(x0,300),(x0,820)],fill=AMBER,width=8); d.text((x0,280),f'META {k+j+1}',font=fm,fill=AMBER,anchor='mb')
        for ln in range(4): d.line([(0,360+ln*140),(W,360+ln*140)],fill=DIM,width=2)
        rx=lerp(W*0.15,W*0.8,ease(min(u/0.75,1)))+(off if u>0.75 else 0)
        d.ellipse([rx-26,560-26,rx+26,560+26],fill=CREAM)
        text(d,(W/2,120),'En cuanto la cruzamos, ya estamos corriendo otra carrera',f,fill=CREAM)
        return im
    render('INTRO_meta_que_se_vuelve_otra_carrera',draw,9.6,meta=meta('INTRO','O bueno, sí hay una meta. El problema es que, en cuanto la cruzamos, ya estamos corriendo otra carrera.','Un corredor cruza la meta y aparece la siguiente (META 1, 2, 3, 4) en bucle de 2.4 s por vuelta.'))
def escalera():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); sh=(t*180)%120
        for k in range(-2,14):
            x=200+k*130; y=H-120-k*120+sh+ (t*180//120)*0
            d.rectangle([x,y,x+130,y+16],fill=mix(BG,CREAM,0.85)); d.rectangle([x+124,y-120,x+130,y+16],fill=mix(BG,CREAM,0.85))
        cx=200+5*130+60; cy=H-120-5*120+sh-40
        d.ellipse([cx-20,cy-20,cx+20,cy+20],fill=AMBER)
        text(d,(W/2,110),'…y una vez que lleguemos ahí, a seguir escalando',font(48),fill=CREAM)
        return im
    render('INTRO_escalera_sin_fin_loop',draw,8,meta=meta('INTRO','Nos han enseñado a no detenernos hasta llegar a nuestro máximo potencial. Y una vez que lleguemos ahí… a seguir escalando.','Escalera infinita que sube en bucle con un punto ámbar que nunca llega.'))
def reloj():
    def draw(t,i):
        im=canvas((3,8,6)); d=ImageDraw.Draw(im); cx,cy,R=W/2,H/2+20,360*(1+0.05*t/20)
        d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=CREAM,width=6)
        for k in range(60):
            a=k/60*2*math.pi; r1=R*(0.9 if k%5==0 else 0.95)
            d.line([(cx+r1*math.sin(a),cy-r1*math.cos(a)),(cx+R*0.98*math.sin(a),cy-R*0.98*math.cos(a))],fill=CREAM,width=6 if k%5==0 else 2)
        s=math.floor(t+0.05); a=s/60*2*math.pi
        d.line([(cx,cy),(cx+R*0.85*math.sin(a),cy-R*0.85*math.cos(a))],fill=AMBER,width=5)
        d.line([(cx,cy),(cx+R*0.5*math.sin(1.9),cy-R*0.5*math.cos(1.9))],fill=CREAM,width=12)
        d.line([(cx,cy),(cx+R*0.75*math.sin(0.4+t/600),cy-R*0.75*math.cos(0.4+t/600))],fill=CREAM,width=8)
        d.ellipse([cx-14,cy-14,cx+14,cy+14],fill=AMBER)
        return scan(vignette(im,0.6))
    render('INTRO_reloj_memento_mori_20s',draw,20,meta=meta('INTRO','El insoslayable paso del tiempo… El ineludible memento mori…','Reloj de pared minimalista con segundero que salta cada segundo (sincroniza con INTRO_reloj_tic_tac_20s.wav).'))
# ---------------- paisaje procedural ----------------
def ridge(x,base,amp,seed,oct=5):
    r=np.random.default_rng(seed); y=np.zeros_like(x,dtype=float)
    for o in range(oct):
        f=2**o; ph=r.uniform(0,2*np.pi); y+=np.abs(np.sin(x*f*0.004+ph))*amp/(f**0.9)
    return base-y
def landscape_layers(seed=3,night=False):
    yy,xx=np.mgrid[0:H,0:W]; L=[]
    top=np.array([40,70,120]) if not night else np.array([5,10,30]); bot=np.array([230,180,150]) if not night else np.array([20,30,60])
    sky=(top[None,None,:]*(1-yy[...,None]/H*1.4).clip(0,1)+bot[None,None,:]*(yy[...,None]/H*1.4).clip(0,1)).astype(np.float32)
    L.append(('cielo',sky,np.ones((H,W),bool)))
    x=np.arange(W)
    for k,(base,amp,col) in enumerate([(560,260,(90,90,140)),(640,200,(55,60,95))]):
        r=ridge(x,base,amp,seed+k); m=yy>r[None,:]
        c=np.zeros((H,W,3),np.float32)+np.array(col,np.float32)
        snow=(yy<r[None,:]+40+20*np.sin(xx*0.05))&m&(k==0)
        c[snow]=[235,235,245]
        L.append(('montañas' if k==0 else 'montañas cercanas',c,m))
    lake=yy>760; c=np.zeros((H,W,3),np.float32)+np.array([40,70,110],np.float32)
    c+= (np.sin(yy*0.9)*6)[...,None]
    L.append(('lago',c,lake))
    # trees
    tm=np.zeros((H,W),bool); r=np.random.default_rng(seed+9)
    for k in range(38):
        cx=r.uniform(0,W*0.38) if k<26 else r.uniform(W*0.75,W); h=r.uniform(160,420); by=r.uniform(760,880); w=h*0.28
        tri=(yy<by)&(yy>by-h)&(np.abs(xx-cx)<(yy-(by-h))/h*w)
        tm|=tri
    c=np.zeros((H,W,3),np.float32)+np.array([20,45,30],np.float32)
    L.append(('árboles',c,tm))
    bush=(yy>820)&(yy<900)&(np.sin(xx*0.02)*30+860<yy)&(xx<W*0.5)
    L.append(('arbustos',np.zeros((H,W,3),np.float32)+np.array([35,70,40],np.float32),bush))
    return L
def composite(L,reveal,brush):
    img=np.zeros((H,W,3),np.float32)+np.array([238,234,224],np.float32)
    for k,(nm,c,m) in enumerate(L):
        rv=reveal[k]
        if rv<=0: continue
        mm=m&(brush<rv*1.02)
        img[mm]=c[mm]
    return img
def lienzo_a_paisaje():
    L=landscape_layers(); yy,xx=np.mgrid[0:H,0:W]
    brush=(xx/W*0.7+np.random.default_rng(1).random((H,W))*0.3)
    brush=np.asarray(Image.fromarray((brush*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32)/255
    n=len(L)
    def draw(t,i):
        rev=[eout(seg(t,0.8+k*2.4,2.6+k*2.4)) for k in range(n)]
        img=composite(L,rev,brush); im=Image.fromarray(img.clip(0,255).astype(np.uint8))
        d=ImageDraw.Draw(im); tag(d,ILU)
        return im
    render('B01_lienzo_en_blanco_a_paisaje',draw,16,meta=meta('B01','Bob nos hacía compañía mientras pasaba de un lienzo en blanco a un hermoso paisaje.','Lienzo crema que se va pintando capa por capa (cielo, montañas nevadas, montañas cercanas, lago, árboles, arbustos) con máscara de pincelada. Generado por código; no reproduce ningún cuadro de Ross.','PROPIO_ILUSTRACION_CODIGO'))
    return L,brush
def un_arbol_mas(L,brush):
    base=composite(L,[1]*len(L),brush); yy,xx=np.mgrid[0:H,0:W]
    cx,by,h=W*0.62,880,380; tri=(yy<by)&(yy>by-h)&(np.abs(xx-cx)<(yy-(by-h))/h*h*0.28)
    def draw(t,i):
        img=base.copy(); g=eout(seg(t,3,7)); m=tri&(yy>by-h*g)
        img[m]=[25,55,35]; im=Image.fromarray(img.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
        sec=26*60+40+t*3.2; mm,ss=divmod(int(sec),60); over=sec>27*60
        d.rounded_rectangle([W-380,40,W-40,140],radius=20,fill=(0,0,0))
        d.text((W-210,90),f'{mm}:{ss:02d}',font=font(64,'monob'),fill=RED if over else CREAM,anchor='mm')
        if over: d.text((W-210,170),'tiempo extra',font=font(30,'med'),fill=RED,anchor='mm')
        tag(d,ILU+' · reloj ilustrativo')
        return im
    render('B01_un_arbol_mas_tiempo_extra',draw,10,meta=meta('B01','Desafiaba a sus productores extendiendo el tiempo del programa al dibujar un árbol más.','Paisaje terminado; aparece un árbol más mientras un reloj pasa de 26:40 a 27:12 y se pone rojo. Reloj ilustrativo, no cronometraje real de un episodio.','PROPIO_ILUSTRACION_CODIGO'))
def lienzo_dimensiones(L,brush):
    names=['cielo','montañas','montañas cercanas','lago','árboles','arbustos']
    def draw(t,i):
        n=len(L); rev=[eout(seg(t,0.5+k*1.4,1.6+k*1.4)) for k in range(n)]
        img=composite(L,rev,brush); im=Image.fromarray(img.clip(0,255).astype(np.uint8)).resize((1100,619))
        c=canvas(); c.paste(im,(60,230)); d=ImageDraw.Draw(c)
        ox,oy=1490,640
        dims=[('montañas',(0,-1)),('árboles',(1,0)),('lagos',(-0.7,0.7)),('nubes',(0.7,0.7)),('nieve',(-1,0)),('rocas',(-0.7,-0.7))]
        for k,(nm,(dx,dy)) in enumerate(dims):
            a=eout(seg(t,1.6+k*1.2,2.4+k*1.2))
            if a<=0: continue
            x2,y2=ox+dx*220*a,oy+dy*220*a; d.line([(ox,oy),(x2,y2)],fill=AMBER,width=5); d.ellipse([x2-8,y2-8,x2+8,y2+8],fill=AMBER)
            d.text((ox+dx*275,oy+dy*265),nm,font=font(30,'med'),fill=CREAM,anchor='mm')
        k=int(sum(seg(t,1.6+q*1.2,1.7+q*1.2) for q in range(len(dims))))
        text(c,(0,0),'',font(10)) if False else None
        d.text((W/2,110),f'Cada elemento, una dimensión · {k} de 12' if k else 'Imagínate que cada elemento fuera una dimensión',font=font(50),fill=CREAM,anchor='mm')
        tag(d,ILU)
        return c
    render('B06_lienzo_avanza_cada_elemento_una_dimension',draw,10,meta=meta('B06','Imagínate que cada elemento fuera una dimensión… Cada vez que Bob le agregaba algo al cuadro, lo movía de lugar en ese espacio.','Lienzo que se pinta a la izquierda mientras a la derecha crece un eje por elemento (montañas, árboles, lagos, nubes, nieve, rocas) con contador «k de 12».','PROPIO_ILUSTRACION_CODIGO'))
def particulas_fuego(n=500):
    return dict(x=rng.normal(0,30,n),y=rng.uniform(0,1,n),v=rng.uniform(0.5,1.5,n),s=rng.uniform(4,14,n),ph=rng.uniform(0,6.28,n))
def fogata(name,esc,frase,desc,vacio=False):
    P=particulas_fuego(); stars=[(rng.uniform(0,W),rng.uniform(0,500),rng.uniform(1,3)) for _ in range(160)]
    def draw(t,i):
        im=canvas((6,10,22)); d=ImageDraw.Draw(im)
        for x,y,s in stars: d.ellipse([x-s,y-s,x+s,y+s],fill=(200,205,220))
        d.rectangle([0,800,W,H],fill=(12,16,14))
        cx,cy=960,800; glow=Image.new('L',(W,H),0); gd=ImageDraw.Draw(glow)
        fl=1+0.08*math.sin(t*9)+0.05*math.sin(t*23)
        gd.ellipse([cx-420*fl,cy-300*fl,cx+420*fl,cy+180*fl],fill=90); glow=glow.filter(ImageFilter.GaussianBlur(80))
        im=Image.composite(Image.new('RGB',(W,H),(255,140,50)),im,glow); d=ImageDraw.Draw(im)
        tc=(34,30,26); d.rectangle([600,330,640,820],fill=tc)
        for k in range(6): d.polygon([(620,200+k*70),(500-k*14,380+k*80),(740+k*14,380+k*80)],fill=(26,30,24))
        if not vacio:
            fc=(58,40,30); d.ellipse([668,610,712,654],fill=fc); d.polygon([(650,654),(730,654),(760,800),(640,800)],fill=fc); d.polygon([(640,600),(740,600),(712,620),(668,620)],fill=fc)
        else:
            d.ellipse([1240,700,1300,760],outline=mix(BG,AMBER,0.5+0.5*math.sin(t*2)),width=3)
            d.text((1270,790),'?',font=font(60),fill=mix(BG,AMBER,0.7),anchor='mm')
        for k in range(len(P['x'])):
            u=(P['y'][k]+t*P['v'][k]*0.9)%1.0
            x=cx+P['x'][k]*(1-u)+12*math.sin(P['ph'][k]+t*5)*u; y=cy-u*260
            c=mix((255,230,140),(200,60,20),u); s=P['s'][k]*(1-u)
            d.ellipse([x-s,y-s,x+s,y+s],fill=c)
        d.rectangle([cx-90,cy-6,cx+90,cy+14],fill=(40,25,15))
        d=ImageDraw.Draw(im); tag(d,ILU)
        return im
    render(name,draw,12,meta=meta(esc,frase,desc,'PROPIO_ILUSTRACION_CODIGO',{'loop':'aprox., ciclo de partículas continuo'}))
def faro():
    stars=[(rng.uniform(0,W),rng.uniform(0,600),rng.uniform(1,2.5)) for _ in range(220)]
    def draw(t,i):
        im=canvas((4,8,20)); d=ImageDraw.Draw(im)
        for x,y,s in stars: d.ellipse([x-s,y-s,x+s,y+s],fill=(190,200,215))
        ang=t*0.9; lx,ly=1300,380
        beam=Image.new('L',(W,H),0); bd=ImageDraw.Draw(beam)
        for side in (0,math.pi):
            a=ang+side; dx,dy=math.cos(a),math.sin(a)*0.18
            bd.polygon([(lx,ly),(lx+dx*2600-dy*180,ly+dy*2600+150*abs(math.cos(a))),(lx+dx*2600+dy*180,ly+dy*2600-150*abs(math.cos(a)))],fill=int(110*abs(math.cos(a))**0.5))
        beam=beam.filter(ImageFilter.GaussianBlur(25)); im=Image.composite(Image.new('RGB',(W,H),(255,230,170)),im,beam); d=ImageDraw.Draw(im)
        d.polygon([(900,H),(1150,560),(1500,600),(1750,H)],fill=(18,20,24))
        d.polygon([(1270,640),(1330,640),(1318,400),(1282,400)],fill=(220,220,215)); d.rectangle([1270,380,1330,410],fill=(40,40,45)); d.ellipse([1285,370,1315,400],fill=(255,240,180))
        for k in range(9):
            y=800+k*32+8*math.sin(t*1.6+k); d.line([(0,y)]+[(x,y+10*math.sin(x*0.01+t*2+k)) for x in range(0,W+60,60)],fill=(60,80,110),width=3)
        tag(d,ILU)
        return im
    render('B09_faro_de_noche_loop',draw,14,meta=meta('B09','Un faro. … un edificio que se dedica a hacerle compañía a la gente que anda perdida en la oscuridad.','Faro con haz giratorio, estrellas y olas de noche. Generado por código; no reproduce Night Light.','PROPIO_ILUSTRACION_CODIGO'))
def nieve():
    fl=dict(x=rng.uniform(0,W,700),y=rng.uniform(0,H,700),v=rng.uniform(40,120,700),s=rng.uniform(1.5,5,700),ph=rng.uniform(0,6.28,700))
    trees=[(rng.uniform(0,W),rng.uniform(650,900),rng.uniform(180,460)) for _ in range(46)]; trees.sort(key=lambda z:z[1])
    def draw(t,i):
        im=canvas((150,165,185)); d=ImageDraw.Draw(im)
        for y in range(0,H,8): d.rectangle([0,y,W,y+8],fill=mix((120,140,170),(225,230,238),y/H))
        for x,by,h in trees:
            c=mix((70,90,110),(20,35,40),(by-650)/250); w=h*0.3
            d.polygon([(x,by-h),(x-w,by),(x+w,by)],fill=c); d.polygon([(x,by-h),(x-w*0.4,by-h*0.55),(x+w*0.4,by-h*0.55)],fill=(235,238,242))
        d.rectangle([0,880,W,H],fill=(235,238,242))
        for k in range(700):
            y=(fl['y'][k]+t*fl['v'][k])%H; x=(fl['x'][k]+30*math.sin(fl['ph'][k]+t*0.8))%W; s=fl['s'][k]
            d.ellipse([x-s,y-s,x+s,y+s],fill=(250,250,252))
        tag(d,ILU)
        return im
    render('B10_bosque_nevado_nieve_cayendo',draw,14,meta=meta('B07 / B10','empieza a hacer frío, empieza a nevar… / empezamos en un bosque nevado.','Bosque de coníferas con nieve cayendo (700 copos). Generado por código.','PROPIO_ILUSTRACION_CODIGO'))
# ---------------- simulaciones ----------------
def finanzas():
    T=120; paths=np.cumsum(rng.normal(0,1,(60,T)),1); base=np.linspace(0,8,T)
    shock=np.where(np.arange(T)>70,-np.minimum((np.arange(T)-70)*0.9,22),0)
    C=np.corrcoef(rng.normal(0,1,(12,40))+rng.normal(0,1,(1,40))*1.2)
    def draw(t,i):
        im=canvas((3,8,6)); d=ImageDraw.Draw(im)
        k=int(T*eout(seg(t,0.3,7)))
        x0,y0,w,h=120,200,1000,640
        d.rectangle([x0,y0,x0+w,y0+h],outline=DIM,width=2)
        for p in range(60):
            y=base+paths[p]*0.6+shock*(p%3==0)
            pts=[(x0+j/T*w,y0+h/2-y[j]*12) for j in range(max(k,2))]
            d.line(pts,fill=mix(BG,RED if p%3==0 else GREY,0.6),width=2)
        d.text((x0,y0-40),'Escenario adverso · prueba de estrés',font=font(32,'med'),fill=CREAM)
        a=seg(t,3,5); s=46
        for r in range(12):
            for c in range(12):
                v=C[r,c]; col=mix((30,60,90),RED,(v+1)/2)
                d.rectangle([1260+c*s,240+r*s,1260+c*s+s-4,240+r*s+s-4],fill=mix(BG,col,a))
        d.text((1260,200),'Matriz de correlaciones · cartera',font=font(28,'med'),fill=mix(BG,CREAM,a))
        tag(d,SIM)
        return scan(vignette(im,0.5),0.06)
    render('B05_finanzas_prueba_de_estres_solemne',draw,12,meta=meta('B05','se utiliza para hacer pruebas de estrés macroeconómico, estudiar el comportamiento de las carteras bancarias y analizar el riesgo sistémico… Gráficas financieras, matrices, escenarios de crisis.','Trayectorias de escenarios con caída de crisis y matriz de correlaciones de una cartera; tono solemne. Datos simulados, rotulados como tales.','PROPIO_GRAFICA_SIMULADA'))
def aseguradora():
    days=365; cars=60; crash=rng.random((cars,days))<0.0012; sev=rng.lognormal(9,0.8,(cars,days))
    sims=np.array([(rng.lognormal(9,0.8,rng.poisson(cars*days*0.0012))).sum() for _ in range(4000)])
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); day=int(days*eout(seg(t,0.3,6)))
        for c in range(cars):
            for dd in range(0,day,1):
                if crash[c,dd]: x=120+dd*2.6; y=220+c*9; d.ellipse([x-5,y-5,x+5,y+5],fill=RED)
        d.rectangle([118,215,120+days*2.6,220+cars*9],outline=DIM,width=1)
        d.text((120,180),'¿Quién va a chocar el próximo martes? No lo sabemos.',font=font(32,'med'),fill=CREAM)
        a=seg(t,5,7); hist,edges=np.histogram(sims,bins=40)
        for k,v in enumerate(hist):
            hh=v/hist.max()*300*eout(seg(t,5+k*0.03,6.5+k*0.03)); x=1150+k*17
            d.rectangle([x,900-hh,x+14,900],fill=AMBER)
        d.text((1150,560),'Pero sí cuánto se pagará en el año',font=font(32,'med'),fill=mix(BG,AMBER,a))
        tag(d,SIM)
        return im
    render('B12_aseguradora_choques_y_total_del_anio',draw,11,meta=meta('B12','podemos aprender a estimar cuánto va a pagar una aseguradora por todos los siniestros del año sin tener la más remota idea de quién va a chocar el próximo martes.','Calendario de 60 autos × 365 días con choques aleatorios y, a la derecha, la distribución del total anual (4000 simulaciones Poisson-lognormal). Datos simulados.','PROPIO_GRAFICA_SIMULADA'))
def un_a_trece():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); k=ease(seg(t,1.5,5))
        for j in range(13):
            c=j%7; r=j//7; tx=170+c*240+(120 if r==1 else 0); ty=260+r*330
            x=lerp(W/2-110,tx,k); y=lerp(H/2-80,ty,k)
            a=1 if j==0 else k
            d.rectangle([x,y,x+200,y+150],fill=mix(BG,(236,232,220),a),outline=mix(BG,DIM,a))
        if t>5.5: text(d,(W/2,110),'Donde había un lienzo, ahora hay trece',font(52),fill=mix(BG,CREAM,seg(t,5.5,6.5)))
        return im
    render('B11_un_lienzo_se_vuelven_trece',draw,8,meta=meta('B11','Pausa. Se abre el encuadre. Donde había un lienzo, ahora hay trece.','Un lienzo en blanco al centro que se abre en trece.'))
def esconder20():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); k=min(int(t/0.45),19); u=(t/0.45)%1
        for s in range(31):
            x=110+s*55; y=470; hidden=(s==10+k)
            col=AMBER if hidden and u<0.6 else ((60,80,70) if s<10+k else (30,40,36))
            d.rectangle([x,y,x+46,y+120],fill=col)
            if s%5==0: d.text((x+23,y+150),str(s+1),font=font(24,'med'),fill=GREY,anchor='mm')
        d.text((W/2,250),f'Escondemos la temporada, apostamos con las anteriores y la destapamos · {k+1} de 20',font=font(40),fill=CREAM,anchor='mm')
        tag(d,'Procedimiento de T25/T26 (orígenes 11 a 30) · esquema propio, sin cifras')
        return im
    render('B12_esconder_una_temporada_veinte_veces',draw,9.5,meta=meta('B12','Escondimos una temporada, hicimos nuestras apuestas con las anteriores y luego la destapamos. Así, veinte veces.','31 bloques de temporada; se ilumina la oculta (11 a 30), contador 1 de 20 a 20 de 20. Esquema sin cifras inventadas.'))
def intentos():
    tries=[('Regresión con regularización (Ridge)','50,24 %'),('Más afinidad: 406 interacciones','49,71 %'),('Otra pregunta: ¿pasado o futuro?','49,71 %')]
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        for k,(lab,v) in enumerate(tries):
            t0=0.4+k*2.6; a=seg(t,t0,t0+0.6); y=250+k*230
            d.text((200,y),lab,font=font(44,'med'),fill=mix(BG,CREAM,a)); d.text((200,y+70),'orden acertado: '+v,font=font(36,'mono'),fill=mix(BG,GREY,a))
            b=seg(t,t0+1.3,t0+1.45)
            if b>0:
                sc=lerp(1.5,1,eout(seg(t,t0+1.3,t0+1.6))); f=font(int(110*sc))
                d.text((1500,y+40),'Nada',font=f,fill=mix(BG,RED,b),anchor='mm')
        d.line([(200,1000),(1700,1000)],fill=DIM,width=2); d.text((200,1020),'50 % = lanzar una moneda',font=font(26,'med'),fill=GREY)
        tag(d,'Datos: research/deep_order/BITACORA.md (ensayos 01, 02 y 06) · exploratorio, sin aprobación científica')
        return im
    render('B02_tres_intentos_nada',draw,9,meta=meta('B02','Le di la lista de elementos a un modelo de regresión con regularización… Nada. Ajusté los parámetros… Nada. Cambié la manera de hacerle la pregunta… Nada.','Tres tarjetas con el porcentaje de orden acertado de los ensayos 01 (Ridge 50.24 %), 02 (406 interacciones 49.71 %) y 06 (control lineal por pares 49.71 %), cada una con sello «Nada». La correspondencia frase–ensayo es editorial; confirmar con JC.','PROPIO_DATOS'))
def red():
    layers=[29]+[64]*9+[1]; shown=[12]+[10]*9+[1]
    def draw(t,i):
        im=canvas((3,8,6)); d=ImageDraw.Draw(im); n=len(layers)
        xs=[180+k*(W-360)/(n-1) for k in range(n)]
        grow=eout(seg(t,0.3,4))
        for k in range(n-1):
            if seg(t,0.3+k*0.3,0.6+k*0.3)<=0: continue
            for a in range(shown[k]):
                for b in range(shown[k+1]):
                    y1=H/2+(a-(shown[k]-1)/2)*58; y2=H/2+(b-(shown[k+1]-1)/2)*58
                    d.line([(xs[k],y1),(xs[k+1],y2)],fill=(25,40,34),width=1)
        for k in range(n):
            a=seg(t,0.3+k*0.3,0.6+k*0.3)
            for q in range(shown[k]):
                y=H/2+(q-(shown[k]-1)/2)*58; pulse=0.5+0.5*math.sin(t*6-k*0.8+q)
                c=mix(BG,mix(GREY,AMBER,pulse if 4<t<10 else 0),a); d.ellipse([xs[k]-11,y-11,xs[k]+11,y+11],fill=c)
            if a>0: d.text((xs[k],H/2+shown[k]*29+40),str(layers[k]),font=font(26,'mono'),fill=mix(BG,GREY,a),anchor='mm')
        if t>4.5: d.text((W/2,90),'29 motivos → 9 capas ocultas de 64 → 1 salida · 35 265 parámetros',font=font(40,'med'),fill=CREAM,anchor='mm')
        if t>11:
            im=canvas((3,8,6)); d=ImageDraw.Draw(im); text(d,(W/2,H/2),'51,4 %',font(230),fill=mix(BG,AMBER,seg(t,11,11.2)))
        tag(d,'Arquitectura: research/deep_order/BITACORA.md (ensayo 05: 51,40 %, exploratorio, «investigar, sin aprobar»)')
        return im
    render('B02_red_neuronal_nueve_capas_51_4',draw,15,meta=meta('B02','Entrené una red neuronal. Nueve capas ocultas… Silencio. Cincuenta y uno punto cuatro por ciento.','Red densa real del ensayo 05 (29 entradas, 9 capas ocultas de 64 tanh, 1 salida, 35 265 parámetros) con pulsos; a los 11 s corte a negro con «51,4 %».','PROPIO_DATOS',{'estado_ciencia':'J32-13 PENDING/HOLD: 51,40 % reporte exploratorio del PR #89'}))
def moneda():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); u=seg(t,0.3,3.2)
        ang=u*14*math.pi; y=H/2+60-math.sin(math.pi*u)*360
        sx=abs(math.cos(ang))*1+0.04; face='ÁGUILA' if math.cos(ang)>0 else 'SOL'
        if u>=1: sx,face=1.04,'SOL'
        R=200
        d.ellipse([W/2-R,y-R*sx,W/2+R,y+R*sx],fill=(196,160,80),outline=(120,95,40),width=8)
        if sx>0.35: d.text((W/2,y),face,font=font(int(70*sx)),fill=(90,70,30),anchor='mm')
        if t>3.6: text(d,(W/2,150),'50 %  ·  habría dado lo mismo',font(56),fill=mix(BG,CREAM,seg(t,3.6,4.4)))
        tag(d,'Ilustración propia · moneda genérica (no reproduce un diseño oficial)')
        return im
    render('B02_moneda_aguila_o_sol',draw,6,meta=meta('B02','O sea que si en lugar de hacer todo esto hubiera sacado una moneda de mi bolsillo… habría dado lo mismo. Águila o sol.','Moneda genérica que gira y cae en «SOL»; sincroniza con B02_moneda_lanzada_aguila_o_sol.wav.'))
def quiz():
    def draw(t,i):
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        a=seg(t,0.3,0.9); d.rounded_rectangle([W/2-560,40,W/2+560,150],radius=30,fill=(5,13,10,int(220*a)))
        d.text((W/2,95),'¿Cuál crees que salió primero?',font=font(56),fill=CREAM+(int(255*a),),anchor='mm')
        b=seg(t,5,5.4)
        if b>0:
            for x,s in ((W*0.25,'Temporada 4 · 1985'),(W*0.75,'Temporada 2 · 1984')):
                d.rounded_rectangle([x-300,H-190,x+300,H-90],radius=24,fill=(253,170,62,int(235*b)))
                d.text((x,H-140),s,font=font(48),fill=BG+(int(255*b),),anchor='mm')
        return im
    render('B02_pregunta_cual_salio_primero_ALFA',draw,9,meta=meta('B02','De estos dos cuadros, ¿cuál crees que salió primero? Pausa. Revelar la respuesta en pantalla. Derecha, temporada 2. Izquierda, temporada 4.','Capa con transparencia (ProRes 4444) para poner sobre Tranquil Valley (izq.) y Meadow Lake (der.): pregunta y, a los 5 s, revelación.','PROPIO_ROTULO_ALFA'),alpha=True)
def contador403():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); n=int(403*eout(seg(t,0.3,4)))
        text(d,(W/2,440),str(n),font(260),fill=AMBER); text(d,(W/2,640),'programas',font(64,'med'))
        if t>4.5: text(d,(W/2,780),'31 temporadas · 1983–1994 · once años de compañía',font(44,'med'),fill=mix(BG,GREY,seg(t,4.5,5.3)))
        tag(d,'Cifras: tabla de 403 episodios (FiveThirtyEight) · gráfica propia')
        return im
    render('B01_contador_403_programas_once_anios',draw,8,meta=meta('B01','Entre Bob y sus invitados nos dejaron 403 programas. Once años de compañía.','Contador de 0 a 403; luego «31 temporadas · 1983–1994».'))
def linea(name,esc,frase,pts,dur,titulo):
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); x0,x1=330,W-330; ys=H/2+40
        lo,hi=pts[0][0],pts[-1][0]
        d.line([(x0,ys),(lerp(x0,x1,eout(seg(t,0.2,2))),ys)],fill=DIM,width=4)
        for k,(yr,lab) in enumerate(pts):
            x=lerp(x0,x1,k/max(len(pts)-1,1)); a=seg(t,1+k*1.2,1.6+k*1.2)
            if a<=0: continue
            d.ellipse([x-14,ys-14,x+14,ys+14],fill=mix(BG,AMBER,a))
            d.text((x,ys-60),str(yr),font=font(52),fill=mix(BG,CREAM,a),anchor='mm')
            d.text((x,ys+70),lab,font=font(30,'med'),fill=mix(BG,GREY,a),anchor='mm')
        text(d,(W/2,140),titulo,font(52),fill=mix(BG,CREAM,seg(t,0,1)))
        return im
    render(name,draw,dur,meta=meta(esc,frase,'Línea de tiempo: '+'; '.join(f'{a} {b}' for a,b in pts)))
def cartela_fundadores():
    names=['Bob Ross','Jane Ross','Annette Kowalski','Walt Kowalski']
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        text(d,(W/2,240),'Los fundadores de Bob Ross Inc.',font(64),fill=mix(BG,AMBER,seg(t,0.2,1)))
        for k,s in enumerate(names):
            a=seg(t,1+k*0.5,1.6+k*0.5); x=W/2+(k-1.5)*420
            d.ellipse([x-90,420,x+90,600],outline=mix(BG,DIM,a),width=4); text(d,(x,510),''.join(w[0] for w in s.split()),font(64),fill=mix(BG,GREY,a))
            text(d,(x,660),s,font(40,'med'),fill=mix(BG,CREAM,a))
        tag(d,'Cartela tipográfica propia · no es una fotografía histórica · nombres según el guion y el comunicado de Bob Ross Inc. (2021)')
        return im
    render('B01_cartela_fundadores_bob_ross_inc',draw,7,meta=meta('B01','Foto de Bob, Jane y los Kowalski. Sobreimpreso «Los fundadores de Bob Ross Inc.»','Alternativa honesta a la foto conjunta (P_FUNDADORES sigue sin original): cartela con los cuatro nombres e iniciales, sin rostros.','PROPIO_TIPOGRAFIA'))
def siete():
    tit=['Misty Mountain Morning',"Storm's Arrival",'Moonlit Serenade',"Trapper's Retreat",'September Song','Midnight Breaker','Woodland Peace']
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        text(d,(W/2,120),'Siete cuadros preparados para la siguiente temporada',font(52))
        for k,s in enumerate(tit):
            a=eout(seg(t,0.8+k*0.45,1.4+k*0.45)); x=130+k*245; y=380
            d.rectangle([x,y,x+215,y+160],fill=mix(BG,(236,232,220),a))
            d.text((x+107,y+210),s,font=font(22,'bold'),fill=mix(BG,CREAM,a),anchor='mm'); d.text((x+107,y+245),f'Hankins {101+k}',font=font(20,'med'),fill=mix(BG,GREY,a),anchor='mm')
        if t>5: text(d,(W/2,800),'Diseños de Bob Ross · pintados por Nicholas Hankins en 2024',font(40,'med'),fill=mix(BG,AMBER,seg(t,5,6)))
        tag(d,'Títulos: research/t31/README.md (PBS, apertura de cada episodio) · lienzos en blanco: no se muestran las obras')
        return im
    render('B14_siete_cuadros_preparados_por_bob',draw,9,meta=meta('B14','Antes de morir, Bob había dejado preparados siete cuadros para su siguiente temporada.','Siete lienzos en blanco con los títulos documentados (episodios 101–107 de Hankins). No reproduce las pinturas.','PROPIO_DATOS'))
def comparacion():
    rows_=[("Trapper's Retreat",'cabaña + río congelado + luna','cabaña y río en dos cuadros distintos'),('Midnight Breaker','ola rompiendo + luna','ola rompiendo + sol'),('Moonlit Serenade','arroyo + luna','—')]
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        d.text((560,150),'Bob (diseños 2024)',font=font(40),fill=AMBER,anchor='mm'); d.text((1420,150),'Temporada imaginada de JC',font=font(40),fill=CREAM,anchor='mm')
        for k,(a,b,c) in enumerate(rows_):
            u=seg(t,0.6+k*1.6,1.2+k*1.6); y=300+k*200
            d.text((140,y),a,font=font(34,'bold'),fill=mix(BG,GREY,u)); d.text((560,y+60),b,font=font(34,'med'),fill=mix(BG,AMBER,u),anchor='mm'); d.text((1420,y+60),c,font=font(34,'med'),fill=mix(BG,CREAM,u),anchor='mm')
        if t>6: text(d,(W/2,960),'Luna: Bob 3 · JC 0',font(54),fill=mix(BG,AMBER,seg(t,6,7)))
        tag(d,'Comparación según el guion de JC; anotación T31 de los siete diseños aún pendiente · esquema propio')
        return im
    render('B15_que_tan_cerca_estuvimos_comparacion',draw,9,meta=meta('B15','Mira, la cabaña la tengo. El río congelado también… Hasta la ola rompiendo la tenemos… ¿Y yo dónde puse la luna?','Tabla animada Bob vs JC con lo que dice el guion (cabaña y río; ola con sol frente a luna; luna en 3 diseños). No es una anotación verificada.','PROPIO_DATOS'))
def typewriter():
    s='«Cielo azul oscuro, liso y sin astros visibles».'
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); n=int(len(s)*seg(t,0.5,4)); cur='▌' if int(t*2)%2==0 else ''
        d.text((W/2,H/2),s[:n]+cur,font=font(58,'mono'),fill=CREAM,anchor='mm')
        d.text((W/2,H/2-120),'Prompt del cuadro 12',font=font(34,'med'),fill=GREY,anchor='mm')
        if t>5: text(d,(W/2,H/2+150),'Ah, bueno. También yo.',font(46,'med'),fill=mix(BG,AMBER,seg(t,5,5.8)))
        tag(d,'Texto: research/season32/Temporada_32_Bob_Ross.md, cuadro 12 · tipografía propia')
        return im
    render('B15_prompt_cielo_sin_astros_maquina_de_escribir',draw,7.5,meta=meta('B15','Regresar al cuadro doce. Aparece una línea del prompt. «Cielo azul oscuro, liso y sin astros visibles».','Máquina de escribir con la frase real del prompt 12; sincroniza con B15_teclado_escribiendo_8s.wav.','PROPIO_TIPOGRAFIA'))
def negro():
    def draw(t,i):
        im=canvas((0,0,0)); d=ImageDraw.Draw(im)
        if t<0.35:
            h=int(lerp(H,4,ein(t/0.35))); d.rectangle([0,H/2-h/2,W,H/2+h/2],fill=(200,200,200))
        elif t<0.6:
            w=int(lerp(W,4,ein((t-0.35)/0.25))); d.rectangle([W/2-w/2,H/2-2,W/2+w/2,H/2+2],fill=(230,230,230))
        return im
    render('B16_corte_abrupto_a_negro_falso_final',draw,6,meta=meta('B16','Corte abrupto. Negro. Parece que terminó el video.','Imagen que colapsa como televisor viejo en 0.6 s y luego 5.4 s de negro absoluto; sincroniza con B16_tele_que_se_apaga.wav.'))
def telefono():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); x,y=W/2-230,120
        d.rounded_rectangle([x,y,x+460,y+860],radius=60,outline=GREY,width=6)
        a=eout(seg(t,0.8,1.6))
        if a>0:
            d.rounded_rectangle([x+120,y+620-40*a,x+430,y+720-40*a],radius=30,fill=mix(BG,AMBER,a)); d.text((x+275,y+670-40*a),'¿Nos vemos el jueves?',font=font(28,'bold'),fill=BG,anchor='mm')
        if 2.2<t<4.2:
            for k in range(3): d.ellipse([x+40+k*30,y+760,x+56+k*30,y+776],fill=mix(BG,GREY,0.5+0.5*math.sin(t*8-k)))
        if t>4.2:
            b=eout(seg(t,4.2,5)); d.rounded_rectangle([x+30,y+730-30*b,x+330,y+810-30*b],radius=30,fill=mix(BG,(40,60,52),b)); d.text((x+180,y+770-30*b),'¡Claro que sí!',font=font(28,'bold'),fill=CREAM,anchor='mm')
        tag(d,'Ilustración propia · conversación ficticia')
        return im
    render('B18_mandarles_un_mensajito',draw,7,meta=meta('B18','Y nada más hace falta mandarles un mensajito.','Teléfono con un mensaje enviado y una respuesta; conversación ficticia.'))
def actividades():
    items=['clases de baile','grupo de tejido','stand-up en público']
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        for k,s in enumerate(items):
            a=eout(seg(t,0.4+k*1.2,1.0+k*1.2)); x=W*(0.2+0.3*k); y=520
            if k==0:
                for dx in (-60,60): d.ellipse([x+dx-30,y-160,x+dx+30,y-100],outline=mix(BG,CREAM,a),width=6); d.line([(x+dx,y-100),(x+dx,y+20)],fill=mix(BG,CREAM,a),width=6)
                d.line([(x-60,y-60),(x+60,y-60)],fill=mix(BG,AMBER,a),width=6)
            if k==1:
                d.ellipse([x-90,y-120,x+90,y+60],outline=mix(BG,AMBER,a),width=8); 
                for q in range(5): d.arc([x-90+q*10,y-120+q*14,x+90-q*10,y+60-q*14],200,340,fill=mix(BG,AMBER,a),width=3)
                d.line([(x-140,y-160),(x+40,y+80)],fill=mix(BG,CREAM,a),width=6); d.line([(x+140,y-160),(x-40,y+80)],fill=mix(BG,CREAM,a),width=6)
            if k==2:
                d.rounded_rectangle([x-40,y-180,x+40,y-60],radius=40,outline=mix(BG,CREAM,a),width=8); d.line([(x,y-60),(x,y+80)],fill=mix(BG,CREAM,a),width=8); d.line([(x-60,y+80),(x+60,y+80)],fill=mix(BG,CREAM,a),width=8)
            text(d,(x,y+170),s,font(40,'med'),fill=mix(BG,CREAM,a))
        return im
    render('B18_baile_tejido_stand_up',draw,6,meta=meta('B18','a lo mejor es buen momento para inscribirte a esas clases de baile. O meterte a un grupo de tejido. O… intentar hacer stand-up en público.','Tres íconos lineales que entran con la locución: baile, tejido, micrófono.'))
def correo():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); x,y=360,180
        d.rounded_rectangle([x,y,x+1200,y+700],radius=24,fill=(14,26,21),outline=DIM,width=3)
        f=font(32,'med'); d.text((x+50,y+60),'Para: Walt Hickey',font=f,fill=GREY); d.text((x+50,y+120),'Asunto: Los dos caminantes de Morning Walk',font=f,fill=CREAM)
        body='Hola Walt: en S17E11 hay dos personas en el sendero…'; n=int(len(body)*seg(t,0.6,3.6))
        d.text((x+50,y+220),body[:n],font=font(30,'med'),fill=CREAM)
        u=seg(t,4.2,5.2); bx=x+1000+u*800; d.rounded_rectangle([bx,y+600,bx+160,y+660],radius=20,fill=AMBER); d.text((bx+80,y+630),'Enviar',font=font(28,'bold'),fill=BG,anchor='mm')
        if t>5.4: text(d,(W/2,H-110),'Enviado',font(40,'med'),fill=mix(BG,AMBER,seg(t,5.4,6)))
        tag(d,'Ilustración propia · recreación del correo mencionado en el guion (no captura real)')
        return im
    render('CREDITOS_correo_a_walt_hickey',draw,7,meta=meta('CREDITOS','Por cierto, ya le mandé un correo a Walt para contarle lo de los caminantes.','Ventana de correo genérica que se escribe y se envía. No es captura de una cuenta real.'))
def cartela_final():
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        text(d,(W/2,420),'José Carlos del Valle',font(84),fill=mix(BG,CREAM,seg(t,0.3,1)))
        text(d,(W/2,520),'Actuario y maestro en Ciencia de Datos',font(44,'med'),fill=mix(BG,GREY,seg(t,0.8,1.5)))
        text(d,(W/2,600),'AI Discovery Labs',font(44),fill=mix(BG,AMBER,seg(t,1.2,1.9)))
        a=seg(t,2.5,3); pressed=t>4.2; c=(170,40,40) if pressed else (225,60,50)
        bw=360 if not pressed else 380
        d.rounded_rectangle([W/2-bw/2,760,W/2+bw/2,860],radius=50,fill=mix(BG,c,a)); d.text((W/2,810),'Suscrito' if pressed else 'Suscribirse',font=font(42),fill=mix(BG,CREAM,a),anchor='mm')
        if 3.6<t<4.4: cx=W/2+120-(t-3.6)*140; d.polygon([(cx,830),(cx+26,880),(cx+10,876),(cx+20,904),(cx+12,906),(cx+2,880),(cx-10,892)],fill=CREAM)
        return im
    render('CREDITOS_cartela_final_y_boton_suscripcion',draw,7,meta=meta('CREDITOS','Cartela final. «José Carlos del Valle · Actuario y maestro en Ciencia de Datos · AI Discovery Labs». Botón de suscripción.','Cartela con nombre y botón genérico que se pulsa (cursor dibujado). Sincroniza con CREDITOS_clic_suscribir.wav.','PROPIO_TIPOGRAFIA'))
# ---------------- movimiento sobre escenas IA ----------------
IA=__import__('os').environ.get('ROSS_ESCENAS_IA','escenas_ia')+'/'
def kb(name,src,esc,frase,dur,z0,z1,c0,c1,idref):
    im0=Image.open(IA+src).convert('RGB'); sw,sh=im0.size
    lab='Recreación con IA · no es material de archivo'
    def draw(t,i):
        u=ease(t/dur); z=lerp(z0,z1,u); cx=lerp(c0[0],c1[0],u)*sw; cy=lerp(c0[1],c1[1],u)*sh
        w=sw/z; h=w*9/16
        if h>sh: h=sh; w=h*16/9
        x=min(max(cx-w/2,0),sw-w); y=min(max(cy-h/2,0),sh-h)
        fr=im0.resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h)); d=ImageDraw.Draw(fr)
        d.rounded_rectangle([40,H-90,40+760,H-36],radius=14,fill=(5,13,10)); d.text((60,H-63),lab,font=font(30,'bold'),fill=AMBER,anchor='lm')
        return fr
    render(name,draw,dur,folder='03_ilustraciones_ia',meta=meta(esc,frase,f'Movimiento lento (zoom {z0}→{z1}) sobre {src} con el rótulo obligatorio quemado. Fuente 1672×941 escalada a 1920×1080: la resolución efectiva es la del PNG original, no 1080p nativo.','ILUSTRACION_IA_CON_MOVIMIENTO',{'origen':'Ross_Escenas_IA.zip (OpenAI ImageGen, entregado a JC el 28 dic)','id_original':idref,'resolucion_fuente':'1672x941'}))
def ia_clips():
    kb('INTRO_B01_peapod_recreacion_ia_acercamiento','Peapod_RECREACION_IA.png','INTRO / B01','Corte de 180 grados. De golpe, toda la pantalla es Bob Ross dándole de comer a una ardillita. / Por cierto, la ardillita se llama Peapod.',8,1.0,1.35,(0.5,0.5),(0.58,0.6),'P_PEAPOD')
    kb('B01_caballete_lienzo_en_blanco_recreacion_ia','Bob_Caballete_RECREACION_IA.png','B01 / B11','pasaba de un lienzo en blanco a un hermoso paisaje / Le doy a Bob trece lienzos en blanco.',7,1.0,1.25,(0.4,0.5),(0.7,0.45),'P_ROSS_CABALLETE')
    kb('B03_brocha_voz_baja_recreacion_ia','Bob_Brocha_RECREACION_IA.png','B03','Dejar unos segundos de Bob hablando en voz baja mientras pinta.',15,1.05,1.45,(0.35,0.45),(0.55,0.4),'P_ROSS_BROCHA')
    kb('B14_hankins_frente_al_lienzo_recreacion_ia','Hankins_RECREACION_IA.png','B14','Nicholas Hankins se puso frente a un lienzo y nos enseñó a pintar la temporada que Bob Ross nunca llegó a grabar.',10,1.0,1.3,(0.4,0.5),(0.62,0.45),'P_HANKINS')
# ---------------- rótulos PNG con alfa ----------------
def rotulos():
    out=OUT/'06_rotulos_plantillas'; out.mkdir(parents=True,exist_ok=True)
    def lower(name,line1,line2=None,amber=False):
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        w=max(d.textlength(line1,font=font(40)),d.textlength(line2 or '',font=font(30,'med')))+100
        d.rounded_rectangle([60,H-220,60+w,H-60 if line2 else H-120],radius=18,fill=(5,13,10,225))
        d.rectangle([60,H-220,72,H-60 if line2 else H-120],fill=AMBER)
        d.text((100,H-185),line1,font=font(40),fill=AMBER if amber else CREAM)
        if line2: d.text((100,H-122),line2,font=font(30,'med'),fill=GREY)
        im.save(out/(name+'.png'))
    lower('ROTULO_recreacion_ia_no_es_la_obra_original','Recreación con IA · no es la obra original',None,True)
    lower('ROTULO_recreacion_ia_no_es_material_de_archivo','Recreación con IA · no es material de archivo',None,True)
    lower('ROTULO_B13_temporada_32_imaginada','Temporada 32 imaginada','Imágenes generadas con IA')
    lower('ROTULO_B02_walt_hickey','Walt Hickey','FiveThirtyEight · 2014 · tabla de 403 episodios')
    lower('ROTULO_B14_nicholas_hankins','Nicholas Hankins','The Joy of Painting · temporada inconclusa · 2024')
    lower('ROTULO_B17_temporada_17_episodio_11','Temporada 17 · Episodio 11','Morning Walk · 1989')
    lower('ROTULO_B04_campfire','Temporada 3 · Episodio 10','Campfire · 1984')
    lower('ROTULO_B09_night_light','Temporada 3 · Episodio 8','Night Light · 1984')
    lower('ROTULO_ilustracion_generada_por_codigo','Ilustración generada por código','no es una obra de Bob Ross')
    for f in out.glob('*.png'):
        (out/(f.stem+'.json')).write_text(json.dumps(meta('varias','rótulos del guion','Rótulo PNG 1920×1080 con transparencia, colocado abajo a la izquierda.','PROPIO_ROTULO_ALFA'),ensure_ascii=False,indent=1))
JOBS=dict(
 k1=lambda:kinetic('INTRO_texto_insoslayable_paso_del_tiempo','INTRO','El insoslayable paso del tiempo…',['El insoslayable','paso del tiempo…'],6),
 k2=lambda:kinetic('INTRO_texto_ineludible_memento_mori','INTRO','El ineludible memento mori…',['El ineludible','memento mori…'],6),
 k3=lambda:stamp('INTRO_texto_producir_producir_producir','INTRO','A producir, producir y producir. A nunca estar satisfechos.',['Producir.','Producir.','Producir.'],4.5),
 k4=lambda:kinetic('INTRO_texto_no_hay_un_fin_no_hay_una_meta','INTRO','No hay un fin. No hay una meta.',['No hay un fin.','No hay una meta.'],6),
 k5=lambda:kinetic('INTRO_texto_hubo_un_hombre_que_lo_logro','INTRO','Pero a pesar de ello hubo un hombre que lo logró.',['Pero hubo un hombre','que lo logró.'],6),
 k6=lambda:kinetic('INTRO_texto_hoy_les_presento_a','INTRO','Hoy les presento a…',['Hoy les presento a…'],4),
 k7=lambda:kinetic('B01_titulo_se_puede_predecir_la_creatividad','B01','¿Se puede predecir la creatividad de una persona?',['¿Se puede predecir','la creatividad de una persona?'],6,'titulo'),
 k8=lambda:kinetic('B01_titulo_antefuturo_perfecto','B01','Yo soy Carlos y esto es Antefuturo perfecto',['Antefuturo perfecto'],6,'titulo',sub='AI Discovery Labs'),
 k9=lambda:kinetic('B04_texto_la_soledad','B03–B04','Encontramos: La soledad.',['Encontramos:','La soledad.'],5,'calido'),
 k10=lambda:kinetic('B17_texto_cinco_anios','B17','Cinco años.',['Cinco años.'],4,'titulo'),
 k11=lambda:kinetic('B18_texto_a_quien_conociste_en_esos_cinco_anios','B18','¿A quién conociste en esos cinco años?',['¿A quién conociste','en esos cinco años?'],6,'calido'),
 k12=lambda:kinetic('B18_texto_solo_el_antefuturo_puede_ser_perfecto','B18','recuerda... solo el Antefuturo puede ser perfecto',['Solo el Antefuturo','puede ser perfecto'],7,'titulo'),
 k13=lambda:kinetic('CREDITOS_texto_a_quien_sentarias_junto_a_la_fogata','CREDITOS','si tú pudieras pintarle un amigo a aquel vaquero… ¿a quién sentarías del otro lado de la fogata? Déjame tu fanart',['¿A quién sentarías','del otro lado de la fogata?'],7,'calido',sub='Déjame tu fanart · en el próximo video vemos algunos'),
 k14=lambda:kinetic('B08_texto_el_cuadro_mas_bob_ross','B08','¿Dónde está el centro del universo? ó ¿El cuadro más Bob Ross de Bob Ross?',['El cuadro más Bob Ross','de Bob Ross'],5,'titulo'),
 k15=lambda:kinetic('B08_texto_el_cuadro_menos_bob_ross','B08','¿Cuál es el cuadro MENOS Bob Ross de Bob Ross?',['¿Y el MENOS','Bob Ross de Bob Ross?'],5,'titulo'),
 yo5=yo5,carrera=meta_carrera,escalera=escalera,reloj=reloj,
 paisaje=lambda:(lambda L: (un_arbol_mas(*L),lienzo_dimensiones(*L)))(lienzo_a_paisaje()),
 fogata=lambda:fogata('B04_fogata_con_figura_recargada_en_arbol','B04 / B09','Ahí, junto a una fogata, recargado en un árbol, apenas revelando su silueta, encontramos a un vaquero.','Noche con fogata animada por partículas y una silueta recargada en un árbol. Generado por código; no reproduce Campfire.'),
 fogata2=lambda:fogata('CREDITOS_fogata_con_lugar_vacio','CREDITOS','¿a quién sentarías del otro lado de la fogata?','Fogata con un lugar vacío marcado al otro lado, para la pregunta del fanart. Generado por código.',vacio=True),
 faro=faro,nieve=nieve,fin=finanzas,seg=aseguradora,trece=un_a_trece,esconder=esconder20,intentos=intentos,red=red,moneda=moneda,quiz=quiz,c403=contador403,
 l1=lambda:linea('B01_linea_tiempo_1983_1995_2024','B01','En 1995 Bob Ross falleció. Pero casi treinta años después, en 2024, ocurrió algo…',[(1983,'empieza el programa'),(1994,'último episodio'),(1995,'muere Bob Ross'),(2024,'temporada con Hankins')],7,'Casi treinta años después'),
 l2=lambda:linea('B17_linea_1984_1989_cinco_anios','B17','El cuadro del vaquero salió en 1984. El de los dos caminantes, en 1989.',[(1984,'Campfire · el vaquero'),(1989,'Morning Walk · dos caminantes')],6,'Cinco años'),
 l3=lambda:linea('B03_linea_veinte_anios_fuerza_aerea','B03','Después de veinte años en la Fuerza Aérea, Bob se prometió que… nunca más le volvería a gritar a nadie.',[(1961,'entra a la Fuerza Aérea'),(1981,'se retira'),(1983,'The Joy of Painting')],6,'Veinte años en la Fuerza Aérea'),
 fund=cartela_fundadores,siete=siete,comp=comparacion,tw=typewriter,negro=negro,tel=telefono,act=actividades,correo=correo,final=cartela_final,ia=ia_clips,rot=rotulos)
if __name__=='__main__':
    which=sys.argv[1:]
    for k,f in JOBS.items():
        if not which or k in which: print('render',k,flush=True); f()
