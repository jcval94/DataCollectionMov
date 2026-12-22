import copy
import json
import unittest
from pathlib import Path
from ronda_inicial import render


class RoundTest(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads(
            Path(__file__).with_name("ronda_inicial.example.json").read_text(encoding="utf-8")
        )

    def test_replay(self):
        first = render(self.fixture)
        self.assertEqual(first, render(copy.deepcopy(self.fixture)))
        self.assertNotIn("Viabilidad", first["APRENDIZAJE_02_PREGUNTAS.md"])
        self.assertIn("condicional", first["APRENDIZAJE_02_PRUEBAS.md"])

    def test_catalogue_only(self):
        self.fixture["preguntas"][0].update(alcance="catalogo", viabilidad="viable")
        self.assertIn("viable", render(self.fixture)["APRENDIZAJE_02_PRUEBAS.md"])

    def test_reject_invalid(self):
        for patch in (
            {"fuentes": ["missing"]}, {"viabilidad": "viable"},
            {"escena": "Puntaje 88/100"}, {"respuesta_b": ""}
        ):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                data = copy.deepcopy(self.fixture)
                data["preguntas"][0].update(patch)
                render(data)
        data = copy.deepcopy(self.fixture)
        data["preguntas"] *= 2
        with self.assertRaises(ValueError):
            render(data)


if __name__ == "__main__":
    unittest.main()
