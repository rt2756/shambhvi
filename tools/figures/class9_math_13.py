"""Figures for class 9 maths Ch 13, Two Variables, One Line (Ganita Manjari Part II). Every line is
drawn from its equation ax + by = c with exact Fractions and clipped to the window; every labelled
point is asserted to satisfy its equation(s); slopes written on figures are asserted as rise / run;
intersection points are solved exactly and asserted to lie on both lines; puzzle and word-problem
pictures assert the numbers used in the answers."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE, PURPLE, TEAL = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#8e24aa", "#00897b"
COLS = [BLUE, RED, GREEN, PURPLE, ORANGE, TEAL]

def fmt(v):
    v = Fr(v)
    if v.denominator == 1: return str(v.numerator).replace("-", "−")
    return ("−" if v < 0 else "") + f"{abs(v.numerator)}/{v.denominator}"

def on(p, a, b, c):
    """Does point p satisfy ax + by = c exactly?"""
    return Fr(a) * Fr(p[0]) + Fr(b) * Fr(p[1]) == Fr(c)

def solve(l1, l2):
    """Exact solution of a1x + b1y = c1, a2x + b2y = c2 (unique case)."""
    (a1, b1, c1), (a2, b2, c2) = [tuple(map(Fr, l)) for l in (l1, l2)]
    d = a1 * b2 - a2 * b1
    assert d != 0
    return ((c1 * b2 - c2 * b1) / d, (a1 * c2 - a2 * c1) / d)

class Plane:
    """Squared paper with axes. kx, ky = pixels per unit; grid every `step` units, numbers every `every` units."""
    def __init__(self, f, x0, x1, y0, y1, k=22, ky=None, step=1, every=1, xname="x", yname="y", ox=0, oy=0):
        self.f, self.kx, self.ky, self.box = f, k, ky or k, (Fr(x0), Fr(x1), Fr(y0), Fr(y1))
        self.ox, self.oy = ox, oy
        g = Fr(step)
        x = Fr(x0)
        while x <= x1:
            f.seg(self.P(x, y0), self.P(x, y1), color="#eceff1", w=1); x += g
        y = Fr(y0)
        while y <= y1:
            f.seg(self.P(x0, y), self.P(x1, y), color="#eceff1", w=1); y += g
        f.seg(self.P(x0, 0), self.P(x1, 0), w=1.6); f.seg(self.P(0, y0), self.P(0, y1), w=1.6)
        e = Fr(every)
        x = (Fr(x0) // e) * e
        while x <= x1:
            if x and x >= x0: f.label(add(self.P(x, 0), (0, -11)), fmt(x), size=10, color=HELP)
            x += e
        y = (Fr(y0) // e) * e
        while y <= y1:
            if y and y >= y0: f.label(add(self.P(0, y), (-5, -1)), fmt(y), size=10, color=HELP, anchor="end")
            y += e
        f.label(add(self.P(x1, 0), (12, 4)), xname, size=12, bold=True, anchor="start" if len(xname) > 1 else "middle")
        f.label(add(self.P(0, y1), (0, 12)), yname, size=12, bold=True)
    def P(self, x, y): return P(float(x) * self.kx + self.ox, float(y) * self.ky + self.oy)
    def line(self, a, b, c, color, label=None, at=None, w=2.2, dx=0.2, dy=0.35, anchor="start", dash=None):
        """Draw ax + by = c across the window; put the label next to the point with x = at (or y = at if vertical)."""
        a, b, c = Fr(a), Fr(b), Fr(c)
        x0, x1, y0, y1 = self.box
        pts = set()
        if b != 0:
            for x in (x0, x1):
                y = (c - a * x) / b
                if y0 <= y <= y1: pts.add((x, y))
        if a != 0:
            for y in (y0, y1):
                x = (c - b * y) / a
                if x0 <= x <= x1: pts.add((x, y))
        pts = sorted(pts)
        assert len(pts) >= 2, (a, b, c)
        self.f.seg(self.P(*pts[0]), self.P(*pts[-1]), color=color, w=w, dash=dash)
        if label:
            if b != 0:
                x = Fr(at); y = (c - a * x) / b
            else:
                y = Fr(at); x = c / a
            self.f.label(add(self.P(x, y), (dx * self.kx, dy * self.ky)), label, size=12, bold=True, color=color, anchor=anchor)
    def pt(self, p, text=None, color=INK, dx=0.25, dy=0.3, anchor="start", size=11):
        self.f.dot(self.P(*p), color=color)
        if text is not None:
            t = text or f"({fmt(p[0])}, {fmt(p[1])})"
            self.f.label(add(self.P(*p), (dx * self.kx, dy * self.ky)), t, size=size, bold=True, color=color, anchor=anchor)

def offset(f, items_before, d):
    """Shift every item drawn after index items_before by the vector d (to lay panels out)."""
    for i in range(items_before, len(f.items)):
        it = list(f.items[i])
        k = it[0]
        if k == "line": it[1] = add(it[1], d); it[2] = add(it[2], d)
        elif k in ("dot", "text"): it[1] = add(it[1], d)
        elif k in ("fillpoly", "poly"): it[1] = [add(p, d) for p in it[1]]
        elif k in ("arc", "circle", "carc"): it[1] = add(it[1], d)
        f.items[i] = tuple(it)

def panels(name, builders, gap=40, per_row=2):
    """Draw several planes in rows of per_row: each builder(f) draws one panel at the origin."""
    f = Fig(name); x = y = 0; row_h = 0
    for n, build in enumerate(builders):
        if n and n % per_row == 0:
            x = 0; y -= row_h + gap; row_h = 0
        n0, p0 = len(f.items), len(f.pts)
        build(f)
        xs = [p[0] for p in f.pts[p0:]]; ys = [p[1] for p in f.pts[p0:]]
        d = (x - min(xs), y - max(ys))
        offset(f, n0, d)
        f.pts[p0:] = [add(p, d) for p in f.pts[p0:]]
        x += max(xs) - min(xs) + gap; row_h = max(row_h, max(ys) - min(ys))
    return f

# ================================================================ 13.2 solutions and graphs
@fig
def line_3x2y12():
    f = Fig("line_3x2y12"); pl = Plane(f, -3, 6, -1, 9)
    pl.line(3, 2, 12, BLUE, "3x + 2y = 12", at=Fr(5, 2), dx=0.4, dy=0.3)
    for p, t in (((-1, Fr(15, 2)), "A (−1, 7.5)"), ((0, 6), "B (0, 6)"), ((1, Fr(9, 2)), "C (1, 4.5)"), ((4, 0), "D (4, 0)")):
        assert on(p, 3, 2, 12); pl.pt(p, t, dx=0.3, dy=0.25)
    return f

@fig
def line_2xy7():
    f = Fig("line_2xy7"); pl = Plane(f, -2, 6, -1, 8)
    pl.line(2, 1, 7, BLUE, "2x + y = 7", at=Fr(5, 2), dx=0.5, dy=0.4)
    for p, t in (((0, 7), "A (0, 7)"), ((Fr(7, 2), 0), "B (7/2, 0)"), ((1, 5), "C (1, 5)"), ((2, 3), "D (2, 3)")):
        assert on(p, 2, 1, 7); pl.pt(p, t, dx=0.3, dy=0.25)
    return f

@fig
def line_4x3y12():
    f = Fig("line_4x3y12"); pl = Plane(f, -2, 5, -1, 5)
    pl.line(4, 3, 12, BLUE, "4x + 3y = 12", at=Fr(3, 2), dx=0.4, dy=0.4)
    for p, t in (((0, 4), "B (0, 4)"), ((3, 0), "A (3, 0)")):
        assert on(p, 4, 3, 12); pl.pt(p, t, dx=0.3, dy=0.3)
    return f

@fig
def line_2x5y0():
    f = Fig("line_2x5y0"); pl = Plane(f, -2, 7, -3, 2)
    pl.line(2, 5, 0, BLUE, "2x + 5y = 0", at=5, dx=-1.5, dy=3.3)
    for p, t, dx, dy, anc in (((0, 0), "A (0, 0)", 0.2, 0.35, "start"), ((1, Fr(-2, 5)), "B (1, −2/5)", -0.1, -0.9, "end"), ((5, -2), "C (5, −2)", -0.2, -0.7, "end")):
        assert on(p, 2, 5, 0); pl.pt(p, t, dx=dx, dy=dy, anchor=anc)
    return f

@fig
def exercise_3x7y():
    f = Fig("exercise_3x7y"); pl = Plane(f, -2, 9, -4, 4)
    pl.line(3, -7, 21, BLUE, "3x − 7y = 21", at=Fr(15, 2), dx=-0.4, dy=0.6, anchor="end")
    for p, t in (((7, 0), "A (7, 0)"), ((0, -3), "B (0, −3)")):
        assert on(p, 3, -7, 21); pl.pt(p, t, dx=0.3, dy=-0.7)
    C = (2, 3); assert not on(C, 3, -7, 21); pl.pt(C, "C (2, 3)", color=RED)
    return f

def quad_panel(a, b, c, ps, lab, col):
    def build(f):
        pl = Plane(f, -4, 4, -5, 5, k=20)
        pl.line(a, b, c, col)
        for p in ps:
            assert on(p, a, b, c)
            pl.pt(p, "", color=col, dx=0.35, dy=0.35 if Fr(-a, b) < 0 else -0.5, size=10)   # right of the dot, on the side away from the line
        f.label(add(pl.P(-4, 5), (0, 22)), lab, size=12, bold=True, color=col, anchor="start")
    return build

@fig
def quadrant_lines():
    return panels("quadrant_lines", [
        quad_panel(5, 3, 7, [(2, -1), (-1, 4)], "(i) 5x + 3y = 7", BLUE),
        quad_panel(5, -3, 7, [(2, 1), (-1, -4)], "(ii) 5x − 3y = 7", RED),
        quad_panel(-5, 3, 7, [(1, 4), (-2, -1)], "(iii) −5x + 3y = 7", GREEN),
        quad_panel(-5, -3, 7, [(-2, 1), (1, -4)], "(iv) −5x − 3y = 7", PURPLE),
    ], gap=40)

# ================================================================ 13.3 slope
@fig
def slope_sign():
    f = Fig("slope_sign")
    A, B = P(0, 0), P(120, 80)
    f.seg(A, B, color=BLUE, w=2.4); C = P(120, 0)
    f.seg(A, C, color=HELP, w=1.4, dash="4 3"); f.seg(C, B, color=HELP, w=1.4, dash="4 3")
    f.label(P(60, -14), "horizontal step (run)", size=11, color=HELP); f.label(P(128, 40), "positive vertical step (rise)", size=11, color=GREEN, anchor="start")
    f.label(P(60, 100), "(i) going up: positive slope", size=12, bold=True)
    x0 = 330
    A2, B2 = P(x0, 80), P(x0 + 120, 0); C2 = P(x0 + 120, 80)
    f.seg(A2, B2, color=RED, w=2.4)
    f.seg(A2, C2, color=HELP, w=1.4, dash="4 3"); f.seg(C2, B2, color=HELP, w=1.4, dash="4 3")
    f.label(P(x0 + 60, 92), "horizontal step (run)", size=11, color=HELP); f.label(P(x0 + 128, 40), "negative vertical step", size=11, color=RED, anchor="start")
    f.label(P(x0 + 60, 120), "(ii) going down: negative slope", size=12, bold=True)
    return f

@fig
def rise_run():
    f = Fig("rise_run"); pl = Plane(f, 0, 9, 0, 7, k=26)
    A, B = (2, 2), (7, 5)
    pl.line(3, -5, -4, BLUE)
    assert on(A, 3, -5, -4) and on(B, 3, -5, -4)
    C = (7, 2)
    f.seg(pl.P(*A), pl.P(*C), color=GREEN, w=1.6, dash="4 3"); f.seg(pl.P(*C), pl.P(*B), color=RED, w=1.6, dash="4 3")
    pl.pt(A, "A (x₁, y₁)", dx=-0.2, dy=0.45, anchor="end"); pl.pt(B, "B (x₂, y₂)", dx=-0.2, dy=0.45, anchor="end")
    f.label(pl.P(4.5, 1.4), "run = x₂ − x₁", size=12, color=GREEN, bold=True)
    f.label(pl.P(7.3, 3.5), "rise = y₂ − y₁", size=12, color=RED, bold=True, anchor="start")
    return f

@fig
def slope_ABD():
    f = Fig("slope_ABD"); pl = Plane(f, -2, 10, -1, 10)
    a, b, c = 3, -2, 6          # 3x - 2y = 6, through (2, 0), (4, 3), (8, 9)
    pl.line(a, b, c, BLUE)
    A, B, D = (2, 0), (4, 3), (8, 9)
    for p in (A, B, D): assert on(p, a, b, c)
    assert Fr(B[1] - A[1], B[0] - A[0]) == Fr(3, 2) == Fr(D[1] - B[1], D[0] - B[0])
    for (p, q, col) in ((A, B, GREEN), (B, D, ORANGE)):
        corner = (q[0], p[1])
        f.seg(pl.P(*p), pl.P(*corner), color=col, w=1.6, dash="4 3"); f.seg(pl.P(*corner), pl.P(*q), color=col, w=1.6, dash="4 3")
    f.label(pl.P(3.1, 0.45), "run 2", size=11, color=GREEN, bold=True); f.label(pl.P(4.2, 1.5), "rise 3", size=11, color=GREEN, bold=True, anchor="start")
    f.label(pl.P(6, 2.4), "run 4", size=11, color=ORANGE, bold=True); f.label(pl.P(8.2, 6), "rise 6", size=11, color=ORANGE, bold=True, anchor="start")
    C = (6, 6); assert on(C, a, b, c)
    pl.pt(A, "A (2, 0)", dx=-0.3, dy=0.35, anchor="end"); pl.pt(B, "B (4, 3)", dx=-0.3, dy=0.35, anchor="end")
    pl.pt(C, "C", dx=-0.3, dy=0.35, anchor="end"); pl.pt(D, "D (8, 9)", dx=-0.3, dy=0.35, anchor="end")
    return f

@fig
def slope_ex_up():
    f = Fig("slope_ex_up"); pl = Plane(f, -2, 7, -1, 6)
    pl.line(1, -1, -1, BLUE)
    A, B, C, Pp = (-1, 0), (1, 2), (4, 5), (4, 2)
    for p in (A, B, C): assert on(p, 1, -1, -1)
    assert Fr(C[1] - B[1], C[0] - B[0]) == 1
    f.seg(pl.P(*B), pl.P(*Pp), color=GREEN, w=1.6, dash="4 3"); f.seg(pl.P(*Pp), pl.P(*C), color=RED, w=1.6, dash="4 3")
    pl.pt(A, "A (−1, 0)", dx=-0.2, dy=0.55, anchor="end"); pl.pt(B, "B (1, 2)", dx=-0.2, dy=0.35, anchor="end")
    pl.pt(C, "C (4, 5)", dx=-0.2, dy=0.35, anchor="end"); pl.pt(Pp, "P", dx=0.2, dy=-0.6)
    return f

@fig
def slope_ex_down():
    f = Fig("slope_ex_down"); pl = Plane(f, -6, 4, -1, 6)
    pl.line(1, 1, 1, BLUE)
    A, B, Pp = (-4, 5), (-1, 2), (-4, 2)
    for p in (A, B): assert on(p, 1, 1, 1)
    assert Fr(B[1] - A[1], B[0] - A[0]) == -1
    f.seg(pl.P(*A), pl.P(*Pp), color=RED, w=1.6, dash="4 3"); f.seg(pl.P(*Pp), pl.P(*B), color=GREEN, w=1.6, dash="4 3")
    pl.pt(A, "A (−4, 5)", dx=0.3, dy=0.2); pl.pt(B, "B (−1, 2)", dx=0.3, dy=0.2); pl.pt(Pp, "P", dx=-0.3, dy=-0.6, anchor="end")
    return f

@fig
def line_m5():
    f = Fig("line_m5"); pl = Plane(f, -3, 3, -3, 10)
    pl.line(5, 1, 3, BLUE, "y = −5x + 3", at=-1, dx=1.6, dy=-1)
    for p, t in (((0, 3), "A (0, 3)"), ((1, -2), "B (1, −2)"), ((-1, 8), "C (−1, 8)")):
        assert on(p, 5, 1, 3)
        pl.pt(p, t, dx=0.3, dy=0.2) if p[0] >= 0 else pl.pt(p, t, dx=-0.3, dy=0, anchor="end")
    return f

@fig
def horiz_vert():
    f = Fig("horiz_vert"); pl = Plane(f, -4, 5, -1, 6)
    pl.line(0, 1, 5, BLUE, "y = 5   (slope 0)", at=-4, dx=0, dy=0.7, anchor="start")
    pl.line(1, 0, 2, RED, "x = 2", at=3, dx=0.2, dy=0)
    f.label(pl.P(Fr(11, 5), 2), "(slope undefined)", size=11, color=RED, anchor="start")
    return f

@fig
def ski_hills():
    f = Fig("ski_hills"); k = 1.4
    data = (("A", 70, 60), ("B", 110, 60), ("C", 100, 80))
    x = 0
    for name, run, rise in data:
        A, B, C = P(x, 0), P(x + run * k, 0), P(x + run * k, rise * k)
        f.poly([A, B, C], fill="#e3f2fd", color=INK); f.right(B, 90, s=8)
        f.label(P(x + run * k / 2, -14), f"{run} m", size=12); f.label(P(x + run * k + 6, rise * k / 2), f"{rise} m", size=12, anchor="start")
        f.label(P(x + run * k / 2, rise * k + 10), name, size=14, bold=True)
        x += run * k + 60
    slopes = {n: Fr(r, u) for n, u, r in data}
    assert sorted(slopes, key=slopes.get) == ["B", "C", "A"]
    return f

def slope_panel(kind):
    def build(f):
        pl = Plane(f, -4, 4, -4, 4, k=20)
        if kind == "i":
            pl.line(0, 1, 2, BLUE, "l", at=3, dx=0.1, dy=0.4)
        elif kind == "ii":
            pl.line(1, 1, 0, BLUE, "l", at=Fr(7, 2), dx=0.2, dy=0)
            pl.pt((2, -2), "", color=BLUE, dx=0.2, dy=0.4)
        elif kind == "iii":
            pl.line(2, -3, -1, BLUE, "l", at=Fr(7, 2), dx=-0.2, dy=0.6, anchor="end")
            for p, dx, dy, anc in (((-2, -1), 0.25, -0.6, "start"), ((1, 1), -0.2, 0.55, "end")):
                assert on(p, 2, -3, -1); pl.pt(p, "", color=BLUE, dx=dx, dy=dy, anchor=anc)
        else:
            pl.line(1, 0, -1, BLUE, "l", at=Fr(7, 2), dx=-0.3, dy=0, anchor="end")
        f.label(pl.P(-4, 4.9), "(" + kind + ")", size=12, bold=True, anchor="start")
    return build

@fig
def slopes_q():
    return panels("slopes_q", [slope_panel(k) for k in ("i", "ii", "iii", "iv")], gap=30)

# ================================================================ 13.5 shapes puzzle
@fig
def shape_puzzle():
    f = Fig("shape_puzzle"); s = 40
    T, R, H, C = 6, 8, 7, 4
    grid = ["TRRT", "HRHR", "CTCC", "CRCC"]
    val = {"T": T, "R": R, "H": H, "C": C}
    rows = [28, 30, 18, 20]; cols = [None, 30, 23, 22]
    for i, row in enumerate(grid):
        assert sum(val[ch] for ch in row) == rows[i]
    for j in range(4):
        tot = sum(val[grid[i][j]] for i in range(4))
        assert cols[j] is None or tot == cols[j]
        if cols[j] is None: assert tot == 21
    for i, row in enumerate(grid):
        for j, ch in enumerate(row):
            x0, y0 = j * s, (3 - i) * s
            f.poly([P(x0, y0), P(x0 + s, y0), P(x0 + s, y0 + s), P(x0, y0 + s)], fill="#fce4ec", color="#5c6bc0")
            cx, cy = x0 + s / 2, y0 + s / 2
            if ch == "T": f.poly([P(cx - 12, cy - 10), P(cx + 12, cy - 10), P(cx, cy + 12)], fill="#66bb6a", color=INK)
            if ch == "R": f.poly([P(cx - 13, cy - 8), P(cx + 13, cy - 8), P(cx + 13, cy + 8), P(cx - 13, cy + 8)], fill="#ff8a65", color=INK)
            if ch == "H": f.poly([along(P(cx, cy), 60 * k, 12) for k in range(6)], fill="#ef5350", color=INK)
            if ch == "C":
                f.poly([along(P(cx, cy), 15 * k, 10) for k in range(24)], fill="#ffee58", color="#ffee58")
                f.circle(P(cx, cy), 11, color=INK, w=1.8)
        f.label(P(4 * s + 18, (3 - i) * s + s / 2), str(rows[i]), size=13, color=RED, bold=True)
    for j in range(4):
        f.label(P(j * s + s / 2, -14), "?" if cols[j] is None else str(cols[j]), size=13, color=RED, bold=True)
    return f

# ================================================================ 13.6 pairs of lines
@fig
def pair_unique():
    f = Fig("pair_unique"); pl = Plane(f, -1, 7, -5, 3)
    l1, l2 = (1, 3, 6), (2, -3, 12)
    pl.line(*l1, BLUE, "x + 3y = 6", at=3, dx=0, dy=1.4)
    pl.line(*l2, RED, "2x − 3y = 12", at=Fr(9, 2), dx=0.3, dy=-0.4)
    X = solve(l1, l2); assert X == (6, 0)
    for p, l in (((0, 2), l1), ((0, -4), l2), ((3, -2), l2)): assert on(p, *l)
    pl.pt((0, 2), "A (0, 2)", dx=0.25, dy=0.3); pl.pt((0, -4), "P (0, −4)", dx=0.25, dy=-0.5)
    pl.pt((3, -2), "Q (3, −2)", dx=-0.2, dy=-0.6, anchor="end"); pl.pt(X, "B (6, 0)", color=GREEN, dx=0.2, dy=-0.7)
    return f

@fig
def pair_parallel():
    f = Fig("pair_parallel"); pl = Plane(f, -1, 7, -1, 5)
    l1, l2 = (1, 2, 4), (2, 4, 12)
    assert Fr(1, 2) == Fr(2, 4) != Fr(4, 12)
    pl.line(*l1, BLUE); pl.line(*l2, RED)
    f.label(pl.P(3, Fr(9, 2)), "2x + 4y − 12 = 0", size=12, bold=True, color=RED, anchor="start")
    f.label(pl.P(3, Fr(19, 5)), "x + 2y − 4 = 0", size=12, bold=True, color=BLUE, anchor="start")
    for p, l, t, dy in (((0, 2), l1, "R", -0.45), ((4, 0), l1, "S", -0.55), ((0, 3), l2, "P", 0.4), ((6, 0), l2, "Q", -0.55)):
        assert on(p, *l); pl.pt(p, t, dx=0.25, dy=dy)
    return f

@fig
def pair_coincident():
    f = Fig("pair_coincident"); pl = Plane(f, -1, 6, -1, 5)
    l1, l2 = (2, 3, 9), (4, 6, 18)
    assert Fr(2, 4) == Fr(3, 6) == Fr(9, 18)
    pl.line(*l2, ORANGE, w=5)
    pl.line(*l1, BLUE, "2x + 3y = 9  and  4x + 6y = 18", at=Fr(1, 2), dx=0.2, dy=0.45)
    for p in ((0, 3), (3, 1), (Fr(9, 2), 0)):
        assert on(p, *l1) and on(p, *l2); pl.pt(p, None, dx=0.2, dy=0.3)
    return f

def pair_panel(l1, l2, title, kind, k=17, box=(-2, 8, -4, 8)):
    def build(f):
        pl = Plane(f, *box, k=k, every=2)
        pl.line(*l1, BLUE); pl.line(*l2, RED, dash="6 4" if kind == "same" else None)
        a1, b1, c1 = map(Fr, l1); a2, b2, c2 = map(Fr, l2)
        if kind == "one":
            X = solve(l1, l2); pl.pt(X, None, color=GREEN, dx=0.4, dy=0.3)
        else:
            assert a1 * b2 == a2 * b1
            assert (a1 * c2 == a2 * c1) == (kind == "same")
        f.label(add(pl.P(box[0], box[3]), (0, 22)), title, size=11, bold=True, anchor="start")
    return build

@fig
def four_pairs():
    return panels("four_pairs", [
        pair_panel((2, 1, 6), (1, -1, 2), "Pair 1: meet at one point", "one"),
        pair_panel((1, 1, 4), (2, 2, 8), "Pair 2: same line", "same"),
        pair_panel((3, -2, 6), (6, -4, 12), "Pair 3: same line", "same"),
        pair_panel((1, -2, 4), (2, -4, 6), "Pair 4: parallel", "par"),
    ], gap=30)

@fig
def pairs_q4():
    return panels("pairs_q4", [
        pair_panel((1, 1, 5), (2, 2, 10), "(i) same line", "same"),
        pair_panel((1, -1, 8), (3, -3, 16), "(ii) parallel", "par", box=(-2, 10, -8, 4)),
        pair_panel((2, 1, 6), (4, -2, 4), "(iii) meet at (2, 2)", "one"),
        pair_panel((2, -2, 2), (4, -4, 5), "(iv) parallel", "par"),
    ], gap=30)

@fig
def quiz_graph():
    f = Fig("quiz_graph"); pl = Plane(f, -1, 11, -1, 11, k=20, xname="boys x", yname="girls y")
    l1, l2 = (1, 1, 10), (-1, 1, 4)
    pl.line(*l1, BLUE, "x + y = 10", at=8, dx=0.2, dy=0.3); pl.line(*l2, RED, "y − x = 4", at=5, dx=0.3, dy=0)
    X = solve(l1, l2); assert X == (3, 7)
    pl.pt(X, "(3, 7)", color=GREEN, dx=-0.3, dy=0.3, anchor="end")
    return f

@fig
def stool():
    f = Fig("stool"); u = 2.0           # pixels per cm
    S, Cc = 55, 30                      # stool and cat heights (cm)
    assert S + Cc == 85 and S - Cc == 25
    def draw_stool(x):
        f.poly([P(x - 22, S * u - 6), P(x + 22, S * u - 6), P(x + 22, S * u), P(x - 22, S * u)], fill="#a1887f", color=INK)
        f.seg(P(x - 16, 0), P(x - 12, S * u - 6), color="#6d4c41", w=3); f.seg(P(x + 16, 0), P(x + 12, S * u - 6), color="#6d4c41", w=3)
    def draw_cat(x, y):
        f.poly([P(x - 12, y), P(x + 12, y), P(x + 14, y + Cc * u * 0.7), P(x - 14, y + Cc * u * 0.7)], fill="#ffb74d", color=INK)
        f.poly([P(x - 12, y + Cc * u * 0.7), P(x + 12, y + Cc * u * 0.7), P(x + 10, y + Cc * u), P(x + 4, y + Cc * u * 0.85),
                P(x - 4, y + Cc * u * 0.85), P(x - 10, y + Cc * u)], fill="#ffb74d", color=INK)
    f.seg(P(-40, 0), P(300, 0), color=HELP, w=1.5)
    draw_stool(30); draw_cat(30, S * u)
    f.seg(P(70, 0), P(70, (S + Cc) * u), color=RED, w=1.6); f.label(P(76, (S + Cc) * u / 2), "85 cm", size=12, color=RED, anchor="start")
    draw_stool(200); draw_cat(250, 0)
    f.seg(P(280, Cc * u), P(280, S * u), color=RED, w=1.6); f.seg(P(240, Cc * u), P(285, Cc * u), color=HELP, w=1, dash="3 3")
    f.seg(P(222, S * u), P(285, S * u), color=HELP, w=1, dash="3 3")
    f.label(P(288, (S + Cc) * u / 2), "25 cm", size=12, color=RED, anchor="start")
    return f

# ================================================================ end-of-chapter
def y3x_base(f):
    pl = Plane(f, -3, 4, -4, 10)
    pl.line(3, -1, 0, BLUE, "y = 3x", at=1, dx=0.3, dy=-0.3)
    for p in ((0, 0), (2, 6)): assert on(p, 3, -1, 0)
    pl.pt((0, 0), "(0, 0)", dx=0.25, dy=-0.6); pl.pt((2, 6), "(2, 6)", dx=-0.3, dy=0.2, anchor="end")
    return pl

@fig
def y3x():
    f = Fig("y3x"); y3x_base(f); return f

@fig
def y3x_x3():
    f = Fig("y3x_x3"); pl = y3x_base(f)
    pl.line(1, 0, 3, RED, "x = 3", at=2, dx=0.2, dy=0)
    X = solve((3, -1, 0), (1, 0, 3)); assert X == (3, 9)
    f.seg(pl.P(2, 6), pl.P(3, 6), color=GREEN, w=1.4, dash="3 3"); f.seg(pl.P(3, 6), pl.P(3, 9), color=GREEN, w=1.4, dash="3 3")
    pl.pt(X, "(3, 9)", color=GREEN, dx=-0.3, dy=0.25, anchor="end")
    return f

@fig
def celsius():
    f = Fig("celsius"); pl = Plane(f, -50, 110, -60, 240, k=2.2, ky=1.1, step=10, every=20, xname="°C", yname="°F")
    a, b, c = 9, -5, -160            # F = 9C/5 + 32  <=>  9C - 5F = -160
    pl.line(a, b, c, BLUE, "F = 9C/5 + 32", at=60, dx=-3, dy=10, anchor="end")
    pts = [((0, 32), "(0, 32)"), ((30, 86), "(30, 86)"), ((35, 95), "(35, 95)"), ((100, 212), "(100, 212)"), ((-40, -40), "(−40, −40)")]
    for p, t in pts:
        assert on(p, a, b, c)
        pl.pt(p, t, dx=-3, dy=14, anchor="end") if p == (35, 95) else pl.pt(p, t, dx=3, dy=-14)
    assert on((Fr(-160, 9), 0), a, b, c)
    return f

@fig
def ex3_graph():
    f = Fig("ex3_graph"); pl = Plane(f, -1, 5, -3, 7)
    l1, l2 = (2, 1, 6), (2, -1, 2)
    pl.line(*l1, BLUE, "2x + y = 6", at=Fr(1, 2), dx=0.2, dy=0.2); pl.line(*l2, RED, "2x − y − 2 = 0", at=Fr(7, 2), dx=0.3, dy=0)
    for p, l in (((0, 6), l1), ((3, 0), l1), ((0, -2), l2), ((1, 0), l2)): assert on(p, *l); pl.pt(p, None, dx=0.25, dy=0.2, size=10)
    X = solve(l1, l2); assert X == (2, 2); pl.pt(X, "(2, 2)", color=GREEN, dx=0.3, dy=-0.4)
    return f

@fig
def two_lines_q():
    f = Fig("two_lines_q"); pl = Plane(f, -1, 8, -1, 8)
    l1, l2 = (1, -2, -2), (1, 1, 7)
    for p, l in (((0, 1), l1), ((2, 2), l1), ((7, 0), l2), ((0, 7), l2)): assert on(p, *l)
    pl.line(*l1, BLUE); pl.line(*l2, RED)
    pl.pt((0, 1), "(0, 1)", dx=0.25, dy=-0.6); pl.pt((2, 2), "(2, 2)", dx=0.1, dy=0.35)
    pl.pt((7, 0), "(7, 0)", dx=0.1, dy=0.35); pl.pt((0, 7), "(0, 7)", dx=0.25, dy=0.2)
    assert solve(l1, l2) == (4, 3)
    return f

@fig
def plans():
    f = Fig("plans"); pl = Plane(f, 0, 400, 0, 160, k=0.75, ky=1.5, step=20, every=40, xname="minutes", yname="₹ per month")
    A, B = (Fr(1, 5), -1, -50), (Fr(3, 10), -1, -30)    # cost = 50 + 0.2t, cost = 30 + 0.3t
    pl.line(*A, BLUE, "Plan A: 50 + 0.20t", at=280, dx=0, dy=-22)
    pl.line(*B, RED, "Plan B: 30 + 0.30t", at=300, dx=-30, dy=14, anchor="end")
    X = solve(A, B); assert X == (200, 90)
    pl.pt(X, "(200, 90)", color=GREEN, dx=6, dy=-14)
    return f

def staircase(start, dx, dy, n):
    pts = [start]
    x, y = start
    for _ in range(n):
        x += dx; pts.append((x, y)); y += dy; pts.append((x, y))
    return pts

@fig
def robots():
    f = Fig("robots"); pl = Plane(f, -2, 34, -2, 44, k=7, step=2, every=10)
    r1, r2 = staircase((0, 0), 3, 4, 11), staircase((10, 0), 1, 2, 21)
    for pts, col in ((r1, BLUE), (r2, RED)):
        for p, q in zip(pts, pts[1:]): f.seg(pl.P(*p), pl.P(*q), color=col, w=1.6)
    l1, l2 = (4, -3, 0), (2, -1, 20)     # y = 4x/3 and y = 2(x - 10)
    assert all(on(p, *l1) for p in r1[::2]) and all(on(p, *l2) for p in r2[::2])
    X = solve(l1, l2); assert X == (30, 40) and X in r1 and X in r2
    pl.line(*l1, BLUE, w=1, dash="4 3"); pl.line(*l2, RED, w=1, dash="4 3")
    first = common_points(r1, r2)[0]
    assert first == (24, 28)          # the zigzags touch here first, before the corner lines meet
    pl.pt(X, "(30, 40)", color=GREEN, dx=-1, dy=1.5, anchor="end")
    pl.pt(first, "(24, 28)", color=ORANGE, dx=1, dy=-1.2)
    f.label(pl.P(1, 37), "Robot 1: 3 right, 4 up", size=11, color=BLUE, bold=True, anchor="start")
    f.label(pl.P(16, 4), "Robot 2: 1 right, 2 up", size=11, color=RED, bold=True, anchor="start")
    return f

def common_points(r1, r2):
    """Lattice points lying on both staircase paths (every step is a whole number of units), in path order of r1."""
    def pts(path):
        out = []
        for (x1, y1), (x2, y2) in zip(path, path[1:]):
            n = max(abs(x2 - x1), abs(y2 - y1))
            out += [(x1 + (x2 - x1) * t // n, y1 + (y2 - y1) * t // n) for t in range(n + 1)]
        return out
    s2 = set(pts(r2)); seen = []
    for p in pts(r1):
        if p in s2 and p not in seen: seen.append(p)
    return seen

@fig
def robots_ii():
    f = Fig("robots_ii"); pl = Plane(f, -1, 24, -10, 14, k=14, every=5)
    r1, r2 = staircase((3, 0), 5, 5, 3), staircase((7, 0), 5, -3, 3)
    for pts, col in ((r1, BLUE), (r2, RED)):
        for p, q in zip(pts, pts[1:]): f.seg(pl.P(*p), pl.P(*q), color=col, w=2)
    l1, l2 = (1, -1, 3), (3, 5, 21)       # corner lines y = x - 3 and 3x + 5y = 21
    assert all(on(p, *l1) for p in r1[::2]) and all(on(p, *l2) for p in r2[::2])
    X = solve(l1, l2); assert X == (Fr(9, 2), Fr(3, 2))
    pl.line(*l1, BLUE, w=1, dash="4 3"); pl.line(*l2, RED, w=1, dash="4 3")
    shared = common_points(r1, r2); assert shared == [(7, 0), (8, 0)]
    f.seg(pl.P(7, 0), pl.P(8, 0), color=GREEN, w=6)
    pl.pt(X, "(4.5, 1.5)", color=HELP, dx=-0.4, dy=0.8, anchor="end")
    f.label(pl.P(7.5, -1.3), "shared: (7, 0) to (8, 0)", size=11, color=GREEN, bold=True)
    f.label(pl.P(-0.5, 16.5), "Robot 1 from (3, 0): 5 right, 5 up", size=11, color=BLUE, bold=True, anchor="start")
    f.label(pl.P(9, -11.5), "Robot 2 from (7, 0): 5 right, 3 down", size=11, color=RED, bold=True, anchor="start")
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
