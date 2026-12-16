"""Recompute every numerical answer in class 11 physics Ch 6 (notes and tests).   .venv/bin/python tools/verify/class11_physics_6.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The routes differ
from those in the notes: moments of inertia and centres of mass are added up over thousands of small pieces, rolling and falling bodies are
stepped in time from the force and torque laws, collisions are solved as sets of linear equations, and letters are tested with odd numbers."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "6.system-of-particles-and-rotational-motion"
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


# ---- bodies as clouds of small pieces (total mass 1, R = 1 or length 1)
def grid(n): u = (np.arange(n) + .5) / n * 2 - 1; return u
def disc(n=1600): x, y = np.meshgrid(grid(n), grid(n)); k = x ** 2 + y ** 2 < 1; return np.stack([x[k], y[k], 0 * x[k]], 1)
def ring(n=4000): t = np.arange(n) * 2 * pi / n; return np.stack([np.cos(t), np.sin(t), 0 * t], 1)
def ball(n=161): x, y, z = np.meshgrid(grid(n), grid(n), grid(n)); k = x ** 2 + y ** 2 + z ** 2 < 1; return np.stack([x[k], y[k], z[k]], 1)
def shell(n=1000): z = grid(n); r = np.sqrt(1 - z * z); t = np.arange(60) * 2 * pi / 60; return np.stack([np.outer(r, np.cos(t)).ravel(), np.outer(r, np.sin(t)).ravel(), np.repeat(z, 60)], 1)      # equal steps of z have equal areas
def rod(n=4000): u = (np.arange(n) + .5) / n - .5; return np.stack([u, 0 * u, 0 * u], 1)
def plate(a, b, n=400): x, y = np.meshgrid(grid(n) * a / 2, grid(n) * b / 2); return np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1)
def I(pts, axis="z", at=(0, 0, 0)):
    i, j = {"x": (1, 2), "y": (0, 2), "z": (0, 1)}[axis]; return float(np.mean((pts[:, i] - at[i]) ** 2 + (pts[:, j] - at[j]) ** 2))
D, RI, B, SH, RO = disc(), ring(), ball(), shell(), rod()
Id, Ir, Ib, Is = I(D), I(RI), I(B), I(SH)
def cm(parts): M = sum(p[0] for p in parts); return [sum(p[0] * p[1][k] for p in parts) / M for k in range(len(parts[0][1]))]
def X(a, b): return a[0] * b[1] - a[1] * b[0] if len(a) == 2 else np.cross(a, b)      # one number in the plane, a vector in space


# ---- 6.2 to 6.4
says(abs(cm([(1, (-3.,)), (3, (1.,))])[0]) < 1e-12, r"$m_1d_1 = m_2d_2$")
x, y = cm([(100, (0, 0)), (150, (.5, 0)), (200, (.25, sqrt(.25 - .0625)))]); ck(x, .28, r"\mathbf{0.28\ m}"); ck(x, 5 / 18, r"\dfrac{5}{18}", .001); ck(y, .19, r"\mathbf{0.19\ m}"); ck(y, 1 / (3 * sqrt(3)), r"\dfrac{1}{3\sqrt{3}}", .001)
ck(.5 * sin(60) / 3, .14, r"$(0.25,\ 0.14)$"); ck(.5 * sin(60), .433, "0.5\\sin60^\\circ = 0.433")
cells = [(i / 50 + .01, j / 50 + .01) for i in range(100) for j in range(100) if not (i >= 50 and j >= 50)]; g = np.mean(cells, 0); ck(g[0], .83, r"\approx \mathbf{0.83\ m}"); ck(g[1], 5 / 6, r"\dfrac{5}{6}", .001)
n = 7; P = [(cos(360 * k / n), sin(360 * k / n)) for k in range(n)]; b = np.mean(P[1:], 0); says(same(b[0], -1 / (n - 1)) and abs(b[1]) < 1e-9, r"\boldsymbol{-\dfrac{\vec{a}}{n-1}}")
v = cm([(2, (6, 0)), (3, (0, 4))]); ck(v[0], 2.4, r"(2.4\,\hat{i}+2.4\,\hat{j})"); ck(v[1], 2.4, r"2.4\,\hat{j}"); ck(hyp(*v), 3.4, r"\mathbf{3.4\ m\,s^{-1}}")
vx, vy = 40, 50; T_ = 2 * vy / 10; x1 = vx * T_ / 2; x2 = x1 + 2 * vx * T_ / 2; ck(x1 / (vx * T_) * 400, 200, r"lands at $200\ \text{m}$"); ck(x2 / (vx * T_) * 400, 600, r"\mathbf{600\ m}")
# ---- 6.5 to 6.7
a, b = (3, -4, 5), (-2, 1, -3); c = X(a, b); ck(np.dot(a, b), -25, r"\mathbf{-25}"); says(list(c) == [7, -1, -5], r"\boldsymbol{7\hat{i}-\hat{j}-5\hat{k}}"); says(list(X(b, a)) == [-7, 1, 5], r"-7\hat{i}+\hat{j}+5\hat{k}"); says(c @ a == 0 == c @ b, "21+4-25 = 0")
t = X((1, -1, 1), (7, 3, -5)); says(list(t) == [2, 12, 10], r"\boldsymbol{(2\hat{i}+12\hat{j}+10\hat{k})}"); says(t @ np.array((7, 3, -5)) == 0, "14+36-50 = 0")
w, r = np.array((0, 0, 2.)), np.array((.3, .4, .9)); says(np.allclose(X(w, r), [d(lambda s: .5 * math.cos(math.atan2(.4, .3) + 2 * s), 0), d(lambda s: .5 * math.sin(math.atan2(.4, .3) + 2 * s), 0), 0]), r"\vec{v} = \vec{\omega}\times\vec{r}")
m, v, aa, yy = 1.3, 2.1, .7, 5.; dl = X((0, yy, aa), (0, -m * v, 0)) - X((0, yy, aa), (0, m * v, 0)); says(np.allclose(dl, (2 * m * v * aa, 0, 0)), r"\boldsymbol{2mva\,\hat{i}}")
L = X((-110, -60), (1, 0)) + X((120, -130), (-1, 0)); says(L == -(130 - 60), r"\boldsymbol{mv(d_2-d_1)}$, **into the page**")
says(X((2, 0), (0, 1)) == 2, r"\boldsymbol{2F\,\hat{k}}"); says(X((2 - 3, 0), (0, 1)) == -1, r"\boldsymbol{-F\,\hat{k}}")
lz = lambda t: 3 * t * 2 * (-10 * t) - (-5 * t * t) * 2 * 3; says(same(lz(1.7), -.5 * 2 * 10 * 3 * 1.7 ** 2), r"\boldsymbol{-\tfrac{1}{2}mgv_0t^2}"); says(same(d(lz, 1.7), -2 * 10 * 3 * 1.7), r"\dfrac{dl_z}{dt} = -mgv_0t")
# ---- 6.8
R1, R2 = lin((1, 1, 98), (.1, .6, .3 * 58.8 + .35 * 39.2)); ck(R1, 54.9, r"\mathbf{54.9\ N}"); ck(R2, 43.1, r"\mathbf{43.1\ N}"); ck(R1 - R2, 11.76, r"11.76\ \text{N}")
h = sqrt(9 - 1); F1, N, f = lin((h, 0, 0, 196 * .5), (0, 1, 0, 196), (1, 0, -1, 0)); ck(F1, 34.6, r"\mathbf{34.6\ N}"); ck(N, 196, r"\mathbf{196\ N}"); ck(hyp(N, f), 199, r"\mathbf{199\ N}"); ck(math.degrees(math.atan2(N, f)), 80, r"\mathbf{80^\circ}", .003); ck(math.degrees(math.atan2(h, 1)), 70.5, "$70.5^\\circ$"); ck(h, 2.83, r"2.83\ \text{m}")
def cube(F): N = 1 - F; return (.5 - F) / N
says(same(cube(.25), 1 / 3), r"x = \boldsymbol{\dfrac{a}{3}}"); says(abs(cube(.5)) < 1e-12 and cube(.4) > 0, r"At $F = \tfrac{1}{2}mg$, $x = 0$")
ck(root(lambda x: 30 * .5 - 20 * x, 0, 5), .75, r"\mathbf{0.75\ m}")
# ---- 6.9, 6.10
for val, k, s in ((Ir, 1, "| $MR^2$ |"), (I(RI, "x"), .5, r"| a diameter | $\tfrac{1}{2}MR^2$ |"), (I(RO), 1 / 12, r"$\tfrac{1}{12}M\ell^2$ |"), (Id, .5, r"| $\tfrac{1}{2}MR^2$ |"), (I(D, "x"), .25, r"| a diameter | $\tfrac{1}{4}MR^2$ |"), (Ib, .4, r"| $\tfrac{2}{5}MR^2$ |"), (Is, 2 / 3, r"I = \tfrac{2}{3}MR^2")): ck(val, k, s, .004)
ck(sqrt(I(RO)), 1 / sqrt(12), r"k = \dfrac{\ell}{\sqrt{12}}", .002); ck(sqrt(I(D, "x")), .5, r"k = \dfrac{R}{2}", .003)
w0, w1 = 1200 * 2 * pi / 60, 3120 * 2 * pi / 60; ck(w0 / pi, 40, r"= 40\pi"); ck(w1 / pi, 104, r"= 104\pi"); al = (w1 - w0) / 16; ck(al, 12.6, r"\mathbf{12.6\ rad\,s^{-2}}"); ck(al / pi, 4, r"\boldsymbol{4\pi}"); ck(integ(lambda t: 1200 / 60 + (3120 - 1200) / 60 * t / 16, 0, 16), 576, r"\mathbf{576}$ turns")
# ---- 6.11, 6.12
J = 20 * Id * .2 ** 2; al = 25 * .2 / J; ck(al, 12.5, r"\mathbf{12.5\ rad\,s^{-2}}", .004); th = 2 / .2; t = sqrt(2 * th / al); ck(.5 * J * (al * t) ** 2, 50, r"K = \tfrac{1}{2}(0.40)(250) = \mathbf{50\ J}"); ck(25 * 2, 50, r"W = 25\times2 = \mathbf{50\ J}"); ck((al * t) ** 2, 250, r"\omega^2 = 2\alpha\theta = 2(12.5)(10) = 250", .004)
th = 20 * pi; al = -400 / (2 * th); ck(al, -3.18, r"-\mathbf{3.18\ rad\,s^{-2}}"); ck(-.5 * al, 1.6, r"\mathbf{1.6\ N\,m}"); ck(.25 * 400, 100, r"1.59\times62.8 = 100\ \text{J}"); ck(th, 62.8, r"62.8\ \text{rad}")
i1, i2, u1, u2 = 2.3, 1.1, 5., -3.; u = (i1 * u1 + i2 * u2) / (i1 + i2); says(same(.5 * i1 * u1 ** 2 + .5 * i2 * u2 ** 2 - .5 * (i1 + i2) * u * u, i1 * i2 / 2 / (i1 + i2) * (u1 - u2) ** 2), r"\boldsymbol{\dfrac{I_1I_2}{2(I_1+I_2)}(\omega_1-\omega_2)^2}")
# ---- Going further
half = ring()[ring()[:, 1] > 0]; ck(half[:, 1].mean(), 2 / pi, r"\boldsymbol{\dfrac{2R}{\pi}}", .002); ck(half[:, 1].mean(), .64, r"\approx 0.64R"); hd = D[D[:, 1] > 0]; ck(hd[:, 1].mean(), 4 / (3 * pi), r"\boldsymbol{\dfrac{4R}{3\pi}}", .003); ck(hd[:, 1].mean(), .42, r"\approx 0.42R")
ck(root(lambda s: 60 * (4 - s) - 180 * s, 0, 4), 1, r"\mathbf{1\ m}$."); says(same(I(D), I(D, "x") + I(D, "y")), "I_z = I_x+I_y"); says(not same(I(B), I(B, "x") + I(B, "y"), .1), "Never use it for a sphere")
at = (.3, -.8, 0); says(same(I(B, "z", at), Ib + .73), r"I = I_{\text{cm}}+Md^2"); ck(I(RO, "z", (.5, 0, 0)), 1 / 3, r"= \dfrac{M\ell^2}{3}", .002)
ck(I(D, "z", (1, 0, 0)), 1.5, r"\boldsymbol{\tfrac{3}{2}MR^2}", .003); ck(I(D, "x", (0, 1, 0)), 1.25, r"\boldsymbol{\tfrac{5}{4}MR^2}", .003); ck(sqrt(I(D, "x", (0, 1, 0))), 1.12, r"\mathbf{1.12}")
ck(4 * I(RO, "z", (0, .5, 0)), 4 / 3, r"\boldsymbol{\tfrac{4}{3}m\ell^2}", .002); ck(integ(lambda x: (1 - x * x) ** 2, -1, 1), 16 / 15, r"\dfrac{16R^5}{15}", .001)
a, T1, T2 = lin((5, 0, 1, 50), (-2, 1, 0, 20), (6 * Id, 1, -1, 0)); ck(a, 3, r"\mathbf{3\ m\,s^{-2}}"); ck(T1, 26, r"\mathbf{26\ N}"); ck(T2, 35, r"\mathbf{35\ N}")
def swing(th0, stop, g=10., l=1., mu=None, dt=2e-5):
    """Rod hinged at one end, th measured from the downward vertical; returns omega, and the hinge force (along the rod towards O, and across)."""
    th, w = math.radians(th0), 0.; end = math.radians(stop); Ih = I(RO, "z", (.5, 0, 0)) * l * l
    while th > end: al = -g * l / 2 * math.sin(th) / Ih; w += al * dt; th += w * dt
    al = -g * l / 2 * math.sin(th) / Ih; return -w, al, l * w * w / 2 + g * math.cos(th), g * math.sin(th) + al * l / 2
_, al, _, F = swing(90, 90); ck(-al / 10, 1.5, r"\boldsymbol{\dfrac{3g}{2\ell}}", .002); ck(F / 10, .25, r"\boldsymbol{\tfrac{1}{4}Mg}$, upward", .004); ck(-al * 1 / 10, 1.5, r"\alpha\ell = \tfrac{3}{2}g", .002)
w, _, F, _ = swing(90, 0); ck(w * w / 10, 3, r"\boldsymbol{\sqrt{\dfrac{3g}{\ell}}}"); ck(F / 10, 2.5, r"\boldsymbol{\tfrac{5}{2}Mg}", .002)
ck(math.degrees(math.atan(.6)), 31, "at $31^\\circ$", .005); ck(root(lambda t: .25 * cos(t) - .5 * sin(t), 0, 60), 26.6, r"\mathbf{26.6^\circ}")
def slope(c, th, g=10.): return lin((1, 1, g * sin(th)), (c, -1, 0))        # a and f/M from force and torque
for c, k, part, s, s2 in ((Ib, 5 / 7, 2 / 7, r"$\tfrac{5}{7}g\sin\theta$ | $\tfrac{2}{7}$", "| Solid sphere"), (Id, 2 / 3, 1 / 3, r"$\tfrac{2}{3}g\sin\theta$ | $\tfrac{1}{3}$", "| Disc, solid cylinder"), (Is, 3 / 5, 2 / 5, r"$\tfrac{3}{5}g\sin\theta$ | $\tfrac{2}{5}$", "| Hollow sphere"), (Ir, .5, .5, r"$\tfrac{1}{2}g\sin\theta$ | $\tfrac{1}{2}$", "| Ring, hollow")):
    ck(slope(c, 25)[0] / (10 * sin(25)), k, s, .003); ck(c / (1 + c), part, s2, .004)
a, f = slope(Ib, 30); ck(a, 3.6, r"\mathbf{3.6\ m\,s^{-2}}"); ck(f / (10 * cos(30)), .16, r"\mathbf{0.165}")
def pull(h, c): return lin((1, -1, 1), (c, 1, h))                           # M = F = R = 1: a and f (forward)
a, f = pull(1, Id); ck(a, 4 / 3, r"\boldsymbol{\dfrac{4F}{3M}}", .002); ck(f, 1 / 3, r"\boldsymbol{+\dfrac{F}{3}}", .003); a, f = pull(0, Id); ck(a, 2 / 3, r"\boldsymbol{\dfrac{2F}{3M}}", .002); ck(f, -1 / 3, r"\boldsymbol{-\dfrac{F}{3}}", .004); says(abs(pull(.5, Id)[1]) < 2e-3, r"At $h = \dfrac{R}{2}$ the friction is zero")
def skid(v, wR, mu, c, g=10., dt=1e-5):
    t = 0.; s = math.copysign(1, v - wR)
    while (v - wR) * s > 0: v -= s * mu * g * dt; wR += s * mu * g / c * dt; t += dt
    return t, v
t, v = skid(7, 0, .2, Ib); ck(t, 1, r"\mathbf{1\ s}", .004); ck(v, 5, r"\mathbf{5\ m\,s^{-1}}"); ck(skid(1, 0, .37, Ib)[1], 5 / 7, r"\boldsymbol{\tfrac{5}{7}v_0}", .003)
w = .5 * 12 / (3 * I(RO, "z", (.5, 0, 0)) + .5); ck(w, 4, r"\mathbf{4\ rad\,s^{-1}}"); ck(36 - .5 * 1.5 * w * w, 24, r"\mathbf{24\ J}"); ck(3 * w * .5 + .5 * w, 8, r"= 8\ \text{kg m s}^{-1}")
def free(M):                                         # ball (m = 1, v0 = 1) hits the end of a free rod (l = 1) elastically: its speed afterwards
    Ic = M * I(RO); return lin((1, M, 0, 1), (.5, 0, Ic, .5), (1, -1, -.5, -1))
M = root(lambda M: free(M)[0], .5, 50); ck(M, 4, r"\mathbf{4}$. Then"); _, V, w = free(M); ck(V, .25, r"\boldsymbol{\dfrac{v_0}{4}}", .002); ck(w, 1.5, r"\boldsymbol{\dfrac{3v_0}{2\ell}}", .002)
# ---- practice 26 to 45
bb = 1.7; lam = lambda x: 1 + bb * x * x; ck(integ(lambda x: x * lam(x), 0, 1) / integ(lam, 0, 1), 3 * (2 + bb) / (4 * (3 + bb)), r"\boldsymbol{\dfrac{3(2+b)}{4(3+b)}}", 1e-5)
qd = hd[hd[:, 0] > 0]; says(same(qd[:, 0].mean(), 4 / (3 * pi), .004) and same(qd[:, 1].mean(), 4 / (3 * pi), .004), r"\boldsymbol{\left(\dfrac{4R}{3\pi},\ \dfrac{4R}{3\pi}\right)}")
u = grid(40) / 2; C = np.stack([q.ravel() for q in np.meshgrid(u, u, u)], 1); says(same(I(C, "z", (.5, .5, 0)), I(C) + .5), r"Md^2 = \tfrac{1}{2}ma^2"); says(same(I(C, "x"), I(C, "y")) and not same(I(C), 2 * I(C, "x"), .1), "**True,** by symmetry")
A_, B_ = .8, 1.25; rec, sq = plate(B_, A_), plate(1, 1); says(I(rec, "x") < I(sq, "x") and I(rec, "y") > I(sq, "y") and same(I(rec) - I(sq), (A_ - B_) ** 2 / 12, .01), r"\tfrac{1}{12}m(a-b)^2>0")
t, v = skid(0, 1, .2, Id); ck(t, 1 / (3 * .2 * 10), r"\boldsymbol{\dfrac{\omega_0R}{3\mu_kg}}", .004); ck(v, 1 / 3, r"\boldsymbol{\dfrac{\omega_0R}{3}}", .004)
def drums(R=.3, F=2., i1=.4, i2=1.9, w=5., dt=1e-4):      # both rims move up at the contact; the faster one drags the slower
    a, b = w, w
    while b * 2 * R > a * R: a += F * R / i1 * dt; b -= F * 2 * R / i2 * dt
    return a / b
ck(drums(), 2, r"\dfrac{\omega_1}{\omega_2} = \mathbf{2}$", .003); ck(1 + 2, 3, "couple of $3RF$")
F = root(lambda F: F * abs(pull(0, Id)[1]) - .37 * 10, 0, 99); ck(F / (.37 * 10), 3, r"\boldsymbol{3\mu_sMg}", .004)
spin = lambda h: (h - 1) / Ib; ck(root(lambda h: spin(h) - 1, 1, 2), 1.4, r"\boldsymbol{\tfrac{7}{5}R}", .002); says(spin(.5) < 0 < 1 < spin(1.5), r"\omega R = \tfrac{5}{4}v"); ck(spin(1.5), 1.25, r"\tfrac{5}{4}v", .004)
a, T_ = lin((1, 1, 1), (Id, -1, 0)); ck(a, 2 / 3, r"\boldsymbol{\tfrac{2}{3}g}", .002); ck(T_, 1 / 3, r"\boldsymbol{\tfrac{1}{3}Mg}", .003)
for c, v, s in ((Ib, 3.16, "3.16"), (Id, 3.06, "3.06"), (Ir, 2.65, "2.65")): a = slope(c, 20)[0]; ck(sqrt(2 * a * .7 / sin(20)), v, rf"\mathbf{{{s}\ m\,s^{{-1}}}}", .002)
w = swing(90, 0, l=1.2)[0]; ck(w * 1.2, 6, r"\mathbf{6\ m\,s^{-1}}"); ck(sqrt(24), 4.9, r"= 4.9\ \text{m s}^{-1}")
ck(root(lambda t: .5 * cos(t) - .5 * sin(t), 1, 89), 45, r"\mathbf{45^\circ}")
L = (120 * Id + 30) * 4 * 2; w = L / (120 * Id * 4); ck(w, 3, r"\mathbf{3\ rad\,s^{-1}}"); ck(.5 * L * w - .5 * L * 2, 360, r"\mathbf{360\ J}", .004)
ck(360 * 40 / (40 + 80 * Id), 180, r"\mathbf{180^\circ}")
v = 2 * .4 / .2; ck(v, 4, r"\mathbf{4\ m\,s^{-1}}"); ck(integ(lambda r: .5 * (.8 / r) ** 2 / r, .2, .4), 3, r"\mathbf{3\ J}"); ck(.5 * v * v / .2, 40, r"\mathbf{40\ N}"); ck(.5 * 4 / .4, 5, r"only $5\ \text{N}$")
def spool(th, R=1., r=.4):                            # torque about the contact point of a unit pull on the thread
    q = (r * cos(th - 90), R + r * sin(th - 90)); return q[0] * sin(th) - q[1] * cos(th)
ck(cos(root(spool, 1, 89)), .4, r"\cos\theta = \boldsymbol{\dfrac{r}{R}}", 1e-6); says(spool(20) < 0 < spool(85), "rolls **towards** the hand")
ck(root(lambda x: 1 - x / I(RO) * .5, 0, .5), 1 / 6, r"\boldsymbol{\dfrac{\ell}{6}}", .001)
w = .5 / I(RO, "z", (.5, 0, 0)); ck(w, 1.5, r"\omega = \boldsymbol{\dfrac{3v}{2\ell}}", .001); ck(I(RO, "z", (.5, 0, 0)) * w * w, .75, r"\boldsymbol{\tfrac{3}{4}}", .001)
ck(49 / (2 * slope(Ib, 15)[0]) * sin(15), 3.43, r"\mathbf{3.43\ m}", .002); ck(49 / 20, 2.45, r"\mathbf{2.45\ m}")
cut = D[(D[:, 0] - .5) ** 2 + D[:, 1] ** 2 > .25]; ck(I(cut) * len(cut) / len(D), 13 / 32, r"\boldsymbol{\tfrac{13}{32}MR^2}", .003)
# ---- exercises
ck(35.5 * 1.27 / 36.5, 1.24, r"\mathbf{1.24\ \textbf{Å}}"); ck(1.27 - 35.5 * 1.27 / 36.5, .03, r"$0.03\ \text{Å}$", .2)
a, b, c = np.array([(1., 2, -1), (3, 0, 2), (-1, 4, 1.5)]); says(same(abs(a @ X(b, c)), abs(np.linalg.det([a, b, c]))), "This is what we had to show"); heron = lambda p, q: (lambda x, y, z: (lambda s: sqrt(s * (s - x) * (s - y) * (s - z)))((x + y + z) / 2))(*map(np.linalg.norm, (p, q, p - q))); says(same(heron(a, b), np.linalg.norm(X(a, b)) / 2), r"\boldsymbol{\tfrac{1}{2}|\vec{a}\times\vec{b}|}")
says(list(X((2, 3, 5), (7, 11, 13))) == [3 * 13 - 5 * 11, 5 * 7 - 2 * 13, 2 * 11 - 3 * 7], r"\boldsymbol{zp_x-xp_z}"); Ls = [X(np.array((1., 0)) - o, (3, 0)) + X(np.array((4., .7)) - o, (-3, 0)) for o in np.random.default_rng(1).normal(size=(5, 2))]; says(np.allclose(Ls, 3 * .7), r"\boldsymbol{mvd}")
t1 = math.degrees(math.asin(.6)); T1, T2, dd = lin((.6, -.8, 0, 0), (.8, .6, 0, 1), (0, 1.2, -1, 0)); ck(dd, .72, r"\mathbf{72\ cm}"); ck(T2, .6, "T_2 = 0.6W"); ck(t1, 36.9, "$36.9^\\circ$"); ck(90 - t1, 53.1, "$53.1^\\circ$")
F, B2 = lin((1, 1, 17640), (1.05, -.75, 0)); ck(F / 2, 3675, r"\mathbf{3675\ N}", 1e-4); ck(B2 / 2, 5145, r"\mathbf{5145\ N}", 1e-4); ck(Ir / Ib, 2.5, r"has $\tfrac{5}{2}$ times the angular speed", .003)
J = 20 * Id / 16; ck(J, .625, r"0.625\ \text{kg m}^2", .003); ck(.5 * J * 1e4, 3125, r"\mathbf{3125\ J}", .003); ck(J * 100, 62.5, r"\mathbf{62.5\ J\,s}", .003)
ck(40 / .4, 100, r"\mathbf{100}$ turns"); ck(.4 * 100 ** 2 / 40 ** 2, 2.5, r"\mathbf{2.5}"); a = 30 / 3; ck(a / .4, 25, r"\mathbf{25\ rad\,s^{-2}}"); ck(a, 10, r"\mathbf{10\ m\,s^{-2}}"); ck(180 * 200 / 1000, 36, r"\mathbf{36\ kW}")
ck(cut[:, 0].mean(), -1 / 6, r"\boldsymbol{\dfrac{R}{6}}", .01); ck(root(lambda m: 10 * 33 - m * 5, 0, 999), 66, r"\mathbf{66\ g}"); K = .5 * 5.3e-26 * 500 ** 2 * 2 / 3; ck(sqrt(2 * K / 1.94e-46), 6.75e12, r"\mathbf{6.75\times10^{12}\ rad\,s^{-1}}")
print(f"notes: {count} values and statements")


# ---- tests: every answer again, by another route than the one in the explanation
def coupled(m1, m2, I_, g=10.): a, Ta, Tb = lin((m1, -1, 0, 0), (m2, 0, 1, m2 * g), (I_, 1, -1, 0)); return a, Ta, Tb
def slipfall(dt=2e-5):                                  # rod on a smooth floor, th from the vertical, M = l = g = 1
    th, w, c = 1e-3, 0., I(RO)
    def acc(th, w): N, al = lin((math.sin(th) / 2, -c, 0), (1, math.sin(th) / 2, 1 - math.cos(th) * w * w / 2)); return N, al
    while th < pi / 2: N, al = acc(th, w); w += al * dt; th += w * dt
    return w, N
w_, N_ = slipfall()
def step_up():
    R, h = .5, .14; th0 = math.acos((R - h) / R)
    def up(v):
        w = (v * (R - h) + Ib * R * v) / ((Ib + 1) * R * R); return .5 * (Ib + 1) * R * R * w * w - 10 * h       # energy left at the top
    return root(up, .1, 9)
A, ac, alR, f = lin((4, 0, 0, 1, 10), (0, 3, 0, -1, 0), (0, 0, 3 * Id, -1, 0), (1, -1, -1, 0, 0))
def stick():                                            # unknown v of the rod's centre and omega, about the OLD centre of the rod
    V, w = lin((3 + 1, 1, 8), (1, 3 * I(RO) * 4 + 1, 8)); return 32 - .5 * 3 * V * V - .5 * 3 * I(RO) * 4 * w * w - .5 * (V + w) ** 2
def clay():
    Ih = 3 * I(RO, "z", (.5, 0, 0)) + 4 / 9; w = 6.5 * 2 / 3 / Ih; p = 3 * w / 2 + w * 2 / 3; K = .5 * Ih * w * w
    return w, p, .5 * 6.5 ** 2 - K, root(lambda t: K - (15 + 20 / 3) * (1 - cos(t)), 0, 179)
cl = clay()
def backspin(w0): return skid(4, -w0 * .1, .3, Ib, dt=1e-4)[1]
def loop(h): v2 = 2 * slope(Id, 30)[0] * h / sin(30); return v2 - 2 * 10 * .8 - 10 * .4
_, _, along_, across = swing(90, 60)
def ladder():
    def slip(x): Fw, N, f = lin((6 * .8, 0, 0, 200 * 3 * .6 + 600 * x * .6), (0, 1, 0, 800), (1, 0, -1, 0)); return f - .5 * N
    return root(slip, 0, 6)
holed = D[(D[:, 0] * 6 - 3) ** 2 + (D[:, 1] * 6) ** 2 > 4] * 6
jump = 50 * 4 * 2 / (100 * Id * 4 + 200)
fr = [pull(0, Ib)[1], pull(1, Ib)[1], pull(0, Ir)[1], pull(1, Ir)[1]]
top = lambda u, th: abs(X((u * cos(th) * u * sin(th) / 10, (u * sin(th)) ** 2 / 20), (u * cos(th), 0)))
wire = np.concatenate([np.stack([(np.arange(300) + .5) / 10, np.zeros(300)], 1), np.stack([np.zeros(400), (np.arange(400) + .5) / 10], 1)]).mean(0)
T = {(1, 1): cm([(2, (1,)), (6, (5,))])[0], (1, 3): [list(X((2, 3, 0), (1, -1, 0))) == [0, 0, -5]], (1, 4): abs(X((.3, 0), (40 * cos(30), 40 * sin(30)))), (1, 6): sum(2 * hyp(x, y) ** 2 for x, y in ((0, 0), (1, 0), (.5, sqrt(.75)))), (1, 7): 300 / 60 * 2 * pi / 5,
     (1, 8): integ(lambda t: 3 * 6 * t, 0, 4), (1, 9): root(lambda w: 1.6 * w - 8, 0, 99), (2, 1): hyp(*wire), (2, 2): root(lambda x: 50 * x - 75 * (10 - x), 0, 10), (2, 3): root(lambda T: T * X((2, 0), (cos(150), sin(150))) - 100 - 300, 0, 9999), (2, 4): [same(I(RO, "z", (.25, 0, 0)), 7 / 48)],
     (2, 5): [abs(sqrt(I(B, "z", (1, 0, 0))) - 1.18) < .006], (2, 6): 50 * 2 / (12 - 2 * 50 / 10), (2, 7): [X((3, 4), (10, 0)) == -40], (2, 8): 4 * Id * .25 * .5 * 144 - (4 * Id * .25 * 12) ** 2 / (2 * (4 * Id * .25 + 2 * Ir * .25)), (2, 10): integ(lambda t: 12 * t - 3 * t * t, 0, root(lambda t: 12 - 3 * t, 1, 9)),
     (3, 1): coupled(4, 6, 4 * Id)[2], (3, 2): swing(60, 0)[0], (3, 3): root(lambda h: .6 * h - .3, 0, 1), (3, 4): sqrt(I(holed)), (3, 5): 9 / (2 * slope(Is, 30)[0]), (3, 6): [same(jump, 1), same(400 - .5 * (100 * Id * 4 + 200) * jump ** 2, 200, .004), abs(50 * jump * 2 - 200) > 50], (3, 7): [same(top(17, 35), 17 ** 3 * sin(35) ** 2 * cos(35) / 20)],
     (3, 8): [same(I(RI, "x", (0, 1, 0)), 1.5), same(I(D, "x"), .25, .004), same(I(B, "z", (1, 0, 0)), 1.4), same(Is, 2 / 3)], (3, 9): ladder(), (3, 10): 3 + 6 / (2 * Id), (4, 1): [same(w_, sqrt(3), .003), same(N_, .25, .004), w_ > 0], (4, 2): step_up(), (4, 3): A, (4, 4): .5 * 3 * (ac * 3) ** 2 + .5 * 3 * Id * (alR * 3) ** 2,
     (4, 5): stick(), (4, 6): [same(cl[0], 3), same(cl[1], 6.5), abs(cl[2] - 14.6) < .05, abs(cl[3] - 46) < .6], (4, 7): root(lambda w: backspin(w) + 1, 50, 300), (4, 8): root(loop, .1, 9), (4, 9): 4 * hyp(along_, across), (4, 10): [abs(p - q) < 3e-3 for p, q in zip(fr, (-2 / 7, 3 / 7, -.5, 0))]}
n = 0
for i, lev in enumerate(TESTS, 1):
    for j, q in enumerate(lev["q"], 1):
        n += 1
        if (i, j) not in T: assert (i, j) in {(1, 2), (1, 5), (1, 10), (2, 9)}, (i, j); continue          # ideas only: explosion, couple, what I depends on, axes for tau = I alpha
        val = T[i, j]
        if isinstance(val, list):
            if not all(val): bad.append(f"test {i}.{j}: {val}")
            if "m" in q and q["m"] != 3: bad.append(f"test {i}.{j}: number of right options")
        elif "n" not in q or abs(val - q["n"]) > max(q.get("tol", 0), .003 * abs(q["n"])): bad.append(f"test {i}.{j}: worked out {val}, key {q.get('n')}")
print(f"tests: {n} of 40 checked (4 are idea questions)")
print("\n".join(bad) or "all agree"); sys.exit(bool(bad))
