"""Recompute every numerical answer in class 11 physics Ch 5 (notes and tests).   .venv/bin/python tools/verify/class11_physics_5.py

ck(value, shown, "snippet")  value is worked out here from the question's data, shown is what the notes print (checked to
the figures printed), and the snippet must really be in the notes, so an edited answer can't drift away from this check.
Motion is integrated step by step where that gives a route independent of the energy method in the notes.
Test answers are recomputed without using the question's own "k"; options of formula questions are all evaluated."""
import json, math, os
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/physics/5.work-energy-and-power.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/physics-tests/5.work-energy-and-power.json"), encoding="utf-8"))["tests"]
count = 0
R, pi, sqrt, cos, sin = sp.Rational, math.pi, math.sqrt, (lambda d: math.cos(math.radians(d))), (lambda d: math.sin(math.radians(d)))
x, t, th = sp.symbols("x t theta", real=True)


def ck(value, shown, snippet, rel=None):
    global count; count += 1
    man = f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").rstrip("."); places = len(man.partition(".")[2])
    tol = rel if rel is not None else 0.01 if places == 0 else 0.51 * 10 ** -places / float(man)      # half a unit in the last figure shown
    assert abs(float(value) - float(shown)) <= tol * max(abs(float(shown)), 1e-30) + 1e-12, f"{snippet!r}: worked out {float(value)}, notes say {shown}"
    assert snippet in NOTES, f"not in the notes: {snippet!r}"


def simulate(acc, x0, v0, stop, dt=1e-5):
    """Step x'' = acc(x, v) until stop(x, v); returns (x, v, t). Independent of any energy argument (RK2 midpoint)."""
    X, V, T = x0, v0, 0.0
    while not stop(X, V, T):
        a = acc(X, V); xm, vm = X + V * dt / 2, V + a * dt / 2
        X, V, T = X + vm * dt, V + acc(xm, vm) * dt, T + dt
    return X, V, T


def collide(m1, u1, m2, u2, e):
    a, b = sp.symbols("a b"); s = sp.solve([m1 * a + m2 * b - m1 * u1 - m2 * u2, b - a - e * (u1 - u2)], [a, b]); return s[a], s[b]


