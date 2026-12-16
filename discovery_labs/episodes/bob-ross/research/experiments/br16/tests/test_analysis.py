import json
import gzip
from pathlib import Path
import sys
import unittest
from collections import Counter

import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import analyze as a

class AnalysisTests(unittest.TestCase):
    def setUp(self):
        self.x=np.array([[1,1,0],[1,0,0],[0,1,1],[0,0,1],[1,0,1],[0,0,0]],dtype=np.uint8)
        self.names=['z','a','b']
        self.seasons=np.array([1,1,2,2,3,3])
        self.rows=[{'season':int(s),'id':str(i),'title':str(i)} for i,s in enumerate(self.seasons)]

    def test_ties_and_definition(self):
        refs,modes,top=a.reference(self.x,self.names)
        self.assertEqual(refs[0].tolist(),[0,0,0]) # strict half
        self.assertEqual(refs[1].tolist(),[0,0,1]) # floor median = 1; alphabetical b before z
        self.assertEqual(refs[2].tolist(),[0,0,0])
        self.assertEqual(len(modes),6)
        self.assertEqual(top,1)

    def test_distances(self):
        h,j=a.distances(self.x,np.array([0,0,0],dtype=np.uint8))
        self.assertEqual(h.tolist(),[2,1,2,1,2,0])
        self.assertEqual(j.tolist(),[1,1,1,1,1,0])
        p=a.profile_info(self.x,np.array([0,0,0],dtype=np.uint8),self.rows,self.names)
        self.assertEqual(p['nearest_hamming'][0]['episode'],'5')
        self.assertTrue(p['nearest_hamming'][0]['all_zero_pair'])
        self.assertEqual(len(p['nearest_nonexact_hamming']),2)
        self.assertEqual(len(p['nearest_nonexact_jaccard']),5)

    def test_batch_and_direct_null(self):
        rng=np.random.default_rng(99)
        arr=rng.integers(0,2,(25,6,3),dtype=np.uint8)
        observed=a.support_batch(arr,self.seasons,self.names)
        for x,o in zip(arr,observed):
            direct=a.held_profiles(x,self.rows,self.names)['summary']
            self.assertEqual(o.tolist(),[direct[m]['support'] for m in a.METHODS])
        one=a.permute_batches(self.x,self.seasons,self.names,np.random.default_rng(1),100)
        two=a.permute_batches(self.x,self.seasons,self.names,np.random.default_rng(1),100)
        np.testing.assert_array_equal(one,two)

    def test_mode_uint64_and_sorted_lex(self):
        v=np.array([[2**45,1,1,2**45],[4,5,5,4]],dtype=np.uint64)
        self.assertEqual(a.mode_batch(v).tolist(),[1,4])

    def test_probability_and_penalty(self):
        rng=np.random.default_rng(2)
        x=rng.integers(0,2,(40,12),dtype=np.uint8)
        for logp in (a.baseline_log_prob(x),a.log_prob(a.fit(x,1))):
            self.assertAlmostEqual(float(np.exp(logp).sum()),1,places=10)
            self.assertTrue(np.isfinite(logp).all())
        self.assertEqual(len(a.PAIRS),66)
        self.assertEqual(a.PHI.shape,(4096,78))

    def test_schema_and_gate(self):
        rows,names,report=a.load_data()
        self.assertEqual(len(rows),403)
        self.assertEqual(len(names['families']),12)
        self.assertFalse(set(names['content'])&set(a.DESIGN['representations']['content']['exclude']))
        self.assertEqual(report['host_excluding_vignette_incomplete'],378)
        for rep,nm in names.items():
            x=a.matrix(rows,nm,rep)
            self.assertEqual(x.shape,(403,len(nm)))
            self.assertTrue(np.isin(x,[0,1]).all())

class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (a.HERE/'results.json.gz').exists(): raise unittest.SkipTest('Results not built')
        cls.result=json.loads(gzip.decompress((a.HERE/'results.json.gz').read_bytes()))
        cls.null=json.loads(gzip.decompress((a.HERE/'null_draws.json.gz').read_bytes()))
        cls.rows,cls.names,_=a.load_data()
    def test_independent_support_and_coverage(self):
        host=[r for r in self.rows if not r['guest']]
        # Pure Python re-count in canonical source, not analyze.reference/encode.
        vectors=[tuple(r['motifs'][k] for k in a.FEATURES) for r in host]
        count=Counter(vectors)
        for m,p in self.result['populations']['families_host']['description']['profiles'].items():
            bits=tuple(p['bits'])
            self.assertEqual(p['support'],count[bits])
            self.assertEqual(p['exact_ids'],[r['id'] for r,v in zip(host,vectors) if v==bits])
            self.assertEqual(sum(p['hamming_distribution'].values()),381)
            self.assertEqual(sum(z['count'] for z in p['jaccard_distribution']),381)
        for key,item in self.result['populations'].items():
            if 'oof' not in item: continue
            n=item['description']['n']
            for method in a.METHODS:
                rr=[r for r in item['oof']['episodes'] if r['prototype']==method]
                self.assertEqual(len({r['episode'] for r in rr}),n)
                self.assertEqual(sum(r['hamming']==0 for r in rr),item['oof']['summary'][method]['support'])
            if 'model' in item:
                oof=item['model']['episode_scores']
                self.assertEqual(len({r['episode'] for r in oof}),n)
                self.assertAlmostEqual(sum(r['baseline_log_loss']-r['model_log_loss'] for r in oof)/n,item['model']['delta_baseline_minus_model'])
    def test_null_and_calibration(self):
        for key,draw in self.null.items():
            pop,typ=key.rsplit('_',1)
            d=self.result['populations'][pop]
            summaries=d['permutation'] if typ=='perm' else d['swap']['statistics']
            self.assertEqual(len(draw),10000)
            for i,m in enumerate(a.METHODS):
                vals=[r[i] for r in draw]; s=summaries[m]
                self.assertEqual(s['observed'],d['oof']['summary'][m]['support'])
                self.assertAlmostEqual(sum(vals)/len(vals),s['mean'])
                if s['p_two_sided'] is not None:
                    p=min(1,2*min((1+sum(v<=s['observed'] for v in vals))/10001,(1+sum(v>=s['observed'] for v in vals))/10001))
                    self.assertAlmostEqual(p,s['p_two_sided'])
        for item in self.result['populations'].values():
            if 'model' not in item: continue
            for f in item['model']['folds']:
                for m in range(2):
                    bins=[b for b in item['model']['calibration'] if b['model']==m and b['season']==f['season']]
                    self.assertEqual(sum(b['observed'] for b in bins),f['test_n'])
                    self.assertAlmostEqual(sum(b['expected'] for b in bins),f['test_n'],places=8)
if __name__=='__main__': unittest.main()
