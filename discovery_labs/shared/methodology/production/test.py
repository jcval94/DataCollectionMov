import sys
sys.dont_write_bytecode = True
import unittest
from copy import deepcopy
from preview import assemble, candidate, inspect, fixture, probe, render, Path, sp, tempfile


class Tests(unittest.TestCase):
    def test_faults(self):
        scenes, _ = fixture()
        plan = assemble(scenes)
        self.assertEqual(inspect(plan,scenes),[])
        for key,val in [('start_s',9),('end_s',10),('caption_y',1280),
                        ('claim_ids',['fake']),('asset',None),('approved',True),('text','unverified')]:
            mutated = deepcopy(plan)
            mutated['scenes'][1][key] = val
            self.assertTrue(inspect(mutated,scenes),key)
        plan['publish'] = True
        self.assertTrue(inspect(plan,scenes))

    def test_rights(self):
        scenes, _ = fixture()
        asset = assemble(scenes)['scenes'][0]['asset']
        self.assertEqual(candidate(asset,set()),'exact_candidate')
        self.assertEqual(candidate(asset,{asset['asset_id']}),'ambiguous')
        for key,val in [('rights','unknown'),('rights_ref',' '),('reachable',False),('cost',200),('cost',False),('source',' '),('author',' '),
                        ('identity','contextual'),('duration_s',0),('duration_s',True),('duration_s',float('nan')),('asset_id',' '),('format','unknown')]:
            self.assertNotEqual(candidate(dict(asset,**{key:val}),set()),'exact_candidate')

    def test_render(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'pilot.mp4'
            render(path,*fixture())
            self.assertEqual(probe(path,64),[])
            self.assertIn('duration',probe(path,66))
            silent = path.with_name('no-audio.mp4')
            sp.run(['ffmpeg','-v','error','-i',str(path),'-an','-c:v','copy',str(silent)],check=True)
            self.assertIn('audio',probe(silent,64))


if __name__ == '__main__':
    unittest.main()
