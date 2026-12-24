"""Recompute every numerical answer in class 12 physics Ch 7 (notes and tests).   .venv/bin/python tools/verify/class12_physics_7.py

Every bold number in the notes is read off the page in order, with its unit, and compared with a value worked out here (list BOLD, same order).
A missing or an extra one is reported. The notes use reactances and arrows. Here each circuit is followed in small steps of time: steady() finds
the current that repeats itself after one period and takes means over the period; run() follows a circuit after a switch is moved."""
import json, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "7.alternating-current"
NOTES = open(os.path.join(ROOT, f"content/class12/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class12/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
bad, extra = [], 0
sqrt, pi, sin, cos, exp, ln = math.sqrt, math.pi, math.sin, math.cos, math.exp, math.log
r2 = sqrt(2)

def root(f, a, b, n=80):
    fa = f(a); assert fa * f(b) <= 0, "no sign change"
    for _ in range(n): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def mean(f, a=0., b=1., n=6000): h = (b - a) / n; return sum(f(a + (i + .5) * h) for i in range(n)) / n
def rms(f, a=0., b=1.): return sqrt(mean(lambda t: f(t) ** 2, a, b))
def rk(F, x, t, h):
    a = F(t, x); b = F(t + h / 2, [p + h / 2 * q for p, q in zip(x, a)]); c = F(t + h / 2, [p + h / 2 * q for p, q in zip(x, b)]); d = F(t + h, [p + h * q for p, q in zip(x, c)])
    return [p + h / 6 * (q + 2 * r + 2 * s + u) for p, q, r, s, u in zip(x, a, b, c, d)]
def march(F, x, T, n):
    out = [(0., x)]
    for k in range(n): x = rk(F, x, k * T / n, T / n); out.append(((k + 1) * T / n, x))
    return out
class S:
    """Series circuit on v = V*sqrt2*sin(2 pi f t): the current that repeats itself after one period, and means over that period."""
    def __init__(s, V, f, R=0., L=0., C=None, n=1200):
        T = 1 / f; w = 2 * pi * f; R0, L0 = R, L; v = lambda t: V * r2 * sin(w * t); slope = lambda t: (v(t + 1e-5 * T) - v(t - 1e-5 * T)) / (2e-5 * T)
        if L:
            R = max(R, 1e-6 * w * L); F = lambda t, x: [x[1], (v(t) - R * x[1] - (x[0] / C if C else 0)) / L]; G = lambda t, x: [x[1], (-R * x[1] - (x[0] / C if C else 0)) / L]
            # one period is a straight-line map x -> A x + b ; solve x = A x + b
            b = march(F, [0., 0.], T, n)[-1][1]; c1 = march(G, [1., 0.], T, n)[-1][1]; c2 = march(G, [0., 1.], T, n)[-1][1]
            if C: a11, a12, a21, a22 = 1 - c1[0], -c2[0], -c1[1], 1 - c2[1]; D = a11 * a22 - a12 * a21; x0 = [(b[0] * a22 - a12 * b[1]) / D, (a11 * b[1] - a21 * b[0]) / D]
            else: x0 = [0., b[1] / (1 - c2[1])]
            s.p = march(F, x0, T, n)[:-1]
        elif C and R:
            F = lambda t, x: [(v(t) - x[0] / C) / R]; b = march(F, [0.], T, n)[-1][1][0]; c = march(lambda t, x: [-x[0] / C / R], [1.], T, n)[-1][1][0]
            s.p = [(t, [q, (v(t) - q / C) / R]) for t, (q,) in march(F, [b / (1 - c)], T, n)[:-1]]
        elif C: s.p = [(k * T / n, [C * v(k * T / n), C * slope(k * T / n)]) for k in range(n)]
        else: s.p = [(k * T / n, [0., v(k * T / n) / R]) for k in range(n)]
        s.V, s.T, s.C, s.R = V, T, C, R0; m = lambda g: sum(g(t, *x) for t, x in s.p) / n
        s.I = sqrt(m(lambda t, q, i: i * i)); s.P = m(lambda t, q, i: v(t) * i); s.im = max(abs(x[1]) for _, x in s.p); s.Z = V / s.I; s.pf = s.P / V / s.I
        q0 = m(lambda t, q, i: q); s.VC = sqrt(m(lambda t, q, i: (q - q0) ** 2)) / C if C else 0; s.VL = L0 * sqrt(m(lambda t, q, i: F(t, [q, i])[1] ** 2)) if L0 else 0; s.VR = s.I * R0
        s.VLC = sqrt(m(lambda t, q, i: ((L0 * F(t, [q, i])[1] if L0 else 0) + ((q - q0) / C if C else 0)) ** 2)); a = m(lambda t, q, i: i * sin(w * t)); b = m(lambda t, q, i: i * cos(w * t)); s.phi = math.degrees(math.atan2(b, a)); s.lag = -s.phi / 360 * T
def run(F, x, stop, dt):
    """Follow a circuit from x until stop(t, x) and return (t, x), with a straight line inside the last step."""
    t = 0.; g0 = stop(t, x)
    while True:
        y = rk(F, x, t, dt); g = stop(t + dt, y)
        if g0 * g <= 0 and t > 0: k = g0 / (g0 - g); return t + k * dt, [p + k * (q - p) for p, q in zip(x, y)]
        x, t, g0 = y, t + dt, g
def lr(E, R, L, i0=0., i1=None, t1=None):
    F = lambda t, x: [(E - R * x[0]) / L]; dt = L / R / 500
    if i1 is not None: return run(F, [i0], lambda t, x: x[0] - i1, dt)[0]
    return march(F, [i0], t1, 2000)[-1][1][0]
def rc(E, R, C, v0, v1): return run(lambda t, x: [(E - x[0]) / R / C], [v0], lambda t, x: x[0] - v1, R * C / 500)[0]
def lc(L, C, v0, stop, i0=0., R=0.): return run(lambda t, x: [-x[1] / C, (x[0] - R * x[1]) / L], [v0, i0], stop, sqrt(L * C) / 800)      # x = voltage of C, current out of it
def lcmax(L, C, v0, i0):                                     # highest voltage afterwards
    return max(abs(x[0]) for _, x in march(lambda t, x: [-x[1] / C, x[0] / L], [v0, i0], 7 * sqrt(L * C), 9000))
def best(g, a, b):                                           # place of the maximum
    for _ in range(60):
        c, d = a + (b - a) / 3, b - (b - a) / 3
        if g(c) < g(d): a = c
        else: b = d
    return (a + b) / 2

# ---------------------------------------------------------------- worked out once, used below
ex7 = S(220, 50, 200, 0, 15e-6); ex8 = S(283 / r2, 50, 3, 25.48e-3, 796e-6); f0 = best(lambda f: S(200, f, 3, 25.48e-3, 796e-6, 300).I, 20, 60); res8 = S(200, f0, 3, 25.48e-3, 796e-6)
tq, xq = lc(.05, 20e-6, 100., lambda t, x: x[0]); coil19 = S(200, 50, 1., .010)
Lx = root(lambda L: S(12, 50, 6., L, n=300).I - 1.2, .001, .1, 25); wat = S(1, 50, .8, .6 / 100 / pi)
box = lambda f, L=0.: S(12, f, 30, L, Cbox); Cbox = root(lambda C: S(12, 100, 30, 0, C, 400).I - .24, 1e-5, 1e-4, 25)
part = lambda th: mean(lambda x: sin(x) ** 2 if x > pi * th / 180 else 0, 0, pi) / mean(lambda x: sin(x) ** 2, 0, pi)
C16 = root(lambda C: S(220, 50, 22, 0, C, 400).I - 5, 2e-5, 3e-4, 25); s16 = S(220, 50, 22, 0, C16)
def give(L, C1=20e-6, C2=20e-6, V=100.):                     # C1 -> coil, diode -> C2: time, end voltages, largest current
    F = lambda t, x: [-x[2] / C1, x[2] / C2, (x[0] - x[1]) / L]; dt = sqrt(L * C1) / 800; x, t, im = [V, 0., 0.], 0., 0.
    while True:
        y = rk(F, x, t, dt)
        if y[2] < 0 and t > 0: return t, x[0], x[1], im
        x, t, im = y, t + dt, max(im, y[2])
L18 = root(lambda L: give(L)[0] - 1e-3, 1e-3, 1e-1, 22); g18 = give(L18)
Rline = 1.7e-8 * 2e4 / (pi * .005 ** 2)
damp = march(lambda t, x: [-x[1] / 1e-6, (x[0] - 5 * x[1]) / .010], [1., 0.], 4e-3, 40000); peaks = [(t, x[0]) for (_, a), (t, x), (_, b) in zip(damp, damp[1:], damp[2:]) if x[0] > a[0] and x[0] >= b[0]]
def tpeak(): (t1, a), (t2, b) = peaks[1], peaks[4]; k = ln(a / b) / (t2 - t1); return ln(2) / k, (t2 - t1) / 3
half, per = tpeak(); par = [120 / S(120, 50, 40).Z, S(120, 50, 0, 20 / 100 / pi).I, S(120, 50, 0, 0, 1 / 6000 / pi).I]
def together(ps, V=120., f=50):                              # branches in parallel: add the currents moment by moment, then take the mean square
    cs = [S(V, f, **p).p for p in ps]; n = len(cs[0]); i = [sum(c[k][1][1] for c in cs) for k in range(n)]; I = sqrt(sum(x * x for x in i) / n); P = sum(V * r2 * sin(2 * pi * k / n) * i[k] for k in range(n)) / n; return I, P / V / I, P
pl = together([dict(R=40), dict(L=20 / 100 / pi), dict(C=1 / 6000 / pi)]); amp = lambda n: (40 / (800 + n * n * 8)) ** 2 * n * n * 8
nbest = best(amp, 1, 40)
def evenstart(k):                                            # phase of the voltage at which an RL circuit with wL = k R has no extra current
    F = lambda th: (lambda t, x: [(sin(t + th) - x[0]) / k]); g = lambda th: march(F(th), [0.], 2 * pi, 800)[-1][1][0]; return root(g, .1, pi - .1, 40)
r10 = S(220, 50, 100); e8 = best(lambda w: S(230, w / 2 / pi, 40, 5., 80e-6, 300).I, 30, 80); x8 = S(230, e8 / 2 / pi, 40, 5., 80e-6); osc = lc(27e-3, 30e-6, 1., lambda t, x: x[0])[0]
def curve36(Q=2.5):                                          # half power on both sides of the peak of the drawn curve, each circuit followed in time
    c = lambda w: S(1, w / 2 / pi, 1., Q, 1 / Q, 500).I; a, b = root(lambda w: c(w) - 1 / r2, .5, 1, 25), root(lambda w: c(w) - 1 / r2, 1, 2, 25); assert abs(a * b - 1) < 5e-3; return b - a, 1 / (b - a)
q45 = 1e-6 * lcmax(.010, 1e-6, 6., .080)
tc = 2 * lc(.05, 20e-6, 100., lambda t, x: x[0])[0] / pi

BOLD = [50, 311 * sin(2 * pi * 50 * .0025), 311 * sin(2 * pi * 50 * .015), 100,                      # Example 1
    root(lambda R: S(220, 50, R, n=200).P - 100, 300, 700, 25), 311.1, 100 / 220, S(220, 50, 484).im, max(2 * 220 * 100 / 220 * sin(x / 100) ** 2 for x in range(315)),   # Example 2
    5 * r2 * sin(100 * pi / 300), 220 / S(220, 50, 0, .025).I, S(220, 50, 0, .025).I, S(220, 50, 0, 0, 15e-6).Z, S(220, 50, 0, 0, 15e-6).I, S(220, 50, 0, 0, 15e-6).im,
    S(1, 100, 0, 1 / 100 / pi).I, S(1, 100, 0, 0, 1 / 100 / pi).I, .5 * .20 * .5 ** 2,
    ex7.I, ex7.VR, ex7.VC, ex8.Z, ex8.phi, ex8.I, ex8.VL,                                              # Examples 7, 8
    1 / tc, tq, xq[1], .5 * .05 * xq[1] ** 2, f0, res8.Z, res8.I, res8.P, res8.VL,                    # Examples 9, 10
    S(6, 50, 2, 1 / 100 / pi).P, coil19.Z, coil19.lag, 12 / 2., Lx,
    root(lambda C: lc(2e-4, C, 1., lambda t, x: x[0])[0] * 4 - 1 / 6e5, 1e-11, 1e-9, 30), root(lambda C: lc(2e-4, C, 1., lambda t, x: x[0])[0] * 4 - 1 / 18e5, 1e-11, 1e-9, 30),
    ex8.pf, ex8.P, 1100 / 220 / .5, sqrt(10 ** 2 - 5 ** 2), root(lambda C: S(220, 50, 0, 0, C, 300).I - sqrt(75), 1e-5, 1e-3, 25), together([dict(R=11., L=11 * sqrt(3) / 100 / pi), dict(C=sqrt(75) / 220 / 100 / pi)], 220.)[0] ** 2, S(220, 50, 11, 11 * sqrt(3) / 100 / pi).I ** 2,
    root(lambda k: S(sqrt(5e4), 50, .8 * k, .6 * k / 100 / pi, n=300).P - 2000, 5, 60, 25), .8 * 20, -.6 * 20, S(sqrt(5e4), 50, 16, 12 / 100 / pi).im, sqrt(1 - wat.pf ** 2), wat.pf ** 2,
    12 / (230 / 2300), 36 / 12, 36 / 230, 12 / 24 * r2, 60 / 220, (1e6 / 11e3) ** 2 * Rline / 1e6 * 100, .9 * 460 / 23, .1 * 460 * 60,
    1.73 / .24 ** 2, Cbox, box(200).I, box(200).P, best(lambda L: S(12, 100, 30, L, Cbox, 300).I, .03, .1), box(100, 40 / 200 / pi).I,       # Example 14
    part(60), part(90), part(120), 230 * sqrt(part(60)), (220 - 110) / 5, 220 * 5, C16, s16.P, 550, 550 / 220,
    lr(12, 50, .5, 0, .16), lr(0, 200, .5, .24, .08), .24 * 150, best(lambda c: -abs(give(1e-2, 20e-6, c * 1e-6)[1]), 5, 60) * 1e-6, L18, g18[3], 2 * .5 * 20e-6 * 50 ** 2,       # Examples 17, 18
    sqrt(3.5 / 30e-6) / 15, *curve36(), sqrt((1 + 4) / 2), (1 - 2) / 2,
    root(lambda t: lr(12, 4, .2, 0, None, t) - 3 * (1 - exp(-1)), .01, .2, 30), lr(12, 4, .2, 0, None, .05), lr(12, 4, .2, 0, 1.5), .5 * .2 * lr(12, 4, .2, 0, None, 1.) ** 2,
    12 / 12, 12 / (4 + 1 / (1 / 8 + 1 / 8)), 12 / 8 / 2 * 8, root(lambda R: rc(0, R, 2e-6, 90, 60) - 300, 1e8, 1e9, 30), root(lambda T: rc(0, 1., T, 90, 60) - 300, 100, 2000, 30) * rc(0, 1., 1., 60, 30),
    rms(lambda t: max(325 * sin(2 * pi * t), 0)), mean(lambda t: max(325 * sin(2 * pi * t), 0) ** 2 / 100), mean(lambda t: max(325 * sin(2 * pi * t), 0)), rms(lambda t: 6 + 8 * r2 * sin(2 * pi * t)),
    q45, max(abs(x[1]) for _, x in march(lambda t, x: [-x[1] / 1e-6, x[0] / .01], [6., .08], 7e-4, 6000)), q45 ** 2 / 2e-6, half, half / per, S(.5, 1e4 / 2 / pi, 5, .01, 1e-6).VC,
    par[0], par[1], par[2], pl[0], pl[1], pl[2], amp(nbest), amp(1), evenstart(1) / (2 * pi) * .02,
    r10.I, r10.P, 300 * rms(lambda t: sin(2 * pi * t)), 10 / rms(lambda t: sin(2 * pi * t)), S(220, 50, 0, .044).I, S(110, 60, 0, 0, 60e-6).I, pi / 2 / osc, S(200, 1 / sqrt(1.5 * 35e-6) / 2 / pi, 20, 1.5, 35e-6).P,
    e8, e8 / 2 / pi, x8.Z, x8.im, x8.VR, x8.VL]

# ---------------------------------------------------------------- read the bold numbers off the page
UN = {"k": 1e3, "M": 1e6, "m": 1e-3, "µ": 1e-6, "p": 1e-12}
tok = re.compile(r"\\mathbf\{(-?\d+(?:\\,\d+)*(?:\.\d+)?)(\\times10\^(?:\{(-?\d+)\}|(\d)))?(\\ [^{}]*)?(\^\\circ)?\}(?:\\ (\\boldsymbol\\mu ?)?(?:\\mathbf\{([^}]*)\}|\\boldsymbol\\Omega))?")
page = []
for m in tok.finditer(NOTES):
    v = m[1].replace("\\,", ""); u = (m[7] or "") if not m[6] else "µ" + (m[8] or ""); u = "µ" + m[8] if m[7] else (m[8] or "")
    k = UN.get(u[0], 1) if len(u) > 1 and u not in ("min", "rad/s") else 1; places = len(v.partition(".")[2]); e = 10 ** int(m[3] or m[4] or 0)
    page.append((float(v) * k * e, (.51 * 10 ** -places if places or abs(float(v)) < 100 or float(v) % 10 else .02 * abs(float(v))) * k * e, NOTES[m.start() - 40:m.end()].replace("\n", " ")))
if len(page) != len(BOLD): bad.append(f"{len(page)} bold numbers on the page, {len(BOLD)} worked out here")
for (v, tol, s), w in zip(page, BOLD):
    if abs(v - w) > tol + 1e-3 * abs(v): bad.append(f"worked out {w}, notes say {v}: …{s}")

# ---------------------------------------------------------------- formulas and statements
def says(cond, snippet):
    global extra; extra += 1
    if not cond: bad.append(f"false: {snippet!r}")
    if snippet not in NOTES: bad.append(f"not in the notes: {snippet!r}")
near = lambda a, b, t=2e-3: abs(a - b) <= t * max(abs(b), 1e-12)
says(near(mean(lambda t: 1. if abs(sin(2 * pi * t)) > .5 else 0), 2 / 3), r"\mathbf{\tfrac23}")
p3 = [3 * sin(x / 100) + 4 * sin(x / 100 + pi / 2) - 5 * sin(x / 100 + math.radians(53.13)) for x in range(629)]; says(max(map(abs, p3)) < 1e-3, r"\mathbf{5.0\sin(\boldsymbol\omega t+53^\circ)}")
says(near(.2 * .5 * (sin(400 * 1e-6) - sin(0)) / 1e-6, 40), r"\boldsymbol{\cos(400t)}")
says(S(1, 50, 1, 0, 1e-3).phi > 0 > S(1, 50, 1, 1e-2).phi and near(S(1, 50, 0, 0, 1e-3).phi, 90, .01) and near(S(1, 50, 0, 1e-2).phi, -90, .01), r"the angle by which the **current is ahead of the voltage**")
x = S(10, 50, 7, 30e-3, 150e-6); says(near(math.tan(math.radians(x.phi)), (1 / (100 * pi * 150e-6) - 100 * pi * 30e-3) / 7, .01), r"\tan\varphi = \frac{X_C-X_L}R")
def z38(R=30., L=.05, C=5e-5): a, b = S(100, 50, R).p, S(100, 50, 0, L, C).p; n = len(a); return 100 / sqrt(sum((p[1][1] + q[1][1]) ** 2 for p, q in zip(a, b)) / n)
says(near(z38(), 1 / sqrt(1 / 30 ** 2 + 1 / (1 / (100 * pi * 5e-5) - 100 * pi * .05) ** 2), 5e-3), r"\boldsymbol{\sqrt{\dfrac1{R^2}+\dfrac1{(X_C-X_L)^2}}}")
def bandw(R=8., L=.02, C=2e-5): w0 = 1 / sqrt(L * C); I0 = S(1, w0 / 2 / pi, R, L, C, 500).I; g = lambda w: S(1, w / 2 / pi, R, L, C, 500).I - I0 / r2; a, b = root(g, w0 / 3, w0, 22), root(g, w0, 3 * w0, 22); return b - a, a * b
bw = bandw(); says(near(bw[0], 8 / .02, 5e-3) and near(bw[1], 1 / (.02 * 2e-5), 5e-3), r"\Delta\omega = \omega_2-\omega_1 = \frac RL")
says([round(sqrt(L / C) / R, 1) for R, L, C in ((20, 1.5, 35e-6), (25, 2.5, 45e-6), (15, 3.5, 30e-6), (25, 1.5, 45e-6))] == [10.4, 9.4, 22.8, 7.3], r"about $10$, $9.4$, $\mathbf{23}$ and $7.3$")
says(near(rms(lambda t: 4 * abs(t - .5) - 1), 1 / sqrt(3)) and near(mean(lambda t: abs(sin(2 * pi * t))), 2 / pi), r"\dfrac{i_m}{\sqrt3}")
bh = march(lambda t, y: [(1 - y[0]), (1 - y[0]) ** 2, 1 - y[0]], [0., 0., 0.], 20., 4000)[-1][1]; says(near(bh[1], .5) and near(bh[2], 1), r"\tfrac12C\varepsilon^2")
says(near(1 - exp(-3), .95, 3e-3) and exp(-5) < .01, r"after $3\tau$ it has $95\ \%$, after $5\tau$ more than $99\ \%$")
def swc(k=2., th=.3): s = march(lambda t, y: [(sin(t + th) * sqrt(1 + k * k) - y[0]) / k], [0.], 6., 4000); a = math.atan(k); return max(abs(y[0] - sin(t + th - a) + sin(th - a) * exp(-t / k)) for t, y in s)
says(swc() < 1e-6, r"\sin(\theta-\alpha)\,e^{-Rt/L}")
says(max(best(lambda th: abs(march(lambda t, y: [(sin(t + th) - y[0])], [0.], 2 * pi, 500)[-1][1][0]), 1.6, 3.) for _ in "1") > 0 and near(math.degrees(best(lambda th: abs(march(lambda t, y: [(sin(t + th) - y[0])], [0.], 2 * pi, 500)[-1][1][0]), 1.2, 3.3)), 135, .01), r"at $135^\circ$ or $-45^\circ$")
says(near(nbest, 10, .01), r"\mathbf{10:1}"); says(near(s16.VC, 190.5) and near(s16.pf, .5), r"\ \text{V}$, not"); says(abs(g18[1]) < 1 and near(g18[2], 100, .01), r"hand over **all** its energy")
says(near((1e6 / 220) ** 2 * Rline / 1e6, 90, .03) and near(220 / Rline, 51, .01), r"about $90$ times the power that is sent"); says(near(x8.VC, 1437.5, 5e-3) and x8.VLC < 3, r"V_{LC} = I(X_L-X_C) = \mathbf0")
gX = lambda X: 1 / ((5 + 5) ** 2 + (3 + X) ** 2); says(near(best(gX, -20, 20), -3), r"\mathbf{-X_g}")
def f40():                                                   # source and R taken away at t0: the coil's current and the charge don't jump
    s = S(10, 50, 5, .02, 3e-4); t, (q, i) = s.p[333]; Z, a = s.Z, math.radians(s.phi); w = 100 * pi; q0 = sum(x[0] for _, x in s.p) / len(s.p); return near(i, 10 * r2 / Z * sin(w * t + a), .01) and near(q - q0, -10 * r2 / w / Z * cos(w * t + a), .01)
says(f40(), r"q = -\dfrac{v_m}{\omega Z}\cos(\omega t+\varphi)")

# ---------------------------------------------------------------- tests
def dyn(): x = root(lambda x: 4 * (1 + x) / (1 + 4 * x) - (4 / 3) ** 2, .01, 5); k = .30 * sqrt(1 + x); return k * 1e4 / sqrt(1 + x * 1e8)
I0 = lr(12, 3, 6e-3, 0, None, 4e-3); I1 = lr(12, 3, 6e-3, 0, None, 2e-3)
def qdamp(): R = root(lambda R: march(lambda t, x: [-x[1], x[0] - R * x[1]], [1., 0.], 40 * pi, 8000)[-1][1][0] - .5, .001, .1, 30); return S(2., 1 / 2 / pi, R, 1., 1., 1500).VC
def res5(): X = lambda C: 1 / C; XL = root(lambda x: abs(X(80) - x) - abs(X(120) - x), X(120), X(80)); return best(lambda C: -abs(X(C) - XL), 50, 200)
def pwr(): Q = root(lambda Q: S(1, 2 / 2 / pi, 1., Q, 1 / Q, 400).P - .1 * S(1, 1 / 2 / pi, 1., Q, 1 / Q, 400).P, .5, 9, 25); return S(1, 1 / 2 / pi, 1., Q, 1 / Q).VC
mot = dict(R=.8, L=.6 / 100 / pi)                            # motor with 1 A at 1 V: the right capacitor takes 0.6 A
two = [S(100, f, 30, 20 / 1e3, 1 / 6e4) for f in (1e3 / 2 / pi, 3e3 / 2 / pi)]
WANT = {(0, 0): 50 / 2 * rms(lambda t: sin(2 * pi * t)), (0, 2): 240 * mean(lambda t: sin(2 * pi * t) ** 2), (0, 3): 1e6 * S(1, 400, 0, 1e-3).lag, (0, 4): S(115, 60, 0, 0, .5 / 230 / 100 / pi).I, (0, 6): (lambda x: S(26, 50, 24, (x + 30) / 100 / pi, 1 / 3000 / pi).VLC)(root(lambda x: S(26, 50, 24, (x + 30) / 100 / pi, 1 / 3000 / pi, 300).VR - 24, 1, 30, 22)), (0, 7): 230 / 920, (0, 8): 69 / 92,
        (1, 0): rms(lambda t: max(230 * r2 * sin(2 * pi * t), 0)), (1, 1): root(lambda f: S(1, f, 8, 0, 4e-6, 400).VC - S(1, f, 8, 0, 4e-6, 400).VR, 1e3, 2e4, 22) / 1e3, (1, 3): S(5, 1 / 2 / pi, 2., 8., 1 / 8.).VC, (1, 5): 100 * (1 - (.6 / .96) ** 2), (1, 7): root(lambda k: 8 / k / k - .5, 1, 9), (1, 8): 1e3 * S(1, 100, 1, 1 / 100 / pi).lag,
        (2, 0): together([mot, dict(C=1.2 / 100 / pi)], 1.)[1], (2, 1): (lambda s: .5 * .5 * s.im ** 2 / (s.P / 50))(S(1, 50, 10, .5, 1 / (.5 * (100 * pi) ** 2))), (2, 3): sqrt((12 ** 2 * 2 + 4 ** 2 * 6) / 8), (2, 4): res5(), (2, 5): pwr(), (2, 6): 12 / (2 * pi) * lc(1., 1., 1., lambda t, x: x[1] ** 2 - .75)[0],
        (2, 7): (20 * 20 / 5 + 10 * 10 / 10) / 200, (2, 8): S(1, 50, 1, 1 / 100 / pi * sqrt(root(lambda x: 125 ** 2 / (1 + x) - 50 ** 2, 0, 99))).pf, (2, 9): sqrt(64 + S(5, 1 / 2 / pi, 300, 0, 1 / 400).VC ** 2),
        (3, 0): 100 * (1 - (I1 / I0) ** 2), (3, 1): lcmax(6e-3, .24e-6, 0., I0), (3, 2): 80 * lcmax(6e-3, .24e-6 + 6400 * 50e-12, 0., I0) / 1e3, (3, 5): qdamp(), (3, 7): 100 * 4 * 2 ** 2 / (5 * 2 ** 2 + 5 ** 2 * .2), (3, 8): dyn()}
t5, x5 = lc(1., 1., 80., lambda t, x: x[0] - 40); WANT[3, 4] = lcmax(1., 2., x5[0] / 2, x5[1])
def batt(kind):                                              # battery current at the start, at the end and the time constant, by following the circuit (E = R = L = C = 1)
    y = lambda x: {"P": (1 + x) / 2, "Q": 1 - x, "S": 1 + x, "T": 2 - x}[kind]      # P, S: coil current x ; Q, T: capacitor voltage x ; from the junction rule
    F = {"P": lambda t, x: [(1 - x[0]) / 2], "Q": lambda t, x: [(1 - x[0]) - x[0]], "S": lambda t, x: [1 - x[0]], "T": lambda t, x: [1 - x[0]]}[kind]
    s = march(F, [0.], 30., 6000); a, b = y(0.), y(s[-1][1][0]); return round(b / a, 3), round(next(t for t, x in s if abs(y(x[0]) - b) < abs(a - b) / math.e), 1)
lamp1, lamp2 = S(100, 50, 12, 16 / 100 / pi), S(100, 50, 12, 0, 1 / 1600 / pi); both = together([dict(R=12, L=16 / 100 / pi), dict(R=12, C=1 / 1600 / pi)], 100.)
extra0 = lambda th: abs(sin(th - math.atan(sqrt(3)))); below = lambda f, L, C: abs(2 * pi * f * L - 1 / (2 * pi * f * C)); b0 = below(45, .1, 1 / (.1 * (100 * pi) ** 2)); C0 = 1 / (.1 * (100 * pi) ** 2)
FACTS = {(1, 2): below(46, .1, C0) < b0 and below(45, .103, C0) < b0 and below(45, .1, 1.03 * C0) < b0 < below(45, .1, C0 / 1.03),
         (1, 4): near(max(x[1] for _, x in march(lambda t, x: [-x[1], x[0] / 4], [1., 0.], 7, 4000)), .5) and near(lc(4., 1., 1., lambda t, x: x[0])[0], pi), (1, 9): near(together([dict(R=1.), dict(C=.75 / 100 / pi)], 4.)[0], 5, .01) and near(together([dict(R=1.), dict(C=.75 / 100 / pi), dict(L=2 / 3 / 100 / pi)], 4.)[0], 5, .01),
         (2, 2): near(lamp1.I, 5, .01) and near(lamp2.I, 5, .01) and near(both[0], 6, .01) and near(both[1], 1, .01) and near(lamp1.VR, 60, .01),
         (3, 3): near(math.degrees(evenstart(sqrt(3))), 60) and near(extra0(0), .87, .01) and near(sqrt(3) / 2 / pi, .28, .02) and near(extra0(pi / 2), .5),
         (3, 6): [batt(k) for k in "PQST"] == [(2.0, 2.0), (.5, .5), (2.0, 1.0), (.5, 1.0)],
         (3, 9): near(sqrt(sum(s.I ** 2 for s in two)), 2.83, .01) and near(sum(s.P for s in two), 240, .01) and near(sqrt(sum(s.VL ** 2 for s in two)), 126, .01) and near(sqrt(sum(s.VC ** 2 for s in two)), 126, .01) and near(sqrt(sum(s.VLC ** 2 for s in two)), 113, .01)}
WORDS = {(0, 1), (0, 5), (0, 9), (1, 6)}
nums = 0
for i, lev in enumerate(TESTS):
    for j, q in enumerate(lev["q"]):
        if "n" in q:
            nums += 1; tol = max(q.get("tol", 0) / 2, 4e-3 * abs(q["n"]))
            if (i, j) not in WANT: bad.append(f"test {i+1}.{j+1} not recomputed")
            elif abs(WANT[i, j] - q["n"]) > tol: bad.append(f"test {i+1}.{j+1}: worked out {WANT[i, j]}, key {q['n']}")
        elif (i, j) in FACTS:
            if not FACTS[i, j]: bad.append(f"test {i+1}.{j+1}: the fact behind the answer fails")
        elif (i, j) not in WORDS: bad.append(f"test {i+1}.{j+1} not covered")
print(f"class 12 physics Ch 7: {len(page)} bold numbers and {extra} statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
