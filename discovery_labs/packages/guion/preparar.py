"""Prepara una revisión privada de Bob Ross. No llama a un modelo ni aprueba T19."""

import argparse
import json
import sys
from pathlib import Path

from sincronizar import ADAPTER, ROOT, bundle, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("borrador", type=Path)
    parser.add_argument("traza", type=Path)
    parser.add_argument(
        "--control", action="store_true", help="Contraste explícito sin JC"
    )
    args = parser.parse_args()
    router = ROOT / "discovery_labs/shared/methodology/router"
    if not (router / "catalog_prompt.py").is_file():
        parser.error(
            "Falta #105. No se construyó el pedido ni se sustituyó por el control."
        )
    sys.path.insert(0, str(router))
    from catalog import inventory
    from catalog_prompt import prepare

    verify(ADAPTER, bundle())
    text = args.borrador.read_text(encoding="utf-8-sig")
    if not text.strip():
        parser.error("Falta texto para revisar")
    request, record = prepare(
        inventory([ROOT]),
        text,
        args.traza,
        args.traza.stem,
        exposure="control" if args.control else "auto",
    )
    if record["status"] != "complete":
        parser.error("Pedido incompleto. Revisar la traza.")
    print(json.dumps(request, ensure_ascii=False))


if __name__ == "__main__":
    main()
