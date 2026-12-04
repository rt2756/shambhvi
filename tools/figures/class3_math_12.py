"""Figures for class 3 maths Ch 12, Give and Take (adding and subtracting 3-digit numbers; money).
Every picture checks its own numbers: box diagrams assert that the parts make the whole; hundreds-tens-
ones blocks are drawn by the counting helper from class3_math_6 (which asserts its total) at every step
of a regrouping; number-line hops are asserted to land where they say; the 451-530 grid colours the
answers it computes; notes and coins add up to the amount written beside them; the number loop is
asserted to come back to where it started."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, blocks, NL, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, place
from class3_math_3 import hop

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

# ---------------------------------------------------------------- box diagrams
def bar(name, parts, whole, labels, top, width=420):
    """Parts side by side (None = the unknown) under a brace for the whole (None = unknown)."""
    f = Fig(name)
    known = [p for p in parts if p is not None]
    if None in parts:
        parts = [p if p is not None else whole - sum(known) for p in parts]
    if whole is None: whole = sum(parts)
    assert sum(parts) == whole, (name, parts, whole)
    x = 0
    for k, (p, lab) in enumerate(zip(parts, labels)):
        w = p / whole * width
        box(f, x, 0, w, 44, fill=(PINK, BLUE)[k])
        f.label(P(x + w / 2, 22), lab, bold=True, size=13, color=ASK if "?" in lab else INK)
        x += w
    f.seg(P(0, 58), P(x, 58), w=1.6); f.seg(P(0, 52), P(0, 64), w=1.6); f.seg(P(x, 52), P(x, 64), w=1.6)
    f.label(P(x / 2, 78), top, bold=True, size=14, color=ASK if "?" in top else INK)
    return f

@fig
def box_364_52(): return bar("box_364_52", [364, 52], None, ["364 saplings", "52"], "? saplings in all")
@fig
def box_230_75(): return bar("box_230_75", [75, None], 230, ["75 packed", "? still to pack"], "230 saplings ordered")
@fig
def box_boys(): return bar("box_boys", [234, 156], None, ["234 boys", "156 girls"], "? children in all")
@fig
def box_books(): return bar("box_books", [138, None], 356, ["138 given out", "? left"], "356 books")
@fig
def box_sacks(): return bar("box_sacks", [210, None], 305, ["210 unloaded", "? still on the truck"], "305 sacks")
@fig
def box_465_756(): return bar("box_465_756", [465, None], 756, ["₹465 in the morning", "? earned"], "₹756 in the afternoon")
@fig
def box_640_215(): return bar("box_640_215", [640, 215], None, ["rice ₹640", "sugar ₹215"], "? earned in all")

# ---------------------------------------------------------------- blocks: adding 364 + 52
def hto_row(f, h, t, o, y, label, fill=YELLOW):
    """Draw h flats, t rods and o cubes even when t or o is more than 9 (before regrouping)."""
    x = 0
    from class3_math_6 import flat, rod, cube, C
    total = 0
    for _ in range(h): total += flat(f, x, y, fill); x += 10 * C + 8
    x = max(x, 140) + 10
    for _ in range(t): total += rod(f, x, y, fill); x += C + 4
    x = max(x, 140 + 10 + 14 * 10) + 10
    for k in range(o): total += cube(f, x + (k % 5) * (C + 3), y + (k // 5) * (C + 3), fill)
    f.label(P(470, y + 30), label, anchor="start", bold=True, size=13)
    return total

@fig
def add_364_52():
    f = Fig("add_364_52")
    assert hto_row(f, 3, 6, 4, 0, "364") == 364
    assert hto_row(f, 0, 5, 2, -80, "52", fill=GREEN) == 52
    assert hto_row(f, 3, 11, 6, -160, "together: 3 H, 11 T, 6 O") == 416
    assert hto_row(f, 4, 1, 6, -240, "10 tens → 1 hundred: 416") == 416
    for x, s in ((60, "Hundreds"), (210, "Tens"), (330, "Ones")): f.label(P(x, 82), s, bold=True, size=13, color=GIVEN)
    return f

@fig
def sub_230_75():
    f = Fig("sub_230_75")
    assert hto_row(f, 2, 3, 0, 0, "230") == 230
    assert hto_row(f, 2, 2, 10, -80, "open 1 ten: 2 H, 2 T, 10 O") == 230
    assert hto_row(f, 2, 2, 5, -160, "take away 5 ones: 225") == 225
    assert hto_row(f, 1, 12, 5, -240, "open 1 hundred: 1 H, 12 T, 5 O") == 225
    assert hto_row(f, 1, 5, 5, -320, "take away 7 tens: 155") == 155
    assert 230 - 75 == 155
    for x, s in ((60, "Hundreds"), (210, "Tens"), (330, "Ones")): f.label(P(x, 82), s, bold=True, size=13, color=GIVEN)
    return f

# ---------------------------------------------------------------- number line 364 + 52
@fig
def nl_364_52():
    f = Fig("nl_364_52")
    nl = NL(f, 364, 416, 620)
    v = 364
    for j in (10, 10, 10, 10, 10, 2):
        nl.tick(v, str(v), big=True); hop(nl, v, v + j, f"+{j}", hmax=26); v += j
    nl.tick(v, str(v), big=True)
    assert v == 364 + 52
    return f

# ---------------------------------------------------------------- the 451-530 grid
GRID_Q = [("456 + 10", 456 + 10), ("481 + 19", 481 + 19), ("489 + 21 + 15", 489 + 21 + 15),
          ("495 + 23", 495 + 23), ("467 + 51", 467 + 51), ("519 − 40", 519 - 40)]

def grid_fig(name, show):
    f = Fig(name); s = 46
    ans = {v for _, v in GRID_Q}
    assert ans == {466, 500, 525, 518, 479}          # 495 + 23 and 467 + 51 both land on 518
    for r in range(8):
        for c in range(10):
            n = 521 - r * 10 + c
            fill = "#a5d6a7" if (show and n in ans) else "#fff8e1"
            box(f, c * s, -r * 32, s - 2, 30, fill=fill, color="#f9a825")
            f.text(P(c * s + s / 2 - 1, -r * 32 + 15), str(n), size=13, bold=show and n in ans)
    assert all(451 <= v <= 530 for v in ans)
    return f

@fig
def grid_q(): return grid_fig("grid_q", False)
@fig
def grid_ans(): return grid_fig("grid_ans", True)

# ---------------------------------------------------------------- money
NOTE_COL = {10: "#d7a97a", 20: "#e6ee9c", 50: "#80deea", 100: "#b39ddb", 500: "#a5d6a7"}

def note(f, x, y, v):
    box(f, x, y, 54, 28, fill=NOTE_COL[v])
    f.text(P(x + 27, y + 14), f"₹{v}", bold=True, size=13)
    return 60

def coin(f, x, y, v):
    f.poly([add(P(x + 14, y + 14), (14 * math.cos(a / 10), 14 * math.sin(a / 10))) for a in range(0, 63, 3)],
           fill="#ffe082" if v == 5 else "#e0e0e0")
    f.text(P(x + 14, y + 14), f"₹{v}", bold=True, size=11)
    return 34

def money(f, items, x0, y):
    x = x0
    for v in items:
        x += note(f, x, y, v) if v >= 10 else coin(f, x, y, v)
    return sum(items), x

LEFT = [[50, 50], [10, 10, 1], [50, 10, 1, 1], [5, 5, 1], [1] * 10, [50, 20]]
RIGHT = [[10], [100], [20, 1], [20, 20, 20, 10], [10, 1], [20, 20, 10, 10, 1, 1]]
MATCH = {0: 1, 1: 2, 2: 5, 3: 4, 4: 0, 5: 3}            # left row -> right row with the same value

def match_fig(name, show):
    f = Fig(name)
    for i, items in enumerate(LEFT):
        tot, _ = money(f, items, 0, -i * 44)
        f.label(P(-10, -i * 44 + 14), "abcdef"[i] + ")", anchor="end", bold=True, size=13)
        if show: f.label(P(350, -i * 44 + 14), f"= ₹{tot}", anchor="start", bold=True, size=13, color=ANS)
    for j, items in enumerate(RIGHT):
        tot, _ = money(f, items, 480, -j * 44)
        f.label(P(470, -j * 44 + 14), str(j + 1) + ")", anchor="end", bold=True, size=13)
        if show: f.label(P(860, -j * 44 + 14), f"= ₹{tot}", anchor="start", bold=True, size=13, color=ANS)
    for i, j in MATCH.items():
        assert sum(LEFT[i]) == sum(RIGHT[j]), (i, j)
        if show: f.seg(P(400, -i * 44 + 14), P(450, -j * 44 + 14), color=ANS, w=1.6)
    assert sorted(MATCH.values()) == list(range(6))
    return f

@fig
def match_q(): return match_fig("match_q", False)
@fig
def match_ans(): return match_fig("match_ans", True)

@fig
def five_hundred():
    f = Fig("five_hundred")
    note(f, 0, 0, 500)
    f.label(P(80, 14), "=", bold=True, size=18)
    tot, _ = money(f, [100] * 5, 100, 0)
    assert tot == 500
    return f

@fig
def pay_two_ways():
    f = Fig("pay_two_ways")
    ways = [(55, [50, 5], [20, 20, 10, 5]), (30, [20, 10], [10, 10, 5, 5]), (28, [20, 5, 1, 1, 1], [10, 10, 5, 1, 1, 1]),
            (20, [20], [10, 5, 5])]
    for k, (price, a, b) in enumerate(ways):
        y = -k * 44
        f.label(P(-10, y + 14), f"₹{price}", anchor="end", bold=True, size=14, color=GIVEN)
        ta, xa = money(f, a, 0, y)
        tb, _ = money(f, b, 320, y)
        f.label(P(300, y + 14), "or", bold=True, size=13, color=HELP)
        assert ta == tb == price, (price, ta, tb)
    return f

# ---------------------------------------------------------------- the number loop
LOOP = [120, 123, 130, 156, 175, 170, 140, 125, 120]          # around the loop and back
STEPS = [b - a for a, b in zip(LOOP, LOOP[1:])]
HIDDEN = {1, 4, 6}                                       # circles left empty in the question
HIDDEN_OPS = {2, 5}                                      # step boxes left empty

def loop_fig(name, show):
    f = Fig(name)
    pos = [P(0, 0), P(150, 0), P(300, 0), P(450, 0), P(450, -150), P(300, -150), P(150, -150), P(0, -150)]
    for i in range(8):
        a, b = pos[i], pos[(i + 1) % 8]
        f.seg(a, b, color=HELP, w=1.6)
        d = dirto(a, b); tip = P(a[0] + (b[0] - a[0]) * 0.72, a[1] + (b[1] - a[1]) * 0.72)
        f.seg(tip, along(tip, d + 150, 10), color=HELP, w=1.6); f.seg(tip, along(tip, d - 150, 10), color=HELP, w=1.6)
        mid = P((a[0] + b[0]) / 2 + (0 if a[1] == b[1] else 34), (a[1] + b[1]) / 2 + (22 if a[1] == b[1] else 0))
        s = STEPS[i]; txt = f"+{s}" if s > 0 else f"−{-s}"
        if i in HIDDEN_OPS and not show:
            box(f, mid[0] - 22, mid[1] - 11, 44, 22, fill=WHITE, color=ASK)
        else:
            f.label(mid, txt, bold=True, size=13, color=ANS if i in HIDDEN_OPS else GIVEN)
    for i in range(8):
        c = pos[i]
        f.poly([add(c, (26 * math.cos(a / 10), 18 * math.sin(a / 10))) for a in range(0, 63, 3)],
               fill=WHITE if (i in HIDDEN and not show) else YELLOW)
        if i not in HIDDEN or show:
            f.text(c, str(LOOP[i]), bold=True, size=14, color=ANS if i in HIDDEN else INK)
    f.label(P(0, -186), "start at 120 and go round the arrows", anchor="start", color=HELP, size=12)
    assert LOOP[0] == LOOP[-1] and sum(STEPS) == 0
    return f

@fig
def loop_q(): return loop_fig("loop_q", False)
@fig
def loop_ans(): return loop_fig("loop_ans", True)

# ---------------------------------------------------------------- digit cards
def card(f, x, y, d):
    box(f, x, y, 30, 40, fill="#fffde7", color=ASK)
    f.text(P(x + 15, y + 20), str(d), bold=True, size=18, color=ASK)

@fig
def cards_best():
    from itertools import permutations
    sums, diffs = [], []
    for p in permutations(range(6)):
        if p[0] and p[3]:
            a, b = p[0] * 100 + p[1] * 10 + p[2], p[3] * 100 + p[4] * 10 + p[5]
            sums.append(a + b)
            if a > b: diffs.append(a - b)
    assert max(sums) == 531 + 420 == 951 and min(diffs) == 301 - 254 == 47
    f = Fig("cards_best")
    for k, (a, b, txt) in enumerate(((531, 420, "biggest sum: 531 + 420 = 951"), (301, 254, "smallest difference: 301 − 254 = 47"))):
        y = -k * 110
        for i, d in enumerate(str(a)): card(f, i * 34, y, int(d))
        for i, d in enumerate(str(b)): card(f, 130 + i * 34, y, int(d))
        f.label(P(0, y - 18), txt, anchor="start", bold=True, size=13, color=ANS)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
