"""Biblioteca de combinaciones: lista qué efectos van juntos, en qué orden, y arma el plan de una combinación.

    python -m montaje.biblioteca                         # todas, por momento del video
    python -m montaje.biblioteca --momento apertura      # sólo un momento
    python -m montaje.biblioteca --receta texto.cita     # las que usan una receta
    python -m montaje.biblioteca --dudas                 # las que esperan tu revisión a ciegas
    python -m montaje.biblioteca --ver ap01              # una con sus pasos y su alternativa
    python -m montaje.biblioteca --plan ap01 --inicio 0 --video crudo_cortado.mp4 -o plan.json
    python -m montaje.biblioteca --json > biblioteca.json

Con --plan escribe un plan para montaje.plan (que revisa choques y escribe los comandos). Las
opciones de cada receta (el texto, el CSV, la imagen) se llenan a mano en "args" antes de correrlo.
"""
import json
from pathlib import Path

from montaje._base import A, cli, registrar_salida
from montaje import _biblioteca as B

FICHA = dict(area="Combinaciones", nombre="Biblioteca de combinaciones (qué va junto y en qué orden)", nivel="Script",
             diferencial=True,
             resolve="Cada combinación dice qué pista y qué segundo; con --plan y montaje.plan --capas "
                     "salen las capas para V2.",
             que="Casi 70 combinaciones por momento del video (apertura, sección, dato, cita, cierre, short…) con "
                 "orden, tiempos, por qué funcionan y con qué chocan.",
             prueba="--momento apertura")

ICONO = {"confirmada": "✓", "alta": "●", "media": "◐", "duda": "?"}


def linea(c):
    pasos = " → ".join(p["receta"].split(".")[-1] for p in c["pasos"])
    return f"{ICONO[c['confianza']]} {c['id']}  {c['nombre']}: {pasos}"


def detalle(c):
    out = [f"{c['id']} · {c['nombre']}  [{c['momento']}, confianza {c['confianza']}, {c['formato']}]", "", c["por_que"], ""]
    for p in c["pasos"]:
        out.append(f"  {p['desde']:>5g} s  {p['receta']:<38} {p['dura']:g} s  {p['nota']}")
    if c["choca"]:
        out += ["", f"Choca con: {c['choca']}"]
    if c.get("revision"):
        r = c["revision"]
        out += ["", f"Tu revisión ({r['fecha']}): {r['eligio']}" + (f" · «{r['nota']}»" if r["nota"] else "")]
    if c["duda"] and c["orden_b"]:
        out += ["", f"Duda: {c['duda']}", "Orden alternativo:"]
        out += [f"  {p['desde']:>5g} s  {p['receta']:<38} {p['dura']:g} s  {p['nota']}" for p in c["orden_b"]]
    return "\n".join(out)


def plan(c, inicio, video, alternativa=False):
    pasos = c["orden_b"] if alternativa else c["pasos"]
    momentos = []
    for p in pasos:
        m = {"receta": p["receta"], "inicio": round(inicio + p["desde"], 2), "args": {}}
        if p["dura"]:
            m["duracion"] = p["dura"]
        if p["nota"]:
            m["nota"] = p["nota"]
        momentos.append(m)
    return {"video": video, "marca": "senal", "combinacion": c["id"], "momentos": momentos}


def main(argv=None):
    a = cli(__doc__, A("--momento", choices=B.MOMENTOS), A("--receta"), A("--dudas", action="store_true"),
            A("--ver"), A("--plan", help="id de la combinación"), A("--alternativa", action="store_true",
            help="con --plan, usa el orden alternativo"), A("--inicio", type=float, default=0.0),
            A("--video", default="crudo_cortado.mp4"), A("--json", action="store_true"), A("-o", "--salida"), argv=argv)
    cs = B.COMBINACIONES
    if a.ver:
        print(detalle(B.por_id(a.ver)))
        return
    if a.plan:
        datos = plan(B.por_id(a.plan), a.inicio, a.video, a.alternativa)
        texto = json.dumps(datos, ensure_ascii=False, indent=1)
        if a.salida:
            Path(a.salida).write_text(texto + "\n", encoding="utf-8")
            print(registrar_salida(a.salida))
        else:
            print(texto)
        return
    if a.momento:
        cs = [c for c in cs if c["momento"] == a.momento]
    if a.receta:
        cs = [c for c in cs if any(p["receta"] == a.receta.removeprefix("recetas.") for p in c["pasos"])]
    if a.dudas:
        cs = [c for c in cs if c["confianza"] == "duda"]
        if not cs:
            print("No queda ninguna en duda: ya revisaste las del orden. Las que confirmaste salen con ✓.")
            return
    if a.json:
        print(json.dumps(cs, ensure_ascii=False, indent=1))
        return
    for m in B.MOMENTOS:
        grupo = [c for c in cs if c["momento"] == m]
        if grupo:
            print(f"\n{m.upper()}")
            for c in grupo:
                print("  " + linea(c))
    print(f"\n{len(cs)} combinaciones · ✓ confirmada por ti  ● alta  ◐ media  ? duda")


if __name__ == "__main__":
    from montaje._base import correr
    correr(main)
