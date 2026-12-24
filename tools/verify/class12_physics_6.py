"""Recompute every numerical answer in class 12 physics Ch 6 (notes and tests).   .venv/bin/python tools/verify/class12_physics_6.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here an emf is the numerical slope of a flux (or a sum of v x B over short pieces of wire), a field of a coil is a sum over short
pieces of current, rods, discs and circuits are followed in small steps of time, and work is a sum of force times small steps."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "6.electromagnetic-induction"
NOTES = open(os.path.join(ROOT, f"content/class12/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class12/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi, sin, cos, rad, deg, exp, ln = math.sqrt, math.pi, math.sin, math.cos, math.radians, math.degrees, math.exp, math.log
mu0, eps0 = 4e-7 * pi, 8.85e-12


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
    for _ in range(50): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def integ(f, a, b, n=4000): h = (b - a) / n; return sum(f(a + (i + .5) * h) for i in range(n)) * h
def rate(f, t, h=1e-5): return (f(t + h) - f(t - h)) / (2 * h)
def emf(flux, t, h=1e-5): return -rate(flux, t, h)                          # the law, with its sign
def turning(B, w, a, b): return integ(lambda r: w * r * B, a, b)            # v x B added up along a rod between the distances a and b from the axis
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def wireflux(I, l, a, b): return integ(lambda r: 2e-7 * I / r * l, a, b)    # strips beside a long wire
def centre(I, R, n=360): return sum(1e-7 * I * (2 * pi * R / n) / R ** 2 for _ in range(n))      # Biot-Savart round a loop
def solB(n, I, a, L, m=2000): return integ(lambda z: mu0 * n * I * a * a / 2 / (a * a + z * z) ** 1.5, -L / 2, L / 2, m)      # rings of a solenoid
def freerod(v0, k, stop, dt=1e-4):      # rod left alone: dv/dt = -k v ; stop(x, v, t)
    x, v, t = 0., v0, 0.
    while not stop(x, v, t):
        a = -k * v; vm = v + a * dt / 2; x += vm * dt; v += -k * vm * dt; t += dt
    return x, v, t

# ---------------------------------------------------------------- 6.2 to 6.4
ck(4e-5 * 1.2 * 1.5 * cos(rad(60)), 3.6e-5, r"\mathbf{3.6\times10^{-5}\ Wb}")
e2 = abs(emf(lambda t: .10 * (1 - t / .70) * .01 * cos(rad(45)), .3)); ck(e2, 1.0e-3, r"\mathbf{1.0\ mV}", .05); ck(e2 / .5, 2e-3, r"\mathbf{2\ mA}", .02)
f3 = lambda t: 500 * 3e-5 * pi * .01 * cos(pi * t / .25); e3 = integ(lambda t: emf(f3, t), 0, .25, 2000) / .25; ck(e3, 3.8e-3, r"\mathbf{3.8\times10^{-3}\ V}"); ck(e3 / 2, 1.9e-3, r"\mathbf{1.9\times10^{-3}\ A}")
ck(root(lambda B: 200 * B * 4e-4 / 10 - 4.8e-3, 0, 9), .60, r"\mathbf{0.60\ T}")
def fluxpoly(ps, B):      # flux through a closed path: half the sum of r x dr, dotted with a uniform B
    A = [0, 0, 0]
    for a, b in zip(ps, ps[1:] + ps[:1]): A = [x + y / 2 for x, y in zip(A, cross(a, b))]
    return sum(x * y for x, y in zip(A, B))
says(same(fluxpoly([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], (2, 3, 4)), 4), r"\boldsymbol{4B_0L^2}")
says(same(fluxpoly([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)], (1, 0, 1)), 2), r"\boldsymbol{2B_0L^2}")
ck(integ(lambda th: .20 * cos(th) * 2 * pi * .01 * sin(th), 0, pi / 2), 6.3e-3, r"\mathbf{6.3\times10^{-3}\ Wb}")      # over the curved net
f4 = lambda t: 50 * (3 * t * t - 12 * t + 4) * 1e-3; ck(emf(f4, 1), .30, r"\mathbf{+0.30\ V}"); ck(emf(f4, 4), -.60, r"\mathbf{-0.60\ V}"); ck(root(lambda t: emf(f4, t), 1, 4), 2, r"\mathbf{t = 2\ s}"); ck(f4(2) / 50 * 1e3, -8, r"12-24+4 = -8\ \text{mWb}")

# ---------------------------------------------------------------- 6.5
def rails(B, l, R, v): e = abs(emf(lambda t: B * l * (1 + v * t), 0)); I = e / R; F = B * I * l; return e, I, F, F * v
q = rails(.80, .25, .50, 3.0); ck(q[0], .60, r"\mathbf{0.60\ V}"); ck(q[1], 1.2, r"\mathbf{1.2\ A}"); ck(q[2], .24, r"\mathbf{0.24\ N}"); ck(q[3], .72, r"\mathbf{0.72\ W}")
ck(turning(1, 100 * pi, 0, 1), 157, r"\mathbf{157\ V}"); ck(turning(.4e-4, 2 * pi * 120 / 60, 0, .5), 6.3e-5, r"\mathbf{6.3\times10^{-5}\ V}")
def frameflux(x, s=.20, w=.50, B=.60): return B * s * max(0, min(x, w) - max(x - s, 0))      # front side at x
cur = lambda t: emf(lambda u: frameflux(.5 * u), t) / .40
ck(abs(cur(.2)), .15, r"\mathbf{0.15\ A}$, anticlockwise"); ck(abs(cur(1.2)), .15, r"\mathbf{0.15\ A}$ clockwise"); says(abs(cur(.7)) < 1e-9 and cur(.2) * cur(1.2) < 0, "**No current**, until the front reaches the far edge")
ck(integ(lambda t: cur(t) ** 2 * .40, 0, 2, 4000), 7.2e-3, r"\mathbf{7.2\times10^{-3}\ J}", .01)
for th in (30, 50, 80):      # slanted wire: v x B along the wire
    d = (cos(rad(th)), sin(rad(th)), 0); e = sum(a * b for a, b in zip(cross((1, 0, 0), (0, 0, 1)), d)) / sin(rad(th)); says(same(abs(e), 1), r"\boldsymbol{\dfrac{Bdv}{R}}$, **for every** $\theta$")
ck(4e-5 * 60 * 250, .60, r"= \mathbf{0.60\ V}$. Only the part"); says(cross((1, 0, 0), (0, 0, -1))[1] > 0, "The **left** tip is positive")
I15 = root(lambda I: .3 * .5 * 4 - I * .2 - I * 1.0, 0, 9); ck(I15, .50, r"\mathbf{0.50\ A}"); ck(I15 * 1.0, .50, r"\mathbf{0.50\ V}")
ck(turning(.5, 20, 0, .30) - turning(.5, 20, 0, .10), .40, r"\mathbf{0.40\ V}")

# ---------------------------------------------------------------- 6.6, 6.7
def Eind(r, R, k, B=lambda s: 1.): return integ(lambda s: k * B(s) * 2 * pi * s, 0, min(r, R)) / (2 * pi * r)
ck(Eind(.02, .03, .2), 2.0e-3, r"\mathbf{2.0\times10^{-3}\ V\,m^{-1}}"); ck(Eind(.06, .03, .2), 1.5e-3, r"\mathbf{1.5\times10^{-3}\ V\,m^{-1}}")
ck(1.6e-19 * Eind(.02, .03, .2), 3.2e-22, r"\mathbf{3.2\times10^{-22}\ N}"); ck(1.6e-19 * Eind(.06, .03, .2), 2.4e-22, r"\mathbf{2.4\times10^{-22}\ N}")
sheet = lambda d: integ(lambda x: x * x, -d / 2, d / 2) / d      # heat per volume, with dB/dt = rho = 1
says(same(sheet(1), 1 / 12), r"\frac{d^2}{12\rho}"); says(same(sheet(.1) / sheet(1), .01), r"only $\dfrac1{100}$ of the heat is left"); ck(100 * (1 - sheet(.35) / sheet(.5)), 51, r"\mathbf{51\ \%}")

# ---------------------------------------------------------------- 6.8, 6.9
says(same(centre(1., .5) * pi * .01 ** 2, mu0 * pi * .01 ** 2 / 2 / .5), r"\boldsymbol{\dfrac{\mu_0\pi r_1^2}{2r_2}}")
M13 = solB(2000, 1., .02, 400, 200000) * pi * .015 ** 2 * 1500 * .40; ck(M13, 1.1e-3, r"\mathbf{1.1\ mH}"); ck(M13 * 3 / .010, .32, r"\mathbf{0.32\ V}")
Lsol = lambda N, l, a: N * mu0 * (N / l) * pi * a * a; L14 = Lsol(1000, .5, .02); ck(L14, 3.2e-3, r"\mathbf{3.2\ mH}"); ck(integ(lambda i: L14 * i, 0, 5), .039, r"\mathbf{0.039\ J}"); ck(L14 * 5 / 1e-3, 16, r"\mathbf{16\ V}", .02)
uB = lambda b: b * b / 2 / mu0; ck(uB(1), 4.0e5, r"\mathbf{4.0\times10^5\ J\,m^{-3}}"); ck(eps0 * 9e12 / 2, 40, r"\mathbf{40\ J\,m^{-3}}")
ck(1e-2 / 2 * 1, 5e-3, r"\mathbf{5\times10^{-3}\ Wb}")
I27 = lambda t: t / 5 if t < 5 else 1 - .6 * (t - 5) if t < 10 else -2 + .1 * (t - 10) if t < 30 else 0.
says(same(rate(I27, 7) / rate(I27, 3), -3), r"\boldsymbol{-3e}"); says(same(rate(I27, 15) / rate(I27, 3), .5), r"\boldsymbol{+\dfrac e2}"); says(rate(I27, 40) == 0, r"$\mathbf0$")
f28 = lambda t: 7 * pi * .02 ** 2 / 4 * mu0 * 900 * (3 * t * t + 5); says(same(emf(f28, 2.), -.5 * pi * mu0 * 900 * 7 * .02 ** 2 * 3 * 2), r"\boldsymbol{-\tfrac12\pi\mu_0nN\,b^2\,k\,t}")
ck(.30 * 3 / .020, 45, r"\mathbf{45\ V}"); ck(integ(lambda i: .30 * i, 1, 4), 2.25, r"\mathbf{2.25\ J}")
says(same(Lsol(200, 2 * .3, .01) / Lsol(100, .3, .02), .5), r"= \mathbf{\tfrac12}$"); ck(-(.040 * 200 + .015 * -300), -3.5, r"\mathbf{-3.5\ V}")
W32 = uB(1.5) * pi * .45 ** 2 * 1.5; ck(W32, 8.5e5, r"\mathbf{8.5\times10^5\ J}"); says(same(W32, .5 * 1000 * (150 / 3.6) ** 2, .05), r"A small car at about $150\ \text{km h}^{-1}$")

# ---------------------------------------------------------------- 6.10
gen = lambda N, B, A, f: (lambda t: emf(lambda u: N * B * A * cos(2 * pi * f * u), t))
g16 = max(gen(100, .010, .10, .5)(i / 1000) for i in range(1000)); ck(g16, .314, r"\mathbf{0.314\ V}"); ck(6 / g16, 19, "about $19$ times", .02); ck(6 / g16 * .01, .19, r"$0.19\ \text T$")
g33 = gen(200, .20, .050, 50); ck(g33(1 / 200), 628, r"\mathbf{628\ V}"); ck(g33(1 / 600), 314, r"\mathbf{314\ V}")
ck(24 / 12, 2.0, r"\mathbf{2.0\ A}"); ck(24 * 2 / 60, .80, r"\mathbf{0.80\ N\,m}")

# ---------------------------------------------------------------- going further
k17 = root(lambda k: freerod(1., k, lambda x, v, t: x >= .4, 1e-3)[1] - .75, .1, 2); x17, v17, _ = freerod(1., k17, lambda x, v, t: v < 1e-5, 1e-3); ck(x17, 1.6, r"\mathbf{1.6\ m}"); ck(100 * (1 - freerod(1., k17, lambda x, v, t: x >= .4, 1e-3)[1] ** 2), 44, r"$\mathbf{\tfrac7{16}}$, or $44\ \%$")
f18 = lambda t: (.5 - .1 * t) * .40 * (2 + .5 * t); i18 = lambda t: emf(f18, t) / .10; ck(i18(0), -.20, r"\mathbf{0.20\ A}$, **anticlockwise**"); ck(i18(2.), .60, r"\mathbf{0.60\ A}$, **clockwise**"); ck(root(i18, 0, 2), .50, r"\mathbf{t = 0.50\ s}")
I19 = lambda t: 3 * t / 6e-6 if t < 6e-6 else 3 * (8e-6 - t) / 2e-6; e19 = lambda t: emf(lambda u: 4e-6 * I19(u), t, 1e-10); ck(abs(e19(3e-6)), 2.0, r"\mathbf{2.0\ V}"); ck(abs(e19(7e-6)), 6.0, r"\mathbf{6.0\ V}"); says(abs(integ(e19, 0, 8e-6)) < 1e-9, r"= \mathbf0$. It must be so"); ck(integ(lambda t: e19(t) ** 2 / 4, 0, 8e-6) / 8e-6, 3.0, r"\mathbf{3.0\ W}")
turning_k = turning(.50, 1., 0, .10)
def disc(E, B=.50, r0=.10, a=.010, m=.075, R=.020, g=10., J=1e-4, dt=1e-3):      # followed in time from rest; J only sets how long it takes
    w = 0.; arm = integ(lambda r: B * r, 0, r0)
    for _ in range(200000): I = (turning_k * w - E) / R; w += (m * g * a - arm * I) / (J + m * a * a) * dt
    return a * w, I
v0_, I0_ = disc(0.); v1_, I1_ = disc(.040); ck(v0_, .24, r"\mathbf{0.24\ m\,s^{-1}}"); ck(v1_, .40, r"\mathbf{0.40\ m\,s^{-1}}"); ck(I0_, 3.0, r"= 3.0\ \text A$. The circuit"); ck(.75 * v1_, .30, r"\mathbf{0.30\ W}"); ck(I1_ ** 2 * .020, .18, r"\mathbf{0.18\ W}"); ck(.040 * I1_, .12, r"\mathbf{0.12\ W}")
def slide(dens, res, v0=20., s=.10, B=.50, A=1e-6, w=.30, dt=1e-5):      # frame through a wide strip, force from the slope of the flux
    m, R = 4 * s * A * dens, 4 * s * res / A; x, v = 0., v0; inside = 0
    while v > 2e-3 and x < w + s:
        edge = (x < s) - (w < x); e = B * s * v * edge; v -= B * s * abs(e) / R / m * dt; x += v * dt
        if x >= s and not inside: inside = v
    return x, inside
xc, vc = slide(8.96e3, 1.7e-8); xa, _ = slide(2.70e3, 2.8e-8); ck(20 - vc, 10.3, r"= 10.3\ \text{m s}^{-1}$. After going in it still has $9.7"); ck(100 * (xc - .30), 9.5, r"\mathbf{9.5\ cm}"); ck(100 * xa, 9.7, r"\mathbf{9.7\ cm}"); ck(2 * (20 - vc), 20.5, r"more than $20.5\ \text{m s}^{-1}$")
says(same(slide(8.96e3, 1.7e-8, A=3e-6)[0], xc, 5e-3), "A thicker wire wouldn't help"); says(same(.25 * .10 / (16 * 8.96e3 * 1.7e-8), 20 - vc, 5e-3), r"\boldsymbol{\dfrac{B^2s}{16\,\rho_{\text m}\rho}}"); ck(.25 * .10 / (16 * 2.70e3 * 2.8e-8), 20.7, r"= 20.7\ \text{m s}^{-1}$. That's more")

# ---------------------------------------------------------------- JEE practice, with made-up numbers put into the printed formulas
B0, w, R, a, d, l, m, v, L, C = .7, 3., 2., .3, .4, .5, .06, 1.3, .8, .5
f36 = lambda t: pi * a * a * B0 * cos(w * t); says(same(emf(f36, pi / 2 / w) / R, pi * a * a * B0 * w / R) and abs(emf(f36, pi / w)) < 1e-6 and emf(f36, 1.5 * pi / w) < 0, r"\boldsymbol{\dfrac{\pi a^2B_0\omega}{R}}")
f37 = lambda t: B0 * sin(w * t) * d * v * t; t = .37; br = w * v * t * cos(w * t) + v * sin(w * t); says(same(rate(f37, t) / R, B0 * d / R * br), r"\boldsymbol{\dfrac{B_0d}{R}\,(\omega x\cos\omega t+v\sin\omega t)}"); says(same(rate(f37, t) / R * d * B0 * sin(w * t), B0 ** 2 * d * d / R * br * sin(w * t)), r"(\omega x\cos\omega t+v\sin\omega t)\sin\omega t}")
Bt = lambda t: .7 + .4 * t; f38 = lambda t: Bt(t) * l * (1.1 + v * t); says(same(-rate(f38, 0) / R * l * Bt(0) / m, -Bt(0) * l * l / m / R * (Bt(0) * v + 1.1 * .4)), r"\boldsymbol{-\dfrac{B\,l^2}{mR}\left(Bv+x\dfrac{\mathrm dB}{\mathrm dt}\right)}")
k = B0 ** 2 * l * l / m / R; x, vv, tt = freerod(2., k, lambda x, v, t: t >= .5); says(same(vv, 2 * exp(-k * .5)), r"\boldsymbol{u_0\,e^{-B^2l^2t/mR}}"); says(same(integ(lambda t: (B0 * l * 2 * exp(-k * t)) ** 2 / R, 0, .5), .5 * m * (4 - vv * vv)), r"\boldsymbol{\tfrac12mu_0^2-\tfrac12mv^2}")
def hit(ph): x, y = -cos(ph), sin(ph); return min(l / abs(x) if abs(x) > 1e-9 else 9e9, l / y if y > 1e-9 else 9e9)      # rod from O to the frame
for ph, form, s in ((.5, 1 / cos(.5), r"\boldsymbol{\dfrac{Bl\omega}{2\lambda\cos\omega t}}"), (1.4, 1 / sin(1.4), r"\boldsymbol{\dfrac{Bl\omega}{2\lambda\sin\omega t}}"), (2.8, 1 / abs(cos(2.8)), r"\boldsymbol{\dfrac{Bl\omega}{2\lambda\,|\cos\omega t|}}")): says(same(turning(B0, w, 0, hit(ph)) / (1.7 * hit(ph)), B0 * l * w / 2 / 1.7 * form), s)
says(same(rate(lambda t: wireflux(5 * t, l, .1, .3), 1., 1e-3) / R, mu0 * l * 5 / 2 / pi / R * ln(3)), r"\boldsymbol{\dfrac{\mu_0l\lambda}{2\pi R}\ln\dfrac x{x_0}}"); says(same(wireflux(6., l, .1, .1 + .25) / R, mu0 * 6 * l / 2 / pi / R * ln(.35 / .1)), r"\boldsymbol{\dfrac{\mu_0I_0L_1}{2\pi R}\ln\dfrac{x+L_2}{x}}")
Q, b = 2e-3, .45; om = integ(lambda t: Q * Eind(b, a, B0 / 2.) * b / (m * b * b), 0, 2., 50); says(same(om, Q * B0 * a * a / 2 / m / b / b), r"\boldsymbol{\dfrac{QBa^2}{2mb^2}}")
th = rad(28); vs, g, dt = 0., 9.8, 1e-5
for _ in range(40000):
    n_ = (-cos(th), -sin(th), 0); e = cross(tuple(vs * c for c in n_), (0, B0, 0))[2] * d; F = cross((0, 0, e / R * d), (0, B0, 0)); vs += (g * sin(th) + (F[0] * n_[0] + F[1] * n_[1]) / m) * dt
kk = B0 ** 2 * d * d * cos(th) ** 2; says(same(vs, m * g * R * sin(th) / kk * (1 - exp(-kk * .4 / m / R))), r"\boldsymbol{\dfrac{mgR\sin\theta}{B^2d^2\cos^2\theta}\left(1-e^{-B^2d^2\cos^2\theta\,t/mR}\right)}")
qq = 0.; iL = 0.
for _ in range(40000): qq += (B0 * d * v - qq / C) / R * dt; iL += (B0 * d * v - iL * R) / L * dt
says(same((B0 * d * v - qq / C) / R, B0 * d * v / R * exp(-.4 / R / C)), r"\boldsymbol{\dfrac{Bdv}{R}\,e^{-t/RC}}"); says(same(iL, B0 * d * v / R * (1 - exp(-R * .4 / L))), r"\boldsymbol{\dfrac{Bdv}{R}\left(1-e^{-Rt/L}\right)}")
lam = .9; e46 = lambda v: rate(lambda t: pi * l * l * B0 * (1 + lam * (2 - v * t)), 0.); says(same(e46(v) ** 2 / R, (pi * l * l * B0 * lam) ** 2 * v * v / R), r"\boldsymbol{\dfrac{(\pi l^2B_0\lambda)^2v^2}{R}}"); says(same(root(lambda u: m * g * u - e46(u) ** 2 / R, 1e-3, 99), m * g * R / (pi * l * l * B0 * lam) ** 2), r"\boldsymbol{\dfrac{mgR}{(\pi l^2B_0\lambda)^2}}")
V47 = root(lambda V: (.9 - V) / 1.0 - V / 3 - V / 6, 0, 1); ck(.9 - V47, .30, r"\mathbf{0.30\ A}"); ck(V47 / 3, .20, r"\mathbf{0.20\ A}$ in the"); ck(V47 / 6, .10, r"\mathbf{0.10\ A}"); ck((.9 - V47) * .5 * .6, .090, r"\mathbf{0.090\ N}")
v1, v2 = 1., 0.
for _ in range(200000): i = (v1 - 2 * v2); v1 -= i * 1e-4; v2 += 2 * i * 1e-4
says(same(v2, .4), r"\boldsymbol{v_2 = \tfrac25v_0}"); says(same(v1, .8), r"\boldsymbol{v_1 = \tfrac45v_0}"); says(same(1 - v1 * v1 - v2 * v2, .2), r"$\mathbf{\tfrac15}$ has become heat")
ck(9 + 4 + 2 * .5 * 6, 19, r"\mathbf{19\ mH}"); ck(9 + 4 - 2 * .5 * 6, 7.0, r"\mathbf{7.0\ mH}")
h50 = .04; ck(integ(lambda x: (lambda r: Eind(r, .05, .5) * h50 / r)(sqrt(x * x + h50 ** 2)), -.03, .03, 200), 6.0e-4, r"\mathbf{6.0\times10^{-4}\ V}")      # E along the rod
e51 = turning(.8, 100 * pi, 0, .10); ck(e51, 1.26, r"\mathbf{1.26\ V}"); ck(integ(lambda r: 100 * .8 * r, 0, .10), .40, r"\mathbf{0.40\ N\,m}")
I52 = 5e-3 * pi * .02 ** 2 / 1e-7; ck(I52, 63, r"\mathbf{63\ A}"); ck(integ(lambda i: 1e-7 * i, 0, I52), 2.0e-4, r"\mathbf{2.0\times10^{-4}\ J}", .02)

# ---------------------------------------------------------------- exercises
ck(abs(emf(lambda t: mu0 * 1500 * (2 + 20 * t) * 2e-4, .05)), 7.5e-6, r"\mathbf{7.5\times10^{-6}\ V}"); ck(.3 * .08 * .01, 2.4e-4, r"\mathbf{2.4\times10^{-4}\ V}"); ck(2 / 1, 2, r"\mathbf{2\ s}"); ck(.3 * .02 * .01, .6e-4, r"\mathbf{0.6\times10^{-4}\ V}"); ck(8 / 1, 8, r"\mathbf{8\ s}")
ck(turning(.5, 400, 0, 1), 100, r"\mathbf{100\ V}"); ck(.3e-4 * 10 * 5, 1.5e-3, r"\mathbf{1.5\times10^{-3}\ V}"); says(cross((0, 0, -1), (0, 1, 0))[0] > 0, "The **eastern end** is at the higher potential"); ck(200 * .1 / 5, 4, r"\mathbf{4\ H}"); ck(1.5 * 20, 30, r"\mathbf{30\ Wb}")

# ================================================================ tests
def swing(X, x0, k=20., m=.050, Bl=.50, r=1e-3, dt=4e-6):      # rod on springs, with a capacitor (behind a tiny resistance r) or a coil, followed over one period
    x, v, I, Qc, t, lo, top, old = x0, 0., 0., 0., 0., x0, 0., 0.
    while not (old > 0 >= v):
        old = v
        if X[0] == "C": I = (Bl * v - Qc / X[1]) / r; Qc += I * dt
        v += (-k * x - Bl * I) / m * dt
        if X[0] == "L": I += Bl * v / X[1] * dt
        x += v * dt; t += dt; lo = min(lo, x); top = max(top, abs(I))
    return t, lo, top
def lag(F=1.5, B=.5, l=.2, R=.02, u=10., m=.1, dt=1e-4):
    v = 0.
    for _ in range(100000): i = B * l * (u - v) / R; v += (i * l * B - F) / m * dt
    return u - v, i * i * R
def wrongway(m=.020, E=1.5, Bl=.10, R=1., dt=1e-3):
    v, h = -5., 0.
    for _ in range(60000): i = (E - Bl * v) / R; vn = v + i * Bl / m * dt; i = (E - Bl * (v + vn) / 2) / R; h += i * i * R * dt; v = vn
    return h
def fly(k=1.):      # time between two marks
    return freerod(6., root(lambda k: freerod(6., k, lambda x, v, t: x >= 1.5)[1] - 4.5, .1, 3), lambda x, v, t: x >= 1.5)[2]
def flip(B=.010, A=20e-4, L=1e-7): return integ(lambda th: (B * A - B * A * cos(th)) / L * A * B * sin(th), 0, pi)      # torque times angle
def lift(u, K1=.20, K2=.40, m=.020, R=.20, g=10., dt=2e-3):      # hand pulls rod 1 at u, rod 2 climbs from rest; share of the hand's power that lifts, in the end
    v = 0.
    for _ in range(5000): i = (K1 * u - K2 * v) / R; v += (i * K2 / m - g) * dt
    return m * g * v / (K1 * i * u)
def apart(I=2., L=.1, M0=.030):      # force from the work balance: supply - field, in small steps of M
    n = 1000; W = 0.; U = lambda M: (2 * L + 2 * M) * I * I / 2
    for i in range(n): M, N = M0 * (1 - i / n), M0 * (1 - (i + 1) / n); W += U(N) - U(M) - I * ((2 * L + 2 * N) * I - (2 * L + 2 * M) * I)
    return W
Bg = lambda t: .4 * t if t < 1 else .4 if t < 3 else .1 * (7 - t)
heat = lambda a, b: integ(lambda t: rate(Bg, t) ** 2, a, b)
Tc, _, _ = swing(("C", .10), .04); _, xl, il = swing(("L", .050), .04)
def shorted(L1=20., L2=5., M=6.):      # secondary flux stays zero while I1 grows by 1
    i2 = root(lambda i: L2 * i + M, -99, 99); return L1 + M * i2
WANT = {(0, 0): .30 * 4e-4 * 1e6, (0, 3): 1e6 * integ(lambda r: 4e-5 * rad(100) / .5 * r, 0, .6), (0, 4): abs(emf(lambda t: .24 / 3 * (3 - 80 * t), .02)), (0, 5): root(lambda h: 4 * 10 * h - integ(lambda i: 2 * i, 0, 6), 0, 9), (0, 7): 5 * (gen(1, 1, 1, 12)(1 / 48) / gen(1, 1, 1, 10)(1 / 40)) ** 2,
        (1, 0): rails(1, 1, 2 / .30, 5.0)[3], (1, 2): heat(0, 1) / heat(3, 7), (1, 3): 1e3 * root(lambda M: integ(lambda t: abs(rate(lambda u: M * 2 * cos(pi * u), t)) / 20, 0, 1) - 60e-6, 0, 1), (1, 4): 100 * (1 - Lsol(50, 1.2, .01) / Lsol(50, 1, .01)), (1, 5): 2 * sheet(.10) / sheet(.50) * (max(rate(lambda t: sin(400 * 2 * pi * t), i * 1e-5, 1e-7) for i in range(300)) / max(rate(lambda t: sin(50 * 2 * pi * t), i * 1e-4, 1e-7) for i in range(300))) ** 2,
        (1, 8): 6 * (12 * pi * (1 / 12 / 2 / pi) ** 2) / (4 * pi * (1 / 4 / 2 / pi) ** 2),
        (2, 0): fly(), (2, 2): root(lambda r: Eind(r, 4, 1) - Eind(1, 4, 1), 4, 99), (2, 3): root(lambda I: 12 * (.30 - .10 * I) / .60 - I, 0, 9), (2, 4): shorted(), (2, 7): 40 * (uB(2) * .5) / (uB(1) * 1), (2, 8): 1e3 * integ(lambda t: abs(emf(lambda u: 100 * .05 * 20e-4 * cos(2 * pi * u), t)) / 4, 0, 1), (2, 9): wrongway(),
        (3, 0): Tc, (3, 1): -100 * xl, (3, 2): il, (3, 4): lag()[1], (3, 5): 1e3 * flip(), (3, 7): root(lambda u: lift(u) - .80, 1., 9.), (3, 9): apart()}
def expo(f, a=.5, b=.8): return round(ln(f(b) / f(a)) / ln(b / a), 2)
def coupl(d, R=1., gap=.25, N=24):      # flux of T (anticlockwise, 1 A) through R shifted by d; the coils lie a little apart so that the wires never touch
    def Bz(x, y): return sum(1e-7 * (2 * pi * R / 60) * ((-sin(p)) * (y - R * sin(p)) - cos(p) * (x - R * cos(p))) / ((x - R * cos(p)) ** 2 + (y - R * sin(p)) ** 2 + gap ** 2) ** 1.5 for p in (2 * pi * i / 60 for i in range(60)))
    h = 2 * R / N; return sum(Bz(d + u, w) for u in ((-R + (i + .5) * h) for i in range(N)) for w in ((-R + (j + .5) * h) for j in range(N)) if u * u + w * w < R * R) * h * h
d0 = next(x / 20 for x in range(16, 38) if coupl(x / 20) > 0 > coupl(x / 20 + .05)) + .025
def halves(e=16., a=2., b=6.): I = e / (a + b); return I * a, I * b, abs(I * a + e), abs(I * a - e)
kf = .6; I1 = root(lambda i: i + kf * (-kf * i) - 1, 0, 9); I2 = -kf * I1; En = I1 * I1 + I2 * I2 + 2 * kf * I1 * I2
tm = 1.; EE = lambda t: emf(lambda u: cos(3 * u) * cos(3 * u), t); peak = max(EE(i / 1000) for i in range(2200)); up = lambda v, B: cross(v, B)
FACTS = {(0, 1): same((2 * 5 * 5 / 7) / (5 * 5 / 7), 2), (0, 2): -((0) - (1)) > 0, (0, 8): same(max(rate(lambda t: 1 / (1 + (1.5 * t) ** 2), i / 1000 - 3) for i in range(6000)) / max(rate(lambda t: 1 / (1 + t * t), i / 1000 - 3) for i in range(6000)), 1.5),
         (0, 9): up((1, 0, 0), (0, 1, 0))[2] > 0 and same(3e-5 * 1.2 * 5, .18e-3), (1, 1): abs(sum(x * y for x, y in zip(up((.4, -.3, 0), (0, 0, -1)), (.4, -.3, 0)))) < 1e-12 and abs(up((1, 0, 0), (0, 0, -1))[1] * .3) > 0,
         (1, 6): same(root(lambda v: 2 - v, 0, 9), 2) and same(2 * 2, 4), (2, 1): d0 > 0 and coupl(d0 + .1) < 0 < coupl(d0 - .1), (2, 5): same(peak, 3) and same(EE(.2), EE(.2 + pi / 3)), (3, 3): [round(x, 6) for x in halves()] == [4, 12, 20, 12],
         (3, 6): [expo(lambda r: Eind(r, 1, 1, g)) for g in (lambda s: 1., lambda s: s, lambda s: 1 / s)] == [1, 2, 0] and expo(lambda r: Eind(r, 1, 1), 2, 3) == -1, (3, 8): same(I1, 1.56, 3e-3) and same(I2, -.94, 3e-3) and same(En, 1.56, 3e-3)}
WORDS = {(0, 6), (1, 7), (1, 9), (2, 6)}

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
print(f"class 12 physics Ch 6: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
