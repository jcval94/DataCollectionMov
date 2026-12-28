"""Auditoría de solo lectura de dos guiones. Sin inferir aprobaciones ni metadatos."""

import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROSS = ROOT / "discovery_labs/episodes/bob-ross/storytelling"
CLI = ROOT / ".claude/skills/guion/scripts/guion.py"


def ejecutar(ruta, orden, *args):
    p = subprocess.run([sys.executable, "-X", "utf8", CLI, orden, ruta, "--json", *args],
                       capture_output=True, encoding="utf8", cwd=ROOT)
    if p.returncode == 1:
        return {"error": p.stderr.strip()}
    if p.returncode not in (0, 2):
        p.check_returncode()
    r = json.loads(p.stdout)
    return [p.returncode, r.get("veredicto"), len(r.get("bloqueos", [])), len(r.get("avisos", []))]


def medir(ruta):
    return {k: ejecutar(ruta, k) for k in ("revisar", "auditar", "curva", "orden")}


def proyeccion(texto):
    # Separar indicaciones, escenas y créditos sin completar afirmaciones ni simular un mapa.
    cuerpo = texto.split("\n## Créditos", 1)[0]
    partes = re.split(r"(?m)^## (.+)$", cuerpo)
    filas = ["---", "formato: video", "---"]
    for i in range(1, len(partes), 2):
        tipo = "apertura" if i == 1 else "cierre" if i == len(partes) - 2 else "explicacion"
        filas.append(f"## [{tipo}] {partes[i]}")
        filas.extend(x for x in partes[i + 1].splitlines() if not x.startswith("*"))
    return "\n".join(filas)


def main():
    for version in ("fec01", "antefuturo"):
        ruta = ROSS / version / "guion.md"
        original = ruta.read_bytes()
        print(version, hashlib.sha256(original).hexdigest(), medir(ruta))
        if version == "fec01":
            print("mapa", ejecutar(ruta, "mapa", "--mapa", ruta.parent / "salida/arquitectura.json"))
        else:
            with tempfile.TemporaryDirectory() as tmp:
                copia = Path(tmp) / "lectura.md"
                copia.write_text(proyeccion(original.decode("utf8")), encoding="utf8")
                print("solo voz por bloques", medir(copia))
        if ruta.read_bytes() != original:
            raise RuntimeError("El original cambió durante la lectura")


if __name__ == "__main__":
    main()
