"""Figures for class 5 maths Ch 7, Shapes and Patterns. Weaves are simulated row by row from their
over/under rules; tessellation pictures assert that the angles at each point add to a full turn (or
show the gap or overlap); rhombus-piece shapes are built from the actual right-triangle pieces and
their outlines' areas are checked against the pieces; tangram pieces are checked to tile the square;
the circle design follows the joining rule; cube frames count the small cubes they remove."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class8_math_11 import draw_iso

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8"
R3 = math.sqrt(3)

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def area(ps):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(ps, ps[1:] + ps[:1]))) / 2

def regular(c, n, side, a0=0):
    r = side / (2 * math.sin(math.pi / n))
    return [along(c, a0 + 360 * k / n, r) for k in range(n)]

# ---------------------------------------------------------------- weaving
def weave_rows(rules, rows, cols):
    """rules: list of (start, repeat) strings of 'O'/'U' for each row in turn; returns grid of bools (True = over)."""
    g = []
    for r in range(rows):
        start, rep = rules[r % len(rules)]
        seq = start + rep * cols
        g.append([seq[c] == "O" for c in range(cols)])
    return g

def draw_weave(f, g, x0=0, s=16, col_over=ORANGE, col_under=BLUE):
    for r, row in enumerate(g):
        for c, over in enumerate(row):
            box(f, x0 + c * s, -r * s, s, s, fill=col_over if over else col_under)

@fig
def weave_plain():
    f = Fig("weave_plain")
    g = weave_rows([("", "UO"), ("", "OU")], 8, 10)
    assert all(g[r][c] == ((r + c) % 2 == 1) for r in range(8) for c in range(10))
    draw_weave(f, g)
    f.label(P(80, 24), "row 1: under, over, …   row 2: over, under, …", size=12, bold=True)
    f.label(P(80, -8 * 16 - 10), "orange = the across strip is on top; blue = the paper shows", size=11, color=HELP)
    return f

@fig
def weave_two_one():
    f = Fig("weave_two_one")
    g = weave_rows([("", "OOU"), ("", "UUO")], 8, 12)
    assert g[0][:6] == [True, True, False, True, True, False] and g[1][:3] == [False, False, True]
    draw_weave(f, g)
    f.label(P(96, 24), "row 1: 2 over, 1 under   row 2: 2 under, 1 over", size=12, bold=True)
    return f

@fig
def weave_rule():
    f = Fig("weave_rule")
    g = weave_rows([("", "OOU"), ("U", "OOOUUU"), ("", "UUO"), ("O", "UUUOOO")], 8, 12)
    assert g[1][:7] == [False, True, True, True, False, False, False]
    draw_weave(f, g)
    f.label(P(96, 24), "rows 1–4 by the rules, then repeated", size=12, bold=True)
    return f

# ---------------------------------------------------------------- tessellations around a point
def around(f, c, n, k, fill, side=60):
    """k regular n-gons around point c. Returns the angle left over (in degrees)."""
    ang = 180 * (n - 2) / n
    for i in range(k):
        a0 = i * ang
        # polygon with a vertex at c, edges along a0 and a0 + ang
        pts = [c]; p = c; d = a0
        for _ in range(n - 1):
            p = along(p, d, side); pts.append(p); d += 180 - ang
        f.poly(pts, fill=fill)
    return 360 - k * ang

@fig
def tess_point():
    f = Fig("tess_point")
    items = [(3, 6, PURPLE, "6 triangles"), (4, 4, GREEN, "4 squares"), (6, 3, BLUE, "3 hexagons"), (5, 3, YELLOW, "3 pentagons: gap"), (8, 2, ORANGE, "2 octagons: gap")]
    x = 0
    for n, k, col, name in items:
        left = around(f, P(x, 0), n, k, col, side=40 if n < 6 else 30)
        f.label(P(x, -90), name, size=12, bold=True, color=ANS if abs(left) < 1e-9 else ASK)
        f.label(P(x, -106), "fits exactly" if abs(left) < 1e-9 else "a gap is left", size=11, color=HELP)
        if n in (3, 4, 6): assert abs(left) < 1e-9
        else: assert left > 0 and left < 180 * (n - 2) / n
        x += 170
    return f

@fig
def tri_hex_pattern():
    s = 30
    # triangles fill the rest: draw background triangles first is simpler: overlay a triangle lattice
    f = Fig("tri_hex_pattern")
    tris = []
    for i in range(-2, 9):
        for j in range(-1, 5):
            x = i * s + (j % 2) * s / 2; y = j * s * R3 / 2
            tris.append([P(x, y), P(x + s, y), P(x + s / 2, y + s * R3 / 2)])
            tris.append([P(x + s / 2, y + s * R3 / 2), P(x + s, y), P(x + 3 * s / 2, y + s * R3 / 2)])
    for t in tris:
        f.poly(t, fill=YELLOW)
    for i in range(-1, 5):
        for j in range(0, 3):
            cx = i * 2 * s + (j % 2) * s + s; cy = j * s * R3
            f.poly(regular(P(cx, cy), 6, s, 0), fill=PURPLE)
    f.label(P(120, -50), "hexagons and triangles: at every corner 2 hexagons + 2 triangles = full turn", size=12, bold=True)
    assert abs(2 * 120 + 2 * 60 - 360) < 1e-9
    return f

@fig
def oct_square():
    f = Fig("oct_square")
    s = 26
    a = s / math.sqrt(2)
    step = s + 2 * a
    for i in range(4):
        for j in range(3):
            c = P(i * step, j * step)
            f.poly(regular(c, 8, s, 22.5), fill=GREEN)
    for i in range(3):
        for j in range(2):
            c = P(i * step + step / 2, j * step + step / 2)
            f.poly(regular(c, 4, s, 0), fill=BLUE)
    assert abs(135 + 135 + 90 - 360) < 1e-9
    f.label(P(1.5 * step, -55), "at every corner: octagon + octagon + square = 3/8 + 3/8 + 1/4 = 1 full turn", size=12, bold=True)
    return f

@fig
def sq_tri():
    f = Fig("sq_tri")
    s = 34
    # elongated triangular tiling: rows of squares alternating with rows of triangles
    y = 0
    for row in range(4):
        if row % 2 == 0:
            for i in range(7): box(f, i * s, y, s, s, fill=PINK)
            y += s
        else:
            for i in range(7):
                f.poly([P(i * s, y), P(i * s + s, y), P(i * s + s / 2, y + s * R3 / 2)], fill=ORANGE)
                if i < 6: f.poly([P(i * s + s / 2, y + s * R3 / 2), P(i * s + s, y), P(i * s + 3 * s / 2, y + s * R3 / 2)], fill=YELLOW)
            y += s * R3 / 2
    assert abs(3 * 60 + 2 * 90 - 360) < 1e-9
    f.label(P(3.5 * s, -18), "every corner: 3 triangles + 2 squares", size=12, bold=True)
    return f

# ---------------------------------------------------------------- rhombus pieces (rhombus made of two equilateral triangles)
U = 40          # short leg of a piece
def piece(o, a_long, flip=1):
    """Right triangle: right angle at o, long leg (sqrt3 U) along direction a_long, short leg (U)
    turned 90 degrees (flip=+1 anticlockwise, -1 clockwise)."""
    return [o, along(o, a_long, R3 * U), along(o, a_long + 90 * flip, U)]

PIECE_AREA = R3 * U * U / 2

def outline_check(name, pieces, outline, sides):
    tot = sum(area(p) for p in pieces)
    assert abs(tot - len(pieces) * PIECE_AREA) < 1e-6
    assert abs(area(outline) - tot) < 1e-6, (name, area(outline), tot)
    assert len(outline) == sides, (name, len(outline))

def draw_pieces(f, pieces, dx=0, dy=0):
    cols = [BLUE, GREEN, YELLOW, PINK]
    for k, p in enumerate(pieces):
        f.poly([add(q, (dx, dy)) for q in p], fill=cols[k % 4])

@fig
def rhombus():
    f = Fig("rhombus")
    o = P(0, 0)
    ps = [piece(o, 90, 1), piece(o, 90, -1), piece(o, 270, 1), piece(o, 270, -1)]
    draw_pieces(f, ps)
    out = [P(0, R3 * U), P(-U, 0), P(0, -R3 * U), P(U, 0)]
    outline_check("rhombus", ps, out, 4)
    f.label(P(110, 0), "a rhombus made of two equilateral triangles,", anchor="start", size=12)
    f.label(P(110, -18), "cut along both diagonals into 4 equal right triangles", anchor="start", size=12)
    return f

SHAPES2 = {}
@fig
def two_pieces():
    f = Fig("two_pieces")
    # equilateral: mirror along long leg
    A = [piece(P(0, 0), 90, 1), piece(P(0, 0), 90, -1)]
    outA = [P(-U, 0), P(U, 0), P(0, R3 * U)]
    # wide isosceles: mirror along short leg
    B = [piece(P(0, 0), 0, 1), piece(P(0, 0), 180, -1)]
    outB = [P(-R3 * U, 0), P(R3 * U, 0), P(0, U)]
    # rectangle: two pieces along the hypotenuse
    C = [[P(0, 0), P(R3 * U, 0), P(0, U)], [P(R3 * U, U), P(0, U), P(R3 * U, 0)]]
    outC = [P(0, 0), P(R3 * U, 0), P(R3 * U, U), P(0, U)]
    # kite: mirror along the hypotenuse
    k1 = [P(0, 0), P(R3 * U, 0), P(0, U)]
    hx, hy = R3 * U, U
    # reflect (0,0) across the line through (R3U,0),(0,U)
    L = math.hypot(hx, hy); nx, ny = hy / L, hx / L     # unit normal
    d = (0 - R3 * U) * nx + (0 - 0) * ny
    mirror = P(0 - 2 * d * nx, 0 - 2 * d * ny)
    D = [k1, [mirror, P(R3 * U, 0), P(0, U)]]
    outD = [P(0, 0), P(R3 * U, 0), mirror, P(0, U)]
    # parallelogram: half-turn along the long leg
    E = [[P(0, 0), P(R3 * U, 0), P(0, U)], [P(R3 * U, 0), P(R3 * U, -U), P(0, 0)]]
    outE = [P(0, 0), P(R3 * U, -U), P(R3 * U, 0), P(0, U)]
    # parallelogram along the hypotenuse? (equal to rectangle) — use short-leg half turn instead
    Fp = [[P(0, 0), P(R3 * U, 0), P(0, U)], [P(0, U), P(-R3 * U, U), P(0, 0)]]
    outF = [P(-R3 * U, U), P(0, 0), P(R3 * U, 0), P(0, U)]
    items = [(A, outA, 3, "equilateral triangle"), (B, outB, 3, "isosceles triangle"), (C, outC, 4, "rectangle"),
             (D, outD, 4, "kite"), (E, outE, 4, "parallelogram"), (Fp, outF, 4, "parallelogram")]
    x = 0
    for ps, out, n, name in items:
        outline_check(name, ps, out, n)
        xs = [q[0] for p in ps for q in p]
        dx = x - min(xs)
        draw_pieces(f, ps, dx=dx)
        f.label(P(dx + (min(xs) + max(xs)) / 2, -60), name, size=11, bold=True)
        x = dx + max(xs) + 40
    # side lengths: equilateral 2U all round; isosceles 2U, 2U, 2*sqrt3*U
    assert abs(math.dist(outA[0], outA[2]) - 2 * U) < 1e-9 and abs(math.dist(outB[0], outB[2]) - 2 * U) < 1e-9
    return f

@fig
def three_pieces():
    f = Fig("three_pieces")
    # (a) a bigger right triangle (legs sqrt3*U and 3U) from 3 pieces
    A = [P(0, 0), P(3 * U, 0), P(0, R3 * U)]
    D = P(U, 0)
    # piece 1: A, D, C ; pieces 2, 3: split triangle C D B by the perpendicular from D to CB
    C, B = A[2], A[1]
    t = ((D[0] - C[0]) * (B[0] - C[0]) + (D[1] - C[1]) * (B[1] - C[1])) / math.dist(C, B) ** 2
    Fo = P(C[0] + t * (B[0] - C[0]), C[1] + t * (B[1] - C[1]))
    pa = [[A[0], D, C], [D, Fo, C], [D, B, Fo]]
    outline_check("big triangle", pa, A, 3)
    for p in pa:
        s = sorted(math.dist(p[i], p[(i + 1) % 3]) for i in range(3))
        assert abs(s[0] - U) < 1e-6 and abs(s[1] - R3 * U) < 1e-6 and abs(s[2] - 2 * U) < 1e-6
    draw_pieces(f, pa)
    f.label(P(1.5 * U, -18), "(a) 3 sides", size=12, bold=True)
    # (b) right trapezium: rectangle + one piece on top
    x0 = 4 * U
    pb = [[P(0, 0), P(R3 * U, 0), P(0, U)], [P(R3 * U, U), P(0, U), P(R3 * U, 0)], [P(R3 * U, U), P(0, U), P(R3 * U, 2 * U)]]
    outb = [P(0, 0), P(R3 * U, 0), P(R3 * U, 2 * U), P(0, U)]
    outline_check("trapezium", pb, outb, 4)
    draw_pieces(f, pb, dx=x0)
    f.label(P(x0 + R3 * U / 2, -18), "(b) 4 sides", size=12, bold=True)
    # (c) pentagon: rectangle + a piece standing on the top-left
    x1 = x0 + 3 * U
    pc = [[P(0, 0), P(R3 * U, 0), P(0, U)], [P(R3 * U, U), P(0, U), P(R3 * U, 0)], [P(0, U), P(U, U), P(0, U + R3 * U)]]
    outc = [P(0, 0), P(R3 * U, 0), P(R3 * U, U), P(U, U), P(0, U + R3 * U)]
    outline_check("pentagon", pc, outc, 5)
    draw_pieces(f, pc, dx=x1)
    f.label(P(x1 + R3 * U / 2, -18), "(c) 5 sides", size=12, bold=True)
    return f

@fig
def four_pieces():
    f = Fig("four_pieces")
    # rectangle 2U x sqrt3 U
    r1 = [[P(0, 0), P(R3 * U, 0), P(0, U)], [P(R3 * U, U), P(0, U), P(R3 * U, 0)]]
    r2 = [[(q[0], q[1] + U) for q in p] for p in r1]
    rect = r1 + r2
    outline_check("rectangle", rect, [P(0, 0), P(R3 * U, 0), P(R3 * U, 2 * U), P(0, 2 * U)], 4)
    draw_pieces(f, rect); f.label(P(R3 * U / 2, -18), "rectangle", size=12, bold=True)
    # triangle: the 3-piece triangle doubled is not it; use midpoint split of a right triangle legs 2U, 2sqrt3U
    x0 = 3 * U
    T = [P(0, 0), P(2 * R3 * U, 0), P(0, 2 * U)]
    M1, M2, M3 = mul(add(T[0], T[1]), .5), mul(add(T[1], T[2]), .5), mul(add(T[0], T[2]), .5)
    tp = [[T[0], M1, M3], [M1, T[1], M2], [M3, M2, T[2]], [M1, M2, M3]]
    outline_check("triangle", tp, T, 3)
    draw_pieces(f, tp, dx=x0); f.label(P(x0 + R3 * U, -18), "triangle", size=12, bold=True)
    # pentagon: kite + rectangle
    x1 = x0 + 4 * U
    hx = R3 * U; L = math.hypot(hx, U); nx, ny = U / L, hx / L
    d = (0 - hx) * nx
    mirror = P(-2 * d * nx, -2 * d * ny)
    kite = [[P(0, 0), P(hx, 0), P(0, U)], [mirror, P(hx, 0), P(0, U)]]
    rect2 = [[P(0, 0), P(hx, 0), P(hx, -U)], [P(0, 0), P(0, -U), P(hx, -U)]]
    pent = kite + rect2
    outline_check("pentagon4", pent, [P(0, -U), P(hx, -U), P(hx, 0), mirror, P(0, U)], 5)
    draw_pieces(f, pent, dx=x1); f.label(P(x1 + hx / 2, -U - 18), "pentagon", size=12, bold=True)
    # hexagon: an L of two rectangles
    x2 = x1 + 3 * U
    ra = [[P(0, 0), P(R3 * U, 0), P(0, U)], [P(R3 * U, U), P(0, U), P(R3 * U, 0)]]
    rb = [[P(0, U), P(U, U), P(0, U + R3 * U)], [P(U, U + R3 * U), P(0, U + R3 * U), P(U, U)]]
    hexa = ra + rb
    outline_check("hexagon", hexa, [P(0, 0), P(R3 * U, 0), P(R3 * U, U), P(U, U), P(U, U + R3 * U), P(0, U + R3 * U)], 6)
    draw_pieces(f, hexa, dx=x2); f.label(P(x2 + R3 * U / 2, -18), "hexagon", size=12, bold=True)
    # octagon: pinwheel
    x3 = x2 + 4.5 * U
    a, b = U, R3 * U
    pin = [[P(0, 0), P(b, 0), P(0, a)], [P(0, 0), P(0, b), P(-a, 0)], [P(0, 0), P(-b, 0), P(0, -a)], [P(0, 0), P(0, -b), P(a, 0)]]
    octo = [P(b, 0), P(0, a), P(0, b), P(-a, 0), P(-b, 0), P(0, -a), P(0, -b), P(a, 0)]
    outline_check("octagon", pin, octo, 8)
    draw_pieces(f, pin, dx=x3, dy=U); f.label(P(x3, U - R3 * U - 18), "octagon", size=12, bold=True)
    return f

# ---------------------------------------------------------------- kites and parallelograms on a grid
@fig
def kites_grid():
    f = Fig("kites_grid")
    s = 18
    for i in range(0, 27):
        for j in range(0, 9):
            f.items.append(("dot", P(i * s, j * s), "#b0bec5")); f._track(P(i * s, j * s))
    shapes = [([(1, 4), (3, 8), (5, 4), (3, 1)], PINK, "kite"), ([(7, 4), (8, 7), (9, 4), (8, 0)], ORANGE, "kite"),
              ([(11, 1), (15, 1), (17, 5), (13, 5)], GREEN, "parallelogram"), ([(19, 2), (25, 2), (25, 6), (19, 6)], BLUE, "parallelogram (rectangle)")]
    for pts, col, name in shapes:
        q = [P(x * s, y * s) for x, y in pts]
        L = [math.dist(q[i], q[(i + 1) % 4]) for i in range(4)]
        if name == "kite":
            assert (abs(L[0] - L[3]) < 1e-9 and abs(L[1] - L[2]) < 1e-9) or (abs(L[0] - L[1]) < 1e-9 and abs(L[2] - L[3]) < 1e-9)
        else:
            assert abs(L[0] - L[2]) < 1e-9 and abs(L[1] - L[3]) < 1e-9
        f.poly(q, fill=col)
        cx = sum(p[0] for p in q) / 4
        f.label(P(cx, -16), name, size=11, bold=True)
    return f

# ---------------------------------------------------------------- tangram
TAN = [("large triangle", [(0, 0), (4, 0), (2, 2)], BLUE), ("large triangle", [(0, 0), (2, 2), (0, 4)], GREEN),
       ("medium triangle", [(4, 4), (2, 4), (4, 2)], YELLOW), ("square", [(1, 3), (2, 2), (3, 3), (2, 4)], PINK),
       ("small triangle", [(0, 4), (1, 3), (2, 4)], ORANGE), ("small triangle", [(2, 2), (3, 1), (3, 3)], RED),
       ("parallelogram", [(3, 1), (4, 0), (4, 2), (3, 3)], PURPLE)]

def inside(pt, poly):
    x, y = pt; c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c

@fig
def tangram():
    f = Fig("tangram")
    k = 40
    tot = sum(area(p) for _, p, _ in TAN)
    assert abs(tot - 16) < 1e-9
    for i in range(40):
        for j in range(40):
            pt = (0.05 + i * 0.1 + 0.0013, 0.05 + j * 0.1 + 0.0007)
            assert sum(inside(pt, p) for _, p, _ in TAN) == 1, pt
    for name, p, col in TAN:
        f.poly([P(x * k, y * k) for x, y in p], fill=col)
    return f

@fig
def tangram_shapes():
    f = Fig("tangram_shapes")
    k = 30
    r2 = math.sqrt(2)
    def put(pts, col, dx):
        f.poly([P(dx + x * k, y * k) for x, y in pts], fill=col)
    # parallelogram from the two large triangles
    put([(0, 0), (4, 0), (2, 2)], BLUE, 0); put([(4, 0), (6, 2), (2, 2)], GREEN, 0)
    assert abs(area([(0, 0), (4, 0), (6, 2), (2, 2)]) - 8) < 1e-9
    f.label(P(3 * k, -16), "parallelogram", size=12, bold=True)
    # rectangle: two small triangles (making a square) + the square
    dx = 8 * k
    put([(0, 0), (r2, 0), (r2, r2)], ORANGE, dx); put([(0, 0), (r2, r2), (0, r2)], RED, dx)
    put([(r2, 0), (2 * r2, 0), (2 * r2, r2), (r2, r2)], PINK, dx)
    f.label(P(dx + r2 * k, -16), "rectangle", size=12, bold=True)
    # triangle: square + two small triangles
    dx = 12 * k
    put([(0, 0), (r2, 0), (r2, r2), (0, r2)], PINK, dx); put([(r2, 0), (2 * r2, 0), (r2, r2)], ORANGE, dx); put([(0, r2), (r2, r2), (0, 2 * r2)], RED, dx)
    assert abs(area([(0, 0), (2 * r2, 0), (0, 2 * r2)]) - 4) < 1e-9
    f.label(P(dx + r2 * k, -16), "triangle", size=12, bold=True)
    # trapezium: square with a small triangle on each side
    dx = 16 * k
    put([(0, 0), (r2, 0), (r2, r2)], ORANGE, dx)
    put([(r2, 0), (2 * r2, 0), (2 * r2, r2), (r2, r2)], PINK, dx)
    put([(2 * r2, 0), (3 * r2, 0), (2 * r2, r2)], RED, dx)
    assert abs(area([(0, 0), (3 * r2, 0), (2 * r2, r2), (r2, r2)]) - 4) < 1e-9
    f.label(P(dx + 1.5 * r2 * k, -16), "trapezium", size=12, bold=True)
    return f

# ---------------------------------------------------------------- quadrilaterals
@fig
def quads():
    f = Fig("quads")
    items = [("square", [(0, 0), (3, 0), (3, 3), (0, 3)]), ("rectangle", [(0, 0), (5, 0), (5, 3), (0, 3)]),
             ("rhombus", [(0, 0), (3, 0), (3 + 1.8, 2.4), (1.8, 2.4)]), ("parallelogram", [(0, 0), (4, 0), (5.5, 2.5), (1.5, 2.5)]),
             ("kite", [(1.5, 0), (3, 2.5), (1.5, 4), (0, 2.5)])]
    k = 26; x = 0
    for name, pts in items:
        q = [P(x + a * k, b * k) for a, b in pts]
        L = [math.dist(q[i], q[(i + 1) % 4]) for i in range(4)]
        if name in ("square", "rhombus"): assert max(L) - min(L) < 1e-6
        if name in ("rectangle", "parallelogram"): assert abs(L[0] - L[2]) < 1e-6 and abs(L[1] - L[3]) < 1e-6 and abs(L[0] - L[1]) > 1e-6
        f.poly(q, fill=[GREEN, BLUE, PINK, YELLOW, ORANGE][[i[0] for i in items].index(name)])
        f.label(P(x + max(a for a, _ in pts) * k / 2, -16), name, size=12, bold=True)
        x += (max(a for a, _ in pts) + 1.6) * k
    return f

# ---------------------------------------------------------------- circles
@fig
def diameters():
    f = Fig("diameters")
    for k, (a1, a2) in enumerate([(20, 110), (20, 70)]):
        c = P(k * 220, 0); r = 80
        f.circle(c, r, color=INK, w=2)
        pts = [along(c, a1, r), along(c, a2, r), along(c, a1 + 180, r), along(c, a2 + 180, r)]
        f.seg(pts[0], pts[2], color=HELP, w=1.4, dash="5,4"); f.seg(pts[1], pts[3], color=HELP, w=1.4, dash="5,4")
        f.poly(pts, fill="#bbdefb")
        for i in range(4):
            v = pts[i]; prv, nxt = pts[i - 1], pts[(i + 1) % 4]
            a = (dirto(v, prv) - dirto(v, nxt)) % 360
            assert abs(min(a, 360 - a) - 90) < 1e-6
            f.right(v, dirto(v, nxt) if abs(a - 90) < 1e-6 else dirto(v, prv), s=10)
        f.dot(c)
        f.label(P(c[0], -100), "square (diameters at right angles)" if (a2 - a1) % 180 == 90 else "rectangle", size=12, bold=True)
    return f

@fig
def circle_design():
    f = Fig("circle_design")
    c = P(0, 0); r = 120
    pt = {n: along(c, 90 - (n - 1) * 15, r) for n in range(1, 25)}
    f.circle(c, r, color=HELP, w=1)
    seq = [1]
    k = 1
    while True:
        a = (k + 10 - 1) % 24 + 1; seq.append(a)
        k += 1; b = (k - 1) % 24 + 1; seq.append(b)
        if b == 1 or a == 1: break
    if seq[-1] != 1: seq.append(1)
    assert seq[:4] == [1, 11, 2, 12]
    for a, b in zip(seq, seq[1:]):
        f.seg(pt[a], pt[b], color=GIVEN, w=1.2)
    for n, p in pt.items():
        f.dot(p); f.label(along(c, 90 - (n - 1) * 15, r + 14), str(n), size=10)
    return f

@fig
def flower():
    f = Fig("flower")
    c = P(0, 0); r = 60
    f.circle(c, r, color=INK, w=1.8)
    for k in range(4):
        f.circle(along(c, 45 + 90 * k, r), r, color=GIVEN, w=1.8)
        f.dot(along(c, 45 + 90 * k, r))
    f.dot(c)
    f.label(P(0, -150), "one circle, then 4 circles of the same size centred on it at quarter turns", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- cube frames
def frame(n):
    return {(x, y, z) for x in range(n) for y in range(n) for z in range(n)
            if sum(v in (0, n - 1) for v in (x, y, z)) >= 2}

@fig
def cube_frames():
    f = Fig("cube_frames")
    x = 0
    for n, removed in ((3, 7), (4, 32), (5, 81)):
        fr = frame(n)
        assert n ** 3 - len(fr) == removed
        draw_iso(f, fr, x0=x, u=16)
        f.label(P(x + n * 14, -n * 10 - 20), f"{n}×{n}×{n}: {n**3} − {len(fr)} = {removed} removed", size=11, bold=True)
        x += n * 30 + 70
    return f

@fig
def painted():
    f = Fig("painted")
    cubes = {(x, y, z) for x in range(3) for y in range(3) for z in range(3)}
    draw_iso(f, cubes, u=26)
    def faces(c): return sum(v in (0, 2) for v in c)
    cnt = {k: sum(1 for c in cubes if faces(c) == k) for k in range(4)}
    assert cnt == {3: 8, 2: 12, 1: 6, 0: 1}
    f.label(P(140, 50), "corners: 3 faces (8)", anchor="start", size=12, bold=True)
    f.label(P(140, 30), "edge middles: 2 faces (12)", anchor="start", size=12, bold=True)
    f.label(P(140, 10), "face centres: 1 face (6)", anchor="start", size=12, bold=True)
    f.label(P(140, -10), "the hidden centre: no paint (1)", anchor="start", size=12, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
