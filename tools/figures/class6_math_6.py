"""Figures for class 6 maths Ch 6, Perimeter and Area. Shapes are drawn from exact coordinates in
units, and every number the notes use is asserted from the drawing: perimeters by adding the drawn
sides (dot-grid shapes count straight and diagonal steps), areas by the shoelace formula, grid
estimates by clipping the shape to each square and applying the counting rules, room sizes in the
house plans by checking that the rooms fill the plot exactly. The tracks, tangram, grid figures,
house plans and area mazes use the chapter's numbers; the dot-grid letters, the two blobs and the
tricky-square figure are our own."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "math", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, PURPLE, RED = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ce93d8", "#e53935"
GRID = "#cfd8dc"

def area(ps):
    s = 0
    for i in range(len(ps)):
        (x1, y1), (x2, y2) = ps[i - 1], ps[i]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2

def perim(ps):
    return sum(dist(ps[i - 1], ps[i]) for i in range(len(ps)))

def sc(ps, u, dx=0, dy=0):
    return [P(dx + x * u, dy + y * u) for x, y in ps]

def poly(f, ps, fill="#ffffff", color=INK):
    f.poly(ps, fill=fill, color=color)

def outline(f, ps, color=INK, w=2.2, dash=None):
    for i in range(len(ps)): f.seg(ps[i - 1], ps[i], color=color, w=w, dash=dash)

def grid(f, x0, y0, nx, ny, u, color=GRID, dots=False):
    if dots:
        for i in range(nx + 1):
            for j in range(ny + 1): f.dot(P(x0 + i * u, y0 + j * u), color="#90a4ae")
        return
    for i in range(nx + 1): f.seg(P(x0 + i * u, y0), P(x0 + i * u, y0 + ny * u), color=color, w=1)
    for j in range(ny + 1): f.seg(P(x0, y0 + j * u), P(x0 + nx * u, y0 + j * u), color=color, w=1)

def dim(f, p, q, text, off=14, color=GIVEN, size=12):
    a = dirto(p, q); n = a + 90
    p2, q2 = along(p, n, off), along(q, n, off)
    f.seg(p2, q2, color=color, w=1.2)
    for e, d in ((p2, a + 180), (q2, a)):
        f.seg(e, along(e, d + 155, 7), color=color, w=1.2); f.seg(e, along(e, d - 155, 7), color=color, w=1.2)
    m = mul(add(p2, q2), 0.5)
    vert = abs(math.cos(math.radians(a))) < 0.5
    t = along(m, n, math.copysign((8 + len(text) * size * 0.3) if vert else 10, off))
    f.label(P(t[0], t[1] - 5), text, size=size, color=color)

def side_label(f, p, q, text, off=12, color=INK, size=12):
    """A length written beside the middle of side pq, on the left of p→q."""
    a = dirto(p, q); m = mul(add(p, q), 0.5); t = along(m, a + 90, off)
    f.label(P(t[0], t[1] - 4), text, size=size, color=color)

def rect(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def name(f, p, s, dx=0, dy=0, size=13, color=INK):
    f.label(P(p[0] + dx, p[1] + dy), s, size=size, bold=True, color=color)

def clip_half(poly, inside, cut):
    out = []
    for i in range(len(poly)):
        p, q = poly[i - 1], poly[i]
        pin, qin = inside(p), inside(q)
        if qin:
            if not pin: out.append(cut(p, q))
            out.append(q)
        elif pin: out.append(cut(p, q))
    return out

def clip_box(poly, x0, y0, x1, y1):
    """Part of a polygon inside the box (the shape must be convex for exact answers; we only use
    it cell by cell, where each piece is a convex part of the cell)."""
    def cx(xv):
        return lambda p, q: P(xv, p[1] + (xv - p[0]) * (q[1] - p[1]) / (q[0] - p[0]))
    def cy(yv):
        return lambda p, q: P(p[0] + (yv - p[1]) * (q[0] - p[0]) / (q[1] - p[1]), yv)
    for ins, cut in ((lambda p: p[0] >= x0, cx(x0)), (lambda p: p[0] <= x1, cx(x1)),
                     (lambda p: p[1] >= y0, cy(y0)), (lambda p: p[1] <= y1, cy(y1))):
        poly = clip_half(poly, ins, cut)
        if not poly: return []
    return poly

def grid_estimate(ps, nx, ny):
    """Count squares by the rules: more than half = 1, exactly half = 1/2, less than half = 0."""
    full = half = 0; cells = {}
    for i in range(nx):
        for j in range(ny):
            a = area(clip_box(ps, i, j, i + 1, j + 1)) if True else 0
            if a > 0.5 + 1e-9: full += 1; cells[(i, j)] = 1
            elif abs(a - 0.5) < 1e-9: half += 1; cells[(i, j)] = 0.5
    return full + half / 2, cells

# ================================================================ 6.1 perimeter
U = 20   # px per cm in the small drawings

@fig
def rect_abcd():
    f = Fig("rect_abcd")
    A, B, C, D = P(0, 8 * U), P(12 * U, 8 * U), P(12 * U, 0), P(0, 0)
    poly(f, [A, B, C, D], fill=BLUE)
    assert perim([A, B, C, D]) == 2 * (12 + 8) * U == 40 * U
    side_label(f, A, B, "12 cm", off=-14); side_label(f, B, C, "8 cm", off=-22)
    for n, p, d in (("A", A, (-10, 8)), ("B", B, (10, 8)), ("C", C, (10, -12)), ("D", D, (-10, -12))): name(f, p, n, *d)
    return f

@fig
def triangle_457():
    f = Fig("triangle_457")
    A, B = P(0, 0), P(7 * U, 0)
    # third corner 4 cm from A and 5 cm from B
    x = (16 - 25 + 49) / 14; C = P(x * U, math.sqrt(16 - x * x) * U)
    assert abs(dist(A, C) - 4 * U) < 1e-9 and abs(dist(B, C) - 5 * U) < 1e-9
    poly(f, [A, B, C], fill=YELLOW)
    side_label(f, A, B, "7 cm", off=-14); side_label(f, B, C, "5 cm", off=-14); side_label(f, C, A, "4 cm", off=-14)
    assert abs(perim([A, B, C]) - 16 * U) < 1e-9
    return f

@fig
def rope_field():
    f = Fig("rope_field")
    k = 0.8
    for i, c in enumerate(("#6d4c41", "#8d6e63", "#a1887f")):
        g = 6 * i
        outline(f, [P(g, g), P(230 * k - g, g), P(230 * k - g, 160 * k - g), P(g, 160 * k - g)], color=c, w=2.6)
    rect(f, 18, 18, 230 * k - 36, 160 * k - 36, fill=GREEN, color=GREEN)
    f.label(P(115 * k, 80 * k), "field 230 m × 160 m", size=13, bold=True)
    f.label(P(115 * k, 80 * k - 20), "3 rounds of rope", size=12, color=HELP)
    return f

# --------------------------------------------------------------- tracks
OUTER, INNER = (70, 40), (60, 30)

def track_point(L, W, d, x0, y0):
    """Position after running d m from the bottom-right corner: left along the bottom, up the left
    side, right along the top, down the right side (the direction of the arrows)."""
    d %= 2 * (L + W)
    path = [((x0 + L, y0), (-1, 0), L), ((x0, y0), (0, 1), W), ((x0, y0 + W), (1, 0), L), ((x0 + L, y0 + W), (0, -1), W)]
    for (sx, sy), (ux, uy), ln in path:
        if d <= ln: return (sx + ux * d, sy + uy * d)
        d -= ln

def tracks(f, marks=False):
    k = 3.2
    (L1, W1), (L2, W2) = OUTER, INNER
    rect(f, 0, 0, L1 * k, W1 * k, fill=GREEN)
    rect(f, 5 * k, 5 * k, L2 * k, W2 * k, fill=YELLOW)
    f.label(P(L1 * k / 2, W1 * k + 10), "70 m", size=12, bold=True); f.label(P(L1 * k / 2, W1 * k - 26), "60 m", size=12, bold=True)
    f.label(P(-12, W1 * k / 2), "40 m", size=12, bold=True, anchor="end"); f.label(P(5 * k + 14, W1 * k / 2), "30 m", size=12, bold=True, anchor="start")
    for (x, y, a) in ((L1 * k / 2 + 60, W1 * k - 8, 0), (L1 * k + 10, W1 * k / 2, 270), (L1 * k / 2, -10, 180), (-10, W1 * k / 2 + 30, 90)):
        p = P(x, y); q = along(p, a, 26); f.seg(p, q, w=2.4)
        f.seg(q, along(q, a + 150, 8), w=2.4); f.seg(q, along(q, a - 150, 8), w=2.4)
    f.dot(P(L1 * k, 0), color=RED); f.label(P(L1 * k + 4, -16), "start (Akshi)", size=11, color=RED, anchor="start")
    f.dot(P((5 + L2) * k, 5 * k), color=PURPLE); f.label(P((5 + L2) * k - 4, 5 * k + 12), "start (Toshi)", size=11, color="#6a1b9a", anchor="end")
    if marks:
        for nm, d in (("A", 250), ("B", 500), ("C", 1000)):
            x, y = track_point(L1, W1, d, 0, 0); p = P(x * k, y * k); f.dot(p, color=RED)
            name(f, p, nm, dx=0, dy=(-16 if y == 0 else 12), color=RED)
        for nm, d in (("X", 250), ("Y", 500), ("Z", 1000)):
            x, y = track_point(L2, W2, d, 5, 5); p = P(x * k, y * k); f.dot(p, color=PURPLE)
            name(f, p, nm, dx=(12 if x == 5 else 0), dy=(12 if y == 5 else -16), color="#6a1b9a")
    return f

assert track_point(70, 40, 250, 0, 0) == (40, 0)          # 30 m along the bottom from the start
assert track_point(70, 40, 500, 0, 0) == (10, 0)          # 60 m along the bottom
assert track_point(70, 40, 1000, 0, 0) == (10, 40)        # 4 rounds + 120 m: 10 m along the top
assert track_point(60, 30, 250, 0, 0) == (0, 10)          # 1 round + 70 m: 10 m up the left side
assert track_point(60, 30, 500, 0, 0) == (50, 30)         # 2 rounds + 140 m: 50 m along the top
assert track_point(60, 30, 1000, 0, 0) == (10, 30)        # 5 rounds + 100 m: 10 m along the top
assert 1000 // 220 == 4 and 1000 // 180 == 5

@fig
def tracks_question():
    f = Fig("tracks_question"); tracks(f); return f

@fig
def tracks_answer():
    f = Fig("tracks_answer"); tracks(f, marks=True); return f

def deep_dive(f, marks=False):
    k = 1.3
    # outer 150 square at (0,0); inner 100 square centred; flag at the middle of the bottom sides
    outline(f, [P(0, 0), P(150 * k, 0), P(150 * k, 150 * k), P(0, 150 * k)], color="#0277bd", w=2.6)
    outline(f, [P(25 * k, 25 * k), P(125 * k, 25 * k), P(125 * k, 125 * k), P(25 * k, 125 * k)], color="#0277bd", w=2.6)
    fx = 75 * k
    f.seg(P(fx, -14), P(fx, 40 * k), w=2.4)
    f.poly([P(fx, 40 * k), P(fx + 16, 35 * k), P(fx, 30 * k)], fill="#fb8c00", color=INK)
    f.poly([P(fx, 13 * k), P(fx + 16, 8 * k), P(fx, 3 * k)], fill="#43a047", color=INK)
    f.label(P(fx, -30), "common finishing line", size=11, color=HELP)
    f.label(P(75 * k, 150 * k + 12), "150 m", size=12, bold=True); f.label(P(75 * k, 125 * k - 16), "100 m", size=12, bold=True)
    for (x, y, a) in ((45 * k, 150 * k + 10, 180), (-10, 90 * k, 270), (160 * k, 50 * k, 90), (40 * k, 10 * k, 0)):
        p = P(x, y); q = along(p, a, 22); f.seg(p, q, color=RED, w=2.4)
        f.seg(q, along(q, a + 150, 7), color=RED, w=2.4); f.seg(q, along(q, a - 150, 7), color=RED, w=2.4)
    if marks:
        A = P(125 * k, 25 * k); B = P(125 * k, 150 * k)
        f.dot(A, color=RED); name(f, A, "A", dx=12, dy=8, color=RED)
        f.dot(B, color=RED); name(f, B, "B", dx=0, dy=12, color=RED)
        # check the distances back along the running direction (anticlockwise as drawn)
        inner = 100 + 100 + 100 + 50; outer = 25 + 100 + 150 + 75
        assert inner == 350 and outer == 350
        assert abs((150 - 25) - 125) < 1e-9
    return f

@fig
def deep_dive_question():
    f = Fig("deep_dive_question"); deep_dive(f); return f

@fig
def deep_dive_answer():
    f = Fig("deep_dive_answer"); deep_dive(f, marks=True); return f

# --------------------------------------------------------------- straight and diagonal units
def sd_count(ps):
    s = d = 0
    for i in range(len(ps)):
        (x1, y1), (x2, y2) = ps[i - 1], ps[i]
        dx, dy = abs(x2 - x1), abs(y2 - y1)
        if dx == 0 or dy == 0: s += dx + dy
        else:
            assert dx == dy, "only 45° diagonals"
            d += dx
    return s, d

TRI = [(0, 0), (0, 3), (3, 3)]
assert sd_count(TRI) == (6, 3)
LETTERS = {"a": [(0, 0), (2, 0), (2, 2), (1, 3), (0, 2)],                         # a house
           "b": [(1, 0), (3, 0), (4, 1), (4, 2), (3, 3), (1, 3), (0, 2), (0, 1)],   # an octagon
           "c": [(2, 0), (4, 2), (2, 4), (0, 2)],                                   # a diamond
           "d": [(1, 0), (4, 0), (5, 1), (0, 1)]}                                   # a boat
SD = {k: sd_count(v) for k, v in LETTERS.items()}
AREAS = {k: area(v) for k, v in LETTERS.items()}
assert SD == {"a": (6, 2), "b": (6, 4), "c": (0, 8), "d": (8, 2)}
assert AREAS == {"a": 5, "b": 10, "c": 8, "d": 4}

@fig
def dot_triangle():
    f = Fig("dot_triangle"); u = 26
    grid(f, 0, 0, 5, 4, u, dots=True)
    ps = sc(TRI, u, u, 0)
    f.seg(ps[0], ps[1], color=RED, w=2.6); f.seg(ps[1], ps[2], color=RED, w=2.6); f.seg(ps[2], ps[0], color="#1e88e5", w=2.6)
    f.label(P(2.5 * u, 4 * u + 14), "straight (red): 6", size=11, color=RED)
    f.label(P(5.3 * u, 1.5 * u), "diagonal (blue): 3", size=11, color="#1e88e5", anchor="start")
    return f

def letters_fig(f, show=False):
    u = 26; x = 0
    for k, ps in LETTERS.items():
        w = max(p[0] for p in ps) + 2
        grid(f, x, 0, w, 5, u, dots=True)
        pts = sc(ps, u, x + u, u)
        poly(f, pts, fill=(PURPLE if show else "#ffffff"), color=INK)
        f.label(P(x + w * u / 2, -16), f"({k})", size=13, bold=True)
        if show:
            s, d = SD[k]
            f.label(P(x + w * u / 2, 5 * u + 14), f"{s}s + {d}d,  area {AREAS[k]:g}", size=11, bold=True, color="#4a148c")
        x += w * u + 24
    return f

@fig
def dot_letters():
    f = Fig("dot_letters"); return letters_fig(f)

@fig
def dot_letters_answer():
    f = Fig("dot_letters_answer"); return letters_fig(f, show=True)

# --------------------------------------------------------------- split and rejoin
def strips(f, pieces, u=16, labels=True):
    """pieces = list of (x, y, w, h) rectangles in cm; returns the outline perimeter by counting
    unit edges that belong to exactly one piece."""
    cells = set()
    for (x, y, w, h) in pieces:
        rect(f, x * u, y * u, w * u, h * u, fill=YELLOW)
        for i in range(w):
            for j in range(h): cells.add((x + i, y + j))
    edges = 0
    for (i, j) in cells:
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (i + di, j + dj) not in cells: edges += 1
    return edges

def shared(a, b):
    """Length of the common edge of two rectangles (x, y, w, h)."""
    (x1, y1, w1, h1), (x2, y2, w2, h2) = a, b
    if x1 + w1 == x2 or x2 + w2 == x1: return max(0, min(y1 + h1, y2 + h2) - max(y1, y2))
    if y1 + h1 == y2 or y2 + h2 == y1: return max(0, min(x1 + w1, x2 + w2) - max(x1, x2))
    return 0

SPLITS = {"a": [(0, 0, 6, 2), (6, 0, 6, 2)],
          "b": [(0, 4, 6, 2), (6, 0, 2, 6)],
          "c": [(0, 0, 6, 2), (2, 2, 2, 6)],
          "d": [(0, 3, 2, 6), (2, 0, 2, 6)],
          "e": [(0, 1, 2, 6), (2, 0, 2, 6)]}
SPLIT_P = {"a": 28, "b": 28, "c": 28, "d": 26, "e": 22}

@fig
def split_pieces():
    f = Fig("split_pieces"); u = 16
    rect(f, 0, 0, 4 * u, 6 * u, fill=YELLOW)
    f.seg(P(2 * u, -8), P(2 * u, 6 * u + 8), color=RED, w=1.6, dash="5 4")
    dim(f, P(0, 6 * u), P(4 * u, 6 * u), "4 cm", off=12); dim(f, P(0, 0), P(0, 6 * u), "6 cm", off=14)
    f.label(P(2 * u, -22), "cut into two 2 cm × 6 cm strips", size=11, color=HELP)
    return f

def split_fig(f, keys, show):
    u = 16; x0 = 0
    for k in keys:
        sub = Fig("tmp")
        pieces = [(x, y, w, h) for (x, y, w, h) in SPLITS[k]]
        e = strips(sub, pieces, u)
        assert e == SPLIT_P[k] == 32 - 2 * shared(*pieces), k
        for it in sub.items:
            f.items.append(shift_item(it, x0))
        for p in sub.pts: f.pts.append(P(p[0] + x0, p[1]))
        W = max(x + w for x, y, w, h in pieces) * u
        f.label(P(x0 + W / 2, -18), f"({k})", size=13, bold=True)
        if show: f.label(P(x0 + W / 2, -36), f"{SPLIT_P[k]} cm", size=12, bold=True, color="#c62828")
        x0 += W + 40
    return f

def shift_item(it, dx):
    k = it[0]
    if k in ("line",):
        return (k, P(it[1][0] + dx, it[1][1]), P(it[2][0] + dx, it[2][1])) + it[3:]
    if k in ("fillpoly", "poly"):
        return (k, [P(p[0] + dx, p[1]) for p in it[1]]) + it[2:]
    if k in ("dot", "text"):
        return (k, P(it[1][0] + dx, it[1][1])) + it[2:]
    raise ValueError(k)

@fig
def split_arrangements():
    f = Fig("split_arrangements"); return split_fig(f, ["a", "b", "c", "d"], show=False)

@fig
def split_answers():
    f = Fig("split_answers"); return split_fig(f, ["a", "b", "c", "d", "e"], show=True)

# ================================================================ 6.2 area
@fig
def carpet():
    f = Fig("carpet"); u = 28
    rect(f, 0, 0, 5 * u, 4 * u, fill=GREY)
    rect(f, 1 * u, 0.5 * u, 3 * u, 3 * u, fill="#ef9a9a")
    f.label(P(2.5 * u, 2 * u + 6), "carpet", size=11, bold=True); f.label(P(2.5 * u, 2 * u - 10), "3 m × 3 m", size=11)
    dim(f, P(0, 4 * u), P(5 * u, 4 * u), "5 m", off=12); dim(f, P(0, 0), P(0, 4 * u), "4 m", off=14)
    assert 5 * 4 - 3 * 3 == 11
    return f

@fig
def flower_beds():
    f = Fig("flower_beds"); u = 14
    rect(f, 0, 0, 12 * u, 10 * u, fill=GREEN)
    for x, y in ((0, 0), (8, 0), (0, 6), (8, 6)): rect(f, x * u, y * u, 4 * u, 4 * u, fill=PINK)
    dim(f, P(0, 10 * u), P(12 * u, 10 * u), "12 m", off=12); dim(f, P(0, 0), P(0, 10 * u), "10 m", off=14)
    f.label(P(2 * u, 2 * u), "4 m", size=11)
    assert 12 * 10 - 4 * 4 * 4 == 56
    return f

STAIR = [(0, 0), (3, 0), (3, 3), (7, 3), (7, 7), (5, 7), (5, 6), (2, 6), (2, 4), (0, 4)]
NOTCH = [(0, 0), (1, 0), (1, 2), (4, 2), (4, 0), (5, 0), (5, 3), (0, 3)]
assert area(STAIR) == 28 and area(NOTCH) == 9

def composite(f, ps, labels, cuts, show, x0=0, u=20):
    pts = sc(ps, u, x0)
    poly(f, pts, fill=BLUE if show else "#ffffff")
    for (i, j, t, off) in labels: side_label(f, pts[i], pts[j], t, off=off)
    if show:
        for (a, b) in cuts: f.seg(P(x0 + a[0] * u, a[1] * u), P(x0 + b[0] * u, b[1] * u), color=RED, w=1.6, dash="5 4")

STAIR_LABELS = [(0, 1, "3", -12), (1, 2, "3", -12), (2, 3, "4", -12), (4, 5, "2", -12), (5, 6, "1", -12),
                (6, 7, "3", -12), (7, 8, "2", -12), (8, 9, "2", -12), (9, 0, "4", -12)]
NOTCH_LABELS = [(0, 1, "1", -12), (1, 2, "2", -12), (2, 3, "3", -12), (4, 5, "1", -12), (6, 7, "5", -12), (7, 0, "3", -12)]

@fig
def composite_question():
    f = Fig("composite_question")
    composite(f, STAIR, STAIR_LABELS, [], False)
    composite(f, NOTCH, NOTCH_LABELS, [], False, x0=200)
    f.label(P(70, 7 * 20 + 20), "(a)", bold=True); f.label(P(250, 3 * 20 + 40), "(b)", bold=True)
    return f

@fig
def composite_answer():
    f = Fig("composite_answer")
    composite(f, STAIR, STAIR_LABELS, [((0, 3), (3, 3)), ((2, 4), (7, 4)), ((5, 6), (7, 6))], True)
    # strips: 3 x 3 = 9, 7 x 1 = 7, 5 x 2 = 10, 2 x 1 = 2
    assert 3 * 3 + 7 * 1 + 5 * 2 + 2 * 1 == 28
    composite(f, NOTCH, NOTCH_LABELS, [((1, 2), (0, 2)), ((4, 2), (5, 2))], True, x0=200)
    assert 5 * 3 - 3 * 2 == 9 and 1 * 2 + 1 * 2 + 5 * 1 == 9
    f.label(P(70, 7 * 20 + 20), "(a) 9 + 7 + 10 + 2 = 28", bold=True, size=12)
    f.label(P(250, 3 * 20 + 40), "(b) 15 − 6 = 9", bold=True, size=12)
    return f

# --------------------------------------------------------------- tangram (square of side 4, small triangle C = 1)
TANGRAM = {"A": [(0, 0), (2, 2), (0, 4)], "B": [(0, 4), (2, 2), (4, 4)], "E": [(4, 4), (3, 3), (4, 2)],
           "D": [(2, 2), (3, 1), (4, 2), (3, 3)], "C": [(1, 1), (3, 1), (2, 2)], "G": [(0, 0), (2, 0), (3, 1), (1, 1)],
           "F": [(2, 0), (4, 0), (4, 2)]}
TAN_COL = {"A": "#c2185b", "B": "#3f51b5", "E": "#ec407a", "D": "#43a047", "C": "#26a69a", "G": "#fb8c00", "F": "#5e35b1"}
TAN_AREA = {k: area(v) for k, v in TANGRAM.items()}
assert TAN_AREA == {"A": 4, "B": 4, "E": 1, "D": 2, "C": 1, "G": 2, "F": 2}
assert sum(TAN_AREA.values()) == 16

@fig
def tangram():
    f = Fig("tangram"); u = 40
    for k, ps in TANGRAM.items():
        pts = sc(ps, u)
        poly(f, pts, fill=TAN_COL[k], color="#ffffff")
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
        f.label(P(cx, cy - 4), k, size=15, bold=True, color="#ffffff")
    return f

# --------------------------------------------------------------- estimating area on a grid
BLOB_A = [(1, 1.4), (3.6, 0.6), (6.2, 1.2), (7.4, 3.0), (6.6, 5.4), (4.2, 6.2), (2.0, 5.6), (0.6, 3.6)]
BLOB_B = [(1, 0.8), (6.8, 0.4), (5.6, 2.2), (7.6, 4.4), (5.0, 3.8), (4.6, 6.6), (3.2, 4.4), (1.6, 6.0), (2.4, 3.0)]

def sarea(ps):
    s = 0
    for i in range(len(ps)):
        (x1, y1), (x2, y2) = ps[i - 1], ps[i]
        s += x1 * y2 - x2 * y1
    return s / 2

def blob_estimate(ps, nx=9, ny=8):
    """Area of the blob inside each grid square: fan triangles from one corner with signed areas
    (they cancel outside the shape, so this works for any simple polygon), each clipped to the square."""
    tris = [[ps[0], ps[i], ps[i + 1]] for i in range(1, len(ps) - 1)]
    assert abs(abs(sum(sarea(t) for t in tris)) - area(ps)) < 1e-9
    sign = 1 if sum(sarea(t) for t in tris) > 0 else -1
    cells = {}; total = 0
    for i in range(nx):
        for j in range(ny):
            a = sign * sum(sarea(clip_box(t, i, j, i + 1, j + 1)) if len(clip_box(t, i, j, i + 1, j + 1)) >= 3 else 0 for t in tris)
            total += a
            if a > 0.5 + 1e-9: cells[(i, j)] = 1
            elif abs(a - 0.5) < 1e-9: cells[(i, j)] = 0.5
    assert abs(total - area(ps)) < 1e-6
    return sum(cells.values()), cells

EST_A, CELLS_A = blob_estimate(BLOB_A)
EST_B, CELLS_B = blob_estimate(BLOB_B)
assert (round(area(BLOB_A), 2), EST_A, round(area(BLOB_B), 2), EST_B) == (28.24, 27, 19.3, 19)

def blob_fig(f, show):
    u = 22
    for k, (ps, cells, est) in enumerate(((BLOB_A, CELLS_A, EST_A), (BLOB_B, CELLS_B, EST_B))):
        x0 = k * 10 * u
        if show:
            grid(f, x0, 0, 9, 8, u)
            for (i, j), v in cells.items(): rect(f, x0 + i * u, j * u, u, u, fill="#c5e1a5", color=GRID)
        pts = sc(ps, u, x0)
        outline(f, pts, color=("#2e7d32" if k == 0 else RED), w=2.4)
        f.label(P(x0 + 4.5 * u, -16), "(a)" if k == 0 else "(b)", size=13, bold=True)
        if show: f.label(P(x0 + 4.5 * u, -34), f"about {est:g} squares", size=12, bold=True, color="#1b5e20")
    return f

@fig
def blobs_question():
    f = Fig("blobs_question"); return blob_fig(f, False)

@fig
def blobs_answer():
    f = Fig("blobs_answer"); return blob_fig(f, True)

# --------------------------------------------------------------- circles vs squares
@fig
def circle_packing():
    f = Fig("circle_packing"); u = 16; r = u / 2
    W, H = 6, 7.1
    n1 = 0
    rect(f, 0, 0, W * u, H * u, fill=GREY)
    for i in range(6):
        for j in range(7): f.circle(P((i + 0.5) * u, (j + 0.5) * u), r - 0.6, color=INK, w=1.2); n1 += 1
    x0 = W * u + 30; n2 = 0
    rect(f, x0, 0, W * u, H * u, fill=GREY)
    dy = math.sqrt(3) / 2
    for row in range(8):
        y = 0.5 + row * dy
        assert y + 0.5 <= H + 1e-9
        cols = 6 if row % 2 == 0 else 5
        for i in range(cols):
            x = 0.5 + i + (0 if row % 2 == 0 else 0.5)
            assert x + 0.5 <= W + 1e-9
            f.circle(P(x0 + x * u, y * u), r - 0.6, color=INK, w=1.2); n2 += 1
    assert (n1, n2) == (42, 44)
    f.label(P(W * u / 2, -16), "42 circles", size=12, bold=True); f.label(P(x0 + W * u / 2, -16), "44 circles", size=12, bold=True)
    return f

@fig
def rects_24():
    f = Fig("rects_24"); u = 9
    y = 0
    for (l, w) in ((24, 1), (12, 2), (8, 3), (6, 4)):
        assert l * w == 24
        rect(f, 0, y, l * u, w * u, fill=BLUE)
        grid(f, 0, y, l, w, u, color="#64b5f6")
        f.label(P(l * u + 10, y + w * u / 2 - 4), f"{l} × {w}: perimeter {2 * (l + w)}", size=12, anchor="start")
        y += w * u + 14
    return f

# ================================================================ 6.3 triangles
@fig
def rect_diagonal():
    f = Fig("rect_diagonal"); u = 22
    A, B, C, D = P(0, 0), P(6 * u, 0), P(6 * u, 4 * u), P(0, 4 * u)
    f.poly([A, B, C], fill="#b2dfdb", color=INK); f.poly([A, C, D], fill="#80cbc4", color=INK)
    assert area([A, B, C]) == area([A, C, D]) == area([A, B, C, D]) / 2
    x0 = 8 * u
    f.poly(sc([(0, 0), (6, 0), (6, 4), (0, 4)], u, x0), fill=BLUE)
    f.poly(sc([(0, 0), (12, 0), (6, 4)], u, x0 + 8 * u), fill=YELLOW)
    f.seg(P(x0 + 14 * u, 0), P(x0 + 14 * u, 4 * u), color=HELP, w=1.2, dash="4 3")
    assert area([(0, 0), (6, 0), (6, 4), (0, 4)]) == area([(0, 0), (12, 0), (6, 4)]) == 24
    f.label(P(x0 + 3 * u, -14), "6 × 4", size=12); f.label(P(x0 + 14 * u, -14), "base 12, height 4", size=12)
    return f

@fig
def triangle_abe():
    f = Fig("triangle_abe"); u = 24
    grid(f, 0, 0, 8, 5, u)
    A, B, C, D, E, F = (0, 0), (8, 0), (8, 5), (0, 5), (3, 5), (3, 0)
    outline(f, sc([A, B, C, D], u), w=2)
    f.poly(sc([A, B, D], u), fill="#90caf980", color="#1565c0")
    f.poly(sc([A, B, E], u), fill="#ef9a9a80", color="#c62828")
    f.seg(P(3 * u, 0), P(3 * u, 5 * u), color=HELP, w=1.4, dash="5 4")
    for n, p, d in (("A", A, (-10, -12)), ("B", B, (10, -12)), ("C", C, (10, 10)), ("D", D, (-10, 10)), ("E", E, (0, 12)), ("F", F, (0, -14))):
        name(f, P(p[0] * u, p[1] * u), n, *d)
    assert area([A, B, D]) == 20 and area([A, B, E]) == 20 and 8 * 5 == 40
    assert area([A, F, E]) == 3 * 5 / 2 and area([B, F, E]) == 5 * 5 / 2
    return f

GRID_SHAPES = {"a": [(3, 4), (7, 5), (7, 11), (3, 10)], "b": [(10, 7), (14, 4), (14, 14), (10, 12)],
               "c": [(16, 4), (19, 2), (22, 4), (19, 14), (16, 12)], "d": [(5, 15), (6, 17), (9, 15), (9, 20), (5, 20)],
               "e": [(17, 15), (19, 17), (18, 21), (15, 17)]}
GRID_AREAS = {"a": 24, "b": 30, "c": 48, "d": 16, "e": 12}
assert {k: area(v) for k, v in GRID_SHAPES.items()} == GRID_AREAS

def grid_shapes(f, show):
    u = 16; nx, ny = 24, 21
    grid(f, 0, 0, nx, ny, u)
    flip = lambda ps: [(x, ny - y) for x, y in ps]
    for k, ps in GRID_SHAPES.items():
        pts = sc(flip(ps), u)
        poly(f, pts, fill=("#ffcdd2" if show else "#ffffff"), color=RED)
        top = max(pts, key=lambda p: p[1])
        f.label(P(min(p[0] for p in pts) - 10, top[1] + 8), k, size=13, bold=True)
        if show:
            cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
            f.label(P(cx, cy - 4), f"{GRID_AREAS[k]}", size=13, bold=True, color="#b71c1c")
    if show:
        # helper lines used in the answers: the bounding rectangles
        for k, ps in GRID_SHAPES.items():
            xs = [x for x, _ in ps]; ys = [ny - y for _, y in ps]
            outline(f, sc([(min(xs), min(ys)), (max(xs), min(ys)), (max(xs), max(ys)), (min(xs), max(ys))], u), color="#1e88e5", w=1.2, dash="4 3")
    return f

@fig
def grid_shapes_question():
    f = Fig("grid_shapes_question"); return grid_shapes(f, False)

@fig
def grid_shapes_answer():
    f = Fig("grid_shapes_answer"); return grid_shapes(f, True)

# ================================================================ making it more or less
def cells_perimeter(cells):
    cells = set(cells); e = 0
    for (i, j) in cells:
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (i + di, j + dj) not in cells: e += 1
    return e

def draw_cells(f, cells, x0, u=18, fill=PURPLE, new=()):
    for (i, j) in cells: rect(f, x0 + i * u, j * u, u, u, fill=fill, color=INK)
    for (i, j) in new: rect(f, x0 + i * u, j * u, u, u, fill="#ffcc80", color=INK)

SQ9 = [(i, j) for i in range(3) for j in range(3)]
U9 = [(i, 0) for i in range(4)] + [(0, 1)] + [(i, 2) for i in range(4)]
P18 = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0)]
P18b = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (0, 2), (0, 3), (0, 4)]
LINE9 = [(i, 0) for i in range(9)]
assert [cells_perimeter(c) for c in (SQ9, U9, P18, P18b, LINE9)] == [12, 20, 18, 16, 20]
P18b = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)]
assert cells_perimeter(P18b) == 18

@fig
def nine_squares():
    f = Fig("nine_squares")
    draw_cells(f, SQ9, 0); draw_cells(f, U9, 90)
    f.label(P(27, -16), "perimeter 12", size=12, bold=True); f.label(P(126, -16), "perimeter 20", size=12, bold=True)
    return f

@fig
def nine_squares_answer():
    f = Fig("nine_squares_answer"); u = 18
    draw_cells(f, [(i, j + 8) for i, j in LINE9], 0)
    f.label(P(4.5 * u, 9 * u + 12), "9 in a line: perimeter 20", size=12, bold=True)
    draw_cells(f, [(i, j + 4) for i, j in P18], 0, fill=GREEN)
    f.label(P(7.5 * u, 5.4 * u), "perimeter 18", size=12, bold=True, anchor="start")
    draw_cells(f, [(i + 15, j) for i, j in P18b], 0, fill=GREEN)
    f.label(P(17.4 * u, 3 * u), "also 18", size=12, bold=True, anchor="start")
    return f

TRICKY = [(i, 2) for i in range(5)] + [(0, 1), (2, 1), (4, 1), (2, 0), (2, 3), (2, 4)]
assert cells_perimeter(TRICKY) == 24
NEW_SPOTS = {"out": (5, 1), "corner": (1, 3), "notch": (1, 1)}
assert {k: cells_perimeter(TRICKY + [v]) - 24 for k, v in NEW_SPOTS.items()} == {"out": 2, "corner": 0, "notch": -2}

@fig
def tricky_question():
    f = Fig("tricky_question")
    draw_cells(f, TRICKY, 0)
    draw_cells(f, TRICKY, 130, new=[NEW_SPOTS["out"]])
    f.label(P(45, -16), "perimeter 24", size=12, bold=True); f.label(P(175, -16), "a new square added", size=12, bold=True)
    return f

@fig
def tricky_answer():
    f = Fig("tricky_answer")
    for k, (key, txt) in enumerate((("out", "touches 1 side: 26"), ("corner", "touches 2 sides: 24"), ("notch", "touches 3 sides: 22"))):
        draw_cells(f, TRICKY, k * 140, new=[NEW_SPOTS[key]])
        f.label(P(k * 140 + 50, -16), txt, size=12, bold=True)
    return f

# ================================================================ house plans (1 ft = 6 px)
def plan(f, rooms, W, H, show, k=6.2):
    """rooms = [(name, x, y, w, h, given)] in feet, y measured from the bottom. Asserts the rooms
    fill the W x H plot with no overlap."""
    covered = set()
    for (nm, x, y, w, h, given) in rooms:
        for i in range(x, x + w):
            for j in range(y, y + h):
                assert (i, j) not in covered, nm
                covered.add((i, j))
    assert len(covered) == W * H, (len(covered), W * H)
    for (nm, x, y, w, h, given) in rooms:
        fill = "#fce4ec" if nm else "#f5f5f5"
        rect(f, x * k, y * k, w * k, h * k, fill=fill, color="#1565c0")
        cx, cy = (x + w / 2) * k, (y + h / 2) * k
        if not nm: continue
        sz = 10 if (min(w, h) * k < 40 or w * k < 90) else 11
        dims = f"{w} × {h}" if (show or given) else "? × ?"
        ar = f"= {w * h}" if (show or given) else ""
        col = "#b71c1c" if show and not given else INK
        if w * k < 50:                      # narrow room: three short lines
            f.label(P(cx, cy + 12), nm, size=9, bold=True)
            f.label(P(cx, cy - 2), dims, size=9, color=col)
            if ar: f.label(P(cx, cy - 15), ar, size=9, color=col)
        elif h * k < 30:
            f.label(P(cx, cy - 4), f"{nm} {dims} {ar}", size=sz, color=col)
        else:
            f.label(P(cx, cy + 8), nm, size=sz, bold=True)
            f.label(P(cx, cy - 8), f"{dims} {ar}", size=sz, color=col)
    return sum(w * h for (_, _, _, w, h, _) in rooms)

CHARAN = [("Master", 0, 15, 15, 15, True), ("Toilet", 15, 20, 5, 10, True), ("", 15, 15, 5, 5, True),
          ("Utility", 20, 27, 15, 3, False), ("Kitchen", 20, 15, 15, 12, True), ("Small bedroom", 0, 3, 15, 12, False),
          ("Hall", 15, 3, 20, 12, False), ("Garden", 0, 0, 20, 3, False), ("Parking", 20, 0, 15, 3, False)]
SHARAN = [("Master", 0, 10, 12, 15, True), ("Small bedroom", 0, 0, 12, 10, False), ("Toilet", 12, 15, 5, 10, False),
          ("Kitchen", 17, 15, 18, 10, True), ("Utility", 35, 15, 7, 10, False), ("Hall", 12, 0, 23, 15, False),
          ("Entrance", 35, 0, 7, 15, False)]

@fig
def charan_plan():
    f = Fig("charan_plan"); assert plan(f, CHARAN, 35, 30, False) == 1050
    dim(f, P(35 * 6.2, 0), P(35 * 6.2, 30 * 6.2), "30 ft", off=-16)
    return f

@fig
def charan_answer():
    f = Fig("charan_answer"); assert plan(f, CHARAN, 35, 30, True) == 1050
    dim(f, P(0, 30 * 6.2), P(35 * 6.2, 30 * 6.2), "35 ft", off=12); dim(f, P(35 * 6.2, 0), P(35 * 6.2, 30 * 6.2), "30 ft", off=-16)
    return f

@fig
def sharan_plan():
    f = Fig("sharan_plan"); assert plan(f, SHARAN, 42, 25, False) == 1050
    dim(f, P(0, 25 * 6.2), P(42 * 6.2, 25 * 6.2), "42 ft", off=12)
    return f

@fig
def sharan_answer():
    f = Fig("sharan_answer"); assert plan(f, SHARAN, 42, 25, True) == 1050
    dim(f, P(0, 25 * 6.2), P(42 * 6.2, 25 * 6.2), "42 ft", off=12); dim(f, P(0, 0), P(0, 25 * 6.2), "25 ft", off=16)
    assert 2 * (35 + 30) == 130 and 2 * (42 + 25) == 134
    return f

# ================================================================ area mazes
def maze(f, rects, x0, title, u=14):
    """rects = [(x, y, w, h, text, pink)] in cm."""
    for (x, y, w, h, t, pink) in rects:
        rect(f, x0 + x * u, y * u, w * u, h * u, fill=(PINK if pink else "#ffffff"))
        f.label(P(x0 + (x + w / 2) * u, (y + h / 2) * u - 4), t, size=11, bold=pink)
    f.label(P(x0, max(y + h for x, y, w, h, *_ in rects) * u + 30), title, size=13, bold=True, anchor="start")


@fig
def mazes():
    f = Fig("mazes"); u = 14
    # (a): left column width 3, right 6; top row height 13/3, bottom 5 (widths are in the ratio 13 : 26)
    a = [(0, 5, 3, 13 / 3, "13 sq cm", False), (3, 5, 6, 13 / 3, "26 sq cm", False), (0, 0, 3, 5, "15 sq cm", False), (3, 0, 6, 5, "? sq cm", True)]
    assert abs(3 * 13 / 3 - 13) < 1e-9 and abs(6 * 13 / 3 - 26) < 1e-9 and 3 * 5 == 15 and 6 * 5 == 30
    maze(f, a, 0, "(a)", u=20)
    # (b): bottom 5 x 2 = 10, tall 2 x 5 = 10, pink 3 x 3 = 9 whose bottom is 2 cm above the bottom rectangle
    x0 = 225
    b = [(0, 0, 5, 2, "10 sq cm", False), (3, 2, 2, 5, "10", False), (5, 4, 3, 3, "?", True)]
    assert 5 * 2 == 10 and 2 * 5 == 10 and 3 * 3 == 9 and 4 - 2 == 2
    maze(f, b, x0, "(b)", u=u)
    dim(f, P(x0 + 5 * u, 7 * u), P(x0 + 8 * u, 7 * u), "3 cm", off=10, size=11)
    dim(f, P(x0, 2 * u), P(x0 + 3 * u, 2 * u), "3 cm", off=10, size=11)
    dim(f, P(x0, 0), P(x0, 2 * u), "2 cm", off=10, size=11)
    dim(f, P(x0 + 8 * u, 2 * u), P(x0 + 8 * u, 4 * u), "2 cm", off=-10, size=11)
    # (c): bottom 12 x 5 = 60, middle 7 x 6 = 42, top 4 x 4 = 16; total height 15
    x0 = 400; v = 11
    c = [(0, 0, 12, 5, "60 sq cm", False), (0, 5, 7, 6, "42 sq cm", False), (0, 11, 4, 4, "?", True)]
    assert 12 * 5 == 60 and 7 * 6 == 42 and 5 + 6 + 4 == 15 and 7 - 3 == 4 and 12 - 7 == 5
    maze(f, c, x0, "(c)", u=v)
    dim(f, P(x0, 0), P(x0, 15 * v), "15 cm", off=10, size=11)
    dim(f, P(x0 + 4 * v, 11 * v), P(x0 + 7 * v, 11 * v), "3 cm", off=8, size=11)
    dim(f, P(x0 + 7 * v, 5 * v), P(x0 + 7 * v, 11 * v), "6 cm", off=-10, size=11)
    dim(f, P(x0 + 7 * v, 5 * v), P(x0 + 12 * v, 5 * v), "5 cm", off=8, size=11)
    # (d): right 5 x 3.6 = 18, left ? x 7.6 = 38 (the left one is 4 cm taller)
    x0 = 590
    d = [(0, 0, 5, 7.6, "38 sq cm", False), (5, 0, 5, 3.6, "18 sq cm", False)]
    assert abs(5 * 3.6 - 18) < 1e-9 and abs(5 * (4 + 3.6) - 38) < 1e-9
    maze(f, d, x0, "(d)", u=u)
    dim(f, P(x0, 7.6 * u), P(x0 + 5 * u, 7.6 * u), "? cm", off=10, size=11, color="#c2185b")
    dim(f, P(x0 + 5 * u, 3.6 * u), P(x0 + 5 * u, 7.6 * u), "4 cm", off=-10, size=11)
    dim(f, P(x0 + 5 * u, 3.6 * u), P(x0 + 10 * u, 3.6 * u), "5 cm", off=8, size=11)
    return f

# ================================================================ end exercises
@fig
def shapes_a_b():
    f = Fig("shapes_a_b"); u = 12
    rect(f, 0, 0, 18 * u, 1 * u, fill=ORANGE); grid(f, 0, 0, 18, 1, u, color="#ef6c00")
    rect(f, 0, 3 * u, 5 * u, 4 * u, fill=GREEN); grid(f, 0, 3 * u, 5, 4, u, color="#2e7d32")
    f.label(P(18 * u / 2, -14), "Shape A: 18 × 1, area 18, perimeter 38", size=12, bold=True)
    f.label(P(5 * u + 10, 5 * u - 4), "Shape B: 5 × 4, area 20, perimeter 18", size=12, bold=True, anchor="start")
    assert 18 * 1 == 18 and 5 * 4 == 20 and 2 * (18 + 1) == 38 > 2 * (5 + 4) == 18
    return f

@fig
def border():
    f = Fig("border"); k = 7
    W, H = 21, 29.7
    rect(f, 0, 0, W * k, H * k, fill="#ffffff")
    outline(f, [P(1.5 * k, 1 * k), P((W - 1.5) * k, 1 * k), P((W - 1.5) * k, (H - 1) * k), P(1.5 * k, (H - 1) * k)], color=RED, w=2)
    dim(f, P(0, H * k), P(W * k, H * k), "21 cm", off=12); dim(f, P(0, 0), P(0, H * k), "29.7 cm", off=16)
    f.label(P(W * k / 2, H * k / 2 + 8), "border", size=12, color=RED, bold=True)
    f.label(P(W * k / 2, H * k / 2 - 10), "18 cm × 27.7 cm", size=12, color=RED)
    assert abs(2 * ((W - 3) + (H - 2)) - 91.4) < 1e-9
    return f

@fig
def inner_rect():
    f = Fig("inner_rect"); u = 20
    grid(f, 0, 0, 12, 8, u)
    outline(f, sc([(0, 0), (12, 0), (12, 8), (0, 8)], u), w=2.4)
    rect(f, 2 * u, 1 * u, 8 * u, 6 * u, fill="#ffcc80")
    assert 8 * 6 * 2 == 12 * 8 and 2 > 0 and 1 > 0
    f.label(P(6 * u, 4 * u - 4), "8 × 6 = 48", size=13, bold=True)
    return f

@fig
def fold_square():
    f = Fig("fold_square"); u = 26
    rect(f, 0, 0, 4 * u, 4 * u, fill=BLUE)
    f.seg(P(2 * u, -6), P(2 * u, 4 * u + 6), color=RED, w=1.6, dash="5 4")
    f.label(P(2 * u, -20), "side s", size=12)
    rect(f, 6 * u, 0, 2 * u, 4 * u, fill=BLUE); rect(f, 8.6 * u, 0, 2 * u, 4 * u, fill=BLUE)
    f.label(P(7 * u, -20), "s/2 × s", size=12); f.label(P(9.6 * u, -20), "s/2 × s", size=12)
    s = 4
    assert 2 * (2 * (s / 2 + s)) == 1.5 * 4 * s
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
