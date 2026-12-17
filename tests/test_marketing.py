import json, pathlib, re, sys, unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from local_marketing.core import simulate, demo, grafico_svg, DEMO
from local_marketing.web import HTML
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Core(unittest.TestCase):
    def test_base_math(self):
        s=simulate({"scenarios":[DEMO["scenarios"][0]]})["scenarios"][0]
        self.assertEqual((s["clicks"],s["leads"],s["sales"]), (600,48,16.8))
        self.assertEqual((s["revenue"],s["gross_profit"],s["net_profit"]),(3696,1663.2,163.2))
        self.assertAlmostEqual(s["roi"],0.1088); self.assertEqual(s["cac"],89.29)
        self.assertEqual(s["breakeven_sales"],15.15)
    def test_totals_cumulative(self):
        s=demo()["scenarios"][0]
        self.assertEqual(s["totals"]["spend"],4500); self.assertEqual(s["totals"]["net_profit"],489.6)
        self.assertEqual([c["month"] for c in s["cumulative"]],[1,2,3])
        self.assertEqual(s["cumulative"][-1]["cumulative_net"],489.6)
    def test_sensitivity(self):
        s=demo()["scenarios"][0]["sensitivity"]
        self.assertLess(s["cpc_plus_20"]["net"],163.2); self.assertLess(s["conversion_minus_20"]["net"],163.2)
        self.assertEqual(s["cpc_plus_20"]["sales"],14.0)
    def test_ranking(self): self.assertEqual(demo()["ranking_by_roi"][0],"Efficient")
    def test_validation(self):
        base=dict(DEMO["scenarios"][0])
        for bad in [dict(base,cpc=0),dict(base,conversion_rate=1.5),dict(base,close_rate=-.1),
                    dict(base,margin=2),dict(base,months=0),dict(base,budget=-1),dict(base,name="")]:
            with self.assertRaises(ValueError): simulate({"scenarios":[bad]})
        with self.assertRaises(ValueError): simulate({"scenarios":[]})
        with self.assertRaises(ValueError): simulate({})
    def test_zero_budget(self):
        s=simulate({"scenarios":[dict(DEMO["scenarios"][0],budget=0)]})["scenarios"][0]
        self.assertEqual((s["clicks"],s["roi"],s["cac"]),(0,0,None))
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("Base",grafico_svg())
    def test_example_file(self):
        data=json.loads((ROOT/"exemplo/cenarios.json").read_text())
        self.assertEqual(len(simulate(data)["scenarios"]),3)
class I18n(unittest.TestCase):
    def keys(self,lang):
        m=re.search(lang+r":\{([^}]*)\}",HTML); self.assertIsNotNone(m,lang)
        return set(re.findall(r"(\w+):\"",m.group(1)))
    def test_same_keys(self):
        self.assertEqual(self.keys("en"),self.keys("pt")); self.assertEqual(self.keys("en"),self.keys("es"))
        self.assertGreater(len(self.keys("en")),20)
    def test_selector_and_storage(self):
        for x in ['data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1294-lang"]:
            self.assertIn(x,HTML)
    def test_readmes_link(self):
        en=(ROOT/"README.md").read_text(); pt=(ROOT/"README.pt-BR.md").read_text(); es=(ROOT/"README.es.md").read_text()
        self.assertIn("README.pt-BR.md",en); self.assertIn("README.es.md",en)
        self.assertIn("README.md",pt); self.assertIn("README.md",es)
        for t in (en,pt,es): self.assertIn("assets/demo.gif",t)
if __name__=="__main__": unittest.main()
