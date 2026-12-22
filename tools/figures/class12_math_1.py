"""Figures for class 12 Maths Ch 1, Relations and Functions -> assets/img/class12/math/1/*.svg

Arrows are drawn from the pairs or the rule itself, and the property in each caption is tested on those pairs.
Every marked point of a graph is asserted to lie on it. Filled dot = on the graph, hollow dot = not on it.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/1")


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def hollow(p, at, color=GIVEN):
    a, b = p.T(at); p.top.append(f'<circle cx="{a}" cy="{b}" r="4" fill="#ffffff" stroke="{color}" stroke-width="2"/>')
def oval(p, x, rx, ry):
    p.back.append('<path d="M' + " L".join(f"{a},{b}" for a, b in (p.T((x + rx*math.cos(k*math.pi/40), ry*math.sin(k*math.pi/40))) for k in range(80))) + f' Z" fill="{FILL_BLUE}" fill-opacity="0.55" stroke="{INK}" stroke-width="1.6"/>')


# ---------------------------------------------------------------- the three tests on a set of pairs
def refl(R, A): return all((a, a) in R for a in A)
def symm(R): return all((b, a) in R for a, b in R)
def trans(R): return all((a, d) in R for a, b in R for c, d in R if b == c)


def digraph(name, pos, R, xlim, ylim, hot=(), loops=None):
    """Dots at pos (name -> point), an arrow for each pair of R. Loops point away from the middle. Pairs in hot are red."""
    p = Plot(name, xlim, ylim, 58); r = 0.24; cx = sum(x for x, _ in pos.values())/len(pos); cy = sum(y for _, y in pos.values())/len(pos)
    for a, b in sorted(R):
        col = ASK if (a, b) in hot else GIVEN; P, Q = pos[a], pos[b]
        if a == b:
            t = (loops or {}).get(a, math.atan2(P[1] - cy, P[0] - cx)); c = (P[0] + 0.42*math.cos(t), P[1] + 0.42*math.sin(t)); q = 0.27
            s = [(c[0] + q*math.cos(t + math.pi + u), c[1] + q*math.sin(t + math.pi + u)) for u in [0.75 + k*(2*math.pi - 1.5)/40 for k in range(41)]]
            for u, v in zip(s[:-2], s[1:-1]): p.seg(u, v, color=col, w=1.8)
            p.arrow(s[-3], s[-1], color=col, w=1.8); continue
        d = dist(P, Q); u = ((Q[0] - P[0])/d, (Q[1] - P[1])/d); off = 0.075 if (b, a) in R else 0; n = (-u[1]*off, u[0]*off)
        p.arrow((P[0] + u[0]*r + n[0], P[1] + u[1]*r + n[1]), (Q[0] - u[0]*r + n[0], Q[1] - u[1]*r + n[1]), color=col, w=1.8)
    for k, P in pos.items():
        a, b = p.T(P); p.back.append(f'<circle cx="{a}" cy="{b}" r="{r*58:.1f}" fill="{FILL_BLUE}" stroke="{INK}" stroke-width="1.6"/>'); p.text(P, f"${k}$")
    return p


tri = {1: (-0.95, 0), 2: (0, 1.45), 3: (0.95, 0)}
R1, R2, R3 = {(1, 1), (2, 2), (3, 3)}, {(1, 2), (2, 1), (2, 3), (3, 2)}, {(1, 2), (2, 3), (1, 3)}
assert refl(R1, tri) and symm(R2) and not trans(R2) and trans(R3) and not symm(R3)
box = dict(xlim=(-1.85, 1.85), ylim=(-0.95, 2.4))
fig("three_tests", panels([digraph("tt", tri, R1, **box), digraph("tt", tri, R2, **box), digraph("tt", tri, R3, hot=[(1, 3)], **box)], cols=3, captions=["reflexive: loops", "symmetric: both ways", "transitive: the short cut"]))

p = Plot("perpendicular", (-0.6, 5.6), (-1.5, 1.6), 44)
p.seg((-0.4, 0), (5.2, 0), color=GIVEN, w=2.6)
for x, n in ((1, "$L_1$"), (3.8, "$L_3$")): p.seg((x, -1.3), (x, 1.3), w=2.6); p.perp((x, 1.3), (x, 0), (5.2, 0)); p.text((x, 1.3), n, at="e")
p.text((5.2, 0), "$L_2$", at="n", color=GIVEN); fig("perpendicular", p)

# ---------------------------------------------------------------- classes mod 3, partitions of {1, 2, 3}
p = Plot("classes", (0, 7.6), (0, 3.75), 58)
for r, col, fill in ((0, GIVEN, FILL_BLUE), (1, ANS, FILL_GREEN), (2, ORANGE, FILL_ORANGE)):
    row = [v for v in range(-6, 9) if v % 3 == r]; assert len(row) == 5; y = 3.15 - 1.2*r
    p.region([(1.5, y - 0.48), (7.4, y - 0.48), (7.4, y + 0.48), (1.5, y + 0.48)], fill=fill, opacity=1)
    q = [(1.5, y - 0.48), (7.4, y - 0.48), (7.4, y + 0.48), (1.5, y + 0.48)]
    for a, b in zip(q, q[1:] + q[:1]): p.seg(a, b, color=col, w=1.8)
    p.text((0.75, y), f"$[{r}]$", color=col, bold=True)
    for k, v in enumerate(["…"] + [f"${v}$" for v in row] + ["…"]): p.text((1.95 + 0.83*k, y), v)
fig("classes", p)

def cuts(S):
    if not S: yield []; return
    for P in cuts(S[1:]):
        yield [[S[0]]] + P
        for i in range(len(P)): yield P[:i] + [[S[0]] + P[i]] + P[i + 1:]
all5 = sorted((sorted(sorted(b) for b in P) for P in cuts([1, 2, 3])), key=lambda P: (len(P), sorted(-len(b) for b in P), P)); assert len(all5) == 5
def part(P):
    p = Plot("part", (-1.35, 1.35), (-1.0, 1.55), 48); pos = {1: (-0.62, -0.3), 2: (0, 0.8), 3: (0.62, -0.3)}
    for b in P:
        pts = [(pos[k][0] + 0.36*math.cos(t*math.pi/24), pos[k][1] + 0.36*math.sin(t*math.pi/24)) for k in b for t in range(48)]; h = hull(pts)
        p.region(h, fill=FILL_GREEN, opacity=1)
        for u, v in zip(h, h[1:] + h[:1]): p.seg(u, v, color=ANS, w=1.7)
    for k, P_ in pos.items(): p.text(P_, f"${k}$")
    return p
def hull(pts):
    pts = sorted(set(pts)); cr = lambda o, a, b: (a[0] - o[0])*(b[1] - o[1]) - (a[1] - o[1])*(b[0] - o[0])
    def half(q):
        h = []
        for x in q:
            while len(h) > 1 and cr(h[-2], h[-1], x) <= 0: h.pop()
            h.append(x)
        return h[:-1]
    return half(pts) + half(pts[::-1])
fig("partitions", panels([part(P) for P in all5], cols=5))

# ---------------------------------------------------------------- arrow diagrams
def sets(name, cols, maps, unit=36, gap=3.1, names=(), rx=0.72, miss=()):
    """cols: lists of elements, left to right. maps[i] is a dict from column i to column i+1. names: labels over the columns, fnames over the gaps."""
    h = max(map(len, cols)); p = Plot(name, (-0.95, gap*(len(cols) - 1) + 0.95), (-h/2 - 0.45, h/2 + 0.45), unit)
    y = [{v: (len(C) - 1)/2 - i for i, v in enumerate(C)} for C in cols]; lab = lambda v: v if v == "⋮" else f"${v}$"
    for i, C in enumerate(cols):
        oval(p, gap*i, rx, len(C)/2 + 0.32); p.text((gap*i, len(C)/2 + 0.32), names[0][i], at="n", color=GIVEN)
        for v in C: p.text((gap*i, y[i][v]), lab(v), color=ASK if (i, v) in miss else INK)
    for i, m in enumerate(maps):
        for a, b in m.items(): p.arrow((gap*i + 0.3, y[i][a]), (gap*(i + 1) - 0.36, y[i + 1][b]), color=GIVEN if i == 0 else ANS, w=1.7)
        if len(names) > 1: p.text((gap*(i + 0.5), h/2 + 0.32), names[1][i], at="n", color=GIVEN if i == 0 else ANS)
    return p
def one_one(m): return len(set(m.values())) == len(m)
def onto(m, Y): return set(m.values()) == set(Y)
X = [1, 2, 3, 4]; F = [({1: "a", 2: "b", 3: "c", 4: "d"}, "abcdef", (True, False)), ({1: "b", 2: "b", 3: "c", 4: "d"}, "abcde", (False, False)), ({1: "a", 2: "a", 3: "b", 4: "c"}, "abc", (False, True)), ({1: "b", 2: "a", 3: "d", 4: "c"}, "abcd", (True, True))]
ps = []
for m, Y, want in F:
    assert (one_one(m), onto(m, Y)) == want; ps.append(sets("four", [X, list(Y)], [m], unit=32, names=(["$X$", "$Y$"],), miss=[(1, y) for y in Y if y not in m.values()]))
fig("four_types", panels(ps, captions=["(a) one-one, into", "(b) many-one, into", "(c) many-one, onto", "(d) one-one and onto"]))
sw = lambda n: n + 1 if n % 2 else n - 1; assert all(sw(sw(n)) == n and sw(n) > 0 for n in range(1, 99))
fig("swap", sets("swap", [[1, 2, 3, 4, 5, 6, "⋮"]]*2, [{n: sw(n) for n in range(1, 7)}], names=(["$ℕ$", "$ℕ$"], ["$f$"])))
f, g = {2: 3, 3: 4, 4: 5, 5: 5}, {3: 7, 4: 7, 5: 11, 9: 11}; assert {x: g[f[x]] for x in f} == {2: 7, 3: 7, 4: 11, 5: 11}
fig("compose", sets("compose", [[2, 3, 4, 5], [3, 4, 5, 9], [7, 11, 15]], [f, g], names=(["$A$", "$B$", "$C$"], ["$f$", "$g$"])))
fig("one_side", sets("one_side", [[1], [1, 2], [1]], [{1: 1}, {1: 1, 2: 1}], names=(["$A$", "$B$", "$C$"], ["$f$", "$g$"]), miss=[(1, 2)]))

# ---------------------------------------------------------------- the grid of pairs
p = Plot("grid", (-0.7, 4.1), (-0.1, 4.7), 56)
for a in range(1, 5):
    for b in range(1, 5):
        x, y = b - 1, 4 - a; fill = FILL_GREEN if a == b else FILL_BLUE if b > a else FILL_ORANGE; q = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
        p.region(q, fill=fill, opacity=1)
        for u, v in zip(q, q[1:] + q[:1]): p.seg(u, v, w=1.2)
        p.text((x + 0.5, y + 0.5), f"$({a}, {b})$", size=14)
for k in range(1, 5): p.text((-0.3, 4.5 - k), f"${k}$", color=HELP); p.text((k - 0.5, 4.25), f"${k}$", color=HELP)
c = lambda a, b: (b - 0.5, 4.5 - a); A, B = c(1, 3), c(3, 1); m = ((A[0] + B[0])/2, (A[1] + B[1])/2); assert m == c(2, 2)
t = lambda P: (P[0] + (m[0] - P[0])*0.24, P[1] + (m[1] - P[1])*0.24); s = lambda P: (P[0] + (m[0] - P[0])*0.78, P[1] + (m[1] - P[1])*0.78)
for P in (A, B): p.arrow(s(P), t(P), color=ASK, w=2)
fig("grid", p)

# ---------------------------------------------------------------- graphs
a = Plot("hl", (-2.8, 2.8), (-2.8, 4.4), 36); a.axes(); a.curve(lambda x: x*x); on = lambda x, y: y - x*x
a.hline(1, color=ASK, dash=DASH, w=1.8); a.hline(-2, color=ASK, dash=DASH, w=1.8)
for x in (-1, 1): a.dot((x, 1), on=on, color=ASK)
a.text((2.35, 1), "$y = 1$", at="n", color=ASK, size=13); a.text((2.2, -2), "$y = -2$", at="n", color=ASK, size=13)
b = Plot("hl2", (-2.8, 2.8), (-3.6, 3.6), 36); b.axes(); b.curve(lambda x: x**3)
for y in (-2.5, 1, 2.6): b.hline(y, color=ASK, dash=DASH, w=1.8); b.dot((math.copysign(abs(y)**(1/3), y), y), on=lambda x, y: y - x**3, color=ASK)
fig("horizontal_line", panels([a, b], captions=["$y = x^2$: two crossings or none", "$y = x^3$: always exactly one"]))

def mirror(p, k): p.line_eq(1, -1, 0, color=HELP, dash=DASH, w=1.6)
a = Plot("m1", (-0.8, 4.7), (-0.8, 4.7), 44); a.axes(ticks=[2, 4], yticks=[2, 4]); mirror(a, 0); a.curve(lambda x: x*x, 0, 2.3); a.curve(math.sqrt, 0, 4.7, color=ANS)
a.dot((2, 4), "$(2, 4)$", at="w", on=lambda x, y: y - x*x, color=GIVEN); a.dot((4, 2), "$(4, 2)$", at="s", on=lambda x, y: x - y*y, color=ANS); a.seg((2, 4), (4, 2), color=HELP, w=1.2, dash=DASH)
a.text((3.9, 3.9), "$y = x$", at="se", color=HELP, size=13); a.text((1.35, 1.9), "$x^2$", at="w", color=GIVEN); a.text((2.6, 1.6), r"$\sqrt{x}$", at="se", color=ANS)
b = Plot("m2", (-2.6, 4), (-2.6, 4), 37); b.axes(); mirror(b, 0); b.curve(lambda x: 2**x); b.curve(math.log2, 0.02, 4, color=ANS)
b.dot((0, 1), "$1$", at="nw", on=lambda x, y: y - 2**x, color=GIVEN); b.dot((1, 0), "$1$", at="se", on=lambda x, y: 2**y - x, color=ANS); b.seg((0, 1), (1, 0), color=HELP, w=1.2, dash=DASH)
b.text((1.4, 3.2), "$2^x$", at="w", color=GIVEN); b.text((3.2, 1.4), "log$_2 x$", at="s", color=ANS)
fig("mirror", panels([a, b], captions=[r"$x^2$ for $x ≥ 0$, and $\sqrt{x}$", "$2^x$ and log$_2 x$"]))

q = lambda x: x*x - 4*x + 7; on = lambda x, y: y - q(x)
p = Plot("repair", (-0.9, 5), (-0.9, 9), 48, 32); p.axes(ticks=[2], yticks=[3]); p.curve(q, -0.4, 2, color=HELP, w=2, dash=DASH); p.curve(q, 2, 4.4, w=3.2)
p.dot((2, 3), "$(2, 3)$", at="s", on=on); p.dot((1, 4), on=on, color=HELP); p.dot((3, 4), on=on, color=HELP); p.seg((1, 4), (3, 4), color=ASK, w=1.6, dash=DASH); p.text((2, 4), "equal outputs", at="n", color=ASK, size=13)
p.text((3.9, 6.61), "one-one", at="w", color=GIVEN, gap=10); fig("repair", p)

s = (math.sqrt(5) - 1)/2
p = Plot("meet", (-0.2, 1.25), (-0.2, 1.25), 210); p.axes(ticks=[], yticks=[]); mirror(p, 0); p.curve(lambda x: 1 - x*x, 0, 1); p.curve(lambda x: math.sqrt(1 - x), 0, 1, color=ANS, n=900)
for P, l, at in (((0, 1), "$(0, 1)$", "ne"), ((1, 0), "$(1, 0)$", "ne"), ((s, s), None, "e")):
    p.dot(P, l, at=at, on=lambda x, y: y - 1 + x*x, color=ASK); p.dot(P, on=lambda x, y: x - 1 + y*y, color=ASK)
p.text((0.33, 0.9), "$1 - x^2$", at="ne", color=GIVEN); p.text((0.25, 0.86), r"$\sqrt{1 - x}$", at="sw", color=ANS, gap=2); p.text((1.12, 1.12), "$y = x$", at="se", color=HELP)
fig("meet", p)

p = Plot("circles", (-3, 3.4), (-3, 3), 34); P, Q = (1.2, 1.6), (-2, 0); assert abs(math.hypot(*P) - math.hypot(*Q)) < 1e-9
for r in (1, 2, 2.8): p.conic(A=1, C=1, F=-r*r, color=GIVEN if r == 2 else HELP, w=2.6 if r == 2 else 1.6)
p.seg((0, 0), P, color=HELP, w=1.4, dash=DASH); p.seg((0, 0), Q, color=HELP, w=1.4, dash=DASH); p.dot((0, 0), "$O$", at="s"); p.dot(P, "$P$", at="ne", color=ASK, on=lambda x, y: x*x + y*y - 4); p.dot(Q, "$Q$", at="nw", color=ASK, on=lambda x, y: x*x + y*y - 4)
fig("circles", p)

h = lambda x: (x - 2)/(x - 3); on = lambda x, y: y*(x - 3) - (x - 2)
p = Plot("hyperbola", (-1.6, 7.6), (-3.4, 5.4), 38); p.axes(ticks=[2], yticks=[]); p.vline(3, color=HELP, dash=DASH, w=1.6); p.hline(1, color=HELP, dash=DASH, w=1.6); p.curve(h, -1.6, 2.8); p.curve(h, 3.2, 7.6)
p.dot((2, 0), on=on, color=GIVEN); p.dot((4, 2), "$(4, 2)$", at="ne", on=on, color=GIVEN); p.text((3, -2.9), "$x = 3$", at="e", color=HELP); p.text((-1.0, 1), "$y = 1$", at="n", color=HELP); fig("hyperbola", p)
z = lambda x: x/(1 + abs(x))
p = Plot("squash", (-6, 6), (-1.35, 1.4), 32, 84); p.axes(ticks=[1], yticks=[], origin=None); p.text((0, 0), "$O$", at="se"); p.hline(1, color=HELP, dash=DASH, w=1.6); p.hline(-1, color=HELP, dash=DASH, w=1.6); p.curve(z, n=480)
p.text((-0.1, 1), "$1$", at="nw"); p.text((0, -1), "$-1$", at="se"); on = lambda x, y: y - z(x); p.dot((1, 0.5), r"$(1, \frac{1}{2})$", at="se", on=on, color=GIVEN); p.dot((-1, -0.5), r"$(-1, -\frac{1}{2})$", at="nw", on=on, color=GIVEN); fig("squash", p)

# ---------------------------------------------------------------- tests
T = {(1, 1), (2, 2), (3, 3), (4, 4), (1, 2), (2, 1), (2, 3), (3, 2), (3, 4), (4, 3)}; sq = {1: (0, 1.7), 2: (1.9, 1.7), 3: (1.9, 0), 4: (0, 0)}
assert refl(T, sq) and symm(T) and not trans(T)
fig("test_dots", digraph("test_dots", sq, T, (-0.95, 2.85), (-0.95, 2.65)))
u = lambda x: x*x if x < 0 else -x
p = Plot("test_graph", (-2.6, 3.4), (-3.2, 4.4), 38); p.axes(ticks=[-2, -1, 1, 2, 3], yticks=[-2, 2, 4]); p.curve(u, -2.6, 0); p.curve(u, 0, 3.4); p.dot((0, 0), color=GIVEN, on=lambda x, y: y - u(x)); fig("test_graph", p)
e = lambda x: 2*x if x <= 0.5 else 2 - 2*x
p = Plot("test_tent", (-0.15, 1.2), (-0.15, 1.2), 180); p.axes(ticks={0.5: r"$\frac{1}{2}$", 1: "$1$"}, yticks=[1]); p.seg((0, 0), (0.5, 1), color=GIVEN, w=2.8); p.seg((0.5, 1), (1, 0), color=GIVEN, w=2.8)
for P in ((0, 0), (0.5, 1), (1, 0)): p.dot(P, on=lambda x, y: y - e(x), color=GIVEN)
p.seg((0.5, 0), (0.5, 1), color=HELP, w=1.3, dash=DASH); p.seg((0, 1), (0.5, 1), color=HELP, w=1.3, dash=DASH); fig("test_tent", p)
