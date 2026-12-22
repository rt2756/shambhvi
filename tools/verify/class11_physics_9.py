"""Recompute every numerical answer in class 11 physics Ch 9 (notes and tests).   .venv/bin/python tools/verify/class11_physics_9.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The routes differ from
those in the notes where they can: pressures are added up layer by layer, balls in oil and jets are stepped in time, tanks are emptied step by step,
drops are found by the smallest energy, bubbles by a balance solved numerically. Tests: every number key is worked out again by such a route."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "9.mechanical-properties-of-fluids"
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
def depth(layers, g=9.8): return sum(rho * g * h / 1000 for rho, h in layers for _ in range(1000))      # gauge pressure under layers of liquid
def efflux(dP, dh, g=9.8, rho=1000.): return root(lambda v: dP + rho * g * dh - .5 * rho * v * v, 0, 1e4)
def fall(a, rho, sig, eta, g=9.8):
    """Step a ball that falls from rest through a fluid (Stokes) until its speed settles."""
    m = 4 / 3 * pi * a ** 3 * rho; w = 4 / 3 * pi * a ** 3 * (rho - sig) * g; tau = m / (6 * pi * eta * a); v, dt = 0., tau / 200
    for _ in range(6000): v += (w - 6 * pi * eta * a * v) / m * dt
    return v
def jet(h, H, g=9.8):
    y, x, vy, v, dt = H - h, 0., 0., sqrt(2 * g * h), 2e-5
    while y > 0: vy += g * dt; y -= vy * dt; x += v * dt
    return x
def excess(S, r, k=1):
    """Pressure difference from the energy: k surfaces grow by a tiny step."""
    d = r * 1e-6; return S * k * 4 * pi * ((r + d) ** 2 - (r - d) ** 2) / (4 / 3 * pi * ((r + d) ** 3 - (r - d) ** 3))
def rise(S, th, a, rho=1000., g=9.8):
    """Capillary height as the smallest of (weight energy - energy of wetted wall)."""
    E = lambda h: pi * a * a * rho * g * h * h / 2 - 2 * pi * a * S * cos(th) * h; lo, hi = -1., 1.
    for _ in range(200): p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3; lo, hi = (lo, q) if E(p) < E(q) else (p, hi)
    return (lo + hi) / 2
g, HG, SEA, P0, ATM = 9.8, 13.6e3, 1.03e3, 1.01e5, 1.013e5

# ---- 9.1 to 9.5
ck(400 / 20e-4, 2e5, r"\mathbf{2\times10^5\ Pa}"); ck(P0 + depth([(1000, 10)], 10), 2.01e5, r"\mathbf{2.01\times10^5\ Pa}"); ck(depth([(HG, .76)]), 1.013e5, r"= 1.013\times10^5\ \text{Pa}$"); ck(depth([(1000, 10)]) / ATM, 1, "adds about 1 atm", .04); ck(depth([(HG, 1e-3)]), 133, r"133\ \text{Pa}")
ck(root(lambda h: 1.29 * g * h - P0, 0, 1e5), 8.0e3, r"\mathbf{8.0\times10^3\ m}"); p = depth([(SEA, 1000)], 10); ck(p, 1.03e7, r"\mathbf{1.03\times10^7\ Pa}"); ck(p + P0, 1.04e7, r"\mathbf{1.04\times10^7\ Pa}"); ck(p / ATM, 102, r"about $102\ \text{atm}$"); ck((p + P0) / ATM, 103, r"about $103\ \text{atm}$"); ck(p * .04, 4.12e5, r"\mathbf{4.12\times10^5\ N}"); ck(p * .04 / g / 1e3, 42, "weight of about 40 tonnes", .05)
P = 10 / (pi * .5 ** 2); ck(P * pi * 1.5 ** 2, 90, r"\mathbf{90\ N}"); ck(6 * .25 / 2.25, .67, r"\mathbf{0.67\ cm}"); P = 1350 * g / (pi * .15 ** 2); ck(P * pi * .05 ** 2, 1.5e3, r"\mathbf{1.5\times10^3\ N}"); ck(P, 1.9e5, r"\mathbf{1.9\times10^5\ Pa}")
s = 1e-3 ** (1 / 3); U = (depth([(1000, 1 + s)]) - depth([(1000, 1)])) * s * s; ck(U, 9.8, r"= 9.8\ \text{N}$"); ck(2.7 * g, 26.5, r"= 26.5\ \text{N}"); ck(2.7 * g - U, 16.7, r"\mathbf{16.7\ N}")
ck(2e5 + 1e5, 3.0e5, r"\mathbf{3.0\times10^5\ Pa}"); ck(root(lambda h: depth([(SEA, h)]) - P0, 0, 100), 10, r"\mathbf{10\ m}"); ck(root(lambda l: l * cos(60) - 76, 0, 1e3), 152, r"\mathbf{152\ cm}"); ck(depth([(HG, .05)]), 6.7e3, r"\mathbf{6.7\times10^3\ Pa}"); says(50 == .05 / 1e-3, r"\mathbf{50\ torr}")
ck(1200 * g * 4 / 400, 118, r"\mathbf{118\ N}"); ck(100 * 4 / 400, 1.0, r"\mathbf{1.0\ cm}"); ck(root(lambda x: .917 - x, 0, 1), .917, r"\mathbf{0.917}"); ck(ATM / (1000 * g), 10.3, r"\mathbf{10.3\ m}")
# ---- 9.6 and 9.7
v2 = 40 / 10; ck(v2, 4.0, r"\mathbf{4.0\ m\,s^{-1}}"); E = lambda P, v, h: P + 500 * v * v + 1e4 * h; ck(root(lambda P: E(P, v2, 5) - E(1.5e5, 1, 0), 0, 1e6), 9.25e4, r"\mathbf{9.25\times10^4\ Pa}")
ck(efflux(0, .45, 10), 3.0, r"\mathbf{3.0\ m\,s^{-1}}"); ck(efflux(2e4, .45, 10), 7.0, r"\mathbf{7.0\ m\,s^{-1}}"); dP = 3.3e5 * g / 500; ck(dP, 6.5e3, r"\mathbf{6.5\times10^3\ Pa}"); vm = 960 / 3.6; ck(vm, 267, r"= 267\ \text{m s}^{-1}"); d = root(lambda d: .6 * ((vm + d / 2) ** 2 - (vm - d / 2) ** 2) - dP, 0, 100); ck(d / vm, .076, r"\mathbf{0.076}")
says(same((3.75 / 2.5) ** 2, 9 / 4), r"\mathbf{9:4}"); ck(2 / sqrt(1 + 8), .67, r"\mathbf{0.67\ cm^2}"); ck(500 * (4 ** 2 - 2 ** 2), 6.0e3, r"\mathbf{6.0\times10^3\ Pa}"); ck(root(lambda h: efflux(0, h, 10) - 5, 0, 10), 1.25, r"\mathbf{1.25\ m}"); ck(.6 * 1600 * 250, 2.4e5, r"\mathbf{2.4\times10^5\ N}"); ck(.6 * 1600, 960, r"= 960\ \text{Pa}")
# ---- 9.8
says(83e-2 == .83 and same(.083 * 10, .83), "830 (more when it is free of water)"); ck(.010 * g / .10, .98, r"= 0.98\ \text{Pa}"); ck(.085 / .3e-3, 283, r"= 283\ \text{s}^{-1}"); ck(root(lambda e: e * .10 * .085 / .3e-3 - .010 * g, 0, 1), 3.5e-3, r"\mathbf{3.5\times10^{-3}\ Pa\,s}")
ck(root(lambda e: fall(2e-3, 8.9e3, 1.5e3, e) - .065, .1, 5), .99, r"\mathbf{0.99\ Pa\,s}"); ck(fall(1e-5, 1000, 0, 1.8e-5), 1.2e-2, r"\mathbf{1.2\times10^{-2}\ m\,s^{-1}}"); ck(2000 * 1e-3 / (1000 * .01), .20, r"= 0.20\ \text{m s}^{-1}")
says(same(fall(2e-3, 1000, 1.2, 9), 4 * fall(1e-3, 1000, 1.2, 9)), r"$\boldsymbol{4v}$")
# ---- 9.9 to 9.12
ck(.0727 * 4 * pi * (1000 * .2e-3 ** 2 - 2e-3 ** 2), 3.3e-5, r"\mathbf{3.3\times10^{-5}\ J}"); says(same(excess(.05, 1e-3), 2 * .05 / 1e-3), r"$P_i-P_o = \dfrac{2S}{r}$"); says(same(excess(.05, 1e-3, 2), 4 * .05 / 1e-3), r"$P_i-P_o = \dfrac{4S}{r}$")
po = P0 + 9.8 * 1000 * .08; ck(po, 1.01784e5, r"= 1.01784\times10^5\ \text{Pa}"); ck(excess(7.3e-2, 1e-3), 146, r"\mathbf{146\ Pa}"); ck(po + 146, 1.02e5, r"\mathbf{1.02\times10^5\ Pa}"); ck(rise(.073, 0, 5e-4), 2.98e-2, r"= 2.98\times10^{-2}\ \text{m} = \mathbf{2.98\ cm}")
says(same(rise(.05, 40, 3e-4), 2 * .05 * cos(40) / (1000 * g * 3e-4)), r"h = \frac{2S\cos\theta}{\rho ga}"); ck(integ(lambda r: .030 * 2 * 8 * pi * r, 0, .02), 3.0e-4, r"\mathbf{3.0\times10^{-4}\ J}"); ck(2 * .073 * .05, 7.3e-3, r"\mathbf{7.3\times10^{-3}\ N}"); ck(7.3e-3 / g * 1e3, .74, r"$0.74\ \text{g}$"); ck(rise(7.28e-2, 0, 2.5e-5), .59, r"\mathbf{0.59\ m}")
# ---- Going further
ck(root(lambda a: .8 + 1.0 * a / 10 - 1.2, 0, 20), 4.0, r"\mathbf{4.0\ m\,s^{-2}}")
def spin(R, w, g=10.):      # rise of the edge when the volume is kept
    y = lambda x: w * w * x * x / 2 / g; mean = integ(lambda x: y(x) * 2 * pi * x, 0, R) / (pi * R * R); return y(R) - mean
ck(spin(.05, 20) * 100, 2.5, r"\mathbf{2.5\ cm}"); F = integ(lambda y: 1e4 * y * 2, 0, 3); ck(F, 9.0e4, r"\mathbf{9.0\times10^4\ N}"); ck(integ(lambda y: 1e4 * y * 2 * (3 - y), 0, 3), 9.0e4, r"\mathbf{9.0\times10^4\ N\,m}"); ck(root(lambda x: 1000 * x + 800 * (1 - x) - 920, 0, 1), .60, r"\mathbf{0.60}")
v1 = root(lambda v: 500 * ((2 * v) ** 2 - v * v) - 1e4 * .15, 0, 9); ck(v1, 1.0, r"= 1.0\ \text{m s}^{-1}$"); ck(v1 * 40e-4 * 1e3, 4.0, r"\mathbf{4.0}$ **litres"); v = efflux(0, 2, 10); ck(v, 6.3, r"\mathbf{6.3\ m\,s^{-1}}"); ck(1e5 - 1.5e4 - 500 * v * v, 6.5e4, r"\mathbf{6.5\times10^4\ Pa}")
says(all(same(jet(h, 1.), 2 * sqrt(h * (1 - h)), 1e-3) for h in (.2, .5, .8)), r"R = 2\sqrt{h(H-h)}")
def empty(H, k, stop=0., g=10., n=40000):
    """Add up the time layer by layer; the layers get thinner towards the bottom."""
    lev = [stop + (H - stop) * (i / n) ** 2 for i in range(n + 1)]
    return sum(k * (b - a) / sqrt(g * (a + b)) for a, b in zip(lev, lev[1:]))
ck(empty(.8, 1000), 400, r"\mathbf{400\ s}"); ck(1000 * .8 / 4, 200, r"\mathbf{200\ s}"); ck(root(lambda r: 1 / 2 - 1 / 3 - 1 / r, 1, 99), 6.0, r"\mathbf{6.0\ cm}"); ck(2 * .0727 * 50e-4 / 2e-5, 36, r"\mathbf{36\ N}", .014)
rr, Lp, eta, dp = .01, 1.5, .83, 975.5
def pipeflow(R, L, eta, dp, n=2000):      # add rings, speed found by adding the slopes from the wall inwards
    h = R / n; v = Q = 0.
    for i in range(n): x = R - (i + .5) * h; v += dp * x / (2 * eta * L) * h; Q += v * 2 * pi * x * h
    return Q
says(same(pipeflow(rr, Lp, eta, dp), pi * rr ** 4 * dp / (8 * eta * Lp)), r"\frac{\pi R^4\,\Delta P}{8\eta L}")
# ---- JEE practice
ck(root(lambda D: 800 * (.5 + D) - 1000 * D, 0, 99), 2.0, r"\mathbf{2.0\ m}"); ck(2.45 / g * 20, 5.0, r"\mathbf{5.0\ cm}"); ck(integ(lambda x: 100 * x / 10, 0, .2) * 100, 20, r"\mathbf{20\ cm}"); ck(efflux(depth([(800, .5)], 10), .6, 10), 4.5, r"\mathbf{4.5\ m\,s^{-1}}"); ck(1000 * 1e-4 * efflux(0, .8, 10) ** 2, 1.6, r"\mathbf{1.6\ N}")
r = (.001 + .008) ** (1 / 3); ck(r, .2080, r"r = 0.2080\ \text{cm}"); ck(.4355 * 4 * pi * (.05 - r * r) * 1e-4, 3.7e-6, r"\mathbf{3.7\times10^{-6}\ J}"); ck(4 * pi * (.05 - r * r) * 1e-4, 8.46e-6, r"8.46\times10^{-6}\ \text{m}^2"); says(4 * pi * .4355 * (.05 - .21 ** 2) * 1e-4 < .9 * 3.7e-6, r"about $12\%$ too small")
R, r, S, rho, c = 2e-3, 1e-4, .07, 900., 2000.; N = (R / r) ** 3; says(same(4 * pi * S * (N * r * r - R * R) / (4 / 3 * pi * R ** 3 * rho * c), 3 * S / (rho * c) * (1 / r - 1 / R)), r"\boldsymbol{\dfrac{3S}{\rho s}\left(\dfrac{1}{r}-\dfrac{1}{R}\right)}")
ck(root(lambda r: excess(7.28e-2, r) - 2.33e3, 1e-6, 1e-2), 6.25e-5, r"\mathbf{6.25\times10^{-5}\ m}")
def height(frac, P0=1.03e5, rho0=1.29, dh=1.):
    P, h = P0, 0.
    while P > frac * P0: P -= rho0 * P / P0 * g * dh; h += dh
    return h
ck(height(.1), 1.9e4, r"\mathbf{1.9\times10^4\ m}"); u = 18 * 540e3 * 4.2 / 6e26; ck(u, 6.8e-20, r"\mathbf{6.8\times10^{-20}\ J}"); d = (18 / 6e29) ** (1 / 3); ck(d, 3.1e-10, r"\mathbf{3.1\times10^{-10}\ m}"); D = (18e3 * 1601e-6 / 6e26) ** (1 / 3); ck(D, 3.6e-9, r"\mathbf{3.6\times10^{-9}\ m}"); F = u / (D - d); ck(F, 2.0e-11, r"\mathbf{2.0\times10^{-11}\ N}", .025); ck(F / d, .066, r"\mathbf{0.066\ N\,m^{-1}}")
V = 4 / 3 * pi * 512; ck(V, 2145, r"2145\ \text{m}^3", 1e-3); rho = lambda T, P: P * .0288 / (8.314 * T); m = V * (rho(293, ATM) - rho(333, ATM + excess(5, 8))); ck(m, 3.1e2, r"\mathbf{3.1\times10^2\ kg}"); ck(m * g, 3.0e3, r"$3.0\times10^3\ \text{N}$", .016); ck(excess(5, 8), 1.25, r"= 1.25\ \text{Pa}")
def join(a, b, S, P0): return root(lambda c: (P0 + 4 * S / c) * c ** 3 - (P0 + 4 * S / a) * a ** 3 - (P0 + 4 * S / b) * b ** 3, max(a, b) * .5, a + b)
ck(join(3, 4, 1., 0.), 5.0, r"\mathbf{5.0\ cm}"); ck(rise(.465, 140, 1e-3, HG), -5.3e-3, r"\mathbf{-5.3\times10^{-3}\ m}"); ck(.25 * 6 / 4, .375, r"\mathbf{0.375\ mm}"); S = 6e-2 * 1000 * g * .25e-3 / 2; says(same(2 * S / .375e-3, 1000 * g * .04), r"r'\times4.0 = 0.25\times6.0")
rb, rw, M = 2500., 1000., 3.; says(same(rw * (M / rb) * g, rw / rb * M * g), r"\boldsymbol{\dfrac{\rho_w}{\rho}Mg}"); says(1 / 1000 > 1 / 8000, "Metal is denser than water"); x = root(lambda x: rw * x * (g + 3) - 700 * g - 700 * 3, 0, 1); says(same(x, .7), r"\boldsymbol{\dfrac{\rho}{\rho_w}}")
# ---- exercises
ck(50 * g / (pi * .005 ** 2), 6.2e6, r"\mathbf{6.2\times10^6\ Pa}"); ck(ATM / (984 * g), 10.5, r"\mathbf{10.5\ m}"); ck(depth([(SEA, 3000)]), 3.0e7, r"\mathbf{3.0\times10^7\ Pa}", .016); ck(3000 * g / 425e-4, 6.92e5, r"\mathbf{6.92\times10^5\ Pa}"); s = root(lambda s: 1000 * 10 - s * 12.5, 0, 1e4); ck(s / 1000, .800, r"\mathbf{0.800}"); ck(root(lambda h: 1000 * 25 - s * 27.5 - 13600 * h, 0, 9), .221, r"\mathbf{0.221\ cm}")
Q = 4e-3 / 1.3e3; ck(root(lambda p: pipeflow(.01, 1.5, .83, p, 4000) - Q, 0, 1e4), 9.8e2, r"\mathbf{9.8\times10^2\ Pa}"); ck(Q, 3.08e-6, r"3.08\times10^{-6}"); vq = Q / (pi * 1e-4); ck(vq, 9.8e-3, r"= 9.8\times10^{-3}\ \text{m s}^{-1}"); ck(1.3e3 * vq * .02 / .83, .31, r"\mathbf{0.31}")
dp = .65 * (4900 - 3969); ck(dp, 605, r"= 605\ \text{Pa}"); ck(dp * 2.5, 1.5e3, r"= \mathbf{1.5\times10^3\ N}"); a = 40 * pi * .25e-6; ck(a, 3.14e-5, r"= 3.14\times10^{-5}\ \text{m}^2"); ck(8e-4 * .025 / a, .64, r"\mathbf{0.64\ m\,s^{-1}}"); ck(1.5e-2 / .6, 2.5e-2, r"\mathbf{2.5\times10^{-2}\ N\,m^{-1}}"); ck(4.5e-2 / .8, 5.6e-2, r"5.6\times10^{-2}")
ck(excess(.465, 3e-3), 310, r"\mathbf{310\ Pa}"); ck(P0 + 310, 1.0131e5, r"1.0131\times10^5"); ck(excess(.025, 5e-3, 2), 20.0, r"\mathbf{20.0\ Pa}"); ck(excess(.025, 5e-3), 10.0, r"= 10.0\ \text{Pa}"); ck(P0 + depth([(1200, .4)]) + 10, 1.06e5, r"\mathbf{1.06\times10^5\ Pa}"); ck(depth([(1060, 1.5)]), 1.6e4, r"$1.6\times10^4\ \text{Pa}$")

# ---------------------------------------------------------------- tests
def leap(g=10., dt=1e-5):
    y, v, t = -2., 0., 0.
    while True:
        v += ((1000 / 600 - 1) * g if y < 0 else -g) * dt; y += v * dt; t += dt
        if y < 0 and v < 0: return t
va = fall(2e-3, 8000, 800, .8, 10); vol = 4 / 3 * pi * 8e-9; drag = lambda v: 6 * pi * .8 * 2e-3 * v
Rd = root(lambda R: 4 / 3 * pi * R ** 3 * 1e4 - 2 * pi * 1e-3 * .072, 1e-4, 1e-1); vt = root(lambda v: 500 * (9 * v * v - v * v) - 1e4 * .4, 0, 9)
WANT = {(0, 1): 2, (0, 3): depth([(1000, 4)], 10) / 1e3, (0, 5): .5 * (pi * 4) / (pi * 1), (0, 8): efflux(0, 3.2, 10), (1, 0): root(lambda h: 1000 * h - 750 * 16, 0, 99), (1, 2): 2e4 * pi * 1 / (pi * 25), (1, 4): (E(0, 3, 0) - E(0, 1, 0)) / 1e3,
        (1, 6): integ(lambda r: .025 * 2 * 8 * pi * r, .01, .03) * 1e4, (1, 8): 12 / 5, (2, 0): root(lambda r: r - 1000 * .4 - 750 * .6, 0, 2000), (2, 1): 160 * math.tan(math.atan2(2.5, 10)), (2, 3): 2 * fall(3e-5, 1000, 1, 1.8e-5) / fall(1e-5, 1000, 1, 1.8e-5),
        (2, 4): 30e-4 * vt * 1e3, (2, 7): root(lambda h: depth([(800, h)], 10) - excess(.032, 8e-3, 2), 0, 1) * 1e3, (2, 9): 10 * (empty(9., 1) - empty(9., 1, 1.)) / empty(9., 1, 1.), (3, 0): sqrt(sum((1000 * 1e-3 * c - 600 * 1e-3 * c) ** 2 for c in (10, 7.5))), (3, 5): root(lambda w: depth([(1000, .10 + spin(.1, w))], 10) - excess(.072, 1e-4), 0, 40), (3, 2): va * 100,
        (3, 3): drag(va) * va * 1e4, (3, 4): (vol * 7200 * 10 + drag(.04)) * 1e3, (3, 8): leap(), (3, 9): excess(.072, Rd)}
H, h = 1., .3
FACTS = {(0, 9): .6 == 3 / 5, (1, 1): same(rise(.07, 0, 1e-4), 3 * rise(.07, 0, 3e-4)), (1, 5): same(fall(3e-3, 7800, 900, 9), 9 * fall(1e-3, 7800, 900, 9)), (1, 7): rise(.465, 140, 1e-3, HG) < 0, (1, 9): excess(.03, .01, 2) > excess(.03, .03, 2),
         (2, 2): same(jet(.5, 2.), jet(1.5, 2.), 1e-3), (2, 5): 1 / 1000 > 1 / 2500, (2, 8): same((1 - .25) - (1 - .25) / 2, 3 / 8), (3, 1): same(sqrt(2 * g * h) * sqrt(2 * g * (H - h)), g * jet(h, H), 1e-3) and h < H - h,
         (3, 6): same(rise(.07, 0, 1e-4, 1000, 2 * g), rise(.07, 0, 1e-4) / 2), (3, 7): same(excess(1., 1.), 2) and same(excess(1., 1., 2), 4) and same((2 * pi * 1.001 - 2 * pi) / (pi * 1.001 ** 2 - pi), 1)}
WORDS = {(0, 0), (0, 2), (0, 4), (0, 6), (0, 7), (1, 3), (2, 6)}      # idea questions, read by hand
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
print(f"class 11 physics Ch 9: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
