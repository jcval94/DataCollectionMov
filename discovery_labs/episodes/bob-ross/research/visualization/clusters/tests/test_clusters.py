"""Offline acceptance for the reconstructed companion, against frozen main."""
import copy
import csv
import json
import re
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from urllib.parse import urlsplit
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import build as b
from validate_manifest import validate_manifest

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])

class ClusterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.grid, cls.host, cls.methods = b.load()
        cls.outputs = b.build()
        cls.html = cls.outputs["index.html"]
        cls.configs = json.loads(re.search(r'<script type="application/json" id="adl-report-charts">(.*?)</script>', cls.html, re.S)[1])
        cls.reg = b.read_json(b.REGISTRY)

    def test_frozen_sources_and_coverage(self):
        self.assertEqual(len(self.host), 381)
        self.assertEqual({e["id"] for e in self.host.values() if e["zero"]}, b.ZERO_IDS)
        self.assertEqual(b.sha(b.O1), b.read_json(b.RUN)["output_sha256"]["o1_results.json"])
        self.assertEqual(b.sha(b.ASSIGNMENTS), b.read_json(b.RUN)["output_sha256"]["cluster_assignments.csv"])

    def test_size_grid_matches_archived(self):
        self.assertEqual([g["k"] for g in self.grid], list(range(2,7)))
        for g, v in zip(self.grid, self.configs[1]["views"]):
            self.assertEqual(g["sizes"], [r["value"] for r in v["rows"]])
            self.assertEqual(sum(r["value"] for r in v["rows"]), 381)
            self.assertEqual(v["context"]["n"], 381)
            self.assertEqual(g["medoids"], [r["medoid"] for r in v["rows"]])
        self.assertEqual(self.configs[1]["spec"]["valueDomain"], [0,381])

    def test_silhouette_is_archived_only(self):
        c = self.configs[0]
        self.assertEqual([r["value"] for r in c["views"][0]["rows"]],
                         [g["silhouette_same_jaccard_space"] for g in self.grid])
        self.assertEqual(c["spec"]["valueDomain"], [-1,1])
        self.assertEqual(c["chart"]["dataset_hash"], b.sha(b.O1))

    def test_rare_and_representatives_link_to_atlas(self):
        parser = Links(); parser.feed(self.html)
        links = {x.split("observation=")[1] for x in parser.links if "observation=" in x}
        observed = {ep["id"] for ep in self.host.values() if ep["profileSupport"] == 1}
        self.assertEqual(links, observed | b.ZERO_IDS | {m for g in self.grid for m in g["medoids"]})
        self.assertIn(f"Perfiles únicos archivados · {len(observed)} episodios", self.html)
        self.assertIn("1/403", self.html)

    def test_existing_views_reused(self):
        parser = Links(); parser.feed(self.html)
        for ident in ("cluster-profile","cluster-transition-euclidean","cluster-transition-without_tree","ross-o1-k4"):
            self.assertIn("../integration/cluster_review.html#"+ident, parser.links)
            self.assertNotIn('data-adl-mount="'+ident+'"',self.html)
        self.assertIn("../atlas/index.html",parser.links)

    def test_held_o2_not_serialized(self):
        self.assertEqual(self.reg["HF02"], "PENDING")
        self.assertEqual(self.reg["executions"]["BR-09"]["o2_publication_status"], "WITHHELD_PENDING_HF02")
        manifest = json.loads(self.outputs["manifest.json"])
        self.assertNotIn("progressive_results/",json.dumps(manifest))
        self.assertEqual({c["chart"]["data_source"] for c in self.configs}, {b.repo_ref(b.O1)})
        for token in ("leave_one_season_out", "aligned_changes_k4", "ari_jaccard_euclidean_k4", "complete_case_grid",
                      "0.10912138346241812", "0.5752363034826563"):
            self.assertNotIn(token,self.html)
        self.assertIn("../../../human_feedback/HF-02/v02/report.html",self.html)

    def test_fail_closed_if_gate_changes(self):
        for key, value in (("approval","APPROVED"),("HF02","APPROVED"),("audiovisual","ACTIVE")):
            reg = copy.deepcopy(self.reg); reg[key] = value
            with self.assertRaises(ValueError): b.validate_gate(reg)
        reg = copy.deepcopy(self.reg); reg["executions"]["BR-09"]["o2_publication_status"] = "APPROVED"
        with self.assertRaises(ValueError): b.validate_gate(reg)

    def test_catalog_rejects_new_results_and_unknown_fields(self):
        cat = b.read_json(b.CATALOG)
        for changes in ({"status":"MEASURED"},{"artifact":"fake.json"},{"silhouette":0.92}):
            altered = copy.deepcopy(cat); altered["methods"][1].update(changes)
            with self.assertRaises(ValueError): b.validate_catalog(altered)
        extra = copy.deepcopy(cat); desc = copy.deepcopy(extra["methods"][-1]); desc.update(id="new-method",name="New plan")
        extra["methods"].append(desc)
        self.assertEqual(len(b.validate_catalog(extra)),5)

    def test_rep_validation_rejects_corrupt_k_grid(self):
        o1 = b.read_json(b.O1); atlas = b.read_json(b.ATLAS)
        with b.ASSIGNMENTS.open(encoding="utf-8", newline="") as fh: assignments = list(csv.DictReader(fh))
        for changes in ({"sizes":[999,3]},{"medoids":["S01E04","S99E99"]},{"silhouette_same_jaccard_space":2.0}):
            bad = copy.deepcopy(o1); bad["BR-09"]["k_grid"][0].update(changes)
            with self.assertRaises(ValueError): b.validate_evidence(bad,atlas,assignments)

    def test_html_ids_links_and_no_cdn(self):
        parser=Links(); parser.feed(self.html)
        self.assertEqual(len(parser.ids),len(set(parser.ids)))
        for link in parser.links:
            u=urlsplit(link)
            self.assertFalse(u.scheme or u.netloc)
            destination=HERE/u.path if u.path else HERE/"index.html"
            self.assertTrue(destination.is_file(),link)
            if u.fragment and not u.fragment.startswith("observation="):
                self.assertIn('id="'+u.fragment+'"',destination.read_text(encoding="utf-8"),link)
        self.assertNotRegex(self.html,r'<(?:script|img)[^>]+src=["\']https?:')
        self.assertNotIn("<img",self.html)

    def test_manifest_and_repeatability(self):
        errors,warnings=validate_manifest(HERE/"manifest.json", b.REPO)
        self.assertFalse(errors, errors)
        self.assertTrue(validate_manifest(HERE/"manifest.json", b.REPO, ready=True)[0])
        subprocess.run([sys.executable,str(HERE/"build.py"),"--check"],check=True)
        for file,content in self.outputs.items():
            self.assertEqual(content,(HERE/file).read_text(encoding="utf-8"))
        for ref,digest in json.loads(self.outputs["manifest.json"])["inputs"].items():
            self.assertEqual(b.sha(b.REPO/ref.removeprefix("repo:")),digest)

if __name__ == "__main__":
    unittest.main()
