"""Figures for class 11 chemistry Ch 5, Thermodynamics. Gas curves come from pV = nRT and pV^gamma = constant, work is shown as the
shaded area and compared with the formula, every enthalpy level diagram is drawn to scale from the data in the chapter, and the
Gibbs energy curve of N2O4 = 2NO2 is computed (its minimum is asserted to sit at Q = K)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce

OUT = out_dir("assets/img/class11/chemistry/5")
R = 8.314; RED, BLUE, GREEN = ASK, GIVEN, ANS
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
def area(f, a, b, n=4000): d = (b - a) / n; return sum(f(a + (i + .5) * d) for i in range(n)) * d


# ------------------------------------------------------------------ system, heat and work
@fig
def systems():
    p = Pic("systems", 690, 235)
    for k, (cap, sub) in enumerate((("Open", "matter and energy cross"), ("Closed", "only energy crosses"), ("Isolated", "nothing crosses"))):
        x = 20 + 230 * k; p.rect(x + 45, 50, 100, 80, fill="#bbdefb", color="none", lw=0)
        if k == 2: p.rect(x + 33, 38, 124, 132, fill="none", color="#8d6e63", lw=9, rx=10); p.text((x + 95, 178), "insulating walls", at="n", size=13)
        if k == 0: p.poly([(x + 45, 165), (x + 45, 50), (x + 145, 50), (x + 145, 165)], close=False, lw=2.6); p.arrow((x + 80, 120), (x + 80, 190), color=BLUE); p.text((x + 80, 190), "vapour", at="n", size=13, color=BLUE)
        else: p.rect(x + 45, 50, 100, 112, lw=2.6)
        if k < 2: p.arrow((x + 132, 90), (x + 190, 90), color=RED); p.text((x + 168, 92), "heat", at="n", size=13, color=RED)
        p.text((x + 95, 20), cap, bold=True); p.text((x + 95, 2), sub, size=13)
    return p.svg()


@fig
def joule():
    p = Pic("joule", 600, 240)
    for x, cap in ((20, "paddles turned: 1 kJ"), (330, "electric heater: 1 kJ")):
        p.rect(x + 30, 40, 190, 130, fill="#bbdefb", color="#8d6e63", lw=8, rx=8)
        if x == 20:
            p.seg((x + 125, 92), (x + 125, 205), w=3); [p.rect(x + 85, y, 80, 12, fill="#90a4ae", lw=1.2) for y in (92, 128)]
            p.text((x + 125, 205), "weight falls, shaft turns", at="n", size=13)
        else:
            pts = [(x + 100, 205), (x + 100, 110)] + [(x + 100 + 6 * i, 110 + (14 if i % 2 else -14)) for i in range(1, 9)] + [(x + 154, 110), (x + 154, 205)]; p.poly(pts, color=RED, lw=2.2, close=False); p.text((x + 127, 205), "current", at="n", size=13)
        p.text((x + 125, 48), "same water, same rise in $T$", size=13, at="n", gap=2); p.text((x + 125, 15), cap, bold=True)
    return p.svg()


@fig
def signs():
    p = Pic("signs", 560, 200); p.rect(200, 55, 160, 90, fill="#e3f2fd", rx=10); p.text((280, 108), "system", bold=True); p.text((280, 84), "$ΔU = q + w$", size=15)
    for y, s, col in ((122, "heat in: $q$ > 0", RED), (78, "work done on it: $w$ > 0", BLUE)): p.arrow((150, y), (198, y), color=col, w=2.8); p.text((146, y), s, at="w", size=14, color=col)
    for y, s, col in ((122, "heat out: $q$ < 0", RED), (78, "work done by it: $w$ < 0", BLUE)): p.arrow((362, y), (410, y), color=col, w=2.8); p.text((414, y), s, at="e", size=14, color=col)
    p.text((280, 20), "Everything that comes in counts as +", size=14); return p.svg()


@fig
def piston():
    p = Pic("piston", 420, 250)
    p.poly([(60, 220), (60, 40), (200, 40), (200, 220)], close=False, lw=3); p.rect(62, 42, 136, 80, fill="#bbdefb", color="none", lw=0); p.rect(62, 122, 136, 14, fill="#78909c"); p.rect(62, 180, 136, 14, fill="none", color="#78909c", lw=1.4, dash="5 4")
    p.arrow((130, 250), (130, 200), color=RED, w=2.8); p.text((140, 243), "external pressure $p_{ex}$", at="e", color=RED, size=14); p.text((130, 82), "gas, pressure $p$", size=14)
    p.seg((215, 180), (240, 180), color=HELP, w=1); p.seg((215, 122), (240, 122), color=HELP, w=1); p.arrow((228, 180), (228, 122), both=True, w=1.5); p.text((232, 151), "distance $l$", at="e", size=14); p.text((130, 18), "piston of area $A$", size=14)
    return p.svg()


def pv(name, title, n=1, lim=11, unit=26, yu=20):
    """p-V axes in units where p1 V1 = 20: from (2, 10) to (10, 2)."""
    q = Plot(name, (-.4, lim + .6), (-.5, 11.2), unit=unit, yunit=yu, size=14); q.axes(x="$V$", y="$p$", origin=None); return q


@fig
def work_steps():
    """Expansion from (2, 10) to (10, 2) at constant T against one, three and endlessly many outside pressures."""
    f = lambda v: 20 / v; ps = []; W = []
    for nm, stops in (("1", (10,)), ("3", (10 / 3, 20 / 3, 10)), ("rev", None)):
        q = pv("work_" + nm, "")
        if stops:
            a, w = 2, 0
            for b in stops: q.region([(a, 0), (b, 0), (b, f(b)), (a, f(b))], fill=FILL_ORANGE, opacity=.9); q.seg((a, f(b)), (b, f(b)), color=RED, w=2.4); q.seg((a, f(b)), (a, f(a)), color=RED, w=1.4, dash="4 3"); w += f(b) * (b - a); a = b
            W.append(w)
        else: q.between(f, lambda v: 0, 2, 10, fill=FILL_ORANGE, opacity=.9); W.append(area(f, 2, 10))
        q.curve(f, 2, 10); q.dot((2, 10), "1", at="ne", on=lambda v, p: p * v - 20); q.dot((10, 2), "2", at="ne", on=lambda v, p: p * v - 20); ps.append(q)
    assert abs(W[2] - 20 * math.log(5)) < 1e-3 and W[0] < W[1] < W[2] and W[0] == 16
    return panels(ps, cols=3, captions=["one step: least work", "three steps: more", "reversible: most work"])


@fig
def compress():
    """The same two states, squeezed back: one step costs p2 (V1 - V2), reversible costs the area under the curve."""
    f = lambda v: 20 / v; ps = []
    for nm in ("c1", "c2"):
        q = pv(nm, "")
        if nm == "c1": q.region([(2, 0), (10, 0), (10, 10), (2, 10)], fill=FILL_BLUE, opacity=.8); q.seg((2, 10), (10, 10), color=RED, w=2.4); q.seg((10, 2), (10, 10), color=RED, w=1.4, dash="4 3")
        else: q.between(f, lambda v: 0, 2, 10, fill=FILL_BLUE, opacity=.8)
        q.curve(f, 2, 10); q.dot((2, 10), "end", at="w" if nm == "x" else "n"); q.dot((10, 2), "start", at="se" if nm == "x" else "e"); ps.append(q)
    assert 10 * 8 > area(f, 2, 10); return panels(ps, cols=2, captions=["one step: most work needed", "reversible: least work needed"])


@fig
def strip():
    f = lambda v: 20 / v; q = Plot("strip", (-.5, 11.5), (-.6, 11.2), unit=34, yunit=24); q.axes(x="$V$", y="$p$", origin=None); n = 16; dv = 8 / n
    for i in range(n): a = 2 + i * dv; q.region([(a, 0), (a + dv, 0), (a + dv, f(a + dv / 2)), (a, f(a + dv / 2))], fill=FILL_ORANGE if i != 6 else "#fb8c00", opacity=.9); q.seg((a, 0), (a, f(a + dv / 2)), color="#ffffff", w=1)
    assert abs(sum(f(2 + (i + .5) * dv) * dv for i in range(n)) - 20 * math.log(5)) < .15
    q.curve(f, 2, 10); q.arrow((6.6, 7), (5.35, f(5.25) * .72), w=1.4, color=HELP); q.text((7, 8), "one strip: width d$V$, height $p$", at="n", size=14); q.text((7, 8), "area $p$ d$V$", at="s", size=14, gap=3); return q.svg()


@fig
def iso_adia():
    """From the same start (2, 10): isotherm pV = 20 and monatomic adiabat p V^(5/3) = const."""
    g = 5 / 3; i = lambda v: 20 / v; a = lambda v: 10 * (2 / v) ** g; q = Plot("iso_adia", (-.5, 11.5), (-.6, 11.2), unit=36, yunit=26); q.axes(x="$V$", y="$p$", origin=None)
    q.between(i, a, 2, 10, fill="#e1bee7", opacity=.6); q.curve(i, 2, 10.4); q.curve(a, 2, 10.4, color=RED); q.dot((2, 10), "start", at="ne"); assert all(a(v) < i(v) for v in (2.1, 5, 10)); assert abs(a(10) * 10 / 20 - 5 ** (1 - g)) < 1e-12
    q.text((6.2, i(6.2)), "isothermal: $T$ stays the same", at="ne", size=14, color=BLUE, gap=10); q.text((4.2, a(4.2) - .9), "adiabatic: gas cools", at="s", size=14, color=RED, gap=14); return q.svg()


# ------------------------------------------------------------------ calorimetry and heating
@fig
def bomb():
    p = Pic("bomb", 560, 300); p.rect(60, 30, 280, 210, fill="#eceff1", color="#8d6e63", lw=9, rx=8); p.rect(66, 36, 268, 170, fill="#bbdefb", color="none", lw=0)
    p.rect(140, 62, 120, 110, fill="#ffffff", color="#455a64", lw=7, rx=12); p.rect(178, 84, 44, 10, fill="#90a4ae"); p.circle((200, 100), 7, fill="#424242"); p.seg((180, 94), (180, 262), w=1.6); p.seg((220, 94), (220, 262), w=1.6); p.seg((300, 90), (300, 275), color=RED, w=5); p.circle((300, 88), 6, fill=RED, color=RED)
    p.seg((95, 75), (95, 262), w=3); p.rect(80, 70, 30, 9, fill="#90a4ae")
    for (a, b), s in (((300, 270), "thermometer"), ((340, 190), "water"), ((262, 140), "sealed steel bomb, full of oxygen"), ((212, 100), "weighed sample")):
        y = {"thermometer": 270, "water": 195, "sealed steel bomb, full of oxygen": 140, "weighed sample": 100}[s]; p.seg((330 if s == "water" else a, b if s != "water" else y), (372, y), color=HELP, w=1.1); p.text((374, y), s, at="e", size=13)
    p.text((200, 264), "ignition wires", at="n", size=13); p.text((95, 264), "stirrer", at="n", size=13); p.text((374, 45), "insulated jacket", at="e", size=13); p.seg((344, 45), (372, 45), color=HELP, w=1.1); return p.svg()


@fig
def cup():
    p = Pic("cup", 470, 250); p.poly([(70, 200), (85, 30), (215, 30), (230, 200)], fill="#fafafa", color="#8d6e63", lw=7, close=False); p.poly([(81, 130), (89, 34), (211, 34), (219, 130)], fill="#bbdefb", color="none", lw=0); p.rect(58, 200, 184, 12, fill="#d7ccc8")
    p.seg((120, 70), (120, 235), color=RED, w=5); p.circle((120, 68), 6, fill=RED, color=RED); p.seg((180, 60), (180, 235), w=3); p.rect(163, 55, 34, 8, fill="#90a4ae")
    for (a, b), y, s in (((242, 206), 206, "loose lid: pressure stays atmospheric"), ((225, 150), 150, "foam cup: lets little heat out"), ((200, 90), 90, "reacting solution")): p.seg((a, b), (256, y), color=HELP, w=1.1); p.text((258, y), s, at="e", size=13)
    p.text((112, 236), "thermometer", at="n", size=13); p.text((192, 236), "stirrer", at="n", size=13); return p.svg()


@fig
def heating():
    """1 mol of water from -20 C to steam at 100 C; heat in kJ. Cp 36.8 (ice), 75.3 (water) J/K/mol; 6.01 and 40.79 kJ/mol."""
    q = [0]; T = [-20]; [(q.append(q[-1] + d), T.append(t)) for d, t in ((.0368 * 20, 0), (6.01, 0), (.0753 * 100, 100), (40.79, 100))]; assert abs(q[-1] - 55.07) < .01
    p = Plot("heating", (-2, 62), (-32, 128), unit=8.6, yunit=1.75); p.axes(x="", y="", origin=None, ticks=[10, 20, 30, 40, 50], yticks=[-20, 50, 100]); p.text((0, 128), "temperature (°C)", at="n", size=14); p.text((50, -32), "heat added (kJ)", at="s", size=14)
    for i, col in enumerate((BLUE, RED, BLUE, RED)): p.seg((q[i], T[i]), (q[i + 1], T[i + 1]), color=col, w=3.2)
    p.text((8, 0), "melting: 6.01 kJ", at="ne", size=14, color=RED); p.text((34, 100), "boiling: 40.79 kJ", at="n", size=14, color=RED); p.text((11.5, 55), "water warming: 7.53 kJ", at="e", size=14, color=BLUE); return p.svg()


# ------------------------------------------------------------------ enthalpy level diagrams, all to scale
def levels(name, rows, arrows, h=260, w=560, x0=40, x1=480, pad=0):
    """rows: (enthalpy, label, x position of the label); arrows: (x, from, to, text, colour, side)."""
    lo, hi = min(r[0] for r in rows), max(r[0] for r in rows); p = Pic(name, w, h + 40); Y = lambda v: 20 + (v - lo) / (hi - lo) * h
    for v, s, a, b in rows: p.seg((a, Y(v)), (b, Y(v)), w=2.6); p.text(((a + b) / 2, Y(v)), s, at="n", size=14, gap=4)
    for x, v1, v2, s, col, at in arrows: p.arrow((x, Y(v1)), (x, Y(v2)), color=col, w=2.4); p.text((x, (Y(v1) + Y(v2)) / 2), s, at=at, size=14, color=col)
    return p


@fig
def hess():
    assert abs(-393.5 + 283.0 + 110.5) < 1e-9
    return levels("hess", [(0, "C(graphite) + O$_2$(g)", 30, 420), (-110.5, "CO(g) + $\\frac{1}{2}$O$_2$(g)", 210, 420), (-393.5, "CO$_2$(g)", 30, 420)],
                  [(80, 0, -393.5, "−393.5 kJ (measured)", BLUE, "e"), (390, 0, -110.5, "−110.5 kJ (found)", RED, "e"), (390, -110.5, -393.5, "−283.0 kJ (measured)", BLUE, "e")], h=270).svg()


@fig
def formation():
    """CH4 + 2O2 -> CO2 + 2H2O(l) through the elements, data of the table."""
    r, pr = -74.81, -393.51 + 2 * -285.83; assert abs(pr - r + 890.36) < .01
    return levels("formation", [(0, "elements: C(graphite) + 2H$_2$(g) + 2O$_2$(g)", 30, 500), (r, "CH$_4$(g) + 2O$_2$(g)", 30, 270), (pr, "CO$_2$(g) + 2H$_2$O(l)", 30, 500)],
                  [(470, 0, pr, "−965.2 kJ", BLUE, "w"), (60, r, pr, "Δ$_r$$H$ = −890.4 kJ", RED, "e"), (250, 0, r, "−74.8 kJ", BLUE, "e")], h=300).svg()


@fig
def born_haber():
    s = [0, 108.4, 108.4 + 121, 108.4 + 121 + 496]; t = s[3] - 348.6; assert abs(t + 411.2 - 788) < .05
    p = levels("born_haber", [(-411.2, "NaCl(s)", 30, 560), (0, "Na(s) + $\\frac{1}{2}$Cl$_2$(g)", 30, 230), (s[1], "Na(g) + $\\frac{1}{2}$Cl$_2$(g)", 30, 230), (s[2], "Na(g) + Cl(g)", 30, 230), (s[3], "Na$^+$(g) + e$^-$ + Cl(g)", 30, 560), (t, "Na$^+$(g) + Cl$^-$(g)", 330, 560)],
        [(215, 0, -411.2, "formation −411.2", BLUE, "e"), (245, 0, s[1], "sublimation +108.4", RED, "e"), (245, s[1], s[2], "half of Cl–Cl +121", RED, "e"), (215, s[2], s[3], "ionisation +496", RED, "e"), (520, s[3], t, "electron gain −348.6", BLUE, "w"), (520, -411.2, t, "lattice enthalpy = +788", GREEN, "w")], h=470, w=600)
    return p.svg()


@fig
def dissolving():
    return levels("dissolving", [(0, "NaCl(s) + water", 30, 200), (788, "Na$^+$(g) + Cl$^-$(g) + water", 30, 440), (3.9, "Na$^+$(aq) + Cl$^-$(aq)", 270, 440)],
                  [(40, 0, 788, "lattice +788 kJ", RED, "e"), (434, 788, 3.9, "hydration −784 kJ", BLUE, "w")], h=220).svg()


@fig
def exo_endo():
    ps = []
    for nm, a, b, la, lb, txt, col in (("exo", 92.3, 0, "$\\frac{1}{2}$H$_2$ + $\\frac{1}{2}$Cl$_2$", "HCl", "Δ$H$ = −92.3 kJ", BLUE), ("endo", 0, 92.3 * .5, "reactants", "products", "Δ$H$ > 0", RED)):
        p = Pic(nm, 300, 190); p.arrow((25, 10), (25, 180)); p.text((25, 180), "$H$", at="n"); Y = lambda v: 30 + v * 1.15; p.seg((45, Y(a)), (140, Y(a)), w=2.8); p.seg((185, Y(b)), (285, Y(b)), w=2.8); p.text((92, Y(a)), la, at="n", size=14, gap=4); p.text((235, Y(b)), lb, at="n", size=14, gap=4)
        p.seg((140, Y(a)), (165, Y(a)), color=HELP, dash="4 4", w=1.2); p.seg((160, Y(b)), (185, Y(b)), color=HELP, dash="4 4", w=1.2); p.arrow((162, Y(a)), (162, Y(b)), color=col, w=2.6); p.text((166, Y(max(a, b)) - 12) if nm == "exo" else (166, Y(0)), txt, at="e", size=14, color=col); ps.append(p)
    return panels(ps, cols=2, captions=["exothermic: heat given out", "endothermic: heat taken in"])


# ------------------------------------------------------------------ entropy and Gibbs energy
@fig
def mixing():
    p = Pic("mixing", 640, 180); rng = random.Random(7)
    def spots(x0, x1, n, used):
        while n:
            c = (rng.uniform(x0 + 12, x1 - 12), rng.uniform(42, 148))
            if all(dist(c, u) > 17 for u in used): used.append(c); n -= 1; yield c
    u = []; p.rect(20, 30, 260, 130, fill="#fafafa"); p.seg((150, 30), (150, 160), w=4); [p.circle(c, 6, fill="#37474f") for c in spots(20, 150, 14, u)]; [p.circle(c, 6, fill="#ffffff") for c in spots(150, 280, 14, u)]
    u = []; p.rect(360, 30, 260, 130, fill="#fafafa"); [p.circle(c, 6, fill="#37474f" if i % 2 else "#ffffff") for i, c in enumerate(spots(360, 620, 28, u))]
    p.arrow((292, 95), (348, 95), w=2.6); p.text((320, 100), "wall out", at="n", size=13); p.text((85, 8), "gas A", size=14); p.text((215, 8), "gas B", size=14); p.text((490, 8), "mixed: more ways to arrange them", size=14); return p.svg()


@fig
def entropy_T():
    """Water at 1 bar. S(l, 298) = 69.91; Cp 75.3; jumps 6010/273.15 and 40790/373.15. Below 0 C a smooth rise from 0."""
    s0 = 69.91 - 75.3 * math.log(298.15 / 273.15); f, v = 6010 / 273.15, 40790 / 373.15; assert abs(f - 22) < .05 and abs(v - 109.3) < .05
    p = Plot("entropy_T", (-22, 480), (-14, 220), unit=1, yunit=1.35); p.axes(x="", y="", origin=None, ticks=[100, 200, 273, 373], yticks=[50, 100, 150, 200]); p.text((0, 220), "$S$ (J K$^{-1}$ mol$^{-1}$)", at="n", size=14); p.text((455, -8), "$T$ (K)", at="s", size=14)
    top = s0 + 75.3 * math.log(373.15 / 273.15); p.curve(lambda T: (s0 - f) * T / 273.15, 0, 273.15); p.seg((273.15, s0 - f), (273.15, s0), color=RED, w=3); p.curve(lambda T: s0 + 75.3 * math.log(T / 273.15), 273.15, 373.15); p.seg((373.15, top), (373.15, top + v), color=RED, w=3); p.curve(lambda T: top + v + 36 * math.log(T / 373.15), 373.15, 465)
    p.text((150, 24), "ice", at="nw", size=14); p.text((325, 78), "water", at="nw", size=14); p.text((420, top + v), "steam", at="n", size=14, gap=12); p.text((266, 53), "melting: +22", at="w", size=14, color=RED); p.text((366, 140), "boiling: +109", at="w", size=14, color=RED); return p.svg()


@fig
def gibbs_T():
    """G = H - T S for the four sign cases, H = +-60 kJ/mol and S = +-0.15 kJ/K/mol."""
    p = Plot("gibbs_T", (-40, 900), (-215, 215), unit=.55, yunit=.8); p.axes(x="", y="", origin=None); p.text((860, -4), "$T$", at="s"); p.text((0, 215), "Δ$G$", at="n"); L = 720
    for H, S, col, s in ((60, -.15, RED, "Δ$H$ +, Δ$S$ −: never"), (60, .15, BLUE, "Δ$H$ +, Δ$S$ +: when hot"), (-60, -.15, GREEN, "Δ$H$ −, Δ$S$ −: when cold"), (-60, .15, PURPLE, "Δ$H$ −, Δ$S$ +: always")):
        p.seg((0, H), (L, H - L * S), color=col, w=2.8); p.text((L, H - L * S), s, at="e", size=14, color=col)
    p.dot((400, 0)); p.text((400, 0), "$T$ = $\\frac{ΔH}{ΔS}$", at="s", size=14, gap=40); p.text((60, 190), "above the axis: not spontaneous", at="e", size=13, color=HELP); p.text((60, -190), "below the axis: spontaneous", at="e", size=13, color=HELP); return p.svg()


@fig
def g_extent():
    """1 mol N2O4 -> 2 NO2 at 298 K and 1 bar total: G(x) in kJ from the table values 97.89 and 51.31."""
    RT = R * 298.15 / 1000; xl = lambda n, y: n * math.log(y) if n > 0 else 0
    def G(x): n1, n2 = 1 - x, 2 * x; N = 1 + x; return n1 * 97.89 + n2 * 51.31 + RT * (xl(n1, n1 / N) + xl(n2, n2 / N))
    K = math.exp(-(2 * 51.31 - 97.89) / RT); xe = math.sqrt(K / (4 + K)); m = min((G(i / 2000), i / 2000) for i in range(2001)); assert abs(m[1] - xe) < .001 and abs(4 * xe ** 2 / (1 - xe ** 2) - K) < 1e-9
    p = Plot("g_extent", (-.08, 1.12), (96, 103.4), unit=380, yunit=34); f = lambda x: G(x); p.seg((0, 96.4), (1.08, 96.4)); p.arrow((0, 96.4), (0, 103.3)); p.text((0, 103.3), "$G$ (kJ)", at="n", size=14)
    for t in (97, 99, 101, 103): p.seg((-.008, t), (.008, t)); p.text((-.01, t), str(t), at="w", size=13)
    p.curve(f, 0, 1, n=500); p.dot((0, G(0))); p.dot((1, G(1))); p.text((0.02, 96.4), "all N$_2$O$_4$", at="s", size=14); p.text((1, 96.4), "all NO$_2$", at="s", size=14); p.dot((xe, G(xe)), color=RED, r=5); p.seg((xe, 96.4), (xe, G(xe)), color=RED, dash=DASH, w=1.3); p.text((xe, 96.4), "equilibrium", at="s", size=14, color=RED)
    p.text((.62, G(.62)), "Δ$_r$$G$ > 0: goes back", at="nw", size=14, gap=12); p.text((xe, G(xe)), "Δ$_r$$G$ = 0", at="n", size=14, color=RED, gap=10); return p.svg()


@fig
def cycle():
    p = Plot("cycle", (-.6, 8), (-.5, 5.4), unit=46, yunit=42); p.axes(x="$V$ (L)", y="", origin=None, ticks=[2, 6], yticks=[1, 4]); p.text((0, 5.4), "$p$ (bar)", at="n", size=14); pts = [(2, 4), (6, 4), (6, 1), (2, 1)]; p.region(pts, fill=FILL_ORANGE)
    for a, b in zip(pts, pts[1:] + pts[:1]): m = ((a[0] + b[0]) / 2 + (b[0] - a[0]) * .05, (a[1] + b[1]) / 2 + (b[1] - a[1]) * .05); p.seg(a, b, color=BLUE, w=2.6); p.arrow(((a[0] * 3 + b[0]) / 4, (a[1] * 3 + b[1]) / 4), m, color=BLUE, w=2.6)
    for q, s, at in zip(pts, "ABCD", ("nw", "ne", "se", "sw")): p.dot(q, s, at=at)
    p.text((4, 2.5), "area = 12 L bar", size=14); return p.svg()


# ------------------------------------------------------------------ test figures
@fig
def t_paths():
    """A (1 L, 8 bar) to B (4 L, 2 bar): isotherm X; Y = constant p then constant V; Z = constant V then constant p."""
    p = Plot("t_paths", (-.4, 5.2), (-.8, 9.4), unit=66, yunit=27); p.axes(x="", y="", origin=None, ticks=[1, 2, 3, 4], yticks=[2, 4, 6, 8]); p.text((0, 9.4), "$p$ (bar)", at="n", size=14); p.text((5, -.1), "$V$ (L)", at="s", size=14)
    p.curve(lambda v: 8 / v, 1, 4); p.seg((1, 8), (4, 8), color=RED, w=2.4); p.seg((4, 8), (4, 2), color=RED, w=2.4); p.seg((1, 8), (1, 2), color=GREEN, w=2.4); p.seg((1, 2), (4, 2), color=GREEN, w=2.4)
    p.dot((1, 8), "A", at="nw"); p.dot((4, 2), "B", at="se", on=lambda v, q: v * q - 8); p.text((2, 4), "X", at="ne", bold=True, color=BLUE); p.text((2.5, 8), "Y", at="n", bold=True, color=RED); p.text((2.5, 2), "Z", at="s", bold=True, color=GREEN); return p.svg()


@fig
def t_gibbs():
    """P: G = 60 - 0.15 T, zero at 400 K. Q: G = -40 + 0.05 T, zero at 800 K."""
    p = Plot("t_gibbs", (-60, 1080), (-85, 92), unit=.42, yunit=1.6); p.axes(x="", y="", origin=None, ticks=[200, 400, 600, 800, 1000], yticks=[-80, -40, 40, 80]); p.text((0, 92), "Δ$G$ (kJ mol$^{-1}$)", at="n", size=14); p.text((1075, -14), "$T$ (K)", at="s", size=14)
    p.seg((0, 60), (930, 60 - .15 * 930), color=BLUE, w=2.8); p.seg((0, -40), (1040, -40 + .05 * 1040), color=RED, w=2.8); p.text((930, -79.5), "P", at="e", bold=True, color=BLUE); p.text((1040, 12), "Q", at="n", bold=True, color=RED); return p.svg()


@fig
def t_cycle():
    """Triangle A(1, 2) -> B(5, 2) -> C(1, 6) -> A, in L and bar: anticlockwise, so work is done on the gas."""
    p = Plot("t_cycle", (-.5, 6.2), (-.7, 7), unit=52, yunit=36); p.axes(x="", y="", origin=None, ticks=[1, 2, 3, 4, 5], yticks=[2, 4, 6]); p.text((0, 7), "$p$ (bar)", at="n", size=14); p.text((6, -.1), "$V$ (L)", at="s", size=14); pts = [(1, 2), (5, 2), (1, 6)]
    for a, b in zip(pts, pts[1:] + pts[:1]): p.seg(a, b, color=BLUE, w=2.6); p.arrow(a, ((a[0] * 2 + b[0] * 3) / 5, (a[1] * 2 + b[1] * 3) / 5), color=BLUE, w=2.6)
    for q, s, at in zip(pts, "ABC", ("sw", "e", "n")): p.dot(q, s, at=at)
    return p.svg()


@fig
def t_levels():
    """Formation levels: C3H6 + H2 at +20.4, C3H8 at -103.8, elements at 0."""
    return levels("t_levels", [(0, "3C(graphite) + 4H$_2$(g)", 30, 240), (20.4, "C$_3$H$_6$(g) + H$_2$(g)", 260, 440), (-103.8, "C$_3$H$_8$(g)", 30, 440)], [(60, 0, -103.8, "−103.8 kJ", BLUE, "e"), (410, 20.4, -103.8, "?", RED, "w")], h=230).svg()


@fig
def t_loop():
    """A (V0, 2p0) -> B (2V0, 2p0) -> C (2V0, p0) -> A along an isotherm (pV = 2 at A and at C)."""
    p = Plot("t_loop", (-.12, 2.6), (-.12, 2.5), unit=130, yunit=90); p.axes(x="$V$", y="$p$", origin=None, ticks={1: "$V_0$", 2: "$2V_0$"}, yticks={1: "$p_0$", 2: "$2p_0$"}); A, B, C = (1, 2), (2, 2), (2, 1); assert A[0] * A[1] == C[0] * C[1]
    p.seg(A, B, color=BLUE, w=2.6); p.arrow(A, (1.6, 2), color=BLUE, w=2.6); p.seg(B, C, color=BLUE, w=2.6); p.arrow(B, (2, 1.4), color=BLUE, w=2.6); p.curve(lambda v: 2 / v, 1, 2); p.arrow((1.45, 2 / 1.45), (1.36, 2 / 1.36), color=BLUE, w=2.6)
    for q, s, at in ((A, "A", "nw"), (B, "B", "ne"), (C, "C", "se")): p.dot(q, s, at=at)
    return p.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
    print(len(FIGS), "figures ->", OUT)
