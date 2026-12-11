"""Figures for class 9 maths Ch 14, Math of Space: Surface Area and Volume. Solids are drawn in a simple
oblique view (circles seen as ellipses, hidden edges dashed). Each figure asserts what its labels claim:
the net of a cuboid adds up to 2(lw + wh + hl), the unrolled cylinder is 2 pi r wide, the cone's slant
side is root(h^2 + r^2) and its sector angle is 360 r / l, the painted-cube counts 8/36/54/27, the
water in a half-full cone cup has half the radius, the packing layers touch, and so on."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "14")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PI = math.pi
E = 0.3                                   # how much a circle is squashed when seen from the side
BLUE, RED, GREEN, ORANGE, PURPLE = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#8e24aa"
LBLUE, LRED, LGREEN, LORANGE, LPURPLE, LYELLOW = "#bbdefb", "#ffcdd2", "#c8e6c9", "#ffe0b2", "#e1bee7", "#fff59d"
WATER, WOOD, GREY = "#90caf9", "#d7ccc8", "#eceff1"

def close(a, b, tol, what):
    assert abs(a - b) <= tol, f"{what}: measured {a:.4f}, expected {b:.4f}"

def ell_pts(c, rx, ry, a1=0, a2=360, n=72):
    return [P(c[0] + rx * math.cos(math.radians(a1 + (a2 - a1) * i / n)),
              c[1] + ry * math.sin(math.radians(a1 + (a2 - a1) * i / n))) for i in range(n + 1)]

def pline(f, ps, color=INK, w=2.0, dash=None):
    for p, q in zip(ps, ps[1:]): f.seg(p, q, color=color, w=w, dash=dash)

def ellipse(f, c, R, color=INK, w=2.0, back=True):
    """A circle seen from the side: front half solid, back half dashed (or solid if back=False)."""
    pline(f, ell_pts(c, R, R * E, 180, 360), color=color, w=w)
    pline(f, ell_pts(c, R, R * E, 0, 180), color=color, w=1.2 if back else w, dash="4 3" if back else None)

def lab(f, p, s, color=INK, size=13, bold=True, anchor="middle"):
    f.label(P(p[0], p[1] - 5), s, size=size, bold=bold, color=color, anchor=anchor)

def dim_v(f, x, y0, y1, text, side=-1, color=GIVEN):
    f.seg(P(x, y0), P(x, y1), color=HELP, w=1.2)
    for y in (y0, y1): f.seg(P(x - 4, y), P(x + 4, y), color=HELP, w=1.2)
    lab(f, P(x + 8 * side, (y0 + y1) / 2), text, color=color, anchor="end" if side < 0 else "start")

def dim_h(f, x0, x1, y, text, color=GIVEN, below=True):
    f.seg(P(x0, y), P(x1, y), color=HELP, w=1.2)
    for x in (x0, x1): f.seg(P(x, y - 4), P(x, y + 4), color=HELP, w=1.2)
    lab(f, P((x0 + x1) / 2, y + (-14 if below else 14)), text, color=color)

def box(f, x0, y0, L, H, D, fill=WOOD, hidden=True):
    """Oblique cuboid: front face L x H at (x0, y0), depth D drawn up and to the right."""
    o = (D * 0.55, D * 0.4)
    A, B, C, Dd = P(x0, y0), P(x0 + L, y0), P(x0 + L, y0 + H), P(x0, y0 + H)
    f.poly([Dd, C, add(C, o), add(Dd, o)], fill=fill, color=INK)
    f.poly([B, add(B, o), add(C, o), C], fill=fill, color=INK)
    f.poly([A, B, C, Dd], fill=fill, color=INK)
    if hidden:
        Ao = add(A, o)
        for q in (add(B, o), add(Dd, o), A):
            f.seg(Ao, q, color=HELP, w=1.2, dash="4 3")
    return A, B, C, Dd, o

def cylinder(f, cx, y0, R, H, fill=LBLUE, top_fill=None):
    c0, c1 = P(cx, y0), P(cx, y0 + H)
    f.poly(ell_pts(c0, R, R * E, 180, 360) + ell_pts(c1, R, R * E, 0, 180), fill=fill, color=fill)
    f.poly(ell_pts(c1, R, R * E), fill=top_fill or fill, color=INK)
    f.seg(P(cx - R, y0), P(cx - R, y0 + H)); f.seg(P(cx + R, y0), P(cx + R, y0 + H))
    ellipse(f, c0, R)
    return c0, c1

def cone(f, cx, y0, R, H, fill=LORANGE):
    c0, apex = P(cx, y0), P(cx, y0 + H)
    f.poly([apex] + ell_pts(c0, R, R * E, 180, 360), fill=fill, color=fill)
    f.seg(P(cx - R, y0), apex); f.seg(P(cx + R, y0), apex)
    ellipse(f, c0, R)
    return c0, apex

def sphere(f, c, R, fill=LORANGE, equator=True):
    f.poly(ell_pts(c, R, R, 0, 360, 120), fill=fill, color=INK)
    if equator: ellipse(f, c, R, w=1.4)

# ---------- cuboids and cubes ----------

@fig
def cuboid():
    f = Fig("cuboid"); k = 30; l, w, h = 6, 3, 4
    A, B, C, Dd, o = box(f, 0, 0, l * k, h * k, w * k, fill=LORANGE)
    lab(f, P(l * k / 2, -16), "l (length)", color=GIVEN)
    lab(f, P(-10, h * k / 2), "h", color=GIVEN, anchor="end")
    lab(f, add(mul(add(B, add(B, o)), 0.5), (16, -4)), "w", color=GIVEN, anchor="start")
    close(dist(A, B) / k, l, 1e-9, "length"); close(dist(B, C) / k, h, 1e-9, "height")
    return f

@fig
def cuboid_net():
    """Cross-shaped net: a column of four faces l wide (l x w, l x h, l x w, l x h) with two w x h faces
    beside the l x h face. Asserts the six areas add up to 2(lw + wh + hl)."""
    f = Fig("cuboid_net"); k = 34; l, w, h = 4, 2, 1.5
    faces = []
    y = 0
    for name, ht, col in (("l × h", h, LORANGE), ("l × w", w, LBLUE), ("l × h", h, LORANGE), ("l × w", w, LBLUE)):
        faces.append(([P(0, y), P(l * k, y), P(l * k, y + ht * k), P(0, y + ht * k)], name, col)); y += ht * k
    yb = h * k + w * k                                  # the second l x h face has the two side faces
    faces.append(([P(-w * k, yb), P(0, yb), P(0, yb + h * k), P(-w * k, yb + h * k)], "w × h", LGREEN))
    faces.append(([P(l * k, yb), P((l + w) * k, yb), P((l + w) * k, yb + h * k), P(l * k, yb + h * k)], "w × h", LGREEN))
    total = 0
    for ps, name, col in faces:
        f.poly(ps, fill=col, color=INK)
        cx = sum(p[0] for p in ps) / 4; cy = sum(p[1] for p in ps) / 4
        lab(f, P(cx, cy), name, size=12)
        total += dist(ps[0], ps[1]) * dist(ps[1], ps[2]) / k ** 2
    close(total, 2 * (l * w + w * h + h * l), 1e-9, "net area = 2(lw + wh + hl)")
    lab(f, P(l * k / 2, -16), "l", color=GIVEN)
    return f

@fig
def card_stack():
    """A cuboid built from thin l x w layers, like a pack of cards."""
    f = Fig("card_stack"); k = 28; l, w, n, t = 6, 3, 10, 0.4
    o = (w * k * 0.55, w * k * 0.4)
    for i in range(n):
        y = i * t * k
        col = LBLUE if i % 2 == 0 else "#e3f2fd"
        A, B, C, Dd = P(0, y), P(l * k, y), P(l * k, y + t * k), P(0, y + t * k)
        f.poly([A, B, C, Dd], fill=col, color=INK)
        f.poly([B, add(B, o), add(C, o), C], fill=col, color=INK)
    top = n * t * k
    f.poly([P(0, top), P(l * k, top), add(P(l * k, top), o), add(P(0, top), o)], fill=LYELLOW, color=INK)
    lab(f, add(P(l * k / 2, top), mul(o, 0.5)), "base: area l × w", size=12)
    dim_v(f, -12, 0, top, "h", side=-1)
    lab(f, P(l * k / 2, -16), "each layer: l × w × (thickness)", size=12, bold=False)
    close(top / k, n * t, 1e-9, "stack height = layers x thickness")
    return f

@fig
def cube():
    f = Fig("cube"); k = 34; a = 4
    A, B, C, Dd, o = box(f, 0, 0, a * k, a * k, a * k, fill=LGREEN)
    lab(f, P(a * k / 2, -16), "a", color=GIVEN); lab(f, P(-10, a * k / 2), "a", color=GIVEN, anchor="end")
    lab(f, add(mul(add(B, add(B, o)), 0.5), (14, -4)), "a", color=GIVEN, anchor="start")
    return f

@fig
def painted_cube():
    """A 5 x 5 x 5 cube cut into unit cubes; each visible little square is coloured by how many painted
    faces its little cube has. Counting all 125 little cubes gives 8, 36, 54, 27."""
    f = Fig("painted_cube"); n, s = 5, 30
    def painted(x, y, z): return sum(1 for c in (x, y, z) if c in (0, n - 1))
    count = {0: 0, 1: 0, 2: 0, 3: 0}
    for x in range(n):
        for y in range(n):
            for z in range(n): count[painted(x, y, z)] += 1
    assert count == {3: 8, 2: 36, 1: 54, 0: 27}, count
    assert (8, 36, 54, 27) == (8, 12 * (n - 2), 6 * (n - 2) ** 2, (n - 2) ** 3)
    col = {3: "#ef5350", 2: "#ffb74d", 1: "#fff176"}
    ox, oy = 0.55 * s, 0.4 * s                       # one step of depth
    for i in range(n):                                # front face y = 0
        for j in range(n):
            p = P(i * s, j * s)
            f.poly([p, add(p, (s, 0)), add(p, (s, s)), add(p, (0, s))], fill=col[painted(i, 0, j)], color=INK)
    for i in range(n):                                # top face z = n - 1
        for d in range(n):
            p = P(i * s + d * ox, n * s + d * oy)
            f.poly([p, add(p, (s, 0)), add(p, (s + ox, oy)), add(p, (ox, oy))], fill=col[painted(i, d, n - 1)], color=INK)
    for d in range(n):                                # right face x = n - 1
        for j in range(n):
            p = P(n * s + d * ox, j * s + d * oy)
            f.poly([p, add(p, (ox, oy)), add(p, (ox, s + oy)), add(p, (0, s))], fill=col[painted(n - 1, d, j)], color=INK)
    lab(f, P(n * s / 2, -16), "5 cm (five 1 cm cubes)", color=GIVEN, size=12)
    ly = -44
    for k_, (c, t) in enumerate(((3, "3 faces"), (2, "2 faces"), (1, "1 face"))):
        x = k_ * 110 - 30
        f.poly([P(x, ly), P(x + 14, ly), P(x + 14, ly + 14), P(x, ly + 14)], fill=col[c], color=INK)
        lab(f, P(x + 18, ly + 12), t, size=11, bold=False, anchor="start")
    return f

@fig
def two_cubes():
    f = Fig("two_cubes"); k = 22; a = 5
    box(f, 0, 0, a * k, a * k, a * k, fill=LBLUE, hidden=False)
    A, B, C, Dd, o = box(f, a * k, 0, a * k, a * k, a * k, fill=LBLUE, hidden=False)
    lab(f, P(a * k, -16), "10 cm", color=GIVEN); lab(f, P(-10, a * k / 2), "5 cm", color=GIVEN, anchor="end")
    lab(f, add(mul(add(B, add(B, o)), 0.5), (12, -4)), "5 cm", color=GIVEN, anchor="start")
    close(dist(P(0, 0), B) / k, 2 * a, 1e-9, "joined length")
    return f

# ---------- cylinders ----------

@fig
def cylinders():
    f = Fig("cylinders"); R, H = 45, 120
    cylinder(f, 0, 0, R, H)
    dim_v(f, -R - 14, 0, H, "h"); f.seg(P(0, H), P(R, H), color=RED, w=1.6); lab(f, P(R / 2, H + 12), "r", color=RED)
    f.seg(P(0, 0), P(0, H), color=HELP, w=1.2, dash="5 4")
    lab(f, P(0, -34), "right circular cylinder", size=12, bold=False)
    # oblique: the top circle slides sideways
    cx, s = 170, 45
    c0, c1 = P(cx, 0), P(cx + s, H)
    f.poly(ell_pts(c0, R, R * E, 180, 360) + ell_pts(c1, R, R * E, 0, 180), fill=LPURPLE, color=LPURPLE)
    f.poly(ell_pts(c1, R, R * E), fill=LPURPLE, color=INK)
    f.seg(P(cx - R, 0), P(cx + s - R, H)); f.seg(P(cx + R, 0), P(cx + s + R, H)); ellipse(f, c0, R)
    f.seg(c0, c1, color=HELP, w=1.2, dash="5 4")
    lab(f, P(cx + s / 2, -34), "oblique circular cylinder", size=12, bold=False)
    return f

@fig
def cylinder_net():
    """Cut a cylinder down a straight line and unroll it: a rectangle 2 pi r wide and h tall."""
    f = Fig("cylinder_net"); k = 20; r, h = 1.5, 5
    R, H = r * k, h * k
    cylinder(f, 0, 0, R, H)
    f.seg(P(0, -R * E), P(0, H - R * E), color=RED, w=1.6, dash="5 3")
    dim_v(f, -R - 12, 0, H, "h"); f.seg(P(0, H), P(R, H), color=INK, w=1.4); lab(f, P(R / 2, H + R * E + 10), "r")
    x0 = 3 * R + 10; W = 2 * PI * R
    f.poly([P(x0, 0), P(x0 + W, 0), P(x0 + W, H), P(x0, H)], fill=LBLUE, color=INK)
    close(W / k, 2 * PI * r, 1e-9, "rectangle width = circumference")
    dim_h(f, x0, x0 + W, -14, "2πr (the circumference)")
    dim_v(f, x0 + W + 12, 0, H, "h", side=1)
    lab(f, P(x0 + W / 2, H / 2), "area = 2πr × h", size=13)
    f.seg(P(R + 12, H / 2), P(x0 - 12, H / 2), color=HELP, w=1.4)
    f.arrows(P(x0 - 18, H / 2), 0, color=HELP)
    lab(f, P((R + x0) / 2, H / 2 + 14), "unroll", size=11, bold=False)
    return f

@fig
def cross_sections():
    """A slice parallel to the base is a circle; a slice through the axis is a 2r by h rectangle."""
    f = Fig("cross_sections"); R, H = 40, 110
    cylinder(f, 0, 0, R, H, fill=GREY)
    m = P(0, H / 2)
    f.poly(ell_pts(m, R, R * E), fill=LORANGE, color=RED)
    f.circle(P(110, H / 2), R, color=RED, w=2)
    lab(f, P(110, H / 2), "circle", size=12, bold=False)
    lab(f, P(55, -30), "slice parallel to the base", size=12, bold=False)
    cx = 270
    c0, c1 = cylinder(f, cx, 0, R, H, fill=GREY)
    a1, a2 = 160, 340
    p1 = add(c0, (R * math.cos(d2r(a1)), R * E * math.sin(d2r(a1)))); p2 = add(c0, (R * math.cos(d2r(a2)), R * E * math.sin(d2r(a2))))
    q1, q2 = add(p1, (0, H)), add(p2, (0, H))
    f.poly([p1, p2, q2, q1], fill=LGREEN, color=GREEN)
    x1 = cx + 70
    f.poly([P(x1, 0), P(x1 + 2 * R, 0), P(x1 + 2 * R, H), P(x1, H)], fill=LGREEN, color=GREEN)
    lab(f, P(x1 + R, -14), "2r", color=GIVEN); lab(f, P(x1 + 2 * R + 8, H / 2), "h", color=GIVEN, anchor="start")
    lab(f, P(cx + 55, -30), "slice through the axis", size=12, bold=False)
    return f

@fig
def cube_cylinder():
    """Top view: the largest circle in a square of side r has diameter r."""
    f = Fig("cube_cylinder"); a = 140
    f.poly([P(0, 0), P(a, 0), P(a, a), P(0, a)], fill=LGREEN, color=INK)
    f.poly(ell_pts(P(a / 2, a / 2), a / 2, a / 2, 0, 360, 120), fill=LBLUE, color=BLUE)
    for t in (0, 90, 180, 270):
        p = along(P(a / 2, a / 2), t, a / 2)
        assert min(p[0], p[1], a - p[0], a - p[1]) < 1e-9, "circle touches every side"
    f.seg(P(a / 2, a / 2), P(a, a / 2), color=RED, w=1.6); lab(f, P(3 * a / 4, a / 2 + 12), "r/2", color=RED)
    dim_h(f, 0, a, -14, "r"); lab(f, P(a / 2, a + 14), "seen from above", size=11, bold=False)
    return f

@fig
def crow_glass():
    """Glass of radius 4 cm and height 25 cm; water at 16 cm must rise to 20 cm."""
    f = Fig("crow_glass"); k = 8; r, H, w0, w1 = 4, 25, 16, 20
    R = r * k
    c0 = P(0, 0)
    f.poly(ell_pts(c0, R, R * E, 180, 360) + ell_pts(P(0, w0 * k), R, R * E, 0, 180), fill=WATER, color=WATER)
    f.poly(ell_pts(P(0, w0 * k), R, R * E), fill="#64b5f6", color=BLUE)
    f.seg(P(-R, 0), P(-R, H * k)); f.seg(P(R, 0), P(R, H * k)); ellipse(f, c0, R)
    pline(f, ell_pts(P(0, H * k), R, R * E), color=INK, w=1.6)
    pline(f, ell_pts(P(0, w1 * k), R, R * E, 180, 360), color=RED, w=1.6)
    pline(f, ell_pts(P(0, w1 * k), R, R * E, 0, 180), color=RED, w=1.2)
    for x in (-18, 0, 18): f.circle(P(x, 8), 8, color=INK, w=1.2)
    dim_v(f, -R - 14, 0, w0 * k, "16 cm"); dim_v(f, R + 14, 0, w1 * k, "20 cm", side=1, color=RED)
    dim_v(f, R + 62, 0, H * k, "25 cm", side=1)
    f.seg(P(0, H * k), P(R, H * k), color=INK, w=1.4); lab(f, P(R / 2, H * k + R * E + 12), "4 cm")
    return f

# ---------- cones ----------

@fig
def cone_parts():
    """Cone of radius 5 and height 12 made by turning a right triangle about its leg; slant side 13."""
    f = Fig("cone_parts"); k = 11; r, h = 5, 12
    c0, apex = cone(f, 0, 0, r * k, h * k)
    rim = P(r * k, 0)
    f.poly([c0, rim, apex], fill="#ffcc80", color=INK)
    f.right(c0, 0, s=9)
    close(dist(apex, rim) / k, math.sqrt(r * r + h * h), 1e-9, "slant side = root(h^2 + r^2)")
    close(dist(apex, rim) / k, 13, 1e-9, "slant side = 13")
    lab(f, P(-8, h * k / 2), "h", color=GIVEN, anchor="end"); lab(f, P(r * k / 2, -14), "r", color=GIVEN)
    lab(f, add(mul(add(apex, rim), 0.5), (12, 6)), "l", color=GIVEN, anchor="start")
    lab(f, P(0, -42), "l² = h² + r²", size=13)
    # the turning arrow round the axis
    pline(f, ell_pts(P(0, h * k * 0.82), 22, 7, 200, 520, 40), color=PURPLE, w=1.6)
    return f

@fig
def cone_net():
    """A cone of radius 3 and slant height 5 opens into a sector of radius 5 and angle 360 x 3/5 = 216."""
    f = Fig("cone_net"); k = 26; r, l = 3, 5
    theta = 360 * r / l
    assert abs(theta - 216) < 1e-9
    O = P(0, 0); a0 = 90 - theta / 2
    arc = [along(O, a0 + theta * i / 120, l * k) for i in range(121)]
    f.poly([O] + arc, fill=LORANGE, color=INK)
    arc_len = sum(dist(arc[i], arc[i + 1]) for i in range(120)) / k
    close(arc_len, 2 * PI * r, 0.01, "sector arc = base circumference")
    f.angle(O, a0, a0 + theta, "θ", expect=216, r=20)
    f.seg(O, arc[0], color=INK, w=2); lab(f, add(mul(add(O, arc[0]), 0.5), (14, -8)), "l", color=GIVEN)
    lab(f, along(O, 90, l * k + 16), "arc = 2πr", color=RED)
    C = P(l * k + r * k + 40, -l * k * 0.35)
    f.poly(ell_pts(C, r * k, r * k, 0, 360, 120), fill=LYELLOW, color=INK)
    f.seg(C, along(C, 0, r * k), color=INK, w=1.4); lab(f, along(C, 0, r * k / 2 + 0.01), "r", color=GIVEN)
    lab(f, add(C, (0, -r * k - 16)), "base", size=12, bold=False)
    return f

@fig
def cone_slices():
    """The unrolled curved surface cut into thin slices, each almost a triangle of height l."""
    f = Fig("cone_slices"); k = 26; l = 5; theta = 216; n = 14
    O = P(0, 0); a0 = 90 - theta / 2
    pts = [along(O, a0 + theta * i / n, l * k) for i in range(n + 1)]
    for i in range(n):
        f.poly([O, pts[i], pts[i + 1]], fill=LORANGE if i % 2 == 0 else LYELLOW, color=INK)
    for i, s in ((0, "b₁"), (1, "b₂"), (2, "b₃")):
        lab(f, along(O, a0 + theta * (i + 0.5) / n, l * k + 14), s, color=RED, size=12)
    m = mul(add(pts[0], pts[1]), 0.5)
    f.seg(O, m, color=BLUE, w=1.6, dash="4 3"); lab(f, add(mul(m, 0.5), (14, 0)), "l", color=BLUE)
    lab(f, P(0, -l * k - 20), "CSA ≈ ½b₁l + ½b₂l + … = ½ × (2πr) × l", size=12)
    return f

@fig
def cone_cylinder():
    """A cone and a cylinder with the same base and height: three cones of salt fill the cylinder."""
    f = Fig("cone_cylinder"); R, H = 45, 110
    cylinder(f, 0, 0, R, H, fill="#e3f2fd")
    c0, apex = P(0, 0), P(0, H)
    f.poly([apex] + ell_pts(c0, R, R * E, 180, 360), fill=LORANGE, color=LORANGE)
    f.seg(P(-R, 0), apex); f.seg(P(R, 0), apex); ellipse(f, c0, R)
    dim_v(f, -R - 14, 0, H, "h"); f.seg(c0, P(R, 0), color=RED, w=1.6); lab(f, P(R / 2, -16), "r", color=RED)
    lab(f, P(R + 14, H * 0.55), "cone = ⅓ of the cylinder", size=12, anchor="start")
    lab(f, P(R + 14, H * 0.35), "V = ⅓πr²h", size=12, anchor="start")
    return f

@fig
def cone_half_cup():
    """A cone-shaped cup (point down) filled to half its depth: the water surface has half the radius."""
    f = Fig("cone_half_cup"); R, H = 70, 150
    apex = P(0, 0); top = P(0, H)
    f.poly([apex] + ell_pts(top, R, R * E, 180, 360), fill="#fff", color="#fff")
    wr = R * (H / 2) / H
    q = on_y(apex, dirto(apex, P(R, H)), H / 2)
    close(q[0], R / 2, 1e-9, "water radius = half the cup radius")
    f.poly([apex] + ell_pts(P(0, H / 2), wr, wr * E, 180, 360), fill=WATER, color=WATER)
    f.poly(ell_pts(P(0, H / 2), wr, wr * E), fill="#64b5f6", color=BLUE)
    f.seg(apex, P(-R, H)); f.seg(apex, P(R, H)); pline(f, ell_pts(top, R, R * E), color=INK)
    dim_v(f, R + 18, 0, H, "h", side=1); dim_v(f, -R / 2 - 18, 0, H / 2, "h/2")
    f.seg(top, P(R, H), color=RED, w=1.4); lab(f, P(R / 2, H + 12), "r", color=RED)
    f.seg(P(0, H / 2), P(wr, H / 2), color=RED, w=1.4); lab(f, P(wr / 2 + 6, H / 2 + 12), "r/2", color=RED, size=11)
    return f

# ---------- pyramids ----------

@fig
def pyramids():
    f = Fig("pyramids"); s = 110; d = 0.55 * s * 0.6, 0.4 * s * 0.6
    A, B = P(0, 0), P(s, 0); C, D = add(B, d), add(A, d)
    centre = mul(add(A, C), 0.5); apex = add(centre, (0, 130))
    f.poly([A, B, apex], fill=LORANGE, color=INK); f.poly([B, C, apex], fill="#ffcc80", color=INK)
    for p, q in ((A, D), (D, C), (D, apex)): f.seg(p, q, color=HELP, w=1.2, dash="4 3")
    f.seg(centre, apex, color=BLUE, w=1.4, dash="5 3"); lab(f, add(centre, (-6, 50)), "height", color=BLUE, size=11, anchor="end")
    lab(f, P(s / 2 + 15, -30), "square base", size=12, bold=False)
    # triangular pyramid
    x = 220; T1, T2, T3 = P(x, 0), P(x + 120, 0), P(x + 75, 45)
    G = mul(add(add(T1, T2), T3), 1 / 3); ap = add(G, (0, 120))
    f.poly([T1, T2, ap], fill=LGREEN, color=INK); f.poly([T2, T3, ap], fill="#a5d6a7", color=INK)
    for p, q in ((T1, T3), (T3, ap)): f.seg(p, q, color=HELP, w=1.2, dash="4 3")
    f.seg(G, ap, color=BLUE, w=1.4, dash="5 3")
    lab(f, P(x + 65, -30), "triangular base", size=12, bold=False)
    return f

@fig
def pyramid_in_cylinder():
    """Seen from above: a square with its corners on a circle of radius r has side r root 2, area 2r^2."""
    f = Fig("pyramid_in_cylinder"); r = 80; O = P(0, 0)
    f.poly(ell_pts(O, r, r, 0, 360, 120), fill=LBLUE, color=BLUE)
    sq = [along(O, 45 + 90 * i, r) for i in range(4)]
    f.poly(sq, fill=LORANGE, color=INK)
    close(dist(sq[0], sq[1]), r * math.sqrt(2), 1e-9, "square side = r root 2")
    close(dist(sq[0], sq[1]) ** 2, 2 * r * r, 1e-6, "square area = 2 r^2")
    f.seg(O, sq[0], color=RED, w=1.6); lab(f, add(mul(sq[0], 0.5), (-10, 10)), "r", color=RED)
    f.seg(sq[0], sq[2], color=HELP, w=1.2, dash="4 3"); f.dot(O)
    lab(f, add(mul(add(sq[0], sq[3]), 0.5), (-8, 0)), "r√2", color=GIVEN, anchor="end")
    lab(f, P(0, -r - 18), "seen from above", size=11, bold=False)
    return f

# ---------- spheres ----------

@fig
def sphere_cylinder():
    """Archimedes: a sphere of radius r fits exactly in a cylinder of radius r and height 2r."""
    f = Fig("sphere_cylinder"); R = 60
    c0, c1 = P(0, 0), P(0, 2 * R)
    f.poly(ell_pts(c0, R, R * E, 180, 360) + ell_pts(c1, R, R * E, 0, 180), fill="#e0f7fa", color="#e0f7fa")
    sphere(f, P(0, R), R)
    f.seg(P(-R, 0), P(-R, 2 * R)); f.seg(P(R, 0), P(R, 2 * R)); ellipse(f, c0, R)
    pline(f, ell_pts(c1, R, R * E), color=INK, w=2)
    close(dist(P(0, R), P(R, R)), R, 1e-9, "sphere touches the side"); close(2 * R, dist(c0, c1), 1e-9, "height = 2r")
    dim_v(f, R + 16, 0, 2 * R, "2r", side=1)
    f.seg(P(0, R), P(R, R), color=RED, w=1.6); lab(f, P(R / 2, R + 12), "r", color=RED); f.dot(P(0, R))
    return f

@fig
def sphere_cones():
    """Cut the surface into tiny pieces and join each to the centre: thin cones of height r."""
    f = Fig("sphere_cones"); R = 90; O = P(0, 0); n = 24
    f.poly(ell_pts(O, R, R, 0, 360, 120), fill="#fff8e1", color=INK)
    pts = [along(O, 360 * i / n, R) for i in range(n)]
    for i in range(0, n, 2):
        f.poly([O, pts[i], pts[(i + 1) % n]], fill=LORANGE, color=ORANGE)
    for p in pts: f.seg(O, p, color=HELP, w=0.8)
    f.seg(O, along(O, 360 * 2.5 / n, R), color=BLUE, w=1.8)
    lab(f, add(along(O, 360 * 2.5 / n, R / 2), (6, 12)), "r", color=BLUE)
    f.dot(O)
    lab(f, P(0, -R - 18), "each thin cone: volume ≈ ⅓ × (its base) × r", size=12)
    return f

@fig
def hemispheres():
    f = Fig("hemispheres"); R = 60
    c = P(0, 0)                                           # bowl: curved side down
    f.poly(ell_pts(c, R, R, 180, 360, 60), fill=LPURPLE, color=INK)
    f.poly(ell_pts(c, R, R * E), fill="#f3e5f5", color=INK)
    f.seg(c, P(R, 0), color=RED, w=1.6); lab(f, P(R / 2, 12), "r", color=RED); f.dot(c)
    lab(f, P(0, -R - 18), "a bowl", size=12, bold=False)
    c2 = P(180, -R)                                       # dome: curved side up
    f.poly(ell_pts(c2, R, R, 0, 180, 60), fill=LGREEN, color=INK); ellipse(f, c2, R)
    f.seg(c2, add(c2, (R, 0)), color=RED, w=1.6); lab(f, add(c2, (R / 2, -14)), "r", color=RED); f.dot(c2)
    lab(f, add(c2, (0, -38)), "a dome", size=12, bold=False)
    return f

@fig
def string_round_earth():
    """A string 1 m longer than the equator stands h = 1/(2 pi) m off the ground all round."""
    f = Fig("string_round_earth"); R, g = 100, 16
    O = P(0, 0)
    f.poly(ell_pts(O, R, R, 0, 360, 120), fill=LGREEN, color=GREEN)
    f.circle(O, R + g, color=RED, w=2, dash="6 4")
    close(2 * PI * (R + g) - 2 * PI * R, 2 * PI * g, 1e-9, "extra length = 2 pi h")
    f.seg(O, P(R, 0), color=INK, w=1.4); lab(f, P(R / 2, 12), "R"); f.dot(O)
    f.seg(P(R, 0), P(R + g, 0), color=RED, w=2); lab(f, P(R + g + 6, 0), "h", color=RED, anchor="start")
    lab(f, P(0, -R - g - 20), "(gap drawn much bigger than it really is)", size=11, bold=False)
    return f

# ---------- packing balls in a box (seen from above) ----------

@fig
def packing():
    """Three ways to stack balls of diameter d, seen from above. A: straight rows and columns, layers
    straight on top. B: the next layer sits in the dips of a square layer. C: rows staggered so each ball
    touches six in its layer. Asserts that touching balls are exactly d apart."""
    f = Fig("packing"); d = 26; r = d / 2
    lower = [P(i * d, j * d) for i in range(4) for j in range(4)]
    for p in lower: f.circle(p, r, color=BLUE, w=1.6)
    lab(f, P(1.5 * d, -r - 18), "A: straight on top", size=12)
    x0 = 150
    lower = [P(x0 + i * d, j * d) for i in range(4) for j in range(4)]
    upper = [P(x0 + (i + 0.5) * d, (j + 0.5) * d) for i in range(3) for j in range(3)]
    for p in lower: f.circle(p, r, color=BLUE, w=1.2)
    for p in upper: f.poly(ell_pts(p, r, r, 0, 360, 40), fill="#ffcc80", color=ORANGE)
    hd = dist(upper[0], lower[0])                       # sideways distance to each ball below
    close(hd, d / math.sqrt(2), 1e-9, "upper ball sits over a dip")
    rise = math.sqrt(d * d - hd * hd)                   # how far up the next layer sits
    close(rise, d / math.sqrt(2), 1e-9, "layer spacing in B = d / root 2")
    lab(f, P(x0 + 1.5 * d, -r - 18), "B: next layer in the dips", size=12)
    x1 = 300; row = d * math.sqrt(3) / 2
    hexs = [P(x1 + i * d + (0.5 * d if j % 2 else 0), j * row) for j in range(4) for i in range(4)]
    for p in hexs: f.circle(p, r, color=GREEN, w=1.6)
    close(dist(hexs[0], hexs[4]), d, 1e-9, "staggered rows touch")
    lab(f, P(x1 + 1.75 * d, -r - 18), "C: staggered rows", size=12)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
