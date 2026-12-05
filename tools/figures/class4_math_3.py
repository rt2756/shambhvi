"""Figures for class 4 maths Ch 3, Patterns Around Us. Every number in a picture is checked by the
script: the tree field, cup stacks and sweet trays count what they draw; the coin pictures add up
the coins and notes they draw; pairing pictures put things in twos and assert that exactly the odd
numbers have one left over; the 1-100 chart shades a cell only when the number is even."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, WHITE = "#fff59d", "#f8bbd0", "#cfd8dc", "#c5e1a5", "#bbdefb", "#ffcc80", "#ffffff"
LEAF, TAN, LAVENDER = "#66bb6a", "#d7b98e", "#e1bee7"
ODD_COL, EVEN_COL = "#ffcdd2", "#c8e6c9"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=24):
    f.poly([add(c, (r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n))) for k in range(n)],
           fill=fill, color=color)

# ---------------------------------------------------------------- 3.1 coconut trees (top view)
def tree(f, c):
    """A coconut tree seen from above: a star of leaves round a brown middle."""
    for k in range(6):
        a = 30 + 60 * k
        f.poly([c, along(c, a - 12, 10), along(c, a, 14), along(c, a + 12, 10)], fill=LEAF, color="#2e7d32")
    disc(f, c, 3, "#8d6e63", n=10)
    return 1

def trees_fig(name, show):
    f = Fig(name)
    count = 0
    for bx in range(3):
        for by in range(3):
            x0, y0 = bx * 135, by * 135
            for i in range(3):
                for j in range(3):
                    count += tree(f, P(x0 + 18 + i * 32, y0 + 18 + j * 32))
            if show:
                f.poly([P(x0 - 2, y0 - 2), P(x0 + 98, y0 - 2), P(x0 + 98, y0 + 98), P(x0 - 2, y0 + 98)],
                       fill="none", color=ASK)
                f.text(P(x0 + 48, y0 + 110), "9", color=ASK, bold=True, size=14)
    assert count == 81, count
    if show:
        f.label(P(185, -22), "9 patches of 9 trees = 81 trees", bold=True, color=ASK)
    return f

@fig
def trees(): return trees_fig("trees", False)
@fig
def trees_ans(): return trees_fig("trees_ans", True)

# a small worked example: a bed of flowers, 4 rows of 6
@fig
def flowers():
    f = Fig("flowers")
    n = 0
    for r in range(4):
        for c in range(6):
            cen = P(c * 34, r * 34)
            for k in range(5):
                disc(f, along(cen, 90 + 72 * k, 7), 6, PINK, n=12)
            disc(f, cen, 5, YELLOW, n=12); n += 1
        f.text(P(6 * 34 + 10, r * 34 - 5), "6", color=ASK, bold=True, size=14, anchor="start")
    assert n == 24
    f.label(P(85, -36), "4 rows of 6 flowers", bold=True)
    return f

# ---------------------------------------------------------------- 3.1 Muniamma's cups
CUPS = [11, 10, 9, 9, 10, 11]

def cup(f, x, y):
    f.poly([P(x, y), P(x + 30, y), P(x + 36, y + 12), P(x - 6, y + 12)], fill=TAN, color="#6d4c41")

def cups_fig(name, show):
    f = Fig(name)
    total = 0
    for s, h in enumerate(CUPS):
        x = s * 56
        for k in range(h):
            cup(f, x, k * 12); total += 1
            if show and k >= 10:
                f.poly([P(x, k * 12), P(x + 30, k * 12), P(x + 36, k * 12 + 12), P(x - 6, k * 12 + 12)],
                       fill=ORANGE, color=ASK)
        if show and h < 10:
            for k in range(h, 10):
                f.poly([P(x, k * 12), P(x + 30, k * 12), P(x + 36, k * 12 + 12), P(x - 6, k * 12 + 12)],
                       fill="none", color=ASK)
        f.text(P(x + 15, -16), str(h) if show else "", color=GIVEN, bold=True, size=13)
    assert total == 60, total
    if show:
        f.seg(P(-14, 120), P(5 * 56 + 50, 120), color=ASK, w=1.6, dash="5,4")
        f.label(P(5 * 56 + 54, 120), "10", color=ASK, bold=True, anchor="start", size=13)
        # moving the top cup of each tall stack into a gap makes six stacks of 10
        assert sum(h - 10 for h in CUPS if h > 10) == sum(10 - h for h in CUPS if h < 10)
        f.label(P(150, -40), "Move the 2 orange cups into the 2 dashed gaps: 6 stacks of 10 = 60", bold=True, size=13)
    return f

@fig
def cups(): return cups_fig("cups", False)
@fig
def cups_ans(): return cups_fig("cups_ans", True)

# ---------------------------------------------------------------- 3.1 sweet trays
def tray_fig(name, show):
    f = Fig(name)
    for k in (2, 1):                        # two trays peeping out underneath
        box(f, -k * 10, -k * 10, 240, 240, fill="#90caf9", color="#1565c0")
    box(f, 0, 0, 240, 240, fill=BLUE, color="#1565c0")
    c = P(120, 120)
    peda = laddoo = 0
    for i in range(-3, 4):                  # the plus: a row and a column of 7, sharing the middle
        for p in {(i, 0), (0, i)}:          # a set, so the middle one is drawn only once
            disc(f, add(c, (p[0] * 30, p[1] * 30)), 12, WHITE); peda += 1
    for sx in (-1, 1):                      # four slanting arms of 3 laddoos
        for sy in (-1, 1):
            for t in (1, 2, 3):
                disc(f, add(c, (sx * t * 30, sy * t * 30)), 11, ORANGE); laddoo += 1
    assert (peda, laddoo) == (13, 12), (peda, laddoo)
    if show:
        f.label(P(120, -46), "one tray: 13 pedas (white) and 12 laddoos (orange)", bold=True, size=13)
    return f

@fig
def tray(): return tray_fig("tray", False)
@fig
def tray_ans(): return tray_fig("tray_ans", True)

# ---------------------------------------------------------------- 3.2 money
NOTE_COL = {10: "#d7a97a", 20: "#e6ee9c", 50: "#80deea", 100: "#b39ddb"}
def note(f, c, v, upright=False):
    w, h = (30, 60) if upright else (60, 30)
    box(f, c[0] - w / 2, c[1] - h / 2, w, h, fill=NOTE_COL[v])
    f.text(add(c, (0, -5)), f"₹{v}", bold=True, size=12)
    return v

def coin(f, c, v, r=16):
    disc(f, c, r, {1: "#e0e0e0", 2: "#e0e0e0", 5: "#ffe082", 10: "#ffd54f", 20: "#dcedc8"}[v])
    f.text(add(c, (0, -5)), f"₹{v}", bold=True, size=11)
    return v

@fig
def money_star():
    """Book's first picture: a ₹20 in the middle, ₹10s on the slants, ₹5s up-down-left-right."""
    f = Fig("money_star")
    t = coin(f, P(0, 0), 20, r=19)
    for k in range(4):
        t += coin(f, along(P(0, 0), 45 + 90 * k, 62), 10, r=18)
        t += coin(f, along(P(0, 0), 90 * k, 88), 5)
    assert t == 80, t
    return f

