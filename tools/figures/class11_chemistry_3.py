"""Figures for class 11 chemistry Ch 3, Classification of Elements and Periodicity in Properties. The periodic table is built from the filling
order and counted; every graph is drawn from the data tables below, which the verify script reads too; ions and atoms are drawn to scale."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce
from class12_chemistry_1 import frame

OUT = out_dir("assets/img/class11/chemistry/3")
RED, BLUE, GREEN = ASK, GIVEN, ANS
CORAL, SKY, MINT, SAND, GREY, PLUM = "#ef9a9a", "#90caf9", "#a5d6a7", "#ffcc80", "#cfd8dc", "#ce93d8"
SYM = """H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba
La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og""".split()
Z = {s: i + 1 for i, s in enumerate(SYM)}; assert len(SYM) == 118
RAD = dict(Li=152, Be=111, B=88, C=77, N=74, O=66, F=64, Na=186, Mg=160, Al=143, Si=117, P=110, S=104, Cl=99, K=231, Rb=244, Cs=262, Br=114, I=133, At=140)
EN = dict(Li=1.0, Be=1.5, B=2.0, C=2.5, N=3.0, O=3.5, F=4.0, Na=.9, Mg=1.2, Al=1.5, Si=1.8, P=2.1, S=2.5, Cl=3.0, K=.8, Rb=.8, Cs=.7, Br=2.8, I=2.5, At=2.2)
EGH = dict(H=-73, Li=-60, Na=-53, K=-48, Rb=-47, Cs=-46, O=-141, S=-200, Se=-195, Te=-190, Po=-174, F=-328, Cl=-349, Br=-325, I=-295, At=-270, He=48, Ne=116, Ar=96, Kr=96, Xe=77, Rn=68)
IE = dict(zip(SYM, [1312, 2372, 520, 899, 801, 1086, 1402, 1314, 1681, 2080, 496, 737, 577, 786, 1012, 1000, 1251, 1520, 419, 590, 631, 656, 650, 653, 717, 762, 758, 736, 745, 906, 579, 762, 947, 941,
    1140, 1351, 403, 550, 600, 640, 652, 684, 702, 710, 720, 804, 731, 868, 558, 709, 834, 869, 1008, 1170, 374, 503]))
SUCC = {"Al": [577, 1817, 2745, 11577], "Mg": [737, 1451, 7733]}
PAULING = {"N$^{3−}$": (7, 171), "O$^{2−}$": (8, 140), "F$^{−}$": (9, 136), "Na$^{+}$": (11, 95), "Mg$^{2+}$": (12, 65), "Al$^{3+}$": (13, 50)}
D3 = dict(Sc=164, Ti=147, V=135, Cr=129, Mn=137, Fe=126, Co=125, Ni=125, Cu=128, Zn=137)
LI = {3: 5.392, 4: 18.211, 5: 37.931, 6: 64.494}                       # eV, ions with three electrons
CORE = {2: 0, 10: 2, 18: 10, 36: 18, 54: 36, 86: 54, 118: 86}
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
def small(p, x, y, s, **kw): p.text((x, y), s, size=kw.pop("size", 13), gap=0, **kw)
def word(p, x, y, s, size=12, bold=False, color=INK): a, b = p.T((x, y)); p.raw(f'<text x="{a}" y="{b + size * .36:.1f}" font-size="{size}" text-anchor="middle" fill="{color}"{" font-weight=\"bold\"" if bold else ""}>{s}</text>')


def place(z):
    """(period, group) from the filling order; f-block elements get group None and their position in the row."""
    per = next(i + 1 for i, n in enumerate((2, 10, 18, 36, 54, 86, 118)) if z <= n); start = (0, 2, 10, 18, 36, 54, 86)[per - 1]; k = z - start
    if z == 2: return 1, 18
    if per <= 3: return per, k if k <= 2 else k + 10
    if per <= 5: return per, k
    if k <= 3: return per, k
    if k <= 17: return per, -(k - 3)
    return per, k - 14
def block(z):
    per, g = place(z)
    return "f" if g < 0 else "s" if g <= 2 or z == 2 else "p" if g >= 13 else "d"
COL = {"s": CORAL, "p": SKY, "d": SAND, "f": MINT}
KIND = {**{s: "metalloid" for s in "Si Ge As Sb Te Po At".split()}, **{s: "non-metal" for s in "H He B C N O F Ne P S Cl Ar Se Br Kr I Xe Rn".split()}, **{s: "not known" for s in "Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split()}}


def table(name, fill, show=lambda s: s, legend=(), marks=()):
    k = 36; p = Pic(name, 18 * k + 40, 9.6 * k + 40); H = 9.6 * k; at = {}
    for z in range(1, 119):
        per, g = place(z); x, y = ((g - 1) * k, H - per * k) if g > 0 else ((-g + 2) * k, H - (per + 2.4) * k); at[SYM[z - 1]] = (24 + x + k / 2, y + k / 2); s = SYM[z - 1]
        p.rect(24 + x, y, k, k, fill=fill(s), lw=.8); t = show(s)
        if t: word(p, 24 + x + k / 2, y + k / 2 + (5 if t == s else 0), t, 13)
        if t == s: word(p, 24 + x + k / 2, y + k / 2 - 10, str(z), 9)
    for g in range(1, 19): top = 1 if g in (1, 18) else 2 if g in (2, 13, 14, 15, 16, 17) else 4; word(p, 24 + (g - .5) * k, H - (top - 1) * k + 9, str(g), 11, color=HELP)
    for n in range(1, 8): word(p, 10, H - (n - .5) * k, str(n), 12, True, HELP)
    for i, (s, c) in enumerate(legend): p.rect(24 + 2.4 * k + i * 2.45 * k, H - 1.15 * k, 15, 15, fill=c, lw=1); small(p, 24 + 2.4 * k + i * 2.45 * k + 21, H - 1.15 * k + 7, s, at="e", size=13)
    return p, at


# ------------------------------------------------------------------ the table
@fig
def moseley():
    """Square root of the X-ray frequency (K-alpha law) against atomic number and against atomic mass."""
    f = lambda z: math.sqrt(2.467e15) * (z - 1) / 1e8; els = [("Ar", 39.95), ("K", 39.10), ("Ca", 40.08), ("Fe", 55.85), ("Co", 58.93), ("Ni", 58.69), ("Cu", 63.55)]; L = []
    q = frame("m1", (17, 30), (7, 15), 20, 26, "atomic number", "√ν in 10$^{8}$ Hz$^{1/2}$", (18, 20, 26, 28), (8, 10, 12, 14)); q.curve(f, 17, 30, color=BLUE, w=2)
    for s, m in els: q.dot((Z[s], f(Z[s])), s, at="se" if s in ("Ar", "Ca", "Co", "Cu") else "nw", on=lambda x, y: y - f(x), color=RED, size=13)
    r = frame("m2", (35, 65), (7, 15), 10, 26, "atomic mass / u", "√ν in 10$^{8}$ Hz$^{1/2}$", (40, 50, 60), (8, 10, 12, 14)); order = sorted(els, key=lambda e: e[1]); assert [e[0] for e in order][:2] == ["K", "Ar"] and [e[0] for e in order][4:6] == ["Ni", "Co"]
    for a, b in zip(order, order[1:]): r.seg((a[1], f(Z[a[0]])), (b[1], f(Z[b[0]])), color=HELP, w=1.6)
    side = {"K": "w", "Ar": "s", "Ca": "e", "Fe": "nw", "Ni": "nw", "Co": "se", "Cu": "se"}
    for s, m in els: r.dot((m, f(Z[s])), s, at=side[s], color=RED, size=13)
    return panels([q, r], cols=2, captions=["against the atomic number: a line", "against the mass: a zigzag"], gap=20)
@fig
def blocks():
    n = {b: sum(block(z) == b for z in range(1, 119)) for b in "spdf"}; assert n == {"s": 14, "p": 36, "d": 40, "f": 28}
    assert place(Z["Cl"]) == (3, 17) and place(Z["Fl"]) == (7, 14) and place(Z["Hf"]) == (6, 4) and place(Z["Rn"]) == (6, 18) and place(Z["Lu"])[1] == -14
    p, at = table("blocks", lambda s: COL[block(Z[s])], legend=[(f"{b}-block", COL[b]) for b in "spdf"]); return p.svg()
@fig
def metals():
    c = {"metal": "#eceff1", "metalloid": SAND, "non-metal": MINT, "not known": "#ffffff"}; n = sum(s not in KIND for s in SYM); assert n == 118 - 7 - 18 - 10
    p, at = table("metals", lambda s: c[KIND.get(s, "metal")], legend=list(c.items())); return p.svg()
@fig
def arrows():
    """Summary of the trends, on the outline of the main groups."""
    p = Pic("arrows", 560, 300); p.rect(130, 70, 300, 150, fill="#fafafa"); word(p, 280, 145, "periodic table", 15)
    def side(y, s, c, right):
        a, b = (130, y), (430, y); p.arrow(*((a, b) if right else (b, a)), color=c, w=2.6); small(p, 280, y + 12, s, size=13)
    side(268, "electron gain enthalpy: more negative", BLUE, True); side(234, "ionization enthalpy, electronegativity: larger", RED, True); side(28, "radius, metallic character: larger", GREEN, False)
    p.arrow((112, 70), (112, 220), color=RED, w=2.6); small(p, 104, 160, "ionization", at="w"); small(p, 104, 144, "enthalpy,", at="w"); small(p, 104, 128, "electro-", at="w"); small(p, 104, 112, "negativity", at="w")
    p.arrow((448, 220), (448, 70), color=GREEN, w=2.6); small(p, 456, 160, "radius,", at="e"); small(p, 456, 144, "metallic", at="e"); small(p, 456, 128, "character", at="e"); return p.svg()


# ------------------------------------------------------------------ sizes
@fig
def kinds():
    """Three radii, to scale: Cl2 198 pm, Cu 256 pm, Cl...Cl between molecules about 350 pm."""
    k = .3; L = []
    p = Pic("cov", 150, 150); d = 198 * k; r = 175 * k
    for s in (-1, 1): p.circle((75 + s * d / 2, 80), r, fill="#e8f5e9", color=GREEN, w=1.2)
    for s in (-1, 1): p.dot((75 + s * d / 2, 80), r=3)
    p.dim((75 - d / 2, 80), (75 + d / 2, 80), "198 pm", at="n", color=RED, size=13); L.append(p)
    p = Pic("met", 170, 150); d = 256 * k
    for i in range(2):
        for j in range(2): p.circle((47 + i * d + j * 0, 42 + j * d), d / 2, fill=SAND, w=1.2); p.dot((47 + i * d, 42 + j * d), r=3)
    p.dim((47, 42), (47 + d, 42), "256 pm", at="n", color=RED, size=13); L.append(p)
    p = Pic("vdw", 190, 150); d = 198 * k; D = 350 * k
    for x in (47, 47 + D):
        for y in (75 - d / 2, 75 + d / 2): p.circle((x, y), r, fill="#e8f5e9", color=GREEN, w=1.2)
        for y in (75 - d / 2, 75 + d / 2): p.dot((x, y), r=3)
    p.dim((47, 75 + d / 2), (47 + D, 75 + d / 2), "350 pm", at="n", color=RED, size=13); L.append(p); assert near2(2 * r, D)
    return panels(L, cols=3, captions=["covalent radius: 99 pm", "metallic radius: 128 pm", "van der Waals radius: 175 pm"], gap=14)
def near2(a, b): return abs(a - b) < 1e-6
@fig
def radius():
    L = []; q = frame("r1", (0, 7.6), (40, 200), 38, 1.15, "", "radius / pm", (), (50, 100, 150, 200))
    for i, g in enumerate((1, 2, 13, 14, 15, 16, 17)): q.text((i + 1, 40), str(g), at="s", size=13)
    q.text((4, 40), "group", at="s", size=14, gap=28)
    for els, c, nm in (("Li Be B C N O F", BLUE, "period 2"), ("Na Mg Al Si P S Cl", RED, "period 3")):
        P = [(i + 1, RAD[e]) for i, e in enumerate(els.split())]; assert all(a[1] > b[1] for a, b in zip(P, P[1:]))
        for a, b in zip(P, P[1:]): q.seg(a, b, color=c, w=2.4)
        for e, a in zip(els.split(), P): q.dot(a, e, at="ne" if c == RED else "sw", color=c, size=13)
    q.text((5.6, 165), "period 3", color=RED, size=14); q.text((2.2, 62), "period 2", color=BLUE, size=14); L.append(q)
    r = frame("r2", (0, 90), (40, 280), 3.4, .77, "atomic number", "radius / pm", (0, 20, 40, 60, 80), (50, 100, 150, 200, 250))
    for els, c in (("Li Na K Rb Cs", BLUE), ("F Cl Br I At", RED)):
        P = [(Z[e], RAD[e]) for e in els.split()]; assert all(a[1] < b[1] for a, b in zip(P, P[1:]))
        for a, b in zip(P, P[1:]): r.seg(a, b, color=c, w=2.4)
        for e, a in zip(els.split(), P): r.dot(a, e, at="se" if e == "Li" else "e" if e == "F" else "nw" if c == BLUE else "se", color=c, size=13)
    r.text((68, 235), "group 1", color=BLUE, size=14); r.text((66, 98), "group 17", color=RED, size=14); L.append(r)
    return panels(L, cols=2, captions=["across a period: smaller", "down a group: larger"], gap=16)
@fig
def ions():
    """Ten electrons each, drawn to scale from Pauling's radii."""
    p = Pic("ions", 640, 190); k = .36; x = 0; last = 999
    for s, (z, r) in PAULING.items():
        assert r < last; last = r; x += r * k + 9; p.circle((x, 105), r * k, fill=CORAL if "−" in s else SKY, w=1.3); p.dot((x, 105), r=2.4); small(p, x, 28, s, size=15); small(p, x, 8, f"{r} pm", size=13); x += r * k + 17
    return p.svg()
