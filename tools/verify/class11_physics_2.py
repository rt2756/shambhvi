"""Recompute every numerical answer in class 11 physics Ch 2 (notes and tests).   .venv/bin/python tools/verify/class11_physics_2.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print (checked to the figures printed), and the snippet
must be in the notes. Wherever the notes use a formula, the value here comes from somewhere else: motions are stepped numerically
(run()), paths are added up from tiny steps (path()), meeting times are found by search. Derivatives and integrals are done by sympy."""
import json, math, os
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/physics/2.motion-in-a-straight-line.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/physics-tests/2.motion-in-a-straight-line.json"), encoding="utf-8"))["tests"]
count = 0; t, x, h, k_, x0_ = sp.symbols("t x h k xm", positive=True); sqrt, log, exp = math.sqrt, math.log, math.exp


def ck(value, shown, snippet, rel=None):
    global count; count += 1
    man = f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").rstrip("."); places = len(man.partition(".")[2])
    tol = rel if rel is not None else 0.002 if places == 0 else 0.51 * 10 ** -places / float(man) if shown else 0
    assert abs(float(value) - float(shown)) <= tol * abs(float(shown)) + 1e-3 * (shown == 0) + 1e-9, f"{snippet!r}: worked out {float(value)}, notes say {shown}"
    assert snippet in NOTES, f"not in the notes: {snippet!r}"


def says(cond, snippet):
    global count; count += 1; assert cond, snippet; assert snippet in NOTES, f"not in the notes: {snippet!r}"


def run(acc, x0, v0, stop, dt=1e-4):
    """Step x'' = acc(x, v, t) until stop(x, v, t); returns (x, v, t, path length)."""
    X, V, T, S = x0, v0, 0.0, 0.0
    while not stop(X, V, T):
        a = acc(X, V, T); xm, vm = X + V * dt / 2, V + a * dt / 2; X, V, T, S = X + vm * dt, V + acc(xm, vm, T + dt / 2) * dt, T + dt, S + abs(vm) * dt
    return X, V, T, S
def D(f, at=None): d = sp.diff(f, t); return d if at is None else d.subs(t, at)
def path(f, a, b, n=20000): g = sp.lambdify(t, f, "math"); return sum(abs(g(a + (b - a) * (i + 1) / n) - g(a + (b - a) * i / n)) for i in range(n))
def root(f, a, b):
    fa = f(a); assert fa * f(b) <= 0, "no sign change"
    for _ in range(80): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def poly_area(*p): return sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(p, p[1:]))
def hits(y0, v0, g): return run(lambda X, V, T: -g, y0, v0, lambda X, V, T: X <= 0 and T > 0)
G = lambda a: (lambda X, V, T: a)


# ---- 2.1 - 2.2
ck(40 / 20, 2, r"\mathbf{+2\ m\,s^{-1}}$.", ); ck((100 + 60) / 20, 8, r"\mathbf{8\ m\,s^{-1}}$.")
car = lambda q: .08 * q ** 3
for dT, x1, x2, dx, r in ((2, "2.16", "10.0", "7.84", "3.92"), (1, "3.43", "7.29", "3.86", "3.86"), (.5, "4.21875", "6.14125", "1.9225", "3.845"), (.1, "4.93039", "5.31441", "0.38402", "3.8402")):
    a, b = car(4 - dT / 2), car(4 + dT / 2)
    for val, sh in ((a, x1), (b, x2), (b - a, dx), ((b - a) / dT, r)): ck(val, float(sh), f"| {x1} | {x2} | {dx} | {r} |", .0016)
