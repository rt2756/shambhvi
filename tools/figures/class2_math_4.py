"""Figures for class 2 maths Ch 4, Shadow story. Every number in a picture is computed and checked by
the script: sun shadows are found by sending a ray from the sun past the top of the stick to the ground
(length = height / tan(sun height)), torch shadows by rays from the torch past the toy to the wall
(shadow = toy x wall distance / toy distance), the carpet counts its own shapes and corners, folds are
made by reflecting corners across the fold line and the corners of each folded outline are counted,
and every repeating pattern is drawn from its rule (a turn, a count, or a list that repeats)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, WHITE = "#fff59d", "#f8bbd0", "#cfd8dc", "#c5e1a5", "#bbdefb", "#ffcc80", "#ffffff"
RED, DARK, PURPLE, SKY, SUN, LBLUE = "#e57373", "#455a64", "#9c27b0", "#e3f2fd", "#ffb300", "#1e88e5"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def arcpts(c, r, a1, a2, n=24):
    return [along(c, a1 + (a2 - a1) * k / n, r) for k in range(n + 1)]

def disc(f, c, r, fill, color=INK):
    f.poly(arcpts(c, r, 0, 360, 32)[:-1], fill=fill, color=color)

def corners(f, pts, color=ASK):
    for p in pts: f.dot(p, color=color)
    return len(pts)

# ---------------------------------------------------------------- sun shadows
STICK = 60
def shadow_len(sun_height_deg):
    return STICK / math.tan(math.radians(sun_height_deg))

SUN_TIMES = [("morning", 22, -1), ("noon", 75, 1), ("evening", 22, 1)]   # (name, sun height, side the sun is on)
assert shadow_len(22) > 2 * STICK > STICK > shadow_len(75)

@fig
def sun_shadows():
    f = Fig("sun_shadows")
    for i, (name, h, side) in enumerate(SUN_TIMES):
        x0 = i * 330 + 160
        f.seg(P(x0 - 150, 0), P(x0 + 150, 0), color=DARK, w=2)
        L = shadow_len(h)
        tip = P(x0 - side * L, 0)                       # the shadow points away from the sun
        sun = along(P(x0, STICK), 180 - h if side == -1 else h, 95)
        # the ray from the sun past the top of the stick must land on the shadow's tip
        ray_dir = dirto(sun, P(x0, STICK))
        hit = on_y(sun, ray_dir, 0)
        assert abs(hit[0] - tip[0]) < 1e-6, (name, hit, tip)
        f.seg(P(x0, 0), tip, color=DARK, w=7)
        f.seg(sun, hit, color=SUN, w=1.2, dash="5,4")
        disc(f, sun, 13, YELLOW, color=SUN)
        f.seg(P(x0, 0), P(x0, STICK), color="#8d6e63", w=5)
        f.label(P(x0, -24), name, bold=True, size=15)
        f.label(P(x0, -44), "long shadow" if L > STICK else "short shadow", size=13, color=GIVEN)
    return f

# ---------------------------------------------------------------- torch and wall
WALL, TOY = 300, 40
def torch_shadow(d):
    return TOY * WALL / d

def torch_panel(f, y0, d, title):
    torch = P(0, y0)
    box(f, -40, y0 - 9, 34, 18, fill=GREY)
    f.poly([P(-6, y0 - 9), P(0, y0 - 14), P(0, y0 + 14), P(-6, y0 + 9)], fill=YELLOW)
    top, bot = P(d, y0 + TOY / 2), P(d, y0 - TOY / 2)
    s = torch_shadow(d)
    hit_top = on_x(torch, dirto(torch, top), WALL)
    hit_bot = on_x(torch, dirto(torch, bot), WALL)
    assert abs((hit_top[1] - hit_bot[1]) - s) < 1e-6
    f.seg(torch, hit_top, color=SUN, w=1.2, dash="5,4"); f.seg(torch, hit_bot, color=SUN, w=1.2, dash="5,4")
    box(f, d - 8, y0 - TOY / 2, 16, TOY, fill=ORANGE)
    f.seg(P(WALL, y0 - 80), P(WALL, y0 + 80), color=DARK, w=3)
    f.seg(P(WALL + 4, hit_bot[1]), P(WALL + 4, hit_top[1]), color=INK, w=8)
    f.label(P(-40, y0 + 100), title, anchor="start", bold=True, size=14)
    f.label(P(WALL + 18, y0), "shadow", anchor="start", size=13, color=GIVEN)
    return s

@fig
def torch_wall():
    f = Fig("torch_wall")
    big = torch_panel(f, 0, 100, "Torch near the toy: big shadow")
    small = torch_panel(f, -230, 200, "Torch far from the toy: small shadow")
    assert big == 3 * TOY and small == 1.5 * TOY and big > small
    return f

# ---------------------------------------------------------------- shapes of shadows and traces
def shape(f, kind, c, s=30, fill=GREY, color=INK):
    """A flat shape centred at c; returns its corner points (empty for round shapes)."""
    x, y = c
    if kind == "circle":
        disc(f, c, s, fill, color); return []
    if kind == "square":
        pts = [P(x - s, y - s), P(x + s, y - s), P(x + s, y + s), P(x - s, y + s)]
    elif kind == "rectangle":
        pts = [P(x - 1.6 * s, y - s * 0.8), P(x + 1.6 * s, y - s * 0.8), P(x + 1.6 * s, y + s * 0.8), P(x - 1.6 * s, y + s * 0.8)]
    elif kind == "long rectangle":
        pts = [P(x - 2.2 * s, y - s * 0.35), P(x + 2.2 * s, y - s * 0.35), P(x + 2.2 * s, y + s * 0.35), P(x - 2.2 * s, y + s * 0.35)]
    elif kind == "triangle":
        pts = [P(x - s * 1.1, y - s), P(x + s * 1.1, y - s), P(x, y + s)]
    elif kind == "strip":
        pts = [P(x - s, y - 3), P(x + s, y - 3), P(x + s, y + 3), P(x - s, y + 3)]
    f.poly(pts, fill=fill, color=color)
    return pts

SOLIDS = [("box (cube)", "square", "square"), ("party hat (cone)", "triangle", "circle"),
          ("tin (cylinder)", "rectangle", "circle"), ("ball", "circle", "circle")]
@fig
def shadow_shapes():
    f = Fig("shadow_shapes")
    f.label(P(-70, 60), "torch from the side", anchor="end", bold=True, size=13)
    f.label(P(-70, -60), "torch from the top", anchor="end", bold=True, size=13)
    for i, (name, side, top) in enumerate(SOLIDS):
        x = i * 150
        f.label(P(x, 120), name, bold=True, size=13)
        shape(f, side, P(x, 60), 28, fill=DARK)
        shape(f, top, P(x, -60), 28, fill=DARK)
    return f

TRACES = [("bottle cap", "circle"), ("coin", "circle"), ("bangle", "circle"),
          ("eraser", "rectangle"), ("matchbox", "rectangle"), ("set square", "triangle")]
@fig
def traces():
    f = Fig("traces")
    for i, (name, kind) in enumerate(TRACES):
        x, y = (i % 3) * 170, -(i // 3) * 130
        shape(f, kind, P(x, y), 30 if kind != "circle" else 34, fill=WHITE, color=GIVEN)
        f.label(P(x, y - 54), name, bold=True, size=14)
    return f

# ---------------------------------------------------------------- hide and seek: where can each shape hide?
PLACES = [("clock", "circle"), ("plate", "circle"), ("photo frame", "rectangle"), ("door", "tall"),
          ("samosa", "triangle"), ("carrom board", "square")]
@fig
def hide_seek():
    f = Fig("hide_seek")
    for i, (name, kind) in enumerate(PLACES):
        x, y = (i % 3) * 170, -(i // 3) * 140
        if kind == "tall":
            f.poly([P(x - 22, y - 45), P(x + 22, y - 45), P(x + 22, y + 45), P(x - 22, y + 45)], fill=ORANGE)
            f.dot(P(x + 14, y), color=INK)
        else:
            shape(f, kind, P(x, y), 36, fill={"circle": BLUE, "rectangle": YELLOW, "triangle": ORANGE, "square": GREEN}[kind])
        f.label(P(x, y - 64), name, bold=True, size=14)
    return f

# ---------------------------------------------------------------- the carpet (our own design)
CARPET_W, CARPET_H = 360, 240
def carpet(name, coloured):
    f = Fig(name)
    count = {"triangle": 0, "circle": 0, "rectangle": 0, "square": 0}
    col = {"triangle": RED, "circle": "#66bb6a", "rectangle": "#ffee58", "square": "#3f51b5"}
    F = lambda k: col[k] if coloured else WHITE
    box(f, 0, 0, CARPET_W, CARPET_H, fill=WHITE)
    box(f, 30, 30, CARPET_W - 60, CARPET_H - 60, fill=WHITE)
    # border: a circle in each corner of the border and rectangles along the long sides
    for x, y in [(15, 15), (CARPET_W - 15, 15), (15, CARPET_H - 15), (CARPET_W - 15, CARPET_H - 15)]:
        disc(f, P(x, y), 10, F("circle")); count["circle"] += 1
    for y in (15, CARPET_H - 15):
        for k in range(3):
            x = 90 + k * 90
            f.poly([P(x - 28, y - 7), P(x + 28, y - 7), P(x + 28, y + 7), P(x - 28, y + 7)], fill=F("rectangle")); count["rectangle"] += 1
    # squares in the inside corners
    for x, y in [(42, 42), (CARPET_W - 62, 42), (42, CARPET_H - 62), (CARPET_W - 62, CARPET_H - 62)]:
        box(f, x, y, 20, 20, fill=F("square")); count["square"] += 1
    # a big circle in the middle with 6 triangles round it, pointing out
    c = P(CARPET_W / 2, CARPET_H / 2)
    disc(f, c, 34, F("circle")); count["circle"] += 1
    for k in range(6):
        a = 90 + k * 60
        base = along(c, a, 44)
        f.poly([along(base, a + 90, 13), along(base, a - 90, 13), along(c, a, 72)], fill=F("triangle")); count["triangle"] += 1
    assert count == CARPET_COUNT, count
    return f

CARPET_COUNT = {"triangle": 6, "circle": 5, "rectangle": 6, "square": 4}
CARPET_CORNERS = CARPET_COUNT["triangle"] * 3 + CARPET_COUNT["rectangle"] * 4 + CARPET_COUNT["square"] * 4
assert CARPET_CORNERS == 58
@fig
def carpet_q(): return carpet("carpet_q", False)
@fig
def carpet_ans(): return carpet("carpet_ans", True)

# ---------------------------------------------------------------- catch the corner (top view of the table)
TABLE = [P(0, 0), P(300, 0), P(300, 150), P(0, 150)]
KIDS = {"Udit": P(0, 0), "Seema": P(300, 0), "Naysa": P(300, 150), "Paramjeet": P(0, 150), "Wasim": P(150, 150)}
CORNER_KIDS = sorted(k for k, p in KIDS.items() if p in TABLE)
assert CORNER_KIDS == ["Naysa", "Paramjeet", "Seema", "Udit"]
@fig
def corner_game():
    f = Fig("corner_game")
    f.poly(TABLE, fill="#d7b48a")
    for name, p in KIDS.items():
        at_corner = p in TABLE
        disc(f, p, 13, GREEN if at_corner else PINK)
        dy = 30 if p[1] > 0 else -30
        f.label(add(p, (0, dy)), name, bold=True, size=14)
    f.label(P(150, -75), "Naveen (clapping, facing the wall)", size=13, color=GIVEN)
    return f

# ---------------------------------------------------------------- straight and curved edges
@fig
def edges():
    f = Fig("edges")
    # half roti: one straight edge, one curved edge, 2 corners
    pts = arcpts(P(0, 0), 50, 0, 180)
    f.poly(pts, fill=ORANGE)
    n1 = corners(f, [P(50, 0), P(-50, 0)])
    f.label(P(0, -24), "half roti", bold=True, size=14)
    # watermelon slice: two straight cuts meeting at a point, one curved rind: 3 corners
    c = P(190, -20)
    pts = [c] + arcpts(c, 75, 55, 125)
    f.poly(pts, fill=PINK, color="#2e7d32")
    n2 = corners(f, [c, along(c, 55, 75), along(c, 125, 75)])
    f.label(P(190, -44), "melon slice", bold=True, size=14)
    # coin: only a curved edge, 0 corners
    disc(f, P(360, 25), 32, YELLOW)
    f.label(P(360, -24), "coin", bold=True, size=14)
    # door with a round top: 3 straight edges, 1 curved edge, 2 corners at the floor
    pts = [P(470, -10), P(530, -10)] + arcpts(P(500, 50), 30, 0, 180)[0:] + [P(470, -10)]
    f.poly([P(470, -10), P(530, -10), P(530, 50)] + arcpts(P(500, 50), 30, 0, 180)[1:-1] + [P(470, 50)], fill=GREEN)
    n4 = corners(f, [P(470, -10), P(530, -10)])
    f.label(P(500, -34), "arched door", bold=True, size=14)
    assert (n1, n2, n4) == (2, 3, 2)
    return f

# ---------------------------------------------------------------- origami dog
def reflect(p, a, b):
    """Mirror point p across the line through a and b (this is what folding does)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    foot = P(a[0] + t * dx, a[1] + t * dy)
    return P(2 * foot[0] - p[0], 2 * foot[1] - p[1])

