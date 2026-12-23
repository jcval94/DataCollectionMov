"""Bob Ross entry-pack contract tests (static, offline, no model execution).

The 18-question Question Forge V2 bank supersedes the historical 12-arc
QUESTION_BANK/question_graph. Historical intake artifacts remain readable;
this suite deliberately tests only the canonical entry-pack contract.
"""
import csv
import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "entry_pack"
SHARED = ROOT.parents[1] / "shared"
MODEL_CATALOG = SHARED / "model_catalog" / "MODEL_SET.md"
QUESTION_FORGE = SHARED / "skills" / "question-forge" / "SKILL.md"
DATA = ROOT / "data" / "elements-by-episode.csv"
SHA256 = "42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf"


def read_json(name):
    return json.loads((PACK / name).read_text(encoding="utf-8"))


class EntryPackTests(unittest.TestCase):
    def test_original_snapshot_metadata(self):
        md = read_json("metadata.json")
        self.assertEqual(hashlib.sha256(DATA.read_bytes()).hexdigest(), SHA256)
        self.assertEqual(md["sha256"], SHA256)
        self.assertEqual(md["rows"], 403)
        self.assertEqual(md["columns"], 69)
        self.assertEqual(md["binary_columns"], 67)
        self.assertEqual(md["host_rows"] + md["guest_rows"], 403)
        self.assertEqual(md["research_approval"], "PENDING")
        self.assertEqual(md["storytelling_approval"], "BLOCKED")
        self.assertEqual(md["video_approval"], "BLOCKED")

    def test_samples_are_real_subsets_with_matching_ids(self):
        with DATA.open(newline="", encoding="utf-8") as f:
            original = list(csv.DictReader(f))
        with (PACK / "sample_raw.csv").open(newline="", encoding="utf-8") as f:
            sample = list(csv.DictReader(f))
        with (PACK / "sample_features.csv").open(newline="", encoding="utf-8") as f:
            features = list(csv.DictReader(f))
        self.assertEqual(len(original), 403)
        self.assertEqual(len(sample), len(features))
        self.assertEqual(len(sample), read_json("metadata.json")["sample_rows"])
        self.assertEqual(len(sample[0]), 69)
        self.assertEqual(len(features[0]), 16)
        lookup = {row["EPISODE"]: row for row in original}
        self.assertEqual(len(lookup), 403)
        self.assertEqual(len({row["EPISODE"] for row in sample}), len(sample))
        for row in sample:
            self.assertIn(row["EPISODE"], lookup)
            self.assertEqual(row, lookup[row["EPISODE"]])
        self.assertEqual(
            {row["EPISODE"] for row in sample},
            {row["EPISODE"] for row in features},
        )
        self.assertTrue(any(int(row["GUEST"]) for row in sample))
        self.assertTrue(any(not int(row["GUEST"]) for row in sample))

    def test_canonical_bank_has_18_complete_conditional_arcs(self):
        bank = read_json("questions_master.json")
        questions = bank["questions"]
        self.assertEqual(len(questions), 18)
        self.assertEqual(
            [q["id"] for q in questions],
            [f"BR-{i:02d}" for i in range(1, 19)],
        )
        models = set(re.findall(
            r"^[|] *(M[0-9]{2}) *[|]",
            MODEL_CATALOG.read_text(encoding="utf-8"),
            re.M,
        ))
        self.assertTrue({f'M{i:02d}' for i in range(1, 25)} <= models)
        master = (PACK / "QUESTIONS_MASTER.md").read_text(encoding="utf-8")
        self.assertEqual(master.count("### BR-"), len(questions))
        for q in questions:
            for key in (
                "title", "root", "o1", "o2", "o3", "o2_trigger",
                "o3_trigger", "rival_hypothesis", "model_name", "model_why",
                "model_where", "model_baseline", "model_validation",
                "stat", "stat_why", "stat_where", "data", "visual",
            ):
                self.assertTrue(q.get(key), f"{q['id']} missing {key}")
            self.assertTrue(q["o2_trigger"].startswith("CONDICIONAL:"))
            self.assertTrue(q["o3_trigger"].startswith("CONDICIONAL:"))
            self.assertEqual(q["design_status"], "PLAN_ONLY")
            self.assertIn(q["model"], models)
            for key in ("grain", "population", "measure", "denominator", "time_basis"):
                self.assertTrue(q["estimand"].get(key), f"{q['id']} {key}")
            self.assertIn(f"### {q['id']} ·", master)

    def test_new_questions_are_planned_and_traceable(self):
        questions = read_json("questions_master.json")["questions"]
        new = [q for q in questions if q['id'] in ('BR-15', 'BR-16', 'BR-17')]
        self.assertEqual([q["origin"] for q in new], ["JC", "ADL", "ADL"])
        self.assertTrue(new[0]["status"].startswith("BLOCKED_EXTERNAL"))
        for q in new:
            self.assertNotIn("execution", q)
            self.assertTrue(q["motivation"])
            self.assertTrue(q["evidence_context"])
            file, anchor = q["methodology_ref"].split("#")
            protocol = (PACK / file).read_text(encoding="utf-8")
            self.assertIn(f'id="{anchor}"', protocol)
            self.assertIn(q["methodology_ref"], (PACK / "QUESTIONS_MASTER.md").read_text())
        self.assertIn("Regresión supervisada", new[0]["model_name"])
        self.assertIn("Random Forest", new[0]["model_name"])
        self.assertIn("leave-one-season-out", new[0]["model_validation"])
        for q in new:
            for ref in q["evidence_refs"]:
                self.assertTrue((PACK / ref.split("#")[0]).is_file(), ref)
        reg = json.loads((ROOT / "research/execution_registry.json").read_text())
        self.assertEqual(reg["HF02"], "PENDING")
        self.assertTrue(all(q["id"] not in reg["executions"] for q in new))

    def test_br18_artist_comparison_is_unexecuted_and_blocked(self):
        bank = read_json("questions_master.json")
        q = next(q for q in bank["questions"] if q["id"] == "BR-18")
        self.assertEqual(q["origin"], "JC")
        self.assertEqual(q["design_status"], "PLAN_ONLY")
        self.assertEqual(q["status"], "BLOCKED_EXTERNAL_COMPARABLE_CORPUS")
        self.assertEqual(q["model"], "M05")
        self.assertTrue(q["motivation"])
        self.assertTrue(q["evidence_context"])
        self.assertNotIn("execution", q)
        self.assertEqual(bank["question_bank_revision"]["added"], ["BR-18"])
        self.assertEqual(bank["question_bank_revision"]["previous_count"], 17)
        for ref in q["evidence_refs"]:
            self.assertTrue((PACK / ref.split("#")[0]).is_file(), ref)
        registry = json.loads((ROOT / "research/execution_registry.json").read_text())
        self.assertNotIn("BR-18", registry["executions"])
        self.assertEqual(registry["approval"], "PENDING")
        self.assertEqual(registry["HF02"], "PENDING")
        self.assertEqual(registry["audiovisual"], "BLOCKED")

    def test_single_question_section_and_no_audiovisual(self):
        html = (ROOT / "research_guide.html").read_text(encoding="utf-8")
        self.assertEqual(html.count('id="preguntas"'), 1)
        self.assertNotIn('id="investigaciones"', html)
        self.assertNotIn('02B /', html)
        self.assertEqual(html.count('class="story-arc"'), 18)
        for number in range(1, 19):
            self.assertIn(f'id="br-{number:02d}"', html)
        self.assertIn("PENDIENTE DE APROBACIÓN", html)
        self.assertIn("linfoma", html.lower())

    def test_legacy_intake_retained_without_becoming_canonical(self):
        self.assertTrue((PACK / "QUESTION_BANK.md").exists())
        self.assertTrue((ROOT / "intake" / "qa_intake.cjs").exists())
        self.assertTrue((PACK / "skills" / "research-question-architect" / "SKILL.md").exists())
        self.assertTrue(QUESTION_FORGE.exists())
        self.assertTrue((SHARED / "validators" / "validate_entry_pack.py").exists())



