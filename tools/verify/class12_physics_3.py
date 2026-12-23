"""Recompute every numerical answer in class 12 physics Ch 3 (notes and tests).   .venv/bin/python tools/verify/class12_physics_3.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas and loops. Here every network is solved for the potentials of its points, bodies are cut into thin slices and added up,
capacitors are emptied in small steps of time, and unknown values are found by trying (root) instead of by solving the equation by hand."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "3.current-electricity"
NOTES = open(os.path.join(ROOT, f"content/class12/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class12/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi, e, me = math.sqrt, math.pi, 1.6e-19, 9.1e-31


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
def far(f, R, n=40000): return integ(lambda u: f(1 / u) / u ** 2, 0, 1 / R, n)
def best(f, a, b, n=200000): return max((f(a + (b - a) * i / n), a + (b - a) * i / n) for i in range(1, n))
def solve(A, b):
    n = len(b); M = [r[:] + [x] for r, x in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i: f = M[r][i] / M[i][i]; M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
def net(br, fixed):
    """Branches (from, to, R, emf that drives from -> to), fixed {point: volt}. Returns all currents and all potentials."""
    pts = [p for p in dict.fromkeys(x for b in br for x in b[:2]) if p not in fixed]; A = [[0.] * len(pts) for _ in pts]; c = [0.] * len(pts)
    for a, b, R, E in br:
        for x, y, s in ((a, b, -1), (b, a, 1)):
            if x in pts:
                i = pts.index(x); A[i][i] += 1 / R; c[i] += s * E / R
                if y in pts: A[i][pts.index(y)] -= 1 / R
                else: c[i] += fixed[y] / R
    V = {**fixed, **dict(zip(pts, solve(A, c)))}; return [(V[a] - V[b] + E) / R for a, b, R, E in br], V
def ohm(rs, a="A", b="B"):
    """Resistance between a and b of plain resistors (from, to, R): put 1 V there and add the currents."""
    I, _ = net([(x, y, R, 0.) for x, y, R in rs], {a: 1., b: 0.}); return 1 / sum(i if r[0] == a else -i for i, r in zip(I, rs) if a in r[:2])
def feed(cells, R):
    """Cells (emf, r) side by side at a resistor R: currents of the cells, common voltage."""
    I, V = net([("0", "P", r, E) for E, r in cells] + [("P", "0", R, 0.)], {"0": 0.}); return I, V["P"]
def wire(rho, l, A): return integ(lambda x: rho / A, 0, l, 50)
def hot(R0, a, R): return root(lambda t: R0 * (1 + a * t) - R, -1e4, 1e5)
def empty(C, V, ways, dt):
    """A capacitor empties through ways [[R, R, ..], ..]; heat in every resistor, in small steps."""
    q = C * V; h = [[0.] * len(w) for w in ways]
    while q > 1e-5 * C * V:
        u = q / C - sum(q / C / sum(w) for w in ways) * dt / 2 / C      # voltage in the middle of the step
        for w, k in zip(ways, h):
            i = u / sum(w); q -= i * dt
            for j, R in enumerate(w): k[j] += i * i * R * dt
    return h
Z = 1e-9      # a plain wire
# ---- 3.4 to 3.5
n = 9.0e3 * 1e3 / 63.5 * 6.0e23; ck(n, 8.5e28, r"8.5\times10^{28}\ \text{m}^{-3}$$"); drift = lambda I, n, A: I / (n * e * A); v = drift(1.5, n, 1e-7); ck(v * 1e3, 1.1, r"\mathbf{1.1\ mm\,s^{-1}}"); th = sqrt(1.38e-23 * 300 / (63.5 * 1.66e-27)); ck(th, 2e2, r"= 2\times10^2\ \text{m s}^{-1}$", .02); says(.3e-5 < v / th < 3e-5, r"The drift is about $\mathbf{10^{-5}}$ of this"); ck(v / 3e8, 4e-12, r"$\mathbf{4\times10^{-12}}$ of it", .1)
def average(a=1.7, tau=.4, N=200000):      # many electrons with random ages since the last hit: mean gain is a*tau
    s = 0.
    for i in range(N): s += a * -tau * math.log((i + .5) / N)
    return s / N
says(same(average(), 1.7 * .4), r"\vec v_d = -\frac{e\vec E}{m}\,\tau"); ni, tt, EE = 3e28, 2e-14, .7; vd = e * EE * tt / me; says(same(ni * e * vd / EE, ni * e * e * tt / me), r"\sigma = \frac{ne^2\tau}{m}")
bar = sorted((wire(1, a, b * c), (a, b, c)) for a, b, c in ((10, 1, .5), (1, 10, .5), (.5, 10, 1))); says(bar[-1][1][0] == 10, r"Largest **between the two faces of $\mathbf{1\ cm\times\tfrac12\ cm}$**"); ck(bar[-1][0] / bar[0][0], 400, r"= \mathbf{400}$ times")
qf = lambda t: 6 * t - .5 * t * t; dq = lambda t: (qf(t + 1e-4) - qf(t - 1e-4)) / 2e-4; ck(dq(2), 4, r"\mathbf{4\ A}$"); t0 = root(dq, 0, 20); ck(t0, 6, r"\mathbf{6\ s}"); ck(integ(dq, 0, t0), 18, r"\mathbf{18\ C}"); ck((2 ** 2 - 1) / 1, 3, r"\mathbf{3:1}$.")
v = drift(1., 1e29, 1e-6); ck(v, 6.25e-5, r"6.25\times10^{-5}\ \text{m s}^{-1}"); K = 1e29 * 1e-7 * me * v * v / 2; ck(K, 1.8e-17, r"\mathbf{1.8\times10^{-17}\ J}"); ck(K / 6, 3e-18, r"\mathbf{3\times10^{-18}\ s}", .02)
# ---- 3.6 to 3.7
ck(27 + hot(75.3, 1.7e-4, 230 / 2.68), 847, r"\mathbf{847\ ^\circ C}", 3e-3); ck(root(lambda t: 5 + (5.23 - 5) * t / 100 - 5.795, 0, 999), 345.65, r"\mathbf{345.65\ ^\circ C}", 1e-4)
ck((11000 / 220) ** 2 * 2, 5000, r"\mathbf{5000\ W}"); ck((11000 / 11000) ** 2 * 2, 2, r"Loss: $\mathbf{2\ W}$"); ck(1000 * 3600, 3.6e6, r"3.6\times10^6\ \text{J}")
ww = lambda rho: (2000 / 220) ** 2 * wire(rho, 10, pi * 1e-6); ck(ww(1.7e-8), 4.5, r"= 4.5\ \text{W}$"); ck(ww(1.7e-8) / 20, .22, r"\mathbf{0.22\ \%}"); ck(ww(2.7e-8), 7.1, r"$7.1\ \text{W}$"); ck(ww(2.7e-8) / 20, .36, r"\mathbf{0.36\ \%}")
Rk = root(lambda R: 230 * 230 / R - 1840, 1, 999); ck(1840 / 230, 8.0, r"\mathbf{8.0\ A}"); ck(Rk, 28.75, r"\mathbf{28.75\ \Omega}"); ck(200 * 200 / Rk / 1e3, 1.39, r"\mathbf{1.39\ kW}"); ck(1.2 * 4186 * 80 / 1656, 243, r"\mathbf{243\ s}", 2e-3)
# ---- 3.8 to 3.9
r = (1.40 - 1.25) / 1.5; E = root(lambda E: E - .5 * r - 1.40, 0, 9); ck(r, .10, r"\mathbf{0.10\ \Omega}"); ck(E, 1.45, r"\mathbf{1.45\ V}", 1e-4); ck(feed([(E, r)], 1e-7)[0][0], 14.5, r"\mathbf{14.5\ A}")
I, V = feed([(2.0, .6), (1.4, .3)], 3.); ck(V / 3, .5, r"\mathbf{0.50\ A}"); ck(I[0], .83, r"\mathbf{0.83\ A}"); ck(I[1], -.33, r"\mathbf{-0.33\ A}", .02)
eq = lambda cells: feed(cells, 1e12)[1]; says(5 < eq([(5, 1), (9, 3)]) < 9 and abs(eq([(5, 1), (9, 3)]) - eq([(5, 3), (9, 1)])) > 1, r"**between the two**: $\varepsilon_1<\varepsilon_{\text{eq}}<\varepsilon_2$"); ck(root(lambda n: (1 + n) / (1 + 1 / n) - 10, 1, 99), 10, r"$n = \mathbf{10}$")
mix = (2., 5., 11.); says(ohm([("A", "B", r) for r in mix]) < 2 and ohm([("A", 1, 2.), (1, 2, 5.), (2, "B", 11.)]) > 11, r"\boldsymbol{R_P<R_{\textbf{min}}}")
I, V = net([("n", "A", 2, 6.), ("n", "A", 8, 4.)], {"n": 0.}); ck(V["A"], 5.6, r"$\mathbf{5.6\ V}$. In the picture both positive poles are at A, so **A is higher than B**"); ck(I[0], .2, r"= 0.2\ \text{A}$")
r1, r2 = 5., 2.; ck(root(lambda R: 1 - 2 / (R + r1 + r2) * r1, .1, 99), r1 - r2, r"\boldsymbol{r_1-r_2}"); an = [("0", "P", 10, 10.), ("0", "P", 5, -2.)]; ck(net(an, {"0": 0.})[1]["P"], 2, r"= \mathbf{2\ V}$, with the polarity"); ck(1 / (1 / 10 + 1 / 5), 3.3, r"\mathbf{3.3\ \Omega}", .012)
rows = [feed([(10., .01)], ohm([("A", "B", 1.), ("A", "B", x)])) for x in (100., 1e3, 1e9)]; says(max(a[1] for a in rows) - min(a[1] for a in rows) < .01 and all(a[0][0] >= 10 / 1.01 - 1e-6 for a in rows) and rows[0][0][0] / rows[-1][0][0] < 1.02 and rows[0][1] / 100 > 5 * rows[1][1] / 1e3, "(d) **Right.** A resistor in parallel can only make the resistance smaller")
# ---- 3.10 to 3.12
cube = [((i, j, k), (i + a, j + b, k + c), 1.) for i in (0, 1) for j in (0, 1) for k in (0, 1) for a, b, c in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if i + a < 2 and j + b < 2 and k + c < 2]; O = (0, 0, 0)
I, V = net([(*b, 0.) for b in cube], {O: 10., (1, 1, 1): 0.}); says(sorted(round(i, 6) for i in I) == [2] * 6 + [4] * 6, r"The other six edges carry $\mathbf{2\ A}$"); ck(10 / ohm(cube, O, (1, 1, 1)), 12, r"\mathbf{12\ A}"); ck(ohm(cube, O, (1, 1, 1)), 5 / 6, r"\mathbf{\tfrac56\ \Omega}", 1e-6)
I, V = net([("A", "B", 4, 0.), ("A", "D", 4, 0.), ("D", "B", Z, 5.), ("C", "A", 1, 10.), ("B", "C", 2, 0.), ("C", "D", 2, 0.)], {"C": 0.})
for i, w, s in zip(I, (.625, 1.875, 1.875, 2.5, 2.5), (r"$I_1 = \mathbf{0.625\ A}$", r"$I_2 = \mathbf{1.875\ A}$", r"$I_3 = \mathbf{1.875\ A}$", r"C to A $\mathbf{2.5\ A}$", r"B to C $\mathbf{2.5\ A}$")): ck(i, w, s, 1e-5)
says(abs(I[5]) < 1e-5, "C to D **zero**"); br = lambda k=1., E=10.: net([("A", "B", 100 * k, 0.), ("B", "C", 10 * k, 0.), ("A", "D", 60 * k, 0.), ("D", "C", 5 * k, 0.), ("B", "D", 15 * k, 0.)], {"A": E, "C": 0.})[0]; ck(br()[4] * 1e3, 4.87, r"\mathbf{4.87\ mA}$, from B to D"); ck(br(2., 20.)[4] * 1e3, 4.87, r"Again $I_g = \mathbf{4.87\ mA}$")
def slide(R, S, unit=lambda x: 1., a=0., b=0.):      # contact moved along the wire until B and the contact have the same potential
    w = [0.]
    for i in range(1000): w.append(w[-1] + .1 * unit(.1 * i + .05))      # resistance of the wire up to i mm
    at = lambda l: w[int(l * 10 - 1e-9)] + (l * 10 - int(l * 10 - 1e-9)) * (w[min(1000, int(l * 10 - 1e-9) + 1)] - w[int(l * 10 - 1e-9)]); T = w[-1] + a + b
    return root(lambda l: R / (R + S) - (a + at(l)) / T, 1e-6, 100)
find = lambda l, S, **k: root(lambda R: slide(R, S, **k) - l, .01 * S, 50 * S)
R = find(2.9, 100); ck(R, 3.0, r"= 3.0\ \Omega$, roughly"); ck(slide(R, 1000), .3, r"$0.3\ \text{cm}$", .01); mid = slide(3, 3); ck(100 * (find(mid + .1, 3) / 3 - 1), .4, r"$0.4\ \%$"); ck(100 * .1 / 2.9, 3, r"is $3\ \%$", .16)
ck(find(37.5, 15), 9.0, r"\mathbf{9.0\ \Omega}"); ck(100 - 37.5, 62.5, r"\mathbf{62.5\ cm}"); ck(find((37.5 + 100 - 61.9) / 2, 15), 9.1, r"\mathbf{9.1\ \Omega}"); says(slide(7, 5) > slide(6, 5), "so with a larger $R$ the length $l$ grows, and D moves to the right")
I, V = feed([(9., 1.), (3., 2.)], 4.); ck(I[0], 3, r"\mathbf{3\ A}"); ck(I[1], -1.5, r"\mathbf{-1.5\ A}"); ck(V / 4, 1.5, r"In the resistor: $\mathbf{1.5\ A}$"); ck(V, 6, r"= 6\ \text{V}$ is higher than its emf")
# ---- Going further
half = lambda k: wire(1.5 / .5, .5 * k, 1 / k); ck(half(3) + 1.5, 15, r"= \mathbf{15\ \Omega}"); ck(150 / (half(3) + 1.5), 10, r"\mathbf{10\ \%}")
Rc = root(lambda x: x * (1 - 5e-4 * 50) + (100 - x) * (1 + 1.7e-4 * 50) - 100, 0, 100); ck(Rc, 25.4, r"\mathbf{25.4\ \Omega}"); ck(100 - Rc, 74.6, r"\mathbf{74.6\ \Omega}"); par = lambda t: ohm([("A", "B", Rc * (1 - 5e-4 * t)), ("A", "B", (100 - Rc) * (1 + 1.7e-4 * t))]); says(not same(par(50), par(0), 1e-2), "**No**: in parallel these two aren't steady")
cone = lambda rho, L, a, b: integ(lambda x: rho / pi / (a + (b - a) * x / L) ** 2, 0, L); says(same(cone(2., 3., .5, .8), 2 * 3 / pi / .4, 1e-6), r"= \frac{\rho L}{\pi ab}"); coax = lambda rho, L, a, b: integ(lambda x: rho / (2 * pi * x * L), a, b); ball = lambda rho, a, b=None: far(lambda x: rho / (2 * pi * x * x), a) - (far(lambda x: rho / (2 * pi * x * x), b) if b else 0)
ck(ball(100, .1), 159, r"\mathbf{159\ \Omega}", 2e-3); ck(100 * root(lambda x: ball(100, .1, x) - ball(100, .1) / 2, .11, 9), 20, r"\mathbf{20\ cm}"); ck(20 * ball(100, 1., 1.6), 119, r"\mathbf{119\ V}", 4e-3)
chain = [x for i in range(40) for x in ((i or "A", i + 1, 2.), (i + 1, "B", 4.))]; ck(ohm(chain), 4, r"x = \mathbf{4\ \Omega}"); I, V = net([(*b, 0.) for b in chain], {"A": 12., "B": 0.}); ck(I[5], .375, r"\mathbf{0.375\ A}")
ck(ohm(cube, O, (1, 0, 0)), 7 / 12, r"\tfrac7{12}R_0", 1e-6); ck(ohm(cube, O, (1, 1, 0)), 3 / 4, r"\tfrac34R_0", 1e-6); a, b, c = 3., 5., 2.; T = [("B", "C", a), ("C", "A", b), ("A", "B", c)]; S = [("A", "o", b * c / 10), ("B", "o", c * a / 10), ("C", "o", a * b / 10)]
says(all(same(ohm(T, *p), ohm(S, *p), 1e-9) for p in (("A", "B"), ("B", "C"), ("C", "A"))), r"x = \frac{bc}{a+b+c},\qquad y = \frac{ca}{a+b+c},\qquad z = \frac{ab}{a+b+c}")
I, V = feed([(12., 2.), (6., 3.)], 6.); ck(V, 8, r"V = \mathbf{8\ V}"); ck(I[0], 2, r"= \mathbf{2\ A}$. Through the"); ck(V / 6, 1.33, r"= \mathbf{1.33\ A}$ down"); ck(-I[1], .67, r"= \mathbf{0.67\ A}$: it's charged")
pw = lambda E, r: lambda R: E * E * R / (R + r) ** 2; P, R = best(pw(6., 1.5), 0, 20); says(same(R, 1.5) and same(P, 36 / 6), r"It is largest for $R = r$, and then $P_{\text{max}} = \dfrac{\varepsilon^2}{4r}$")
def rows(n, m, wrong=0, R=3.): return feed([((m - 2 * (wrong if i == 0 else 0)) * 1.5, m * .5) for i in range(n)], R)
top = max((rows(n, 24 // n)[0][-1], n) for n in range(1, 25) if 24 % n == 0); ck(top[1], 2, r"$n = \mathbf{2}$ and $m = \mathbf{12}$"); ck(top[0], 3.0, r"\mathbf{3.0\ A}"); ck(rows(2, 12, 1)[0][-1], 2.75, r"\mathbf{2.75\ A}", 1e-3); ck(rows(2, 12, 1, 1e12)[0][1], .25, r"\mathbf{0.25\ A}")
lamp = lambda k: root(lambda V: V + 10 * k * .2 * sqrt(V) - 15, 0, 15); v1, v2 = lamp(1), lamp(2); ck(v1, 9.0, r"\mathbf{9.0\ V}"); ck(v1 * .2 * sqrt(v1), 5.4, r"\mathbf{5.4\ W}"); ck(2 * v2 * .2 * sqrt(v2), 5.25, r"\mathbf{5.25\ W}"); ck(v2, 5.6, r"V = 5.6\ \text{V}$")
ck(slide(4, 6, lambda x: 1. if x < 50 else 2.), 55, r"\mathbf{55\ cm}", 1e-3); ck(find(55, 6), 7.3, r"\mathbf{7.3\ \Omega}")
I, V = net([("A", "P", 2, 0.), ("P", "C", 4, 0.), ("A", "Q", 6, 0.), ("Q", "C", 2, 0.)], {"A": 24., "C": 0.}); u = V["P"] - V["Q"]; ck(5 * u, 50, r"\mathbf{50\ \mu C}"); ck(integ(lambda q: q / 5, 0, 5 * u), 250, r"\mathbf{250\ \mu J}"); h = empty(5., u, [[2., 6.], [4., 2.]], .005); ck(h[1][0], 95, r"\mathbf{95\ \mu J}"); ck(sum(h[1]), 142.9, r"142.9\ \mu\text{J}")
Q = 8.85e-12 * 5 * (1.1e-6 - 1.7e-8); ck(Q, 4.8e-17, r"\mathbf{4.8\times10^{-17}\ C}"); ck(Q / e, 300, r"\mathbf{300}$ electrons", .01)
ring = lambda x: ohm([("A", "B", x), ("A", "B", 36 - x)]); ck(root(lambda x: ring(x) - 5, .1, 18) * 10, 60, r"\mathbf{60^\circ}"); ck(best(ring, 0, 36, 3600)[0], 9, r"\mathbf{9\ \Omega}")
ck(cone(4e-5, .1, 1e-3, 2e-3), .64, r"\mathbf{0.64\ \Omega}"); ck((1 / 1) / (1 / 4), 4, r"$\mathbf{4}$ times the field"); ck(coax(1e12, 100, 1., 4.), 2.2e9, r"\mathbf{2.2\times10^9\ \Omega}"); ck(coax(1e12, 200, 1., 4.), 1.1e9, r"$1.1\times10^9\ \Omega$")
x, y, z = solve([[1, 1, 0], [0, 1, 1], [1, 0, 1]], [5, 8, 9]); ck(x, 3, r"$x = \mathbf{3\ \Omega}$"); ck(y, 2, r"$y = \mathbf{2\ \Omega}$"); ck(z, 6, r"$z = \mathbf{6\ \Omega}$"); ck(9 / ohm([("A", "o", x), ("o", "B", y), ("o", "B", z)]), 2, r"$I = \mathbf{2\ A}$")
says(same((1 / 1) ** 2 / (1 / 3) ** 2, 9), r"in a third of the volume: $\mathbf{9:1}$"); r = (10 - 7.) / 1.5; E = 10 + 2 * r; ck(best(pw(E, r), 0, 20)[0], 24.5, r"\mathbf{24.5\ W}"); ck(root(lambda R: pw(E, r)(R) - 20, r, 99), 5.0, r"\mathbf{5.0\ \Omega}"); ck(root(lambda R: pw(E, r)(R) - 20, .01, r), .80, r"\mathbf{0.80\ \Omega}")
u = net([("A", 1, 1, 0.), (1, 2, 3, 0.), (2, "B", 8, 0.)], {"A": 12., "B": 0.})[1][2]; ck(2 * u, 16, r"\mathbf{16\ \mu C}"); ck(empty(2., u, [[5., 8.]], .005)[0][0], 24.6, r"\mathbf{24.6\ \mu J}")
th = 0.      # warm up in small steps until nothing changes
for _ in range(200000): th += .01 * (200 ** 2 / (50 * (1 + 2.5e-3 * th)) - th)
ck(th, 400, r"\mathbf{400\ K}"); ck(200 ** 2 / (50 * (1 + 2.5e-3 * th)), 400, r"\mathbf{400\ W}"); ck(ball(80, .1) + ball(80, .2), 191, r"\mathbf{191\ \Omega}", 2e-3)
i = root(lambda i: net([("+", "P", 60, 0.), ("P", "0", 30, 0.), ("P", "0", 1e15, 1e15 * i)], {"+": 9., "0": 0.})[1]["P"] - .6 - 10 * i, 0, 1); ck(i, .080, r"\mathbf{0.080\ A}"); ck(.6 + 10 * i, 1.4, r"\mathbf{1.4\ V}")
tail = lambda X: [("A", 1, 3.), (1, "B", 6.), (1, 2, 3.), (2, "B", 6.), (2, 3, 3.), (3, "B", 6.), (3, "B", X)]; X = root(lambda X: ohm(tail(X)) - X, .1, 99); ck(X, 6, r"$X = \mathbf{6\ \Omega}$"); ck(net([(*b, 0.) for b in tail(X)], {"A": 24., "B": 0.})[0][-1], .5, r"\mathbf{0.5\ A}")
al, be = solve([[1, -1], [3, -1]], [-1., 0.]); ck(al, .5, r"\mathbf{0.5\ cm}"); ck(be, 1.5, r"\mathbf{1.5\ cm}"); says(same(slide(10, 10, a=al, b=be), 50.5) and same(slide(10, 30, a=al, b=be), 25.0), r"$\alpha = \mathbf{0.5\ cm}$ and $\beta = \mathbf{1.5\ cm}$"); ck(find(40.3, 30, a=al, b=be), 20.0, r"\mathbf{20.0\ \Omega}"); ck(find(40.3, 30), 20.3, r"= 20.3\ \Omega$")
# ---- exercises
ck(feed([(12., .4)], 1e-7)[0][0], 30, r"\mathbf{30\ A}"); R = root(lambda R: feed([(10., 3.)], R)[0][0] - .5, 1, 99); ck(R, 17, r"\mathbf{17\ \Omega}"); ck(feed([(10., 3.)], R)[1], 8.5, r"\mathbf{8.5\ V}"); ck(27 + hot(100, 1.7e-4, 117), 1027, r"\mathbf{1027\ ^\circ C}", 1e-4)
ck(root(lambda rho: wire(rho, 15, 6e-7) - 5, 0, 1), 2.0e-7, r"\mathbf{2.0\times10^{-7}\ \Omega\,m}"); ck(root(lambda a: 2.1 * (1 + a * 72.5) - 2.7, 0, 1), .0039, r"\mathbf{0.0039\ ^\circ C^{-1}}"); ck(27 + hot(230 / 3.2, 1.7e-4, 230 / 2.8), 867, r"\mathbf{867\ ^\circ C}", 1e-3)
I, V = net([("A", "B", 10, 0.), ("B", "C", 5, 0.), ("A", "D", 5, 0.), ("D", "C", 10, 0.), ("D", "B", 5, 0.), ("C", "A", 10, 10.)], {"C": 0.}); says(all(same(17 * i, w, 1e-9) for i, w in zip(I, (4, 6, 6, 4, 2, 10))), r"AB $\boldsymbol{\tfrac4{17}}$, BC $\boldsymbol{\tfrac6{17}}$, AD $\boldsymbol{\tfrac6{17}}$, DC $\boldsymbol{\tfrac4{17}}$, total $\boldsymbol{\tfrac{10}{17}}$ ampere. In BD $\boldsymbol{\tfrac2{17}}$ ampere flow **from D to B**")
I, V = net([("0", "+", .5, 8.), ("0", "+", 15.5, 120.)], {"0": 0.}); ck(V["+"], 11.5, r"\mathbf{11.5\ V}", 1e-4); ck(I[1], 7.0, r"= 7.0\ \text{A}$"); ck(3 / drift(3., 8.5e28, 2e-6), 2.7e4, r"\mathbf{2.7\times10^4\ s}")
# ---- tests
bat = lambda rs, E, r, a="A", b="B": E / (r + ohm(rs, a, b))
five = [("A", "D"), ("A", "E"), ("B", "C"), ("B", "D"), ("B", "E"), ("C", "D"), ("C", "E"), ("D", "E")]
def cable(L=3000., dx=.5):      # leaky wire, piece by piece from the far (closed) end to the start
    R, out = 1e12, []
    for i in range(int(L / dx)): R = 1 / (1 / R + dx / 5000) + .02 * dx; out.append(R)
    v, x, w, half_, first = 1., 0., 1 / out[-1], None, None
    for R in reversed(out):
        if first is None and x >= 500: first = 1 - v * v / R / w
        if half_ is None and v <= .5: half_ = x
        v -= v / R * .02 * dx; x += dx
    return out[-1], half_, 100 * first
def two_caps(dt=.02):      # 6 uF at 40 V empties into 3 uF at 10 V until the current is halved
    a, b, h = 240., 30., 0.
    while a / 6 - b / 3 > 15: u = a / 6 - b / 3; i = u * (1 - .5 * dt / 40) / 20; a -= i * dt; b += i * dt; h += i * i * 15 * dt
    return h
def glow(V):      # temperature in units of the normal one, found by balance of heat and radiation
    t = root(lambda t: (V / 230) ** 2 / t - t ** 4, .01, 9); return 60 * t ** 4
curve = {1: .10, 2: .18, 3: .24, 4: .28, 5: .31}; c0, half_, c500 = cable(); I49 = net([("A", "B", 100, 0.), ("B", "C", 100, 0.), ("A", "D", 100, 0.), ("D", "C", 100 * (1 + 4e-3 * 25), 0.), ("D", "B", 100, 0.)], {"A": 10., "C": 0.})[0][4]
two = net([("0", "x", 1., 12.), ("0", "x", 3., 4.)], {"0": 0.})[1]["x"]; heat1 = lambda k: bat([("A", "m", 1.), *[("m", "B", 22.)] * k], 230, 0) / k * 22
WANT = {(0, 0): 2.4 * 50 * 60 / 3.6, (0, 2): root(lambda l: wire(1.7e-8, l, 1.) - wire(1.1e-6, .5, 1.), 0, 999), (0, 4): 180 * root(lambda R: 12.6 / (R + .02) - 180, 1e-6, 9), (0, 6): (7 - 2.5) + 1.5 - 4, (0, 7): sum(1.5 * 40 / 60 * 8 for _ in range(30)),
        (1, 0): 4.5e-3 * .8 / 2 * 1e3, (1, 1): root(lambda T: 20 * (1 + 4e-3 * (T - 20)) - 24 * (1 + 1e-3 * (T - 20)), 20, 900), (1, 3): bat([("A", "B1", 12.), ("B1", "C1", 6.), ("C1", "B", 4.), ("A", "C1", Z), ("B1", "B", Z)], 12, 0), (1, 4): 100 * 12 / 13.5, (1, 6): net([("p", "X", 4, 0.), ("X", "q", 6, 0.)], {"p": 10., "q": -5.})[1]["X"],
        (1, 7): root(lambda X: slide(X + 10, find(60, 1.) ** -1 * X + 10) - 55, .1, 99), (1, 8): 100 * (1 - (heat1(2) / heat1(1)) ** 2), (2, 0): root(lambda x: 2 * integ(lambda y: 1 + 1.5 * y, 0, x) - integ(lambda y: 1 + 1.5 * y, 0, 2), .1, 2), (2, 1): integ(lambda t: 720. if t < .3 else 0., 0, 1) - integ(lambda t: 5 * 3.6 ** 2, 0, 1),
        (2, 2): ohm([("A", "B", 3.), ("A", "C", 6.), ("A", "D", 6.), ("B", "C", 6.), ("B", "D", 6.), ("C", "D", 17.)]), (2, 3): root(lambda R: feed([(2., .5), (1.5, 1.)], R)[0][1] + .1, .1, 99), (2, 4): root(lambda M: net([("+", "x", 3, 0.), ("x", "0", 6, 0.), ("x", "0", M, 0.)], {"+": 18., "0": 0.})[1]["x"] - 10, .1, 999),
        (2, 6): [n for n in range(7) if same(1.2 + .25 * bat([("A", "B", 2.5)], (14 - n) * 1.2 - n * 1.2, 14 * .25), 1.5)][0], (2, 7): 5 * two, (2, 8): (lambda I: 100 * I[0] / sum(I))(net([("A", "B", wire(1.7e-7, 1, 1e-4), 0.), ("A", "B", wire(2.8e-8, 1, 4e-4), 0.)], {"A": 1., "B": 0.})[0]), (2, 9): min((abs(v + 10 * i - 5.4), i) for v, i in curve.items())[1],
        (3, 0): c0, (3, 1): half_, (3, 2): c500, (3, 3): bat([(*p, 10.) for p in five], 30, 10 / 3), (3, 4): glow(115), (3, 6): two_caps(), (3, 8): I49 * 1e3}
L4 = net([("a", "m", 1, 0.), ("m", "b", 1, 0.), ("m", "b", 1, 0.)], {"a": 1., "b": 0.})[0]; L0 = net([("a", "m", 1, 0.), ("a", "m", 1, 0.), ("m", "b", 1, 0.), ("m", "b", 1, 0.)], {"a": 1., "b": 0.})[0]
G = lambda a, b, c, d: abs(net([("A", "B", a, 0.), ("B", "C", b, 0.), ("A", "D", c, 0.), ("D", "C", d, 0.), ("B", "D", 1., 0.)], {"A": 1., "C": 0.})[0][4]) < 1e-12; sw = abs(net([("A", "B", 2, 0.), ("B", "C", 4, 0.), ("A", "D", 3, 0.), ("D", "C", 6, 0.), ("A", "C", 1., 0.)], {"B": 1., "D": 0.})[0][4]) < 1e-12
sh = lambda b: integ(lambda r: 1 / r ** 2, 1, b); ring3 = lambda s, R: (6 + 4.5 + s * 3) / (4.5 + R); px = lambda X: feed([(24., 4.)], 12 * X / (12 + X))[1]
FACTS = {(0, 3): 1 / .4 < 1 / .15 and .4 > .15, (0, 9): same(drift(1, 1e29, 3e-6) / drift(1, 1e29, 1e-6), 1 / 3), (1, 2): 6 / 2 < 5 / 1.5 and 6 / 6 > 5 / 5.5 and same(6 / 3, 5 / 2.5), (1, 5): L4[0] > L0[0] and L4[1] < L0[2] and same(L4[1], L4[2]) and L4[0] < L0[0] + L0[1] and L4[1] > 0,
         (2, 5): sw and G(4, 8, 3, 6) and G(1, 4, 1.5, 6) and not G(3, 5, 4, 7), (3, 5): same((1 / 4) / 1, .25) and same(sh(1.5), sh(3) / 2) and not same(sh(6), 2 * sh(3), .1) and same(sh(6) / sh(3), 1.25),
         (3, 7): all(same(px(X) ** 2 / X, 24) for X in (1.5, 6)) and same(best(lambda X: px(X) ** 2 / X, .01, 50)[1], 3, .01) and same(px(1.5), 6) and same(px(6) ** 2 / 6, 2 * px(6) ** 2 / 12),
         (3, 9): all(same(E - r * ring3(1, 4.5), E / 2) for E, r in ((6, 2), (4.5, 1.5), (3, 1))) and same(best(pw(13.5, 4.5), 0, 50)[1], 4.5) and same(ring3(1, 0) * 13.5, 2 * ring3(1, 4.5) * 13.5) and same(3 + ring3(-1, 4.5), 3.83)}
WORDS = {(0, 1), (0, 5), (0, 8), (1, 9)}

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
print(f"class 12 physics Ch 3: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
