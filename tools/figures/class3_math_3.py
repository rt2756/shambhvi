"""Figures for class 3 maths Ch 3, Double Century. Reuses the matchstick and number-line helpers of
class3_math_6.py. The snakes-and-ladders board computes every cell from the zigzag rule (row r goes
left to right when r is even) and draws each snake and ladder between the centres of its two cells;
matchstick pictures count what they draw; number lines place every mark and hop at its value and
assert the hops add up."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import stick, ten_bundle, hundred_bundle, place, box, NL, line, WHITE, YELLOW, PINK, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def blob(f, c, rx, ry, ang=0, fill=WHITE, color=INK):
    """A filled ellipse centred at c, turned by ang degrees."""
    import math
    a = math.radians(ang); pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append(P(c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a)))
    f.poly(pts, fill=fill, color=color)

def bundles(f, n, x0=0, y0=0, h=50):
    """Draw n as hundreds, tens and ones from (x0, y0); return the total drawn and the end x."""
    hh, t, o = place(n); x, total = x0, 0
    for _ in range(hh): total += hundred_bundle(f, x, y0, h); x += 72
    for _ in range(t): total += ten_bundle(f, x, y0, h); x += 22
    x += 6 if o else 0
    for _ in range(o): stick(f, x, y0, h); total += 1; x += 9
    assert total == n, (total, n)
    return total, x

# ---------------------------------------------------------------- snakes and ladders
SNAKES = {99: 53, 90: 66, 61: 36, 30: 8, 25: 2}
LADDERS = {13: 50, 26: 65, 86: 96}
CELL = 52
COLS = ["#fff59d", "#f8bbd0", "#c5e1a5", "#bbdefb", "#ffcc80"]

def cell(n):
    """Row 0 is 1-10 left to right, row 1 is 11-20 right to left, and so on (zigzag)."""
    r, c = divmod(n - 1, 10)
    if r % 2: c = 9 - c
    return r, c

def centre(n):
    r, c = cell(n)
    return P(c * CELL + CELL / 2, r * CELL + CELL / 2)

def board(name, hide=()):
    f = Fig(name)
    seen = set()
    for n in range(1, 101):
        r, c = cell(n); seen.add((r, c))
        box(f, c * CELL, r * CELL, CELL, CELL, fill=COLS[(r + c) % 5], color="#9e9e9e")
    assert len(seen) == 100
    # zigzag checks: 1 and 20 are in the same column, 10 and 11 too, 100 is top left
    assert cell(1)[1] == cell(20)[1] and cell(10)[1] == cell(11)[1] and cell(100) == (9, 0)
    for bottom, top in LADDERS.items():
        assert top > bottom
        a, b = centre(bottom), centre(top)
        dx, dy = b[0] - a[0], b[1] - a[1]; L = (dx * dx + dy * dy) ** 0.5
        nx, ny = -dy / L * 7, dx / L * 7
        f.seg(P(a[0] + nx, a[1] + ny), P(b[0] + nx, b[1] + ny), color="#6d4c41", w=2.6)
        f.seg(P(a[0] - nx, a[1] - ny), P(b[0] - nx, b[1] - ny), color="#6d4c41", w=2.6)
        k = int(L // 14)
        for i in range(1, k):
            t = i / k; px, py = a[0] + dx * t, a[1] + dy * t
            f.seg(P(px + nx, py + ny), P(px - nx, py - ny), color="#6d4c41", w=2)
    for head, tail in SNAKES.items():
        assert tail < head
        a, b = centre(head), centre(tail)
        pts = []
        for i in range(41):
            t = i / 40
            x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
            wig = 9 * __import__("math").sin(t * 3 * 3.14159)
            pts.append(P(x + wig, y))
        for p, q in zip(pts, pts[1:]):
            f.seg(p, q, color="#c62828", w=5)
        blob(f, a, 8, 6, fill="#2e7d32", color="#1b5e20")
    for n in range(1, 101):          # numbers last, so no snake or ladder hides them
        r, c = cell(n)
        if n not in hide:
            box(f, c * CELL + 2, r * CELL + CELL - 21, 25, 17, fill="#ffffff", color="#ffffff")
            f.text(P(c * CELL + 15, r * CELL + CELL - 12), str(n), size=12, bold=True)
    return f

@fig
def snakes_board(): return board("snakes_board")

# ---------------------------------------------------------------- making 100
@fig
def make100_bundles():
    f = Fig("make100_bundles")
    for i, (a, b) in enumerate(((7, 3), (8, 2), (5, 5))):
        y = -i * 84
        f.label(P(-14, y + 25), "abc"[i] + ")", anchor="end", bold=True)
        x = 0
        for _ in range(a): ten_bundle(f, x, y, 50); x += 22
        x += 40
        for _ in range(b): ten_bundle(f, x, y, 50); x += 22
        assert (a + b) * 10 == 100
        f.label(P(x + 20, y + 25), f"{a * 10} and {b * 10} makes 100" if i == 0 else "__ and __ makes 100",
                anchor="start", color=GIVEN if i == 0 else ASK, bold=True)
    return f

def hop(nl, v1, v2, label, color=GIVEN, hmax=34):
    """A low arc from v1 to v2 (a squashed half-circle, at most hmax high), labelled on top."""
    import math
    x1, x2 = nl.x(v1), nl.x(v2); r = abs(x2 - x1) / 2; h = min(r, hmax)
    pts = [P((x1 + x2) / 2 - r * math.cos(math.pi * i / 30), nl.y + h * math.sin(math.pi * i / 30)) for i in range(31)]
    for p, q in zip(pts, pts[1:]): nl.f.seg(p, q, color=color, w=1.8)
    nl.f.seg(P(x2, nl.y), P(x2 - 4 if x2 > x1 else x2 + 4, nl.y + 7), color=color, w=1.8)
    nl.f.label(P((x1 + x2) / 2, nl.y + h + 10), label, color=color, size=13, bold=True)

def hops(name, a, b, step_small, step_big, jumps, start=None, labelled=None):
    f, nl = line(name, a, b, step_small, step_big, labelled=labelled)
    v = a if start is None else start
    for j in jumps:
        hop(nl, v, v + j, str(j)); v += j
    assert v == b, (name, v, b)
    return f, nl

@fig
def nl_65_35(): return hops("nl_65_35", 0, 100, 5, 10, (65, 35))[0]
@fig
def nl_100_ways():
    f, nl = line("nl_100_ways", 0, 100, 5, 10)
    v = 0
    for j in (40, 60): hop(nl, v, v + j, str(j)); v += j
    assert v == 100
    return f

@fig
def flower():
    """Petals of a flower: each petal's two numbers add up to 100 (blanks shown as ?)."""
    import math
    f = Fig("flower")
    pairs = [(45, 55), (30, None), (37, None), (None, 81), (None, 25), (60, None)]
    for i, (a, b) in enumerate(pairs):
        ang = math.radians(90 - i * 60)
        cx, cy = 92 * math.cos(ang), 92 * math.sin(ang)
        blob(f, P(cx, cy), 58, 34, math.degrees(ang), fill="#f8bbd0", color="#ad1457")
        txt = f"{a if a is not None else '?'} + {b if b is not None else '?'}"
        f.text(P(cx, cy), txt, size=14, bold=True, color=ASK if None in (a, b) else INK)
        if a is not None and b is not None: assert a + b == 100
    blob(f, P(0, 0), 34, 34, fill="#ce93d8", color="#6a1b9a")
    f.text(P(0, 0), "100", size=16, bold=True)
    return f

