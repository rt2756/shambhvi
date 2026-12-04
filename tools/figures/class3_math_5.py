"""Figures for class 3 maths Ch 5, Fun with Shapes. Every counting answer is computed from the drawing
itself: count_shapes() finds all the points where drawn lines end or cross, joins two points only when a
drawn line runs between them, and counts the triangles, rectangles and squares that can be traced along
drawn lines. Corner counts and square corners are computed from each polygon's vertices; grid puzzles
(largest rectangle, torn rectangles) are counted cell by cell."""
import os, sys, math
from itertools import combinations
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLU, GRN, YEL, ORG, PUR, TEAL = "#e53935", "#42a5f5", "#66bb6a", "#fdd835", "#fb8c00", "#8e24aa", "#26a69a"
U = 40  # one grid unit in the drawing

# ---------------------------------------------------------------- the shape counter
EPS = 1e-6
def _inter(a, b, c, d):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = a, b, c, d
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < EPS: return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / den
    if -EPS <= t <= 1 + EPS and -EPS <= u <= 1 + EPS:
        return (round(x1 + t * (x2 - x1), 6), round(y1 + t * (y2 - y1), 6))
    return None

def _on(p, a, b):
    """p lies on segment ab."""
    cross = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    if abs(cross) > 1e-4: return False
    return min(a[0], b[0]) - EPS <= p[0] <= max(a[0], b[0]) + EPS and min(a[1], b[1]) - EPS <= p[1] <= max(a[1], b[1]) + EPS

def merge(segs):
    """Join segments that lie on one straight line and touch or overlap (two sticks end to end = one line)."""
    segs = [(tuple(map(float, a)), tuple(map(float, b))) for a, b in segs]
    changed = True
    while changed:
        changed = False
        for i, j in combinations(range(len(segs)), 2):
            (a, b), (c, d) = segs[i], segs[j]
            if _on(c, a, b) or _on(d, a, b) or _on(a, c, d) or _on(b, c, d):
                cr1 = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
                if abs(cr1) < 1e-4:
                    ps = sorted([a, b, c, d]); segs[i] = (ps[0], ps[-1]); del segs[j]; changed = True; break
    return segs

def count_shapes(segs):
    segs = merge(segs)
    pts = set()
    for a, b in segs: pts.add((round(a[0], 6), round(a[1], 6))); pts.add((round(b[0], 6), round(b[1], 6)))
    for (a, b), (c, d) in combinations(segs, 2):
        p = _inter(a, b, c, d)
        if p: pts.add(p)
    pts = sorted(pts)
    def joined(p, q): return any(_on(p, a, b) and _on(q, a, b) for a, b in segs)
    J = {(p, q): joined(p, q) for p, q in combinations(pts, 2)}
    def j(p, q): return J.get((p, q)) if (p, q) in J else J.get((q, p))
    def col(p, q, r): return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) < 1e-4
    tri = sum(1 for p, q, r in combinations(pts, 3) if j(p, q) and j(q, r) and j(p, r) and not col(p, q, r))
    rect = sq = 0
    xs = sorted({p[0] for p in pts}); ys = sorted({p[1] for p in pts}); S = set(pts)
    for x1, x2 in combinations(xs, 2):
        for y1, y2 in combinations(ys, 2):
            c = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
            if all(q in S for q in c) and all(j(c[i], c[(i + 1) % 4]) for i in range(4)):
                rect += 1; sq += abs((x2 - x1) - (y2 - y1)) < EPS
    return {"triangles": tri, "rectangles": rect, "squares": sq}

def draw_segs(f, segs, color=INK, w=2.4):
    for a, b in segs: f.seg(P(a[0] * U, a[1] * U), P(b[0] * U, b[1] * U), color=color, w=w)

def poly(f, pts, fill, color=INK):
    f.poly([P(x * U, y * U) for x, y in pts], fill=fill, color=color)

