"""Figures for class 4 maths Ch 13, The Transport Museum. Every number in a picture is checked by the script:
- the mystery matrix is solved by trying every 1-digit header (the last column header has no clue, so any
  digit works there); the two 2 x 2 product puzzles are solved by trying every whole number up to 100 and
  each has exactly one answer;
- dot arrays assert their counts and the split (5 x 15 = 5 x 10 + 5 x 5, 3 x 14 = 3 x 7 + 3 x 7);
- grid multiplication splits both numbers by place value, and the parts must add up to a x b;
- chunk division takes away groups of the divisor until less than one group is left, and asserts
  quotient x divisor + remainder = the number;
- the sentence hunt grid is searched in every line (across, down, slanting) for a x b = c and a / b = c."""
import os, sys
from itertools import product
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, rod, flat, C, WHITE, YELLOW, BLUE, GREEN, PINK, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def cell(f, x, y, S, s, fill=WHITE, bold=False, color=INK, size=15, H=None):
    H = H or S
    box(f, x, y, S, H, fill=fill)
    if s != "": f.text(P(x + S / 2, y + H / 2), s, bold=bold, color=color, size=size)

# ---------------------------------------------------------------- mystery matrix (rows x columns)
CLUES = {(0, 0): 32, (1, 2): 42, (2, 1): 45, (3, 2): 21}
MSOL = [(r, c) for r in product(range(1, 10), repeat=4) for c in product(range(1, 10), repeat=3)
        if all(r[i] * c[j] == v for (i, j), v in CLUES.items())]
assert len(MSOL) == 4 and all(s[0][1] == 6 and s[0][3] == 3 and s[1][2] == 7 for s in MSOL)
ROWS, COLS = (4, 6, 5, 3), (8, 9, 7, 2)          # one answer; the last column header (2) is our free choice
assert (ROWS, COLS[:3]) in MSOL

def matrix(name, answers):
    f = Fig(name); S = 50
    cell(f, 0, 0, S, "×", "#e0e0e0", True)
    for j in range(4): cell(f, (j + 1) * S, 0, S, str(COLS[j]) if answers else "", YELLOW, True)
    for i in range(4):
        y = -(i + 1) * S
        cell(f, 0, y, S, str(ROWS[i]) if answers else "", YELLOW, True)
        for j in range(4):
            v = ROWS[i] * COLS[j]
            given = (i, j) in CLUES
            if given: assert CLUES[(i, j)] == v
            cell(f, (j + 1) * S, y, S, str(v) if (given or answers) else "", WHITE, given,
                 INK if given else ANS)
    return f

@fig
def matrix_q(): return matrix("matrix_q", False)
@fig
def matrix_ans(): return matrix("matrix_ans", True)

SMALL = [(56, 54, 63, 48), (42, 50, 60, 35)]    # row 1, row 2, column 1, column 2 products
def small_sol(t):
    s = [(a, b, c, d) for a, b, c, d in product(range(1, 101), repeat=4)
         if a * b == t[0] and c * d == t[1] and a * c == t[2] and b * d == t[3]]
    assert len(s) == 1
    return s[0]
SSOL = [small_sol(t) for t in SMALL]
assert SSOL == [(7, 8, 9, 6), (6, 7, 10, 5)]

def small(name, answers):
    f = Fig(name); S = 50
    for k, (t, s) in enumerate(zip(SMALL, SSOL)):
        x0 = k * 220
        for i in range(2):
            for j in range(2):
                cell(f, x0 + j * S, -i * S, S, str(s[2 * i + j]) if answers else "", WHITE, True, ANS)
            cell(f, x0 + 2 * S, -i * S, S, str(t[i]), "#ff8a65", True)
            assert s[2 * i] * s[2 * i + 1] == t[i]
        for j in range(2):
            cell(f, x0 + j * S, -2 * S, S, str(t[2 + j]), "#90caf9", True)
            assert s[j] * s[2 + j] == t[2 + j]
        cell(f, x0 + 2 * S, -2 * S, S, "", "#455a64")
    return f

@fig
def small_q(): return small("small_q", False)
@fig
def small_ans(): return small("small_ans", True)

# ---------------------------------------------------------------- tens and hundreds as blocks
@fig
def tens_100():
    f = Fig("tens_100")
    for k in range(10): rod(f, k * (C + 4), 0)
    f.text(P(5 * (C + 4), -16), "10 Tens", bold=True)
    f.text(P(10 * (C + 4) + 30, 3 * C * 10 / 6), "=", size=24, bold=True)
    flat(f, 10 * (C + 4) + 60, 0)
    f.text(P(10 * (C + 4) + 60 + 5 * C, -16), "1 Hundred = 100", bold=True)
    f._track(P(10 * (C + 4) + 60 + 5 * C + 62, -16))
    assert 10 * 10 == 100
    return f

