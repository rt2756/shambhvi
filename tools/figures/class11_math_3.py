"""Figures for class 11 Maths Ch 3, Trigonometric Functions -> assets/img/class11/math/3/*.svg

Every point is computed from its angle, and every printed value is compared with the drawing.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/3")
pi, sin, cos, tan = math.pi, math.sin, math.cos, math.tan
O = (0, 0)


def upright(s):
    """sin, cos ... in labels are set upright: in formulas "2 cos x" keeps cos upright (not used inside fractions)."""
    return re.sub(r"\\(sin|cos|tan|sec) ?", lambda m: "$" + m.group(1) + "\u2009$", s).replace("$$", "")
_text = Plot.text
def _t(self, p, s, *a, **k): return _text(self, p, upright(s), *a, **k)
Plot.text = _t


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def at(a, r=1): return (r*cos(a), r*sin(a))
def circle(p, r=1, c=O, **kw): p.param(lambda t: c[0] + r*cos(t), lambda t: c[1] + r*sin(t), 0, 2*pi, **({"color": INK, "w": 1.8} | kw))
def arc(p, a, b, r=1, color=GIVEN, w=3, head=False, grow=0):
    f = lambda t: r + grow*(t - a); p.param(lambda t: f(t)*cos(t), lambda t: f(t)*sin(t), a, b, color=color, w=w)
    if head: e = b - math.copysign(0.1/max(r, .5), b - a); p._head((f(e)*cos(e), f(e)*sin(e)), (f(b)*cos(b), f(b)*sin(b)), color)
def on1(x, y): return x*x + y*y - 1
def pil(ks, d=2):
    """Tick labels for the multiples k*pi/d."""
    out = {}
    for k in ks:
        g = math.gcd(k, d); n, m = abs(k)//g, d//g; s = "-" if k < 0 else ""; top = "\\pi" if n == 1 else f"{n}\\pi"; out[k*pi/d] = f"${s}{top}$" if m == 1 else f"${s}\\frac{{{top}}}{{{m}}}$"
    return out


# ---------------------------------------------------------------- angles
def turn(name, a, label):
    p = Plot(name, (-1.15, 2.0), (-1.7, 1.75), 56); p.arrow(O, (1.95, 0), w=2); p.arrow(O, at(a, 1.8), color=ASK, w=2.4); p.dot(O)
    r = 0.55; arc(p, 0, a, r=r, color=GIVEN, w=2, head=True, grow=0.045 if abs(a) > 2*pi else 0)
    if a < 2*pi: p.text((1.3, 0), "initial side", at="s" if a > 0 else "n", size=13)
    return p
fig("turns", panels([turn("t60", pi/3, 0), turn("tm60", -pi/3, 0), turn("t420", 7*pi/3, 0)], cols=3, captions=["$60^\\circ$", "$-60^\\circ$", "$420^\\circ$"]))

p = Plot("radian", (-1.35, 1.45), (-1.2, 1.2), 125); circle(p); p.region([O] + [at(k/40) for k in range(41)], fill=FILL_BLUE)
p.seg(O, at(0), label="$r$", at="s", expect=1); p.seg(O, at(1)); p.seg(O, at(2), color=HELP, w=1.6); arc(p, 0, 1, w=4); arc(p, 1, 2, color=ORANGE, w=4)
p.text(at(0.5, 1.03), "arc $r$", at="e", color=GIVEN); p.text(at(1.5, 1.02), "one more $r$", at="n", color=ORANGE); p.text(at(0.5, 0.62), "$1$ radian", color=GIVEN); p.text(at(1.5, 0.64), "$1$ radian", color=ORANGE); p.dot(O); fig("radian", p)

# ---------------------------------------------------------------- unit circle
x = 1.05; P = at(x); p = Plot("circle", (-1.35, 1.6), (-1.3, 1.4), 125); p.axes(); circle(p); p.region([O, (P[0], 0), P], fill=FILL_BLUE)
arc(p, 0, x, w=4); p.seg(O, P, w=2, label="$1$", at="nw", expect=1); p.seg((P[0], 0), P, color=ASK, w=3, label="$\\sin x$", at="e", expect=sin(x)); p.seg(O, (P[0], 0), color=ANS, w=3, label="$\\cos x$", at="s", expect=cos(x))
p.perp(O, (P[0], 0), P); p.dot(P, "$P(\\cos x, \\sin x)$", at="ne", on=on1); p.dot((1, 0), "$A$", at="se"); p.text(at(x/2, 1.02), "arc $x$", at="e", color=GIVEN); p.angle(O, (1, 0), P, "$x$", r=26, expect=math.degrees(x)); fig("circle", p)

a = Plot("sq", (-0.2, 1.3), (-0.2, 1.2), 130); T = [O, (1, 0), (1, 1)]; a.region(T); a.seg(O, (1, 0), label="$1$", at="s", expect=1); a.seg((1, 0), (1, 1), label="$1$", at="e", expect=1); a.seg(O, (1, 1), label="$\\sqrt{2}$", at="nw", expect=2**.5); a.perp(O, (1, 0), (1, 1)); a.angle(O, (1, 0), (1, 1), "$45^\\circ$", expect=45, lr=44)
b = Plot("tri", (-0.2, 2.3), (-0.2, 1.95), 90); h = 3**.5; b.region([O, (1, 0), (1, h)]); b.seg(O, (1, 0), label="$1$", at="s", expect=1); b.seg((1, 0), (1, h), color=ASK, label="$\\sqrt{3}$", at="e", expect=h); b.seg(O, (1, h), label="$2$", at="nw", expect=2); b.seg((1, 0), (2, 0), color=HELP, dash=DASH); b.seg((2, 0), (1, h), color=HELP, dash=DASH, expect=2)
b.perp(O, (1, 0), (1, h)); b.angle(O, (1, 0), (1, h), "$60^\\circ$", expect=60, lr=40); b.angle((1, h), O, (1, 0), "$30^\\circ$", expect=30, r=34, lr=68); fig("special", panels([a, b]))

p = Plot("signs", (-1.6, 1.6), (-1.35, 1.4), 120); p.axes(origin=None); circle(p)
for q, (n, l1, l2) in enumerate([("I", "all", ""), ("II", "$\\sin$, $\\mathrm{cosec}$", ""), ("III", "$\\tan$, $\\cot$", ""), ("IV", "$\\cos$, $\\sec$", "")]):
    m = at(pi/4 + q*pi/2, 0.62); s1, s2 = ("+" if cos(pi/4 + q*pi/2) > 0 else "-"), ("+" if sin(pi/4 + q*pi/2) > 0 else "-")
    lab = {0: "all positive", 1: "sin, cosec", 2: "tan, cot", 3: "cos, sec"}[q]; p.text((m[0], m[1] + 0.2), n, bold=True); p.text(m, lab, color=ANS); p.text((m[0], m[1] - 0.18), f"$({s1}, {s2})$", color=GIVEN)
fig("signs", p)

x = 0.55; p = Plot("mirror", (-1.75, 1.75), (-1.3, 1.35), 118); p.axes(origin=None); circle(p)
M = {"$x$": (x, "ne", "$(c, s)$"), "$\\pi - x$": (pi - x, "nw", "$(-c, s)$"), "$\\pi + x$": (pi + x, "sw", "$(-c, -s)$"), "$-x$": (-x, "se", "$(c, -s)$")}
for k, (t, s, co) in M.items():
    sg = [1 if v > 0 else -1 for v in at(t)]; assert co == f"$({'-' if sg[0] < 0 else ''}c, {'-' if sg[1] < 0 else ''}s)$" and abs(abs(cos(t)) - cos(x)) < 1e-12
    p.seg(O, at(t), color=GIVEN if t == x else HELP, w=2); p.dot(at(t), None, on=on1, color=GIVEN if t == x else INK); q = at(t, 1.12); p.text((q[0], q[1]), k, at="e" if q[0] > 0 else "w", color=GIVEN if t == x else INK); p.text((q[0], q[1] - 0.17), co, at="e" if q[0] > 0 else "w", size=13, color="#455a64")
P4 = [at(t) for t, _, _ in M.values()]
for u, v in zip(P4, P4[1:] + P4[:1]): p.seg(u, v, color=HELP, w=1.2, dash=DASH)
p.angle(O, (1, 0), at(x), None, r=30); p.text((0.0, -1.3), "$c = \\cos x$, $s = \\sin x$", at="s", size=14); fig("mirror", p)

# ---------------------------------------------------------------- graphs
p = Plot("sincos", (-2*pi - .4, 2*pi + .5), (-1.35, 1.45), 54, yunit=70); p.axes(ticks=pil([-4, -3, -2, -1, 1, 2, 3, 4]), yticks=[-1, 1])
p.curve(sin, -2*pi, 2*pi, color=GIVEN); p.curve(cos, -2*pi, 2*pi, color=ORANGE); p.text((2.35, sin(2.35)), "$y = \\sin x$", at="ne", color=GIVEN); p.text((-0.75, cos(-0.75)), "$y = \\cos x$", at="nw", color=ORANGE); fig("sincos", p)

p = Plot("tan", (-1.5*pi - .5, 1.5*pi + .6), (-4, 4.2), 52, yunit=34); p.axes(ticks=pil([-2, 2]), yticks=[-1, 1])
for k in (-3, -1, 1, 3): p.seg((k*pi/2, -4), (k*pi/2, 4), color=HELP, w=1.3, dash=DASH); p.text((k*pi/2, -4), pil([k])[k*pi/2], at="s", size=13)
for k in (-1, 0, 1): p.curve(tan, k*pi - pi/2 + 1e-4, k*pi + pi/2 - 1e-4)
p.dot((pi/4, 1), "$\\left(\\frac{\\pi}{4}, 1\\right)$".replace("\\left", "").replace("\\right", ""), at="e", size=12, on=lambda u, v: v - tan(u)); fig("tan", p)

p = Plot("sec", (-1.5*pi - .4, 1.5*pi + .9), (-4, 4.2), 52, yunit=34); p.axes(ticks=pil([-2, 2]), yticks=[-1, 1])
for k in (-3, -1, 1, 3): p.seg((k*pi/2, -4), (k*pi/2, 4), color=HELP, w=1.3, dash=DASH); p.text((k*pi/2, -4), pil([k])[k*pi/2], at="s", size=13)
p.curve(cos, -1.5*pi, 1.5*pi, color=ORANGE, w=1.8, dash=DASH)
for k in (-1, 0, 1): p.curve(lambda u: 1/cos(u), k*pi - pi/2 + 1e-4, k*pi + pi/2 - 1e-4)
p.text((0.62, 3.4), "$y = \\sec x$", at="w" if 0 else "c", color=GIVEN, size=14); p.text((1.5*pi, 0.45), "$y = \\cos x$", at="e", color=ORANGE, size=14); fig("sec", p)

# ---------------------------------------------------------------- chord proof, rhombus
def chord(name, a, b, la, lb, aa, ab, lr=62):
    p = Plot(name, (-1.3, 1.55), (-1.15, 1.35), 104); p.axes(origin=None); circle(p); P, Q = at(a), at(b); p.region([O, P, Q], fill=FILL_BLUE)
    p.seg(O, P); p.seg(O, Q); p.seg(P, Q, color=ASK, w=3, expect=2*sin((X - Y)/2)); p.dot(P, la, at=aa, on=on1); p.dot(Q, lb, at=ab, on=on1); p.angle(O, Q, P, "$x - y$", r=26, lr=lr, expect=math.degrees(X - Y)); return p
X, Y = 1.95, 0.55
fig("chord", panels([chord("before", X, Y, "$P$, angle $x$", "$Q$, angle $y$", "nw", "ne"), chord("after", X - Y, 0, "angle $x - y$", "$(1, 0)$", "ne", "ne", 50)], captions=["before the turn", "turned back by $y$"]))

C, D = 1.35, 0.25; U, V = at(C), at(D); S = (U[0] + V[0], U[1] + V[1]); assert abs(math.atan2(S[1], S[0]) - (C + D)/2) < 1e-12 and abs(dist(O, S) - 2*cos((C - D)/2)) < 1e-12
p = Plot("rhombus", (-0.3, 1.9), (-0.2, 1.5), 170); p.axes(); p.region([O, V, S, U], fill=FILL_BLUE); p.arrow(O, U, color=GIVEN, w=2.6); p.arrow(O, V, color=GIVEN, w=2.6); p.seg(U, S, color=HELP, w=1.6); p.seg(V, S, color=HELP, w=1.6); p.arrow(O, S, color=ASK, w=2.6)
p.text((U[0]/2, U[1]/2), "$1$", at="w", color=GIVEN); p.text((V[0]*.72, V[1]*.72), "$1$", at="s", color=GIVEN); p.text(U, "angle $C$", at="n", color=GIVEN); p.text(V, "angle $D$", at="e", color=GIVEN); p.text(S, "angle $\\frac{C + D}{2}$", at="n", color=ASK); p.text((S[0]*.48, S[1]*.48), "$2\\cos\\frac{C - D}{2}$", at="e", color=ASK, size=14); fig("rhombus", p)

# ---------------------------------------------------------------- one wave
f = lambda t: 3*sin(t) + 4*cos(t); t0 = math.atan2(3, 4); assert abs(f(t0) - 5) < 1e-12 and abs(max(f(k/1000) for k in range(6300)) - 5) < 1e-4
p = Plot("wave", (-0.6, 2*pi + 1.5), (-5.8, 6.2), 62, yunit=24); p.axes(ticks=pil([2]), yticks=[-5, 3, 5]); p.hline(5, color=HELP, w=1.1, dash=DASH); p.hline(-5, color=HELP, w=1.1, dash=DASH)
p.curve(lambda t: 3*sin(t), 0, 2*pi, color=ORANGE, w=1.8, dash=DASH); p.curve(lambda t: 4*cos(t), 0, 2*pi, color=ANS, w=1.8, dash=DASH); p.curve(f, 0, 2*pi, w=3); p.dot((t0, 5), None, on=lambda u, v: v - f(u))
p.text((2*pi, -0.0), "$3\\sin x$", at="ne", color=ORANGE, size=13); p.text((2*pi, 4), "$4\\cos x$", at="se", color=ANS, size=13); p.text((1.55, 3.4), "$3\\sin x + 4\\cos x$", at="e", color=GIVEN); fig("wave", p)

# ---------------------------------------------------------------- general solutions
def gen(name, angles, line, labels, ats):
    p = Plot(name, (-1.35, 1.45), (-1.3, 1.35), 84); p.axes(origin=None); circle(p); (u, v) = line; p.seg(u, v, color=ORANGE, w=1.8, dash=DASH)
    for t, l, w in zip(angles, labels, ats): p.seg(O, at(t), color=GIVEN, w=1.8); p.dot(at(t), l, at=w, on=on1, color=GIVEN)
    return p
r3 = 3**.5/2; assert abs(sin(pi/6) - sin(5*pi/6)) < 1e-12 and abs(sin(pi/6) - .5) < 1e-12 and abs(cos(pi/3) - .5) < 1e-12 and abs(tan(pi/4) - tan(5*pi/4)) < 1e-12
fig("general", panels([gen("gs", [pi/6, 5*pi/6], ((-r3, .5), (r3, .5)), ["$\\frac{\\pi}{6}$", "$\\frac{5\\pi}{6}$"], ["ne", "nw"]), gen("gc", [pi/3, -pi/3], ((.5, -r3), (.5, r3)), ["$\\frac{\\pi}{3}$", "$-\\frac{\\pi}{3}$"], ["ne", "se"]), gen("gt", [pi/4, 5*pi/4], (at(5*pi/4), at(pi/4)), ["$\\frac{\\pi}{4}$", "$\\frac{5\\pi}{4}$"], ["ne", "sw"])], cols=3,
    captions=[upright(c) for c in ("$\\sin x = \\frac{1}{2}$", "$\\cos x = \\frac{1}{2}$", "$\\tan x = 1$")]))

# ---------------------------------------------------------------- counting
def roots(g, a, b, n=20000):
    out = []
    for i in range(n):
        u, v = a + (b - a)*i/n, a + (b - a)*(i + 1)/n
        if g(u)*g(v) < 0 or g(u) == 0:
            for _ in range(60): m = (u + v)/2; u, v = (u, m) if g(u)*g(m) <= 0 else (m, v)
            out.append(u)
    return out
g = lambda t: sin(t) - t/10; Rs = roots(g, -10.0123, 10.0101); assert len(Rs) == 7
p = Plot("count", (-11.5, 11.8), (-1.35, 1.5), 32, yunit=62); p.axes(ticks={-10: "$-10$", 10: "$10$", 2*pi: "$2\\pi$", pi: "$\\pi$"}, yticks=[-1, 1]); p.curve(sin, -11, 11); p.curve(lambda t: t/10, -11, 11, color=ORANGE, w=2)
for t in Rs: p.dot((t, sin(t)), None, on=lambda u, v: v - u/10, color=ASK)
p.text((11, 1.1), "$y = \\frac{x}{10}$", at="nw", color=ORANGE, size=14); p.text((-4.7, 1), "$y = \\sin x$", at="n", color=GIVEN, size=14); fig("count", p)

# ---------------------------------------------------------------- sine rule
R = 1.0; aB, aC, aA = math.radians(205), math.radians(325), math.radians(80); A, B, Cc = at(aA), at(aB), at(aC); Dd = (-B[0], -B[1])
ang = lambda v, p_, q: math.degrees(math.acos(((p_[0]-v[0])*(q[0]-v[0]) + (p_[1]-v[1])*(q[1]-v[1]))/dist(v, p_)/dist(v, q))); assert abs(ang(A, B, Cc) - ang(Dd, B, Cc)) < 1e-9 and abs(ang(Cc, B, Dd) - 90) < 1e-9 and abs(dist(B, Cc) - 2*R*sin(math.radians(ang(A, B, Cc)))) < 1e-12
p = Plot("sine_rule", (-1.3, 1.45), (-1.15, 1.2), 135); circle(p, color=HELP); p.region([A, B, Cc])
for u, v, l, w in ((B, Cc, "$a$", "s"), (A, Cc, None, "e"), (A, B, "$c$", "w")): p.seg(u, v, w=2.4, label=l, at=w)
p.text((A[0]*.72 + Cc[0]*.28, A[1]*.72 + Cc[1]*.28), "$b$", at="w"); p.seg(B, Dd, color=ORANGE, w=2); p.seg(Dd, Cc, color=ORANGE, w=2, dash=DASH); p.perp(B, Cc, Dd, color=ORANGE); p.angle(A, B, Cc, None, r=22); p.angle(Dd, B, Cc, None, r=22)
p.dot(A, "$A$", at="n", on=on1); p.dot(B, "$B$", at="w", on=on1); p.dot(Cc, "$C$", at="se", on=on1); p.dot(Dd, "$D$", at="ne", on=on1, color=ORANGE); p.dot(O, None, color=ORANGE); p.text((-0.36, -0.17), "$2R$", at="nw", color=ORANGE); fig("sine_rule", p)

# ---------------------------------------------------------------- tests
P = (-0.6, 0.8); p = Plot("test_circle", (-1.35, 1.4), (-1.25, 1.35), 118); p.axes(); circle(p); p.seg(O, P, w=2.2); p.dot(P, "$P$", at="nw", on=on1); p.seg((-.6, 0), P, color=HELP, w=1.4, dash=DASH); p.seg((0, .8), P, color=HELP, w=1.4, dash=DASH); p.text((-.6, 0), "$-0.6$", at="s", size=13); p.text((0, .8), "$0.8$", at="e", size=13)
p.angle(O, (1, 0), P, "$x$", r=28, expect=math.degrees(math.atan2(.8, -.6))); fig("test_circle", p)
w = lambda t: 1 - 2*sin(2*t); p = Plot("test_wave", (-0.5, 2*pi + .5), (-1.6, 3.7), 74, yunit=38); p.axes(ticks=pil([1, 2, 3, 4]), yticks=[-1, 1, 3]); p.hline(3, color=HELP, w=1, dash=DASH); p.hline(-1, color=HELP, w=1, dash=DASH); p.curve(w, 0, 2*pi); p.dot((0, 1), None, on=lambda u, v: v - w(u)); fig("test_wave", p)
p = Plot("test_cos", (-11.6, 11.8), (-1.35, 1.5), 32, yunit=62); p.axes(ticks=pil([-3, -2, -1, 1, 2, 3], 1), yticks=[-1, 1]); p.curve(cos, -11, 11); assert len(roots(lambda t: cos(t) - t*t/100, -10.013, 10.011)) == 6; fig("test_cos", p)
r, t = 10, pi/9; Q = at(t, r); L = (Q[1], Q[1]); p = Plot("test_sector", (-0.8, 11), (-1, 7.9), 34); p.param(lambda u: r*cos(u), lambda u: r*sin(u), 0, pi/4, w=2.4); p.seg(O, (r, 0), w=2.4, color=GIVEN); p.seg(O, at(pi/4, r), w=2.4, color=GIVEN)
box = [(Q[1], 0), (Q[0], 0), Q, L]; assert abs(L[1] - L[0]) < 1e-12; p.region(box, fill=FILL_ORANGE, opacity=1)
for u, v in zip(box, box[1:] + box[:1]): p.seg(u, v, color=ORANGE, w=2.2)
p.angle(O, (r, 0), at(pi/4, r), "$45^\\circ$", expect=45, r=26, lr=46); p.dot(O, "$O$", at="sw"); p.dot((r, 0), "$A$", at="se"); p.dot(at(pi/4, r), "$B$", at="ne"); p.dot(Q, "$P$", at="ne", on=lambda u, v: u*u + v*v - r*r); fig("test_sector", p)
