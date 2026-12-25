"""El guion es un video de YouTube, no un ensayo (JC, 24 dic 2026: «no quiero ensayos ni tesis, quiero un video llamativo»).

Ejemplos inventados en discovery_labs/packages/guion/ejemplos/youtube. También cubre lo que pidió en la ronda a ciegas de
Bob Ross (24 dic 2026): pregunta del espectador, sin jerga de datos para un público joven.
"""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "discovery_labs/packages/guion/skill"
DATOS = ROOT / "discovery_labs/packages/guion/ejemplos/youtube"
spec = importlib.util.spec_from_file_location("guion_youtube", SKILL / "scripts/guion.py")
G = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = G
spec.loader.exec_module(G)


def _avisos(ruta):
    return "\n".join(G.revisar(G.leer(ruta))["avisos"])


def _guion(encabezado, apertura, centro=""):
    d = tempfile.mkdtemp()
    p = Path(d) / "g.md"
    p.write_text(f"---\nformato: video\n{encabezado}---\n\n## [apertura] A\n> visual: x\n\n{apertura}\n\n"
                 f"{centro}## [cierre] B\n> visual: y\n> cta: ¿Tú qué habrías hecho?\n\nAna llegó tarde.\n",
                 encoding="utf-8")
    return p


class VideoDeYouTube(unittest.TestCase):
    def test_el_ejemplo_de_ensayo_ya_no_pasa_limpio(self):
        avisos = _avisos(DATOS / "ejemplo_ensayo.md")
        for esperado in ("la entrada más predecible", "no veo a nadie con nombre", "falta «titulo:»",
                         "falta «miniatura:»", "es de fórmula"):
            self.assertIn(esperado, avisos)

    def test_el_mismo_tema_escrito_para_youtube(self):
        r = G.revisar(G.leer(DATOS / "ejemplo_video.md"))
        self.assertEqual((r["bloqueos"], r["avisos"]), ([], []))
        self.assertEqual(r["formato"], "video")

    def test_ensayo_es_alias_de_video(self):
        self.assertEqual(G.revisar(G.leer(DATOS / "ejemplo_ensayo.md"))["formato"], "video")
        self.assertNotIn("ensayo", G.FORMATOS)
        self.assertIn("formato: video", G.plantilla("ensayo"))
        self.assertNotIn("Tesis", G.plantilla("video"))
        for clave in ("titulo:", "miniatura:"):
            self.assertIn(clave, G.plantilla("video"))

    def test_preambulo_y_primera_frase_larga(self):
        avisos = _avisos(_guion("", "Hola a todos, bienvenidos a un nuevo video del canal donde hoy vamos a platicar "
                                    "con calma de algo que a mí me parece muy, muy interesante y que seguro también a "
                                    "ti. Ana tenía prisa."))
        self.assertIn("es un preámbulo", avisos)
        self.assertIn("la primera frase tiene", avisos)

    def test_imagina_en_la_segunda_frase(self):
        self.assertIn("la entrada más predecible", _avisos(_guion("", "Son las dos. Imagina que Ana recibe una orden.")))

    def test_miniatura_y_titulo(self):
        enc = ("titulo: Por qué la luz verde de tus pruebas puede mentirte y nadie en tu equipo se da cuenta a tiempo\n"
               "miniatura: cara de Ana | ESTO NO ES LO QUE PARECE PARA NADA\n")
        avisos = _avisos(_guion(enc, "Ana llegó tarde a la cena con Luis."))
        for esperado in ("se corta cerca de 60", "con 1 a 4 se lee", "no tocan nada del título"):
            self.assertIn(esperado, avisos)

    def test_vocabulario_de_ensayo_y_regancho(self):
        largo = " ".join(["La explicación sigue con más detalle sobre el mismo punto."] * 30)
        centro = f"## [explicacion] C\n> visual: z\n\nEn conclusión, mi tesis es simple. {largo}\n\n"
        avisos = _avisos(_guion("", "Ana llegó tarde a la cena con Luis.", centro))
        self.assertIn("suena a ensayo o a tesis", avisos)
        self.assertIn("sin re-gancho", avisos)

    def test_prompts_dicen_youtube(self):
        self.assertIn("no un ensayo", G.prompt("x", "potenciar")["sistema"])
        self.assertIn("miniaturas", G.prompt("x", "empaque")["usuario"])


class LoQueDijoDeBobRoss(unittest.TestCase):
    """Ronda a ciegas del 24 dic 2026: «Habla de 1s y 0s, eso nadie normal lo entiende»; «misma trama aburrida»."""

    def test_jerga_de_datos_en_la_apertura_y_repetida(self):
        centro = ("## [explicacion] C\n> visual: z\n\nLa casilla de persona tiene un cero. La columna de lago tiene un "
                  "uno. Cada ficha es un cuadro.\n\n")
        avisos = _avisos(_guion("", "Ana revisa la casilla de un cuadro de Bob Ross.", centro))
        self.assertIn("la apertura dice «casilla»", avisos)
        self.assertIn("jerga de datos dicha", avisos)

    def test_una_vez_con_ejemplo_no_avisa(self):
        centro = "## [explicacion] C\n> visual: z\n\nAna convirtió cada cuadro en una fila de ceros y unos.\n\n"
        avisos = _avisos(_guion("", "Ana pinta un árbol y le pone un amigo.", centro))
        self.assertNotIn("jerga de datos", avisos)
        self.assertNotIn("la apertura dice", avisos)

    def test_pregunta_de_la_fuente(self):
        avisos = _avisos(_guion("pregunta: ¿Podemos confiar en este archivo?\n", "Ana llegó tarde a la cena con Luis."))
        self.assertIn("la pregunta del video habla de la fuente", avisos)
        avisos = _avisos(_guion("pregunta: ¿Puede alguien saber lo que vas a hacer?\n", "Ana llegó tarde con Luis."))
        self.assertNotIn("habla de la fuente", avisos)


class Activacion(unittest.TestCase):
    def test_descripcion(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        desc = texto.split("description:", 1)[1].split("\n", 1)[0]
        self.assertLessEqual(len(desc), 1024)
        for palabra in ("YouTube", "guion", "Short", "gancho", "título", "miniatura", "script"):
            self.assertIn(palabra, desc)
        for fuera in ("sketches", "clases", "ensayo"):
            self.assertIn(fuera, desc)


if __name__ == "__main__":
    unittest.main()
