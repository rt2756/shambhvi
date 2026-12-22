"""Figures for class 11 physics Ch 11, Thermodynamics. Every isotherm and adiabat is computed from PV = constant or PV^gamma = constant
through the marked points; slopes, areas and meeting points that the notes name are asserted against the drawn curves."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/11")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
GAS, HOT, COLD, WALL, STEEL = "#bbdefb", "#ffab91", "#90caf9", "#d7ccc8", "#cfd8dc"
def rect(f, x, y, w, h, fill=GAS): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def fillr(f, x, y, w, h, color): f.fill([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], color)
def T16(f, p, s, **kw): f.tex(p, s, size=16, **kw)
def chev(f, g, fn, x, back=False, color=BLUE, size=11):
    """Arrow head on the curve y = fn(x) at x, pointing along the drawn curve (towards larger x unless back)."""
    d = (g.xr[1] - g.xr[0]) * 1e-4; a = dirto(g.at(x - d, fn(x - d)), g.at(x + d, fn(x + d))) + (180 if back else 0); p = g.at(x, fn(x))
    for s in (1, -1): f.seg(along(p, a + 180 + 28 * s, size), p, color=color, w=2.4)
def go(f, g, a, b, color=BLUE, w=2.8, at=.55):
    """Straight step from data point a to b with an arrow head."""
    p, q = g.at(*a), g.at(*b); f.seg(p, q, color=color, w=w); m = add(p, mul(add(q, mul(p, -1)), at)); d = dirto(p, q)
    for s in (1, -1): f.seg(along(m, d + 180 + 28 * s, 11), m, color=color, w=2.4)
def lab(f, g, x, y, s, dx=0, dy=0, **kw): f.tex(add(g.at(x, y), (dx, dy)), s, **kw)
def name(f, g, pts, off):
    for k, (x, y) in pts.items(): f.dot(g.at(x, y)); f.tex(add(g.at(x, y), off[k]), k, size=16, bold=True)
def vflow(f, p, q, s, color, side=16, w=5):
    f.arrow(p, q, color=color, w=w, head=15); m = mul(add(p, q), .5); f.tex(add(m, (side, 0)), s, color=color, anchor="start" if side > 0 else "end")
def iso(c): return lambda v: c / v
def adi(v0, p0, gam): return lambda v: p0 * (v0 / v) ** gam
def cylinder(f, x, y, w, h, gas, thick=0, wall=WALL):
    """Upright cylinder; gas height `gas`, piston on top of it. Returns the y of the piston's top."""
    if thick: f.poly([P(x - thick, y - thick), P(x + w + thick, y - thick), P(x + w + thick, y + h), P(x + w, y + h), P(x + w, y), P(x, y), P(x, y + h), P(x - thick, y + h)], fill=wall)
    fillr(f, x, y, w, gas, GAS)
    if not thick: f.path([P(x, y + h), P(x, y), P(x + w, y), P(x + w, y + h)], color=INK, w=3)
    rect(f, x + 1, y + gas, w - 2, 12, STEEL); return y + gas + 12


# ---------------------------------------------------------------- 11.1 to 11.4
@fig
def walls(f):
    for x, t, s in ((0, 16, "(a) adiabatic wall"), (330, 4, "(b) diathermic wall, in the end")):
        w = (240 - t) / 2; rect(f, x - 12, -12, 264, 124, WALL); fillr(f, x, 0, w, 100, "#ffccbc" if t > 9 else "#e1bee7"); fillr(f, x + w + t, 0, w, 100, GAS if t > 9 else "#e1bee7")
        if t < 9: fillr(f, x + w, 0, t, 100, "#bf6b3a")
        T16(f, P(x + 14, 84), "A", anchor="start", bold=True); T16(f, P(x + 226, 84), "B", anchor="end", bold=True)
        T16(f, P(x + w / 2, 42), "*P*_A, *V*_A" if t > 9 else "*T*"); T16(f, P(x + w + t + w / 2, 42), "*P*_B, *V*_B" if t > 9 else "*T*"); T16(f, P(x + 120, -34), s)
   


@fig
def zeroth(f):
    cu = "#bf6b3a"
    for x, s in ((0, "(a) A and B each touch C"), (330, "(b) now A touches B, and C is shut off")):
        rect(f, x - 12, -12, 264, 164, WALL); fillr(f, x, 80, 112, 60, "#e1bee7"); fillr(f, x + 128, 80, 112, 60, "#e1bee7"); fillr(f, x, 0, 240, 64, "#e1bee7")
        if x == 0: fillr(f, x, 64, 112, 16, "#e1bee7"); fillr(f, x + 128, 64, 112, 16, "#e1bee7"); fillr(f, x, 70, 112, 4, cu); fillr(f, x + 128, 70, 112, 4, cu)
        else: fillr(f, x + 112, 80, 16, 60, "#e1bee7"); fillr(f, x + 118, 80, 4, 60, cu)
        for p, k in ((P(x + 56, 112), "A"), (P(x + 184, 112), "B"), (P(x + 120, 32), "C")): f.tex(p, k, bold=True)
        T16(f, P(x + 120, -34), s)
    fillr(f, 0, -78, 30, 4, cu); T16(f, P(38, -76), "diathermic wall", anchor="start"); fillr(f, 200, -84, 30, 16, WALL); T16(f, P(238, -76), "adiabatic wall", anchor="start")