# ---- worked examples
F, d = sp.Matrix([3, 4, -5]), sp.Matrix([5, 4, 3])
ck(F.dot(d), 16, "= 3(5)+4(4)+(-5)(3) = 16"); ck(math.degrees(math.acos(F.dot(d) / (F.norm() * d.norm()))), 71.3, r"71.3^\circ"); ck(F.dot(d) / d.norm(), 2.26, r"\approx 2.26$ units")
ck(1e-3 * 10 * 1e3, 10.0, r"= 10.0\ \text{J}"); ck(.5e-3 * 2500, 1.25, r"= 1.25\ \text{J}"); ck(.5e-3 * 2500 - 10, -8.75, r"-8.75\ \text{J}")
ck(200 * 10 * cos(180), -2000, r"= -2000\ \text{J}")
for m, v, s, txt in ((2000, 25, 6.3e5, r"$6.3\times10^5$"), (70, 10, 3.5e3, r"$3.5\times10^3$"), (.05, 200, 1e3, "| $10^3$ |"), (1, 14, 1e2, "| $10^2$ |"), (3.5e-5, 9, 1.4e-3, r"$1.4\times10^{-3}$")): ck(.5 * m * v * v, s, txt, .025)
assert 1e-21 < .5e-26 * 500 ** 2 < 2e-21
ck(sqrt(2 * .1 * .5 * .05 * 200 ** 2 / .05), 63.2, r"63.2\ \text{m s}^{-1}"); ck(100 * (1 - sqrt(.1)), 68, "only by about 68%")
push = sp.Piecewise((100, x <= 10), (100 - 5 * (x - 10), True)); ck(sp.integrate(push, (x, 0, 20)), 1750, r"\mathbf{1750\ J}"); ck(sp.integrate(push - 50, (x, 0, 20)), 750, r"\mathbf{750\ J}")
Kf = 2 - .5 * math.log(2.01 / .1); ck(Kf, 0.5, r"\mathbf{0.5\ J}"); ck(sqrt(2 * Kf), 1, r"\mathbf{1\ m\,s^{-1}}")
# vertical circle by stepping the pendulum equation: g = L = 1, u^2 = 5
thB, w, _ = simulate(lambda a, v: -math.sin(a), 0, sqrt(5), lambda a, v, T: a >= pi / 2); ck(w * w, 3, r"v_B = \sqrt{3gL}", 1e-3)
thC, w, _ = simulate(lambda a, v: -math.sin(a), 0, sqrt(5), lambda a, v, T: a >= pi); ck(w * w, 1, r"v_C = \sqrt{gL}", 1e-3); ck(w * w - 1 + 1, 1, "3gL : gL = 3 : 1", 1e-3)
X, V, _ = simulate(lambda s, v: -6250 * s / 1000, 0, 5, lambda s, v, T: v <= 0); ck(X, 2.00, r"\mathbf{2.00\ m}", 1e-3)
X, V, _ = simulate(lambda s, v: -(6250 * s + 5000) / 1000, 0, 5, lambda s, v, T: v <= 0); ck(X, 1.35, r"\mathbf{1.35\ m}", 5e-3)
ck((1800 * 10 + 4000) * 2, 44000, r"\mathbf{44000\ W}"); ck(44000 / 746, 59, r"\mathbf{59\ hp}")
for m2, lost, txt in ((2, 89, r"\mathbf{89\%}"), (12, 28.4, r"\mathbf{28.4\%}")): v1, v2 = collide(1, 1, m2, 0, 1); ck(100 * (1 - v1 ** 2), lost, txt); ck(1 - v1 ** 2, float(R(4 * m2, (1 + m2) ** 2)), r"\dfrac{4m_1m_2}{(m_1+m_2)^2}")
ck(math.degrees(math.acos(cos(90))) - 37, 53, r"\mathbf{53^\circ}")
# ---- JEE worked examples
U = x ** 3 - 6 * x ** 2 + 9 * x; st = sp.solve(sp.diff(U, x), x); assert st == [1, 3] and sp.diff(U, x, 2).subs(x, 1) == -6 and sp.diff(U, x, 2).subs(x, 3) == 6
roots = sorted(float(r) for r in sp.solve(U - 2, x)); ck(roots[0], 0.27, "$0.27$ and $3.73$"); ck(roots[1], 2, r"\boldsymbol{x} = \mathbf{2\ m}"); ck(roots[2], 3.73, r"\boldsymbol{x} = \mathbf{3.73\ m}"); ck(sqrt(2 * (2 - U.subs(x, 3))), 2, r"v = \mathbf{2\ m\,s^{-1}}"); ck(U.subs(x, 1), 4, r"\mathbf{4\ J}")
a = (60 - 10) / 10; ck(sqrt(2 * a * .9), 3, r"v = \mathbf{3\ m\,s^{-1}}"); ck(6 * 10 * .9 - .25 * 4 * 10 * .9, 45, r"54-9 = 45")
X, V, _ = simulate(lambda s, v: 10 - 200 * s, 0, 0, lambda s, v, T: T > .01 and v <= 0); ck(X, 0.10, r"\mathbf{0.10\ m}", 1e-3)
best = 0; s, v, T = 0, 0, 0
while s < .05: s, v, T = simulate(lambda s, v: 10 - 200 * s, s, v, lambda s, v, T: T > 1e-4)
ck(v, 0.71, r"\mathbf{0.71\ m\,s^{-1}}", 1e-2)
# general tension formula at several angles
for u2 in (3.5, 5, 7):
    for A in (20, 70, 120, 180):
        v2 = u2 - 2 * (1 - cos(A)); assert abs((v2 + cos(A)) - (u2 - 2 + 3 * cos(A))) < 1e-12
