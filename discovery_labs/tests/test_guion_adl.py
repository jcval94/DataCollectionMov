"""A4. Se ejecuta también con portability_smoke.py. Solo entradas sintéticas."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "discovery_labs/packages/guion"
ADAPTER = ROOT / ".claude/skills/guion"
ROUTER = ROOT / "discovery_labs/shared/methodology/router"


def python(script, *args, expected=0):
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(script), *args],
        cwd=ROOT,
        check=False,
        capture_output=True,
        encoding="utf8",
        timeout=45,
    )
    if proc.returncode != expected:
        raise AssertionError((script, proc.returncode, proc.stderr[-700:]))
    return proc


class GuionADL(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.draft = self.root / "texto.md"
        self.draft.write_text("Frase sintética de prueba.", encoding="utf8")

    def test_adapter_required(self):
        self.assertTrue((ADAPTER / "scripts/guion.py").is_file())
        python(PACKAGE / "sincronizar.py", "--revisar")

    def test_export_no_overwrite(self):
        target = self.root / "repo/.claude/skills/guion"
        target.parent.mkdir(parents=True)
        sync = PACKAGE / "sincronizar.py"
        python(sync, "--exportar", target)
        legacy = ADAPTER / "scripts/copiar.py"
        python(legacy, self.root / "repo", "--revisar")
        guide = target / "SKILL.md"
        guide.write_text("Cambio local", encoding="utf8")
        python(legacy, self.root / "repo", "--revisar", expected=1)
        python(legacy, self.root / "repo", expected=2)
        python(sync, "--exportar", target, expected=1)
        self.assertEqual(guide.read_text("utf8"), "Cambio local")

    def test_discovery_contracts(self):
        guide = (ADAPTER / "SKILL.md").read_text("utf8")
        self.assertIn("name: guion", guide.split("---")[1])
        self.assertIn("preparar.py", guide)
        self.assertIn("@AGENTS.md", (ROOT / "CLAUDE.md").read_text("utf8"))
        for name in ("AGENTS.md", "discovery_labs/AGENTS.md"):
            self.assertIn(
                ".claude/skills/guion/SKILL.md", (ROOT / name).read_text("utf8")
            )
        local = (ROOT / "discovery_labs/AGENTS.md").read_text("utf8")
        self.assertIn("packages/guion/skill/SKILL.md", local)
        self.assertNotIn("copia fijada desde jcval94/harness-video", local)
        self.assertIn("discovery_labs/packages/guion/preparar.py", local)
        self.assertIn("lector ciego (P06)", local)
        self.assertIn("AGENTS.md", (PACKAGE / "README.md").read_text("utf8"))

    def test_cli_prompt(self):
        for task in ("potenciar", "revisar", "apertura", "cierre", "curva"):
            with self.subTest(task=task):
                results = [
                    json.loads(
                        python(
                            path / "scripts/guion.py",
                            "prompt",
                            self.draft,
                            "--tarea",
                            task,
                        ).stdout
                    )
                    for path in (ADAPTER, PACKAGE / "skill")
                ]
                self.assertEqual(*results)
                self.assertIn("Frase sintética", results[0]["usuario"])
                self.assertIn("preparar.py", results[0]["sistema"])

    def test_exposure_and_attribution(self):
        cmd = PACKAGE / "preparar.py"
        trace = self.root / "personal.json"
        if not (ROUTER / "catalog_prompt.py").exists():
            result = python(cmd, self.draft, trace, expected=2)
            self.assertIn("Falta #105", result.stderr)
            self.assertFalse(trace.exists())
            self.assertFalse(result.stdout)
            return
        control = self.root / "control.json"
        a = json.loads(python(cmd, self.draft, trace).stdout)
        b = json.loads(python(cmd, self.draft, control, "--control").stdout)
        self.assertEqual(a["sistema"], b["sistema"])
        prefix, refs = a["usuario"].split("\n\nReferencias de voz", 1)
        self.assertTrue(b["usuario"].startswith(prefix))
        tail = b["usuario"][len(prefix) :]
        self.assertTrue(tail and refs.endswith(tail))
        block = refs[: -len(tail)]
        for key in ("JC-001", "JC-002"):
            self.assertEqual(block.count(key), 1)
        for other in ("R1-", "REF-", "JC-003", "JC-004", "Hankins", "7.2"):
            self.assertNotIn(other, block)
        self.assertEqual(json.loads(control.read_text("utf8"))["consulted"], [])
        data = json.loads(trace.read_text("utf8"))
        self.assertEqual([e["id"] for e in data["consulted"]], ["JC-001", "JC-002"])
        self.assertEqual(data["planned"], data["applied"])
        self.assertNotIn("Frase sintética", trace.read_text("utf8"))
