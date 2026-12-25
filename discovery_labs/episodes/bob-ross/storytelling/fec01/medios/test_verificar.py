"""Regresiones del mapa de planificación de Ross."""
import unittest
from verificar import HERE, load, verify


class Preflight(unittest.TestCase):
    def setUp(self):
        self.m = load(HERE / "mapa.json")
        self.rows = {s["scene_id"].split(":")[-1]: s for s in self.m["scenes"]}

    def test_original(self):
        self.assertEqual(verify(self.m), 61)

    def test_safety(self):
        for target, key, value in [
            (self.m, "script_git_blob", "cambio"),
            (self.m, "plan_git_blob", "cambio"),
            (self.m["approvals"], "story", True),
            (self.rows["s1"], "source_refs", ["R01", "X04", "R14"]),
            (self.rows["hankins"], "gesture", "verified"),
            (self.rows["otro"], "source_window_s", [0, 1]),
            (self.rows["tabla"], "permission", "granted"),
            (self.rows["moneda"], "proposed_silence_s", [357, 364]),
            (self.rows["moneda"]["moments"][1], "estimated_s", 357),
            (self.rows["moneda"], "proposed_graph_s", 367.74),
            (self.rows["empate"], "fallback", ""),
            (self.rows["empate"]["moments"][0], "refs", ["R99"]),
            (self.rows["faro"]["moments"][0], "phrase", "inventada"),
            (self.rows["tabla"], "moments", []),
        ]:
            with self.subTest(key=key):
                old = target[key]
                target[key] = value
                try:
                    with self.assertRaises(ValueError):
                        verify(self.m)
                finally:
                    target[key] = old


if __name__ == "__main__":
    unittest.main()
