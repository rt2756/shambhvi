"""Figures for class 11 chemistry Ch 10, States of Matter. Every curve is calculated: ideal and van der Waals isotherms (the flat parts from equal
areas, so liquid and vapour really have the same pressure and the same free energy), compressibility curves from the constants in the notes,
the Maxwell-Boltzmann distribution, and vapour pressure curves through the points that the questions ask for."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce

OUT = out_dir("assets/img/class11/chemistry/10")
RED, BLUE, GREEN = ASK, GIVEN, ANS
R, RB = 8.314, .08314
VDW = dict(He=(.0346, .0238), H2=(.2476, .0266), N2=(1.370, .0387), O2=(1.382, .0319), CH4=(2.283, .0428), CO2=(3.60, .0427), NH3=(4.225, .0371))
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn


def root(f, a, b):
    s = f(a) > 0; assert (f(b) > 0) != s, (f(a), f(b))
    for _ in range(80):
        m = (a + b) / 2; a, b = (m, b) if (f(m) > 0) == s else (a, m)
    return (a + b) / 2


# ------------------------------------------------------------------ van der Waals in reduced units: p = P/Pc, v = V/Vc, t = T/Tc
def vdw(v, t): return 8 * t / (3 * v - 1) - 3 / v ** 2
def spinodal(t):
    """Volumes of the lowest and highest point of the curve below Tc."""
    g = lambda v: 24 * t * v ** 3 - 6 * (3 * v - 1) ** 2; return root(g, .4, 1), root(g, 1, 30)
def flat(t):
    """(pressure, liquid volume, gas volume) of the flat part: equal areas above and below."""
    lo, hi = spinodal(t)
    def ends(p): f = lambda v: vdw(v, t) - p; return root(f, .34, lo), root(f, hi, 400)
    def area(p): a, b = ends(p); return 8 * t / 3 * math.log((3 * b - 1) / (3 * a - 1)) + 3 / b - 3 / a - p * (b - a)
    p = root(area, max(vdw(lo, t), .1) + 1e-9, vdw(hi, t) - 1e-9); return (p, *ends(p))
def dome(n=60):
    """Edge of the two-phase region from the liquid side over the critical point to the gas side."""
    rows = [flat(t) for t in [.80 + .199 * (1 - (1 - i / n) ** 2) for i in range(n + 1)]]; return [(a, p) for p, a, _ in rows] + [(1, 1)] + [(b, p) for p, _, b in rows[::-1]]
def isotherm(q, t, vmax, pmax, color, w=2.4):
    """Draws one isotherm (with its flat part) up to pmax; returns (p, liquid, gas) or None."""
    v0 = root(lambda v: vdw(v, t) - pmax, .34, spinodal(t)[0] if t < 1 else 3)
    if t >= 1: q.curve(lambda v: vdw(v, t), v0, vmax, color=color, w=w); return None
    p, a, b = flat(t); q.curve(lambda v: vdw(v, t), v0, a, color=color, w=w); q.seg((a, p), (b, p), color=color, w=w); q.curve(lambda v: vdw(v, t), b, vmax, color=color, w=w)
    assert abs(vdw(a, t) - p) < 1e-6 and abs(vdw(b, t) - p) < 1e-6; return p, a, b
def z(gas, T, P):
    """Compressibility factor from van der Waals' equation (largest volume root; only used above Tc)."""
    a, b = VDW[gas]; assert T > 8 * a / 27 / RB / b, gas
    if P == 0: return 1
    v = root(lambda v: RB * T / (v - b) - a / v ** 2 - P, b * 1.0001, 10 * RB * T / P); return P * v / RB / T


