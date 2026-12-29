"""Efectos y fondos sintetizados con código (propios, sin muestras de terceros). 48 kHz, WAV 24 bits estéreo."""
import numpy as np, json, subprocess
from pathlib import Path
from scipy import signal
from scipy.io import wavfile
SR=48000; import os
OUT=Path(os.environ.get('ROSS_SALIDA','salida_biblioteca'))/'05_propios_audio'; OUT.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(20261229)
def t_(d): return np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=4): s=signal.butter(o,[lo,hi],'band',fs=SR,output='sos'); return signal.sosfilt(s,x)
def lp(x,f,o=4): s=signal.butter(o,f,'low',fs=SR,output='sos'); return signal.sosfilt(s,x)
def hp(x,f,o=4): s=signal.butter(o,f,'high',fs=SR,output='sos'); return signal.sosfilt(s,x)
def pink(n):
    w=rng.normal(0,1,n); b=[0.049922035,-0.095993537,0.050612699,-0.004408786]; a=[1,-2.494956002,2.017265875,-0.522189400]
    return signal.lfilter(b,a,w)
def brown(n): x=np.cumsum(rng.normal(0,1,n)); return hp(x,20)
def env(n,a,r,shape=1.0):
    e=np.ones(n); na=int(a*SR); nr=int(r*SR)
    if na: e[:na]=np.linspace(0,1,na)**shape
    if nr: e[-nr:]*=np.linspace(1,0,nr)**shape
    return e
def norm(x,peak_db=-3.0):
    p=np.max(np.abs(x)); return x/p*10**(peak_db/20) if p>0 else x
def st(x,width=0.0,delay=0.0):
    if x.ndim==2: return x
    d=int(delay*SR); y=np.roll(x,d) if d else x
    return np.stack([x,(1-width)*x+width*y],1)
def loopfade(x,f=1.0):
    n=int(f*SR); y=x[:-n].copy(); y[:n]=y[:n]*np.linspace(0,1,n)[:,None]+x[-n:]*np.linspace(1,0,n)[:,None]; return y
REG=[]
def save(name,x,escena,frase,desc,peak=-3.0,cat='SFX'):
    x=norm(x,peak); x=st(x) if x.ndim==1 else x
    p=OUT/(name+'.wav'); tmp=OUT/(name+'.tmp.wav')
    wavfile.write(tmp,SR,x.astype(np.float32)); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(tmp),'-c:a','pcm_s24le',str(p)],check=True); tmp.unlink()
    m={'escena':escena,'frase':frase,'descripcion':desc,'tipo':'PROPIO_AUDIO_SINTETIZADO','categoria':cat,'autor':'AI Discovery Labs (síntesis por código, Claude)','derechos':'Propio; sin muestras ni música de terceros; uso libre en el canal','duracion_s':round(len(x)/SR,3)}
    (OUT/(name+'.json')).write_text(json.dumps(m,ensure_ascii=False,indent=1)); REG.append(name)
# --- impulse response plaza ---
def plaza():
    n=int(4.8*SR); tt=np.arange(n)/SR; L=[]
    for ch in range(2):
        w=rng.normal(0,1,n)*np.exp(-tt*6.9/3.6)
        w=np.concatenate([lp(w[:SR],9000),lp(w[SR:],4500)])
        ir=np.zeros(n); ir[0]=1.0
        for dly,g in [(0.021,.5),(0.034,.42),(0.057,.35),(0.081,.3),(0.12,.25),(0.17,.2)]:
            ir[int((dly+ch*0.003)*SR)]+=g*(1 if rng.random()>.5 else -1)
        ir+=0.25*w*(tt>0.03); L.append(ir)
    save('INTRO_plaza_inmensa_respuesta_impulso_IR',np.stack(L,1),'INTRO','La voz resuena en una plaza inmensa.','Respuesta al impulso sintética (RT60 ≈ 3.6 s, reflexiones tempranas) para reverberación por convolución de la locución de JC en Resolve/Fairlight o ffmpeg afir. No es música ni voz.',peak=-1,cat='HERRAMIENTA')
