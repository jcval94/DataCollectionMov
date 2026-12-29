import subprocess,json,re,sys
from pathlib import Path
from PIL import Image, ImageDraw
D=Path(sys.argv[1]) if len(sys.argv)>1 else Path('salida_biblioteca/05_propios_audio'); res={}; tiles=[]
for f in sorted(list(D.glob('*.wav'))+list(D.glob('*.flac'))):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(f),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-?[\d.]+) LUFS',r); P=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)],capture_output=True,text=True).stdout)
    info=subprocess.run(['ffprobe','-v','error','-show_entries','stream=sample_rate,channels,bits_per_raw_sample,codec_name','-of','json',str(f)],capture_output=True,text=True).stdout
    s=json.loads(info)['streams'][0]
    png=Path(__import__('tempfile').gettempdir())/(f.stem+'.png'); subprocess.run(['ffmpeg','-y','-v','error','-i',str(f),'-lavfi','showspectrumpic=s=600x160:legend=0:mode=combined:scale=log',str(png)])
    res[f.name]={'lufs_integrado':float(I[-1]) if I else None,'pico_real_dbtp':float(P[-1]) if P else None,'duracion_s':round(dur,3),'muestreo':int(s['sample_rate']),'canales':s['channels'],'codec':s['codec_name']}
    tiles.append((f.stem,png))
S=Image.new('RGB',(1200,(180)*((len(tiles)+1)//2)),(255,255,255)); d=ImageDraw.Draw(S)
for k,(n,p) in enumerate(tiles):
    x=(k%2)*600; y=(k//2)*180; S.paste(Image.open(p).convert('RGB').resize((600,160)),(x,y+18)); d.text((x+4,y+2),n[:70],fill=(0,0,0))
S.save(sys.argv[2] if len(sys.argv)>2 else 'espectrogramas.jpg',quality=80)
json.dump(res,open(sys.argv[3] if len(sys.argv)>3 else 'audio_qa.json','w'),indent=1,ensure_ascii=False)
for k,v in res.items(): print(k,v['duracion_s'],v['lufs_integrado'],v['pico_real_dbtp'])