# ------------------------------------------------------------------ 10.1, 10.2
@fig
def states():
    p = Pic("states", 640, 210); r = 9
    for k, name in enumerate(("solid", "liquid", "gas")): p.rect(10 + 215 * k, 40, 190, 160, color=INK); p.text((105 + 215 * k, 22), name, bold=True)
    sol = [(30 + 19 * i, 50 + 19 * j) for i in range(8) for j in range(5)]
    for c in sol: p.circle((c[0] + 8, c[1]), r, fill=FILL_BLUE)
    liq = []; step = 20.5
    for j in range(5):
        for i in range(9):
            a = math.sin(12.9 * i + 78.2 * j) * 43758.5; b = math.sin(39.3 * i + 11.1 * j) * 24634.6
            x = 236 + i * step + (j % 2) * 5 + 3.2 * (a - math.floor(a) - .5); y = 51 + j * step + 3.2 * (b - math.floor(b) - .5)
            if (i, j) not in ((3, 1), (6, 3), (1, 4), (7, 4), (4, 4)) and x < 403: liq.append((x, y))
    for c in liq: p.circle(c, r, fill=FILL_BLUE)
    gas = [(470, 70, 30, 14), (530, 165, -26, 18), (600, 100, -10, -30), (490, 130, 12, 30), (560, 60, 32, 6)]
    for x, y, dx, dy in gas: p.circle((x, y), r, fill=FILL_BLUE); p.arrow((x, y), (x + dx, y + dy), color=RED, w=1.6)
    for L in (sol, liq, [g[:2] for g in gas]): assert min(dist(a, b) for i, a in enumerate(L) for b in L[i + 1:]) > 2 * r - 1.6
    return p.svg()
@fig
def london():
    p = Pic("london", 560, 150)
    for x, lab in ((130, "dipole for an instant"), (330, "induced dipole")):
        x0, y0 = p.T((x, 90)); p._grow(x0 - 62, y0 - 42, x0 + 62, y0 + 42); p.raw(f'<ellipse cx="{x0}" cy="{y0}" rx="60" ry="40" fill="{FILL_BLUE}" stroke="{INK}" stroke-width="1.6"/>'); p.circle((x - 12, 90), 7, fill=RED, color=RED)
        p.text((x - 42, 90), "$δ+$", color=RED, bold=True); p.text((x + 38, 90), "$δ−$", color=BLUE, bold=True); p.text((x, 28), lab, size=14)
    p.arrow((194, 90), (266, 90), color=GREEN, w=2.2, both=True); p.text((230, 100), "attract", at="n", color=GREEN, size=14, gap=0); p.text((400, 100), "more electrons", at="e", size=13, color=BLUE, gap=0); p.text((400, 82), "on the right side", at="e", size=13, color=BLUE, gap=0); return p.svg()
@fig
def energy():
    e = lambda r: 4 * (r ** -12 - r ** -6); rm = 2 ** (1 / 6); assert abs(e(rm) + 1) < 1e-12 and e(rm * 1.01) > e(rm) < e(rm * .99)
    q = Plot("energy", (.75, 3.1), (-1.35, 1.9), unit=150, yunit=80); q.arrow((.8, 0), (3.05, 0), w=1.6); q.arrow((.8, -1.3), (.8, 1.85), w=1.6); q.text((3.05, 0), "distance", at="n", size=14); q.text((.8, 1.8), "energy", at="e", size=14)
    q.curve(e, root(e_(e, 1.75), .9, 1), 3, color=BLUE); q.dot((rm, -1)); q.seg((rm, 0), (rm, -1), color=HELP, w=1.3, dash="4 3"); q.text((rm, 0), "best distance", at="ne", size=14, color=GREEN); q.text((1.02, 1.2), "repulsion", at="e", color=RED, size=14, gap=12); q.text((1.75, -.45), "attraction", color=BLUE, size=14); return q.svg()
def e_(f, y): return lambda x: f(x) - y
@fig
def hydrides():
    p = Pic("hydrides", 460, 250); H = lambda T: T * .62
    p.seg((50, 30), (440, 30)); data = (("HF", 293, FILL_GREEN), ("HCl", 189, FILL_BLUE), ("HBr", 206, FILL_BLUE), ("HI", 238, FILL_BLUE))
    for k, (s, T, f) in enumerate(data): x = 75 + 92 * k; p.rect(x, 30, 56, H(T), fill=f); p.text((x + 28, 30), s, at="s", bold=True); p.text((x + 28, 30 + H(T)), f"{T} K", at="n")
    return p.svg()


