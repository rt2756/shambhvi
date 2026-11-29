"""Figures for class 10 maths Ch 8, Introduction to Trigonometry. Right triangles are built from
their given sides or angles; every side label is asserted against the drawn length (in units of k),
every angle label against the drawn angle, right-angle squares are asserted 90°, and the ratios
quoted in the captions (sin, cos, tan) are asserted from the drawing."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class8_math_4 import shape, ang, rmark, side, mid, centroid, angle_of

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

FILL = "#e3f2fd"

def lab(f, p, q, g, text, val=None, k=1, color=GIVEN, size=13):
    if val is not None:
        assert abs(dist(p, q) / k - val) < 1e-6, f"{f.name}: {text} drawn {dist(p, q) / k:.4f}, expected {val}"
    side(f, p, q, text, g, color=color, size=size)

def rtri(f, names, a, b, k, o=(0, 0), right_at=1, fill=FILL, flip=False):
    """Right triangle with the right angle at the middle name: horizontal leg a, vertical leg b."""
    R = P(*o); H = add(R, (-a * k if flip else a * k, 0)); V = add(R, (0, b * k))
    pts = {1: (V, R, H)}[right_at]
    shape(f, list(pts), names, fill=fill)
    rmark(f, R, H, V)
    return pts

def ang_mark(f, V, P1, P2, label, expect=None, r=22, color=ASK):
    ang(f, V, P1, P2, label, expect, r=r, color=color)

# ---------------------------------------------------------------- 8.1 where right triangles appear
@fig
def scenes():
    f = Fig("scenes")
    # (1) a student looking up at the top of a minar
    E, Bm, T = P(0, 18), P(150, 18), P(150, 150)
    f.seg(P(-10, 0), P(190, 0), color=HELP); f.seg(P(0, 0), E, color=INK, w=3)
    f.poly([P(140, 0), P(160, 0), P(156, 150), P(144, 150)], fill="#d7ccc8", color="#6d4c41")
    f.seg(E, Bm, color=HELP, dash="5 4"); f.seg(E, T, color=ASK, w=2); rmark(f, Bm, E, T, s=8)
    f.label(P(75, -22), "(1) looking up at a tower", size=12, bold=True)
    # (2) a girl on a balcony looking down across a river
    ox = 250
    G, Bt, Fp = P(ox + 10, 120), P(ox + 10, 0), P(ox + 170, 0)
    f.poly([P(ox - 20, 0), P(ox + 10, 0), P(ox + 10, 110), P(ox - 20, 110)], fill="#ffe0b2")
    f.poly([P(ox + 30, -6), P(ox + 150, -6), P(ox + 150, 0), P(ox + 30, 0)], fill="#90caf9", color="#90caf9")
    f.seg(G, Fp, color=ASK, w=2); f.seg(G, Bt, color=HELP, dash="5 4"); f.seg(Bt, Fp, color=HELP, dash="5 4"); rmark(f, Bt, G, Fp, s=8)
    f.dot(G, color=INK); f.dot(Fp, color=ANS)
    f.label(P(ox + 85, -22), "(2) looking down across a river", size=12, bold=True)
    # (3) a balloon moving from A to B
    ox = 500
    O = P(ox, 18); A = P(ox + 60, 140); B = P(ox + 150, 140)
    f.seg(P(ox - 10, 0), P(ox + 190, 0), color=HELP); f.seg(P(ox, 0), O, w=3)
    for X, n in ((A, "A"), (B, "B")):
        f.circle(X, 9, color=ASK, w=2); f.label(add(X, (0, 14)), n, size=12, bold=True)
        f.seg(O, X, color=ASK, w=1.6, dash="5 4"); f.seg(X, P(X[0], 18), color=HELP, dash="3 3")
    f.seg(O, P(ox + 170, 18), color=HELP, dash="5 4")
    f.label(P(ox + 85, -22), "(3) a balloon seen twice", size=12, bold=True)
    return f

# ---------------------------------------------------------------- 8.2 the ratios
@fig
def sides_named():
    f = Fig("sides_named"); k = 34
    for i, (focus, x0) in enumerate((("A", 0), ("C", 230))):
        C, B, A = P(x0 + 5 * k, 3.6 * k), P(x0 + 5 * k, 0), P(x0, 0)
        shape(f, [A, B, C], "ABC", fill=FILL); rmark(f, B, A, C)
        g = centroid([A, B, C])
        if focus == "A":
            ang_mark(f, A, B, C, ""); side(f, B, C, "opposite A", g, color=ASK, size=12)
            side(f, A, B, "adjacent to A", g, color=GIVEN, size=12)
        else:
            ang_mark(f, C, A, B, ""); side(f, A, B, "opposite C", g, color=ASK, size=12)
            side(f, B, C, "adjacent to C", g, color=GIVEN, size=12)
        side(f, A, C, "hypotenuse", g, color=INK, size=12)
    return f

@fig
def same_ratio():
    """P on AC and Q on AC extended, with PM and QN perpendicular to AB: triangles PAM, CAB, QAN are similar."""
    f = Fig("same_ratio"); k = 30; a = 32
    A = P(0, 0); B, C = P(6 * k, 0), along(A, a, 6 * k / math.cos(math.radians(a)))
    Pp = along(A, a, 3.6 * k / math.cos(math.radians(a))); M = P(Pp[0], 0)
    Q = along(A, a, 8.4 * k / math.cos(math.radians(a))); N = P(Q[0], 0)
    f.seg(A, N, color=INK); f.seg(A, Q, color=INK)
    for top, foot, n1, n2 in ((Pp, M, "P", "M"), (C, B, "C", "B"), (Q, N, "Q", "N")):
        f.seg(top, foot, color=ASK if n1 != "C" else INK, w=2.2); rmark(f, foot, A, top, s=8)
        f.dot(top); f.label(add(top, (0, 10)), n1, size=13, bold=True); f.label(add(foot, (0, -20)), n2, size=13, bold=True)
        assert abs(dist(top, foot) / dist(A, top) - math.sin(math.radians(a))) < 1e-9
    f.label(P(-10, -6), "A", size=13, bold=True, anchor="end")
    f.label(P(4 * k, -44), "MP/AP = BC/AC = NQ/AQ: sin A depends only on the angle", size=12, bold=True, color=ANS)
    return f

@fig
def sin_one_third():
    f = Fig("sin_one_third"); k = 36
    A, B = P(0, 0), P(2 * math.sqrt(2) * k, 0); C = P(B[0], k)
    shape(f, [A, B, C], "ABC", fill=FILL); rmark(f, B, A, C); g = centroid([A, B, C])
    lab(f, B, C, g, "k", 1, k); lab(f, A, C, g, "3k", 3, k); lab(f, A, B, g, "2√2 k", 2 * math.sqrt(2), k, color=ASK)
    ang_mark(f, A, B, C, "", r=26)
    return f

def ratio_tri(name, opp, adj, labels, k, angle_at="A", names="ABC", extra=None):
    """Right angle at B; A at the left end of the base, C above B. opp = BC, adj = AB."""
    f = Fig(name); A, B = P(0, 0), P(adj * k, 0); C = P(B[0], opp * k)
    shape(f, [A, B, C], names, fill=FILL); rmark(f, B, A, C); g = centroid([A, B, C])
    hyp = math.hypot(opp, adj)
    lab(f, B, C, g, labels[0], opp, k); lab(f, A, B, g, labels[1], adj, k); lab(f, A, C, g, labels[2], hyp, k)
    if angle_at == "A": ang_mark(f, A, B, C, extra or "", r=26)
    else: ang_mark(f, C, A, B, extra or "", r=26)
    return f

@fig
def tan_4_3(): return ratio_tri("tan_4_3", 4, 3, ("4k", "3k", "5k"), 34)
@fig
def tri_20_21_29():
    f = Fig("tri_20_21_29"); k = 9
    C, B = P(0, 0), P(21 * k, 0); A = P(0, 20 * k)
    shape(f, [A, C, B], "ACB", fill=FILL); rmark(f, C, B, A); g = centroid([A, B, C])
    lab(f, C, B, g, "21", 21, k); lab(f, A, B, g, "29", 29, k); lab(f, A, C, g, "20", 20, k, color=ASK)
    ang_mark(f, B, A, C, "θ", r=30)
    return f
@fig
def tan_one(): return ratio_tri("tan_one", 1, 1, ("k", "k", "√2 k"), 110)
@fig
def opq_7_24_25():
    f = Fig("opq_7_24_25"); k = 9
    Pp, Q = P(0, 0), P(24 * k, 0); O = P(0, 7 * k)
    shape(f, [O, Pp, Q], "OPQ", fill=FILL); rmark(f, Pp, Q, O); g = centroid([O, Pp, Q])
    lab(f, O, Pp, g, "7 cm", 7, k); lab(f, Pp, Q, g, "24 cm", 24, k, color=ASK); lab(f, O, Q, g, "25 cm", 25, k, color=ASK)
    ang_mark(f, Q, O, Pp, "", r=40)
    return f

@fig
def pqr_12_13():
    f = Fig("pqr_12_13"); k = 14
    Q, R = P(0, 0), P(5 * k, 0); Pp = P(0, 12 * k)
    shape(f, [Pp, Q, R], "PQR", fill=FILL); rmark(f, Q, R, Pp); g = centroid([Pp, Q, R])
    lab(f, Pp, Q, g, "12 cm", 12, k); lab(f, Pp, R, g, "13 cm", 13, k)
    return f

@fig
def pqr_5_12_13():
    f = Fig("pqr_5_12_13"); k = 12
    Q, R = P(0, 0), P(12 * k, 0); Pp = P(0, 5 * k)
    shape(f, [Pp, Q, R], "PQR", fill=FILL); rmark(f, Q, R, Pp); g = centroid([Pp, Q, R])
    lab(f, Pp, Q, g, "5 cm", 5, k); lab(f, Q, R, g, "12 cm", 12, k, color=ASK); lab(f, Pp, R, g, "13 cm", 13, k, color=ASK)
    return f

# ---------------------------------------------------------------- 8.3 special angles
@fig
def tri_45():
    f = Fig("tri_45"); k = 120
    A, B, C = P(0, 0), P(k, 0), P(k, k)
    shape(f, [A, B, C], "ABC", fill=FILL); rmark(f, B, A, C); g = centroid([A, B, C])
    lab(f, A, B, g, "a", 1, k); lab(f, B, C, g, "a", 1, k); lab(f, A, C, g, "a√2", math.sqrt(2), k, color=ASK)
    ang_mark(f, A, B, C, "45°", 45, r=30); ang_mark(f, C, A, B, "45°", 45, r=30)
    return f

@fig
def tri_30_60():
    f = Fig("tri_30_60"); k = 70
    B, C = P(0, 0), P(2 * k, 0); A = P(k, math.sqrt(3) * k); D = P(k, 0)
    shape(f, [A, B, C], "ABC", fill=FILL); f.seg(A, D, color=ASK); rmark(f, D, C, A)
    f.dot(D); f.label(add(D, (0, -20)), "D", size=14, bold=True); g = centroid([A, B, D])
    lab(f, A, B, g, "2a", 2, k); lab(f, B, D, g, "a", 1, k); lab(f, D, C, centroid([A, D, C]), "a", 1, k)
    lab(f, A, D, P(k / 2, 0.5 * k), "a√3", math.sqrt(3), k, color=ASK)
    ang_mark(f, B, D, A, "60°", 60, r=26); ang_mark(f, A, B, D, "30°", 30, r=34)
    return f

@fig
def towards_0_and_90():
    f = Fig("towards_0_and_90"); k = 40; x = 0
    for a in (50, 25, 8):
        A, B = P(x, 0), P(x + 4 * k, 0); C = P(B[0], 4 * k * math.tan(math.radians(a)))
        shape(f, [A, B, C], "ABC", fill=FILL); rmark(f, B, A, C)
        ang_mark(f, A, B, C, f"{a}°", a, r=34)
        x += 4 * k + 60
    f.label(P(x / 2 - 30, -40), "As ∠A shrinks to 0°: BC → 0, so sin A → 0; AC → AB, so cos A → 1", size=12, bold=True, color=ANS)
    return f

@fig
def quarter_circle():
    """Radius 1: at angle θ, the point is (cos θ, sin θ). sin grows from 0 to 1, cos falls from 1 to 0."""
    f = Fig("quarter_circle"); R = 200; O = P(0, 0)
    f.carc(O, R, 0, 90, color=INK, w=2)
    f.seg(O, P(R + 20, 0)); f.seg(O, P(0, R + 20))
    for a, col in ((30, "#1e88e5"), (45, "#43a047"), (60, "#e53935")):
        Q = along(O, a, R); F = P(Q[0], 0)
        f.seg(O, Q, color=col, w=2); f.seg(Q, F, color=col, w=2, dash="5 4"); f.dot(Q, color=col)
        assert abs(dist(Q, F) / R - math.sin(math.radians(a))) < 1e-12 and abs(dist(O, F) / R - math.cos(math.radians(a))) < 1e-12
        f.label(add(Q, (8, 4)), f"{a}°: sin = {math.sin(math.radians(a)):.3f}", size=11, bold=True, color=col, anchor="start")
    f.label(P(R / 2, -20), "1 (radius)", size=12, color=HELP)
    f.label(P(-8, R), "1", size=12, color=HELP, anchor="end")
    f.label(P(0, -46), "height = sin θ, across = cos θ (hypotenuse 1)", size=12, bold=True, color=ANS, anchor="start")
    return f

@fig
def ex6_30():
    f = Fig("ex6_30"); k = 26
    B, A = P(0, 0), P(0, 5 * k); C = P(5 * math.sqrt(3) * k, 0)
    shape(f, [A, B, C], "ABC", fill=FILL); rmark(f, B, C, A); g = centroid([A, B, C])
    lab(f, A, B, g, "5 cm", 5, k); ang_mark(f, C, A, B, "30°", 30, r=40)
    lab(f, B, C, g, "5√3 cm", 5 * math.sqrt(3), k, color=ASK); lab(f, A, C, g, "10 cm", 10, k, color=ASK)
    return f

@fig
def ex7_pqr():
    f = Fig("ex7_pqr"); k = 30
    Q, Pp = P(0, 0), P(0, 3 * k); R = P(3 * math.sqrt(3) * k, 0)
    shape(f, [Pp, Q, R], "PQR", fill=FILL); rmark(f, Q, R, Pp); g = centroid([Pp, Q, R])
    lab(f, Pp, Q, g, "3 cm", 3, k); lab(f, Pp, R, g, "6 cm", 6, k)
    ang_mark(f, R, Pp, Q, "30°", 30, r=40); ang_mark(f, Pp, Q, R, "60°", 60, r=24)
    return f

@fig
def identity_tri():
    f = Fig("identity_tri"); k = 40
    A, B = P(0, 0), P(4 * k, 0); C = P(B[0], 3 * k)
    shape(f, [A, B, C], "ABC", fill=FILL); rmark(f, B, A, C); g = centroid([A, B, C])
    side(f, A, B, "AB", g, color=GIVEN); side(f, B, C, "BC", g, color=ASK); side(f, A, C, "AC", g, color=INK)
    ang_mark(f, A, B, C, "A", r=30)
    f.label(P(2 * k, -42), "AB² + BC² = AC²", size=13, bold=True, color=ANS)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