# ---------------------------------------------------------------- beyond 100
def stick_rows(name, nums, letters=True):
    f = Fig(name)
    for i, n in enumerate(nums):
        y = -i * 78
        if letters: f.label(P(-14, y + 25), f"({'abcdefgh'[i]})", anchor="end", bold=True)
        bundles(f, n, 0, y)
    return f

TABLE_ROWS = [133, 135, 131, 142, 104, 150, 120]
@fig
def sticks_123():
    f = Fig("sticks_123"); _, x = bundles(f, 123)
    f.label(P(0, 78), "1 hundred, 2 tens and 3 ones = 123", anchor="start", bold=True)
    return f
@fig
def sticks_table(): return stick_rows("sticks_table", TABLE_ROWS)

MATCH = [110, 100, 101, 140, 116]   # the order the pictures are drawn in, A to E
@fig
def sticks_match():
    f = Fig("sticks_match")
    for i, n in enumerate(MATCH):
        y = -i * 78
        f.label(P(-14, y + 25), "ABCDE"[i], anchor="end", bold=True)
        bundles(f, n, 0, y)
    return f

@fig
def sticks_53():
    f = Fig("sticks_53"); bundles(f, 53)
    f.label(P(0, 78), "5 tens and 3 ones = 53", anchor="start", bold=True)
    return f

