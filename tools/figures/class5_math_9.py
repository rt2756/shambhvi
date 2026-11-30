"""Figures for class 5 maths Ch 9, Coconut Farm (division). Arrays count their coconuts and check the
division facts; the 1-8 puzzle grid checks all four equations; the bags picture checks
quotient and remainder; the place-value blocks split 324 into 3 equal parts and count each part."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, BROWN = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#a1887f"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def nut(f, c, r=7):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / 12), c[1] + 1.25 * r * math.sin(2 * math.pi * k / 12)) for k in range(12)], fill=BROWN)

def array(f, x0, y0, rows, cols, s=20, group=None):
    for i in range(cols):
        for j in range(rows):
            nut(f, P(x0 + i * s, y0 - j * s))
    return rows * cols

@fig
def coconut_array():
    f = Fig("coconut_array")
    n = array(f, 0, 0, 5, 7)
    assert n == 35 and 35 // 7 == 5 and 35 // 5 == 7
    for i in range(7):
        a, b = P(i * 20 - 10, 12), P(i * 20 + 10, -4 * 20 - 12)
        for p_, q_ in ((P(a[0], a[1]), P(b[0], a[1])), (P(b[0], a[1]), P(b[0], b[1])), (P(b[0], b[1]), P(a[0], b[1])), (P(a[0], b[1]), P(a[0], a[1]))):
            f.seg(p_, q_, color=GIVEN, w=1.2)
    f.label(P(60, 26), "5 rows of 7 = 35", size=12, bold=True)
    f.label(P(60, -112), "7 columns of 5: 35 ÷ 7 = 5 · 5 rows of 7: 35 ÷ 5 = 7", size=12, color=ANS, bold=True)
    return f

@fig
def coconut_array2():
    f = Fig("coconut_array2")
    n = array(f, 0, 0, 4, 8)
    assert n == 32
    f.label(P(70, 26), "how many rows? how many in each row?", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- the 1-8 puzzle
def puzzle(f, x0, vals, title):
    A, B, C, D, E, F_, G, H = vals
    assert A == B * C and A - D == F_ and C * E == H and F_ + G == H and sorted(vals) == list(range(1, 9))
    pos = {"A": (0, 2), "B": (1, 2), "C": (2, 2), "D": (0, 1), "E": (2, 1), "F": (0, 0), "G": (1, 0), "H": (2, 0)}
    v = dict(zip("ABCDEFGH", vals))
    s = 60
    for k, (i, j) in pos.items():
        c = P(x0 + i * s, j * s)
        f.poly([along(c, 60 * t, 20) for t in range(6)], fill=GREEN)
        f.text(c, str(v[k]), size=15, bold=True)
    f.text(P(x0 + 30, 2 * s), "÷", size=15, bold=True); f.text(P(x0 + 90, 2 * s), "=", size=15, bold=True)
    f.text(P(x0, 1.5 * s), "−", size=15, bold=True); f.text(P(x0 + 2 * s, 1.5 * s), "×", size=15, bold=True)
    f.text(P(x0 + 30, 0), "+", size=15, bold=True); f.text(P(x0 + 90, 0), "=", size=15, bold=True)
    f.text(P(x0, 0.5 * s), "=", size=15, bold=True); f.text(P(x0 + 2 * s, 0.5 * s), "=", size=15, bold=True)
    f.label(P(x0 + s, -36), title, size=12, bold=True)

@fig
def puzzle18():
    f = Fig("puzzle18")
    puzzle(f, 0, (6, 3, 2, 5, 4, 1, 7, 8), "6 ÷ 3 = 2, 6 − 5 = 1, 2 × 4 = 8, 1 + 7 = 8")
    puzzle(f, 260, (8, 4, 2, 7, 3, 1, 5, 6), "8 ÷ 4 = 2, 8 − 7 = 1, 2 × 3 = 6, 1 + 5 = 6")
    return f

# ---------------------------------------------------------------- bags of 25
@fig
def bags():
    f = Fig("bags")
    n, size = 97, 25
    q, r = divmod(n, size)
    assert (q, r) == (3, 22)
    for b in range(q + 1):
        x = b * 130
        fill = size if b < q else r
        box(f, x, 0, 110, 70, fill=YELLOW if b < q else ORANGE)
        f.text(P(x + 55, 35), f"{fill} coconuts", size=12, bold=True)
        f.label(P(x + 55, -14), "full bag" if b < q else "4th bag, not full", size=11, color=HELP)
    f.label(P(240, 90), "97 = 3 × 25 + 22: 3 full bags and 22 left over, so 4 bags", size=12, bold=True, color=ANS)
    return f

@fig
def route():
    f = Fig("route")
    W = 576; k = 1.0
    box(f, 0, 0, 344 * k, 30, fill=BLUE); f.text(P(172, 15), "Mumbai to Ratnagiri: 344 km", size=12, bold=True)
    box(f, 344 * k, 0, 232 * k, 30, fill=GREEN); f.text(P(344 + 116, 15), "Ratnagiri to Goa: 232 km", size=12, bold=True)
    assert 344 + 232 == 576 and 576 // 12 == 48 and 232 // 4 == 58
    f.label(P(288, 46), "576 km in all", size=12, bold=True)
    return f

# ---------------------------------------------------------------- place-value division of 324 by 3
@fig
def blocks324():
    f = Fig("blocks324")
    parts = []
    for p in range(3):
        x0 = p * 150
        # 1 hundred flat
        box(f, x0, 0, 50, 50, fill=YELLOW)
        f.text(P(x0 + 25, 25), "100", size=12, bold=True)
        # 8 ones
        for k in range(8):
            box(f, x0 + 60 + (k % 4) * 14, (k // 4) * 14, 12, 12, fill=PINK)
        parts.append(100 + 8)
        f.label(P(x0 + 50, -16), "1 hundred + 8 ones = 108", size=11, bold=True)
    assert sum(parts) == 324 and parts[0] * 3 == 324
    f.label(P(225, 76), "324 = 3 hundreds + 2 tens + 4 ones; the 2 tens are changed into 20 ones, so 24 ones are shared: 8 each", size=11, color=HELP)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
