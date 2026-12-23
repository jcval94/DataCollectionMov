"""Run only with the frozen snapshot and scientific dependencies installed."""
import importlib.util
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build

@unittest.skipUnless(importlib.util.find_spec("numpy") and importlib.util.find_spec("scipy"),"Scientific dependencies required")
class ReviewTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from review import assemble
        cls.bundle = assemble()

    def test_reproduction_and_scope(self):
        b=self.bundle
        self.assertEqual(b["status"],"MEASURED_PENDING_REVIEW")
        self.assertEqual(len(b["variants"]),16)
        self.assertEqual(len(b["comparisons"]),15)
        self.assertEqual(sum(v["n"] for v in b["variants"]),6072)
        self.assertFalse(any(m["identified"] for c in b["comparisons"] for m in c["matches"]))
        self.assertNotIn("image_url", b["variants"][0]["scores"][0])
        default=next(v for v in b["variants"] if v["id"]==b["preview_default_id"])
        self.assertAlmostEqual(default["components"][0]["variance_ratio"],.2091303609917219)
        self.assertEqual(default["n"],381)

    def test_no_public_promotion(self):
        with self.assertRaisesRegex(ValueError,"reviewed"):
            build.validate_bundle(self.bundle)
        with self.assertRaisesRegex(ValueError,"explicit preview"):
            build.render(self.bundle)
        with self.assertRaisesRegex(ValueError,"PCA PLAN_ONLY"):
            build.load_reviewed(Path("unapproved.json"))
        self.assertIn('type="application/json">null</script>',build.render())
