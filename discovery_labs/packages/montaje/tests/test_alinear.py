"""T14: alinear las anclas del guion con las palabras del primer corte (acentos, cifras, improvisación, repeticiones,
omisiones, retomas, gancho) y medir la desviación sobre tiempos conocidos."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RAIZ), str(RAIZ / "tests")]

from montaje import alinear as AL  # noqa: E402
import medir_alineacion as MA  # noqa: E402

EJEMPLOS = RAIZ / "montaje" / "ejemplos"


def dicho(texto: str, inicio: float = 1.0, paso: float = 0.4) -> list[dict]:
    """Palabras con tiempos regulares: la palabra k empieza en inicio + k * paso."""
    return [{"palabra": w, "inicio": round(inicio + k * paso, 3), "fin": round(inicio + k * paso + 0.3, 3)}
            for k, w in enumerate(texto.split())]


def inicio_de(palabras, k):
    return palabras[k]["inicio"]


def alinear(escenas, palabras, **doc):
    d = {"contrato": "escenas/0", "escenas": escenas, **doc}
    al = AL.Alineador(d, palabras)
    salida, informe = al.alinear()
    return salida, {i["id"]: i for i in informe}, al


class TestNormalizar(unittest.TestCase):
    def test_acentos_y_puntuacion(self):
        self.assertEqual(AL.tokens("¿Qué pasó, José?"), ["que", "paso", "jose"])

    def test_cifras_en_una_sola_forma(self):
        for texto, esperado in [("73 %", ["73", "%"]), ("73%", ["73", "%"]),
                                ("setenta y tres por ciento", ["73", "%"]), ("2.400", ["2400"]),
                                ("2,400", ["2400"]), ("dos mil cuatrocientos", ["2400"]),
                                ("mil novecientos ochenta y tres", ["1983"]), ("3,5", ["3.5"]),
                                ("tres coma cinco", ["3.5"]), ("trescientos ochenta y uno", ["381"]),
                                ("un millón", ["1000000"])]:
            with self.subTest(texto=texto):
                self.assertEqual(AL.tokens(texto), esperado)

    def test_un_articulo_no_es_cifra(self):
        self.assertEqual(AL.tokens("un solo pedido"), ["un", "solo", "pedido"])

    def test_cifra_partida_en_varias_palabras_conserva_su_origen(self):
        t = AL.tokens_con_origen("El setenta y tres por ciento".split())
        self.assertEqual(t, [("el", 0, 0), ("73", 1, 3), ("%", 4, 5)])


class TestAlinear(unittest.TestCase):
    def test_acentos_y_numeros_en_palabras(self):
        p = dicho("hola a todos el setenta y tres por ciento de los pedidos queda abajo")
        _, inf, _ = alinear([{"id": "a", "intencion": "cifra", "claims": ["c"],
                              "ancla": "El 73 % de los pedidos queda abajo"}], p)
        self.assertEqual(inf["a"]["estado"], "alineada")
        self.assertEqual(inf["a"]["confianza"], 1.0)
        self.assertEqual(inf["a"]["ancla"], [inicio_de(p, 3), p[-1]["fin"]])

    def test_improvisacion_dentro_del_ancla(self):
        p = dicho("imagina no sé una taquería que vende tacos todos los días")
        _, inf, _ = alinear([{"id": "a", "intencion": "explicacion",
                              "ancla": "Imagina una taquería que vende tacos todos los días"}], p)
        self.assertEqual(inf["a"]["estado"], "alineada")
        self.assertEqual(inf["a"]["dichas_de_mas"], ["no", "se"])
        self.assertEqual(inf["a"]["primer_corte"][0], inicio_de(p, 0))
        self.assertGreater(inf["a"]["confianza"], 0.8)

    def test_frase_repetida_se_resuelve_por_el_orden(self):
        # «y qué pasó después» se dice dos veces; la escena e3 viene después de e2, así que es la segunda
        p = dicho("primero el problema y qué pasó después nadie sabía luego la solución llegó y qué pasó después "
                  "todo cambió")
        _, inf, _ = alinear([{"id": "e1", "intencion": "seccion", "ancla": "primero el problema"},
                             {"id": "e2", "intencion": "seccion", "ancla": "luego la solución llegó"},
                             {"id": "e3", "intencion": "seccion", "ancla": "¿Y qué pasó después?"}], p)
        self.assertEqual(inf["e3"]["estado"], "alineada")
        self.assertEqual(inf["e3"]["primer_corte"][0], inicio_de(p, 13))
        self.assertEqual(inf["e1"]["primer_corte"], [inicio_de(p, 0), inicio_de(p, 9)])

    def test_ambigua_critica_queda_para_revisar(self):
        relleno = " ".join(["bla"] * 60)
        p = dicho(f"un solo pedido mueve el promedio {relleno} un solo pedido mueve el promedio")
        salida, inf, _ = alinear([{"id": "r", "intencion": "revelacion", "claims": ["c"],
                                   "ancla": "Un solo pedido mueve el promedio"}], p)
        self.assertEqual(inf["r"]["estado"], "revisar")
        self.assertIn("ambigua", inf["r"]["motivo"])
        self.assertEqual(len(inf["r"]["candidatos"]), 2)
        self.assertNotIn("primer_corte", salida["escenas"][0].get("tiempos", {}))

    def test_ambigua_no_critica_se_alinea_con_aviso(self):
        relleno = " ".join(["bla"] * 60)
        p = dicho(f"empecemos por el problema {relleno} empecemos por el problema")
        salida, inf, _ = alinear([{"id": "s", "intencion": "seccion", "ancla": "Empecemos por el problema"}], p)
        self.assertEqual(inf["s"]["estado"], "ambigua")
        self.assertLess(inf["s"]["confianza"], 1.0)
        self.assertIn("primer_corte", salida["escenas"][0]["tiempos"])

    def test_ancla_en_resuelve_a_mano(self):
        relleno = " ".join(["bla"] * 60)
        p = dicho(f"un solo pedido mueve el promedio {relleno} un solo pedido mueve el promedio")
        segunda = inicio_de(p, 66)
        _, inf, _ = alinear([{"id": "r", "intencion": "revelacion", "claims": ["c"], "ancla_en": segunda - 0.5,
                              "ancla": "Un solo pedido mueve el promedio"}], p)
        self.assertEqual(inf["r"]["estado"], "resuelta")
        self.assertEqual(inf["r"]["primer_corte"][0], segunda)

    def test_omision_de_una_cifra(self):
        p = dicho("el pedido grande fue de pesos muchísimo más")
        _, inf, _ = alinear([{"id": "c", "intencion": "cifra", "claims": ["c"],
                              "ancla": "El pedido grande fue de 2,400 pesos"}], p)
        self.assertEqual(inf["c"]["estado"], "revisar")
        self.assertIn("se omitió la cifra 2400", inf["c"]["motivo"])
        self.assertEqual(inf["c"]["omisiones"], ["2400"])

    def test_cifra_dicha_distinta(self):
        p = dicho("el pedido grande fue de dos mil trescientos pesos")
        _, inf, _ = alinear([{"id": "c", "intencion": "cifra", "claims": ["c"],
                              "ancla": "El pedido grande fue de 2,400 pesos"}], p)
        self.assertEqual(inf["c"]["estado"], "revisar")
        self.assertEqual(inf["c"]["cifras_distintas"], [{"guion": "2400", "dicho": "2300"}])

    def test_omision_de_palabra_no_critica_solo_se_anota(self):
        p = dicho("a ese valor de en medio se llama mediana")
        _, inf, _ = alinear([{"id": "d", "intencion": "definicion",
                              "ancla": "A ese valor de en medio se le llama mediana"}], p)
        self.assertEqual(inf["d"]["estado"], "alineada")
        self.assertEqual(inf["d"]["omisiones"], ["le"])

    def test_retoma_usa_la_ultima(self):
        p = dicho("un solo pedido mueve el promedio un solo pedido mueve el promedio uno solo")
        _, inf, _ = alinear([{"id": "r", "intencion": "revelacion", "claims": ["c"],
                              "ancla": "Un solo pedido mueve el promedio"}], p)
        self.assertEqual(inf["r"]["estado"], "alineada")
        self.assertTrue(inf["r"]["retoma"])
        self.assertEqual(inf["r"]["primer_corte"][0], inicio_de(p, 6))

    def test_ancla_que_no_se_dijo(self):
        p = dicho("hablamos de otra cosa completamente distinta")
        _, inf, _ = alinear([{"id": "x", "intencion": "seccion", "ancla": "La mediana no se deja engañar"}], p)
        self.assertEqual(inf["x"]["estado"], "no_encontrada")

    def test_inicio_manual_no_se_toca(self):
        p = dicho("empecemos por el problema")
        salida, inf, _ = alinear([{"id": "s", "intencion": "seccion", "inicio": 12.0,
                                   "ancla": "Empecemos por el problema"}], p)
        self.assertEqual(inf["s"]["estado"], "manual")
        self.assertEqual(salida["escenas"][0]["inicio"], 12.0)
        self.assertNotIn("tiempos", salida["escenas"][0])

    def test_gancho_y_primer_corte_son_distintos(self):
        p = dicho("empecemos por el problema bla bla bla un solo pedido mueve el promedio y ya")
        salida, inf, al = alinear([{"id": "ap", "intencion": "apertura", "gancho_ancla": "un solo pedido mueve el promedio"},
                                   {"id": "s", "intencion": "seccion", "ancla": "Empecemos por el problema"},
                                   {"id": "r", "intencion": "revelacion", "claims": ["c"],
                                    "ancla": "Un solo pedido mueve el promedio"}], p)
        gancho = salida["escenas"][0]["gancho"]
        self.assertEqual(gancho, [inicio_de(p, 7), p[12]["fin"]])
        dur = round(gancho[1] - gancho[0], 3)
        # la escena se alinea donde se dijo en el primer corte; en el montaje se corre lo que dura el gancho
        self.assertEqual(inf["r"]["primer_corte"][0], inicio_de(p, 7))
        self.assertAlmostEqual(inf["r"]["montaje"][0], inicio_de(p, 7) + dur, places=3)
        self.assertEqual(inf["r"]["en_gancho"], 0.0)
        self.assertAlmostEqual(inf["s"]["montaje"][0], inicio_de(p, 0) + dur, places=3)
        self.assertTrue(any("dentro del gancho" in a for a in al.avisos))

    def test_intervalo_llega_hasta_la_siguiente_escena_o_ancla_fin(self):
        p = dicho("uno dos tres empecemos por el problema bla bla fin del problema bla luego la solución")
        _, inf, _ = alinear([{"id": "a", "intencion": "seccion", "ancla": "empecemos por el problema",
                              "ancla_fin": "fin del problema"},
                             {"id": "b", "intencion": "seccion", "ancla": "luego la solución"}], p)
        self.assertEqual(inf["a"]["primer_corte"], [inicio_de(p, 3), p[11]["fin"]])
        self.assertEqual(inf["b"]["primer_corte"], [inicio_de(p, 13), p[-1]["fin"]])

    def test_ids_repetidos(self):
        with self.assertRaises(ValueError):
            alinear([{"id": "a", "ancla": "x"}, {"id": "a", "ancla": "y"}], dicho("x y"))


class TestMedicion(unittest.TestCase):
    def test_desviacion_bajo_el_objetivo(self):
        m = MA.medir(semillas=10, sigma=0.04)
        self.assertLess(m["mediana_ms"], 150)
        self.assertLess(m["p95_ms"], 150)
        # la cifra omitida (e10) siempre queda para revisar; nada más
        self.assertEqual(set(m["revisar"]), {"e10"})

    def test_sin_error_de_borde_es_exacta(self):
        self.assertEqual(MA.medir(semillas=3, sigma=0.0)["maxima_ms"], 0.0)

    def test_ejemplo_versionado_coincide_con_el_generador(self):
        guion, palabras, conocidos = MA.escenario(1, 0.04)
        self.assertEqual(json.loads((EJEMPLOS / "guion_anclas.json").read_text(encoding="utf-8")), guion)
        self.assertEqual(json.loads((EJEMPLOS / "primer_corte.palabras.json").read_text(encoding="utf-8")), palabras)
        self.assertEqual(json.loads((EJEMPLOS / "guion_anclas.conocidos.json").read_text(encoding="utf-8")),
                         conocidos)


class TestDelGuionAlPlan(unittest.TestCase):
    def test_alinear_y_luego_intencion(self):
        from montaje import intencion as I
        with tempfile.TemporaryDirectory() as d:
            escenas = Path(d) / "escenas.json"
            with contextlib.redirect_stdout(io.StringIO()):
                AL.main([str(EJEMPLOS / "guion_anclas.json"), str(EJEMPLOS / "primer_corte.palabras.json"),
                         "-o", str(escenas)])
            doc = json.loads(escenas.read_text(encoding="utf-8"))
            # e10 (cifra omitida) bloquea con el motivo de la alineación
            momentos, t = I.traducir(doc, escenas.parent, Path(d))
            self.assertIsNone(momentos)
            self.assertTrue(any(b.startswith("e10") and "se omitió la cifra 2400" in b for b in t.bloqueos),
                            t.bloqueos)
            # JC decide dónde va e10: con eso el guion pasa a momentos con los tiempos alineados
            e10 = next(e for e in doc["escenas"] if e["id"] == "e10")
            e10["inicio"] = 79.0
            doc["duracion_video"] = 83.0
            momentos, t = I.traducir(doc, escenas.parent, Path(d))
            self.assertIsNotNone(momentos, t.bloqueos)
            e3 = next(e for e in doc["escenas"] if e["id"] == "e3")
            usados = [m for m in momentos["momentos"] if m["tipo"] == "dato" and m.get("inicio") == e3["tiempos"]["primer_corte"][0]]
            self.assertTrue(usados, "el dato de e3 usa el segundo alineado")


class TestCLI(unittest.TestCase):
    def test_cli_escribe_escenas_e_informe(self):
        with tempfile.TemporaryDirectory() as d:
            salida = Path(d) / "escenas.json"
            with contextlib.redirect_stdout(io.StringIO()) as out:
                AL.main([str(EJEMPLOS / "guion_anclas.json"), str(EJEMPLOS / "primer_corte.palabras.json"),
                         "-o", str(salida), "--conocidos", str(EJEMPLOS / "guion_anclas.conocidos.json")])
            doc = json.loads(salida.read_text(encoding="utf-8"))
            det = json.loads((Path(d) / "escenas.alineacion.json").read_text(encoding="utf-8"))
            self.assertEqual(det["costo"], {"llamadas_a_modelos": 0, "retranscripcion": False})
            self.assertLess(det["desviacion"]["mediana_ms"], 150)
            self.assertEqual(det["resumen"], {"alineada": 10, "revisar": 1})
            e3 = next(e for e in doc["escenas"] if e["id"] == "e3")
            self.assertEqual(len(e3["tiempos"]["primer_corte"]), 2)
            self.assertIn("Hay escenas para revisar", out.getvalue())

    def test_no_acepta_tiempos_del_original(self):
        with tempfile.TemporaryDirectory() as d:
            mal = Path(d) / "cortes.json"
            mal.write_text(json.dumps({"segmentos": [], "conservar": []}), encoding="utf-8")
            with self.assertRaises(ValueError):
                AL.main([str(EJEMPLOS / "guion_anclas.json"), str(mal), "-o", str(Path(d) / "x.json")])


if __name__ == "__main__":
    unittest.main()
