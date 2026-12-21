"""Negative controls and reproducibility of the published contract."""
import copy
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from validate import ContractError, HERE, load, portable, structural, validate_pair, validate_script, read_json


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "moved"
        shutil.copytree(HERE / "example", self.root)
        self.script, self.digest = load(self.root / "script.json")
        self.media, _ = load(self.root / "media.json")
        self.schema, _ = read_json(HERE / "schema.json")

    def validate(self, edit=True):
        structural(self.script, self.schema)
        structural(self.media, self.schema)
        return validate_pair(self.script, self.media, self.digest, root=self.root, edit=edit)

    def test_valid_and_relocated(self):
        self.assertEqual(self.validate()["unresolved_required"], [])
        self.assertEqual(self.validate()["scenes"], 3)

    def test_stale_revision_and_digest(self):
        self.media["revision"] = 2
        with self.assertRaisesRegex(ContractError, "revision"):
            self.validate()
        self.media["revision"] = 1
        self.media["script_sha256"] = "0" * 64
        with self.assertRaisesRegex(ContractError, "stale media"):
            self.validate()

    def test_stale_claim(self):
        self.script["scenes"][1]["claims"][0]["revision"] = 2
        with self.assertRaisesRegex(ContractError, "stale claim"):
            self.validate()

    def test_orphan_claim_and_cue(self):
        self.script["scenes"][1]["claims"][0]["id"] = "missing"
        with self.assertRaisesRegex(ContractError, "orphan claim"):
            self.validate()
        self.script["scenes"][1]["claims"][0]["id"] = "bikes:c1"
        self.media["assets"][0]["cue_id"] = "missing"
        with self.assertRaisesRegex(ContractError, "orphan media cue"):
            self.validate()

    def test_uncertain_permission_and_unresolved(self):
        asset = self.media["assets"][0]
        asset["permission"] = "uncertain"
        with self.assertRaisesRegex(ContractError, "permission"):
            self.validate()
        asset["status"] = "review"
        self.assertEqual(self.validate(False)["unresolved_required"], ["bikes:table"])
        with self.assertRaisesRegex(ContractError, "unresolved"):
            self.validate()

    def test_stock_evidence(self):
        self.media["assets"][0]["provenance_kind"] = "stock"
        with self.assertRaisesRegex(ContractError, "stock"):
            self.validate()

    def test_role_and_scene(self):
        self.media["assets"][0]["role"] = "context"
        with self.assertRaisesRegex(ContractError, "role mismatch"):
            self.validate()
        self.media["assets"][0]["role"] = "evidence"
        self.media["assets"][0]["scene_id"] = "bikes:s1"
        with self.assertRaisesRegex(ContractError, "scene/role"):
            self.validate()

    def test_path_rejected(self):
        for path in ["/etc/passwd", "../asset", "a/../b", "C:/file", "a\\b", "//server/x",
                     "https://x/img", "CON.txt", "a%2fb", "a//b", "a/./b", "a./b"]:
            with self.subTest(path=path), self.assertRaises(ContractError):
                portable(path, self.root)
        self.media["assets"][0]["path"] = "missing.csv"
        with self.assertRaisesRegex(ContractError, "missing or escaping"):
            self.validate()

    def test_symlink_escape(self):
        outside = self.root.parent / "outside.csv"
        outside.write_bytes((self.root / "stations.csv").read_bytes())
        p = self.root / "link.csv"
        try:
            p.symlink_to(outside)
        except OSError:
            self.skipTest("symlink not permitted on this machine")
        self.media["assets"][0]["path"] = p.name
        with self.assertRaisesRegex(ContractError, "escaping"):
            self.validate()

    def test_hash(self):
        (self.root / "stations.csv").write_bytes(b"changed")
        with self.assertRaisesRegex(ContractError, "hash mismatch"):
            self.validate()

    def test_times(self):
        times = self.script["scenes"][1]["times"]
        for interval in [[4,4], [4,3], [3,5], [-1,5], [4,float("inf")], [True,5]]:
            times["estimated"] = interval
            with self.subTest(interval=interval), self.assertRaises(ContractError):
                self.validate()
        times["estimated"] = [4,10]
        times["montage"] = [4,10]
        with self.assertRaisesRegex(ContractError, "montage requires first_cut"):
            self.validate()

    def test_cue_duration(self):
        cue = self.script["scenes"][1]["cues"][0]
        cue.update(offset_s=2, duration_s=5)
        with self.assertRaisesRegex(ContractError, "cue outside"):
            self.validate()
        cue["duration_s"] = 2
        asset = self.media["assets"][0]
        asset.update(kind="video", duration_s=3, source_offset_s=1.5, audio_use="mute")
        with self.assertRaisesRegex(ContractError, "shorter than"):
            self.validate()

    def test_claim_not_approved(self):
        self.script["claims"][0]["status"] = "draft"
        self.validate(False)
        with self.assertRaisesRegex(ContractError, "editorial use"):
            self.validate()

    def test_alternative(self):
        cues = self.script["scenes"][1]["cues"]
        alt = copy.deepcopy(cues[0])
        alt.update(id="bikes:alt", required=False)
        cues[0]["alternative_cue_id"] = alt["id"]
        cues.append(alt)
        self.media["assets"][0]["cue_id"] = alt["id"]
        self.assertEqual(self.validate()["unresolved_required"], [])
        alt["alternative_cue_id"] = cues[0]["id"]
        with self.assertRaisesRegex(ContractError, "incompatible alternative"):
            self.validate()

    def test_duplicates_schema_anchor(self):
        self.script["scenes"].append(copy.deepcopy(self.script["scenes"][0]))
        with self.assertRaisesRegex(ContractError, "duplicate"):
            self.validate()
        self.script["scenes"].pop()
        self.script["scenes"][0]["anchor"] = "not the narration"
        with self.assertRaisesRegex(ContractError, "literal excerpt"):
            self.validate()
        self.script["scenes"][0]["anchor"] = self.script["scenes"][0]["narration"]
        self.script["unknown"] = True
        with self.assertRaisesRegex(ContractError, "unknown fields"):
            self.validate()

    def test_budget(self):
        self.script["budget"]["cost_limit"] = 1
        with self.assertRaisesRegex(ContractError, "offline budget"):
            self.validate()
        self.script["budget"]["cost_limit"] = 0
        self.script["budget"]["cost_actual"] = 0.5
        with self.assertRaisesRegex(ContractError, "budget exceeded"):
            self.validate()

    def test_duplicate_json_key(self):
        p = self.root / "dup.json"
        p.write_text('{"revision":1,"revision":2}', encoding="utf-8")
        with self.assertRaisesRegex(ContractError, "duplicate JSON key"):
            read_json(p)

    def test_cli_exit_and_never_approve(self):
        cmd = [sys.executable, str(HERE/"validate.py"), str(self.root/"script.json"),
               "--media", str(self.root/"media.json"), "--mode", "edit"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertFalse(json.loads(result.stdout)["publication_authorized"])
        self.media["assets"][0]["permission"] = "denied"
        (self.root/"media.json").write_text(json.dumps(self.media), encoding="utf-8")
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stdout)

    def test_schema_reproducible(self):
        expected = (HERE / "schema.json").read_bytes()
        target = self.root / "create_schema.py"
        shutil.copyfile(HERE / "create_schema.py", target)
        subprocess.run([sys.executable, str(target)], check=True)
        self.assertEqual(expected, (self.root / "schema.json").read_bytes())


if __name__ == "__main__":
    unittest.main()
