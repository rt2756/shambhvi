"""Recompute every numerical answer in class 12 physics Ch 4 (notes and tests).   .venv/bin/python tools/verify/class12_physics_4.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here fields are added up over short pieces of wire or thin rods of current (Biot-Savart), tracks are followed in small
steps of time from the force alone, torques are summed over the pieces of the loop, and unknown values are found by trying (root)."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "4.moving-charges-and-magnetism"
NOTES = open(os.path.join(ROOT, f"content/class12/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class12/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi, sin, cos, rad, deg = math.sqrt, math.pi, math.sin, math.cos, math.radians, math.degrees
e, me, mp, mu = 1.6e-19, 9.1e-31, 1.67e-27, 4e-7 * math.pi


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
    for _ in range(100): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def integ(f, a, b, n=4000): h = (b - a) / n; return sum(f(a + (i + .5) * h) for i in range(n)) * h
def cr(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def plus(a, b, k=1.): return tuple(x + k * y for x, y in zip(a, b))
def dt3(a, b): return sum(x * y for x, y in zip(a, b))
def size(a): return sqrt(dt3(a, a))
def pieces(pts, n):
    for a, b in zip(pts, pts[1:]):
        d = tuple((y - x) / n for x, y in zip(a, b))
        for i in range(n): yield tuple(x + (i + .5) * k for x, k in zip(a, d)), d
def field(I, pts, p, n=400):
    """Biot-Savart: sum over short pieces of the wire that runs along pts."""
    B = (0., 0., 0.)
    for m, d in pieces(pts, n): r = plus(p, m, -1); B = plus(B, cr(d, r), 1e-7 * I / size(r) ** 3)
    return B
def loop(I, R, p, N=1, n=600, t0=0, t1=360): return tuple(N * x for x in field(I, [(R * cos(rad(t0 + (t1 - t0) * i / n)), R * sin(rad(t0 + (t1 - t0) * i / n)), 0.) for i in range(n + 1)], p, 1))
def line(I, d):      # long wire: pieces that grow with the distance, both sides
    return 2 * integ(lambda t: 1e-7 * I * d * math.exp(t) * d / (d * d + (d * math.exp(t)) ** 2) ** 1.5, -12, 12)
def rods(cells, p):      # long thin rods (x, y, current) at right angles to the page
    B = [0., 0.]
    for x, y, I in cells: X, Y = p[0] - x, p[1] - y; k = 2e-7 * I / (X * X + Y * Y); B[0] -= k * Y; B[1] += k * X
    return B
def disc(I, a, b, n=60, m=180, j=None):      # a ring-shaped cross-section cut into thin rods
    out = []; A = pi * (b * b - a * a)
    for i in range(n):
        r1, r2 = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
        for k in range(m): t = 2 * pi * (k + .5) / m; out.append(((r1 + r2) / 2 * cos(t), (r1 + r2) / 2 * sin(t), (I / A if j is None else j) * pi * (r2 * r2 - r1 * r1) / m))
    return out
def fly(q, m, p, v, B, E=lambda p: (0., 0., 0.), dt=1e-10, stop=lambda t, p, v: False, nmax=400000):
    """Follow a charge in small steps (Runge-Kutta) until stop(t, p, v)."""
    a = lambda p, v: tuple(q / m * (x + y) for x, y in zip(E(p), cr(v, B(p)))); t = 0.
    for _ in range(nmax):
        k1 = a(p, v); v2 = plus(v, k1, dt / 2); k2 = a(plus(p, v, dt / 2), v2); v3 = plus(v, k2, dt / 2); k3 = a(plus(p, v2, dt / 2), v3); v4 = plus(v, k3, dt); k4 = a(plus(p, v3, dt), v4)
        p = tuple(x + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4) for x, a1, a2, a3, a4 in zip(p, v, v2, v3, v4)); v = tuple(x + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4) for x, a1, a2, a3, a4 in zip(v, k1, k2, k3, k4)); t += dt
        if stop(t, p, v): return t, p, v
    raise RuntimeError("never stopped")
const = lambda *B: (lambda p: B)
def turn(q, m, v, B, dt):      # radius and time of one turn from the track
    top = [0., False]
    def st(t, p, u): top[0] = max(top[0], abs(p[1])); top[1] = top[1] or u[1] * s < 0; return top[1] and u[1] * s >= 0
    s = 1 if cr((v, 0, 0), (0, 0, B))[1] * q > 0 else -1; t, p, u = fly(q, m, (0., 0., 0.), (v, 0., 0.), const(0, 0, B), dt=dt, stop=st); return top[0] / 2, t
def torque(I, pts, B, n=50):      # about the origin, piece by piece
    T = (0., 0., 0.)
    for m, d in pieces(pts, n): T = plus(T, cr(m, cr(d, B)), I)
    return T
def push(I, pts, B, n=2000):
    F = (0., 0., 0.)
    for m, d in pieces(pts, n): F = plus(F, cr(d, B(m)), I)
    return F
def par(*R): return 1 / sum(1 / x for x in R)
def best(f, a, b, n=100000): return max((f(a + (b - a) * i / n), a + (b - a) * i / n) for i in range(1, n))

X, Y, Z = (1., 0., 0.), (0., 1., 0.), (0., 0., 1.)
# ---- 4.2 to 4.4
ck(root(lambda B: push(2, [(0, 0, 0), (1.5, 0, 0)], const(0, 0, -B), 10)[1] - .2 * 9.8, 0, 9), .65, r"\mathbf{0.65\ T}")
says(cr(X, Y) == Z, r"$\hat x\times\hat y = \hat z$. So $\vec v\times\vec B$ points along $+z$."); r, T = turn(-e, 9e-31, 3e7, 6e-4, 1e-11); ck(r * 100, 28, r"\mathbf{28\ cm}"); ck(1 / T / 1e6, 17, r"\mathbf{17\ MHz}", .02); ck(.5 * 9e-31 * 9e14 / e / 1e3, 2.5, r"\mathbf{2.5\ keV}")
wav = [(x / 10, .3 * sin(x / 3), 0.) for x in range(31)]; F1, F2 = push(1, wav, const(.2, .3, -1), 5), push(1, [wav[0], wav[-1]], const(.2, .3, -1), 5); says(all(abs(a - b) < 1e-9 for a, b in zip(F1, F2)), r"\vec F = I\,\vec L\times\vec B"); says(size(push(1, wav + wav[:1], const(.2, .3, -1), 5)) < 1e-9, "the total force on a closed loop in a uniform field is zero")
ps, n1 = [cr(X, (0, 0, -1)), cr(tuple(-x for x in X), (0, 0, -1))], 0; says(ps[0][1] > 0, "$\\vec v\\times\\vec B$ points up. Particle 1 bends up, so it is **positive**")
E0, B0, v0 = (.3, -.5, .2), (.1, .4, -.6), (.7, .2, .5); mv = tuple(-x for x in v0); neg = lambda a: tuple(-x for x in a); says(size(plus(neg(cr(v0, B0)), cr(mv, B0), -1)) < 1e-12, r"For the positron $+e\,(-\vec v)\times\vec B$, the same"); says(abs(dt3(neg(E0), v0) - dt3(E0, mv)) < 1e-12, r"The same. (c) is **right**")
def gap(c):      # centres of the two circles, R = 1
    s = sqrt(1 - c * c); ph = (0, c, s); f = cr(ph, X); return size(plus(plus((0, 0, 1.5), f), neg(f), -1))
cc = root(lambda c: gap(c) - 2, -.9, .9); ck(cc, .375, r"\boldsymbol{\cos\theta<\tfrac38}", 1e-6); ck(deg(math.acos(cc)), 68, r"between about $68^\circ$ and $292^\circ$"); says(same(gap(.2) ** 2, 6.25 - 6 * .2), r"R^2(6.25-6\cos\theta)")
# ---- 4.5 to 4.8
ck(field(10, [(-.005, 0, 0), (.005, 0, 0)], (0, .5, 0))[2], 4e-8, r"\mathbf{4\times10^{-8}\ T}"); ck(1 / sqrt(1e-7 / 9e9), 3e8, r"\frac1{\left(3\times10^8\right)^2}")
B0 = loop(1, .1, (0, 0, 0))[2]; ck(loop(1, .1, (0, 0, .1))[2] / B0, .35, r"0.35 of the largest value"); says(same(loop(1, .1, (0, 0, .07))[2], mu * .01 / 2 / (.0049 + .01) ** 1.5), r"B = \frac{\mu_0 I R^2}{2\left(x^2+R^2\right)^{3/2}}")
b5 = loop(12, .02, (0, 0, 0), t0=180, t1=0)[2]; ck(-b5, 1.9e-4, r"\mathbf{1.9\times10^{-4}\ T}$, **into the page**"); says(loop(12, .02, (0, 0, 0), t0=180, t1=360)[2] > 0, "so the field points **out of the page**"); ck(loop(1, .1, (0, 0, 0), 100)[2], 6.28e-4, r"\mathbf{6.28\times10^{-4}\ T}", 1e-3)
says(same(line(5, .03), mu * 5 / 2 / pi / .03), r"B = \frac{\mu_0 I}{2\pi r}"); thick = disc(3., 0, .01); says(same(size(rods(thick, (.02, 0))), 2e-7 * 3 / .02, 5e-3), r"B = \dfrac{\mu_0I}{2\pi r}$, as for a thin wire"); says(same(size(rods(thick, (.005, 0))), 2e-7 * 3 * .005 / .01 ** 2, 2e-2), r"B = \frac{\mu_0 I}{2\pi a^2}\,r")
coil = lambda n, I, R, L, z: integ(lambda s: n * I * mu * R * R / 2 / (R * R + (s - z) ** 2) ** 1.5, 0, L); ck(coil(1000, 5, .01, .5, .25), 6.28e-3, r"\mathbf{6.28\times10^{-3}\ T}", 1e-3); ck(coil(1000, 5, .01, .5, 0) / coil(1000, 5, .01, .5, .25), .5, "is only half as large")
b1, b2 = line(4, .05), line(6, .05); ck(b1, 1.6e-5, r"1.6\times10^{-5}\ \text{T}$ and"); ck(b2 - b1, .8e-5, r"\mathbf{0.8\times10^{-5}\ T}"); ck(b2 + b1, 4e-5, r"\mathbf{4.0\times10^{-5}\ T}"); ck(root(lambda x: 4 / x - 6 / (10 - x), .1, 9.9), 4, r"x = \mathbf{4\ cm}")
q3 = [(cos(rad(3 * i)), sin(rad(3 * i)), 0.) for i in range(31)]; q3 += [(0., cos(rad(3 * i)), sin(rad(3 * i))) for i in range(1, 31)] + [(sin(rad(3 * i)), 0., cos(rad(3 * i))) for i in range(1, 31)]; B = field(1, q3, (0, 0, 0), 5); says(all(same(x, mu / 8, 2e-3) for x in B), r"\boldsymbol{\dfrac{\mu_0I}{8R}\left(\hat x+\hat y+\hat z\right)}"); says(same(size(B), sqrt(3) * mu / 8), r"\boldsymbol{\dfrac{\sqrt3\,\mu_0I}{8R}}")
says(same(integ(lambda z: mu / 2 / (z * z + 1) ** 1.5, -200, 200, 40000), mu, 1e-3), r"$S(\infty) = \boldsymbol{\mu_0I}$"); sq = [(.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0), (-.5, -.5, 0), (.5, -.5, 0)]; says(0 < field(1, sq, (0, 0, 5))[2] < loop(1, 1, (0, 0, 5))[2], "so less of it is missing beyond $L$. For **every** finite $L$")
pent = [(cos(rad(90 + 72 * i)), sin(rad(90 + 72 * i)), 1.) for i in range(5)]; says(size((*rods(pent, (0, 0)), 0)) < 1e-15, r"the sum is $\mathbf0$"); B = rods(pent[1:], (0, 0)); says(same(B[0], -2e-7) and abs(B[1]) < 1e-12, r"\boldsymbol{\dfrac{\mu_0I}{2\pi R}}$ **to the left**"); B = rods([(0, 1, -1)] + pent[1:], (0, 0)); says(same(B[0], -4e-7), r"\boldsymbol{\dfrac{\mu_0I}{\pi R}}$ **to the left**")
# ---- 4.9 to 4.11
f = cr((0, 0, 1), (*rods([(0, 0, 1.)], (1, 0)), 0)); says(f[0] < 0, "**Same direction: they attract. Opposite: they repel.**"); ck(-f[0], 2e-7, r"$2\times10^{-7}\ \text{N}$ per metre"); f = push(1, [(0, 0, 0), (-1, 0, 0)], const(0, 3e-5, 0), 1); ck(-f[2], 3e-5, r"\mathbf{3\times10^{-5}\ N\,m^{-1}}"); says(size(push(1, [(0, 0, 0), (0, 1, 0)], const(0, 3e-5, 0), 1)) == 0, "**no force**"); ck(3e-5 / 2e-7, 150, r"$150$ times")
def rect(a, b, th): n, u = (cos(th), sin(th), 0.), (-sin(th), cos(th), 0.); return [plus(tuple(s * a / 2 * x for x in u), Z, t * b / 2) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]
T = torque(3, rect(.2, .3, .7), (.5, 0, 0)); says(same(size(T), 3 * .06 * .5 * sin(.7)) and same(size(torque(3, rect(.2, .3, pi / 2), (.5, 0, 0))), 3 * .06 * .5), r"\vec\tau = \vec M\times\vec B")
ring = lambda R, th, n=360: [(R * cos(rad(i)) * -sin(th), R * cos(rad(i)) * cos(th), R * sin(rad(i))) for i in range(n + 1)]; ck(loop(3.2, .1, (0, 0, 0), 100)[2], 2e-3, r"\mathbf{2\times10^{-3}\ T}"); T = lambda th: 100 * size(torque(3.2, ring(.1, th), (2, 0, 0), 1)); ck(T(pi / 2) / 2, 10, r"\mathbf{10\ A\,m^2}", .01); ck(T(0) + 1, 1, r"\tau = \mathbf0$"); ck(T(pi / 2), 20, r"\mathbf{20\ N\,m}", .01); ck(sqrt(2 * integ(lambda t: T(pi / 2) * sin(t), 0, pi / 2) / .1), 20, r"\mathbf{20\ rad\,s^{-1}}", .01)
R = .01; M = pi * R * R; says(same(loop(1, R, (0, 0, 1))[2], 1e-7 * 2 * M, 2e-3), r"\frac{\mu_0}{4\pi}\,\frac{2M}{x^3}"); says(same(-loop(1, R, (1, 0, 0))[2], 1e-7 * M, 2e-3), r"\frac{\mu_0}{4\pi}\,\frac{M}{x^3}")
half = [(cos(rad(2 * i - 90)), sin(rad(2 * i - 90)), 0.) for i in range(91)]; other = [(0., cos(rad(2 * i)), sin(rad(2 * i))) for i in range(91)]
bent = [(-x, y, 0.) for x, y, z in half] + other[1:]      # flat half from -y to +y, then the upright half back to -y
def moment(pts):
    s = (0., 0., 0.)
    for a, b in zip(pts, pts[1:]): s = plus(s, cr(a, b), .5)
    return s
whole = loop(1, 1, (0, 0, 100))[2]; says(same(size(moment(bent)), pi / sqrt(2), 2e-3), r"\boldsymbol{\dfrac{M}{\sqrt2}}"); ck(size(field(1, bent, (0, 0, 300), 2)) / loop(1, 1, (0, 0, 300))[2], .56, r"about $0.56$ of the old value", .02)
says(same((e * 2e6 / (2 * pi * 5e-11) * pi * 25e-22) / (me * 2e6 * 5e-11), e / 2 / me), r"\dfrac ML = \dfrac{e}{2m}"); b = field(1, [(-50, 0, 0), (50, 0, 0)], (0, 0, 1), 4000); says(b[1] < 0 and size(cr(Y, b)) < 1e-15, "So the force at $O_2$ is **zero**")
f12 = cr(Y, tuple(1e-7 * x for x in cr(X, Y))); says(same(f12[0], 1e-7) and size(cr(X, cr(Y, neg(Y)))) == 0, "for **single pieces** the law **fails**"); ck(100 * root(lambda h: 25 * line(25, h) - 2.5e-3 * 9.8, 1e-4, 1), .51, r"\mathbf{0.51\ cm}")
F = push(4.9, [(.01, 0, 0), (0, 0, 0)], const(0, 0, -.2), 10); says(F[1] < 0, "the force points **down**, so mass must be **added**"); ck(-100 * F[1] / 9.8 * 1e3, 100, r"\mathbf{100\ g}")
u = 1 / sqrt(2); Bv = (0, -u, u); t = plus(cr((0, -.5, 0), cr(X, Bv)), cr((0, .5, 0), cr((.5, 0, 0), Bv))); says(same(size(t), 1 / (4 * sqrt(2))), r"\boldsymbol{\dfrac{V_0\,l\,d\,B}{4\sqrt2\,R}}")
poly = lambda n, a: size(moment([(a / 2 / sin(pi / n) * cos(2 * pi * i / n), a / 2 / sin(pi / n) * sin(2 * pi * i / n), 0.) for i in range(n + 1)])) * 12 / n; says(same(poly(3, 1), sqrt(3)), r"\boldsymbol{\sqrt3\,a^2\,\dfrac{V_0}R}"); says(same(poly(4, 1), 3), r"\boldsymbol{3\,a^2\,\dfrac{V_0}R}"); says(same(poly(6, 1), 3 * sqrt(3)), r"\boldsymbol{3\sqrt3\,a^2\,\dfrac{V_0}R}")
# ---- 4.12
ck(3 / 63, .048, r"\mathbf{0.048\ A}"); ck(3 / (3 + par(60, .02)), .99, r"\mathbf{0.99\ A}"); ck(3 / 3, 1.00, r"\mathbf{1.00\ A}")
R1 = root(lambda R: .001 * (10 + R) - 2, 0, 1e6); R2 = root(lambda R: .001 * (10 + R1 + R) - 20, 0, 1e6); R3 = root(lambda R: .001 * (10 + R1 + R2 + R) - 200, 0, 1e6); ck(R1, 1990, r"\mathbf{1990\ \Omega}", 1e-5); ck(R2 / 1e3, 18, r"\mathbf{18\ k\Omega}", 1e-5); ck(R3 / 1e3, 180, r"\mathbf{180\ k\Omega}", 1e-5)
S1, S2, S3 = 1., .1, .01111; gI = lambda I, a, b: I * b / (a + b); ck(S1, 1.0, r"S_1 = \mathbf{1.0\ \Omega}"); ck(S2, .10, r"S_2 = \mathbf{0.10\ \Omega}"); ck(S3, .011, r"\mathbf{0.011\ \Omega}", .02); says(all(same(gI(I, 10 + a, b), .001, 2e-3) for I, a, b in ((.01, 0, S1 + S2 + S3), (.1, S1, S2 + S3), (1, S1 + S2, S3))), r"the sum is $1.111\ \Omega$")
ck(.005 * 2000, 10, r"\mathbf{10\ V}"); ck(root(lambda R: .005 * (50 + R) - 25, 0, 1e5), 4950, r"\mathbf{4950\ \Omega}", 1e-5)
# ---- Going further
u0 = 1.66e-27; vs = root(lambda v: v * .2 - 6e4, 0, 1e7); r6, _ = turn(e, 6 * u0, vs, .25, 2e-9); r7, _ = turn(e, 7 * u0, vs, .25, 2e-9); ck(vs, 3.0e5, r"3.0\times10^5\ \text{m s}^{-1}$ for both"); ck(r6 * 100, 7.47, r"7.47\ \text{cm}"); ck(r7 * 100, 8.72, r"8.72\ \text{cm}"); ck(200 * (r7 - r6), 2.5, r"\mathbf{2.5\ cm}")
vm = root(lambda v: turn(e, mp, v, .4, 2e-10)[0] - .05, 1e5, 1e7); ck(vm, 1.9e6, r"\mathbf{1.9\times10^6\ m\,s^{-1}}"); t, p, v = fly(e, mp, (0., 0., 0.), (2 * vm, 0., 0.), const(0, 0, -.4), dt=1e-12, stop=lambda t, p, v: p[0] >= .05); ck(deg(math.atan2(v[1], v[0])), 30, r"\alpha = \mathbf{30^\circ}"); ck(t, 1.37e-8, r"\mathbf{1.37\times10^{-8}\ s}"); ck(.05 / 2 / vm, 1.30e-8, r"1.30\times10^{-8}\ \text s", 4e-3); ck(100 * (t / (.025 / vm) - 1), 5, "**5 % longer**", .08)
far_ = [0.]
def st(t, p, v): far_[0] = max(far_[0], sqrt(p[1] ** 2 + p[2] ** 2)); return t > 1e-9 and v[2] * v[2] < 1e18 and v[1] > 0 and sqrt(p[1] ** 2 + p[2] ** 2) < 3e-5
t, p, v = fly(-e, me, (0., 0., 0.), (2e7 * cos(rad(5)), 2e7 * sin(rad(5)), 0.), const(5e-3, 0, 0), dt=2e-12, stop=st); ck(p[0] * 100, 14, r"\mathbf{14\ cm}", .03); ck(far_[0] * 1e3, 4.0, r"\mathbf{4.0\ mm}", .0125)
def hop(E, B, dt=1e-10):
    top = [0., 0.]
    def st(t, p, v): top[:] = [p[1], size(v)] if p[1] > top[0] else top; return p[1] < top[0]
    fly(e, mp, (0., 0., 0.), (0., 0., 0.), const(0, 0, -B), const(0, E, 0), dt, st); return top
h = hop(2e4, .1); ck(h[0] * 100, 4.2, r"\mathbf{4.2\ cm}$, with the speed"); ck(h[1], 4.0e5, r"\mathbf{4.0\times10^5\ m\,s^{-1}}"); ck(root(lambda B: hop(2e4, B, 4e-10)[0] - .02, .05, .4), .144, r"\mathbf{0.144\ T}")
says(same(field(1, [(0, -.03, 0), (0, .07, 0)], (.05, 0, 0))[2], -1e-7 / .05 * (.07 / sqrt(.0074) + .03 / sqrt(.0034))), r"B = \frac{\mu_0I}{4\pi d}\left(\sin\varphi_1+\sin\varphi_2\right)"); rc = lambda a, b: [(a, -b, 0.), (a, b, 0.), (-a, b, 0.), (-a, -b, 0.), (a, -b, 0.)]
ck(field(5, rc(.04, .03), (0, 0, 0))[2], 8.3e-5, r"\mathbf{8.3\times10^{-5}\ T}"); ck(-field(5, [(-.04, .03, 0), (.04, .03, 0)], (0, 0, 0))[2], 2.67e-5, r"2.67\times10^{-5}\ \text T$ each"); ck(field(5, [(.04, -.03, 0), (.04, .03, 0)], (0, 0, 0))[2], 1.5e-5, r"1.5\times10^{-5}\ \text T$ each")
ar = [(.05 * cos(rad(i)), .05 * sin(rad(i)), 0.) for i in range(30, 151)] + [(.1 * cos(rad(i)), .1 * sin(rad(i)), 0.) for i in range(150, 391)]; ar += ar[:1]; ck(field(6, ar, (0, 0, 0), 4)[2], 5.0e-5, r"\mathbf{5.0\times10^{-5}\ T}"); ck(6 * size(moment(ar)), .14, r"\mathbf{0.14\ A\,m^2}")
j = 64 / (pi * 32e-4); ck(j, 6.37e3, r"6.37\times10^3\ \text{A m}^{-2}"); N_, body = 300, []; hh = .12 / N_
for i in range(N_):
    for k in range(N_):
        x, y = -.06 + (i + .5) * hh, -.06 + (k + .5) * hh
        if x * x + y * y < .0036 and (x - .03) ** 2 + y * y > 4e-4: body.append((x, y, j * hh * hh))
for q in ((.03, 0), (.04, .008), (.018, -.006)): B = rods(body, q); ck(B[1], 1.2e-4, r"\mathbf{1.2\times10^{-4}\ T}$, at right angles", .02); says(abs(B[0]) < 3e-6, "**The field in the hole is the same everywhere.**")
smooth = lambda x: rods([c for c in body if (c[0] - x) ** 2 + c[1] ** 2 > 2e-6], (x, 0))[1]; ck(-100 * root(smooth, -.02 + 1e-6, -.002), 1.0, r"x = \mathbf{1.0\ cm}", .03)
Bw = lambda I: (lambda p: (0, 0, -2e-7 * I / p[0])); lw = lambda x: [(x, 0, 0), (x, .15, 0), (x + .04, .15, 0), (x + .04, 0, 0), (x, 0, 0)]; F0 = push(5, lw(.02), Bw(20))[0]; ck(-F0, 1.0e-4, r"\mathbf{1.0\times10^{-4}\ N}$ **towards the wire**"); ck(100 * root(lambda x: push(5, lw(x), Bw(20))[0] - F0 / 8, .02, .5), 8, r"x = \mathbf{8\ cm}")
s_, c_, W = .6, .8, .2 * 9.8; slack = lambda I, sg: (.4 * I * c_ - W * s_) * sg + .25 * (W * c_ + .4 * I * s_); ck(root(lambda I: slack(I, 1), 0, 20), 2.1, r"I = \mathbf{2.1\ A}"); ck(root(lambda I: slack(I, -1), 0, 20), 6.0, r"I = \mathbf{6.0\ A}")
sg = 2e-6 / (pi * (.0064 - .0036)); dI = lambda r: sg * 2 * pi * r * 300 / 2 / pi; ck(integ(lambda r: dI(r) * pi * r * r, .06, .08), 1.5e-6, r"\mathbf{1.5\times10^{-6}\ A\,m^2}"); ck(integ(lambda r: dI(r) * loop(1, .1, (0, 0, 0), n=300)[2] * .1 / r, .06, .08, 200), 8.6e-10, r"\mathbf{8.6\times10^{-10}\ T}")
# ---- JEE practice
wz = lambda x, Ib: rods([(0., 0., 8.), (.12, 0., Ib)], (x, 0.))[1]; Ib = root(lambda I: wz(.16, I), -9, 9); ck(Ib, -2.0, r"$I_b = \mathbf{2.0\ A}$"); says(Ib < 0, "must carry its current **opposite** to a"); ck(100 * root(lambda x: wz(x, -Ib), .02, .11), 9.6, r"$x = \mathbf{9.6\ cm}$ from a"); ck(8 * abs(rods([(.12, 0., Ib)], (0., 0.))[1]), 2.7e-5, r"\mathbf{2.7\times10^{-5}\ N\,m^{-1}}"); says(cr((0, 0, 8.), (*rods([(.12, 0., Ib)], (0., 0.))[:2], 0.))[0] < 0, "In (a) the wires **repel**")
for a, tt, s in ((30, 5.5e-8, r"\mathbf{5.5\times10^{-8}\ s}"), (150, 2.7e-7, r"\mathbf{2.7\times10^{-7}\ s}")): t, p, v = fly(e, mp, (0., 0., 0.), (1e6 * cos(rad(a)), 1e6 * sin(rad(a)), 0.), const(0, 0, .2), dt=1e-11, stop=lambda t, p, v: p[1] <= 0); ck(t, tt, s); ck(p[0] * 100, 5.2, r"\mathbf{5.2\ cm}$ from the entrance", .02)
cx = disc(10, 0, .001, 60, 240) + disc(-10, .004, .005, 60, 240); ring_B = lambda r: abs(integ(lambda t: rods(cx, (r * cos(t), r * sin(t)))[1] * cos(t) - rods(cx, (r * cos(t), r * sin(t)))[0] * sin(t), 0, pi / 120, 5) / (pi / 120))
ck(ring_B(.0005), 1.0e-3, r"I_{\text{in}} = 2.5\ \text A$. $B = \mathbf{1.0\times10^{-3}\ T}", .05); ck(ring_B(.002), 1.0e-3, r"I_{\text{in}} = 10\ \text A$. $B = \mathbf{1.0\times10^{-3}\ T}"); ck(2e-7 * (10 - 10 * integ(lambda r: 2 * pi * r, .004, .0045) / (pi * 9e-6)) / .0045, 2.3e-4, r"\mathbf{2.3\times10^{-4}\ T}", .025); says(ring_B(.006) < 1e-6, "so $B = \\mathbf0$")
hx = [(.1 * cos(rad(60 * i)), .1 * sin(rad(60 * i)), 0.) for i in range(7)]; ck(field(5, hx, (0, 0, 0))[2], 3.5e-5, r"\mathbf{3.5\times10^{-5}\ T}"); ck(loop(5, .1, (0, 0, 0))[2], 3.1e-5, r"\mathbf{3.1\times10^{-5}\ T}")
S = root(lambda S: 5 * S / (30 + S) - .01, 0, 9); ck(S, .060, r"\mathbf{0.060\ \Omega}"); ck(root(lambda R: 10 / (30 + R) - .01, 1, 1e5), 970, r"\mathbf{970\ \Omega}", 1e-4); ck(2 * S / (30 + S) * 1e3 * 5, 20, r"$\dfrac25\times50 = \mathbf{20}$")
def fr(th, mc, arm): a = .2; pt = [(0, 0, 0), (a * sin(th), 0, -a * cos(th)), (a * sin(th), a, -a * cos(th)), (0, a, 0)]; return abs(torque(3, pt + pt[:1], (0, 0, .1))[1]) - (.04 * .1 + mc * arm) * 9.8 * sin(th)
mc = root(lambda m: fr(math.atan(.2), m, .2), 0, 1); ck(mc * 1e3, 11, r"\mathbf{11\ g}", .04); ck(math.tan(root(lambda t: fr(t, mc, .1), .01, 1.5)), .24, r"\mathbf{0.24}$. The frame swings"); t, p, v = fly(e, mp, (0., 0., 0.), (1e5, 0., 0.), const(0, 0, .1), const(0, 0, 1e3), 1e-9, lambda t, p, v: size(v) >= 2e5); ck(t / turn(e, mp, 1e5, .1, 1e-9)[1], 2.8, r"\mathbf{2.8}$"); 
seg = push(8, [(.6 / 2 / pi * cos(rad(i)), .6 / 2 / pi * sin(rad(i)), 0.) for i in range(181)], const(0, 0, .5), 1); ck(size(seg) / 2, .38, r"\mathbf{0.38\ N}")
def plate(y): return integ(lambda s: mu * 1e6 / 2 * (1 if s < y else -1), -.002, .002, 40000)      # thin sheets, each mu0 K / 2 on both sides
ck(plate(.001), 1.3e-3, r"\mathbf{1.3\times10^{-3}\ T}", .035); ck(plate(.01), 2.5e-3, r"\mathbf{2.5\times10^{-3}\ T}")
cp = [(1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1), (1, 0, 1), (1, 0, 0)]; cp = [tuple(.1 * x for x in q) for q in cp]; M = tuple(2 * x for x in moment(cp)); says(all(same(x, .02) for x in M), r"\vec M = Ia^2(\hat x+\hat y+\hat z)"); ck(size(M), .035, r"\mathbf{0.035\ A\,m^2}"); ck(size(torque(2, cp, (.3, 0, 0))), 8.5e-3, r"\mathbf{8.5\times10^{-3}\ N\,m}")
Kr = lambda R: .5 * mp * root(lambda v: turn(e, mp, v, 1.2, 2e-10)[0] - R, 1e5, 9e7) ** 2 / e / 1e6; k1, k2 = Kr(.15), Kr(.1); ck(k1, 1.55, r"1.55\ \text{MeV}"); ck(k2, .69, r"0.69\ \text{MeV}"); ck(k1 - k2, .86, r"\mathbf{0.86\ MeV}")
def lay(v0, Bs): t, p, v = fly(e, mp, (0., 0., 0.), (v0, 0., 0.), lambda p: (0, 0, -Bs[min(2, max(0, int(p[0] / .01)))]), dt=2e-11, stop=lambda t, p, v: p[0] >= .03 or v[0] <= 0); return p, v
lo, hi = 2e5, 2e6
while hi - lo > 200: md = (lo + hi) / 2; lo, hi = (lo, md) if lay(md, (.1, .2, .3))[0][0] >= .03 else (md, hi)
ck(hi, 5.7e5, r"v = \mathbf{5.7\times10^5\ m\,s^{-1}}", .012)
for Bs, sh, sn in (((.1, .2, .3), 6.2, r"in place of $6.2\ \text{mm}$"), ((.3, .2, .1), 10, r"$10\ \text{mm}$ in place of")): p, v = lay(2 * hi, Bs); ck(deg(math.atan2(v[1], v[0])), 30, r"$\alpha = \mathbf{30^\circ}$", .012); ck(p[1] * 1e3, sh, sn, .02)
# ---- exercises
ck(loop(.4, .08, (0, 0, 0), 100)[2], 3.1e-4, r"\mathbf{3.1\times10^{-4}\ T}"); ck(line(35, .2), 3.5e-5, r"\mathbf{3.5\times10^{-5}\ T}"); ck(line(50, 2.5), 4e-6, r"\mathbf{4\times10^{-6}\ T}"); says(cr(neg(Y), X)[2] > 0, "**straight up**"); ck(line(90, 1.5), 1.2e-5, r"\mathbf{1.2\times10^{-5}\ T}"); says(cr(neg(X), neg(Z))[1] < 0, "points **south**")
ck(size(push(8, [(0, 0, 0), (cos(rad(30)), sin(rad(30)), 0)], const(.15, 0, 0), 1)), .6, r"\mathbf{0.6\ N\,m^{-1}}"); ck(size(push(10, [(0, 0, 0), (0, .03, 0)], const(.27, 0, 0), 1)), 8.1e-2, r"\mathbf{8.1\times10^{-2}\ N}"); ck(8 * .1 * line(5, .04), 2e-5, r"\mathbf{2\times10^{-5}\ N}"); ck(coil(2500, 8, .009, .8, .4), 2.5e-2, r"\mathbf{2.5\times10^{-2}\ T}")
ck(20 * size(torque(12, rect(.1, .1, rad(30)), (.8, 0, 0))), .96, r"\mathbf{0.96\ N\,m}"); q = 42 * 1.8 * .5 / (30 * 3.6 * .25); ck(q, 1.4, r"\mathbf{1.4}"); ck(q * 10 / 14, 1, r"\dfrac{10}{14} = \mathbf{1}"); r, T = turn(-e, me, 4.8e6, 6.5e-4, 1e-11); ck(r * 100, 4.2, r"\mathbf{4.2\ cm}"); ck(1 / T / 1e6, 18, r"\mathbf{18\ MHz}", .02); ck(30 * size(torque(6, ring(.08, rad(60)), (1, 0, 0), 1)), 3.1, r"\mathbf{3.1\ N\,m}")
# ---- tests
def side(px, py, a, b, n=20000):      # sum of B.dl along the straight line a -> b beside a wire at (px, py), per ampere
    s = 0.
    for i in range(n): x, y = a[0] + (b[0] - a[0]) * (i + .5) / n, a[1] + (b[1] - a[1]) * (i + .5) / n; B = rods([(px, py, 1.)], (x, y)); s += (B[0] * (b[0] - a[0]) + B[1] * (b[1] - a[1])) / n
    return s
def leave(r):      # square region 10 x 10, entrance (0, 5), circle of radius r bending up: which side does the track cross first
    for i in range(1, 200000):
        t = pi * i / 100000; x, y = r * sin(t), 5 + r - r * cos(t)
        if x < 0: return "left"
        if y > 10: return "top"
        if x > 10: return "right"
def edge_r(a, b, first):      # radius at which the exit side changes
    for _ in range(40): m = (a + b) / 2; a, b = (m, b) if leave(m) == first else (a, m)
    return (a + b) / 2
def chic(v):      # sideways shift behind two strips of opposite field
    t, p, u = fly(e, mp, (0., 0., 0.), (v, 0., 0.), lambda p: (0, 0, -.3 if p[0] < .05 else .3), dt=2e-11, stop=lambda t, p, u: p[0] >= .1); return p[1]
def drop(th0, dt=1e-4):      # loop let go at th0, unit moment, field and inertia: speeds and angles
    th, w, out = th0, 0., []
    while th > 0: w += sin(th) * dt; th -= w * dt; out.append((w, th))
    top = max(x[0] for x in out); return next(a for w, a in out if w >= top / 2)
tri = [(.12 / sqrt(3) * cos(rad(90 + 120 * i)), .12 / sqrt(3) * sin(rad(90 + 120 * i)), 0.) for i in range(4)]
zig = [(.01 * x, .01 * y, 0.) for x, y in ((0, 0), (2, 0), (2, 3), (5, 3), (5, 1), (8, 1), (8, 6))]
mark = lambda G, S, R, E: E / (R + (par(G, S) if S else G)) * ((S / (G + S)) if S else 1)
def rail():      # small steps of time: pushed for 2 m, then the current is reversed
    x = v = 0.; dt = 1e-5
    while x < 2: v += (3 - .5) / .25 * dt; x += v * dt
    while v > 0: v -= (3 + .5) / .25 * dt; x += v * dt
    return x - 2
def swing(v, L, g=10., dt=1e-5):
    th, w = 0., v / L
    while w > 0: w -= g / L * sin(th) * dt; th += w * dt
    return deg(th)
ve = root(lambda v: .5 * me * v * v - e * 1000, 0, 1e9); one = turn(-e, me, ve, 1e-3, 2e-12)[1] * 1e-3      # time of one turn times field
r1, r2 = edge_r(.5, 6, "left"), edge_r(6, 40, "top"); jp = root(lambda j: 2e-7 * sum(c[2] for c in disc(0, .003, .005, j=j)) / .005 - .8e-3, 0, 1e9)
Rm = 9.6e-7 * .04 / (.025 * .1); Fp = push(200, [(0, 0, 0), (.04, 0, 0)], const(0, 0, -.5), 4)[1]
vout = lambda x: sqrt(max(0, 2 * (x * Fp / 1e-3 - 13600 * 9.8 * .03) / 13600))      # speed at the open end if the pump gives x times the pressure of 200 A
WANT = {(0, 2): 1e3 * coil(1 / .0005, .6, .01, 4, 2), (0, 4): 8 * turn(e, mp, 3e5, .2, 2e-10)[1] / turn(e, mp, 1e5, .1, 2e-10)[1], (0, 6): 100 * root(lambda d: line(1, d) / line(1, .03) - 15 / 40, .01, 1), (0, 7): size(push(4, zig, const(0, 0, -.25), 3)),
        (0, 9): 1e3 * root(lambda m: 50 * size(torque(2, rect(.02, .02, pi / 2), (.3, 0, 0))) - m * 9.8 * .005, 0, 9),
        (1, 1): 1.2 / (6e5 * cos(rad(70))) / turn(e, mp, 6e5 * sin(rad(70)), .04, 2e-10)[1], (1, 2): 1e3 * coil(1500, root(lambda I: coil(1000, 2, .01, 4, 2) - coil(1500, I, .02, 4, 2), 0, 9), .02, 4, 2), (1, 3): root(lambda y: 6 / y - 8 / 12, .1, 99),
        (1, 4): root(lambda h: 1 / (6 + h) - integ(lambda r: 2 * r / 36, 0, 4) / 4, 1, 9), (1, 6): 27 * mark(40, 5, 1e9, 1) / mark(40, 10, 1e9, 1), (1, 7): 100 * (root(lambda x: 30 * x - 1 - .6, -9, 9) - root(lambda x: 30 * x - 1 + .6, -9, 9)), (1, 8): 100 * 2 * loop(1, .06, (0, 0, .08))[2] / loop(1, .06, (0, 0, 0))[2],
        (2, 0): r2 / r1, (2, 1): root(lambda m: sqrt(m) / sqrt(20) - 12.59 / 12, 1, 99), (2, 2): field(3, tri, (0, 0, 0))[2] / loop(1, .05, (0, 0, 0))[2], (2, 3): root(lambda c: integ(lambda x: 1 / x, 5, c) - integ(lambda x: 1 / x, c, 15), 5.1, 14.9), (2, 4): 33 * mark(100, 25, 200, 1) / mark(100, None, 200, 1),
        (2, 6): deg(drop(rad(60))), (2, 8): jp / 1e6, (2, 9): rail(),
        (3, 0): 200 * root(lambda x: .5 * 13600 * vout(x) ** 2 - .5 * 13600 * .64, 1, 9), (3, 1): 100 * root(lambda h: 13600 * 9.8 * h - .012 / Rm / 200 * Fp / 1e-3, 0, 9), (3, 2): 100 * Fp * 2 / (Fp * 2 + 200 ** 2 * Rm), (3, 4): 2 * one / (.4 / ve) / (4e-7 * pi * 1000), (3, 6): swing(root(lambda v: .02 * v - integ(lambda t: .5 * .2 * 100 * math.exp(-t / .004), 0, .08), 0, 99), .4),
        (3, 7): root(lambda v: chic(v) - .02, 2.5e6, 9e6) / 1e6, (3, 8): 1e6 * 10 * side(.02, .02, (0, 0), (.10, 0))}
far1 = lambda x: 2e-7 / x; force = lambda x, s: s * (far1(x + 1e-4) - far1(x - 1e-4)) / 2e-4      # force away from the wire on a moment along (s = 1) or against the field
sens = lambda N, a, k, q: (N * a * a / k, N * a * a / k / (N * a / q)); base = sens(1, 1, 1, 1); fac = lambda *x: tuple(round(u / v, 6) for u, v in zip(sens(*x), base))
def hop2(m, E, B):
    top = [0., 0., 0.]
    def st(t, p, v): top[:] = [max(top[0], p[1]), max(top[1], size(v)), t]; return t > 1e-8 and v[1] >= 0 and p[1] < top[0] / 2
    fly(e, m, (0., 0., 0.), (0., 0., 0.), const(0, 0, -B), const(0, E, 0), 4e-10, st); return top
a0, aB, aE, aD = hop2(mp, 1e4, .1), hop2(mp, 1e4, .05), hop2(mp, 2e4, .1), hop2(2 * mp, 1e4, .1)
W = rods([(0, 0, 1.)], (-1., 0))      # field west of a wire with an upward current (x east, y north)
FACTS = {(0, 0): cr(X, neg(Z)) == (0., 1., 0.), (0, 3): loop(-1, .1, (0, 0, .1))[2] < 0 and loop(-1, .1, (0, 0, -.1))[2] < 0, (1, 0): cr(X, neg(Z))[1] * 1.5 > 1, (1, 9): push(1, [(0, 0, 0), (0, 0, 1)], lambda p: (*rods([(.02 * cos(t / 10), .02 * sin(t / 10), 1.) for t in range(1, 62)], (.02, 0)), 0), 1)[0] < 0,
         (2, 5): turn(e, mp, 1e5, .1, 2e-10)[0] < turn(e, mp, 2e5, .1, 2e-10)[0] and same(turn(e, mp, 1e5, .1, 2e-10)[1], turn(e, mp, 2e5, .1, 2e-10)[1], .01), (2, 7): W[1] < 0 and same(line(12, .08), 3e-5),
         (3, 3): force(.05, 1) < 0 < force(.05, -1) and same(force(.1, 1) / force(.05, 1), .25), (3, 5): (fac(2, .5, 1, 1), fac(2, 1, 1, .5), fac(1, 2, 1, 4), fac(.5, 1, 2, 1)) == ((.5, .5), (2, .5), (4, 8), (.25, .5)),
         (3, 9): same(aB[0] / a0[0], 4, .01) and same(aE[1] / a0[1], 2, .01) and same(aD[0] / a0[0], 2, .01) and same(aD[1], a0[1], .01) and same(aE[2], a0[2], .02)}
WORDS = {(0, 1), (0, 5), (0, 8), (1, 5)}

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
print(f"class 12 physics Ch 4: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