# ------------------------------------------------------------------ gas laws
@fig
def boyle():
    q = Plot("boyle", (-.6, 10.6), (-.8, 10.8), unit=36, yunit=26); q.arrow((0, 0), (10.4, 0), w=1.6); q.arrow((0, 0), (0, 10.5), w=1.6); q.text((10.2, 0), "volume", at="sw", size=14, gap=5); q.text((0, 10.3), "pressure", at="e", size=14)
    for T, c in ((200, BLUE), (400, GREEN), (600, RED)): k = T / 200 * 6.2; q.curve(lambda v, k=k: k / v, k / 9.2, 9.2, color=c); q.text((9.2, k / 9.2), f"{T} K", at="e", color=c, size=14)
    return q.svg()
@fig
def charles():
    V = lambda s: lambda t: s * (1 + t / 273.15); q = Plot("charles", (-300, 250), (-.7, 5.6), unit=.95, yunit=46); q.arrow((-295, 0), (235, 0), w=1.6); q.arrow((0, 0), (0, 5.5), w=1.6); q.text((200, 0), "temperature / °C", at="s", size=14); q.text((0, 5.4), "volume", at="w", size=14)
    for s, c, n in ((2.7, RED, "low pressure"), (1.8, GREEN, "medium"), (.9, BLUE, "high pressure")): f = V(s); q.curve(f, -273.15, -110, color=c, w=2, dash=DASH); q.curve(f, -110, 180, color=c); q.text((180, f(180)), n, at="e", color=c, size=14); assert f(-273.15) == 0
    q.dot((-273.15, 0), "−273.15", at="s", color=INK); q.text((0, 0), "0", at="s", size=14); return q.svg()
@fig
def over_water():
    p = Pic("over_water", 520, 230); p.rect(20, 20, 300, 62, fill="#e3f2fd", lw=0, color="none"); p.seg((20, 130), (20, 20)); p.seg((20, 20), (320, 20)); p.seg((320, 20), (320, 130)); p.seg((20, 82), (110, 82), color=BLUE, w=1.8); p.seg((230, 82), (320, 82), color=BLUE, w=1.8)
    p.rect(112, 46, 116, 36, fill="#e3f2fd", color="none", lw=0); p.seg((110, 46), (110, 215)); p.seg((230, 46), (230, 215)); p.seg((110, 215), (230, 215)); p.seg((110, 82), (230, 82), color=BLUE, w=1.8)
    for i, (x, y) in enumerate(((130, 190), (170, 180), (205, 195), (150, 150), (195, 145), (130, 115), (172, 110), (212, 112))): p.circle((x, y), 5, fill=FILL_ORANGE if i % 3 else "#90caf9")
    for x in (60, 275): p.arrow((x, 125), (x, 88), color=RED)
    p.text((60, 130), "air pressure", at="n", size=13, color=RED); p.circle((350, 190), 5, fill=FILL_ORANGE); p.text((356, 190), "dry gas", at="e", size=14); p.circle((350, 165), 5, fill="#90caf9"); p.text((356, 165), "water vapour", at="e", size=14); p.text((340, 130), "dry gas + vapour", at="e", size=14, gap=0); p.text((340, 110), "= air pressure", at="e", size=14, gap=0); return p.svg()
@fig
def ring():
    d = 100 * math.sqrt(36.5 / 17) / (1 + math.sqrt(36.5 / 17)); assert abs(d - 59.4) < .05
    p = Pic("ring", 560, 130); X = lambda c: 60 + 4.4 * c; p.rect(X(0), 60, 440, 34, fill="#fafafa", rx=6); p.rect(X(0), 62, 16, 30, fill="#cfd8dc"); p.rect(X(100) - 16, 62, 16, 30, fill="#cfd8dc"); p.rect(X(d) - 5, 61, 10, 32, fill="#90a4ae", lw=0, color="none")
    p.text((X(0), 77), ce("NH3"), at="w", bold=True); p.text((X(100), 77), "HCl", at="e", bold=True); p.arrow((X(8), 77), (X(d) - 14, 77), color=BLUE); p.arrow((X(92), 77), (X(d) + 14, 77), color=RED); p.text((X(d), 96), "white ring", at="n", size=14)
    p.dim((X(0), 42), (X(d), 42), "59.4 cm", at="s", size=14); p.dim((X(d), 42), (X(100), 42), "40.6 cm", at="s", size=14); return p.svg()


# ------------------------------------------------------------------ speeds
def mb(T, M):
    """Share of molecules per m/s; M in kg/mol."""
    k = M / (2 * R * T); return lambda u: 4 * math.pi * (k / math.pi) ** 1.5 * u * u * math.exp(-k * u * u)
