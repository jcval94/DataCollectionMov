"""Run the V3 local pipeline and checks using the invoking Python and PATH."""
from pathlib import Path
import os
import shutil
import re
import subprocess
import sys
import argparse
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
LAB = "discovery_labs"
PYTHON = sys.executable
REQUIRED = (
    f"{LAB}/requirements-ci.txt",
    f"{LAB}/episodes/bob-ross/data/elements-by-episode.csv",
    f"{LAB}/shared/methodology/registry.json",
    f"{LAB}/shared/methodology/learning/render/ross.example.json",
    f"{LAB}/tests/dashboard_logic.cjs",
)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--doctor", action="store_true")
    options = parser.parse_args()
    if sys.version_info[:2] != (3, 12):
        parser.error("Usa Python 3.12: otras versiones no se han validado.")
    for command in ("git", "node"):
        if not shutil.which(command):
            parser.error(f"Falta {command} en PATH.")
    for path in REQUIRED:
        subprocess.run(["git", "ls-files", "--error-unmatch", path],
                       cwd=ROOT, stdout=subprocess.DEVNULL, check=True)
        if not (ROOT / path).is_file():
            parser.error(f"Falta {path}. Revisa tu checkout.")
    # Scope the heuristic to portable entry points, not dataset prose or negative fixtures.
    entrypoints = [ROOT / LAB / "scripts" / "portability_smoke.py", *(
        ROOT / LAB / "shared/methodology/learning/render").glob("*.py")]
    private_mounts = re.compile(r"(?:/workspace|/home|/Users|[A-Za-z]:[\\]Users)[/\\]")
    for path in entrypoints:
        text = path.read_text(encoding="utf-8")
        # The detector's own pattern is intentionally not executable configuration.
        if path.name != "portability_smoke.py" and private_mounts.search(text):
            parser.error(f"Ruta de máquina detectada: {path.name}")
    with TemporaryDirectory(prefix="adl-smoke-") as cache:
        exercise(options.doctor, cache)

def exercise(doctor, cache):
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               PYTHONNOUSERSITE="1", MPLCONFIGDIR=cache)
    def run(*argv, cwd=ROOT):
        subprocess.run(argv, cwd=cwd, env=env, check=True)
    run("node", "-e", "if (+process.versions.node.split('.')[0] < 20) process.exit(1)")
    run(PYTHON, "-m", "pip", "check")
    run(PYTHON, "-c", "import numpy,pandas,scipy,sklearn,matplotlib,playwright")
    if doctor:
        return
    for file in ("run_pilots", "run_research", "build_catalog", "finalize_evidence", "build_delivery"):
        run(PYTHON, f"{LAB}/scripts/{file}.py")
    run(PYTHON, "-m", "unittest", "discover", "-s", f"{LAB}/tests")
    run("node", f"{LAB}/tests/dashboard_logic.cjs")
    run("node", "validate.cjs", "--self-test", cwd=ROOT / LAB / "shared" / "methodology")
    run("node", "--test", "optimizer/test.cjs", "optimizer/ledger.test.cjs",
        cwd=ROOT / LAB / "shared" / "methodology")
    run("node", "--test", "change-review/test.cjs", cwd=ROOT / LAB / "shared" / "methodology")
    run("node", "capitulos/test.cjs", cwd=ROOT / LAB / "shared" / "methodology")
    run("node", "capitulos/partes/test.cjs", cwd=ROOT / LAB / "shared" / "methodology")
    run(PYTHON, f"{LAB}/shared/methodology/router/catalog_test.py", "-v")
    run(PYTHON, "-m", "unittest", "test_video_export", cwd=ROOT / LAB / "shared/methodology/story")
    run("git", "diff", "--exit-code", "HEAD", "--", f"{LAB}/catalog")

if __name__ == "__main__":
    main()
