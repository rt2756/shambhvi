"""Figures for class 2 maths Ch 8, Grouping and Sharing (equal groups, times, sharing equally).
Every picture counts what it draws: the vehicles count their wheels, the group pictures count their
things and assert groups x size, the arrays assert rows x columns, and the sharing pictures assert that
every plate, cone or box gets the same number and that nothing is lost (the shares add back to the total)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WHITE, YELLOW, RED, GREEN, ORANGE, BROWN = "#ffffff", "#fff176", "#e53935", "#7cb342", "#fb8c00", "#8d6e63"
BLUE, PINK, PLATE, DARK, SKIN, PURPLE = "#64b5f6", "#f48fb1", "#fce4ec", "#4e342e", "#ffcc80", "#9575cd"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def ball(f, c, r, fill, color=INK, n=14):
    f.poly([along(c, 360 * k / n, r) for k in range(n)], fill=fill, color=color)
    return 1

# ---------------------------------------------------------------- vehicles (seen from above), wheels counted
def wheel(f, x, y): box(f, x - 3, y - 6, 6, 12, fill=DARK); return 1

def bicycle(f, x, y):
    f.seg(P(x, y - 18), P(x, y + 18), w=3)
    f.seg(P(x - 10, y + 12), P(x + 10, y + 12), w=2)
    return wheel(f, x, y + 20) + wheel(f, x, y - 20)

def auto(f, x, y):
    f.poly([P(x - 14, y - 16), P(x + 14, y - 16), P(x + 10, y + 16), P(x - 10, y + 16)], fill="#c0ca33")
    return wheel(f, x, y + 21) + wheel(f, x - 16, y - 12) + wheel(f, x + 16, y - 12)

def car(f, x, y, fill=RED):
    box(f, x - 14, y - 22, 28, 44, fill=fill)
    box(f, x - 9, y + 4, 18, 10, fill=BLUE)
    return sum(wheel(f, x + sx * 16, y + sy * 13) for sx in (-1, 1) for sy in (-1, 1))

CAR_COLS = [RED, ORANGE, BLUE, PINK, GREEN, YELLOW, PURPLE]

@fig
def traffic():
    f = Fig("traffic")
    rows = [("4 bicycles", lambda x, y, i: bicycle(f, x, y), 4, 8),
            ("2 autorickshaws", lambda x, y, i: auto(f, x, y), 2, 6),
            ("7 cars", lambda x, y, i: car(f, x, y, CAR_COLS[i]), 7, 28)]
    for r, (name, draw, n, wheels) in enumerate(rows):
        y = -80 * r
        f.label(P(0, y), name, anchor="start", bold=True)
        got = sum(draw(170 + 50 * i, y, i) for i in range(n))
        assert got == wheels, (name, got)
    return f

# ---------------------------------------------------------------- Let us Do pictures
def bird(f, x, y):
    ball(f, P(x, y), 8, BLUE)
    f.poly([P(x - 4, y + 2), P(x - 26, y + 16), P(x - 22, y)], fill=BLUE)   # left wing
    f.poly([P(x + 4, y + 2), P(x + 26, y + 16), P(x + 22, y)], fill=BLUE)   # right wing
    f.poly([P(x + 6, y - 2), P(x + 13, y - 4), P(x + 6, y - 6)], fill=ORANGE)
    return 2   # wings drawn

@fig
def birds():
    f = Fig("birds")
    assert sum(bird(f, 70 * i, 0) for i in range(3)) == 6
    return f

def octopus(f, x, y):
    f.poly([add(P(x, y + 30), (18 * math.cos(d2r(a)), 26 * math.sin(d2r(a)))) for a in range(0, 360, 20)], fill="#ffb74d")
    for ex in (-7, 7):
        ball(f, P(x + ex, y + 34), 4.5, WHITE, n=10); f.dot(P(x + ex, y + 34))
    for k in range(8):
        a = 192 + k * (156 / 7)
        f.seg(along(P(x, y + 22), a, 17), along(P(x, y + 22), a, 46), color="#e65100", w=3.4)
    return 8

@fig
def octopuses():
    f = Fig("octopuses")
    assert octopus(f, 0, 0) + octopus(f, 110, 0) == 16
    return f

def person(f, x, y, fill=GREEN):
    f.poly([P(x - 5, y), P(x + 5, y), P(x + 4, y + 14), P(x - 4, y + 14)], fill=fill)
    ball(f, P(x, y + 19), 4.5, SKIN, n=10)
    return 1

@fig
def soldiers():
    f = Fig("soldiers")
    n = 0
    for line in range(4):
        for k in range(10): n += person(f, 20 * k, -36 * line)
        f.label(P(-14, -36 * line + 10), f"line {line + 1}", anchor="end", size=12, color=HELP)
    assert n == 40
    return f

# ---------------------------------------------------------------- the "complete the table" pictures
def star(f, c, r=6, fill=YELLOW):
    pts = [along(c, 90 + 36 * k, r if k % 2 == 0 else r * 0.45) for k in range(10)]
    f.poly(pts, fill=fill); return 1

def hand(f, x, y):
    f.poly([P(x - 12, y), P(x + 12, y), P(x + 12, y + 20), P(x - 12, y + 20)], fill=SKIN)
    tops = [(-9, 36), (-3, 40), (3, 40), (9, 36)]
    for dx, h in tops: f.seg(P(x + dx, y + 20), P(x + dx, y + h), color="#a1887f", w=5)
    f.seg(P(x + 12, y + 8), P(x + 22, y + 20), color="#a1887f", w=5)   # thumb
    return 5

def banana(f, x, y):
    f.poly([P(x, y), P(x + 5, y), P(x + 10, y + 24), P(x + 6, y + 26)], fill=YELLOW); return 1

def pencil(f, x, y):
    f.poly([P(x, y), P(x + 6, y), P(x + 6, y + 40), P(x + 3, y + 48), P(x, y + 40)], fill="#ef5350"); return 1

TABLE = {   # name: (groups, size, how a group is drawn)
    "stars": (4, 3), "fingers": (3, 5), "bananas": (6, 3), "oranges": (4, 4), "pencils": (2, 5), "balls": (3, 5)}

def table_pic(name):
    f = Fig("tab_" + name)
    g, s = TABLE[name]
    n = 0
    for i in range(g):
        if name == "stars":
            x = 64 * i; ball(f, P(x, 0), 26, BLUE, n=20)
            n += sum(star(f, along(P(x, 0), 90 + 120 * k, 12)) for k in range(3))
        elif name == "fingers":
            n += hand(f, 60 * i, 0)
        elif name == "bananas":
            x, y = 48 * (i % 3), -40 * (i // 3)
            n += sum(banana(f, x + 9 * k, y) for k in range(3))
        elif name == "oranges":
            x, y = 76 * (i % 2), -42 * (i // 2)
            box(f, x, y, 66, 30, fill="#ffcdd2", color=RED)
            n += sum(ball(f, P(x + 11 + 14.5 * k, y + 15), 6.5, ORANGE) for k in range(4))
        elif name == "pencils":
            n += sum(pencil(f, 14 * k, -60 * i) for k in range(5))
        elif name == "balls":
            n += sum(ball(f, P(24 * k, -24 * i), 10, "#9ccc65") for k in range(5))
    assert n == g * s, (name, n)
    return f

for _nm in TABLE:
    FIGS.append((lambda nm: (lambda: table_pic(nm)))(_nm))

# ---------------------------------------------------------------- bouquets, arrays
def bouquet(f, x, k):
    box(f, x - 10, 0, 20, 26, fill=BROWN)
    for i in range(k):
        c = P(x - 4 * (k - 1) + 8 * i, 44 + 8 * (i % 2))
        f.seg(P(x, 26), c, color=GREEN, w=1.6)
        ball(f, c, 6, [RED, BLUE, YELLOW, PINK][i % 4])
    return k

@fig
def bouquets():
    f = Fig("bouquets")
    a = sum(bouquet(f, 44 * i, 3) for i in range(4))
    f.label(P(66, -18), "Ram: 4 bouquets of 3", bold=True, size=13)
    b = sum(bouquet(f, 250 + 50 * i, 4) for i in range(3))
    f.label(P(300, -18), "Gopal: 3 bouquets of 4", bold=True, size=13)
    assert a == b == 12
    return f

def array(name, groups, size, fill=DARK, r=8, sep=True):
    """`groups` columns (each a group) of `size` things, with a line between groups."""
    f = Fig(name)
    n = 0
    for g in range(groups):
        for k in range(size): n += ball(f, P(28 * g, -24 * k), r, fill)
        if sep and g: f.seg(P(28 * g - 14, 12), P(28 * g - 14, -24 * size + 12), color=HELP, w=1.4)
    box_w = 28 * groups
    f.seg(P(-16, 14), P(box_w - 12, 14), color=HELP, w=1); f.seg(P(-16, -24 * size + 10), P(box_w - 12, -24 * size + 10), color=HELP, w=1)
    assert n == groups * size
    return f

@fig
def jamun_4x5(): return array("jamun_4x5", 4, 5, fill="#6d1b1b")
@fig
def jamun_5x4(): return array("jamun_5x4", 5, 4, fill="#6d1b1b")
@fig
def flowers_6x4(): return array("flowers_6x4", 6, 4, fill=PINK)
@fig
def flowers_4x6(): return array("flowers_4x6", 4, 6, fill=PINK)

@fig
def arrays_24():
    f = Fig("arrays_24")
    x = 0
    shapes = [(2, 12), (3, 8), (4, 6), (6, 4)]
    for rows, cols in shapes:
        assert rows * cols == 24
        n = sum(ball(f, P(x + 14 * c, -14 * r), 5, "#4db6ac") for r in range(rows) for c in range(cols))
        assert n == 24
        f.label(P(x + 7 * (cols - 1), 18), f"{rows} rows of {cols}", bold=True, size=12)
        x += 14 * cols + 30
    return f

# ---------------------------------------------------------------- sharing pictures
def plate(f, x, y, k, fill=YELLOW, cols=4, R=34):
    ball(f, P(x, y), R, PLATE, color=PINK, n=24)
    for i in range(k):
        ball(f, P(x - 9 * (min(k, cols) - 1) + 18 * (i % cols), y + 9 - 18 * (i // cols)), 8, fill)
    return k

@fig
def share_jamuns():
    """8 gulab jamuns, given one each, round by round: after 4 rounds both plates have 4."""
    f = Fig("share_jamuns")
    a = b = 0
    for rnd in range(1, 5):
        y = -80 * (rnd - 1)
        a += 1; b += 1
        f.label(P(-60, y), f"Round {rnd}", anchor="end", bold=True, size=13)
        plate(f, 0, y, a, fill="#6d1b1b", cols=2); plate(f, 100, y, b, fill="#6d1b1b", cols=2)
        f.label(P(160, y), f"{a} and {b}", anchor="start", size=13)
    assert a == b == 4 and a + b == 8
    f.label(P(0, 46), "Bhaiya", bold=True, size=13); f.label(P(100, 46), "Sister", bold=True, size=13)
    return f

def cone(f, x, y, k):
    f.poly([P(x - 26, y), P(x + 26, y), P(x, y - 64)], fill="#ffb74d")
    ball(f, P(x, y + 20), 30, PINK, n=20)
    for i in range(k):
        ball(f, P(x - 16 + 16 * (i % 3), y + 30 - 14 * (i // 3)), 5.5, RED, n=10)
    return k

@fig
def bindis_cones():
    f = Fig("bindis_cones")
    a, b = cone(f, 0, 0, 6), cone(f, 100, 0, 6)
    assert a == b and a + b == 12
    return f

LADDOO_START = [7, 5]          # read from the picture
@fig
def laddoos_q():
    f = Fig("laddoos_q")
    n = plate(f, 0, 0, LADDOO_START[0]) + plate(f, 120, 0, LADDOO_START[1])
    for i in range(3): plate(f, 120 * i - 60 + 60, -100, 0)
    assert n == 12
    return f

@fig
def laddoos_ans():
    f = Fig("laddoos_ans")
    shares = [plate(f, 110 * i, 0, 12 // 3) for i in range(3)]
    assert len(set(shares)) == 1 and sum(shares) == sum(LADDOO_START)
    return f

@fig
def garima_beads():
    f = Fig("garima_beads")
    left = 20
    for b in range(4):
        cx = 80 * b
        f.circle(P(cx, 0), 24, color=BROWN, w=1.4)
        for k in range(5): star(f, along(P(cx, 0), 90 + 72 * k, 24), r=8, fill="#ba68c8")
        left -= 5
        f.label(P(cx, -40), f"{left} left", size=12, color=HELP)
    assert left == 0
    return f

@fig
def candles_boxes():
    f = Fig("candles_boxes")
    shares = []
    for b in range(3):
        x = 120 * b
        box(f, x, 0, 104, 46, fill="#d7ccc8")
        k = 0
        for i in range(9):
            f.poly([P(x + 8 + 11 * i, 6), P(x + 14 + 11 * i, 6), P(x + 14 + 11 * i, 34), P(x + 8 + 11 * i, 34)], fill="#fff9c4")
            k += 1
        shares.append(k)
    assert shares == [9, 9, 9] and sum(shares) == 27
    return f

@fig
def beads_strings():
    f = Fig("beads_strings")
    n = 0
    for s in range(3):
        y = -26 * s
        f.seg(P(-10, y), P(7 * 18 + 0, y), color=BROWN, w=1.4)
        n += sum(ball(f, P(18 * k, y), 7, ["#4fc3f7", "#f06292", "#aed581"][s]) for k in range(7))
    assert n == 21
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