@fig
def two_ways(f):
    cylinder(f, 0, 0, 110, 150, 80); rect(f, -20, -24, 150, 20, HOT); T16(f, P(55, -14), "hot plate"); f.arrow(P(55, 4), P(55, 44), color=RED, w=4); f.tex(P(70, 30), "*Q*", color=RED, anchor="start"); T16(f, P(55, 62), "gas"); T16(f, P(55, -50), "(a) by heat")
    y = cylinder(f, 260, 0, 110, 150, 62, thick=14); rect(f, 295, y, 40, 40, "#90a4ae"); f.arrow(P(394, 122), P(394, 72), color=GREEN, w=4); T16(f, P(406, 100), "the weight sinks", anchor="start", color=GREEN); T16(f, P(315, 32), "gas"); T16(f, P(394, 8), "insulated", anchor="start"); T16(f, P(315, -50), "(b) by work")


@fig
def first_law(f):
    rect(f, 0, 0, 180, 100, "#e3f2fd"); T16(f, P(90, 76), "system"); f.tex(P(90, 38), "Δ*U* = *Q* − *W*"); f.arrow(P(-90, 50), P(-4, 50), color=RED, w=5, head=15); f.arrow(P(184, 50), P(270, 50), color=GREEN, w=5, head=15)
    f.tex(P(-46, 74), "*Q*", color=RED); f.tex(P(226, 74), "*W*", color=GREEN); T16(f, P(-46, 26), "heat in", color=RED); T16(f, P(226, 26), "work out", color=GREEN)


@fig
def two_paths(f):
    g = Graph(f, P(0, 0), 280, 180, (0, 6), (0, 4)); g.axes("*V*", "*P*"); a, b = (1.2, 1.4), (4.8, 2.4); ln = lambda x: 1.4 + (x - 1.2) / 3.6; bump = lambda x: math.sin(math.pi * (x - 1.2) / 3.6)
    u, l = (lambda x: ln(x) + .9 * bump(x)), (lambda x: ln(x) - .8 * bump(x)); g.curve(u, 1.2, 4.8, color=RED); g.curve(l, 1.2, 4.8, color=BLUE); chev(f, g, u, 3.1, color=RED); chev(f, g, l, 3.1)
    lab(f, g, 3, u(3), "path 1", 0, 16, color=RED, size=16); lab(f, g, 3, l(3), "path 2", 0, -17, color=BLUE, size=16); name(f, g, {"A": a, "B": b}, {"A": (-14, 0), "B": (14, 0)}); assert area(u, 1.2, 4.8) > area(l, 1.2, 4.8)


# ---------------------------------------------------------------- 11.5 work
@fig
def piston(f):
    f.fill([P(0, 0), P(170, 0), P(170, 90), P(0, 90)], GAS); f.fill([P(170, 0), P(206, 0), P(206, 90), P(170, 90)], "#ffe0b2"); f.path([P(260, 90), P(0, 90), P(0, 0), P(260, 0)], color=INK, w=3)
    rect(f, 206, 2, 14, 86, STEEL); f.seg(P(170, 2), P(170, 88), color=GREY, dash="5 4"); f.seg(P(220, 45), P(290, 45), w=5, color=GREY); f.dim(P(170, 106), P(206, 106), "*dx*", off=14)
    f.arrow(P(100, 45), P(166, 45), color=RED); f.tex(P(74, 45), "*PA*", color=RED); T16(f, P(30, 72), "gas"); f.seg(P(188, 20), P(206, -26), color=GREY, w=1.3); T16(f, P(206, -38), "extra volume *dV* = *A* *dx*"); T16(f, P(230, 72), "*A*", anchor="start")


@fig
def pv_area(f):
    g = Graph(f, P(0, 0), 300, 180, (0, 6), (0, 4)); fn = lambda v: 3.6 / v ** .8; g.axes("*V*", "*P*"); g.shade(fn, 1.2, 5); s = g.at(2.7, 0); t = g.at(2.9, fn(2.8)); fillr(f, s[0], s[1], t[0] - s[0], t[1] - s[1], "#ffb74d")
    g.curve(fn, 1.2, 5); chev(f, g, fn, 3.9); g.vline(1.2, 0, fn(1.2)); g.vline(5, 0, fn(5)); g.xtick(1.2, "*V*_1"); g.xtick(5, "*V*_2"); g.xtick(2.8, "*dV*"); name(f, g, {"1": (1.2, fn(1.2)), "2": (5, fn(5))}, {"1": (0, 15), "2": (10, 14)})
    T16(f, g.at(3.9, .62), "*W* = area")
    f.dim(P(t[0] + 7, s[1]), P(t[0] + 7, t[1]), "", off=0); T16(f, P(t[0] + 14, 50), "*P*", anchor="start")


@fig
def free_expansion(f):
    for x, s in ((0, "(a) before"), (320, "(b) after")):
        rect(f, x - 14, -14, 268, 118, WALL); fillr(f, x, 0, 240, 90, "#ffffff"); fillr(f, x, 0, 120 if x == 0 else 240, 90, "#90caf9" if x == 0 else "#d6eafc"); T16(f, P(x + 120, -36), s)
    f.seg(P(120, 0), P(120, 90), w=4); T16(f, P(60, 45), "gas"); T16(f, P(180, 45), "vacuum"); T16(f, P(440, 45), "gas, *P*/2, 2*V*")