def cross(p1, p2, q1, q2):
    """Where segment p1p2 meets the line q1q2."""
    return meet(p1, dirto(p1, p2), q1, dirto(q1, q2))

SQ = 120
A, B, C = P(-SQ, 0), P(SQ, 0), P(0, -SQ)        # the big triangle, long fold edge on top
P1, P2 = P(-SQ * 0.35, 0), P(-SQ * 0.8, -SQ * 0.2)   # fold line for the left ear
EAR = reflect(A, P1, P2)
X = cross(P1, EAR, A, C)                        # where the ear's edge crosses the face's edge
def mirror_x(p): return P(-p[0], p[1])
DOG = [mirror_x(P1), P1, P2, EAR, X, C, mirror_x(X), mirror_x(EAR), mirror_x(P2)]
assert dist(P1, A) == dist(P1, EAR) or abs(dist(P1, A) - dist(P1, EAR)) < 1e-9   # folding keeps lengths
assert EAR[1] < X[1] and EAR[0] < X[0]          # the ear tip sticks out past the face edge
assert P2[1] > X[1] > C[1]                      # and its edge crosses the face edge between P2 and the chin
assert len(DOG) == 9

def origami_stage(f, x0, pts, title, n_expect, fill=ORANGE, crease=None):
    q = [add(p, (x0, 0)) for p in pts]
    f.poly(q, fill=fill)
    if crease: f.seg(add(crease[0], (x0, 0)), add(crease[1], (x0, 0)), color=HELP, w=1.2, dash="4,3")
    n = corners(f, q)
    assert n == n_expect
    lo = min(p[1] for p in q)
    f.label(P(x0, lo - 22), title, bold=True, size=13)
    f.label(P(x0, lo - 40), f"{n} corners", size=13, color=ASK, bold=True)

