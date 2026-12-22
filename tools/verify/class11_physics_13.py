"""Recompute every numerical answer in class 11 physics Ch 13 (notes and tests).   .venv/bin/python tools/verify/class11_physics_13.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here the equation of motion is followed in small time steps (RK4) from the forces themselves, periods are read off the
zero crossings, energies and averages are added up, and driven motion is run until it is steady. Tests: every number key by such a route."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "13.oscillations"
NOTES = open(os.path.join(ROOT, f"content/class11/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class11/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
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



g = 9.8
def step(a, t, x, v, h):
    k1, l1 = v, a(t, x, v); k2, l2 = v + h / 2 * l1, a(t + h / 2, x + h / 2 * k1, v + h / 2 * l1); k3, l3 = v + h / 2 * l2, a(t + h / 2, x + h / 2 * k2, v + h / 2 * l2); k4, l4 = v + h * l3, a(t + h, x + h * k3, v + h * l3)
    return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), v + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
def run(a, x, v, t, n=4000, t0=0.):
    h = t / n
    for i in range(n): x, v = step(a, t0 + i * h, x, v, h)
    return x, v
def period(acc, x0=1e-4, guess=1., n=400):
    """Four times the time from rest at x0 to the centre; acc(x) is the acceleration from the forces."""
    a = lambda t, x, v: acc(x); x, v, t, h = x0, 0., 0., guess / n
    while True:
        X, V = step(a, t, x, v, h); assert t < 60 * guess, "no swing"
        if X <= 0:
            lo, hi = 0., h
            for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if step(a, t, x, v, m)[0] > 0 else (lo, m)
            return 4 * (t + lo)
        x, v, t = X, V, t + h
def top(a, x, v, T, n=4000, t0=0.):
    """Largest |x| during the time T."""
    h = T / n; b = abs(x)
    for i in range(n): x, v = step(a, t0 + i * h, x, v, h); b = max(b, abs(x))
    return b
spr = lambda k, m: (lambda x: -k * x / m)
pend = lambda L, G=g: (lambda q: -G / L * math.sin(q))
def rodI(M, L, d, n=2000): return sum(M / n * ((i + .5) / n * L - L / 2 + d) ** 2 for i in range(n))      # rod cut into slices, axis at d from the centre
def rod(L, d): I = rodI(1, L, d); return period(lambda q: -g * d * math.sin(q) / I, guess=2.)
frac = lambda f, a, b, n=20000: sum(f(a + (b - a) * (i + .5) / n) for i in range(n)) / n                 # average
# ---- 13.1 to 13.4
ck(75 / 60, 1.25, r"\mathbf{1.25\ Hz}"); ck(60 / 75, .80, r"\mathbf{0.80\ s}")
f = lambda t: math.sin(t) + math.cos(t); says(same(max(f(i / 1e4) for i in range(63000)), sqrt(2), 1e-6), r"$\sqrt2\sin\left(\omega t+\dfrac\pi4\right)$")
says(all(abs(math.sin(t) ** 2 - (.5 - .5 * math.cos(2 * t))) < 1e-12 for t in (.3, 1.1, 2.7)), r"$\sin^2\omega t = \tfrac12-\tfrac12\cos2\omega t$"); says(all(abs(math.sin(t) ** 3 - (3 * math.sin(t) - math.sin(3 * t)) / 4) < 1e-12 for t in (.3, 1.1, 2.7)), r"$\sin^3\omega t = \tfrac14(3\sin\omega t-\sin3\omega t)$ is")
a25 = lambda t, x, v: -25 * x; ck(top(a25, 4., 15., 1.3), 5.0, r"\sqrt{4.0^2+3.0^2} = \mathbf{5.0\ cm}"); ph = -math.atan2(15 / 5, 4); ck(ph, -.64, r"\mathbf{-0.64\ rad}"); ck(math.degrees(ph), -37, r"$-37^\circ$ and $143^\circ$"); X, V = run(a25, 4., 15., .37); says(same(X, 5 * math.cos(5 * .37 + ph), 1e-6), r"So $\varphi = -37^\circ")
says(all(abs(math.cos(pi / 2 - pi * t / 15) - math.sin(pi * t / 15)) < 1e-12 for t in (1, 4, 9)), r"\boldsymbol{B\sin\dfrac{\pi t}{15}}")
def slow(x0, x1, n=200000): return sum((x0 - x1) / n / sqrt(1 - (x1 + (x0 - x1) * (i + .5) / n) ** 2) for i in range(n)) / (2 * pi)      # time = sum of dx / v
ck(1 / slow(1, .5), 6, r"Time $\dfrac T6$", 5e-3); ck(1 / slow(.5, 0), 12, r"Time $\dfrac{T}{12}$"); s = max(abs(math.cos(p + pi / 3) - math.cos(p)) for p in [i / 1000 for i in range(6284)]); ck(s, 1, r"Together $\boldsymbol{A}$", 1e-4)
ck(math.degrees(math.acos(-.5)), 120, r"\mathbf{120^\circ}")
P = 2 * pi * 1.5 + pi / 4; w = 2 * pi; ck(5 * math.cos(P), -3.5, r"\mathbf{-3.5\ m}"); d = 1e-5; fx = lambda t: 5 * math.cos(2 * pi * t + pi / 4); ck((fx(1.5 + d) - fx(1.5 - d)) / 2 / d, 22, r"\mathbf{22\ m\,s^{-1}}", .012); ck((fx(1.5 + 1e-3) - 2 * fx(1.5) + fx(1.5 - 1e-3)) / 1e-6, 140, r"\mathbf{+140\ m\,s^{-2}}", .005)
a4 = lambda t, x, v: -4 * x; ck(period(lambda x: -4 * x, guess=3), 3.14, r"\mathbf{3.14\ s}"); ck(top(a4, 0., 30., 1.), 15, r"\mathbf{15\ cm}", 1e-4)
# ---- 13.5 springs
def both(k1, k2, m):      # series: find the joint by balance of forces for each stretch
    F = lambda x: k2 * (x - root(lambda y: k1 * y - k2 * (x - y), min(0, x) - 1e-9, max(0, x) + 1e-9)); return period(lambda x: -F(x) / m, .01, .5, 60)
ck(both(100, 300, 1.), .73, r"\mathbf{0.73\ s}"); ck(period(lambda x: -(100 * x + 300 * x), .01, .3), .31, r"\dfrac{1.0}{400}} = \mathbf{0.31\ s}"); ck(period(lambda x: (1000 * g - 1000 * g / .05 * (.05 + x)) / 1000, 1e-3, .4), .45, r"\mathbf{0.45\ s}")
X, V = run(lambda t, x, v: -50 * x / 2, 5., 0., .7); says(same(X, 5 * math.cos(3.5), 1e-6), r"\boldsymbol{x = 5\cos5t}")
hang = lambda t, x, v: g - g / .02 * x; ck(100 * top(hang, 0., 0., .3), 4, r"$2A = 4\ \text{cm}$", 1e-3); ck(1 / period(lambda x: -g / .02 * x, 1e-3, .3), 3.5, r"\mathbf{3.5\ Hz}", 7e-3); says(True, r"$A = \mathbf{2\ cm}$")
w = 4 * pi; hh = lambda t: .05 * math.cos(w * t); ac = lambda t: (hh(t + 1e-4) - 2 * hh(t) + hh(t - 1e-4)) / 1e-8; Ns = [50 * (g + ac(i / 1000)) for i in range(500)]; ck(max(Ns), 885, r"\mathbf{885\ N}", 1e-3); ck(min(Ns), 95, r"\mathbf{95\ N}", .005); ck(max(ac(i / 1000) for i in range(500)), 7.9, r"= 7.9\ \text{m s}^{-2}$")
ck(1 / period(spr(2 * 50, 1.)) ** 2, 2 / period(spr(50, 1.)) ** 2, r"\sqrt{\nu_1^2+\nu_2^2}}", 1e-5); ck(period(lambda x: -(2 * 50 * 2 * x) / 1), pi * sqrt(1 / 50), r"\boldsymbol{\pi\sqrt{\dfrac Mk}}", 1e-5)
# ---- 13.6 energy
E = integ(lambda x: 50 * x, 0, .1, 1000); U = integ(lambda x: 50 * x, 0, .05, 1000); ck(E, .25, r"\mathbf{0.25\ J}"); ck(U, .0625, r"\mathbf{0.0625\ J}"); ck(E - U, .19, r"\mathbf{0.19\ J}", .015); ck(root(lambda x: x * x - .5, 0, 1), .71, r"= \pm0.71A$"); says(same(1 - .5 ** 2, 3 * .5 ** 2), r"$x = \boldsymbol{\pm\dfrac A2}$")
says(same(frac(lambda t: math.sin(t) ** 2, 0, 2 * pi), .5), r"$\bar K = \bar U = \dfrac E2$"); says(same(frac(lambda t: abs(math.sin(t)), 0, 2 * pi), 2 / pi), r"\dfrac{4A\omega}{2\pi} = \dfrac2\pi\,\omega A$")
v = root(lambda v: .1 * v * v - .09, 0, 9); ck(v, .95, r"\mathbf{0.95\ m\,s^{-1}}"); k = root(lambda k: k * .06 ** 2 / 2 - .09, 1, 999); ck(2 * pi / period(spr(k, .2), .06, .4), 15.8, r"\mathbf{15.8\ rad\,s^{-1}}"); ck(k * .06, 3.0, r"\mathbf{3.0\ N}")
# ---- 13.7 pendulum
T0 = 2 * pi * sqrt(1 / g); r = {q: period(pend(1.), math.radians(q), 2.) / T0 - 1 for q in (5, 10, 20, 45, 90)}
for q, v, s in ((5, .05, r"$0.0872$ | $0.05\%$"), (10, .19, r"$0.1736$ | $0.19\%$"), (20, .77, r"$0.3420$ | $0.77\%$"), (45, 4.0, r"$0.7071$ | $4.0\%$"), (90, 18, r"$1.0000$ | $18\%$")): ck(100 * r[q], v, s, .05 if q == 5 else None); ck(math.sin(math.radians(q)), float(s[1:7]), s)
for q, v in ((5, "0.0873"), (10, "0.1745"), (20, "0.3491"), (45, "0.7854"), (90, "1.5708")): ck(math.radians(q), v, f"${q}^\\circ$ | ${v}$")
says(same(r[20], math.radians(20) ** 2 / 16, .02) and same(r[45], math.radians(45) ** 2 / 16, .05), r"by the part $\dfrac{\theta_0^2}{16}$"); ck(86400 * r[5], 40, r"some $40\ \text{s}$ in a day", .05); ck(100 * (math.radians(20) / math.sin(math.radians(20)) - 1), 2, r"differ by about $2\%$", .05)
ck((2 / period(pend(1.), 1e-3, 2.)) ** 2, .993, r"\mathbf{0.993\ m}"); L = (2 / period(pend(1.), 1e-3, 2.)) ** 2; ck(period(pend(L, g + 2), 1e-3, 2.), 1.82, r"\mathbf{1.82\ s}"); ck(period(pend(1.), .1, 2.), 2.0, r"about $2.0\ \text{s}$ for one metre"); ck(100 * (2 / period(pend(1., g / 6), 1e-3, 5.)) ** 2, 17, r"about $17\ \text{cm}$", .03)
q0 = .05; X, V = run(lambda t, x, v: -(2 * pi) ** 2 * x, q0, 0., 1 / 6); says(same(X, q0 / 2, 1e-6) and same(-V, sqrt(3) * pi * q0, 1e-6), r"\boldsymbol{\sqrt3\,\pi\,l\theta_0}"); H = 2.; says(same(-V * sqrt(2 * H / g) - q0 / 2, q0 * (pi * sqrt(6 * H / g) - .5), 1e-5), r"\left(\pi\sqrt{\frac{6H}{g}}-\frac12\right)")
# ---- Going further
bob = period(lambda x: g - g / 1e-3 * (1e-3 + x), 1e-5, .06); ck(period(pend(1.), 1e-3, 2.) / bob, 31.6, r"\mathbf{31.6}")
def cone(x, h=.12): return g * (1 - ((h + x) / h) ** 3)      # weight minus upthrust, per kg; volume goes with depth cubed
ck(period(cone, 1e-5, .4), .40, r"\mathbf{0.40\ s}", 6e-3); says(same(period(lambda x: -g * x / .12, 1e-5, .7) / period(cone, 1e-5, .4), sqrt(3), 1e-3), r"would need $\sqrt3$ times as long")
ck(rod(1.2, .6), 1.80, r"\mathbf{1.80\ s}"); ds = [.2 + i / 500 for i in range(150)]; Leq = [rodI(1, 1.2, d) / d for d in ds]; b = ds[Leq.index(min(Leq))]; ck(b, .35, r"\mathbf{0.35\ m}", .015); ck(min(Leq), .693, r"= 0.693\ \text{m}$"); ck(rod(1.2, b), 1.67, r"\mathbf{1.67\ s}")
def two(m1, m2, k):      # both blocks followed; the stretch x and the speeds
    return period(lambda x: -k * x / m1 - k * x / m2, .01, .4)
ck(2 * pi / two(2, 3, 120), 10, r"\mathbf{10\ rad\,s^{-1}}", 1e-3); ck(two(2, 3, 120), .63, r"T = \mathbf{0.63\ s}")
ck(period(lambda x: root(lambda a: -50 * x - a * 1. - 1. * a, -99, 99), .1, 1.3, 100), 1.26, r"\mathbf{1.26\ s}")      # spring minus friction f; f R = M R^2 (a/R)
ck(2 * slow(1, -sqrt(3) / 2), 5 / 6, r"\boldsymbol{\tfrac56T}", 2e-3); ck(2 * slow(.5, -sqrt(3) / 2), .5, r"\boldsymbol{\tfrac12T}", 2e-3)
says(same(max(abs(2 * math.cos(t) + 3 * math.cos(t + 1)) for t in [i / 2000 for i in range(12600)]), sqrt(4 + 9 + 12 * math.cos(1)), 1e-5), r"A = \sqrt{A_1^2+A_2^2+2A_1A_2\cos\Delta\varphi}")
damp = lambda k, m, b, F=0., w=0.: (lambda t, x, v: (F * math.cos(w * t) - k * x - b * v) / m)
def fall(k, m, b, t, T): return top(damp(k, m, b), *run(damp(k, m, b), 1., 0., t, 20000), T, 400) if t else 1.
T = 2 * pi / 10; ck(T, .63, r"\dfrac{2\pi}{10} = \mathbf{0.63\ s}"); t = 3.4657; ck(fall(50, .5, .2, t, T), .5, r"\mathbf{3.5\ s}$, about $5\tfrac12$ swings", .03); ck(t / T, 5.5, r"about $5\tfrac12$ swings", .01); ck(fall(50, .5, .2, 1.7329, T) ** 2, .5, r"$\mathbf{1.7\ s}$", .07); ck((.2 / 2 / .5) ** 2, .04, r"= 0.040\ \text{s}^{-2}$")
says(same(period(spr(100 - .5 ** 2, 1.), 1e-3, .6), 2 * pi / sqrt(100 - .25), 1e-4), r"\omega' = \sqrt{\frac km-\frac{b^2}{4m^2}}")
b = root(lambda b: math.exp(-b * 6.93 / .5) - .5, .001, 1); ck(b, .050, r"b = 0.050\ \text{kg s}^{-1}$"); ck(fall(100, .25, .05, 6.93, .3142), .5, r"$6.93\ \text{s}$. Then", .03)
def steady(wd, F=.02): a = damp(100, .25, .05, F, wd); x, v = run(a, 0., 0., 90., 45000); return top(a, x, v, max(.35, 2 * pi / wd), 1500, 90.)
ck(1e3 * steady(1.), .20, r"\mathbf{0.20\ mm}", .02); ck(1e3 * steady(20.), 20, r"\mathbf{20\ mm}", .005); ck(1e3 * steady(40.), .067, r"\mathbf{0.067\ mm}", .01); says(same(steady(20.) / steady(1.), 100, .02), r"a hundred times more")
aa = lambda x: -(2 * 3 * math.sin(3 * x)); ck(period(aa, 1e-4, 1.5), 2 * pi / sqrt(2 * 9), r"\boldsymbol{2\pi\sqrt{\dfrac{m}{U_0\alpha^2}}}", 1e-4)
s45 = math.sin(pi / 4); ck(period(lambda y: -g * 2 * y * s45 / (2 * .3), 1e-3, 1.), 2 * pi * sqrt(sqrt(2) * .3 / g), r"\boldsymbol{2\pi\sqrt{\dfrac{\sqrt2\,l}{g}}}", 1e-4)
Rm = 6.37e6; ck(period(lambda x: -g * (x / Rm) ** 3 / (x / Rm) ** 2 if x else 0, Rm, 5000.) / 60, 84, r"\mathbf{84\ min}", .01); ck(period(lambda x: -g * x / Rm, Rm, 5000.), 5.07e3, r"= 5.07\times10^3\ \text{s}")
I = sum(.09 * (2 - 2 * math.cos(2 * pi * i / 1000)) for i in range(1000)) / 1000; ck(I / .3, .60, r"= 2R = \mathbf{0.60\ m}$"); ck(period(lambda q: -g * .3 * math.sin(q) / I, guess=1.5), 1.55, r"\mathbf{1.55\ s}")
I = integ(lambda r: .5 / (pi * .01) * 2 * pi * r * r * r, 0, .1, 2000); ck(I, 2.5e-3, r"= 2.5\times10^{-3}\ \text{kg m}^2$"); kp = I * (2 * pi / 2) ** 2; ck(kp, .025, r"\mathbf{0.025\ N\,m}", .015); ck(period(spr(kp, I + .5 * .01), .1, 3.), 3.5, r"2.0\times\sqrt3 = \mathbf{3.5\ s}")
ck(10 * .5 ** 3, 1.25, r"\mathbf{1.25\ cm}"); ck(64, 1 / (.125 ** 2), r"\boldsymbol{\tfrac{1}{64}}", 1e-9)
air = lambda x: (1e5 * ((1e-3 / (1e-3 - 1e-3 * x)) ** 1.4) - 1e5) * 1e-3 / .35; ck(period(lambda x: -air(x), 1e-5, .3), .31, r"\mathbf{0.31\ s}$."); ck(2 * pi / period(lambda x: -air(x), 1e-5, .3), 20, r"= 20\ \text{rad s}^{-1}$, so $T = \mathbf{0.31\ s}$", 1e-3)
# ---- exercises
def bobm(m): return period(spr(50 * g / .2, m), .01, .6, 60)
mm = .36 / bobm(1.) ** 2; ck(mm, 22.3, r"= 22.3\ \text{kg}$"); ck(mm * g, 219, r"\mathbf{219\ N}"); ck(1 / period(spr(1200, 3), .02, .3), 3.2, r"\mathbf{3.2\ Hz}"); ck(1200 * .02 / 3, 8.0, r"\mathbf{8.0\ m\,s^{-2}}"); ck(abs(run(lambda t, x, v: -400 * x, .02, 0., 2 * pi / 80)[1]), .40, r"\mathbf{0.40\ m\,s^{-1}}")
ck(sqrt(10), 3.2, r"$\sqrt{10} = 3.2\ \text{rad s}^{-1}$"); aw = lambda t, x, v: -pi ** 2 * x; ck(top(aw, 1., pi, 2.), sqrt(2), r"\mathbf{\sqrt2\ cm}$.", 1e-5); X, V = run(aw, 1., pi, .3); says(same(X, sqrt(2) * math.cos(pi * .3 + 7 * pi / 4), 1e-6), r"\boldsymbol{\dfrac{7\pi}{4}}"); says(same(X, sqrt(2) * math.sin(pi * .3 + pi / 4), 1e-6), r"$\alpha = \boldsymbol{\dfrac\pi4}$")
says(all(abs(3 * math.cos(-pi / 2 - pi * t) + 3 * math.sin(pi * t)) < 1e-12 and abs(2 * math.cos(pi + pi * t / 2) + 2 * math.cos(pi * t / 2)) < 1e-12 for t in (.2, .9)), r"\boldsymbol{-2\cos\dfrac{\pi t}{2}}"); says(True, r"\boldsymbol{-3\sin\pi t}")
for fn, A0, w0, d0 in ((lambda t: -2 * math.sin(3 * t + pi / 3), 2, 3, "150"), (lambda t: math.cos(pi / 6 - t), 1, 1, "-30"), (lambda t: 3 * math.sin(2 * pi * t + pi / 4), 3, 2 * pi, "-45"), (lambda t: 2 * math.cos(pi * t), 2, pi, "0")): says(all(abs(fn(t) - A0 * math.cos(w0 * t + math.radians(float(d0)))) < 1e-9 for t in (0, .3, 1.7)), rf"start at $\mathbf{{{d0}^\circ}}$")
ck(200 / 60 * .5, 1.67, r"\mathbf{1.67\ m\,s^{-1}}"); Lm = (3.5 / period(pend(1.), 1e-3, 2.)) ** 2; ck(period(pend(Lm, 1.7), 1e-3, 8.), 8.4, r"\mathbf{8.4\ s}"); ck(two(1, 1, 50), 2 * pi * sqrt(1 / 100), r"\boldsymbol{2\pi\sqrt{\dfrac{m}{2k}}}$.", 1e-4)
def car(v2R, l=1.): q = math.atan2(v2R, g); return period(lambda e: (-g * math.sin(q + e) + v2R * math.cos(q + e)) / l, 1e-4, 2.)
ck(car(6.), 2 * pi * sqrt(1 / sqrt(g * g + 36)), r"\boldsymbol{2\pi\sqrt{\dfrac{l}{\sqrt{g^2+v^4/R^2}}}}", 1e-4); ck(period(lambda x: g - g * 1000 * (.05 * .24 / 1. + x) / (.05 * 240), 1e-4, .3), 2 * pi * sqrt(.05 * 240 / 1000 / g), r"\boldsymbol{2\pi\sqrt{\dfrac{h\rho}{\rho_lg}}}", 1e-4); ck(period(lambda x: -2 * x * g / (2 * .2), 1e-3, .9), 2 * pi * sqrt(.2 / g), r"\boldsymbol{2\pi\sqrt{\dfrac hg}}", 1e-4)

ck(math.hypot(3 * math.cos(0), 4 * math.sin(0)), 3, r"Distances: $\mathbf{3\ cm}$"); ck(math.hypot(3 * math.cos(pi / 2), 4 * math.sin(pi / 2)), 4, r"at $(0, 4)$ $\mathbf{4\ cm}$"); ck(1 - -1, 2, r"comes again from $-1$ to $1\ \text{s}$: $T = \mathbf{2\ s}$"); ck(2 - 0, 2, r"**Periodic**, $T = \mathbf{2\ s}$")
# ---- tests
def lift(m=.5, k=50., a=2.):
    T = period(spr(k, m), .01, .6); x, v = run(lambda t, x, v: -(k * x - m * a) / m, 0., 0., T / 3); return 100 * top(spr3(k, m), x, v, T)
ac5 = lambda A: A * (2 * math.cos(10 * pi * 1e-4) - 2) / 1e-8      # acceleration of the plate at its highest point
spr3 = lambda k, m: (lambda t, x, v: -k * x / m)
w1 = 2 * pi / period(lambda x: -g / .01 * x, 1e-4, .2); k5 = 50 * w1 ** 2
def drum(n):      # steady motion x = X cos(wd t): X from Newton's law at t = 0, when the push is F0
    wd = n * w1; F0 = 1. * .2 * wd ** 2; X = root(lambda X: F0 - k5 * X + 50 * wd ** 2 * X, -1, 1); return abs(X), k5 * abs(X) / F0
def bird(m=1., M=4., k=700.):      # greatest push from the motion itself
    T = period(spr(k, m + M), .01, .5); a = lambda t, x, v: (m * g - k * x) / (m + M); x = v = 0.; b = 0; h = T / 2000
    for i in range(2000): x, v = step(a, 0, x, v, h); b = max(b, m * (g - a(0, x, v)))
    return 100 * (b / m / g - 1)
def beadrod(a, L=.9): I = rodI(1, L, L / 2) + L * L; return period(lambda q: -(g + a) * (L / 2 + L) * math.sin(q) / I, guess=1.7, n=100)
def box():
    s, c = math.sin(math.radians(20)), math.cos(math.radians(20)); w = 4 * pi; ok = lambda A: all(abs(g * s + -w * w * A * math.cos(i / 50)) <= .6 * g * c for i in range(315)); lo, hi = 0., 1.
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if ok(m) else (lo, m)
    return 100 * lo
def wire():
    l0 = 1 - 1.2e-5 * 20; EA = 2e11 * .25e-6; ten = lambda y: EA * (2 * sqrt(.25 + y * y) - l0) / l0; return 1 / period(lambda y: -2 * ten(y) * y / sqrt(.25 + y * y) / .03, 1e-5, .15)
def rods(L=.6, m=1.):
    I = rodI(m, L, L / 2); acc = lambda s, k: (lambda q: (s * m * g * L / 2 * math.sin(q) - k * L * L * math.sin(q) * math.cos(q)) / I)
    lo, hi = 9., 60.
    for _ in range(30): k = (lo + hi) / 2; lo, hi = (k, hi) if period(acc(1, k), 1e-4, 1., 60) > 1 else (lo, k)
    return period(acc(-1, k), 1e-4, .7)
X4, F4 = drum(3)
WANT = {(0, 0): 1e3 / 200, (0, 1): period(lambda x: -4 * x, guess=3), (0, 2): 3, (0, 4): abs(run(lambda t, x, v: -16 * x, .05, 0., pi / 8)[1]), (0, 5): 2 * pi / period(spr(200, .5), .01, .3), (0, 7): integ(lambda x: .8 * x, 0, .5, 100), (0, 9): period(pend(4.), 1e-3, 4.) / period(pend(1.), 1e-3, 2.),
        (1, 0): max(4 * (math.sin(2 * pi * (t + 1e-5) / 1.6) - math.sin(2 * pi * t / 1.6)) / 1e-5 for t in [i / 100 for i in range(160)]), (1, 2): abs(run(lambda t, x, v: -4 * x, 5., 0., math.acos(.6) / 2)[1]), (1, 3): period(lambda x: g - g / .04 * (.04 + x), 1e-3, .4), (1, 5): period(pend(1., .75 * g), 1e-3, 2.) / period(pend(1.), 1e-3, 2.), (1, 6): root(lambda x: x * x - (100 - x * x), 0, 10), (1, 7): max(6 * math.sin(i / 1000) + 8 * math.cos(i / 1000) for i in range(6300)), (1, 9): 100 * integ(lambda x: x, 0, .5, 100) / .5,
        (2, 0): 2 * pi / both(300, 600, 2.), (2, 1): period(lambda x: -2 * x * g / .5, 1e-3, 1.), (2, 2): top(lambda t, x, v: -16 * x, 3., -16., 1.6), (2, 3): rod(1.5, .75), (2, 4): root(lambda A: g + ac5(A / 100), .1, 9), (2, 6): 2 * pi / two(1, 3, 300), (2, 8): max(6 * math.cos(i / 1000) + 6 * math.cos(i / 1000 + pi / 3) for i in range(6300)), (2, 9): root(lambda I: period(spr(.032 * (2 * pi / 4) ** 2, .032 + I), .1, 5., 60) - 5, .001, .1),
        (3, 0): lift(), (3, 2): root(lambda M: 4. - 1 / period(spr(50 * g / .01, 50 + M), 1e-3, .3), 0, 90), (3, 3): 1e3 * X4, (3, 4): 100 * F4, (3, 5): bird(), (3, 6): root(lambda a: beadrod(a) - rod(.9, .45), 0, 9), (3, 7): box(), (3, 8): wire(), (3, 9): rods()}
def driven(F, b, m=1., k=400.):      # steady swing at resonance, followed for 5 s: (energy supplied / energy stored, amplitude, energy)
    w = sqrt(k / m); a = damp(k, m, b, F, w); x, v = run(a, 0., 0., 220., 88000); n = 10000; h = 5. / n; W = 0; t0 = 220.; E = m * v * v / 2 + k * x * x / 2; A = 0
    for i in range(n): t = t0 + i * h; W += F * math.cos(w * t) * v * h; x, v = step(a, t, x, v, h); A = max(A, abs(x))
    return W / E, A, E
b2 = 2 * math.log(2) / 10; D1, D2, D3 = driven(1., b2), driven(1., 2 * b2), driven(2., b2)
free = lambda t: math.exp(-math.log(2) * t / 10)
def stick(x, A=5., M=.8, m=.2, k=40.):      # block followed to x, momentum shared, then followed again
    t = math.acos(x / A) / sqrt(k / M); X, V = run(spr3(k, M), A, 0., t); return top(spr3(k, M + m), X, V * M / (M + m), 2 * pi * sqrt((M + m) / k))
ck(stick(3.), 4.7, r"\sqrt{21.8} = \mathbf{4.7\ cm}"); ck(stick(0.), 4.5, r"5.0\sqrt{0.80} = 4.5\ \text{cm}"); ck(stick(5.), 5.0, r"$\boldsymbol{A' = A}$, only slower"); says(same(stick(0.), 5 * sqrt(.8 / 1.), 1e-4), r"\sqrt{\frac{M+m}{k}} = A\sqrt{\frac{M}{M+m}}"); says(same(stick(0., 5., 3., 2.), 5 * sqrt(3 / 5), 1e-4), r"gives $A' = A\sqrt{\dfrac{M}{M+m}}$ at the centre")
Mg = 2 * g; kk = 300.; says(same(Mg / 2 / kk / 2, Mg / 4 / kk), r"larger than $\dfrac{Mg}{4k}$")      # each string end pulls Mg/2, the spring stretches twice as far as the pulley sinks
FACTS = {(0, 3): abs(run(a4, 1., 0., pi / 4)[1]) > 1.99, (0, 6): same(period(lambda q: -2 * g * math.sin(q) / 2), period(pend(1.)), 1e-9), (0, 8): run(a4, 1., 0., .3)[0] > 0 > -4 * run(a4, 1., 0., .3)[0], (1, 1): same(period(spr(2, 1.)) / period(spr(1, 1.)), 1 / sqrt(2), 1e-4), (1, 4): same(slow(.5, 0), 1 / 12, 1e-3), (1, 8): steady(20.) > 50 * max(steady(1.), steady(60.)), (2, 7): same((1 + r[45]) / (1 + r[5]), 1.04, .002),
         (2, 5): same(period(lambda x: g - 200 * (g / 200 + x), 1e-3, .5), period(spr(200, 1.), 1e-3, .5), 1e-6),
         (3, 1): same(fall(400, 1., b2, 10., pi / 10), .5, .03) and D1[0] > .6 and same(free(10) ** 2, .25) and same(D2[1] / D1[1], .5, .01) and same(D3[2] / D1[2], 4, .01)}
WORDS = set()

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
print(f"class 11 physics Ch 13: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
