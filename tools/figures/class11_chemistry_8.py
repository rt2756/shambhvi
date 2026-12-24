"""Figures for class 11 chemistry Ch 8, Organic chemistry: some basic principles and techniques. Structures are drawn with
org.py, which checks the valency of every atom, the formula and charge of every molecule, and that each curly arrow moves
electrons that are really there. tools/verify/class11_chemistry_8.py reads the same molecules into RDKit.
Added here and worth sharing: hook() (half-headed arrow for one electron), lobe() (orbital lobe), glassware."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from org import *
from org import ang, bez, dist, step, unit

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class11", "chemistry", "8")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
GROUPS.update({
    "CHO": ("[C]HO", "OH[C]", [("C", 0, 1), ("O", 0, 0)], [(0, 1, 2)]),
    "CONH2": ("[C]ONH_{2}", "H_{2}NO[C]", [("C", 0, 0), ("O", 0, 0), ("N", 0, 2)], [(0, 1, 2), (0, 2, 1)]),
    "COOCH3": ("[C]OOCH_{3}", "H_{3}COO[C]", [("C", 0, 0), ("O", 0, 0), ("O", 0, 0), ("C", 0, 3)], [(0, 1, 2), (0, 2, 1), (2, 3, 1)]),
    "N(C2H5)2": ("[N](C_{2}H_{5})_{2}", "(C_{2}H_{5})_{2}[N]", [("N", 0, 0), ("C", 0, 2), ("C", 0, 3), ("C", 0, 2), ("C", 0, 3)], [(0, 1, 1), (1, 2, 1), (0, 3, 1), (3, 4, 1)])})
PINK, SKY, SAND, GLASS, WATER = "#f8bbd0", "#bbdefb", "#ffe0b2", "#546e7a", "#b3e5fc"


# ------------------------------------------------------------------------------- helpers
def mk(cap, build, formula, smiles, q=0, gives=None, **kw):
    m = Mol(cap=cap, **kw); build(m); return m.done(formula, q=q, smiles=smiles, gives=gives)

def zig(m, n, up=True, at=(0, 0)):
    ids = [m.atom(at=at)]
    for k in range(n - 1): ids.append(m.go(ids[-1], 30 if (k % 2 == 0) == up else -30))
    return ids

def ph(cap, subs, formula, smiles): return mk(cap, lambda m: m.benzene(subs=subs), formula, smiles)

def hook(cv, p, q, bend, color=RED, w=1.9):
    """A half-headed (fish-hook) arrow from p to q: one electron moves. + bend curves to the left of the straight path."""
    a, d = ang(p, q), dist(p, q); off = bend * d * 4 / 3; s = 1 if bend > 0 else -1
    c1 = step(step(p, a, .18 * d), a + 90, off); c2 = step(step(p, a, .82 * d), a + 90, off); back = ang(q, c2)
    cv.path([p, c1, c2, q], color, w); cv.poly([q, step(step(q, back, 9), back - 90 * s, 5.5), step(q, back, 7)], color)

def lobe(cv, c, angle, length, wide, fill, stroke=GREY):
    """One lobe of a p or hybrid orbital: a teardrop from c, pointing along angle."""
    ps = [step(c, angle, 0)]
    for k in range(1, 24):
        t = math.pi * k / 24; x = length * (1 - math.cos(t)) / 2; y = wide / 2 * math.sin(t) * (.35 + .65 * x / length) * 1.15
        ps.append(step(step(c, angle, x), angle + 90, y))
    ps.append(step(c, angle, length))
    for k in range(23, 0, -1):
        t = math.pi * k / 24; x = length * (1 - math.cos(t)) / 2; y = wide / 2 * math.sin(t) * (.35 + .65 * x / length) * 1.15
        ps.append(step(step(c, angle, x), angle - 90, y))
    cv.poly(ps, fill, stroke, 1.2)

def arrow(cv, p, q, color=INK, w=1.8, head=8):
    a = ang(p, q); cv.line(p, step(q, a, -head + 1), color, w); b = step(q, a, -head); cv.poly([q, step(b, a + 90, head * .5), step(b, a - 90, head * .5)], color)

def lead(cv, p, q, text, anchor="start", size=13):
    """A label at p with a thin line to the thing at q."""
    cv.line(p, q, GREY, 1); cv.text((p[0] + (4 if anchor == "start" else -4 if anchor == "end" else 0), p[1]), text, size, INK, anchor)

def ellipse(cv, c, rx, ry, color=INK, w=1.4, fill=None):
    k = .5523; x, y = c
    ps = [(x + rx, y), (x + rx, y + k * ry), (x + k * rx, y + ry), (x, y + ry), (x - k * rx, y + ry), (x - rx, y + k * ry), (x - rx, y), (x - rx, y - k * ry), (x - k * rx, y - ry), (x, y - ry), (x + k * rx, y - ry), (x + rx, y - k * ry), (x + rx, y)]
    if fill: cv.poly([bez(ps[j:j + 4], t / 8) for j in range(0, 12, 3) for t in range(8)], fill)
    cv.path(ps, color, w)


# ------------------------------------------------------------------------------- shapes and pi bonds
@fig
def shapes():
    p = Page("shapes", OUT)
    def ch4(m):
        c = m.atom("C"); m.go(c, 90, "H"); m.go(c, 200, "H"); m.go(c, 285, "H", style="wedge"); m.go(c, 335, "H", style="dash")
    def c2h4(m):
        a = m.atom("C"); b = m.go(a, 0, "C", 2, len=1.3)
        for x, w in ((a, 120), (a, 240), (b, 60), (b, 300)): m.go(x, w, "H")
    def c2h2(m):
        a = m.atom("C"); b = m.go(a, 0, "C", 3, len=1.2); m.go(a, 180, "H"); m.go(b, 0, "H")
    return p.row([mk("methane, sp^{3}\ntetrahedral, 109.5°", ch4, "CH4", "C"), mk("ethene, sp^{2}\nflat, about 120°", c2h4, "C2H4", "C=C"), mk("ethyne, sp\nstraight line, 180°", c2h2, "C2H2", "C#C")], gap=60)


@fig
def pi_overlap():
    """Parallel p orbitals overlap; turned through 90 degrees they do not."""
    p = Page("pi_overlap", OUT); cv = Canvas()
    for x0, turned, cap in ((0, False, "p orbitals parallel: they overlap, π bond"), (330, True, "one end turned by 90°: no overlap, no π bond")):
        a, b = (x0, 0), (x0 + 84, 0)
        if not turned:
            ellipse(cv, (x0 + 42, 34), 60, 15, "#f48fb1", 1.2, "#fce4ec"); ellipse(cv, (x0 + 42, -34), 60, 15, "#90caf9", 1.2, "#e3f2fd")
        lobe(cv, a, 90, 56, 34, PINK); lobe(cv, a, 270, 56, 34, SKY)
        if not turned: lobe(cv, b, 90, 56, 34, PINK); lobe(cv, b, 270, 56, 34, SKY)
        else: lobe(cv, b, 35, 50, 30, PINK); lobe(cv, b, 215, 50, 30, SKY)
        cv.line((a[0] + 9, 0), (b[0] - 9, 0), INK, 2.4); cv.text(a, "C", 16, bold=True); cv.text(b, "C", 16, bold=True)
        cv.text((x0 + 42, -78), cap, 13)
    return p.add(cv)


@fig
def three_ways():
    p = Page("three_ways", OUT)
    def full(m):
        c = [m.atom("C")]
        for k in range(3): c.append(m.go(c[-1], 0, "C", len=1.15))
        m.go(c[0], 180, "H")
        for k in range(4): m.go(c[k], 270, "H"); m.go(c[k], 90, "Br" if k == 1 else "H")
        m.go(c[3], 0, "H")
    def line(m): c = zig(m, 4); m.go(c[1], 90, "Br")
    p.row([mk("complete", full, "C4H9Br", "CCC(C)Br"), Say("CH_{3}CHBrCH_{2}CH_{3}\n(condensed)", 16), mk("bond-line", line, "C4H9Br", "CCC(C)Br")], gap=34)
    return p


@fig
def read_line():
    """The hidden hydrogens of a bond-line formula."""
    p = Page("read_line", OUT)
    def plain(m): c = zig(m, 5); m.b[1]["o"] = 2; m.b[1]["side"] = -1; m.go(c[3], 90, "OH")
    def full(m):
        c = [m.atom("CH3")]
        for a, s, o in ((30, "CH", 1), (-30, "CH", 2), (30, "CH", 1), (-30, "CH3", 1)): c.append(m.go(c[-1], a, s, o, len=1.5, side=0))
        m.go(c[3], 90, "OH", len=1.1)
    return p.row([mk("what you draw", plain, "C5H10O", "CC=CC(C)O"), To("read the corners", w=130), mk("what it means", full, "C5H10O", "CC=CC(C)O")], gap=20)


@fig
def rings_line():
    p = Page("rings_line", OUT); r = lambda n, s, cap: mk(cap, lambda m: m.ring(n, start=90 if n != 4 else 45), f"C{n}H{2 * n}", s)
    return p.row([r(3, "C1CC1", "cyclopropane"), r(5, "C1CCCC1", "cyclopentane"), r(6, "C1CCCCC1", "cyclohexane"),
                  mk("chlorocyclohexane", lambda m: m.go(m.ring(6)[1], 30, "Cl"), "C6H11Cl", "ClC1CCCCC1")], gap=26)


def naph(m, d1=(5, 1, 3), d2=(0, 2)):
    r = m.ring(6, double=d1); s = math.sqrt(3)
    n = [m.atom(at=(s, 1)), m.atom(at=(1.5 * s, .5)), m.atom(at=(1.5 * s, -.5)), m.atom(at=(s, -1))]
    m.rings.append(((s * L, 0), set(n) | {r[1], r[2]}))
    m.bond(r[1], n[0])
    for k in range(3): m.bond(n[k], n[k + 1], 2 if k in d2 else 1)
    m.bond(n[3], r[2]); return r, n

@fig
def families():
    p = Page("families", OUT); w = 128
    p.say("Alicyclic (rings that behave like open chains)", 14, BLUE, bold=True)
    p.grid([[mk("cyclohexane", lambda m: m.ring(6), "C6H12", "C1CCCCC1"), mk("cyclohexene", lambda m: m.ring(6, double=(1,)), "C6H10", "C1CCC=CC1"),
             mk("tetrahydrofuran\n(heterocyclic)", lambda m: m.ring(5, specs={0: "O"}), "C4H8O", "C1CCOC1")]], w, space=20)
    p.say("Aromatic, with a benzene ring (benzenoid)", 14, BLUE, bold=True)
    p.grid([[ph("benzene", {}, "C6H6", "c1ccccc1"), ph("aniline", {0: "NH2"}, "C6H7N", "Nc1ccccc1"), mk("naphthalene", naph, "C10H8", "c1ccc2ccccc2c1")]], w, space=20)
    p.say("Aromatic, without a benzene ring", 14, BLUE, bold=True)
    p.grid([[mk("tropone\n(non-benzenoid)", lambda m: m.go(m.ring(7, double=(1, 3, 5))[0], 90, "O", 2), "C7H6O", "O=c1cccccc1"), mk("furan", lambda m: m.ring(5, specs={0: "O"}, double=(1, 3)), "C4H4O", "c1ccoc1"),
             mk("thiophene", lambda m: m.ring(5, specs={0: "S"}, double=(1, 3)), "C4H4S", "c1ccsc1"), mk("pyridine", lambda m: m.ring(6, specs={0: "N"}, double=(0, 2, 4)), "C5H5N", "c1ccncc1")]], w)
    return p


# ------------------------------------------------------------------------------- names
def octane_a(m, labels, color):
    """5-ethyl-2-methyloctane with locants."""
    c = zig(m, 8); m.go(c[1], 90); e = m.go(c[4], 270); m.go(e, 330)
    for k, i in enumerate(c):
        x, y = m.a[i]["p"]; up = k % 2 == 1
        if k == 1: at = (x / L + .28, y / L - .38)
        elif k == 4: at = (x / L - .02, y / L + .42)
        else: at = (x / L, y / L + (.36 if up else -.4))
        m.note(at, str(labels[k]), 13, color, bold=True)

@fig
def number_ends():
    p = Page("number_ends", OUT); s = "CCCC(CC)CCC(C)C"
    p.row([mk("from the left: branches on 2 and 5 (right)", lambda m: octane_a(m, range(1, 9), GREEN), "C11H24", s),
           mk("from the right: branches on 4 and 7 (wrong)", lambda m: octane_a(m, range(8, 0, -1), RED), "C11H24", s)], gap=36)
    return p


@fig
def alkyls():
    p = Page("alkyls", OUT)
    def g(cap, b, f): m = Mol(cap=cap); b(m); return m.done(f)
    def iso3(m): c = m.go(m.atom("R", color=RED), 0); m.go(c, 60); m.go(c, -60)
    def sec4(m): c = m.go(m.atom("R", color=RED), 0); m.go(c, -60); d = m.go(c, 60); m.go(d, 0)
    def iso4(m): c = m.go(m.atom("R", color=RED), 30); d = m.go(c, -30); m.go(d, 30); m.go(d, 270)
    def neo(m): c = m.go(m.atom("R", color=RED), 30); d = m.go(c, -30); m.go(d, 40); m.go(d, 270); m.go(d, -30)
    def tert(m): c = m.go(m.atom("R", color=RED), 0); m.go(c, 0); m.go(c, 90); m.go(c, 270)
    return p.grid([[g("isopropyl\n(propan-2-yl)", iso3, "C3H7R"), g("sec-butyl\n(butan-2-yl)", sec4, "C4H9R"), g("isobutyl\n(2-methylpropyl)", iso4, "C4H9R")],
                   [g("tert-butyl\n(1,1-dimethylethyl)", tert, "C4H9R"), g("neopentyl\n(2,2-dimethylpropyl)", neo, "C5H11R")]], 168)

@fig
def ring_alkyl():
    p = Page("ring_alkyl", OUT)
    def a(m): r = m.ring(6); m.go(r[1], 30); c = m.go(r[3], 270); c = m.go(c, 210); m.go(c, 270); m.note((.45, .28), "1", 12, BLUE); m.note((.45, -.25), "2", 12, BLUE); m.note((0, -.6), "3", 12, BLUE)
    def b(m): r = m.ring(6); m.go(r[1], 60); m.go(r[1], 0); c = m.go(r[3], 270); m.go(c, 210); m.note((.45, .28), "1", 12, BLUE); m.note((.45, -.25), "2", 12, BLUE); m.note((0, -.6), "3", 12, BLUE)
    return p.row([mk("1-methyl-3-propylcyclohexane", a, "C10H20", "CCCC1CCCC(C)C1"), mk("3-ethyl-1,1-dimethylcyclohexane", b, "C10H20", "CCC1CCCC(C)(C)C1")], gap=50)


NN = "[N+](=O)[O-]"
@fig
def arene_names():
    p = Page("arene_names", OUT)
    p.row([ph("1-chloro-2,4-dinitrobenzene", {0: "Cl", 1: "NO2", 3: "NO2"}, "C6H3ClN2O4", f"Clc1ccc({NN})cc1{NN}"),
           ph("2-chloro-1-methyl-4-nitrobenzene", {0: "CH3", 1: "Cl", 3: "NO2"}, "C7H6ClNO2", f"Cc1ccc({NN})cc1Cl")], gap=26, space=22)
    return p.row([ph("2-chloro-4-methylanisole", {0: "OCH3", 1: "Cl", 3: "CH3"}, "C8H9ClO", "COc1ccc(C)cc1Cl"), ph("4-ethyl-2-methylaniline", {0: "NH2", 1: "CH3", 3: "C2H5"}, "C9H13N", "CCc1ccc(N)c(C)c1"),
           ph("3,4-dimethylphenol", {0: "OH", 2: "CH3", 3: "CH3"}, "C8H10O", "Cc1ccc(O)cc1C")], gap=26)


@fig
def omp():
    p = Page("omp", OUT); f = lambda cap, k, s: ph(cap, {0: "CH3", k: "Cl"}, "C7H7Cl", s)
    return p.row([f("1,2- or ortho (o)", 1, "Cc1ccccc1Cl"), f("1,3- or meta (m)", 2, "Cc1cccc(Cl)c1"), f("1,4- or para (p)", 3, "Cc1ccc(Cl)cc1")], gap=34)


# ------------------------------------------------------------------------------- isomerism
@fig
def isomer_tree():
    p = Page("isomer_tree", OUT); cv = Canvas()
    def box(x, y, t, col, w): 
        cv.poly([(x - w / 2, y - 15), (x + w / 2, y - 15), (x + w / 2, y + 15), (x - w / 2, y + 15)], col, GREY, 1); cv.text((x, y), t, 13)
    def join(x, y, kids, yk):
        m = (y - 15 + yk + 15) / 2; cv.line((x, y - 15), (x, m), GREY, 1.5); cv.line((min(kids + [x]), m), (max(kids + [x]), m), GREY, 1.5)
        for k in kids: cv.line((k, m), (k, yk + 15), GREY, 1.5)
    box(290, 170, "Isomerism", "#eceff1", 110); join(290, 170, [180, 480], 105); box(180, 105, "Structural: different joining", SKY, 200); box(480, 105, "Stereo: same joining, different space", PINK, 250)
    join(180, 105, [30, 130, 235, 345], 40); join(480, 105, [445, 555], 40)
    for x, t, w in ((30, "chain", 80), (130, "position", 90), (235, "functional", 90), (345, "metamerism", 96)): box(x, 40, t, SKY, w)
    for x, t, w in ((445, "geometrical", 92), (555, "optical", 80)): box(x, 40, t, PINK, w)
    return p.add(cv)


@fig
def cis_trans():
    p = Page("cis_trans", OUT)
    def cis(m): a = m.atom("C"); b = m.go(a, 0, "C", 2, len=1.3); m.go(a, 120, "CH3", side="l"); m.go(a, 240, "H"); m.go(b, 60, "CH3", side="r"); m.go(b, 300, "H")
    def tra(m): a = m.atom("C"); b = m.go(a, 0, "C", 2, len=1.3); m.go(a, 120, "CH3", side="l"); m.go(a, 240, "H"); m.go(b, 60, "H"); m.go(b, 300, "CH3", side="r")
    return p.row([mk("cis-but-2-ene\n(277 K)", cis, "C4H8", "C/C=C\\C"), mk("trans-but-2-ene\n(274 K)", tra, "C4H8", "C/C=C/C")], gap=80)


@fig
def mirror_pair():
    p = Page("mirror_pair", OUT)
    def left(m): c = m.atom("C"); m.go(c, 90, "OH", side="r"); m.go(c, 200, "CH3", side="l"); m.go(c, 285, "C2H5", style="wedge", side="r"); m.go(c, 340, "H", style="dash")
    def right(m): c = m.atom("C"); m.go(c, 90, "OH", side="r"); m.go(c, -20, "CH3", side="r"); m.go(c, 255, "C2H5", style="wedge", side="l"); m.go(c, 200, "H", style="dash")
    return p.row([mk("", left, "C4H10O", MIR[0]), Mirror(130), mk("", right, "C4H10O", MIR[1])], gap=30)
MIR = ("CC[C@@H](C)O", "CC[C@H](C)O")


# ------------------------------------------------------------------------------- fission, intermediates, arrows
@fig
def fission():
    p = Page("fission", OUT); u, v = Page(p.name, OUT), Page(p.name, OUT)
    def tbu(m):
        c = m.atom("C"); 
        for a in (90, 180, 270): m.go(c, a, "CH3", side="l" if a == 180 else "r")
        x = m.go(c, 0, "Br", len=1.4); m.push(("b", c, x), ("a", x), bend=.55)
    def cat(m):
        c = m.atom("C", q=1, qat=45)
        for a in (90, 180, 270): m.go(c, a, "CH3", side="l" if a == 180 else "r")
    br = mk(None, lambda m: m.atom("Br", q=-1, lp=[0, 90, 180, 270], qat=45), "Br", "[Br-]", q=-1)
    p.say("Heterolysis: both electrons go to one atom", 15, BLUE, bold=True)
    p.row([mk(None, tbu, "C4H9Br", "CC(C)(C)Br", gives="C[C+](C)C.[Br-]"), To(), mk(None, cat, "C4H9", "C[C+](C)C", q=1), Plus(), br], gap=18, space=26)
    p.say("Homolysis: one electron to each atom (half-headed arrows)", 15, BLUE, bold=True)
    def cl2(m):
        a = m.atom("Cl"); b = m.go(a, 0, "Cl", len=1.9); mid = L * .95
        m.extra.append(lambda cv: (hook(cv, (mid - 4, 5), (7, 11), -.5), hook(cv, (mid + 4, 5), (1.9 * L - 7, 11), .5)))
    r = lambda: mk(None, lambda m: m.atom("Cl", rad=True, qat=0), "Cl", "[Cl]")
    return p.row([mk(None, cl2, "Cl2", "ClCl"), To("heat or light"), r(), Plus(), r()], gap=18)


@fig
def three_shapes():
    """Methyl cation and radical (flat) and methyl anion (pyramid)."""
    p = Page("three_shapes", OUT); cv = Canvas()
    for x0, kind in ((0, "+"), (190, "."), (380, "-")):
        c = (x0, 0)
        if kind != "-":
            lobe(cv, c, 90, 54, 32, "#ffffff" if kind == "+" else PINK); lobe(cv, c, 270, 54, 32, "#ffffff" if kind == "+" else PINK)
            hs = [(180, 50, "-"), (-22, 48, "wedge"), (22, 48, "dash")]
        else:
            lobe(cv, c, 90, 58, 36, PINK); hs = [(200, 50, "-"), (-68, 44, "wedge"), (-24, 48, "dash")]
        for a, d, st in hs:
            q = step(c, a, d); s = step(c, a, 10); e = step(c, a, d - 9)
            if st == "-": cv.line(s, e, INK, 2)
            elif st == "wedge": cv.poly([s, step(e, a + 90, 4.6), step(e, a - 90, 4.6)], INK)
            else:
                for k in range(1, 8): z = step(s, a, dist(s, e) * k / 7); cv.line(step(z, a + 90, 4.6 * k / 7), step(z, a - 90, 4.6 * k / 7), INK, 1.5)
            cv.text(q, "H", 16)
        cv.text(c, "C", 16, bold=True)
        n = {"+": 0, ".": 1, "-": 2}[kind]
        for k in range(n): cv.circle((x0 + (k - (n - 1) / 2) * 9, 38), 2.4, RED, .1, RED)
        name = {"+": ("CH_{3}^{+}  carbocation", "flat, sp^{2}, empty p orbital", "6 electrons round C"), ".": ("•CH_{3}  free radical", "flat (nearly), sp^{2}, one electron in p", "7 electrons round C"),
                "-": ("CH_{3}^{−}  carbanion", "pyramid, sp^{3}, lone pair", "8 electrons round C")}[kind]
        for k, t in enumerate(name): cv.text((x0, -76 - 18 * k), t, 14 if k == 0 else 12, BLUE if k == 0 else INK, bold=k == 0)
    return p.add(cv)


def allyl(m, stage=0, arrows=True):
    a = m.atom("CH2", q=0 if stage == 0 else 1, side="l", qat=90); b = m.go(a, 30, "CH", 2 if stage == 0 else 1, len=1.3, side=0); c = m.go(b, -30, "CH2", 1 if stage == 0 else 2, len=1.3, side="r", q=1 if stage == 0 else 0, qat=90)
    if arrows: m.push(("b", a, b), ("b", b, c), bend=.6)

@fig
def arrow_moves():
    p = Page("arrow_moves", OUT)
    p.say("1. A bond pair (π) becomes the next bond", 14, BLUE)
    p.row([mk(None, allyl, "C3H5", "C=C[CH2+]", q=1, gives="[CH2+]C=C"), Res(), mk(None, lambda m: allyl(m, 1, False), "C3H5", "[CH2+]C=C", q=1)], space=22)
    p.say("2. A lone pair becomes a bond", 14, BLUE)
    def mm(m, st):
        c = m.atom("CH2", q=1 - st, qat=90, side="l"); o = m.go(c, 0, "O", 1 + st, len=1.5, side=0, q=st, qat=270, lp=[90, 270] if st == 0 else [90]); 
        m.go(o, -25, "CH3", len=1.3)
        if st == 0: m.push(("lp", o, 90), ("b", c, o), bend=-.7)
    p.row([mk(None, lambda m: mm(m, 0), "C2H5O", "CO[CH2+]", q=1, gives="C[O+]=C"), Res(), mk(None, lambda m: mm(m, 1), "C2H5O", "C[O+]=C", q=1)], space=22)
    p.say("3. A bond pair becomes a lone pair on one atom", 14, BLUE)
    def co(m, st):
        c = m.atom("C", q=st, qat=180); m.go(c, 135, "H"); m.go(c, 225, "H"); o = m.go(c, 0, "O", 2 - st, len=1.3, side=0, q=-st, qat=45, lp=[60, -60] if st == 0 else [0, 90, 270])
        if st == 0: m.push(("b", c, o), ("a", o), bend=.7)
    return p.row([mk(None, lambda m: co(m, 0), "CH2O", "C=O", gives="[CH2+][O-]"), Res(), mk(None, lambda m: co(m, 1), "CH2O", "[CH2+][O-]")])


@fig
def attack():
    """Nucleophile (hydroxide) meets electrophile (tert-butyl cation)."""
    p = Page("attack", OUT)
    def a(m):
        o = m.atom("OH", at=(-2.4, 0), q=-1, lp=[0, 90, 270], qat=45, side="l"); c = m.atom("C", q=1, qat=45)
        for w in (110, 250): m.go(c, w, "CH3", side="r")
        m.go(c, 0, "CH3", side="r"); m.push(("lp", o, 0), ("a", c), bend=.3)
        m.note((-2.4, -1.05), "nucleophile", 13, RED); m.note((0.1, -1.85), "electrophile", 13, BLUE)
    def b(m):
        c = m.atom("C"); m.go(c, 180, "OH", side="l")
        for w in (90, 0, 270): m.go(c, w, "CH3", side="r")
    return p.row([mk(None, a, "C4H10O", "[OH-].C[C+](C)C", gives="CC(C)(C)O"), To(), mk(None, b, "C4H10O", "CC(C)(C)O")], gap=20)


# ------------------------------------------------------------------------------- electron effects
@fig
def inductive():
    p = Page("inductive", OUT); cv = Canvas(); xs = [0, 78, 156, 234, 312]; n = ["C", "C", "C", "C", "Cl"]
    for a, b, w in zip(xs[1:], xs, (1.2, 1.5, 2.2, 3.4)):
        cv.line((b + 12, 0), (a - 12, 0), INK, 2); m = (a + b) / 2; s = 3 + 2 * w; cv.poly([(m + s, 0), (m - s * .7, s * .8), (m - s * .7, -s * .8)], RED)
    for x, t in zip(xs, n): cv.text((x, 0), t, 18, HAL if t == "Cl" else INK, bold=True)
    for x, t, c in zip(xs, ("≈ 0", "δδδ+", "δδ+", "δ+", "δ−"), (GREY, BLUE, BLUE, BLUE, RED)): cv.text((x, 24), t, 14, c)
    for x, t in zip(xs[:-1], ("C4", "C3", "C2", "C1")): cv.text((x, -24), t, 13, GREY)
    return p.add(cv)


@fig
def benzene_res():
    p = Page("benzene_res", OUT)
    def k(st, arrows=False):
        def b(m):
            r, _ = m.benzene(double=(0, 2, 4) if st == 0 else (1, 3, 5))
            if arrows:
                for j in (0, 2, 4): m.push(("b", r[j], r[(j + 1) % 6]), ("b", r[(j + 1) % 6], r[(j + 2) % 6]), bend=-.55)
        return b
    h = Canvas(); ps = [step((0, 0), 90 - 60 * j, L) for j in range(6)]
    for j in range(6): h.line(ps[j], ps[(j + 1) % 6], INK, 2)
    h.circle((0, 0), 20, INK, 1.8, "none")
    class Hyb:
        def draw(self): c = Canvas(); c.merge(h, 0, 0); return c
    q = Page(p.name, OUT); u = Page(p.name, OUT)
    q.row([mk(None, k(0, True), "C6H6", "c1ccccc1", gives="c1ccccc1"), Res(), mk(None, k(1), "C6H6", "c1ccccc1")]).say("two structures on paper", 14)
    u.row([Hyb()]).say("the real molecule:", 14, space=4).say("six equal bonds, 139 pm", 14)
    return p.beside([q, u], gap=56)


def xo2(m, x, st):
    """R-X(O)O-: st 0/1 = which oxygen carries the charge. x = 'N' (nitromethane) or 'C' (acetate)."""
    a = m.atom("CH3", side="l"); c = m.go(a, 0, x, q=1 if x == "N" else 0, qat=90, len=1.2)
    u = m.go(c, 50, "O", 2 - st, side=0, len=1.1, q=-st, lp=[140, 320] if st == 0 else [140, 50, 320], qat=0 if st else None)
    d = m.go(c, -50, "O", 1 + st, side=0, len=1.1, q=st - 1, lp=[220, -50, 40] if st == 0 else [220, 40], qat=0 if not st else None)
    if st == 0: m.push(("lp", d, 220), ("b", c, d), bend=.7); m.push(("b", c, u), ("a", u), bend=.7)

@fig
def two_o():
    p = Page("two_o", OUT); a, b = Page(p.name, OUT), Page(p.name, OUT)
    a.row([mk(None, lambda m: xo2(m, "N", 0), "CH3NO2", "C[N+](=O)[O-]", gives="C[N+](=O)[O-]"), Res(), mk(None, lambda m: xo2(m, "N", 1), "CH3NO2", "C[N+](=O)[O-]")], space=16).say("nitromethane", 14)
    b.row([mk(None, lambda m: xo2(m, "C", 0), "C2H3O2", "CC(=O)[O-]", q=-1, gives="CC(=O)[O-]"), Res(), mk(None, lambda m: xo2(m, "C", 1), "C2H3O2", "CC(=O)[O-]", q=-1)], space=16).say("acetate ion", 14)
    return p.beside([a, b], gap=60)


def ringres(kind, st, arrows=True, cap=None):
    """Resonance structures of a ring with one group. kind: NH2, OH (donors), NO2, CHO (acceptors), CH2 (benzylic cation)."""
    donor = kind in ("NH2", "OH"); D = {0: (0, 2, 4), 1: (2, 4), 2: (1, 4), 3: (1, 3), 4: (1, 3, 5)}[st]; mid = 1 <= st <= 3
    m = Mol(cap=cap); r = m.ring(6, double=D); at = {1: r[1], 2: r[3], 3: r[5]}.get(st)
    if at is not None: m.a[at].update(q=-1 if donor else 1, qat={1: 30, 2: 270, 3: 150}[st])
    ex = 2 if mid else 1; f, q = {"NH2": ("C6H7N", 0), "OH": ("C6H6O", 0), "NO2": ("C6H5NO2", 0), "CHO": ("C7H6O", 0), "CH2": ("C7H7", 1)}[kind]
    if donor:
        x = m.go(r[0], 90, kind, ex, side=0, q=1 if mid else 0, qat=125 if mid else None, lp=[] if (mid and kind == "NH2") else [35] if kind == "NH2" else [90] if mid else [35, 90])
        m.a[x]["side"] = "r"
        if kind == "OH" and not mid: m.a[x]["lp"] = [90, 180]
        if kind == "NH2" and not mid: m.a[x]["lp"] = [180]
        if arrows and st == 0: m.push(("lp", x, 180), ("b", r[0], x), bend=-.75); m.push(("b", r[0], r[1]), ("a", r[1]), bend=-.8)
        if arrows and mid:
            nx = {1: (1, 2, 3), 2: (3, 4, 5)}.get(st)
            if nx: i, j, k = (r[n] for n in nx); m.push(("q", i), ("b", i, j), bend=-.6); m.push(("b", j, k), ("a", k), bend=-.8)
    else:
        if kind == "CH2": x = m.go(r[0], 90, "CH2", ex, side=0, q=0 if mid else 1, qat=90); m.a[x]["side"] = "r"
        else:
            x = m.go(r[0], 90, {"NO2": "N", "CHO": "CH"}[kind], ex, side=0, q=1 if kind == "NO2" else 0, qat=90)
            if kind == "CHO": m.a[x]["side"] = "l"
            o = m.go(x, 30, "O", 1 if mid else 2, side=0, len=1.1, q=-1 if mid else 0, qat=30)
            if kind == "NO2": m.go(x, 150, "O", 1, len=1.1, q=-1, qat=150)
        if arrows and st == 0:
            m.push(("b", r[0], r[1]), ("b", r[0], x), bend=-.8)
            if kind != "CH2": m.push(("b", x, o), ("a", o), bend=-.7)
        nx = {1: (2, 3, 1), 2: (4, 5, 3)}.get(st)
        if arrows and nx: j, k, i = (r[n] for n in nx); m.push(("b", j, k), ("b", i, j), bend=.6)
    def smi(s):
        if s in (0, 4): return {"NH2": "Nc1ccccc1", "OH": "Oc1ccccc1", "NO2": f"{NN}c1ccccc1".replace(NN, "O=[N+]([O-])"), "CHO": "O=Cc1ccccc1", "CH2": "[CH2+]c1ccccc1"}[kind]
        head = {"NH2": "[NH2+]=", "OH": "[OH+]=", "NO2": "[O-][N+]([O-])=", "CHO": "[O-]C=", "CH2": "C="}[kind]; c = "[CH-]" if donor else "[CH+]"
        return head + (f"C1C=CC=C{c}1" if s != 2 else f"C1C=C{c}C=C1")
    return m.done(f, q=q, smiles=smi(st), gives=smi(st + 1) if m.arrows else None)

def ring_row(name, kind, last=True):
    p = Page(name, OUT); it = []
    for st in range(5 if last else 4):
        if st: it.append(Res(30))
        it.append(ringres(kind, st))
    return p.row(it, gap=9)

@fig
def aniline_res(): return ring_row("aniline_res", "NH2")
@fig
def nitro_res(): return ring_row("nitro_res", "NO2")
@fig
def phenol_res(): return ring_row("phenol_res", "OH")
@fig
def benzal_res(): return ring_row("benzal_res", "CHO")
@fig
def benzyl_res(): return ring_row("benzyl_res", "CH2")


def enal(m, st, tail="H"):
    """CH2=CH-CHO (tail H) or CH3CH=CH-CHO (tail CH3). st 0 neutral, 1 charge on C3, 2 charge on C1."""
    c3 = m.atom("CH2" if tail == "H" else "CH", q=1 if st == 1 else 0, qat=300 if tail != "H" else 90, side="l" if tail == "H" else "r")
    if tail != "H": m.go(c3, 150, "CH3", len=1.35, side="l"); m.a[c3]["side"] = "r"
    c2 = m.go(c3, 30, "CH", 2 if st != 1 else 1, side=0, len=1.35); c1 = m.go(c2, -30, "CH", 2 if st == 1 else 1, side=0, len=1.35, q=1 if st == 2 else 0, qat=270)
    o = m.go(c1, 30, "O", 2 if st == 0 else 1, side=0, len=1.35, q=-1 if st else 0, qat=0)
    if st == 0: m.push(("b", c3, c2), ("b", c2, c1), bend=.6); m.push(("b", c1, o), ("a", o), bend=-.6)

@fig
def propenal_res():
    p = Page("propenal_res", OUT)
    return p.row([mk("I: no charges, most important", lambda m: enal(m, 0), "C3H4O", "C=CC=O", gives="[CH2+]C=C[O-]"), Res(), mk("II: minor", lambda m: enal(m, 1), "C3H4O", "[CH2+]C=C[O-]"), Res(), mk("III: minor", lambda m: enal(m, 2), "C3H4O", "C=C[CH+][O-]")], gap=12)

@fig
def butenal_res():
    p = Page("butenal_res", OUT)
    return p.row([mk(None, lambda m: enal(m, 0, "CH3"), "C4H6O", "CC=CC=O", gives="C[CH+]C=C[O-]"), Res(30), mk(None, lambda m: enal(m, 1, "CH3"), "C4H6O", "C[CH+]C=C[O-]"), Res(30), mk(None, lambda m: enal(m, 2, "CH3"), "C4H6O", "CC=C[CH+][O-]")], gap=8)

@fig
def butenyl_res():
    p = Page("butenyl_res", OUT)
    def b(m, st):
        a = m.atom("CH3", side="l"); x = m.go(a, 30, "CH", len=1.35, q=st, qat=90); y = m.go(x, -30, "CH", 2 - st, side=0, len=1.35); z = m.go(y, 30, "CH2", 1 + st, side=0, len=1.35, q=1 - st, qat=90); m.a[z]["side"] = "r"
        if st == 0: m.push(("b", x, y), ("b", y, z), bend=.6)
    return p.row([mk(None, lambda m: b(m, 0), "C4H7", "CC=C[CH2+]", q=1, gives="C[CH+]C=C"), Res(), mk(None, lambda m: b(m, 1), "C4H7", "C[CH+]C=C", q=1)])


@fig
def electromeric():
    p = Page("electromeric", OUT)
    def a(m):
        c = m.atom("CH2", side="l"); d = m.go(c, 0, "CH2", 2, len=1.5, side="r"); m.a[d]["side"] = "r"; h = m.atom("H", at=(2.6, 1.3), q=1, qat=0); m.push(("b", c, d), ("a", h), bend=.35, via=d)
    p.say("+E effect: the π pair moves towards the attacking reagent", 14, BLUE)
    p.row([mk(None, a, "C2H5", "C=C.[H+]", q=1, gives="[CH2+]C"), To(), mk(None, lambda m: m.go(m.atom("CH2", q=1, qat=90, side="l"), 0, "CH3", len=1.4, side="r"), "C2H5", "[CH2+]C", q=1)], space=24)
    p.say("−E effect: the π pair moves away from it", 14, BLUE)
    def b(m):
        c = m.atom("C"); m.go(c, 110, "H"); m.go(c, 250, "H"); o = m.go(c, 0, "O", 2, len=1.4)
        k = m.atom("C", at=(-1.9, 0), q=-1, lp=[0], qat=90); z = m.go(k, 180, "N", 3, len=1.2)
        m.push(("lp", k, 0), ("a", c), bend=-.45); m.push(("b", c, o), ("a", o), bend=.7)
    def d(m): c = m.atom("C"); m.go(c, 90, "H"); m.go(c, 270, "H"); m.go(c, 180, "CN", side="l", len=1.2); m.go(c, 0, "O", q=-1, qat=0, len=1.2)
    return p.row([mk(None, b, "C2H2NO", "[C-]#N.C=O", q=-1, gives="N#CC[O-]"), To(), mk(None, d, "C2H2NO", "N#CC[O-]", q=-1)])


@fig
def hyper_cation():
    """A C-H bond pair of the methyl group leans into the empty p orbital."""
    p = Page("hyper_cation", OUT); cv = Canvas(); a, b = (0, 0), (92, 0)
    ellipse(cv, (54, 48), 62, 17, "#f48fb1", 1, "#fce4ec")
    lobe(cv, a, 78, 58, 34, PINK); lobe(cv, b, 90, 60, 34, "#ffffff"); lobe(cv, b, 270, 60, 34, "#ffffff")
    h = step(a, 78, 58); cv.text((h[0] - 1, h[1] + 9), "H", 16, bold=True); cv.line(step(a, 78, 9), step(a, 78, 54), INK, 2)
    for k in (-1, 1): cv.circle(step(step(a, 78, 34), 78 + 90 * k, 6), 2.2, RED, .1, RED)
    cv.line((10, 0), (82, 0), INK, 2)
    for c, w, st in ((a, 200, "-"), (a, 250, "w"), (b, -25, "w"), (b, 22, "d")):
        e = step(c, w, 38); s = step(c, w, 9)
        if st == "-": cv.line(s, e, INK, 2)
        elif st == "w": cv.poly([s, step(e, w + 90, 4.5), step(e, w - 90, 4.5)], INK)
        else:
            for k in range(1, 8): z = step(s, w, 29 * k / 7); cv.line(step(z, w + 90, 4.5 * k / 7), step(z, w - 90, 4.5 * k / 7), INK, 1.5)
        cv.text(step(c, w, 47), "H", 16)
    cv.text(a, "C", 16, bold=True); cv.text(b, "C", 16, bold=True); cv.circle((106, -13), 5.6, BLUE, 1.2, "#ffffff"); cv.line((103, -13), (109, -13), BLUE, 1.5); cv.line((106, -16), (106, -10), BLUE, 1.5)
    lead(cv, (178, 62), (108, 42), "empty p orbital"); lead(cv, (-70, 62), (2, 38), "C–H bond pair", "end")
    return p.add(cv)


@fig
def hyper_propene():
    p = Page("hyper_propene", OUT)
    def a(m):
        c = m.atom("C"); h = m.go(c, 90, "H"); m.go(c, 180, "H"); m.go(c, 270, "H"); d = m.go(c, 0, "CH", len=1.3); e = m.go(d, 0, "CH2", 2, len=1.55, side="r"); m.a[d]["side"] = "r"; m.a[e]["side"] = "r"
        m.push(("b", c, h), ("b", c, d), bend=.7); m.push(("b", d, e), ("a", e), bend=.6)
    def b(k):
        def f(m):
            c = m.atom("C")
            for j, w in enumerate((90, 180, 270)):
                if j == k: m.atom("H", at=(1.25 * unit(w)[0], 1.25 * unit(w)[1]), q=1, qat=0 if w != 180 else 90)
                else: m.go(c, w, "H")
            d = m.go(c, 0, "CH", 2, len=1.3, side=0); e = m.go(d, 0, "CH2", len=1.55, q=-1, qat=90); m.a[d]["side"] = "r"; m.a[e]["side"] = "r"
        return f
    s = "[H+].C=C[CH2-]"
    p.row([mk(None, a, "C3H6", "C=CC", gives=s), Res(), mk(None, b(0), "C3H6", s)], space=20)
    return p.row([Res(), mk(None, b(1), "C3H6", s), Res(), mk(None, b(2), "C3H6", s)])


# ------------------------------------------------------------------------------- glassware
def flask(cv, c, r=34, top=70, nw=8, fill=WATER, level=-.1):
    """Round-bottomed flask: centre c, neck up to c.y + top, liquid up to level * r above the centre."""
    x, y = c; a0 = math.asin(level)
    ps = [(x + r * math.cos(t), y + r * math.sin(t)) for t in [a0 - (math.pi + 2 * a0) * k / 40 for k in range(41)]]
    if fill: cv.poly(ps, fill)
    b = math.acos(nw / r); arc = [(x + r * math.cos(t), y + r * math.sin(t)) for t in [b - (math.pi + 2 * b) * k / 60 for k in range(61)]]
    pts = [(x + nw, y + top)] + arc + [(x - nw, y + top)]
    for p, q in zip(pts, pts[1:]): cv.line(p, q, GLASS, 1.8)

def flame(cv, p, h=26):
    x, y = p; cv.poly([(x, y + h), (x + 7, y + h * .35), (x + 4, y), (x - 4, y), (x - 7, y + h * .35)], "#ffb74d", ORANGE, 1); cv.poly([(x - 5, y), (x + 5, y), (x + 5, y - 20), (x + 14, y - 25), (x - 14, y - 25), (x - 5, y - 20)], "#b0bec5", GLASS, 1)

def tube(cv, ps, w=5, fill="#ffffff"):
    """A glass tube along the points ps."""
    for off in (w / 2, -w / 2):
        q = []
        for k, pt in enumerate(ps):
            a = ang(ps[max(k - 1, 0)], pt) if k else ang(ps[0], ps[1]); b = ang(pt, ps[k + 1]) if k < len(ps) - 1 else a
            h = ((b - a + 180) % 360 - 180) / 2; q.append(step(pt, a + h + 90, off / math.cos(math.radians(h))))
        for u, v in zip(q, q[1:]): cv.line(u, v, GLASS, 1.6)

def condenser(cv, p, q):
    a, d = ang(p, q), dist(p, q); s, e = step(p, a, d * .12), step(p, a, d * .88)
    cv.poly([step(s, a + 90, 11), step(e, a + 90, 11), step(e, a - 90, 11), step(s, a - 90, 11)], WATER, GLASS, 1.6)
    cv.poly([step(p, a + 90, 3), step(q, a + 90, 3), step(q, a - 90, 3), step(p, a - 90, 3)], "#ffffff", GLASS, 1.4)
    lo, hi = step(e, a - 90, 11), step(s, a + 90, 11); l2, h2 = step(e, a, -12), step(s, a, 12)
    u, v = step(l2, a - 90, 11), step(h2, a + 90, 11)
    arrow(cv, step(u, a - 90, 24), u, BLUE); arrow(cv, v, step(v, a + 90, 24), BLUE)
    cv.text(step(u, a - 90, 33), "cold water in", 12, BLUE); cv.text(step(v, a + 90, 33), "water out", 12, BLUE)

def conical(cv, x, y, h=46, w=26, nw=7, layers=((.4, WATER),)):
    """Conical flask standing at height y; layers = [(height fraction, colour)] from the bottom."""
    def half(t): return w if t <= 0 else nw + (w - nw) * (1 - t / .72) if t < .72 else nw
    lo = 0
    for hi, col in layers: cv.poly([(x - half(lo), y + lo * h), (x + half(lo), y + lo * h), (x + half(hi), y + hi * h), (x - half(hi), y + hi * h)], col); lo = hi
    pts = [(x - nw, y + h), (x - nw, y + .72 * h), (x - w, y), (x + w, y), (x + nw, y + .72 * h), (x + nw, y + h)]
    for p, q in zip(pts, pts[1:]): cv.line(p, q, GLASS, 1.8)

def thermometer(cv, x, y0, y1):
    cv.line((x, y0), (x, y1), "#90a4ae", 4); cv.line((x, y0), (x, (y0 + y1) / 2), RED, 1.8); cv.circle((x, y0), 3.4, RED, 1, RED)

def still(cv, column=False, vacuum=False):
    y0 = -96 if column else 0
    flask(cv, (0, y0), top=(200 if column else 104)); cv.poly([(-9, 104), (9, 104), (6, 94), (-6, 94)], "#a1887f", INK, 1)
    if column:
        cv.poly([(-13, -34), (13, -34), (13, 52), (-13, 52)], "#ffffff", GLASS, 1.8)
        for k in range(5):
            for j in range(3): cv.circle((-8 + 8 * j, -26 + 17 * k + (4 if j == 1 else 0)), 3.8, "#90a4ae", 1.2, "#eceff1")
    flame(cv, (0, y0 - 66)); thermometer(cv, 0, 78, 138)
    tube(cv, [(8, 78), (52, 64)]); condenser(cv, (50, 64), (214, 10)); 
    if vacuum:
        tube(cv, [(212, 11), (238, 2), (238, -20)]); flask(cv, (238, -66), 26, 46, 9, WATER, -.3); tube(cv, [(240, -3), (290, -3)]); arrow(cv, (284, -3), (318, -3), INK); cv.text((324, -3), "to vacuum pump", 13, INK, "start")
    else: tube(cv, [(212, 11), (236, 3), (236, -22)]); conical(cv, 236, -78)
    lead(cv, (-44, 130), (-2, 118), "thermometer", "end")

@fig
def distil():
    p = Page("distil", OUT); cv = Canvas(); still(cv)
    lead(cv, (-60, 2), (-24, -8), "impure liquid", "end"); lead(cv, (40, -44), (6, -26), "porcelain chips"); [cv.circle((x, -29), 2, INK, 1, "#cfd8dc") for x in (-6, 0, 6)]
    cv.text((140, 78), "condenser", 13); lead(cv, (278, -66), (250, -70), "pure liquid"); return p.add(cv)

@fig
def fractional():
    p = Page("fractional", OUT); cv = Canvas(); still(cv, column=True)
    lead(cv, (-60, 24), (-14, 20), "fractionating column", "end"); lead(cv, (-60, 4), (-9, 2), "glass beads", "end"); lead(cv, (-60, -94), (-24, -104), "mixture of liquids", "end")
    lead(cv, (278, -66), (250, -70), "lower-boiling liquid first"); return p.add(cv)

@fig
def vacuum():
    p = Page("vacuum", OUT); cv = Canvas(); still(cv, vacuum=True); lead(cv, (-60, 2), (-24, -8), "liquid that would\u00a0decompose", "end"); lead(cv, (290, -72), (252, -76), "pure liquid"); return p.add(cv)

@fig
def steam():
    p = Page("steam", OUT); cv = Canvas()
    flask(cv, (-190, 0), 34, 56, 9); flame(cv, (-190, -66)); cv.poly([(-201, 58), (-179, 58), (-182, 46), (-198, 46)], "#a1887f", INK, 1)
    tube(cv, [(-195, -20), (-195, 110)], 4); tube(cv, [(-185, 40), (-185, 76), (-60, 76), (-60, 76), (-6, 76), (-6, -24)], 4)
    flask(cv, (0, 0), 34, 60, 13, SAND); cv.poly([(-15, 62), (15, 62), (11, 48), (-11, 48)], "#a1887f", INK, 1)
    tube(cv, [(7, 42), (7, 92), (56, 76)], 4); condenser(cv, (54, 77), (214, 20)); tube(cv, [(212, 21), (236, 12), (236, -14)]); conical(cv, 236, -72, 50, 28, 8, ((.2, SAND), (.5, WATER)))
    arrow(cv, (-140, 90), (-90, 90), BLUE); cv.text((-115, 102), "steam", 13, BLUE); lead(cv, (-232, 96), (-197, 88), "safety tube", "end"); lead(cv, (-250, -8), (-214, -12), "water", "end")
    lead(cv, (52, -40), (18, -16), "impure compound"); lead(cv, (286, -44), (248, -56), "water"); lead(cv, (286, -68), (252, -68), "compound (denser"); cv.text((286, -84), "than water, like aniline)", 13, INK, anchor="start"); cv.text((-190, -108), "steam generator", 13)
    return p.add(cv)

@fig
def sublime():
    p = Page("sublime", OUT); cv = Canvas()
    cv.poly([(-60, 0), (60, 0), (44, -18), (-44, -18)], "#eceff1", GLASS, 1.8); cv.poly([(-34, 0), (34, 0), (18, 9), (-16, 11)], "#bcaaa4", INK, 1)
    cv.poly([(-54, 3), (54, 3), (7, 70), (7, 112), (-7, 112), (-7, 70)], "#ffffff", GLASS, 1.8); cv.poly([(-34, 0), (34, 0), (18, 9), (-16, 11)], "#bcaaa4", INK, 1)
    cv.poly([(-6, 104), (6, 104), (8, 120), (-8, 120)], "#fafafa", GREY, 1.2)
    for x, y in ((-34, 25), (-27, 36), (-19, 48), (-12, 58), (34, 25), (27, 36), (19, 48), (12, 58)): cv.poly([(x - 3, y - 3), (x + 3, y - 2), (x + 2, y + 4), (x - 2, y + 3)], BLUE)
    for x in (-10, 4, 16): arrow(cv, (x, 16), (x, 38), GREY, 1.4, 6)
    flame(cv, (0, -50)); lead(cv, (-60, 112), (-6, 112), "cotton plug", "end"); lead(cv, (62, 66), (23, 50), "pure crystals on the cool funnel"); lead(cv, (76, 16), (22, 7), "impure solid"); lead(cv, (-76, -10), (-50, -10), "china dish", "end")
    return p.add(cv)

@fig
def funnel():
    p = Page("funnel", OUT); cv = Canvas(); c = (0, 0)
    def w(y): return 9 if y > 62 else 9 + 35 * math.sin(math.pi * (62 - y) / 84) if y > 20 else 44 * max(0, (y + 72) / 92) ** .85 + 4 if y > -72 else 4
    ys = [84 - 3 * k for k in range(53)]
    def band(lo, hi, col): r = [y for y in [hi] + [y for y in ys if lo < y < hi] + [lo]]; cv.poly([(-w(y), y) for y in r] + [(w(y), y) for y in reversed(r)], col)
    band(0, 38, SAND); band(-72, 0, WATER)
    for s in (-1, 1):
        for a, b in zip(ys, ys[1:]): cv.line((s * w(a), a), (s * w(b), b), GLASS, 1.8)
        cv.line((s * 4, -72), (s * 4, -112), GLASS, 1.8)
    cv.poly([(-10, 84), (10, 84), (7, 96), (-7, 96)], "#a1887f", INK, 1); cv.circle((0, -82), 6, INK, 1.2, "#a1887f"); cv.line((6, -82), (18, -82), INK, 3)
    lead(cv, (70, 22), (34, 20), "lighter layer: ether + compound"); lead(cv, (70, -24), (26, -24), "heavier layer: water"); lead(cv, (70, -82), (18, -82), "tap: run the lower layer out first"); lead(cv, (70, 90), (8, 90), "stopper")
    return p.add(cv)

@fig
def chroma():
    """Column at three times; TLC plate with the two distances."""
    p = Page("chroma", OUT); cv = Canvas()
    for k, (bands, t) in enumerate((([(60, 74, "#8d6e63")], "start"), ([(36, 50, "#ef5350"), (10, 24, "#42a5f5")], "later"), ([(24, 40, "#ef5350"), (-62, -46, "#42a5f5")], "later still"))):
        x = 72 * k; cv.poly([(x - 13, -66), (x + 13, -66), (x + 13, 76), (x - 13, 76)], "#eceff1"); cv.poly([(x - 13, 76), (x + 13, 76), (x + 13, 104), (x - 13, 104)], WATER)
        for lo, hi, col in bands: cv.poly([(x - 13, lo), (x + 13, lo), (x + 13, hi), (x - 13, hi)], col)
        for s in (-1, 1): cv.line((x + 13 * s, 118), (x + 13 * s, -72), GLASS, 1.8); cv.line((x + 13 * s, -72), (x + 3 * s, -86), GLASS, 1.8); cv.line((x + 3 * s, -86), (x + 3 * s, -104), GLASS, 1.8)
        cv.text((x, -120), t, 13)
    lead(cv, (-34, 90), (-8, 90), "solvent (eluent)", "end"); lead(cv, (-34, 0), (-8, 0), "adsorbent", "end"); lead(cv, (178, 32), (154, 32), "held strongly"); lead(cv, (178, -54), (154, -54), "held weakly"); cv.text((72, 134), "Column", 14, BLUE, bold=True)
    X = 330; cv.poly([(X, -100), (X + 84, -100), (X + 84, 112), (X, 112)], "#fafafa", GLASS, 1.6); cv.poly([(X, -100), (X + 84, -100), (X + 84, 90), (X, 90)], "#e3f2fd")
    base, front, spot = -76, 90, 90 - 166 * .4; assert abs((spot - base) / (front - base) - .60) < 1e-9
    cv.line((X, base), (X + 84, base), GREY, 1.4, "5 4"); cv.line((X, front), (X + 84, front), BLUE, 1.6); ellipse(cv, (X + 30, spot), 9, 7, ORANGE, 1.2, "#ffcc80"); cv.circle((X + 30, base), 2.5, INK, 1, INK)
    for x, hi, t in ((X + 56, spot, "x"), (X + 104, front, "y")):
        cv.line((x, base + 6), (x, hi - 6), RED, 1.5); cv.poly([(x, hi), (x - 4, hi - 8), (x + 4, hi - 8)], RED); cv.poly([(x, base), (x - 4, base + 8), (x + 4, base + 8)], RED); cv.text((x + 9, (base + hi) / 2), t, 16, RED, "start", italic=True)
    cv.line((X + 39, spot), (X + 58, spot), GREY, 1, "3 3"); cv.line((X + 84, front), (X + 108, front), GREY, 1, "3 3"); cv.line((X + 84, base), (X + 108, base), GREY, 1, "3 3")
    cv.text((X + 122, front), "solvent front", 13, INK, "start"); cv.text((X + 122, base), "starting line", 13, INK, "start"); cv.text((X + 42, 134), "TLC plate", 14, BLUE, bold=True); cv.text((X + 42, -120), "R_{f} = x / y", 15, RED)
    return p.add(cv)


# ------------------------------------------------------------------------------- analysis trains
def utube(cv, x, y, fill, label, h=54, w=24):
    """U-tube hanging from (x - w/2, y) to (x + w/2, y)."""
    pts = [(x - w / 2, y)] + [(x + w / 2 * math.cos(t), y - h + w / 2 * math.sin(t)) for t in [math.pi + math.pi * k / 16 for k in range(17)]] + [(x + w / 2, y)]
    for u, v in zip(pts, pts[1:]): cv.line(u, v, GLASS, 15)
    for u, v in zip(pts, pts[1:]): cv.line(u, v, fill, 11)
    for k, t in enumerate(label.split("\n")): cv.text((x, y - h - 34 - 16 * k), t, 13)

@fig
def ch_train():
    p = Page("ch_train", OUT); cv = Canvas()
    cv.poly([(0, -13), (250, -13), (250, 13), (0, 13)], "#ffffff", GLASS, 1.8); cv.poly([(130, -11), (236, -11), (236, 11), (130, 11)], "#455a64"); cv.poly([(44, -9), (88, -9), (94, -1), (38, -1)], "#ffcc80", INK, 1)
    for x in (66, 160, 206): flame(cv, (x, -46))
    arrow(cv, (-46, 0), (-2, 0), INK); cv.text((-52, 0), "pure, dry O_{2}", 13, INK, "end"); lead(cv, (60, 40), (66, -2), "weighed compound", "middle"); cv.text((183, 30), "copper(II) oxide", 13)
    tube(cv, [(250, 0), (288, 0)], 5); utube(cv, 300, 6, "#cfd8dc", "CaCl_{2}\ntakes H_{2}O"); tube(cv, [(312, 0), (358, 0)], 5); utube(cv, 370, 6, "#c5e1a5", "KOH solution\ntakes CO_{2}")
    arrow(cv, (384, 0), (424, 0), INK); cv.text((430, 0), "excess O_{2}", 13, INK, "start"); return p.add(cv)

@fig
def dumas():
    p = Page("dumas", OUT); cv = Canvas()
    cv.poly([(0, -13), (270, -13), (270, 13), (0, 13)], "#ffffff", GLASS, 1.8); cv.poly([(24, -11), (150, -11), (150, 11), (24, 11)], "#455a64")
    for k in range(9): cv.line((180 + 8 * k, -10), (188 + 8 * k, 10), "#bf6030", 1.6); cv.line((188 + 8 * k, -10), (180 + 8 * k, 10), "#bf6030", 1.6)
    for x in (54, 116, 216): flame(cv, (x, -46))
    arrow(cv, (-46, 0), (-2, 0), INK); cv.text((-52, 0), "CO_{2}", 14, INK, "end"); cv.text((87, 30), "compound + CuO", 13); cv.text((216, 30), "hot copper gauze", 13)
    tube(cv, [(270, 0), (300, 0), (300, -52), (352, -52), (352, -40)], 5)
    cv.poly([(336, -36), (368, -36), (368, 62), (336, 62)], WATER); cv.poly([(336, 62), (368, 62), (368, 112), (336, 112)], "#ffffff")
    for x in (336, 368): cv.line((x, -36), (x, 112), GLASS, 1.8)
    cv.line((336, 112), (348, 124), GLASS, 1.8); cv.line((368, 112), (356, 124), GLASS, 1.8); cv.line((336, -36), (368, -36), GLASS, 1.8); cv.circle((352, 128), 4, INK, 1.2, "#a1887f")
    for x, y in ((348, -20), (355, 4), (349, 28), (355, 48)): cv.circle((x, y), 3, GLASS, 1.2, "#ffffff")
    lead(cv, (392, 88), (356, 88), "N_{2} collects here"); lead(cv, (392, 10), (362, 10), "KOH solution takes CO_{2}"); return p.add(cv)

@fig
def kjeldahl():
    p = Page("kjeldahl", OUT); cv = Canvas()
    flask(cv, (-190, 0), 32, 100, 9, SAND); flame(cv, (-190, -64)); cv.text((-190, 124), "1. Digest", 14, BLUE, bold=True); lead(cv, (-136, 6), (-172, -8), "compound"); cv.text((-132, -10), "+ conc. H_{2}SO_{4}", 13, INK, "start"); cv.text((-190, -106), "N becomes (NH_{4})_{2}SO_{4}", 13)
    flask(cv, (40, 0), 32, 60, 9, SAND); flame(cv, (40, -64)); tube(cv, [(40, 52), (40, 88), (130, 88), (200, 60), (200, -46)], 5); cv.poly([(29, 62), (51, 62), (48, 50), (32, 50)], "#a1887f", INK, 1); cv.text((110, 124), "2. Make alkaline and distil", 14, BLUE, bold=True)
    conical(cv, 200, -66, 50, 30, 9, ((.45, PINK),)); cv.text((72, -8), "+ NaOH", 13, INK, "start"); arrow(cv, (108, 100), (150, 90), BLUE); cv.text((170, 100), "NH_{3}", 14, BLUE, "start"); lead(cv, (250, -52), (216, -58), "known excess of H_{2}SO_{4}"); cv.text((200, -106), "3. Titrate the acid left", 14, BLUE, bold=True)
    return p.add(cv)

@fig
def carius():
    p = Page("carius", OUT); cv = Canvas()
    cv.poly([(-30, -70), (30, -70), (30, 60), (-30, 60)], "#ffe0b2", GREY, 1.4); cv.poly([(-14, -56), (14, -56), (14, 70), (3, 92), (-3, 92), (-14, 70)], "#ffffff", GLASS, 1.8); cv.poly([(-13, -55), (13, -55), (13, -24), (-13, -24)], WATER)
    cv.poly([(-8, -50), (2, -50), (8, 26), (-1, 28)], "#ffffff", GLASS, 1.5); cv.poly([(-7, -49), (2, -49), (3, -36), (-6, -35)], "#8d6e63")
    lead(cv, (60, 84), (4, 88), "sealed hard-glass tube"); lead(cv, (60, 14), (5, 8), "small tube holding the compound"); lead(cv, (60, -36), (11, -36), "fuming HNO_{3} + AgNO_{3}"); lead(cv, (60, -62), (30, -62), "furnace"); return p.add(cv)


# ------------------------------------------------------------------------------- practice and exercises
@fig
def p_expand():
    p = Page("p_expand", OUT)
    def a(m): r = m.ring(6); c = m.go(r[1], 30); m.go(c, 90); m.go(c, -30)
    def b(m): zig(m, 6)
    def c(m): x = m.atom(); y = m.go(x, 0, "", 3); z = m.go(y, 0); w = m.go(z, 60); m.go(w, 0); m.go(w, 120, "OH")
    def d(m): c = zig(m, 4); m.go(c[1], 90); m.go(c[2], 270)
    return p.row([mk("(a)", a, "C9H18", "CC(C)C1CCCCC1"), mk("(b)", b, "C6H14", "CCCCCC"), mk("(c)", c, "C5H8O", "C#CCC(O)C"), mk("(d)", d, "C6H14", "CC(C)C(C)C")], gap=34)

@fig
def p_names():
    """Five structures to name."""
    p = Page("p_names", OUT)
    def a(m): c = zig(m, 6); m.go(c[1], 90, "Cl")
    def b(m): c = zig(m, 5); m.b[0].update(o=2, side=-1); m.go(c[3], 90, "OH")
    def c(m): r = m.ring(6, double=(1,)); m.go(r[0], 90, "NO2")
    def d(m): r = m.ring(6, double=(1,)); m.go(r[0], 90, "OH")
    def e(m): c = zig(m, 7); m.a[c[0]]["h"] = 1; m.go(c[0], 150, "O", 2); m.go(c[5], 90, "OH")
    p.row([mk("(a)", a, "C6H13Cl", "CCCCC(C)Cl"), mk("(b)", b, "C5H10O", "C=CCC(C)O"), mk("(c)", c, "C6H9NO2", "O=[N+]([O-])C1C=CCCC1")], gap=44, space=20)
    return p.row([mk("(d)", d, "C6H10O", "OC1C=CCCC1"), mk("(e)", e, "C7H14O2", "O=CCCCCC(C)O")], gap=60)

@fig
def ex3():
    p = Page("ex3", OUT)
    def a(m): c = zig(m, 3); m.go(c[1], 90, "OH")
    def c(m): c = zig(m, 7); m.go(c[3], 90, "O", 2)
    def b2(m): c = zig(m, 4); m.a[c[3]]["h"] = 0; m.go(c[1], 90); m.go(c[2], 270); m.go(c[3], 90, "O", 2); m.go(c[3], -30, "H")
    return p.row([mk("(a) propan-2-ol", a, "C3H8O", "CC(C)O"), mk("(b) 2,3-dimethylbutanal", b2, "C6H12O", "CC(C)C(C)C=O"), mk("(c) heptan-4-one", c, "C7H14O", "CCCC(=O)CCC")], gap=40)

@fig
def ex4():
    p = Page("ex4", OUT)
    def a(m): r, _ = m.benzene(); c = m.go(r[1], 30); c = m.go(c, -30); m.go(c, 30)
    def nit(m): c = [m.atom()]; c.append(m.go(c[-1], 30)); c.append(m.go(c[-1], -30)); c.append(m.go(c[-1], 30)); m.go(c[2], 270); m.go(c[3], -30, "CN", side="r")
    def c(m): c = zig(m, 7); m.go(c[1], 90); m.go(c[4], 270)
    def d(m): c = zig(m, 7); m.go(c[2], 240, "Br", side="l"); m.go(c[2], 300, "Cl")
    def e(m): a = m.atom("Cl"); b = m.go(a, 30); c = m.go(b, -30); d = m.go(c, 30, h=0); m.go(d, 90, "O", 2, side=0); m.go(d, -30, "H")
    def f(m): a = m.atom("Cl"); b = m.go(a, -30); m.go(b, 270, "Cl"); c = m.go(b, 30); m.go(c, -30, "OH")
    p.row([mk("(a)", a, "C9H12", "CCCc1ccccc1"), mk("(b)", nit, "C6H11N", "CCC(C)CC#N"), mk("(c)", c, "C9H20", "CCC(C)CCC(C)C")], gap=44, space=20)
    return p.row([mk("(d)", d, "C7H14BrCl", "CCCCC(Cl)(Br)CC"), mk("(e)", e, "C3H5ClO", "ClCCC=O"), mk("(f)", f, "C2H4Cl2O", "OCC(Cl)Cl")], gap=60)

@fig
def ex7():
    p = Page("ex7", OUT)
    def a(m): c = zig(m, 5); m.go(c[1], 60); m.go(c[1], 120); m.go(c[3], 90)
    def b(m):
        c = [m.atom("COOH", side="l")]; c.append(m.go(c[0], 30)); x = m.go(c[1], -30); m.go(x, 240, "OH", side="l"); m.go(x, 300, "COOH", side="r"); y = m.go(x, 30); m.go(y, -30, "COOH")
    def c(m): c = zig(m, 6); m.a[c[0]]["h"] = m.a[c[5]]["h"] = 0; m.go(c[0], 270, "O", 2); m.go(c[0], 150, "H"); m.go(c[5], 90, "O", 2); m.go(c[5], -30, "H")
    return p.row([mk("(a)", a, "C8H18", "CC(C)CC(C)(C)C"), mk("(b)", b, "C6H8O7", "OC(=O)CC(O)(C(=O)O)CC(=O)O"), mk("(c)", c, "C6H10O2", "O=CCCCCC=O")], gap=44)

@fig
def ex8():
    p = Page("ex8", OUT)
    def b(m): 
        r, _ = m.benzene(subs={0: "NH2"}); c = m.go(r[3], 270); m.go(c, 210, "O", 2); o = m.go(c, 330, "O"); x = m.go(o, 30); y = m.go(x, -30); m.go(y, 30, "N(C2H5)2", side="r")
    def c(m): r, _ = m.benzene(); x = m.go(r[1], 30, "CH"); m.a[x]["side"] = "l"; y = m.go(x, -30, "CH", 2, len=1.3, side=0); m.a[y]["side"] = "l"; m.go(y, 30, "NO2", len=1.2)
    return p.row([ph("(a)", {0: "CHO", 2: "OCH3", 3: "OH"}, "C8H8O3", "COc1cc(C=O)ccc1O"), mk("(b)", b, "C13H20N2O2", "Nc1ccc(C(=O)OCCN(CC)CC)cc1"), mk("(c)", c, "C8H7NO2", "O=[N+]([O-])C=Cc1ccccc1")], gap=40)

@fig
def ex15():
    p = Page("ex15", OUT)
    def d(cis):
        def f(m): a = m.atom("C"); b = m.go(a, 0, "C", 2, len=1.3); m.go(a, 120, "D"); m.go(a, 240, "H"); m.go(b, 60, "D" if cis else "H"); m.go(b, 300, "H" if cis else "D")
        return f
    def acid(st):
        def f(m):
            c = m.atom("C", q=st, qat=0); m.go(c, 180, "H"); o = m.go(c, 50, "OH", 2 - st, side=0, len=1.2, q=1 - st, qat=90); m.a[o]["side"] = "r"; z = m.go(c, -50, "OH", len=1.2); m.a[z]["side"] = "r"
            if not st: m.push(("b", c, o), ("a", o), bend=.75)
        return f
    p.say("(b)", 14, BLUE).row([mk("D and D on opposite sides", d(False), "C2H2D2", "[2H]/C=C/[2H]"), mk("D and D on the same side", d(True), "C2H2D2", "[2H]/C=C\\[2H]")], gap=60, space=22)
    return p.say("(c)", 14, BLUE).row([mk(None, acid(0), "CH3O2", "C(=[OH+])O", q=1, gives="[CH+](O)O"), Res(), mk(None, acid(1), "CH3O2", "[CH+](O)O", q=1)])

@fig
def ex16():
    p = Page("ex16", OUT)
    def a(m):
        x = m.atom("CH3", side="l"); o = m.go(x, 0, "O", len=1.3); u = m.go(o, 0, "O", len=1.9); m.go(u, 0, "CH3", side="r", len=1.3); c = L * 2.25
        m.extra.append(lambda cv: (hook(cv, (c - 4, 5), (1.3 * L + 7, 11), -.5), hook(cv, (c + 4, 5), (3.2 * L - 7, 11), .5)))
    r = lambda: mk(None, lambda m: m.go(m.atom("CH3", side="l"), 0, "O", len=1.3, rad=True, qat=0), "CH3O", "C[O]")
    p.say("(a) homolysis, free radicals", 14, BLUE).row([mk(None, a, "C2H6O2", "COOC"), To(), r(), Plus(), r()], space=22)
    def b(m):
        c = m.atom("C"); m.go(c, 210, "CH3", side="l", len=1.1); y = m.go(c, 330, "CH2", len=1.2); m.a[y]["side"] = "r"; m.go(c, 90, "O", 2); h = m.go(y, 30, "H", len=1.3); o = m.atom("OH", at=(4.1, 0.05), q=-1, lp=[180, 90, 270], qat=135)
        m.push(("lp", o, 180), ("a", h), bend=.35); m.push(("b", y, h), ("a", y), bend=-.8)
    def b2(m): c = m.atom("C"); m.go(c, 210, "CH3", side="l", len=1.1); y = m.go(c, 330, "CH2", len=1.2, q=-1, lp=[60], qat=0); m.a[y]["side"] = "r"; m.go(c, 90, "O", 2)
    p.say("(b) heterolysis, carbanion", 14, BLUE).row([mk(None, b, "C3H7O2", "CC(=O)C.[OH-]", q=-1, gives="CC(=O)[CH2-].O"), To(), mk(None, b2, "C3H5O", "CC(=O)[CH2-]", q=-1), Plus(), Say("H_{2}O", 16)], space=22)
    def c(m):
        c = m.atom("C")
        for w in (90, 180, 270): m.go(c, w, "CH3", side="l" if w == 180 else "r")
        x = m.go(c, 0, "Br", len=1.4); m.push(("b", c, x), ("a", x), bend=.55)
    def c2(m):
        c = m.atom("C", q=1, qat=45)
        for w in (90, 180, 270): m.go(c, w, "CH3", side="l" if w == 180 else "r")
    p.say("(c) heterolysis, carbocation", 14, BLUE).row([mk(None, c, "C4H9Br", "CC(C)(C)Br", gives="C[C+](C)C.[Br-]"), To(), mk(None, c2, "C4H9", "C[C+](C)C", q=1), Plus(), Say("Br^{−}", 16, HAL)], space=22)
    a1, a2 = Mol(), Mol(); r1, _ = a1.benzene(); e = a1.atom("E", at=(2.2, 1.2)); a1.note((2.55, 1.45), "+", 15, BLUE); a1.done("C6H6E"); a1.arrows.append((("b", r1[0], r1[1]), ("a", e), .4, r1[1], RED))
    r2 = a2.ring(6, double=(2, 4)); a2.a[r2[0]].update(q=1, qat=90); a2.go(r2[1], 60, "H"); a2.go(r2[1], 0, "E"); a2.done("C6H6E", q=1)
    return p.say("(d) an electrophile adds: carbocation", 14, BLUE).row([a1, To(), a2])


# ------------------------------------------------------------------------------- JEE part
def cp(m, spot, q, double, at90=True): r = m.ring(5, double=double); m.a[r[spot]].update(q=q, qat=90); return r

@fig
def aromatic_set():
    p = Page("aromatic_set", OUT)
    def c3(m): r = m.ring(3, double=(1,)); m.a[r[0]].update(q=1, qat=90)
    def c7(m): r = m.ring(7, double=(1, 3, 5)); m.a[r[0]].update(q=1, qat=90)
    w = 152
    p.say("Aromatic: a flat ring, a p orbital on every atom, 2, 6 or 10 π electrons", 14, GREEN, bold=True)
    p.grid([[mk("cyclopropenyl cation\n2 π electrons", c3, "C3H3", "[CH+]1C=C1", q=1), mk("cyclopentadienyl anion\n6 π electrons", lambda m: cp(m, 0, -1, (1, 3)), "C5H5", "[CH-]1C=CC=C1", q=-1),
             mk("cycloheptatrienyl cation\n6 π electrons", c7, "C7H7", "[CH+]1C=CC=CC=C1", q=1), mk("pyrrole\n6 π electrons", lambda m: m.ring(5, specs={0: "NH"}, double=(1, 3)), "C4H5N", "c1cc[nH]c1")]], w, space=22)
    p.say("Not aromatic", 14, RED, bold=True)
    p.grid([[mk("cyclobutadiene\n4 π electrons", lambda m: m.ring(4, start=45, double=(0, 2)), "C4H4", "C1=CC=C1"), mk("cyclopentadiene\nan sp^{3} carbon in the ring", lambda m: m.ring(5, double=(1, 3)), "C5H6", "C1C=CC=C1"),
             mk("cyclooctatetraene\n8 π electrons, tub-shaped", lambda m: m.ring(8, double=(0, 2, 4, 6), start=112.5), "C8H8", "C1=CC=CC=CC=C1")]], 172)
    return p

@fig
def diol_forms():
    """Butane-2,3-diol, both OH turned upwards: two mirror-image forms and one meso form with a mirror plane."""
    p = Page("diol_forms", OUT)
    def f(lw, rw, plane=False):
        def g(m):
            a = m.atom("C"); b = m.go(a, 0, "C", len=1.9); m.go(a, 100, "OH", side="l"); m.go(b, 80, "OH", side="r")
            for c, w, st in ((a, (212, 258), lw), (b, (328, 282), rw)):
                for ang_, t in zip(w, ("CH3", "H") if st else ("H", "CH3")): m.go(c, ang_, t, style="wedge" if (t == "CH3") == st else "dash", len=1.15, side="l" if ang_ < 270 else "r")
            if plane: m.extra.append(lambda cv: cv.line((.95 * L, 1.35 * L), (.95 * L, -1.6 * L), RED, 1.6, "6 5"))
        return g
    return p.row([mk("A", f(True, False), "C4H10O2", DIOL[0]), Mirror(110), mk("B", f(False, True), "C4H10O2", DIOL[1]), mk("C, meso: a mirror plane\ninside the molecule", f(True, True, True), "C4H10O2", DIOL[2])], gap=30)
DIOL = ("C[C@@H](O)[C@@H](C)O", "C[C@H](O)[C@H](C)O", "C[C@H](O)[C@@H](C)O")

@fig
def dmap():
    p = Page("dmap", OUT)
    def s0(m):
        r = m.ring(6, specs={3: "N"}, double=(0, 2, 4)); m.a[r[3]]["lp"] = [270]; n = m.go(r[0], 90, "N", lp=[90]); m.go(n, 150, "CH3", side="l"); m.go(n, 30, "CH3", side="r")
    def s1(m):
        r = m.ring(6, specs={3: "NH"}, double=(0, 2, 4)); m.a[r[3]].update(q=1, qat=0, side="r"); n = m.go(r[0], 90, "N", lp=[90]); m.go(n, 150, "CH3", side="l"); m.go(n, 30, "CH3", side="r")
    def s2(m):
        r = m.ring(6, specs={3: "NH"}, double=(1, 4)); m.a[r[3]].update(side="r", lp=[270]); n = m.go(r[0], 90, "N", 2, side=0, q=1, qat=90); m.go(n, 150, "CH3", side="l"); m.go(n, 30, "CH3", side="r")
    return p.row([mk("the base", s0, "C7H10N2", "CN(C)c1ccncc1"), To("H^{+}"), mk("charge on ring N", s1, "C7H11N2", "CN(C)c1cc[nH+]cc1", q=1), Res(), mk("charge on the other N", s2, "C7H11N2", "C[N+](C)=C1C=CNC=C1", q=1)], gap=18)

@fig
def salicyl():
    """2-hydroxybenzoate with its internal hydrogen bond, next to the 4- isomer."""
    p = Page("salicyl", OUT)
    def a(m):
        r, _ = m.benzene(); c = m.go(r[0], 90, "", len=1.1); m.go(c, 150, "O", 2, side=0, len=1.1); o = m.go(c, 30, "O", q=-1, qat=60, len=1.15); x = m.go(r[1], 30, "O", len=1.15); h = m.go(x, 90, "H", len=.85)
        P, Q = m.a[h]["p"], m.a[o]["p"]; m.extra.append(lambda cv: cv.line(step(P, ang(P, Q), 10), step(Q, ang(Q, P), 11), RED, 2, "3 4"))
    def b(m): r, _ = m.benzene(subs={3: "OH"}); c = m.go(r[0], 90, "", len=1.1); m.go(c, 150, "O", 2, side=0, len=1.1); m.go(c, 30, "O", q=-1, qat=60, len=1.15)
    return p.row([mk("2-hydroxybenzoate: O–H···O bond inside", a, "C7H5O3", "O=C([O-])c1ccccc1O", q=-1), mk("4-hydroxybenzoate: too far apart", b, "C7H5O3", "O=C([O-])c1ccc(O)cc1", q=-1)], gap=44)

@fig
def twist():
    p = Page("twist", OUT)
    def g(sub):
        def f(m): r, _ = m.benzene(subs={1: "CH3", 5: "CH3"} if sub else {}); n = m.go(r[0], 90, "N", lp=[160] if sub else [90]); m.go(n, 80 if sub else 150, "CH3", side="r" if sub else "l", len=1.25 if sub else 1.1, style="dash" if sub else "-"); m.go(n, 25 if sub else 30, "CH3", side="r", len=1.1, style="wedge" if sub else "-")
        return f
    return p.row([mk("N lone pair lines up with\nthe ring: shared, weaker base", g(False), "C8H11N", "CN(C)c1ccccc1"), mk("the methyl groups push N(CH_{3})_{2} round:\nlone pair not shared, stronger base", g(True), "C10H15N", "Cc1cccc(C)c1N(C)C")], gap=40)


# ------------------------------------------------------------------------------- test figures
@fig
def t_line():
    p = Page("t_line", OUT)
    def a(m): r = m.ring(5, double=(1,)); c = m.go(r[1], 18); d = m.go(c, 78, "OH"); e = m.go(c, -42); f = m.go(e, 0, "", 1); m.go(f, 0, "N", 3)
    return p.row([mk(None, a, "C8H11NO", "N#CCC(O)C1=CCCC1")])

@fig
def t_arom():
    p = Page("t_arom", OUT)
    return p.row([mk("P", azulene, "C10H8", "C1=CC=C2C=CC=C2C=C1"), mk("Q", lambda m: cp(m, 0, 1, (1, 3)), "C5H5", "[CH+]1C=CC=C1", q=1), mk("R", lambda m: m.ring(5, specs={0: "NH", 2: "N"}, double=(1, 3)), "C3H4N2", "c1c[nH]cn1"),
                  mk("S", lambda m: m.ring(8, double=(0, 2, 4, 6), start=112.5), "C8H8", "C1=CC=CC=CC=C1")], gap=50)

def azulene(m):
    r = m.ring(7, start=180); P, Q = m.a[r[3]]["p"], m.a[r[4]]["p"]; a = ang(P, Q); n, pt = [], P       # bond r3-r4 is the far right side
    for k in range(3): pt = step(pt, a + 108 - 72 * k, L); n.append(m.atom(at=(pt[0] / L, pt[1] / L)))
    m.rings.append(((sum(m.a[k]["p"][0] for k in (r[3], r[4], *n)) / 5, sum(m.a[k]["p"][1] for k in (r[3], r[4], *n)) / 5), {r[3], r[4], *n}))
    m.bond(r[3], n[0]); m.bond(n[0], n[1]); m.bond(n[1], n[2]); m.bond(n[2], r[4])
    for i, j in ((r[3], n[0]), (n[1], n[2]), (r[4], r[5]), (r[6], r[0]), (r[1], r[2])): m.find(i, j)["o"] = 2

@fig
def t_cations():
    p = Page("t_cations", OUT)
    def g(sub):
        def f(m): r, _ = m.benzene(subs=sub); x = m.go(r[0], 90, "CH2", q=1, qat=90); m.a[x]["side"] = "r"
        return f
    return p.row([mk("P", g({3: "OCH3"}), "C8H9O", "[CH2+]c1ccc(OC)cc1", q=1), mk("Q", g({}), "C7H7", "[CH2+]c1ccccc1", q=1), mk("R", g({2: "OCH3"}), "C8H9O", "[CH2+]c1cccc(OC)c1", q=1),
                  mk("S", g({3: "NO2"}), "C7H6NO2", f"[CH2+]c1ccc({NN})cc1", q=1)], gap=34)

@fig
def t_nitrogens():
    p = Page("t_nitrogens", OUT)
    def a(m):
        r, s = m.benzene(subs={0: "NH2"}); k = m.go(r[1], 30, "C", len=1.1); n = m.go(k, 30, "N", 3, len=1.1); c = m.go(r[3], 270); m.go(c, 210, "O", 2, side=0); x = m.go(c, 330, "NH"); m.a[x]["side"] = "r"; y = m.go(x, 30, len=1.2); z = m.go(y, -30); w = m.go(z, 30, "NH2")
        for i, t, d in ((s[0], "Q", (.95, .45)), (n, "S", (.45, .15)), (x, "P", (0, -.62)), (w, "R", (.35, .6))): m.note((m.a[i]["p"][0] / L + d[0], m.a[i]["p"][1] / L + d[1]), t, 16, RED, bold=True)
    return p.row([mk(None, a, "C10H12N4O", "Nc1ccc(C(=O)NCCN)cc1C#N")])


SIZES = {}
for fn in FIGS:
    SIZES[fn.__name__] = fn().save()
if __name__ == "__main__":
    for k, (w, h) in SIZES.items(): print(f"{k:26s} {w:5.0f} x {h:5.0f}" + ("   wide" if w > 640 else ""))
