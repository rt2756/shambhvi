"""Figures for class 10 maths Ch 3, Pair of Linear Equations in Two Variables. Each line is drawn
from its equation ax + by + c = 0; every marked point is asserted (with exact Fractions) to lie on the
lines it is drawn on, every solution point is asserted to satisfy both equations, and parallel /
coincident pairs are asserted from the ratios a1/a2, b1/b2, c1/c2."""
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class10_math_2 import Graph, fmt, COLS

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def on(eq, p):
    a, b, c = map(Fr, eq); return a * Fr(p[0]) + b * Fr(p[1]) + c == 0

def solve(e1, e2):
    a1, b1, c1 = map(Fr, e1); a2, b2, c2 = map(Fr, e2)
    d = a1 * b2 - a2 * b1
    assert d != 0
    return ((b1 * c2 - b2 * c1) / d, (c1 * a2 - c2 * a1) / d)

def kind(e1, e2):
    a1, b1, c1 = map(Fr, e1); a2, b2, c2 = map(Fr, e2)
    if a1 * b2 != a2 * b1: return "intersect"
    return "coincide" if a1 * c2 == a2 * c1 and b1 * c2 == b2 * c1 else "parallel"

def eqtext(eq, form="std"):
    a, b, c = eq
    def term(k, v, first):
        if k == 0: return ""
        s = "−" if k < 0 else ("" if first else "+")
        k = abs(k); kk = "" if (k == 1 and v) else fmt(k)
        return (f"{s} " if not first else s) + f"{kk}{v}" + " "
    out = term(a, "x", True) + term(b, "y", a == 0)
    return out.strip() + f" = {fmt(-c)}"

def draw(g, eq, color, label=None, at=None, dy=0.4, anchor="start", w=2.4, dash=None):
    a, b, c = map(Fr, eq)
    if b == 0:
        x = -c / a; x0, x1, y0, y1 = g.box
        g.f.seg(g.P(x, y0), g.P(x, y1), color=color, w=w, dash=dash)
        if label: g.f.label(g.P(x, y1 - 0.5), label, size=12, bold=True, color=color, anchor=anchor)
        return
    fn = lambda x: float((-c - a * Fr(x)) / b) if isinstance(x, Fr) else (-float(c) - float(a) * x) / float(b)
    x0, x1, y0, y1 = g.box; pts = []
    for x in (x0, x1): pts.append((x, fn(x)))
    for y in (y0, y1):
        if a: pts.append(((float(-c) - float(b) * y) / float(a), y))
    ins = sorted(p for p in pts if x0 - 1e-9 <= p[0] <= x1 + 1e-9 and y0 - 1e-9 <= p[1] <= y1 + 1e-9)
    g.f.seg(g.P(*ins[0]), g.P(*ins[-1]), color=color, w=w, dash=dash)
    if label:
        x = at if at is not None else g.box[1] - 1
        x0, x1, y0, y1 = g.box; mid = (x0 + x1) / 2
        for k in range(200):       # slide the label along the line until it sits inside the window
            xx = x + (mid - x) * k / 200
            if y0 + 0.08 * (y1 - y0) <= fn(xx) + dy <= y1 - 0.08 * (y1 - y0): x = xx; break
        g.f.label(g.P(x + 0.2, fn(x) + dy), label, size=12, bold=True, color=color, anchor=anchor)

def point(g, p, eqs, text=None, color=INK, dx=8, dy=8, anchor="start"):
    for e in eqs: assert on(e, p), (e, p)
    g.f.dot(g.P(*p), color=color)
    t = text if text is not None else f"({fmt(p[0])}, {fmt(p[1])})"
    if t: g.f.label(add(g.P(*p), (dx, dy)), t, size=12, bold=True, color=color, anchor=anchor)

def pair_fig(name, e1, e2, box, k=22, at=(None, None), dys=(0.4, 0.4), anchors=("start", "start"), sol_dx=8, sol_dy=8, sol_anchor="start", extra=(), title=None, ky=None, xstep=1, ystep=1):
    f = Fig(name); x0, x1, y0, y1 = box
    g = Graph(f, x0, x1, y0, y1, kx=k, ky=ky or k, xstep=xstep, ystep=ystep, title=title)
    draw(g, e1, COLS[0], eqtext(e1), at=at[0], dy=dys[0], anchor=anchors[0])
    draw(g, e2, COLS[1], eqtext(e2), at=at[1], dy=dys[1], anchor=anchors[1])
    kd = kind(e1, e2)
    if kd == "intersect":
        s = solve(e1, e2); point(g, s, [e1, e2], color=ANS, dx=sol_dx, dy=sol_dy, anchor=sol_anchor)
    for p, eqs, t, dx, dy, an in extra: point(g, p, eqs, t, dx=dx, dy=dy, anchor=an)
    return f, kd

