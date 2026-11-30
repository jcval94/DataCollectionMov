"""Unit/integration tests with artificial ratings only. No IMDb input, no network."""
from pathlib import Path
import unittest
import tempfile

import numpy as np
import pandas as pd

from audit import (PARENT, PLAN, require_gate, external, join, coverage, review_sample,
                   require_review, ross_frame, verify_inputs, ZERO_IDS)
from analysis import FAMILIES, CONTENT_TAGS, matrix, contrast, bh, oof, metrics, describe, interpretation

def artificial_join_inputs():
    # Invented identifiers and invented titles; no source ratings or actual crosswalk.
    ross = pd.DataFrame({"episode":[f"X{i}" for i in range(1,10)],"title":[f"Test {i}" for i in range(1,10)],
                        "season":1,"episode_number":range(1,10),"guest":0})
    eps = pd.DataFrame([{"tconst":f"tt99{i:05d}","parentTconst":PARENT,
                         "seasonNumber":"1","episodeNumber":str(i)} for i in range(1,9)])
    eps.loc[len(eps)] = ["tt8800004",PARENT,"1","4"]
    basics = pd.DataFrame([{"tconst":f"tt99{i:05d}","titleType":"tvEpisode",
                            "primaryTitle":f"Test {i}","originalTitle":f"TEST {i}",
                            "startYear":"1983","endYear":r"\N"} for i in range(1,9)])
    basics.loc[len(basics)] = [PARENT,"tvSeries","The Joy of Painting","The Joy of Painting","1983","1994"]
    basics.loc[basics.tconst.eq("tt9900003"),["primaryTitle","originalTitle"]]="different"
    ratings = pd.DataFrame([{"tconst":f"tt99{i:05d}","averageRating":"7.5","numVotes":"42"} for i in [1,3,4,5,6,7,8]])
    ratings.loc[len(ratings)] = ["tt9900005","7.5","42"]
    ratings.loc[ratings.tconst.eq("tt9900006"),"numVotes"]="0"
    ratings.loc[ratings.tconst.eq("tt9900007"),"averageRating"]="nan"
    basics=basics.loc[~basics.tconst.eq("tt9900008")]
    return ross,eps,basics,ratings

def artificial_model_data():
    rng=np.random.default_rng(88)
    n=60
    df=pd.DataFrame(rng.integers(0,2,(n,len(FAMILIES))),columns=FAMILIES)
    df["episode"]=[f"TEST-{i:03d}" for i in range(n)]
    df["season"]=np.repeat(np.arange(1,7),10)
    df["rating"]=5+1.5*df.arboles.to_numpy()+rng.normal(0,.15,n)
    df["votes"]=rng.integers(2,50,n)
    df["guest"]=0
    df["status"]="VALID"
    df["CABIN"]=rng.integers(0,2,n)
    df["WINTER"]=rng.integers(0,2,n)
    return df

TINY={**PLAN,"inner_folds":3,"elastic_alpha":[.01,.1],"elastic_l1_ratio":[.5],
      "ridge_alpha":[1],"rf_depth":[2],"rf_leaf":[5],"rf_max_features":[1.0],
      "rf_trees":8,"rf_permutation_repeats":2}

class TestGates(unittest.TestCase):
    def test_pending_gate(self):
        with self.assertRaises(PermissionError):
            require_gate({"scope":"BR-15","decision":"PENDING"},"audit_local")
        # Must deny before trying to open a nonexistent file.
        with self.assertRaises(PermissionError):
            verify_inputs(Path("/nonexistent"),{})
    def test_private_paths(self):
        with self.assertRaises(ValueError):
            external(Path(__file__))
    def test_only_ross_audit(self):
        r=ross_frame()
        self.assertEqual(len(r),403)
        self.assertEqual(int((r.guest==0).sum()),381)
        self.assertEqual(int((r.guest==1).sum()),22)
        self.assertEqual(r.season.nunique(),31)
        self.assertEqual(set(r.loc[r[list(FAMILIES)].sum(axis=1).eq(0) & r.episode.isin(ZERO_IDS),"episode"]),ZERO_IDS)
        self.assertEqual(matrix(r).shape,(403,12))
        self.assertEqual(matrix(r,"tags").shape,(403,45))

