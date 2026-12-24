"""Figures for class 12 Maths Ch 9, Differential Equations -> assets/img/class12/math/9/*.svg

Every dash is drawn from the equation itself. Every solution curve is checked against its equation: at many points the slope of the
drawn curve (from a small step) must equal the right side of the equation.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/9")
pi, sin, cos, tan, exp, log, atan = math.pi, math.sin, math.cos, math.tan, math.exp, math.log, math.atan
O = (0, 0); sqrt = lambda x: math.sqrt(max(0, x))


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def near(a, b, e=1e-9): assert abs(a - b) < e, (a, b)
def on(f): return lambda x, y: y - f(x)
def solves(f, F, a, b, n=25):
    """y = f(x) satisfies y' = F(x, y) on [a, b]."""
    for k in range(n + 1):
        x = a + (b - a)*k/n; h = 1e-5; near((f(x + h) - f(x - h))/(2*h), F(x, f(x)), 1e-4*(1 + abs(F(x, f(x)))))
def dash(p, x, y, m, r=.17, color=HELP, w=1.6):
    """A dash of slope m (None: upright) with the middle at (x, y)."""
    d = (0, 1) if m is None else (1/math.hypot(1, m), m/math.hypot(1, m)); p.seg((x - r*d[0], y - r*d[1]), (x + r*d[0], y + r*d[1]), color=color, w=w)


# ---------------------------------------------------------------- 9.1
p = Plot("field", (-3.3, 3.3), (-3.3, 3.3), 58); p.axes(ticks=None, yticks=None)
for i in range(-6, 7):
    for j in range(-6, 7):
        if j: dash(p, i/2, j/2, -(i/2)/(j/2))
p.conic(A=1, C=1, F=-4, w=3); solves(lambda x: sqrt(4 - x*x), lambda x, y: -x/y, -1.9, 1.9); p.dot((2, 0), "2", at="se"); p.dot((0, 2), "2", at="ne"); fig("field", p)

# ---------------------------------------------------------------- 9.2
def cubic(kind):
    p = Plot("cubic" + kind, (-2.3, 2.3), (-4.6, 4.6), 46, yunit=34); p.axes(ticks=None, yticks=None)
    for k, c in zip((-2, 0, 2), (ORANGE, GIVEN, ANS)):
        f = (lambda x, k=k: x**3 - 2*x + k) if kind == "b" else (lambda x, k=k: x**3 + k*x + 1); p.curve(f, -2.2, 2.2, color=c, w=2.4)
    return p
fig("family", panels([cubic("b"), cubic("a")], cols=2, captions=["one $A$, three values of $B$", "one $B$, three values of $A$"]))

# ---------------------------------------------------------------- 9.3
F = lambda x, y: y*y; p = Plot("blowup", (-3.4, 3.4), (-3.2, 4.4), 56); p.axes(ticks=None, yticks=None); p.vline(1, color=HELP, w=1.3, dash="5 4")
f = lambda x: 1/(1 - x); solves(f, F, -3, .7); p.curve(f, -3.4, .772, w=3); p.dot((0, 1), "$(0, 1)$", at="nw", on=on(f))
g = lambda x: -1/(1 + x); solves(g, F, -.5, 3); p.curve(g, -.68, 3.4, color=ORANGE, w=2.4); p.seg((-3.4, 0), (3.2, 0), color=ANS, w=3)
p.text((1.1, 3.6), "$x = 1$", at="e", color=HELP); p.text((-2.3, .05), "$y = 0$", at="s", color=ANS); fig("blowup", p)

