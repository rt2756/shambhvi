"""Figures for class 11 Maths Ch 12, Limits and Derivatives -> assets/img/class11/math/12/*.svg

Every curve is drawn from its own function. Slopes, areas and marked points are checked against the drawing.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/12")
pi, sin, cos, tan, sqrt, exp, log = math.pi, math.sin, math.cos, math.tan, math.sqrt, math.exp, math.log
O = (0, 0); SYMBOLS["psi"] = "ψ"


def upright(s): return re.sub(r"\\(sin|cos|tan|log) ?", lambda m: "$" + m.group(1) + "$\u2009", s).replace("$$", "")
_text = Plot.text
def _t(self, p, s, *a, **k): return _text(self, p, upright(s), *a, **k)
Plot.text = _t


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def hole(p, at, color=INK):
    a, b = p.T(at); p.top.append(f'<circle cx="{a}" cy="{b}" r="4.2" fill="#ffffff" stroke="{color}" stroke-width="2"/>')
def slope(f, x, h=1e-5): return (f(x + h) - f(x - h))/(2*h)
def tangent(p, f, x, l, r, m=None, **kw):
    """Segment of the tangent at x from x - l to x + r. m = the slope that the notes give."""
    k = slope(f, x); assert m is None or abs(k - m) < 1e-6, (p.name, x, k, m); m = k if m is None else m
    p.seg((x - l, f(x) - m*l), (x + r, f(x) + m*r), **kw)
def on(f): return lambda x, y: y - f(x)


# ---------------------------------------------------------------- 12.1
s = lambda t: 4.9*t*t
p = Plot("speed", (-.25, 4.3), (-6, 74), 84, yunit=4.6); p.axes(x="$t$", y="$s$", ticks=[1, 2, 3], yticks=[20, 40, 60])
p.curve(s, 0, 3.85, w=3); A = (2, s(2)); assert abs(slope(s, 2) - 19.6) < 1e-6
for t, n in ((3.7, 1), (3.1, 2)):
    B = (t, s(t)); m = (s(t) - s(2))/(t - 2); assert abs(m - (19.6 + 4.9*(t - 2))) < 1e-9; p.seg((2 - .35, s(2) - .35*m), B, color=ORANGE, w=1.8); p.dot(B, f"$B_{n}$", at="e", on=on(s))
tangent(p, s, 2, .85, .9, 19.6, color=ANS, w=2.4); p.text((2.8, s(2) + .62*19.6), "tangent, slope 19.6", at="e", color=ANS, size=14); p.dot(A, "$A$", at="nw", on=on(s), color=ASK); p.text((3.85, s(3.85)), "$s = 4.9t^2$", at="w", color=GIVEN); fig("speed", p)

# ---------------------------------------------------------------- 12.2
def cell(name, ys=(-.6, 4.4)): q = Plot(name, (-.6, 4.4), ys, 38); q.axes(ticks={2: "$a$"}, origin=None); return q
a = cell("c1"); f = lambda x: .5*x + 1; a.curve(f, -.4, 4.1); hole(a, (2, f(2)), GIVEN); a.seg((2, 0), (2, f(2) - .12), color=HELP, w=1.2, dash="3 3")
b = cell("c2"); b.curve(f, -.4, 4.1); hole(b, (2, f(2)), GIVEN); b.dot((2, 3.4), "$f(a)$", at="e", color=ASK); b.seg((2, 0), (2, f(2) - .12), color=HELP, w=1.2, dash="3 3")
c = cell("c3"); g1, g2 = (lambda x: .4*x + .6), (lambda x: 3.6 - .3*(x - 2)); c.curve(g1, -.4, 2); c.curve(g2, 2, 4.1); hole(c, (2, g2(2)), GIVEN); c.dot((2, g1(2)), None, color=GIVEN, on=on(g1)); c.seg((2, 0), (2, g1(2)), color=HELP, w=1.2, dash="3 3")
d = cell("c4"); d.vline(2, color=HELP, w=1.2, dash="3 3"); d.curve(lambda x: .35/(x - 2)**2, -.4, 1.99, n=900); d.curve(lambda x: .35/(x - 2)**2, 2.01, 4.1, n=900); fig("cases", panels([a, b, c, d], captions=["hole: limit exists", "moved point: limit exists", "jump: no limit", "blow-up: no limit"]))

# ---------------------------------------------------------------- 12.4
f = lambda x: x*sin(1/x); p = Plot("sandwich", (-.56, .6), (-.5, .55), 370); p.axes(ticks=None, origin=None)
p.seg((-.5, -.5), (.5, .5), color=ORANGE, w=1.8, dash=DASH); p.seg((-.5, .5), (.5, -.5), color=ORANGE, w=1.8, dash=DASH); p.text((.5, .5), "$y = x$", at="e", color=ORANGE); p.text((.5, -.5), "$y = -x$", at="e", color=ORANGE)
for sg in (1, -1):                                                    # equal steps in 1/x, so that every swing is drawn smoothly
    U = [1/.5 + i*.05 for i in range(1900)]; q = [(sg/u, f(sg/u)) for u in U]; assert all(abs(y) <= abs(x) + 1e-12 for x, y in q); p._path(q, GIVEN, 1.8, None)
p.text((.4, .13), "$y = x \\sin \\frac{1}{x}$", at="e", color=GIVEN); fig("sandwich", p)

x = math.radians(50); A, C, D, B = (1, 0), (cos(x), sin(x)), (cos(x), 0), (1, tan(x)); p = Plot("areas", (-.25, 1.5), (-.25, 1.35), 230)
area = lambda P, Q, R: abs((Q[0] - P[0])*(R[1] - P[1]) - (R[0] - P[0])*(Q[1] - P[1]))/2; assert area(O, A, C) < x/2 < area(O, A, B) and abs(area(O, A, C) - sin(x)/2) < 1e-12 and abs(area(O, A, B) - tan(x)/2) < 1e-12
p.region([O, A, B], fill=FILL_GREEN); p.region([O] + [(cos(x*i/40), sin(x*i/40)) for i in range(41)], fill=FILL_ORANGE, opacity=.9); p.region([O, A, C], fill=FILL_BLUE, opacity=1)
p.param(cos, sin, -.18, math.radians(100), color=HELP, w=1.6); p.seg(O, A, expect=1); p.seg(O, B); p.seg(A, C); p.seg(A, B, label="$\\tan x$", at="e", expect=tan(x)); p.seg(C, D, expect=sin(x), dash="4 3", w=1.6); p.text((cos(x), sin(x)*.42), "$\\sin x$", at="w", size=14); p.perp(C, D, O); p.perp(O, A, B); p.angle(O, A, C, "$x$", expect=50, r=30)
p.dot(O, "$O$", at="sw"); p.dot(A, "$A$", at="se"); p.dot(C, "$C$", at="nw"); p.dot(D, "$D$", at="s"); p.dot(B, "$B$", at="ne"); fig("areas", p)

f = lambda x: sin(x)/x if x else 1; p = Plot("sinc", (-1.95, 2.1), (-.22, 1.3), 108, yunit=170); p.axes(ticks={-pi/2: "$-\\frac{\\pi}{2}$", pi/2: "$\\frac{\\pi}{2}$"}, yticks=None); p.seg((-1.8, 1), (1.8, 1), color=ANS, w=2); p.curve(cos, -pi/2, pi/2, color=ORANGE, w=2.2); p.curve(f, -1.8, 1.8, w=3); hole(p, (0, 1), GIVEN)
assert all(cos(t/100) < f(t/100) < 1 for t in range(1, 157)); p.text((1.8, 1), "$y = 1$", at="n", color=ANS); X, Y = -1.62, .8; p.text((X - .1, Y), "$y =$", at="w", color=GIVEN, size=14); p.text((X + .1, Y + .055), "$\\sin x$", color=GIVEN, size=14); p.text((X + .1, Y - .06), "$x$", color=GIVEN, size=14); p.seg((X - .08, Y), (X + .28, Y), color=GIVEN, w=1.3); p.text((1.15, cos(1.15)), "$y = \\cos x$", at="sw", color=ORANGE); p.text((0, 1), "$1$", at="ne", size=13); fig("sinc", p)

# ---------------------------------------------------------------- 12.5
f = lambda x: .22*x*x + .5; a, h = 1.7, 2.1; P, Q, R = (a, f(a)), (a + h, f(a + h)), (a + h, f(a)); p = Plot("chord", (-1.1, 5.2), (-.7, 4.9), 68); p.axes(ticks={a: "$a$", a + h: "$a + h$"}, origin=None); m = slope(f, a); x0 = a - f(a)/m
p.region([P, R, Q], fill=FILL_ORANGE, opacity=.7); p.curve(f, -.9, 4.35, w=3); p.seg((x0, 0), (4.9, f(a) + m*(4.9 - a)), color=ANS, w=2.2); k = (Q[1] - P[1])/h; p.seg((a - .9, P[1] - .9*k), (4.3, P[1] + k*(4.3 - a)), color=ORANGE, w=2)
p.seg(P, R, w=1.6, label="$h$", at="s", expect=h); p.seg(R, Q, w=1.6, expect=f(a + h) - f(a)); p.text((a + h, (P[1] + Q[1])/2 - .35), "$f(a + h) - f(a)$", at="e", size=14); p.perp(P, R, Q); p.seg((a, 0), P, color=HELP, w=1.2, dash="3 3"); p.seg((a + h, 0), R, color=HELP, w=1.2, dash="3 3")
p.angle((x0, 0), (a, 0), P, "$\\psi$", expect=math.degrees(math.atan(m)), r=26, color=ANS); p.dot(P, "$P$", at="nw", on=on(f), color=ASK); p.dot(Q, "$Q$", at="nw", on=on(f)); p.dot(R, "$R$", at="se"); p.text((4.9, f(a) + m*(4.9 - a)), "tangent", at="e", color=ANS, size=14); fig("chord", p)

a = Plot("k1", (-2.1, 2.3), (-.5, 2.4), 50); a.axes(origin=None); a.seg((-2, 2), O, color=GIVEN, w=3); a.seg(O, (2, 2), color=GIVEN, w=3); a.dot(O, None, color=ASK); a.text((-1.25, 1.2), "slope $-1$", at="sw", size=13); a.text((1.2, 1.2), "slope $1$", at="se", size=13)
b = Plot("k2", (-2.1, 2.3), (-.5, 2.4), 50); b.axes(origin=None); b.curve(lambda x: x*x, -1.5, 1.5, w=3); tangent(b, lambda x: x*x, 0, 1.2, 1.2, 0, color=ANS, w=3); b.dot(O, None, color=ASK); b.text((.55, 0), "slope $0$", at="s", size=13, color=ANS); fig("corner", panels([a, b], captions=["$y = |x|$", "$y = x^2$"]))

T = {pi/2: "$\\frac{\\pi}{2}$", pi: "$\\pi$", 1.5*pi: "$\\frac{3\\pi}{2}$", 2*pi: "$2\\pi$"}
a = Plot("s1", (-.7, 2*pi + .6), (-1.45, 1.65), 56); a.axes(ticks=T, yticks=[-1, 1], origin=None); a.curve(sin, -.6, 2*pi + .3, w=3); b = Plot("s2", (-.7, 2*pi + .6), (-1.45, 1.5), 56); b.axes(ticks=T, yticks=[-1, 1], origin=None); b.curve(cos, -.6, 2*pi + .3, color=ANS, w=2.4)
for x, m in ((0, 1), (pi/2, 0), (pi, -1)): l = .85/sqrt(1 + m*m); tangent(a, sin, x, l, l, m, color=ASK, w=2.4); a.dot((x, sin(x)), None, on=on(sin)); b.dot((x, m), None, color=ASK, on=on(cos))
fig("sinslope", panels([a, b], cols=1, captions=[upright("$y = \\sin x$ and three tangents"), upright("the slopes: $y = \\cos x$")]))

# ---------------------------------------------------------------- 12.6, 12.7
u, v, du, dv = 3.4, 2.2, .7, .55; p = Plot("product", (-.7, 4.9), (-.6, 3.5), 74); p.region([O, (u, 0), (u, v), (0, v)]); p.region([(u, 0), (u + du, 0), (u + du, v), (u, v)], fill=FILL_ORANGE); p.region([(0, v), (u, v), (u, v + dv), (0, v + dv)], fill=FILL_GREEN); p.region([(u, v), (u + du, v), (u + du, v + dv), (u, v + dv)], fill="#ffcdd2")
for q, r in ((O, (u + du, 0)), ((u + du, 0), (u + du, v + dv)), ((u + du, v + dv), (0, v + dv)), ((0, v + dv), O), ((u, 0), (u, v + dv)), ((0, v), (u + du, v))): p.seg(q, r, w=1.6)
p.text((u/2, v/2), "$uv$"); p.text((u + du/2, v/2), "$v\\Delta u$", size=13); p.text((u/2, v + dv/2), "$u\\Delta v$", size=13); p.text((u/2, 0), "$u$", at="s"); p.text((u + du/2, 0), "$\\Delta u$", at="s"); p.text((0, v/2), "$v$", at="w"); p.text((0, v + dv/2), "$\\Delta v$", at="w"); p.text((u + du, v + dv), "$\\Delta u\\Delta v$", at="e", size=13); p.seg((u + du/2, v + dv/2), (u + du + .12, v + dv - .02), color=HELP, w=1.2); fig("product", p)

a = Plot("e1", (-2.3, 2.1), (-.7, 4.2), 48); a.axes(ticks=[1], yticks=None, origin=None); a.curve(exp, -2.3, 1.42, w=3); tangent(a, exp, 0, 1.5, 1.6, 1, color=ANS, w=2); a.dot((0, 1), "$(0, 1)$", at="se", on=on(exp), size=13); b = Plot("e2", (-.7, 4.2), (-2.3, 2.1), 48); b.axes(ticks=None, yticks=[1], origin=None); b.curve(log, .101, 4.0, w=3); tangent(b, log, 1, 1.4, 1.7, 1, color=ANS, w=2); b.dot((1, 0), "$(1, 0)$", at="se", on=on(log), size=13)
fig("explog", panels([a, b], captions=["$y = e^x$", upright("$y = \\log_e x$")]))

# ---------------------------------------------------------------- JEE part
f = lambda x: 2*x/sqrt(x*x + 1); p = Plot("infinity", (-6.2, 6.6), (-2.7, 2.9), 32, yunit=40); p.axes(yticks={-2: "", 2: ""}); p.text((0, 2), "$2$", at="nw", size=13); p.text((0, -2), "$-2$", at="se", size=13); p.seg((-6, 2), (6.2, 2), color=ORANGE, w=1.5, dash=DASH); p.seg((-6, -2), (6.2, -2), color=ORANGE, w=1.5, dash=DASH); p.curve(f, -6, 6.2, w=3); assert abs(f(1e6) - 2) < 1e-9 and abs(f(-1e6) + 2) < 1e-9; p.text((6.2, 2), "$y = 2$", at="n", color=ORANGE); p.text((-5.6, -2), "$y = -2$", at="s", color=ORANGE); p.text((1.2, f(1.2) - .35), "$y = \\frac{2x}{\\sqrt{x^2 + 1}}$", at="se", color=GIVEN); fig("infinity", p)

n = 6; t = pi/n; p = Plot("polygons", (-1.35, 1.45), (-1.25, 1.25), 150); inn = [(cos(2*t*k), sin(2*t*k)) for k in range(n)]; outp = [(cos(2*t*k)/cos(t), sin(2*t*k)/cos(t)) for k in range(n)]; M, H, C1, C2 = (cos(t), 0), (1, 0), None, None
rot = lambda P, w: (P[0]*cos(w) - P[1]*sin(w), P[0]*sin(w) + P[1]*cos(w)); inn = [rot(P, t) for P in inn]; outp = [rot(P, t) for P in outp]; C1, C2 = inn[0], outp[0]
p.param(cos, sin, 0, 2*pi, color=HELP, w=1.8)
for L, c in ((inn, GIVEN), (outp, ORANGE)):
    for i in range(n): p.seg(L[i], L[(i + 1) % n], color=c, w=2.2)
assert abs(dist(M, C1) - sin(t)) < 1e-12 and abs(dist(H, C2) - tan(t)) < 1e-12 and abs(C1[0] - M[0]) < 1e-12 and abs(C2[0] - 1) < 1e-12
p.seg(O, H, w=1.6); p.seg(O, C2, w=1.6); p.seg(M, C1, color=GIVEN, w=4.5); p.seg(H, C2, color=ORANGE, w=4.5); p.angle(O, H, C1, "$\\theta$", expect=30, r=40, lr=54, color=INK); p.text((M[0], .22), "$\\sin θ$", at="w", color=GIVEN, size=13); p.text((1, .28), "$\\tan θ$", at="e", color=ORANGE); p.dot(O, "$O$", at="sw"); fig("polygons", p)

c = lambda x: abs(2*cos(x)); M = lambda x: max(1, c(x)); assert all(abs((1 + c(i/50)**4000)**(1/4000) - M(i/50)) < 1e-3 if c(i/50) < 1 else abs(c(i/50)*(1 + c(i/50)**-4000)**(1/4000) - M(i/50)) < 1e-3 for i in range(315))
p = Plot("maxcos", (-.5, 2*pi + .6), (-.5, 2.6), 60); p.axes(ticks={k*pi/3: s for k, s in ((1, "$\\frac{\\pi}{3}$"), (2, "$\\frac{2\\pi}{3}$"), (3, "$\\pi$"), (4, "$\\frac{4\\pi}{3}$"), (5, "$\\frac{5\\pi}{3}$"), (6, "$2\\pi$"))}, yticks=[1, 2]); p.curve(c, 0, 2*pi, color=HELP, w=1.6, dash=DASH, n=1200); K = [0, pi/3, 2*pi/3, 4*pi/3, 5*pi/3, 2*pi]
for q, r in zip(K, K[1:]): p.curve(M, q, r, w=3)
for x in K[1:-1]: p.dot((x, 1), None, color=ASK, on=on(c))
fig("maxcos", p)

# ---------------------------------------------------------------- tests
p = Plot("test_read", (-.6, 6.9), (-.6, 4.6), 58); p.axes(ticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4]); g1, g2, g3, g4 = (lambda x: 1 + x), (lambda x: 2 - .5*(x - 1)), (lambda x: 1 + x - 3 + 1), (lambda x: 4 - (x - 5)*1.5)
p.curve(lambda x: 1.4 + .6*x, -.4, 1); p.curve(lambda x: 2 - .5*(x - 1), 1, 3); p.curve(lambda x: 3 + .5*(x - 3), 3, 5); p.curve(lambda x: 4 - 1.5*(x - 5), 5, 6.6); hole(p, (1, 2), GIVEN); p.dot((1, 3.2), None, color=GIVEN); hole(p, (3, 1), GIVEN); p.dot((3, 3), None, color=GIVEN)
for x, y in ((1, 2), (3, 3), (5, 4)): p.seg((x, 0), (x, y - .1), color=HELP, w=1.1, dash="3 3")
p.text((6.2, 1.3), "$y = f(x)$", at="w", color=GIVEN); fig("test_read", p)

t = math.radians(80); at = lambda a, r=1: (r*cos(a), r*sin(a)); A, B = at(pi/2 + t/2), at(pi/2 - t/2); M, N = (0, cos(t/2)), (0, 1); p = Plot("test_sagitta", (-1.0, 1.05), (-.2, 1.25), 190); p.param(cos, sin, math.radians(15), math.radians(165), color=HELP, w=1.6); p.param(cos, sin, pi/2 - t/2, pi/2 + t/2, w=3)
p.seg(O, A, expect=1); p.seg(O, B, expect=1); p.seg(A, B, color=ORANGE, w=2.4, expect=2*sin(t/2)); p.seg(M, N, color=ANS, w=2.6, expect=1 - cos(t/2)); p.angle(O, B, A, "$\\theta$", expect=80, r=30); p.dot(O, "$O$", at="s"); p.dot(A, "$A$", at="w"); p.dot(B, "$B$", at="e"); p.dot(M, "$M$", at="sw"); p.dot(N, "$N$", at="n"); fig("test_sagitta", p)

f = lambda x: 1 - cos(3*x); x = .42; y = f(x); r = (x*x + y*y)/(2*y); p = Plot("test_circle", (-.95, 1.15), (-.25, 2.2), 145); p.axes(origin=None); p.curve(f, -.8, .8, w=3); p.param(lambda a: r*cos(a), lambda a: r + r*sin(a), 0, 2*pi, color=ORANGE, w=2); assert abs(math.hypot(x, y - r) - r) < 1e-12
p.seg((0, r), (x, y), w=1.6, expect=r); p.dot((0, r), "$C$", at="w"); p.dot((x, y), "$P$", at="e", on=on(f), color=ASK); p.dot(O, "$O$", at="sw"); p.text((.8, f(.8)), "$y = 1 - \\cos 3x$", at="n", color=GIVEN, size=14); fig("test_circle", p)

t = math.radians(35); p = Plot("test_zigzag", (-.12, 1.2), (-.12, .82), 330); p.seg(O, (1.14, 0), w=2.2); p.seg(O, at(t, 1.12), w=2.2); P = [at(t if k % 2 else 0, cos(t)**k) for k in range(9)]
for k in range(8): assert abs(dist(P[k], P[k + 1]) - sin(t)*cos(t)**k) < 1e-12; p.seg(P[k], P[k + 1], color=ORANGE, w=2)
p.perp(P[0], P[1], O, 9); p.perp(P[1], P[2], O, 9); p.perp(P[2], P[3], O, 8); p.angle(O, (1, 0), P[1], "$\\theta$", expect=35, r=30); p.dot(O, "$O$", at="sw")
for k in range(4): p.dot(P[k], f"$P_{k}$", at="nw" if k % 2 else "s", size=14)
fig("test_zigzag", p)

t = math.radians(16); A, B = O, (1, 0); b = sin(2*t)/sin(3*t); C = (b*cos(t), b*sin(t)); assert abs(dist(C, B) - sin(t)/sin(3*t)) < 1e-12; p = Plot("test_triangle", (-.12, 1.12), (-.1, .3), 380); p.region([A, B, C])
p.seg(A, B, label="$1$", at="s", expect=1); p.seg(B, C); p.seg(A, C); p.angle(A, B, C, "$t$", expect=16, r=62, lr=78); p.angle(B, C, A, "$2t$", expect=32, r=38, lr=56); p.dot(A, "$A$", at="w"); p.dot(B, "$B$", at="e"); p.dot(C, "$C$", at="n"); fig("test_triangle", p)
