"""Fichas por escena: el plan se valida, la referencia pasa y cada fallo típico recibe su corrección."""
import copy
import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path

PAQUETE = Path(__file__).resolve().parents[1] / "packages/guion"
spec = importlib.util.spec_from_file_location("fichas", PAQUETE / "fichas.py")
fichas = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fichas)
EJEMPLO = PAQUETE / "ejemplos/mano-caliente"


class Fichas(unittest.TestCase):
    def setUp(self):
        self.plan = fichas.leer_plan(EJEMPLO / "plan.json")
        self.textos = fichas.leer_textos(self.plan, EJEMPLO / "referencia")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.carpeta = Path(tmp.name)

    def corregir(self, ident, texto):
        return " ".join(fichas.revisar_escena(self.plan, ident, {**self.textos, ident: texto}))

    def test_la_referencia_pasa_completa(self):
        self.assertEqual(fichas.validar(self.plan), [])
        for ident in self.textos:
            if not ident.startswith("parte"):
                self.assertEqual(fichas.revisar_escena(self.plan, ident, self.textos), [], ident)
        self.assertEqual(fichas.revisar_guion(self.plan, self.textos)["bloqueos"], [])

    def test_cantidades(self):
        for texto, esperado in {"mil novecientos ochenta y cinco": {1985}, "cincuenta punto veinticuatro por ciento": {50.24},
                                "más de uno. Noventa y tres": {1, 93}, "100,000 tiros": {100000}, "dos mil quince": {2015},
                                "trescientos sesenta y uno": {361}}.items():
            self.assertEqual(fichas.numeros(texto), esperado, texto)

    def test_cada_fallo_tiene_su_correccion(self):
        bueno = self.textos["cornell"]
        self.assertIn("Quita", self.corregir("cornell", bueno * 2))
        self.assertIn("mínimo", self.corregir("cornell", "Muy corto. ¿Comparado con qué?"))
        self.assertIn("67", self.corregir("cornell", bueno.replace("49 de cada", "67 de cada")))
        self.assertIn("Kahneman", self.corregir("cornell", bueno.replace("Yo también", "El profesor Kahneman y yo también")))
        self.assertIn("arruina la sorpresa", self.corregir("cornell", bueno.replace("Yo también", "Había un error. Yo también")))
        self.assertIn("pendiente", self.corregir("cornell", bueno.rsplit("Aunque hay", 1)[0] + "Fin de la historia. Nada más que decir."))
        self.assertIn("tal cual", self.corregir("volados", self.textos["volados"].replace("Cinco de cada doce", "Menos")))
        self.assertIn("Copiaste el ejemplo", self.corregir("s1", self.textos["s1"] + " Guárdate ese gesto, porque vamos a regresar por él."))
        self.assertIn("voseo", self.corregir("cornell", bueno.replace("Yo también les creí", "Mirá, vos también les creíste")))
        self.assertIn("acotaciones", self.corregir("cornell", "# Escena\n" + bueno))

    def test_el_ciclo_pide_corrige_y_se_detiene(self):
        estado, texto = fichas.siguiente(self.plan, self.carpeta)
        self.assertEqual(estado, "escribir")
        self.assertLess(len(texto.split()), 600)
        estados = []
        for n in range(3):
            (self.carpeta / "s1.txt").write_text(f"Versión {n} demasiado corta.", encoding="utf-8")
            estados += [fichas.siguiente(self.plan, self.carpeta)[0]]
            fichas.siguiente(self.plan, self.carpeta)  # repetir sin cambiar no gasta otro intento
        self.assertEqual(estados, ["corregir", "corregir", "ayuda"])
        for f in (EJEMPLO / "referencia").glob("*.txt"):
            shutil.copy(f, self.carpeta)
        self.assertEqual(fichas.siguiente(self.plan, self.carpeta)[0], "listo")

    def test_el_guion_completo_devuelve_el_cierre_a_quien_escribe(self):
        for f in (EJEMPLO / "referencia").glob("*.txt"):
            shutil.copy(f, self.carpeta)
        cierre = self.textos["cierre"].split("Al final, yo creo", 1)[1]
        (self.carpeta / "cierre.txt").write_text("Auerbach siguió con lo suyo y nosotros también. Ya sabemos algo más que "
                                                 "antes y eso basta por hoy. Al final, yo creo" + cierre, encoding="utf-8")
        estado, texto = fichas.siguiente(self.plan, self.carpeta)
        self.assertEqual(estado, "corregir")
        self.assertIn("usa las palabras de la pregunta", texto)

    def test_un_plan_flojo_no_deja_empezar(self):
        malo = copy.deepcopy(self.plan)
        escena = next(e for e in malo["escenas"] if e["id"] == "cornell")
        del escena["deja"]
        escena["hechos"][0]["claim"] = "c99"
        escena["no_digas"].append("Cornell")
        texto = " ".join(fichas.validar(malo))
        for parte in ("deja pendiente", "no tiene una afirmación", "prohíbe «Cornell»"):
            self.assertIn(parte, texto)


if __name__ == "__main__":
    unittest.main()