def corners(pts):
    """(number of corners, number of square corners) of a polygon given in order."""
    n, sq = len(pts), 0
    for i in range(n):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        v1, v2 = (a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1])
        if abs(v1[0] * v2[0] + v1[1] * v2[1]) < 1e-6: sq += 1
    return n, sq

def disc(f, c, r, fill, color=INK):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * i / 36), c[1] + r * math.sin(2 * math.pi * i / 36)) for i in range(36)], fill=fill, color=color)

def dots(f, nx, ny, x0=0, y0=0):
    for i in range(nx):
        for k in range(ny): f.dot(P((x0 + i) * U, (y0 + k) * U), color=HELP)

# ---------------------------------------------------------------- rangoli with dots
RANGOLI = {"squares": [(0, 0), (4, 0), (0, 4), (4, 4)], "triangles": [((2, 0), "up"), ((2, 4), "down")],
           "circles": [(1, 1), (3, 1), (1, 3), (3, 3), (2, 1), (1, 2), (3, 2), (2, 3)], "diamond": (2, 2)}
@fig
def rangoli():
    f = Fig("rangoli"); dots(f, 6, 6)
    for x, y in RANGOLI["squares"]: poly(f, [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], ORG)
    for (x, y), d in RANGOLI["triangles"]:
        pts = [(x, y + 1), (x + 1, y + 1), (x + 0.5, y)] if d == "up" else [(x, y), (x + 1, y), (x + 0.5, y + 1)]
        poly(f, pts, GRN)
    for x, y in RANGOLI["circles"]: disc(f, P((x + 0.5) * U, (y + 0.5) * U), 0.42 * U, BLU)
    x, y = RANGOLI["diamond"]
    poly(f, [(x + 0.5, y - 0.3), (x + 1.3, y + 0.5), (x + 0.5, y + 1.3), (x - 0.3, y + 0.5)], YEL)
    assert len(RANGOLI["circles"]) == 8 and len(RANGOLI["squares"]) + len(RANGOLI["triangles"]) + 1 == 7
    return f

# ---------------------------------------------------------------- boxes and rectangles
@fig
def box_net():
    """A flattened cuboid box (2 x 3 x 1): six rectangles."""
    f = Fig("box_net"); faces = [(1, 0, 3, 1), (1, 1, 3, 2), (1, 3, 3, 1), (1, 4, 3, 2), (0, 1, 1, 2), (4, 1, 1, 2)]
    cols = [YEL, BLU, YEL, BLU, PINK, PINK]
    for (x, y, w, h), c in zip(faces, cols): poly(f, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], c)
    assert len(faces) == 6 and sorted((w, h) for _, _, w, h in faces) == [(1, 2), (1, 2), (3, 1), (3, 1), (3, 2), (3, 2)]
    return f

@fig
def matchbox_faces():
    """Tracing a matchbox: three different rectangles, two of each."""
    f = Fig("matchbox_faces"); x = 0
    for (w, h), c, lab in (((4, 2.5), YEL, "top and bottom"), ((4, 1), ORG, "two long sides"), ((2.5, 1), PINK, "two short ends")):
        poly(f, [(x, 0), (x + w, 0), (x + w, h), (x, h)], c)
        f.label(P((x + w / 2) * U, -14), lab, size=12, bold=True)
        x += w + 0.6
    return f

RECT_SEGS = [((0, 0), (8, 0)), ((8, 0), (8, 5)), ((8, 5), (0, 5)), ((0, 5), (0, 0)),
             ((2, 0), (2, 5)), ((5, 0), (5, 5)), ((0, 1.5), (2, 1.5)), ((5, 3.5), (8, 3.5))]
@fig
def rect_count():
    f = Fig("rect_count"); poly(f, [(0, 0), (8, 0), (8, 5), (0, 5)], "#bbdefb"); draw_segs(f, RECT_SEGS)
    assert count_shapes(RECT_SEGS)["rectangles"] == 10
    return f

