"""T09: de escenas con intención a momentos, con reglas fijas, motivos, densidad, evidencia y recursos."""
import contextlib
import copy
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RAIZ), str(RAIZ / "tests")]

from montaje import intencion as I  # noqa: E402
from montaje.armar import Armador  # noqa: E402
from montaje.plan import Momento, revisar  # noqa: E402

EJEMPLO = RAIZ / "montaje" / "ejemplos" / "escenas.json"
CLAIMS = {"c1": {"texto": "dato", "estado": "aprobado"}, "c2": {"texto": "otro", "estado": "aprobado"},
          "p": {"texto": "en revisión", "estado": "pendiente"}}


def doc(*escenas, **extra):
    d = {"contrato": "escenas/0", "revision": "r1", "video": "corte.mp4", "claims": copy.deepcopy(CLAIMS),
         "escenas": list(escenas)}
    d.update(extra)
    return d


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def traducir(self, d):
        return I.traducir(d, self.tmp, self.tmp / "salida")

    def resumen(self, d):
        momentos, t = self.traducir(d)
        return momentos, t, t.resumen()


class TestReglas(Base):
    def test_ejemplo_determinista_y_compatible(self):
        d = json.loads(EJEMPLO.read_text(encoding="utf-8"))
        salidas = []
        for _ in range(2):
            momentos, t = I.traducir(copy.deepcopy(d), EJEMPLO.parent, self.tmp)
            self.assertIsNotNone(momentos, t.bloqueos)
            salidas.append(json.dumps([momentos, t.decisiones], ensure_ascii=False, sort_keys=True))
        self.assertEqual(salidas[0], salidas[1])
        self.assertEqual(d, json.loads(EJEMPLO.read_text(encoding="utf-8")))   # la entrada no se toca
        # cada elección tiene motivo y regla; todas las escenas quedan resueltas
        self.assertTrue(all(x["motivo"] and x["regla"] for x in t.decisiones))
        self.assertEqual(set(t.resumen()), {e["id"] for e in d["escenas"]})
        # el resultado lo lee armar y el plan no tiene choques
        plan = Armador(momentos, []).armar()
        ms = [Momento(k, x, 600) for k, x in enumerate(plan["momentos"])]
        self.assertFalse([m for n, m in revisar(ms, None, False) if n == "choca"])
        recetas = [m["receta"] for m in plan["momentos"]]
        for r in ("cortes.cold_open", "graficos.barras", "texto.definicion_tarjeta", "texto.frase_destacada",
                  "transiciones.fundido_negro"):
            self.assertIn(r, recetas)
        self.assertEqual(plan["marca"], "senal")

    def test_densidad_y_prioridad(self):
        d = doc({"id": "sec", "intencion": "seccion", "inicio": 112, "titulo": "PARTE 2"},
                {"id": "a", "intencion": "cifra", "inicio": 100, "valor": 3, "claims": ["c1"],
                 "grafico": {"tipo": "barras", "tabla": [["x", "y"], ["a", "1"], ["b", "2"]]}},
                {"id": "b", "intencion": "cifra", "inicio": 108, "valor": 9, "claims": ["c1"],
                 "grafico": {"tipo": "barras", "tabla": [["x", "y"], ["a", "5"], ["b", "2"]]}},
                {"id": "r", "intencion": "revelacion", "inicio": 101, "frase": "Esto lo cambia todo", "claims": ["c2"]},
                {"id": "q", "intencion": "cita", "inicio": 130, "texto": "Algo que dijo alguien", "claims": ["c2"]})
        momentos, t, res = self.resumen(d)
        self.assertIsNotNone(momentos, t.bloqueos)
        self.assertEqual(res["sec"], "seccion")
        self.assertEqual(res["a"], "grafico")
        self.assertEqual(res["b"], "dato (simplificada)")        # el gráfico pisaba el título: queda el contador
        self.assertTrue(res["r"].startswith("omitida: se pisa con a"))   # la cifra tiene prioridad
        self.assertTrue(res["q"].startswith("omitida: queda a"))  # dos fondos a menos de 20 s
        tipos = [m["tipo"] for m in momentos["momentos"]]
        self.assertEqual(tipos, ["grafico", "dato", "seccion"])

    def test_texto_repetido(self):
        d = doc({"id": "r", "intencion": "revelacion", "inicio": 100, "frase": "La mediana no se deja *engañar*",
                 "claims": ["c1"]},
                {"id": "c", "intencion": "cierre", "inicio": 580, "frase": "La mediana NO se deja engañar."})
        momentos, t, res = self.resumen(d)
        cierre = [m for m in momentos["momentos"] if m["tipo"] == "cierre"][0]
        self.assertNotIn("frase", cierre)
        self.assertTrue(any(x["escena"] == "c" and x["decision"] == "omitir" and "ya sale en r" in x["motivo"]
                            for x in t.decisiones))

    def test_evidencia_bloquea(self):
        casos = {"sin claim": {"id": "x", "intencion": "cifra", "inicio": 10, "valor": 3},
                 "pendiente": {"id": "x", "intencion": "revelacion", "inicio": 10, "frase": "Hola", "claims": ["p"]},
                 "huérfano": {"id": "x", "intencion": "cita", "inicio": 10, "texto": "t", "claims": ["nadie"]},
                 "estimado": {"id": "x", "intencion": "definicion", "tiempos": {"estimado": [10, 15]},
                              "termino": "a", "definicion": "b"}}
        for nombre, e in casos.items():
            with self.subTest(nombre):
                momentos, t = self.traducir(doc(e))
                self.assertIsNone(momentos)
                self.assertTrue(t.bloqueos)
        # con tiempos del primer corte y claim aprobado, pasa
        momentos, t = self.traducir(doc({"id": "x", "intencion": "cifra", "tiempos": {"primer_corte": [10, None]},
                                         "valor": 3, "claims": ["c1"]}))
        self.assertIsNotNone(momentos, t.bloqueos)
        self.assertEqual(momentos["momentos"][0]["inicio"], 10)

    def test_recursos(self):
        (self.tmp / "foto.jpg").write_bytes(b"foto")
        (self.tmp / "otra.png").write_bytes(b"otra")
        bien = hashlib.sha256(b"foto").hexdigest()
        recursos = {"ok": {"ruta": "foto.jpg", "permiso": "autorizado", "sha256": bien},
                    "dudoso": {"ruta": "foto.jpg", "permiso": "incierto", "alternativa": "alt"},
                    "alt": {"ruta": "otra.png", "permiso": "propio"},
                    "cambiado": {"ruta": "foto.jpg", "permiso": "autorizado", "sha256": "0" * 64},
                    "falta_opcional": {"ruta": "no.jpg", "permiso": "autorizado", "opcional": True},
                    "falta": {"ruta": "no.jpg", "permiso": "autorizado"},
                    "web": {"ruta": "https://ejemplo.org/x.jpg", "permiso": "autorizado"}}

        def definicion(ref):
            return doc({"id": "d", "intencion": "definicion", "inicio": 30, "termino": "Moda",
                        "definicion": "El valor que más se repite", "recursos": [ref]}, recursos=recursos)
        m, t = self.traducir(definicion("ok"))
        self.assertTrue(m["momentos"][0]["imagen"].endswith("foto.jpg"))
        m, t = self.traducir(definicion("dudoso"))
        self.assertTrue(m["momentos"][0]["imagen"].endswith("otra.png"))
        self.assertIn("alternativa", " ".join(x["motivo"] for x in t.decisiones))
        m, t = self.traducir(definicion("falta_opcional"))
        self.assertNotIn("imagen", m["momentos"][0])
        self.assertEqual(t.resumen()["d"], "concepto (simplificada)")
        for ref in ("cambiado", "falta", "web"):
            with self.subTest(ref):
                m, t = self.traducir(definicion(ref))
                self.assertIsNone(m)
        m, t = self.traducir(definicion("inexistente"))
        self.assertIsNone(m)

    def test_marca_senal(self):
        self.assertTrue(I.es_verde("#2e8b57") and I.es_verde("verde") and I.es_verde("#00ff00"))
        self.assertFalse(I.es_verde("#fdaa3e") or I.es_verde("#050d0a") or I.es_verde("#ffffff"))
        d = doc({"id": "g", "intencion": "cifra", "inicio": 20, "claims": ["c1"],
                 "grafico": {"tipo": "linea", "tabla": [["mes", "v"], ["1", "2"], ["2", "3"]], "acento": "#22aa44"}})
        m, t = self.traducir(d)
        self.assertNotIn("acento", m["momentos"][0]["args"])
        self.assertEqual(m["marca"], "senal")

    def test_cli_bloqueado_no_escribe(self):
        ruta = self.tmp / "escenas.json"
        ruta.write_text(json.dumps(doc({"id": "x", "intencion": "cifra", "inicio": 10, "valor": 3})), encoding="utf-8")
        salida = self.tmp / "m.json"
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit):
            I.main([str(ruta), "-o", str(salida)])
        self.assertFalse(salida.exists())
        inf = json.loads((self.tmp / "m.decisiones.json").read_text(encoding="utf-8"))
        self.assertFalse(inf["ok"])
        self.assertEqual(inf["costo"]["llamadas_a_modelos"], 0)

    def test_momentos_anteriores_siguen_igual(self):
        """Compatibilidad: el momentos.json de ejemplo de armar da el mismo plan que antes de T09."""
        ej = json.loads((RAIZ / "montaje" / "ejemplos" / "momentos.json").read_text(encoding="utf-8"))
        plan = Armador(ej, None).armar()
        recetas = [m["receta"] for m in plan["momentos"]]
        self.assertEqual(recetas.count("texto.definicion_tarjeta"), 1)
        self.assertIn("texto.explicador_lateral", recetas)
        self.assertNotIn("graficos.barras", recetas)


if __name__ == "__main__":
    unittest.main()
