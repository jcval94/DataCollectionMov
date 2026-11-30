import copy
import csv
import io
import re
import unittest
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import build


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.href = []
        self.active = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if "href" in a:
            self.href.append(a["href"])
        if tag in {"img", "iframe", "video", "audio", "script", "object", "embed"}:
            self.active.append(tag)


class TestDocumentaryReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.episodes, cls.sources, cls.cards = build.load()
        cls.atlas = build.read(build.EPISODE / "research/visualization/atlas/data/atlas.json")
        with (build.EPISODE / "data/elements-by-episode.csv").open() as f:
            cls.raw = list(csv.DictReader(f))

    def check_cards(self, cards):
        return build.validate_inputs(self.atlas, self.raw, cards, list(self.sources.values()))

    def test_population_and_counts(self):
        self.assertEqual(len(self.episodes), 403)
        self.assertEqual(sum(e["author"]=="host" for e in self.episodes.values()), 381)
        self.assertEqual(len(self.cards), 23)
        self.assertEqual(Counter(c["category"] for c in self.cards), {1:8,2:11,3:4})
        self.assertEqual(sum(c["grade"]=="A1" for c in self.cards),1)
        self.assertFalse(any(c["exact_view_verified"] for c in self.cards))

    def test_full_coverage_unknown_not_category_three(self):
        rows = list(csv.DictReader(io.StringIO(build.coverage(self.episodes,self.cards))))
        self.assertEqual(len(rows),403)
        self.assertEqual(len(set(r["episode"] for r in rows)),403)
        unknown = [r for r in rows if r["review_status"]=="SIN_FICHA"]
        self.assertEqual(len(unknown),380)
        self.assertTrue(all(not r["category"] and not r["grade"] and not r["exact_view_verified"] for r in unknown))
        self.assertEqual(sum(r["category"]=="3" for r in rows),4)
        self.assertEqual(sum(r["review_status"]=="FICHA_BORRADOR" and r["author"]!="host" for r in rows),0)

    def test_dependent_tag_discrepancy(self):
        ep = self.episodes["S01E02"]
        self.assertIn("SNOWY_MOUNTAIN", ep["tags"])
        self.assertNotIn("LAKE", ep["tags"])
        card = next(c for c in self.cards if c["episode"]=="S01E02")
        self.assertIn("LAKE",card["compatibility"])
        self.assertIn("no",card["counter"].lower())

    def test_documentary_sources_and_counterexamples(self):
        for c in self.cards:
            self.assertTrue(c["counter"] and c["next"])
            if c["category"]==1:
                self.assertTrue(c["episode_refs"] and c["geo_refs"])
            if c["category"]==2:
                self.assertGreaterEqual(len(set(c["geo_refs"])),2)

    def test_fail_closed_changed_gate(self):
        gate = build.read(build.EPISODE / "research/execution_registry.json")
        build.validate_gate(gate)
        for field in ["approval", "HF02", "O2_future_activation", "O3", "audiovisual"]:
            bad = dict(gate)
            bad[field] = "APPROVED"
            with self.assertRaises(ValueError):
                build.validate_gate(bad)

    def test_fail_closed_promotion(self):
        cards = copy.deepcopy(self.cards)
        cards[0]["exact_view_verified"] = True
        with self.assertRaises(ValueError):
            self.check_cards(cards)

    def test_fail_closed_misclassified(self):
        cards = copy.deepcopy(self.cards)
        cards[0]["category"] = 3
        with self.assertRaises(ValueError):
            self.check_cards(cards)

    def test_fail_closed_unknown_id_or_source(self):
        for field,value in [("episode","S99E99"),("geo_refs",["G-NOT-REAL"])]:
            cards = copy.deepcopy(self.cards)
            cards[0][field] = value
            with self.assertRaises(ValueError):
                self.check_cards(cards)

    def test_fail_closed_duplicate(self):
        with self.assertRaises(ValueError):
            self.check_cards(self.cards+[self.cards[0]])

    def test_html_links_and_no_embeds(self):
        s = build.render(self.episodes,self.sources,self.cards)
        p=Links()
        p.feed(s)
        self.assertFalse(p.active)
        self.assertEqual(len(p.ids),len(set(p.ids)))
        self.assertTrue(all(i[1:] in p.ids for i in p.href if i.startswith("#")))
        ids = re.findall(r"atlas/index.html#observation=(S\d{2}E\d{2})",s)
        self.assertEqual(set(ids),{c["episode"] for c in self.cards})
        self.assertEqual(len(ids),len(self.cards))
        self.assertIn("ninguna vista exacta verificada",s)
        self.assertFalse(any(set(c) & {"lat", "lon", "latitude", "longitude", "coordinates", "geometry"} for c in self.cards))

    def test_deterministic_outputs(self):
        for name, content in build.outputs().items():
            self.assertEqual((build.HERE/name).read_bytes(),content.encode())

if __name__=="__main__":
    unittest.main()
