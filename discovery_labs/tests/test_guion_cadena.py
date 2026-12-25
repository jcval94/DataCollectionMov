"""La cadena de Bob Ross está completa, se repite igual y avisa cuando algo cambia."""
import copy
import importlib.util
import json
import shutil
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

RAIZ = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("cadena", RAIZ / "discovery_labs/packages/guion/cadena.py")
cadena = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cadena)
RUTA = RAIZ / "discovery_labs/episodes/bob-ross/storytelling/fec01/cadena.json"


class Cadena(unittest.TestCase):
    def setUp(self):
        self.c = json.loads(RUTA.read_text(encoding="utf-8"))

    def copia(self, tmp):
        for x in self.c["corpus"] + self.c["pasos"]:
            for a in [] if x.get("repo") else x.get("archivos", []) + x.get("sale", []):
                destino = Path(tmp) / a["ruta"]
                destino.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(RAIZ / a["ruta"], destino)
        return Path(tmp)

    def test_completa(self):
        errores, _ = cadena.revisar(self.c)
        self.assertEqual(errores, [])

    def test_los_pasos_mecanicos_se_repiten_igual(self):
        self.assertEqual(cadena.rehacer(self.c), [])

    def test_un_entregable_cambiado_falla_y_el_corpus_avisa(self):
        with TemporaryDirectory() as tmp:
            raiz = self.copia(tmp)
            # El corpus puede haber avanzado desde el sello: se parte de lo que haya.
            self.c["corpus"][0]["archivos"][0]["sha256"] = cadena.huella_local(
                raiz, self.c["corpus"][0]["archivos"][0]["ruta"])
            _, previos = cadena.revisar(self.c, raiz)
            with (raiz / self.c["guion"]).open("a", encoding="utf-8") as f:
                f.write("\nOtra frase.\n")
            with (raiz / self.c["corpus"][0]["archivos"][0]["ruta"]).open("a", encoding="utf-8") as f:
                f.write("\n")
            errores, avisos = cadena.revisar(self.c, raiz)
            self.assertEqual((len(errores), len(avisos)), (1, len(previos) + 1))
            self.assertIn("cambió sin registrarse", errores[0])
            self.assertTrue(any("elements-by-episode.csv" in a for a in avisos))
            ruta = raiz / "cadena.json"
            cadena.sellar(ruta, self.c, "prueba", raiz)
            nueva = json.loads(ruta.read_text(encoding="utf-8"))
            self.assertEqual(cadena.revisar(nueva, raiz), ([], []))
            self.assertEqual(nueva["historial"][-1]["motivo"], "prueba")

    def test_fuente_fuera_del_corpus_y_paso_sin_origen(self):
        roto = copy.deepcopy(self.c)
        next(x for x in roto["corpus"] if x["id"] == "web")["paginas"].pop()
        roto["pasos"][0]["entra"].append("nadie")
        errores, _ = cadena.revisar(roto)
        self.assertEqual(len(errores), 2)
        self.assertTrue(any("no está en el corpus" in e for e in errores))
        self.assertTrue(any("«nadie»" in e for e in errores))


if __name__ == "__main__":
    unittest.main()
