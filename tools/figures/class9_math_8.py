"""Figures for class 9 maths Ch 8, Exploring Sequences and Progressions. Each pattern is generated
by its rule and counts its own pieces against the sequence in the notes: triangular numbers, squares
as sums of odd numbers, the X-shaped AP pattern 4n - 3, the doubling columns 3 x 2^(n-1), the
staircase proof 2(1 + ... + 6) = 6 x 7, the Sierpinski triangle (3^n pieces, area (3/4)^n), the
Sierpinski carpet (8^n squares, area (8/9)^n) and the bouncing ball."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE, PURPLE = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#8e24aa"

def sq(f, x, y, s, fill, color=INK):
    f.poly([P(x, y), P(x + s, y), P(x + s, y + s), P(x, y + s)], fill=fill, color=color)

@fig
def triangular_dots():
    f = Fig("triangular_dots"); g = 14; x = 0
    for n in range(1, 6):
        cnt = 0
        for row in range(n):                      # row 0 at the top has 1 dot
            for k in range(row + 1):
                f.dot(P(x + (k - row / 2) * g, -row * g), color=BLUE); cnt += 1
        assert cnt == n * (n + 1) // 2
        f.label(P(x, -n * g - 8), str(cnt), size=13, bold=True)
        x += (n + 1) * g + 10
    return f

@fig
def squares_odd():
    f = Fig("squares_odd"); s = 22; n = 5
    cols = [RED, ORANGE, GREEN, BLUE, PURPLE]
    total = 0
    for layer in range(n):                        # layer k is an L of 2k + 1 squares
        c = cols[layer]; cnt = 0
        for i in range(layer + 1):
            sq(f, i * s, layer * s, s, c, "#ffffff"); cnt += 1
        for j in range(layer):
            sq(f, layer * s, j * s, s, c, "#ffffff"); cnt += 1
        assert cnt == 2 * layer + 1
        total += cnt
        f.label(P(n * s + 14, layer * s + s / 2), f"+{cnt}", size=12, color=c, anchor="start", bold=True)
    assert total == n * n
    f.label(P(n * s / 2, -16), "1 + 3 + 5 + 7 + 9 = 25 = 5 × 5", size=12)
    return f

@fig
def ap_squares():
    """Stage n: a centre square with four diagonal arms of n - 1 squares each."""
    f = Fig("ap_squares"); s = 12; x = 0
    for n in range(1, 5):
        cells = {(0, 0)}
        for k in range(1, n):
            cells |= {(k, k), (-k, k), (k, -k), (-k, -k)}
        assert len(cells) == 4 * n - 3
        for (i, j) in cells:
            sq(f, x + i * s, j * s, s, RED if (i, j) == (0, 0) else "#9e9d24", "#ffffff")
        f.label(P(x + s / 2, -(n - 1) * s - 22), f"Stage {n}: {len(cells)}", size=12)
        x += (2 * n + 1) * s + 20
    return f

def axes(f, xmax, ymax, kx, ky, xstep, ystep, xlab="stage n", ylab="term"):
    f.seg(P(0, 0), P(xmax * kx + 10, 0), w=1.6); f.seg(P(0, 0), P(0, ymax * ky + 10), w=1.6)
    x = 0
    while x <= xmax:
        f.seg(P(x * kx, -4), P(x * kx, 4), w=1.2); f.label(P(x * kx, -16), str(x), size=11); x += xstep
    y = ystep
    while y <= ymax + 1e-9:
        f.seg(P(-4, y * ky), P(4, y * ky), w=1.2)
        f.label(P(-8, y * ky), (f"{y:g}"), size=11, anchor="end"); y += ystep
    f.label(P(xmax * kx + 14, 0), xlab, size=11, anchor="start", color=HELP)
    f.label(P(0, ymax * ky + 22), ylab, size=11, color=HELP)

@fig
def ap_graph():
    f = Fig("ap_graph"); kx, ky = 40, 8
    axes(f, 6, 24, kx, ky, 1, 4, ylab="squares")
    pts = [(n, 4 * n - 3) for n in range(1, 6)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        assert d - b == 4                          # equal steps up for equal steps across: a straight line
    f.seg(P(0.5 * kx, (4 * 0.5 - 3) * ky), P(5.5 * kx, (4 * 5.5 - 3) * ky), color=HELP, w=1.2, dash="4 3")
    for n, t in pts:
        f.dot(P(n * kx, t * ky), color=RED); f.label(P(n * kx - 8, t * ky + 4), f"({n}, {t})", size=11, anchor="end")
    return f

@fig
def staircase_sum():
    """Two copies of 1 + 2 + ... + 6 fill a 6 x 7 rectangle."""
    f = Fig("staircase_sum"); g = 20; n = 6
    a = b = 0
    for row in range(n):                           # row r (from the top) has r + 1 blue then n - r orange
        for col in range(n + 1):
            blue = col <= row
            f.circle(P(col * g, -row * g), 7, color=BLUE if blue else ORANGE, w=2.2)
            a += blue; b += not blue
    assert a == b == n * (n + 1) // 2 == 21 and a + b == n * (n + 1)
    f.label(P(n * g / 2, -n * g - 4), "2 × (1 + 2 + 3 + 4 + 5 + 6) = 6 × 7", size=12)
    return f

@fig
def gp_squares():
    f = Fig("gp_squares"); s = 14; x = 0
    for n in range(1, 5):
        rows = 2 ** (n - 1)
        for r in range(rows):
            for c in range(3):
                sq(f, x + c * s, -r * s, s, "#d4e157", "#e91e63")
        assert 3 * rows == 3 * 2 ** (n - 1)
        f.label(P(x + 1.5 * s, -rows * s - 6), f"Stage {n}: {3 * rows}", size=12)
        x += 3 * s + 34
    return f

def sierp(f, A, B, C, depth):
    if depth == 0:
        f.poly([A, B, C], fill="#212121", color="#212121"); return 1, area([A, B, C])
    ab, bc, ca = mul(add(A, B), .5), mul(add(B, C), .5), mul(add(C, A), .5)
    n1, a1 = sierp(f, A, ab, ca, depth - 1); n2, a2 = sierp(f, ab, B, bc, depth - 1); n3, a3 = sierp(f, ca, bc, C, depth - 1)
    return n1 + n2 + n3, a1 + a2 + a3

def area(ps):
    s = 0.0
    for i in range(len(ps)):
        x1, y1 = ps[i]; x2, y2 = ps[(i + 1) % len(ps)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2

@fig
def sierpinski():
    f = Fig("sierpinski"); L = 110; x = 0
    for n in range(4):
        A, B = P(x, 0), P(x + L, 0); C = P(x + L / 2, L * math.sqrt(3) / 2)
        cnt, ar = sierp(f, A, B, C, n)
        assert cnt == 3 ** n and abs(ar / area([A, B, C]) - 0.75 ** n) < 1e-9
        f.label(P(x + L / 2, -16), f"Stage {n}", size=12)
        x += L + 24
    return f

@fig
def carpet():
    f = Fig("carpet"); L = 108; x = 0
    def draw(x0, y0, s, d):
        if d == 0:
            sq(f, x0, y0, s, "#e53935", "#e53935"); return 1, s * s
        t = s / 3; n = 0; a = 0
        for i in range(3):
            for j in range(3):
                if (i, j) != (1, 1):
                    c, ar = draw(x0 + i * t, y0 + j * t, t, d - 1); n += c; a += ar
        return n, a
    for n in range(4):
        cnt, ar = draw(x, 0, L, n)
        assert cnt == 8 ** n and abs(ar / (L * L) - (8 / 9) ** n) < 1e-9
        f.label(P(x + L / 2, -16), f"Stage {n}", size=12)
        x += L + 22
    return f

@fig
def gp_graph():
    f = Fig("gp_graph"); kx, ky = 44, 3.4
    axes(f, 6, 50, kx, ky, 1, 10, ylab="squares")
    pts = [(n, 3 * 2 ** (n - 1)) for n in range(1, 6)]
    steps = [d - b for (a, b), (c, d) in zip(pts, pts[1:])]
    assert steps == [3, 6, 12, 24]                  # the steps double, so the points bend upwards
    f.seg(P(pts[0][0] * kx, pts[0][1] * ky), P(pts[-1][0] * kx, pts[-1][1] * ky), color=HELP, w=1.2, dash="4 3")
    for n, t in pts:
        f.dot(P(n * kx, t * ky), color=GREEN); f.label(P(n * kx - 8, t * ky + 6), f"({n}, {t})", size=11, anchor="end")
    return f

@fig
def sierpinski_area_graph():
    f = Fig("sierpinski_area_graph"); kx, ky = 50, 160
    axes(f, 6, 1, kx, ky, 1, 0.25, ylab="black area")
    for n in range(0, 6):
        a = 0.75 ** n
        f.dot(P(n * kx, a * ky), color=INK)
        f.label(P(n * kx + 6, a * ky + 10), f"{a:.2f}", size=11, anchor="start")
    assert abs(0.75 ** 5 - 243 / 1024) < 1e-12
    return f

@fig
def ball_bounce():
    f = Fig("ball_bounce"); kx, ky = 44, 7
    axes(f, 8, 24, kx, ky, 1, 4, xlab="bounce", ylab="height (ft)")
    h = [24.0]
    for _ in range(7): h.append(h[-1] * 0.75)
    assert abs(h[6] - 4.271484375) < 1e-9 and h[6] > 4 > h[7]
    for n, v in enumerate(h):
        f.poly([P(n * kx - 10, 0), P(n * kx + 10, 0), P(n * kx + 10, v * ky), P(n * kx - 10, v * ky)], fill="#90caf9" if v >= 4 else "#ffab91", color=INK)
        f.label(P(n * kx, v * ky + 10), f"{v:.2f}".rstrip("0").rstrip("."), size=10)
    f.seg(P(-6, 4 * ky), P(7.6 * kx, 4 * ky), color=RED, w=1.4, dash="5 3")
    f.label(P(7.7 * kx, 4 * ky), "4 ft = 1/6 of 24", size=11, color=RED, anchor="start")
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