@fig
def ans_two_expansions(f):
    g = Graph(f, P(0, 0), 280, 170, (0, 5), (0, 1.4)); g.axes("*V*", "*P*"); fn = iso(1.4); f.fill([g.at(1.4, 0), g.at(1.4, 1), g.at(4.2, 1), g.at(4.2, 0)], "#ffe0b2"); g.shade(fn, 1.4, 4.2); g.curve(fn, 1.4, 4.2); f.seg(g.at(1.4, 1), g.at(4.2, 1), color=RED, w=2.8); chev(f, g, fn, 2.8); chev(f, g, lambda v: 1.0, 2.9, color=RED)
    g.xtick(1.4, "*V*_i"); g.xtick(4.2, "*V*_f"); g.vline(1.4, 0, 1); g.vline(4.2, 0, 1); f.dot(g.at(1.4, 1)); lab(f, g, 2.9, 1, "constant *P*", 0, 16, color=RED, size=16); lab(f, g, 3, .22, "constant *T*", 0, 0, color=BLUE, size=16); assert area(fn, 1.4, 4.2) < 2.8


@fig
def four_paths(f):
    g = Graph(f, P(0, 0), 320, 210, (0, 6), (0, 4.4)); g.axes("*V*", "*P*"); a, b = (1.2, 2.8), (4.8, 1.2); ln = lambda x: 2.8 - (x - 1.2) * 1.6 / 3.6; bump = lambda x: math.sin(math.pi * (x - 1.2) / 3.6)
    I, II = (lambda x: ln(x) + 1.35 * bump(x)), (lambda x: ln(x) - .42 * bump(x)); g.curve(I, 1.2, 4.8, color=RED); g.curve(II, 1.2, 4.8, color=GREEN); chev(f, g, I, 3.3, color=RED); chev(f, g, II, 3.3, color=GREEN); f.seg(g.at(*a), g.at(*b), color=PURPLE, w=2.6); chev(f, g, ln, 3.3, color=PURPLE)
    c = (1.2, .7); f.path([g.at(*a), g.at(*c), g.at(4.8, .7), g.at(*b)], color=ORANGE); go(f, g, c, (4.8, .7), color=ORANGE); lab(f, g, 3.1, I(3.1), "I", 0, 15, color=RED); lab(f, g, 3.9, ln(3.9), "IV", 8, 13, color=PURPLE, size=16); lab(f, g, 2.3, II(2.3), "II", -10, -12, color=GREEN, size=16); lab(f, g, 2.2, .7, "III", 0, -14, color=ORANGE, size=16)
    name(f, g, {"A": a, "B": b}, {"A": (-14, 6), "B": (15, 0)}); w = [area(I, 1.2, 4.8), area(ln, 1.2, 4.8), area(II, 1.2, 4.8), .7 * 3.6]; assert w == sorted(w, reverse=True)


# ---------------------------------------------------------------- 11.6 heat capacities
@fig
def water_s(f):
    s = [4.2176, 4.1921, 4.1818, 4.1784, 4.1785, 4.1806, 4.1843, 4.1895, 4.1963, 4.2050, 4.2159]          # CRC values, kJ/(kg K), 0 to 100 in tens
    g = Graph(f, P(0, 0), 360, 190, (0, 100), (4.17, 4.225)); g.axes("*t*_C / °C", "*s* / kJ kg^{−1} K^{−1}", y0=4.17); ps = []
    for i in range(10):
        p0, p1, p2, p3 = s[max(i - 1, 0)], s[i], s[i + 1], s[min(i + 2, 10)]
        ps += [g.at(10 * i + k, .5 * (2 * p1 + (p2 - p0) * k / 10 + (2 * p0 - 5 * p1 + 4 * p2 - p3) * (k / 10) ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * (k / 10) ** 3)) for k in range(10)]
    f.path(ps + [g.at(100, s[10])]); [f.dot(g.at(10 * i, v), color=BLUE) for i, v in enumerate(s)]
    for x in (0, 20, 40, 60, 80, 100): g.xtick(x, str(x))
    for y in (4.18, 4.19, 4.20, 4.21, 4.22): g.ytick(y, f"{y:.2f}", size=15)
    assert min(s) == s[3] and s[4] - s[3] < .001


@fig
def cp_cv(f):
    h = 80; rise = 30
    for x, s, t in ((0, "constant volume", "*Q* = *C*_v Δ*T*"), (250, "constant pressure", "*Q* = *C*_p Δ*T*")):
        cylinder(f, x, 0, 110, 160, h + (rise if x else 0)); rect(f, x - 10, -24, 130, 20, HOT); T16(f, P(x + 55, 34), "1 mol"); T16(f, P(x + 55, -42), t, color=RED); T16(f, P(x + 55, -68), s)
    for x in (2, 98): rect(f, x, 93, 10, 14, "#546e7a")
    f.seg(P(110, 100), P(136, 116), color=GREY, w=1.3); T16(f, P(140, 118), "stops", anchor="start"); y = h + rise + 12; rect(f, 285, y, 40, 26, "#90a4ae"); f.seg(P(251, h), P(359, h), color=GREY, dash="5 4", w=1.6); f.dim(P(374, h), P(374, h + rise), "", off=0); T16(f, P(384, h + rise / 2), "work *P* Δ*V* = *R* Δ*T*", anchor="start", color=GREEN)


