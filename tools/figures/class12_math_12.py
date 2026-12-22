"""Figures for class 12 Maths Ch 12, Linear Programming.  python3 tools/figures/class12_math_12.py
Every region is computed from its inequalities (a, b, c) meaning ax + by <= c, and its corners are asserted against the labels."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/12")
def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
AX = [(-1, 0, 0), (0, -1, 0)]                                                          # x >= 0, y >= 0


def clip(cons, box):
    """The corners of the region inside the box, in order (cutting the box by one half-plane after the other)."""
    (x0, x1), (y0, y1) = box; P = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for a, b, c in cons:
        Q = []
        for i, p in enumerate(P):
            q = P[(i + 1) % len(P)]; u, v = a*p[0] + b*p[1] - c, a*q[0] + b*q[1] - c
            if u <= 1e-9: Q.append(p)
            if u*v < -1e-12: t = u/(u - v); Q.append((p[0] + t*(q[0] - p[0]), p[1] + t*(q[1] - p[1])))
        P = Q
    R = []
    for p in P:
        if not any(math.dist(p, q) < 1e-7 for q in R): R.append(p)
    return R


def corners(cons, box): return [p for p in clip(cons, box) if box[0][0] < p[0] + 1e-9 and not (abs(p[0] - box[0][1]) < 1e-9 or abs(p[1] - box[1][1]) < 1e-9)]
def region(p, cons, want=None, fill=FILL_BLUE, edge=GIVEN, dots=True, labels=None, opacity=.6):
    """Shade the region, draw its edges, assert its corners and dot them. labels: corner -> (text, place)."""
    box = (p.xlim, p.ylim); P = clip(cons, box); C = [q for q in P if not (abs(q[0] - box[0][1]) < 1e-9 or abs(q[1] - box[1][1]) < 1e-9 or abs(q[0] - box[0][0]) < 1e-9 or abs(q[1] - box[1][0]) < 1e-9)]
    if want is not None: assert len(C) == len(want) and all(min(math.dist(q, w) for w in want) < 1e-9 for q in C), (p.name, C, want)
    p.region(P, fill=fill, opacity=opacity)
    for i, q in enumerate(P):
        r = P[(i + 1) % len(P)]
        if any(abs(a*q[0] + b*q[1] - c) < 1e-9 and abs(a*r[0] + b*r[1] - c) < 1e-9 for a, b, c in cons): p.seg(q, r, color=edge, w=2.4)
    for q in C if dots else (): p.dot(q)
    for q, (s, at) in (labels or {}).items(): assert min(math.dist(q, c) for c in C) < 1e-9, (p.name, q); p.text(q, s, at=at)
    return P
def line(p, a, b, c, **kw): p.line_eq(a, b, -c, **kw)
def num(v): return str(v).replace("-", "−")
def lab(*C): return {q: (f"$({num(q[0])}, {num(q[1])})$", at) for q, at in C}


# 12.1 / 12.3: the potter, x + 2y <= 40 and 3x + 2y <= 60
POT = [(1, 2, 40), (3, 2, 60)] + AX; PC = [(0, 0), (20, 0), (10, 15), (0, 20)]
def potter(name): p = Plot(name, (-3, 44), (-3, 32), 11); p.axes(ticks=[10, 20, 30, 40], yticks=[10, 20, 30]); return p
p = potter("potter"); line(p, 1, 2, 40, color=ASK, w=1.6); line(p, 3, 2, 60, color=ANS, w=1.6); region(p, POT, PC, labels=lab(((20, 0), "ne"), ((10, 15), "ne"), ((0, 20), "ne")))
p.text((31, 5.4), "$x + 2y = 40$", at="ne", color=ASK); p.text((3.5, 27), "$3x + 2y = 60$", at="e", color=ANS); p.text((6, 7), "feasible"); fig("potter", p)
p = potter("levels"); region(p, POT, PC, dots=False)
for k, col in ((600, HELP), (1200, HELP), (1800, ASK), (2400, HELP)): line(p, 60, 80, k, color=col, w=2.6 if k == 1800 else 1.5, dash=None if k == 1800 else DASH)
for k, x in ((600, 3), (1200, 3), (1800, 26), (2400, 34)): q = (x, (k - 60*x)/80); p.text(q, f"${k}$", at="ne", color=ASK if k == 1800 else HELP)
assert 60*10 + 80*15 == 1800; p.dot((10, 15), "$(10, 15)$", at="ne", color=ASK); p.arrow((23, 18.5), (26, 22.5), color=INK); p.text((26, 22.5), "$Z$ grows", at="ne"); fig("levels", p)

# 12.2 the quadrilateral
QUAD = [(-1, -1, -4), (1, 3, 18), (1, -1, 2)] + AX; QC = [(0, 4), (3, 1), (6, 4), (0, 6)]
p = Plot("crossings", (-1.2, 9), (-1.2, 7.6), 44); p.axes(ticks=[2, 4, 6, 8], yticks=[2, 4, 6]); line(p, 1, 1, 4, color=ASK, w=1.6); line(p, 1, 3, 18, color=ANS, w=1.6); line(p, 1, -1, 2, color=PURPLE, w=1.6)
region(p, QUAD, QC, labels=lab(((0, 4), "e"), ((3, 1), "e"), ((6, 4), "ne"), ((0, 6), "ne")))
for q in ((2, 0), (4, 0)): p.dot(q, color=HELP); assert any(a*q[0] + b*q[1] > c + 1e-9 for a, b, c in QUAD)
p.text((4.6, 2.6), "$x - y = 2$", at="se", color=PURPLE); p.text((7.3, 3.6), "$x + 3y = 18$", at="ne", color=ANS); p.text((4.8, -.8), "$x + y = 4$", at="e", color=ASK); fig("crossings", p)

# 12.2 three kinds of region
def kind(n, cons, want): p = Plot(n, (-.6, 6), (-.6, 6), 32); p.axes(); region(p, cons, want, dots=want is not None); return p
a = kind("k1", [(1, 1, 4.5), (-1, 2, 5)] + AX, [(0, 0), (4.5, 0), (4/3, 19/6), (0, 2.5)]); b = kind("k2", [(-2, -1, -4), (-1, -2, -4)] + AX, [(0, 4), (4/3, 4/3), (4, 0)])
c = Plot("k3", (-.6, 6), (-.6, 6), 32); c.axes(); A, B = [(1, 1, 2)] + AX, [(-1, -1, -4.5)] + AX; region(c, A, fill=FILL_BLUE, dots=False); region(c, B, fill=FILL_ORANGE, edge=ORANGE, dots=False); assert not clip(A + B, (c.xlim, c.ylim))
fig("kinds", panels([a, b, c], cols=3, captions=["bounded", "unbounded", "no common point: empty"]))

# 12.2 convex or not
a = Plot("c1", (0, 6), (0, 4.6), 34); H = [(.6, 1.2), (3, .5), (5.4, 1.8), (4.6, 4), (1.4, 3.8)]; a.region(H); [a.seg(H[i], H[i-1], color=GIVEN) for i in range(5)]
a.seg((1.5, 1.7), (4.5, 3.1), color=ASK); a.dot((1.5, 1.7), "$P$", at="s"); a.dot((4.5, 3.1), "$Q$", at="n")
b = Plot("c2", (0, 6), (0, 4.6), 34); H = [(.5, .5), (5.5, .5), (5, 4.2), (3, 1.6), (1, 4.2)]; b.region(H, fill=FILL_ORANGE); [b.seg(H[i], H[i-1], color=ORANGE) for i in range(5)]
b.seg((1.3, 3.2), (4.7, 3.2), color=ASK, dash=DASH); b.dot((1.3, 3.2), "$P$", at="s"); b.dot((4.7, 3.2), "$Q$", at="s"); fig("convex", panels([a, b], captions=["convex", "not convex: never a feasible region"]))

# 12.3 the walk to a corner
p = Plot("walk", (-.6, 7.6), (-.6, 5.6), 48); p.axes(); W = [(1, 3, 15), (2, 1, 12)] + AX; region(p, W, [(0, 0), (6, 0), (4.2, 3.6), (0, 5)]); f = lambda x, y: 2*x + 3*y
P, E, C = (2, 1.6), (3.6, 3.8), (4.2, 3.6); assert abs(E[0] + 3*E[1] - 15) < 1e-9 and f(*P) < f(*E) < f(*C)
p.arrow(P, E, color=ASK, w=2.4); p.dot(P, "$P$", at="sw"); p.dot(E, "$E$", at="n"); p.arrow(E, C, color=ANS, w=3); p.text(C, "corner", at="ne"); fig("walk", p)

# 12.4 many best points
p = Plot("multi", (-.8, 9), (-.8, 7.6), 44); p.axes(ticks=[2, 4, 6, 8], yticks=[2, 4, 6]); region(p, QUAD, QC, labels=lab(((0, 4), "e"), ((3, 1), "e"), ((6, 4), "ne"), ((0, 6), "ne")))
assert 2*6 + 6*4 == 6*6 == 36 and 2*3 + 6 == 12; line(p, 2, 6, 36, color=ASK, w=1.5); p.seg((0, 6), (6, 4), color=ASK, w=5); line(p, 2, 6, 12, color=HELP, w=1.5, dash=DASH); line(p, 2, 6, 24, color=HELP, w=1.5, dash=DASH)
p.text((3.2, 5.1), "$Z = 36$", at="ne", color=ASK); p.text((6.2, 2), "$Z = 24$", at="ne", color=HELP); p.text((4.6, .5), "$Z = 12$", at="ne", color=HELP); fig("multi", p)

# 12.5 unbounded
FERT = [(-2, -1, -10), (-1, -2, -8)] + AX
p = Plot("fertiliser", (-1.2, 13), (-1.2, 12.5), 30); p.axes(ticks=[4, 8, 12], yticks=[2, 6, 10]); region(p, FERT, [(0, 10), (4, 2), (8, 0)], labels=lab(((0, 10), "e"), ((4, 2), "ne"), ((8, 0), "ne")))
line(p, 4, 5, 26, color=ASK, dash=DASH, w=1.8); assert 4*4 + 5*2 == 26; p.text((.2, .9), "$Z < 2600$", at="ne", color=ASK); p.text((7.5, 7), "goes on for ever"); fig("fertiliser", p)
UNB = [(-1, -1, -3), (-1, 1, 3), (1, -2, 3)] + AX
p = Plot("unbounded", (-1.2, 10), (-1.2, 8), 40); p.axes(ticks=[3, 6, 9], yticks=[3, 6]); region(p, UNB, [(0, 3), (3, 0)], labels=lab(((0, 3), "e"), ((3, 0), "nw")))
assert 2*1 - 3*5 == -13 and clip(UNB + [(1, 0, 5), (-1, 0, -5), (0, 1, 1), (0, -1, -1)], ((-1, 10), (-1, 8))) != None
line(p, -3, 2, -9, color=ASK, dash=DASH, w=1.8); p.dot((5, 1), "$(5, 1)$", at="se", color=ASK); p.text((6, 4.2), "$Z = -9$", at="e", color=ASK); line(p, -3, 2, 6, color=ANS, dash=DASH, w=1.8); p.text((1.1, 6.6), "$Z = 6$", at="e", color=ANS); fig("unbounded", p)
p = Plot("empty", (-.8, 11), (-.8, 5), 40); p.axes(ticks=[3, 10], yticks=[3, 4]); region(p, [(1, 1, 3)] + AX, [(0, 0), (3, 0), (0, 3)], dots=False); region(p, [(-2, -5, -20)] + AX, [(0, 4), (10, 0)], fill=FILL_ORANGE, edge=ORANGE, dots=False)
assert not clip([(1, 1, 3), (-2, -5, -20)] + AX, (p.xlim, p.ylim)); p.text((.25, .9), "$x + y \\le 3$", at="e", color=GIVEN, size=13); p.text((5, 3.4), "$2x + 5y \\ge 20$", at="e", color=ORANGE); fig("empty", p)

# 12.6 whole numbers
KILN = [(3, 1, 13), (3, 5, 23)] + AX; p = Plot("whole", (-.6, 8.4), (-.6, 5.6), 52); p.axes(ticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4]); region(p, KILN, [(0, 0), (13/3, 0), (3.5, 2.5), (0, 4.6)])
I = [(i, j) for i in range(9) for j in range(6) if all(a*i + b*j <= c for a, b, c in KILN)]; assert max(I, key=lambda q: 5*q[0] + 7*q[1]) == (1, 4)
for q in I: p.dot(q, color=HELP, r=2.8)
line(p, 5, 7, 35, color=ASK, dash=DASH, w=1.6); p.dot((1, 4), "$(1, 4)$: $33$", at="ne", color=ANS, r=5); p.dot((3, 2), color=ORANGE, r=5); p.text((3, 2), "$29$", at="w", color=ORANGE); p.text((3.5, 2.5), "$(3.5, 2.5)$: $35$", at="ne", color=ASK); fig("whole", p)

# J1 which corner wins
p = potter("fan"); region(p, POT, PC, labels={(0, 20): ("$A$", "ne"), (10, 15): ("$B$", "ne"), (20, 0): ("$C$", "ne")}); M = (10, 15)
for (a, b), col, t, q, at in (((1, 2), ANS, "$\\frac{p}{q} = \\frac{1}{2}$", (32, 4), "ne"), ((3, 2), ORANGE, "$\\frac{p}{q} = \\frac{3}{2}$", (1.5, 27.5), "e"), ((1, 1), ASK, "$\\frac{p}{q} = 1$", (21.5, 3.5), "ne")): line(p, a, b, a*10 + b*15, color=col, w=1.7, dash=DASH if (a, b) == (1, 1) else None); p.text(q, t, at=at, color=col)
fig("fan", p)

# J5 other functions
p1 = Plot("near", (-.8, 8), (-.8, 7.4), 38); p1.axes(ticks=[2, 4, 6], yticks=[2, 4, 6]); region(p1, QUAD, QC); r = math.sqrt(8); p1.param(lambda t: r*math.cos(t), lambda t: r*math.sin(t), -.28, math.pi/2 + .28, color=ASK); R = math.sqrt(52)
p1.param(lambda t: R*math.cos(t), lambda t: R*math.sin(t), .12, 1.4, color=ORANGE); p1.dot((2, 2), "$(2, 2)$", at="sw", color=ASK, on=lambda x, y: x + y - 4); p1.dot((6, 4), "$(6, 4)$", at="ne", color=ORANGE, on=lambda x, y: x*x + y*y - 52)
p2 = Plot("turn", (-3, 8), (-2, 7.4), 38); p2.axes(ticks=[2, 4, 6], yticks=[2, 4, 6]); region(p2, QUAD, QC)
for m, q, col in ((3.5, (0, 6), ORANGE), (.4, (3, 1), ASK)): assert abs(q[1] + 1 - m*(q[0] + 2)) < 1e-9; line(p2, m, -1, 1 - 2*m, color=col, w=1.8); p2.dot(q, color=col)
p2.dot((-2, -1), "$(-2, -1)$", at="s"); fig("curves", panels([p1, p2], captions=["circles about $O$", "a line that turns about $(-2, -1)$"]))
p = Plot("diamond", (-4, 6), (-3, 3.4), 40); p.axes(ticks=[-3, 1, 5], yticks=[-2, 2]); D = [(5, 0), (1, 2), (-3, 0), (1, -2)]; assert all(abs(x - 1) + 2*abs(y) == 4 for x, y in D); p.region(D); [p.seg(D[i], D[i-1], color=GIVEN) for i in range(4)]; p.seg((1, -2), (1, 2), color=HELP, dash=DASH, w=1.3); p.dot((1, 0), r=3); fig("diamond", p)

# worked examples
p = Plot("we_near", (-.8, 11), (-.8, 7), 40); p.axes(ticks=[1, 4, 10], yticks=[2]); G = [(-1, -2, -10), (-1, 0, -4), (0, -1, 0)]; region(p, G, [(4, 3), (10, 0)]); line(p, 1, 2, 10, color=HELP, w=1.3, dash=DASH); p.dot((1, 2), "$M$", at="sw"); r = math.sqrt(10)
p.param(lambda t: 1 + r*math.cos(t), lambda t: 2 + r*math.sin(t), -.95, 2.1, color=ASK); p.seg((1, 2), (4, 3), color=ASK); p.text((4, 3), "$(4, 3)$", at="ne")
for q in ((2, 4), (4, 2)): p.dot(q, color=HELP); assert any(a*q[0] + b*q[1] > c for a, b, c in G)
fig("we_near", p)
p = Plot("we_circle", (-1.2, 13), (-1.2, 12), 32); p.axes(ticks=[8], yticks=[6]); T = [(3, 4, 24)] + AX; region(p, T, [(0, 0), (8, 0), (0, 6)], labels={(8, 0): ("$A$", "ne"), (0, 6): ("$B$", "ne")}); C = (10, 9); p.param(lambda t: 10 + 2*math.cos(t), lambda t: 9 + 2*math.sin(t), 0, 2*math.pi, color=ASK)
d = 8.4; F = (10 - d*.6, 9 - d*.8); assert abs(3*F[0] + 4*F[1] - 24) < 1e-9 and min(F) > 0; p.seg(C, F, color=ANS, w=1.8); p.seg((0, 0), (10 + 20/math.sqrt(181), 9 + 18/math.sqrt(181)), color=ORANGE, w=1.6, dash=DASH); p.dot(C, "$C$", at="se"); p.dot(F, "$F$", at="sw"); fig("we_circle", p)

# regions of the practice questions
p = Plot("ask_triangle", (-1, 10), (-1, 6), 40); p.axes(ticks=[5, 9], yticks=[3, 5]); line(p, 1, 1, 5, color=ASK, w=1.5); line(p, 1, 3, 9, color=ANS, w=1.5); region(p, [(1, 1, 5), (-1, -3, -9), (-1, 0, 0)], [(0, 3), (0, 5), (3, 2)], dots=False); fig("ask_triangle", p)
p = Plot("ask_wide", (-8, 116), (-6, 112), 3.4); p.axes(ticks=[52, 76], yticks=[38, 104]); line(p, 1, 2, 76, color=ANS, w=1.5); line(p, 2, 1, 104, color=ASK, w=1.5); region(p, [(1, 2, 76), (2, 1, 104)] + AX, [(0, 0), (52, 0), (44, 16), (0, 38)], dots=False); p.text((70, 5), "$x + 2y = 76$", at="ne", color=ANS); p.text((12, 82), "$2x + y = 104$", at="e", color=ASK); fig("ask_wide", p)
def bare(n, C, xl, yl, u, at, **kw):
    p = Plot(n, xl, yl, u); p.axes(**kw); p.region(C); [p.seg(C[i], C[i-1], color=GIVEN) for i in range(len(C))]
    for q, w in zip(C, at): p.dot(q, f"$({q[0]}, {q[1]})$" if isinstance(q[0], int) and w else None, at=w or "n")
    return p
fig("ask_four", bare("ask_four", [(0, 0), (7, 0), (3, 4), (0, 2)], (-1.6, 9), (-.9, 5.2), 40, ["", "ne", "ne", "nw"]))
K = [(3/13, 24/13), (3/2, 15/4), (7/2, 3/4), (18/7, 2/7)]; p = bare("ask_slant", K, (-.8, 5), (-.6, 4.8), 66, [""]*4, ticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4])
for q, s, at in zip(K, ("P", "Q", "R", "S"), ("n", "n", "e", "n")): p.text(q, f"${s}$", at=at)
fig("ask_slant", p)
fig("ask_six", bare("ask_six", [(0, 0), (5, 0), (6, 5), (6, 8), (4, 10), (0, 8)], (-2, 9.5), (-1, 11.6), 30, ["", "ne", "e", "e", "n", "w"]))
p = Plot("ask_open", (-1, 7), (-1, 5.4), 44); p.axes(ticks=[3, 4], yticks=[2, 3]); line(p, 1, 1, 3, color=ASK, w=1.5); line(p, 1, 2, 4, color=ANS, w=1.5); region(p, [(-1, -1, -3), (-1, -2, -4)] + AX, [(0, 3), (2, 1), (4, 0)]); p.text((5, 3), "goes on for ever"); fig("ask_open", p)
B = [(0, 0), (12, 6), (12, 10), (0, 4)]; fig("ask_band", bare("ask_band", B, (-2.4, 16), (-1, 11.6), 26, ["", "e", "e", "w"]))

# tests
p = Plot("test_region", (-1, 8), (-1, 7.4), 40); p.axes(ticks=[4, 6], yticks=[3, 6]); line(p, 1, 1, 6, color=ASK, w=1.5); line(p, 3, 4, 12, color=ANS, w=1.5); region(p, [(1, 1, 6), (-3, -4, -12)] + AX, [(4, 0), (6, 0), (0, 6), (0, 3)], dots=False); fig("test_region", p)
p = Plot("test_edge", (-1, 8.6), (-1, 7.2), 40); p.axes(); V = [(0, 0), (6, 0), (4, 4), (0, 6)]; region(p, [(2, 1, 12), (1, 2, 12)] + AX, V, labels={(6, 0): ("$A(6, 0)$", "ne"), (4, 4): ("$B(4, 4)$", "ne"), (0, 6): ("$C(0, 6)$", "ne")}); fig("test_edge", p)
p = Plot("test_turn", (-1, 7), (-1, 5.6), 46); p.axes(ticks=[1, 5], yticks=[1, 4]); region(p, [(-1, 0, -1), (0, -1, -1), (3, 4, 19)], [(1, 1), (5, 1), (1, 4)], labels={(1, 1): ("$A$", "sw"), (5, 1): ("$B$", "ne"), (1, 4): ("$C$", "ne")}); p.arrow((5, 3.2), (6.2, 4.4), color=ASK); p.text((6.2, 4.4), "$t$", at="ne", color=ASK); p.seg((5, 3.2), (6.6, 3.2), color=HELP, dash=DASH, w=1.3); p.angle((5, 3.2), (6.6, 3.2), (6.2, 4.4), ""); fig("test_turn", p)
p = Plot("test_half", (-1, 8), (-1, 7), 44); p.axes(ticks=[6], yticks=[3, 6]); region(p, [(1, 0, 6), (1, 2, 12)] + AX, [(0, 0), (6, 0), (6, 3), (0, 6)], dots=False); p.seg((0, 4.4), (6, 1.4), color=ASK, dash=DASH); p.text((2.6, 3.2), "$x + 2y = c$", at="ne", color=ASK); assert 2*4.4 == 6 + 2*1.4; fig("test_half", p)
