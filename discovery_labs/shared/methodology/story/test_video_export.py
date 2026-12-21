"""Portable T10 integration tests against the real T13 validator."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from export_video import compile_package, json_bytes, t13

HERE = Path(__file__).resolve().parent


class VideoExport(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory(prefix="t10-test-")
        self.addCleanup(root.cleanup)
        self.root = Path(root.name)
        inputs = self.root / "input"
        subprocess.run(["node", str(HERE / "video_fixture.cjs"), str(inputs)], check=True)
        self.paths = {name: inputs / (name + ".json") for name in ("source", "ledger", "approvals")}
        self.source, self.ledger, self.approvals = (t13.read_json(path)[0] for path in self.paths.values())
        self.schema = t13.read_json(t13.HERE / "schema.json")[0]

    def write_pinned(self):
        for name in ("source", "ledger"):
            self.paths[name].write_bytes(json_bytes(getattr(self, name)))
        self.approvals["story"]["source_sha256"] = t13.read_json(self.paths["source"])[1]
        for decision in ("research", "story"):
            self.approvals[decision]["ledger_sha256"] = t13.read_json(self.paths["ledger"])[1]
        self.paths["approvals"].write_bytes(json_bytes(self.approvals))

    def export(self):
        return compile_package(*self.paths.values(), self.schema)

    def run_cli(self, out):
        return subprocess.run([sys.executable, str(HERE / "export_video.py"), str(self.paths["source"]),
                               "--ledger", str(self.paths["ledger"]), "--approvals", str(self.paths["approvals"]),
                               "--out", str(out)], capture_output=True, text=True, cwd=self.root)

    def test_exact_reconstruction_and_consumer(self):
        out = self.root / "output con espacios"
        r = self.run_cli(out)
        self.assertEqual(r.returncode, 0, r.stderr)
        script = json.loads((out / "script.json").read_bytes())
        board = json.loads((out / "storyboard.json").read_bytes())
        expected = self.source["narration"].encode()
        self.assertEqual((out / "locucion.txt").read_bytes(), expected)
        self.assertEqual("\n\n".join(s["narration"] for s in script["scenes"]).encode(), expected)
        self.assertEqual([s["narration"] for s in script["scenes"]], [s["narration"] for s in board["scenes"]])
        self.assertEqual([s["id"] for s in script["scenes"]], [s["id"] for s in self.source["scenes"]])
        self.assertEqual([c["id"] for s in script["scenes"] for c in s["cues"]],
                         [c["id"] for s in self.source["scenes"] for c in s["cues"]])
        self.assertEqual([r for s in board["scenes"] for r in s["roles"]], ["contexto", "pregunta", "datos", "cierre"])
        self.assertEqual({axis for s in script["scenes"] for axis in s["times"]}, {"estimated"})
        self.assertEqual(script["scenes"][-1]["times"]["estimated"], [56, 64])
        self.assertEqual(board["script_sha256"], hashlib.sha256((out / "script.json").read_bytes()).hexdigest())
        self.assertEqual(board["scenes"][1]["evidence"], self.ledger["claims"])
        self.assertFalse(board["publication_authorized"])
        self.assertFalse(board["asset_rights_verified"])
        self.assertEqual(board["approval_scope"], "synthetic_fixture")
        chart = script["scenes"][5]
        self.assertEqual(chart["cues"][0]["alternative_cue_id"], chart["cues"][1]["id"])
        self.assertEqual([sum(row[i] for row in chart["chart"]["tabla"][1:]) for i in (1, 2)], [6, 6])
        self.assertEqual(sum(a == b == 1 for _, a, b in chart["chart"]["tabla"][1:]), 2)
        report = subprocess.check_output([sys.executable, str(t13.HERE / "validate.py"), str(out / "script.json")])
        self.assertTrue(json.loads(report)["valid"])
        self.assertEqual({p.name: p.read_bytes() for p in out.iterdir()}, self.export())
        self.assertNotEqual(self.run_cli(out).returncode, 0)
        self.assertEqual((out / "locucion.txt").read_bytes(), expected)

    def test_structure_alone_never_approves_draft(self):
        self.source["status"] = "draft"
        self.write_pinned()
        out = self.root / "not-created"
        r = self.run_cli(out)
        self.assertEqual(r.returncode, 1)
        self.assertIn("draft", r.stderr)
        self.assertFalse(out.exists())

    def test_orphan_claim(self):
        self.source["scenes"][1]["claims"][0]["id"] = "bikes:absent"
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "orphan claim"):
            self.export()

    def test_stale_claim_revision(self):
        self.source["scenes"][1]["claims"][0]["revision"] = 2
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "stale claim"):
            self.export()

    def test_missing_approval_file(self):
        self.paths["approvals"].unlink()
        out = self.root / "not-created"
        self.assertEqual(self.run_cli(out).returncode, 1)
        self.assertFalse(out.exists())

    def test_research_and_story_are_separate_records(self):
        self.approvals["story"]["decision_ref"] = self.approvals["research"]["decision_ref"]
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "distinct"):
            self.export()

    def test_content_edit_requires_fresh_story_approval(self):
        self.source["scenes"][0]["visual_purpose"] = "Otra imagen"
        self.paths["source"].write_bytes(json_bytes(self.source))
        with self.assertRaisesRegex(t13.ContractError, "story approval"):
            self.export()

    def test_revision_changes_do_not_renumber_stable_ids(self):
        before = json.loads(self.export()["script.json"])
        self.source["revision"] = 2
        self.approvals["story"]["revision"] = 2
        self.source["scenes"][0]["visual_purpose"] = "Otra imagen sintética"
        self.write_pinned()
        after = json.loads(self.export()["script.json"])
        self.assertEqual([s["id"] for s in before["scenes"]], [s["id"] for s in after["scenes"]])
        self.assertEqual([s["cues"] for s in before["scenes"]], [s["cues"] for s in after["scenes"]])
        self.assertEqual(after["revision"], 2)

    def test_evidence_change_invalidates_both_decisions(self):
        self.ledger["claims"][0]["limitations"].append("Otra limitación")
        self.paths["ledger"].write_bytes(json_bytes(self.ledger))
        with self.assertRaisesRegex(t13.ContractError, "research approval"):
            self.export()
        self.approvals["research"]["ledger_sha256"] = t13.read_json(self.paths["ledger"])[1]
        self.paths["approvals"].write_bytes(json_bytes(self.approvals))
        with self.assertRaisesRegex(t13.ContractError, "story approval"):
            self.export()

    def test_fixture_cannot_be_relabelled_as_real(self):
        self.source["synthetic"] = self.ledger["synthetic"] = self.approvals["synthetic"] = False
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "research approval"):
            self.export()

    def test_fixture_commit_not_accepted_as_real_record(self):
        self.source["synthetic"] = self.ledger["synthetic"] = self.approvals["synthetic"] = False
        for name in ("research", "story"):
            self.approvals[name]["state"] = self.approvals[name]["state"].removeprefix("FIXTURE_")
            self.approvals[name]["decision_ref"] = f"example.invalid/{name}"
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "research approval"):
            self.export()

    def test_draft_claim_cannot_be_exported(self):
        self.ledger["claims"][0]["status"] = "draft"
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "not eligible"):
            self.export()

    def test_repeated_anchor_rejected_even_across_scenes(self):
        first, second = self.source["scenes"][:2]
        self.source["narration"] = self.source["narration"].replace(second["anchor"], second["anchor"] + " " + first["anchor"])
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "anchor must occur exactly once"):
            self.export()

    def test_wrong_cue_alternative(self):
        self.source["scenes"][5]["cues"][0]["alternative_cue_id"] = self.source["scenes"][0]["cues"][0]["id"]
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "incompatible alternative"):
            self.export()

    def test_timing_gap_or_measured_timing_not_allowed(self):
        self.source["scenes"][1]["estimated_s"][0] += 1
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "contiguous"):
            self.export()
        self.source["scenes"][1]["estimated_s"][0] -= 1
        self.source["scenes"][1]["first_cut"] = [0, 1]
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "expected fields"):
            self.export()

    def test_missing_editorial_role(self):
        self.source["scenes"][0]["roles"].remove("pregunta")
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "retain contexto"):
            self.export()

    def test_paragraph_mismatch(self):
        self.source["narration"] += "\n\nPárrafo sin escena."
        self.write_pinned()
        with self.assertRaisesRegex(t13.ContractError, "one nonempty"):
            self.export()

    def test_no_future_media_permission(self):
        script = json.loads(self.export()["script.json"])
        common = {k: script[k] for k in ("episode_id", "revision", "schema_version", "synthetic", "language")}
        digest = hashlib.sha256(self.export()["script.json"]).hexdigest()
        media = {**common, "kind": "media", "script_sha256": digest, "assets": []}
        report = t13.validate_pair(script, media, digest)
        self.assertEqual(report["unresolved_required"], ["bikes:s2:screen"])
        with self.assertRaisesRegex(t13.ContractError, "required cue unresolved"):
            t13.validate_pair(script, media, digest, root=self.root, edit=True)


if __name__ == "__main__":
    unittest.main()
