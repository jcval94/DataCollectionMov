import json
import unittest
from audit import audit, HERE

class AnnotationAudit(unittest.TestCase):
    def test_reproducibility(self):
        self.assertEqual(audit(), json.loads((HERE/"results.json").read_text()))
    def test_exact_zeros_and_nonzero_projection(self):
        j = audit()
        self.assertEqual({r["id"] for r in j["empty_family_observations"] if r["raw_zero"]},
                         {"S09E10","S15E04","S26E10"})
        self.assertEqual({r["id"] for r in j["empty_family_observations"] if not r["raw_zero"]},
                         {"S05E12","S07E05","S16E06"})
        self.assertTrue(all(r["tags"]==["PORTRAIT"] and r["guest"]==1 for r in j["empty_family_observations"] if not r["raw_zero"]))
        self.assertEqual(j["host"]["distinct_64_tag_profiles"],352)
        self.assertEqual(j["host"]["distinct_12_family_profiles"],122)
        self.assertEqual(j["host_without_raw_zeros"]["n"],378)
        self.assertEqual(j["family_overlap"],{"SNOWY_MOUNTAIN":2})

if __name__ == "__main__":
    unittest.main()
