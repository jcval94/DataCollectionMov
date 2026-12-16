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
        self.assertEqual(Counter(c["category"] for c in self.cards), {1:8,2:12,3:3})
        self.assertEqual(sum(c["grade"]=="A1" for c in self.cards),1)
        self.assertFalse(any(c["exact_view_verified"] for c in self.cards))

    def test_full_coverage_unknown_not_category_three(self):
        rows = list(csv.DictReader(io.StringIO(build.coverage(self.episodes,self.cards))))
        self.assertEqual(len(rows),403)
        self.assertEqual(len(set(r["episode"] for r in rows)),403)
        unknown = [r for r in rows if r["review_status"]=="SIN_FICHA"]
        self.assertEqual(len(unknown),380)
        self.assertTrue(all(not r["category"] and not r["grade"] and not r["exact_view_verified"] for r in unknown))
        self.assertEqual(sum(r["category"]=="3" for r in rows),3)
        self.assertEqual(sum(r["review_status"]=="FICHA_BORRADOR" and r["author"]!="host" for r in rows),0)

    def test_dependent_tag_discrepancy(self):
        ep = self.episodes["S01E02"]
        self.assertIn("SNOWY_MOUNTAIN", ep["tags"])
        self.assertNotIn("LAKE", ep["tags"])
        card = next(c for c in self.cards if c["episode"]=="S01E02")
        self.assertIn("LAKE",card["compatibility"])
        self.assertIn("no",card["counter"].lower())

    def test_followup_grades_and_ambiguity(self):
        cards = {c["episode"]: c for c in self.cards}
        self.assertEqual([cards[i]["grade"] for i in ("S01E02", "S24E03", "S31E06")], ["A1", "B1", "B1"])
        creek = cards["S31E06"]
        self.assertIn("Analogía regional", creek["precision"])
        self.assertIn("no identificación",creek["precision"])
        self.assertTrue({"G-NC-HILLS", "G-MO-OZARK", "G-CC-CO", "G-CC-TN"} <= set(creek["geo_refs"]))
        self.assertIn("Carolina del Norte", creek["documentary"])
        self.assertIn("Misuri", creek["documentary"])
        self.assertNotIn("S26E08", cards)

    def test_followup_reference_identity_and_rights(self):
        cards = {c["episode"]: c for c in self.cards}
        for episode, project in (("S01E02", "R001"), ("S24E03", "R024"), ("S31E06", "R031")):
            sid = "EP-"+episode[1:3]+episode[4:6]+"-BOOK"
            self.assertIn(sid, cards[episode]["episode_refs"])
            self.assertIn(project, self.sources[sid]["locator"])
            self.assertEqual(self.sources[sid]["stored"], "metadata_and_paraphrase_only")
        self.assertEqual(self.episodes["S26E08"]["title"], "EARLY AUTUMN")
        self.assertIn("no evidencia directa de S01E02", self.sources["EP-2608-PBS"]["locator"])

    def test_followup_html_and_artifact(self):
        html = build.render(self.episodes, self.sources, self.cards)
        self.assertIn('id="followup"', html)
        self.assertIn('href="PROVENANCE_FOLLOWUP.md"', html)
        self.assertIn("C2 → B1", html)
        report = (build.HERE / "PROVENANCE_FOLLOWUP.md").read_text()
        for episode in ("S01E02","S24E03","S31E06"):
            self.assertIn(episode,report)
        self.assertIn("0 vistas exactas",report)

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

    def test_download_links_and_manifest_counts(self):
        html = build.render(self.episodes,self.sources,self.cards)
        for file in ("coverage.csv","candidates.json"):
            self.assertIn(f'href="{file}" download',html)
        manifest=build.read(build.HERE/"manifest.json")
        self.assertEqual(manifest["population"]["selected_cards"],len(self.cards))
        self.assertEqual({str(k):v for k,v in Counter(c["category"] for c in self.cards).items()},
                         {k:manifest["category_counts"][k] for k in ("1","2","3")})

    def test_deterministic_outputs(self):
        for name, content in build.outputs().items():
            self.assertEqual((build.HERE/name).read_bytes(),content.encode())

if __name__=="__main__":
    unittest.main()
