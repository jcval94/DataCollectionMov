"""Pruebas offline de los puntos de entrada. Ningún texto ni episodio real se genera."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_guion_estilo import BASE, ROOT, check

CLI = ROOT / ".claude/skills/guion/scripts/guion.py"
PREP = ROOT / "discovery_labs/packages/guion/preparar.py"
DEMOS = ROOT / "discovery_labs/shared/methodology/capitulos/ejemplos"
MARK = "# references/futuro-en-construccion.md"


class Activacion(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.draft = self.folder / "texto.md"

    def call(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, *args], cwd=ROOT, capture_output=True, text=True, check=False
        )
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout

    def test_prompt(self):
        plain = BASE.replace("estilo: partes\n", "")
        for text, flags, copies in [
            (BASE, [], 1),
            (plain, [], 0),
            (plain + "\nestilo: partes", [], 0),
            (plain, ["--adl", "--instruccion", "Revisa."], 1),
            (BASE, ["--sin-skill", "--adl"], 0),
            (plain.replace("formato:", "proyecto: ADL\nformato:"), [], 1),
        ]:
            with self.subTest(flags=flags, copies=copies):
                self.draft.write_text(text, encoding="utf8")
                result = json.loads(self.call(CLI, "prompt", self.draft, *flags))
                self.assertEqual(result["sistema"].count(MARK), copies)

    def test_scope(self):
        path = self.folder / "discovery_labs/episodes/demo/guion.md"
        path.parent.mkdir(parents=True)
        for draft, flags in [(path, []), (self.draft, ["--adl"])]:
            draft.write_text(BASE.replace("estilo: partes\n", ""), encoding="utf8")
            result = json.loads(self.call(CLI, "revisar", draft, "--json", *flags, code=2))
            self.assertIn("requiere estilo: partes", str(result["bloqueos"]))
            self.assertIn(MARK, json.loads(self.call(CLI, "prompt", draft, *flags))["sistema"])

    def test_incomplete(self):
        self.assertTrue(check(BASE.replace("Parte 2.", "Parte 1.")))
        self.assertTrue(check(BASE.replace("Parte 2.", "Parte 12.")))
        self.assertTrue(check(BASE.replace("pregunta:", "otro:")))
        self.assertTrue(check(BASE.replace("estilo: partes", "proyecto: ADL")))
        self.assertFalse(check(BASE.replace("Parte 1.", "Parte uno.").replace("Parte 2.", "Parte dos.")))

    def test_transfer(self):
        for name in ("sintetico", "mano-caliente"):
            entry = DEMOS / name / "entrada.json"
            data = json.loads(entry.read_text("utf8"))
            trace = self.folder / name
            self.draft.write_text(f"---\nepisodio: {data['episode_id']}\n---\nEnsayo local.", encoding="utf8")
            pedido = json.loads(self.call(PREP, self.draft, trace, "--entrada", entry))
            self.assertEqual(pedido["sistema"].count(MARK), 1)
            self.assertIn(data["pregunta_central"], pedido["usuario"])
            self.assertNotIn("Revisión privada de bob-ross", pedido["usuario"])
            log = json.loads(trace.read_text("utf8"))
            self.assertEqual(log["controls"]["duration_s"], data["duracion_objetivo_s"])
            self.assertEqual(log["synthetic"], data["synthetic"])
            self.assertNotIn("Ensayo local.", trace.read_text("utf8"))
        other = self.folder / "other"
        self.call(PREP, self.draft, other, code=2)
        self.assertFalse(other.exists())
