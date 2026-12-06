import json
import os
from pathlib import Path
import unittest

from audit_pr20 import ari, archived_pair, audit, parse_payload
from build import render
from comparison_contract import compare, consensus, posterior_summary, pending_gate

HERE = Path(__file__).resolve().parent


class TestContract(unittest.TestCase):
    def test_ari_permutation(self):
        self.assertEqual(ari([0, 0, 1, 1], [8, 8, 2, 2]), 1)
        self.assertAlmostEqual(ari([0, 0, 1, 1], [0, 1, 0, 1]), -.5)

    def test_degenerate(self):
        self.assertEqual(archived_pair([0, 0], [1, 1]), (None, 2))
        self.assertEqual(archived_pair([-1, -1], [1, 2]), (None, 0))
        self.assertIsNone(compare({"A":0,"B":0},{"A":0,"B":0})["assigned_ari"])

    def test_key_matching(self):
        a = {"A":0, "B":0, "C":1, "D":1, "E":1}
        b = {"D":4,"C":4,"B":2,"A":2,"Z":3}
        hit = compare(a,b)
        self.assertEqual(hit["assigned_ari"], 1)
        self.assertEqual(hit["only_a"], ["E"])
        self.assertEqual(hit["only_b"], ["Z"])
        self.assertEqual(sum(r["n"] for r in hit["transitions"]), 4)

    def test_noise_conditional_can_hide_abstention(self):
        a = dict(zip("ABCDEF", [0,0,1,1,1,1]))
        b = dict(zip("ABCDEF", [4,4,5,5,-1,-1]))
        r = compare(a,b)
        self.assertEqual(r["assigned_ari"], 1)
        self.assertEqual(r["joint_coverage"], 4/6)
        self.assertEqual(r["noise_disagreement"], 2)
        self.assertLess(r["singleton_noise_ari"], 1)

    def test_noise_is_not_one_group(self):
        a = dict(zip("ABCD", [0,0,-1,-1]))
        b = dict(zip("ABCD", [1,1,2,2]))
        r = compare(a,b)
        self.assertIsNone(r["assigned_ari"])
        self.assertLess(r["singleton_noise_ari"], 1)

    def test_consensus_support(self):
        p = {"medoids":{"A":0,"B":0,"C":1}, "hierarchical":{"A":1,"B":2,"C":1},
             "density":{"A":0,"B":-1,"C":0}}
        pair = next(r for r in consensus(p) if (r["i"],r["j"]) == ("A","B"))
        self.assertEqual(pair["consensus"], .5)
        self.assertEqual(pair["votes"], 2)
        self.assertEqual(pair["disagreement"], 1)

    def test_consensus_missing_and_undefined(self):
        p = {"a":{"A":0,"B":-1}, "b":{"A":1,"C":1}}
        r = {(v["i"],v["j"]):v for v in consensus(p)}
        self.assertIsNone(r["A","B"]["consensus"])
        self.assertIsNone(r["A","C"]["disagreement"])
        self.assertEqual(r["A","C"]["votes"], 1)

    def test_posterior(self):
        self.assertAlmostEqual(posterior_summary([.5,.5])["normalized_entropy"], 1)
        self.assertAlmostEqual(posterior_summary([.9,.1])["margin"], .8)
        self.assertEqual(posterior_summary([1])["normalized_entropy"], 0)
        with self.assertRaises(ValueError):
            posterior_summary([.9,.9])

    def test_gate_never_self_activates(self):
        for registry in ({"HF02":"PENDING"}, {"HF02":"APPROVED"}, {}):
            with self.assertRaises(PermissionError):
                pending_gate(registry)

    def test_untrusted_html(self):
        with self.assertRaises(ValueError):
            parse_payload('<script>untrusted()</script>')
        self.assertEqual(parse_payload('<script type="application/json" id="results">{}</script>'), {})

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            compare({"A":-2,"B":0}, {"A":0,"B":0})
        with self.assertRaises(ValueError):
            compare({"A":0}, {"B":0})

    def test_report_structure(self):
        from html.parser import HTMLParser
        class Parser(HTMLParser):
            def __init__(self):
                super().__init__()
                self.ids, self.links, self.tags = [], [], []
            def handle_starttag(self, tag, attrs):
                a = dict(attrs)
                self.tags.append(tag)
                if "id" in a: self.ids.append(a["id"])
                if tag == "a": self.links.append(a["href"])
        p = Parser()
        p.feed((HERE/"index.html").read_text(encoding="utf-8"))
        self.assertEqual(len(p.ids),len(set(p.ids)))
        self.assertNotIn("script",p.tags)
        self.assertNotIn("iframe",p.tags)
        self.assertNotIn("img",p.tags)
        self.assertIn("../../visualization/atlas/index.html",p.links)
        self.assertIn("../../visualization/clusters/index.html",p.links)
        self.assertIn("ross-br09-audit-tiny-cluster",p.ids)
        self.assertEqual(p.tags.count("svg"),1)

    @unittest.skipUnless(os.environ.get("BR09_AUDIT_SOURCE"), "requires archived O1")
    def test_report_deterministic_and_gate(self):
        import tempfile
        source = Path(os.environ["BR09_AUDIT_SOURCE"])
        actual = render(source/"o1_results.json",source/"execution_registry.json")
        self.assertEqual(actual, (HERE/"index.html").read_text(encoding="utf-8"))
        self.assertIn("378 (99.2%)",actual)
        self.assertIn("3 (0.8%)",actual)
        self.assertIn("0.333",actual)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"reg.json"
            p.write_text('{"HF02":"APPROVED"}')
            with self.assertRaises(ValueError):
                render(source/"o1_results.json",p)

    @unittest.skipUnless(os.environ.get("BR09_AUDIT_SOURCE"), "requires pinned draft PR20 evidence")
    def test_real_archive_integrity_not_model(self):
        observed = audit(os.environ["BR09_AUDIT_SOURCE"])
        self.assertEqual(observed, json.loads((HERE/"audit_checks.json").read_text()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