SQ_SEGS = [((0, 0), (3, 0)), ((3, 0), (3, 3)), ((3, 3), (0, 3)), ((0, 3), (0, 0)),
           ((1, 3), (1, 1)), ((0, 2), (2, 2)), ((1, 1), (3, 1)), ((2, 2), (2, 0))]
@fig
def square_count():
    f = Fig("square_count"); poly(f, [(0, 0), (3, 0), (3, 3), (0, 3)], "#e1f5fe"); draw_segs(f, SQ_SEGS, color="#1565c0")
    c = count_shapes(SQ_SEGS); assert c["squares"] == 6, c
    return f

# complete a rectangle / square from two given sides, on dots
def complete(name, given, full, nx=12, ny=8):
    f = Fig(name); dots(f, nx, ny)
    if full: poly(f, full, "#fff59d", color=ASK)
    for a, b in given: f.seg(P(a[0] * U, a[1] * U), P(b[0] * U, b[1] * U), w=3)
    return f
CR_GIVEN = [((1, 6), (1, 4)), ((1, 6), (4, 6)), ((6, 3), (8, 5)), ((8, 5), (11, 2))]
CR_FULL1 = [(1, 6), (4, 6), (4, 4), (1, 4)]
CR_FULL2 = [(6, 3), (8, 5), (11, 2), (9, 0)]
@fig
def rect_complete_q(): return complete("rect_complete_q", CR_GIVEN, None)
@fig
def rect_complete_ans():
    f = complete("rect_complete_ans", CR_GIVEN, None)
    for full in (CR_FULL1, CR_FULL2):
        poly(f, full, "#fff59d", color=ASK); n, s = corners(full); assert n == 4 and s == 4
    for a, b in CR_GIVEN: f.seg(P(a[0] * U, a[1] * U), P(b[0] * U, b[1] * U), w=3)
    return f

@fig
def rect_around():
    f = Fig("rect_around"); dots(f, 9, 7)
    for k, c in ((3, "#c8e6c9"), (2, "#fff9c4"), (1, "#ffe0b2"), (0, WHITE)):
        poly(f, [(3 - k, 3 - k), (5 + k, 3 - k), (5 + k, 4 + k), (3 - k, 4 + k)], c, color=INK if k == 0 else ASK)
    return f

SQ_GIVEN = [((1, 1), (1, 4)), ((1, 4), (4, 4)), ((7, 3), (9, 5)), ((9, 5), (11, 3))]
@fig
def sq_complete_q(): return complete("sq_complete_q", SQ_GIVEN, None, 13, 7)
@fig
def sq_complete_ans():
    f = complete("sq_complete_ans", SQ_GIVEN, None, 13, 7)
    for full in ([(1, 1), (1, 4), (4, 4), (4, 1)], [(7, 3), (9, 5), (11, 3), (9, 1)]):
        poly(f, full, "#fff59d", color=ASK)
        d = [math.dist(full[i], full[(i + 1) % 4]) for i in range(4)]
        assert corners(full)[1] == 4 and max(d) - min(d) < 1e-9
    for a, b in SQ_GIVEN: f.seg(P(a[0] * U, a[1] * U), P(b[0] * U, b[1] * U), w=3)
    return f

# shapes made of squares (cells), counted up to turning and flipping
def canon(cells):
    best = None
    for flip in (False, True):
        cs = [(-x, y) if flip else (x, y) for x, y in cells]
        for _ in range(4):
            cs = [(y, -x) for x, y in cs]
            mx, my = min(x for x, _ in cs), min(y for _, y in cs)
            t = tuple(sorted((x - mx, y - my) for x, y in cs))
            best = t if best is None or t < best else best
    return best
def polyominoes(n):
    shapes = {canon([(0, 0)])}
    for _ in range(n - 1):
        new = set()
        for s in shapes:
            for x, y in s:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    c = (x + dx, y + dy)
                    if c not in s: new.add(canon(list(s) + [c]))
        shapes = new
    return sorted(shapes)
