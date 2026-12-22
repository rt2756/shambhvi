"""Recompute every numerical answer in class 11 physics Ch 11 (notes and tests).   .venv/bin/python tools/verify/class11_physics_11.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print, and the snippet must be in the notes. The notes use
the finished formulas (PV^gamma, logarithms, 1 - T2/T1). Here a gas is taken through every process in small steps, with only the first law and the
gas law, and the efficiency of a reversible engine comes from such a stepped Carnot cycle. Tests: every number key is worked out by such a route."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEM = "11.thermodynamics"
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

R, ln, L2, L3 = 8.31, math.log, math.log(2), math.log(3)


class Gas:
    """mu moles with Cv = cv R; every slow process is done in small steps from the first law and the gas law alone."""
    def __init__(s, T=1., V=1., cv=1.5, mu=1., k=1.): s.T, s.V, s.cv, s.mu, s.k = T, V, cv, mu, k; s.W = s.Q = s.Qin = 0.
    @property
    def P(s): return s.mu * s.k * s.T / s.V
    def to(s, V, rule, n=20000):
        """rule(gas, dV) gives dT of one step, or is 'adiabatic', 'isothermal', 'isobaric' or ('PVx', x) or a function P(V)."""
        dV = (V - s.V) / n
        for _ in range(n):
            P, T0 = s.P, s.T
            if rule == "isothermal": T = s.T
            elif rule == "adiabatic": m = s.T - P * dV / 2 / (s.mu * s.cv * s.k); T = s.T - s.mu * s.k * m / (s.V + dV / 2) * dV / (s.mu * s.cv * s.k)
            elif rule == "isobaric": T = s.T * (s.V + dV) / s.V
            else: T = rule(s.V + dV) * (s.V + dV) / (s.mu * s.k)
            w = (P + s.mu * s.k * T / (s.V + dV)) / 2 * dV; q = w + s.mu * s.cv * s.k * (T - T0); s.W += w; s.Q += q; s.Qin += max(q, 0); s.T, s.V = T, s.V + dV
        return s
    def heat(s, T): q = s.mu * s.cv * s.k * (T - s.T); s.Q += q; s.Qin += max(q, 0); s.T = T; return s
    def sudden(s, Pext):
        """Insulated, against a constant pressure: the first law, solved for the end temperature."""
        T = root(lambda T: s.mu * s.cv * s.k * (s.T - T) - Pext * (s.mu * s.k * T / Pext - s.V), 1e-6, 1e5); s.T, s.V = T, s.mu * s.k * T / Pext; return s
def best(hot, cold, n=4000):
    """Efficiency of a reversible engine, from a Carnot cycle run step by step."""
    g = Gas(hot, 1.); g.to(2., "isothermal", n); g.to(2 * (hot / cold) ** 1.5, "adiabatic", n); g.to(g.V / 2, "isothermal", n); g.to(1., "adiabatic", n); return g.W / g.Qin

# ---- 11.4, 11.5
says(500 - 180 == 320 and -200 + 90 == -110, r"\mathbf{-110\ J}"); says(320 - 110 == 210, r"\mathbf{+210\ J}"); says(80 - 30 + 12 == 62, r"\mathbf{62\ J}"); says(-50 - 25 == -75, r"\mathbf{-75\ J}")
w = 1.013e5 * 1670e-6; ck(w, 169.2, r"= 169.2\ \text{J}$"); ck(2256 - w, 2087, r"\mathbf{2087\ J}", 1e-3); ck(w / 2256 * 100, 7.5, r"$7.5\%$ of the heat"); says(1000 - 100 == 900, r"\mathbf{900\ J}"); says(45 - 60 == -15, r"\mathbf{-15\ J}")
ck(integ(lambda v: 3e5 - (v - 2e-3) * 2e5 / 4e-3, 2e-3, 6e-3), 800, r"\mathbf{800\ J}"); says(4 * 1 / 4 == 1, r"P = \mathbf{1.0\ atm}")
# ---- 11.6
for M, s, C in ((26.98, 900, 24.4), (12.01, 507, 6.1), (63.55, 386, 24.5), (207.2, 128, 26.5), (107.87, 236, 25.5), (183.84, 134, 24.9)): says(abs(M * s / 1000 - C) < .35 and f"| {s} | {C} |" in NOTES, "nearly agree. Why?")
ck(3 * R, 24.9, r"C = 3R \approx 24.9"); g = Gas(300, 1, 29.1 / R - 1, 2., R); g.to(1.2, "isobaric"); ck(g.Q, 3492, r"\mathbf{3492\ J}", 1e-3); ck(g.W, 997, r"\mathbf{997\ J}", 1e-3); ck(g.Q - g.W, 2495, r"\mathbf{2495\ J}", 1e-3); ck(2 * 20.8 * 60, 2496, r"gives $2496\ \text{J}$")
ck(3 * R / .108, 231, r"\mathbf{231\ J\,kg^{-1}\,K^{-1}}"); ck((236 - 231) / 236 * 100, 2, r"only $2\%$ too low", .1); ck(14.5e3 / 580e3, .025, r"\mathbf{0.025\ kg}"); ck(.025 * 60, 1.5, r"$1.5\ \text{L}$")
g = Gas(300, 1, 1.5, 1, R).to(340 / 300, "isobaric"); ck(g.Q, 831, r"\mathbf{831\ J}"); ck(1.5 * R * 40, 499, r"\mathbf{499\ J}"); ck(g.W, 332, r"other $332\ \text{J}$", 2e-3)
g = Gas(1, 1, 2.5).to(2, "isobaric"); says(same(g.W / g.Q, 2 / 7), r"$Q:\Delta U:W = 7:5:2$")
# ---- 11.7
g = Gas(300, 1, 1.5, 1, R).to(2, "isothermal"); ck(g.W, 1.73e3, r"\mathbf{1.73\times10^3\ J}"); ck(g.Q, 1.73e3, r"Q = \mathbf{1.73\times10^3\ J}")
g = Gas(300, 1, 2.5, 1, 1 / 300).to(1 / 16, "adiabatic"); ck(g.T, 909, r"\mathbf{909\ K}", 1e-3); ck(g.P, 48.5, r"\mathbf{48.5\ atm}", 1e-3); ck(16 ** .4, 3.03, r"300\times3.03"); says(909 - 273 > 600, r"more than $600\ ^\circ\text{C}$")
W = [Gas(1, 1, 2.5).to(2, r_).W * 200 for r_ in ("isobaric", "isothermal", "adiabatic")]
for a, b in zip(W, (200, 139, 121)): ck(a, b, r"\mathbf{%d\ J}" % b, 3e-3)
a, b = Gas(1, 1, 2.5).to(.5, "adiabatic").P, 2; says(same(a / b, 2 ** .4), r"\boldsymbol{2^{\gamma-1}}"); g = Gas(320, 1, 1.5, .5, R).to(8, "adiabatic"); ck(g.T, 80, r"\mathbf{80\ K}"); ck(g.W, 1.50e3, r"\mathbf{1.50\times10^3\ J}")
# ---- 11.8 to 11.10
ck(500 / 2000 * 100, 25, r"\mathbf{25\%}"); ck(500 * 20 / 1e3, 10, r"\mathbf{10\ kW}"); ck(4 * 150 * 60, 3.6e4, r"\mathbf{3.6\times10^4\ J}"); ck(5 * 150 * 60, 4.5e4, r"\mathbf{4.5\times10^4\ J}")
ck(best(800, 300) * 100, 62.5, r"the limit $62.5\%$"); e = best(500, 300); ck(e * 100, 40, r"\mathbf{40\%}"); ck(e * 600, 240, r"\mathbf{240\ J}"); ck(600 - e * 600, 360, r"\mathbf{360\ J}"); ck((1 - 27 / 227) * 100, 88, r"you would get $88\%$")
ck(1000 / e, 2500, r"\mathbf{2500\ J}"); ck(1000 / e - 1000, 1500, r"\mathbf{1500\ J}"); T = root(lambda T: 1 / best(300, T, 400) - 1 - 5, 200, 299); ck(T, 250, r"\mathbf{250\ K}"); ck(T - 273, -23, r"\mathbf{-23\ {}^\circ C}", .01)
ck(.5 * (1 / best(300, 270) - 1), 4.5, r"\mathbf{4.5\ kJ}"); ck(1 / (.5 * best(300, 270)) - 1, 19, r"gives $19\ \text{kJ}$")
# ---- Going further
g = Gas(500, 1, 1.5, 2, R); c = g.P; g.to(sqrt(500 / 400), lambda v: c / v ** 3); ck(g.T, 400, r"$500\ \text{K}$ to $400\ \text{K}$"); ck(g.W, 831, r"= \mathbf{831\ J}$"); ck(g.Q, -1662, r"\mathbf{-1662\ J}", 1e-3); ck(g.Q / 2 / -100, 8.31, r"\mathbf{8.31\ J\,mol^{-1}\,K^{-1}}")
a = Gas(1, 1); a.to(1.1, lambda v: 1 / v ** (4 / 3)); says(a.Q > 0 and a.T < 1, "takes in** heat, and yet it gets **colder**")
g = Gas(300, 1, 2.5, 1, R).to(1.5, "isobaric"); ck(g.W, 1247, r"= 1247\ \text{J}$", 1e-3); g.to(3, "isothermal"); ck(g.W - 1246.5, 2592, r"= 2592\ \text{J}$", 1e-3); g.heat(300); w = g.W; g.to(1, "isothermal"); ck(g.W - w, -2740, r"= -2740\ \text{J}$", 1e-3); ck(g.W, 1.10e3, r"\mathbf{1.10\times10^3\ J}")
g = Gas(1, 1, 2.5).heat(4).to(4, "isothermal"); q = g.Q; ck(q, 13.045, r"= 13.045\,RT_0$", 1e-3); g.to(1, "isobaric"); ck(g.W, 2.545, r"= 2.545\,RT_0$", 1e-3); ck(g.W / g.Qin * 100, 19.5, r"\mathbf{19.5\%}")
ck(Gas(300, 300 / 4).sudden(1.).T, 210, r"\mathbf{210\ K}"); ck(root(lambda V: Gas(300, 75.).to(V, "adiabatic", 4000).P - 1, 75, 300) and Gas(300, 75.).to(root(lambda V: Gas(300, 75.).to(V, "adiabatic", 2000).P - 1, 75, 300), "adiabatic").T, 172, r"\mathbf{172\ K}")
g = Gas(4, 1).to(4, lambda v: 5 - v, 60000); ck(g.Qin, 9.03, r"\mathbf{9.03}\,P_0V_0"); ck(g.Qin - g.Q, 1.53, r"\mathbf{1.53}\,P_0V_0"); ck(g.W, 7.5, r"= 7.5\,P_0V_0$"); vs = [1 + i / 1000 for i in range(3001)]
ck(max(vs, key=lambda v: v * (5 - v)), 2.5, r"\boldsymbol{2.5\,V_0}"); hh = Gas(4, 1).to(3.12, lambda v: 5 - v); q = hh.Q; hh.to(3.13, lambda v: 5 - v); m = Gas(4, 1).to(3.125, lambda v: 5 - v); says(m.Q > q and m.Q > hh.Q, r"\boldsymbol{3.125\,V_0}")
TL, TR = 600., 300.                                                                  # Example 17, heat passed over in small amounts until the temperatures are equal
while TL > TR: TL -= 1e-3 / 1.5; TR += 1e-3 / 2.5
ck(TL, 412.5, r"\mathbf{412.5\ K}", 1e-4); ck((TL + TR) / 900, .917, r"\mathbf{0.917}")
q = sum(4. * .01 * 300 / (600 - .01 * (i + .5)) for i in range(30000)); ck(q, 832, r"= 832\ \text{kJ}$", 1e-3); ck(1200 - q, 368, r"\mathbf{368\ kJ}", 1e-3)
g = Gas(1, 1).to(2, lambda v: v ** -.5); ck(g.Q, 1.45, r"= 1.45\,RT_1$"); says(same(g.Q, 3.5 * (sqrt(2) - 1)) and same(g.T, sqrt(2)), r"\boldsymbol{\tfrac{7}{2}RT_1(\sqrt{2}-1)}")
g = Gas(1.4, 1).heat(3).to(2, "adiabatic"); g.heat(1.4 * 2 ** (-2 / 3)); g.to(1, "adiabatic"); ck(g.W / g.Qin, .37, r"\mathbf{0.37}"); says(same(g.W, 1.5 * (1 - 2 ** (-2 / 3)) * 1.6), r"\boldsymbol{\tfrac{3}{2}\left(1-2^{-2/3}\right)(P_B-P_A)V_A}")
g = Gas(1.2, 1).heat(3); a = g.Q; g.to(2.2, "isobaric"); says(same(a, 1.5 * 1.8) and same(g.Q - a, 2.5 * 3 * 1.2), r"\boldsymbol{\tfrac{5}{2}P_B(V_C-V_A)}")
g = Gas(1, 1).to(1.8, lambda v: 1 + .7 * (v - 1)); says(same(g.W, .8 + .35 * .64) and same(g.Q, 1.5 * (1.56 * 1.8 - 1) + .8 + .35 * .64), r"\boldsymbol{C_v(T_1-T_0)+P_a(V_1-V_0)+\tfrac{1}{2}k(V_1-V_0)^2}")
ck(5 * 7e6 * 4.2 / 9000, 1.63e4, r"\mathbf{1.63\times10^4}"); P, w = 1., 0.
while P < 2: d = 1e-4; w += P * d; P = P * (1 + d) ** 1.4
says(same(w, (P - 1) / 1.4), r"\boldsymbol{\dfrac{(P_2-P_1)V}{\gamma}}"); ck((1 - 1 / 1.007) * 100, .70, r"\mathbf{0.70\%}", .01); ck((1 - 1.007 ** (-1 / 1.4)) * 100, .50, r"\mathbf{0.50\%}")
ck(root(lambda t: (800 - t) - (t - 200), 201, 799), 500, r"\mathbf{500\ K}"); ck(root(lambda t: t / 800 - 200 / t, 201, 799), 400, r"\mathbf{400\ K}"); ck((1 - 200 / 800) * 100, 75, r"\mathbf{75\%}")
g = Gas(400, 1, 2, 1, R).to(4, "adiabatic").heat(400); ck(g.Q, 3.32e3, r"\mathbf{3.32\times10^3\ J}"); ck(Gas(400, 1, 2, 1, R).to(4, "isothermal").Q, 4.61e3, r"\mathbf{4.61\times10^3\ J}")
# ---- exercises
m = 3 * 4186 * 50 / 4e4; ck(m, 15.7, r"= 15.7\ \text{g}$"); ck(m, 16, r"\mathbf{16\ g}", .02); ck(20 / 28 * 3.5 * 8.3 * 45, 934, r"\mathbf{934\ J}", 1e-3); ck(Gas(1, 1, 2.5).to(.5, "adiabatic").P, 2.64, r"\mathbf{2.64}"); ck(9.35 * 4.19 - 22.3, 16.9, r"\mathbf{16.9\ J}")
says(1 / 2 == .5, r"\mathbf{0.5\ atm}"); says(100 - 75 == 25, r"\mathbf{25\ W}"); ck(integ(lambda v: 600 - 100 * (v - 2), 2, 5) - 900, 450, r"\mathbf{450\ J}")

# ---- tests
def fill(times, V=1., n=0.):
    """Moles in the tank after each filling and cooling, with R T0 = P0 = 1: moles come in one after another with the energy Cp T0."""
    for _ in range(times):
        U = 2.5 * n
        while U / 2.5 < 1: n += 1e-5; U += 3.5e-5
    return n
def leak(d=2e-7):
    """Tank X (volume 1, 6 atm, 360 K) loses small amounts of gas; the rest expands adiabatically. Tank Y (volume 2, 1 atm, 240 K) gets all the energy that X loses. n = PV/T."""
    n, T, m = 6 / 360, 360., 2 / 240; E = n * T + m * 240
    while n * T > (E - n * T) / 2: T *= ((n - d) / n) ** (2 / 3); n -= d; m += d
    return (E - n * T) / m
def freeze(n=20000):
    """Small Carnot refrigerators one after another; the tank gets the heat and the work of each."""
    T = 300.
    for _ in range(n): T += 2 * 3.33e5 / n * (T / 273) / (20 * 4190)
    return T - 300
def adia(g, stop, d):
    """Many small adiabatic steps, each changing the volume by the part d, until stop(g)."""
    while not stop(g): g.to(g.V * (1 + d), "adiabatic", 1)
    return g
lake = Gas(280, 1, 2.5, 1, R); air = lake.P; g = adia(lake, lambda g: g.T >= 350, -1e-5); prat, warm = g.P / air, g.V
g.to(warm * 280 / 350, "isobaric"); cool = g.V; adia(g, lambda g: g.P <= air, 1e-5); g.to(1, "isobaric"); up = g
g = Gas(1, 1.).sudden(2.).sudden(1.); sack = 100 * (g.V - 1)
u = Gas(2, 1).to(3, lambda v: 2 / 3 * (4 - v) / v); u16 = Gas(2, 1).to(1.6, lambda v: 2 / 3 * (4 - v) / v)                         # U0 = 1: T = 2U/3
u.T0 = 2; h = Gas(1, 1).to(8, "isothermal").to(1, "adiabatic"); lin = Gas(300, 1, 1.5, 1, R); p0 = lin.P; lin.to(2, lambda v: p0 * v)
WANT = {(0, 1): 450 - 170, (0, 3): integ(lambda v: 1.5e5, 2e-3, 6e-3), (0, 5): 28000 / 800, (0, 7): 100 * best(400, 280), (0, 9): 3 * 200 + 200, (1, 0): integ(lambda v: 4e5 if v < 3e-3 else 4e5 - (v - 3e-3) * 1e8, 1e-3, 6e-3), (1, 2): Gas(270, 1).to(1 / 8, "adiabatic").T, (1, 4): 52 - 40,
        (1, 5): Gas(250, 1, 1.5, 2, R).to(3, "isothermal").Q / 1e3, (1, 7): Gas(300, 1, 2.5, .5, R).to(340 / 300, "isobaric").Q, (1, 9): 1 / best(300, 260) - 1, (2, 0): -h.W, (2, 1): 100 * (integ(lambda v: 1 + (v - 1) * 2 / 3, 1, 7) - integ(lambda v: 3 - (v - 1) / 3, 1, 7)),
        (2, 2): lin.Q / 1e3, (2, 4): Gas(300, 4).to(1, "adiabatic").T, (2, 5): 360 * .75, (2, 6): 666 / (1 / best(300, 273) - 1), (2, 9): Gas(300, 1, 2.5, 1, R).to(1.1, "isobaric").W / Gas(300, 1, 2.5, 1, R).to(1.1, "isobaric").Q * 1400 / 2000 * 100,
        (3, 0): sack, (3, 2): (prat - 1) * 1e5 / 1e4, (3, 3): 1e4 * (warm - cool) * air / 1e5, (3, 4): -up.W, (3, 6): fill(2), (3, 7): leak(), (3, 8): freeze(), (3, 9): max(10 * (900 - T) * (1 - 400 / T) for T in range(401, 900))}
e3 = [Gas(1, 1).to(2, r_) for r_ in ("isobaric", "isothermal", "adiabatic")]
FACTS = {(1, 1): same(Gas(1, 1).to(2, "isobaric").W / Gas(1, 1).to(2, "isobaric").Q, .4), (1, 3): same((Gas(1, 1, 2.5).to(1.001, "adiabatic").P - 1) / (Gas(1, 1, 2.5).to(1.001, "isothermal").P - 1), 1.4), (1, 8): Gas(1, 1).to(.5, "adiabatic").P > 2 and Gas(1, 1).to(.5, "adiabatic").T > 1,
         (2, 3): same(Gas(1, 1).to(1.1, lambda v: v ** (-1 / 3)).Q / (1.1 ** (2 / 3) - 1), 249.3 / 83.1), (2, 7): e3[0].T == max(x.T for x in e3) and e3[2].T < 1 and e3[0].Q > e3[1].Q and e3[2].W == min(x.W for x in e3), (2, 8): same(Gas(1, 1, 2.5).to(1.01 ** (-1 / 1.4), "adiabatic").T - 1, .0029, .03),
         (3, 1): same(.04 - .015, .025) and same(.99 / 1.04, .95, .003) and same(.025 / .04, 5 / 8) and .04 - .025 > 0, (3, 5): same(u.W, 1.6, .01) and same(u.T, 2 / 3) and u.Q < 0 and same(u.Qin, u16.Q) and u16.Q > Gas(2, 1).to(1.5, lambda v: 2 / 3 * (4 - v) / v).Q and u.Q < u16.Q}
WORDS = {(0, 0), (0, 2), (0, 4), (0, 6), (0, 8), (1, 6)}      # idea questions, read by hand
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
print(f"class 11 physics Ch 11: {count} values and statements in the notes, {nums} number keys and {len(FACTS)} choice questions recomputed, {len(WORDS)} idea questions listed: {len(bad)} problems")
for b in bad: print("  ✗", b)
sys.exit(bool(bad))
