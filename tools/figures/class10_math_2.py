"""Figures for class 10 maths Ch 2, Polynomials. Every graph is sampled from its polynomial; every
marked zero is asserted to make the polynomial 0, and the number of zeroes in each "how many zeroes?"
panel is counted from the drawn curve (sign changes on a fine grid plus checked touching points) and
asserted against the answer in the notes."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

COLS = ["#1e88e5", "#e53935", "#43a047", "#8e24aa", "#fb8c00", "#00897b"]

def fmt(v):
    v = Fr(v)
    if v.denominator == 1: return str(v.numerator).replace("-", "−")
    return ("−" if v < 0 else "") + f"{abs(v.numerator)}/{v.denominator}"

class Graph:
    """Axes and grid in a window [x0, x1] × [y0, y1]; kx, ky pixels per unit; ox, oy shift the panel."""
    def __init__(self, f, x0, x1, y0, y1, kx=22, ky=22, ox=0, oy=0, xstep=1, ystep=1, labels=True, title=None):
        self.f, self.box, self.kx, self.ky, self.ox, self.oy = f, (x0, x1, y0, y1), kx, ky, ox, oy
        x = x0
        while x <= x1 + 1e-9:
            f.seg(self.P(x, y0), self.P(x, y1), color="#eceff1", w=1); x += xstep
        y = y0
        while y <= y1 + 1e-9:
            f.seg(self.P(x0, y), self.P(x1, y), color="#eceff1", w=1); y += ystep
        if y0 <= 0 <= y1: f.seg(self.P(x0, 0), self.P(x1, 0), w=1.6)
        if x0 <= 0 <= x1: f.seg(self.P(0, y0), self.P(0, y1), w=1.6)
        if labels:
            x = x0
            while x <= x1 + 1e-9:
                if abs(x) > 1e-9 and y0 <= 0 <= y1 and round(x / xstep) % 1 == 0:
                    f.text(add(self.P(x, 0), (0, -14)), fmt(Fr(x).limit_denominator(4)), size=10, color=HELP)
                x += xstep
            y = y0
            while y <= y1 + 1e-9:
                if abs(y) > 1e-9 and x0 <= 0 <= x1:
                    f.text(add(self.P(0, y), (-5, -4)), fmt(Fr(y).limit_denominator(4)), size=10, color=HELP, anchor="end")
                y += ystep
        f.text(add(self.P(x1, 0), (10, -4)), "x", size=12, bold=True)
        f.text(add(self.P(0, y1), (0, 8)), "y", size=12, bold=True)
        if title: f.label(P((self.P(x0, 0)[0] + self.P(x1, 0)[0]) / 2, self.P(0, y0)[1] - 22), title, size=13, bold=True)
    def P(self, x, y): return P(self.ox + float(x) * self.kx, self.oy + float(y) * self.ky)
    def curve(self, fn, color=COLS[0], w=2.4, n=600):
        x0, x1, y0, y1 = self.box; prev = None
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n; y = fn(x)
            cur = (x, y) if y0 <= y <= y1 else None
            if prev and cur: self.f.seg(self.P(*prev), self.P(*cur), color=color, w=w)
            prev = cur
    def dot(self, x, y, text=None, color=ASK, dx=0, dy=12, anchor="middle", size=11):
        self.f.dot(self.P(x, y), color=color)
        if text: self.f.label(add(self.P(x, y), (dx, dy)), text, size=size, bold=True, color=color, anchor=anchor)

def poly(*cs):
    """Coefficients highest power first -> function."""
    return lambda x: sum(c * x ** (len(cs) - 1 - i) for i, c in enumerate(cs))

def crossings(fn, x0, x1, n=4000):
    """Midpoints of grid steps where the curve changes sign (grid offset so no point lands on a zero)."""
    xs = [x0 + (x1 - x0) * (i + 0.2718) / n for i in range(n)]
    return [(a + b) / 2 for a, b in zip(xs, xs[1:]) if fn(a) * fn(b) < 0]

def count_zeros(fn, x0, x1, touches=(), n=4000):
    """Zeroes of fn in (x0, x1) seen on the graph: sign changes plus listed touching points."""
    c = len(crossings(fn, x0, x1, n))
    for t in touches:
        assert abs(fn(t)) < 1e-9, t
        h = 1e-4; assert fn(t - h) * fn(t + h) > 0, t          # really a touch, not a crossing
    return c + len(touches)

# ---------------------------------------------------------------- 2.2 geometric meaning
@fig
def line_2x_3():
    f = Fig("line_2x_3"); g = Graph(f, -4, 3, -3, 8, title="y = 2x + 3")
    g.curve(lambda x: 2 * x + 3)
    for x in (-2, 2): g.dot(x, 2 * x + 3, f"({fmt(x)}, {fmt(2 * x + 3)})", color=COLS[0], dx=12 if x < 0 else -12, dy=-4, anchor="start" if x < 0 else "end")
    assert 2 * Fr(-3, 2) + 3 == 0
    g.dot(-1.5, 0, "(−3/2, 0)", dx=-8, dy=12, anchor="end")
    return f

@fig
def parabola_x2_3x_4():
    f = Fig("parabola_x2_3x_4"); p = poly(1, -3, -4)
    g = Graph(f, -3, 6, -7, 7, kx=26, ky=18, title="y = x² − 3x − 4")
    g.curve(p)
    for x in range(-2, 6):
        y = p(x); g.f.dot(g.P(x, y), color=COLS[0])
    for z in (-1, 4):
        assert p(z) == 0; g.dot(z, 0, f"{z}".replace("-", "−"), dy=12, dx=-10 if z < 0 else 10)
    return f

@fig
def quad_cases():
    """Three cases, each with an upward (a > 0) and a downward (a < 0) parabola."""
    f = Fig("quad_cases"); W = 190
    cases = [("Two zeroes", [poly(0.5, 0, -2), poly(-0.5, 0, 2)], [2, 2]),
             ("One zero (touches)", [lambda x: 0.6 * (x - 0.5) ** 2, lambda x: -0.6 * (x - 0.5) ** 2], [1, 1]),
             ("No zero", [poly(0.5, 0, 1), poly(-0.5, 0, -1)], [0, 0])]
    for i, (name, fns, want) in enumerate(cases):
        for j, (fn, w) in enumerate(zip(fns, want)):
            g = Graph(f, -3, 3, -3, 3, kx=24, ky=20, ox=i * W, oy=-j * 150, labels=False)
            g.curve(fn, color=COLS[0] if j == 0 else COLS[1])
            touches = [0.5] if i == 1 else []
            assert count_zeros(fn, -3, 3, touches) == w
            if i == 0:
                for z in (-2, 2): g.dot(z, 0, "A" if z < 0 else "A′", dy=12 if j == 0 else -22)
            if i == 1: g.dot(0.5, 0, "A", dy=12 if j == 0 else -22)
            f.label(g.P(0, 3.6 if j == 0 else -3.9), "a > 0 (opens up)" if j == 0 else "a < 0 (opens down)", size=11, color=HELP)
        f.label(P(i * W, 115), name, size=14, bold=True)
    return f

@fig
def cubic_x3_4x():
    f = Fig("cubic_x3_4x"); p = poly(1, 0, -4, 0)
    g = Graph(f, -3, 3, -5, 5, kx=34, ky=20, title="y = x³ − 4x")
    g.curve(p)
    for x in range(-2, 3): g.f.dot(g.P(x, p(x)), color=COLS[0])
    for z in (-2, 0, 2):
        assert p(z) == 0; g.dot(z, 0, fmt(z), dy=-24 if z else 12, dx=10 if z == 0 else 0)
    assert count_zeros(p, -3, 3) == 3
    return f

@fig
def cubic_x3_and_x3_x2():
    f = Fig("cubic_x3_and_x3_x2")
    g = Graph(f, -2, 2, -4, 4, kx=34, ky=20, title="y = x³")
    g.curve(poly(1, 0, 0, 0)); g.dot(0, 0, "0", dx=10, dy=8)
    g2 = Graph(f, -2, 2, -4, 4, kx=34, ky=20, ox=200, title="y = x³ − x²")
    p = poly(1, -1, 0, 0); g2.curve(p, color=COLS[1])
    assert count_zeros(p, -2, 2, touches=[0]) == 2 and p(1) == 0
    g2.dot(0, 0, "0", dx=-10, dy=8); g2.dot(1, 0, "1", dx=6, dy=-22)
    return f

# ---------------------------------------------------------------- how many zeroes? (our own graphs)
EXAMPLE = [  # (function, touching points, zeroes)
    (lambda x: 0.3 * (x + 2.5) * (x * x - 2 * x + 2), [], 1),
    (lambda x: -0.4 * (x + 2.5) * (x - 1.5), [], 2),
    (lambda x: 0.22 * (x + 3) * x * (x - 2.2), [], 3),
    (lambda x: x - 1, [], 1),
    (lambda x: 0.5 * (x - 1) ** 2, [1], 1),
    (lambda x: 0.07 * (x + 3.3) * (x + 1.2) * (x - 1) * (x - 3), [], 4),
]
EXERCISE = [
    (lambda x: 2 + 0 * x, [], 0),
    (lambda x: 0.25 * (x - 2) * (x * x + x + 1.5), [], 1),
    (lambda x: -0.2 * (x + 3) * (x + 0.8) * (x - 2.6), [], 3),
    (lambda x: 0.6 * (x + 3) * (x + 1), [], 2),
    (lambda x: -0.08 * (x + 3.3) * (x + 1) * (x - 1.2) * (x - 3.2), [], 4),
    (lambda x: -0.06 * x * x * (x + 3.4) * (x - 3.4), [0], 3),
]

def zero_panels(name, panels, marked=False):
    f = Fig(name); W, H = 200, 190
    for i, (fn, touches, want) in enumerate(panels):
        r, c = divmod(i, 3)
        g = Graph(f, -4, 4, -3, 3, kx=20, ky=20, ox=c * W, oy=-r * H, labels=False)
        g.curve(fn, color=COLS[0])
        assert count_zeros(fn, -4, 4, touches) == want, (name, i)
        if marked:
            zs = crossings(fn, -4, 4) + list(touches)
            for z in zs: g.dot(z, 0)
            f.label(g.P(0, -3.9), f"{'(' + 'i ii iii iv v vi'.split()[i] + ')'}  {want} zero{'es' if want != 1 else ''}", size=13, bold=True, color=ASK)
        else:
            f.label(g.P(0, -3.9), "(" + "i ii iii iv v vi".split()[i] + ")", size=13, bold=True)
    return f

@fig
def example_graphs(): return zero_panels("example_graphs", EXAMPLE)
@fig
def example_graphs_marked(): return zero_panels("example_graphs_marked", EXAMPLE, True)
@fig
def exercise_graphs(): return zero_panels("exercise_graphs", EXERCISE)
@fig
def exercise_graphs_marked(): return zero_panels("exercise_graphs_marked", EXERCISE, True)

# ---------------------------------------------------------------- 2.3 zeroes and coefficients
@fig
def sum_axis():
    """y = 2x² − 8x + 6: zeroes 1 and 3, the lowest point halfway at x = 2 = −b/(2a)."""
    f = Fig("sum_axis"); a, b, c = 2, -8, 6; p = poly(a, b, c)
    g = Graph(f, -1, 5, -3, 7, kx=34, ky=20, title="y = 2x² − 8x + 6")
    g.curve(p)
    for z in (1, 3): assert p(z) == 0; g.dot(z, 0, str(z), dy=12, dx=-10 if z == 1 else 10)
    m = Fr(-b, 2 * a); assert m == Fr(1 + 3, 2)
    f.seg(g.P(m, -3), g.P(m, 7), color=ANS, w=1.6, dash="6 4")
    g.dot(m, p(m), "lowest point (2, −2)", color=ANS, dy=-20)
    f.label(g.P(2.15, 5.2), "x = 2, halfway between the zeroes", size=11, bold=True, color=ANS, anchor="start")
    return f

@fig
def cubic_2x3():
    f = Fig("cubic_2x3"); p = poly(2, -5, -14, 8)
    g = Graph(f, -3, 5, -32, 24, kx=30, ky=4, ystep=8, title="y = 2x³ − 5x² − 14x + 8")
    g.curve(p)
    for z in (-2, Fr(1, 2), 4):
        assert p(z) == 0; g.dot(float(z), 0, fmt(z), dy=12 if z != 4 else -24, dx=10 if z == Fr(1, 2) else 0)
    assert count_zeros(p, -3, 5) == 3
    return f

# ---------------------------------------------------------------- answers to "find the zeroes"
def zero_graph(name, cs, zeros, x0, x1, y0, y1, ky, ystep, label, touch=False, kx=28, xstep=1):
    f = Fig(name); p = poly(*cs)
    g = Graph(f, x0, x1, y0, y1, kx=kx, ky=ky, xstep=xstep, ystep=ystep, title=label[0])
    g.curve(p)
    for z in zeros:
        assert abs(p(z)) < 1e-9, (name, z)
    assert count_zeros(p, x0, x1, [zeros[0]] if touch else []) == len(set(zeros))
    for k, z in enumerate(sorted(set(zeros))):
        g.dot(float(z), 0, fmt(z) if not isinstance(z, float) else label[1][k], dy=-22 if k % 2 else 12, dx=-8 if k == 0 else 8)
    return f

@fig
def zero_q1_i(): return zero_graph("zero_q1_i", (1, -2, -8), [-2, 4], -3, 5, -10, 8, 12, 2, ("y = x² − 2x − 8",))
@fig
def zero_q1_ii(): return zero_graph("zero_q1_ii", (4, -4, 1), [Fr(1, 2)], -1, 2, -1, 5, 28, 1, ("y = 4s² − 4s + 1",), touch=True)
@fig
def zero_q1_iii(): return zero_graph("zero_q1_iii", (6, -7, -3), [Fr(3, 2), Fr(-1, 3)], -2, 3, -6, 10, 13, 2, ("y = 6x² − 7x − 3",))
@fig
def zero_q1_iv(): return zero_graph("zero_q1_iv", (4, 8, 0), [-2, 0], -3, 1, -5, 12, 12, 2, ("y = 4u² + 8u",))
@fig
def zero_q1_v():
    r = math.sqrt(15)
    return zero_graph("zero_q1_v", (1, 0, -15), [-r, r], -5, 5, -16, 10, 7, 4, ("y = t² − 15", ["−√15", "√15"]))
@fig
def zero_q1_vi(): return zero_graph("zero_q1_vi", (3, -1, -4), [-1, Fr(4, 3)], -2, 3, -5, 12, 12, 2, ("y = 3x² − x − 4",))

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
