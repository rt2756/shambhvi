"""Figures for class 9 maths Ch 6, Measuring Space: Perimeter and Area. Curved regions are drawn as
polygons with many points sampled on their arcs, so their areas can be measured (shoelace formula)
and asserted against the answers in the notes: the perimeters of the shapes in the perimeter
exercise, the petal areas, the lens of two circles, the lunes, the annulus, the shaded fractions,
the nine rectangles and Baudhayana's square."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE, PURPLE = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#8e24aa"
LBLUE, LRED, LGREEN, LORANGE, LPURPLE, LYELLOW = "#bbdefb", "#ffcdd2", "#c8e6c9", "#ffe0b2", "#e1bee7", "#fff8e1"
PI = math.pi

def arcp(c, r, a1, a2, n=90):
    """Points on the arc about c, from angle a1 to a2 (degrees). Goes counter-clockwise when
    a2 > a1 and clockwise when a2 < a1, so a region can be traced in either direction."""
    return [along(c, a1 + (a2 - a1) * k / n, r) for k in range(n + 1)]

def area(ps):
    s = 0.0
    for i in range(len(ps)):
        x1, y1 = ps[i]; x2, y2 = ps[(i + 1) % len(ps)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2

def length(ps, closed=False):
    pts = ps + ([ps[0]] if closed else [])
    return sum(dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))

def close(a, b, tol, what):
    assert abs(a - b) <= tol, f"{what}: measured {a:.4f}, expected {b:.4f}"

def region(f, ps, fill):
    f.poly(ps, fill=fill, color=fill)

def outline(f, ps, color=INK, w=2.0, closed=True, dash=None):
    pts = ps + ([ps[0]] if closed else [])
    for i in range(len(pts) - 1):
        f.seg(pts[i], pts[i + 1], color=color, w=w, dash=dash)

def name(f, p, s, d, off=14, color=INK, size=13):
    q = along(p, d, off); f.label(P(q[0], q[1] - 5), s, size=size, bold=True, color=color)

def mid(p, q): return mul(add(p, q), 0.5)

# ---------- perimeter of a circle ----------

@fig
def c_over_d():
    f = Fig("c_over_d")
    for x, r in ((0, 30), (110, 50), (250, 75)):
        c = P(x, 0)
        f.circle(c, r, color=BLUE, w=2)
        f.seg(P(x - r, 0), P(x + r, 0), color=RED, w=1.8)
        f.label(P(x, 10), "D", size=12, color=RED, bold=True)
        f.label(P(x, r + 12), "C", size=12, color=BLUE, bold=True)
    f.label(P(110, -95), "C ÷ D is the same for every circle", size=12, color=INK)
    return f

@fig
def hexagon_pi():
    """Inscribed hexagon (perimeter 6) and circumscribed hexagon (perimeter 4*sqrt 3) round a circle of radius 1."""
    f = Fig("hexagon_pi"); k = 90; O = P(0, 0)
    inner = [along(O, 60 * i, k) for i in range(6)]
    a_out = 2 / math.sqrt(3)                      # circumradius of the hexagon whose inradius is 1
    outer = [along(O, 30 + 60 * i, a_out * k) for i in range(6)]
    close(length(inner, True) / k, 6, 1e-9, "inscribed hexagon perimeter")
    close(length(outer, True) / k, 4 * math.sqrt(3), 1e-9, "circumscribed hexagon perimeter")
    close(dist(O, mid(outer[0], outer[1])) / k, 1, 1e-9, "outer hexagon touches the circle")
    f.poly(outer, fill="#fff8e1", color=ORANGE)
    f.circle(O, k, color=BLUE, w=2.2)
    outline(f, inner, color=GREEN, w=2)
    f.seg(O, inner[0], color=INK, w=1.4); f.seg(O, inner[1], color=INK, w=1.4)
    f.label(P(50, -10), "1", size=12); f.dot(O)
    f.label(P(0, -k - 40), "inside hexagon 6 < circle 2π < outside hexagon 4√3", size=12)
    return f

@fig
def arc_length():
    f = Fig("arc_length"); O = P(0, 0); r = 90
    f.circle(O, r, color=HELP, w=1.2, dash="4 4")
    f.carc(O, r, 0, 70, color=RED, w=3.2)
    A, B = along(O, 0, r), along(O, 70, r)
    f.seg(O, A, w=1.8); f.seg(O, B, w=1.8)
    f.angle(O, 0, 70, "θ°", expect=70, r=24)
    for p, s, d in ((O, "O", 220), (A, "A", 0), (B, "B", 70)): f.dot(p); name(f, p, s, d)
    f.label(P(55, -14), "r", size=13)
    return f

@fig
def track():
    """Schematic 400 m track: two straights of 84.39 m and two semicircles, inner radius 36.5 m;
    lanes are 1.22 m wide (drawn wider so they can be seen)."""
    k = 1.6; L, R0, lane = 84.39, 36.5, 1.22
    close(2 * L + 2 * PI * (R0 + 0.3), 400, 0.05, "running line 0.3 m inside lane 1 measures 400 m")
    f = Fig("track"); A, B = P(0, 0), P(L * k, 0)
    for i in range(5):
        r = (R0 + 4 * i) * k
        f.seg(P(0, r), P(L * k, r), color=INK, w=1.4); f.seg(P(0, -r), P(L * k, -r), color=INK, w=1.4)
        f.carc(B, r, -90, 90, color=INK, w=1.4); f.carc(A, r, 90, 270, color=INK, w=1.4)
    for p, s in ((A, "A"), (B, "B")): f.dot(p); f.label(P(p[0], p[1] - 16), s, size=12, bold=True)
    f.seg(B, along(B, 30, R0 * k), color=RED, w=1.6, dash="4 3")
    f.label(P(L * k + 18, 30), "36.5 m", size=11, color=RED, anchor="start")
    f.label(P(L * k / 2, R0 * k - 16), "84.39 m", size=12)
    f.label(P(L * k / 2, -R0 * k - 40), "lanes (drawn wider than real)", size=11, color=HELP)
    return f

@fig
def two_circle_outline():
    """Example: two circles of radius r through each other's centres; the outside boundary is two 240-degree arcs."""
    f = Fig("two_circle_outline"); r = 70; A, B = P(0, 0), P(r, 0)
    C, D = P(r / 2, r * math.sqrt(3) / 2), P(r / 2, -r * math.sqrt(3) / 2)
    close(dist(A, C), r, 1e-9, "AC = r"); close(dist(B, C), r, 1e-9, "BC = r")
    f.carc(A, r, 60, 300, color=RED, w=2.6); f.carc(B, r, 240, 480, color=RED, w=2.6)
    f.carc(A, r, -60, 60, color=HELP, w=1.2, dash="4 3"); f.carc(B, r, 120, 240, color=HELP, w=1.2, dash="4 3")
    outline(f, [A, B, C], color=BLUE, w=1.4)
    f.seg(A, D, color=BLUE, w=1.4); f.seg(B, D, color=BLUE, w=1.4)
    f.angle(A, 0, 60, "60°", expect=60, r=18, lr=30)
    for p, s, d in ((A, "A", 180), (B, "B", 0), (C, "C", 90), (D, "D", 270)): f.dot(p); name(f, p, s, d)
    return f