def whole(f, top): n = 4000; return sum(f((i + .5) * top / n) for i in range(n)) * top / n
def speed_plot(name, curves, top, peak, note=True, unit=440):
    ux, uy = unit / top, 190 / peak; q = Plot(name, (-top * .04, top * 1.06), (-peak * .16, peak * 1.22), unit=ux, yunit=uy); q.arrow((0, 0), (top * 1.04, 0), w=1.6); q.arrow((0, 0), (0, peak * 1.16), w=1.6); q.text((top * 1.0, 0), "speed", at="s", size=14); q.text((0, peak * 1.13), "share of molecules", at="e", size=14)
    for f, c in curves: assert abs(whole(f, top * 4) - 1) < 1e-3; q.curve(f, 0, top, color=c)
    return q
@fig
def maxwell():
    a, b = mb(300, .028), mb(900, .028); ua, ub = (math.sqrt(2 * R * T / .028) for T in (300, 900)); q = speed_plot("maxwell", ((a, BLUE), (b, RED)), 1800, a(ua)); assert abs(ub / ua - math.sqrt(3)) < 1e-9 and abs(b(ub) / a(ua) - 1 / math.sqrt(3)) < 1e-9
    for f, u, c in ((a, ua, BLUE), (b, ub, RED)): q.seg((u, 0), (u, f(u)), color=HELP, w=1.2, dash="4 3"); q.text((u, 0), f"{u:.0f}", at="s", size=13, color=c)
    q.text((620, a(620)), "300 K", at="ne", color=BLUE); q.text((1080, b(1080)), "900 K", at="ne", color=RED); return q.svg()
@fig
def speeds():
    M, T = .028, 300; f = mb(T, M); S = [math.sqrt(2 * R * T / M), math.sqrt(8 * R * T / math.pi / M), math.sqrt(3 * R * T / M)]; assert S == sorted(S) and [round(s / S[0], 2) for s in S] == [1, 1.13, 1.22]
    q = speed_plot("speeds", ((f, BLUE),), 1200, f(S[0]), unit=520)
    for u, c in zip(S, (GREEN, ORANGE, RED)): q.seg((u, 0), (u, f(u)), color=c, w=2)
    q.text((S[0], 0), "$u_{mp}$", at="sw", color=GREEN, gap=3); q.text((S[1], 0), "$u_{av}$", at="s", color=ORANGE); q.text((S[2], 0), "$u_{rms}$", at="se", color=RED, gap=3); q.text((760, f(600)), "1 : 1.13 : 1.22", size=15); return q.svg()


# ------------------------------------------------------------------ real gases
def z_axes(name, top, lo, hi, h=250, w=440):
    q = Plot(name, (-top * .02, top * 1.06), (lo, hi), unit=w / top, yunit=h / (hi - lo)); q.arrow((0, lo), (top * 1.03, lo), w=1.6); q.arrow((0, lo), (0, hi), w=1.6); q.seg((0, 1), (top, 1), color=INK, w=1.8, dash=DASH); q.text((0, 1), "1", at="w"); q.text((0, hi), "$Z$", at="w"); q.text((top * .5, lo), "pressure / bar", at="s", size=14); q.text((top, lo), str(top), at="s", size=14); q.text((0, lo), "0", at="s", size=14); return q
@fig
def z_pressure():
    q = z_axes("z_pressure", 400, .6, 1.5)
    for g, c, at in (("H2", BLUE, "n"), ("N2", GREEN, "n"), ("CH4", RED, "s")): f = lambda P, g=g: z(g, 273, P); q.curve(f, 0, 400, color=c); q.text((400, f(400)), ce(g), at="e", color=c, bold=True)
    assert all(z("H2", 273, P) > 1 for P in (1, 50, 400)) and z("N2", 273, 50) < 1 < z("N2", 273, 400) and z("CH4", 273, 100) < z("N2", 273, 100); q.text((185, 1), "ideal gas", at="n", size=14); return q.svg()
