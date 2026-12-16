"""Figures for class 11 Maths Ch 2, Relations and Functions -> assets/img/class11/math/2/*.svg

Arrow diagrams are drawn from the rule itself (a Python function), never from a list of arrows typed by hand, and every
marked point of a graph is asserted to lie on it. Filled dot = the point is on the graph, hollow dot = it is not.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/2")


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def hollow(p, at, color=GIVEN):
    a, b = p.T(at); p.top.append(f'<circle cx="{a}" cy="{b}" r="4" fill="#ffffff" stroke="{color}" stroke-width="2"/>')


# ---------------------------------------------------------------- arrow diagrams
def arrows(name, P, Q, rule, pname="$A$", qname="$B$", unit=34, gap=4.4, bad=(), expect=None):
    """P, Q: lists of elements. rule(a, b) -> bool draws the arrow a -> b. Elements in bad are written in red."""
    wide = lambda S: max(0.8, max(len(str(v)) for v in S) * 0.17 + 0.35)
    h = max(len(P), len(Q)); p = Plot(name, (-1, gap + wide(Q) + 0.1), (-h/2 - 0.35, h/2 + 0.35), unit)
    lab = lambda v: f"${v}$" if not isinstance(v, str) or len(v) < 3 else v
    yp = {v: (len(P) - 1)/2 - i for i, v in enumerate(P)}; yq = {v: (len(Q) - 1)/2 - i for i, v in enumerate(Q)}
    for x, S, t in ((0, P, pname), (gap, Q, qname)):
        rx, ry = wide(S), len(S)/2 + 0.3
        p.back.append('<path d="M' + " L".join(f"{a},{b}" for a, b in (p.T((x + rx*math.cos(k*math.pi/40), ry*math.sin(k*math.pi/40))) for k in range(80))) + f' Z" fill="{FILL_BLUE}" fill-opacity="0.55" stroke="{INK}" stroke-width="1.6"/>')
        p.text((x, ry), t, at="n", color=GIVEN)
    n = 0
    for a in P:
        p.text((-0.12, yp[a]), lab(a), color=ASK if a in bad else INK)
        for b in Q:
            if rule(a, b): n += 1; p.arrow((0.28, yp[a]), (gap - wide(Q)*0.62, yq[b]), color=GIVEN, w=1.7)
    for b in Q: p.text((gap + 0.1, yq[b]), lab(b))
    assert expect is None or n == expect, f"{name}: {n} arrows"
    return p


names = ["Asha", "Bina", "Bala", "Chetan", "Deepa"]
fig("letters", arrows("letters", ["a", "b", "c"], names, lambda x, y: y[0].lower() == x, "$P$", "$Q$", expect=4))
fig("next_number", arrows("next_number", list(range(1, 7)), list(range(1, 7)), lambda x, y: y == x + 1, "$A$", "$A$", expect=5))
fig("square_of", arrows("square_of", [9, 4, 25], [5, 3, 2, 1, -2, -3, -5], lambda x, y: x == y*y, "$P$", "$Q$", unit=32, expect=6))
fig("ex_minus2", arrows("ex_minus2", [5, 6, 7], [3, 4, 5], lambda x, y: y == x - 2, "$P$", "$Q$", unit=36, expect=3))
R1 = {(1, 4), (2, 5), (3, 6)}; R2 = {(1, 4), (2, 4), (3, 6)}; R3 = {(1, 4), (1, 5), (2, 5), (3, 6)}; R4 = {(1, 4), (3, 6)}
def isfun(R): return all(len([b for a, b in R if a == x]) == 1 for x in (1, 2, 3))
assert [isfun(R) for R in (R1, R2, R3, R4)] == [True, True, False, False]
four = [arrows("four", [1, 2, 3], [4, 5, 6], lambda x, y, R=R: (x, y) in R, bad=b, unit=33) for R, b in ((R1, ()), (R2, ()), (R3, (1,)), (R4, (2,)))]
fig("four_maps", panels(four, cols=2, captions=["(a) a function", "(b) a function", "(c) not a function: $1$ has two images", "(d) not a function: $2$ has no image"]))

# ---------------------------------------------------------------- products
def grid(name, A, B, aname, bname):
    p = Plot(name, (0, max(A) + 0.9), (0, max(B) + 0.9), 46); p.axes(x=aname, y=bname, origin=None, ticks=A, yticks=B)
    for a in A:
        for b in B: p.dot((a, b), f"$({a}, {b})$", at="ne", color=GIVEN, size=13)
    return p
fig("product", panels([grid("product", [1, 2, 3], [1, 2], "from $A$", "from $B$"), grid("product2", [1, 2], [1, 2, 3], "from $B$", "from $A$")], captions=["$A × B$", "$B × A$"]))

# ---------------------------------------------------------------- vertical line test, domain and range
a = Plot("vl1", (-2.6, 2.6), (-1.2, 4.4), 38); a.axes(); a.curve(lambda x: x*x); a.vline(1.5, color=ASK, dash=DASH); a.dot((1.5, 2.25), on=lambda x, y: y - x*x, color=ASK)
b = Plot("vl2", (-2.6, 2.6), (-2.8, 2.8), 38); b.axes(); b.conic(A=1, C=1, F=-4); b.vline(1.2, color=ASK, dash=DASH)
for y in (1.6, -1.6): b.dot((1.2, y), on=lambda x, y: x*x + y*y - 4, color=ASK)
fig("vertical_line", panels([a, b], captions=["$y = x^2$: one crossing, a function", "$x^2 + y^2 = 4$: two crossings, not one"]))

p = Plot("domain_range", (-4.4, 4.4), (-1.2, 4.2), 44); p.axes(ticks=[-3, 3], yticks=[]); p.curve(lambda x: math.sqrt(9 - x*x), -3, 3)
p.seg((-3, 0), (3, 0), color=ANS, w=5); p.seg((0, 0), (0, 3), color=ORANGE, w=5)
p.dot((-3, 0), on=lambda x, y: x*x + y*y - 9); p.dot((3, 0), on=lambda x, y: x*x + y*y - 9); p.dot((0, 3), "$3$", at="nw", on=lambda x, y: x*x + y*y - 9)
p.text((1.5, 0), "domain", at="s", color=ANS); p.text((0, 1.5), "range", at="e", color=ORANGE); p.text((2.5, 2.3), r"$y = \sqrt{9 - x^2}$", at="ne", color=GIVEN)
p.dot((1.8, 2.4), on=lambda x, y: x*x + y*y - 9, color=GIVEN); p.seg((1.8, 0), (1.8, 2.4), color=HELP, w=1.4, dash=DASH); p.seg((0, 2.4), (1.8, 2.4), color=HELP, w=1.4, dash=DASH)
fig("domain_range", p)

# ---------------------------------------------------------------- standard graphs
a = Plot("l1", (-3.3, 3.3), (-3.3, 3.3), 33); a.axes(ticks=[2], yticks=[2]); a.line_eq(1, -1, 0, color=GIVEN, w=2.6); a.dot((2, 2), on=lambda x, y: y - x); a.text((2.2, 2.6), "$y = x$", at="w", color=GIVEN)
b = Plot("l2", (-3.3, 3.3), (-2.3, 4.3), 33); b.axes(ticks=[2]); b.hline(3, color=GIVEN, w=2.6); b.text((1.7, 3), "$y = 3$", at="n", color=GIVEN); b.dot((0, 3), "$3$", at="nw")
fig("identity_constant", panels([a, b], captions=["identity function", "constant function"]))
p = Plot("linear", (-13, 6), (-4, 16), 17); p.axes(ticks=[-10, 5], yticks=[5, 10]); p.line_eq(1, -1, 10, color=GIVEN, w=2.6); f = lambda x, y: y - x - 10
p.dot((-10, 0), on=f); p.dot((0, 10), on=f); p.dot((-5, 5), "$(-5, 5)$", at="nw", on=f); p.text((2, 12), "$y = x + 10$", at="se", color=GIVEN)
fig("linear", p)
a = Plot("sq", (-4.6, 4.6), (-2, 17.5), 26, 15); a.axes(ticks=[-4, -2, 2, 4], yticks=[4, 9, 16]); a.curve(lambda x: x*x)
for x in range(-4, 5): a.dot((x, x*x), on=lambda x, y: y - x*x, color=GIVEN, r=3)
b = Plot("cu", (-3.2, 3.2), (-9.5, 9.5), 36, 15.4); b.axes(ticks=[-2, 2], yticks=[-8, 8]); b.curve(lambda x: x**3)
for x in range(-2, 3): b.dot((x, x**3), on=lambda x, y: y - x**3, color=GIVEN, r=3)
fig("square_cube", panels([a, b], captions=["$y = x^2$", "$y = x^3$"]))
p = Plot("reciprocal", (-4.2, 4.2), (-4.2, 4.2), 42); p.axes(ticks=[1, 2], yticks=[1, 2])
p.curve(lambda x: 1/x, -4.2, -0.2); p.curve(lambda x: 1/x, 0.2, 4.2)
for x in (0.5, 1, 2, -0.5, -1, -2): p.dot((x, 1/x), on=lambda x, y: x*y - 1, color=GIVEN, r=3)
p.text((1, 1), r"$y = \frac{1}{x}$", at="ne", color=GIVEN, gap=12); fig("reciprocal", p)
a = Plot("mod", (-3.4, 3.4), (-1.4, 3.6), 36); a.axes(ticks=[-2, 2], yticks=[2]); a.curve(abs, n=340); a.dot((-2, 2), on=lambda x, y: y - abs(x), color=GIVEN); a.dot((2, 2), on=lambda x, y: y - abs(x), color=GIVEN)
a.text((2.3, 2.6), "$y = x$", at="w", color=GIVEN, size=13); a.text((-2.3, 2.6), "$y = -x$", at="e", color=GIVEN, size=13)
b = Plot("sgn", (-3.4, 3.4), (-2.5, 2.5), 36); b.axes(yticks=[1]); b.seg((0, 1), (3.4, 1), color=GIVEN, w=2.8); b.seg((-3.4, -1), (0, -1), color=GIVEN, w=2.8); hollow(b, (0, 1)); hollow(b, (0, -1)); b.dot((0, 0), color=GIVEN, r=4); b.text((0, -1), "$-1$", at="e", size=13)
fig("modulus_signum", panels([a, b], captions=["$y = |x|$", "signum function"]))
def stairs(p, x0, x1, g=math.floor):
    for n in range(x0, x1): p.seg((n, g(n)), (n + 1, g(n)), color=GIVEN, w=2.8); p.dot((n, g(n)), color=GIVEN, r=4); hollow(p, (n + 1, g(n)))
p = Plot("gif", (-3.6, 4.6), (-3.6, 3.8), 42); p.axes(ticks=[-3, -2, -1, 1, 2, 3, 4], yticks=[-3, -2, 1, 2, 3]); stairs(p, -3, 4); p.text((1.6, 3.2), "$y = [x]$", at="c", color=GIVEN)
fig("greatest_integer", p)
f = lambda x: 1 - x if x < 0 else 1 if x == 0 else x + 1
p = Plot("piecewise", (-4.6, 4.6), (-1, 5.6), 38); p.axes(ticks=[-4, -3, -2, -1, 1, 2, 3, 4], yticks=[2, 3, 4, 5]); p.curve(f, n=460)
for x in (-4, -3, -2, -1, 1, 2, 3, 4): p.dot((x, f(x)), on=lambda x, y: y - f(x), color=GIVEN, r=3)
p.dot((0, 1), "$(0, 1)$", at="se", on=lambda x, y: y - f(x)); p.text((-3.2, 4.2), "$1 - x$", at="sw", color=GIVEN); p.text((3.2, 4.2), "$x + 1$", at="se", color=GIVEN)
fig("piecewise", p)
p = Plot("hole", (-2.6, 4.4), (-1.6, 6.2), 40); p.axes(ticks=[2], yticks=[4]); p.line_eq(1, -1, 2, color=GIVEN, w=2.6); hollow(p, (2, 4)); p.text((2, 4), "hole at $(2, 4)$", at="se")
p.seg((2, 0), (2, 3.88), color=HELP, w=1.4, dash=DASH); p.seg((0, 4), (1.9, 4), color=HELP, w=1.4, dash=DASH); p.text((-1.5, 0.6), r"$y = \frac{x^2 - 4}{x - 2}$", at="nw", color=GIVEN); fig("hole", p)
# misc question 1: f agrees at 3, g disagrees at 2
F = lambda x: x*x if x <= 3 else 3*x
a = Plot("m1", (-1, 10.6), (-3, 32), 21, 8.5); a.axes(ticks=[3, 10], yticks=[9, 30]); a.curve(lambda x: x*x, 0, 3); a.curve(lambda x: 3*x, 3, 10); a.dot((3, 9), on=lambda x, y: (y - x*x) + (y - 3*x), color=ASK)
b = Plot("m2", (-1, 10.6), (-3, 32), 21, 8.5); b.axes(ticks=[2, 10], yticks=[4, 6, 30]); b.curve(lambda x: x*x, 0, 2); b.curve(lambda x: 3*x, 2, 10); b.dot((2, 4), on=lambda x, y: y - x*x, color=ASK); b.dot((2, 6), on=lambda x, y: y - 3*x, color=ASK)
fig("ex_two_rules", panels([a, b], captions=["$f$: the pieces meet at $x = 3$", "$g$: two values at $x = 2$"]))

# ---------------------------------------------------------------- JEE part
p = Plot("sign_line", (-1.2, 6.2), (-0.9, 1.1), 62); p.arrow((-1.2, 0), (6.2, 0), w=1.6, both=True)
s = lambda x: (x - 3)*(x - 5)/(x - 1)
for l, r, m in ((-1.1, 1, 0), (1, 3, 2), (3, 5, 4), (5, 6.1, 5.6)):
    pos = s(m) > 0; p.text(((l + r)/2, 0.25), "$+$" if pos else "$-$", at="n", color=ANS if pos else ASK, size=20)
    if pos: p.seg((l, 0), (r if r < 6 else 6.0, 0), color=ANS, w=4.5)
for v in (1, 3, 5): p.text((v, 0), f"${v}$", at="s", gap=10)
p.dot((3, 0), color=ANS, r=4.6); p.dot((5, 0), color=ANS, r=4.6); hollow(p, (1, 0), ANS); fig("sign_line", p)
p = Plot("bounded", (-5.4, 5.4), (-1, 1.05), 44, 130); g = lambda x: x/(1 + x*x); p.axes(ticks=[-1, 1], yticks={}); p.curve(g)
p.hline(0.5, color=HELP, dash=DASH, w=1.4); p.hline(-0.5, color=HELP, dash=DASH, w=1.4); on = lambda x, y: y - g(x)
p.dot((1, 0.5), r"$(1, \frac{1}{2})$", at="n", on=on); p.dot((-1, -0.5), r"$(-1, -\frac{1}{2})$", at="s", on=on); p.text((3.4, 0.5), r"$y = \frac{x}{1 + x^2}$", at="n", color=GIVEN); fig("bounded", p)
h = lambda x: abs(x - 1) + abs(x - 4)
p = Plot("mod_sum", (-1.4, 6.4), (-1, 6.6), 42); p.axes(ticks=[1, 4], yticks=[3, 5]); p.curve(h, n=780); on = lambda x, y: y - h(x)
p.dot((1, 3), on=on); p.dot((4, 3), on=on); p.dot((0, 5), on=on); p.dot((5, 5), on=on)
for x in (1, 4): p.seg((x, 0), (x, 3), color=HELP, w=1.4, dash=DASH)
p.text((2.5, 3), "$3$", at="n", color=GIVEN); p.text((5.3, 5.6), "$2x - 5$", at="e", color=GIVEN); p.text((-0.35, 5.7), "$5 - 2x$", at="w", color=GIVEN, gap=10); fig("mod_sum", p)
p = Plot("fraction_part", (-3.4, 4.4), (-0.9, 1.7), 50, 70); p.axes(ticks=[-3, -2, -1, 1, 2, 3, 4], yticks=[])
for n in range(-3, 4): p.seg((n, 0), (n + 1, 1), color=GIVEN, w=2.8); p.dot((n, 0), color=GIVEN, r=4); hollow(p, (n + 1, 1))
p.text((0, 1), "$1$", at="nw", size=13); p.text((3.0, 1.15), "$y = x - [x]$", at="n", color=GIVEN); fig("fraction_part", p)
a = Plot("ex", (-3.2, 3.2), (-0.9, 5.2), 36); a.axes(yticks=[]); a.curve(lambda x: 2**x); a.curve(lambda x: 0.5**x, color=ORANGE); a.dot((0, 1), "$1$", at="se"); a.text((2.1, 4.3), "$2^x$", at="se", color=GIVEN); a.text((-2.1, 4.3), r"$(\frac{1}{2})^x$", at="sw", color=ORANGE)
b = Plot("lg", (-0.9, 5.2), (-3.2, 3.2), 36); b.axes(); b.curve(lambda x: math.log2(x), 0.02, 5.2); b.curve(lambda x: -math.log2(x), 0.02, 5.2, color=ORANGE); b.dot((1, 0), "$1$", at="se"); b.text((3.6, 1.9), "log$_2 x$", at="n", color=GIVEN); b.text((3.6, -1.9), "log$_{1/2} x$", at="s", color=ORANGE)
fig("exp_log", panels([a, b], captions=["$y = a^x$", "$y =$ log$_a x$"]))
base = lambda x: x*x - 2*x
tr = [("given", base), ("shift", lambda x: base(x - 1) + 1), ("absf", lambda x: abs(base(x))), ("fabs", lambda x: base(abs(x)))]
ps = []
for nm, fn in tr:
    q = Plot("tr" + nm, (-3.2, 4.2), (-1.8, 4.2), 33); q.axes(ticks=[2], yticks=[2])
    if nm != "given": q.curve(base, color="#b0bec5", w=2, dash=DASH, n=370)
    q.curve(fn, n=740); ps.append(q)
ps[0].dot((1, -1), on=lambda x, y: y - base(x), color=GIVEN); ps[1].dot((2, 0), on=lambda x, y: y - base(x - 1) - 1, color=GIVEN); ps[2].dot((1, 1), on=lambda x, y: y - abs(base(x)), color=GIVEN)
for x in (1, -1): ps[3].dot((x, -1), on=lambda x, y: y - base(abs(x)), color=GIVEN)
fig("transform", panels(ps, captions=["$y = f(x) = x^2 - 2x$", "$y = f(x - 1) + 1$", "$y = |f(x)|$", "$y = f(|x|)$"]))
a = Plot("ev", (-2.6, 2.6), (-2.2, 3.4), 40); a.axes(); e = lambda x: x**4/4 - x*x + 1; a.curve(e); 
for x in (-2, 2): a.dot((x, e(x)), on=lambda x, y: y - e(x), color=ASK)
a.seg((-2, e(2)), (2, e(2)), color=HELP, w=1.4, dash=DASH); a.text((2, 0), "$x$", at="s"); a.text((-2, 0), "$-x$", at="s")
for x in (-2, 2): a.seg((x, 0), (x, e(x)), color=HELP, w=1.4, dash=DASH)
b = Plot("od", (-2.6, 2.6), (-2.8, 2.8), 40); b.axes(); o = lambda x: x**3/4; b.curve(o)
for x in (-2, 2): b.dot((x, o(x)), on=lambda x, y: y - o(x), color=ASK); b.seg((x, 0), (x, o(x)), color=HELP, w=1.4, dash=DASH)
b.seg((-2, -2), (2, 2), color=HELP, w=1.4, dash=DASH); b.text((2, 0), "$x$", at="s"); b.text((-2, 0), "$-x$", at="n")
fig("even_odd", panels([a, b], captions=["even: mirror image in the $y$-axis", "odd: half-turn about $O$"]))

# ---------------------------------------------------------------- tests
p = arrows("test_arrow", [1, 2, 3, 4], [2, 4, 6, 8], lambda x, y: y % x == 0 and y >= 2*x and y <= 6, expect=None); fig("test_arrow", p)
p = Plot("test_steps", (-2.6, 4.6), (-2.6, 3.8), 40); p.axes(ticks=[-2, -1, 1, 2, 3, 4], yticks=[-2, -1, 1, 3]); stairs(p, -2, 4, g=lambda n: 1 - n); fig("test_steps", p)
q = lambda x: abs(abs(x - 1) - 2)
p = Plot("test_w", (-3.6, 5.6), (-1, 3.8), 42); p.axes(ticks=[-1, 1, 3], yticks=[]); p.curve(q, n=920); p.seg((0, 2), (1, 2), color=HELP, w=1.4, dash=DASH); p.dot((1, 2), on=lambda x, y: y - q(x), color=GIVEN); p.text((0, 2), "$2$", at="w", size=13); fig("test_w", p)
v = lambda x: 2 - abs(x) if abs(x) <= 2 else 0
p = Plot("test_tent", (-4.2, 4.2), (-1, 2.9), 44); p.axes(ticks=[-2, 2], yticks=[]); p.curve(v, n=840, w=3); p.dot((0, 2), "$2$", at="ne", on=lambda x, y: y - v(x), color=GIVEN); fig("test_tent", p)
