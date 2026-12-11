"""Figures for class 9 maths Ch 11, The World of Algorithms.
The column addition is produced by running the addition algorithm itself (digits, carries and the
answer are asserted against ordinary addition); the tiling picture asserts that the block size d
divides m, n and m - n; the rectangle picture cuts squares off a 60 x 16 rectangle exactly as the
division algorithm does and asserts that the last square's side is gcd(60, 16) = 4."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE = "#1e88e5", "#e53935", "#43a047", "#fb8c00"

def rect(f, x0, y0, x1, y1, fill, color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)

def add_columns(a, b):
    """Run the addition algorithm on the digit strings: returns (answer digits, carries into each column)."""
    da, db = str(a)[::-1], str(b)[::-1]
    out, carries, carry = [], [], 0
    for i in range(max(len(da), len(db))):
        x = int(da[i]) if i < len(da) else 0
        y = int(db[i]) if i < len(db) else 0
        carries.append(carry)
        s = x + y + carry
        out.append(s % 10); carry = 1 if s >= 10 else 0
    if carry: out.append(1)
    return "".join(map(str, out[::-1])), carries

@fig
def addition():
    f = Fig("addition"); cw, rh = 30, 34
    a, b = 473, 695
    ans, carries = add_columns(a, b)
    assert int(ans) == a + b == 1168 and carries == [0, 0, 1]
    cols = len(ans)
    for i, ch in enumerate(str(a).rjust(cols)):
        f.label(P(i * cw, 0), ch, size=22)
    f.label(P(-cw, -rh), "+", size=22)
    for i, ch in enumerate(str(b).rjust(cols)):
        f.label(P(i * cw, -rh), ch, size=22)
    f.seg(P(-cw - 10, -rh - 20), P((cols - 1) * cw + 14, -rh - 20), w=2)
    for i, ch in enumerate(ans):
        f.label(P(i * cw, -2 * rh - 8), ch, size=22, bold=True, color=GREEN)
    for k, c in enumerate(carries):          # carry into column k (from the right)
        if c:
            f.label(P((cols - 1 - k) * cw, 28), "1", size=14, color=RED, bold=True)
    f.label(P((cols - 1) * cw + 40, 28), "← carries", size=12, color=RED, anchor="start")
    return f

@fig
def tiles():
    """m = 60 and n = 16 tiled by blocks of d = 4; so is m - n = 44."""
    f = Fig("tiles"); u = 8; d = 4; m, n = 60, 16
    assert m % d == 0 and n % d == 0 and (m - n) % d == 0
    for k in range(m // d):
        rect(f, k * d * u, 30, (k + 1) * d * u, 52, "#bbdefb")
    for k in range(n // d):
        rect(f, k * d * u, 0, (k + 1) * d * u, 22, "#ffe0b2")
    for k in range((m - n) // d):
        rect(f, (n + k * d) * u, 0, (n + (k + 1) * d) * u, 22, "#c8e6c9")
    f.label(P(m * u + 12, 41), f"m = {m}", anchor="start", size=13, bold=True)
    f.label(P(n * u / 2, -14), f"n = {n}", size=13, bold=True)
    f.label(P((n + m) * u / 2, -14), f"m − n = {m - n}", size=13, bold=True)
    f.label(P(d * u / 2, 64), f"d = {d}", size=12, color=BLUE, bold=True)
    return f

@fig
def euclid_rect():
    """Cut the biggest possible squares off a 60 x 16 rectangle, again and again: the division algorithm.
    The side of the last square is the gcd."""
    f = Fig("euclid_rect"); u = 9
    x0, y0, W, H = 0, 0, 60, 16
    fills = ["#bbdefb", "#ffe0b2", "#c8e6c9"]
    step = 0
    w, h = W, H
    log = []
    while w and h:
        if w >= h:
            q, r = divmod(w, h)
            for k in range(q):
                rect(f, (x0 + k * h) * u, y0 * u, (x0 + (k + 1) * h) * u, (y0 + h) * u, fills[step % 3])
                f.label(P((x0 + k * h + h / 2) * u, (y0 + h / 2) * u), str(h), size=12 if h > 3 else 10)
            log.append((w, h, q, r)); x0 += q * h; w = r
        else:
            q, r = divmod(h, w)
            for k in range(q):
                rect(f, x0 * u, (y0 + k * w) * u, (x0 + w) * u, (y0 + (k + 1) * w) * u, fills[step % 3])
                f.label(P((x0 + w / 2) * u, (y0 + k * w + w / 2) * u), str(w), size=12 if w > 3 else 10)
            log.append((h, w, q, r)); y0 += q * w; h = r
        step += 1
    last = log[-1][1]
    assert last == math.gcd(W, H) == 4 and log == [(60, 16, 3, 12), (16, 12, 1, 4), (12, 4, 3, 0)]
    f.label(P(W * u / 2, -16), "60", size=13, bold=True); f.label(P(-14, H * u / 2), "16", size=13, bold=True)
    return f

@fig
def flowchart():
    f = Fig("flowchart")
    def box(cx, cy, w, h, text, fill):
        rect(f, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, fill)
        for i, t in enumerate(text):
            f.label(P(cx, cy + (len(text) - 1) * 9 - i * 18), t, size=13)
    def arrow(p, q, lab=None, side=1):
        f.seg(p, q, w=1.8)
        a = dirto(p, q)
        for s in (+1, -1):
            f.seg(along(q, a + 180 + 28 * s, 9), q, w=1.8)
        if lab:
            mid = P((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            f.label(along(mid, a + 90 * side, 12), lab, size=12, color=RED, bold=True)
    box(0, 0, 200, 34, ["start with two numbers m, n"], "#e3f2fd")
    box(0, -80, 160, 34, ["Is m < n?"], "#fff3e0")
    box(220, -80, 150, 34, ["swap m and n"], "#f1f8e9")
    box(0, -160, 160, 34, ["Is n = 0?"], "#fff3e0")
    box(220, -160, 150, 34, ["answer: m"], "#c8e6c9")
    box(0, -250, 220, 50, ["replace (m, n)", "by (n, m mod n)"], "#f1f8e9")
    arrow(P(0, -17), P(0, -63))
    arrow(P(80, -80), P(145, -80), "yes", 1)
    arrow(P(220, -97), P(220, -120)); f.seg(P(220, -120), P(0, -120), w=1.8); arrow(P(0, -120), P(0, -143))
    arrow(P(0, -97), P(0, -120), "no", -1)
    arrow(P(80, -160), P(145, -160), "yes", 1)
    arrow(P(0, -177), P(0, -225), "no", -1)
    f.seg(P(-110, -250), P(-150, -250), w=1.8); f.seg(P(-150, -250), P(-150, -80), w=1.8); arrow(P(-150, -80), P(-80, -80))
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
