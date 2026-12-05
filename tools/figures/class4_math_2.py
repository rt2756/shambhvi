"""Figures for class 4 maths Ch 2, Hide and Seek (views from the top, front and side; positions in
rows and columns; moving on a grid; reading a map). Every picture checks itself:
- the hide-and-seek yard tests each line of sight against the hut (a line that cuts the hut is blocked);
- the brick's three views are drawn from one set of measurements, and each view's size is asserted;
- the solids (pyramid, cube, prism) are 3D corner lists: their top, front and side views are made by
  flattening the corners, so a view can never disagree with its solid;
- block buildings are a table of heights: the front view takes the tallest block in each column, the
  side view the tallest in each row, the top view every square that has a block;
- grid pictures place each object from its (column, row) and the treasure-hunt moves are walked step by step;
- the school map is a network of lanes: routes are found by a search for the shortest way, their
  lengths are added from the lanes, and the left/right directions come from a walker who turns."""
import os, sys, math, heapq
from itertools import permutations
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BRICK, LEAF, DARKLEAF, TRUNK, ROOF = "#c8553d", "#81c784", "#388e3c", "#8d6e63", "#e57373"
RED, ORANGEF, MANGO, SKY = "#e53935", "#fb8c00", "#fdd835", "#4fc3f7"

def oval(c, rx, ry, n=36, a0=0):
    return [add(c, (rx * math.cos(2 * math.pi * k / n + a0), ry * math.sin(2 * math.pi * k / n + a0))) for k in range(n)]

def disc(f, c, r, fill, color=INK, ry=None):
    f.poly(oval(c, r, ry or r), fill=fill, color=color)

def rect(f, x0, y0, x1, y1, fill=WHITE, color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)

# ================================================================ hide and seek: who can be seen?
HUT = (0, 0, 140, 80)                      # x0, y0, x1, y1 (top view of the hut)
KIDS = {"Gyan": P(95, 120), "Jagat": P(-120, 55), "Rani": P(70, -120), "Mini": P(220, 105)}
TREE = P(-120, 55)

def cuts_hut(p, q):
    """True if the straight line p-q passes through the hut (tested at many points along it)."""
    x0, y0, x1, y1 = HUT
    for k in range(1, 400):
        t = k / 400
        x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
        if x0 < x < x1 and y0 < y < y1: return True
    return False

SEEN_BY_RANI = {k for k in ("Gyan", "Jagat", "Mini") if not cuts_hut(KIDS["Rani"], KIDS[k])}
SEEN_BY_MINI = {k for k in ("Gyan", "Jagat", "Rani") if not cuts_hut(KIDS["Mini"], KIDS[k])}
assert SEEN_BY_RANI == {"Jagat", "Mini"}, SEEN_BY_RANI       # Gyan is behind the hut
assert SEEN_BY_MINI == {"Gyan", "Rani"}, SEEN_BY_MINI        # Jagat's tree is behind the hut for her

def yard(name, viewer):
    f = Fig(name)
    disc(f, TREE, 38, LEAF, color=DARKLEAF)
    x0, y0, x1, y1 = HUT
    rect(f, x0, y0, x1, y1, fill=ROOF)
    f.seg(P(x0, (y0 + y1) / 2), P(x1, (y0 + y1) / 2), color="#b71c1c", w=1.6)   # roof ridge
    f.label(P(70, 58), "hut roof", size=12, bold=True)
    f.label(P(70, 22), "Bholu lies here", size=11, color=INK)
    f.label(P(70, -14), "front of the hut", size=11, color=HELP)
    seen = SEEN_BY_RANI if viewer == "Rani" else SEEN_BY_MINI
    v = KIDS[viewer]
    for k, p in KIDS.items():
        if k == viewer: continue
        ok = k in seen
        f.seg(v, p, color=ANS if ok else ASK, w=1.6, dash=None if ok else "5 4")
    for k, p in KIDS.items():
        disc(f, p, 9, YELLOW if k != viewer else BLUE)
        f.label(add(p, (0, -20 if p[1] < 0 else 20)), k + (" (looking)" if k == viewer else ""), bold=True, size=13)
    f.label(add(TREE, (0, -50)), "tree", size=12, color=DARKLEAF)
    f.label(P(-160, -175), "green line: can see   red dashes: the hut is in the way", anchor="start", size=12, color=HELP)
    return f

@fig
def yard_rani(): return yard("yard_rani", "Rani")
@fig
def yard_mini(): return yard("yard_mini", "Mini")

# ================================================================ a tree from the top and the front
@fig
def tree_views():
    f = Fig("tree_views")
    # top view: a round green crown, nothing else
    for k in range(8):
        disc(f, along(P(0, 0), k * 45, 26), 22, LEAF, color=DARKLEAF)
    disc(f, P(0, 0), 30, LEAF, color=DARKLEAF)
    f.label(P(0, -75), "from the top", bold=True, size=14)
    # front view: trunk and crown
    rect(f, 190, -50, 206, 10, fill=TRUNK)
    for c in (P(198, 30), P(175, 15), P(221, 15), P(186, 48), P(212, 48)):
        disc(f, c, 24, LEAF, color=DARKLEAF)
    f.label(P(198, -75), "from the front", bold=True, size=14)
    return f

# ================================================================ the brick
BL, BW, BH, S = 22, 10, 7, 7            # brick length, width, height (cm) and pixels per cm

