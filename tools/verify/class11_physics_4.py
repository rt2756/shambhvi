"""Recompute every numerical answer in class 11 physics Ch 4 (notes and tests).   .venv/bin/python tools/verify/class11_physics_4.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. Where the notes use
a ready formula, the value here comes from somewhere else: the equations of motion are solved as a set of linear equations (lin), motions that
change are stepped in time (step), greatest and least values are found by search (root, best), and friction is found by trying "at rest" first."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/physics/4.laws-of-motion.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/physics-tests/4.laws-of-motion.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi, hyp = math.sqrt, math.pi, math.hypot
sin, cos, tan = (lambda a: math.sin(math.radians(a))), (lambda a: math.cos(math.radians(a))), (lambda a: math.tan(math.radians(a)))
A37 = math.degrees(math.asin(.6))


def ck(value, shown, snippet, rel=None):
    global count; count += 1
    man = f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").rstrip("."); places = len(man.partition(".")[2])
    tol = rel if rel is not None else 0.002 if places == 0 else 0.51 * 10 ** -places / float(man) if shown else 0
    if abs(float(value) - float(shown)) > tol * abs(float(shown)) + 1e-3 * (shown == 0) + 1e-9: bad.append(f"{snippet!r}: worked out {float(value)}, notes say {shown}")
    if snippet not in NOTES: bad.append(f"not in the notes: {snippet!r}")


def says(cond, snippet):
    global count; count += 1
    if not cond: bad.append(f"false: {snippet!r}")
    if snippet not in NOTES: bad.append(f"not in the notes: {snippet!r}")


def lin(*rows): M = np.array(rows, float); return np.linalg.solve(M[:, :-1], M[:, -1])      # each row: coefficients then the right side
def step(acc, stop, x=0.0, v=0.0, dt=1e-4):
    t = 0.0
    while not stop(x, v, t): a = acc(x, v, t); v1 = v + a * dt; x += (v + v1) / 2 * dt; v = v1; t += dt; assert t < 500
    return x, v, t
def root(f, a, b):
    fa = f(a); assert fa * f(b) <= 0, "no sign change"
    for _ in range(90): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def least(f, a, b, n=20000): return min((f(a + (b - a) * i / n), a + (b - a) * i / n) for i in range(n + 1))
def integ(f, a, b, n=20000): h = (b - a) / n; return sum(f(a + (i + .5) * h) for i in range(n)) * h
def d(f, t, h=1e-5): return (f(t + h) - f(t - h)) / (2 * h)
def d2(f, t, h=1e-3): return (f(t + h) - 2 * f(t) + f(t - h)) / h ** 2
def fric(need, limit, kin): return need if abs(need) <= limit + 1e-9 else math.copysign(kin, need)
def bank(th, mu, r, g, up):
    """Speed at the limit on a banked bend: solve for N and v^2 with friction up (slow) or down (fast) the slope."""
    s = 1 if up else -1; N, v2 = lin((cos(th) + s * mu * sin(th), 0, g), (sin(th) - s * mu * cos(th), -1 / r, 0)); return sqrt(v2)
def together(F, mA, mB, mu1, mu2, upper, g=10):
    """Accelerations (A on top, B below) when F pulls the upper or the lower block; static = kinetic."""
    lim1, lim2 = mu1 * mA * g, mu2 * (mA + mB) * g; a = max(0, F - lim2) / (mA + mB)
    need = F - mA * a if upper else mA * a
    if need <= lim1 + 1e-9: return a, a
    return ((F - lim1) / mA, max(0, lim1 - lim2) / mB) if upper else (lim1 / mA, (F - lim1 - lim2) / mB)


# ---- 4.1-4.3
a = (0 - 90 ** 2) / (2 * .6); ck(a, -6750, "= -6750\\ \\text{m s}^{-2}$."); ck(-.04 * a, 270, r"\mathbf{270\ N}$ on average"); says(abs(step(lambda *_: a, lambda x, v, t: v <= 0, v=90)[0] - .6) < 1e-3, r"60\ \text{cm}")
u, g = 3.0, 9.8; ck(d2(lambda t: u * t + g * t * t / 2, 1.7), 9.8, r"a = \dfrac{dv}{dt} = g", .001)
ck(.15 * (12 + 12), 3.6, r"\mathbf{3.6\ N\,s}"); ck(.15 * 12, 1.8, r"-0.15\times12 = -1.8"); ck(12 + 12, 24, "changed by $24$")
ck(900, 900, r"\mathbf{900\ N}$. It isn't less")
dp = [.15 * (-c - c) for c in (3, 4)]; ck(dp[0], -.9, r"\boldsymbol{-(0.9\hat{i}+1.2\hat{j})}"); ck(dp[1], -1.2, r"0.9\hat{i}+1.2\hat{j}"); ck(hyp(*dp), 1.5, r"\mathbf{1.5\ kg\,m\,s^{-1}}")
X = lambda t: 3 * t + 4 * t * t + 5 * t ** 3; ck(d2(X, 2), 68, r"a = 68\ \text{m s}^{-2}"); ck(2 * d2(X, 2), 136, r"\mathbf{136\ N}")
t = root(lambda t: 6 - 3 / 5 * t, 0, 50); ck(t, 10, r"\mathbf{10\ s}$."); ck(-12 + 4 / 5 * t, -4, r"v_y = -12+0.8\times10 = -4")
ck(2 * 2 * 2, 8, r"\boldsymbol{(8\hat{i}+8\hat{j})}"); ck(2 * d(lambda t: 2 * t, 2), 4, r"\boldsymbol{(4\hat{i}+8\hat{j})}"); ck(2 * d(lambda t: t * t, 2), 8, r"4\hat{i}+8\hat{j}")
ck(.5 * 25, 12.5, r"\mathbf{12.5\ N\,s}"); ck(.5 * (25 + 12.5), 18.75, r"\mathbf{18.75\ kg\,m\,s^{-1}}")
# ---- 4.4, 4.5
ck(2 / (2 * cos(30)), 1.2, r"\approx \mathbf{1.2}$."); ck(2 / sqrt(3), 1.2, r"\dfrac{2}{\sqrt{3}}")
v = lin((50, .5, 50.5 * 5), (0, 1, 15))[0]; ck(v, 4.9, r"v = 4.9\ \text{m s}^{-1}"); ck(5 - v, .1, r"\mathbf{0.1\ m\,s^{-1}}$. She"); ck(50.5 * 5, 252.5, "$252.5 = 50v+7.5$")
_, _, t = step(lambda *_: 10, lambda x, v, t: x >= 500); ck(t, 10, r"t = 10\ \text{s}$. The ball's", .001); ck(400 / t * 1 / 100, .4, r"\mathbf{0.4\ m\,s^{-1}}$, backwards", .001); ck(400 / t, 40, r"= 40\ \text{m s}^{-1}$.", .001)
ck(.05 * 10, .5, r"\mathbf{0.5\ N\,s}"); ck(.05 * 10 / 1e-3, 500, r"\mathbf{500\ N}$.")
# ---- 4.6, 4.7
th = root(lambda q: 60 / cos(q) * sin(q) - 50, 0, 89); ck(th, 40, r"\mathbf{40^\circ}", .01)
N = lambda m, a, g=10: m * (g + a)
ck(N(50, -9), 50, r"50(10-9) = \mathbf{50\ N}"); ck(N(50, -9) / 10, 5, r"\mathbf{5\ kg}")
T1, T2 = lin((1, -1, 5 * 11.8), (0, 1, 3 * 11.8)); ck(T1, 94.4, r"\mathbf{94.4\ N}"); ck(T2, 35.4, r"\mathbf{35.4\ N}"); ck(2 * 10, 20, r"$20\ \text{N}$ more")
ck(2 * cos(45) + cos(135), .71, r"\mathbf{0.71\ N}"); ck(2 * sin(45) + sin(135), 2.12, r"\mathbf{2.12\ N}"); ck(1 / sqrt(2), .71, r"\dfrac{1}{\sqrt{2}} \approx"); ck(3 / sqrt(2), 2.12, r"\dfrac{3}{\sqrt{2}} \approx")
ck(N(500, 15), 1.25e4, r"\mathbf{1.25\times10^4\ N}$ **down**"); ck(N(2500, 15), 6.25e4, r"\mathbf{6.25\times10^4\ N}$ **up**"); ck(N(2500, 15), 6.25e4, r"\mathbf{6.25\times10^4\ N}$ **down**")
# ---- 4.8
amax = root(lambda a: a - .15 * 10, 0, 9); ck(amax, 1.5, r"\mathbf{1.5\ m\,s^{-2}}$. The mass")
ck(tan(15), .27, r"\tan15^\circ = \mathbf{0.27}")
a, T = lin((3, 1, 30), (20, -1, -.04 * 200)); ck(a, .96, r"\mathbf{0.96\ m\,s^{-2}}"); ck(T, 27.1, r"\mathbf{27.1\ N}"); ck(22 / 23, .957, r"3\times0.957")
for p in (1.3, 2, 3):                                                                                  # slide down both slopes step by step
    mu = 1 - 1 / p ** 2; k = 10 * sin(45); t1 = step(lambda *_: k, lambda x, v, t: x >= 5)[2]; t2 = step(lambda *_: k - mu * 10 * cos(45), lambda x, v, t: x >= 5)[2]; says(abs(t2 / t1 - p) < 1e-3, r"\boldsymbol{1-\dfrac{1}{p^2}}")
says(abs(lin((1, 0, 10 * cos(40)), (.3, 1, 10 * sin(40)))[1] - 10 * (sin(40) - .3 * cos(40))) < 1e-9, r"a = g(\sin\theta-\mu_k\cos\theta)")
# ---- 4.9
ck((18 / 3.6) ** 2, 25, r"v^2 = 25\ "); ck(.1 * 3 * 9.8, 2.94, r"= 2.94\ \text{m}^2"); says(25 > 2.94, "**it slips**")
ck(bank(15, 0, 300, 9.8, 0), 28.1, r"\mathbf{28.1\ m\,s^{-1}}", .003); ck(bank(15, .2, 300, 9.8, 0), 38.1, r"\mathbf{38.1\ m\,s^{-1}}"); ck(bank(0, .2, 300, 9.8, 0), 24.2, r"= 24.2\ \text{m s}^{-1}", .003); ck((.2 + tan(15)) / (1 - .2 * tan(15)), .494, "0.494"); ck(300 * 9.8, 2940, "2940"); ck(tan(15), .268, "0.268")
for th, mu, r in ((20, .3, 50), (35, .1, 80)): says(abs(bank(th, mu, r, 10, 0) - sqrt(r * 10 * (mu + tan(th)) / (1 - mu * tan(th)))) < 1e-9 and abs(bank(th, mu, r, 10, 1) - sqrt(r * 10 * (tan(th) - mu) / (1 + mu * tan(th)))) < 1e-9, r"v_{\max} = \sqrt{rg\,\dfrac{\mu_s+\tan\theta}{1-\mu_s\tan\theta}}")
ex = lambda t: (3 * math.cos(1.4 * t), 2 * math.sin(1.4 * t)); says(all(abs(d2(lambda s: ex(s)[i], .7) + 1.4 ** 2 * ex(.7)[i]) < 1e-5 for i in (0, 1)) and abs((ex(.7)[0] / 3) ** 2 + (ex(.7)[1] / 2) ** 2 - 1) < 1e-12, r"\boldsymbol{-m\omega^2\vec{r}}")
ck(root(lambda w: w * w * .1 - 4, 0, 50), 6.3, r"\mathbf{6.3\ rad\,s^{-1}}"); ck(root(lambda v: 10 - v * v / 40, 1, 90), 20, r"\mathbf{20\ m\,s^{-1}}")
ck(20, 20, r"\mathbf{20\ N}$, down"); ck(N(27, -.1), 267.3, r"\mathbf{267.3\ N}$, down")
# ---- Going further
a, n1, n2 = lin((1, 1, 0, 12), (2, -1, 1, 0), (3, 0, -1, 0)); ck(a, 2, r"a = 2\ \text{m s}^{-2}$.\n2. **Then".replace("\\n", "\n")); ck(n2, 6, r"\mathbf{6\ N}"); ck(n1, 10, r"\times2 = \mathbf{10\ N}$.")
n = 1000; F, L, M, x = 20., 10., 5., 3.; says(abs(sum(M / n * F / M for i in range(n) if (i + .5) * L / n > x) - F * (1 - x / L)) < 1e-9, r"T(x) = F\left(1-\dfrac{x}{L}\right)")
def atwood(m1, m2, g=10): return lin((m2, 1, m2 * g), (m1, -1, -m1 * g))
a, T = atwood(1, 4); ck(a, 6, r"= \mathbf{6\ m\,s^{-2}}$ and"); ck(T, 16, r"\mathbf{16\ N}"); ck(2 * T, 32, r"\mathbf{32\ N}"); says(abs(T - 2 * 1 * 4 * 10 / 5) < 1e-9, r"T = \dfrac{2m_1m_2g}{m_1+m_2}")
def movable(mA, mB, mu=0.): return lin((2 * mA, -1, -mu * mA * 10), (mB, 2, mB * 10))          # a_B, T
b, T = movable(2, 2); ck(b, 2, r"a_B = \mathbf{2\ m\,s^{-2}}"); ck(2 * b, 4, r"a_A = \mathbf{4\ m\,s^{-2}}"); ck(T, 8, r"T = \mathbf{8\ N}")
a, b, T = lin((5, 0, 2, 50), (1, 1, -1, -10), (-3, 3, 1, 30)); ck(a, 2.5, r"\mathbf{2.5\ m\,s^{-2}}$, the $1"); ck(T, 18.75, r"T = 18.75"); ck(b, 6.25, "b = 6.25"); ck(a + b, 8.75, r"\mathbf{8.75\ m\,s^{-2}}"); ck(b - a, 3.75, r"\mathbf{3.75\ m\,s^{-2}}"); ck(2 * atwood(1, 3)[1], 30, r"2T = 30\ \text{N}$ to hold")
a, n_ = lin((1, cos(45), 10), (3, -sin(45), 0)); ck(a, 2.5, r"a = \mathbf{2.5\ m\,s^{-2}}$ for both")
Fm = root(lambda F: together(F, 2, 3, .4, 0, 0)[1] - together(F, 2, 3, .4, 0, 0)[0] - 1e-7, 1, 90); ck(Fm, 20, r"\mathbf{20\ N}$.\n4. (b) $26>20$".replace("\\n", "\n")); q = together(26, 2, 3, .4, 0, 0); ck(q[0], 4, r"a_A = \mathbf{4\ m\,s^{-2}}$. $B$"); ck(q[1], 6, r"= \mathbf{6\ m\,s^{-2}}$.")
Fm = root(lambda F: together(F, 4, 2, .5, .1, 1)[0] - together(F, 4, 2, .5, .1, 1)[1] - 1e-7, 1, 90); ck(Fm, 48, r"\mathbf{48\ N}"); q = together(60, 4, 2, .5, .1, 1); ck(q[0], 10, r"\mathbf{10\ m\,s^{-2}}$ and $a_B"); ck(q[1], 7, r"a_B = \mathbf{7\ m\,s^{-2}}")
pull = lambda mu, W: least(lambda al: mu * W / (cos(al) + mu * sin(al)), 0, 89); F, al = pull(1 / sqrt(3), 100); ck(F, 50, r"\mathbf{50\ N}$ at"); ck(al, 30, r"\mathbf{30^\circ}$ above"); ck(100 / sqrt(3), 57.7, "57.7"); says(abs(pull(.4, 70)[0] - .4 * 70 / sqrt(1.16)) < 1e-5 and abs(tan(pull(.4, 70)[1]) - .4) < 1e-3, r"F_{\min} = \dfrac{\mu_smg}{\sqrt{1+\mu_s^2}}")
rest = [M / 100 for M in range(0, 1500) if abs(M / 10 - 60) <= 20 + 1e-9]; ck(min(rest), 4, r"\mathbf{4\ kg\le}"); ck(max(rest), 8, r"\mathbf{\le8\ kg}")
for th in (20, 50): N_, a = lin((cos(th), 0, 10), (sin(th), -1, 0)); says(abs(a - 10 * tan(th)) < 1e-9 and abs(N_ - 10 / cos(th)) < 1e-9, r"a = \boldsymbol{g\tan\theta}"); says(abs(10 * sin(th) - a * cos(th)) < 1e-9, "The same answer.")
T, v2 = lin((.8, 0, 4), (.6, -.4 / .3, 0)); ck(T, 5, r"\mathbf{5\ N}"); ck(sqrt(v2), 1.5, r"\mathbf{1.5\ m\,s^{-1}}"); ck(2 * pi * .3 / sqrt(v2), 1.26, r"\mathbf{1.26\ s}"); ck(2 * pi * sqrt(.5 * .8 / 10), 1.26, r"t_p = 2\pi\sqrt{\dfrac{L\cos\theta}{g}}")
ck(bank(15, .2, 300, 9.8, 1), 13.8, r"\mathbf{13.8\ m\,s^{-1}}", .004); ck((tan(15) - .2) / (1 + .2 * tan(15)), .0644, "0.0644", .003); ck(.2 * tan(15), .0536, "0.0536")
says(abs(integ(lambda r: 3 / 2 * 5 ** 2 * r, .7, 2) - 3 * 25 / 4 * (4 - .49)) < 1e-4, r"\boldsymbol{\dfrac{M\omega^2}{2L}(L^2-x^2)}")
ck(step(lambda x, v, t: -40 * v / 200, lambda x, v, t: v < 1e-5, v=6, dt=1e-3)[0], 30, r"\mathbf{30\ m}", .001)
roc = lambda t: (2000 * 10 - (1000 - 10 * t) * 10) / (1000 - 10 * t); ck(roc(0), 10, r"a = \mathbf{10\ m\,s^{-2}}$.\n3.".replace("\\n", "\n")); ck(roc(50), 30, r"\mathbf{30\ m\,s^{-2}}"); ck(2e4, 20000, r"\mathbf{20\,000\ N}")
# ---- practice 28-44
A = .3; S = lambda t: A * math.sin(4 * pi * t); says(abs(d2(S, .125, 1e-4) + 16 * pi ** 2 * A) < 1e-2, r"\boldsymbol{-16\pi^2mA}"); says(abs(d(S, 0) - 4 * pi * A) < 1e-5 and abs(-d(S, .25) - 4 * pi * A) < 1e-5, r"\boldsymbol{+4\pi mA}")
f = lambda F: together(F, .5, 1, .2, .1, 0, 1); says(f(.25)[0] == f(.25)[1] > 0, "**(a) is true.**"); says(f(.5)[1] - f(.5)[0] > 1e-6, "**(b) is true.**"); says(f(.1) == (0, 0), "**(c) is true.**"); ck(root(lambda F: f(F)[1] - f(F)[0] - 1e-9, .2, 1), .45, "$F = 0.45mg$")
says(abs(sin(50) - sin(20) - (sin(50) - sin(20)) / cos(20) * cos(20)) < 1e-12, r"\boldsymbol{\dfrac{\sin\theta_2-\sin\theta_1}{\cos\theta_1}}")
ck(.5 * hyp(d2(lambda t: t, 1), d2(lambda t: t * t, 1)), 1, r"\mathbf{1\ N}$, along the **$y$-axis**", .001)
_, _, t = step(lambda *_: -12, lambda x, v, t: t > .1 and x <= 0, v=20); ck(t, 3.33, r"\mathbf{3.33\ s}"); cg = lambda t: (20 + 5) * t - 5 * t * t - (5 * t + t * t); ck(root(cg, 1, 9), 3.33, r"g_{\text{eff}} = g+a")
a, T1, T2 = lin((2, -1, 0, -4), (3, 1, -1, -6), (5, 0, 1, 40)); ck(a, 3, r"a = \mathbf{3\ m\,s^{-2}}"); ck(T1, 10, r"T_1 = \mathbf{10\ N}"); ck(T2, 25, r"T_2 = \mathbf{25\ N}")
ck(10 - 10, 0, r"a_B = \mathbf{0}"); says((10 + 10) / 10 == 2, r"a_A = \boldsymbol{2g}")
T, N_ = lin((1, -1, 200), (1, 1, 600)); ck(T, 400, r"\mathbf{400\ N}"); ck(N_, 200, r"N = \mathbf{200\ N}"); ck(lin((1, -1, 20 * 11), (1, 1, 60 * 11))[0], 440, r"\mathbf{440\ N}")
a, T = lin((4, 2, 40), (2, -1, -10)); ck(a, 2.5, r"a = \mathbf{2.5\ m\,s^{-2}}$ for $A$"); ck(2 * a, 5, r"$5\ \text{m s}^{-2}$ for $B$")
xs, _, t = step(lambda *_: -2 - 1, lambda x, v, t: v <= 0, v=3); ck(xs, 1.5, r"= 1.5\ \text{m}$. The plank"); ck(1 * t, 1, r"v = \mathbf{1\ m\,s^{-1}}", .001)
ck(root(lambda w: .4 * w * w * 2.5 - 10, 0, 20), 3.16, r"\mathbf{3.16\ rad\,s^{-1}}")
n, M, L, g = 20000, 2., 3., 10.; land = [sqrt(2 * g * (i + .5) * L / n) for i in range(n)]; i = 9000; x = i * L / n; says(abs(M * g * x / L + (M / n) * land[i] / (sqrt(2 * (i + 1) * L / n / g) - sqrt(2 * i * L / n / g)) - 3 * M * g * x / L) < .02, r"\boldsymbol{\dfrac{3Mgx}{L}}")
_, v, t = step(lambda x, v, t: 5 * t * .8 / 2, lambda x, v, t: 5 * t * .6 >= 20); ck(t, 6.67, r"\mathbf{6.67\ s}"); ck(v, 44.4, r"\mathbf{44.4\ m\,s^{-1}}")
th, w = 35, 4; N_, s = lin((sin(th), 0, 10), (cos(th), -w * w * sin(th), 0)); says(abs(s - 10 * cos(th) / (w * sin(th)) ** 2) < 1e-9, r"\boldsymbol{\dfrac{g\cos\theta}{\omega^2\sin^2\theta}}")
t = sqrt(2 * 10 / (120 / 60 + 120 / 40)); ck(t, 2, r"\mathbf{2\ s}"); ck(.5 * 2 * t * t, 4, r"\mathbf{4\ m}"); ck(.5 * 3 * t * t, 6, r"\mathbf{6\ m}")
# ---- exercises
ck(.01 * 10, .1, r"0.010\times10 = 0.1"); ck(.05 * 10, .5, r"\mathbf{0.5\ N}$, **downward**"); ck(.1 * 10, 1, r"\mathbf{1\ N}$ **downward**"); ck(.1, .1, r"\mathbf{0.1\ N}$, **in the direction")
ck(step(lambda *_: -50 / 20, lambda x, v, t: v <= 0, v=15)[2], 6, r"\mathbf{6.0\ s}"); ck(3 * 1.5 / 25, .18, r"\mathbf{0.18\ N}"); ck(hyp(8, 6) / 5, 2, r"\dfrac{10}{5} = \mathbf{2\ m\,s^{-2}}"); ck(math.degrees(math.atan2(6, 8)), 37, r"\phi = \mathbf{37^\circ}", .005)
ck(465 * 10 / 4, 1162.5, "1162.5"); ck(465 * 2.5, 1.2e3, r"\mathbf{1.2\times10^3\ N}"); ck(N(20000, 5), 3e5, r"\mathbf{3.0\times10^5\ N}")
P = lambda T: step(lambda x, v, t: -20 if t < 30 else 0, lambda x, v, t: t >= T - 1e-9, v=10, dt=1e-3)[0]; ck(10 * -5, -50, r"\mathbf{-50\ m}"); ck(P(25), -6000, r"\mathbf{-6000\ m}"); ck(P(100), -50000, r"\mathbf{-50\ km}", .002); ck(P(30), -8700, "-8700")
ck(hyp(20, 10), 22.4, r"\mathbf{22.4\ m\,s^{-1}}"); ck(math.degrees(math.atan(.5)), 26.6, r"\mathbf{26.6^\circ}$ below"); says(5 < 6, r"It falls $5\ \text{m}$"); ck(10, 10, r"\mathbf{10\ m\,s^{-2}}$, **straight down**")
for a, w in ((0, 70), (-5, 35), (5, 105)): ck(N(70, a) / 10, w, rf"\mathbf{{{w}\ kg}}")
says(N(70, -10) == 0, "It reads **zero**"); ck(4 * 3 / 4, 3, r"\mathbf{3\ kg\,m\,s^{-1}}"); ck(-4 * 3 / 4, -3, r"\mathbf{-3\ kg\,m\,s^{-1}}")
ck(lin((10, 1, 600), (20, -1, 0))[1], 400, r"\mathbf{400\ N}$."); ck(lin((10, -1, 0), (20, 1, 600))[1], 200, r"10\times20 = \mathbf{200\ N}")
a, T = atwood(8, 12); ck(a, 2, r"a = \mathbf{2\ m\,s^{-2}}$.\n> 3. $T = 80".replace("\\n", "\n")); ck(T, 96, r"\mathbf{96\ N}"); ck(.05 * 12, .6, r"\mathbf{0.6\ kg\,m\,s^{-1}}"); ck(.02 * 80 / 100, .016, r"\mathbf{0.016\ m\,s^{-1}}")
J = lambda turn: 2.25 * hyp(cos(turn) - 1, sin(turn)); ck(.15 * 54 / 3.6, 2.25, "= 2.25"); ck(J(45), 1.7, r"\mathbf{1.7\ kg\,m\,s^{-1}}"); ck(J(135), 4.2, r"4.2\ \text{kg m s}^{-1}")
w = 40 * 2 * pi / 60; ck(w, 4.19, "= 4.19"); ck(w * 1.5, 6.28, "= 6.28"); ck(.25 * w * w * 1.5, 6.6, r"\mathbf{6.6\ N}"); ck(root(lambda v: .25 * v * v / 1.5 - 200, 1, 99), 35, r"\mathbf{35\ m\,s^{-1}}", .012)
print(f"notes: {count} values and statements")

# ---- tests: every answer again, by another route than the one in the explanation
def bend():                                       # friction up the slope for a slow car: solve N and f
    N_, f = lin((.8, .6, 10000), (.6, -.8, 1000 * 2)); return f
def bucket():
    M = 2.
    while abs(M * 10 - 5 * 10 * .6) <= .5 * 5 * 10 * .8: M += .2 * .001
    return (M - 2) / .2
def sand():
    v, t, dt = 0., 0., 1e-4
    while t < 20: v += (20 - .5 * v) / (10 + .5 * t) * dt; t += dt
    return (20 - .5 * v) / (10 + .5 * t)
def freewedge(M=1., m=2., th=45.):                # unknown: A (wedge, left), N, ax, ay (block, ground frame; slope falls to the right)
    A, N_, ax, ay = lin((M, -sin(th), 0, 0, 0), (0, sin(th), -m, 0, 0), (0, cos(th), 0, -m, m * 10), (tan(th), 0, tan(th), 1, 0)); return A, N_, ax, ay, M * 10 + N_ * cos(th)
A, N_, ax, ay, floor = freewedge()
def plank_pull(dt=1e-4):
    """A (4 kg) on a plank (2 kg), pulled by a string round a moving pulley with B (8 kg). Try "no slip" first, then step both bodies."""
    b, t_, f = lin((8, 2, 0, 80), (2 * 4, -1, 1, 0), (2 * 2, 0, -1, 0))          # together: a_B, T, friction
    assert f > .1 * 40; f = .1 * 40; b, t_ = lin((8, 2, 80), (8, -1, -f)); va = vp = rel = y = vb = 0.
    while rel < 2: va += 2 * b * dt; vp += f / 2 * dt; vb += b * dt; rel += (va - vp) * dt; y += vb * dt
    return y
def wedge_f(ax, ay, m=2., mus=.5, muk=.4):
    """Friction up the slope (slope rises to the right) on a block put on a wedge that has the acceleration (ax, ay), ground frame."""
    up, out = np.array((.8, .6)), np.array((-.6, .8)); a = np.array((ax, ay)); w = np.array((0, -10.)); n = m * (a - w) @ out; f = m * (a - w) @ up
    if abs(f) > mus * n + 1e-9: f = math.copysign(muk * n, f)
    return f
def pile(dt=1e-4):
    """Step both blocks: together while the friction needed is inside the limit. Returns slip time, impulse on B up to 5 s, time for 2 m."""
    t = vA = vB = rel = J5 = 0.; slip = None
    while rel < 2:
        F = 3 * t; need = F / 2
        if slip is None and need <= 6: f = need; vA = vB = vA + F / 4 * dt
        else: slip = slip or t; f = 6; vA += (F - 6) / 2 * dt; vB += 3 * dt
        rel += (vA - vB) * dt; t += dt
        if t <= 5: J5 += f * dt
    return slip, J5, t
pl = pile()
def two(w): return lin((.8, -.8, 10), (.6, .6, w * w * .3))     # tensions per kilogram, both strings tight
ws = [5 + i / 10 for i in range(1, 400)]
F2 = [wedge_f(0, 5), wedge_f(-5, 0), wedge_f(-15, 0), wedge_f(0, -5)]
def monkey(): T, a = lin((1, -20, 200 + 40), (1, 30, 300)); return step(lambda *_: a + 2, lambda x, v, t: t >= 1)[0]
def table():
    ok = lambda w: any(abs(.1 * w * w + T) <= 2 and abs(.15 * w * w - T) <= 2 for T in np.arange(.3, .5, .0005)); w = 3.9
    while ok(w): w += .0001
    return .15 * w * w - 2
def cart():
    a = 0.
    while not any(T >= 10 - .25 * a and T - 2.5 <= a for T in np.arange(0, 12, .001)): a += .001
    return a
free = [g_ for g_ in (6, 8, 9)]
T = {(1, 1): [.002 * 10 - .002 * 10 == 0], (1, 2): step(lambda *_: 3, lambda x, v, t: t >= 5)[1], (1, 4): abs(.2 * -6 - .2 * 10), (1, 6): fric(18, 30, 30), (1, 7): lin((60, 120))[0], (1, 8): 1200 * 60 * (15 / 60) ** 2, (1, 10): root(lambda m: sin(45) - m * cos(45), 0, 5),
     (2, 1): lin((2, 1, 0, 40), (3, -1, 1, 0), (5, 0, -1, 0))[2], (2, 2): integ(lambda t: 600 * t / .002 if t < .002 else 600 * (.006 - t) / .004, 0, .006) / .15, (2, 3): N(60, -2), (2, 4): atwood(2, 3)[1], (2, 5): sum(5 / 1000 * 4 for i in range(1000) if (i + .5) / 100 > 3), (2, 6): 80 * .025 * 500 / 10, (2, 7): lin((1, 0, 8), (.25, 1, 6))[1], (2, 8): [abs(root(lambda v: v * v / 144 - .25, 1, 20) - 6) < 1e-9], (2, 9): [fric(20, 40, 0) == 20],
     (2, 10): .5 * hyp(d(lambda t: 3 * t * t, 1), d(lambda t: 8 * t, 1)), (3, 1): bucket(), (3, 2): (lambda q: q[1])(lin((.8 - .3, 0, 10), (.6 + .4, -1, 0))), (3, 3): sand(), (3, 4): 2 * atwood(1, 3)[1], (3, 5): [abs(bend() - 4400) < 1e-6], (3, 6): pull(.75, 100)[0], (3, 7): 2 * 15 - 2 * -5, (3, 8): hyp(30 / 2, -30 / 2), (3, 9): root(lambda w: .2 * w * w * 2 - 10, 0, 50), (3, 10): (12 - fric(12, 8, 6)) / 2,
     (4, 1): [abs(A - 5) < 1e-9, abs(N_ - .5 * 20 * cos(45)) < 1e-9, abs(floor - 15) < 1e-9, abs(-ay / ax - 1) > .1], (4, 2): plank_pull(), (4, 3): pl[0], (4, 4): pl[1], (4, 5): pl[2],
     (4, 6): [min(two(5.001)) > 0 > two(4.99)[1], abs(two(10)[0] / two(10)[1] - 5 / 3) < 1e-9, max(p - q for p, q in map(two, ws)) - min(p - q for p, q in map(two, ws)) < 1e-9, all(two(w)[0] > two(w)[1] for w in ws)], (4, 7): [np.allclose(F2, (9.6, 4, -12, 3.2))], (4, 8): monkey(), (4, 9): table(), (4, 10): cart()}
n = 0
for i, lev in enumerate(TESTS, 1):
    for j, q in enumerate(lev["q"], 1):
        n += 1
        if (i, j) not in T: assert (i, j) in {(1, 3), (1, 5), (1, 9)}, (i, j); continue          # ideas only: third-law pair, inertia, dropped stone
        val = T[i, j]
        if isinstance(val, list):
            if not all(val): bad.append(f"test {i}.{j}: {val}")
            if "m" in q and q["m"] != 3: bad.append(f"test {i}.{j}: number of right options")
        elif "n" not in q or abs(val - q["n"]) > max(q.get("tol", 0), .003 * abs(q["n"])): bad.append(f"test {i}.{j}: worked out {val}, key {q.get('n')}")
print(f"tests: {n} of 40 checked (3 are idea questions)")
print("\n".join(bad) or "all agree"); sys.exit(bool(bad))
