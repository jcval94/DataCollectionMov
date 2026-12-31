"""El GO comprueba estructura. Las lecturas editoriales están en BITACORA_HILO.md."""

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PAQ = Path(__file__).resolve().parents[1] / "packages/guion"
EJ = PAQ / "ejemplos/youtube"
spec = importlib.util.spec_from_file_location("fichas_hilo", PAQ / "fichas.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
G = F.G


class Hilo(unittest.TestCase):
    def setUp(self):
        self.g = G.leer(EJ / "ejemplo_video.md")
        self.p = json.loads((EJ / "hilo.json").read_text("utf8"))

    def errores(self):
        return G.revisar(self.g, plan=self.p)["bloqueos"]

    def test_otro_tema_recupera_luz_verde_antes_del_cta(self):
        self.assertEqual([], self.errores())
        self.g.escenas[-1].texto = "Mañana habrá descuentos."
        self.assertIn("extremos", " ".join(self.errores()))

    def test_cierre_desconectado_bien_formado_exige_lectura(self):
        self.p["cierre"]["ultima"] = self.g.escenas[-1].texto = "Mañana habrá descuentos."
        self.assertEqual([], self.errores())  # Rechazo editorial, no deducible del sufijo.

    def test_y_entonces_y_conector_suelto(self):
        t = self.p["transiciones"][0]
        t["literal"] = "Pasaron las pruebas Y ENTONCES hicimos una gráfica."
        self.assertIn("Y ENTONCES", " ".join(self.errores()))
        t["literal"] = "PERO"
        self.assertIn("literal", " ".join(self.errores()))

    def test_conector_artificial_no_es_prueba_de_causa(self):
        t = self.p["transiciones"][0]
        t.update(resultado="Hay diez palomas verdes", conector="POR_LO_TANTO", accion="sube el precio del café")
        t["literal"] = G.hilo.puente(t)
        self.assertEqual([], self.errores())
        self.assertIn("Lectura pendiente", " ".join(G.revisar(self.g, plan=self.p)["avisos"]))

    def test_resultado_adverso_y_limite_honesto(self):
        q = self.p["preguntas"][0]
        q.update(estado="abierta", respuesta="El modelo falló. No sabemos si generaliza.")
        self.p["hook"]["pago"] = q["respuesta"]
        self.p["cierre"]["respuesta"] = q["respuesta"]
        self.assertIn("justificacion", " ".join(self.errores()))
        q["justificacion"] = "Solo hay diez casos. La evidencia contradice el éxito universal."
        self.assertEqual([], self.errores())

    def test_integridad(self):
        for cambio in (
            lambda p: p["transiciones"].pop(),
            lambda p: p["transiciones"].reverse(),
            lambda p: p["transiciones"][0].update(solo_editorial="false"),
            lambda p: p["transiciones"][0].update(evidencia=[]),
            lambda p: p["hook"].update(evidencia=["fantasma"]),
            lambda p: p["preguntas"][0].update(estado="olvidada"),
            lambda p: p["preguntas"][1].update(resuelve="s1"),
            lambda p: p["preguntas"][1].update(id="lunes"),
            lambda p: p["preguntas"][0]["parciales"][0].update(escena="x"),
            lambda p: p["unidades"][1].update(grafica="tres"),
            lambda p: p["unidades"].pop(),
            lambda p: p["cierre"].update(primera="¿Qué?"),
            lambda p: p.update(principal="otra"),
        ):
            with self.subTest(cambio=cambio):
                self.setUp()
                cambio(self.p)
                self.assertTrue(self.errores())

    def test_sin_nombre_humor_y_reloj(self):
        g = self.g
        g.escenas[0].texto = "Excelentísimo jurado, que pase la tostadora. " + "Se quemó el pan. " * 43
        g.meta["estilo"] = "partes"
        avisos = " ".join(G.revisar(g)["avisos"])
        self.assertNotIn("nadie con nombre", avisos)
        self.assertNotIn("introducción dura", avisos)
        del g.meta["estilo"]
        self.assertIn("introducción dura", " ".join(G.revisar(g)["avisos"]))
        g.meta["formato"] = "short"
        self.assertIn("2 a 3 s", " ".join(G.revisar(g)["avisos"]))
        r = G.prompt(g.escenas[0].texto, "revisar")
        self.assertIn("chistes", r["sistema"])
        self.assertIn("tostadora", r["usuario"])

    def test_plantilla_y_prompt(self):
        r = G.prompt("Prueba", "apertura")
        self.assertIn("cinco ganchos numerados", r["usuario"])
        self.assertIn("R2-03", r["sistema"])
        self.assertIn("POR LO TANTO", r["sistema"])
        self.assertNotIn("Alguien en problemas", G.plantilla("video"))
        self.g.meta["hilo"] = "1"
        self.assertIn("--hilo", " ".join(G.revisar(self.g)["bloqueos"]))

    def test_plan_y_ficha_comparten_mapa_y_reservas(self):
        plan = F.leer_plan(PAQ / "ejemplos/mano-caliente/plan.json")
        plan["hilo"] = self.p
        plan["encabezado"]["pregunta"] = self.g.meta["pregunta"]
        plan["afirmaciones"] = {k: dict(texto="ejemplo", fuente="ficticia", limites="simulado")
                                for k in self.g.claims}
        plan["escenas"] = [dict(vars(e), haz="Desarrolla la escena", movimiento="gesto",
                                palabras=50, hechos=[]) for e in self.g.escenas]
        self.assertEqual(F.validar(plan), [])
        ficha = F.ficha(plan, "s2", {})
        self.assertIn(self.p["transiciones"][0]["literal"], ficha)
        plan["escenas"][1]["no_digas"] = ["revisión humana"]
        self.assertIn("prohíbe", " ".join(F.validar(plan)))

    def test_montaje_con_funcion_y_pregunta_previa(self):
        self.p["unidades"][1].update(tipo="demostracion", funcion="Leer el registro")
        self.p["transiciones"].pop(1)
        self.p["transiciones"][0]["a"] = "lectura"
        self.assertEqual(self.errores(), [])
        del self.p["unidades"][1]["funcion"]
        self.assertIn("funcion", " ".join(self.errores()))

    def test_ficha_sin_revelar_desenlace(self):
        plan = F.leer_plan(PAQ / "ejemplos/mano-caliente/plan.json")
        plan["hilo"] = self.p
        self.assertTrue(F.validar(plan))  # Las preguntas no son intercambiables.
        ficha = F.ficha(plan, "s1", {})
        self.assertIn(self.p["hook"]["primera"], ficha)
        self.assertNotIn(self.p["cierre"]["ultima"], ficha)

    def test_ciega_registro_literal_inmutable(self):
        ronda = dict(tema="bicis", voz="una", duracion="10 s", opciones=[
            dict(id=f"H{i}", texto=f"¿Dónde está la bici {i}?", mecanismo=f"privado{i}") for i in range(5)])
        notas = dict(ronda_sha256=G.hilo.huella(ronda), fuente="sintético",
                     votos=[dict(numero=i, valor=i, motivo="¡Tal cual!") for i in range(1, 6)])
        with tempfile.TemporaryDirectory() as tmp:
            r, v, salida = [Path(tmp) / x for x in ("r.json", "v.json", "recibo.json")]
            r.write_text(json.dumps(ronda), encoding="utf8")
            v.write_text(json.dumps(notas), encoding="utf8")
            cmd = [sys.executable, "-X", "utf8", PAQ / "skill/scripts/guion.py", "ciega", r]
            vista = subprocess.check_output(cmd, stderr=subprocess.PIPE).decode()
            self.assertNotIn("privado", vista)
            self.assertIn("5. ¿Dónde", vista)
            cmd += ["--votos", v, "--registro", salida]
            subprocess.check_output(cmd)
            self.assertEqual(json.loads(salida.read_text("utf8"))["decisiones_editoriales"][0]["motivo"], "¡Tal cual!")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        ronda["opciones"].reverse()
        with self.assertRaises(ValueError):
            G.hilo.votos(ronda, notas)