@fig
def ionsize():
    L = []; k = .3
    for a, ra, b, rb, z, ea, eb in (("Na", 186, "Na$^{+}$", 95, 11, 11, 10), ("F", 64, "F$^{−}$", 136, 9, 9, 10)):
        p = Pic(a, 250, 170); p.circle((65, 95), ra * k, fill=SAND, w=1.3); p.circle((190, 95), rb * k, fill=SKY if a == "Na" else CORAL, w=1.3); p.arrow((124, 95), (150, 95), w=2)
        for x, s, r, e in ((65, a, ra, ea), (190, b, rb, eb)): p.dot((x, 95), r=2.4); small(p, x, 24, f"{s}: {r} pm", size=14); small(p, x, 6, f"{z} p, {e} e", size=13)
        L.append(p)
    return panels(L, cols=2, captions=["a cation is smaller", "an anion is larger"], gap=14)
@fig
def dblock():
    q = frame("dblock", (20, 32), (110, 175), 36, 2.6, "3d series", "metallic radius / pm", (), (120, 140, 160)); P = [(Z[s], r) for s, r in D3.items()]
    for a, b in zip(P, P[1:]): q.seg(a, b, color=BLUE, w=2.4)
    for (s, r), a in zip(D3.items(), P): q.dot(a, s, at="n", color=BLUE, size=13)
    assert min(D3.values()) == 125 and D3["Sc"] - D3["Zn"] == 27; return q.svg()


