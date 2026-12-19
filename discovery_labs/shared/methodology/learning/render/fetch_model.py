"""Download the pinned Piper voice into a user-selected cache; verify both files."""
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen
import argparse
import shutil

BASE = ("https://huggingface.co/rhasspy/piper-voices/resolve/"
        "890beba2eedb4aa016bdea94cd4f8b0b47dfd359/es/es_MX/ald/medium")
FILES = {
    "es_MX-ald-medium.onnx": "6ca4b9bc22b3fa19792c212822186fa0f34cb73c1bdced6be83e4038aa946e10",
    "es_MX-ald-medium.onnx.json": "94bd0137c7736b2b13ec5c04943e4a0a121b2793ad4bf20c64d625365839edc9",
}


def digest(path):
    from hashlib import file_digest
    with path.open("rb") as reader:
        return file_digest(reader, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--check", action="store_true", help="no red; valida archivos locales")
    args = parser.parse_args()
    if not args.check:
        args.cache.mkdir(parents=True, exist_ok=True)
    for name, expected in FILES.items():
        target = args.cache / name
        if target.is_file() and digest(target) == expected:
            print(f"OK: {name}")
            continue
        if args.check or target.exists():
            parser.error(f"{name} falta o no coincide con la revisión; no se sobrescribió.")
        tmp = None
        try:
            with NamedTemporaryFile(dir=args.cache, delete=False) as out:
                tmp = Path(out.name)
                with urlopen(f"{BASE}/{name}", timeout=90) as response:
                    shutil.copyfileobj(response, out)
            if digest(tmp) != expected:
                parser.error(f"Descarga inválida: {name}")
            tmp.replace(target)
            print(f"OK: {name}")
        finally:
            if tmp:
                tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
