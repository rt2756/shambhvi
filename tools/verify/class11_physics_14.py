"""Recompute every numerical answer in class 11 physics Ch 14 (notes and tests).   .venv/bin/python tools/verify/class11_physics_14.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here crests are followed one by one (Doppler, beats), pulses and strings are moved in small time steps, resonances are
found as the zeros of the end condition, travel times and energies are added up piece by piece. Tests: every number key by such a route."""
import cmath, json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "14.waves"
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

g, R = 9.8, 8.314
def peak(f, a, b, n=200000): return max(f(a + (b - a) * i / n) for i in range(n + 1))
def zeros(f, a, b, n=20000):
    """All sign changes of f between a and b."""
    out, h = [], (b - a) / n
    for i in range(n):
        p, q = a + i * h, a + (i + 1) * h
        if f(p) * f(q) < 0: out.append(root(f, p, q))
    return out
def modes(ends, L, v, top):
    """Resonances of a string or pipe up to `top` Hz. Start with the left end condition, go L along the wave, ask for the right one."""
    left, right = ends      # N: displacement zero, A: slope zero
    def f(nu):
        k = 2 * pi * nu / v; return (math.sin(k * L) if right == "N" else math.cos(k * L)) if left == "N" else (math.cos(k * L) if right == "N" else -math.sin(k * L))
    return zeros(f, 1.234e-4 * top, top)
def doppler(nu, v, xs, vs, xo, vo, wind=0., t0=0.):
    """Two crests one period apart are followed from a source to a listener on a line (positions, velocities along +x)."""
    def arrive(t):
        x = xs + vs * t; s = 1 if xo + vo * t > x else -1; c = s * v + wind; return t + (xo + vo * t - x) / (c - vo)
    T = 1e-3 / nu; return nu * T / (arrive(t0 + T) - arrive(t0))
def echo(nu, v, xs, vs, wall): return doppler(doppler(nu, v, xs, vs, wall, 0.), v, wall, 0., xs, vs)
def travel(speed, a, b, n=200000): return integ(lambda x: 1 / speed(x), a, b, n)
def follow(f, t, dt, x, w):
    """Where is the crest of f(x, t) that was at x a time dt later? Looks within w."""
    return max((x + w * (i / 20000 - .5) for i in range(20001)), key=lambda X: f(X, t + dt))
def simulate(v, y, u, dx, dt, steps, left="N", right="N", F=1.):
    """String in small steps; v is a list of speeds (one per gap), the tension is the same everywhere."""
    n = len(y); mu = [F / c ** 2 for c in v]; m = [((mu[i - 1] if i else 0) + (mu[i] if i < n - 1 else 0)) / 2 * dx for i in range(n)]; y = y[:]; u = u[:]
    for _ in range(steps):
        for i in range(n):
            f = (F * (y[i + 1] - y[i]) / dx if i < n - 1 else 0) - (F * (y[i] - y[i - 1]) / dx if i else 0)
            if (i == 0 and left == "N") or (i == n - 1 and right == "N"): continue
            u[i] += f / m[i] * dt
        for i in range(n): y[i] += u[i] * dt
    return y, u