# ------------------------------------------------------------------ ionization
@fig
def ie60():
    q = frame("ie60", (0, 57), (200, 2750), 10.5, .105, "atomic number", "first ionization enthalpy / kJ mol$^{−1}$", (0, 10, 20, 30, 40, 50), (500, 1000, 1500, 2000, 2500)); P = [(Z[s], v) for s, v in IE.items()]
    for a, b in zip(P, P[1:]): q.seg(a, b, color=HELP, w=1.6)
    peaks = [s for s in SYM[1:55] if IE[s] > IE[SYM[Z[s] - 2]] and IE[s] > IE[SYM[Z[s]]]]; assert {"He", "Ne", "Ar", "Kr", "Xe"} <= set(peaks)
    for s, v in IE.items(): q.dot((Z[s], v), r=2.2, color=HELP)
    for s in ("He", "Ne", "Ar", "Kr", "Xe"): q.dot((Z[s], IE[s]), s, at="n", color=RED, size=14)
    for s in ("Li", "Na", "K", "Rb", "Cs"): assert IE[s] < IE[SYM[Z[s]]]; q.dot((Z[s], IE[s]), s, at="s", color=BLUE, size=14)
    return q.svg()
@fig
def ie2():
    q = frame("ie2", (2.3, 10.6), (300, 2300), 46, .125, "atomic number", "first ionization enthalpy / kJ mol$^{−1}$", (3, 4, 5, 6, 7, 8, 9, 10), (500, 1000, 1500, 2000)); els = "Li Be B C N O F Ne".split()
    assert sorted(els, key=IE.get) == "Li B Be C O N F Ne".split()
    for a, b in zip(els, els[1:]): q.seg((Z[a], IE[a]), (Z[b], IE[b]), color=RED if IE[b] < IE[a] else BLUE, w=2.6)
    for e in els: q.dot((Z[e], IE[e]), f"{e} {IE[e]}", at="s" if e in ("Li", "B", "O") else "nw" if e in ("F", "Ne", "N", "C") else "n", size=13)
    return q.svg()