@fig
def origami():
    f = Fig("origami")
    s = 60
    origami_stage(f, 0, [P(-s, -s), P(s, -s), P(s, s), P(-s, s)], "1. square", 4)
    origami_stage(f, 190, [P(-s * 1.4, 0), P(s * 1.4, 0), P(0, -s * 1.4)], "2. fold corner to corner", 3)
    origami_stage(f, 390, [P(-s * 1.4, 0), P(s * 1.4, 0), P(0, -s * 1.4)], "3. fold and open again", 3,
                  crease=(P(0, 0), P(0, -s * 1.4)))
    return f

@fig
def origami_dog():
    f = Fig("origami_dog")
    f.poly([A, B, C], fill="#ffe0b2", color=HELP)          # the face before folding (faint)
    f.poly(DOG, fill=ORANGE)
    for p, q, e in [(P1, P2, EAR), (mirror_x(P1), mirror_x(P2), mirror_x(EAR))]:
        f.poly([p, q, e], fill="#ffb74d")
    for k, p in enumerate(DOG):
        f.dot(p, color=ASK)
        out = along(p, dirto(P(0, -40), p), 17)
        f.text(out, str(k + 1), color=ASK, bold=True, size=13)
    f.dot(P(-25, -40)); f.dot(P(25, -40)); f.dot(P(0, -88))
    return f

