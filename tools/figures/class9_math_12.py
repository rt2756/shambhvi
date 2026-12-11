"""Figures for class 9 maths Ch 12, Quadrilaterals (Ganita Manjari Part II). Every point is placed
by coordinates or built from other points (midpoints, intersections, half-turns), and each figure
asserts the fact it shows: which shapes are convex / non-convex / self-intersecting, parallel and
equal sides of parallelograms, the Midpoint Theorem (PQ parallel to BC and half of it), the centroid
2 : 1 split, the Varignon parallelogram, angle sums, the half-turn tiling (copies around a vertex use
each angle once; two copies fill one cell of the translation grid), and the numbers used in answers."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE, PURPLE, TEAL = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#8e24aa", "#00897b"
LGREEN, LORANGE, LBLUE, LPINK, LYELLOW = "#c8e6c9", "#ffe0b2", "#e3f2fd", "#f8bbd0", "#fff8e1"

# ---------------------------------------------------------------- helpers
def mid(p, q): return P((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
def sub(p, q): return (p[0] - q[0], p[1] - q[1])
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def dot2(u, v): return u[0] * v[0] + u[1] * v[1]
def shift(p, v, k=1.0): return P(p[0] + k * v[0], p[1] + k * v[1])
def half_turn(p, c): return P(2 * c[0] - p[0], 2 * c[1] - p[1])
def close(a, b, eps=1e-6): return abs(a - b) < eps
def same(p, q): return dist(p, q) < 1e-6
def par(p1, p2, q1, q2): return abs(cross(sub(p2, p1), sub(q2, q1))) < 1e-6 * (1 + dist(p1, p2) * dist(q1, q2))
def perp(p1, p2, q1, q2): return abs(dot2(sub(p2, p1), sub(q2, q1))) < 1e-6 * (1 + dist(p1, p2) * dist(q1, q2))
def collinear(a, b, c): return abs(cross(sub(b, a), sub(c, a))) < 1e-6
def area(ps):
    return sum(cross(ps[i], ps[(i + 1) % len(ps)]) for i in range(len(ps))) / 2
def line_x(p1, p2, q1, q2):
    """Intersection of line p1p2 with line q1q2."""
    return meet(p1, dirto(p1, p2), q1, dirto(q1, q2))
def ang(v, p, q):
    """Size of angle pvq (0..180)."""
    s = (dirto(v, q) - dirto(v, p)) % 360
    return min(s, 360 - s)
def seg_cross(a, b, c, d):
    """Do segments ab and cd cross at a point inside both?"""
    d1, d2 = cross(sub(b, a), sub(c, a)), cross(sub(b, a), sub(d, a))
    d3, d4 = cross(sub(d, c), sub(a, c)), cross(sub(d, c), sub(b, c))
    return d1 * d2 < -1e-9 and d3 * d4 < -1e-9
def in_tri(p, a, b, c):
    s = [cross(sub(b, a), sub(p, a)), cross(sub(c, b), sub(p, b)), cross(sub(a, c), sub(p, c))]
    return all(x > 1e-9 for x in s) or all(x < -1e-9 for x in s)
def kind(A, B, C, D):
    """'self-intersecting', 'convex' or 'non-convex' for the 4-gon ABCD."""
    if seg_cross(A, B, C, D) or seg_cross(B, C, D, A): return "self-intersecting"
    q = [A, B, C, D]
    s = [cross(sub(q[(i + 1) % 4], q[i]), sub(q[(i + 2) % 4], q[(i + 1) % 4])) for i in range(4)]
    return "convex" if all(x > 0 for x in s) or all(x < 0 for x in s) else "non-convex"
def interior_angles(ps):
    """Internal angles of a simple polygon (any orientation), in degrees."""
    sgn = 1 if area(ps) > 0 else -1
    n, out = len(ps), []
    for i in range(n):
        a, b, c = ps[i - 1], ps[i], ps[(i + 1) % n]
        turn = math.degrees(math.atan2(cross(sub(b, a), sub(c, b)), dot2(sub(b, a), sub(c, b)))) * sgn
        out.append(180 - turn)
    return out

def name(f, p, s, away=None, off=13, size=13, color=INK):
    """Label point p, pushed off by `off` in the direction away from `away` (a point) or at angle `away`."""
    if away is None: d = 90
    elif isinstance(away, (int, float)): d = away
    else: d = dirto(away, p)
    q = along(p, d, off)
    f.label(q, s, size=size, bold=True, color=color)
def names(f, pts, labels, centre, off=13, size=13, color=INK, dots=True):
    for p, s in zip(pts, labels):
        if dots: f.dot(p, color=color)
        name(f, p, s, centre, off=off, size=size, color=color)
def outline(f, ps, color=INK, w=2.2, closed=True, dash=None):
    n = len(ps)
    for i in range(n if closed else n - 1):
        f.seg(ps[i], ps[(i + 1) % n], color=color, w=w, dash=dash)
def centroid(ps): return P(sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))
def arrow_mid(f, p, q, n=1, color=INK, t=0.5):
    f.arrows(along(p, dirto(p, q), dist(p, q) * t - 4 * n), dirto(p, q), n=n, color=color)
def iangle(f, v, p, q, label, r=18, color=GIVEN, lr=None):
    """Mark the angle at v between rays vp and vq (the one under 180), checked by geo.angle."""
    a1, a2 = dirto(v, p), dirto(v, q)
    if (a2 - a1) % 360 > 180: a1, a2 = a2, a1
    f.angle(v, a1, a2, label, expect=(a2 - a1) % 360, r=r, color=color, lr=lr)

# ================================================================ 12.0 tiling with sticks
@fig
def grid_shear():
    f = Fig("grid_shear")
    w, h, nx, ny = 34, 26, 4, 3
    for i in range(nx + 1): f.seg(P(i * w, 0), P(i * w, ny * h), color=BLUE, w=2)
    for j in range(ny + 1): f.seg(P(0, j * h), P(nx * w, j * h), color=ORANGE, w=2)
    f.label(P(nx * w / 2, -16), "rectangles", size=12)
    x0, k = 190, math.tan(d2r(30))       # second grid: verticals pushed over by 30 degrees
    for i in range(nx + 1):
        a, b = P(x0 + i * w, 0), P(x0 + i * w + ny * h * k, ny * h)
        f.seg(a, b, color=BLUE, w=2)
        assert close(dirto(a, b), 60)
    for j in range(ny + 1): f.seg(P(x0 + j * h * k, j * h), P(x0 + nx * w + j * h * k, j * h), color=ORANGE, w=2)
    f.label(P(x0 + nx * w / 2 + 20, -16), "pushed over: parallelograms", size=12)
    return f

# ================================================================ 12.1 what is a quadrilateral
SHAPES = {
    "ABCD": [P(5, 45), P(75, 60), P(60, 0), P(0, 0)],
    "NOPE": [P(22, 55), P(90, 0), P(55, 0), P(0, 0)],
    "SILY": [P(0, 0), P(25, 52), P(42, 0), P(75, 0)],
    "DART": [P(58, 46), P(15, 72), P(95, 72), P(40, 0)],
    "CUTS": [P(0, 45), P(60, 60), P(15, 0), P(70, 18)],
}

@fig
def which_quads():
    f = Fig("which_quads")
    sh = SHAPES
    assert kind(*sh["ABCD"]) == "convex"
    N, O, Pp, E = sh["NOPE"]; assert collinear(O, Pp, E)
    S, I, L, Y = sh["SILY"]; assert collinear(S, L, Y) and dist(L, Y) < dist(S, Y)
    D, A, R, T = sh["DART"]; assert in_tri(D, A, R, T) and kind(D, A, R, T) == "non-convex"
    assert kind(*sh["CUTS"]) == "self-intersecting"
    xs = {"ABCD": 0, "NOPE": 120, "SILY": 250, "DART": 370}
    for nm, x0 in xs.items():
        pts = [P(p[0] + x0, p[1] + 110) for p in sh[nm]]
        outline(f, pts, color=BLUE, w=2)
        c = centroid(pts)
        names(f, pts, list(nm), c, off=12, size=12)
    # second row: CUTS, OPENS (open path), BENT (one corner lifted off a flat sheet)
    pts = [P(p[0] + 20, p[1]) for p in sh["CUTS"]]
    outline(f, pts, color=BLUE, w=2); names(f, pts, list("CUTS"), centroid(pts), off=12, size=12)
    op = [P(150, 50), P(165, 0), P(215, 0), P(240, 35), P(205, 70)]
    outline(f, op, color=BLUE, w=2, closed=False); names(f, op, list("OPENS"), P(195, 30), off=12, size=12)
    assert not same(op[0], op[-1])
    sheet = [P(300, 0), P(420, 0), P(450, 40), P(330, 40)]
    f.poly(sheet, fill="#eceff1", color=HELP)
    B, E2, N2 = P(330, 10), P(395, 8), P(420, 30)
    T2 = P(372, 85); foot = P(372, 20)
    f.seg(T2, foot, color=HELP, w=1.2, dash="3 3")
    outline(f, [B, E2, N2, T2], color=BLUE, w=2)
    names(f, [B, E2, N2], list("BEN"), P(380, 18), off=11, size=12)
    f.dot(T2); name(f, T2, "T", 90, off=12, size=12)
    f.label(P(455, 70), "T is above the flat sheet", size=10, color=HELP, anchor="start")
    return f

@fig
def convex_dart():
    f = Fig("convex_dart")
    A, B, C, D = P(10, 100), P(120, 115), P(135, 0), P(0, 10)
    assert kind(A, B, C, D) == "convex" and seg_cross(A, C, B, D)
    f.poly([A, B, C, D], fill=LBLUE)
    f.seg(A, C, color=RED, w=1.4, dash="5 4"); f.seg(B, D, color=RED, w=1.4, dash="5 4")
    names(f, [A, B, C, D], list("ABCD"), centroid([A, B, C, D]))
    f.label(P(68, -24), "convex: diagonals cross", size=12)
    x0 = 200
    Dd, Aa, R, T = P(x0 + 70, 62), P(x0 + 20, 115), P(x0 + 150, 115), P(x0 + 55, 0)
    assert kind(Dd, Aa, R, T) == "non-convex"
    f.poly([Dd, Aa, R, T], fill=LORANGE)
    f.seg(Dd, R, color=RED, w=1.4, dash="5 4"); f.seg(Aa, T, color=RED, w=1.4, dash="5 4")
    assert not seg_cross(Dd, R, Aa, T)
    angs = interior_angles([Dd, Aa, R, T]); assert angs[0] > 180 and close(sum(angs), 360)
    a1, a2 = dirto(Dd, T), dirto(Dd, Aa)    # reflex angle at D, inside the dart
    f.angle(Dd, a1, a2, "more than 180°", expect=angs[0], r=14, lr=40)
    for p, s in ((Dd, "D"), (Aa, "A"), (R, "R"), (T, "T")): f.dot(p)
    name(f, Dd, "D", 0, off=12); name(f, Aa, "A", 135); name(f, R, "R", 45); name(f, T, "T", 270)
    f.label(P(x0 + 85, -24), "non-convex: the diagonals do not cross", size=12)
    return f

@fig
def kinds_examples():
    """Exercise answers: AB = CD but non-convex; angle A = angle C but non-convex."""
    f = Fig("kinds_examples"); k = 22
    A, B, C, D = P(0, 0), P(4 * k, 0), P(2 * k, k), P(2 * k, 5 * k)
    assert close(dist(A, B), dist(C, D)) and kind(A, B, C, D) == "non-convex" and in_tri(C, A, B, D)
    f.poly([A, B, C, D], fill=LORANGE)
    f.ticks(A, B, 1); f.ticks(C, D, 1)
    names(f, [A, B, C, D], list("ABCD"), P(2 * k, 2.2 * k))
    f.label(P(2 * k, -24), "AB = CD, dent at C", size=12)
    x0 = 190
    A, B, C, D = P(x0 - 3 * k, 0), P(x0, 4 * k), P(x0 + 3 * k, 0), P(x0, k)
    assert kind(A, B, C, D) == "non-convex" and close(ang(A, B, D), ang(C, D, B))
    f.poly([A, B, C, D], fill=LBLUE)
    iangle(f, A, D, B, "x", r=24); iangle(f, C, B, D, "x", r=24)
    names(f, [A, B, C, D], list("ABCD"), P(x0, 1.8 * k))
    f.label(P(x0, -24), "∠A = ∠C, dent at D", size=12)
    return f

@fig
def seven_regions():
    f = Fig("seven_regions")
    A, B, C = P(40, 110), P(0, 0), P(130, 0)
    box = (-150, 290, -90, 230)
    def clipline(p, q):
        a = dirto(p, q); pts = []
        for t in range(-800, 801, 1):
            r = along(p, a, t)
            if box[0] <= r[0] <= box[1] and box[2] <= r[1] <= box[3]: pts.append(r)
        return pts[0], pts[-1]
    for p, q in ((A, B), (B, C), (C, A)):
        e1, e2 = clipline(p, q); f.seg(e1, e2, color=HELP, w=1.4)
    f.poly([A, B, C], fill=LBLUE)
    names(f, [A, B, C], list("ABC"), centroid([A, B, C]), off=14)
    tags = [  # sample position of D, expected kind, text
        (P(62, 30), "non-convex", "non-convex"),
        (P(150, 95), "convex", "convex"),
        (P(-62, 60), "self-intersecting", "self-intersecting"),
        (P(75, -50), "self-intersecting", "self-intersecting"),
        (P(22, 200), "non-convex", "non-convex"),
        (P(-95, -50), "non-convex", "non-convex"),
        (P(235, -50), "non-convex", "non-convex"),
    ]
    for p, want, text in tags:
        assert kind(A, B, C, p) == want, (text, kind(A, B, C, p))
        f.label(p, text, size=11, color={"convex": GREEN, "non-convex": ORANGE, "self-intersecting": RED}[want], bold=True)
    return f

# ================================================================ 12.2 parallelograms
PA, PB, PC, PD = P(35, 75), P(160, 75), P(125, 0), P(0, 0)    # A top-left, B top-right, C bottom-right, D bottom-left

@fig
def thm1():
    f = Fig("thm1")
    assert par(PA, PB, PD, PC) and par(PA, PD, PB, PC)
    for i, x0 in enumerate((0, 270, 540)):
        A, B, C, D = (P(p[0] * 1.4 + x0, p[1] * 1.4) for p in (PA, PB, PC, PD))
        f.poly([A, B, C, D], fill=LYELLOW)
        arrow_mid(f, D, C); arrow_mid(f, A, B); arrow_mid(f, D, A, 2); arrow_mid(f, C, B, 2)
        names(f, [A, B, C, D], list("ABCD"), centroid([A, B, C, D]))
        if i == 0:
            f.seg(A, C, color=RED, w=1.6)
            assert close(dist(A, B), dist(D, C)) and close(dist(A, D), dist(B, C))
        if i == 1:
            a = ang(A, B, D); b = ang(B, A, C)
            assert close(a + b, 180) and close(ang(C, B, D), a)
            iangle(f, A, B, D, "x", r=18); iangle(f, B, A, C, "180°−x", r=16, lr=46)
            iangle(f, C, D, B, "x", r=18); iangle(f, D, C, A, "180°−x", r=16, lr=46)
        if i == 2:
            E = line_x(A, C, B, D)
            assert same(E, mid(A, C)) and same(E, mid(B, D))
            f.seg(A, C, color=RED, w=1.6); f.seg(B, D, color=RED, w=1.6)
            f.ticks(A, E, 1, color=RED); f.ticks(E, C, 1, color=RED); f.ticks(B, E, 2, color=RED); f.ticks(E, D, 2, color=RED)
            f.dot(E); name(f, E, "E", 90, off=12)
        f.label(P(x0 + 112, -22), "(" + "abc"[i] + ")", size=12)
    return f

@fig
def converses():
    f = Fig("converses")
    labels = ["opposite sides equal", "opposite angles equal", "diagonals bisect each other", "one pair equal and parallel"]
    for i in range(4):
        x0 = i * 205
        A, B, C, D = (P(p[0] * 0.95 + x0, p[1] * 0.95) for p in (PA, PB, PC, PD))
        f.poly([A, B, C, D], fill=LYELLOW)
        names(f, [A, B, C, D], list("ABCD"), centroid([A, B, C, D]), size=12)
        if i == 0:
            f.ticks(A, B, 1); f.ticks(D, C, 1); f.ticks(A, D, 2); f.ticks(B, C, 2); f.seg(A, C, color=HELP, w=1.2, dash="4 3")
        if i == 1:
            iangle(f, A, B, D, "x", r=16); iangle(f, C, D, B, "x", r=16)
            iangle(f, B, C, A, "y", r=16); iangle(f, D, A, C, "y", r=16)
        if i == 2:
            E = mid(A, C); assert same(E, mid(B, D))
            f.seg(A, C, color=RED, w=1.4); f.seg(B, D, color=RED, w=1.4)
            f.ticks(A, E, 1, color=RED); f.ticks(E, C, 1, color=RED); f.ticks(B, E, 2, color=RED); f.ticks(E, D, 2, color=RED)
        if i == 3:
            f.ticks(A, B, 1); f.ticks(D, C, 1); arrow_mid(f, A, B, t=0.3); arrow_mid(f, D, C, t=0.3)
            f.seg(A, C, color=HELP, w=1.2, dash="4 3"); f.seg(B, D, color=HELP, w=1.2, dash="4 3")
        f.label(P(x0 + 77, -20), labels[i], size=11)
    return f

@fig
def bisectors():
    f = Fig("bisectors")
    A, B, C, D = P(0, 0), P(170, 0), P(225, 100), P(55, 100)
    assert par(A, B, D, C) and par(A, D, B, C) and not close(dist(A, B), dist(B, C))
    f.poly([A, B, C, D], fill=LYELLOW)
    names(f, [A, B, C, D], list("ABCD"), centroid([A, B, C, D]))
    def bis(v, p, q):
        a1, a2 = dirto(v, p), dirto(v, q)
        return (a1 + ((a2 - a1) % 360) / 2) % 360 if (a2 - a1) % 360 < 180 else (a2 + ((a1 - a2) % 360) / 2) % 360
    bs = {v: bis(*t) for v, t in (("A", (A, B, D)), ("B", (B, C, A)), ("C", (C, D, B)), ("D", (D, A, C)))}
    pos = {"A": A, "B": B, "C": C, "D": D}
    Pp = meet(A, bs["A"], B, bs["B"]); Q = meet(B, bs["B"], C, bs["C"])
    R = meet(C, bs["C"], D, bs["D"]); S = meet(D, bs["D"], A, bs["A"])
    for v, a in bs.items():
        f.line(pos[v], a, 0, 150 if v in "AC" else 120, color=BLUE, w=1.2)
    rect = [Pp, Q, R, S]
    for i in range(4):
        assert perp(rect[i - 1], rect[i], rect[i], rect[(i + 1) % 4])
    f.poly(rect, fill=LGREEN, color=GREEN)
    for p, s in zip(rect, "PQRS"): f.dot(p, color=GREEN)
    name(f, Pp, "P", 270, color=GREEN); name(f, Q, "Q", 0, color=GREEN); name(f, R, "R", 90, color=GREEN); name(f, S, "S", 180, color=GREEN)
    f.right(Pp, dirto(Pp, Q), s=8, color=GREEN)
    return f

# ================================================================ 12.3 midpoint theorem
TA, TB, TC = P(60, 150), P(0, 0), P(190, 0)

@fig
def four_triangles():
    f = Fig("four_triangles")
    A, B, C = TA, TB, TC
    Pp, Q, R = mid(A, B), mid(A, C), mid(B, C)
    for t in ([A, Pp, Q], [Pp, B, R], [Q, R, C]): f.poly(t, fill=LBLUE)
    f.poly([Pp, Q, R], fill=LORANGE)
    s0 = sorted([dist(Pp, Q), dist(Q, R), dist(R, Pp)])
    for t in ([A, Pp, Q], [Pp, B, R], [Q, R, C]):
        assert all(close(a, b) for a, b in zip(sorted([dist(t[0], t[1]), dist(t[1], t[2]), dist(t[2], t[0])]), s0))
    names(f, [A, B, C], list("ABC"), centroid([A, B, C]))
    names(f, [Pp, Q, R], list("PQR"), centroid([A, B, C]))
    return f

@fig
def midpoint_proof():
    f = Fig("midpoint_proof")
    A, B, C = TA, TB, TC
    Pp, Q = mid(A, B), mid(A, C)
    R = line_x(Pp, Q, C, shift(C, sub(A, B)))
    assert close(dist(Pp, Q), dist(Q, R)) and close(dist(C, R), dist(A, Pp)) and par(Pp, Q, B, C)
    assert close(dist(Pp, Q), dist(B, C) / 2)
    f.poly([A, B, C], fill=LYELLOW)
    f.line(C, dirto(B, A), -25, 165, color=GREEN, w=1.6)
    f.label(along(C, dirto(B, A), 172), "l", size=13, bold=True, color=GREEN)
    f.seg(Pp, R, color=BLUE, w=2)
    arrow_mid(f, B, A, color=GREEN); arrow_mid(f, C, R, color=GREEN)
    f.ticks(A, Pp, 1); f.ticks(Pp, B, 1); f.ticks(A, Q, 2); f.ticks(Q, C, 2)
    names(f, [A, B, C], list("ABC"), centroid([A, B, C]))
    names(f, [Pp, Q], list("PQ"), P(110, 40)); f.dot(R); name(f, R, "R", 0)
    return f

@fig
def converse_two():
    f = Fig("converse_two")
    for i, x0 in enumerate((0, 280)):
        A, B, C = (P(p[0] + x0, p[1]) for p in (TA, TB, TC))
        Pp = mid(A, B)
        Q = line_x(Pp, shift(Pp, sub(C, B)), A, C)
        assert same(Q, mid(A, C))
        f.poly([A, B, C], fill=LYELLOW)
        f.ticks(A, Pp, 1); f.ticks(Pp, B, 1)
        names(f, [A, B, C], list("ABC"), centroid([A, B, C])); f.dot(Pp); name(f, Pp, "P", 180)
        if i == 0:
            R = line_x(Pp, Q, C, shift(C, sub(A, B)))
            assert same(mid(Pp, R), Q)
            f.line(C, dirto(B, A), -20, 150, color=GREEN, w=1.4)
            f.seg(Pp, R, color=BLUE, w=2); arrow_mid(f, Pp, Q, color=BLUE); arrow_mid(f, B, C, color=BLUE)
            f.dot(Q); name(f, Q, "Q", 60); f.dot(R); name(f, R, "R", 0)
            f.label(P(x0 + 95, -24), "(a) with the extra line through C", size=12)
        else:
            M = mid(A, C)
            f.seg(Pp, M, color=BLUE, w=2); f.ticks(A, M, 2); f.ticks(M, C, 2)
            f.dot(M); name(f, M, "M", 30)
            f.label(P(x0 + 95, -24), "(b) using the midpoint M of AC", size=12)
    return f

# ================================================================ 12.4 medians and centroid
@fig
def centroid_fig():
    f = Fig("centroid")
    A, B, C = TA, TB, TC
    Pp, Q, R = mid(A, B), mid(A, C), mid(B, C)
    G = centroid([A, B, C])
    for v, m in ((A, R), (B, Q), (C, Pp)):
        assert collinear(v, G, m) and close(dist(v, G), 2 * dist(G, m))
        f.seg(v, m, color=BLUE, w=1.8)
    outline(f, [A, B, C])
    names(f, [A, B, C], list("ABC"), G); names(f, [Pp, Q, R], list("PQR"), G)
    f.dot(G, color=RED); f.label(P(G[0] + 14, G[1] + 2), "M", size=13, bold=True, color=RED)
    return f

@fig
def centroid_proof():
    f = Fig("centroid_proof")
    A, B, C = TA, TB, TC
    Pp, Q = mid(A, B), mid(A, C)
    M = line_x(C, Pp, B, Q)
    X, Y = mid(B, M), mid(C, M)
    assert par(Pp, Q, X, Y) and close(dist(Pp, Q), dist(X, Y)) and close(dist(Pp, Q), dist(B, C) / 2)
    assert close(dist(M, Q), dist(M, X)) and close(dist(M, X), dist(X, B)) and close(dist(M, Pp), dist(M, Y))
    outline(f, [A, B, C]); f.seg(C, Pp, color=BLUE, w=1.8); f.seg(B, Q, color=BLUE, w=1.8)
    f.seg(Pp, Q, color=GREEN, w=2); f.seg(X, Y, color=GREEN, w=2)
    f.ticks(B, X, 1, color=RED); f.ticks(X, M, 1, color=RED); f.ticks(M, Q, 1, color=RED)
    f.ticks(C, Y, 2, color=RED); f.ticks(Y, M, 2, color=RED); f.ticks(M, Pp, 2, color=RED)
    names(f, [A, B, C], list("ABC"), centroid([A, B, C])); names(f, [Pp, Q], list("PQ"), M)
    for p, s, d in ((M, "M", 90), (X, "X", 250), (Y, "Y", 290)): f.dot(p); name(f, p, s, d)
    return f

@fig
def centroid_alt():
    f = Fig("centroid_alt")
    A, B, C = TA, TB, TC
    Pp, Q = mid(A, B), mid(A, C)
    M = line_x(C, Pp, B, Q)
    S = half_turn(A, M)
    X = line_x(A, S, B, C)
    assert par(M, C, B, S) and par(M, B, C, S) and same(X, mid(B, C)) and same(X, mid(M, S))
    outline(f, [A, B, C]); f.seg(C, Pp, color=BLUE, w=1.8); f.seg(B, Q, color=BLUE, w=1.8)
    f.seg(A, S, color=RED, w=1.6)
    f.poly([B, S, C, M], fill="#f3e5f5", color=PURPLE)
    names(f, [A, B, C], list("ABC"), centroid([A, B, C])); names(f, [Pp, Q], list("PQ"), M)
    for p, s, d in ((M, "M", 160), (X, "X", 20), (S, "S", 270)): f.dot(p); name(f, p, s, d)
    return f

# ================================================================ 12.5 Varignon
QA, QB, QC, QD = P(20, 120), P(150, 150), P(200, 20), P(0, 0)

def varignon_pts(A, B, C, D): return mid(A, B), mid(B, C), mid(C, D), mid(D, A)

@fig
def varignon():
    f = Fig("varignon")
    A, B, C, D = QA, QB, QC, QD
    Pp, Q, R, S = varignon_pts(A, B, C, D)
    assert par(Pp, Q, A, C) and par(S, R, A, C) and par(Q, R, B, D) and par(Pp, S, B, D)
    assert close(dist(Pp, Q), dist(A, C) / 2) and close(dist(Q, R), dist(B, D) / 2)
    outline(f, [A, B, C, D])
    f.seg(A, C, color=HELP, w=1.2, dash="5 4"); f.seg(B, D, color=HELP, w=1.2, dash="5 4")
    f.poly([Pp, Q, R, S], fill=LGREEN, color=GREEN)
    names(f, [A, B, C, D], list("ABCD"), centroid([A, B, C, D]))
    names(f, [Pp, Q, R, S], list("PQRS"), centroid([A, B, C, D]), color=GREEN)
    return f

@fig
def mn_bisects_ad():
    f = Fig("mn_bisects_ad")
    A, B, C = TA, TB, TC
    M, N = mid(A, B), mid(A, C)
    D = P(70, 0)
    K = line_x(M, N, A, D)
    assert same(K, mid(A, D))
    outline(f, [A, B, C]); f.seg(A, D, color=BLUE, w=1.8); f.seg(M, N, color=GREEN, w=2)
    f.ticks(A, K, 1, color=RED); f.ticks(K, D, 1, color=RED)
    names(f, [A, B, C, D], list("ABCD"), P(90, 50)); names(f, [M, N], list("MN"), P(90, 50))
    f.dot(K); name(f, K, "K", 20, off=14)
    return f

@fig
def trap_gh():
    f = Fig("trap_gh")
    A, B, C, D = P(40, 110), P(130, 110), P(220, 0), P(0, 0)
    assert par(A, B, D, C) and not close(dist(A, B), dist(C, D))
    G, H, M = mid(A, C), mid(B, D), mid(A, D)
    assert collinear(M, G, H) and par(G, H, A, B) and close(dist(G, H), abs(dist(D, C) - dist(A, B)) / 2)
    outline(f, [A, B, C, D]); f.seg(A, C, color=HELP, w=1.2, dash="5 4"); f.seg(B, D, color=HELP, w=1.2, dash="5 4")
    f.seg(M, max(G, H, key=lambda p: p[0]), color=GREEN, w=2)
    arrow_mid(f, A, B); arrow_mid(f, D, C)
    names(f, [A, B, C, D], list("ABCD"), P(100, 55))
    for p, s, d in ((G, "G", 300), (H, "H", 240), (M, "M", 180)): f.dot(p, color=GREEN); name(f, p, s, d, color=GREEN)
    return f

# ================================================================ 12.6 tiling
SOME = [P(0, 55), P(62, 78), P(96, 0), P(8, -6)]    # S, O, M, E

def tiles(nu, nv):
    S, O, M, E = SOME
    T1 = [half_turn(p, mid(O, M)) for p in SOME]       # images of S, O, M, E
    u, v = sub(M, S), sub(O, E)
    out = []
    for i in range(-nu, nu + 1):
        for j in range(-nv, nv + 1):
            off = (i * u[0] + j * v[0], i * u[1] + j * v[1])
            out.append(("A", [shift(p, off) for p in SOME]))
            out.append(("B", [shift(p, off) for p in T1]))
    return out, u, v, T1

@fig
def half_turn_fig():
    f = Fig("half_turn")
    S, O, M, E = SOME
    T1 = [half_turn(p, mid(O, M)) for p in SOME]
    assert same(T1[1], M) and same(T1[2], O)
    f.poly(SOME, fill=LGREEN, color=INK); f.poly(T1, fill=LORANGE, color=INK)
    names(f, [S, O, M, E], ["S", "O = M′", "M = O′", "E"], centroid(SOME), off=14)
    f.dot(T1[0]); name(f, T1[0], "S′", centroid(T1)); f.dot(T1[3]); name(f, T1[3], "E′", centroid(T1))
    f.dot(mid(O, M), color=RED)
    angs = interior_angles(SOME)
    for i, (v, lab) in enumerate(zip(SOME, "1234")):
        c = centroid(SOME); f.label(along(v, dirto(v, c), 20), lab, size=12, color=GREEN, bold=True)
        c1 = centroid(T1); f.label(along(T1[i], dirto(T1[i], c1), 20), lab, size=12, color=ORANGE, bold=True)
    assert close(sum(angs), 360)
    return f

def draw_tiling(f, window, varignon_lines=False):
    ts, u, v, T1 = tiles(4, 4)
    x0, x1, y0, y1 = window
    tot = 0
    for kind_, t in ts:
        c = centroid(t)
        if not (x0 <= c[0] <= x1 and y0 <= c[1] <= y1): continue
        tot += 1
        f.poly(t, fill=LGREEN if kind_ == "A" else LORANGE, color=INK)
        if varignon_lines:
            Pp, Q, R, S = varignon_pts(*t)
            outline(f, [Pp, Q, R, S], color=PURPLE, w=1.4, dash="4 3")
    return ts, u, v, T1, tot

@fig
def tiling():
    f = Fig("tiling")
    ts, u, v, T1, tot = draw_tiling(f, (-120, 260, -90, 200))
    # two copies fill one cell of the translation grid; four copies around a vertex use angles 1-4 once each
    assert close(abs(area(SOME)) + abs(area(T1)), abs(cross(u, v)))
    S, O, M, E = SOME
    around_O = [t for _, t in ts if any(same(p, O) for p in t)]
    assert len(around_O) == 4
    angs = interior_angles(SOME)
    got = sorted(interior_angles(t)[[i for i, p in enumerate(t) if same(p, O)][0]] for t in around_O)
    assert all(close(a, b) for a, b in zip(got, sorted(angs))) and close(sum(got), 360)
    f.dot(O, color=RED)
    return f

@fig
def tiling_varignon():
    f = Fig("tiling_varignon")
    draw_tiling(f, (-120, 260, -90, 200), varignon_lines=True)
    Pp, Q, R, S = varignon_pts(*SOME)
    assert par(Pp, Q, S, R) and par(Q, R, Pp, S)
    return f

@fig
def pentagon_gap():
    f = Fig("pentagon_gap")
    r = 46; c0 = P(0, 0)
    pent = [along(c0, 90 + 72 * k, r) for k in range(5)]
    angs = interior_angles(pent); assert all(close(a, 108) for a in angs)
    V = pent[2]
    for k in range(3):     # three pentagons around one vertex V, each turned by 108 degrees
        rot = [P(V[0] + (p[0] - V[0]) * math.cos(d2r(108 * k)) - (p[1] - V[1]) * math.sin(d2r(108 * k)),
                 V[1] + (p[0] - V[0]) * math.sin(d2r(108 * k)) + (p[1] - V[1]) * math.cos(d2r(108 * k))) for p in pent]
        f.poly(rot, fill=[LBLUE, LGREEN, LORANGE][k])
    gap = 360 - 3 * 108
    assert close(gap, 36)
    f.angle(V, (dirto(V, pent[3]) - gap) % 360, dirto(V, pent[3]) % 360, "36° gap", expect=gap, r=30, color=RED, lr=52)
    f.dot(V)
    return f

# ================================================================ end-of-chapter exercises
@fig
def triangle_tiling():
    f = Fig("triangle_tiling")
    A, B, C = P(0, 0), P(70, 0), P(25, 45)
    u, v = sub(B, A), sub(C, A)
    for i in range(-1, 3):
        for j in range(0, 3):
            o = (i * u[0] + j * v[0], i * u[1] + j * v[1])
            t1 = [shift(p, o) for p in (A, B, C)]
            t2 = [half_turn(p, mid(t1[1], t1[2])) for p in t1]
            assert same(t2[1], t1[2]) and same(t2[2], t1[1])
            hl = (i, j) == (0, 1)
            f.poly(t1, fill=LBLUE if not hl else "#90caf9"); f.poly(t2, fill=LYELLOW if not hl else "#ffcc80")
    return f

RULE_Y = [0, 22, 44, 66, 88, 110, 132]         # seven equally spaced ruled lines

def ruled_base(f):
    for y in RULE_Y: f.seg(P(0, y), P(230, y), color="#7986cb", w=1.2)
    Q, Pp = P(60, RULE_Y[1]), P(150, RULE_Y[5])      # ends on the 2nd and 6th lines from the bottom
    f.seg(Q, Pp, color=RED, w=2.2)
    return Q, Pp

@fig
def ruled_q():
    f = Fig("ruled_q"); ruled_base(f); return f

@fig
def ruled_a():
    f = Fig("ruled_a")
    Q, Pp = ruled_base(f)
    Mm = line_x(Q, Pp, P(0, RULE_Y[3]), P(10, RULE_Y[3]))
    assert same(Mm, mid(Q, Pp))
    R = P(Pp[0], Q[1])
    f.seg(Pp, R, color=GREEN, w=1.4, dash="4 3"); f.right(R, 90, s=8, color=GREEN)
    K = P(Pp[0], RULE_Y[3]); assert same(K, mid(Pp, R))
    f.dot(Mm, color=GREEN); f.dot(K, color=GREEN)
    f.dot(Q); f.dot(Pp)
    name(f, Q, "A", 225); name(f, Pp, "B", 45); name(f, R, "C", 315); name(f, Mm, "M", 135, color=GREEN); name(f, K, "K", 0, color=GREEN)
    return f

@fig
def self_int():
    f = Fig("self_int")
    A, B, C, D = P(0, 100), P(160, 0), P(170, 110), P(10, 0)
    E = line_x(A, B, C, D)
    assert kind(A, B, C, D) == "self-intersecting" and seg_cross(A, B, C, D)
    a, b, c, d = ang(A, D, B), ang(B, A, C), ang(C, B, D), ang(D, C, A)
    e = ang(E, A, D)
    assert close(a + d + e, 180) and close(b + c + ang(E, B, C), 180) and close(e, ang(E, B, C))
    assert a + b + c + d < 360 and close(a + b + c + d, 360 - 2 * e)
    f.poly([A, E, D], fill=LBLUE); f.poly([B, E, C], fill=LORANGE)
    outline(f, [A, B, C, D])
    iangle(f, A, D, B, "", r=24, color=BLUE); iangle(f, D, A, C, "", r=24, color=BLUE)
    iangle(f, B, A, C, "", r=26, color=ORANGE); iangle(f, C, B, D, "", r=24, color=ORANGE)
    names(f, [A, B, C, D], list("ABCD"), E, off=14)
    f.dot(E); name(f, E, "E", 0, off=14)
    return f

@fig
def apcq():
    f = Fig("apcq")
    A, B, C, D = P(0, 0), P(140, 20), P(200, 130), P(60, 110)
    assert par(A, B, D, C) and par(A, D, B, C)
    O = mid(A, C); assert same(O, mid(B, D))
    Pp, Q = along(D, dirto(D, B), 38), along(B, dirto(B, D), 38)
    assert close(dist(O, Pp), dist(O, Q)) and same(mid(Pp, Q), O)
    outline(f, [A, B, C, D]); f.seg(B, D, color=HELP, w=1.2)
    f.poly([A, Pp, C, Q], fill=LGREEN, color=GREEN)
    f.ticks(D, Pp, 1, color=RED); f.ticks(Q, B, 1, color=RED)
    names(f, [A, B, C, D], list("ABCD"), O, off=14)
    for p, s, d in ((Pp, "P", 120), (Q, "Q", 300), (O, "O", 70)): f.dot(p); name(f, p, s, d)
    return f

@fig
def fold():
    f = Fig("fold")
    A, B, C = P(0, 140), P(0, 0), P(110, 0)
    M = mid(A, B); N = line_x(M, P(10, M[1]), A, C)
    assert same(N, mid(A, C)) and perp(A, B, M, N) and par(M, N, B, C)
    f.poly([A, B, C], fill=LYELLOW); f.right(B, 0, s=10)
    f.seg(P(-15, M[1]), along(N, 0, 20), color=RED, w=1.6, dash="6 4")
    f.ticks(A, M, 1); f.ticks(M, B, 1); f.ticks(A, N, 2); f.ticks(N, C, 2)
    names(f, [A, B, C], list("ABC"), P(40, 50)); f.dot(M); name(f, M, "M", 180); f.dot(N); name(f, N, "N", 30)
    f.label(P(120, 85), "crease", size=12, color=RED, anchor="start")
    return f

@fig
def three_triangles():
    f = Fig("three_triangles")
    A, B, C = P(40, 150), P(0, 0), P(180, 0)
    Pp, Q, R = mid(B, C), mid(C, A), mid(A, B)          # medians AP, BQ, CR
    M = centroid([A, B, C])
    outline(f, [A, B, C])
    for v, m in ((A, Pp), (B, Q), (C, R)): f.seg(v, m, color=BLUE, w=1.6)
    f.poly([M, Pp, B], fill=LORANGE, color=INK); f.poly([M, Pp, C], fill=LGREEN, color=INK)
    names(f, [A, B, C], list("ABC"), M); names(f, [Pp, Q, R], list("PQR"), M); f.dot(M, color=RED)
    name(f, M, "M", 160, color=RED)
    # right: the two pieces at P put together (piece MPB turned half a turn about P)
    x0 = 230
    sh = lambda p: P(p[0] + x0 - 60, p[1])
    M1 = half_turn(M, Pp)
    pieces = [[M, Pp, C], [M1, Pp, C]]
    assert same(half_turn(B, Pp), C) and collinear(M, Pp, M1)
    assert close(dist(M, M1), dist(A, M)) and close(dist(C, M1), dist(B, M))
    f.poly([sh(p) for p in pieces[0]], fill=LGREEN, color=INK); f.poly([sh(p) for p in pieces[1]], fill=LORANGE, color=INK)
    for p, s, d in ((M, "M", 180), (Pp, "P", 270), (C, "C", 0), (M1, "M′", 270)): f.dot(sh(p)); name(f, sh(p), s, d)
    f.label(P(x0 + 30, 75), "sides AM, BM, CM", size=11, color=HELP, anchor="start")
    return f

@fig
def two_triangles():
    f = Fig("two_triangles")
    A, B, C = P(50, 140), P(0, 0), P(190, 0)
    Pp = mid(B, C); N = mid(A, B)
    Pr = half_turn(Pp, N)
    assert same(half_turn(B, N), A) and collinear(Pp, N, Pr)
    assert close(dist(Pp, Pr), dist(A, C)) and close(dist(A, Pr), dist(B, Pp))
    f.poly([A, Pp, C], fill=LBLUE); f.poly([A, N, Pp], fill=LGREEN); f.poly([N, B, Pp], fill=LORANGE)
    names(f, [A, B, C, Pp, N], list("ABCPN"), P(80, 50))
    x0 = 240
    sh = lambda p: P(p[0] + x0, p[1])
    f.poly([sh(A), sh(N), sh(Pp)], fill=LGREEN); f.poly([sh(A), sh(Pr), sh(N)], fill=LORANGE)
    for p, s, d in ((A, "A", 90), (N, "N", 200), (Pp, "P", 270), (Pr, "P′", 180)): f.dot(sh(p)); name(f, sh(p), s, d)
    return f

@fig
def trap_mid():
    f = Fig("trap_mid")
    A, B, C, D = P(40, 120), P(140, 120), P(210, 0), P(0, 0)
    E, F = mid(A, D), mid(B, C); G = mid(A, C)
    assert par(E, F, A, B) and collinear(E, G, F) and close(dist(E, F), (dist(A, B) + dist(D, C)) / 2)
    outline(f, [A, B, C, D]); f.seg(A, C, color=HELP, w=1.2, dash="5 4"); f.seg(E, F, color=GREEN, w=2)
    arrow_mid(f, A, B); arrow_mid(f, D, C)
    names(f, [A, B, C, D], list("ABCD"), P(100, 60))
    for p, s, d in ((E, "E", 180), (F, "F", 0), (G, "G", 90)): f.dot(p); name(f, p, s, d)
    return f

@fig
def para_line_o():
    f = Fig("para_line_o")
    A, B, C, D = P(0, 100), P(150, 100), P(190, 0), P(40, 0)
    O = mid(A, C); assert same(O, mid(B, D))
    Pp = line_x(O, along(O, 70, 10), A, B); Q = line_x(O, along(O, 70, 10), D, C)
    assert same(mid(Pp, Q), O)
    outline(f, [A, B, C, D]); f.seg(A, C, color=HELP, w=1.2); f.seg(B, D, color=HELP, w=1.2)
    f.seg(Pp, Q, color=BLUE, w=2)
    f.ticks(Pp, O, 1, color=RED); f.ticks(O, Q, 1, color=RED)
    names(f, [A, B, C, D], list("ABCD"), O, off=14)
    for p, s, d in ((Pp, "P", 90), (Q, "Q", 270), (O, "O", 180)): f.dot(p); name(f, p, s, d)
    return f

@fig
def trap_ratio():
    f = Fig("trap_ratio"); k = 34
    A, D, B, C = P(1.5 * k, 4 * k), P(4.5 * k, 4 * k), P(0, 0), P(5 * k, 0)
    E, F = mid(A, B), mid(D, C)
    assert close(dist(A, D), 3 * k) and close(dist(B, C), 5 * k) and close(dist(E, F), 4 * k)
    top = (3 + 4) / 2 * 2; bottom = (4 + 5) / 2 * 2
    assert close(top / bottom, 7 / 9)
    f.poly([A, D, F, E], fill=LGREEN); f.poly([E, F, C, B], fill=LORANGE)
    names(f, [A, D, B, C], list("ADBC"), P(2.5 * k, 2 * k)); names(f, [E, F], list("EF"), P(2.5 * k, 2 * k))
    f.label(P(3 * k, 4 * k + 14), "3", size=13); f.label(P(2.5 * k, -16), "5", size=13); f.label(P(2.75 * k, 2 * k + 12), "4", size=13, color=GREEN)
    return f

@fig
def parallels_ratio():
    f = Fig("parallels_ratio")
    A = P(60, 180)
    B, C = P(0, 0), P(200, 0)
    for i, x0 in enumerate((0, 280)):
        a, b, c = (P(p[0] + x0, p[1]) for p in (A, B, C))
        outline(f, [a, b, c])
        n, mpos = (3, 1) if i == 0 else (4, 3)
        for t in range(1, n):
            p = shift(a, sub(b, a), t / n); q = shift(a, sub(c, a), t / n)
            f.seg(p, q, color=BLUE if t == mpos else HELP, w=2 if t == mpos else 1.2, dash=None if t == mpos else "4 3")
            assert par(p, q, b, c)
            if t == mpos:
                f.dot(p); f.dot(q); name(f, p, "P", 180); name(f, q, "Q", 0)
        names(f, [a, b, c], list("ABC"), centroid([a, b, c]))
        f.label(P(x0 + 100, -22), "(i) AP = 1, PB = 2" if i == 0 else "(ii) AP = 1, PB = 1/3", size=12)
    return f

@fig
def trisect():
    f = Fig("trisect")
    A, B, C, D = P(0, 0), P(30, 110), P(210, 110), P(180, 0)
    assert par(A, B, D, C) and par(B, C, A, D)
    M, N = mid(A, B), mid(C, D)
    X, Y = line_x(D, M, A, C), line_x(B, N, A, C)
    assert close(dist(A, X), dist(X, Y)) and close(dist(X, Y), dist(Y, C)) and par(D, M, B, N)
    outline(f, [A, B, C, D]); f.seg(A, C, color=HELP, w=1.4)
    f.seg(D, M, color=BLUE, w=1.8); f.seg(B, N, color=BLUE, w=1.8)
    f.ticks(A, X, 1, color=RED); f.ticks(X, Y, 1, color=RED); f.ticks(Y, C, 1, color=RED)
    names(f, [A, B, C, D], list("ABCD"), P(105, 55)); names(f, [M, N], list("MN"), P(105, 55))
    for p, s, d in ((X, "X", 290), (Y, "Y", 110)): f.dot(p); name(f, p, s, d)
    return f

@fig
def varignon_odd():
    f = Fig("varignon_odd")
    for i, (pts, lab) in enumerate(((([P(0, 0), P(160, 20), P(60, 50), P(70, 150)]), "non-convex"),
                                   (([P(250, 0), P(330, 150), P(410, 0), P(240, 90)]), "self-intersecting"))):
        A, B, C, D = pts
        assert kind(A, B, C, D) == lab
        Pp, Q, R, S = varignon_pts(A, B, C, D)
        assert par(Pp, Q, S, R) and par(Q, R, Pp, S)
        outline(f, [A, B, C, D]); f.poly([Pp, Q, R, S], fill=LGREEN, color=GREEN)
        c = centroid([A, B, C, D])
        names(f, [A, B, C, D], list("ABCD"), c); names(f, [Pp, Q, R, S], list("PQRS"), c, color=GREEN, size=12)
        f.label(P(c[0], -26), lab, size=12)
    return f

@fig
def square_inscribed():
    f = Fig("square_inscribed"); s = 140
    A, B, C, D = P(0, 0), P(s, 0), P(s, s), P(0, s)
    Pp, Q, R, S = along(A, 0, s / 4), along(B, 90, s / 4), along(C, 180, s / 4), along(D, 270, s / 4)
    sides = [dist(Pp, Q), dist(Q, R), dist(R, S), dist(S, Pp)]
    assert all(close(x, sides[0]) for x in sides) and perp(Pp, Q, Q, R)
    assert not same(Pp, mid(A, B))
    outline(f, [A, B, C, D]); f.poly([Pp, Q, R, S], fill=LGREEN, color=GREEN)
    names(f, [A, B, C, D], list("ABCD"), P(s / 2, s / 2)); names(f, [Pp, Q, R, S], list("PQRS"), P(s / 2, s / 2), color=GREEN)
    f.label(P(s / 8, -14), "1", size=11); f.label(P(5 * s / 8, -14), "3", size=11)
    return f

@fig
def midpoint_alt():
    f = Fig("midpoint_alt")
    A, B, C = TA, TB, TC
    Pp, Q = mid(A, B), mid(A, C)
    S = half_turn(Pp, Q)
    assert close(dist(C, S), dist(A, Pp)) and par(C, S, A, B) and par(Pp, S, B, C) and close(dist(Pp, S), dist(B, C))
    f.poly([A, B, C], fill=LYELLOW); f.seg(Pp, S, color=BLUE, w=2); f.seg(C, S, color=GREEN, w=1.8)
    f.ticks(Pp, Q, 2, color=BLUE); f.ticks(Q, S, 2, color=BLUE); f.ticks(A, Q, 1); f.ticks(Q, C, 1)
    names(f, [A, B, C], list("ABC"), centroid([A, B, C])); names(f, [Pp, Q], list("PQ"), P(100, 30))
    f.dot(S); name(f, S, "S", 0)
    return f

@fig
def pmid_half():
    f = Fig("pmid_half"); k = 26
    A, B, C = P(0, 0), P(6 * k, 4 * k), P(8 * k, 0)
    Pp, N, Q = mid(A, B), mid(A, C), P(2 * k, 0)
    assert close(dist(Pp, N), dist(B, C) / 2) and close(dist(Pp, Q), dist(B, C) / 2) and not par(Pp, Q, B, C)
    outline(f, [A, B, C]); f.seg(Pp, N, color=GREEN, w=1.8); f.seg(Pp, Q, color=RED, w=2)
    f.circle(Pp, dist(Pp, N), color=HELP, w=1, dash="3 3")
    names(f, [A, B, C], list("ABC"), P(5 * k, 1.3 * k)); f.dot(Pp); name(f, Pp, "P", 120)
    f.dot(N, color=GREEN); name(f, N, "N", 290, color=GREEN); f.dot(Q, color=RED); name(f, Q, "Q", 250, color=RED)
    return f

@fig
def shaded_square():
    f = Fig("shaded_square"); u = 70
    def W(x, y): return P(x * u, y * u)
    L1, L2, L3, L4 = (W(0, 2), W(1, 0)), (W(1, 2), W(2, 0)), (W(0, 1), W(2, 2)), (W(0, 0), W(2, 1))
    sq = [line_x(*L1, *L3), line_x(*L1, *L4), line_x(*L2, *L4), line_x(*L2, *L3)]
    side = dist(sq[0], sq[1])
    assert all(close(dist(sq[i], sq[(i + 1) % 4]), side) for i in range(4)) and perp(sq[0], sq[1], sq[1], sq[2])
    assert close(side ** 2 / (2 * u) ** 2, 1 / 5)
    strip = [W(0, 2), W(1, 2), W(2, 0), W(1, 0)]
    assert close(abs(area(strip)), (u * 2) * u) and close(abs(area(strip)) / dist(*L1), side)
    f.poly(strip, fill="#fce4ec", color=HELP)
    f.poly(sq, fill="#f06292", color=INK)
    outline(f, [W(0, 0), W(2, 0), W(2, 2), W(0, 2)])
    for a, b in (L1, L2, L3, L4): f.seg(a, b, w=1.6)
    for a, b in ((W(0, 2), W(1, 2)), (W(1, 2), W(2, 2)), (W(0, 2), W(0, 1)), (W(0, 1), W(0, 0)),
                 (W(2, 0), W(1, 0)), (W(1, 0), W(0, 0)), (W(2, 0), W(2, 1)), (W(2, 1), W(2, 2))):
        f.ticks(a, b, 1, size=5)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
