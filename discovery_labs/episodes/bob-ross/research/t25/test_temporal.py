import unittest
import numpy as np
from temporal import predict, block_interval, counts

class TestTemporal(unittest.TestCase):
    def test_no_future(self):
        k=np.arange(31).reshape(31,1)%13;n=np.repeat(13,31)
        before=predict(k,n,21)[0];k[20:]=0
        np.testing.assert_equal(before,predict(k,n,21)[0])
    def test_constant(self):
        k=np.repeat(0,30).reshape(30,1);n=np.repeat(13,30)
        p,lo,hi=predict(k,n,31);self.assertTrue(0<p[0,0]<1);self.assertEqual(p[1,0],0);self.assertEqual(p[2,0],0)
        self.assertTrue(0<=lo[0]<=hi[0]<=13)
    def test_blocks(self):
        np.testing.assert_allclose(block_interval(np.ones(20)),[1,1])
    def test_exposure(self):
        rows=[{'EPISODE':'S01E01','GUEST':'0','X':'1'},{'EPISODE':'S01E02','GUEST':'1','X':'0'}]
        k,n,_=counts(rows,{'X':['X']},'host_flag',1,1)
        self.assertEqual((k.item(),n.item()),(1,1))

if __name__=='__main__': unittest.main()
