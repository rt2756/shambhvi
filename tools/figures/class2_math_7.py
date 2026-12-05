"""Figures for class 2 maths Ch 7, Rani's Gift (measuring with handspans and blocks, long and short
paths, heavy and light, the balance, how much a bottle holds). Every picture checks its own numbers:
the bed is one length and each person's handspan is that length divided by their count (so 10, 8 and
14 spans all fit exactly); paths are lists of unit steps on a grid and their lengths are counted from
the steps (and checked to really go from start to end); toys stand next to a block tower and their
tops are drawn at their block count; the balance tilts only by comparing the weights on its two pans
(level only when they are equal); the bottles hold as many glasses as are drawn beside them."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WOOD, WATER, RED, LEMON = "#c8a26b", "#b3e5fc", "#ef9a9a", "#fff176"

# ---------------------------------------------------------------- the king's bed
BED = 280                      # the bed's length in drawing units
SPANS = [("carpenter", 10, ORANGE), ("Raja", 8, BLUE), ("child", 14, GREEN)]

@fig
def bed_spans():
    f = Fig("bed_spans")
    box(f, 0, 0, BED, 40, fill=WOOD)
    f.text(P(BED / 2, 20), "the bed", bold=True)
    y = -30
    for who, n, col in SPANS:
        span = BED / n
        for i in range(n):
            box(f, i * span, y, span, 18, fill=col)
        assert abs(n * span - BED) < 1e-9
        f.label(P(BED + 12, y + 9), f"{n} spans of the {who}", anchor="start", size=13, bold=True)
        y -= 30
    return f

# ---------------------------------------------------------------- paths on a grid
def path_len(start, moves):
    """moves: a string of R, L, U, D unit steps. Returns the end point and the number of steps."""
    x, y = start; pts = [start]
    for m in moves:
        dx, dy = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}[m]
        x, y = x + dx, y + dy; pts.append((x, y))
    assert len(set(pts)) == len(pts), "a path must not cross itself"
    return pts, len(moves)

def grid_path(f, ox, moves, cell=40, n=3, color=ASK, name=None):
    for i in range(n + 1):
        f.seg(P(ox + i * cell, 0), P(ox + i * cell, n * cell), color="#90caf9", w=1.2)
        f.seg(P(ox, i * cell), P(ox + n * cell, i * cell), color="#90caf9", w=1.2)
    pts, k = path_len((0, n), moves)
    assert pts[-1] == (n, 0), (moves, pts[-1])
    for a, b in zip(pts, pts[1:]):
        f.seg(P(ox + a[0] * cell, a[1] * cell), P(ox + b[0] * cell, b[1] * cell), color=color, w=4)
    f.dot(P(ox, n * cell), color=ASK); f.dot(P(ox + n * cell, 0), color=ASK)
    f.text(P(ox - 12, n * cell + 8), "A", bold=True, color=GIVEN)
    f.text(P(ox + n * cell + 12, -8), "B", bold=True, color=GIVEN)
    if name: f.text(P(ox + n * cell / 2, -28), name, bold=True)
    return k

GRID = [("Path 1", "DRRDDR"), ("Path 2", "RDDLDRRR"), ("Path 3", "DRDRDR")]
# Path 2 reads: right 1, down 2, left 1, down 1, right 3
GRID_LENS = {"Path 1": 6, "Path 2": 8, "Path 3": 6}

@fig
def paths_grid():
    f = Fig("paths_grid")
    for i, (nm, mv) in enumerate(GRID):
        k = grid_path(f, i * 190, mv, name=nm)
        assert k == GRID_LENS[nm], (nm, k)
    return f

GRID2 = [("Path P", "DDDRRR"), ("Path Q", "RRDLLDDRRR"), ("Path R", "DRDRDR")]
GRID2_LENS = {"Path P": 6, "Path Q": 10, "Path R": 6}

@fig
def paths_grid_q():
    f = Fig("paths_grid_q")
    for i, (nm, mv) in enumerate(GRID2):
        k = grid_path(f, i * 190, mv, name=nm)
        assert k == GRID2_LENS[nm], (nm, k)
    return f

# ---------------------------------------------------------------- Kavita's way to school (a street map)
# Streets are the lines of a 5 x 2 grid of blocks; home at the top-left corner, school at the bottom-right.
ROUTES = [("red way", "RRRRRDD", ASK), ("blue way", "DDRRRRR", GIVEN), ("green way", "RRRDLLDRRRR", ANS)]
ROUTE_LENS = {"red way": 7, "blue way": 7, "green way": 11}

def street_map(name, routes, cell=60):
    f = Fig(name)
    W, H = 5, 2
    for i in range(W + 1): f.seg(P(i * cell, 0), P(i * cell, H * cell), color="#b0bec5", w=9)
    for j in range(H + 1): f.seg(P(0, j * cell), P(W * cell, j * cell), color="#b0bec5", w=9)
    for i in range(W):
        for j in range(H):
            box(f, i * cell + 7, j * cell + 7, cell - 14, cell - 14, fill="#c5e1a5", color="#c5e1a5")
    off = {0: -4, 1: 0, 2: 4}
    for k, (nm, mv, col) in enumerate(routes):
        pts, n = path_len((0, H), mv)
        assert pts[-1] == (W, 0), (nm, pts[-1])
        assert n == ROUTE_LENS[nm], (nm, n)
        d = off[k]
        for a, b in zip(pts, pts[1:]):
            f.seg(P(a[0] * cell + d, a[1] * cell + d), P(b[0] * cell + d, b[1] * cell + d), color=col, w=3)
        f.label(P(W * cell + 20, H * cell - 20 - 22 * k), nm, anchor="start", color=col, bold=True, size=13)
    box(f, -46, H * cell - 14, 34, 28, fill=ORANGE); f.text(P(-29, H * cell + 26), "home", bold=True, size=13)
    box(f, W * cell + 12, -14, 50, 28, fill=PINK); f.text(P(W * cell + 37, -32), "school", bold=True, size=13)
    return f

@fig
def kavita_map(): return street_map("kavita_map", ROUTES)

# ---------------------------------------------------------------- how many blocks tall?
BLOCK = 26
TOYS = [("giraffe", 9, "#ffe082"), ("camel", 7, "#d7ccc8"), ("elephant", 5, "#cfd8dc"), ("monkey", 4, "#bcaaa4")]
BCOLS = ["#ef5350", "#66bb6a", "#5c6bc0", "#ffee58", "#ec407a", "#29b6f6", "#ffee58", "#42a5f5", "#ef5350", "#66bb6a"]

@fig
def block_tower():
    f = Fig("block_tower")
    for i in range(10):
        box(f, 0, i * BLOCK, BLOCK, BLOCK, fill=BCOLS[i])
        f.text(P(-14, i * BLOCK + BLOCK / 2), str(i + 1), color=HELP, size=12)
    x = 60
    for nm, h, col in TOYS:
        box(f, x, 0, 46, h * BLOCK, fill=col)
        f.circle(P(x + 23, h * BLOCK - 12), 6, color=INK, w=1.4)          # a little face at the top
        f.seg(P(BLOCK, h * BLOCK), P(x, h * BLOCK), color=HELP, w=1.2, dash="4 3")
        f.text(P(x + 23, -16), nm, bold=True, size=13)
        x += 80
    f.seg(P(-30, 0), P(x, 0), w=2)
    return f

# ---------------------------------------------------------------- the balance
def balance(f, cx, left, right, y=0, beam=200, label=None, hold=False):
    """left/right: lists of (text, weight, fill). The heavier pan goes down; level only when equal.
    hold=True draws the beam level (held still, before letting go) to ask which side will go down."""
    wl, wr = sum(i[1] for i in left), sum(i[1] for i in right)
    tilt = 0 if (wl == wr or hold) else (9 if wl > wr else -9)          # positive = left side down
    top = P(cx, y + 150)
    f.seg(P(cx, y), P(cx, y + 150), color="#e65100", w=5)
    f.seg(P(cx - 40, y), P(cx + 40, y), color="#e65100", w=5)
    a = math.radians(tilt)
    L = add(top, (-beam / 2 * math.cos(a), -beam / 2 * math.sin(a)))
    R = add(top, (beam / 2 * math.cos(a), beam / 2 * math.sin(a)))
    f.seg(L, R, color="#90a4ae", w=4); f.dot(top, color="#e65100")
    for end, items in ((L, left), (R, right)):
        pan_y = end[1] - 90
        n = len(items)
        # each box is wide enough for its word; the pan grows to hold all the boxes
        bw = max(7.2 * max(len(t[0]) for t in items) + 8, 30)
        hw = max(46, n * (bw + 2) / 2 + 4)
        f.seg(end, P(end[0] - hw + 6, pan_y), color=INK, w=1); f.seg(end, P(end[0] + hw - 6, pan_y), color=INK, w=1)
        f.poly([P(end[0] - hw, pan_y), P(end[0] + hw, pan_y), P(end[0] + hw - 10, pan_y - 10), P(end[0] - hw + 10, pan_y - 10)], fill="#cfd8dc")
        for i, (txt, wt, fill) in enumerate(items):
            bx = end[0] - n * (bw + 2) / 2 + i * (bw + 2)
            box(f, bx, pan_y, bw, 26, fill=fill)
            f.text(P(bx + bw / 2, pan_y + 12), txt, size=12, bold=True)
    if label: f.label(P(cx, y - 20), label, bold=True, size=13)
    return wl, wr

# rough weights (in tens of grams) - only used to decide which pan is heavier
W = {"pumpkin": 300, "potato": 15, "tomato": 10, "watermelon": 400, "coconut": 60, "mango": 30,
     "apple": 20, "chilli": 1, "carrot": 10, "cauliflower": 70, "bottle gourd": 100, "muskmelon": 90,
     "capsicum": 15}
def item(nm, col): return (nm, W[nm], col)

@fig
def heavy_down():
    f = Fig("heavy_down")
    wl, wr = balance(f, 0, [item("pumpkin", ORANGE)], [item("potato", "#d7ccc8")], label="the heavier pan goes down")
    assert wl > wr
    wl, wr = balance(f, 340, [("ball", 5, BLUE)], [("ball", 5, BLUE)], label="same weight: the beam stays level")
    assert wl == wr
    return f

THINK = [("B", "tomato", RED, "watermelon", GREEN), ("C", "coconut", GREEN, "mango", YELLOW), ("D", "apple", RED, "chilli", GREEN)]

@fig
def think_q():
    f = Fig("think_q")
    for i, (k, a, ca, b, cb) in enumerate(THINK):
        balance(f, i * 300, [item(a, ca)], [item(b, cb)], label=f"({k.lower()}) held level: let go!", hold=True)
    return f

@fig
def think_ans():
    f = Fig("think_ans")
    for i, (k, a, ca, b, cb) in enumerate(THINK):
        wl, wr = balance(f, i * 300, [item(a, ca)], [item(b, cb)], label=f"({k.lower()}) after letting go")
        assert wl != wr
    return f

# Pumpkin's chaupal: our own facts, each one a balance
CHAUPAL = [("bottle gourd", "#aed581", "carrot", "#ffab91"), ("cauliflower", WHITE, "capsicum", "#a5d6a7"),
           ("pumpkin", ORANGE, "bottle gourd", "#aed581")]

@fig
def chaupal():
    f = Fig("chaupal")
    for i, (a, ca, b, cb) in enumerate(CHAUPAL):
        wl, wr = balance(f, i * 300, [item(a, ca)], [item(b, cb)])
        assert wl > wr
    return f

# ---------------------------------------------------------------- the see-saw in the park
@fig
def seesaw():
    f = Fig("seesaw")
    wl, wr = balance(f, 0, [("watermelon", 6, GREEN)], [("mango", 1, YELLOW)] * 6, beam=560, label="1 watermelon and 6 mangoes")
    assert wl == wr == 6
    return f

@fig
def seesaw_coconut():
    f = Fig("seesaw_coconut")
    wl, wr = balance(f, 0, [("coconut", 2, "#a5d6a7")], [("mango", 1, YELLOW)] * 2, label="1 coconut = 2 mangoes")
    assert wl == wr
    wl, wr = balance(f, 400, [("watermelon", 6, GREEN)], [("coconut", 2, "#a5d6a7")] * 3, beam=380, label="1 watermelon = 3 coconuts")
    assert wl == wr
    return f

# ---------------------------------------------------------------- nimbu pani for 3
@fig
def nimbu_pani():
    f = Fig("nimbu_pani")
    sugar = lemon = 0
    for g in range(3):
        x = g * 120
        f.poly([P(x, 0), P(x + 50, 0), P(x + 58, 80), P(x - 8, 80)], fill=WATER)
        f.text(P(x + 25, -18), f"glass {g + 1}", bold=True, size=13)
        f.circle(P(x + 8, 100), 8, color="#f9a825", w=3); sugar += 1
        for k in range(2):
            f.circle(P(x + 32 + 18 * k, 100), 8, color="#7cb342", w=3); lemon += 1
    assert (sugar, lemon) == (3, 6)
    f.label(P(-10, 148), "yellow ring = 1 spoon of sugar", anchor="start", size=12, color="#f57f17", bold=True)
    f.label(P(-10, 128), "green ring = 1 spoon of lemon juice", anchor="start", size=12, color="#558b2f", bold=True)
    return f

# ---------------------------------------------------------------- how many glasses fill a bottle?
BOTTLES = [("Raghu", 4), ("Meena", 4), ("Sonu", 3), ("Arif", 6)]

@fig
def bottles():
    f = Fig("bottles")
    for r, (nm, n) in enumerate(BOTTLES):
        y = -r * 70
        f.label(P(0, y + 20), nm, anchor="start", bold=True, size=14)
        f.poly([P(72, y - 6), P(100, y - 6), P(100, y + 32), P(92, y + 40), P(92, y + 48), P(80, y + 48), P(80, y + 40), P(72, y + 32)], fill="#a1887f")
        f.text(P(114, y + 20), "=", bold=True)
        for k in range(n):
            gx = 132 + k * 34
            f.poly([P(gx, y), P(gx + 24, y), P(gx + 28, y + 40), P(gx - 4, y + 40)], fill=WATER)
        f.label(P(132 + 6 * 34 + 8, y + 20), f"{n} glasses", anchor="start", size=13, color=GIVEN, bold=True)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
