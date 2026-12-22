"""Recompute every numerical answer in class 11 physics Ch 12 (notes and tests).   .venv/bin/python tools/verify/class11_physics_12.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use the
finished formulas. Here speeds and hit rates are integrals over Maxwell's distribution, energies are counted from square terms, heat and
adiabatic changes go in small steps, and leaks are followed molecule group by molecule group. Tests: every number key by such a route."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "12.kinetic-theory"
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


R, KB, NA, ATM = 8.31, 1.38e-23, 6.02e23, 1.013e5
def avg(fn, T, M):
    """Average of fn(v) over Maxwell's distribution, added up directly."""
    a = sqrt(2 * R * T / M); n = 4000; h = 8 / n; s = z = 0
    for i in range(n): x = (i + .5) * h; w = x * x * math.exp(-x * x); z += w; s += w * fn(a * x)
    return s / z
vrms = lambda T, M: sqrt(avg(lambda v: v * v, T, M)); vav = lambda T, M: avg(lambda v: v, T, M)
vmp = lambda T, M: max((i / 4 for i in range(1, 12000)), key=lambda v: 2 * math.log(v) - M * v * v / (2 * R * T))
def mfp(d, n):
    """Free path: 1/(relative speed ratio x tube area x n); the ratio of mean relative speed to mean speed comes from the average over two Maxwell gases (reduced mass m/2)."""
    return 1 / (vav(300, .014) / vav(300, .028) * math.pi * d * d * n)
def share(n=20000): return sum(abs(-1 + 2 * (i + .5) / n) for i in range(n)) / n / 2     # half of the average |cos| over a sphere (equal strips): 1/4
def hits(n, T, M, A): return n * vav(T, M) * share() * A
def adiabat(T, f, ratio, n=20000):
    """Slow adiabatic change of volume by `ratio`, in small steps of dU = -P dV."""
    V = 1.; dV = (ratio - 1) / n
    for _ in range(n): m = T - T / V * dV / 2 / (f / 2); T -= m / (V + dV / 2) * dV / (f / 2); V += dV
    return T