class TestJoin(unittest.TestCase):
    def test_all_statuses(self):
        joined=join(*artificial_join_inputs())
        self.assertEqual(joined.status.tolist(),["VALID","NO_RATING","TITLE_MISMATCH","AMBIGUOUS_EPISODE",
             "DUPLICATE_RATING","INVALID_RATING_OR_VOTES","INVALID_RATING_OR_VOTES",
             "BASICS_MISSING_OR_AMBIGUOUS","NO_EPISODE"])
        self.assertTrue(joined.loc[joined.status.ne("VALID"),"rating"].isna().all())
        report=coverage(joined,features=[])
        self.assertFalse(report["train_feasible"])
        self.assertEqual(report["all"]["valid"],1)
        self.assertEqual(report["host"]["n_candidates"],9)
    def test_exact_sample_required(self):
        j=join(*artificial_join_inputs())
        with self.assertRaises(PermissionError):
            require_review(j,{"confirmed_sample":[],"quarantine":[]})
        sample=review_sample(j).to_dict("records")
        sample=[{**x,"confirmed":True,"reference":"Synthetic test"} for x in sample]
        quarantine=[{"episode":x,"reason":"Synthetic discrepancy","reference":"Test"} for x in j.loc[
              ~j.status.isin(["VALID","NO_EPISODE","NO_RATING"]),"episode"]]
        require_review(j,{"confirmed_sample":sample,"quarantine":quarantine})
    def test_series_wrong(self):
        ross,e,b,r=artificial_join_inputs()
        b.loc[b.tconst.eq(PARENT),"endYear"]="1995"
        with self.assertRaises(ValueError):
            join(ross,e,b,r)
    def test_repeated_id(self):
        ross,e,b,r=artificial_join_inputs()
        e.loc[e.episodeNumber.eq("2"),"tconst"]="tt9900001"
        self.assertEqual(join(ross,e,b,r).status.iloc[0],"AMBIGUOUS_EPISODE")

class TestAnalysis(unittest.TestCase):
    def test_no_leakage_columns(self):
        df=artificial_model_data()
        for rep in ["families","expanded"]:
            x=matrix(df,rep)
            self.assertFalse({"season","episode","guest","rating","votes","title"} & set(x))
            np.testing.assert_array_equal(x,matrix(df.assign(season=123,rating=1,votes=999999),rep))
        self.assertFalse(any('FRAME' in k or k in {"GUEST","STEVE_ROSS","DIANE_ANDRE"} for k in CONTENT_TAGS))
    def test_adjusted_contrast(self):
        d=pd.DataFrame({"rating":[2.,4.,7.,9.],"season":[1,1,2,2]})
        out=contrast(d,[0,1,0,1],permutations=99,bootstrap=50,min_side=1)
        self.assertAlmostEqual(out["adjusted"],2)
        self.assertEqual(out["informative_seasons"],2)
        self.assertEqual(out["interval_95"],[2.,2.])
        self.assertEqual(contrast(d,[0,0,1,1],permutations=9,bootstrap=5,min_side=1)["status"],"NO_WITHIN_SEASON_OVERLAP")
        self.assertIsNone(contrast(d,[0,1,0,1],min_side=15)["p"])
        self.assertEqual(bh([.01,.04,None]),[.03,.06,None])
    def test_description(self):
        d=artificial_model_data()
        result=describe(d,permutations=9,bootstrap=5,min_side=3)
        self.assertEqual(len(result["motifs"]),12)
        self.assertEqual(sum(x["n"] for x in result["lake_river_classes"]),len(d))
    def test_oof_and_outer_target_isolation(self):
        d=artificial_model_data()
        pred,fold,coef,imp=oof(d,cfg=TINY)
        self.assertEqual(len(pred),len(d))
        self.assertEqual(len(fold),30)
        self.assertTrue(all(f.held_season not in f.train_seasons for f in fold.itertuples()))
        for s,g in pred.groupby("season"):
            np.testing.assert_allclose(g.B0,d.loc[d.season.ne(s),"rating"].mean())
        changed=d.copy()
        changed.loc[changed.season.eq(1),"rating"]=9.9
        pred2,fold2,_,_=oof(changed,cfg=TINY)
        names=["B0","B1","M12","M11","M12_CTX"]
        np.testing.assert_allclose(pred.loc[pred.season.eq(1),names],pred2.loc[pred2.season.eq(1),names])
        a=fold.loc[fold.held_season.eq(1),["model","params"]].to_json()
        b=fold2.loc[fold2.held_season.eq(1),["model","params"]].to_json()
        self.assertEqual(a,b)
        m=metrics(pred,bootstrap=50)
        self.assertAlmostEqual(m["scores"]["M12"]["mae"],np.abs(pred.rating-pred.M12).mean())
        self.assertAlmostEqual(m["scores"]["B0"]["skill_vs_b0"],0)
        self.assertGreater(m["scores"]["M12"]["delta_vs_b0"]["delta_mae"],0)
        c,i=interpretation(coef,imp)
        self.assertEqual(len(c),12)
        self.assertEqual(len(i),13)
    def test_constant_outcome(self):
        d=pd.DataFrame({"rating":[5.,5.],"season":[1,2],
                        **{k:[5.,5.] for k in ["B0","B1","M12","M11","M12_CTX"]}})
        m=metrics(d,bootstrap=10)
        self.assertIsNone(m["scores"]["M12"]["r2"])
        self.assertIsNone(m["scores"]["M12"]["skill_vs_b0"])

if __name__=="__main__":
    unittest.main()
