"""Figures for class 10 maths Ch 4, Quadratic Equations. Tile pictures count their own tiles and assert
the area identity they show; the pole-in-the-park and right-triangle figures assert the lengths and the
right angle; graphs are sampled from their polynomials, and each root drawn is asserted to be a root
(the number of x-axis meetings is checked against the discriminant)."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class10_math_2 import Graph, fmt, COLS, count_zeros, poly, zero_graph

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, PINK, ORANGE = "#90caf9", "#fff59d", "#a5d6a7", "#f8bbd0", "#ffcc80"

def rect(f, x, y, w, h, fill, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)
    return w * h

def dim(f, p, q, text, off=14, color=INK, size=13):
    """Dimension line beside segment pq (offset along the left normal of p->q), with its label outside."""
    a = dirto(p, q); n = unit(a + 90)
    p2, q2 = add(p, mul(n, off)), add(q, mul(n, off))
    f.seg(p2, q2, color=HELP, w=1.2)
    for e in (p2, q2): f.seg(along(e, a + 90, 5), along(e, a - 90, 5), color=HELP, w=1.2)
    m = mul(add(p2, q2), 0.5); s = 1 if off > 0 else -1
    if abs(n[1]) > 0.5:      # horizontal segment: label above or below
        up = n[1] * s > 0
        f.label(add(m, (0, 8 if up else -20)), text, size=size, bold=True, color=color)
    else:                     # vertical segment: label left or right
        right = n[0] * s > 0
        f.label(add(m, (10 if right else -10, -5)), text, size=size, bold=True, color=color, anchor="start" if right else "end")

# ---------------------------------------------------------------- 4.1 the prayer hall
@fig
def prayer_hall():
    f = Fig("prayer_hall"); u = 8; x = 12
    rect(f, 0, 0, (2 * x + 1) * u, x * u, "#e3f2fd")
    dim(f, P(0, 0), P((2 * x + 1) * u, 0), "(2x + 1) m", off=-14)
    dim(f, P(0, x * u), P(0, 0), "x m", off=-14)
    f.label(P((2 * x + 1) * u / 2, x * u / 2 - 5), "area = 300 m²", size=15, bold=True, color=ASK)
    assert x * (2 * x + 1) == 300
    return f

# ---------------------------------------------------------------- factorising with tiles
@fig
def tiles_2x2_7x_3():
    """(2x + 1)(x + 3) = 2x² + 7x + 3: a rectangle of algebra tiles."""
    f = Fig("tiles_2x2_7x_3"); X, U = 70, 18
    cols = [X, X, U]            # width 2x + 1
    rows = [X, U, U, U]         # height x + 3
    count = {"x²": 0, "x": 0, "1": 0}
    yy = 0
    for h in rows:
        xx = 0
        for w in cols:
            kind = "x²" if (w, h) == (X, X) else ("1" if (w, h) == (U, U) else "x")
            rect(f, xx, -yy - h, w, h, {"x²": BLUE, "x": GREEN, "1": YELLOW}[kind])
            if kind != "1": f.text(P(xx + w / 2, -yy - h / 2 - 5), kind, size=13 if kind == "x²" else 11, bold=True)
            count[kind] += 1; xx += w
        yy += h
    assert count == {"x²": 2, "x": 7, "1": 3}
    W, H = sum(cols), sum(rows)
    f.label(P(W / 2, 14), "2x + 1", size=14, bold=True, color=ASK)
    f.label(P(-10, -H / 2 - 5), "x + 3", size=14, bold=True, color=ASK, anchor="end")
    f.label(P(W + 20, -30), "2 big squares (x²)", anchor="start", size=12)
    f.label(P(W + 20, -52), "7 strips (x)", anchor="start", size=12)
    f.label(P(W + 20, -74), "3 small squares (1)", anchor="start", size=12)
    f.label(P(W + 20, -104), "(2x + 1)(x + 3) = 2x² + 7x + 3", anchor="start", size=13, bold=True, color=ANS)
    return f

# ---------------------------------------------------------------- completing the square
@fig
def complete_square():
    """x² + 6x: an x-by-x square and two 3-by-x strips; the 3-by-3 corner completes (x + 3)²."""
    f = Fig("complete_square"); X, k = 120, 3; U = 18; K = k * U
    rect(f, 0, 0, X, X, BLUE); f.text(P(X / 2, X / 2 - 5), "x²", size=16, bold=True)
    rect(f, X, 0, K, X, GREEN); f.text(P(X + K / 2, X / 2 - 5), "3x", size=13, bold=True)
    rect(f, 0, -K, X, K, GREEN); f.text(P(X / 2, -K / 2 - 5), "3x", size=13, bold=True)
    f.poly([P(X, -K), P(X + K, -K), P(X + K, 0), P(X, 0)], fill="#ffffff", color=ASK)
    for i in range(1, k):
        f.seg(P(X + i * U, -K), P(X + i * U, 0), color=ASK, w=1, dash="3 3"); f.seg(P(X, -K + i * U), P(X + K, -K + i * U), color=ASK, w=1, dash="3 3")
    f.text(P(X + K / 2, -K / 2 - 5), "9", size=14, bold=True, color=ASK)
    f.label(P(X / 2, X + 14), "x", size=14, bold=True); f.label(P(X + K / 2, X + 14), "3", size=14, bold=True)
    f.label(P(-12, X / 2 - 5), "x", size=14, bold=True, anchor="end"); f.label(P(-12, -K / 2 - 5), "3", size=14, bold=True, anchor="end")
    # the identity, checked at several x
    for x in range(-5, 6): assert x * x + 6 * x + 9 == (x + 3) ** 2
    f.label(P(X + K + 24, X - 10), "x² + 6x is the blue and green L-shape.", anchor="start", size=12)
    f.label(P(X + K + 24, X - 32), "Add the missing 3 × 3 corner (9):", anchor="start", size=12)
    f.label(P(X + K + 24, X - 54), "x² + 6x + 9 = (x + 3)², a full square.", anchor="start", size=13, bold=True, color=ANS)
    f.label(P(X + K + 24, X - 84), "The corner is (half of 6)² = 3².", anchor="start", size=12, color=ASK)
    return f

# ---------------------------------------------------------------- the pole in the park
@fig
def pole_park():
    f = Fig("pole_park"); u = 14; R = 6.5 * u
    O = P(0, 0); A, B = P(-R, 0), P(R, 0)
    # P on the circle with BP = 5, AP = 12
    # angle POB from BP² = 2R²(1 − cos POB)
    Pp = along(O, math.degrees(math.acos(1 - 25 / (2 * 6.5 ** 2))), R)
    assert abs(dist(Pp, B) / u - 5) < 1e-9 and abs(dist(Pp, A) / u - 12) < 1e-9
    f.circle(O, R, color=INK, w=2)
    f.seg(A, B, color=HELP, w=1.6, dash="6 4")
    f.seg(A, Pp, color=GIVEN, w=2.4); f.seg(B, Pp, color=ASK, w=2.4)
    for p, n, d in ((A, "A", (-14, -6)), (B, "B", (14, -6)), (Pp, "P", (6, 10))):
        f.dot(p); f.label(add(p, d), n, size=15, bold=True)
    a1, a2 = dirto(Pp, A), dirto(Pp, B)
    assert abs(((a1 - a2) % 360) - 90) < 1e-6 or abs(((a2 - a1) % 360) - 90) < 1e-6
    f.right(Pp, a2 if (a1 - a2) % 360 < 180 else a1)
    f.label(mul(add(Pp, B), 0.5), "x", size=14, bold=True, color=ASK, anchor="start")
    f.label(add(mul(add(Pp, A), 0.5), (-8, 8)), "x + 7", size=14, bold=True, color=GIVEN, anchor="end")
    f.label(P(0, -16), "AB = 13 m (diameter)", size=12, color=HELP)
    return f

@fig
def pole_park_answer():
    f = pole_park(); f.name = "pole_park_answer"
    f.label(P(0, -6.5 * 14 - 26), "BP = 5 m, AP = 12 m: 5² + 12² = 13²", size=13, bold=True, color=ANS)
    return f

# ---------------------------------------------------------------- answers with pictures
def right_tri(name, a, b, la, lb, lc, u=14):
    f = Fig(name); C, Bp, A = P(0, 0), P(a * u, 0), P(0, b * u)
    f.poly([C, Bp, A], fill="#e3f2fd"); f.right(C, 0)
    c = math.hypot(a, b)
    assert abs(dist(Bp, A) / u - c) < 1e-9
    f.label(P(a * u / 2, -20), la, size=13, bold=True)
    f.label(P(-10, b * u / 2 - 5), lb, size=13, bold=True, anchor="end")
    f.label(add(mul(add(A, Bp), 0.5), (10, 8)), lc, size=13, bold=True, color=ASK, anchor="start")
    return f

@fig
def right_triangle_q5(): return right_tri("right_triangle_q5", 12, 5, "base x", "x − 7", "13 cm")
@fig
def right_triangle_q5_answer(): return right_tri("right_triangle_q5_answer", 12, 5, "12 cm", "5 cm", "13 cm (12² + 5² = 169 = 13²)")

@fig
def mango_grove():
    f = Fig("mango_grove"); u = 4
    rect(f, 0, 0, 40 * u, 20 * u, GREEN)
    assert 40 * 20 == 800 and 40 == 2 * 20
    dim(f, P(0, 0), P(40 * u, 0), "length 2x = 40 m", off=-14)
    dim(f, P(0, 20 * u), P(0, 0), "x = 20 m", off=-14)
    f.label(P(20 * u, 10 * u - 5), "800 m²", size=15, bold=True)
    return f

@fig
def park_q5():
    """Rectangles with perimeter 80: area x(40 − x) is at most 400, reached only at x = 20."""
    f = Fig("park_q5"); A = lambda x: x * (40 - x)
    g = Graph(f, 0, 40, 0, 450, kx=7, ky=0.4, xstep=5, ystep=50, title="x = length (m), area = x(40 − x) m²")
    g.curve(A)
    f.seg(g.P(0, 400), g.P(40, 400), color=ASK, w=1.6, dash="6 4")
    f.label(g.P(1, 370), "area 400", size=12, bold=True, color=ASK, anchor="start")
    assert max(A(x / 10) for x in range(0, 401)) == 400 == A(20)
    g.dot(20, 400, "(20, 400): a 20 m × 20 m square", color=ANS, dy=14)
    return f

@fig
def friends_q4():
    """Ages x and 20 − x: four years ago the product was (x − 4)(16 − x), at most 36 < 48."""
    f = Fig("friends_q4"); Pr = lambda x: (x - 4) * (16 - x)
    g = Graph(f, 4, 16, 0, 55, kx=24, ky=3.2, xstep=2, ystep=10, title="x = one friend's age now")
    g.curve(Pr)
    f.seg(g.P(4, 48), g.P(16, 48), color=ASK, w=1.6, dash="6 4")
    f.label(g.P(15.8, 50), "wanted: product 48", size=12, bold=True, color=ASK, anchor="end")
    assert max(Pr(x / 100) for x in range(400, 1601)) == 36 == Pr(10)
    g.dot(10, 36, "highest possible: 36", color=ANS, dy=-22)
    return f

@fig
def nature_q1():
    f = Fig("nature_q1"); W = 210
    r3 = math.sqrt(3)
    cases = [("(i) 2x² − 3x + 5", poly(2, -3, 5), [], 0),
             ("(ii) 3x² − 4√3x + 4", poly(3, -4 * r3, 4), [2 / r3], 1),
             ("(iii) 2x² − 6x + 3", poly(2, -6, 3), [(3 - r3) / 2, (3 + r3) / 2], 2)]
    for i, (name, p, roots, want) in enumerate(cases):
        g = Graph(f, -1, 4, -3, 8, kx=34, ky=14, ox=i * W, labels=False, title=name)
        g.curve(p)
        assert count_zeros(p, -1, 4, roots if want == 1 else []) == want
        for r in roots:
            assert abs(p(r)) < 1e-9; g.dot(r, 0)
    return f

@fig
def disc_examples():
    f = Fig("disc_examples"); W = 230
    cases = [("2x² − 4x + 3: D = −8 < 0", poly(2, -4, 3), [], 0),
             ("3x² − 2x + 1/3: D = 0", poly(3, -2, Fr(1, 3)), [Fr(1, 3)], 1),
             ("x² + 7x − 60: D = 289 > 0", lambda x: (x * x + 7 * x - 60) / 10, [5, -12], 2)]
    for i, (name, p, roots, want) in enumerate(cases):
        box = (-1, 3, -2, 6) if i < 2 else (-14, 7, -8, 4)
        g = Graph(f, *box, kx=160 / (box[1] - box[0]), ky=14, ox=i * W, labels=False, title=name)
        g.curve(p)
        assert count_zeros(p, box[0], box[1], [float(r) for r in roots] if want == 1 else []) == want
        for r in roots:
            assert abs(p(r)) < 1e-9; g.dot(float(r), 0, fmt(r), dy=-22 if i == 1 else 10)
    return f

# ---------------------------------------------------------------- roots found by factorising, on the graph
R2 = math.sqrt(2)
@fig
def roots_q1_i(): return zero_graph("roots_q1_i", (1, -3, -10), [5, -2], -3, 6, -13, 6, 7, 2, ("y = x² − 3x − 10",))
@fig
def roots_q1_ii(): return zero_graph("roots_q1_ii", (2, 1, -6), [Fr(3, 2), -2], -3, 3, -7, 9, 10, 2, ("y = 2x² + x − 6",))
@fig
def roots_q1_iii(): return zero_graph("roots_q1_iii", (R2, 7, 5 * R2), [-R2, -5 / R2], -5, 1, -4, 8, 10, 2, ("y = √2x² + 7x + 5√2", ["−5/√2", "−√2"]))
@fig
def roots_q1_iv(): return zero_graph("roots_q1_iv", (2, -1, Fr(1, 8)), [Fr(1, 4)], -1, 1.5, -0.5, 3, 40, 0.5, ("y = 2x² − x + 1/8",), touch=True, kx=80, xstep=0.5)
@fig
def roots_q1_v(): return zero_graph("roots_q1_v", (100, -20, 1), [Fr(1, 10)], -0.2, 0.4, -1, 8, 14, 1, ("y = 100x² − 20x + 1",), touch=True, kx=300, xstep=0.1)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