@fig
def penetrate():
    """Radial distributions for a nuclear charge seen as 1: the 2s curve has a small inner hump, and it lies inside the 1s region."""
    R2s = lambda r: r * r * (1 / 8) * (2 - r) ** 2 * math.exp(-r); R2p = lambda r: r ** 4 * math.exp(-r) / 24; q = frame("pen", (0, 14), (0, .22), 34, 900, "distance from the nucleus", "chance of finding the electron", (), ())
    n = 4000; dr = 40 / n; assert all(abs(sum(f(i * dr) for i in range(n)) * dr - 1) < 1e-3 for f in (R2s, R2p))
    near_ = [sum(f(i * dr) for i in range(int(1 / dr))) * dr for f in (R2s, R2p)]; assert near_[0] > 5 * near_[1]
    q.region([(0, 0), (1.6, 0), (1.6, .2), (0, .2)], fill="#eceff1", opacity=1); q.curve(R2s, 0, 14, color=RED, w=2.8); q.curve(R2p, 0, 14, color=BLUE, w=2.8); q.text((7.3, .185), "2s", color=RED, bold=True); q.text((2.2, .185), "2p", color=BLUE, bold=True); q.text((.8, .1), "core", size=13); q.arrow((3.0, .055), (.95, .054), color=RED, w=1.6)
    return q.svg()
