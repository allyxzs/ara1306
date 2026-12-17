import argparse, json, sys
from .core import build_guide, chart_svg, demo_data
from .server import serve

TITLES = {"en": "ARA 1306 — Cultural Heritage Guide (demo, 2026-12-17)",
          "pt": "ARA 1306 — Guia de Patrimônio Cultural (demo, 2026-12-17)",
          "es": "ARA 1306 — Guía de Patrimonio Cultural (demo, 2026-12-17)"}
LABELS = {
    "en": ("stops", "total", "visit", "transfer", "wait", "remaining",
           "Alerts", "Narration"),
    "pt": ("paradas", "total", "visita", "deslocamento", "espera", "restam",
           "Alertas", "Narração"),
    "es": ("paradas", "total", "visita", "traslado", "espera", "quedan",
           "Alertas", "Narración"),
}


def show(result, lang="en", narration=False):
    lab = LABELS.get(lang, LABELS["en"])
    print(TITLES.get(lang, TITLES["en"]))
    for it in result["itinerary"]:
        walk = (f" +{it['transfer_before_minutes']}min walk"
                if it["transfer_before_minutes"] else "")
        print(f"{it['number']}. {it['start']}-{it['end']}  {it['name']:<16} "
              f"{it['theme']:<13} {it['duration_minutes']:>3} min  "
              f"{it['accessibility']:<8}{walk}")
        if narration:
            print(f"   {lab[7]}: {it['narration']}")
    print(f"{result['stops_selected']}/{result['stops_total']} {lab[0]} · "
          f"{lab[1]} {result['total_minutes']}/{result['budget_minutes']} min · "
          f"{lab[2]} {result['visit_minutes']} · {lab[3]} {result['transfer_minutes']} · "
          f"{lab[4]} {result['wait_minutes']} · {lab[5]} {result['remaining_minutes']} min · "
          f"{result['start_time']}->{result['end_time']}")
    if result["alerts"]:
        print(f"{lab[6]}:")
        for a in result["alerts"]:
            print(f"  ! {a['message']}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1306 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1306")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "guide", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--narration", action="store_true",
                    help="print the narration script for each stop")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(build_guide(demo_data(), a.lang), a.lang,
                 narration=a.narration)
            return 0
        if a.cmd == "guide":
            if not a.arg:
                print("usage: ara1306 guide exemplo/roteiro.json",
                      file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            show(build_guide(data, a.lang), a.lang, narration=True)
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
            return 0
        if a.cmd == "serve":
            serve()
            return 0
    except (ValueError, KeyError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 2
