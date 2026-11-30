"""Figures for class 7 science Ch 6, Adolescence. The life-stages line is drawn to scale in years, with
adolescence placed from the ages given in the notes (about 10 to 19) and asserted to start where childhood
ends and end where adulthood begins."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

STAGES = [("infancy", 0, 2, "#e1f5fe"), ("childhood", 2, 10, "#b3e5fc"), ("adolescence", 10, 19, "#ffcc80"),
          ("adulthood", 19, 60, "#c8e6c9"), ("old age", 60, 80, "#e0e0e0")]
K = 9            # px per year

@fig
def life_stages():
    f = Fig("life_stages")
    for i, (name, a, b, fill) in enumerate(STAGES):
        f.poly([P(a * K, 0), P(b * K, 0), P(b * K, 40), P(a * K, 40)], fill=fill)
        if name == "adolescence":
            f.label(P((a + b) / 2 * K, 58), "adolescence", size=13, bold=True)
            f.label(P((a + b) / 2 * K, -48), "rapid growth and change", size=11, color=HELP)
        elif name == "infancy": f.label(P(1 * K, -30), "infancy", size=11)
        else: f.text(P((a + b) / 2 * K, 20), name, size=12, bold=True)
        if i: assert STAGES[i - 1][2] == a
    for age in (0, 10, 19, 60):
        f.seg(P(age * K, 0), P(age * K, -8), w=1.4); f.text(P(age * K, -20), str(age), size=11)
    f.label(P(80 * K, -20), "age (years)", anchor="end", size=11)
    ado = [s for s in STAGES if s[0] == "adolescence"][0]
    assert (ado[1], ado[2]) == (10, 19)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
