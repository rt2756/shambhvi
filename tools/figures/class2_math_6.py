"""Figures for class 2 maths Ch 6, Decoration for Festival. Every number in a picture is checked:
- garlands are drawn as rings of exactly 10 flowers plus loose flowers, and the drawn flowers are counted
  and asserted to equal each child's number (Rohan 12, Simran 37, Akash 48, Suwali 53, Javed 43, Zoha 20);
- bead strings (ginladi) and number lines draw every jump from its size, and the landing bead/mark is
  asserted to be start + jumps (or start - jumps);
- tens-and-ones blocks count the rods and cubes they draw (class 3 `blocks`);
- column sums use the class 4 `column` helper, which works out carries / opened tens and asserts the answer;
- the pyramids are solved by the script from the given boxes and every box is checked against the rule
  (each box = the sum of the two boxes under it); the square diagrams are solved the same way, and the second
  one is shown to have many answers."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, blocks, YELLOW, BLUE, WHITE, ORANGE, GREEN, PINK
from class4_math_7 import column

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

FLOWER, NAVY, GOLD = "#fbc02d", "#283593", "#f9a825"

def flower(f, p, col=FLOWER):
    f.poly([along(p, i * 30, 5.5) for i in range(12)], fill=col, color="#e65100")

def garland(f, c, r=20, crossed=False):
    """A ring of 10 flowers; returns 10."""
    for i in range(10): flower(f, along(c, 90 + 36 * i, r))
    if crossed: f.seg(P(c[0] - r - 8, c[1] - r - 8), P(c[0] + r + 8, c[1] + r + 8), color=ASK, w=2.4)
    return 10

def loose(f, x, y, n, crossed=0):
    """n loose flowers in columns of 3; the last `crossed` of them are crossed out."""
    for k in range(n):
        p = P(x + (k // 3) * 14, y + 14 - (k % 3) * 14)
        flower(f, p)
        if k >= n - crossed: f.seg(P(p[0] - 7, p[1] - 7), P(p[0] + 7, p[1] + 7), color=ASK, w=2)
    return n

def stock(f, x, y, n, label=None, crossed_g=0, crossed_l=0):
    """n flowers as garlands of 10 and loose flowers, counted; returns the right edge."""
    g, l = divmod(n, 10); total = 0
    for i in range(g): total += garland(f, P(x + 24 + i * 52, y + 20), crossed=(i >= g - crossed_g))
    x2 = x + g * 52 + 8
    total += loose(f, x2, y + 6, l, crossed_l)
    assert total == n
    if label: f.label(P(x, y + 56), label, anchor="start", bold=True, size=14)
    return x2 + ((l + 2) // 3) * 14

KIDS = [("Rohan", 12), ("Simran", 37), ("Akash", 48), ("Suwali", 53), ("Javed", 43), ("Zoha", 20)]

@fig
def kids_garlands():
    f = Fig("kids_garlands")
    for i, (name, n) in enumerate(KIDS):
        stock(f, 0, -i * 80, n, label=name)
    return f

@fig
def rohan_suwali():
    f = Fig("rohan_suwali")
    stock(f, 0, 0, 12, "Rohan: 1 garland, 2 flowers")
    stock(f, 0, -80, 53, "Suwali: 5 garlands, 3 flowers")
    stock(f, 0, -170, 12 + 53, "Together: 6 garlands, 5 flowers = 65")
    f.seg(P(0, -100), P(380, -100), color=HELP, w=1.5)
    return f

# ---------------------------------------------------------------- bead string (ginladi) and number line
def jumps_arcs(f, xof, start, jumps, sign, y, color=GIVEN, lab=True):
    pos = start
    for j in jumps:
        nxt = pos + sign * j
        a, b = xof(pos), xof(nxt)
        c = P((a + b) / 2, y); r = abs(b - a) / 2
        f.carc(c, r, 0, 180, color=color, w=1.6, dash="4,3")
        tip = P(b, y)
        f.seg(P(b - 4, y + 7), tip, color=color, w=1.6); f.seg(P(b + 4, y + 7), tip, color=color, w=1.6)
        if lab and (j > 1 or len(jumps) < 6): f.text(P((a + b) / 2, y + r + 10), f"{'+' if sign > 0 else '−'}{j}", color=color, size=12, bold=True)
        pos = nxt
    return pos

def ginladi(name, n, start, jumps, sign=+1, show_end=True):
    f = Fig(name); s = 9
    xof = lambda k: k * s
    f.seg(P(xof(0.3), 0), P(xof(n + 0.7), 0), color=HELP, w=1.2)
    for k in range(1, n + 1):
        col = YELLOW if ((k - 1) // 10) % 2 == 0 else NAVY
        f.poly([along(P(xof(k), 0), i * 30, 4) for i in range(12)], fill=col, color=INK)
    end = jumps_arcs(f, xof, start, jumps, sign, 8)
    assert end == start + sign * sum(jumps)
    for v in (start, end) if show_end else (start,):
        f.seg(P(xof(v), -5), P(xof(v), -14), w=1.4)
        f.text(P(xof(v), -24), str(v), bold=True, size=13, color=ANS if v == end and v != start else INK)
    return f

def numline(name, lo, hi, start, jumps, sign=+1, show_end=True, show_start=True):
    f = Fig(name); s = 15
    xof = lambda k: (k - lo) * s
    f.seg(P(xof(lo) - 10, 0), P(xof(hi) + 10, 0), w=1.8)
    for k in range(lo, hi + 1):
        f.seg(P(xof(k), -4), P(xof(k), 4), w=1.2)
        f.text(P(xof(k), -14), str(k), size=10, color=ASK if k % 2 else GIVEN)
    end = jumps_arcs(f, xof, start, jumps, sign, 6)
    assert end == start + sign * sum(jumps)
    if show_start: f.dot(P(xof(start), 0), color=INK)
    if show_end: f.dot(P(xof(end), 0), color=ANS)
    return f

GIN = [("gin_25_12", 60, 25, [1] * 12, +1), ("gin_57_34", 100, 57, [10, 10, 10, 1, 1, 1, 1], +1),
       ("gin_24_43", 80, 24, [10, 10, 10, 10, 1, 1, 1], +1),
       ("gin_75_35", 80, 75, [1] * 35, -1), ("gin_32_12", 40, 32, [1] * 12, -1),
       ("gin_18_9", 30, 18, [1] * 9, -1), ("gin_12_8", 30, 12, [1] * 8, -1), ("gin_30_18", 40, 30, [10] + [1] * 8, -1),
       ("gin_23_14", 30, 23, [10, 1, 1, 1, 1], -1), ("gin_26_17", 30, 26, [10] + [1] * 7, -1)]
for _g in GIN:
    FIGS.append((lambda g: (lambda: ginladi(*g)))(_g))
assert [g[2] + g[4] * sum(g[3]) for g in GIN] == [37, 91, 67, 40, 20, 9, 4, 12, 9, 9]

NLS = [("nl_23_14", 0, 40, 23, [10, 4], +1), ("nl_24_16", 0, 40, 24, [10, 1, 1, 1, 1, 1, 1], +1),
       ("nl_11_22", 0, 40, 11, [10, 10, 1, 1], +1),
       ("nl_read_a", 0, 40, 22, [10, 6], +1), ("nl_read_b", 0, 40, 18, [10, 3], +1), ("nl_read_c", 0, 40, 11, [10, 10, 3], +1),
       ("nl_19_15a", 1, 20, 19, [1] * 15, -1), ("nl_19_15b", 1, 20, 19, [10, 1, 1, 1, 1, 1], -1),
       ("nl_sub_a", 1, 30, 26, [1] * 15, -1), ("nl_sub_b", 1, 40, 39, [10, 10] + [1] * 8, -1),
       ("nl_sub_c", 1, 40, 40, [10, 10, 10, 1], -1), ("nl_sub_d", 1, 40, 38, [10, 1], -1),
       ("nl_sub_g", 1, 40, 35, [10, 1, 1], -1)]
for _n in NLS:
    FIGS.append((lambda n: (lambda: numline(*n)))(_n))
NL_ENDS = {n[0]: n[3] + n[5] * sum(n[4]) for n in NLS}
assert NL_ENDS == {"nl_23_14": 37, "nl_24_16": 40, "nl_11_22": 33, "nl_read_a": 38, "nl_read_b": 31, "nl_read_c": 34,
                   "nl_19_15a": 4, "nl_19_15b": 4, "nl_sub_a": 11, "nl_sub_b": 11, "nl_sub_c": 9, "nl_sub_d": 27,
                   "nl_sub_g": 23}

# ---------------------------------------------------------------- blocks
def block_sum(name, a, b, op="+"):
    f = Fig(name)
    r = blocks(f, a, 0, 0, fill=YELLOW, title=f"{a // 10} tens {a % 10} ones")
    f.text(P(r + 22, 40), "+" if op == "+" else "−", bold=True, size=28)
    blocks(f, b, r + 50, 0, fill=BLUE, title=f"{b // 10} tens {b % 10} ones")
    return f

@fig
def blocks_mahi_isha():
    f = block_sum("blocks_mahi_isha", 23, 38)
    # together: 5 tens and 11 ones, then 11 ones = 1 ten 1 one, so 6 tens 1 one
    t, o = 2 + 3, 3 + 8
    assert (t, o) == (5, 11) and t * 10 + o == 61 == 23 + 38
    blocks(f, 61, 0, -140, fill=GREEN, title="5 tens 11 ones = 6 tens 1 one = 61")
    return f

for _a, _b in [(36, 47), (45, 49), (58, 32), (80, 14), (26, 48)]:
    FIGS.append((lambda a, b: (lambda: block_sum(f"blocks_{a}_{b}", a, b)))(_a, _b))

@fig
def blocks_45_12():
    f = Fig("blocks_45_12")
    blocks(f, 45, 0, 0, fill=YELLOW, title="have 45")
    blocks(f, 12, 190, 0, fill=PINK, title="give 12")
    blocks(f, 33, 340, 0, fill=GREEN, title="left 33")
    assert 45 - 12 == 33
    return f

# ---------------------------------------------------------------- column sums (answers and worked examples)
COLS = [(36, 47, "+"), (12, 53, "+"), (43, 20, "+"), (43, 58, "+"), (46, 18, "-"), (54, 28, "-"), (73, 47, "-"),
        (45, 12, "-"), (37, 24, "-"), (25, 36, "+"), (37, 58, "+"), (35, 17, "-"), (30, 17, "-")]
for _a, _b, _op in COLS:
    FIGS.append((lambda a, b, op: (lambda: column(f"col_{a}_{'p' if op == '+' else 'm'}_{b}", a, b, op)))(_a, _b, _op))

# ---------------------------------------------------------------- Jyoti opens a garland
@fig
def jyoti_46_18():
    f = Fig("jyoti_46_18")
    stock(f, 0, 0, 46, "Jyoti has 46: 4 garlands and 6 flowers")
    # open one garland: 3 garlands and 16 loose flowers; give 1 garland and 8 flowers
    for i in range(3): garland(f, P(24 + i * 52, -70), crossed=(i == 2))
    loose(f, 3 * 52 + 8, -84, 16, crossed=8)
    left = 2 * 10 + (16 - 8)
    assert left == 46 - 18 == 28
    f.label(P(0, -125), "open 1 garland: 3 garlands and 16 flowers; give 1 garland and 8 flowers", anchor="start", bold=True, size=14)
    f.label(P(0, -145), "left: 2 garlands and 8 flowers = 28", anchor="start", bold=True, size=14, color=ANS)
    return f

# ---------------------------------------------------------------- pyramids
def solve_pyramid(rows):
    """rows: list from bottom (4 boxes) to top (1 box), None for empty. Each box = sum of the two below.
    Fill boxes by repeating: a + b = c with one unknown."""
    R = [r[:] for r in rows]
    changed = True
    while changed:
        changed = False
        for i in range(len(R) - 1):
            for j in range(len(R[i + 1])):
                a, b, c = R[i][j], R[i][j + 1], R[i + 1][j]
                if a is not None and b is not None and c is None: R[i + 1][j] = a + b; changed = True
                elif a is not None and c is not None and b is None: R[i][j + 1] = c - a; changed = True
                elif b is not None and c is not None and a is None: R[i][j] = c - b; changed = True
    for i in range(len(R) - 1):
        for j in range(len(R[i + 1])):
            assert R[i][j] + R[i][j + 1] == R[i + 1][j]
    return R

PYR = {
    "add1": [[5, 3, 6, 8], [8, None, 14], [None, None], [None]],
    "add2": [[6, 4, 3, 8], [10, None, 11], [None, None], [None]],
    "sub1": [[None, 4, None, 3], [None, 11, None], [16, None], [37]],
    "sub2": [[9, None, 5, None], [None, 11, None], [None, 24], [50]],
}
PYR_SOL = {k: solve_pyramid(v) for k, v in PYR.items()}
assert PYR_SOL["add1"] == [[5, 3, 6, 8], [8, 9, 14], [17, 23], [40]]
assert PYR_SOL["add2"] == [[6, 4, 3, 8], [10, 7, 11], [17, 18], [35]]
assert PYR_SOL["sub1"] == [[1, 4, 7, 3], [5, 11, 10], [16, 21], [37]]
assert PYR_SOL["sub2"] == [[9, 6, 5, 8], [15, 11, 13], [26, 24], [50]]

def pyramid(name, key, answer):
    f = Fig(name); W, H = 50, 32
    given, sol = PYR[key], PYR_SOL[key]
    for i, row in enumerate(sol):
        x0 = i * W / 2
        for j, v in enumerate(row):
            x, y = x0 + j * W, i * H
            box(f, x, y, W - 4, H - 4, fill="#fce4ec")
            if given[i][j] is not None: f.text(P(x + (W - 4) / 2, y + (H - 4) / 2), str(v), bold=True, size=15)
            elif answer: f.text(P(x + (W - 4) / 2, y + (H - 4) / 2), str(v), bold=True, size=15, color=ANS)
    return f

for _k in PYR:
    FIGS.append((lambda k: (lambda: pyramid(f"pyr_{k}_q", k, False)))(_k))
    FIGS.append((lambda k: (lambda: pyramid(f"pyr_{k}_ans", k, True)))(_k))

# ---------------------------------------------------------------- square diagrams: each side number = sum of its two corners
def square_ok(tl, tr, bl, br, top, left, right, bottom):
    return tl + tr == top and tl + bl == left and tr + br == right and bl + br == bottom

DIAG = {"ex": (3, 9, 5, 6, 12, 8, 15, 11), "a": (1, None, None, None, 5, 9, 10, 14), "b": (None, None, None, None, 10, 9, 13, 12)}
assert square_ok(*DIAG["ex"])
A_SOL = [(1, tr, bl, br) for tr in range(20) for bl in range(20) for br in range(20) if square_ok(1, tr, bl, br, 5, 9, 10, 14)]
assert A_SOL == [(1, 4, 8, 6)]
B_SOL = [(tl, tr, bl, br) for tl in range(20) for tr in range(20) for bl in range(20) for br in range(20) if square_ok(tl, tr, bl, br, 10, 9, 13, 12)]
assert len(B_SOL) == 10 and (4, 6, 5, 7) in B_SOL and all(s == (t, 10 - t, 9 - t, 3 + t) for t, s in zip(range(10), B_SOL))

def diagram(name, corners, sides):
    f = Fig(name); S = 110
    tl, tr, bl, br = corners; top, left, right, bottom = sides
    pos = {"tl": P(0, S), "tr": P(S, S), "bl": P(0, 0), "br": P(S, 0)}
    for k, v in zip(("tl", "tr", "bl", "br"), corners):
        x, y = pos[k]; box(f, x - 18, y - 16, 36, 32, fill="#fce4ec")
        if v is not None: f.text(P(x, y), str(v), bold=True, size=16, color=INK if (name.endswith("_q") or name == "diag_ex") else ANS)
    f.text(P(S / 2, S), str(top), bold=True, size=16, color=GIVEN)
    f.text(P(0, S / 2), str(left), bold=True, size=16, color=GIVEN)
    f.text(P(S, S / 2), str(right), bold=True, size=16, color=GIVEN)
    f.text(P(S / 2, 0), str(bottom), bold=True, size=16, color=GIVEN)
    return f

@fig
def diag_ex(): return diagram("diag_ex", DIAG["ex"][:4], DIAG["ex"][4:])
@fig
def diag_a_q(): return diagram("diag_a_q", DIAG["a"][:4], DIAG["a"][4:])
@fig
def diag_a_ans(): return diagram("diag_a_ans", A_SOL[0], DIAG["a"][4:])
@fig
def diag_b_q(): return diagram("diag_b_q", DIAG["b"][:4], DIAG["b"][4:])
@fig
def diag_b_ans(): return diagram("diag_b_ans", (4, 6, 5, 7), DIAG["b"][4:])

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