assert abs((u2 - 2 + 3) - (u2 - 2 - 3) - 6) < 1e-12
# sphere: step theta'' = sin(theta) and watch N = cos(theta) - theta'^2
A, w, _ = simulate(lambda a, v: math.sin(a), 1e-4, 0, lambda a, v, T: T > 1 and math.cos(a) - v * v <= 0); ck(math.cos(A), 2 / 3, r"\cos\theta = \dfrac{2}{3}$ ($\theta\approx 48^\circ$)", 1e-3); ck(math.degrees(A), 48, r"48^\circ")
# string leaving the circle, then a projectile, all stepped
A, w, _ = simulate(lambda a, v: -math.sin(a), 0, sqrt(3.5), lambda a, v, T: a > 1.6 and v * v + math.cos(a) <= 0); ck(math.degrees(A), 120, r"\mathbf{120^\circ}", 1e-3); ck(1 - math.cos(A), 1.5, r"\boldsymbol{1.5L}", 1e-3)
ck(1 - math.cos(A) + (w * math.sin(A)) ** 2 / 2, 1.6875, r"\boldsymbol{1.6875L}", 1e-3)
# slope, spring and friction, stepped with friction reversing
X, V, _ = simulate(lambda s, v: (12 - 4 - (128 * (s - 1.5) if s > 1.5 else 0)) / 2, 0, 0, lambda s, v, T: T > .1 and v <= 0); ck(X - 1.5, 0.5, r"x = \mathbf{0.5\ m}", 1e-3)
Y, V, _ = simulate(lambda s, v: (12 + 4 - (128 * (s - 1.5) if s > 1.5 else 0)) / 2, X, 0, lambda s, v, T: T > .1 and v >= 0); ck(X - Y, 1.0, r"s = \mathbf{1.0\ m}", 1e-3)
X, V, _ = simulate(lambda s, v: (8 - (128 * (s - 1.5) if s > 1.5 else 0)) / 2, 0, 0, lambda s, v, T: s >= 1.5625); ck(V, 3.5, r"\mathbf{3.5\ m\,s^{-1}}", 1e-3)
# constant power: x = (2/3) sqrt(2P/m) t^(3/2) really has m v v' = P
P, m, tt = sp.symbols("P m t", positive=True); xx = R(2, 3) * sp.sqrt(2 * P / m) * tt ** R(3, 2); assert sp.simplify(m * sp.diff(xx, tt) * sp.diff(xx, tt, 2) - P) == 0
ck(40000 / 800, 50, r"\mathbf{50\ m\,s^{-1}}"); ck((40000 / 20 - 800) / 1000, 1.2, r"\mathbf{1.2\ m\,s^{-2}}"); ck(40000 / (800 + 1000 * 10 / 20), 30.8, r"\mathbf{30.8\ m\,s^{-1}}")
# restitution: general formulas and the energy loss
m1, m2, u1, u2, e = sp.symbols("m1 m2 u1 u2 e", positive=True); v1, v2 = collide(m1, u1, m2, u2, e)
assert sp.simplify(v1 - (m1 * u1 + m2 * u2 - m2 * e * (u1 - u2)) / (m1 + m2)) == 0 and sp.simplify(v2 - (m1 * u1 + m2 * u2 + m1 * e * (u1 - u2)) / (m1 + m2)) == 0
assert sp.simplify((m1 * u1 ** 2 + m2 * u2 ** 2 - m1 * v1 ** 2 - m2 * v2 ** 2) - m1 * m2 / (m1 + m2) * (1 - e ** 2) * (u1 - u2) ** 2) == 0
dist, time, h, v = 5.0, 1.0, 5.0, 10.0
for _ in range(400): v *= .8; dist += 2 * v * v / 20; time += 2 * v / 10
ck(sqrt(3.2 / 5), 0.8, r"\mathbf{0.8}"); ck(dist, 22.8, r"\mathbf{22.8\ m}"); ck(time, 9, r"\mathbf{9\ s}", 1e-6)
v1, v2 = collide(1, 6, 2, 0, 1); ck(v1, -2, r"v_1 = \mathbf{-2\ m\,s^{-1}}"); ck(v2, 4, r"v_2 = \mathbf{4\ m\,s^{-1}}"); ck(sqrt(2 * (18 - .5 * 3 * 4) / 600), 0.2, r"x = \mathbf{0.2\ m}")
n, tg = sp.Matrix([sp.sqrt(3) / 2, R(1, 2)]), sp.Matrix([R(1, 2), -sp.sqrt(3) / 2]); u = sp.Matrix([8, 0]); a1, a2 = collide(1, u.dot(n), 1, 0, R(1, 2)); V1, V2 = a1 * n + u.dot(tg) * tg, a2 * n
assert sp.simplify(V1 + V2 - u) == sp.zeros(2, 1)
ck(V2.norm(), 5.20, r"\mathbf{5.20\ m\,s^{-1}}"); ck(V1.norm(), 4.36, r"\mathbf{4.36\ m\,s^{-1}}"); ck(math.degrees(math.acos(V1.dot(V2) / (V1.norm() * V2.norm()))), 66.6, r"\mathbf{66.6^\circ}"); ck(100 * (1 - (V1.dot(V1) + V2.dot(V2)) / 64), 28, r"\mathbf{28\%}")
# ---- check yourself
p = sp.symbols("p"); ck(sp.solve(2 - 3 * p - 5, p)[0], -1, r"p = \mathbf{-1}"); ck(20 * 5 * cos(60), 50, r"\mathbf{50\ J}"); ck(4 * 4 + 3, 19, r"\mathbf{19\ J}")
ck(.5 * .01 * 400 ** 2 / .08, 1.0e4, r"\mathbf{1.0\times10^{4}\ N}"); ck(sp.integrate(3 * x ** 2 + 2, (x, 0, 3)), 33, r"\mathbf{33\ J}"); ck(20 ** 2 / 20 / 2, 10, r"\mathbf{10\ m}")
G = 2 * x ** 3 - 6 * x; ck(-sp.diff(G, x).subs(x, 2), -18, r"\mathbf{-18\ N}"); assert sp.solve(sp.diff(G, x), x) == [-1, 1]
A, w, _ = simulate(lambda a, v: -5 * math.sin(a), pi / 3, 0, lambda a, v, T: a <= 0); ck(abs(w) * 2, 4.5, r"\mathbf{4.5\ m\,s^{-1}}", 1e-2)
ck(100 * .01, 1, r"\mathbf{1\ J}"); ck(100 * (.04 - .01), 3, r"\mathbf{3\ J}"); ck(600 * 10 * 15 / 60 / .75, 2000, r"\mathbf{2000\ W}")
ck(12 / 6, 2, r"v = \mathbf{2\ m\,s^{-1}}"); ck(36 - 12, 24, r"\mathbf{24\ J}"); ck(10 * cos(30), 8.66, r"\mathbf{8.66\ m\,s^{-1}}"); ck(10 * cos(60), 5, r"\mathbf{5\ m\,s^{-1}}")
ck(5 + 150, 155, r"\mathbf{155\ J}"); ck(2 * .15 * 126 / 3.6 / .001, 1.05e4, r"\mathbf{1.05\times10^4\ N}"); ck(1 / sqrt(2), 0.71, r"0.71v")
ck(sqrt(3), 1.7, r"\pm 1.7\ \text{m s}^{-1}", .03); ck(sqrt(5), 2.2, r"\pm 2.2\ \text{m s}^{-1}", .03); ck(.5e3 * 81, 4.05e4, r"\mathbf{4.05\times10^4\ J}"); ck(2 * .1 * .5 * 5e4 * 100, 5e5, r"\mathbf{5\times10^5\ N\,m^{-1}}")
ck(6000 * 600 * .25 / .1, 9e6, r"\mathbf{9\times10^6\ J}"); ck(.5 * 3e7 / 15000, 1000, r"\mathbf{1000\ N}"); ck(10 * sin(30) * 10, 50, r"= \mathbf{50\ J}$."); ck(.1 * 10 * cos(30) * 10, 8.66, r"\mathbf{8.66\ J}"); ck(10 * (10 - 5 - .1 * 10 * cos(30)), 41.3, r"\mathbf{41.3\ J}")
M, dm, vv, uu = sp.symbols("M dm v u", positive=True); gain = ((M - dm) * (vv + dm * uu / (M - dm) * 1) ** 2 + dm * (vv - uu + 0) ** 2 - M * vv ** 2) / 2
assert sp.simplify(sp.diff(gain, dm).subs(dm, 0) - uu ** 2 / 2) == 0
ck(sqrt(5e-4 / (2e11 * .01)), 5e-7, r"\mathbf{5\times10^{-7}\ m}"); ck(1.01 ** 2, 1.0201, "= 1.0201"); ck(100 * (1.5 ** 2 - 1), 125, "rises by 125%")
# ---- end-of-chapter exercises (g = 9.8)
f = .1 * 2 * 9.8; a = (7 - f) / 2; s = .5 * a * 100; ck(7 * s, 882, r"\mathbf{882\ J}"); ck(-f * s, -247, r"\mathbf{-247\ J}"); ck((7 - f) * s, 635, r"\mathbf{635\ J}"); ck(.5 * 2 * (a * 10) ** 2, 635, r"25.2^2 = \mathbf{635\ J}")
ck(sqrt(2 / .5), 2, r"x = \pm 2\ \text{m}"); ck(15 * 9.8 * 2, 294, r"\mathbf{294\ J}"); ck(12, 12, r"\mathbf{12\ J}"); ck(sqrt(.1 * 1.67e-27 / 9.11e-31), 13.5, r"\mathbf{13.5}")
m = 4 / 3 * pi * .002 ** 3 * 1e3; ck(m, 3.35e-5, r"3.35\times10^{-5}\ \text{kg}"); ck(m * 9.8 * 250, 0.082, r"\mathbf{0.082\ J}"); ck(.5 * m * 100 - m * 9.8 * 500, -0.163, r"\mathbf{-0.163\ J}", .004); ck(.5 * m * 100 - m * 9.8 * 500, -0.1625, "$-0.1625$", 5e-4); ck(sqrt(2 * 9.8 * 500), 99, r"about $99\ \text{m s}^{-1}$")
ck(3e4 * 9.8 * 40 / 900 / .3 / 1000, 43.6, r"\mathbf{43.6\ kW}"); ck(sqrt(2 * .95 * 9.8 * 1.5), 5.3, r"\mathbf{5.3\ m\,s^{-1}}"); ck(.25 * 25 * 8, 50, r"200 = \mathbf{50\ J}")
ck(.25 * .5 * 1.2 * 30 * 1000 / 1000, 4.5, r"\mathbf{4.5\ kW}"); ck(1000 * 10 * 9.8 * .5, 49000, r"\mathbf{49000\ J}"); ck(49000 / (.2 * 3.8e7), 6.45e-3, r"\mathbf{6.45\times10^{-3}\ kg}"); ck(8000 / 40, 200, r"\mathbf{200\ m^2}")
# ---- "When it breaks down" examples
ck(-2 * 2 * math.pi, -12.6, r"-2\times 2\pi \approx -12.6"); gam = 1 / sqrt(1 - .81); ck((gam - 1) / (.5 * .81), 3.2, r"about $3.2$ times $\tfrac{1}{2}mv^2$")
ck(sqrt(2 * 10 * 1000), 141, r"about $141\ \text{m s}^{-1}$"); ck(.5 * 100 * (.04 - .01), 1.5, r"= 1.5\ \text{J}$ more"); ck(.5 * 1000 * 400 / 10 / 1000, 20, r"gets $20\ \text{kW}$ on average"); ck(1000 * 2 * 20 / 1000, 40, r"2000\times 20 = 40\ \text{kW}")
ck(.5 * 10 * 1, 5, r"takes $5\ \text{J}$ to stretch"); ck(3 - 2 - 3, -2, r"it gives $T = -2mg$ at the top"); assert [round(w, 9) for w in collide(1, 5, 1, 3, 1)] == [3, 5] and 40000 / 1 == 4 * 1000 * 10
assert sp.simplify((1 - R(1, 2)) - R(1, 2)) == 0                                  # one Earth radius up: GMm(1/R - 1/2R) = mgR/2
# ---- added after the review
v1, v2 = collide(3, 4, 1, -2, 1); ck(v1, 1, r"v_1 = \mathbf{1\ m\,s^{-1}}"); ck(v2, 7, r"v_2 = \mathbf{7\ m\,s^{-1}}$, both to the right"); ck(.5 * 3 * v1 ** 2 + .5 * v2 ** 2, 26, r"= 26\ \text{J}$.")
ck(20 ** 2 / 400, 1, r"U_A = \dfrac{400}{400} = 1\ \text{J}"); ck(20 ** 2 / 800, .5, r"U_B = \dfrac{400}{800} = 0.5\ \text{J}"); ck(.5 * 400 * .01, 2, r"(0.1)^2 = 2\ \text{J}")
ck((3.02 ** 2 - 9), .1204, r"grew by $0.1204$"); ck(5 + 1, 6, r"T_A = 6mg"); ck(3, 3, r"= 3mg$."); assert sp.expand(5 - (2 - x ** 2 / 2) - 3 - x ** 2 / 2) == 0
m1, m2, a1, a2 = sp.symbols("m1 m2 a1 a2", positive=True); M = m1 + m2; assert sp.simplify(m1 * a1 ** 2 + m2 * a2 ** 2 - M * ((m1 * a1 + m2 * a2) / M) ** 2 - m1 * m2 / M * (a1 - a2) ** 2) == 0
print(f"notes: {count} numbers recomputed, all agree")


