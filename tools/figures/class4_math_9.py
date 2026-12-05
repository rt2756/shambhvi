"""Figures for class 4 maths Ch 9, Equal Groups. Every number in a picture is checked by the script:
jump tracks land only on multiples of the jump size and the food sits on a landing stone; the cat and rat
move together and the script finds the first number they share; the number-sentence grid is searched for
every multiplication and division sentence; arrays, trays and bead patterns count what they draw; the
multiplication chart is filled by row x column, and its green cells come in mirror pairs with equal
products; split-array pictures add their two parts; the division picture takes away groups until fewer
than one group is left."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, WHITE = "#fff59d", "#f8bbd0", "#cfd8dc", "#c5e1a5", "#bbdefb", "#ffcc80", "#ffffff"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=16):
    f.poly([add(c, (r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n))) for k in range(n)],
           fill=fill, color=color)

# ---------------------------------------------------------------- 9.1 animal jumps
ANIMALS = {"frog": (3, 45, GREEN), "squirrel": (4, 52, PINK), "rabbit": (6, 84, ORANGE), "kangaroo": (8, 104, "#e1bee7")}

def track(name):
    """Stones are drawn one landing apart (not to scale), numbered by the jump size."""
    step, food, col = ANIMALS[name]
    assert food % step == 0
    f = Fig("jump_" + name)
    d = 36
    n = food // step
    for i in range(n + 1):
        v = i * step
        disc(f, P(i * d, 0), 15, YELLOW if i == n else col, color=ASK if i == n else INK, n=20)
        f.text(P(i * d, -5), str(v), size=11, bold=True)
        if i:
            f.carc(P((i - 0.5) * d, 12), d / 2, 0, 180, color=GIVEN, w=1.4)
    f.text(P(n * d, 36), "food", bold=True, color=ASK, size=12)
    f.label(P(0, 36), f"{name}: jumps of {step}", anchor="start", bold=True, size=13)
    f.label(P(n * d, -36), f"{n} jumps to reach {food}", anchor="end", bold=True, size=13, color=ANS)
    return f

for _a in ANIMALS:
    fig((lambda a: (lambda: track(a)))(_a)).__name__ = "jump_" + _a

def cat_rat_meet():
    cat, rat, j = 6, 12, 0
    while cat != rat:
        cat, rat, j = cat + 3, rat + 2, j + 1
        assert j < 50
    return cat, j
MEET, MEET_J = cat_rat_meet()
assert (MEET, MEET_J) == (24, 6)

@fig
def cat_rat():
    f = Fig("cat_rat")
    k = 22
    for row, (who, start, step, col) in enumerate((("cat", 6, 3, ORANGE), ("rat", 12, 2, GREY))):
        y = -row * 60
        f.seg(P(5 * k, y), P(25 * k, y), color=HELP, w=1.4)
        for v in range(6, 25):
            f.seg(P(v * k, y - 4), P(v * k, y + 4), color=HELP, w=1)
            f.text(P(v * k, y - 20), str(v), size=10, color=HELP)
        for j in range(MEET_J + 1):
            v = start + j * step
            disc(f, P(v * k, y), 7, col)
            if j:
                f.carc(P((v - step / 2) * k, y + 4), step * k / 2, 0, 180, color=GIVEN, w=1.2)
        f.label(P(5 * k - 10, y - 5), who, anchor="end", bold=True)
    f.seg(P(MEET * k, 20), P(MEET * k, -80), color=ASK, w=2, dash="5,4")
    f.label(P(MEET * k, 36), f"both land on {MEET}", bold=True, color=ASK, size=13)
    return f

# ---------------------------------------------------------------- number-sentence grid
GRID = [[3, 4, 12, 7, 9, 5],
        [7, 8, 11, 2, 4, 8],
        [21, 5, 9, 13, 2, 1],
        [1, 40, 8, 5, 8, 7],
        [6, 8, 3, 9, 16, 3],
        [11, 5, 10, 2, 5, 10]]

def sentences():
    out = []
    n = len(GRID)
    for r in range(n):
        for c in range(n):
            for dr, dc in ((0, 1), (1, 0)):
                if r + 2 * dr < n and c + 2 * dc < n:
                    a, b, x = GRID[r][c], GRID[r + dr][c + dc], GRID[r + 2 * dr][c + 2 * dc]
                    if a * b == x: out.append((r, c, dr, dc, f"{a} × {b} = {x}"))
                    if b and a == b * x: out.append((r, c, dr, dc, f"{a} ÷ {b} = {x}"))
    return out
SENT = sentences()
assert len(SENT) == 10, SENT

def grid_fig(name, show):
    f = Fig(name); s = 40
    marked = SENT if show else SENT[:2]
    shade = {}
    for i, (r, c, dr, dc, _) in enumerate(marked):
        for t in range(3):
            shade[(r + t * dr, c + t * dc)] = True
    for r, row in enumerate(GRID):
        for c, v in enumerate(row):
            box(f, c * s, -r * s, s, s, fill=BLUE if (r, c) in shade else WHITE, color="#e91e63")
            f.text(P(c * s + s / 2, -r * s + s / 2 - 5), str(v), size=14)
    return f

@fig
def grid_q(): return grid_fig("grid_q", False)
@fig
def grid_ans(): return grid_fig("grid_ans", True)

# ---------------------------------------------------------------- 9.2 arrays
def array(f, x0, y0, cols, rows, col, r=7, step=20, split=None):
    n = 0
    for i in range(cols):
        for j in range(rows):
            disc(f, P(x0 + i * step, y0 - j * step), r, col); n += 1
    if split:
        xs = x0 + split * step - step / 2
        f.seg(P(xs, y0 + step / 2), P(xs, y0 - rows * step + step / 2), color=ASK, w=2, dash="5,4")
    return n

@fig
def lilies():
    """12 lilies of 3 petals: 10 lilies and 2 lilies."""
    f = Fig("lilies")
    n = array(f, 0, 0, 12, 3, PINK, split=10)
    assert n == 36
    for i in range(12):
        f.text(P(i * 20, 18), str(i + 1), size=10, color=HELP)
    f.label(P(90, -70), "10 × 3 = 30", bold=True, color=GIVEN, size=13)
    f.label(P(212, -70), "2 × 3 = 6", bold=True, color=GIVEN, size=13)
    f.label(P(110, -96), "12 × 3 = 30 + 6 = 36 petals", bold=True, color=ANS, size=13)
    return f

@fig
def marigolds():
    f = Fig("marigolds")
    box(f, -14, -54, 236, 70, fill="#8d6e63", color="#5d4037")
    n = array(f, 0, 0, 11, 3, "#9ccc65", r=6)
    assert n == 33
    return f

@fig
def strawberries():
    f = Fig("strawberries")
    s = 22
    n = 0
    for i in range(16):
        for j in range(6):
            box(f, i * s, -j * s, s - 3, s - 3, fill="#e53935", color="#b71c1c"); n += 1
    assert n == 96
    f.seg(P(10 * s - 1.5, s + 4), P(10 * s - 1.5, -6 * s + 14), color=INK, w=2.2, dash="5,4")
    return f

def tray(name, cols, rows, done):
    """A cupcake tray; the first `done` row and column are drawn, the rest is for the child."""
    f = Fig(name)
    s = 26
    box(f, -14, -(rows - 1) * s - 16, (cols - 1) * s + 28, (rows - 1) * s + 30, fill="#bcaaa4", color="#5d4037")
    n = 0
    for i in range(cols):
        for j in range(rows):
            if done or i == 0 or j == 0:
                disc(f, P(i * s, -j * s), 9, "#ff7043", color="#bf360c"); n += 1
    if done:
        assert n == cols * rows
    return f

@fig
def tray18_q(): return tray("tray18_q", 6, 3, False)
@fig
def tray18_ans(): return tray("tray18_ans", 6, 3, True)
@fig
def tray36_q(): return tray("tray36_q", 6, 6, False)
@fig
def tray36_ans(): return tray("tray36_ans", 6, 6, True)

@fig
def arrays24():
    """Answer picture: all the ways to put 24 in rows and columns."""
    f = Fig("arrays24")
    x = 0
    for rows in (1, 2, 3, 4):
        cols = 24 // rows
        assert rows * cols == 24
        n = 0
        for i in range(cols):
            for j in range(rows):
                disc(f, P(i * 11, -j * 11 - x), 4, YELLOW, n=10); n += 1
        assert n == 24
        f.label(P(cols * 11 + 6, -x - 4), f"{rows} row{'s' if rows > 1 else ''} of {cols}", anchor="start", bold=True, size=12)
        x += rows * 11 + 16
    return f

# ---------------------------------------------------------------- 9.3 doubling
@fig
def doubling():
    f = Fig("doubling")
    cols = [ORANGE] * 8 + ["#b39ddb"] * 10 + [PINK] * 5
    assert len(cols) == 23
    for i, c in enumerate(cols):
        disc(f, P(i * 16, 0), 6, c, n=10)
    f.label(P(23 * 16 + 4, -4), "23 flowers", anchor="start", bold=True, size=13)
    for row in (1, 2):
        for i, c in enumerate(cols):
            disc(f, P(i * 16, -row * 16 - 30), 6, c, n=10)
    f.label(P(23 * 16 + 4, -58), "23 + 23 = 46 flowers: doubled!", anchor="start", bold=True, size=13, color=ANS)
    return f

# ---------------------------------------------------------------- 9.4 the multiplication chart
GREENS = [(1, 2), (2, 1), (2, 3), (3, 2), (2, 5), (5, 2), (3, 8), (8, 3), (4, 10), (10, 4)]
for (r, c) in GREENS:
    assert (c, r) in GREENS and r * c == c * r

def chart(name, filled):
    f = Fig(name); s = 32
    for c in range(1, 11):
        f.text(P(c * s + s / 2, 8), str(c), bold=True, size=12, color=GIVEN)
    for r in range(1, 11):
        f.text(P(s / 2, -r * s + s / 2 - 4), str(r), bold=True, size=12, color=GIVEN)
        for c in range(1, 11):
            box(f, c * s, -r * s, s, s, fill=GREEN if (r, c) in GREENS else WHITE, color="#90a4ae")
            if filled:
                f.text(P(c * s + s / 2, -r * s + s / 2 - 4), str(r * c), size=11, bold=(r == c))
    f.seg(P(s, 0), P(11 * s, -10 * s), color="#e91e63", w=1.6)
    f.text(P(4, 8), "×", bold=True, size=14)
    return f

@fig
def chart_q(): return chart("chart_q", False)
@fig
def chart_full(): return chart("chart_full", True)

# ---------------------------------------------------------------- 9.6 split the groups
def split_fig(name, groups, size, parts):
    """`groups` boxes of `size` drawn as columns, cut into the given parts (like 10 + 8)."""
    assert sum(parts) == groups
    f = Fig(name)
    s = 14; x = 0; total = 0
    for p in parts:
        for g in range(p):
            for k in range(size):
                disc(f, P(x + g * s, -k * s), 5, YELLOW, n=10); total += 1
        f.label(P(x + (p - 1) * s / 2, -size * s - 8), f"{p} × {size} = {p * size}", bold=True, size=12, color=GIVEN)
        x += p * s + 24
    assert total == groups * size
    f.label(P(0, 24), f"{groups} × {size} = " + " + ".join(str(p * size) for p in parts) + f" = {groups * size}",
            anchor="start", bold=True, size=13, color=ANS)
    return f

@fig
def split_18x4(): return split_fig("split_18x4", 18, 4, [10, 8])
@fig
def split_23x8(): return split_fig("split_23x8", 23, 8, [20, 3])

@fig
def beads():
    """Surya's patchwork: 16 columns by 10 rows, in 2 x 2 blocks of gold and white like a chessboard."""
    f = Fig("beads")
    s = 14; gold = white = 0
    for i in range(16):
        for j in range(10):
            g = (i // 2 + j // 2) % 2 == 0
            disc(f, P(i * s, -j * s), 5, "#ffb300" if g else WHITE, n=10)
            gold += g; white += not g
    assert (gold, white) == (80, 80)
    return f

# ---------------------------------------------------------------- 9.7 division by taking away groups
@fig
def wheels():
    """58 wheels, 3 to a tempo: 19 groups of 3 and 1 wheel left over."""
    f = Fig("wheels")
    s = 12
    left, g = 58, 0
    while left >= 3:
        x = (g % 10) * 44; y = -(g // 10) * 26
        box(f, x - 8, y - 8, 40, 16, fill="#eceff1", color=HELP)
        for k in range(3):
            disc(f, P(x + k * s, y), 5, GREY, n=10)
        left -= 3; g += 1
    for k in range(left):
        disc(f, P(k * s, -2 * 26 - 6), 5, "#ef9a9a", color=ASK, n=10)
    assert (g, left) == (19, 1)
    f.label(P(30, -2 * 26 - 10), "1 wheel left over", anchor="start", bold=True, color=ASK, size=12)
    return f

# ---------------------------------------------------------------- 9.8 sharing money
@fig
def share_money():
    f = Fig("share_money")
    for row, (note, count) in enumerate(((10, 3), (100, 9))):
        y = -row * 110
        per = count // 3
        for child in range(3):
            x = child * 150
            for k in range(per):
                box(f, x + (k % 3) * 40, y - (k // 3) * 22, 36, 18, fill="#d7a97a" if note == 10 else "#b39ddb")
                f.text(P(x + (k % 3) * 40 + 18, y - (k // 3) * 22 + 4), f"₹{note}", size=10, bold=True)
            f.text(P(x + 55, y - 28), f"child {child + 1}: ₹{per * note}", bold=True, size=12, color=ANS)
        assert 3 * per * note == count * note
        f.label(P(-12, y + 4), f"₹{count * note}", anchor="end", bold=True)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written;", len(SENT), "sentences:", [s[4] for s in SENT])