@fig
def semicircle_paths():
    f = Fig("semicircle_paths"); k = 18
    Pp, Q = P(0, 0), P(12 * k, 0)
    f.carc(P(6 * k, 0), 6 * k, 0, 180, color=RED, w=2.4)
    x = 0
    for d, col, up in ((4, BLUE, False), (5, GREEN, True), (3, ORANGE, False)):
        c = P((x + d / 2) * k, 0)
        f.carc(c, d / 2 * k, 180, 360, color=col, w=2.4) if not up else f.carc(c, d / 2 * k, 0, 180, color=col, w=2.4)
        x += d
    assert x == 12
    f.seg(Pp, Q, color=HELP, w=1.2, dash="4 3")
    for p, s in ((Pp, "P"), (Q, "Q")): f.dot(p); f.label(P(p[0], p[1] - 16), s, size=13, bold=True)
    f.label(P(6 * k, 6 * k + 14), "a", size=13, color=RED, bold=True)
    f.label(P(2 * k, -2 * k - 14), "b", size=13, color=BLUE, bold=True)
    f.label(P(6.5 * k, 2.5 * k + 12), "c", size=13, color=GREEN, bold=True)
    f.label(P(10.5 * k, -1.5 * k - 14), "d", size=13, color=ORANGE, bold=True)
    return f

# ---------- Exercise Set 6.1, Q5 and Q7 ----------
K5 = 3.0

def q5_fig(name_, parts, expect, lab):
    """parts: list of point lists; their total length must equal the expected perimeter."""
    f = Fig(name_)
    tot = 0
    for ps in parts:
        tot += length(ps)
        outline(f, ps, color=INK, w=2.2, closed=False)
    close(tot / K5, expect, 1e-3, name_ + " perimeter")
    return f

@fig
def q5_i():
    k = 1.2; L, D = 80, 60
    parts = [[P(0, D / 2 * k), P(L * k, D / 2 * k)], [P(0, -D / 2 * k), P(L * k, -D / 2 * k)],
             arcp(P(L * k, 0), D / 2 * k, -90, 90, 400), arcp(P(0, 0), D / 2 * k, 90, 270, 400)]
    f = Fig("q5_i"); tot = sum(length(p) for p in parts)
    close(tot / k, 160 + 60 * PI, 1e-2, "q5_i perimeter")
    for ps in parts: outline(f, ps, closed=False)
    f.seg(P(0, -D / 2 * k), P(0, D / 2 * k), color=HELP, w=1.2, dash="4 3"); f.seg(P(L * k, -D / 2 * k), P(L * k, D / 2 * k), color=HELP, w=1.2, dash="4 3")
    f.label(P(L * k / 2, -D / 2 * k + 12), "80 m", size=12); f.label(P(12, 0), "60 m", size=12, anchor="start")
    return f

@fig
def q5_ii():
    k = 12
    parts = [arcp(P(0, 0), 6 * k, 0, 180, 400), arcp(P(0, 0), 4 * k, 0, 180, 400),
             [P(-6 * k, 0), P(-4 * k, 0)], [P(4 * k, 0), P(6 * k, 0)]]
    f = Fig("q5_ii"); close(sum(length(p) for p in parts) / k, 10 * PI + 4, 1e-2, "q5_ii perimeter")
    region(f, arcp(P(0, 0), 6 * k, 0, 180) + arcp(P(0, 0), 4 * k, 180, 0), LORANGE)
    for ps in parts: outline(f, ps, closed=False)
    f.seg(P(-4 * k, 0), P(4 * k, 0), color=HELP, w=1.2, dash="4 3")
    f.label(P(0, 12), "8 cm", size=12); f.label(P(0, -16), "12 cm (outer)", size=12)
    return f

@fig
def q5_iii():
    k = 8; s = 10
    c = [P(s / 2 * k, 0), P(s * k, s / 2 * k), P(s / 2 * k, s * k), P(0, s / 2 * k)]
    parts = [arcp(c[0], s / 2 * k, 180, 360, 300), arcp(c[1], s / 2 * k, -90, 90, 300),
             arcp(c[2], s / 2 * k, 0, 180, 300), arcp(c[3], s / 2 * k, 90, 270, 300)]
    f = Fig("q5_iii"); close(sum(length(p) for p in parts) / k, 20 * PI, 1e-2, "q5_iii perimeter")
    for ps in parts: outline(f, ps, closed=False)
    outline(f, [P(0, 0), P(s * k, 0), P(s * k, s * k), P(0, s * k)], color=HELP, w=1.2, dash="4 3")
    f.label(P(s / 2 * k, s / 2 * k), "square 10 cm", size=12)
    return f

@fig
def q5_iv():
    k = 7; s = 12
    T = [P(0, 0), P(s * k, 0), P(s / 2 * k, s * math.sqrt(3) / 2 * k)]
    parts = []
    for i in range(3):
        p, q = T[i], T[(i + 1) % 3]
        a = dirto(p, q)
        parts.append(arcp(mid(p, q), s / 2 * k, a + 180, a + 360, 300))   # outside the triangle (clockwise side)
    f = Fig("q5_iv"); close(sum(length(p) for p in parts) / k, 18 * PI, 1e-2, "q5_iv perimeter")
    for ps in parts: outline(f, ps, closed=False)
    outline(f, T, color=HELP, w=1.2, dash="4 3")
    f.label(P(s / 2 * k, 14), "12 cm (equilateral)", size=12)
    return f

@fig
def q5_v():
    k = 4; s = 14
    # 3 x 3 grid of squares of side s, corners replaced by quarter circles centred at the inner corners
    parts = [arcp(P(1.5 * s * k, 3 * s * k), s / 2 * k, 0, 180, 200),      # top bump
             arcp(P(3 * s * k, 1.5 * s * k), s / 2 * k, -90, 90, 200),     # right bump
             arcp(P(1.5 * s * k, 0), s / 2 * k, 180, 360, 200),           # bottom bump
             arcp(P(0, 1.5 * s * k), s / 2 * k, 90, 270, 200),            # left bump
             arcp(P(2 * s * k, 2 * s * k), s * k, 0, 90, 200), arcp(P(s * k, 2 * s * k), s * k, 90, 180, 200),
             arcp(P(s * k, s * k), s * k, 180, 270, 200), arcp(P(2 * s * k, s * k), s * k, 270, 360, 200)]
    f = Fig("q5_v"); close(sum(length(p) for p in parts) / k, 4 * PI * s, 1e-1, "q5_v perimeter")
    for i in range(4):
        f.seg(P(i * s * k, 0), P(i * s * k, 3 * s * k), color=HELP, w=1, dash="3 3")
        f.seg(P(0, i * s * k), P(3 * s * k, i * s * k), color=HELP, w=1, dash="3 3")
    for ps in parts: outline(f, ps, closed=False)
    f.label(P(1.5 * s * k, 2.5 * s * k), "14 cm", size=12)
    return f

@fig
def q5_vi():
    k = 6
    big = arcp(P(14 * k, 0), 14 * k, 0, 180, 400)
    smalls = []
    for i, up in enumerate((True, False, True, False)):
        c = P((3.5 + 7 * i) * k, 0)
        smalls.append(arcp(c, 3.5 * k, 180, 0, 200) if up else arcp(c, 3.5 * k, 180, 360, 200))
    f = Fig("q5_vi"); close((length(big) + sum(length(p) for p in smalls)) / k, 28 * PI, 1e-2, "q5_vi perimeter")
    outline(f, big, closed=False)
    for ps in smalls: outline(f, ps, closed=False)
    f.seg(P(0, 0), P(28 * k, 0), color=HELP, w=1.2, dash="4 3")
    f.label(P(14 * k, -36), "28 cm", size=12); f.label(P(14 * k, 50), "small ones: 7 cm across", size=11, color=HELP)
    return f