@fig
def jump():
    q = frame("jump", (.4, 4.6), (0, 12500), 80, .019, "electron number", "energy for each electron of Al / kJ mol$^{−1}$", (1, 2, 3, 4), (0, 3000, 6000, 9000, 12000)); v = SUCC["Al"]; assert v[3] / v[2] > 4 and max(v[1] / v[0], v[2] / v[1]) < 3.2
    for i, y in enumerate(v): q.region([(i + .7, 0), (i + 1.3, 0), (i + 1.3, y), (i + .7, y)], fill=SKY if i < 3 else CORAL, opacity=1); q.text((i + 1, y), str(y), at="n", size=13, gap=4)
    return q.svg()


# ------------------------------------------------------------------ gaining electrons
@fig
def gain():
    L = []
    for name, els, c in (("group 16", "O S Se Te", SKY), ("group 17", "F Cl Br I", CORAL)):
        q = frame(name, (0, 4.6), (0, 410), 48, .5, "", "energy given out / kJ mol$^{−1}$", (), (0, 100, 200, 300)); E = els.split(); assert -EGH[E[0]] < -EGH[E[1]] > -EGH[E[2]] > -EGH[E[3]]
        for i, e in enumerate(E): y = -EGH[e]; q.region([(i + .7, 0), (i + 1.3, 0), (i + 1.3, y), (i + .7, y)], fill=c, opacity=1); q.text((i + 1, y), str(y), at="n", size=13, gap=4); q.text((i + 1, 0), e, at="s", size=14)
        L.append(q)
    return panels(L, cols=2, captions=["group 16", "group 17"], gap=16)
@fig
def eneg():
    q = frame("eneg", (0, 7.6), (.5, 4.3), 44, 60, "", "electronegativity (Pauling)", (), (1, 2, 3, 4))
    for i, g in enumerate((1, 2, 13, 14, 15, 16, 17)): q.text((i + 1, .5), str(g), at="s", size=13)
    q.text((4, .5), "group", at="s", size=14, gap=28)
    for els, c in (("Li Be B C N O F", BLUE), ("Na Mg Al Si P S Cl", RED)):
        P = [(i + 1, EN[e]) for i, e in enumerate(els.split())]; assert all(a[1] < b[1] for a, b in zip(P, P[1:]))
        for a, b in zip(P, P[1:]): q.seg(a, b, color=c, w=2.4)
        for e, a in zip(els.split(), P): q.dot(a, e, at="nw" if c == BLUE else "se", color=c, size=13)
    return q.svg()
