"""Figures for class 12 Maths Ch 7, Integrals -> assets/img/class12/math/7/*.svg

Every curve is drawn from its own function. Areas written in a figure are recomputed with Simpson's rule, slopes and heights are checked.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/7")
pi, sin, cos, tan, sqrt, exp, log, atan = math.pi, math.sin, math.cos, math.tan, math.sqrt, math.exp, math.log, math.atan
O = (0, 0)


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def slope(f, x, h=1e-5): return (f(x + h) - f(x - h))/(2*h)
def near(a, b, e=1e-9): assert abs(a - b) < e, (a, b)
def on(f): return lambda x, y: y - f(x)
def area(f, a, b, n=2000):
    h = (b - a)/n; return h/3*(f(a) + f(b) + sum((4 if k % 2 else 2)*f(a + k*h) for k in range(1, n)))
def drop(p, x, y, **kw): p.seg((x, 0), (x, y), color=HELP, w=1.2, dash="3 3", **kw)
def tangent(p, f, x, l, m, **kw):
    near(slope(f, x), m, 1e-6); p.seg((x - l, f(x) - m*l), (x + l, f(x) + m*l), **kw)


# ---------------------------------------------------------------- 7.1
p = Plot("family", (-2.6, 2.9), (-2.9, 5.3), 50); p.axes(ticks=[1], origin=None)
for C in (-2, -1, 0, 1, 2):
    f = lambda x, C=C: x*x + C; r = 1.62; p.curve(f, -r, r, w=2.4 if C else 3.2, color=GIVEN if C else ORANGE); tangent(p, f, 1, .38, 2, color=ANS, w=2.6); p.dot((1, f(1)), None, color=ASK, on=on(f), r=3.2)
    p.text((r, f(r)), "$C = %d$" % C, at="e", size=13, color=GIVEN if C else ORANGE)
drop(p, 1, 3); fig("family", p)

p = Plot("logabs", (-4.2, 4.4), (-2.6, 3.1), 50); p.axes(ticks=[-2, 2], yticks=None, origin=None)
f = lambda x: log(abs(x)); g = lambda x: f(x) + 1
p.curve(f, .09, 4, w=3); p.curve(f, -4, -.09, w=3); p.curve(g, -4, -.04, color=ORANGE, dash="7 5", w=2.4)
tangent(p, f, 2, .7, .5, color=ANS, w=2.2); tangent(p, f, -2, .7, -.5, color=ANS, w=2.2); tangent(p, g, -2, .7, -.5, color=ANS, w=2.2)
for q in ((2, log(2)), (-2, log(2)), (-2, log(2) + 1)): p.dot(q, None, color=ASK)
p.text((3.1, log(3.1)), "log$_e x$", at="se", color=GIVEN); p.text((-3.1, log(3.1)), "log$_e(-x)$", at="sw", color=GIVEN); p.text((-1.75, 2.35), "log$_e(-x) + 1$", color=ORANGE); fig("logabs", p)

# ---------------------------------------------------------------- 7.4
def tri(name, B, C, base, up, hyp, at_hyp="nw"):
    q = Plot(name, (-.5, 4.1), (-.7, 3.2), 52); q.region([O, B, C]); q.seg(O, B, w=2.4); q.seg(B, C, w=2.4); q.seg(O, C, w=2.4); q.perp(O, B, C)
    q.angle(O, B, C, r"$\theta$", r=30); q.text((B[0]/2, 0), base, at="s"); q.text((B[0], C[1]/2), up, at="e"); q.text((B[0]/2, C[1]/2), hyp, at=at_hyp); return q
a = tri("t1", (3, 0), (3, 2.4), "$a$", "$x$", r"$\sqrt{x^2 + a^2}$")
b = tri("t2", (3, 0), (3, 2.4), r"$\sqrt{a^2 - x^2}$", "$x$", "$a$"); c = tri("t3", (3, 0), (3, 2.4), "$a$", r"$\sqrt{x^2 - a^2}$", "$x$")
fig("triangles", panels([a, b, c], cols=3, captions=[r"$x = a$ tan $\theta$", r"$x = a$ sin $\theta$", r"$x = a$ sec $\theta$"]))

# ---------------------------------------------------------------- 7.6
f = lambda u: 2.6*(u/3.6)**1.7; U, V = 3.6, 2.6; near(f(U), V); p = Plot("parts", (-.7, 4.6), (-.7, 3.4), 72); p.axes(x="$u$", y="$v$")
p.between(f, 0, 0, U); p.between(lambda u: V, f, 0, U, fill=FILL_ORANGE); p.seg((0, V), (U, V)); p.seg((U, 0), (U, V)); p.curve(f, 0, U, w=3); p.dot((U, V), "$(u, v)$", at="ne", on=on(f))
p.text((2.65, .55), r"∫ $v\,du$", color=GIVEN, size=17); p.text((1.1, 1.65), r"∫ $u\,dv$", color=ORANGE, size=17); fig("parts", p)

a_, x = 3, 1.8; h = sqrt(a_*a_ - x*x); th = math.asin(x/a_); f = lambda t: sqrt(max(0, a_*a_ - t*t))
near(area(f, 0, x), x*h/2 + a_*a_*th/2, 1e-6); p = Plot("quarter", (-.7, 3.8), (-.7, 3.7), 74); p.axes(x="$t$", ticks={x: "$x$", 3: "$a$"}, yticks=None)
p.region([O, (x, 0), (x, h)]); p.region([O] + [(a_*sin(th*k/60), a_*cos(th*k/60)) for k in range(61)], fill=FILL_ORANGE)
p.param(lambda t: a_*cos(t), lambda t: a_*sin(t), 0, pi/2, w=3); p.seg(O, (x, h), w=2.2, expect=3); p.seg((x, 0), (x, h), w=2.2); p.perp(O, (x, 0), (x, h)); p.angle(O, (x, h), (0, 3), r"$\theta$", r=40, color=ASK)
p.dot((x, h), "$P$", at="ne"); p.text((.9, 1.2), "$a$", at="nw"); p.text((x, h/2), r"$\sqrt{a^2 - x^2}$", at="e"); p.text((0, 3), "$a$", at="w", size=13); fig("quarter", p)

# ---------------------------------------------------------------- 7.7
f = lambda x: x**3 - x; near(area(f, -1, 0), .25, 1e-8); near(area(f, 0, 1), -.25, 1e-8); near(area(f, 1, 2), 2.25, 1e-8)
p = Plot("signed", (-1.8, 2.9), (-1.1, 6.5), 92, yunit=54); p.axes(ticks=[-1, 1, 2], yticks=[6], origin=None)
p.between(f, 0, -1, 0); p.between(f, 0, 0, 1, fill=FILL_ORANGE); p.between(f, 0, 1, 2); p.curve(f, -1.04, 2.03, w=3); drop(p, 2, 6); p.seg((0, 6), (2, 6), color=HELP, w=1.2, dash="3 3")
p.text((-.55, .42), r"$+\frac{1}{4}$", at="n", color=GIVEN); p.text((.55, -.4), r"$-\frac{1}{4}$", at="s", color=ORANGE); p.text((1.7, 1.3), r"$+\frac{9}{4}$", color=GIVEN); fig("signed", p)

f = lambda t: .9 + .22*t*t; p = Plot("areafun", (-.6, 4.4), (-.7, 4.6), 66); p.axes(x="$t$", ticks={.7: "$a$", 2.5: "$x$", 3.0: "$x + h$"}, origin="$O$")
p.between(f, 0, .7, 2.5); p.between(f, 0, 2.5, 3, fill=FILL_ORANGE); p.curve(f, .2, 3.8, w=3)
for t in (.7, 2.5, 3.0): p.seg((t, 0), (t, f(t)), w=1.6)
p.text((1.6, .7), "$A(x)$", size=17, color=GIVEN); p.dim((2.5, 3.35), (3, 3.35), "$h$", at="n"); p.text((3.75, f(3.75)), "$y = f(t)$", at="nw", color=GIVEN); p.text((2.5, f(2.5)), "$f(x)$", at="nw", size=14); fig("areafun", p)

f = lambda x: 1/(x*x); p = Plot("badgap", (-1.6, 1.8), (-.9, 9.4), 100, yunit=30); p.axes(ticks=[-1, 1], yticks=[1], origin=None)
p.between(f, 0, .334, 1); p.between(f, 0, -1, -.334); p.region([(0, 0), (.334, 0), (.334, 8.97), (0, 8.97)]); p.region([(0, 0), (-.334, 0), (-.334, 8.97), (0, 8.97)])
p.curve(f, .334, 1.4, w=3); p.curve(f, -1.4, -.334, w=3); p.seg((1, 0), (1, 1), w=1.6); p.seg((-1, 0), (-1, 1), w=1.6); p.text((.62, 4.2), r"$y = \frac{1}{x^2}$", at="ne", color=GIVEN); fig("badgap", p)

# ---------------------------------------------------------------- 7.8
f, g, G = (lambda x: 2*x*sqrt(x*x + 1)), sqrt, (lambda x: x*x + 1); cuts = [0, .5, .72, .87, 1]; fills = [FILL_BLUE, FILL_ORANGE, FILL_GREEN, "#e1d5f0"]
a = Plot("s1", (-.22, 1.25), (-.4, 3.25), 210, yunit=70); a.axes(ticks=[1], origin="$O$"); b = Plot("s2", (.72, 2.25), (-.4, 3.25), 210, yunit=70); b.arrow((.78, 0), (2.25, 0), w=1.5); b.text((2.25, 0), "$t$", at="s")
for k in range(4):
    l, r = cuts[k], cuts[k + 1]; A, B = area(f, l, r), area(g, G(l), G(r)); near(A, B, 1e-8)
    a.between(f, 0, l, r, fill=fills[k], opacity=.9); b.between(g, 0, G(l), G(r), fill=fills[k], opacity=.9)
    for q, F, z in ((a, f, r), (b, g, G(r)), (b, g, G(l))): q.seg((z, 0), (z, F(z)), w=1.3)
    a.text(((l + r)/2 + (.04 if k == 0 else 0), f((l + r)/2)*(.35 if k == 0 else .5)), "$%d$" % (k + 1), bold=True); b.text(((G(l) + G(r))/2, .55), "$%d$" % (k + 1), bold=True)
a.curve(f, 0, 1.06, w=3); b.curve(g, .85, 2.15, w=3); b.text((1, 0), "$1$", at="s", size=13); b.text((2, 0), "$2$", at="s", size=13)
fig("strips", panels([a, b], cols=2, captions=[r"$y = 2x\sqrt{x^2 + 1}$", r"$y = \sqrt{t}$, $t = x^2 + 1$"]))

# ---------------------------------------------------------------- 7.9
f = lambda x: .6 + 1.9*exp(-(x - 1.4)**2*1.3) + .18*x; A, B, x = .6, 3.8, 1.3; g = lambda x: f(A + B - x); near(area(f, A, B), area(g, A, B), 1e-8); P = []
for F, z, col in ((f, A + B - x, "$a + b - x$"), (g, x, "$x$")):
    q = Plot("fl" + str(len(P)), (-.4, 4.5), (-.7, 3.4), 60); q.axes(ticks={A: "$a$", B: "$b$", z: col}, origin="$O$", y=""); q.between(F, 0, A, B, fill=FILL_BLUE if F is f else FILL_ORANGE); q.curve(F, A, B, w=3, color=GIVEN if F is f else ORANGE)
    for t in (A, B): q.seg((t, 0), (t, F(t)), w=1.6)
    q.seg((z, 0), (z, F(z)), color=ASK, w=2.6); q.dot((z, F(z)), None, color=ASK, on=on(F)); m = (A + B)/2; q.seg((m, 0), (m, 3.2), color=HELP, w=1.2, dash="5 4"); P.append(q)
near(f(A + B - x), g(x)); fig("flip", panels(P, cols=2, captions=["$y = f(x)$", "$y = f(a + b - x)$"]))

f, g = (lambda x: 2.1 - .42*x*x), (lambda x: 1.5*sin(1.35*x)); L = 1.9; near(area(f, -L, 0), area(f, 0, L), 1e-9); near(area(g, -L, L), 0); P = []
for F, z in ((f, 0), (g, 1)):
    q = Plot("eo%d" % z, (-2.5, 2.6), (-2, 2.6), 54); q.axes(ticks=None, origin=None); q.between(F, 0, 0, L); q.between(F, 0, -L, 0, fill=FILL_ORANGE if z else FILL_BLUE); q.curve(F, -2.2, 2.2, w=3)
    for t in (-L, L): q.seg((t, 0), (t, F(t)), w=1.6)
    q.text((L, 0), "$a$", at="s", size=14); q.text((-L, 0), "$-a$", at="n" if z else "s", size=14); q.text((.95, .7), "$+$", bold=True, size=20, color=GIVEN); q.text((-.95, -.7 if z else .7), "$-$" if z else "$+$", bold=True, size=20, color=ORANGE if z else GIVEN); P.append(q)
fig("evenodd", panels(P, cols=2, captions=["even: twice the right half", "odd: the halves cancel"]))

# ---------------------------------------------------------------- J1
f = lambda x: x*x; n, h, P = 8, .25, []
left, right = (sum(h*f((k + s)*h) for k in range(n)) for s in (0, 1)); near(right - left, h*(f(2) - f(0))); assert left < area(f, 0, 2) < right
for s in (0, 1):
    q = Plot("sum%d" % s, (-.35, 2.45), (-.5, 4.7), 110, yunit=62); q.axes(ticks=[1, 2], yticks=[4], origin=None)
    for k in range(n):
        y = f((k + s)*h)
        if y: R = [(k*h, 0), ((k + 1)*h, 0), ((k + 1)*h, y), (k*h, y)]; q.region(R, fill=FILL_ORANGE if s else FILL_BLUE, opacity=.9); [q.seg(R[i], R[(i + 1) % 4], w=1.1, color=ORANGE if s else GIVEN) for i in range(4)]
    q.curve(f, 0, 2.08, w=3, color=INK); P.append(q)
near(left, 2.1875); near(right, 3.1875); fig("sums", panels(P, cols=2, captions=["left edges: the sum is $2.19$", "right edges: the sum is $3.19$"]))

# ---------------------------------------------------------------- J3
F = lambda x: 2/3*atan(tan(x/2)/3); T = lambda x: F(x) if x < pi else (pi/3 if x == pi else F(x) + 2*pi/3); w = lambda x: 1/(5 + 4*cos(x))
for x in (1, 3, 4, 6): near(area(w, 0, x), T(x), 1e-7); near(slope(F, x), w(x), 1e-7)
p = Plot("jump", (-.9, 7.2), (-1.5, 2.7), 62, yunit=72); p.axes(ticks={pi: r"$\pi$", 2*pi: r"$2\pi$"}, yticks={pi/3: r"$\frac{\pi}{3}$", 2*pi/3: r"$\frac{2\pi}{3}$", -pi/3: r"$-\frac{\pi}{3}$"}, origin="$O$")
p.seg((pi, -pi/3), (pi, pi/3), color=HELP, w=1.2, dash="3 3"); p.seg((0, 2*pi/3), (2*pi, 2*pi/3), color=HELP, w=1.2, dash="3 3"); p.seg((0, pi/3), (pi, pi/3), color=HELP, w=1.2, dash="3 3"); p.seg((2*pi, 0), (2*pi, 2*pi/3), color=HELP, w=1.2, dash="3 3")
p.curve(T, 1e-9, 2*pi, color=ANS, w=6); p.curve(F, 0, pi - 1e-7, w=2.6); p.curve(F, pi + 1e-7, 2*pi, w=2.6)
p.dot((2*pi, 2*pi/3), None, color=ANS); p.dot((2*pi, 0), None, color=GIVEN); p.text((4.2, 1.35), "area function", at="e", color=ANS); p.text((4.3, F(4.3)), "$F$", at="se", color=GIVEN, size=17); fig("jump", p)

# ---------------------------------------------------------------- J7
p = Plot("stairs", (-.25, 2.35), (-.8, 8.2), 170, yunit=44); lab = {1: "$0$"}; tot = 0
p.axes(ticks={log(2): "log$_e 2$", log(4): "log$_e 4$", 2: "$2$"}, yticks=[1, 2, 3, 4, 5, 6, 7], origin=None)
for k in range(1, 8):
    l, r = log(k), min(log(k + 1), 2); p.region([(l, 0), (r, 0), (r, k), (l, k)], fill=FILL_BLUE, opacity=.9); p.seg((l, k), (r, k), color=GIVEN, w=3.4); tot += k*(r - l)
    if k > 1: p.seg((l, 0), (l, k), color=HELP, w=1.1, dash="3 3"); p.dot((l, k), None, color=ASK)
near(tot, 14 - log(5040)); p.seg((2, 0), (2, 7), w=1.4); p.curve(exp, 0, 2.03, color=ORANGE, w=2.4); p.text((1.33, exp(1.33)), "$y = e^x$", at="nw", color=ORANGE); p.text((.35, .5), "$y = [e^x]$", color=GIVEN); fig("stairs", p)

f = lambda x: abs(sin(x)); p = Plot("arches", (-.7, 13.6), (-.45, 1.55), 46, yunit=92); p.axes(ticks={pi: r"$\pi$", 2*pi: r"$2\pi$", 3*pi: r"$3\pi$", 4*pi: r"$4\pi$"}, yticks=[1])
for k in range(4): near(area(f, k*pi, k*pi + pi), 2, 1e-8); p.between(f, 0, k*pi, k*pi + pi, fill=FILL_BLUE if k % 2 == 0 else FILL_ORANGE); p.curve(f, k*pi, k*pi + pi, w=3); p.text((k*pi + pi/2, .45), "$2$", size=17)
fig("arches", p)

# ---------------------------------------------------------------- J8
A, B = .8, 4.2; f = lambda x: 1.1 + .13*(x - .2)**2 + .35*sin(1.2*x); xs = [A + (B - A)*k/2000 for k in range(2001)]; m, M = min(map(f, xs)), max(map(f, xs)); mean = area(f, A, B)/(B - A)
l, r = A, B
for _ in range(80):
    z = (l + r)/2; l, r = (z, r) if f(z) < mean else (l, z)
c = l; near(f(c), mean, 1e-9); p = Plot("bounds", (-.6, 5), (-.6, 3.9), 70); p.axes(ticks={A: "$a$", c: "$c$", B: "$b$"}); p.region([(A, 0), (B, 0), (B, m), (A, m)], fill=FILL_BLUE, opacity=1); p.between(f, m, A, B, fill=FILL_ORANGE)
for y, s in ((m, "$m$"), (M, "$M$")): p.seg((A, y), (B, y), color=INK, w=1.5); p.text((B, y), s, at="e")
for t in (A, B): p.seg((t, 0), (t, M), color=INK, w=1.5)
p.seg((A, mean), (B, mean), color=ANS, w=2.4, dash="8 5"); p.text((B, mean), "$f(c)$", at="e", color=ANS); drop(p, c, mean); p.curve(f, A, B, w=3); p.dot((c, mean), None, color=ASK, on=on(f)); fig("bounds", p)

# ---------------------------------------------------------------- tests
V = [(0, 2), (2, 2), (5, -1), (6, -1)]; p = Plot("test_broken", (-.8, 6.9), (-1.8, 2.9), 72); p.axes(ticks=[1, 2, 3, 4, 5, 6], yticks=[-1, 1, 2], origin="$O$")
for k in range(1, 7): p.seg((k, -1.5), (k, 2.5), color="#dddddd", w=1)
for k in (-1, 1, 2): p.seg((0, k), (6.5, k), color="#dddddd", w=1)
for a, b in zip(V, V[1:]): p.seg(a, b, w=3)
near(sum((b[0] - a[0])*(a[1] + b[1])/2 for a, b in zip(V, V[1:])), 4.5)
for v in V: p.dot(v, None, color=ASK)
p.text((3.1, 1), "$y = f(x)$", at="ne", color=GIVEN); fig("test_broken", p)

f = lambda x: 2 + 5*(x - 1)/3 - (x - 1)*(4 - x)/3; near(f(1), 2); near(f(4), 7); near(area(f, 1, 4), 12, 1e-8); assert all(slope(f, 1 + k*.1) > 0 for k in range(31))
p = Plot("test_inverse", (-.8, 5.3), (-.9, 8.4), 84, yunit=48); p.axes(ticks=[1, 4], yticks=[2, 7], origin="$O$")
p.curve(f, .75, 4.25, w=3)
for x, y in ((1, 2), (4, 7)): p.dot((x, y), None, color=ASK, on=on(f)); drop(p, x, y); p.seg((0, y), (x, y), color=HELP, w=1.2, dash="3 3")
p.text((3.1, f(3.1)), "$y = g(x)$", at="nw", color=GIVEN); fig("test_inverse", p)

def arch(p0, q0, m0, m1, S):   # quartic arch: zeros p0, q0, end slopes m0, m1, signed area S
    L = q0 - p0; A, s = m0*L, -m1*L; r = S/L - A/6   # A + B + C = s,  B/12 + C/20 = r
    C = (s - A - 12*r)/(1 - .6); B = s - A - C; return lambda x: (lambda t: t*(1 - t)*(A + B*t + C*t*t))((x - p0)/L)
P = [(0, 2, 3.4, -5, 3), (2, 4, -5, 4, -5), (4, 7, 4, -2, 4)]; F = [arch(*q) for q in P]
f = lambda x: F[0](x) if x <= 2 else F[1](x) if x <= 4 else F[2](x)
p = Plot("test_areas", (-.7, 7.8), (-4.7, 3.3), 68, yunit=46); p.axes(ticks=[7], yticks=None, origin="$O$"); p.text((1.98, 0), "$2$", at="sw", size=14); p.text((4.02, 0), "$4$", at="se", size=14)
for (a, b, *_, S), g, c in zip(P, F, (FILL_BLUE, FILL_ORANGE, FILL_BLUE)):
    near(area(g, a, b), S, 1e-8); assert all(g(a + (b - a)*k/50)*S > 0 for k in range(1, 50)); p.between(g, 0, a, b, fill=c); p.text(((a + b)/2 - (.15 if b == 7 else 0), .8 if S > 0 else -1.7), "$%d$" % abs(S), size=20)
p.curve(f, 0, 7, w=3); p.text((5.9, f(5.9)), "$y = f(x)$", at="ne", color=GIVEN); fig("test_areas", p)