def drone():
    d=62; tt=t_(d); f0=36.71
    x=sum(a*np.sin(2*np.pi*f*(1+0.0015*np.sin(2*np.pi*0.07*tt+k))*tt) for k,(f,a) in enumerate([(f0,1),(f0*1.5,.5),(f0*2,.55),(f0*3,.18),(f0*4.01,.1)]))
    x*=0.75+0.25*np.sin(2*np.pi*tt/15)**2
    wind=lp(brown(len(tt)),400)*0.004
    y=np.stack([x+wind,np.roll(x,240)+wind[::-1]],1)
    save('INTRO_drone_solemne_60s_loop',loopfade(y,2),'INTRO','Un montaje terriblemente serio… cada vez que parece que el discurso va a terminar, vuelve a empezar con más fuerza.','Cama grave en re (36.7 Hz) con quintas y octavas, respiración lenta de 15 s; se repite sin cortes (loop de 60 s).',peak=-6,cat='CAMA')
def reloj():
    d=20; x=np.zeros(int(d*SR))
    for k in range(d):
        n=int((k+0.05)*SR); f=3200 if k%2==0 else 2500
        tk=t_(0.06); c=np.sin(2*np.pi*f*tk)*np.exp(-tk*90)+0.6*bp(rng.normal(0,1,len(tk)),1500,7000)*np.exp(-tk*160)
        x[n:n+len(tk)]+=c
    x+=lp(brown(len(x)),200)*0.0003
    save('INTRO_reloj_tic_tac_20s',x,'INTRO','El insoslayable paso del tiempo…','Tic-tac seco, un golpe por segundo durante 20 s (alterna dos tonos).')
def scratch():
    d=1.1; tt=t_(d); f=np.interp(tt,[0,.25,.45,.7,1.1],[300,1800,400,2200,80])
    ph=np.cumsum(f)/SR; x=np.sign(np.sin(2*np.pi*ph))*0.4+bp(rng.normal(0,1,len(tt)),800,6000)*0.6
    x=bp(x,200,8000)*env(len(tt),0.01,0.15)
    save('INTRO_corte_180_grados_rayon_disco',x,'INTRO','Corte de 180 grados. De golpe, toda la pantalla es Bob Ross dándole de comer a una ardillita.','Rayón tipo disco que corta el discurso solemne (1.1 s). Sintetizado.')
def tv_band(x,fc,width=1.0):
    f,tt,Z=signal.stft(x,fs=SR,nperseg=2048,noverlap=1536)
    c=np.interp(tt,np.arange(len(fc))/SR,fc)
    lf=np.log(np.maximum(f,1))[:,None]; lc=np.log(c)[None,:]
    Z*=np.exp(-((lf-lc)/(0.5*width))**2)
    _,y=signal.istft(Z,fs=SR,nperseg=2048,noverlap=1536); return y[:len(x)]
def whoosh(name,d,lo,hi,rev=False,esc='TRANS',fr='Transición entre bloques'):
    tt=t_(d); n=len(tt); out=tv_band(pink(n),np.geomspace(lo,hi,n))
    e=np.sin(np.pi*np.linspace(0,1,n))**2
    out*=e; out=out[::-1] if rev else out
    save(name,st(out,0.6,0.004),esc,fr,f'Barrido de aire {d:.1f} s ({lo}→{hi} Hz){" invertido" if rev else ""}.')
def impacto():
    tt=t_(2.5); f=np.interp(tt,[0,.3,2.5],[70,42,30]); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*1.6)
    x+=lp(rng.normal(0,1,len(tt)),900)*np.exp(-tt*18)*0.8
    save('TRANS_impacto_grave',x,'B02 / INTRO','Así que dije, ¿saben qué? Vamos a las grandes ligas.','Golpe grave con caída de tono (2.5 s).')
