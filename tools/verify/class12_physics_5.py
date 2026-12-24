"""Recompute every numerical answer in class 12 physics Ch 5 (notes and tests).   .venv/bin/python tools/verify/class12_physics_5.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here a magnet is a pair of poles very close together (or a real distance apart), solenoids are sums over rings, forces are
slopes of the energy, torques come from cross products, swings are followed in small steps of time, and unknown values are found by trying (root)."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "5.magnetism-and-matter"
NOTES = open(os.path.join(ROOT, f"content/class12/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class12/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi, sin, cos, rad, deg = math.sqrt, math.pi, math.sin, math.cos, math.radians, math.degrees
e, me, mu0, kB, h = 1.6e-19, 9.1e-31, 4e-7 * math.pi, 1.38e-23, 6.63e-34


def ck(value, shown, snippet, rel=None):
    global count; count += 1
    man = f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").rstrip("."); places = len(man.partition(".")[2])
    tol = rel if rel is not None else 0.006 if places == 0 else 0.51 * 10 ** -places / float(man)
    if abs(float(value) - float(shown)) > tol * abs(float(shown)) + 1e-300: bad.append(f"{snippet!r}: worked out {float(value)}, notes say {shown}")
    if snippet not in NOTES: bad.append(f"not in the notes: {snippet!r}")
def says(cond, snippet):
    global count; count += 1
    if not cond: bad.append(f"false: {snippet!r}")
    if snippet not in NOTES: bad.append(f"not in the notes: {snippet!r}")
def same(a, b, tol=2e-3): return abs(a - b) <= tol * max(abs(b), 1e-300)
def root(f, a, b):
    fa = f(a); assert fa * f(b) <= 0, "no sign change"
    for _ in range(100): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def integ(f, a, b, n=4000): h = (b - a) / n; return sum(f(a + (i + .5) * h) for i in range(n)) * h
def plus(a, b, k=1.): return tuple(x + k * y for x, y in zip(a, b))
def dt(a, b): return sum(x * y for x, y in zip(a, b))
def size(a): return sqrt(dt(a, a))
def turnz(a, b): return a[0] * b[1] - a[1] * b[0]


# ---- the model: a magnet is +q and -q, len apart (default: very short), at the place c with the moment vector m
def B(m, c, p, length=1e-4):
    M = size(m); u = tuple(x / M for x in m); out = (0.,) * len(p)
    for s in (1, -1): r = plus(p, plus(c, u, s * length / 2), -1); out = plus(out, r, 1e-7 * s * M / length / size(r) ** 3)
    return out
def U(m1, c1, m2, c2): return -dt(m2, B(m1, c1, c2))
def force(m1, c1, m2, c2, ax, h=1e-5):      # on magnet 2, along axis ax
    d = tuple(h if i == ax else 0. for i in range(len(c2))); return -(U(m1, c1, m2, plus(c2, d)) - U(m1, c1, m2, plus(c2, d, -1))) / (2 * h)
def ringB(I, a, x): return integ(lambda t: 1e-7 * I * a * a / (a * a + x * x) ** 1.5, 0, 2 * pi, 60)      # Biot-Savart round the ring
def period(J, tq, th=.02, n=20000):      # time of one small swing, followed in steps
    w, t, T = 0., th, 2 * pi * sqrt(J / tq); step = T / n; k = 0
    while t > 0: w -= tq * sin(t) / J * step; t += w * step; k += 1
    return 4 * k * step
def letgo(J, tq, th0, n=20000):      # speed when a needle let go at th0 passes the direction of the field
    step = 2 * pi * sqrt(J / tq) / n; th, w = th0, 0.
    while th > 0: w -= tq * sin(th) / J * step; th += w * step
    return -w
def pull(chi, V, b, grad): x = 1e-4; en = lambda s: -chi * V / (2 * mu0) * (b + grad * s) ** 2; return -(en(x) - en(-x)) / (2 * x)

# ---------------------------------------------------------------- 5.3 to 5.5
ck(400 * 2.5 * pi * .01 ** 2, .31, r"\mathbf{0.31\ A\,m^2}")
ck(20 / (pi * .01 ** 2), 6.4e4, r"\mathbf{6.4\times10^4\ A}")
n_, l_, a_ = 5000, .04, .01; far = sum(ringB(n_ * 2 * l_ / 200, a_, 2. - (-l_ + (i + .5) * 2 * l_ / 200)) for i in range(200))
says(same(far, 1e-7 * 2 * (n_ * 2 * l_ * pi * a_ ** 2) / 8, 3e-3), r"B = \frac{\mu_0}{4\pi}\,\frac{2m}{r^3}")
def square(s, r, n=400):      # flat square loop, current 1, field at right angles to it at the distance r in its plane
    b = 0.; pts = [(-s / 2, -s / 2), (s / 2, -s / 2), (s / 2, s / 2), (-s / 2, s / 2), (-s / 2, -s / 2)]
    for p, q in zip(pts, pts[1:]):
        d = plus(q, p, -1); d = (d[0] / n, d[1] / n)
        for i in range(n): c = plus(p, d, i + .5); R = (r - c[0], -c[1]); b += 1e-7 * turnz(d, R) / size(R) ** 3
    return b
says(same(square(.01, .5), -1e-7 * 1e-4 / .125, 2e-3), r"\vec B_{\text{equator}} = -\frac{\mu_0}{4\pi}\,\frac{\vec m}{r^3}")
says(abs(1 - (1 / 125 * 2) / (2 * 5 / (25 - 1) ** 2) - .08) < .005, r"about $8\,\%$ too small")
ck(B((1.2, 0.), (0., 0.), (.2, 0.))[0], 3.0e-5, r"\mathbf{3.0\times10^{-5}\ T}$, along $\vec m$"); ck(-B((1.2, 0.), (0., 0.), (0., .2))[0], 1.5e-5, r"\mathbf{1.5\times10^{-5}\ T}$, against")
ck(100 * root(lambda x: -B((1.2, 0.), (0., 0.), (0., x))[0] - B((1.2, 0.), (0., 0.), (.2, 0.))[0], .1, .3), 15.9, r"\mathbf{15.9\ cm}")
ck(root(lambda b: period(4e-6, .1 * b) - .8, 1e-3, 5e-3), 2.5e-3, r"\mathbf{2.5\times10^{-3}\ T}")
bq = {q: B((0., 1.), (0., 0.), p) for q, p in {"Q1": (-1., 0.), "Q2": (1., 0.), "Q3": (1., 0.), "Q4": (0., 1.), "Q5": (-1., 0.), "Q6": (0., -1.)}.items()}; mq = {"Q1": (1, 0), "Q2": (1, 0), "Q3": (0, -1), "Q4": (0, -1), "Q5": (0, 1), "Q6": (0, 1)}
en = {q: -dt(mq[q], bq[q]) / size(bq[q]) for q in bq}; says(abs(en["Q1"]) < 1e-6 and abs(en["Q2"]) < 1e-6, r"$Q_1$ and $Q_2$ lie at right angles to the field"); says(en["Q3"] < -.999 and en["Q6"] < -.999 and en["Q4"] > .999 and en["Q5"] > .999, r"**unstable**."); says(min(bq, key=lambda q: -dt(mq[q], bq[q])) == "Q6", r"the lowest energy belongs to $\boldsymbol{Q_6}$")
ck(e * h / (4 * pi * me), 9.3e-24, r"9.3\times10^{-24}\ \text{A m}^2$."); ck(1836 / 2.793, 660, r"about $660$ times less", .01)
ck(.03 / .2, .15, r"\mathbf{0.15\ A\,m^2}"); ck(integ(lambda t: .15 * .2 * sin(t), 0, pi), .06, r"\mathbf{0.060\ J}"); ck(.15 * .2, .03, r"\mathbf{0.030\ N\,m}")
says(same(period(1 / 8, .5) / period(1, 1), .5), r"\boldsymbol{\dfrac T2}")
b1 = B((1.5, 0.), (0., 0.), (.15, 0.))[0]; ck(b1, 8.9e-5, r"8.9\times10^{-5}\ \text T"); ck(2 * b1, 1.8e-4, r"\mathbf{1.8\times10^{-4}\ T}")
says(size([sum(math.cos(rad(a)) for a in (90, 210, 330)), sum(math.sin(rad(a)) for a in (90, 210, 330))]) < 1e-12, "**north poles are the two lower ends**")
# ---------------------------------------------------------------- 5.6 and 5.7
ck(integ(lambda t: .3 * cos(t) * 2 * pi * .1 ** 2 * sin(t), 0, pi / 2), 9.4e-3, r"9.4\times10^{-3}\ \text{Wb}"); says(5 - 2 == 3, r"\mathbf{+3\ mWb}")
H = 1000 * 2.; ck(H, 2.0e3, r"\mathbf{2.0\times10^3\ A\,m^{-1}}"); ck(400 * mu0 * H, 1.0, r"\mathbf{1.0\ T}"); Mg = 400 * H - H; ck(Mg, 8.0e5, r"\mathbf{8.0\times10^5\ A\,m^{-1}}"); ck(root(lambda I: mu0 * 1000 * (2 + I) - 400 * mu0 * H, 0, 1e4), 798, r"more exactly $798\ \text A$")
Hr = 300 * .8 / .6; ck(Hr, 400, r"\mathbf{400\ A\,m^{-1}}"); ck(mu0 * Hr, 5.03e-4, r"5.03\times10^{-4}"); ck(.6 / (mu0 * Hr), 1.2e3, r"\mathbf{1.2\times10^3}$"); ck(.6 / mu0 - Hr, 4.8e5, r"\mathbf{4.8\times10^5\ A\,m^{-1}}"); ck(.6 / mu0, 4.77e5, r"4.77\times10^5-400")
ck(1e6 * .1, 1e5, r"\mathbf{10^5\ A}"); ck(.49992 / .5, .99984, r"\mathbf{0.99984}"); ck(.49992 / .5 - 1, -1.6e-4, r"\mathbf{-1.6\times10^{-4}}"); ck(mu0 * 3000 * 500, 1.9, r"\mathbf{1.9\ T}")
# ---------------------------------------------------------------- 5.8
ck(kB * 300, 4.1e-21, r"4.1\times10^{-21}\ \text J"); says(kB * 300 / 9.3e-24 > 400, r"more than $400$ times")
Ha = 1.5 / mu0; ck(Ha, 1.19e6, r"1.19\times10^6\ \text{A m}^{-1}"); ck(2.1e-5 * Ha, 25, r"\mathbf{25\ A\,m^{-1}}", .01); ck(mu0 * 2.1e-5 * Ha, 3.2e-5, r"\mathbf{3.2\times10^{-5}\ T}", .02); ck(1.7e6 / 25, 6.8e4, r"\mathbf{6.8\times10^4}")
says(same(8 * (.2 / 16) / (.6 / 4), 2 / 3), r"\boldsymbol{\dfrac23}\ \mathbf{A\,m^{-1}}"); ck(mu0 * 1000 * 1000, 1.3, r"B = \mu_0\mu_rH = 1.3\ \text T"); ck(mu0 * 1000, 1.3e-3, r"1.3\times10^{-3}\ \text T"); ck(1e3 / 1e-5, 1e8, r"gets $10^8$ times smaller")
ck(28 / 22.4, 1.25, r"$1.25\ \text{kg m}^{-3}$"); ck(1.25 / 8900, 1.4e-4, r"\mathbf{1.4\times10^{-4}}"); ck(5e-9 / 1e-5, 5e-4, r"\mathbf{5\times10^{-4}}")
ck(1.2e-3 * 300 / 100, 3.6e-3, r"\mathbf{3.6\times10^{-3}}"); ck(1.2e-3 * 300 / 2e-3, 180, r"\mathbf{180\ K}")
# ---------------------------------------------------------------- JEE
for t in (10, 50, 80):
    b = B((1., 0.), (0., 0.), (cos(rad(t)), sin(rad(t)))); says(same(size(b), 1e-7 * sqrt(1 + 3 * cos(rad(t)) ** 2)) and same(math.tan(math.atan2(b[1], b[0]) - rad(t)), .5 * math.tan(rad(t))), r"\tan\alpha = \frac{B_\theta}{B_r} = \tfrac12\tan\theta")
says(same(force((1., 0.), (0., 0.), (1., 0.), (.1, 0.), 0), -6e-3), r"-\frac{\mu_0}{4\pi}\frac{6m_1m_2}{r^4}")
for r in (.15, .4): says(same(B((2., 0.), (0., 0.), (r, 0.), .1)[0], 1e-7 * 4 * r / (r * r - .0025) ** 2) and same(-B((2., 0.), (0., 0.), (0., r), .1)[0], 2e-7 / (r * r + .0025) ** 1.5), r"\frac{\mu_0}{4\pi}\,\frac{2mr}{(r^2-l^2)^2}")
p = (.15 * cos(rad(45)), .15 * sin(rad(45))); b = B((2., 0.), (0., 0.), p); d = deg(math.atan2(b[1], b[0])); ck(d - 45, 26.6, r"\mathbf{26.6^\circ}$ from the line OP"); ck(d, 71.6, r"$71.6^\circ$ from $\vec m_1$"); ck(size(b), 9.4e-5, r"9.4\times10^{-5}\ \text T"); ck(period(1.5e-6, .05 * size(b)), 3.6, r"\mathbf{3.6\ s}"); ck(.05 * size(b), 4.7e-6, r"\mathbf{4.7\times10^{-6}\ J}")
ax = lambda m, r: B((m, 0.), (0., 0.), (r, 0.))[0]; eq = lambda m, r: -B((m, 0.), (0., 0.), (0., r))[0]
s1, s2 = root(lambda r: ax(.05, r) - 2e-3, .005, .1), root(lambda r: eq(.05, r) - 2e-3, .005, .1); ck(100 * s1, 1.7, r"\mathbf{1.7\ cm}"); ck(100 * s2, 1.4, r"\mathbf{1.4\ cm}", .035); says(abs(1 - s2 / s1 - .2) < .01, r"by only $20\,\%$")
bt = root(lambda b: period(1, 30, n=40000) / period(1, b, n=40000) - 25 / 20, 31, 90); ck(bt, 46.9, r"46.9\ \text{µT}"); bc = sqrt(bt ** 2 - 900); ck(bc, 36, r"36\ \text{µT}"); ck(root(lambda I: integ(lambda x: 1e-7 * I * .05 / (x * x + .0025) ** 1.5, -20, 20, 40000) - 36.02e-6, 0, 50), 9.0, r"\mathbf{9.0\ A}"); ck(deg(math.atan(bc / 30)), 50, r"\mathbf{50^\circ}$ away from north")
ck(B((2., 0.), (0., 0.), (.15, 0.), .1)[0], 1.5e-4, r"\mathbf{1.5\times10^{-4}\ T}"); ck(ax(2, .15), 1.19e-4, r"1.19\times10^{-4}"); ck(100 * (1 - ax(2, .15) / 1.5e-4), 21, r"$21\,\%$ too small"); ck(-B((2., 0.), (0., 0.), (0., .15), .1)[0], 5.1e-5, r"\mathbf{5.1\times10^{-5}\ T}"); ck(eq(2, .15), 5.9e-5, r"5.9\times10^{-5}"); ck(B((2., 0.), (0., 0.), (.15, 0.), .1)[0] / -B((2., 0.), (0., 0.), (0., .15), .1)[0], 3.0, r"is $3.0$ here", .015)
ck(letgo(8e-6, 8e-4, pi / 3), 10, r"\mathbf{10\ rad\,s^{-1}}"); ck(8e-4 * sin(pi / 3) / 8e-6, 87, r"\mathbf{87\ rad\,s^{-2}}")
fl = lambda w: root(lambda r: abs(force((.8, 0.), (0., 0.), (-.8, 0.), (r, 0.), 0)) - w, .01, .1); ck(100 * fl(.196), 3.7, r"r = \mathbf{3.7\ cm}"); ck(100 * fl(.392), 3.1, r"\mathbf{3.1\ cm}", .02); ck(100 * (1 - fl(.392) / fl(.196)), 16, r"by only $16\,\%$", .02)
bg = root(lambda x: pull(9e-6, 1e-6, 1., x) - 1000 * 1e-6 * 9.8, 1, 1e5); ck(bg, 1.4e3, r"\mathbf{1.4\times10^3\ T^2\,m^{-1}}"); ck(bg / 11, 1.2e2, r"\mathbf{1.2\times10^2\ T\,m^{-1}}")
net = lambda r: 36e-6 - ax(2.43, r); ck(ax(2.43, .3), 18e-6, r"= 18\ \text{µT}$. The total"); ck(sqrt(36e-6 / net(.3)), 1.41, r"\sqrt2 = \mathbf{1.41}"); ck(100 * root(lambda r: net(r) + net(.3), .1, .3), 20.8, r"\mathbf{20.8\ cm}"); ck(100 * root(net, .1, .3), 23.8, r"\mathbf{23.8\ cm}")
says(abs(integ(lambda t: 2 * cos(t) * sin(t), 0, pi)) < 1e-9, r"= \mathbf0$.")
def lineint(ps): return sum(dt(B((0., 1.), (0., 0.), mul_(plus(a, b), .5)), plus(b, a, -1)) for a, b in zip(ps, ps[1:]))
mul_ = lambda v, k: tuple(x * k for x in v); N = 2000; A0, R0 = .1, .3
path = [(0., A0 + (R0 - A0) * i / N) for i in range(N + 1)] + [(R0 * sin(pi / 2 * i / N), R0 * cos(pi / 2 * i / N)) for i in range(1, N + 1)] + [(R0 - (R0 - A0) * i / N, 0.) for i in range(1, N + 1)] + [(A0 * cos(pi / 2 * i / N), A0 * sin(pi / 2 * i / N)) for i in range(1, N + 1)]
says(abs(lineint(path)) < 1e-4 * abs(lineint(path[:N + 1])), "no current passes through the path")
ck(deg(root(lambda t: 2 * cos(t) - sin(t), 0, pi / 2)), 63.4, r"\mathbf{63.4^\circ}")
def J2(pts, n=2000):      # moment of inertia about the x axis of a wire of mass 1
    L = sum(size(plus(q, p, -1)) for p, q in zip(pts, pts[1:])); return sum(size(plus(q, p, -1)) / L * integ(lambda t: (p[1] + (q[1] - p[1]) * t) ** 2, 0, 1, n) for p, q in zip(pts, pts[1:]))
sq = lambda a: [(-a / 2, -a / 2), (a / 2, -a / 2), (a / 2, a / 2), (-a / 2, a / 2), (-a / 2, -a / 2)]; cir = [(cos(2 * pi * i / 200), sin(2 * pi * i / 200)) for i in range(201)]
ck(root(lambda a: (a / 4) / J2(sq(a), 50) - (1 / 2) / J2(cir, 5), .5, 5), 1.5, r"\boldsymbol{\tfrac32R}")
ck(mu0 * e * e / (me * 5.3e-11), 6.7e-4, r"\mathbf{6.7\times10^{-4}}"); ck(mu0 * e * e / (me * 5.3e-11) / 4 / pi, 5e-5, r"$5\times10^{-5}$", .07); ck(mu0 * e * e / (me * 5.3e-11) / 1e-5, 67, "nearly seventy times too large", .01); ck(mu0 * e * e / (me * 5.3e-11) / 4 / pi / 1e-5, 5, "about five times too large", .08)
arc = lambda ph: size((integ(lambda s: cos(ph * s), 0, 1), integ(lambda s: sin(ph * s), 0, 1))); ck(1.2 * arc(1.5 * pi), .36, r"\mathbf{0.36\ A\,m^2}"); says(same(arc(pi), 2 / pi), r"\dfrac{2m}\pi")
ck(deg(math.atan(eq(1, 1) / ax(1, 1))), 26.6, r"\mathbf{26.6^\circ}$ **towards the west**")
f1, f2 = 1 / 4, 1 / 2.25; ck(1 / sqrt(size((f1, f2))), 1.4, r"\mathbf{1.4\ s}"); ck(1 / sqrt(f2 - f1), 2.3, r"\mathbf{2.3\ s}")
fa = pull(2.1e-5, 1e-6, 1.2, 15); ck(fa, 3.0e-4, r"\mathbf{3.0\times10^{-4}\ N}"); ck(100 * fa / (2700e-6 * 9.8), 1.1, r"\mathbf{1.1\,\%}")
ck(-force((1., 0.), (0., 0.), (1., 0.), (.1, 0.), 0), 6.0e-3, r"\mathbf{6.0\times10^{-3}\ N}"); ck(U((1., 0.), (0., 0.), (-1., 0.), (.1, 0.)) - U((1., 0.), (0., 0.), (1., 0.), (.1, 0.)), 4.0e-4, r"\mathbf{4.0\times10^{-4}\ J}")
ck(8.5e28 * 2e-23, 1.7e6, r"\mathbf{1.7\times10^6\ A\,m^{-1}}"); ck(mu0 * 1.7e6, 2.1, r"\mathbf{2.1\ T}"); ck(100 * .9e6 / 1.7e6, 53, r"\mathbf{53\,\%}")
ck(root(lambda r: ax(1, r) / B((1., 0.), (0., 0.), (r, 0.), 2.)[0] - .98, 3, 50), 10, r"r>\mathbf{10\,}\boldsymbol l")
ck(deg(math.atan2(.5, 1.2)), 22.6, r"\mathbf{22.6^\circ}"); ck(period(2, 1.3) / period(1, 1.2), 1.36, r"\mathbf{1.36}")
# ---------------------------------------------------------------- exercises
ck(root(lambda m: m * .25 * sin(rad(30)) - 4.5e-2, 0, 9), .36, r"\mathbf{0.36\ J\,T^{-1}}"); ck(.32 * .15, 4.8e-2, r"\mathbf{+4.8\times10^{-2}\ J}"); ck(800 * 3 * 2.5e-4, .6, r"\mathbf{0.60\ J\,T^{-1}}"); ck(.6 * .25 * .5, 7.5e-2, r"\mathbf{7.5\times10^{-2}\ N\,m}")
ck(integ(lambda t: .33 * sin(t), 0, pi / 2), .33, r"\mathbf{0.33\ J}"); ck(integ(lambda t: .33 * sin(t), 0, pi), .66, r"\mathbf{0.66\ J}"); ck(1.5 * .22, .33, r"\mathbf{0.33\ N\,m}")
ck(2000 * 4 * 1.6e-4, 1.28, r"\mathbf{1.28\ A\,m^2}"); ck(1.28 * 7.5e-2 * .5, 4.8e-2, r"\mathbf{4.8\times10^{-2}\ N\,m}"); ck(ax(.48, .1), 9.6e-5, r"\mathbf{9.6\times10^{-5}\ T}"); ck(eq(.48, .1), 4.8e-5, r"\mathbf{4.8\times10^{-5}\ T}")

# ---------------------------------------------------------------- tests
def carried(r, ph):      # total field at the compass, in microtesla (east, north)
    b = B((1., 0.), (r * cos(rad(ph)), r * sin(rad(ph))), (0., 0.)); return b[0] * 1e6, b[1] * 1e6 + 32
def swing2():      # field 1 north, then 2 east as well: angle from north where the needle first stops
    th = w = 0.; s = 1e-4
    while True:
        w += (2 * cos(th) - sin(th)) * s; th += w * s
        if w < 0: return deg(th)
def bob(h=.03, g=9.8, s=1e-6):      # floating magnet, followed in time; force c / r^4 with c = g h^4
    y, v, t = h * .995, 0., 0.; T = []
    while len(T) < 2:
        v0 = v; v += (g * h ** 4 / y ** 4 - g) * s; y += v * s; t += s
        if v0 > 0 >= v or v0 < 0 <= v: T.append(t)
    return 2 * (T[1] - T[0])
O2 = (0., 0.); grad2 = lambda r: ax(1, r) * (ax(1, r + 1e-5) - ax(1, r - 1e-5))      # induced moment: force goes with B dB/dr
ph0 = root(lambda x: carried(.2, x)[0], 10, 89)
WANT = {(0, 2): .9 / (.02 * .01 * .005) / 1e5, (0, 3): 200 * 1.5 / .4, (0, 6): 2e6 * 9e-6, (0, 7): 54 * ax(1, .18) / ax(1, .12),
        (1, 0): 100 * (root(lambda b: period(1, 1) / period(1, b) - 15 / 12, 1, 3) - 1), (1, 1): 100 * root(lambda r: ax(.9, r) - 45e-6, .05, 1), (1, 4): 2 * root(lambda x: integ(lambda t: x * sin(t), 0, pi / 3) - 3, 0, 99) * integ(sin, pi / 2, 2 * pi / 3),
        (1, 6): root(lambda I: ax(1.8, 5) - ax(300 * I * 2e-4, 5), 1, 99), (1, 7): 100 * root(lambda x: ax(1, .1) - eq(4, x), .05, .5), (1, 9): 100 * 6.9e-3 / (3e27 * 2e-6 * 4.6e-23),
        (2, 0): 10 * sqrt(abs(1 - root(lambda b: sqrt(1 + b) - 2, 0, 9))), (2, 1): 1.5 * period(32, 8) / period(1, 1), (2, 2): 1e3 * integ(lambda r: .24 * force((1., 0.), (0., 0.), (1., 0.), (r, 0.), 0) / force((1., 0.), (0., 0.), (1., 0.), (.04, 0.), 0), .04, .08, 400),
        (2, 3): size((1.4 * 12 / 28, 1.4 * (10 - 6) / 28)), (2, 4): 2 * root(lambda x: math.tanh(math.atanh(.8) / 1.5 * x) - .8, 0, 9), (2, 5): 1500 * mu0 * (400 * .3 - 200 * .1) / .5, (2, 7): 24 * pull(1.5e-5, 1e-6, 1.5, 15) / pull(1e-5, 1e-6, 1, 10),
        (2, 8): 100 * root(lambda d: U((0., 1.), (0., 0.), (0., -1.), (d, 0.)) - U((1., 0.), (0., 0.), (1., 0.), (.05, 0.)), .01, .2), (2, 9): 2 * pi / letgo(2e-5, 1e-3, pi / 2),
        (3, 0): deg(math.atan2(*carried(.2, 45))), (3, 1): ph0, (3, 2): 100 * root(lambda r: carried(r, 180 - ph0)[1], .1, .5), (3, 3): (300 / 200) * 1 / (1 - .0039 * 100),
        (3, 4): 100 * sqrt(2 / .9e-3 * integ(lambda r: 2.0e-4 * grad2(r) / grad2(.04), .04, .08, 2000)), (3, 7): swing2(), (3, 8): 1e3 * bob(root(lambda r: force((1., 0.), O2, (-1., 0.), (r, 0.), 0) / force((1., 0.), O2, (-1., 0.), (.03, 0.), 0) - 50 / 20, .01, .03))}
def expo(f, a=.5, b=1.): return math.log(abs(f(b) / f(a))) / math.log(b / a)
wire = lambda r: 2e-7 / r; X, Y, O, Q = (1., 0.), (0., 1.), (0., 0.), (.1, 0.)
tQ, tP = turnz(Y, B(X, O, Q)), turnz(X, B(Y, Q, O)); fQ = tuple(force(X, O, Y, Q, i) for i in (0, 1))
pl = lambda chi, s, k=1.: pull(chi, 1e-6, s * k, s * k * 10)
FACTS = {(0, 1): ax(1, .1) > 0 and eq(1, .1) > 0 and B((1., 0.), O, (0., .1))[0] < 0, (0, 5): pl(-1e-5, 1) < 0 and pl(-1e-5, -1) < 0, (1, 8): pl(-1, 1) < 0 and pl(-1, -1) < 0,
         (1, 2): force((-1., 0.), O, (1., 0.), Q, 0) > 0, (2, 6): pl(1e-5, 1) > 0 and pl(1e-5, -1) > 0 and pl(-1e-5, -1) < 0 and same(pl(-1e-5, 1, 2) / pl(-1e-5, 1), 4),
         (3, 6): [round(2 * expo(g)) / 2 for g in (lambda r: force(X, O, X, (r, 0.), 0), lambda r: turnz(Y, B(X, O, (r, 0.))), lambda r: (wire(r + 1e-5) - wire(r - 1e-5)) / 2e-5, lambda r: 1 / sqrt(wire(r)))] == [-4, -3, -2, .5],
         (3, 9): same(tQ / tP, 2) and tQ * tP > 0 and abs(fQ[0]) < 1e-3 * abs(fQ[1]) and same(fQ[1] * .1, -(tQ + tP))}
WORDS = {(0, 0), (0, 4), (0, 8), (0, 9), (1, 3), (1, 5), (3, 5)}

nums = 0
for i, lev in enumerate(TESTS):
    for j, q in enumerate(lev["q"]):
        if "n" in q:
            nums += 1; tol = max(q.get("tol", 0), 4e-3 * abs(q["n"]))
            if (i, j) not in WANT: bad.append(f"test {i+1}.{j+1} not recomputed")
            elif abs(WANT[i, j] - q["n"]) > tol: bad.append(f"test {i+1}.{j+1}: worked out {WANT[i, j]}, key {q['n']}")
        elif (i, j) in FACTS:
            if not FACTS[i, j]: bad.append(f"test {i+1}.{j+1}: the fact behind the answer fails")
        elif (i, j) not in WORDS: bad.append(f"test {i+1}.{j+1} not covered")
print(f"class 12 physics Ch 5: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