@fig
def square_shapes():
    f = Fig("square_shapes"); x0 = 0; cols = [BLU, GRN, ORG, PUR, PINK, YEL, TEAL, RED]
    counts = []
    for n in (2, 3, 4):
        sh = polyominoes(n); counts.append(len(sh))
        f.label(P(x0 * U, 1.4 * U), f"{n} squares: {len(sh)}", anchor="start", bold=True, size=13)
        for k, s in enumerate(sh):
            w = max(x for x, _ in s) + 1
            for x, y in s: poly(f, [(x0 + x, -y), (x0 + x + 1, -y), (x0 + x + 1, -y + 1), (x0 + x, -y + 1)], cols[k])
            x0 += w + 1
        x0 += 1
    assert counts == [1, 2, 5]
    return f

WHICH = [("A", [(0, 0), (3, 0), (3, 2), (0, 2)], True), ("B", [(0, 0), (3, 0), (2.4, 1.6), (0.6, 1.6)], False),
         ("C", [(0, 0), (2, 0), (2, 2), (0, 2)], True), ("D", [(0, 0), (2.5, 0), (3.3, 1.6), (0.8, 1.6)], False),
         ("E", [(1, 0), (3, 1), (2.4, 2.2), (0.4, 1.2)], True), ("F", [(1, 0), (2, 1.2), (1, 2.4), (0, 1.2)], False)]
@fig
def which_rect():
    f = Fig("which_rect"); x0 = 0
    for lab, pts, is_rect in WHICH:
        poly(f, [(x0 + x, y) for x, y in pts], "#ffcc80")
        f.label(P((x0 + 1.4) * U, -0.6 * U), lab, bold=True)
        assert (corners(pts)[1] == 4) == is_rect, lab
        x0 += 4
    return f

# ---------------------------------------------------------------- corners
@fig
def corner_strips():
    f = Fig("corner_strips")
    for k, (ang, lab) in enumerate(((45, "less than a square corner"), (90, "square corner"), (135, "more than a square corner"))):
        x0 = k * 5.5 * U
        f.seg(P(x0, 0), P(x0 + 3 * U, 0), color="#e65100", w=7)
        a = math.radians(ang)
        f.seg(P(x0, 0), P(x0 + 2.6 * U * math.cos(a), 2.6 * U * math.sin(a)), color="#e65100", w=7)
        f.label(P(x0 + 1.5 * U, -0.6 * U), lab, size=12)
    return f

MARK = [("A", [(0, 0), (2, 0), (2, 2), (0, 2)]), ("B", [(1, 0), (2, 1.6), (1, 2.4), (0, 1.6)]),
        ("C", [(1, 0), (2, 1.5), (1, 3), (0, 1.5)]), ("D", [(0.4, 0), (1.6, 0), (2, 1.3), (1, 2.1), (0, 1.3)]),
        ("E", [(1, 0), (2, 1), (1, 2), (0, 1)]), ("F", [(0, 0), (1.5, 0), (1.5, 3), (0, 3)])]
def mark(name, show):
    f = Fig(name); x0 = 0; total = {}
    for lab, pts in MARK:
        poly(f, [(x0 + x, y) for x, y in pts], "#ce93d8")
        f.label(P((x0 + 1) * U, -0.6 * U), lab, bold=True)
        n, s = corners(pts); total[lab] = s
        if show:
            for i in range(len(pts)):
                a, b, c = pts[i - 1], pts[i], pts[(i + 1) % len(pts)]
                v1 = (a[0] - b[0], a[1] - b[1]); v2 = (c[0] - b[0], c[1] - b[1])
                if abs(v1[0] * v2[0] + v1[1] * v2[1]) < 1e-6:
                    l1, l2 = math.hypot(*v1), math.hypot(*v2); s_ = 0.3
                    p1 = (b[0] + v1[0] / l1 * s_, b[1] + v1[1] / l1 * s_); p2 = (b[0] + v2[0] / l2 * s_, b[1] + v2[1] / l2 * s_)
                    q = (p1[0] + p2[0] - b[0], p1[1] + p2[1] - b[1])
                    for u, v in ((p1, q), (q, p2)): f.seg(P((x0 + u[0]) * U, u[1] * U), P((x0 + v[0]) * U, v[1] * U), color=ASK, w=2.4)
        x0 += 3
    assert total == {"A": 4, "B": 0, "C": 0, "D": 0, "E": 4, "F": 4}, total
    return f
