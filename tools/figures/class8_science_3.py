"""Figures for class 8 science Ch 3, Health: The Ultimate Treasure. The dengue bar graph is drawn from the
exercise's monthly data and asserts the peak and lowest months; the immune-response chart draws a second
response that is faster and larger than the first; the antibiotic-resistance strip is computed generation by
generation (the antibiotic removes sensitive bacteria, survivors multiply)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def arrow(f, a, b, color=HELP, w=1.8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, 8), b, color=color, w=w)

@fig
def health_triangle():
    f = Fig("health_triangle")
    pts = [P(0, 0), P(240, 0), P(120, 190)]
    f.poly(pts, fill="#e8f5e9")
    f.label(P(120, -22), "physical: a body that works well", size=12, bold=True)
    f.label(P(20, 110), "mental: feeling calm,", anchor="end", size=12, bold=True); f.label(P(20, 94), "positive, able to cope", anchor="end", size=12, bold=True)
    f.label(P(220, 110), "social: good relationships,", anchor="start", size=12, bold=True); f.label(P(220, 94), "getting on with others", anchor="start", size=12, bold=True)
    f.text(P(120, 70), "health", size=16, bold=True)
    return f

ROUTES = [("through the air", "coughs and sneezes: cold, flu, TB, chickenpox, measles"),
          ("direct and indirect contact", "touching, sharing towels and cups"),
          ("food and water", "contaminated food or drinking water: cholera, typhoid, hepatitis A, worms"),
          ("vectors (insects)", "mosquitoes: malaria, dengue; houseflies carry germs to food"),
          ("animal bites", "a rabid animal: rabies")]

@fig
def spread():
    f = Fig("spread")
    f.poly([along(P(0, 0), 30 * k, 34) for k in range(12)], fill="#ffcdd2")
    f.text(P(0, 6), "infected", size=11, bold=True); f.text(P(0, -8), "person", size=11, bold=True)
    for i, (route, ex) in enumerate(ROUTES):
        y = 100 - i * 50
        arrow(f, P(38, y * 0.25), P(110, y), color="#c62828")
        f.label(P(118, y + 8), route, anchor="start", size=12, bold=True)
        f.label(P(118, y - 8), ex, anchor="start", size=11)
    return f

DENGUE = [("Jan", 10), ("Feb", 12), ("Mar", 15), ("Apr", 18), ("May", 22), ("Jun", 40),
          ("Jul", 65), ("Aug", 65), ("Sep", 65), ("Oct", 30), ("Nov", 30), ("Dec", 20)]

@fig
def dengue_bars():
    f = Fig("dengue_bars")
    K, W = 3.0, 34
    f.seg(P(0, 0), P(0, 72 * K), w=2); f.seg(P(0, 0), P(len(DENGUE) * (W + 8) + 8, 0), w=2)
    for v in range(0, 71, 10):
        f.seg(P(-4, v * K), P(0, v * K), w=1); f.label(P(-8, v * K), str(v), anchor="end", size=10)
        if v: f.seg(P(0, v * K), P(len(DENGUE) * (W + 8) + 8, v * K), color="#eceff1", w=1)
    top = max(v for _, v in DENGUE)
    for i, (m, v) in enumerate(DENGUE):
        x = 8 + i * (W + 8)
        f.poly([P(x, 0), P(x + W, 0), P(x + W, v * K), P(x, v * K)], fill="#ef5350" if v == top else "#90caf9")
        f.text(P(x + W / 2, v * K + 10), str(v), size=10, bold=True); f.text(P(x + W / 2, -12), m, size=10)
    f.label(P(-34, 36 * K), "cases", anchor="end", size=11, bold=True)
    peak = [m for m, v in DENGUE if v == top]; low = [m for m, v in DENGUE if v == min(v for _, v in DENGUE)]
    assert peak == ["Jul", "Aug", "Sep"] and low == ["Jan"] and sum(v for _, v in DENGUE) == 392
    return f

@fig
def immune_memory():
    f = Fig("immune_memory")
    K = 1.0
    f.seg(P(0, 0), P(0, 160), w=2); f.seg(P(0, 0), P(460, 0), w=2)
    first = [P(20 + t * 4, 40 * max(0, (1 - ((t - 22) / 14) ** 2))) for t in range(10, 36)]
    second = [P(250 + t * 4, 140 * max(0, (1 - ((t - 12) / 9) ** 2))) for t in range(3, 22)]
    for pts, col in ((first, "#42a5f5"), (second, "#c62828")):
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=col, w=2.6)
    assert max(p[1] for p in second) > 3 * max(p[1] for p in first)
    f.label(P(110, 56), "1st meeting: slow, small", size=11, bold=True, color="#1565c0")
    f.label(P(298, 152), "2nd meeting: fast, big", size=11, bold=True, color="#c62828")
    f.label(P(-8, 80), "amount of", anchor="end", size=11); f.label(P(-8, 64), "antibodies", anchor="end", size=11)
    f.label(P(230, -18), "time →", size=11)
    for x in (60, 262): arrow(f, P(x, -40), P(x, -6), color=INK);
    f.label(P(60, -50), "germ (or vaccine)", size=10); f.label(P(262, -50), "same germ again", size=10)
    return f

def colony(f, ox, oy, n_sens, n_res, title):
    k = 0
    for i in range(n_sens + n_res):
        x, y = ox + (i % 6) * 18, oy - (i // 6) * 18
        f.poly([P(x - 6, y - 3), P(x + 6, y - 3), P(x + 6, y + 3), P(x - 6, y + 3)], fill="#90caf9" if i < n_sens else "#ef5350")
    f.label(P(ox + 45, oy + 22), title, size=11, bold=True)

@fig
def resistance():
    f = Fig("resistance")
    sens, res = 22, 2
    stages = [("before: a few resistant (red)", sens, res)]
    sens_after = 0                                    # the antibiotic kills the sensitive ones
    stages.append(("after the antibiotic", sens_after, res))
    stages.append(("survivors multiply", 0, res * 12))
    assert stages[-1][1] == 0 and stages[-1][2] > stages[0][2]
    for i, (t, s, r) in enumerate(stages):
        colony(f, i * 200, 0, s, r, t)
        if i: arrow(f, P(i * 200 - 70, -20), P(i * 200 - 14, -20), color=INK)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
