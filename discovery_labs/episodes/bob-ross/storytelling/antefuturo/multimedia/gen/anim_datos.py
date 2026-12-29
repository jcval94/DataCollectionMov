"""Animaciones con datos reales (tabla de Walt Hickey / FiveThirtyEight, CC BY 4.0) y resultados versionados del repo."""
import sys, json, re, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent))
from lib import *
import datos as D
FUENTE='Datos: Walt Hickey · FiveThirtyEight (CC BY 4.0) · gráfica propia AI Discovery Labs'
rs=D.rows(); M=D.motifs29(); X=D.matrix(rs,M).astype(bool); NAMES=list(M)
ES={'ARBOLES':'árboles','AURORA_BOREALIS':'aurora','BEACH':'playa','BOAT':'barca','BUSHES':'arbustos','CACTUS':'cactus','CLIFF':'acantilado','ESTRUCTURAS':'construcciones','FIRE':'fuego','FLOWERS':'flores','FOG':'niebla','GRASS':'pasto','HILLS':'colinas','LAGOS':'lagos','MONTANAS':'montañas','MOON':'luna','NIGHT':'noche','NUBES':'nubes','OCEAN':'mar','PATH':'sendero','PERSON':'persona','PORTRAIT':'retrato','RIVER':'río','ROCKS':'rocas','SNOW':'nieve','SUN':'sol','WATERFALL':'cascada','WAVES':'olas','WINTER':'invierno'}
IDX={r['EPISODE']:i for i,r in enumerate(rs)}
def meta(escena,frase,desc,extra=None):
    m={'escena':escena,'frase':frase,'descripcion':desc,'tipo':'PROPIO_DATOS','fuente_datos':'discovery_labs/episodes/bob-ross/data/elements-by-episode.csv (FiveThirtyEight, CC BY 4.0)','autor':'AI Discovery Labs (generado con código, Claude)','derechos':'Propio; atribuir datos a Walt Hickey/FiveThirtyEight (CC BY 4.0)'}
    if extra: m.update(extra)
    return m

