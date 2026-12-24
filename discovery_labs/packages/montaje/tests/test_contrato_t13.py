"""T15 con el contrato común T13: leer script.json + media.json (validador fijado), pasar a escenas/0 y paquete/0
conservando cues, claims, hashes, tiempos, offsets, alternativas y audio, y llegar al plan."""
import contextlib
import copy
import hashlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RAIZ), str(RAIZ / "tests")]

from montaje import contrato_t13 as C  # noqa: E402
from montaje import alinear as AL  # noqa: E402
from montaje import vincular as V  # noqa: E402
from montaje import intencion as I  # noqa: E402

EJEMPLO = RAIZ / "tests" / "datos" / "contrato_t13"


def escribir(ruta: Path, doc: dict) -> str:
    datos = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    ruta.write_bytes(datos)
    return hashlib.sha256(datos).hexdigest()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.paq = self.tmp / "paquete_t12"
        shutil.copytree(EJEMPLO, self.paq)
        self.script = json.loads((self.paq / "script.json").read_text(encoding="utf-8"))
        self.media = json.loads((self.paq / "media.json").read_text(encoding="utf-8"))
        self.trabajo = self.tmp / "trabajo"

    def guardar(self, script=None, media=None):
        huella = escribir(self.paq / "script.json", script or self.script) if script else None
        media = copy.deepcopy(media or self.media)
        if huella:
            media["script_sha256"] = huella
        escribir(self.paq / "media.json", media)

    def correr(self, *extra):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            C.main([str(self.paq), "-o", str(self.trabajo), *extra])
        return out.getvalue()


