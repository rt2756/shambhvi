"""Figures for class 6 maths Ch 9, Symmetry. All figures are our own drawings. Each shape is a list
of items (line segments and filled polygons) in grid units, and the script *computes* its symmetry:
a line of symmetry is a line through the centre whose reflection maps the set of items onto itself,
an angle of symmetry is a rotation about the centre that does so. The counts written in the notes
are asserted against these computations, and every "complete the figure" answer is built by
reflecting the given part, then checked to have the required lines of symmetry."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "math", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, LBLUE, GREEN, ORANGE, PINK, PURPLE, RED, YELLOW, GREY = "#42a5f5", "#bbdefb", "#81c784", "#ffb74d", "#f48fb1", "#b39ddb", "#e53935", "#fff176", "#cfd8dc"
LINE = "#1565c0"

# ================================================================ symmetry engine
def S(p, q): return ("seg", (float(p[0]), float(p[1])), (float(q[0]), float(q[1])))
def Pg(pts, fill="#ffffff"): return ("poly", [(float(x), float(y)) for x, y in pts], fill)
def outline(pts, closed=True):
    n = len(pts)
    return [S(pts[i], pts[(i + 1) % n]) for i in range(n if closed else n - 1)]

def r6(v): return round(v + 0.0, 4) + 0.0   # 4 places: shapes are drawn far coarser than this

def key(items):
    out = []
    for it in items:
        if it[0] == "seg":
            a = (r6(it[1][0]), r6(it[1][1])); b = (r6(it[2][0]), r6(it[2][1]))
            out.append(("seg",) + tuple(sorted([a, b])))
        else:
            out.append(("poly", it[2], tuple(sorted((r6(x), r6(y)) for x, y in it[1]))))
    return sorted(out)

def xform(items, fn):
    res = []
    for it in items:
        if it[0] == "seg": res.append(("seg", fn(it[1]), fn(it[2])))
        else: res.append(("poly", [fn(p) for p in it[1]], it[2]))
    return res

def points(items):
    pts = set()
    for it in items:
        for p in ([it[1], it[2]] if it[0] == "seg" else it[1]): pts.add((r6(p[0]), r6(p[1])))
    return pts

def centre(items):
    pts = points(items)
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

def reflect_fn(c, a):
    ca, sa = math.cos(math.radians(2 * a)), math.sin(math.radians(2 * a))
    def fn(p):
        x, y = p[0] - c[0], p[1] - c[1]
        return (c[0] + x * ca + y * sa, c[1] + x * sa - y * ca)
    return fn

def rotate_fn(c, a):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    def fn(p):
        x, y = p[0] - c[0], p[1] - c[1]
        return (c[0] + x * ca - y * sa, c[1] + x * sa + y * ca)
    return fn

CAND = sorted({round(180 * k / n, 9) for n in range(1, 49) for k in range(n)})
CAND_ROT = sorted({round(360 * k / n, 9) for n in range(1, 49) for k in range(1, n + 1)})

def lines(items, c=None):
    c = c or centre(items); k0 = key(items)
    return [a for a in CAND if key(xform(items, reflect_fn(c, a))) == k0]

def angles(items, c=None):
    c = c or centre(items); k0 = key(items)
    return [a for a in CAND_ROT if key(xform(items, rotate_fn(c, a))) == k0]

def sym(items):
    return len(lines(items)), len(angles(items))

def mirror_complete(items, axes):
    """Close a set of items under reflection in the given axes ((point, angle) pairs)."""
    allit = list(items); seen = {tuple(key([it]) [0]) for it in items}
    changed = True
    while changed:
        changed = False
        for (c, a) in axes:
            for it in list(allit):
                im = xform([it], reflect_fn(c, a))[0]
                k = tuple(key([im])[0])
                if k not in seen: seen.add(k); allit.append(im); changed = True
    return allit

def regular(n, r=1.0, c=(0, 0), a0=90):
    return [(c[0] + r * math.cos(math.radians(a0 + 360 * k / n)), c[1] + r * math.sin(math.radians(a0 + 360 * k / n))) for k in range(n)]

# ================================================================ drawing
def draw(f, items, x0=0.0, y0=0.0, u=20.0, color="#263238", w=2.2):
    def T(p): return P(x0 + p[0] * u, y0 + p[1] * u)
    for it in items:
        if it[0] == "poly": f.poly([T(p) for p in it[1]], fill=it[2], color=color)
    for it in items:
        if it[0] == "seg": f.seg(T(it[1]), T(it[2]), color=color, w=w)

def bbox(items):
    pts = points(items)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)

def draw_axes(f, items, x0, y0, u, which=None, color=RED, extra=0.6):
    c = centre(items); X0, Y0, X1, Y1 = bbox(items)
    R = math.hypot(X1 - X0, Y1 - Y0) / 2 + extra
    for a in (lines(items) if which is None else which):
        p = (c[0] + R * math.cos(math.radians(a)), c[1] + R * math.sin(math.radians(a)))
        q = (c[0] - R * math.cos(math.radians(a)), c[1] - R * math.sin(math.radians(a)))
        f.seg(P(x0 + p[0] * u, y0 + p[1] * u), P(x0 + q[0] * u, y0 + q[1] * u), color=color, w=1.4, dash="6 4")

def grid(f, x0, y0, nx, ny, u, dots=False, x_start=0, y_start=0):
    if dots:
        for i in range(nx + 1):
            for j in range(ny + 1): f.dot(P(x0 + (x_start + i) * u, y0 + (y_start + j) * u), color="#90a4ae")
        return
    for i in range(nx + 1): f.seg(P(x0 + (x_start + i) * u, y0 + y_start * u), P(x0 + (x_start + i) * u, y0 + (y_start + ny) * u), color="#cfd8dc", w=1)
    for j in range(ny + 1): f.seg(P(x0 + x_start * u, y0 + (y_start + j) * u), P(x0 + (x_start + nx) * u, y0 + (y_start + j) * u), color="#cfd8dc", w=1)

def row(name, shapes, u=20, gap=34, show=False, labels=True, captions=None, axes_override=None, center_dot=False, w=2.2):
    """Draw several shapes side by side, each with a letter; show=True adds its lines of symmetry."""
    f = Fig(name)
    x = 0.0
    for k, items in enumerate(shapes):
        X0, Y0, X1, Y1 = bbox(items)
        ox, oy = x - X0 * u, -Y0 * u
        if show: draw_axes(f, items, ox, oy, u, which=(axes_override[k] if axes_override else None))
        draw(f, items, ox, oy, u, w=w)
        if center_dot:
            c = centre(items); f.dot(P(ox + c[0] * u, oy + c[1] * u), color=RED)
        mid = x + (X1 - X0) * u / 2
        if labels: f.label(P(mid, -22), f"({'abcdefghij'[k]})", size=13, bold=True)
        if captions: f.label(P(mid, (Y1 - Y0) * u + 18), captions[k], size=11, bold=True, color="#b71c1c")
        x += (X1 - X0) * u + gap
    return f

# ================================================================ intro pictures (our own)
def petal(c, a, r1=0.3, r2=1.6, w=0.42, n=10):
    """An oval petal from radius r1 to r2 along direction a."""
    pts = []
    for t in range(n + 1):
        s = t / n; rr = r1 + (r2 - r1) * s; ww = w * math.sin(math.pi * s)
        pts.append((rr, ww))
    for t in range(n - 1, 0, -1):
        s = t / n; rr = r1 + (r2 - r1) * s; ww = -w * math.sin(math.pi * s)
        pts.append((rr, ww))
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    return [(c[0] + x * ca - y * sa, c[1] + x * sa + y * ca) for x, y in pts]

FLOWER = [Pg(petal((0, 0), 90 + 60 * k), PINK) for k in range(6)] + [Pg(regular(12, 0.32), YELLOW)]
WING = [(0, 0.2), (1.0, 1.4), (2.2, 1.6), (2.4, 0.6), (1.3, 0.1), (2.0, -0.8), (1.4, -1.6), (0.4, -0.9), (0, -0.6)]
BUTTERFLY = [Pg(WING, ORANGE), Pg([(-x, y) for x, y in WING], ORANGE),
             Pg([(-0.18, -1.0), (0.18, -1.0), (0.18, 0.9), (-0.18, 0.9)], "#5d4037")]
_sq = [(1, 0), (0, 1), (-1, 0), (0, -1)]
RANGOLI = ([Pg([(2 * x, 2 * y) for x, y in _sq], "#ffe082"), Pg([(-1, -1), (1, -1), (1, 1), (-1, 1)], "#ef9a9a")]
           + [Pg(petal((0, 0), 90 * k, 1.0, 2.6, 0.38), RED) for k in range(4)]
           + [Pg(regular(8, 0.4, a0=22.5), YELLOW)])
BLADE = [(0, 0), (2, 0), (2, 1.1)]
PINWHEEL = [Pg([rotate_fn((0, 0), 90 * k)(p) for p in BLADE], GREEN) for k in range(4)]
CLOUD = [Pg([(0, 0), (1.2, -0.3), (2.6, 0.1), (3.4, 0.9), (3.0, 1.7), (2.1, 2.0), (1.6, 2.7), (0.6, 2.3), (0.1, 1.5), (-0.6, 0.8)], "#eceff1")]
assert sym(FLOWER) == (6, 6) and sym(BUTTERFLY) == (1, 1) and sym(RANGOLI) == (4, 4)
assert sym(PINWHEEL) == (0, 4) and sym(CLOUD) == (0, 1)
INTRO = [FLOWER, BUTTERFLY, RANGOLI, PINWHEEL, CLOUD]
INTRO_NAMES = ["flower", "butterfly", "rangoli", "pinwheel", "cloud"]

@fig
def intro():
    f = row("intro", INTRO, u=22, labels=False)
    x = 0.0
    for items, nm in zip(INTRO, INTRO_NAMES):
        X0, Y0, X1, Y1 = bbox(items); f.label(P(x + (X1 - X0) * 11, -20), nm, size=12, bold=True); x += (X1 - X0) * 22 + 34
    return f

@fig
def intro_answer():
    return row("intro_answer", INTRO, u=22, show=True, labels=False,
               captions=[f"{sym(s)[0]} line" + ("s" if sym(s)[0] != 1 else "") for s in INTRO])

@fig
def mirror_halves():
    tri = outline([(0, 0), (4, 0), (2, 3.5)])
    jig = outline([(0, 0), (3, 0), (3, 1.2), (3.6, 1.2), (3.6, 2.0), (3, 2.0), (3, 3), (0, 3), (0, 2.2), (-0.6, 2.2), (-0.6, 1.4), (0, 1.4)])
    assert 90.0 in lines(tri) and lines(jig) == []
    f = Fig("mirror_halves")
    draw(f, [Pg([(0, 0), (4, 0), (2, 3.5)], LBLUE)], 0, 0, 30)
    f.seg(P(60, -12), P(60, 3.5 * 30 + 12), color=RED, w=1.4, dash="6 4")
    draw(f, [Pg([(0, 0), (3, 0), (3, 1.2), (3.6, 1.2), (3.6, 2.0), (3, 2.0), (3, 3), (0, 3), (0, 2.2), (-0.6, 2.2), (-0.6, 1.4), (0, 1.4)], "#ef9a9a")], 200, 0, 30)
    f.seg(P(200 + 1.5 * 30, -12), P(200 + 1.5 * 30, 102), color=RED, w=1.4, dash="6 4")
    f.label(P(60, -28), "(a) mirror halves", size=12, bold=True); f.label(P(245, -28), "(b) not mirror halves", size=12, bold=True)
    return f

# ================================================================ Figure it Out shapes
Q2 = [outline([(0, 2), (1.5, 3.5), (3, 2), (1.5, -1)]),                 # kite
      outline([(0, 0), (3, 0), (4, 2), (1, 2)]),                          # parallelogram
      outline([(0, 0), (4, 0), (3, 2), (1, 2)]),                          # isosceles trapezium
      outline([(0, 0), (3, 0), (3, 1), (1, 1), (1, 3), (0, 3)]),          # L with equal arms
      outline([(0, 0), (4, 0), (1, 2)])]                                  # scalene triangle
assert [len(lines(s)) for s in Q2] == [1, 0, 1, 1, 0]

@fig
def q2_shapes(): return row("q2_shapes", Q2, u=22)

@fig
def q2_answer(): return row("q2_answer", Q2, u=22, show=True, captions=["1 line", "none", "1 line", "1 line", "none"])

MULTI = [outline(regular(6, 1.6)), outline([(1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (1, 1)]),
         outline(regular(3, 1.8))]
assert [len(lines(s)) for s in MULTI] == [6, 4, 3]

@fig
def multi_shapes(): return row("multi_shapes", MULTI, u=24)

@fig
def multi_answer(): return row("multi_answer", MULTI, u=24, show=True, captions=["6 lines", "4 lines", "3 lines"])

SQUARE = outline([(0, 0), (3, 0), (3, 3), (0, 3)])
RECT = outline([(0, 0), (5, 0), (5, 2.5), (0, 2.5)])
assert lines(SQUARE) == [0.0, 45.0, 90.0, 135.0] and lines(RECT) == [0.0, 90.0]

@fig
def square_folds():
    f = Fig("square_folds"); u = 30
    draw(f, [Pg([(0, 0), (3, 0), (3, 3), (0, 3)], LBLUE)], 0, 0, u)
    draw_axes(f, SQUARE, 0, 0, u)
    for n, p, d in (("A", (0, 3), (-10, 8)), ("B", (3, 3), (10, 8)), ("C", (3, 0), (10, -12)), ("D", (0, 0), (-10, -12))):
        f.label(P(p[0] * u + d[0], p[1] * u + d[1]), n, size=13, bold=True)
    x0 = 150
    draw(f, [Pg([(0, 0), (5, 0), (5, 2.5), (0, 2.5)], "#ffe0b2")], x0, 10, u)
    f.seg(P(x0, 10), P(x0 + 5 * u, 10 + 2.5 * u), color=RED, w=1.4, dash="6 4")
    f.label(P(x0 + 2.5 * u, -14), "fold along a diagonal?", size=12, color=HELP)
    return f

@fig
def rect_diagonal_fold():
    """A rectangle folded along its diagonal: the folded triangle sticks out."""
    f = Fig("rect_diagonal_fold"); u = 30
    A, B, C, D = (0, 0), (5, 0), (5, 2.5), (0, 2.5)
    fn = reflect_fn(A, math.degrees(math.atan2(2.5, 5)))
    B2 = fn(B)
    draw(f, [Pg([A, C, D], "#ffe0b2"), Pg([A, B2, C], "#ffcc80")], 0, 0, u)
    f.seg(P(0, 0), P(5 * u, 2.5 * u), color=RED, w=1.4, dash="6 4")
    assert B2 != D and abs(B2[1] - 2.5) > 0.1          # B lands outside the rectangle, not on D
    f.label(P(2.5 * u, -16), "the halves don't match", size=12, color=HELP)
    return f

# ================================================================ paper folding and cutting
CUT_HALVES = [[(0, 0), (0.6, 0), (0.6, 1), (1.6, 1), (0.9, 2.2), (1.3, 2.2), (0.6, 3.4), (1.0, 3.4), (0, 4.6)],   # a tree
              [(0, 0), (0.7, 0), (0.7, 2.2), (1.6, 2.2), (0, 4)]]                                                  # an arrow

def cut_fig(name, show):
    f = Fig(name); u = 24; x = 0
    for k, half in enumerate(CUT_HALVES):
        if not show:
            draw(f, [Pg([(0, -0.6), (2.4, -0.6), (2.4, 5.2), (0, 5.2)], "#e3f2fd")], x, 0, u)
            f.seg(P(x, -0.6 * u), P(x, 5.2 * u), color=INK, w=3)
            for i in range(len(half) - 1):
                f.seg(P(x + half[i][0] * u, half[i][1] * u), P(x + half[i + 1][0] * u, half[i + 1][1] * u), color=RED, w=1.6, dash="5 3")
            f.label(P(x - 6, 5.4 * u), "fold", size=11, anchor="end", color=HELP)
            x += 2.4 * u + 60
        else:
            full = half + [(-px, py) for px, py in reversed(half)][1:-1]
            items = [Pg(full, GREEN)]
            assert lines(items) == [90.0]
            draw(f, items, x + 1.6 * u, 0, u)
            f.seg(P(x + 1.6 * u, -10), P(x + 1.6 * u, 4.6 * u + 10), color=RED, w=1.4, dash="6 4")
            x += 3.2 * u + 60
        f.label(P(x - (2.4 * u + 60 if not show else 3.2 * u + 60) + (1.2 * u if not show else 1.6 * u), -26), f"({'ab'[k]})", size=13, bold=True)
    return f

@fig
def cut_question(): return cut_fig("cut_question", False)

@fig
def cut_answer(): return cut_fig("cut_answer", True)

# ================================================================ punching holes
def holes_from(punch, folds, c=(2, 2)):
    """Unfolding a sheet folded along the given lines (angles through c) copies each hole across every fold."""
    items = [Pg(regular(10, 0.18, punch), "#ffffff")]
    return mirror_complete(items, [(c, a) for a in folds])

def hole_centres(items): return sorted((round(sum(p[0] for p in it[1]) / len(it[1]), 3), round(sum(p[1] for p in it[1]) / len(it[1]), 3)) for it in items)

PUNCH1 = [((0.8, 2.6), [90]), ((1.0, 3.3), [135]), ((3.3, 0.7), [0]), ((0.6, 0.6), [0, 90])]
SHEET = [Pg([(0, 0), (4, 0), (4, 4), (0, 4)], "#eceff1")]

def punch_row(name, cases, show):
    f = Fig(name); u = 22; x = 0
    for k, (pt, folds) in enumerate(cases):
        holes = holes_from(pt, folds)
        draw(f, SHEET + holes, x, 0, u)
        if show:
            draw_axes(f, SHEET, x, 0, u, which=folds, extra=0.2)
        f.label(P(x + 2 * u, -20), f"({'abcd'[k]})", size=13, bold=True)
        x += 4 * u + 30
    return f

H1 = [hole_centres(holes_from(p, fl)) for p, fl in PUNCH1]
assert H1[0] == [(0.8, 2.6), (3.2, 2.6)] and H1[1] == [(0.7, 3.0), (1.0, 3.3)] and H1[2] == [(3.3, 0.7), (3.3, 3.3)]
assert H1[3] == [(0.6, 0.6), (0.6, 3.4), (3.4, 0.6), (3.4, 3.4)]

@fig
def punch_question(): return punch_row("punch_question", PUNCH1, False)

@fig
def punch_answer(): return punch_row("punch_answer", PUNCH1, True)

# Q2: given lines, find the other holes
TRI = [(0, 0), (4, 0), (2, 2 * math.sqrt(3))]
Q2H = [("square", [(0, 0), (4, 0), (4, 4), (0, 4)], (0.8, 3.3), [((2, 2), 135)]),
       ("rect", [(0, 0), (5, 0), (5, 3), (0, 3)], (4.2, 0.7), [((2.5, 1.5), 0)]),
       ("tri", TRI, (2.6, 1.6), [((2, 1), 90)]),
       ("circle", regular(40, 2, (2, 2)), (3.0, 3.1), [((2, 2), 30)]),
       ("square2", [(0, 0), (4, 0), (4, 4), (0, 4)], (2.0, 3.3), [((2, 2), 45), ((2, 2), 135)])]

def q2h_fig(name, show):
    f = Fig(name); u = 22; x = 0
    for k, (_, shape, pt, axes) in enumerate(Q2H):
        X0 = min(p[0] for p in shape); X1 = max(p[0] for p in shape)
        holes = [Pg(regular(10, 0.18, pt), "#4fc3f7")]
        if show: holes = mirror_complete(holes, axes)
        draw(f, [Pg(shape, "#ffffff")], x - X0 * u, 0, u)
        for (c, a) in axes:
            R = 3.0
            p = (c[0] + R * math.cos(math.radians(a)), c[1] + R * math.sin(math.radians(a)))
            q = (c[0] - R * math.cos(math.radians(a)), c[1] - R * math.sin(math.radians(a)))
            f.seg(P(x - X0 * u + p[0] * u, p[1] * u), P(x - X0 * u + q[0] * u, q[1] * u), color=LINE, w=1.4, dash="5 4")
        draw(f, holes, x - X0 * u, 0, u, w=1.4)
        f.label(P(x + (X1 - X0) * u / 2, -22), f"({'abcde'[k]})", size=13, bold=True)
        x += (X1 - X0) * u + 40
    return f

Q2H_COUNTS = [len(mirror_complete([Pg(regular(10, 0.18, pt), "#4fc3f7")], ax)) for _, _, pt, ax in Q2H]
assert Q2H_COUNTS == [2, 2, 2, 2, 4]

@fig
def holes_question(): return q2h_fig("holes_question", False)

@fig
def holes_answer(): return q2h_fig("holes_answer", True)

# Q4: predict the holes after cuts on folded paper
def notch_fig(name, show):
    f = Fig(name); u = 20; x = 0
    cases = [("semi", [90]), ("tri", [90]), ("sq", [90, 0]), ("quarter", [90, 0])]
    for k, (kind, folds) in enumerate(cases):
        if kind == "semi":   cut = [(2 + 0.9 * math.cos(math.radians(a)), 2.4 + 0.9 * math.sin(math.radians(a))) for a in range(-90, 91, 15)]
        elif kind == "tri":  cut = [(2, 1.4), (3.2, 2.4), (2, 3.4)]
        elif kind == "sq":   cut = [(2, 2), (2.8, 2), (2.8, 2.8), (2, 2.8)]
        else:                cut = [(2 + 1.0 * math.cos(math.radians(a)), 2 + 1.0 * math.sin(math.radians(a))) for a in range(0, 91, 10)] + [(2, 2)]
        if not show:
            # the folded sheet: right half (or top-right quarter) with the cut drawn dashed
            sheet = [(2, 0), (4, 0), (4, 4), (2, 4)] if len(folds) == 1 else [(2, 2), (4, 2), (4, 4), (2, 4)]
            draw(f, [Pg(sheet, "#d1c4e9")], x - 2 * u, 0, u)
            f.seg(P(x, sheet[0][1] * u), P(x, 4 * u), color=INK, w=3)
            if len(folds) == 2: f.seg(P(x, 2 * u), P(x + 2 * u, 2 * u), color=INK, w=3)
            for i in range(len(cut) - 1):
                f.seg(P(x - 2 * u + cut[i][0] * u, cut[i][1] * u), P(x - 2 * u + cut[i + 1][0] * u, cut[i + 1][1] * u), color=RED, w=1.6, dash="4 3")
            if kind == "sq":
                f.seg(P(x - 2 * u + 2.8 * u, 2.8 * u), P(x, 2.8 * u), color=RED, w=1.6, dash="4 3")
            f.label(P(x + u, -20), f"({'abcd'[k]})", size=13, bold=True)
            x += 2 * u + 50
        else:
            items = [Pg([(0, 0), (4, 0), (4, 4), (0, 4)], "#d1c4e9")]
            piece = [Pg(cut, "#ffffff")]
            whole = mirror_complete(piece, [((2, 2), a) for a in folds])
            draw(f, items, x, 0, u)
            for it in whole: f.poly([P(x + p[0] * u, p[1] * u) for p in it[1]], fill="#ffffff", color="#ffffff")
            # outline of the hole only (not the internal fold lines)
            draw_hole_outline(f, kind, x, u)
            f.label(P(x + 2 * u, -20), f"({'abcd'[k]})", size=13, bold=True)
            x += 4 * u + 30
    return f

def draw_hole_outline(f, kind, x, u):
    def T(p): return P(x + p[0] * u, p[1] * u)
    if kind == "semi":
        f.circle(T((2, 2.4)), 0.9 * u, color=INK, w=1.8)
    elif kind == "tri":
        pts = [(2, 1.4), (3.2, 2.4), (2, 3.4), (0.8, 2.4)]
        for i in range(4): f.seg(T(pts[i - 1]), T(pts[i]), color=INK, w=1.8)
    elif kind == "sq":
        pts = [(1.2, 1.2), (2.8, 1.2), (2.8, 2.8), (1.2, 2.8)]
        for i in range(4): f.seg(T(pts[i - 1]), T(pts[i]), color=INK, w=1.8)
    else:
        f.circle(T((2, 2)), 1.0 * u, color=INK, w=1.8)

@fig
def cuts_question(): return notch_fig("cuts_question", False)

@fig
def cuts_answer(): return notch_fig("cuts_answer", True)

# Q5: a square hole with one straight cut
@fig
def square_holes():
    f = Fig("square_holes"); u = 22
    for k, tilt in enumerate((False, True)):
        x = k * (4 * u + 40)
        draw(f, [Pg([(0, 0), (4, 0), (4, 4), (0, 4)], "#f8bbd0")], x, 0, u)
        hole = [(1.4, 1.4), (2.6, 1.4), (2.6, 2.6), (1.4, 2.6)] if not tilt else [(2, 1.2), (2.8, 2), (2, 2.8), (1.2, 2)]
        draw(f, [Pg(hole, "#ffffff")], x, 0, u)
        assert len(lines([Pg(hole, "#ffffff")])) == 4
        f.label(P(x + 2 * u, -20), f"({'ab'[k]})", size=13, bold=True)
    return f

@fig
def square_hole_folds():
    """How to cut each square hole: the folded wedge and the single straight cut."""
    f = Fig("square_hole_folds"); u = 26
    # (a) folded in half twice and along a diagonal: a 45° wedge; the cut x = h is one straight line
    O = (0, 0); h = 0.6
    draw(f, [Pg([(0, 0), (2, 0), (2, 2)], "#f8bbd0")], 0, 0, u)
    f.seg(P(h * u, 0), P(h * u, h * u), color=RED, w=2, dash="4 3")
    full = mirror_complete([S((h, 0), (h, h))], [((0, 0), 0), ((0, 0), 90), ((0, 0), 45)])
    assert len(full) == 8
    # the eight pieces make the four sides of an upright square of side 2h
    xs = sorted({round(p[0], 6) for p in points(full)}); ys = sorted({round(p[1], 6) for p in points(full)})
    assert xs == [-h, 0.0, h] and ys == [-h, 0.0, h]
    f.label(P(1 * u, -18), "(a) 3 folds, cut across", size=12, bold=True)
    # (b) folded in half twice: a quarter; cut across the folded corner at 45°
    x0 = 6.5 * u
    draw(f, [Pg([(0, 0), (2, 0), (2, 2), (0, 2)], "#f8bbd0")], x0, 0, u)
    f.seg(P(x0 + 0.8 * u, 0), P(x0, 0.8 * u), color=RED, w=2, dash="4 3")
    full_b = mirror_complete([S((0.8, 0), (0, 0.8))], [((0, 0), 0), ((0, 0), 90)])
    assert len(full_b) == 4 and len(lines(full_b)) == 4
    f.label(P(x0 + 1 * u, -18), "(b) 2 folds, cut the corner", size=12, bold=True)
    f.dot(P(0, 0), color=INK); f.dot(P(x0, 0), color=INK)
    f.label(P(-4, -8), "centre", size=10, anchor="end", color=HELP)
    return f

# Q6: how many lines
Q6 = [outline(regular(4, 1.8, a0=0)), outline([p for k in range(8) for p in [(1.8 * math.cos(math.radians(45 * k)), 1.8 * math.sin(math.radians(45 * k))),
                                                                              (1.3 * math.cos(math.radians(45 * k + 22.5)), 1.3 * math.sin(math.radians(45 * k + 22.5)))]]),
      outline(regular(3, 1.8)), outline(regular(6, 1.6, a0=0))]
assert [len(lines(s)) for s in Q6] == [4, 8, 3, 6]

@fig
def q6_shapes(): return row("q6_shapes", Q6, u=22)

@fig
def q6_answer(): return row("q6_answer", Q6, u=22, show=True, captions=["4", "8", "3", "6"])

# Q7: rhombus arrangements and grid figures
def rh(cx, cy, w=1.0, h=1.5):
    return outline([(cx - w, cy), (cx, cy - h), (cx + w, cy), (cx, cy + h)])

Q7 = [rh(0, 0) + rh(2, 0) + rh(4, 0),                       # three in a row
      rh(0, 0) + rh(2, 0) + rh(1, 1.5),                     # two and one on top
      rh(1, 0) + rh(0, 1.5) + rh(2, 1.5) + rh(1, 3),       # four in a diamond
      rh(0, 0) + rh(2, 0) + rh(4, 0) + rh(1, 1.5),         # three in a row, one on top at the left
      outline([(1, 0), (4, 0), (5, 1), (5, 5), (4, 6), (1, 6), (0, 5), (0, 1)]),   # an octagon from a rectangle
      outline([(0, 3), (2, 5), (6, 3), (2, 1)]),                                    # a kite lying down
      outline([(0, 3), (2, 4), (3, 6), (4, 4), (6, 3), (4, 2), (3, 0), (2, 2)]),   # a four-point star
      outline([(0, 0), (4, 0), (5, 3), (1, 4)])]                                     # a slanted four-sided shape
Q7_LINES = [len(lines(s)) for s in Q7]
assert Q7_LINES == [2, 1, 2, 0, 2, 1, 4, 0], Q7_LINES

@fig
def q7_shapes(): return row("q7_shapes", Q7, u=16, gap=26)

@fig
def q7_answer(): return row("q7_answer", Q7, u=16, gap=26, show=True, captions=[str(n) for n in Q7_LINES])

# Q8: a kolam-like design (our own): seven six-petal stars on a hexagonal pattern
def star6(c, r=0.9):
    return [Pg([c, (c[0] + r * math.cos(math.radians(60 * k + 90 - 18)), c[1] + r * math.sin(math.radians(60 * k + 90 - 18))),
                (c[0] + 1.25 * r * math.cos(math.radians(60 * k + 90)), c[1] + 1.25 * r * math.sin(math.radians(60 * k + 90))),
                (c[0] + r * math.cos(math.radians(60 * k + 90 + 18)), c[1] + r * math.sin(math.radians(60 * k + 90 + 18)))], "#ffffff") for k in range(6)]
KOLAM = star6((0, 0)) + [it for k in range(6) for it in star6((3 * math.cos(math.radians(60 * k)), 3 * math.sin(math.radians(60 * k))))]
assert sym(KOLAM) == (6, 6)

@fig
def kolam(): return row("kolam", [KOLAM], u=22, labels=False, w=1.6)

@fig
def kolam_answer(): return row("kolam_answer", [KOLAM], u=22, labels=False, show=True, w=1.6)

# Q9 triangles, Q10 curved figures
TRIS = [outline([(0, 0), (3, 0), (1.5, 3.2)]), outline(regular(3, 1.8)), outline([(0, 0), (4, 0), (1, 2.2)])]
assert [len(lines(t)) for t in TRIS] == [1, 3, 0]

@fig
def triangles_answer(): return row("triangles_answer", TRIS, u=24, show=True, captions=["exactly 1", "exactly 3", "none"])

def arc_pts(c, r, a1, a2, n=12):
    return [(c[0] + r * math.cos(math.radians(a1 + (a2 - a1) * t / n)), c[1] + r * math.sin(math.radians(a1 + (a2 - a1) * t / n))) for t in range(n + 1)]

ARCH = [(-1.5, 0), (1.5, 0), (1.5, 1.5)] + arc_pts((0, 1.5), 1.5, 0, 180)[1:-1] + [(-1.5, 1.5)]   # a doorway arch
LENS = arc_pts((0, -1.2), 2.0, 37, 143) + arc_pts((0, 1.2), 2.0, 217, 323)
CLOVER = []
for k in range(4):
    a = 90 * k
    CLOVER += arc_pts((1.0 * math.cos(math.radians(a)), 1.0 * math.sin(math.radians(a))), 1.0, a - 90, a + 90, 12)[:-1]
CURVED = [outline(ARCH), outline(LENS), outline(CLOVER)]
assert [len(lines(s)) for s in CURVED] == [1, 2, 4], [len(lines(s)) for s in CURVED]

@fig
def curved_answer(): return row("curved_answer", CURVED, u=24, show=True, captions=["exactly 1", "exactly 2", "exactly 4"], w=2)

# Q11: complete on squared paper so that the blue line is a line of symmetry
Q11 = [("b", [(1, 2), (1, 4), (3, 4), (3, 5), (4, 5), (4, 2)], ((0, 2), 0), (0, 0, 7, 7), False),
       ("c", [(2, 3), (2, 4), (3, 4), (3, 5)], ((0, 0), 45), (0, 0, 6, 6), False),
       ("d", [(3, 1), (2, 3), (3, 4)], ((3, 0), 90), (0, 0, 6, 6), False),
       ("e", [(3, 3), (1, 1), (2, 0), (3, 0)], ((3, 0), 90), (0, 0, 6, 5), False),
       ("f", [(1, 4), (2, 5), (4, 5), (5, 4), (4, 3)], ((0, 0), 45), (0, 0, 6, 6), False)]

def q11_items(given, axis, done):
    items = outline(given, closed=False)
    return mirror_complete(items, [axis]) if done else items

def sq_fig(name, cases, show):
    f = Fig(name); u = 16; x = 0
    for k, (lab, given, axes, (gx0, gy0, gx1, gy1), _) in enumerate(cases):
        axes = axes if isinstance(axes, list) else [axes]
        grid(f, x, 0, gx1 - gx0, gy1 - gy0, u)
        for (c, a) in axes:
            # blue axis line clipped to the grid
            pts = []
            for t in [i / 200 for i in range(-2000, 2001)]:
                p = (c[0] + t * math.cos(math.radians(a)), c[1] + t * math.sin(math.radians(a)))
                if gx0 - 1e-9 <= p[0] <= gx1 + 1e-9 and gy0 - 1e-9 <= p[1] <= gy1 + 1e-9: pts.append(p)
            f.seg(P(x + pts[0][0] * u, pts[0][1] * u), P(x + pts[-1][0] * u, pts[-1][1] * u), color=LINE, w=2)
        items = outline(given, closed=False)
        if show:
            full = mirror_complete(items, axes)
            new = [it for it in full if tuple(key([it])[0]) not in {tuple(key([g])[0]) for g in items}]
            draw(f, new, x, 0, u, color=RED, w=2.4)
            for (c, a) in axes:
                assert a in [round(v, 6) for v in lines(full, c)] or any(abs(a - v) < 1e-6 for v in lines(full, c)), (lab, a)
        draw(f, items, x, 0, u, color="#c62828", w=2.4)
        f.label(P(x + (gx1 - gx0) * u / 2, -18), f"({lab})", size=13, bold=True)
        x += (gx1 - gx0) * u + 28
    return f

@fig
def complete1_question(): return sq_fig("complete1_question", Q11, False)

@fig
def complete1_answer(): return sq_fig("complete1_answer", Q11, True)

# Q12: two blue lines
Q12 = [("a", [(1, 1), (5, 1)], [((3, 3), 45), ((3, 3), 135)], (0, 0, 6, 6), False),
       ("b", [(3, 5), (2, 4), (2, 3), (3, 2)], [((3, 3), 45), ((3, 3), 135)], (0, 0, 6, 6), False),
       ("c", [(2, 3), (2, 5), (3, 5), (3, 6)], [((3, 3), 0), ((3, 3), 90)], (0, 0, 6, 6), False),
       ("d", [(1, 3), (1, 2), (2, 1), (3, 1)], [((3, 3), 0), ((3, 3), 90)], (0, 0, 6, 6), False),
       ("e", [(3, 6), (4, 5), (4, 4)], [((3, 3), 0), ((3, 3), 90)], (0, 0, 6, 6), False),
       ("f", [(3, 3), (1, 2), (2, 1), (3, 1.5)], [((3, 3), 0), ((3, 3), 90)], (0, 0, 6, 6), False)]

@fig
def complete2_question(): return sq_fig("complete2_question", Q12, False)

@fig
def complete2_answer(): return sq_fig("complete2_answer", Q12, True)

# Q13: two lines given on a dot grid; add two more to make a symmetric shape
Q13 = [[(0, 0), (0, 3), (4, 3)], [(0, 1), (2, 3), (4, 1)], [(1, 0), (0, 3), (4, 3)],
       [(0, 0), (3, 1), (4, 4)], [(0, 2), (2, 0), (4, 2)], [(0, 0), (4, 0), (5, 3)]]
Q13_ADD = [(4, 0), (2, 0), (3, 0), (1, 3), (2, 4), (-1, 3)]
Q13_LINES = [len(lines(outline(g + [q]))) for g, q in zip(Q13, Q13_ADD)]
assert Q13_LINES == [2, 1, 1, 2, 4, 1], Q13_LINES

def dots_fig(name, show):
    f = Fig(name); u = 18; x = 0
    for k, (g, q) in enumerate(zip(Q13, Q13_ADD)):
        xs = [p[0] for p in g] + [q[0]]; mn = min(min(xs), 0); mx = max(max(xs), 5)
        grid(f, x - mn * u, 0, mx - mn, 4, u, dots=True, x_start=mn)
        draw(f, outline(g, closed=False), x - mn * u, 0, u, w=2.4)
        if show:
            draw(f, [S(g[-1], q), S(q, g[0])], x - mn * u, 0, u, color=RED, w=2.4)
            draw_axes(f, outline(g + [q]), x - mn * u, 0, u, color=LINE, extra=0.3)
        f.label(P(x + (mx - mn) * u / 2, -18), f"({'abcdef'[k]})", size=13, bold=True)
        x += (mx - mn) * u + 26
    return f

@fig
def dots_question(): return dots_fig("dots_question", False)

@fig
def dots_answer(): return dots_fig("dots_answer", True)

# ================================================================ 9.2 rotational symmetry
WINDMILL = [Pg([rotate_fn((0, 0), 90 * k)(p) for p in [(0, 0), (2, 0), (2, 2)]], "#2e7d32") for k in range(4)] + \
           [Pg([rotate_fn((0, 0), 90 * k)(p) for p in [(0, 0), (2, 2), (0, 2)]], "#c5e1a5") for k in range(4)]
assert sym(WINDMILL) == (0, 4) and angles(WINDMILL) == [90.0, 180.0, 270.0, 360.0]

@fig
def windmill():
    f = row("windmill", [WINDMILL], u=30, labels=False, center_dot=True); return f

@fig
def square_turns():
    f = Fig("square_turns"); u = 22
    names = ["A", "B", "C", "D"]
    corners = [(0, 3), (3, 3), (3, 0), (0, 0)]
    for k, a in enumerate((0, 90, 180, 270, 360)):
        x = k * 5 * u
        fn = rotate_fn((1.5, 1.5), -a)
        draw(f, [Pg([(0, 0), (3, 0), (3, 3), (0, 3)], LBLUE)], x, 0, u)
        f.dot(P(x + 1.5 * u, 1.5 * u), color=RED)
        for n, p in zip(names, corners):
            q = fn(p); d = (q[0] - 1.5, q[1] - 1.5)
            f.label(P(x + (q[0] + 0.25 * d[0] / 1.5) * u, (q[1] + 0.25 * d[1] / 1.5) * u - 4), n, size=12, bold=True)
        f.label(P(x + 1.5 * u, -20), "start" if a == 0 else f"after {a}°", size=12, bold=True)
    assert angles(SQUARE) == [90.0, 180.0, 270.0, 360.0]
    return f

STRIP = outline([(0, 0), (4, 0), (4, 1), (1, 1), (1, 2), (0, 2)])
assert angles(STRIP) == [360.0]

@fig
def strip_turn():
    f = Fig("strip_turn"); u = 26
    draw(f, [Pg([(0, 0), (4, 0), (4, 1), (1, 1), (1, 2), (0, 2)], "#ffe0b2")], 0, 0, u)
    c = centre(STRIP); fn = rotate_fn(c, 180)
    draw(f, [Pg([fn(p) for p in [(0, 0), (4, 0), (4, 1), (1, 1), (1, 2), (0, 2)]], "#ffe0b2")], 6 * u, 0, u)
    f.label(P(2 * u, -18), "start", size=12, bold=True); f.label(P(8 * u, -18), "after 180°: not the same", size=12, bold=True)
    return f

def arms(angles_deg, L=2.0, hook=0.5):
    """Radial arms from the centre, each with a short bar at its end turned the same way."""
    items = []
    for a in angles_deg:
        e = (L * math.cos(math.radians(a)), L * math.sin(math.radians(a)))
        h = (e[0] + hook * math.cos(math.radians(a + 90)), e[1] + hook * math.sin(math.radians(a + 90)))
        items += [S((0, 0), e), S(e, h)]
    return items

ARMS = {"four": arms([0, 90, 180, 270]), "four_uneven": arms([0, 60, 180, 240]), "three_uneven": arms([90, 200, 300]),
        "three": arms([90, 210, 330]), "five": arms([90 + 72 * k for k in range(5)]), "six": arms([90 + 60 * k for k in range(6)]),
        "seven": arms([90 + 360 / 7 * k for k in range(7)])}
def ang_list(items): return angles(items, (0.0, 0.0))
assert ang_list(ARMS["four"]) == [90.0, 180.0, 270.0, 360.0]
assert ang_list(ARMS["four_uneven"]) == [180.0, 360.0]
assert ang_list(ARMS["three_uneven"]) == [360.0]
assert ang_list(ARMS["three"]) == [120.0, 240.0, 360.0]
assert ang_list(ARMS["five"]) == [72.0, 144.0, 216.0, 288.0, 360.0]
assert ang_list(ARMS["six"]) == [60.0, 120.0, 180.0, 240.0, 300.0, 360.0]
assert len(ang_list(ARMS["seven"])) == 7 and abs(ang_list(ARMS["seven"])[0] - 360 / 7) < 1e-6
assert all(lines(v, (0.0, 0.0)) == [] for v in ARMS.values())

def arms_fig(name, keys, captions):
    f = row(name, [ARMS[k] for k in keys], u=22, labels=False, captions=captions, center_dot=True)
    return f

@fig
def arms_four(): return arms_fig("arms_four", ["four", "four_uneven"], ["90° apart: 4 angles", "60° and 120°: 2 angles"])

@fig
def arms_three(): return arms_fig("arms_three", ["three_uneven", "three"], ["unequal: only 360°", "120° apart: 3 angles"])

@fig
def arms_more(): return arms_fig("arms_more", ["five", "six", "seven"], ["5 arms, 72°", "6 arms, 60°", "7 arms, 51 3/7°"])

# Figure it Out p235
PLUS = outline([(1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (1, 1)])
LSHAPE = outline([(0, 0), (1, 0), (1, 3), (2, 3), (2, 4), (0, 4)])
ZSHAPE = outline([(0, 0), (2, 0), (2, 1), (3, 1), (3, 2), (1, 2), (1, 1), (0, 1)])   # an S of four squares
ROT1 = [PLUS, LSHAPE, ZSHAPE]
assert [angles(s) for s in ROT1] == [[90.0, 180.0, 270.0, 360.0], [360.0], [180.0, 360.0]]

@fig
def rot1(): return row("rot1", ROT1, u=22, center_dot=True)

def circle_items(r=1.6, n=48): return outline(regular(n, r))
CIRC = circle_items()
ROT2 = [CIRC + [S((-1.6, 0), (1.6, 0)), S((0, -1.6), (0, 1.6))],
        outline(regular(3, 1.8, a0=270)),
        CIRC + [S((0, 0), (1.6 * math.cos(math.radians(90 + 120 * k)), 1.6 * math.sin(math.radians(90 + 120 * k)))) for k in range(3)],
        [it for k in range(4) for it in outline([rotate_fn((0, 0), 90 * k)(p) for p in arc_pts((0.9, 0.0), 0.9, 180, 360, 8)], closed=False)],
        [S((-1.8, -1.0), (1.8, 1.0)), S((-1.8, 1.0), (1.8, -1.0))],
        outline([p for k in range(5) for p in [(1.8 * math.cos(math.radians(90 + 72 * k)), 1.8 * math.sin(math.radians(90 + 72 * k))),
                                                (0.7 * math.cos(math.radians(126 + 72 * k)), 0.7 * math.sin(math.radians(126 + 72 * k)))]]),
        outline(arc_pts((0, 0.9), 0.9, -90, 90, 12), closed=False) + outline(arc_pts((0, -0.9), 0.9, -90, 90, 12), closed=False) + [S((0, -1.8), (0, 1.8))]]
ROT2_N = [len(angles(s)) for s in ROT2]
assert ROT2_N == [4, 3, 3, 4, 2, 5, 1], ROT2_N

@fig
def rot2(): return row("rot2", ROT2, u=20)

def flags(n, L=1.8):
    items = []
    for k in range(n):
        a = 360 * k / n + 60
        e = (L * math.cos(math.radians(a)), L * math.sin(math.radians(a)))
        f1 = (e[0] + 0.5 * math.cos(math.radians(a + 150)), e[1] + 0.5 * math.sin(math.radians(a + 150)))
        items += [S((0, 0), e), S(e, f1)]
    return items

def leg(a):
    pts = [(0, 0), (1.4, 0), (1.4, -1.0), (1.8, -1.0)]
    return outline([rotate_fn((0, 0), a)(p) for p in pts], closed=False)

ROT3 = [flags(2), [S((-1.8, -1.0), (1.8, 1.0)), S((-1.8, 1.0), (1.8, -1.0))],
        outline([p for k in range(6) for p in [(1.8 * math.cos(math.radians(90 + 60 * k)), 1.8 * math.sin(math.radians(90 + 60 * k))),
                                                (1.0 * math.cos(math.radians(120 + 60 * k)), 1.0 * math.sin(math.radians(120 + 60 * k)))]]),
        leg(90) + leg(210) + leg(330), PLUS, outline(regular(5, 1.7))]
ROT3_N = [len(angles(s)) for s in ROT3]
assert ROT3_N == [2, 2, 6, 3, 4, 5], ROT3_N

@fig
def rot3(): return row("rot3", ROT3, u=20, center_dot=True)

# ================================================================ end exercises
def sectors(colored, n=12, r=1.8):
    items = []
    for k in range(n):
        a1, a2 = 360 * k / n, 360 * (k + 1) / n
        items.append(Pg([(0, 0)] + arc_pts((0, 0), r, a1, a2, 4), ORANGE if k in colored else "#ffffff"))
    return items

SEC3, SEC4 = sectors({0, 4, 8}), sectors({0, 3, 6, 9})
assert len(angles(SEC3, (0.0, 0.0))) == 3 and len(angles(SEC4, (0.0, 0.0))) == 4
POSSIBLE = sorted({len(angles(sectors({k for k in range(12) if k % d == 0}), (0.0, 0.0))) for d in (1, 2, 3, 4, 6, 12)} |
                  {len(angles(sectors({0}), (0.0, 0.0)))})
assert POSSIBLE == [1, 2, 3, 4, 6, 12]

@fig
def sectors_question(): return row("sectors_question", [sectors(set())], u=26, labels=False)

@fig
def sectors_answer(): return row("sectors_answer", [SEC3, SEC4], u=26, labels=False, captions=["3 angles: 120°, 240°, 360°", "4 angles: 90°, 180°, 270°, 360°"])

BOTH = [outline(regular(6, 1.6)), outline([(0, 0), (4, 0), (4, 2), (0, 2)]), outline(regular(3, 1.8))]
assert [sym(s) for s in BOTH] == [(6, 6), (2, 2), (3, 3)]

@fig
def both_answer(): return row("both_answer", BOTH, u=22, show=True, center_dot=True,
                              captions=["6 lines, 6 angles", "2 lines, 2 angles", "3 lines, 3 angles"])

SKETCH = [outline(regular(3, 1.8)), outline([(0, 0), (2.4, 0), (1.2, 3.4)]), outline([(0, 0), (3, 0), (4, 2), (1, 2)]),
          outline([(0, 2), (1.5, 3.2), (3, 2), (1.5, -1)])]
assert [sym(s) for s in SKETCH] == [(3, 3), (1, 1), (0, 2), (1, 1)]

@fig
def sketch_answer(): return row("sketch_answer", SKETCH, u=22, show=True, center_dot=True,
                                captions=["3 lines, 3 angles", "1 line, no turn", "no line, 180°", "1 line, no turn"])

PARL = outline([p for k in range(3) for p in [(2.2 * math.cos(math.radians(90 + 120 * k - 22)), 2.2 * math.sin(math.radians(90 + 120 * k - 22))),
                                                (2.2 * math.cos(math.radians(90 + 120 * k + 22)), 2.2 * math.sin(math.radians(90 + 120 * k + 22)))]])
assert sym(PARL) == (3, 3) and angles(PARL) == [120.0, 240.0, 360.0]

@fig
def parliament(): return row("parliament", [PARL], u=26, labels=False)

@fig
def parliament_answer(): return row("parliament_answer", [PARL], u=26, labels=False, show=True, center_dot=True)

CHAKRA = circle_items(2.0, 48) + circle_items(0.3, 24) + [S((0.3 * math.cos(math.radians(15 * k)), 0.3 * math.sin(math.radians(15 * k))),
                                                          (2.0 * math.cos(math.radians(15 * k)), 2.0 * math.sin(math.radians(15 * k)))) for k in range(24)]
assert sym(CHAKRA) == (24, 24)

@fig
def chakra(): return row("chakra", [CHAKRA], u=24, labels=False, w=1.6)

def tile(x, y, kind):
    """A unit square split by a diagonal into a yellow and a blue triangle; kind 0-3 turns it."""
    c = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
    a = kind % 4
    return [Pg([c[a], c[(a + 1) % 4], c[(a + 2) % 4]], YELLOW), Pg([c[(a + 2) % 4], c[(a + 3) % 4], c[a]], BLUE)]

def tiles(layout):
    items = []
    for j, rowk in enumerate(layout):
        for i, k in enumerate(rowk): items += tile(i, 3 - j, k)
    return items

TILES2 = tiles([[2, 3, 2, 3], [1, 0, 1, 0], [2, 3, 2, 3], [1, 0, 1, 0]])
TILES1 = tiles([[0, 1, 2, 3]] * 4)
TILES_LINES = (len(lines(TILES2)), len(lines(TILES1)))
assert TILES_LINES == (2, 1)

@fig
def tiles_answer():
    return row("tiles_answer", [TILES2, TILES1], u=26, show=True, captions=[f"{TILES_LINES[0]} lines", f"{TILES_LINES[1]} line"], w=1)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
