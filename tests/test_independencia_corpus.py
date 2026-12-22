"""Offline contract tests for the historical-document catalogue extension."""
import csv
import hashlib
import json
from pathlib import Path
import sys

from unittest import TestCase, main
from unittest.mock import patch
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
ID = "mexico-independencia-documentos-1810-1821"
sys.path.insert(0, str(ROOT / "scripts"))
import download_independencia_corpus as downloader
from render_exploration_plan import validate


def load(path):
    return json.loads((ROOT / path).read_text())


class CorpusTests(TestCase):
    def test_manifest_and_catalog_alignment(self):
        catalog = load("catalogs/datasets_reales_mexico.json")
        probes = load("catalogs/source_probes.json")
        results = load("source_tests/results.json")
        plan = load("catalogs/exploration_plan.json")
        docs = load("data/corpora/independencia_mexico/manifest.json")["documents"]
        ids = {d["id"] for d in catalog["datasets"]}
        self.assertEqual(ids, {d["id"] for d in probes["probes"]})
        self.assertEqual(ids, {d["id"] for d in results["results"]})
        self.assertEqual(validate(plan, catalog)["sources"], len(ids))
        self.assertEqual(len(docs), len({d["id"] for d in docs}))
        self.assertEqual({int(d["date"][:4]) for d in docs}, set(range(1810, 1822)))
        self.assertTrue({"sentimientos-nacion", "constitucion-apatzingan", "plan-iguala",
                         "tratados-cordoba", "acta-1813", "acta-1821"} <= {d["id"] for d in docs})
        row = next(d for d in catalog["datasets"] if d["id"] == ID)
        self.assertTrue({d["source"]["url"] for d in docs} <= {s["url"] for s in row["sources"]})
        with (ROOT / "catalogs/episode_use_cases.csv").open() as f:
            self.assertEqual({d["id"] for d in csv.DictReader(f)}, ids)

    def test_download_preserves_bytes_and_receipt(self):
        raw = b"%PDF-1.4\nsynthetic fixture, not a historic document\n"
        def mock_fetch(url, timeout, limit):
            return raw, {"requested_url": url, "final_url": url, "http_status": 200,
                         "content_type": "application/pdf", "bytes_read": len(raw),
                         "truncated": False, "sha256": hashlib.sha256(raw).hexdigest(),
                         "hash_scope": "complete_response"}
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "captures"
            argv = ["download", "--only", "plan-iguala", "--rights-reviewed", "--output", str(out)]
            with patch.object(downloader, "fetch", mock_fetch), patch.object(sys, "argv", argv):
                self.assertEqual(downloader.main(), 0)
            self.assertEqual((out / "plan-iguala.pdf").read_bytes(), raw)
            rec = json.loads((out / "receipts.json").read_text())[0]
            self.assertEqual(rec["status"], "CAPTURED_UNVALIDATED_CONTENT")
            self.assertEqual(rec["sha256"], hashlib.sha256(raw).hexdigest())

    def test_download_does_not_persist_truncated_response(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "captures"
            argv = ["download", "--only", "plan-iguala", "--rights-reviewed", "--output", str(out)]
            mock_fetch = lambda *a: (b"%PDF", {"truncated": True, "hash_scope": "response_prefix"})
            with patch.object(downloader, "fetch", mock_fetch), patch.object(sys, "argv", argv):
                self.assertEqual(downloader.main(), 1)
            self.assertFalse((out / "plan-iguala.pdf").exists())
            self.assertEqual(json.loads((out / "receipts.json").read_text())[0]["status"], "FAILED")


if __name__ == "__main__":
    main()
