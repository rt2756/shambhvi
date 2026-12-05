"""Figures for class 4 maths Ch 4, Thousands Around Us. Every number in a picture is checked by the
script:
- block and token pictures add up what they draw (1000 / 100 / 10 / 1 each) and assert the total;
- regrouping pictures draw the blocks exactly as the question gives them, then check that making
  groups of ten gives the number in the answer;
- number patterns compute every tile from the first tile and the step, and assert the numbers the
  question shows sit in the right places;
- number lines place every mark at its value (and assert it lies on the line);
- arrow cards are overlapped right-aligned, and the digits left showing are asserted to spell the number;
- the Find Me grid reads every 4-digit number across its rows and asserts each clue has exactly one answer."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, blocks, rod, cube, flat, NL, C, YELLOW, PINK, GREEN, BLUE, ORANGE, WHITE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

TOKEN = {1000: "#c5e1a5", 100: "#ffcc80", 10: "#bbdefb", 1: "#f8bbd0"}
LIGHT = {"worm": "#c5e1a5", "train": "#c5cae9", "pumpkin": "#ffcc80", "car": "#ffcdd2", "fish": "#fff59d",
         "queue": "#e1bee7", "flower": "#f8bbd0", "seed": "#ffe0b2", "truck": "#cfd8dc", "leaf": "#c8e6c9"}

def digits4(n):
    return n // 1000, n // 100 % 10, n // 10 % 10, n % 10

# ---------------------------------------------------------------- lunch: blocks for 52, 145, 325, 508
LUNCH = [("12:00 to 12:30", 52), ("12:30 to 1:00", 145), ("1:00 to 1:30", 325), ("1:30 to 2:00", 508)]

@fig
def lunch_blocks():
    f = Fig("lunch_blocks")
    for i, (slot, n) in enumerate(LUNCH):
        y = -i * 100
        f.label(P(0, y + 30), f"{slot}:", anchor="end", bold=True, size=14)
        right = blocks(f, n, 14, y)
        h, t, o = n // 100, n // 10 % 10, n % 10
        f.label(P(right + 16, y + 30), f"{n} = {h} H + {t} T + {o} O", anchor="start", bold=True, size=14, color=ANS)
    assert max(LUNCH, key=lambda s: s[1])[0] == "1:30 to 2:00" and min(LUNCH, key=lambda s: s[1])[0] == "12:00 to 12:30"
    return f

# ---------------------------------------------------------------- 3-digit numbers from 3, 5, 0, 8 below 550
MAKE3 = [305, 308, 350, 385, 503, 538]
assert len(set(MAKE3)) == 6 and all(100 <= n < 550 and set(str(n)) <= set("3508") for n in MAKE3)

@fig
def nl_make3_ans():
    f = Fig("nl_make3_ans"); nl = NL(f, 200, 600, 640)
    for v in range(200, 601, 10): nl.tick(v, str(v) if v % 50 == 0 else None, v % 50 == 0)
    for i, v in enumerate(MAKE3): nl.mark(v, dy=18 * (i % 2))
    return f

# ---------------------------------------------------------------- number patterns (tiles)
def seq(name, start, step, count, shown, fill, answers=False, per_row=10, first=None):
    """count tiles: tile k holds start + k * step; only `shown` are written unless answers=True."""
    f = Fig(name)
    vals = [start + k * step for k in range(count)]
    assert set(shown) <= set(vals), (name, shown)
    for k, n in enumerate(vals):
        r, c = divmod(k, per_row)
        x, y = c * 64, -r * 50
        box(f, x, y, 58, 38, fill=fill if n in shown else WHITE)
        lab = str(n) if n != first else f"{n}th"
        if n in shown: f.text(P(x + 29, y + 19), lab, bold=True, size=15)
        elif answers: f.text(P(x + 29, y + 19), lab, bold=True, size=15, color=ANS)
    if answers: f.label(P(0, 52), f"each tile is {step} more than the tile before it", anchor="start", size=13, color=HELP)
    return f

PATTERNS = {   # name: (start, step, count, shown, colour key)
    "worm":    (787, 1, 20, {787, 788}, "worm"),
    "train":   (925, 1, 10, {933, 934}, "train"),
    "pumpkin": (629, 10, 10, {679, 689}, "pumpkin"),
    "car":     (333, 5, 10, {338, 348}, "car"),
    "fish":    (167, 100, 10, {367, 567}, "fish"),
    "queue":   (997, 1, 8, {1000, 1001, 1002}, "queue"),
    "flower":  (1027, 1, 8, {1027, 1028}, "flower"),
    "seed":    (2007, 1, 8, {2008, 2009}, "seed"),
    "truck":   (4886, 1, 8, {4892, 4893}, "truck"),
    "leaf":    (7996, 1, 8, {8002, 8003}, "leaf"),
}
# the shown tiles sit where the question says they do
assert [629 + 10 * k for k in (5, 6)] == [679, 689]          # 6th and 7th pumpkins
assert [333 + 5 * k for k in (1, 3)] == [338, 348]           # 2nd and 4th cars
assert [167 + 100 * k for k in (2, 4)] == [367, 567]         # 3rd and 5th fish
assert 925 + 8 == 933 and 925 + 9 == 934                     # last two coaches
assert 4886 + 7 == 4893 and 7996 + 7 == 8003                 # last two boxes

for _name, (_s, _st, _c, _sh, _col) in PATTERNS.items():
    for _ans in (False, True):
        FIGS.append((lambda nm, s, st, c, sh, col, a: (lambda: seq(f"seq_{nm}{'_ans' if a else ''}", s, st, c, sh, LIGHT[col], a,
                                                                       first=1000 if nm == "queue" else None)))(_name, _s, _st, _c, _sh, _col, _ans))

# ---------------------------------------------------------------- the 1001-1100 sheet, crossed to 1032
LAST = 1032
@fig
def grid_1001():
    f = Fig("grid_1001")
    crossed = 0
    for k in range(100):
        r, c = divmod(k, 10); n = 1001 + k
        x, y = c * 52, -r * 26
        box(f, x, y, 52, 26, fill="#fffde7" if n <= LAST else WHITE)
        f.text(P(x + 26, y + 13), str(n), size=12, bold=n <= LAST)
        if n <= LAST:
            f.seg(P(x + 8, y + 4), P(x + 44, y + 22), color=ASK, w=1.6); crossed += 1
    assert crossed == 32 and 1000 + crossed == LAST
    return f

# ---------------------------------------------------------------- Dienes blocks: 1, 10, 100, 1000
def big_cube(f, x, y, s=6, d=3.2):
    """A thousand block: a 10 x 10 front face of small squares, with 10 layers going back."""
    n = 10; S = n * s; D = n * d
    f.poly([P(x, y + S), P(x + S, y + S), P(x + S + D, y + S + D), P(x + D, y + S + D)], fill=YELLOW)
    f.poly([P(x + S, y), P(x + S + D, y + D), P(x + S + D, y + S + D), P(x + S, y + S)], fill="#fff176")
    box(f, x, y, S, S, fill=YELLOW)
    for k in range(1, n):
        f.seg(P(x + k * s, y), P(x + k * s, y + S), color="#bfa94a", w=0.7)
        f.seg(P(x, y + k * s), P(x + S, y + k * s), color="#bfa94a", w=0.7)
        f.seg(P(x + k * s, y + S), P(x + k * s + D, y + S + D), color="#bfa94a", w=0.7)
        f.seg(P(x + k * d, y + S + k * d), P(x + S + k * d, y + S + k * d), color="#bfa94a", w=0.7)
        f.seg(P(x + S + k * d, y + k * d), P(x + S + k * d, y + S + k * d), color="#bfa94a", w=0.7)
        f.seg(P(x + S, y + k * s), P(x + S + D, y + k * s + D), color="#bfa94a", w=0.7)
    return n * n * n

@fig
def dienes():
    f = Fig("dienes")
    total = cube(f, 0, 0); f.text(P(3, -20), "1", bold=True)
    total += rod(f, 50, 0); f.text(P(53, -20), "10", bold=True)
    total += flat(f, 100, 0); f.text(P(130, -20), "100", bold=True)
    v = big_cube(f, 210, 0); total += v; f.text(P(250, -20), "1000", bold=True)
    assert v == 10 * 100 == 1000 and total == 1111
    f.label(P(0, -50), "1 cube · a rod = 10 cubes · a flat = 10 rods · a big cube = 10 flats", anchor="start", size=13, color=HELP)
    return f

# ---------------------------------------------------------------- breaking up 1000 on a number line
BREAK = [900, 800, 850, 760]
@fig
def nl_break_ans():
    f = Fig("nl_break_ans")
    for i, a in enumerate(BREAK):
        y = -i * 150
        nl = NL(f, 0, 1000, 600, y)
        for v in range(0, 1001, 50): nl.tick(v, str(v) if v % 100 == 0 else None, v % 100 == 0)
        x1, x2 = nl.x(a), nl.x(1000)
        f.dot(P(x1, y), color=GIVEN); f.dot(P(x2, y), color=GIVEN)
        c = P((x1 + x2) / 2, y); r = (x2 - x1) / 2
        f.carc(c, r, 0, 180, color=ANS, w=2)
        f.label(P(c[0], y + r + 12), f"{a} + {1000 - a} = 1000", color=ANS, bold=True, size=13)
        assert a + (1000 - a) == 1000
    return f

# ---------------------------------------------------------------- grouping and regrouping
def loose(name, H, T, O, circled=False, caption=None):
    """Draw H flats, T rods and O cubes exactly as given (rods in one row, cubes in rows of 10).
    With circled=True, groups of ten rods and ten cubes are boxed, as a child would ring them."""
    f = Fig(name)
    x = 0
    for _ in range(H): flat(f, x, 0); x += 10 * C + 12
    rx0 = x
    for k in range(T): rod(f, x + k * (C + 5), 0)
    x += T * (C + 5) + 14 if T else 0
    if circled:
        for g in range(T // 10):
            x0 = rx0 + g * 10 * (C + 5) - 3
            f.poly([P(x0, -4), P(x0 + 10 * (C + 5) - 1, -4), P(x0 + 10 * (C + 5) - 1, 10 * C + 4), P(x0, 10 * C + 4)], fill="none", color=ASK)
    cx0 = x
    for k in range(O):
        r, c = divmod(k, 10)
        cube(f, cx0 + c * (C + 4), 10 * C - C - r * (C + 6))
    if circled:
        for g in range(O // 10):
            y0 = 10 * C - C - g * (C + 6)
            f.poly([P(cx0 - 3, y0 - 3), P(cx0 + 10 * (C + 4) - 1, y0 - 3), P(cx0 + 10 * (C + 4) - 1, y0 + C + 3), P(cx0 - 3, y0 + C + 3)], fill="none", color=ASK)
    value = 100 * H + 10 * T + O
    # regroup: ten ones -> a ten, ten tens -> a hundred
    t2, o2 = T + O // 10, O % 10
    h2, t2 = H + t2 // 10, t2 % 10
    assert 100 * h2 + 10 * t2 + o2 == value
    if caption is not None:
        f.label(P(0, -24), caption.format(h=h2, t=t2, o=o2, n=value), anchor="start", bold=True, size=14, color=ANS if circled else INK)
    f.value = (h2, t2, o2, value)
    return f

REGROUP = {"a": (0, 0, 14, 14), "b": (0, 0, 23, 23), "c": (0, 1, 27, 37), "d": (0, 10, 6, 106),
           "e": (0, 11, 14, 124), "f": (1, 12, 14, 234)}
for _k, (_h, _t, _o, _n) in REGROUP.items():
    assert 100 * _h + 10 * _t + _o == _n
    FIGS.append((lambda k, h, t, o: (lambda: loose(f"regroup_{k}", h, t, o)))(_k, _h, _t, _o))
    FIGS.append((lambda k, h, t, o: (lambda: loose(f"regroup_{k}_ans", h, t, o, True, "{h} H + {t} T + {o} O = {n}" if h else "{t} T + {o} O = {n}")))(_k, _h, _t, _o))

@fig
def group_34():
    return loose("group_34", 0, 0, 34, True, "3 tens + 4 ones = 34")

@fig
def group_250():
    return loose("group_250", 0, 25, 0, True, "2 hundreds + 5 tens + 0 ones = 250")

# ---------------------------------------------------------------- tokens
def token(f, x, y, v):
    box(f, x, y, 44, 22, fill=TOKEN[v])
    f.text(P(x + 22, y + 11), str(v), size=12, bold=True)
    return v

def pile(f, x, y, vals, per_row=6):
    """Draw the tokens in the order given (mixed up, like a real pile); return their total."""
    total = 0
    for k, v in enumerate(vals):
        r, c = divmod(k, per_row)
        total += token(f, x + c * 50, y - r * 28, v)
    return total, (len(vals) - 1) // per_row + 1

def T_(spec):
    """'1000 1 1' -> [1000, 1, 1]"""
    return [int(s) for s in spec.split()]

TOKENS = [   # (label, tokens in a mixed-up order, number)
    ("a", T_("1 1000"), 1001),
    ("b", T_("1 1000 1"), 1002),
    ("c", T_("1000 1 1 1"), 1003),
    ("d", T_("1000 1 1 1 1 1"), 1005),
    ("e", T_("1000 10"), 1010),
    ("f", T_("100 1000"), 1100),
    ("g", T_("1000 10 10 1 10 1 1 1 1 1 1 1"), 1038),
    ("h", T_("1000 100 100 100 1 1 100"), 1402),
    ("i", T_("10 100 100 100 10 1000 10 100 100"), 1530),
    ("j", T_("1000 1 1 10 1 1000 1 1 1 1 1 1000 1"), 3019),
    ("k", T_("1000 100 100 10 1000 100 10 1000 10 100 100 1000 100 1 10 1000 1 1000 1 10 1 10 1 1"), 6666),
    ("l", T_("1000 10 1000 10 10 1000 10 1000 10 1000 10 1000 10 1000 10 1000 10 1000"), 9090),
]
def tokens_table(name, rows):
    f = Fig(name); y = 0
    for lab, vals, n in rows:
        total, nrows = pile(f, 30, y, vals)
        assert total == n, (lab, total, n)
        f.text(P(8, y + 11), f"({lab})", bold=True, size=14)
        y -= nrows * 28 + 16
        f.seg(P(0, y + 33), P(330, y + 33), color="#cfd8dc", w=1)
    return f

@fig
def tokens_1001(): return tokens_table("tokens_1001", TOKENS[:1])
@fig
def tokens_q1(): return tokens_table("tokens_q1", TOKENS[1:7])
@fig
def tokens_q2(): return tokens_table("tokens_q2", TOKENS[7:])

# plates used each month
PLATES = [("February", T_("1000 100 100 10 1 1 1"), 1213), ("March", T_("1000 1000 1 100 10 10"), 2121),
          ("September", T_("1000 1000 100 100 1 1 1000 1000 100 100 1 1 1000 100 100 1 1 1"), 5607),
          ("October", T_("1000 1000 100 100 10 10 1000 1000 100 100 10 10 1000 1000 100 10 10 10"), 6570),
          ("November", T_("1000 100 100 100 1 1 1 1000 100 100 100 1 1 1 1000 100 100 100 1 1 1"), 3909),
          ("December", T_("1000 1000 1000 1000"), 4000)]
def plates(name, rows):
    f = Fig(name)
    for i in range(0, len(rows), 2):
        y = -(i // 2) * 150
        for j, (month, vals, n) in enumerate(rows[i:i + 2]):
            x = j * 420
            total, nrows = pile(f, x, y, vals, per_row=7)
            assert total == n, (month, total, n)
            f.label(P(x, y - nrows * 28 - 6), f"{month}: ______", anchor="start", bold=True, size=14)
    return f

@fig
def plates_feb_mar(): return plates("plates_feb_mar", PLATES[:2])
@fig
def plates_q(): return plates("plates_q", PLATES[2:])
assert PLATES[2][2] < PLATES[3][2] and PLATES[4][2] < PLATES[5][2] and PLATES[0][2] < PLATES[1][2]

# ---------------------------------------------------------------- place-value slider (4 digits)
@fig
def slider_1895():
    f = Fig("slider_1895")
    n = 1895
    ds = digits4(n)
    for c, (dg, nm) in enumerate(zip(ds, ("Th", "H", "T", "O"))):
        x = c * 64
        for k in range(10):
            y = (dg - k) * 24
            box(f, x, y, 40, 22, fill=[GREEN, ORANGE, BLUE, PINK][c] if k != dg else WHITE)
            f.text(P(x + 20, y + 11), str(k), bold=(k == dg), size=14)
        f.text(P(x + 20, dg * 24 + 40), nm, size=13, bold=True, color=GIVEN)
    f.poly([P(-8, -3), P(240, -3), P(240, 25), P(-8, 25)], fill="none", color=ASK)
    assert int("".join(map(str, ds))) == n
    f.label(P(120, 24 * (min(ds) - 9) - 30), "The window shows 1 | 8 | 9 | 5 = 1895", bold=True)
    return f

# ---------------------------------------------------------------- number lines with 4-digit numbers
NL4 = {  # name: (a, b, small step, big step, given marks, marks to place)
    "a": (1000, 1100, 5, 10, [1001, 1038], [1043, 1069, 1084]),
    "b": (2000, 2500, 25, 100, [], [2025, 2080, 2175, 2245, 2295, 2310, 2390, 2430, 2460]),
    "c": (5500, 5725, 5, 25, [], [5512, 5548, 5590, 5636, 5673, 5695]),
    "d": (8500, 9000, 50, 500, [], [8679, 8763, 8923, 8990]),
}
def nl4(key, answers):
    a, b, s, big, given, todo = NL4[key]
    f = Fig(f"nl4_{key}{'_ans' if answers else ''}"); nl = NL(f, a, b, 660)
    for v in range(a, b + 1, s): nl.tick(v, str(v) if (v - a) % big == 0 else None, (v - a) % big == 0)
    for v in given: nl.mark(v, color=GIVEN)
    if answers:
        for i, v in enumerate(sorted(todo)): nl.mark(v, color=ASK, dy=18 * (i % 2))
    return f
for _k in NL4:
    for _a in (False, True):
        FIGS.append((lambda k, a: (lambda: nl4(k, a)))(_k, _a))

# ---------------------------------------------------------------- arrow cards
def arrow_cards(name, n):
    f = Fig(name)
    parts = [d * 10 ** (3 - i) for i, d in enumerate(digits4(n))]
    W = 30  # width of one digit
    # the separate cards
    x = 0
    for p in parts:
        if p == 0: continue              # there is no card for a zero: nothing to add
        s = str(p); w = len(s) * W
        f.poly([P(x, 0), P(x + w, 0), P(x + w + 12, 15), P(x + w, 30), P(x, 30)], fill="#fff9c4")
        f.text(P(x + w / 2, 15), s, bold=True, size=18)
        x += w + 30
    # the same cards laid on top of each other, lined up at the arrow heads
    showing = [" "] * 4
    cards = [p for p in parts if p]
    for p in cards:                      # biggest first, smaller ones cover its right-hand end
        s = str(p)
        for i, ch in enumerate(s): showing[4 - len(s) + i] = ch
    y = -60
    for p in cards:
        s = str(p); w = len(s) * W; x0 = 4 * W - w
        f.poly([P(x0, y), P(4 * W, y), P(4 * W + 12, y + 15), P(4 * W, y + 30), P(x0, y + 30)], fill="#fff9c4")
    for i, ch in enumerate(showing): f.text(P(i * W + W / 2, y + 15), ch, bold=True, size=18)
    assert "".join(showing) == str(n)
    f.label(P(4 * W + 30, y + 15), f"= {n}", anchor="start", bold=True, size=18, color=ANS)
    return f

@fig
def arrow_3452(): return arrow_cards("arrow_3452", 3452)
@fig
def arrow_4085(): return arrow_cards("arrow_4085", 4085)

# ---------------------------------------------------------------- Find Me grid
GRID = ["94072638", "20385199", "77770908", "81325798", "96208137", "07041294"]
def windows():
    for r, row in enumerate(GRID):
        for c in range(len(row) - 3):
            s = row[c:c + 4]
            if s[0] != "0": yield int(s), r, c
NUMS = list(windows())
VALS = [n for n, _, _ in NUMS]
CLUES = [
    ("1", lambda n: n == 4072),
    ("2", lambda n: n == 3851),
    ("3", lambda n: len(set(str(n))) == 1),
    ("4", lambda n: n == min(VALS)),
    ("5", lambda n: n == max(VALS)),
    ("6", lambda n: 5000 < n < 5200),
    ("7", lambda n: 6000 < n < 6300),
    ("8", lambda n: set(str(n)) <= set("123456")),
]
FOUND = {}
for _lab, _test in CLUES:
    hits = [w for w in NUMS if _test(w[0])]
    assert len(hits) == 1, (_lab, hits)
    FOUND[_lab] = hits[0]
assert [FOUND[k][0] for k in "12345678"] == [4072, 3851, 7777, 1294, 9620, 5199, 6208, 1325]
assert sorted(n for n in VALS if n // 1000 == 1) == [1294, 1325] and sorted(n for n in VALS if n // 1000 == 9) == [9407, 9620]

def findme(name, answers):
    f = Fig(name); S = 40
    cols = ["#c62828", "#2e7d32", "#1565c0", "#ef6c00", "#6a1b9a", "#00838f", "#ad1457", "#5d4037"]
    for r, row in enumerate(GRID):
        for c, d in enumerate(row):
            box(f, c * S, -r * S, S, S, fill=WHITE)
            f.text(P(c * S + S / 2, -r * S + S / 2), d, bold=True, size=18)
    if answers:
        used = {}
        for i, k in enumerate("12345678"):
            n, r, c = FOUND[k]
            overlap = any(rr == r and not (c + 4 <= cc or cc + 4 <= c) for rr, cc in used.values())
            used[k] = (r, c)
            m = 9 if overlap else 4
            x0, x1, y0, y1 = c * S + m, (c + 4) * S - m, -r * S + m, -r * S + S - m
            for p1, p2 in ((P(x0, y0), P(x1, y0)), (P(x1, y0), P(x1, y1)), (P(x1, y1), P(x0, y1)), (P(x0, y1), P(x0, y0))):
                f.seg(p1, p2, color=cols[i], w=2.6)
            f.label(P(len(GRID[0]) * S + 20, -i * 28 + S / 2), f"{k}: {n}", anchor="start", bold=True, size=15, color=cols[i])
    return f

@fig
def findme_q(): return findme("findme_q", False)
@fig
def findme_ans(): return findme("findme_ans", True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
