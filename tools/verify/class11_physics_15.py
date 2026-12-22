"""Recompute every numerical answer in class 11 physics Ch 15 (notes and tests).   .venv/bin/python tools/verify/class11_physics_15.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here the lines of both scales are placed and the slide is moved until the named line fits, periods and falling balls are
followed in small time steps, temperatures come from the heat balance, and errors from trying all corners of the error box."""
import itertools, json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "15.experimental-skills-1"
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
def vern(main, line, n, spans, s=1.):
    """Zero of the vernier just past the main line `main`; n vernier divisions span `spans` main divisions of length s. The slide is moved
    until `line` fits a main line; the place must be the only one within one main division."""
    d = spans * s / n; hits = [k * s - line * d for k in range(-400, 800) if main - 1e-9 <= k * s - line * d < main + s - 1e-9]; assert len(hits) == 1, hits; return hits[0]
def screw(seen, mark, pitch, N): turns = [k * pitch + mark * pitch / N for k in range(200)]; return [t for t in turns if seen - 1e-9 <= t < seen + pitch - 1e-9][0]
def zero(mark, pitch, N): return min((k * pitch + mark * pitch / N for k in (-1, 0)), key=abs)
def worst(f, *xs):
    """Largest relative deviation of f when each (value, error) goes to its ends."""
    mid = f(*[x for x, _ in xs]); return max(abs(f(*c) / mid - 1) for c in itertools.product(*[(x - e, x + e) for x, e in xs]))
def swing(L, q0=.01, G=g):      # period from the pendulum itself, followed to the lowest point
    q, w, t = q0, 0., 0.; h = 2e-4
    while True:
        a = -G / L * math.sin(q); qm, wm = q + w * h / 2, w + a * h / 2; Q, W = q + wm * h, w - G / L * math.sin(qm) * h
        if Q <= 0: return 4 * (t + h * q / (q - Q))
        q, w, t = Q, W, t + h
def g_from(L, T): return root(lambda G: swing(L, G=G) - T, 8, 12)
def stretch(M, L, d, Y): A = pi * d * d / 4; return root(lambda x: Y * A * x / L - M * g, 0, .1)
def Yof(M, L, d, x): return root(lambda Y: stretch(M, L, d, Y) - x, 1e10, 1e12)
def vt(a, r, s, eta):      # ball let go from rest, followed until it is steady
    m = 4 / 3 * pi * a ** 3; tau = 2 * a * a * r / 9 / eta; v = 0.; h = tau / 200
    for _ in range(4000): v += ((r - s) * m * g - 6 * pi * eta * a * v) / (r * m) * h
    return v
def eta_of(a, r, s, v): return root(lambda e: vt(a, r, s, e) - v, .01, 50)
def rise(S, a, r=1000.): return root(lambda h: 2 * pi * a * S - pi * a * a * h * r * g, 0, 5)
def S_of(a, h): return root(lambda S: rise(S, a) - h, 1e-4, .5)
cw = 4186
def c_solid(ms, T2, cap, T1, T): return root(lambda c: ms * c * (T2 - T) - cap * (T - T1), 1, 9000)
def c_liquid(Cs, T2, ml, cc, T1, T): return root(lambda c: Cs * (T2 - T) - (ml * c + cc) * (T - T1), 1, 9000)
def tube(nu, L1, L2):      # speed and end correction for which both lengths are resonances (cm)
    f = lambda v: (L2 + (v * 100 / 4 / nu - L1)) - 3 * v * 100 / 4 / nu; v = root(f, 200, 500); return v, v * 100 / 4 / nu - L1