# ---------------------------------------------------------------- 11.7 processes
@fig
def isotherms(f):
    g = Graph(f, P(0, 0), 340, 220, (0, 50), (0, 3)); g.axes("*V* / L", "*P* / 10^5 Pa")
    for T, col in ((200, BLUE), (300, PURPLE), (400, RED)):
        fn = lambda v, T=T: 8.31 * T / (v * 1e-3) / 1e5; g.curve(fn, 8.31 * T / 2.8e5 * 1e3, 48, color=col); v = 44; close(fn(20) * 2, fn(10), "PV constant", 1e-9)
    for T, col, v, dy in ((400, RED, 21, 14), (300, PURPLE, 15.6, 0), (200, BLUE, 6.2, 0)):
        p = 8.31 * T / v / 100
        if T == 400: lab(f, g, v, p, "400 K", 8, 10, color=col, anchor="start", size=16)
    lab(f, g, 48, 8.31 * 400 / 48 / 100, "", 0, 0); lab(f, g, 10.6, 8.31 * 200 / 10.6 / 100, "200 K", -8, -8, color=BLUE, anchor="end", size=16); f.seg(g.at(30, 8.31 * 300 / 30 / 100), add(g.at(30, 8.31 * 300 / 30 / 100), (36, 62)), color=GREY, w=1.3); f.tex(add(g.at(30, 8.31 * 300 / 30 / 100), (40, 68)), "300 K", color=PURPLE, anchor="start", size=16)
    for x in (10, 20, 30, 40, 50): g.xtick(x, str(x))
    for y in (1, 2, 3): g.ytick(y, str(y))


@fig
def adiabat_isotherm(f):
    gam = 1.4; g = Graph(f, P(0, 0), 320, 230, (0, 4.4), (0, 2.6)); g.axes("*V*", "*P*"); i, a = iso(2), adi(2, 1, gam); g.curve(i, .82, 4.2, color=BLUE); g.curve(a, 1.06, 4.2, color=RED); close(slope(a, 2) / slope(i, 2), gam, "slope ratio", 1e-6)
    for fn, col in ((i, BLUE), (a, RED)): m = slope(fn, 2); f.seg(g.at(1.4, 1 - .6 * m), g.at(2.6, 1 + .6 * m), color=col, dash="4 4", w=1.8)
    f.dot(g.at(2, 1)); lab(f, g, 4.2, i(4.2), "isotherm", 6, 6, color=BLUE, anchor="start", size=16); lab(f, g, 4.2, a(4.2), "adiabat", 6, -4, color=RED, anchor="start", size=16); assert a(3) < i(3) and a(1.2) > i(1.2)


def four(f, letters):
    gam = 1.4; g = Graph(f, P(0, 0), 320, 220, (0, 4.4), (0, 1.5)); g.axes("*V*", "*P*"); i, a = iso(1.4), adi(1.4, 1, gam); g.curve(i, 1.4, 4, color=BLUE); g.curve(a, 1.4, 4, color=RED); chev(f, g, i, 2.8); chev(f, g, a, 2.8, color=RED); go(f, g, (1.4, 1), (4, 1), color=GREEN); go(f, g, (1.4, 1), (1.4, 1.42) if not letters else (1.4, .2), color=PURPLE); f.dot(g.at(1.4, 1)); return g, i, a
@fig
def four_processes(f):
    g, i, a = four(f, False); lab(f, g, 1.4, 1.36, "isochoric", 8, 0, color=PURPLE, anchor="start", size=16); lab(f, g, 4, 1, "isobaric", 6, 0, color=GREEN, anchor="start", size=16); lab(f, g, 4, i(4), "isothermal", 6, 4, color=BLUE, anchor="start", size=16); lab(f, g, 4, a(4), "adiabatic", 6, -4, color=RED, anchor="start", size=16)
@fig
def which_adiabatic(f):
    g, i, a = four(f, True); lab(f, g, 1.4, .2, "K", -14, 6, color=PURPLE); lab(f, g, 4, 1, "N", 14, 0, color=GREEN); lab(f, g, 4, i(4), "M", 14, 4, color=BLUE); lab(f, g, 4, a(4), "L", 14, -4, color=RED)


@fig
def cycle(f):
    g = Graph(f, P(0, 0), 300, 200, (0, 6), (0, 4)); g.axes("*V*", "*P*"); c, rx, ry = (3, 2.1), 1.9, 1.2; ps = [g.at(c[0] - rx * math.cos(t / 60 * math.pi), c[1] + ry * math.sin(t / 60 * math.pi)) for t in range(121)]; f.fill(ps, FILL_BLUE); f.path(ps, w=2.8)
    up, lo = (lambda v: c[1] + ry * math.sqrt(max(1 - ((v - c[0]) / rx) ** 2, 0))), (lambda v: c[1] - ry * math.sqrt(max(1 - ((v - c[0]) / rx) ** 2, 0))); chev(f, g, up, 3.1); chev(f, g, lo, 2.9, back=True); T16(f, g.at(3, 2.1), "*W* = area"); lab(f, g, 3, 3.3, "expansion", 0, 15, size=16); lab(f, g, 3, .9, "compression", 0, -16, size=16)
    f.dot(ps[0]); f.dot(ps[60]); lab(f, g, 1.1, 2.1, "1", -13, 0, bold=True, size=16); lab(f, g, 4.9, 2.1, "2", 13, 0, bold=True, size=16)