@fig
def tens_14():
    f = Fig("tens_14")
    total = flat(f, 0, 0)
    for k in range(4): total += rod(f, 10 * C + 16 + k * (C + 6), 0)
    assert total == 14 * 10 == 140
    f.text(P(5 * C, -16), "10 Tens = 100", bold=True)
    f._track(P(5 * C - 52, -16))
    f.text(P(10 * C + 16 + 2 * (C + 6), -16), "4 Tens = 40", bold=True, anchor="start")
    f.label(P(0, -46), "14 × 10 = 14 Tens = 100 + 40 = 140", anchor="start", bold=True)
    return f

@fig
def hundreds_20():
    f = Fig("hundreds_20"); W, H = 46, 20
    for col in range(2):
        x = col * 150
        for k in range(10): cell(f, x, -k * (H + 3), W, "100", YELLOW, size=12, H=H)
        f.text(P(x + W + 8, -4.5 * (H + 3) + H / 2), "10 × 100 = 1000", anchor="start", size=12, bold=True)
        f._track(P(x + W + 112, 0))
    assert 2 * 10 * 100 == 20 * 100 == 2000
    f.label(P(0, -10 * (H + 3) - 14), "20 × 100 = 1000 + 1000 = 2000", anchor="start", bold=True)
    return f

# ---------------------------------------------------------------- dot arrays split into parts
def array(name, rows, parts, fill, caption):
    f = Fig(name); D = 18; x = 0; total = 0
    for k, w in enumerate(parts):
        for r in range(rows):
            for c in range(w): f.dot(P(x + c * D, -r * D), color=fill)
        f.text(P(x + (w - 1) * D / 2, 22), str(w), bold=True)
        f.text(P(x + (w - 1) * D / 2, -rows * D - 4), f"{rows} × {w} = {rows * w}", bold=True, size=13)
        total += rows * w
        x += w * D
        if k < len(parts) - 1:
            f.seg(P(x - D / 2 + 1, 12), P(x - D / 2 + 1, -rows * D + 8), color=ASK, dash="5 4")
            x += 8
    assert total == rows * sum(parts)
    f.label(P(0, -rows * D - 34), caption, anchor="start", bold=True)
    return f, total

@fig
def pebbles_5x15():
    f, t = array("pebbles_5x15", 5, [10, 5], "#6d4c41", "5 × 15 = 50 + 25 = 75")
    assert t == 75; return f

@fig
def wheels_3x14():
    f, t = array("wheels_3x14", 3, [7, 7], "#37474f", "3 × 14 = 21 + 21 = double 21 = 42")
    assert t == 42; return f

# ---------------------------------------------------------------- grid multiplication
def parts(n):
    s = str(n); out = [int(d) * 10 ** (len(s) - 1 - k) for k, d in enumerate(s)]
    return [p for p in out if p]

def grid(name, a, b):
    """a goes down the side, b along the top, both split by place value."""
    f = Fig(name); A, B = parts(a), parts(b); W, H = 104, 42
    cell(f, 0, 0, 60, "×", "#e0e0e0", True, H=H)
    for j, q in enumerate(B): cell(f, 60 + j * W, 0, W, str(q), "#90caf9", True, H=H)
    rowsum = []
    for i, p in enumerate(A):
        y = -(i + 1) * H
        cell(f, 0, y, 60, str(p), "#f48fb1", True, H=H)
        for j, q in enumerate(B): cell(f, 60 + j * W, y, W, f"{p} × {q} = {p * q}", WHITE, size=13, H=H)
        rowsum.append(sum(p * q for q in B))
        f.text(P(60 + len(B) * W + 12, y + H / 2), f"→ {rowsum[-1]}", anchor="start", bold=True, color=GIVEN)
        f._track(P(60 + len(B) * W + 80, y))
    total = sum(rowsum)
    assert total == a * b and sum(A) == a and sum(B) == b
    f.label(P(0, -(len(A) + 1) * H - 18), f"{a} × {b} = {' + '.join(map(str, rowsum))} = {total}",
            anchor="start", bold=True, color=ANS)
    return f

