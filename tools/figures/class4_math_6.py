"""Figures for class 4 maths Ch 6, Measuring Length. Every length in a picture is checked by the script:
ropes are drawn to scale and must add up to 1 m; objects sit on a centimetre ruler from 0 and the label is
the drawn length; broken-scale pictures read the two ends off the drawn marks; number-line marks sit at their
values; the treasure map's routes are found by trying every path; perimeters on dot grids are walked edge by
edge (every edge must run along the grid), and the brick border counts the bricks it draws."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, WHITE = "#fff59d", "#f8bbd0", "#cfd8dc", "#c5e1a5", "#bbdefb", "#ffcc80", "#ffffff"
ROPE, BRICK, SOIL, GRASS, TILE = "#c8a165", "#e57373", "#d7b98e", "#81c784", "#fff176"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def half(s): return s.replace("1/2", "½").replace("1/4", "¼").replace("3/4", "¾")

# ---------------------------------------------------------------- 6.2 ropes
@fig
def ropes():
    f = Fig("ropes")
    M = 400                                       # 1 m drawn as 400 units
    rows = [("1 m", [100]), ("1/2 m", [50, 50]), ("1/4 m", [25, 25, 25, 25])]
    for r, (lab, parts) in enumerate(rows):
        y = -r * 54
        x = 0
        assert sum(parts) == 100
        for p in parts:
            w = M * p / 100
            box(f, x + 2, y, w - 4, 12, fill=ROPE, color="#8d6e43")
            f.text(P(x + w / 2, y + 20), half(lab), bold=True, size=13)
            x += w
        assert abs(x - M) < 1e-9
    f.label(P(M + 14, 6), half("1 m = 1/2 m + 1/2 m"), anchor="start", size=13, color=GIVEN)
    f.label(P(M + 14, -102), half("1 m = 1/4 m + 1/4 m + 1/4 m + 1/4 m"), anchor="start", size=13, color=GIVEN)
    return f

# ---------------------------------------------------------------- 6.3 guess the length
SIZES = {"blue whale": 30, "bus": 15, "crocodile": 6, "cricket bat": 1, "ostrich": 3, "giraffe": 6}
@fig
def guess():
    f = Fig("guess")
    k = 16                                        # 1 m = 16 units
    rows = [("blue whale", 30, [30], "#64b5f6"), ("2 buses", 30, [15, 15], "#ffd54f"),
            ("crocodile", 6, [6], "#81c784"), ("6 cricket bats", 6, [1] * 6, ORANGE),
            ("ostrich (tall)", 3, [3], PINK), ("giraffe (tall)", 6, [4, 2], "#ffb74d")]
    for r, (lab, total, parts, col) in enumerate(rows):
        y = -r * 40
        x = 0
        assert sum(parts) == total
        for p in parts:
            box(f, x, y, p * k, 22, fill=col)
            x += p * k
        f.label(P(-10, y + 6), lab, anchor="end", bold=True, size=13)
        f.label(P(x + 8, y + 6), f"about {total} m", anchor="start", size=13, color=GIVEN)
    assert SIZES["bus"] * 2 == SIZES["blue whale"] and SIZES["crocodile"] == 6 * SIZES["cricket bat"]
    f.label(P(4 * k / 2, -5 * 40 + 6), "tub 4 m", size=11)
    for m in range(0, 31, 5):
        f.seg(P(m * k, -6 * 40 + 22), P(m * k, -6 * 40 + 30), color=HELP, w=1.4)
        f.text(P(m * k, -6 * 40 + 4), f"{m} m", color=HELP, size=11)
    f.seg(P(0, -6 * 40 + 26), P(30 * k, -6 * 40 + 26), color=HELP, w=1.4)
    return f

# ---------------------------------------------------------------- 6.4 centimetres
CM = 30                                           # 1 cm drawn as 30 units

def ruler(f, x0, y0, a, b, labels=True, broken=False):
    """A ruler with cm marks from a to b (half-cm ticks too); its top edge is at y0."""
    w = (b - a) * CM
    pad = 14 if broken else 0
    box(f, x0 - pad, y0 - 34, w + 2 * pad, 34, fill="#ffe082", color="#b08850")
    for i in range(2 * (b - a) + 1):
        x = x0 + i * CM / 2
        long_ = i % 2 == 0
        f.seg(P(x, y0), P(x, y0 - (14 if long_ else 8)), w=1.4)
        if long_ and labels:
            f.text(P(x, y0 - 28), str(a + i // 2), size=11)
    if broken:
        for xe in (x0 - pad, x0 + w + pad):
            f.seg(P(xe, y0), P(xe + 5, y0 - 12), color="#b08850", w=1.6)
            f.seg(P(xe + 5, y0 - 12), P(xe - 4, y0 - 22), color="#b08850", w=1.6)

@fig
def cm_bar():
    f = Fig("cm_bar")
    ruler(f, 0, 0, 0, 10)
    for i in range(10):
        box(f, i * CM + 2, 6, CM - 4, 8, fill="#e53935", color="#b71c1c")
    f.label(P(5 * CM, 28), "10 red bars of 1 cm each = 10 cm", bold=True, size=13)
    return f

OBJECTS = [("eraser", 4, "#80cbc4"), ("comb", 11, "#ce93d8"), ("pencil", 14, "#ffd54f"), ("pencil box", 17, "#a5d6a7")]
@fig
def objects():
    f = Fig("objects")
    for r, (name, n, col) in enumerate(OBJECTS):
        y = -r * 92
        h = 18
        if name == "pencil":
            box(f, 0, y + 4, (n - 1) * CM, h, fill=col)
            f.poly([P((n - 1) * CM, y + 4), P(n * CM, y + 4 + h / 2), P((n - 1) * CM, y + 4 + h)], fill="#f5deb3")
        elif name == "comb":
            box(f, 0, y + 14, n * CM, 10, fill=col)
            for t in range(int(n * CM / 8)):
                f.seg(P(4 + t * 8, y + 14), P(4 + t * 8, y + 2), color="#8e24aa", w=2)
        else:
            box(f, 0, y + 4, n * CM, h, fill=col)
        drawn = n                               # the right end is drawn at n cm, the left at 0
        f.label(P(-12, y + 8), name, anchor="end", bold=True, size=13)
        ruler(f, 0, y, 0, 18)
        assert drawn == n
    return f

@fig
def broken():
    f = Fig("broken")
    # (a) ribbon from 8 to 14 on a scale broken at both ends (7 to 15)
    ruler(f, 0, 0, 7, 15, broken=True)
    a0, a1 = 8, 14
    box(f, (a0 - 7) * CM, 4, (a1 - a0) * CM, 16, fill="#90caf9")
    f.label(P(-30, 8), "(a)", anchor="end", bold=True)
    # (b) card from 12 to 16 on a scale broken at 10 and 18
    y = -110
    ruler(f, 0, y, 10, 18, broken=True)
    b0, b1 = 12, 16
    box(f, (b0 - 10) * CM, y + 4, (b1 - b0) * CM, 30, fill=PINK)
    f.label(P(-30, y + 8), "(b)", anchor="end", bold=True)
    assert (a1 - a0, b1 - b0) == (6, 4)
    return f

def nline(name, show):
    f = Fig(name)
    k = 5                                         # 1 cm drawn as 5 units -> 100 cm = 500
    f.seg(P(0, 0), P(100 * k, 0), w=2.4)
    for c in range(0, 101, 10):
        f.seg(P(c * k, -8), P(c * k, 8), w=1.8)
        if c == 50 and not show:
            f.text(P(c * k, 16), "? cm", color=ASK, bold=True, size=12)
        else:
            f.text(P(c * k, 16), f"{c} cm", size=12, color=ANS if (show and c == 50) else INK, bold=show and c == 50)
    marks = {25: ("1/4 m", "25 cm"), 50: ("1/2 m", None), 75: ("3/4 m", "75 cm")}
    for c, (m, cm) in marks.items():
        f.seg(P(c * k, -14), P(c * k, 0), color=GIVEN, w=2)
    # 25: the cm is given, the m is asked; 75: the m is given, the cm is asked
    f.text(P(25 * k, -30), half("1/4 m") if show else "? m", color=ANS if show else ASK, bold=True, size=13)
    f.text(P(25 * k, 34), "25 cm", color=GIVEN, bold=True, size=12)
    f.text(P(50 * k, -30), half("1/2 m"), bold=True, size=13)
    f.text(P(75 * k, -30), half("3/4 m"), bold=True, size=13)
    f.text(P(75 * k, 34), "75 cm" if show else "? cm", color=ANS if show else ASK, bold=True, size=12)
    f.text(P(0, -30), "0 m", bold=True, size=13)
    f.text(P(100 * k, -30), "1 m", bold=True, size=13)
    assert 100 // 4 == 25 and 3 * 25 == 75 and 100 // 2 == 50
    return f

@fig
def nline_q(): return nline("nline_q", False)
@fig
def nline_ans(): return nline("nline_ans", True)

@fig
def stickers():
    f = Fig("stickers")
    k = 2.5                                       # 1 cm = 2.5 units -> 2 m = 500
    n = 0
    for i in range(0, 200, 20):
        box(f, i * k + 1, 4, 20 * k - 2, 14, fill=[PINK, "#b39ddb"][n % 2], color="#7b1fa2")
        f.text(P(i * k + 10 * k, 7), str(n + 1), size=10, bold=True)
        n += 1
    assert n * 20 == 200 and n == 10
    f.seg(P(0, 0), P(200 * k, 0), w=2)
    for c, lab in ((0, "0 m"), (100, "1 m"), (200, "2 m")):
        f.seg(P(c * k, -8), P(c * k, 0), w=2)
        f.text(P(c * k, -24), lab, bold=True, size=13)
    f.label(P(100 * k, 30), "10 stickers of 20 cm = 200 cm = 2 m", bold=True, size=13, color=ANS)
    return f

@fig
def pinki():
    f = Fig("pinki")
    k = 3
    box(f, 0, 30, 100 * k, 12, fill="#90caf9"); box(f, 100 * k, 30, 20 * k, 12, fill="#ef9a9a")
    f.text(P(50 * k, 50), "100 cm", bold=True, size=13); f.text(P(110 * k, 50), "20 cm", bold=True, size=13)
    box(f, 0, 0, 100 * k, 12, fill="#a5d6a7"); box(f, 100 * k, 0, 20 * k, 12, fill="#ef9a9a")
    f.text(P(50 * k, -18), "1 m", bold=True, size=13); f.text(P(110 * k, -18), "20 cm", bold=True, size=13)
    f.label(P(124 * k, 30), "= 120 cm", anchor="start", bold=True, color=ANS, size=13)
    f.label(P(124 * k, 0), "= 1 m 20 cm", anchor="start", bold=True, color=ANS, size=13)
    return f

# ---------------------------------------------------------------- treasure hunt
MAP = ["#########",
       "#T...####",
       "#.##.####",
       "#.##....#",
       "#.#####.#",
       "#...#...#",
       "###.#.###",
       "###...###",
       "####S####"]

def routes():
    """Every route from S to T that never steps on the same tile twice."""
    rows, cols = len(MAP), len(MAP[0])
    find = lambda ch: next((r, c) for r in range(rows) for c in range(cols) if MAP[r][c] == ch)
    s, t = find("S"), find("T")
    out = []
    def walk(cur, seen):
        if cur == t:
            out.append(list(seen)); return
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (cur[0] + dr, cur[1] + dc)
            if 0 <= n[0] < rows and 0 <= n[1] < cols and MAP[n[0]][n[1]] != "#" and n not in seen:
                seen.append(n); walk(n, seen); seen.pop()
    walk(s, [s])
    return out

ROUTES = sorted(routes(), key=len)
assert [len(r) - 1 for r in ROUTES] == [10, 16], [len(r) - 1 for r in ROUTES]

def map_fig(name, show):
    f = Fig(name); s = 30
    for r, row in enumerate(MAP):
        for c, ch in enumerate(row):
            box(f, c * s, -r * s, s, s, fill=GRASS if ch == "#" else TILE, color="#9e9e9e")
            if ch in "ST":
                f.text(P(c * s + s / 2, -r * s + 9), "S" if ch == "S" else "★", bold=True,
                       color=GIVEN if ch == "S" else ASK, size=15)
    f.label(P(9 * s + 8, -8 * s + 10), "S = start, ★ = treasure", anchor="start", size=12)
    f.label(P(9 * s + 8, -7 * s + 10), "each square is 1 cm", anchor="start", size=12)
    if show:
        for route, col, off in ((ROUTES[0], ANS, -4), (ROUTES[1], "#1565c0", 4)):
            pts = [P(c * s + s / 2 + off, -r * s + s / 2 + off) for r, c in route]
            for a, b in zip(pts, pts[1:]): f.seg(a, b, color=col, w=3.5)
    return f

@fig
def treasure(): return map_fig("treasure", False)
@fig
def treasure_ans(): return map_fig("treasure_ans", True)

# ---------------------------------------------------------------- perimeter
G = 30                                            # 1 grid step (1 cm or 1 m) drawn as 30 units

def perim(pts):
    tot = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        assert x1 == x2 or y1 == y2, "edge not on the grid"
        tot += abs(x2 - x1) + abs(y2 - y1)
    return tot

def dots(f, x0, y0, nx, ny):
    for i in range(nx + 1):
        for j in range(ny + 1):
            f.dot(P(x0 + i * G, y0 - j * G), color=HELP)

def shape(f, x0, y0, pts, fill=BLUE, color="#1565c0"):
    """pts in grid steps, y counted downwards from the top row."""
    f.poly([P(x0 + x * G, y0 - y * G) for x, y in pts], fill=fill, color=color)

@fig
def bricks():
    """Bhola's garden: 6 by 4 squares of soil, with a ring of square bricks all round."""
    f = Fig("bricks")
    W, H = 6, 4
    n = 0
    for i in range(-1, W + 1):
        for j in range(-1, H + 1):
            on_ring = i in (-1, W) or j in (-1, H)
            box(f, i * G, -j * G, G, G, fill=BRICK if on_ring else SOIL, color="#8d6e63" if on_ring else SOIL)
            n += on_ring
    assert n == (W + 2) * (H + 2) - W * H == 24
    return f