@fig
def rect_cycle(f):
    g = Graph(f, P(0, 0), 280, 180, (0, 3.6), (0, 2.6)); g.axes("*V*", "*P*"); q = {"A": (1, 1), "B": (3, 1), "C": (3, 2), "D": (1, 2)}; ps = list(q.values()); f.fill([g.at(*p) for p in ps], FILL_BLUE)
    for i in range(4): go(f, g, ps[i], ps[(i + 1) % 4])
    name(f, g, q, {"A": (-13, -10), "B": (13, -10), "C": (13, 10), "D": (-13, 10)}); g.xtick(1, "*V*_0"); g.xtick(3, "3*V*_0"); g.ytick(1, "*P*_0"); g.ytick(2, "2*P*_0"); g.vline(1, 0, 1); g.vline(3, 0, 1); g.hline(1, 0, 1); g.hline(2, 0, 1)


# ---------------------------------------------------------------- 11.8 to 11.10
def bath(f, x, y, s, fill, w=150): rect(f, x - w / 2, y, w, 36, fill); T16(f, P(x, y + 18), s)
@fig
def engine_fridge(f):
    for x, up, s in ((0, False, "(a) heat engine"), (300, True, "(b) refrigerator")):
        bath(f, x, 200, "hot, *T*_1", HOT); bath(f, x, -36, "cold, *T*_2", COLD); f.ball(P(x, 100), 32, fill="#fff9c4"); T16(f, P(x, 100), "R" if up else "E")
        a, b = P(x, 196), P(x, 136); c, d = P(x, 66), P(x, 4)
        vflow(f, *((b, a) if up else (a, b)), "*Q*_1", RED); vflow(f, *((d, c) if up else (c, d)), "*Q*_2", BLUE)
        if up: f.arrow(P(x - 96, 100), P(x - 36, 100), color=GREEN, w=5, head=15); f.tex(P(x - 66, 120), "*W*", color=GREEN)
        else: f.arrow(P(x + 34, 100), P(x + 94, 100), color=GREEN, w=5, head=15); f.tex(P(x + 64, 120), "*W*", color=GREEN)
        T16(f, P(x, -60), s)


CG = 1.4
@fig
def carnot(f):
    T1, T2 = 1.5, 1.0; v1, v2 = 1.0, 2.0; k = (T1 / T2) ** (1 / (CG - 1)); v3, v4 = v2 * k, v1 * k; close(v3 / v4, v2 / v1, "volume ratios", 1e-9); close(T1 * v2 ** .4, T2 * v3 ** .4, "adiabat 2-3", 1e-9)
    g = Graph(f, P(0, 0), 420, 250, (0, 6.2), (0, 1.62)); h, c = iso(T1), iso(T2); a23, a41 = adi(v2, h(v2), CG), adi(v1, h(v1), CG); up = lambda v: h(v) if v < v2 else a23(v); lo = lambda v: a41(v) if v < v4 else c(v)
    f.fill(g.pts(up, v1, v3) + g.pts(lo, v1, v3)[::-1], FILL_BLUE); g.axes("*V*", "*P*"); g.curve(h, v1, v2, color=RED); g.curve(a23, v2, v3, color=GREEN); g.curve(c, v4, v3, color=BLUE); g.curve(a41, v1, v4, color=GREEN)
    chev(f, g, h, 1.45, color=RED); chev(f, g, a23, 3.2, color=GREEN); chev(f, g, c, 4.0, back=True); chev(f, g, a41, 1.75, back=True, color=GREEN)
    name(f, g, {"1": (v1, h(v1)), "2": (v2, h(v2)), "3": (v3, c(v3)), "4": (v4, c(v4))}, {"1": (-12, 6), "2": (10, 12), "3": (12, 10), "4": (-4, -15)}); lab(f, g, 1.45, h(1.45), "*T*_1, *Q*_1 in", 14, 14, color=RED, anchor="start", size=16); lab(f, g, 4.1, c(4.1), "*T*_2, *Q*_2 out", 0, -19, color=BLUE, size=16); lab(f, g, 3.2, a23(3.2), "adiabatic", 12, 10, color=GREEN, anchor="start", size=16); lab(f, g, 1.5, a41(1.5), "adiabatic", -8, -14, color=GREEN, anchor="end", size=16)
    close(area(a23, v2, v3), area(a41, v1, v4), "the two adiabatic works", 1e-6); close(area(c, v4, v3) / area(h, v1, v2), T2 / T1, "Q2/Q1", 1e-6)


