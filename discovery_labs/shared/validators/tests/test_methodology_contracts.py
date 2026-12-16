"""Optional Node CLI check integrated into the existing shared Python suite."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest

METHOD = Path(__file__).resolve().parents[2] / "methodology"
NODE = shutil.which("node")


@unittest.skipUnless(NODE, "Node unavailable; run methodology CLI separately")
class MethodologyContractTests(unittest.TestCase):
    def test_self_test(self):
        proc = subprocess.run(
            [NODE, str(METHOD / "validate.cjs"), "--self-test"],
            check=True, capture_output=True, text=True, timeout=30,
        )
        result = json.loads(proc.stdout)
        self.assertGreaterEqual(len(result), 22)
        self.assertTrue(all(item["pass"] for item in result))

    def test_adversarial(self):
        subprocess.run([NODE, str(METHOD / "redtest.cjs")], check=True, timeout=30)

    def test_experimental_suite(self):
        subprocess.run([NODE, str(METHOD / "bench.cjs")], check=True, timeout=60)

    def test_fixture_bundle_cli(self):
        proc = subprocess.run(
            [NODE, str(METHOD / "validate.cjs"), "--validate",
             str(METHOD / "fixtures.json")],
            check=True, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(json.loads(proc.stdout)["errors"], [])


if __name__ == "__main__":
    unittest.main()
