from pathlib import Path
import json
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build
from fixture import fixture

class Contract(unittest.TestCase):
    def reject(self,change,pattern):
        b=fixture(); change(b)
        with self.assertRaisesRegex(ValueError,pattern): build.validate_bundle(b,fixture=True)

    def test_valid(self): self.assertEqual(build.validate_bundle(fixture(),fixture=True)["reference_id"],"centered")
    def test_fixture_not_real(self):
        with self.assertRaisesRegex(ValueError,"reviewed"): build.validate_bundle(fixture())
    def test_gate(self):
        with self.assertRaisesRegex(ValueError,"PLAN_ONLY"): build.load_reviewed(Path("/does-not-exist"))
    def test_denominator(self): self.reject(lambda b:b["variants"][0].update(n=13),"denominator")
    def test_normalized(self): self.reject(lambda b:b["variants"][0]["components"][0]["weights"].update(A=2),"unit norm")
    def test_variance(self): self.reject(lambda b:b["variants"][0]["components"][0].update(variance_ratio=.99),"variance inconsistent")
    def test_score(self): self.reject(lambda b:b["variants"][0]["scores"][0]["scores"].update(PC1=50),"Score inconsistent")
    def test_prevalence(self): self.reject(lambda b:b["variants"][0]["variables"][0].update(prevalence=.2),"Prevalence")
    def test_id(self): self.reject(lambda b:b["variants"][0]["scores"][1].update(episode_id="FIX-01"),"Duplicate")
    def test_unreviewed_meaning(self): self.reject(lambda b:b["variants"][0]["components"][0].update(interpretation="Inventada"),"Do not name")
    def test_method(self): self.reject(lambda b:b.update(method="MCA"),"MCA")
    def test_comparison(self):
        self.reject(lambda b:b["comparisons"][0].update(common_n=11),"Comparison n")
        self.reject(lambda b:b["comparisons"][0]["matches"][0].update(score_correlation=.5),"Matched correlation")
        self.reject(lambda b:b["comparisons"][0]["subspaces"][0].update(angles_deg=[91,0]),"Invalid subspace")
    def test_html(self):
        b=fixture(); b["variants"][0]["scores"][0]["title"]="</script><script>bad()</script>"
        self.assertNotIn("</script><script>bad()",build.render(b))
        self.assertEqual(build.render(),(build.MODULE/"index.html").read_text())
        self.assertIn('type="application/json">null</script>',build.render())
        self.assertNotIn("FIX-01",build.render())
        self.assertEqual(json.loads((build.MODULE/"manifest.json").read_text())["charts"],[])

if __name__=="__main__": unittest.main()
