import unittest
import numpy as np
from pca import fit, blocks, bootstrap, score_match
class PCATest(unittest.TestCase):
    def test_geometry(self):
        x=np.random.default_rng(42).integers(0,2,(54,8))
        for std in (True,False):
            e,v,s,m,d,_=fit(x,std,True)
            np.testing.assert_allclose(s@v,(x-m)/d,atol=1e-12)
            np.testing.assert_allclose(v@v.T,np.eye(8),atol=1e-12)
            np.testing.assert_allclose(np.cov(s,rowvar=False),np.diag(e),atol=1e-12)
    def test_shared_groups(self):
        self.assertEqual(blocks({'a':['TREE'],'b':['TREES'],'c':['CLOUDS']}),[[0,1],[2]])
    def test_bootstrap(self):
        x=np.random.default_rng(43).integers(0,2,(36,7));_,v,*_=fit(x,True)
        b=bootstrap(x,True,v,[np.arange(i,i+6) for i in range(0,36,6)],np.random.default_rng(2),8)
        self.assertEqual(b['cosine'].shape,(8,4))
        self.assertTrue(np.all(b['cosine']<=1+1e-10))
    def test_match(self):
        x=np.random.default_rng(44).normal(size=(30,6));a={'ids':[str(i) for i in range(30)],'scores':x}
        b={'ids':a['ids'],'scores':-x}
        self.assertTrue(all(abs(p['r']+1)<1e-10 for p in score_match(a,b)['pairs']))
if __name__=='__main__':unittest.main()