GRIDS = [(15, 14), (64, 152), (35, 76), (267, 38)]
for _a, _b in GRIDS:
    fig((lambda a, b: lambda: grid(f"grid_{a}x{b}", a, b))(_a, _b))

# ---------------------------------------------------------------- chunk division
def chunks(n, d, steps):
    """Take away steps[k] groups of d each time; return the rows and check what is left is less than d."""
    left, rows = n, []
    for g in steps:
        assert g * d <= left
        rows.append((g, g * d, left - g * d)); left -= g * d
    assert left < d
    q = sum(steps)
    assert q * d + left == n
    return rows, q, left

def chunk(name, n, d, steps, what=("groups", "used", "left")):
    f = Fig(name); rows, q, r = chunks(n, d, steps); W, H = 150, 34
    heads = [f"{what[0]} of {d}", what[1], f"{what[2]} (of {n})"]
    for j, s in enumerate(heads): cell(f, j * W, 0, W, s, "#d1c4e9", True, size=12, H=H)
    for i, (g, used, left) in enumerate(rows):
        y = -(i + 1) * H
        for j, s in enumerate([str(g), f"{g} × {d} = {used}", str(left)]):
            cell(f, j * W, y, W, s, WHITE, size=13, H=H)
    y = -(len(rows) + 1) * H
    cell(f, 0, y, W, f"total {q}", YELLOW, True, size=13, H=H)
    f.label(P(0, y - 22), f"{n} ÷ {d} = {q}" + (f", remainder {r}" if r else ", no remainder"),
            anchor="start", bold=True, color=ANS)
    return f

CHUNKS = {"chunk_324_14": (324, 14, [10, 10, 1, 2], ("coaches", "children seated", "children left")),
          "chunk_960_64": (960, 64, [10, 5], ("boats", "people seated", "people left")),
          "chunk_774_18": (774, 18, [40, 3], ("groups", "used", "left")),
          "chunk_658_32": (658, 32, [20], ("groups", "used", "left"))}
assert chunks(324, 14, [10, 10, 1, 2])[1:] == (23, 2)
assert chunks(960, 64, [10, 5])[1:] == (15, 0)
for _n, _args in CHUNKS.items():
    fig((lambda n, a: lambda: chunk(n, *a))(_n, _args))

# ---------------------------------------------------------------- the sentence hunt
HUNT = [[134, 52, 30, 31, 931, 10, 93, 55], [5, 20, 15, 15, 250, 3, 33, 101],
        [22, 1040, 450, 0, 4, 26, 104, 5555], [110, 100, 50, 20, 1000, 60, 16, 99],
        [44, 104, 19, 3, 6, 22, 132, 7], [20, 6, 950, 6, 6000, 30, 200, 693],
        [808, 624, 31, 14, 1200, 8, 16, 24], [35, 9, 525, 5, 105, 62, 3200, 78]]
FOUND = []
for i in range(8):
    for j in range(8):
        for di, dj in ((0, 1), (1, 0), (1, 1), (1, -1)):        # read left to right or top to bottom
            cs = [(i + k * di, j + k * dj) for k in range(3)]
            if not all(0 <= x < 8 and 0 <= y < 8 for x, y in cs): continue
            a, b, c = [HUNT[x][y] for x, y in cs]
            if a * b == c: FOUND.append((f"{a} × {b} = {c}", cs))
            if b and a == b * c: FOUND.append((f"{a} ÷ {b} = {c}", cs))
SENT = sorted(s for s, _ in FOUND)
assert {"250 × 4 = 1000", "50 × 20 = 1000", "525 ÷ 5 = 105"} <= set(SENT)
assert len(FOUND) == 16, SENT

def hunt(name, answers):
    f = Fig(name); W, H = 56, 34
    ctr = lambda rc: P(rc[1] * W + W / 2, -rc[0] * H + H / 2)
    for i in range(8):
        for j in range(8): box(f, j * W, -i * H, W, H, fill="#fff8e1", color="#8d6e43")
    COL = ["#ef9a9a", "#90caf9", "#a5d6a7", "#ffcc80", "#ce93d8", "#80deea", "#f48fb1", "#c5e1a5"]
    if answers:
        for k, (_, cs) in enumerate(FOUND):
            f.seg(ctr(cs[0]), ctr(cs[2]), color=COL[k % len(COL)], w=12)
    for i in range(8):
        for j in range(8): f.text(ctr((i, j)), str(HUNT[i][j]), size=13)
    return f

@fig
def hunt_q(): return hunt("hunt_q", False)
@fig
def hunt_ans(): return hunt("hunt_ans", True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
    print(SENT)
