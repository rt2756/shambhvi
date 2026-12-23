"""Figures for class 12 Maths Ch 5, Continuity and Differentiability -> assets/img/class12/math/5/*.svg

Every curve is drawn from its own function. Slopes, joints and marked points are checked against the drawing.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/5")
pi, sin, cos, tan, sqrt, exp, log = math.pi, math.sin, math.cos, math.tan, math.sqrt, math.exp, math.log
O = (0, 0)


def upright(s): return re.sub(r"\\(sin|cos|tan|log) ?", lambda m: "$" + m.group(1) + "$\u2009", s).replace("$$", "")
_text = Plot.text
def _t(self, p, s, *a, **k): return _text(self, p, upright(s), *a, **k)
Plot.text = _t


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def hole(p, at, color=GIVEN):
    a, b = p.T(at); p.top.append(f'<circle cx="{a}" cy="{b}" r="4.2" fill="#ffffff" stroke="{color}" stroke-width="2"/>')
def slope(f, x, h=1e-5): return (f(x + h) - f(x - h))/(2*h)
def tangent(p, f, x, l, r, m, **kw):
    """Segment of the tangent at x from x - l to x + r. m = the slope that the notes give."""
    k = slope(f, x); assert abs(k - m) < 1e-6, (p.name, x, k, m); p.seg((x - l, f(x) - m*l), (x + r, f(x) + m*r), **kw)
def on(f): return lambda x, y: y - f(x)
def drop(p, x, y, **kw): p.seg((x, 0), (x, y), color=HELP, w=1.2, dash="3 3", **kw)


# ---------------------------------------------------------------- 5.1, 5.2
def cell(name): q = Plot(name, (-.6, 4.4), (-.6, 3.9), 40); q.axes(ticks={2: "$c$"}, origin=None); return q
f = lambda x: 1 + .5*x + .35*sin(1.6*x); a = cell("b1"); a.curve(f, -.4, 4.1); a.dot((2, f(2)), None, color=GIVEN, on=on(f)); drop(a, 2, f(2))
b = cell("b2"); b.curve(f, -.4, 4.1); hole(b, (2, f(2))); drop(b, 2, f(2) - .12)
c = cell("b3"); c.curve(f, -.4, 4.1); hole(c, (2, f(2))); c.dot((2, 3.1), "$f(c)$", at="e", color=ASK); drop(c, 2, f(2) - .12)
g1, g2 = (lambda x: .4*x + .6), (lambda x: 3.2 - .25*(x - 2)); d = cell("b4"); d.curve(g1, -.4, 2); d.curve(g2, 2, 4.1); hole(d, (2, g2(2))); d.dot((2, g1(2)), None, color=GIVEN, on=on(g1)); drop(d, 2, g1(2))
fig("breaks", panels([a, b, c, d], captions=["continuous at $c$", "no value at $c$", "value in the wrong place", "jump"]))

g = lambda x: 3*x - 7; assert g(1) == -4 and g(4) == 5; p = Plot("glue", (-1.8, 7), (-5.2, 6.4), 42); p.axes(ticks=[1, 4], yticks=[5]); p.text((0, -4), "$-4$", at="ne", size=13)
p.seg((-1.6, -4), (1, -4), color=GIVEN, w=3); p.seg((1, g(1)), (4, g(4)), color=GIVEN, w=3); p.seg((4, 5), (6.6, 5), color=GIVEN, w=3); p.dot((1, -4), None, color=ASK, on=on(g)); p.dot((4, 5), None, color=ASK, on=on(g)); p.text((2.75, g(2.75)), "$y = 3x - 7$", at="e", color=GIVEN); fig("glue", p)

a = Plot("f1", (-2.4, 3.5), (-2.5, 2.7), 46); a.axes(ticks=[-2, -1, 1, 2, 3], yticks=[-2, 1, 2], origin=None); a.text((0, -1), "$-1$", at="se", size=13)
b = Plot("f2", (-2.4, 3.5), (-1.2, 2), 46); b.axes(ticks=[-2, -1, 1, 2, 3], yticks=[1], origin=None)
for n in range(-2, 3):
    assert math.floor(n + .5) == n; a.seg((n, n), (n + 1, n), color=GIVEN, w=3); a.dot((n, n), None, color=GIVEN); hole(a, (n + 1, n)); b.seg((n, 0), (n + 1, 1), color=GIVEN, w=3); b.dot((n, 0), None, color=GIVEN); hole(b, (n + 1, 1))
fig("floor", panels([a, b], captions=["$y = [x]$", "$y = x - [x]$"]))

# ---------------------------------------------------------------- 5.3
def cell(name): q = Plot(name, (-2.1, 2.3), (-1.7, 2.1), 46); q.axes(origin=None); return q
cb = lambda x: math.copysign(abs(x)**(1/3), x); a = cell("n1"); a.seg((-1.8, 1.8), O, color=GIVEN, w=3); a.seg(O, (1.8, 1.8), color=GIVEN, w=3); a.dot(O, None, color=ASK)
b = cell("n2"); b.param(lambda t: t**3, lambda t: t, -1.22, 1.22, w=3); assert abs(cb(1.1**3) - 1.1) < 1e-12; b.dot(O, None, color=ASK)
c = cell("n3"); c.param(lambda t: t**3, lambda t: t*t, -1.22, 1.22, w=3); c.dot(O, None, color=ASK)
d = cell("n4"); d.seg((-1.8, -1), (0, -1), color=GIVEN, w=3); d.seg((0, 1), (1.8, 1), color=GIVEN, w=3); hole(d, (0, -1)); d.dot((0, 1), None, color=ASK)
fig("nodiff", panels([a, b, c, d], captions=["corner", "upright tangent", "sharp tip", "jump"]))

# ---------------------------------------------------------------- 5.5, 5.6
p = Plot("circle", (-6.2, 9.6), (-7.2, 7.2), 30); p.axes(ticks=None); p.param(lambda t: 5*cos(t), lambda t: 5*sin(t), 0, 2*pi, w=2.8)
for sg in (1, -1):
    P = (3, 4*sg); m = -3/(4*sg); assert abs(3*3 + P[1]**2 - 25) < 1e-12 and abs(m*(P[1]/3) + 1) < 1e-12; p.seg(O, P, color=HELP, w=1.6, expect=5); p.seg((3 - 3.2, P[1] - 3.2*m), (3 + 3.4, P[1] + 3.4*m), color=ANS, w=2.4)
    p.perp(O, P, (3 + 3.4, P[1] + 3.4*m)); p.dot(P, "(3, 4)" if sg > 0 else "(3, −4)", at="ne" if sg > 0 else "se", color=ASK); p.text((6.4, P[1] + 3.4*m), "slope $" + ("-" if sg > 0 else "") + "\\frac{3}{4}$", at="e", color=ANS, size=14)
fig("circle", p)

a = Plot("i1", (-1.9, 2), (-2, 2.1), 62); a.axes(ticks=[-1, 1], yticks={-pi/2: "$-\\frac{\\pi}{2}$", pi/2: "$\\frac{\\pi}{2}$"}, origin=None); a.param(sin, lambda t: t, -pi/2, pi/2, w=3); tangent(a, math.asin, 0, 1.3, 1.3, 1, color=ANS, w=2); a.seg((1, pi/2), (1, 0), color=HELP, w=1.2, dash="3 3"); a.seg((-1, -pi/2), (-1, 0), color=HELP, w=1.2, dash="3 3")
b = Plot("i2", (-4.6, 4.7), (-2.3, 2.4), 40, yunit=62); b.axes(ticks=[-1, 1], origin=None); b.text((0, pi/2), "$\\frac{\\pi}{2}$", at="nw", size=13); b.text((0, -pi/2), "$-\\frac{\\pi}{2}$", at="sw", size=13); b.curve(math.atan, -4.4, 4.4, w=3); tangent(b, math.atan, 0, 1.3, 1.3, 1, color=ANS, w=2); b.seg((-4.4, pi/2), (4.4, pi/2), color=ORANGE, w=1.6, dash=DASH); b.seg((-4.4, -pi/2), (4.4, -pi/2), color=ORANGE, w=1.6, dash=DASH)
fig("invslope", panels([a, b], captions=["$y = $ sin⁻¹ $x$", "$y = $ tan⁻¹ $x$"]))

f = lambda x: math.asin(2*x/(1 + x*x)); assert abs(slope(f, .5) - 2/1.25) < 1e-6 and abs(slope(f, 2) + 2/5) < 1e-6 and abs(f(3) - (pi - 2*math.atan(3))) < 1e-12
p = Plot("foldtan", (-5, 5.2), (-2, 2.1), 58); p.axes(ticks=[-1, 1], yticks={-pi/2: "$-\\frac{\\pi}{2}$", pi/2: "$\\frac{\\pi}{2}$"}, origin=None)
for l, r in ((-4.8, -1), (-1, 1), (1, 4.8)): p.curve(f, l, r, w=3)
for s in (1, -1): p.dot((s, s*pi/2), None, color=ASK, on=on(f)); drop(p, s, s*pi/2)
p.text((.05, -1), "slope $\\frac{2}{1 + x^2}$", at="e", size=14, color=ANS); p.text((2.4, f(2.4)), "slope $-\\frac{2}{1 + x^2}$", at="ne", size=14, color=ANS); fig("foldtan", p)

# ---------------------------------------------------------------- 5.7, 5.9
p = Plot("mirror", (-3, 4.4), (-3, 4.4), 62); p.axes(ticks=[1], yticks=[1]); p.seg((-2.6, -2.6), (4, 4), color=HELP, w=1.6, dash=DASH); p.curve(exp, -2.8, log(4.1), w=3); p.curve(log, exp(-2.7), 4.1, color=ORANGE, w=3)
tangent(p, exp, 0, 1.3, 1.3, 1, color=ANS, w=2); tangent(p, log, 1, 1.3, 1.3, 1, color=ANS, w=2); p.dot((0, 1), None, on=on(exp)); p.dot((1, 0), None, on=on(log)); p.text((1.1, exp(1.1)), "$y = e^x$", at="w", color=GIVEN); p.text((3.3, log(3.3)), "$y = \\log_e x$", at="se", color=ORANGE); p.text((4, 4), "$y = x$", at="ne", color=HELP); fig("mirror", p)

X, Y = (lambda t: t - sin(t)), (lambda t: 1 - cos(t)); p = Plot("cycloid", (-1, 7.4), (-.7, 3), 74); p.axes(ticks={pi: "$\\pi$", 2*pi: "$2\\pi$"}); p.param(X, Y, 0, 2*pi, w=3); t = pi/2; C, P = (t, 1), (X(t), Y(t)); assert abs(dist(C, P) - 1) < 1e-12
m = sin(t)/(1 - cos(t)); assert abs(m - 1) < 1e-12; p.param(lambda u: C[0] + cos(u), lambda u: C[1] + sin(u), 0, 2*pi, color=HELP, w=1.6); p.seg(C, P, color=HELP, w=1.6, expect=1); p.dot(C, None, color=HELP); p.seg((P[0] - .75, P[1] - .75), (P[0] + 1.15, P[1] + 1.15), color=ANS, w=2.4); p.dot(P, "$P$", at="nw", color=ASK)
p.text((P[0] + 1.15, P[1] + 1.15), "slope $1$", at="n", color=ANS, size=14); p.seg((pi - 1, 2), (pi + 1, 2), color=ANS, w=2.4); assert abs(Y(pi) - 2) < 1e-12; p.dot((pi, 2), None); p.text((pi + 1, 2), "slope $0$", at="e", color=ANS, size=14); fig("cycloid", p)

# ---------------------------------------------------------------- JEE part
f = lambda x: abs(x*x - 1); a = Plot("a1", (-2.1, 2.3), (-.5, 2.9), 54); a.axes(ticks=[-1, 1], origin=None); [a.curve(f, l, r, w=3) for l, r in ((-1.9, -1), (-1, 1), (1, 1.9))]; a.dot((1, 0), None, color=ASK, on=on(f)); a.dot((-1, 0), None, color=ASK, on=on(f))
f = lambda x: abs(x)**3; b = Plot("a2", (-2.1, 2.3), (-.5, 2.9), 54); b.axes(origin=None); b.curve(f, -1.38, 1.38, w=3); tangent(b, f, 0, .8, .8, 0, color=ANS, w=2.4); b.dot(O, None, color=ASK); fig("absflip", panels([a, b], captions=["$y = |x^2 - 1|$", "$y = |x^3|$"]))

def wig(name, f, g, x0, unit, yunit):
    p = Plot(name, (-x0*1.12, x0*1.18), (-g(x0)*1.12, g(x0)*1.2), unit, yunit=yunit); p.axes(origin=None); p.curve(g, -x0, x0, color=ORANGE, w=1.8, dash=DASH); p.curve(lambda x: -g(x), -x0, x0, color=ORANGE, w=1.8, dash=DASH)
    for sg in (1, -1):                                                # equal steps in 1/x, so that every swing is drawn smoothly
        q = [(sg/u, f(sg/u)) for u in (1/x0 + i*.05 for i in range(1700))]; assert all(abs(y) <= abs(g(x)) + 1e-12 for x, y in q); p._path(q, GIVEN, 1.8, None)
    return p
fig("wiggle", panels([wig("w1", lambda x: x*sin(1/x), lambda x: x, .5, 270, 270), wig("w2", lambda x: x*x*sin(1/x), lambda x: x*x, .3, 450, 1500)], captions=["$n = 1$: between $y = x$ and $y = -x$", "$n = 2$: between $y = x^2$ and $y = -x^2$"]))

f = lambda x: .55*(x - 1.1)*(x - 2.6)*(x - 4.3) + 2.6; a, b, k = .6, 5, 2.6; assert f(a) < k < f(b); p = Plot("ivp", (-.8, 6.4), (-.7, 6.9), 52); p.axes(ticks={a: "$a$", b: "$b$", 1.1: "$c$"}, yticks={f(a): "$f(a)$", k: "$k$", f(b): "$f(b)$"}, origin=None)
p.seg((0, k), (6, k), color=ORANGE, w=1.8, dash=DASH); p.curve(f, a, b, w=3); p.dot((a, f(a)), None, color=GIVEN, on=on(f)); p.dot((b, f(b)), None, color=GIVEN, on=on(f)); [p.dot((x, k), None, color=ASK, on=on(f)) for x in (1.1, 2.6, 4.3)]; drop(p, 1.1, k); drop(p, a, f(a)); drop(p, b, f(b)); fig("ivp", p)

def cell(name): q = Plot(name, (-.5, 4), (-.6, 3), 44); q.axes(ticks={.6: "$a$", 3.2: "$b$"}, origin=None); return q
a = cell("r1"); g = lambda x: .8 + .65*(x - .6); a.seg((.6, g(.6)), (3.2, g(3.2)), color=GIVEN, w=3); a.dot((.6, .8), None, color=GIVEN); hole(a, (3.2, g(3.2))); a.dot((3.2, .8), None, color=GIVEN); drop(a, .6, .8); drop(a, 3.2, .8)
b = cell("r2"); b.seg((.6, .8), (1.9, 2.4), color=GIVEN, w=3); b.seg((1.9, 2.4), (3.2, .8), color=GIVEN, w=3); b.dot((.6, .8), None, color=GIVEN); b.dot((3.2, .8), None, color=GIVEN); b.dot((1.9, 2.4), None, color=ASK); drop(b, .6, .8); drop(b, 3.2, .8)
g = lambda x: .6 + .28*(x - .6)**1.0 + .19*(x - .6)**2; c = cell("r3"); c.curve(g, .6, 3.2, w=3); assert slope(g, .7) > .2; c.dot((.6, g(.6)), None, color=GIVEN); c.dot((3.2, g(3.2)), None, color=GIVEN); drop(c, .6, g(.6)); drop(c, 3.2, g(3.2)); fig("rollefail", panels([a, b, c], cols=3, captions=["jump at the end", "corner", "different heights"]))

f = lambda x: .9 + 1.5*sin(pi*(x - .6)/3.2); cc = 2.2; a = Plot("m1", (-.5, 4.6), (-.6, 3.4), 56); a.axes(ticks={.6: "$a$", cc: "$c$", 3.8: "$b$"}, origin=None); assert abs(f(.6) - f(3.8)) < 1e-12; a.curve(f, .6, 3.8, w=3); tangent(a, f, cc, 1.1, 1.1, 0, color=ANS, w=2.4)
a.dot((.6, f(.6)), None, color=GIVEN); a.dot((3.8, f(3.8)), None, color=GIVEN); a.dot((cc, f(cc)), None, color=ASK); drop(a, .6, f(.6)); drop(a, 3.8, f(3.8)); drop(a, cc, f(cc))
f = lambda x: .7 + 1.25*sqrt(x - .5); u, v = .6, 3.8; k = (f(v) - f(u))/(v - u); cc = .5 + (1.25/(2*k))**2; assert u < cc < v; b = Plot("m2", (-.5, 4.6), (-.6, 3.4), 56); b.axes(ticks={u: "$a$", cc: "$c$", v: "$b$"}, origin=None); b.curve(f, u, v, w=3); b.seg((u, f(u)), (v, f(v)), color=ORANGE, w=2); tangent(b, f, cc, 1.1, 1.5, k, color=ANS, w=2.4)
b.dot((u, f(u)), "$A$", at="w", color=GIVEN); b.dot((v, f(v)), "$B$", at="e", color=GIVEN); b.dot((cc, f(cc)), None, color=ASK); drop(b, u, f(u)); drop(b, v, f(v)); drop(b, cc, f(cc)); fig("mvt", panels([a, b], captions=["Rolle", "Lagrange"]))

# ---------------------------------------------------------------- tests
p = Plot("test_eight", (-5, 5.4), (-3.8, 4.1), 38); p.axes(ticks=[-2, 2], yticks=[-3, 3]); p.param(lambda t: 4*sin(t), lambda t: 3*sin(2*t), 0, 2*pi, n=600, w=2.8); fig("test_eight", p)
A, B, C = (0, 1), (2, 5), (6, 3); p = Plot("test_broken", (-.8, 7.2), (-.8, 6.2), 46); p.axes(ticks=[2, 4, 6], yticks=[1, 3, 5]); p.seg(A, B, color=GIVEN, w=3); p.seg(B, C, color=GIVEN, w=3); [p.dot(q, None, color=GIVEN) for q in (A, B, C)]
p.seg((0, 5), B, color=HELP, w=1.2, dash="3 3"); p.seg((2, 0), B, color=HELP, w=1.2, dash="3 3"); p.seg((0, 3), C, color=HELP, w=1.2, dash="3 3"); p.seg((6, 0), C, color=HELP, w=1.2, dash="3 3"); fig("test_broken", p)
d = lambda x: min(x - math.floor(x), math.ceil(x) - x); p = Plot("test_saw", (-.4, 4.6), (-.25, .85), 100); p.axes(ticks=[1, 2, 3, 4], yticks={.5: "$\\frac{1}{2}$"})
for n in range(4): assert d(n + .5) == .5 and d(n) == 0; p.seg((n, 0), (n + .5, .5), color=GIVEN, w=3); p.seg((n + .5, .5), (n + 1, 0), color=GIVEN, w=3)
fig("test_saw", p)
p = Plot("test_passage", (-7, 7.4), (-7, 7.4), 27); p.axes(ticks=None); p.seg((-6.6, -6.6), (6.6, 6.6), color=HELP, w=1.6, dash=DASH); p.param(lambda y: y - sin(y)/2, lambda y: y, -6.6, 6.6, n=500, w=2.8); p.text((6.6, 6.6), "$y = x$", at="nw", color=HELP, size=14); fig("test_passage", p)
