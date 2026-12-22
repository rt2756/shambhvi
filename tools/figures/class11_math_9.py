"""Figures for class 11 Maths Ch 9, Straight Lines -> assets/img/class11/math/9/*.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/9")
SYMBOLS["omega"] = "ω"
rad, tan, sin, cos, deg = math.radians, math.tan, math.sin, math.cos, math.degrees


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def L(a, b, c): return lambda x, y: a*x + b*y + c
def foot(P, a, b, c): t = -(a*P[0] + b*P[1] + c) / (a*a + b*b); return (P[0] + t*a, P[1] + t*b)
def mix(P, Q, m, n): return tuple((m*q + n*p) / (m + n) for p, q in zip(P, Q))
def mid(P, Q): return mix(P, Q, 1, 1)


# section formula: m : n = 2 : 3
p = Plot("section", (-.4, 7.4), (-.3, 5), 62)
P, Q = (.6, .7), (6.6, 4.2); R = mix(P, Q, 2, 3)
p.seg(P, Q, color=GIVEN, w=2.8)
p.seg(P, (R[0], P[1]), color=HELP, dash=DASH); p.seg((R[0], P[1]), R, color=HELP, dash=DASH)
p.seg(R, (Q[0], R[1]), color=HELP, dash=DASH); p.seg((Q[0], R[1]), Q, color=HELP, dash=DASH)
p.perp(P, (R[0], P[1]), R, color=HELP); p.perp(R, (Q[0], R[1]), Q, color=HELP)
p.dot(P, "$P(x_1, y_1)$", at="s"); p.dot(Q, "$Q(x_2, y_2)$", at="n"); p.dot(R, "$R(x, y)$", at="nw", color=ASK)
p.text(((P[0] + R[0])/2, P[1]), "$x - x_1$", at="s", color=HELP); p.text(((R[0] + Q[0])/2, R[1]), "$x_2 - x$", at="s", color=HELP)
p.text((R[0], (P[1] + R[1])/2), "$y - y_1$", at="e", color=HELP); p.text((Q[0], (R[1] + Q[1])/2), "$y_2 - y$", at="e", color=HELP)
p.text(mid(P, R), "$m$", at="nw", color=GIVEN); p.text(mid(R, Q), "$n$", at="nw", color=GIVEN)
fig("section", p)

# inclination, acute and obtuse
def incl(name, th, base, r1, r2, lo, hi):
    p = Plot(name, (-1, 5.6), (-.6, 4.4), 46); p.axes(origin=None)
    at = lambda r: (base + r*cos(rad(th)), r*sin(rad(th)))
    P, Q = at(r1), at(r2); p.seg(at(lo), at(hi), color=GIVEN, w=2.8)
    C = (Q[0], P[1]); p.seg(P, C, color=ORANGE); p.seg(C, Q, color=PURPLE); p.perp(P, C, Q, color=HELP)
    p.text(mid(P, C), "run", at="s", color=ORANGE); p.text(mid(C, Q), "rise", at="e" if th < 90 else "w", color=PURPLE)
    p.angle((base, 0), (base + 1, 0), at(1), r"$\theta$", expect=th, r=26 if th < 90 else 20)
    p.dot(P, "$P$", at="nw" if th < 90 else "ne"); p.dot(Q, "$Q$", at="nw" if th < 90 else "ne")
    return p
fig("inclination", panels([incl("a", 40, .2, 1.8, 5, -.6, 6), incl("b", 125, 3.6, 1.2, 4, -.6, 4.8)], cols=2, captions=["acute: run and rise positive", "obtuse: the run is negative"]))

# four kinds of slope
def kind(name, a, b, c, lab, at, pos):
    p = Plot(name, (-2, 2), (-1.7, 1.7), 40); p.axes(origin=None); p.line_eq(a, b, c, color=GIVEN, w=2.8); p.text(pos, lab, at=at, color=GIVEN); return p
fig("slopes", panels([kind("a", 1.2, -1, .3, "$m > 0$", "se", (.75, 1.1)), kind("b", .7, 1, -.5, "$m < 0$", "ne", (.4, .5)),
                      kind("c", 0, 1, -1, "$m = 0$", "n", (1.2, 1)), kind("d", 1, 0, -1, "no slope", "e", (1.05, 1.1))],
                     cols=4, captions=["rises", "falls", "level", "upright"]))

# perpendicular lines
p = Plot("perpendicular", (-3.6, 4.6), (-.8, 3.9), 56); p.arrow((-3.6, 0), (4.6, 0), w=1.5)
p.text((4.6, 0), "$x$", at="s"); al = 35; V = (0, 0)
p.seg((-1*cos(rad(al)), -1*sin(rad(al))), (5*cos(rad(al)), 5*sin(rad(al))), color=GIVEN, w=2.8)
u = al + 90; p.seg((-.9*cos(rad(u)), -.9*sin(rad(u))), (4.3*cos(rad(u)), 4.3*sin(rad(u))), color=ASK, w=2.8)
p.angle(V, (1, 0), (cos(rad(al)), sin(rad(al))), r"$\alpha$", expect=35, r=52); p.angle(V, (1, 0), (cos(rad(u)), sin(rad(u))), r"$\alpha + 90°$", expect=125, r=84, color=ASK, lr=112)
p.perp((cos(rad(al)), sin(rad(al))), V, (cos(rad(u)), sin(rad(u))))
p.text((4.6*cos(rad(al)), 4.6*sin(rad(al))), "slope $m_1$", at="se", color=GIVEN); p.text((3.8*cos(rad(u)), 3.8*sin(rad(u))), "slope $m_2$", at="e", color=ASK)
fig("perpendicular", p)

# angle between two lines
p = Plot("angle_between", (-.6, 7.4), (-.8, 4.8), 58); p.arrow((-.6, 0), (7.4, 0), w=1.5); p.text((7.4, 0), "$x$", at="s")
A1, A2 = 70, 32; X = (3.7, 2.55); f1, f2 = X[0] - X[1]/tan(rad(A1)), X[0] - X[1]/tan(rad(A2))
def through(V, t, r): return (V[0] + r*cos(rad(t)), V[1] + r*sin(rad(t)))
p.seg(through((f1, 0), A1, -.7), through(X, A1, 2.2), color=GIVEN, w=2.8); p.seg(through((f2, 0), A2, -.7), through(X, A2, 3.6), color=ASK, w=2.8)
p.angle((f1, 0), (9, 0), X, r"$\alpha_1$", expect=A1, r=26); p.angle((f2, 0), (9, 0), X, r"$\alpha_2$", expect=A2, r=36, color=ASK, lr=52)
p.angle(X, (f2, 0), (f1, 0), None, expect=A1 - A2, r=30, color=ANS)
p.angle(X, through(X, A2, 1), through(X, A1, 1), r"$\alpha_1 - \alpha_2$", expect=A1 - A2, r=34, color=ANS, lr=86)
fig("angle_between", p)

# example 8: 45 degrees to a line of slope 2, all through (3, 2)
p = Plot("two_answers", (-1, 7), (-1.2, 5.4), 58); p.axes(); X = (3, 2)
for m, c, s, end, at in ((2, GIVEN, "slope $2$", 4.55, "e"), (1/3, ASK, r"slope $\frac{1}{3}$", 6.2, "n"), (-3, ANS, "slope $-3$", 2.05, "w")):
    p.line_eq(m, -1, X[1] - m*X[0], color=c, w=2.6); p.text((end, m*(end - X[0]) + X[1]), s, at=at, color=c)
up = lambda m, s=1: (X[0] + s, X[1] + s*m)
p.angle(X, up(1/3), up(2), "$45°$", expect=45, r=34, color=INK, lr=52); p.angle(X, up(2), up(-3, -1), "$45°$", expect=45, r=34, color=INK, lr=52)
p.dot(X); fig("two_answers", p)

# four forms
def base(name): q = Plot(name, (-1.2, 4), (-1, 3.4), 54); q.axes(); return q
a = base("a"); a.line_eq(.6, -1, .6, color=GIVEN, w=2.6); a.dot((1.5, 1.5), "$(x_1, y_1)$", at="se", on=L(.6, -1, .6)); a.text((3, 2.4), "slope $m$", at="nw", color=GIVEN)
b = base("b"); b.line_eq(.5, -1, 1.2, color=GIVEN, w=2.6); b.dot((0, 1.2), "$(0, c_0)$", at="se", on=L(.5, -1, 1.2)); b.text((2.6, 2.5), "slope $m$", at="nw", color=GIVEN)
c = base("c"); c.line_eq(2/3, 1, -2, color=GIVEN, w=2.6); c.dot((3, 0), "$(a, 0)$", at="ne", on=L(2/3, 1, -2)); c.dot((0, 2), "$(0, b)$", at="ne", on=L(2/3, 1, -2))
d = base("d"); w, pp = 52, 1.9; N = (pp*cos(rad(w)), pp*sin(rad(w))); d.line_eq(cos(rad(w)), sin(rad(w)), -pp, color=GIVEN, w=2.6); d.seg((0, 0), N, color=ASK, expect=pp)
d.text(mid((0, 0), N), "$p$", at="nw", color=ASK); d.angle((0, 0), (1, 0), N, r"$\omega$", expect=w, r=24, color=ASK); d.perp((0, 0), N, (N[0] + sin(rad(w)), N[1] - cos(rad(w)))); d.dot(N, "$N$", at="ne")
fig("forms", panels([a, b, c, d], cols=2, captions=["point and slope", "slope and intercept", "two intercepts", "distance from the origin"]))

# distance: 2x - 3y + 2 = 0 drawn, P above, step (A, B)
p = Plot("distance", (-1, 6.6), (-.8, 5.4), 58); p.axes(); a, b, c = 1, -2, 1; P = (1.6, 4.3); M = foot(P, a, b, c)
p.line_eq(a, b, c, color=GIVEN, w=2.8); p.text((5.2, 3.1), "$Ax + By + C = 0$", at="se", color=GIVEN)
p.arrow(P, M, color=ASK); p.perp(P, M, (M[0] + 2, M[1] + 1)); p.dot(P, "$P(x_1, y_1)$", at="n"); p.dot(M, "$M$", at="se", on=L(a, b, c)); p.text(mid(P, M), "$d$", at="e", color=ASK)
p.text(mix(P, M, 1, 3), "$t$ times ($A$ across, $B$ up)", at="e", color=INK, size=14)
fig("distance", p)

# mirror: x - 2y + 8 = 0, P(4, 1), image (0, 9)
p = Plot("mirror", (-4.4, 6.4), (-1, 9.9), 36); p.axes(); P, I = (4, 1), (0, 9); M = mid(P, I)
p.line_eq(1, -2, 8, color=GIVEN, w=2.8); p.text((4.6, 6.3), "$x - 2y + 8 = 0$", at="se", color=GIVEN); p.seg(P, I, color=ASK, dash=DASH); p.perp(P, M, (M[0] + 2, M[1] + 1))
p.equal((P, M), (M, I)); p.dot(P, "$P(4, 1)$", at="e"); p.dot(I, "$P'(0, 9)$", at="e", color=ASK); p.dot(M, "$M(2, 5)$", at="w", on=L(1, -2, 8)); fig("mirror", p)

# sides
p = Plot("sides", (-1, 6), (-.8, 4.4), 60); f = L(1, 1.6, -5); (x0, x1), (y0, y1) = p.xlim, p.ylim
cut = lambda x: (5 - x) / 1.6
p.region([(x0, cut(x0)), (x1, cut(x1)), (x1, y1), (x0, y1)], fill=FILL_GREEN, opacity=.55); p.region([(x0, cut(x0)), (x1, cut(x1)), (x1, y0), (x0, y0)], fill=FILL_ORANGE, opacity=.5)
p.axes(); p.line_eq(1, 1.6, -5, color=GIVEN, w=2.8); M = (2.6, 1.5); p.arrow(M, (M[0] + 1, M[1] + 1.6), color=INK); p.dot(M, "$M$", at="sw", on=f); p.text((M[0] + 1, M[1] + 1.6), "$(A, B)$", at="e")
p.text((.9, 3.6), "$L > 0$", color=ANS, bold=True); p.text((1.1, 1), "$L < 0$", color=ORANGE, bold=True); p.text((4.6, .25), "$L = 0$", at="ne", color=GIVEN); fig("sides", p)

# shortest path: A(2, 3), B(6, 1)
p = Plot("shortest", (-.8, 7.4), (-3.8, 3.9), 50); p.axes(); A, B, I, P = (2, 3), (6, 1), (2, -3), (5, 0)
p.seg(A, P, color=GIVEN, w=2.8); p.seg(P, B, color=GIVEN, w=2.8); p.seg(I, P, color=ASK, dash=DASH); p.seg(A, I, color=HELP, dash="3 4"); p.equal((A, P), (I, P)); assert abs(dist(I, B) - 4*2**.5) < 1e-9
p.dot(A, "$A$", at="nw"); p.dot(B, "$B$", at="ne"); p.dot(I, "$A'$", at="sw", color=ASK); p.dot(P, "$P$", at="se", on=L(1, -1, -5)); fig("shortest", p)

# family through (3, 1): L1 = x - y - 2, L2 = 2x + y - 7
p = Plot("family", (-.8, 6.6), (-1.6, 4.6), 60); p.axes(origin=None)
for k, c, w, at, x, n in ((-2, HELP, 1.6, "n", 5.6, "se"), (.25, HELP, 1.6, "n", 5.9, "se"), (1, HELP, 1.6, "n", 5.9, "ne"), (-.5, HELP, 1.6, None, 0, 0)):
    a, b, c0 = 1 + 2*k, -1 + k, -2 - 7*k; assert abs(3*a + b + c0) < 1e-9; p.line_eq(a, b, c0, color=c, w=w, dash=DASH)
p.line_eq(1, -1, -2, color=GIVEN, w=2.8); p.line_eq(2, 1, -7, color=ASK, w=2.8); p.dot((3, 1), "$P$", at="s")
p.text((6, 4), "$L_1 = 0$", at="se", color=GIVEN); p.text((1.45, 4.1), "$L_2 = 0$", at="w", color=ASK); fig("family", p)

# bisectors of 3x + 4y = 10 and 5x - 12y + 2 = 0
p = Plot("bisectors", (-2.4, 6.6), (-2.2, 4.4), 54); p.axes()
p.line_eq(3, 4, -10, color=GIVEN, w=2.8); p.line_eq(5, -12, 2, color=GIVEN, w=2.8); p.line_eq(8, -1, -15, color=ORANGE, dash=DASH); p.line_eq(1, 8, -10, color=ANS, dash=DASH); X = (2, 1)
p.perp((3, 9), X, (10, 0), s=11); p.dot(X)
p.text((4.7, -1), "$3x + 4y = 10$", at="ne", color=GIVEN); p.text((4.3, 1.95), "$5x - 12y + 2 = 0$", at="se", color=GIVEN); p.text((2.35, 3.8), "$8x - y - 15 = 0$", at="e", color=ORANGE); p.text((-1.1, 1.5), "$x + 8y - 10 = 0$", at="n", color=ANS, size=14)
fig("bisectors", p)

# incentre of 13-14-15
p = Plot("incentre", (-.8, 14.8), (-1.6, 13), 34); A, B, C = (5, 12), (0, 0), (14, 0); a_, b_, c_ = 14, 15, 13; I = (6, 4); D = mix(B, C, c_, b_)
for q, r, s in ((B, C, 14), (C, A, 15), (A, B, 13)): p.seg(q, r, w=2.4, expect=s)
p.param(lambda t: 6 + 4*cos(t), lambda t: 4 + 4*sin(t), 0, 2*math.pi, color=HELP, w=1.5); p.seg(A, D, color=ASK); p.seg(B, I, color=ANS, dash=DASH)
g = L(D[1] - A[1], A[0] - D[0], D[0]*A[1] - A[0]*D[1])
p.dot(A, "$A$", at="n"); p.dot(B, "$B$", at="w"); p.dot(C, "$C$", at="e"); p.dot(D, "$D$", at="s"); p.dot(I, "$I$", at="ne", on=g)
p.text(mid(A, B), "$c$", at="nw"); p.text(mid(A, C), "$b$", at="ne"); p.text((10.6, 0), "$a$", at="s"); fig("incentre", p)

# Euler line
p = Plot("euler", (-.9, 7), (-.9, 4.7), 62); p.axes(origin=None, ticks=[]); A, B, C = (2, 4), (0, 0), (6, 0); H, G, U = (2, 2), (8/3, 4/3), (3, 1)
for q, r in ((A, B), (B, C), (C, A)): p.seg(q, r, w=2.4)
p.seg(A, (2, 0), color=HELP, dash=DASH); p.seg(B, foot(B, 1, 1, -6), color=HELP, dash=DASH); p.perp(B, foot(B, 1, 1, -6), A, color=HELP); p.seg(H, U, color=ASK, w=2.6)
p.equal((U, A), (U, B), (U, C)); assert abs(dist(H, G) - 2*dist(G, U)) < 1e-9
p.dot(H, "$H$", at="nw"); p.dot(G, "$G$", at="ne", on=L(1, 1, -4)); p.dot(U, "$O'$", at="e"); p.text(A, "$(2, 4)$", at="ne"); p.text(B, "$(0, 0)$", at="sw"); p.text(C, "$(6, 0)$", at="s"); fig("euler", p)

# locus of worked example 6: a = 1 -> b = 7
p = Plot("locus", (-1.4, 5.8), (-1.2, 7.9), 50); p.axes(); P = (4, 3); a, b = 1, 7; assert 4*a + 3*b == 25; A, B = (a, 0), (0, b); M = mid(A, B)
p.seg(P, A, color=GIVEN, w=2.6); p.seg(P, B, color=GIVEN, w=2.6); p.perp(A, P, B); p.seg(A, B, color=HELP); p.line_eq(8, 6, -25, color=ASK, dash=DASH); p.seg((0, 0), P, color=HELP, dash="3 4"); p.equal((M, (0, 0)), (M, P))
p.dot(P, "$P(4, 3)$", at="e"); p.dot(A, "$A$", at="s"); p.dot(B, "$B$", at="w"); p.dot(M, "$M$", at="e", on=L(8, 6, -25)); p.text((2.65, .65), "locus", at="ne", color=ASK); fig("locus", p)

# exercise A1
p = Plot("ex_quad", (-5.4, 6.4), (-5.9, 7.9), 34); p.axes(); q = [(-4, 5), (0, 7), (5, -5), (-4, -2)]
p.region(q); [p.seg(q[i], q[(i + 1) % 4], color=GIVEN, w=2.6) for i in range(4)]; p.seg(q[0], q[2], color=HELP, dash=DASH)
for v, s, at in zip(q, ("$A(-4, 5)$", "$B(0, 7)$", "$C(5, -5)$", "$D(-4, -2)$"), ("nw", "ne", "s", "sw")): p.dot(v, s, at=at)
fig("ex_quad", p)

# ---------------------------------------------------------------- tests
p = Plot("test_slopes", (-3.2, 3.6), (-3.2, 3.4), 50); p.axes(origin=None)          # slopes 3, 1/2, -0.4, -2
for m, s, x, at in ((3, "$P$", .98, "e"), (.5, "$Q$", 3, "n"), (-.4, "$R$", -2.9, "n"), (-2, "$S$", -1.45, "w")): p.line_eq(m, -1, 0, color=GIVEN, w=2.6); p.text((x, m*x), s, at=at, color=GIVEN)
fig("test_slopes", p)
p = Plot("test_bisector", (-1, 9.6), (-1, 7.2), 46); p.axes(origin=None); C, A, B, D = (0, 0), (8, 6), (5, 0), (6, 2)
p.seg(C, A, w=2.4, expect=10); p.seg(A, B, w=2.4); p.seg(C, B, w=2.6); p.seg(C, D, color=GIVEN, w=2.4); assert abs(math.atan2(2, 6)*2 - math.atan2(6, 8)) < 1e-9
p.angle(C, B, D, None, r=40, color=ASK); p.angle(C, D, A, None, r=46, color=ASK)
p.dot(A, "$A(8, 6)$", at="n"); p.dot(B, "$B(5, 0)$", at="s"); p.dot(C, "$C(0, 0)$", at="sw"); p.dot(D, "$D$", at="e"); fig("test_bisector", p)
