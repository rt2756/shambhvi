"""Recompute every numerical answer in class 11 physics Ch 7 (notes and tests).   .venv/bin/python tools/verify/class11_physics_7.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The routes differ
from those in the notes: orbits are stepped in time from F = GMm/r^2 (fly()), shells, spheres, rings and rods are clouds of small masses whose
pulls and potentials are added up, speeds and times come from integrating the force, and letters are tested with odd numbers."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "7.gravitation"
NOTES = open(os.path.join(ROOT, f"content/class11/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class11/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
count, bad = 0, []
sqrt, pi, hyp = math.sqrt, math.pi, math.hypot
sin, cos, tan = (lambda a: math.sin(math.radians(a))), (lambda a: math.cos(math.radians(a))), (lambda a: math.tan(math.radians(a)))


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


def lin(*rows): M = np.array(rows, float); return np.linalg.solve(M[:, :-1], M[:, -1])
def same(a, b, tol=2e-3): return abs(a - b) <= tol * max(abs(b), 1e-12)
def root(f, a, b):
    fa = f(a); assert fa * f(b) <= 0, "no sign change"
    for _ in range(90): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def integ(f, a, b, n=20000): h = (b - a) / n; return sum(f(a + (i + .5) * h) for i in range(n)) * h
def d(f, t, h=1e-5): return (f(t + h) - f(t - h)) / (2 * h)
G, ME, RE, g, YR, DAY = 6.67e-11, 6.0e24, 6.4e6, 9.8, 365 * 86400., 86400.
def grid(n): return (np.arange(n) + .5) / n * 2 - 1
def shell(n=400, m=120): z = grid(n); r = np.sqrt(1 - z * z); t = (np.arange(m) + .5) * 2 * pi / m; return np.stack([np.outer(r, np.cos(t)).ravel(), np.outer(r, np.sin(t)).ravel(), np.repeat(z, m)], 1)
def ring(n=2000): t = np.arange(n) * 2 * pi / n; return np.stack([0 * t, np.cos(t), np.sin(t)], 1)
def ball(n=101): x, y, z = np.meshgrid(grid(n), grid(n), grid(n)); k = x ** 2 + y ** 2 + z ** 2 < 1; return np.stack([x[k], y[k], z[k]], 1)
def field(c, p): e = c - np.array(p, float); return (e / (np.linalg.norm(e, axis=1) ** 3)[:, None]).mean(0)          # unit mass, G = 1
def pot(c, p): return -float(np.mean(1 / np.linalg.norm(c - np.array(p, float), axis=1)))
S_, RI, B_ = shell(), ring(), ball()
def accel(p, GM): r = hyp(*p); return -GM * p[0] / r ** 3, -GM * p[1] / r ** 3
def fly(x, y, vx, vy, stop, GM=1., dt=2e-4, tmax=200):
    """Orbit by the leapfrog rule until stop(t, x, y, vx, vy); returns the state and the list of distances."""
    t, rs = 0., []; ax, ay = accel((x, y), GM)
    while t < tmax:
        vx += ax * dt / 2; vy += ay * dt / 2; x += vx * dt; y += vy * dt; ax, ay = accel((x, y), GM); vx += ax * dt / 2; vy += ay * dt / 2; t += dt; rs.append(hyp(x, y))
        if stop(t, x, y, vx, vy): break
    return t, x, y, vx, vy, rs
def lap():
    """Stop rule: back at the positive x-axis after a full turn."""
    low = []
    def stop(t, x, y, vx, vy):
        if y < 0: low.append(1)
        return bool(low) and y > 0
    return stop
def holed(c, b): return B_[np.linalg.norm(B_ - np.array(c), axis=1) > b]
def left(p, c=(.5, 0, 0), b=.5): H = holed(c, b); return field(H, p) * len(H) / len(B_)      # pull of a ball (mass 1, R = 1) with a hole
def turn(x, y, vx, vy): return x * vx + y * vy
def period(r): return 2 * pi * sqrt(r ** 3 / (G * ME))
def gin(r, M=ME, R=RE): return G * M * r / R ** 3 if r < R else G * M / r ** 2
def fall(v2, a, b, f): return sqrt(v2 + 2 * integ(f, b, a))                         # speed at b after falling from a, by adding up f dr


def drop():      # time to fall together from D = 1, G(m1 + m2) = 1, by stepping
    r, v, t, dt = 1., 0., 0., 1e-6
    while r > 1e-3: v += dt / r ** 2; r -= v * dt; t += dt
    return t / (2 * pi)


# ---- 7.2 and 7.3
t, x, y, vx, vy, rs = fly(1, 0, 0, 1.2, lambda t, x, y, vx, vy: t > .5 and turn(x, y, vx, vy) < 0); says(same(abs(x) * abs(vy), 1.2) and abs(vy) < 1.2, r"\boldsymbol{v_A = \dfrac{r_P}{r_A}v_P}")
Th = t; tb = fly(1, 0, 0, 1.2, lambda t, x, y, vx, vy: x < 1 - (1 + rs[-1]) / 2)[0]; says(Th - tb > tb, "So **$BAC$ takes longer** than $CPB$")
for a, T, s in ((5.79, .24, "2.97"), (10.8, .615, "3.00"), (15.0, 1, "2.96"), (22.8, 1.88, "2.98"), (77.8, 11.9, "3.01"), (143, 29.5, "2.98"), (287, 84, "2.98"), (450, 165, "2.99")): ck(T * T / (a * 1e10) ** 3 * 1e34, float(s), f"| ${a}$ | ${T}$ | ${s}$ |" if a != 15.0 else "| $15.0$ | $1$ | $2.96$ |", .003)
ck(sqrt(1 - .0167 ** 2), .99986, "= 0.99986"); am = (2 * pi / (27.3 * DAY)) ** 2 * 3.84e8; ck(am, 2.7e-3, r"2.7\times10^{-3}\ \text{m s}^{-2}"); ck(9.8 / am, 3600, "about $3600$ times", .005); ck(3.84e8 / 6.4e6, 60, "= 60$ times")
ck(G * 2500, 1.7e-7, r"1.7\times10^{-7}\ \text{N}"); says(G * 2500 < .02e-6 * 9.8, "less than $0.02$ milligrams")
def pulls(p, masses): return np.sum([m * (np.array(q, float) - p) / np.linalg.norm(np.array(q, float) - p) ** 3 for m, q in masses], 0)
tri = [(cos(a), sin(a)) for a in (90, 210, 330)]; says(np.allclose(2 * pulls((0, 0), [(1, q) for q in tri]), 0), "The force is **zero**"); says(np.allclose(2 * pulls((0, 0), [(2, tri[0]), (1, tri[1]), (1, tri[2])]), (0, 2)), r"$\boldsymbol{2Gm^2}$, **towards $A$**")
says(same(np.linalg.norm(field(S_, (1.7, .4, .3))), 1 / (1.7 ** 2 + .25), 3e-3) and np.linalg.norm(field(S_, (.3, .4, .1))) < 4e-3, "the force is **zero**, at every point")
p = pulls((1, 0), [(2, (0, 0)), (1, (3, 0))]); says(same(abs(pulls((1, 0), [(2, (0, 0))])[0] / pulls((1, 0), [(1, (3, 0))])[0]), 8) and p[0] < 0, "pulls $8$ times as hard")
hx = [(cos(60 * k), sin(60 * k)) for k in range(6)]; ck(np.linalg.norm(pulls(hx[0], [(1, q) for q in hx[1:]])), 1.83, r"\approx 1.83\,\dfrac{Gm^2}{l^2}"); ck(1.25 + 1 / sqrt(3), 1.83, r"\left(1+\dfrac{1}{4}+\dfrac{1}{\sqrt{3}}\right)")
v5 = sqrt(2 * 5 / 6); t, *_, rs = fly(1, 0, 0, v5, lambda t, x, y, vx, vy: t > .5 and turn(x, y, vx, vy) < 0); ck(rs[-1], 5, r"\dfrac{5.0}{1.0} = \mathbf{5}", 3e-3); ck(2 * t / (2 * pi) / 1.5 ** 1.5, 2.83, r"\sqrt{8} = \mathbf{2.83\ years}")

# ---- 7.5 and 7.6
M = root(lambda M: G * M / RE ** 2 - 9.8, 1e20, 1e30); ck(M, 6.0e24, r"\mathbf{6.0\times10^{24}\ kg}", .004); ck(M / (4 / 3 * pi * RE ** 3), 5.5e3, r"\mathbf{5.5\times10^3\ kg\,m^{-3}}")
gh = lambda h: 9.8 / (1 + h / 6400) ** 2; ck(gh(320), 8.89, r"\mathbf{8.89\ m\,s^{-2}}"); ck(9.8 - 320 * -d(gh, 0), 8.82, "= 8.82$"); ck(9.8 * (6080 / 6400) ** 3 / (6080 / 6400) ** 2, 9.31, r"\mathbf{9.31\ m\,s^{-2}}"); ck(gh(6400), 2.45, r"\mathbf{2.45\ m\,s^{-2}}"); ck(9.8 * (1 - 2), -9.8, "would give $-9.8$"); ck(gh(3200) / 9.8, 4 / 9, r"\tfrac{4}{9}g", 1e-6)
says(same(np.linalg.norm(field(B_, (1.6, 0, 0))), 1 / 1.6 ** 2, 5e-3) and same(np.linalg.norm(field(B_, (.505, .01, 0))), .505, .02), "Inside a uniform sphere the pull is proportional to the distance")
ck(root(lambda h: 9.8 - gh(h) - .098, 0, 100), 32, r"\mathbf{32\ km}", .01); ck(.01 * 6400, 64, r"\mathbf{64\ km}"); ck(9.8 * .1 / .25, 3.9, r"\mathbf{3.9\ m\,s^{-2}}"); ck(9.8 * .5 / (9.8 * .4), 1.25, r"\mathbf{1.25\ m}")

# ---- 7.7 and 7.8
h = .37; says(same(integ(lambda r: 1 / r ** 2, 1, 1 + h), h / (1 + h)), r"\dfrac{mgh}{1+\dfrac{h}{R_E}}")
sq = [(0, 0), (1, 0), (1, 1), (0, 1)]; U4 = -sum(1 / hyp(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(sq) for b in sq[:i]); ck(U4, -5.41, r"\boldsymbol{-5.41\,\dfrac{Gm^2}{l}}"); ck(-sum(1 / hyp(a[0] - .5, a[1] - .5) for a in sq), -4 * sqrt(2), r"\boldsymbol{-4\sqrt{2}\,\dfrac{Gm}{l}}", 1e-6)
ve = sqrt(2 * 9.8 * RE ** 2 * integ(lambda u: 1., 0, 1 / RE, 100)); ck(ve, 11.2e3, r"= \mathbf{11.2\ km\,s^{-1}}")
N = root(lambda x: 1 / x ** 2 - 4 / (6 - x) ** 2, 1, 5); ck(N, 2, "so $r = 2R$", 1e-6); net = lambda x: 1 / x ** 2 - 4 / (6 - x) ** 2; v0 = sqrt(2 * integ(net, 1, N)); ck(v0, sqrt(3 / 5), r"\boldsymbol{v = \sqrt{\dfrac{3GM}{5R}}}", 1e-5); v1 = sqrt(v0 ** 2 - 2 * integ(net, 1, 5)); ck(v1, sqrt(27 / 5), r"\boldsymbol{v' = \sqrt{\dfrac{27GM}{5R}}}", 1e-5); ck(v1 / v0, 3, "which is $3$ times the starting speed", 1e-4)

# ---- 7.9 and 7.10
ck(sqrt(g * RE), 7.9e3, r"= 7.9\ \text{km s}^{-1}"); T0 = 2 * pi * sqrt(RE / g); ck(T0, 5080, r"5080\ \text{s}$, about $85$ minutes", .001); ck(T0 / 60, 85, "about $85$ minutes", .006)
t = fly(1, 0, 0, 1, lap())[0]; ck(t, 2 * pi, r"T = \dfrac{2\pi r}{v} = 2\pi\sqrt{\dfrac{r^3}{GM_E}}", 1e-3)
Tp = (7 * 60 + 39) * 60; ck(Tp, 27540, r"27\,540\ \text{s}", 1e-9); ck((2 * pi / Tp) ** 2 * 9.4e6 ** 3 / G, 6.5e23, r"\mathbf{6.5\times10^{23}\ kg}"); ck(365 * sqrt(1.52 ** 3), 684, r"\mathbf{684}$ **days**", .001)
ck(9.81 * 6.37e6 ** 2 / G, 5.97e24, r"\mathbf{5.97\times10^{24}\ kg}"); Tm = 27.3 * DAY; ck((2 * pi / Tm) ** 2 * 3.84e8 ** 3 / G, 6.02e24, r"\mathbf{6.02\times10^{24}\ kg}"); ck(Tm, 2.36e6, r"2.36\times10^6\ \text{s}")
k = 1e-13 / DAY ** 2 * 1e9; ck(k, 1.34e-14, r"1.34\times10^{-14}\ \text{day}^2\,\text{km}^{-3}"); ck(1.34e-14 * 3.84e5 ** 3, 759, "= 759$", .001); ck(sqrt(1e-13 * 3.84e8 ** 3) / DAY, 27.5, r"\mathbf{27.5}$ **days**"); ck(4 * pi ** 2 / G / ME, .99e-13, r"$0.99\times10^{-13}$"); ck((RE / (RE + 4e5)) ** 2, .886, "almost $90\\%$", .01)
gm = 9.81 * 6.37e6 ** 2; e1, e2 = (.5 * 400 * gm / (n * 6.37e6) - 400 * gm / (n * 6.37e6) for n in (2, 4)); ck(e2 - e1, 3.12e9, r"\mathbf{3.12\times10^9\ J}"); ck(.5 * 400 * gm / 6.37e6 * (1 / 4 - 1 / 2), -3.12e9, r"\mathbf{-3.12\times10^9\ J}"); ck(400 * gm / 6.37e6 * (1 / 2 - 1 / 4), 6.25e9, r"\mathbf{+6.25\times10^9\ J}")
ck(integ(lambda r: 1 / r ** 2, 1, 2), .5, r"\boldsymbol{\tfrac{1}{2}mgR_E}", 1e-5)
q_ = lambda r, GM=1.3, m=.7: (sqrt(GM / r), sqrt(GM / r ** 3), GM * m / 2 / r, -GM * m / r, -GM * m / 2 / r, m * sqrt(GM * r)); says([b > a for a, b in zip(q_(1), q_(2))] == [False, False, False, True, True, True], r"$L = mvr = m\sqrt{GMr}$: **grows**")
v24 = sqrt(g * RE / 2); ck(v24, 5.6e3, r"\mathbf{5.6\ km\,s^{-1}}"); ck(2 * pi * 2 * RE / v24, 1.44e4, r"1.44\times10^4\ \text{s}"); ck(2 * pi * 2 * RE / v24 / 3600, 4.0, r"\mathbf{4.0\ h}", .004); ck(2 ** 1.5 * 85, 240, r"85\ \text{min} = 240\ \text{min}", .003); ck(g * RE, 6.27e7, r"6.27\times10^7}{2}")
ck(8 / 4, 2, r"\dfrac{8}{4} = \mathbf{2}$ times"); ck(sqrt(8 / 2), 2, r"\sqrt{2\times2} = \mathbf{2}$ times"); ck(sqrt(8 / 8), 1, "= \\mathbf{1}$, the **same**")

# ---- Going further
xn = root(lambda x: 1 / x ** 2 - 9 / (1 - x) ** 2, .01, .99); ck(xn, .25, r"\boldsymbol{\dfrac{D}{4}}", 1e-6); ck(-1 / xn - 9 / (1 - xn), -16, r"\boldsymbol{-\dfrac{16GM}{D}}", 1e-6)
fx = lambda x: field(RI, (x, 0, 0))[0]; says(same(-fx(.8), .8 / (1 + .64) ** 1.5) and same(-d(lambda x: pot(RI, (x, 0, 0)), .8, 1e-4), fx(.8)), r"g_x = \dfrac{GMx}{(R^2+x^2)^{3/2}}"); ck(root(lambda x: d(fx, x, 1e-4), .2, 2), 1 / sqrt(2), r"x = \boldsymbol{\dfrac{R}{\sqrt{2}}}", 1e-4); ck(sqrt(2 * (pot(RI, (sqrt(3), 0, 0)) - pot(RI, (0, 0, 0)))), 1, r"\boldsymbol{v = \sqrt{\dfrac{GM}{R}}}", 1e-5)
says(same(pot(S_, (1.5, 0, .2)), -1 / hyp(1.5, .2), 3e-3) and same(pot(S_, (.3, .2, .4)), -1, 3e-3) and same(pot(S_, (0, 0, 0)), -1), "the **same everywhere**. No slope means no field")
says(same(pot(B_, (.505, .31, .11)), -(3 - .505 ** 2 - .31 ** 2 - .11 ** 2) / 2, 6e-3) and same(pot(B_, (.003, .004, .002)), -1.5, 6e-3), r"V(r) = -\dfrac{GM}{R}-\int_r^R\dfrac{GM}{R^3}\,r'\,dr' = -\dfrac{GM}{2R^3}\,(3R^2-r^2)")
gi = lambda r: g * min(r / RE, (RE / r) ** 2); ck(fall(0, RE, 0, gi), 7.9e3, r"= \mathbf{7.9\ km\,s^{-1}}$. This is the speed"); ck(sqrt(2 * integ(gi, 0, RE) + ve ** 2), 13.7e3, r"\mathbf{13.7\ km\,s^{-1}}"); ck(sqrt(3 / 2) * ve, 13.7e3, r"$\sqrt{1.5}$ times the escape speed")
fs = [left(p, (.3, .2, 0), .4) for p in ((.303, .204, .002), (.42, .05, .11), (.11, .303, -.1))]; says(all(np.linalg.norm(q - (-.3, -.2, 0)) < .02 for q in fs), r"\boldsymbol{g = \tfrac{4}{3}\pi G\rho\cdot OC}")
ck(integ(lambda x: 3 * x ** 2 * x ** 3 / x, 1e-9, 1), .6, r"\boldsymbol{-\dfrac{3GM^2}{5R}}"); ck(.6 * G * ME ** 2 / RE, 2.2e32, r"about $2\times10^{32}\ \text{J}$", .03)
w = 2 * pi / DAY; ck(w * w * RE, .034, r"0.034\ \text{m s}^{-2}"); ck(w * w * RE / g * 100, .35, r"$0.35\%$ of $g$", .02); lam = 33; gv = np.array((-g * cos(lam) + w * w * RE * cos(lam), -g * sin(lam))); says(abs(np.linalg.norm(gv) - (g - w * w * RE * cos(lam) ** 2)) < 2e-5, r"g' = g-\omega^2R_E\cos^2\lambda"); ck(2 * pi / sqrt(g / RE) / 60, 85, r"\mathbf{85\ min}", .006); ck(DAY / T0, 17, r"\mathbf{17}$ times", .002)
rg = root(lambda r: period(r) - DAY, 1e7, 1e8); ck(rg, 4.23e7, r"4.23\times10^7\ \text{m}"); ck(rg - RE, 3.59e7, r"\mathbf{3.59\times10^7\ m}"); ck(rg / RE, 6.6, "is $6.6$ times $R_E$"); ck(2 * pi * rg / DAY, 3.1e3, r"\mathbf{3.1\ km\,s^{-1}}")
lift = lambda h: integ(lambda r: 1 / r ** 2, 1, 1 + h, 2000); ck(root(lambda h: lift(h) - .5 / (1 + h), .1, 3) * 6400, 3200, r"\mathbf{3200\ km}", 1e-4); ck(lift(.05) / (.5 / 1.05), .1, r"only $\tfrac{1}{10}$ of it", 1e-4)
def ends(x, y, vx, vy, tmax=60): t, *_, rs = fly(x, y, vx, vy, lambda t, x, y, vx, vy: False, tmax=tmax, dt=1e-3); return min(rs), max(rs)
says(ends(1, 0, 0, .9)[1] < 1.001 and ends(1, 0, 0, 1.2)[0] > .999 and fly(1, 0, 0, sqrt(2.0001), lambda *a: False, dt=1e-3, tmax=60)[5][-1] > 10, r"| between $v_0$ and $\sqrt{2}\,v_0$ | ellipse, the start is the **nearest** point |")
lo, hi = ends(1, .2, -.3, 1.05); a = (lo + hi) / 2; r0, vv = hyp(1, .2), .3 ** 2 + 1.05 ** 2; says(same(vv / 2 - 1 / r0, -1 / (2 * a), 2e-3), r"E = -\dfrac{GMm}{2a}"); says(same(vv, 2 / r0 - 1 / a), r"v^2 = GM\left(\dfrac{2}{r}-\dfrac{1}{a}\right)"); says(same((1.05 + .06) ** 2, lo * hi / a, 2e-3), r"L^2 = \dfrac{GMm^2\,r_Pr_A}{a}")
t = fly(1, 0, 0, 1.2, lap())[0]; says(same(t, 2 * pi * (1 / (2 - 1.44)) ** 1.5, 2e-3), r"T = \dfrac{\pi ab}{L/2m} = 2\pi ab\sqrt{\dfrac{a}{GMb^2}} = 2\pi\sqrt{\dfrac{a^3}{GM}}")
t, *_, rs = fly(4, 0, 0, .5 * sqrt(.4), lambda t, x, y, vx, vy: y < 0); ck(rs[-1], 1, "just touches the Earth on the other side", 2e-3); ck(sqrt(.4), .63, r"\sqrt{0.4} = \mathbf{0.63}"); ck(t / (2 * pi) * 85, 168, r"\mathbf{168\ min}", .002)
def pair(m1, m2, D, dt=1e-3):                                  # two stars stepped in time from their mutual pull; returns the period and the kinetic energies
    W = sqrt((m1 + m2) / D ** 3); p = [np.array((-m2 * D / (m1 + m2), 0.)), np.array((m1 * D / (m1 + m2), 0.))]; v = [np.array((0, p[0][0] * W)), np.array((0, p[1][0] * W))]; K1 = [.5 * m * float(u @ u) for m, u in zip((m1, m2), v)]; t, low = 0, False
    f = lambda: (lambda e: (m2 * e / np.linalg.norm(e) ** 3, -m1 * e / np.linalg.norm(e) ** 3))(p[1] - p[0]); ac = f()
    while True:
        for i in (0, 1): v[i] = v[i] + ac[i] * dt / 2; p[i] = p[i] + v[i] * dt
        ac = f(); t += dt
        for i in (0, 1): v[i] = v[i] + ac[i] * dt / 2
        low |= p[1][1] < 0
        if low and p[1][1] > 0: return t, K1, np.linalg.norm(p[1] - p[0])
t, K1, sep = pair(1.3, 2.9, 1.7); says(same(t, 2 * pi * sqrt(1.7 ** 3 / 4.2)) and same(sep, 1.7), r"T = 2\pi\sqrt{\dfrac{D^3}{G(m_1+m_2)}}"); ck(K1[0] / K1[1], 2.9 / 1.3, r"\boldsymbol{\dfrac{m_2}{m_1}}", 1e-6); ck(pair(1, 1, 1)[0] / (2 * pi), 1 / sqrt(2), r"T = \dfrac{1\ \text{year}}{\sqrt{2}}", 1e-3)

# ---- JEE practice
rr = np.linspace(.05, 40, 80000); vr2 = lambda n_: .35 ** 2 + 1 - 2 / n_ - 1 / rr ** 2 + 2 / (n_ * rr ** n_); turns = lambda n_: int(np.sum(vr2(n_)[:-1] * vr2(n_)[1:] < 0)); says(turns(2) <= 1 and turns(1) == 2, "for **one** $r$ at most")
inv3 = sum((S_ - (.5, 0, 0))[:, 0] / np.linalg.norm(S_ - (.5, 0, 0), axis=1) ** 4) / len(S_); says(inv3 > .1, "The near patch wins")
ck(fx(2) / fx(1), 4 * sqrt(2) / 5 / sqrt(5), r"\boldsymbol{\dfrac{4\sqrt{2}}{5\sqrt{5}}} \approx 0.51", 1e-5); th = math.degrees(math.acos(1 / 6.6)); ck(th, 81.3, "81.3^\\circ"); ck(2 * th, 162.6, "162.6^\\circ"); ck(math.ceil(180 / th), 3, r"$\mathbf{3}$ are enough"); ck(360 / 2 / th, 2.2, r"\dfrac{360}{162.6} = 2.2")
ck(1440 * (1 - 365 / 366), 3.93, r"\mathbf{4\ min}", .005); ck((1.0167 / .9833) ** 2, 1.069, "= 1.069$"); ck(1.0167 / .9833, 1.034, r"\sqrt{1.069} = 1.034", .0005)
wp = sqrt(1 - .0167 ** 2) / (1 - .0167) ** 2; ck(wp, 1.034, "At the perihelion it is $1.034^\\circ$", .0005); ck((wp - 1) * 360 / 365 / (360 + 360 / 365) * DAY, 8, r"\mathbf{8\ s}", .03)
c = G * ME / RE; ck(c, 6.25e7, r"6.25\times10^7\ \text{m}^2\,\text{s}^{-2}"); vP = root(lambda v: .5 * v * v * (1 - 1 / 9) - c * (1 / 2 - 1 / 6), 1, 1e5); ck(vP, 6.85e3, r"\mathbf{6.85\ km\,s^{-1}}"); ck(vP / 3, 2.28e3, r"\mathbf{2.28\ km\,s^{-1}}"); ck(sqrt(c / 6), 3.23e3, r"= 3.23\ \text{km s}^{-1}"); ck(sqrt(c / 6) - vP / 3, .95e3, r"\mathbf{0.95\ km\,s^{-1}}"); ck((6 - 2) / (6 + 2), .5, r"e = \mathbf{0.5}")
ck(-left((2, 0, 0))[0], 7 / 36, r"\boldsymbol{\dfrac{7GMm}{36R^2}}", 5e-3)
ck(integ(lambda x: 1 / x ** 2 / 2.3, .7, 3.0), 1 / (.7 * 3), r"\boldsymbol{\dfrac{GMm}{d(d+\ell)}}", 1e-5)
m1, m2 = 1.3, 2.9; v1, v2 = (lambda v: (v, m1 * v / m2))(root(lambda v: .5 * m1 * v * v + .5 * m2 * (m1 * v / m2) ** 2 - m1 * m2 / .8, 0, 50)); ck(v1 + v2, sqrt(2 * 4.2 / .8), r"\boldsymbol{\sqrt{\dfrac{2G(m_1+m_2)}{r}}}", 1e-6)
ck(fly(1, 0, 0, sqrt(1.5), lambda t, x, y, vx, vy: t > .5 and turn(x, y, vx, vy) < 0)[5][-1], 3, r"r_A = 2a-R = \mathbf{3}\boldsymbol{R}", 2e-3); ck(1 / (1 - .75), 4, "would give $r = 4R$")
ck(sqrt(2 * integ(lambda s: g * s / RE, 0, RE * cos(30))), 6.9e3, r"\mathbf{6.9\ km\,s^{-1}}"); ck(sqrt(2 * g * RE ** 2 * integ(lambda r: 1 / r ** 2, RE, 2 * RE)), 7.9e3, r"\sqrt{\dfrac{GM_E}{R_E}} = \sqrt{gR_E} = \mathbf{7.9\ km\,s^{-1}}$."+"\n\n**43.**")
ck((sqrt(2) - 1) * 100, 41, r"\mathbf{41\%}$ more", .02); F3 = np.linalg.norm(pulls((0, 0), [(1, (1, 0)), (1, (.5, sqrt(.75)))])); ck(sqrt(F3 / sqrt(3)), 1, r"\boldsymbol{v = \sqrt{\dfrac{Gm}{l}}}", 1e-6)
ck(drop() * 365, 65, r"\mathbf{65}$ **days**", .01); ck(365 * .5 ** 1.5, 129, "= 129$ days")
ck(pot(B_, (2, 0, 0)) + 2 * pot(3 * S_, (2, 0, 0)), -7 / 6, r"\boldsymbol{-\dfrac{7GM}{6R}}", 5e-3); ck(-(field(B_, (4, 0, 0)) + 2 * field(3 * S_, (4, 0, 0)))[0], 3 / 16, r"\boldsymbol{\dfrac{3GM}{16R^2}}", 5e-3); ck(-(field(B_, (2, 0, 0)) + 2 * field(3 * S_, (2, 0, 0)))[0], .25, r"g = \dfrac{GM}{4R^2}$, inward", .02)
Mr = lambda r: integ(lambda x: 4 * pi * x, 0, r, 500); says(same(Mr(.2) / .04, Mr(.9) / .81), r"g = \boldsymbol{\dfrac{GM}{R^2}}$ everywhere inside"); ck(root(lambda t: t - t / 8 - 1, 0, 9), 8 / 7, r"\boldsymbol{\dfrac{8T}{7}}", 1e-6)

# ---- exercises
ck(.5 ** (2 / 3), .63, r"= \mathbf{0.63}$. The orbit is **smaller**"); kep = lambda r, T: 4 * pi ** 2 * r ** 3 / G / T ** 2; ck(kep(4.22e8, 1.769 * DAY) / kep(1.5e11, YR), 9.5e-4, r"9.5\times10^{-4}"); ck(365 / 1.769, 206, r"(206)^2"); ck(4.22e8 / 1.5e11, 2.81e-3, r"2.81\times10^{-3}")
tg = 2 * pi * sqrt(4.73e20 ** 3 / (G * 5e41)); ck(tg, 1.12e16, r"1.12\times10^{16}\ \text{s}"); ck(5e4 * 9.46e15, 4.73e20, r"4.73\times10^{20}\ \text{m}"); ck(tg / 3.16e7, 3.5e8, r"\mathbf{3.5\times10^8}$ **years**", .015)
bl = S_[S_[:, 2] < 0]; f0, fp = field(bl, (0, 0, 0)), field(bl, (.5, 0, 0)); says(f0[2] < -.1 and abs(f0[0]) < 1e-3, "**Along $c$**"); says(fp[2] < -.1 and abs(fp[0]) < 5e-3 and abs(fp[1]) < 1e-3, "**Along $e$**")
xs = root(lambda x: 6e24 / x ** 2 - 2e30 / (1.5e11 - x) ** 2, 1e6, 1e11); ck(xs, 2.6e8, r"\mathbf{2.6\times10^8\ m}"); says(xs < 3.84e8, "nearer to us than the Moon"); ck(sqrt(2e30 / 6e24), 577, "= 577$"); ck(kep(1.5e11, YR), 2.0e30, r"\mathbf{2.0\times10^{30}\ kg}", .005); ck(1.5e11 * 29.5 ** (2 / 3), 1.43e12, r"\mathbf{1.43\times10^{12}\ m}"); ck(29.5 ** (2 / 3), 9.55, "= 9.55$")
ck(63 / 1.5 ** 2, 28, r"\mathbf{28\ N}"); ck(250 * .5, 125, r"\mathbf{125\ N}"); top = root(lambda r: 12.5e6 - G * ME * (1 / RE - 1 / r), RE, 9e7); ck(top, 8.0e6, r"\mathbf{8.0\times10^6\ m}"); ck(top - RE, 1.6e6, r"\mathbf{1.6\times10^6\ m}"); ck(25e6 / 2 / g, 1.3e6, r"only $1.3\times10^6\ \text{m}$"); ck(11.2 * sqrt(8), 31.7, r"\mathbf{31.7\ km\,s^{-1}}")
ck(200 * G * ME * integ(lambda u: .5, 0, 1 / 6.8e6, 10), 5.9e9, r"\mathbf{5.9\times10^9\ J}"); ck(sqrt(G * 2e30 * (1 / 2e7 - 1e-12)), 2.6e6, r"\mathbf{2.6\times10^6\ m\,s^{-1}}$ for **each** star"); ck(-2 * G * 100 / .5, -2.7e-8, r"\mathbf{-2.7\times10^{-8}\ J\,kg^{-1}}"); says(pulls((.51, 0), [(1, (0, 0)), (1, (1, 0))])[0] > 0, "**unstable** (along the line of the centres)")
print(f"notes: {count} values and statements")


# ---- tests: every answer again, by another route than the one in the explanation
kick = ends(1, 0, .5, 1, 40); tk = fly(1, 0, .5, 1, lap())[0] / (2 * pi)
shot = fly(1, 0, cos(60), sin(60), lambda t, x, y, vx, vy: t > .3 and turn(x, y, vx, vy) < 0)
hf = [-left((x, .002, .003))[0] for x in (.2, .5, .83)]
core = lambda x: (x ** 3 + 8 * min(x, .5) ** 3) / x ** 2 / 2                                  # g/g_s from the mass inside x
def seen():                                                                                     # satellite above the horizon of a turning person, stepped
    w1, w2 = 2 * pi / (84.6 * 2 ** 1.5), 2 * pi / 1440; return sum(1 for i in range(-6000, 6001) if 2 * math.cos((w1 - w2) * i * .02) > 1) * .02
slopes = [round(math.log(T_(2.) / T_(1.)) / math.log(2), 2) for T_ in [lambda r, n_=n_: sqrt(r ** 3 / (r ** (3 - n_))) for n_ in (0, 1, 2, 3)]]
semi = RI[RI[:, 1] > 0]
tr = fall(0, 2, 1, lambda r: 1 / r ** 2)
T = {(1, 1): [fly(1, 0, 0, 1.3, lambda t, x, y, vx, vy: t > 1 and turn(x, y, vx, vy) < 0)[4] > -1.3], (1, 2): 12 * np.linalg.norm(pulls((0, 0), [(4, (2, 0))])), (1, 3): 9.8 * 2 / 4, (1, 4): [same(np.linalg.norm(field(B_, (3, 0, 0))), 1 / 9, 3e-3)], (1, 7): 9.8 * .75 ** 3 / .75 ** 2, (1, 8): period(4e7) / period(1e7),
     (2, 1): root(lambda F: F * 36 - 72 * 25, 0, 99), (2, 2): [same(root(lambda h: 1 / (1 + h) ** 2 - (1 - 1e-4), 0, 1) * 2, 1e-4, 1e-3)], (2, 3): 1.5 / fly(1, 0, 0, sqrt(1.5), lambda t, x, y, vx, vy: t > .5 and turn(x, y, vx, vy) < 0)[4] ** 2, (2, 4): [-8 + 4 == -4], (2, 5): 2 * fly(5, 0, 0, sqrt(2 * 13 / 5 / 18), lambda t, x, y, vx, vy: t > 5 and turn(x, y, vx, vy) < 0, dt=2e-3, tmax=500)[0] / (2 * pi),
     (2, 6): [same(root(lambda r: 60 - 20 - 60 * (1 - 1 / r), 1, 9) - 1, 2)], (2, 7): root(lambda x: 1 / x ** 2 - 4 / (60 - x) ** 2, 1, 59), (2, 8): 11.2 * sqrt(9 * integ(lambda u: 1., 0, 1 / 4, 10)), (2, 9): [np.linalg.norm(field(S_, (.4, .1, .2))) < 4e-3, abs(pot(S_, (.4, .1, .2))) > .9], (2, 10): [same(integ(lambda r: 1 / r ** 2, 1, 4), .75)],
     (3, 1): 6390 * (root(lambda r: .25 - (1 - 1 / r), 1, 9) - 1), (3, 2): .034 * 4 - .034, (3, 3): [same(integ(lambda r: 1 / r ** 2, 1, 3) + .5 / 3, 5 / 6)], (3, 4): [same(-left((.02, 0, 0))[0], .5, .04)], (3, 5): pair(1, 3, 4, 2e-3)[0] / (2 * pi),
     (3, 6): [same(np.linalg.norm(field(semi, (0, 0, 0))) * pi ** 2, 2 * pi, 3e-3)], (3, 7): [same(.99 ** -.5, 1.005), same(.99 ** 1.5, .985), -1 / .99 < -1, sqrt(.99) < 1], (3, 8): 84 * sqrt(1 / 27 / (4 / 27)), (3, 9): [np.linalg.norm(field(S_, (.5, 0, 0))) < 4e-3, same(8 - 1, 7)], (3, 10): 2 / hyp(*fly(.4, 0, 0, 2, lambda t, x, y, vx, vy: x < -.6)[3:5]),
     (4, 1): [same(sqrt(2) ** 2 - 2 / 2, 1), same(tr, 1, 2e-3), .5 * .5 * 4 > .5, 2 > sqrt(2)], (4, 2): [all(abs(h_ - .5) < .02 for h_ in hf), same(sqrt(2 / .5), 2)], (4, 3): 6400 * (shot[5][-1] - 1), (4, 4): 34 * drop(), (4, 5): core(.5) / core(1.), (4, 6): [same(fall(0, 1, .5, core), sqrt(11 / 8)), same(core(1.), 1)], (4, 7): [slopes == [0, .5, 1, 1.5]], (4, 8): seen(),
     (4, 9): [same(sqrt(pot(RI, (sqrt(3), 0, 0)) - pot(RI, (0, 0, 0))), sqrt(.5))], (4, 10): [same(kick[0], 2 / 3, 3e-3), same(kick[1], 2, 3e-3), tk > 1.5, same(tk, (4 / 3) ** 1.5, 3e-3)]}
m_right = {(2, 9): 2, (3, 7): 2, (4, 1): 3, (4, 10): 3}
n = 0
for i, lev in enumerate(TESTS, 1):
    for j, q in enumerate(lev["q"], 1):
        n += 1
        if (i, j) not in T: assert (i, j) in {(1, 5), (1, 6), (1, 9), (1, 10)}, (i, j); continue          # ideas only: dimensions, what v_e depends on, sign of U, weightlessness
        val = T[i, j]
        if isinstance(val, list):
            if not all(val): bad.append(f"test {i}.{j}: {val}")
            if "m" in q and q["m"] != m_right[i, j]: bad.append(f"test {i}.{j}: number of right options")
        elif "n" not in q or abs(val - q["n"]) > max(q.get("tol", 0), .003 * abs(q["n"])): bad.append(f"test {i}.{j}: worked out {val}, key {q.get('n')}")
print(f"tests: {n} of 40 checked (4 are idea questions)")
print("\n".join(bad) or "all agree"); sys.exit(bool(bad))
