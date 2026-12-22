"""Figures for class 12 Maths Ch 2, Inverse Trigonometric Functions -> assets/img/class12/math/2/*.svg

Every curve is drawn from its own function, and every marked point and angle is checked against the drawing.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/2")
pi, sin, cos, tan, asin, acos, atan = math.pi, math.sin, math.cos, math.tan, math.asin, math.acos, math.atan
O = (0, 0)


def upright(s): return re.sub(r"\\(sin|cosec|cos|tan|sec|cot)(\^\{-1\})? ?", lambda m: "$" + m.group(1) + "$" + (m.group(2) or "") + "\u2009", s).replace("$$", "")
_text = Plot.text
def _t(self, p, s, *a, **k): return _text(self, p, upright(s), *a, **k)
Plot.text = _t


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def at(a, r=1): return (r*cos(a), r*sin(a))
def arc(p, a, b, r=1, **kw): p.param(lambda t: r*cos(t), lambda t: r*sin(t), a, b, **kw)
def pil(ks, d=2):
    """Tick labels for the multiples k*pi/d."""
    out = {}
    for k in ks:
        g = math.gcd(k, d); n, m = abs(k)//g, d//g; s = "-" if k < 0 else ""; top = "\\pi" if n == 1 else f"{n}\\pi"; out[k*pi/d] = f"${s}{top}$" if m == 1 else f"${s}\\frac{{{top}}}{{{m}}}$"
    return out
def fold_sin(x): return asin(max(-1, min(1, sin(x))))
def fold_cos(x): return acos(max(-1, min(1, cos(x))))


# ---------------------------------------------------------------- 2.1
p = Plot("many", (-2*pi - .5, 2*pi + 1.2), (-1.4, 1.6), 38, yunit=62); p.axes(ticks=pil([-1, 1]) | {k*pi: "" for k in (-2, -1, 1, 2)}, yticks=[-1, 1], origin=None)
for k, side in ((-4, "s"), (-2, "sw"), (2, "sw"), (4, "se")): p.text((k*pi/2, 0), pil([k])[k*pi/2], at=side, size=13)
p.curve(sin, -2*pi, 2*pi, color=HELP, w=2); p.curve(sin, -pi/2, pi/2, color=GIVEN, w=4.5)
p.hline(.5, color=ORANGE, w=1.8, dash=DASH); p.text((2*pi + 1.2, .5), "$y = \\frac{1}{2}$", at="e", color=ORANGE)
for t in (pi/6, 5*pi/6, -7*pi/6, -11*pi/6): p.dot((t, .5), None, on=lambda u, v: v - sin(u), color=ASK if t == pi/6 else INK)
p.seg((pi/6, 0), (pi/6, .5), color=ASK, w=1.3, dash="3 3"); p.text((pi/6, 0), "$\\frac{\\pi}{6}$", at="s", color=ASK, size=13); fig("many", p)

p = Plot("mirror", (-2.1, 2.2), (-2.0, 2.1), 84); p.axes(ticks=pil([-1, 1]) | {-1: "$-1$", 1: "$1$"}, yticks={-1: "$-1$", 1: "$1$"} | pil([-1, 1]), origin=None); p.text(O, "$O$", at="se"); p.line((0, 0), (1, 1), color=HELP, w=1.5, dash=DASH)
p.curve(sin, -pi/2, pi/2, color=GIVEN, w=3); p.param(sin, lambda t: t, -pi/2, pi/2, color=ASK, w=3); p.dot((pi/2, 1), None, on=lambda u, v: v - sin(u), color=GIVEN); p.dot((1, pi/2), None, on=lambda u, v: v - asin(u), color=ASK); p.seg((pi/2, 1), (1, pi/2), color=HELP, w=1.2)
p.text((pi/2, 1), "$(\\frac{\\pi}{2}, 1)$", at="e", color=GIVEN, size=13); p.text((1, pi/2), "$(1, \\frac{\\pi}{2})$", at="n", color=ASK, size=13); p.text((-1.35, -.93), "$y = \\sin x$", at="nw", color=GIVEN); p.text((.12, -1.05), "$y = \\sin^{-1} x$", at="e", color=ASK); p.text((1.95, 1.95), "$y = x$", at="e", color="#455a64", size=13); fig("mirror", p)

# ---------------------------------------------------------------- 2.2
a = Plot("cos1", (-.5, pi + .5), (-1.35, 1.6), 58, yunit=72); a.axes(ticks=pil([1, 2]), yticks=[-1, 1]); a.curve(cos, -.5, pi + .5, color=HELP, w=1.6, dash=DASH); a.curve(cos, 0, pi, color=GIVEN, w=3); a.dot((0, 1), on=lambda u, v: v - cos(u)); a.dot((pi, -1), on=lambda u, v: v - cos(u))
b = Plot("cos2", (-1.5, 1.7), (-.4, 3.7), 62); b.axes(ticks=[-1, 1], yticks=pil([2]) | {pi/2: ""}); b.text((0, pi/2), "$\\frac{\\pi}{2}$", at="ne", size=13); b.param(cos, lambda t: t, 0, pi, color=ASK, w=3); b.dot((-1, pi), on=lambda u, v: v - acos(u)); b.dot((1, 0), on=lambda u, v: v - acos(u)); b.dot((0, pi/2), on=lambda u, v: v - acos(u)); fig("cos", panels([a, b], captions=[upright("$y = \\cos x$"), upright("$y = \\cos^{-1} x$")]))

h = .6; a = Plot("half1", (-1.35, 1.7), (-1.4, 1.45), 92); a.axes(origin=None); arc(a, 0, 2*pi, color=HELP, w=1.4); arc(a, -pi/2, pi/2, w=4.5); a.seg((-1.2, h), (1.35, h), color=ORANGE, w=1.6, dash=DASH); t = asin(h); a.seg(O, at(t), w=2); a.dot(at(t), on=lambda u, v: u*u + v*v - 1, color=ASK); a.angle(O, (1, 0), at(t), None, r=26); a.text((.36, .11), "$\\sin^{-1} x$", at="e", size=13, color=GIVEN); a.text((-1.2, h), "height $x$", at="n", color=ORANGE, size=13)
a.text((0, 1), "$\\frac{\\pi}{2}$", at="ne", size=13); a.text((0, -1), "$-\\frac{\\pi}{2}$", at="se", size=13); w = -.45
b = Plot("half2", (-1.35, 1.6), (-1.4, 1.45), 92); b.axes(origin=None); arc(b, 0, 2*pi, color=HELP, w=1.4); arc(b, 0, pi, w=4.5); b.seg((w, -1.2), (w, 1.25), color=ORANGE, w=1.6, dash=DASH); t = acos(w); b.seg(O, at(t), w=2); b.dot(at(t), on=lambda u, v: u*u + v*v - 1, color=ASK); b.angle(O, (1, 0), at(t), None, r=26); b.text((.2, .33), "$\\cos^{-1} x$", at="e", size=13, color=GIVEN)
b.text((w, -1.2), "$x$ to the right", at="s", color=ORANGE, size=13); b.text((1, 0), "$0$", at="ne", size=13); b.text((-1, 0), "$\\pi$", at="nw", size=13); assert abs(sin(asin(h)) - h) < 1e-12 and abs(cos(acos(w)) - w) < 1e-12; fig("halves", panels([a, b], captions=["sine: right half", "cosine: upper half"]))

a = Plot("tan1", (-4.3, 4.6), (-2.5, 2.5), 34, yunit=48); a.axes(ticks=[-3, 3], yticks={pi/2: "", -pi/2: ""}, origin=None); a.text((0, pi/2), "$\\frac{\\pi}{2}$", at="nw", size=13); a.text((0, -pi/2), "$-\\frac{\\pi}{2}$", at="sw", size=13); a.text(O, "$O$", at="se")
for k in (-1, 1): a.hline(k*pi/2, color=HELP, w=1.4, dash=DASH)
a.curve(atan, color=ASK, w=3); a.dot((1, pi/4), "$(1, \\frac{\\pi}{4})$", at="se", size=12, on=lambda u, v: v - atan(u)); acot = lambda x: pi/2 - atan(x)
b = Plot("cot1", (-4.3, 4.6), (-.6, 3.8), 34, yunit=48); b.axes(ticks=[-3, 3], yticks={pi: "", pi/2: ""}); b.text((0, pi), "$\\pi$", at="nw", size=13); b.text((0, pi/2), "$\\frac{\\pi}{2}$", at="ne", size=13); b.hline(pi, color=HELP, w=1.4, dash=DASH); b.curve(acot, color=ASK, w=3); b.dot((0, pi/2), on=lambda u, v: v - acot(u)); assert abs(1/tan(acot(-2.)) + 2) < 1e-12 and abs(1/tan(acot(3.)) - 3) < 1e-12; fig("tancot", panels([a, b], captions=[upright("$y = \\tan^{-1} x$"), upright("$y = \\cot^{-1} x$")]))

a = Plot("sec1", (-4.3, 4.6), (-.6, 3.8), 34, yunit=48); a.axes(ticks=[-1, 1], yticks=pil([1, 2])); a.hline(pi/2, color=HELP, w=1.4, dash=DASH); a.curve(lambda x: acos(1/x), 1, 4.5, color=ASK, w=3, n=900); a.curve(lambda x: acos(1/x), -4.3, -1, color=ASK, w=3, n=900); a.dot((1, 0), on=lambda u, v: v - acos(1/u)); a.dot((-1, pi), on=lambda u, v: v - acos(1/u))
b = Plot("csc1", (-4.3, 4.6), (-2.1, 2.3), 34, yunit=48); b.axes(ticks={-1: "$-1$", 1: "$1$"}, yticks=pil([-1, 1])); b.curve(lambda x: asin(1/x), 1, 4.5, color=ASK, w=3, n=900); b.curve(lambda x: asin(1/x), -4.3, -1, color=ASK, w=3, n=900); b.dot((1, pi/2), on=lambda u, v: v - asin(1/u)); b.dot((-1, -pi/2), on=lambda u, v: v - asin(1/u)); fig("seccosec", panels([a, b], captions=[upright("$y = \\sec^{-1} x$"), upright("$y = \\cosec^{-1} x$")]))

# ---------------------------------------------------------------- 2.5, 2.6
a = Plot("t345", (-.5, 4.6), (-.6, 3.4), 46); A, B, C = O, (4, 0), (4, 3); a.region([A, B, C]); a.seg(A, B, label="$4$", at="s", expect=4); a.seg(B, C, label="$3$", at="e", expect=3); a.seg(A, C, label="$5$", at="nw", expect=5); a.perp(A, B, C); a.angle(A, B, C, "$\\theta$", expect=math.degrees(asin(3/5)), r=30, lr=44)
x = .6; k = 4/.8; b = Plot("tx", (-.5, 4.9), (-.6, 3.4), 46); b.region([A, B, C]); b.seg(A, B, label="$\\sqrt{1 - x^2}$", at="s", expect=k*math.sqrt(1 - x*x)); b.seg(B, C, label="$x$", at="e", expect=k*x); b.seg(A, C, label="$1$", at="nw", expect=k); b.perp(A, B, C); b.angle(A, B, C, "$\\theta$", expect=math.degrees(asin(x)), r=30, lr=44); fig("triangle", panels([a, b], captions=[upright("$\\sin θ = \\frac{3}{5}$"), upright("$\\sin θ = x$")]))

p = Plot("onetwothree", (-1.6, 1.7), (-.45, 3.45), 92); P, Q, R, S = (1, 0), (1, 1), (-1, 3), (-1, 0)
for i in range(-1, 2): p.seg((i, 0), (i, 3.3), color="#dfe6ea", w=1)
for j in range(0, 4): p.seg((-1.5, j), (1.5, j), color="#dfe6ea", w=1)
for T, f in (((O, P, Q), FILL_BLUE), ((O, Q, R), FILL_ORANGE), ((O, R, S), FILL_GREEN)): p.region(T, fill=f, opacity=.8)
p.seg(O, P, label="$1$", at="s", expect=1); p.seg(P, Q, label="$1$", at="e", expect=1); p.seg(O, Q, expect=2**.5); p.seg(Q, R, label="$2\\sqrt{2}$", at="ne", expect=8**.5); p.seg(O, R); p.seg(O, S, label="$1$", at="s", expect=1); p.seg(S, R, label="$3$", at="w", expect=3); p.perp(O, P, Q); p.perp(O, Q, R); p.perp(O, S, R)
for u, v, n, r in ((P, Q, 1, 24), (Q, R, 2, 30), (R, S, 3, 24)): p.angle(O, u, v, None, expect=math.degrees(atan(n)), r=r)
p.text((.62, .47), "$\\sqrt{2}$", at="nw", size=13); p.dot(O, "$O$", at="s"); fig("onetwothree", p)

# ---------------------------------------------------------------- JEE part
def zig(name, f, y, ys, lo):
    p = Plot(name, (-2*pi - .4, 3*pi + 1.3), y, 25, yunit=44); p.axes(ticks={k*pi: "" for k in (-2, -1, 1, 2, 3)}, yticks=ys, origin=None)
    for k, side in ((-4, "s"), (-2, "sw" if y[0] < -1 else "s"), (2, "sw" if y[0] < -1 else "s"), (4, "se" if y[0] < -1 else "s"), (6, "s")): p.text((k*pi/2, 0), pil([k])[k*pi/2], at=side, size=13)
    ks = [k for k in range(-9, 13)]; X = [k*pi/2 for k in range(-4, 7)]
    for u, v in zip(X, X[1:]):
        m = (u + v)/2; assert abs(f(m) - (f(u) + f(v))/2) < 1e-9; p.seg((u, f(u)), (v, f(v)), color=GIVEN, w=2.6)
    return p
fig("fold", panels([zig("fs", fold_sin, (-2.1, 2.3), pil([-1, 1]), 0), zig("fc", fold_cos, (-.7, 3.7), pil([2]), 0)], cols=1, captions=[upright("$y = \\sin^{-1}(\\sin x)$"), upright("$y = \\cos^{-1}(\\cos x)$")]))

def F(x, y): return asin(max(-1, min(1, x*math.sqrt(1 - y*y) + y*math.sqrt(1 - x*x))))
for i in range(-19, 20):
    for j in range(-19, 20):
        x, y = i/20, j/20; s = asin(x) + asin(y); far = x*x + y*y > 1 + 1e-9 and x*y > 0; assert abs(s - (F(x, y) if not far else math.copysign(pi, x) - F(x, y))) < 1e-6, (x, y)
p = Plot("region", (-1.35, 1.45), (-1.3, 1.4), 128); q = [at(k*pi/80) for k in range(41)]; p.region([(-1, 1), (0, 1)] + q[::-1] + [(1, -1), (0, -1)] + [(-u, -v) for u, v in q[::-1]]); p.region(q + [(1, 1)], fill=FILL_ORANGE, opacity=.9); p.region([(-u, -v) for u, v in q] + [(-1, -1)], fill=FILL_ORANGE, opacity=.9)
p.axes(origin=None); p.text((1, 0), "$1$", at="se", size=13); p.text((-1, 0), "$-1$", at="sw", size=13); p.text((0, 1), "$1$", at="nw", size=13); p.text((0, -1), "$-1$", at="se", size=13)
for u, v in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))): p.seg(u, v, w=1.5)
arc(p, 0, pi/2, color=INK, w=1.6); arc(p, pi, 1.5*pi, color=INK, w=1.6); p.text((-.45, .5), "$\\sin^{-1} s$", color=GIVEN); p.text((.45, -.5), "$\\sin^{-1} s$", color=GIVEN); p.text((1, 1), "$\\pi - \\sin^{-1} s$", at="n", color=ORANGE); p.text((-1, -1), "$-\\pi - \\sin^{-1} s$", at="s", color=ORANGE); p.text((.36, .38), "$x^2 + y^2 \\le 1$", size=13); fig("region", p)

g = lambda x: asin(2*x/(1 + x*x)); d2 = lambda x: 2*atan(x); assert abs(g(.6) - d2(.6)) < 1e-12 and abs(g(3) - (pi - d2(3))) < 1e-12 and abs(g(-3) - (-pi - d2(-3))) < 1e-12
p = Plot("double", (-5.2, 5.6), (-3.4, 3.6), 40, yunit=40); p.axes(ticks=[-1, 1], yticks=pil([-2, -1, 1, 2]), origin=None); p.text(O, "$O$", at="se"); p.hline(pi, color=HELP, w=1.1, dash=DASH); p.hline(-pi, color=HELP, w=1.1, dash=DASH); p.curve(d2, color=ORANGE, w=2, dash=DASH); p.curve(g, -5.2, 5.4, color=GIVEN, w=3, n=800); p.dot((1, pi/2), on=lambda u, v: v - g(u)); p.dot((-1, -pi/2), on=lambda u, v: v - g(u))
p.text((2.6, 2.25), "$y = 2\\tan^{-1} x$", at="se", color=ORANGE, size=14); p.text((1.1, -.95), "$y = \\sin^{-1}\\frac{2x}{1 + x^2}$", at="e", color=GIVEN, size=14); fig("double", p)

V, A, B, C = O, (6, 0), (6, 4), (6, 9); p = Plot("statue", (-.6, 7.2), (-.9, 9.5), 34); p.region([V, B, C]); p.seg((-.6, 0), (7.1, 0), color=HELP); p.seg(A, B, w=5, color="#78909c"); p.seg(B, C, w=5, color=GIVEN); p.seg(V, B, w=1.8); p.seg(V, C, w=1.8); p.perp(V, A, B); p.dot(V, "$V$", at="nw"); p.dot(A, "$A$", at="se"); p.dot(B, "$B$", at="ne"); p.dot(C, "$C$", at="ne")
p.seg(A, B, w=0, label="$4$ m", at="e", expect=4); p.seg(B, C, w=0, label="$5$ m", at="e", expect=5); p.text((3, 0), "$x$", at="s"); p.angle(V, B, C, "$\\theta$", r=44, lr=58, expect=math.degrees(atan(9/6) - atan(4/6))); assert abs(atan(9/6) - atan(4/6) - atan(5/12)) < 1e-12; assert max((atan(9/(k/100)) - atan(4/(k/100)), k) for k in range(1, 3000))[1] == 600; fig("statue", p)

# ---------------------------------------------------------------- tests
p = Plot("test_graph", (-1.7, 1.9), (-.5, 3.6), 62); p.axes(ticks=[-1, 1], yticks=pil([2]) | {pi/2: ""}); p.text((0, pi/2), "$\\frac{\\pi}{2}$", at="nw", size=13); f = lambda x: pi/2 + asin(x); p.param(sin, lambda t: pi/2 + t, -pi/2, pi/2, w=3)
for u in (-1, 0, 1): p.dot((u, f(u)), on=lambda a, b: b - f(a))
fig("test_graph", p)

p = Plot("test_square", (-.5, 3.5), (-.6, 3.5), 74); A, B, C, D = O, (3, 0), (3, 3), (0, 3); M, N = (3, 1), (1, 3); 
for u, v in ((A, B), (B, C), (C, D), (D, A)): p.seg(u, v, expect=3)
p.seg(A, M, color=GIVEN); p.seg(A, N, color=GIVEN); p.dot(A, "$A$", at="sw"); p.dot(B, "$B$", at="se"); p.dot(C, "$C$", at="ne"); p.dot(D, "$D$", at="nw"); p.dot(M, "$M$", at="e"); p.dot(N, "$N$", at="n"); p.angle(A, M, N, "$\\theta$", r=34, lr=48, expect=90 - 2*math.degrees(atan(1/3))); fig("test_square", p)

p = Plot("test_cosfold", (-.6, 4*pi + .8), (-.6, 3.7), 30, yunit=40); p.axes(ticks=pil([2, 4, 6, 8]), yticks=pil([2]))
for k in range(4): u, v = k*pi, (k + 1)*pi; p.seg((u, fold_cos(u)), (v, fold_cos(v)), color=GIVEN, w=2.8)
fig("test_cosfold", p)
