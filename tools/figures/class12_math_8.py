"""Figures for class 12 Maths Ch 8, Application of Integrals -> assets/img/class12/math/8/*.svg

Every region is filled between the curves' own equations. Every area written in a figure is recomputed with Simpson's rule, and every
crossing point is checked in both equations.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/8")
pi, sin, cos, tan, exp, log = math.pi, math.sin, math.cos, math.tan, math.exp, math.log
O = (0, 0); PURPLE_FILL = "#e1d5f0"
sqrt = lambda x: math.sqrt(max(0, x))


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def near(a, b, e=1e-9): assert abs(a - b) < e, (a, b)
def on(f): return lambda x, y: y - f(x)
def area(f, a, b, n=2000):
    h = (b - a)/n; return h/3*(f(a) + f(b) + sum((4 if k % 2 else 2)*f(a + k*h) for k in range(1, n)))
def meet(f, g, *xs):
    for x in xs: near(f(x), g(x), 1e-7)
def drop(p, x, y, **kw): p.seg((x, 0), (x, y), color=HELP, w=1.2, dash="3 3", **kw)
def across(p, x, y): p.seg((0, y), (x, y), color=HELP, w=1.2, dash="3 3")
def sideways(p, f, g, c, d, n=120, **kw):
    """The region between x = f(y) (right) and x = g(y) (left) from y = c to d."""
    ys = [c + (d - c)*k/n for k in range(n + 1)]; p.region([(f(y), y) for y in ys] + [(g(y), y) for y in reversed(ys)], **kw)
def bar(p, x, w, lo, hi, fill=FILL_ORANGE):
    q = [(x - w/2, lo), (x + w/2, lo), (x + w/2, hi), (x - w/2, hi)]; p.region(q, fill=fill, opacity=1)
    for a, b in zip(q, q[1:] + q[:1]): p.seg(a, b, color=ORANGE, w=1.4)
def flat(p, y, w, lo, hi, fill=FILL_ORANGE):
    q = [(lo, y - w/2), (hi, y - w/2), (hi, y + w/2), (lo, y + w/2)]; p.region(q, fill=fill, opacity=1)
    for a, b in zip(q, q[1:] + q[:1]): p.seg(a, b, color=ORANGE, w=1.4)
def arc(c, r, a, b, n=90): return [(c[0] + r*cos(a + (b - a)*k/n), c[1] + r*sin(a + (b - a)*k/n)) for k in range(n + 1)]


# ---------------------------------------------------------------- 8.1
f = lambda x: 1.1 + .16*x*x; a, b = .8, 4
def strips(n):
    p = Plot(f"strips{n}", (-.4, 4.8), (-.5, 4.3), 52); p.axes(ticks={a: "$a$", b: "$b$"}, origin=None); h = (b - a)/n
    for k in range(n): x = a + (k + .5)*h; bar(p, x, h, 0, f(x - h/2), fill=FILL_BLUE)
    p.curve(f, .5, 4.2, w=3); return p
fig("strips", panels([strips(4), strips(16)], cols=2, captions=["4 strips: small gaps", "16 strips: hardly any gap"]))

p = Plot("strip", (-.5, 4.9), (-.6, 4.4), 72); p.axes(ticks={a: "$a$", 2.4: "$x$", b: "$b$"}); p.between(f, 0, a, b); bar(p, 2.4, .2, 0, f(2.4))
p.curve(f, .4, 4.4, w=3); p.seg((a, 0), (a, f(a)), w=1.6); p.seg((b, 0), (b, f(b)), w=1.6); p.text((2.5, 1), "height $y$", at="e", color=ORANGE); p.text((2.3, 2.35), "width $dx$", at="nw", color=ORANGE)
p.text((3.7, 3.45), "$y = f(x)$", at="nw", color=GIVEN); fig("strip", p)

g = lambda y: 1 + .22*y*y; c, d = .7, 3.3; p = Plot("flat", (-.5, 4.6), (-.5, 4), 72); p.axes(yticks={c: "$c$", 2.1: "$y$", d: "$d$"}); sideways(p, g, lambda y: 0, c, d); flat(p, 2.1, .2, 0, g(2.1))
p.param(g, lambda t: t, .3, 3.65, w=3); p.seg((0, c), (g(c), c), w=1.6); p.seg((0, d), (g(d), d), w=1.6); p.text((.95, 2.2), "length $x$", at="n", color=ORANGE); p.text((g(2.1), 2.1), "width $dy$", at="e", color=ORANGE); p.text((3.0, 2.9), "$x = g(y)$", at="se", color=GIVEN); fig("flat", p)

def both(kind):
    p = Plot("both" + kind, (-.4, 2.9), (-.6, 5), 78, yunit=62); p.axes(ticks=[2], yticks=[4]); p.between(lambda x: 4, lambda x: x*x, 0, 2)
    if kind == "v": bar(p, 1.1, .13, 1.21, 4); p.text((1.03, 3.2), "$4 - x^2$", at="w", color=ORANGE)
    else: flat(p, 2.25, .17, 0, 1.5); p.text((.75, 2.35), r"$\sqrt{y}$", at="n", color=ORANGE)
    p.curve(lambda x: x*x, 0, 2.17, w=3); p.seg((0, 4), (2, 4), w=2); p.dot((2, 4), None, on=on(lambda x: x*x)); drop(p, 2, 4); p.text((2.1, 4.35), "$y = x^2$", at="e", color=GIVEN); return p
near(area(lambda x: 4 - x*x, 0, 2), 16/3, 1e-8); near(4**1.5*2/3, 16/3); fig("bothways", panels([both("v"), both("h")], cols=2, captions=["upright strips, $x$ from 0 to 2", "flat strips, $y$ from 0 to 4"]))

# ---------------------------------------------------------------- 8.2
f = lambda x: x*x - 4*x + 3; near(area(f, 0, 1), 4/3, 1e-8); near(area(f, 1, 3), -4/3, 1e-8); near(area(f, 3, 4), 4/3, 1e-8)
p = Plot("signs", (-.7, 4.7), (-1.5, 3.7), 74); p.axes(ticks=[1, 3, 4], yticks=[3]); p.between(f, 0, 0, 1); p.between(f, 0, 1, 3, fill=FILL_ORANGE); p.between(f, 0, 3, 4); p.curve(f, -.15, 4.15, w=3); drop(p, 4, 3)
p.text((.3, .65), r"$\frac{4}{3}$", color=GIVEN); p.text((2, -.52), r"$\frac{4}{3}$", color=ORANGE); p.text((3.72, .65), r"$\frac{4}{3}$", color=GIVEN); p.text((2.1, 2), "$y = x^2 - 4x + 3$", color=GIVEN); fig("signs", p)

f = lambda x: 3*x + 2; near(area(f, -1, -2/3), -1/6); near(area(f, -2/3, 1), 25/6)
p = Plot("line", (-1.9, 1.9), (-1.7, 5.7), 88, yunit=52); p.axes(ticks={1: "$1$"}, yticks=[5], origin=None); p.text((-1, 0), "$-1$", at="n", size=13); p.region([(-1, 0), (-1, -1), (-2/3, 0)], fill=FILL_ORANGE); p.region([(-2/3, 0), (1, 0), (1, 5)])
p.curve(f, -1.15, 1.13, w=3); p.seg((-1, 0), (-1, -1), w=1.8); p.seg((1, 0), (1, 5), w=1.8); across(p, 1, 5); p.dot((-2/3, 0), r"$-\frac{2}{3}$", at="se", on=on(f)); p.text((.55, 1.3), r"$\frac{25}{6}$", color=GIVEN); p.text((-1, -.6), r"$\frac{1}{6}$", at="w", color=ORANGE); p.text((-.05, 3.4), "$y = 3x + 2$", at="w", color=GIVEN); fig("line", p)

p = Plot("cosine", (-.6, 7), (-1.5, 1.6), 62, yunit=66); p.axes(ticks={pi/2: r"$\frac{\pi}{2}$", 3*pi/2: r"$\frac{3\pi}{2}$", 2*pi: r"$2\pi$"}, yticks=[-1, 1]); p.between(cos, 0, 0, pi/2); p.between(cos, 0, pi/2, 3*pi/2, fill=FILL_ORANGE); p.between(cos, 0, 3*pi/2, 2*pi); p.curve(cos, 0, 2*pi, w=3)
near(area(cos, pi/2, 3*pi/2), -2, 1e-8); p.text((.55, .4), "1", color=GIVEN, bold=True); p.text((pi, -.5), "2", color=ORANGE, bold=True); p.text((5.75, .4), "1", color=GIVEN, bold=True); p.text((1.1, .75), "$y =$ cos $x$", at="e", color=GIVEN); fig("cosine", p)

# ---------------------------------------------------------------- 8.3
def circ(kind):
    p = Plot("c" + kind, (-2.6, 2.7), (-2.6, 2.7), 50); p.axes(ticks=None, yticks=None, origin=None); p.text((2, 0), "$a$", at="se"); p.text((0, 2), "$a$", at="nw"); p.region([O] + arc(O, 2, 0, pi/2)); y = 1.2; x = 1.6
    bar(p, y, .14, 0, 1.6) if kind == "v" else flat(p, y, .14, 0, 1.6)
    p.conic(A=1, C=1, F=-4, w=3); p.dot((1.2, 1.6) if kind == "v" else (1.6, 1.2), "$(x, y)$", at="ne", on=lambda x, y: x*x + y*y - 4); p.text((-.1, -.1), "$O$", at="sw"); return p
fig("circle", panels([circ("v"), circ("h")], cols=2, captions=["$dA = y$ $dx$", "$dA = x$ $dy$"]))

A, B = 3, 1.8; p = Plot("ellipse", (-3.5, 3.6), (-3.4, 3.5), 56); p.axes(ticks=None, yticks=None, origin=None); p.text((-3, 0), "$-a$", at="sw"); p.text((3, 0), "$a$", at="se"); p.text((0, 1.8), "$b$", at="nw"); p.param(lambda t: A*cos(t), lambda t: A*sin(t), 0, 2*pi, color=HELP, dash=DASH, w=2)
p.region([(A*cos(t*pi/60), B*sin(t*pi/60)) for t in range(121)]); x = 1.2; Y = sqrt(A*A - x*x); y = B/A*Y; bar(p, x, .15, 0, y); p.param(lambda t: A*cos(t), lambda t: B*sin(t), 0, 2*pi, w=3)
p.seg((x, y), (x, Y), color=HELP, w=1.4, dash="3 3"); p.dot((x, Y), "$(x, Y)$", at="ne", color=HELP); p.dot((x, y), "$(x, y)$", at="ne", on=lambda x, y: x*x/9 + y*y/3.24 - 1); fig("ellipse", p)

f = lambda x: x*x*.6; p = Plot("twothirds", (-3, 3.1), (-.7, 4.2), 62); p.axes(ticks={2.4: "$h$"}, yticks=None, origin=None); k = f(2.4); near(area(lambda x: k - f(x), -2.4, 2.4), 2/3*4.8*k, 1e-8)
p.between(lambda x: k, f, -2.4, 2.4); p.between(f, 0, -2.4, 2.4, fill=FILL_ORANGE)
for u, v in (((-2.4, 0), (-2.4, k)), ((2.4, 0), (2.4, k)), ((-2.4, k), (2.4, k)), ((-2.4, 0), (2.4, 0))): p.seg(u, v, w=1.8)
p.curve(f, -2.5, 2.5, w=3); p.text((-.95, 2.4), r"$\frac{2}{3}$ of the box", color=GIVEN, bold=True); p.text((2.02, .75), r"$\frac{1}{6}$", color=ORANGE); p.text((-2.02, .75), r"$\frac{1}{6}$", color=ORANGE); fig("twothirds", p)

r, c0 = 3, 1.5; th = math.acos(c0/r); H = sqrt(r*r - c0*c0); p = Plot("segment", (-3.4, 3.6), (-3.4, 3.4), 54); p.axes(ticks=None, origin=None); p.region([O, (c0, -H), (c0, H)], fill=FILL_ORANGE); p.region(arc(O, r, -th, th))
p.conic(A=1, C=1, F=-9, w=2.6); p.seg(O, (c0, H), w=2, expect=3); p.seg(O, (c0, -H), w=2); p.seg((c0, H), (c0, -H), w=2.4); p.angle(O, (3, 0), (c0, H), r"$\alpha$", r=34, color=ASK, expect=60); p.text((.75, H/2), "$r$", at="nw"); p.text((0, 0), "$O$", at="sw"); p.text((c0, -.02), "$c$", at="se", size=14); fig("segment", p)
near(2*area(lambda y: sqrt(9 - y*y) - c0, 0, H, 4000), 9*th - c0*H, 1e-5)

# ---------------------------------------------------------------- 8.4
f = lambda x: 3.1 - .3*(x - 2)**2; g = lambda x: .8 + .25*(x - 1.5)**2
def twocurves(name, s):
    p = Plot(name, (-.5, 4.5), (-1.7, 3.7), 56); p.axes(ticks={.7: "$a$", 3.4: "$b$"}, origin="$O$" if s == 0 else None); F, G = (lambda x: f(x) - s), (lambda x: g(x) - s); p.between(F, G, .7, 3.4); bar(p, 2, .16, G(2), F(2))
    p.curve(F, .3, 3.65, w=3); p.curve(G, .3, 3.65, w=3, color=ORANGE)
    for x in (.7, 3.4): p.seg((x, G(x)), (x, F(x)), w=1.8); p.seg((x, 0), (x, G(x)), w=1, color=HELP, dash="3 3")
    p.text((2.1, (F(2) + G(2))/2), "$f - g$", at="e", color=INK); p.text((1.2, F(1.2)), "$f$", at="nw", color=GIVEN); p.text((1.2, G(1.2)), "$g$", at="s", color=ORANGE); return p
fig("between", panels([twocurves("b1", 0), twocurves("b2", 1.7)], cols=2, captions=["both above the axis", "slid down: same strips"]))

f, g = (lambda x: x**3 - x*x), (lambda x: 2*x); meet(f, g, -1, 0, 2); near(area(lambda x: f(x) - g(x), -1, 0), 5/12, 1e-8); near(area(lambda x: g(x) - f(x), 0, 2), 8/3, 1e-8)
p = Plot("crossing", (-2, 3), (-2.7, 4.9), 88, yunit=56); p.axes(ticks=[1, 2], yticks=[4], origin=None); p.between(f, g, -1, 0, fill=FILL_ORANGE); p.between(g, f, 0, 2); p.curve(f, -1.13, 2.08, w=3); p.curve(g, -1.25, 2.3, w=3, color=ORANGE); drop(p, 2, 4); across(p, 2, 4)
p.dot((-1, -2), "$(-1, -2)$", at="w", on=on(f)); p.dot((2, 4), "$(2, 4)$", at="e", on=on(f)); p.dot(O); p.text((1.15, 1.2), r"$\frac{8}{3}$", color=GIVEN); p.text((-.3, -1.4), r"$\frac{5}{12}$", color=ORANGE); p.text((1.0, 2.3), "$y = 2x$", at="nw", color=ORANGE); p.text((2.02, 1.1), "$y = x^3 - x^2$", at="e", color=GIVEN); fig("crossing", p)

def side(kind):
    p = Plot("s" + kind, (-.7, 5), (-1.9, 2.9), 58); p.axes(ticks=[1, 4], yticks={2: "2", -1: "$-1$"}, origin=None); sideways(p, lambda y: y + 2, lambda y: y*y, -1, 2)
    if kind == "h": flat(p, 1, .13, 1, 3)
    else: bar(p, .55, .13, -sqrt(.55), sqrt(.55), fill=FILL_GREEN); bar(p, 2.4, .13, .4, sqrt(2.4)); p.seg((1, -1), (1, 1), color=HELP, w=1.6, dash="3 3")
    p.conic(C=1, D=-1, w=3); p.seg((.6, -1.4), (4.7, 2.7), color=ORANGE, w=3); p.dot((4, 2), None, on=lambda x, y: y*y - x); p.dot((1, -1), None, on=lambda x, y: x - y - 2); return p
near(area(lambda y: y + 2 - y*y, -1, 2), 4.5, 1e-8); fig("sideways", panels([side("v"), side("h")], cols=2, captions=["upright strips: two kinds", "flat strips: one kind"]))

P, Q, R = (-1, 2), (1, 5), (3, 1); near(abs((Q[0] - P[0])*(R[1] - P[1]) - (R[0] - P[0])*(Q[1] - P[1]))/2, 7); p = Plot("triangle", (-1.9, 3.9), (-.6, 5.6), 62); p.axes(ticks=[-1, 1, 3], origin=None); p.region([P, Q, R])
for u, v in ((P, Q), (Q, R), (P, R)): p.seg(u, v, color=GIVEN, w=2.6)
m = (1, 1.5); p.seg(Q, m, color=ASK, w=1.8, dash=DASH, expect=3.5); drop(p, -1, 2); drop(p, 3, 1); p.dot(P, "$P(-1, 2)$", at="nw"); p.dot(Q, "$Q(1, 5)$", at="ne"); p.dot(R, "$R(3, 1)$", at="e"); fig("triangle", p)

# ---------------------------------------------------------------- JEE
f, g = (lambda x: 2**x), (lambda x: 6 - x); meet(f, g, 2); p = Plot("ineq", (-.8, 6.8), (-.7, 6.7), 50); p.axes(ticks=[2, 6], yticks=[1, 4]); p.between(f, 0, 0, 2); p.between(g, 0, 2, 6, fill=FILL_ORANGE); p.curve(f, -.7, 2.6, w=3); p.curve(g, -.4, 6.5, w=3, color=ORANGE); p.dot((2, 4), "$(2, 4)$", at="e", on=on(f)); drop(p, 2, 4)
p.text((2.5, 5.7), "$y = 2^x$", at="e", color=GIVEN); p.text((4.6, 1.5), "$y = 6 - x$", at="ne", color=ORANGE); near(area(f, 0, 2) + 8, 3/log(2) + 8, 1e-8); fig("ineq", p)

near(area(lambda x: 3 - abs(x) - (abs(x) - 1), -2, 2), 8, 1e-6); f, g = (lambda x: 3 - abs(x)), (lambda x: abs(x) - 1); meet(f, g, -2, 2); p = Plot("mod", (-3, 3.1), (-1.8, 3.7), 60); p.axes(ticks=[-2, 2], yticks={3: "3", -1: "$-1$"}, origin=None); p.region([O[:1] + (3,), (2, 1), (0, -1)], fill=FILL_ORANGE); p.region([(0, 3), (-2, 1), (0, -1)])
for s in (-1, 1): p.seg((0, 3), (2.7*s, .3), color=GIVEN, w=3); p.seg((0, -1), (2.7*s, 1.7), color=ORANGE, w=3)
p.text((1.2, 2.1), "$y = 3 - |x|$", at="ne", color=GIVEN); p.text((2.7, 1.7), "$y = |x| - 1$", at="n", color=ORANGE); p.text((1, 1), "4", bold=True); p.text((-1, 1), "4", bold=True); fig("mod", p)

f, g = (lambda x: .5*x*x - x + .6), (lambda x: .5*x + 1.6); al, be = 1.5 - sqrt(2.25 + 2), 1.5 + sqrt(2.25 + 2); meet(f, g, al, be); d = be - al; near(area(lambda x: g(x) - f(x), al, be), .5*d**3/6, 1e-7)
p = Plot("chord", (-1.3, 4.6), (-.6, 4.5), 62); p.axes(ticks={al: r"$\alpha$", be: r"$\beta$"}, origin=None); p.between(g, f, al, be); p.curve(f, -.95, 4.05, w=3); p.curve(g, -1.1, 4.3, w=3, color=ORANGE); drop(p, al, g(al)); drop(p, be, g(be)); p.dot((al, g(al))); p.dot((be, g(be)))
p.text((1.6, 1.5), r"$\frac{|a|d^3}{6}$", color=GIVEN, size=17); p.dim((al, -.95), (be, -.95), r"$d = \beta - \alpha$", at="s", expect=d); fig("chord", p)

def lean(k):
    p = Plot(f"lean{k}", (-1.6, 1.8), (-1.4, 2.8), 72); p.axes(ticks=None, origin=None); s = (lambda x: x) if k else (lambda x: 0); h = lambda x: sqrt(1 - x*x); X = [cos(pi*j/90) for j in range(91)]; p.region([(x, h(x) + s(x)) for x in X] + [(x, s(x) - h(x)) for x in reversed(X)])
    for x in (-.6, 0, .6): p.seg((x, s(x) - h(x)), (x, s(x) + h(x)), color=ORANGE, w=5)
    p.param(cos, lambda t: sin(t) + s(cos(t)), 0, 2*pi, w=3); return p
fig("lean", panels([lean(0), lean(1)], cols=2, captions=["circle: area $\\pi$", "each strip lifted by $x$: area $\\pi$"]))

f = lambda x: x**3/4 + x/2; X, Y = 2, 3; near(f(X), Y); p = Plot("inverse", (-.6, 3.9), (-.6, 3.9), 74); p.axes(ticks={2: "$b$", 3: "$f(b)$"}, yticks={3: "$f(b)$"}); p.between(f, 0, 0, 2);
p.region([(x/40, f(x/40)) for x in range(81)] + [(0, 3)], fill=FILL_ORANGE); p.region([(f(x/40), x/40) for x in range(81)] + [(3, 0)], fill=FILL_ORANGE)
p.seg((0, 0), (3.6, 3.6), color=HELP, dash=DASH, w=1.4); p.curve(f, 0, 2.18, w=3); p.param(f, lambda t: t, 0, 2.18, color=ORANGE, w=3); p.seg((2, 0), (2, 3), w=1.6); p.seg((0, 3), (2, 3), w=1.6); p.seg((3, 0), (3, 2), w=1.6); p.dot((2, 3), "$(b, f(b))$", at="nw", on=on(f)); p.dot((3, 2), "$(f(b), b)$", at="se")
near(area(f, 0, 2), 2); p.text((3.6, 3.6), "$y = x$", at="w", color=HELP); fig("inverse", p)

t = 4.5; f = sqrt; T = lambda x: sqrt(t) + (x - t)/(2*sqrt(t)); p = Plot("tangent", (-.9, 10), (-.6, 4), 46, yunit=70); p.axes(ticks={t: "$t$", 9: "9"}); p.between(T, f, 0, 9, fill=FILL_ORANGE, opacity=1); p.curve(f, 0, 9.6, w=3); p.curve(T, -.7, 9.6, w=2.6, color=ORANGE); p.seg((9, 0), (9, T(9)), w=1.6); drop(p, t, f(t)); p.dot((t, f(t)), None, on=on(f), color=ASK); p.text((6.6, 2.4), r"$y = \sqrt{x}$", at="se", color=GIVEN); fig("tangent", p)
near((81/2 + 9*t)/(2*sqrt(t)) - 18, 27*math.sqrt(2)/2 - 18)

R = math.sqrt(18); p = Plot("circpar", (-4.8, 5.2), (-4.7, 4.9), 44); p.axes(ticks=None, yticks=[3], origin=None); p.text((3, 0), "3", at="sw", size=13); sideways(p, lambda y: 3, lambda y: y*y/3, -3, 3); p.region(arc(O, R, -pi/4, pi/4), fill=FILL_ORANGE); p.conic(A=1, C=1, F=-18, w=2.8); p.conic(C=1, D=-3, w=2.8, color=ORANGE); p.seg((3, -3), (3, 3), w=1.8)
p.seg(O, (3, 3), color=HELP, dash=DASH, w=1.4); p.seg(O, (3, -3), color=HELP, dash=DASH, w=1.4); p.text((3, 3.35), "$(3, 3)$", at="n"); p.text((3, -3.35), "$(3, -3)$", at="s"); p.dot((3, 3), None, on=lambda x, y: x*x + y*y - 18); p.dot((3, -3), None, on=lambda x, y: y*y - 3*x); fig("circpar", p)
near(2*area(lambda y: sqrt(18 - y*y) - y*y/3, 0, 3), 4.5*pi + 3, 1e-6)

f, g = (lambda x: abs(x*x - 4*x)), (lambda x: x); meet(f, g, 0, 3, 5); p = Plot("folded", (-.8, 6), (-.8, 6), 58); p.axes(ticks=[3, 4, 5], yticks=[4]); p.between(f, g, 0, 3); p.between(g, f, 3, 5, fill=FILL_ORANGE); p.curve(f, 0, 5.1, w=3); p.curve(g, -.5, 5.5, w=3, color=ORANGE); p.dot((3, 3), None, on=on(f)); p.dot((5, 5), None, on=on(f)); drop(p, 3, 3); drop(p, 5, 5)
p.text((1.6, 4.0), "$y = |x^2 - 4x|$", at="n", color=GIVEN); p.text((4.3, 4.3), "$y = x$", at="nw", color=ORANGE); near(area(lambda x: f(x) - x, 0, 3) + area(lambda x: x - f(x), 3, 4) + area(lambda x: x - f(x), 4, 5), 8.5, 1e-7); fig("folded", p)

f, g = (lambda x: x*x), (lambda x: 6*x - 9); meet(f, g, 3); near(area(f, 0, 3) - area(lambda x: max(0, g(x)), 0, 1.5) - area(g, 1.5, 3), 9/4, 1e-7); p = Plot("roots", (-.7, 4), (-1.3, 10.4), 88, yunit=36); p.axes(x="$p$", y="$q$", ticks={1.5: r"$\frac{3}{2}$", 3: "3"}, yticks=[9]); p.between(f, lambda x: max(0, g(x)), 0, 3, n=240)
p.curve(f, -.5, 3.15, w=3); p.curve(g, 1.5, 3.2, w=2.6, color=ORANGE); p.seg((0, 0), (3, 0), color=ORANGE, w=2.6); drop(p, 3, 9); across(p, 3, 9); p.dot((3, 9), None, on=on(f)); p.dot((1.5, 0), None, on=on(g)); p.dot(O); p.text((1.75, 3.4), "$q = p^2$", at="nw", color=GIVEN); p.text((1.82, 1.5), "$q = 6p - 9$", at="e", color=ORANGE); fig("roots", p)

# ---------------------------------------------------------------- exercises
p = Plot("e_abs", (-6.9, 1.5), (-.7, 4), 46); p.axes(ticks=[-6, -3], yticks=[3]); p.region([(-6, 0), (-6, 3), (-3, 0)]); p.region([(-3, 0), (0, 3), O]); p.seg((-6.6, 3.6), (-3, 0), color=GIVEN, w=3); p.seg((-3, 0), (.6, 3.6), color=GIVEN, w=3); p.seg((-6, 0), (-6, 3), w=1.8); p.text((-3, 2.4), "$y = |x + 3|$", color=GIVEN); fig("e_abs", p)
near(area(lambda x: abs(x + 3), -6, 0), 9)
f = lambda x: x**3; p = Plot("e_cube", (-2.9, 2.1), (-8.7, 3), 70, yunit=28); p.axes(ticks={1: "1"}, yticks=None, origin=None); p.text((0, -8), "$-8$", at="e", size=13); p.between(f, 0, -2, 0, fill=FILL_ORANGE); p.between(f, 0, 0, 1); p.curve(f, -2.04, 1.35, w=3); p.seg((-2, 0), (-2, -8), w=1.8); p.seg((1, 0), (1, 1), w=1.8); across(p, -2, -8); p.text((-2, 0), "$-2$", at="n", size=13); p.text((1.3, 2.2), "$y = x^3$", at="e", color=GIVEN); fig("e_cube", p)
f = lambda x: x*abs(x); p = Plot("e_xabs", (-1.7, 1.8), (-1.7, 1.8), 96); p.axes(ticks={1: "1"}, yticks=None, origin=None); p.between(f, 0, -1, 0, fill=FILL_ORANGE); p.between(f, 0, 0, 1); p.curve(f, -1.25, 1.25, w=3); p.seg((-1, 0), (-1, -1), w=1.8); p.seg((1, 0), (1, 1), w=1.8); p.text((-1, 0), "$-1$", at="n", size=13); p.text((1.15, 1.32), "$y = x|x|$", at="w", color=GIVEN); fig("e_xabs", p)
p = Plot("e_par", (-.6, 3.5), (-.8, 3.8), 70); p.axes(ticks=[1], yticks=[3], origin="$O$"); sideways(p, lambda y: y*y/4, lambda y: 0, 0, 3); flat(p, 2.2, .13, 0, 1.21); p.param(lambda t: t*t/4, lambda t: t, -.7, 3.5, w=3); p.seg((0, 3), (2.25, 3), w=2); p.dot((2.25, 3), None, on=lambda x, y: y*y - 4*x); p.text((1.8, 2.5), "$y^2 = 4x$", at="se", color=GIVEN); fig("e_par", p)

# ---------------------------------------------------------------- pictures for the tests (they must not give the answer away)
f = lambda x: 1.9*sin(3*pi*x/7)*(1 if x < 7/3 else .6 if x < 14/3 else .8); near((area(f, 0, 7/3) + area(f, 14/3, 7))/-area(f, 7/3, 14/3), 3, 1e-6); p = Plot("t_regions", (-.6, 7.9), (-1.9, 2.6), 50); p.axes(ticks=[7]); p.between(f, 0, 0, 7/3); p.between(f, 0, 7/3, 14/3); p.between(f, 0, 14/3, 7); p.curve(f, 0, 7, w=3); p.text((1.25, 2.0), "$y = f(x)$", at="ne", color=GIVEN); fig("t_regions", p)
A, B = 4, 3; p = Plot("t_wedge", (-4.7, 4.9), (-3.7, 3.8), 46); p.axes(ticks=None, yticks=None, origin=None); p.text((4, 0), "4", at="se"); p.text((-4, 0), "$-4$", at="sw"); p.text((0, 3), "3", at="nw"); p.text((0, -3), "$-3$", at="sw"); s = math.sqrt(.5)
for z in (0, pi): p.region([O] + [(A*cos(z - pi/4 + k*pi/120), B*sin(z - pi/4 + k*pi/120)) for k in range(61)])
p.param(lambda t: A*cos(t), lambda t: B*sin(t), 0, 2*pi, w=3)
for z in (1, -1): p.seg((-4.2, -4.2*.75*z), (4.2, 4.2*.75*z), color=ORANGE, w=2.4); near((A*s)*.75, B*s)
p.text((4.2, 3.15), r"$y = \frac{3}{4}x$", at="n", color=ORANGE); fig("t_wedge", p)
h = lambda x: sqrt(9 - x*x); p = Plot("t_lean", (-3.7, 3.9), (-3.9, 9.9), 46, yunit=28); p.axes(ticks=[-3, 3], yticks=None, origin="$O$"); X = [3*cos(pi*j/120) for j in range(121)]; p.region([(x, x*x + h(x)) for x in X] + [(x, x*x - h(x)) for x in reversed(X)]); p.param(lambda t: 3*cos(t), lambda t: 9*cos(t)**2 + 3*sin(t), 0, 2*pi, w=3); fig("t_lean", p)
p = Plot("t_half", (-2.6, 2.7), (-.5, 2.6), 78); p.axes(ticks={-2: "$-2$", 2: "2"}, yticks=None); p.text((0, 2), "2", at="nw"); p.region(arc(O, 2, 0, pi), fill="#eceff1"); p.param(lambda t: 2*cos(t), lambda t: 2*sin(t), 0, pi, w=3); p.seg((-2, 0), (2, 0), color=GIVEN, w=3); P = (.7, .8); r = math.hypot(*P); e = (2*P[0]/r, 2*P[1]/r); p.seg(P, e, color=ASK, w=1.8, dash=DASH); p.seg(P, (.7, 0), color=ORANGE, w=1.8, dash=DASH); p.dot(P, "$P$", at="nw"); fig("t_half", p)