# ---- 14.1 to 14.3
w2 = lambda x, t: .005 * math.sin(80 * x - 3 * t)
ck(1e3 * peak(lambda x: w2(x, 0), 0, .1), 5, r"0.005\ \text{m} = \mathbf{5\ mm}"); z = zeros(lambda x: w2(x, .1), 0, .2); ck(100 * (z[2] - z[0]), 7.85, r"\mathbf{7.85\ cm}"); z = zeros(lambda t: w2(.01, t), 0, 5); ck(z[2] - z[0], 2.09, r"\mathbf{2.09\ s}"); ck(1 / (z[2] - z[0]), .48, r"\mathbf{0.48\ Hz}")
ck(1e3 * w2(.3, 20), 5.0, r"$y = 5\sin97^\circ = \mathbf{5.0\ mm}", .01); ck(80 * .3 - 3 * 20 + 12 * pi, 1.70, r"$1.70\ \text{rad} = 97^\circ$"); ck(math.degrees(80 * .3 - 60 + 12 * pi), 97, r"$1.70\ \text{rad} = 97^\circ$")
W = lambda x, t, a=2., k=3., w=5., p=.4: a * math.sin(k * x - w * t + p)
says(all(abs(W(x, t) - 2 * math.cos(5 * t - 3 * x - .4 + pi / 2)) < 1e-12 for x in (.1, .7) for t in (.2, 1.3)), r"y = a\cos\left(\omega t-kx-\varphi+\frac\pi2\right)")
says(all(abs((W(x, t + 1e-6) - W(x, t - 1e-6)) + 5 / 3 * (W(x + 1e-6, t) - W(x - 1e-6, t))) < 1e-11 for x in (.1, .7) for t in (.2, 1.3)), r"v_y = -v\times(\text{slope})")
says(follow(lambda x, t: W(x, t), 0, .05, (pi / 2 - .4) / 3, 1.) > (pi / 2 - .4) / 3, r"- $kx-\omega t$ (opposite signs): moves in the $+x$ direction."); says(follow(lambda x, t: W(x, -t), 0, .05, (pi / 2 - .4) / 3, 1.) < (pi / 2 - .4) / 3, r"- $kx+\omega t$ (same signs): moves in the $-x$ direction.")
p5 = lambda x, t: 5 * math.sin(100 * pi * t - .4 * pi * x)
ck(peak(lambda x: p5(x, 0), 0, 9), 5, r"$a = \mathbf{5\ m}$"); z = zeros(lambda x: p5(x, .001), .1, 9); lam = z[2] - z[0]; ck(lam, 5, r"= \mathbf{5\ m}$."); z = zeros(lambda t: p5(.3, t), 0, .05); nu = 1 / (z[2] - z[0]); ck(nu, 50, r"\mathbf{50\ Hz}"); ck(lam * nu, 250, r"\mathbf{250\ m\,s^{-1}}"); ck(peak(lambda t: (p5(.3, t + 1e-7) - p5(.3, t - 1e-7)) / 2e-7, 0, .02), 1571, r"500\pi = \mathbf{1571\ m\,s^{-1}}", 1e-3)
ck(peak(lambda q: 3 * math.sin(q) + 4 * math.cos(q), 0, 7), 5, r"\sqrt{3^2+4^2} = \mathbf{5\ cm}")
ck(5e-3 / .72, 6.9e-3, r"6.9\times10^{-3}\ \text{kg m}^{-1}"); ck(sqrt(60 / (5e-3 / .72)), 93, r"\mathbf{93\ m\,s^{-1}}")
def runpulse():      # hump on a string with F = 60 N, mu = 0.72 g..., followed in small steps: the speed comes out of Newton's law
    v = sqrt(60 / (5e-3 / .72)); dx = .002; n = 361; h = lambda x: math.exp(-((x - .15) / .03) ** 2); y = [h(i * dx) for i in range(n)]; u = [v * 2 * (i * dx - .15) / .03 ** 2 * y[i] for i in range(n)]; dt = .5 * dx / v; s = 400; mu = 5e-3 / .72
    y, _ = simulate([sqrt(60 / mu)] * (n - 1), y, u, dx, dt, s, F=60.); return (max(range(n), key=lambda i: y[i]) * dx - .15) / (s * dt)