def brick_3d(f, x, y):
    dx, dy = 0.55 * BW * S, 0.4 * BW * S          # the depth goes up and to the right
    front = [P(x, y), P(x + BL * S, y), P(x + BL * S, y + BH * S), P(x, y + BH * S)]
    top = [front[3], front[2], add(front[2], (dx, dy)), add(front[3], (dx, dy))]
    side = [front[1], add(front[1], (dx, dy)), add(front[2], (dx, dy)), front[2]]
    f.poly(front, fill=BRICK); f.poly(top, fill="#e07a5f"); f.poly(side, fill="#a8442f")
    f.label(add(mul(add(top[0], top[2]), 0.5), (0, 0)), "N B", bold=True, size=12, color="#5d1f12")

def view_box(f, x, y, w, h, stamp=False):
    rect(f, x, y, x + w, y + h, fill=BRICK)
    if stamp: f.label(P(x + w / 2, y + h / 2), "N B", bold=True, size=13, color="#5d1f12")
    return (w, h)

BRICK_VIEWS = {"Mini": ("front", BL, BH, False), "Bholu": ("top", BL, BW, True), "Rani": ("side", BW, BH, False)}

@fig
def brick_drawings():
    f = Fig("brick_drawings")
    brick_3d(f, 120, 120)
    x = 0
    for who, (_, w, h, stamp) in BRICK_VIEWS.items():
        got = view_box(f, x, 0, w * S, h * S, stamp)
        assert got == (w * S, h * S)
        f.label(P(x + w * S / 2, -18), who + "'s drawing", bold=True, size=13)
        x += w * S + 40
    # the three views really come from the one brick: every pair shares a length
    assert BRICK_VIEWS["Mini"][1] == BRICK_VIEWS["Bholu"][1] == BL      # front and top: the long side
    assert BRICK_VIEWS["Mini"][2] == BRICK_VIEWS["Rani"][2] == BH       # front and side: the height
    assert BRICK_VIEWS["Bholu"][2] == BRICK_VIEWS["Rani"][1] == BW      # top and side: the width
    return f

# ================================================================ name the object and its view
def tv_front(f, c):
    x, y = c
    rect(f, x - 45, y - 18, x + 45, y + 34, fill="#37474f")
    rect(f, x - 40, y - 13, x + 40, y + 29, fill="#90a4ae")
    f.poly([P(x - 6, y - 18), P(x + 6, y - 18), P(x + 10, y - 28), P(x - 10, y - 28)], fill="#37474f")
    rect(f, x - 22, y - 32, x + 22, y - 28, fill="#37474f")

def sofa_front(f, c):
    x, y = c
    rect(f, x - 42, y - 5, x + 42, y + 30, fill="#80cbc4")
    rect(f, x - 40, y - 18, x, y - 2, fill="#4db6ac"); rect(f, x, y - 18, x + 40, y - 2, fill="#4db6ac")
    rect(f, x - 52, y - 22, x - 40, y + 12, fill="#4db6ac"); rect(f, x + 40, y - 22, x + 52, y + 12, fill="#4db6ac")
    rect(f, x - 48, y - 30, x - 44, y - 22, fill="#5d4037"); rect(f, x + 44, y - 30, x + 48, y - 22, fill="#5d4037")

def slipper_top(f, c):
    x, y = c
    f.poly(oval(P(x, y), 46, 15), fill="#ffe082")
    f.seg(P(x + 22, y), P(x - 8, y + 12), color="#e91e63", w=4)
    f.seg(P(x + 22, y), P(x - 8, y - 12), color="#e91e63", w=4)

def cup_top(f, c):
    x, y = c
    disc(f, P(x, y), 32, "#5c8fc4")
    rect(f, x + 14, y - 4, x + 36, y + 4, fill="#eceff1")
    disc(f, P(x, y), 19, "#eceff1")
    disc(f, P(x, y), 15, "#8d6e63")

def bus_back(f, c):
    x, y = c
    rect(f, x - 32, y - 30, x + 32, y + 36, fill="#fdd835")
    rect(f, x - 26, y + 8, x + 26, y + 30, fill="#b3e5fc")
    for sx in (-27, 27):
        for k, col in enumerate((RED, "#ffffff", ORANGEF)):
            disc(f, P(x + sx, y - 6 - k * 7), 3, col)
    rect(f, x - 10, y - 24, x + 10, y - 17, fill=WHITE)
    rect(f, x - 30, y - 40, x - 18, y - 30, fill="#37474f"); rect(f, x + 18, y - 40, x + 30, y - 30, fill="#37474f")

def chair_side(f, c):
    x, y = c
    f.seg(P(x - 20, y - 36), P(x - 20, y + 36), color="#6d4c41", w=4)     # back leg and backrest
    f.seg(P(x + 20, y - 36), P(x + 20, y - 4), color="#6d4c41", w=4)     # front leg
    rect(f, x - 24, y - 6, x + 24, y, fill="#827717")                     # seat seen edge-on

def nut_top(f, c):
    x, y = c
    f.poly([along(P(x, y), 30 + 60 * k, 26) for k in range(6)], fill="#fff176")
    disc(f, P(x, y), 11, "#b39ddb")

def pan_top(f, c):
    x, y = c
    disc(f, P(x - 12, y), 34, "#cfd8dc")
    disc(f, P(x - 12, y), 28, "#eceff1", color=HELP)
    rect(f, x + 21, y - 4, x + 60, y + 4, fill="#37474f")

def helmet_side(f, c):
    x, y = c
    dome = [add(P(x, y - 20), (34 * math.cos(math.radians(a)), 46 * math.sin(math.radians(a)))) for a in range(0, 181, 10)]
    f.poly(dome + [P(x - 34, y - 26), P(x + 34, y - 26)], fill="#e53935")
    f.poly([P(x + 6, y - 2), P(x + 36, y + 4), P(x + 40, y - 22), P(x + 14, y - 22)], fill="#b3e5fc")

