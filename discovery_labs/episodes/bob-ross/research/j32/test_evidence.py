import copy
import unittest
from check_evidence import HERE, read_json, validate, crosscheck

class EvidenceTest(unittest.TestCase):
    def setUp(self):
        self.data=read_json(HERE/"evidence.json")
    def reject(self, callback):
        bad=copy.deepcopy(self.data)
        callback(bad)
        with self.assertRaises(ValueError):
            validate(bad)
    def test_clean(self):
        self.assertEqual(validate(self.data)[0],21)
    def test_frozen_results(self):
        crosscheck()
    def test_duplicate_id(self):
        self.reject(lambda d:d["claims"].append(d["claims"][0]))
    def test_missing_source(self):
        self.reject(lambda d:d["claims"][0]["refs"].append("MISSING"))
    def test_empty_limit(self):
        self.reject(lambda d:d["claims"][0].update(counterexample_or_limit=""))
    def test_pending_promoted(self):
        self.reject(lambda d:d["claims"][-1].update(decision="REVIEW_SCIENCE"))
    def test_media_permission(self):
        self.reject(lambda d:d["claims"][0].update(visual_permission="APPROVED"))
    def test_t19_gate(self):
        self.reject(lambda d:d.update(t19="UNBLOCKED"))
    def test_changed_frozen_reference(self):
        self.reject(lambda d:next(s for s in d["sources"] if s["id"]=="CSV").update(sha256="0"*64))
    def test_duplicate_source(self):
        self.reject(lambda d:d["sources"].append(d["sources"][0]))
    def test_unsafe_path(self):
        self.reject(lambda d:next(s for s in d["sources"] if s["id"]=="CSV").update(path="../../../../AGENTS.md"))

if __name__=="__main__":
    unittest.main()
