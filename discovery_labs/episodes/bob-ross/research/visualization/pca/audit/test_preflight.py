from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
import preflight as p

class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(p.PLAN.read_text())
        self.tags = list(self.plan["excluded"]) + [x for g in self.plan["groups"].values() for x in g] + self.plan["singletons"]

    def test_real_schema_only(self):
        result = p.preflight()
        self.assertEqual(result["pca_models_fitted"],0)
        self.assertFalse(result["outputs_released"])
        self.assertEqual(result["planned_columns_before_constant_duplicate_filter"],{"reduced_with_frame":27,"reduced_without_frame":26})

    def test_manifest(self):
        self.assertEqual(p.build_manifest(),json.loads((p.HERE/"preflight_manifest.json").read_text()))

    def test_source_groups_disjoint_and_snow(self):
        p.validate_plan(self.plan,self.tags)
        d = p.definitions(self.plan,"reduced_with_frame")
        flags = dict.fromkeys(self.tags,0)
        flags["SNOWY_MOUNTAIN"]=1
        flags["TREE"]=flags["TREES"]=1
        flags["OVAL_FRAME"]=1
        v = p.encode_flags(flags,d)
        self.assertEqual(v["MOUNTAIN_ANY"],1)
        self.assertEqual(v["SNOW_WINTER_ANY"],0)
        self.assertEqual(v["TREE_ANY"],1)
        self.assertEqual(v["FRAME_ANY"],1)
        self.assertNotIn("FRAME_ANY",p.definitions(self.plan,"reduced_without_frame"))

    def test_detect_shared_flag_and_omission(self):
        plan = deepcopy(self.plan)
        plan["groups"]["SNOW_WINTER_ANY"].append("SNOWY_MOUNTAIN")
        with self.assertRaisesRegex(ValueError,"classified once"):
            p.validate_plan(plan,self.tags)
        plan = deepcopy(self.plan)
        plan["singletons"].remove("RIVER")
        with self.assertRaisesRegex(ValueError,"classified once"):
            p.validate_plan(plan,self.tags)

    def test_excluded_and_nonbinary_flags(self):
        d = p.definitions(self.plan,"reduced_with_frame")
        flags = dict.fromkeys(self.tags,0)
        for k in self.plan["excluded"]: flags[k]=1
        self.assertEqual(sum(p.encode_flags(flags,d).values()),0)
        flags["TREE"]=2
        with self.assertRaisesRegex(ValueError,"non-binary"):
            p.encode_flags(flags,d)

    def test_recovery_requires_exact_bytes_and_all_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            expected={"a.csv":p.sha(b"raw\n"),"b.json":p.sha(b"{}\n")}
            (root/"a.csv").write_bytes(b"raw\n")
            self.assertEqual(p.verify_originals(root,expected)["missing"],["b.json"])
            (root/"b.json").write_bytes(b"{}")
            self.assertEqual(p.verify_originals(root,expected)["mismatched"],["b.json"])
            (root/"b.json").write_bytes(b"{}\n")
            self.assertEqual(p.verify_originals(root,expected)["status"],"ALL_EXPECTED_BYTES_MATCH")
            self.assertFalse(p.verify_originals(root,expected)["scientific_approval"])
            (root/"extra.csv").write_text("extra")
            self.assertEqual(p.verify_originals(root,expected)["unexpected"],["extra.csv"])

    def test_recovery_unsafe_manifest_and_symlink(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            with self.assertRaisesRegex(ValueError,"Unsafe"):
                p.verify_originals(root,{"../evil":p.sha(b"x")})
            (root/"a.csv").symlink_to("/dev/null")
            self.assertEqual(p.verify_originals(root,{"a.csv":p.sha(b"")})["mismatched"],["a.csv"])

if __name__=="__main__":
    unittest.main()