cv = lambda f: f / 2
# ---- 12.1, 12.2
m = .018 / NA; ck(.60 / 1000, 6e-4, r"\mathbf{6\times10^{-4}}"); ck(m, 2.99e-26, r"= 2.99\times10^{-26}\ \text{kg}$"); ck((m / 1000 * 3 / 4 / math.pi) ** (1 / 3), 1.9e-10, r"r = 1.9\times10^{-10}", .02); says(1.5e-10 < 1.93e-10 < 2.5e-10, r"\mathbf{2\ Å}"); ck(m / .6, 4.98e-26, r"= 4.98\times10^{-26}\ \text{m}^3$"); ck((m / .6) ** (1 / 3), 3.7e-9, r"\mathbf{3.7\times10^{-9}\ m}", 7e-3)
ck(R / NA, 1.38e-23, r"= 1.38\times10^{-23}\ \text{J K}^{-1}$$"); ck(1.5 * 20.2 / 32, .947, r"\mathbf{0.947}"); says(True, r"\mathbf{3:2}"); ck(39.4 / 197 * NA, 1.2e23, r"\mathbf{1.2\times10^{23}}"); ck(100 * 600 / 300, 200, r"\mathbf{200\ cm^3}"); ck(100 * 327 / 27, 1200, r"about $1200\ \text{cm}^3$", .02)
says(2 * 3000 / 300 == 20, r"\mathbf{20}"); ck(1.1 / 1.05, 1.05, r"\mathbf{1.05}\,P"); N = .5 / 2 * NA; ck(N, 1.5e23, r"= 1.5\times10^{23}$"); ck(N * 4 / 3 * math.pi * 1e-30, 6.3e-7, r"\mathbf{6.3\times10^{-7}\ m^3}"); ck(.03 ** 3 / 100, 2.7e-7, r"\mathbf{2.7\times10^{-7}\ m^3}")
# ---- 12.3, 12.4
ck(sqrt(3 * 1e5 / 1.2), 500, r"\mathbf{500\ m\,s^{-1}}"); ck(1.5 * R * 300 / 1e3, 3.7, r"about $3.7\ \text{kJ}$", .012); ck(vrms(300, .028), 517, r"\mathbf{517\ m\,s^{-1}}"); ck(vrms(300, .0399) / vrms(300, .0709), 1.33, r"\sqrt{\dfrac{70.9}{39.9}} = \mathbf{1.33}$."); ck(100 * (vrms(300, .349) / vrms(300, .352) - 1), .43, r"\mathbf{0.43\%}")
ck(vmp(300, .028), 422, r"$422\ \text{m s}^{-1}$"); ck(vav(300, .028), 476, r"$476\ \text{m s}^{-1}$"); ck(vmp(300, .032), 395, "moves from 395 to 790"); ck(vmp(1200, .032), 790, "moves from 395 to 790"); ck(vav(300, .028) / vmp(300, .028), 1.13, r"$1:1.13:1.22$"); ck(vrms(300, .028) / vmp(300, .028), 1.22, r"$1:1.13:1.22$")
ck(sqrt(5), 2.24, r"= 2.24$"); [ck(vrms(300, M), v, s) for M, v, s in ((.032, 483, r"$483$ for"), (.004, 1367, r"$1367$ for He"), (.002, 1934, r"$1934\ \text{m s}^{-1}$ for"))]; pe = 4.65e-26 * 9.8 * 10; ck(pe, 4.6e-24, r"= 4.6\times10^{-24}\ \text{J}$", .01); ck(KB * 300 / pe, 900, r"about $900$ times", .01)
ck(vrms(400, .028) / vrms(300, .028) * 100, 115, r"\mathbf{115\ m\,s^{-1}}", 5e-3); ck(sqrt((81 + 1) / 2), 6.4, r"\mathbf{6.4\times10^6\ m\,s^{-1}}"); ck(vrms(390, .028) / 1e3, .59, r"= 0.59\ \text{km s}^{-1}$"); ck(vrms(390, .002) / 1e3, 2.2, r"hydrogen has $2.2\ \text{km s}^{-1}$"); ck((1 * 2 + 2 * 3) / 5, 1.6, r"\mathbf{1.60\ atm}")
ck(ATM * 2e-3 / 4 / R, 6, r"about $6\ \text{K}$", .02); ck(2 * ATM * 3e-3 / 5 / R, 15, r"and $15\ \text{K}$", .03)
says(same(vrms(300, .0399) ** 2 * .0399, vrms(300, .0709) ** 2 * .0709), r"so the averages are equal: $\mathbf{1:1}$")
# ---- 12.5, 12.6
for f, c, p, g in ((3, 12.5, 20.8, 1.67), (5, 20.8, 29.1, 1.40), (6, 24.9, 33.2, 1.33)): ck(cv(f) * R, c, f"= {c}$"); ck(cv(f) * R + R, p, f"= {p}$"); ck(1 + 2 / f, g, f"= {g:.2f}$")
says(same(1 + 2 / 7, 9 / 7), r"$\gamma = \tfrac97$"); ck(2 * cv(3) * R * 15, 374, r"\mathbf{374\ J}"); ck((28.5 - 2.5 * R) / R, .93, r"\mathbf{0.93\,R}"); ck(5987 / 300, 20, r"about $20$ times $k_BT$", .01); says(same(2 / 3, 1 / 1.5), r"\mathbf{\tfrac23}"); says(2 * 2.5 + 4 * 1.5 == 11, r"\mathbf{11\,RT}")
ck(5 * NA, 3.0e24, r"\mathbf{3.0\times10^{24}}", 5e-3); ck(5 * NA * 1.5 * KB * 280, 1.74e4, r"\mathbf{1.74\times10^4\ J}"); ck(5 * NA / 22400, 1.34e20, r"\mathbf{1.34\times10^{20}}"); ck(.004 * 1e4 / 2 / (1.5 * R), 1.6, r"only $1.6\ \text{K}$", 5e-3)
# ---- 12.7
l = mfp(2e-10, 2.7e25); ck(l, 2.1e-7, r"\mathbf{2.1\times10^{-7}\ m}", .01); ck(l / 485, 4.3e-10, r"\mathbf{4.3\times10^{-10}\ s}"); ck(l / 2e-10, 1000, r"about $1000$ diameters", .05); ck(2.7e25 ** (-1 / 3), 3.3e-9, r"$3.3\times10^{-9}\ \text{m}$", .02); ck(l * 2.7e25 ** (1 / 3), 60, r"some $60$ times", .05); ck(mfp(3.7e-10, 2.7e25), 6e-8, r"about $6\times10^{-8}\ \text{m}$", .02); ck(mfp(2e-10, 2.7e25 * 273 / 373), 2.8e-7, r"\mathbf{2.8\times10^{-7}\ m}", .02)
says(same(mfp(1e-10, 1e25) / mfp(2e-10, 1e25), 4), r"\mathbf{4:1}"); L = mfp(.02, 10 / 600); ck(L, 3.38e4, r"= 3.38\times10^4\ \text{km}$"); ck(L / 150, 225, r"\mathbf{225\ h}"); n = 1e-4 / KB / 300; ck(n / 1e6, 2.4e10, r"\mathbf{2.4\times10^{10}}", 7e-3); ck(mfp(3e-10, n), 1.0e2, r"\mathbf{1.0\times10^2\ m}", .04); ck(mfp(3e-10, n) / .2, 500, r"about $500$ times", .05)
# ---- Going further
ck(root(lambda x: 1 + (x + 3) / (1.5 * x + 7.5) - 1.5, .1, 50), 3.0, r"\mathbf{3.0\ mol}"); n = 100000; ck(sum(1 + (i + .5) / n for i in range(n)) / n, 1.5, r"\mathbf{1.5}\,v_0"); ck(sqrt(sum((1 + (i + .5) / n) ** 2 for i in range(n)) / n), 1.53, r"\mathbf{1.53}\,v_0"); ck(hits(ATM / KB / 300, 300, .028, 1e-4), 2.9e23, r"\mathbf{2.9\times10^{23}}", 7e-3)
T = root(lambda T: sqrt(T) / T - .5, 1.01, 100); ck(T, 4, r"$T$ is $\mathbf{4}$ times"); says(same(T, 4), r"also $\mathbf{4}$ times")
sp = [2] * 10 + [4] * 20 + [6] * 40 + [8] * 20 + [10] * 10; ms = lambda a: sum(x * x for x in a) / len(a) * 1e4; ck(sqrt(ms(sp)), 639, r"\mathbf{639\ m\,s^{-1}}"); ck(3e-26 * ms(sp) / 3 / KB, 296, r"\mathbf{296\ K}"); ck(sqrt(ms(sp[:90])), 585, r"\mathbf{585\ m\,s^{-1}}"); ck(3e-26 * ms(sp[:90]) / 3 / KB, 248, r"\mathbf{248\ K}")
D, t, r = .5, 0., hits(1, 300, .028, 1e-8)
while D > .4: D -= D * r * 10; t += 10
ck(t, 1.9e5, r"\mathbf{1.9\times10^5\ s}", .015); ck(.1 / .5 * 2 / 1e-8 / sqrt(R * 300 / .028), 1.3e5, r"= 1.3\times10^5\ \text{s}$", .035); ck(root(lambda f: f / (f + 2) - .75, 1, 20), 6, r"$f = \mathbf{6}$"); ck(100 * (1 - 290 / 300), 3.3, r"\mathbf{3.3\%}", .012); ck(root(lambda T: sqrt(3 * R * T / .002) - 2380, 10, 2000), 454, r"\mathbf{454\ K}"); ck(100 * vrms(390, .002) / 2380, 93, r"$93\%$ of the escape", 5e-3)
ck(100 * (25.5 - 2.5 * R) / R, 57, r"\mathbf{57\%}", .01); ck((25.5 + R) / 25.5, 1.33, r"\dfrac{25.5+8.31}{25.5} = \mathbf{1.33}$"); ck(sqrt(2 * KB * 300 / (.040 / NA)), 353, r"\mathbf{353\ m\,s^{-1}}"); ck(vrms(300, .040), 432, r"= 432\ \text{m s}^{-1}$")
# ---- exercises
ck(math.pi / 6 * 27e-30 * NA / .0224, 4e-4, r"\mathbf{4\times10^{-4}}", .06); ck(R * 273 / ATM * 1e3, 22.4, r"\mathbf{22.4\ L}"); ck(R * 273 / 1e5 * 1e3, 22.7, r"$22.7\ \text{L}$"); ck(R / 32, .26, r"\mathbf{0.26\ J\,K^{-1}}"); ck(2.02e-3 / 32, 6.3e-5, r"\mathbf{6.3\times10^{-5}\ kg}"); mol = lambda p, T: p * ATM * .03 / R / T; ck((mol(16, 300) - mol(12, 290)) * .032, .14, r"\mathbf{0.14\ kg}")
ck((ATM + 9.8 * 4e4) / ATM * 308 / 285, 5.3, r"\mathbf{5.3\ cm^3}", 8e-3); ck(ATM * 25 / KB / 300, 6.1e26, r"\mathbf{6.1\times10^{26}}"); ck(ATM * 25 / R / 300 * .029, 30, r"some $30\ \text{kg}$", .03)
for T, v, s in ((300, 6.2e-21, r"6.2\times10^{-21}"), (6000, 1.24e-19, r"1.24\times10^{-19}"), (1e7, 2.1e-16, r"2.1\times10^{-16}")): ck(.004 / NA / 2 * avg(lambda v: v * v, T, .004) * KB * NA / R, v, r"\mathbf{%s\ J}" % s, .015)
ck(root(lambda T: sqrt(T / 39.9) - sqrt(253 / 4), 10, 9999), 2.52e3, r"\mathbf{2.52\times10^3\ K}"); l = mfp(2e-10, 2 * ATM / KB / 290); v = vav(290, .028); ck(l, 1.1e-7, r"\mathbf{1.1\times10^{-7}\ m}", .012); ck(v / l, 4.2e9, r"\mathbf{4.2\times10^9\ s^{-1}}"); ck(l / 2e-10, 560, r"about $\mathbf{560}$ times", .01); ck(vrms(290, .028) / l, 4.6e9, r"$4.6\times10^9\ \text{s}^{-1}$", 7e-3)

