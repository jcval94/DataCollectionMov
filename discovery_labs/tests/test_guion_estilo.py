"""Reglas de `estilo: partes`. Texto inventado; no usa el guion privado de Ross ni frases del canal de referencia."""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "discovery_labs/packages/guion/skill"
spec = importlib.util.spec_from_file_location("guion_estilo", SKILL / "scripts/guion.py")
guion = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = guion  # dataclasses lo necesita
spec.loader.exec_module(guion)

BASE = """---
episodio: panaderia
formato: suelto
estilo: partes
pregunta: ¿Por qué se acaba el pan antes de las nueve?
---

## [apertura] La fila
> visual: Una fila
Lucía llega a las ocho y ya no hay pan. ¿Quién se lo llevó?

## [seccion] Uno
> titulo: Parte 1. La primera hornada
Parte uno. La primera hornada.

## [explicacion] El horno
El horno se abre a las cinco. A las seis ya falta la mitad. ¿Quién compra tan temprano?

## [seccion] Dos
> titulo: Parte 2. Los que no hacen fila
Parte dos. Los que no hacen fila.

## [explicacion] La escuela
Una escuela recoge cuarenta piezas por la puerta de atrás. Nadie lo sabía.

## [profundidad] Tú también
> espectador: sí
Tú también apartas cosas por la puerta de atrás. ¿A quién dejaste esperando?

## [seccion] Final
> titulo: Parte final. La puerta
Parte final. La puerta.

## [cierre] Las nueve
> cta: Dime qué apartaste hoy
El pan se acaba antes de las nueve porque ya tenía dueño. Bonus track. Cuenta qué apartaste hoy.
"""


def check(text):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "guion.md"
        path.write_text(text, encoding="utf8")
        result = guion.revisar(guion.leer(path))
    return [x for x in result["bloqueos"] + result["avisos"] if x.startswith("estilo partes")]


class EstiloPartes(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check(BASE), [])

    def test_other_scripts_are_untouched(self):
        self.assertEqual(check(BASE.replace("estilo: partes\n", "").replace("Bonus", "Fin")), [])

    def test_each_rule_can_fail(self):
        mirror = "> espectador: sí\n"
        cases = {
            "partes numeradas": BASE.replace("Parte 2. Los que no hacen fila\n", "Los que no hacen fila\n"),
            "falta una «Parte final»": BASE.replace("> titulo: Parte final. La puerta", "> titulo: La puerta"),
            "repite la frase anterior": BASE.replace("Parte 2. Los que no hacen fila\n", "Parte 2. Quién compra temprano\n"),
            "ninguna escena voltea": BASE.replace(mirror, ""),
            "justo después de un rótulo": BASE.replace("## [explicacion] La escuela\n", "## [explicacion] La escuela\n" + mirror),
            "no se retoma la pregunta": BASE.replace("El pan se acaba antes de las nueve porque ya tenía dueño.", "Gracias."),
            "no hay bonus": BASE.replace("Bonus track. ", ""),
        }
        for message, text in cases.items():
            with self.subTest(message=message):
                self.assertNotEqual(text, BASE)
                self.assertTrue(any(message in x for x in check(text)), check(text))

    def test_reference_is_wired(self):
        self.assertIn("references/futuro-en-construccion.md", (SKILL / "SKILL.md").read_text("utf8"))
        reference = (SKILL / "references/futuro-en-construccion.md").read_text("utf8")
        self.assertIn("Lo que no se copia", reference)


if __name__ == "__main__":
    unittest.main()
