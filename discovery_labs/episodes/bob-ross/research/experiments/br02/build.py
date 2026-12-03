#!/usr/bin/env python3
"""Build a data-only review of manually curated BR-02 evidence; no fitting."""
from __future__ import annotations
import argparse
import csv
import hashlib
import html
import io
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[2]
BASE = "77af440ab8efb83ef2e7fe7957412589c985b298"
PIN = {
    "data/elements-by-episode.csv": "42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf",
    "research/visualization/atlas/data/atlas.json": "7013d93e2df3a22412db774f24045f0e3a658e171448d8f2c1bbf0d948bac466",
    "research/execution_registry.json": "d0bfbee7267d1f3e384bd87ccf4dde7b33e4bfa9f85327a5a8d91231a2bf5615",
}
GRADES = {"A1": 1, "A2": 1, "B1": 2, "B2": 2, "C1": 3, "C2": 3}
NAMES = {1: "Referente documental", 2: "Compatibilidad geográfica", 3: "Hipotético / no identificado"}
AUTH = {"GUEST", "STEVE_ROSS", "DIANE_ANDRE"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_gate(reg):
    require(reg["approval"] == "PENDING" and reg["HF02"] == "PENDING"
            and reg["O2_future_activation"] == "BLOCKED_PENDING_HF02"
            and reg["O3"] == "CONDITIONAL_ALL" and reg["audiovisual"] == "BLOCKED",
            "Gate changed; review explicitly before building.")


def validate_inputs(atlas, raw, candidates, sources):
    by_id = {e["id"]: e for e in atlas["episodes"]}
    raw_by_id = {r["EPISODE"]: r for r in raw}
    expected = {f"S{s:02}E{e:02}" for s in range(1, 32) for e in range(1, 14)}
    require(len(raw) == len(raw_by_id) == len(by_id) == len(atlas["episodes"]) == 403
            and set(by_id) == set(raw_by_id) == expected, "Roster mismatch")
    require(atlas["datasetHash"] == PIN["data/elements-by-episode.csv"], "Atlas source mismatch")
    require(sum(r["GUEST"] == "0" for r in raw) == 381, "Host population mismatch")
    tags = set(raw[0]) - AUTH - {"EPISODE", "TITLE"}
    require(len(tags) == 64, "Unexpected tag dictionary")
    for ident, r in raw_by_id.items():
        e = by_id[ident]
        require(all(r[t] in {"0", "1"} for t in tags | AUTH), "Invalid binary")
        require((r["GUEST"] == "0") == (e["author"] == "host"), "Host mismatch " + ident)
        require(r["TITLE"].strip('"') == e["title"], "Title mismatch " + ident)
        require(set(e["tags"]) == {t for t in tags if r[t] == "1"}, "Tags mismatch " + ident)
    source_by = {s["id"]: s for s in sources}
    require(len(source_by) == len(sources), "Duplicate source")
    for s in sources:
        require(s["url"].startswith("https://") and s["locator"] and s["accessed"] and s["publisher"]
                and s["stored"] == "metadata_and_paraphrase_only", "Invalid source metadata")
    ids = {c["episode"] for c in candidates}
    require(len(ids) == len(candidates) and ids <= set(by_id), "Invalid/duplicate candidate")
    for c in candidates:
        ident = c["episode"]
        require(by_id[ident]["author"] == "host", "Guest in primary review")
        require(GRADES.get(c["grade"]) == c["category"], "Grade/category mismatch")
        require(c["exact_view_verified"] is False and c["rights"] == "DATA_ONLY_LINKS", "Unsupported approval")
        require(all(isinstance(c[k], str) and c[k].strip() for k in
                    ("region", "precision", "documentary", "compatibility", "counter", "next")), "Incomplete card")
        require(set(c["episode_refs"] + c["geo_refs"]) <= set(source_by), "Unresolved source")
        require(all(s.startswith(("EP-", "BIO-")) for s in c["episode_refs"]), "Evidence types mixed")
        require(all(s.startswith("G-") for s in c["geo_refs"]), "Geographic evidence types mixed")
        if c["category"] == 1:
            require(c["episode_refs"] and c["geo_refs"], "Documentary category requires sources")
        if c["category"] == 2:
            require(len(set(c["geo_refs"])) >= 2, "Compatibility requires alternatives")
    return by_id, source_by


def load():
    for rel, sha in PIN.items():
        require(digest(EPISODE / rel) == sha, "Pinned source changed: " + rel)
    validate_gate(read(EPISODE / "research/execution_registry.json"))
    atlas = read(EPISODE / "research/visualization/atlas/data/atlas.json")
    with (EPISODE / "data/elements-by-episode.csv").open(encoding="utf-8", newline="") as f:
        raw = list(csv.DictReader(f))
    candidates, sources = read(HERE / "candidates.json"), read(HERE / "sources.json")
    by_id, source_by = validate_inputs(atlas, raw, candidates, sources)
    return by_id, source_by, candidates


def coverage(by_id, candidates):
    selected = {c["episode"]: c for c in candidates}
    out = io.StringIO(newline="")
    w = csv.DictWriter(out, fieldnames=("episode", "author", "review_status", "category", "grade", "exact_view_verified"), lineterminator="\n")
    w.writeheader()
    for ident, ep in sorted(by_id.items()):
        c = selected.get(ident)
        w.writerow(dict(episode=ident, author=ep["author"],
                        review_status="FICHA_BORRADOR" if c else "SIN_FICHA",
                        category=c["category"] if c else "", grade=c["grade"] if c else "",
                        exact_view_verified="no" if c else ""))
    return out.getvalue()


def esc(s):
    return html.escape(str(s), quote=True)


def refs(ids, sources):
    return ", ".join(f'<a href="#{esc(i)}">{esc(i)}</a>' for i in ids) if ids else "Sin fuente individual recuperada"


def render(by_id, sources, candidates):
    n = len(candidates)
    counts = Counter(c["category"] for c in candidates)
    named = sum(c["grade"] == "A1" for c in candidates)
    selected = sorted(candidates, key=lambda c: (c["category"], c["grade"]))
    cards = []
    def card(c):
        e = by_id[c["episode"]]
        ident = esc(c["episode"])
        rows = [
            ("Evidencia documental", c["documentary"]),
            ("Compatibilidad", c["compatibility"]),
            ("Contraargumento / límite", c["counter"]),
            ("Qué elevaría la evidencia", c["next"]),
        ]
        d = "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k,v in rows)
        tags = "".join(f"<span class='tag'>{esc(t)}</span>" for t in e["tags"])
        return (f'<article id="{ident}" class="card"><p class="eyebrow">{esc(c["grade"])} · {esc(c["precision"])}</p>'
                f'<h3>{ident} · {esc(e["title"])}</h3><p class="region">{esc(c["region"])}</p>'
                f'<details open><summary>Motivos y evidencia</summary><p class="tiny">Etiquetas del atlas (no observación visual independiente):</p>'
                f'<div class="tags">{tags}</div><dl>{d}</dl><p class="tiny">Episodio: {refs(c["episode_refs"], sources)}<br>'
                f'Geografía: {refs(c["geo_refs"], sources)}</p></details>'
                f'<p class="tiny"><a href="../../visualization/atlas/index.html#observation={ident}">Ver ID en atlas</a> · Vista exacta: no verificada</p></article>')
    for cat in NAMES:
        cards.append(f'<section id="cat{cat}"><h2>{cat}. {NAMES[cat]} <small>· {counts[cat]} fichas</small></h2><div class="grid">' +
                     "".join(card(c) for c in selected if c["category"] == cat) + "</div></section>")
    rows = "".join(f"<tr><th scope='row'>{k}. {NAMES[k]}</th><td>{counts[k]}</td><td>{esc(v)}</td></tr>"
                   for k,v in [(1,"Accidente nombrado o tema regional declarado; no es una vista exacta."),(2,"Análogo ecológico con rival; no atribución."),(3,"Composición documentada o caso no identificado; no implica inexistencia.")])
    source_html = "".join(f'<li id="{esc(i)}"><strong>{esc(i)} · <a href="{esc(s["url"])}">{esc(s["publisher"])}</a></strong>'
                          f'<p>{esc(s["locator"])}</p><small>{esc(s["accessed"])} · {esc(s["access"])} · Metadatos/paráfrasis</small></li>'
                          for i,s in sources.items())
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BR-02 · ¿Dónde están los paisajes de Ross?</title>
<style>
:root{{--ink:#182c2c;--muted:#506560;--bg:#f5f5ee;--green:#0a6655;--line:#cbd7cf;--white:#fff;--warm:#eee5cf}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;overflow-wrap:anywhere;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,sans-serif}}a{{color:#075747;text-decoration-thickness:1px;text-underline-offset:3px;overflow-wrap:anywhere}}a:focus-visible,summary:focus-visible{{outline:3px solid #a44c13;outline-offset:4px}}main{{max-width:1120px;margin:auto;padding:24px 18px 60px}}header{{border-bottom:2px solid var(--green);padding-bottom:24px}}.eyebrow{{font-size:.8rem;font-weight:750;letter-spacing:.08em;color:#315c55;text-transform:uppercase}}h1{{font-size:clamp(2rem,5vw,3.9rem);line-height:1.08;letter-spacing:-.04em;margin:14px 0}}h2{{font-size:clamp(1.45rem,3vw,2rem);line-height:1.2;margin-top:38px}}h3{{line-height:1.25;font-size:1.2rem;margin:8px 0}}small,.tiny{{font-size:.85rem;color:var(--muted)}}.lead{{font-size:1.15rem;max-width:850px}}.notice{{border-left:5px solid var(--green);background:var(--white);padding:16px 20px;margin:20px 0}}.caution{{background:var(--warm);padding:16px;border-radius:8px}}nav{{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0}}nav a{{padding:7px 10px;border:1px solid var(--line);border-radius:5px;background:white}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,335px),1fr));gap:16px}}.card{{min-width:0;border:1px solid var(--line);background:var(--white);padding:16px;border-radius:10px;overflow-wrap:anywhere}}.region{{font-weight:700;color:var(--green)}}.tags{{display:flex;flex-wrap:wrap;gap:5px;margin:8px 0}}.tag{{background:#e9f1ed;border:1px solid #cbd7cf;font-size:.75rem;padding:2px 6px;border-radius:4px}}summary{{font-weight:700;cursor:pointer}}dt{{font-weight:700;margin:12px 0 2px}}dd{{margin:0}}table{{width:100%;border-collapse:collapse;background:white;font-size:.91rem}}th,td{{border-bottom:1px solid var(--line);text-align:left;padding:9px;vertical-align:top}}th{{font-weight:720}}.tablewrap{{overflow-x:auto}}li{{padding:8px 0}}li p{{margin:2px 0}}.source-list{{padding-left:24px;overflow-wrap:anywhere}}footer{{border-top:1px solid var(--line);margin-top:32px;padding-top:15px}}@media(max-width:480px){{main{{padding:16px 12px 40px}}.card{{padding:14px}}th,td{{padding:6px}}}}@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style></head><body><main>
<header><p class="eyebrow">AI Discovery Labs / BR-02 · borrador documental</p><h1>¿Dónde están los paisajes de Bob Ross?</h1>
<p class="lead">Antes de ser profesor de pintura en televisión, Ross sirvió veinte años en la Fuerza Aérea estadounidense; su destino en Alaska y su crianza en Florida dejaron huellas en su repertorio. Él mismo habló de aproximadamente doce años en Alaska, y también explicó que utilizaba tanto fotografías de espectadores como ideas propias. Su técnica al óleo húmedo sobre húmedo permitía construir una escena en una clase de alrededor de media hora.</p>
<p>Fuentes: <a href="#BIO-VA">VA</a> · <a href="#BIO-BRI">biografía BRI</a> · <a href="#EP-1601">Two Seasons</a> · <a href="#EP-2208">Deep Wilderness Home</a>. El programa (1983–1994 según Smithsonian) tuvo invitados; el atlas reúne 403 episodios, no 403 lienzos únicos. El museo conserva tres versiones identificadas de <em>On a Clear Day</em> pero no localiza su escena. El contexto del fallecimiento, legado y derechos se documenta en <a href="../../CONTEXT_BRIEF.md">el informe contextual</a>.</p>
<div class="notice"><h2 style="margin-top:0">Resumen ejecutivo</h2>
<p><b>Mt. McKinley</b> es el único accidente geográfico nombrado inequívocamente entre las fichas revisadas. El canal oficial identifica la montaña, pero no su punto de vista. <b>Northern Lights</b> y <b>Florida’s Glory</b> documentan intención regional en palabras de Ross. A veces reconocer el tipo de paisaje no permite reconocer el lugar.</p>
<p>Se revisaron títulos de los {len(by_id)} episodios (381 anfitrión, 22 invitados) y se construyeron <strong>{n} fichas seleccionadas</strong> de anfitrión; no se revisó exhaustivamente cada video. Hay {named} referente específico, {counts[1]-named} regionales y <strong>ninguna vista exacta verificada</strong>. El total no estima cuántas obras reales existen; {len(by_id)-n} episodios siguen sin clasificación.</p>
<p class="tiny">O1 documental en borrador · HF-02 pendiente · O2 bloqueado · O3 condicionado · audiovisual bloqueado. No se entrenó un modelo ni se geolocalizó una pintura.</p></div></header>
<nav aria-label="Secciones"><a href="#followup">Seguimiento O1</a><a href="#cat1">1 · Documentados</a><a href="#cat2">2 · Compatibles</a><a href="#cat3">3 · Hipotéticos</a><a href="#rival">Contrastes</a><a href="#model">Modelo</a><a href="#fuentes">Fuentes</a></nav>
<section id="followup"><h2>Segunda pasada: tres expedientes</h2>
<div class="notice"><p><strong>Una revisión cambia la categoría, no la certeza del lugar.</strong> La transcripción de <a href="#EP-3106">View from Clear Creek</a> contiene una comparación verbal del propio Ross con colinas de Carolina del Norte y Misuri. C2 → B1: analogía geográfica, sin identificar el arroyo. No es una declaración de procedencia.</p>
<ul><li><a href="#S01E02">Mt. McKinley (A1)</a>: testimonio separado en <a href="#EP-2608-PBS">Early Autumn</a>; las vistas de <a href="#G-DEN-WONDER">Wonder Lake y Reflection Pond</a> y <a href="#G-DEN-BYERS">Byers Lake</a> no son ubicaciones identificadas.</li>
<li><a href="#S24E03">Teton Winter (B1)</a>: <a href="#EP-2403-BOOK">título del manual</a> y <a href="#G-TET-CABIN">cabaña de comparación</a>; no hay una declaración primaria de Wyoming recuperada.</li>
<li><a href="#S31E06">Clear Creek (B1)</a>: <a href="#G-NC-HILLS">Blue Ridge</a> y <a href="#G-MO-OZARK">Ozarks</a> son analogías; <a href="#G-CC-TN">Tennessee</a> y <a href="#G-CC-CO">Colorado</a> documentan la ambigüedad del nombre.</li></ul>
<p><a href="PROVENANCE_FOLLOWUP.md">Dictamen, matriz de referencias, búsquedas y pruebas pendientes</a>. No se leyeron los interiores de los tres manuales; sin acceso a fotos de origen, sin mapas de lugares atribuidos, sin modelo ajustado.</p></div></section>
<h2>Qué sabemos, y con qué precisión</h2>
<p>Unidad: episodio. Denominador de esta tabla: {n} fichas elegidas intencionalmente, no los {len(by_id)} episodios. No hay inferencia estadística ni margen de error. Los grados A1/A2/B1/B2/C1/C2 describen calidad documental, no probabilidades.</p>
<div class="tablewrap"><table><thead><tr><th>Categoría</th><th>n</th><th>Interpretación</th></tr></thead><tbody>{rows}</tbody></table></div>
<p><a href="coverage.csv" download>Cobertura por ID (CSV)</a> · <a href="candidates.json" download>Fichas JSON</a> · <a href="PROTOCOL.md">Protocolo</a>. Solo enlaces externos por acción del lector; no se cargan fotos.</p>
{''.join(cards)}
<section id="rival"><h2>La misma escena, geografías distintas</h2>
<div class="tablewrap"><table><thead><tr><th>Rasgos</th><th>Referencia</th><th>Control adversarial</th></tr></thead><tbody>
<tr><td>Montaña, hielo, coníferas, lago</td><td><a href="#G-AK">Denali / Alaska</a></td><td><a href="#G-BAN">Banff</a> y <a href="#G-TET">Tetons</a></td></tr>
<tr><td>Noche, aurora, nieve, bosque</td><td>Alaska interior</td><td><a href="#G-LAP">Laponia</a></td></tr>
<tr><td>Palmas y playa</td><td><a href="#G-FL">Canaveral, Florida</a></td><td><a href="#G-VI">Caribe insular</a></td></tr>
<tr><td>Cactus y aridez</td><td><a href="#G-SON">Desierto sonorense</a></td><td><a href="#G-CHIH">Desierto chihuahuense</a></td></tr>
<tr><td>Relieve oriental y cascadas</td><td><a href="#G-SHEN">Blue Ridge</a></td><td><a href="#G-SMOK">Smokies</a></td></tr>
<tr><td>Pantanos arbolados</td><td><a href="#G-CYP">Everglades</a></td><td><a href="#G-LA">Luisiana</a></td></tr>
</tbody></table></div><p class="caution">No se dibuja un mapa de ubicaciones de los cuadros: carecemos de geometrías de vista verificadas. Las referencias geográficas demuestran posibilidad regional, no procedencia de la pintura.</p></section>
<section id="model"><h2>¿Podríamos enseñar a un modelo a encontrar esos lugares?</h2>
<p>Sería viable como recuperación de entornos compatibles, no como geolocalizador histórico. Requiere fotografías de vistas independientes con coordenadas y licencia, doble anotación ciega y atributos compartidos de relieve, vegetación, estación/clima y agua. Entrenamiento y prueba separados por sitio y proveedor; comparar distancia de Gower con clasificador logístico regularizado y baselines, además de regiones omitidas. Abstenerse si falta información; no convertir S01E02 ni las referencias regionales en etiquetas de entrenamiento.</p>
<p>Datos auxiliares investigados (documentación, no descarga): <a href="#D-DEM">relieve</a>, <a href="#D-WC">cobertura</a>, <a href="#D-WATER">agua</a>, <a href="#D-CLIM">clima</a>. El periodo, resolución, derechos y desajuste pintura–foto importan. <a href="PROTOCOL.md">Leer diseño y criterios de cierre</a>. Modelo PLAN_ONLY; resultados cuantitativos no existen.</p></section>
<section id="fuentes"><h2>Fuentes y derechos</h2><p>Las referencias de PBS/BRI no son independientes entre sí. NPS, Parks Canada y Luontoon documentan el entorno geográfico sin conexión con la producción. No se descargaron ni redistribuyeron fotografías, pinturas, videos o transcripciones. Fuente tabular: Walt Hickey / FiveThirtyEight, CC BY 4.0, <a href="https://github.com/fivethirtyeight/data/tree/4c1ff5e3aef1816ae04af63218015066e186c147/bob-ross">dataset original</a>. <a href="#R-PBS">Autorización PBS</a> pendiente para reproducción. No se presume permiso comercial para fuentes geográficas futuras.</p><ol class="source-list">{source_html}</ol></section>
<footer>Base: <code>{BASE}</code><br>Vista independiente no aprobada; ver <a href="manifest.json">manifiesto</a> y <a href="README.md">reproducción</a>. No sustituye el lector ni el banco canónico.</footer>
</main></body></html>\n'''


def outputs():
    by_id, sources, candidates = load()
    return {"coverage.csv": coverage(by_id, candidates), "index.html": render(by_id, sources, candidates)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, content in outputs().items():
        path = HERE / name
        if args.check:
            require(path.read_bytes() == content.encode(), "Stale output " + name)
        else:
            path.write_bytes(content.encode())
    print("BR-02: coverage and HTML " + ("match" if args.check else "built"))


if __name__ == "__main__":
    main()
