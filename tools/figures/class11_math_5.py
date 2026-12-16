"""Figures for class 11 Maths Ch 5, Linear Inequalities -> assets/img/class11/math/5/*.svg

Every shaded set carries its own inequality as a Python function. lines() and region() try a grid of points: what is shaded must
satisfy it and what is not shaded must fail it. Filled dot = the end is in the set, hollow dot = it is not.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/5")
INF = math.inf


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def hollow(p, at, color=ANS):
    a, b = p.T(at); p.top.append(f'<circle cx="{a}" cy="{b}" r="4.4" fill="#ffffff" stroke="{color}" stroke-width="2"/>')


def lines(name, lo, hi, rows, unit=40, row=58, colors=None):
    """rows: (caption or None, [(a, b, a_in, b_in), ...], test, marks). One number line per row, top row first; marks: number -> label."""
    n = len(rows); p = Plot(name, (lo, hi), (-(n - 1) - 0.4, 0.45), unit, row)
    for k, (cap, sets, test, marks) in enumerate(rows):
        y = -k; col = (colors or [ANS]*n)[k]; p.arrow((lo, y), (hi, y), w=1.5, both=True)
        marks = marks if isinstance(marks, dict) else {v: f"${v}$" for v in marks}
        for v, s in marks.items():
            a, b = p.T((v, y)); p.items.append(f'<line x1="{a}" y1="{b-5}" x2="{a}" y2="{b+5}" stroke="{INK}" stroke-width="1.3"/>'); p.text((v, y), s, at="s", gap=9, size=14)
        for a, b, ia, ib in sets:
            p.seg((max(a, lo + 0.25), y), (min(b, hi - 0.25), y), color=col, w=5)
            for v, inc in ((a, ia), (b, ib)):
                if math.isinf(v): continue
                assert test(v) == inc, f"{name}: end {v}"
                if inc: p.dot((v, y), color=col, r=5)
                else: hollow(p, (v, y), col)
        for i in range(int(lo*60), int(hi*60) + 1):                       # grid of sixtieths, ends skipped (done above)
            x = i/60
            if any(abs(x - v) < 1e-9 for s in sets for v in s[:2]): continue
            assert test(x) == any(a < x < b for a, b, _, _ in sets), f"{name}: row {k} at {x}"
        if cap: p.text((lo, y), cap, at="w", gap=12, color=INK)
    fig(name, p); return p


def area(p, pts, test, fill=FILL_BLUE, step=0.13):
    """Shade the convex polygon pts (counter-clockwise) and check it against test(x, y) all over the window."""
    p.region(pts, fill=fill)
    inside = lambda x, y: min((b[0]-a[0])*(y-a[1]) - (b[1]-a[1])*(x-a[0]) for a, b in zip(pts, pts[1:] + pts[:1]))
    x = p.xlim[0] + 0.013
    while x < p.xlim[1]:
        y = p.ylim[0] + 0.017
        while y < p.ylim[1]:
            s = inside(x, y)
            if abs(s) > 1e-6: assert (s > 0) == bool(test(x, y)), f"{p.name}: shading wrong at {x:.2f}, {y:.2f}"
            y += step
        x += step


# ---------------------------------------------------------------- 5.2 to 5.5
p = Plot("mirror", (-6.5, 6.5), (-1.3, 3.1), 38); p.arrow((-6.5, 0), (6.5, 0), w=1.5, both=True)
for v in range(-6, 7):
    a, b = p.T((v, 0)); p.items.append(f'<line x1="{a}" y1="{b-4}" x2="{a}" y2="{b+4}" stroke="{INK}" stroke-width="1.2"/>')
    if v not in (2, 5, -2, -5): p.text((v, 0), f"${v}$", at="s", size=13, gap=9)
p.seg((0, -0.15), (0, 2.9), color=HELP, dash=DASH, w=1.6); p.text((0, 2.9), "mirror", at="n", color="#455a64")
for v, c in ((2, GIVEN), (5, ASK)):
    p.param(lambda t: v*math.cos(t), lambda t: v*0.5*math.sin(t), 0.06, math.pi - 0.06, color=c, w=1.6, dash="4 4")
    for u in (v, -v): p.dot((u, 0), color=c, r=5); p.text((u, 0), f"${u}$", at="s", color=c, size=16, gap=9)
fig("mirror", p)
lines("graph_two", -3, 6, [("$x < 3$", [(-INF, 3, 0, 0)], lambda x: 7*x + 3 < 5*x + 9 - 1e-12, [0, 3]), (r"$x \ge 1$", [(1, INF, 1, 0)], lambda x: (3*x - 4)/2 >= (x + 1)/4 - 1 - 1e-12, [0, 1])])
lines("system", -1, 9, [("$x < 6$", [(-INF, 6, 0, 0)], lambda x: 3*x - 7 < 5 + x, [0, 2, 6]), (r"$x \ge 2$", [(2, INF, 1, 0)], lambda x: 11 - 5*x <= 1, [0, 2, 6]),
      ("both", [(2, 6, 1, 0)], lambda x: 3*x - 7 < 5 + x and 11 - 5*x <= 1, [0, 2, 6])], colors=[GIVEN, ORANGE, ANS])
# mixture: strength after adding x litres is (30x + 7200)/(x + 600)
mix = lambda x: (30*x + 7200)/(x + 600)
assert mix(0) == 12 and mix(120) == 15 and mix(300) == 18
p = Plot("mixture", (10.6, 31.4), (-1.2, 2.1), 22, 40); p.region([(15, -0.28), (18, -0.28), (18, 0.28), (15, 0.28)], fill=FILL_GREEN, opacity=1); p.seg((12, 0), (30, 0), w=2.4)
for v in (12, 15, 18, 30):
    a, b = p.T((v, 0)); p.items.append(f'<line x1="{a}" y1="{b-9}" x2="{a}" y2="{b+9}" stroke="{INK}" stroke-width="1.6"/>'); p.text((v, 0), f"{v}%", at="s", gap=13)
p.text((12, 0.25), "start", at="n", color=GIVEN, gap=12); p.text((30, 0.25), "added liquid", at="n", color=ORANGE, gap=12); p.text((16.5, 0.28), "allowed", at="n", color=ANS, gap=10)
p.arrow((12, -0.95), (25.5, -0.95), color=GIVEN, w=1.8); p.text((25.7, -0.95), "as more is added", at="s", color=GIVEN, gap=3); fig("mixture", p)

# ---------------------------------------------------------------- JEE part
reg = lambda x, y: 1 <= x + y <= 5 and -1 <= x - y <= 1
p = Plot("linked", (-0.8, 4.6), (-0.8, 4.4), 62); p.axes(ticks=[1, 2, 3], yticks=[1, 2, 3])
area(p, [(1, 0), (3, 2), (2, 3), (0, 1)], reg)
for a, b in (((1, 0), (3, 2)), ((3, 2), (2, 3)), ((2, 3), (0, 1)), ((0, 1), (1, 0))): p.seg(a, b, color=GIVEN, w=2.4)
for a, b in (((3, 0), (3, 3)), ((3, 3), (0, 3))): p.seg(a, b, color=HELP, dash=DASH, w=1.8)
p.dot((3, 3), "$(3, 3)$", at="ne", color=ASK); p.dot((3, 2), "$(3, 2)$", at="e", color=GIVEN); p.dot((0, 1), color=GIVEN); p.dot((2, 3), "$(2, 3)$", at="n", color=GIVEN); p.dot((1, 0), color=GIVEN); fig("linked", p)

f, g = (lambda x: abs(2*x - 5)), (lambda x: x + 1)
p = Plot("mod_line", (-1.6, 7.6), (-1.1, 8.6), 40); p.axes(ticks={4/3: r"$\frac{4}{3}$", 2.5: r"$\frac{5}{2}$", 6: "$6$"}, yticks=[1, 5]); p.between(g, f, 4/3, 6, n=420)
p.curve(f, n=920); p.curve(g, color=ORANGE); p.seg((4/3, 0), (4/3, 7/3), color=HELP, dash=DASH, w=1.4); p.seg((6, 0), (6, 7), color=HELP, dash=DASH, w=1.4); p.dot((4/3, 7/3), on=lambda x, y: abs(y - f(x)) + abs(y - g(x)), color=ASK)
p.dot((6, 7), on=lambda x, y: abs(y - f(x)) + abs(y - g(x)), color=ASK); p.text((0.15, 7.5), "$y = |2x - 5|$", at="e", color=GIVEN); p.text((3.6, 4.4), "$y = x + 1$", at="nw", color=ORANGE)
for i in range(-150, 750): x = i/100 + 0.003; assert (f(x) < g(x)) == (4/3 < x < 6)
fig("mod_line", p)

S = lambda x: (x - 1)**2*(x + 3)/((x - 4)*(x*x + x + 1))
p = Plot("sign_even", (-5.2, 6.4), (-0.9, 1.1), 42, 60); p.arrow((-5.2, 0), (6.4, 0), w=1.6, both=True)
for l, r in ((-5, -3), (-3, 1), (1, 4), (4, 6.2)):
    pos = S((l + r)/2) > 0; assert all((S(l + (r - l)*k/9) > 0) == pos for k in range(1, 9)); p.text(((l + r)/2, 0.12), "$+$" if pos else "$-$", at="n", color=ANS if pos else ASK, size=20)
p.seg((-3, 0), (4, 0), color=ANS, w=5); p.dot((-3, 0), color=ANS, r=5); p.dot((1, 0), color=ANS, r=5); hollow(p, (4, 0))
for v in (-3, 1, 4): p.text((v, 0), f"${v}$", at="s", gap=10)
fig("sign_even", p)

f, g = (lambda x: math.sqrt(5 - x)), (lambda x: x + 1)
p = Plot("root_line", (-5.6, 6.4), (-3.2, 4.4), 38); p.axes(ticks=[-1, 1, 5], yticks=[2]); p.between(lambda x: max(f(x), 0), lambda x: max(g(x), -3.2), -5.6, 1); p.curve(f, -5.6, 5); p.curve(g, color=ORANGE)
p.dot((1, 2), on=lambda x, y: abs(y - f(x)) + abs(y - g(x)), color=ASK); p.text((-3.2, 3), r"$y = \sqrt{5 - x}$", at="n", color=GIVEN, gap=10); p.text((2.6, 3.6), "$y = x + 1$", at="se", color=ORANGE)
for i in range(-560, 500): x = i/100 + 0.003; assert (f(x) > g(x)) == (x < 1)
fig("root_line", p)

a = Plot("hp1", (-1.6, 5.4), (-1.6, 7), 38); a.axes(ticks=[4], yticks=[6]); t = lambda x, y: 3*x + 2*y < 12
area(a, [(-1.6, -1.6), (15.2/3, -1.6), (-2/3, 7), (-1.6, 7)], t); a.seg((15.2/3, -1.6), (-2/3, 7), color=GIVEN, w=2.4, dash=DASH); a.dot((4, 0), color=GIVEN, on=lambda x, y: 3*x + 2*y - 12); a.dot((0, 6), color=GIVEN, on=lambda x, y: 3*x + 2*y - 12)
a.dot((0, 0), color=ASK)
b = Plot("hp2", (-1, 7.4), (-1.6, 7), 38); b.axes(ticks=[5], yticks=[4]); t = lambda x, y: x + 2*y <= 8 and 2*x + y <= 10 and x >= 0 and y >= 0
area(b, [(0, 0), (5, 0), (4, 2), (0, 4)], t, fill=FILL_GREEN); b.line_eq(1, 2, -8, color=GIVEN, w=2); b.line_eq(2, 1, -10, color=ORANGE, w=2)
b.dot((4, 2), "$(4, 2)$", at="ne", on=lambda x, y: abs(x + 2*y - 8) + abs(2*x + y - 10)); b.dot((5, 0)); b.dot((0, 4)); b.dot((0, 0))
fig("half_planes", panels([a, b], captions=["$3x + 2y < 12$", r"$x + 2y \le 8, \quad 2x + y \le 10$"]))

p = Plot("find_region", (-1.2, 9.4), (-1.2, 7), 40); p.axes(ticks=[2, 6], yticks=[2, 6]); t = lambda x, y: x + y >= 2 and x + 2*y <= 12 and 0 <= x <= 6 and y >= 0
area(p, [(2, 0), (6, 0), (6, 3), (0, 6), (0, 2)], t); p.line_eq(1, 1, -2, color=GIVEN); p.line_eq(1, 2, -12, color=GIVEN); p.vline(6, color=GIVEN); p.dot((6, 3), "$(6, 3)$", at="ne"); p.dot((0, 6)); p.dot((2, 0)); p.dot((0, 2)); fig("find_region", p)

# ---------------------------------------------------------------- exercise answers
ge = lambda a, b: a >= b - 1e-12
lines("ex_lines_a", -4, 5, [("17", [(-INF, 3, 0, 0)], lambda x: 3*x - 2 < 2*x + 1 - 1e-12, [0, 3]), ("18", [(-1, INF, 1, 0)], lambda x: ge(5*x - 3, 3*x - 5), [-1, 0]),
      ("19", [(-1, INF, 0, 0)], lambda x: 3*(1 - x) < 2*(x + 4) - 1e-12, [-1, 0]), ("20", [(-2/7, INF, 1, 0)], lambda x: ge(x/2, (5*x - 2)/3 - (7*x - 3)/5), {-2/7: r"$-\frac{2}{7}$", 1: "$1$"})], row=66)
lines("ex_lines_b", -9, 13, [("7", [(-5, 5, 0, 0)], lambda x: 5*x + 1 > -24 and 5*x - 1 < 24, [-5, 0, 5]), ("8", [(-1, 7, 0, 0)], lambda x: 2*(x - 1) < x + 5 and 3*(x + 2) > 2 - x, [-1, 0, 7]),
      ("9", [(5, INF, 0, 0)], lambda x: 3*x - 7 > 2*(x - 6) and 6 - x > 11 - 2*x, [-5, 0, 5]), ("10", [(-7, 11, 1, 1)], lambda x: 5*(2*x - 7) - 3*(2*x + 3) <= 0 and 2*x + 19 <= 6*x + 47, [-7, 0, 11])], unit=20)

# ---------------------------------------------------------------- tests
lines("test_line", -5, 6, [(None, [(-2, 3, 1, 0)], lambda x: -5 <= 2*x - 1 < 5, [-2, 0, 3])])
p = Plot("test_half", (-4.4, 3.4), (-2.4, 4.4), 42); p.axes(ticks=[-3], yticks=[2]); L = lambda x, y: 2*x - 3*y + 6
area(p, [(-4.4, -2.4), (3.4, -2.4), (3.4, (2*3.4 + 6)/3), (-4.4, (2*-4.4 + 6)/3)], lambda x, y: L(x, y) > 0); p.seg((-4.4, (2*-4.4 + 6)/3), (3.4, (2*3.4 + 6)/3), color=GIVEN, w=2.4, dash=DASH); p.dot((-3, 0), color=GIVEN, on=L); p.dot((0, 2), color=GIVEN, on=L); fig("test_half", p)
p = Plot("test_tri", (-1.2, 7.4), (-1.2, 7.2), 42); p.axes(yticks=[6]); area(p, [(0, 0), (4, 4), (0, 6)], lambda x, y: x >= 0 and y >= x and x + 2*y <= 12); p.line_eq(1, -1, 0, color=GIVEN); p.line_eq(1, 2, -12, color=ORANGE)
p.text((6, 6), "$y = x$", at="se", color=GIVEN); p.text((5.4, 3.3), "$x + 2y = 12$", at="ne", color=ORANGE); fig("test_tri", p)
R = lambda x, y: abs(x) + abs(y) <= 5 and abs(x - y) <= 2
p = Plot("test_rect", (-5.8, 5.8), (-5.8, 5.8), 34); p.axes(ticks=[-5, 5], yticks=[-5, 5]); C = [(-3.5, -1.5), (-1.5, -3.5), (3.5, 1.5), (1.5, 3.5)]; area(p, C, R)
for a, b in zip(C, C[1:] + C[:1]): p.seg(a, b, color=GIVEN, w=2.4)
D = [(5, 0), (0, 5), (-5, 0), (0, -5)]
for a, b in zip(D, D[1:] + D[:1]): p.seg(a, b, color=HELP, dash=DASH, w=1.6)
fig("test_rect", p)
p = Plot("test_ratio", (-1.2, 5.8), (-1.1, 5.9), 44); p.axes(ticks=[4], yticks=[1, 5]); area(p, [(0, 1), (4, 1), (0, 5)], lambda x, y: x >= 0 and y >= 1 and x + y <= 5)      # test 4, question 9
for a, b in (((0, 1), (4, 1)), ((4, 1), (0, 5)), ((0, 5), (0, 1))): p.seg(a, b, color=GIVEN, w=2.4)
p.seg((4, 0), (4, 1), color=HELP, dash=DASH, w=1.4); p.text((2.2, 3), "$x + y = 5$", at="ne", color=GIVEN); p.text((5.2, 1), "$y = 1$", at="n", color=GIVEN); p.seg((4, 1), (5.6, 1), color=GIVEN, w=1.2); fig("test_ratio", p)
fig("test_fg", p)      # old file name, used nowhere: delete this line together with test_fg.svg