p = Plot("cooling", (-5, 62), (-6, 100), 5.6, yunit=3); p.axes(x="$t$ in min", y="$T$ in °C", ticks=[10, 20, 30, 40, 50], yticks=[30, 60, 90]); p.hline(30, color=HELP, w=1.3, dash="5 4")
k = log(1.5)/10
for T0, c in ((90, GIVEN), (60, ORANGE)): f = lambda t, T0=T0: 30 + (T0 - 30)*(2/3)**(t/10); solves(f, lambda t, T: -k*(T - 30), 1, 55); p.curve(f, 0, 57, color=c, w=3); p.dot((0, T0), on=on(f))
f = lambda t: 30 + 60*(2/3)**(t/10); near(f(10), 70); fig("cooling", p)

# ---------------------------------------------------------------- 9.4: y' = (x^2 + y^2)/(2xy), solutions x^2 - y^2 = Cx
F = lambda x, y: (x*x + y*y)/(2*x*y); p = Plot("rays", (-.4, 5), (-.5, 5.8), 62); p.axes(ticks=None, yticks=None)
for m in (1.25, 1.6, 2.2):
    p.curve(lambda x, m=m: m*x, 0, min(4.9, 5.7/m), color=HELP, w=1.1, dash="4 4"); r = .75
    while True:
        x = r/math.hypot(1, m); y = m*x
        if x > 4.7 or y > 5.5: break
        near(F(x, y), (1 + m*m)/(2*m)); dash(p, x, y, F(x, y), r=.2, color=ORANGE, w=2.4); r += .75
for c in (.6, 1.2, 2.4):
    f = lambda x, c=c: sqrt(x*x + c*x); solves(f, F, .3, 4); p.curve(f, 0, 4.9, w=2.4)
    for m in (1.25, 1.6, 2.2): near(f(c/(m*m - 1)), m*c/(m*m - 1))
fig("rays", p)

# ---------------------------------------------------------------- 9.5
F = lambda x, y: x - y; p = Plot("linear", (-1.8, 4.6), (-3, 4.4), 56); p.axes(ticks=None, yticks=None)
for c in (-3, -1.2, -.4, .4, 1.2, 3, 6): f = lambda x, c=c: x - 1 + c*exp(-x); solves(f, F, -1, 4); p.curve(f, -1.8, 4.6, w=2.2)
p.curve(lambda x: x - 1, -1.8, 4.6, color=ORANGE, w=3); p.text((3.1, 1.9), "$y = x - 1$", at="se", color=ORANGE); fig("linear", p)

# ---------------------------------------------------------------- J1
p = Plot("touching", (-3, 3), (-3.6, 4.4), 48); p.axes(ticks=None, yticks=None)
for a in (.5, 1, 2, -.7, -1.6): p.conic(A=1, C=1, E=-2*a, w=2.4, color=GIVEN if a > 0 else ORANGE)
fig("touching", p)

# ---------------------------------------------------------------- J2: y' = (x + y - 3)/(x - y + 1), centre (1, 2)
near(1 + 2 - 3, 0); near(1 - 2 + 1, 0); p = Plot("spiral", (-2.2, 4.4), (-1, 5.2), 56); p.axes(ticks=None, yticks=None)
for i in range(-4, 9):
    for j in range(-1, 11):
        x, y = i/2, j/2
        if (x, y) != (1, 2): dash(p, x, y, None if abs(x - y + 1) < 1e-9 else (x + y - 3)/(x - y + 1), r=.15)
r = lambda t: .42*exp(t); X = lambda t: 1 + r(t)*cos(t); Y = lambda t: 2 + r(t)*sin(t)
for k in range(30):
    t = -3 + .16*k; h = 1e-6; dx, dy = X(t + h) - X(t - h), Y(t + h) - Y(t - h); near(dy*(X(t) - Y(t) + 1), dx*(X(t) + Y(t) - 3), 1e-8)
p.param(X, Y, -7, 2.05, w=3); p.dot((1, 2)); p.text((1.12, 1.98), "$(1, 2)$", at="se"); fig("spiral", p)

