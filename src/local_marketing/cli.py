import argparse, json, sys
from . import __version__
from .core import demo, simulate, grafico_svg
from .server import serve, PORT
T={"en":("Local Marketing Simulator","net/month"),"pt":("Simulador de Marketing Local","líquido/mês"),"es":("Simulador de Marketing Local","neto/mes")}
def show(r,lang):
    name,net=T[lang]; print(f"ARA 1294 — {name} (demo, 2026-12-17)")
    for s in r["scenarios"]:
        print(f"- {s['name']:<12} clicks {s['clicks']:.0f} leads {s['leads']:.0f} sales {s['sales']:.2f} "
              f"revenue {s['revenue']:.2f} {net} {s['net_profit']:.2f} ROI {s['roi']*100:.1f}% CAC {s['cac']}")
    print("Ranking by ROI: "+" > ".join(r["ranking_by_roi"])); print(r["disclaimer"])
def main(argv=None):
    p=argparse.ArgumentParser(prog="ara1294"); p.add_argument("--version",action="store_true")
    p.add_argument("--lang",choices=["en","pt","es"],default="en")
    sub=p.add_subparsers(dest="cmd")
    for c in ["demo","serve"]: sub.add_parser(c).add_argument("--lang",choices=["en","pt","es"],default=None)
    s=sub.add_parser("simulate"); s.add_argument("file"); s.add_argument("--lang",choices=["en","pt","es"],default=None)
    g=sub.add_parser("grafico"); g.add_argument("path")
    a=p.parse_args(argv); lang=getattr(a,"lang",None) or "en"
    if a.version: print(f"ara1294 {__version__}"); return 0
    try:
        if a.cmd=="demo": show(demo(),lang)
        elif a.cmd=="simulate":
            with open(a.file,encoding="utf-8") as f: show(simulate(json.load(f)),lang)
        elif a.cmd=="grafico":
            open(a.path,"w",encoding="utf-8").write(grafico_svg()); print(a.path)
        elif a.cmd=="serve": serve(PORT)
        else: p.print_help(); return 2
    except (ValueError,OSError,json.JSONDecodeError) as e:
        print(f"error: {e}",file=sys.stderr); return 1
    return 0