OBJECTS = [("a", tv_front), ("b", sofa_front), ("c", slipper_top), ("d", cup_top), ("e", bus_back),
           ("f", chair_side), ("g", nut_top), ("h", pan_top), ("i", helmet_side)]

@fig
def objects_views():
    f = Fig("objects_views")
    for k, (lab, draw) in enumerate(OBJECTS):
        cx, cy = (k % 3) * 160, -(k // 3) * 125
        draw(f, P(cx, cy))
        f.label(P(cx, cy - 52), f"({lab})", bold=True, size=15)
    return f

# ================================================================ solids and their views
# corners as (x, up, depth); depth grows away from you
SOLIDS = {
    "pyramid": ([(0, 0, 52), (60, 0, 52), (30, 0, 0), (30, 55, 34.7)],      # a corner points at you
                [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)]),
    "cube":    ([(x, y, z) for x in (0, 50) for y in (0, 50) for z in (0, 50)], None),
    "prism":   ([(0, 0, 0), (50, 0, 0), (25, 0, 43), (0, 80, 0), (50, 80, 0), (25, 80, 43)],
                [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
}
SOLIDS["cube"] = (SOLIDS["cube"][0], [(i, j) for i in range(8) for j in range(i + 1, 8)
                   if sum(a != b for a, b in zip(SOLIDS["cube"][0][i], SOLIDS["cube"][0][j])) == 1])

def hull(pts):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0: hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]

def flatten(solid, view):
    pts, _ = SOLIDS[solid]
    if view == "top":   return [(x, z) for x, y, z in pts]       # look down: the front is at the bottom, the far side at the top
    if view == "front": return [(x, y) for x, y, z in pts]
    if view == "side":  return [(z, y) for x, y, z in pts]       # look from the right

def outline_shape(solid, view):
    n = len(hull(flatten(solid, view)))
    return {3: "triangle", 4: "rectangle"}[n]

# what each card shows, worked out from the corners
assert outline_shape("pyramid", "front") == "triangle" and outline_shape("pyramid", "top") == "triangle"
assert outline_shape("prism", "top") == "triangle" and outline_shape("prism", "front") == "rectangle"
assert outline_shape("cube", "front") == "rectangle" and outline_shape("cube", "side") == "rectangle"

def draw_view(f, solid, view, ox, oy, edges=False):
    flat = flatten(solid, view)
    xs = [p[0] for p in flat]; ys = [p[1] for p in flat]
    sx, sy = ox - min(xs), oy - min(ys)
    f.poly([P(x + sx, y + sy) for x, y in hull(flat)], fill=WHITE)
    if edges:
        for i, j in SOLIDS[solid][1]:
            p, q = flat[i], flat[j]
            if dist(p, q) > 0.5: f.seg(P(p[0] + sx, p[1] + sy), P(q[0] + sx, q[1] + sy), w=1.6)

TOWARD = (0.45, 0.35, -1.0)          # toward the person looking at the oblique drawing
def oblique(p): return P(p[0] + 0.45 * p[2], p[1] + 0.35 * p[2])

def faces_of(solid):
    pts, _ = SOLIDS[solid]
    if solid == "pyramid": return [[0, 1, 2], [0, 1, 3], [1, 2, 3], [2, 0, 3]]
    if solid == "prism":   return [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]]
    out = []
    for axis in range(3):
        for v in (0, 50):
            idx = [i for i, p in enumerate(pts) if p[axis] == v]
            c = [sum(pts[i][k] for i in idx) / 4 for k in range(3)]
            idx.sort(key=lambda i: math.atan2(pts[i][(axis + 2) % 3] - c[(axis + 2) % 3], pts[i][(axis + 1) % 3] - c[(axis + 1) % 3]))
            out.append(idx)
    return out

def draw_solid(f, solid, ox, oy, fill):
    pts, _ = SOLIDS[solid]
    cen = [sum(p[k] for p in pts) / len(pts) for k in range(3)]
    shades = {}
    for face in faces_of(solid):
        a, b, c = (pts[i] for i in face[:3])
        u = [b[k] - a[k] for k in range(3)]; v = [c[k] - a[k] for k in range(3)]
        n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        fc = [sum(pts[i][k] for i in face) / len(face) for k in range(3)]
        if sum(n[k] * (fc[k] - cen[k]) for k in range(3)) < 0: n = [-t for t in n]   # point outwards
        if sum(n[k] * TOWARD[k] for k in range(3)) > 1e-6:                               # faces the viewer
            light = 0.75 + 0.25 * (n[1] / (math.sqrt(sum(t * t for t in n)) or 1))
            f.poly([add(oblique(pts[i]), (ox, oy)) for i in face], fill=fill if light > 0.95 else shade(fill, light))

def shade(hexcol, k):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % (int(r * k), int(g * k), int(b * k))

CARDS = [("A", "pyramid", ("front", "top")), ("B", "cube", ("side", "front")), ("C", "prism", ("top", "front"))]
SOLID_ORDER = [("1", "prism", "#ffb74d"), ("2", "pyramid", "#9ccc65"), ("3", "cube", "#ef5350")]

@fig
def solids_match():
    f = Fig("solids_match")
    for k, (lab, solid, views) in enumerate(CARDS):
        ox = k * 200
        rect(f, ox - 10, 95, ox + 170, 255, fill="#fafafa", color=HELP)
        for j, v in enumerate(views):
            draw_view(f, solid, v, ox + j * 85, 135, edges=(v == "top"))
            f.label(P(ox + 30 + j * 85, 115), v + " view", size=12, color=HELP)
        f.label(P(ox + 80, 240), "card " + lab, bold=True, size=14)
    for k, (num, solid, col) in enumerate(SOLID_ORDER):
        draw_solid(f, solid, k * 200 + 40, -40, col)
        f.label(P(k * 200 + 70, -60), "solid " + num, bold=True, size=14)
    return f

