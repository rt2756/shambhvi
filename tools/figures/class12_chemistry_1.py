"""Figures for class 12 chemistry Ch 1, Solutions. Every curve is calculated: Raoult's law, one-parameter (Margules) deviations, boiling diagrams from
vapour pressure equations, and the counts in the particle pictures are asserted. In the pictures of boiling and freezing the gap between
the two curves is drawn larger than for a real dilute solution, so that it can be seen."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce

OUT = out_dir("assets/img/class12/chemistry/1")
RED, BLUE, GREEN, WATER, WALL = ASK, GIVEN, ANS, "#e3f2fd", INK
KH = dict(N2_303=88.84, N2_293=76.48, O2_293=34.86)          # kbar
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn


def root(f, a, b):
    s = f(a) > 0; assert (f(b) > 0) != s, (f(a), f(b))
    for _ in range(80):
        m = (a + b) / 2; a, b = (m, b) if (f(m) > 0) == s else (a, m)
    return (a + b) / 2


def frame(name, xl, yl, ux, uy, xlab, ylab, xt=(), yt=(), yf="{:g}", xf="{:g}", yside=False, size=14):
    """Box axes: x axis at the bottom, y axis on the left, tick labels outside."""
    (x0, x1), (y0, y1) = xl, yl; q = Plot(name, xl, yl, unit=ux, yunit=uy)
    q.seg((x0, y0), (x1, y0), w=1.6); q.seg((x0, y0), (x0, y1), w=1.6)
    for x in xt: a, b = q.T((x, y0)); q.items.append(f'<line x1="{a}" y1="{b}" x2="{a}" y2="{b + 5}" stroke="{INK}" stroke-width="1.3"/>'); q.text((x, y0), xf.format(x), at="s", size=13)
    for y in yt: a, b = q.T((x0, y)); q.items.append(f'<line x1="{a - 5}" y1="{b}" x2="{a}" y2="{b}" stroke="{INK}" stroke-width="1.3"/>'); q.text((x0, y), yf.format(y), at="w", size=13, gap=8)
    q.text(((x0 + x1) / 2, y0), xlab, at="s", size=size, gap=28 if xt else 8); q.text((x0, y1), ylab, at="n", size=size, gap=6); return q


# ------------------------------------------------------------------ gases
@fig
def henry():
    p = Pic("henry", 520, 250); gas = {}; dis = {}
    G = [(28, 200), (66, 178), (110, 205), (150, 182), (40, 150), (88, 146), (132, 152), (162, 208)]
    for k, (x, top, n, m) in enumerate(((30, 222, 8, 3), (300, 164, 8, 6))):
        p.rect(x, 20, 180, 78, fill=WATER, color="none", lw=0); p.seg((x, 98), (x + 180, 98), color=BLUE, w=1.8)
        p.seg((x, 235), (x, 20)); p.seg((x, 20), (x + 180, 20)); p.seg((x + 180, 20), (x + 180, 235)); p.rect(x + 2, top, 176, 10, fill="#90a4ae")
        h = top - 98; pts = [(x + a, 98 + 9 + (b - 146) / 62 * (h - 26) + (2 if k else 5)) for a, b in G[:n]]
        dd = [(x + 25 + 130 * ((i * 2.0 + .5) % m) / m + 6, 38 + 30 * (i % 2)) for i in range(m)]
        for c in pts: p.circle(c, 6, fill=FILL_ORANGE); assert 98 + 6 < c[1] < top - 7
        for c in dd: p.circle(c, 6, fill=RED)
        gas[k] = n / h; dis[k] = m
        for i in range(k + 1): p.arrow((x + 90 + (i * 24 - 12 if k else 0), top + 40), (x + 90 + (i * 24 - 12 if k else 0), top + 14), color=GREEN, w=2.4)
        p.text((x + 90, 6), "pressure $p$" if not k else "pressure $2p$", size=14, bold=True, gap=0)
    # the free height is twice as large in the first cylinder
    assert abs(gas[1] / gas[0] - 124 / 66) < 1e-9 and dis[1] == 2 * dis[0]
    return p.svg()
@fig
def henry_lines():
    q = frame("henry_lines", (0, 10), (0, 1000), 42, .27, "mole fraction $x$ / 10$^{−3}$", "partial pressure / bar", range(0, 11, 2), range(0, 1001, 250))
    for key, c, n in (("N2_303", RED, ce("N2") + ", 303 K"), ("N2_293", ORANGE, ce("N2") + ", 293 K"), ("O2_293", BLUE, ce("O2") + ", 293 K")):
        K = KH[key]; f = lambda x: K * x; assert abs(f(10) - K * 1000 * .010) < 1e-9; q.curve(f, 0, 10, color=c); q.text((10, f(10)), n, at="e", color=c, size=14)
    return q.svg()


# ------------------------------------------------------------------ Raoult
@fig
def raoult():
    a, b = 200, 415; q = frame("raoult", (0, 1), (0, 460), 400, .55, "mole fraction of " + ce("CH2Cl2"), "vapour pressure / mm Hg", (0, .2, .4, .6, .8, 1), range(0, 401, 100)); q.seg((1, 0), (1, 460), w=1.6)
    q.curve(lambda x: a * (1 - x), 0, 1, color=RED, dash=DASH, w=2.2); q.curve(lambda x: b * x, 0, 1, color=BLUE, dash=DASH, w=2.2); q.curve(lambda x: a + (b - a) * x, 0, 1, color=GREEN, w=3)
    q.dot((0, a)); q.dot((1, b)); q.text((1, b), "415 (pure " + ce("CH2Cl2") + ")", at="e", size=14); q.text((.02, 305), "200 (pure " + ce("CHCl3") + ")", at="e", size=14, gap=0)
    q.text((.55, a + (b - a) * .55), "total", at="nw", color=GREEN, bold=True); q.text((.85, b * .85), ce("CH2Cl2"), at="se", color=BLUE, gap=4); q.text((.8, a * .2), ce("CHCl3"), at="ne", color=RED, gap=4); return q.svg()
@fig
def surface():
    p = Pic("surface", 520, 215); solute = {(1, 2), (3, 2), (6, 2), (2, 1), (5, 0), (7, 1), (0, 0)}; up = {}
    for k in (0, 1):
        x = 20 + 260 * k; p.rect(x, 25, 220, 92, fill=WATER, color="none", lw=0); p.seg((x, 200), (x, 25)); p.seg((x, 25), (x + 220, 25)); p.seg((x + 220, 25), (x + 220, 200)); up[k] = 0
        for i in range(8):
            for j in range(3):
                s = k and (i, j) in solute; c = (x + 19 + 26 * i, 42 + 29 * j); p.circle(c, 11, fill=FILL_ORANGE if s else "#90caf9", w=1.2)
                if j == 2 and not s: p.arrow((c[0], c[1] + 14), (c[0], c[1] + 40), color=RED, w=1.8); up[k] += 1
        p.text((x + 110, 8), "pure solvent" if not k else "solution", bold=True, size=15, gap=0)
    assert up == {0: 8, 1: 5}
    for x, y in ((45, 175), (100, 160), (150, 185), (205, 168), (75, 192), (180, 150), (125, 172), (222, 190)): p.circle((x, y + 6), 6, fill="#90caf9", w=1)
    for x, y in ((310, 178), (370, 162), (420, 186), (465, 170), (340, 194)): p.circle((x, y + 6), 6, fill="#90caf9", w=1)
    return p.svg()
def margules(A, a, b):
    """Partial pressures of 1 and 2 against x2 with ln(gamma1) = A x2^2, ln(gamma2) = A x1^2."""
    return (lambda x: a * (1 - x) * math.exp(A * x * x)), (lambda x: b * x * math.exp(A * (1 - x) ** 2))
def dev(name, A, title=None, a=.7, b=.9, letters=None):
    f, g = margules(A, a, b); t = lambda x: f(x) + g(x); top = 1.32 if A > 0 else 1.08; q = Plot(name, (0, 1), (0, top), unit=270, yunit=185 if A > 0 else 226)
    q.seg((0, 0), (1, 0), w=1.6); q.seg((0, 0), (0, top), w=1.6); q.seg((1, 0), (1, top), w=1.6); s = 1 if A > 0 else -1
    for u, v in ((a, 0), (0, b), (a, b)): q.seg((0, u), (1, v), color=HELP, w=1.6, dash=DASH)
    for h, c, w in ((f, RED, 2.2), (g, BLUE, 2.2), (t, GREEN, 3)): q.curve(h, 0, 1, color=c, w=w)
    for i in range(1, 20): x = i / 20; assert s * (f(x) - a * (1 - x)) > 0 and s * (g(x) - b * x) > 0 and s * (t(x) - a - (b - a) * x) > 0
    q.text((0, 0), "$x_2 = 0$", at="s", size=13); q.text((1, 0), "$x_2 = 1$", at="s", size=13); q.text((0, a), "$p_1^{°}$", at="w", color=RED); q.text((1, b), "$p_2^{°}$", at="e", color=BLUE)
    q.text((.5, t(.5)), "total", at="n" if A > 0 else "s", color=GREEN, bold=True, gap=5); q.text((.2, f(.2)), "$p_1$", at="ne" if A > 0 else "sw", color=RED, gap=4); q.text((.8, g(.8)), "$p_2$", at="nw" if A > 0 else "se", color=BLUE, gap=4); return q
@fig
def deviations(): return panels([dev("positive", .95), dev("negative", -.95)], cols=2, captions=["Positive deviation", "Negative deviation"], gap=24)


# ------------------------------------------------------------------ structures
def label(p, c, s, size=17, color=INK, r=11, bold=False):
    x, y = p.T(c); p.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/>'); p.text(c, s, size=size, color=color, bold=bold)
def bond(p, a, b, n=1, off=3.2, **kw):
    d = dist(a, b); ux, uy = -(b[1] - a[1]) / d * off, (b[0] - a[0]) / d * off
    if n == 1: p.seg(a, b, w=2, **kw)
    else:
        for s in (1, -1): p.seg((a[0] + s * ux, a[1] + s * uy), (b[0] + s * ux, b[1] + s * uy), w=2, **kw)
@fig
def hbond():
    p = Pic("hbond", 540, 200); C, H, O, K = (110, 100), (185, 100), (300, 100), (375, 100)
    ends = [(C, (70, 160), "Cl"), (C, (70, 40), "Cl"), (C, (35, 100), "Cl"), (K, (420, 155), ce("CH3")), (K, (420, 45), ce("CH3"))]
    for a, b, s in ends: bond(p, a, b)
    bond(p, C, H); bond(p, O, K, 2); p.seg((198, 100), (286, 100), color=RED, w=2.6, dash="2 6")
    for a, b, s in ends: label(p, b, s, r=14)
    label(p, C, "C"); label(p, K, "C"); label(p, H, "H", color=BLUE); label(p, O, "O", color=RED); p.text((185, 114), "$δ+$", at="n", size=14, color=BLUE, gap=0); p.text((300, 114), "$δ−$", at="n", size=14, color=RED, gap=0)
    p.text((242, 72), "hydrogen bond", size=14, color=RED); p.text((110, 8), "chloroform", bold=True); p.text((375, 8), "acetone", bold=True); return p.svg()
@fig
def dimer():
    p = Pic("dimer", 480, 180); turn = lambda c: (480 - c[0], 190 - c[1]); M = dict(Me=(50, 95), C=(125, 95), O=(168, 145), OH=(168, 45), H=(212, 45)); N = {k: turn(v) for k, v in M.items()}
    for m in (M, N): bond(p, m["Me"], m["C"]); bond(p, m["C"], m["O"], 2); bond(p, m["C"], m["OH"]); bond(p, m["OH"], m["H"])
    for a, b in ((M["H"], N["O"]), (N["H"], M["O"])): assert a[1] == b[1] and dist(a, b) > dist(M["H"], M["OH"]); p.seg(a, b, color=RED, w=2.6, dash="2 6")
    for m in (M, N): label(p, m["Me"], ce("CH3"), r=17); label(p, m["C"], "C"); label(p, m["O"], "O", color=RED); label(p, m["OH"], "O", color=RED); label(p, m["H"], "H", color=BLUE)
    p.text((240, 95), "hydrogen bonds", size=14, color=RED); return p.svg()


# ------------------------------------------------------------------ boiling diagrams
ANT = dict(benzene=(6.90565, 1211.033, 220.79), toluene=(6.95464, 1344.8, 219.482), water=(8.07131, 1730.63, 233.426))     # log10(p / mm Hg), t in deg C
def antoine(n): A, B, C = ANT[n]; return lambda t: 10 ** (A - B / (C + t))
def bubble(P1, P2, x2, A=0, P=760, lo=20, hi=160):
    """(temperature, y2) at which a liquid with mole fraction x2 boils."""
    g1, g2 = math.exp(A * x2 ** 2), math.exp(A * (1 - x2) ** 2); T = root(lambda t: g1 * (1 - x2) * P1(t) + g2 * x2 * P2(t) - P, lo, hi); return T, g2 * x2 * P2(T) / P
@fig
def fractional():
    t, b = antoine("toluene"), antoine("benzene"); L = [(i / 100, *bubble(t, b, i / 100)) for i in range(101)]; assert abs(L[0][1] - 110.6) < .1 and abs(L[-1][1] - 80.1) < .1 and all(y > x for x, _, y in L[1:-1])
    q = frame("fractional", (0, 1), (76, 116), 480, 7.4, "mole fraction of benzene", "temperature / °C", (0, .2, .4, .6, .8, 1), range(80, 116, 10)); q.seg((1, 76), (1, 116), w=1.6)
    q._path([(y, T) for _, T, y in L], RED, 2.6, None); q._path([(x, T) for x, T, _ in L], BLUE, 2.6, None); x, P = .2, [(.2, 78)]
    for k in range(6):
        T, y = bubble(t, b, x); P += [(x, T), (y, T)]; x = y
    P.append((x, bubble(t, b, x)[0]))
    for u, v in zip(P, P[1:]): q.seg(u, v, color=GREEN, w=2)
    assert x > .97; q.dot(P[0], "A", at="w"); q.dot(P[1], "B", at="sw"); q.dot(P[2], "C", at="ne"); q.dot(P[3], "D", at="sw")
    q.text((.55, 104), "vapour", color=RED, bold=True); q.text((.42, 86), "liquid", color=BLUE, bold=True); q.text((0, 110.6), "110.6 (toluene)", at="ne", size=13, gap=4); q.text((1, 80.1), "80.1 (benzene)", at="e", size=13); return q.svg()
def azeo(name, A, t1, t2, letters=("",)):
    f = lambda tb: lambda t: 760 * math.exp(4300 * (1 / (tb + 273.15) - 1 / (t + 273.15))); L = [(i / 200, *bubble(f(t1), f(t2), i / 200, A)) for i in range(201)]; Ts = [T for _, T, _ in L]
    k = Ts.index(min(Ts) if A > 0 else max(Ts)); x, T, y = L[k]; assert 0 < k < 200 and abs(x - y) < .012, (x, y); lo, hi = min(Ts) - 7, max(Ts) + 6
    q = Plot(name, (0, 1), (lo, hi), unit=270, yunit=200 / (hi - lo)); q.seg((0, lo), (1, lo), w=1.6); q.seg((0, lo), (0, hi), w=1.6); q.seg((1, lo), (1, hi), w=1.6)
    q._path([(y, T) for _, T, y in L], RED, 2.6, None); q._path([(x, T) for x, T, _ in L], BLUE, 2.6, None); q.seg((x, T), (x, lo), color=HELP, w=1.4, dash="4 3"); q.dot((x, T)); q.text((0, hi), "temperature", at="n", size=13, gap=4)
    q.text((0, lo), "pure 1", at="s", size=13); q.text((1, lo), "pure 2", at="s", size=13); q.text((x, lo), "azeotrope", at="s", size=13); return q, x, T, L
@fig
def azeotropes():
    a, xa, Ta, La = azeo("min", 1.3, 86, 78); b, xb, Tb, Lb = azeo("max", -1.3, 78, 86)
    a.text((.42, max(T for _, T, _ in La) - .5), "vapour", color=RED, size=14); a.text((.22, Ta - 1), "liquid", color=BLUE, size=14); b.text((.3, Tb + 1), "vapour", color=RED, size=14); b.text((.34, min(T for _, T, _ in Lb) - 1), "liquid", color=BLUE, size=14)
    return panels([a, b], cols=2, captions=["Minimum boiling", "Maximum boiling"], gap=24)
@fig
def bubble_dew():
    a, b = .4, .6; liq = lambda x: a + (b - a) * x; vap = lambda y: 1 / ((1 - y) / a + y / b); assert abs(vap(.5) - .48) < 1e-12 and abs(liq(.5) - .5) < 1e-12 and all(vap(i / 10) < liq(i / 10) for i in range(1, 10))
    q = frame("bubble_dew", (0, 1), (.36, .64), 420, 950, "mole fraction of B", "pressure / bar", (0, .25, .5, .75, 1), (.4, .5, .6), yf="{:.2f}"); q.seg((1, .36), (1, .64), w=1.6)
    q.curve(liq, 0, 1, color=BLUE); q.curve(vap, 0, 1, color=RED); q.seg((.5, .36), (.5, .62), color=GREEN, w=2, dash=DASH); q.dot((.5, .48), "first drop, 0.48", at="se", size=14); q.dot((.5, .5), "last bubble, 0.50", at="nw", size=14)
    q.text((.86, liq(.86)), "liquid", at="nw", color=BLUE, bold=True, gap=4); q.text((.84, vap(.84)), "vapour", at="se", color=RED, bold=True, gap=4); q.text((.22, .57), "all liquid", size=14); q.text((.75, .42), "all vapour", size=14); return q.svg()


# ------------------------------------------------------------------ boiling and freezing point
@fig
def boiling():
    w = lambda T: antoine("water")(T - 273.15) / 750.06; s = lambda T: .86 * w(T); T0, T1 = root(lambda T: w(T) - 1.013, 350, 390), root(lambda T: s(T) - 1.013, 350, 400); assert abs(T0 - 373.15) < .1 and T1 > T0
    q = Plot("boiling", (357, 383), (.45, 1.32), unit=17, yunit=290); q.seg((357, .45), (383, .45), w=1.6); q.seg((357, .45), (357, 1.32), w=1.6); q.text((357, 1.32), "vapour pressure", at="n", size=14); q.text((359.5, .45), "temperature", at="s", size=14, gap=6)
    q.curve(w, 357, root(lambda T: w(T) - 1.3, 370, 390), color=BLUE); q.curve(s, 357, root(lambda T: s(T) - 1.25, 370, 395), color=RED); q.seg((357, 1.013), (383, 1.013), color=HELP, w=1.5, dash=DASH); q.text((357, 1.013), "1.013 bar", at="w", size=14)
    for T, c in ((T0, BLUE), (T1, RED)): q.seg((T, 1.013), (T, .45), color=HELP, w=1.3, dash="4 3"); q.dot((T, 1.013), color=c)
    q.text((T0, .45), "$T_{b}^{°}$", at="s", color=BLUE); q.text((T1, .45), "$T_{b}$", at="s", color=RED); q.arrow((T0, .56), (T1, .56), color=GREEN, both=True); q.text(((T0 + T1) / 2, .56), "$ΔT_{b}$", at="n", color=GREEN, gap=3)
    q.text((365, w(365)), "water", at="nw", color=BLUE, bold=True); q.text((367, s(367)), "solution", at="se", color=RED, bold=True); return q.svg()
@fig
def freezing():
    liq = lambda T: math.exp(5400 * (1 / 273.15 - 1 / T)); sol = lambda T: math.exp(16000 * (1 / 273.15 - 1 / T)); mix = lambda T: .72 * liq(T); T1 = root(lambda T: sol(T) - mix(T), 255, 272); assert abs(sol(273.15) - liq(273.15)) < 1e-12 and T1 < 273.15 and sol(270) < liq(270)
    q = Plot("freezing", (261, 281), (.2, 1.6), unit=22, yunit=190); q.seg((261, .2), (281, .2), w=1.6); q.seg((261, .2), (261, 1.6), w=1.6); q.text((261, 1.6), "vapour pressure", at="n", size=14); q.text((264, .2), "temperature", at="s", size=14, gap=6)
    q.curve(sol, 262, 273.15, color=INK, w=3); q.curve(liq, 266, 273.15, color=BLUE, w=2, dash=DASH); q.curve(liq, 273.15, 279.2, color=BLUE); q.curve(mix, T1, 280, color=RED)
    for T, c in ((273.15, BLUE), (T1, RED)): q.seg((T, sol(T)), (T, .2), color=HELP, w=1.3, dash="4 3"); q.dot((T, sol(T)), color=c)
    q.text((273.15, .2), "$T_{f}^{°}$", at="s", color=BLUE); q.text((T1, .2), "$T_{f}$", at="s", color=RED); q.arrow((T1, .32), (273.15, .32), color=GREEN, both=True); q.text(((T1 + 273.15) / 2, .32), "$ΔT_{f}$", at="n", color=GREEN, gap=3)
    q.text((267.6, sol(267.6)), "solid", at="nw", bold=True, gap=4); q.text((276.2, liq(276.2)), "pure liquid", at="nw", color=BLUE, bold=True); q.text((276.5, mix(276.5)), "solution", at="se", color=RED, bold=True); return q.svg()


# ------------------------------------------------------------------ osmosis
@fig
def funnel():
    p = Pic("funnel", 520, 300); p.rect(60, 20, 260, 105, fill=WATER, color="none", lw=0); p.seg((60, 125), (150, 125), color=BLUE, w=1.8); p.seg((230, 125), (320, 125), color=BLUE, w=1.8)
    body = [(140, 60), (140, 80), (182, 125), (182, 285), (198, 285), (198, 125), (240, 80), (240, 60)]; p.poly([(140, 60), (140, 80), (182, 125), (182, 235), (198, 235), (198, 125), (240, 80), (240, 60)], fill=FILL_ORANGE, color="none", lw=0); p.poly(body, close=False)
    p.seg((182, 235), (198, 235), color=ORANGE, w=2); p.seg((136, 60), (244, 60), color=PURPLE, w=4, dash="6 3"); p.seg((60, 150), (60, 20)); p.seg((60, 20), (320, 20)); p.seg((320, 20), (320, 150))
    for x in (160, 190, 220): p.arrow((x, 34), (x, 72), color=BLUE, w=2.2)
    p.dim((218, 125), (218, 235), "height that", at="e", size=14); p.text((225, 160), "has built up", at="e", size=14, gap=0)
    p.seg((244, 60), (345, 60), color=HELP, w=1.2); p.text((345, 60), "membrane", at="e", size=14, color=PURPLE, gap=4); p.seg((225, 85), (345, 85), color=HELP, w=1.2); p.text((345, 85), "sugar solution", at="e", size=14, gap=4); p.text((100, 95), "water", size=14, color=BLUE); return p.svg()
@fig
def cells():
    p = Pic("cells", 620, 210)
    for k, (cap, sub, r, way) in enumerate((("more than 0.9%", "shrinks", 30, 1), ("0.9% salt", "stays the same", 42, 0), ("less than 0.9%", "swells", 56, -1))):
        x = 105 + 205 * k; p.rect(x - 95, 45, 190, 155, fill=WATER, color=HELP, rx=6); y = 122
        if way == 1: p.poly([(x + (r + (6 if i % 2 else -4)) * math.cos(math.pi * i / 10), y + (r + (6 if i % 2 else -4)) * math.sin(math.pi * i / 10)) for i in range(20)], fill="#ef9a9a")
        else: p.circle((x, y), r, fill="#ef9a9a")
        for a in (45, 135, 225, 315):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); q = lambda d: (x + d * c, y + d * s)
            if way == 1: p.arrow(q(r - 12), q(r + 22), color=BLUE, w=2.2)
            elif way == -1: p.arrow(q(r + 24), q(r - 10), color=BLUE, w=2.2)
            else: p.arrow(q(r - 13), q(r + 15), color=BLUE, w=2, both=True)
        p.text((x, 30), cap, bold=True, size=15); p.text((x, 9), sub, size=14)
    return p.svg()
@fig
def reverse():
    p = Pic("reverse", 660, 235)
    for k, (cap, sub, way, push) in enumerate((("no pressure", "osmosis", 1, None), ("pressure $Π$", "no net flow", 0, "$Π$"), ("more than $Π$", "reverse osmosis", -1, "$> Π$"))):
        x = 15 + 220 * k; p.rect(x, 50, 95, 90, fill=WATER, color="none", lw=0); p.rect(x + 95, 50, 95, 90, fill=FILL_ORANGE, color="none", lw=0); p.seg((x, 140), (x + 95, 140), color=BLUE, w=1.6); p.seg((x + 95, 140), (x + 190, 140), color=ORANGE, w=1.6)
        p.seg((x, 175), (x, 50)); p.seg((x, 50), (x + 190, 50)); p.seg((x + 190, 50), (x + 190, 175)); p.seg((x + 95, 175), (x + 95, 140), w=2); p.seg((x + 95, 140), (x + 95, 50), color=PURPLE, w=4, dash="6 3")
        p.text((x + 47, 62), "water", size=13, color=BLUE); p.text((x + 143, 62), "salt solution", size=13)
        if push: p.rect(x + 98, 141, 90, 9, fill="#90a4ae"); p.arrow((x + 143, 190), (x + 143, 153), color=RED, w=3); p.text((x + 143, 192), push, at="n", color=RED, bold=True, gap=2)
        for y in (90, 115):
            a, b = (x + 70, y), (x + 122, y)
            if way == 1: p.arrow(a, b, color=GREEN, w=2.6)
            elif way == -1: p.arrow(b, a, color=GREEN, w=2.6)
            elif y == 90: p.arrow(a, b, color=GREEN, w=2)
            else: p.arrow(b, a, color=GREEN, w=2)
        p.text((x + 95, 32), cap, bold=True, size=15); p.text((x + 95, 10), sub, size=14)
    return p.svg()
@fig
def count():
    p = Pic("count", 520, 230); data = (("sugar", 4, "4", FILL_GREEN, "nothing", "happens"), ("KCl", 4 * (1 + .5), "6", FILL_BLUE, "half", "dissociated"), ("KCl", 4 * 2, "8", FILL_BLUE, "fully", "dissociated"), ("acid", 4 / 2, "2", FILL_ORANGE, "fully", "paired"))
    p.seg((30, 62), (500, 62), w=1.6); p.seg((30, 62 + 72), (500, 62 + 72), color=HELP, w=1.4, dash=DASH); p.text((36, 134), "4 units dissolved", at="ne", size=13, gap=4)
    for k, (s, n, t, f, a, b) in enumerate(data):
        x = 50 + 120 * k + 20; assert n == int(t); p.rect(x, 62, 56, 18 * n, fill=f); p.text((x + 28, 62 + 18 * n), t, at="n", bold=True, gap=4) if n != 4 else p.text((x + 28, 62 + 9 * n), t, bold=True)
        p.text((x + 28, 50), s, bold=True, size=14); p.text((x + 28, 31), a, size=13); p.text((x + 28, 14), b, size=13)
    return p.svg()
def boxed(name, w1, w2, l1, l2, arrow=True):
    """Two beakers under a cover; w1, w2 are the heights of liquid."""
    p = Pic(name, 440, 230); p.rect(15, 20, 410, 200, fill="#fafafa", rx=10)
    for x, h, ls, f in ((60, w1, l1, WATER), (260, w2, l2, FILL_ORANGE)):
        p.rect(x, 35, 120, h, fill=f, color="none", lw=0); p.seg((x, 35 + h), (x + 120, 35 + h), color=BLUE, w=1.6); p.seg((x, 140), (x, 35)); p.seg((x, 35), (x + 120, 35)); p.seg((x + 120, 35), (x + 120, 140))
        for i, s in enumerate(ls): p.text((x + 60, 64 - 18 * i if h > 40 else 60 - 16 * i), s, size=14, bold=i == 0)
    if arrow: p.param(lambda t: 220 - 100 * math.cos(t), lambda t: 125 + 60 * math.sin(t), .35, math.pi - .4, color=GREEN, w=2.4); e = lambda t: (220 - 100 * math.cos(t), 125 + 60 * math.sin(t)); p.arrow(e(math.pi - .42), e(math.pi - .28), color=GREEN, w=2.4); p.text((220, 192), "water vapour", at="n", color=GREEN, size=14, gap=2)
    return p
@fig
def two_beakers(): assert 74 == 2 * 37; return boxed("two_beakers", 42, 84, ("glucose", "0.10 mol"), ("NaCl", "0.10 mol")).svg()


# ------------------------------------------------------------------ exercise 37
ACE = ((0, 0, 632.8), (.118, 54.9, 548.1), (.234, 110.1, 469.4), (.360, 202.4, 359.7), (.508, 322.7, 257.7), (.582, 405.9, 193.6), (.645, 454.1, 161.2), (.721, 521.1, 120.7))
@fig
def ex_acetone():
    q = frame("ex_acetone", (0, 1), (0, 800), 440, .42, "mole fraction of acetone", "vapour pressure / mm Hg", (0, .2, .4, .6, .8, 1), range(0, 801, 200)); q.seg((1, 0), (1, 800), w=1.6); a, c = 741.8, 632.8
    for u, v in ((0, a), (c, 0), (c, a)): q.seg((0, u), (1, v), color=HELP, w=1.6, dash=DASH)
    def smooth(pts):
        """Curve through the points (Catmull-Rom)."""
        P = [tuple(2 * x - y for x, y in zip(pts[0], pts[1]))] + pts + [tuple(2 * x - y for x, y in zip(pts[-1], pts[-2]))]; out = []
        for i in range(1, len(P) - 2):
            p0, p1, p2, p3 = P[i - 1:i + 3]
            for s in range(12): t = s / 12; out.append(tuple(.5 * (2 * p1[k] + (p2[k] - p0[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)))
        return out + [pts[-1]]
    for f, col, end in ((lambda r: r[1], BLUE, a), (lambda r: r[2], RED, 0), (lambda r: r[1] + r[2], GREEN, a)):
        P = [(r[0], f(r)) for r in ACE]; q._path(smooth(P), col, 2.6, None); q._path([P[-1], (1, end)], col, 1.6, "2 4")
        for z in P: q.dot(z, color=col)
    for x, u, v in ACE[1:]: assert u < a * x and v < c * (1 - x) and u + v < c + (a - c) * x
    q.text((.36, 562.1), "total", at="s", color=GREEN, bold=True, gap=10); q.text((.721, 521.1), "acetone", at="se", color=BLUE, bold=True, gap=8); q.text((.7, 130), "chloroform", at="s", color=RED, bold=True, gap=16); q.text((.5, 700), "ideal", at="n", size=14, color="#607d8b", gap=4); return q.svg()


# ------------------------------------------------------------------ test figures
@fig
def t_px():
    a, b = 30, 60; q = frame("t_px", (0, 1), (0, 70), 400, 3.6, "mole fraction of Y in the liquid", "vapour pressure / kPa", (0, .2, .4, .6, .8, 1), range(0, 71, 10)); q.seg((1, 0), (1, 70), w=1.6)
    for y in range(10, 71, 10): q.seg((0, y), (1, y), color="#e6ecef", w=1)
    for x in (.2, .4, .6, .8): q.seg((x, 0), (x, 70), color="#e6ecef", w=1)
    q.curve(lambda x: a * (1 - x), 0, 1, color=RED, dash=DASH, w=2.2); q.curve(lambda x: b * x, 0, 1, color=BLUE, dash=DASH, w=2.2); q.curve(lambda x: a + (b - a) * x, 0, 1, color=GREEN, w=3); q.text((.1, 27), "X", at="ne", color=RED, gap=2); q.text((.9, 54), "Y", at="se", color=BLUE, gap=3); q.text((.5, 45), "total", at="nw", color=GREEN, gap=3); return q.svg()
@fig
def t_dev():
    f, g = margules(-1.3, .8, .9); t = lambda x: f(x) + g(x); L = [(i / 200, t(i / 200)) for i in range(201)]; m = min(L, key=lambda r: r[1]); assert .3 < m[0] < .6
    q = Plot("t_dev", (0, 1), (.4, 1.02), unit=360, yunit=360); q.seg((0, .4), (1, .4), w=1.6); q.seg((0, .4), (0, 1.02), w=1.6); q.seg((1, .4), (1, 1.02), w=1.6); q.curve(t, 0, 1, color=GREEN, w=3); q.seg((0, .8), (1, .9), color=HELP, w=1.6, dash=DASH); q.dot(m, "Z", at="s"); q.text((0, 1.02), "total vapour pressure", at="n", size=14); q.text((.5, .4), "mole fraction of Q", at="s", size=14, gap=8)
    q.text((0, .4), "pure P", at="s", size=13); q.text((1, .4), "pure Q", at="s", size=13); q.text((.5, .85), "Raoult's law", at="n", size=14, color="#607d8b", gap=6); return q.svg()
@fig
def t_osm():
    p = Pic("t_osm", 480, 165); x = (20, 166, 312)
    for x0, f, n, a, b in zip(x, (FILL_GREEN, FILL_BLUE, FILL_ORANGE), "PQR", ("0.10 M", "0.10 M", "0.10 M"), ("NaCl", "urea", ce("Na2SO4"))): p.rect(x0, 20, 146, 95, fill=f, color="none", lw=0); p.seg((x0, 115), (x0 + 146, 115), color=BLUE, w=1.6); p.text((x0 + 73, 90), n, bold=True, size=17); p.text((x0 + 73, 64), a, size=14); p.text((x0 + 73, 42), b, size=14)
    p.seg((20, 150), (20, 20)); p.seg((20, 20), (458, 20)); p.seg((458, 20), (458, 150))
    for m in (166, 312): p.seg((m, 145), (m, 20), color=PURPLE, w=4, dash="6 3"); p.text((m, 145), "membrane", at="n", size=13, color=PURPLE, gap=2)
    return p.svg()
@fig
def t_vp():
    w = lambda T: antoine("water")(T - 273.15) / 750.06; q = Plot("t_vp", (355, 385), (.4, 1.3), unit=14, yunit=270); q.seg((355, .4), (385, .4), w=1.6); q.seg((355, .4), (355, 1.3), w=1.6); q.text((355, 1.3), "vapour pressure", at="n", size=14); q.text((370, .4), "temperature", at="s", size=14); q.seg((355, 1.013), (385, 1.013), color=HELP, w=1.5, dash=DASH); q.text((355, 1.013), "1 atm", at="w", size=14)
    for k, (n, c) in enumerate((("P", BLUE), ("Q", GREEN), ("R", RED))): f = lambda T, k=k: (1, .9, .8)[k] * w(T); e = root(lambda T: f(T) - 1.24, 360, 395); q.curve(f, 355, min(e, 385), color=c); q.text((min(e, 385), f(min(e, 385))), n, at="n", color=c, bold=True, gap=3)
    return q.svg()
@fig
def t_beakers(): return boxed("t_beakers", 60, 60, ("P: urea", "0.020 mol"), ("Q: acid HX", "0.020 mol"), arrow=False).svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
