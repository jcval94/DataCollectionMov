"""BR-03 O1. Reproduce the frozen descriptive analysis without network or dependencies."""
import csv
import gzip
import io
import hashlib
import html
import itertools
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[2]
sys.path.insert(0, str(EPISODE))
from run import load, FEATURES  # fixed Bronze and canonical OR ontology

ZERO_IDS = {"S09E10", "S15E04", "S26E10"}
ERAS = (("01–10", range(1, 11)), ("11–20", range(11, 21)), ("21–31", range(21, 32)))
PROTOCOL_SHA = "2048d82b63df3539733fdaf9cf822efa2d7dc7773ce8ab4a1bad116fd5bb8190"

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def wilson(k, n):
    if not n: return [None, None]
    p, z = k / n, 1.959963984540054
    d = 1 + z*z/n
    m = (p + z*z/(2*n))/d
    h = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [max(0., m-h), min(1., m+h)]

def summarize(rows, keys, field):
    n = len(rows)
    sets = [frozenset(k for k in keys if r[field][k]) for r in rows]
    counts = {k: sum(k in s for s in sets) for k in keys}
    distances = [1-len(a&b)/len(a|b) if a|b else 0. for a,b in itertools.combinations(sets,2)]
    return dict(n=n, pairs=len(distances), counts=counts,
                prevalence={k:counts[k]/n if n else None for k in keys},
                wilson={k:wilson(counts[k],n) for k in keys},
                mean_indicators=sum(map(len,sets))/n if n else None,
                distinct_profiles=len(set(sets)),
                diversity=math.fsum(distances)/len(distances) if distances else None)

def calculate():
    assert sha(HERE/"PROTOCOL.md")==PROTOCOL_SHA
    rows, raw_sha = load()
    host = [r for r in rows if not r["guest"]]
    guest = [r for r in rows if r["guest"]]
    assert (len(rows),len(host),len(guest))==(403,381,22)
    assert {r["id"] for r in host if not any(r["flags"].values())}==ZERO_IDS
    raw = [k for k in rows[0]["flags"] if k not in {"GUEST","DIANE_ANDRE","STEVE_ROSS"}]
    assert len(raw)==64
    result={"schema":"br03-o1-descriptive-v1","source_sha256":raw_sha,
            "protocol_sha256":PROTOCOL_SHA,"zero_ids":sorted(ZERO_IDS),
            "gate":"O1_DESCRIPTIVE_ONLY; HF-02 PENDING; O2/O3 NOT ACTIVATED",
            "groups":{}}
    for pop, group in (("host",host),("host378",[r for r in host if r["id"] not in ZERO_IDS]),("guest",guest)):
        result["groups"][pop]={}
        for rep, keys, field in (("families",list(FEATURES),"motifs"),("raw64",raw,"flags")):
            seasons={str(t):summarize([r for r in group if r["season"]==t],keys,field) for t in range(1,32)}
            eras={label:summarize([r for r in group if r["season"] in ss],keys,field) for label,ss in ERAS}
            result["groups"][pop][rep]={"seasons":seasons,"eras":eras,"overall":summarize(group,keys,field)}
    return result

def csv_text(r):
    import io
    buffer=io.StringIO(newline="")
    w=csv.writer(buffer,lineterminator="\n")
    w.writerow(["population","representation","level","period","n","pairs","motif","count","prevalence","wilson_low","wilson_high","mean_indicators","distinct_profiles","mean_jaccard"])
    for pop,reps in r["groups"].items():
        for rep,v in reps.items():
            for level, periods in (("season",v["seasons"]),("era",v["eras"]),("overall",{"all":v["overall"]})):
                for p,d in periods.items():
                    for k,c in d["counts"].items():
                        w.writerow([pop,rep,level,p,d["n"],d["pairs"],k,c,d["prevalence"][k],*d["wilson"][k],d["mean_indicators"],d["distinct_profiles"],d["diversity"]])
    return buffer.getvalue()

