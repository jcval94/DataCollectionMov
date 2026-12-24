"""C3. El planificador de montaje, sin video, sin red y con textos inventados."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "discovery_labs/packages/montaje"
GUION = """---
episodio: panaderia-sintetica
formato: suelto
pregunta: ¿Por qué se acaba el pan?
---

## [apertura] La fila
> visual: Una fila
> gancho: ya no hay pan
Lucía llega a las ocho y ya no hay pan. Nadie sabe quién se lo llevó y la fila sigue creciendo hasta la esquina.

## [cifra] Las cuentas
> visual: Barras
> claims: c1
> valor: 40
> grafico: barras | Piezas por la puerta de atrás
| Quién | Piezas |
|---|---|
| Escuela | 40 |
| Fila | 12 |
Una escuela recoge cuarenta piezas por la puerta de atrás antes de que abra la tienda. A la fila le quedan doce.

## [cierre] La puerta
> visual: La puerta
> frase: ya tenía dueño
> cta: Dime qué apartaste hoy
El pan no se acaba. Lucía entiende que ya tenía dueño antes de que ella saliera de su casa.

## Afirmaciones
- c1: La escuela recoge 40 piezas | fuente: inventada | estado: ESTADO | limites: ejemplo ficticio
"""


def run(*args):
    return subprocess.run([sys.executable, "-X", "utf8", *map(str, args)], cwd=PACKAGE, capture_output=True, encoding="utf8", timeout=120)


class Montaje(unittest.TestCase):
    def rehearse(self, state, *flags):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = Path(tmp.name)
        (folder / "guion.md").write_text(GUION.replace("ESTADO", state), encoding="utf8")
        return folder / "ensayo", run(PACKAGE / "ensayo.py", folder / "guion.md", "-o", folder / "ensayo", *flags)

    def test_package_suite(self):
        done = run("-m", "unittest", "discover", "-s", "tests")
        self.assertEqual(done.returncode, 0, done.stderr[-1500:])
        self.assertIn("Ran 66 tests", done.stderr)

    def test_script_reaches_a_plan(self):
        out, done = self.rehearse("verificado")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        plan = json.loads((out / "plan.json").read_text("utf8"))
        self.assertNotIn("nota", plan)
        self.assertIn("graficos.barras", [m["receta"] for m in plan["momentos"]])

    def test_unverified_claim_stops_the_plan(self):
        out, done = self.rehearse("borrador")
        self.assertEqual(done.returncode, 1)
        self.assertIn("sólo entra lo aprobado o verificado", done.stdout)
        self.assertFalse((out / "plan.json").exists())

    def test_rehearsal_flag_never_approves(self):
        out, done = self.rehearse("borrador", "--suponer-aprobado")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("ENSAYO", json.loads((out / "plan.json").read_text("utf8"))["nota"])
        script = json.loads((out / "script.json").read_text("utf8"))
        self.assertEqual({c["status"] for c in script["claims"]}, {"draft"})

    def test_activation(self):
        skill = (ROOT / ".claude/skills/planear-montaje/SKILL.md").read_text("utf8")
        self.assertIn("name: planear-montaje", skill)
        self.assertIn(".claude/skills/planear-montaje/SKILL.md", (ROOT / "AGENTS.md").read_text("utf8"))


if __name__ == "__main__":
    unittest.main()
