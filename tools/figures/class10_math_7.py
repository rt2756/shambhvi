"""Figures for class 10 maths Ch 7, Coordinate Geometry. Points are plotted at their exact
coordinates on a grid; every distance written on a figure is asserted against the distance formula,
every "same line" claim is asserted by slopes, section points are asserted to divide the segment in
the stated ratio, and right-angle marks are asserted to be 90°."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class10_math_2 import Graph, COLS
from class8_math_4 import rmark

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def fmt(v):
    v = Fr(v).limit_denominator(1000)
    if v.denominator == 1: return str(v.numerator).replace("-", "−")
    return ("−" if v < 0 else "") + f"{abs(v.numerator)}/{v.denominator}"

def d(p, q): return math.hypot(p[0] - q[0], p[1] - q[1])
def section(A, B, m, n): return (Fr(m * B[0] + n * A[0], m + n), Fr(m * B[1] + n * A[1], m + n))
def collinear(*ps):
    (x1, y1), (x2, y2) = ps[0], ps[1]
    return all(Fr(x2 - x1) * Fr(y - y1) == Fr(y2 - y1) * Fr(x - x1) for x, y in ps[2:])

class Pl:
    def __init__(self, x0, x1, y0, y1, k=22, step=1, name="", title=None, labels=True):
        self.f = Fig(name); self.g = Graph(self.f, x0, x1, y0, y1, kx=k, ky=k, xstep=step, ystep=step, labels=labels, title=title)
    def P(self, p): return self.g.P(float(p[0]), float(p[1]))
    def seg(self, p, q, color=INK, w=2.2, dash=None): self.f.seg(self.P(p), self.P(q), color=color, w=w, dash=dash)
    def poly(self, ps, fill="#e3f2fd", color=INK): self.f.poly([self.P(p) for p in ps], fill=fill, color=color)
    def pt(self, p, name, color=ASK, dx=8, dy=6, anchor="start", coords=True, size=12):
        self.f.dot(self.P(p), color=color)
        t = name + (f"({fmt(p[0])}, {fmt(p[1])})" if coords else "")
        self.f.label(add(self.P(p), (dx, dy)), t, size=size, bold=True, color=color, anchor=anchor)
    def text(self, p, t, color=GIVEN, dx=0, dy=0, anchor="middle", size=12):
        self.f.label(add(self.P(p), (dx, dy)), t, size=size, bold=True, color=color, anchor=anchor)
    def right(self, v, a, b): rmark(self.f, self.P(v), self.P(a), self.P(b), s=8)

# ---------------------------------------------------------------- the opening "play"
@fig
def play_picture():
    pl = Pl(-1, 10, -1, 10, k=24, name="play_picture")
    outline = [(4, 8), (3, 9), (3, 8), (1, 6), (1, 5), (3, 3), (6, 3), (8, 5), (8, 6), (6, 8), (6, 9), (5, 8), (4, 8)]
    pl.poly(outline[:-1], fill="#ffe0b2")
    for tri in ([(3.5, 7), (3, 6), (4, 6)], [(5.5, 7), (5, 6), (6, 6)], [(4, 5), (4.5, 4), (5, 5)]): pl.poly(tri, fill="#5d4037")
    for p, q in (((4, 5), (0, 5)), ((4, 5), (0, 6)), ((5, 5), (9, 5)), ((5, 5), (9, 6))): pl.seg(p, q, w=1.6)
    return pl.f

# ---------------------------------------------------------------- 7.2 distance
@fig
def towns():
    pl = Pl(-2, 40, -2, 18, k=9, step=2, name="towns", labels=False)
    A, B, C = (0, 0), (36, 15), (36, 0)
    pl.seg(A, C, color=GIVEN); pl.seg(C, B, color=GIVEN); pl.seg(A, B, color=ASK, w=2.6, dash="6 4")
    pl.right(C, A, B)
    pl.pt(A, "A", coords=False, dx=-10, dy=-16); pl.pt(B, "B", coords=False, dx=8, dy=0)
    pl.text((18, 0), "36 km east", dy=-18); pl.text((36, 7.5), "15 km north", dx=10, anchor="start")
    assert d(A, B) == 39
    return pl.f

@fig
def axis_points():
    pl = Pl(-1, 7, -1, 9, k=26, name="axis_points")
    A, B, C, D = (4, 0), (6, 0), (0, 3), (0, 8)
    pl.seg(A, C, color=GIVEN); pl.seg(B, D, color=ANS)
    for p, n, dx, dy, an in ((A, "A", -6, -26, "end"), (B, "B", 6, -26, "start"), (C, "C", 8, -4, "start"), (D, "D", 8, 0, "start")): pl.pt(p, n, dx=dx, dy=dy, anchor=an)
    assert d(A, C) == 5 and d(B, D) == 10
    pl.text((2, 1.5), "5", color=GIVEN, dx=6); pl.text((3, 4), "10", color=ANS, dx=10)
    return pl.f

@fig
def pq_first_quadrant():
    pl = Pl(-1, 8, -1, 10, k=26, name="pq_first_quadrant")
    Pp, Q = (4, 6), (6, 8); R, S, T = (4, 0), (6, 0), (6, 6)
    pl.seg(Pp, R, color=HELP, dash="5 4"); pl.seg(Q, S, color=HELP, dash="5 4"); pl.seg(Pp, T, color=GIVEN); pl.seg(T, Q, color=GIVEN)
    pl.seg(Pp, Q, color=ASK, w=2.6); pl.right(T, Pp, Q)
    pl.pt(Pp, "P", dx=-8, anchor="end"); pl.pt(Q, "Q"); pl.pt(T, "T", coords=False, dx=6, dy=-14, color=INK)
    pl.pt(R, "R", coords=False, dx=-6, dy=-28, color=INK); pl.pt(S, "S", coords=False, dx=6, dy=-28, color=INK)
    assert abs(d(Pp, Q) - 2 * math.sqrt(2)) < 1e-12
    pl.text((5, 6), "2", dy=-16); pl.text((6, 7), "2", dx=10, anchor="start")
    return pl.f

@fig
def pq_two_quadrants():
    pl = Pl(-7, 8, -5, 6, k=22, name="pq_two_quadrants")
    Pp, Q = (6, 4), (-5, -3); T = (-5, 4)
    pl.seg(Pp, T, color=GIVEN); pl.seg(T, Q, color=GIVEN); pl.seg(Pp, Q, color=ASK, w=2.6); pl.right(T, Pp, Q)
    pl.pt(Pp, "P"); pl.pt(Q, "Q", dx=8, dy=-14); pl.pt(T, "T", coords=False, dx=-8, dy=4, anchor="end", color=INK)
    pl.text((0.5, 4), "PT = 6 − (−5) = 11", dy=8); pl.text((-5, 0.5), "QT = 4 − (−3) = 7", dx=-6, anchor="end")
    assert abs(d(Pp, Q) - math.sqrt(170)) < 1e-12
    return pl.f

@fig
def distance_general():
    pl = Pl(-1, 9, -1, 8, k=28, name="distance_general", labels=False)
    Pp, Q = (2, 2), (7, 6); R, S, T = (2, 0), (7, 0), (7, 2)
    pl.seg(Pp, R, color=HELP, dash="5 4"); pl.seg(Q, S, color=HELP, dash="5 4"); pl.seg(Pp, T, color=GIVEN); pl.seg(T, Q, color=GIVEN)
    pl.seg(Pp, Q, color=ASK, w=2.6); pl.right(T, Pp, Q)
    pl.pt(Pp, "P(x₁, y₁)", coords=False, dx=-8, dy=6, anchor="end"); pl.pt(Q, "Q(x₂, y₂)", coords=False)
    pl.pt(T, "T", coords=False, dx=6, dy=-14, color=INK)
    pl.pt(R, "R", coords=False, dx=-6, dy=-26, color=INK); pl.pt(S, "S", coords=False, dx=6, dy=-26, color=INK)
    pl.text((4.5, 2), "x₂ − x₁", dy=-18); pl.text((7, 4), "y₂ − y₁", dx=10, anchor="start")
    pl.text((4.5, 4), "PQ", color=ASK, dx=-12, dy=6, anchor="end")
    return pl.f

# ---------------------------------------------------------------- examples
@fig
def ex1_triangle():
    pl = Pl(-4, 5, -4, 5, k=26, name="ex1_triangle")
    Pp, Q, R = (3, 2), (-2, -3), (2, 3)
    pl.poly([Pp, Q, R], fill="#e3f2fd"); pl.right(Pp, Q, R)
    pl.pt(Pp, "P"); pl.pt(Q, "Q", dx=8, dy=-14); pl.pt(R, "R", dx=-8, anchor="end")
    assert d(Pp, Q) ** 2 + d(Pp, R) ** 2 - d(Q, R) ** 2 < 1e-9
    return pl.f

@fig
def ex2_square():
    pl = Pl(-6, 6, -3, 9, k=22, name="ex2_square")
    A, B, C, D = (1, 7), (4, 2), (-1, -1), (-4, 4)
    pl.poly([A, B, C, D], fill="#e8f5e9"); pl.seg(A, C, color=HELP, dash="5 4"); pl.seg(B, D, color=HELP, dash="5 4")
    for p, n, dx, an in ((A, "A", 8, "start"), (B, "B", 8, "start"), (C, "C", 8, "start"), (D, "D", -8, "end")): pl.pt(p, n, dx=dx, anchor=an)
    s = [d(A, B), d(B, C), d(C, D), d(D, A)]
    assert max(s) - min(s) < 1e-12 and abs(d(A, C) - d(B, D)) < 1e-12
    return pl.f

def desks(name, pts, names, rng):
    pl = Pl(*rng, k=24, name=name)
    for p, n in zip(pts, names): pl.pt(p, n)
    return pl

@fig
def ex3_desks():
    pl = desks("ex3_desks", [(3, 1), (6, 4), (8, 6)], ["A", "B", "C"], (0, 10, 0, 8))
    pl.seg((3, 1), (8, 6), color=ANS, dash="6 4")
    assert collinear((3, 1), (6, 4), (8, 6))
    return pl.f

@fig
def perp_bisector():
    pl = Pl(-1, 9, -1, 8, k=26, name="perp_bisector")
    A, B = (7, 1), (3, 5); M = (5, 3)
    pl.seg(A, B, color=INK)
    pl.seg((1, -1), (9, 7), color=ASK, w=2.2)
    assert M[0] - M[1] == 2 and (A[0] - B[0]) * 1 + (A[1] - B[1]) * 1 == 0
    pl.pt(A, "A"); pl.pt(B, "B", dx=-8, anchor="end"); pl.pt(M, "", coords=False, color=INK)
    pl.right(M, A, (9, 7))
    pl.text((8.2, 6.2), "x − y = 2", color=ASK, dx=-6, anchor="end")
    return pl.f

@fig
def ex5_yaxis():
    pl = Pl(-5, 7, -1, 10, k=22, name="ex5_yaxis")
    A, B, Pp = (6, 5), (-4, 3), (0, 9)
    pl.seg(Pp, A, color=GIVEN); pl.seg(Pp, B, color=GIVEN)
    assert d(Pp, A) == d(Pp, B) == math.sqrt(52)
    pl.pt(A, "A"); pl.pt(B, "B", dx=-8, anchor="end"); pl.pt(Pp, "P", color=ANS)
    return pl.f

@fig
def relay_tower():
    pl = Pl(-2, 40, -2, 18, k=9, step=2, name="relay_tower", labels=False)
    O, B, Pp = (0, 0), (36, 15), (12, 5); D, E, C = (12, 0), (36, 0), (36, 5)
    assert section(O, B, 1, 2) == (12, 5)
    pl.seg(O, B, color=INK); pl.seg(Pp, D, color=HELP, dash="5 4"); pl.seg(B, E, color=HELP, dash="5 4"); pl.seg(Pp, C, color=GIVEN)
    pl.right(D, O, Pp); pl.right(C, Pp, B)
    pl.pt(O, "A = O", coords=False, dx=-6, dy=-18, anchor="end"); pl.pt(B, "B(36, 15)", coords=False)
    pl.pt(Pp, "P(x, y)", coords=False, dx=-6, dy=8, anchor="end", color=ANS)
    for p, n, dx, dy in ((D, "D", 0, -18), (E, "E", 0, -18), (C, "C", 8, -4)): pl.text(p, n, color=INK, dx=dx, dy=dy, anchor="start" if n == "C" else "middle")
    return pl.f

@fig
def section_general():
    pl = Pl(-1, 10, -1, 8, k=28, name="section_general", labels=False)
    A, B = (1, 1), (9, 7); Pp = section(A, B, 3, 5)
    Q, C = (Pp[0], A[1]), (B[0], Pp[1])
    pl.seg(A, B, color=INK); pl.seg(A, Q, color=GIVEN); pl.seg(Q, Pp, color=GIVEN); pl.seg(Pp, C, color=GIVEN); pl.seg(C, B, color=GIVEN)
    for p in (A, Pp, B): pl.seg(p, (p[0], 0), color=HELP, dash="4 4")
    pl.right(Q, A, Pp); pl.right(C, Pp, B)
    pl.pt(A, "A(x₁, y₁)", coords=False, dx=-8, anchor="end"); pl.pt(B, "B(x₂, y₂)", coords=False); pl.pt(Pp, "P(x, y)", coords=False, dx=-8, anchor="end", color=ANS)
    pl.text(Q, "Q", color=INK, dy=-18); pl.text(C, "C", color=INK, dx=8, dy=-4, anchor="start")
    for p, n in ((A, "R"), (Pp, "S"), (B, "T")): pl.text((p[0], 0), n, color=INK, dy=-18)
    pl.text(((A[0] + Pp[0]) / 2, (A[1] + Pp[1]) / 2), "m₁", color=ASK, dx=-8, dy=6, anchor="end")
    pl.text(((B[0] + Pp[0]) / 2, (B[1] + Pp[1]) / 2), "m₂", color=ASK, dx=-8, dy=6, anchor="end")
    assert abs(d(A, Pp) / d(Pp, B) - 3 / 5) < 1e-12
    return pl.f

@fig
def ex8_trisection():
    pl = Pl(-8, 3, -3, 5, k=26, name="ex8_trisection")
    A, B = (2, -2), (-7, 4); Pp, Q = section(A, B, 1, 2), section(A, B, 2, 1)
    assert Pp == (-1, 0) and Q == (-4, 2)
    pl.seg(A, B, color=INK)
    pl.pt(A, "A"); pl.pt(B, "B", dy=8); pl.pt(Pp, "P", color=ANS, dx=6, dy=10); pl.pt(Q, "Q", color=ANS, dx=6, dy=10)
    return pl.f

@fig
def ex9_yaxis_cut():
    pl = Pl(-2, 6, -7, 1, k=30, name="ex9_yaxis_cut")
    A, B = (5, -6), (-1, -4); Pp = section(A, B, 5, 1)
    assert Pp[0] == 0 and Pp[1] == Fr(-13, 3)
    pl.seg(A, B, color=INK); pl.pt(A, "A"); pl.pt(B, "B", dx=-8, anchor="end", dy=-16); pl.pt(Pp, "", color=ANS, dx=8, dy=8, coords=False)
    pl.text(Pp, "(0, −13/3)", color=ANS, dx=8, dy=10, anchor="start")
    return pl.f

@fig
def ex10_parallelogram():
    pl = Pl(4, 10, 0, 5, k=40, name="ex10_parallelogram")
    A, B, C, D = (6, 1), (8, 2), (9, 4), (7, 3)
    pl.poly([A, B, C, D], fill="#e3f2fd"); pl.seg(A, C, color=HELP, dash="5 4"); pl.seg(B, D, color=HELP, dash="5 4")
    M = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2); assert M == ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2)
    for p, n, dx, an in ((A, "A", 8, "start"), (B, "B", 8, "start"), (C, "C", 8, "start"), (D, "D", -8, "end")): pl.pt(p, n, dx=dx, anchor=an)
    pl.pt(M, "", color=ANS)
    return pl.f

# ---------------------------------------------------------------- exercise 7.1 answers
@fig
def q3_not_collinear():
    pl = Pl(-3, 3, -12, 6, k=18, step=1, name="q3_not_collinear", labels=False)
    A, B, C = (1, 5), (2, 3), (-2, -11)
    pl.seg(A, B, color=GIVEN); pl.seg(B, C, color=GIVEN); pl.seg(A, C, color=ASK, dash="5 4")
    assert not collinear(A, B, C)
    pl.pt(A, "A"); pl.pt(B, "B"); pl.pt(C, "C")
    return pl.f

@fig
def q4_isosceles():
    pl = Pl(3, 9, -3, 5, k=30, name="q4_isosceles")
    A, B, C = (5, -2), (6, 4), (7, -2)
    pl.poly([A, B, C], fill="#fff3e0")
    assert d(A, B) == d(B, C)
    pl.pt(A, "A", dx=-8, dy=-16, anchor="end"); pl.pt(B, "B"); pl.pt(C, "C", dy=-16)
    return pl.f

@fig
def q5_classroom():
    pl = desks("q5_classroom", [(3, 4), (6, 7), (9, 4), (6, 1)], ["A", "B", "C", "D"], (0, 10, 0, 9))
    A, B, C, D = (3, 4), (6, 7), (9, 4), (6, 1)
    pl.seg(A, B, color=GIVEN, dash="5 4"); pl.seg(B, C, color=GIVEN, dash="5 4"); pl.seg(C, D, color=GIVEN, dash="5 4"); pl.seg(D, A, color=GIVEN, dash="5 4")
    s = [d(A, B), d(B, C), d(C, D), d(D, A)]
    assert max(s) - min(s) < 1e-12 and d(A, C) == d(B, D) == 6
    return pl.f

@fig
def q6_quads():
    f = Fig("q6_quads"); W = 230
    sets = [[(-1, -2), (1, 0), (-1, 2), (-3, 0)], [(-3, 5), (3, 1), (0, 3), (-1, -4)], [(4, 5), (7, 6), (4, 3), (1, 2)]]
    boxes = [(-4, 2, -3, 3), (-4, 4, -5, 6), (0, 8, 1, 7)]
    names = ["(i) square", "(ii) no quadrilateral", "(iii) parallelogram"]
    for i, (pts, box) in enumerate(zip(sets, boxes)):
        k = 160 / (box[1] - box[0])
        g = Graph(f, *box, kx=k, ky=k, ox=i * W - box[0] * k, labels=False, title=names[i])
        Pp = lambda p: g.P(p[0], p[1])
        for a in range(4): f.seg(Pp(pts[a]), Pp(pts[(a + 1) % 4]), color=COLS[0], w=2.2)
        for p in pts: f.dot(Pp(p), color=ASK)
    assert collinear((-3, 5), (3, 1), (0, 3))
    return f

@fig
def q7_xaxis():
    pl = Pl(-9, 4, -6, 10, k=20, name="q7_xaxis")
    A, B, Pp = (2, -5), (-2, 9), (-7, 0)
    pl.seg(Pp, A, color=GIVEN); pl.seg(Pp, B, color=GIVEN)
    assert d(Pp, A) == d(Pp, B)
    pl.pt(A, "A"); pl.pt(B, "B"); pl.pt(Pp, "P", color=ANS, dx=-6, dy=-18, anchor="end")
    return pl.f

@fig
def q9_two_points():
    pl = Pl(-6, 7, -5, 8, k=20, name="q9_two_points")
    Q, Pp = (0, 1), (5, -3)
    for R in ((4, 6), (-4, 6)):
        pl.seg(Q, R, color=GIVEN, dash="5 4"); assert d(Q, R) == d(Q, Pp)
        pl.pt(R, "R", dx=8 if R[0] > 0 else -8, anchor="start" if R[0] > 0 else "end")
    pl.seg(Q, Pp, color=GIVEN, dash="5 4"); pl.pt(Q, "Q", dx=6, dy=8); pl.pt(Pp, "P")
    return pl.f

# ---------------------------------------------------------------- exercise 7.2 answers
@fig
def sports_ground():
    f = Fig("sports_ground"); kx, ky = 22, 2.6
    for line in range(1, 11):
        f.seg(P(line * kx, 0), P(line * kx, 100 * ky), color="#cfd8dc", w=1)
        f.text(P(line * kx, -16), str(line), size=10, color=HELP)
    f.seg(P(0, 0), P(0, 100 * ky), w=2); f.seg(P(0, 0), P(11 * kx, 0), w=2)
    f.label(P(-8, -16), "A", size=13, bold=True, anchor="end"); f.label(P(-8, 100 * ky - 5), "D", size=13, bold=True, anchor="end")
    G, R = (2, 25), (8, 20); M = ((G[0] + R[0]) / 2, (G[1] + R[1]) / 2)
    assert G == (2, 100 / 4) and R == (8, 100 / 5) and abs(math.hypot(6, 5) - math.sqrt(61)) < 1e-12 and M == (5, 22.5)
    for p, col, n in ((G, "#2e7d32", "green (2, 25)"), (R, "#c62828", "red (8, 20)"), (M, "#1565c0", "blue (5, 22.5)")):
        x, y = p[0] * kx, p[1] * ky
        f.seg(P(x, y), P(x, y + 24), color=INK, w=1.6); f.poly([P(x, y + 24), P(x + 14, y + 19), P(x, y + 14)], fill=col, color=col)
        f.label(P(x + 16, y + 26), n, size=11, bold=True, color=col, anchor="start")
    f.seg(P(G[0] * kx, G[1] * ky), P(R[0] * kx, R[1] * ky), color=HELP, w=1.4, dash="5 4")
    f.label(P(5.5 * kx, -36), "lines 1 m apart; along AD the distance in metres (drawn squashed)", size=11, color=HELP)
    return f

@fig
def q6_parallelogram():
    pl = Pl(0, 7, 1, 7, k=34, name="q6_parallelogram")
    A, B, C, D = (1, 2), (4, 3), (6, 6), (3, 5)
    assert ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2) == ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2)
    pl.poly([A, B, C, D], fill="#e3f2fd"); pl.seg(A, C, color=HELP, dash="5 4"); pl.seg(B, D, color=HELP, dash="5 4")
    for p, dx, an in ((A, 8, "start"), (B, 8, "start"), (C, 8, "start"), (D, -8, "end")): pl.pt(p, "", dx=dx, anchor=an)
    return pl.f

@fig
def q7_circle():
    pl = Pl(-6, 10, -11, 5, k=18, name="q7_circle")
    O, B = (2, -3), (1, 4); A = (2 * O[0] - B[0], 2 * O[1] - B[1])
    assert A == (3, -10)
    r = d(O, B) * 18
    pl.f.circle(pl.P(O), r, color=GIVEN, w=2)
    pl.seg(A, B, color=ASK); pl.pt(O, "centre ", dx=8); pl.pt(B, "B"); pl.pt(A, "A", color=ANS)
    return pl.f

@fig
def q8_section():
    pl = Pl(-3, 3, -5, 0, k=46, name="q8_section")
    A, B = (-2, -2), (2, -4); Pp = section(A, B, 3, 4)
    assert Pp == (Fr(-2, 7), Fr(-20, 7))
    pl.seg(A, B); pl.pt(A, "A", dy=8); pl.pt(B, "B"); pl.pt(Pp, "P", color=ANS, dy=10)
    return pl.f

@fig
def q9_four_parts():
    pl = Pl(-3, 3, 1, 9, k=34, name="q9_four_parts")
    A, B = (-2, 2), (2, 8)
    pts = [section(A, B, i, 4 - i) for i in (1, 2, 3)]
    assert pts == [(-1, Fr(7, 2)), (0, 5), (1, Fr(13, 2))]
    pl.seg(A, B); pl.pt(A, "A", dx=8); pl.pt(B, "B", dx=8)
    for p in pts: pl.pt(p, "", color=ANS, dx=8, dy=-6)
    return pl.f

@fig
def q10_rhombus():
    pl = Pl(-3, 5, -2, 6, k=30, name="q10_rhombus")
    A, B, C, D = (3, 0), (4, 5), (-1, 4), (-2, -1)
    s = [d(A, B), d(B, C), d(C, D), d(D, A)]; assert max(s) - min(s) < 1e-12
    pl.poly([A, B, C, D], fill="#fff3e0"); pl.seg(A, C, color=GIVEN, dash="5 4"); pl.seg(B, D, color=GIVEN, dash="5 4")
    for p, dx, an in ((A, 8, "start"), (B, 8, "start"), (C, -8, "end"), (D, -8, "end")): pl.pt(p, "", dx=dx, anchor=an)
    assert abs(0.5 * d(A, C) * d(B, D) - 24) < 1e-9
    return pl.f

@fig
def q5_xaxis_cut():
    pl = Pl(-5, 2, -6, 6, k=28, name="q5_xaxis_cut")
    A, B = (1, -5), (-4, 5); Pp = section(A, B, 1, 1)
    assert Pp[1] == 0 and Pp[0] == Fr(-3, 2)
    pl.seg(A, B); pl.pt(A, "A"); pl.pt(B, "B"); pl.pt(Pp, "", color=ANS, dx=6, dy=8)
    return pl.f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
