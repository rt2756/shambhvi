"""Figures for class 4 maths Ch 10, Elephants, Tigers and Leopards. Every number in a picture is checked
by the script:
- the addition chart is built as row + column, and the number of 9s (and of every other number) is
  counted from it; the red and blue windows' sums are computed from the chart;
- the NIM game is solved by working back from the target: a total is "safe" if the other player cannot
  avoid handing you a win from it;
- column sums (two or more numbers, with regrouping) are worked digit by digit and asserted;
- bar pictures assert that the parts add up to the whole;
- the 3 x 3 odd-difference puzzle is solved by trying all 362 880 ways to place 1-9, and the script
  asserts that the even-difference version has no answer."""
import os, sys
from itertools import permutations
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, NL, WHITE, YELLOW, BLUE, GREEN, PINK, ORANGE
from class4_math_4 import seq, token
from class4_math_7 import column

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

# ---------------------------------------------------------------- NIM: add 1 or 2, first to the target wins
def safe_totals(target):
    """Totals you want to reach (say) — from them, whatever the other player adds, you can reach the next one."""
    win = {target: True}                     # win[t]: the player who just reached t is winning
    for t in range(target - 1, -1, -1):
        # reaching t is good if every move the other player makes (t+1 or t+2) leads to a total that is bad for them
        win[t] = all(not win[u] for u in (t + 1, t + 2) if u <= target)
    return sorted(t for t in range(1, target + 1) if win[t])
assert safe_totals(10) == [1, 4, 7, 10]
assert safe_totals(11) == [2, 5, 8, 11] and safe_totals(12) == [3, 6, 9, 12]

@fig
def nim_10():
    f = Fig("nim_10"); nl = NL(f, 0, 10, 560)
    for v in range(0, 11): nl.tick(v, str(v), True)
    safe = safe_totals(10)
    for v in safe: nl.mark(v, "say " + str(v), color=ANS)
    for a, b in zip([0] + safe, safe):
        if b - a == 3: nl.hop(a, b, "3", color=HELP)
    return f

# ---------------------------------------------------------------- the addition chart
N = 13
CHART = [[r + c for c in range(N)] for r in range(N)]
NINES = [(r, c) for r in range(N) for c in range(N) if CHART[r][c] == 9]
assert len(NINES) == 10
COUNT = {n: sum(row.count(n) for row in CHART) for n in range(25)}
assert all(COUNT[n] == (n + 1 if n <= 12 else 25 - n) for n in range(25))
RED = [(5, 5), (5, 6), (6, 5), (6, 6)]                # rows 5-6, columns 5-6
BLUE_W = [(r, c) for r in range(0, 3) for c in range(7, 10)]
v = lambda rc: CHART[rc[0]][rc[1]]
assert [v(p) for p in RED] == [10, 11, 11, 12]
assert v(RED[0]) + v(RED[3]) == v(RED[1]) + v(RED[2]) == 22
assert [v(p) for p in BLUE_W] == [7, 8, 9, 8, 9, 10, 9, 10, 11]
# no row or column is all even or all odd: neighbours in a row differ by 1
assert all(len({x % 2 for x in row}) == 2 for row in CHART)

def chart(name, nines=False):
    f = Fig(name); S = 34
    def cell(r, c, s, fill, bold=False, color=INK):
        x, y = c * S, -r * S
        box(f, x, y, S, S, fill=fill)
        f.text(P(x + S / 2, y + S / 2), s, size=13, bold=bold, color=color)
    cell(0, 0, "+", "#d1c4e9", True)
    for k in range(N):
        cell(0, k + 1, str(k), "#90caf9", True); cell(k + 1, 0, str(k), "#f48fb1", True)
    for r in range(N):
        for c in range(N):
            hit = nines and CHART[r][c] == 9
            cell(r + 1, c + 1, str(CHART[r][c]), "#fff59d" if hit else WHITE, hit)
    if not nines:
        def frame(cells, color):
            rs = [p[0] for p in cells]; cs = [p[1] for p in cells]
            x0, x1 = (min(cs) + 1) * S, (max(cs) + 2) * S
            y1, y0 = -(min(rs) + 1) * S + S, -(max(rs) + 1) * S
            for p1, p2 in ((P(x0, y0), P(x1, y0)), (P(x1, y0), P(x1, y1)), (P(x1, y1), P(x0, y1)), (P(x0, y1), P(x0, y0))):
                f.seg(p1, p2, color=color, w=3.2)
        frame(RED, "#d32f2f"); frame(BLUE_W, "#1565c0")
    return f

@fig
def add_chart(): return chart("add_chart")
@fig
def add_chart_nines(): return chart("add_chart_nines", True)

