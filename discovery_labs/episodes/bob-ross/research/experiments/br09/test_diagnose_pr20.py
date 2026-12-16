import os
from pathlib import Path
import unittest

from audit_pr20 import audit, parse_payload
from diagnose_pr20 import agreement_subset, neighborhood, unanimous_cores, near_far_projection, summarize


class DiagnosticTests(unittest.TestCase):
    def setUp(self):
        self.cells = {"a":{"a":0,"b":0,"c":1,"d":1,"e":1},
                      "b":{"a":9,"b":9,"c":8,"d":9,"e":-1}}
        self.rows = {eid:{"motifs":["trees"]} for eid in "abcde"}

    def test_noise_excluded_not_assigned(self):
        full, assigned = agreement_subset(self.cells)
        self.assertEqual(full, list("abcde"))
        self.assertEqual(assigned,list("abcd"))

    def test_neighborhood_denominator_and_disagreed(self):
        x = neighborhood(self.cells,min_candidates=1)
        self.assertEqual(x["pairs"],6)
        self.assertEqual(x["categories"], {"all_same":1,"all_different":2,"disputed":3})
        self.assertEqual(x["excluded_by_noise"],["e"])
        a=next(r for r in x["by_episode"] if r["id"]=="a")
        self.assertEqual(a["candidate_neighbors"],2)
        self.assertEqual(a["strict_neighbor_fraction"],.5)

    def test_unanimous_core_classes(self):
        x = unanimous_cores(self.cells,self.rows,min_size=2)
        self.assertEqual(x["core_sizes"],[2,1,1])
        self.assertEqual(x["unanimous_pairs"],1)
        self.assertEqual(x["episodes_in_large_cores"],2)
        self.assertEqual(x["min_core_size"],2)
        self.assertEqual(x["examples"][0]["unanimous_motifs"],["trees"])

    def test_labels_permuted_no_change(self):
        p={k:{eid:v+40 if v>=0 else v for eid,v in m.items()} for k,m in self.cells.items()}
        self.assertEqual(neighborhood(self.cells,1),neighborhood(p,1))
        self.assertEqual(unanimous_cores(self.cells,self.rows,2),unanimous_cores(p,self.rows,2))

    def test_refinement_monotone(self):
        extra={**self.cells,"c":{"d":8,"c":7,"b":6,"a":5,"e":4}}
        initial=unanimous_cores(self.cells,self.rows,2)
        revised=unanimous_cores(extra,self.rows,2)
        self.assertGreaterEqual(revised["cores"],initial["cores"])
        self.assertLessEqual(revised["unanimous_pairs"],initial["unanimous_pairs"])
        self.assertEqual(revised["fully_assigned_n"],initial["fully_assigned_n"])

    def test_projection_quartiles_and_ties(self):
        scores={"a":[0.],"b":[0.],"c":[0.],"d":[1.]}
        q=near_far_projection(self.cells,scores)
        self.assertEqual(sum(r["n_pairs"] for r in q),6)
        for r in q:
            self.assertAlmostEqual(sum(r[key] for key in ("strict_same_rate","strict_diff_rate","disputed_rate")),1)
        self.assertTrue(any(r["boundary_tied"] for r in q))

    def test_empty_candidates_not_stable(self):
        p={"a":{"a":0,"b":1},"b":{"a":8,"b":7}}
        r=neighborhood(p,min_candidates=1)
        self.assertEqual(r["eligible_examples"],0)
        self.assertIsNone(r["by_episode"][0]["strict_neighbor_fraction"])

    @unittest.skipUnless(os.environ.get("BR09_AUDIT_SOURCE"),"requires immutable PR20 sources")
    def test_real_archive_diagnostics_integrity(self):
        src=Path(os.environ["BR09_AUDIT_SOURCE"])
        audit(src)
        payload=parse_payload((src/"pr20_guide.html").read_text())
        result=summarize(payload)
        inv=result["inventory"]
        self.assertEqual(inv["n_catalogue"],403)
        self.assertEqual(inv["new_real_data_models"],0)
        self.assertEqual(inv["publication"],"WITHHELD_PENDING_HF02")
        self.assertEqual(inv["pca_components_per_row"],[4])
        self.assertFalse(inv["original_derived_files_verified"])
        n=result["cross_cell_neighborhood"]
        self.assertEqual(n["vote_count"],8)
        self.assertEqual(sum(n["categories"].values()),n["pairs"])
        self.assertEqual(n["fully_assigned_n"]+len(n["excluded_by_noise"]),378)
        core=result["unanimous_cores"]
        self.assertEqual(sum(core["primary_378"]["core_sizes"]),n["fully_assigned_n"])
        self.assertEqual(core["primary_378"]["unanimous_pairs"],n["categories"]["all_same"])
        self.assertLessEqual(core["both_populations"]["unanimous_pairs"],core["primary_378"]["unanimous_pairs"])
        self.assertLessEqual(core["both_populations_and_linkages"]["unanimous_pairs"],core["both_populations"]["unanimous_pairs"])


if __name__=="__main__":
    unittest.main(verbosity=2)
