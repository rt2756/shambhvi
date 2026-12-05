"""Figures for class 2 maths Ch 1, A Day at the Beach (tens and ones up to 99).
Every picture counts what it draws and asserts the count equals the number it stands for: groups of
ten (necklaces, trays, block sticks, ten strips, ten cards) and loose ones; the 100-grids count their
coloured squares; the boat race orders the boats by their drawn distance from the finish line; the
August 2023 calendar comes from Python's calendar module (1 August 2023 is a Tuesday)."""
import calendar, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WHITE, YELLOW, RED, GREEN, ORANGE, BROWN = "#ffffff", "#fff176", "#e53935", "#7cb342", "#fb8c00", "#8d6e63"
SHELL, TEAL, BLUE, PURPLE, PINK, SAND = "#ffe0b2", "#26a69a", "#1e88e5", "#8e24aa", "#ec407a", "#fff3e0"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def ball(f, c, r, fill, color=INK, n=14):
    """A filled circle drawn as a polygon (geo.circle has no fill)."""
    f.poly([along(c, 360 * k / n, r) for k in range(n)], fill=fill, color=color)
    return 1

def tens_ones(n): return n // 10, n % 10

# ---------------------------------------------------------------- opening beach count
def coconut_bunch(f, x, y, k=4):
    for i in range(k): ball(f, P(x + (i % 2) * 18, y + (i // 2) * 18), 9, GREEN)
    return k

def boat(f, x, y, fill=BROWN, w=60):
    f.poly([P(x, y + 14), P(x + w, y + 14), P(x + w - 12, y), P(x + 12, y)], fill=fill)
    f.seg(P(x + w / 2, y + 14), P(x + w / 2, y + 40), w=2)
    f.poly([P(x + w / 2, y + 40), P(x + w / 2 + 16, y + 32), P(x + w / 2, y + 24)], fill=WHITE)
    return 1

def child(f, x, y, fill=PINK):
    f.poly([P(x - 10, y), P(x + 10, y), P(x, y + 26)], fill=fill)
    ball(f, P(x, y + 34), 8, SHELL)
    return 1

def basket(f, x, y, k=10):
    box(f, x, y, 110, 16, fill=BROWN)
    for i in range(k): ball(f, P(x + 11 + (i % 5) * 22, y + 24 + (i // 5) * 16), 7.5, ORANGE)
    return k

@fig
def beach_count():
    f = Fig("beach_count")
    rows = [("Coconuts", 12), ("Boats", 5), ("Children", 6), ("Oranges", 23)]
    got = {}
    y = 300
    # coconuts: 3 bunches of 4
    f.label(P(0, y + 10), "Coconuts", anchor="start", bold=True)
    got["Coconuts"] = sum(coconut_bunch(f, 130 + 60 * i, y) for i in range(3))
    y -= 70
    f.label(P(0, y + 10), "Boats", anchor="start", bold=True)
    got["Boats"] = sum(boat(f, 120 + 75 * i, y) for i in range(5))
    y -= 70
    f.label(P(0, y + 10), "Children", anchor="start", bold=True)
    got["Children"] = sum(child(f, 140 + 40 * i, y, [PINK, BLUE, YELLOW][i % 3]) for i in range(6))
    y -= 80
    f.label(P(0, y + 20), "Oranges", anchor="start", bold=True)
    got["Oranges"] = basket(f, 120, y) + basket(f, 250, y)
    got["Oranges"] += sum(ball(f, P(395 + 22 * i, y + 12), 7.5, ORANGE) for i in range(3))
    assert got == dict(rows), got
    return f

# ---------------------------------------------------------------- shop groups
def necklace(f, cx, cy, k, r=26, fill=SHELL):
    f.circle(P(cx, cy), r, color=BROWN, w=1.4)
    for i in range(k): ball(f, along(P(cx, cy), 90 + 360 * i / k, r), 6 if k > 6 else 7, fill)
    return k

@fig
def shop_necklaces():
    f = Fig("shop_necklaces")
    n = sum(necklace(f, 40 + 70 * i, 0, 10) for i in range(4))
    assert n == 40
    return f

def balloon_group(f, x, y, k):
    for i in range(k):
        c = P(x + (i % 5) * 14, y + 40 + (i // 5) * 14)
        f.seg(c, P(x + 28, y), color=HELP, w=1)
    for i in range(k):
        ball(f, P(x + (i % 5) * 14, y + 40 + (i // 5) * 14), 7, [RED, BLUE, YELLOW, GREEN][i % 4])
    return k

@fig
def shop_balloons():
    f = Fig("shop_balloons")
    n = sum(balloon_group(f, 100 * i, 0, 10) for i in range(3))
    for i in range(4):
        ball(f, P(310 + 22 * i, 40), 8, [RED, BLUE, YELLOW, GREEN][i]); f.seg(P(310 + 22 * i, 32), P(310 + 22 * i, 0), color=HELP, w=1)
        n += 1
    assert n == 34
    return f

def banana(f, x, y):
    f.poly([P(x, y), P(x + 6, y), P(x + 12, y + 30), P(x + 8, y + 32)], fill=YELLOW)
    return 1

@fig
def shop_bananas():
    f = Fig("shop_bananas")
    n = 0
    for b in range(2):
        x0 = b * 130
        f.seg(P(x0 + 10, 40), P(x0 + 100, 40), color=BROWN, w=4)
        n += sum(banana(f, x0 + 9 * i, 4) for i in range(10))
    n += sum(banana(f, 290 + 18 * i, 4) for i in range(6))
    assert n == 26
    return f

@fig
def surbhi_bracelets():
    f = Fig("surbhi_bracelets")
    n = sum(necklace(f, 30 + 64 * i, 0, 5, r=22) for i in range(6))
    assert n == 30
    return f

@fig
def mother_necklaces():
    f = Fig("mother_necklaces")
    n = sum(necklace(f, 34 + 72 * i, 0, 10, r=28, fill="#b3e5fc") for i in range(5))
    assert n == 50
    return f

# ---------------------------------------------------------------- chikoo trays
def tray(f, x, y, k=10, r=6):
    box(f, x, y, 66, 30, fill="#ffcdd2", color=RED)
    for i in range(k): ball(f, P(x + 9 + (i % 5) * 12, y + 8 + (i // 5) * 14), r, BROWN)
    return k

def chikoos(name, n, label=None):
    f = Fig(name)
    t, o = tens_ones(n)
    total = sum(tray(f, 76 * i, 0) for i in range(t))
    x = 76 * t + 8
    total += sum(ball(f, P(x + (i % 5) * 14, 8 + (i // 5) * 14), 6, BROWN) for i in range(o))
    assert total == n, (name, total)
    if label: f.label(P(0, -18), label, anchor="start", bold=True)
    return f

@fig
def chikoo_one_tray(): return chikoos("chikoo_one_tray", 10)

@fig
def chikoo_stall():
    f = Fig("chikoo_stall")
    n = sum(tray(f, 76 * (i % 4), 40 * (i // 4)) for i in range(8))
    assert n == 80
    return f

for _n in (25, 43, 35, 58):
    FIGS.append((lambda n: (lambda: chikoos(f"chikoos_{n}", n)))(_n))

MATCH = [("P", 72), ("Q", 28), ("R", 56), ("S", 80)]   # our own order of the four pictures

@fig
def chikoo_match():
    f = Fig("chikoo_match")
    for i, (lab, n) in enumerate(MATCH):
        y = -60 * i
        f.text(P(-20, y + 15), lab, bold=True, size=18)
        t, o = tens_ones(n)
        total = sum(tray(f, 70 * k, y, r=5) for k in range(t))
        total += sum(ball(f, P(70 * t + 8 + (k % 5) * 12, y + 8 + (k // 5) * 12), 5, BROWN) for k in range(o))
        assert total == n
    return f

# ---------------------------------------------------------------- block sticks and ten strips
COLS = ["#fdd835", "#43a047", "#1e3a8a", "#e53935", "#263238", "#ef6c00", "#7e57c2", "#fff59d", "#90a4ae", "#880e4f"]
B = 12   # one block / unit

def block_stick(f, x, y):
    for i in range(10): box(f, x, y + i * B, B, B, fill=COLS[i])
    return 10

def loose_block(f, x, y, i):
    box(f, x, y, B, B, fill=COLS[(i + 5) % 10]); return 1

def blocks(name, n):
    f = Fig(name)
    t, o = tens_ones(n)
    total = sum(block_stick(f, x=(B + 6) * i, y=0) for i in range(t))
    total += sum(loose_block(f, (B + 6) * t + 10, i * (B + 6), i) for i in range(o))
    assert total == n, (name, total)
    return f

@fig
def block_stick_one(): return blocks("block_stick_one", 10)

def strip(f, x, y, vertical=False):
    for i in range(10):
        box(f, x + (0 if vertical else i * B), y + (i * B if vertical else 0), B, B, fill=RED)
    return 10

@fig
def ten_strip_one():
    f = Fig("ten_strip_one")
    assert strip(f, 0, 0) == 10
    return f

def strips(name, n):
    f = Fig(name)
    t, o = tens_ones(n)
    total = sum(strip(f, (B + 6) * i, 0, vertical=True) for i in range(t))
    total += sum(box(f, (B + 6) * t + 10 + (i % 3) * (B + 4), 9 * B - (i // 3) * (B + 4), B, B, fill=RED) or 1 for i in range(o))
    assert total == n, (name, total)
    return f

for _n in (34, 52, 41):
    FIGS.append((lambda n: (lambda: blocks(f"blocks_{n}", n)))(_n))
for _n in (46, 63, 27):
    FIGS.append((lambda n: (lambda: strips(f"strips_{n}", n)))(_n))

# ---------------------------------------------------------------- 100-grids made of ten strips
def grid100(name, yellow):
    """10 ten strips stacked: the bottom `yellow` strips are yellow, the rest red."""
    f = Fig(name)
    cnt = {"y": 0, "r": 0}
    for row in range(10):
        col = YELLOW if row < yellow else RED
        for c in range(10):
            box(f, c * 14, row * 14, 14, 14, fill=col)
            cnt["y" if col == YELLOW else "r"] += 1
    assert cnt == {"y": yellow * 10, "r": 100 - yellow * 10}, cnt
    return f

for _y in (7, 5, 4, 2):
    FIGS.append((lambda y: (lambda: grid100(f"grid_{y * 10}_yellow", y)))(_y))

# ---------------------------------------------------------------- tens and ones cards
def ten_card(f, x, y): f.poly([P(x, y), P(x + 24, y), P(x + 12, y + 22)], fill=RED); return 10
def one_card(f, x, y): ball(f, P(x + 10, y + 10), 10, TEAL); return 1

def cards(name, n, show_sum=True):
    f = Fig(name)
    t, o = tens_ones(n)
    total = sum(ten_card(f, 30 * i, 0) for i in range(t))
    x0 = 30 * t + 24
    total += sum(one_card(f, x0 + 26 * (i % 5), -26 * (i // 5)) for i in range(o))
    assert total == n, (name, total)
    if show_sum:
        f.label(P(0, -28 - 26 * ((o - 1) // 5 if o else 0)), f"{t} ten{'s' * (t != 1)} and {o} one{'s' * (o != 1)} = {t * 10} + {o} = {n}",
                anchor="start", bold=True, color=ANS)
    return f

@fig
def cards_key():
    f = Fig("cards_key")
    ten_card(f, 0, 0); f.label(P(34, 10), "= 1 ten (a group of 10 shells)", anchor="start")
    one_card(f, 2, -40); f.label(P(34, -30), "= 1 one (1 shell)", anchor="start")
    return f

for _n in (31, 42, 35, 17):
    FIGS.append((lambda n: (lambda: cards(f"cards_{n}", n, show_sum=(n == 31))))(_n))
for _n in (93, 75, 29):
    FIGS.append((lambda n: (lambda: cards(f"cards_ans_{n}", n)))(_n))

# ---------------------------------------------------------------- 43 oranges in trays
@fig
def oranges_43():
    f = Fig("oranges_43")
    total = 0
    for i in range(4):
        box(f, 120 * i, 0, 110, 40, fill="#ffcdd2", color=RED)
        total += sum(ball(f, P(120 * i + 12 + (k % 5) * 21.5, 10 + (k // 5) * 20), 8, ORANGE) for k in range(10))
        f.text(P(120 * i + 55, -14), "10", color=HELP, size=13)
    total += sum(ball(f, P(495 + 22 * k, 20), 8, ORANGE) for k in range(3))
    f.text(P(517, -14), "3 left", color=ASK, bold=True, size=13)
    assert total == 43
    return f

# ---------------------------------------------------------------- number paths (biggest to smallest)
PATHS = {
    "path_example": [(0, 0, 65), (2, 0, 73), (1, 1, 92), (1, 3, 53), (0, 4, 20), (2, 4, 32)],
    "path_q1": [(0, 0, 47), (3, 0, 82), (1, 1, 15), (4, 1, 68), (2, 2, 90), (0, 3, 9), (3, 3, 54), (1, 4, 71), (4, 4, 26)],
    "path_q2": [(1, 0, 38), (4, 0, 61), (0, 1, 83), (3, 1, 19), (2, 2, 45), (4, 2, 76), (0, 4, 57), (2, 4, 94), (4, 4, 30)],
}
def path_grid(name, show_order=False):
    f = Fig(name)
    cells = PATHS[name]
    cols = max(c for c, r, n in cells) + 1; rows = 5
    S = 46
    for c in range(cols):
        for r in range(rows): box(f, c * S, -r * S, S, S, fill=SAND)
    for c, r, n in cells: f.text(P(c * S + S / 2, -r * S + S / 2), str(n), bold=True, size=16)
    if show_order:
        order = sorted(cells, key=lambda t: -t[2])
        for a, b in zip(order, order[1:]):
            pa = P(a[0] * S + S / 2, -a[1] * S + S / 2); pb = P(b[0] * S + S / 2, -b[1] * S + S / 2)
            a = dirto(pa, pb); tip = along(pb, a + 180, 16)
            f.seg(along(pa, a, 16), tip, color=ASK, w=2)
            for s_ in (+1, -1): f.seg(along(tip, a + 180 + 30 * s_, 10), tip, color=ASK, w=2)
    return f

@fig
def path_example(): return path_grid("path_example", True)
@fig
def path_q1(): return path_grid("path_q1")
@fig
def path_q2(): return path_grid("path_q2")
assert sorted(n for *_, n in PATHS["path_q1"])[::-1] == [90, 82, 71, 68, 54, 47, 26, 15, 9]
assert sorted(n for *_, n in PATHS["path_q2"])[::-1] == [94, 83, 76, 61, 57, 45, 38, 30, 19]

# ---------------------------------------------------------------- flash cards
def flash(f, x, digit, head):
    box(f, x, 0, 50, 56, fill=WHITE)
    f.text(P(x + 25, 28), str(digit), bold=True, size=28)
    f.text(P(x + 25, 70), head, color=HELP, size=13)

@fig
def flash_57():
    f = Fig("flash_57"); flash(f, 0, 5, "Tens"); flash(f, 56, 7, "Ones"); return f

@fig
def flash_swap():
    f = Fig("flash_swap")
    flash(f, 0, 3, "Tens"); flash(f, 56, 5, "Ones")
    f.text(P(150, 28), "swap", color=ASK, bold=True)
    flash(f, 190, 5, "Tens"); flash(f, 246, 3, "Ones")
    return f

# ---------------------------------------------------------------- boat race
BOATS = [("red", RED, 30), ("yellow", "#fbc02d", 120), ("green", "#43a047", 200),
         ("blue", BLUE, 270), ("pink", PINK, 340), ("orange", ORANGE, 420)]   # nose distance from the finish line
ROWS = {"red": 0, "yellow": 2, "green": 4, "blue": 1, "pink": 3, "orange": 5}
RACE_ORDER = [n for n, c, d in sorted(BOATS, key=lambda b: b[2])]
assert RACE_ORDER == ["red", "yellow", "green", "blue", "pink", "orange"]

@fig
def boat_race():
    f = Fig("boat_race")
    fx = 0
    f.seg(P(fx, -10), P(fx, 6 * 44 + 10), color=INK, w=3, dash="8 5")
    f.label(P(fx, 6 * 44 + 24), "FINISH", bold=True, size=14)
    for name, col, d in BOATS:
        y = 44 * (5 - ROWS[name])
        x = fx + d   # the boat's nose (left end) is d away from the finish line
        f.poly([P(x, y + 12), P(x + 14, y), P(x + 110, y), P(x + 120, y + 16), P(x + 110, y + 12)], fill=col)
        for k in range(5): ball(f, P(x + 30 + 16 * k, y + 20), 5, SHELL)
        f.label(P(x + 130, y + 10), name, anchor="start", color=col, bold=True, size=13)
    f.label(P(60, -30), "← the boats race this way", color=HELP, size=12, anchor="start")
    return f

# ---------------------------------------------------------------- August 2023 calendar
MARK = {15: "Independence Day", 29: "Onam", 30: "Raksha Bandhan"}
assert calendar.weekday(2023, 8, 1) == 1        # Tuesday
@fig
def august_2023():
    f = Fig("august_2023")
    W, H = 64, 40
    days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    for i, d in enumerate(days):
        box(f, i * W, 0, W, H, fill="#ffcdd2"); f.text(P(i * W + W / 2, H / 2), d, bold=True, size=14)
    f.label(P(3.5 * W, H + 22), "August 2023", bold=True, size=17)
    cal = calendar.Calendar(firstweekday=6)
    for r, week in enumerate(cal.monthdayscalendar(2023, 8)):
        for c, day in enumerate(week):
            y = -(r + 1) * H
            box(f, c * W, y, W, H, fill=SAND)
            if day:
                f.text(P(c * W + W / 2, y + H / 2 + (5 if day in MARK else 0)), str(day), bold=day in MARK,
                       color=ASK if day in MARK else INK, size=15)
                if day in MARK: f.text(P(c * W + W / 2, y + 8), MARK[day], size=6.5, color=ASK)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