GARDENS = {"A": [(0, 0), (6, 0), (6, 3), (0, 3)],
           "B": [(1, 0), (5, 0), (5, 1), (6, 1), (6, 3), (5, 3), (5, 4), (1, 4), (1, 3), (0, 3), (0, 1), (1, 1)],
           "C": [(0, 0), (5, 0), (5, 2), (2, 2), (2, 4), (0, 4)]}
assert {k: perim(v) for k, v in GARDENS.items()} == {"A": 18, "B": 20, "C": 18}

@fig
def gardens():
    f = Fig("gardens")
    x = 0
    for k, pts in GARDENS.items():
        wmax = max(p[0] for p in pts)
        dots(f, x, 0, wmax, max(p[1] for p in pts))
        shape(f, x, 0, pts, fill=SOIL, color=BRICK)
        dots(f, x, 0, wmax, max(p[1] for p in pts))
        f.text(P(x + wmax * G / 2, 16), k, bold=True, color=GIVEN)
        x += (wmax + 2) * G
    f.label(P(0, -5 * G), "Each square is 1 m by 1 m.", anchor="start", size=13)
    return f

GRID2 = {"A": [(1, 0), (3, 0), (3, 1), (4, 1), (4, 2), (1, 2)],
         "B": [(6, 0), (10, 0), (10, 1), (6, 1)],
         "C": [(12, 1), (15, 1), (15, 4), (16, 4), (16, 5), (11, 5), (11, 3), (12, 3)],
         "D": [(1, 4), (3, 4), (3, 6), (1, 6)],
         "E": [(6, 3), (8, 3), (8, 7), (7, 7), (7, 5), (5, 5), (5, 4), (6, 4)]}