@fig
def fold_rectangle():
    f = Fig("fold_rectangle")
    s = 60
    origami_stage(f, 0, [P(-s, -s), P(s, -s), P(s, s), P(-s, s)], "square, folded edge to edge", 4,
                  fill=BLUE, crease=(P(0, -s), P(0, s)))
    origami_stage(f, 200, [P(-s / 2, -s), P(s / 2, -s), P(s / 2, s), P(-s / 2, s)], "you get a rectangle", 4, fill=BLUE)
    return f

# ---------------------------------------------------------------- repeating patterns
def arrow(f, x, up, color=INK):
    s = 1 if up else -1
    f.poly([P(x - 5, -s * 22), P(x + 5, -s * 22), P(x + 5, s * 4), P(x + 13, s * 4), P(x, s * 24), P(x - 13, s * 4), P(x - 5, s * 4)],
           fill=color, color=color)

def flower(f, x, petals):
    for k in range(petals):
        a = 90 + (k - (petals - 1) / 2) * 60 if petals < 5 else 90 + k * 72
        disc(f, along(P(x, 0), a, 13), 6.5, "#ab47bc")
    disc(f, P(x, 0), 5, ORANGE)

def half_circle(f, x, turn):
    """Half circle whose round side points up, then turns a quarter turn clockwise each step."""
    a0 = 0 - 90 * turn
    pts = arcpts(P(x, 0), 24, a0, a0 + 180, 16)
    f.poly(pts, fill=ORANGE)