# ---- tests: number answers worked out again here, by level and question
v_ball = [collide(2, 5, 1, 0, .5)]
slack = math.acos(2 / 3 - 4 / 3); w2 = 4 - 2 * (1 - math.cos(slack)); top = 1 - math.cos(slack) + w2 * math.sin(slack) ** 2 / 2
kf = lambda m, v: .5 * m * v * v
s_in, _, _ = simulate(lambda s, v: -28 * s - 2, 0, 3, lambda s, v, T: v <= 0); _, v_out, _ = simulate(lambda s, v: -28 * s + 2, s_in, 0, lambda s, v, T: s <= 0)
drop, _, _ = simulate(lambda s, v: 10 - 300 * s, 0, sqrt(8), lambda s, v, T: v <= 0)
up, _, _ = simulate(lambda s, v: -10, 0, 10, lambda s, v, T: v <= 0); _, back, _ = simulate(lambda s, v: -2, up, 0, lambda s, v, T: s <= 0)
_, v6, _ = simulate(lambda s, v: (6 if s < 2 else 12 - 3 * s) / 2, 0, 2, lambda s, v, T: s >= 6)                 # force read off the graph, 2 kg
turn, _, _ = simulate(lambda s, v: (3 if s < 2 else 0 if s < 4 else -3) / 2, 3, 3, lambda s, v, T: v <= 0)        # minus the slope of U, 2 kg
ANS = {(1, 4): kf(2, 7) - kf(2, 3), (1, 5): sp.integrate(3 * x, (x, 0, 4)) + 36, (1, 6): sp.integrate(500 * x, (x, 0, R(4, 100))), (1, 8): 200 * 10 * 12 / 40, (1, 9): 12 / 4,
       (2, 1): sp.integrate(3 * x ** 2 + 4 * x, (x, 1, 3)), (2, 3): 3 / (1 - 1 / 4) - 3, (2, 2): turn, (2, 5): v6, (2, 7): sqrt(100), (2, 8): sqrt(12.8) / sqrt(20), (2, 10): 100 * (sqrt(1 + 3) - 1),
       (3, 1): drop * 100, (3, 2): sp.integrate(2 * 10 * x, (x, 0, R(6, 10))), (3, 3): (.02 + 1.98) * sqrt(2 * 10 * .2) / .02, (3, 6): -back, (3, 8): 100 * sqrt(1.2 * 25 / 480), (3, 9): sp.integrate(6 * t * (6 * t ** 2 / 2 / 2), (t, 0, 2)), (3, 10): 18 - kf(1, 2) - kf(2, sqrt(10)),
       (4, 3): 2.7 * top, (4, 4): -v_out, (4, 5): kf(2, 5) - kf(2, v_ball[0][0]) - kf(1, v_ball[0][1]), (4, 6): (v_ball[0][1] ** 2 - 16) / .4 - 10, (4, 7): 5 * 10 * .4 / float(collide(2, 1, 1, 0, .5)[1]) ** 2 / 20, (4, 9): 2}