def render(r):
    f=r["groups"]["host"]["families"]
    seasons=f["seasons"]; eras=f["eras"]
    esc=html.escape
    labels=list(FEATURES)
    def shade(p):
        # Fixed zero-to-one scale; text remains dark on light blue.
        return "#%02x%02x%02x"%(round(247-118*p),round(250-58*p),round(252-14*p))
    hdr="".join(f"<th scope='col'>{i:02}</th>" for i in range(1,32))
    heat=""
    for k in labels:
        heat+=f"<tr><th scope='row'>{esc(k)}</th>"
        for i,d in seasons.items():
            p=d["prevalence"][k]
            heat+=f"<td style='background:{shade(p)}' title='S{i}: {d['counts'][k]}/{d['n']}'>{p:.0%}</td>"
        heat+="</tr>"
    et="".join("<tr><th scope='row'>"+esc(k)+"</th>"+"".join(f"<td>{d['counts'][k]}/{d['n']} ({d['prevalence'][k]:.1%})</td>" for d in eras.values())+f"<td>{100*(list(eras.values())[-1]['prevalence'][k]-list(eras.values())[0]['prevalence'][k]):+.1f} pp</td></tr>" for k in labels)
    diversity=""
    for i,d in seasons.items():
        d2=r["groups"]["host378"]["families"]["seasons"][i]
        raw=r["groups"]["host"]["raw64"]["seasons"][i]
        diversity+=f"<tr><th scope='row'>S{int(i):02}</th><td>{d['n']}</td><td>{d['diversity']:.3f}<meter min='0' max='1' value='{d['diversity']}'></meter></td><td>{d2['diversity']:.3f}</td><td>{raw['diversity']:.3f}</td></tr>"
    return f"""<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BR-03 · Repertorio por temporada</title>
<link rel="stylesheet" href="../../../../../shared/visualization/adl-visual.css"><style>body{{font:16px/1.55 system-ui;color:#173332;background:#fafaf7;margin:0}}main{{max-width:1100px;margin:auto;padding:18px}}h1,h2{{line-height:1.2}}.scroll{{overflow:auto;border:1px solid #cbd5d1}}table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}td,th{{padding:.5em;border-bottom:1px solid #d2ddd8;text-align:right;white-space:nowrap}}th:first-child{{text-align:left}}meter{{width:5em;margin-left:.5em;vertical-align:middle}}a{{color:#135c69}}.note{{background:#e9f2ed;padding:1em;border-left:4px solid #436d5b}}</style><main>
<p>AI Discovery Labs / Bob Ross / O1 DESCRIPTIVO, DRAFT</p><h1>¿Cambió el repertorio de paisajes?</h1><p>Después de su servicio militar y su estancia en Alaska, Ross trasladó su técnica de paisaje a un formato televisivo. Los motivos registrados en 31 temporadas (1983–1994) permiten contrastar cambios de repertorio, no de técnica artística.</p>
<p class="note"><strong>Resumen:</strong> 381 episodios del anfitrión; 22 invitados separados. Se fijaron tres eras consecutivas antes de comparar. Nubes: {eras["01–10"]["counts"]["nubes"]}/{eras["01–10"]["n"]} ({eras["01–10"]["prevalence"]["nubes"]:.1%}) frente a {eras["21–31"]["counts"]["nubes"]}/{eras["21–31"]["n"]} ({eras["21–31"]["prevalence"]["nubes"]:.1%}). La diversidad media entre pares de cada era sube de {eras["01–10"]["diversity"]:.3f} a {eras["21–31"]["diversity"]:.3f}; la dirección persiste con etiquetas crudas y al retirar los tres ceros. Cada celda representa presencia registrada, no cantidad de objetos; no se infiere técnica ni causalidad.</p>
<h2>BR-03 · 31 temporadas × 12 familias</h2><p>Azul más intenso = mayor porcentaje. El n de cada temporada está en la primera fila; cada celda muestra su porcentaje, con conteos exactos en CSV.</p>
<div class="scroll" tabindex="0" aria-label="Tabla desplazable de temporadas"><table><thead><tr><th>Motivo / temporada</th>{hdr}</tr><tr><th>n anfitrión</th>{''.join(f'<td>{d["n"]}</td>' for d in seasons.values())}</tr></thead><tbody>{heat}</tbody></table></div>
<h2>Tres eras fijadas de antemano</h2><div class="scroll" tabindex="0"><table><thead><tr><th>Motivo</th>{''.join(f'<th>S{esc(k)}</th>' for k in eras)}<th>Última − primera</th></tr></thead><tbody>{et}</tbody></table></div><p>Las diferencias son descriptivas en puntos porcentuales, no pruebas de quiebre.</p>
<h2>Diversidad de perfiles dentro de temporada</h2><p>Distancia Jaccard promedio entre pares: 0 = idénticos, 1 = sin rasgos presentes en común. Comparar las mismas temporadas con/sin tres ceros, y etiquetas crudas frente a 12 familias. Escala fija 0–1. Los indicadores de marcos y redundancias influyen en raw64.</p>
<div class="scroll" tabindex="0"><table><thead><tr><th>Temporada</th><th>n</th><th>12 familias</th><th>sin tres ceros</th><th>64 etiquetas</th></tr></thead><tbody>{diversity}</tbody></table></div>
<p><a href="season_era.csv.gz" download>Descargar todos los conteos/intervalos CSV</a> · <a href="results.json.gz" download>Resultados JSON</a> · <a href="../../visualization/atlas/index.html">Atlas de episodios</a> · <a href="../../CONTEXT_BRIEF.md">Fuentes de contexto</a></p><p>Fuente: FiveThirtyEight/Walt Hickey, CC BY 4.0, SHA {r['source_sha256']}. Intervalos Wilson del CSV: referencia binomial descriptiva, no incertidumbre de producción. QA navegador pendiente: no se publica ni modifica el lector. HF-02 PENDING.</p></main></html>"""

def main(check=False):
    r=calculate()
    def gz(text):
        buf=io.BytesIO()
        with gzip.GzipFile(fileobj=buf,mode="wb",filename="",mtime=0) as out:
            out.write(text.encode())
        return buf.getvalue()
    outputs={"results.json.gz":gz(json.dumps(r,ensure_ascii=False,separators=(",",":"))+"\n"),
             "season_era.csv.gz":gz(csv_text(r)),
             "index.html":render(r).encode()}
    outputs["manifest.json"]=(json.dumps({"question_id":"BR-03","status":"O1_DRAFT","source_sha256":r["source_sha256"],"protocol_sha256":PROTOCOL_SHA,"code_sha256":sha(Path(__file__)),"outputs":{k:hashlib.sha256(v).hexdigest() for k,v in outputs.items()}},indent=2)+"\n").encode()
    for name,body in outputs.items():
        path=HERE/name
        if check: assert path.read_bytes()==body, name
        else: path.write_bytes(body)
    return r

if __name__=="__main__":
    main("--check" in sys.argv)
