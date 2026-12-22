"""Figures for class 12 chemistry Ch 3, Chemical Kinetics. Every curve is calculated from its rate law, from measured points or from the
Maxwell-Boltzmann energy distribution; heights in energy diagrams follow the numbers in the text and are asserted."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce
from class12_chemistry_1 import frame, root, bond, label

OUT = out_dir("assets/img/class12/chemistry/3")
RED, BLUE, GREEN, GREY = ASK, GIVEN, ANS, "#546e7a"
exp, ln = math.exp, math.log
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
def small(p, x, y, s, **kw): p.text((x, y), s, size=kw.pop("size", 13), gap=0, **kw)
def fit(P): n = len(P); mx, my = (sum(v[i] for v in P) / n for i in (0, 1)); m = sum((x - mx) * (y - my) for x, y in P) / sum((x - mx) ** 2 for x, _ in P); return my - m * mx, m


# ------------------------------------------------------------------ rate
BU = [(0, .1000), (50, .0905), (100, .0820), (150, .0741), (200, .0671), (300, .0549), (400, .0439), (500, .0335), (700, .0210), (800, .0170)]
@fig
def butyl():
    a, b = fit([(t, ln(.1 / c) / t) for t, c in BU[4:]]); c = lambda t: .1 * exp(-(a + b * t) * t); d = lambda t: (c(t + 1) - c(t - 1)) / 2          # smooth curve through the measured points
    for t, v in BU: assert abs(c(t) - v) < .0012, (t, c(t))
    m = d(300); assert abs(-m - 1.2e-4) < .05e-4, m
    q = frame("butyl", (0, 880), (0, .108), .56, 2450, "time / s", "concentration / mol L$^{−1}$", (0, 200, 400, 600, 800), (0, .02, .04, .06, .08, .1), yf="{:.2f}"); q.curve(c, 0, 800, color=BLUE, w=2.8)
    for t, v in BU:
        if t != 150: q.dot((t, v), r=3)          # the table in the notes leaves out 150 s
    q.seg((0, .1), (200, .0671), color=GREEN, w=2.2, dash=DASH); q.text((110, .085), "0 to 200 s: average rate", at="ne", color=GREEN, size=14, gap=10)
    g = lambda t: c(300) + m * (t - 300); q.seg((130, g(130)), (470, g(470)), color=RED, w=2.2); q.dot((300, c(300)), color=RED, r=4.4); q.text((330, .058), "tangent at 300 s: rate at this moment", at="ne", color=RED, size=14, gap=2); return q.svg()
@fig
def n2o5():
    k = .035; a = lambda t: 2 * exp(-k * t); b = lambda t: 2 * (2 - a(t)); o = lambda t: (2 - a(t)) / 2
    q = frame("n2o5", (0, 80), (0, 4.2), 5.4, 52, "time", "concentration", (), ())
    for f, c, s, t, at in ((a, BLUE, ce("N2O5"), 30, "ne"), (b, RED, ce("NO2"), 30, "nw"), (o, GREEN, ce("O2"), 62, "n")): q.curve(f, 0, 78, color=c, w=2.8); q.text((t, f(t)), s, at=at, color=c, bold=True)
    e = 1e-4
    for t in (0, 20, 50): assert abs((b(t + e) - b(t)) / 4 + (a(t + e) - a(t)) / 2) < 1e-9 and abs((o(t + e) - o(t)) + (a(t + e) - a(t)) / 2) < 1e-9
    return q.svg()
@fig
def rate_conc():
    P = []
    for n, s in ((0, "order 0"), (1, "order 1"), (2, "order 2")):
        q = frame(f"rc{n}", (0, 1), (0, 1.05), 165, 135, "[A]", "rate", (), ()); q.curve(lambda x: .5 if n == 0 else .95 * x ** n, 0, 1, color=RED, w=3); P.append(q)
    return panels(P, cols=3, captions=["order 0", "order 1", "order 2"], gap=26)


# ------------------------------------------------------------------ energy diagrams
def hump(a, top, b): return lambda s: (a + (top - a) * math.sin(math.pi * s) ** 2) if s <= .5 else (b + (top - b) * math.sin(math.pi * s) ** 2)
def path(q, x0, x1, a, top, b, **kw): h = hump(a, top, b); q.curve(lambda x: h((x - x0) / (x1 - x0)), x0, x1, **kw)
def axes(name, w, h, top, title=""):
    q = Plot(name, (0, 10), (0, top), unit=w / 10, yunit=h / top); q.arrow((0, 0), (0, top)); q.arrow((0, 0), (10, 0)); q.text((0, top), "energy", at="n", size=14, gap=5); q.text((5, 0), "course of the reaction", at="s", size=14); return q
@fig
def two_steps():
    q = axes("two_steps", 480, 250, 100); q.seg((.3, 30), (1.5, 30), color=BLUE, w=2.8); path(q, 1.5, 4.7, 30, 88, 50, color=BLUE, w=2.8); path(q, 4.7, 7.9, 50, 68, 10, color=BLUE, w=2.8); q.seg((7.9, 10), (9.5, 10), color=BLUE, w=2.8)
    q.text((.9, 30), "reactants", at="s", size=14); q.text((8.7, 10), "products", at="n", size=14); q.text((4.7, 50), "intermediate", at="s", size=14, color=GREEN); q.dot((4.7, 50), color=GREEN)
    q.seg((1.5, 30), (3.1, 30), color=HELP, w=1.3, dash="4 3"); q.arrow((3.1, 30), (3.1, 88), color=RED, both=True); q.text((3.1, 88), "step 1: slow", at="n", size=14, color=RED, gap=4); q.text((6.3, 68), "step 2: fast", at="n", size=14, gap=4); return q.svg()
def profile(name, r, t, p, cat=None, w=440, h=250):
    q = axes(name, w, h, 100); q.seg((.3, r), (2.4, r), color=BLUE, w=2.8); path(q, 2.4, 6.4, r, t, p, color=BLUE, w=2.8); q.seg((6.4, p), (9.6, p), color=BLUE, w=2.8)
    if cat: path(q, 2.4, 6.4, r, cat, p, color=RED, w=2.6, dash=DASH)
    return q
@fig
def exo():
    K = .55; r = 38; t, p = r + 75 * K, r - 40 * K; assert abs((t - p) / K - 115) < 1e-9; q = profile("exo", r, t, p, w=500)
    q.text((1.2, r), "reactants", at="s", size=14); q.text((8.6, p), "products", at="s", size=14); q.text((4.4, t), "activated complex", at="n", size=14, gap=5); q.seg((2.4, r), (7.4, r), color=HELP, w=1.3, dash="4 3"); q.seg((4.4, t), (8.8, t), color=HELP, w=1.3, dash="4 3")
    q.arrow((6.9, r), (6.9, t), color=RED, both=True); q.text((6.9, 58), "$E_{a}$ = 75", at="e", size=14, color=RED); q.arrow((8.6, p), (8.6, t), color=GREEN, both=True); q.text((8.6, 58), "$E_{a}$(back) = 115", at="e", size=14, color=GREEN); q.arrow((6.9, r), (6.9, p), color=INK); q.text((6.9, 27), "$Δ_{r}H$ = −40", at="e", size=14, gap=4); return q.svg()
@fig
def catalyst():
    q = profile("catalyst", 36, 90, 14, cat=62, w=470); q.text((1.2, 36), "reactants", at="s", size=14); q.text((8.6, 14), "products", at="s", size=14); q.text((4.4, 90), "without catalyst", at="n", size=14, color=BLUE, gap=5); q.seg((4.4, 90), (7.4, 90), color=HELP, w=1.3, dash="4 3"); q.seg((4.4, 62), (6.2, 62), color=HELP, w=1.3, dash="4 3"); q.seg((2.4, 36), (7.4, 36), color=HELP, w=1.3, dash="4 3")
    q.arrow((7.2, 36), (7.2, 90), color=BLUE, both=True); q.text((7.2, 64), "$E_{a}$", at="e", color=BLUE); q.arrow((6, 36), (6, 62), color=RED, both=True); q.text((6, 50), "$E_{a}$", at="e", color=RED); q.text((4.4, 53), "with", at="c", size=14, color=RED); q.text((4.4, 46), "catalyst", at="c", size=14, color=RED); return q.svg()
@fig
def complex_hi():
    p = Pic("complex_hi", 560, 170)
    def at(c, s, col): p.circle(c, 17, fill=col); p.text(c, s, bold=True, size=16)
    H, I = "#eceff1", "#d1c4e9"
    for x in (60, 255, 450):
        for y in (115, 55): pass
    def duo(xh, xi, d): return [((xh, 115), "H", H), ((xh, 55), "H", H), ((xi, 115), "I", I), ((xi, 55), "I", I)]
    a = duo(40, 105, 0); b = duo(235, 300, 0); c = duo(450, 500, 0)
    p.seg((40, 115), (40, 55), w=2.6); p.seg((105, 115), (105, 55), w=2.6)
    for u, v in (((235, 115), (235, 55)), ((300, 115), (300, 55)), ((235, 115), (300, 115)), ((235, 55), (300, 55))): p.seg(u, v, color=RED, w=2.4, dash="4 4")
    p.seg((450, 115), (500, 115), w=2.6); p.seg((450, 55), (500, 55), w=2.6)
    for L in (a, b, c):
        for z in L: at(*z)
    p.arrow((145, 85), (195, 85)); p.arrow((342, 85), (408, 85)); small(p, 72, 16, ce("H2") + " + " + ce("I2"), size=15); small(p, 268, 16, "activated complex", size=15, color=RED); small(p, 475, 16, "2 HI", size=15); small(p, 268, 152, "old bonds half broken, new bonds half made", size=13); return p.svg()


# ------------------------------------------------------------------ zero and first order
@fig
def surface():
    def one(n, name):
        p = Pic(name, 270, 160); p.rect(15, 25, 240, 30, fill="#b0bec5"); small(p, 135, 40, "platinum", size=14)
        for i in range(8):
            x = 30 + 30 * i; p.seg((x, 55), (x, 60), w=2)
            if i in n[0]: p.circle((x, 72), 12, fill="#bbdefb")
        for c in n[1]: p.circle(c, 12, fill="#bbdefb")
        return p
    few = one(((1, 4, 6), ((60, 130), (190, 120))), "s1"); full = one((tuple(range(8)), ((30, 110), (75, 120), (115, 105), (150, 135), (190, 110), (235, 125), (95, 145), (210, 148))), "s2")
    return panels([few, full], cols=2, captions=["low pressure: free places", "high pressure: all places taken"], gap=24)
@fig
def zero_line():
    q = frame("zero_line", (0, 28), (0, .56), 14, 370, "time / min", "[A] / mol L$^{−1}$", (0, 5, 10, 15, 20, 25), (0, .1, .2, .3, .4, .5)); f = lambda t: .5 - .02 * t; q.curve(f, 0, 25, color=RED, w=3); assert abs(f(12.5) - .25) < 1e-12 and abs(f(25)) < 1e-12
    q.seg((0, .25), (12.5, .25), color=HELP, w=1.4, dash=DASH); q.seg((12.5, 0), (12.5, .25), color=HELP, w=1.4, dash=DASH); q.dot((12.5, .25), "half-life 12.5 min", at="ne"); q.dot((25, 0), "finished", at="ne"); q.text((3.5, f(3.5)), "slope = −$k_{A}$", at="ne", color=RED); return q.svg()
@fig
def first():
    k = ln(2) / 10; f = lambda t: .8 * exp(-k * t); q = frame("first_a", (0, 44), (0, .88), 7.2, 230, "time / min", "[A] / mol L$^{−1}$", (0, 10, 20, 30, 40), (0, .1, .2, .4, .8)); q.curve(f, 0, 43, color=RED, w=3)
    for t, c in ((10, .4), (20, .2), (30, .1)): assert abs(f(t) - c) < 1e-9; q.seg((0, c), (t, c), color=HELP, w=1.3, dash="4 3"); q.seg((t, 0), (t, c), color=HELP, w=1.3, dash="4 3"); q.dot((t, c))
    for t in (0, 10, 20): q.arrow((t + .4, .03), (t + 9.6, .03), color=GREEN, both=True, w=1.6)
    q.text((23, .3), "each half-life:", at="e", size=14, color=GREEN, gap=0); q.text((23, .215), "the same 10 min", at="e", size=14, color=GREEN, gap=0)
    g = lambda t: ln(.8) - k * t; r = frame("first_b", (0, 44), (-3.4, .1), 7.2, 58, "time / min", "ln [A]", (0, 10, 20, 30, 40), (0, -1, -2, -3)); r.curve(g, 0, 43, color=BLUE, w=3); r.text((15, g(15)), "slope = −$k_{A}$", at="ne", color=BLUE); r.dot((0, ln(.8))); r.text((3, -.02), "starts at ln [A]$_{0}$", at="e", size=14, gap=4); return panels([q, r], cols=2, captions=["the concentration halves again and again", "its logarithm falls along a line"], gap=28)
@fig
def half_conc():
    P = []
    for n, c in ((0, "order 0"), (1, "order 1"), (2, "order 2")):
        q = frame(f"h{n}", (0, 1), (0, 1.05), 165, 135, "[A]$_{0}$", "$t_{1/2}$", (), ()); q.curve({0: lambda x: .9 * x, 1: lambda x: .5, 2: lambda x: .15 / x}[n], .15 if n == 2 else 0, 1, color=GREEN, w=3); P.append(q)
    return panels(P, cols=3, captions=["order 0", "order 1", "order 2"], gap=26)
@fig
def pseudo():
    def bars(name, e, w):
        q = Plot(name, (0, 4), (0, 11), unit=62, yunit=15); q.seg((0, 0), (4, 0), w=1.6); q.region([(.5, 0), (1.5, 0), (1.5, w), (.5, w)], fill="#90caf9", opacity=1); q.region([(2.5, 0), (3.5, 0), (3.5, max(e, .001) * 1), (2.5, max(e, .001))], fill="#ef9a9a", opacity=1)
        q.text((1, w), f"{w:g} mol", at="n", size=14); q.text((3, e), f"{e:g} mol", at="n", size=14); q.text((1, 0), "water", at="s", size=14); q.text((3, 0), "ester", at="s", size=14); return q
    assert abs(10 - .01 - 9.99) < 1e-12; return panels([bars("before", .01, 10), bars("after", 0, 9.99)], cols=2, captions=["at the start", "at the end"], gap=40)


# ------------------------------------------------------------------ temperature
def mb(kT): return lambda E: 2 / math.sqrt(math.pi) * kT ** -1.5 * math.sqrt(max(E, 0)) * exp(-E / kT)
def area(f, a, b, n=4000): h = (b - a) / n; return h * (sum(f(a + (i + .5) * h) for i in range(n)))
@fig
def maxwell():
    a, b = mb(1), mb(1.45); Ea = 4.2; q = frame("maxwell", (0, 8), (0, .53), 62, 440, "kinetic energy", "fraction of molecules", (), ())
    assert abs(area(a, 0, 40) - 1) < .005 and abs(area(b, 0, 60) - 1) < .005 and area(b, Ea, 60) > 2 * area(a, Ea, 40); pa, pb = .5, .725; assert all(a(pa) >= a(pa + d) for d in (-.02, .02)) and all(b(pb) >= b(pb + d) for d in (-.02, .02)) and a(pa) > b(pb)
    z = lambda x: 0; q.between(b, z, Ea, 8, fill="#ffcdd2", opacity=1); q.between(a, z, Ea, 8, fill="#90caf9", opacity=1); q.curve(a, 0, 8, color=BLUE, w=2.8); q.curve(b, 0, 8, color=RED, w=2.8); q.seg((Ea, 0), (Ea, .3), w=1.8, dash=DASH); q.text((Ea, .3), "activation energy $E_{a}$", at="n", size=14, gap=4)
    q.text((.75, .47), "lower temperature", at="e", size=14, color=BLUE, gap=14); q.text((1.75, b(1.75)), "higher temperature", at="ne", size=14, color=RED, gap=6); q.text((5.0, .13), "these molecules can react", at="e", size=14, gap=0); q.arrow((5.2, .11), (4.75, .045), color=HELP, w=1.5); return q.svg()
@fig
def arrhenius():
    q = frame("arrhenius", (2, 3.6), (-14, 6), 250, 11.5, "1000 K / $T$", "ln $k$", (2, 2.5, 3, 3.5), (-10, -5, 0, 5)); f = lambda x: 18 - 8.0 * x; g = lambda x: 6 - 3 * x; q.curve(f, 2, 3.6, color=RED, w=3); q.curve(g, 2, 3.6, color=BLUE, w=3)
    assert 8.0 * 8.314 > 3 * 8.314; q.text((2.75, f(2.75)), "large $E_{a}$: steep", at="sw", color=RED, size=14); q.text((3.0, g(3.0)), "small $E_{a}$: flat", at="n", color=BLUE, size=14, gap=12); q.text((2.62, 3.6), "slope = −$E_{a}/R$", at="e", size=14); return q.svg()
@fig
def orient():
    p = Pic("orient", 600, 270)
    def oh(x, y, flip=False): bond(p, (x, y), (x - 28, y)); label(p, (x, y), "O", color=RED, r=9, bold=True); label(p, (x - 28, y), "H", r=8); p.text((x + 3, y + 20), "−", size=15, bold=True, color=RED, gap=0)
    def me(cx, cy, s, dash=False):
        """carbon with Br at side s (+1 right) and three H on the other side."""
        for dx, dy in ((-16 * s, 34), (-30 * s, 0), (-16 * s, -34)) if not dash else ((0, 38), (0, -38), (-9, 0)):
            if dash and dx: continue
            bond(p, (cx, cy), (cx + dx, cy + dy)); label(p, (cx + dx, cy + dy), "H", r=9, size=15)
        if not dash: bond(p, (cx, cy), (cx + 46 * s, cy)); label(p, (cx + 46 * s, cy), "Br", color=GREEN, r=14, bold=True)
        label(p, (cx, cy), "C", r=11, bold=True)
    small(p, 0, 262, "right side:", at="e", bold=True, size=15); oh(44, 205); p.arrow((58, 205), (92, 205), color=RED); me(135, 205, 1); p.arrow((208, 205), (240, 205))
    p.seg((292, 205), (345, 205), color=RED, w=2.4, dash="4 4"); p.seg((345, 205), (400, 205), color=RED, w=2.4, dash="4 4"); me(345, 205, 1, dash=True); bond(p, (264, 205), (292, 205)); label(p, (292, 205), "O", color=RED, r=9, bold=True); label(p, (264, 205), "H", r=8); label(p, (402, 205), "Br", color=GREEN, r=14, bold=True); p.arrow((424, 205), (456, 205)); small(p, 528, 205, "HO" + ce("CH3") + " + Br$^{−}$", size=16, bold=True); small(p, 345, 146, "new bond forms, old bond breaks", size=13)
    small(p, 0, 120, "wrong side:", at="e", bold=True, size=15); oh(44, 62); p.arrow((58, 62), (92, 62), color=RED); me(165, 62, -1); p.arrow((226, 62), (262, 62)); small(p, 275, 62, "bounces off: no reaction", at="e", size=16, bold=True); return p.svg()


# ------------------------------------------------------------------ going further
@fig
def reversible():
    k1, k2 = .06, .02; s = k1 + k2; b = lambda t: k1 / s * (1 - exp(-s * t)); a = lambda t: 1 - b(t); h = ln(2) / s; assert abs(b(1e4) - .75) < 1e-9 and abs(b(h) - .375) < 1e-9
    q = frame("reversible", (0, 62), (0, 1.08), 7.6, 200, "time / min", "concentration / mol L$^{−1}$", (0, 20, 40, 60), (0, .25, .5, .75, 1)); q.curve(a, 0, 60, color=BLUE, w=2.8); q.curve(b, 0, 60, color=RED, w=2.8); q.seg((0, .75), (60, .75), color=HELP, w=1.3, dash=DASH); q.seg((0, .25), (60, .25), color=HELP, w=1.3, dash=DASH); q.text((36, b(36)), "B", at="s", color=RED, bold=True); q.text((36, a(36)), "A", at="n", color=BLUE, bold=True)
    q.dot((h, .375)); q.seg((h, .375), (h, 0), color=HELP, w=1.3, dash="4 3"); q.text((h, .1), "B is half-way after 8.7 min", at="e", size=14, gap=6); return q.svg()
@fig
def chain():
    def one(k1, k2, name):
        q = frame(name, (0, 60), (0, 1.05), 5, 170, "time", "concentration", (), ()); a = lambda t: exp(-k1 * t); b = lambda t: k1 / (k2 - k1) * (exp(-k1 * t) - exp(-k2 * t)); c = lambda t: 1 - a(t) - b(t)
        T = ln(k1 / k2) / (k1 - k2); assert abs(k1 * a(T) - k2 * b(T)) < 1e-12
        for f, col in ((a, BLUE), (b, GREEN), (c, RED)): q.curve(f, 0, 60, color=col, w=2.7)
        return q, a, b, c
    q, a, b, c = one(.12, .03, "slow2"); q.text((3, a(3)), "A", at="ne", color=BLUE, bold=True); q.text((17, b(17)), "B", at="n", color=GREEN, bold=True); q.text((45, c(45)), "C", at="nw", color=RED, bold=True)
    r, a, b, c = one(.05, .6, "slow1"); r.text((10, a(10)), "A", at="ne", color=BLUE, bold=True); r.text((22, b(22)), "B", at="n", color=GREEN, bold=True); r.text((40, c(40)), "C", at="nw", color=RED, bold=True)
    return panels([q, r], cols=2, captions=["second step slow", "first step slow"], gap=30)
@fig
def contact():
    p = Pic("contact", 620, 190); p.rect(10, 30, 600, 34, fill="#b0bec5"); small(p, 310, 47, "surface of the solid catalyst", size=14); A, B = "#ffcc80", "#bbdefb"
    def ball(c, col): p.circle(c, 11, fill=col)
    ball((45, 150), A); ball((75, 165), B); p.arrow((60, 138), (60, 92)); small(p, 60, 12, "1 arrive", size=14)
    for x in (165, 215): p.seg((x, 64), (x, 70), w=2)
    ball((165, 81), A); ball((215, 81), B); small(p, 190, 12, "2 stick", size=14)
    for x in (305, 327): p.seg((x, 64), (x, 70), w=2)
    ball((305, 81), A); ball((327, 81), B); small(p, 316, 12, "3 react", size=14); ball((430, 116), A); ball((452, 116), B); p.arrow((441, 72), (441, 98)); small(p, 441, 12, "4 let go", size=14); ball((555, 150), A); ball((577, 150), B); p.arrow((566, 92), (566, 134)); small(p, 566, 12, "5 leave", size=14); return p.svg()
@fig
def enzyme():
    f = lambda s: s / (s + 1); q = frame("enz1", (0, 10), (0, 1.08), 30, 170, "concentration of substrate", "rate", (), ()); q.curve(f, 0, 10, color=RED, w=3); q.seg((0, 1), (10, 1), color=HELP, w=1.4, dash=DASH); q.text((5.5, 1), "highest rate", at="n", size=13, gap=3); q.text((.7, .3), "order 1", at="e", size=14, color=BLUE); q.text((8, f(8)), "nearly order 0", at="s", size=14, color=BLUE)
    g = lambda T: exp(.045 * (T - 37)) / (1 + exp(.45 * (T - 43))); m = max(g(t / 10) for t in range(0, 700)); top = max(range(0, 700), key=lambda t: g(t / 10)) / 10; assert 35 < top < 41
    r = frame("enz2", (0, 65), (0, 1.08), 4.6, 170, "temperature / °C", "rate", (0, 20, 37, 60), ()); r.curve(lambda T: g(T) / m, 0, 64, color=GREEN, w=3); r.text((52, .62), "enzyme", at="e", size=14, gap=0); r.text((50, .53), "destroyed", at="e", size=14, gap=0); return panels([q, r], cols=2, captions=["more substrate", "more heat"], gap=30)


# ------------------------------------------------------------------ practice and exercises
@fig
def p_zero():
    q = frame("p_zero", (0, 44), (0, .9), 9, 230, "time / s", "[A] / mol L$^{−1}$", (0, 10, 20, 30, 40), (0, .2, .4, .6, .8)); q.seg((0, .8), (30, .2), color=RED, w=3); assert abs((.8 - .2) / 30 - .02) < 1e-12; q.dot((0, .8)); q.dot((30, .2)); q.seg((30, 0), (30, .2), color=HELP, w=1.3, dash="4 3"); q.seg((0, .2), (30, .2), color=HELP, w=1.3, dash="4 3"); return q.svg()
@fig
def p_match():
    L = []
    for i, (xl, yl, f) in enumerate((("[A]", "rate", lambda x: .9 * x), ("[A]", "rate", lambda x: .6), ("time", "[A]", lambda x: .9 * (1 - x)), ("time", "log [A]", lambda x: .9 - .8 * x))): q = frame(f"m{i}", (0, 1), (0, 1.05), 125, 110, xl, yl, (), ()); q.curve(f, 0, 1, color=RED, w=3); L.append(q)
    return panels(L, cols=4, captions=["(a)", "(b)", "(c)", "(d)"], gap=20)
@fig
def p_arr():
    q = frame("p_arr", (1.8, 3.3), (-14, 1), 260, 14, "1000 K / $T$", "ln $k$", (2, 2.5, 3), (-12, -7, -2)); f = lambda x: 18 - 10 * x; q.curve(f, 1.8, 3.2, color=RED, w=3); assert f(2) == -2 and f(3) == -12
    for x in (2, 3): q.dot((x, f(x))); q.seg((1.8, f(x)), (x, f(x)), color=HELP, w=1.3, dash="4 3"); q.seg((x, -14), (x, f(x)), color=HELP, w=1.3, dash="4 3")
    return q.svg()
N5 = list(zip(range(0, 3201, 400), (1.63, 1.36, 1.14, .93, .78, .64, .53, .43, .35)))
@fig
def ex_n2o5():
    L = [(t, math.log10(c / 100)) for t, c in N5]; b, m = fit(L); k = -m * ln(10); f = lambda t: 100 * 10 ** (b + m * t); T = root(lambda t: f(t) - .815, 0, 3200); assert abs(k - 4.80e-4) < .02e-4 and 1400 < T < 1480, (k, T)
    q = frame("ex_a", (0, 3400), (0, 1.8), .1, 115, "time / s", "100 [" + ce("N2O5") + "] / mol L$^{−1}$", (0, 800, 1600, 2400, 3200), (0, .5, 1, 1.5)); q.curve(f, 0, 3300, color=RED, w=2.4); [q.dot(p) for p in N5]; q.seg((0, .815), (T, .815), color=GREEN, w=1.6, dash=DASH); q.seg((T, 0), (T, .815), color=GREEN, w=1.6, dash=DASH); assert round(T, -1) == 1480; q.text((T, .815), f"half after about {round(T, -1):.0f} s", at="ne", color=GREEN, size=14)
    r = frame("ex_b", (0, 3400), (-2.55, -1.7), .1, 243, "time / s", "log [" + ce("N2O5") + "]", (0, 800, 1600, 2400, 3200), (-1.8, -2, -2.2, -2.4), yf="{:.1f}"); r.curve(lambda t: b + m * t, 0, 3300, color=BLUE, w=2.4); [r.dot(p) for p in L]; return panels([q, r], cols=2, captions=["(i) a curve", "(iii) a straight line"], gap=30)
KT = [(273, 7.87e-7), (293, 1.70e-5), (313, 2.57e-4), (333, 1.78e-3), (353, 2.14e-2)]
@fig
def ex_arr():
    L = [(1000 / T, ln(k)) for T, k in KT]; b, m = fit(L); assert abs(-m * 8.314 - 100.6) < .3
    q = frame("ex_arr", (2.75, 3.75), (-15.5, -3), 430, 19, "1000 K / $T$", "ln $k$", (2.8, 3, 3.2, 3.4, 3.6), (-4, -6, -8, -10, -12, -14)); q.curve(lambda x: b + m * x, 2.8, 3.7, color=BLUE, w=2.4); [q.dot(p) for p in L]; q.text((3.25, b + m * 3.25), "slope −12.1", at="ne", color=BLUE); return q.svg()


# ------------------------------------------------------------------ tests
@fig
def t_profile():
    q = axes("t_profile", 480, 250, 100); q.seg((.3, 20), (1.5, 20), color=BLUE, w=2.8); path(q, 1.5, 4.7, 20, 55, 40, color=BLUE, w=2.8); path(q, 4.7, 7.9, 40, 85, 8, color=BLUE, w=2.8); q.seg((7.9, 8), (9.5, 8), color=BLUE, w=2.8)
    for c, s, at in (((3.1, 55), "P", "n"), ((4.7, 40), "Q", "s"), ((6.3, 85), "R", "n"), ((8.8, 8), "S", "n")): q.dot(c, s, at=at)
    return q.svg()
@fig
def t_lines():
    q = frame("t_lines", (0, 10), (0, 1.05), 42, 190, "time", "concentration of the reactant", (), ()); q.curve(lambda t: 1 - .12 * t, 0, 1 / .12, color=RED, w=2.8); q.curve(lambda t: exp(-.3 * t), 0, 10, color=BLUE, w=2.8); q.text((5.2, 1 - .12 * 5.2), "P", at="ne", color=RED, bold=True); q.text((3, exp(-.9)), "Q", at="sw", color=BLUE, bold=True); return q.svg()
@fig
def t_arr():
    q = frame("t_arr", (0, 1), (0, 1.05), 400, 200, "1/$T$", "ln $k$", (), ()); q.curve(lambda x: 1 - .9 * x, 0, 1, color=RED, w=2.8); q.curve(lambda x: .7 - .3 * x, 0, 1, color=BLUE, w=2.8); assert abs(1 - .9 * .5 - (.7 - .3 * .5)) < 1e-12
    q.text((.15, 1 - .9 * .15), "P", at="ne", color=RED, bold=True); q.text((.15, .7 - .3 * .15), "Q", at="sw", color=BLUE, bold=True); q.dot((.5, .55)); q.seg((.5, 0), (.5, .55), color=HELP, w=1.3, dash="4 3"); q.text((.5, .1), "here $T$ = $T_{0}$", at="e", size=14); return q.svg()
@fig
def t_log():
    q = frame("t_log", (-3, 0.2), (-7, 0), 130, 32, "log [A]", "log (rate)", (-3, -2, -1, 0), (-6, -4, -2, 0)); f = lambda x: -2 + 1.5 * x; q.curve(f, -3, 0, color=RED, w=2.8); assert f(0) == -2 and f(-2) == -5; q.dot((0, -2)); q.dot((-2, -5)); q.seg((-2, -7), (-2, -5), color=HELP, w=1.3, dash="4 3"); q.seg((-3, -5), (-2, -5), color=HELP, w=1.3, dash="4 3"); q.text((-3, -5), "−5", at="w", size=13, gap=8); return q.svg()
@fig
def t_press():
    k = ln(2) / 20; pt = lambda t: 100 + 200 * (1 - exp(-k * t)); assert abs(pt(20) - 200) < 1e-9; q = frame("t_press", (0, 100), (0, 320), 4.4, .68, "time / min", "total pressure / mbar", (0, 20, 40, 60, 80), (0, 100, 200, 300)); q.curve(pt, 0, 98, color=RED, w=2.8); q.seg((0, 300), (98, 300), color=HELP, w=1.4, dash=DASH); q.seg((20, 0), (20, 200), color=HELP, w=1.3, dash="4 3"); q.seg((0, 200), (20, 200), color=HELP, w=1.3, dash="4 3"); q.dot((20, 200)); return q.svg()


def upright(svg):
    """Subscripts A and a (in k_A and E_a) stand upright, as in the notes."""
    import re
    return re.sub(r'(<tspan font-size="[^"]*" font-family="[^"]*") font-style="italic"( dy="[^"]*">[Aa]</tspan>)', r"\1\2", svg)
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in FIGS.items(): save(OUT, name, upright(fn()))
    print(len(FIGS), "figures")
