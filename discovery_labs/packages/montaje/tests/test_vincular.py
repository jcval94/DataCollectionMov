"""T15: vincular el paquete de medios con las escenas alineadas (procedencia, permisos, alternativas, gráficos desde
datos, créditos). El montaje en video se prueba en harness-video."""
import contextlib
import copy
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RAIZ), str(RAIZ / "tests")]

from montaje import vincular as V  # noqa: E402
from montaje import intencion as I  # noqa: E402

EJ = RAIZ / "montaje" / "ejemplos" / "vincular"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.paq_dir = self.tmp / "paquete"
        shutil.copytree(EJ, self.paq_dir)
        self.paquete = json.loads((self.paq_dir / "paquete.json").read_text(encoding="utf-8"))
        self.escenas = json.loads((self.paq_dir / "escenas.json").read_text(encoding="utf-8"))
        self.salida = self.tmp / "salida"
        self.salida.mkdir()

    def vincular(self, escenas=None, paquete=None):
        v = V.Vinculador(copy.deepcopy(escenas or self.escenas), copy.deepcopy(paquete or self.paquete),
                         self.paq_dir.resolve(), self.salida.resolve())
        return v.vincular(), v

    def item(self, paquete, rid):
        return next(r for r in paquete["recursos"] if r["id"] == rid)