# ---------------------------------------------------------------- J5
f = lambda x: .35*x*x + .6; x0 = 1.9; y0 = f(x0); m = .7*x0; T, N = x0 - y0/m, x0 + y0*m; p = Plot("tangents", (-.9, 5.1), (-1.5, 4), 66); p.axes(ticks=None, yticks=None)
p.curve(f, -.5, 3, w=3); p.line((T, 0), (x0, y0), color=ORANGE, w=2); p.line((N, 0), (x0, y0), color=PURPLE, w=2); p.seg((x0, 0), (x0, y0), color=HELP, w=1.3, dash="4 4"); p.perp((x0 + 1, y0 + m), (x0, y0), (N, 0))
p.dot((x0, y0), "$P$", at="n", on=on(f)); p.dot((T, 0), "$T$", at="nw"); p.dot((x0, 0), "$F$", at="s"); p.dot((N, 0), "$N$", at="ne"); near((y0/(x0 - T))*(y0/(x0 - N)), -1); assert T < x0 < N
p.text((3.2, 3.2), "tangent", at="e", color=ORANGE); p.text((3.1, 1.35), "normal", at="ne", color=PURPLE); fig("tangents", p)

p = Plot("orthogonal", (-3.3, 3.3), (-2.8, 2.8), 60); p.axes(ticks=None, yticks=None)
for a in (.25, .8, 2.6, -.25, -.8, -2.6): f = lambda x, a=a: a*x*x; solves(f, lambda x, y: 2*y/x, .2, 1); p.curve(f, -3.3, 3.3, w=2)
for c in (.6, 2, 4.2): p.conic(A=.5, C=1, F=-c, color=ORANGE, w=2.4); f = lambda x, c=c: sqrt(c - x*x/2); solves(f, lambda x, y: -x/(2*y), -.9, .9)
fig("orthogonal", p)

# ---------------------------------------------------------------- J8
F = lambda x, y: y*(4 - y)/4; p = Plot("logistic", (-2.6, 5), (-1.1, 6.2), 54); p.axes(ticks=None, yticks=[2, 4]); p.hline(2, color=HELP, w=1.2, dash="4 4")
for C in (.25, 1, 5, 25, -.3): f = lambda x, C=C: 4/(1 + C*exp(-x)); solves(f, F, 0, 4); p.curve(f, -2.6 if C > 0 else -.1, 5, w=2.4)
f = lambda x: 4/(1 + exp(-x) * -.3); p.hline(4, color=ORANGE, w=3); p.hline(0, color=ORANGE, w=3)
for C in (1, 5, 25): x = log(C); near(4/(1 + C*exp(-x)), 2); p.dot((x, 2))
f = lambda x: 4/(1 + 25*exp(-x)); fig("logistic", p)

# ---------------------------------------------------------------- worked examples
f = lambda x: 1/x + 2*x; m = lambda x: 2 - 1/x**2; solves(f, lambda x, y: y/x - 2/x**2, .3, 3); a = 1.0; T = f(a) - a*m(a); near(.5*T*a, 1)
p = Plot("triangle", (-.6, 3), (-.7, 5.6), 82, yunit=58); p.axes(ticks=[1], yticks=[3]); p.region([O, (0, T), (a, 3)]); p.curve(f, .19, 2.7, w=3); p.line((0, T), (a, f(a)), color=ORANGE, w=2); p.seg(O, (a, 3), color=INK, w=1.6); p.seg(O, (0, T), w=2.6)
p.seg((a, 0), (a, 3), color=HELP, w=1.2, dash="4 4"); p.dot((0, T), "$T$", at="nw"); p.dot((a, 3), "$P$", at="se", on=on(f)); near(f(1), 3); p.text((.29, 1.78), "area 1", at="c", color=GIVEN, size=12); fig("triangle", p)