def tri_square(f, x, k):
    """A square cut into 4 triangles by its diagonals; triangle k (0 top, 1 left, 2 bottom, 3 right) is blue."""
    s = 24
    c = P(x, 0)
    sq = [P(x - s, s), P(x - s, -s), P(x + s, -s), P(x + s, s)]   # top-left, bottom-left, bottom-right, top-right
    tris = [(sq[3], sq[0]), (sq[0], sq[1]), (sq[1], sq[2]), (sq[2], sq[3])]   # top, left, bottom, right
    for i, (p, q) in enumerate(tris):
        f.poly([c, p, q], fill=LBLUE if i == k % 4 else GREEN)

def chevrons(f, x, n, up):
    pts = [P(x + 16 * math.cos(math.radians(a)), 40 * math.sin(math.radians(a))) for a in range(0, 360, 15)]
    f.poly(pts, fill="#fff3c4")
    for k in range(n):
        y = (k - (n - 1) / 2) * 12
        s = 1 if up else -1
        f.seg(P(x - 6, y - 3 * s), P(x, y + 3 * s), color="#ad1457", w=2.6)
        f.seg(P(x, y + 3 * s), P(x + 6, y - 3 * s), color="#ad1457", w=2.6)

PATTERN_RULES = {
    "a": ("arrows", [True, False]),                       # up, down, repeat
    "b": ("flowers", [1, 3, 5]),                          # 1, 3, 5 petals, repeat
    "c": ("half circles", [0, 1, 2, 3]),                  # quarter turns
    "d": ("blue triangle", [0, 1, 2, 3]),                 # top, left, bottom, right
}
def pattern_fig(name, key, shown, extra):
    kind, unit = PATTERN_RULES[key]
    f = Fig(name)
    for i in range(shown + extra):
        x = i * 60
        item = unit[i % len(unit)]
        if i >= shown:
            box(f, x - 29, -32, 58, 64, fill="#e8f5e9", color=ANS)
        if kind == "arrows": arrow(f, x, item)
        elif kind == "flowers": flower(f, x, item)
        elif kind == "half circles": half_circle(f, x, item)
        elif kind == "blue triangle": tri_square(f, x, item)
    return f