ck(runpulse(), 93, r"\mathbf{93\ m\,s^{-1}}", .01)
rho = 29e-3 / 22.4e-3; ck(rho, 1.29, r"= 1.29\ \text{kg m}^{-3}"); vN = sqrt(1.01e5 / rho); ck(vN, 280, r"\mathbf{280\ m\,s^{-1}}"); ck(100 * (331 - vN) / 331, 15, r"about $15\%$ too small", .05)
def vgas(gam, P, r): d = 1e-4; B = -(P * (1 / (1 + d)) ** gam - P * (1 / (1 - d)) ** gam) / (2 * d); return sqrt(B / r)      # bulk modulus from squeezing the gas a little
ck(vgas(1.4, 1.01e5, rho), 331, r"280\times\sqrt{1.4} = \mathbf{331\ m\,s^{-1}}", 2e-3); vT = lambda T, M=.029, gam=1.4: vgas(gam, 1e5, 1e5 * M / R / T)
ck(vT(301) - vT(300), .6, r"about $0.6\ \text{m s}^{-1}$ more", .05); ck(100 * (vT(313) / vT(293) - 1), 3, r"by only $3\%$", .13); says(same(vgas(1.4, 2e5, 2 * rho), vgas(1.4, 1e5, rho)), r"- **Pressure:** no effect"); says(vT(300, .0287, 1.398) > vT(300, .029), r"damp air is a little faster")
ck(root(lambda T: vT(T) - 3 * vT(273), 300, 9000) - 273, 2184, r"\mathbf{2184\ ^\circ C}", 1e-3); ck(sqrt(3 * R * 300 / .029) / vT(300), 1.46, r"\mathbf{1.46}")
ck(travel(lambda r: 5 if 1000 < abs(r) < 3500 else 8, -6400, 6400), 1975, r"$1975\ \text{s} = \mathbf{32\ min\ 55\ s}$", 1e-3); says(32 * 60 + 55 == 1975, r"\mathbf{32\ min\ 55\ s}")
# ---- 14.4 to 14.7
amp2 = lambda a, b, d: peak(lambda q: a * math.sin(q) + b * math.sin(q + math.radians(d)), 0, 6.3)
ck(amp2(4, 4, 60), 6.9, r"2\times4.0\times\cos30^\circ = \mathbf{6.9\ mm}"); says(same(amp2(1, 1, 120), 1, 1e-5) and amp2(1, 1, 180) < 1e-9, r"120 degrees: the sum has the amplitude a. 180 degrees: the sum is zero everywhere")
def bounce(right):      # a hump runs to the right end and comes back: (height at the end at most, height afterwards)
    dx = .01; n = 201; h = lambda x: math.exp(-((x - 1.2) / .1) ** 2); y = [h(i * dx) for i in range(n)]; u = [2 * (i * dx - 1.2) / .01 * y[i] for i in range(n)]; top = 0
    for _ in range(32): y, u = simulate([1.] * (n - 1), y, u, dx, .005, 10, right=right); top = max(top, abs(y[-1]))
    return top, max(y, key=abs)
