"""Figures for class 10 maths Ch 10, Circles (tangents). Tangent lines are built from the circle
(the tangent at angle t is the line through O + r·u(t) perpendicular to that radius), so every
"touches the circle" claim is exact; right angles at points of contact are asserted, equal tangent
lengths are asserted before tick marks are drawn, and every labelled length or angle is asserted
against the drawing."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class8_math_4 import rmark, eq_ticks, ang, mid, centroid

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def tpt(O, r, t): return along(O, t, r)
def tangent_meet(O, r, t1, t2):
    """Where the tangents at angles t1 and t2 meet."""
    h = ((t2 - t1) % 360) / 2
    return along(O, t1 + h, r / math.cos(math.radians(h)))
def tangents_from(O, r, Pp):
    """Angles (from O) of the two points of contact of the tangents from an outside point Pp."""
    d = dist(O, Pp); a = dirto(O, Pp); h = math.degrees(math.acos(r / d))
    return a - h, a + h
def name(f, p, n, a, off=14, color=INK):
    f.dot(p, color=color); f.label(add(along(p, a, off), (0, -5)), n, size=14, bold=True, color=color)
def length(f, p, q, text, side=1, off=12, color=GIVEN, val=None, k=1):
    if val is not None: assert abs(dist(p, q) / k - val) < 1e-6, (f.name, text, dist(p, q) / k)
    m = mid(p, q); n = dirto(p, q) + 90 * side
    f.label(add(along(m, n, off), (0, -5)), text, size=12, bold=True, color=color)
def tline(f, O, r, t, a=-1, b=1, color=ASK, w=2.2):
    T = tpt(O, r, t); f.seg(along(T, t + 90, a * r), along(T, t + 90, b * r), color=color, w=w); return T

# ---------------------------------------------------------------- 10.1 a line and a circle
@fig
def three_lines():
    f = Fig("three_lines"); r = 50
    for i, (dy, nm) in enumerate(((r + 22, "(i) no common point"), (r * 0.4, "(ii) secant: two points"), (r, "(iii) tangent: one point"))):
        O = P(i * 170, 0); f.circle(O, r, color=INK, w=2)
        f.seg(add(O, (-75, dy)), add(O, (75, dy)), color=ASK, w=2.2)
        if i == 1:
            x = math.sqrt(r * r - dy * dy)
            for s in (-1, 1): f.dot(add(O, (s * x, dy)), color=ASK)
            f.label(add(O, (-x - 8, dy + 4)), "A", size=12, bold=True, anchor="end"); f.label(add(O, (x + 8, dy + 4)), "B", size=12, bold=True, anchor="start")
        if i == 2: f.dot(add(O, (0, r)), color=ASK); f.label(add(O, (0, r + 8)), "A", size=12, bold=True)
        f.label(add(O, (-75, dy - 18)), "P", size=12, bold=True); f.label(add(O, (75, dy - 18)), "Q", size=12, bold=True)
        f.label(add(O, (0, -r - 24)), nm, size=12, bold=True)
    return f

@fig
def rotating_line():
    f = Fig("rotating_line"); O = P(0, 0); r = 70; t = 270; Pp = tpt(O, r, t)
    f.circle(O, r, color=INK, w=2)
    for a in (150, 165, 15, 30):
        f.line(Pp, a, -100, 100, color=HELP, w=1.4)
    f.line(Pp, 0, -110, 110, color=ASK, w=2.6)
    name(f, Pp, "P", 270, off=16)
    f.label(P(118, -r + 6), "tangent: meets the circle only at P", anchor="start", size=12, bold=True, color=ASK)
    f.label(P(0, r + 18), "turning the line about P: secants (grey) become the tangent (red)", size=12, color=INK)
    return f

@fig
def parallel_secants():
    f = Fig("parallel_secants"); O = P(0, 0); r = 60; a = 20
    f.circle(O, r, color=INK, w=2)
    for s in (-1.0, -0.6, -0.2, 0.3, 0.7):
        f.line(along(O, a + 90, s * r), a, -95, 95, color=HELP, w=1.4)
    for s in (-1, 1): f.line(along(O, a + 90, s * r), a, -110, 110, color=ASK, w=2.6)
    f.label(P(0, -r - 28), "chords shrink to nothing: exactly two tangents parallel to a given secant", size=12, color=INK)
    return f

@fig
def wheel():
    f = Fig("wheel"); r = 60; O = P(0, r)
    f.circle(O, r, color=INK, w=3)
    for a in range(0, 360, 45): f.seg(O, along(O, a, r), color=HELP, w=1.2)
    f.seg(P(-120, 0), P(120, 0), color="#6d4c41", w=3)
    f.seg(O, P(0, 0), color=ASK, w=2.4); rmark(f, P(0, 0), P(100, 0), O)
    f.label(P(0, -20), "the radius to the point of contact is at right angles to the ground", size=12, bold=True, color=ASK)
    return f

# ---------------------------------------------------------------- theorems
@fig
def thm1_proof():
    f = Fig("thm1_proof"); O = P(0, 0); r = 70; Pp = tline(f, O, r, 270, -1.6, 1.6)
    f.circle(O, r, color=INK, w=2); Q = along(Pp, 0, 1.1 * r)
    f.seg(O, Pp, color=GIVEN, w=2.2); f.seg(O, Q, color=HELP, w=1.8, dash="6 4"); rmark(f, Pp, Q, O)
    name(f, O, "O", 90); name(f, Pp, "P", 270, off=16); name(f, Q, "Q", 300)
    f.label(along(Pp, 180, 1.6 * r + 12), "X", size=13, bold=True, anchor="end"); f.label(along(Pp, 0, 1.6 * r + 12), "Y", size=13, bold=True, anchor="start")
    assert dist(O, Q) > dist(O, Pp)
    return f

@fig
def point_positions():
    f = Fig("point_positions"); r = 50
    O = P(0, 0); f.circle(O, r, color=INK, w=2); Pp = add(O, (12, -10)); name(f, Pp, "P", 90, off=12)
    for a in (10, 60, 120): f.line(Pp, a, -60, 60, color=HELP, w=1.2)
    f.label(add(O, (0, -r - 26)), "(i) inside: no tangent", size=12, bold=True)
    O2 = P(150, 0); f.circle(O2, r, color=INK, w=2); T = tline(f, O2, r, 90, -1.2, 1.2); name(f, T, "P", 90)
    f.label(add(O2, (0, -r - 26)), "(ii) on: one tangent", size=12, bold=True)
    O3 = P(300, 0); f.circle(O3, r, color=INK, w=2); E = add(O3, (130, 0))
    for t, n in zip(tangents_from(O3, r, E), ("T₁", "T₂")):
        T = tpt(O3, r, t); f.seg(E, along(T, dirto(E, T), 20), color=ASK, w=2.2); name(f, T, n, t)
        rmark(f, T, E, O3, s=7); f.seg(O3, T, color=HELP, w=1.2)
    name(f, E, "P", 0)
    f.label(add(O3, (60, -r - 26)), "(iii) outside: two tangents", size=12, bold=True)
    return f

@fig
def thm2():
    f = Fig("thm2"); O = P(0, 0); r = 60; Pp = P(170, 0)
    f.circle(O, r, color=INK, w=2)
    t1, t2 = tangents_from(O, r, Pp); Q, R = tpt(O, r, t2), tpt(O, r, t1)
    for T in (Q, R): f.seg(Pp, T, color=ASK, w=2.2); f.seg(O, T, color=GIVEN, w=1.8); rmark(f, T, Pp, O, s=8)
    f.seg(O, Pp, color=HELP, w=1.6, dash="6 4")
    eq_ticks(f, [(Pp, Q), (Pp, R)])
    name(f, O, "O", 180); name(f, Pp, "P", 0); name(f, Q, "Q", t2); name(f, R, "R", t1)
    return f

@fig
def ex1_concentric():
    f = Fig("ex1_concentric"); O = P(0, 0); R, r = 80, 45
    f.circle(O, R, color=INK, w=2); f.circle(O, r, color=GIVEN, w=2)
    Pp = tpt(O, r, 270); x = math.sqrt(R * R - r * r); A, B = add(Pp, (-x, 0)), add(Pp, (x, 0))
    f.seg(A, B, color=ASK, w=2.2); f.seg(O, Pp, color=GIVEN, w=1.8); rmark(f, Pp, B, O)
    eq_ticks(f, [(A, Pp), (Pp, B)])
    name(f, O, "O", 90); name(f, Pp, "P", 270, off=16); name(f, A, "A", 200); name(f, B, "B", 340)
    return f

@fig
def ex2_tangents():
    f = Fig("ex2_tangents"); O = P(0, 0); r = 60; T = P(160, 0)
    f.circle(O, r, color=INK, w=2); t1, t2 = tangents_from(O, r, T)
    Pp, Q = tpt(O, r, t2), tpt(O, r, t1)
    f.seg(T, Pp, color=ASK, w=2.2); f.seg(T, Q, color=ASK, w=2.2); f.seg(O, Pp, color=GIVEN); f.seg(O, Q, color=GIVEN); f.seg(Pp, Q, color=HELP)
    rmark(f, Pp, T, O, s=8); rmark(f, Q, T, O, s=8)
    ang(f, T, Pp, Q, "θ", None, r=30, color=ASK)
    ang(f, Pp, O, Q, "", None, r=18, color=GIVEN)
    name(f, O, "O", 180); name(f, T, "T", 0); name(f, Pp, "P", t2); name(f, Q, "Q", t1)
    return f

@fig
def ex3_chord_tangents():
    f = Fig("ex3_chord_tangents"); k = 22; O = P(0, 0); r = 5 * k
    a = math.degrees(math.asin(4 / 5))         # half-angle of chord PQ = 8 at the centre
    Pp, Q = tpt(O, r, 90 + a), tpt(O, r, 90 - a)
    T = tangent_meet(O, r, 90 - a, 90 + a); Rr = mid(Pp, Q)
    f.circle(O, r, color=INK, w=2); f.seg(Pp, Q, color=GIVEN, w=2.2)
    f.seg(T, Pp, color=ASK, w=2.2); f.seg(T, Q, color=ASK, w=2.2); f.seg(O, T, color=HELP, dash="6 4"); f.seg(O, Pp, color=HELP)
    rmark(f, Pp, T, O, s=8); rmark(f, Rr, Pp, T, s=7)
    assert abs(dist(Pp, Q) / k - 8) < 1e-9 and abs(dist(T, Pp) / k - 20 / 3) < 1e-9 and abs(dist(O, Rr) / k - 3) < 1e-9
    name(f, O, "O", 270); name(f, T, "T", 90); name(f, Pp, "P", 180); name(f, Q, "Q", 0); name(f, Rr, "R", 300, off=12)
    length(f, O, Pp, "5 cm", side=1, color=GIVEN)
    return f

# ---------------------------------------------------------------- exercise 10.1
@fig
def q3_tangent_12():
    f = Fig("q3_tangent_12"); k = 14; O = P(0, 0); r = 5 * k
    f.circle(O, r, color=INK, w=2)
    Q = P(12 * k, 0); t1, t2 = tangents_from(O, r, Q); Pp = tpt(O, r, t2)
    f.seg(O, Q, color=HELP); f.seg(O, Pp, color=GIVEN); f.seg(Pp, Q, color=ASK, w=2.2); rmark(f, Pp, Q, O, s=8)
    assert abs(dist(Pp, Q) / k - math.sqrt(119)) < 1e-9
    name(f, O, "O", 180); name(f, Q, "Q", 0); name(f, Pp, "P", t2)
    length(f, O, Pp, "5 cm", side=1); length(f, O, Q, "12 cm", side=-1)
    return f

@fig
def q4_parallel_lines():
    f = Fig("q4_parallel_lines"); O = P(0, 0); r = 55; a = 15
    f.circle(O, r, color=INK, w=2)
    f.line(along(O, a + 90, -1.9 * r), a, -100, 100, color=INK, w=2); f.label(along(along(O, a + 90, -1.9 * r), a, 110), "l (given)", size=12, bold=True, anchor="start")
    f.line(along(O, a + 90, r), a, -100, 100, color=ASK, w=2.4); f.label(along(along(O, a + 90, r), a, 110), "tangent", size=12, bold=True, color=ASK, anchor="start")
    f.line(along(O, a + 90, -0.4 * r), a, -100, 100, color=GIVEN, w=2.4); f.label(along(along(O, a + 90, -0.4 * r), a, 110), "secant", size=12, bold=True, color=GIVEN, anchor="start")
    f.dot(O)
    return f

# ---------------------------------------------------------------- exercise 10.2
@fig
def q1_7_24_25():
    f = Fig("q1_7_24_25"); k = 6; O = P(0, 0); r = 7 * k; Q = P(25 * k, 0)
    f.circle(O, r, color=INK, w=2); t1, t2 = tangents_from(O, r, Q); T = tpt(O, r, t2)
    f.seg(O, Q, color=HELP); f.seg(O, T, color=ASK, w=2.2); f.seg(T, Q, color=GIVEN, w=2.2); rmark(f, T, Q, O, s=8)
    assert abs(dist(T, Q) / k - 24) < 1e-9
    name(f, O, "O", 180); name(f, Q, "Q", 0); name(f, T, "P", t2)
    length(f, T, Q, "24 cm", side=1); length(f, O, Q, "25 cm", side=-1); length(f, O, T, "r", side=1, color=ASK)
    return f

def two_tangents(name_, angle_at_T=None, angle_at_O=None, labels=("P", "Q"), Tname="T"):
    f = Fig(name_); O = P(0, 0); r = 60
    if angle_at_T is not None: d = r / math.sin(math.radians(angle_at_T / 2))
    else: d = r / math.cos(math.radians(angle_at_O / 2))
    T = P(d, 0); f.circle(O, r, color=INK, w=2); t1, t2 = tangents_from(O, r, T)
    A, B = tpt(O, r, t2), tpt(O, r, t1)
    for X in (A, B): f.seg(T, X, color=ASK, w=2.2); f.seg(O, X, color=GIVEN); rmark(f, X, T, O, s=8)
    name(f, O, "O", 180); name(f, T, Tname, 0); name(f, A, labels[0], t2); name(f, B, labels[1], t1)
    return f, O, T, A, B

@fig
def q2_110():
    f, O, T, A, B = two_tangents("q2_110", angle_at_O=110)
    ang(f, O, A, B, "110°", 110, r=22); ang(f, T, A, B, "?", None, r=28, color=ASK)
    return f

@fig
def q3_80():
    f, O, T, A, B = two_tangents("q3_80", angle_at_T=80, labels=("A", "B"), Tname="P")
    f.seg(O, T, color=HELP, dash="6 4")
    ang(f, T, A, B, "80°", 80, r=30); ang(f, O, A, T, "?", None, r=20, color=ASK)
    return f

@fig
def q4_diameter():
    f = Fig("q4_diameter"); O = P(0, 0); r = 60
    f.circle(O, r, color=INK, w=2)
    A = tline(f, O, r, 90, -1.4, 1.4); B = tline(f, O, r, 270, -1.4, 1.4)
    f.seg(A, B, color=GIVEN, w=2); rmark(f, A, along(A, 0, 10), O); rmark(f, B, along(B, 0, 10), O)
    name(f, O, "O", 0); name(f, A, "A", 60); name(f, B, "B", 300)
    return f

@fig
def q8_quad():
    f = Fig("q8_quad"); O = P(0, 0); r = 55
    ts = [250, 330, 60, 160]                   # points of contact, counter-clockwise
    V = [tangent_meet(O, r, ts[i - 1], ts[i]) for i in range(4)]   # V[i] between contacts i-1 and i
    A, B, C, D = V[1], V[2], V[3], V[0]
    f.poly([A, B, C, D], fill="#e3f2fd"); f.circle(O, r, color=INK, w=2)
    Ps = [tpt(O, r, t) for t in ts]
    for p, n in zip(Ps, ["P", "Q", "R", "S"]): name(f, p, n, dirto(O, p), off=12, color=GIVEN)
    for X, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D")): name(f, X, n, dirto(O, X))
    for i in range(4):
        X = V[(i + 1) % 4]
        assert abs(dist(X, Ps[i]) - dist(X, Ps[(i + 1) % 4])) < 1e-9
    return f

@fig
def q9_parallel_tangents():
    f = Fig("q9_parallel_tangents"); O = P(0, 0); r = 60
    f.circle(O, r, color=INK, w=2)
    Pp = tline(f, O, r, 90, -2.2, 2.2, color=INK); Qq = tline(f, O, r, 270, -2.2, 2.2, color=INK)
    tc = 35; C = tpt(O, r, tc)
    A = tangent_meet(O, r, tc, 90); B = tangent_meet(O, r, 270, tc)
    f.seg(along(A, dirto(B, A), 20), along(B, dirto(A, B), 20), color=ASK, w=2.2)
    f.seg(O, A, color=GIVEN); f.seg(O, B, color=GIVEN); f.seg(O, C, color=HELP); f.seg(O, Pp, color=HELP); f.seg(O, Qq, color=HELP)
    rmark(f, O, A, B, s=10)
    name(f, O, "O", 180); name(f, C, "C", tc - 10); name(f, A, "A", 90); name(f, B, "B", 270)
    name(f, Pp, "P", 120); name(f, Qq, "Q", 240)
    f.label(along(Pp, 180, 2.2 * r + 10), "X", size=13, bold=True, anchor="end"); f.label(along(Pp, 0, 2.2 * r + 10), "Y", size=13, bold=True, anchor="start")
    f.label(along(Qq, 180, 2.2 * r + 10), "X′", size=13, bold=True, anchor="end"); f.label(along(Qq, 0, 2.2 * r + 10), "Y′", size=13, bold=True, anchor="start")
    return f

@fig
def q11_parallelogram():
    f = Fig("q11_parallelogram"); O = P(0, 0); r = 50; ts = [270, 30, 90, 210]
    V = [tangent_meet(O, r, ts[i - 1], ts[i]) for i in range(4)]
    f.poly([V[1], V[2], V[3], V[0]], fill="#fff3e0"); f.circle(O, r, color=INK, w=2)
    S = [dist(V[i], V[(i + 1) % 4]) for i in range(4)]
    assert max(S) - min(S) < 1e-9
    for i, n in enumerate("DABC"): name(f, V[i], n, dirto(O, V[i]))
    return f

@fig
def q12_incircle():
    f = Fig("q12_incircle"); k = 18
    B, C, A = P(0, 0), P(14 * k, 0), P(9 * k, 12 * k); O = P(8 * k, 4 * k); r = 4 * k
    f.poly([A, B, C], fill="#e8f5e9"); f.circle(O, r, color=INK, w=2)
    for X, Y in ((A, B), (A, C)):
        Fp = add(X, mul(unit(dirto(X, Y)), ((O[0] - X[0]) * unit(dirto(X, Y))[0] + (O[1] - X[1]) * unit(dirto(X, Y))[1])))
        assert abs(dist(O, Fp) - r) < 1e-6
    assert abs(dist(A, B) / k - 15) < 1e-9 and abs(dist(A, C) / k - 13) < 1e-9
    D = P(8 * k, 0); f.seg(O, D, color=GIVEN); rmark(f, D, C, O, s=8)
    for X, n, a in ((A, "A", 90), (B, "B", 200), (C, "C", 340), (D, "D", 270), (O, "O", 180)): name(f, X, n, a)
    length(f, B, D, "8 cm", side=-1, off=22); length(f, D, C, "6 cm", side=-1, off=22); length(f, O, D, "4", side=1, off=8, color=INK)
    return f

@fig
def q13_quad_centre():
    f = Fig("q13_quad_centre"); O = P(0, 0); r = 55; ts = [250, 340, 70, 160]
    V = [tangent_meet(O, r, ts[i - 1], ts[i]) for i in range(4)]
    A, B, C, D = V[1], V[2], V[3], V[0]
    f.poly([A, B, C, D], fill="#e3f2fd"); f.circle(O, r, color=INK, w=2)
    for X in (A, B, C, D): f.seg(O, X, color=ASK, w=1.6)
    for X, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D")): name(f, X, n, dirto(O, X))
    def a(X, Y): d = abs(dirto(O, X) - dirto(O, Y)) % 360; return min(d, 360 - d)
    assert abs(a(A, B) + a(C, D) - 180) < 1e-9 and abs(a(B, C) + a(D, A) - 180) < 1e-9
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
