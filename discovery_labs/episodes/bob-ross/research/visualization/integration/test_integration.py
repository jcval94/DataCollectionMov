"""Integration contracts: only frozen evidence, reproducible builds and no gate changes."""
import hashlib
import json
import re
import subprocess
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import build

E,R,REPO,HERE=build.E,build.R,build.REPO,build.HERE
PAGES=[E/"research_guide.html",HERE/"cluster_review.html",*(E/"human_feedback").glob("HF-*/v02/report.html")]
def read(p): return json.loads(p.read_text())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def configs(p): return json.loads(re.search(r'<script type="application/json" id="adl-report-charts">(.*?)</script>',p.read_text(),re.S)[1])
class Links(HTMLParser):
    def __init__(self): super().__init__(); self.paths=[]; self.ids=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:self.ids.append(a["id"])
        if tag=="a" and "href" in a:self.paths.append(a["href"])
class Integration(unittest.TestCase):
    def test_manifest_and_reproducibility(self):
        manifest=read(R/"guide_build.json")
        for group in ("inputs","outputs","shared_inputs"):
            for rel,h in manifest[group].items(): self.assertEqual(sha((REPO if group=="shared_inputs" else E)/rel),h,rel)
        before=sha(R/"guide_build.json")
        subprocess.run([sys.executable,str(R/"render_guide.py")],check=True,cwd=E)
        self.assertEqual(sha(R/"guide_build.json"),before)
        self.assertEqual(sha(E/"research_guide.v4.html"),read(R/"guide_build.v4.json")["outputs"]["research_guide.html"])
    def test_configs_and_links(self):
        for p in PAGES:
            t=p.read_text(); parser=Links(); parser.feed(t)
            self.assertEqual(len(parser.ids),len(set(parser.ids)),str(p))
            for link in parser.paths:
                u=urlsplit(link)
                if u.scheme or u.netloc:continue
                target=p.parent/unquote(u.path) if u.path else p
                self.assertTrue(target.exists(),f"{p}: {link}")
            for c in configs(p):
                m=c["chart"]; src=m["data_source"]
                target=REPO/src[5:] if src.startswith("repo:") else p.parent/src
                self.assertEqual(sha(target),m["dataset_hash"],m["chart_id"])
                self.assertIn('id="'+m["chart_id"]+'"',t)
                self.assertIn('data-adl-mount="'+m["chart_id"]+'"',t)
    def test_gates_and_checkpoint_lineage(self):
        reg=read(R/"execution_registry.json")
        self.assertEqual(reg["HF02"],"PENDING")
        self.assertEqual(reg["executions"]["BR-09"]["o2_publication_status"],"WITHHELD_PENDING_HF02")
        self.assertEqual(reg["audiovisual"],"BLOCKED")
        for p in PAGES[2:]:
            c=read(p.parent/"checkpoint.json");old=read(p.parent.parent/"v01"/"checkpoint.json")
            self.assertEqual(c["version"],2)
            self.assertEqual(c["previous_checkpoint"],p.parent.parent.name+"/v01")
            self.assertEqual(c["decision_status"],"PENDING");self.assertEqual(c["status"],"DRAFT")
            self.assertIsNone(c["human_approval_ref"])
            self.assertEqual(c["dataset_hash"],old["dataset_hash"])
            for q in c["user_questions"]: self.assertIsNone(q["human_response"])
            for flag in ("mobile_checked","desktop_checked","keyboard_checked"):self.assertFalse(c["qa"][flag])
            self.assertLess(p.read_text().index("Resumen ejecutivo"),p.read_text().index('class="report-figure"'))
    def test_clusters(self):
        c={x["chart"]["chart_id"]:x for x in configs(HERE/"cluster_review.html")}
        profiles=c["cluster-profile"]["views"]
        self.assertEqual(profiles[0]["context"]["n"],381)
        self.assertEqual(sum(v["context"]["n"] for v in profiles[1:]),381)
        for v in profiles:
            self.assertEqual(len(v["rows"]),12)
            for row in v["rows"]:
                self.assertEqual(row["denom"],v["context"]["n"])
                self.assertAlmostEqual(row["value"],100*row["count"]/row["denom"])
        for name in ("euclidean","without_tree"):
            rows=c["cluster-transition-"+name]["views"][0]["rows"]
            self.assertEqual(len(rows),16);self.assertEqual(sum(r["value"] for r in rows),381)
    def test_atlas_no_pca_scores(self):
        atlas=read(R/"visualization/atlas/data/atlas.json")
        self.assertEqual(len(atlas["episodes"]),403);self.assertIsNone(atlas["pca"])
        self.assertEqual(len({r["id"] for r in atlas["episodes"]}),403)
        self.assertEqual(sum(r["clusters"] is None for r in atlas["episodes"]),22)
if __name__=="__main__":unittest.main()