@fig
def q5_vii():
    k = 10; A, B, C = P(0, 0), P(8 * k, 0), P(8 * k, 6 * k)       # right angle at B
    close(dist(A, C) / k, 10, 1e-9, "hypotenuse 10")
    parts = [arcp(mid(A, B), 4 * k, 180, 360, 300), arcp(mid(B, C), 3 * k, -90, 90, 300),
             arcp(mid(A, C), 5 * k, dirto(mid(A, C), C), dirto(mid(A, C), A), 300)]
    f = Fig("q5_vii"); close(sum(length(p) for p in parts) / k, 12 * PI, 1e-2, "q5_vii perimeter")
    for ps in parts: outline(f, ps, closed=False)
    outline(f, [A, B, C], color=HELP, w=1.2, dash="4 3"); f.right(B, 90)
    f.label(P(4 * k, 12), "8 cm", size=12); f.label(P(8 * k - 8, 3 * k), "6 cm", size=12, anchor="end")
    return f

@fig
def q5_viii():
    k = 12
    parts = [arcp(P(6 * k, 0), 6 * k, 0, 180, 400)] + [arcp(P((2 + 4 * i) * k, 0), 2 * k, 180, 0, 200) for i in range(3)]
    f = Fig("q5_viii"); close(sum(length(p) for p in parts) / k, 12 * PI, 1e-2, "q5_viii perimeter")
    for ps in parts: outline(f, ps, closed=False)
    for i in range(3): f.label(P((2 + 4 * i) * k, -14), "4 cm", size=11)
    return f

@fig
def q5_ix():
    k = 6
    parts = [arcp(P(10 * k, 0), 10 * k, 180, 0, 400) if False else arcp(P(10 * k, 0), 10 * k, 0, 180, 400),
             arcp(P(5 * k, 0), 5 * k, 180, 360, 300) if False else arcp(P(5 * k, 0), 5 * k, 180, 0, 300),
             arcp(P(15 * k, 0), 5 * k, 180, 360, 300)]
    f = Fig("q5_ix"); close(sum(length(p) for p in parts) / k, 20 * PI, 1e-2, "q5_ix perimeter")
    for ps in parts: outline(f, ps, closed=False)
    f.seg(P(0, 0), P(20 * k, 0), color=HELP, w=1.2, dash="4 3")
    f.label(P(5 * k, -14), "10 cm", size=11); f.label(P(15 * k, 14), "10 cm", size=11)
    return f

def petals_square_fig(nm, s, k, show_area=False):
    """Four semicircles inside a square of side s, centred at the side midpoints. Each petal is the
    overlap of two neighbouring semicircles: two quarter-circle arcs of radius s/2."""
    f = Fig(nm); h = s / 2
    M = [P(h * k, 0), P(s * k, h * k), P(h * k, s * k), P(0, h * k)]
    corners = [P(0, 0), P(s * k, 0), P(s * k, s * k), P(0, s * k)]
    Cn = P(h * k, h * k)
    pet_area, pet_len = 0, 0
    for i in range(4):
        corner = corners[i]
        m1, m2 = M[(i - 1) % 4], M[i]                  # midpoints on the two sides meeting at this corner
        a1 = arcp(m1, h * k, dirto(m1, corner), dirto(m1, Cn), 120)
        a2 = arcp(m2, h * k, dirto(m2, Cn), dirto(m2, corner), 120)
        # make the arcs bulge the right way: each arc must stay inside the square
        if any(not (-1e-6 <= p[0] <= s * k + 1e-6 and -1e-6 <= p[1] <= s * k + 1e-6) for p in a1):
            a1 = arcp(m1, h * k, dirto(m1, corner), dirto(m1, Cn) - 360 if dirto(m1, Cn) > dirto(m1, corner) else dirto(m1, Cn) + 360, 120)
        if any(not (-1e-6 <= p[0] <= s * k + 1e-6 and -1e-6 <= p[1] <= s * k + 1e-6) for p in a2):
            a2 = arcp(m2, h * k, dirto(m2, Cn), dirto(m2, corner) - 360 if dirto(m2, corner) > dirto(m2, Cn) else dirto(m2, corner) + 360, 120)
        pet = a1 + a2
        region(f, pet, "#7e57c2" if show_area else LPURPLE)
        outline(f, pet, color=INK, w=1.6)
        pet_area += area(pet); pet_len += length(a1) + length(a2)
    outline(f, corners, color=HELP, w=1.4, dash="5 4")
    return f, pet_area / k / k, pet_len / k

@fig
def petals_square():
    f, A, L = petals_square_fig("petals_square", 14, 9)
    close(L, 88 * PI / (22 / 7), 0.05, "four petals: eight quarter arcs of radius 7")    # 28 pi = 88 cm with pi = 22/7
    f.label(P(14 * 9 + 8, 7 * 9), "14 cm", size=12, anchor="start")
    return f

@fig
def petals_hexagon():
    """Arcs of radius 42 centred at the vertices of a regular hexagon of side 42: each passes through the
    centre and the two neighbouring vertices, a 120-degree arc."""
    f = Fig("petals_hexagon"); k = 2.4; s = 42; O = P(0, 0)
    V = [along(O, 60 * i, s * k) for i in range(6)]
    outline(f, V, color=HELP, w=1.4, dash="5 4")
    tot = 0
    for i in range(6):
        a = 60 * i + 180
        arc = arcp(V[i], s * k, a - 60, a + 60, 200)
        close(dist(arc[0], V[(i + 1) % 6]), 0, 1e-6, "arc starts at a neighbouring vertex")
        close(dist(arc[100], O), 0, 1e-6, "arc passes through the centre")
        close(dist(arc[-1], V[(i - 1) % 6]), 0, 1e-6, "arc ends at the other neighbour")
        outline(f, arc, color=INK, w=1.8, closed=False); tot += length(arc)
        f.dot(V[i])
    close(tot / k, 6 * 2 * PI * s / 3, 1e-2, "six 120-degree arcs")
    f.label(along(mid(V[0], V[1]), 30, 18), "42 cm", size=12, anchor="start")
    return f

# ---------- areas of rectangle, parallelogram, triangle ----------

@fig
def parallelogram_rect():
    f = Fig("parallelogram_rect"); k = 22
    B, C, D, A = P(0, 0), P(6 * k, 0), P(8 * k, 4 * k), P(2 * k, 4 * k)
    f.poly([B, C, D, A], fill=LBLUE, color=INK)
    E = P(2 * k, 0)
    f.seg(A, E, color=RED, w=1.6, dash="4 3"); f.right(E, 0, color=RED)
    f.label(P(3 * k, -14), "base b", size=12); f.label(P(2 * k + 6, 2 * k), "h", size=13, anchor="start", color=RED)
    x = 10 * k
    tri = [P(x, 0), P(x + 2 * k, 0), P(x + 2 * k, 4 * k)]
    rect = [P(x + 2 * k, 0), P(x + 6 * k, 0), P(x + 8 * k, 4 * k), P(x + 2 * k, 4 * k)]
    f.poly(rect, fill=LBLUE, color=INK)
    moved = [P(x + 6 * k, 0), P(x + 8 * k, 0), P(x + 8 * k, 4 * k)]
    f.poly(moved, fill=LORANGE, color=INK)
    outline(f, tri, color=ORANGE, w=1.4, dash="4 3")
    close(area([B, C, D, A]), area(rect) + area(moved), 1e-9, "cut and moved: same area")
    f.label(P(x + 5 * k, -14), "b", size=12); f.seg(P(x + 2 * k, 0), P(x + 8 * k, 0), color=INK, w=2.2); f.label(P(x + 1 * k, 2 * k), "cut off", size=11, color=ORANGE)
    f.label(P(x + 7 * k + 4, 2.5 * k), "moved", size=11, color=ORANGE, anchor="start")
    return f

