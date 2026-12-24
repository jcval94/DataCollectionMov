"""Reproducir controles del traslado ADL con dos clones fijados, sin red."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORIGIN = "7cfb0ff633322c289d2de9b6170b27cd051e1e21"
CORPUS = "93012658925e783544fd0ca9d527ef4eba90ed57"
IMPORTED = [
    "src",
    "configs",
    "prompts",
    "schemas",
    "annotation_guidelines",
    "tests",
    "pyproject.toml",
    ".gitignore",
]
FIXTURES = [
    "¿Por qué faltan filas? Porque el registro empezó tarde. En resumen, hay que revisar.",
    "Contamos dos ventanas. Sin embargo, solo una estaba abierta. ¿Qué cambiaría mañana?",
    "Dos grupos dieron el mismo promedio. Por ejemplo, uno tuvo valores extremos.",
]
FILES = (
    "documents.jsonl",
    "units.jsonl",
    "chains.jsonl",
    "relations.jsonl",
    "dna_sequences.txt",
    "audit_report.json",
    "audit_report.md",
    "exports/units.csv",
    "exports/relations.csv",
    "exports/chains.csv",
)


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(root), *args])


def tracked(root: Path, rev: str, *paths: str) -> dict[str, str]:
    if git(root, "rev-parse", "HEAD").decode().strip() != rev:
        raise ValueError(f"Se requiere el checkout {rev}")
    if git(root, "status", "--porcelain", "--", *paths):
        raise ValueError(f"Checkout modificado en {rev}")
    return {
        line.split("\t")[1]: line.split("\t")[0].split()[2]
        for line in git(root, "ls-tree", "-r", rev, "--", *paths).decode().splitlines()
    }


def compare_inputs(origin: Path, corpus: Path) -> dict:
    prefix = "data/transcripts/videos"
    left = tracked(origin, ORIGIN, prefix)
    right = tracked(corpus, CORPUS, prefix)
    videos = {}
    for path, oid in sorted(left.items()):
        video, filename = path.split("/")[-2:]
        a, b = (
            git(repo, "cat-file", "blob", sha).decode("utf-8-sig")
            for repo, sha in ((origin, oid), (corpus, right[path]))
        )
        if filename.endswith(".txt"):
            equal = a.split() == b.split()
        elif filename.endswith(".jsonl"):
            equal = list(map(json.loads, a.splitlines())) == list(map(json.loads, b.splitlines()))
        else:
            equal = json.loads(a) == json.loads(b)
        if not equal and filename != "transcript_metadata.json":
            raise ValueError(f"Diferencia de contenido: {path}")
        videos.setdefault(video, {})[filename] = {
            "origin": oid,
            "corpus": right[path],
            "equivalent": equal,
        }
    return videos


def probe() -> dict:
    # Isolated interpreter, no credentials. Reject network connections during the probe.
    def offline(event, args):
        if event in ("socket.connect", "socket.getaddrinfo"):
            raise RuntimeError("offline")

    sys.addaudithook(offline)
    sys.path.insert(0, str(Path.cwd() / "src"))
    from narrative_dna.pipeline import run_pipeline_from_text

    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        for i, text in enumerate(FIXTURES):
            key = f"adl-offline-{i}"
            run_pipeline_from_text(
                text,
                document_id=key,
                run_id=key,
                output_dir=tmp,
                use_llm=False,
                use_adjudicator=False,
                language="es",
            )
            results[key] = {
                name: hashlib.sha256((Path(tmp) / key / name).read_bytes()).hexdigest()
                for name in FILES
            }
    return results


def measure(root: Path) -> dict:
    env = {k: v for k, v in os.environ.items() if k != "OPENAI_API_KEY"}
    env["PYTHONHASHSEED"] = "0"
    return json.loads(
        subprocess.check_output(
            [sys.executable, str(Path(__file__).resolve()), "--probe"], cwd=root, env=env
        )
    )


def report(origin: Path, corpus: Path) -> dict:
    files = tracked(origin, ORIGIN, *IMPORTED)
    adapted = {}
    for path, blob in files.items():
        content = (ROOT / path).read_bytes().replace(b"\r\n", b"\n")
        if content != git(origin, "cat-file", "blob", blob).replace(b"\r\n", b"\n"):
            adapted[path] = hashlib.sha256(content).hexdigest()
    videos = compare_inputs(origin, corpus)
    expected = measure(origin)
    if expected != measure(ROOT):
        raise ValueError("Falla de paridad de salidas")
    return dict(
        origin_repo="jcval94/ADNarrativa",
        origin_commit=ORIGIN,
        corpus_repo="jcval94/ytb_history",
        corpus_commit=CORPUS,
        imported_blobs=files,
        adapted=adapted,
        videos=videos,
        run_id="A3-20261224",
        taxonomy_version_effective="v1_0",
        prompt_version_effective="v1_0",
        validator_version_effective="v1_0",
        synthetic_sha256=expected,
    )


if __name__ == "__main__":
    if sys.argv[1:] == ["--probe"]:
        print(json.dumps(probe(), sort_keys=True))
    else:
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("origin", type=Path)
        parser.add_argument("corpus", type=Path)
        args = vars(parser.parse_args())
        result = report(**args)
        if result != json.loads((ROOT / "origin.json").read_text("utf8")):
            raise SystemExit("Diferencia respecto de origin.json")
        from corpus import verify_units

        verify_units(**args)
        print(
            f"Iguales {len(FILES) * len(FIXTURES)} archivos y {len(result['videos'])} referencias"
        )
