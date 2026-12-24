import pytest

from narrative_dna.llm_client import LLMClientError, OpenAIResponsesTransport
from narrative_dna.similarity_auditor import OpenAIEmbeddingProvider


def test_live_transport_is_disabled() -> None:
    with pytest.raises(LLMClientError, match="ADL offline"):
        OpenAIResponsesTransport(api_key="fixture")


def test_live_embeddings_are_disabled() -> None:
    with pytest.raises(RuntimeError, match="ADL offline"):
        OpenAIEmbeddingProvider(model="fixture", api_key="fixture").embed_texts(["test"])


def test_synthetic_parity() -> None:
    import json
    import subprocess
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    expected = json.loads((root / "origin.json").read_text(encoding="utf8"))
    out = subprocess.check_output([sys.executable, "parity.py", "--probe"], cwd=root)
    assert json.loads(out) == expected["synthetic_sha256"]


def test_pin_ignores_new_segment_backfills() -> None:
    import importlib.util
    from pathlib import Path

    module = Path(__file__).resolve().parents[1] / "corpus.py"
    spec = importlib.util.spec_from_file_location("adl_corpus", module)
    corpus = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(corpus)
    assert corpus.resolve("iShwCkbqWyY")[1] == "transcript.txt"
    assert corpus.resolve("-1wOnr7JsS4")[1] == "transcript_segments.jsonl"
    with pytest.raises(KeyError):
        corpus.resolve("../unknown")