# ---------------------------------------------------------------- 3.1 and 3.2
@fig
def akhila():
    f, kd = pair_fig("akhila", (1, -2, 0), (3, 4, -20), (-1, 8, -2, 6), at=(6.2, 0.6), dys=(0.5, 0.4),
                     title="Rides x, Hoopla games y")
    assert kd == "intersect" and solve((1, -2, 0), (3, 4, -20)) == (4, 2)
    return f

@fig
def three_kinds():
    f = Fig("three_kinds"); W = 250
    pairs = [((1, -2, 0), (3, 4, -20), "intersect", "Intersecting: one solution"),
             ((2, 3, -9), (4, 6, -18), "coincide", "Coincident: infinitely many"),
             ((1, 2, -4), (2, 4, -12), "parallel", "Parallel: no solution")]
    for i, (e1, e2, want, name) in enumerate(pairs):
        g = Graph(f, -1, 7, -2, 6, kx=24, ky=24, ox=i * W, labels=False)
        assert kind(e1, e2) == want
        draw(g, e1, COLS[0], w=4.5 if want == "coincide" else 2.4)
        draw(g, e2, COLS[1], dash="7 6" if want == "coincide" else None)
        if want == "intersect": point(g, solve(e1, e2), [e1, e2], "", color=ANS)
        f.label(P(i * W + 72, -2.8 * 24 - 8), eqtext(e1), size=12, bold=True, color=COLS[0])
        f.label(P(i * W + 72, -2.8 * 24 - 28), eqtext(e2), size=12, bold=True, color=COLS[1])
        f.label(P(i * W + 72, 6.6 * 24), name, size=13, bold=True)
    return f

@fig
def example_x3y_2x3y():
    e1, e2 = (1, 3, -6), (2, -3, -12)
    f, kd = pair_fig("example_x3y_2x3y", e1, e2, (-2, 8, -6, 4), at=(-1.8, 5.5), dys=(0.5, -0.9),
                     sol_dx=10, sol_dy=-32,
                     extra=[((0, 2), [e1], "A(0, 2)", 8, 6, "start"), ((0, -4), [e2], "P(0, −4)", 8, -14, "start"),
                            ((3, -2), [e2], "Q(3, −2)", 8, -16, "start")])
    assert solve(e1, e2) == (6, 0)
    return f

@fig
def champa():
    e1, e2 = (2, -1, -2), (4, -1, -4)
    f, kd = pair_fig("champa", e1, e2, (-2, 4, -6, 6), k=32, at=(3.0, 1.9), dys=(-0.3, 0.2), anchors=("start", "end"),
                     sol_dx=14, sol_dy=-26, title="pants x, skirts y")
    assert solve(e1, e2) == (1, 0)
    return f

@fig
def aftab():
    e1, e2 = (-7, 1, 42), (-3, 1, -6)          # in (t, s): s − 7t + 42 = 0, s − 3t − 6 = 0
    f = Fig("aftab"); g = Graph(f, 0, 16, 0, 60, kx=18, ky=4, xstep=2, ystep=10, title="t = daughter's age, s = Aftab's age")
    for e, col, lab, at, dy in ((e1, COLS[0], "s − 7t + 42 = 0", 14.5, -4), (e2, COLS[1], "s − 3t = 6", 1, 6)):
        draw(g, e, col, None)
        a, b, c = e; y = (-c - a * Fr(at)) / b
        g.f.label(g.P(at, y + dy), lab, size=12, bold=True, color=col, anchor="end" if at > 8 else "start")
    s = solve(e1, e2); assert s == (12, 42)
    point(g, s, [e1, e2], "(12, 42)", color=ANS, dx=-10, dy=8, anchor="end")
    return f

# ---------------------------------------------------------------- answers
@fig
def quiz():
    e1, e2 = (1, 1, -10), (1, -1, -4)
    f, kd = pair_fig("quiz", e1, e2, (-1, 11, -6, 11), k=20, at=(0.5, 8.6), dys=(0.6, 0.8), anchors=("start", "end"),
                     title="x = girls, y = boys")
    assert solve(e1, e2) == (7, 3)
    return f

@fig
def pencils():
    e1, e2 = (5, 7, -50), (7, 5, -46)
    f, kd = pair_fig("pencils", e1, e2, (-1, 10, -1, 10), k=22, at=(0.2, 6.6), dys=(0.4, 0.4), anchors=("start", "end"),
                     title="x = pencil (₹), y = pen (₹)")
    assert solve(e1, e2) == (3, 5)
    return f