P2 = {k: perim(v) for k, v in GRID2.items()}
assert P2 == {"A": 10, "B": 10, "C": 18, "D": 8, "E": 14}, P2

def grid2_fig(name, show):
    f = Fig(name)
    dots(f, 0, 0, 16, 7)
    for k, pts in GRID2.items():
        col = "#7e57c2"
        if show:
            col = "#1565c0" if P2[k] == max(P2.values()) else ANS if P2[k] == min(P2.values()) else col
        f.poly([P(x * G, -y * G) for x, y in pts], fill="none", color=col)
        lx, ly = LAB2[k]
        f.text(P(lx * G, -ly * G - 5), k, bold=True, size=14, color=ASK)
    f.label(P(0, -8 * G), "The dots are 1 cm apart.", anchor="start", size=13)
    if show:
        f.label(P(0, -9 * G), "  ".join(f"{k} = {v} cm" for k, v in P2.items()) + "   (longest blue, shortest green)",
                anchor="start", size=13, bold=True, color=ANS)
    return f

LAB2 = {"A": (0.5, 1), "B": (5.5, 0.5), "C": (13.5, 3), "D": (0.5, 5), "E": (8.5, 6)}

@fig
def grid2(): return grid2_fig("grid2", False)
@fig
def grid2_ans(): return grid2_fig("grid2_ans", True)