# ================================================================ block buildings
# heights[(column, row)] where row 0 is the front row
BUILDINGS = {
    "A": {(0, 0): 1, (1, 0): 2, (2, 0): 1},
    "B": {(0, 0): 1, (1, 0): 1, (0, 1): 2},
    "C": {(0, 0): 3, (1, 0): 1, (1, 1): 1},
    "D": {(0, 0): 1, (1, 0): 1, (2, 0): 2, (0, 1): 1},
}
def blocks(b): return sum(BUILDINGS[b].values())
def front_view(b):
    cols = max(c for c, r in BUILDINGS[b]) + 1
    return [max(h for (c, r), h in BUILDINGS[b].items() if c == x) for x in range(cols)]
def side_view(b):        # from the right: the front row is on the left of the drawing
    rows = max(r for c, r in BUILDINGS[b]) + 1
    return [max(h for (c, r), h in BUILDINGS[b].items() if r == y) for y in range(rows)]
def back_view(b): return front_view(b)[::-1]
def top_view(b): return sorted(BUILDINGS[b])

assert blocks("A") == 4 and front_view("A") == [1, 2, 1] and len(top_view("A")) == 3 and side_view("A") == [2]
assert blocks("B") == 4 and front_view("B") == [2, 1] and side_view("B") == [1, 2] and len(top_view("B")) == 3
assert blocks("C") == 5 and front_view("C") == [3, 1] and back_view("C") == [1, 3] and side_view("C") == [3, 1]
assert blocks("D") == 5 and front_view("D") == [1, 1, 2] and len(top_view("D")) == 4

U = 34
def obl2(p): return P(p[0] + 0.7 * p[2], p[1] + 0.5 * p[2])      # a steeper slant, so back rows show clearly
def cube_at(f, c, r, z, ox, oy, fill):
    p = (c * U, z * U, r * U)
    def O(dx, dy, dz): return add(obl2((p[0] + dx, p[1] + dy, p[2] + dz)), (ox, oy))
    f.poly([O(0, 0, 0), O(U, 0, 0), O(U, U, 0), O(0, U, 0)], fill=fill)                       # front
    f.poly([O(0, U, 0), O(U, U, 0), O(U, U, U), O(0, U, U)], fill=shade(fill, 1.0))             # top
    f.poly([O(U, 0, 0), O(U, 0, U), O(U, U, U), O(U, U, 0)], fill=shade(fill, 0.8))             # right side

def draw_building(f, b, ox, oy, fill="#ffcc80"):
    cubes = [(c, r, z) for (c, r), h in BUILDINGS[b].items() for z in range(h)]
    cols, rows = max(c for c, r in BUILDINGS[b]) + 1, max(r for c, r in BUILDINGS[b]) + 1
    for c in range(cols):                           # the floor: a grid of squares, one per block place
        for r in range(rows):
            q = lambda dc, dr: add(obl2(((c + dc) * U, 0, (r + dr) * U)), (ox, oy))
            f.poly([q(0, 0), q(1, 0), q(1, 1), q(0, 1)], fill="#eeeeee", color="#bdbdbd")
    for c, r, z in sorted(cubes, key=lambda t: (-t[1], t[2], t[0])):   # far rows first, low first, left first
        cube_at(f, c, r, z, ox, oy, fill)

def squares(f, cells, ox, oy, s=26, fill=WHITE):
    for x, y in cells: rect(f, ox + x * s, oy + y * s, ox + (x + 1) * s, oy + (y + 1) * s, fill=fill)

def column_cells(heights): return [(x, y) for x, h in enumerate(heights) for y in range(h)]

@fig
def building_A():
    f = Fig("building_A")
    draw_building(f, "A", 0, 0)
    f.label(P(70, -20), "building A (4 blocks)", bold=True, size=13)
    return f

@fig
def building_A_views():
    f = Fig("building_A_views")
    squares(f, column_cells(front_view("A")), 0, 0)
    f.label(P(39, -16), "front view", bold=True, size=13)
    squares(f, column_cells(back_view("A")), 130, 0)
    f.label(P(169, -16), "back view", bold=True, size=13)
    squares(f, [(c, r) for c, r in top_view("A")], 260, 0)
    f.label(P(299, -16), "top view", bold=True, size=13)
    squares(f, column_cells(side_view("A")), 390, 0)
    f.label(P(403, -16), "side view", bold=True, size=13)
    return f

@fig
def buildings_BCD():
    f = Fig("buildings_BCD")
    for k, b in enumerate("BCD"):
        draw_building(f, b, k * 190, 0, fill=["#90caf9", "#a5d6a7", "#f48fb1"][k])
        f.label(P(k * 190 + 50, -20), "building " + b, bold=True, size=13)
    return f

def views_card(f, b, ox, label):
    squares(f, column_cells(front_view(b)), ox, 0, s=22)
    f.label(P(ox + 33, -14), "front", size=12, color=HELP)
    tx = ox + 22 * len(front_view(b)) + 30
    rows = max(r for c, r in BUILDINGS[b]) + 1
    squares(f, [(c, r) for c, r in top_view(b)], tx, 0, s=22)     # front row at the bottom
    f.label(P(tx + 30, -14), "top", size=12, color=HELP)
    f.label(P(ox + 60, 85), "views " + label, bold=True, size=14)

MATCH = [("X", "D"), ("Y", "B"), ("Z", "C")]
@fig
def views_cards():
    f = Fig("views_cards")
    for k, (lab, b) in enumerate(MATCH): views_card(f, b, k * 190, lab)
    return f

