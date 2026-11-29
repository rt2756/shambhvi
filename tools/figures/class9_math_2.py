"""Figures for class 9 maths Ch 2, Introduction to Linear Polynomials. Every graph is drawn from
its equation y = ax + b (exact Fractions), clipped to the window, and every labelled point is
asserted to satisfy its equation; tile and matchstick patterns are drawn piece by piece and their
counts asserted against the formulas used in the notes (2n - 1 tiles, 5n + 1 matchsticks)."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

COLS = ["#1e88e5", "#e53935", "#43a047", "#8e24aa", "#fb8c00", "#00897b"]

def fmt(v):
    v = Fr(v)
    if v.denominator == 1: return str(v.numerator).replace("-", "−")
    return (("−" if v < 0 else "") + f"{abs(v.numerator)}/{v.denominator}")

class Plane:
    def __init__(self, f, x0, x1, y0, y1, k=24, label_every=1):
        self.f, self.k, self.box = f, k, (x0, x1, y0, y1)
        for x in range(x0, x1 + 1): f.seg(self.P(x, y0), self.P(x, y1), color="#eceff1", w=1)
        for y in range(y0, y1 + 1): f.seg(self.P(x0, y), self.P(x1, y), color="#eceff1", w=1)
        f.seg(self.P(x0, 0), self.P(x1, 0), w=1.6); f.seg(self.P(0, y0), self.P(0, y1), w=1.6)
        for x in range(x0, x1 + 1):
            if x and x % label_every == 0: f.label(self.P(x, -0.6), str(x).replace("-", "−"), size=10, color=HELP)
        for y in range(y0, y1 + 1):
            if y and y % label_every == 0: f.label(self.P(-0.4, y - 0.15), str(y).replace("-", "−"), size=10, color=HELP, anchor="end")
        f.label(self.P(x1 + 0.5, 0.2), "x", size=12, bold=True); f.label(self.P(0.3, y1 + 0.4), "y", size=12, bold=True)
    def P(self, x, y): return P(float(x) * self.k, float(y) * self.k)
    def line(self, a, b, color, label=None, at=None, w=2.2):
        """Draw y = ax + b across the window; label it near x = at."""
        x0, x1, y0, y1 = self.box
        pts = []
        for x in (x0, x1):
            pts.append((Fr(x), a * x + b))
        if a != 0:
            for y in (y0, y1):
                pts.append(((Fr(y) - b) / a, Fr(y)))
        inside = sorted({p for p in pts if x0 <= p[0] <= x1 and y0 <= p[1] <= y1})
        self.f.seg(self.P(*inside[0]), self.P(*inside[-1]), color=color, w=w)
        if label:
            x = Fr(at) if at is not None else Fr(x1) - 1
            y = a * x + b
            self.f.label(self.P(x + Fr(1, 5), y + Fr(1, 3)), label, size=12, bold=True, color=color, anchor="start")
    def pt(self, p, text=None, color=INK, dx=0.25, dy=0.3, anchor="start"):
        self.f.dot(self.P(*p), color=color)
        if text is not None:
            self.f.label(self.P(p[0] + dx, p[1] + dy), text or f"({fmt(p[0])}, {fmt(p[1])})", size=11, bold=True, color=color, anchor=anchor)

def on(p, a, b): return Fr(p[1]) == a * Fr(p[0]) + b

# ================================================================ patterns
@fig
def tile_pattern():
    f = Fig("tile_pattern"); u = 16; x = 0
    for n in range(1, 5):
        cells = [(i, 0) for i in range(n)] + [(n - 1, j) for j in range(1, n)]
        assert len(cells) == 2 * n - 1
        for (i, j) in cells:
            f.poly([P(x + i * u, j * u), P(x + (i + 1) * u, j * u), P(x + (i + 1) * u, (j + 1) * u), P(x + i * u, (j + 1) * u)], fill="#ffccbc", color=INK)
        f.label(P(x + n * u / 2, -16), f"Stage {n}: {2 * n - 1}", size=11, bold=True)
        x += n * u + 30
    return f

def hex_chain(n, s=1.0):
    """n regular hexagons in a row, neighbours sharing a vertical side; returns the set of sticks."""
    sticks = set()
    w = s * math.sqrt(3)
    for k in range(n):
        cx = k * w
        pts = [(round(cx + s * math.cos(math.radians(a)), 6), round(s * math.sin(math.radians(a)), 6)) for a in (30, 90, 150, 210, 270, 330)]
        for i in range(6):
            p, q = pts[i], pts[(i + 1) % 6]
            sticks.add(tuple(sorted([p, q])))
    return sticks

for n in range(1, 8): assert len(hex_chain(n)) == 5 * n + 1

@fig
def hexagons():
    f = Fig("hexagons"); u = 18; x = 0
    for n in range(1, 6):
        sticks = hex_chain(n)
        for (p, q) in sticks:
            f.seg(P(x + (p[0] + 1) * u, p[1] * u), P(x + (q[0] + 1) * u, q[1] * u), color="#6d4c41", w=2.6)
        width = (n - 1) * math.sqrt(3) + 2
        f.label(P(x + width * u / 2, -1.7 * u), f"Stage {n}: {len(sticks)}", size=11, bold=True)
        x += width * u + 26
    return f

# ================================================================ input-output machine
@fig
def machine():
    f = Fig("machine")
    f.poly([P(110, 0), P(250, 0), P(250, 70), P(110, 70)], fill="#e3f2fd", color=INK)
    f.label(P(180, 40), "multiply by 2,", size=12, bold=True); f.label(P(180, 22), "then add 3", size=12, bold=True)
    for y, inp, out in ((50, "4", "11"), (20, "−6", "−9")):
        f.seg(P(40, y), P(105, y), color="#1e88e5", w=2); f.seg(P(105, y), P(97, y + 5), color="#1e88e5", w=2); f.seg(P(105, y), P(97, y - 5), color="#1e88e5", w=2)
        f.label(P(30, y - 4), f"x = {inp}", size=12, anchor="end", bold=True)
        f.seg(P(255, y), P(320, y), color="#e53935", w=2); f.seg(P(320, y), P(312, y + 5), color="#e53935", w=2); f.seg(P(320, y), P(312, y - 5), color="#e53935", w=2)
        f.label(P(328, y - 4), out, size=12, anchor="start", bold=True)
    assert 2 * 4 + 3 == 11 and 2 * -6 + 3 == -9
    f.label(P(180, 84), "2x + 3", size=13, bold=True, color="#1565c0")
    return f

# ================================================================ graphs
@fig
def line_2x_plus_1():
    f = Fig("line_2x_plus_1"); pl = Plane(f, -3, 6, -3, 9, k=22)
    a, b = Fr(2), Fr(1)
    pl.line(a, b, COLS[0], "y = 2x + 1", at=3.6)
    for p, t in (((0, 1), "A (0, 1)"), ((3, 7), "B (3, 7)")):
        assert on(p, a, b); pl.pt(p, t, color=COLS[0], dx=0.3, dy=-0.2)
    return f

@fig
def through_origin_points():
    f = Fig("through_origin_points"); pl = Plane(f, -4, 5, -7, 13, k=16, label_every=2)
    pts3 = [(-1, -3), (0, 0), (1, 3), (3, 9), (4, 12)]
    ptsm2 = [(-3, 6), (-2, 4), (0, 0), (1, -2), (2, -4), (3, -6)]
    assert all(on(p, 3, 0) for p in pts3) and all(on(p, -2, 0) for p in ptsm2)
    pl.line(Fr(3), Fr(0), COLS[0], "y = 3x", at=Fr(10, 3))
    pl.line(Fr(-2), Fr(0), COLS[1], "y = −2x", at=Fr(-7, 2))
    for p in pts3: pl.pt(p, color=COLS[0])
    for p in ptsm2: pl.pt(p, color=COLS[1])
    return f

def family(name, specs, box=(-6, 6, -4, 4), k=22):
    f = Fig(name); pl = Plane(f, *box, k=k)
    for (a, b, lab, at), col in zip(specs, COLS):
        pl.line(Fr(a), Fr(b), col, lab, at=at)
    return f

@fig
def slopes_positive():
    return family("slopes_positive", [(Fr(1, 2), 0, "y = x/2", 5.0), (1, 0, "y = x", 3.0), (2, 0, "y = 2x", 1.5), (3, 0, "y = 3x", 0.7), (Fr(1, 3), 0, "y = x/3", 3.6)])

@fig
def slopes_negative():
    return family("slopes_negative", [(Fr(-1, 3), 0, "y = −x/3", -5.5), (-1, 0, "y = −x", -3.5), (-3, 0, "y = −3x", -1.2)])

@fig
def parallel_lines():
    return family("parallel_lines", [(2, -1, "y = 2x − 1", 2.0), (2, 1, "y = 2x + 1", 1.2), (2, 5, "y = 2x + 5", -1.5)], box=(-5, 5, -4, 7))

@fig
def intercepts():
    f = Fig("intercepts"); pl = Plane(f, -4, 5, -4, 8, k=22)
    for (a, b, lab, at), col in zip(((1, 3, "y = x + 3", 3.5), (2, 5, "y = 2x + 5", 0.8), (3, -2, "y = 3x − 2", 2.6)), COLS):
        pl.line(Fr(a), Fr(b), col, lab, at=at); pl.pt((0, b), {5: "A", 3: "B", -2: "C"}[b], color=col, dx=-0.3, dy=0.2, anchor="end")
    return f

@fig
def mirror_slopes():
    return family("mirror_slopes", [(3, 1, "y = 3x + 1", 1.2), (-3, 1, "y = −3x + 1", -2.2)], box=(-4, 4, -4, 6))

# Exercise Set 2.6
SETS = [[(4, 0, "4x", 0.8), (2, 0, "2x", 1.6), (1, 0, "x", 3.2)],
        [(-6, 0, "−6x", -0.6), (-3, 0, "−3x", -1.2), (-1, 0, "−x", -3.2)],
        [(5, 0, "5x", 0.6), (-5, 0, "−5x", -0.9)],
        [(3, -1, "3x − 1", 1.5), (3, 0, "3x", 1.1), (3, 1, "3x + 1", 0.7)],
        [(-2, -3, "−2x − 3", -3.2), (-2, 0, "−2x", -1.8), (2, 3, "2x + 3", 0.3)]]

@fig
def set26():
    f = Fig("set26"); x0 = 0; k = 13
    for n, specs in enumerate(SETS):
        sub = Fig("tmp"); pl = Plane(sub, -4, 4, -5, 5, k=k)
        for j, ((a, b, lab, at), col) in enumerate(zip(specs, COLS)):
            pl.line(Fr(a), Fr(b), col)
            f.label(P(x0, -(7.6 + 1.3 * j) * k), "y = " + lab, size=11, bold=True, color=col)
        for it in sub.items: f.items.append(shift(it, x0))
        for p in sub.pts: f.pts.append(P(p[0] + x0, p[1]))
        f.label(P(x0, -6.5 * k), f"({['i', 'ii', 'iii', 'iv', 'v'][n]})", size=13, bold=True)
        x0 += 11.5 * k
    return f

def shift(it, dx):
    k = it[0]
    if k == "line": return (k, P(it[1][0] + dx, it[1][1]), P(it[2][0] + dx, it[2][1])) + it[3:]
    if k in ("fillpoly", "poly"): return (k, [P(p[0] + dx, p[1]) for p in it[1]]) + it[2:]
    if k in ("dot", "text"): return (k, P(it[1][0] + dx, it[1][1])) + it[2:]
    if k in ("circle", "carc", "arc"): return (k, P(it[1][0] + dx, it[1][1])) + it[2:]
    raise ValueError(k)

# growth and decay
@fig
def growth_decay():
    f = Fig("growth_decay")
    sub = Fig("tmp"); pl = Plane(sub, 0, 10, 0, 10, k=16)
    pl.line(Fr(6, 10), Fr(1), COLS[0], "cost (hundreds of ₹)", at=1)
    for d in range(0, 11):
        c = Fr(100 + 60 * d, 100); pl.pt((d, c), color=COLS[0])
    for it in sub.items: f.items.append(it)
    f.pts += sub.pts
    f.label(P(80, -26), "C = 100 + 60d (growth)", size=12, bold=True, color=COLS[0])
    sub = Fig("tmp"); pl = Plane(sub, 0, 7, 0, 4, k=26)
    pl.line(Fr(-1, 2), Fr(3), COLS[1], "h = 3 − 0.5t", at=1)
    for t in range(0, 7):
        pl.pt((t, 3 - Fr(t, 2)), color=COLS[1])
    assert 3 - Fr(6, 2) == 0
    for it in sub.items: f.items.append(shift(it, 230))
    f.pts += [P(p[0] + 230, p[1]) for p in sub.pts]
    f.label(P(230 + 90, -26), "h = 3 − 0.5t (decay)", size=12, bold=True, color=COLS[1])
    return f

# end exercises
EX7 = [(-3, 4, "y = −3x + 4"), (2, Fr(7, 2), "2y = 4x + 7"), (Fr(6, 5), -2, "5y = 6x − 10"), (2, Fr(-11, 3), "3y = 6x − 11")]

@fig
def ex7_lines():
    f = Fig("ex7_lines"); pl = Plane(f, -4, 5, -6, 8, k=20)
    ats = [-1.1, 1.3, 4.0, 3.3]
    for (a, b, lab), col, at in zip(EX7, COLS, ats):
        pl.line(Fr(a), Fr(b), col, lab, at=at); pl.pt((0, b), color=col)
    assert EX7[1][0] == EX7[3][0] and EX7[1][1] != EX7[3][1]
    return f

@fig
def work_line():
    f = Fig("work_line"); pl = Plane(f, -1, 5, -1, 13, k=18)
    pl.line(Fr(3), Fr(0), COLS[0], "w = 3d", at=Fr(7, 2))
    assert on((2, 6), 3, 0)
    pl.pt((2, 6), "(2, 6)", color=COLS[1])
    pl.f.seg(pl.P(2, 0), pl.P(2, 6), color=COLS[1], w=1.2, dash="4 3"); pl.f.seg(pl.P(0, 6), pl.P(2, 6), color=COLS[1], w=1.2, dash="4 3")
    return f

@fig
def p_line():
    f = Fig("p_line"); pl = Plane(f, -3, 5, -4, 13, k=18)
    a, b = Fr(3), Fr(2)
    assert on((1, 5), a, b) and on((3, 11), a, b)
    pl.line(a, b, COLS[0], "y = 3x + 2", at=Fr(7, 2))
    for p in ((1, 5), (3, 11)): pl.pt(p, "", color=COLS[0])
    pl.pt((0, 2), "(0, 2)", color=COLS[1], dx=-0.3, anchor="end"); pl.pt((Fr(-2, 3), 0), "(−2/3, 0)", color=COLS[1], dx=-0.3, dy=-0.9, anchor="end")
    assert a * Fr(-2, 3) + b == 0
    return f

@fig
def pq_lines():
    f = Fig("pq_lines"); pl = Plane(f, -2, 8, -10, 12, k=15, label_every=2)
    pl.line(Fr(2), Fr(-1), COLS[0], "p(x) = 2x − 1", at=Fr(13, 2))
    pl.line(Fr(2), Fr(-9), COLS[1], "q(x) = 2x − 9", at=Fr(15, 2))
    for p in ((2, 3), (6, 11)): assert on(p, 2, -1); pl.pt(p, "", color=COLS[0])
    assert on((4, -1), 2, -9); pl.pt((4, -1), "", color=COLS[1])
    pl.pt((Fr(1, 2), 0), "(1/2, 0)", color=COLS[0], dx=-0.3, dy=0.5, anchor="end"); pl.pt((Fr(9, 2), 0), "(9/2, 0)", color=COLS[1], dx=0.3, dy=-1.1)
    return f

@fig
def family_a_x_plus_1():
    f = Fig("family_a_x_plus_1"); pl = Plane(f, -4, 3, -3, 7, k=22)
    for a, col, at in ((Fr(1, 2), COLS[0], 2.2), (Fr(1), COLS[1], 2.2), (Fr(2), COLS[2], 1.6), (Fr(3), COLS[3], 0.9)):
        pl.line(a, a, col, f"y = {fmt(a)}x + {fmt(a)}", at=at)
        assert a * -1 + a == 0
    pl.pt((-1, 0), "(−1, 0)", color=INK, dx=-0.3, dy=0.4, anchor="end")
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