@fig
def diagonal():
    p = Pic("diagonal", 330, 190); rows = [("Li", "Be", "B", "C"), ("Na", "Mg", "Al", "Si")]; at = {}
    for j, r in enumerate(rows):
        for i, s in enumerate(r): x, y = 40 + i * 70, 105 - j * 70; p.rect(x, y, 56, 50, fill="#fafafa"); word(p, x + 28, y + 25, s, 17, True); at[s] = (x + 28, y + 25)
    for a, b in (("Li", "Mg"), ("Be", "Al"), ("B", "Si")): (x, y), (u, v) = at[a], at[b]; assert u - x == 70 and v - y == -70; p.arrow((x + 17, y - 17), (u - 17, v + 17), color=RED, w=2.6, both=True)
    for i, g in enumerate((1, 2, 13, 14)): word(p, 68 + i * 70, 172, str(g), 13, color=HELP)
    return p.svg()


# ------------------------------------------------------------------ effective charge
def slater(z):
    """Effective charge on an outer s/p electron, Li to Ar, by Slater's rules."""
    if z <= 10: return z - 2 * .85 - (z - 3) * .35
    return z - 2 - 8 * .85 - (z - 11) * .35
@fig
def zeff():
    q = frame("zeff", (2, 19), (0, 19), 26, 13, "atomic number", "charge", (3, 5, 7, 9, 11, 13, 15, 17), (0, 5, 10, 15)); assert near2(slater(11), 2.2) and near2(slater(17), 6.1) and near2(slater(3), 1.3) and near2(slater(9), 5.2)
    q.seg((3, 3), (18, 18), color=HELP, w=1.8, dash=DASH); q.text((13, 14.4), "nuclear charge", color=HELP, size=13, at="w")
    for a, b in ((3, 10), (11, 18)):
        q.seg((a, slater(a)), (b, slater(b)), color=RED, w=2.4)
        for z in range(a, b + 1): q.dot((z, slater(z)), color=RED, r=3)
    for z, at in ((3, "w"), (10, "n"), (11, "w"), (18, "n")): q.text((z, slater(z)), SYM[z - 1], at=at, size=13)
    q.text((14.3, 1.9), "effective charge (Slater)", color=RED, size=13); return q.svg()


# ------------------------------------------------------------------ for the tests
@fig
def t_ie():
    """First ionization enthalpies of eight elements in a row: Cu to Kr."""
    els = SYM[28:36]; assert els[0] == "Cu" and els[-1] == "Kr"; q = frame("t_ie", (.4, 8.6), (400, 1450), 48, .22, "eight elements with atomic numbers in a row", "first ionization enthalpy / kJ mol$^{−1}$", (), (500, 750, 1000, 1250))
    P = [(i + 1, IE[s]) for i, s in enumerate(els)]
    for a, b in zip(P, P[1:]): q.seg(a, b, color=HELP, w=1.8)
    for (x, y), s in zip(P, "EJLMQRXZ"): q.dot((x, y), s, at="s" if s in "LR" else "n", color=BLUE, size=15)
    return q.svg()
@fig
def t_li():
    """Square root of the energy that removes the outer electron from Li, Be+, B2+, C3+."""
    q = frame("t_li", (2, 8.4), (0, 12), 62, 24, "atomic number", "√E, with E in eV", (2, 3, 4, 5, 6, 7, 8), (0, 2, 4, 6, 8, 10, 12)); P = [(z, math.sqrt(e)) for z, e in LI.items()]; st = [b[1] - a[1] for a, b in zip(P, P[1:])]; assert max(st) - min(st) < .08
    for y in range(2, 13, 2): q.seg((2, y), (8.4, y), color="#dfe6ea", w=1)
    for x in range(3, 9): q.seg((x, 0), (x, 12), color="#dfe6ea", w=1)
    q.seg(P[0], P[-1], color=BLUE, w=1.8)
    for (z, y), s in zip(P, ("Li", "Be$^{+}$", "B$^{2+}$", "C$^{3+}$")): q.dot((z, y), s, at="nw", color=RED, size=14)
    return q.svg()
@fig
def t_succ():
    v = SUCC["Al"]; q = frame("t_succ", (.4, 4.6), (0, 12500), 74, .017, "electron number", "energy needed / kJ mol$^{−1}$", (1, 2, 3, 4), (0, 3000, 6000, 9000, 12000))
    for i, y in enumerate(v): q.region([(i + .7, 0), (i + 1.3, 0), (i + 1.3, y), (i + .7, y)], fill=GREY, opacity=1)
    return q.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
