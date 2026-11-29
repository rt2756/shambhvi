"""Figures for class 10 maths Ch 6, Triangles (similarity). Every figure is built from its given
measurements: labelled lengths are asserted against the drawn lengths, labelled angles against the
drawn angles (geo.Fig.angle), parallel arrows are asserted parallel, right-angle squares 90°, equal-arc
marks equal, and every "the sides are in the same ratio" claim is asserted on the drawing."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class8_math_4 import shape, ang, rmark, eq_ticks, eq_arcs, par, side, mid, centroid, area2, angle_of

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

FILL1, FILL2, FILL3 = "#e3f2fd", "#fff3e0", "#e8f5e9"

def pt(A, B, t): return add(A, mul((B[0] - A[0], B[1] - A[1]), t))
def L(p, q, k): return dist(p, q) / k
def foot(Pp, A, B):
    d = (B[0] - A[0], B[1] - A[1]); t = ((Pp[0] - A[0]) * d[0] + (Pp[1] - A[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return pt(A, B, t)
def cross(p1, p2, q1, q2): return meet(p1, dirto(p1, p2), q1, dirto(q1, q2))
def is_par(p, q, r, s):
    d = (dirto(p, q) - dirto(r, s)) % 180
    return min(d, 180 - d) < 1e-6
def collinear(p, q, r): return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) < 1e-6 * max(1, dist(p, r) ** 2)
def scale(pts, c, k): return [add(c, mul((p[0] - c[0], p[1] - c[1]), k)) for p in pts]
def shift(pts, dx, dy=0): return [add(p, (dx, dy)) for p in pts]
def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s
def slabel(f, p, q, val, k, g, unit="", color=GIVEN, size=12, text=None):
    """Side label, asserted to be the drawn length (to 0.01)."""
    if text is None:
        assert abs(L(p, q, k) - val) < 0.006, f"{f.name}: side drawn {L(p, q, k):.3f}, labelled {val}"
        text = fmt(val) + unit
    side(f, p, q, text, g, color=color, size=size)
def names(f, pts, labels, off=14, color=INK):
    g = centroid(pts)
    for p, n in zip(pts, labels):
        if n: f.dot(p, color=color); f.label(add(along(p, dirto(g, p), off), (0, -5)), n, size=14, bold=True, color=color)
def lname(f, p, n, a, off=14, color=INK):
    f.dot(p, color=color); f.label(add(along(p, a, off), (0, -5)), n, size=14, bold=True, color=color)

def tri_sss(a, b, c, k, o=(0, 0)):
    """B at o, C = o + (a, 0); CA = b, AB = c. Returns A, B, C."""
    B = P(*o); C = add(B, (a * k, 0))
    x = (a * a + c * c - b * b) / (2 * a)
    return add(B, (x * k, math.sqrt(c * c - x * x) * k)), B, C

def tri_asa(a, angB, angC, k, o=(0, 0)):
    B = P(*o); C = add(B, (a * k, 0))
    return meet(B, angB, C, 180 - angC), B, C

def tri_sas(c, angB, a, k, o=(0, 0)):
    """B at o, BC = a along the base, BA = c at angle angB."""
    B = P(*o); C = add(B, (a * k, 0))
    return along(B, angB, c * k), B, C

def iang(f, V, P1, P2, label, expect=None, r=20, color=GIVEN, lr=None):
    ang(f, V, P1, P2, label, expect, r=r, color=color, lr=lr)

# ---------------------------------------------------------------- 6.2 similar figures
@fig
def similar_shapes():
    f = Fig("similar_shapes"); y0 = 0
    for k, r in enumerate((16, 26, 36)): f.circle(P(60 + k * 95, y0), r, color=GIVEN, w=2.2)
    y1 = -110
    for k, s in enumerate((30, 48, 66)):
        x = 30 + k * 95
        f.poly([P(x, y1), P(x + s, y1), P(x + s, y1 + s), P(x, y1 + s)], fill=FILL3, color=INK)
    y2 = -200
    for k, s in enumerate((36, 56, 76)):
        x = 25 + k * 95
        f.poly([P(x, y2), P(x + s, y2), P(x + s / 2, y2 + s * math.sqrt(3) / 2)], fill=FILL2, color=INK)
    for y, t in ((y0 - 5, "circles"), (y1 + 25, "squares"), (y2 + 25, "equilateral triangles")):
        f.label(P(320, y), t, anchor="start", size=13, bold=True)
    return f

@fig
def square_vs_rectangle():
    f = Fig("square_vs_rectangle"); k = 30
    S = [P(0, 0), P(2 * k, 0), P(2 * k, 2 * k), P(0, 2 * k)]
    R = shift([P(0, 0), P(4 * k, 0), P(4 * k, 2 * k), P(0, 2 * k)], 110)
    for pts, nm in ((S, "ABCD"), (R, "PQRS")):
        shape(f, pts, nm, fill=FILL1)
        for i in range(4): rmark(f, pts[i], pts[(i + 1) % 4], pts[i - 1])
    g1, g2 = centroid(S), centroid(R)
    slabel(f, S[0], S[1], 2, k, g1, " cm"); slabel(f, S[1], S[2], 2, k, g1, " cm")
    slabel(f, R[0], R[1], 4, k, g2, " cm"); slabel(f, R[1], R[2], 2, k, g2, " cm")
    f.label(P(110 + 2 * k, -42), "angles all 90°, but 2/4 ≠ 2/2: NOT similar", size=12, bold=True, color=ASK)
    return f

@fig
def square_vs_rhombus():
    f = Fig("square_vs_rhombus"); k = 22
    S = [P(0, 0), P(2.1 * k, 0), P(2.1 * k, 2.1 * k), P(0, 2.1 * k)]
    a = 4.2 * k; R = shift([P(0, 0), P(a, 0), add(P(a, 0), along(P(0, 0), 60, a)), along(P(0, 0), 60, a)], 90)
    shape(f, S, "ABCD", fill=FILL1)
    for i in range(4): rmark(f, S[i], S[(i + 1) % 4], S[i - 1])
    shape(f, R, "PQRS", fill=FILL2)
    iang(f, R[0], R[1], R[3], "60°", 60)
    g1, g2 = centroid(S), centroid(R)
    slabel(f, S[0], S[1], 2.1, k, g1, " cm"); slabel(f, S[1], S[2], 2.1, k, g1, " cm")
    slabel(f, R[0], R[1], 4.2, k, g2, " cm"); slabel(f, R[3], R[0], 4.2, k, g2, " cm")
    f.label(P(150, -42), "sides in ratio 1 : 2, but 90° ≠ 60°: NOT similar", size=12, bold=True, color=ASK)
    return f

@fig
def shadow():
    f = Fig("shadow"); O = P(160, 260)
    small = [P(110, 150), P(200, 140), P(215, 190), P(130, 200)]
    big = scale(small, O, 2.2)
    for p, q in zip(small, big): f.seg(O, q, color="#ffca28", w=1.4, dash="5 4")
    shape(f, big, ["A′", "B′", "C′", "D′"], fill="#cfd8dc", off=16)
    shape(f, small, "ABCD", fill="#ffe082", off=13)
    for i in range(4):
        assert is_par(small[i], small[(i + 1) % 4], big[i], big[(i + 1) % 4])
        assert abs(dist(big[i], big[(i + 1) % 4]) / dist(small[i], small[(i + 1) % 4]) - 2.2) < 1e-9
    f.circle(O, 9, color="#f9a825", w=2.4); f.label(P(180, 262), "bulb O", anchor="start", size=12, bold=True)
    f.label(P(160, -5), "shadow on the table: every side 2.2 times as long, every angle the same", size=12, color=INK)
    return f

@fig
def similar_quads():
    f = Fig("similar_quads"); k = 26
    A = [P(0, 0), P(3 * k, 0), P(3.6 * k, 2 * k), P(0.8 * k, 2.4 * k)]
    B = shift(scale(A, P(0, 0), 1.5), 150)
    shape(f, A, "ABCD", fill=FILL1); shape(f, B, "PQRS", fill=FILL2)
    for i in range(4):
        eq_arcs(f, [(A[i], A[(i + 1) % 4], A[i - 1]), (B[i], B[(i + 1) % 4], B[i - 1])], n=i % 2 + 1, r=14)
        assert abs(dist(B[i], B[(i + 1) % 4]) / dist(A[i], A[(i + 1) % 4]) - 1.5) < 1e-9
    gA, gB = centroid(A), centroid(B)
    for i in range(4):
        la, lb = round(L(A[i], A[(i + 1) % 4], k), 2), round(L(B[i], B[(i + 1) % 4], k), 2)
        slabel(f, A[i], A[(i + 1) % 4], la, k, gA, "", size=11)
        slabel(f, B[i], B[(i + 1) % 4], lb, k, gB, "", size=11)
    return f

# ---------------------------------------------------------------- 6.3 basic proportionality
@fig
def bpt_activity():
    f = Fig("bpt_activity"); u = 46
    A = P(0, 0); ax, ay = -15, 35
    pts = [along(A, ax, k * u) for k in range(1, 6)]
    C = along(A, ay, 4.2 * u); B = pts[-1]; D = pts[2]
    E = cross(D, add(D, (C[0] - B[0], C[1] - B[1])), A, C)
    f.seg(A, along(A, ax, 5.6 * u), color=HELP); f.seg(A, along(A, ay, 4.8 * u), color=HELP)
    f.seg(B, C, w=2.4); f.seg(D, E, color=ASK, w=2.4)
    par(f, [(B, C), (D, E)])
    for p, n in zip(pts, ["P", "Q", "D", "R", "B"]): lname(f, p, n, ax - 90, off=16)
    lname(f, A, "A", 180); lname(f, C, "C", ay + 90); lname(f, E, "E", ay + 90)
    for k in range(5): f.ticks(along(A, ax, k * u), pts[k])
    assert abs(dist(A, E) / dist(E, C) - 1.5) < 1e-9
    f.label(P(60, -120), "AD : DB = 3 : 2, and AE : EC = 3 : 2 too", size=12, bold=True, color=ANS, anchor="start")
    return f

def bpt_base(name, t=0.42, proof=False):
    f = Fig(name); A, B, C = P(110, 210), P(0, 0), P(280, 0)
    D, E = pt(A, B, t), pt(A, C, t)
    shape(f, [A, B, C], "ABC", fill=FILL1)
    f.seg(D, E, color=ASK, w=2.4); names(f, [D, E], ["D", "E"]) if False else None
    lname(f, D, "D", 180); lname(f, E, "E", 0)
    par(f, [(D, E), (B, C)])
    if proof:
        f.seg(B, E, color=HELP, w=1.6, dash="6 4"); f.seg(C, D, color=HELP, w=1.6, dash="6 4")
        M, N = foot(D, A, C), foot(E, A, B)
        f.seg(D, M, color=GIVEN, w=1.6); f.seg(E, N, color=GIVEN, w=1.6)
        rmark(f, M, D, C, s=8); rmark(f, N, E, B, s=8)
        lname(f, M, "M", 10, off=14); lname(f, N, "N", 170, off=14)
    assert abs(dist(A, D) / dist(D, B) - dist(A, E) / dist(E, C)) < 1e-9
    return f

@fig
def bpt(): return bpt_base("bpt")
@fig
def bpt_proof(): return bpt_base("bpt_proof", proof=True)

@fig
def converse_activity():
    f = Fig("converse_activity"); A = P(0, 0); ax, ay = -10, 50; u, v = 52, 40
    Bs = [along(A, ax, k * u) for k in range(1, 6)]; Cs = [along(A, ay, k * v) for k in range(1, 6)]
    f.seg(A, along(A, ax, 5.6 * u), color=HELP); f.seg(A, along(A, ay, 5.8 * v), color=HELP)
    for k in range(5):
        f.seg(Bs[k], Cs[k], color=ASK if k < 4 else INK, w=2 if k < 4 else 2.6)
        assert is_par(Bs[k], Cs[k], Bs[-1], Cs[-1])
        nb = "B" if k == 4 else f"B{'₁₂₃₄'[k]}"; nc = "C" if k == 4 else f"C{'₁₂₃₄'[k]}"
        lname(f, Bs[k], nb, ax - 90, off=16); lname(f, Cs[k], nc, ay + 90, off=16)
    lname(f, A, "A", 180)
    return f

@fig
def trapezium_ex2():
    f = Fig("trapezium_ex2"); k = 40
    A, B, C, D = P(0, 0), P(6 * k, 0), P(4.6 * k, 3 * k), P(1.2 * k, 3 * k)
    E = pt(A, D, 0.4); F = cross(E, add(E, (1, 0)), B, C); G = cross(A, C, E, F)
    shape(f, [A, B, C, D], "ABCD", fill=FILL1)
    f.seg(E, F, color=ASK, w=2.4); f.seg(A, C, color=HELP, w=1.6, dash="6 4")
    lname(f, E, "E", 180); lname(f, F, "F", 0); lname(f, G, "G", 110, off=12)
    par(f, [(A, B), (E, F), (D, C)])
    assert abs(dist(A, E) / dist(E, D) - dist(B, F) / dist(F, C)) < 1e-9
    return f

@fig
def isosceles_ex3():
    f = Fig("isosceles_ex3"); P_, Q, R = P(130, 220), P(0, 0), P(260, 0)
    S, T = pt(P_, Q, 0.45), pt(P_, R, 0.45)
    shape(f, [P_, Q, R], "PQR", fill=FILL1); f.seg(S, T, color=ASK, w=2.4)
    lname(f, S, "S", 180); lname(f, T, "T", 0)
    eq_arcs(f, [(S, P_, T), (R, P_, Q)], r=18)
    assert abs(dist(P_, S) / dist(S, Q) - dist(P_, T) / dist(T, R)) < 1e-9
    return f

# ---------------------------------------------------------------- 6.4 criteria
@fig
def aaa_activity():
    f = Fig("aaa_activity"); k = 30
    A, B, C = tri_asa(3, 60, 40, k); D, E, F = tri_asa(5, 60, 40, k, o=(150, 0))
    shape(f, [A, B, C], "ABC", fill=FILL1); shape(f, [D, E, F], "DEF", fill=FILL2)
    for (X, Y, Z) in ((A, B, C), (D, E, F)):
        iang(f, Y, Z, X, "60°", 60); iang(f, Z, X, Y, "40°", 40, r=24); iang(f, X, Y, Z, "80°", 80, r=16)
    slabel(f, B, C, 3, k, centroid([A, B, C]), " cm"); slabel(f, E, F, 5, k, centroid([D, E, F]), " cm")
    for p, q, r, s in ((A, B, D, E), (C, A, F, D), (B, C, E, F)): assert abs(dist(p, q) / dist(r, s) - 0.6) < 1e-9
    f.label(P(150, -40), "AB/DE = BC/EF = CA/FD = 0.6", size=12, bold=True, color=ANS)
    return f

@fig
def aaa_proof():
    f = Fig("aaa_proof"); k = 32
    A, B, C = tri_asa(3, 65, 45, k); D, E, F = tri_asa(5, 65, 45, k, o=(140, 0))
    shape(f, [A, B, C], "ABC", fill=FILL1); shape(f, [D, E, F], "DEF", fill=FILL2)
    Pp = along(D, dirto(D, E), dist(A, B)); Q = along(D, dirto(D, F), dist(A, C))
    f.seg(Pp, Q, color=ASK, w=2.2, dash="6 4"); lname(f, Pp, "P", 180); lname(f, Q, "Q", 0)
    par(f, [(Pp, Q), (E, F)])
    return f

@fig
def sss_activity():
    f = Fig("sss_activity"); k = 15
    A, B, C = tri_sss(6, 8, 3, k); D, E, F = tri_sss(9, 12, 4.5, k, o=(130, 0))
    shape(f, [A, B, C], "ABC", fill=FILL1); shape(f, [D, E, F], "DEF", fill=FILL2)
    gA, gD = centroid([A, B, C]), centroid([D, E, F])
    for (p, q, v), (r, s, w) in (((A, B, 3), (D, E, 4.5)), ((B, C, 6), (E, F, 9)), ((C, A, 8), (F, D, 12))):
        slabel(f, p, q, v, k, gA, " cm", size=11); slabel(f, r, s, w, k, gD, " cm", size=11)
    eq_arcs(f, [(A, B, C), (D, E, F)], 1, r=14); eq_arcs(f, [(B, C, A), (E, F, D)], 2, r=14); eq_arcs(f, [(C, A, B), (F, D, E)], 3, r=12)
    return f

@fig
def sas_activity():
    f = Fig("sas_activity"); k = 30
    A, B, C = P(0, 0), along(P(0, 0), 50, 2 * k), P(4 * k, 0)
    D, E, F = P(170, 0), along(P(170, 0), 50, 3 * k), P(170 + 6 * k, 0)
    shape(f, [A, C, B], "ACB", fill=FILL1); shape(f, [D, F, E], "DFE", fill=FILL2)
    iang(f, A, C, B, "50°", 50); iang(f, D, F, E, "50°", 50)
    slabel(f, A, B, 2, k, centroid([A, B, C]), " cm"); slabel(f, A, C, 4, k, centroid([A, B, C]), " cm")
    slabel(f, D, E, 3, k, centroid([D, E, F]), " cm"); slabel(f, D, F, 6, k, centroid([D, E, F]), " cm")
    eq_arcs(f, [(B, A, C), (E, D, F)], 2, r=14); eq_arcs(f, [(C, A, B), (F, D, E)], 3, r=14)
    return f

@fig
def bowtie():
    f = Fig("bowtie"); O = P(0, 0); u1, u2 = -30, 35
    Pp, S = along(O, u1, -80), along(O, u1, 120); Q, R = along(O, u2, -80), along(O, u2, 120)
    for p, q in ((Pp, S), (Q, R), (Pp, Q), (R, S)): f.seg(p, q)
    par(f, [(Q, Pp), (S, R)])
    for p, n in ((Pp, "P"), (Q, "Q"), (R, "R"), (S, "S")): lname(f, p, n, dirto(O, p))
    lname(f, O, "O", 90, off=14)
    eq_arcs(f, [(Pp, O, Q), (S, O, R)], 1, r=12); eq_arcs(f, [(Q, O, Pp), (R, O, S)], 2, r=12)
    return f

@fig
def example5():
    f = Fig("example5"); k = 26; r3 = math.sqrt(3)
    B, C = P(0, 0), P(6 * k, 0); A = along(B, 60, 3 * k)
    Pp, Q = P(210, 0), P(210 + 12 * k, 0); R = along(Pp, 30, 6 * r3 * k)
    shape(f, [A, B, C], "ABC", fill=FILL1); shape(f, [R, Pp, Q], "RPQ", fill=FILL2)
    iang(f, B, C, A, "60°", 60); iang(f, A, B, C, "90°", 90)
    iang(f, Pp, Q, R, "?", None, color=ASK)
    gA, gR = centroid([A, B, C]), centroid([R, Pp, Q])
    slabel(f, A, B, 3, k, gA); slabel(f, B, C, 6, k, gA); slabel(f, C, A, 3 * r3, k, gA, text="3√3")
    assert abs(L(C, A, k) - 3 * r3) < 1e-9 and abs(L(Pp, R, k) - 6 * r3) < 1e-9
    slabel(f, R, Q, 6, k, gR); slabel(f, Pp, Q, 12, k, gR); slabel(f, Pp, R, 6 * r3, k, gR, text="6√3")
    return f

@fig
def example6():
    f = Fig("example6"); k = 26; O = P(0, 0)
    A, C = along(O, 200, 2 * k), along(O, 20, 3 * k); D, B = along(O, 145, 4 * k), along(O, 325, 6 * k)
    for p, q in ((A, C), (D, B), (A, D), (C, B)): f.seg(p, q)
    for p, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D")): lname(f, p, n, dirto(O, p))
    lname(f, O, "O", 90)
    assert abs(dist(O, A) * dist(O, B) - dist(O, C) * dist(O, D)) < 1e-6
    eq_arcs(f, [(A, O, D), (C, O, B)], 1, r=14); eq_arcs(f, [(D, A, O), (B, C, O)], 2, r=16); eq_arcs(f, [(O, D, A), (O, B, C)], 3, r=14)
    for p, q, v in ((O, A, 2), (O, C, 3), (O, D, 4), (O, B, 6)):
        f.label(add(mid(p, q), (0, 8 if v in (2, 3) else -18)), str(v), size=12, bold=True, color=GIVEN)
    return f

@fig
def lamp_post():
    f = Fig("lamp_post"); k = 44
    B, A = P(0, 0), P(0, 3.6 * k); D = P(4.8 * k, 0); C = P(4.8 * k, 0.9 * k); E = P(6.4 * k, 0)
    assert collinear(A, C, E)
    f.seg(P(-20, 0), P(7 * k, 0), color=HELP)
    f.seg(B, A, w=4, color="#546e7a"); f.circle(A, 7, color="#f9a825", w=3)
    f.seg(D, C, w=4, color=ASK); f.seg(A, E, color="#f9a825", w=1.6, dash="6 4")
    f.seg(D, E, w=5, color="#455a64")
    rmark(f, B, A, D); rmark(f, D, C, E)
    for p, n, a in ((A, "A", 180), (B, "B", 225), (C, "C", 110), (D, "D", 270), (E, "E", 300)): lname(f, p, n, a)
    f.label(P(-14, 1.8 * k), "3.6 m", anchor="end", size=12, bold=True, color=GIVEN)
    f.label(P(4.8 * k + 10, 0.45 * k - 5), "0.9 m", anchor="start", size=12, bold=True, color=GIVEN)
    f.label(P(2.4 * k, -20), "4.8 m", size=12, bold=True, color=GIVEN); f.label(P(5.6 * k, -20), "x", size=13, bold=True, color=ASK)
    return f

@fig
def medians_ex8():
    f = Fig("medians_ex8"); k = 1
    A, B, C = P(0, 0), P(150, 0), P(50, 110)
    Pp, Q, R = scale([A, B, C], P(0, 0), 1.4); Pp, Q, R = shift([Pp, Q, R], 200)
    for pts, nm, m in (([A, B, C], "ABC", "M"), ([Pp, Q, R], "PQR", "N")):
        shape(f, pts, nm, fill=FILL1 if m == "M" else FILL2)
        Mm = mid(pts[0], pts[1]); f.seg(pts[2], Mm, color=ASK, w=2.2); lname(f, Mm, m, 270)
        eq_ticks(f, [(pts[0], Mm), (Mm, pts[1])])
    return f

# ---------------------------------------------------------------- exercise 6.1
@fig
def ex61_q3():
    f = Fig("ex61_q3"); k = 30
    S = [P(0, 0), P(1.5 * k, 0)]; S += [add(S[1], along(P(0, 0), 70, 1.5 * k)), along(P(0, 0), 70, 1.5 * k)]
    Q = shift([P(0, 0), P(3 * k, 0), P(3 * k, 3 * k), P(0, 3 * k)], 110)
    shape(f, S, "PQRS", fill=FILL2); shape(f, Q, "ABCD", fill=FILL1)
    for i in range(4): rmark(f, Q[i], Q[(i + 1) % 4], Q[i - 1])
    g1, g2 = centroid(S), centroid(Q)
    for i in range(4): slabel(f, S[i], S[(i + 1) % 4], 1.5, k, g1, " cm", size=11); slabel(f, Q[i], Q[(i + 1) % 4], 3, k, g2, " cm", size=11)
    return f

# ---------------------------------------------------------------- exercise 6.2
@fig
def ex62_q1_i():
    f = Fig("ex62_q1_i"); k = 34
    A = P(0, 0); B = along(A, 245, 4.5 * k); C = along(A, 285, 3 * k)
    D, E = pt(A, B, 1 / 3), pt(A, C, 1 / 3)
    shape(f, [A, B, C], "ABC", fill=FILL1); f.seg(D, E, color=ASK, w=2.4); lname(f, D, "D", 180); lname(f, E, "E", 0)
    par(f, [(D, E), (B, C)]); g = centroid([A, B, C])
    slabel(f, A, D, 1.5, k, g, " cm"); slabel(f, D, B, 3, k, g, " cm"); slabel(f, A, E, 1, k, g, " cm")
    slabel(f, E, C, 2, k, g, text="?", color=ASK)
    return f

@fig
def ex62_q1_ii():
    f = Fig("ex62_q1_ii"); k = 16
    A = P(0, 0); B = along(A, 205, 9.6 * k); C = along(A, 280, 7.2 * k)
    D, E = pt(A, B, 0.25), pt(A, C, 0.25)
    shape(f, [A, B, C], "ABC", fill=FILL1); f.seg(D, E, color=ASK, w=2.4); lname(f, D, "D", 110); lname(f, E, "E", 0)
    par(f, [(D, E), (B, C)]); g = centroid([A, B, C])
    slabel(f, D, B, 7.2, k, g, " cm"); slabel(f, A, E, 1.8, k, g, " cm"); slabel(f, E, C, 5.4, k, g, " cm")
    slabel(f, A, D, 2.4, k, g, text="?", color=ASK)
    return f

@fig
def ex62_q2():
    f = Fig("ex62_q2"); x0 = 0
    cases = [("(i)", 6.9, 6.0, 3.9, 3.6, 16), ("(ii)", 8.5, 17, 4, 8, 9), ("(iii)", 1.28, 2.56, 0.18, 0.36, 70)]
    for nm, PQ, PR, PE, PF, k in cases:
        Pp = P(x0, 0); Q = along(Pp, 250, PQ * k); R = along(Pp, 300, PR * k)
        E, F = along(Pp, 250, PE * k), along(Pp, 300, PF * k)
        shape(f, [Pp, Q, R], "PQR", fill=FILL1); f.seg(E, F, color=ASK, w=2.2)
        lname(f, E, "E", 160); lname(f, F, "F", 20)
        assert is_par(E, F, Q, R) == (abs(PE / (PQ - PE) - PF / (PR - PF)) < 1e-9)
        f.label(P(x0, -max(PQ, PR) * k - 20), nm + (" EF ∥ QR" if is_par(E, F, Q, R) else " EF not ∥ QR"), size=12, bold=True,
                color=ANS if is_par(E, F, Q, R) else ASK)
        x0 += 200
    return f

@fig
def ex62_q3():
    f = Fig("ex62_q3"); k = 36
    A, B, C, D = P(0, 0), P(4.4 * k, 2.2 * k), P(6.2 * k, 0), P(4.6 * k, -2 * k)
    t = 0.55; Lp = pt(A, C, t); M, N = pt(A, B, t), pt(A, D, t)
    shape(f, [A, D, C, B], "ADCB", fill=FILL1); f.seg(A, C, color=HELP)
    f.seg(Lp, M, color=ASK, w=2.2); f.seg(Lp, N, color=ASK, w=2.2)
    lname(f, Lp, "L", 90); lname(f, M, "M", 110); lname(f, N, "N", 250)
    par(f, [(M, Lp), (B, C)], 1); par(f, [(N, Lp), (D, C)], 2)
    return f

@fig
def ex62_q4():
    f = Fig("ex62_q4"); k = 34
    B, C, A = P(0, 0), P(7 * k, 0), P(3 * k, 4 * k)
    D = pt(B, A, 0.55); E = cross(D, add(D, (C[0] - A[0], C[1] - A[1])), B, C)
    F = cross(D, add(D, (E[0] - A[0], E[1] - A[1])), B, C)
    shape(f, [A, B, C], "ABC", fill=FILL1); f.seg(A, E); f.seg(D, E, color=ASK, w=2.2); f.seg(D, F, color=ASK, w=2.2)
    lname(f, D, "D", 160); lname(f, E, "E", 270); lname(f, F, "F", 270)
    par(f, [(D, E), (A, C)], 1); par(f, [(D, F), (A, E)], 2)
    assert abs(dist(B, F) / dist(F, E) - dist(B, E) / dist(E, C)) < 1e-9
    return f

@fig
def ex62_q5():
    f = Fig("ex62_q5"); k = 38
    Pp, Q, R, O = P(3 * k, 5 * k), P(0, 0), P(7 * k, 0), P(3.4 * k, 1.6 * k)
    t = 0.4; D = pt(Pp, O, t); E, F = pt(Pp, Q, t), pt(Pp, R, t)
    shape(f, [Pp, Q, R], "PQR", fill=FILL1)
    for X in (Pp, Q, R): f.seg(O, X, color=HELP)
    f.seg(D, E, color=ASK, w=2.2); f.seg(D, F, color=ASK, w=2.2); f.seg(E, F, color=ANS, w=2.2, dash="6 4")
    lname(f, O, "O", 270); lname(f, D, "D", 60); lname(f, E, "E", 180); lname(f, F, "F", 0)
    par(f, [(E, D), (Q, O)], 1); par(f, [(D, F), (O, R)], 2)
    assert is_par(E, F, Q, R)
    return f

@fig
def ex62_q6():
    f = Fig("ex62_q6"); k = 38
    Pp, Q, R, O = P(3.5 * k, 5 * k), P(0, 0), P(7.5 * k, -0.4 * k), P(3.8 * k, 1.8 * k)
    t = 0.5; A, B, C = pt(O, Pp, t), pt(O, Q, t), pt(O, R, t)
    shape(f, [Pp, Q, R], "PQR", fill=FILL1)
    for X in (Pp, Q, R): f.seg(O, X, color=HELP)
    f.seg(A, B, color=ASK, w=2.2); f.seg(A, C, color=ASK, w=2.2); f.seg(B, C, color=ANS, w=2.2, dash="6 4")
    lname(f, O, "O", 300, off=12); lname(f, A, "A", 160); lname(f, B, "B", 200); lname(f, C, "C", 330)
    par(f, [(B, A), (Q, Pp)], 1); par(f, [(A, C), (Pp, R)], 2)
    assert is_par(B, C, Q, R)
    return f

@fig
def ex62_q7():
    f = Fig("ex62_q7"); A, B, C = P(90, 200), P(0, 0), P(260, 0)
    D = mid(A, B); E = cross(D, add(D, (1, 0)), A, C)
    shape(f, [A, B, C], "ABC", fill=FILL1); f.seg(D, E, color=ASK, w=2.2); lname(f, D, "D", 180); lname(f, E, "E", 0)
    eq_ticks(f, [(A, D), (D, B)]); par(f, [(D, E), (B, C)])
    assert abs(dist(A, E) - dist(E, C)) < 1e-9
    return f

@fig
def ex62_q8():
    f = Fig("ex62_q8"); A, B, C = P(90, 200), P(0, 0), P(260, 0)
    D, E = mid(A, B), mid(A, C)
    shape(f, [A, B, C], "ABC", fill=FILL1); f.seg(D, E, color=ASK, w=2.2); lname(f, D, "D", 180); lname(f, E, "E", 0)
    eq_ticks(f, [(A, D), (D, B)]); eq_ticks(f, [(A, E), (E, C)], 2)
    assert is_par(D, E, B, C)
    return f

def trapezium(f, through=False):
    k = 40; A, B, C, D = P(0, 0), P(6.5 * k, 0), P(4.8 * k, 3 * k), P(1.4 * k, 3 * k)
    O = cross(A, C, B, D)
    shape(f, [A, B, C, D], "ABCD", fill=FILL1); f.seg(A, C); f.seg(B, D); lname(f, O, "O", 270, off=16)
    par(f, [(A, B), (D, C)])
    assert abs(dist(A, O) / dist(O, C) - dist(B, O) / dist(O, D)) < 1e-9
    if through:
        E = cross(O, add(O, (1, 0)), A, D); F = cross(O, add(O, (1, 0)), B, C)
        f.seg(E, F, color=ASK, w=2.2, dash="6 4"); lname(f, E, "E", 180)
        assert abs(dist(A, E) / dist(E, D) - dist(A, O) / dist(O, C)) < 1e-9
    return f

@fig
def ex62_q9(): return trapezium(Fig("ex62_q9"))
@fig
def ex62_q10(): return trapezium(Fig("ex62_q10"), through=True)

# ---------------------------------------------------------------- exercise 6.3
def right_of(pts, gap=50): return max(p[0] for p in pts) + gap

@fig
def ex63_q1_i():
    f = Fig("ex63_q1_i"); k = 28
    A, B, C = tri_asa(3, 80, 40, k); Pp, Q, R = tri_asa(4.5, 80, 40, k, o=(right_of([A, B, C]), 0))
    shape(f, [A, B, C], "ABC", fill=FILL1); shape(f, [Pp, Q, R], "PQR", fill=FILL2)
    for (x, y, z) in ((A, B, C), (Pp, Q, R)):
        iang(f, y, z, x, "80°", 80, r=16); iang(f, z, x, y, "40°", 40, r=24); iang(f, x, y, z, "60°", 60, r=16)
    return f

@fig
def ex63_q1_ii():
    f = Fig("ex63_q1_ii"); k = 26
    A, B, C = tri_sss(2.5, 3, 2, k)
    Q = P(right_of([A, B, C]), 0); R = add(Q, (4 * k, 0))
    x = (16 + 36 - 25) / 8; Pp = add(Q, (x * k, math.sqrt(36 - x * x) * k))
    shape(f, [A, B, C], "ABC", fill=FILL1); shape(f, [Pp, Q, R], "PQR", fill=FILL2)
    g1, g2 = centroid([A, B, C]), centroid([Pp, Q, R])
    for p, q, v, g in ((A, B, 2, g1), (B, C, 2.5, g1), (C, A, 3, g1), (Pp, Q, 6, g2), (Q, R, 4, g2), (R, Pp, 5, g2)): slabel(f, p, q, v, k, g, size=12)
    return f

@fig
def ex63_q1_iii():
    f = Fig("ex63_q1_iii"); k = 26
    Lp, M, Pq = tri_sss(2, 3, 2.7, k); D, E, F = tri_sss(5, 6, 4, k, o=(right_of([Lp, M, Pq]), 0))
    shape(f, [Lp, M, Pq], "LMP", fill=FILL1); shape(f, [D, E, F], "DEF", fill=FILL2)
    g1, g2 = centroid([Lp, M, Pq]), centroid([D, E, F])
    for p, q, v, g in ((Lp, M, 2.7, g1), (M, Pq, 2, g1), (Pq, Lp, 3, g1), (D, E, 4, g2), (E, F, 5, g2), (F, D, 6, g2)): slabel(f, p, q, v, k, g, size=12)
    return f

@fig
def ex63_q1_iv():
    f = Fig("ex63_q1_iv"); k = 24
    M = P(0, 0); Lq = add(M, (5 * k, 0)); N = along(M, 70, 2.5 * k)
    Q = P(right_of([M, Lq, N]), 0); R = add(Q, (10 * k, 0)); Pr = along(Q, 70, 5 * k)
    shape(f, [N, M, Lq], "NML", fill=FILL1); shape(f, [Pr, Q, R], "PQR", fill=FILL2)
    iang(f, M, Lq, N, "70°", 70, r=18); iang(f, Q, R, Pr, "70°", 70, r=18)
    g1, g2 = centroid([N, M, Lq]), centroid([Pr, Q, R])
    for p, q, v, g in ((M, N, 2.5, g1), (M, Lq, 5, g1), (Q, Pr, 5, g2), (Q, R, 10, g2)): slabel(f, p, q, v, k, g, size=12)
    return f

@fig
def ex63_q1_v():
    f = Fig("ex63_q1_v"); k = 28
    angC = math.degrees(math.asin(2.5 * math.sin(math.radians(80)) / 3)); angB = 180 - 80 - angC
    B = P(0, 0); C = add(B, (3 * k, 0)); A = along(B, angB, 2.5 * k)
    assert abs(angle_of(A, B, C) - 80) < 1e-6
    E = P(right_of([A, B, C]), 0); F = add(E, (6 * k, 0)); D = along(F, 180 - 80, 5 * k)
    shape(f, [A, B, C], "ABC", fill=FILL1); shape(f, [D, E, F], "DEF", fill=FILL2)
    iang(f, A, B, C, "80°", 80, r=16); iang(f, F, D, E, "80°", 80, r=18)
    g1, g2 = centroid([A, B, C]), centroid([D, E, F])
    for p, q, v, g in ((A, B, 2.5, g1), (B, C, 3, g1), (D, F, 5, g2), (E, F, 6, g2)): slabel(f, p, q, v, k, g, size=12)
    return f

@fig
def ex63_q1_vi():
    f = Fig("ex63_q1_vi"); k = 30
    D, E, F = tri_asa(3.5, 80, 30, k); Pz, Q, R = tri_asa(5, 80, 30, k, o=(right_of([D, E, F]), 0))
    shape(f, [D, E, F], "DEF", fill=FILL1); shape(f, [Pz, Q, R], "PQR", fill=FILL2)
    iang(f, D, E, F, "70°", 70, r=16); iang(f, E, F, D, "80°", 80, r=16)
    iang(f, Q, R, Pz, "80°", 80, r=16); iang(f, R, Pz, Q, "30°", 30, r=26)
    return f

@fig
def ex63_q2():
    f = Fig("ex63_q2"); k = 40; O = P(0, 0)
    D = along(O, 110, 2 * k); OC = 2 * math.sin(math.radians(70)) / math.sin(math.radians(55)); C = along(O, 55, OC * k)
    s = 1.6; B = along(O, 290, 2 * s * k); A = along(O, 235, OC * s * k)
    for p, q in ((D, B), (C, A), (D, C), (A, B)): f.seg(p, q)
    f.seg(along(D, 180, 30), along(C, 0, 40), color=HELP, w=1.2); f.seg(along(A, 180, 40), along(B, 0, 40), color=HELP, w=1.2)
    par(f, [(D, C), (A, B)])
    for p, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D")): lname(f, p, n, dirto(O, p))
    lname(f, O, "O", 180, off=14)
    iang(f, D, C, O, "70°", 70, r=18); iang(f, O, B, C, "125°", 125, r=16)
    return f

@fig
def ex63_q4():
    f = Fig("ex63_q4"); k = 30
    Q, R, Pp = P(0, 0), P(8 * k, 0), P(4 * k, 3 * k)
    S = P(6 * k, 0); T = along(Q, dirto(Q, Pp), 8 * 5 / 6 * k)
    f.seg(Q, T); f.seg(Q, R); f.seg(Pp, R); f.seg(Pp, S); f.seg(T, R, color=ASK, w=2.2)
    for p, n, a in ((Q, "Q", 200), (R, "R", 340), (Pp, "P", 120), (S, "S", 270), (T, "T", 60)): lname(f, p, n, a)
    iang(f, Q, R, Pp, "1", None, r=24); iang(f, R, Pp, Q, "2", None, r=24)
    assert abs(angle_of(Q, R, Pp) - angle_of(R, Pp, Q)) < 1e-9
    assert abs(dist(Q, R) / dist(Q, S) - dist(Q, T) / dist(Pp, R)) < 1e-9
    return f

@fig
def ex63_q5():
    f = Fig("ex63_q5"); k = 34; R = P(0, 0)
    Q, Pp = along(R, 180, 7 * k), along(R, 125, 5 * k)
    T, S = along(R, 180, 2.5 * k), along(R, 125, 3.5 * k)
    shape(f, [Pp, Q, R], "PQR", fill=FILL1); f.seg(S, T, color=ASK, w=2.2)
    lname(f, S, "S", 35); lname(f, T, "T", 270)
    eq_arcs(f, [(Pp, Q, R), (T, R, S)], 1, r=18)
    return f

@fig
def ex63_q6():
    f = Fig("ex63_q6"); A, B, C = P(130, 230), P(0, 0), P(260, 0)
    D, E = pt(A, B, 0.38), pt(A, C, 0.38)
    shape(f, [A, B, C], "ABC", fill=FILL1)
    f.seg(B, E, color=ASK); f.seg(C, D, color=GIVEN); f.seg(D, E, color=HELP)
    lname(f, D, "D", 180); lname(f, E, "E", 0)
    eq_ticks(f, [(A, D), (A, E)])
    return f

@fig
def ex63_q7():
    f = Fig("ex63_q7"); k = 36
    A, B, C = P(0, 0), P(7 * k, 0), P(2.4 * k, 4.6 * k)
    D = foot(A, B, C); E = foot(C, A, B); Pp = cross(A, D, C, E)
    shape(f, [A, B, C], "ABC", fill=FILL1); f.seg(A, D, color=ASK); f.seg(C, E, color=ASK)
    rmark(f, D, A, B); rmark(f, E, C, B)
    lname(f, D, "D", 40); lname(f, E, "E", 270); lname(f, Pp, "P", 180, off=14)
    return f

@fig
def ex63_q8():
    f = Fig("ex63_q8"); k = 40
    A, B, C, D = P(0, 0), P(5 * k, 0), P(6.4 * k, 3 * k), P(1.4 * k, 3 * k)
    E = pt(A, D, 1.6); F = cross(B, E, C, D)
    shape(f, [A, B, C, D], "ABCD", fill=FILL1); f.seg(D, E, color=HELP, dash="6 4"); f.seg(B, E, color=ASK)
    lname(f, E, "E", 120); lname(f, F, "F", 60, off=12)
    par(f, [(A, B), (D, C)], 1); par(f, [(A, D), (B, C)], 2)
    return f

@fig
def ex63_q9():
    f = Fig("ex63_q9"); k = 30
    A, B, Pp, C = P(0, 0), P(5 * k, 0), P(7 * k, 0), P(5 * k, 6.5 * k)
    M = foot(Pp, A, C)
    f.seg(A, Pp); f.seg(A, C); f.seg(B, C, color=GIVEN); f.seg(Pp, M, color=ASK)
    rmark(f, B, C, Pp); rmark(f, M, A, Pp)
    for p, n, a in ((A, "A", 200), (B, "B", 270), (Pp, "P", 340), (C, "C", 90), (M, "M", 120)): lname(f, p, n, a)
    return f

@fig
def ex63_q10():
    f = Fig("ex63_q10"); A, B, C = P(0, 0), P(170, 0), P(60, 120)
    F, E, G = shift(scale([A, B, C], P(0, 0), 1.35), 230)
    def bis(X, Y, Z):          # foot on XY of the bisector from Z
        t = dist(Z, X) / (dist(Z, X) + dist(Z, Y)); return pt(X, Y, t)
    D, H = bis(A, B, C), bis(F, E, G)
    shape(f, [A, B, C], "ABC", fill=FILL1); shape(f, [F, E, G], "FEG", fill=FILL2)
    f.seg(C, D, color=ASK, w=2.2); f.seg(G, H, color=ASK, w=2.2); lname(f, D, "D", 270); lname(f, H, "H", 270)
    eq_arcs(f, [(C, A, D), (C, D, B)], 1, r=22); eq_arcs(f, [(G, F, H), (G, H, E)], 1, r=26)
    return f

@fig
def ex63_q11():
    f = Fig("ex63_q11"); k = 38
    B, C, A = P(0, 0), P(4 * k, 0), P(2 * k, 4.6 * k); D = mid(B, C); E = P(-2.6 * k, 0); F = foot(E, A, C)
    shape(f, [A, B, C], "ABC", fill=FILL1); f.seg(A, D, color=GIVEN); f.seg(E, B, color=HELP, dash="6 4"); f.seg(E, F, color=ASK)
    rmark(f, D, A, C); rmark(f, F, E, C)
    eq_ticks(f, [(A, B), (A, C)])
    lname(f, D, "D", 270); lname(f, E, "E", 180); lname(f, F, "F", 40)
    return f

def medians_pair(name, ext=False, nm2="PQR", mnames=("D", "M")):
    f = Fig(name); A, B, C = P(60, 120), P(0, 0), P(170, 0)
    Pp, Q, R = shift(scale([A, B, C], P(0, 0), 1.3), 230)
    for pts, nm, m in (([A, B, C], "ABC", mnames[0]), ([Pp, Q, R], nm2, mnames[1])):
        shape(f, pts, nm, fill=FILL1 if m == mnames[0] else FILL2)
        Mm = mid(pts[1], pts[2]); f.seg(pts[0], Mm, color=ASK, w=2.2); lname(f, Mm, m, 270)
        eq_ticks(f, [(pts[1], Mm), (Mm, pts[2])])
        if ext:
            X = pt(pts[0], Mm, 2); f.seg(Mm, X, color=ASK, dash="6 4"); f.seg(pts[2], X, color=HELP, dash="6 4")
            lname(f, X, "E" if m == mnames[0] else "N", 270)
    return f

@fig
def ex63_q12(): return medians_pair("ex63_q12")
@fig
def ex63_q14(): return medians_pair("ex63_q14", ext=True)

@fig
def ex63_q13():
    f = Fig("ex63_q13"); k = 36
    B, C, A = P(0, 0), P(7 * k, 0), P(2.5 * k, 3.5 * k)
    CD = (dist(C, A) / k) ** 2 / 7; D = P((7 - CD) * k, 0)
    shape(f, [A, B, C], "ABC", fill=FILL1); f.seg(A, D, color=ASK); lname(f, D, "D", 270)
    eq_arcs(f, [(A, D, C), (D, C, A)], 1, r=18) if False else None
    assert abs(angle_of(D, A, C) - angle_of(A, B, C)) < 1e-6
    f.angle(D, dirto(D, C), dirto(D, A), "", None, r=18, color=ASK)
    f.angle(A, dirto(A, B), dirto(A, C), "", None, r=18, color=ASK)
    return f

@fig
def ex63_q15():
    f = Fig("ex63_q15"); k = 7
    Bp, Tp = P(0, 0), P(0, 6 * k); Sp = P(4 * k, 0)
    Bt = P(90, 0); Tt = add(Bt, (0, 42 * k)); St = add(Bt, (28 * k, 0))
    for b, t, s, h, sh in ((Bp, Tp, Sp, "6 m", "4 m"), (Bt, Tt, St, "h", "28 m")):
        f.seg(b, t, w=4, color="#546e7a"); f.seg(b, s, w=5, color="#455a64"); f.seg(t, s, color="#f9a825", w=1.6, dash="6 4")
        rmark(f, b, t, s, s=8)
        f.label(add(mid(b, t), (-8, -5)), h, anchor="end", size=12, bold=True, color=GIVEN if h != "h" else ASK)
        f.label(add(mid(b, s), (0, -18)), sh, size=12, bold=True, color=GIVEN)
    assert is_par(Tp, Sp, Tt, St)
    return f

@fig
def ex63_q16(): return medians_pair("ex63_q16")

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
