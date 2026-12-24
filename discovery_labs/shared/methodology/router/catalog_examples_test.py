import subprocess
import tempfile
import unittest
from pathlib import Path

from catalog_examples import SOURCE, prompt, select
from catalog_trace import PILOT


class ExamplesTest(unittest.TestCase):
    def test_direct_only(self):
        examples = select(("explicacion", "transicion"))
        self.assertEqual([e["id"] for e in examples], ["JC-001", "JC-002"])
        self.assertEqual(SOURCE, PILOT["index"])
        out = prompt("Control", examples)
        self.assertTrue(out.startswith(prompt("Control", []) + "\n\n"))
        self.assertIn("alteramos las dimensiones", out)
        self.assertIn("cuál habría pintado después", out)
        for value in ["Giramos el mapa", "JC-003", "R1-", "REF-", "Hankins", "7.2"]:
            self.assertNotIn(value, out)

    def test_single_function(self):
        self.assertEqual([e["id"] for e in select(("transicion",))], ["JC-002"])
        for value in [("JC-003",), ("apertura",), (), ("explicacion", "explicacion")]:
            with self.assertRaises(ValueError):
                select(value)

    def test_no_silent_fallback(self):
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run(["git", "init", "-q", folder], check=True)
            with self.assertRaisesRegex(ValueError, "Falta el índice"):
                select(("explicacion",), root=Path(folder))


if __name__ == "__main__":
    unittest.main()
