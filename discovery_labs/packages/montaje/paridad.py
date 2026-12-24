"""¿Este paquete decide lo mismo que el editor? Corre los mismos pedidos en los dos y compara código, texto y archivos.

    python discovery_labs/packages/montaje/paridad.py ../harness-video

Usa la revisión fijada en traer.py mediante un árbol temporal de Git. No abre video, red ni Resolve.
"""

import argparse
import contextlib
import importlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import traer

AQUI = Path(__file__).resolve().parent
CONTRATO = AQUI.parents[1] / "shared/video_contract/example"


def casos(ej, B):
    c = [("biblioteca", x) for x in ([], ["--json"], ["--dudas"], ["--receta", "texto.cita"], ["--ver", "no-existe"])]
    for ident in sorted(x["id"] for x in B):
        c += [("biblioteca", ["--ver", ident]), ("biblioteca", ["--plan", ident, "--inicio", "60", "-o", "plan.json"])]
    pal = str(ej / "primer_corte.palabras.json")
    c += [("armar", [str(ej / "momentos.json"), "-o", "plan.json"]), ("armar", [str(ej / "momentos.json"), "--palabras", pal, "-o", "plan.json"])]
    for f in ("plan.json", "plan_ejecutable.json"):
        c += [("plan", [str(ej / f)]), ("plan", [str(ej / f), "--comandos", "armar.sh"]), ("plan", [str(ej / f), "--comandos", "armar.bat", "--capas"])]
    c += [("intencion", [str(ej / "escenas.json"), "--validar"]), ("intencion", [str(ej / "escenas.json"), "-o", "m.json", "--plan", "p.json"]),
          ("intencion", [str(ej / "plan.json"), "--validar"]),
          ("alinear", [str(ej / "guion_anclas.json"), pal, "-o", "e.json", "--conocidos", str(ej / "guion_anclas.conocidos.json")]),
          ("vincular", [str(ej / "vincular/escenas.json"), str(ej / "vincular/paquete.json"), "-o", "v.json"])]
    c += [("contrato_t13", [str(CONTRATO), "-o", "t", "--modo", m]) for m in ("edit", "draft")]
    return c


def lote(paquete, raiz, specs):
    """Se ejecuta en un proceso aparte por cada lado."""
    sys.path.insert(0, str(raiz))
    ej = Path(importlib.import_module(paquete).__file__).parent / "ejemplos"
    grafico = importlib.import_module("recetas.graficos.spec" if paquete.startswith("recetas") else "montaje._graficos")
    lib = importlib.import_module(paquete + "._biblioteca")
    salida = []
    limpiar = lambda s, tmp: re.sub(r"spec_\w+", "SPEC", re.sub(r"[^\s\"]*/combinaciones/ejemplos|[^\s\"]*/montaje/montaje/ejemplos", "EJ", s).replace(str(tmp), "TMP")
                                    .replace("recetas.combinaciones.", "montaje.").replace("recetas/combinaciones/", "montaje/"))
    for modulo, args in casos(ej, lib.COMBINACIONES):
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            texto, codigo = io.StringIO(), 0
            with contextlib.redirect_stdout(texto), contextlib.redirect_stderr(texto):
                try:
                    importlib.import_module(f"{paquete}.{modulo}").main(list(args))
                except SystemExit as e:
                    codigo = e.code
                except Exception as e:  # un fallo también tiene que ser el mismo
                    codigo = f"{type(e).__name__}: {e}"
            archivos = {p.relative_to(tmp).as_posix(): limpiar(p.read_text("utf-8", "replace"), Path(tmp).resolve())
                        for p in sorted(Path(tmp).rglob("*")) if p.is_file()}
            salida.append([modulo, [limpiar(a, tmp) for a in args], limpiar(str(codigo), tmp), limpiar(texto.getvalue(), Path(tmp).resolve()), archivos])
            os.chdir("/")
    for s in json.loads(Path(specs).read_text("utf-8")):
        with tempfile.TemporaryDirectory() as tmp:
            try:
                r = grafico.argv_de(s, carpeta=tmp)
            except grafico.SpecError as e:
                r = str(e)
            salida.append(["grafico", s, limpiar(json.dumps(r, ensure_ascii=False), tmp), "", {}])
    print(json.dumps(salida, ensure_ascii=False))


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--lote":
        return lote(*sys.argv[2:])
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("clon", type=Path)
    a = p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        arbol, specs = Path(tmp) / "origen", Path(tmp) / "specs.json"
        subprocess.run(["git", "-C", str(a.clon), "worktree", "add", "-q", "--detach", str(arbol), traer.REVISION], check=True)
        try:
            buenos = [json.loads(f.read_text("utf-8")) for f in sorted((arbol / traer.ORIGEN / "graficos/ejemplos/specs").glob("*.json"))]
            malos = [{"tipo": "no-existe"}, {"tipo": "barras"}, {**buenos[0], "opciones": {"inventada": 1}}]
            specs.write_text(json.dumps(buenos + malos), "utf-8")
            corre = lambda paquete, raiz: json.loads(subprocess.check_output(
                [sys.executable, "-X", "utf8", str(AQUI / "paridad.py"), "--lote", paquete, str(raiz), str(specs)],
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}))
            origen, aqui = corre("recetas.combinaciones", arbol / "recetas-edicion"), corre("montaje", AQUI)
        finally:
            subprocess.run(["git", "-C", str(a.clon), "worktree", "remove", "--force", str(arbol)], check=True)
    malos = [(x, y) for x, y in zip(origen, aqui) if x != y]
    for x, y in malos[:5]:
        print("DISTINTO", x[0], x[1], "\n  editor:", str(x[2:])[:400], "\n  aquí:  ", str(y[2:])[:400])
    print(f"{len(origen) - len(malos)} de {len(origen)} pedidos iguales al editor ({traer.REVISION})")
    raise SystemExit(1 if malos or len(origen) != len(aqui) else 0)


if __name__ == "__main__":
    main()
