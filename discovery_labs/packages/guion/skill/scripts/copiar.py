"""Interfaz heredada de solo lectura. La distribución se hace desde el paquete."""

import argparse
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("--revisar", action="store_true")
    args = parser.parse_args()
    if not args.revisar:
        parser.error(
            "Usa discovery_labs/packages/guion/sincronizar.py --exportar en una carpeta nueva"
        )
    source = Path(__file__).resolve().parents[1]
    target = args.repo / ".claude/skills/guion"

    def files(root):
        return {
            p.relative_to(root): p.read_bytes().replace(b"\r\n", b"\n")
            for p in root.rglob("*")
            if p.is_file() and p.name != "ORIGEN.md" and "__pycache__" not in p.parts
        }

    return int(not target.is_dir() or files(source) != files(target))


if __name__ == "__main__":
    sys.exit(main())
