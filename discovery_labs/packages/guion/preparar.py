"""Prepara una revisión privada de ADL. No llama a un modelo ni aprueba T19."""

import argparse
import json
import sys
from pathlib import Path

from sincronizar import ADAPTER, ROOT, bundle, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("borrador", type=Path)
    parser.add_argument("traza", type=Path)
    parser.add_argument("--entrada", type=Path, help="entrada.json de capítulos. Por defecto Ross FEC01")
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
    from catalog_prompt import ENTRY, prepare

    verify(ADAPTER, bundle())
    text = args.borrador.read_text(encoding="utf-8-sig")
    if not text.strip():
        parser.error("Falta texto para revisar")
    entry = args.entrada or ENTRY
    sys.path.insert(0, str(ADAPTER / "scripts"))
    from guion import _encabezado

    meta, _ = _encabezado(text)
    if meta.get("episodio") and meta["episodio"] != json.loads(entry.read_text(encoding="utf8"))["episode_id"]:
        parser.error("El episodio del borrador y la entrada difieren. Comprueba --entrada.")
    request, record = prepare(
        inventory([ROOT]),
        text,
        args.traza,
        args.traza.stem,
        entry=entry,
        exposure="control" if args.control else "auto",
    )
    if record["status"] != "complete":
        parser.error("Pedido incompleto. Revisar la traza.")
    print(json.dumps(request, ensure_ascii=False))


if __name__ == "__main__":
    main()
