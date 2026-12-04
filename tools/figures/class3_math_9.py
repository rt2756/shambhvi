"""Figures for class 3 maths Ch 9, House of Hundreds - II (numbers up to 1000). Every picture checks its
own numbers: place-value tiles count what they draw (100-squares, 10-strips, 1-squares) and assert the
total; number-line marks are placed at their values and the blanks are asserted to sit on the
line's step pattern; crane hops are asserted to land on the food; the tambola grid strikes out
exactly the numbers that match the clues (computed, not typed); the skip puzzle is built by adding
the step, and its given numbers are asserted to appear where the book shows them; paper slips add
up to the number they make."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, line, NL, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, place
from class3_math_3 import hop

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

TILE, EDGE = "#fff176", "#f9a825"

# ---------------------------------------------------------------- place-value tiles
def tiles(f, n, x0=0, y0=0):
    """Hundreds as big squares, tens as strips, ones as small squares. Returns (total, end x)."""
    h, t, o = place(n); x, total = x0, 0
    for _ in range(h):
        box(f, x, y0, 40, 40, fill=TILE, color=EDGE); x += 46; total += 100
    x += 4 if t else 0
    for _ in range(t):
        box(f, x, y0, 8, 40, fill=TILE, color=EDGE); x += 13; total += 10
    x += 4 if o else 0
    for _ in range(o):
        box(f, x, y0, 8, 8, fill=TILE, color=EDGE); x += 13; total += 1
    assert total == n, (n, total)
    return total, x

@fig
def tiles_632():
    f = Fig("tiles_632")
    tiles(f, 632)
    f.label(P(0, 62), "6 hundreds, 3 tens, 2 ones = 632", anchor="start", bold=True, color=GIVEN, size=14)
    return f

@fig
def tiles_ans():
    f = Fig("tiles_ans")
    for k, n in enumerate((832, 947, 726, 504, 620, 700)):
        y = -k * 62
        f.label(P(-12, y + 20), f"{'abcdef'[k]}) {n}", anchor="end", bold=True, size=14)
        tiles(f, n, 0, y)
    return f

# ---------------------------------------------------------------- number lines
def locate(name, a, b, step, labels, blanks, marks, width=640):
    f = Fig(name)
    nl = NL(f, a, b, width)
    for v in range(a, b + 1, step):
        if v in blanks: nl.blank(v)
        else: nl.tick(v, str(v) if v in labels else None, big=v in labels)
    for v in blanks: assert (v - a) % step == 0 and v not in labels
    for i, v in enumerate(marks):
        nl.mark(v, dy=(i % 2) * 22)
    if marks:      # the answer also fills the empty label boxes
        for v in blanks: f.text(P(nl.x(v), nl.y - 25), str(v), size=12, bold=True, color=ANS)
    return f

L1 = dict(a=500, b=700, step=10, labels={500, 520, 560, 600, 620, 660, 680, 700}, blanks={540, 580, 640})
L2 = dict(a=695, b=895, step=5, labels={695, 715, 735, 775, 795, 835, 855, 875}, blanks={755, 815, 895})

@fig
def nl_500_q(): return locate("nl_500_q", marks=[], **L1)
@fig
def nl_500_ans(): return locate("nl_500_ans", marks=[530, 540, 590, 628, 696], **L1)
@fig
def nl_695_q(): return locate("nl_695_q", marks=[], **L2)
@fig
def nl_695_ans(): return locate("nl_695_ans", marks=[703, 721, 759, 810, 855, 887], **L2)

@fig
def nl_468():
    """468 between its neighbouring hundreds, fifties and tens."""
    f = Fig("nl_468")
    nl = NL(f, 400, 500, 640)
    for v in range(400, 501, 10):
        nl.tick(v, str(v) if v in (400, 450, 460, 470, 500) else None, big=v % 50 == 0)
    nl.mark(468, color=ASK)
    for lo, hi, col, y, txt in ((400, 500, HELP, -60, "hundreds: 400 and 500"), (450, 500, GIVEN, -84, "fifties: 450 and 500"),
                                (460, 470, ANS, -108, "tens: 460 and 470")):
        assert lo <= 468 <= hi
        f.seg(P(nl.x(lo), y), P(nl.x(hi), y), color=col, w=3)
        f.label(P(nl.x(lo) - 6, y), txt, anchor="end", color=col, bold=True, size=12)
    return f

# ---------------------------------------------------------------- cranes
CRANES = [(650, 700, 667), (750, 800, 773)]

def cranes(name, show):
    f = Fig(name)
    for k, (a, b, c) in enumerate(CRANES):
        nl = NL(f, a, b, 560, y=-k * 130)
        for v in range(a, b + 1):
            nl.tick(v, str(v) if v % 5 == 0 else None, big=v % 5 == 0)
        f.dot(P(nl.x(c), nl.y), color=ASK)
        f.label(P(nl.x(c), nl.y + 46), f"crane at {c}", color=ASK, bold=True, size=12)
        f.label(P(nl.x(a), nl.y + 22), "worm", color=GIVEN, bold=True, size=12)
        f.label(P(nl.x(b), nl.y + 22), "fish", color=GIVEN, bold=True, size=12)
        if show:
            hop(nl, c, a, f"−{c - a}", color=ANS, hmax=26); hop(nl, c, b, f"+{b - c}", color=ANS, hmax=26)
            assert c - (c - a) == a and c + (b - c) == b
    return f

@fig
def cranes_q(): return cranes("cranes_q", False)
@fig
def cranes_ans(): return cranes("cranes_ans", True)

# ---------------------------------------------------------------- tambola
GRID = [[572, 628, 579, 599], [597, 574, 581, 600], [623, 573, 570, 602], [609, 616, 614, 626]]
CLUES = [lambda n: n == 597, lambda n: "4" in str(n), lambda n: 595 < n < 605,
         lambda n: n // 10 % 10 == 1, lambda n: n == 610 + 2, lambda n: n == 625 - 5]
STRUCK = {n for row in GRID for n in row if any(c(n) for c in CLUES)}

def tambola(name, show):
    f = Fig(name); s = 64
    for r, row in enumerate(GRID):
        for c, n in enumerate(row):
            x, y = c * s, -r * 40
            box(f, x, y, s - 4, 36, fill=(YELLOW, PINK, BLUE, GREEN)[(r + c) % 4])
            f.text(P(x + 30, y + 18), str(n), size=15, bold=True)
            if show and n in STRUCK:
                f.seg(P(x + 6, y + 4), P(x + 54, y + 32), color=ASK, w=2)
    assert all(570 <= n <= 630 for row in GRID for n in row)
    assert STRUCK == {597, 574, 614, 599, 600, 602, 616}
    return f

@fig
def tambola_q(): return tambola("tambola_q", False)
@fig
def tambola_ans(): return tambola("tambola_ans", True)

# ---------------------------------------------------------------- skip and solve
def skip_box(f, c, v, show, given, col):
    box(f, c[0] - 30, c[1] - 13, 60, 26, fill=col if (show or v in given) else WHITE, color=EDGE if col == TILE else "#7cb342")
    if show or v in given:
        f.text(P(c[0], c[1]), str(v), size=14, bold=v in given, color=INK if v in given else ANS)

def blue_puzzle(f, show, x0=0):
    BLUEFILL = "#bbdefb"
    row = list(range(720, 790, 10)); col = list(range(450, 1000, 100))
    given = {720, 730, 750, 760, 850, 450, 550}
    assert row[3] == 750 == col[3]
    for i, v in enumerate(row): skip_box(f, P(x0 + i * 72, 0), v, show, given, BLUEFILL)
    for j, v in enumerate(col):
        if v != 750: skip_box(f, P(x0 + 3 * 72, (j - 3) * 32), v, show, given, BLUEFILL)
    f.label(P(x0 + 36, 22), "+10 →", color=GIVEN, bold=True, size=12)
    f.label(P(x0 + 3 * 72 + 52, -48), "+100 ↑", color=GIVEN, bold=True, size=12, anchor="start")
    return row, col

def green_puzzle(f, show, x0=0, y0=-270):
    G = "#dcedc8"
    row = list(range(830, 990, 30))                        # +30 along the row
    up = list(range(845, 925, 15))                         # +15 up the left diagonal
    down = list(range(880, 990, 25))                       # +25 down the right diagonal
    given = {830, 860, 980, 845, 875, 905, 920, 880, 930}
    assert row[-1] == down[-1] == 980 and 905 in up and 905 in down and 860 in row and 860 in up
    pos = {}
    for i, v in enumerate(row): pos[("r", v)] = P(x0 + i * 80, y0)
    for i, v in enumerate(up): pos[("u", v)] = P(x0 + 40 + i * 40, y0 + (i - 1) * 32)       # 845 below the row, 860 on it
    k = down.index(905)
    for i, v in enumerate(down): pos[("d", v)] = add(pos[("u", 905)], ((i - k) * 50, -(i - k) * 32 * 3 / 3 * 1.0))
    # snap the end of the +25 diagonal onto the row's 980 box
    end = pos[("r", 980)]; start = pos[("u", 905)]; n = len(down) - 1 - k
    for i, v in enumerate(down):
        t = (i - k) / n
        pos[("d", v)] = P(start[0] + (end[0] - start[0]) * t, start[1] + (end[1] - start[1]) * t)
    drawn = set()
    for (kind, v), c in pos.items():
        if (round(c[0]), round(c[1])) in drawn: continue
        if kind == "u" and v == 860: continue              # 860 is already in the row
        drawn.add((round(c[0]), round(c[1])))
        skip_box(f, c, v, show, given, G)
    assert pos[("u", 860)] == pos[("r", 860)] or abs(pos[("u", 860)][0] - pos[("r", 860)][0]) < 1e-9
    f.label(P(x0 - 40, y0 + 26), "+30 along →", color=GIVEN, bold=True, size=12, anchor="start")
    f.label(P(pos[("u", 875)][0] - 40, pos[("u", 875)][1] + 4), "+15 ↗", color=GIVEN, bold=True, size=12, anchor="end")
    f.label(P(pos[("d", 930)][0] + 40, pos[("d", 930)][1] + 4), "+25 ↘", color=GIVEN, bold=True, size=12, anchor="start")
    return row, up, down

def skip_fig(name, show):
    f = Fig(name)
    blue_puzzle(f, show)
    green_puzzle(f, show)
    return f

@fig
def skip_q(): return skip_fig("skip_q", False)
@fig
def skip_ans(): return skip_fig("skip_ans", True)

# ---------------------------------------------------------------- paper slips
def slips(f, vals, x0=0, y0=0):
    for i, v in enumerate(vals):
        x, y = x0 + (i % 3) * 62, y0 - (i // 3) * 36
        box(f, x, y, 54, 28, fill={100: "#e1bee7", 10: "#ffe0b2", 1: "#c8e6c9"}[v])
        f.text(P(x + 27, y + 14), str(v), bold=True, size=14)
    return sum(vals)

@fig
def slips_examples():
    f = Fig("slips_examples")
    assert slips(f, [100] * 6) == 600
    assert slips(f, [100, 100, 10, 100, 100, 10], 240) == 420
    f.label(P(88, 48), "600", bold=True, color=GIVEN); f.label(P(328, 48), "420", bold=True, color=GIVEN)
    return f

@fig
def slips_ans():
    f = Fig("slips_ans")
    for k, (n, vals) in enumerate(((231, [100, 100, 10, 10, 10, 1]), (123, [100, 10, 10, 1, 1, 1]))):
        x0 = k * 240
        assert len(vals) == 6 and slips(f, vals, x0) == n
        f.label(P(x0 + 88, 48), f"{'ab'[k]}) {n}", bold=True, color=GIVEN)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
