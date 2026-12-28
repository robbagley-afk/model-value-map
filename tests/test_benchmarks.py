"""Guard the published calibration contract (no network or extra packages)."""
import copy, json, unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from refresh_public import jread, score, evaluation_cost, validate_sources, extract_js, build

class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.data=jread("model_data.json")
        self.catalog=jread("benchmark_catalog.json")
        self.spots=jread("sweetspots.json")
        self.b=self.catalog["benchmarks"]; self.s=self.data["aa_index_version"]
    def test_benchmark_unit_contract_and_ranges(self):
        from refresh_public import validate_units,UNIT_CONTRACT
        self.assertEqual(set(UNIT_CONTRACT),set(self.b))
        self.assertEqual(validate_units(self.data,self.b),[])
        for key,incorrect_unit in (("omni","%"),("index","%"),("briefcase","%"),("tb",""),("time","%")):
            catalog=copy.deepcopy(self.b);catalog[key]["unit"]=incorrect_unit
            self.assertTrue(validate_units(self.data,catalog),key)
        for key,value in (("omni",-101),("tb",101),("time",-1),("index",101),("frontierphysics",-1)):
            data=copy.deepcopy(self.data);data["aa"][0][key]=value
            self.assertTrue(validate_units(data,self.b),key)
    def test_review_coverage(self):
        validate_sources(self.data,self.catalog,self.spots)
        for k in ("hlediamond","briefcase","frontiercode","gdppdf","frontierphysics","tb_science"):
            self.assertGreaterEqual(sum(score(r,k,self.b[k],self.s) is not None for r in self.data["aa"]),self.b[k]["minimumCoverage"])
    def test_partition_never_falls_back_to_overall(self):
        r={"aa_version":self.s,"hlediamond":61.8}
        self.assertIsNone(score(r,"hlediamond_reasoning",self.b["hlediamond_reasoning"],self.s))
        self.assertEqual(score(r,"hlediamond",self.b["hlediamond"],self.s),61.8)
    def test_briefcase_missing_cost_score_only(self):
        r={"aa_version":self.s,"briefcase":1490.71,"cost":.4736,"legacy_cost":.02}
        self.assertEqual(score(r,"briefcase",self.b["briefcase"],self.s),1490.71)
        self.assertIsNone(evaluation_cost(r,"briefcase",self.b["briefcase"]))
        r["evaluation_costs"]={"briefcase":{"version":"1.0","usd_per_task":.3,"checked":"2026-12-28","source":"https://artificialanalysis.ai/evaluations/aa-briefcase"}}
        self.assertIsNone(evaluation_cost(r,"briefcase",self.b["briefcase"]))
        r["evaluation_costs"]["briefcase"]["version"]="1.1"
        self.assertEqual(evaluation_cost(r,"briefcase",self.b["briefcase"]),.3)
    def test_old_suite_hidden_from_current(self):
        r={"aa_version":"v4.3.2","hlediamond":90,"hle":42}
        self.assertIsNone(score(r,"hlediamond",self.b["hlediamond"],self.s))
        self.assertEqual(score(r,"hle",self.b["hle"],self.s),42)
    def test_coverage_regression_fails_publication_guard(self):
        d=copy.deepcopy(self.data)
        for r in d["aa"]:r.pop("hlediamond",None)
        with self.assertRaisesRegex(ValueError,"hlediamond:"):
            validate_sources(d,self.catalog,self.spots)
    def test_retired_metric_cannot_drive_recommendation(self):
        s=copy.deepcopy(self.spots)
        next(t for t in s["tasks"] if t["id"]=="knowledge")["bench"]="gdp"
        with self.assertRaisesRegex(ValueError,"Retired benchmark"):
            validate_sources(self.data,self.catalog,s)
    def test_consistent_fact_display_and_budget(self):
        t=next(t for t in self.spots["tasks"] if t["id"]=="facts")
        a=t["vendors"]["Anthropic"]; o=t["vendors"]["OpenAI"]
        self.assertIn("64.80 AA-Omniscience v1.1 Net Score",a["pick"])
        self.assertIn("37.50 AA-Omniscience v1.1 Net Score",o["pick"])
        self.assertNotIn("+37.50",o["pick"])
        self.assertEqual(a["chart"]["budget"],"Sonnet 5.6 low")
        self.assertIn("56.20 AA-Omniscience v1.1 Net Score",a["budget"])
        self.assertIn("66.77 AA-Omniscience v1.1 Net Score",a["callouts"][1])
        self.assertEqual(a["upgrade"],"n/a")
        s=copy.deepcopy(self.spots)
        next(t for t in s["tasks"] if t["id"]=="reasoning")["vendors"]["Anthropic"]["chart"]["budget"]="Haiku 5.5 high"
        with self.assertRaisesRegex(ValueError,"budget costs"):
            validate_sources(self.data,self.catalog,s)
        s=copy.deepcopy(self.spots)
        next(t for t in s["tasks"] if t["id"]=="facts")["vendors"]["Anthropic"]["budget"]="56.76666667"
        with self.assertRaisesRegex(ValueError,"unrounded display"):
            validate_sources(self.data,self.catalog,s)
    def test_generated_guidance_and_charts(self):
        from refresh_public import ROOT
        for path,text in build().items():
            self.assertEqual((ROOT/path).read_text(),text,path)
        h=(ROOT/"docs/index.html").read_text()
        self.assertEqual(extract_js(h,"CATALOG"),self.catalog)
        self.assertEqual(extract_js((ROOT/"docs/chatgpt-edu/index.html").read_text(),"METRICS"),self.b)
        self.assertEqual(extract_js(h,"DATA"),self.data)
        self.assertEqual(extract_js(h,"SPOTS"),self.spots)
        guide=jread("docs/guidance.json")
        self.assertIn(guide["revision"],(ROOT/"docs/guidance.md").read_text())
        self.assertIn(guide["revision"],(ROOT/"docs/guidance-openai.md").read_text())
        for g in extract_js(h,"SHARE")["goals"]:
            self.assertIn(guide["revision"],g["text"])
            self.assertNotIn("on historical HLE v4.3.2",g["text"])
            self.assertNotIn("Elo on historical GDPval v4.3.2",g["text"])
if __name__=="__main__": unittest.main()