# ---------------------------------------------------------------- number patterns
PATTERNS = {"trees": (2540, 50, 6, {2540, 2590}, "#c8e6c9"),
            "stones": (354, 1000, 7, {354, 1354}, "#ffe0b2"),
            "hops": (7645, 25, 8, {7645, 7670, 7745}, "#e1bee7")}
assert 7645 + 4 * 25 == 7745
for _k, (_s, _st, _n, _sh, _col) in PATTERNS.items():
    for _a in (False, True):
        FIGS.append((lambda k, s, st, n, sh, col, a: (lambda: seq(f"seq_{k}{'_ans' if a else ''}", s, st, n, sh, col, a)))(_k, _s, _st, _n, _sh, _col, _a))

# ---------------------------------------------------------------- column sums with any number of rows
def column_many(name, nums):
    f = Fig(name)
    res = sum(nums)
    w = len(str(res))
    D = [[n // 10 ** k % 10 for k in range(w)] for n in nums]
    out, carries, carry = [], {}, 0
    for i in range(w):
        s = sum(d[i] for d in D) + carry
        out.append(s % 10); carry = s // 10
        if carry and i + 1 < w: carries[i + 1] = str(carry)
    assert carry == 0 and sum(d * 10 ** i for i, d in enumerate(out)) == res
    S = 44
    col = lambda i: (w - 1 - i) * S
    for j, nm in enumerate(["Th", "H", "T", "O"][4 - w:]):
        box(f, j * S, 0, S, 30, fill=["#c5e1a5", "#ffcc80", "#bbdefb", "#f8bbd0"][4 - w + j])
        f.text(P(j * S + S / 2, 15), nm, bold=True, size=15)
    for i, m in carries.items(): f.text(P(col(i) + S / 2, -14), m, size=13, bold=True, color=ASK)
    for r, n in enumerate(nums):
        y = -40 - r * 40
        for i in range(len(str(n))): f.text(P(col(i) + S / 2, y), str(D[r][i]), size=20, bold=True)
        if r: f.text(P(-18, y), "+", size=22, bold=True)
    yl = -40 - len(nums) * 40 + 20
    f.seg(P(-30, yl), P(w * S, yl), w=2.2)
    for i in range(w): f.text(P(col(i) + S / 2, yl - 22), str(out[i]), size=20, bold=True, color=ANS)
    return f

COLS = [("col_6049_3054", 6049, 3054, "+"), ("col_5719_3965", 5719, 3965, "-"), ("col_8820_749", 8820, 749, "-"),
        ("col_3695_4208", 3695, 4208, "+"), ("col_2507_6847", 2507, 6847, "+"), ("col_6352_3521", 6352, 3521, "-"),
        ("col_8803_5726", 8803, 5726, "-"), ("col_5000_4124", 5000, 4124, "-")]
for _c in COLS:
    FIGS.append((lambda c: (lambda: column(*c)))(_c))
@fig
def col_leopards(): return column_many("col_leopards", [1355, 1131, 1817])

# ---------------------------------------------------------------- tokens for 6049 + 3054
def pile(f, x, y, vals, per_row=9):
    t = 0
    for k, val in enumerate(vals):
        r, c = divmod(k, per_row)
        t += token(f, x + c * 50, y - r * 28, val)
    return t

@fig
def tokens_elephants():
    f = Fig("tokens_elephants")
    a = pile(f, 0, 0, [1000] * 6 + [10] * 4 + [1] * 9, per_row=19)
    b = pile(f, 0, -50, [1000] * 3 + [10] * 5 + [1] * 4, per_row=19)
    assert (a, b) == (6049, 3054)
    f.label(P(-12, 11), "6049", anchor="end", bold=True); f.label(P(-12, -39), "3054", anchor="end", bold=True)
    th, h, t, o = 6 + 3, 0, 4 + 5, 9 + 4
    assert 1000 * th + 100 * h + 10 * t + o == 6049 + 3054
    t, o = t + o // 10, o % 10
    h, t = h + t // 10, t % 10
    assert (th, h, t, o) == (9, 1, 0, 3)
    f.label(P(0, -90), "together: 9 Th + 9 T + 13 O", anchor="start", bold=True, size=14)
    f.label(P(0, -114), "13 ones = 1 ten + 3 ones → 10 tens = 1 hundred → 9 Th + 1 H + 0 T + 3 O = 9103", anchor="start", bold=True, size=14, color=ANS)
    return f

# ---------------------------------------------------------------- bar pictures ("more than", "less than")
def bars(name, rows, unit=0.06):
    """rows: list of (label, [(part label, value, fill)]); each bar is drawn to scale; returns totals."""
    f = Fig(name); totals = []
    for i, (lab, parts) in enumerate(rows):
        y = -i * 56; x = 0
        f.label(P(-10, y + 16), lab, anchor="end", bold=True, size=14)
        for plab, val, fill in parts:
            w = val * unit
            box(f, x, y, w, 32, fill=fill)
            f.text(P(x + w / 2, y + 16), plab, bold=True, size=13)
            x += w
        totals.append((lab, sum(p[1] for p in parts), x))
    return f, totals

@fig
def bar_meghalaya():
    f, t = bars("bar_meghalaya", [("Assam", [("5719", 5719, "#c5e1a5")]),
                                   ("Meghalaya", [("?", 1754, "#fff59d"), ("3965 more in Assam", 3965, "#eeeeee")])])
    assert t[0][1] == t[1][1] == 5719
    return f

@fig
def bar_leopards():
    f, t = bars("bar_leopards", [("2022", [("8820", 8820, "#ffcc80")]),
                                  ("2018", [("?", 8071, "#fff59d"), ("+749", 749, "#eeeeee")])], unit=0.05)
    assert t[0][1] == t[1][1] == 8820
    return f

@fig
def bar_tigers():
    f, t = bars("bar_tigers", [("Maharashtra", [("444", 444, "#ffe0b2")]),
                                ("Madhya Pradesh", [("444", 444, "#ffe0b2"), ("341 more", 341, "#c5e1a5")]),
                                ("Uttarakhand", [("444", 444, "#ffe0b2"), ("116 more", 116, "#c5e1a5")])], unit=0.5)
    assert [x[1] for x in t] == [444, 785, 560] and 785 + 560 == 1345 and 444 + 785 + 560 == 1789
    return f

# vehicles: jeeps -> buses (+253) -> tractors (-5247) -> taxis (+1579)
VEH = [("Jeeps", 6304)]
for _name, _d in (("Buses", 253), ("Tractors", -5247), ("Taxis", 1579)):
    VEH.append((_name, VEH[-1][1] + _d))
assert VEH == [("Jeeps", 6304), ("Buses", 6557), ("Tractors", 1310), ("Taxis", 2889)]

def vehicles(name, answers):
    f = Fig(name); W = 150
    for i, (nm, n) in enumerate(VEH):
        box(f, i * W, 0, W, 34, fill="#ffe082")
        f.text(P(i * W + W / 2, 17), f"{nm}: {n}" if (answers or i == 0) else nm, bold=True, size=14,
               color=INK if i == 0 or not answers else ANS)
    for i, d in ((0, "+253"), (1, "−5247"), (2, "+1579")):
        up = i == 1
        c = P((i + 1) * W, 34 if up else 0)
        f.carc(c, W / 2 - 10, 0 if up else 180, 180 if up else 360, color=GIVEN, w=2)
        f.label(P((i + 1) * W, (34 + W / 2 + 4) if up else -(W / 2 + 4)), d, bold=True, color=GIVEN, size=15)
    return f

@fig
def vehicles_q(): return vehicles("vehicles_q", False)
@fig
def vehicles_ans(): return vehicles("vehicles_ans", True)

# ---------------------------------------------------------------- 3 x 3 grid: neighbours differ by an odd number
CELLS = [(r, c) for r in range(3) for c in range(3)]
NEIGH = [(a, b) for a in CELLS for b in CELLS if a < b and abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1]
assert len(NEIGH) == 12
def fillings(odd):
    out = []
    for p in permutations(range(1, 10)):
        g = dict(zip(CELLS, p))
        if all(((g[a] - g[b]) % 2 == 1) == odd for a, b in NEIGH): out.append(p)
    return out
ODD = fillings(True)
assert len(ODD) == 5 * 4 * 3 * 2 * 1 * 4 * 3 * 2 * 1 == 2880          # odds on the 5 "corner+centre" cells, evens on the 4 edge cells
assert all(all(g % 2 == 1 for (r, c), g in zip(CELLS, p) if (r + c) % 2 == 0) for p in ODD)
assert fillings(False) == []
EXAMPLE = (1, 2, 3, 4, 5, 6, 7, 8, 9)
assert EXAMPLE in ODD

def grid9(name, vals=None):
    f = Fig(name); S, G = 52, 30
    ctr = lambda rc: P(rc[1] * (S + G) + S / 2, -rc[0] * (S + G) + S / 2)
    for a, b in NEIGH: f.seg(ctr(a), ctr(b), color="#1565c0", w=1.6)
    for k, (r, c) in enumerate(CELLS):
        x, y = c * (S + G), -r * (S + G)
        odd_cell = (r + c) % 2 == 0
        box(f, x, y, S, S, fill=(YELLOW if odd_cell else BLUE) if vals else WHITE, color="#1565c0")
        if vals: f.text(P(x + S / 2, y + S / 2), str(vals[k]), bold=True, size=20)
    return f

@fig
def grid9_q(): return grid9("grid9_q")
@fig
def grid9_ans(): return grid9("grid9_ans", EXAMPLE)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
