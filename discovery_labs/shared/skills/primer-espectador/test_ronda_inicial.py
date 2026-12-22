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


class RoundV2Test(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name(
            "ronda_inicial.v2.example.json").read_text(encoding="utf-8"))

    def test_valid_replay_and_no_scores(self):
        outputs = render(self.data)
        self.assertEqual(outputs, render(copy.deepcopy(self.data)))
        menu = outputs["APRENDIZAJE_02_PREGUNTAS.md"]
        annex = outputs["APRENDIZAJE_02_PRUEBAS.md"]
        self.assertEqual(menu.count("Método previsto:"), 6)
        self.assertNotIn("Viabilidad", menu)
        self.assertNotIn("/5", menu)
        self.assertIn("4 desde ALG, 2 libres, 1 especulativas", annex)
        self.assertIn("registros catalogados revisados: 3", annex)

    def test_invalid_question_contract(self):
        for patch in (
            {"algoritmo_id": "ALG-999"}, {"algoritmo_id": None},
            {"metodo": "Puntaje 4/5"}, {"unidad": ""},
            {"especulativa": "sí"}, {"especulativa": True},
            {"insumos": []}
        ):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                data = copy.deepcopy(self.data)
                data["preguntas"][0].update(patch)
                render(data)

    def test_catalog_review(self):
        self.data["catalogo_sha256"] = "not-the-catalog"
        with self.assertRaisesRegex(ValueError, "Catálogo ALG cambiado"):
            render(self.data)

    def test_free_algorithm_does_not_change_origin(self):
        self.data["preguntas"][4]["algoritmo_id"] = "ALG-113"
        self.assertIn("4 desde ALG, 2 libres", render(self.data)["APRENDIZAJE_02_PRUEBAS.md"])

    def test_composition_exception(self):
        self.data["preguntas"].pop()
        with self.assertRaisesRegex(ValueError, "excepcion_composicion"):
            render(self.data)
        self.data["excepcion_composicion"] = "Material incompleto, sin rellenar."
        self.assertIn("Excepción de composición", render(self.data)["APRENDIZAJE_02_PRUEBAS.md"])

    def test_no_speculative_question_requires_exception(self):
        self.data["preguntas"][4]["especulativa"] = False
        with self.assertRaisesRegex(ValueError, "excepcion_composicion"):
            render(self.data)

    def test_input_unlisted_source(self):
        self.data["preguntas"][0]["insumos"][0]["fuente"] = "F3"
        with self.assertRaises(ValueError):
            render(self.data)

    def test_access_depth(self):
        self.data["fuentes"][0]["estado"] = "pasaje"
        with self.assertRaisesRegex(ValueError, "nivel de acceso"):
            render(self.data)

    def test_pending_required_input(self):
        self.data["preguntas"][0]["insumos"][0]["estado"] = "pendiente"
        with self.assertRaisesRegex(ValueError, "Viable con insumo"):
            render(self.data)

    def test_coverage(self):
        self.data["cobertura"]["total_catalogado"] = 2
        with self.assertRaisesRegex(ValueError, "exceden inventario"):
            render(self.data)

    def test_distinct_editions_deduplicated(self):
        self.data["fuentes"][1]["registro"] = "A"
        self.assertIn("registros catalogados revisados: 2", render(self.data)["APRENDIZAJE_02_PRUEBAS.md"])

    def test_source_url(self):
        self.data["fuentes"][0]["url"] = "documento"
        with self.assertRaisesRegex(ValueError, "URL"):
            render(self.data)

    def test_expansion_requires_stop(self):
        del self.data["cobertura"]["ampliaciones"][0]["parada"]
        with self.assertRaisesRegex(ValueError, "parada"):
            render(self.data)


if __name__ == "__main__":
    unittest.main()