b1, b2 = bounce("N"), bounce("A"); says(b1[0] < 1e-9 and same(b1[1], -1, .02), r"The pulse comes back **upside down**"); says(same(b2[0], 2, .02) and same(b2[1], 1, .02), r"For a moment the end is at **twice** the height")
ck(modes("AA", .3, 330, 1200)[0], 550, r"= 550\ \text{Hz}$"); says(any(same(m, 1100, 1e-6) for m in modes("AA", .3, 330, 1200)), r"the **second harmonic**"); c = modes("NA", .3, 330, 1500); ck(c[0], 275, r"= 275\ \text{Hz}$"); says(not any(same(m, 1100, .05) for m in c), r"**no resonance**.")
def beats(a, b): f = lambda t: abs(2 * math.cos(pi * (a - b) * t)); n = 20000; v = [f((i + .5) / n) for i in range(-1, n + 1)]; return sum(v[i] >= v[i - 1] and v[i] > v[i + 1] for i in range(1, n + 1))      # loud moments in one second
says(beats(11, 9) == 2, r"The sum is loud at 0, 0.5 and 1.0 seconds"); says([b for b in (422, 432) if beats(427, b) == 5 and any(beats(427, b + d) == 3 for d in (1, 2, 3))] == [422], r"\mathbf{422\ Hz}"); says([beats(440, x) for x in (441, 442, 445)] == [1, 2, 5], r"one swell in each second, then two, then five")
z = zeros(lambda x: math.sin(2 * pi * x / 20), 5, 55); ck(2 * (z[1] - z[0]), 20, r"\mathbf{20\ cm}"); st = lambda t: math.cos(2 * pi * 256 * t); ck(zeros(st, 0, .003)[0], 9.8e-4, r"\mathbf{9.8\times10^{-4}\ s}"); ck(360 / 256, 1.41, r"\mathbf{1.41\ m}")
m4 = modes("NN", 1., 100., 220); says(all(same(m, 50 * (i + 1), 1e-6) for i, m in enumerate(m4)), r"$\mathbf{1:2:3:4}$"); c = modes("NA", .2, 330, 1300); ck(c[0], 412.5, r"= 412.5\ \text{Hz}$"); says(same(c[1], 1237.5, 1e-6), r"the **third harmonic** (first overtone)"); says(same(modes("AA", 1, 340, 200)[0], modes("NA", .5, 340, 200)[0], 1e-6), r"\boldsymbol{\dfrac L2}$.")
says([b for b in (507, 517) if any(beats(512, b - d) == 5 for d in range(1, 12))] == [517], r"\mathbf{517\ Hz}"); vr = root(lambda v: modes("NA", .17, v, 900)[0] - 512, 300, 400); ck(vr, 348, r"512\times0.68 = \mathbf{348\ m\,s^{-1}}"); ck(vr * vT(273) / vT(293), 336, r"\mathbf{336\ m\,s^{-1}}")
says(all(abs(5 * math.sin(q + math.atan2(3, 4)) - 4 * math.sin(q) - 3 * math.cos(q)) < 1e-9 for q in (.2, 2.)), r"one wave of amplitude $5$ **to the right**"); says(all(abs(10 * math.cos(2 * pi * t) * math.cos(502 * pi * t) - 5 * math.cos(2 * pi * 252 * t) - 5 * math.cos(2 * pi * 250 * t)) < 1e-9 for t in (.01, .3)) and beats(252, 250) == 2, r"The two frequencies are $252$ and $250\ \text{Hz}$, so there are $2$ beats per second.")
# ---- going further
def power(mu, F, a, nu):      # work per second that the left part does on the right part: -F * slope * velocity, averaged over a period
    v = sqrt(F / mu); w = 2 * pi * nu; k = w / v; return integ(lambda t: F * a * k * math.cos(w * t) * a * w * math.cos(w * t), 0, 1 / nu, 4000) * nu
ck(power(.01, 100, 2e-3, 50), .20, r"\mathbf{0.20\ W}", .02); says(same(power(.02, 50, 1e-3, 30), .5 * .02 * (60 * pi) ** 2 * 1e-6 * sqrt(50 / .02), 1e-6), r"P = \tfrac12\mu\omega^2a^2v")
def joint(v1, v2):      # hump run through a joint in small steps: heights of the two new humps
    dx = .005; n = 601; h = lambda x: math.exp(-((x - .8) / .08) ** 2); y = [h(i * dx) for i in range(n)]; u = [v1 * 2 * (i * dx - .8) / .0064 * y[i] for i in range(n)]
    y, u = simulate([v1 if i < 300 else v2 for i in range(n - 1)], y, u, dx, .4 * dx / max(v1, v2), int(1.2 / v1 / (.4 * dx / max(v1, v2)))); return max(y[:300], key=abs), max(y[301:], key=abs)