@fig
def mark_corners_q(): return mark("mark_corners_q", False)
@fig
def mark_corners_ans(): return mark("mark_corners_ans", True)

OCT = [(round(math.cos(math.pi / 2 - k * math.pi / 4), 9), round(math.sin(math.pi / 2 - k * math.pi / 4), 9)) for k in range(8)]
def squares_on(points):
    out = []
    for q in combinations(range(len(points)), 4):
        ps = [points[i] for i in q]; c = (sum(p[0] for p in ps) / 4, sum(p[1] for p in ps) / 4)
        ps.sort(key=lambda p: math.atan2(p[1] - c[1], p[0] - c[0]))
        d = [math.dist(ps[i], ps[(i + 1) % 4]) for i in range(4)]
        if max(d) - min(d) < 1e-6 and abs(math.dist(ps[0], ps[2]) - math.dist(ps[1], ps[3])) < 1e-6: out.append(ps)
    return out
def octagon(name, show):
    f = Fig(name); R = 2.2
    if show:
        for ps, c in zip(squares_on(OCT), (ASK, GIVEN)):
            pts = [P(x * R * U, y * R * U) for x, y in ps]
            for i in range(4): f.seg(pts[i], pts[(i + 1) % 4], color=c, w=2.6)
    for x, y in OCT: disc(f, P(x * R * U, y * R * U), 5, INK)
    assert len(squares_on(OCT)) == 2
    return f
@fig
def dots8_q(): return octagon("dots8_q", False)
@fig
def dots8_ans(): return octagon("dots8_ans", True)

BOAT = {"mast": [(4.6, 1), (5.1, 1), (5.1, 7), (4.6, 7)], "flag": [(5.1, 7), (6.6, 6.6), (5.1, 6.2)],
        "left sail": [(4.6, 2.6), (4.6, 5.8), (2.6, 2.6)], "right sail": [(5.1, 6.0), (5.1, 1.0), (6.9, 1.0)],
        "hull": [(2, 1), (8, 1), (7, 0), (3, 0)]}
BOAT_COLS = {"mast": YEL, "flag": "#ffeb3b", "left sail": "#ec407a", "right sail": BLU, "hull": "#a1887f"}
@fig
def boat():
    f = Fig("boat")
    for k in ("hull", "left sail", "right sail", "mast", "flag"): poly(f, BOAT[k], BOAT_COLS[k])
    n = sum(corners(p)[0] for p in BOAT.values()); s = sum(corners(p)[1] for p in BOAT.values())
    assert (n, s) == (17, 6), (n, s)
    return f

@fig
def stick_squares():
    f = Fig("stick_squares")
    def stick(a, b):
        f.seg(P(a[0] * U, a[1] * U), P(b[0] * U, b[1] * U), color="#d7a86e", w=6); f.dot(P(b[0] * U, b[1] * U), color="#8d2c1e")
    ten = [((0, 0), (1, 0)), ((1, 0), (2, 0)), ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((2, 0), (2, 1)), ((0, 1), (1, 1)),
           ((1, 1), (2, 1)), ((0, 1), (0, 2)), ((1, 1), (1, 2)), ((0, 2), (1, 2))]
    twelve = [((a[0] + 4, a[1]), (b[0] + 4, b[1])) for a, b in ten + [((2, 1), (2, 2)), ((1, 2), (2, 2))]]
    for a, b in ten + twelve: stick(a, b)
    assert len(ten) == 10 and count_shapes(ten)["squares"] == 3
    assert len(twelve) == 12 and count_shapes(twelve)["squares"] == 5
    f.label(P(1 * U, -0.6 * U), "10 sticks: 3 squares", size=12, bold=True)
    f.label(P(5 * U, -0.6 * U), "12 sticks: 5 squares", size=12, bold=True)
    return f

