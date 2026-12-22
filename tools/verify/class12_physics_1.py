"""Recompute every numerical answer in class 12 physics Ch 1 (notes and tests).   .venv/bin/python tools/verify/class12_physics_1.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here rings, rods, arcs, balls and shells are cut into small pieces and the fields of the pieces are added as vectors, fluxes
are added patch by patch, zeros of the field are searched for, and motions are followed in small time steps."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "1.electric-charges-and-fields"
NOTES = open(os.path.join(ROOT, f"content/class12/physics/{STEM}.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, f"content/class12/physics-tests/{STEM}.json"), encoding="utf-8"))["tests"]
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

g, k, e, me, mp, eps, NA, G = 9.8, 9e9, 1.6e-19, 9.11e-31, 1.67e-27, 8.85e-12, 6.02e23, 6.67e-11
cos, sin, rad, deg = math.cos, math.sin, math.radians, math.degrees
def E(ch, p):
    """Field of point charges [(q, (x, y, z))] at p, added as vectors."""
    s = [0., 0., 0.]
    for q, c in ch:
        d = [a - b for a, b in zip(p, c)]; r3 = sum(x * x for x in d) ** 1.5
        for i in range(3): s[i] += k * q * d[i] / r3
    return s
def size(v): return sqrt(sum(x * x for x in v))
def force(ch, i): return [ch[i][0] * x for x in E(ch[:i] + ch[i + 1:], ch[i][1])]
def ring(Q, R, z, n=360): return E([(Q / n, (R * cos(2 * pi * i / n), R * sin(2 * pi * i / n), 0)) for i in range(n)], (0, 0, z))
def rod(lam, d, up, down, n=4000): h = (up + down) / n; return E([(lam * h, (0, -down + (i + .5) * h, 0)) for i in range(n)], (d, 0, 0))
def arc(lam, R, a, b, n=4000): h = (b - a) / n; return E([(lam * R * h, (R * cos(a + (i + .5) * h), R * sin(a + (i + .5) * h), 0)) for i in range(n)], (0, 0, 0))
def flux(q, h, inside, L, n=600):
    """Flux of q (at the origin) through the part inside(x, y) of the plane z = h, patch by patch; the patches fill -L..L."""
    w = 2 * L / n; s = 0
    for i in range(n):
        x = -L + (i + .5) * w
        for j in range(n):
            y = -L + (j + .5) * w
            if inside(x, y): s += k * q * h / (x * x + y * y + h * h) ** 1.5 * w * w
    return s
def shells(rho, r, R, n=4000):
    """Field at r of a ball with density rho(s): only shells inside r count, each like a point charge at the centre."""
    m = min(r, R); return k * integ(lambda s: rho(s) * 4 * pi * s * s, 0, m, n) / r ** 2
def period(acc, x0, dt):
    """Time from rest at x0 to the first zero of x, times four."""
    x, v, t = x0, 0., 0.
    while True:
        v2 = v + acc(x) * dt / 2; x2 = x + v2 * dt; v = v2 + acc(x2) * dt / 2
        if x2 <= 0: return 4 * (t + dt * x / (x - x2))
        x, t = x2, t + dt
def peak(f, a, b):
    for _ in range(200):
        m, n = a + (b - a) / 3, b - (b - a) / 3; a, b = (m, b) if f(m) < f(n) else (a, n)
    return (a + b) / 2
kq = 1 / 4 / pi / eps
# ---- 1.1 to 1.5
ck(1e-6 / e, 6e12, r"about $6\times10^{12}$ electrons", .05); ck(1e9 * e, 1.6e-10, r"= 1.6\times10^{-10}\ \text{C}$"); t = 1 / (1e9 * e); ck(t, 6.25e9, r"= 6.25\times10^9\ \text{s}$"); ck(365 * 86400, 3.15e7, r"$3.15\times10^7\ \text{s}$"); ck(t / 365.25 / 86400, 198, r"$\mathbf{198}$ **years**")
mol = 250 / 18 * NA; ck(mol, 8.36e24, r"= 8.36\times10^{24}$ molecules"); ck(mol * 10 * e, 1.34e7, r"\mathbf{1.34\times10^7\ C}")
says(sum((1, 2, -3, 4, -5)) == -1, r"has the total $-1$ unit"); ck(k * e * e / (G * mp * me), 2.3e39, r"\mathbf{2.3\times10^{39}}$.", .02); ck(k * e * e / (G * mp * mp), 1.2e36, r"\mathbf{1.2\times10^{36}}", .04); F = k * e * e / 1e-20; ck(F, 2.3e-8, r"= 2.3\times10^{-8}\ \text{N}$"); ck(F / me, 2.5e22, r"\mathbf{2.5\times10^{22}\ m\,s^{-2}}"); ck(F / mp, 1.4e19, r"\mathbf{1.4\times10^{19}\ m\,s^{-2}}")
says(same((.5 * .5) / .5 ** 2, 1, 1e-12), r"$\dfrac14\times4 = 1$")
h3 = sqrt(3) / 2; tri = [(1., (.5, h3, 0)), (1., (0, 0, 0)), (-1., (1., 0, 0))]; Fs = [force(tri, i) for i in range(3)]
says(size(E([(1., p) for _, p in tri], (.5, h3 / 3, 0))) < 1e-3, r"The force is $\mathbf{0}$."); says(same(size(E([(1., tri[0][1])], (.5, h3 / 3, 0))), 3 * k), r"\dfrac{3kQq}{l^2}$")
says(same(size(Fs[0]), k) and abs(Fs[0][1]) < 1e-3 < Fs[0][0], r"$2F\cos60^\circ = \mathbf F$, parallel to BC (from B towards C)"); says(same(size(Fs[1]), k) and same(deg(math.atan2(Fs[1][1], Fs[1][0])), -60), r"parallel to AC (from A towards C)"); says(same(size(Fs[2]), sqrt(3) * k) and same(deg(math.atan2(Fs[2][1], Fs[2][0])), 150), r"$2F\cos30^\circ = \mathbf{\sqrt3\,F}$, towards the middle of AB"); says(size([sum(c) for c in zip(*Fs)]) < 1e-3, r"the three add up to zero")
# ---- practice 1 to 8
a0 = E([(1., (0, 1, 0)), (1., (0, -1, 0))], (-2, 0, 0)); a1 = E([(1., (0, 1, 0)), (1., (0, -1, 0)), (1., (1, 0, 0))], (-2, 0, 0)); says(-a0[0] > 0 and -a1[0] > -a0[0] and abs(a1[1]) < 1e-6, r"grows and keeps its direction: **(a)**")
at = .75 / 26.98 * NA; ck(at, 1.67e22, r"= 1.67\times10^{22}$."); qc = at * 13 * e; ck(qc, 3.48e4, r"= \mathbf{34.8\ kC}$"); ck(k * qc ** 2, 1.09e19, r"= 1.09\times10^{19}\ \text{N m}^2$", .01)
for r, s, t in ((.01, 1.1e23, r"\mathbf{1.1\times10^{23}\ N}"), (100, 1.1e15, r"\mathbf{1.1\times10^{15}\ N}"), (1e6, 1.1e7, r"\mathbf{1.1\times10^7\ N}")): ck(k * qc ** 2 / r ** 2, s, t)
says(900 < 1.09e7 / g / 1000 < 1200, r"about a thousand tonnes"); cor = [(e, (x, y, z)) for x in (0, .4e-9) for y in (0, .4e-9) for z in (0, .4e-9)]; mid3 = (.2e-9,) * 3; says(size(E(cor, mid3)) * e < 1e-18, r"Each pair pulls equally in opposite directions: $\mathbf 0$"); ck(.4 * sqrt(3) / 2, .346, r"= 0.346\ \text{nm}$"); f7 = [-e * x for x in E(cor[1:], mid3)]; ck(size(f7), 1.92e-9, r"\mathbf{1.92\times10^{-9}\ N}"); says(all(x > 0 for x in f7), r"directed **away from** the empty corner A")
x7 = root(lambda x: E([(1., (0, 0, 0)), (-3., (1, 0, 0))], (-x, 0, 0))[0], .1, 50); ck(x7, 1.37, r"\mathbf{1.37\,d}"); ck(root(lambda x: 8.98755e9 * x * x / .01 ** 2 - 1e-5, 1e-11, 1e-8), 3.336e-10, r"\mathbf{3.336\times10^{-10}}"); says(same(1e-9 / 2.998, 3.336e-10, 1e-3), r"$\dfrac{1}{2.998}\times10^{-9}$")
# ---- 1.6 to 1.10
def fall(m, h=.015, f=2e4): return sqrt(2 * h * m / e / f)
ck(period(lambda x: -e * 2e4 / me, .015, 1e-12) / 4, 2.9e-9, r"\mathbf{2.9\times10^{-9}\ s}"); ck(fall(mp), 1.3e-7, r"\mathbf{1.3\times10^{-7}\ s}", .04); ck(e * 2e4 / me, 3.5e15, r"$a = 3.5\times10^{15}"); ck(e * 2e4 / mp, 1.9e12, r"$1.9\times10^{12}\ \text{m s}^{-2}$")
two = [(1e-8, (0, 0, 0)), (-1e-8, (.1, 0, 0))]; A, B, C = E(two, (.05, 0, 0)), E(two, (-.05, 0, 0)), E(two, (.05, .1 * h3, 0)); ck(A[0], 7.2e4, r"\mathbf{7.2\times10^4\ N\,C^{-1}}$, **to the right**"); ck(-B[0], 3.2e4, r"\mathbf{3.2\times10^4\ N\,C^{-1}}$, **to the left**"); ck(C[0], 9e3, r"\mathbf{9\times10^3\ N\,C^{-1}}$, **to the right**"); says(abs(C[1]) < 1e-6, r"The up and down parts cancel."); ck(k * 1e-8 / .05 ** 2, 3.6e4, r"= 3.6\times10^4\ \text{N C}^{-1}$"); ck(k * 1e-8 / .15 ** 2, 4e3, r"gives $4\times10^3$ to the right")
dp = [(-1e-5, (-.0025, 0, 0)), (1e-5, (.0025, 0, 0))]; ax, pl = E(dp, (.15, 0, 0)), E(dp, (0, .15, 0)); ck(ax[0], 2.7e5, r"\mathbf{2.7\times10^5\ N\,C^{-1}}"); ck(ax[0], 2.67e5, r"gives $2.67\times10^5$ too"); ck(-pl[0], 1.33e5, r"\mathbf{1.33\times10^5\ N\,C^{-1}}$, against $\vec p$"); says(abs(ax[0] / (2 * k * 5e-8 / .15 ** 3) - 1) < 1e-3, r"wrong by less than $0.1\%$")
ax = E([(-1., (-.1, 0, 0)), (1., (.1, 0, 0))], (.5, 0, 0))[0]; says(same(ax, 2 * k * .2 * .5 / (.25 - .01) ** 2, 1e-9), r"\frac{2kpr}{(r^2-a^2)^2}"); pl = E([(-1., (-.1, 0, 0)), (1., (.1, 0, 0))], (0, .5, 0))[0]; says(same(-pl, k * .2 / (.25 + .01) ** 1.5, 1e-9), r"\frac{kp}{(r^2+a^2)^{3/2}}")
un = lambda x: 1 / x ** 2; says(-un(1) + un(1.2) < 0 < un(1) - un(1.2), r"The net force is **to the left**.")
pen = [(1., (cos(pi / 2 - 2 * pi * i / 5), sin(pi / 2 - 2 * pi * i / 5), 0)) for i in range(5)]; O = (0, 0, 0); says(size(E(pen, O)) < 1e-3, r"only $\mathbf 0$ does"); b = E(pen[1:], O); says(same(b[1], k), r"\mathbf{\dfrac{q}{4\pi\varepsilon_0r^2}}$ **towards A**"); b = E([(-1., pen[0][1])] + pen[1:], O); says(same(b[1], 2 * k), r"\mathbf{\dfrac{2q}{4\pi\varepsilon_0r^2}}$ **towards A**")
pull = lambda y: E([(-1e-6, (-.1, 0, 0)), (-1e-6, (.1, 0, 0))], (0, y, 0))[1] * 1e-6 / .01; T15 = period(pull, 1e-3, 1e-4); says(same(T15, sqrt(8 * pi ** 3 * .01 * .1 ** 3 / (4 * pi * k) / 1e-12), 3e-3), r"\mathbf{\left(\dfrac{8\pi^3\varepsilon_0md^3}{q^2}\right)^{1/2}}")
ck(2e-9 * 4e-3, 8e-12, r"= 8.0\times10^{-12}\ \text{C m}$"); ck(8e-12 * 3e4, 2.4e-7, r"\mathbf{2.4\times10^{-7}\ N\,m}"); ck(deg(root(lambda t: sin(t) - .5, 0, 1.5)), 30, r"$\theta = \mathbf{30^\circ}$")
# ---- 1.12, 1.13
al = lambda x: 800 * sqrt(x); ck(al(.1), 253, r"= 253\ \text{N C}^{-1}$"); ck(al(.2), 358, r"= 358\ \text{N C}^{-1}$"); ph = (al(.2) - al(.1)) * .01; ck(ph, 1.05, r"\mathbf{1.05\ N\,m^2\,C^{-1}}"); ck(eps * ph, 9.27e-12, r"\mathbf{9.27\times10^{-12}\ C}"); en = pi * .05 ** 2; ck(en, 7.85e-3, r"= 7.85\times10^{-3}\ \text{m}^2$"); ck(200 * en, 1.57, r"\mathbf{+1.57\ N\,m^2\,C^{-1}}"); ck(400 * en, 3.14, r"\mathbf{3.14\ N\,m^2\,C^{-1}}"); ck(eps * 400 * en, 2.78e-11, r"\mathbf{2.78\times10^{-11}\ C}")
says(same(rod(1e-9, .01, 5., 5., 40000)[0], 2 * k * 1e-9 / .01, 2e-3), r"E = \frac{\lambda}{2\pi\varepsilon_0r} = \frac{2k\lambda}{r}"); disc = lambda s, R, z: integ(lambda r: k * z * s * 2 * pi * r / (z * z + r * r) ** 1.5, 0, R); says(same(disc(1e-9, 10, .02), 1e-9 * 2 * pi * k, 5e-3), r"E = \frac{\sigma}{2\varepsilon_0}"); says(same(disc(1e-9, .3, .2), 2 * pi * k * 1e-9 * (1 - .2 / sqrt(.04 + .09)), 1e-5), r"\left(1-\frac{z}{\sqrt{z^2+R^2}}\right)")
def shell_field(R, r, n=300):      # shell cut into rings
    s = 0
    for i in range(n): t = pi * (i + .5) / n; dq = sin(t) * pi / n / 2; z = r - R * cos(t); s += k * dq * z / (z * z + (R * sin(t)) ** 2) ** 1.5
    return s
says(abs(shell_field(1, .5)) < 1e-3 * k, r"E = 0\qquad(r<R)"); says(same(shell_field(1, 2.), k / 4, 1e-3), r"E = \frac{1}{4\pi\varepsilon_0}\,\frac{q}{r^2}\qquad(r>R)"); r = .6; says(same(k / r ** 2 - shells(lambda s: 3 / 4 / pi, r, 1), k * (1 / r ** 2 - r), 1e-4), r"\left(\dfrac{1}{r^2}-\dfrac{r}{R^3}\right)")
# ---- practice 17 to 27
s22 = lambda ch: [size(E(ch, (cos(t), sin(t), 0))) for t in (0., 1., 2., 3.)]; v = s22([(1., O), (-2., (0, -.5, 0)), (5., (-2, 0, 0))]); says(max(v) > 1.2 * min(v), r"the field differs from point to point"); w = s22([(-2., (0, -.5, 0))]); says(max(w) > 1.2 * min(w), r"The charges $-2Q$ and $5Q$ aren't at the centre")
f1 = flux(1., 1., lambda x, y: 0 < x < 1 and 0 < y < 1, 1., 400); ck(3 * f1 / (4 * pi * k), 1 / 8, r"\mathbf{\dfrac{q}{8\varepsilon_0}}", 1e-3)
def cube_flux(p):      # charge p on or in the unit cube; faces at a distance from it
    s = 0
    for ax in range(3):
        u, v = [i for i in range(3) if i != ax]
        for h in (p[ax], 1 - p[ax]):
            if h > 1e-9: s += flux(1., h, lambda x, y: -p[u] < x < 1 - p[u] and -p[v] < y < 1 - p[v], 1., 200)
    return s / (4 * pi * k)
ck(cube_flux((1, 0, .5)), 1 / 4, r"\mathbf{\dfrac{q}{4\varepsilon_0}}", 5e-3); ck(cube_flux((1, .5, .5)), 1 / 2, r"\mathbf{\dfrac{q}{2\varepsilon_0}}", 5e-3); ck(cube_flux((1, .25, .5)), 1 / 2, r"\mathbf{\dfrac{q}{2\varepsilon_0}}$ again", 5e-3)
# ---- going further
z = root(lambda x: E([(9., O), (4., (15, 0, 0))], (x, 0, 0))[0], 1, 14); ck(z, 9, r"\mathbf{9\ cm}"); z = root(lambda x: E([(9., O), (-4., (15, 0, 0))], (x, 0, 0))[0], 16, 900); ck(z, 45, r"\mathbf{45\ cm}"); ck(z - 15, 30, r"$30\ \text{cm}$ beyond")
th = math.asin(.2); ck(math.tan(th), .204, r"\tan\theta = 0.204$"); F = .005 * g * math.tan(th); ck(F, .0100, r"= 0.0100\ \text{N}$"); ck(root(lambda q: k * q * q / .04 - F, 0, 1), 2.1e-7, r"\mathbf{2.1\times10^{-7}\ C}")
ck(ring(4e-8, .06, .08)[2], 2.9e4, r"\mathbf{2.9\times10^4\ N\,C^{-1}}"); zp = peak(lambda z: ring(4e-8, .06, z, 60)[2], .01, .1); ck(100 * zp, 4.2, r"= 4.2\ \text{cm}$"); ck(ring(4e-8, .06, zp)[2], 3.8e4, r"\mathbf{3.8\times10^4\ N\,C^{-1}}", .015); says(same(ring(1., 1., 1 / sqrt(2))[2], 2 * k / 3 / sqrt(3)), r"E = \dfrac{2kQ}{3\sqrt3\,R^2}$")
says(same(size(arc(1e-9, .1, .3, .3 + 1.7)), 2 * k * 1e-9 / .1 * sin(.85), 1e-5), r"= \frac{2k\lambda}{R}\sin\frac\delta2"); Er = rod(2e-9, .03, .04, .0225); ck(k * 2e-9 / .03, 600, r"= 600\ \text{N C}^{-1}$"); ck(Er[0], 840, r"= 840$, away from the rod", 1e-3); ck(-Er[1], 120, r"= 120$, downwards", 1e-3); ck(size(Er), 849, r"\mathbf{849\ N\,C^{-1}}", 2e-3); ck(deg(math.atan2(-Er[1], Er[0])), 8.1, r"\mathbf{8.1^\circ}")
bf = lambda c, p: [2e-5 / 3 / eps * (x - y) for x, y in zip(p, c)]; hole = lambda p: [a - b for a, b in zip(bf(O, p), bf((.03, 0, 0), p))]; ck(hole((.04, .01, 0))[0], 2.3e4, r"\mathbf{2.3\times10^4\ N\,C^{-1}}$ at every point", .02); says(all(same(hole(p)[0], hole((.03, 0, 0))[0], 1e-9) and abs(hole(p)[1]) < 1e-6 for p in ((.02, .01, 0), (.04, -.01, .005))), r"**The field in the hole is uniform.**"); says(same(shells(lambda s: 2e-5, .02, .05) * 4 * pi * k * eps / k / 4 / pi / eps, 2e-5 * .02 * 4 * pi * k / 3, 1e-4), r"\mathbf{E = \dfrac{\rho r}{3\varepsilon_0}}$")
fd = flux(1., .8, lambda x, y: x * x + y * y < 1, 1., 800) / (4 * pi * k); says(same(fd, (1 - .8 / sqrt(1.64)) / 2, 2e-3), r"\phi = \frac{q}{\varepsilon_0}\times\frac{1-\cos\alpha}{2}")
a = 1e-5; q = 4e-12 / 2 / a; X = (.1 * cos(rad(60)), .1 * sin(rad(60)), 0); v = E([(-q, (-a, 0, 0)), (q, (a, 0, 0))], X); ck(k * 4e-12 / 1e-3, 36, r"= 36\ \text{N C}^{-1}$"); ck(size(v), 48, r"\mathbf{48\ N\,C^{-1}}", .01); an = deg(math.atan2(v[1], v[0])); ck(an, 101, r"\mathbf{101^\circ}", 3e-3); ck(an - 60, 40.9, r"$\alpha = 40.9^\circ$")
q = 1e3; f = [q * (k / (1 + a) ** 2 - k / (1 - a) ** 2) for a in (1e-6,)][0]; says(same(-f, 2 * k * q * 2e-6, 1e-5), r"F = \frac{2kQp}{r^3}")
ac = e * 5e3 / me; ck(ac, 8.8e14, r"= 8.8\times10^{14}\ \text{m s}^{-2}$"); ck(.06 / 3e7, 2e-9, r"= 2.0\times10^{-9}\ \text{s}$"); y = ac * 4e-18 / 2; ck(1e3 * y, 1.8, r"\mathbf{1.8\ mm}"); ck(ac * 2e-9 / 3e7, .0585, r"= 0.0585$. On the screen"); ck(100 * (y + ac * 2e-9 * .2 / 3e7), 1.3, r"\mathbf{1.3\ cm}", .04)
# ---- practice 28 to 40
def half(n=60):      # upper half shell, field at (0.4, 0, 0)
    ch = []
    for i in range(n):
        t = pi / 2 * (i + .5) / n
        for j in range(n): f = 2 * pi * (j + .5) / n; ch.append((sin(t) / n / n, (sin(t) * cos(f), sin(t) * sin(f), cos(t))))
    return E(ch, (.4, 0, 0))
v = half(); says(abs(v[0]) < .01 * abs(v[2]), r"Only the part at right angles is left: **(a)**."); n = 720; rg = [(1. / n, (cos(2 * pi * (i + .5) / n), sin(2 * pi * (i + .5) / n), 0)) for i in range(n)]; says(E(rg, (.2, 0, 0))[0] < 0, r"within the plane it points **to the centre**"); says(same(E(rg, (0, 0, .01))[2], k * .01, 1e-3), r"$E\approx\dfrac{kQz}{R^3}$")
yb = root(lambda y: k * (y * e) ** 2 - G * mp ** 2, 0, 1); ck(yb, 9e-19, r"\mathbf{9\times10^{-19}}", .01)
rr = root(lambda r: shells(lambda s: 2 / pi * s, r, 1, 2000) - k / (2 * r) ** 2, .1, .99); ck(rr, .59, r"= 0.59\,R$", .01); says(same(rr, 8 ** -.25, 1e-3), r"\mathbf{\dfrac{R}{8^{1/4}}}"); says(same(shells(lambda s: s, .5, 1), pi * k * .25, 1e-4) and same(shells(lambda s: s, 2., 1), pi * k / 4, 1e-4), r"\mathbf{\dfrac{bR^4}{4\varepsilon_0r^2}}")
Qp, qp = 5., 2.; xr = root(lambda x: -Qp + (Qp + qp - x) - x, 0, 9); says(same(xr, qp / 2, 1e-9), r"$x = \dfrac q2$"); W = Qp * (Qp - qp) + xr * (-Qp + (Qp + qp - xr)); says(same(W, (Qp - qp / 2) ** 2, 1e-9), r"\mathbf{\left(Q-\dfrac q2\right)\sqrt{\dfrac{d}{m\varepsilon_0S}}}")
T33 = period(lambda z: -ring(1e-6, .1, z, 12)[2] * 1e-6 / .01, 1e-3, 1e-4); says(same(T33, 2 * pi * sqrt(.01 * .1 ** 3 / k / 1e-12), 3e-3), r"\mathbf{2\pi\sqrt{\dfrac{4\pi\varepsilon_0mR^3}{Qq}}}"); ck(1500 / (1500 - 850), 2.3, r"$K = \dfrac{1}{0.433} = \mathbf{2.3}$"); ck(650 / 1500, .433, r"= 0.433$")
s = [0, 0]
for t in range(20000): h = pi / 2 / 20000; u = (t + .5) * h; s[0] += k * 5e-9 / .03 * cos(u) * h; s[1] += k * 5e-9 / .03 * sin(u) * h      # pieces seen under equal angles
ck(s[0], 1500, r"= 1500\ \text{N C}^{-1}$", 1e-3); ck(math.hypot(*s), 2.1e3, r"\mathbf{2.1\times10^3\ N\,C^{-1}}", .011); ck(deg(math.atan2(s[1], s[0])), 45, r"$\mathbf{45^\circ}$: away from the wire"); ck(8.85e-9 / eps, 1000, r"= 1000\ \text{N m}^2\,\text{C}^{-1}$"); ck(flux(8.85e-9, .08, lambda x, y: x * x + y * y < .0225, .15, 800) * kq / k, 265, r"\mathbf{265\ N\,m^2\,C^{-1}}", 3e-3)
ck(shells(lambda s: 3e-6 if s > .02 else 0, .03, .04, 30000) * kq / k, 2.4e3, r"\mathbf{2.4\times10^3\ N\,C^{-1}}", .01); ck(period(lambda t: -1e-7 * 2e4 * sin(t) / (2 * .002 * .05 ** 2), .02, 1e-4), .44, r"\mathbf{0.44\ s}", .012); a1, a2 = arc(2e-8, .1, pi / 2, pi), arc(-2e-8, .1, 0, pi / 2); v = [p + q for p, q in zip(a1, a2)]; ck(v[0], 3.6e3, r"\mathbf{3.6\times10^3\ N\,C^{-1}}$, **towards the negative half**"); says(abs(v[1]) < 1e-6 and a1[1] < 0 < a1[0] and a2[1] > 0 and a2[0] > 0, r"The right one pulls: to the right and up.")
df = lambda q, m, v: q / m / v ** 2; says(same(df(2, 4, 1) / df(1, 1, 1), .5) and same(df(2, 4, .5) / df(1, 1, 1), 2) and same(df(2, 4, .25) / df(1, 1, 1), 8), r"$2\times4 = \mathbf8$")
# ---- exercises
ck(k * 6e-14 / .09, 6e-3, r"\mathbf{6\times10^{-3}\ N}"); ck(100 * root(lambda r: k * .32e-12 / r / r - .2, .01, 1), 12, r"\mathbf{12\ cm}"); sq = [(2., (0, 0, 0)), (-5., (1, 0, 0)), (2., (1, 1, 0)), (-5., (0, 1, 0))]; says(size(E(sq, (.5, .5, 0))) < 1e-3, r"The pulls of B and D cancel in the same way. The force is $\mathbf0$."); v = E([(3e-6, O), (-3e-6, (.2, 0, 0))], (.1, 0, 0)); ck(v[0], 5.4e6, r"\mathbf{5.4\times10^6\ N\,C^{-1}}$, **from O towards B**"); ck(1.5e-9 * v[0], 8.1e-3, r"\mathbf{8.1\times10^{-3}\ N}")
pz = 2.5e-7 * -.15 + -2.5e-7 * .15; ck(-pz, 7.5e-8, r"\mathbf{7.5\times10^{-8}\ C\,m}"); says(pz < 0, r"in the direction $\mathbf{-z}$"); ck(4e-9 * 5e4 * sin(rad(30)), 1e-4, r"\mathbf{10^{-4}\ N\,m}"); ck(3e-7 / e, 1.9e12, r"\mathbf{1.9\times10^{12}}"); ck(3e-7 / e * me, 1.7e-18, r"\mathbf{1.7\times10^{-18}\ kg}"); F = k * (6.5e-7) ** 2 / .25; ck(F, 1.5e-2, r"\mathbf{1.5\times10^{-2}\ N}"); ck(k * (1.3e-6) ** 2 / .0625, .24, r"\mathbf{0.24\ N}")
ck(3e3 * .01, 30, r"\mathbf{30\ N\,m^2\,C^{-1}}"); ck(30 * cos(rad(60)), 15, r"\mathbf{15\ N\,m^2\,C^{-1}}"); ck(3e3 * .04, 120, r"$-120+120 = \mathbf0$"); ck(eps * 8e3, 7.1e-8, r"= 7.1\times10^{-8}\ \text{C} = \mathbf{0.07\ \mu C}$"); ck(flux(1e-5, .05, lambda x, y: True, .05, 400) * kq / k, 1.9e5, r"\mathbf{1.9\times10^5\ N\,m^2\,C^{-1}}", .011); ck(2e-6 / eps, 2.3e5, r"\mathbf{2.3\times10^5\ N\,m^2\,C^{-1}}", .02); ck(eps * 1e3, 8.9e-9, r"\mathbf{-8.9\times10^{-9}\ C}", .007); ck(1.5e3 * .04 / k * 1e9, 6.67, r"\mathbf{-6.67\ nC}")
q = 8e-5 * 4 * pi * 1.44; ck(q, 1.45e-3, r"\mathbf{1.45\times10^{-3}\ C}"); ck(q / eps, 1.6e8, r"\mathbf{1.6\times10^8\ N\,m^2\,C^{-1}}", .025); ck(root(lambda l: 2 * k * l / .02 - 9e4, 0, 1), 1e-7, r"\mathbf{1\times10^{-7}\ C\,m^{-1}}"); ck(17e-22 / eps, 1.9e-10, r"\mathbf{1.9\times10^{-10}\ N\,C^{-1}}", .012)
# ---- tests
QA = [(1., (0, 0, 0)), (-1., (1, 0, 0)), (1., (1, 1, 0)), (-1., (0, 1, 0))]
acc = lambda x: -(1.77e-6 / eps * 5e-3) * min(x, .01)      # bead: inside the slab proportional to x, outside constant
rng = lambda z: ring(1., 1., z, 60)[2]
def corner(face):      # flux of a charge at the corner (0, 0, 0) of the unit cube through one far face
    return flux(1., 1., lambda x, y: 0 < x < 1 and 0 < y < 1, 1., 400) / (4 * pi * k)
fc = corner(0); f0 = flux(1., .5, lambda x, y: True, .5, 400) / (4 * pi * k)
w = lambda x0, y0, x1, y1, lam, n=4000: [(lam * .08 / n, (x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (i + .5) / n, 0)) for i in range(n)]
sqw = E(w(-.04, -.04, .04, -.04, -2e-9) + w(-.04, .04, .04, .04, 2e-9) + w(-.04, -.04, -.04, .04, 2e-9) + w(.04, -.04, .04, .04, 2e-9), O)
def line_out(lam, d): return rod(lam, d, 200 * d, 200 * d, 40000)[0]      # long wire, added up piece by piece
def pipe_out(sg, R, d, n=60): return sum(2 * k * sg * R * 2 * pi / n * (d - R * cos(2 * pi * j / n)) / (d * d + R * R - 2 * d * R * cos(2 * pi * j / n)) for j in range(n))      # pipe cut into strips
pull_in = lambda R: 2 * k * 50e-9 * 90e-9 / R
turn1 = lambda R: sqrt(pull_in(R) * R)      # speed times root of the mass: one ball
turn = lambda R: sqrt(max(0, pull_in(R) - size(force([(90e-9, (R, 0, 0)), (90e-9, (-R, 0, 0))], 0))) * R)      # two balls
def ball(rho, c, p):      # field of an even ball at a point p inside it, from the charge nearer to its centre
    v = [a - b for a, b in zip(p, c)]; d = size(v); q = rho * 4 / 3 * pi * d ** 3; return [k * q * x / d ** 3 for x in v]
hole_E = size([a - b for a, b in zip(ball(2.655e-6, O, (.09, .01, 0)), ball(2.655e-6, (.08, 0, 0), (.09, .01, 0)))])
wire = lambda lam, x: 2 * lam / x
def pull(lam, x, a=1e-4): q = wire(lam, x) / (2 * a); return q * (wire(lam, x - a) - wire(lam, x + a))      # two charges +q and -q, moment = field
WANT = {(0, 1): 4.8e-6 / e / 1e13, (0, 2): force([(3e-6, O), (5e-6, (.3, 0, 0))], 1)[0], (0, 5): E([(2e-9, O)], (.03, 0, 0))[0] / 1e4, (0, 7): 500 * .04 * sin(rad(30)), (0, 8): (7 - 4) * 1e-9 / eps,
        (1, 0): 3 * 3 / 16, (1, 1): sqrt(2 * e * 1e3 * .02 / me) / 1e6, (1, 2): E([(4e-9, O), (1e-9, (.2, 0, 0))], (.1, 0, 0))[0], (1, 3): 500 * abs(E([(-1., (-1e-4, 0, 0)), (1., (1e-4, 0, 0))], (0, .4, 0))[0] / E([(-1., (-1e-4, 0, 0)), (1., (1e-4, 0, 0))], (.2, 0, 0))[0]), (1, 5): 6e-9 * 2e5 * sin(rad(45)) / 1e-4, (1, 7): rod(3e-9, .04, 20, 20, 60000)[0], (1, 9): 17.7e-9 / 2 / eps,
        (2, 0): size(force(QA, 0)) / k, (2, 1): root(lambda q: force([(8., O), (q, (.5, 0, 0)), (8., (1, 0, 0))], 0)[0], -9, 0), (2, 2): root(lambda x: E([(16., O), (-25., (10, 0, 0))], (-x, 0, 0))[0], 1, 900), (2, 3): 1e6 * root(lambda q: k * 3 * q * q / .09 - .002 * g, 0, 1), (2, 4): rng(1.) / rng(peak(rng, .1, 2)), (2, 5): (f0 + fc) / f0, (2, 6): 600 * shells(lambda s: 1., 3., 1.) / shells(lambda s: 1., .5, 1.), (2, 8): 1e9 * root(lambda sg: line_out(8e-9, .05) + pipe_out(sg, .02, .05) - 1800, -1e-6, 1e-6),
        (3, 1): period(lambda a: -4e-8 * .02 * hole_E * sin(a) / (2 * 2e-4 * .01 ** 2), .02, 1e-5), (3, 2): 1.77e-6 * .02 / eps / 2, (3, 3): period(acc, .008, 1e-5), (3, 4): period(acc, .02, 1e-5), (3, 5): 100 * root(lambda R: turn(R) - turn1(R) / 2, .16, 3), (3, 6): root(lambda x: pull(3., x) - pull(1., 2.), 1, 20), (3, 7): size(sqw), (3, 9): sqrt(shells(lambda s: 3 / 4 / pi, .1, 1.) / .1 / (3 * k / 9 / 3))}
half_m = rng(peak(rng, .1, 2)) / 2; z1, z2 = root(lambda z: rng(z) - half_m, 1e-6, .7), root(lambda z: rng(z) - half_m, .8, 50)
slope = lambda f, r=1000.: math.log(abs(f(2 * r) / f(r))) / math.log(2)
line2 = lambda r: 1 / (r - 1) - 1 / (r + 1); quad = lambda r: 1 / (r - 1) ** 2 - 2 / r ** 2 + 1 / (r + 1) ** 2; ringc = lambda r: r / (r * r + 1) ** 1.5 - 2 / r ** 2; dip = lambda r: 1 / (r - 1) ** 2 - 1 / (r + 1) ** 2
twoq = [(1., O), (1., (1.05, 0, 0))]
def halfflux(ch, sgn, n=120):      # through the half x > 0 (or x < 0) of the unit sphere
    s = 0
    for i in range(n):
        t = pi / 2 * (i + .5) / n
        for j in range(n): f = 2 * pi * (j + .5) / n; u = (sgn * cos(t), sin(t) * cos(f), sin(t) * sin(f)); v = E(ch, u); s += sum(a * b for a, b in zip(v, u)) * sin(t) * pi / 2 / n * 2 * pi / n
    return s / (4 * pi * k)
near, far, one = halfflux(twoq, 1), halfflux(twoq, -1), halfflux(twoq[:1], 1)
FACTS = {(0, 3): same(2 * 2 / 9, 4 / 9), (1, 4): same(slope(dip), -3, .01), (1, 6): same(8 / 16, .5), (1, 8): abs(shell_field(1, .5)) < 1e-3 * k and same(shell_field(1, 2.) * 4, k, 1e-3), (2, 7): (3 - 1) / 2 == 1 and (3 + 1) / 2 == 2,
         (2, 9): same(near + far, 1, .02) and near < .8 * one and far > one, (3, 0): z1 < 1 / sqrt(2) < z2 and rng(z1 * 1.01) > half_m and rng(z2 * 1.01) < half_m < rng(z2 * .99) and rng(-1) < 0,
         (3, 8): same(slope(line2), -2, .01) and same(slope(quad, 100.), -4, .01) and same(slope(ringc), -2, .01) and same(slope(dip), -3, .01)}
WORDS = {(0, 0), (0, 4), (0, 6), (0, 9)}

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
print(f"class 12 physics Ch 1: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