@fig
def z_temperature():
    q = z_axes("z_temperature", 400, .5, 1.5); a, b = VDW["N2"]; TB = a / RB / b; assert round(TB) == 426
    for T, c in ((200, BLUE), (TB, GREEN), (800, RED)): f = lambda P, T=T: z("N2", T, P); q.curve(f, 0, 400, color=c); q.text((400, f(400)), f"{T:.0f} K", at="e" if T != 800 else "se", color=c, size=14)
    assert z("N2", 200, 50) < 1 and z("N2", 800, 5) > 1 and abs(z("N2", TB, 10) - 1) < 2e-4; q.text((200, .5), "nitrogen", at="n", size=14, gap=10); return q.svg()
@fig
def real_ideal():
    # volumes in b, pressures in a/b^2, temperature 0.6 of the Boyle temperature (above Tc = 0.296 TB)
    t = .6; re = lambda v: t / (v - 1) - 1 / v ** 2; idl = lambda v: t / v; vx = 1 / (1 - t); assert abs(re(vx) - idl(vx)) < 1e-12 and re(2) > idl(2) and re(5) < idl(5)
    q = Plot("real_ideal", (-.4, 8.6), (-.06, .72), unit=48, yunit=420); q.arrow((0, 0), (8.5, 0), w=1.6); q.arrow((0, 0), (0, .7), w=1.6); q.text((8.1, 0), "volume", at="s", size=14); q.text((0, .69), "pressure", at="e", size=14)
    q.curve(re, root(lambda v: re(v) - .62, 1.2, 2.4), 8.2, color=BLUE); q.curve(idl, t / .62, 8.2, color=RED); q.seg((vx, 0), (vx, idl(vx)), color=HELP, w=1.3, dash="4 3"); q.seg((0, idl(vx)), (vx, idl(vx)), color=HELP, w=1.3, dash="4 3"); q.dot((vx, idl(vx)))
    q.text((1.72, re(1.72)), "real gas", at="ne", color=BLUE); q.text((1.02, .5), "ideal", at="w", color=RED, gap=4); q.text((5.6, idl(5.6)), "ideal", at="n", color=RED, size=14); q.text((5.6, re(5.6)), "real", at="s", color=BLUE, size=14); return q.svg()


LABEL = {.88: 1.35, .94: 1.5, 1: 1.75, 1.1: 1.95}      # volume at which each isotherm gets its name
def iso_axes(name, vmax=4.4, pmax=1.9, yunit=200):
    q = Plot(name, (-.25, vmax + .45), (.22, pmax + .12), unit=105, yunit=yunit); q.arrow((0, .3), (vmax + .35, .3), w=1.6); q.arrow((0, .3), (0, pmax + .1), w=1.6); q.text((vmax, .3), "volume", at="s", size=14); q.text((0, pmax + .07), "pressure", at="e", size=14); return q
@fig
def andrews():
    q = iso_axes("andrews"); q.region([(v, p) for v, p in dome() if v <= 4.4 and p >= .3], fill=FILL_GREEN, opacity=.55); Tc = 304
    for k, (t, c) in enumerate(((1.1, RED), (1, INK), (.94, PURPLE), (.88, BLUE))): isotherm(q, t, 4.4, 1.9, c); y = 1.85 - .1 * k; q.seg((3.2, y), (3.5, y), color=c, w=2.6); q.text((3.5, y), f"{t * Tc:.0f} K" + (" ($T_{c}$)" if t == 1 else ""), at="e", color=c, size=14)
    q.dot((1, 1), "critical point", at="ne", size=14); p, a, b = flat(.88); q.text(((a + b) / 2 - .1, p), "liquid + gas", at="s", size=14); q.text((.28, .75), "liquid", size=14); q.text((2.3, 1.35), "gas", size=14); return q.svg()
@fig
def ex_iso():
    q = iso_axes("ex_iso")
    for t, c, n in ((.88, BLUE, "$T_{1}$"), (.94, PURPLE, "$T_{2}$"), (1, INK, "$T_{c}$"), (1.1, RED, "$T_{3}$")):
        r = isotherm(q, t, 4.4, 1.9, c); v = LABEL[t]; q.text((v, flat(t)[0] if t < 1 else vdw(v, t)), n, at="n" if t < 1 else "ne", color=c, gap=5)
        if r:
            p, l, g = r; L = dict(zip(("start", "gas", "liq", "up"), "abcd" if t == .88 else "efgh")); up = root(lambda v: vdw(v, t) - 1.5, .34, l); s = 3.9 if t == .88 else 2.25
            q.dot((s, vdw(s, t)), L["start"], at="s", lcolor=c); q.dot((g, p), L["gas"], at="s", lcolor=c); q.dot((l, p), L["liq"], at="sw" if t == .88 else "se", lcolor=c); q.dot((up, 1.5), L["up"], at="w" if t == .88 else "e", lcolor=c)
    q.dot((1, 1), "j", at="ne"); return q.svg()