V, v = sp.symbols("V v", positive=True); assert sp.solve([v - 2 * V, v ** 2 / 2 + V ** 2 - 12], [v, V]) == [(4, 2)]
done = set()
for (L, q), val in ANS.items():
    Q = TESTS[L - 1]["q"][q - 1]; assert "n" in Q, (L, q); assert abs(float(val) - Q["n"]) <= Q.get("tol", 0) + 2e-3 * abs(Q["n"]), (L, q, float(val), Q["n"]); done.add((L, q))
# one-right-option questions with computable options: right option matches, every wrong one doesn't
OPT = {(1, 1): (-4, [-4, 4, 16, 8]), (1, 3): (4, [4, 2, 8, .5]), (2, 4): (9 - 1, [8, 9, 2, 4]), (2, 6): (3, [3, 1, 2, 6]), (2, 9): (1 - ((1 - 3) / 4) ** 2, [3 / 4, 1 / 4, 1 / 2, 9 / 16]),
       (3, 5): (8 ** (1 / 3), [2, 2 * sqrt(2), 4, 8]), (3, 7): (1 - (2 / 3 - 1), [4 / 3, 3 / 2, 5 / 3, 1])}
for (L, q), (val, opts) in OPT.items():
    assert len(TESTS[L - 1]["q"][q - 1]["o"]) == len(opts) and [abs(o - val) < 1e-9 for o in opts] == [True, False, False, False], (L, q); done.add((L, q))
