import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from heritage_guide.core import (build_guide, chart_svg, demo_data,
                                 fmt_time, narration, normalize_stop,
                                 parse_time)
from heritage_guide.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def i18n_keys(block):
    m = re.search(block + r":\{(.*?)\}", PAGE, re.S)
    assert m, block
    return set(re.findall(r"(\w+):\"", m.group(1)))


class TestGuide(unittest.TestCase):
    def test_demo_totals(self):
        r = build_guide(demo_data())
        self.assertEqual(r["stops_selected"], 5)
        self.assertEqual(r["stops_total"], 7)
        self.assertEqual(r["total_minutes"], 157)
        self.assertEqual(r["visit_minutes"], 125)
        self.assertEqual(r["transfer_minutes"], 32)
        self.assertEqual(r["remaining_minutes"], 23)
        self.assertEqual(r["itinerary"][0]["name"], "Bronze Gate")
        self.assertEqual(r["end_time"], "11:37")
        self.assertLessEqual(r["total_minutes"], r["budget_minutes"])

    def test_order_and_times(self):
        r = build_guide(demo_data())
        starts = [parse_time(s["start"]) for s in r["itinerary"]]
        self.assertEqual(starts, sorted(starts))
        for s in r["itinerary"]:
            self.assertEqual(parse_time(s["end"]) - parse_time(s["start"]),
                             s["duration_minutes"])
            self.assertGreaterEqual(parse_time(s["start"]),
                                    parse_time(s["opening_hours"].split("-")[0]))

    def test_budget_selection_and_skipped(self):
        r = build_guide(demo_data())
        skipped = {s["id"] for s in r["skipped"]}
        self.assertEqual(skipped, {"clock-tower", "old-theatre"})
        self.assertTrue(all(s["reason"] == "budget" for s in r["skipped"]))
        small = build_guide({"budget_minutes": 30, "stops": demo_data()["stops"]})
        self.assertEqual(small["stops_selected"], 1)
        self.assertLessEqual(small["total_minutes"], 30)

    def test_closing_time_skip(self):
        data = {"budget_minutes": 600, "start_time": "16:30",
                "transfer_minutes": 0,
                "stops": [{"id": "a", "name": "Late Museum", "theme": "memory",
                           "duration_minutes": 60, "story": "x",
                           "accessibility": "full",
                           "opening_hours": "09:00-17:00", "priority": 5},
                          {"id": "b", "name": "Night Garden", "theme": "landscape",
                           "duration_minutes": 30, "story": "y",
                           "accessibility": "full",
                           "opening_hours": "09:00-20:00", "priority": 3}]}
        r = build_guide(data)
        self.assertEqual([s["id"] for s in r["itinerary"]], ["b"])
        self.assertEqual(r["skipped"][0]["reason"], "closing")

    def test_wait_for_opening(self):
        data = {"budget_minutes": 180, "start_time": "08:00",
                "transfer_minutes": 5,
                "stops": [{"id": "a", "name": "Archive", "theme": "memory",
                           "duration_minutes": 20, "story": "letters",
                           "accessibility": "limited",
                           "opening_hours": "09:00-15:00", "priority": 5}]}
        r = build_guide(data)
        self.assertEqual(r["itinerary"][0]["wait_minutes"], 60)
        self.assertEqual(r["wait_minutes"], 60)
        self.assertIn("long_wait", {a["code"] for a in r["alerts"]})

    def test_alerts_accessibility(self):
        r = build_guide(demo_data())
        codes = {(a["code"], a["stop_id"]) for a in r["alerts"]}
        self.assertIn(("accessibility", "archive-house"), codes)
        self.assertIn(("accessibility_partial", "garden-court"), codes)
        for a in r["alerts"]:
            self.assertEqual(set(a["messages"]), {"en", "pt", "es"})

    def test_narration_trilingual(self):
        r = build_guide(demo_data())
        first = r["itinerary"][0]
        self.assertEqual(set(first["narrations"]), {"en", "pt", "es"})
        self.assertIn("Stop 1: Bronze Gate", first["narrations"]["en"])
        self.assertIn("Parada 1: Bronze Gate", first["narrations"]["pt"])
        self.assertIn("Parada 1: Bronze Gate", first["narrations"]["es"])
        self.assertIn("Step-free", first["narrations"]["en"])
        self.assertIn("sem degraus", first["narrations"]["pt"])
        self.assertIn("sin escalones", first["narrations"]["es"])
        rpt = build_guide(demo_data(), "pt")
        self.assertEqual(rpt["itinerary"][0]["narration"],
                         first["narrations"]["pt"])

    def test_portuguese_aliases(self):
        with open(os.path.join(ROOT, "exemplo/roteiro.json"),
                  encoding="utf-8") as fh:
            r = build_guide(json.load(fh), "pt")
        self.assertGreaterEqual(r["stops_selected"], 3)
        self.assertLessEqual(r["total_minutes"], 150)
        names = [s["name"] for s in r["itinerary"]]
        self.assertIn("Portão de Bronze", names)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            build_guide({"stops": []})
        with self.assertRaises(ValueError):
            build_guide({"stops": [{"id": "x", "duration_minutes": 10}]})
        with self.assertRaises(ValueError):
            build_guide({"stops": [{"id": "x", "name": "A",
                                    "duration_minutes": 0}]})
        with self.assertRaises(ValueError):
            build_guide({"stops": [{"id": "x", "name": "A",
                                    "duration_minutes": 10,
                                    "accessibility": "teleport"}]})
        dup = [{"id": "x", "name": "A", "duration_minutes": 10},
               {"id": "x", "name": "B", "duration_minutes": 10}]
        with self.assertRaises(ValueError):
            build_guide({"stops": dup})
        with self.assertRaises(ValueError):
            parse_time("25:99")
        self.assertEqual(fmt_time(parse_time("09:30")), "09:30")

    def test_normalize_defaults(self):
        s = normalize_stop({"name": "Solo", "duration_minutes": 15})
        self.assertEqual(s["accessibility"], "full")
        self.assertEqual(s["opening_hours"], "00:00-23:59")

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        svg = chart_svg()
        self.assertIn("Bronze Gate", svg)
        self.assertIn("budget 180 min", svg)

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1306-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        en, pt, es = i18n_keys("en"), i18n_keys("pt"), i18n_keys("es")
        self.assertEqual(en, pt)
        self.assertEqual(en, es)
        self.assertGreaterEqual(len(en), 20)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "13060"]:
                self.assertIn(link, txt, f)


if __name__ == "__main__":
    unittest.main()
