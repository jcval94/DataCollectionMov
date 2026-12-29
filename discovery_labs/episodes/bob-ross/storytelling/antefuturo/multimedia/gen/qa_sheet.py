import sys,subprocess,json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
files=[Path(f) for f in sys.argv[2:]]; out=sys.argv[1]
TW,TH=420,236; rows=[]
for f in files:
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)],capture_output=True,text=True).stdout)
    fr=[]
    for p in (0.2,0.55,0.92):
        r=subprocess.run(['ffmpeg','-v','error','-ss',str(dur*p),'-i',str(f),'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True)
        from io import BytesIO
        fr.append(Image.open(BytesIO(r.stdout)).convert('RGB').resize((TW,TH)))
    rows.append((f.stem,fr))
S=Image.new('RGB',(TW*3,(TH+24)*len(rows)),(255,255,255)); d=ImageDraw.Draw(S)
for k,(n,fr) in enumerate(rows):
    d.text((4,k*(TH+24)+4),n,fill=(0,0,0))
    for j,im in enumerate(fr): S.paste(im,(j*TW,k*(TH+24)+24))
S.save(out,quality=78)
