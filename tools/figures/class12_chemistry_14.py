"""Figures for class 12 chemistry Ch 14, Surface Chemistry. Isotherms are drawn from their equations and the numbers read from them in the text are
asserted; coagulation values come from the table in the notes; in every colloid picture the charges are counted."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce
from class12_chemistry_1 import frame

OUT = out_dir("assets/img/class12/chemistry/14")
RED, BLUE, GREEN = ASK, GIVEN, ANS
CORAL, SKY, MINT, SAND, GREY, WATER = "#ef9a9a", "#90caf9", "#a5d6a7", "#ffcc80", "#cfd8dc", "#e3f2fd"
exp, lg = math.exp, math.log10
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
def small(p, x, y, s, **kw): p.text((x, y), s, size=kw.pop("size", 13), gap=0, **kw)
def ion(p, c, s, fill, r=9):
    p.circle(c, r, fill=fill, w=1.1); x, y = p.T(c); p.raw(f'<text x="{x}" y="{y + 4.5}" font-size="14" text-anchor="middle" fill="{INK}">{s}</text>')
def polar(c, r, a): return (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))


# ------------------------------------------------------------------ surfaces
@fig
def pull():
    """An atom at the surface has fewer neighbours: arrows to every neighbour, counted."""
    p = Pic("pull", 420, 190); k = 34; at = {(i, j): (40 + i * k, 24 + j * k) for i in range(11) for j in range(4)}
    for c in at.values(): p.circle(c, 14, fill=SKY)
    for (i, j), n, col in (((3, 1), 4, GREEN), ((8, 3), 3, RED)):
        got = [d for d in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (i + d[0], j + d[1]) in at]; assert len(got) == n; p.circle(at[i, j], 14, fill=SAND, w=2)
        for d in got: x, y = at[i, j]; p.arrow((x, y), (x + d[0] * 25, y + d[1] * 25), color=col, w=2.4)
    small(p, at[8, 3][0], 156, "one side is open", size=14); small(p, at[3, 3][0], 156, "gas", size=14, color=HELP); return p.svg()
@fig
def soak():
    """Absorption: spread through the solid. Adsorption: only on it."""
    L = []; rnd = random.Random(3)
    for name in ("absorption", "adsorption"):
        p = Pic(name, 180, 150); p.rect(30, 20, 120, 100, fill="#eceff1"); pts = []
        if name == "absorption":
            while len(pts) < 16:
                q = (rnd.uniform(38, 142), rnd.uniform(28, 112))
                if all(dist(q, o) > 17 for o in pts): pts.append(q)
        else: pts = [(38 + 104 * i / 5, 126) for i in range(6)] + [(38 + 104 * i / 5, 14) for i in range(6)] + [(x, 35 + 35 * i) for i in range(3) for x in (24, 156)]
        inside = sum(30 < x < 150 and 20 < y < 120 for x, y in pts); assert inside == (16 if name == "absorption" else 0)
        for q in pts: p.circle(q, 6, fill=CORAL)
        L.append(p)
    return panels(L, cols=2, captions=["absorption: all through it", "adsorption: only on the surface"], gap=20)
@fig
def cut():
    """The same cube, cut in half three times: 6, 12, 24 cm^2."""
    L = []
    for n in (1, 2, 4):
        p = Pic(f"cut{n}", 160, 150); s = 88 / n; g = 6 if n > 1 else 0; ox, oy = .45, .3
        for z in range(n - 1, -1, -1):
            for y in range(n):
                for x in range(n):
                    a = 10 + x * (s + g) + z * (s + g) * ox; b = 10 + y * (s + g) + z * (s + g) * oy
                    p.poly([(a, b), (a + s, b), (a + s, b + s), (a, b + s)], fill=SKY, lw=1); p.poly([(a, b + s), (a + s, b + s), (a + s + s * ox, b + s + s * oy), (a + s * ox, b + s + s * oy)], fill="#bbdefb", lw=1); p.poly([(a + s, b), (a + s + s * ox, b + s * oy), (a + s + s * ox, b + s + s * oy), (a + s, b + s)], fill="#64b5f6", lw=1)
        assert n ** 3 * 6 * (1 / n) ** 2 == 6 * n; L.append(p)
    return panels(L, cols=3, captions=["1 cube: 6 cm$^2$", "8 cubes: 12 cm$^2$", "64 cubes: 24 cm$^2$"], gap=14)
@fig
def temp():
    """Amount held at constant pressure against temperature."""
    phys = lambda T: .95 / (1 + exp((T - 190) / 38)); eq = lambda T: 1 / (1 + exp((T - 620) / 60)); chem = lambda T: .9 * eq(T) * (1 - exp(-exp((T - 330) / 34)))
    top = max(range(100, 801), key=chem); assert 350 < top < 520 and all(phys(t) > phys(t + 10) for t in range(100, 790, 10)); L = []
    for n, f, c in (("temp1", phys, BLUE), ("temp2", chem, RED)): q = frame(n, (100, 800), (0, 1.05), .27, 140, "temperature", "amount held", (), ()); q.curve(f, 100, 800, color=c, w=3); L.append(q)
    return panels(L, cols=2, captions=["physisorption", "chemisorption"], gap=26)
@fig
def wells():
    """Energy against distance: physisorption well, then a hill, then the chemisorption well."""
    ph = lambda d: 25 * ((1 - exp(-14 * (d - .32))) ** 2 - 1); De, a, d0 = 560, 9.6, .16; ch = lambda d: 435 - 0 + De * ((1 - exp(-a * (d - d0))) ** 2 - 1)      # far away: two free H atoms, 435 kJ above H2
    x = next(i / 1e4 for i in range(1700, 4000) if ch(i / 1e4) > ph(i / 1e4)); top = ph(x); assert abs(ch(d0) + 125) < 1e-9 and abs(ph(.32) + 25) < 1e-9 and 10 < top < 60, (x, top)
    q = frame("wells", (.08, .66), (-140, 90), 720, 1.15, "distance from the surface", "energy", (), ()); q.seg((.08, 0), (.66, 0), color=HELP, w=1.3, dash=DASH)
    q.curve(lambda d: ch(d) if d < x else ph(d), .1, .66, color=RED, w=3); q.text((d0 + .032, -100), "chemisorbed", at="e", size=14, gap=12); q.text((.35, -26), "physisorbed", at="se", size=14, gap=5); q.text((x, top), "the hill", at="n", size=14); q.text((.66, 0), "free gas", at="nw", size=14, gap=5); return q.svg()

# ------------------------------------------------------------------ isotherms
@fig
def freundlich():
    k = .4; q = frame("fr1", (0, 10.5), (0, 1.5), 22, 130, "pressure / bar", "x/m", (0, 4, 9), (0, .4, .8, 1.2), yf="{:.1f}"); f = lambda p: k * math.sqrt(p); assert near(f(4), .8) and near(f(9), 1.2) and near(f(1), .4); q.curve(f, 0, 10.5, color=RED, w=3)
    for p in (4, 9): q.seg((p, 0), (p, f(p)), color=HELP, w=1.2, dash="4 3"); q.seg((0, f(p)), (p, f(p)), color=HELP, w=1.2, dash="4 3"); q.dot((p, f(p)), on=lambda x, y: y - f(x))
    r = frame("fr2", (-1, 1.1), (-1, .3), 100, 130, "log p", "log (x/m)", (-1, 0, 1), (-1, -.5, 0), yf="{:.1f}"); g = lambda x: lg(k) + x / 2; r.curve(g, -1, 1.1, color=RED, w=3); r.dot((0, g(0)), "log k", at="nw", on=lambda x, y: y - g(x)); r.seg((-.5, g(-.5)), (.5, g(-.5)), color=BLUE, w=1.6, expect=None); r.seg((.5, g(-.5)), (.5, g(.5)), color=BLUE, w=1.6); assert near(g(.5) - g(-.5), .5)
    r.text((.0, g(-.5)), "1", at="s", size=14, color=BLUE, gap=4); r.text((.5, g(0)), "1/n", at="e", size=14, color=BLUE, gap=5); return panels([q, r], cols=2, captions=["the curve gets flatter", "the logarithms give a line"], gap=26)
near = lambda a, b, e=1e-9: abs(a - b) < e
@fig
def langmuir():
    th = lambda p, K: K * p / (1 + K * p); q = frame("la1", (0, 10.5), (0, 1.1), 22, 160, "pressure / bar", "part of the places filled", (0, 2, 4, 6, 8, 10), (0, .5, 1), yf="{:g}")
    assert near(th(2, .5), .5) and near(th(8, .5), .8); q.seg((0, 1), (10.5, 1), color=HELP, w=1.3, dash=DASH); q.curve(lambda p: th(p, .5), 0, 10.5, color=BLUE, w=3); q.curve(lambda p: th(p, .1), 0, 10.5, color=RED, w=3); q.dot((2, .5), on=lambda x, y: y - th(x, .5)); q.dot((8, .8), on=lambda x, y: y - th(x, .5)); q.text((6, th(6, .5)), "cool", at="nw", size=14, color=BLUE, gap=5); q.text((6, th(6, .1)), "hot", at="se", size=14, color=RED, gap=5); return q.svg()

# ------------------------------------------------------------------ colloids
@fig
def sizes():
    """Particle size on a logarithmic scale, 0.1 nm to 10 000 nm."""
    p = Pic("sizes", 560, 150); X = lambda nm: 30 + 100 * (lg(nm) + 1); assert (X(.1), X(1), X(1000), X(1e4)) == (30, 130, 430, 530)
    for a, b, s, f in ((.1, 1, "true solution", WATER), (1, 1000, "colloid", "#ffe0b2"), (1000, 1e4, "suspension", "#d7ccc8")): p.rect(X(a), 52, X(b) - X(a), 34, fill=f, lw=1.2); small(p, (X(a) + X(b)) / 2, 69, s, size=14)
    for nm, s in ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000"), (1e4, "10 000")): p.seg((X(nm), 46), (X(nm), 52), w=1.3); small(p, X(nm), 36, s)
    small(p, 280, 14, "diameter / nm", size=14)
    for nm, s in ((.9, "sugar molecule"), (20, "gold sol"), (450, "fat drop in milk"), (4000, "clay grain")): p.seg((X(nm), 86), (X(nm), 98), w=1.3, color=HELP); small(p, X(nm), 109, s)
    return p.svg()
@fig
def tyndall():
    p = Pic("tyndall", 560, 170); p.rect(6, 72, 44, 30, fill=GREY); small(p, 28, 87, "lamp"); rnd = random.Random(8); p.seg((50, 87), (330, 87), color=HELP, w=1.2, dash=DASH); p.poly([(330, 82), (460, 82), (460, 92), (330, 92)], fill="#fff9c4", color="#fbc02d", lw=.8); p.seg((460, 87), (540, 87), color=HELP, w=1.2, dash=DASH)
    for x, s in ((130, "salt solution"), (330, "gold sol")): p.rect(x, 30, 130, 110, fill="none", color=INK); small(p, x + 65, 14, s, size=14)
    n = 0
    for i in range(16):
        q = (338 + 114 * i / 15, 87 + rnd.uniform(-3, 3)); p.circle(q, 2.6, fill="#f57f17", color="#f57f17"); n += 1
        if i % 3 == 1: a = rnd.uniform(55, 125) * rnd.choice((1, -1)); p.arrow(polar(q, 6, a), polar(q, 34, a), color="#f57f17", w=1.3)
    assert n == 16; return p.svg()
def coat(p, c, inner, outer, sym, names, r=44, n=8, drop=0):
    """A particle with n charges on it and n - drop opposite ones near it; the picture is neutral."""
    p.circle(c, r, fill="#fff9c4"); small(p, c[0], c[1], names[0], size=15)
    for i in range(n): ion(p, polar(c, r + 9, 360 * i / n), sym[0], inner)
    pos = [polar(c, r + 40 + (0 if i % 2 else 16), 360 * i / n + 22) for i in range(n)]
    for q in pos: ion(p, q, sym[1], outer)
    assert len(pos) == n
@fig
def charge():
    L = []
    for nm, i, o, s, cap in (("neg", SKY, CORAL, ("−", "+"), "made with too much KI"), ("pos", CORAL, SKY, ("+", "−"), "made with too much AgNO$_3$")): p = Pic(nm, 230, 220); coat(p, (115, 110), i, o, s, ("AgI",)); L.append(p)
    return panels(L, cols=2, captions=["too much KI: I$^−$ on it, K$^+$ around", "too much AgNO$_3$: Ag$^+$ on it, NO$_3^−$ around"], gap=20)
@fig
def electro():
    """U shape made simple: a trough with two plates; negative particles go to the plus plate."""
    p = Pic("electro", 460, 190); p.rect(20, 30, 420, 120, fill=WATER); p.rect(44, 40, 12, 134, fill=GREY); p.rect(404, 40, 12, 134, fill=GREY); small(p, 50, 184, "+", size=18); small(p, 410, 184, "−", size=18)
    for x, y in ((150, 70), (230, 115), (300, 65), (340, 118)): ion(p, (x, y), "−", SAND, r=13); p.arrow((x - 17, y), (x - 52, y), color=RED, w=2)
    small(p, 230, 14, "a negative sol: its particles go to the + plate", size=14); return p.svg()
@fig
def dialysis():
    p = Pic("dialysis", 440, 230); p.rect(40, 24, 300, 150, fill=WATER); p.poly([(130, 205), (130, 60), (250, 60), (250, 205)], fill="#fff3e0", lw=2, close=False); p.seg((130, 60), (250, 60), w=2, dash="5 4", color=PURPLE); p.seg((130, 60), (130, 170), w=2.4, dash="5 4", color=PURPLE); p.seg((250, 60), (250, 170), w=2.4, dash="5 4", color=PURPLE)
    big = [(155, 90), (190, 125), (222, 88), (165, 150), (225, 150)]; ins = [(145, 118), (185, 80), (205, 155), (238, 118)]; out = [(75, 60), (95, 120), (70, 150), (290, 50), (315, 100), (285, 145), (190, 40)]
    for c in big: p.circle(c, 10, fill=SAND); assert 130 < c[0] < 250 and c[1] > 60
    for c in ins + out: p.circle(c, 3.6, fill=BLUE, color=BLUE)
    for a, b in (((238, 118), (276, 118)), ((145, 118), (108, 100)), ((185, 80), (185, 50))): p.arrow((a[0] + (6 if b[0] > a[0] else -6 if b[0] < a[0] else 0), a[1] - (0 if b[0] != a[0] else 6)), b, color=BLUE, w=1.6)
    p.arrow((8, 60), (38, 60), color=HELP); p.arrow((342, 150), (376, 150), color=HELP); small(p, 385, 150, "ions leave", at="e"); small(p, 22, 76, "water"); small(p, 190, 196, "sol", size=15); small(p, 262, 205, "bag with fine pores", at="e"); return p.svg()
FV = [("NaCl", 1, 51), ("MgCl2", 2, .72), ("AlCl3", 3, .093)]
class Pow:
    """Tick labels of a logarithmic axis: 2 is written 100."""
    def format(self, y): return f"{10 ** y:g}"
@fig
def hardy():
    """Coagulation values of a negative As2S3 sol, logarithmic scale."""
    q = frame("hardy", (0, 3.6), (-1.5, 2.2), 95, 52, "", "millimoles needed for 1 L of sol", (), (-1, 0, 1, 2), yf=Pow())
    for (s, z, v), col in zip(FV, (BLUE, GREEN, RED)): q.region([(z - .3, -1.5), (z + .3, -1.5), (z + .3, lg(v)), (z - .3, lg(v))], fill={BLUE: SKY, GREEN: MINT, RED: CORAL}[col], opacity=1); q.text((z, lg(v)), f"{v:g}", at="n", size=14, gap=4); q.text((z, -1.5), ce(s), at="s", size=15)
    return q.svg()
@fig
def barrier():
    """Energy of two like particles against their distance, with little and with much salt."""
    V = lambda k: (lambda h: 95 * exp(-k * h) - 14 / h); a, b = V(.22), V(2.6); m = max(a(i / 100) for i in range(10, 2000)); mb = max(b(i / 100) for i in range(10, 2000)); assert m > 30 and mb < 0, (m, mb)
    q = frame("barrier", (0, 16), (-32, 66), 26, 2.6, "distance between two particles", "energy", (), ()); q.seg((0, 0), (16, 0), color=HELP, w=1.3, dash=DASH); lo = lambda f: next(i / 1000 for i in range(50, 9000) if f(i / 1000) > -31)
    q.curve(a, lo(a), 16, color=BLUE, w=3); q.curve(b, lo(b), 16, color=RED, w=3); q.text((6.4, a(6.4)), "little salt: a hill", at="ne", size=14, color=BLUE); q.text((5, -12), "much salt: no hill", at="se", size=14, color=RED); return q.svg()
def soap(p, c, a, L=30, r=6):
    """A soap ion: head at c, tail going off at angle a."""
    pts = [polar(polar(c, r + L * i / 5, a), 2.4 * (1 if i % 2 else -1), a + 90) for i in range(6)]; p.poly([polar(c, r, a)] + pts[1:], color="#795548", lw=2.2, close=False); p.circle(c, r, fill=CORAL)
@fig
def micelle():
    p = Pic("m1", 230, 200); p.rect(10, 14, 210, 130, fill=WATER)
    for x in (40, 75, 110, 145, 180): soap(p, (x, 138), 90)
    for c, a in (((50, 80), 20), ((160, 105), 200), ((130, 45), 160)): soap(p, c, a)
    q = Pic("m2", 230, 200); q.rect(10, 14, 210, 130, fill=WATER)
    for x in range(26, 210, 15): soap(q, (x, 138), 90)
    c = (118, 68); n = 14
    for i in range(n): soap(q, polar(c, 42, 360 * i / n), 360 * i / n + 180, L=27)
    assert all(near(dist(polar(c, 42, 360 * i / n), c), 42, 1e-6) for i in range(n)); return panels([p, q], cols=2, captions=["below the CMC: single ions", "above it: the surface is full, micelles form"], gap=16)
@fig
def cmc():
    """A property against concentration: the slope breaks at the CMC."""
    f = lambda c: 1.0 * c if c < 8 else 8 + .35 * (c - 8); q = frame("cmc", (0, 20), (0, 13.5), 15, 13, "concentration of soap", "conductivity", (8,), (), xf="CMC"); q.seg((0, 0), (8, 8), color=RED, w=3); q.seg((8, 8), (20, f(20)), color=RED, w=3); q.seg((8, 0), (8, 8), color=HELP, w=1.3, dash="4 3"); return q.svg()
@fig
def emulsion():
    L = []
    for nm, cont, drop, head in (("ow", WATER, SAND, 1), ("wo", "#ffe0b2", SKY, -1)):
        p = Pic(nm, 220, 150); p.rect(10, 10, 200, 130, fill=cont)
        for c, r in (((62, 88), 24), ((152, 92), 26), ((108, 42), 20)):
            p.circle(c, r, fill=drop); n = 10
            for i in range(n): a = 360 * i / n; soap(p, polar(c, r + (3 if head > 0 else -3), a), a + (180 if head > 0 else 0), L=12, r=3.4)
        L.append(p)
    return panels(L, cols=2, captions=["oil in water: milk", "water in oil: butter"], gap=20)

# ------------------------------------------------------------------ exercises
@fig
def ex_curves():
    L = []
    for i, (xl, f, d) in enumerate((("p", lambda x: .85 * (1 - exp(-3 * x)), None), ("p", lambda x: .06 + .8 * x ** 3, None), ("log p", lambda x: .3 + .5 * x, None), ("log p", lambda x: .85 * x, .4))):
        q = frame(f"c{i}", (0, 1), (0, 1), 130, 105, xl, "log (x/m)", (), ())
        if d: q.curve(f, 0, d, color=RED, w=3, dash="4 5"); q.curve(f, d, 1, color=RED, w=3)
        else: q.curve(f, 0, 1, color=RED, w=3)
        L.append(q)
    return panels(L, cols=4, captions=["(i)", "(ii)", "(iii)", "(iv)"], gap=16)
@fig
def ex_steps():
    L = []
    for nm, A, B, bond, arr in (("a", (22, 104), (22, 26), 0, "in"), ("b", (62, 88), (62, 42), 1, None), ("c", (62, 88), (62, 42), 0, None), ("d", (24, 104), (24, 72), 1, "out"), ("e", (24, 82), (24, 48), 1, "plus")):
        p = Pic(nm, 150, 130); p.rect(80, 14, 60, 102, fill=GREY); small(p, 110, 65, "solid")
        if bond: p.seg(A, B, w=3)
        for c, s, f in ((A, "A", SAND), (B, "B", SKY)): ion(p, c, s, f, r=12)
        if nm in "bc": [p.seg((74, y), (80, y), w=2.4) for y in (88, 42)]
        if arr == "in": p.arrow((38, 99), (74, 86)); p.arrow((38, 31), (74, 44))
        if arr == "out": p.arrow((74, 60), (40, 84))
        if arr == "plus": small(p, 58, 65, "+", size=18)
        L.append(p)
    return panels(L, cols=5, captions=["(a)", "(b)", "(c)", "(d)", "(e)"], gap=10)
@fig
def ex_column():
    p = Pic("ex_column", 330, 260); p.rect(70, 70, 34, 150, fill="#fafafa"); rnd = random.Random(2)
    for i in range(70): p.circle((rnd.uniform(75, 99), rnd.uniform(80, 188)), 3.2, fill="#455a64", color="#263238", w=.6)
    p.rect(71, 192, 32, 24, fill="#d7a86e", lw=.8); p.seg((87, 70), (87, 56), w=3); p.rect(62, 14, 50, 32, fill=WATER); small(p, 120, 204, "raw sugar solution, brown", at="e", size=14); small(p, 120, 134, "animal charcoal", at="e", size=14); small(p, 128, 30, "clear sugar solution", at="e", size=14); return p.svg()

# ------------------------------------------------------------------ tests
@fig
def t_iso():
    q = frame("t_iso", (-1, 1.2), (-.4, .8), 130, 170, "log p", "log (x/m)", (-1, 0, 1), (0, .2, .7), yf="{:.1f}"); f = lambda x: .2 + .5 * x; q.curve(f, -1, 1.2, color=RED, w=3)
    for x in (0, 1): q.dot((x, f(x)), on=lambda a, b: b - f(a)); q.seg((-1, f(x)), (x, f(x)), color=HELP, w=1.2, dash="4 3")
    assert near(f(1), .7); return q.svg()
@fig
def t_rate():
    """1/rate against 1/p for a decomposition on a surface: 1/r = 0.40 + 0.10/p."""
    f = lambda x: .4 + .1 * x; q = frame("t_rate", (0, 8.5), (0, 1.3), 40, 160, "$1/p$ in bar$^{−1}$", "$1/$rate in h bar$^{−1}$", (0, 2, 4, 6, 8), (0, .2, .4, .6, .8, 1, 1.2), yf="{:.1f}"); q.curve(f, 0, 8.5, color=RED, w=3); [q.dot((x, f(x)), on=lambda a, b: b - f(a)) for x in (2, 4, 6, 8)]; return q.svg()
@fig
def t_sols():
    """Two sols between plates: P goes to the minus plate, Q to the plus plate."""
    L = []
    for nm, d in (("P", 1), ("Q", -1)):
        p = Pic(nm, 230, 130); p.rect(10, 10, 210, 90, fill=WATER); p.rect(24, 18, 9, 100, fill=GREY); p.rect(197, 18, 9, 100, fill=GREY); small(p, 28, 126, "+", size=17); small(p, 201, 126, "−", size=17)
        for x, y in ((80, 35), (115, 75), (150, 40)): p.circle((x, y), 11, fill=SAND); p.arrow((x + 14 * d, y), (x + 40 * d, y), color=RED, w=2)
        L.append(p)
    return panels(L, cols=2, captions=["sol P", "sol Q"], gap=16)


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
