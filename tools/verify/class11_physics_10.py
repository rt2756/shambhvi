"""Recompute every numerical answer in class 11 physics Ch 10 (notes and tests).   .venv/bin/python tools/verify/class11_physics_10.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The routes differ from
those in the notes where they can: mixtures are solved with an enthalpy function that knows melting and boiling, rods with a chain of small cells,
cooling and ice growth step by step, expansion by growing the body itself. Tests: every number key is worked out again by such a route."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "10.thermal-properties-of-matter"
NOTES = open(os.path.join(ROOT, f"content/class11/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class11/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi = math.sqrt, math.pi
cos = lambda a: math.cos(math.radians(a))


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
def H2O(t, m=1., s=4186., si=2060., Lf=3.33e5, Lv=22.6e5, part=0.):
    """Enthalpy of m kg of water above ice at 0 deg C; part = finished share of the change of state at exactly 0 or 100."""
    if t < 0: return m * si * t
    if t == 0: return m * Lf * part
    if t < 100: return m * (Lf + s * t)
    return m * (Lf + s * 100 + Lv * part)
def settle(h, m, s=4186., Lf=3.33e5):
    """Temperature and ice left for m kg of water substance with the enthalpy h (liquid range)."""
    if h < m * Lf: return 0., m - h / Lf
    return root(lambda t: H2O(t, m, s, Lf=Lf) - h if t > 0 else m * Lf - h, 1e-12, 99.999), 0.
def chain(parts, T1, T2, n=40):
    """Heat current per unit area and joint temperatures of layers (L, K, A) in a row: cells solved one after another."""
    def end(H):
        T, js = T1, []
        for L, K, A in parts:
            for _ in range(n): T -= H * (L / n) / (K * A)
            js.append(T)
        return T, js
    H = root(lambda H: end(H)[0] - T2, 0, 1e9); return H, end(H)[1]
def node(ends):
    """Temperature of a junction of rods [(K A / L, far end)] by letting it relax."""
    t = 0.
    for _ in range(5000): t += .05 * sum(k * (T - t) for k, T in ends) / sum(k for k, T in ends)
    return t
def cool(T, T0, stop, k=1., dt=1e-5):
    """Time (in 1/k) for Newton cooling from T to stop, by midpoint steps."""
    t = 0.
    while T > stop: m = T - k * (T - T0) * dt / 2; T -= k * (m - T0) * dt; t += dt
    return t
def radiate(T, T0, A, e=1.): return e * SB * A * (T ** 4 - T0 ** 4)
SB, WIEN, R, day = 5.67e-8, 2.9e-3, 8.31, 86400

# ---- 10.1 to 10.4
F = lambda c: root(lambda f: (f - 32) / 180 - c / 100, -1e3, 1e3)
ck(37 + 273.15, 310.15, r"\mathbf{310.15\ K}"); ck(F(37), 98.6, r"\mathbf{98.6\ {}^\circ F}"); ck(F(40) - F(20), 36, r"\mathbf{36}$ Fahrenheit"); ck(310.15 - 290.15, 20, r"\Delta T = \mathbf{20\ K}")
ck(273.16 * 1.6 / 1.25, 350, r"\mathbf{350\ K}"); ck(273.16 * 1.28 - 273.15, 76, r"about $76\ ^\circ\text{C}$"); ck(1 / 273.15, 3.7e-3, r"= 3.7\times10^{-3}\ \text{K}^{-1}$")
t = root(lambda t: 5.231 * (1 + 1.2e-5 * (t - 27)) - 5.243, 27, 999); ck(t - 27, 191, r"= 191\ \text{K}$"); ck(t, 218, r"\mathbf{218\ {}^\circ C}")
s = 2e11 * (5 * (1 + 1.2e-4) - 5) / 5; ck(s, 2.4e7, r"\mathbf{2.4\times10^7\ N\,m^{-2}}"); ck(s * 40e-4, 9.6e4, r"\mathbf{9.6\times10^4\ N}"); ck(s * 40e-4 / 9.8 / 1000, 10, "about 10 tonnes", .03)
ck(root(lambda x: F(x) - x, -100, 100), -40, r"\mathbf{-40}$"); says(same(30 + 150 * .5, 105) and 30 + 1.5 * 100 == 180, r"$t_A = 30+1.5\,t_B$"); al = 4e-4 / 20
says(same(al * 10, 2e-4) and same(al * 40, 8e-4) and same(al * 30, 6e-4), r"2\times10^{-5}\times3\times10 = 6\times10^{-4}$: right"); V = lambda r: 4 / 3 * pi * r ** 3
says(same(V(1 + 1e-6) - V(1), 4 * pi * 1e-6), r"\boldsymbol{4\pi R^3\alpha\,\Delta T}"); ck(1.4e11 * ((1 + 1.7e-5 * 20) ** 3 - 1), 1.43e8, r"\mathbf{1.43\times10^8\ N\,m^{-2}}"); ck((1 + 1.7e-5 * 20) ** 3 - 1, 1.02e-3, r"= 1.02\times10^{-3}$")
says(1.43e8 > 1000 * 1.013e5, "more than a thousand times the pressure of the air")
# ---- 10.5 to 10.7
for a, b in ((20.8, 12.5), (28.8, 20.4), (29.1, 20.8), (29.4, 21.1), (37.0, 28.5)): says(8.29 < a - b < 8.51 and f"| {a} | {b} |" in NOTES, r"$8.3$ to $8.5\ \text{J mol}")
ck(root(lambda s: .047 * s * 77 - (.25 * 4180 + .14 * 386) * 3, 0, 1e4), 911, r"\mathbf{911\ J\,kg^{-1}\,K^{-1}}"); ck((.25 * 4180 + .14 * 386) * 3, 3297, r"= 3297\ \text{J}$", 2e-4); ck(.047 * 77, 3.619, r"= 3.619\,s$")
ck(root(lambda L: H2O(6.7, .45, Lf=L) - H2O(50, .30, Lf=L), 1e4, 1e6), 3.34e5, r"\mathbf{3.34\times10^5\ J\,kg^{-1}}"); ck(.3 * 4186 * 43.3, 54376, r"= 54376\ \text{J}$", 2e-5); ck(.15 * 4186 * 6.7, 4207, r"= 4207\ \text{J}$", 1e-4)
q = H2O(100, 3, 4186, 2100, 3.35e5, 2.256e6, 1) - H2O(-12, 3, 4186, 2100, 3.35e5); ck(q, 9.1e6, r"\mathbf{9.1\times10^6\ J}"); ck(3 * 2.256e6, 6.768e6, r"= 6.768\times10^6\ \text{J}$"); ck(3 * 2.256e6 / q, .75, "Three quarters of it", .02)
ck(3 * 2100 * 12, 7.56e4, r"= 7.56\times10^4\ \text{J}$"); ck(3 * 3.35e5, 1.005e6, r"= 1.005\times10^6\ \text{J}$"); ck(3 * 4186 * 100, 1.256e6, r"= 1.256\times10^6\ \text{J}$")
t, ice = settle(H2O(50, .1), .2); ck(ice * 1e3, 37, r"\mathbf{37\ g}"); says(t == 0, r"stays at $\mathbf{0\ {}^\circ C}$"); ck(.1 * 4186 * 50, 2.09e4, r"= 2.09\times10^4\ \text{J}$"); ck(.1 - ice, .063, r"= 0.063\ \text{kg}$")
says((.1 * 4186 * 50 - 3.33e4) / (.2 * 4186) < 0, "you get a **negative** temperature"); ck(100 * 10 / 80, 12.5, r"m = \mathbf{12.5\ g}$"); ck(root(lambda d: 4186 * d - 980, 0, 9), .23, r"\mathbf{0.23\ {}^\circ C}")
t, _ = settle(H2O(20, .2) + H2O(100, .01, part=1), .21); ck(t, 49.5, r"\mathbf{49.5\ {}^\circ C}")
# ---- 10.8 to 10.11
H, j = chain([(.15, 50.2, 2), (.10, 385, 1)], 300, 0); ck(j[0], 44.4, r"\mathbf{44.4\ {}^\circ C}"); H, j = chain([(.1, 79, .02), (.1, 109, .02)], 373, 273); ck(j[0], 315, r"\mathbf{315\ K}"); ck(H, 916, r"\mathbf{916\ W}")
ck(H * .2 / (.02 * 100), 91.6, r"\mathbf{91.6\ W\,m^{-1}\,K^{-1}}"); ck(WIEN / 4753e-10, 6.1e3, r"\mathbf{6.1\times10^3\ K}"); ck(WIEN / 14e-6, 2.1e2, r"\mathbf{2.1\times10^2\ K}"); ck(radiate(301, 295, 1.9, .97), 66, r"\mathbf{66\ W}")
says(66 > 120 / 2, "more than half of it is lost in this way"); ck(radiate(3000, 0, .3e-4, .4), 55, r"\mathbf{55\ W}")
ck(2 * cool(71, 20, 69) / cool(94, 20, 86) * 60, 42, r"\mathbf{42\ s}"); ck(385 / 50.2, 8, "about 8 times as well as steel", .05); H = chain([(.5, 385, 4e-4)], 100, 0)[0]; ck(H, 30.8, r"= 30.8\ \text{W}$"); ck(H * 60 / 3.33e5 * 1e3, 5.5, r"\mathbf{5.5\ g}")
H, j = chain([(.2, .8, 1), (.05, .04, 1)], 40, 25); ck(H, 10, r"H = \mathbf{10\ W}$"); ck(j[0], 37.5, r"\mathbf{37.5\ {}^\circ C}")
# ---- Going further
P = lambda l: 2 * pi * sqrt(l / 9.8)
ck(day * (1 - P(1) / P(1 + 1.2e-5 * 20)), 10, r"\mathbf{10\ s}", .04); ck(200 * ((1 + 18.2e-5 * 80) - (1 + 2.5e-5 * 80)), 2.5, r"\mathbf{2.5\ cm^3}")
ck(1e-3 / (.6e-5 * 100), 1.7, r"\mathbf{1.7\ m}"); rr = root(lambda r: (r + 5e-4) / (r - 5e-4) - 1.0018 / 1.0012, .01, 99); ck(rr, 1.7, r"\mathbf{1.7\ m}")
ck(chain([(.004, .8, 1.5)], 20, 0)[0], 6.0e3, r"\mathbf{6.0\times10^3\ W}"); ck(chain([(.004, .8, 1.5), (.01, .024, 1.5), (.004, .8, 1.5)], 20, 0)[0], 70, r"\mathbf{70\ W}")
def grow(x0, x1, n=4000):                                   # time for ice to grow, step by step
    d = (x1 - x0) / n; return sum(917 * 3.33e5 * d * (x0 + (i + .5) * d) / (1.6 * 10) for i in range(n))
ck(grow(0, .1), 9.5e4, r"= 9.5\times10^4\ \text{s}"); ck(grow(0, .1) / 3600, 27, r"\mathbf{27\ h}", .02); ck(grow(.1, .2) / 3600, 80, r"\mathbf{80\ h}", .01); says(same(grow(.1, .2), 3 * grow(0, .1)), "takes **3 times** as long as the first")
says(same(radiate(9, 1, 4) / radiate(9, 1, 1), 4), r"$\mathbf{1:4}$"); says(same((1 / 1) / (4 / 8), 2), r"$\mathbf{2:1}$"); sun = lambda a, T=5800: root(lambda x: (1 - a) * SB * T ** 4 * (6.96e8 / 1.5e11) ** 2 * pi - SB * x ** 4 * 4 * pi, 1, 1e3)
ck(sun(0), 279, r"\mathbf{279\ K}"); ck(sun(.3), 255, r"only about $255\ \text{K}$", .005); k = cool(60, 10, 40); ck(root(lambda T: cool(40, 10, T, 1, 1e-4) - k, 12, 39), 28, r"\mathbf{28\ {}^\circ C}")
says(same(((1 + 1e-6) ** 2 - 1), 2e-6), r"\boldsymbol{2\alpha I\,\Delta T}"); b = root(lambda b: (b + 10) * 1.2 - b * 1.8, 0, 99); ck(b, 20, r"L_b = \mathbf{20\ cm}"); ck(b + 10, 30, r"L_i = \mathbf{30\ cm}")
b = root(lambda b: (b + 100) * 3.55 - b * 6, 0, 999); ck(b, 145, r"V_b = \dfrac{355}{2.45} = \mathbf{145\ cm^3}"); ck(b + 100, 245, r"V_i = \mathbf{245\ cm^3}"); ck(sqrt((5 * (1 + 2.4e-4)) ** 2 - 25), .11, r"\mathbf{0.11\ m}")
says(same(integ(lambda x: 20 + 60 * x, 0, 1), 50), r"\boldsymbol{L_0\left[1+\alpha\,\dfrac{\theta_1+\theta_2}{2}\right]}"); H = radiate(1e6, 0, 4 * pi * .25); ck(H, 1.8e17, r"\mathbf{1.8\times10^{17}\ W}")
ck(.1 * H / (H2O(100, part=1) - H2O(30)), 7.0e9, r"\mathbf{7.0\times10^9\ kg}"); ck(H / 3e8 / (4 * pi * 1e6), 47, r"\mathbf{47\ N\,m^{-2}}"); ck(node([(1, 100), (1, 0), (1, 0)]), 33.3, r"\mathbf{33.3\ {}^\circ C}")
ck(450 * radiate(2, 0, .25) / radiate(1, 0, 1), 1800, r"\mathbf{1800\ W}"); ck(chain([(1, 1, 2), (1, 1, 1)], 100, 0)[1][0], 66.7, r"\mathbf{66.7\ {}^\circ C}"); ck(100 * 15 / 30, 50, r"\mathbf{50\ W}"); ck(100 / 2000 * 60, 3.0, r"\mathbf{3.0\ K}")
ck(root(lambda L: L * (1 + 1.8e-5 * 20) - 100 * (1 + 1.2e-5 * 20), 90, 110), 99.988, r"\mathbf{99.988\ cm}", 6e-6); sA = 3 / 4; sC = root(lambda c: 4 - c * 5, 0, 9); ck(root(lambda t: sA * (t - 12) - sC * (28 - t), 12, 28), 20.3, r"\mathbf{20.3\ {}^\circ C}")
ck(radiate(500, 300, 1) / radiate(400, 300, 1), 3.1, r"= \mathbf{3.1}$"); ck(1.2e-5 * 100 * 1e3, 1, r"by about $1\ \text{mm}$ for $100\ \text{K}$", .25); ck(3.33e5 / 4186, 80, r"by $80\ ^\circ\text{C}$", .01); says(22.6e5 / 418600 > 5, "more than 5 times as much")
ck(radiate(300, 0, 1), 460, r"about $460\ \text{W}$", .01)
# ---- exercises
for K, c, f in ((24.57, -248.58, -415.44), (216.55, -56.60, -69.88)): ck(K - 273.15, c, r"\mathbf{%.2f\ {}^\circ C}" % c); ck(F(K - 273.15), f, r"\mathbf{%.2f\ {}^\circ F}" % f)
says(same(200 / 350, 4 / 7), r"\boldsymbol{\dfrac{4}{7}T_B}"); a = (165.5 / 101.6 - 1) / (600.5 - 273.16); ck(root(lambda T: 101.6 * (1 + a * (T - 273.16)) - 123.4, 0, 999), 384.8, r"\mathbf{384.8\ K}", 2e-4); ck(273.16 * 1.8, 491.69, r"\mathbf{491.69}", 2e-5)
ck(273.16 * 1.797 / 1.25, 392.69, r"\mathbf{392.69\ K}", 2e-5); ck(273.16 * .287 / .2, 391.98, r"\mathbf{391.98\ K}", 2e-5); L = 63 * (1 + 1.2e-5 * 18); ck(L, 63.0136, r"\mathbf{63.0136\ cm}", 1e-6); ck(L / (1 + 1.2e-5 * 18), 63.0, r"\mathbf{63.0\ cm}")
ck(root(lambda t: 8.70 * (1 + 1.2e-5 * (t - 27)) - 8.69, -200, 27), -69, r"\mathbf{-69\ {}^\circ C}"); ck(4.24 * 1.7e-5 * 200, 1.44e-2, r"\mathbf{1.44\times10^{-2}\ cm}")
ck(root(lambda F: F * 1.8 / (.91e11 * pi * 1e-6) - 1.8 * 2e-5 * 66, 0, 1e4), 3.8e2, r"\mathbf{3.8\times10^2\ N}"); ck(50 * 2e-5 * 210 + 50 * 1.2e-5 * 210, .34, r"\mathbf{0.34\ cm}"); ck(1 / (1 + 49e-5 * 30) - 1, -1.5e-2, r"\mathbf{-1.5\times10^{-2}}", .04)
ck(5e3 * 150 / (8 * 910), 103, r"\mathbf{103\ {}^\circ C}"); ck(2.5 * 390 * 500 / 335e3, 1.5, r"\mathbf{1.5\ kg}"); ck(root(lambda s: 200 * s * 110 - 175 * 4.186 * 13, 0, 9), .43, r"\mathbf{0.43\ J\,g^{-1}\,K^{-1}}")
ck(1.5 * R / 4.184, 2.98, r"= 2.98\ \text{cal mol"); ck(2.5 * R / 4.184, 4.97, r"= 4.97\ \text{cal mol"); ck(3e4 * (3 / 1.8) / 580 / 20, 4.3, r"\mathbf{4.3\ g}"); H = chain([(.05, .01, .54)], 45, 0)[0]; ck(H, 4.86, r"= 4.86\ \text{W}$")
ck(4 - H * 21600 / 335e3, 3.7, r"\mathbf{3.7\ kg}"); ck(root(lambda t: chain([(.01, 109, .15)], t, 100)[0] - 6 * 2256e3 / 60, 101, 999), 238, r"\mathbf{238\ {}^\circ C}"); ck(109 / .12, 900, "about 900 times as well as wood", .02); ck(4186 * 40, 1.7e5, r"only $1.7\times10^5\ \text{J}$")
ck((30 / 25) / (30 / 45) * 5, 9, r"\mathbf{9\ min}"); ck(5 * cool(60, 20, 30) / cool(80, 20, 50), 10, r"\mathbf{10\ min}")

# ---- tests
A = 4 * pi * .01; loss = radiate(400, 300, A)
def thin(t=535., dt=.05):                                   # block that cools through a rod, stepped; mass of ice melted
    T, m = 100., 0.
    for _ in range(round(t / dt)): q = (T - T / (2 * 386 * 2) * dt) / 2 * dt; T -= q / 386; m += q / 3.33e5
    return m * 1e3
def squeezed(n=200):                                        # conduction gives the profile; free growth added cell by cell; then the common stress by bisection
    t = chain([(1, 50, 1), (1, 100, 1)], 110, 20)[1][0]; av = lambda a, b: sum(a + (b - a) * (i + .5) / n - 20 for i in range(n)) / n
    free = 1.2e-5 * av(110, t) + 1.8e-5 * av(t, 20); return root(lambda p: free - p / 2e11 - p / 1e11, 0, 1e9) / 1e6
def lost(dt=60.): return sum((1 - P(1) / P(1 + 1.8e-5 * 20 * .5 ** ((i + .5) * dt / 18000))) * dt for i in range(20000))
def disc(a): return root(lambda T: a * 1000 - radiate(T, 0, 1) - radiate(T, 0, 1, .25), 1, 1e3)
def hole(): return radiate(root(lambda T: T / 273.16 - 4.5, 300, 5000), 300, 1e-3) + chain([(.1, .15, .5)], 273.16 * 4.5, 300)[0]
def halfway(dt=.5):                                         # full Stefan law, stepped, with a constant heater
    end = root(lambda T: radiate(T, 300, A) - .5, 300, 400); T = 300.; t = 0.
    while T < (300 + end) / 2: T += (.5 - radiate(T, 300, A)) / 1500 * dt; t += dt
    return t / 60
def snowed(snow, n=5000): h = .05 / n; return sum(917 * 3.33e5 * h / chain([(.02, .1, 1)] * snow + [(.05 + (i + .5) * h, 1.6, 1)], 0, -10, )[0] for i in range(n)) / 3600
def top(x): return -10 * (x / 1.6) / (x / 1.6 + .2)
WANT = {(0, 1): 250, (0, 3): 2000 * 1.8e-5 * 50, (0, 5): .5 * .9 * 40, (0, 8): H2O(0, .2, part=1) / 1e3, (1, 0): (75 - 15) / .5, (1, 2): chain([(1, 1, 1), (2, 4, 1)], 40, 10)[1][0], (1, 3): settle(H2O(80, .3) + H2O(30, .2), .5)[0],
        (1, 5): WIEN / 5.8e-6, (1, 8): (1 / 400) * 1e3, (2, 0): settle(H2O(40, .3), .5)[1] * 1e3, (2, 1): node([(1, 100), (1, 20), (1, 0)]), (2, 3): day * (1 - P(1) / P(1 + 1.8e-5 * 15)), (2, 6): 10 * cool(50, 30, 40) / cool(70, 30, 50),
        (2, 7): 500 * (1 + 110e-5 * 20) - 500 * (1 + 2.5e-5 * 20), (3, 0): squeezed(), (3, 2): loss, (3, 3): loss / 1500 * 60, (3, 4): halfway(), (3, 5): thin(),
        (3, 6): lost(), (3, 8): disc(1) - disc(.25), (3, 9): hole()}
tm = node([(2, 100), (2, 0), (1, 0)])
FACTS = {(0, 2): 303 - 273 == 30, (1, 1): 15 / 60 * 2 == 30 / 60, (1, 4): radiate(600, 0, 1) == 16 * radiate(300, 0, 1), (1, 9): same(2e11 * 1.2e-5 * 10 * 2 / 2, 2.4e7), (2, 2): same(radiate(1.5, 0, 1) / radiate(1, 0, 1), 81 / 16),
         (2, 4): same(grow(.05, .15), 8 * grow(0, .05)), (2, 8): same(.5 / 2, 1 / 4), (2, 9): radiate(4, 3, 1) / .5 > radiate(4, 3, 1) / 1,
         (3, 1): same(tm, 40) and same(2 * (100 - tm), 1.2 * 100) and 2 * tm < 100 and same(2 * tm + tm, 2 * (100 - tm)) and 22.6 / 3.33 > 6, (3, 7): same(snowed(1), 105, .01) and snowed(0) < 24 and same(top(.10), -2.4, .01) and abs(top(.05) - top(.10)) > .5}
WORDS = {(0, 0), (0, 4), (0, 6), (0, 7), (0, 9), (1, 6), (1, 7), (2, 5)}      # idea questions, read by hand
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
print(f"class 11 physics Ch 10: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
