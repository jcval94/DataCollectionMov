"""Pruebas ejecutadas por portability_smoke en la suite de integridad de Discovery Labs."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
METHOD = ROOT / "discovery_labs/shared/methodology"


class NarrativeRouter(unittest.TestCase):
    def test_router(self):
        subprocess.run(
            ["node", str(METHOD / "router/test.cjs")], cwd=ROOT, check=True, timeout=90
        )

    def test_experiment_activation(self):
        router = METHOD / "router"
        # #109 cubre catalog_test.py y partes. Aquí se prueba la consulta automática.
        if not any(
            (router / f"catalog_{x}.py").exists()
            for x in ("prompt", "examples", "experiment")
        ):
            self.skipTest("El checkout es anterior a #105")
        for name in (
            "prompt",
            "examples",
            "experiment",
            "examples_test",
            "experiment_test",
        ):
            self.assertTrue((router / f"catalog_{name}.py").is_file(), name)
        subprocess.run(
            [
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                str(router),
                "-p",
                "catalog_*_test.py",
            ],
            cwd=ROOT,
            check=True,
            timeout=120,
        )
