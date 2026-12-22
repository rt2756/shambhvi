"""Figures for class 11 Maths Ch 8, Sequences and Series -> assets/img/class11/math/8/*.svg

Heights of dots, steps and bands are computed from the terms, and every area that is named is checked.
"""
import math, os, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/8")


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def blank(name, w, h, unit=40): return Plot(name, (0, w), (0, h), unit)
def poly(p, pts, color=INK, fill="none", sw=1.8):
    p.items.append('<polygon points="' + " ".join(f"{a},{b}" for a, b in map(p.T, pts)) + f'" fill="{fill}" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>')
def box(p, x, y, w, h, color=INK, fill="none", sw=1.8): poly(p, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color, fill, sw)
def area(pts): return abs(sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(pts, pts[1:] + pts[:1])))/2


# ---------------------------------------------------------------- the two job offers (in thousands of rupees)
A, B = [1000*k for k in range(1, 18)], [2**k for k in range(17)]
assert [k + 1 for k in range(17) if B[k] > A[k]][0] == 15 and A[9] == 10000 and B[9] == 512
p = Plot("offers", (0, 18), (0, 36), 25, 8); p.axes(x="day", y="", origin=None, ticks=[5, 10, 15], yticks=[10, 20, 30])
p.text((0.4, 35), "₹ thousand per day", at="e", size=13)
p.seg((1, 1), (17, 17), color="#90caf9", w=1.5)
for k in range(17):
    p.dot((k + 1, A[k]/1000), color=GIVEN)
    if B[k]/1000 < 36: p.dot((k + 1, B[k]/1000), color=ASK)
p.text((8, 8), "offer A: add ₹1000", at="nw", color=GIVEN); p.text((16, 32.768), "offer B: double", at="w", color=ASK, gap=12)
fig("offers", p)

# ---------------------------------------------------------------- 8.3 two staircases make a rectangle
t = [2 + 3*k for k in range(5)]; H = t[0] + t[-1]; assert all(t[k] + t[4 - k] == H == 16 for k in range(5)) and 2*sum(t) == 5*H
p = Plot("ap_pair", (0, 5), (0, 16), 52, 17)
for k, v in enumerate(t):
    box(p, k, 0, 1, v, GIVEN, "#e3f2fd"); box(p, k, v, 1, H - v, ORANGE, "#fff3e0")
    p.text((k + .5, v/2), f"${v}$", color=GIVEN); p.text((k + .5, v + (H - v)/2), f"${H - v}$", color=ORANGE)
p.dim((5.35, 0), (5.35, H), "$a + l = 16$", at="e", expect=16); p.dim((0, -1), (5, -1), "$n = 5$ columns", at="s", expect=5)
fig("ap_pair", p)

# ---------------------------------------------------------------- 8.4 the shift
p = blank("gp_shift", 11.2, 3.2, 46); top = ["a", "ar", "ar^2", r"\cdot \cdot \cdot", "ar^{n-1}"]; w = 1.45
for row, x0, terms in ((1.85, 1.6, top), (0.55, 1.6 + w, top[1:] + ["ar^n"])):
    for k, s in enumerate(terms):
        end = (row > 1 and k == 0) or (row < 1 and k == 4)
        box(p, x0 + k*w + .06, row, w - .12, .8, ANS if end else HELP, "#e8f5e9" if end else "#f5f7f8", 1.5)
        p.text((x0 + (k + .5)*w, row + .4), f"${s}$", size=17, color=ANS if end else INK)
for k in range(1, 5): p.seg((1.6 + (k + .5)*w, 1.42), (1.6 + (k + .5)*w, 1.78), color=HELP, w=1.4, dash="3 3")
p.text((1.4, 2.25), "$S_n =$", at="w", size=17); p.text((1.4, .95), "$rS_n =$", at="w", size=17)
p.text((1.6 + 3*w, 0.2), "equal terms cancel", size=13, color=HELP)
fig("gp_shift", p)