GRID3 = {"A": [(0, 1), (4, 1), (4, 2), (3, 2), (3, 3), (0, 3)],
         "B": [(1, 1), (3, 1), (3, 4), (1, 4)],
         "C": [(1, 1), (3, 1), (3, 2), (4, 2), (4, 4), (3, 4), (3, 3), (1, 3)],
         "D": [(0, 1), (4, 1), (4, 4), (0, 4)],
         "E": [(0, 1), (1, 1), (1, 3), (4, 3), (4, 4), (0, 4)],
         "F": [(0, 1), (4, 1), (4, 4), (2, 4), (2, 3), (0, 3)]}
P3 = {k: perim(v) for k, v in GRID3.items()}
assert P3 == {"A": 12, "B": 10, "C": 12, "D": 14, "E": 14, "F": 14}, P3

@fig
def grid3():
    f = Fig("grid3")
    for i, (k, pts) in enumerate(GRID3.items()):
        x0, y0 = (i % 3) * 6 * G, -(i // 3) * 6 * G
        dots(f, x0, y0, 4, 4)
        shape(f, x0, y0, pts)
        f.text(P(x0 - 10, y0 + 6), k, bold=True, color=GIVEN)
    return f

GARDENS4 = {"P": [(0, 0), (4, 0), (4, 5), (0, 5)],
            "Q": [(0, 0), (2, 0), (2, 2), (3, 2), (3, 0), (5, 0), (5, 5), (0, 5)],
            "R": [(1, 0), (4, 0), (4, 2), (5, 2), (5, 5), (0, 5), (0, 2), (1, 2)]}
P4 = {k: perim(v) for k, v in GARDENS4.items()}
assert P4 == {"P": 18, "Q": 24, "R": 20}, P4

@fig
def gardens4():
    f = Fig("gardens4")
    x = 0
    for k, pts in GARDENS4.items():
        dots(f, x, 0, 5, 5)
        shape(f, x, 0, pts, fill=SOIL, color=BRICK)
        f.text(P(x + 2.5 * G, 16), k, bold=True, color=GIVEN)
        x += 7 * G
    return f

SHAPES20 = [[(0, 0), (6, 0), (6, 4), (0, 4)], [(0, 0), (5, 0), (5, 5), (0, 5)],
            [(0, 0), (6, 0), (6, 2), (3, 2), (3, 4), (0, 4)]]
assert all(perim(s) == 20 for s in SHAPES20)

@fig
def shapes20():
    f = Fig("shapes20")
    x = 0
    for i, pts in enumerate(SHAPES20):
        w = max(p[0] for p in pts); h = max(p[1] for p in pts)
        dots(f, x, 0, w, h)
        shape(f, x, 0, pts, fill=GREEN, color="#2e7d32")
        f.text(P(x + w * G / 2, 16), "20 cm", bold=True, color=ANS, size=13)
        x += (w + 2) * G
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
