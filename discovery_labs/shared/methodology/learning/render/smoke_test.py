"""Validate rendering and the stale-audio guard, without paid or cloud APIs."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

HERE = Path(__file__).resolve().parent
MODEL = None

class LearningSmoke(unittest.TestCase):
    def test_signed_source_and_stale_audio_guard(self):
        with TemporaryDirectory() as temp:
            path = Path(temp)
            script = [sys.executable, str(HERE / "construir_aprendizaje.py")]
            run = lambda *args: subprocess.run(script + list(map(str, args)), cwd=path,
                                             capture_output=True, encoding="utf-8")
            manifest = path / "case.json"
            r = run("--write-template", manifest)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(json.loads(manifest.read_text(encoding="utf-8")),
                             json.loads((HERE / "ross.example.json").read_text(encoding="utf-8")))
            r = run(manifest, "--pdf-only", "--out", path)
            self.assertEqual(r.returncode, 0, r.stderr)
            qa = json.loads((path / "qa.json").read_text(encoding="utf-8"))
            self.assertEqual(qa["sheet"]["pages"], 1)
            self.assertEqual(qa["sheet"]["links"], 9)
            self.assertFalse((path / "Ross_audio.mp3").exists())
            (path / "Ross_audio.mp3").write_bytes(b"not-valid")
            changed = json.loads(manifest.read_text(encoding="utf-8"))
            changed["audio"][0]["text"] += " Cambió."
            manifest.write_text(json.dumps(changed), encoding="utf-8")
            r = run(manifest, "--pdf-only", "--out", path)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("no está verificado", r.stderr)

    def test_offline_audio_when_model_given(self):
        if MODEL is None:
            self.skipTest("pasa la ruta ONNX para comprobar audio")
        with TemporaryDirectory() as temp:
            r = subprocess.run([sys.executable, str(HERE / "construir_aprendizaje.py"),
                                "--model", str(MODEL), "--out", temp],
                               capture_output=True, encoding="utf-8")
            self.assertEqual(r.returncode, 0, r.stderr)
            qa = json.loads((Path(temp) / "qa.json").read_text(encoding="utf-8"))
            self.assertEqual(len(qa["chapters"]), 6)
            self.assertGreater(qa["duration"], 120)
            mp3 = Path(temp) / "Ross_audio.mp3"
            self.assertLess(mp3.stat().st_size, 5 * 1024 * 1024)
            for seek in ("0", "126", "253"):
                subprocess.run([shutil.which("ffmpeg"), "-v", "error", "-ss", seek,
                                "-i", str(mp3), "-t", "3", "-af", "atempo=1.25",
                                "-f", "null", "-"], check=True)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        MODEL = Path(sys.argv.pop()).resolve(strict=True)
    unittest.main()
