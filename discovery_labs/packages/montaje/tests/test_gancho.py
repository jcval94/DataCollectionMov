"""Sincronía del gancho automático con el cuerpo, la voz y las transiciones."""
import json
import math
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RAIZ), str(RAIZ / "tests")]

from montaje.armar import Armador
from montaje.plan import Momento, comandos, gancho_del_plan, revisar, voz_del_plan
from montaje._base import validar_gancho

APERTURA = {"tipo": "apertura", "gancho": [2, 3]}


def armar(*items):
    datos = {"video": "mi corte.mp4", "momentos": list(items), "palabras": "voz.json"}
    plan = Armador(datos, []).armar()
    return plan, [Momento(k, d, 5) for k, d in enumerate(plan["momentos"])]


class TestGancho(unittest.TestCase):
    def test_rechazar_planes_ambiguos(self):
        for a, b in [(-1, 1), (1, 1), (4, 2), (2, 5), (0, math.nan)]:
            with self.assertRaises(ValueError):
                validar_gancho(a, b, 4)
        for items in [(APERTURA, APERTURA), ({"tipo": "dato", "inicio": 1, "valor": 3}, APERTURA)]:
            with self.assertRaises(ValueError):
                armar(*items)
        _, ms = armar(APERTURA)
        ms[0].args.pop("efecto")
        with self.assertRaises(ValueError):
            gancho_del_plan(ms)

    def test_transicion_y_dato(self):
        plan, ms = armar({"tipo": "apertura", "gancho": [312, 320]},
                         {"tipo": "seccion", "titulo": "Datos", "inicio": 60},
                         {"tipo": "dato", "inicio": 95.4, "valor": 73})
        tiempos = {m.receta: m.inicio for m in ms}
        self.assertEqual(tiempos["texto.contador"], 103.4)
        self.assertEqual(tiempos["transiciones.tarjetas"], 68)
        voz = [{"palabra": "prueba", "inicio": 59.6, "fin": 60.4}]
        revisada = voz_del_plan(voz, gancho_del_plan(ms))
        self.assertTrue(any("media palabra" in msg for _, msg in revisar(ms, revisada, False)))
        self.assertEqual(voz[0]["inicio"], 59.6)
        for windows in (True, False):
            lineas = [s for s in comandos(plan, ms, False, windows) if s.startswith("python")]
            self.assertIn("cold_open", lineas[0])
            self.assertIn("paso_00_gancho.mp4", lineas[1])
            self.assertIn("|| exit", lineas[0])

    def test_sin_gancho(self):
        plan, ms = armar({"tipo": "dato", "inicio": 2, "valor": 8})
        self.assertIsNone(gancho_del_plan(ms))
        self.assertNotIn("paso_00_gancho", "\n".join(comandos(plan, ms, False, False)))