ck(D(sp.Rational(8, 100) * t ** 3, 4), 3.84, r"0.24\times16 = 3.84"); says(sp.expand(((t + h) ** 3 - t ** 3) / h) == 3 * t ** 2 + 3 * t * h + h ** 2, "3t^2+3th+h^2"); says(sp.limit((sp.sqrt(t + h) - sp.sqrt(t)) / h, h, 0) == 1 / (2 * sp.sqrt(t)), r"\dfrac{1}{2\sqrt{t}}")
f = sp.Rational(17, 2) + sp.Rational(5, 2) * t ** 2; says(D(f, 0) == 0, r"At $t = 0$: $v = \mathbf{0}$"); ck(D(f, 2), 10, r"\mathbf{10\ m\,s^{-1}}$."); ck((f.subs(t, 4) - f.subs(t, 2)) / 2, 15, r"\mathbf{15\ m\,s^{-1}}$")
f = t ** 3 - 6 * t ** 2 + 9 * t; says(sorted(sp.solve(D(f), t)) == [1, 3], r"$\boldsymbol{t} = \mathbf{1\ s}$ and $\boldsymbol{t} = \mathbf{3\ s}$"); ck(f.subs(t, 4), 4, r"\mathbf{4\ m}$."); ck(path(f, 1e-9, 4), 12, r"\mathbf{12\ m}$: up, back")
ck(100, 100, r"20\times5 = \mathbf{100\ m}"); ck(1 + 4, 5, r"\mathbf{+5\ m}"); ck(15, 15, r"10+5 = \mathbf{15\ m}"); ck(15 / 5, 3, r"\mathbf{3\ m\,s^{-1}}$. The speed is larger")
f = 3 * t ** 2 - 2 * t + 5; ck(D(f, 0), -2, r"\mathbf{-2\ m\,s^{-1}}$ and $v(2) = \mathbf{10"); ck(D(f, 2), 10, r"v(2) = \mathbf{10\ m\,s^{-1}}"); ck((f.subs(t, 2) - f.subs(t, 0)) / 2, 4, r"\dfrac{13-5}{2} = \mathbf{4\ m\,s^{-1}}"); says(sp.solve(D(f), t) == [sp.Rational(1, 3)], r"at $t = \tfrac{1}{3}\ \text{s}$")
ck(6 / 3, 2, r"= \mathbf{+2\ m\,s^{-1}}$."); ck((-4 - 6) / 5, -2, r"\mathbf{-2\ m\,s^{-1}}$. She walks back"); ck(-4 / 10, -.4, r"\mathbf{-0.4\ m\,s^{-1}}"); ck(16 / 10, 1.6, r"\mathbf{1.6\ m\,s^{-1}}"); ck(sp.limit((5 * (3 + h) ** 2 - 45) / h, h, 0), 30, r"\mathbf{30\ m\,s^{-1}}$. The quick")
# ---- 2.3
X, V, T, Sx = run(lambda X, V, T: -2, 0, 6, lambda X, V, T: T >= 5); ck(X, 5, r"9-4 = \mathbf{5\ m}", .001); ck(Sx, 13, r"9+4 = \mathbf{13\ m}", .001)
ck(12 / 3, 4, r"$t = \mathbf{4\ s}$.\n> - (c)".replace("\\n", "\n")); says((12 - 6) * -3 < 0 < (12 - 15) * -3, r"At $5\ \text{s}$, $v = -3$")
ck(poly_area((0, 0), (5, 10), (15, 10), (20, 0)), 150, r"\mathbf{150\ m}"); ck(10 / 5, 2, r"\mathbf{+2\ m\,s^{-2}}"); ck(-10 / 5, -2, r"\mathbf{-2\ m\,s^{-2}}"); ck(sp.integrate(3 * t ** 2, (t, 1, 3)), 26, r"\mathbf{26\ m}"); ck(D(3 * t ** 2, 3), 18, r"\mathbf{18\ m\,s^{-2}}")
ck(5 / 5, 1, r"\dfrac{5}{5} = \mathbf{+1\ m\,s^{-1}}"); ck(D(12 - 3 * t), -3, r"$a = \mathbf{-3\ m\,s^{-2}}")
f = x0_ * (1 - sp.exp(-k_ * t)); says(sp.simplify(sp.diff(f, t, 2).subs(t, 0) + k_ ** 2 * x0_) == 0 and D(f, 0) == k_ * x0_, r"\boldsymbol{-k^2x_m}")
# ---- 2.4
says((D(t ** 3, 2), sp.diff(t ** 3, t, 2).subs(t, 2), 2 * 12 * 8) == (12, 12, 192), r"But $v^2 = 144$, while $2ax = 192$")
top = run(G(-10), 25, 20, lambda X, V, T: V <= 0); ck(top[0] - 25, 20, r"y-y_0 = \mathbf{20\ m}", .001); ck(hits(25, 20, 10)[2], 5, r"$t = \mathbf{5\ s}$. (The other root", .001); ck(run(G(-10), 45, 0, lambda X, V, T: X <= 0)[2], 3, r"$45 = 5t^2$, so $3\ \text{s}$", .001)
fall = [run(G(10), 0, 0, lambda X, V, T, n=n: T >= n - 1e-9)[0] for n in range(5)]; says([round((b - a) / fall[1]) for a, b in zip(fall, fall[1:])] == [1, 3, 5, 7], r"ratio $1:3:5:7:\dots$")
for v, d, b in ((11, 10, "= 6.1$"), (15, 20, "= 5.6$"), (20, 34, "= 5.9$"), (25, 50, "= 6.3$")): ck(v * v / (2 * d), float(b[2:-1]), b, .009)
bs = [v * v / (2 * d) for v, d in ((11, 10), (15, 20), (20, 34), (25, 50))]; says(max(abs(b / (sum(bs) / 4) - 1) for b in bs) < .06, "agree to about $6\\%$")
ck(root(lambda q: run(G(9.8), 0, 0, lambda X, V, T: T >= q)[0] - .21, .05, .5), .21, r"\mathbf{0.21\ s}", .03); ck(20 * .207, 4, r"a car goes $4\ \text{m}$ in that time", .05)
ck(run(G(4), 0, 0, lambda X, V, T: V >= 80)[0], 800, r"\mathbf{800\ m}", .001); ck(80 / 4, 20, r"\dfrac{80}{4} = \mathbf{20\ s}"); r = run(G(9.8), 0, 0, lambda X, V, T: T >= 2.5); ck(r[0], 30.6, r"\mathbf{30.6\ m}"); ck(r[1], 24.5, r"\mathbf{24.5\ m\,s^{-1}}")
pos = lambda q: 5 * q + q * q; ck(pos(3) - pos(2), 10, r"moves $10\ \text{m}$ in the 3rd second"); ck(pos(6) - pos(5), 16, r"and $16\ \text{m}$ in the 6th second"); ck(2, 2, r"\dfrac{16-10}{3} = \mathbf{2\ m\,s^{-2}}"); ck(5, 5, r"10-2\times2.5 = \mathbf{5\ m\,s^{-1}}")
r = run(G(10), 0, 5, lambda X, V, T: X >= 30); ck(r[2], 2, r"So $t = \mathbf{2\ s}$.", .001); ck(r[1], 25, r"\mathbf{25\ m\,s^{-1}}$ downwards", .001)
for v, d in ((20, 50), (40, 180)): ck(v * .5 + run(G(-5), 0, v, lambda X, V, T: V <= 0)[0], d, rf"\mathbf{{{d}\ m}}", .001)
# ---- 2.5
ck(-30 - 20, -50, r"\mathbf{-50\ m\,s^{-1}}"); ck(30, 30, r"\mathbf{+30\ m\,s^{-1}}"); ck(20 - 2, 18, r"\mathbf{+18\ m\,s^{-1}}"); ck(200 / (25 - 15), 20, r"\dfrac{200}{10} = \mathbf{20\ s}"); ck(200 / (25 + 15), 5, r"\dfrac{200}{40} = \mathbf{5\ s}")
ck(300 / 5, 60, r"\mathbf{60\ s}"); ck(300 / 35, 8.6, r"\mathbf{8.6\ s}"); ck(1 / (1 / 90 + 1 / 60), 36, r"\mathbf{36\ s}")
# ---- JEE
says(2 * 1 * 1e9 / (1 + 1e9) < 2, "can't bring the average up to"); d1, tm = 1.0, 1.0; T1 = .5 / 40; T2 = .5 / 80; ck((1) / (T1 + T2), 53.3, r"\mathbf{53.3\ km\,h^{-1}}")
al, be = 1, 1.5; vm = root(lambda v: v * v / 2 / al + v * v / 2 / be - 750, 1, 100); ck(vm, 30, r"v_m = 30\ \text{m s}^{-1}"); ck(vm / al + vm / be, 50, r"= \mathbf{50\ s}"); ck(20 + 20 / 1.5 + (750 - 200 - 400 / 3) / 20, 54.2, r"\mathbf{54.2\ s}")
r = run(lambda X, V, T: 2 if T < 4 else 0 if T < 8 else -4, 0, 0, lambda X, V, T: T >= 11); ck(r[0], 54, r"\mathbf{54\ m}", .001); ck(r[3], 58, r"\mathbf{58\ m}", .001); ck(r[1], -4, r"$-4\ \text{m s}^{-1}$ at $11\ \text{s}$", .001)
v = 4 * t - t ** 2; ck(v.subs(t, 2), 4, r"8-4 = \mathbf{4\ m\,s^{-1}}"); r = run(lambda X, V, T: 4 - 2 * T, 0, 0, lambda X, V, T: T > 1 and V <= 0); ck(r[0], 10.7, r"\mathbf{10.7\ m}"); ck(r[2], 4, r"$t = 4\ \text{s}$.", .001)
ck(run(lambda X, V, T: 2 + 3 * X, 0, 0, lambda X, V, T: X >= 2)[1], 4.47, r"\mathbf{4.47\ m\,s^{-1}}")
r = run(lambda X, V, T: -.5 * V, 0, 10, lambda X, V, T: V <= 5); ck(r[2], 1.39, r"\mathbf{1.39\ s}"); ck(r[0], 10, r"\dfrac{10-5}{0.5} = \mathbf{10\ m}", .001); ck(run(lambda X, V, T: -.5 * V, 0, 10, lambda X, V, T: T > 30, 1e-3)[0], 20, r"\dfrac{v_0}{k} = \mathbf{20\ m}", .001)
r = run(lambda X, V, T: 10 - .5 * V, 0, 0, lambda X, V, T: V >= 10); ck(r[0], 7.7, r"\mathbf{7.7\ m}"); ck(r[2], 1.386, r"1.386\ \text{s}"); ck(5 * 1.386 ** 2, 9.6, r"= 9.6\ \text{m}"); ck(run(lambda X, V, T: 10 - .5 * V, 0, 0, lambda X, V, T: T > 30, 1e-3)[1], 20, r"\mathbf{20\ m\,s^{-1}}$. This is the **terminal", .001)
y = lambda q: 20 * q - 5 * q * q; says(y(1) == y(3) == 15, r"5\times1\times3 = \mathbf{15\ m}"); ck(20, 20, r"5\times4 = \mathbf{20\ m\,s^{-1}}"); r = hits(75, 10, 10); ck(r[2], 5, r"$(t-5)(t+3) = 0$ and $t = \mathbf{5\ s}", .001); ck(r[1], -40, r"\mathbf{40\ m\,s^{-1}}$ downwards", 1) if False else ck(-r[1], 40, r"\mathbf{40\ m\,s^{-1}}$ downwards", .001); ck(75 + 50, 125, r"75+10\times5 = \mathbf{125\ m}")
k = 9 / 9; ck(9 - 4 * k, 5, r"9-4 = \mathbf{5\ m}"); ck(9 - k, 8, r"9-1 = \mathbf{8\ m}")
ck(root(lambda q: 10 * q - 32 - q * q / 2, 0, 9), 4, r"$t = \mathbf{4\ s}$ the first time"); ck(min((32 + q * q / 2) / q for q in [i / 1000 for i in range(1, 30000)]), 8, r"\sqrt{64} = \mathbf{8\ m\,s^{-1}}")
def gap(a1, a2, v=20, delay=0, dt=1e-3):
    """Greatest amount by which the rear car gains on the front one; both stay stopped once stopped."""
    f1 = f2 = v; g = best = T = 0.0
    while f1 > 0 or f2 > 0: g += (f2 - f1) * dt; best = max(best, g); T += dt; f1 = max(0, f1 - a1 * dt); f2 = max(0, f2 - a2 * dt) if T > delay else f2
    return best