@fig
def carnot_theorem(f):
    bath(f, 110, 200, "hot, *T*_1", HOT, 380); bath(f, 110, -36, "cold, *T*_2", COLD, 380); f.ball(P(0, 100), 30, fill="#fff9c4"); f.tex(P(0, 100), "I"); f.ball(P(220, 100), 30, fill="#fff9c4"); f.tex(P(220, 100), "R")
    vflow(f, P(0, 196), P(0, 134), "*Q*_1", RED, -16); vflow(f, P(0, 66), P(0, 4), "*Q*_1 − *W* ′", BLUE, -16); vflow(f, P(220, 134), P(220, 196), "*Q*_1", RED); vflow(f, P(220, 4), P(220, 66), "*Q*_1 − *W*", BLUE)
    f.arrow(P(32, 100), P(186, 100), color=GREEN, w=5, head=15); f.tex(P(150, 120), "*W*", color=GREEN); f.arrow(P(84, 100), P(84, 164), color=GREEN, w=3); T16(f, P(94, 150), "*W* ′ − *W*", color=GREEN, anchor="start"); f.tex(P(56, 82), "*W* ′", color=GREEN)


@fig
def impossible_cycle(f):
    g = Graph(f, P(0, 0), 300, 200, (0, 5), (0, 4)); g.axes("*V*", "*P*"); a, b, c = (1, 3), (3, 2.4), (4, .8); go(f, g, a, b, color=RED); go(f, g, b, c, color=GREEN); go(f, g, c, a, color=GREEN); name(f, g, {"1": a, "2": b, "3": c}, {"1": (-12, 6), "2": (12, 8), "3": (13, -4)}); lab(f, g, 2, 2.7, "isothermal", 6, 17, color=RED, size=16); lab(f, g, 3.55, 1.5, "adiabatic", 12, 4, color=GREEN, anchor="start", size=16); lab(f, g, 2.3, 1.9, "adiabatic", -12, -12, color=GREEN, anchor="end", size=16)


@fig
def machine_signs(f):
    bath(f, 0, 190, "bath, *T*_1", HOT); bath(f, 0, -36, "bath, *T*_2", COLD); f.ball(P(0, 95), 28, fill="#fff9c4"); vflow(f, P(0, 126), P(0, 186), "*Q*_1", RED); vflow(f, P(0, 4), P(0, 64), "*Q*_2", BLUE); f.arrow(P(-96, 95), P(-32, 95), color=GREEN, w=5, head=15); f.tex(P(-66, 116), "*W*", color=GREEN)


# ---------------------------------------------------------------- going further
@fig
def negative_c(f):
    g = Graph(f, P(0, 0), 340, 240, (0, 3.8), (0, 1.25)); i, a, m = iso(1), adi(1, 1, 5 / 3), adi(1, 1, 4 / 3); f.fill(g.pts(i, 1, 3) + g.pts(a, 1, 3)[::-1], "#fff3e0"); g.axes("*V*", "*P*"); g.curve(i, 1, 3, color=BLUE); g.curve(a, 1, 3, color=RED); g.curve(m, 1, 3, color=ORANGE, dash="7 5"); chev(f, g, m, 2.2, color=ORANGE); f.dot(g.at(1, 1)); lab(f, g, 3, i(3), "isotherm", 6, 8, color=BLUE, anchor="start", size=16); lab(f, g, 3, m(3), "*PV* ^{4/3} constant", 6, 0, color=ORANGE, anchor="start", size=16); lab(f, g, 3, a(3), "adiabat", 6, -10, color=RED, anchor="start", size=16)
    T16(f, g.at(1.6, .86), "above the isotherm: hotter", anchor="start"); T16(f, g.at(.12, .07), "below the adiabat: heat goes out", anchor="start"); assert a(3) < m(3) < i(3)


@fig
def vt_to_pv(f):
    g = Graph(f, P(0, 0), 210, 210, (0, 520), (0, 3.4)); g.axes("*T* / K", "*V*"); q = {"A": (300, 1), "B": (450, 1.5), "C": (450, 3), "D": (300, 3)}; close(q["A"][1] / 300, q["B"][1] / 450, "AB through the origin", 1e-12); f.seg(g.at(0, 0), g.at(300, 1), color=GREY, dash="6 5"); cols = (BLUE, RED, PURPLE, GREEN); ks = "ABCDA"
    for i in range(4): go(f, g, q[ks[i]], q[ks[i + 1]], color=cols[i])
    name(f, g, q, {"A": (12, -10), "B": (13, -6), "C": (13, 8), "D": (-4, 14)}); g.xtick(300, "300"); g.xtick(450, "450"); g.vline(300, 0, 1); g.vline(450, 0, 1.5)
    for y, s in ((1, "*V*_0"), (1.5, "1.5*V*_0"), (3, "3*V*_0")): g.ytick(y, s); g.hline(y, 0, 450 if y == 1.5 else 300)
    h = Graph(f, P(350, 0), 230, 210, (0, 3.5), (0, 1.3)); h.axes("*V*", "*P*"); lo, hi = iso(1), iso(1.5); p = {k: (v, T / 300 / v) for k, (T, v) in q.items()}; close(p["A"][1], p["B"][1], "AB isobaric", 1e-12)
    f.fill(h.pts(lambda v: min(1, hi(v)), 1, 3, 120) + h.pts(lo, 1, 3)[::-1], FILL_BLUE); go(f, h, p["A"], p["B"], color=BLUE); h.curve(hi, 1.5, 3, color=RED); chev(f, h, hi, 2.2, color=RED); go(f, h, p["C"], p["D"], color=PURPLE); h.curve(lo, 1, 3, color=GREEN); chev(f, h, lo, 1.7, back=True, color=GREEN); name(f, h, p, {"A": (-4, 15), "B": (8, 13), "C": (13, 8), "D": (13, -6)})
    for x, s in ((1, "*V*_0"), (1.5, "1.5*V*_0"), (3, "3*V*_0")): h.xtick(x, s, dx=-8 if x == 1 else 8 if x == 1.5 else 0); h.vline(x, 0, p["D"][1] if x == 3 else 1)
    h.ytick(1, "*P*_0"); h.hline(1, 0, 1); T = 8.31; close(100 * (area(lambda v: min(1, hi(v)), 1, 3, 20000) - area(lo, 1, 3)) * T * 3, 1100, "net work", 2)