@fig
def ex_path():
    q = iso_axes("ex_path", pmax=3.4, yunit=105); q.region([(v, p) for v, p in dome() if v <= 4.4 and p >= .3], fill=FILL_GREEN, opacity=.55); t0, t1 = .90, 1.10
    p, l, g = isotherm(q, t0, 4.4, 2.2, BLUE); isotherm(q, 1, 4.4, 2.8, HELP, w=1.6); isotherm(q, t1, 4.4, 3.4, HELP, w=1.6)
    va, vd = 3.5, .57; A, F, G, D = (va, vdw(va, t0)), (va, vdw(va, t1)), (vd, vdw(vd, t1)), (vd, vdw(vd, t0)); assert va > g and vd < l and D[1] > p and all(vdw(v, t1) > max(pp for _, pp in dome()) or v > 1.8 for v in (vd, .8, 1, 1.5))
    q.arrow(A, F, color=RED, w=3); q.param(lambda s: va + s * (vd - va), lambda s: vdw(va + s * (vd - va), t1), 0, 1, color=RED, w=3); q.arrow(G, D, color=RED, w=3)
    q.dot(A, "A", at="s"); q.dot(F, "F", at="ne"); q.dot(G, "G", at="ne"); q.dot(D, "D", at="w"); q.dot((l, p), "C", at="sw"); q.dot((g, p), "B", at="ne"); q.dot((1, 1), "E", at="s")
    q.text((2.0, vdw(2.0, t1)), "above $T_{c}$", at="ne", size=14, color=RED); q.text((1.5, p), "cold isotherm", at="s", size=13, color=BLUE, gap=5); return q.svg()


# ------------------------------------------------------------------ liquids
@fig
def surface():
    p = Pic("surface", 460, 220); p.rect(20, 20, 420, 150, fill="#e3f2fd", color="none", lw=0); p.seg((20, 170), (440, 170), color=BLUE, w=2); p.seg((20, 200), (20, 20)); p.seg((20, 20), (440, 20)); p.seg((440, 20), (440, 200))
    for x, y, angs in ((130, 90, range(0, 360, 45)), (320, 160, range(180, 361, 45))):
        for a in angs: p.arrow((x + 12 * math.cos(math.radians(a)), y + 12 * math.sin(math.radians(a))), (x + 44 * math.cos(math.radians(a)), y + 44 * math.sin(math.radians(a))), color=RED if len(list(angs)) < 8 else GREEN, w=1.8)
        p.circle((x, y), 10, fill=FILL_ORANGE)
    p.text((130, 40), "inside: pulls cancel", at="s", size=14, gap=-2); p.text((320, 110), "surface: no pull from above", at="s", size=14, gap=0); p.text((60, 185), "air", size=14); return p.svg()
@fig
def laminar():
    p = Pic("laminar", 520, 220); p.rect(20, 14, 400, 16, fill="#cfd8dc")
    for k in range(6):
        p.rect(20, 30 + 26 * k, 400, 26, fill="#e3f2fd" if k % 2 else "#bbdefb", color=HELP, lw=.6)
        if k: p.arrow((60, 43 + 26 * k), (60 + 55 * k, 43 + 26 * k), color=BLUE, w=2.2)
        else: p.dot((60, 43), color=BLUE)
    p.text((430, 43), "at rest", at="e", size=14, gap=0); p.text((430, 173), "fastest", at="e", size=14, gap=0); p.text((220, 4), "fixed surface", at="c", size=14, gap=0); return p.svg()