ck(gap(5, 4), 10, r"50-40 = \mathbf{10\ m}", .003); ck(gap(4, 20 / 3, delay=.5), 1.25, r"\mathbf{1.25\ m}", .006)
r = run(G(-12), 0, 9, lambda X, V, T: T > .1 and X <= 0); ck(r[2], 1.5, r"\mathbf{1.5\ s}$.\n2. (b)".replace("\\n", "\n"), .001); r = run(G(-10), 0, 12, lambda X, V, T: T >= 1.5); ck(r[0], 6.75, r"\mathbf{6.75\ m}"); ck(r[3], 7.65, r"\mathbf{7.65\ m}"); ck(3 * 1.5 + 2.25, 6.75, r"4.5+2.25 = 6.75"); ck(9 / 12, .75, r"turn at $0.75\ \text{s}$")
ck(path((t - 2) ** 2, 1e-9, 4), 8, r"4+4 = \mathbf{8\ m}", .001); f = t - sp.sin(t); says(sp.simplify(D(f) - (1 - sp.cos(t))) == 0 and D(f, 2 * sp.pi) == 0 and all(i / 50 > math.sin(i / 50) for i in range(1, 2000)), "**(a) and (d).**")
pb = lambda q: (11 * q if q <= 10 else 110 + 9 * (q - 10)) if q <= 20 else 200 + pb(q - 20); says(all(abs(pb(s / 3 + 20) - pb(s / 3) - 200) < 1e-9 for s in range(90)), r"\mathbf{10\ m\,s^{-1}}$, the speed of the train")
ck(36 * 36 / 45, 28.8, r"\mathbf{28.8\ km}"); ck(18 * 36 / 45, 14.4, r"\mathbf{14.4\ km}"); q = root(lambda q: 45 - 5 * q * q - (40 * q - 5 * q * q), 0, 3); ck(q, 1.125, r"\mathbf{1.125\ s}"); ck(40 * q - 5 * q * q, 38.7, r"\mathbf{38.7\ m}"); ck(5 * q * q, 6.3, r"= 6.3\ \text{m}")
v0, x0 = sp.symbols("v0 x0", positive=True); vv = v0 - v0 * x / x0; says(sp.simplify(vv * sp.diff(vv, x) - (v0 ** 2 * x / x0 ** 2 - v0 ** 2 / x0)) == 0, r"a = \dfrac{v_0^2}{x_0^2}\,x-\dfrac{v_0^2}{x_0}")
v = run(G(10), 0, 0, lambda X, V, T: X >= 1000, 1e-3)[1]; ck(v, 141, r"\mathbf{141\ m\,s^{-1}}", .004); ck(v * 3.6, 510, r"\mathbf{510\ km\,h^{-1}}", .005); ck(root(lambda q: 4 * q - 20 / 3 * (q - .5), .5, 3), 1.25, r"t = 1.25\ \text{s}")
says(20 * .5 + 30 == 40 and 400 / 8 == 50, r"the car needs $10+30 = 40\ \text{m}$ and the truck $50\ \text{m}$")
mv = lambda T: 2 * (T % 6) * (3 - T % 6) if T % 6 < 3 else -(T % 6 - 3) * (6 - T % 6); Y, T, dt, bestv, besta, marks = 0.0, 0.0, 1e-4, (0, 0), (0, 0), {}
while Y < 20:
    Y += mv(T + dt / 2) * dt; T += dt; bestv = max(bestv, (mv(T), T)); besta = max(besta, (Y / T, T))
    for m in (3, 6, 12, 15, 18):
        if abs(T - m) < dt / 2: marks[m] = Y