@fig
def thin_parallelogram():
    f = Fig("thin_parallelogram"); k = 20
    B, C, D, A = P(0, 0), P(3 * k, 0), P(10 * k, 3 * k), P(7 * k, 3 * k)
    f.poly([B, C, D, A], fill=LBLUE, color=INK)
    foot = P(D[0], 0)
    f.seg(C, foot, color=HELP, w=1.2, dash="3 3"); f.seg(D, foot, color=RED, w=1.4, dash="4 3"); f.right(foot, 90, color=RED)
    for p, s, d in ((A, "A", 90), (B, "B", 225), (C, "C", 270), (D, "D", 45)): f.dot(p); name(f, p, s, d)
    f.label(P(foot[0] + 6, 1.5 * k), "h", size=13, color=RED, anchor="start")
    return f

@fig
def triangle_in_rect():
    f = Fig("triangle_in_rect"); k = 20
    F, G, E = P(0, 0), P(8 * k, 0), P(3 * k, 5 * k)
    H, I = P(0, 5 * k), P(8 * k, 5 * k)
    outline(f, [F, G, I, H], color=HELP, w=1.4, dash="4 3")
    f.poly([F, G, E], fill=LGREEN, color=INK)
    J = P(3 * k, 0); f.seg(E, J, color=RED, w=1.4, dash="4 3"); f.right(J, 0, color=RED)
    close(area([F, G, E]), area([F, G, I, H]) / 2, 1e-9, "triangle is half its rectangle")
    f.label(P(1.5 * k, -14), "b1", size=12); f.label(P(5.5 * k, -14), "b2", size=12)
    for p, s, d in ((F, "F", 225), (G, "G", 315), (E, "E", 90), (J, "J", 270), (H, "H", 135), (I, "I", 45)): f.dot(p); name(f, p, s, d)
    x = 11 * k                                          # obtuse case
    F2, G2, E2 = P(x, 0), P(x + 4 * k, 0), P(x + 7 * k, 5 * k)
    f.poly([F2, G2, E2], fill=LGREEN, color=INK)
    J2 = P(x + 7 * k, 0); f.seg(G2, J2, color=HELP, w=1.2, dash="3 3"); f.seg(E2, J2, color=RED, w=1.4, dash="4 3"); f.right(J2, 90, color=RED)
    big, small = [F2, J2, E2], [G2, J2, E2]
    close(area([F2, G2, E2]), area(big) - area(small), 1e-9, "obtuse triangle = big right triangle - small one")
    for p, s, d in ((F2, "F", 225), (G2, "G", 270), (E2, "E", 90), (J2, "J", 315)): f.dot(p); name(f, p, s, d)
    return f

@fig
def two_triangles():
    f = Fig("two_triangles"); k = 22
    A, B, C = P(2 * k, 4 * k), P(0, 0), P(6 * k, 0)
    D = add(A, (C[0] - B[0], C[1] - B[1]))              # the copy turned through 180 degrees about the midpoint of AC
    f.poly([A, B, C], fill=LBLUE, color=INK); f.poly([A, C, D], fill=LORANGE, color=INK)
    close(area([A, B, C]), area([A, C, D]), 1e-9, "the turned copy is congruent")
    for p, s, d in ((A, "A", 135), (B, "B", 225), (C, "C", 315), (D, "D", 45)): f.dot(p); name(f, p, s, d)
    return f

@fig
def median_halves():
    f = Fig("median_halves"); k = 22
    A, B, C = P(3 * k, 5 * k), P(0, 0), P(8 * k, 0)
    D = mid(B, C)
    f.poly([A, B, D], fill=LBLUE, color=INK); f.poly([A, D, C], fill=LGREEN, color=INK)
    close(area([A, B, D]), area([A, D, C]), 1e-9, "median halves the area")
    H = P(A[0], 0); f.seg(A, H, color=RED, w=1.4, dash="4 3"); f.right(H, 0, color=RED)
    f.ticks(B, D, 1); f.ticks(D, C, 1)
    for p, s, d in ((A, "A", 90), (B, "B", 225), (C, "C", 315), (D, "D", 270)): f.dot(p); name(f, p, s, d)
    f.label(P(A[0] + 6, 2 * k), "h", size=13, color=RED, anchor="start")
    return f

@fig
def rhombus_areas():
    """Three rhombuses with all sides 3: the area 9 sin(angle) changes with the angle."""
    f = Fig("rhombus_areas"); k = 26; x = 0
    for t in (90, 60, 35):
        B = P(x, 0); C = P(x + 3 * k, 0); A = along(B, t, 3 * k); D = add(A, (3 * k, 0))
        f.poly([B, C, D, A], fill=LYELLOW, color=INK)
        ar = area([B, C, D, A]) / k / k
        close(ar, 9 * math.sin(math.radians(t)), 1e-9, "rhombus area")
        f.label(P(x + 1.5 * k + 1.5 * k * math.cos(math.radians(t)), -16), f"area {ar:.2f}".replace(".00", ""), size=12)
        x += 3 * k + 3 * k * math.cos(math.radians(t)) + 30
    f.label(P(x / 2, 3 * k + 16), "all sides 3 units", size=12, color=HELP)
    return f

@fig
def heron_345():
    f = Fig("heron_345"); k = 28
    B, C, A = P(0, 0), P(3 * k, 0), P(0, 4 * k)
    f.poly([A, B, C], fill=LGREEN, color=INK); f.right(B, 0)
    close(dist(A, C) / k, 5, 1e-9, "hypotenuse 5")
    f.label(P(1.5 * k, -14), "3", size=13); f.label(P(-12, 2 * k), "4", size=13); f.label(P(1.8 * k, 2.3 * k), "5", size=13)
    for p, s, d in ((A, "A", 90), (B, "B", 225), (C, "C", 315)): f.dot(p); name(f, p, s, d)
    return f

@fig
def circum_incircle():
    f = Fig("circum_incircle"); k = 20
    A, B, C = P(3 * k, 7 * k), P(0, 0), P(9 * k, 0)
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    s = (a + b + c) / 2; Ar = area([A, B, C])
    close(Ar, math.sqrt(s * (s - a) * (s - b) * (s - c)), 1e-6, "Heron")
    R = a * b * c / (4 * Ar); r = Ar / s
    I = P((a * A[0] + b * B[0] + c * C[0]) / (2 * s), (a * A[1] + b * B[1] + c * C[1]) / (2 * s))
    close(I[1], r, 1e-6, "incircle touches BC")
    # circumcentre: on the perpendicular bisector x = 4.5k
    ox = 4.5 * k; oy = (dist(A, P(ox, 0)) ** 2 - (4.5 * k) ** 2) / (2 * A[1]) if False else None
    Ox = 4.5 * k; Oy = ((A[0] - Ox) ** 2 + A[1] ** 2 - Ox ** 2) / (2 * A[1])
    Oc = P(Ox, Oy); close(dist(Oc, A), R, 1e-6, "circumradius abc/(4 area)"); close(dist(Oc, B), R, 1e-6, "circumradius")
    f.circle(Oc, R, color=BLUE, w=1.8); f.circle(I, r, color=RED, w=1.8)
    f.poly([A, B, C], fill="none", color=INK)
    f.dot(Oc, color=BLUE); f.dot(I, color=RED)
    f.label(P(Oc[0] + 8, Oc[1] + 10), "R", size=12, color=BLUE, anchor="start"); f.label(P(I[0], I[1] - r / 2), "r", size=12, color=RED)
    f.seg(Oc, A, color=BLUE, w=1.2, dash="3 3"); f.seg(I, P(I[0], 0), color=RED, w=1.2, dash="3 3")
    for p, s_, d in ((A, "A", 90), (B, "B", 225), (C, "C", 315)): f.dot(p); name(f, p, s_, d)
    f.label(P(4.5 * k, -16), "a", size=13); f.label(P(1.2 * k, 3.8 * k), "c", size=13); f.label(P(6.5 * k, 3.8 * k), "b", size=13)
    return f