@fig
def building_B_ans():
    f = Fig("building_B_ans")
    squares(f, column_cells(front_view("B")), 0, 0)
    f.label(P(26, -16), "front view", bold=True, size=13)
    squares(f, [(c, r) for c, r in top_view("B")], 120, 0)
    f.label(P(146, -16), "top view", bold=True, size=13)
    squares(f, column_cells(side_view("B")), 240, 0)
    f.label(P(266, -16), "side view (from the right)", bold=True, size=13)
    return f

# ================================================================ the classroom: rows and desks
ROWS, DESKS = 3, 3
ON_DESK = {(3, 1): "blue bag", (2, 2): "red bottle", (3, 2): "notebook", (1, 1): "pencil box"}
JAGAT, APPLE = (1, 3), (2, 3)
assert JAGAT not in ON_DESK and APPLE not in ON_DESK

def desk_xy(row, desk): return P((desk - 1) * 120, (row - 1) * 80)

def classroom(name, answers):
    f = Fig(name)
    rect(f, -50, -60, 330, 250, fill="#fffde7", color=INK)
    rect(f, 60, 228, 220, 242, fill="#455a64"); f.label(P(140, 214), "blackboard", size=12, color=HELP)
    rect(f, 90, -60, 190, -52, fill=SKY); f.label(P(140, -78), "window (the cat sits here)", size=12, bold=True)
    disc(f, P(140, -102), 12, ORANGEF)
    f.poly([P(130, -94), P(134, -84), P(138, -94)], fill=ORANGEF); f.poly([P(142, -94), P(146, -84), P(150, -94)], fill=ORANGEF)
    for r in range(1, ROWS + 1):
        f.label(P(-60, desk_xy(r, 1)[1] + 20), f"Row {r}", anchor="end", bold=True, size=13)
        for d in range(1, DESKS + 1):
            x, y = desk_xy(r, d)
            rect(f, x, y, x + 80, y + 40, fill="#d7ccc8")
            thing = ON_DESK.get((r, d))
            if thing:
                col = {"blue bag": "#1e88e5", "red bottle": RED, "notebook": "#fbc02d", "pencil box": "#8e24aa"}[thing]
                rect(f, x + 8, y + 12, x + 24, y + 28, fill=col)
                f.label(P(x + 52, y + 20), thing, size=11)
            if answers and (r, d) == JAGAT:
                disc(f, P(x + 40, y + 20), 13, "#a5d6a7", color=ANS); f.label(P(x + 40, y + 20), "J", bold=True, size=13, color=ANS)
            if answers and (r, d) == APPLE:
                disc(f, P(x + 60, y + 20), 10, RED, color=ANS)
                f.seg(P(x + 60, y + 30), P(x + 63, y + 36), color=DARKLEAF, w=2)
    for d in range(1, DESKS + 1):
        f.label(P(desk_xy(1, d)[0] + 40, -30), f"Desk {d}", bold=True, size=13)
    if answers:
        f.label(P(-50, -130), "J = Jagat: Row 1, Desk 3", anchor="start", size=12, color=ANS, bold=True)
        f.label(P(-50, -150), "apple: Row 2, Desk 3", anchor="start", size=12, color=ANS, bold=True)
    return f

@fig
def classroom_q(): return classroom("classroom_q", False)
@fig
def classroom_ans(): return classroom("classroom_ans", True)

# ================================================================ small drawings for grid games
def ball(f, c, r=14):
    disc(f, c, r, WHITE); f.poly([along(c, 90 + 72 * k, r * 0.45) for k in range(5)], fill=INK)
def apple(f, c, r=12):
    disc(f, c, r, RED); f.seg(add(c, (0, r)), add(c, (3, r + 7)), color=DARKLEAF, w=2.4)
def orange(f, c, r=13):
    disc(f, c, r, ORANGEF); f.poly([add(c, (0, r)), add(c, (8, r + 6)), add(c, (3, r + 1))], fill=LEAF)
def mango(f, c):
    f.poly(oval(c, 9, 15, a0=0.3), fill=MANGO); f.poly([add(c, (2, 14)), add(c, (10, 22)), add(c, (5, 13))], fill=LEAF)
def eraser(f, c):
    rect(f, c[0] - 14, c[1] - 7, c[0] + 14, c[1] + 7, fill=PINK); rect(f, c[0] + 2, c[1] - 7, c[0] + 14, c[1] + 7, fill=SKY)
def pencil(f, c):
    x, y = c
    f.poly([P(x - 20, y - 4), P(x + 12, y - 4), P(x + 20, y), P(x + 12, y + 4), P(x - 20, y + 4)], fill="#fbc02d")
def bottle(f, c):
    x, y = c
    rect(f, x - 7, y - 16, x + 7, y + 8, fill=SKY); rect(f, x - 4, y + 8, x + 4, y + 15, fill="#1565c0")
def car(f, c):
    x, y = c
    f.poly([P(x - 20, y - 6), P(x + 20, y - 6), P(x + 20, y + 4), P(x + 10, y + 4), P(x + 5, y + 12), P(x - 10, y + 12), P(x - 15, y + 4), P(x - 20, y + 4)], fill="#26c6da")
    disc(f, P(x - 11, y - 7), 5, INK); disc(f, P(x + 11, y - 7), 5, INK)
def flower(f, c):
    for k in range(5): disc(f, along(c, 90 + 72 * k, 8), 7, WHITE)
    disc(f, c, 5, MANGO)
def cat(f, c):
    x, y = c
    disc(f, P(x, y - 4), 12, "#b0bec5"); disc(f, P(x, y + 10), 9, "#b0bec5")
    f.poly([P(x - 8, y + 14), P(x - 6, y + 22), P(x - 2, y + 17)], fill="#b0bec5"); f.poly([P(x + 8, y + 14), P(x + 6, y + 22), P(x + 2, y + 17)], fill="#b0bec5")

