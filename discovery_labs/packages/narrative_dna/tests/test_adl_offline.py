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