@fig
def iso_trapezium():
    f = Fig("iso_trapezium"); k = 22
    a, b, c = 2, 4, math.sqrt(10)                       # top 2a = 4, bottom 2b = 8, slant sides c
    h = math.sqrt(c * c - (b - a) ** 2)
    D, C = P(0, 0), P(2 * b * k, 0); A, B = P((b - a) * k, h * k), P((b + a) * k, h * k)
    close(dist(B, C) / k, c, 1e-9, "slant side c")
    s = a + b + c
    close(area([A, B, C, D]) / k / k, math.sqrt((s - 2 * a) * (s - 2 * b) * (s - c) ** 2), 1e-6, "Brahmagupta = trapezium formula")
    f.poly([A, B, C, D], fill=LYELLOW, color=INK)
    Fh = P(B[0], 0); f.seg(B, Fh, color=RED, w=1.4, dash="4 3"); f.right(Fh, 90, color=RED)
    f.label(P(4 * k, h * k + 14), "2a", size=12); f.label(P(4 * k, -14), "2b", size=12)
    f.label(P(0.5 * k, h * k / 2), "c", size=12, anchor="end"); f.label(P(7.4 * k, h * k / 2 + 6), "c", size=12, anchor="start")
    f.label(P(B[0] - 6, h * k / 2), "h", size=12, color=RED, anchor="end")
    for p, s_, d in ((A, "A", 135), (B, "B", 45), (C, "C", 315), (D, "D", 225)): f.dot(p); name(f, p, s_, d)
    return f

@fig
def baudhayana_square():
    """Rectangle 8 x 2 squared: AF = (a + b)/2 = 5, BK = sqrt(ab) = 4, so square HPQS has area 16."""
    f = Fig("baudhayana_square"); k = 26; a, b = 8, 2
    A, D, C, B = P(0, 0), P(a * k, 0), P(a * k, b * k), P(0, b * k)
    m = (a + b) / 2
    E, F = P(b * k, 0), P(m * k, 0); G, H = P(m * k, m * k), P(0, m * k)
    x = math.sqrt(m * m - (m - b) ** 2)
    K = P(x * k, b * k); Pp = P(x * k, m * k)
    close(dist(H, K), dist(H, G), 1e-9, "K is on the arc with centre H through G")
    close((dist(H, Pp) / k) ** 2, a * b, 1e-9, "HP squared = ab")
    S, Q = P(0, (m - x) * k), P(x * k, (m - x) * k)
    f.poly([A, D, C, B], fill=LBLUE, color=INK)
    outline(f, [A, F, G, H], color=HELP, w=1.4, dash="5 4")
    f.poly([H, Pp, Q, S], fill="none", color=RED)
    outline(f, [H, Pp, Q, S], color=RED, w=2.4)
    a0 = dirto(H, G); a1 = dirto(H, K)
    f.carc(H, m * k, a1, a0, color=GREEN, w=1.6)
    f.seg(H, K, color=GREEN, w=1.2, dash="3 3")
    for p, s_, d in ((A, "A", 225), (D, "D", 315), (C, "C", 0), (B, "B", 180), (E, "E", 270), (F, "F", 270),
                     (G, "G", 45), (H, "H", 135), (K, "K", 300), (Pp, "P", 90), (Q, "Q", 300), (S, "S", 180)):
        f.dot(p); name(f, p, s_, d)
    f.label(P(a * k / 2, -30), "a", size=13); f.label(P(a * k + 12, b * k / 2), "b", size=13, anchor="start")
    return f

# ---------- Exercise Set 6.2 ----------

@fig
def ex62_q1():
    f = Fig("ex62_q1"); k = 16
    D, C, B, A = P(0, 0), P(10 * k, 0), P(10 * k, 8 * k), P(0, 8 * k)
    E = P(10 * k, 3 * k)
    outline(f, [D, C, B, A])
    f.poly([A, D, E], fill=LGREEN, color=INK)
    close(area([A, D, E]) / k / k, 40, 1e-9, "ADE = 40")
    for p, s, d in ((A, "A", 135), (B, "B", 45), (C, "C", 315), (D, "D", 225), (E, "E", 0)): f.dot(p); name(f, p, s, d)
    f.label(P(5 * k, -14), "10 cm", size=12); f.label(P(-8, 4 * k), "8 cm", size=12, anchor="end")
    return f

@fig
def ex62_q10():
    f = Fig("ex62_q10"); k = 24
    A, B, C, D = P(0, 6 * k), P(0, 0), P(6 * k, 0), P(6 * k, 6 * k)
    Pp = P(2.2 * k, 3.7 * k)
    f.poly([Pp, A, B], fill=LRED, color=INK); f.poly([Pp, C, D], fill=LRED, color=INK)
    f.poly([Pp, B, C], fill=LGREEN, color=INK); f.poly([Pp, D, A], fill=LGREEN, color=INK)
    close(area([Pp, A, B]) + area([Pp, C, D]), area([Pp, B, C]) + area([Pp, D, A]), 1e-9, "red = green")
    for p, s, d in ((A, "A", 135), (B, "B", 225), (C, "C", 315), (D, "D", 45), (Pp, "P", 100)): f.dot(p); name(f, p, s, d)
    return f

@fig
def ex62_q11():
    f = Fig("ex62_q11"); k = 22
    B, C, A = P(0, 0), P(9 * k, 0), P(2.5 * k, 6 * k)
    D = mid(A, B); Pp = P(6 * k, 0)
    # Q on AB (or AC side) with CQ parallel to PD: Q = B + t (A - B), solve cross((Q - C), (D - P)) = 0
    dx, dy = D[0] - Pp[0], D[1] - Pp[1]
    ux, uy = A[0] - B[0], A[1] - B[1]
    t = ((C[0] - B[0]) * dy - (C[1] - B[1]) * dx) / (ux * dy - uy * dx)
    Q = P(B[0] + t * ux, B[1] + t * uy)
    assert 0 < t <= 1, "Q lies on AB"
    close(area([B, Pp, Q]), area([A, B, C]) / 2, 1e-6, "BPQ is half of ABC")
    f.poly([A, B, C], fill="none", color=INK)
    f.poly([B, Pp, Q], fill=LBLUE, color=INK)
    f.seg(Pp, D, color=RED, w=1.6); f.seg(C, Q, color=RED, w=1.6, dash="5 3"); f.seg(C, D, color=HELP, w=1.2, dash="3 3")
    for p, s, d in ((A, "A", 90), (B, "B", 225), (C, "C", 315), (D, "D", 160), (Pp, "P", 270), (Q, "Q", 160)): f.dot(p); name(f, p, s, d)
    return f

# ---------- area of a circle ----------