class TestContrato(Base):
    def test_copia_fijada(self):
        self.assertEqual(C.validador().VERSION, "1.0.0")

    def test_ejemplo_del_contrato(self):
        out = self.correr()
        self.assertIn("3 escenas, 3 cues, 1 de 1 medios listos", out)
        doc = json.loads((self.trabajo / "escenas.json").read_text(encoding="utf-8"))
        paq = json.loads((self.trabajo / "paquete.json").read_text(encoding="utf-8"))
        origen = json.loads((self.trabajo / "origen.json").read_text(encoding="utf-8"))
        self.assertEqual(origen["script_sha256"], hashlib.sha256((self.paq / "script.json").read_bytes()).hexdigest())
        s2 = doc["escenas"][1]
        # campos editoriales, ancla y tiempo estimado (que no es tiempo medido)
        self.assertEqual((s2["intencion"], s2["valor"], s2["ancla"]), ("cifra", 2, "Solo dos de las tres estaciones"))
        self.assertEqual(s2["tiempos"], {"estimado": [4, 10]})
        # el gráfico inline es la referencia visual; el CSV sólo lo respalda
        self.assertEqual(s2["grafico"]["tabla"][1], ["A", 1])
        self.assertEqual(s2["grafico"]["respaldo"], ["bikes:table"])
        self.assertNotIn("medios", s2)
        self.assertEqual([c["id"] for c in s2["cues"]], ["bikes:table", "bikes:chart"])
        # claims con revisión y evidencia
        self.assertEqual(doc["claims"]["bikes:c1"]["estado"], "verificado")
        self.assertEqual(doc["claims"]["bikes:c1"]["evidencia"], "bikes:e1")
        r = paq["recursos"][0]
        self.assertEqual((r["id"], r["escena"], r["rol"], r["uso"], r["procedencia"], r["permiso"], r["claims"]),
                         ("bikes:table", "bikes:s2", "evidence", "evidencia", "original", "propio", ["bikes:c1"]))
        self.assertEqual((paq["raiz"], r["archivo"]), ("../paquete_t12", "stations.csv"))

    def test_guion_cambiado_invalida_los_medios(self):
        self.script["scenes"][2]["narration"] = "Verifica tu estación antes de salir hoy."
        escribir(self.paq / "script.json", self.script)           # media.json sigue con la huella vieja
        with self.assertRaises(SystemExit) as e:
            self.correr()
        self.assertIn("stale media", str(e.exception))
        self.assertFalse((self.trabajo / "escenas.json").exists())

    def test_archivo_cambiado(self):
        (self.paq / "stations.csv").write_text("estacion,bici\nA,1\n", encoding="utf-8")
        with self.assertRaises(SystemExit) as e:
            self.correr()
        self.assertIn("asset hash mismatch", str(e.exception))

    def test_permiso_quitado(self):
        m = copy.deepcopy(self.media)
        m["assets"][0]["permission"] = "uncertain"
        self.guardar(media=m)
        with self.assertRaises(SystemExit) as e:
            self.correr()
        self.assertIn("without clear permission", str(e.exception))

    def test_claim_no_editorial(self):
        s = copy.deepcopy(self.script)
        s["claims"][0]["allowed_use"] = "internal"
        self.guardar(script=s)
        with self.assertRaises(SystemExit) as e:
            self.correr()
        self.assertIn("claim not eligible", str(e.exception))
        self.assertIn("válido (draft)", self.correr("--modo", "draft"))

    def test_clip_mudo_con_offset_y_alternativa(self):
        """Cue de contexto con clip: offset del archivo, intervalo en la escena, audio mute y alternativa."""
        s = copy.deepcopy(self.script)
        s["scenes"][0]["cues"] = [
            {"id": "bikes:clip", "role": "context", "required": True, "purpose": "Calle", "claims": [],
             "alternative_cue_id": "bikes:foto", "offset_s": 0.5, "duration_s": 2.5},
            {"id": "bikes:foto", "role": "context", "required": False, "purpose": "Calle (foto)", "claims": [],
             "alternative_cue_id": None, "offset_s": 0.5, "duration_s": 2.5}]
        (self.paq / "clip.bin").write_bytes(b"no se decodifica aqui")
        (self.paq / "foto.png").write_bytes(b"\x89PNG foto")
        m = copy.deepcopy(self.media)
        base = dict(scene_id="bikes:s1", role="context", status="ready", provenance_kind="original",
                    source="ficticio", credit="Ejemplo", license="Original", permission="own", claims=[])
        m["assets"] += [
            dict(base, cue_id="bikes:clip", path="clip.bin", kind="video", duration_s=10.0, source_offset_s=3.0,
                 audio_use="mute", sha256=hashlib.sha256((self.paq / "clip.bin").read_bytes()).hexdigest()),
            dict(base, cue_id="bikes:foto", path="foto.png", kind="image", duration_s=None, source_offset_s=0,
                 audio_use="not_applicable", sha256=hashlib.sha256((self.paq / "foto.png").read_bytes()).hexdigest())]
        self.guardar(script=s, media=m)
        self.correr()
        doc = json.loads((self.trabajo / "escenas.json").read_text(encoding="utf-8"))
        paq = {r["id"]: r for r in json.loads((self.trabajo / "paquete.json").read_text(encoding="utf-8"))["recursos"]}
        self.assertEqual(doc["escenas"][0]["medios"], ["bikes:clip"])          # la alternativa no se pide sola
        clip = paq["bikes:clip"]
        self.assertEqual((clip["desde"], clip["intervalo"], clip["audio"], clip["opcional"], clip["alternativa"]),
                         (3.0, [0.5, 3.0], "no", False, "bikes:foto"))
        self.assertTrue(paq["bikes:foto"]["opcional"])