# ---------------------------------------------------------------- triangles
TRI_A = [((0, 0), (4, 0)), ((4, 0), (4, 4)), ((4, 4), (0, 4)), ((0, 4), (0, 0)), ((0, 0), (4, 4)), ((0, 4), (4, 0))]
TRI_B = [((0, 0), (4, 0)), ((4, 0), (4, 4)), ((4, 4), (0, 4)), ((0, 4), (0, 0)),
         ((2, 0), (4, 2)), ((4, 2), (2, 4)), ((2, 4), (0, 2)), ((0, 2), (2, 0)), ((0, 2), (4, 2))]
@fig
def tri_rangoli():
    f = Fig("tri_rangoli")
    poly(f, [(0, 0), (4, 0), (4, 4), (0, 4)], "#fff59d"); draw_segs(f, TRI_A, color="#c62828")
    off = [((a[0] + 6, a[1]), (b[0] + 6, b[1])) for a, b in TRI_B]
    poly(f, [(6, 0), (10, 0), (10, 4), (6, 4)], "#b3e5fc"); poly(f, [(8, 0), (10, 2), (8, 4), (6, 2)], "#f8bbd0")
    draw_segs(f, off, color="#c62828")
    f.label(P(2 * U, -0.6 * U), "(a)", bold=True); f.label(P(8 * U, -0.6 * U), "(b)", bold=True)
    assert count_shapes(TRI_A)["triangles"] == 8 and count_shapes(TRI_B)["triangles"] == 6, (count_shapes(TRI_A), count_shapes(TRI_B))
    return f

@fig
def circle4():
    f = Fig("circle4"); R = 1.6
    import itertools
    f.circle(P(0, 0), R * U, color=INK, w=1.6)
    pts = [(0, R), (R, 0), (0, -R), (-R, 0)]
    for x, y in pts: disc(f, P(x * U, y * U), 5, INK)
    tris = list(itertools.combinations(pts, 3)); assert len(tris) == 4
    return f
@fig
def circle4_ans():
    f = Fig("circle4_ans"); R = 1.2; pts = [(0, R), (R, 0), (0, -R), (-R, 0)]
    for k, t in enumerate(combinations(range(4), 3)):
        x0 = k * 3.2
        f.circle(P(x0 * U, 0), R * U, color=HELP, w=1.2)
        poly(f, [(x0 + pts[i][0], pts[i][1]) for i in t], "#ffcc80", color=ASK)
    return f

def tri_pts():
    s3 = math.sqrt(3)
    return {"T": (1, s3), "L": (0.5, s3 / 2), "R": (1.5, s3 / 2), "A": (0, 0), "M": (1, 0), "B": (2, 0)}
STICK_Q = [("A", "L"), ("L", "T"), ("T", "R"), ("R", "B"), ("B", "M"), ("M", "A")]
STICK_A = [("A", "L"), ("L", "T"), ("T", "R"), ("L", "R"), ("M", "A"), ("L", "M")]
def stick_tri(name, sticks, moved=()):
    f = Fig(name); p = tri_pts(); k = 1.6
    for a, b in sticks:
        A, B = p[a], p[b]; col = ASK if (a, b) in moved else "#d7a86e"
        f.seg(P(A[0] * k * U, A[1] * k * U), P(B[0] * k * U, B[1] * k * U), color=col, w=6)
        f.dot(P(B[0] * k * U, B[1] * k * U), color="#8d2c1e")
    segs = [(p[a], p[b]) for a, b in sticks]
    return f, count_shapes(segs)["triangles"]