# ------------------------------------------------------------------ exercises
@fig
def ex_vt():
    q = Plot("ex_vt", (-.4, 8), (-.5, 6.4), unit=46); q.arrow((0, 0), (7.6, 0), w=1.6); q.arrow((0, 0), (0, 6.2), w=1.6); q.text((7, 0), "temperature / K", at="s", size=14); q.text((0, 6.1), "volume", at="e", size=14); q.text((0, 0), "0", at="sw", size=14)
    for n, (s, x, c) in enumerate(((1.2, 4.4, BLUE), (.8, 5.4, RED), (.55, 6.2, GREEN), (.3, 6.8, ORANGE)), 1): q.seg((0, 0), (x * .35, s * x * .35), color=c, w=1.8, dash=DASH); q.seg((x * .35, s * x * .35), (x, s * x), color=c, w=2.6); q.text((x, s * x), f"$P_{n}$", at="ne", color=c)
    return q.svg()
@fig
def ex_pv_p():
    q = Plot("ex_pv_p", (-.5, 8.6), (-.6, 6.6), unit=46); q.arrow((0, 0), (8.3, 0), w=1.6); q.arrow((0, 0), (0, 6.5), w=1.6); q.text((7.6, 0), "$P$", at="s"); q.text((0, 6.4), "$PV$", at="w"); k = 2.8
    E = lambda x: k + .115 * x ** 2 * 2.2 - 1.9 * x * math.exp(-.28 * x) - 0 * x; F = lambda x: k - .35 * x + .17 * x ** 2
    for f, b, c, n, at in ((lambda x: .4 * x, 6.4, INK, "A", "se"), (lambda x: k, 7.6, GIVEN, "B", "se"), (lambda x: k + .13 * x, 7.6, ORANGE, "C", "ne"), (lambda x: k + .3 * x, 7.6, GREEN, "D", "ne"), (E, 4.95, RED, "E", "e"), (F, 5.6, PURPLE, "F", "e")): q.curve(f, 0, b, color=c); q.text((b, f(b)), n, at=at, color=c, bold=True)
    assert E(0) == F(0) == k and E(1.5) < k < E(4.9) and F(1) < k < F(5.5); return q.svg()
@fig
def ex_match():
    ps = []
    for n, f, a, b in (("i", lambda x: 1.1 / x, .34, 3.6), ("ii", lambda x: .8 * x, 0, 3.6), ("iii", lambda x: 1.7, 0, 3.6)): q = Plot(n, (-.3, 4), (-.3, 3.6), unit=42); q.arrow((0, 0), (3.9, 0), w=1.6); q.arrow((0, 0), (0, 3.5), w=1.6); q.curve(f, a, b, color=BLUE); ps.append(q)
    return panels(ps, cols=3, captions=["(i)", "(ii)", "(iii)"])
WATER = ((273.16, 4.588), (278.15, 6.545), (283.15, 9.212), (293.15, 17.546), (303.15, 31.855), (313.15, 55.392), (318.15, 71.968), (323.15, 92.647), (333.15, 149.61), (343.15, 234.03), (353.15, 355.64), (363.15, 526.41), (373.15, 760.70), (374.5, 798))
def water(T):
    """Vapour pressure of water in mm Hg: straight lines of ln P against 1/T between table values."""
    for (a, p), (b, q) in zip(WATER, WATER[1:]):
        if a <= T <= b: s = (1 / a - 1 / T) / (1 / a - 1 / b); return math.exp(math.log(p) + s * math.log(q / p))
def clap(Tb, P0):
    """Curve through P0 mm Hg at 273 K and 760 at Tb."""
    B = math.log(760 / P0) / (1 / 273 - 1 / Tb); return lambda T: 760 * math.exp(B * (1 / Tb - 1 / T))