# ---------------------------------------------------------------- 8.6 AM and GM in a semicircle
a, b = 8, 2; R = (a + b)/2; D = (a - R, 0); h = math.sqrt(a*b); C = (D[0], h); assert R == 5 and h == 4 and abs(math.hypot(*C) - R) < 1e-9
p = Plot("means", (-5.6, 5.6), (-1.3, 5.3), 38)
p.param(lambda t: R*math.cos(t), lambda t: R*math.sin(t), 0, math.pi, color=INK, w=2.2); p.seg((-R, 0), (R, 0), expect=10)
p.seg((-R, 0), C, color=HELP, w=1.4); p.seg((R, 0), C, color=HELP, w=1.4)
p.seg((0, 0), C, color=GIVEN, w=2.6, expect=5); p.seg(D, C, color=ANS, w=2.6, expect=4); p.perp(C, D, (R, 0)); p.perp((-R, 0), C, (R, 0))
for q, s, at in (((-R, 0), "$A$", "w"), ((R, 0), "$B$", "e"), ((0, 0), "$O$", "s"), (D, "$D$", "s"), (C, "$C$", "ne")): p.dot(q, s, at=at)
p.text((1.35, 2.0), "AM", at="nw", color=GIVEN, bold=True); p.text((3, 1.6), "GM", at="e", color=ANS, bold=True, gap=4)
p.dim((-R, -0.95), (D[0], -0.95), "$a$", at="s", expect=8); p.dim((D[0], -0.95), (R, -0.95), "$b$", at="s", expect=2)
fig("means", p)

# ---------------------------------------------------------------- J3 halves of a square
p = blank("halves", 6, 6, 48); x = y = 0; w = h = 6; tot = F(0)
for k in range(1, 9):
    if k % 2: r = (x + w/2, y, w/2, h); w /= 2
    else: r = (x, y, w, h/2); y += h/2; h /= 2
    assert abs(r[2]*r[3]/36 - 0.5**k) < 1e-12; tot += F(1, 2**k)
    box(p, *r, GIVEN, ["#bbdefb", "#e3f2fd"][k % 2], 1.4)
    if k <= 5: p.text((r[0] + r[2]/2, r[1] + r[3]/2), r"$\frac{1}{%d}$" % 2**k, size=[0, 24, 20, 17, 13, 10][k])
assert abs(w*h/36 - float(1 - tot)) < 1e-12; box(p, 0, 0, 6, 6)
fig("halves", p)

# ---------------------------------------------------------------- J3 partial sums
def sums(r, n): return [sum(r**j for j in range(k)) for k in range(1, n + 1)]
P1 = Plot("s1", (0, 11), (0, 3), 22, 52); P1.axes(x="$n$", y="$S_n$", origin=None, ticks=[5, 10], yticks=[1, 2]); P1.seg((0, 2.5), (10.7, 2.5), color=ANS, w=1.6, dash=DASH); P1.text((0, 2.5), "$2.5$", at="w", color=ANS, size=13)
for k, v in enumerate(sums(.6, 10)): P1.dot((k + 1, v), color=GIVEN); assert v < 2.5
assert abs(1/(1 - .6) - 2.5) < 1e-12 and 2.5 - sums(.6, 10)[-1] < .02
P2 = Plot("s2", (0, 11), (0, 3), 22, 52); P2.axes(x="$n$", y="$S_n$", origin=None, ticks=[5, 10], yticks=[1, 2]); S = sums(-1, 10); assert S == [1, 0]*5
for k in range(9): P2.seg((k + 1, S[k]), (k + 2, S[k + 1]), color="#ef9a9a", w=1.2)
for k, v in enumerate(S): P2.dot((k + 1, v), color=ASK)
fig("partial", panels([P1, P2], cols=2, captions=["$r = 0.6$: settles at $2.5$", "$r = -1$: never settles"]))

# ---------------------------------------------------------------- J5 cubes as L-shaped bands
p = blank("cubes", 10, 10, 34); T = [0, 1, 3, 6, 10]; fills = ["#bbdefb", "#ffe0b2", "#c8e6c9", "#e1bee7"]
for k in range(1, 5):
    s, t = T[k - 1], T[k]; band = [(s, 0), (t, 0), (t, t), (0, t), (0, s), (s, s)]; assert abs(area(band) - k**3) < 1e-9
    poly(p, band, INK, fills[k - 1], 1.6)
    p.text(((s + t)/2, (s + t)/2) if k > 1 else (.5, .5), f"${k}^3$" if k > 1 else "$1$", size=12 + 2*k if k > 1 else 13)
    p.text(((s + t)/2, 0), f"${k}$", at="s", size=14)
assert sum(k**3 for k in range(1, 5)) == 100
fig("cubes", p)

