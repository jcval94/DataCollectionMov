import itertools
import unittest
import numpy as np
from surprise import fit, scores, synthetic, win, rank_top

class SurpriseTest(unittest.TestCase):
    def setUp(self):
        self.x=np.array([[0,0,0],[0,0,0],[0,0,1],[1,1,1],[1,1,0],[1,1,0]],float)
    def test_normalized(self):
        q=np.array(list(itertools.product((0,1),repeat=3)),float)
        s=scores(self.x,q)
        for m in ("tree","independent"):
            self.assertAlmostEqual(float(np.exp(-s[m]).sum()),1)
    def test_dependency(self):
        q=np.array([[1,1,0],[1,0,0]],float)
        s=scores(self.x,q)
        self.assertLess(s["tree"][0],s["tree"][1])
    def test_count_preservation(self):
        q=self.x[3].copy();m=fit(self.x)[0]
        a,b=synthetic(q,m,np.random.default_rng(10));self.assertEqual(len(b),0)
        q=self.x[2].copy();a,b=synthetic(q,m,np.random.default_rng(10))
        for s in (a,b):
            self.assertTrue((s.sum(1)==q.sum()).all())
            self.assertTrue((scores(self.x,s)["count"]==scores(self.x,q[None,:])["count"][0]).all())
        self.assertTrue((np.abs(b-q).sum(1)==2).all())
    def test_zero_jaccard(self):
        x=np.zeros((5,3));self.assertEqual(scores(x,x[:1])["jaccard5"][0],0)
    def test_ties(self):
        self.assertEqual(win(np.ones(5),1),.5)
        self.assertEqual(rank_top([2,1,2],["B","C","A"]),[2,0,1])
    def test_fit_leave_one_out(self):
        q=self.x[0];s=scores(self.x[1:],q[None,:])
        self.assertTrue(all(np.isfinite(v).all() for v in s.values()))

if __name__=="__main__": unittest.main()