def riser():
    d=8; tt=t_(d); f=np.geomspace(120,2400,len(tt))
    x=0.5*np.sin(2*np.pi*np.cumsum(f)/SR)+bp(pink(len(tt)),300,9000)*np.linspace(0,1,len(tt))**2
    x*=np.linspace(0,1,len(tt))**1.5
    save('B02_subida_tension_8s',x,'B02','Un despliegue absolutamente desproporcionado para la tarea que estamos a punto de realizar.','Subida de tensión de 8 s que termina en seco (para cortar a silencio).')
def servidores():
    d=15; tt=t_(d); x=sum(a*np.sin(2*np.pi*f*tt) for f,a in [(60,.3),(120,.2),(180,.08),(240,.05)])
    x+=lp(brown(len(tt)),1200)*0.002+bp(rng.normal(0,1,len(tt)),2000,4000)*0.03
    for k in range(18):
        s=int(rng.uniform(0,d-0.2)*SR); tb=t_(0.07); x[s:s+len(tb)]+=0.15*np.sin(2*np.pi*rng.choice([880,1320,1760])*tb)*env(len(tb),.005,.02)
    save('B02_zumbido_servidores_15s',x,'B02','Entrené una red neuronal. Nueve capas ocultas.','Zumbido eléctrico, ventiladores y pitidos de computadora (15 s).',peak=-8)
def moneda():
    d=3.2; x=np.zeros(int(d*SR)); tt=t_(1.2)
    modes=[(3150,1),(5120,.6),(7630,.4),(9800,.25)]
    ping=sum(a*np.sin(2*np.pi*f*tt)*np.exp(-tt*(4+f/2000)) for f,a in modes)
    x[:len(tt)]+=ping
    for k,tb in enumerate(np.linspace(0.15,1.6,14)):
        s=int(tb*SR); g=0.25*(1-k/16); seg_=0.3*np.sin(2*np.pi*4200*t_(0.04))*np.exp(-t_(0.04)*120)
        x[s:s+len(seg_)]+=g*seg_
    s=int(1.9*SR); 
    for k,(dt,g) in enumerate([(0,1),(.12,.6),(.21,.35),(.27,.2),(.31,.12)]):
        q=int((1.9+dt)*SR); x[q:q+len(tt)]+=g*ping[:len(x)-q]*0.8
    save('B02_moneda_lanzada_aguila_o_sol',x,'B02','O sea que si en lugar de hacer todo esto hubiera sacado una moneda de mi bolsillo… Águila o sol.','Moneda: tintineo al lanzarla, giro y caída con rebotes (3.2 s).')
def brocha():
    d=15; x=np.zeros(int(d*SR)); tcur=0.2
    while tcur<d-1:
        L=rng.uniform(0.25,0.9); n=int(L*SR); tt=np.arange(n)/SR
        s=bp(rng.normal(0,1,n),900,6500)*(0.6+0.4*np.sin(2*np.pi*rng.uniform(5,11)*tt))**2
        e=np.sin(np.pi*tt/L)**0.7; k=int(tcur*SR); x[k:k+n]+=s*e*rng.uniform(.4,1)
        tcur+=L+rng.uniform(0.05,0.5)
    x+=lp(brown(len(x)),300)*0.0004
    save('B03_brocha_sobre_lienzo_15s',x,'B03 / B01','Dejar unos segundos de Bob hablando en voz baja mientras pinta.','Pinceladas sobre lienzo (ruido filtrado con ritmo irregular), 15 s. Sirve bajo la voz o en las escenas IA del caballete.',peak=-9)
