#!/usr/bin/env python3
"""Build a one-page learning brief and a seekable, chaptered Spanish MP3 from JSON."""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile, wave
from pathlib import Path
from urllib.parse import urlparse
from xml.sax.saxutils import escape
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from pypdf import PdfReader

INK="#142831"
MUTED="#425961"
DARK="#12323A"
TEAL="#167C78"
CREAM="#F6F2E8"
PAPER="#FFFDF8"
LINE="#DDE7E3"
BLUE="#135A65"
GOLD="#F4CE87"

def validate(d):
    assert re.fullmatch(r"[A-Za-z0-9_-]{1,40}",d["id"]), "ID no válido"
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}",d["cutoff"])
    assert len(d["audio"]) == 6, "capítulos: anzuelo, datos, chisme, prueba, debate, decisión"
    words=sum(len(x["text"].split()) for x in d["audio"])
    assert 560 <= words <= 1000, f"locución: {words} palabras"
    assert len(d["preview"])==2
    assert len(d["chart"].get("groups",[]))==2 or d["chart"].get("readout"), "dos conteos o hallazgo cualitativo"
    assert 4<=len(d["sources"])<=8 and d["chisme"] and d["debate"]
    for g in d["chart"].get("groups",[]):
        assert type(g["positive"]) is int and type(g["total"]) is int
        assert 0<=g["positive"]<=g["total"] and g["total"]>0
    for l in d["sources"]+d["preview"]:
        assert urlparse(l["url"]).scheme=="https" and urlparse(l["url"]).hostname
    return words

def ffprobe(path):
    return json.loads(subprocess.check_output(["ffprobe","-v","error","-show_format","-show_streams","-show_chapters","-of","json",str(path)]))
def run(cmd):
    r=subprocess.run(cmd,check=False,capture_output=True,text=True)
    if r.returncode:
        raise RuntimeError(" ".join(map(str,cmd[:4]))+"\n"+r.stderr[-3500:])

def make_audio(d,out,model):
    with tempfile.TemporaryDirectory(prefix="voz-",dir=out.parent) as tmp:
        tmp=Path(tmp)
        # Batch synthesis: Piper loads the model once. Each paragraph gives us seek markers.
        stdin="".join(" ".join(p["text"].split())+"\n" for p in d["audio"])
        cmd=[sys.executable,"-m","piper","--model",str(model),"--output-dir",str(tmp),"--sentence-silence","0.23"]
        env=dict(os.environ, XDG_DATA_HOME=str(tmp),OMP_NUM_THREADS="2")
        r=subprocess.run(cmd,input=stdin,encoding="utf-8",check=False,capture_output=True,env=env)
        if r.returncode: raise RuntimeError(r.stderr[-2500:])
        waves=sorted(tmp.glob("*.wav"),key=lambda p:int(p.stem))
        assert len(waves)==len(d["audio"]), f"{len(waves)} capítulos sintetizados"
        meta=[";FFMETADATA1",f"title={d['title'].replace(chr(10),' ')}","album=AI Discovery Labs","artist=Jake / narración sintética","language=spa"]
        starts=[]
        cursor=0
        with wave.open(str(tmp/"full.wav"),"wb") as combined:
            for ix,f in enumerate(waves):
                with wave.open(str(f),"rb") as w:
                    if ix==0:
                        spec=(w.getnchannels(),w.getsampwidth(),w.getframerate())
                        combined.setnchannels(spec[0]);combined.setsampwidth(spec[1]);combined.setframerate(spec[2])
                    assert spec==(w.getnchannels(),w.getsampwidth(),w.getframerate())
                    starts.append(cursor/spec[2]); n=w.getnframes()
                    combined.writeframes(w.readframes(n)); cursor+=n
                    if ix+1<len(waves):
                        gap=round(spec[2]*0.38)
                        combined.writeframes(bytes(gap*spec[0]*spec[1]));cursor+=gap
        dur=cursor/spec[2]
        # Keep natural pace unless required to fit roughly six minutes.
        pace=min(1.13,max(0.92,dur/360)) if not 340<=dur<=380 else 1
        for i,(chapter,start) in enumerate(zip(d["audio"],starts)):
            end=starts[i+1] if i+1<len(starts) else dur
            assert "=" not in chapter["title"] and "\n" not in chapter["title"]
            meta.extend(["[CHAPTER]","TIMEBASE=1/1000",f"START={round(1000*start/pace)}",f"END={round(1000*end/pace)}",f"title={chapter['title']}"])
        (tmp/"meta.txt").write_text("\n".join(meta)+"\n",encoding="utf-8")
        run(["ffmpeg","-y","-hide_banner","-loglevel","error","-i",str(tmp/"full.wav"),"-f","ffmetadata","-i",str(tmp/"meta.txt"),"-map","0:a","-map_metadata","1","-map_chapters","1","-af",f"atempo={pace:.5f},loudnorm=I=-16:TP=-1.5:LRA=8","-ar","44100","-ac","1","-c:a","libmp3lame","-b:a","80k","-id3v2_version","3",str(out)])
    p=ffprobe(out)
    actual=float(p["format"]["duration"])
    assert 290<=actual<=425, f"duración fuera del alcance: {actual:.1f} segundos"
    assert p["streams"][0]["codec_name"]=="mp3" and len(p["chapters"])==len(d["audio"])
    assert [x["tags"]["title"] for x in p["chapters"]]==[x["title"] for x in d["audio"]]
    starts=[float(x["start_time"]) for x in p["chapters"]]
    assert starts[0]==0 and all(a<b for a,b in zip(starts,starts[1:])) and starts[-1]<actual
    run(["ffmpeg","-v","error","-xerror","-i",str(out),"-f","null","-"])
    for frac,tempo in [(0.12,1),(0.55,1.25),(0.86,1)]:
        run(["ffmpeg","-v","error","-xerror","-ss",f"{actual*frac:.3f}","-i",str(out),"-t","1","-af",f"atempo={tempo}","-f","null","-"])
    return p

