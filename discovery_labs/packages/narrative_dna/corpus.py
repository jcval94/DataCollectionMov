"""Read the specific external input used by the original offline experiment."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))


def resolve(video_id: str) -> tuple[str, str, str]:
    lock = json.loads((ROOT / "origin.json").read_text("utf8"))
    entry = lock["videos"][video_id]
    name = "transcript_segments.jsonl" if "transcript_segments.jsonl" in entry else "transcript.txt"
    if not entry[name]["equivalent"]:
        raise ValueError("Unverified source")
    return lock["corpus_commit"], name, entry[name]["corpus"]


def load_reference(repo: Path, video_id: str):
    """Read a pinned Git blob. Never ingest host-specific metadata or auxiliary insights."""
    from narrative_dna.loader import load_document, load_text_document

    revision, name, oid = resolve(video_id)
    path = f"data/transcripts/videos/{video_id}/{name}"
    source = f"jcval94/ytb_history@{revision}/{path}"
    cmd = ["git", "-C", str(repo)]
    if (
        subprocess.check_output([*cmd, "rev-parse", "--verify", f"{revision}:{path}"])
        .decode()
        .strip()
        != oid
    ):
        raise ValueError("Corpus blob mismatch")
    raw = subprocess.check_output([*cmd, "cat-file", "blob", oid]).decode("utf-8-sig")
    metadata = {"kind": "external", "usage": "reference_only", "blob": oid}
    if name.endswith(".txt"):
        return load_text_document(raw, source_path=source, document_id=video_id, metadata=metadata)
    with tempfile.TemporaryDirectory() as scratch:
        local = Path(scratch) / name
        local.write_text(raw, encoding="utf8")
        document = load_document(local)
    if document.document_id != video_id:
        raise ValueError("Unexpected video_id")
    document.source_path = source
    document.metadata = metadata
    return document


def verify_units(origin: Path, corpus: Path) -> int:
    from narrative_dna.loader import load_document

    def units(doc):
        return [(u.normalized_text, u.start_ms, u.end_ms) for u in doc.units]

    lock = json.loads((ROOT / "origin.json").read_text("utf8"))
    for key in lock["videos"]:
        _, name, _ = resolve(key)
        original = load_document(origin / "data/transcripts/videos" / key / name)
        pinned = load_reference(corpus, key)
        if units(original) != units(pinned):
            raise ValueError(f"Unit drift: {key}")
    return len(lock["videos"])