@fig
def money_frame():
    """Book's second picture: ₹10 notes make a frame, eight ₹5 coins in the middle, ₹1 coins at the corners."""
    f = Fig("money_frame")
    t = 0
    for x in (-38, 38):
        t += note(f, P(x, 78), 10) + note(f, P(x, -78), 10)
    t += note(f, P(-98, 0), 10, upright=True) + note(f, P(98, 0), 10, upright=True)
    for x in (-54, -18, 18, 54):
        for y in (-18, 18):
            t += coin(f, P(x, y), 5)
    for x in (-98, 98):
        for y in (-78, 78):
            t += coin(f, P(x, y), 1, r=14)
    assert t == 104, t
    return f

@fig
def money_example():
    """Worked example: a ring of 6 ₹5 coins round a ₹10 coin."""
    f = Fig("money_example")
    t = coin(f, P(0, 0), 10, r=18)
    for k in range(6):
        t += coin(f, along(P(0, 0), 90 + 60 * k, 50), 5)
    assert t == 40, t
    return f

def money_pile(name, amount):
    """Answer picture: an amount made with ₹10, ₹5, ₹2 and ₹1 coins, tens first, ₹10 coins in rows of
    5 (each row is ₹50) so the pile is easy to count; the coins must add up to the amount."""
    f = Fig(name)
    tens, rest = divmod(amount, 10)
    small = []
    for v in (5, 2, 1):
        while rest >= v:
            small.append(v); rest -= v
    t = 0
    for k in range(tens):
        t += coin(f, P((k % 5) * 38, -(k // 5) * 38), 10)
    rows = (tens + 4) // 5
    for r in range(rows):
        n = min(5, tens - r * 5)
        f.label(P(5 * 38 + 4, -r * 38 - 5), f"₹{n * 10}", anchor="start", bold=True, color=GIVEN, size=13)
    for k, v in enumerate(small):
        t += coin(f, P(k * 38, -rows * 38 - 10), v)
    assert t == amount, (name, t)
    f.label(P(-16, -rows * 38 - 52), f"{tens} coins of ₹10 and {' + '.join('₹' + str(v) for v in small)} = ₹{amount}",
            anchor="start", bold=True, color=ANS, size=13)
    return f

@fig
def money_36(): return money_pile("money_36", 36)
@fig
def money_125(): return money_pile("money_125", 125)
@fig
def money_183(): return money_pile("money_183", 183)

# ---------------------------------------------------------------- 3.3 pairs: odd and even
def pairs(f, n, x0, y0, col=YELLOW, odd_col=ASK, r=8, step=20):
    """n counters in pairs: two in each column; a last lone counter (if any) is red. Returns the
    number of counters left without a partner."""
    for k in range(n):
        lone = (k == n - 1 and n % 2 == 1)
        disc(f, P(x0 + (k // 2) * step, y0 - (k % 2) * step), r, ODD_COL if lone else col,
             color=odd_col if lone else INK, n=16)
    return n % 2

@fig
def pairs_1_10():
    f = Fig("pairs_1_10")
    for n in range(1, 11):
        x, y = ((n - 1) % 5) * 130, -((n - 1) // 5) * 110
        left = pairs(f, n, x, y)
        assert left == (1 if n % 2 else 0)
        f.text(P(x + 20, y + 26), str(n), bold=True)
        f.text(P(x + 20, y - 48), "odd" if left else "even", color=ASK if left else ANS, bold=True, size=13)
    return f

SHIRLEY = {"A": 3, "B": 5, "C": 11, "D": 17, "E": 7, "F": 1}
SHIV = {"P": 4, "Q": 8, "R": 14, "S": 12, "T": 6}

def strips(name, groups, col):
    """Each group is a card holding coins two in a row, like the book's coin cards."""
    f = Fig(name)
    x = 0
    for lab, n in groups.items():
        rows = (n + 1) // 2
        top = rows * 22 + 8
        box(f, x, 0, 50, top, fill=col)
        for k in range(n):
            disc(f, P(x + 14 + (k % 2) * 22, top - 15 - (k // 2) * 22), 9, "#ffe082", n=16)
        f.text(P(x + 25, -18), lab, bold=True, color=GIVEN)
        assert (n % 2 == 1) == (name == "shirley"), (lab, n)
        x += 66
    return f

@fig
def shirley(): return strips("shirley", SHIRLEY, PINK)
@fig
def shiv(): return strips("shiv", SHIV, LAVENDER)

# ---------------------------------------------------------------- 3.4 the ones digit decides
def ten_frame(f, x, y):
    """A ten as 5 pairs: two rows of five."""
    box(f, x - 12, y - 32, 108, 46, fill="#eceff1", color=HELP)
    for k in range(10):
        disc(f, P(x + (k // 2) * 20, y - (k % 2) * 20), 8, YELLOW, n=16)

@fig
def tens_pairs():
    f = Fig("tens_pairs")
    for row, n in enumerate((36, 37)):
        y = -row * 80
        t, o = divmod(n, 10)
        for i in range(t):
            ten_frame(f, i * 120, y)
        left = pairs(f, o, t * 120 + 6, y)
        assert left == n % 2
        f.label(P(-24, y - 15), f"{n}", anchor="end", bold=True, size=18)
        f.label(P(t * 120 + 6 + ((o + 1) // 2) * 20 + 10, y - 15),
                "1 left over: odd" if left else "no one left: even", anchor="start", bold=True,
                color=ASK if left else ANS, size=13)
    return f

@fig
def chart_100():
    f = Fig("chart_100")
    for n in range(1, 101):
        r, c = (n - 1) // 10, (n - 1) % 10
        x, y = c * 34, -r * 26
        box(f, x, y, 34, 26, fill=EVEN_COL if n % 2 == 0 else WHITE, color="#90a4ae")
        f.text(P(x + 17, y + 8), str(n), size=12, bold=(n % 2 == 0))
    # every shaded column has an even ones digit
    for c in range(10):
        ones = (c + 1) % 10
        assert all(((r * 10 + c + 1) % 2 == 0) == (ones % 2 == 0) for r in range(10))
    return f

@fig
def book_pages():
    """An open book: the left page is even, the right page odd."""
    f = Fig("book_pages")
    box(f, 0, 0, 150, 190, fill="#fffde7")
    box(f, 150, 0, 150, 190, fill="#fffde7")
    for i in range(8):
        f.seg(P(20, 160 - i * 16), P(130, 160 - i * 16), color=GREY, w=2)
        f.seg(P(170, 160 - i * 16), P(280, 160 - i * 16), color=GREY, w=2)
    f.text(P(20, 12), "36", bold=True, anchor="start", color=ANS)
    f.text(P(280, 12), "37", bold=True, anchor="end", color=ASK)
    assert 36 % 2 == 0 and 37 % 2 == 1
    return f

# ---------------------------------------------------------------- 3.5 neighbours and sums
@fig
def consecutive():
    f = Fig("consecutive")
    for i, n in enumerate(range(20, 30)):
        c = P(i * 46, 0)
        disc(f, c, 18, EVEN_COL if n % 2 == 0 else ODD_COL, n=24)
        f.text(add(c, (0, -5)), str(n), bold=True)
        f.text(add(c, (0, -38)), "E" if n % 2 == 0 else "O", bold=True, color=ANS if n % 2 == 0 else ASK)
    f.label(P(0, -66), "E = even, O = odd: they take turns", anchor="start", size=13)
    return f

def sum_fig(name, a, b):
    f = Fig(name)
    la = pairs(f, a, 0, 0, col=YELLOW)
    xb = ((a + 1) // 2) * 20 + 40
    lb = pairs(f, b, xb, 0, col="#b3e5fc")
    f.text(P(xb - 25, -16), "+", bold=True, size=20)
    f.text(P(((a - 1) // 2) * 10, 26), str(a), bold=True)
    f.text(P(xb + ((b - 1) // 2) * 10, 26), str(b), bold=True)
    s = a + b
    msg = (f"{a} + {b} = {s}: the two lone ones make a pair, so {s} is even" if la and lb else
           f"{a} + {b} = {s}: one lone counter is still left, so {s} is odd" if la != lb else
           f"{a} + {b} = {s}: no one is left alone, so {s} is even")
    assert (s % 2 == 1) == (la != lb)
    f.label(P(0, -50), msg, anchor="start", bold=True, size=13, color=ANS if s % 2 == 0 else ASK)
    return f

@fig
def sum_7_9(): return sum_fig("sum_7_9", 7, 9)
@fig
def sum_6_5(): return sum_fig("sum_6_5", 6, 5)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