def make_pdf(d,out,probe):
    W,H=420,846
    c=Canvas(str(out),pagesize=(W,H),invariant=1)
    c.setTitle(d["title"].replace("\n"," "));c.setAuthor("AI Discovery Labs")
    def rect(x,y,w,h,col,r=0):
        c.setFillColor(HexColor(col))
        if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
        else:c.rect(x,H-y-h,w,h,fill=1,stroke=0)
    def tx(s,x,y,w,size=13,col=INK,bold=False,leading=None,allow_markup=False):
        p=Paragraph(s if allow_markup else escape(s).replace("\n","<br/>"),ParagraphStyle("p",fontName="Helvetica-Bold" if bold else "Helvetica",fontSize=size,leading=leading or size*1.24,textColor=HexColor(col),spaceAfter=0))
        _,h=p.wrap(w,H)
        assert 0<=y and y+h<=H-5, (s,y,h)
        p.drawOn(c,x,H-y-h)
        return h
    def pill(s,x,y,w,url=None):
        h=29
        rect(x,y,w,h,LINE,7)
        tx(s,x+8,y+7,w-16,10.7,BLUE,True)
        if url:c.linkURL(url,(x,H-y-h,x+w,H-y),relative=0,thickness=0)
    def aud_time(t):
        sec=int(float(t));return f"{sec//60}:{sec%60:02d}"
    rect(0,0,W,H,PAPER)
    rect(0,0,W,165,DARK)
    rect(25,22,18,4,GOLD,2)
    tx(d["eyebrow"],51,17,340,10.5,GOLD,True)
    h=tx(d["title"],25,42,368,34,"#FFFFFF",True,35)
    assert h<=70
    h=tx(d["intro"],25,117,369,13.2,"#F0F5F3",False,15.5); assert h<=47
    tx("01   QUÉ CUENTA EL ARCHIVO",25,180,370,10.8,TEAL,True)
    h=tx(d["dataset"],25,198,370,14,INK,False,17);assert h<=68
    tx("02   MIRA ANTES DE ELEGIR",25,263,370,10.8,TEAL,True)
    for i,p in enumerate(d["preview"]):
        x=25+189*i
        rect(x,283,181,111,CREAM,9)
        ht=tx(p["title"],x+10,293,161,12.6,INK,True,14.4);assert ht<=29
        ht=tx(p["note"],x+10,324,161,11.4,MUTED,False,13);assert ht<=26
        tx(p["tag"],x+10,351,161,10.7,TEAL,True)
        tx("Abrir reproducción original",x+10,372,161,10.5,BLUE,True)
        c.linkURL(p["url"],(x,H-394,x+181,H-283),relative=0,thickness=0)
    tx(d["chart"]["title"],25,410,370,15,INK,True)
    if not d["chart"].get("groups"):
        rect(25,437,370,55,LINE,9)
        t=tx(d["chart"]["readout"],36,446,348,13,INK,False,15);assert t<=45
    for i,g in enumerate(d["chart"].get("groups",[])):
        y=441+33*i
        tx(g["label"],25,y,124,12,INK,True)
        rect(140,y+4,162,9,LINE,4)
        px=162*g["positive"]/g["total"]
        if px:rect(140,y+4,px,9,TEAL,4 if px>8 else 0)
        else:rect(140,y+3,2,12,TEAL,1)
        tx(f"{g['positive']} de {g['total']}",313,y-2,79,14,TEAL,True)
    ht=tx(d["chart"]["limit"],25,501,369,11.5,MUTED,False,14);assert ht<=28
    rect(25,537,370,121,CREAM,10)
    tx("03   EL CHISMECITO Y EL DEBATE",35,547,349,10.8,TEAL,True)
    h=tx(d["chisme"],35,566,350,12.2,INK,False,14.4);assert h<=44
    h=tx(d["debate"],35,610,350,12.2,INK,False,14.4);assert h<=44
    rect(25,671,370,57,DARK,10)
    tx("TU ÚNICA DECISIÓN",35,678,349,9.8,GOLD,True)
    h=tx(d["decision"],35,695,349,14.2,"#FFFFFF",True,16.2);assert h<=33
    serial=probe.get("chapters",[]) if probe else []
    tx(("MP3   ·   "+aud_time(round(float(probe["format"]["duration"])))+"    |    chismecito "+aud_time(serial[2]["start_time"])+"    |    IA "+aud_time(serial[4]["start_time"])) if len(serial)>=5 else "Escucha el MP3 y vuelve a la ficha al final.",25,737,370,10.5,TEAL,True)
    # Compact Source row: a separate clickable target for each primary reference.
    for i,src in enumerate(d["sources"]):
        widths=[128,120,114,0]
        row=i//3; col=i%3; x=[25,151,275][col]; w=[119,117,120][col]
        small=10.0
        tx(src["label"],x,758+18*row,w,small,BLUE,True)
        c.linkURL(src["url"],(x,H-774-18*row,x+w,H-756-18*row),relative=0,thickness=0)
    tx(d["status"],25,814,370,9.2,MUTED)
    tx("Corte: "+d["cutoff"],25,829,370,8.5,MUTED)
    c.showPage();c.save()
    p=PdfReader(out)
    p0=p.pages[0]
    assert len(p.pages)==1 and "\u0000" not in p0.extract_text()
    assert len(p0["/Annots"])==len(d["sources"])+len(d["preview"])
    return {"pages":len(p.pages),"links":len(p0["/Annots"]),"mobile_size":[W,H]}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("source",type=Path,nargs="?")
    ap.add_argument("--write-template",type=Path,help="exporta el manifiesto real de ejemplo y termina")
    ap.add_argument("--out",type=Path,default=Path("discovery_labs/output/learning"))
    ap.add_argument("--model",type=Path)
    ap.add_argument("--pdf-only",action="store_true")
    a=ap.parse_args()
    if a.write_template:
        if a.write_template.exists(): ap.error("El manifiesto de destino ya existe")
        a.write_template.write_text(EXAMPLE,encoding="utf-8")
        return
    d=json.loads(a.source.read_text(encoding="utf-8") if a.source else EXAMPLE)
    if not __debug__:
        ap.error("No ejecutar con -O: desactiva controles de manifest y salida.")
    words=validate(d)
    a.out.mkdir(parents=True,exist_ok=True)
    p=a.out/f"{d['id']}_audio.mp3"; f=a.out/f"{d['id']}_ficha.pdf"
    if not a.pdf_only and not a.model: ap.error("Se necesita --model para sintetizar el MP3")
    speech_sha256=hashlib.sha256(json.dumps(d["audio"],sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    receipt=a.out/"qa.json"
    if a.pdf_only and p.exists():
        prior=json.loads(receipt.read_text(encoding="utf-8")) if receipt.exists() else {}
        digest=hashlib.sha256(p.read_bytes()).hexdigest()
        if prior.get("speech_sha256")!=speech_sha256 or prior.get("audio_sha256")!=digest:
            ap.error("El MP3 existente no está verificado para esta narración; elige otra carpeta o vuelve a generar el audio.")
        audio=ffprobe(p)
    else:
        audio={} if a.pdf_only else make_audio(d,p,a.model.resolve())

    sheet=make_pdf(d,f,audio)
    for item in [p,f]:
        if item.exists():
            assert item.stat().st_size<5*1024*1024, f"{item.name} supera los 5 MiB"
    info={"source_sha256":hashlib.sha256(a.source.read_bytes() if a.source else EXAMPLE.encode("utf-8")).hexdigest(),"speech_sha256":speech_sha256,"narration_words":words,"duration":round(float(audio.get('format',{}).get('duration',0)),2),"chapters":[(c.get("tags",{}).get("title"),float(c["start_time"])) for c in audio.get("chapters",[])],"sheet":sheet,"output_bytes":{x.name:x.stat().st_size for x in [p,f] if x.exists()}}
    if p.exists():
        info["audio_sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
    (a.out/"qa.json").write_text(json.dumps(info,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(info,ensure_ascii=False,indent=2))
EXAMPLE = Path(__file__).with_name("ross.example.json").read_text(encoding="utf-8")

if __name__=="__main__":
    main()