class TestCuesObligatoriosLleganAlPlan(Base):
    """Regresión del preflight de T17 (paquete T10/T12 de bicicletas): una apertura con clip listo y sin gancho,
    una sección con una foto de evidencia obligatoria y una revelación con un gráfico inline obligatorio (y su
    alternativa). Antes del render, cada cue obligatorio tiene que estar en el plan, en su intervalo."""

    def armar(self):
        refs = [{"id": "b:c1", "revision": 1}]
        narr = ["Mira esta estación de bicicletas que cambia de color cada mañana sin aviso alguno hoy",
                "Primero veamos los datos de las diez estaciones ficticias que medimos durante una semana",
                "La revelación es que la mitad de las estaciones nunca tuvo bicicletas disponibles al mediodía"]
        escenas = []
        for k, (intencion, n) in enumerate(zip(("apertura", "seccion", "revelacion"), narr)):
            escenas.append(dict(id=f"b:s{k + 1}", narration=n, anchor=" ".join(n.split()[:4]), intention=intencion,
                                visual_purpose="prueba", times={"estimated": [8 * k, 8 * k + 8]}, claims=[], cues=[]))
        escenas[0]["cues"] = [dict(id="b:s1:clip", role="context", required=False, purpose="calle", claims=[],
                                   alternative_cue_id=None)]
        escenas[1]["claims"] = refs
        escenas[1]["cues"] = [dict(id="b:s2:foto", role="evidence", required=True, purpose="tabla", claims=refs,
                                   alternative_cue_id=None)]
        escenas[1]["editorial"] = {"title": "LOS DATOS"}
        escenas[2]["claims"] = refs
        escenas[2]["editorial"] = {"phrase": "La mitad nunca tuvo bicicletas"}
        escenas[2]["chart"] = {"tipo": "barras", "tabla": [["Estacion", "Horas"], ["A", 3], ["B", 0]], "titulo": "Horas"}
        escenas[2]["cues"] = [dict(id="b:s3:chart", role="chart", required=True, purpose="g", claims=refs,
                                   alternative_cue_id="b:s3:alt"),
                              dict(id="b:s3:alt", role="chart", required=False, purpose="g", claims=refs,
                                   alternative_cue_id=None)]
        script = dict(self.script, episode_id="b-t17", claims=[dict(self.script["claims"][0], id="b:c1")],
                      scenes=escenas)
        (self.paq / "clip.bin").write_bytes(b"clip sintetico")
        (self.paq / "foto.png").write_bytes(b"\x89PNG foto sintetica")
        base = dict(status="ready", provenance_kind="original", source="ficticio", credit="Fixture T17 (no real)",
                    license="CC0", permission="own")
        media = dict(self.media, episode_id="b-t17", assets=[
            dict(base, cue_id="b:s1:clip", scene_id="b:s1", role="context", path="clip.bin", kind="video",
                 duration_s=9.0, source_offset_s=0, audio_use="mute", claims=[],
                 sha256=hashlib.sha256(b"clip sintetico").hexdigest()),
            dict(base, cue_id="b:s2:foto", scene_id="b:s2", role="evidence", path="foto.png", kind="image",
                 duration_s=None, source_offset_s=0, audio_use="not_applicable", claims=refs,
                 sha256=hashlib.sha256(b"\x89PNG foto sintetica").hexdigest())])
        self.guardar(script=script, media=media)
        self.correr()
        doc = json.loads((self.trabajo / "escenas.json").read_text(encoding="utf-8"))
        palabras, t = [], 0.5
        for n in narr:
            for w in n.split():
                palabras.append({"palabra": w, "inicio": round(t, 3), "fin": round(t + 0.3, 3)})
                t += 0.5
            t += 0.5
        alineado, informe = AL.Alineador(doc, palabras).alinear()
        paquete, raiz = V.cargar_paquete(self.trabajo / "paquete.json", None)
        v = V.Vinculador(alineado, paquete, raiz, self.trabajo.resolve())
        v.revisar = lambda rid, _r=v.revisar: _r(rid)
        # el clip no es un video que ffprobe pueda medir: su duración viene del paquete
        vinculado = v.vincular()
        return alineado, informe, vinculado, v

    def test_apertura_sin_gancho_conserva_su_ancla_y_sus_tiempos(self):
        alineado, informe, _, _ = self.armar()
        s1 = alineado["escenas"][0]
        self.assertEqual(s1["ancla"], "Mira esta estación de")
        self.assertNotIn("gancho", s1)
        self.assertEqual(s1["tiempos"]["primer_corte"][0], 0.5)
        self.assertEqual(s1["tiempos"]["estimado"], [0, 8])

    def test_cada_cue_obligatorio_llega_al_plan(self):
        _, _, vinculado, v = self.armar()
        self.assertEqual(v.bloqueos, [])
        momentos, t = I.traducir(vinculado, self.trabajo, self.trabajo)
        self.assertIsNotNone(momentos, t.bloqueos)
        por_escena = {e["id"]: e for e in vinculado["escenas"]}
        ins = {m["recurso"]: m for m in momentos["momentos"] if m["tipo"] == "inserto"}
        for cue, escena in (("b:s1:clip", "b:s1"), ("b:s2:foto", "b:s2")):
            propuesto = next(i for i in por_escena[escena]["insertos"] if i["recurso"] == cue)
            self.assertIn(cue, ins)
            self.assertEqual((ins[cue]["inicio"], ins[cue]["fin"]), (propuesto["inicio"], propuesto["fin"]))
            self.assertIn("Fixture T17 (no real)", ins[cue]["credito"])
            self.assertNotIn("volumen", ins[cue])
        a, b = por_escena["b:s3"]["tiempos"]["primer_corte"]
        graficos = [m for m in momentos["momentos"] if m["tipo"] == "grafico"]
        self.assertEqual(len(graficos), 1)
        g = graficos[0]
        self.assertTrue(a - 0.02 <= g["inicio"] and g["inicio"] + g["duracion"] <= b + 0.02)
        with open(g["args"]["csv"], encoding="utf-8-sig", newline="") as f:
            import csv
            self.assertEqual(list(csv.reader(f)), [["Estacion", "Horas"], ["A", "3"], ["B", "0"]])
        # nada obligatorio se omitió por densidad
        self.assertFalse([d for d in t.decisiones if d["decision"] == "omitir" and "b:s2:foto" in d["motivo"]])
        # y el plan que arma `armar` no tiene choques (la frase de la revelación y su gráfico no se pisan)
        from montaje.armar import Armador
        from montaje import plan as P
        plan = Armador(dict(momentos), None).armar()
        total = max(m["inicio"] + (m.get("duracion") or 0) for m in plan["momentos"]) + 5
        ms = [P.Momento(k, d, total) for k, d in enumerate(plan["momentos"])]
        choques = [h for h in P.revisar(ms, None, False) if h[0] == "choca"]
        self.assertEqual(choques, [])


