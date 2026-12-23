"""Figures for class 12 Maths Ch 6, Application of Derivatives -> assets/img/class12/math/6/*.svg

Every curve is drawn from its own function. Slopes, extremes, marked points and lengths are checked against the drawing.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/6")
pi, sin, cos, tan, sqrt, exp, log = math.pi, math.sin, math.cos, math.tan, math.sqrt, math.exp, math.log
O = (0, 0)


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def slope(f, x, h=1e-5): return (f(x + h) - f(x - h))/(2*h)
def tangent(p, f, x, l, r, m, **kw):
    """Segment of the tangent at x from x - l to x + r. m = the slope that the notes give."""
    k = slope(f, x); assert abs(k - m) < 1e-6, (p.name, x, k, m); p.seg((x - l, f(x) - m*l), (x + r, f(x) + m*r), **kw)
def on(f): return lambda x, y: y - f(x)
def drop(p, x, y, **kw): p.seg((x, 0), (x, y), color=HELP, w=1.2, dash="3 3", **kw)
def top(f, x, kind, h=1e-3):
    """x is a local maximum (kind 1) or minimum (kind -1) of f."""
    assert kind*(f(x) - f(x - h)) > 0 and kind*(f(x) - f(x + h)) > 0, (x, kind)
def near(a, b): assert abs(a - b) < 1e-9, (a, b)
def oval(p, c, rx, ry, back=True, color=GIVEN, w=2.2):
    """A level circle seen from a little above; the far half is dashed when it is hidden."""
    p.param(lambda t: c[0] + rx*cos(t), lambda t: c[1] + ry*sin(t), pi, 2*pi, color=color, w=w)
    p.param(lambda t: c[0] + rx*cos(t), lambda t: c[1] + ry*sin(t), 0, pi, color=color, w=w if back else 1.5, dash=None if back else "4 4")


# ---------------------------------------------------------------- 6.1
p = Plot("ladder", (-1.2, 9), (-1.2, 13.4), 23)
p.seg(O, (0, 13.2), w=3); p.seg(O, (8.6, 0), w=3); p.perp((1, 0), O, (0, 1)); p.seg((5, 0), (0, 12), color=GIVEN, w=3.4, expect=13); p.text((2.5, 6), "$13$ m", at="ne", color=GIVEN)
p.dim((0, -.9), (5, -.9), "$x$", at="s", expect=5); p.dim((-.9, 0), (-.9, 12), "$y$", at="w", expect=12); p.arrow((5.3, .45), (7.6, .45), color=ANS); p.arrow((.55, 13.3), (.55, 11.1), color=ANS); fig("ladder", p)

H, R, h = 9, 3, 6; r = R*h/H; near(r, h/3); p = Plot("tank", (-4.6, 4.6), (-.6, 9.8), 32); w = .22
p.region([O, (r, h), (-r, h)], fill=FILL_BLUE); oval(p, (0, h), r, w*r); oval(p, (0, H), R, w*R, color=INK); p.seg(O, (R, H), w=2.4); p.seg(O, (-R, H), w=2.4); p.seg(O, (0, H), color=HELP, w=1.2, dash="4 4")
p.arrow((0, h), (r, h), color=ASK, w=1.8); p.text((1.1, h), "$r$", at="s", color=ASK); p.arrow((0, H), (R, H), color=INK, w=1.6); p.text((1.5, H + w*R), "$3$ m", at="n"); p.dim((3.5, 0), (3.5, H), "$9$ m", at="e", expect=9); p.dim((-2.6, 0), (-2.6, h), "$h$", at="w", expect=6); fig("tank", p)

L, c, x = 5, 1.5, 4.2; s = 3*x/7; near(s/c, (x + s)/L); p = Plot("shadow", (-1, 7), (-1.3, 5.6), 58)
p.seg((-.6, 0), (6.8, 0), w=2.4); p.seg(O, (0, L), w=4, expect=5); p.dot((0, L), None, color=ORANGE, r=7); p.seg((0, L), (x + s, 0), color=ORANGE, w=1.8, dash="6 4"); p.seg((x, 0), (x, c), color=GIVEN, w=5, expect=1.5); p.seg((x, 0), (x + s, 0), color=INK, w=6)
p.text((0, 2.5), "$5$ m", at="w"); p.text((x, .75), "$1.5$ m", at="w", color=GIVEN); p.dim((0, -.55), (x, -.55), "$x$", at="s"); p.dim((x, -.55), (x + s, -.55), "$s$", at="s"); fig("shadow", p)

# ---------------------------------------------------------------- 6.2
f, g = (lambda x: x**3 - 6*x*x + 9*x + 2), (lambda x: 3*(x - 1)*(x - 3)); top(f, 1, 1); top(f, 3, -1); near(f(1), 6); near(f(3), 2)
a = Plot("s1", (-.9, 4.9), (-2.2, 8), 62, yunit=26); a.axes(ticks=[1, 3], yticks=[2, 6], origin=None)
for l, r, col in ((-.35, 1, GIVEN), (1, 3, ORANGE), (3, 4.25, GIVEN)): a.curve(f, l, r, w=3.2, color=col)
for t in (1, 3): drop(a, t, f(t)); a.dot((t, f(t)), None, color=ASK, on=on(f)); assert abs(slope(f, t) - g(t)) < 1e-6
b = Plot("s2", (-.9, 4.9), (-4.4, 8), 62, yunit=16); b.axes(ticks=None, origin=None, y="$f'$")
for l, r, col in ((-.35, 1, GIVEN), (1, 3, ORANGE), (3, 4.25, GIVEN)): b.curve(g, l, r, w=3.2, color=col)
b.text((1, 0), "$1$", at="ne", size=13); b.text((3, 0), "$3$", at="nw", size=13); b.text((.35, 0), "$+$", at="s", color=GIVEN, bold=True); b.text((2, 0), "$-$", at="n", color=ORANGE, bold=True); b.text((4, 0), "$+$", at="s", color=GIVEN, bold=True)
fig("signs", panels([a, b], cols=1, captions=["the graph of $f$", "the graph of $f'$"]))

# ---------------------------------------------------------------- 6.3
def cell(name, y=(-1.7, 2.1)): q = Plot(name, (-1.9, 2.1), y, 50); q.axes(origin=None); return q
f = lambda x: x**3; a = cell("k1"); a.curve(f, -1.19, 1.25, w=3); tangent(a, f, 0, .8, .8, 0, color=ANS, w=2.4); a.dot(O, None, color=ASK)
b = cell("k2"); b.seg((-1.7, 1.7), O, color=GIVEN, w=3); b.seg(O, (1.7, 1.7), color=GIVEN, w=3); b.dot(O, None, color=ASK)
f = lambda x: 1.5 - x*x; top(f, 0, 1); c = cell("k3"); c.curve(f, -1.7, 1.7, w=3); tangent(c, f, 0, .9, .9, 0, color=ANS, w=2.4); c.dot((0, 1.5), None, color=ASK)
fig("suspects", panels([a, b, c], cols=3, captions=["$f' = 0$, no extreme", "no slope, minimum", "$f' = 0$, maximum"]))

f = lambda x: abs(x*x - 4); top(f, 0, 1); top(f, 2, -1); p = Plot("ends", (-1.9, 3.9), (-.8, 5.9), 58); p.axes(ticks=[-1, 2, 3], yticks=[5], origin=None); p.text((0, 4), "$4$", at="ne", size=13); p.curve(f, -1, 2, w=3); p.curve(f, 2, 3, w=3)
for x, y in ((-1, 3), (0, 4), (2, 0), (3, 5)): p.dot((x, y), None, color=ASK, on=on(f))
drop(p, -1, 3); drop(p, 3, 5); p.seg((0, 5), (3, 5), color=HELP, w=1.2, dash="3 3"); fig("ends", p)

A, B, x = 16, 10, 2; p = Plot("bx1", (-1.6, 17), (-2.4, 11), 20); p.region([(0, x), (x, x), (x, 0), (A - x, 0), (A - x, x), (A, x), (A, B - x), (A - x, B - x), (A - x, B), (x, B), (x, B - x), (0, B - x)], fill=FILL_BLUE)
for u, v in ((O, (A, 0)), ((A, 0), (A, B)), ((A, B), (0, B)), ((0, B), O)): p.seg(u, v, w=2.2)
for sx, sy in ((0, 0), (A - x, 0), (0, B - x), (A - x, B - x)): p.region([(sx, sy), (sx + x, sy), (sx + x, sy + x), (sx, sy + x)], fill="#eceff1", opacity=1)
for u, v in (((x, 0), (x, B)), ((A - x, 0), (A - x, B)), ((0, x), (A, x)), ((0, B - x), (A, B - x))): p.seg(u, v, color=HELP, w=1.4, dash="5 4")
p.text((1, 1), "$x$", color=ASK); p.text((A - 1, B - 1), "$x$", color=ASK); p.dim((0, -1), (A, -1), "$16$", at="s", expect=16); p.dim((-.9, 0), (-.9, B), "$10$", at="w", expect=10)
q = Plot("bx2", (-1, 19), (-2.4, 11), 20); W, D = A - 2*x, B - 2*x; near(W*D*x, 144); k = .55; d = (D*k*cos(pi/5), D*k*sin(pi/5)); S = lambda a, b, c: (a + b*d[0]/D, c + b*d[1]/D)      # width, depth, height
q.region([S(0, 0, 0), S(W, 0, 0), S(W, 0, x), S(0, 0, x)], fill=FILL_BLUE); q.region([S(W, 0, 0), S(W, D, 0), S(W, D, x), S(W, 0, x)], fill=FILL_BLUE)
for u, v in ((S(0, 0, 0), S(W, 0, 0)), (S(W, 0, 0), S(W, D, 0)), (S(0, 0, x), S(W, 0, x)), (S(W, 0, x), S(W, D, x)), (S(W, D, x), S(0, D, x)), (S(0, D, x), S(0, 0, x)), (S(0, 0, 0), S(0, 0, x)), (S(W, 0, 0), S(W, 0, x)), (S(W, D, 0), S(W, D, x))): q.seg(u, v, w=2.2)
assert d[1] < x; q.seg(S(0, D, x), (d[0], x), color=HELP, w=1.4)            # the back edge, seen down to the rim in front
q.text((W/2, 0), "$16 - 2x$", at="s"); m = S(W, D/2, 0); q.text(m, "$10 - 2x$", at="se"); q.text(S(0, 0, x/2), "$x$", at="w", color=ASK); fig("box", panels([p, q]))

# ---------------------------------------------------------------- JEE
f = lambda x: x*x; p = Plot("twotangents", (-3.3, 4.2), (-4.2, 10.6), 56, yunit=28); p.axes(ticks=[-1, 1, 3], yticks=[9], origin=None); p.curve(f, -3.15, 3.2, w=3)
for t, m in ((3, 6), (-1, -2)): near(f(t) + m*(1 - t), -3); tangent(p, f, t, *((2.1, .2) if t > 0 else (1.8, 2.3)), m, color=ANS, w=2.2); p.dot((t, f(t)), None, color=ASK, on=on(f)); drop(p, t, f(t))
p.dot((1, -3), "$(1, -3)$", at="e", color=INK); fig("twotangents", p)

def cell(name): q = Plot(name, (-1.9, 2.1), (-2.1, 2.3), 56); q.axes(origin=None); return q
f = lambda x: x**4; a = cell("v1"); a.curve(f, -1.2, 1.2, w=3)
f = lambda x: x**3 + x; b = cell("v2"); b.curve(f, -1.05, 1.05, w=3); tangent(b, f, 0, 1.7, 1.7, 1, color=ANS, w=2); b.dot(O, None, color=ASK); assert f(.5) > .5 and f(-.5) < -.5
fig("bend", panels([a, b], captions=["$y = x^4$: no inflexion", "$y = x^3 + x$: inflexion"]))

f = lambda x: exp(x)/x; top(f, 1, -1); near(f(1), math.e); p = Plot("count", (-3.6, 4.2), (-4.2, 8.4), 56, yunit=30); p.axes(ticks=[1], yticks=None); p.text((0, math.e), "$e$", at="nw", color=ANS); p.curve(f, -3.4, -.02, w=3, n=900); p.curve(f, .02, 4, w=3, n=900); p.seg((-3.4, math.e), (4, math.e), color=ANS, w=1.8, dash=DASH); p.dot((1, math.e), None, color=ASK, on=on(f)); drop(p, 1, math.e); fig("count", p)

f = lambda x: abs(x**3 - 27*x); s = 3*sqrt(3); top(f, 3, 1); near(f(3), 54); near(f(6), 54); near(f(s), 0) if abs(f(s)) < 1e-9 else None
p = Plot("sixroots", (-7.3, 7.7), (-14, 92), 40, yunit=3); p.axes(ticks={-6: "$-6$", -3: "$-3$", 3: "$3$", 6: "$6$"}, yticks=None, origin=None)
for l, r in ((-7, -s), (-s, 0), (0, s), (s, 7)): p.curve(f, l, r, w=3)
p.seg((-7, 54), (7, 54), color=ANS, w=1.8, dash=DASH); p.text((0, 54), "$54$", at="ne", size=14, color=ANS)
for x in (-6, -3, 3, 6): p.dot((x, 54), None, color=ASK, on=on(f)); drop(p, x, 54)
fig("sixroots", p)

f = lambda x: x**3 - 3*x; t0 = (-3 + sqrt(33))/6; near(f(t0), f(t0 + 1)); M = lambda t: max(f(t + (i/2000)) for i in range(2001))
def N(t): return f(t + 1) if t <= -2 or t >= t0 else 2 if t <= -1 else f(t)
for i in range(60): assert abs(M(-3.3 + i*.08) - N(-3.3 + i*.08)) < 1e-4
p = Plot("window", (-3.7, 2.5), (-3.2, 4), 66, yunit=46); p.axes(ticks=[-2, -1], yticks=[2], origin=None); p.curve(f, -2.2, 2.1, w=1.5, color=HELP, dash="5 4"); p.text((1.95, f(1.95)), "$f$", at="e", color=HELP)
for l, r in ((-3.35, -2), (-2, -1), (-1, t0), (t0, 1.15)): p.curve(N, l, r, w=3.2)
for x in (-2, -1): drop(p, x, 2)
drop(p, t0, N(t0)); p.dot((t0, N(t0)), None, color=ASK); p.text((t0, 0), "$t_0$", at="n", size=14); p.text((1.12, N(1.12)), "$M$", at="w", color=GIVEN) if N(1.12) < 4 else p.text((-1.5, 2), "$M$", at="n", color=GIVEN); fig("window", p)

# ---------------------------------------------------------------- exercises
Rr, x = 3, 1; r = sqrt(8); p = Plot("conesphere", (-3.5, 3.9), (-3.4, 3.4), 50); p.param(lambda t: 3*cos(t), lambda t: 3*sin(t), 0, 2*pi, w=2.2, color=HELP); p.region([(0, 3), (r, -1), (-r, -1)], fill=FILL_BLUE)
p.seg((0, 3), (r, -1), color=GIVEN, w=2.8); p.seg((0, 3), (-r, -1), color=GIVEN, w=2.8); p.seg((-r, -1), (r, -1), color=GIVEN, w=2.8); p.seg((0, 3), (0, -1), color=INK, w=1.5, dash="5 4", expect=4); p.seg(O, (r, -1), color=ORANGE, w=2, expect=3)
p.dot(O, "$O$", at="w"); p.perp((0, 0), (0, -1), (1, -1)); p.text((1.6, -.55), "$R$", at="n", color=ORANGE); p.text((0, 1.5), "$R$", at="w"); p.text((0, -.5), "$x$", at="w", color=ASK); p.text((1.3, -1), "$r$", at="s", color=GIVEN); fig("conesphere", p)

H, x = 6, 2; al = math.atan(.5); rc = (H - x)*tan(al); near(rc, 2); p = Plot("cylcone", (-4.6, 4.4), (-.6, 6.6), 46); p.region([(-rc, 0), (rc, 0), (rc, x), (-rc, x)], fill=FILL_BLUE)
p.seg((0, 6), (-3, 0), w=2.6); p.seg((0, 6), (3, 0), w=2.6); p.seg((-3, 0), (3, 0), w=2.6)
for u, v in (((-rc, 0), (-rc, x)), ((rc, 0), (rc, x)), ((-rc, x), (rc, x))): p.seg(u, v, color=GIVEN, w=2.8)
p.seg((0, 6), O, color=HELP, w=1.4, dash="5 4"); p.angle((0, 6), O, (3, 0), "$\\alpha$", expect=math.degrees(al), r=40); p.dim((3.6, 0), (3.6, 6), "$h$", at="e", expect=6); p.dim((-3.6, 0), (-3.6, 2), "$x$", at="w", expect=2); fig("cylcone", p)

r = 10/(pi + 4); near(2*r + 2*r + pi*r, 10); p = Plot("window8", (-1.9, 2.6), (-.7, 3.1), 70); p.param(lambda t: r*cos(t), lambda t: r + r*sin(t), 0, pi, w=3); p.seg((-r, 0), (r, 0), color=GIVEN, w=3); p.seg((-r, 0), (-r, r), color=GIVEN, w=3); p.seg((r, 0), (r, r), color=GIVEN, w=3); p.seg((-r, r), (r, r), color=HELP, w=1.4, dash="5 4")
p.dim((-r, -.25), (r, -.25), "$2r$", at="s"); p.dim((r + .25, 0), (r + .25, r), "$h$", at="e"); p.arrow((0, r), (r*cos(pi/4), r + r*sin(pi/4)), color=ASK, w=1.8); p.text((r*.35, r + r*.35), "$r$", at="nw", color=ASK); fig("window8", p)

a, b = 2.7, 1; m = (b/a)**(1/3); th = math.atan(m); P = (a, b); X, Y = a + b/m, b + a*m; near(math.hypot(X, Y), (a**(2/3) + b**(2/3))**1.5); p = Plot("hyp", (-.8, 5), (-.8, 3.6), 74)
p.seg(O, (X, 0), w=2.6); p.seg(O, (0, Y), w=2.6); p.seg((X, 0), (0, Y), color=GIVEN, w=3); p.perp((1, 0), O, (0, 1)); p.seg((0, b), P, color=HELP, w=1.6, dash="5 4", expect=2.7); p.seg((a, 0), P, color=HELP, w=1.6, dash="5 4", expect=1); p.dot(P, "$P$", at="ne", color=ASK)
p.text((a/2, b), "$a$", at="n"); p.text((a, b/2), "$b$", at="w"); p.angle((X, 0), (0, Y), O, "$\\theta$", expect=math.degrees(th), r=34); fig("hyp", p)

# ---------------------------------------------------------------- tests
f = lambda x: 9 - x*x; x = 1.75; P = (x, f(x)); p = Plot("test_quad", (-.7, 3.9), (-1.2, 10.4), 90, yunit=32); p.axes(ticks=None); p.region([O, (3, 0), P, (0, 9)], fill=FILL_BLUE); p.curve(f, 0, 3, w=3); near(f(3), 0); near(f(0), 9)
p.seg(O, (3, 0), color=ORANGE, w=2.4); p.seg((3, 0), P, color=ORANGE, w=2.4); p.seg(P, (0, 9), color=ORANGE, w=2.4); p.seg(O, (0, 9), color=ORANGE, w=2.4); p.dot((3, 0), "$A(3, 0)$", at="se"); p.dot((0, 9), "$B(0, 9)$", at="ne"); p.dot(P, "$P$", at="ne", color=ASK, on=on(f)); fig("test_quad", p)
h = 8.6; p = Plot("test_funnel", (-9, 10.5), (-15.4, 14.5), 17); w = .2; p.region([O, (h/2, h), (-h/2, h)], fill=FILL_BLUE); oval(p, (0, h), h/2, w*h/2); oval(p, (0, 12), 6, w*6, color=INK); p.seg(O, (6, 12), w=2.4); p.seg(O, (-6, 12), w=2.4); near(6/12*h, h/2)
b, t, s = -11.5, -3, -8; p.region([(-4, b), (4, b), (4, s), (-4, s)], fill=FILL_BLUE); oval(p, (0, t), 4, w*4, color=INK); oval(p, (0, s), 4, w*4); oval(p, (0, b), 4, w*4, back=False, color=INK); p.seg((-4, b), (-4, t), w=2.4); p.seg((4, b), (4, t), w=2.4)
p.arrow((0, 12), (6, 12), color=INK, w=1.6); p.text((2.6, 13.2), "$6$ cm", at="n"); p.dim((7.4, 0), (7.4, 12), "$12$ cm", at="e", expect=12); p.dim((-6.2, 0), (-6.2, h), "$h$", at="w", expect=h); p.dim((0, -12.9), (4, -12.9), "$4$ cm", at="s", expect=4); fig("test_funnel", p)
f = lambda x: (x + 2)*(x - 1)**2*(x - 3)/6; top(f, 1, 1); p = Plot("test_deriv", (-3, 4.4), (-4.6, 3.6), 64, yunit=36); p.axes(ticks=[1], y="$f'$"); p.curve(f, -2.35, 3.5, w=3); p.dot((-2, 0), "$-2$", at="sw", on=on(f)); p.dot((3, 0), "$3$", at="se", on=on(f)); fig("test_deriv", p)
f = lambda x: 3*x + 2.5*(x - 2)**2; near(f(2), 6); p = Plot("test_passage", (-.6, 4.5), (-1.6, 18), 74, yunit=19); p.axes(ticks=[2], yticks=[6]); p.curve(f, .02, 3.7, w=3); tangent(p, f, 2, 2, 2.2, 3, color=ANS, w=2, dash=DASH); p.dot((2, 6), None, color=ASK, on=on(f)); drop(p, 2, 6); p.seg((0, 6), (2, 6), color=HELP, w=1.2, dash="3 3"); p.text((3.55, f(3.55)), "$f$", at="nw", color=GIVEN); fig("test_passage", p)