class TestReglas(Base):
    def test_ejemplo(self):
        doc, v = self.vincular()
        self.assertEqual(v.bloqueos, [])
        e3 = next(e for e in doc["escenas"] if e["id"] == "e3")
        self.assertEqual([i["recurso"] for i in e3["insertos"]], ["m1", "m3"])
        self.assertEqual([(i["inicio"], i["fin"]) for i in e3["insertos"]], [(14.3, 18.3), (18.3, 22.3)])
        # créditos: el de atribución obligatoria lleva autor, proveedor y licencia; sin repetidos
        self.assertIn("Imagen: Ana Ejemplo / Banco ficticio (CC BY 4.0)", doc["creditos"])
        self.assertEqual(len(doc["creditos"]), len(set(doc["creditos"])))
        # procedencia por intervalo, con el sha256 del archivo
        p = next(x for x in v.procedencia if x["recurso"] == "m3")
        self.assertEqual(p["intervalo"], [18.3, 22.3])
        self.assertEqual(p["sha256"], V.sha256(self.paq_dir / "medios" / "vertical_3x4.png"))
        self.assertEqual(p["audio"], "sin su audio")
        # las rutas quedan relativas a la salida (la carpeta se puede mover)
        self.assertFalse(Path(doc["recursos"]["m1"]["ruta"]).is_absolute())

    def test_grafico_desde_los_datos(self):
        doc, v = self.vincular()
        e2 = next(e for e in doc["escenas"] if e["id"] == "e2")
        self.assertEqual(e2["grafico"]["tabla"],
                         [["Pedido", "Pesos"], ["Típico", "180"], ["Promedio", "260"], ["El grande", "2400"]])
        self.assertNotIn("datos", e2["grafico"])

    def test_cifra_que_no_esta_en_los_datos(self):
        esc = copy.deepcopy(self.escenas)
        esc["escenas"][1]["valor"] = 2500
        doc, v = self.vincular(escenas=esc)
        self.assertIsNone(doc)
        self.assertIn("la cifra 2500 no está en los datos", v.bloqueos[0])

    def test_hash_distinto_bloquea_la_evidencia(self):
        (self.paq_dir / "datos" / "pedidos.csv").write_text("Pedido,Pesos\nTípico,180\nEl grande,2400\n",
                                                            encoding="utf-8")
        doc, v = self.vincular()
        self.assertIsNone(doc)
        self.assertIn("la evidencia «d1» no se puede usar: el archivo cambió", v.bloqueos[0])

    def test_sin_permiso_bloquea_la_evidencia(self):
        paq = copy.deepcopy(self.paquete)
        self.item(paq, "d1")["permiso"] = "incierto"
        doc, v = self.vincular(paquete=paq)
        self.assertIsNone(doc)
        self.assertIn("permiso «incierto»", v.bloqueos[0])

    def test_evidencia_sin_sha256_bloquea(self):
        paq = copy.deepcopy(self.paquete)
        del self.item(paq, "d1")["sha256"]
        doc, v = self.vincular(paquete=paq)
        self.assertIsNone(doc)
        self.assertIn("no trae su sha256", v.bloqueos[0])

    def test_alternativa_como_en_el_contrato(self):
        paq = copy.deepcopy(self.paquete)
        self.item(paq, "m1")["sha256"] = "0" * 64        # m1 cambió: es opcional y tiene alternativa
        doc, v = self.vincular(paquete=paq)
        e3 = next(e for e in doc["escenas"] if e["id"] == "e3")
        self.assertEqual(e3["insertos"][0]["recurso"], "m2")
        self.assertTrue(any(d["decision"] == "alternativa" for d in v.decisiones))
        # un medio obligatorio también cae a su alternativa (T13), si la alternativa es opcional
        paq2 = copy.deepcopy(self.paquete)
        self.item(paq2, "m3").update(sha256="0" * 64, alternativa="m2")
        doc, v = self.vincular(paquete=paq2)
        e3 = next(e for e in doc["escenas"] if e["id"] == "e3")
        self.assertEqual(e3["insertos"][1]["recurso"], "m2")
        # una alternativa obligatoria no vale, y sin alternativa que sirva el obligatorio bloquea
        paq3 = copy.deepcopy(paq2)
        self.item(paq3, "m2")["opcional"] = False
        doc, v = self.vincular(paquete=paq3)
        self.assertIsNone(doc)
        self.assertIn("«m3» no se puede usar y no es opcional", v.bloqueos[0])
        self.assertIn("una alternativa tiene que ser opcional", v.bloqueos[0])

    def test_opcional_sin_alternativa_sale_sin_el(self):
        paq = copy.deepcopy(self.paquete)
        self.item(paq, "m1").update(permiso="denegado", alternativa=None)
        doc, v = self.vincular(paquete=paq)
        e3 = next(e for e in doc["escenas"] if e["id"] == "e3")
        self.assertEqual([i["recurso"] for i in e3["insertos"]], ["m3"])

    def test_evidencia_no_se_cambia_por_contexto(self):
        paq = copy.deepcopy(self.paquete)
        self.item(paq, "m1").update(uso="evidencia", sha256="0" * 64)   # opcional, alternativa m2 es contexto
        doc, v = self.vincular(paquete=paq)
        self.assertTrue(any("sólo se cambia por otra evidencia" in d["motivo"] for d in v.decisiones))

    def test_ruta_fuera_del_paquete(self):
        paq = copy.deepcopy(self.paquete)
        self.item(paq, "m3")["archivo"] = "../../secreto.png"
        doc, v = self.vincular(paquete=paq)
        self.assertIsNone(doc)
        self.assertIn("sale de la carpeta del paquete", v.bloqueos[0])

    def test_atribucion_sin_autor(self):
        paq = copy.deepcopy(self.paquete)
        self.item(paq, "m3")["autor"] = ""
        doc, v = self.vincular(paquete=paq)
        self.assertIsNone(doc)
        self.assertIn("pide atribución", v.bloqueos[0])

    def test_sin_tiempos_no_se_vincula(self):
        esc = copy.deepcopy(self.escenas)
        esc["escenas"][2]["tiempos"] = {"estimado": [10, 20]}
        doc, v = self.vincular(escenas=esc)
        self.assertIsNone(doc)
        self.assertIn("alinea antes", v.bloqueos[0])

    def test_intervalo_fuera_de_la_escena(self):
        paq = copy.deepcopy(self.paquete)
        self.item(paq, "m3")["intervalo"] = [8, 12]          # la escena dura 10 s
        doc, v = self.vincular(paquete=paq)
        self.assertIsNone(doc)
        self.assertIn("se sale de la escena", v.bloqueos[0])

    def test_biblioteca_de_t06(self):
        lib = {"cues": [{"cue_id": "q1", "status": "READY_FOR_LOCAL_EDIT", "file": "medios/paisaje_4x3.png",
                         "visual_role": "context", "license": "CC0", "creator": "", "provider": "Pexels",
                         "requires_attribution": False,
                         "details": {"sha256": V.sha256(self.paq_dir / "medios" / "paisaje_4x3.png"), "kind": "image"}},
                        {"cue_id": "q2", "status": "REVIEW", "file": "medios/vertical_3x4.png",
                         "visual_role": "evidence", "evidence_ids": ["ev1"], "license": "", "details": {}}]}
        paq = V.desde_biblioteca(lib)
        q1, q2 = paq["recursos"]
        # READY de T06 no es permiso: nada sale con permiso
        self.assertEqual((q1["permiso"], q1["uso"], q1["audio"], q1["opcional"]),
                         ("sin_decision_t12", "contexto", "no", True))
        self.assertEqual((q2["permiso"], q2["uso"], q2["opcional"]), ("sin_decision_t12", "evidencia", False))
        esc = {"contrato": "escenas/0", "escenas": [
            {"id": "x", "intencion": "explicacion", "tiempos": {"primer_corte": [0, 10]}, "medios": ["q1"]},
            {"id": "y", "intencion": "explicacion", "tiempos": {"primer_corte": [10, 20]}, "medios": ["q2"]}]}
        doc, v = self.vincular(escenas=esc, paquete=paq)
        self.assertIsNone(doc)
        self.assertEqual(len(v.bloqueos), 1)
        self.assertTrue(v.bloqueos[0].startswith("y: la evidencia «q2»"))
        self.assertIn("no es un permiso", v.bloqueos[0])
        self.assertTrue(any(d["decision"] == "sin_medio" and "no es un permiso" in d["motivo"] for d in v.decisiones))

    def test_cli_escribe_vinculos(self):
        with contextlib.redirect_stdout(io.StringIO()):
            V.main([str(self.paq_dir / "escenas.json"), str(self.paq_dir / "paquete.json"),
                    "-o", str(self.salida / "escenas.json")])
        det = json.loads((self.salida / "escenas.vinculos.json").read_text(encoding="utf-8"))
        self.assertTrue(det["ok"])
        self.assertEqual(det["costo"], {"llamadas_a_modelos": 0, "red": False})
        self.assertEqual({p["recurso"] for p in det["procedencia"]}, {"d1", "m1", "m3"})


