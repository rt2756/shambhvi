"""Figures for class 12 Maths Ch 4, Determinants -> assets/img/class12/math/4/*.svg

Areas, crossing points and determinants are computed here, and every printed number is compared with the computed one.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/4")


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def det2(a, b, c, d): return a*d - b*c
def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
def shoelace(P): return sum(p[0]*q[1] - q[0]*p[1] for p, q in zip(P, P[1:] + P[:1]))/2
def cross(l, m):
    """Crossing point of the lines (a, b, c): ax + by = c."""
    D = det2(l[0], l[1], m[0], m[1]); return (det2(l[2], l[1], m[2], m[1])/D, det2(l[0], l[2], m[0], m[2])/D)
def close(p, pts, color=GIVEN, w=2.4):
    for u, v in zip(pts, pts[1:] + pts[:1]): p.seg(u, v, color=color, w=w)
def rect(p, x0, y0, x1, y1, fill=None, color=INK, w=1.4):
    q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if fill: p.region(q, fill=fill, opacity=1)
    if w: close(p, q, color, w)


# ---------------------------------------------------------------- order 2: area with a sign
def para(name, u, v, label):
    s = (u[0] + v[0], u[1] + v[1]); d = det2(u[0], v[0], u[1], v[1]); assert d == label and abs(shoelace([(0, 0), u, s, v])) == abs(d)
    p = Plot(name, (-0.6, 4.7), (-0.6, 3.6), 42); p.axes(ticks=[1, 2, 3, 4], yticks=[1, 2, 3]); p.region([(0, 0), u, s, v], fill=FILL_BLUE if d > 0 else FILL_ORANGE)
    p.seg(u, s, color=HELP, w=1.6); p.seg(v, s, color=HELP, w=1.6); p.arrow((0, 0), u, color=GIVEN, w=2.6); p.arrow((0, 0), v, color=ASK, w=2.6)
    low, high = (u, v) if d > 0 else (v, u); p.angle((0, 0), low, high, None, r=36, color=ANS if d > 0 else ORANGE)
    t0 = math.atan2(low[1], low[0]); t1 = math.atan2(high[1], high[0]); r = 36/42; e = t1 if d > 0 else t0; k = -0.12 if d > 0 else 0.12
    p._head((r*math.cos(e + k), r*math.sin(e + k)), (r*math.cos(e), r*math.sin(e)), ANS if d > 0 else ORANGE)
    p.text(u, "column $1$", at="se" if d > 0 else "n", color=GIVEN, size=13); p.text(v, "column $2$", at="n" if d > 0 else "se", color=ASK, size=13)
    p.text((s[0]/2 + 0.15, s[1]/2 + 0.1), f"${abs(d)}$", bold=True); return p
fig("area", panels([para("a1", (3, 1), (1, 2), 5), para("a2", (1, 2), (3, 1), -5)], captions=["anticlockwise: $+5$", "clockwise: $-5$"]))

# ---------------------------------------------------------------- the six products, the board of signs, crossing out
p = Plot("six", (-0.4, 5.5), (-3.9, 0.9), 54); at = lambda i, j: (j + 0.5, -i - 0.5)
for X, s in ((-0.05, 0.15), (3.05, -0.15)): p.seg((X, 0.05), (X, -3.05), w=2)
seen = {}
for j in range(3):
    a, b = at(0, j), at(2, j + 2); p.seg((a[0] - 0.42, a[1] + 0.42), (b[0] + 0.42, b[1] - 0.42), color=GIVEN, w=1.8); p.text((b[0] + 0.5, b[1] - 0.5), "$+$", at="s", color=GIVEN)
    c, d = at(0, j + 2), at(2, j); p.seg((c[0] + 0.42, c[1] + 0.42), (d[0] - 0.42, d[1] - 0.42), color=ASK, w=1.8, dash=DASH); p.text((c[0] + 0.5, c[1] + 0.5), "$-$", at="n", color=ASK)
    seen[tuple((i, (j + i) % 3) for i in range(3))] = 1; seen[tuple((i, (j + 2 - i) % 3) for i in range(3))] = -1
from itertools import permutations
for q in permutations(range(3)):                                    # each line is one of the six products, with its right sign
    sign = (-1)**sum(q[x] > q[y] for x in range(3) for y in range(x + 1, 3)); assert seen[tuple(enumerate(q))] == sign
for i in range(3):
    for j in range(5): p.text(at(i, j), f"$a_{{{i+1}{j%3+1}}}$", color=INK if j < 3 else HELP)
fig("six", p)

p = Plot("signs", (-0.1, 3.1), (-3.1, 0.1), 46)
for i in range(3):
    for j in range(3):
        plus = (i + j) % 2 == 0; rect(p, j, -i - 1, j + 1, -i, fill=FILL_BLUE if plus else FILL_ORANGE); p.text(at(i, j), "$+$" if plus else "$-$", size=22, color=GIVEN if plus else ASK)
fig("signs", p)

N = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]; p = Plot("strike", (-0.3, 6.9), (-3.2, 0.2), 48)
for X, s in ((-0.1, 0), (3.1, 0)): p.seg((X, 0), (X, -3), w=2)
for i in range(3):
    for j in range(3):
        keep = i != 1 and j != 2
        if keep: rect(p, j + 0.1, -i - 0.9, j + 0.9, -i - 0.1, fill=FILL_GREEN, w=0)
        p.text(at(i, j), f"${N[i][j]}$", color=INK if keep else ASK if (i, j) == (1, 2) else HELP)
p.seg((0.05, -1.5), (2.95, -1.5), color=ASK, w=2); p.seg((2.5, -0.05), (2.5, -2.95), color=ASK, w=2)
assert det2(1, 2, 7, 8) == -6; p.text((3.6, -1.1), "$M_{23} = 1 \\times 8 - 2 \\times 7 = -6$", at="e"); p.text((3.6, -1.9), "$A_{23} = -M_{23} = 6$", at="e"); fig("strike", p)

# ---------------------------------------------------------------- triangle
T = [(3, 8), (-4, 2), (5, 1)]; assert det3([[x, y, 1] for x, y in T]) == 61 and shoelace(T) == 30.5
p = Plot("triangle", (-6, 6.4), (-0.9, 9), 32); p.axes(ticks=[-4, 5], yticks=[2, 8]); p.region(T); close(p, T)
p.dot(T[0], "$(3, 8)$", at="e"); p.dot(T[1], "$(-4, 2)$", at="nw"); p.dot(T[2], "$(5, 1)$", at="ne"); p.text((1.5, 4.3), "area $\\frac{61}{2}$"); fig("triangle", p)

# ---------------------------------------------------------------- two lines
def two(name, l, m):
    p = Plot(name, (-1.2, 5.2), (-1.2, 3.4), 34); p.axes(ticks=[], yticks=[]); D = det2(l[0], l[1], m[0], m[1]); same = D == 0 and det2(l[0], l[2], m[0], m[2]) == 0
    p.line_eq(l[0], l[1], -l[2], color=GIVEN, w=5 if same else 2.4); p.line_eq(m[0], m[1], -m[2], color=ASK, w=2, dash=DASH if same else None)
    if D: q = cross(l, m); p.dot(q, on=lambda x, y: l[0]*x + l[1]*y - l[2]); p.dot(q, on=lambda x, y: m[0]*x + m[1]*y - m[2])
    return p, D
A, B, C = two("l1", (1, 3, 4), (2, -1, 1)), two("l2", (1, 3, 4), (2, 6, 14)), two("l3", (1, 3, 4), (2, 6, 8)); assert A[1] != 0 and B[1] == C[1] == 0
fig("lines", panels([A[0], B[0], C[0]], cols=3, captions=[r"$\Delta$ not $0$: one point", r"$\Delta = 0$: none", r"$\Delta = 0$: the whole line"]))

# ---------------------------------------------------------------- planes from the edge
SIDE = [((0, 1, 0.6), GIVEN), ((1.7, -1, 0.9), ASK), ((-1.7, -1, -4.9), ANS)]             # three lines ax + by = c that make a triangle
def view(name, ls, xl=(-0.9, 3.9), yl=(-0.3, 2.9), unit=34, common=None):
    p = Plot(name, xl, yl, unit)
    for (a, b, c), col, *st in ls: p.line_eq(a, b, -c, color=col, w=st[0] if st else 2.6, dash=st[1] if len(st) > 1 else None)
    if common:
        for (a, b, c), *_ in ls: assert abs(a*common[0] + b*common[1] - c) < 1e-9
        p.dot(common, r=4.6)
    return p
tri = [cross(SIDE[0][0], SIDE[1][0]), cross(SIDE[1][0], SIDE[2][0]), cross(SIDE[2][0], SIDE[0][0])]; assert abs(shoelace(tri)) > 0.5
def at_line(l, x=None, y=None): a, b, c = l; return (x, (c - a*x)/b) if x is not None else ((c - b*y)/a, y)
def tent():
    p = Plot("tent", (-1.2, 7.6), (-0.4, 4.6), 34); v = (3.0, 1.5)                                # the direction that lies in all three planes, in slanted view
    ends = [(at_line(SIDE[0][0], x=-0.9), at_line(SIDE[0][0], x=3.7)), (at_line(SIDE[1][0], y=0.0), at_line(SIDE[1][0], y=2.75)), (at_line(SIDE[2][0], y=2.75), at_line(SIDE[2][0], y=0.0))]
    for (a, b), (l, col), f in zip(ends, SIDE, (FILL_BLUE, FILL_ORANGE, FILL_GREEN)):
        for q in (a, b): assert abs(l[0]*q[0] + l[1]*q[1] - l[2]) < 1e-9
        a2, b2 = (a[0] + v[0], a[1] + v[1]), (b[0] + v[0], b[1] + v[1]); p.region([a, b, b2, a2], fill=f, opacity=0.55); p.seg(a, b, color=col, w=2.6); p.seg(a2, b2, color=col, w=1.3)
        for q, r in ((a, a2), (b, b2)): p.seg(q, r, color=col, w=1.1)
    for q in tri: p.seg(q, (q[0] + v[0], q[1] + v[1]), color=INK, w=1.8, dash=DASH)
    m = (4.6, 0.35); p.arrow(m, (m[0] + v[0]*0.62, m[1] + v[1]*0.62), color=INK, w=1.8); p.text((m[0] + v[0]*0.4, m[1] + v[1]*0.4), "$X_0$", at="se"); return p
fig("edge_on", panels([tent(), view("end", SIDE)], captions=["three planes in space", "seen along the direction $X_0$"]))
c0 = (1.5, 1.3); thr = lambda a, b: (a, b, a*c0[0] + b*c0[1])
fig("cases", panels([view("c1", SIDE), view("c2", [((0, 1, 0.7), GIVEN), ((0, 1, 1.9), ASK), ((1.5, -1, 1.0), ANS)]), view("c3", [((0.4, 1, 0.9), GIVEN), ((0.4, 1, 1.9), ASK), ((0.4, 1, 2.9), ANS)]), view("c7", [((0.4, 1, 1.0), GIVEN, 7), ((0.4, 1, 1.0), ASK, 2.6), ((0.4, 1, 2.6), ANS)]),
                     view("c4", [(thr(0.1, 1), GIVEN), (thr(1.5, -1), ASK), (thr(1.6, 1), ANS)], common=c0), view("c6", [((0, 1, 1.3), GIVEN, 7), ((0, 1, 1.3), ASK, 2.6), (thr(1.5, -1), ANS)], common=c0), view("c5", [((0.4, 1, 1.9), GIVEN, 9), ((0.4, 1, 1.9), ASK, 5), ((0.4, 1, 1.9), ANS, 2)])],
                    cols=4, captions=["none: a triangle", "none: two are parallel", "none: three parallel", "none: two equal, one parallel", "a common line", "two equal, cut by the third", "all the same plane"]))

# ---------------------------------------------------------------- parabola
f = lambda x: x*x; g = lambda x, y: y - x*x; p = Plot("parabola", (-2.2, 4), (-0.8, 9.9), 46, yunit=26); p.axes(ticks=[-1, 1, 2, 3], yticks=[4, 9]); p.curve(f, -2.2, 3.12)
for a, col, fill in ((-1, ANS, FILL_GREEN), (1, ORANGE, FILL_ORANGE)):
    P = [(x, f(x)) for x in (a, a + 1, a + 2)]; assert abs(shoelace(P)) == 1; p.region(P, fill=fill, opacity=0.9); close(p, P, color=col, w=1.8)
    for q in P: p.dot(q, on=g, color=col, r=3.2)
p.text((0.1, 1.9), "area $1$", color=ANS, at="e"); p.text((3.05, 6), "area $1$", color=ORANGE, at="e"); fig("parabola", p)

# ---------------------------------------------------------------- tests
G = [(-2, 1), (3, -1), (2, 3)]; assert det3([[x, y, 1] for x, y in G]) == 18
p = Plot("test_grid", (-3, 4), (-2, 4), 38); p.axes(grid=True, ticks=[1], yticks=[1]); p.region(G); close(p, G)
for q, n, w in zip(G, "PQR", ("w", "se", "ne")): p.dot(q, f"${n}$", at=w)
fig("test_grid", p)
lp = [((1, 1, 3), GIVEN), ((1, 1, 1), ASK)]; p = Plot("test_lines", (-1.6, 4), (-1.6, 3.8), 38); p.axes(ticks=[1, 3], yticks=[1, 3])
for (a, b, c), col in lp: p.line_eq(a, b, -c, color=col)
assert det2(1, 1, 1, 1) == 0; p.text((2.2, 0.85), "$p$", at="ne", color=GIVEN); p.text((-0.75, 1.7), "$q$", at="w", color=ASK); fig("test_lines", p)
fig("test_edge", view("test_edge", [((0, 1, 0.7), GIVEN), ((0, 1, 1.9), ASK), ((1.5, -1, 1.0), ANS)], unit=46))
# triangle ABC with P on BC (BP:PC = 2:1), Q on CA (CQ:QA = 3:1), R beyond B on AB (AB = BR)
Av, Bv, Cv = (1.2, 4.2), (0, 1.8), (6, 1.8); mix = lambda *w: tuple(sum(k*q[i] for k, q in zip(w, (Av, Bv, Cv))) for i in (0, 1))
Pv, Qv, Rv = mix(0, 1/3, 2/3), mix(3/4, 0, 1/4), mix(-1, 2, 0); assert abs(abs(shoelace([Pv, Qv, Rv])/shoelace([Av, Bv, Cv])) - 11/12) < 1e-9
p = Plot("test_ratio", (-1.6, 6.6), (-1, 4.7), 50); p.region([Pv, Qv, Rv], fill=FILL_ORANGE, opacity=0.8); close(p, [Av, Bv, Cv]); p.seg(Bv, Rv, color=GIVEN, dash=DASH); close(p, [Pv, Qv, Rv], color=ORANGE, w=2)
p.equal((Av, Bv), (Bv, Rv)); assert abs(dist(Bv, Pv) - 2*dist(Pv, Cv)) < 1e-9 and abs(dist(Cv, Qv) - 3*dist(Qv, Av)) < 1e-9
for q, n, w in ((Av, "A", "n"), (Bv, "B", "w"), (Cv, "C", "e"), (Pv, "P", "se"), (Qv, "Q", "ne"), (Rv, "R", "s")): p.dot(q, f"${n}$", at=w)
fig("test_ratio", p)
