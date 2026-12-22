import unittest
import numpy as np
import forecast as f
class Tests(unittest.TestCase):
    def test_unsigned_difference(self):
        self.assertEqual(f.count_mae(np.array([0,4],dtype=np.uint64),np.array([3,0],dtype=np.uint64)),3.5)
    def test_joint(self):
        p=np.array([.0005,.2,.9,.999]);q=np.array([.9,.9,.3,.9995])
        for odds in [.001,.1,1,10,1000]:
            j=f.joint(p,q,odds)
            np.testing.assert_allclose(j*(1-p-q+j),odds*(p-j)*(q-j),atol=1e-9)
    def test_tree_marginals(self):
        rng=np.random.default_rng(1); y=(rng.random((72,29))<.30).astype('uint8')
        p=np.broadcast_to(np.linspace(.1,.9,29),(10000,29))
        generated=f.sample_tree(p,rng.random(p.shape),f.tree(y))
        np.testing.assert_allclose(generated.mean(0),p[0],atol=.02)
    def test_rolling_features(self):
        history=np.zeros((1,13,2));history[0,-1]=[1,0];history[0,-4]=[1,1]
        np.testing.assert_allclose(f.features(history,6,(3,6,13))[0],[1,0,1/3,0,2/6,1/6,2/13,1/13,.5])
    def test_chronology_selection(self):
        # Only explicitly supplied prior-origin scores influence grid selection.
        self.assertEqual(f.choose([{'x':[9,1]},{'x':[1,0]},{'x':[1,2]}],'x'),1)
    def test_season_shape(self):
        y=np.zeros((13*8,29),dtype=np.uint8);y[-13:,0]=1
        for a,b in f.season_candidates(y):
            self.assertEqual(a.shape,(29,));self.assertTrue(np.all(a>0));self.assertTrue(np.all(b>0))
            self.assertTrue((a/(a+b))[0]>(a/(a+b))[1])
    def test_rollout_reproducible(self):
        rng=np.random.default_rng(7);y=(rng.random((65,29))<.2).astype('uint8')
        ep=f.fit(y,f.CONFIGS[0]);a,b=f.season_candidates(y)[0];u=rng.random((20,13,29));d=f.tree(y)
        x=f.simulate(y,ep,a/(a+b),d,u,'combo',.5)
        np.testing.assert_array_equal(x,f.simulate(y,ep,a/(a+b),d,u,'combo',.5))
        self.assertEqual(x.shape,(20,13,29))
if __name__=='__main__':unittest.main()