@fig
def line_process(f):
    gam = 5 / 3; g = Graph(f, P(0, 0), 420, 260, (0, 5.5), (0, 5)); g.axes("*V* / *V*_0", "*P* / *P*_0"); L = lambda v: 5 - v; vt, vh = 2.5, 5 * gam / (1 + gam); close(vh, 3.125, "heat turns", 1e-9); i, a = iso(vt * L(vt)), adi(vh, L(vh), gam); close(slope(i, vt), -1, "isotherm touches", 1e-6); close(slope(a, vh), -1, "adiabat touches", 1e-6)
    g.curve(i, 1.45, 4.9, color=RED, dash="7 5"); g.curve(a, 1.85, 4.9, color=GREEN, dash="7 5"); f.seg(g.at(1, 4), g.at(4, 1), color=BLUE, w=3.2); chev(f, g, L, 1.7); f.dot(g.at(1, 4)); f.dot(g.at(4, 1)); f.dot(g.at(vt, L(vt)), color=RED); f.dot(g.at(vh, L(vh)), color=GREEN)
    lab(f, g, 4.9, i(4.9), "isotherm", 8, 6, color=RED, anchor="start", size=16); lab(f, g, 4.9, a(4.9), "adiabat", 8, -4, color=GREEN, anchor="start", size=16); lab(f, g, vt, L(vt), "hottest", 12, 14, color=RED, anchor="start", size=16); g.vline(vt, 0, L(vt)); g.vline(vh, 0, L(vh)); g.xtick(1, "1"); g.xtick(4, "4"); g.xtick(vt, "2.5"); g.xtick(vh, "3.125", dx=5); g.ytick(1, "1"); g.ytick(4, "4"); g.hline(4, 0, 1); g.hline(1, 0, 4); g.vline(1, 0, 4); g.vline(4, 0, 1)


@fig
def two_chambers(f):
    rect(f, -14, -14, 358, 118, WALL); fillr(f, 0, 0, 220, 90, "#ffccbc"); fillr(f, 220, 0, 110, 90, GAS); rect(f, 215, 0, 10, 90, "#bf6b3a"); close(220 / 110, 600 / 300, "volumes to scale", 1e-9); f.seg(P(165, -8), P(165, 100), color=GREY, dash="5 4"); T16(f, P(165, 118), "the middle")
    T16(f, P(82, 58), "He, 1 mol"); T16(f, P(82, 34), "600 K"); T16(f, P(278, 58), "N_2, 1 mol"); T16(f, P(278, 34), "300 K"); T16(f, P(220, -30), "piston")


@fig
def otto(f):
    gam = 5 / 3; g = Graph(f, P(0, 0), 300, 220, (0, 2.6), (0, 3.4)); hi, lo = adi(1, 3, gam), adi(1, 1.4, gam); f.fill(g.pts(hi, 1, 2) + g.pts(lo, 1, 2)[::-1], FILL_BLUE); g.axes("*V*", "*P*"); q = {"A": (1, 1.4), "B": (1, 3), "C": (2, hi(2)), "D": (2, lo(2))}; go(f, g, q["A"], q["B"], color=RED); go(f, g, q["C"], q["D"], color=PURPLE); g.curve(hi, 1, 2, color=GREEN); g.curve(lo, 1, 2, color=GREEN); chev(f, g, hi, 1.45, color=GREEN); chev(f, g, lo, 1.45, back=True, color=GREEN)
    name(f, g, q, {"A": (-13, 0), "B": (-13, 4), "C": (13, 6), "D": (13, -4)}); g.xtick(1, "*V*_A"); g.xtick(2, "2*V*_A"); g.vline(1, 0, 1.4); g.vline(2, 0, lo(2)); close(area(hi, 1, 2) - area(lo, 1, 2), 1.5 * (1 - 2 ** (-2 / 3)) * 1.6, "work", 1e-6)


@fig
def cycle_abcd(f):
    gam = 5 / 3; g = Graph(f, P(0, 0), 320, 210, (0, 5), (0, 3.4)); vd = 2.2 * (3 / 1.2) ** (1 / gam); a = adi(2.2, 3, gam); close(a(vd), 1.2, "D", 1e-9); q = {"A": (1, 1.2), "B": (1, 3), "C": (2.2, 3), "D": (vd, 1.2)}; f.fill([g.at(1, 1.2), g.at(1, 3)] + g.pts(a, 2.2, vd), FILL_BLUE); g.axes("*V*", "*P*"); go(f, g, q["A"], q["B"], color=RED); go(f, g, q["B"], q["C"], color=RED); g.curve(a, 2.2, vd, color=GREEN); chev(f, g, a, 2.9, color=GREEN); go(f, g, q["D"], q["A"], color=PURPLE)
    name(f, g, q, {"A": (12, -12), "B": (0, 15), "C": (8, 13), "D": (13, 4)}); g.ytick(1.2, "*P*_A"); g.ytick(3, "*P*_B"); g.hline(1.2, 0, 1); g.hline(3, 0, 1); g.xtick(1, "*V*_A"); g.xtick(2.2, "*V*_C"); g.xtick(vd, "*V*_D"); g.vline(1, 0, 1.2); g.vline(2.2, 0, 3); g.vline(vd, 0, 1.2)