ar, at = joint(1., .5); ck(6 * ar, -2.0, r"\mathbf{-2.0\ mm}", .02); ck(6 * at, 4.0, r"\mathbf{4.0\ mm}", .02); ck(1 - ar ** 2, 8 / 9, r"\boldsymbol{\tfrac89}", .01); ar, at = joint(.5, 1.); says(ar > .3 and at > 1.3, r"- **To a lighter string** ($v_2>v_1$): it comes back **upright**.")
ck(travel(lambda x: sqrt(g * x), 0, 2.) / sqrt(2 / g), 2, r"t = 2\sqrt{\frac Lg}", 3e-3)
va, vb = sqrt(90 / .004), sqrt(90 / .001); ck(va, 150, r"= 150\ \text{m s}^{-1}$ and"); ck(vb, 300, r"= 300\ \text{m s}^{-1}$."); A, B = modes("NN", .6, va, 800), modes("NN", .8, vb, 800); ck(A[0], 125, r"= 125\,p$"); ck(B[0], 187.5, r"= 187.5\,q$"); com = [(m, i + j + 2) for i, m in enumerate(A) for j, q in enumerate(B) if same(m, q, 1e-6)][0]; ck(com[0], 375, r"\mathbf{375\ Hz}"); says(com[1] == 5, r"with $\mathbf{5}$ loops")
two = lambda nu, d, v=340.: abs(1 + cmath.exp(2j * pi * nu * d / v)); s = [two(i, .4) for i in range(1, 1001)]; ck(1 + min(range(600), key=lambda i: s[i]), 425, r"\mathbf{425\ Hz}"); ck(1 + max(range(424, 1000), key=lambda i: s[i]), 850, r"\mathbf{850\ Hz}")
ve = root(lambda v: (lambda e: (.658 + e) - 3 * v / 4 / 390)(v / 4 / 390 - .213), 300, 400); e = ve / 4 / 390 - .213; ck(ve, 347, r"\mathbf{347\ m\,s^{-1}}"); ck(100 * e, .95, r"\mathbf{0.95\ cm}"); ck(100 * e / .6, 1.6, r"\mathbf{1.6\ cm}", .02); ck(4 * 390 * .213, 332, r"= 332\ \text{m s}^{-1}$"); ck(100 * (1 - 332.3 / ve), 4, r"$4\%$ too small", .1)
def slant():      # source on a line, listener beside it: times of arrival of two crests
    T = 1e-4 / 650; X, Y = 500., 500. * math.tan(pi / 3); arr = lambda t: t + math.hypot(X - 30 * t, Y) / 340; return 650 * T / (arr(T) - arr(0))
ck(slant(), 680, r"340}{340-15} = \mathbf{680\ Hz}", 1e-4); ff, fb = echo(500, 340, 0, 1.2, 100), echo(500, 340, 0, 1.2, -100); ck(ff, 503.54, r"= 503.54\ \text{Hz}$"); ck(fb, 496.48, r"= 496.48\ \text{Hz}$"); ck(ff - fb, 7.1, r"= \mathbf{7.1}$ **beats per second**")
ck(doppler(1, 1, 0, .1, 9, 0), 1.11, r"$\dfrac{1}{0.9} = 1.11$"); ck(doppler(1, 1, 0, 0, 9, -.1), 1.10, r"gives $1.10$ times"); ck(doppler(400, 340, 0, 0, 99, 0, 10), 400, r"**Frequency:** $\mathbf{400\ Hz}$", 1e-6); ck(doppler(400, 330, 0, 10, 99, 0), 412.5, r"= \mathbf{412.5\ Hz}", 1e-6)
ck(doppler(600, 340, 0, 20, -99, 0), 567, r"\mathbf{567\ Hz}"); ck(doppler(600, 340, 0, 20, 99, 0), 637.5, r"= 637.5\ \text{Hz}$", 1e-5); ck(637.5, 638, r"\mathbf{638\ Hz}", 1e-3)
def layer(p0, r, v, nu):      # greatest force on a layer of air one metre square and dx thick, from the pressure on its two sides, then a / w^2
    k = 2 * pi * nu / v; dx = 1e-5; return p0 * 2 * math.sin(k * dx / 2) / (r * dx) / (2 * pi * nu) ** 2