for _k, _shown, _extra in [("a", 4, 4), ("b", 6, 3), ("c", 5, 4), ("d", 4, 4)]:
    FIGS.append((lambda k, s: (lambda: pattern_fig(f"pattern_{k}", k, s, 0)))(_k, _shown))
    FIGS.append((lambda k, s, e: (lambda: pattern_fig(f"pattern_{k}_ans", k, s, e)))(_k, _shown, _extra))

# our own chevron pattern: 1 up, 1 down, 2 up, 2 down, 3 up, 3 down ...
CHEV = [(n, up) for n in range(1, 6) for up in (True, False)]
def chevron_fig(name, shown):
    f = Fig(name)
    for i, (n, up) in enumerate(CHEV[:shown]):
        if i >= 6: box(f, i * 46 - 22, -46, 44, 92, fill="#e8f5e9", color=ANS)
        chevrons(f, i * 46, n, up)
    return f
@fig
def pattern_e(): return chevron_fig("pattern_e", 6)
@fig
def pattern_e_ans(): return chevron_fig("pattern_e_ans", 10)

def bricks(name, rows_len):
    """Three rows of bricks, yellow and red taking turns; the middle row is moved half a brick."""
    f = Fig(name)
    H, Wb = 20, 60
    for r in range(3):
        x, k = (-Wb / 2 if r == 1 else 0), 0
        while x < rows_len:
            x0, x1 = max(x, 0), min(x + Wb, rows_len)
            box(f, x0, -r * H, x1 - x0, H, fill=YELLOW if (k + r) % 2 == 0 else RED)
            x += Wb; k += 1
    return f

@fig
def bricks_q(): return bricks("bricks_q", 300)
@fig
def bricks_ans(): return bricks("bricks_ans", 600)

# ---------------------------------------------------------------- Kikku's tiles (our own path of 40 tiles)
KIKKU = list(range(1, 41, 3))
MOTHER = list(range(1, 41, 5))
BOTH = sorted(set(KIKKU) & set(MOTHER))
assert KIKKU[:8] == [1, 4, 7, 10, 13, 16, 19, 22] and MOTHER[:8] == [1, 6, 11, 16, 21, 26, 31, 36] and BOTH == [1, 16, 31]
def tiles(name, answers):
    f = Fig(name)
    for n in range(1, 41):
        r, c = divmod(n - 1, 10)
        if r % 2: c = 9 - c                     # the path snakes back and forth
        x, y = c * 50, -r * 50
        box(f, x, y, 44, 44, fill=GREEN)
        f.text(P(x + 20, y + 20), str(n), bold=True, size=13)
        if n in (1, 4) or (answers and n in KIKKU):
            f.circle(P(x + 20, y + 20), 14, color=ASK, w=2.2)
        if n in (1, 6, 11) or (answers and n in MOTHER):
            f.seg(P(x + 31, y + 31), P(x + 41, y + 41), color=LBLUE, w=2.6)
            f.seg(P(x + 31, y + 41), P(x + 41, y + 31), color=LBLUE, w=2.6)
    return f

@fig
def tiles_q(): return tiles("tiles_q", False)
@fig
def tiles_ans(): return tiles("tiles_ans", True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
