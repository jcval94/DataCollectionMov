"""Del guion al plan de montaje, sin grabar ni editar nada.

    python discovery_labs/packages/montaje/ensayo.py guion.md -o ensayo/

Exporta el guion al contrato común, reparte las palabras a la velocidad declarada como si ya estuvieran grabadas y arma
el plan de efectos. Sirve para ver huecos antes de grabar. Los tiempos son estimados y los medios faltan a propósito.

Una afirmación en borrador detiene el plan, igual que en la edición real. `--suponer-aprobado` la deja pasar solo en este
ensayo, para poder ver el ritmo. No aprueba nada: el script.json conserva su estado y el plan lleva escrito «ENSAYO».
"""

import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from montaje import alinear, contrato_t13, intencion, plan, sincronia  # noqa: E402

ficha = importlib.util.spec_from_file_location("guion_adl", AQUI.parent / "guion/skill/scripts/guion.py")
guion = importlib.util.module_from_spec(ficha)
sys.modules[ficha.name] = guion
ficha.loader.exec_module(guion)


def palabras_estimadas(g):
    """Cada palabra de la locución con un tiempo repartido parejo dentro de su escena, dejando sus pausas al final."""
    salida, vel = [], guion.velocidad(g)
    for escena, n, inicio, _ in guion.tiempos(g, vel):
        for k, palabra in enumerate(re.findall(r"\S+", escena.texto)):
            t = inicio + k / vel
            salida.append({"palabra": palabra, "inicio": round(t, 3), "fin": round(t + 0.85 / vel, 3)})
    return salida


def ensayar(ruta, destino, suponer=False):
    destino.mkdir(parents=True, exist_ok=True)
    g = guion.leer(ruta)
    crudo = json.dumps(guion.a_contrato(g), ensure_ascii=False, indent=1).encode("utf-8")
    (destino / "script.json").write_bytes(crudo)
    doc = json.loads(crudo)
    medios = {"schema_version": "1.0.0", "episode_id": doc["episode_id"], "revision": doc["revision"], "language": doc["language"],
              "synthetic": doc["synthetic"], "kind": "media", "script_sha256": hashlib.sha256(crudo).hexdigest(), "assets": []}
    (destino / "media.json").write_text(json.dumps(medios, ensure_ascii=False, indent=1), "utf-8")
    (destino / "palabras.json").write_text(json.dumps(palabras_estimadas(g), ensure_ascii=False), "utf-8")
    p = lambda n: str(destino / n)
    script, media, huella, resumen = contrato_t13.leer(destino / "script.json", destino / "media.json", edit=False)
    escenas, _ = contrato_t13.adaptar(script, media, huella, destino, destino)
    if suponer:
        escenas["revision"] += " · ENSAYO, afirmaciones sin aprobar"
        for c in escenas["claims"].values():
            c["estado"] = "aprobado"
    (destino / "escenas.json").write_text(json.dumps(escenas, ensure_ascii=False, indent=1), "utf-8")
    informe = {"contrato": {"salida": 0, "texto": f"Borrador válido: {resumen['scenes']} escenas, {resumen['cues']} cues, ningún medio listo"}}
    for nombre, orden, args in (
            ("alinear", alinear, [p("escenas.json"), p("palabras.json"), "-o", p("alineadas.json")]),
            ("sincronia", sincronia, [p("alineadas.json"), p("palabras.json"), "-o", p("situadas.json")]),
            ("intencion", intencion, [p("situadas.json"), "-o", p("momentos.json"), "--plan", p("plan.json"), "--palabras", p("palabras.json")]),
            ("plan", plan, [p("plan.json"), "--palabras", p("palabras.json")])):
        texto, codigo = io.StringIO(), 0
        with contextlib.redirect_stdout(texto), contextlib.redirect_stderr(texto):
            try:
                orden.main(args)
            except SystemExit as e:
                codigo = e.code or 0
        informe[nombre] = {"salida": codigo, "texto": texto.getvalue() + (f"{codigo}\n" if isinstance(codigo, str) else "")}
        if codigo and nombre != "plan":
            break
        if nombre == "intencion" and suponer:
            doc = json.loads((destino / "plan.json").read_text("utf-8"))
            (destino / "plan.json").write_text(json.dumps({"nota": "ENSAYO: tiempos estimados y afirmaciones sin aprobar", **doc}, ensure_ascii=False, indent=1), "utf-8")
    (destino / "ensayo.json").write_text(json.dumps(informe, ensure_ascii=False, indent=1), "utf-8")
    return informe


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("guion", type=Path)
    p.add_argument("-o", "--salida", type=Path, required=True)
    p.add_argument("--suponer-aprobado", action="store_true", help="solo para ver el ritmo; no aprueba nada")
    a = p.parse_args()
    informe = ensayar(a.guion, a.salida, a.suponer_aprobado)
    for nombre, r in informe.items():
        print(f"== {nombre}\n{r['texto'].rstrip()}")
    raise SystemExit(0 if "plan" in informe and not informe["plan"]["salida"] else 1)


if __name__ == "__main__":
    main()
