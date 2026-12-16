"""Figures for class 11 chemistry Ch 6, Equilibrium. Every curve is computed: the approach to equilibrium by stepping the two rates,
ammonia percentages from a measured K(T), titration and dilution curves from the full charge balance (solved by bisection), and
each stated feature (final values, equivalence points, half-way pH) is asserted. Atoms in particle pictures are counted."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce

OUT = out_dir("assets/img/class11/chemistry/6")
RED, BLUE, GREEN = ASK, GIVEN, ANS; KW, KA = 1e-14, 1.74e-5
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
def root(f, a, b):
    """Zero of a rising function by bisection."""
    for _ in range(200): m = (a + b) / 2; a, b = (a, m) if f(m) > 0 else (m, b)
    return a
def table(xs):
    """A function of t that reads (t, value) pairs."""
    def f(t):
        i = min(int(t / xs[1][0]), len(xs) - 2); (a, u), (b, v) = xs[i], xs[i + 1]; return u + (v - u) * (t - a) / (b - a)
    return f


def hi(h, i, p, K=49.0, kf=3, T=6, n=3000, jump=None):
    """H2 + I2 = 2HI stepped in time; returns three functions of time and the last values."""
    d = T / n; A = [(0, h)]; B = [(0, i)]; C = [(0, p)]
    for k in range(1, n + 1):
        if jump and k == int(jump[0] / d): h += jump[1]
        r = (kf * h * i - kf / K * p * p) * d; h, i, p = h - r, i - r, p + 2 * r; t = k * d; A.append((t, h)); B.append((t, i)); C.append((t, p))
    return table(A), table(B), table(C), (h, i, p)


# ------------------------------------------------------------------ physical equilibria
@fig
def vapour():
    p = Pic("vapour", 560, 215); rng = random.Random(3)
    for k, (x, cap, h) in enumerate(((20, "at the start: no vapour", 0), (310, "at equilibrium", 34))):
        p.rect(x, 50, 150, 130, lw=2.6); p.rect(x + 20, 52, 90, 20, fill="#90caf9", lw=1.6); p.text((x + 65, 80), "water", at="n", size=13, gap=1)
        if k:
            pts = []
            while len(pts) < 9:
                c = (rng.uniform(x + 14, x + 136), rng.uniform(108, 168))
                if all(dist(c, q) > 22 for q in pts): pts.append(c)
            for c in pts: p.circle(c, 4, fill="#64b5f6", w=1)
        # U-tube: inner arm at x+172, outer arm at x+204, mercury levels 100 - h/2 and 100 + h/2
        a, b = x + 172, x + 204; p.poly([(x + 150, 160), (a - 6, 160), (a - 6, 56), (b + 6, 56), (b + 6, 175)], close=False, lw=1.5); p.poly([(x + 150, 148), (a + 6, 148), (a + 6, 68), (b - 6, 68), (b - 6, 175)], close=False, lw=1.5)
        la, lb = 110 - h / 2, 110 + h / 2; assert abs((la + lb) / 2 - 110) < 1e-9 and lb - la == h
        p.poly([(a - 5, la), (a - 5, 57), (b + 5, 57), (b + 5, lb), (b - 5, lb), (b - 5, 67), (a + 5, 67), (a + 5, la)], fill="#90a4ae", color="none", lw=0)
        if h: p.seg((a - 5, la), (b + 30, la), color=HELP, w=1, dash="3 3"); p.seg((b + 5, lb), (b + 30, lb), color=HELP, w=1, dash="3 3"); p.arrow((b + 24, la), (b + 24, lb), both=True, w=1.4); p.text((b + 28, 110), "$h$", at="e")
        else: p.text((b + 8, 110), "equal", at="e", size=13)
        p.text((x + 105, 22), cap, bold=True, size=14)
    return p.svg()


@fig
def rates_liquid():
    g = lambda t: 4 * (1 - math.exp(-.8 * t)); q = Plot("rates_liquid", (-.3, 8.3), (-.5, 5.2), unit=50, yunit=40)
    q.axes(x="time", y="rate", origin=None); q.curve(lambda t: 4, 0, 8, color=BLUE); q.curve(g, 0, 8, color=RED); assert 4 - g(6) < .04
    q.text((1.2, 4), "evaporation", at="n", color=BLUE); q.text((1.5, g(1.5)), "condensation", at="se", color=RED); q.seg((6, 0), (6, 4), color=HELP, w=1.2, dash="4 3"); q.text((6, 0), "equilibrium from here", at="s", size=14); return q.svg()


# ------------------------------------------------------------------ chemical equilibrium
@fig
def approach():
    a, b, c, (h, i, p) = hi(1, 1, 0, K=4, kf=1.2); q = Plot("ap1", (-.3, 6.4), (-.1, 1.15), unit=46, yunit=165); r = Plot("ap2", (-.3, 6.4), (-.1, 1.15), unit=46, yunit=165)
    assert abs(p * p / h / i - 4) < .01 and abs(p - 1) < .01
    con = lambda t: c(t) / 2; q.axes(x="time", y="concentration", origin=None); q.curve(a, 0, 6, color=BLUE); q.curve(con, 0, 6, color=RED); q.text((.5, a(.5)), "A, B", at="ne", color=BLUE); q.text((1.1, .28), "C, D", at="se", color=RED)
    # plain A + B = C + D with K = 1 gives both curves 1/2 at the end; here x = c/2 and 1 - x
    assert abs(a(6) - .5) < .01 and abs(con(6) - .5) < .01
    f, g = (lambda t: a(t) ** 2), (lambda t: con(t) ** 2); r.axes(x="time", y="rate", origin=None); r.curve(f, 0, 6, color=BLUE); r.curve(g, 0, 6, color=RED); r.text((.4, f(.4)), "forward", at="ne", color=BLUE); r.text((2, .13), "reverse", color=RED); assert abs(f(6) - g(6)) < .01
    for s in (q, r): s.seg((4.2, 0), (4.2, 1.0), color=HELP, w=1.2, dash="4 3"); s.text((4.2, 1.0), "equilibrium", at="n", size=13)
    return panels([q, r], cols=2)


@fig
def two_ways():
    L = hi(1, 1, 0, T=6); R_ = hi(0, 0, 2, T=6); assert all(abs(u - v) < .01 for u, v in zip(L[3], R_[3])); h, _, p = L[3]; assert abs(p * p / h / h - 49) < .5; out = []
    for nm, S, cap in (("tw1", L, ""), ("tw2", R_, "")):
        q = Plot(nm, (-.3, 6.4), (-.15, 2.2), unit=46, yunit=88); q.axes(x="time", y="conc.", origin=None, yticks=[1, 2]); q.curve(S[2], 0, 6, color=RED); q.curve(S[0], 0, 6, color=BLUE)
        q.text((4.5, p), "HI", at="n", color=RED); q.text((4.5, h), ce("H2") + " and " + ce("I2"), at="n", color=BLUE); q.seg((0, p), (6, p), color=HELP, w=1, dash="4 3"); q.seg((0, h), (6, h), color=HELP, w=1, dash="4 3"); out.append(q)
    return panels(out, cols=2, captions=["start: 1 of " + ce("H2") + " + 1 of " + ce("I2"), "start: 2 of HI"])


@fig
def extent():
    p = Pic("extent", 640, 150); X = lambda e: 320 + 30 * e
    for a, b, col in ((-10, -3, "#bbdefb"), (-3, 3, "#fff9c4"), (3, 10, "#ffcdd2")): p.rect(X(a), 60, X(b) - X(a), 26, fill=col, color="none", lw=0)
    p.arrow((X(-10), 60), (X(10.3), 60), w=1.6)
    for e in (-9, -6, -3, 0, 3, 6, 9): p.seg((X(e), 55), (X(e), 65), w=1.4); p.text((X(e), 55), f"$10^{{{e}}}$".replace("-", "−") if e else "1", at="s", size=14)
    for x, a, b in ((X(-6.5), "mostly reactants", BLUE), (X(0), "clear amounts of both", INK), (X(6.5), "mostly products", RED)): p.text((x, 73), a, color=b, size=14)
    for e, s in ((math.log10(57), ce("H2") + " + " + ce("I2") + ", 700 K"), (math.log10(4.64e-3), ce("N2O4") + ", 298 K")): p.arrow((X(e), 112), (X(e), 88), color=GREEN, w=2); p.text((X(e) + (4 if e > 0 else -4), 112), s, at="ne" if e > 0 else "nw", size=13, color=GREEN, gap=2)
    p.text((X(10.3), 60), "$K_{c}$", at="e"); return p.svg()


@fig
def q_and_k():
    p = Pic("q_and_k", 660, 190)
    for k, (cap, sub, hq) in enumerate((("$Q$ < $K$", "goes forward", 45), ("$Q$ = $K$", "equilibrium", 80), ("$Q$ > $K$", "goes backward", 115))):
        x = 20 + 220 * k; assert (hq < 80, hq == 80, hq > 80)[k]
        p.rect(x + 40, 50, 44, hq, fill="#90caf9"); p.rect(x + 116, 50, 44, 80, fill="#ffcc80"); p.seg((x + 25, 50), (x + 175, 50), w=2.2); p.text((x + 62, 62), "$Q$", gap=0); p.text((x + 138, 62), "$K$", gap=0)
        if hq != 80: p.arrow((x + 100, 50 + hq), (x + 100, 130), color=RED, w=2.6)
        p.text((x + 100, 28), cap, bold=True); p.text((x + 100, 8), sub, size=14, color=RED if k != 1 else GREEN)
    return p.svg()


@fig
def add_h2():
    a, b, c, (h, i, p) = hi(.4444, .4444, .4444 * 7 / 2, K=12.25, kf=1.2, T=10, jump=(3, .6)); q = Plot("add_h2", (-.4, 10.6), (-.15, 2.2), unit=46, yunit=110)
    assert abs(p * p / h / i - 12.25) < .1 and .4444 < h < 1.0444 and i < .4444 and p > .4444 * 3.5
    q.axes(x="time", y="concentration", origin=None)
    for f, col, s, y, at in ((c, RED, "HI", c(1.5), "n"), (a, BLUE, ce("H2"), h, "n"), (b, GREEN, ce("I2"), i, "n")): q.curve(f, 0, 10, n=1200, color=col); q.text((1.5 if col == RED else 8.5, y), s, at=at, color=col)
    q.seg((3, 0), (3, 2.05), color=HELP, w=1.2, dash="4 3"); q.text((3, 2.05), ce("H2") + " added", at="e", size=14); q.text((1.5, .4444), ce("H2") + " and " + ce("I2"), at="s", size=14); q.seg((7, 0), (7, 1.85), color=HELP, w=1.2, dash="4 3"); q.text((7, 0), "new equilibrium", at="s", size=14); return q.svg()


def puffs(p, box, kinds, seed, gap):
    """Molecules NO2 (one brown ball) and N2O4 (two joined balls) without overlaps; returns the number of NO2 units."""
    rng = random.Random(seed); pts = []; x0, y0, x1, y1 = box
    for k in kinds:
        for _ in range(9000):
            c = (rng.uniform(x0, x1), rng.uniform(y0, y1))
            if all(dist(c, q) > gap for q in pts): pts.append(c); break
        else: raise AssertionError("no room")
        if k == 1: p.circle(c, 7, fill="#a1572a", w=1.1)
        else: [p.circle((c[0] + d, c[1]), 7, fill="#eceff1", w=1.1) for d in (-6, 6)]
    return sum(kinds)


@fig
def squeeze():
    p = Pic("squeeze", 560, 235); L = [1] * 8 + [2] * 4; R_ = [1] * 6 + [2] * 5      # n1^2 / (n2 V) stays about the same: 16 and 14.4
    tot = []
    for x, top, kinds, cap, seed in ((40, 180, L, "before", 5), (330, 115, R_, "after squeezing", 2)):
        p.poly([(x, 210), (x, 50), (x + 170, 50), (x + 170, 210)], close=False, lw=3); p.rect(x + 2, top, 166, 12, fill="#78909c", lw=1.4); tot.append(puffs(p, (x + 18, 62, x + 152, top - 12), kinds, seed, 22))
        p.text((x + 85, 28), cap, bold=True); p.text((x + 85, 8), f"{len(kinds)} molecules", size=14)
        p.arrow((x + 85, top + 48), (x + 85, top + 14), color=RED, w=2.8 if x > 100 else 1.6)
    assert tot[0] == tot[1] == 16 and abs((180 - 50) / (115 - 50) - 2) < 1e-9; p.arrow((235, 120), (305, 120), w=2.4)
    p.circle((232, 80), 7, fill="#a1572a", w=1.1); p.text((244, 80), ce("NO2"), at="e", size=13); [p.circle((226 + d, 58), 7, fill="#eceff1", w=1.1) for d in (0, 12)]; p.text((244, 58), ce("N2O4"), at="e", size=13); return p.svg()


@fig
def no2_tubes():
    p = Pic("no2_tubes", 600, 235)
    for k, (cap, sub, col, bath) in enumerate((("freezing mixture", "mostly " + ce("N2O4"), "#f3e2c7", "#e1f5fe"), ("room temperature", "both", "#cf9a55", "#ffffff"), ("hot water, 363 K", "mostly " + ce("NO2"), "#8a4513", "#ffe0b2"))):
        x = 100 + 200 * k; p.poly([(x - 70, 160), (x - 60, 50), (x + 60, 50), (x + 70, 160)], close=False, lw=2); 
        if k != 1: p.poly([(x - 68.2, 140), (x - 60, 51), (x + 60, 51), (x + 68.2, 140)], fill=bath, color="none", lw=0)
        p.rect(x - 16, 62, 32, 135, fill=col, rx=16, lw=2); p.rect(x - 5, 195, 10, 16, fill=col, lw=1.6)
        p.text((x, 30), cap, bold=True, size=14); p.text((x, 10), sub, size=14)
    return p.svg()


def ammonia_part(P, T):
    """Mole fraction of NH3 at total pressure P (atm) and T (K) from N2 : H2 = 1 : 3, ideal gases. K from the Gillespie-Beattie equation."""
    K = 10 ** (-2.691122 * math.log10(T) - 5.519265e-5 * T + 1.848863e-7 * T * T + 2001.6 / T + 2.6899)
    return root(lambda y: y / ((1 - y) ** 2 * P * .25 ** .5 * .75 ** 1.5) - K, 0, 1 - 1e-12)


@fig
def ammonia():
    q = Plot("ammonia", (270, 735), (-8, 106), unit=1.15, yunit=3.2); assert .12 < ammonia_part(200, 773) < .2 and ammonia_part(1000, 673) > .6      # measured: about 18 % at 200 atm, 500 °C
    q.arrow((300, 0), (735, 0), w=1.5); q.arrow((300, 0), (300, 106), w=1.5); q.text((735, 0), "°C", at="s"); q.text((300, 106), "% ammonia", at="e", size=14)
    for t in range(300, 701, 100): q.seg((t, 0), (t, 100), color="#dfe6ea", w=1); q.text((t, 0), str(t), at="s", size=13)
    for v in range(20, 101, 20): q.seg((300, v), (700, v), color="#dfe6ea", w=1); q.text((300, v), str(v), at="w", size=13)
    for P, col, t, at in ((1000, PURPLE, 480, "ne"), (400, RED, 520, "ne"), (200, ORANGE, 350, "sw"), (50, BLUE, 400, "ne")): f = lambda T, P=P: 100 * ammonia_part(P, T + 273.15); q.curve(f, 300, 700, color=col); q.text((t, f(t)), f"{P} atm", at=at, color=col, size=14, gap=3)
    return q.svg()


# ------------------------------------------------------------------ ions
@fig
def hydration():
    p = Pic("hydration", 520, 230)
    for x, s, col, inner in ((130, "Na$^{+}$", "#ce93d8", "O"), (390, "Cl$^{−}$", "#a5d6a7", "H")):
        c = (x, 130); R_ = 20 if inner == "O" else 30; p.circle(c, R_, fill=col); p.text(c, s, size=14, gap=0)
        for k in range(6):
            a = math.radians(60 * k + 30); u = (math.cos(a), math.sin(a)); d = R_ + 31 if inner == "O" else R_ + 33; o = (x + d * u[0], 130 + d * u[1])
            for s_ in (-1, 1):
                b = a + (0 if inner == "O" else math.pi) + s_ * math.radians(52); p.circle((o[0] + 16 * math.cos(b), o[1] + 16 * math.sin(b)), 8, fill="#eceff1", w=1.1)
            p.circle(o, 12, fill="#e57373", w=1.1); h = [dist(c, (o[0] + 16 * math.cos(a + (0 if inner == "O" else math.pi) + s_ * math.radians(52)), o[1] + 16 * math.sin(a + (0 if inner == "O" else math.pi) + s_ * math.radians(52)))) for s_ in (-1, 1)]
            assert (min(h) > dist(c, o)) == (inner == "O")
    p.text((130, 22), "O ends point in", size=14); p.text((390, 22), "H ends point in", size=14); p.circle((245, 190), 12, fill="#e57373", w=1.1); p.text((260, 190), "O", at="e", size=13, gap=0); p.circle((245, 165), 8, fill="#eceff1", w=1.1); p.text((260, 165), "H", at="e", size=13, gap=0); return p.svg()


@fig
def conjugate():
    p = Pic("conjugate", 600, 200); xs = (80, 220, 380, 520); names = (ce("NH3"), ce("H2O"), ce("NH4") + "$^{+}$", "OH$^{−}$"); roles = ("base", "acid", "acid", "base")
    for x, n, r in zip(xs, names, roles): p.tag(x, 100, 84, 46, [n, r], fill="#e3f2fd" if r == "base" else "#ffebee", size=15)
    p.text((150, 100), "+"); p.text((450, 100), "+"); p.arrow((272, 106), (328, 106), w=1.8); p.arrow((328, 94), (272, 94), w=1.8)
    p.poly([(80, 127), (80, 150), (380, 150), (380, 127)], close=False, color=BLUE); p.text((230, 150), "conjugate pair", at="n", color=BLUE, size=14)
    p.poly([(220, 73), (220, 50), (520, 50), (520, 73)], close=False, color=RED); p.text((370, 50), "conjugate pair", at="s", color=RED, size=14); p.arrow((200, 66), (100, 66), color=ORANGE, w=2.2); p.text((150, 64), "H$^{+}$", at="s", color=ORANGE, size=14); return p.svg()


@fig
def ph_scale():
    p = Pic("ph_scale", 700, 190); X = lambda v: 30 + 45 * v; cols = ["#d32f2f", "#e64a19", "#f57c00", "#ffa000", "#fbc02d", "#dce775", "#aed581", "#66bb6a", "#4db6ac", "#4fc3f7", "#42a5f5", "#3f7fd0", "#5c6bc0", "#7e57c2"]
    for k, c in enumerate(cols): p.rect(X(k), 80, 45, 24, fill=c, color="none", lw=0)
    for k in range(15): p.seg((X(k), 76), (X(k), 80), w=1.2); p.text((X(k), 76), str(k), at="s", size=13, gap=4)
    up = ((1.2, "gastric juice", 2), (3.0, "vinegar", 1), (5.0, "coffee", 1), (7.4, "blood", 1), (10, "milk of magnesia", 1), (13, "0.1 M NaOH", 2)); dn = ((2.2, "lemon", 1), (4.2, "tomato", 1), (6.8, "milk", 1), (12.4, "lime water", 1))
    for v, s, l in up: p.seg((X(v), 104), (X(v), 112 + 14 * l), w=1.2); p.text((X(v), 112 + 14 * l), s, at="n", size=13, gap=2)
    for v, s, l in dn: p.seg((X(v), 56), (X(v), 38), w=1.2); p.text((X(v), 38), s, at="s", size=13, gap=2)
    p.text((X(0), 170), "acidic", at="e", color=RED, bold=True, gap=0); p.text((X(7), 170), "neutral at 298 K", bold=True); p.text((X(14), 170), "basic", at="w", color=BLUE, bold=True, gap=0); return p.svg()


def weak(c, b=0.0, K=KA):
    """[H+] of a weak acid c with sodium ion b (strong base added), full charge balance."""
    return root(lambda h: h + b - c * K / (K + h) - KW / h, 1e-15, 1)


@fig
def dilution():
    al = lambda c: 100 * KA / (KA + weak(c)); q = Plot("di1", (-.012, .126), (-1.6, 13), unit=2400, yunit=16); r = Plot("di2", (-.012, .126), (-.18, 1.5), unit=2400, yunit=139); assert 1.25 < al(.1) < 1.35 and al(.001) > 12
    q.axes(x="$c$ / M", y="$α$ / %", origin=None, ticks=[.05, .1], yticks=[5, 10]); q.curve(al, .0011, .1, color=RED, n=400); r.axes(x="$c$ / M", y="", origin=None, ticks=[.05, .1], yticks=[.5, 1]); r.curve(lambda c: 1000 * weak(c), 0.00001, .1, color=BLUE, n=400)
    r.text((0, 1.5), "[H$^{+}$] / 10$^{−3}$ M", at="e", size=14); return panels([q, r], cols=2, captions=["more ionised when dilute", "but less acidic"])


@fig
def buffer():
    p = Pic("buffer", 640, 215)
    def box(x, a, h, cap):
        p.rect(x, 60, 70, 12 * h, fill="#ffcdd2"); p.rect(x + 80, 60, 70, 12 * a, fill="#bbdefb"); p.seg((x - 8, 60), (x + 158, 60), w=2); p.text((x + 35, 60), "HA", at="s"); p.text((x + 115, 60), "A$^{−}$", at="s"); p.text((x + 75, 15), cap, size=14); assert a + h == 16
    box(20, 6, 10, "H$^{+}$ added: A$^{−}$ → HA"); box(245, 8, 8, "the buffer"); box(470, 10, 6, "OH$^{−}$ added: HA → A$^{−}$")
    p.arrow((236, 120), (186, 120), color=RED, w=2.6); p.arrow((404, 120), (454, 120), color=BLUE, w=2.6); p.text((211, 122), "H$^{+}$", at="n", color=RED); p.text((429, 122), "OH$^{−}$", at="n", color=BLUE); return p.svg()


@fig
def titration():
    """25 mL of 0.10 M acid with 0.10 M NaOH."""
    c = lambda v: 2.5 / (25 + v); b = lambda v: .1 * v / (25 + v); s = lambda v: -math.log10(root(lambda h: h + b(v) - c(v) - KW / h, 1e-15, 1)); w = lambda v: -math.log10(weak(c(v), b(v)))
    assert abs(s(25) - 7) < 1e-6 and abs(w(12.5) - 4.76) < .01 and abs(w(25) - 8.73) < .01 and abs(s(0) - 1) < .001 and abs(w(0) - 2.88) < .01
    q = Plot("titration", (-3, 61), (-1.2, 15.4), unit=10, yunit=24); q.region([(0, 3.1), (50, 3.1), (50, 4.4), (0, 4.4)], fill="#ffcc80", opacity=.55); q.region([(0, 8.2), (50, 8.2), (50, 10), (0, 10)], fill="#f48fb1", opacity=.45)
    q.axes(x="mL of NaOH", y="pH", origin=None, ticks=[10, 20, 25, 30, 40, 50], yticks=[2, 4, 6, 8, 10, 12, 14]); q.curve(s, 0, 50, color=BLUE, n=3000); q.curve(w, 0, 50, color=RED, n=3000)
    q.dot((25, w(25)), color=RED); q.dot((25, 7), color=BLUE); q.dot((12.5, w(12.5)), color=RED); q.text((12, 6.3), "half-way: pH = p$K_{a}$", at="c", color=RED, size=14); q.text((11, 1.3), "HCl", at="se", color=BLUE); q.text((12, 7.5), ce("CH3COOH"), at="c", color=RED, size=14)
    q.text((39, 3.75), "methyl orange", size=14); q.text((39, 9.1), "phenolphthalein", size=14); q.text((25, w(25)), "8.7", at="w", color=RED, size=14); q.text((25, 7), "7.0", at="e", color=BLUE, size=14); return q.svg()


@fig
def common_ion():
    K = 1.8e-10; f = lambda x: 1e5 * (-x * 1e-5 + math.sqrt(x * x * 1e-10 + 4 * K)) / 2; assert abs(f(0) - 1.342) < .001 and all(abs((f(x) * 1e-5) * (f(x) + x) * 1e-5 - K) < 1e-18 for x in (1, 5, 9))
    q = Plot("common_ion", (-.8, 13.5), (-.2, 1.6), unit=42, yunit=125); q.axes(x="added [Cl$^{−}$] / 10$^{−5}$ M", y="", origin=None, ticks=[2, 4, 6, 8, 10], yticks=[.5, 1]); q.text((0, 1.6), "$S$ of AgCl / 10$^{−5}$ M", at="e", size=14); q.curve(f, 0, 10, color=BLUE); q.dot((0, f(0)), "1.34 in pure water", at="e", on=lambda x, y: y - f(x)); return q.svg()


@fig
def vant_hoff():
    q = Plot("vant_hoff", (-.5, 8), (-.5, 5.6), unit=46, yunit=40); q.axes(x="$1/T$", y="ln $K$", origin=None); up, dn = (lambda x: .8 + .5 * x), (lambda x: 4.8 - .5 * x); q.curve(up, .6, 7, color=BLUE); q.curve(dn, .6, 7, color=RED); assert up(7) > up(1) and dn(7) < dn(1)
    q.text((5.6, up(5.6)), "exothermic", at="nw", color=BLUE); q.text((5.4, dn(5.4)), "endothermic", at="sw", color=RED); q.text((1.2, 0), "hot", at="s", color=ORANGE, size=14); q.text((6.2, 0), "cold", at="s", color=GIVEN, size=14); return q.svg()


# ------------------------------------------------------------------ test questions
@fig
def t_conc():
    """A = 2B from 1.0 M of A, ending at 0.4 and 1.2: A + B/2 stays 1."""
    a = lambda t: .4 + .6 * math.exp(-1.1 * t); b = lambda t: 2 * (1 - a(t)); q = Plot("t_conc", (-.4, 6.6), (-.15, 1.5), unit=58, yunit=170); assert abs(b(6) - 1.2) < .01 and b(0) == 0
    q.axes(x="time", y="", origin=None, yticks=[.2, .4, .6, .8, 1, 1.2]); q.text((0, 1.5), "conc. / mol L$^{−1}$", at="e", size=14)
    for v in (.4, 1.2): q.seg((0, v), (6, v), color=HELP, w=1, dash="4 3")
    q.curve(a, 0, 6, color=BLUE); q.curve(b, 0, 6, color=RED); q.text((5, 1.2), "B", at="n", color=RED); q.text((5, .4), "A", at="n", color=BLUE); return q.svg()


@fig
def t_shift():
    """A = 2B with K = 1: A 1, B 1; volume halved at t = 2 (A 2, B 2), then shift by x: (2 - 2x)^2 = 2 + x."""
    x = root(lambda x: (2 + x) - (2 - 2 * x) ** 2, 0, 1); assert abs((2 - 2 * x) ** 2 / (2 + x) - 1) < 1e-9; r = lambda t: x * (1 - math.exp(-1.6 * (t - 2)))
    q = Plot("t_shift", (-.4, 7.4), (-.25, 2.8), unit=52, yunit=88); q.axes(x="time", y="concentration", origin=None)
    q.seg((0, 1.03), (2, 1.03), color=BLUE, w=2.6); q.seg((0, .97), (2, .97), color=RED, w=2.6); q.seg((2, .97), (2, 2), color=PURPLE, w=2.6); q.curve(lambda t: 2 + r(t), 2, 7, color=BLUE); q.curve(lambda t: 2 - 2 * r(t), 2, 7, color=RED)
    q.text((1, 1.03), "A and B", at="n", size=14); q.text((5.6, 2 + x), "A", at="n", color=BLUE); q.text((5.6, 2 - 2 * x), "B", at="n", color=RED); q.seg((2, 0), (2, .97), color=HELP, w=1, dash="4 3"); q.text((2, 0), "$t_{1}$", at="s"); return q.svg()


@fig
def t_diprotic():
    """100 mL of 0.10 M H2A (pKa 4 and 8) with 0.10 M NaOH: full charge balance."""
    def ph(v):
        c, b = 10 / (100 + v), .1 * v / (100 + v)
        def f(h): d = h * h + 1e-4 * h + 1e-12; return h + b - KW / h - c * (1e-4 * h + 2e-12) / d
        return -math.log10(root(f, 1e-15, 1))
    assert abs(ph(100) - 6) < .02 and abs(ph(200) - 10.26) < .01 and abs(ph(120) - 7.4) < .01
    q = Plot("t_diprotic", (-14, 295), (-1.4, 14), unit=1.6, yunit=20); q.axes(x="mL of NaOH", y="pH", origin=None, ticks=[100, 200]); q.curve(ph, 0, 250, color=BLUE, n=1500)
    for v, s in ((100, "X"), (200, "Y")): q.dot((v, ph(v)), s, at="nw"); q.seg((v, 0), (v, ph(v)), color=HELP, w=1, dash="4 3")
    return q.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
    print(len(FIGS), "figures ->", OUT)
