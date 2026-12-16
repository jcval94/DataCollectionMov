import csv,hashlib,json,math,subprocess,sys,unittest
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HERE))
from analyze import graph,jaccard,diagnostics,summary,D,DATA
from validate import verify
class BR17(unittest.TestCase):
    def test_census_independent(self):
        got=verify();self.assertEqual(got,json.loads((DATA/'nearest_hamming.json').read_text()))
    def test_identical_not_h1(self):
        rows=[dict(id=f'S01E{i:02}',season=1,guest=0,flags=dict(A=a,B=b)) for i,(a,b) in enumerate([(0,0),(0,0),(1,0),(1,1)],1)]
        g,_=graph(rows,{'A':['A'],'B':['B']})
        self.assertEqual(g['identical_pairs'],1);self.assertEqual(g['edges_count'],3);self.assertEqual(g['covered'],4)
        self.assertEqual(g['nodes'][0]['nearest_jaccard'],0);self.assertEqual(g['nodes'][0]['nearest_ids'],['S01E02'])
        self.assertEqual(float(jaccard(0,0)),0)
        self.assertEqual(float(jaccard(1,3)),.5)
    def test_fixed_margin_sampler(self):
        # C++ internally asserts both margins for every draw; fixture tests boundaries and bit count.
        import tempfile
        with tempfile.TemporaryDirectory() as t:
            exe=Path(t)/'sampler'
            subprocess.run(['g++','-O2','-std=c++17',str(HERE/'null.cpp'),'-o',str(exe)],check=True)
            # all rows have exactly 1 bit, hence no pair can differ by one bit, even after swaps.
            out=subprocess.run([str(exe)],input='4 3 123 10 50 12 0\n1 1\n1 2\n1 4\n1 1\n',text=True,capture_output=True,check=True).stdout
            a=[list(map(int,r.split(','))) for r in out.splitlines()]
            self.assertTrue(all(r[0]==0 and sum(r[3:])==0 for r in a));self.assertEqual(a[-1][1],170);self.assertGreater(a[-1][2],0)
    def test_diagnostics_block(self):
        self.assertFalse(diagnostics([[1]*30]*4)['quality']);self.assertIsNone(summary([[1]*30]*4,1,5)['p_two_sided'])
    def test_secondary_trace(self):
        out=json.loads((DATA/'null_diagnostics.json').read_text())['host_content']
        with (DATA/'null_primary_motif_edges.csv').open() as f:rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),10000)
        for v in out['secondary']:
            x=np.array([int(r[v['motif']]) for r in rows]);self.assertAlmostEqual(x.mean(),v['mean'])
            p=min(1,2*min((1+sum(x<=v['observed']))/10001,(1+sum(x>=v['observed']))/10001))
            if v['quality']:self.assertAlmostEqual(p,v['p_two_sided'])
            else:self.assertIsNone(v['p_two_sided'])
    def test_freeze(self):
        for line in (HERE/'freeze.sha256').read_text().splitlines():
            h,p=line.split();self.assertEqual(hashlib.sha256((HERE/p).read_bytes()).hexdigest(),h)
    def test_render_integrity(self):
        p=HERE/'index.html';before=p.read_bytes();subprocess.run([sys.executable,str(HERE/'build.py')],check=True)
        self.assertEqual(before,p.read_bytes())
        self.assertIn(b'../../visualization/atlas/index.html#observation=',before);self.assertNotIn(b'__SUMMARY__',before)
        manifest=json.loads((HERE/'manifest.json').read_text())
        for k,v in manifest['files'].items():self.assertEqual(hashlib.sha256((HERE/k).read_bytes()).hexdigest(),v)
        self.assertTrue(all(not c['mobile_checked'] and not c['desktop_checked'] for c in manifest['charts']))
if __name__=='__main__':unittest.main()
