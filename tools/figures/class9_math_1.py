"""Figures for class 9 maths Ch 1, Orienting Yourself: The Use of Coordinates. All points are drawn
at their exact coordinates on a scaled grid, and the facts the notes use are asserted: room and
furniture sizes, the bathroom door's swing against the wardrobe, distances by the
Baudhayana-Pythagoras theorem, midpoints and trisection points, collinearity, the circle through
three points, the triangle rebuilt from its side midpoints, the screen circles and the tilted square.
Reiaan's room is redrawn from the chapter's coordinates (the bathroom's far corner is P(-6, 0), which
makes the dining room P-to-A exactly 18 ft)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, LBLUE, GREEN, ORANGE, RED, PURPLE, GREY = "#1e88e5", "#bbdefb", "#a5d6a7", "#ffcc80", "#e53935", "#8e24aa", "#cfd8dc"

def dist2(a, b): return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
def mid(a, b): return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

class Plane:
    """A coordinate grid from (x0, y0) to (x1, y1), k px per unit."""
    def __init__(self, f, x0, x1, y0, y1, k=22, every=1, label_every=1, grid=True):
        self.f, self.k = f, k
        if grid:
            for x in range(x0, x1 + 1):
                f.seg(self.P(x, y0), self.P(x, y1), color="#eceff1", w=1)
            for y in range(y0, y1 + 1):
                f.seg(self.P(x0, y), self.P(x1, y), color="#eceff1", w=1)
        if y0 <= 0 <= y1: f.seg(self.P(x0 - 0.4, 0), self.P(x1 + 0.4, 0), w=1.6)
        if x0 <= 0 <= x1: f.seg(self.P(0, y0 - 0.4), self.P(0, y1 + 0.4), w=1.6)
        for x in range(x0, x1 + 1):
            if x and x % label_every == 0 and y0 <= 0 <= y1: f.label(self.P(x, -0.55), str(x).replace("-", "−"), size=10, color=HELP)
        for y in range(y0, y1 + 1):
            if y and y % label_every == 0 and x0 <= 0 <= x1: f.label(self.P(-0.45, y - 0.15), str(y).replace("-", "−"), size=10, color=HELP, anchor="end")
        if y0 <= 0 <= y1: f.label(self.P(x1 + 0.6, 0.25), "x", size=12, bold=True)
        if x0 <= 0 <= x1: f.label(self.P(0.35, y1 + 0.5), "y", size=12, bold=True)
    def P(self, x, y): return P(x * self.k, y * self.k)
    def pt(self, p, name, dx=0.3, dy=0.3, color=INK, anchor="start", show=True):
        self.f.dot(self.P(*p), color=color)
        if name:
            txt = name if not show else f"{name} ({fmt(p[0])}, {fmt(p[1])})"
            self.f.label(self.P(p[0] + dx, p[1] + dy), txt, size=11, bold=True, color=color, anchor=anchor)
    def seg(self, a, b, **kw): self.f.seg(self.P(*a), self.P(*b), **kw)
    def poly(self, pts, fill, color=INK): self.f.poly([self.P(*p) for p in pts], fill=fill, color=color)

def fmt(v):
    v = round(v, 2)
    s = str(int(v)) if v == int(v) else str(v)
    return s.replace("-", "−")

# ================================================================ Reiaan's room
O, A, B, C = (0, 0), (12, 0), (12, 10), (0, 10)
D1, R1 = (8, 0), (11.5, 0)
B1, B2 = (0, 1.5), (0, 4)
W1, W2, W3, W4 = (3, 0), (7, 0), (7, 2), (3, 2)
BED = [(0.5, 5), (6.5, 5), (6.5, 8), (0.5, 8)]
PP, F, RR = (-6, 0), (0, 10), (-6, 10)
SHOWER = [(-6, 6), (-3, 6), (-2, 10), (-6, 10)]        # S, H, W, R
BASIN = [(-6, 0), (-3, 0), (-3, 2), (-6, 2)]           # 3 ft x 2 ft
TOILET = [(-6, 2.5), (-4, 2.5), (-4, 5.5), (-6, 5.5)]  # 2 ft x 3 ft
DINING = [(-6, 0), (12, 0), (12, -15), (-6, -15)]
TABLE_FEET = [(0.5, -6), (5.5, -6), (5.5, -9), (0.5, -9)]
STUDY = [(8, 9), (11, 9), (11, 7), (8, 7)]

assert R1[0] - D1[0] == 3.5 and B2[1] - B1[1] == 2.5
assert A[0] - PP[0] == 18 and -DINING[2][1] == 15
cx = (DINING[0][0] + DINING[1][0]) / 2; cy = (DINING[0][1] + DINING[2][1]) / 2
assert (cx, cy) == (3, -7.5) and TABLE_FEET[1][0] - TABLE_FEET[0][0] == 5 and TABLE_FEET[0][1] - TABLE_FEET[3][1] == 3
assert sum(p[0] for p in TABLE_FEET) / 4 == cx and sum(p[1] for p in TABLE_FEET) / 4 == cy
# the bathroom door (2.5 ft, hinged at B1) sweeps a quarter circle into the room; the wardrobe's nearest edge is x = 3
assert 2.5 < W1[0] and math.dist(B1, (3, 1.5)) == 3.0
# basin and toilet don't overlap each other or the shower, and stay inside the bathroom
assert BASIN[2][1] < TOILET[0][1] and TOILET[2][1] < SHOWER[0][1] and min(p[0] for p in TOILET) >= -6

def room(f, k, bathroom=False, dining=False, furniture=True, labels=True, door_swing=False, study=False):
    pl = Plane(f, -7 if (bathroom or dining) else -1, 13, -16 if dining else -1, 11, k=k, label_every=1)
    if dining:
        pl.poly(DINING, "#fff3e0")
        pl.poly([(0.5, -6), (5.5, -6), (5.5, -9), (0.5, -9)], "#d7ccc8")
    pl.poly([O, A, B, C], "#fbe9e7")
    if bathroom:
        pl.poly([PP, O, F, RR], LBLUE)
        pl.poly(SHOWER, "#e1f5fe")
        if furniture:
            pl.poly(BASIN, "#ffffff"); pl.poly(TOILET, "#ffffff")
    if furniture:
        pl.poly([W1, W2, W3, W4], "#bcaaa4"); pl.f.label(pl.P(5, 0.8), "wardrobe", size=10)
        pl.poly(BED, "#ffe0b2"); pl.f.label(pl.P(3.5, 6.3), "bed", size=10)
    if study:
        pl.poly(STUDY, "#c5e1a5"); pl.f.label(pl.P(9.5, 7.8), "table", size=10)
    pl.seg(D1, R1, color=GREEN, w=5)
    pl.seg(B1, B2, color=BLUE, w=5)
    if door_swing:
        pl.f.carc(pl.P(*B1), 2.5 * k, 0, 90, color=BLUE, w=1.6, dash="4 3")
        pl.seg(B1, (2.5, 1.5), color=BLUE, w=1.2, dash="4 3")
    if labels:
        for name, p, d in (("O", O, (-0.9, -0.9)), ("A", A, (0.3, -0.8)), ("B", B, (0.3, 0.3)), ("C", C, (-1.0, 0.3)),
                           ("D₁", D1, (-0.5, -1.4)), ("R₁", R1, (-0.2, -1.4)), ("B₁", B1, (0.25, -0.5)), ("B₂", B2, (0.25, 0.1)),
                           ("W₁", W1, (-0.3, -1.4)), ("W₂", W2, (-0.3, -1.4)), ("W₃", W3, (0.2, 0.2)), ("W₄", W4, (-0.9, 0.2))):
            if bathroom and name == "C": continue          # C and F are the same corner
            pl.f.dot(pl.P(*p)); pl.f.label(pl.P(p[0] + d[0], p[1] + d[1]), name, size=11, bold=True, anchor="start")
        if bathroom:
            for name, p, d in (("P", PP, (-0.6, -1.0)), ("R", RR, (-0.7, 0.3)), ("F", F, (0.2, 0.3)), ("S", SHOWER[0], (-0.8, -0.2)),
                               ("H", SHOWER[1], (0.2, -0.6)), ("W", SHOWER[2], (0.2, 0.3))):
                pl.f.dot(pl.P(*p)); pl.f.label(pl.P(p[0] + d[0], p[1] + d[1]), name, size=11, bold=True, anchor="start")
    return pl

@fig
def room_plan():
    f = Fig("room_plan"); room(f, 26); return f

@fig
def house_plan():
    f = Fig("house_plan"); room(f, 22, bathroom=True, furniture=True, labels=True); return f

@fig
def study_table():
    f = Fig("study_table"); pl = room(f, 22, study=True, door_swing=True)
    for p in STUDY: pl.f.dot(pl.P(*p), color=GREEN)
    pl.pt((8, 7), "4th foot", dx=-3.2, dy=-0.9, color="#2e7d32", show=True)
    return f

@fig
def bathroom_fittings():
    f = Fig("bathroom_fittings"); pl = Plane(f, -7, 1, -1, 11, k=26)
    pl.poly([PP, O, F, RR], LBLUE); pl.poly(SHOWER, "#e1f5fe"); pl.poly(BASIN, "#ffffff"); pl.poly(TOILET, "#ffffff")
    pl.f.label(pl.P(-4.5, 0.9), "basin 3 × 2", size=10); pl.f.label(pl.P(-5, 4), "toilet", size=10); pl.f.label(pl.P(-5, 3.4), "2 × 3", size=10)
    pl.f.label(pl.P(-4, 8), "shower", size=11, bold=True)
    for name, p in (("S", SHOWER[0]), ("H", SHOWER[1]), ("W", SHOWER[2]), ("R", SHOWER[3])): pl.pt(p, name, dx=0.15, dy=0.25)
    return f

@fig
def dining_plan():
    f = Fig("dining_plan"); pl = room(f, 14, bathroom=True, dining=True, furniture=False, labels=False)
    for p, d in ((PP, (-1.2, 0.4)), ((12, 0), (0.3, 0.4)), ((12, -15), (0.3, -0.8)), ((-6, -15), (-1.4, -0.9))):
        pl.pt(p, "", show=False); pl.f.label(pl.P(p[0] + d[0], p[1] + d[1]), f"({fmt(p[0])}, {fmt(p[1])})", size=10, bold=True, anchor="start")
    pl.f.label(pl.P(3, -3), "dining room 18 × 15", size=11, bold=True)
    pl.f.label(pl.P(3, -10.2), "table 5 × 3", size=10)
    return f

# ================================================================ the coordinate plane
@fig
def axes_points():
    f = Fig("axes_points"); pl = Plane(f, -7, 7, -5, 5)
    for name, p, d in (("B", (4.5, 0), (0.2, 0.3)), ("E", (-2.9, 0), (-0.2, 0.3)), ("H", (0, 4), (0.3, 0.1)), ("G", (0, -4.5), (0.3, -0.2)), ("O", (0, 0), (0.2, 0.3))):
        pl.pt(p, name, dx=d[0], dy=d[1], color=RED)
    return f

@fig
def quadrants():
    f = Fig("quadrants"); pl = Plane(f, -8, 7, -5, 5)
    for txt, p in (("Quadrant I (+, +)", (3.5, 4.4)), ("Quadrant II (−, +)", (-5, 4.4)), ("Quadrant III (−, −)", (-5, -4.4)), ("Quadrant IV (+, −)", (3.5, -4.4))):
        f.label(pl.P(*p), txt, size=11, bold=True, color=BLUE)
    pl.pt((-5, 3), "Q", color=RED); pl.pt((3, -5), "S", dx=0.3, dy=0.2, color=RED)
    pl.pt((4, 2), "P", color=GREEN); pl.pt((-3, -2), "R", color=GREEN)
    return f

# ================================================================ distance
TRI = {"A": (3, 4), "D": (7, 1), "M": (9, 6)}
assert dist2(TRI["A"], TRI["D"]) == 25 and dist2(TRI["D"], TRI["M"]) == 29 and dist2(TRI["M"], TRI["A"]) == 40

@fig
def triangle_adm():
    f = Fig("triangle_adm"); pl = Plane(f, -1, 10, -1, 7, k=28)
    pl.poly(list(TRI.values()), "#fff3e0")
    Cc = (3, 1)
    pl.seg(TRI["A"], Cc, color=BLUE, w=1.6, dash="5 3"); pl.seg(Cc, TRI["D"], color=BLUE, w=1.6, dash="5 3")
    f.label(pl.P(5, 0.5), "4", size=12, bold=True, color=BLUE); f.label(pl.P(2.6, 2.4), "3", size=12, bold=True, color=BLUE)
    for n, p in TRI.items(): pl.pt(p, n, color=RED)
    pl.pt(Cc, "C", dx=-0.9, dy=-0.8, color=BLUE)
    f.label(pl.P(5.4, 2.9), "5", size=12, bold=True, color=RED)
    return f

@fig
def distance_formula():
    f = Fig("distance_formula"); k = 30
    A_, D_ = (1, 5), (8, 1)
    Fp = (1, 1)
    f.poly([P(A_[0] * k, A_[1] * k), P(Fp[0] * k, Fp[1] * k), P(D_[0] * k, D_[1] * k)], fill="#e3f2fd", color=INK)
    f.right(P(Fp[0] * k, Fp[1] * k), 0)
    f.label(P(A_[0] * k - 10, A_[1] * k + 8), "A (x₁, y₁)", size=12, bold=True, anchor="end")
    f.label(P(D_[0] * k + 8, D_[1] * k - 4), "D (x₂, y₂)", size=12, bold=True, anchor="start")
    f.label(P(Fp[0] * k - 8, Fp[1] * k - 16), "F (x₁, y₂)", size=12, bold=True, anchor="end")
    f.label(P(4.5 * k, 0.5 * k), "x₂ − x₁", size=12, color=BLUE)
    f.label(P(0.6 * k, 3 * k), "y₁ − y₂", size=12, color=BLUE, anchor="end")
    f.label(P(5.3 * k, 3.6 * k), "√((x₂ − x₁)² + (y₂ − y₁)²)", size=12, color=RED, anchor="start")
    return f

REFL = {k: (-v[0], v[1]) for k, v in TRI.items()}
assert REFL == {"A": (-3, 4), "D": (-7, 1), "M": (-9, 6)}
assert all(dist2(REFL[a], REFL[b]) == dist2(TRI[a], TRI[b]) for a, b in (("A", "D"), ("D", "M"), ("M", "A")))

@fig
def reflection():
    f = Fig("reflection"); pl = Plane(f, -10, 10, -1, 7, k=22)
    pl.poly(list(TRI.values()), "#fff3e0"); pl.poly(list(REFL.values()), "#e1f5fe")
    for n, p in TRI.items(): pl.pt(p, n, color=RED)
    for n, p in REFL.items(): pl.pt(p, n + "′", dx=-0.3, anchor="end", color=BLUE)
    return f

# ================================================================ end exercises
RAMP = [(3, 0), (0, -2), (-5, -2), (-5, 2)]
@fig
def ramp():
    f = Fig("ramp"); pl = Plane(f, -6, 4, -3, 3, k=30)
    pl.poly(RAMP, "#f3e5f5")
    for n, p, d in zip("RAMP", RAMP, ((0.2, 0.3), (0.2, -0.6), (-0.4, -0.6), (-0.4, 0.3))): pl.pt(p, n, dx=d[0], dy=d[1], color=PURPLE, anchor=("end" if d[0] < 0 else "start"))
    pl.f.right(pl.P(-5, -2), 0)
    return f

IZN = {"I": (5, 0), "Z": (5, -6), "N": (0, 0)}
assert dist2(IZN["I"], IZN["Z"]) == 36 and dist2(IZN["I"], IZN["N"]) == 25 and dist2(IZN["Z"], IZN["N"]) == 61

@fig
def izn():
    f = Fig("izn"); pl = Plane(f, -1, 7, -7, 1, k=28)
    pl.poly(list(IZN.values()), "#e8f5e9")
    for n, p, d in (("I", IZN["I"], (0.3, 0.3)), ("Z", IZN["Z"], (0.3, -0.3)), ("N", IZN["N"], (-0.4, 0.3))):
        pl.pt(p, n, dx=d[0], dy=d[1], color=GREEN, anchor=("end" if d[0] < 0 else "start"))
    pl.f.right(pl.P(5, 0), 180)
    return f

MAG = [(-3, -4), (0, 0), (6, 8)]
RBC = [(-5, -1), (-2, -5), (4, -12)]
def collinear(p, q, r): return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]) == 0
assert collinear(*MAG) and not collinear(*RBC)
assert math.isclose(math.dist(MAG[0], MAG[1]) + math.dist(MAG[1], MAG[2]), math.dist(MAG[0], MAG[2]))
assert math.dist(RBC[0], RBC[1]) + math.dist(RBC[1], RBC[2]) > math.dist(RBC[0], RBC[2]) + 1e-3

@fig
def collinear_check():
    f = Fig("collinear_check"); pl = Plane(f, -6, 7, -13, 9, k=16, label_every=2)
    pl.seg(MAG[0], MAG[2], color="#2e7d32", w=1.6)
    for n, p in zip("MAG", MAG): pl.pt(p, n, color="#2e7d32")
    pl.seg(RBC[0], RBC[1], color=RED, w=1.6); pl.seg(RBC[1], RBC[2], color=RED, w=1.6)
    pl.seg(RBC[0], RBC[2], color=RED, w=1, dash="4 3")
    for n, p in zip("RBC", RBC): pl.pt(p, n, dx=-0.3, anchor="end", color=RED)
    return f

TRIAN = [(0, 0), (4, 0), (0, 4)]
ISO = [(0, 0), (-3, -4), (3, -4)]
assert TRIAN[1][0] == TRIAN[2][1] and dist2(*TRIAN[1:]) == dist2(TRIAN[0], TRIAN[1]) + dist2(TRIAN[0], TRIAN[2])
assert dist2(ISO[0], ISO[1]) == dist2(ISO[0], ISO[2]) == 25

@fig
def triangles_origin():
    f = Fig("triangles_origin"); pl = Plane(f, -5, 6, -5, 5, k=24)
    pl.poly(TRIAN, "#fff3e0"); pl.poly(ISO, "#e3f2fd")
    pl.pt((4, 0), "", show=False); pl.pt((0, 4), "", show=False)
    for p in TRIAN[1:] + ISO[1:]: pl.pt(p, "", show=False)
    for p, d in (((4, 0), (0.2, 0.3)), ((0, 4), (0.3, 0.1)), ((-3, -4), (-0.3, -0.7)), ((3, -4), (0.2, -0.7))):
        f.label(pl.P(p[0] + d[0], p[1] + d[1]), f"({fmt(p[0])}, {fmt(p[1])})", size=11, bold=True, anchor=("end" if d[0] < 0 else "start"))
    f.label(pl.P(1.6, 1.4), "(i)", size=12, bold=True); f.label(pl.P(0, -2.8), "(ii)", size=12, bold=True)
    return f

ROWS = [((-3, 0), (0, 0), (3, 0)), ((2, 3), (3, 4), (4, 5)), ((0, 0), (0, 5), (0, -10)), ((-8, 7), (0, -2), (6, -3))]
assert [mid(s, t) == m for s, m, t in ROWS] == [True, True, False, False]
assert mid((0, 0), (0, -10)) == (0, -5) and mid((-8, 7), (6, -3)) == (-1, 2)
Bpt = (2 * -7 - 3, 2 * 1 - (-4))
assert Bpt == (-17, 6) and mid((3, -4), Bpt) == (-7, 1)
TA, TB = (4, 7), (16, -2)
TP = (TA[0] + (TB[0] - TA[0]) / 3, TA[1] + (TB[1] - TA[1]) / 3)
TQ = (TA[0] + 2 * (TB[0] - TA[0]) / 3, TA[1] + 2 * (TB[1] - TA[1]) / 3)
assert TP == (8, 4) and TQ == (12, 1) and mid(TA, TQ) == TP and mid(TP, TB) == TQ

@fig
def trisection():
    f = Fig("trisection"); pl = Plane(f, -1, 17, -3, 8, k=22, label_every=2)
    pl.seg(TA, TB, color=BLUE, w=2)
    for n, p in (("A", TA), ("P", TP), ("Q", TQ), ("B", TB)): pl.pt(p, n, color=(RED if n in "PQ" else BLUE))
    return f

CIRC = {"A": (1, -8), "B": (-4, 7), "C": (-7, -4)}
assert all(p[0] ** 2 + p[1] ** 2 == 65 for p in CIRC.values())
Dc, Ec = (-5, 6), (0, 9)
assert Dc[0] ** 2 + Dc[1] ** 2 == 61 < 65 < Ec[0] ** 2 + Ec[1] ** 2 == 81

@fig
def circle_k():
    f = Fig("circle_k"); pl = Plane(f, -10, 10, -10, 10, k=15, label_every=2)
    f.circle(pl.P(0, 0), math.sqrt(65) * 15, color=BLUE, w=2)
    for n, p in CIRC.items(): pl.pt(p, n, color=BLUE)
    pl.pt(Dc, "D", color=GREEN); pl.pt(Ec, "E", color=RED)
    return f

MIDS = {"D": (5, 1), "E": (6, 5), "F": (0, 3)}
VA = (MIDS["E"][0] + MIDS["F"][0] - MIDS["D"][0], MIDS["E"][1] + MIDS["F"][1] - MIDS["D"][1])
VB = (MIDS["F"][0] + MIDS["D"][0] - MIDS["E"][0], MIDS["F"][1] + MIDS["D"][1] - MIDS["E"][1])
VC = (MIDS["D"][0] + MIDS["E"][0] - MIDS["F"][0], MIDS["D"][1] + MIDS["E"][1] - MIDS["F"][1])
assert (VA, VB, VC) == ((1, 7), (-1, -1), (11, 3))
assert mid(VB, VC) == MIDS["D"] and mid(VC, VA) == MIDS["E"] and mid(VA, VB) == MIDS["F"]

@fig
def midpoint_triangle():
    f = Fig("midpoint_triangle"); pl = Plane(f, -2, 12, -2, 8, k=22, label_every=2)
    pl.poly([VA, VB, VC], "#fff8e1"); pl.poly(list(MIDS.values()), "#e3f2fd")
    for n, p in (("A", VA), ("B", VB), ("C", VC)): pl.pt(p, n, color=RED)
    for n, p in MIDS.items(): pl.pt(p, n, color=BLUE, dy=-0.7)
    return f

@fig
def city_grid():
    """Ten N-S streets numbered west to east and ten E-W streets numbered south to north (200 m apart)."""
    f = Fig("city_grid"); k = 18
    for i in range(1, 11):
        f.seg(P(i * k, 0.5 * k), P(i * k, 10.5 * k), color=GREY, w=1.4)
        f.seg(P(0.5 * k, i * k), P(10.5 * k, i * k), color=GREY, w=1.4)
        f.label(P(i * k, 0), str(i), size=10, color=HELP); f.label(P(0, i * k - 4), str(i), size=10, color=HELP)
    f.label(P(5.5 * k, -16), "N–S streets (numbered west to east)", size=11)
    f.label(P(5.5 * k, 11.3 * k), "E–W streets numbered south to north", size=11)
    f.dot(P(4 * k, 3 * k), color=RED); f.label(P(4 * k + 6, 3 * k + 2), "(4, 3)", size=11, bold=True, color=RED, anchor="start")
    f.dot(P(3 * k, 4 * k), color=BLUE); f.label(P(3 * k - 6, 4 * k + 2), "(3, 4)", size=11, bold=True, color=BLUE, anchor="end")
    return f

SA, SB, RA, RB = (100, 150), (250, 230), 80, 100
assert SA[0] - RA >= 0 and SA[1] - RA >= 0 and SA[0] + RA <= 800 and SA[1] + RA <= 600
assert SB[0] - RB >= 0 and SB[1] - RB >= 0 and SB[0] + RB <= 800 and SB[1] + RB <= 600
assert math.dist(SA, SB) == 170 and abs(RA - RB) < 170 < RA + RB

@fig
def screen():
    f = Fig("screen"); k = 0.4
    f.poly([P(0, 0), P(800 * k, 0), P(800 * k, 600 * k), P(0, 600 * k)], fill="#263238", color=INK)
    f.circle(P(SA[0] * k, SA[1] * k), RA * k, color="#80deea", w=2); f.circle(P(SB[0] * k, SB[1] * k), RB * k, color="#ffcc80", w=2)
    f.dot(P(SA[0] * k, SA[1] * k), color="#80deea"); f.dot(P(SB[0] * k, SB[1] * k), color="#ffcc80")
    f.seg(P(SA[0] * k, SA[1] * k), P(SB[0] * k, SB[1] * k), color="#ffffff", w=1, dash="4 3")
    f.label(P(SA[0] * k, SA[1] * k - 14), "A (100, 150)", size=10, color="#ffffff")
    f.label(P(SB[0] * k + 4, SB[1] * k + 6), "B (250, 230)", size=10, color="#ffffff", anchor="start")
    f.label(P(400 * k, -14), "800 pixels", size=11); f.label(P(-6, 300 * k), "600", size=11, anchor="end")
    return f

SQ = [(2, 1), (-1, 2), (-2, -1), (1, -2)]
assert len({dist2(SQ[i], SQ[(i + 1) % 4]) for i in range(4)}) == 1 and dist2(SQ[0], SQ[2]) == dist2(SQ[1], SQ[3]) == 20
assert dist2(SQ[0], SQ[1]) == 10

@fig
def tilted_square():
    f = Fig("tilted_square"); pl = Plane(f, -3, 3, -3, 3, k=34)
    pl.poly([(-2, -2), (2, -2), (2, 2), (-2, 2)], "#f5f5f5", color=GREY)
    pl.poly(SQ, "#c8e6c9")
    for n, p, d in zip("ABCD", SQ, ((0.2, 0.2), (-0.3, 0.2), (-0.3, -0.5), (0.2, -0.5))):
        pl.pt(p, n, dx=d[0], dy=d[1], color="#2e7d32", anchor=("end" if d[0] < 0 else "start"))
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
