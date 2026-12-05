"""Figures for class 4 maths Ch 7, The Cleanest Village. Every number in a picture is checked by the
script:
- column sums are worked digit by digit (regrouping ten ones into a ten, borrowing a ten as ten ones),
  and the answer is asserted to equal a + b or a - b;
- token and block pictures add up what they draw;
- the magic-triangle answers are found by trying every way to place 1-6, and the script asserts which
  side sums are possible (9, 10, 11, 12 and not 13);
- the train table is worked station by station;
- the Number Pair Hunt checks every pair of neighbours and asserts each answer is the only one;
- the missing-digit puzzles try every digit and assert which puzzles have one answer and which many."""
import os, sys
from itertools import permutations, product
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, blocks, NL, YELLOW, BLUE, WHITE, ORANGE, GREEN, PINK
from class4_math_4 import token, TOKEN

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

# ---------------------------------------------------------------- column sums
def digits(n, w):
    return [n // 10 ** k % 10 for k in range(w)]          # ones first

def column(name, a, b, op):
    """Draw a + b or a - b in a place-value table, with regrouping marks, and check the answer."""
    f = Fig(name)
    res = a + b if op == "+" else a - b
    assert res >= 0
    w = max(len(str(a)), len(str(b)), len(str(res)))
    A, B = digits(a, w), digits(b, w)
    out, marks = [], {}
    if op == "+":
        carry = 0
        for i in range(w):
            s = A[i] + B[i] + carry
            out.append(s % 10)
            carry = s // 10
            if carry and i + 1 < w: marks[i + 1] = "1"
        assert carry == 0
    else:
        top = A[:]
        for i in range(w):
            if top[i] < B[i]:
                top[i] += 10; top[i + 1] -= 1
            out.append(top[i] - B[i])
        marks = {i: str(top[i]) for i in range(w) if top[i] != A[i]}
    got = sum(d * 10 ** i for i, d in enumerate(out))
    assert got == res, (name, got, res)
    names = ["O", "T", "H", "Th"][:w][::-1]
    S = 44
    col = lambda i: (w - 1 - i) * S                        # x of place i (ones = rightmost)
    for j, nm in enumerate(names):
        box(f, j * S, 0, S, 30, fill=["#c5e1a5", "#ffcc80", "#bbdefb", "#f8bbd0"][4 - w + j])
        f.text(P(j * S + S / 2, 15), nm, bold=True, size=15)
    rows = [("", A), (op, B)]
    for r, (sign, D) in enumerate(rows):
        y = -40 - r * 40
        for i in range(w):
            n = a if r == 0 else b
            if i < len(str(n)): f.text(P(col(i) + S / 2, y), str(D[i]), size=20, bold=True)
            if r == 0 and op == "-" and i in marks:
                f.seg(P(col(i) + S / 2 - 9, y - 9), P(col(i) + S / 2 + 9, y + 9), color=ASK, w=1.8)
        if sign: f.text(P(-18, y), "−" if sign == "-" else "+", size=22, bold=True)
    for i, m in marks.items():
        f.text(P(col(i) + S / 2, -14 if op == "+" else -14), m, size=13 if op == "+" else 14, bold=True, color=ASK)
    f.seg(P(-30, -100), P(w * S, -100), w=2.2)
    for i in range(len(str(res))):
        f.text(P(col(i) + S / 2, -122), str(out[i]), size=20, bold=True, color=ANS)
    return f

COLS = [("col_24_28", 24, 28, "+"), ("col_438_476", 438, 476, "+"), ("col_38_16", 38, 16, "+"),
        ("col_185_125", 185, 125, "+"), ("col_83_46", 83, 46, "-"), ("col_438_215", 438, 215, "-"),
        ("col_310_179", 310, 179, "-"), ("col_452_89", 452, 89, "+"), ("col_641_273", 641, 273, "-"),
        ("col_900_328", 900, 328, "-")]
for _c in COLS:
    FIGS.append((lambda c: (lambda: column(*c)))(_c))

# ---------------------------------------------------------------- tokens: 24 + 28
def pile(f, x, y, vals, per_row=6):
    total = 0
    for k, v in enumerate(vals):
        r, c = divmod(k, per_row)
        total += token(f, x + c * 50, y - r * 28, v)
    return total

@fig
def tokens_24_28():
    f = Fig("tokens_24_28")
    a = pile(f, 0, 0, [10, 10] + [1] * 4); f.label(P(-12, 11), "24", anchor="end", bold=True)
    b = pile(f, 0, -70, [10, 10] + [1] * 8, per_row=10); f.label(P(-12, -59), "28", anchor="end", bold=True)
    assert (a, b) == (24, 28)
    # put together: 4 tens and 12 ones; ring 10 ones
    y = -150
    t = pile(f, 0, y, [10] * 4 + [1] * 12, per_row=16)
    x0 = 4 * 50 - 4
    f.poly([P(x0, y - 4), P(x0 + 10 * 50 - 2, y - 4), P(x0 + 10 * 50 - 2, y + 26), P(x0, y + 26)], fill="none", color=ASK)
    assert t == 52
    f.label(P(x0 + 250, y + 40), "10 ones = 1 ten", color=ASK, bold=True, size=13)
    f.label(P(0, y - 40), "4 tens + 12 ones = 5 tens + 2 ones = 52", anchor="start", bold=True, color=ANS)
    return f

@fig
def blocks_438_476():
    f = Fig("blocks_438_476")
    f.label(P(-10, 30), "438", anchor="end", bold=True); r1 = blocks(f, 438, 0, 0)
    f.label(P(-10, -70), "476", anchor="end", bold=True); r2 = blocks(f, 476, 0, -100, fill=BLUE)
    f.label(P(0, -130), "8 H + 10 T + 14 O = 9 H + 1 T + 4 O = 914", anchor="start", bold=True, color=ANS)
    assert 8 * 100 + 10 * 10 + 14 == 9 * 100 + 1 * 10 + 4 == 438 + 476
    return f

@fig
def tokens_310():
    """310 - 179: 310 has no ones and only 1 ten, so we break a ten and then a hundred."""
    f = Fig("tokens_310")
    stages = [("310", [100, 100, 100, 10]),
              ("break 1 ten into 10 ones", [100, 100, 100] + [1] * 10),
              ("break 1 hundred into 10 tens", [100, 100] + [10] * 10 + [1] * 10)]
    y = 0
    for cap, vals in stages:
        t = pile(f, 0, y, vals, per_row=11)
        assert t == 310, (cap, t)
        f.label(P(0, y + 40), cap, anchor="start", bold=True, size=14, color=GIVEN)
        y -= ((len(vals) - 1) // 11 + 1) * 28 + 60
    # take away 1 hundred, 7 tens, 9 ones from the last pile
    left = 310 - 179
    assert left == 131 and (2 - 1, 10 - 7, 10 - 9) == (1, 3, 1)
    f.label(P(0, y + 40), "take away 1 hundred, 7 tens and 9 ones: 1 H + 3 T + 1 O = 131 are left", anchor="start", bold=True, size=14, color=ANS)
    return f

# ---------------------------------------------------------------- change on a number line
@fig
def nl_change():
    f = Fig("nl_change"); nl = NL(f, 110, 150, 600)
    for v in range(110, 151): nl.tick(v, str(v) if v % 10 == 0 else None, v % 10 == 0)
    nl.mark(113, color=GIVEN)
    for v1, v2, lab in ((113, 120, "+7"), (120, 150, "+30")):
        nl.hop(v1, v2, lab, color=ANS)
    assert (120 - 113) + (150 - 120) == 150 - 113 == 37
    return f

# ---------------------------------------------------------------- magic triangle
CORNERS = [P(0, 0), P(240, 0), P(120, 208)]
def tri_spots():
    c = CORNERS
    mids = [mul(add(c[0], c[1]), 0.5), mul(add(c[1], c[2]), 0.5), mul(add(c[2], c[0]), 0.5)]
    return c, mids

def tri_solutions(S):
    """All ways to put 1-6 at the 3 corners and 3 middles (corners chosen smallest-first, to skip
    turned and flipped copies) so that each side adds to S."""
    sols = []
    for p in permutations(range(1, 7)):
        a, b, c, ab, bc, ca = p
        if a < b < c and a + ab + b == b + bc + c == c + ca + a == S:
            sols.append(p)
    return sols
SUMS = {S: tri_solutions(S) for S in range(6, 16)}
assert sorted(S for S, v in SUMS.items() if v) == [9, 10, 11, 12]
assert all(len(SUMS[S]) == 1 for S in (9, 10, 11, 12)) and SUMS[13] == []

def triangle(name, S=None):
    f = Fig(name)
    c, m = tri_spots()
    f.poly(c, fill="#fff8e1")
    vals = SUMS[S][0] if S else None
    for k, p in enumerate(c + m):
        f.poly([along(p, t * 18, 18) for t in range(20)],
               fill=WHITE if not S else (YELLOW if k < 3 else BLUE))
        if vals: f.text(p, str(vals[k]), bold=True, size=18)
    if S: f.label(P(120, -36), f"each side adds to {S}", bold=True, color=ANS, size=14)
    return f

@fig
def triangle_q(): return triangle("triangle_q")
for _S in (9, 10, 11, 12):
    FIGS.append((lambda S: (lambda: triangle(f"triangle_{S}", S)))(_S))

# ---------------------------------------------------------------- the train
STATIONS = [("New Delhi", 894, 0), ("Ghaziabad", 158, 23), ("Dadri", 67, 75), ("Aligarh", 0, None)]
ON = []
_n = 0
for _st, _on, _off in STATIONS[:-1]:
    _n = _n + _on - _off; ON.append(_n)
ALIGHT_ALIGARH = ON[-1]                  # the train ends at Aligarh, so everyone gets off
assert ON == [894, 1029, 1021] and ALIGHT_ALIGARH == 1021
assert sum(s[1] for s in STATIONS) == 1119

def train(name, answers):
    f = Fig(name); X = 200
    f.seg(P(0, 0), P(3 * X, 0), w=4, color="#6d4c41")
    for i, (st, on, off) in enumerate(STATIONS):
        x = i * X
        box(f, x - 52, 14, 104, 28, fill="#fff59d")
        f.text(P(x, 28), st, bold=True, size=14)
        f.dot(P(x, 0))
        lines = []
        if on: lines.append(f"got on: {on}")
        if off is not None and i: lines.append(f"got off: {off}")
        if i == 3: lines.append(f"got off: {ALIGHT_ALIGARH}" if answers else "got off: ?")
        for k, s in enumerate(lines):
            f.text(P(x, -22 - 20 * k), s, size=13, color=ASK if (answers and i == 3) else INK, bold=(answers and i == 3))
        if answers and i < 3:
            f.label(P(x + X / 2, 58), f"on board: {ON[i]}", color=ANS, bold=True, size=13)
    return f

@fig
def train_q(): return train("train_q", False)
@fig
def train_ans(): return train("train_ans", True)

# ---------------------------------------------------------------- Number Pair Hunt
GRID = [[35, 100, 179, 68], [111, 185, 143, 54], [300, 48, 225, 190], [54, 321, 63, 167]]
PAIRS = []
for _r in range(4):
    for _c in range(4):
        if _c < 3: PAIRS.append(((_r, _c), (_r, _c + 1)))
        if _r < 3: PAIRS.append(((_r, _c), (_r + 1, _c)))
assert len(PAIRS) == 24
def val(p): return GRID[p[0]][p[1]]
def only(key, best):
    hits = [pq for pq in PAIRS if key(pq) == best(key(x) for x in PAIRS)]
    assert len(hits) == 1, hits
    return hits[0]
SUM = lambda pq: val(pq[0]) + val(pq[1])
DIF = lambda pq: abs(val(pq[0]) - val(pq[1]))
HUNT = {"1": only(SUM, max), "2": only(SUM, min), "3": only(DIF, max), "4": only(DIF, min)}
assert {k: sorted((val(a), val(b))) for k, (a, b) in HUNT.items()} == {"1": [190, 225], "2": [54, 68], "3": [48, 321], "4": [54, 68]}

def hunt(name, answers):
    f = Fig(name); S, G = 70, 30
    def ctr(p): return P(p[1] * (S + G) + S / 2, -p[0] * (S + G) + S / 2 - 10)
    for a, b in PAIRS: f.seg(ctr(a), ctr(b), color="#8d6e63", w=2)
    for r in range(4):
        for c in range(4):
            x, y = c * (S + G), -r * (S + G)
            box(f, x, y - 10 + 12, S, S - 24, fill=ORANGE)
            f.text(P(x + S / 2, y + S / 2 - 10), str(GRID[r][c]), bold=True, size=16)
    if answers:
        cols = {"1": "#2e7d32", "2": "#1565c0", "3": "#c62828"}
        for k in ("1", "2", "3"):
            a, b = HUNT[k]
            xs = [q[1] * (S + G) for q in (a, b)]; ys = [-q[0] * (S + G) for q in (a, b)]
            x0, x1 = min(xs) - 6, max(xs) + S + 6
            y0, y1 = min(ys) + 2 - 6, max(ys) + S - 22 + 6
            for p1, p2 in ((P(x0, y0), P(x1, y0)), (P(x1, y0), P(x1, y1)), (P(x1, y1), P(x0, y1)), (P(x0, y1), P(x0, y0))):
                f.seg(p1, p2, color=cols[k], w=3.5)
            f.text(P(x1 + 10, y1 - 4), k, bold=True, size=15, color=cols[k])
        legend = [("1: biggest sum 225 + 190 = 415", cols["1"]), ("2: smallest sum 68 + 54 = 122", cols["2"]),
                  ("3: biggest difference 321 − 48 = 273", cols["3"]), ("4: smallest difference 68 − 54 = 14 (same pair as 2)", cols["2"])]
        for k, (txt, c) in enumerate(legend):
            f.label(P(0, -4 * (S + G) + 20 - 24 * k), txt, anchor="start", size=15, bold=True, color=c)
    return f

@fig
def hunt_q(): return hunt("hunt_q", False)
@fig
def hunt_ans(): return hunt("hunt_ans", True)

# ---------------------------------------------------------------- missing digits
# each puzzle: top, bottom, result as strings, "_" for a missing digit; op "+" or "-"
MISSING = [("_6", "1_", "50", "+"), ("1_", "2_", "38", "+"), ("3_2", "_88", "890", "+"),
           ("7_", "4_", "27", "-"), ("65", "__", "25", "-"), ("47_", "14_", "_27", "-")]
def solve(top, bot, res, op):
    blanks = (top + bot + res).count("_")
    sols = []
    for ds in product(range(10), repeat=blanks):
        it = iter(ds)
        fill = lambda s: "".join(str(next(it)) if ch == "_" else ch for ch in s)
        t, b, r = fill(top), fill(bot), fill(res)
        if t[0] == "0" or b[0] == "0" or r[0] == "0": continue
        if (int(t) + int(b) if op == "+" else int(t) - int(b)) == int(r):
            sols.append((t, b, r))
    return sols
MSOL = [solve(*m) for m in MISSING]
assert [len(s) for s in MSOL] == [1, 9, 1, 7, 1, 7], [len(s) for s in MSOL]
assert MSOL[0] == [("36", "14", "50")] and MSOL[2] == [("302", "588", "890")] and MSOL[4] == [("65", "40", "25")]
assert ("470", "143", "327") in MSOL[5] and all(r == "327" for _, _, r in MSOL[5])

def missing(name, answers):
    f = Fig(name); S = 34
    for i, (top, bot, res, op) in enumerate(MISSING):
        x0, y0 = (i % 3) * 170, -(i // 3) * 170
        t, b, r = MSOL[i][0] if answers else (top, bot, res)
        w = 3
        for row, (orig, shown) in enumerate(((top, t), (bot, b), (res, r))):
            y = y0 - row * (S + 10) - (8 if row == 2 else 0)
            for k, ch in enumerate(orig.rjust(w)):
                if ch == " ": continue
                x = x0 + k * (S + 6)
                blank = ch == "_"
                box(f, x, y, S, S, fill=WHITE if blank else ["#fff59d", "#f8bbd0", "#b3e5fc", "#e1bee7", "#c5e1a5", "#ffcc80"][i])
                d = shown.rjust(w)[k]
                if not blank: f.text(P(x + S / 2, y + S / 2), d, bold=True, size=16)
                elif answers: f.text(P(x + S / 2, y + S / 2), d, bold=True, size=16, color=ANS)
        f.text(P(x0 - 16, y0 - (S + 10) + S / 2), "+" if op == "+" else "−", bold=True, size=20)
        f.seg(P(x0 - 24, y0 - (S + 10) - 4), P(x0 + 3 * (S + 6), y0 - (S + 10) - 4), w=2)
        f.text(P(x0 + 60, y0 + 50), f"({'abcdef'[i]})", bold=True, size=14)
    return f

@fig
def missing_q(): return missing("missing_q", False)
@fig
def missing_ans(): return missing("missing_ans", True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
