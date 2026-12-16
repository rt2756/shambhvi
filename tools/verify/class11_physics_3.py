"""Recompute every numerical answer in class 11 physics Ch 3 (notes and tests).   .venv/bin/python tools/verify/class11_physics_3.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print (checked to the figures printed), and the snippet must be
in the notes. Where the notes use a formula the value here comes from elsewhere: flights are stepped in x and y (fly()), least distances, best
angles and reachable heights are found by search, vector sums are added in components, derivatives are done numerically (d1, d2)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/physics/3.motion-in-a-plane.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/physics-tests/3.motion-in-a-plane.json"), encoding="utf-8"))["tests"]
count = 0; sqrt, pi, hyp = math.sqrt, math.pi, math.hypot
sin, cos, tan = (lambda a: math.sin(math.radians(a))), (lambda a: math.cos(math.radians(a))), (lambda a: math.tan(math.radians(a)))
atan2 = lambda y, x: math.degrees(math.atan2(y, x))


def ck(value, shown, snippet, rel=None):
    global count; count += 1
    man = f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").rstrip("."); places = len(man.partition(".")[2])
    tol = rel if rel is not None else 0.002 if places == 0 else 0.51 * 10 ** -places / float(man) if shown else 0
    assert abs(float(value) - float(shown)) <= tol * abs(float(shown)) + 1e-3 * (shown == 0) + 1e-9, f"{snippet!r}: worked out {float(value)}, notes say {shown}"
    assert snippet in NOTES, f"not in the notes: {snippet!r}"


def says(cond, snippet):
    global count; count += 1; assert cond, snippet; assert snippet in NOTES, f"not in the notes: {snippet!r}"


def pol(L, a): return (L * cos(a), L * sin(a))
def vsum(*v): return (sum(p[0] for p in v), sum(p[1] for p in v))
def ang(a, b): return math.degrees(math.acos((a[0] * b[0] + a[1] * b[1]) / hyp(*a) / hyp(*b)))
def fly(v, stop, p=(0, 0), a=(0, -10), dt=1e-4):
    """Step a flight until stop(x, y, vx, vy, t); returns that state and the greatest y on the way."""
    x, y = p; vx, vy = v; T = 0.0; top = y
    while not stop(x, y, vx, vy, T): x += vx * dt + a[0] * dt * dt / 2; y += vy * dt + a[1] * dt * dt / 2; vx += a[0] * dt; vy += a[1] * dt; T += dt; top = max(top, y); assert T < 200
    return x, y, vx, vy, T, top
down = lambda h: (lambda x, y, vx, vy, t: y <= h and vy < 0)
def best(f, a, b, n=60, sign=1):
    """Argument of the maximum (sign=-1: minimum) of f on [a, b]; a scan, then golden section."""
    i = max(range(n + 1), key=lambda i: sign * f(a + (b - a) * i / n)); lo, hi = a + (b - a) * max(i - 1, 0) / n, a + (b - a) * min(i + 1, n) / n
    for _ in range(80):
        m, M = lo + .382 * (hi - lo), lo + .618 * (hi - lo)
        if sign * f(m) > sign * f(M): hi = M
        else: lo = m
    return (lo + hi) / 2
def root(f, a, b):
    fa = f(a); assert fa * f(b) <= 0, "no sign change"
    for _ in range(90): m = (a + b) / 2; a, b = (m, b) if f(m) * fa > 0 else (a, m)
    return (a + b) / 2
def d1(f, t, h=1e-5): p, q = f(t + h), f(t - h); return ((p[0] - q[0]) / (2 * h), (p[1] - q[1]) / (2 * h))
def d2(f, t, h=1e-3): p, m, q = f(t + h), f(t), f(t - h); return ((p[0] - 2 * m[0] + q[0]) / h ** 2, (p[1] - 2 * m[1] + q[1]) / h ** 2)
def rho(f, t):
    """Radius of the circle through three near points of a path."""
    A, B, C = f(t - 1e-3), f(t), f(t + 1e-3); a, b, c = math.dist(B, C), math.dist(A, C), math.dist(A, B)
    return a * b * c / (2 * abs((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])))
def on_slope(v, al, th, g=10):
    """Throw at th to the horizontal on a line through the origin at al; distance along it and time, by root-finding."""
    h = lambda t: v * sin(th) * t - g * t * t / 2 - tan(al) * v * cos(th) * t
    t = root(h, 1e-6, 60); return v * cos(th) * t / cos(al), t
proj = lambda v, th, g=10: (lambda t: (v * cos(th) * t, v * sin(th) * t - g * t * t / 2))


# ---- 3.1 vectors
w = vsum((3, 0), (0, 4)); ck(3 + 4, 7, r"\mathbf{7\ km}"); ck(hyp(*w), 5, r"\mathbf{5\ km}"); ck(atan2(w[1], w[0]), 53.1, r"\mathbf{53.1^\circ}$ north of east")
# ---- 3.2 components
ck(pol(20, 30)[0], 17.3, r"\mathbf{17.3\ m}"); ck(pol(20, 30)[1], 10, r"20\sin30^\circ = \mathbf{10\ m}"); ck(hyp(-6, 8), 10, r"B = \sqrt{36+64} = \mathbf{10}"); ck(atan2(8, -6), 126.9, r"\mathbf{126.9^\circ}"); ck(math.degrees(math.atan(8 / -6)), -53.1, r"= -53.1^\circ")
w = vsum((6, 0), pol(10, 60), (0, -4)); ck(w[0], 11, "| $11$ |"); ck(w[1], 4.66, "$4.66$ |"); ck(pol(10, 60)[1], 8.66, r"10\sin60^\circ = 8.66"); ck(hyp(*w), 11.9, r"\mathbf{11.9\ m}", .005); ck(atan2(w[1], w[0]), 23.0, r"\mathbf{23.0^\circ}$ north of east")
w = vsum((0, -8), (6, 0)); ck(hyp(*w), 10, r"\mathbf{10\ m\,s^{-1}}$."); ck(ang(w, (0, -1)), 36.9, r"\mathbf{36.9^\circ}$. The rain slants")
c = (8 * sin(60), -8 * cos(60)); w = vsum((0, 15), c); ck(hyp(*w), 13, r"\mathbf{13\ km\,h^{-1}}"); ck(ang(w, (0, 1)), 32.2, r"\mathbf{32.2^\circ}$ **east of north**"); ck(ang((0, 1), c), 120, r"180^\circ-60^\circ = 120^\circ"); ck(w[0], 6.93, r"8\sin60^\circ = 6.93"); ck(w[1], 11, r"15-8\cos60^\circ = 11")
for A, B, ph in ((3, 5, 40), (7, 2, 130)): w = vsum((A, 0), pol(B, ph)); assert abs(hyp(*w) - sqrt(A * A + B * B + 2 * A * B * cos(ph))) < 1e-9 and abs(hyp(*w) / sin(ph) - A / sin(ang(w, pol(B, ph)))) < 1e-9 and abs(hyp(*w) / sin(ph) - B / sin(ang(w, (1, 0)))) < 1e-9
ck(hyp(5 - 1, -2 + 5), 5, r"\sqrt{16+9} = \mathbf{5}$."); ck(hyp(6, -7), 9.22, r"\mathbf{9.22}")
L = [hyp(*vsum((8, 0), pol(5, a))) for a in range(0, 361)]; ck(max(L), 13, r"\mathbf{13\ m}"); ck(min(L), 3, r"\mathbf{3\ m}$.\n> 2. **No.**".replace("\\n", "\n")); ck(ang((1, 1), (1, -1)), 90, r"\mathbf{90^\circ}")
ck(60 * sin(20), 20.5, r"\mathbf{20.5\ m\,s^{-1}}"); ck(60 * cos(20), 56.4, r"\mathbf{56.4\ m\,s^{-1}}"); ph = root(lambda q: hyp(*vsum((1, 0), pol(1, q))) - 1, 1, 179); ck(ph, 120, r"\mathbf{120^\circ}"); ck(hyp(1 - cos(ph), -sin(ph)), 1.73, r"\mathbf{1.73}")
# ---- 3.3 motion in a plane
f = lambda t: (4 * t, 1.5 * t * t); v = d1(f, 1); ck(hyp(*v), 5, r"\sqrt{16+9} = \mathbf{5\ m\,s^{-1}}$.\n3. Direction".replace("\\n", "\n")); ck(d2(f, 1)[1], 3, r"\mathbf{3}\,\hat{j}", .001); ck(atan2(v[1], v[0]), 36.9, r"\mathbf{36.9^\circ}$ above the $x$-axis")
s = fly((6, 0), lambda x, *_: x >= 40, a=(2, 3)); ck(s[1], 24, r"\mathbf{24\ m}$.\n3. $v_x = 6+8".replace("\\n", "\n")); ck(hyp(s[2], s[3]), 18.4, r"\mathbf{18.4\ m\,s^{-1}}")
f = lambda t: (t * t, 2 * t); ck(hyp(*d1(f, 2)), 4.47, r"\sqrt{20} = \mathbf{4.47\ m\,s^{-1}}"); ck(d2(f, 2)[0], 2, r"\mathbf{2\ m\,s^{-2}}$ along", .001); says(all(abs(f(t)[0] - f(t)[1] ** 2 / 4) < 1e-9 for t in (1, 2, 3.7)), r"\boldsymbol{x = \dfrac{y^2}{4}}")
s = fly((0, 8), lambda x, y, vx, vy, t: hyp(vx, vy) >= 10, a=(6, 0)); ck(s[4], 1, r"t = \mathbf{1\ s}", .003); ck(s[0], 3, r"= \mathbf{3\ m}$. North", .003); ck(s[1], 8, r"8\times1 = \mathbf{8\ m}")
# ---- 3.4 projectiles
s = fly((15, 0), down(0), (0, 80)); ck(s[4], 4, r"\mathbf{4\ s}"); ck(s[0], 60, r"\mathbf{60\ m}"); ck(hyp(s[2], s[3]), 42.7, r"\mathbf{42.7\ m\,s^{-1}}"); ck(atan2(-s[3], s[2]), 69.4, r"\mathbf{69.4^\circ}$ below the horizontal")
s = fly(pol(20, 30), down(0)); ck(s[4], 2, r"\mathbf{2\ s}$.\n3. $H".replace("\\n", "\n")); ck(s[5], 5, r"\mathbf{5\ m}$.\n4. $R".replace("\\n", "\n")); ck(s[0], 34.6, r"\mathbf{34.6\ m}")
s = fly(pol(20, 30), down(0), (0, 15)); ck(s[4], 3, r"so $t = 3\ \text{s}$"); ck(s[0], 52.0, r"\mathbf{52.0\ m}"); ck(hyp(s[2], s[3]), 26.5, r"\mathbf{26.5\ m\,s^{-1}}")
u = root(lambda q: fly(pol(q, 15), down(0))[0] - 50, 10, 60); ck(fly(pol(u, 45), down(0))[0], 100, r"\mathbf{100\ m}")
ck(best(lambda a: fly(pol(20, a), down(0), dt=2e-3)[0], 5, 85, 40), 45, r"So the longest throw is at $\theta = 45^\circ$", .02)
s = fly((200, 0), down(0), (0, 1500), (0, -9.8)); ck(atan2(1500, s[0]), 23.2, r"\mathbf{23.2^\circ}"); ck(s[4], 17.5, r"t = 17.5\ \text{s}"); ck(s[0], 3500, r"200\times17.5 = 3500")
ck(10 * cos(60) - 18 / 3.6, 0, r"They are equal."); R = lambda a: sin(2 * a); says(R(80) < R(45) > R(10), r"With $80^\circ$ and $45^\circ$ the first goes less far, with $45^\circ$ and $10^\circ$ farther")
th = root(lambda a: (lambda s: s[5] / s[0] - 15 / 60)(fly(pol(20, a), down(0), dt=1e-3)), 10, 80); ck(th, 45, r"\theta = \mathbf{45^\circ}$.\n> 3. At".replace("\\n", "\n"), .003); ck(root(lambda q: fly(pol(q, 45), down(0), dt=1e-3)[0] - 60, 10, 40), 24.5, r"\mathbf{24.5\ m\,s^{-1}}")
# ---- 3.5 circles (positions differentiated)
circ = lambda r, w: (lambda t: (r * math.cos(w * t), r * math.sin(w * t)))
w = 120 / 60 * 2 * pi; f = circ(.5, w); ck(w, 12.6, r"\mathbf{12.6\ rad\,s^{-1}}"); ck(hyp(*d1(f, .3)), 6.28, r"\mathbf{6.28\ m\,s^{-1}}"); ck(hyp(*d2(f, .3, 1e-4)), 79.0, r"\mathbf{79.0\ m\,s^{-2}}"); ck(79 / 9.8, 8, "about 8 times $g$", .02); a, p = d2(f, .3), f(.3); says(abs(a[0] * p[1] - a[1] * p[0]) < 1e-2 and a[0] * p[0] < 0, "pointing **to the centre**")
ck(hyp(*d2(circ(1000, .01), 40, 1)), .1, r"\mathbf{0.1\ m\,s^{-2}}", .001); w = 2 * pi / 86400; ck(w, 7.27e-5, r"7.27\times10^{-5}\ \text{rad"); a = hyp(*d2(circ(6.4e6, w), 0, 100)); ck(a, .034, r"\mathbf{0.034\ m\,s^{-2}}"); ck(9.8 / a, 290, r"\dfrac{g}{290}", .01); says(abs(hyp(*d2(circ(6.4e6 * cos(40), w), 0, 100)) - a * cos(40)) < 1e-5, r"\mathbf{0.034}\cos\lambda")
w = 2 * pi / (365 * 86400); ck(w, 1.99e-7, r"1.99\times10^{-7}"); a = hyp(*d2(circ(1.5e11, w), 0, 1e4)); ck(a, .0060, r"\mathbf{0.0060\ m\,s^{-2}}", .01); ck(9.8 / a, 1650, r"\dfrac{g}{1650}", .01)
f = circ(6, 2 * pi / 60); a, b = d1(f, 0), d1(f, 15); ck(hyp(*a), .628, r"\mathbf{0.628\ cm\,s^{-1}}"); ck(hyp(b[0] - a[0], b[1] - a[1]), .889, r"\mathbf{0.889\ cm\,s^{-1}}")
# ---- JEE: relative velocity
r = (2, -4); says(r[0] - 2 == 0 and abs((5 - r[0]) / -r[1] - 3 / 4) < 1e-12, r"p = 2\ \text{m s}^{-1}$. The rain drifts east"); ck(hyp(*r), 4.47, r"\sqrt{2^2+4^2} = \mathbf{4.47\ m\,s^{-1}}"); ck(ang(r, (0, -1)), 26.6, r"\mathbf{26.6^\circ}$ from the vertical")
def cross(d, u, v, a): """Head a degrees upstream of straight across: time and drift."""; t = d / (v * cos(a)); return t, (u - v * sin(a)) * t
a = best(lambda a: cross(120, 3, 5, a)[0], -80, 80, sign=-1); t, x = cross(120, 3, 5, a); ck(t, 24, r"\mathbf{24\ s}"); ck(cross(120, 3, 5, 0)[1], 72, r"\mathbf{72\ m}$ downstream"); a = root(lambda a: cross(120, 3, 5, a)[1], 0, 80); ck(a, 36.9, r"\mathbf{36.9^\circ}$ upstream of straight"); ck(cross(120, 3, 5, a)[0], 30, r"\mathbf{30\ s}")
a = best(lambda a: cross(120, 5, 3, a)[1], 0, 85, sign=-1); ck(a, 36.9, r"\gamma = \mathbf{36.9^\circ}$"); ck(cross(120, 5, 3, a)[1], 160, r"\mathbf{160\ m}")
def nearest(pa, va, pb, vb, T): g = lambda t: math.dist((pa[0] + va[0] * t, pa[1] + va[1] * t), (pb[0] + vb[0] * t, pb[1] + vb[1] * t)); t = best(g, 0, T, sign=-1); return g(t), t
d, t = nearest((0, 0), (0, 20), (25, 0), (-15, 0), 3); ck(d, 20, r"\mathbf{20\ km}"); ck(t * 60, 36, r"\mathbf{36\ min}")
v = (25 * .8, 25 * .6); s = fly(v, lambda x, *_: x >= 40); ck(s[1], 10, r"\mathbf{10\ m}$ above the ground"); ck(30 - 5 * s[4] ** 2, s[1], "It is hit", .001); t = fly((0, 0), down(0), (0, 30))[4]; ck(t, 2.45, r"= 2.45\ \text{s}"); ck(50 / t, 20.4, r"\mathbf{20.4\ m\,s^{-1}}")
s = fly(pol(sqrt(160), 45), down(0)); ck(s[0], 16, r"R = \mathbf{16\ m}"); f = proj(sqrt(160), 45); says(all(abs(f(x / (sqrt(160) * cos(45)))[1] - 3) < 1e-9 for x in (4, 12)), r"\tan\theta = 1$ and $\theta = \mathbf{45^\circ}$.\n3. $v_0".replace("\\n", "\n")); ck(sqrt(160), 12.6, r"\mathbf{12.6\ m\,s^{-1}}")
at = lambda v, th, x, g=10: x * tan(th) - g * x * x / (2 * (v * cos(th)) ** 2)
ck(root(lambda a: at(20, a, 20) - 10, 20, 60), 45, r"\theta = \mathbf{45^\circ}$ or"); ck(root(lambda a: at(20, a, 20) - 10, 64, 85), 71.6, r"\mathbf{71.6^\circ}"); a = best(lambda a: at(20, a, 20), 5, 88); ck(at(20, a, 20), 15, r"\mathbf{15\ m}$, at"); ck(tan(a), 2, r"\dfrac{400}{200} = 2", .001)
f = proj(20, 60); v0 = d1(f, 0); ck(root(lambda t: sum(p * q for p, q in zip(v0, d1(f, t))), .1, 3.4), 2.31, r"10\sin60^\circ} = \mathbf{2.31\ s}"); turn = lambda th: ang(d1(proj(20, th), 0), d1(proj(20, th), 4 * sin(th))); ck(root(lambda q: turn(q) - 90, 10, 80), 45, r"the angle must be $\mathbf{45^\circ}$ **or more**", .001)
L, t = on_slope(20, 30, 60); ck(t, 2.31, r"10\cos30^\circ} = \mathbf{2.31\ s}"); ck(L, 26.7, r"\mathbf{26.7\ m}$.\n4.".replace("\\n", "\n")); ck(best(lambda q: on_slope(20, 30, q)[0], 35, 88), 60, r"so this is the best angle", .001)
for al in (10, 25, -20): b = best(lambda q: on_slope(20, al, q)[0], al + 2, 88); assert abs(b - al - (45 - al / 2)) < .01 and abs(on_slope(20, al, b)[0] - 40 / (1 + sin(al))) < 1e-6
al = -math.degrees(math.atan(.75)); L, t = on_slope(15, al, 0); ck(t, 2.25, r"t = 2.25\ \text{s}"); ck(L, 42.2, r"\mathbf{42.2\ m}"); f = proj(15, 0); ck(best(lambda t: f(t)[1] * cos(al) - f(t)[0] * sin(al), 0, 2.25), 1.125, r"\mathbf{1.125\ s}")
arc = lambda t: (50 * math.cos((10 * t + .75 * t * t) / 50), 50 * math.sin((10 * t + .75 * t * t) / 50)); a = d2(arc, 0); ck(hyp(*a), 2.5, r"\mathbf{2.5\ m\,s^{-2}}", .001); ck(ang(a, (-1, 0)), 36.9, r"\dfrac{1.5}{2} = \mathbf{36.9^\circ}")
f = proj(20, 60); ck(rho(f, sqrt(3)), 10, r"\mathbf{10\ m}$.\n2. (b)".replace("\\n", "\n")); ck(rho(f, 0), 80, r"\mathbf{80\ m}$.\n\nThe path".replace("\\n", "\n"), .001)
# ---- JEE practice
ck(root(lambda q: hyp(*vsum((1, 0), pol(1, q))) - 1, 91, 179), 120, r"equilateral triangle: $120^\circ$"); says(all(abs(hyp(*vsum((3, 0), pol(2, q))) - hyp(*vsum((3, 0), pol(-2, q)))) > .01 for q in (30, 60, 120, 150)) and abs(hyp(3, 2) - hyp(3, -2)) < 1e-12, "either the vectors are **perpendicular**")
r = (5, -5); says(r[0] - 5 == 0 and abs(ang((r[0] - 10, r[1]), (0, -1)) - 45) < 1e-9, "so $q = 5$"); ck(hyp(*r), 7.07, r"\mathbf{7.07\ m\,s^{-1}}"); ck(ang(r, (0, -1)), 45, r"\mathbf{45^\circ}$ to the vertical, moving")
ck(hyp(4, 3), 5, r"\mathbf{5\ m\,s^{-1}}$, at"); ck(atan2(3, 4), 36.9, r"\mathbf{36.9^\circ}$ east of north"); a = root(lambda a: cross(1, 3, 4, a)[1], 0, 80); ck(a, 48.6, r"\mathbf{48.6^\circ}$ west"); ck(1 / cross(1, 3, 4, a)[0], 2.65, r"\mathbf{2.65\ m\,s^{-1}}")
d, t = nearest((-100, 0), (10, 0), (0, -50), (0, 10), 20); ck(d, 35.4, r"\mathbf{35.4\ m}"); ck(t, 7.5, r"t = 7.5\ \text{s}")
s = fly((9, 0), down(0), (0, 9)); ck(s[4], 1.34, r"= 1.34\ \text{s}"); ck(s[0], 12.1, r"\mathbf{12.1\ m}")
f = lambda x: sqrt(3) * x - .2 * x * x; ck(atan2(f(1e-7), 1e-7), 60, r"\theta = \mathbf{60^\circ}$.\n> 2.".replace("\\n", "\n")); ck(fly(pol(10, 60), down(0))[0], 8.66, r"\mathbf{8.66\ m}"); says(abs(at(10, 60, 4) - f(4)) < 1e-9, r"\mathbf{10\ m\,s^{-1}}$.\n> 3. $y = 0$".replace("\\n", "\n"))
vy1, vy2 = 10, 15; v = hyp(10, 15); a1, a2 = math.degrees(math.asin(10 / v)), math.degrees(math.asin(15 / v)); s1, s2 = fly(pol(v, a1), down(0)), fly(pol(v, a2), down(0)); ck(s1[4], 2, r"after $2\ \text{s}$"); ck(s2[4], 3, r"and $3\ \text{s}$ in the other"); ck(s1[0], 30, r"\mathbf{30\ m}"); ck(s2[0], 30, r"\mathbf{30\ m}"); ck(s1[5] + s2[5], 16.25, r"\mathbf{16.25\ m}")
t = root(lambda t: ang((3, -10 * t), (-4, -10 * t)) - 90, .01, 3); ck(t, .346, r"t = 0.346\ \text{s}"); ck(7 * t, 2.42, r"\mathbf{2.42\ m}")
Rr = lambda v, u, th: fly((v * cos(th) + u, v * sin(th)), down(0), dt=1e-3)[0]; run = lambda v, u, th: 2 * v * sin(th) * (v * cos(th) + u) / 10
says(abs(Rr(10, 4, 50) - run(10, 4, 50)) < .03, r"\boldsymbol{\dfrac{2v_0\sin\theta\,(v_0\cos\theta+u)}{g}}"); says(abs(fly((10 * cos(50) + 4, 10 * sin(50)), down(0))[4] - 2 * sin(50)) < 1e-3, r"\boldsymbol{\dfrac{2v_0\sin\theta}{g}}"); says(abs(tan(atan2(10 * sin(50), 10 * cos(50) + 4)) - sin(50) / (cos(50) + .4)) < 1e-9, r"\boldsymbol{\dfrac{v_0\sin\theta}{v_0\cos\theta+u}}")
ck(best(lambda q: run(10, 10, q), 5, 88), 60, r"\theta = \mathbf{60^\circ}$. When the running"); says(abs(cos(best(lambda q: run(10, 4, q), 5, 88)) - (-4 + sqrt(16 + 800)) / 40) < 1e-6, r"\dfrac{-u+\sqrt{u^2+8v_0^2}}{4v_0}")
tot = lambda m: (lambda q: m / 2 + 2 * 125 * sin(q) / 10)(root(lambda q: at(125, q, 800 - m) - 500, 45 + m * .0, best(lambda q: at(125, q, 800 - m), 20, 88)) if at(125, 45, 800 - m) < 500 else 53.1301)
ck(tot(0), 20.05, r"\mathbf{20.05\ s}", 2e-4); says(all(tot(m) > tot(0) for m in (.01, .1, 1, 5, 20, 49)), "**don't move**"); q = root(lambda q: at(125, q, 800) - 500, 40, 60); ck(tan(q), 1.342, r"\tan\theta = 1.342$"); ck(tan(root(lambda q: at(125, q, 800) - 500, 64, 85)), 2.564, "$2.564$"); ck(125 * sin(q), 100.24, r"v_y = 100.24", 5e-5); ck(sin(q), .802, r"\sin\theta = 0.802")
says(0 < 2 * 125 * sin(q) / 10 - 20 < .05, r"at most $0.05\ \text{s}$"); ck(50 / 2 + 20, 45, r"the total is $45\ \text{s}$"); f = proj(125, q); says(max(f(i / 100)[1] for i in range(2005)) > 500 and 740 < 125 ** 2 * sin(2 * q) / 20 < 800, "passes its top just before the ridge")
v, dx = 30, 25; Rm = v * v / 10; h45 = -at(v, 45, Rm + dx); says(abs(h45 - dx * (1 + dx / Rm)) < 1e-9, r"\boldsymbol{\Delta x\left(1+\dfrac{\Delta x}{R_m}\right)}"); b = best(lambda q: at(v, q, Rm + dx), 5, 80); says(abs(-at(v, b, Rm + dx) - dx * (1 + dx / (2 * Rm))) < 1e-9 and -at(v, b, Rm + dx) < h45, r"\boldsymbol{\Delta x\left(1+\dfrac{\Delta x}{2R_m}\right)}"); says(abs(tan(b) - Rm / (Rm + dx)) < 1e-5, r"\dfrac{R_m}{R_m+\Delta x}")
b = best(lambda q: on_slope(20, 30, q)[0], 32, 88); ck(on_slope(20, 30, b)[0], 26.7, r"\dfrac{40}{1.5} = \mathbf{26.7\ m}"); ck(b, 60, r"throw at $\mathbf{60^\circ}$", .001); b = best(lambda q: on_slope(20, -30, q)[0], -20, 88); ck(on_slope(20, -30, b)[0], 80, r"\mathbf{80\ m}$. The downhill"); ck(b, 30, r"is $\mathbf{30^\circ}$ above", .001)
for al in (15, 25, 40): inc = (0, -12); n = (sin(al), cos(al)); k = inc[0] * n[0] + inc[1] * n[1]; o = (inc[0] - 2 * k * n[0], inc[1] - 2 * k * n[1]); L = on_slope(12, -al, atan2(o[1], o[0]))[0]; says(abs(L - 4 * 144 * sin(al) / 10) < 1e-6, r"\boldsymbol{\dfrac{4v_0^2\sin\alpha}{g}}")
ways = min(math.dist((0, 0), (75, y)) + math.dist((75, y), (100, 100)) for y in [i / 10 for i in range(0, 251)]); ck(root(lambda v: 100 * sqrt(2) - 50 * sqrt(2) + 50 * sqrt(2) / v - ways, .1, 1), .81, r"\mathbf{0.81\ m\,s^{-1}}"); ck(ways, 50 * sqrt(10), r"Time: $50\sqrt{10}$", 1e-9)
f = lambda t: (15 * t, 20 * t - 5 * t * t); sp = lambda t: hyp(*d1(f, t)); ck((sp(1.001) - sp(.999)) / .002, -5.55, r"\mathbf{-5.55\ m\,s^{-2}}"); ck(rho(f, 1), 39.1, r"\mathbf{39.1\ m}"); ck(sp(1), 18.0, r"\sqrt{325} = 18.0"); ck(10 * 15 / sp(1), 8.32, "= 8.32$")
f = lambda t: (4 * math.cos(2 * t), 3 * math.sin(2 * t)); says(all(abs(f(t)[0] ** 2 / 16 + f(t)[1] ** 2 / 9 - 1) < 1e-12 for t in (.1, .7, 2)), r"\boldsymbol{\dfrac{x^2}{16}+\dfrac{y^2}{9} = 1}"); says(all(abs(d2(f, t)[i] + 4 * f(t)[i]) < 1e-3 for t in (.1, .7, 2) for i in (0, 1)), r"= -4\vec{r}"); ck(rho(f, 0), 2.25, r"\mathbf{2.25\ m}", .001)
arc = lambda t: (4 * math.cos(t * t / 4), 4 * math.sin(t * t / 4)); t = root(lambda t: ang(d1(arc, t), d2(arc, t)) - 45, .5, 3); ck(t, 1.41, r"\mathbf{1.41\ s}"); ck(t * t, 2, r"\mathbf{2\ m}", .001)
def chase(n, side, v, dt=1e-3):
    R = side / (2 * math.sin(pi / n)); p = [(R * math.cos(2 * pi * i / n), R * math.sin(2 * pi * i / n)) for i in range(n)]; T = 0
    while math.dist(p[0], p[1]) > .02: p = [(a[0] + (b[0] - a[0]) * v * dt / math.dist(a, b), a[1] + (b[1] - a[1]) * v * dt / math.dist(a, b)) for a, b in zip(p, p[1:] + p[:1])]; T += dt
    return T
ck(chase(4, 10, 2), 5, r"\mathbf{5\ s}", .005)
# ---- exercises
ck(2 * 200, 400, r"\mathbf{400\ m}"); ck((2 + sum(math.dist(circ(1, 1)(pi / 2 * i / 999), circ(1, 1)(pi / 2 * (i + 1) / 999)) for i in range(999))) * 6, 21.4, r"\mathbf{21.4\ km\,h^{-1}}$.\n\n### 10".replace("\\n", "\n")); ck(2 + pi / 2, 3.571, "= 3.571")
P = [(0, 0)]
for i in range(8): P.append(vsum(P[-1], pol(500, 60 * i)))
ck(hyp(*P[3]), 1000, r"\mathbf{1000\ m}"); ck(atan2(P[3][1], P[3][0]), 60, r"at $\mathbf{60^\circ}$ to the left"); ck(hyp(*P[6]), 0, r"Displacement $\mathbf{0}$"); ck(hyp(*P[8]), 866, r"\mathbf{866\ m}"); ck(atan2(P[8][1], P[8][0]), 30, r"at $\mathbf{30^\circ}$ to the left")
ck(23 / (28 / 60), 49.3, r"\mathbf{49.3\ km\,h^{-1}}"); ck(10 / (28 / 60), 21.4, r"\dfrac{10}{0.467} = \mathbf{21.4\ km\,h^{-1}}")
th = root(lambda q: fly(pol(40, q), down(0), a=(0, -9.8), dt=1e-3)[5] - 25, 10, 60); ck(fly(pol(40, th), down(0), a=(0, -9.8))[0], 150.5, r"\mathbf{150.5\ m}", .001); ck(sin(th), .553, r"\sin\theta = 0.553", .002); ck(fly(pol(40, 45), down(0), a=(0, -9.8))[5], 40.8, r"= 40.8\ \text{m}")
v = root(lambda q: fly(pol(q, 45), down(0), a=(0, -9.8), dt=1e-3)[0] - 100, 10, 60); ck(fly((0, v), down(0), a=(0, -9.8))[5], 50, r"\mathbf{50\ m}")
ck(hyp(*d2(circ(.8, 2 * pi * 14 / 25), .2, 1e-4)), 9.9, r"\mathbf{9.9\ m\,s^{-2}}"); ck(2 * pi * 14 / 25, 3.52, r"3.52\ \text{rad"); a = hyp(*d2(circ(1000, .25), 1, .01)); ck(a, 62.5, r"\mathbf{62.5\ m\,s^{-2}}", .001); ck(a / 9.8, 6.4, r"\mathbf{6.4}$ times")
f = lambda t: (3 * t, -2 * t * t); v = d1(f, 2); ck(hyp(*v), 8.54, r"\mathbf{8.54\ m\,s^{-1}}"); ck(atan2(-v[1], v[0]), 69.4, r"\dfrac{8}{3} = \mathbf{69.4^\circ}"); says(all(abs(d1(f, t)[0] - 3) < 1e-6 and abs(d1(f, t)[1] + 4 * t) < 1e-6 for t in (1, 3)), r"\boldsymbol{3.0\,\hat{i}-4.0t\,\hat{j}}"); says(abs(d2(f, 1)[1] + 4) < 1e-4, r"\boldsymbol{-4.0\,\hat{j}}")
s = fly((0, 10), lambda x, *_: x >= 16, a=(8, 2)); ck(s[4], 2, r"t = \mathbf{2\ s}"); ck(s[1], 24, r"\tfrac{1}{2}(2)(4) = \mathbf{24\ m}"); ck(hyp(s[2], s[3]), 21.3, r"\mathbf{21.3\ m\,s^{-1}}")
p, q = hyp(2, 3) * cos(ang((2, 3), (1, 1))), hyp(2, 3) * cos(ang((2, 3), (1, -1))); ck(p, 3.54, r"\mathbf{3.54}"); ck(q, -.71, r"\mathbf{-0.71}"); ck(hyp(1, 1), 1.41, r"\sqrt{2} = \mathbf{1.41}"); ck(atan2(1, 1), 45, r"at $\mathbf{45^\circ}$ above"); ck(-atan2(-1, 1), 45, r"the second $\mathbf{45^\circ}$ below")
far = lambda m: 3400 * (tan(m + 15) - tan(m - 15)); m = best(far, -50, 50, sign=-1); ck(far(m) / 10, 182, r"\mathbf{182\ m\,s^{-1}}"); says(abs(m) < .01, "this is the least speed that fits"); ck(far(0), 1822, r"AB = 1822")
print(f"notes: {count} statements recomputed, all agree")

# ---- tests
def wall(v, x): return max(at(v, q / 100, x) for q in range(100, 8900))
on = lambda x, y, vx, vy, t: t > .1 and y <= x / 2                      # the slope with tan = 1/2
def up(b, d=1e-4): return fly(pol(20, math.degrees(math.atan(.5)) + b), on, dt=d)
b4 = root(lambda b: ang(up(b, 1e-3)[2:4], (2, 1)) - 90, 20, 70); h4 = up(b4); n4 = (-1 / sqrt(5), 2 / sqrt(5)); vn = h4[2] * n4[0] + h4[3] * n4[1]
back = fly((h4[2] - 2 * vn * n4[0], h4[3] - 2 * vn * n4[1]), lambda x, y, vx, vy, t: on(x, y, vx, vy, t) or x <= 0, (h4[0], h4[1] + 1e-6)); assert hyp(back[0], back[1]) < .02
two = lambda t: (proj(20, 30)(t), proj(20, 60)(t)); gapv = [math.dist(*two(t + .1)) - math.dist(*two(t)) for t in (.1, .7, 1.8)]
def square(v): return ang(fly((v, 0), lambda x, y, *_: y <= max(0, x - 20), (0, 40), dt=1e-3)[2:4], (1, 1)) - 90
def swim(a, dt=2e-3):                                                  # points a degrees upstream; the current is a triangle
    x = y = t = 0.0
    while y < 60: x += (3 * (1 - abs(y - 30) / 30) - 2.5 * sin(a)) * dt; y += 2.5 * cos(a) * dt; t += dt
    return x, t
def slow(v=4.0, t=0.0, dt=1e-5):
    while v > 1: m = v - v * v / 2 * dt / 2; v -= m * m / 2 * dt; t += dt
    return t
v10 = root(lambda v: wall(v, 9) - 12, 12, 30); a10 = max(range(100, 8900), key=lambda q: at(v10, q / 100, 9)) / 100
tr = circ(35, 7 / 35); half = 22 / 7 * 35 / 7
def reach(v, h): return max(fly(pol(v, q), down(0), (0, h), dt=2e-3)[0] for q in range(5, 60))
par = lambda t: (3 * t, 4 * t - t * t); r8 = lambda t: (2 * math.cos(t ** 3 / 6), 2 * math.sin(t ** 3 / 6)); pr = proj(20, 50); spd = lambda f, t: hyp(*d1(f, t)); rr = [rho(pr, i * .01) for i in range(0, 300)]; tp = 2 * sin(50)
T = {(1, 1): hyp(8, 6), (1, 3): hyp(4 - 1, 1 + 3), (1, 4): pol(40, 30)[1], (1, 6): fly((3, 0), down(0), (0, 1.25))[0], (1, 7): fly(pol(30, 30), down(0))[4], (1, 8): [abs(sin(2 * q) - sin(50)) < 1e-9 for q in (65, 50, 75)] + [False], (1, 9): hyp(*d2(circ(2, 2), 1)), (1, 10): spd(lambda t: (3 * t, 2 * t * t), 1),
     (2, 1): hyp(*vsum((6, 0), pol(10, 60))), (2, 2): root(lambda c: ang((4, 3), (6, c)) - 90, -50, 50), (2, 3): [spd(pr, 2 * tp * .5) < spd(pr, 2 * tp * k) for k in (.14, .8)], (2, 4): root(lambda q: (lambda s: s[5] / s[0] - .25)(fly(pol(20, q), down(0), dt=1e-3)), 10, 80), (2, 5): hyp(*fly((30, 0), lambda *q: q[4] >= 4)[2:4]), (2, 6): fly((15, 25), down(0))[0], (2, 7): cross(80, 3, 5, root(lambda a: cross(80, 3, 5, a)[1], 0, 80))[0],
     (2, 8): hyp(*d2(circ(1, 2), 0)) / hyp(*d2(circ(2, .5), 0)), (2, 9): [abs(math.dist(d1(circ(1, 1), 0), d1(circ(1, 1), pi)) - 2) < 1e-6], (2, 10): fly((0, 4), down(0), a=(6, -2))[0],
     (3, 1): hyp(6, 6), (3, 2): nearest((0, 0), (4, 0), (0, 50), (0, -3), 40)[0], (3, 3): root(lambda v: at(v, 45, 20) - (20 - 10), 5, 50), (3, 4): root(lambda t: sum(a * b for a, b in zip((12, 16), (12, 16 - 10 * t))), 0, 3.2), (3, 5): hyp(*d2(lambda t: (100 * math.cos((20 * t - 1.5 * t * t) / 100), 100 * math.sin((20 * t - 1.5 * t * t) / 100)), 0)), (3, 6): [abs(cross(90, 5, 3, 0)[0] - 30) < 1e-9, all(cross(90, 5, 3, q)[1] > 0 for q in range(-80, 81))],
     (3, 7): math.dist(proj(10, 90)(2), proj(10, 0)(2)), (3, 8): root(lambda k: 10 * k - 100 * (c8 := (40 * k - 8) / 1600) - 8, 0, 5), (3, 9): math.dist(d1(tr, 0), d1(tr, pi * 35 / 7)) / half, (3, 10): root(lambda h: ang((20, fly((20, 0), down(0), (0, h), dt=1e-3)[3]), (1, 1)) - 90, 1, 100),
     (4, 1): [abs(tp - rr.index(min(rr)) * .01) < .02, abs(rho(pr, tp) - (20 * cos(50)) ** 2 / 10) < .01, abs(rho(pr, 0) - 400 / (10 * cos(50))) < .1, max(rr) - min(rr) > 1], (4, 2): [max(gapv) - min(gapv) < 1e-6 and gapv[0] > 0, all(abs(abs(atan2(q[1] - p[1], p[0] - q[0])) - 45) < 1e-6 for p, q in map(two, (.1, 1, 1.9))), all(ang(d1(proj(20, 30), i / 100), d1(proj(20, 60), i / 100)) < 89 for i in range(1, 200)), all(two(i / 100)[1][1] > two(i / 100)[0][1] for i in range(1, 200))],
     (4, 3): b4, (4, 4): hyp(h4[0], h4[1]), (4, 5): h4[4] + back[4], (4, 6): root(square, 12, 30), (4, 7): swim(root(lambda a: swim(a)[0], 5, 80))[1], (4, 8): slow(), (4, 9): chase(3, 6, 2), (4, 10): fly(pol(v10, a10), down(0))[0] - 9}
n = 0
for i, lev in enumerate(TESTS, 1):
    for j, q in enumerate(lev["q"], 1):
        if (i, j) in T:
            val = T[i, j]
            if isinstance(val, list): assert all(val) or (i, j) == (1, 8) and val == [True, False, False, False], (i, j, val)
            else: assert "n" in q and abs(val - q["n"]) <= max(q.get("tol", 0), .006 * abs(q["n"]), .005), (i, j, val, q["n"])
            n += 1
        else: assert (i, j) in {(1, 2), (1, 5)}, (i, j); n += 1     # ideas only: what is a vector; state at the top of a flight
print(f"tests: {n} of 40 recomputed (2 are idea questions)")
