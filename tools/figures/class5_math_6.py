"""Figures for class 5 maths Ch 6, The Dairy Farm. Every picture counts itself: arrays assert
rows x columns = total, regrouped arrays must keep the same number of items, area models add their
parts and compare with the product, the shape puzzle checks every equation with the chosen numbers,
and the number-pairs grid works out every neighbouring product."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8"

def fmt(n):
    s = str(n)
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ",".join(parts) + "," + tail

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=16):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill, color=color)

# ---------------------------------------------------------------- arrays of packets
def grouped(f, x0, groups_across, groups_down, gw, gh, s=9, gap=6, fill=BLUE):
    """groups_across x groups_down groups, each a gw x gh block of small squares. Returns the count."""
    n = 0
    for gi in range(groups_across):
        for gj in range(groups_down):
            for i in range(gw):
                for j in range(gh):
                    x = x0 + gi * (gw * s + gap) + i * s
                    y = -gj * (gh * s + gap) - j * s
                    box(f, x, y, s, s, fill=fill); n += 1
    return n

@fig
def buttermilk():
    f = Fig("buttermilk")
    cases = [((6, 5, 2, 1), "30 groups of 2", 30, 2), ((4, 5, 3, 1), "20 groups of 3", 20, 3),
             ((6, 1, 2, 5), "6 groups of 10", 6, 10), ((1, 5, 12, 1), "5 rows of 12", 5, 12)]
    x = 0
    for (ga, gd, gw, gh), name, a, b in cases:
        n = grouped(f, x, ga, gd, gw, gh, fill=[BLUE, GREEN, ORANGE, PINK][cases.index(((ga, gd, gw, gh), name, a, b))])
        assert n == 60 == a * b
        w = ga * (gw * 9 + 6)
        f.label(P(x + w / 2, 22), f"{a} × {b} = 60", size=12, bold=True)
        f.label(P(x + w / 2, -5 * 9 - 6 * 4 - 16), name, size=11, color=HELP)
        x += w + 30
    return f

@fig
def turn_array():
    f = Fig("turn_array")
    s = 12
    for i in range(13):
        for j in range(6): box(f, i * s, j * s, s, s, fill=YELLOW)
    for i in range(6):
        for j in range(13): box(f, 230 + i * s, j * s - 40, s, s, fill=GREEN)
    assert 13 * 6 == 6 * 13 == 78
    f.label(P(78, -16), "6 rows of 13 = 78", size=12, bold=True)
    f.label(P(266, -58), "turned: 13 rows of 6 = 78", size=12, bold=True)
    return f

# ---------------------------------------------------------------- place value shift
@fig
def shift_tens():
    f = Fig("shift_tens")
    heads = ["TTh", "Th", "H", "T", "O"]
    rows = [("45", 45), ("45 × 10", 450), ("45 × 100", 4500), ("45 × 1,000", 45000)]
    s = 40
    for j, hd in enumerate(heads): f.text(P(150 + j * s + s / 2, 44), hd, size=12, bold=True)
    for r, (lab, v) in enumerate(rows):
        y = -r * 34
        f.label(P(140, y + 13), lab + " =", anchor="end", size=12, bold=True)
        digits = str(v).rjust(5)
        assert int(digits) == v
        for j, d in enumerate(digits):
            box(f, 150 + j * s, y, s, 28, fill=YELLOW if d.strip() and d != "0" else ("#ffffff" if not d.strip() else GREY))
            if d.strip(): f.text(P(150 + j * s + s / 2, y + 14), d, size=14, bold=True)
    f.label(P(150, -140), "× 10: every digit moves one place left and a 0 fills the ones place", anchor="start", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- doubling and halving
def array(f, x0, y0, rows, cols, s=11, fill=YELLOW):
    for i in range(cols):
        for j in range(rows): box(f, x0 + i * s, y0 - j * s, s, s, fill=fill)
    return rows * cols

@fig
def double_half():
    f = Fig("double_half")
    a = array(f, 0, 0, 3, 18)
    b = array(f, 0, -70, 6, 9, fill=GREEN)
    assert a == b == 54
    f.label(P(100, 22), "3 rows of 18 = 54", size=12, bold=True)
    f.label(P(140, -100), "cut in half and stack: 6 rows of 9 = 54", size=12, bold=True, anchor="start")
    f.seg(P(99, 10), P(99, -36), color=ASK, w=2, dash="4,3")
    return f

@fig
def double_half_5():
    f = Fig("double_half_5")
    a = array(f, 0, 0, 5, 22)
    b = array(f, 0, -80, 10, 11, fill=GREEN)
    assert a == b == 110
    f.label(P(120, 20), "5 rows of 22", size=12, bold=True)
    f.label(P(140, -120), "halve 22, double 5: 10 rows of 11 = 110", anchor="start", size=12, bold=True)
    return f

# ---------------------------------------------------------------- nearest multiple
@fig
def nearest_19():
    f = Fig("nearest_19")
    s = 12
    for i in range(20):
        for j in range(4):
            extra = i == 19
            box(f, i * s, -j * s, s, s, fill=RED if extra else YELLOW)
    f.seg(P(19 * s, 12), P(20 * s, -3 * s), color=ASK, w=2); f.seg(P(20 * s, 12), P(19 * s, -3 * s), color=ASK, w=2)
    assert 4 * 20 - 4 == 4 * 19 == 76
    f.label(P(120, 26), "4 × 20 = 80, then take away the extra column of 4: 80 − 4 = 76", size=12, bold=True)
    return f

@fig
def nearest_21():
    f = Fig("nearest_21")
    s = 9
    for i in range(21):
        for j in range(14):
            box(f, i * s, -j * s, s, s, fill=GREEN if i == 20 else YELLOW)
    assert 14 * 20 + 14 == 14 * 21 == 294
    f.label(P(95, 22), "14 × 20 = 280, plus the extra column of 14: 280 + 14 = 294", size=12, bold=True)
    return f

# ---------------------------------------------------------------- area model (Nida's grid)
def area_model(name, a_parts, b_parts, W=360, H=200):
    f = Fig(name)
    A, B = sum(a_parts), sum(b_parts)
    # widths and heights follow the numbers, but no part is narrower than its label needs
    wid = {a: max(110, a / A * W) for a in a_parts}; hei = {b: max(36, b / B * H) for b in b_parts}
    total = 0; x = 0
    cols = [YELLOW, GREEN, BLUE, ORANGE]
    for i, a in enumerate(a_parts):
        y = 0
        for j, b in enumerate(b_parts):
            box(f, x, -y - hei[b], wid[a], hei[b], fill=cols[(i + j) % 4])
            f.text(P(x + wid[a] / 2, -y - hei[b] / 2), f"{b} × {a} = {fmt(a * b)}", size=11, bold=True)
            total += a * b; y += hei[b]
        f.text(P(x + wid[a] / 2, 14), str(a), size=12, bold=True, color=GIVEN)
        x += wid[a]
    y = 0
    for b in b_parts:
        f.text(P(-16, -y - hei[b] / 2), str(b), size=12, bold=True, color=GIVEN); y += hei[b]
    H = y; W = x
    assert total == A * B
    f.label(P(W / 2, -H - 22), f"{A} × {B} = " + " + ".join(fmt(a * b) for b in b_parts for a in a_parts) + f" = {fmt(total)}", size=12, bold=True, color=ANS)
    return f

@fig
def nida_35x12():
    return area_model("nida_35x12", [30, 5], [10, 2])

@fig
def nida_150x24():
    return area_model("nida_150x24", [100, 50], [20, 4])

@fig
def nida_69x45():
    return area_model("nida_69x45", [60, 9], [40, 5])

@fig
def strip_17x23():
    f = Fig("strip_17x23")
    s = 7
    for i in range(24):
        for j in range(18):
            extra_col = i == 23; extra_row = j == 17
            if extra_col and extra_row: continue
            fill = BLUE if extra_col else (PINK if extra_row else YELLOW)
            box(f, i * s, -j * s, s, s, fill=fill)
    assert 17 * 23 == 391 and 17 * 24 == 391 + 17 and 18 * 23 == 391 + 23
    f.label(P(84, 20), "17 × 23 = 391 (yellow)", size=12, bold=True)
    f.label(P(24 * s + 8, -60), "one more column of 17: 17 × 24 = 391 + 17 = 408", anchor="start", size=12, color=GIVEN, bold=True)
    f.label(P(84, -18 * s - 14), "one more row of 23: 18 × 23 = 391 + 23 = 414", size=12, color=ASK, bold=True)
    return f

# ---------------------------------------------------------------- shapes puzzle
SH = {"rect": 3, "circle": 4, "tri": 12, "hex": 9, "para": 2, "diamond": 6, "pent": 1, "drop": 8}
def shape(f, kind, c, fill, label=None):
    x, y = c; r = 16
    if kind == "rect": pts = [P(x - 22, y - 12), P(x + 22, y - 12), P(x + 22, y + 12), P(x - 22, y + 12)]
    elif kind == "circle": pts = [along(c, k * 20, r) for k in range(18)]
    elif kind == "tri": pts = [P(x - 20, y - 13), P(x + 20, y - 13), P(x, y + 16)]
    elif kind == "hex": pts = [P(x - 20, y - 12), P(x + 20, y - 12), P(x + 20, y - 4), P(x + 25, y - 4), P(x + 25, y + 4), P(x + 20, y + 4), P(x + 20, y + 12), P(x - 20, y + 12), P(x - 20, y + 4), P(x - 25, y + 4), P(x - 25, y - 4), P(x - 20, y - 4)]
    elif kind == "para": pts = [P(x - 22, y - 12), P(x + 14, y - 12), P(x + 22, y + 12), P(x - 14, y + 12)]
    elif kind == "diamond": pts = [P(x, y - 17), P(x + 17, y), P(x, y + 17), P(x - 17, y)]
    elif kind == "pent": pts = [along(c, 90 + k * 72, 17) for k in range(5)]
    elif kind == "drop": pts = [along(c, a, 15) for a in range(-150, 151, 20)] + [P(x - 14, y + 18)]
    f.poly(pts, fill=fill)
    if label is not None: f.text(c, str(label), size=13, bold=True)

COL = {"rect": BLUE, "circle": PINK, "tri": PURPLE, "hex": "#ffffff", "para": YELLOW, "diamond": ORANGE, "pent": GREEN, "drop": "#b3e5fc"}
EQS = [("a", ["rect", "circle"], ["tri"]), ("b", ["rect", "rect"], ["hex"]), ("c", ["para", "diamond"], ["tri"]),
       ("d", ["diamond", "pent"], ["diamond"]), ("e", ["para", "circle"], ["drop"]), ("f", ["drop", "rect"], ["para", "tri"])]

def shapes_fig(answers):
    f = Fig("shapes_ans" if answers else "shapes_q")
    for k, (L, left, right) in enumerate(EQS):
        x0 = (k % 2) * 330; y = -(k // 2) * 60
        f.text(P(x0, y), f"{L})", size=13, bold=True)
        pos = x0 + 40
        def put(name):
            nonlocal pos
            shape(f, name, P(pos, y), COL[name], SH[name] if answers else None); pos += 52
        def sym(t):
            nonlocal pos
            f.text(P(pos, y), t, size=15, bold=True); pos += 32
        put(left[0]); sym("×"); put(left[1]); sym("="); put(right[0])
        if len(right) == 2: sym("×"); put(right[1])
        lv = SH[left[0]] * SH[left[1]]; rv = math.prod(SH[r] for r in right)
        assert lv == rv and all(1 <= v <= 24 for v in SH.values()), (L, lv, rv)
    assert len(set(SH.values())) == len(SH)
    return f

@fig
def shapes_q(): return shapes_fig(False)

@fig
def shapes_ans(): return shapes_fig(True)

# ---------------------------------------------------------------- number pairs
@fig
def number_pairs():
    f = Fig("number_pairs")
    g = [[8, 35, 75], [32, 62, 13], [66, 11, 14]]
    s = 56
    prods = []
    for i in range(3):
        for j in range(3):
            if j < 2: prods.append((g[i][j] * g[i][j + 1], (i, j), (i, j + 1)))
            if i < 2: prods.append((g[i][j] * g[i + 1][j], (i, j), (i + 1, j)))
    lo, hi = min(prods), max(prods)
    assert (lo[0], hi[0]) == (154, 2625)
    for i in range(3):
        for j in range(3):
            fill = GREEN if (i, j) in (lo[1], lo[2]) else (ORANGE if (i, j) in (hi[1], hi[2]) else "#ffffff")
            box(f, j * s, -i * s, s, s, fill=fill)
            f.text(P(j * s + s / 2, -i * s + s / 2), str(g[i][j]), size=16, bold=True)
    f.label(P(3 * s + 14, s / 2), "largest: 35 × 75 = 2,625 (orange)", anchor="start", size=12, bold=True, color="#e65100")
    f.label(P(3 * s + 14, -2 * s + s / 2), "smallest: 11 × 14 = 154 (green)", anchor="start", size=12, bold=True, color=ANS)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