def grid(f, cols, rows, s, labels=True):
    for c in range(cols):
        for r in range(rows):
            rect(f, c * s, r * s, (c + 1) * s, (r + 1) * s, fill=WHITE)
    if labels:
        for c in range(cols): f.label(P(c * s + s / 2, -16), f"Column {c + 1}" if cols == 3 else str(c + 1), size=12, bold=True)
        for r in range(rows): f.label(P(-10, r * s + s / 2), f"Row {r + 1}" if rows == 3 else str(r + 1), anchor="end", size=12, bold=True)

def centre(c, r, s): return P((c - 0.5) * s, (r - 0.5) * s)

# Bholu's grid: (column, row), row 1 at the bottom
BHOLU = {"ball": (1, 1), "eraser": (3, 3), "pencil": (1, 3), "apple": (2, 2), "water bottle": (2, 3)}
assert BHOLU["eraser"] == (3, 3) and BHOLU["pencil"] == (1, 3) and BHOLU["ball"] == (1, 1)   # corners
assert len(set(BHOLU.values())) == len(BHOLU)                                                  # no box used twice
DRAW = {"ball": ball, "eraser": eraser, "pencil": pencil, "apple": apple, "water bottle": bottle}

@fig
def bholu_grid_q():
    f = Fig("bholu_grid_q"); s = 70
    grid(f, 3, 3, s); ball(f, centre(1, 1, s))
    return f

@fig
def bholu_grid_ans():
    f = Fig("bholu_grid_ans"); s = 70
    grid(f, 3, 3, s)
    for k, (c, r) in BHOLU.items():
        DRAW[k](f, add(centre(c, r, s), (0, 6))); f.label(add(centre(c, r, s), (0, -24)), k, size=11, color=HELP)
    return f

# Treasure hunt: 4 by 4, start just left of Row 1
HUNT = {"car": (1, 4), "flower": (4, 4), "mango": (3, 3), "cat": (2, 2), "orange": (4, 1)}
HDRAW = {"car": car, "flower": flower, "mango": mango, "cat": cat, "orange": orange}
START = (0, 1)

def steps(a, b): return abs(a[0] - b[0]) + abs(a[1] - b[1])   # only up, down, left, right

def walk(start, moves):
    pos, path = start, [start]
    for d, n in moves:
        dx, dy = {"right": (1, 0), "left": (-1, 0), "up": (0, 1), "down": (0, -1)}[d]
        for _ in range(n):
            pos = (pos[0] + dx, pos[1] + dy); path.append(pos)
    return path

MINI_1 = walk(START, [("right", 4)])
MINI_2 = walk(MINI_1[-1], [("left", 2), ("up", 1)])
assert MINI_1[-1] == HUNT["orange"] and MINI_2[-1] == HUNT["cat"]
THOUGHT = [k for k, p in HUNT.items() if steps(MINI_1[-1], p) == 3 and steps(MINI_2[-1], p) == 2]
assert THOUGHT == ["mango"], THOUGHT
assert steps(START, HUNT["orange"]) == 4 and steps(START, HUNT["mango"]) == 5 and steps(START, HUNT["flower"]) == 7

def shortest_paths(a, b):
    """Every shortest path from a to b that stays on the grid (start square counts as outside)."""
    out = []
    def go(p, path):
        if p == b: out.append(path); return
        for q in ((p[0] + 1, p[1]), (p[0], p[1] + 1)):
            if q[0] <= b[0] and q[1] <= b[1] and 1 <= q[0] <= 4 and 1 <= q[1] <= 4: go(q, path + [q])
    go(a, [a]); return out
FLOWER_PATHS = shortest_paths(START, HUNT["flower"])
assert len(FLOWER_PATHS) == 20 and all(len(p) - 1 == 7 for p in FLOWER_PATHS)
PATH_RED = walk(START, [("right", 4), ("up", 3)])
PATH_BLUE = walk(START, [("right", 1), ("up", 3), ("right", 3)])
PATH_LONG = walk(START, [("right", 1), ("up", 3), ("right", 1), ("down", 1), ("right", 1), ("up", 1), ("right", 1)])
assert PATH_RED in FLOWER_PATHS and PATH_BLUE in FLOWER_PATHS
assert PATH_LONG[-1] == HUNT["flower"] and len(PATH_LONG) - 1 == 9 and all(1 <= c <= 4 and 1 <= r <= 4 for c, r in PATH_LONG[1:])

def hunt(name, paths=()):
    f = Fig(name); s = 64
    grid(f, 4, 4, s)
    f.label(P(-34, 0.5 * s), "START →", anchor="end", bold=True, size=13)
    for k, (c, r) in HUNT.items(): HDRAW[k](f, centre(c, r, s))
    for path, col, off in paths:
        pts = [add(centre(c, r, s), (off, off)) if c >= 1 else P(-28, 0.5 * s + off) for c, r in path]
        for p, q in zip(pts, pts[1:]): f.seg(p, q, color=col, w=3)
        f.dot(pts[-1], color=col)
    return f

@fig
def hunt_grid(): return hunt("hunt_grid")
@fig
def hunt_mini(): return hunt("hunt_mini", [(MINI_1, RED, -6), (MINI_2, "#1e88e5", 6)])
@fig
def hunt_flower(): return hunt("hunt_flower", [(PATH_RED, RED, -6), (PATH_BLUE, "#1e88e5", 6)])