@fig
def circle_slices():
    """16 slices of a circle laid alternately up and down: almost a parallelogram, base pi r, height r."""
    f = Fig("circle_slices"); r = 70; n = 16; O = P(0, 0); w = 360 / n
    for i in range(n):
        sl = [O] + arcp(O, r, i * w, (i + 1) * w, 12)
        region(f, sl, LORANGE if i < n / 2 else LBLUE); outline(f, sl, color=INK, w=1)
    x0 = r + 40; chord = 2 * r * math.sin(math.radians(w / 2))
    tot = 0
    for i in range(n):
        up = i % 2 == 0
        base_x = x0 + (i // 2) * chord + (0 if up else chord / 2)
        if up:
            tip = P(base_x + chord / 2, r * math.cos(math.radians(w / 2)) - r / 2)
            ang = 270
        else:
            tip = P(base_x + chord / 2, -r * math.cos(math.radians(w / 2)) + r / 2)
            ang = 90
        sl = [tip] + arcp(tip, r, ang - w / 2, ang + w / 2, 12)
        region(f, sl, LORANGE if up else LBLUE); outline(f, sl, color=INK, w=1)
        tot += area(sl)
    close(tot, PI * r * r, 0.01 * PI * r * r, "the slices keep the circle's area")
    f.label(P(x0 + 4 * chord, -r / 2 - 26), "about π r (half the circumference)", size=12)
    f.label(P(x0 + 8.8 * chord, 0), "r", size=13, anchor="start")
    return f

@fig
def sector_segment():
    f = Fig("sector_segment"); r = 80; O = P(0, 0)
    sec = [O] + arcp(O, r, 20, 100)
    region(f, sec, LBLUE); outline(f, sec, color=INK, w=1.8)
    f.angle(O, 20, 100, "θ°", expect=80, r=22)
    f.label(P(0, r / 2 + 10), "sector", size=12, color=BLUE)
    x = 230; O2 = P(x, 0)
    seg_ = arcp(O2, r, 20, 100)
    region(f, seg_, LGREEN); outline(f, seg_, color=INK, w=1.8)
    f.seg(O2, seg_[0], color=HELP, w=1.2, dash="3 3"); f.seg(O2, seg_[-1], color=HELP, w=1.2, dash="3 3")
    f.label(P(x + r * 0.75, r * 0.95), "segment", size=12, color=GREEN, anchor="start")
    for c in (O, O2):
        f.circle(c, r, color=HELP, w=1.2, dash="4 4"); f.dot(c)
    close(area(seg_), area([O2] + arcp(O2, r, 20, 100)) - area([O2, seg_[0], seg_[-1]]), 1e-6, "segment = sector - triangle")
    return f

@fig
def segment_60():
    """Exercise 6.3 Q5: radius 15, 60 degrees."""
    f = Fig("segment_60"); k = 5; r = 15; O = P(0, 0)
    seg_ = arcp(O, r * k, 60, 120, 300)
    region(f, seg_, LGREEN); outline(f, seg_, color=INK, w=1.8)
    f.circle(O, r * k, color=INK, w=1.6)
    f.seg(O, seg_[0], color=BLUE, w=1.4); f.seg(O, seg_[-1], color=BLUE, w=1.4)
    f.angle(O, 60, 120, "60°", expect=60, r=20)
    close(area(seg_) / k / k, PI * 225 / 6 - math.sqrt(3) / 4 * 225, 0.05, "minor segment")
    f.label(P(-28, 30), "15 cm", size=11, color=BLUE, anchor="end"); f.dot(O)
    return f

@fig
def inscribed_polygons():
    f = Fig("inscribed_polygons"); r = 55; x = 0
    for n, ratio in ((3, 3 * math.sqrt(3) / (4 * PI)), (4, 2 / PI), (6, 3 * math.sqrt(3) / (2 * PI))):
        O = P(x, 0)
        V = [along(O, 90 + 360 * i / n, r) for i in range(n)]
        f.poly(V, fill=LYELLOW, color=INK); f.circle(O, r, color=BLUE, w=1.8)
        close(area(V) / (PI * r * r), ratio, 1e-9, f"{n}-gon ratio")
        f.label(P(x, -r - 18), f"{ratio:.3f} of the circle", size=11)
        x += 2 * r + 30
    return f

# ---------- end-of-chapter ----------

@fig
def area_models():
    f = Fig("area_models"); k = 22
    a, b = 6, 2
    # (a + b)(a - b): a x a square minus b x b corner; the strip b x (a - b) moves to make a (a + b) x (a - b) rectangle
    f.poly([P(0, 0), P(a * k, 0), P(a * k, (a - b) * k), P(0, (a - b) * k)], fill=LBLUE, color=INK)
    f.poly([P(0, (a - b) * k), P((a - b) * k, (a - b) * k), P((a - b) * k, a * k), P(0, a * k)], fill=LORANGE, color=INK)
    outline(f, [P((a - b) * k, (a - b) * k), P(a * k, (a - b) * k), P(a * k, a * k), P((a - b) * k, a * k)], color=HELP, w=1.2, dash="4 3")
    f.label(P(a * k / 2, -14), "a", size=12); f.label(P(-10, a * k / 2), "a", size=12)
    f.label(P((a - 0.5 * b) * k, (a - 0.5 * b) * k), "b²", size=12, color=HELP)
    f.label(P((a - b) / 2 * k, (a - b / 2) * k), "strip", size=11)
    x = (a + 2) * k                                     # after moving the strip
    f.poly([P(x, 0), P(x + a * k, 0), P(x + a * k, (a - b) * k), P(x, (a - b) * k)], fill=LBLUE, color=INK)
    f.poly([P(x + a * k, 0), P(x + (a + b) * k, 0), P(x + (a + b) * k, (a - b) * k), P(x + a * k, (a - b) * k)], fill=LORANGE, color=INK)
    close((a + b) * (a - b), a * a - b * b, 0, "difference of squares")
    f.label(P(x + (a + b) / 2 * k, -14), "a + b", size=12); f.label(P(x - 8, (a - b) / 2 * k), "a − b", size=12, anchor="end")
    # (a + b + c)^2
    y = -12 * k; s = [3, 2, 1.5]; names = ["a", "b", "c"]
    cols = {(0, 0): LBLUE, (1, 1): LBLUE, (2, 2): LBLUE}
    tot = 0; px = 0
    for i in range(3):
        py = 0
        for j in range(3):
            cell = [P(px * k, y + py * k), P((px + s[i]) * k, y + py * k), P((px + s[i]) * k, y + (py + s[j]) * k), P(px * k, y + (py + s[j]) * k)]
            f.poly(cell, fill=cols.get((i, j), LORANGE), color=INK)
            lab = names[i] + "²" if i == j else names[min(i, j)] + names[max(i, j)]
            f.label(P((px + s[i] / 2) * k, y + (py + s[j] / 2) * k), lab, size=12)
            tot += s[i] * s[j]; py += s[j]
        px += s[i]
    close(tot, sum(s) ** 2, 1e-9, "nine pieces fill the big square")
    return f

@fig
def trapezium_proofs():
    f = Fig("trapezium_proofs"); k = 20
    a, b, h = 4, 8, 4
    A, B, C, D = P(1 * k, h * k), P((1 + a) * k, h * k), P(b * k, 0), P(0, 0)
    f.poly([A, B, C, D], fill=LBLUE, color=INK)
    f.seg(A, C, color=RED, w=1.4, dash="4 3")
    close(area([A, B, C, D]), area([A, B, C]) + area([A, C, D]), 1e-9, "trapezium = two triangles")
    close(area([A, B, C, D]) / k / k, (a + b) * h / 2, 1e-9, "trapezium formula")
    f.label(P(3 * k, h * k + 14), "a", size=12); f.label(P(4 * k, -14), "b", size=12)
    x = 11 * k                                          # two copies make a parallelogram
    T1 = [P(x + 1 * k, h * k), P(x + (1 + a) * k, h * k), P(x + b * k, 0), P(x, 0)]
    T2 = [P(x + (1 + a) * k, h * k), P(x + (1 + a + b) * k, h * k), P(x + (a + b) * k, 0), P(x + b * k, 0)]
    f.poly(T1, fill=LBLUE, color=INK); f.poly(T2, fill=LORANGE, color=INK)
    close(area(T1), area(T2), 1e-9, "the turned copy is congruent")
    close(area(T1) + area(T2), (a + b) * k * h * k, 1e-9, "parallelogram with base a + b")
    f.label(P(x + (a + b) / 2 * k, -14), "b + a", size=12)
    return f

@fig
def kite():
    f = Fig("kite"); k = 20
    A, B, C, D = P(0, 5 * k), P(-3 * k, 3 * k), P(0, -4 * k), P(3 * k, 3 * k)
    f.poly([A, B, C, D], fill=LGREEN, color=INK)
    f.seg(A, C, color=RED, w=1.6, dash="4 3"); f.seg(B, D, color=BLUE, w=1.6, dash="4 3")
    close(area([A, B, C, D]), dist(A, C) * dist(B, D) / 2, 1e-9, "kite = half product of diagonals")
    for p, s, d in ((A, "A", 90), (B, "B", 180), (C, "C", 270), (D, "D", 0)): f.dot(p); name(f, p, s, d)
    return f

@fig
def triangle_fraction():
    f = Fig("triangle_fraction"); k = 24
    A, B, C = P(2 * k, 6 * k), P(0, 0), P(10 * k, 0)
    M = mid(A, B); P1 = add(A, mul(add(C, mul(A, -1)), 1 / 3)); P2 = add(A, mul(add(C, mul(A, -1)), 2 / 3))
    sh = [B, M, P1, P2]
    f.poly([A, B, C], fill="none", color=INK); f.poly(sh, fill="#9fa8da", color=INK)
    close(area(sh) / area([A, B, C]), 0.5, 1e-9, "shaded half")
    f.ticks(A, M, 2); f.ticks(M, B, 2); f.ticks(A, P1, 1); f.ticks(P1, P2, 1); f.ticks(P2, C, 1)
    for p, s, d in ((A, "A", 90), (B, "B", 225), (C, "C", 315), (M, "M", 160), (P1, "P", 45), (P2, "Q", 45)): f.dot(p); name(f, p, s, d)
    return f

@fig
def square_fraction():
    f = Fig("square_fraction"); k = 30; s = 6
    A, B, C, D = P(0, 0), P(s * k, 0), P(s * k, s * k), P(0, s * k)
    mAB, mBC, mCD, mDA = mid(A, B), mid(B, C), mid(C, D), mid(D, A)
    lines = [(A, mBC), (B, mCD), (C, mDA), (D, mAB)]
    def inter(l1, l2):
        (p, q), (r_, t) = l1, l2
        return meet(p, dirto(p, q), r_, dirto(r_, t))
    inner = [inter(lines[i], lines[(i + 1) % 4]) for i in range(4)]
    close(area(inner) / area([A, B, C, D]), 0.2, 1e-9, "inner square is a fifth")
    outline(f, [A, B, C, D]); f.poly(inner, fill="#9fa8da", color=INK)
    for p, q in lines: f.seg(p, q, color=INK, w=1.6)
    for p, q in ((A, B), (B, C), (C, D), (D, A)):
        f.ticks(p, mid(p, q), 2); f.ticks(mid(p, q), q, 2)
    return f

def circles_in_rect(nm, n, col, lcol):
    f = Fig(nm); r = 22
    rect = [P(0, 0), P(2 * r * n, 0), P(2 * r * n, 2 * r), P(0, 2 * r)]
    f.poly(rect, fill="#fde7d4", color=INK)
    tot = 0
    for i in range(n):
        disc = arcp(P(r + 2 * r * i, r), r, 0, 360, 360)
        region(f, disc, lcol); f.circle(P(r + 2 * r * i, r), r, color=col, w=1.8); tot += area(disc)
    close(tot / area(rect), PI / 4, 1e-3, "circles cover pi/4")
    return f

@fig
def circles3():
    return circles_in_rect("circles3", 3, PURPLE, LPURPLE)

@fig
def circles4():
    return circles_in_rect("circles4", 4, RED, LRED)

@fig
def nine_rectangles():
    """Top row: 4 rectangles lying down (L wide, W tall); bottom row: 5 standing (W wide, L tall). 4L = 5W, 9LW = 72."""
    W = math.sqrt(32 / 5); L = 5 * W / 4
    close(4 * L, 5 * W, 1e-9, "rows have the same width"); close(9 * L * W, 72, 1e-9, "total area 72")
    close(2 * (L + W), 18 * math.sqrt(10) / 5, 1e-9, "perimeter 18 root 10 / 5")
    f = Fig("nine_rectangles"); k = 22
    for i in range(4): f.poly([P(i * L * k, L * k), P((i + 1) * L * k, L * k), P((i + 1) * L * k, (L + W) * k), P(i * L * k, (L + W) * k)], fill=LRED, color=INK)
    for i in range(5): f.poly([P(i * W * k, 0), P((i + 1) * W * k, 0), P((i + 1) * W * k, L * k), P(i * W * k, L * k)], fill=LRED, color=INK)
    f.label(P(L * k / 2, (L + W / 2) * k), "L", size=12); f.label(P(-8, (L + W / 2) * k), "W", size=12, anchor="end")
    f.label(P(W * k / 2, -14), "W", size=12); f.label(P(-8, L / 2 * k), "L", size=12, anchor="end")
    return f

@fig
def trisection_triangles():
    f = Fig("trisection_triangles"); k = 22
    B, C, A = P(0, 0), P(9 * k, 0), P(2 * k, 6 * k)
    T1, T2 = P(3 * k, 0), P(6 * k, 0)
    blue, red = [A, B, T1], [A, T2, C]
    f.poly(blue, fill="#9fa8da", color=INK); f.poly([A, T1, T2], fill="#ffffff", color=INK); f.poly(red, fill="#e57373", color=INK)
    close(area(blue), area(red), 1e-9, "equal bases, same height")
    for p, s, d in ((A, "A", 90), (B, "B", 225), (C, "C", 315), (T1, "P", 270), (T2, "Q", 270)): f.dot(p); name(f, p, s, d)
    return f

@fig
def quarter_semicircles():
    """Square side s with corner O at bottom-left; quarter circle centre O radius s; semicircles on the
    bottom and left sides. A = overlap of the semicircles, B = quarter disc outside both semicircles."""
    f = Fig("quarter_semicircles"); s = 160; O = P(0, 0); h = s / 2
    c1, c2 = P(h, 0), P(0, h)
    lensA = arcp(c1, h, 180, 90) + arcp(c2, h, 0, -90)          # O -> (h, h) on the bottom circle, back on the left circle
    regB = arcp(O, s, 0, 90, 300) + arcp(c2, h, 90, 0, 150) + arcp(c1, h, 90, 0, 150)
    # B goes: (s, 0) round the big arc to (0, s), down the left semicircle to (h, h), down the bottom semicircle to (s, 0)
    close(area(lensA), area(regB), 0.003 * s * s, "A and B have equal area")
    outline(f, [O, P(s, 0), P(s, s), P(0, s)], color=INK, w=1.6)
    region(f, regB, "#9fa8da"); region(f, lensA, "#f4511e")
    f.carc(O, s, 0, 90, color=INK, w=1.8); f.carc(c1, h, 0, 180, color=INK, w=1.6); f.carc(c2, h, -90, 90, color=INK, w=1.6)
    f.label(P(h * 0.55, h * 0.55), "A", size=14, bold=True, color="#ffffff")
    f.label(P(s * 0.78, s * 0.6), "B", size=14, bold=True)
    return f

@fig
def flower():
    k = 60
    f, A, L = petals_square_fig("flower", 2, k, show_area=True)
    close(A, 2 * PI - 4, 0.005, "flower area 2 pi - 4"); close(L, 4 * PI, 0.005, "flower perimeter 4 pi")
    f.label(P(k, 2 * k + 14), "2", size=13); f.label(P(2 * k + 10, k), "2", size=13, anchor="start")
    return f

@fig
def annulus():
    f = Fig("annulus"); R, r = 90, 60; O = P(0, 0)
    half = math.sqrt(R * R - r * r)
    ring = arcp(O, R, 0, 360, 360) + arcp(O, r, 360, 0, 360)
    close(PI * (R * R - r * r), PI * (2 * half) ** 2 / 4, 1e-6, "ring area = pi l^2 / 4")
    region(f, arcp(O, R, 0, 360, 360), "#9ccc65"); region(f, arcp(O, r, 0, 360, 360), "#ffffff")
    f.circle(O, R, color=INK, w=1.8); f.circle(O, r, color=INK, w=1.8)
    B, C, A = P(-half, r), P(half, r), P(0, r)
    f.seg(B, C, w=2); f.seg(O, A, color=RED, w=1.4, dash="4 3"); f.seg(O, C, color=BLUE, w=1.4, dash="4 3"); f.right(A, 270, color=RED)
    for p, s, d in ((B, "B", 150), (C, "C", 30), (A, "A", 90), (O, "O", 270)): f.dot(p); name(f, p, s, d)
    f.label(P(6, r / 2), "r", size=12, color=RED, anchor="start"); f.label(P(half / 2 + 12, r / 2 - 6), "R", size=12, color=BLUE, anchor="start")
    return f

@fig
def lunes():
    """Right triangle, right angle at V; semicircles on the legs (outwards) and on the hypotenuse
    (towards the triangle). The two lunes outside the hypotenuse circle add up to the triangle."""
    f = Fig("lunes"); k = 22
    V, Pa, Pb = P(0, 0), P(0, 3 * k), P(7 * k, 0)                 # legs 3 and 7
    Mh = mid(Pa, Pb); Rh = dist(Pa, Pb) / 2
    leg1 = arcp(mid(V, Pa), 1.5 * k, 90, 270, 300)            # left of the vertical leg, from Pa to V
    leg2 = arcp(mid(V, Pb), 3.5 * k, 180, 360, 300)           # below the horizontal leg, from V to Pb
    hyp_a = arcp(Mh, Rh, dirto(Mh, V), dirto(Mh, Pa), 300)       # short arcs of the hypotenuse circle,
    hyp_b = arcp(Mh, Rh, dirto(Mh, Pb), dirto(Mh, V), 300)       # clockwise, just outside the legs
    lune1 = leg1 + hyp_a                # Pa -> V along the leg circle, V -> Pa along the hypotenuse circle
    lune2 = leg2 + hyp_b                # V -> Pb, then Pb -> V
    close(area(lune1) + area(lune2), area([V, Pa, Pb]), 0.002 * area([V, Pa, Pb]), "lunes = triangle")
    f.poly([V, Pa, Pb], fill="#a5d6a7", color=INK)
    region(f, lune1, "#a5d6a7"); region(f, lune2, "#a5d6a7")
    outline(f, leg1, closed=False); outline(f, leg2, closed=False); outline(f, hyp_a, closed=False); outline(f, hyp_b, closed=False)
    f.label(P(-1.0 * k, 1.5 * k), "A", size=13, bold=True); f.label(P(3.5 * k, -2.6 * k), "B", size=13, bold=True)
    f.label(P(2.0 * k, 0.9 * k), "C", size=13, bold=True); f.right(V, 0)
    return f

@fig
def lens():
    f = Fig("lens"); r = 80; A, B = P(0, 0), P(r, 0)
    C, D = P(r / 2, r * math.sqrt(3) / 2), P(r / 2, -r * math.sqrt(3) / 2)
    ln = arcp(A, r, -60, 60, 200) + arcp(B, r, 120, 240, 200)
    close(area(ln) / r / r, 2 * PI / 3 - math.sqrt(3) / 2, 1e-3, "lens = 2 pi / 3 - root 3 / 2 (times r^2)")
    region(f, ln, "#e53935")
    f.circle(A, r, color=RED, w=1.6); f.circle(B, r, color=RED, w=1.6)
    for p, s, d in ((A, "A", 180), (B, "B", 0), (C, "C", 90), (D, "D", 270)): f.dot(p); name(f, p, s, d)
    return f

@fig
def rect_three_triangles():
    f = Fig("rect_three_triangles"); k = 24
    w, h, t, r = 10, 5, 6, 2.5
    Pp, T, R, Q = P(0, 0), P(t * k, h * k), P(w * k, r * k), P(t * k, r * k)
    outline(f, [P(0, 0), P(w * k, 0), P(w * k, h * k), P(0, h * k)], color=INK, w=1.6)
    region(f, [P(0, 0), P(w * k, 0), P(w * k, h * k), P(0, h * k)], "#fff3c4")
    tA, tB, tC = [Pp, T, Q], [Pp, Q, R], [T, Q, R]
    f.poly(tA, fill="#9fa8da", color=INK); f.poly(tB, fill="#a5d6a7", color=INK); f.poly(tC, fill="#f8bbd0", color=INK)
    a_, b_, c_ = area(tA), area(tB), area(tC)
    close(2 * (a_ + c_) * (b_ + c_) / c_, w * k * h * k, 1e-6, "rectangle = 2(A + C)(B + C) / C")
    f.label(P(4.6 * k, 3.6 * k), "A", size=13, bold=True); f.label(P(7.4 * k, 2.05 * k), "B", size=13, bold=True)
    f.label(P(7.0 * k, 3.2 * k), "C", size=13, bold=True)
    for p, s, d in ((Pp, "P", 225), (T, "T", 90), (R, "R", 0), (Q, "Q", 225)): f.dot(p); name(f, p, s, d)
    return f

@fig
def lune_quarter():
    """Semicircle on AC with centre O, radius r; B on top. Semicircle on AB (outwards, centre D).
    Lune AEBF (outside the big circle) has the same area as triangle AOB."""
    f = Fig("lune_quarter"); r = 110; O = P(0, 0); A, C, B = P(-r, 0), P(r, 0), P(0, r)
    D = mid(A, B); rd = dist(A, B) / 2
    luneP = arcp(D, rd, dirto(D, B), dirto(D, A) + 360 if dirto(D, A) < dirto(D, B) else dirto(D, A), 300) + arcp(O, r, 180, 90, 300)
    tri = [A, O, B]
    close(area(luneP), area(tri), 0.002 * area(tri), "lune = triangle AOB")
    region(f, luneP, "#cfd8dc"); f.poly(tri, fill="#cfd8dc", color=INK)
    f.carc(O, r, 0, 180, color=INK, w=1.8); f.carc(D, rd, 45, 225, color=INK, w=1.8)
    f.seg(A, C, color=INK, w=1.8)
    E = along(D, 135, rd); F = along(O, 135, r)
    for p, s, d in ((A, "A", 250), (O, "O", 270), (C, "C", 300), (B, "B", 60), (D, "D", 0), (E, "E", 135), (F, "F", 315)): f.dot(p); name(f, p, s, d)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