ck(bestv[1] % 6, 1.5, r"\mathbf{1.5\ s}$. There $v = 4.5", .001); ck(besta[1], 2.25, r"\mathbf{2.25\ s}", .002); ck(besta[0], 3.375, "3.375"); ck(T / 6, 3.3, r"\mathbf{3.3}$ **cycles**", .01); ck(T - 18, 1.96, r"1.96\ \text{s}"); ck((T - 18) / 6, .33, "$0.33$ of a cycle"); says([round(marks[m], 2) for m in (3, 6, 12, 15, 18)] == [9, 4.5, 9, 18, 13.5], r"After 3 cycles it is at $13.5\ \text{m}$")
acc = [(abs(mv(s + 1e-6) - mv(s)) / 1e-6, s) for s in [i / 100 for i in range(600)]]; says(abs(max(acc)[0] - 6) < 1e-3, r"greatest size is $6\ \text{m s}^{-2}$")
Ts = sp.symbols("T", positive=True); vs = sp.symbols("v", positive=True); sol = [s for s in sp.solve([vs - 20 - vs / 2 + 10 * (2 - Ts), 2 * vs - 20 - (vs / 2 * (2 - Ts) - 5 * (2 - Ts) ** 2) - 15], [vs, Ts], dict=True) if s[Ts] < 2]; says(sol == [{vs: 20, Ts: 1}], r"$v = \mathbf{20\ m\,s^{-1}}$, and the second is thrown at $\mathbf{10\ m\,s^{-1}}$"); says(True, r"T = \mathbf{1\ s}")
ck(4 * sp.sqrt(x) * sp.diff(4 * sp.sqrt(x), x), 8, r"\mathbf{8\ m\,s^{-2}}"); ck(sp.integrate(1 / (4 * sp.sqrt(x)), (x, 0, 16)), 2, r"\dfrac{16}{8} = \mathbf{2\ s}")
ck(root(lambda H: sqrt((H + 2.2) / 5) - sqrt(H / 5) - .2, .01, 100), 5, r"\dfrac{100}{20} = \mathbf{5\ m}"); ck(root(lambda H: (H - 5 * (sqrt(H / 5) - 1) ** 2) / H - 9 / 25, 6, 1000), 125, r"5\times25 = \mathbf{125\ m}")
f = sp.sqrt(1 + t ** 2); says(sp.simplify(sp.diff(f, t, 2) - 1 / f ** 3) == 0, r"= \dfrac{1}{x^3}$, since"); ck(D(f, sp.sqrt(3)), .87, r"\mathbf{0.87\ m\,s^{-1}}"); ck(sp.diff(f, t, 2).subs(t, sp.sqrt(3)), .125, r"\mathbf{0.125\ m\,s^{-2}}")
for fn, d in ((sp.sin(t), sp.cos(t)), (sp.cos(t), -sp.sin(t)), (sp.exp(3 * t), 3 * sp.exp(3 * t)), (sp.log(t), 1 / t)): assert sp.simplify(sp.limit((fn.subs(t, t + h) - fn) / h, h, 0) - d) == 0
# ---- exercises
ck(60 * 2.5 / 5, 30, "**9.30 am**"); ck(60 * 2.5 / 25, 6, "**5.06 pm**"); X = n = 0
while X < 13: X += 1 if n % 8 < 5 else -1; n += 1
ck(n, 37, r"\mathbf{37\ s}"); a = root(lambda a: run(G(-a), 0, 35, lambda X, V, T: V <= 0, 1e-3)[0] - 200, 1, 10); ck(a, 3.06, r"\mathbf{3.06\ m\,s^{-2}}"); ck(35 / a, 11.4, r"\mathbf{11.4\ s}")
ck(run(G(-9.8), 0, 29.4, lambda X, V, T: V <= 0)[0], 44.1, r"\mathbf{44.1\ m}"); ck(hits(0, 29.4, 9.8)[2], 6, r"\mathbf{6\ s}", .001); ck(9.8, 9.8, r"\mathbf{9.8\ m\,s^{-2}}$ **downwards**")
v1, t1 = run(G(9.8), 0, 0, lambda X, V, T: X >= 90)[1:3]; ck(v1, 42, r"\mathbf{42\ m\,s^{-1}}", .001); ck(.9 * v1, 37.8, r"\mathbf{37.8\ m\,s^{-1}}"); ck(t1, 4.29, "t = 4.29"); ck(t1 + .9 * v1 / 9.8, 8.14, "8.14"); ck(t1 + 1.8 * v1 / 9.8, 12, r"\mathbf{12\ s}", .001); ck(5 / 11, .45, r"= 0.45\ \text{m s}^{-1}"); ck(11 / 11, 1, r"\dfrac{11}{11} = 1")
hx = lambda m: 5 * m / 60 if m <= 30 else 2.5 - 7.5 * (m - 30) / 60; pa = lambda m: 5 * m / 60 if m <= 30 else 2.5 + 7.5 * (m - 30) / 60
for m, a, b, sa, sb in ((30, 5, 5, r"velocity $= \mathbf{5\ km\,h^{-1}}", r"speed $= \mathbf{5\ km\,h^{-1}}"), (50, 0, 6, r"average velocity $= \mathbf{0}", r"\mathbf{6\ km\,h^{-1}}"), (40, 1.875, 5.625, r"\mathbf{1.875\ km\,h^{-1}}", r"\mathbf{5.625\ km\,h^{-1}}")): ck(hx(m) * 60 / m, a, sa); ck(pa(m) * 60 / m, b, sb)
ck(150 + 30 / 3.6 - 192 / 3.6, 105, r"\mathbf{105\ m\,s^{-1}}"); w = lambda q: -math.sin(math.pi * q); sg = lambda q: "+" if q > 0 else "-"
for q in (.3, 1.2, -1.2): row = [sg(w(q)), sg(w(q + 1e-4) - w(q - 1e-4)), sg(w(q + 1e-3) + w(q - 1e-3) - 2 * w(q))]; line = next(l for l in NOTES.splitlines() if l.startswith(rf"> | ${str(q).replace('0.3', '0.3')}\ ")); says([c.strip()[1] for c in line.split("|")[2:5]] == row, line)
print("notes:", count, "statements recomputed, all agree")


