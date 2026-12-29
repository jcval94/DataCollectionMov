"""Divide el guion en INTRO, B01–B18 y CREDITOS y estima segundos (2.5 palabras/s de locución + 2 s por indicación de montaje; B16 = 3 s)."""
import re, json, sys
from pathlib import Path
import os
G=Path(os.environ.get('ROSS_GUION',Path(__file__).resolve().parents[2]/'guion.md')).read_text(encoding='utf-8')
def escenas():
    parts=re.split(r'^(## .+|\*\*\d+\*\*)\s*$',G,flags=re.M)
    cur='CABECERA'; buf={}
    order=[]
    for p in parts:
        if re.fullmatch(r'## Introducción',p.strip()): cur='INTRO'
        elif re.fullmatch(r'## Créditos',p.strip()): cur='CREDITOS'
        elif re.fullmatch(r'\*\*(\d+)\*\*',p.strip()): cur='B%02d'%int(p.strip('* \n'))
        elif p.startswith('## '): continue
        else:
            buf.setdefault(cur,'');buf[cur]+=p
            if cur not in order: order.append(cur)
    out=[]
    for k in order:
        if k=='CABECERA': continue
        lines=[l.strip() for l in buf[k].splitlines() if l.strip()]
        ind=[l.strip('*') for l in lines if l.startswith('*') and l.endswith('*')]
        voz=[l for l in lines if not (l.startswith('*') and l.endswith('*'))]
        words=sum(len(l.split()) for l in voz)
        sec=round(words/2.5+2*len(ind)) if k!='B16' else 3
        out.append(dict(id=k,palabras=words,indicaciones=ind,frases=voz,segundos_estimados=sec))
    return out
if __name__=='__main__':
    E=escenas(); tot=sum(e['segundos_estimados'] for e in E)
    for e in E: print(e['id'],e['palabras'],len(e['indicaciones']),e['segundos_estimados'])
    print('total',tot,'s',tot/60)