ck(layer(.03, 1.2, 343, 1000), 1.2e-8, r"\mathbf{1.2\times10^{-8}\ m}"); m3 = modes("NA", .8, 64, 110); [ck(m, s, rf"\mathbf{{{s}") for m, s in zip(m3, (20, 60, 100))]; says(len(m3) == 3, r"The three lowest are $\mathbf{20}$, $\mathbf{60}$ and $\mathbf{100\ Hz}$.")
cand = [(e, f) for e in ("AA", "NA") for f in range(10, 451, 5) if (lambda q: any(same(a, 450, 1e-4) and same(b, 750, 1e-4) for a, b in zip(q, q[1:])))(modes(e, 1., f * (2 if e == "AA" else 4), 800))]; says(cand == [("NA", 150)], r"**Closed at one end**, $\nu_1 = \mathbf{150\ Hz}$."); ck((amp2(5, 3, 0) / amp2(5, 3, 180)) ** 2, 16, r"= \mathbf{16}$", 1e-4)
# ---- exercises
ck(20 / sqrt(200 / (2.5 / 20)), .50, r"\mathbf{0.50\ s}"); t1 = root(lambda t: 4.9 * t * t - 300, 0, 20); ck(t1, 7.82, r"= 7.82\ \text{s}"); ck(300 / 340, .88, r"= 0.88\ \text{s}"); ck(t1 + 300 / 340, 8.7, r"\mathbf{8.7\ s}"); ck(root(lambda F: sqrt(F * 12 / 2.1) - 343, 1, 1e5), 2.06e4, r"\mathbf{2.06\times10^4\ N}")
ck(340e-6, 3.4e-4, r"\mathbf{3.4\times10^{-4}\ m}"); ck(1486e-6, 1.49e-3, r"\mathbf{1.49\times10^{-3}\ m}"); ck(1.7e3 / 4.2e6, 4.0e-4, r"\mathbf{4.0\times10^{-4}\ m}", .013)
y8 = lambda x, t: 3 * math.sin(36 * t + .018 * x + pi / 4); x0 = pi / 4 / .018; v8 = (follow(y8, 0, .001, x0, 10.) - x0) / .001; ck(v8, -2000, r"= 2000\ \text{cm s}^{-1} = \mathbf{20\ m\,s^{-1}}$"); says(v8 < 0, r"it goes **from right to left**"); z = zeros(lambda t: y8(0, t), 0, .5); ck(1 / (z[2] - z[0]), 5.7, r"\mathbf{5.7\ Hz}"); ck(z[2] - z[0], .17, r"= 0.17\ \text{s}$"); z = zeros(lambda x: y8(x, 0), 0, 800); ck((z[2] - z[0]) / 100, 3.5, r"\mathbf{3.5\ m}"); ck(.018 * 4, .072, r"$\dfrac\pi4+0.072$")
lam = 1 / .008; [ck(2 * pi * d / lam / pi, s, sn) for d, s, sn in ((400, 6.4, r"\boldsymbol{6.4\pi}"), (50, .8, r"\boldsymbol{0.8\pi}"), (lam / 2, 1, r"\boldsymbol\pi$ **rad**"), (.75 * lam, 1.5, r"\boldsymbol{\dfrac{3\pi}{2}}"))]
y11 = lambda x, t: .06 * math.sin(2 * pi / 3 * x) * math.cos(120 * pi * t); says(all(abs(y11(x, t) - .03 * math.sin(2 * pi / 3 * x - 120 * pi * t) - .03 * math.sin(2 * pi / 3 * x + 120 * pi * t)) < 1e-12 for x in (.2, 1.) for t in (.003, .1)), r"plus $0.03\sin\left(\dfrac{2\pi}{3}x+120\pi t\right)$, to the left"); z = zeros(lambda x: y11(x, 0), .1, 6.2); ck(z[2] - z[0], 3, r"\mathbf{3\ m}"); q = zeros(lambda t: y11(.5, t), 0, .05); ck(1 / (q[2] - q[0]), 60, r"\mathbf{60\ Hz}"); ck(3 * 60, 180, r"\mathbf{180\ m\,s^{-1}}"); ck(root(lambda F: modes("NN", 1.5, sqrt(F / .02), 100)[0] - 60, 300, 900), 648, r"\mathbf{648\ N}", 1e-4); ck(y11(.375, 0), .042, r"\mathbf{0.042\ m}")
v14 = root(lambda v: modes("NN", .035 / .04, v, 60)[0] - 45, 60, 100); ck(v14, 79, r"\mathbf{79\ m\,s^{-1}}"); ck(.04 * v14 ** 2, 248, r"\mathbf{248\ N}"); ck(340 * 4 * .255, 347, r"\mathbf{347\ m\,s^{-1}}"); ck(340 * 4 * .793 / 3, 359, r"v = 359\ \text{m s}^{-1}"); ck(340 * 2 * .538, 366, r"v = 366\ \text{m s}^{-1}"); ck(root(lambda T: vT(T) - 366, 250, 400) - 273, 60, r"about $60\ ^\circ\text{C}$", .05); ck(modes("AA", 1., 5060, 3000)[0], 2530, r"= 5060\ \text{m s}^{-1} = \mathbf{5.06\ km\,s^{-1}}$", 1e-6)
ck(modes("NA", .2, 340, 500)[0], 425, r"= 425\ \text{Hz}$"); ck(modes("AA", .2, 340, 900)[0], 850, r"= 850\ \text{Hz}$"); says([b for b in (318, 330) if any(beats(324 - d, b) == 3 for d in (1, 2, 3))] == [318], r"\mathbf{318\ Hz}")
# ---- tests
def tension(top):      # bob followed as a pendulum in small steps; pull of the wire at both ends of the swing
    q, w, t = top, 0., []; h = 1e-4
    for _ in range(12000): w += -g * math.sin(q) * h; q += w * h; t.append(g * math.cos(q) + w * w)
    return max(t), min(t)
