"""Offline data/regression tests; no Fisher, BH, resampling or closed experiments rerun."""
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

HERE=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("build",HERE/"build.py")
build=importlib.util.module_from_spec(spec); spec.loader.exec_module(build)
D=json.loads((HERE/"data/associations.json").read_text())
P={p["id"]:p for p in D["pairs"]}

class Evidence(unittest.TestCase):
    def test_all_source_values(self):
        with (build.RESEARCH/"results/associations.csv").open() as fh:
            rows=list(csv.DictReader(fh))
        self.assertEqual(len(rows),66)
        self.assertEqual(len(P),66)
        for r in rows:
            p=P[r["motif_a"]+"--"+r["motif_b"]]
            for k,v in r.items():
                if k in build.COUNTS: self.assertEqual(p[k],int(v))
                elif k in build.NUMERIC: self.assertEqual(p[k],float(v) if v else None)
                elif k=="or_boundary": self.assertEqual(p[k],v=="True")
                else: self.assertEqual(p[k],v)
        self.assertEqual(sum(p["q_bh_66"]<.05 for p in D["pairs"]),34)
    def test_source_hashes_and_derived(self):
        self.assertEqual(D,build.assemble())
        for p,digest in D["source_hashes"].items():
            self.assertEqual(hashlib.sha256((build.EPISODE/p).read_bytes()).hexdigest(),digest)
    def test_episode_coverage_and_contingencies(self):
        es=D["episodes"]
        self.assertEqual(len({x["id"] for x in es}),381)
        self.assertEqual(D["all_n"],403)
        self.assertEqual(D["guest_n"],22)
        self.assertEqual([x["id"] for x in es if x["zero_record"]],["S09E10","S15E04","S26E10"])
        for p in D["pairs"]+[D["cabin_winter"]]:
            a,b=p["motif_a"],p["motif_b"]
            for x in (0,1):
                for y in (0,1):
                    self.assertEqual(sum(e["motifs"][a]==x and e["motifs"][b]==y for e in es),p[f"n{x}{y}"])
        self.assertEqual(sum(x["motifs"]["mar"] and x["motifs"]["rocas"] for x in es),20)
    def test_adversarial_cases(self):
        self.assertEqual(P["lagos--mar"]["lift"],0)
        self.assertEqual(P["mar--flores"]["lift"],0)
        self.assertEqual(P["mar--flores"]["q_bh_66"],1)
        self.assertEqual(P["montanas--nieve"]["shared_input_columns"],"SNOWY_MOUNTAIN")
        self.assertEqual(sum(bool(p["shared_input_columns"]) for p in P.values()),1)
        self.assertTrue(P["arboles--rios"]["or_boundary"])
        self.assertIsNone(P["arboles--rios"]["odds_ratio"])
        self.assertGreater(P["mar--rocas"]["lift"],2)
        self.assertLess(P["lagos--rios"]["lift"],.1)
    def test_robustness_is_not_generalized(self):
        cw=D["cabin_winter"]
        source=json.loads((build.RESEARCH/"results/o1_results.json").read_text())["BR-07"]["cabin_winter"]
        for k,v in source.items(): self.assertEqual(cw[k],v)
        self.assertIsNone(cw["q_bh_66"])
        self.assertEqual(cw["complete_case_sensitivity"]["n"],378)
        self.assertEqual(cw["n11"],28)
        self.assertTrue(all("lift_season_bootstrap_interval_95" not in p for p in P.values()))
    def test_rendered_payload_and_svg(self):
        s=(HERE/"index.html").read_text()
        embedded=re.search(r'<script id="payload" type="application/json">(.*?)</script>',s,re.S).group(1)
        self.assertEqual(json.loads(embedded),D)
        self.assertNotIn("__PAYLOAD__",s); self.assertNotIn("__STATIC_SVG__",s)
        svg=ET.parse(HERE/"charts/heatmap.svg")
        ns={"s":"http://www.w3.org/2000/svg"}
        self.assertEqual(len(svg.findall(".//s:g/s:rect",ns)),66)
        self.assertIn("0.00",ET.tostring(svg.getroot(),encoding="unicode"))
        self.assertNotRegex(s,r'<(?:script|img)[^>]+src=')
        self.assertNotRegex(s,r'<link[^>]+rel="stylesheet"')
        self.assertEqual(s,(HERE/"template.html").read_text().replace("/*__ADL_VISUAL__*/",(build.EPISODE.parents[1]/"shared/visualization/adl-visual.js").read_text()).replace("__PAYLOAD__",json.dumps(D,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")).replace("__STATIC_SVG__",build.svg(D)))
    def test_manifest_fields(self):
        m=json.loads((HERE/"manifest.json").read_text())
        schema=json.loads((build.EPISODE.parents[1]/"shared/templates/HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json").read_text())["properties"]["charts"]["items"]
        for c in m["charts"]:
            self.assertEqual(c["question_id"],"BR-07")
            self.assertEqual(c["n"],381)
            self.assertEqual(c["dataset_hash"],hashlib.sha256((HERE/c["data_source"]).read_bytes()).hexdigest())
            self.assertEqual(m["raw_dataset_sha256"],D["raw_sha256"])
            self.assertTrue(set(schema["required"])<=set(c)<=set(schema["properties"]))
            self.assertTrue((HERE/c["chart_path"]).exists())
            self.assertTrue((HERE/c["data_source"]).exists())
        self.assertEqual(m["source_commit"],D["source_commit"])

if __name__=="__main__":unittest.main(verbosity=2)
