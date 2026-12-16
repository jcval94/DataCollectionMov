import json
from pathlib import Path
import unittest
import audit_pr20 as a
from render_audit import render

class ArchiveAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = a.audit()

    def test_gates(self):
        self.assertEqual(self.d["status"],"ARCHIVE_AUDIT_ONLY_NOT_REVIEWED")
        self.assertEqual(self.d["checks"]["models_fitted"],0)
        self.assertFalse(self.d["checks"]["full_direction_score_csv_verified"])
        self.assertEqual(json.loads(a.git_blob(a.BASE,a.ATLAS))["pca"],None)

    def test_specifications(self):
        self.assertEqual(len(self.d["variants"]),8)
        self.assertEqual(sum(len(v["axes"]) for v in self.d["variants"].values()),32)
        self.assertEqual(len(self.d["comparisons"]),28)
        self.assertEqual(self.d["manifest_file_count"],43)
        self.assertEqual(self.d["tracked_result_files"],[])

    def test_best_match_reversed(self):
        self.assertEqual(a.best_match([[0.,-1.,0.,0.],[1.,0.,0.,0.],[0.,0.,0.,1.],[0.,0.,-1.,0.]]),(1,0,3,2))

    def test_cross_population(self):
        pairs=[c for c in self.d["comparisons"] if c["a"].rsplit("_",1)[0]==c["b"].rsplit("_",1)[0]]
        self.assertEqual(len(pairs),4)
        for c in pairs:
            self.assertEqual(c["n"],378)
            self.assertGreater(min(abs(m["r"]) for m in c["matches"]),.998)

    def test_counterexample(self):
        q=self.d["variants"]["familias_estandarizado_381"]["axes"][1]
        rival=next(r for r in q["rivals"] if r["pole"]=="high" and r["label"]=="lagos")
        self.assertEqual(rival["count"],1)
        self.assertEqual(rival["case"]["id"],"S25E04")
        self.assertIn("rios",rival["case"]["families"])

    def test_scores_not_exported_to_viewer(self):
        page=render(self.d)
        self.assertIn("NO APROBADO",page)
        self.assertIn("S25E04",page)
        self.assertNotIn('id="pca-data"',page)
        self.assertNotIn("<img",page)
        self.assertNotIn("MEASURED_REVIEWED</",page)
        self.assertEqual(page,(a.HERE/"index.html").read_text())

if __name__=="__main__":
    unittest.main()