@fig
def q4_i():
    e1, e2 = (1, 1, -5), (2, 2, -10)
    f = Fig("q4_i"); g = Graph(f, -1, 6, -1, 6, kx=24, ky=24)
    assert kind(e1, e2) == "coincide"
    draw(g, e1, COLS[0], w=4.5); draw(g, e2, COLS[1], dash="7 6")
    for p in ((0, 5), (2, 3), (5, 0)): point(g, p, [e1, e2])
    f.label(g.P(2.5, -2.3), "x + y = 5 and 2x + 2y = 10: the same line", size=12, bold=True, color=ANS)
    return f

@fig
def q4_ii():
    f, kd = pair_fig("q4_ii", (1, -1, -8), (3, -3, -16), (-1, 10, -9, 3), k=20, at=(1.8, 6.5), dys=(-1.2, 0.5),
                     anchors=("start", "end"))
    assert kd == "parallel"
    return f

@fig
def q4_iii():
    e1, e2 = (2, 1, -6), (4, -2, -4)
    f, kd = pair_fig("q4_iii", e1, e2, (-1, 5, -3, 7), k=24, at=(0.2, 3.6), dys=(0.6, 0.6), anchors=("start", "end"),
                     sol_dx=10, sol_dy=-6)
    assert solve(e1, e2) == (2, 2)
    return f

@fig
def q4_iv():
    f, kd = pair_fig("q4_iv", (2, -2, -2), (4, -4, -5), (-1, 6, -3, 5), k=24, at=(3.6, 0.8), dys=(0.6, -1.0),
                     anchors=("end", "start"))
    assert kd == "parallel"
    return f

@fig
def garden():
    e1, e2 = (1, 1, -36), (1, -1, -4)
    f, kd = pair_fig("garden", e1, e2, (0, 40, -4, 40), k=8, xstep=4, ystep=4, at=(2, 33), dys=(1, 1.5), anchors=("start", "end"),
                     title="x = length (m), y = width (m)")
    assert solve(e1, e2) == (20, 16)
    return f

@fig
def q6_lines():
    f = Fig("q6_lines"); base = (2, 3, -8); W = 230
    others = [((3, -2, -1), "intersecting"), ((2, 3, -12), "parallel"), ((4, 6, -16), "coincident")]
    for i, (e, name) in enumerate(others):
        g = Graph(f, -1, 6, -2, 5, kx=24, ky=24, ox=i * W, labels=False)
        want = {"intersecting": "intersect", "parallel": "parallel", "coincident": "coincide"}[name]
        assert kind(base, e) == want
        draw(g, base, COLS[0], w=4.5 if want == "coincide" else 2.4)
        draw(g, e, COLS[1], dash="7 6" if want == "coincide" else None)
        if want == "intersect": point(g, solve(base, e), [base, e], color=ANS, dx=8, dy=6)
        f.label(P(i * W + 60, -2.9 * 24 - 8), eqtext(base), size=12, bold=True, color=COLS[0])
        f.label(P(i * W + 60, -2.9 * 24 - 28), eqtext(e), size=12, bold=True, color=COLS[1])
        f.label(P(i * W + 60, 5.6 * 24), f"({'i ii iii'.split()[i]}) {name}", size=13, bold=True)
    return f

@fig
def triangle_q7():
    e1, e2 = (1, -1, 1), (3, 2, -12)
    f = Fig("triangle_q7"); g = Graph(f, -3, 6, -2, 6, kx=26, ky=26)
    A, B = (Fr(-1), Fr(0)), (Fr(4), Fr(0)); C = solve(e1, e2)
    assert C == (2, 3) and on(e1, A) and on(e2, B)
    f.poly([g.P(*A), g.P(*B), g.P(*C)], fill="#c8e6c9", color=ANS)
    draw(g, e1, COLS[0], eqtext(e1), at=4.2, dy=-0.2, anchor="start")
    draw(g, e2, COLS[1], eqtext(e2), at=4.6, dy=-1.6, anchor="start")
    point(g, A, [e1, (0, 1, 0)], "(−1, 0)", color=ANS, dx=-6, dy=-18, anchor="end")
    point(g, B, [e2, (0, 1, 0)], "(4, 0)", color=ANS, dx=6, dy=-18)
    point(g, C, [e1, e2], "(2, 3)", color=ANS, dx=-8, dy=8, anchor="end")
    return f

@fig
def rails():
    f, kd = pair_fig("rails", (1, 2, -4), (2, 4, -12), (-1, 8, -1, 5), k=24, at=(-0.8, 0.5), dys=(0.4, 0.6),
                     title="The rails never meet")
    assert kd == "parallel"
    return f