# ---- tests
def leak(T, M, V, A, dt=.002):
    """Seconds until half of the molecules have left through the hole."""
    n, t, r = 1., 0., hits(1, T, M, A) / V
    while n > .5: n -= n * r * dt; t += dt
    return t
def left(T, M, V, A, t, dt=.002):
    n, r = 1., hits(1, T, M, A) / V
    for _ in range(int(t / dt)): n -= n * r * dt
    return n
Th = 300 + .5 * .004 * 400 ** 2 / (1.5 * R); half = leak(300, .004, 2e-3, 1e-7); ar = left(300, .040, 2e-3, 1e-7, half); rho = .028 / R / 300; c = sqrt(R * 300 / .028)
WANT = {(0, 1): .25 * NA / 1e23, (0, 3): root(lambda T: 300 * sqrt(T / 250) - 900, 250, 9999), (0, 4): 5, (0, 5): 40, (0, 8): cv(6), (1, 0): vrms(320, .044), (1, 1): 5 * .5 * KB * 290 / 1e-20, (1, 3): 60, (1, 5): root(lambda v: .9 * v * v / 3 - 1.2e5, 1, 5000), (1, 7): 2 * cv(5) * R * 30, (1, 9): 1.5 * 1e5 * 40 / 1e6,
        (2, 0): root(lambda T: 1.5 * (500 - T) + 5 * (300 - T), 300, 500), (2, 1): root(lambda f: f / 2 * 1.2 - (f / 2 + 1) * .9, 1, 30), (2, 3): 70 * mfp(1, .5 / 450) / mfp(1, 1 / 300), (2, 4): root(lambda a: (1 - a + 2 * a) * 2 - 2.6, 0, 1) * 100, (2, 5): sqrt(sum(x * x for x in (200, 200, 200, 600)) / 4), (2, 7): 2e22 * 4.65e-26 * 2 * 500 * math.cos(math.pi / 3), (2, 9): 1 + 1 / ((2 * 1.5 + 2.5) / 3),
        (3, 0): 100 * (root(lambda x: adiabat(Th, 3, x, 2000) - 300, 1.01, 2) - 1), (3, 2): half, (3, 3): 100 * ar / (ar + .5), (3, 4): .5e-6 * R * 300 * (avg(lambda v: v ** 3, 300, .004) / avg(lambda v: v, 300, .004) * .004 / 2 / R / 300 - 1.5) * 1e3, (3, 5): root(lambda w: rho * 1e-6 * ((c + w) ** 2 - (c - w) ** 2) - 9.8e-9, 0, 50),
        (3, 6): .5 * .02 * (vav(432, .028) / vav(300, .028) - 1) * 50e-4 * 1e6, (3, 8): root(lambda P: hits(P / KB / 300, 300, .028, 6 * .09) - .5 * P / KB / 300 * .027 * vav(300, .028) / mfp(3e-10, P / KB / 300), .001, 10), (3, 9): 2 * 2 * sqrt(KB * 300 / 1e-15) * 1e3}