hi, lo = tension(math.acos(.8))
son = lambda t: root(lambda s: 1488 * (s - t) - (D0 - 12 * s), t, t + 5)      # moment at which the sound sent at t meets the submarine
D0 = root(lambda D: 2 * root(lambda s: 1488 * s - (D - 12 * s), 0, 9) - 1.8, 10, 9000); back = lambda t: (lambda s: s + (D0 - 12 * s) / 1488)(son(t)); T4 = 1 / 60000
def heat():
    t = lambda T: 1.7 / (340 * sqrt(T / 300)); return root(lambda T: math.cos(pi * 1000 * (t(300) - t(T))), 300, 420)
def slack():      # Y, rho, S, L free: the answer may not depend on them
    out = []
    for Y, r, S, L in ((2e11, 7800., 1e-6, 1.), (1e11, 8900., 3e-7, .6)):
        vl = sqrt(Y / r); L = vl / 5000; F = root(lambda F: modes("NN", L, sqrt(F / r / S), 90)[0] - 50, F0 := .5 * S * r * (100 * L) ** 2, 2 * F0); out.append(root(lambda d: F - Y * S * 1.2e-5 * d, 0, 900))
    assert same(*out, 1e-6); return out[0]
def swr():
    env = lambda v2: (lambda r: (1 + abs(r), 1 - abs(r), r))((v2 - 1) / (v2 + 1)); v2 = root(lambda v: env(v)[0] / env(v)[1] - 4, .01, .99); return 1 / v2 ** 2
def mix(): cv = .5 * 1.5 + .5 * 2.5; return modes("NA", 1., vT(300, .5 * .004 + .5 * .032, (cv + 1) / cv), 5 * 1e4)[2] * 200 / modes("AA", 1., vT(300, .040, 5 / 3), 5e4)[0]
ys = lambda x: .04 * math.sin(5 * pi * x)
WANT = {(0, 0): 5 * .6, (0, 2): (follow(lambda x, t: 4 * math.sin(2 * x - 10 * t), 0, .01, pi / 4, 1.) - pi / 4) / .01, (0, 4): sqrt(64 / .010), (0, 5): (lambda z: z[2] - z[0])(zeros(lambda x: math.sin(pi * x / 15), 5, 70)), (0, 6): beats(260, 256), (0, 7): modes("NN", .5, 100, 150)[0],
        (1, 0): math.degrees(2 * pi / .4 * .1), (1, 1): peak(lambda t: .02 * (math.sin(-60 * (t + 1e-6)) - math.sin(-60 * (t - 1e-6))) / 2e-6, 0, .2), (1, 2): 100 * (modes("NN", 1, sqrt(144.), 9)[0] / modes("NN", 1, 10., 9)[0] - 1), (1, 3): root(lambda T: vT(T) - 1.1 * vT(300), 300, 500), (1, 4): 100 * root(lambda L: modes("NA", L, 340, 900)[0] - modes("AA", .6, 340, 900)[1], .1, .5), (1, 5): amp2(5, 5, 120), (1, 7): [b for b in (508, 516) if beats(512, b) == 4 and beats(512, b + 2) == 2][0], (1, 8): modes("AN", .625, 5000, 3000)[0],
        (2, 0): root(lambda v: .506 - .162 - v / 2 / 500, 200, 500), (2, 1): root(lambda r: modes("NA", .191 + .006 * r, 340, 600)[0] - 425, .1, 5), (2, 2): travel(lambda x: sqrt(g * x), 0, 2.45), (2, 3): doppler(640, 340, 0, 20, 500, -10), (2, 4): 200 * modes("NN", 1, sqrt(9 / 4) * 10, 9)[0] / modes("NN", 1, 10., 9)[0], (2, 6): 1e3 * ys(1 / 30), (2, 7): root(lambda nu: abs(1 - cmath.exp(2j * pi * nu * .85 / 340)) * (1 if nu < 400 else -1), 300, 500),
        (3, 0): sqrt(hi / lo), (3, 2): 6000 / (back(.1) - back(0)) - 60000, (3, 3): 1e3 * (back(.1) - back(0)), (3, 4): D0 - 12 * 1.8, (3, 5): heat(), (3, 6): slack(), (3, 7): swr(), (3, 8): mix()}