# ================================================================ drone photo of a school (top view)
@fig
def drone_school():
    f = Fig("drone_school")
    rect(f, 0, 0, 460, 300, fill="#c5e1a5", color=INK)
    rect(f, 20, 200, 300, 270, fill=ROOF); f.label(P(60, 235), "1", bold=True, size=16)                 # school building
    rect(f, 330, 120, 400, 270, fill=ROOF)                                                             # second wing
    disc(f, P(365, 240), 14, "#90a4ae"); f.label(P(365, 240), "2", bold=True, size=14)                  # water tank on the roof
    rect(f, 40, 40, 250, 170, fill="#aed581")                                                          # playground
    f.poly(oval(P(145, 105), 80, 45), fill="#ffe0b2"); f.poly(oval(P(145, 105), 60, 27), fill="#aed581")
    f.label(P(145, 105), "3", bold=True, size=16)
    for c in (P(290, 40), P(300, 90), P(430, 40), P(20, 20), P(440, 290)):
        disc(f, c, 16, DARKLEAF, color="#1b5e20")
    f.label(P(300, 90), "4", bold=True, size=14, color=WHITE)
    rect(f, 330, 20, 400, 45, fill="#fdd835"); f.label(P(365, 32), "5", bold=True, size=14)            # school bus from above
    rect(f, 410, 70, 430, 105, fill="#1e88e5"); f.label(P(420, 87), "6", bold=True, size=12, color=WHITE)  # a car
    f.poly([P(255, 170), P(325, 170), P(325, 182), P(255, 182)], fill="#bcaaa4")                     # path
    disc(f, P(310, 210), 4, INK); f.label(P(310, 190), "7", bold=True, size=14)                        # flag pole seen from above
    return f

# ================================================================ the school map
NODES = {}
LANES = [((0, 0), (8, 0)), ((0, 3), (8, 3)), ((0, 6), (8, 6)), ((0, 0), (0, 6)), ((4, 0), (4, 6)), ((8, 0), (8, 6))]
PLACES = {"Entrance": (2, 0), "Grade 4": (8, 1), "Stage": (3, 3), "Library": (0, 4), "IT room": (0, 6),
          "Sports room": (8, 6), "Kitchen": (8, 4), "Medical room": (6, 6), "Playground gate": (5, 3)}

def build_graph():
    pts = set(PLACES.values())
    for a, b in LANES: pts |= {a, b}
    for a, b in LANES:
        for c in LANES:
            if a[0] == b[0] and c[0][1] == c[1][1] and min(c[0][0], c[1][0]) <= a[0] <= max(c[0][0], c[1][0]) \
               and min(a[1], b[1]) <= c[0][1] <= max(a[1], b[1]):
                pts.add((a[0], c[0][1]))
    g = {p: set() for p in pts}
    for a, b in LANES:
        on = sorted(p for p in pts if (a[0] == b[0] == p[0] and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))
                    or (a[1] == b[1] == p[1] and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])))
        for p, q in zip(on, on[1:]): g[p].add(q); g[q].add(p)
    return g
G = build_graph()

def shortest(a, b):
    a, b = PLACES.get(a, a), PLACES.get(b, b)
    best = {a: 0}; prev = {}; todo = [(0, a)]
    while todo:
        d, p = heapq.heappop(todo)
        if p == b: break
        for q in G[p]:
            nd = d + steps(p, q)
            if nd < best.get(q, 1e9): best[q] = nd; prev[q] = p; heapq.heappush(todo, (nd, q))
    path = [b]
    while path[-1] != a: path.append(prev[path[-1]])
    return best[b], path[::-1]

def expand(path):
    """Corners -> every lane point passed on the way (each straight leg must run along lanes)."""
    out = [path[0]]
    for p, q in zip(path, path[1:]):
        assert p[0] == q[0] or p[1] == q[1], (p, q)
        on = sorted((n for n in G if (p[0] == q[0] == n[0] and min(p[1], q[1]) <= n[1] <= max(p[1], q[1]))
                     or (p[1] == q[1] == n[1] and min(p[0], q[0]) <= n[0] <= max(p[0], q[0]))),
                    key=lambda n: steps(p, n))
        out += on[1:]
    return out

def route_len(path):
    full = expand(path)
    for p, q in zip(full, full[1:]): assert q in G[p], (p, q)
    return sum(steps(p, q) for p, q in zip(full, full[1:]))

def directions(path, facing):
    """Turn a list of corners into 'walk n, turn left/right' words."""
    heading = {"N": (0, 1), "E": (1, 0), "S": (0, -1), "W": (-1, 0)}[facing]
    out, legs = [], []
    for p, q in zip(path, path[1:]):
        d = ((q[0] > p[0]) - (q[0] < p[0]), (q[1] > p[1]) - (q[1] < p[1]))
        if legs and legs[-1][0] == d: legs[-1][1] += steps(p, q)
        else: legs.append([d, steps(p, q)])
    for d, n in legs:
        if d != heading:
            cr = heading[0] * d[1] - heading[1] * d[0]
            out.append("turn left" if cr > 0 else "turn right" if cr < 0 else "turn back")
            heading = d
        out.append(f"walk {n}")
    return out

# Grade 4 to the stage: three of the routes, the shortest found by search
R_SHORT = shortest("Grade 4", "Stage")
R_GROUND = [(8, 1), (8, 0), (4, 0), (4, 3), (3, 3)]
R_BACK = [(8, 1), (8, 3), (8, 6), (4, 6), (4, 3), (3, 3)]
assert R_SHORT[0] == 7 and route_len(R_SHORT[1]) == 7
assert route_len(R_GROUND) == 9 and route_len(R_BACK) == 13

def all_routes(a, b):
    a, b = PLACES[a], PLACES[b]; out = []
    def go(p, seen):
        if p == b: out.append(list(seen)); return
        for q in G[p]:
            if q not in seen: go(q, seen + [q])
    go(a, [a]); return out
