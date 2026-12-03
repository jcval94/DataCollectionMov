#!/usr/bin/env python3
"""Offline integrity check of the three already-delivered private BR-09 files.

Do not commit the files or numerical output. Exits 0 for exact source hashes
and content checks; 2 for a PDF hash mismatch with matching checked content;
1 for a failed content check or missing inputs. Does not run scientific models.
"""
import argparse
import base64
import hashlib
import io
import json
import re
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image

NAMES = {
    "pdf": "Bob-Ross-BR09-estudio-privado.pdf",
    "html": "Bob-Ross-BR09-estudio-privado.html",
    "json": "Bob-Ross-BR09-evidencia-privada.json",
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            attrs = dict(attrs)
            if not attrs.get("alt") or not attrs["src"].startswith("data:image/png;base64,"):
                raise ValueError("unexpected image format or missing alternative text")
            raw = base64.b64decode(attrs["src"].split(",", 1)[1], validate=True)
            self.images.append(Image.open(io.BytesIO(raw)).convert("RGB"))


def check(folder, manifest):
    files = {kind: folder / name for kind, name in NAMES.items()}
    expected = json.loads(manifest.read_text(encoding="utf-8"))["private_artifact_sha256"]
    actual = {kind: sha256(path) for kind, path in files.items()}
    exact = {kind: digest == expected[NAMES[kind]] for kind, digest in actual.items()}
    if not exact["html"] or not exact["json"]:
        raise ValueError("HTML or JSON differs from frozen source; no content substitution")
    report = json.loads(files["json"].read_text(encoding="utf-8"))
    parser = Images()
    parser.feed(files["html"].read_text(encoding="utf-8"))
    if len(parser.images) != 4:
        raise ValueError("unexpected number of HTML images")

    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)
        text = subprocess.check_output(["pdftotext", "-layout", str(files["pdf"]), "-"], text=True)
        info = subprocess.check_output(["pdfinfo", str(files["pdf"])], text=True)
        if not re.search(r"^Pages:\s+7\s*$", info, re.MULTILINE):
            raise ValueError("unexpected PDF page count")
        subprocess.run(["pdfimages", "-png", str(files["pdf"]), str(temp / "img")], check=True)
        images = [Image.open(p).convert("RGB") for p in temp.glob("img-*.png")]
        if not all(
            any(original.size == candidate.size and original.tobytes() == candidate.tobytes()
                for candidate in images)
            for original in parser.images
        ):
            raise ValueError("at least one embedded figure differs in decoded RGB pixels")

    fmt = lambda value: f"{100 * value:.1f}%"
    for core in report["historical_cores"]:
        values = [
            f"N{core['core']}", str(core["size"]), fmt(core["refit_survival"]),
            fmt(core["temporal_median"]), fmt(core["dropout_median"]),
            "Cumple" if core["criterion_pass"] else "No cumple",
        ]
        if not re.search(r"\s+".join(map(re.escape, values)), text):
            raise ValueError("PDF core table differs from JSON")
    if not all(item["id"] in text for item in report["frontiers"]):
        raise ValueError("PDF is missing at least one frontier identifier")
    null = report["null_summary"]
    if f"{null['valid']}/{null['n']}" not in text:
        raise ValueError("PDF null-replicate denominator differs")
    if null["p"] is None and "No se informa p confirmatoria" not in text:
        raise ValueError("PDF loses null-test limitation")
    baseline = report["baseline_20_cells"]
    if f"{baseline['large_n']}/{baseline['n']}" not in text:
        raise ValueError("PDF consensus denominator differs")
    return {
        "source_hashes_exact": exact,
        "retrieved_sha256": actual,
        "checked_pdf_content": "PASS",
        "pdf_page_count": 7,
        "chart_pixel_identity": "PASS_ALL_FOUR",
        "core_table_frontiers_null_and_consensus": "PASS",
        "pdf_byte_identity": "EXACT" if exact["pdf"] else "NOT_VERIFIED_DIFFERENT_SHA256",
        "not_checked": "complete text equivalence, original PDF bytes, browser render, scientific validity",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("execution_manifest.json"))
    args = parser.parse_args()
    try:
        result = check(args.directory, args.manifest)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print(f"Verification failed: {error}")
        return 1
    print(json.dumps(result, indent=2))
    return 0 if result["source_hashes_exact"]["pdf"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
