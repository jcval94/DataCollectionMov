import csv, gzip, json, math, unittest
from pathlib import Path
import analyze

class TestBR03(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=json.loads(gzip.decompress((analyze.HERE/"results.json.gz").read_bytes()))
        with (analyze.EPISODE/"data/elements-by-episode.csv").open() as f:
            cls.raw=list(csv.DictReader(f))
    def test_population_and_counts(self):
        for pop, n in [("host",381),("host378",378),("guest",22)]:
            for rep in ["families","raw64"]:
                x=self.r["groups"][pop][rep]
                self.assertEqual(sum(v["n"] for v in x["seasons"].values()),n)
                self.assertEqual(sum(v["n"] for v in x["eras"].values()),n)
                for y in x["seasons"].values(): self.assertEqual(y["pairs"],math.comb(y["n"],2))
        host=[x for x in self.raw if x["GUEST"]=="0"]
        for key, bounds in zip(["01–10","11–20","21–31"],[(1,10),(11,20),(21,31)]):
            rr=[x for x in host if bounds[0]<=int(x["EPISODE"][1:3])<=bounds[1]]
            d=self.r["groups"]["host"]["families"]["eras"][key]
            self.assertEqual((len(rr),sum(x["CLOUDS"]=="1" for x in rr)),(d["n"],d["counts"]["nubes"]))
    def test_independent_jaccard(self):
        # independent bit masks + ordered pairs
        rr=[x for x in self.raw if x["GUEST"]=="0" and x["EPISODE"].startswith("S01")]
        def mask(row):
            return sum((1<<i)*int(any(row[k]=="1" for k in ks)) for i,ks in enumerate(analyze.FEATURES.values()))
        a=list(map(mask,rr))
        d=[(u^v).bit_count()/(u|v).bit_count() if u|v else 0 for i,u in enumerate(a) for j,v in enumerate(a) if i!=j]
        self.assertAlmostEqual(sum(d)/len(d), self.r["groups"]["host"]["families"]["seasons"]["1"]["diversity"])
    def test_author_sensitivity(self):
        import author_sensitivity
        data=author_sensitivity.result()
        self.assertEqual(data,json.loads((analyze.HERE/"author_sensitivity.json").read_text()))
        self.assertEqual(data["water"]["quarantine380"]["both_ids"],["S07E06","S25E04"])
        self.assertAlmostEqual(data["water"]["quarantine380"]["expected_by_season"],36.91258741258741)
    def test_rebuild(self):
        analyze.main(True)
if __name__=="__main__": unittest.main()