@fig
def stick_tri_q():
    f, n = stick_tri("stick_tri_q", STICK_Q); assert n == 1; return f
@fig
def stick_tri_ans():
    f, n = stick_tri("stick_tri_ans", STICK_A, moved={("L", "R"), ("L", "M")})
    assert n == 2 and len(set(STICK_A) - set(STICK_Q)) == 2
    return f

def tri_grid(rows):
    s3 = math.sqrt(3); segs = []
    for r in range(rows):              # row r (from the top) has r + 1 upright triangles
        y = (rows - r) * s3 / 2
        for i in range(r + 1):
            x = (rows - r) / 2 + i - 0.5 + 0.5
            a, b, c = (x - 0.5, y - s3 / 2), (x + 0.5, y - s3 / 2), (x, y)
            segs += [(a, b), (b, c), (c, a)]
    return segs
@fig
def tri_rows():
    f = Fig("tri_rows"); x0 = 0; got = []
    for n in (1, 2, 3):
        segs = tri_grid(n)
        draw_segs(f, [((a[0] * 1.4 + x0, a[1] * 1.4), (b[0] * 1.4 + x0, b[1] * 1.4)) for a, b in segs], color="#e65100")
        got.append(count_shapes(segs)["triangles"]); x0 += n * 1.4 + 1.2
    assert got == [1, 5, 13], got
    return f

# ---------------------------------------------------------------- grid puzzles
def cells_fig(f, cells, x0, fill):
    for x, y in cells: poly(f, [(x0 + x, y), (x0 + x + 1, y), (x0 + x + 1, y + 1), (x0 + x, y + 1)], fill, color="#37474f")

def largest_rect(cells):
    S = set(cells); best = (0, None)
    xs = [x for x, _ in cells]; ys = [y for _, y in cells]
    for x1 in range(min(xs), max(xs) + 1):
        for x2 in range(x1, max(xs) + 1):
            for y1 in range(min(ys), max(ys) + 1):
                for y2 in range(y1, max(ys) + 1):
                    if all((x, y) in S for x in range(x1, x2 + 1) for y in range(y1, y2 + 1)):
                        a = (x2 - x1 + 1) * (y2 - y1 + 1)
                        if a > best[0]: best = (a, (x1, y1, x2, y2))
    return best

LR_SHAPES = {  # our own shapes on squared paper
    "A": [(x, y) for x in range(7) for y in range(4) if not (2 <= x <= 4 and y <= 1)],      # an arch
    "B": [(x, y) for x in range(6) for y in range(5) if x + y >= 2 and x - y <= 3],         # a cut-corner shape
    "C": [(x, y) for x in range(5) for y in range(6) if y <= 4 - abs(x - 2) + 1],          # a tent
}
def lr_fig(name, show):
    f = Fig(name); x0 = 0; res = {}
    for lab, cells in LR_SHAPES.items():
        cells_fig(f, cells, x0, "#fff176")
        a, (x1, y1, x2, y2) = largest_rect(cells); res[lab] = a
        if show: poly(f, [(x0 + x1, y1), (x0 + x2 + 1, y1), (x0 + x2 + 1, y2 + 1), (x0 + x1, y2 + 1)], "none", color=ASK) if False else \
            [f.seg(P((x0 + u) * U, v * U), P((x0 + s) * U, t * U), color=ASK, w=4) for (u, v), (s, t) in
             (((x1, y1), (x2 + 1, y1)), ((x2 + 1, y1), (x2 + 1, y2 + 1)), ((x2 + 1, y2 + 1), (x1, y2 + 1)), ((x1, y2 + 1), (x1, y1)))]
        f.label(P((x0 + 2) * U, -0.6 * U), lab, bold=True)
        x0 += max(x for x, _ in cells) + 2
    return f, res