def fogata():
    d=32; n=int(d*SR); x=lp(brown(n),300)*0.02+hp(pink(n),3000)*0.01
    times=np.cumsum(rng.exponential(1/14,int(d*25))); times=times[times<d-0.1]
    for tk in times:
        k=int(tk*SR); L=int(rng.uniform(0.003,0.03)*SR); e=np.exp(-np.arange(L)/(L/5))
        x[k:k+L]+=rng.uniform(.1,1)**2*bp(rng.normal(0,1,L),rng.uniform(800,2500),9000,2)*e
    y=np.stack([x,np.roll(x,800)],1)
    save('B04_fogata_crepitar_30s_loop',loopfade(y,2),'B04 / B09 / CREDITOS','Ahí, junto a una fogata… / Vuelve la fogata.','Crepitar de fuego sintetizado, 30 s en loop (no es grabación real).',peak=-6,cat='AMBIENTE')
def olas():
    d=32; n=int(d*SR); tt=np.arange(n)/SR; base=pink(n)
    envl=np.zeros(n); tcur=0
    while tcur<d:
        P=rng.uniform(6,9); k=int(tcur*SR); L=int(P*SR); u=np.linspace(0,1,L)
        e=np.where(u<0.35,(u/0.35)**2,np.exp(-(u-0.35)*4)); envl[k:k+L]+=e[:max(0,min(L,n-k))]; tcur+=P
    lo=lp(base,600)*(0.3+envl); hi=bp(base,1500,9000)*envl**2*0.6
    x=lo+hi; y=np.stack([x,np.roll(x,1500)],1)
    save('B07_B09_olas_mar_30s_loop',loopfade(y,2),'B07 / B09 / B13 / B15','Rocas. Mar abierto. Olas. / Y aparece el mar.','Olas rompiendo, ciclos de 6–9 s; 30 s en loop. Sintetizado.',peak=-6,cat='AMBIENTE')
def viento():
    d=32; n=int(d*SR); tt=np.arange(n)/SR
    fc=500+400*np.sin(2*np.pi*tt/11)+200*np.sin(2*np.pi*tt/3.7)
    out=tv_band(pink(n),fc,1.4)
    out*=0.6+0.4*np.sin(2*np.pi*tt/9)**2
    save('B10_viento_bosque_nevado_30s_loop',loopfade(np.stack([out,np.roll(out,3000)],1),2),'B07 / B10','empieza a hacer frío, empieza a nevar… / empezamos en un bosque nevado.','Viento con ráfagas suaves, 30 s en loop. Sintetizado.',peak=-8,cat='AMBIENTE')
def faro():
    d=9; x=np.zeros(int(d*SR))
    for s0 in (0.3,4.8):
        tt=t_(3.2); f=88*(1+0.004*np.sin(2*np.pi*5*tt))
        saw=signal.sawtooth(2*np.pi*np.cumsum(f)/SR)
        y=lp(saw,700)*env(len(tt),0.25,0.9,1.5); k=int(s0*SR); x[k:k+len(y)]+=y
    rev=signal.fftconvolve(x,np.exp(-t_(2.5)*3)*rng.normal(0,1,int(2.5*SR))*0.02)[:len(x)]
    save('B09_sirena_de_faro_niebla',x+rev,'B09','Un faro.','Dos toques graves de sirena de niebla (88 Hz) con eco. Sintetizado.')
def teclado():
    d=8; x=np.zeros(int(d*SR)); tc=0.2
    while tc<d-0.3:
        L=int(0.03*SR); c=bp(rng.normal(0,1,L),1500,8000)*np.exp(-np.arange(L)/(L/6)); k=int(tc*SR); x[k:k+L]+=c*rng.uniform(.5,1)
        tc+=rng.choice([rng.uniform(.06,.16),rng.uniform(.3,.6)],p=[.85,.15])
    save('B15_teclado_escribiendo_8s',x,'B15 / B04 / B17','Aparece una línea del prompt. / Así que busqué en la tabla…','Tecleo rápido durante 8 s, para el texto que se escribe en pantalla.')
