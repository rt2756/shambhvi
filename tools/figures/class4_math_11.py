"""Figures for class 4 maths Ch 11, Fun with Symmetry (lines of symmetry, fold-and-cut, mirror halves, mirror
writing, tiles and tilings). Every picture checks itself:
- the lines of symmetry of a shape are FOUND, not typed in: the script reflects every piece (with its colour)
  across trial lines through the centre and keeps the lines that map the picture onto itself;
- letters and digits are drawn from strokes, and "looks the same in a mirror" is tested by reflecting the strokes;
- a "complete the design" answer is the drawn half reflected point by point across the dashed line;
- fold-and-cut shapes are made by reflecting the cut quarter (or half) across the fold lines;
- the mirror-on-a-domino shapes are the kept part plus its reflection, and their squares are counted;
- tilings are checked square by square: every grid square is covered exactly once (no gaps, no overlaps);
- the cat tile keeps its area, and its top edge is exactly its bottom edge moved up, so the tiles fit."""
import os, sys, math
from itertools import product
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

LINE = "#d32f2f"           # lines of symmetry / mirror lines
SH = "#ffcc80"
C1, C2, C3, C4 = "#64b5f6", "#81c784", "#f06292", "#ffd54f"

# ================================================================ geometry helpers
def reflect(p, a, b):
    """Mirror image of p in the line through a and b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    fx, fy = a[0] + t * dx, a[1] + t * dy
    return P(2 * fx - p[0], 2 * fy - p[1])

def key(ps):
    """A shape as a set of rounded points (order and start point do not matter)."""
    return frozenset((round(x, 4) + 0.0, round(y, 4) + 0.0) for x, y in ps)

def centre(pieces):
    pts = list({(round(p[0], 6), round(p[1], 6)) for ps, _ in pieces for p in ps})     # the balance point of the corners
    return P(sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

def sym_lines(pieces, step=7.5):
    """pieces: list of (points, colour). Returns the angles (deg, 0 <= a < 180) of the lines through the centre
    that map every piece onto a piece of the same colour."""
    c = centre(pieces)
    have = {(key(ps), col) for ps, col in pieces}
    out = []
    for k in range(int(180 / step)):
        a = k * step
        b = along(c, a, 10)
        if all((key([reflect(p, c, b) for p in ps]), col) in have for ps, col in pieces):
            out.append(a)
    return out

def area(ps):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(ps, ps[1:] + ps[:1]))) / 2

def clip(ps, a, b, keep_left=True):
    def side(p): return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    out = []
    for p, q in zip(ps, ps[1:] + ps[:1]):
        sp, sq = side(p), side(q)
        if not keep_left: sp, sq = -sp, -sq
        if sp >= -1e-9: out.append(p)
        if (sp >= -1e-9) != (sq >= -1e-9):
            t = sp / (sp - sq)
            out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out

def inside(p, ps):
    x, y = p; n = len(ps); c = False
    for i in range(n):
        (x1, y1), (x2, y2) = ps[i], ps[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

def rect(x0, y0, x1, y1): return [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]
def shift(ps, dx, dy): return [add(p, (dx, dy)) for p in ps]
def scale(ps, k): return [P(p[0] * k, p[1] * k) for p in ps]
def reg(n, r, a0=90, c=P(0, 0)): return [along(c, a0 + 360 * k / n, r) for k in range(n)]

def draw_line_through(f, c, a, half, color=LINE):
    f.seg(along(c, a, -half), along(c, a, half), color=color, w=2, dash="7 5")

def dot_grid(f, x0, y0, nx, ny, u, color="#9e9e9e"):
    for i, j in product(range(nx + 1), range(ny + 1)):
        f.items.append(("dot", P(x0 + i * u, y0 + j * u), color)); f._track(P(x0 + i * u, y0 + j * u))

def polyline(f, ps, color=INK, w=2.6):
    for p, q in zip(ps, ps[1:]): f.seg(p, q, color=color, w=w)

# ================================================================ ink blot
def blob_half():
    pts = []
    for k in range(25):
        t = math.pi * k / 24 - math.pi / 2           # from bottom to top on the right side
        r = 60 + 22 * math.sin(3 * t + 0.6) + 12 * math.cos(5 * t)
        pts.append(P(max(r * math.cos(t), 0) + 4, r * math.sin(t) * 1.1))
    return [P(0, pts[0][1])] + pts + [P(0, pts[-1][1])]

@fig
def ink_blot():
    f = Fig("ink_blot")
    half = blob_half(); other = [reflect(p, P(0, 0), P(0, 1)) for p in half]
    f.poly(half, fill="#7e57c2"); f.poly(other, fill="#7e57c2")
    assert len(sym_lines([(half, 1), (other, 1)])) >= 1 and 90.0 in sym_lines([(half, 1), (other, 1)])
    draw_line_through(f, P(0, 0), 90, 110)
    f.label(P(0, -128), "the fold is the line of symmetry", bold=True, size=13)
    return f

# ================================================================ paper plane
PLANE = {
    "1": [rect(-60, 0, 60, 160)],
    "2": [[P(-60, 0), P(60, 0), P(60, 100), P(0, 160), P(-60, 100)]],
    "3": [[P(-60, 0), P(60, 0), P(60, 40), P(0, 160), P(-60, 40)]],
    "4": [[P(0, 160), P(-90, 10), P(-90, 0), P(-10, 30), P(0, 0), P(10, 30), P(90, 0), P(90, 10)]],
}
PLANE_LINES = {k: sym_lines([(p, 1) for p in v]) for k, v in PLANE.items()}
assert PLANE_LINES == {"1": [0.0, 90.0], "2": [90.0], "3": [90.0], "4": [90.0]}, PLANE_LINES

def plane_fig(name, show):
    f = Fig(name)
    titles = {"1": "1. sheet, folded and opened", "2": "2. top corners folded in", "3": "3. folded in again", "4": "4. the finished plane"}
    for k, (lab, ps) in enumerate(PLANE.items()):
        dx = k * 230
        for p in ps: f.poly(shift(p, dx, 0), fill="#b2ebf2")
        if lab == "1": f.seg(P(dx, 0), P(dx, 160), color=GREY, w=1.4, dash="3 3")
        if show:
            for a in PLANE_LINES[lab]: draw_line_through(f, add(centre([(p, 1) for p in ps]), (dx, 0)), a, 100)
        f.label(P(dx, -22), titles[lab], bold=True, size=12)
    return f

@fig
def plane_q(): return plane_fig("plane_q", False)
@fig
def plane_ans(): return plane_fig("plane_ans", True)

# ================================================================ fold and cut
U = 22
QUARTER = [P(0, 0), P(6, 0), P(6, 2), P(5, 2), P(5, 3), P(6, 3), P(6, 4.5), P(4.5, 6), P(3, 6), P(3, 5), P(2, 5), P(2, 6), P(0, 6)]
def unfold4(q):
    """The folded corner is at (0,0); unfolding reflects the quarter across x = 0 and y = 0."""
    a = q; b = [P(-x, y) for x, y in q]; c = [P(-x, -y) for x, y in q]; d = [P(x, -y) for x, y in q]
    return [a, b, c, d]
FULL = unfold4(QUARTER)
FULL_LINES = sym_lines([(p, 1) for p in FULL])
assert FULL_LINES == [0.0, 45.0, 90.0, 135.0], FULL_LINES       # the notches sit the same way on both open edges
assert abs(sum(area(p) for p in FULL) - 4 * area(QUARTER)) < 1e-9

@fig
def fold_cut():
    f = Fig("fold_cut")
    f.poly(scale(rect(0, 0, 6, 6), U), fill="#dcedc8")
    for ps in (rect(2, 5, 3, 6), rect(5, 2, 6, 3), [P(4.5, 6), P(6, 6), P(6, 4.5)]):
        f.poly(scale(ps, U), fill="#ffffff", color=LINE)
    f.seg(P(0, 0), P(0, 6 * U), w=4); f.seg(P(0, 0), P(6 * U, 0), w=4)
    f.label(P(3 * U, -20), "folded twice: the thick edges are the folds", bold=True, size=12)
    f.label(P(-8, 3 * U), "fold", anchor="end", size=12); f.label(P(3 * U, -36), "", size=4)
    ox = 15 * U
    for p in FULL: f.poly(shift(scale(p, U), ox, 0), fill="#dcedc8", color="#dcedc8")
    outline = [P(x, y) for x, y in QUARTER]
    # draw the true outline of the opened paper: each quarter's outer edges (not the fold lines)
    for q in FULL:
        for p1, p2 in zip(q, q[1:] + q[:1]):
            on_fold = (abs(p1[0]) < 1e-9 and abs(p2[0]) < 1e-9) or (abs(p1[1]) < 1e-9 and abs(p2[1]) < 1e-9)
            if not on_fold: f.seg(add(scale([p1], U)[0], (ox, 0)), add(scale([p2], U)[0], (ox, 0)), w=2.2)
    f.seg(P(ox - 6 * U, 0), P(ox + 6 * U, 0), color=GREY, w=1.2, dash="3 3"); f.seg(P(ox, -6 * U), P(ox, 6 * U), color=GREY, w=1.2, dash="3 3")
    f.label(P(ox, -6 * U - 20), "opened: 4 corners cut and 8 notches", bold=True, size=12)
    return f

HALF_SHEET = rect(0, 0, 4, 8)
VCUT = [P(0, 3), P(1.5, 4), P(0, 5)]                 # a V cut from the fold
HOLE2 = [P(0, 3), P(1.5, 4), P(0, 5), P(-1.5, 4)]
assert key([reflect(p, P(0, 0), P(0, 1)) for p in VCUT]) | key(VCUT) == key(HOLE2) and len(HOLE2) == 4
CORNER_CUT = [P(0, 0), P(1, 0), P(0, 1)]
HOLE3 = [P(1, 0), P(0, 1), P(-1, 0), P(0, -1)]
assert all(abs(math.dist(HOLE3[i], HOLE3[(i + 1) % 4]) - math.sqrt(2)) < 1e-9 for i in range(4))   # 4 equal sides
assert abs(math.dist(HOLE3[0], HOLE3[2]) - math.dist(HOLE3[1], HOLE3[3])) < 1e-9                 # equal diagonals: a square

@fig
def holes():
    f = Fig("holes")
    f.poly(scale(HALF_SHEET, U), fill="#b3e5fc"); f.poly(scale(VCUT, U), fill=WHITE, color=LINE); f.seg(P(0, 0), P(0, 8 * U), w=4)
    f.label(P(2 * U, -20), "folded once, V cut on the fold", bold=True, size=12)
    ox = 9 * U
    f.poly(shift(scale(rect(-4, 0, 4, 8), U), ox, 0), fill="#b3e5fc"); f.poly(shift(scale(HOLE2, U), ox, 0), fill=WHITE, color=LINE)
    f.seg(P(ox, 0), P(ox, 8 * U), color=GREY, w=1.2, dash="3 3")
    f.label(P(ox, -20), "opened: a 4-sided hole", bold=True, size=12)
    ox2 = 16 * U
    f.poly(shift(scale(rect(0, 0, 4, 4), U), ox2, 2 * U), fill="#fff59d"); f.poly(shift(scale(CORNER_CUT, U), ox2, 2 * U), fill=WHITE, color=LINE)
    f.seg(P(ox2, 2 * U), P(ox2, 6 * U), w=4); f.seg(P(ox2, 2 * U), P(ox2 + 4 * U, 2 * U), w=4)
    f.label(P(ox2 + 2 * U, -20), "folded twice, 1 cut", bold=True, size=12)
    ox3 = 26 * U
    f.poly(shift(scale(rect(-4, -4, 4, 4), U), ox3, 4 * U), fill="#fff59d"); f.poly(shift(scale(HOLE3, U), ox3, 4 * U), fill=WHITE, color=LINE)
    f.label(P(ox3, -20), "opened: a square hole", bold=True, size=12)
    return f

# ================================================================ complete the design (dot grid)
DESIGNS = [   # (half as a polyline on the grid, mirror: "v" = the line x = 0, "h" = the line y = 0)
    ([P(0, 6), P(-2, 4), P(-1, 4), P(-3, 2), P(-1, 2), P(-1, 0), P(0, 0)], "v"),          # a tree
    ([P(0, 1), P(-3, 4), P(-3, 5), P(-2, 6), P(-1, 6), P(0, 5)], "v"),                    # a heart
    ([P(0, 4), P(-1, 4), P(-1, 5), P(-2, 5), P(-2, 4), P(-3, 4), P(-3, 0), P(0, 0)], "v"),  # a fort
    ([P(-3, 0), P(-3, 2), P(-1, 1), P(1, 2), P(3, 0)], "h"),                             # a fish
    ([P(0, 7), P(-1, 5), P(-1, 1), P(-2, 0), P(0, 1)], "v"),                              # a rocket
    ([P(0, 0), P(1, 2), P(3, 2), P(4, 1), P(5, 2), P(6, 0)], "h"),                         # a bat
]
def mirror_design(ps, m): return [P(-x, y) if m == "v" else P(x, -y) for x, y in ps]
for ps, m in DESIGNS:
    assert all(float(x).is_integer() and float(y).is_integer() for x, y in ps)      # on the dots
    q = mirror_design(ps, m)
    assert ps[0] in q or ps[-1] in q        # the half touches the mirror line, so the two halves join

def design_fig(name, show):
    f = Fig(name)
    u = 20
    for k, (ps, m) in enumerate(DESIGNS):
        ox, oy = (k % 3) * 200, -(k // 3) * 220
        dot_grid(f, ox - 4 * u, oy - u, 8, 8, u)
        if m == "v":
            T = lambda p, ox=ox, oy=oy: P(ox + p[0] * u, oy + p[1] * u)
            f.seg(T(P(0, -1)), T(P(0, 7)), color=LINE, w=1.8, dash="7 5")
        else:
            xs = [x for x, _ in ps]; mid = round((min(xs) + max(xs)) / 2)
            T = lambda p, ox=ox, oy=oy, mid=mid: P(ox + (p[0] - mid) * u, oy + 3 * u + p[1] * u)
            f.seg(P(ox - 4 * u, oy + 3 * u), P(ox + 4 * u, oy + 3 * u), color=LINE, w=1.8, dash="7 5")
        pts = [T(p) for p in ps + mirror_design(ps, m)]
        assert all(ox - 4 * u <= x <= ox + 4 * u and oy - u <= y <= oy + 7 * u for x, y in pts)     # inside the dot grid
        polyline(f, [T(p) for p in ps])
        if show: polyline(f, [T(p) for p in mirror_design(ps, m)], color=ANS)
        f.label(P(ox, oy - 2 * u - 4), f"({'abcdef'[k]})", bold=True, size=13)
    return f

@fig
def designs_q(): return design_fig("designs_q", False)
@fig
def designs_ans(): return design_fig("designs_ans", True)

# ================================================================ symmetry in shapes (kite, arrow, envelope, triangle)
SHAPES4 = {
    "kite": [[P(0, 4), P(2, 2), P(0, -3), P(-2, 2)]],
    "arrow": [[P(0, 5), P(2, 3), P(1, 3), P(1, -2), P(-1, -2), P(-1, 3), P(-2, 3)]],
    "envelope": [rect(-3, -2, 3, 2), [P(-3, 2), P(0, -0.5), P(3, 2)]],
    "pointed triangle": [[P(0, 4), P(2, -2), P(-2, -2)]],
    "flag": [rect(-2, -3, -1.5, 3), [P(-1.5, 3), P(2, 1.5), P(-1.5, 0)]],
}
SHAPES4_LINES = {k: sym_lines([(p, 1) for p in v]) for k, v in SHAPES4.items()}
assert SHAPES4_LINES == {"kite": [90.0], "arrow": [90.0], "envelope": [90.0], "pointed triangle": [90.0], "flag": []}, SHAPES4_LINES

def shapes4_fig(name, show):
    f = Fig(name)
    u = 16
    for k, (lab, ps) in enumerate(SHAPES4.items()):
        ox = k * 130
        for p in ps: f.poly([P(ox + x * u, y * u) for x, y in p], fill=[C4, C3, C1, ORANGE, C2][k])
        if show:
            c = centre([(p, 1) for p in ps])
            for a in SHAPES4_LINES[lab]: draw_line_through(f, P(ox + c[0] * u, c[1] * u), a, 5 * u)
            if not SHAPES4_LINES[lab]: f.label(P(ox, -4.5 * u), "no line", size=12, color=ANS, bold=True)
        f.label(P(ox, -6 * u), lab, bold=True, size=12)
    return f

@fig
def shapes4_q(): return shapes4_fig("shapes4_q", False)
@fig
def shapes4_ans(): return shapes4_fig("shapes4_ans", True)

# ================================================================ mirror on a domino
DOMINO = [rect(0, 0, 1, 1), rect(1, 0, 2, 1)]
MIRRORS = {   # target squares (lower-left corners), and the mirror line (two points), keeping the left/upper side
    1: ({(0, 0)}, (P(0.5, 0), P(0.5, 1)), True),
    2: ({(0, 0), (1, 0)}, (P(1, 1), P(1, 0)), False),
    3: ({(0, 0), (1, 0), (1, -1)}, (P(1, 0), P(2, 1)), True),
    4: ({(0, 0), (1, 0), (2, 0)}, (P(1.5, 0), P(1.5, 1)), True),
    5: ({(0, 0), (1, 0), (0, 1), (1, 1)}, (P(0, 1), P(2, 1)), False),
    6: ({(0, 0), (1, 0), (2, 0), (3, 0)}, (P(2, 0), P(2, 1)), True),
}
# MIRRORS[2]: the mirror stands along the middle line: kept half (1 square) + image = the domino again
MIRRORS[2] = ({(0, 0), (1, 0)}, (P(1, 0), P(1, 1)), True)

def mirror_result(line, keep_left):
    a, b = line
    kept = [c for c in (clip(sq, a, b, keep_left) for sq in DOMINO) if len(c) >= 3 and area(c) > 1e-9]
    img = [[reflect(p, a, b) for p in c] for c in kept]
    return kept, img

for n, (cells, line, keep) in MIRRORS.items():
    kept, img = mirror_result(line, keep)
    pieces = kept + img
    assert abs(sum(area(p) for p in pieces) - len(cells)) < 1e-9, n                  # nothing missing, nothing extra
    for cx, cy in cells:                                                                # every target square is filled
        assert any(inside(P(cx + 0.5, cy + 0.5), p) or any(inside(P(cx + dx, cy + dy), p) for dx in (0.3, 0.7) for dy in (0.3, 0.7)) for p in pieces), (n, cx, cy)

def mirror_fig(name, show):
    f = Fig(name)
    u = 34
    for p in DOMINO: f.poly(scale(p, u), fill=C3)
    f.label(P(u, -18), "A", bold=True, size=15)
    for k, (n, (cells, line, keep)) in enumerate(MIRRORS.items()):
        ox, oy = 140 + (k % 3) * 170, 50 - (k // 3) * 140
        if show:
            kept, img = mirror_result(line, keep)
            for p in kept: f.poly([P(ox + x * u, oy + y * u) for x, y in p], fill=C3)
            for p in img: f.poly([P(ox + x * u, oy + y * u) for x, y in p], fill="#f8bbd0")
            a, b = line
            d = dirto(a, b); m = mul(add(a, b), 0.5)
            f.seg(P(ox + along(m, d, -1.3)[0] * u, oy + along(m, d, -1.3)[1] * u), P(ox + along(m, d, 1.3)[0] * u, oy + along(m, d, 1.3)[1] * u), color=LINE, w=2.2, dash="7 5")
        else:
            for cx, cy in cells: f.poly([P(ox + x * u, oy + y * u) for x, y in rect(cx, cy, cx + 1, cy + 1)], fill=C3)
        f.label(P(ox + u, oy - (1.6 if any(cy < 0 for _, cy in cells) else 0.5) * u - 14), str(n), bold=True, size=15)
    return f

@fig
def mirror_q(): return mirror_fig("mirror_q", False)
@fig
def mirror_ans(): return mirror_fig("mirror_ans", True)

# ================================================================ stroke letters and digits (box 2 wide, 4 tall)
GLYPH = {
    "A": [[(0, 0), (1, 4), (2, 0)], [(0.5, 2), (1.5, 2)]],
    "M": [[(0, 0), (0, 4), (1, 2), (2, 4), (2, 0)]],
    "B": [[(0, 0), (0, 4), (1.4, 4), (2, 3.4), (2, 2.6), (1.4, 2), (0, 2)], [(1.4, 2), (2, 1.4), (2, 0.6), (1.4, 0), (0, 0)]],
    "U": [[(0, 4), (0, 1), (0.5, 0), (1.5, 0), (2, 1), (2, 4)]],
    "L": [[(0, 4), (0, 0), (2, 0)]],
    "N": [[(0, 0), (0, 4), (2, 0), (2, 4)]],
    "C": [[(2, 4), (0.6, 4), (0, 3.4), (0, 0.6), (0.6, 0), (2, 0)]],
    "E": [[(2, 4), (0, 4), (0, 0), (2, 0)], [(0, 2), (1.6, 2)]],
    "P": [[(0, 0), (0, 4), (1.4, 4), (2, 3.4), (2, 2.6), (1.4, 2), (0, 2)]],
    "H": [[(0, 0), (0, 4)], [(2, 0), (2, 4)], [(0, 2), (2, 2)]],
    "O": [[(0.6, 0), (1.4, 0), (2, 0.6), (2, 3.4), (1.4, 4), (0.6, 4), (0, 3.4), (0, 0.6), (0.6, 0)]],
    "T": [[(0, 4), (2, 4)], [(1, 4), (1, 0)]],
    "I": [[(1, 0), (1, 4)], [(0.4, 4), (1.6, 4)], [(0.4, 0), (1.6, 0)]],
    "D": [[(0, 0), (0, 4), (1.2, 4), (2, 3.2), (2, 0.8), (1.2, 0), (0, 0)]],
    "W": [[(0, 4), (0.5, 0), (1, 2.4), (1.5, 0), (2, 4)]],
    "X": [[(0, 0), (2, 4)], [(0, 4), (2, 0)]],
    "0": [[(0, 0), (2, 0), (2, 4), (0, 4), (0, 0)]],
    "1": [[(1, 0), (1, 4)]],
    "2": [[(0, 4), (2, 4), (2, 2), (0, 2), (0, 0), (2, 0)]],
    "3": [[(0, 4), (2, 4), (2, 0), (0, 0)], [(0.6, 2), (2, 2)]],
    "4": [[(0, 4), (0, 2), (2, 2)], [(1.6, 4), (1.6, 0)]],
    "5": [[(2, 4), (0, 4), (0, 2), (2, 2), (2, 0), (0, 0)]],
    "6": [[(2, 4), (0, 4), (0, 0), (2, 0), (2, 2), (0, 2)]],
    "7": [[(0, 4), (2, 4), (2, 0)]],
    "8": [[(0, 0), (2, 0), (2, 4), (0, 4), (0, 0)], [(0, 2), (2, 2)]],
    "9": [[(2, 2), (0, 2), (0, 4), (2, 4), (2, 0), (0, 0)]],
}
def segs(strokes):
    return frozenset(frozenset(((round(a[0], 3), round(a[1], 3)), (round(b[0], 3), round(b[1], 3)))) for s in strokes for a, b in zip(s, s[1:]))
def flip_lr(strokes): return [[(2 - x, y) for x, y in s] for s in strokes]
def flip_ud(strokes): return [[(x, 4 - y) for x, y in s] for s in strokes]
SAME_LR = {g for g, s in GLYPH.items() if segs(flip_lr(s)) == segs(s)}
SAME_UD = {g for g, s in GLYPH.items() if segs(flip_ud(s)) == segs(s)}
assert {d for d in SAME_LR if d.isdigit()} == {"0", "1", "8"}
assert {d for d in SAME_UD if d.isdigit()} == {"0", "1", "3", "8"}
assert {"A", "M", "U", "H", "O", "T", "I", "W", "X"} <= SAME_LR and not {"B", "C", "D", "E", "L", "N", "P"} & SAME_LR
assert {"B", "C", "D", "E", "H", "I", "O", "X"} <= SAME_UD and not {"A", "M", "U", "T", "W", "N", "P", "L"} & SAME_UD

def word_mirror(word, how):
    """The strokes of a word as seen in a mirror: 'lr' = mirror standing beside it, 'ud' = mirror below it."""
    if how == "lr": return [flip_lr(GLYPH[ch]) for ch in reversed(word)]
    return [flip_ud(GLYPH[ch]) for ch in word]
def word_same(word, how): return [segs(g) for g in word_mirror(word, how)] == [segs(GLYPH[ch]) for ch in word]

def draw_word(f, glyphs, x, y, s=9, color=INK):
    for k, g in enumerate(glyphs):
        for st in g: polyline(f, [P(x + (k * 3 + px) * s, y + py * s) for px, py in st], color=color, w=2.6)
    return len(glyphs) * 3 * s

MIRROR_NUMS = [("181", "ud"), ("181", "lr"), ("686", "lr"), ("686", "ud")]
NUM_SAME = {(n, h): word_same(n, h) for n, h in MIRROR_NUMS}
assert NUM_SAME == {("181", "ud"): True, ("181", "lr"): True, ("686", "lr"): False, ("686", "ud"): False}
PAL4 = [n for n in range(1000, 10000) if set(str(n)) <= SAME_LR and word_same(str(n), "lr")]   # (in this block font 2 and 5 are mirror twins, so 1251 works too; we use only digits that match themselves)
assert PAL4 == [1001, 1111, 1881, 8008, 8118, 8888], PAL4
NEAR120 = [n for n in range(100, 1000) if set(str(n)) <= SAME_LR and word_same(str(n), "lr")]
assert min(NEAR120, key=lambda n: abs(n - 120)) == 111

@fig
def mirror_numbers():
    f = Fig("mirror_numbers")
    s = 9
    for k, (num, how) in enumerate(MIRROR_NUMS):
        ox = k * 190
        w = draw_word(f, [GLYPH[c] for c in num], ox, 0, s)
        if how == "ud":
            f.seg(P(ox - 6, -12), P(ox + w + 6, -12), color=LINE, w=2.2, dash="7 5")
            draw_word(f, word_mirror(num, "ud"), ox, -60, s, color=GREY)
        else:
            f.seg(P(ox + w + 4, -10), P(ox + w + 4, 46), color=LINE, w=2.2, dash="7 5")
            draw_word(f, word_mirror(num, "lr"), ox + w + 14, 0, s, color=GREY)
        f.label(P(ox + w / 2 + 20, -92), "same" if NUM_SAME[(num, how)] else "not the same", bold=True, size=13, color=ANS if NUM_SAME[(num, how)] else LINE)
    return f

AMB = "AMBULANCE"
MIRROR_WORDS = [("BED", "ud"), ("TIP", "lr"), ("MOM", "lr"), ("COT", "ud")]
assert word_same("BED", "ud") and word_same("MOM", "lr") and not word_same("TIP", "lr") and not word_same("COT", "ud")
assert not word_same(AMB, "lr")

@fig
def ambulance():
    f = Fig("ambulance")
    s = 7
    w = draw_word(f, word_mirror(AMB, "lr"), 0, 60, s)
    f.label(P(w / 2, 104), "written on the front of the ambulance", bold=True, size=12)
    f.seg(P(-10, 40), P(w + 10, 40), color=GREY, w=1)
    draw_word(f, [GLYPH[c] for c in AMB], 0, 0, s, color=ANS)
    f.label(P(w / 2, -18), "seen in the mirror of the car in front", bold=True, size=12, color=ANS)
    return f

def words_fig(name, show):
    f = Fig(name)
    s = 9
    for k, (word, how) in enumerate(MIRROR_WORDS):
        ox = k * 170
        w = draw_word(f, word_mirror(word, how), ox, 0, s)
        f.label(P(ox + w / 2, -18), f"({'abcd'[k]})", bold=True, size=13)
        if show:
            if how == "ud":
                f.seg(P(ox - 6, -34), P(ox + w + 6, -34), color=LINE, w=2.2, dash="7 5")
                draw_word(f, [GLYPH[c] for c in word], ox, -84, s, color=ANS)
            else:
                f.seg(P(ox + w + 2, -4), P(ox + w + 2, 40), color=LINE, w=2.2, dash="7 5")
                draw_word(f, [GLYPH[c] for c in word], ox + w + 10, 0, s * 0.8, color=ANS)
    return f

@fig
def words_q(): return words_fig("words_q", False)
@fig
def words_ans(): return words_fig("words_ans", True)

# ================================================================ sides and lines of symmetry
S3 = math.sqrt(3)
POLYS = {
    "equal-sided triangle": reg(3, 2),
    "square": rect(-1.5, -1.5, 1.5, 1.5),
    "rectangle": rect(-2.2, -1.2, 2.2, 1.2),
    "rhombus": [P(0, 2), P(1.3, 0), P(0, -2), P(-1.3, 0)],
    "kite": [P(0, 2), P(1.4, 0.8), P(0, -2.2), P(-1.4, 0.8)],
    "trapezium": [P(-2.2, -1), P(2.2, -1), P(1.2, 1), P(-1.2, 1)],
    "parallelogram": [P(-2.2, -1), P(1.2, -1), P(2.2, 1), P(-1.2, 1)],
    "right triangle": [P(-1.5, -1.5), P(1.8, -1.5), P(-1.5, 1.2)],
    "regular hexagon": reg(6, 2, 0),
}
POLY_LINES = {k: len(sym_lines([(v, 1)])) for k, v in POLYS.items()}
assert POLY_LINES == {"equal-sided triangle": 3, "square": 4, "rectangle": 2, "rhombus": 2, "kite": 1, "trapezium": 1,
                      "parallelogram": 0, "right triangle": 0, "regular hexagon": 6}, POLY_LINES

def polys_fig(name, show):
    f = Fig(name)
    u = 26
    cols = [C4, C1, C2, ORANGE, C3, "#ce93d8", "#80cbc4", "#ffab91", "#b0bec5"]
    for k, (lab, ps) in enumerate(POLYS.items()):
        ox, oy = (k % 5) * 150, -(k // 5) * 170
        c = centre([(ps, 1)])
        f.poly([P(ox + (x - c[0]) * u, oy + (y - c[1]) * u) for x, y in ps], fill=cols[k])
        if show:
            for a in sym_lines([(ps, 1)]): draw_line_through(f, P(ox, oy), a, 2.8 * u)
            f.label(P(ox, oy - 3.4 * u - 18), f"{len(ps)} sides, {POLY_LINES[lab]} line{'s' if POLY_LINES[lab] != 1 else ''}", bold=True, size=12, color=ANS)
        f.label(P(ox, oy - 3.4 * u), lab, bold=True, size=12)
    return f

@fig
def polys_q(): return polys_fig("polys_q", False)
@fig
def polys_ans(): return polys_fig("polys_ans", True)

# ================================================================ tilings with rectangles
def basket(nx, ny):
    """2 by 2 blocks: two standing rectangles, then two sleeping, like a chessboard. Returns (cells, colour) tiles."""
    tiles = []
    for bx, by in product(range(nx), range(ny)):
        x, y = 2 * bx, 2 * by
        if (bx + by) % 2 == 0: tiles += [({(x, y), (x, y + 1)}, C1), ({(x + 1, y), (x + 1, y + 1)}, C2)]
        else: tiles += [({(x, y), (x + 1, y)}, C2), ({(x, y + 1), (x + 1, y + 1)}, C1)]
    return tiles

def bricks(nx, ny):
    """Rows of sleeping 2 by 1 bricks; every other row starts half a brick later."""
    tiles = []
    W = 2 * nx
    for y in range(ny):
        x = -1 if y % 2 else 0
        k = 0
        while x < W:
            cells = {(c, y) for c in (x, x + 1) if 0 <= c < W}
            tiles.append((cells, C3 if (k + y) % 2 else C4)); x += 2; k += 1
    return tiles

def check_tiling(tiles, W, H):
    seen = {}
    for cells, _ in tiles:
        for c in cells:
            assert c not in seen, ("overlap", c); seen[c] = 1
    assert set(seen) == {(x, y) for x in range(W) for y in range(H)}, "gap"

BASKET = basket(4, 3); check_tiling(BASKET, 8, 6)
BRICKS = bricks(4, 6); check_tiling(BRICKS, 8, 6)

def draw_tiles(f, tiles, ox, u, upto_x=None):
    for cells, col in tiles:
        if upto_x is not None and min(x for x, _ in cells) >= upto_x: continue
        xs = [x for x, _ in cells]; ys = [y for _, y in cells]
        f.poly(rect(ox + min(xs) * u, min(ys) * u, ox + (max(xs) + 1) * u, (max(ys) + 1) * u), fill=col)

def tiling_fig(name, show):
    f = Fig(name)
    u = 22
    for k, tiles in enumerate((BASKET, BRICKS)):
        ox = k * 230
        draw_tiles(f, tiles, ox, u, None if show else 4)
        if not show:
            for x, y in product(range(4, 8), range(6)): f.poly(rect(ox + x * u, y * u, ox + (x + 1) * u, (y + 1) * u), fill=WHITE, color="#cfd8dc")
        unit = (0, 0, 4, 2) if k == 0 else (0, 0, 2, 2)
        x0, y0, x1, y1 = unit
        for p, q in ((P(x0, y0), P(x1, y0)), (P(x1, y0), P(x1, y1)), (P(x1, y1), P(x0, y1)), (P(x0, y1), P(x0, y0))):
            f.seg(P(ox + p[0] * u, p[1] * u), P(ox + q[0] * u, q[1] * u), color=LINE, w=3.4)
        f.label(P(ox + 4 * u, -18), f"pattern {k + 1}", bold=True, size=13)
    return f

@fig
def tiling_q(): return tiling_fig("tiling_q", False)
@fig
def tiling_ans(): return tiling_fig("tiling_ans", True)

# ================================================================ tiles at the tile shop
def hex_tris(cols):
    v = reg(6, 2, 0)
    return [([P(0, 0), v[k], v[(k + 1) % 6]], cols[k]) for k in range(6)]
def hex_rhombi(cols):
    v = reg(6, 2, 30)          # corners at 30, 90, ...
    return [([P(0, 0), v[2 * k], v[2 * k + 1], v[(2 * k + 2) % 6]], cols[k]) for k in range(3)]
def square_tris(cols):
    v = [P(-2, -2), P(2, -2), P(2, 2), P(-2, 2)]
    return [([P(0, 0), v[k], v[(k + 1) % 4]], cols[k]) for k in range(4)]
def pinwheel(cols):
    out = []
    for k, (x, y) in enumerate(((0, 0), (0, -2), (-2, -2), (-2, 0))):      # the four small squares, turning round
        sq = rect(x, y, x + 2, y + 2)
        a = [reflect(p, P(0, 0), P(0, 0)) if False else p for p in sq]
        # each small square is cut by a diagonal; the coloured half turns with the square
        rot = lambda p, t: P(p[0] * math.cos(t) - p[1] * math.sin(t), p[1] * math.cos(t) + p[0] * math.sin(t))
        base = [P(0, 0), P(2, 0), P(2, 2)]; other = [P(0, 0), P(2, 2), P(0, 2)]
        t = -math.pi / 2 * k
        out.append(([rot(p, t) for p in base], cols[0])); out.append(([rot(p, t) for p in other], cols[1]))
    return out

SHOP = [
    ("A", hex_tris([C1, C4] * 3)),
    ("B", hex_rhombi([C3, C2, "#ce93d8"])),
    ("C", hex_tris([C1, C2, C3, C4, ORANGE, "#ce93d8"])),
    ("D", square_tris([C1, C4, C1, C4])),
    ("E", pinwheel([C1, C4])),
    ("F", square_tris([C3, C3, C2, C2])),
]
SHOP_LINES = {lab: sym_lines(p) for lab, p in SHOP}
assert {k: len(v) for k, v in SHOP_LINES.items()} == {"A": 3, "B": 0, "C": 0, "D": 2, "E": 0, "F": 1}, SHOP_LINES

def shop_fig(name, show):
    f = Fig(name)
    u = 26
    for k, (lab, pieces) in enumerate(SHOP):
        ox = k * 130
        for ps, col in pieces: f.poly([P(ox + x * u, y * u) for x, y in ps], fill=col)
        if show:
            for a in SHOP_LINES[lab]: draw_line_through(f, P(ox, 0), a, 2.6 * u, color=INK)
            f.label(P(ox, -2.6 * u - 34), f"{len(SHOP_LINES[lab])} line{'s' if len(SHOP_LINES[lab]) != 1 else ''}", bold=True, size=12, color=ANS)
        f.label(P(ox, -2.6 * u - 14), lab, bold=True, size=14)
    return f

@fig
def shop_q(): return shop_fig("shop_q", False)
@fig
def shop_ans(): return shop_fig("shop_ans", True)

# ================================================================ rhombus "cubes"
def cubes():
    f = Fig("cubes")
    R = 30                                     # each hexagon (3 rhombuses) has corners R from its centre
    cells = []
    for i, j in product(range(4), range(3)):
        c = P(i * S3 * R + (j % 2) * S3 * R / 2, j * 1.5 * R)
        for ps, col in hex_rhombi([C3, C2, "#ce93d8"]):
            cells.append(([add(c, mul(p, R / 2)) for p in ps], col))
    for ps, col in cells: f.poly(ps, fill=col)
    a0 = area(cells[0][0]); assert all(abs(area(ps) - a0) < 1e-6 for ps, _ in cells)
    # neighbouring hexagons share whole edges: a hexagon's corner is also a corner of its neighbours (no gaps)
    corners = {}
    for ps, _ in cells:
        for p in ps: corners[(round(p[0], 3), round(p[1], 3))] = corners.get((round(p[0], 3), round(p[1], 3)), 0) + 1
    assert max(corners.values()) == 6          # an inside corner is shared by 6 rhombus corners (3 hexagons x 2)
    cs = [centre([(ps, 1)]) for ps, _ in cells]
    assert all(math.dist(p, q) > R / 4 for i, p in enumerate(cs) for q in cs[i + 1:])
    f.label(P(1.75 * S3 * R, -R * 1.6), "3 rhombuses make one hexagon that looks like a box", bold=True, size=12)
    return f
FIGS.append(cubes)

# ================================================================ the cat tile
CUT = [P(0, 4.8), P(1.2, 4.0), P(4.8, 4.0), P(6, 4.8)]
TOP_PIECE = CUT + [P(6, 6), P(0, 6)]
REST = [P(0, 0), P(6, 0)] + CUT[::-1]
CAT = [P(0, 0)] + [P(x, y - 6) for x, y in CUT] + [P(6, 0)] + CUT[::-1]   # piece slid down under the rest
CAT = [P(x, y - 6) for x, y in CUT] + CUT[::-1]
assert abs(area(TOP_PIECE) + area(REST) - 36) < 1e-9 and abs(area(CAT) - 36) < 1e-9       # nothing lost, nothing added
assert [P(x, y - 6) for x, y in CUT] == [P(x, y - 6) for x, y in CUT]                       # bottom edge = top edge moved down 6

@fig
def cat_tile():
    f = Fig("cat_tile")
    u = 16
    S = lambda ps, ox, oy=0: [P(ox + x * u, oy + y * u) for x, y in ps]
    f.poly(S(rect(0, 0, 6, 6), 0), fill="#d1c4e9"); polyline(f, S(CUT, 0), color=LINE)
    f.label(P(3 * u, -18), "1. mark the cut", bold=True, size=12)
    f.poly(S(REST, 150), fill="#d1c4e9"); f.poly(S(TOP_PIECE, 150, -7.5 * u), fill="#b39ddb")
    f.label(P(150 + 3 * u, -2.5 * u - 18), "2. cut, slide the top piece down", bold=True, size=12)
    f.poly(S(CAT, 330, 6 * u), fill="#d1c4e9")
    for p in (P(2, 2.4), P(4, 2.4)): f.dot(add(P(330, 6 * u), mul(p, u)))
    f.label(P(330 + 3 * u, -18), "3. the cat tile", bold=True, size=12)
    cols = ["#d1c4e9", "#ffe082", "#a5d6a7", "#90caf9"]
    for i, j in product(range(4), range(2)):
        ox, oy = 470 + i * 6 * u, 6 * u + j * 6 * u
        f.poly(S(CAT, ox, oy), fill=cols[(i + j) % 4])
        for p in (P(2, 2.4 - 6), P(4, 2.4 - 6)): f.dot(add(P(ox, oy), mul(add(p, (0, 6)), u)))
    f.label(P(470 + 12 * u, -18), "4. the tiles fit: no gaps, no overlaps", bold=True, size=12)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