# ---- 15.1 to 15.3
ck(vern(0, 1, 10, 9), .1, r"$0.1\ \text{mm}$ shorter than a main division"); r1 = vern(34, 7, 10, 9); ck(r1, 34.7, r"Reading: $34.7\ \text{mm}$"); ck(r1 + 7 * .9, 41, r"is the one at $41\ \text{mm}$", 1e-9); ck(r1 - .3, 34.4, r"\mathbf{34.4\ mm}")
ck(vern(0, 3, 10, 9), .3, r"$+3\times0.1 = +0.3\ \text{mm}$"); ck(vern(-1, 6, 10, 9), -.4, r"$-(10-6)\times0.1 = -0.4\ \text{mm}$"); says(same(vern(-1, 6, 10, 9), -.4, 1e-9), r"So $-1+0.6 = -0.4\ \text{mm}$")
V = lambda d, h: pi / 4 * d * d * h; ck(V(5.26, 8.14), 176.9, r"= 176.9\ \text{cm}^3$"); ck(worst(V, (5.26, .01), (8.14, .01)) * V(5.26, 8.14), .9, r"\mathbf{176.9\pm0.9\ cm^3}", .02)
ck(.5 / 50, .01, r"= \frac{0.5\ \text{mm}}{50} = 0.01\ \text{mm}"); s1 = screw(2.5, 28, .5, 50); ck(s1, 2.78, r"reading $2.78\ \text{mm}$"); ck(zero(3, .5, 50), .03, r"$+3\times0.01 = +0.03\ \text{mm}$"); z = zero(46, .5, 50); ck(z, -.04, r"$(46-50)\times0.01 = -0.04\ \text{mm}$"); ck(s1 - z, 2.82, r"\mathbf{2.82\ mm}")
ck(vern(0, 1, 20, 19), .05, r"= \mathbf{0.05\ mm}$. **Check:**"); ck(vern(12, 13, 20, 19), 12.65, r"\mathbf{12.65\ mm}"); ck(26.3 - vern(-1, 8, 10, 9), 26.5, r"\mathbf{26.5\ mm}"); ck((3.58 - 3.12) / 2, .23, r"\mathbf{0.23\pm0.01\ cm}"); ck(100 * worst(lambda a, b: a - b, (3.58, .01), (3.12, .01)), 4, r"about $4\%$", .1); ck(screw(4, 37, 1, 100), 4.37, r"\mathbf{4.37\ mm}"); ck(2 / 4 / 100, .005, r"\mathbf{0.005\ mm}"); ck(3.42 - zero(5, 1, 100), 3.37, r"\mathbf{3.37\ mm}"); ck((2.06 + .02) / 20, .104, r"\mathbf{0.104\ mm}"); ck(.01 / 20, .0005, r"= 0.0005\ \text{mm}")
# ---- 15.4 to 15.6
def level(m1, x1, x, edge, M=0., G=0.): return root(lambda m: m1 * (x1 - edge) + m * (x - edge) + M * (G - edge), 0, 1e5)      # all moments about the edge
ck(level(100, 20.2, 74.2, 50.2, 90, 50.2), 125, r"= 125\ \text{g}$."); ck(125 * worst(lambda a, b: a / b, (30, .1), (24, .1)), .9, r"$\Delta m = 0.9\ \text{g}$", .05); ck(level(50, 10, 69.4, 49.6), 100, r"\mathbf{100\ g}", 1e-6); ck(root(lambda M: 50 * (15 - 40) + M * (50 - 40), 0, 999), 125, r"$M = \mathbf{125\ g}$", 1e-6)
ck(100 * (swing(1., math.radians(10)) / swing(1., .001) - 1), .2, r"$0.2\%$ too long", .06); ck(100 * (swing(1., math.radians(20)) / swing(1., .001) - 1), .8, r"already $0.8\%$", .06)
ck(g_from(1., 2.008), 9.79, r"= 9.79\ \text{m s}^{-2}$", 1e-3); ck(100 * worst(lambda L, t: L / t / t, (100, .1), (100.4, .2)), .5, r"= 0.1\%+0.4\% = 0.5\%$", .02); ck(9.79 * worst(lambda L, t: L / t / t, (100, .1), (100.4, .2)), .05, r"\mathbf{9.79\pm0.05\ m\,s^{-2}}", .04)
for t, A in zip(range(0, 181, 30), (8.0, 6.7, 5.7, 4.8, 4.0, 3.4, 2.8)): ck(sqrt(64 * .5 ** (t / 60)), A, f"${A:.1f}$")
for t, A in zip(range(0, 181, 30), (64, 45, 32, 23, 16, 12, 7.8)): says(abs((8.0, 6.7, 5.7, 4.8, 4.0, 3.4, 2.8)[t // 30] ** 2 - A) < 1, f"${A}$")
ck(Yof(4, 2., .5e-3, 2.00e-3), 2.0e11, r"\mathbf{2.0\times10^{11}\ N\,m^{-2}}", .01); ck(100 * worst(lambda d: 1 / d / d, (.5, .01)), 4, r"$2\times\dfrac{0.01}{0.50} = 4\%$", .05); ck(100 * .01 / 2, .5, r"Extension: $0.5\%$"); ck(100 * 1e-3 / 2, .05, r"Errors: $L$: $0.05\%$")
ck(100 * ((20 / 19) ** 2 - 1), 11, r"about $11\%$ **too large**", .02); ck(4 * pi ** 2 / 4.04, 9.77, r"\mathbf{9.77\ m\,s^{-2}}"); ck(100 * (1 - g_from(.985, swing(1.)) / g), 1.5, r"\mathbf{1.5\%}$ **too small**", .01); half = root(lambda t: math.exp(-2 * math.log(2) * t / 90) - .5, 0, 90); ck(half, 45, r"\mathbf{45\ s}", 1e-6)
ck(Yof(3, 1.5, .4e-3, 1.7e-3), 2.1e11, r"\mathbf{2.1\times10^{11}\ N\,m^{-2}}"); ck(100 / 1500, .07, r"$\dfrac{1}{1500} = 0.07\%$", .05); ck(1 / 1.7, .6, r"$\dfrac{0.01}{1.70} = 0.6\%$", .03); ck(100 * worst(lambda d: 1 / d / d, (.4, .01)), 5, r"$2\times\dfrac{0.01}{0.40} = 5\%$", .05)
# ---- 15.7 to 15.10
ck(S_of(.25e-3, .059), .072, r"\mathbf{0.072\ N\,m^{-1}}"); says(.25 / 3 < .1, r"this is less than $0.1\ \text{mm}$"); v8 = .2 / 12.1; ck(v8, .0165, r"= 0.0165\ \text{m s}^{-1}$"); e8 = eta_of(1e-3, 7800, 1260, v8); ck(e8, .86, r"\mathbf{0.86\ Pa\,s}"); says(1.08 < 1 + 2.4 / 25 < 1.12, r"already nearly $10\%$ too slow")
cap9 = .12 * cw + .08 * 386; ck(cap9, 533, r"= 533\ \text{J}$ for each kelvin"); ck(533 * 7.6, 4052, r"= 4052\ \text{J}$", 1e-3); c9 = c_solid(.15, 100, cap9, 25, 32.6); ck(c9, 4.0e2, r"\mathbf{4.0\times10^2\ J\,kg^{-1}\,K^{-1}}"); ck(c9, 401, r"$401\ \text{J kg}^{-1}\,\text{K}^{-1}$", 2e-3); ck(20 / 7.6, 2.6, r"an error of $2.6\%$"); ck(20 / 67.4, .3, r"is only $0.3\%$", .02)
ck(.15 * 401 * 60, 3609, r"= 3609\ \text{J}$", 1e-6); ck(3609 / 15, 241, r"= 241\ \text{J}$ for each kelvin"); ck(c_liquid(.15 * 401, 100, .1, .08 * 386, 25, 40), 2.1e3, r"\mathbf{2.1\times10^3\ J\,kg^{-1}\,K^{-1}}")
v, e = tube(512, 16., 49.9); ck(v, 347, r"\mathbf{347\pm2\ m\,s^{-1}}"); ck(100 * worst(lambda a, b: b - a, (16, .1), (49.9, .1)), .6, r"$\dfrac{0.2}{33.9} = 0.6\%$", .02); ck(v * sqrt(273 / 300), 331, r"\mathbf{331\ m\,s^{-1}}")
ck(S_of(.2e-3, .072), .071, r"\mathbf{0.071\ N\,m^{-1}}"); ck(S_of(.2e-3, .03), .029, r"\mathbf{0.029\ N\,m^{-1}}"); tau = .0185 / g * 7800 / 6900; says(.0018 < .0185 / g < .002 < tau < .0025, r"\approx0.002\ \text{s}"); says(1.8 < 1e3 * .02 / g * 7800 / 6900 < 2.6, r"about two **milliseconds**"); ck(10 / 5.4, 1.85, r"\mathbf{1.85\ cm\,s^{-1}}"); ck(18 * vt(1e-3, 7800, 900, .6) / vt(1.5e-3, 7800, 900, .6), 8.0, r"\mathbf{8.0\ s}")
ck(c_solid(.25, 100, .21 * cw, 20, 28), 391, r"\mathbf{391\ J\,kg^{-1}\,K^{-1}}"); says(c_solid(.25, 100, .21 * cw, 20, 27.5) < 391, r"**Too small.** Less heat arrives"); ck(c_liquid(78, 100, .15, 40, 20, 36), 1.8e3, r"\mathbf{1.8\times10^3\ J\,kg^{-1}\,K^{-1}}"); v, e = tube(400, 20.6, 64.); ck(v, 347, r"0.434 = \mathbf{347\ m\,s^{-1}}"); ck(e, 1.1, r"\mathbf{1.1\ cm}")
# ---- going further
ck(vern(8, 6, 10, 19), 8.6, r"\mathbf{8.6\ mm}"); ck(vern(8, 6, 10, 19) + 6 * 1.9, 20, r"= 20.0\ \text{mm}$, a whole number", 1e-9); ck(100 * worst(lambda d, L, x: L / d / d / x, (.5, .001), (2000, 1), (2, .01)), .95, r"Together $0.95\%$", .02)
G14 = root(lambda G: (4.11 - 2.50) - (swing(1.021, G=G) ** 2 - swing(.621, G=G) ** 2), 8, 12); ck(G14, 9.81, r"\mathbf{9.81\ m\,s^{-2}}", 1e-3); a14 = root(lambda a: swing(.6 + a, G=G14) ** 2 - 2.5, 0, .2); ck(100 * a14, 2.1, r"\mathbf{2.1\ cm}")
def pans(m, p, q): return m * p / q, m * q / p
m1, m2 = pans(50, 1., 1.1); says(same(sqrt(m1 * m2), 50, 1e-9), r"m = \sqrt{m_1m_2}")
ck(vern(31.5, 13, 25, 24, .5), 31.76, r"\mathbf{31.76\ mm}"); x27 = root(lambda x: x + 8 * 21 / 20 - 26, 17, 18); ck(x27, 17.6, r"\mathbf{17.6\ mm}"); says(same((20 - 8) * .05, .6, 1e-9), r"$(20-8)\times0.05 = 0.6$"); dn = lambda m, d, l: 4 * m / pi / d / d / l; ck(dn(62.4, 1.5, 4), 8.83, r"= 8.83\ \text{g cm}^{-3}"); w = worst(dn, (62.4, .1), (1.5, .01), (4, .01)); ck(100 * w, 1.7, r"= 1.7\%$, which is $0.15$", .04); ck(8.83 * w, .15, r"= 1.7\%$, which is $0.15$", .06)
ck(min(n for n in range(1, 99) if .001 + 2 * .2 / 2 / n <= .005 + 1e-12), 50, r"\mathbf{50}", 1e-9); ck(root(lambda m: 36. / m - m / 37.5, 1, 99), 36.7, r"\mathbf{36.7\ g}"); ck(stretch(1, 2., 2e-3, 1e11) / stretch(1, 1., 1e-3, 1e11), .5, r"$\dfrac{2}{2^2} = \dfrac12$"); ck(100 * (.01 / .2 + .1 / 7.2), 6.4, r"\mathbf{6.4\%}")
w = worst(lambda d, t, s: d * d * t / s, (2, .01), (12.1, .2), (20, .1)); ck(100 * w, 3.2, r"= 3.2\%$", .02); ck(e8 * w, .03, r"\mathbf{0.86\pm0.03\ Pa\,s}", .1); ck(100 * (.2 / 7.6 + .2 / 67.4), 2.9, r"= 2.9\%$"); ck(c9 * .029, 12, r"\mathbf{12\ J\,kg^{-1}\,K^{-1}}", .04); says(abs((7.8 / 67.2) / (7.6 / 67.4) - 1.029) < .001, r"This worst case can really happen"); ck(49.9 + 33.9, 83.8, r"\mathbf{83.8\ cm}"); ck(49.9 + 2 * 33.9, 117.7, r"$117.7\ \text{cm}$")
# ---- exercises
D = sum((2.52, 2.54, 2.53, 2.52, 2.54)) / 5 - .02; ck(D, 2.51, r"\mathbf{2.51\ cm}"); ck(integ(lambda x: pi * ((D / 2) ** 2 - x * x), -D / 2, D / 2), 8.28, r"\mathbf{8.28\ cm^3}"); ck(V(6.84, 9.5), 349, r"\mathbf{349\pm1\ cm^3}"); w = worst(V, (6.84, .01), (9.5, .01)); ck(100 * w, .40, r"= 0.40\%$"); ck(w * 349, 1.4, r"which is $1.4\ \text{cm}^3$")
ck(screw(1.5, 17, .5, 50) - zero(4, .5, 50), 1.63, r"\mathbf{1.63\ mm}"); ck(5.4 / 2.7 / 100 * 10, .2, r"\mathbf{0.200\ mm}"); m = level(100, -30, 20, 0); ck(m, 150, r"\mathbf{150\ g}"); ck(m / (m - level(100, -20, 20, 0)), 3.0, r"\mathbf{3.0\ g\,cm^{-3}}")
Ls, Ts = (.6, .8, 1., 1.2), (2.42, 3.22, 4.03, 4.83); mx, my = .9, sum(Ts) / 4; sl = sum((x - mx) * (y - my) for x, y in zip(Ls, Ts)) / sum((x - mx) ** 2 for x in Ls); ck(sl, 4.02, r"= 4.02\ \text{s}^2\ \text{m}^{-1}$"); ck(4 * pi ** 2 / sl, 9.8, r"\mathbf{9.8\ m\,s^{-2}}"); says(abs(my - sl * mx) < .02, r"practically zero: **yes**")
says(same(4.9 ** 2, 24, .01), r"$A^2 = 36$, $24$ and $16\ \text{cm}^2$"); ck(sqrt(16 * (4 / 6) ** 2), 2.7, r"\mathbf{2.7\ cm}"); sl = (3.15 - .55) / 3; ck(sl, .867, r"= 0.867\ \text{mm kg}^{-1}$"); ck(Yof(1, 2.5, .6e-3, sl * 1e-3), 1.0e11, r"\mathbf{1.0\times10^{11}\ N\,m^{-2}}"); says([round(b - a, 2) for a, b in ((.55, 1.42), (1.42, 2.28), (2.28, 3.15))] == [.87, .86, .87], r"they are $0.87$, $0.86$ and $0.87\ \text{mm}$")
ck(S_of(.15e-3, .096), .071, r"0.096}{2} = \mathbf{0.071\ N\,m^{-1}}"); ck(S_of(.3e-3, .048), .071, r"\mathbf{0.071\ N\,m^{-1}}"); ck(.071 * 2.4 / 4.8, .036, r"\mathbf{0.036\ N\,m^{-1}}"); e30 = eta_of(1e-3, 7800, 1260, .2 / 8.9); ck(e30, .63, r"\mathbf{0.63\ Pa\,s}"); ck(100 * (1 - e30 / e8), 26, r"falls by $26\%$ in $4$ degrees", .02); ck(100 * (1 - (e30 / e8) ** .25), 7, r"\mathbf{7\%}", .06); ck(2 / 7, .3, r"\mathbf{0.3}$ **degrees**", .06)
cl = c_solid(.3, 100, .1 * cw + .06 * 386, 22, 28.2); ck(cl, 1.3e2, r"\mathbf{1.3\times10^2\ J\,kg^{-1}\,K^{-1}}"); ck(441.8 * 6.2, 2739, r"= 2739\ \text{J}$", 1e-3); ck(c_liquid(.1 * cw, 60, .15, 0, 20, 42), 2.3e3, r"\mathbf{2.3\times10^3\ J\,kg^{-1}\,K^{-1}}"); says(c_liquid(.1 * cw, 60, .15, 30, 20, 42) < c_liquid(.1 * cw, 60, .15, 0, 20, 42), r"so the true value is **smaller**"); v, _ = tube(512, 15.9, 49.5); ck(v, 344, r"\mathbf{344\ m\,s^{-1}}"); ck(331 * sqrt(295 / 273), 344, r"= 344\ \text{m s}^{-1}$. They agree.")
# ---- tests
def coin():
    z = root(lambda z: 2 * (1.53 - z) + z - 3.01, -1, 1); d = (.67 - z) / 10; return 8.9 * integ(lambda r: 2 * pi * r, 0, d / 2) * 100
def searle():
    x = stretch(4, 2., .5e-3, 2e11); return 100 * (1 - Yof(4, 2., .5e-3, x + 1e-4 + 1.2e-5 * 2 * 2.) / 2e11)
def loss(m=.25, L=1.):      # energy from the height of the bob at the ends of the swings; the amplitude falls exponentially
    E = lambda A: m * g * (L - sqrt(L * L - A * A)); b = root(lambda b: .12 * math.exp(-b * 100) - .09, 0, 1); return 1e6 * (E(.12 * math.exp(-b * 100)) - E(.12 * math.exp(-b * 200))) / 100
zg = root(lambda z: vt((4.06 - z) / 2e3, 7800, 900, .6) / vt((2.06 - z) / 2e3, 7800, 900, .6) - 4, 0, 1); a1 = (2.06 - zg) / 2e3; a2 = (4.06 - zg) / 2e3; eo = eta_of(a1, 7800, 900, .2 / 8); a_al = root(lambda a: a ** 3 * 2700 - a1 ** 3 * 7800, 1e-4, 1e-2)
def two_forks(): f = lambda v: (v / 4 / 320 - .26) - (v / 4 / 480 - .17); return root(f, 200, 500)
def warm(): v, e = tube(500, 15.2, 49.2); k = lambda T: v * sqrt(T / 300) * 100 / 4 / 500 - e; return root(lambda T: k(T) - 16.1, 273, 400) - 273
def height(A, L=1.): return L - sqrt(L * L - A * A)      # rise of the bob at the end of a swing
def tworuns():
    X = lambda C: C * 72 / 8 - 420; C = root(lambda C: (840 + X(C)) * 4.5 - C * 75.5, 1, 900); return C / .135
WANT = {(0, 0): vern(0, 1, 10, 9), (0, 1): vern(21, 4, 10, 9), (0, 2): screw(0, 1, 1, 100), (0, 3): screw(3.5, 12, .5, 50), (0, 4): root(lambda x: x + .02 - 4.37, 0, 9), (0, 7): level(60, -30, 20, 0), (0, 9): 15 / 5.,
        (1, 0): 18.2 - vern(-1, 7, 10, 9), (1, 1): screw(1.5, 22, .5, 50) - zero(47, .5, 50), (1, 2): root(lambda G: swing(1., G=G) ** 2 - 4., 8, 12), (1, 3): 100 * height(.08) / height(.10), (1, 4): 100 * worst(lambda L, d, x: L / d / d / x, (1, 1e-5), (1, 1e-4), (1, 5e-5)) * 100, (1, 5): 100 * rise(S_of(.25e-3, .056), .35e-3), (1, 7): c_solid(.2, 66, 500, 0, 6), (1, 8): tube(500, 17., 52.)[0],
        (2, 0): vern(14, 36, 50, 49), (2, 1): vern(6.5, 9, 20, 39, .5), (2, 2): 1e3 * worst(lambda m, l, d: m / l / d / d, (1, 5e-4), (1, 1e-4), (1, 2.5e-3)), (2, 3): two_forks(), (2, 4): root(lambda t: math.exp(-math.log(4) * t / 80) - 1 / 8, 0, 900), (2, 5): 1e3 * root(lambda d: stretch(1, 2., d, 1.1e11) - .5e-3, 1e-4, 5e-3), (2, 6): 12 * vt(1e-3, 7800, 1200, 1.) / vt(1e-3, 2700, 1200, 1.), (2, 9): c_liquid(100, 100, .2, 50, 25, 35),
        (3, 0): coin(), (3, 2): eo, (3, 3): .2 / vt(a_al, 2700, 900, eo), (3, 4): 1e6 * 6 * pi * eo * a2 * (.2 / 2) ** 2, (3, 5): searle(), (3, 6): warm(), (3, 7): loss(), (3, 8): tworuns()}
Gt = lambda L, T: 4 * pi ** 2 * L / T ** 2; T0 = swing(1.)
def stone(c, rs, ro, m=100., arm=25.):      # distances of the weight for a scale with its own moment c (g cm)
    W = lambda r: (ms * (1 - r / rs)) * arm; ms = (m * 36 + c) / arm; return [(W(r) - c) / m for r in (0., 1., ro)]
one, two = stone(0, 3., .8), stone(900, 3.75, .8)
lin = lambda xs, ys: sum((x - sum(xs) / len(xs)) * (y - sum(ys) / len(ys)) for x, y in zip(xs, ys)) / sum((x - sum(xs) / len(xs)) ** 2 for x in xs)
As = [.5, 1., 1.5, 2.]; FACTS = {(0, 8): same(swing(2.) ** 2 / swing(1.) ** 2, 2, 1e-4), (0, 6): worst(lambda t: t, (100, .2)) < worst(lambda t: t, (2, .2)) / 40, (1, 6): rise(.035, 2e-4) < rise(.072, 2e-4),
         (2, 7): eta_of(1e-3, 7800, 900, .025 / 1.01) > .601 and eta_of(1e-3, 7800, 0, .025) > .601 and eta_of(1e-3, 7800, 900, .025 / (1 + 2.4 / 25)) > .601 > eta_of(.98e-3, 7800, 900, .025),
         (2, 8): same(swing(2.) ** 2 - swing(1.) ** 2, 4 * pi ** 2 / g, 1e-3) and same(stretch(1, 1, 1e-3, 1e11), 4 * g / pi / 1e-6 / 1e11, 1e-6) and same(vt(1e-3, 7800, 900, .6), 2 * 6900 * g / 9 / .6 * 1e-6, 1e-3) and same(rise(.07, 1e-3), 2 * .07 / 1000 / g * 1e3, 1e-6),
         (3, 1): all(same(a, b, 1e-9) for a, b in zip(one, (36, 24, 26.4))) and all(same(a, b, 1e-9) for a, b in zip(two, (36, 24, 26.4))),
         (3, 9): same(lin([.4, .6, .8], [Gt(1, 1) / g * (l + .03) for l in (.4, .6, .8)]), 4 * pi ** 2 / g, 1e-9) and not same(lin([(a + .05) ** 2 for a in As], [a * a for a in As]), 1, .02)}
WORDS = {(0, 5), (1, 9)}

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
print(f"class 11 physics Ch 15: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