@fig
def nl_100_110():
    f, nl = line("nl_100_110", 100, 110, 1, 1, labelled={100, 102, 104, 105, 108, 110}, blanks=(101, 103, 106, 107, 109))
    return f

@fig
def nl_100_150_blank():
    f, nl = line("nl_100_150_blank", 100, 150, 1, 10, labelled={100, 110, 120, 150}, blanks=(130, 140)); return f
@fig
def nl_100_150_marks():
    f, nl = line("nl_100_150_marks", 100, 150, 1, 10)
    for v, d in ((112, 0), (125, 0), (137, 0), (149, 0)): nl.mark(v, dy=d)
    return f

# ---------------------------------------------------------------- up to 200
@fig
def sticks_200():
    f = Fig("sticks_200"); bundles(f, 200)
    f.label(P(0, 78), "2 hundreds = 20 tens = 200", anchor="start", bold=True)
    return f
@fig
def nl_200_ways():
    f, nl = line("nl_200_ways", 0, 200, 10, 20)
    v = 0
    for j in (150, 50): hop(nl, v, v + j, str(j)); v += j
    assert v == 200
    return f
@fig
def nl_200_ways2():
    f, nl = line("nl_200_ways2", 0, 200, 10, 20)
    v = 0
    for j in (140, 60): hop(nl, v, v + j, str(j)); v += j
    assert v == 200
    return f

@fig
def jumps5(): return hops("jumps5", 100, 150, 1, 10, (5,) * 10)[0]
@fig
def jumps20(): return hops("jumps20", 100, 200, 5, 20, (20,) * 5)[0]

@fig
def sticks_114(): return stick_rows("sticks_114", [114], letters=False)
@fig
def sticks_154(): return stick_rows("sticks_154", [154], letters=False)

@fig
def nl_ex6a():
    f, nl = line("nl_ex6a", 100, 150, 1, 10)
    for v, d in ((109, 0), (112, 16), (124, 0), (134, 0), (146, 0)): nl.mark(v, dy=d)
    return f
@fig
def nl_ex6b():
    f, nl = line("nl_ex6b", 150, 200, 1, 10)
    for v, d in ((155, 0), (163, 0), (178, 0), (189, 0), (198, 0)): nl.mark(v, dy=d)
    return f
@fig
def nl_ex6c():
    f, nl = line("nl_ex6c", 100, 200, 2, 20)
    for v, d in ((125, 0), (142, 0), (153, 16), (174, 0), (199, 0)): nl.mark(v, dy=d)
    return f
@fig
def nl_170():
    f, nl = line("nl_170", 0, 200, 10, 20)
    v = 0
    for j in (100, 50, 20): hop(nl, v, v + j, str(j)); v += j
    assert v == 170
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