@fig
def spring_gas(f):
    fillr(f, 0, 0, 120, 110, GAS); f.path([P(0, 180), P(0, 0), P(120, 0), P(120, 180)], color=INK, w=3); f.spring(P(60, 2), P(60, 108), coils=7, amp=10); rect(f, 1, 110, 118, 12, STEEL); T16(f, P(24, 60), "gas")
    for x in (25, 60, 95): f.arrow(P(x, 172), P(x, 126), color=BLUE, w=2.2)
    T16(f, P(136, 156), "outside pressure *P*_a", anchor="start", color=BLUE); T16(f, P(136, 116), "light piston, area 1", anchor="start"); f.seg(P(72, 50), P(132, 60), color=GREY, w=1.3); T16(f, P(136, 62), "spring, constant *k*", anchor="start")


@fig
def def_(f):
    f.name = "def"; g = Graph(f, P(0, 0), 320, 210, (0, 6), (0, 700)); D, E, F = (2, 600), (5, 300), (2, 300); f.fill([g.at(*D), g.at(*E), g.at(*F)], FILL_BLUE); g.axes("*V* / m^3", "*P* / N m^{−2}"); go(f, g, D, E); go(f, g, E, F, color=PURPLE); name(f, g, {"D": D, "E": E, "F": F}, {"D": (8, 14), "E": (14, 4), "F": (-12, -12)}); g.xtick(2, "2.0"); g.xtick(5, "5.0"); g.ytick(300, "300"); g.ytick(600, "600"); g.vline(2, 0, 600); g.vline(5, 0, 300); g.hline(600, 0, 2); g.hline(300, 0, 2); close(.5 * 3 * 300, 450, "triangle", 1e-9)


# ---------------------------------------------------------------- tests
@fig
def test_trapezium(f):
    g = Graph(f, P(0, 0), 320, 200, (0, 7), (0, 5)); g.axes("*V* / L", "*P* / 10^5 Pa"); go(f, g, (1, 4), (3, 4)); go(f, g, (3, 4), (6, 1))
    for x in (1, 3, 6): g.xtick(x, str(x)); g.vline(x, 0, 4 if x < 6 else 1)
    for y in (1, 4): g.ytick(y, str(y)); g.hline(y, 0, 1 if y == 4 else 6)
    f.dot(g.at(1, 4)); f.dot(g.at(3, 4)); f.dot(g.at(6, 1))


@fig
def test_eight(f):
    g = Graph(f, P(0, 0), 330, 220, (0, 8), (0, 6))
    y1 = lambda v: 1 + (v - 1) * 4 / 6; y2 = lambda v: 3 - (v - 1) * 2 / 6; vx = 1 + 2 / (4 / 6 + 2 / 6); close(y1(vx), y2(vx), "crossing", 1e-9); close(vx, 3, "crossing volume", 1e-9); g.axes("*V* / L", "*P* / 10^5 Pa")
    f.fill([g.at(1, 1), g.at(vx, y1(vx)), g.at(1, 3)], FILL_ORANGE); f.fill([g.at(vx, y1(vx)), g.at(7, 5), g.at(7, 1)], FILL_BLUE); go(f, g, (1, 1), (7, 5), at=.7); go(f, g, (7, 5), (7, 1)); go(f, g, (7, 1), (1, 3), at=.35); go(f, g, (1, 3), (1, 1)); name(f, g, {"K": (1, 1), "L": (7, 5), "M": (7, 1), "N": (1, 3)}, {"K": (-2, -14), "L": (12, 8), "M": (14, 4), "N": (-4, 14)})
    for x in (1, 3, 7): g.xtick(x, str(x), dx=-12 if x == 1 else 0)
    for y in (1, 3, 5): g.ytick(y, str(y)); g.hline(y, 0, {1: 7, 3: 1, 5: 7}[y])
    g.vline(3, 0, y1(3)); g.vline(7, 0, 1)


@fig
def test_uv(f):
    g = Graph(f, P(0, 0), 320, 210, (0, 3.6), (0, 3.6)); g.axes("*V*", "*U*"); fn = lambda v: 4 - v; f.seg(g.at(1, 3), g.at(3, 1), color=BLUE, w=3); chev(f, g, fn, 1.6); name(f, g, {"A": (1, 3), "B": (3, 1)}, {"A": (10, 13), "B": (14, 6)}); g.xtick(1, "*V*_0"); g.xtick(3, "3*V*_0"); g.ytick(1, "*U*_0"); g.ytick(3, "3*U*_0"); g.vline(1, 0, 3); g.vline(3, 0, 1); g.hline(3, 0, 1); g.hline(1, 0, 3)


for fn in FIGS:
    f = PhysFig(fn.__name__.rstrip("_")); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_11: {len(FIGS)} figures ok")