# ---------------------------------------------------------------- elimination examples and exercise answers
@fig
def incomes():
    e1, e2 = (9, -4, -2), (7, -3, -2)          # in thousands of rupees
    f, kd = pair_fig("incomes", e1, e2, (0, 5, 0, 8), k=26, at=(0.6, 2.6), dys=(0.2, 0.9), anchors=("start", "end"),
                     sol_dx=10, sol_dy=-4, title="x, y in thousands of ₹")
    assert solve(e1, e2) == (2, 4)
    return f

@fig
def no_solution_2x3y():
    f, kd = pair_fig("no_solution_2x3y", (2, 3, -8), (4, 6, -7), (-1, 5, -1, 4), k=28, at=(-0.9, 1.6), dys=(0.6, -0.9))
    assert kd == "parallel"
    return f

@fig
def digits():
    f = Fig("digits"); g = Graph(f, 0, 7, 0, 7, kx=26, ky=26, title="x = tens digit, y = units digit")
    e0, e1, e2 = (1, 1, -6), (1, -1, -2), (-1, 1, -2)
    draw(g, e0, COLS[0], eqtext(e0), at=5.2, dy=0.4)
    draw(g, e1, COLS[1], eqtext(e1), at=5.6, dy=-1.0)
    draw(g, e2, COLS[2], "y − x = 2", at=3.6, dy=0.3, anchor="end")
    for p, t in ((solve(e0, e1), "(4, 2): 42"), (solve(e0, e2), "(2, 4): 24")):
        point(g, p, [e0], t, color=ANS, dx=10, dy=4)
    return f

EX = [("ex_q1_i", (1, 1, -5), (2, -3, -4), (-1, 6, -3, 6), 26, (19 / 5, 6 / 5)),
      ("ex_q1_ii", (3, 4, -10), (2, -2, -2), (-1, 5, -2, 4), 30, (2, 1)),
      ("ex_q1_iii", (3, -5, -4), (9, -2, -7), (-2, 3, -3, 2), 40, (9 / 13, -5 / 13)),
      ("ex_q1_iv", (3, 4, 6), (3, -1, -9), (-2, 5, -6, 2), 26, (2, -3)),
      ("ex_q2_i", (1, -1, 2), (2, -1, -1), (-1, 6, -1, 8), 24, (3, 5)),
      ("ex_q2_iii", (1, 1, -9), (8, -1, 0), (-1, 10, -1, 10), 20, (1, 8))]
for _n, _e1, _e2, _box, _k, _s in EX:
    def _make(n=_n, e1=_e1, e2=_e2, box=_box, k=_k, sv=_s):
        f, kd = pair_fig(n, e1, e2, box, k=k, at=(box[0] + 0.2, box[1] - 1.6), dys=(0.4, 0.4), anchors=("start", "end"),
                         sol_dx=10, sol_dy=6)
        s = solve(e1, e2); assert abs(float(s[0]) - sv[0]) < 1e-12 and abs(float(s[1]) - sv[1]) < 1e-12
        return f
    fig(_make)

@fig
def ex_q2_ii():
    e1, e2 = (1, -3, 10), (1, -2, -10)
    f, kd = pair_fig("ex_q2_ii", e1, e2, (0, 60, 0, 40), k=5, xstep=10, ystep=10, at=(5, 25), dys=(-6, 6), anchors=("start", "start"),
                     sol_dx=-8, sol_dy=8, sol_anchor="end", title="x = Nuri's age, y = Sonu's age")
    assert solve(e1, e2) == (50, 20)
    return f

@fig
def ex_q2_iv():
    e1, e2 = (1, 1, -25), (1, 2, -40)
    f, kd = pair_fig("ex_q2_iv", e1, e2, (0, 40, 0, 30), k=8, xstep=5, ystep=5, at=(1, 30), dys=(-8, -2), anchors=("start", "end"),
                     sol_dx=10, sol_dy=6, title="x = ₹50 notes, y = ₹100 notes")
    assert solve(e1, e2) == (10, 15)
    return f

@fig
def ex_q2_v():
    e1, e2 = (1, 4, -27), (1, 2, -21)
    f, kd = pair_fig("ex_q2_v", e1, e2, (0, 30, 0, 12), k=10, xstep=5, ystep=2, at=(1, 25), dys=(0.6, -1.6), anchors=("start", "end"),
                     sol_dx=8, sol_dy=8, title="x = fixed charge (₹), y = per extra day (₹)")
    assert solve(e1, e2) == (15, 3)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
