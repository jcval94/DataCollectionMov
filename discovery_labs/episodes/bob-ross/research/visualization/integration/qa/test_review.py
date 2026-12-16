import unittest
from static_qa import audit, E, V
from build_hf03 import D, OLD, build, read, sha, configs

class Review(unittest.TestCase):
    def test_read_only_rebuild(self):
        files=[D/'report.html',D/'checkpoint.json',D/'feedback.md',D/'data/visual_data.json']
        historical=[p for p in OLD.rglob('*') if p.is_file()]
        before={p:sha(p) for p in files+historical}
        build()
        self.assertEqual(before,{p:sha(p) for p in files+historical})
    def test_links_metadata_and_gates(self):
        a=audit()
        self.assertFalse(a['local_issues'])
        self.assertFalse([x for x in a['manifests'] if x['issues']])
        self.assertEqual(a['browser'],'PENDING')
    def test_exact_frozen_figures_and_scales(self):
        size,grid,matching=configs(D/'report.html')
        self.assertEqual(size['spec']['valueDomain'],[0,381])
        self.assertEqual([r['value'] for r in size['views'][0]['rows']],[236,106,36,3])
        old=configs(OLD/'report.html')
        self.assertEqual(grid['spec']['valueDomain'],[-1,1])
        self.assertEqual([[r['score'] for r in v['rows']] for v in grid['views']],[[r['score'] for r in v['rows']] for v in old[0]['views']])
        self.assertEqual([max(v['rows'],key=lambda r:r['score'])['k'] for v in grid['views']],[2,3])
        self.assertEqual(matching['spec']['valueDomain'],[0,381])
        self.assertEqual([r['value'] for r in matching['views'][0]['rows']],[179,75])
        self.assertEqual(matching['views'],old[1]['views'])

if __name__=='__main__':unittest.main()
