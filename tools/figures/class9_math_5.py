"""Figures for class 9 maths Ch 5, I'm Up and Down, and Round and Round (circles). Points on circles
are placed by angle, so they really lie on the circle; each figure asserts the fact it illustrates
(equal chords subtend equal angles, the perpendicular from the centre bisects a chord, the central
angle is twice the inscribed angle, opposite angles of a cyclic quadrilateral add to 180, the
circumcentre is equidistant from the vertices, the chord lengths and distances used in the answers)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE, PURPLE = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#8e24aa"

def on(c, r, a): return along(c, a, r)
def name(f, p, s, c=None, off=14, color=INK):
    d = dirto(c, p) if c is not None else 90
    q = along(p, d, off); f.label(P(q[0], q[1] - 5), s, size=13, bold=True, color=color)
def ang(v, p, q):
    s = (dirto(v, q) - dirto(v, p)) % 360
    return min(s, 360 - s)

R = 90
O = P(0, 0)

@fig
def circle_parts():
    f = Fig("circle_parts")
    f.circle(O, R, color=INK, w=2)
    B, C, D, E = on(O, R, 160), on(O, R, 70), on(O, R, 20), on(O, R, 200)
    f.seg(B, C, color=BLUE, w=2); f.seg(O, D, color=GREEN, w=2); f.seg(E, on(O, R, 20), color=ORANGE, w=1.6, dash="5 3")
    f.seg(O, B, color=HELP, w=1.2, dash="3 3"); f.seg(O, C, color=HELP, w=1.2, dash="3 3")
    f.dot(O); name(f, O, "A", P(0, -1))
    for p, s in ((B, "B"), (C, "C"), (D, "D"), (E, "E")): f.dot(p); name(f, p, s, O)
    f.label(P(-30, 75), "chord BC", size=11, color=BLUE); f.label(P(55, 2), "radius AD", size=11, color=GREEN)
    f.label(P(-40, -40), "diameter", size=11, color=ORANGE)
    return f

@fig
def two_point_circles():
    f = Fig("two_point_circles")
    A, B = P(-50, 0), P(50, 0)
    f.seg(P(0, -150), P(0, 150), color=HELP, w=1.2, dash="5 4")
    for k, col in ((0, BLUE), (60, GREEN), (-110, PURPLE)):
        c = P(0, k); r = dist(c, A)
        assert abs(dist(c, B) - r) < 1e-9
        f.circle(c, r, color=col, w=1.6); f.dot(c, color=col)
    f.seg(A, B, w=2)
    for p, s in ((A, "A"), (B, "B")): f.dot(p); f.label(P(p[0], p[1] - 18), s, size=13, bold=True)
    f.label(P(8, 140), "perpendicular bisector of AB: every centre is on it", size=11, anchor="start", color=HELP)
    return f

def circumcentre(A, B, C):
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return P(ux, uy)

def inside(p, tri):
    def s(a, b, c): return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    d = [s(tri[i], tri[(i + 1) % 3], p) for i in range(3)]
    return all(x > 1e-9 for x in d) or all(x < -1e-9 for x in d)

def tri_with_circle(f, A, B, C, x0, title):
    A, B, C = (P(p[0] + x0, p[1]) for p in (A, B, C))
    Oc = circumcentre(A, B, C); r = dist(Oc, A)
    assert abs(dist(Oc, B) - r) < 1e-6 and abs(dist(Oc, C) - r) < 1e-6
    f.circle(Oc, r, color=BLUE, w=1.4)
    f.poly([A, B, C], fill="#fff3e0", color=INK)
    f.dot(Oc, color=RED); f.label(P(Oc[0] + 8, Oc[1] + 4), "O", size=12, bold=True, color=RED, anchor="start")
    for p, s in ((A, "A"), (B, "B"), (C, "C")): f.dot(p); name(f, p, s, Oc)
    f.label(P(Oc[0], Oc[1] - r - 22), title, size=12, bold=True)
    return Oc, (A, B, C)

@fig
def circumcircles():
    f = Fig("circumcircles"); k = 20
    # Ex 5.1 Q1: AB = 5, A = 70, B = 60 (acute); Q2: AB = 5, A = 100, AC = 4 (obtuse); right angle case
    A1, B1 = P(0, 0), P(5 * k, 0); C1 = meet(A1, 70, B1, 120)
    o1, t1 = tri_with_circle(f, A1, B1, C1, 0, "acute: O inside")
    assert inside(o1, t1)
    A2, B2 = P(0, 0), P(5 * k, 0); C2 = along(A2, 100, 4 * k)
    o2, t2 = tri_with_circle(f, A2, B2, C2, 220, "obtuse: O outside")
    assert not inside(o2, t2)
    A3, B3, C3 = P(0, 0), P(4 * k, 0), P(0, 3 * k)
    o3, t3 = tri_with_circle(f, A3, B3, C3, 430, "right: O on hypotenuse")
    assert dist(o3, mul(add(t3[1], t3[2]), 0.5)) < 1e-6
    return f

@fig
def isosceles_circum():
    """Ex 5.1 Q3: AB = 6, BC = CA = 7."""
    f = Fig("isosceles_circum"); k = 22
    A, B = P(0, 0), P(6 * k, 0)
    C = P(3 * k, math.sqrt(49 - 9) * k)
    o, t = tri_with_circle(f, A, B, C, 0, "OA = OB = OC ≈ 3.87 cm")
    r = dist(o, t[0]) / k
    s = 10; area = math.sqrt(s * 4 * 3 * 3)
    assert abs(r - 6 * 7 * 7 / (4 * area)) < 1e-6 and abs(r - 3.874) < 1e-3
    return f

@fig
def equal_chords():
    f = Fig("equal_chords")
    f.circle(O, R, color=INK, w=2)
    A, B = on(O, R, 200), on(O, R, 130); D, E = on(O, R, 330), on(O, R, 40)
    assert abs(dist(A, B) - dist(D, E)) < 1e-9 and abs(ang(O, A, B) - ang(O, D, E)) < 1e-9
    for p, q in ((A, B), (D, E)): f.seg(p, q, color=BLUE, w=2.2); f.seg(O, p, color=HELP, w=1.2); f.seg(O, q, color=HELP, w=1.2)
    f.angle(O, 130, 200, "70°", expect=70, r=22); f.angle(O, 330, 400, "70°", expect=70, r=22)
    f.dot(O); f.label(P(8, -16), "C", size=13, bold=True)
    for p, s in ((A, "A"), (B, "B"), (D, "D"), (E, "E")): f.dot(p); name(f, p, s, O)
    return f

@fig
def chord_midpoint():
    f = Fig("chord_midpoint")
    f.circle(O, R, color=INK, w=2)
    A, B = on(O, R, 150), on(O, R, 50)
    M = mul(add(A, B), 0.5)
    assert abs(ang(M, O, A) - 90) < 1e-9
    f.seg(A, B, color=BLUE, w=2.2); f.seg(O, M, color=RED, w=2); f.seg(O, A, color=HELP, w=1.2); f.seg(O, B, color=HELP, w=1.2)
    f.right(M, dirto(M, B))
    f.ticks(A, M); f.ticks(M, B)
    f.dot(O); f.label(P(8, -16), "C", size=13, bold=True)
    for p, s in ((A, "A"), (B, "B")): f.dot(p); name(f, p, s, O)
    f.dot(M); name(f, M, "M", O)
    return f

@fig
def chords_distance():
    f = Fig("chords_distance")
    f.circle(O, R, color=INK, w=2)
    pairs = [(150, 40, BLUE), (250, 290, ORANGE)]
    out = []
    for a1, a2, col in pairs:
        A, B = on(O, R, a1), on(O, R, a2); M = mul(add(A, B), 0.5)
        f.seg(A, B, color=col, w=2.2); f.seg(O, M, color=col, w=1.4, dash="4 3"); f.right(M, dirto(M, B))
        out.append((dist(A, B), dist(O, M)))
    assert out[0][0] > out[1][0] and out[0][1] < out[1][1]
    f.dot(O); f.label(P(8, -16), "C", size=13, bold=True)
    f.label(P(0, R + 18), "longer chord, closer to the centre", size=11, color=HELP)
    return f

@fig
def parallel_chords():
    """Ex 5.3 Q3: chords 6 and 8 on opposite sides, radius 5: distances 4 and 3."""
    f = Fig("parallel_chords"); k = 18; r = 5 * k
    f.circle(O, r, color=INK, w=2)
    for half, d, col in ((3, 4, BLUE), (4, -3, ORANGE)):
        A, B = P(-half * k, d * k), P(half * k, d * k)
        assert abs(dist(O, A) - r) < 1e-9
        f.seg(A, B, color=col, w=2.2); f.dot(P(0, d * k), color=col)
    f.seg(P(0, 4 * k), P(0, -3 * k), color=RED, w=1.6, dash="4 3")
    f.label(P(10, 2 * k), "4", size=12, anchor="start", color=RED); f.label(P(10, -1.5 * k), "3", size=12, anchor="start", color=RED)
    f.label(P(0, 4 * k + 12), "6 cm", size=11, color=BLUE); f.label(P(0, -3 * k - 20), "8 cm", size=11, color=ORANGE)
    f.dot(O)
    return f

@fig
def arcs():
    f = Fig("arcs")
    f.circle(O, R, color=INK, w=1.2)
    A, B, K = on(O, R, 240), on(O, R, 140), on(O, R, 190)
    C, D, L = on(O, R, 100), on(O, R, 270), on(O, R, 10)
    f.carc(O, R, 140, 240, color=BLUE, w=4)
    f.carc(O, R, 270, 460, color=ORANGE, w=4)
    for p, s in ((A, "A"), (B, "B"), (K, "K"), (C, "C"), (D, "D"), (L, "L")): f.dot(p); name(f, p, s, O)
    f.dot(O); f.label(P(8, -16), "O", size=13, bold=True)
    assert (240 - 140) == 100 and (100 - 10) + (10 - (-90)) == 190
    return f

@fig
def central_inscribed():
    f = Fig("central_inscribed")
    f.circle(O, R, color=INK, w=2)
    A, B, D = on(O, R, 20), on(O, R, 120), on(O, R, 260)
    for p, q in ((O, A), (O, B), (D, A), (D, B)): f.seg(p, q, color=(BLUE if p is O else ORANGE), w=2)
    f.angle(O, 20, 120, "100°", expect=100, r=22, color=BLUE)
    a1, a2 = dirto(D, A), dirto(D, B)
    f.angle(D, a1, a2, "50°", expect=50, r=30, color=ORANGE)
    assert abs(ang(O, A, B) - 2 * ang(D, A, B)) < 1e-9
    f.dot(O); f.label(P(-12, -10), "C", size=13, bold=True)
    for p, s in ((A, "A"), (B, "B"), (D, "D")): f.dot(p); name(f, p, s, O)
    return f

@fig
def same_segment():
    f = Fig("same_segment")
    f.circle(O, R, color=INK, w=2)
    A, B = on(O, R, 160), on(O, R, 20)
    f.seg(A, B, w=2)
    vals = []
    for a, col in ((230, BLUE), (270, GREEN), (310, ORANGE)):
        X = on(O, R, a); f.seg(X, A, color=col, w=1.6); f.seg(X, B, color=col, w=1.6); f.dot(X, color=col)
        vals.append(ang(X, A, B))
    assert max(vals) - min(vals) < 1e-9
    for p, s in ((A, "A"), (B, "B")): f.dot(p); name(f, p, s, O)
    f.label(P(0, -R - 22), f"all {round(vals[0])}°: angles in the same segment are equal", size=11, color=HELP)
    return f

@fig
def semicircle():
    f = Fig("semicircle")
    A, B = on(O, R, 180), on(O, R, 0)
    f.carc(O, R, 0, 180, color=INK, w=2); f.seg(A, B, w=2)
    C = on(O, R, 115)
    f.poly([A, B, C], fill="#fff3e0", color=INK); f.seg(O, C, color=HELP, w=1.4, dash="4 3")
    assert abs(ang(C, A, B) - 90) < 1e-9
    f.right(C, dirto(C, B))
    f.dot(O); f.label(P(0, -16), "O", size=13, bold=True)
    for p, s in ((A, "A"), (B, "B"), (C, "C")): f.dot(p); name(f, p, s, O)
    return f

@fig
def cyclic_quad():
    f = Fig("cyclic_quad")
    f.circle(O, R, color=INK, w=2)
    Q = [on(O, R, a) for a in (110, 200, 300, 30)]
    f.poly(Q, fill="#e3f2fd", color=INK)
    angs = [ang(Q[i], Q[i - 1], Q[(i + 1) % 4]) for i in range(4)]
    assert abs(angs[0] + angs[2] - 180) < 1e-9 and abs(angs[1] + angs[3] - 180) < 1e-9
    for p, s, a in zip(Q, "ABCD", angs): f.dot(p); name(f, p, f"{s} {round(a)}°", O, off=22)
    return f

@fig
def ex_fig_x():
    f = Fig("ex_fig_x")
    f.circle(O, R, color=INK, w=2)
    D, A, B, C = on(O, R, 90), on(O, R, 170), on(O, R, 270), on(O, R, 10)
    f.poly([A, B, C, D], fill="#ffffff", color=INK)
    assert abs(ang(D, A, C) - 100) < 1e-9 and abs(ang(B, A, C) - 80) < 1e-9
    for p, s in ((A, "A"), (B, "B"), (C, "C"), (D, "D")): f.dot(p); name(f, p, s, O)
    f.label(P(D[0], D[1] - 26), "100°", size=12, bold=True); f.label(P(B[0], B[1] + 18), "x", size=13, bold=True, color=RED)
    return f

@fig
def chords_same_side():
    """End Q18: chords 10 and 24 on the same side, 7 apart: radius 13 (distances 12 and 5)."""
    f = Fig("chords_same_side"); k = 7; r = 13 * k
    f.circle(O, r, color=INK, w=2)
    for half, d, col in ((5, 12, BLUE), (12, 5, ORANGE)):
        A, B = P(-half * k, d * k), P(half * k, d * k)
        assert abs(dist(O, A) - r) < 1e-9
        f.seg(A, B, color=col, w=2.2)
    f.seg(O, P(0, 12 * k), color=RED, w=1.4, dash="4 3"); f.seg(O, P(12 * k, 5 * k), color=HELP, w=1.2)
    f.label(P(8, 9 * k), "7", size=12, anchor="start", color=RED); f.label(P(8, 2.5 * k), "5", size=12, anchor="start", color=RED)
    f.label(P(6 * k + 8, 2.5 * k), "13", size=12, color=HELP)
    f.dot(O)
    return f

@fig
def hexagon_circle():
    f = Fig("hexagon_circle")
    f.circle(O, R, color=INK, w=1.6)
    H = [on(O, R, 60 * k) for k in range(6)]
    f.poly(H, fill="#fff8e1", color=INK)
    M = mul(add(H[0], H[1]), 0.5)
    assert abs(dist(H[0], H[1]) - R) < 1e-9 and abs(dist(O, M) - R * math.sqrt(3) / 2) < 1e-9
    f.seg(O, H[0], color=BLUE, w=1.6); f.seg(O, H[1], color=BLUE, w=1.6); f.seg(O, M, color=RED, w=1.6, dash="4 3")
    f.label(P(0, -10), "r", size=12)
    f.label(P(M[0] - 2, M[1] - 22), "r√3/2", size=11, color=RED)
    return f

@fig
def chord6_dist3():
    f = Fig("chord6_dist3"); k = 22
    r = math.sqrt(18) * k
    A, B = P(-3 * k, -3 * k), P(3 * k, -3 * k)
    assert abs(dist(O, A) - r) < 1e-9
    f.circle(O, r, color=BLUE, w=1.8)
    f.seg(A, B, w=2.2); f.seg(O, P(0, -3 * k), color=RED, w=1.6, dash="4 3"); f.seg(O, A, color=HELP, w=1.2); f.seg(O, B, color=HELP, w=1.2)
    f.label(P(0, -3 * k - 18), "6 cm", size=12); f.label(P(8, -1.5 * k), "3 cm", size=12, anchor="start", color=RED)
    f.dot(O); f.label(P(-10, 6), "O", size=12, bold=True)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
