"""Offline tests; the actual neighboring HF schema is the source of truth."""
import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
from validate_manifest import ROOT, SCHEMA, read_json, validate_manifest  # noqa: E402


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        target = self.repo / SCHEMA
        target.parent.mkdir(parents=True)
        shutil.copy(ROOT / SCHEMA, target)
        self.core = self.repo / "discovery_labs/shared/visualization"
        shutil.copytree(HERE / "fixtures/commerce", self.core / "fixtures/commerce")
        shutil.copy(HERE / "build_fixtures.py", self.core)
        self.module = self.core / "fixtures/commerce"
        self.path = self.module / "manifest.json"
        self.manifest = read_json(self.path)

    def tearDown(self):
        self.temp.cleanup()

    def validate(self, ready=False):
        self.path.write_text(json.dumps(self.manifest), encoding="utf-8")
        return validate_manifest(self.path, self.repo, ready=ready)

    def reject(self, fragment, ready=False):
        errors, _ = self.validate(ready)
        self.assertTrue(any(fragment in e for e in errors), errors)

    def test_transfer_fixtures(self):
        for domain in ("commerce", "mobility"):
            with self.subTest(domain=domain):
                self.assertEqual(validate_manifest(HERE / "fixtures" / domain /
                                                  "manifest.json"), ([], []))

    def test_ready_does_not_promote_draft(self):
        self.reject("--ready requires MEASURED", True)

    def test_ready_requires_review(self):
        self.manifest["status"] = "MEASURED"
        self.reject("mobile and desktop", True)

    def test_ready_accepts_structural_gate_only(self):
        self.manifest["status"] = "MEASURED"
        for chart in self.manifest["charts"]:
            chart.update(mobile_checked=True, desktop_checked=True)
        self.assertEqual(self.validate(True), ([], []))

    def test_hash_changes(self):
        with (self.module / "data.json").open("a") as f:
            f.write(" ")
        self.reject("does not match data_source")

    def test_hash_missing_warns_and_blocks_ready(self):
        self.manifest["charts"][0].pop("dataset_hash")
        errors, warnings = self.validate()
        self.assertEqual(errors, [])
        self.assertIn("integrity is unverified", warnings[0])
        self.reject("requires verifiable source hashes", True)

    def test_invalid_hash(self):
        self.manifest["charts"][0]["dataset_hash"] = "not-a-hash"
        self.reject("expected lowercase SHA-256")

    def test_duplicate_chart(self):
        self.manifest["charts"].append(copy.deepcopy(self.manifest["charts"][0]))
        self.reject("duplicate commerce-trend")

    def test_invalid_n(self):
        for n in (True, -1, 1.2, "8"):
            with self.subTest(n=n):
                self.manifest["charts"][0]["n"] = n
                self.reject(".n:")

    def test_metadata_required_and_unknown(self):
        c = self.manifest["charts"][0]
        del c["denominator"]
        c["unexpected"] = "x"
        errors, _ = self.validate()
        self.assertTrue(any("denominator: required" in e for e in errors))
        self.assertTrue(any("unknown field" in e for e in errors))

    def test_empty_text(self):
        self.manifest["charts"][0]["alt_text"] = " "
        self.reject("empty/too short")

    def test_rights_blocked(self):
        self.manifest["charts"][0]["rights_status"] = "BLOCKED"
        self.reject("blocked rights")

    def test_missing_source(self):
        self.manifest["charts"][0]["evidence_ref"] = "unknown.json#id"
        self.reject("missing file")

    def test_path_guards(self):
        for ref in ("../data.json", "/etc/passwd", "https://example.test/data", "repo:../file"):
            with self.subTest(ref=ref):
                self.manifest["charts"][0]["data_source"] = ref
                self.reject(".data_source:")
        self.manifest["charts"][0]["chart_path"] = "repo:discovery_labs/shared/visualization/build_fixtures.py"
        self.reject("chart_path must be relative")

    def test_symlink_guard(self):
        (self.module / "escape").symlink_to(self.core / "build_fixtures.py")
        self.manifest["charts"][0]["evidence_ref"] = "escape"
        self.reject("escapes its root")

    def test_status_semantics(self):
        self.manifest["status"] = "PLAN_ONLY"
        self.reject("must not present charts")
        self.manifest["charts"] = []
        self.assertEqual(self.validate(), ([], []))
        self.manifest["status"] = "MEASURED"
        self.reject("requires at least one")

    def test_commit_and_limitations(self):
        self.manifest.update(source_commit="main", limitations=[])
        errors, _ = self.validate()
        self.assertTrue(any("source_commit" in e for e in errors))
        self.assertTrue(any("limitations" in e for e in errors))

    def test_schema_drift_fails_closed(self):
        path = self.repo / SCHEMA
        schema = read_json(path)
        schema["properties"]["charts"]["items"]["properties"]["title"]["pattern"] = "^x"
        path.write_text(json.dumps(schema))
        self.reject("unsupported HF schema keywords")

    def test_duplicate_and_nonfinite_json(self):
        for payload in ('{"x":1,"x":2}', '{"x":NaN}', '{"x":Infinity}'):
            with self.subTest(payload=payload):
                self.path.write_text(payload)
                errors, _ = validate_manifest(self.path, self.repo)
                self.assertIn("cannot load manifest", errors[0])


if __name__ == "__main__":
    unittest.main()
