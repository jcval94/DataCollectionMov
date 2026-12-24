"""Checks ejecutados por portability_smoke en la suite de integridad de Discovery Labs."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
METHOD = ROOT / "discovery_labs/shared/methodology"


class NarrativeRouter(unittest.TestCase):
    def test_router_and_parts(self):
        for name in ("router/test.cjs", "capitulos/partes/test.cjs"):
            with self.subTest(name=name):
                subprocess.run(
                    ["node", str(METHOD / name)], cwd=ROOT, check=True, timeout=90
                )

    def test_catalog(self):
        router = METHOD / "router"
        # unittest discover devuelve éxito incluso si no encuentra ninguna prueba.
        self.assertTrue((router / "catalog_test.py").is_file())
        subprocess.run(
            [
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                str(router),
                "-p",
                "catalog*test.py",
            ],
            cwd=ROOT,
            check=True,
            timeout=120,
        )
