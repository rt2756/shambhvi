"""Figures for class 2 maths Ch 3, Fun with numbers. Every number in a picture is computed and
checked by the script: the bead string counts its beads and each card is the count up to its bead,
the number strip places animals at their tiles and works out every move, number lines place each
mark at its value, skip-count charts compute which numbers are said, number windows and chart
pieces compute each cell from its row and column (and refuse to wrap round the chart's edge), and
block patterns count the blocks they draw."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, WHITE = "#fff59d", "#f8bbd0", "#cfd8dc", "#c5e1a5", "#bbdefb", "#ffcc80", "#ffffff"
RED, BROWN, BLACK = "#e53935", "#8d6e63", "#263238"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK):
    f.poly([P(c[0] + r * math.cos(k * math.pi / 8), c[1] + r * math.sin(k * math.pi / 8)) for k in range(16)], fill=fill, color=color)

# ---------------------------------------------------------------- the bead string (ginladi)
BEADS, CARDS = 40, {10: True, 20: False, 27: False, 35: False}   # bead number: is the card filled in?
def ginladi(name, answers):
    f = Fig(name)
    cols = [RED, YELLOW, BLUE, GREEN]
    f.seg(P(-14, 0), P(BEADS * 18 + 4, 0), color=BROWN, w=2)
    count = 0
    for k in range(BEADS):
        count += 1
        disc(f, P(k * 18, 0), 7.5, cols[(count - 1) // 10 % 4])
        if count in CARDS:
            x = k * 18
            f.seg(P(x, -8), P(x, -26), color=HELP, w=1.2)
            box(f, x - 17, -52, 34, 26, fill=WHITE, color=GIVEN if CARDS[count] else ASK)
            if CARDS[count] or answers:
                f.text(P(x, -39), str(count), bold=True, size=14, color=INK if CARDS[count] else ANS)
    assert count == BEADS
    if answers: f.label(P(BEADS * 9, 26), f"{BEADS} beads in all", bold=True, color=ANS)
    return f

@fig
def ginladi_q(): return ginladi("ginladi_q", False)
@fig
def ginladi_ans(): return ginladi("ginladi_ans", True)

# ---------------------------------------------------------------- the number strip 50 to 100
STRIP = {"butterfly": 52, "pink flower": 58, "frog": 68, "bee": 78, "red flower": 83, "yellow flower": 88, "squirrel": 95}
STRIP_COL = {"butterfly": ORANGE, "pink flower": PINK, "frog": GREEN, "bee": YELLOW, "red flower": RED,
             "yellow flower": YELLOW, "squirrel": GREY}
def walk(start, moves):
    """Follow moves like +2, -7 one step at a time; return every tile visited."""
    path, at = [start], start
    for m in moves:
        for _ in range(abs(m)):
            at += 1 if m > 0 else -1
            path.append(at)
    return path
assert walk(STRIP["squirrel"], [-2, 5, -3])[-1] == 95
assert walk(STRIP["frog"], [2, -7, -3])[-1] == 60
assert STRIP["pink flower"] - STRIP["butterfly"] == 6
assert STRIP["red flower"] - STRIP["bee"] == 5 and STRIP["yellow flower"] - STRIP["bee"] == 10

@fig
def strip():
    f = Fig("strip")
    W, H = 30, 30
    for n in range(50, 101):
        r, c = divmod(n - 50, 17)
        x, y = c * W, -r * 92
        box(f, x, y, W, H, fill=BLUE if n % 2 else YELLOW)
        f.text(P(x + W / 2, y + H / 2), str(n), bold=True, size=11)
        for who, at in STRIP.items():
            if at == n:
                disc(f, P(x + W / 2, y + H + 13), 9, STRIP_COL[who])
                f.label(P(x + W / 2, y + H + 33), who, size=11, bold=True)
    return f

# ---------------------------------------------------------------- number lines
class NL:
    def __init__(self, f, a, b, width=620, y=0):
        self.f, self.a, self.b, self.w, self.y = f, a, b, width, y
        f.seg(P(-10, y), P(width + 10, y), w=2)
    def x(self, v):
        assert self.a <= v <= self.b, v
        return (v - self.a) / (self.b - self.a) * self.w
    def tick(self, v, label=None, big=False, color=INK, size=13):
        x = self.x(v); h = 8 if big else 4
        self.f.seg(P(x, self.y - h), P(x, self.y + h), w=1.8 if big else 1)
        if label is not None:
            self.f.text(P(x, self.y - 22), label, color=color, bold=big, size=size)
    def hop(self, v1, v2, color=GIVEN, label=None):
        x1, x2 = self.x(v1), self.x(v2)
        c = P((x1 + x2) / 2, self.y); r = abs(x2 - x1) / 2
        self.f.carc(c, r, 0, 180, color=color, w=1.8)
        end = P(x2, self.y + 2)
        self.f.seg(P(x2 - 5 if x2 > x1 else x2 + 5, self.y + 9), end, color=color, w=1.8)
        if label: self.f.label(P(c[0], self.y + r + 10), label, color=color, size=12, bold=True)

def ant(f, x, y, col):
    for k in range(3): disc(f, P(x - 11 + 11 * k, y + 6), 5.5 if k else 6.5, col, color=col)
    for s in (-1, 1):
        for k in (-5, 0, 5):
            f.seg(P(x + k, y + 6), P(x + k + 4, y + 6 + 11 * s), color=col, w=1.4)

ANTS = {"black": 30, "red": 50, "brown": 60}
def ants(name, answers):
    f = Fig(name)
    L = NL(f, 20, 80, 600)
    for v in range(20, 81, 10):
        L.tick(v, str(v) if v in (20, 80) or answers else None, big=v in (20, 80))
    cols = {"black": BLACK, "red": RED, "brown": BROWN}
    for who, v in ANTS.items(): ant(f, L.x(v), 10, cols[who])
    if answers:
        ant(f, L.x(65), 10, GREEN); f.label(P(L.x(65), 40), "65", color=ANS, bold=True, size=13)
        box(f, L.x(79) - 7, 4, 14, 14, fill=WHITE, color=GIVEN); f.label(P(L.x(79), 40), "79", color=ANS, bold=True, size=13)
    return f

@fig
def ants_q(): return ants("ants_q", False)
@fig
def ants_ans(): return ants("ants_ans", True)

def jumps(name, a, b, step_tick, label_every, start, step, n_hops, color=GIVEN, width=620, mark=True):
    f = Fig(name)
    L = NL(f, a, b, width)
    v = a
    while v <= b:
        L.tick(v, str(v) if (v - a) % label_every == 0 else None, big=(v - a) % label_every == 0, size=12)
        v += step_tick
    at = start
    for _ in range(n_hops):
        L.hop(at, at + step, color=color); at += step
    if mark:
        f.dot(P(L.x(start), 0), color=ASK)
    return f

@fig
def jumpy_twos(): return jumps("jumpy_twos", 0, 20, 1, 1, 2, 2, 9)
@fig
def jumpy_threes(): return jumps("jumpy_threes", 0, 20, 1, 1, 3, 3, 5)
@fig
def pattern_a(): return jumps("pattern_a", 0, 20, 1, 1, 1, 3, 6, color=ANS)
@fig
def pattern_b(): return jumps("pattern_b", 40, 80, 1, 5, 40, 5, 8, color=ANS)
@fig
def pattern_c(): return jumps("pattern_c", 50, 100, 2, 10, 50, 10, 5, color=ANS)
@fig
def back_threes(): return jumps("back_threes", 10, 40, 1, 5, 40, -3, 10, color=ASK)
@fig
def back_twos_20(): return jumps("back_twos_20", 0, 20, 1, 2, 20, -2, 10, color=ASK)

# ---------------------------------------------------------------- the 1-100 chart
CW = 36
def cell_xy(n):
    r, c = divmod(n - 1, 10)
    return c * CW, -r * CW

def chart(name, fills=None, rings=(), bold=(), note=None):
    f = Fig(name)
    fills = fills or {}
    for n in range(1, 101):
        x, y = cell_xy(n)
        box(f, x, y, CW, CW, fill=fills.get(n, WHITE), color=HELP)
        f.text(P(x + CW / 2, y + CW / 2), str(n), size=12, bold=n in bold)
        if n in rings:
            f.circle(P(x + CW / 2, y + CW / 2), 14, color=ASK, w=2)
    if note: f.label(P(0, CW + 16), note, anchor="start", bold=True, size=13)
    return f

def said(start, step, upto=100):
    return set(range(start, upto + 1, step))

TWOS, THREES, FIVES, SEVENS = said(2, 2), said(3, 3), said(5, 5), said(7, 7)
assert sorted(TWOS & FIVES) == list(range(10, 101, 10))
assert sorted(TWOS & THREES & FIVES) == [30, 60, 90]
assert sorted(FIVES & SEVENS) == [35, 70]

@fig
def chart_twos_fives():
    return chart("chart_twos_fives", {n: BLUE for n in TWOS}, rings=FIVES,
                 bold=TWOS & FIVES, note="blue: said in twos  ·  red ring: said in fives")
@fig
def chart_fives_sevens():
    return chart("chart_fives_sevens", {n: YELLOW for n in FIVES}, rings=SEVENS,
                 bold=FIVES & SEVENS, note="yellow: said in fives  ·  red ring: said in sevens")

NINES = [n for n in range(1, 101) if n % 10 == 9]
DIAG = [1 + 11 * k for k in range(10)]
assert NINES == [9, 19, 29, 39, 49, 59, 69, 79, 89, 99]
assert DIAG == [1, 12, 23, 34, 45, 56, 67, 78, 89, 100]
@fig
def chart_patterns():
    fills = {n: ORANGE for n in NINES}
    fills.update({n: GREEN for n in DIAG})
    fills[89] = "#dce775"                      # on both patterns
    return chart("chart_patterns", fills, note="orange: just before a ten  ·  green: the slide")

# ---------------------------------------------------------------- number windows and chart pieces
def neighbour(n, dr, dc):
    """The number dr rows down and dc boxes right of n on the chart (no wrapping round)."""
    r, c = divmod(n - 1, 10)
    r2, c2 = r + dr, c + dc
    assert 0 <= r2 < 10 and 0 <= c2 < 10, (n, dr, dc)
    return r2 * 10 + c2 + 1

PLUS = [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]
def piece(f, x0, y0, known, shape, answers, title=None):
    for dr, dc in shape:
        n = neighbour(known, dr, dc)
        x, y = x0 + dc * 44, y0 - dr * 44
        is_known = (dr, dc) == (0, 0)
        box(f, x, y, 40, 40, fill=GREEN if is_known else WHITE, color=GIVEN if is_known else ASK)
        if is_known or answers:
            f.text(P(x + 20, y + 20), str(n), bold=True, size=14, color=INK if is_known else ANS)
    if title: f.label(P(x0 + 20, y0 + 110), title, bold=True, size=13)

@fig
def window_28():
    f = Fig("window_28")
    piece(f, 0, 0, 28, PLUS, True)
    f.label(P(20, 98), "10 less", color=GIVEN, size=12, bold=True)
    f.label(P(20, -62), "10 more", color=GIVEN, size=12, bold=True)
    f.label(P(-62, 20), "1 less", color=GIVEN, size=12, bold=True)
    f.label(P(108, 20), "1 more", color=GIVEN, size=12, bold=True)
    return f

WINDOWS = [53, 26, 74]
assert [neighbour(53, -1, 0), neighbour(53, 1, 0), neighbour(53, 0, -1), neighbour(53, 0, 1)] == [43, 63, 52, 54]
def windows(name, answers):
    f = Fig(name)
    for i, n in enumerate(WINDOWS): piece(f, i * 170, 0, n, PLUS, answers)
    return f
@fig
def windows_q(): return windows("windows_q", False)
@fig
def windows_ans(): return windows("windows_ans", True)

# our own chart pieces (the same kind as the book's): (known number, cells as (rows down, boxes right))
PIECES = [(7, [(0, 0), (0, 1), (1, 0), (1, -1), (2, 0)]),
          (47, [(0, 0), (-1, 1), (-1, 2), (0, 1), (1, 1)]),
          (64, [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]),
          (13, [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)]),
          (35, [(0, 0), (-1, 0), (-1, 1), (1, 0), (1, -1)]),
          (82, [(0, 0), (-1, -1), (-1, 0), (-1, 1), (1, 0)])]
def pieces(name, answers):
    f = Fig(name)
    for i, (n, shape) in enumerate(PIECES):
        piece(f, (i % 3) * 210 + 50, -(i // 3) * 200, n, shape, answers)
    return f
@fig
def pieces_q(): return pieces("pieces_q", False)
@fig
def pieces_ans(): return pieces("pieces_ans", True)

# ---------------------------------------------------------------- growing block patterns
S = 18
def block(f, x, y, fill):
    box(f, x, y, S, S, fill=fill, color=GIVEN)

def stair(n):      # 1, 2, ... n blocks in columns, tallest on the left
    return [(c, r) for c in range(n) for r in range(n - c)]
def square(n):
    return [(c, r) for c in range(n) for r in range(n)]
def house(n):      # 2 rows of n+1 blocks with n blocks on top
    return [(c, r) for c in range(n + 1) for r in range(2)] + [(c + 0.5, 2) for c in range(n)]

PATTERNS = {"A": (stair, [1, 3, 6, 10, 15]), "B": (square, [1, 4, 9, 16, 25]), "C": (house, [5, 8, 11, 14, 17])}
for _k, (_fn, _counts) in PATTERNS.items():
    assert [len(_fn(i + 1)) for i in range(5)] == _counts, _k

def blocks_row(name, key, shown, answers):
    fn, counts = PATTERNS[key]
    f = Fig(name)
    x = 0
    for i in range(shown + (2 if answers else 0)):
        cells = fn(i + 1)
        new = i >= shown
        for c, r in cells: block(f, x + c * S, r * S, ORANGE if new else BLUE)
        w = max(c for c, r in cells) * S + S
        f.text(P(x + w / 2, -16), str(len(cells)), bold=True, size=14, color=ANS if new else INK)
        assert len(cells) == counts[i]
        x += w + 34
    return f

for _k in "ABC":
    FIGS.append((lambda k: (lambda: blocks_row(f"blocks_{k.lower()}", k, 3, False)))(_k))
    FIGS.append((lambda k: (lambda: blocks_row(f"blocks_{k.lower()}_ans", k, 3, True)))(_k))

# ---------------------------------------------------------------- dice sums (Bingo)
SUMS = {s: sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s) for s in range(2, 13)}
assert SUMS[7] == 6 and SUMS[2] == SUMS[12] == 1 and sum(SUMS.values()) == 36
@fig
def dice_table():
    f = Fig("dice_table")
    for a in range(1, 7):
        box(f, a * 38, 0, 38, 38, fill=GREY); f.text(P(a * 38 + 19, 19), str(a), bold=True)
        box(f, 0, -a * 38, 38, 38, fill=GREY); f.text(P(19, -a * 38 + 19), str(a), bold=True)
        for b in range(1, 7):
            s = a + b
            box(f, a * 38, -b * 38, 38, 38, fill=YELLOW if s == 7 else WHITE, color=HELP)
            f.text(P(a * 38 + 19, -b * 38 + 19), str(s), bold=s == 7, size=14)
    box(f, 0, 0, 38, 38, fill=WHITE); f.text(P(19, 19), "+", bold=True)
    f.label(P(0, 60), "first dice along the top, second dice down the side", anchor="start", size=12)
    return f

@fig
def bingo_grid():
    f = Fig("bingo_grid")
    nums = [7, 6, 8, 7, 5, 9, 6, 7, 8, 4, 10, 7]
    for i, n in enumerate(nums):
        r, c = divmod(i, 4)
        box(f, c * 44, -r * 44, 44, 44, fill=WHITE)
        f.text(P(c * 44 + 22, -r * 44 + 22), str(n), bold=True, size=16)
    assert all(2 <= n <= 12 for n in nums) and len(nums) == 12
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