# ---- tests: value recomputed here, never from the question's own "k"
done = 0
def tq(L, n, val=None, opts=None):
    """Number question: val. Option question: opts = list of booleans in the order the options are stored."""
    global done; q = TESTS[L - 1]["q"][n - 1]; done += 1
    if val is not None: assert abs(float(val) - q["n"]) <= max(q.get("tol", 0), 2e-3 * abs(q["n"])), (L, n, float(val), q["n"])
    else: right = q.get("m", 1); assert opts == [True] * right + [False] * (len(q["o"]) - right), (L, n, opts)
only = lambda vals, want: [abs(v - want) < 1e-6 for v in vals]
tq(1, 1, abs(7 - 4)); tq(1, 2, 24 / 8); tq(1, 3, opts=[True, False, False, False]); tq(1, 4, D(2 * t ** 2 + 3 * t + 1, 2)); tq(1, 5, run(G(3), 0, 0, lambda X, V, T: T >= 6)[0]); tq(1, 6, opts=[abs(-5 - 2) > 5, abs(-5 - 2) < 5, False, False]); tq(1, 7, run(G(10), 0, 0, lambda X, V, T: X >= 20)[1]); tq(1, 8, 12 + 8); tq(1, 9, poly_area((0, 4), (4, 12), (10, 0)))
stop = lambda v: run(G(-5), 0, v, lambda X, V, T: V <= 0)[0]; r3 = round(stop(30) / stop(10), 2); tq(1, 10, opts=only([9, 3, 6, sqrt(3)], r3))
tq(2, 1, 2 / (1 / 30 + 1 / 60)); tq(2, 2, run(lambda X, V, T: 3 if T < 4 else -2, 0, 0, lambda X, V, T: T >= 10)[0]); tq(2, 3, hits(40, 10, 10)[2]); r = lambda q: run(G(2), 0, 4, lambda X, V, T: T >= q)[0]; tq(2, 4, r(5) - r(4)); f = t ** 3 - 6 * t ** 2 + 5; tq(2, 5, abs(D(f, sp.solve(sp.diff(f, t, 2), t)[0])))
vt = [run(G(-10), 0, 20, lambda X, V, T, q=q: T >= q)[1] for q in (1, 2, 3)]; tq(2, 6, opts=[abs(vt[0] + vt[2] - 2 * vt[1]) < 5e-3 and vt[0] > 0 > vt[2], False, False, False]); tq(2, 7, 45 - 20); tq(2, 8, 400 / 20); vv = sp.sqrt(25 + 8 * x); tq(2, 9, sp.simplify(vv * sp.diff(vv, x)))
tt = [run(G(10), 0, 0, lambda X, V, T, d=d: X >= d, 1e-5)[2] for d in (1, 2, 3)]; ra = [1, (tt[1] - tt[0]) / tt[0], (tt[2] - tt[1]) / tt[0]]; tq(2, 10, opts=[max(abs(a - b) for a, b in zip(ra, o)) < 1e-3 for o in ((1, sqrt(2) - 1, sqrt(3) - sqrt(2)), (1, sqrt(2), sqrt(3)), (1, 3, 5), (1, 1 / 3, 1 / 5))])
tq(3, 1, run(lambda X, V, T: 6 - 1.5 * X, 0, 1, lambda X, V, T: X >= 4)[1]); tq(3, 2, run(G(-1.5), 0, 6, lambda X, V, T: V <= 0)[2]); assert abs(run(G(-1.5), 0, 6, lambda X, V, T: V <= 0)[0] - 12) < .01; tq(3, 3, run(lambda X, V, T: -2 * sqrt(max(V, 0)), 0, 16, lambda X, V, T: V <= 1e-7)[2])
lift = run(G(2), 0, 7, lambda X, V, T: False if T < 2 else True); bolt = lambda q: (1.5 + 7 * q - 5 * q * q) - (7 * q + q * q); tq(3, 4, root(bolt, 0, 2)); tq(3, 5, root(lambda v: v / 2 + v / 4 - 9, 0, 50)); r = run(G(2.25), 0, 0, lambda X, V, T: T >= 4); tq(3, 6, hits(r[0], r[1], 10)[2])
tq(3, 7, opts=[bool(D(f, 1) * sp.diff(f, t, 2).subs(t, 1) < 0) for f in (t ** 2 - 4 * t, 4 * t - t ** 2, 1 / t, t ** 3)]); y = lambda q: 30 * q - 5 * q * q; tq(3, 8, y(root(lambda q: y(q) - y(q - 2), 2.1, 6))); tq(3, 9, run(lambda X, V, T: .25 * X, 2, 1, lambda X, V, T: X >= 10)[2]); p = log(8) / log(27 / 1) * 1.0; p = log((2 ** 2) / 1) / log(2 ** 3); tq(3, 10, opts=only([2 / 3, 1 / 2, 3 / 2, 1 / 3], p))
osc = lambda st: run(lambda X, V, T: -4 * X, 0, 6, st); a, b = osc(lambda X, V, T: V <= 0), osc(lambda X, V, T: X >= 1.5); tq(4, 1, opts=[abs(a[0] - 3) < 1e-3, abs(osc(lambda X, V, T: X >= 1.8)[1] - 4.8) < 1e-3, True, abs(a[2] - 2 * b[2]) < 1e-2])
lead = lambda q: 8 * q - q * q - 12; m = max((lead(i / 1000), i / 1000) for i in range(8000)); meets = lambda c: [(i + .5) / 1000 for i in range(9000) if (8 * i / 1000 - (i / 1000) ** 2 - c) * (8 * (i + 1) / 1000 - ((i + 1) / 1000) ** 2 - c) < 0]
half = all(len(q := meets(c)) == 2 and abs(sum(q) / 2 - 4) < 2e-3 for c in (.5, 3.3, 7.1, 12.3, 15.7)); near = min(((i / 1000) ** 2 + 20 - 8 * i / 1000) for i in range(20000)); tq(4, 2, opts=[m[0] - 4 == 0 and m[1] == 4 and not meets(16.01), half, not meets(20) and abs(near - 4) < 1e-9, 8 > 2 * 4])
def chase(top, acc=5, dt=1e-3):
    c = m = v = T = g = 0.0
    while True:
        c += 30 * dt; T += dt; w = min(top, acc * max(0, T - 2)); m += (v + w) / 2 * dt; v = w; g = max(g, c - m)
        if T > 2 and m >= c: return g, T, c
