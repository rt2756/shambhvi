"""Figures for class 2 maths Ch 10, Fun at the Fair (money: notes and coins, paise and rupees, spending
and change, adding and taking away rupees). Every picture checks its own numbers: a ride's notes and
coins add up to its price; the count-up line's jumps land on the money she started with; paise coins
add up to 100 paise; balloon rows are summed from the prize list; each way of paying an amount is a
list of notes and coins whose total is asserted; the tens-and-ones picture regroups 10 ones into a ten
and checks the total."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

# our own plain drawings of money: a note is a coloured rectangle, a coin a circle with its value
NOTE_COL = {10: "#d7a86e", 20: "#d4e157", 50: "#80deea", 100: "#b39ddb", 200: "#ffb74d", 500: "#b0bec5"}
COINS = {1, 2, 5, 10, 20}

def note(f, x, y, v, w=74, h=36):
    box(f, x, y, w, h, fill=NOTE_COL[v])
    box(f, x + 5, y + 5, w - 10, h - 10, fill=NOTE_COL[v], color="#78909c")
    f.text(P(x + w / 2, y + h / 2), f"₹{v}", bold=True, size=14)
    return w

def coin(f, x, y, v, r=17, paise=False):
    f.circle(P(x + r, y + r), r, color="#8d6e63", w=2.2)
    f.circle(P(x + r, y + r), r - 4, color="#bcaaa4", w=1)
    f.text(P(x + r, y + r), f"{v}p" if paise else f"₹{v}", bold=True, size=11 if (paise or v >= 10) else 13)
    return 2 * r

def money(f, x, y, parts, gap=8):
    """parts: list of values (notes are 10/20/50/... drawn as notes unless marked as coins 'c10')."""
    total = 0
    for p in parts:
        if isinstance(p, str) and p.startswith("c"):
            v = int(p[1:]); x += coin(f, x, y, v) + gap
        elif p in (1, 2, 5):
            v = p; x += coin(f, x, y, v) + gap
        else:
            v = p; x += note(f, x, y, v) + gap
        total += v
    return total, x

# ---------------------------------------------------------------- Rupal's rides
RIDES = [("merry-go-round", 10, [10]), ("toy train", 20, [20]), ("big wheel", 15, ["c10", 5])]

@fig
def rides():
    f = Fig("rides")
    for i, (nm, price, parts) in enumerate(RIDES):
        x0 = i * 190
        box(f, x0, -10, 170, 100, fill="#fffde7", color="#fbc02d")
        f.text(P(x0 + 85, 70), nm, bold=True)
        tot, _ = money(f, x0 + 14, 10, parts)
        assert tot == price, (nm, tot)
    assert sum(r[1] for r in RIDES) == 45
    return f

# ---------------------------------------------------------------- counting up to find what was spent
def count_up(name, start, jumps, end, unit=8):
    f = Fig(name)
    f.seg(P(0, 0), P(end * unit + 20, 0), w=2)
    for t in range(0, end + 1, 10):
        f.seg(P(t * unit, -6), P(t * unit, 6), w=1.6)
        f.text(P(t * unit, -20), f"{t}", color=HELP, size=12)
    x = start
    f.dot(P(start * unit, 0), color=GIVEN)
    if start % 10: f.text(P(start * unit, -20), f"{start}", color=GIVEN, bold=True, size=12)
    for j in jumps:
        a, b = x * unit, (x + j) * unit
        f.carc(P((a + b) / 2, -6), (b - a) / 2 + 2, 15, 165, color=ASK, w=2.2)
        f.text(P((a + b) / 2, (b - a) / 2 + 10), f"+{j}", color=ASK, bold=True, size=13)
        x += j
        f.dot(P(x * unit, 0), color=ASK)
    assert x == end, (name, x)
    return f

@fig
def count_up_8(): return count_up("count_up_8", 8, [20, 20, 2], 50)
@fig
def count_up_3(): return count_up("count_up_3", 3, [7, 30], 40)

# ---------------------------------------------------------------- the notes we use
@fig
def notes_row():
    f = Fig("notes_row")
    x = 0
    for v in (10, 20, 50, 100, 200, 500):
        x += note(f, x, 0, v, w=86, h=42) + 12
    x = 0
    for v in (1, 2, 5, 10, 20):
        x += coin(f, x, -56, v, r=19) + 14
    return f

# ---------------------------------------------------------------- paise
def paise_row(f, y, v, label=True):
    n = 100 // v
    assert n * v == 100
    x = 0
    for _ in range(n):
        x += coin(f, x, y, v, r=16, paise=True) + 6
    f.label(P(x + 10, y + 16), f"= 100 paise = ₹1", anchor="start", bold=True, size=13, color=ANS)
    return n

@fig
def paise_50():
    f = Fig("paise_50"); assert paise_row(f, 0, 50) == 2; return f
@fig
def paise_25():
    f = Fig("paise_25"); assert paise_row(f, 0, 25) == 4; return f
@fig
def paise_20():
    f = Fig("paise_20"); assert paise_row(f, 0, 20) == 5; return f

# ---------------------------------------------------------------- pop the balloon
PRIZE = {"pink": 1, "red": 2, "blue": 5, "yellow": 10, "green": 20}
BCOL = {"pink": "#f48fb1", "red": "#e53935", "blue": "#29b6f6", "yellow": "#fdd835", "green": "#43a047"}
BOARD = [["red", "pink", "blue", "pink", "red", "yellow"],
         ["pink", "green", "red", "pink", "red", "pink"],
         ["red", "yellow", "pink", "blue", "red", "pink"]]

def balloon(f, x, y, col, r=14):
    f.poly([P(x + r * math.cos(k / 12 * 6.2832), y + 1.2 * r * math.sin(k / 12 * 6.2832)) for k in range(12)],
           fill=BCOL[col])
    f.seg(P(x, y - 1.2 * r), P(x, y - 1.2 * r - 12), color=HELP, w=1)

@fig
def balloon_board():
    f = Fig("balloon_board")
    box(f, 0, 0, 280, 130, fill="#283593")
    for r, row in enumerate(BOARD):
        for c, col in enumerate(row):
            balloon(f, 30 + c * 44, 105 - r * 40, col)
    for i, (col, v) in enumerate(PRIZE.items()):
        f.label(P(300, 116 - i * 24), f"{col} ₹{v}", anchor="start", bold=True, size=14, color=BCOL[col] if col not in ("yellow", "pink") else "#f9a825" if col == "yellow" else "#d81b60")
    f.text(P(345, 140), "Prize money", bold=True)
    return f

BROWS = [["red", "pink"], ["red", "green", "red"], ["blue", "blue", "pink"], ["green", "yellow"]]
BWANT = [3, 24, 11, 30]

def balloon_rows(name, rows, sums=None):
    f = Fig(name)
    for i, row in enumerate(rows):
        y = -i * 50
        for k, col in enumerate(row):
            balloon(f, 20 + k * 40, y, col)
        tot = sum(PRIZE[c] for c in row)
        if sums is not None:
            assert tot == sums[i], (row, tot)
            f.text(P(220, y), f"₹{tot}", bold=True, color=ANS)
        f.text(P(-14, y), f"{i + 1}.", bold=True, size=13)
    return f

@fig
def balloons_q(): return balloon_rows("balloons_q", BROWS)

# answers for B, C and D, checked against the wanted totals
MAKE = [(["yellow", "blue", "red"], 17), (["green", "red"], 22), (["green", "yellow", "pink"], 31),
        (["green", "yellow", "blue"], 35), (["green", "yellow", "blue", "red"], 37)]
@fig
def balloons_make():
    return balloon_rows("balloons_make", [m[0] for m in MAKE], [m[1] for m in MAKE])

# three different colours: try every choice to be sure 35 is the most; four colours: 37
from itertools import combinations
assert max(sum(PRIZE[c] for c in t) for t in combinations(PRIZE, 3)) == 35
assert max(sum(PRIZE[c] for c in t) for t in combinations(PRIZE, 4)) == 37

# ---------------------------------------------------------------- many ways to pay
WAYS66 = [[50, 10, 5, 1], [20, 20, 20, 5, 1], [50, 2, 2, 2, 10], [10, 10, 10, 10, 10, 10, 5, 1]]

@fig
def ways_66():
    f = Fig("ways_66")
    for i, parts in enumerate(WAYS66):
        tot, x = money(f, 0, -i * 52, parts)
        assert tot == 66, (parts, tot)
        f.text(P(x + 30, -i * 52 + 18), "= ₹66", bold=True, color=ANS)
    return f

WAYS = {54: [[20, "c10", "c10", "c10", 2, 2], [50, 2, 2], [20, 20, 10, 2, 2], [50, 1, 1, 1, 1]],
        85: [[50, 20, 10, 5], [50, 10, 10, 10, 5], [20, 20, 20, 20, 5], [50, 20, 5, 5, 5]]}
for amt, ws in WAYS.items():
    for w in ws:
        assert sum(int(p[1:]) if isinstance(p, str) else p for p in w) == amt, (amt, w)

# ---------------------------------------------------------------- shopping
SHOP = [("ball", 20), ("balloon", 10), ("notebook", 15), ("curd", 28), ("pencil", 3), ("biscuits", 5),
        ("water bottle", 55), ("crayons", 20), ("oranges", 30), ("pen", 10), ("mug", 10), ("milk", 32), ("toy car", 15)]

@fig
def shop_tags():
    f = Fig("shop_tags")
    for i, (nm, p) in enumerate(SHOP):
        x, y = (i % 5) * 140, -(i // 5) * 54
        f.poly([P(x, y), P(x + 110, y), P(x + 124, y + 17), P(x + 110, y + 34), P(x, y + 34)], fill="#fff8e1")
        f.circle(P(x + 112, y + 17), 3, color=INK, w=1)
        f.text(P(x + 52, y + 24), nm, size=12, bold=True)
        f.text(P(x + 52, y + 9), f"₹{p}", size=13, color=ASK, bold=True)
    return f

PRICE = dict(SHOP)
BUY = [(["notebook", "curd"], ["c10", 20]), (["oranges", "mug"], [50, 5]), (["crayons", "water bottle", "ball"], [20, "c10", "c10"])]
BUY_ANS = [(43, 30, "13 more needed"), (40, 55, "15 left"), (95, 40, "55 more needed")]

@fig
def buy_money():
    f = Fig("buy_money")
    for i, ((items, parts), (need, have, _)) in enumerate(zip(BUY, BUY_ANS)):
        y = -i * 60
        assert sum(PRICE[t] for t in items) == need
        f.label(P(0, y + 18), f"Row {i + 1}: you have", anchor="start", bold=True, size=13)
        tot, _ = money(f, 140, y, parts)
        assert tot == have
    return f

# ---------------------------------------------------------------- adding with ₹10 notes and ₹1 coins
@fig
def add_18_32():
    f = Fig("add_18_32")
    def row(y, tens, ones, label):
        x = 0
        for _ in range(tens): x += note(f, x, y, 10, w=50, h=28) + 6
        x += 10
        for _ in range(ones): x += coin(f, x, y, 1, r=11) + 4
        f.label(P(x + 14, y + 14), label, anchor="start", bold=True, size=13)
        return tens * 10 + ones
    a = row(0, 1, 8, "₹18 = 1 ten and 8 ones")
    b = row(-44, 3, 2, "₹32 = 3 tens and 2 ones")
    c = row(-100, 4, 10, "together: 4 tens and 10 ones")
    d = row(-144, 5, 0, "10 ones make 1 more ten: 5 tens = ₹50")
    assert a + b == c == d == 50
    f.seg(P(0, -60), P(560, -60), color=HELP, w=1.2, dash="5 4")
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
