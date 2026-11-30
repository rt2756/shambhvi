"""Figures for class 8 science Ch 1, Exploring the Investigative World of Science. The puri plan lists the
things we can change, the ones we keep the same in one test, and what we observe; it asserts a fair test
changes exactly one thing. The estimate figure draws a 1 mm cube holding sand grains 0.5 mm across and
checks the count (2 x 2 x 2 = 8 per cubic millimetre) used in the notes."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def panel(f, x, title, items, fill, w=190):
    h = 34 + 22 * len(items)
    f.poly([P(x, 0), P(x + w, 0), P(x + w, -h), P(x, -h)], fill=fill)
    f.label(P(x + w / 2, -18), title, size=13, bold=True)
    for i, it in enumerate(items): f.label(P(x + 12, -42 - 22 * i), it, anchor="start", size=12)

CAN_CHANGE = ["thickness of the dough", "size of the circle", "kind of flour (atta, maida)", "temperature of the oil", "how it is dropped in"]
TEST = "temperature of the oil"
OBSERVE = ["does it puff? (yes/no)", "time to puff (seconds)", "is one side thin?", "splatter, smell, smoke"]

@fig
def puri_plan():
    f = Fig("puri_plan")
    keep = [c for c in CAN_CHANGE if c != TEST]
    assert len(CAN_CHANGE) - len(keep) == 1                 # a fair test changes exactly one thing
    panel(f, 0, "change ONE thing", [TEST, "(very hot / hot / warm)"], "#ffe0b2")
    panel(f, 220, "keep the SAME", keep, "#c8e6c9", w=210)
    panel(f, 460, "observe / measure", OBSERVE, "#bbdefb")
    for x in (195, 435):
        f.seg(P(x, -40), P(x + 20, -40), color=HELP, w=2); [f.seg(along(P(x + 20, -40), 180 + 25 * s, 8), P(x + 20, -40), color=HELP, w=2) for s in (1, -1)]
    f.label(P(325, 22), "a plan for testing what makes a puri puff", size=13, bold=True)
    return f

@fig
def sand_cube():
    f = Fig("sand_cube")
    K = 160                                    # 1 mm drawn as 160 px
    d = 0.5                                    # grain size in mm
    n = round(1 / d)
    assert n ** 3 == 8
    f.poly([P(0, 0), P(K, 0), P(K, K), P(0, K)], fill="#fff8e1")
    off = P(K * 0.35, K * 0.35)
    f.poly([P(0, K), P(K, K), add(P(K, K), off), add(P(0, K), off)], fill="#fff3c4")
    f.poly([P(K, 0), add(P(K, 0), off), add(P(K, K), off), P(K, K)], fill="#ffecb3")
    for i in range(n):
        for j in range(n):
            f.poly([along(P(K * d * (i + 0.5), K * d * (j + 0.5)), 30 * k, K * d * 0.45) for k in range(12)], fill="#e0b46c")
    f.label(P(K / 2, -18), "1 mm", size=12, bold=True); f.label(P(-14, K / 2), "1 mm", anchor="end", size=12, bold=True)
    f.label(P(K + 70, K * 0.6), "2 grains along each edge", anchor="start", size=12)
    f.label(P(K + 70, K * 0.6 - 20), "2 × 2 × 2 = 8 grains in 1 mm³", anchor="start", size=12, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