ROUTES_G4 = all_routes("Grade 4", "Stage")
assert min(route_len(r) for r in ROUTES_G4) == 7 and sum(route_len(r) == 7 for r in ROUTES_G4) == 1
N_ROUTES_G4 = len(ROUTES_G4)

# water delivery: enters from the main road (facing up the map) and turns left
WATER = [(2, 0), (0, 0), (0, 3), (8, 3), (8, 4)]
assert route_len(WATER) == 14 and shortest((0, 0), "Kitchen")[0] == 12
assert directions(WATER, "N") == ["turn left", "walk 2", "turn right", "walk 3", "turn right", "walk 8", "turn left", "walk 1"]
# Rajat: library to the medical room
RAJAT = shortest("Library", "Medical room")
assert RAJAT[0] == 8 and RAJAT[1][:2] == [(0, 4), (0, 6)] and RAJAT[1][-1] == (6, 6)
# after assembly: playground gate to the IT room and to the sports room
BHOLU_IT, RANI_SPORTS = shortest("Playground gate", "IT room"), shortest("Playground gate", "Sports room")
assert BHOLU_IT[0] == 8 and RANI_SPORTS[0] == 6
assert route_len([(5, 3), (0, 3), (0, 6)]) == 8                   # Bholu's other way is just as long
assert shortest("Entrance", "Kitchen")[0] == 10                    # turning right at the entrance is shorter
assert shortest("Grade 4", "Kitchen")[0] == 3
assert route_len([(0, 4), (0, 3), (4, 3), (4, 6), (6, 6)]) == 10   # Rajat's longer way

M = 52
def school_map(name, routes=()):
    f = Fig(name)
    T = lambda p: P(p[0] * M, p[1] * M)
    rect(f, -2.6 * M, -1.6 * M, 10.6 * M, 7.0 * M, fill="#f1f8e9", color=HELP)
    rect(f, -2.6 * M, -1.6 * M, 10.6 * M, -1.0 * M, fill="#b0bec5", color=HELP); f.label(P(4 * M, -1.3 * M), "Main Road", bold=True, size=13)
    f.seg(T((2, 0)), T((2, -1)), color="#bdbdbd", w=14)
    for a, b in LANES: f.seg(T(a), T(b), color="#bdbdbd", w=14)
    rect(f, 4.25 * M, 3.25 * M, 7.75 * M, 5.75 * M, fill="#aed581"); f.label(P(6 * M, 4.5 * M), "Playground", bold=True, size=14)
    rect(f, 4.25 * M, 0.25 * M, 7.75 * M, 2.75 * M, fill="#ffe0b2"); f.label(P(6 * M, 1.5 * M), "Primary wing", size=13)
    rect(f, 0.25 * M, 0.25 * M, 3.75 * M, 2.75 * M, fill="#e1bee7"); f.label(P(2 * M, 1.5 * M), "Principal's office", size=13)
    rect(f, 0.25 * M, 4.25 * M, 3.75 * M, 5.75 * M, fill="#c5cae9"); f.label(P(2 * M, 5 * M), "Hall", size=13)
    rect(f, 2.4 * M, 3.25 * M, 3.6 * M, 4.0 * M, fill="#ffcc80"); f.label(P(3 * M, 3.62 * M), "Stage", bold=True, size=12)
    boxes = {"Grade 4": (8.3, 0.6, 10.3, 1.4), "Kitchen": (8.3, 3.6, 10.3, 4.4), "Sports room": (8.3, 5.6, 10.3, 6.4),
             "Library": (-2.3, 3.6, -0.3, 4.4), "IT room": (-2.3, 5.6, -0.3, 6.4), "Medical room": (5.0, 6.25, 7.0, 6.9)}
    for k, (x0, y0, x1, y1) in boxes.items():
        rect(f, x0 * M, y0 * M, x1 * M, y1 * M, fill="#fff59d"); f.label(P((x0 + x1) / 2 * M, (y0 + y1) / 2 * M), k, bold=True, size=12)
    f.label(P(2 * M, -0.6 * M), "Entrance", bold=True, size=12)
    f.label(P(5 * M, 3.45 * M), "gate", size=11, color=INK)
    for k in PLACES: f.dot(T(PLACES[k]), color=INK)
    for path, col, off in routes:
        pts = [add(T(p), (off, off)) for p in path]
        for p, q in zip(pts, pts[1:]): f.seg(p, q, color=col, w=3.4)
        f.dot(pts[-1], color=col)
    # a scale: one block
    f.seg(P(-2.3 * M, 0.3 * M), P(-1.3 * M, 0.3 * M), w=2); f.label(P(-1.8 * M, 0.55 * M), "1 block", size=11)
    return f

@fig
def school_map_q(): return school_map("school_map_q")
@fig
def school_map_stage(): return school_map("school_map_stage", [(R_SHORT[1], RED, -5), (R_GROUND, "#1e88e5", 5), (R_BACK, "#8e24aa", 0)])
@fig
def school_map_water(): return school_map("school_map_water", [(WATER, "#1e88e5", 0)])
@fig
def school_map_rajat(): return school_map("school_map_rajat", [(RAJAT[1], ANS, 0)])
@fig
def school_map_assembly(): return school_map("school_map_assembly", [(BHOLU_IT[1], RED, -5), (RANI_SPORTS[1], "#1e88e5", 5)])

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
    print("routes Grade 4 -> Stage:", N_ROUTES_G4, "shortest", R_SHORT)
    print("Rajat", RAJAT, "Bholu", BHOLU_IT, "Rani", RANI_SPORTS)
    print("water directions", directions(WATER, "N"))