# ---------- B04: 403 fichas, una encendida ----------
def fichas():
    cols,rows_=31,13; tw,th=52,64; gap=6
    gw=cols*(tw+gap)-gap; gh=rows_*(th+gap)-gap
    base=Image.new('RGB',(gw,gh),BG); d=ImageDraw.Draw(base)
    camp=IDX['S03E10']
    pos={}
    for i,r in enumerate(rs):
        s=int(r['EPISODE'][1:3])-1; e=int(r['EPISODE'][4:6])-1
        x=s*(tw+gap); y=e*(th+gap); pos[i]=(x,y)
        d.rectangle([x,y,x+tw,y+th],fill=(18,30,25))
        for k in range(29):
            if X[i,k]: d.rectangle([x+3+(k%6)*8,y+4+(k//6)*11,x+9+(k%6)*8,y+12+(k//6)*11],fill=(70,88,80))
    lit=base.copy(); dl=ImageDraw.Draw(lit); x,y=pos[camp]
    dl.rectangle([x-2,y-2,x+tw+2,y+th+2],outline=AMBER,width=3)
    for k in range(29):
        if X[camp,k]: dl.rectangle([x+3+(k%6)*8,y+4+(k//6)*11,x+9+(k%6)*8,y+12+(k//6)*11],fill=AMBER)
    cx,cy=x+tw/2,y+th/2
    f1=font(54); f2=font(28,'med')
    def draw(t,i):
        z=lerp(14.0,1.0,eout(seg(t,1.0,7.0)))   # zoom out
        im=canvas(); 
        sc=z*min((W-160)/gw,(H-260)/gh)
        big=lit.resize((int(gw*sc),int(gh*sc)),Image.NEAREST if sc>2 else Image.LANCZOS)
        # keep campfire tile centred while zoomed, move to grid center at the end
        k=eout(seg(t,1.0,7.0))
        ox=W/2-lerp(cx*sc,gw*sc/2,k); oy=H/2+20-lerp(cy*sc,gh*sc/2,k)
        im.paste(big,(int(ox),int(oy)))
        d=ImageDraw.Draw(im)
        a=seg(t,7.5,8.5)
        if a>0:
            text(d,(W/2,70),'1 de 403 fichas con una persona',f1,fill=mix(BG,CREAM,a))
            text(d,(W/2,H-80),'S03E10 · CAMPFIRE · PERSON = 1',f2,fill=mix(BG,AMBER,a))
        tag(d,FUENTE)
        return im
    render('B04_403_fichas_solo_una_encendida',draw,12.0,meta=meta('B04','Se aleja el cuadro hasta ocupar su lugar entre las 403 fichas. Solo una permanece encendida.','Zoom out desde la ficha de Campfire (S03E10) a la cuadrícula de 31 temporadas × 13 episodios; cada ficha muestra sus 29 motivos reales. Solo Campfire queda en ámbar.'))

# ---------- B02: tabla de Hickey ----------
def tabla():
    cw,ch=38,20; left=360; top=170
    f=font(18,'mono'); fh=font(20,'med'); ft=font(46)
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        text(d,(W/2,70),'Lo que aparecía en cada programa',ft)
        for k,n in enumerate(NAMES):
            x=left+k*cw+cw/2
            d.text((x,top-10),ES[n],font=f,fill=GREY,anchor='ls') if False else None
        # rotated headers
        hdr=Image.new('RGBA',(29*cw,140),(0,0,0,0)); hd=ImageDraw.Draw(hdr)
        for k,n in enumerate(NAMES):
            tmp=Image.new('RGBA',(140,cw),(0,0,0,0)); ImageDraw.Draw(tmp).text((4,cw/2),ES[n],font=fh,fill=GREY,anchor='lm')
            hdr.alpha_composite(tmp.rotate(90,expand=True),(k*cw,0))
        im.paste(hdr,(left,top-140),hdr)
        off=lerp(0,403-38,ease(seg(t,0.5,11.0)))
        start=int(off); frac=off-start
        for j in range(39):
            ri=start+j
            if ri>=403: break
            y=top+(j-frac)*ch+10
            if y<top: continue
            r=rs[ri]; hl=(r['EPISODE']=='S03E10')
            d.text((left-20,y+ch/2),f"{r['EPISODE']}  {D.title(r)[:16]}",font=f,fill=AMBER if hl else GREY,anchor='rm')
            for k in range(29):
                c=(AMBER if X[ri,k] else (16,28,23))
                if hl and X[ri,k]: c=(255,214,140)
                d.rectangle([left+k*cw+3,y+2,left+(k+1)*cw-3,y+ch-3],fill=c)
        tag(d,FUENTE)
        return im
    render('B02_tabla_hickey_403_episodios',tabla_draw:=draw,12.0,meta=meta('B02','Walt Hickey ya había registrado lo que aparecía en cada programa.','Recorrido por la tabla real de 403 episodios × 29 motivos agrupados (encabezados en español). Campfire resaltado al pasar.'))

# ---------- B03: árbol con compañía ----------
def arbol_amigo():
    t1=sum(1 for r in rs if r['TREE']=='1'); t2=sum(1 for r in rs if r['TREE']=='1' and r['TREES']=='1')
    fbig=font(64); fm=font(34,'med')
    def tree(d,x,y,s,c):
        d.polygon([(x,y-120*s),(x-48*s,y-20*s),(x+48*s,y-20*s)],fill=c); d.polygon([(x,y-160*s),(x-36*s,y-80*s),(x+36*s,y-80*s)],fill=c)
        d.rectangle([x-8*s,y-20*s,x+8*s,y],fill=(110,80,50))
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        for k in range(10):
            x=210+k*167; y=640
            a=seg(t,0.2+k*0.12,0.6+k*0.12)
            if a>0: tree(d,x-22,y,0.9,mix(BG,(70,140,90),a))
            if k<9:
                b=eout(seg(t,2.5+k*0.18,3.0+k*0.18))
                if b>0: tree(d,x+38,y,0.65*b,mix(BG,AMBER,b))
            else:
                c=seg(t,5,6)
                if c>0: text(d,(x+40,y-60),'?',fm,fill=mix(BG,GREY,c))
        a=seg(t,5.5,6.5)
        text(d,(W/2,200),'9 de cada 10 árboles tenían compañía',fbig,fill=mix(BG,CREAM,a))
        text(d,(W/2,820),f'{t2} de {t1} cuadros con un árbol tienen además «árboles» ({t2/t1:.0%})'.replace('%',' %'),fm,fill=mix(BG,AMBER,seg(t,6.5,7.5)))
        tag(d,FUENTE)
        return im
    render('B03_arbol_con_amigo_9_de_10',draw,10.0,meta=meta('B03','En más o menos nueve de cada diez cuadros con un árbol, este tenía compañía.',f'Diez árboles; a nueve les aparece un compañero. Cifra real: {t2} de {t1} fichas con TREE=1 tienen también TREES=1 ({t2/t1:.1%}).'))

# ---------- PCA ----------
h=D.host(rs); XF=D.matrix(h,D.FAMILIES); eig,V,S=D.fit(XF,True); FN=list(D.FAMILIES)
HID=[r['EPISODE'] for r in h]; HI={e:i for i,e in enumerate(HID)}
rng=np.random.default_rng(7)
JIT=rng.normal(0,0.06,S.shape)
def proj3(P,yaw,pitch):
    cy,sy=math.cos(yaw),math.sin(yaw); cp,sp=math.cos(pitch),math.sin(pitch)
    x=P[:,0]*cy+P[:,2]*sy; z=-P[:,0]*sy+P[:,2]*cy
    y=P[:,1]*cp-z*sp; z2=P[:,1]*sp+z*cp
    return x,y,z2
def mapa_pts():
    # Este = bosque (−PC1), Norte = ríos (+PC2), Arriba = montañas/nubes (+PC3)
    return np.stack([-S[:,0],S[:,1],S[:,2]],1)+JIT[:,:3]
P=mapa_pts(); SC=118
SPECIAL={'S03E10':'Campfire','S03E08':'Night Light','S02E01':'Meadow Lake','S04E02':'Tranquil Valley'}
def draw_pts(d,x,y,z,hl=(),alpha=1.0,size=7):
    o=np.argsort(z)
    for j in o:
        e=HID[j]; c=AMBER if e in hl else mix(BG,(190,205,196),alpha*(0.55+0.45*np.tanh(z[j]/2+0.5)))
        r=size+3 if e in hl else size
        d.ellipse([x[j]-r,y[j]-r,x[j]+r,y[j]+r],fill=c)
def pca_rotacion():
    # Del espacio de dos dimensiones originales (árboles, mar) al plano principal
    a=XF[:,FN.index('arboles')]; b=XF[:,FN.index('mar')]
    A=np.stack([(a-0.5)*4,(b-0.5)*4],1)+rng.normal(0,0.35,(len(a),2))
    B=P[:,:2]
    f=font(46); fs=font(30,'med')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); k=ease(seg(t,3,9))
        Q=A*(1-k)+B*k; th=lerp(0,0.0,k)
        x=W/2+Q[:,0]*SC; y=H/2+40-Q[:,1]*SC
        d.line([(200,H/2+40),(W-200,H/2+40)],fill=DIM,width=2); d.line([(W/2,150),(W/2,H-110)],fill=DIM,width=2)
        draw_pts(d,x,y,np.zeros(len(x)))
        if k<0.5:
            text(d,(W-220,H/2+80),'árboles →',fs,fill=mix(GREY,BG,k*2)); text(d,(W/2+20,160),'mar ↑',fs,fill=mix(GREY,BG,k*2),anchor='lm')
        else:
            text(d,(W-220,H/2+80),'dirección 1',fs,fill=mix(BG,GREY,(k-.5)*2)); text(d,(W/2+20,160),'dirección 2',fs,fill=mix(BG,GREY,(k-.5)*2),anchor='lm')
        text(d,(W/2,70),'Alteramos las dimensiones de acuerdo con los cuadros' if t>3 else 'Cada cuadro, un punto',f)
        tag(d,FUENTE+' · PCA estandarizado, 12 familias, 381 episodios de Bob')
        return im
    render('B06_pca_rotar_las_dimensiones',draw,12.0,meta=meta('B06','En lugar de analizar los cuadros de acuerdo a sus dimensiones... alteramos las dimensiones de acuerdo con los cuadros.','Los 381 cuadros de Bob pasan de dos ejes originales (árboles, mar) al plano de las dos direcciones principales (PCA estandarizado de 12 familias, receta de research/t25/pca.py). Jitter visual de ±0.06 para separar puntos idénticos.',{'pca_varianza':[round(float(v),3) for v in (eig/eig.sum())[:5]]}))
def mapa():
    f=font(44); fc=font(40); fs=font(26,'med')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); k=eout(seg(t,0,3))
        x=W/2+P[:,0]*SC*lerp(0.2,1,k); y=H/2+30-P[:,1]*SC*lerp(0.2,1,k)
        draw_pts(d,x,y,np.zeros(len(x)),alpha=k)
        labs=[(3.5,'NORTE · ríos y cascadas',(W/2,120)),(5.5,'SUR · lagos y mar',(W/2,H-110)),(7.5,'ESTE · bosque, frío, nieve',(W-330,H/2+30)),(9.5,'OESTE · rocas, mar abierto, olas',(340,H/2+30))]
        for t0,s,p in labs:
            a=seg(t,t0,t0+0.8)
            if a>0: text(d,p,s,fc,fill=mix(BG,AMBER,a))
        tag(d,FUENTE+' · PCA estandarizado (ejes 1 y 2), 381 episodios')
        return im
    render('B07_mapa_puntos_cardinales',draw,13.0,meta=meta('B06–B07','Desplegar el mapa… Al norte, los ríos y las cascadas. Al sur, los lagos y el mar. Hacia el este… nieve. Y al oeste… rocas, mar, olas.','Mapa de los 381 cuadros de Bob en las dos primeras direcciones; aparecen los cuatro puntos cardinales. Este = −eje 1 (árboles, nieve, montañas), oeste = +eje 1 (mar, rocas), norte = +eje 2 (ríos, cascadas), sur = −eje 2 (lagos, mar).',{'pesos_eje1':dict(zip(FN,np.round(V[0],2).tolist())),'pesos_eje2':dict(zip(FN,np.round(V[1],2).tolist()))}))
def inclina():
    f=font(40); fs=font(30,'med')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        pitch=lerp(0,1.15,ease(seg(t,1,6))); yaw=lerp(0,0.6,ease(seg(t,4,11)))
        Q=P.copy(); Q[:,2]*=1.0
        # treat map plane as x (E-W) and z (N-S, depth), vertical = PC3
        R=np.stack([Q[:,0],Q[:,2]*seg(t,1,6),Q[:,1]],1)
        x,y,z=proj3(np.stack([R[:,0],R[:,1],R[:,2]],1),yaw,pitch*0.0)
        # simple tilt: N-S axis rotates into depth while PC3 rises
        tt=ease(seg(t,1,6)); yy=Q[:,1]*(1-tt)*0.35+Q[:,2]*tt
        x=W/2+(Q[:,0]*math.cos(yaw)+Q[:,1]*math.sin(yaw)*tt)*SC; y=H/2+40-(Q[:,1]*(1-tt)+Q[:,2]*tt)*SC
        zz=Q[:,1]*tt
        draw_pts(d,x,y,zz)
        a=seg(t,6.5,7.3); b=seg(t,8,8.8)
        if a>0: text(d,(W/2,110),'ARRIBA · montañas y nubes',f,fill=mix(BG,AMBER,a))
        if b>0: text(d,(W/2,H-100),'ABAJO · construcciones',f,fill=mix(BG,AMBER,b))
        tag(d,FUENTE+' · eje 3 del PCA (vertical)')
        return im
    render('B07_mapa_se_inclina_arriba_abajo',draw,12.0,meta=meta('B07','El mapa se inclina. Se separan cuadros que parecían ocupar el mismo lugar. Arriba, montañas y nubes. Abajo, construcciones.','El plano norte–sur gira hacia la profundidad y el eje 3 (montañas/nubes/nieve ↔ construcciones) se vuelve vertical; puntos que coincidían se separan.',{'pesos_eje3':dict(zip(FN,np.round(V[2],2).tolist()))}))
def quinto():
    f=font(40); fs=font(28,'med')
    s5=S[:,4]+JIT[:,4]; s1=-S[:,0]+JIT[:,0]
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im); k=ease(seg(t,0.5,5))
        x=W/2+lerp(s1,s5,k)*SC*1.2; y=H/2+lerp(P[:,1]*SC,(rng.normal(0,1,len(s5))*0+np.linspace(-1,1,len(s5))[np.argsort(np.argsort(s1))])*300,0)
        y=H/2+30-P[:,1]*SC*(1-k*0.85)
        draw_pts(d,x,y,np.zeros(len(x)))
        d.line([(160,H-190),(W-160,H-190)],fill=DIM,width=3)
        a=seg(t,5,6)
        text(d,(240,H-140),'← sol y lagos',fs,fill=mix(BG,AMBER,a),anchor='lm'); text(d,(W-240,H-140),'construcciones y nubes →',fs,fill=mix(BG,AMBER,a),anchor='rm')
        text(d,(W/2,90),'El quinto eje',f,fill=mix(BG,CREAM,seg(t,0,1)))
        tag(d,FUENTE+' · eje 5 del PCA')
        return im
    render('B07_quinto_eje_sol_lagos_construcciones',draw,10.0,meta=meta('B07','Explorar el quinto eje. Sol y lagos frente a construcciones y nubes.','Los puntos se deslizan del eje este–oeste al eje 5 (sol, lagos ↔ construcciones, nubes).',{'pesos_eje5':dict(zip(FN,np.round(V[4],2).tolist()))}))
def cuerdas():
    fb=font(150); fm=font(40,'med'); fs=font(32,'med')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        a=seg(t,0.3,1.2); b=seg(t,2.5,3.4); c=seg(t,5,6)
        text(d,(W*0.3,420),'10',fb,fill=mix(BG,GREY,a)); text(d,(W*0.3,560),'dimensiones en la teoría de supercuerdas',fs,fill=mix(BG,GREY,a))
        n=int(round(lerp(0,12,eout(seg(t,2.5,4.5)))))
        text(d,(W*0.7,420),str(n),fb,fill=mix(BG,AMBER,b)); text(d,(W*0.7,560),'familias de motivos de Bob Ross',fs,fill=mix(BG,AMBER,b))
        text(d,(W/2,790),'y todavía nos sobran 2',fm,fill=mix(BG,CREAM,c))
        tag(d,'Gráfica propia · 10 dimensiones: teoría de supercuerdas (11 en la teoría M)')
        return im
    render('B07_mas_dimensiones_que_teoria_de_cuerdas',draw,8.0,meta=meta('B07','este espacio nos dio más dimensiones que la teoría de cuerdas, todavía nos sobran 2 dimensiones','Contador 10 (supercuerdas) frente a 12 (familias del PCA de Bob). Nota: la teoría M usa 11; el guion compara con 10.'))
def medoide():
    m29=X.astype(int); inter=m29@m29.T; un=m29.sum(1)[:,None]+m29.sum(1)[None,:]-inter
    Dm=np.where(un>0,1-inter/np.maximum(un,1),0.0); mean=Dm.mean(1); order=np.argsort(mean)
    allP={}  # positions for 403 using PCA of all? reuse host map for host, others near center
    fb=font(46); fm=font(30,'med'); fmono=font(26,'mono')
    cand=[IDX[e] for e in ('S12E10','S08E06','S23E03','S02E07','S02E01','S04E02')]
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        text(d,(W/2,70),'El cuadro que más se parece, en promedio, a todos los demás',fb)
        text(d,(W/2,130),'K-medoides con K = 1 · distancia de Jaccard sobre 29 motivos · 403 episodios',fm,fill=GREY)
        # bars of mean distance for top 12, filling over time
        top=order[:12]
        for r,j in enumerate(top):
            y=210+r*62; a=eout(seg(t,0.5+r*0.25,1.5+r*0.25))
            val=mean[j]; wv=(1-val)*1900*a
            win=j in (IDX['S02E01'],IDX['S04E02'])
            c=AMBER if (win and t>5.5) else (90,110,100)
            d.rectangle([520,y,520+wv,y+44],fill=c)
            d.text((500,y+22),f"{rs[j]['EPISODE']} {D.title(rs[j]).title()[:22]}",font=fmono,fill=AMBER if (win and t>5.5) else GREY,anchor='rm')
            d.text((530+wv,y+22),f"{val:.3f}" if a>0.95 else '',font=fmono,fill=CREAM,anchor='lm')
        if t>6.5: text(d,(W/2,H-90),'Empate: Meadow Lake y Tranquil Valley · distancia media 0.624',font(40),fill=mix(BG,AMBER,seg(t,6.5,7.3)))
        tag(d,FUENTE)
        return im
    render('B08_k_medoides_centro_del_universo',draw,10.0,meta=meta('B08','Busqué el que más se parecía, en promedio, a todos los demás con el algoritmo de K-medoides con K igual a 1. … Empate.','Barras con la distancia media de Jaccard (29 motivos, 403 episodios) de los 12 cuadros más centrales; ganan empatados Meadow Lake (S02E01) y Tranquil Valley (S04E02) con 0.624. Barra = 1 − distancia media (más larga = más central).',{'top12':[(rs[j]['EPISODE'],D.title(rs[j]),round(float(mean[j]),4)) for j in order[:12]]}))
def ingredientes():
    ing=['árboles','montañas','nubes','arbustos','pasto','un lago']
    fb=font(52); fc=font(34,'med')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        for side,(name,code) in enumerate([('Meadow Lake','S02E01 · 1984'),('Tranquil Valley','S04E02 · 1985')]):
            cx=W*(0.28 if side==0 else 0.72)
            text(d,(cx,160),name,fb,fill=mix(BG,CREAM,seg(t,0.2,1)))
            text(d,(cx,225),code,fc,fill=GREY)
            for k,s in enumerate(ing):
                a=eout(seg(t,1+k*0.35,1.5+k*0.35))
                y=320+k*100; w=360
                d.rounded_rectangle([cx-w/2,y,cx-w/2+w*a,y+72],radius=36,fill=mix(BG,(26,44,36),a),outline=mix(BG,AMBER,a),width=3)
                if a>0.8: text(d,(cx,y+36),s,fc,fill=CREAM)
        if t>4: text(d,(W/2,620),'=',font(140),fill=mix(BG,AMBER,seg(t,4,4.8)))
        tag(d,FUENTE)
        return im
    render('B08_mismos_ingredientes_empate',draw,7.0,meta=meta('B08','Árboles, montañas, nubes, arbustos, pasto y un lago. Los dos tenían exactamente los mismos ingredientes.','Dos columnas con los seis motivos idénticos de Meadow Lake y Tranquil Valley según la tabla. Fechas de emisión: temporada 2 (1984) y 4 (1985).'))
def anomalias():
    rep=json.load(open(D.EP/'research/t30/results/report.json')); v=rep['variants'][rep['primary']]['tops']
    L1=[(x['episode'],x['title'].title()) for x in v['tree']['top10']]; L2=[(x['episode'],x['title'].title()) for x in v['jaccard5']['top10']]
    fb=font(42); fh=font(30,'med'); fr=font(30,'mono')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        text(d,(W/2,70),'Los diez cuadros más extraños',fb)
        for side,(hdr,L) in enumerate([('Combinación más rara',L1),('Más lejos de sus 5 vecinos',L2)]):
            x0=170+side*880; text(d,(x0+330,160),hdr,fh,fill=GREY)
            for r,(e,tt) in enumerate(L):
                a=eout(seg(t,0.6+(9-r)*0.35,1.0+(9-r)*0.35)); y=220+r*72
                if a<=0: continue
                c=AMBER if e=='S03E08' and t>5 else CREAM
                d.text((x0,y),f"{r+1:>2}. {tt[:24]}",font=fr,fill=mix(BG,c,a))
        if t>6.5:
            text(d,(W/2,H-110),'¿Campfire? No aparece en ninguna de las 16 listas de los diez más raros',fh,fill=mix(BG,GREY,seg(t,6.5,7.3)))
        tag(d,'Datos: research/t30/results/report.json (ejecutado aislado, sin revisión científica) · gráfica propia')
        return im
    render('B09_anomalias_top10_night_light',draw,10.0,meta=meta('B09','Y después de algunas técnicas de detección de anomalías... ni siquiera entró en los diez más extraños. … Y en los dos casos nos salió… Night Light.','Dos listas reales del informe T30 (variante principal clean_reduced, 378 episodios): árbol de dependencias y Jaccard a 5 vecinos; Night Light primero en ambas. Línea final: Campfire en 0 de 16 listas (entrada.json C32, R-RAREZA).',{'tree_top10':L1,'jaccard5_top10':L2,'estado_ciencia':'EXECUTED_ISOLATED_NOT_REVIEWED'}))
def busqueda(name,escena,frase,query,res,sub):
    fm=font(40,'mono'); fb=font(64); fs=font(32,'med')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        d.rounded_rectangle([260,300,W-260,400],radius=18,outline=DIM,width=3,fill=(10,22,17))
        n=int(len(query)*seg(t,0.4,2.4)); cur='▌' if (int(t*2)%2==0 and t<3) else ''
        d.text((300,350),'> '+query[:n]+cur,font=fm,fill=CREAM,anchor='lm')
        a=seg(t,3.2,3.8)
        if a>0:
            text(d,(W/2,560),res,fb,fill=mix(BG,AMBER,a)); text(d,(W/2,660),sub,fs,fill=mix(BG,GREY,a))
        tag(d,FUENTE)
        return im
    render(name,draw,7.0,meta=meta(escena,frase,f'Búsqueda tipo consola «{query}» con el resultado real «{res}».'))
def lienzos13():
    md=(D.EP/'research/season32/Temporada_32_Bob_Ross.md').read_text()
    prof=re.findall(r'^## (\d\d) · (.+?)\n.*?\*\*Motivos\*\* · (.+?)\n',md,re.S|re.M)
    fb=font(40); ft=font(22,'bold'); fc=font(19,'med')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        text(d,(W/2,64),'Trece lienzos, trece repartos de elementos',fb)
        for k,(num,tit,mots) in enumerate(prof):
            c=k%7; r=k//7; x=110+c*250+(125 if r==1 else 0); y=150+r*440
            a=eout(seg(t,0.3+k*0.18,0.9+k*0.18))
            d.rectangle([x,y,x+220,y+165],fill=mix(BG,(232,226,210),a))
            d.text((x+110,y+190),f'Cuadro {num}',font=ft,fill=mix(BG,CREAM,a),anchor='mm')
            for q,mm in enumerate(mots.split(', ')):
                b=seg(t,3+k*0.15+q*0.08,3.3+k*0.15+q*0.08)
                if b>0: d.text((x+110,y+225+q*28),mm,font=fc,fill=mix(BG,AMBER,b),anchor='mm')
        tag(d,'Motivos: research/season32/Temporada_32_Bob_Ross.md (propuesta editorial, no predicción validada) · gráfica propia')
        return im
    render('B12_B13_trece_lienzos_y_sus_motivos',draw,10.0,meta=meta('B12–B13','Repartimos los elementos, cuidamos que hubiera variedad y escribimos trece descripciones.','Trece lienzos en blanco con los motivos asignados a cada uno en la temporada 32 imaginada (fuente versionada). Útil antes o debajo de la galería de JC.',{'perfiles':prof}))
def prediccion():
    import csv
    sc={r['motif']:r for r in csv.DictReader(open(D.EP/'research/t25/results/temporal_scenario32.csv'))}
    items=[('árboles','ARBOLES','≈12 cuadros'),('montañas','MONTANAS','menos de la mitad'),('lagos','LAGOS','casi un tercio'),('mar','OCEAN','uno solo')]
    fb=font(46); fm=font(34,'med'); fs=font(28,'mono')
    def draw(t,i):
        im=canvas(); d=ImageDraw.Draw(im)
        text(d,(W/2,70),'Le doy a Bob trece lienzos en blanco',fb)
        for r,(lab,key,txt) in enumerate(items):
            y=220+r*190; v=float(sc[key]['beta_binomial']); lo=float(sc[key]['lo']); hi=float(sc[key]['hi'])
            d.text((360,y+40),lab,font=fm,fill=CREAM,anchor='rm')
            for c in range(13):
                x=400+c*92
                d.rectangle([x,y,x+76,y+80],outline=DIM,width=2)
                fillk=min(max(v-c,0),1)*eout(seg(t,1+r*1.2,2.5+r*1.2))
                if fillk>0.03: d.rectangle([x+2,min(y+80-78*fillk,y+76),x+74,y+78],fill=AMBER)
            if t>2.2+r*1.2: d.text((400+13*92+20,y+40),f'{v:.1f}  [{lo:.0f}–{hi:.0f}]',font=fs,fill=GREY,anchor='lm')
            if t>2.6+r*1.2: d.text((400,y+110),txt,font=fs,fill=AMBER,anchor='lm')
        tag(d,'Esperado beta-binomial T25 (research/t25/results/temporal_scenario32.csv) · intervalo marginal · no validado · gráfica propia')
        return im
    render('B12_trece_lienzos_cuantos_con_montana',draw,10.0,meta=meta('B12','Le doy a Bob trece lienzos en blanco. ¿En cuántos va a pintar una montaña? … Más o menos doce cuadros con árboles, menos de la mitad con montañas, casi un tercio con lagos. Uno solo con mar.','Trece casillas por motivo que se llenan hasta el recuento esperado del escenario T25 (árboles 12.3, montañas 5.2, lagos 4.9, mar 1.0) con su intervalo marginal.',{'valores':{k:sc[k] for _,k,_ in items}}))
if __name__=='__main__':
    which=sys.argv[1:] or ['all']
    jobs=dict(fichas=fichas,tabla=tabla,arbol=arbol_amigo,rot=pca_rotacion,mapa=mapa,inclina=inclina,quinto=quinto,cuerdas=cuerdas,medoide=medoide,ingr=ingredientes,anom=anomalias,l13=lienzos13,pred=prediccion,
      bus1=lambda:busqueda('B04_busqueda_tabla_person_1','B04','Así que busqué en la tabla a los demás habitantes del mundo de Bob Ross. Y solo salió él.','PERSON = 1','1 de 403','S03E10 · CAMPFIRE · 1984'),
      bus2=lambda:busqueda('B17_busqueda_morning_walk_personas_cero','B17','Me fui a la fuente. Personas… cero.','buscar S17E11 · MORNING WALK','PERSON = 0','La tabla no registra personas en Morning Walk (1989)'))
    for k,f in jobs.items():
        if 'all' in which or k in which: print('render',k,flush=True); f()
