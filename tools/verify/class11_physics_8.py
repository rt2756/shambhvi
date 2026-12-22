"""Recompute every numerical answer in class 11 physics Ch 8 (notes and tests).   .venv/bin/python tools/verify/class11_physics_8.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The routes differ from
those in the notes where they can: rods are cut into 2000 slices and their stretches added, sagging wires and composite bars are solved as balances
with exact lengths, falling loads are stepped in time, the beam is solved as a bent line. Tests: every number key is worked out again by such a route."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "8.mechanical-properties-of-solids"
NOTES = open(os.path.join(ROOT, f"content/class11/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class11/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi = math.sqrt, math.pi
sin, cos, tan = (lambda a: math.sin(math.radians(a))), (lambda a: math.cos(math.radians(a))), (lambda a: math.tan(math.radians(a)))


def ck(value, shown, snippet, rel=None):
    global count; count += 1
    man = f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").rstrip("."); places = len(man.partition(".")[2])
    tol = rel if rel is not None else 0.006 if places == 0 else 0.51 * 10 ** -places / float(man)
    if abs(float(value) - float(shown)) > tol * abs(float(shown)) + 1e-12: bad.append(f"{snippet!r}: worked out {float(value)}, notes say {shown}")
    if snippet not in NOTES: bad.append(f"not in the notes: {snippet!r}")


def says(cond, snippet):
    global count; count += 1
    if not cond: bad.append(f"false: {snippet!r}")
    if snippet not in NOTES: bad.append(f"not in the notes: {snippet!r}")


def same(a, b, tol=2e-3): return abs(a - b) <= tol * max(abs(b), 1e-15)
def root(f, a, b):
    fa = f(a); assert fa * f(b) <= 0, "no sign change"
    for _ in range(100): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def slices(T, L, A, Y, n=2000):
    """Stretch of a rod with tension T(x) and area A(x): n short pieces, each one a small wire."""
    h = L / n; return sum(T((i + .5) * h) * h / (A((i + .5) * h) * Y) for i in range(n))
def below(rho_g, A, x, n=400): h = x / n; return sum(rho_g * A((i + .5) * h) * h for i in range(n))     # weight hanging below x
def outside(rho, A, w, x, L, n=400): h = (L - x) / n; return sum(rho * A * h * w * w * (x + (i + .5) * h) for i in range(n))     # pull needed outside x
def drop(m, k, h, g=10., dt=1e-7):
    """Step a mass that falls h and then stretches a spring k; returns the largest stretch."""
    v, x = sqrt(2 * g * h), 0.
    while v >= 0: v += (g - k * x / m) * dt; x += v * dt
    return x
def sagwire(F, L, YA):
    """Sag of a wire of half-length L under F at its middle, with the exact length of the two halves."""
    def up(x): s = sqrt(L * L + x * x); return 2 * YA * (s - L) / L * x / s - F
    return root(up, 1e-9, L)
g = 9.8
Y = dict(al=70e9, cu=110e9, fe=190e9, st=200e9, br=90e9, bone=9.4e9); B = dict(cu=140e9, glass=37e9, water=2.2e9, st=160e9); ATM = 1.013e5

# ---- 8.3 to 8.5
ck(5 * g / 1e-6, 4.9e7, r"\mathbf{4.9\times10^7\ Pa}"); ck(.49e-3 / 2, 2.45e-4, r"\mathbf{2.45\times10^{-4}}"); says(same(49e6 / Y["st"], 2.45e-4), "gets $0.49")
ck(math.radians(10), .1745, r"0.1745\ \text{rad}"); ck(tan(10), .1763, r"\tan\theta = 0.1763"); says(.009 < tan(10) / math.radians(10) - 1 < .012, "only 1% more"); says(250e6 / Y["st"] == .00125, r"strain of about $0.1\%$")
ck(1500 / 6e-4, 2.5e6, r"\mathbf{2.5\times10^6\ Pa}"); ck(.0100 - 300e6 / 200e9, .0085, r"\mathbf{0.0085}")
# ---- 8.6
for m, F in (("st", 2000), ("cu", 1100), ("br", 900), ("al", 700)): ck(Y[m] * 1e-5 * 1e-3, F, f"${F}\\ \\text{{N}}$" if m != "al" else r"690\text{-}700\ \text{N}", 1e-6)
A = pi * 1e-4; ck(A, 3.14e-4, r"3.14\times10^{-4}\ \text{m}^2"); ck(50e3 / A, 1.59e8, r"\mathbf{1.59\times10^8\ N\,m^{-2}}"); ck(50e3 / A / Y["st"], 8.0e-4, r"\mathbf{8.0\times10^{-4}\ m}"); ck(100e3 / A, 3.18e8, r"3.18\times10^8\ \text{N m}^{-2}"); says(50e3 / A < 250e6 < 100e3 / A, "would already have begun to flow")
A = pi * 1.5e-3 ** 2; W = root(lambda W: W * 2.2 / (A * Y["cu"]) + W * 1.6 / (A * Y["st"]) - .7e-3, 0, 1e4); ck(W, 1.8e2, r"\mathbf{1.8\times10^2\ N}"); ck(W * 2.2 / (A * Y["cu"]), .50e-3, r"\Delta L_c = 0.50\ \text{mm}"); ck(W * 1.6 / (A * Y["st"]), .20e-3, r"\Delta L_s = 0.20\ \text{mm}")
A = pi * 4e-4; ck(A, 1.26e-3, r"1.26\times10^{-3}\ \text{m}^2"); ck(220 * g / 2, 1078, r"$1078\ \text{N}$ each"); d = 1078 * .5 / (A * Y["bone"]); ck(d, 4.6e-5, r"\mathbf{4.6\times10^{-5}\ m}"); ck(d / .5 * 100, .0091, r"$0.0091\%$")
# ---- 8.7 to 8.9
ck(9e4 / .05 * .5 / 5.6e9, 1.6e-4, r"\mathbf{1.6\times10^{-4}\ m}"); ck(3000 * 1e4 / B["water"], 1.36e-2, r"\mathbf{1.36\times10^{-2}}")
P, V = 3.7, 1 / 3.7; dP = 1e-6; says(same(-dP / ((1 / (P + dP) - V) / V), P, 1e-5), r"B = -\frac{\Delta P}{\Delta V/V} = P"); ck(.29 * 2e8 / Y["st"] * 10, 2.9e-3, r"\mathbf{2.9\times10^{-3}\ mm}")
r2 = 2 * 2 * 1 / 4; ck(r2, 1, r"\dfrac{2\times 2}{4}\,l = \boldsymbol{l}"); ck(800 * 9.1 / (pi * 25e-6 * 2e11), 4.6e-4, r"\mathbf{4.6\times10^{-4}\ m}"); ck(9.8e8 * 1e-3 / (1e3 * g), 100, r"\mathbf{100\ m}"); ck(.36 / .06 ** 2 / (3 / 60), 2.0e3, r"\mathbf{2.0\times10^3\ Pa}"); says(same(84e9 / 2e3, 4.2e7), "about 40 million times"); ck((1 - (1 - .25 * .002) ** 2) * 100, .10, r"\mathbf{0.10\%}")
# ---- 8.10 and 8.11
k = Y["st"] * 1e-6 / 2; l = 100 / k; ck(l, 1.0e-3, r"= 1.0\times10^{-3}\ \text{m}$"); ck(sum(k * (i + .5) * l / 1000 * l / 1000 for i in range(1000)), .050, r"\mathbf{0.050\ J}"); ck(.5 * 1e8 * 5e-4, 2.5e4, r"2.5\times10^4\ \text{J m}^{-3}")
A = 1e4 * g / 250e6; ck(A, 3.9e-4, r"\mathbf{3.9\times10^{-4}\ m^2}"); ck(sqrt(A / pi), 1.1e-2, r"1.1\times10^{-2}\ \text{m}"); ck(sqrt(10 * A / pi) * 100, 3.5, r"\mathbf{3.5\ cm}"); ck(30e7 / 3e4, 1e4, r"= 10^4\ \text{m}")
ck(6 / 4, 1.5, r"\mathbf{1.5\ mm}"); ck(4 / 8, .5, r"\mathbf{0.5\ cm}"); ck(4 / 2, 2, r"\mathbf{2\ cm}"); T = 500 * (g + 1.2); ck(T, 5500, r"= 5500\ \text{N}"); ck(2 * sqrt(T / 1e8 / pi), 8.4e-3, r"\mathbf{8.4\times10^{-3}\ m}")
# beam as a bent line: two integrations of the curvature M/(Y I), I = b d^3/12
def beam(W, l, b, d, Ym, n=4000):
    h = l / 2 / n; s = y = 0.; I = sum(b * (d / 2000) * ((i + .5) * d / 2000 - d / 2) ** 2 for i in range(2000))
    for i in range(n): x = l / 2 - (i + .5) * h; s += W / 2 * x / (Ym * I) * h; y += s * h
    return y
says(same(beam(300, 2., .1, .04, 13e9), 300 * 8 / (4 * .1 * .04 ** 3 * 13e9)), r"= \frac{Wl^3}{4bd^3Y}")

# ---- Going further
e = root(lambda e: Y["st"] * 2e-4 * e + Y["cu"] * 3e-4 * e - 73e3, 0, .1); ck(Y["st"] * 2e-4 * e / 1e3, 40, r"\mathbf{40\ kN}"); ck(Y["cu"] * 3e-4 * e / 1e3, 33, r"\mathbf{33\ kN}"); ck(Y["st"] * e / 1e6, 200, r"\mathbf{200\ MPa}"); ck(Y["cu"] * e / 1e6, 110, r"\mathbf{110\ MPa}")
tens = lambda x: -sum(F for p, F in ((0, -40e3), (1, 30e3), (1.5, -20e3), (2.3, 30e3)) if p <= x); ck(slices(tens, 2.3, lambda x: 2e-4, Y["st"], 4600), 1.7e-3, r"\mathbf{1.7\times10^{-3}\ m}"); says([tens(x) for x in (.5, 1.2, 2)] == [40e3, 10e3, 30e3], r"The tension is $10\ \text{kN}$")
Lw, Aw = 50., 3e-6; w = 7860 * g; says(same(slices(lambda x: below(w, lambda s: Aw, x), Lw, lambda x: Aw, 2e11), w * Lw ** 2 / 4e11), r"\frac{\rho gL^2}{2Y}"); ck(250e6 / w, 3.2e3, r"\mathbf{3.2\times10^3\ m}")
Lr, om = 1.7, 90.; says(same(slices(lambda x: outside(7860, 1e-4, om, x, Lr), Lr, lambda x: 1e-4, 2e11), 7860 * om ** 2 * Lr ** 3 / 6e11), r"\frac{\rho\omega^2L^3}{3Y}")
om = root(lambda o: outside(7860, 1, o, 0, 1.) - 250e6, 1, 1e4); ck(om, 252, r"\mathbf{252\ rad\,s^{-1}}"); ck(om / 2 / pi, 40, "about $40$ turns", .01); ck(slices(lambda x: outside(7860, 1, om, x, 1.), 1., lambda x: 1, 2e11), 8.3e-4, r"\mathbf{8.3\times10^{-4}\ m}")
def cut(phi, F=1., A=1.): n = (cos(phi), sin(phi)); S = A / cos(phi); fn = F * n[0] / S; return fn, sqrt((F / S) ** 2 - fn ** 2)
says(all(same(cut(p)[0], cos(p) ** 2) and same(cut(p)[1], sin(2 * p) / 2) for p in (10, 33, 71)) and max(range(1, 90), key=lambda p: cut(p)[1]) == 45, r"greatest at $\varphi = 45^\circ$")
x = sagwire(1.6, 1., 2e5); ck(x * 100, 2.0, r"\mathbf{2.0\ cm}"); ck(2e5 * (sqrt(1 + x * x) - 1), 40, r"\mathbf{40\ N}", .003); ck(40 / 1.6, 25, "That is $25$ times the weight"); says(same(sagwire(8e-3, 1., 2e5) / sagwire(1e-3, 1., 2e5), 2), "proportional to $x^3$")
T0 = 500.; f = lambda x: 2 * (T0 + 2e5 * (sqrt(1 + x * x) - 1)) * x / sqrt(1 + x * x); says(same(f(1e-4), 2 * T0 * 1e-4), r"$F\approx 2T_0\dfrac{x}{L}$")
ck((1.2e-5 * 80 - .5e-3) * Y["st"], 9.2e7, r"\mathbf{9.2\times10^7\ Pa}"); ck(1.2e-5 * 80 * 1e3, .96, r"= 0.96\ \text{mm}")
x = drop(2., 1e5, 8e-3); ck(x, 2.0e-3, r"\mathbf{2.0\times10^{-3}\ m}"); ck(1e5 * x / 1e-6 / 1e6, 200, r"\mathbf{200\ MPa}", .003); ck(drop(2., 1e5, 0) / (20 / 1e5), 2, "This is **twice** the stretch", 1e-3)
ck(3 * 160 * (1 - .58), 202, r"= 202\ \text{GPa}"); th = 1e-4; diag = sqrt((1 + th) ** 2 + 1) / sqrt(2) - 1; says(same(diag, th / 2), r"so its strain is $\dfrac{\theta}{2}"); ck(2 * 1.3, 2.6, r"\dfrac{Y}{2.6}")
# ---- JEE practice
x = root(lambda x: x * 1 - (1 - x) * 2, 0, 1); ck(x, 2 / 3, r"\boldsymbol{\tfrac{2}{3}l}", 1e-6); x = root(lambda x: x * 200 - (1 - x) * 140, 0, 1); ck(x, 7 / 17, r"\boldsymbol{\tfrac{7}{17}l}", 1e-6); ck(7 / 17, .41, r"0.41l"); ck(2e11 * 1e-4 * 1e-5 * 200, 4e4, r"\mathbf{4\times10^4\ N}")
A = pi * 1e-6; ck(slices(lambda x: 25 * g + below(w, lambda s: A, x), 10., lambda x: A, 2e11), 3.9e-3, r"\mathbf{3.9\times10^{-3}\ m}"); ck(25 * g * 10 / (A * 2e11), 3.90e-3, r"3.90\times10^{-3}\ \text{m}"); ck(w * 100 / 4e11, 1.9e-5, r"1.9\times10^{-5}\ \text{m}"); ck(2.5e8 * A, 785, r"785\ \text{N}", .001); ck(2.5e8 * A / g, 80.1, r"80.1\ \text{kg}"); ck(7860 * A * 10, .25, r"0.25\ \text{kg}"); ck(2.5e8 * A / g - .247, 80, r"\mathbf{80\ kg}", .004)
def ang(a1, a2): ab, ac = 1 + a1, 1 + a2; return math.acos((2 * ab ** 2 - ac ** 2) / (2 * ab ** 2))
says(same(ang(1.7e-5, 2.5e-5) - ang(0, 0), 2 * .8e-5 / sqrt(3)), r"\boldsymbol{\dfrac{2(\alpha_2-\alpha_1)\Delta T}{\sqrt{3}}}")
m, L, kk = .7, 1.3, 55.
def cord():
    v = 0.; y = 0.; top = 0.; dt = 1e-6
    while v >= 0: v += (g - (kk * (y - L) / m if y > L else 0)) * dt; y += v * dt; top = max(top, v)
    return y, top
y, top = cord(); says(same(y, (kk * L + m * g + sqrt(2 * kk * m * g * L + (m * g) ** 2)) / kk), r"\boldsymbol{\dfrac{kL+mg+\sqrt{2kmgL+m^2g^2}}{k}}"); says(same(top, sqrt(2 * g * L + m * g * g / kk)), r"\boldsymbol{\sqrt{2gL+\dfrac{mg^2}{k}}}")
R = 1e4; hh = 20.; says(same(R - sqrt(R * R - hh * hh / 4), hh * hh / 8 / R), r"$d_0 = \dfrac{h^2}{8R}$"); h = root(lambda h: pi * .01 * h * 6e3 * h * h / 8 - 1e10 * pi * 1e-4 / 4, .1, 1e3); says(same(h, (2 * 1e10 / 6e3) ** (1 / 3) * .1 ** (2 / 3)), r"\boldsymbol{\left(\dfrac{2Y}{w_0}\right)^{1/3}r^{2/3}}"); ck(8 ** 1.5, 23, r"8^{3/2}\approx 23", .02)
ck(80 * cut(60)[0], 20, r"\mathbf{20\ MPa}"); ck(80 * cut(60)[1], 34.6, r"\mathbf{34.6\ MPa}")
M, l, om, A, Ym = 3., .8, 50., 2e-4, 2e11; says(same(2 * slices(lambda x: outside(M / (2 * l * A), A, om, x, l), l, lambda x: A, Ym), M * om ** 2 * l ** 2 / (3 * A * Ym)), r"\boldsymbol{\dfrac{M\omega^2l^2}{3AY}}")
e = root(lambda e: (200 + 90 + 200) * e - 490, 0, 9); ck(200 * e, 200, r"\mathbf{200\ N}"); ck(90 * e, 90, r"\mathbf{90\ N}"); ck(1e3 / 2e5 * 100, .50, r"\mathbf{0.50\%}"); ck((1 - 2.0 / 2.01) * 100, .498, r"-0.498\%")
# ---- exercises
ck(4.7 / 3e-5 * 4e-5 / 3.5, 1.8, r"\dfrac{4.0\times10^{-5}}{3.5} = \mathbf{1.8}"); ck(150e6 / .002, 7.5e10, r"\mathbf{7.5\times10^{10}\ N\,m^{-2}}"); A = pi * 1.25e-3 ** 2; ck(A, 4.91e-6, r"4.91\times10^{-6}\ \text{m}^2"); ck(10 * g * 1.5 / (A * 2e11), 1.5e-4, r"\mathbf{1.5\times10^{-4}\ m}"); ck(6 * g / (A * Y["br"]), 1.3e-4, r"\mathbf{1.3\times10^{-4}\ m}")
ck(980 / .01 / 25e9 * .1, 3.9e-7, r"\mathbf{3.9\times10^{-7}\ m}"); ck(980 / .01 / 25e9, 3.92e-6, r"3.92\times10^{-6}"); A = pi * (.36 - .09); s = 5e4 * g / 4 / A; ck(A, .848, r"= 0.848\ \text{m}^2"); ck(s, 1.44e5, r"= 1.44\times10^5\ \text{N m}^{-2}"); ck(s / 2e11, 7.2e-7, r"\mathbf{7.2\times10^{-7}}"); ck(4 * s / 2e11, 2.9e-6, r"2.9\times10^{-6}")
s = 44500 / (15.2e-3 * 19.1e-3); ck(s, 1.53e8, r"1.53\times10^8\ \text{N m}^{-2}"); ck(s / Y["cu"], 1.4e-3, r"\mathbf{1.4\times10^{-3}}"); ck(1e8 * pi * 2.25e-4, 7.07e4, r"\mathbf{7.07\times10^4\ N}"); ck(sqrt(190 / 110), 1.3, r"\sqrt{\dfrac{190}{110}} = \mathbf{1.3}")
T = 14.5 * (g + (4 * pi) ** 2); ck(T, 2.43e3, r"2.43\times10^3\ \text{N}"); ck(T / (.065e-4 * 2e11), 1.9e-3, r"\mathbf{1.9\times10^{-3}\ m}"); ck(T / .065e-4 / 1e6, 374, r"374\ \text{MPa}", .001)
ck(100 * ATM / (.5 / 100), 2.03e9, r"\mathbf{2.03\times10^9\ Pa}"); ck(2.03e9 / ATM, 2e4, r"\mathbf{2\times10^4}"); ck(80 * ATM / 2.2e9, 3.7e-3, r"-3.7\times10^{-3}"); ck(1.03e3 / (1 - 80 * ATM / 2.2e9), 1.034e3, r"\mathbf{1.034\times10^3\ kg\,m^{-3}}"); ck(1.03e3 / (1 - 79 * ATM / 2.2e9), 1.034e3, "That doesn't change these digits"); ck(10 * ATM / 37e9, 2.7e-5, r"\mathbf{-2.7\times10^{-5}}"); ck(7e6 * 1000 / 140e9, .050, r"\mathbf{0.050\ cm^3}"); ck(2.2e9 * 1e-3, 2.2e6, r"\mathbf{2.2\times10^6\ Pa}"); ck(2.2e6 / ATM, 22, r"$22\ \text{atm}$", .02)

# ---------------------------------------------------------------- tests
def joint():
    def f(s): return (1.2e-5 * 50 - s / 200e9) + (1.7e-5 * 50 - s / 110e9)
    s = root(f, 0, 1e9); return (1.2e-5 * 50 - s / 200e9) * 1e6
def bar(W):
    d = root(lambda d: 2e5 * d * 1 + 110e9 * 2e-6 * 2 * d * 2 - W * 3, 0, 1); return 2e5 * d, 4.4e5 * d, d
def swing(theta, L=2., g=10., m=10.):
    a, w, dt, top = math.radians(theta), 0., 2e-5, 0.
    while a > 0: w -= g / L * math.sin(a) * dt; a += w * dt; top = max(top, m * g * math.cos(a) + m * w * w * L)
    return top
def glue(): return max(min(12e6 / cut(p / 100)[0], 9e6 / max(cut(p / 100)[1], 1e-12)) for p in range(1, 4501)) * 2e-4 / 1e3
def own(S, n=4000):                                         # energy of a body that hangs under its own weight (rho g = Y = 1), slice by slice from the tip
    h, M, U = 1 / n, 0., 0.
    for i in range(n): a = S((i + .5) * h); U += ((M + a * h / 2) / a) ** 2 / 2 * a * h; M += a * h
    return U
cone = own(lambda x: x * x) / own(lambda x: 1.)
T3, T4 = bar(270)[1], bar(270)
WANT = {(0, 1): 50, (0, 3): 1 / 2.5 * 10, (0, 6): 6e7 / 3e-4 / 1e9, (0, 8): 2.2e3 * .0005, (1, 1): 1 / (4 / (2e-6 * 2e11)) / 1e3, (1, 3): 2000 / .0064 / 25e9 * .08e6, (1, 5): sum(2e5 * (i + .5) * 2e-6 * 2e-6 for i in range(1000)),
        (1, 7): 1500 * 12 / 9e7 * 1e4, (2, 0): slices(lambda x: below(8890 * g, lambda s: 1, x), 1000., lambda x: 1, 1.1e11), (2, 1): root(lambda x: 200 * x - 220 * (63 - x), 0, 63), (2, 2): 100 * 2 / 1e5 * 1e3, (2, 4): max(cut(p)[1] for p in range(1, 90)) * 150,
        (2, 7): (1 - (1 - 4.8e7 / 1.6e11) ** (1 / 3)) * .2e6, (2, 9): root(lambda m: drop(m, 1e5, 0, dt=1e-6) * 1e5 - 250, 1, 40), (3, 0): joint(), (3, 2): T3, (3, 3): .5 * T4[0] * T4[2] + .5 * T4[1] * 2 * T4[2], (3, 4): root(lambda W: max(bar(W)[0] / 250, bar(W)[1] / 400) - 1, 1, 1e4), (3, 8): root(lambda t: swing(t) - 200, 5, 89), (3, 9): glue()}
# facts behind the choice questions: (level, question) -> the condition that makes the first option(s) right
def ringT(rho=7860., A=1e-4, w=100., R=.5, b=1e-3): return rho * A * 2 * R * b * w * w * R / (2 * math.sin(b))
en = sum(8. * ((i + .5) / 1000) ** 3 / 1000 for i in range(1000))      # work for F = 8 x^3 up to x = 1
FACTS = {(1, 0): same((2 / 4), .5), (1, 2): same(2 ** 2, 4), (1, 4): same(.5 * 3 * 3 / 7, 9 / 14), (1, 6): same(beam(300, 2., .1, .04, 13e9), beam(300, 4., .1, .08, 13e9)), (1, 8): (40 / 1) / (40 / 4) == 4, (1, 9): same(-1e-6 / ((3 / (3 + 1e-6) - 1)), 3, 1e-5), (2, 3): same(2e11 * 1.2e-5 * 50, 2e11 * (1.2e-5 * 50 * 7) / 7),
         (2, 5): same((lambda f: f(2e-3) / f(1e-3))(lambda x: 2 * (sqrt(1 + x * x) - 1) * x / sqrt(1 + x * x)), 8), (2, 8): same((1 / 2) / (1 / 1), .5), (3, 1): same(ringT() / 1e-4, 7860 * 50 ** 2), (3, 5): same(cone, 1 / 15, 5e-3), (3, 6): same(en, 8 / 4, 1e-3) and same(sagwire(8e-3, 1., 2e5) ** 2 / sagwire(1e-3, 1., 2e5) ** 2, 4),
         (3, 7): all(same(a, b) for a, b in ((slices(lambda x: 1, 1., lambda x: 1, 1.), 1), (slices(lambda x: x, 1., lambda x: 1, 1.), .5), (slices(lambda x: 1 - x * x, 1., lambda x: 1, 1.), 2 / 3), (slices(lambda x: 1 + x, 1., lambda x: 1, 1.), 1.5)))}
WORDS = {(0, 0), (0, 2), (0, 4), (0, 5), (0, 7), (0, 9), (2, 6)}      # idea questions, read by hand
nums = 0
for i, lev in enumerate(TESTS):
    for j, q in enumerate(lev["q"]):
        if "n" in q:
            nums += 1; tol = max(q.get("tol", 0), 2e-3 * abs(q["n"]))
            if (i, j) not in WANT: bad.append(f"test {i+1}.{j+1} not recomputed")
            elif abs(WANT[i, j] - q["n"]) > tol: bad.append(f"test {i+1}.{j+1}: worked out {WANT[i, j]}, key {q['n']}")
        elif (i, j) in FACTS:
            if not FACTS[i, j]: bad.append(f"test {i+1}.{j+1}: the fact behind the answer fails")
        elif (i, j) not in WORDS: bad.append(f"test {i+1}.{j+1} not covered")
print(f"class 11 physics Ch 8: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
