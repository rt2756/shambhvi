"""Figures for class 10 maths Ch 9, Some Applications of Trigonometry. Each scene is drawn to scale
from its answer (metres × k pixels): every marked angle of elevation or depression is asserted
against the drawn sight line (geo.Fig.angle), right angles are asserted 90°, and each labelled length
is asserted against the drawing."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class8_math_4 import rmark

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

R3 = math.sqrt(3)
BROWN, GREY, SKY, WATER = "#8d6e63", "#b0bec5", "#e3f2fd", "#90caf9"

class Scene:
    def __init__(self, name, k):
        self.f, self.k = Fig(name), k
    def P(self, x, y): return P(x * self.k, y * self.k)
    def ground(self, x0, x1, y=0): self.f.seg(self.P(x0, y), self.P(x1, y), color=HELP, w=1.6)
    def block(self, x, w, h, fill=GREY, y=0):
        self.f.poly([self.P(x, y), self.P(x + w, y), self.P(x + w, y + h), self.P(x, y + h)], fill=fill, color=INK)
    def pole(self, x, y0, y1, color=INK, w=3.4): self.f.seg(self.P(x, y0), self.P(x, y1), color=color, w=w)
    def seg(self, a, b, color=INK, w=2, dash=None): self.f.seg(self.P(*a), self.P(*b), color=color, w=w, dash=dash)
    def sight(self, a, b, color=ASK): self.seg(a, b, color=color, w=1.8, dash="6 4")
    def horiz(self, a, length): self.seg(a, (a[0] + length, a[1]), color=HELP, w=1.2, dash="3 3")
    def angle(self, v, a, b, label, expect, r=26, color=ASK):
        V, A, B = self.P(*v), self.P(*a), self.P(*b)
        a1, a2 = dirto(V, A), dirto(V, B)
        if (a2 - a1) % 360 > 180: a1, a2 = a2, a1
        self.f.angle(V, a1, a2, label, expect, r=r, color=color)
    def right(self, v, a, b, s=8): rmark(self.f, self.P(*v), self.P(*a), self.P(*b), s=s)
    def name(self, p, n, dx=0, dy=8, anchor="middle", color=INK):
        self.f.dot(self.P(*p), color=color); self.f.label(add(self.P(*p), (dx, dy)), n, size=13, bold=True, color=color, anchor=anchor)
    def length(self, a, b, val, text, dx=0, dy=0, anchor="middle", color=GIVEN):
        if val is not None: assert abs(math.dist(a, b) - val) < 1e-6, (self.f.name, text, math.dist(a, b), val)
        m = self.P((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        self.f.label(add(m, (dx, dy)), text, size=12, bold=True, color=color, anchor=anchor)
    def person(self, x, h, color="#5c6bc0"):
        self.f.seg(self.P(x, 0), self.P(x, h), color=color, w=4); self.f.circle(self.P(x, h), 4, color=color, w=2)

# ---------------------------------------------------------------- definitions
@fig
def elevation_depression():
    f = Fig("elevation_depression")
    E = P(0, 40); T = P(170, 140)
    f.seg(E, P(200, 40), color=HELP, dash="4 4"); f.seg(E, T, color=ASK, w=2); f.dot(E); f.dot(T, color=ASK)
    f.angle(E, 0, dirto(E, T), "elevation", None, r=60, color=ASK, lr=95)
    f.label(P(-6, 34), "eye", anchor="end", size=12); f.label(P(175, 146), "object above", anchor="start", size=12)
    E2 = P(300, 140); T2 = P(470, 40)
    f.seg(E2, P(500, 140), color=HELP, dash="4 4"); f.seg(E2, T2, color=GIVEN, w=2); f.dot(E2); f.dot(T2, color=GIVEN)
    f.angle(E2, dirto(E2, T2), 0, "depression", None, r=60, color=GIVEN, lr=95)
    f.label(P(294, 146), "eye", anchor="end", size=12); f.label(P(476, 34), "object below", anchor="start", size=12)
    f.label(P(100, 0), "look up: angle of elevation", size=12, bold=True, color=ASK)
    f.label(P(400, 0), "look down: angle of depression", size=12, bold=True, color=GIVEN)
    return f

@fig
def minar():
    s = Scene("minar", 3.2)
    s.ground(-5, 60); s.block(46, 6, 50, fill="#d7ccc8")
    E, B, C, D = (0, 1.5), (49, 1.5), (49, 50), (49, 0)
    s.person(0, 1.5); s.sight(E, C); s.horiz(E, 49); s.right(B, E, C)
    s.angle(E, B, C, "θ", None, r=30)
    s.name(E, "A", dx=-8, dy=4, anchor="end"); s.name(B, "B", dx=-10, dy=-4, anchor="end"); s.name(C, "C", dx=8, dy=4, anchor="start")
    s.name(D, "D", dy=-20); s.name((0, 0), "E", dy=-20)
    return s.f

# ---------------------------------------------------------------- worked examples
@fig
def ex1_tower():
    s = Scene("ex1_tower", 6); h = 15 * R3
    s.ground(-3, 20); s.pole(15, 0, h, w=5)
    C, B, A = (0, 0), (15, 0), (15, h)
    s.sight(C, A); s.right(B, C, A); s.angle(C, B, A, "60°", 60)
    s.name(C, "C", dy=-20); s.name(B, "B", dy=-20); s.name(A, "A", dx=8, anchor="start")
    s.length(C, B, 15, "15 m", dy=-20)
    return s.f

@fig
def ex2_ladder():
    s = Scene("ex2_ladder", 30); BD = 3.7; DC = BD / R3
    s.ground(-0.5, 4); s.pole(3, 0, 5, w=5)
    D, B, A, C = (3, 0), (3, BD), (3, 5), (3 - DC, 0)
    s.seg(C, B, color=BROWN, w=4); s.right(D, C, B); s.angle(C, D, B, "60°", 60)
    s.name(A, "A", dx=8, anchor="start"); s.name(B, "B", dx=8, anchor="start"); s.name(D, "D", dy=-20); s.name(C, "C", dy=-20)
    s.length(A, B, 1.3, "1.3 m", dx=24, anchor="start"); s.length(B, D, 3.7, "3.7 m", dx=26, anchor="start")
    return s.f

@fig
def ex3_chimney():
    s = Scene("ex3_chimney", 6)
    s.ground(-2, 32); s.block(28.5, 2, 30, fill="#d7ccc8"); s.person(0, 1.5)
    D, E, A = (0, 1.5), (28.5, 1.5), (28.5, 30)
    s.sight(D, A); s.horiz(D, 28.5); s.right(E, D, A); s.angle(D, E, A, "45°", 45)
    s.name(D, "D", dx=-8, anchor="end"); s.name(E, "E", dx=-10, dy=4, anchor="end"); s.name(A, "A", dx=-8, anchor="end")
    s.name((28.5, 0), "B", dy=-20); s.name((0, 0), "C", dy=-20)
    s.length((0, 0), (28.5, 0), 28.5, "28.5 m", dy=-20); s.length((0, 0), D, 1.5, "1.5 m", dx=-10, anchor="end")
    return s.f

@fig
def ex4_flag():
    s = Scene("ex4_flag", 7); AP = 10 * R3; flag = AP - 10
    s.ground(-2, 22); s.block(AP, 3, 10, fill=GREY); s.pole(AP, 10, 10 + flag, color=BROWN, w=3)
    s.f.poly([s.P(AP, 10 + flag), s.P(AP + 3, 10 + flag - 0.8), s.P(AP, 10 + flag - 1.6)], fill="#ff9800", color="#ff9800")
    Pp, A, B, D = (0, 0), (AP, 0), (AP, 10), (AP, 10 + flag)
    s.sight(Pp, B, color=GIVEN); s.sight(Pp, D)
    s.angle(Pp, A, B, "30°", 30, r=46, color=GIVEN); s.angle(Pp, A, D, "45°", 45, r=30)
    s.name(Pp, "P", dy=-20); s.name(A, "A", dy=-20); s.name(B, "B", dx=-8, anchor="end"); s.name(D, "D", dx=-8, anchor="end")
    s.length(A, B, 10, "10 m", dx=34, anchor="start")
    return s.f

@fig
def ex5_shadows():
    s = Scene("ex5_shadows", 4.4); h = 20 * R3
    s.ground(-5, 65); s.pole(60, 0, h, w=5)
    D, C, B, A = (0, 0), (40, 0), (60, 0), (60, h)
    s.sight(D, A, color=GIVEN); s.sight(C, A)
    s.angle(D, B, A, "30°", 30, r=50, color=GIVEN); s.angle(C, B, A, "60°", 60, r=26)
    s.name(D, "D", dy=-20); s.name(C, "C", dy=-20); s.name(B, "B", dy=-20); s.name(A, "A", dx=8, anchor="start")
    s.length(D, C, 40, "40 m", dy=-20); s.length(C, B, 20, "x", dy=-20, color=ASK)
    return s.f

@fig
def ex6_buildings():
    s = Scene("ex6_buildings", 7); PD = 4 * (R3 + 1); H = PD + 8; AC = H
    s.ground(-3, AC + 6); s.block(-2, 2, H, fill=GREY); s.block(AC, 3, 8, fill="#d7ccc8")
    Pp, C, A, B, D = (0, H), (0, 0), (AC, 0), (AC, 8), (0, 8)
    s.horiz(Pp, AC + 4); s.seg(B, D, color=HELP, dash="3 3")
    s.sight(Pp, B, color=GIVEN); s.sight(Pp, A)
    s.angle(Pp, (AC + 4, H), B, "30°", 30, r=60, color=GIVEN); s.angle(Pp, (AC + 4, H), A, "45°", 45, r=32)
    s.right(D, Pp, B)
    s.name(Pp, "P", dx=-8, anchor="end"); s.name(C, "C", dy=-20); s.name(A, "A", dy=-20); s.name(B, "B", dx=10, anchor="start")
    s.name(D, "D", dx=-8, anchor="end"); s.name((AC + 4, H), "Q", dx=8, anchor="start")
    s.length(A, B, 8, "8 m", dx=36, anchor="start")
    return s.f

@fig
def ex7_bridge():
    s = Scene("ex7_bridge", 22); AD = 3 * R3
    A, D, B, Pp = (0, 0), (AD, 0), (AD + 3, 0), (AD, 3)
    s.f.poly([s.P(0, 0), s.P(AD + 3, 0), s.P(AD + 3, -0.6), s.P(0, -0.6)], fill=WATER, color=WATER)
    s.seg((-1, 3), (AD + 4, 3), color=BROWN, w=4)
    s.sight(Pp, A, color=GIVEN); s.sight(Pp, B); s.seg(Pp, D, color=HELP, dash="3 3"); s.right(D, A, Pp)
    s.angle(A, D, Pp, "30°", 30, r=40, color=GIVEN); s.angle(B, Pp, D, "45°", 45, r=30)
    s.name(A, "A", dy=-24); s.name(B, "B", dy=-24); s.name(D, "D", dy=-24); s.name(Pp, "P", dy=10)
    s.length(D, Pp, 3, "3 m", dx=8, anchor="start")
    return s.f

# ---------------------------------------------------------------- exercise answers
@fig
def q1_rope():
    s = Scene("q1_rope", 9); h = 10
    base = 20 * R3 / 2
    s.ground(-2, base + 3); s.pole(base, 0, h, w=5)
    A, C, B = (0, 0), (base, h), (base, 0)
    s.seg(A, C, color=BROWN, w=2.4); s.right(B, A, C); s.angle(A, B, C, "30°", 30, r=40)
    s.length(A, C, 20, "20 m", dx=-8, dy=8, anchor="end"); s.length(B, C, None, "h", dx=10, anchor="start", color=ASK)
    s.name(A, "A", dy=-20); s.name(B, "B", dy=-20); s.name(C, "C", dx=8, anchor="start")
    return s.f

@fig
def q2_tree():
    s = Scene("q2_tree", 16); h1 = 8 / R3
    s.ground(-1, 10); s.pole(0, 0, h1, color=BROWN, w=6)
    B, C, A = (0, 0), (0, h1), (8, 0)
    s.seg(C, A, color="#43a047", w=5); s.right(B, A, C); s.angle(A, C, B, "30°", 30, r=34)
    s.length(B, A, 8, "8 m", dy=-20); s.name(B, "B", dy=-20); s.name(C, "C", dx=-8, anchor="end"); s.name(A, "A", dy=-20)
    assert abs(math.dist(C, A) - 16 / R3) < 1e-9
    return s.f

@fig
def q3_slides():
    s = Scene("q3_slides", 30)
    s.ground(-0.5, 9)
    for x0, h, a, col in ((0, 1.5, 30, GIVEN), (5.8, 3, 60, ASK)):
        base = h / math.tan(math.radians(a)); top = (x0 + base, h); foot = (x0, 0)
        s.pole(x0 + base, 0, h, w=3); s.seg(foot, top, color=col, w=4)
        s.right((x0 + base, 0), foot, top); s.angle(foot, (x0 + base, 0), top, f"{a}°", a, r=28, color=col)
        L = h / math.sin(math.radians(a)); assert abs(math.dist(foot, top) - L) < 1e-9
        s.length((x0 + base, 0), top, h, f"{h:g} m", dx=10, anchor="start")
    return s.f

@fig
def q6_boy():
    s = Scene("q6_boy", 3.2); d1, d2 = 28.5 * R3, 28.5 / R3
    s.ground(-3, d1 + 6); s.block(d1, 4, 30, fill=GREY)
    E1, E2, T = (0, 1.5), (d1 - d2, 1.5), (d1, 30)
    s.person(0, 1.5); s.person(d1 - d2, 1.5); s.horiz(E1, d1)
    s.sight(E1, T, color=GIVEN); s.sight(E2, T)
    s.angle(E1, (d1, 1.5), T, "30°", 30, r=46, color=GIVEN); s.angle(E2, (d1, 1.5), T, "60°", 60, r=24)
    s.length((0, 0), (d1 - d2, 0), 19 * R3, "walked 19√3 m", dy=-22, color=ANS)
    s.length((d1, 1.5), T, 28.5, "28.5 m", dx=36, anchor="start")
    return s.f

@fig
def q7_tower_on_building():
    s = Scene("q7_tower_on_building", 7); top = 20 * R3
    s.ground(-2, 26); s.block(20, 3, 20, fill=GREY); s.pole(20, 20, top, color=INK, w=3)
    O, Bb, Tt = (0, 0), (20, 20), (20, top)
    s.sight(O, (20, 20), color=GIVEN); s.sight(O, Tt)
    s.angle(O, (20, 0), (20, 20), "45°", 45, r=50, color=GIVEN); s.angle(O, (20, 0), Tt, "60°", 60, r=26)
    s.length((20, 0), (20, 20), 20, "20 m", dx=-10, anchor="end")
    return s.f

@fig
def q8_statue():
    s = Scene("q8_statue", 28); h = 0.8 * (R3 + 1)
    s.ground(-0.4, h + 1); s.block(h - 0.3, 0.6, h, fill="#d7ccc8"); s.pole(h, h, h + 1.6, color="#6d4c41", w=6)
    O = (0, 0)
    s.sight(O, (h, h), color=GIVEN); s.sight(O, (h, h + 1.6))
    s.angle(O, (h, 0), (h, h), "45°", 45, r=40, color=GIVEN); s.angle(O, (h, 0), (h, h + 1.6), "60°", 60, r=24)
    s.length((h, h), (h, h + 1.6), 1.6, "1.6 m", dx=14, anchor="start")
    return s.f

@fig
def q9_tower_building():
    s = Scene("q9_tower_building", 5); d = 50 / R3; hb = 50 / 3
    s.ground(-3, d + 5); s.pole(0, 0, 50, w=5); s.block(d, 3, hb, fill=GREY)
    s.sight((0, 0), (d, hb), color=GIVEN); s.sight((d, 0), (0, 50))
    s.angle((0, 0), (d, 0), (d, hb), "30°", 30, r=44, color=GIVEN); s.angle((d, 0), (0, 50), (0, 0), "60°", 60, r=26)
    s.length((0, 0), (0, 50), 50, "50 m", dx=-10, anchor="end")
    return s.f

@fig
def q10_poles():
    s = Scene("q10_poles", 4); h = 20 * R3
    s.ground(-2, 82); s.pole(0, 0, h, w=4); s.pole(80, 0, h, w=4)
    Pp = (20, 0)
    s.sight(Pp, (0, h)); s.sight(Pp, (80, h), color=GIVEN)
    s.angle(Pp, (0, 0), (0, h), "60°", 60, r=26); s.angle(Pp, (80, 0), (80, h), "30°", 30, r=44, color=GIVEN)
    s.length((0, 0), Pp, 20, "20 m", dy=-20); s.length(Pp, (80, 0), 60, "60 m", dy=-20)
    s.name(Pp, "P", dy=10)
    return s.f

@fig
def q11_canal():
    s = Scene("q11_canal", 7); w = 10; h = 10 * R3
    s.f.poly([s.P(0, 0), s.P(w, 0), s.P(w, -1.2), s.P(0, -1.2)], fill=WATER, color=WATER)
    s.ground(-1, w + 22); s.pole(0, 0, h, w=5)
    C, D = (w, 0), (w + 20, 0)
    s.sight(C, (0, h)); s.sight(D, (0, h), color=GIVEN)
    s.angle(C, (0, 0), (0, h), "60°", 60, r=26); s.angle(D, (0, 0), (0, h), "30°", 30, r=44, color=GIVEN)
    s.length(C, D, 20, "20 m", dy=-20); s.name((0, 0), "B", dy=-22); s.name(C, "C", dy=-22); s.name(D, "D", dy=-22); s.name((0, h), "A", dx=-8, anchor="end")
    return s.f

@fig
def q12_cable():
    s = Scene("q12_cable", 7); top = 7 + 7 * R3
    s.ground(-3, 11); s.block(-2, 2, 7, fill=GREY); s.pole(7, 0, top, w=4)
    E = (0, 7)
    s.horiz(E, 7); s.sight(E, (7, top)); s.sight(E, (7, 0), color=GIVEN)
    s.angle(E, (7, 7), (7, top), "60°", 60, r=26); s.angle(E, (7, 7), (7, 0), "45°", 45, r=40, color=GIVEN)
    s.length((-2, 0), (-2, 7), 7, "7 m", dx=-10, anchor="end")
    return s.f

@fig
def q13_ships():
    s = Scene("q13_ships", 1.9); far, near = 75 * R3, 75
    s.f.poly([s.P(0, 0), s.P(far + 10, 0), s.P(far + 10, -4), s.P(0, -4)], fill=WATER, color=WATER)
    s.block(-4, 4, 75, fill="#eceff1"); E = (0, 75)
    s.horiz(E, far + 5); s.sight(E, (near, 0), color=GIVEN); s.sight(E, (far, 0))
    s.angle(E, (far + 5, 75), (near, 0), "45°", 45, r=30, color=GIVEN); s.angle(E, (far + 5, 75), (far, 0), "30°", 30, r=58)
    for x in (near, far): s.f.poly([s.P(x - 4, 0), s.P(x + 4, 0), s.P(x + 3, 3), s.P(x - 3, 3)], fill="#5d4037", color="#5d4037")
    s.length((near, 0), (far, 0), 75 * (R3 - 1), "75(√3 − 1) m", dy=-22, color=ANS)
    s.length((-4, 0), (-4, 75), 75, "75 m", dx=-10, anchor="end")
    return s.f

@fig
def q14_balloon():
    s = Scene("q14_balloon", 1.3); x1, x2 = 87 / R3, 87 * R3
    s.ground(-5, x2 + 10); s.person(0, 1.2); E = (0, 1.2)
    s.horiz(E, x2 + 5); s.seg((x1, 88.2), (x2, 88.2), color=HELP, dash="5 4")
    for x, a, col, r in ((x1, 60, ASK, 24), (x2, 30, GIVEN, 50)):
        s.sight(E, (x, 88.2), color=col); s.f.circle(s.P(x, 88.2 + 4), 7, color=col, w=2)
        s.angle(E, (x2 + 5, 1.2), (x, 88.2), f"{a}°", a, r=r, color=col)
    s.length((x1, 88.2), (x2, 88.2), 58 * R3, "58√3 m", dy=12, color=ANS)
    return s.f

@fig
def q15_car():
    s = Scene("q15_car", 3); h = 30
    s.ground(-3, h * R3 + 5); s.pole(0, 0, h, w=5); T = (0, h)
    s.horiz(T, h * R3 + 3)
    for x, a, col, r in ((h * R3, 30, GIVEN, 60), (h / R3, 60, ASK, 30)):
        s.sight(T, (x, 0), color=col); s.angle(T, (h * R3 + 3, h), (x, 0), f"{a}°", a, r=r, color=col)
        s.f.poly([s.P(x - 2, 0), s.P(x + 2, 0), s.P(x + 2, 1.5), s.P(x - 2, 1.5)], fill=col, color=col)
    s.length((h / R3, 0), (h * R3, 0), 2 * h / R3, "6 s", dy=-20, color=GIVEN)
    s.length((0, 0), (h / R3, 0), h / R3, "? s", dy=-20, color=ASK)
    return s.f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