wr = lambda x, t: math.sin(x - t); up = {n: wr(x, .01) - wr(x, 0) for n, x in dict(P=0, Q=pi / 2, R=pi, S=3 * pi / 2).items()}
opn, cl = modes("AA", 1., 340, 1100), modes("NA", .5, 340, 1100); has = lambda f, l: any(same(f, m, 1e-6) for m in l)
sr = lambda x: math.sin(3 * pi / 2 * x / 1.2)
yy = lambda x, t: 3 * math.sin(pi * x) * math.cos(t) + 2 * math.sin(2 * pi * x) * math.cos(2 * t)
en = lambda a, n: integ(lambda x: .5 * (n * a * math.sin(n * pi * x)) ** 2, 0, 1, 2000)
FACTS = {(0, 3): follow(lambda x, t: math.sin(2 * x + 3 * t), 0, .01, pi / 4, 1.) < pi / 4, (0, 8): b1[1] < -.9, (0, 9): all(same(m, (2 * i + 1) * 170, 1e-6) for i, m in enumerate(cl)), (1, 6): vT(300, .0287, 1.398) > vT(300, .029), (1, 9): max(up, key=up.get) == "R" and up["P"] < 0 and abs(up["Q"]) < 1e-3 > abs(up["S"]),
         (2, 5): same(power(.01, 100, 4e-3, 100) / power(.01, 100, 2e-3, 50), 16, 1e-6), (2, 8): same(opn[0], cl[0], 1e-6) and not has(opn[1], cl) and has(opn[2], cl) and len(cl) < len(opn),
         (2, 9): [round(4 * x) for x in (2 * .5, .75, .5, .25)] == [4, 3, 2, 1] and same(modes("NN", 1, 1., 1.2)[1], 1, 1e-6) and same(modes("NA", .75, 1., 1.2)[1], 1, 1e-6) and same(modes("AA", .5, 1., 1.2)[0], 1, 1e-6) and same(modes("NA", .25, 1., 1.2)[0], 1, 1e-6),
         (3, 1): same(modes("NA", 1.2, 96, 100)[1], 60, 1e-6) and same(96 / 60, 1.6) and same(sr(.4), 1, 1e-9) and same(sr(1.2), -1, 1e-9) and not has(60, modes("NN", 1.2, 96, 100)),
         (3, 9): all(abs(yy(x, .3) - yy(x, .3 + 2 * pi)) < 1e-9 for x in (.2, .7)) and abs(yy(.2, .3) - yy(.2, .3 + pi)) > .1 and all(abs(yy(.5, t) - 3 * math.cos(t)) < 1e-9 for t in (.2, 2.)) and en(3, 1) < en(2, 2) and same(en(2, 2) / en(3, 1), 16 / 9, 1e-4)}
WORDS = {(0, 1)}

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
print(f"class 11 physics Ch 14: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