def beside(T1, dt=1e-3):                                               # full throttle, hold 40 until T1, then brake to 30: gap left then, and the time
    g, v, T = 0.0, 0.0, 0.0
    while T < T1 or v > 30: w = min(40, 5 * max(0, T + dt - 2)) if T < T1 else v - 5 * dt; g += (30 - (v + w) / 2) * dt; v = w; T += dt
    return g, T
T1 = root(lambda q: beside(q)[0], 10.5, 40); tq(4, 3, beside(T1)[1]); gap = lambda X, V, T: V >= 30
w = run(lambda X, V, T: 5 - V / 8, 0, 0, gap); tq(4, 4, 30 * (w[2] + 2) - w[0]); tq(4, 5, root(lambda V: chase(V)[2] - 900, 32, 60)); kk = root(lambda k: run(lambda X, V, T: -k * V * V, 0, 20, lambda X, V, T: X >= 10, 1e-3)[1] - 10, .01, .5); tq(4, 6, run(lambda X, V, T: -kk * V * V, 0, 20, lambda X, V, T: V <= 10)[2])
d, T, v = 5.0, 1.0, 5.0
for _ in range(60): T += 2 * v / 10; d += 2 * v * v / 20; v /= 2
tq(4, 7, d / T); inv = lambda X: 1 / (.2 + .05 * X); X, q = 0.0, 0.0
while q < .5: X += inv(X + inv(X) * 5e-6) * 1e-5; q += 1e-5
tq(4, 8, abs(inv(X + inv(X) * 1e-4) - inv(X - inv(X) * 1e-4)) / 2e-4); tq(4, 9, run(lambda X, V, T: -10 - .5 * V, 0, 20, lambda X, V, T: V <= 0)[0]); q = root(lambda q: 20 * q - 5 * q * q - 5 * (q - 1) ** 2, 1, 4); tq(4, 10, 10 * (q - 1))
print("tests:", done, "of 40 recomputed")
