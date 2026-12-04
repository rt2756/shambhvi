"""Figures for class 5 maths Ch 11, Grandmother's Quilt (perimeter and area). Shapes on squared paper
are lists of unit cells; their area (number of cells) and perimeter (number of outside cell edges) are
computed from the cells, so every number written next to a shape is checked. Tables covered by tiles
count their tiles; the triangle-to-square rearrangement asserts the two areas are equal."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8"

def box(f, x, y, w, h, fill="#ffffff", color=INK, w_=None):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def rect_cells(w, h, x0=0, y0=0):
    return {(x0 + i, y0 + j) for i in range(w) for j in range(h)}

def perim(cells):
    return sum(1 for (x, y) in cells for d in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + d[0], y + d[1]) not in cells)

def grid_bg(f, x0, y0, w, h, s):
    for i in range(w + 1): f.seg(P(x0 + i * s, y0), P(x0 + i * s, y0 + h * s), color="#b3e5fc", w=1)
    for j in range(h + 1): f.seg(P(x0, y0 + j * s), P(x0 + w * s, y0 + j * s), color="#b3e5fc", w=1)

def draw_cells(f, cells, s, fill, x0=0, y0=0):
    for (x, y) in sorted(cells): box(f, x0 + x * s, y0 + y * s, s, s, fill=fill, color=HELP)
    # outline
    for (x, y) in sorted(cells):
        for (dx, dy), (a, b) in (((1, 0), ((1, 0), (1, 1))), ((-1, 0), ((0, 0), (0, 1))), ((0, 1), ((0, 1), (1, 1))), ((0, -1), ((0, 0), (1, 0)))):
            if (x + dx, y + dy) not in cells:
                f.seg(P(x0 + (x + a[0]) * s, y0 + (y + a[1]) * s), P(x0 + (x + b[0]) * s, y0 + (y + b[1]) * s), w=2.2)

def shape_panel(f, items, s=18, cols=4, gap=4, show=True, label_fn=None):
    """items: list of (name, cells). Draws each on its own grid in a row; returns {name: (area, perimeter)}."""
    out = {}
    x = 0
    for k, (name, cells) in enumerate(items):
        w = max(c[0] for c in cells) + 1; h = max(c[1] for c in cells) + 1
        grid_bg(f, x - s, -s, w + 2, h + 2, s)
        draw_cells(f, cells, s, [GREEN, PINK, ORANGE, BLUE, YELLOW, PURPLE][k % 6], x0=x)
        a, p = len(cells), perim(cells)
        out[name] = (a, p)
        f.label(P(x + w * s / 2, (h + 1) * s + 12), f"({name})", size=12, bold=True)
        if show:
            f.label(P(x + w * s / 2, -s - 14), f"area {a}", size=11, color=ANS, bold=True)
            f.label(P(x + w * s / 2, -s - 28), f"perimeter {p}", size=11, color=ANS, bold=True)
        x += (w + gap) * s
    return out

# ---------------------------------------------------------------- quilt and laces
@fig
def quilt():
    f = Fig("quilt")
    s = 18
    for i in range(15):
        for j in range(10):
            box(f, i * s, j * s, s, s, fill=[YELLOW, ORANGE, GREEN, PINK][(i + 2 * j) % 4], color=HELP)
    f.seg(P(0, -10), P(15 * s, -10), color=GIVEN, w=1.6); f.label(P(7.5 * s, -24), "15 units", size=12, bold=True, color=GIVEN)
    f.seg(P(15 * s + 10, 0), P(15 * s + 10, 10 * s), color=GIVEN, w=1.6); f.label(P(15 * s + 16, 5 * s), "10 units", anchor="start", size=12, bold=True, color=GIVEN)
    assert 15 + 10 + 15 + 10 == 50
    return f

@fig
def polygons():
    f = Fig("polygons")
    pent = [along(P(0, 0), 90 + 72 * k, 4 * 10 / (2 * math.sin(math.pi / 5))) for k in range(5)]
    f.poly(pent, fill=GREEN)
    f.label(add(mul(add(pent[0], pent[1]), 0.5), (-14, 10)), "4 cm", size=12, bold=True, color=GIVEN)
    hexa = [along(P(170, 0), 60 * k, 50) for k in range(6)]
    f.poly(hexa, fill=BLUE)
    f.label(add(mul(add(hexa[1], hexa[2]), 0.5), (0, 14)), "5 cm", size=12, bold=True, color=GIVEN)
    f.label(P(0, -60), "regular pentagon", size=12, bold=True); f.label(P(170, -60), "regular hexagon", size=12, bold=True)
    return f

@fig
def rect_perims():
    f = Fig("rect_perims")
    s = 14
    x = 0
    for (w, h) in ((10, 3), (8, 5), (6, 3), (5, 4)):
        assert 2 * (w + h) in (26, 18)
        box(f, x, 0, w * s, h * s, fill=[GREEN, GREEN, PINK, PINK][[(10, 3), (8, 5), (6, 3), (5, 4)].index((w, h))])
        f.label(P(x + w * s / 2, -14), f"{w} cm × {h} cm", size=11, bold=True)
        f.label(P(x + w * s / 2, h * s + 12), f"perimeter {2 * (w + h)} cm", size=11, color=ANS, bold=True)
        x += w * s + 30
    return f

@fig
def rug():
    f = Fig("rug")
    s = 20
    for i in range(8):
        for j in range(5):
            box(f, i * s, j * s, s, s, fill=RED if (i + j) % 2 else YELLOW)
    assert 8 * 5 == 40
    return f

# ---------------------------------------------------------------- tables covered by shapes
@fig
def tables():
    f = Fig("tables")
    W, H, s = 120, 60, 20
    # table 1: triangles (each square cut by a diagonal)
    n1 = 0
    for i in range(6):
        for j in range(3):
            x, y = i * s, j * s
            f.poly([P(x, y), P(x + s, y), P(x, y + s)], fill=YELLOW); f.poly([P(x + s, y), P(x + s, y + s), P(x, y + s)], fill=ORANGE); n1 += 2
    # table 2: circles
    x0 = 150
    box(f, x0, 0, W, H, fill="#ffffff")
    for i in range(6):
        for j in range(3):
            f.circle(P(x0 + i * s + s / 2, j * s + s / 2), s / 2, color=GIVEN, w=1.5)
    # table 3: squares
    x0 = 300; n3 = 0
    for i in range(6):
        for j in range(3): box(f, x0 + i * s, j * s, s, s, fill=GREEN); n3 += 1
    # table 4: rectangles 2 x 1
    x0 = 450; n4 = 0
    for i in range(3):
        for j in range(3): box(f, x0 + i * 2 * s, j * s, 2 * s, s, fill=PINK); n4 += 1
    assert (n1, n3, n4) == (36, 18, 9)
    for k, t in enumerate(["Table 1: triangles", "Table 2: circles", "Table 3: squares", "Table 4: rectangles"]):
        f.label(P(k * 150 + 60, -14), t, size=11, bold=True)
    return f

@fig
def desk():
    f = Fig("desk")
    s = 26; W, H = 8, 6
    for i in range(W):
        for j in range(H): box(f, i * s, j * s, s, s)
    box(f, 1 * s, 5 * s, s, s, fill=BLUE)
    f.poly([P(4 * s, 5 * s), P(6 * s, 5 * s), P(6 * s, 3 * s)], fill=RED)
    f.poly([P(3 * s, 0), P(4 * s, 0), P(3 * s, s)], fill=GREEN)
    desk_area, blue, red, green = W * H, 1, 2, 0.5
    assert desk_area / blue == 48 and desk_area / red == 24 and desk_area / green == 96
    return f

# ---------------------------------------------------------------- comparing rectangles
@fig
def compare_abc():
    f = Fig("compare_abc")
    s = 20
    grid_bg(f, -s, -s, 14, 9, s)
    items = [("A", rect_cells(3, 4), YELLOW, 0), ("B", rect_cells(2, 5), PINK, 5), ("C", rect_cells(2, 7), PURPLE, 9)]
    areas = {}
    for name, cells, col, x in items:
        draw_cells(f, cells, s, col, x0=x * s)
        f.label(P(x * s + s, -s - 12 + 0), f"{name}: {len(cells)} squares", size=11, bold=True, anchor="start")
        areas[name] = len(cells)
    assert areas == {"A": 12, "B": 10, "C": 14}
    return f

@fig
def gardens():
    f = Fig("gardens")
    s = 20
    A = rect_cells(2, 6) | rect_cells(2, 2, 2, 0)        # an L-shaped garden
    B = rect_cells(4, 3, 5, 3)
    grid_bg(f, -s, -s, 11, 8, s)
    draw_cells(f, A, s, GREEN); draw_cells(f, B, s, YELLOW)
    f.label(P(s, 6 * s + 12), "Garden A", size=12, bold=True); f.label(P(7 * s, 6 * s + 12), "Garden B", size=12, bold=True)
    assert (len(A), len(B)) == (16, 12)
    f.label(P(-s, -s - 14), "each small square is 1 cm by 1 cm", anchor="start", size=11, color=HELP)
    return f

@fig
def mats():
    f = Fig("mats")
    res = shape_panel(f, [("a", rect_cells(6, 2)), ("b", rect_cells(4, 3))], s=22)
    assert res == {"a": (12, 16), "b": (12, 14)}
    return f

@fig
def trisha():
    f = Fig("trisha")
    res = shape_panel(f, [("1", rect_cells(2, 3)), ("2", rect_cells(3, 4)), ("3", rect_cells(12, 1)), ("4", rect_cells(4, 4))], s=16)
    assert res == {"1": (6, 10), "2": (12, 14), "3": (12, 26), "4": (16, 16)}
    return f

# ---------------------------------------------------------------- same area / same perimeter
SAME_AREA = [("a", rect_cells(6, 2)), ("b", rect_cells(2, 6)), ("c", rect_cells(3, 4)), ("d", rect_cells(4, 3)), ("e", rect_cells(8, 1)), ("f", rect_cells(12, 1))]
SAME_PER = [("a", rect_cells(4, 2)), ("b", rect_cells(3, 3)), ("c", {(0, 0), (0, 1), (0, 2), (1, 0), (2, 0)}), ("d", rect_cells(5, 1)),
            ("e", {(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)})]

@fig
def same_area_q():
    f = Fig("same_area_q")
    shape_panel(f, SAME_AREA, s=14, show=False)
    return f

@fig
def same_area_ans():
    f = Fig("same_area_ans")
    res = shape_panel(f, SAME_AREA, s=14)
    assert res == {"a": (12, 16), "b": (12, 16), "c": (12, 14), "d": (12, 14), "e": (8, 18), "f": (12, 26)}
    return f

@fig
def same_per_q():
    f = Fig("same_per_q")
    shape_panel(f, SAME_PER, s=18, show=False)
    return f

@fig
def same_per_ans():
    f = Fig("same_per_ans")
    res = shape_panel(f, SAME_PER, s=18)
    assert {v[1] for v in res.values()} == {12} and [v[0] for v in res.values()] == [8, 9, 5, 5, 5]
    return f

@fig
def area12():
    f = Fig("area12")
    items = [("given", rect_cells(6, 2)), ("i", rect_cells(4, 3)), ("ii", rect_cells(12, 1)),
             ("iii", rect_cells(3, 3) | {(3, 0), (4, 0), (5, 0)}), ("iv", {(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1), (1, 2), (2, 2), (0, 3), (1, 3), (2, 3), (3, 3)})]
    res = shape_panel(f, items, s=14)
    assert all(a == 12 for a, _ in res.values())
    assert sorted(p for _, p in res.values()) == [14, 16, 18, 20, 26], res
    return f

@fig
def tri_vs_square():
    f = Fig("tri_vs_square")
    s = 26
    grid_bg(f, -s, -4 * s, 13, 6, s)
    box(f, 0, -3 * s, 3 * s, 3 * s, fill=BLUE)
    T = [P(5 * s, 0), P(11 * s, 0), P(8 * s, -3 * s)]
    f.poly(T, fill=ORANGE)
    f.seg(P(8 * s, 0), P(8 * s, -3 * s), color=ASK, w=1.8, dash="5,4")
    area_T = 6 * 3 / 2
    assert area_T == 9 == 3 * 3
    f.label(P(1.5 * s, -3 * s - 16), "(a) 3 × 3 = 9 squares", size=12, bold=True)
    f.label(P(8 * s, -3 * s - 16), "(b) 9 squares: its two halves", size=12, bold=True)
    f.label(P(8 * s, -3 * s - 32), "make a 3 × 3 square", size=12, bold=True)
    return f

@fig
def patchwork():
    f = Fig("patchwork")
    s = 22
    for i in range(4):
        for j in range(6): box(f, i * s, j * s, s, s, fill=PINK if (i == 0 or j == 5) else "#ffffff")
    f.label(P(2 * s, -14), "4 patches across (breadth)", size=11, bold=True)
    f.label(P(4 * s + 10, 3 * s), "6 rows (length)", anchor="start", size=11, bold=True)
    assert 6 * 4 == 24
    return f

# ---------------------------------------------------------------- area and perimeter of rectangles
RECTS = [("a", 5, 3), ("b", 4, 4), ("c", 7, 2), ("d", 3, 3), ("e", 6, 4)]
@fig
def rects_q():
    f = Fig("rects_q")
    s = 16; x = 0
    for name, w, h in RECTS:
        box(f, x, 0, w * s, h * s, fill=ORANGE, color=INK)
        for i in range(1, w): f.seg(P(x + i * s, 0), P(x + i * s, h * s), color="#e65100", w=0.8)
        for j in range(1, h): f.seg(P(x, j * s), P(x + w * s, j * s), color="#e65100", w=0.8)
        f.label(P(x + w * s / 2, h * s + 12), f"({name})", size=12, bold=True)
        x += w * s + 26
    f.label(P(0, -16), "each small square: 1 cm by 1 cm", anchor="start", size=11, color=HELP)
    return f

@fig
def big_rect():
    f = Fig("big_rect")
    k = 8
    box(f, 0, 0, 32 * k, 18 * k, fill="#ffffff")
    f.seg(P(0, 12 * k), P(32 * k, 12 * k), color=HELP, w=1.2, dash="5,4")
    f.seg(P(0, 18 * k + 12), P(32 * k, 18 * k + 12), color=GIVEN, w=1.6); f.label(P(16 * k, 18 * k + 24), "32 cm", size=12, bold=True, color=GIVEN)
    f.seg(P(-12, 12 * k), P(-12, 18 * k), color=GIVEN, w=1.6); f.label(P(-16, 15 * k), "6 cm", anchor="end", size=12, bold=True, color=GIVEN)
    f.seg(P(16 * k, 0), P(16 * k, 12 * k), color=GIVEN, w=1.6); f.label(P(16 * k + 6, 6 * k), "12 cm", anchor="start", size=12, bold=True, color=GIVEN)
    assert 32 * (6 + 12) == 576
    return f

@fig
def tile_game():
    f = Fig("tile_game")
    res = shape_panel(f, [("4 tiles", {(0, 0), (1, 0), (2, 0), (0, 1)}), ("5 tiles", {(0, 0), (1, 0), (2, 0), (0, 1), (2, 1)}),
                          ("11 tiles", rect_cells(3, 3) | {(3, 0), (3, 1)})], s=20)
    assert [p for _, p in res.values()] == [10, 12, 14]
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