def tonos():
    tt=t_(0.25); pop=np.sin(2*np.pi*np.interp(tt,[0,.25],[600,1400])*tt)*np.exp(-tt*30)
    save('UI_pop_aparece_dato',pop,'B04 / B06–B12','Cuando aparece un punto, ficha o etiqueta en pantalla.','Pop corto para cada dato que entra.')
    x=np.zeros(int(2.2*SR))
    for k in range(12):
        s=int(k*0.16*SR); b=np.sin(2*np.pi*(700+k*90)*t_(0.08))*np.exp(-t_(0.08)*40); x[s:s+len(b)]+=b
    save('UI_conteo_ascendente_12_tics',x,'B01 / B07 / B12','403 programas… / ¿En cuántos va a pintar una montaña?','Doce tics que suben de tono, para contadores.')
    tt=t_(1.4); ch=(np.sin(2*np.pi*1318.5*tt)*np.exp(-tt*5)*(tt<0.7)+np.sin(2*np.pi*1760*(tt-0.12))*np.exp(-(tt-0.12)*5)*(tt>0.12))
    save('B18_notificacion_mensajito',ch,'B18','Y nada más hace falta mandarles un mensajito.','Doble timbre de mensaje enviado (mi–la).')
    tt=t_(1.6); w=np.sin(2*np.pi*np.geomspace(15000,300,len(tt))*tt)*np.exp(-tt*3)*0.3+lp(rng.normal(0,1,len(tt)),200)*np.exp(-tt*10)
    save('B16_tele_que_se_apaga',w,'B16','Corte abrupto. Negro. Parece que terminó el video.','Chasquido y silbido de televisor que se apaga (1.6 s).')
    tt=t_(0.6); th=np.sin(2*np.pi*np.interp(tt,[0,.6],[140,60])*tt)*np.exp(-tt*14)+lp(rng.normal(0,1,len(tt)),1500)*np.exp(-tt*40)
    save('B02_sello_nada',th,'B02','Nada. / Nada. / Nada.','Golpe seco de sello para cada «Nada» (0.6 s).')
    tt=t_(0.3); cl=bp(rng.normal(0,1,len(tt)),2000,7000)*np.exp(-tt*80)+np.sin(2*np.pi*1200*tt)*np.exp(-tt*50)*0.5
    save('CREDITOS_clic_suscribir',cl,'CREDITOS','Botón de suscripción.','Clic de botón (0.3 s).')
    rt=lp(pink(int(30*SR)),3000)*0.02
    save('GEN_tono_de_sala_30s',rt,'Todas','Silencio. / Sin voz durante los primeros cuadros.','Tono de sala muy bajo para «silencios» sin hueco digital (30 s).',peak=-40,cat='AMBIENTE')
# --- música propia ---
def ks(f,d,decay=0.996):
    N=int(SR/f); buf=rng.uniform(-1,1,N); out=np.zeros(int(d*SR))
    for i in range(len(out)):
        out[i]=buf[i%N]; buf[i%N]=decay*0.5*(buf[i%N]+buf[(i+1)%N])
    return out
def nota(f,d,kind='piano'):
    tt=t_(d)
    if kind=='piano': return sum(a*np.sin(2*np.pi*f*h*tt)*np.exp(-tt*(1.2+h*0.9)) for h,a in [(1,1),(2,.5),(3,.25),(4,.12)])*env(len(tt),.005,.2)
    if kind=='pad': return sum(np.sin(2*np.pi*f*(1+dt)*tt) for dt in (-.003,0,.004))*env(len(tt),d*0.35,d*0.4)/3
