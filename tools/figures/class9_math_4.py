"""Figures for class 9 maths Ch 4, Exploring Algebraic Identities. Area models are drawn with chosen
lengths (a = 3, b = 1.4 and so on) and each asserts that its pieces exactly fill the big square or
rectangle, so the picture is a true instance of the identity it shows. Algebra-tile pictures place
an x-tile of length X (not a whole number of units, so x-tiles can't be confused with unit tiles)
and assert the tile counts match the expanded expression."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, BLUE, PINK, YELLOW, ORANGE, PURPLE, GREY = "#a5d6a7", "#90caf9", "#f48fb1", "#fff59d", "#ffcc80", "#ce93d8", "#eceff1"

def rect(f, x, y, w, h, fill, text=None, size=13, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)
    if text: f.label(P(x + w / 2, y + h / 2 - 5), text, size=size, bold=True)
    return w * h

def dimtext(f, x0, x1, y, text, size=12):
    f.seg(P(x0, y), P(x1, y), color=HELP, w=1)
    for x in (x0, x1): f.seg(P(x, y - 4), P(x, y + 4), color=HELP, w=1)
    f.label(P((x0 + x1) / 2, y + 6), text, size=size, color=HELP)

def vdimtext(f, x, y0, y1, text, size=12):
    f.seg(P(x, y0), P(x, y1), color=HELP, w=1)
    for y in (y0, y1): f.seg(P(x - 4, y), P(x + 4, y), color=HELP, w=1)
    f.label(P(x - 8, (y0 + y1) / 2 - 4), text, size=size, color=HELP, anchor="end")

U = 40

@fig
def square_sum():
    """(a + b)² = a² + 2ab + b² with a = 3, b = 1.4 (in units of 40 px)."""
    f = Fig("square_sum"); a, b = 3 * U, 1.4 * U
    total = 0
    total += rect(f, 0, b, a, a, GREEN, "a²")
    total += rect(f, a, b, b, a, BLUE, "ab")
    total += rect(f, 0, 0, a, b, BLUE, "ab")
    total += rect(f, a, 0, b, b, PINK, "b²", size=12)
    assert abs(total - (a + b) ** 2) < 1e-6
    dimtext(f, 0, a, a + b + 12, "a"); dimtext(f, a, a + b, a + b + 12, "b")
    vdimtext(f, -10, b, a + b, "a"); vdimtext(f, -10, 0, b, "b")
    return f

@fig
def square_diff():
    """(a − b)² = a² − 2ab + b²: square of side a, a strip b wide cut off two sides."""
    f = Fig("square_diff"); a, b = 3.2 * U, 1.1 * U
    rect(f, 0, 0, a, a, "#ffffff")
    s = rect(f, 0, b, a - b, a - b, GREEN, "(a − b)²", size=12)
    r1 = rect(f, a - b, 0, b, a, BLUE, "ab", size=12)
    r2 = rect(f, 0, 0, a - b, b, ORANGE, "b(a − b)", size=11)
    assert abs(s + r1 + r2 - a * a) < 1e-6 and abs(s - (a * a - a * b - b * (a - b))) < 1e-6
    dimtext(f, 0, a - b, a + 12, "a − b"); dimtext(f, a - b, a, a + 12, "b")
    vdimtext(f, -10, 0, a, "a")
    return f

@fig
def square_three():
    f = Fig("square_three"); L = [2.6 * U, 1.5 * U, 0.9 * U]; names = ["a", "b", "c"]
    fills = {(0, 0): GREEN, (1, 1): PINK, (2, 2): YELLOW}
    total = 0; side = sum(L)
    x = 0
    for i, w in enumerate(L):
        y = side
        for j, h in enumerate(L):
            y -= h
            text = (names[i] + "²") if i == j else (names[min(i, j)] + names[max(i, j)])
            total += rect(f, x, y, w, h, fills.get((i, j), BLUE), text, size=12 if min(w, h) > 30 else 10)
        x += w
    assert abs(total - side ** 2) < 1e-6
    x = 0
    for w, n in zip(L, names): dimtext(f, x, x + w, side + 12, n); x += w
    return f

@fig
def sridhara():
    """a² = (a + b)(a − b) + b²: the bottom strip of the square (minus a b × b corner) is moved to the
    right side, making an (a + b) by (a − b) rectangle; the b × b corner is left over."""
    f = Fig("sridhara"); a, b = 3 * U, 0.8 * U
    top = rect(f, 0, b, a, a - b, GREEN, "")
    moved = rect(f, a, b, b, a - b, PINK, "")
    f.poly([P(0, 0), P(a - b, 0), P(a - b, b), P(0, b)], fill="#ffffff", color=PINK)
    corner = rect(f, a - b, 0, b, b, YELLOW, "b²", size=11)
    assert abs(top + moved - (a + b) * (a - b)) < 1e-6 and abs(top + moved + corner - a * a) < 1e-6
    f.label(P((a + b) / 2, b + (a - b) / 2 - 5), "(a + b)(a − b)", size=12, bold=True)
    f.label(P((a - b) / 2, b / 2 - 5), "moved", size=10, color=HELP)
    dimtext(f, 0, a + b, a + 12, "a + b"); vdimtext(f, -10, b, a, "a − b"); vdimtext(f, -40, 0, a, "a")
    return f

def tiles(f, xa, ua, xb, ub, X, x0=0, y0=0, coef=(1, 1)):
    """Rectangle (pa·x + ua) by (pb·x + ub): rows along the left side, columns along the top.
    pa, pb = coef. Returns counts (x² tiles, x tiles, unit tiles)."""
    pa, pb = coef
    widths = [X] * pb + [U * 0.5] * ub          # across: (pb x + ub)
    heights = [X] * pa + [U * 0.5] * ua         # down: (pa x + ua)
    n2 = n1 = n0 = 0
    y = y0
    for h in heights:
        x = x0
        for w in widths:
            big_w, big_h = w == X, h == X
            fill = PURPLE if (big_w and big_h) else (GREEN if (big_w or big_h) else YELLOW)
            rect(f, x, y - h, w, h, fill)
            if big_w and big_h: n2 += 1
            elif big_w or big_h: n1 += 1
            else: n0 += 1
            x += w
        y -= h
    return n2, n1, n0

@fig
def tiles_x3_x4():
    f = Fig("tiles_x3_x4"); X = 2.3 * U
    n = tiles(f, 1, 3, 1, 4, X)
    assert n == (1, 7, 12)
    dimtext(f, 0, X + 4 * U * 0.5, 12, "x + 4"); vdimtext(f, -10, -(X + 3 * U * 0.5), 0, "x + 3")
    return f

@fig
def tiles_answers():
    f = Fig("tiles_answers"); X = 2.0 * U
    n = tiles(f, 1, 2, 1, 3, X); assert n == (1, 5, 6)
    dimtext(f, 0, X + 3 * U * 0.5, 12, "x + 3"); vdimtext(f, -10, -(X + U), 0, "x + 2")
    x0 = X + 3 * U * 0.5 + 90
    n = tiles(f, 1, 5, 1, 6, X, x0=x0); assert n == (1, 11, 30)
    dimtext(f, x0, x0 + X + 6 * U * 0.5, 12, "x + 6"); vdimtext(f, x0 - 10, -(X + 5 * U * 0.5), 0, "x + 5")
    return f

@fig
def tiles_2x3_3x1():
    f = Fig("tiles_2x3_3x1"); X = 1.7 * U
    # rows: 3x + 1 (down), columns: 2x + 3 (across)
    n = tiles(f, 1, 1, 1, 3, X, coef=(3, 2))
    assert n == (6, 11, 3)
    dimtext(f, 0, 2 * X + 3 * U * 0.5, 12, "2x + 3"); vdimtext(f, -10, -(3 * X + U * 0.5), 0, "3x + 1")
    return f

@fig
def saira():
    f = Fig("saira"); X = 2.2 * U
    n = tiles(f, 1, 3, 1, 5, X); assert n == (1, 8, 15)
    dimtext(f, 0, X + 5 * U * 0.5, 12, "x + 5"); vdimtext(f, -10, -(X + 3 * U * 0.5), 0, "x + 3")
    return f

@fig
def playground_path():
    f = Fig("playground_path"); k = 3.2; s = 6
    rect(f, 0, 0, (40 + 2 * s) * k, (40 + 2 * s) * k, "#d7ccc8")
    rect(f, s * k, s * k, 40 * k, 40 * k, GREEN, "playground 40 m × 40 m", size=12)
    dimtext(f, 0, s * k, (40 + 2 * s) * k + 10, "s"); dimtext(f, s * k, (40 + s) * k, (40 + 2 * s) * k + 10, "40")
    assert (40 + 2 * s) ** 2 - 40 ** 2 == 160 * s + 4 * s * s
    f.label(P((20 + s) * k, s * k / 2 - 5), "path", size=11, bold=True)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