class TestDelPaqueteAlPlan(Base):
    def test_t13_alinear_vincular_intencion(self):
        self.correr()
        doc = json.loads((self.trabajo / "escenas.json").read_text(encoding="utf-8"))
        # el primer corte: lo que se dijo, con tiempos (palabras de las tres locuciones, 0.4 s cada una)
        palabras, t = [], 0.5
        for s in self.script["scenes"]:
            for w in s["narration"].split():
                palabras.append({"palabra": w, "inicio": round(t, 3), "fin": round(t + 0.3, 3)})
                t += 0.4
            t += 0.8
        al = AL.Alineador(doc, palabras)
        alineado, informe = al.alinear()
        estados = {i["id"]: i["estado"] for i in informe}
        self.assertEqual(estados["bikes:s2"], "alineada")
        self.assertEqual(estados["bikes:s3"], "alineada")
        # tiempo estimado y tiempo medido quedan separados
        s2 = alineado["escenas"][1]
        self.assertEqual(s2["tiempos"]["estimado"], [4, 10])
        self.assertEqual(s2["tiempos"]["primer_corte"][0], palabras[6]["inicio"])
        paquete, raiz = V.cargar_paquete(self.trabajo / "paquete.json", None)
        v = V.Vinculador(alineado, paquete, raiz, self.trabajo.resolve())
        vinculado = v.vincular()
        self.assertEqual(v.bloqueos, [])
        fila = v.procedencia[0]
        self.assertEqual((fila["cue"], fila["rol"], fila["claims"], fila["intervalo"]),
                         ("bikes:table", "evidence", ["bikes:c1"], None))
        self.assertEqual(fila["tiempo_estimado"], [4, 10])
        self.assertEqual(fila["tiempo_medido"], s2["tiempos"]["primer_corte"])
        momentos, t = I.traducir(vinculado, self.trabajo, self.trabajo)
        self.assertIsNotNone(momentos, t.bloqueos)
        tipos = {m["tipo"] for m in momentos["momentos"]}
        self.assertIn("cierre", tipos)
        self.assertTrue({"grafico", "dato"} & tipos, tipos)


if __name__ == "__main__":
    unittest.main()