# ---------------------------------------------------------------- J6 gaps that touch
p = Plot("telescope", (0, 1.04), (-1, 1), 560, 56); p.seg((0, 0), (1, 0), w=2)
cs = [GIVEN, ORANGE, ANS, PURPLE]
for k in range(1, 5):
    lo, hi = 1/(k + 1), 1/k; assert abs(hi - lo - 1/(k*(k + 1))) < 1e-12
    p.seg((lo, 0), (hi, 0), color=cs[k - 1], w=7)
    p.text(((lo + hi)/2, .12), r"$\frac{1}{%d}$" % (k*(k + 1)), at="n", color=cs[k - 1], size=16)
for v, s in ((0, "$0$"), (1, "$1$"), (1/2, r"$\frac{1}{2}$"), (1/3, r"$\frac{1}{3}$"), (1/4, r"$\frac{1}{4}$"), (1/5, r"$\frac{1}{5}$")):
    p.seg((v, -.12), (v, .12), w=2); p.text((v, -.12), s, at="s", size=14)
fig("telescope", p)

# ---------------------------------------------------------------- practice: triangles from midpoints
def mids(t): return [((t[i][0] + t[(i + 1) % 3][0])/2, (t[i][1] + t[(i + 1) % 3][1])/2) for i in range(3)]
p = blank("triangles", 20, 18, 15); t = [(0, 0), (20, 0), (10, 10*math.sqrt(3))]
for k in range(7):
    assert abs(sum(dist(t[i], t[(i + 1) % 3]) for i in range(3)) - 60/2**k) < 1e-9
    poly(p, t, INK if k == 0 else GIVEN, "#ffffff" if k % 2 == 0 else "#e3f2fd", 2 if k < 4 else 1); t = mids(t)
p.text((10, 0), "$20$ cm", at="s")
fig("triangles", p)

# ---------------------------------------------------------------- tests
a, b = 9, 4; R = 6.5; h = 6; Dx = a - R; assert a*b == h*h and abs(math.hypot(Dx, h) - R) < 1e-9
p = Plot("test_semi", (-7.2, 7.2), (-1, 7), 28)
p.param(lambda t: R*math.cos(t), lambda t: R*math.sin(t), 0, math.pi, color=INK, w=2.2); p.seg((-R, 0), (R, 0))
p.seg((Dx, 0), (Dx, h), color=GIVEN, w=2.6); p.perp((Dx, h), (Dx, 0), (R, 0))
for q, s, at in (((-R, 0), "$A$", "w"), ((R, 0), "$B$", "e"), ((Dx, 0), "$D$", "se"), ((Dx, h), "$C$", "ne")): p.dot(q, s, at=at)
p.dim((-R, -1), (Dx, -1), "$9$", at="s", expect=9); p.dim((Dx, -1), (R, -1), "$4$", at="s", expect=4)
fig("test_semi", p)
p = blank("test_squares", 8, 8, 34); q = [(0, 0), (8, 0), (8, 8), (0, 8)]
for k in range(8):
    assert abs(area(q) - 64/2**k) < 1e-9 and abs(dist(q[0], q[1]) - 8/math.sqrt(2)**k) < 1e-9
    poly(p, q, INK if k == 0 else GIVEN, "#ffffff" if k % 2 == 0 else "#e3f2fd", 2 if k < 4 else 1); q = [((q[i][0] + q[(i + 1) % 4][0])/2, (q[i][1] + q[(i + 1) % 4][1])/2) for i in range(4)]
p.text((4, 0), "$8$ cm", at="s")
fig("test_squares", p)
xs, ys = [F(2)], [F(20)]
for _ in range(5): xs.append((2*xs[-1] + ys[-1])/3); ys.append((xs[-2] + 2*ys[-1])/3)
assert [y - x for x, y in zip(xs, ys)][:4] == [18, 6, 2, F(2, 3)] and all(x + y == 22 for x, y in zip(xs, ys))
p = Plot("test_passage", (0, 6), (0, 22), 52, 11); p.axes(x="$n$", y="", origin=None, ticks=[1, 2, 3, 4, 5], yticks=[2, 20])
for k in range(5): p.dot((k + 1, float(xs[k])), "$x_1$" if k == 0 else None, at="ne", color=GIVEN); p.dot((k + 1, float(ys[k])), "$y_1$" if k == 0 else None, at="ne", color=ASK)
fig("test_passage", p)
