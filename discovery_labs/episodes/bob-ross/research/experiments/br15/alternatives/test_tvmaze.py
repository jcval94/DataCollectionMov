"""Tests on small fictional responses; no live calls in test suite."""
import unittest
from audit_tvmaze import run

def inputs():
    show={"id":7222,"name":"The Joy of Painting","premiered":"1983-01-11",
          "ended":"1994-05-17","rating":{"average":7.1}}
    cat=[{"EPISODE":f"S01E{i:02}","TITLE":f"Fiction {i}","GUEST":"0"}
         for i in range(1,5)]
    eps=[{"id":i,"name":f"Fiction {i}","season":1,"number":i,"type":"regular",
          "rating":{"average":None}} for i in range(1,5)]
    return cat,show,eps

class Tests(unittest.TestCase):
    def test_no_rating_never_zero(self):
        s,l=run(*inputs())
        self.assertEqual(s["source_rating_null"],4)
        self.assertEqual(s["valid_host_ratings"],0)
        self.assertEqual(s["train_status"],"BLOCKED_NO_EPISODE_TARGET")
        self.assertTrue(all(x["rating_average"] is None for x in l))
        self.assertFalse(s["models_executed"])
    def test_title_mismatch_quarantine_even_with_rating(self):
        c,s,e=inputs()
        e[0]["name"]="Different"
        e[0]["rating"]["average"]=8
        out,links=run(c,s,e)
        self.assertEqual(links[0]["status"],"TITLE_MISMATCH")
        self.assertEqual(out["source_valid_numeric_ratings"],1)
        self.assertEqual(out["valid_host_ratings"],0)
    def test_season_position_and_ratings(self):
        c,s,e=inputs()
        e[0]["rating"]["average"]=8
        e[1]["rating"]["average"]=0
        e.pop()
        out,links=run(c,s,e)
        self.assertEqual([r["status"] for r in links],["VALID","INVALID_RATING","NO_RATING","NO_EPISODE"])
        self.assertEqual(out["valid_host_ratings"],1)
        self.assertFalse(out["numeric_coverage_gate"])
        self.assertFalse(out["vote_count_available"])
    def test_series_identity(self):
        c,s,e=inputs(); s["id"]=999
        with self.assertRaises(ValueError):
            run(c,s,e)
    def test_duplicate_ids(self):
        c,s,e=inputs(); e[1]["id"]=e[0]["id"]
        with self.assertRaises(ValueError):
            run(c,s,e)
    def test_duplicate_position_quarantined(self):
        c,s,e=inputs(); e[1]["number"]=e[0]["number"]
        out,links=run(c,s,e)
        self.assertEqual(links[0]["status"],"AMBIGUOUS_KEY")
        self.assertEqual(links[1]["status"],"NO_EPISODE")

if __name__=="__main__":
    unittest.main()