class HumanFeedbackProtocolTests(unittest.TestCase):
    """The scientific feedback protocol is reusable and cannot imply approval."""

    def test_human_feedback_files_and_schema(self):
        templates = SHARED / "templates"
        spec = templates / "HUMAN_FEEDBACK_CHECKPOINT_TEMPLATE.md"
        html = templates / "HUMAN_FEEDBACK_REPORT_TEMPLATE.html"
        schema_path = templates / "HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json"
        plan = PACK / "HUMAN_FEEDBACK_CHECKPOINTS.md"
        index = ROOT / "human_feedback" / "README.md"
        for p in (spec, html, schema_path, plan, index):
            self.assertTrue(p.is_file(), str(p))
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        self.assertEqual(
            schema["properties"]["checkpoint_id"]["enum"],
            ["HF-00", "HF-01", "HF-02", "HF-03", "HF-04", "HF-05"],
        )
        self.assertIn("decision_status", schema["required"])
        self.assertIn("executive_summary", schema["required"])
        self.assertIn("charts", schema["required"])
        self.assertIn("qa", schema["required"])
        for checkpoint in ("HF-00", "HF-01", "HF-02", "HF-03", "HF-04"):
            self.assertIn(checkpoint, plan.read_text(encoding="utf-8"))
        self.assertIn("NO ejecutados", index.read_text(encoding="utf-8"))

    def test_report_executive_summary_precedes_charts(self):
        html = (SHARED / "templates" / "HUMAN_FEEDBACK_REPORT_TEMPLATE.html").read_text(
            encoding="utf-8"
        )
        self.assertTrue(
            0 < html.index('id="summary-title"') < html.index('id="charts-title"')
        )
        self.assertIn("Resumen ejecutivo", html)
        self.assertIn("NUNCA", html.upper())
        self.assertIn("FIGURA PRINCIPAL PENDIENTE DE EVIDENCIA", html)
        self.assertIn("PRUEBA ADVERSARIAL PENDIENTE", html)
        self.assertIn("max-width:760px", html)
        self.assertEqual(html.count("<figure"), 3)

    def test_next_chat_enforces_feedback_without_fake_approvals(self):
        prompt = (PACK / "PROMPT_NEXT_CHAT_2026-11-19.md").read_text(encoding="utf-8")
        handoff = (PACK / "HANDOFF_2026-11-19.md").read_text(encoding="utf-8")
        self.assertIn("HUMAN_FEEDBACK_CHECKPOINTS.md", prompt)
        self.assertIn("Resumen ejecutivo", prompt)
        self.assertIn("HF-02", prompt)
        self.assertIn("HF-04", prompt)
        self.assertIn("HUMAN_FEEDBACK_CHECKPOINTS.md", handoff)
        self.assertIn("NO ejecutados", handoff)


if __name__ == "__main__":
    unittest.main()
