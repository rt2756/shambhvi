"""Figures for class 5 maths Ch 1, We the Travellers - I. Every number on a picture is checked:
number lines place each mark at its value, the rabbit's jump counts are the distances to the two
round neighbours (and the nearer one is computed, not typed), the horse stables count the horses
on each side and in all, and Mira's subtraction chain is worked out by the script."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a"

def fmt(n):
    """Indian commas: 45867 -> 45,867 (numbers here are below one lakh)."""
    s = str(n)
    return s if len(s) <= 3 else s[:-3] + "," + s[-3:]

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=20):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill, color=color)

# ---------------------------------------------------------------- number lines
class NL:
    """A number line from a to b drawn `width` units long."""
    def __init__(self, f, a, b, width=600, y=0):
        self.f, self.a, self.b, self.w, self.y = f, a, b, width, y
        f.seg(P(-8, y), P(width + 8, y), w=2)
    def x(self, v):
        assert self.a <= v <= self.b, v
        return (v - self.a) / (self.b - self.a) * self.w
    def tick(self, v, label=True, big=False, size=12, color=INK):
        x = self.x(v); h = 8 if big else 5
        self.f.seg(P(x, self.y - h), P(x, self.y + h), w=1.8 if big else 1.2)
        if label: self.f.text(P(x, self.y - 24), fmt(v), size=size, color=color, bold=big)
    def mark(self, v, label, color=ASK, up=True, size=12, dy=0):
        x = self.x(v)
        disc(self.f, P(x, self.y), 4.5, color, color=color)
        yy = self.y + (20 + dy if up else -40 - dy)
        self.f.label(P(x, yy), label, color=color, bold=True, size=size)
    def hop(self, v1, v2, label, color=GIVEN, h=None):
        """One curved arrow from v1 to v2 with a label above it (a group of jumps)."""
        x1, x2 = self.x(v1), self.x(v2)
        c = P((x1 + x2) / 2, self.y); r = abs(x2 - x1) / 2
        self.f.carc(c, r, 0, 180, color=color, w=1.8)
        self.f.label(P(c[0], self.y + r + 8), label, color=color, size=12, bold=True)


def rabbit(name, pos, step, title):
    """Rabbit at pos; food at the two neighbouring multiples of `step`. Returns the nearer one."""
    lo = pos // step * step; hi = lo + step
    back, fwd = pos - lo, hi - pos
    near = lo if back < fwd else hi
    f = Fig(name)
    nl = NL(f, lo, hi, width=560)
    sub = step // 10
    for v in range(lo, hi + 1, sub):
        nl.tick(v, label=v in (lo, hi, lo + step // 2), big=v in (lo, hi), color=HELP if v == lo + step // 2 else INK)
    nl.mark(pos, f"rabbit {fmt(pos)}", up=False, dy=8)
    nl.hop(pos, lo, f"{back} back", color=ANS if near == lo else HELP)
    nl.hop(pos, hi, f"{fwd} forward", color=ANS if near == hi else HELP)
    f.label(P(0, -78), title + f"  →  nearest is {fmt(near)}", anchor="start", size=13, color=INK, bold=True)
    return f, near, back, fwd

@fig
def rabbit_ten():
    f, near, b, fw = rabbit("rabbit_ten", 2346, 10, "Neighbouring tens of 2,346")
    assert (near, b, fw) == (2350, 6, 4)
    return f

@fig
def rabbit_hundred():
    f, near, b, fw = rabbit("rabbit_hundred", 2346, 100, "Neighbouring hundreds of 2,346")
    assert (near, b, fw) == (2300, 46, 54)
    return f

@fig
def rabbit_thousand():
    f, near, b, fw = rabbit("rabbit_thousand", 2346, 1000, "Neighbouring thousands of 2,346")
    assert (near, b, fw) == (2000, 346, 654)
    return f

@fig
def halfway():
    """Why the halfway digit decides: 4,017 lies in the lower half between 4,000 and 5,000."""
    f = Fig("halfway")
    nl = NL(f, 4000, 5000, width=560)
    for v in range(4000, 5001, 100):
        nl.tick(v, label=v in (4000, 4500, 5000), big=v in (4000, 5000))
    f.poly([P(0, 10), P(nl.x(4500), 10), P(nl.x(4500), 16), P(0, 16)], fill=GREEN, color=GREEN)
    f.poly([P(nl.x(4500), 10), P(560, 10), P(560, 16), P(nl.x(4500), 16)], fill=ORANGE, color=ORANGE)
    f.label(P(nl.x(4250), 30), "hundreds digit 0-4: round DOWN to 4,000", size=12, color=ANS)
    f.label(P(nl.x(4750), 30), "hundreds digit 5-9: round UP to 5,000", size=12, color="#e65100")
    for v, up in ((4017, False), (4499, False), (4500, True), (4800, True)):
        assert (v - 4000 >= 500) == up
    nl.mark(4017, "4,017", up=False, color=GIVEN, dy=14)
    nl.mark(4800, "4,800", up=False, color=GIVEN, dy=14)
    return f


def line_with(name, a, b, step, values, label_every=None, width=640):
    f = Fig(name)
    nl = NL(f, a, b, width=width)
    for v in range(a, b + 1, step):
        nl.tick(v, label=(label_every is None or (v - a) % label_every == 0), big=True, size=11)
    for i, v in enumerate(sorted(values)):
        nl.mark(v, fmt(v), up=True, dy=(i % 2) * 18, size=11)
    return f

@fig
def order_line_q():
    f = Fig("order_line_q")
    nl = NL(f, 0, 80000, width=640)
    for v in range(0, 80001, 20000): nl.tick(v, big=True, size=11)
    for v in range(0, 80001, 10000): nl.tick(v, label=False)
    return f

@fig
def order_line_ans():
    vals = [40347, 34407, 40473, 34740, 73404, 74430, 47340, 18926]
    f = Fig("order_line_ans")
    nl = NL(f, 0, 80000, width=640)
    for v in range(0, 80001, 10000): nl.tick(v, big=v % 20000 == 0, size=11, label=v % 20000 == 0)
    s = sorted(vals)
    assert s == [18926, 34407, 34740, 40347, 40473, 47340, 73404, 74430]
    place = {18926: (0, "middle"), 34407: (1, "end"), 34740: (1, "start"), 40347: (2, "end"), 40473: (2, "start"),
             47340: (0, "middle"), 73404: (1, "end"), 74430: (1, "start")}
    for v in s:
        x = nl.x(v)
        disc(f, P(x, 0), 4, ASK, color=ASK)
        lev, anc = place[v]
        y = 26 + lev * 22
        f.seg(P(x, 5), P(x, y - 8), color=HELP, w=1)
        f.label(P(x + {"end": -2, "start": 2, "middle": 0}[anc], y), fmt(v), size=11, color=ASK, bold=True, anchor=anc)
    return f

@fig
def fives_line():
    f = Fig("fives_line")
    nl = NL(f, 0, 50000, width=640)
    for v in range(5000, 50001, 5000): nl.tick(v, size=10, big=v in (5000, 10000, 50000))
    nl.mark(9990, "9,990", up=True, size=11)
    nl.mark(49014, "49,014", up=True, size=11)
    assert nl.x(9990) < nl.x(10000) and nl.x(49014) < nl.x(50000)
    return f

# ---------------------------------------------------------------- place value
@fig
def place_value_tokens():
    """45,867 as tokens: 4 ten-thousands, 5 thousands, 8 hundreds, 6 tens, 7 ones."""
    f = Fig("place_value_tokens")
    parts = [(10000, 4, BLUE), (1000, 5, GREEN), (100, 8, YELLOW), (10, 6, ORANGE), (1, 7, PINK)]
    total = 0
    for col, (val, n, fill) in enumerate(parts):
        x = col * 110
        f.label(P(x + 45, 18), ["TTh", "Th", "H", "T", "O"][col], bold=True, size=13)
        for k in range(n):
            box(f, x, -k * 24 - 10, 90, 20, fill=fill)
            f.text(P(x + 45, -k * 24), fmt(val), size=11)
            total += val
        f.label(P(x + 45, -8 * 24 - 20), f"{n} × {fmt(val)}", size=12, color=GIVEN, bold=True)
    assert total == 45867
    f.label(P(0, -8 * 24 - 50), "40,000 + 5,000 + 800 + 60 + 7 = 45,867", anchor="start", size=13, color=ANS, bold=True)
    return f

# ---------------------------------------------------------------- Mira's puzzle
def mira_step(n):
    a, b = divmod(n, 10)
    return abs((10 * a + b) - (10 * b + a))

@fig
def mira_chain():
    """Where each first difference leads: 9 x (difference of the digits)."""
    f = Fig("mira_chain")
    pos = {81: (0, 80), 18: (0, 0), 63: (130, 40), 36: (130, 110), 27: (260, 60), 72: (260, -20), 45: (390, 40), 54: (390, 110), 9: (520, 60)}
    edges = []
    for n in pos:
        if n >= 10:
            m = mira_step(n); assert m in pos, (n, m); edges.append((n, m))
    for n, m in edges:
        p, q = pos[n], pos[m]
        a = dirto(p, q)
        s, e = along(p, a, 22), along(q, a + 180, 24)
        f.seg(s, e, color=HELP, w=1.6)
        for sgn in (1, -1): f.seg(along(e, a + 180 + 28 * sgn, 9), e, color=HELP, w=1.6)
    steps = {9: 0}
    for n in sorted(pos, key=lambda n: 0 if n < 10 else 1):
        pass
    def depth(n): return 0 if n < 10 else 1 + depth(mira_step(n))
    for n, p in pos.items():
        disc(f, p, 19, GREEN if n == 9 else YELLOW)
        f.text(add(p, (0, -5)), str(n), bold=True, size=14)
    # digit differences that start at each node (first difference = 9 x d)
    for d in range(1, 10):
        assert 9 * d in pos
        p = pos[9 * d]
        f.label(add(p, (0, -36)), f"d = {d}", size=11, color=GIVEN)
    assert [depth(9 * d) for d in range(1, 10)] == [0, 4, 2, 3, 1, 1, 3, 2, 4]
    f.label(P(-20, -70), "d = difference of the two digits; first answer = 9 × d; arrows = the next subtraction", anchor="start", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- King's horses
CELLS = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3), (2, 3), (1, 3), (0, 3), (0, 2), (0, 1)]

def stable(name, grid, title):
    """grid: dict (col, row) -> horses, row 0 at the top. Checks every side and the total."""
    f = Fig(name)
    s = 56
    for (c, r) in CELLS:
        x, y = c * s, -r * s
        box(f, x, y - s, s, s, fill=PINK)
        n = grid.get((c, r), 0)
        pts = {0: [], 1: [(0, 0)], 2: [(-10, 6), (10, -6)], 3: [(-10, 8), (10, 8), (0, -10)],
               4: [(-10, 10), (10, 10), (-10, -10), (10, -10)], 5: [(-12, 12), (12, 12), (0, 0), (-12, -12), (12, -12)]}[n]
        for dx, dy in pts:
            disc(f, P(x + s / 2 + dx, y - s / 2 + dy), 7, RED)
    sides = {
        "top": sum(grid.get((c, 0), 0) for c in range(4)), "bottom": sum(grid.get((c, 3), 0) for c in range(4)),
        "left": sum(grid.get((0, r), 0) for r in range(4)), "right": sum(grid.get((3, r), 0) for r in range(4)),
    }
    total = sum(grid.values())
    f.label(P(2 * s, 22), title, size=13, bold=True)
    f.label(P(2 * s, -4 * s - 20), f"each side {sides['top']}, but {total} horses in all", size=12, color=ASK, bold=True)
    return f, sides, total

@fig
def horses19():
    g = {(0, 0): 1, (1, 0): 2, (2, 0): 2, (3, 0): 0, (0, 1): 1, (3, 1): 2, (0, 2): 3, (3, 2): 3,
         (0, 3): 0, (1, 3): 2, (2, 3): 3, (3, 3): 0}
    f, sides, total = stable("horses19", g, "The caretaker's stable")
    assert set(sides.values()) == {5} and total == 19
    return f

@fig
def horses18():
    g = {(0, 0): 1, (1, 0): 2, (2, 0): 2, (3, 0): 0, (0, 1): 2, (3, 1): 2, (0, 2): 2, (3, 2): 2,
         (0, 3): 0, (1, 3): 2, (2, 3): 2, (3, 3): 1}
    f, sides, total = stable("horses18", g, "18 horses, 5 on each side")
    assert set(sides.values()) == {5} and total == 18
    return f

@fig
def horses10():
    g = {(0, 0): 5, (3, 3): 5}
    f, sides, total = stable("horses10", g, "Only 10 horses, still 5 on each side")
    assert set(sides.values()) == {5} and total == 10
    # no arrangement with 5 on each side can have fewer: total = 20 - (sum of corners), corners <= 10
    best = 99
    import itertools
    for tl, tr, bl, br in itertools.product(range(6), repeat=4):
        e = [5 - tl - tr, 5 - bl - br, 5 - tl - bl, 5 - tr - br]
        if min(e) >= 0: best = min(best, tl + tr + bl + br + sum(e))
    assert best == 10
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
