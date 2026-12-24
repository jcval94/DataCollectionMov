"""python discovery_labs/shared/methodology/router/catalog_test.py -v"""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from catalog import D, GUION, HERE, PACKAGE, PINNED, inventory, local_guion, origin, snapshot, topological
from catalog_trace import PILOT, run, validate_refs

ROOT = HERE.parents[3]
CONTROLS = dict(model='fixture', config={'seed': 1}, budget=0, prompt_id='synthetic-v1')


class CatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = inventory([ROOT], snapshots=True)
        cls.skills = {s['id'].split('/')[-2]: s for s in cls.data['skills'] if s['scope'] == D}

    def test_router(self):
        self.assertIn('route:P05', self.skills['video-opening']['activation'])
        self.assertIn('route:P06', self.skills['fresh-eyes-audience']['activation'])
        self.assertIn('reference:discovery_labs/AGENTS.md', self.skills['guion']['activation'])
        self.assertNotIn('route:P05', self.skills['capitulos']['activation'])
        self.assertIn('support:P02', self.skills['primer-espectador']['activation'])
        self.assertTrue(all(not s['authorize'] and not s['execute'] for s in self.data['router']['steps']))
        for key, dep in [('early', ['P01']), ('final', ['P05', 'P06'])]:
            self.assertEqual(self.data['router']['scenarios'][key]['edges']['P07'], dep)

    def test_cli_compatibility(self):
        data = json.loads(subprocess.check_output(['python', str(HERE / 'catalog.py'), str(ROOT)]))
        self.assertEqual(data, inventory([ROOT]))
        self.assertEqual(len(data['revisions']), 1)
        self.assertTrue(all({'id', 'blob', 'files'} <= s.keys() for s in data['skills']))
        with self.assertRaises(ValueError):
            inventory([ROOT, ROOT])

    def test_distinct_functions_and_pins(self):
        self.assertEqual(len(self.data['functional_overlap']['preguntas']), 4)
        self.assertEqual(self.skills['guion']['source']['verified_files'], 11)
        self.assertIn(self.skills['guion']['blob'], self.data['identical_skills'])
        packages = [s for s in self.data['skills'] if s['scope'] == 'package']
        if packages:
            self.assertEqual(len(packages), 1)
            self.assertEqual(packages[0]['blob'], self.skills['guion']['blob'])
            self.assertNotIn(packages[0]['id'], self.data['episode_order'])
            self.assertEqual(self.skills['guion']['source']['repo'], D)
        self.assertFalse(self.data['identical_folders'])
        self.assertTrue(all(s['function'] for s in self.data['skills']))
        self.assertFalse(any('research-question-architect' in s for s in self.data['episode_order']))

    def test_drift(self):
        revision, files, read_blob = snapshot(ROOT)
        if PACKAGE + 'SKILL.md' in files:
            bundle = {p[len(GUION):]: b for p, b in files.items() if p.startswith(GUION)}
            with self.assertRaisesRegex(ValueError, 'Divergencia'):
                local_guion({**bundle, 'SKILL.md': 'broken'}, files, read_blob, revision)
            with self.assertRaisesRegex(ValueError, 'Manifiesto'):
                local_guion(bundle, files, lambda p: read_blob(p) + b'x' if p.endswith('guion.py')
                            else read_blob(p), revision)
            return
        bundle = {p[len(GUION):]: v for p, v in PINNED['harness-video']['files'].items()
                  if p.startswith(GUION)}
        read = lambda p: (ROOT / p).read_bytes().replace(b'\r\n', b'\n')
        with self.assertRaisesRegex(ValueError, 'Divergencia'):
            origin({**bundle, 'SKILL.md': 'broken'}, read)
        with self.assertRaisesRegex(ValueError, 'Manifiesto'):
            origin(bundle, lambda p: read(p) + b'x' if p.endswith('guion.py') else read(p))

    def test_bad_graph(self):
        for graph in [{'a': ['b']}, {'a': ['a']}, {'a': ['b'], 'b': ['c'], 'c': ['a']}]:
            with self.subTest(graph=graph), self.assertRaises(ValueError):
                topological(graph)

    def test_provenance(self):
        for key, kind in [('JC-003', 'jc_original'), ('R1-05', 'jc_original'),
                          ('JC-001', 'reconstruction'), ('x', 'human_rating'), ('y', 'experiment')]:
            with self.assertRaises(ValueError):
                validate_refs([dict(id=key, kind=kind, source=PILOT['index'])])
        validate_refs([dict(id='JC-001', kind='jc_original', source=PILOT['index'])])
        self.assertTrue(all(e['actual_order'] is None for e in PILOT['experiments']))

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / 'trace.json'
        self.ids = {k: s['id'] for k, s in self.skills.items()}

    def attempt(self, plan, adapters, key='test'):
        return run(self.data, plan, adapters, [], self.path.with_name(key + '.json'),
                   run_id=key, refs=[], controls=CONTROLS)

    def test_one_factor(self):
        a, b = self.ids['video-opening'], self.ids['lenguaje-de-los-datos']
        adapters = {a: lambda x: x + ['A'], b: lambda x: x + ['B']}
        first = self.attempt([a, b], adapters, 'A')
        second = self.attempt([b, a], adapters, 'B')
        base = self.attempt([], {}, 'base')
        for key in ('input_sha256', 'catalog_sha256', 'controls', 'refs'):
            self.assertEqual(first[key], second[key])
            self.assertEqual(first[key], base[key])
        self.assertEqual(first['applied'], second['applied'][::-1])
        self.assertNotEqual(first['output_sha256'], second['output_sha256'])
        self.assertFalse(base['applied'])
        with self.assertRaises(FileExistsError):
            self.attempt([], {}, 'base')

    def test_skip_and_dependencies(self):
        a, b = self.ids['capitulos'], self.ids['guion']
        data = self.attempt([a, b], {b: lambda x: self.fail('blocked')})
        self.assertEqual([e['status'] for e in data['events']], ['skipped', 'blocked'])
        self.assertEqual(data['applied'], [])
        for order in ([b, a], [b], [a, a], ['unknown']):
            with self.assertRaises(ValueError):
                self.attempt(order, {})

    def test_failed_adapter(self):
        a = self.ids['capitulos']
        with self.assertRaises(ZeroDivisionError):
            self.attempt([a], {a: lambda x: 1/0})
        data = json.loads(self.path.with_name('test.json').read_text('utf8'))
        self.assertEqual(data['status'], 'failed')
        self.assertEqual(data['applied'], [])


if __name__ == '__main__':
    unittest.main()
