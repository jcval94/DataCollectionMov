import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from replay import render

SOURCE = Path(__file__).resolve().parents[3] / "episodes/bob-ross/storytelling/ronda02.json"


class ReplayTest(unittest.TestCase):
    def test_frozen(self):
        result = render(SOURCE)
        self.assertEqual(result, render(SOURCE))
        self.assertEqual(len(result), 3)
        for filename, content in result.items():
            self.assertEqual(content, (SOURCE.parent / filename).read_text(encoding="utf-8"))
        menu = result["APRENDIZAJE_02_PREGUNTAS_R02.md"]
        self.assertNotRegex(menu, r"BR-|HF-|/5|/100")
        self.assertEqual(menu.count("\n## "), 7)
        self.assertIn("PERSON | 1 | S03E10", result["APRENDIZAJE_01_LENGUAJE.md"])

    def test_reject_changes(self):
        data = json.loads(SOURCE.read_text(encoding="utf-8"))
        for field in ("dataset", "anterior"):
            data[field] = str(SOURCE.parent / data[field])
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "case.json"
            for patch in ({"sha256": "bad"}, {"votos": data["votos"][::-1]},
                          {"fuentes": {}}, {"motivos": {"missing": "x"}},
                          {"escenas": data["escenas"] * 2}):
                with self.subTest(field=next(iter(patch))), self.assertRaises(ValueError):
                    path.write_text(json.dumps(data | patch), encoding="utf-8")
                    render(path)


if __name__ == "__main__":
    unittest.main()
