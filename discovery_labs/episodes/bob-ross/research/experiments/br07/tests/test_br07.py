import csv,hashlib,json,math,subprocess,sys,tempfile,unittest
from collections import Counter
from pathlib import Path
from html.parser import HTMLParser
HERE=Path(__file__).resolve().parents[1];sys.path.insert(0,str(HERE))
import analyze,render
class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d=analyze.compute()
        cls.by={p["id"]:p for p in cls.d["pairs"]}
    def test_archive_coverage_and_gates(self):
        self.assertEqual(len(self.by),67)
        self.assertEqual(sum(p["q_bh66"] is not None and p["q_bh66"]<.05 for p in self.by.values()),34)
        self.assertEqual(self.d["gates"]["O2"],"BLOCKED_PENDING_HF02")
        self.assertEqual(self.d["gates"]["HF02"],"PENDING")
    def test_populations_and_2x2(self):
        for p in self.by.values():
            self.assertEqual(sum(p[k] for k in ("n11","n10","n01","n00")),381)
            self.assertEqual(p["n11"],p["n11_378"])
            self.assertEqual(p["n378"],378)
            self.assertEqual(p["n_guest"],22)
            self.assertAlmostEqual(p["expected"],p["na"]*p["nb"]/381)
            self.assertAlmostEqual(p["delta100"],100*(p["n11"]-p["expected"])/381)
    def test_independent_raw_water(self):
        r=[r for r in analyze.csv_read(analyze.EP/analyze.INPUTS[0]) if r["GUEST"]=="0"]
        l=lambda x:int(x["LAKE"]) or int(x["LAKES"])
        w=lambda x:int(x["RIVER"])
        ids=[x["EPISODE"] for x in r if l(x) and w(x)]
        self.assertEqual(ids,["S07E06","S25E04","S29E06"])
        self.assertTrue(all(x["WATERFALL"]=="1" for x in r if x["EPISODE"] in ids))
        self.assertEqual(sum(l(x) and int(x["OCEAN"]) for x in r),0)
        self.assertEqual(sum(int(x["RIVER"]) and int(x["WATERFALL"]) for x in r),34)
        self.assertEqual(sum(int(x["CABIN"]) and int(x["WINTER"]) for x in r),28)
    def test_seasons(self):
        self.assertEqual(len(self.d["seasons"]),67*31)
        for key,p in self.by.items():
            s=[r for r in self.d["seasons"] if r["pair"]==key]
            self.assertEqual([r["season"] for r in s],list(range(1,32)))
            self.assertEqual(sum(r["n"] for r in s),381)
            self.assertEqual(sum(r["n11"] for r in s),p["n11"])
            self.assertAlmostEqual(sum(r["expected"] for r in s),p["season_expected"])
            self.assertEqual(p["season_positive"]+p["season_negative"]+p["season_tie"],p["season_informative"])
        self.assertEqual(self.by["lagos--rios"]["season_negative"],31)
        self.assertEqual(self.by["arboles--mar"]["season_negative"],24)
    def test_draft_no_duplicate(self):
        a=self.d["audit_pr20"]
        self.assertEqual((a["pairs_checked"],a["main_pairs_matched"],a["eligible_draft"],a["candidates_draft"]),(91,67,88,22))
        self.assertEqual(a["head_sha"],"5b9af7aec4df4bc7802a95d07dcf9f9dd7b658cb")
        self.assertIsNone(next(x for x in a["matched_pairs"] if x["id"]=="montanas--nieve")["holm_draft"])
    def test_ontology(self):
        self.assertEqual(self.d["overlap"],dict(both=102,shared_flag=98,without_shared_flag=4))
        self.assertEqual(self.by["montanas--nieve"]["decision"],"CODEBOOK")
        self.assertEqual(next(x for x in self.d["ontology"] if x["child"]=="CABIN")["violations_n"],9)
        self.assertEqual(self.by["estructuras--sol"]["decision"],"NO_SIGNAL")
    def test_triads(self):
        t=self.d["triples"];self.assertEqual(len(t),5)
        for x in t:
            self.assertEqual(sum(x["n"+format(i,"03b")] for i in range(8)),381)
            self.assertEqual(x["n_ab"],x["n110"]+x["n111"])
            self.assertAlmostEqual(x["pair_expected"],x["n_ab"]*x["nc"]/381)
        self.assertEqual([x["n111"] for x in t],[13,14,18,3,101])
        self.assertEqual([(x["a"],x["b"],x["c"]) for x in t if x["decision"]=="REVIEW_CANDIDATE"],[("mar","nubes","rocas")])
    def test_cases(self):
        for a,b in analyze.SELECT:
            key=a+"--"+b;p=self.by[key];c=[r for r in self.d["cases"] if r["pair"]==key]
            self.assertEqual(len({r["episode"] for r in c}),381)
            for cell in ("11","10","01","00"):self.assertEqual(sum(r["cell"]==cell for r in c),p["n"+cell])
    def test_manifest_and_determinism(self):
        m=analyze.read(HERE/"manifest.json")
        for k,v in m["outputs"].items():self.assertEqual(analyze.sha(HERE/k),v)
        for k,v in m["code"].items():self.assertEqual(analyze.sha(HERE/k),v)
        with tempfile.TemporaryDirectory() as tmp:
            for script in ("analyze.py","render.py"):subprocess.run([sys.executable,str(HERE/script),"--out",tmp],check=True,capture_output=True)
            for k in [*m["outputs"],"manifest.json"]:self.assertEqual((Path(tmp)/k).read_bytes(),(HERE/k).read_bytes(),k)
    def test_html(self):
        class Parser(HTMLParser):
            def __init__(self):super().__init__();self.ids=[];self.urls=[];self.svgs=0
            def handle_starttag(self,tag,attrs):
                a=dict(attrs)
                if "id" in a:self.ids.append(a["id"])
                if tag=="a":self.urls.append(a["href"])
                if tag=="svg":self.svgs+=1
        s=(HERE/"index.html").read_text();x=Parser();x.feed(s)
        self.assertEqual(x.svgs,3);self.assertEqual(len(x.ids),len(set(x.ids)))
        self.assertTrue(all(u[1:] in x.ids for u in x.urls if u.startswith("#")))
        self.assertTrue(all(u.split("observation=")[-1] in {r["episode"] for r in self.d["cases"]} for u in x.urls if "observation=" in u))
        self.assertIn("HF-02",s);self.assertIn("no ejecuta O2/O3",s)
if __name__=="__main__":unittest.main()