LR_ANSWERS = {"A": 14, "B": 18, "C": 20}
@fig
def largest_rect_q():
    f, res = lr_fig("largest_rect_q", False); assert res == LR_ANSWERS, res; return f
@fig
def largest_rect_ans():
    f, res = lr_fig("largest_rect_ans", True); return f

TORN = [  # (width, height, torn cells)
    (5, 4, {(3, 0), (4, 0), (4, 1)}),
    (4, 5, {(1, 0), (2, 0), (1, 1), (2, 1), (2, 2)}),
    (6, 3, {(2, 0), (3, 0), (2, 1), (3, 1)}),
    (4, 4, {(3, 0), (2, 0), (3, 1), (1, 0)}),
]
TORN_ANSWERS = [3, 5, 4, 4]
@fig
def torn():
    f = Fig("torn"); x0 = 0; got = []
    for k, (w, h, gone) in enumerate(TORN):
        cells = [(x, y) for x in range(w) for y in range(h) if (x, y) not in gone]
        cells_fig(f, cells, x0, "#81d4fa")
        got.append(w * h - len(cells))
        f.label(P((x0 + w / 2) * U, -0.6 * U), "ABCD"[k], bold=True)
        x0 += w + 1.5
    assert got == TORN_ANSWERS
    return f

@fig
def odd_one_out():
    f = Fig("odd_one_out")
    poly(f, [(0, 0), (2, 0), (2, 2), (0, 2)], RED); disc(f, P(1 * U, 1 * U), 0.5 * U, WHITE)
    poly(f, [(2.8, 0), (3.8, 0), (3.8, 1), (2.8, 1)], ORG)
    poly(f, [(4.6, 0), (6.6, 0), (5.6, 1.8)], "#1e88e5")
    poly(f, [(7.4, 0), (9.4, 0), (9.4, 2), (7.4, 2)], GRN)
    for k, x in enumerate((1, 3.3, 5.6, 8.4)): f.label(P(x * U, -0.6 * U), "ABCD"[k], bold=True)
    return f

HOUSE = [(0, 0), (2, 0), (2, 2), (1, 3), (0, 2)]
LSHAPE = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]
def split(name, show):
    f = Fig(name)
    poly(f, HOUSE, "#f48fb1"); poly(f, [(x + 3.5, y) for x, y in LSHAPE], "#81d4fa")
    house_lines = [((1, 3), (0, 0)), ((1, 3), (2, 0))]
    l_lines = [((3.5, 2), (5.5, 0))]
    if show:
        draw_segs(f, house_lines, color=ASK, w=3); draw_segs(f, l_lines, color=ASK, w=3)
    # the L's line passes exactly through its inner corner, so it cuts the L into 3 triangles
    assert _on((4.5, 1), (3.5, 2), (5.5, 0))
    hs = [(HOUSE[i], HOUSE[(i + 1) % 5]) for i in range(5)] + house_lines
    assert count_shapes(hs)["triangles"] >= 3
    f.label(P(1 * U, -0.6 * U), "(a)", bold=True); f.label(P(4.5 * U, -0.6 * U), "(b)", bold=True)
    return f
@fig
def split_q(): return split("split_q", False)
@fig
def split_ans(): return split("split_ans", True)

@fig
def plate_fold():
    f = Fig("plate_fold"); R = 2
    f.circle(P(0, 0), R * U, color=INK, w=2)
    f.seg(P(-R * U, 0), P(R * U, 0), color=ASK, w=2.6)
    f.seg(P(0, -R * U), P(0, R * U), color=GIVEN, w=2.6)
    a = math.radians(40); f.seg(P(-R * U * math.cos(a), -R * U * math.sin(a)), P(R * U * math.cos(a), R * U * math.sin(a)), color=ANS, w=2.6)
    disc(f, P(0, 0), 5, INK); f.label(P(0.5 * U, -0.4 * U), "centre", size=12, bold=True)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
