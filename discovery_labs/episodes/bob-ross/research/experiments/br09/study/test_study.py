import os
from pathlib import Path
import unittest
import numpy as np
from run_study import (check_decision,core_stat,compare_cores,partition_cores,raw_blocks,permute,dropout,
                       load_data,load_defs,freeze_columns,represent,rng)


class StudyTests(unittest.TestCase):
    def test_scope(self):
        check_decision()

    def test_core_noise_and_labels(self):
        a={str(i):0 if i<21 else -1 for i in range(22)}
        b={str(i):9 for i in range(22)}
        r=core_stat({"a":a,"b":b})
        self.assertEqual(r["large_n"],21)
        self.assertEqual(r["assigned"],21)
        self.assertAlmostEqual(r["T"],21/22)
        self.assertEqual(r["same_pairs"],210)

    def test_survival_counts_omission_not_noise(self):
        h=[["a","b","c","d"]]
        r=compare_cores({"a":{"a":0,"b":0,"c":-1},"b":{"a":8,"b":8,"c":7}},h)[0]
        self.assertEqual(r["retained"],3)
        self.assertEqual(r["assigned"],2)
        self.assertEqual(r["pair_den"],3)
        self.assertAlmostEqual(r["survival"],1/3)
        self.assertAlmostEqual(r["best_jaccard"],2/3)

    def test_null_preserve_blocks_margins(self):
        x=np.array([[1,1,0],[0,0,1],[1,0,1],[0,1,0],[1,1,1],[0,0,0]])
        season=np.array([1,1,1,2,2,2])
        z=permute(x,season,[[0,1],[2]],rng("test"))
        for s in (1,2):
            mask=season==s
            np.testing.assert_array_equal(x[mask].sum(0),z[mask].sum(0))
            self.assertEqual(sorted(map(tuple,x[mask,:2])),sorted(map(tuple,z[mask,:2])))

    def test_dropout_group_atomic(self):
        x=np.ones((500,3),dtype=int);z=dropout(x,[[0,1],[2]],rng("test-drop"))
        self.assertTrue(np.all(z<=x))
        np.testing.assert_array_equal(z[:,0],z[:,1])
        self.assertLess(z.sum(),x.sum())

    def test_seed_deterministic(self):
        np.testing.assert_array_equal(rng("a").integers(0,100,20),rng("a").integers(0,100,20))
        self.assertFalse(np.array_equal(rng("a").integers(0,100,20),rng("b").integers(0,100,20)))

    @unittest.skipUnless(os.environ.get("BR09_STUDY_SOURCE"),"requires pinned inputs")
    def test_real_null_representation_invariants(self):
        from audit_pr20 import audit
        src=Path(os.environ["BR09_STUDY_SOURCE"]);audit(src)
        rows,ids,season,tags,raw=load_data(src)
        families,rules,_=load_defs(src)
        keep,omitted=freeze_columns(raw,tags)
        blocks=raw_blocks(tags,families,rules,omitted)
        self.assertEqual(sorted(i for b in blocks for i in b),list(range(64)))
        original=represent(raw,tags,families,keep)
        z=permute(raw,season,blocks,rng("unit-real"))
        changed=represent(z,tags,families,keep)
        for rep in original:
            for s in np.unique(season):
                idx=season==s
                np.testing.assert_array_equal(original[rep][idx].sum(0),changed[rep][idx].sum(0))
        for tags_in_block in blocks:
            for s in np.unique(season):
                idx=season==s
                self.assertEqual(sorted(map(tuple,raw[idx][:,tags_in_block])),
                                 sorted(map(tuple,z[idx][:,tags_in_block])))
        self.assertEqual(original["familias"].shape,(381,12))
        self.assertEqual(original["etiquetas"].shape,(381,60))
if __name__=="__main__":
    unittest.main(verbosity=2)
