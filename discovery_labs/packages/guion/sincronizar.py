"""Exportar una instalación nueva y comprobar la existente. Nunca borra el destino."""

import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile
import os

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SKILL = HERE / "skill"
ADAPTER = ROOT / ".claude/skills/guion"
SOURCE = SKILL.relative_to(ROOT).as_posix()
REPO = "jcval94/DataCollectionMov"


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def bundle():
    if git("status", "--porcelain", "--untracked-files=all", "--", SOURCE):
        raise ValueError("Confirma los cambios de la fuente antes de exportar")
    tree = git("rev-parse", "HEAD:" + SOURCE).decode().strip()
    files = {}
    for row in git("ls-tree", "-rz", tree).decode().split("\0"):
        if not row:
            continue
        meta, name = row.split("\t", 1)
        mode, kind, blob = meta.split()
        if mode != "100644" or kind != "blob" or name == "ORIGEN.md":
            raise ValueError(f"Entrada inesperada: {name}")
        files[name] = git("cat-file", "blob", blob)
    if not {"SKILL.md", "scripts/guion.py"} <= files.keys():
        raise ValueError("Paquete incompleto")
    lines = [
        "# Instalación generada de guion",
        "",
        f"Fuente {REPO}, `{SOURCE}/`, árbol Git `{tree}`.",
        "Antecedente en harness-video, revisión 190065052455a7101f1ab0c2d13db43a527813a0.",
        "Editar solo la fuente. Revisar con python discovery_labs/packages/guion/sincronizar.py --revisar.",
        "",
        "| Archivo | sha256 |",
        "|---|---|",
    ]
    lines.extend(
        f"| `{name}` | `{sha256(data).hexdigest()}` |"
        for name, data in sorted(files.items())
    )
    files["ORIGEN.md"] = ("\n".join(lines) + "\n").encode()
    return files


def verify(dest, files):
    if dest.is_symlink() or not dest.is_dir():
        raise ValueError("Falta la instalación o es un enlace")
    present = set()
    for path in dest.rglob("*"):
        name = path.relative_to(dest)
        if path.is_symlink():
            raise ValueError(f"Enlace inesperado: {name}")
        if path.is_file() and "__pycache__" not in name.parts:
            present.add(name.as_posix())
    if present != files.keys():
        raise ValueError(f"Rutas diferentes: {sorted(present ^ files.keys())}")
    for name, expected in files.items():
        if (dest / name).read_bytes().replace(b"\r\n", b"\n") != expected:
            raise ValueError(f"Archivo divergente: {name}")


def export(dest, files):
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(f"Destino ocupado: {dest}")
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / "guion"
        for name, data in files.items():
            path = stage / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        verify(stage, files)
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(dest)
        os.rename(stage, dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--revisar", action="store_true")
    mode.add_argument("--exportar", type=Path, metavar="DIRECTORIO_NUEVO")
    args = parser.parse_args()
    try:
        files = bundle()
        if args.revisar:
            verify(ADAPTER, files)
        else:
            export(args.exportar, files)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"Guion verificado: {len(files) - 1} archivos y constancia")
