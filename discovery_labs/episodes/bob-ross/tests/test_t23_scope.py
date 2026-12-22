import json
import shutil
import tempfile
import unittest
from pathlib import Path

import importlib.util
source = Path(__file__).resolve().parents[1] / "research/t23/check_t23.py"
spec = importlib.util.spec_from_file_location("t23_scope_checker", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
ROOT, check = module.ROOT, module.check

class TestT23(unittest.TestCase):
    def copy_inputs(self, root):
        path = "research/t23/manifest.json"
        manifest = json.loads((ROOT/path).read_text(encoding="utf-8"))
        for source in [path, *manifest["files_sha256"]]:
            dst = root/source
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT/source, dst)
        return root/path, manifest

    def test_real_preflight(self):
        self.assertEqual(check()["slots_per_season"],13)
        self.assertFalse(check()["holdout_evaluated"])

    def test_detect_vote_or_csv_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ["storytelling/votos_r02.json", "data/elements-by-episode.csv"]:
                self.copy_inputs(root)
                with (root/name).open("ab") as f:
                    f.write(b"\n")
                with self.assertRaises(AssertionError):
                    check(root)

    def test_malformed_record_and_leakage_and_approval(self):
        for modify in [
            lambda m: m["records"][0].update(person=9),
            lambda m: m["records"][1].update(timestamp_s=1200),
            lambda m: m["temporal"]["backtest_origins"].append(31),
            lambda m: m["permissions"].update(new_models=True),
            lambda m: m["dataset"].update(seasons=32),
        ]:
            with tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp)
                p,m=self.copy_inputs(root)
                modify(m)
                p.write_text(json.dumps(m),encoding="utf-8")
                with self.assertRaises(AssertionError):
                    check(root)

if __name__ == "__main__":
    unittest.main()