@fig
def ex_vapour():
    C = (("A", clap(315, 193), BLUE, 315, (292, "nw")), ("B", clap(345, 45), RED, 345, (326, "nw")), ("C", clap(349, 20), PURPLE, 349, (338, "se")), ("D", water, GREEN, 373.15, (360, "se"))); T60 = root(lambda T: water(T) - 60, 300, 330); assert abs(T60 - 314.7) < .1 and abs(C[0][1](315) - 760) < 1e-6 and abs(C[1][1](345) - 760) < 1e-6
    q = Plot("ex_vapour", (262, 384), (-100, 900), unit=4.3, yunit=.42); q.arrow((273, 0), (382, 0), w=1.6); q.arrow((273, 0), (273, 890), w=1.6)
    for T in range(273, 374, 10): q.seg((T, -8), (T, 0), w=1.2); q.seg((T, 0), (T, 850), color="#eceff1", w=1)
    for T in range(273, 374, 20): q.text((T, -4), str(T), at="s", size=12, gap=4)
    for P in range(0, 801, 100): q.seg((272, P), (273, P), w=1.2); q.seg((273, P), (380, P), color="#eceff1", w=1)
    for P in range(200, 801, 200): q.text((272, P), str(P), at="w", size=12, gap=3)
    for n, f, c, Tb, (T, at) in C:
        q.curve(f, 273.2, 374 if n == "D" else root(lambda T: f(T) - 850, 280, 372), color=c); q.text((T, f(T)), n, at=at, color=c, bold=True, gap=4); q.dot((Tb, 760), color=c, r=3)
    q.seg((273, 760), (381, 760), color=INK, w=1.4, dash=DASH); q.text((272, 760), "760", at="w", size=12, gap=3, bold=True); q.seg((273, 60), (T60, 60), color=GREEN, w=1.4, dash="4 3"); q.seg((T60, 60), (T60, 0), color=GREEN, w=1.4, dash="4 3"); q.text((272, 60), "60", at="w", size=12, gap=3, bold=True)
    q.text((285, 870), "vapour pressure / mm Hg", at="e", size=13, gap=-30); q.text((330, -58), "temperature / K", at="s", size=13, gap=4); return q.svg()


# ------------------------------------------------------------------ test figures
@fig
def t_speeds():
    fs = [mb(400, m) for m in (.0399, .0202, .0110)]; us = [math.sqrt(2 * R * 400 / m) for m in (.0399, .0202, .0110)]; q = speed_plot("t_speeds", tuple(zip(fs, (BLUE, GREEN, RED))), 2000, fs[0](us[0]))
    for f, u, n, c in zip(fs, us, "PQR", (BLUE, GREEN, RED)): q.text((u * 1.22, f(u * 1.22)), n, at="ne", color=c, bold=True)
    return q.svg()
def bulbs(name, L, Rr, labels, below, r=(44, 58), fills=("#fff8e1", "#e3f2fd"), valve=True):
    p = Pic(name, 440, 190); xs = (90, 330); p.rect(xs[0] + r[0] - 4, 104, xs[1] - r[1] - xs[0] - r[0] + 8, 12, fill="#fafafa")
    for x, rr, f, ls, b in zip(xs, r, fills, labels, below):
        p.circle((x, 110), rr, fill=f, w=1.8)
        for i, s in enumerate(ls): p.text((x, 110 + 9 * (len(ls) - 1) - 18 * i), s, size=14, bold=i == 0)
        p.text((x, 36), b, size=14)
    if valve: x = (xs[0] + r[0] + xs[1] - r[1]) / 2; p.poly(((x - 10, 122), (x - 10, 98), (x + 10, 122), (x + 10, 98)), fill="#cfd8dc"); p.text((x, 126), "tap, closed", at="n", size=13)
    return p.svg()
@fig
def t_bulbs(): return bulbs("t_bulbs", 3, 2, ((ce("NH3"), "2.0 bar"), ("HCl", "2.0 bar")), ("3.0 L", "2.0 L"), r=(58, 50))
@fig
def t_cold(): return bulbs("t_cold", 1, 1, (("1.00 L", "373 K"), ("1.00 L", "298 K")), ("kept hot", "in cool water"), r=(50, 50), fills=("#ffe0b2", "#e3f2fd"), valve=False)
@fig
def t_z():
    q = Plot("t_z", (-8, 424), (.6, 1.5), unit=1.1, yunit=270); q.arrow((0, .62), (415, .62), w=1.6); q.arrow((0, .62), (0, 1.48), w=1.6); q.seg((0, 1), (400, 1), w=1.8, dash=DASH); q.text((0, 1), "1", at="w"); q.text((0, 1.47), "$Z$", at="w"); q.text((380, .62), "pressure", at="s", size=14)
    for g, n, c in (("H2", "P", BLUE), ("N2", "Q", GREEN), ("CH4", "R", RED)): f = lambda P, g=g: z(g, 273, P); q.curve(f, 0, 400, color=c); q.text((400, f(400)), n, at="e", color=c, bold=True)
    return q.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