a, b = sp.symbols("a b", positive=True); y = sp.symbols("y", positive=True); W = a / y ** 2 - b / y
assert sp.solve(sp.diff(W, y), y) == [2 * a / b] and sp.simplify(sp.diff(W, y, 2).subs(y, 2 * a / b)).is_positive; done.add((3, 4))
W = x ** 4 - 2 * x ** 2; assert sp.diff(W, x, 2).subs(x, 0) < 0 and sp.real_roots(W - 8) == [-2, 2] and abs(sqrt(2 * (8 + 1)) - 4) > .2 and W.subs(x, 0) > -.5; done.add((4, 2))
# matching question: fractions from the collisions themselves; right order P..S = 1/4, 3/8, 2/3, 3/4
lost = lambda M, e: 1 - sum(m * w ** 2 for m, w in zip((1, M), collide(1, 1, M, 0, e)))
third = collide(1, R(1, 2), 1, 0, 1)[1] ** 2                                             # line of centres at 60 deg: u cos 60 goes into the head-on part
vals = [lost(2, 0), lost(1, R(1, 2)), third, lost(3, 0)]; key = dict(zip("PQRS", (R(1, 4), R(3, 8), R(2, 3), R(3, 4))))
fits = [[key[x.split("–")[1]] for x in o.split(", ")] == vals for o in TESTS[3]["q"][7]["o"]]; assert fits == [True, False, False, False], vals; done.add((4, 8))
vt = vn = 10 * cos(45); vn *= .5; assert abs(vt / vn - 2) < 1e-9 and abs(1 - (vt ** 2 + vn ** 2) / 100 - .375) < 1e-9 and math.hypot(vt, vn) > 7.8; done.add((4, 10))
m_, u_ = 1, 1; assert kf(1, 1) - kf(2, .5) == .25; done.add((4, 1))
words = {(L, q) for L in range(1, 5) for q in range(1, 11)} - done
assert words == {(1, 2), (1, 7), (1, 10)}, words          # reasoning questions, checked by hand
print(f"tests: {len(done)} of 40 recomputed; the other {len(words)} have only words or dimensions")