class TestIntencionConInsertos(Base):
    def test_insertos_pasan_a_momentos(self):
        doc, _ = self.vincular()
        ruta = self.salida / "escenas.json"
        ruta.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
        momentos, t = I.traducir(doc, self.salida, self.salida)
        self.assertIsNotNone(momentos, t.bloqueos)
        ins = [m for m in momentos["momentos"] if m["tipo"] == "inserto"]
        self.assertEqual([(m["inicio"], m["fin"]) for m in ins], [(14.3, 18.3), (18.3, 22.3)])
        self.assertTrue(all(Path(m["medio"]).is_file() for m in ins))

    def _cifra_con_foto(self, fin_escena, opcional):
        """Una cifra con gráfico y una foto obligatoria en la misma escena (como el paquete de T12)."""
        doc, _ = self.vincular()
        e2 = next(e for e in doc["escenas"] if e["id"] == "e2")
        e2["tiempos"]["primer_corte"] = [8.0, fin_escena]
        doc["recursos"]["m3"]["opcional"] = opcional
        e2["insertos"] = [dict(recurso="m3", inicio=8.3, fin=12.3, desde=0.0, ajuste="auto", credito="x")]
        e2["grafico"]["respaldo"] = ["d1"]           # dato de procedencia: no es opción del gráfico
        next(e for e in doc["escenas"] if e["id"] == "e3")["insertos"] = []   # sólo esta escena
        return doc

    def test_inserto_se_corre_tras_el_grafico(self):
        doc = self._cifra_con_foto(20.0, opcional=False)
        momentos, t = I.traducir(doc, self.salida, self.salida)
        self.assertIsNotNone(momentos, t.bloqueos)
        g = next(m for m in momentos["momentos"] if m["tipo"] == "grafico")
        ins = next(m for m in momentos["momentos"] if m["tipo"] == "inserto")
        self.assertGreaterEqual(ins["inicio"], g["inicio"] + g["duracion"])
        self.assertEqual(g["grafico"], "barras")           # «respaldo» no estropeó el gráfico

    def test_grafico_se_acorta_para_el_obligatorio(self):
        doc = self._cifra_con_foto(14.0, opcional=False)      # 6 s: gráfico de 6 s no deja hueco
        momentos, t = I.traducir(doc, self.salida, self.salida)
        self.assertIsNotNone(momentos, t.bloqueos)
        g = next(m for m in momentos["momentos"] if m["tipo"] == "grafico")
        ins = next(m for m in momentos["momentos"] if m["tipo"] == "inserto")
        self.assertGreaterEqual(g["duracion"], 4.0)
        self.assertAlmostEqual(ins["inicio"], g["inicio"] + g["duracion"] + 0.2, places=2)
        self.assertEqual(ins["fin"], 14.0)

    def test_obligatorio_que_no_cabe(self):
        # 5 s: ni acortando el gráfico. Un gráfico que no es obligatorio cede ante la foto obligatoria
        doc = self._cifra_con_foto(13.0, opcional=False)
        momentos, t = I.traducir(doc, self.salida, self.salida)
        self.assertIsNotNone(momentos, t.bloqueos)
        self.assertEqual([(m["inicio"], m["fin"]) for m in momentos["momentos"] if m["tipo"] == "inserto"],
                         [(8.3, 12.3)])
        self.assertTrue(any("cede su lugar" in d["motivo"] for d in t.decisiones))
        # si los dos son obligatorios (cue de gráfico obligatorio en el guion), se bloquea con el motivo
        doc = self._cifra_con_foto(13.0, opcional=False)
        next(e for e in doc["escenas"] if e["id"] == "e2")["grafico_obligatorio"] = True
        momentos, t = I.traducir(doc, self.salida, self.salida)
        self.assertIsNone(momentos)
        self.assertTrue(any("es obligatorio y no cabe" in b for b in t.bloqueos), t.bloqueos)
        # una foto opcional que no cabe se omite y el gráfico sigue
        doc = self._cifra_con_foto(13.0, opcional=True)
        momentos, t = I.traducir(doc, self.salida, self.salida)
        self.assertIsNotNone(momentos, t.bloqueos)
        self.assertFalse([m for m in momentos["momentos"] if m["tipo"] == "inserto" and m["inicio"] < 13.0])
        self.assertTrue([m for m in momentos["momentos"] if m["tipo"] == "grafico"])

    def test_permiso_quitado_despues_de_vincular_bloquea(self):
        doc, _ = self.vincular()
        doc["recursos"]["m3"]["permiso"] = "denegado"          # m3 no es opcional
        momentos, t = I.traducir(doc, self.salida, self.salida)
        self.assertIsNone(momentos)
        self.assertTrue(any(b.startswith("e3") for b in t.bloqueos), t.bloqueos)


if __name__ == "__main__":
    unittest.main()
