"""Figures for class 9 maths Ch 9, Propositions and their Converses.
Every triangle is built from its angles or side lengths; the asserts check what the notes claim
about it: the isosceles altitude splits the base equally, IE = IF in the isosceles triangle AND in the
60-80-40 counterexample (where AB is not AC), a 3-4-5 triangle satisfies a^2 + b^2 = c^2, the two
'same area' triangles really have equal areas but different sides, and the two stick quadrilaterals
have equal diagonals while only one of them is a rectangle."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE, BROWN = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#a0522d"

def incentre(A, B, C):
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    s = a + b + c
    return P((a * A[0] + b * B[0] + c * C[0]) / s, (a * A[1] + b * B[1] + c * C[1]) / s)

def cross(p1, p2, q1, q2):
    """Intersection of line p1p2 with line q1q2."""
    return meet(p1, dirto(p1, p2), q1, dirto(q1, q2))

def area(ps):
    return abs(sum(ps[i][0] * ps[(i + 1) % len(ps)][1] - ps[(i + 1) % len(ps)][0] * ps[i][1] for i in range(len(ps)))) / 2

@fig
def iso_altitude():
    """Two equal base angles; the altitude AD splits the triangle into two congruent right triangles."""
    f = Fig("iso_altitude")
    B, C = P(0, 0), P(260, 0)
    A = meet(B, 65, C, 115)
    D = P(A[0], 0)
    f.poly([A, B, C], fill="#e3f2fd")
    f.seg(A, D, color=GREEN, w=2, dash="6 4")
    f.right(D, 0)
    f.angle(B, 0, 65, "x", expect=65, color=GIVEN)
    f.angle(C, 115, 180, "x", expect=65, color=GIVEN)
    assert abs(dist(B, D) - dist(D, C)) < 1e-6 and abs(dist(A, B) - dist(A, C)) < 1e-6
    for p, s, dx, dy in ((A, "A", 0, 16), (B, "B", -14, -4), (C, "C", 14, -4), (D, "D", 0, -18)):
        f.label(P(p[0] + dx, p[1] + dy), s, bold=True)
    return f

def bisector_fig(name, angB, angC, mark_equal_sides):
    f = Fig(name)
    B, C = P(0, 0), P(300, 0)
    A = meet(B, angB, C, 180 - angC)
    I = incentre(A, B, C)
    E, F = cross(B, I, A, C), cross(C, I, A, B)
    f.poly([A, B, C], fill="#fff3e0")
    f.seg(B, E, color=BLUE, w=2); f.seg(C, F, color=BLUE, w=2)
    f.angle(B, 0, angB / 2, "", r=30, color=BLUE); f.angle(B, angB / 2, angB, "", r=36, color=BLUE)
    f.angle(C, 180 - angC / 2, 180, "", r=30, color=BLUE); f.angle(C, 180 - angC, 180 - angC / 2, "", r=36, color=BLUE)
    f.seg(I, E, color=RED, w=3.2); f.seg(I, F, color=RED, w=3.2)
    f.ticks(I, E, 2, color=RED); f.ticks(I, F, 2, color=RED)
    assert abs(dist(I, E) - dist(I, F)) < 1e-6, f"{name}: IE {dist(I, E):.3f} vs IF {dist(I, F):.3f}"
    if mark_equal_sides:
        assert abs(dist(A, B) - dist(A, C)) < 1e-6
        f.ticks(A, B, 1); f.ticks(A, C, 1)
    else:
        assert abs(dist(A, B) - dist(A, C)) > 30, "the counterexample must have AB clearly different from AC"
        angA = 180 - angB - angC
        f.angle(A, dirto(A, B), dirto(A, C), f"{angA}°", expect=angA, r=26, color=GIVEN)
        f.angle(B, 0, angB, f"{angB}°", expect=angB, r=58, color=GIVEN, lr=72)
        f.angle(C, 180 - angC, 180, f"{angC}°", expect=angC, r=58, color=GIVEN, lr=74)
    for p, s, dx, dy in ((A, "A", 0, 16), (B, "B", -14, -4), (C, "C", 14, -4), (E, "E", 14, 6), (F, "F", -14, 6), (I, "I", 0, -16)):
        f.label(P(p[0] + dx, p[1] + dy), s, bold=True)
    f.dot(I)
    return f

@fig
def incentre_iso():
    return bisector_fig("incentre_iso", 70, 70, True)

@fig
def incentre_60():
    return bisector_fig("incentre_60", 80, 40, False)

@fig
def pyth_converse():
    """Triangle ABC with a = 3, b = 4, c = 5 units (no right angle assumed), and the right triangle XYZ
    built with legs a and b."""
    f = Fig("pyth_converse"); u = 40
    a, b, c = 3, 4, 5
    assert a * a + b * b == c * c
    # ABC: C at origin, A along the base; B placed from the three side lengths
    C, A = P(0, 0), P(b * u, 0)
    angC = math.degrees(math.acos((a * a + b * b - c * c) / (2 * a * b)))
    B = along(C, angC, a * u)
    assert abs(dist(A, B) - c * u) < 1e-6
    f.poly([A, B, C], fill="#e3f2fd")
    f.label(P((B[0] + C[0]) / 2 - 16, (B[1] + C[1]) / 2), "a", color=BLUE, bold=True)
    f.label(P((A[0] + C[0]) / 2, -16), "b", color=BLUE, bold=True)
    f.label(P((A[0] + B[0]) / 2 + 12, (A[1] + B[1]) / 2 + 10), "c", color=BLUE, bold=True)
    f.label(P(C[0] - 14, -6), "C", bold=True); f.label(P(A[0] + 14, -6), "A", bold=True); f.label(P(B[0], B[1] + 16), "B", bold=True)
    f.label(P(b * u / 2, -44), "given: a² + b² = c²", size=13)
    # XYZ: right angle at Z, legs a and b
    ox = 260
    Z, X = P(ox, 0), P(ox + b * u, 0)
    Y = P(ox, a * u)
    f.poly([X, Y, Z], fill="#e8f5e9")
    f.right(Z, 0)
    f.label(P(ox - 16, a * u / 2), "a", color=GREEN, bold=True)
    f.label(P(ox + b * u / 2, -16), "b", color=GREEN, bold=True)
    f.label(P(ox + b * u / 2 + 14, a * u / 2 + 10), "?", color=RED, bold=True)
    f.label(P(Z[0] - 14, -6), "Z", bold=True); f.label(P(X[0] + 14, -6), "X", bold=True); f.label(P(Y[0], Y[1] + 16), "Y", bold=True)
    f.label(P(ox + b * u / 2, -44), "built with a right angle at Z", size=13)
    return f

@fig
def same_area():
    """Two triangles with area 6 square units that are not congruent."""
    f = Fig("same_area"); u = 34
    T1 = [P(0, 0), P(6 * u, 0), P(2 * u, 2 * u)]
    T2 = [P(8 * u, 0), P(12 * u, 0), P(9 * u, 3 * u)]
    assert abs(area(T1) - 6 * u * u) < 1e-6 and abs(area(T2) - 6 * u * u) < 1e-6
    s1 = sorted(dist(T1[i], T1[(i + 1) % 3]) for i in range(3)); s2 = sorted(dist(T2[i], T2[(i + 1) % 3]) for i in range(3))
    assert any(abs(x - y) > 1 for x, y in zip(s1, s2)), "the two triangles must not be congruent"
    for T, base, h, col in ((T1, 6, 2, "#e3f2fd"), (T2, 4, 3, "#fff3e0")):
        f.poly(T, fill=col)
        top = T[2]
        f.seg(top, P(top[0], 0), color=GREEN, w=1.6, dash="5 4"); f.right(P(top[0], 0), 0, s=8)
        f.label(P((T[0][0] + T[1][0]) / 2, -16), f"base {base}", size=13)
        f.label(P(top[0] + 26, top[1] / 2), f"h {h}", size=13, color=GREEN)
        f.label(P((T[0][0] + T[1][0]) / 2, -38), f"area ½ × {base} × {h} = 6", size=13, color=BLUE, bold=True)
    return f

@fig
def sticks():
    """Two equal sticks as diagonals: crossing at both midpoints gives a rectangle; crossing elsewhere
    gives a quadrilateral with equal diagonals that is not a rectangle."""
    f = Fig("sticks"); L = 200
    def quad(ox, t1, t2, ang, title):
        O = P(ox, 0)
        p1, p3 = along(O, 180 + ang / 2, L * t1), along(O, ang / 2, L * (1 - t1))
        p2, p4 = along(O, 180 - ang / 2, L * t2), along(O, -ang / 2, L * (1 - t2))
        assert abs(dist(p1, p3) - L) < 1e-6 and abs(dist(p2, p4) - L) < 1e-6
        Q = [p1, p2, p3, p4]
        f.poly(Q, fill="#fffde7")
        f.seg(p1, p3, color=BROWN, w=5); f.seg(p2, p4, color=BROWN, w=5)
        f.label(P(ox, -110), title, size=13)
        sides = [dist(Q[i], Q[(i + 1) % 4]) for i in range(4)]
        return Q, sides
    Q, s = quad(0, 0.5, 0.5, 70, "cross at both middles: rectangle")
    assert abs(s[0] - s[2]) < 1e-6 and abs(s[1] - s[3]) < 1e-6 and abs(dist(Q[0], Q[2]) ** 2 - s[0] ** 2 - s[1] ** 2) < 1e-6
    Q, s = quad(270, 0.25, 0.6, 70, "cross elsewhere: not a rectangle")
    assert abs(s[0] - s[2]) > 5, "the second quadrilateral must not be a rectangle"
    return f

@fig
def multiples():
    """Numbers 1 to 24: multiples of 3 ringed, multiples of 6 filled. Every filled number is ringed."""
    f = Fig("multiples"); g = 30
    for n in range(1, 25):
        x = (n - 1) * g
        if n % 3 == 0:
            f.circle(P(x, 0), 12, color=BLUE, w=2)
        if n % 6 == 0:
            f.poly([along(P(x, 0), 45 + 90 * k, 11) for k in range(4)], fill="#ffcc80", color=ORANGE)
        f.label(P(x, 0), str(n), size=12, bold=n % 3 == 0)
    assert all(n % 3 == 0 for n in range(1, 25) if n % 6 == 0)
    assert any(n % 6 for n in range(1, 25) if n % 3 == 0)
    f.label(P(0, -30), "ringed = multiple of 3     shaded square = multiple of 6", anchor="start", size=12, color=BLUE)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