def mtf(m): return 440*2**((m-69)/12)
def tranquila():
    bpm=72; beat=60/bpm; d=64*beat; x=np.zeros(int((d+3)*SR)); pad=np.zeros_like(x)
    prog=[[62,66,69],[57,61,64],[59,62,66],[55,59,62]]  # D A Bm G
    pent=[62,64,66,69,71,74,76,78]
    for bar in range(16):
        ch=prog[bar%4]; s=int(bar*4*beat*SR); p=sum(nota(mtf(m-12),4*beat+1,'pad') for m in ch); pad[s:s+len(p)]+=p*0.25
        for b in range(8):
            if rng.random()<0.55:
                m=rng.choice([q for q in pent if (q%12) in [c%12 for c in ch]] or pent)
                n_=nota(mtf(m),1.6,'piano')*rng.uniform(.25,.45); k=int((bar*4+b*0.5)*beat*SR); x[k:k+len(n_)]+=n_
    y=x+pad; L=y; R=np.roll(y,int(0.011*SR)); out=np.stack([L,R],1)[:int(d*SR)]
    save('MUSICA_propia_lienzo_tranquilo_53s_loop',loopfade(out,1.5),'B01 / B03 / B06–B08 / B13','Bob nos hacía compañía mientras pasaba de un lienzo en blanco a un hermoso paisaje.','Composición propia en re mayor (72 BPM, D–A–Bm–G) con piano sintético y colchón suave. Generada por código, sin melodías de terceros.',peak=-8,cat='MUSICA_PROPIA')
def emotiva():
    bpm=60; beat=1.0; prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
    d=16*4*beat; x=np.zeros(int((d+4)*SR))
    for bar in range(16):
        ch=prog[bar%4]
        for b,m in enumerate([ch[0]-12,ch[1],ch[2],ch[1]+12]):
            n_=nota(mtf(m),3.5,'piano')*(0.5 if b==0 else 0.3); k=int((bar*4+b)*beat*SR); x[k:k+len(n_)]+=n_
        p=sum(nota(mtf(m),4.5,'pad') for m in ch); k=int(bar*4*beat*SR); x[k:k+len(p)]+=p*0.18
    out=np.stack([x,np.roll(x,500)],1)[:int(d*SR)]
    save('MUSICA_propia_cinco_anios_final_64s',out,'B17 / B18 / CREDITOS','¿A quién conociste en esos cinco años?','Composición propia en la menor (60 BPM, Am–F–C–G), piano sintético lento con colchón. Generada por código.',peak=-8,cat='MUSICA_PROPIA')
def marcha():
    d=46; x=np.zeros(int(d*SR)); tt=t_(d)
    for k,(s0,ch) in enumerate([(0,[38,45,50]),(8,[38,45,50]),(16,[36,43,48]),(24,[41,48,53]),(32,[43,50,55]),(40,[38,45,50])]):
        for m in ch:
            L=8.5; tl=t_(L); f=mtf(m); saw=signal.sawtooth(2*np.pi*f*tl)+signal.sawtooth(2*np.pi*f*1.003*tl)
            y=lp(saw,350+250*k/5)*env(len(tl),2.5,3,1.2)*(0.5+k*0.1); q=int(s0*SR); x[q:q+len(y)]+=y[:len(x)-q]
        for hit in (s0,s0+4):
            tl=t_(2); y=np.sin(2*np.pi*np.interp(tl,[0,2],[75,48])*tl)*np.exp(-tl*2.2)*(0.7+k*0.08); q=int(hit*SR); x[q:q+len(y)]+=y[:len(x)-q]
    save('INTRO_marcha_solemne_propia_46s',np.stack([x,np.roll(x,700)],1),'INTRO','Cada vez que parece que el discurso va a terminar, vuelve a empezar con más fuerza.','Composición propia: acordes graves tipo metal que crecen cada 8 s con golpes de timbal; 46 s. Generada por código.',peak=-6,cat='MUSICA_PROPIA')
if __name__=='__main__':
    for f in (plaza,drone,reloj,scratch,lambda:whoosh('TRANS_whoosh_corto',0.8,300,6000),lambda:whoosh('TRANS_whoosh_largo',2.2,150,9000),lambda:whoosh('TRANS_whoosh_inverso',1.4,200,7000,True),impacto,riser,servidores,moneda,brocha,fogata,olas,viento,faro,teclado,tonos,tranquila,emotiva,marcha):
        f(); print(len(REG),flush=True)
