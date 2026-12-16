#!/usr/bin/env python3
"""Render only the authorized O1 archive and structural audit metadata."""
from __future__ import annotations
import argparse
import hashlib
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
O1_SHA = "a5ebf37ac6559c6eadc6a406a793b697f9fa687cc32b4597c13c71e26210a168"
REGISTRY_SHA = "d0bfbee7267d1f3e384bd87ccf4dde7b33e4bfa9f85327a5a8d91231a2bf5615"


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def render(o1_path, registry_path):
    if digest(o1_path) != O1_SHA or digest(registry_path) != REGISTRY_SHA:
        raise ValueError("Archived inputs changed; review before rendering.")
    registry = json.loads(registry_path.read_text())
    if registry["HF02"] != "PENDING" or registry["executions"]["BR-09"]["o2_publication_status"] != "WITHHELD_PENDING_HF02":
        raise PermissionError("Gate no longer matches this draft. No promotion.")
    archive = json.loads(o1_path.read_text())["BR-09"]
    n = archive["n"]
    if n != 381:
        raise ValueError("Unexpected archive population")
    grid = archive["k_grid"]
    best = max(grid, key=lambda row: row["silhouette_same_jaccard_space"])
    four = next(v for v in grid if v["k"] == 4)
    audit = json.loads((HERE / "audit_checks.json").read_text())
    if audit["new_real_data_models"] != 0 or audit["publication"] != "WITHHELD_PENDING_HF02":
        raise ValueError("Audit state changed")
    if best["sizes"] != [378, 3] or best["k"] != 2:
        raise ValueError("Unexpected archive configuration")
    large, small = best["sizes"]
    ratio = small/n
    bar = 1000*large/n
    cells = "".join(f"<tr><td>{r['k']}</td><td>{html.escape(' / '.join(map(str, r['sizes'])))}</td><td>{r['silhouette_same_jaccard_space']:.3f}</td></tr>" for r in grid)
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>BR-09 · Familias o gradientes</title>
<style>
:root{{--paper:#f5f4ee;--ink:#19352e;--muted:#476058;--pine:#205b4f;--line:#cbd6ca;--accent:#a24b27;--card:#fffefa}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:1rem/1.58 system-ui,sans-serif}}
header{{background:#173c32;color:white;padding:1.3rem max(1rem,calc((100vw - 1060px)/2))}}header p{{margin:.4rem 0;color:#dceae2}}
main{{max-width:1100px;margin:auto;padding:1.25rem 1rem 4rem}}h1,h2{{font-family:Georgia,serif;line-height:1.13;font-weight:normal}}h1{{font-size:clamp(2.1rem,5.2vw,3.7rem);margin:.4rem 0}}h2{{font-size:1.8rem;margin-top:2rem}}h3{{margin:.4rem 0}}
.status{{display:inline-block;border:1px solid #e6b68c;color:#ffe2c5;background:#3c3028;padding:.2rem .5rem;border-radius:.35rem;font-size:.85rem}}.lede{{font-size:1.12rem;max-width:82ch}}
a{{color:#115e54;text-decoration-thickness:2px;text-underline-offset:3px}}a:focus-visible{{outline:3px solid #a24b27;outline-offset:3px}}.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1.15rem;margin:1rem 0}}.metrics{{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:.7rem}}.metrics div{{background:#e4ede5;border-radius:.7rem;padding:1rem}}.metrics b{{display:block;font-size:1.8rem;line-height:1.2}}.metrics span{{font-size:.9rem}}
figure{{margin:0}}figcaption,small,.note{{color:var(--muted);font-size:.93rem}}svg{{display:block;width:100%;height:auto}}.key{{display:flex;flex-wrap:wrap;gap:.8rem;margin:.7rem 0}}.swatch{{display:inline-block;width:.85rem;height:.85rem;margin-right:.25rem;border-radius:2px}}.green{{background:var(--pine)}}.orange{{background:var(--accent)}}
.tablewrap{{overflow-x:auto}}table{{width:100%;border-collapse:collapse}}th,td{{border-bottom:1px solid var(--line);padding:.7rem;text-align:left;vertical-align:top}}th{{background:#e4ede5}}.steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:.7rem}}.steps article{{border:1px solid var(--line);background:var(--card);padding:.9rem;border-radius:8px}}.warn{{border-left:5px solid var(--accent);padding:.3rem 1rem;background:#f6e9db}}footer{{font-size:.85rem;color:var(--muted);border-top:1px solid var(--line);padding-top:1.2rem;margin-top:2rem}}
</style></head><body>
<header><p>AI Discovery Labs · Bob Ross / Investigación BR-09</p>
<h1>¿Familias de paisajes<br>o gradientes?</h1><span class="status">DRAFT · HF-02 pendiente · O2 retenida</span></header>
<main>
<section aria-labelledby="resumen"><h2 id="resumen">Resumen ejecutivo</h2>
<p class="lede">Bob Ross sirvió veinte años en la Fuerza Aérea y tomó clases de pintura durante su destino en Alaska. Su técnica húmedo sobre húmedo permitía enseñar composiciones en televisión (1983–1994). El Smithsonian conserva versiones de <em>On a Clear Day</em> (S14E08): estudio, grabación y libro. Hay 403 episodios, 381 del anfitrión según GUEST y 22 invitados, entre ellos Steve Ross. Una fila registra motivos, no el contenido de cada lienzo físico ni emociones. Su fallecimiento por linfoma en 1995 no autoriza inferir enfermedad a partir de etiquetas. Colección, exposición y reproducción son cosas distintas.</p>
<p><a href="../../CONTEXT_BRIEF.md">Contexto y fuentes verificadas</a> · <a href="../../../entry_pack/HANDOFF_CONTEXT_ASSOCIATIONS_CLUSTERS_PCA.md">Handoff histórico y límites</a></p>
<p>La evidencia archivada de k-medoids ilustra por qué una partición puede ser engañosa: su mayor silueta separa tres registros sin marcas positivas. El <a href="https://github.com/jcval94/DataCollectionMov/pull/20">PR #20</a> ya probó los cuatro mecanismos pedidos, pero sigue en borrador. Se cotejó su integridad sin ejecutar nuevos modelos ni publicar sus resultados. Aún no podemos afirmar que existan o no existan familias que sobrevivan al algoritmo. Si la evidencia no sustenta categorías discretas, proponemos describir gradientes, mezclas y excepciones.</p></section>
<section><h2>1 · La evidencia autorizada que nos obliga a dudar</h2>
<div class="metrics"><div><b>{n}</b><span>episodios GUEST=0</span></div><div><b>12</b><span>familias de motivos</span></div><div><b>{best['k']}</b><span>k de mayor silueta archivada</span></div><div><b>{small}/{n}</b><span>grupo diminuto ({ratio:.1%})</span></div></div>
<div class="card"><figure aria-labelledby="figtitle"><h3 id="figtitle">¿Qué está separando la solución de dos grupos?</h3>
<svg viewBox="0 0 1000 130" role="img" aria-labelledby="svgtitle svgdesc" id="ross-br09-audit-tiny-cluster">
<title id="svgtitle">Tamaños exactos de los dos grupos archivados</title><desc id="svgdesc">{large} episodios frente a {small} en una única barra de longitud {n}. El grupo pequeño tiene el medoid S09E10, de etiquetas en cero.</desc>
<rect width="1000" height="43" x="0" y="28" fill="#dce7de" rx="2"/><rect width="{bar:.8f}" height="43" x="0" y="28" fill="#205b4f"/><rect width="{1000-bar:.8f}" height="43" x="{bar:.8f}" y="28" fill="#a24b27"/>
<path d="M {bar:.8f} 25 L {bar-45:.8f} 7 L {bar-110:.8f} 7" stroke="#a24b27" stroke-width="3" fill="none"/>
<text x="0" y="105" font-size="32" fill="#19352e">0</text><text x="1000" y="105" text-anchor="end" font-size="32" fill="#19352e">{n} episodios</text></svg>
<div class="key"><span><i class="swatch green" aria-hidden="true"></i>{large} ({large/n:.1%})</span><span><i class="swatch orange" aria-hidden="true"></i>{small} ({ratio:.1%})</span></div>
<figcaption>Escala proporcional 0–{n}. Cada longitud representa episodios. Fuente: <a href="../../results/o1_results.json">O1 archivada BR-09/k_grid</a> (12 familias, Jaccard, k=2); comparación descriptiva, sin intervalo de reajuste. La silueta {best['silhouette_same_jaccard_space']:.3f} mide cohesión/separación (−1 a 1), no valor artístico. El medoid de tres es S09E10; no es prueba de ausencia visual.</figcaption></figure></div>
<div class="card"><h3>Todas las k archivadas</h3><div class="tablewrap"><table><thead><tr><th scope="col">k</th><th scope="col">Tamaños (n)</th><th scope="col">Silueta Jaccard</th></tr></thead><tbody>{cells}</tbody></table></div><p class="note">k es el número solicitado de grupos. Todos los tamaños suman 381. Con k=4: {' / '.join(map(str,four['sizes']))}. Las tres filas sin etiquetas positivas son S09E10, S15E04 y S26E10; se conservan hasta verificar su anotación. Solo k=4 tiene pertenencias archivadas por ID en main.</p><p><a href="../../visualization/clusters/index.html">Explorar gráfica y método en el laboratorio existente →</a><br><a href="../../visualization/integration/cluster_review.html">Perfiles y coasignación archivados →</a><br><a href="../../visualization/atlas/index.html">Inspeccionar episodios en el atlas único →</a></p></div></section>
<section><h2>2 · Qué contiene el borrador y qué se verificó</h2>
<div class="metrics"><div><b>{audit['grid_count_checks']}</b><span>configuraciones: sumas y cobertura cotejadas</span></div><div><b>{audit['archived_ari_checks']}</b><span>acuerdos archivados cotejados</span></div><div><b>{audit['fixed_size_checks']}</b><span>tamaños/ruido reconciliados por ID</span></div><div><b>0</b><span>modelos nuevos ajustados</span></div></div>
<p>El código, el protocolo, la guía HTML y el manifiesto del PR #20 tienen huellas fijadas. Estas verificaciones no demuestran estabilidad, convergencia, calidad visual ni reproducibilidad completa. Los JSON de derivados no se encontraron en el head consultado; el HTML no preserva cada ajuste, posterior completo ni cada nulo. No se importa ninguna cifra científica del borrador.</p>
<div class="steps"><article><h3>K-medoids</h3><p>Representantes reales y objetivo de distancia. Revisar semillas, empates y tamaño mínimo.</p></article><article><h3>Jerárquico</h3><p>Árbol Jaccard, enlaces promedio/completo. Son variantes de un mecanismo, no dos corroboraciones.</p></article><article><h3>Clases latentes</h3><p>Mezcla Bernoulli, clase única incluida. Requiere posterior completo y control de dependencias.</p></article><article><h3>DBSCAN</h3><p>Puede no asignar episodios. Evaluar ruido/cobertura junto al acuerdo, sin forzar k.</p></article></div>
<p class="warn"><strong>Lectura de consenso:</strong> ARI es el índice Rand ajustado por azar. Un buen acuerdo sobre los episodios asignados puede ocultar cuántos quedaron como ruido; comparar IDs comunes, cobertura y desacuerdo. Ver <a href="AUDIT.md">auditoría completa</a>.</p></section>
<section><h2>3 · Protocolo listo, pendiente de HF-02</h2>
<div class="steps"><article><h3>Primero recuperar</h3><p>43 huellas, pertenencias por configuración y controles originales. No correr el script monolítico de PR #20.</p></article><article><h3>Comparar en igualdad</h3><p>12 familias y 60 etiquetas; 381 y 378 anfitrión; Jaccard común para separación. Cero versus sin dato.</p></article><article><h3>Probar el rival</h3><p>Consenso, ruido, estabilidad temporal, incertidumbre Bernoulli y nulos. Gradientes sin forzar grupos.</p></article></div>
<h3>Criterio de avance</h3><p>Familias candidatas solo si existen grupos de tamaño al menos 20, cobertura individual y conjunta ≥80%, ARI ≥.70 entre mecanismos distintos y reajustes estables, además de referencia nula válida. Son criterios prospectivos, no resultados aprobados. Si no hay familia robusta, cerrar la afirmación discreta y explicar qué gradientes o efectos de codificación son defendibles.</p>
<p><a href="PROTOCOL.md">Protocolo y presupuesto</a> · <a href="../../../human_feedback/HF-02/v02/report.html">Revisión humana existente HF-02 (control histórico retenido)</a></p><p class="warn">No se activó O2/O3 ni se sincronizó el lector privado. La aprobación científica y la publicación son decisiones independientes.</p>
</section>
<footer>BR-09 · Base main 77af440ab8efb83ef2e7fe7957412589c985b298 · PR #20 5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb · Datos autorizados y metadatos, sin reproducciones de pinturas. <a href="manifest.json">Manifiesto</a> · <a href="README.md">Reproducir</a></footer>
</main></body></html>
"""


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("o1", type=Path)
    p.add_argument("registry", type=Path)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    result = render(args.o1, args.registry)
    output = HERE / "index.html"
    if args.check:
        if output.read_bytes() != result.encode("utf-8"):
            raise SystemExit("HTML differs from authorized inputs")
        print("PASS: deterministic HTML from O1 + audit metadata")
    else:
        output.write_text(result, encoding="utf-8")
