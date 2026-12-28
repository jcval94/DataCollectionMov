"""Comprueba de dónde salió un guion: qué entró, qué salió en cada paso y si todavía coincide.

    python discovery_labs/packages/guion/cadena.py CADENA.json
    python discovery_labs/packages/guion/cadena.py CADENA.json --rehacer
    python discovery_labs/packages/guion/cadena.py CADENA.json --corpus jcval94/ytb_history=../ytb_history
    python discovery_labs/packages/guion/cadena.py CADENA.json --sellar "Notas de JC sobre el cierre"

Sin opciones no usa red ni otros repositorios. Falla si un entregable cambió sin registrarse, si un paso usa algo que
nadie produjo o si el guion cita una fuente que no está en el corpus. Si cambió un archivo del corpus, avisa OBSOLETO:
hay que revisar el guion. Con --estricto, ese aviso también falla.

--rehacer repite los pasos mecánicos en una carpeta temporal y compara el resultado.
--sellar registra las huellas nuevas y el motivo. No aprueba el guion ni la investigación.
"""
import argparse
import os
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = {"criterio", "mecánico", "persona"}


def huella(datos):
    return hashlib.sha256(datos).hexdigest()


def huella_local(raiz, ruta):
    p = raiz / ruta
    return huella(p.read_bytes()) if p.is_file() else None


def fuentes_del_guion(texto):
    """Lo que citan las afirmaciones: rutas del episodio y direcciones web."""
    citas = set()
    for m in re.finditer(r"^- \w+: .*?\| fuente: (.*?) \| estado:", texto, re.M):
        citas |= {x.strip() for x in m.group(1).split(";") if x.strip()}
    return citas


def revisar(cadena, raiz=RAIZ, corpus=None):
    """Devuelve (errores, avisos)."""
    errores, avisos, vistos = [], [], set()
    corpus = corpus or {}
    rutas_corpus, paginas = set(), set()
    for c in cadena["corpus"]:
        if c["id"] in vistos:
            errores.append(f"id repetido: {c['id']}")
        vistos.add(c["id"])
        paginas |= {p["url"] for p in c.get("paginas", [])}
        for a in c.get("archivos", []):
            if not c.get("repo"):
                rutas_corpus.add(a["ruta"])
                real = huella_local(raiz, a["ruta"])
                if real is None:
                    errores.append(f"{c['id']}: falta {a['ruta']}")
                elif real != a["sha256"]:
                    avisos.append(f"OBSOLETO {c['id']}: cambió {a['ruta']}; revisa si el guion sigue siendo cierto")
            elif c["repo"] in corpus:
                r = subprocess.run(["git", "-C", str(corpus[c["repo"]]), "show", f"{c['commit']}:{a['ruta']}"],
                                   capture_output=True)
                if r.returncode or huella(r.stdout) != a["sha256"]:
                    errores.append(f"{c['id']}: {a['ruta']} no coincide en {c['repo']}@{c['commit'][:8]}")
    for p in cadena["pasos"]:
        if p["tipo"] not in TIPOS:
            errores.append(f"{p['id']}: tipo desconocido «{p['tipo']}»")
        for e in p["entra"]:
            if e not in vistos:
                errores.append(f"{p['id']}: usa «{e}», que no es corpus ni sale de un paso anterior")
        if p["id"] in vistos:
            errores.append(f"id repetido: {p['id']}")
        vistos.add(p["id"])
        for a in p["sale"]:
            real = huella_local(raiz, a["ruta"])
            if real is None:
                errores.append(f"{p['id']}: falta {a['ruta']}")
            elif real != a["sha256"]:
                errores.append(f"{p['id']}: {a['ruta']} cambió sin registrarse; repite lo que depende de él y usa --sellar")
    guion = raiz / cadena["guion"]
    if guion.is_file():
        for f in sorted(fuentes_del_guion(guion.read_text(encoding="utf-8"))):
            dentro = f in paginas if f.startswith("http") else f"{cadena['carpeta_episodio']}/{f}" in rutas_corpus
            if not dentro:
                errores.append(f"el guion cita «{f}», que no está en el corpus")
    return errores, avisos


def rehacer(cadena, raiz=RAIZ):
    errores = []
    with tempfile.TemporaryDirectory(prefix="cadena-") as tmp:
        for p in cadena["pasos"]:
            for i, orden in enumerate(p.get("comandos", [])):
                salida = Path(tmp) / f"{p['id']}-{i}"
                argv = [x.format(python=sys.executable, salida=salida) for x in orden["argv"]]
                r = subprocess.run(argv, cwd=raiz, capture_output=True, text=True)
                if r.returncode:
                    errores.append(f"{p['id']}: falló {' '.join(argv)}\n{(r.stdout + r.stderr)[-600:]}")
                    continue
                for nombre, ruta in orden.get("compara", {}).items():
                    nuevo = (salida / nombre).read_text(encoding="utf-8")
                    # Normalizar solo rutas de esta ejecución, sin tocar el resto del JSON.
                    if os.name == "nt" and nombre.endswith(".json"):
                        prefijo = json.dumps(str(salida) + os.sep, ensure_ascii=False)[1:-1]
                        patron = '"' + re.escape(prefijo) + r'((?:[^"\\]|\\.)*)"'
                        nuevo = re.sub(patron, lambda m: '"' + m[1].replace(r'\\', '/') + '"',
                                       nuevo, flags=re.IGNORECASE)
                    else:
                        nuevo = nuevo.replace(f"{salida}/", "")
                    igual = nuevo == (raiz / ruta).read_text(encoding="utf-8")
                    print(f"  {p['id']}: {ruta} {'igual' if igual else 'DISTINTO'}")
                    if not igual:
                        errores.append(f"{p['id']}: al rehacer {ruta} sale otra cosa")
    return errores


def sellar(ruta, cadena, motivo, raiz=RAIZ):
    cambios = []
    grupos = [("archivos", c) for c in cadena["corpus"] if not c.get("repo")] + [("sale", p) for p in cadena["pasos"]]
    for clave, x in grupos:
        for a in x.get(clave, []):
            real = huella_local(raiz, a["ruta"])
            if real is None:
                raise SystemExit(f"Falta {a['ruta']}: no se selló nada")
            if real != a["sha256"]:
                cambios.append({"ruta": a["ruta"], "antes": a["sha256"], "ahora": real})
                a["sha256"] = real
    if cambios:
        cadena["historial"].append({"fecha": date.today().isoformat(), "motivo": motivo, "cambios": cambios})
        ruta.write_text(json.dumps(cadena, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(cambios)} huellas nuevas")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("cadena", type=Path)
    a.add_argument("--rehacer", action="store_true")
    a.add_argument("--estricto", action="store_true")
    a.add_argument("--corpus", action="append", default=[], metavar="REPO=CARPETA")
    a.add_argument("--sellar", metavar="MOTIVO")
    a = a.parse_args()
    cadena = json.loads(a.cadena.read_text(encoding="utf-8"))
    if a.sellar:
        sellar(a.cadena, cadena, a.sellar)
    errores, avisos = revisar(cadena, corpus=dict(x.split("=", 1) for x in a.corpus))
    if a.rehacer and not errores:
        errores += rehacer(cadena)
    for x in avisos:
        print("!", x)
    for x in errores:
        print("ERROR", x)
    print(f"{cadena['id']}: {len(cadena['corpus'])} corpus, {len(cadena['pasos'])} pasos, "
          f"{len(errores)} errores, {len(avisos)} avisos")
    return 1 if errores or (a.estricto and avisos) else 0


if __name__ == "__main__":
    raise SystemExit(main())
