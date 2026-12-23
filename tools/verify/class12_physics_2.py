"""Recompute every numerical answer in class 12 physics Ch 2 (notes and tests).   .venv/bin/python tools/verify/class12_physics_2.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here potentials come from summing the field along a path or from adding small pieces of charge, energies from adding the
energy density shell by shell, capacitor networks from solving for the potentials of the islands, and motions are followed in small steps."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "2.electrostatic-potential-and-capacitance"
NOTES = open(os.path.join(ROOT, f"content/class12/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class12/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi = math.sqrt, math.pi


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
    for _ in range(200): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def integ(f, a, b, n=20000): h = (b - a) / n; return sum(f(a + (i + .5) * h) for i in range(n)) * h

g, k, e, me, mp, eps = 9.8, 9e9, 1.6e-19, 9.11e-31, 1.67e-27, 8.85e-12
cos, sin, rad, deg, hyp = math.cos, math.sin, math.radians, math.degrees, math.hypot
def V(ch, p): return sum(k * q / math.dist(c, p) for q, c in ch)      # charges [(q, (x, y, z))]
def Ef(ch, p): return [sum(k * q * (p[i] - c[i]) / math.dist(c, p) ** 3 for q, c in ch) for i in range(3)]
def slope(f, x, h=1e-5): return (f(x + h) - f(x - h)) / 2 / h
def energy(ch): return sum(k * a[0] * b[0] / math.dist(a[1], b[1]) for i, a in enumerate(ch) for b in ch[:i])
def far(f, R, n=40000): return integ(lambda u: f(1 / u) / u ** 2, 0, 1 / R, n)      # integral of f from R to infinity
def solve(A, b):
    n = len(b); M = [r[:] + [x] for r, x in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i: f = M[r][i] / M[i][i]; M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
def net(caps, fixed, start={}):
    """Potentials of all points: caps [(a, b, C)], fixed {point: volt}, start {island: charge}."""
    pts = [p for p in dict.fromkeys(x for c in caps for x in c[:2]) if p not in fixed]; A = [[0.] * len(pts) for _ in pts]; b = [float(start.get(p, 0)) for p in pts]
    for a, c, C in caps:
        for x, y in ((a, c), (c, a)):
            if x in pts:
                i = pts.index(x); A[i][i] += C
                if y in pts: A[i][pts.index(y)] -= C
                else: b[i] += C * fixed[y]
    return {**fixed, **dict(zip(pts, solve(A, b)))}
def total(caps, a="A", b="B"): v = net(caps, {a: 1., b: 0.}); return sum(C * (v[a] - v[y if x == a else x]) for x, y, C in caps if a in (x, y))
def layers(parts, A=1.): return total([(("A" if i == 0 else i), ("B" if i == len(parts) - 1 else i + 1), K * eps * A / d) for i, (d, K) in enumerate(parts)])      # one capacitor for each layer
def share(C1, V1, C2, V2): v = net([("x", "0", C1), ("x", "0", C2)], {"0": 0.}, {"x": C1 * V1 + C2 * V2})["x"]; return v, C1 * V1 ** 2 / 2 + C2 * V2 ** 2 / 2 - (C1 + C2) * v * v / 2
def field_energy(q, r1, r2): return integ(lambda r: eps / 2 * (k * q / r / r) ** 2 * 4 * pi * r * r, r1, r2) if r2 else far(lambda r: eps / 2 * (k * q / r / r) ** 2 * 4 * pi * r * r, r1)
def drive(acc, x, v, dt, stop):
    """Follow a motion in small steps until stop(x, v)."""
    t = 0.
    while not stop(x, v): h = v + acc(x) * dt / 2; x += h * dt; v = h + acc(x) * dt / 2; t += dt
    return x, v, t
O = (0, 0, 0); kk = 4 * pi * eps * k      # 1.0009, because the notes round k and epsilon_0
# ---- 2.1 to 2.5
ck(far(lambda x: k * 4e-7 / x / x, .09), 4e4, r"\mathbf{4\times10^4\ V}"); ck(2e-9 * V([(4e-7, O)], (.09, 0, 0)), 8e-5, r"\mathbf{8\times10^{-5}\ J}")
pr = [(3e-8, O), (-2e-8, (.15, 0, 0))]; on = lambda ch: lambda x: V(ch, (x, 0, 0))
ck(100 * root(on(pr), .01, .14), 9, r"$x = \mathbf{9\ cm}$"); ck(100 * root(on(pr), .16, 3), 45, r"$x = \mathbf{45\ cm}$"); says(all(on(pr)(-x) > 0 for x in (.001, .1, 1, 50)), "so its part always wins. No point."); says(Ef(pr, (.09, 0, 0))[0] > 1e4, "both fields point the same way, towards the negative charge")
dip = lambda p, a=1e-5: [(p / 2 / a, (a, 0, 0)), (-p / 2 / a, (-a, 0, 0))]; at = lambda r, t: (r * cos(rad(t)), r * sin(rad(t)), 0)
ck(V(dip(4e-9), at(.3, 60)), 200, r"\mathbf{200\ V}", 1e-3); ck(V(dip(4e-9), at(.3, 240)), -200, r"$V = \mathbf{-200\ V}$", 1e-3); says(abs(V(dip(1.), at(.1, 90))) < 1e-2, "This holds at **every** distance, not only far away.")
lg = lambda f: math.log(f(2.) / f(1.)) / math.log(2); says(same(lg(lambda r: V(dip(1.), (r, 0, 0))), -2) and same(lg(lambda r: Ef(dip(1.), (r, 0, 0))[0]), -3), r"$V\propto\dfrac1{r^2}$, $E\propto\dfrac1{r^3}$")
ck(-5e-9 * (60 + 20), -4e-7, r"\mathbf{-4\times10^{-7}\ J}"); sq = [(6e-9, (0, 0, 0)), (6e-9, (.2, 0, 0)), (6e-9, (0, .2, 0))]; ck(V(sq, (.2, .2, 0)), 731, r"\mathbf{731\ V}", 1e-3); ck(V(sq, (.1, .1, 0)), 1150, r"\mathbf{1.15\times10^3\ V}", .005)
ck(36 * V(dip(1.), (3, 0, 0)) / V(dip(1.), (1, 0, 0)), 4, r"\mathbf{4\ V}"); q = root(lambda q: far(lambda x: k * q / x / x, .05) - 900, 0, 1); ck(q * 1e9, 5, r"\mathbf{5\ nC}"); ck(V([(q, O)], (.15, 0, 0)), 300, r"\mathbf{300\ V}")
S4 = lambda qs: [(q, c) for q, c in zip(qs, ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)))]; M = (.5, .5, 0); ab = lambda ch, p: hyp(*Ef(ch, p))
says(abs(V(S4((1, -1, 1, -1)), M)) < 1 and ab(S4((1, -1, 1, -1)), M) < 1 and abs(V(S4((1, 1, -1, -1)), M)) < 1 < ab(S4((1, 1, -1, -1)), M), r"$V$ is still zero, yet now all four fields point towards the negative side")
# ---- 2.6 to 2.8
U = lambda ch, q, x: q * V(ch, (x, 0, 0)); P, N = [(1e-6, O)], [(-1e-6, O)]
says(U(P, 1, 1) > U(P, 1, 2) and U(N, 1, 2) > U(N, 1, 1), r"$V_P-V_Q$ is **positive**"); says(U(P, -1, 2) > U(P, -1, 1) and U(N, -1, 1) > U(N, -1, 2), r"$V_A<V_B$ gives $U_A>U_B$: **positive**"); says(U(P, 1, 2) - U(P, 1, 1) < 0, r"$W_{\text{field}} = q(V_Q-V_P)$ with $q>0$: **negative**")
ck(-energy(S4((1, -1, 1, -1))) / k, 4 - sqrt(2), r"\boldsymbol{-\dfrac{kq^2}{d}\,(4-\sqrt2)}", 1e-9); pp = [(7e-6, (-.09, 0, 0)), (-2e-6, (.09, 0, 0))]; ck(energy(pp), -.7, r"\mathbf{-0.7\ J}"); vo = far(lambda r: 9e5 / r / r, .09); ck(vo, 1e7, r"= 10^7\ \text{V}$"); ck(5e-6 * vo + energy(pp), 49.3, r"\mathbf{49.3\ J}")
says(same(integ(lambda t: sin(t), rad(20), rad(75)), cos(rad(20)) - cos(rad(75))), r"= pE(\cos\theta_0-\cos\theta)$$"); ck(6e23 * 1e-29 * 1e6 * integ(sin, 0, rad(60)), 3, r"\mathbf{3\ J}")
ck(-slope(lambda x: 40 - 8 * x, 2), 8, r"\mathbf{+8\ V\,m^{-1}}"); ck(500 * .05 * cos(math.atan2(4, 3)), 15, r"\mathbf{15\ V}"); tri = [(2e-6, O), (2e-6, (.3, 0, 0)), (2e-6, (.15, .15 * sqrt(3), 0))]; ck(energy(tri), .36, r"\mathbf{0.36\ J}"); ck(energy(tri) - energy(tri[:2]), .24, r"\mathbf{0.24\ J}")
ck(2 * 5000, 10000, r"\mathbf{10\,000\ eV}"); ck(2 * e * 5000, 1.6e-15, r"\mathbf{1.6\times10^{-15}\ J}"); ck(2e-3 * integ(sin, 0, pi / 2), 2e-3, r"\mathbf{2\times10^{-3}\ J}"); ck(5e-8 * 4e4 * integ(sin, 0, pi), 4e-3, r"\mathbf{4\times10^{-3}\ J}"); ck(sqrt(1836), 43, r"\mathbf{43}$ **times faster**")
# ---- 2.10 to 2.13
Kx, X = 3.7, 2.7; Ei = root(lambda E: 1 - X * E - E, 0, 1); says(same(1 / Ei, 1 + X) and same(X * Ei, 1 - 1 / Kx), r"K = 1+\chi_e,\qquad\sigma_p = \sigma\left(1-\frac1K\right)")
ck(3e6 * 1e-3, 3000, r"$3000\ \text{V}$ for a gap"); ck(eps / 1e-3 * 1e9, 8.85, r"= 8.85\ \text{nF}$"); ck(1e-2 / eps, 1e9, r"\approx10^9\ \text{m}^2", .14); says(sqrt(1e-2 / eps) > 3e4, r"more than $30\ \text{km}$")
ck(layers([(.25, 1), (.75, Kx)]) / layers([(1, 1)]), 4 * Kx / (Kx + 3), r"\boldsymbol{\dfrac{4K}{K+3}\,C_0}", 1e-9)
c4 = [("A", 1, 10.), (1, 2, 10.), (2, "B", 10.), ("A", "B", 10.)]; ck(total(c4), 13.3, r"\mathbf{13.3\ \mu F}"); v = net(c4, {"A": 500., "B": 0.}); ck(1e-5 * (v["A"] - v[1]), 1.7e-3, r"\mathbf{1.7\times10^{-3}\ C}"); ck(1e-5 * 500, 5e-3, r"\mathbf{5.0\times10^{-3}\ C}")
ck(integ(lambda q: q / 9e-10, 0, 9e-8), 4.5e-6, r"\mathbf{4.5\times10^{-6}\ J}"); ck(4.5e-6 - share(9e-10, 100, 9e-10, 0)[1], 2.25e-6, r"\mathbf{2.25\times10^{-6}\ J}"); says(same(share(2, 9, 5, 4)[1], .5 * 10 / 7 * 25), r"\frac12\,\frac{C_1C_2}{C_1+C_2}\,(V_1-V_2)^2")
C = eps * .02 / 2e-3; ck(C * 1e12, 88.5, r"\mathbf{88.5\ pF}"); ck(C * 6000, 5.3e-7, r"\mathbf{5.3\times10^{-7}\ C}"); v = net([("A", 1, 4.), (1, "B", 12.)], {"A": 80., "B": 0.}); ck(4 * (80 - v[1]), 240, r"\mathbf{240\ \mu C}"); ck(80 - v[1], 60, r"\mathbf{60\ V}"); ck(v[1], 20, r"\mathbf{20\ V}")
v = net([("A", 1, 6.), (1, "B", 3.)], {"A": 9., "B": 0.}); q1 = 6 * (9 - v[1]); ck(q1, 18, r"\mathbf{18\ \mu C}"); w = net([(1, "B", 3.), (1, "B", 3.)], {"B": 0.}, {1: 3 * v[1]}); ck(3 * w[1], 9, r"\mathbf{9\ \mu C}"); ck(4 * 2.5 * 2 / 2.5, 8, r"\mathbf{8\ \mu C}")
qt = 4 * pi * 5; ck(qt / 3 / (4 * pi), 5 / 3, r"\boldsymbol{\dfrac53\sigma}", 1e-9); ck(qt * 2 / 3 / (16 * pi), 5 / 6, r"\boldsymbol{\dfrac56\sigma}", 1e-9)
# ---- Going further
ringV = lambda R, z, n=720: V([(1 / n, (R * cos(2 * pi * i / n), R * sin(2 * pi * i / n), 0)) for i in range(n)], (0, 0, z)); says(same(ringV(2., 3.), k / sqrt(13)) and same(-slope(lambda z: ringV(2., z), 3.), 3 * k / 13 ** 1.5), r"\dfrac{kQz}{(R^2+z^2)^{3/2}}$")
solid = lambda r: far(lambda x: k / x / x, 1.) + integ(lambda x: k * (x ** 3) / x / x, r, 1.); says(same(solid(.4), k * (3 - .16) / 2) and same(solid(0), 1.5 * k), r"$\dfrac32$ times the value on the surface"); says(same(integ(lambda r: 2 * k / r, 2, 7), 2 * k * math.log(3.5)), r"2k\lambda\ln\frac{r_2}{r_1}")
F = lambda x, y: 5 * x * x - 3 * x * y + 4 * y; ex, ey = -slope(lambda x: F(x, 2), 1), -slope(lambda y: F(1, y), 2); says(same(ex, -4) and same(ey, -1), r"\mathbf{(-4\hat i-\hat j)\ V\,m^{-1}}"); ck(hyp(ex, ey), 4.1, r"= 4.1\ \text{V m}^{-1}$"); ck(2 * (F(0, 0) - F(1, 2)), -14, r"\mathbf{-14\ \mu J}")
def shellV(sh, r): return far(lambda x: k * sum(q for R, q in sh if R < x) / x / x, max(R for R, q in sh)) + integ(lambda x: k * sum(q for R, q in sh if R < x) / x / x, r, max(R for R, q in sh))      # field summed from infinity to r
ck(shellV([(.1, 2e-9), (.3, 6e-9)], .1), 360, r"\mathbf{360\ V}", 1e-3); ck(shellV([(.1, 2e-9), (.3, 6e-9)], .3), 240, r"\mathbf{240\ V}", 1e-3); ck(root(lambda q: shellV([(.1, q * 1e-9), (.3, 6e-9)], .1), -9, 9) - 2, -4, r"\mathbf{-4\ nC}")
out = field_energy(4e-8, .06, None); ck((field_energy(4e-8, .02, .03) + out), 2.4e-4, r"\mathbf{2.4\times10^{-4}\ J}"); ck(field_energy(4e-8, .02, .03), 1.2e-4, r"Heat: $\mathbf{1.2\times10^{-4}\ J}$")
def meet(d0=2e-11):      # both particles followed step by step; the start is 100 times farther away than the smallest distance
    m, M, xp, xa, vp, va, d = mp, 4 * mp, -d0, 0., 2e6, 0., d0; small = d0
    while d < d0 * 1.0001 and not (small < d0 / 50 and d > d0 / 1.01):
        dt = 2e-4 * d / 2e6; f = k * 2 * e * e / d ** 2; vp -= f / m * dt / 2; va += f / M * dt / 2; xp += vp * dt; xa += va * dt; d = xa - xp; f = k * 2 * e * e / d ** 2; vp -= f / m * dt / 2; va += f / M * dt / 2; small = min(small, d)
    return small, vp, va
a, b, c = meet(); ck(a, 1.7e-13, r"\mathbf{1.7\times10^{-13}\ m}"); ck(b, -1.2e6, r"\mathbf{-1.2\times10^6\ m\,s^{-1}}", .01); ck(c, .8e6, r"\mathbf{+0.8\times10^6\ m\,s^{-1}}", .01)
ck(layers([(6e-3, 1)], .01) * 1e12, 14.75, r"\mathbf{14.75\ pF}"); ck(layers([(1e-3, 1), (2e-3, 1e12), (2e-3, 4), (1e-3, 1)], .01) * 1e12, 35.4, r"\mathbf{35.4\ pF}")
# four faces a, b, c, d: a + b = Q1, c + d = Q2, no field in either metal
fa = solve([[1, 1, 0, 0], [0, 0, 1, 1], [1, -1, -1, -1], [1, 1, 1, -1]], [5.31, -1.77, 0, 0]); ck(fa[1], 3.54, r"\pm3.54\ \text{nC}$"); ck(fa[0], 1.77, r"= 1.77\ \text{nC}$ each"); vv = fa[1] * 1e-9 / .01 / eps * 1e-3; ck(vv, 40, r"\mathbf{40\ V}"); ck(eps / 2 * (vv / 1e-3) ** 2 * .01 * 1e-3, 7.1e-8, r"\mathbf{7.1\times10^{-8}\ J}")
br = lambda c: [("A", "P", 2.), ("P", "B", 4.), ("A", "Q", 3.), ("Q", "B", c), ("P", "Q", 5.)]; ck(total(br(6.)), 3.33, r"\mathbf{3.33\ \mu F}"); v = net(br(1.), {"A": 44., "B": 0.}); ck(v["P"], 19.6, r"\mathbf{19.6\ V}"); ck(v["Q"], 25.6, r"\mathbf{25.6\ V}")
v = net([("+", 1, 3.), (1, "0", 6.)], {"+": 30., "0": 0.}, {1: -60.}); a, b = 3 * (30 - v[1]), 6 * v[1]; ck(a, 80, r"$\mathbf{80\ \mu C}$ on"); ck(b, 20, r"$\mathbf{20\ \mu C}$ on"); ck(30 * b - (a * a - 3600) / 6 - b * b / 12, 100, r"\mathbf{100\ \mu J}")
says(same(slope(lambda d: 9e-18 / 2 / layers([(d, 1)], .01), 1e-3, 1e-5), 9e-18 / 2 / eps / .01), r"F = \frac{Q^2}{2\varepsilon_0A} = \frac12\varepsilon_0E^2A"); cx = lambda x: (eps * .1 / 2e-3) * (x * 4 + .2 - x); Fb = lambda x: 5e4 * slope(cx, x); qf = cx(.05) * sqrt(1e5); says(same(-slope(lambda x: qf ** 2 / 2 / cx(x), .05), Fb(.05), 1e-6), "With the battery off, the same formula holds with the voltage of that moment.")
hh = lambda h: -.5 * eps * 1.1 * h * 1500 ** 2 / 1e-3 + 900 * g * 1e-3 * h * h / 2; ck(root(lambda h: slope(hh, h, 1e-7), 1e-6, 1e-2) * 1e3, 1.2, r"\mathbf{1.2\ mm}"); ck(1500 / 1e-3, 1.5e6, r"1.5\times10^6\ \text{V m}^{-1}$")
says(same(field_energy(1., 1., None) * 1, k / 2 * kk), r"U = \frac{Q^2}{2C} = \frac{kQ^2}{2R}"); says(same(integ(lambda x: k * x ** 3 / x * 3 * x * x, 0, 1), .6 * k), r"\dfrac35\dfrac{kQ^2}{R}")
k1, k2, d1, d2 = 2., 7., 3., 1.5; ck((d1 + d2) * layers([(d1, k1), (d2, k2)]) / eps, k1 * k2 * (d1 + d2) / (k2 * d1 + k1 * d2), r"\boldsymbol{\dfrac{k_1k_2(d_1+d_2)}{k_2d_1+k_1d_2}}", 1e-9)
says(same(slope(lambda z: -slope(lambda t: -ringV(1., t), z, 1e-3), 0, 1e-3), -k, 1e-3), r"like a spring with the constant $\dfrac{kQq}{R^3}$"); says(same(integ(lambda s: 2 * k * s / hyp(s, .7), 0, 1), 2 * k * (hyp(1, .7) - .7)), r"\boldsymbol{\dfrac{2kQ}{R^2}\left(\sqrt{R^2+z^2}-|z|\right)}")
rr = 1.3 * math.exp(-2 * pi * eps * (5 - 9) / 2e-10); says(same(integ(lambda x: 2e-10 / (2 * pi * eps * x), 1.3, rr), 9 - 5), r"\boldsymbol{r = r_0\,e^{-2\pi\varepsilon_0(V-V_0)/\lambda}}")
two = [(2., (0, 0, 1)), (-1., (0, 0, -1))]; says(all(abs(V(two, (4 / 3 * sin(t), 0, -5 / 3 + 4 / 3 * cos(t)))) < 1e-3 * k for t in (0, .5, 1.2, 2, 3)), r"$z_0 = -\tfrac53d$ and the radius $\tfrac43d$"); um = lambda x: V([(-1., (1, 0, 0)), (-1., (-1, 0, 0))], (x, 0, 0)); says(same(um(.3), -2 * k / .91) and um(.1) < um(0) > um(-.1), r"\boldsymbol{-\dfrac{2kq^2d}{d^2-x^2}}")
quark = lambda a, b, c: energy([(a * e / 3, O), (b * e / 3, (1e-15, 0, 0)), (c * e / 3, (5e-16, 5e-16 * sqrt(3), 0))]) / e / 1e6; ck(quark(2, -1, -1), -.48, r"\mathbf{-0.48\ MeV}"); ck(-quark(2, -1, -1) / 939, 5e-4, r"\mathbf{5\times10^{-4}}", .03); says(abs(quark(2, 2, -1)) < 1e-9, r"The energy is $\mathbf0$.")
ck(root(lambda v: v + 2 * v * v - 78, 0, 78), 6, r"\mathbf{6\ V}"); lift = root(lambda v: eps / 2 * (v / .01) ** 2 * pi * 4e-6 - 1e-6 * g, 0, 1e6); ck(lift, .01 / .002 * sqrt(2 * 1e-6 * g / pi / eps), r"\boldsymbol{\dfrac dr\sqrt{\dfrac{2mg}{\pi\varepsilon_0}}}", 1e-9)
drop = lambda parts: (lambda R, Q: Q / R)(root(lambda R: R ** 3 - sum(r ** 3 for r, v in parts), 0, 99), sum(r * v for r, v in parts)); ck(drop([(1, 5)] * 8), 20, r"= \mathbf{20\ V}$"); ck(drop([(1, 5)] * 8) / 5, 4, r"= \mathbf4$")
says(same(shellV([(1e-9, 1.), (2., -1.), (3., 1.)], 1.), k * (1 - 1 / 2 + 1 / 3), 1e-3), r"\boldsymbol{kq\left(\dfrac1r-\dfrac1a+\dfrac1b\right)}"); dU = (20 - 60) * 1e-12 * 1e4 / 2; dq = 40e-12 * 100 * 100; ck(dq, 4e-7, r"\mathbf{4\times10^{-7}\ J}$ go back"); ck(dU + dq, 2e-7, r"\mathbf{+2\times10^{-7}\ J}")
# ---- exercises
pr = [(5e-8, O), (-3e-8, (.16, 0, 0))]; ck(100 * root(on(pr), .01, .15), 10, r"\mathbf{10\ cm}"); ck(100 * root(on(pr), .17, 5), 40, r"\mathbf{40\ cm}"); ck(V([(5e-6, at(.1, 60 * i)) for i in range(6)], O), 2.7e6, r"\mathbf{2.7\times10^6\ V}")
v = Ef([(2e-6, (0, 0, 0)), (-2e-6, (.06, 0, 0))], (.03, .05, 0)); says(v[0] > 0 and abs(v[1]) < 1e-3 * v[0], "in the direction from A to B**"); ck(k * 1.6e-7 / .0144, 1e5, r"\mathbf{10^5\ N\,C^{-1}}"); ck(k * 1.6e-7 / .0324, 4.4e4, r"\mathbf{4.4\times10^4\ N\,C^{-1}}")
ck(8 * layers([(.5, 6)]) / layers([(1, 1)]), 96, r"\mathbf{96\ pF}"); s3 = [("A", 1, 9.), (1, 2, 9.), (2, "B", 9.)]; ck(total(s3), 3, r"\mathbf{3\ pF}"); ck(120 - net(s3, {"A": 120., "B": 0.})[1], 40, r"\mathbf{40\ V}$ on each"); ck(total([("A", "B", c) for c in (2., 3., 4.)]), 9, r"\mathbf{9\ pF}"); ck(3e-10, 3e-10, r"\mathbf{3\times10^{-10}}$ and $\mathbf{4\times10^{-10}\ C}$")
C = layers([(3e-3, 1)], 6e-3); ck(C * 1e12, 18, r"\approx\mathbf{18\ pF}$", .02); ck(C * 100, 1.8e-9, r"\approx\mathbf{1.8\times10^{-9}\ C}"); C6 = layers([(3e-3, 6)], 6e-3); ck(C6 * 1e12, 106, r"\mathbf{106\ pF}"); ck(C6 * 100, 1.06e-8, r"\mathbf{1.06\times10^{-8}\ C}"); ck(C * 100 / C6, 16.7, r"\mathbf{16.7\ V}")
ck(integ(lambda q: q / 12e-12, 0, 6e-10), 1.5e-8, r"\mathbf{1.5\times10^{-8}\ J}"); ck(share(6e-10, 200, 6e-10, 0)[1], 6e-6, r"\mathbf{6\times10^{-6}\ J}")
# ---- tests
Vt = lambda x, y: x * x + 2 * y * y - x * y - 14 * y
def rest():      # walk downhill to the place without a force
    x = y = 0.
    for _ in range(4000): x, y = x - .05 * slope(lambda t: Vt(t, y), x), y - .05 * slope(lambda t: Vt(x, t), y)
    return hyp(x, y)
def pump(n):
    v = 0.; heat = 0.
    for _ in range(n): heat += 0; v0 = net([("x", "0", 2.), ("x", "0", 10.)], {"0": 0.}, {"x": 120 + 10 * v})["x"]; heat += .5 * 2 * (60 - PREV[0]) ** 2 + share(2, 60, 10, v)[1]; PREV[0] = v0; v = v0
    return v, heat / 1000
def cycles(n): PREV[0] = 0.; return pump(n)
PREV = [0.]
def bead():      # the angle from the top; speed followed in small steps
    R, m, c, a, w, top = .5, 5e-4, k * 4e-14, 1e-4, 0., 0.; dt = 1e-5
    def acc(a): s = 2 * R * cos(a / 2); return (m * g * sin(a) - c / s ** 2 * sin(a / 2)) / m / R
    while a < 3.1 and w >= 0: h = w + acc(a) * dt / 2; a += h * dt; w = h + acc(a) * dt / 2; top = max(top, w * R)
    return top
def through():
    kq, m, R = k * 1e-11, .02, .5; f = lambda x: -kq / m * (x / R ** 3 if abs(x) < R else x / abs(x) ** 3)
    _, v1, t1 = drive(f, 1., 0., 1e-6, lambda x, v: x <= .5); _, _, t2 = drive(f, .5, v1, 1e-6, lambda x, v: x <= -.5); return t2
box = {"s": lambda c: [("A", 1, c), (1, 2, c), (2, "B", c)], "m": lambda c: [("A", 1, c), (1, "B", c), (1, "B", c)], "t": lambda c: [("A", 1, c), (1, "B", c), ("A", "B", c)]}
def boxes():      # all ways to join three equal ones and to short any one of them
    hit = set()
    for f in box.values():
        c = root(lambda c: total(f(c)) - 4, .1, 99); caps = f(c)
        for i in range(3):
            w = caps[:]; w[i] = (*w[i][:2], 1e9)
            if same(total(w), 12, 1e-3): hit.add(round(c, 6))
    assert len(hit) == 1; return hit.pop()
st = [("O", "a", 2.), ("O", "b", 3.), ("O", "c", 5.)]; v1, v2 = net(st, {"a": 30., "b": 10., "c": -6.}, {"O": 40.}), net(st, {"a": 30., "b": 10., "c": 0.}, {"O": 40.})
v36 = net([("A", 1, 3.), (1, "B", 2.), (1, "B", 4.)], {"A": 36., "B": 0.}); inner = root(lambda q: shellV([(.05, q * 1e-9), (.15, 4e-9)], .05) - 600, -50, 50); vol = lambda V0, d: .2 / (eps / 2 * (V0 / d) ** 2)
cyc = next(n for n in range(1, 99) if cycles(n)[0] > 45)
WANT = {(0, 0): 4 * (35 + 15) + 4 * (10 - 35), (0, 1): 1e9 * root(lambda q: V([(q, O)], (.2, 0, 0)) - 90, 0, 1), (0, 5): 800 * integ(lambda s: cos(rad(60)), 0, .05), (0, 6): 12 / 3 * 8, (0, 7): 12 * layers([(1, 5)], .5) / layers([(1, 1)], 1.),
        (1, 0): root(lambda q: V([(8., (0, .4, 0)), (q, (.3, 0, 0))], O), -99, 0), (1, 1): root(lambda t: V(dip(1.), at(5., t)) / V(dip(1.), at(5., 0)) - .4, 0, 90), (1, 2): root(lambda v: .04 * v + .12 * v - .04 * 600, 0, 999), (1, 4): 4 * v36[1], (1, 5): max(60 / .02, 60 / .01), (1, 6): 300 + 40 - 190, (1, 8): energy([(4e-6, O), (6e-6, (.1, 0, 0))]) - energy([(4e-6, O), (6e-6, (.4, 0, 0))]),
        (2, 0): rest(), (2, 1): inner, (2, 2): 240 * layers([(4., 1)]) / layers([(.4, 1), (1., 1e12), (.6, 1), (2., 5)]), (2, 3): drop([(1, 60), (2, 30)]), (2, 4): share(2, 30, 3, -10)[1], (2, 5): boxes(), (2, 6): drive(lambda x: k * 6e-12 / x / x / .005, .3, 0., 1e-6, lambda x, v: x >= .9)[1],
        (2, 7): root(lambda E: 3e-9 * integ(lambda r: E * r / .2, 0, .2) - 6e-6, 0, 1e6) / 1e3, (2, 8): 1e3 * vol(3000, 1e-3), (3, 0): cycles(3)[0], (3, 1): cyc, (3, 2): cycles(400)[1], (3, 4): bead(), (3, 5): (integ(lambda q: q / 10, 400, 1200) - 40 * 800) / 1e3, (3, 7): through(), (3, 9): 5 * (0 - v2["O"]) - 5 * (-6 - v1["O"])}
b1 = root(lambda q: shellV([(.03, q), (.06, -q), (.12, q - 12)], .03), -20, 20); sh = shellV([(.03, 4e-9), (.06, -4e-9), (.12, -8e-9)], .12)
Ud = lambda r, s=1: 2e-6 * V(dip(s * 5e-9, 1e-6), (-r, 0, 0)); half = [(1 / 200, at(1., 180 * (i + .5) / 200)) for i in range(200)]; S = [(2., (2, 0, 0)), (-1., (-1, 0, 0))]
img = lambda d=3.: k / d      # neutral ball: its own charges are all at the distance R from the centre and add up to zero
c0 = lambda K, d: layers([(d, K)]); U0 = .5 * c0(1, 1); q0 = c0(1, 1); fin = [.5 * c0(2, 1) / U0, q0 ** 2 / 2 / c0(2, 1) / U0, .5 * c0(1, 4) / U0, q0 ** 2 / 2 / c0(1, 4) / U0]
FACTS = {(0, 4): abs(V(dip(1.), at(.3, 90))) < 1e-2, (0, 8): [.5 * c * v * v for c, v in ((2, 30), (1, 40), (8, 10))] == [900, 800, 400], (0, 9): same(integ(sin, 0, rad(120)), 1.5), (1, 3): same(c0(2, 2), c0(1, 1)) and same((1 / c0(2, 2)) / 2, (1 / c0(1, 1)) / 2),
         (2, 9): all(same(a, b) for a, b in zip(fin, (2, .5, .25, 4))), (3, 3): same(b1, 4) and same(sh, -600), (3, 6): same(slope(Ud, .3, 1e-4), 6.7e-3, .01) and same(Ud(.3, -1) - Ud(.3), 2e-3) and same(V(dip(5e-9, 1e-6), (-.3, 0, 0)), -500) and same(Ud(.6) - Ud(.3), .75e-3),
         (3, 8): V(half, O) > .9 * k and ab(half, O) > .5 * k and abs(V(S4((1, -1, 1, -1)), M)) < 1 and ab(S4((1, -1, 1, -1)), M) < 1 and img() > 0 and abs(V(S, O)) < 1 < Ef(S, O)[0] * -1}
WORDS = {(0, 2), (0, 3), (1, 7), (1, 9)}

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
print(f"class 12 physics Ch 2: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
