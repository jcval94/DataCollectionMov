"""Shared report adapter: one renderer, machine-readable chart configs, exact static tables.

Only precomputed authorized presentation rows enter this adapter. No inference.
Generated standalone pages inline the canonical assets for offline review.
"""
from __future__ import annotations
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def escape(x):
    return html.escape(str(x), quote=True)


def json_text(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":")).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def figure(config, caption=""):
    c = config["chart"]
    ident = escape(c["chart_id"])
    fields = config["fields"]
    tables = []
    for v in config["views"]:
        context = v["context"]
        head = "".join(f'<th scope="col">{escape(f["label"])}</th>' for f in fields)
        rows = "".join("<tr>"+"".join("<td>"+escape("Sin dato" if r.get(f["key"]) is None else r[f["key"]])+"</td>" for f in fields)+"</tr>" for r in v["rows"])
        tables.append(f'<p><strong>{escape(v["label"])}</strong> · n={context["n"]} · {escape(context["denominator"])} · {escape(context["unit"])} · {escape(context["baseline"])} · {escape(context["uncertainty"])}</p><div class="scroll" tabindex="0" aria-label="Tabla de datos"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    return (f'<figure class="report-figure" id="{ident}"><figcaption><h3>{escape(c["title"])}</h3>'
            f'<p>{escape(c["alt_text"])} {escape(caption)}</p></figcaption>'
            f'<div data-adl-mount="{ident}"></div><div data-adl-fallback="{ident}">{"".join(tables)}</div></figure>')


def assets():
    return '<style>'+ (HERE/"adl-visual.css").read_text(encoding="utf-8")+'''
.report-figure {margin:24px 0;padding:12px;border:1px solid #bccbc6;border-radius:10px;background:#fff;min-width:0}
.report-figure figcaption h3 {margin-top:0}.report-figure .adl-visual button,.report-figure .adl-visual select {width:auto}
.report-figure table {min-width:0}.report-figure [hidden] {display:none!important}.report-figure .scroll {overflow:auto}
.report-figure [data-adl-fallback] td {overflow-wrap:anywhere}
</style>'''


def scripts(configs):
    payload = json_text(configs)
    code = (HERE/"adl-visual.js").read_text(encoding="utf-8")
    # Each report uses canonical source, not copied authored rendering logic.
    return f'<script type="application/json" id="adl-report-charts">{payload}</script><script>{code}</script>'+'''
<script>
(function () {
  const configs=JSON.parse(document.getElementById("adl-report-charts").textContent);
  for(const conf of configs){
    const fig=document.getElementById(conf.chart.chart_id);
    if(!fig)continue;
    const mounted=ADLVisual.mountSafe(fig.querySelector("[data-adl-mount]"),conf);
    if(mounted.ok)fig.querySelector("[data-adl-fallback]").hidden=true;
  }
})();
</script>'''