near(2*2 + 4*4, 5*4); P = (2, 4); s = 2*2*4/(2*2 - 4*4); T = P[0] - P[1]/s; near(abs(T), math.hypot(P[0] - T, P[1]))
p = Plot("we5", (-3, 4.8), (-.9, 5.6), 56); p.axes(ticks=None, yticks=None); p.conic(A=1, C=1, E=-5, w=3); Q = (5*sin(2.0)/2, 2.5 - 2.5*cos(2.0)); near(Q[0]**2 + Q[1]**2, 5*Q[1])
s = 2*Q[0]*Q[1]/(Q[0]**2 - Q[1]**2); t = Q[0] - Q[1]/s; near(t, math.hypot(Q[0] - t, Q[1])); p.seg(O, (t, 0), color=ORANGE, w=3.2); p.seg((t, 0), Q, color=ORANGE, w=3.2)
p.dot((t, 0), "$T$", at="s"); p.dot(Q, "$P$", at="ne"); p.dot((0, 2.5), "$C$", at="w"); p.seg((0, 2.5), Q, color=HELP, w=1.3, dash="4 4"); p.perp((0, 2.5), Q, (t, 0)); fig("we5", p)

# ---------------------------------------------------------------- exercises
f = lambda x: -sqrt(x*x + 4); solves(f, lambda x, y: x/y, -3, 3); p = Plot("e_hyper", (-3.6, 3.6), (-4.3, 4.3), 44); p.axes(ticks=None, yticks=None); p.curve(lambda x: -f(x), color=HELP, w=1.6, dash="5 4"); p.curve(f, w=3); p.dot((0, -2), "$(0, -2)$", at="ne", on=on(f)); fig("e_hyper", p)

f = lambda x: (x + 4)**2 - 3; solves(f, lambda x, y: 2*(y + 3)/(x + 4), -3.5, -1); near(f(-2), 1); p = Plot("e_parab", (-7, 1.2), (-4, 4), 46); p.axes(ticks=None, yticks=None); p.curve(f, w=3); p.line((-2, 1), (-1, 5), color=ORANGE, w=2); p.line((-4, -3), (-2, 1), color=HELP, w=1.6, dash="5 4")
p.dot((-4, -3), "$(-4, -3)$", at="s"); p.dot((-2, 1), "$P$", at="se", on=on(f)); near((1 + 3)/(-2 + 4)*2, 4); fig("e_parab", p)

# ---------------------------------------------------------------- tests
p = Plot("t_field", (-2.4, 2.4), (-1.4, 3.4), 74); p.axes(ticks=[-2, -1, 1, 2], yticks=[-1, 1, 2, 3])
for i in range(-4, 5):
    for j in range(-2, 7):
        if (j == 0 and i % 2 == 0) or (i == 0 and j % 2 == 0): continue          # keep the numbers on the axes free
        dash(p, i/2, j/2, j/2 - i*i/4, r=.17, color=GIVEN, w=2)
near(1 - 1*1, 0); fig("t_field", p)

p = Plot("t_tanks", (-.6, 7.4), (-1.1, 6), 50); p.region([(0, 0), (3, 0), (3, 4.4), (0, 4.4)], opacity=1); p.region([(5, 0), (6, 0), (6, 1.2), (5, 1.2)], opacity=1); p.region([(3, 0), (5, 0), (5, .4), (3, .4)], opacity=1)
for a, b in (((0, 5.2), (0, 0)), ((0, 0), (6, 0)), ((3, 5.2), (3, .45)), ((3, .45), (5, .45)), ((5, .45), (5, 5.2)), ((6, 0), (6, 5.2))): p.seg(a, b, w=2.6)
p.text((1.5, 5.4), "$A$", color=INK, bold=True); p.text((5.5, 5.4), "$B$", color=INK, bold=True); p.dim((-.25, 0), (-.25, 4.4), "$x$", at="w"); p.dim((6.3, 0), (6.3, 1.2), "$y$", at="e")
p.dim((0, -.35), (3, -.35), "base 3 m²", at="s"); p.dim((5, -.35), (6, -.35), "base 1 m²", at="s"); fig("t_tanks", p)
