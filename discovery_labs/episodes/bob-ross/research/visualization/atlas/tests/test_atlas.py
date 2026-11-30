"""Independent record-level checks against the frozen source; no model fitting."""
import collections
import csv
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
EPISODE = HERE.parents[2]
spec = importlib.util.spec_from_file_location("atlas_build", HERE / "build.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class AtlasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((HERE / "data/atlas.json").read_text())
        cls.records = {r["id"]: r for r in cls.data["episodes"]}
        with (EPISODE / "data/elements-by-episode.csv").open(newline="") as f:
            cls.raw = {r["EPISODE"]: r for r in csv.DictReader(f)}

    def test_identity_by_id_coverage_and_titles(self):
        self.assertEqual(len(self.records), 403)
        self.assertEqual(set(self.raw), set(self.records))
        self.assertEqual(collections.Counter(r["season"] for r in self.records.values()), dict.fromkeys(range(1, 32), 13))
        for ident, r in self.records.items():
            self.assertEqual(r["title"], self.raw[ident]["TITLE"].strip('"'))
            self.assertEqual(r["number"], int(ident[-2:]))
        self.assertNotEqual("S02E12", "S05E01")
        self.assertEqual(self.records["S02E12"]["title"], self.records["S05E01"]["title"])

    def test_raw_flags_family_definitions_and_guest(self):
        self.assertEqual(len(self.data["tags"]), 64)
        self.assertEqual(len(self.data["familyDefinitions"]), 12)
        counts = collections.Counter()
        for ident, r in self.records.items():
            row = self.raw[ident]
            expected = {k for k in self.data["tags"] if row[k] == "1"}
            self.assertEqual(set(r["tags"]), expected)
            self.assertEqual(set(r["families"]), {k for k, d in self.data["familyDefinitions"].items()
                             if any(row[c] == "1" for c in d["columns"])})
            self.assertEqual(r["author"] == "host", row["GUEST"] == "0")
            counts[r["author"]] += 1
        self.assertEqual(counts, {"host":381,"steve":11,"diane":1,"unknown":10})
        self.assertEqual(sum(r["zero"] for r in self.records.values()), 3)
        self.assertEqual({r["id"] for r in self.records.values() if r["zero"]}, {"S09E10","S15E04","S26E10"})

    def test_frequency_fixed_population(self):
        count = collections.Counter(tuple(r["families"]) for r in self.records.values())
        for r in self.records.values():
            self.assertEqual(r["profileSupport"], count[tuple(r["families"])])
        self.assertEqual(sum(count.values()), 403)

    def test_66_pairs_exact_margins(self):
        host = [r for r in self.records.values() if r["author"] == "host"]
        self.assertEqual(len(self.data["pairs"]), 66)
        for p in self.data["pairs"]:
            a = sum(p["a"] in r["families"] for r in host)
            b = sum(p["b"] in r["families"] for r in host)
            both = sum(p["a"] in r["families"] and p["b"] in r["families"] for r in host)
            self.assertEqual(p["n"], 381)
            self.assertEqual(p["observed"], both)
            self.assertAlmostEqual(p["expected"], a*b/381)
            if a*b: self.assertAlmostEqual(p["lift"], both/(a*b/381))

    def test_clusters_from_O1_only(self):
        with (EPISODE / "research/results/cluster_assignments.csv").open(newline="") as f:
            rows = {r["episode"]:r for r in csv.DictReader(f)}
        for i,r in self.records.items():
            if i not in rows:
                self.assertIsNone(r["clusters"])
                self.assertNotEqual(r["author"], "host")
            else:
                self.assertEqual(r["clusters"]["jaccard"], int(rows[i]["jaccard_k4"]))
                self.assertEqual(r["clusters"]["euclidean"], int(rows[i]["euclidean_k4"]))
                self.assertEqual(r["clusters"]["without_tree"], int(rows[i]["without_tree_k4"]))
        self.assertEqual(collections.Counter(r["clusters"]["jaccard"] for r in self.records.values() if r["clusters"]), {0:236,1:106,2:36,3:3})
        self.assertIsNone(self.data["pca"])

    def test_source_hashes_and_rebuild(self):
        for name, h in self.data["sources"].items():
            self.assertEqual(hashlib.sha256((EPISODE/name).read_bytes()).hexdigest(),h)
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)
            build.write(build.build_data(), path)
            for p in ("data/atlas.json", "index.html"):
                self.assertEqual((path/p).read_bytes(),(HERE/p).read_bytes())
        html=(HERE/"index.html").read_text()
        self.assertNotIn("__ATLAS_DATA__",html)
        self.assertNotIn("<img",html.lower())
        self.assertNotIn("<script src",html.lower())

    def test_pca_rejects_unreviewed_and_corrupt_fixture(self):
        # Synthetic test only, never placed in the atlas.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            csvfile=root/"scores.csv"
            csvfile.write_text("episode,PC1,PC2\nS01E01,1.25,-0.5\n")
            meta={"dataset_hash":self.data["datasetHash"],"status":"DRAFT","review_ref":"SYNTHETIC_TEST",
                  "source_ref":"SYNTHETIC_TEST","model":"SYNTHETIC_TEST","population":"SYNTHETIC_TEST","n":1,
                  "components":["PC1","PC2"],"eligible_ids":["S01E01"],"scores_file":csvfile.name,"scores_sha256":build.sha(csvfile)}
            manifest=root/"manifest.json"
            manifest.write_text(json.dumps(meta))
            with self.assertRaises(ValueError): build.optional_pca(manifest,self.data["datasetHash"],self.records)
            meta["status"]="REVIEWED_FOR_ATLAS"
            manifest.write_text(json.dumps(meta))
            pca=build.optional_pca(manifest,self.data["datasetHash"],self.records)
            self.assertEqual(pca["scores"]["S01E01"],{"PC1":1.25,"PC2":-0.5})
            csvfile.write_text("episode,PC1,PC2\nS01E01,nan,0\n")
            with self.assertRaises(ValueError): build.optional_pca(manifest,self.data["datasetHash"],self.records)
            meta["scores_sha256"]=build.sha(csvfile);manifest.write_text(json.dumps(meta))
            with self.assertRaises(ValueError): build.optional_pca(manifest,self.data["datasetHash"],self.records)

    def test_metadata_schema(self):
        manifest=json.loads((HERE/"manifest.json").read_text())
        self.assertEqual(manifest["source_commit"],self.data["sourceCommit"])
        schema=json.loads((EPISODE.parents[1]/"shared/templates/HUMAN_FEEDBACK_CHECKPOINT_SCHEMA.json").read_text())["properties"]["charts"]["items"]
        for chart in manifest["charts"]:
            self.assertEqual(set(schema["required"])-set(chart),set())
            self.assertLessEqual(set(chart),set(schema["properties"]))
            self.assertTrue((HERE/chart["chart_path"]).is_file())
            self.assertTrue((HERE/chart["data_source"]).is_file())


if __name__=="__main__":
    unittest.main()
