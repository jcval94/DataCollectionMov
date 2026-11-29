#!/usr/bin/env python3
"""Regenerate/check deterministic, offline synthetic fixture pages and manifests."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Repository revision before this implementation; provenance of its contract,
# not a claim that the synthetic data existed in that commit.
CONTRACT_BASE = "ed37bcbda1b8d98003fb0b9c4f5488b35e9cb9e9"


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"


def outputs(folder):
    data_path = folder / "data.json"
    source = json.loads(data_path.read_text())
    if source.get("synthetic") is not True:
        raise ValueError("Fixture must be explicitly synthetic")
    digest = hashlib.sha256(data_path.read_bytes()).hexdigest()
    configs, charts = [], []
    for item in source["charts"]:
        c = item["views"][0]["context"]
        ident = item["id"]
        chart = {
            "chart_id": ident, "title": item["title"], "question_id": item["question_id"],
            "type": item["spec"]["type"], "chart_path": f"index.html#{ident}",
            "data_source": "data.json", "dataset_hash": digest, "evidence_ref": f"data.json#{ident}",
            "code_ref": "repo:discovery_labs/shared/visualization/build_fixtures.py",
            **{k: c[k] for k in ("population", "n", "denominator", "unit", "baseline", "uncertainty")},
            "alt_text": item["alt_text"], "rights_status": "DATA_ONLY",
            # Never automatically attest human review during generation.
            "mobile_checked": False, "desktop_checked": False,
        }
        charts.append(chart)
        keys = [f["key"] for f in item["fields"]]
        # Do not serialize raw rows or undeclared fields. Synthetic sentinel tests this.
        views = [{"id": v["id"], "label": v["label"], "context": v["context"],
                  "rows": [{k: r.get(k) for k in keys} for r in v["rows"]]} for v in item["views"]]
        configs.append(dict(chart=chart, spec=item["spec"], fields=item["fields"],
                            inspectorFields=item["inspectorFields"], views=views))
    manifest = {
        "episode_id": f"fixture-{folder.name}", "module_id": f"shared-visualization-{folder.name}",
        "source_commit": CONTRACT_BASE, "status": "DRAFT", "charts": charts,
        "limitations": ["FIXTURE SINTÉTICO: no es evidencia ni resultado de AI Discovery Labs.",
                        "source_commit identifica la revisión del contrato previa a la implementación.",
                        "QA automatizado separado; los indicadores de revisión humana siguen en false."],
    }
    title = html.escape(source["title"])
    sections = "\n".join(f'<section id="{html.escape(c["chart"]["chart_id"], quote=True)}"></section>' for c in configs)
    def fallback(conf):
        # The default view remains legible with JavaScript disabled.
        view = conf["views"][0]
        c = view["context"]
        heading = html.escape(conf["chart"]["title"])
        context = html.escape(f'{view["label"]} · n = {c["n"]} · {c["denominator"]} · {c["unit"]} · {c["baseline"]} · {c["uncertainty"]}')
        head = "".join(f'<th scope="col">{html.escape(f["label"])}</th>' for f in conf["fields"])
        rows = "".join("<tr>"+"".join("<td>"+html.escape("Sin dato" if r[f["key"]] is None else str(r[f["key"]]))+"</td>" for f in conf["fields"])+"</tr>" for r in view["rows"])
        return f'<h2>{heading}</h2><p>{context}</p><div style="overflow:auto"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
    fallback_tables = "\n".join(fallback(conf) for conf in configs)
    # Escaping '<' prevents termination of an inert application/json script element.
    payload = dump(configs).replace("<", "\\u003c")
    page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>FIXTURE SINTÉTICO · {title}</title>
<link rel="stylesheet" href="../../adl-visual.css">
<style>
body {{margin:0;background:#eef3f2;color:#18343a;font:16px/1.5 system-ui,sans-serif}}
main {{max-width:1100px;margin:auto;padding:12px}}
h1 {{line-height:1.2;font-size:clamp(22px,4vw,34px)}}
main > section {{margin:20px 0}}
.notice {{font-weight:650;background:#fff5d9;padding:12px;border:1px solid #925819;border-radius:8px}}
</style>
</head>
<body>
<main>
<h1>{title}</h1>
<p class="notice">FIXTURE SINTÉTICO · Valores inventados exclusivamente para probar infraestructura. No son hallazgos científicos.</p>
<p>AI Discovery Labs · núcleo compartido · <a href="manifest.json">Manifiesto</a> · <a href="data.json">Datos de prueba</a></p>
<noscript><p>JavaScript desactivado. Tabla de la vista inicial; los datos de las demás vistas y metadatos permanecen en los enlaces anteriores.</p>{fallback_tables}</noscript>
{sections}
</main>
<script type="application/json" id="fixture-config">{payload}</script>
<script src="../../adl-visual.js"></script>
<script>
"use strict";
const configs = JSON.parse(document.getElementById("fixture-config").textContent);
window.fixtureControllers = Object.create(null);
for (const conf of configs) {{
  const id = conf.chart.chart_id;
  window.fixtureControllers[id] = ADLVisual.mount(document.getElementById(id), conf);
}}
</script>
</body>
</html>
'''
    return {"manifest.json": dump(manifest), "index.html": page}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    bad = []
    for folder in sorted((HERE / "fixtures").iterdir()):
        if not (folder / "data.json").is_file():
            continue
        for name, content in outputs(folder).items():
            path = folder / name
            if args.check:
                if not path.is_file() or path.read_text() != content:
                    bad.append(str(path.relative_to(HERE)))
            else:
                path.write_text(content, encoding="utf-8")
    if bad:
        print("Stale fixture outputs:", ", ".join(bad))
        return 1
    print("PASS: deterministic synthetic fixtures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
