"""Contratos de orden, aislamiento y recuperación. Ningún texto de producción."""

import json
import tempfile
import unittest
from pathlib import Path

from catalog import inventory
from catalog_examples import ROOT
from catalog_experiment import Observation, experiment, factor, rate

REF = {
    "id": "I_KGgQAM1iU",
    "kind": "external",
    "source": "jcval94/ytb_history@b49baf2d0d4b272e6076fea49ba61b10cdbd3dc4/data/editorial/index/fec-9301265.json",
}
FIXED = {
    "model": "fixture",
    "reasoning": "none",
    "config": {"temperature": 0},
    "seed": 1,
    "attempt": 1,
    "prompt_id": "synthetic-1",
    "budget": 0,
    "duration_s": 720,
    "voice": "silent",
    "evidence_revision": "fixture-1",
    "adapter_revision": "fixture-1",
}


class ExperimentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = inventory([ROOT])
        cls.ids = {key.split("/")[-2]: key for key in cls.catalog["episode_order"]}
        cls.plan = [cls.ids[name] for name in ("capitulos", "video-opening", "guion")]

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.calls = []

        def fake(previous, request, refs):
            self.calls.append(request)
            return Observation(previous + [len(request)], (refs[0]["id"],), 0)

        self.adapters = dict.fromkeys(self.plan, fake)

    def trial(self, key, order=None, controls=FIXED, **kwargs):
        return experiment(
            self.catalog,
            order or self.plan,
            self.adapters,
            [],
            self.folder / key,
            run_id=key,
            result_id="result-" + key,
            controls=controls,
            request="Prueba",
            references=[REF],
            **kwargs,
        )

    def test_optional_parts(self):
        if "partes" not in self.ids:
            self.skipTest("Se requiere C2")
        c, _, g = self.plan
        part = self.ids["partes"]
        with self.assertRaises(ValueError):
            self.trial("late", [c, g, part])
        with self.assertRaises(ValueError):
            self.trial("early", [part, g])
        blocked = self.trial("blocked", [c, part, g])
        self.assertEqual(blocked["events"][-1]["status"], "blocked")
        self.adapters[part] = self.adapters[c]
        self.assertEqual(self.trial("ok", [c, part, g])["applied"], [c, part, g])

    def test_default_control_delayed(self):
        first = self.trial("first")
        self.assertEqual(first["cost"], 0)
        self.assertEqual(first["narrative_used"], [REF["id"]])
        self.assertEqual(first["applied"], self.plan)
        self.assertEqual([r["id"] for r in first["consulted"]], ["JC-001", "JC-002"])
        self.assertIn("JC-001", self.calls[0])
        self.assertNotIn("alteramos las dimensiones", json.dumps(first))
        self.assertIsNone(first["human_rating"])
        self.assertEqual(len(first["available"]), len(self.catalog["skills"]))
        base = self.trial("base", exposure="control")
        self.assertEqual(self.calls[3:6], ["Prueba"] * 3)
        late = self.trial("late", exposure=self.plan[-1])
        self.assertEqual(self.calls[6:8], ["Prueba"] * 2)
        self.assertIn("JC-002", self.calls[-1])
        self.assertEqual(factor(first, base), "presence")
        self.assertEqual(factor(first, late), "example_order")

    def test_real_offline_prompt(self):
        from catalog_prompt import prepare

        draft = "Material sintético de prueba."
        base, control = prepare(
            self.catalog, draft, self.folder / "base", "base", exposure="control"
        )
        actual, trial = prepare(self.catalog, draft, self.folder / "trial", "trial")
        self.assertEqual(factor(control, trial), "presence")
        self.assertEqual(base["sistema"], actual["sistema"])
        start = actual["usuario"].index("\n\nReferencias de voz")
        tail = base["usuario"][start:]
        self.assertTrue(actual["usuario"].endswith(tail))
        self.assertEqual(base["usuario"][:start], actual["usuario"][:start])
        self.assertIn("[JC-001", actual["usuario"])
        self.assertIn("[JC-002", actual["usuario"])
        self.assertNotIn("JC-003", actual["usuario"])
        self.assertNotIn("R1-05", actual["usuario"])
        self.assertNotIn(draft, (self.folder / "trial").read_text("utf8"))

    def test_order_and_confound(self):
        early = self.trial("one")
        a, b, c = self.plan
        other = self.trial("two", order=[a, c, b])
        self.assertEqual(factor(early, other), "skill_order")
        swapped = self.trial("first-swap", order=[b, a, c])
        self.assertEqual(factor(early, swapped), "skill_order")
        delayed = self.trial("both", order=[b, a, c], exposure=a)
        with self.assertRaises(ValueError):
            factor(early, delayed)
        for key, value in [
            ("model", "changed"),
            ("reasoning", "high"),
            ("duration_s", 60),
        ]:
            candidate = self.trial(key, order=[a, c, b], controls={**FIXED, key: value})
            with self.assertRaises(ValueError):
                factor(early, candidate)

    def test_recovery(self):
        def stop(*args):
            raise KeyboardInterrupt

        self.adapters[self.plan[1]] = stop
        with self.assertRaises(KeyboardInterrupt):
            self.trial("interrupted")
        row = json.loads((self.folder / "interrupted").read_text("utf8"))
        self.assertEqual(row["applied"], self.plan[:1])
        self.assertEqual(row["events"][-1]["status"], "running")
        with self.assertRaises(FileExistsError):
            self.trial("interrupted")

    def test_invalid_reference(self):
        self.adapters[self.plan[0]] = lambda *args: Observation("fixture", ("unknown",))
        with self.assertRaises(ValueError):
            self.trial("bad")
        self.assertEqual(
            json.loads((self.folder / "bad").read_text("utf8"))["status"], "failed"
        )

    def test_missing_cost_and_ballot(self):
        self.adapters[self.plan[1]] = lambda *args: Observation([])
        r = self.trial("test")
        self.assertIsNone(r["cost"])
        trace = self.folder / "test"
        original = trace.read_bytes()
        options = {
            "reviewer": "fixture",
            "blind": True,
            "keep_watching": "maybe",
            "comment": "synthetic",
        }
        with self.assertRaises(ValueError):
            rate(trace, self.folder / "bad", score=11, **options)
        ballot = rate(trace, self.folder / "ballot", score=5, **options)
        self.assertEqual(ballot["output_sha256"], r["output_sha256"])
        self.assertEqual(original, trace.read_bytes())
        with self.assertRaises(FileExistsError):
            rate(trace, self.folder / "ballot", score=5, **options)

    def test_blind_pair_and_mismatch(self):
        from catalog_experiment import paired_delta

        a = self.trial("a")
        b = self.trial("b", exposure=self.plan[-1])
        opts = {
            "reviewer": "fixture",
            "blind": True,
            "keep_watching": "maybe",
            "comment": "",
        }
        first = rate(self.folder / "a", self.folder / "x", score=2, **opts)
        last = rate(self.folder / "b", self.folder / "y", score=4, **opts)
        self.assertEqual(paired_delta(a, b, first, last)["points_b_minus_a"], 2)
        for other in [
            first,
            {**last, "blind": False},
            {**last, "reviewer": "different"},
        ]:
            with self.assertRaises(ValueError):
                paired_delta(a, b, first, other)

    def test_cost_and_skips(self):
        self.adapters[self.plan[0]] = lambda *args: Observation([], cost_usd=0.03)
        self.assertEqual(self.trial("cost")["cost"], 0.03)
        self.adapters.pop(self.plan[0])
        partial = self.trial("partial")
        self.assertEqual(partial["status"], "partial")
        self.assertNotIn(self.plan[-1], partial["applied"])
        self.assertEqual(partial["consulted"], [])


if __name__ == "__main__":
    unittest.main()