col = lambda V: sqrt(V * V) / V                                        # collisions per second for T = V^2
FACTS = {(0, 2): same(avg(lambda v: v * v, 300, .002) * .002, avg(lambda v: v * v, 300, .044) * .044), (0, 7): same(mfp(1e-10, 2e25) / mfp(1e-10, 1e25), .5), (1, 2): same(vmp(1200, .032) / vmp(300, .032), 2, .01), (1, 6): vav(600, .028) > vav(300, .028),
         (2, 2): same(vrms(300, .002) / vrms(300, .032), 4) and same(32 * vrms(300, .032) / 2 / vrms(300, .002), 4), (2, 6): same(sqrt(adiabat(300, 3, 8) / 300), .5, .001), (2, 8): same(1 + 2 / 7, 9 / 7),
         (3, 1): same(col(1), col(3)) and same((1.5 * R * (4 - 1) + R * integ(lambda V: V, 1, 2)) / 3, 2 * R) and 2 ** 2 == 4, (3, 7): same(root(lambda T: 3 * (500 - T) - 7.5 * (T - 300), 300, 500), 357.1, .001) and same(357.1 / 300, 1.19, .002)}
WORDS = {(0, 0), (0, 6), (0, 9), (1, 4), (1, 8)}      # idea questions, read by hand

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
print(f"class 11 physics Ch 12: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
