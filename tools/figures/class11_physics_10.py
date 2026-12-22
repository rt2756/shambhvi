"""Figures for class 11 physics Ch 10, Thermal Properties of Matter. Black-body curves come from Planck's formula, the density of water from a fitted
formula, heating curves and rod temperatures from the values in the notes; each label is asserted against the drawing."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/10")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin = lambda a: math.sin(d2r(a))
cos = lambda a: math.cos(d2r(a))
WATER, ICE, STEAM, GLASS, BROWN, HOT, COLD, COPPER, STEEL, BRASS = "#bbdefb", "#e1f5fe", "#f3e5f5", "#78909c", "#6d4c41", "#ffab91", "#90caf9", "#e6a37a", "#cfd8dc", "#ffe082"
def rect(f, x, y, w, h, fill=WATER): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def fillr(f, x, y, w, h, color): f.fill([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], color)
def pool(f, x, y, w, h, color=WATER): fillr(f, x, y, w, h, color); f.seg(P(x, y + h), P(x + w, y + h), color=BLUE, w=2)
def walls(f, *ps): f.path(ps, color=INK, w=3)
def arc(c, r, a1, a2, n=40): return [along(c, a1 + (a2 - a1) * i / n, r) for i in range(n + 1)]
def chev(f, ps, i, color, size=9):
    a = dirto(ps[i - 1], ps[i])
    for s in (1, -1): f.seg(along(ps[i], a + 180 + 28 * s, size), ps[i], color=color, w=2)
def smooth(ps, n=14):
    out = []
    for i in range(len(ps) - 1):
        p0, p1, p2, p3 = ps[max(i - 1, 0)], ps[i], ps[i + 1], ps[min(i + 2, len(ps) - 1)]
        for k in range(n): t = k / n; out.append(P(*[.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)]))
    return out + [ps[-1]]
def wavy(f, p, q, color=RED, amp=5, waves=4):
    a, L = dirto(p, q), dist(p, q); ps = [along(along(p, a, (L - 9) * i / 60), a + 90, amp * math.sin(2 * math.pi * waves * i / 60)) for i in range(61)]; f.path(ps, color=color, w=2); f.arrow(along(q, a + 180, 10), q, color=color, w=2, head=9)
rho = lambda t: 1000 * (1 - (t + 288.9414) / (508929.2 * (t + 68.12963)) * (t - 3.9863) ** 2)


# ---------------------------------------------------------------- 10.1 to 10.3 temperature
@fig
def scales(f):
    y = lambda k: (k + 0) * .62; F = lambda k: 1.8 * (k - 273.15) + 32
    for x, name, vals in ((0, "kelvin, K", ("0", "273.15", "373.15")), (150, "Celsius, °C", ("−273.15", "0", "100")), (300, "Fahrenheit, °F", ("−459.67", "32", "212"))):
        fillr(f, x - 5, y(0), 10, y(373.15) - y(0), "#ef9a9a"); f.path([P(x - 5, y(0) - 4), P(x - 5, y(420)), P(x + 5, y(420)), P(x + 5, y(0) - 4)], color=GLASS, w=2.4); f.ball(P(x, y(0) - 12), 13, fill="#ef9a9a", color=GLASS); f.tex(P(x, y(420) + 20), name, size=16)
        for k, v in zip((0, 273.15, 373.15), vals): f.seg(P(x + 5, y(k)), P(x + 16, y(k)), w=1.8); f.tex(P(x + 22, y(k)), v, anchor="start", size=16)
    close(F(0), -459.67, "absolute zero in F", 1e-9); close(F(373.15), 212, "steam", 1e-9)
    for k, s in ((0, "absolute zero"), (273.15, "ice melts"), (373.15, "water boils")): f.seg(P(-20, y(k)), P(-8, y(k)), color=GREY); f.tex(P(-26, y(k)), s, anchor="end", size=16)


@fig
def gas_zero(f):
    g = Graph(f, P(0, 0), 380, 190, (-273.15, 200), (0, 3)); g.axes("*t*_C / °C", "*P*", x0=0)
    for k, col, n in ((1.75, BLUE, "gas A"), (1.2, RED, "gas B"), (.7, GREEN, "gas C")):
        fn = lambda t, k=k: k * (t + 273.15) / 273.15; g.curve(fn, -140, 190, color=col); f.seg(g.at(-273.15, 0), g.at(-140, fn(-140)), color=col, dash="6 5"); f.tex(add(g.at(190, fn(190)), (8, 0)), n, color=col, anchor="start", size=16); close(fn(-273.15), 0, "zero")
    f.dot(g.at(-273.15, 0)); f.tex(add(g.at(-273.15, 0), (0, -18)), "−273.15", size=16); g.xtick(100, "100"); g.xtick(-100, "−100"); f.tex(add(g.at(0, 0), (0, -17)), "0", size=16)


# ---------------------------------------------------------------- 10.4 expansion
@fig
def expansion(f):
    rect(f, 0, 150, 200, 16, STEEL); rect(f, 200, 150, 26, 16, HOT); f.dim(P(0, 184), P(200, 184), "*L*", off=14); f.dim(P(200, 134), P(226, 134), "", off=0); f.tex(P(214, 116), "Δ*L* = *α* *L* Δ*T*", size=16); f.tex(P(-10, 158), "rod", anchor="end", size=16)
    a, b = 170, 80; da, db = .15 * a, .15 * b; close(da / a, db / b, 'both sides grow by the same fraction', 1e-9); rect(f, 0, 0, a, b, STEEL); rect(f, a, 0, da, b, HOT); rect(f, 0, b, a, db, HOT); rect(f, a, b, da, db, ORANGE); f.tex(P(a / 2, b / 2), "*ab*"); f.dim(P(0, -14), P(a, -14), "*a*", off=-14); f.dim(P(-14, 0), P(-14, b), "*b*", off=13)
    f.dim(P(a, -14), P(a + da, -14), "Δ*a*", off=-14); f.dim(P(a + da + 12, b), P(a + da + 12, b + db), "Δ*b*", off=-20); f.tex(P(-46, b / 2), "sheet", anchor="end", size=16)


@fig
def hole(f):
    for x, r, k, s in ((0, 28, 1, "cold"), (190, 28, 1.22, "hot")):
        w = 60 * k; rect(f, x - w, -w, 2 * w, 2 * w, STEEL if k == 1 else HOT); f.ball(P(x, 0), r * k, fill="#ffffff"); f.dim(P(x - r * k, 0), P(x + r * k, 0), "", off=0); f.tex(P(x, -94), s, size=16)
    f.open_arrow(P(76, 0), P(104, 0)); close(28 * 1.22 / 28, 73.2 / 60, "all lengths grow by the same factor")


@fig
def water_density(f):
    v = lambda t: 1000 / rho(t); close(max(range(0, 1000), key=lambda i: rho(i / 100)) / 100, 4, "densest", .03)
    g = Graph(f, P(0, 0), 200, 170, (0, 12), (1.0000, 1.0006)); g.axes("*t*_C / °C", "volume of 1 kg / litre", y0=1.0); g.curve(v, 0, 12)
    for t in (4, 8, 12): g.xtick(t, str(t))
    for y in (1.0002, 1.0004, 1.0006): g.ytick(y, f"{y:.4f}", size=15)
    f.dot(g.at(4, v(4)), color=RED)
    h = Graph(f, P(360, 0), 200, 170, (0, 12), (999.4, 1000.05)); h.axes("*t*_C / °C", "density / kg m^{−3}", y0=999.4); h.curve(rho, 0, 12); h.vline(4, 999.4, rho(4)); f.dot(h.at(4, rho(4)), color=RED)
    for t in (4, 8, 12): h.xtick(t, str(t))
    for y in (999.6, 999.8, 1000): h.ytick(y, f"{y:.1f}", size=15)


@fig
def lake(f):
    fillr(f, 0, 0, 340, 130, WATER); rect(f, 0, 130, 340, 24, "#ffffff"); f.ground(P(0, 0), P(340, 0)); f.seg(P(0, 0), P(0, 180), w=2.4); f.seg(P(340, 0), P(340, 180), w=2.4)
    for y, s in ((167, "cold air, below 0 °C"), (142, "ice"), (118, "water, 0 °C"), (68, "2 °C"), (16, "4 °C, the densest water")): f.tex(P(170, y), s, size=16)


# ---------------------------------------------------------------- 10.5 to 10.7 heat, calorimetry, change of state
@fig
def calorimeter(f):
    rect(f, -90, -14, 180, 150, "#d7ccc8"); fillr(f, -72, 4, 144, 132, "#fff8e1"); fillr(f, -44, 22, 88, 72, WATER); f.seg(P(-44, 94), P(44, 94), color=BLUE); f.path([P(-44, 130), P(-44, 22), P(44, 22), P(44, 130)], color="#bf6b3a", w=4); rect(f, -90, 136, 180, 12, "#d7ccc8")
    f.ball(P(-18, 38), 14, fill=STEEL); f.path([P(26, 180), P(26, 36)], color="#bf6b3a", w=2.4); f.path([P(12, 36), P(40, 36)], color="#bf6b3a", w=2.4); rect(f, -3, 50, 8, 146, "#ffffff"); fillr(f, 0, 52, 2, 90, RED); f.ball(P(1, 50), 6, fill=RED)
    for p, q, s in ((P(1, 176), P(118, 176), "thermometer"), (P(26, 158), P(118, 154), "stirrer"), (P(82, 142), P(118, 130), "lid"), (P(44, 108), P(118, 104), "copper vessel"), (P(34, 76), P(118, 78), "water"), (P(58, 50), P(118, 52), "wool or foam"), (P(-6, 34), P(118, 24), "hot metal ball")): f.seg(p, q, color=GREY, w=1.3); f.tex(add(q, (6, 0)), s, anchor="start", size=16)


@fig
def heating_curve(f):
    si, sw, ss, Lf, Lv = 2.1, 4.186, 2.0, 333, 2260; q = [0, si * 40]; q.append(q[-1] + Lf); q.append(q[-1] + sw * 100); q.append(q[-1] + Lv); q.append(q[-1] + ss * 40); t = [-40, 0, 0, 100, 100, 140]
    g = Graph(f, P(0, 0), 470, 200, (0, 3300), (-40, 150)); g.axes("heat / kJ", "*t*_C / °C", y0=-40); f.path([g.at(a, b) for a, b in zip(q, t)], color=RED, w=3); g.hline(0, 0, q[1]); g.hline(100, 0, q[3])
    for y, s in ((0, "0"), (100, "100"), (-40, "−40")): g.ytick(y, s)
    for x in (1000, 2000, 3000): g.xtick(x, str(x))
    f.tex(add(g.at((q[1] + q[2]) / 2, 0), (30, -16)), "melting, 333 kJ", size=15, anchor="start"); f.seg(add(g.at((q[1] + q[2]) / 2, 0), (28, -13)), add(g.at((q[1] + q[2]) / 2, 0), (4, -2)), color=GREY, w=1.3); f.tex(add(g.at(640, 50), (10, -4)), "water, 419 kJ", size=15, anchor="start"); f.tex(add(g.at((q[3] + q[4]) / 2, 100), (0, 14)), "boiling, 2260 kJ", size=15); close(q[3] - q[2], 418.6, "heating water", 1e-6)


@fig
def phases(f):
    f.fill([P(0, 0), P(70, 60), P(52, 200), P(0, 200)], ICE); f.fill([P(70, 60), P(52, 200), P(230, 200), P(200, 150)] + [P(140, 95)], WATER)
    for ps in (smooth([P(0, 14), P(40, 34), P(70, 60)]), smooth([P(70, 60), P(140, 95), P(200, 150)]), [P(70, 60), P(52, 200)]): f.path(ps, color=INK)
    f.arrow(P(0, 0), P(262, 0), w=1.8, head=9); f.arrow(P(0, 0), P(0, 216), w=1.8, head=9); f.tex(P(268, 0), "*t*_C / °C", anchor="start", size=16); f.tex(P(0, 230), "*P* / atm", size=16)
    f.tex(P(28, 160), "ice", size=16); f.tex(P(120, 174), "water", size=16); f.tex(P(140, 22), "vapour", size=16); f.dot(P(70, 60)); f.dot(P(200, 150))
    y1 = 115; xm = 70 - 18 * (y1 - 60) / 140
    for x, y, s in ((70, 60, "0.01"), (200, 150, "374")): f.seg(P(x, 0), P(x, y), color=GREY, dash="5 4", w=1.3); f.tex(P(x, -17), s, size=15)
    for x, y, s in ((70, 60, "0.006"), (200, 150, "218"), (xm, 115, "1")): f.seg(P(0, y), P(x, y), color=GREY, dash="5 4", w=1.3); f.tex(P(-9, y), s, anchor="end", size=15)
    f.tex(P(82, 50), "triple point", anchor="start", size=14); f.tex(P(130, -44), "(a) water", size=16)
    X = 400; f.fill([P(X, 0), P(X + 90, 100), P(X + 112, 200), P(X, 200)], ICE); f.fill([P(X + 90, 100), P(X + 112, 200), P(X + 225, 200), P(X + 190, 160), P(X + 140, 125)], WATER)
    for ps in (smooth([P(X, 14), P(X + 50, 50), P(X + 90, 100)]), smooth([P(X + 90, 100), P(X + 140, 125), P(X + 190, 160)]), [P(X + 90, 100), P(X + 112, 200)]): f.path(ps, color=INK)
    f.arrow(P(X, 0), P(X + 250, 0), w=1.8, head=9); f.arrow(P(X, 0), P(X, 216), w=1.8, head=9); f.tex(P(X + 256, 0), "*t*_C / °C", anchor="start", size=16); f.tex(P(X, 230), "*P* / atm", size=16)
    f.tex(P(X + 40, 130), "solid", size=16); f.tex(P(X + 154, 182), "liquid", size=16); f.tex(P(X + 150, 60), "vapour", size=16); f.dot(P(X + 90, 100)); f.dot(P(X + 190, 160))
    for x, y, s, l in ((90, 100, "−56.6", "5.1"), (190, 160, "31.1", "73"), (50, 50, "−78.5", "1")): f.seg(P(X + x, 0), P(X + x, y), color=GREY, dash="5 4", w=1.3); f.tex(P(X + x - (4 if x == 50 else 0) + (6 if x == 90 else 0), -17), s, size=14); f.seg(P(X, y), P(X + x, y), color=GREY, dash="5 4", w=1.3); f.tex(P(X - 9, y), l, anchor="end", size=15)
    f.tex(P(X + 125, -44), "(b) carbon dioxide", size=16)


@fig
def regelation(f):
    rect(f, 0, 0, 220, 70, ICE); rect(f, -14, -70, 40, 70, BROWN); rect(f, 194, -70, 40, 70, BROWN); f.seg(P(110, 46), P(110, 70), color="#90caf9", w=3); f.ball(P(110, 42), 4, fill=INK); f.seg(P(110, 40), P(110, -36), color=INK, w=2, dash="4 3"); rect(f, 92, -66, 36, 30, STEEL)
    f.tex(P(12, 86), "ice", anchor="start", size=16); f.seg(P(114, 42), P(250, 42), color=GREY, w=1.3); f.tex(P(256, 42), "wire, seen end-on", anchor="start", size=16); f.seg(P(112, 62), P(250, 66), color=GREY, w=1.3); f.tex(P(256, 68), "frozen again above it", anchor="start", size=16); f.tex(P(138, -52), "load", anchor="start", size=16)


@fig
def flask(f):
    c = P(0, 60)
    f.fill(arc(c, 54, 25, 155, 40), STEAM); f.fill(arc(c, 54, 155, 385, 60), WATER); y = c[1] + 54 * sin(25); f.seg(P(-54 * cos(25), y), P(54 * cos(25), y), color=BLUE)
    neck = 14.5; f.path([P(-neck, -58)] + [p for p in arc(c, 56, 255, -75, 80)] + [P(neck, -58)], color=GLASS, w=3); fillr(f, -13, -58, 26, 66, WATER); rect(f, -15, -74, 30, 22, BROWN)
    for x, y0, r in ((-22, 40, 5), (10, 30, 4), (24, 58, 6), (-6, 64, 5), (-34, 62, 4)): f.ball(P(x, y0), r, fill="#ffffff", color=BLUE)
    for x in (-34, -12, 12, 34): f.arrow(P(x, 178), P(x, 128), color=BLUE, w=2.2)
    f.tex(P(50, 156), "ice-cold water poured on", anchor="start", size=16); f.seg(P(26, 100), P(84, 106), color=GREY, w=1.3); f.tex(P(90, 106), "vapour condenses, *P* falls", anchor="start", size=16); f.seg(P(40, 52), P(84, 54), color=GREY, w=1.3); f.tex(P(90, 54), "water at 80 °C boils again", anchor="start", size=16); f.tex(P(24, -64), "cork", anchor="start", size=16)


# ---------------------------------------------------------------- 10.8 heat transfer
@fig
def bar(f):
    rect(f, -60, 80, 60, 90, HOT); rect(f, 260, 80, 60, 90, COLD); rect(f, 0, 108, 260, 34, STEEL); f.tex(P(-30, 125), "*T*_1"); f.tex(P(290, 125), "*T*_2"); f.arrow(P(90, 125), P(150, 125), color=RED); f.tex(P(164, 125), "*H*", color=RED); f.dim(P(0, 156), P(260, 156), "*L*", off=14); f.tex(P(30, 125), "*A*")
    g = Graph(f, P(0, -50), 260, 90, (0, 1), (0, 100)); g.axes("*x*", "*T*"); f.path([g.at(0, 85), g.at(1, 25)], color=RED, w=3); f.tex(add(g.at(0, 85), (-10, 0)), "*T*_1", anchor="end"); g.hline(25, 0, 1); f.tex(add(g.at(0, 25), (-10, 0)), "*T*_2", anchor="end"); g.vline(1, 0, 25)


@fig
def rods(f):
    k1, k2 = 50.2 * 2 / 15, 385 * 1 / 10; T = 300 * k1 / (k1 + k2); close(T, 44.4, "junction", .05)
    rect(f, -60, 80, 60, 80, HOT); rect(f, 0, 100, 180, 40, STEEL); rect(f, 180, 110, 120, 20, COPPER); rect(f, 300, 80, 60, 80, COLD); f.tex(P(-30, 120), "300 °C", size=15); f.tex(P(330, 120), "0 °C", size=15); f.tex(P(90, 120), "steel", size=16); f.tex(P(240, 120), "copper", size=15); f.dim(P(0, 154), P(180, 154), "15.0 cm", off=14); f.dim(P(180, 154), P(300, 154), "10.0 cm", off=14)
    g = Graph(f, P(0, -60), 300, 100, (0, 25), (0, 300)); g.axes("*x* / cm", "*t*_C / °C"); f.path([g.at(0, 300), g.at(15, T), g.at(25, 0)], color=RED, w=3); g.ytick(300, "300"); g.hline(T, 0, 15); f.tex(add(g.at(0, T), (-9, 0)), "44.4", anchor="end", size=16); g.xtick(15, "15"); g.xtick(25, "25"); g.vline(15, 0, T)


@fig
def breeze(f):
    for x0, day in ((0, True), (300, False)):
        f.fill([P(x0, 0), P(x0 + 130, 0), P(x0 + 130, 34), P(x0, 34)], WATER); f.seg(P(x0, 34), P(x0 + 130, 34), color=BLUE); f.fill([P(x0 + 130, 0), P(x0 + 250, 0), P(x0 + 250, 52), P(x0 + 160, 48), P(x0 + 130, 34)], "#d7ccc8"); f.tex(P(x0 + 65, 14), "sea", size=16); f.tex(P(x0 + 200, 20), "land", size=16)
        s = 1 if day else -1; c = P(x0 + 125, 108); f.arrow(P(c[0] - 50 * s, 68), P(c[0] + 50 * s, 68), color=BLUE); f.arrow(P(c[0] + 50 * s, 148), P(c[0] - 50 * s, 148), color=GREY); f.arrow(P(c[0] + 76 * s, 78), P(c[0] + 76 * s, 138), color=RED); f.arrow(P(c[0] - 76 * s, 138), P(c[0] - 76 * s, 78), color=GREY)
        f.tex(P(c[0], 84), "sea breeze" if day else "land breeze", size=15, color=BLUE); f.tex(P(c[0] + 70 * s, 166), "warm air rises", size=14, color=RED); f.tex(P(c[0], -20), "(a) day: the land is warmer" if day else "(b) night: the sea is warmer", size=15)


@fig
def thermos(f):
    rect(f, -62, -16, 124, 206, "#d7ccc8"); fillr(f, -46, 0, 92, 190, "#ffffff"); f.path([P(-16, 184), P(-16, 172), P(-44, 150), P(-44, 6), P(44, 6), P(44, 150), P(16, 172), P(16, 184)], color=GLASS, w=3.4); f.path([P(-16, 184), P(-10, 172), P(-30, 146), P(-30, 20), P(30, 20), P(30, 146), P(10, 172), P(16, 184)], color=GLASS, w=3.4); f.fill([P(-28, 22), P(28, 22), P(28, 126), P(-28, 126)], "#ffccbc"); f.seg(P(-28, 126), P(28, 126), color=RED); rect(f, -12, 174, 24, 26, BROWN); rect(f, -12, -1, 24, 7, BROWN)
    for p, q, s in ((P(0, 190), P(84, 190), "stopper"), (P(37, 130), P(84, 146), "empty space (vacuum)"), (P(30, 100), P(84, 106), "shiny, silvered walls"), (P(10, 70), P(84, 66), "hot milk"), (P(6, 2), P(84, 6), "cork support")): f.seg(p, q, color=GREY, w=1.3); f.tex(add(q, (6, 0)), s, anchor="start", size=16)


def planck(l, T): return 0 if l < .05 else 1 / l ** 5 / (math.exp(14387.8 / (l * T)) - 1)
def peak(T): return max(range(100, 6000), key=lambda i: planck(i / 1000, T)) / 1000
@fig
def blackbody(f):
    top = planck(peak(2000), 2000) * 1.08; g = Graph(f, P(0, 0), 400, 220, (0, 5), (0, top)); g.axes("*λ* / µm", "energy for each m^2 and each µm of wavelength"); lab = {2000: (.34, 0), 1700: (-.18, 13), 1400: (-.05, 12)}
    for T, col in ((2000, RED), (1700, ORANGE), (1400, PURPLE)):
        lm = peak(T); close(lm * T, 2898, "Wien", 3); g.curve(lambda l: planck(l, T), .06, 5, color=col, n=200); g.vline(lm, 0, planck(lm, T)); f.tex(add(g.at(lm + lab[T][0], planck(lm, T)), (0, lab[T][1])), f"{T} K", color=col, anchor="start", size=15)
    for x in (1, 2, 3, 4, 5): g.xtick(x, str(x))


@fig
def cooling(f):
    k = .12; g = Graph(f, P(0, 0), 190, 160, (0, 20), (0, 60)); g.axes("*t*", "*T* − *T*_0"); g.curve(lambda t: 50 * math.exp(-k * t), 0, 20, color=RED); f.tex(P(100, -40), "(a)", size=16)
    h = Graph(f, P(300, 0), 190, 160, (0, 20), (0, 4.6)); h.axes("*t*", "ln (*T* − *T*_0)"); h.curve(lambda t: math.log(50) - k * t, 0, 20, color=RED); f.tex(P(400, -40), "(b)", size=16); f.tex(add(h.at(10, 2.7), (20, 24)), "slope −*K*", anchor="start", size=16); close(slope(lambda t: math.log(50 * math.exp(-k * t)), 5), -k, "slope", 1e-4)


# ---------------------------------------------------------------- going further
@fig
def bimetal(f):
    rect(f, 0, 150, 220, 12, BRASS); rect(f, 0, 138, 220, 12, STEEL); f.tex(P(-10, 160), "brass", anchor="end", size=16); f.tex(P(-10, 140), "steel", anchor="end", size=16); f.tex(P(236, 150), "cold", anchor="start", size=16)
    c = P(110, -130); R, d = 200, 12; a = math.degrees(110 / R); outer = lambda r1, r2: arc(c, r2, 90 + a, 90 - a) + arc(c, r1, 90 - a, 90 + a); f.poly(outer(R + 0, R + d), fill=BRASS); f.poly(outer(R - d, R), fill=STEEL)
    for s in (1, -1): f.seg(c, along(c, 90 + a * s, R), color=GREY, dash="5 4", w=1.4)
    f.dot(c); f.tex(add(along(c, 90 - a, 100), (16, -4)), "*R*"); f.tex(P(236, 40), "hot: brass outside", anchor="start", size=16); m1 = 2 * d2r(a) * (R + d / 2); m2 = 2 * d2r(a) * (R - d / 2); close((m1 - m2) / 220, d / R, "difference of the lengths", 1e-9)


@fig
def two_ways(f):
    rect(f, -46, 110, 46, 70, HOT); rect(f, 0, 130, 100, 30, STEEL); rect(f, 100, 130, 130, 30, BRASS); rect(f, 230, 110, 46, 70, COLD); f.tex(P(50, 145), "*R*_1"); f.tex(P(165, 145), "*R*_2"); f.arrow(P(20, 118), P(210, 118), color=RED, w=2.2); f.tex(P(115, 104), "the same *H*", color=RED, size=16); f.tex(P(115, 196), "(a) in series", size=16)
    rect(f, -46, -40, 46, 90, HOT); rect(f, 0, 14, 230, 26, STEEL); rect(f, 0, -30, 230, 26, BRASS); rect(f, 230, -40, 46, 90, COLD); f.tex(P(165, 27), "*R*_1"); f.tex(P(165, -17), "*R*_2"); f.arrow(P(30, 27), P(80, 27), color=RED, w=2.2); f.tex(P(98, 27), "*H*_1", color=RED); f.arrow(P(30, -17), P(80, -17), color=RED, w=2.2); f.tex(P(98, -17), "*H*_2", color=RED); f.tex(P(115, -58), "(b) in parallel", size=16)
    for y in (145, 5): f.tex(P(-23, y), "*T*_1", size=16); f.tex(P(253, y), "*T*_2", size=16)


@fig
def pond(f):
    fillr(f, 0, 0, 260, 90, WATER); rect(f, 0, 90, 260, 46, ICE); f.fill([P(0, 82), P(260, 82), P(260, 90), P(0, 90)], "#ffffff"); f.seg(P(0, 82), P(260, 82), color=BLUE, dash="5 4", w=1.6); f.dim(P(40, 90), P(40, 136), "*x*", off=13); f.dim(P(274, 82), P(274, 90), "", off=0); f.tex(P(282, 86), "*dx*", anchor="start"); f.arrow(P(130, 96), P(130, 132), color=RED); f.tex(P(144, 112), "*H*", color=RED, anchor="start"); f.tex(P(130, 154), "air at −*θ*", size=16); f.tex(P(206, 112), "ice", size=16); f.tex(P(130, 40), "water at 0 °C", size=16); f.seg(P(0, 0), P(0, 165), w=2.4); f.seg(P(260, 0), P(260, 165), w=2.4); f.ground(P(0, 0), P(260, 0))


@fig
def enclosure(f):
    c = P(0, 0); f.fill(arc(c, 118, 0, 360, 80), "#ffab91"); f.fill(arc(c, 100, 0, 360, 80), "#fff3e0"); f.circle(c, 100, color=INK, w=2.4); f.circle(c, 118, color=INK, w=2.4); f.ball(P(-38, 0), 22, fill="#37474f"); f.ball(P(38, 0), 22, fill="#eceff1"); f.tex(P(-38, -36), "dull black", size=15); f.tex(P(38, 36), "shiny", size=15)
    wavy(f, P(-92, 28), P(-60, 12)); wavy(f, P(-60, -12), P(-90, -34), color=ORANGE); wavy(f, P(90, 22), P(61, 8), amp=2.5); wavy(f, P(60, -10), P(88, -26), color=ORANGE, amp=2.5); f.tex(P(0, 74), "all at *T*", size=16)


# ---------------------------------------------------------------- practice
@fig
def scale_ab(f):
    g = Graph(f, P(0, 0), 220, 200, (0, 110), (0, 200)); g.axes("*t*_B / °B", "*t*_A / °A"); fn = lambda b: 30 + 1.5 * b; f.path([g.at(0, 30), g.at(100, 180)], color=BLUE, w=3); close(fn(100), 180, "upper"); g.ytick(30, "30"); g.ytick(180, "180"); g.hline(180, 0, 100); g.vline(100, 0, 180); g.xtick(100, "100"); f.dot(g.at(0, 30)); f.dot(g.at(100, 180))


@fig
def ice_heating(f):
    g = Graph(f, P(0, 0), 300, 170, (0, 10), (0, 130)); g.axes("time", "*t*_C / °C"); pts = {"A": (0, 0), "B": (2.2, 0), "C": (4.6, 100), "D": (8.4, 100), "E": (9.6, 125)}; f.path([g.at(*p) for p in pts.values()], color=RED, w=3.2); g.ytick(100, "100"); g.hline(100, 0, 4.6)
    for k, d in (("A", (-12, -12)), ("B", (0, -15)), ("C", (-4, 14)), ("D", (6, -15)), ("E", (12, 4))): f.dot(g.at(*pts[k])); f.tex(add(g.at(*pts[k]), d), k, bold=True, size=16)


@fig
def two_strips(f):
    k = 9; rect(f, 0, 40, 30 * k, 20, STEEL); rect(f, 0, 0, 20 * k, 20, BRASS); f.tex(P(135, 50), "iron", size=16); f.tex(P(90, 10), "brass", size=16); f.seg(P(0, -20), P(0, 80), w=3); f.seg(P(20 * k, -30), P(20 * k, 40), color=GREY, dash="5 4", w=1.4); f.seg(P(30 * k, -30), P(30 * k, 40), color=GREY, dash="5 4", w=1.4); f.dim(P(20 * k, -20), P(30 * k, -20), "10 cm", off=-14); close(30 * 1.2, 20 * 1.8, "equal growth")


@fig
def buckled(f):
    f.seg(P(0, 0), P(360, 0), color=GREY, dash="6 5", w=1.8); f.path([P(0, 0), P(180, 56), P(360, 0)], color=INK, w=5); f.dim(P(180, 0), P(180, 54), "*x*", off=12); f.dim(P(0, -18), P(360, -18), "10 m", off=-14); f.ball(P(0, 0), 6, fill=INK); f.ball(P(360, 0), 6, fill=INK); close(math.sqrt((5 * (1 + 1.2e-5 * 20)) ** 2 - 25), .11, "x in metres", .001)


@fig
def wall_layers(f):
    close(80 / 20, 20 / 5, 'thickness to scale', 1e-9); Rb, Ri = .20 / .8, .05 / .04; T1, T2 = 40, 25; Tm = T1 - (T1 - T2) * Rb / (Rb + Ri); close(Tm, 37.5, "between the layers", 1e-9)
    rect(f, 0, 0, 80, 140, "#ffccbc"); rect(f, 80, 0, 20, 140, "#fff9c4"); f.tex(P(40, 156), "brick", size=16); f.tex(P(100, 156), "foam", anchor="middle", size=16); f.dim(P(0, -14), P(80, -14), "20 cm", off=-14); f.dim(P(80, -14), P(100, -14), "", off=0); f.tex(P(90, -30), "5 cm", anchor="start", size=16); y = lambda T: 20 + (T - 25) * 6.5; f.path([P(0, y(40)), P(80, y(Tm)), P(100, y(25))], color=RED, w=3); f.tex(P(-10, y(40)), "40 °C", anchor="end", size=16); f.tex(P(110, y(25)), "25 °C", anchor="start", size=16); f.dot(P(80, y(Tm)))


@fig
def star(f):
    c = P(0, 0)
    for a, T, col in ((180, "100 °C", HOT), (60, "0 °C", COLD), (-60, "0 °C", COLD)):
        q = along(c, a, 120); n = mul(unit(a + 90), 9); f.poly([add(c, n), add(q, n), sub2(q, n), sub2(c, n)], fill=STEEL); f.ball(along(c, a, 142), 24, fill=col); f.tex(along(c, a, 142), T, size=14)
    f.ball(c, 11, fill="#ffffff"); f.tex(P(18, 0), "O", bold=True, anchor="start", size=16)
def sub2(p, q): return add(p, mul(q, -1))


# ---------------------------------------------------------------- tests
@fig
def test_heating(f):
    q, t = [0, 15, 75, 105], [20, 80, 80, 140]; close(15e3 / (.5 * 60), 500, "solid"); g = Graph(f, P(0, 0), 330, 180, (0, 110), (0, 150)); g.axes("heat / kJ", "*t*_C / °C"); f.path([g.at(a, b) for a, b in zip(q, t)], color=RED, w=3.2)
    for x in (15, 75, 105): g.xtick(x, str(x)); g.vline(x, 0, t[q.index(x)])
    for y in (20, 80, 140): g.ytick(y, str(y))
    g.hline(80, 0, 15); g.hline(140, 0, 105)


@fig
def test_junction(f):
    c = P(0, 0)
    for a, T, col in ((180, "100 °C", HOT), (60, "20 °C", COLD), (-60, "0 °C", COLD)):
        q = along(c, a, 120); n = mul(unit(a + 90), 9); f.poly([add(c, n), add(q, n), sub2(q, n), sub2(c, n)], fill=COPPER); f.ball(along(c, a, 142), 24, fill=col); f.tex(along(c, a, 142), T, size=14)
    f.ball(c, 11, fill="#ffffff"); f.tex(P(18, 0), "J", bold=True, anchor="start", size=16); close((100 + 20 + 0) / 3, 40, "junction")


@fig
def test_peaks(f):
    A, B = 2898 / 1.0, 2898 / 1.5; g = Graph(f, P(0, 0), 360, 200, (0, 4), (0, planck(1.0, A) * 1.1)); g.axes("*λ* / µm", "energy per µm"); close(peak(A), 1.0, "A", .002); close(peak(B), 1.5, "B", .002)
    g.curve(lambda l: planck(l, A), .06, 4, color=RED, n=200); g.curve(lambda l: planck(l, B), .06, 4, color=BLUE, n=200); g.vline(1.0, 0, planck(1.0, A)); g.vline(1.5, 0, planck(1.5, B)); f.tex(add(g.at(1.0, planck(1.0, A)), (50, 0)), "A", color=RED, bold=True); f.tex(add(g.at(1.72, planck(1.72, B)), (0, 14)), "B", color=BLUE, bold=True)
    for x, s in ((1, "1.0"), (1.5, "1.5"), (2, "2.0"), (3, "3.0"), (4, "4.0")): g.xtick(x, s)


@fig
def test_slab(f):
    rect(f, 0, 0, 60, 120, STEEL); rect(f, 60, 0, 120, 120, COPPER); f.tex(P(30, 60), "*K*"); f.tex(P(120, 60), "4*K*"); f.dim(P(0, -14), P(60, -14), "*d*", off=-14); f.dim(P(60, -14), P(180, -14), "2*d*", off=-14); f.tex(P(-10, 60), "40 °C", anchor="end", size=16); f.tex(P(190, 60), "10 °C", anchor="start", size=16); f.tex(P(60, 136), "*T*", size=17); close(40 - 30 * 1 / (1 + 2 / 4), 20, "T")


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_10: {len(FIGS)} figures ok")
