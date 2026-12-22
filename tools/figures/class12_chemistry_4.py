"""Figures for class 12 chemistry Ch 4, The d- and f-Block Elements. Graphs are drawn from the tables below, spin boxes from the number of
electrons, tetrahedra from vectors in space, and the Frost diagram from the electrode potentials used in the chapter."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce as _ce
from class12_chemistry_1 import frame
from class11_chemistry_4 import FILL, shape, az, TET, between, bond, BLUE, RED, GREEN, GREY, at

FILL.update(Cr="#ffcc80", Mn="#ce93d8")
def ce(s):
    m = re.fullmatch(r"(.+?)(?:\^(\d)([+-])|([+-]))", s)
    return _ce(m[1]) + "$^{" + (m[2] or "") + (m[3] or m[4]).replace("-", "−") + "}$" if m else _ce(s)
OUT = out_dir("assets/img/class12/chemistry/4")
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
S3, S4, S5 = "Sc Ti V Cr Mn Fe Co Ni Cu Zn".split(), "Y Zr Nb Mo Tc Ru Rh Pd Ag Cd".split(), "La Hf Ta W Re Os Ir Pt Au Hg".split()
S6 = "Ac Rf Db Sg Bh Hs Mt Ds Rg Cn".split(); LN = "La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu".split(); AN = "Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr".split()
MP = ([1814, 1941, 2183, 2180, 1519, 1811, 1768, 1728, 1358, 693], [1799, 2128, 2750, 2896, 2430, 2607, 2237, 1828, 1235, 594], [1193, 2506, 3290, 3695, 3459, 3306, 2719, 2041, 1337, 234])
HA = ([326, 473, 515, 397, 281, 416, 425, 430, 339, 126], [421, 609, 726, 658, 577, 643, 553, 378, 285, 112], [423, 619, 782, 849, 770, 791, 665, 565, 366, 61])
RAD = ([164, 147, 135, 129, 137, 126, 125, 125, 128, 137], [180, 160, 146, 139, 136, 134, 134, 137, 144, 151], [187, 159, 146, 139, 137, 135, 136, 139, 144, 151])
IE = ([631, 656, 650, 653, 717, 762, 758, 736, 745, 906], [1235, 1309, 1414, 1592, 1509, 1561, 1644, 1752, 1958, 1734], [2393, 2657, 2833, 2990, 3260, 2962, 3243, 3402, 3556, 3837])
CYC = dict(Ti=(469, 656, 1309, -1866, -1.63), V=(515, 650, 1414, -1895, -1.18), Cr=(398, 653, 1592, -1925, -.90), Mn=(279, 717, 1509, -1862, -1.18), Fe=(418, 762, 1561, -1998, -.44),
    Co=(427, 758, 1644, -2079, -.28), Ni=(431, 736, 1752, -2121, -.25), Cu=(339, 745, 1958, -2121, .34), Zn=(130, 906, 1734, -2059, -.76))
E32 = dict(Ti=-.37, V=-.26, Cr=-.41, Mn=1.57, Fe=.77, Co=1.97)
OX = dict(Sc="3", Ti="234", V="2345", Cr="23456", Mn="234567", Fe="2346", Co="234", Ni="234", Cu="12", Zn="2"); COMMON = dict(Sc="3", Ti="4", V="5", Cr="36", Mn="27", Fe="23", Co="23", Ni="2", Cu="2", Zn="2")
AOX = dict(Ac="3", Th="4", Pa="345", U="3456", Np="34567", Pu="34567", Am="3456", Cm="34", Bk="34", Cf="3", Es="3", Fm="3", Md="3", No="3", Lr="3")
R3 = [106, 103, 101, 99, 98, 96, 95, 94, 92, 91, 89, 88, 87, 86, 85]
I3 = [1850, 1949, 2086, 2130, 2150, 2260, 2404, 1990, 2114, 2200, 2204, 2194, 2285, 2417, 2022]
sup = lambda s, q: f"{s}$^{{{q}}}$"


# ------------------------------------------------------------------ where they stand
@fig
def blocks():
    p = Pic("blocks", 700, 330); w, h = 36, 27; X = lambda g: 24 + (g - 1) * w; Y = lambda r: 290 - r * h
    def cell(g, r, s="", fill="#fff"):
        p.rect(X(g), Y(r), w, h, fill=fill, lw=1)
        if s: p.text((X(g) + w / 2, Y(r) + h / 2), s, size=13)
    for r in range(1, 8):
        for g in range(1, 19):
            if (g <= 2 and (r > 1 or g == 1)) or (g >= 13 and r > 1) or (g == 18 and r == 1): cell(g, r, "", "#f5f5f5")
    for r, S in ((4, S3), (5, S4), (6, S5), (7, S6)):
        for k, s in enumerate(S): cell(3 + k, r, s, "#ffe0b2" if k < 9 else "#fff8e1")
    for r, S in ((8.6, LN[1:]), (9.6, AN[1:])):
        for k, s in enumerate(S): cell(4 + k, r, s, "#c5cae9")
    for g in range(3, 13): p.text((X(g) + w / 2, Y(3) + 12), str(g), size=12, color=GREY)
    p.text((X(1) + w, Y(1) + h + 9), "s-block", size=13, color=GREY); p.text((X(16), Y(1) + h / 2), "p-block", size=13, color=GREY); p.text((X(8), Y(2) + 8), "d-block: groups 3 to 12", size=15, bold=True)
    p.text((X(3) + w - 4, Y(8.6) + h / 2), "lanthanoids (4f)", at="w", size=13); p.text((X(3) + w - 4, Y(9.6) + h / 2), "actinoids (5f)", at="w", size=13); return p.svg()


def series(name, D, yl, uy, lab, yt, tops):
    q = frame(name, (2.6, 12.9), yl, 50, uy, "group", lab, range(3, 13), yt)
    for S, V, c, nm in zip((S3, S4, S5), D, (GREEN, BLUE, RED), ("3d series", "4d series", "5d series")):
        q.items.append('<path d="M' + " L".join("%g,%g" % q.T((3 + k, v)) for k, v in enumerate(V)) + f'" fill="none" stroke="{c}" stroke-width="2.2"/>')
        for k, (s, v) in enumerate(zip(S, V)):
            o = sorted(d[k] for d in D); q.dot((3 + k, v), color=c, r=3.4); pos = tops.get(s, "n" if v == o[2] else "s" if v == o[0] else "e"); q.text((3 + k, v), s, at=pos, color=c, size=12, gap=5)
    return q


def key(q, x, y, dy, names=(("5d series", RED), ("4d series", BLUE), ("3d series", GREEN))):
    for i, (n, c) in enumerate(names): q.seg((x, y - i * dy), (x + .5, y - i * dy), color=c, w=2.6); q.text((x + .55, y - i * dy), n, at="e", size=13, color=c)


@fig
def melting():
    q = series("melting", MP, (0, 4000), .085, "melting point / K", range(0, 4001, 500), dict(La="s", Y="s", Sc="n", Ti="s", Cd="e", Hg="e", Zn="n", Cu="n", Ag="s", Au="e", Pd="n", Ni="s", Hf="n", Tc="s", Mn="s", Rh="n")); key(q, 10.6, 3800, 230); return q.svg()
@fig
def atomise():
    q = series("atomise", HA, (0, 900), .36, "enthalpy of atomisation / kJ mol$^{−1}$", range(0, 901, 100), dict(La="n", Y="e", Sc="s", Hf="n", Zr="s", Pd="s", Ni="n", Cd="w", Zn="n", Hg="s", Ag="s", Cu="e", Au="n", Co="s", Mn="s", Tc="s")); key(q, 10.6, 860, 50); return q.svg()
@fig
def radii():
    q = series("radii", RAD, (115, 195), 4.1, "metallic radius / pm", range(120, 191, 10), dict(Y="s", Zr="n", Hf="s", Nb="n", Ta="s", Mo="n", W="s", Tc="s", Re="ne", Ru="s", Os="n", Rh="s", Ir="n", Pd="s", Pt="n", Ag="s", Au="n", Cd="s", Hg="n", Mn="nw")); key(q, 7.2, 188, 5)
    assert abs(RAD[1][1] - RAD[2][1]) == 1; return q.svg()


@fig
def ionis():
    q = frame("ionis", (20.5, 30.9), (0, 4200), 46, .085, "", "ionisation enthalpy / kJ mol$^{−1}$", (), range(0, 4001, 500))
    for k, s in enumerate(S3): q.text((21 + k, 0), s, at="s", size=14)
    for V, c, n, up in zip(IE, (GREEN, BLUE, RED), ("first", "second", "third"), ("", "Cr Cu", "Mn Zn")):
        q.items.append('<path d="M' + " L".join("%g,%g" % q.T((21 + k, v)) for k, v in enumerate(V)) + f'" fill="none" stroke="{c}" stroke-width="2.2"/>'); q.text((21.2, V[0]), n, at="n", color=c, size=14, gap=9)
        for k, v in enumerate(V):
            q.dot((21 + k, v), color=c, r=3.6)
            if S3[k] in up.split(): q.text((21 + k, v), f"{S3[k]} {v}", at="n", size=12, color=c, gap=6)
    q.text((26, IE[2][5]), "Fe 2962", at="s", size=12, color=RED); return q.svg()


# ------------------------------------------------------------------ spin boxes
def fill(n, orb):
    """Hund: (up, down) in every orbital."""
    return [(1 if n > i else 0, 1 if n > orb + i else 0) for i in range(orb)]
def pairs(n, orb): u = min(n, orb); d = n - u; return u * (u - 1) // 2 + d * (d - 1) // 2
def boxes(p, x, y, occ, w=26, color=INK, hot=()):
    for i, (u, d) in enumerate(occ):
        p.rect(x + i * w, y, w, 28, fill="#fff", lw=1.3)
        for on, dx, a, b in ((u, -4 if d else 0, 5, 23), (d, 4, 23, 5)):
            if on: p.arrow((x + i * w + w / 2 + dx, y + a), (x + i * w + w / 2 + dx, y + b), color=RED if (i, dx > 0 and d) in hot else color, w=1.7)
@fig
def configs():
    p = Pic("configs", 560, 210)
    for i, (n, d, s, ok) in enumerate((("Cr", 5, 1, "found"), ("Cr", 4, 2, "not found"), ("Cu", 10, 1, "found"), ("Cu", 9, 2, "not found"))):
        x, y = 30 + 275 * (i // 2), 130 - 90 * (i % 2); occ = fill(d, 5); assert sum(map(sum, occ)) == d and d + s == {"Cr": 6, "Cu": 11}[n]
        p.text((x - 12, y + 14), n, at="c", size=16, bold=True); boxes(p, x + 8, y, occ); boxes(p, x + 158, y, fill(s, 1)); p.text((x + 73, y + 30), "3d", at="n", size=13, gap=2); p.text((x + 171, y + 30), "4s", at="n", size=13, gap=2)
        p.text((x + 95, y - 4), ok + f": {pairs(d, 5)} exchange pairs in 3d", at="s", size=13, color=GREEN if ok == "found" else RED, gap=2)
    return p.svg()
@fig
def exchange():
    p = Pic("exchange", 560, 190)
    for i, (a, na, b, nb, e) in enumerate((("Mn^2+", 5, "Mn^3+", 4, 3260), ("Fe^2+", 6, "Fe^3+", 5, 2962))):
        y = 120 - 85 * i; f = lambda s: ce(s); la, lb = pairs(na, 5), pairs(nb, 5); assert (na - nb) == 1 and (la - lb) == (4 if i == 0 else 0)
        p.text((10, y + 14), f(a), at="e", size=16); boxes(p, 62, y, fill(na, 5), hot=((4, False),) if i == 0 else ((0, True),)); p.text((127, y - 3), f"{la} exchange pairs", at="s", size=13, gap=2)
        p.arrow((205, y + 14), (345, y + 14)); p.text((275, y + 16), f"{e} kJ mol$^{{−1}}$", at="n", size=13, gap=3); boxes(p, 365, y, fill(nb, 5)); p.text((430, y - 3), f"{lb} exchange pairs", at="s", size=13, gap=2); p.text((503, y + 14), f(b), at="e", size=16)
    return p.svg()


def grid(name, els, ox, common, w, rows, sz=8):
    p = Pic(name, 70 + w * len(els), 62 + 30 * len(rows)); X = lambda i: 62 + w * i + w / 2; Y = lambda r: 40 + 30 * rows.index(r)
    for r in rows: p.seg((62, Y(r)), (62 + w * len(els), Y(r)), color="#cfd8dc", w=1); p.text((56, Y(r)), f"+{r}", at="w", size=14)
    for i, e in enumerate(els):
        p.text((X(i), 24), e, at="s", size=14, gap=3)
        for c in ox[e]: hot = c in common[e]; p.circle((X(i), Y(int(c))), sz if hot else sz * .55, fill=RED if hot else "#90a4ae", color=RED if hot else "#607d8b", w=1)
    return p.svg()
@fig
def oxstates(): return grid("oxstates", S3, OX, COMMON, 46, [1, 2, 3, 4, 5, 6, 7])
@fig
def actox(): return grid("actox", AN, AOX, {k: "" for k in AN}, 36, [3, 4, 5, 6, 7], 11)


@fig
def cycle():
    p = Pic("cycle", 560, 200); A, Bb, C, D_ = (60, 40), (60, 150), (300, 150), (500, 150)
    for c, s in ((A, "M(s)"), (Bb, "M(g)"), (C, ce("M^2+") + "(g)"), (D_, ce("M^2+") + "(aq)")): p.text(c, s, size=17)
    p.arrow((60, 56), (60, 134)); p.text((54, 95), "$\\Delta_aH$", at="w", size=15, gap=2); p.arrow((92, 150), (262, 150)); p.text((177, 153), "first + second ionisation", at="n", size=14, color=RED, gap=4)
    p.arrow((340, 150), (455, 150)); p.text((397, 153), "hydration", at="n", size=14, color=GREEN, gap=4); p.arrow((95, 42), (480, 134), color=BLUE); p.text((320, 74), "all steps together: decides $E$°", size=14, color=BLUE, at="s", gap=8); return p.svg()
Ecalc = lambda s: sum(CYC[s][:4]) / (2 * 96.485) - 4.44
@fig
def evalues():
    q = frame("evalues", (.5, 9.6), (-2, .6), 52, 105, "", "$E$° / V", (), (-2, -1.5, -1, -.5, 0, .5), yf="{:.1f}"); q.seg((.5, 0), (9.6, 0), w=1, color=GREY, dash="5 4")
    for f, c, n, y in ((lambda s: CYC[s][4], BLUE, "measured", .42), (Ecalc, RED, "from the enthalpies in the table", .22)):
        q.items.append('<path d="M' + " L".join("%g,%g" % q.T((1 + k, f(s))) for k, s in enumerate(CYC)) + f'" fill="none" stroke="{c}" stroke-width="2"/>')
        for k, s in enumerate(CYC): q.dot((1 + k, f(s)), color=c, r=3.6)
        q.seg((.9, y), (1.3, y), color=c, w=2.4); q.text((1.35, y), n, at="e", size=13, color=c)
    for k, s in enumerate(CYC): q.text((1 + k, -2), s, at="s", size=14)
    assert abs(Ecalc("Cu") - .34) < .02 and abs(Ecalc("Zn") + .76) < .02; return q.svg()
@fig
def e32():
    q = frame("e32", (.4, 6.6), (-.8, 2.2), 62, 82, "", "$E$° (" + ce("M^3+") + "/" + ce("M^2+") + ") / V", (), (-.5, 0, .5, 1, 1.5, 2), yf="{:.1f}"); q.seg((.4, 0), (6.6, 0), w=1.2)
    for k, (s, v) in enumerate(E32.items()):
        x, y = q.T((.72 + k, max(v, 0))); q.items.append(f'<rect x="{x}" y="{y}" width="{.56 * 62}" height="{abs(v) * 82}" fill="{"#ef9a9a" if v > 0 else "#90caf9"}" stroke="{INK}"/>')
        q.text((1 + k, v), f"{v:+.2f}".replace("-", "−"), at="n" if v > 0 else "s", size=13); q.text((1 + k, -.8), s, at="s", size=14)
    return q.svg()


# ------------------------------------------------------------------ magnetism and colour
OBS = dict(Ti=(3, 1, 1.75, 1.75), V=(2, 3, 3.86, 3.86), Cr=(2, 4, 4.80, 4.80), Mn=(2, 5, 5.96, 5.96), Fe=(2, 4, 5.3, 5.5), Co=(2, 3, 4.4, 5.2), Ni=(2, 2, 2.9, 3.4), Cu=(2, 1, 1.8, 2.2), Zn=(2, 0, 0, 0))
@fig
def moments():
    q = frame("moments", (.4, 9.6), (0, 6.6), 54, 40, "", "magnetic moment / BM", (), range(0, 7)); so = lambda n: math.sqrt(n * (n + 2))
    for k, (s, (z, n, a, b)) in enumerate(OBS.items()):
        q.text((1 + k, 0), sup(s, f"{z}+"), at="s", size=14); q.seg((.72 + k, so(n)), (1.28 + k, so(n)), color=BLUE, w=3)
        if b > a: q.seg((1 + k, a), (1 + k, b), color=RED, w=5)
        else: q.dot((1 + k, a), color=RED, r=4)
    q.seg((.6, 6.2), (1, 6.2), color=BLUE, w=3); q.text((1.05, 6.2), "spin-only formula", at="e", size=13, color=BLUE); q.dot((5.1, 6.35), color=RED, r=4); q.text((5.2, 6.35), "measured (bar: range of values)", at="e", size=13, color=RED); return q.svg()
@fig
def jump():
    p = Pic("jump", 560, 210)
    for x, up in ((40, 0), (330, 1)):
        for k in range(3): p.seg((x + 44 * k, 60), (x + 44 * k + 34, 60), w=2.4)
        for k in range(2): p.seg((x + 22 + 44 * k, 140), (x + 56 + 44 * k, 140), w=2.4)
        c = (x + 39, 140) if up else (x + 17, 60); p.arrow((c[0], c[1] - 14), (c[0], c[1] + 16), color=RED, w=2.4); p.text((x + 61, 46), ce("Ti^3+") + " (3d$^1$)", at="s", size=14)
    p.arrow((205, 100), (300, 100)); p.text((252, 104), "takes in", at="n", size=13, gap=2); p.text((252, 97), "blue-green light", at="s", size=13, color="#00796b", gap=3); p.arrow((492, 64), (492, 136), both=True, w=1.5); p.text((497, 100), "energy", at="e", size=16); return p.svg()
COL = [("Sc^3+", 0, "#ffffff", "none"), ("Ti^3+", 1, "#8e5bb5", "purple"), ("VO^2+", 1, "#3f7fd0", "blue"), ("V^3+", 2, "#5fa777", "green"), ("V^2+", 3, "#8a63c7", "violet"), ("Cr^3+", 3, "#7a5cae", "violet"), ("Cr^2+", 4, "#4f8fe0", "blue"), ("Mn^3+", 4, "#9c4fae", "violet"),
    ("Mn^2+", 5, "#fbe3ea", "pale pink"), ("Fe^3+", 5, "#f1d65a", "yellow"), ("Fe^2+", 6, "#b7dcae", "pale green"), ("Co^3+", 6, "#4a7fd1", "blue"), ("Co^2+", 7, "#e98aa5", "pink"), ("Ni^2+", 8, "#66bb6a", "green"), ("Cu^2+", 9, "#4aa3df", "blue"), ("Zn^2+", 10, "#ffffff", "none")]
@fig
def colours():
    p = Pic("colours", 640, 215)
    for i, (s, n, c, w) in enumerate(COL):
        x, y = 14 + 78 * (i % 8), 120 - 105 * (i // 8); p.rect(x, y + 20, 64, 38, fill=c, lw=1.2); p.text((x + 32, y + 60), ce(s) + f", d$^{{{n}}}$", at="n", size=13, gap=3); p.text((x + 32, y + 18), w, at="s", size=13, gap=2)
    return p.svg()


# ------------------------------------------------------------------ solids
def lattice(p, x0, y0, nx, ny, a, fn):
    for i in range(nx):
        for j in range(ny): fn((x0 + a * i, y0 + a * j), i, j)
@fig
def solids():
    p = Pic("solids", 600, 190); a = 34
    def m(c, i, j): p.circle(c, 17, fill="#cfd8dc", w=1.2)
    lattice(p, 32, 48, 5, 4, a, m); r = 17 * (math.sqrt(2) - 1); assert r < 7.1
    for i, j in ((0, 0), (1, 2), (3, 1), (2, 0), (3, 2)): p.circle((32 + a * (i + .5), 48 + a * (j + .5)), r, fill="#ef9a9a", w=1.2)
    p.text((100, 22), "interstitial: small atoms in the gaps", at="s", size=14, gap=2); sub = {(1, 1), (3, 0), (2, 3), (4, 2), (0, 2)}
    def s(c, i, j): p.circle(c, 16.4 if (i, j) in sub else 17, fill="#ffcc80" if (i, j) in sub else "#cfd8dc", w=1.2)
    lattice(p, 392, 48, 5, 4, a, s); p.text((460, 22), "alloy: atoms of similar size swap places", at="s", size=14, gap=2); return p.svg()


# ------------------------------------------------------------------ oxoanions
@fig
def oxoions():
    p = Pic("oxoions", 640, 230); R = 13
    shape(p, (90, 125), "Cr", [("O", v) for v in TET], tilt=6); p.text((90, 30), ce("CrO4^2-") + ": one tetrahedron", at="s", size=14)
    shape(p, (560, 125), "Mn", [("O", v) for v in TET], tilt=6); p.text((560, 30), ce("MnO4-") + ": one tetrahedron", at="s", size=14)
    half = 63; L = 66; dx = L * math.sin(math.radians(half)); O = (325, 168); y = O[1] - L * math.cos(math.radians(half)); c1, c2 = (O[0] - dx, y), (O[0] + dx, y)
    t = math.degrees(math.acos((-dx * dx + (O[1] - y) ** 2) / L ** 2)); assert abs(t - 126) < .01
    for c, sg in ((c1, -1), (c2, 1)):
        u = ((O[0] - c[0]) / L, (O[1] - c[1]) / L, 0); w = (-u[1] * -sg, u[0] * -sg, 0)          # w lies in the paper, at right angles to the bridge bond
        T = []
        for k in range(3):
            a = math.radians(45 + 120 * k); s, co = math.sin(math.radians(109.47)), math.cos(math.radians(109.47)); T.append((co * u[0] + s * math.cos(a) * w[0], co * u[1] + s * math.cos(a) * w[1], s * math.sin(a)))
        for v in T: assert abs(between(u, v) - 109.47) < .05
        bond(p, c, O, 1, R, R); shape(p, c, "Cr", [("O", v) for v in T], tilt=0, L=58)
    p.circle(O, R, fill="#ef9a9a"); p.text(O, "O", size=14); p.text((325, 128), "126°", size=14, color=RED); p.text((325, 30), ce("Cr2O7^2-") + ": two tetrahedra share a corner", at="s", size=14); return p.svg()


def flow(name, w, h, nodes, arrows, notes=()):
    p = Pic(name, w, h)
    for k, (x, y, s, c) in nodes.items():
        lines = s.split("|"); ww = max(len(l.replace("$", "").replace("{", "").replace("}", "").replace("_", "").replace("^", "")) for l in lines) * 8.2 + 18; p.rect(x - ww / 2, y - 11 * len(lines) - 4, ww, 22 * len(lines) + 8, fill=c, lw=1.3)
        for i, l in enumerate(lines): p.text((x, y + 11 * (len(lines) - 1) - 22 * i), l, size=15)
    for a, b, s, side in arrows:
        p.arrow(a, b); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); L = s.split("|")
        if side in "ns":
            for i, l in enumerate(L): p.text((m[0], m[1] + (17 * (len(L) - 1 - i) if side == "n" else -17 * i)), l, at=side, size=13, gap=5)
        else:
            for i, l in enumerate(L): p.text((m[0], m[1] + 8.5 * (len(L) - 1) - 17 * i), l, at=side, size=13, gap=8)
    for q, l in notes: p.text(q, l, at="e", size=13)
    return p.svg()
@fig
def make_cr():
    N = dict(a=(70, 150, ce("FeCr2O4") + "|chromite ore", "#d7ccc8"), b=(330, 150, ce("Na2CrO4") + "|yellow", "#fff59d"), c=(570, 150, ce("Na2Cr2O7") + "|orange", "#ffcc80"), d=(570, 35, ce("K2Cr2O7") + "|orange crystals", "#ffb74d"))
    return flow("make_cr", 660, 200, N, [((130, 150), (283, 150), "melt with " + ce("Na2CO3") + "|in air", "n"), ((377, 150), (518, 150), "add " + ce("H2SO4"), "n"), ((570, 122), (570, 63), "add KCl", "w")])
@fig
def make_mn():
    N = dict(a=(60, 150, ce("MnO2") + "|black", "#bdbdbd"), b=(330, 150, ce("K2MnO4") + "|green", "#a5d6a7"), c=(600, 150, ce("KMnO4") + "|purple", "#ce93d8"), d=(330, 35, ce("Mn^2+") + " salt", "#fce4ec"))
    return flow("make_mn", 660, 200, N, [((95, 150), (284, 150), "melt with KOH|in air or with " + ce("KNO3"), "n"), ((376, 150), (555, 150), "electric current|(or add acid)", "n"), ((385, 40), (575, 121), "", "n")], notes=(((478, 52), "peroxodisulphate"),))


# ------------------------------------------------------------------ f-block
@fig
def lnradii():
    q = frame("lnradii", (56, 72), (82, 114), 32, 9.5, "atomic number", "ionic radius / pm", range(57, 72, 2), range(85, 114, 5)); q.items.append('<path d="M' + " L".join("%g,%g" % q.T((57 + k, v)) for k, v in enumerate(R3)) + f'" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    for k, v in enumerate(R3): q.dot((57 + k, v), color=BLUE, r=3.4); q.text((57 + k, v), sup(LN[k], "3+"), at="ne", size=12, color=BLUE, gap=3)
    for z, v, s in ((62, 111, "Sm"), (63, 109, "Eu")): q.dot((z, v), color=RED, r=3.4); q.text((z, v), sup(s, "2+"), at="e", size=12, color=RED)
    for z, v, s in ((58, 92, "Ce"), (59, 90, "Pr"), (65, 84, "Tb")): q.dot((z, v), color=GREEN, r=3.4); q.text((z, v), sup(s, "4+"), at="w", size=12, color=GREEN)
    return q.svg()
def third(name, labels):
    q = frame(name, (56.3, 72), (1700, 2600), 32, .3, "atomic number", "third ionisation enthalpy / kJ mol$^{−1}$", range(57, 72, 2), range(1800, 2601, 200)); q.items.append('<path d="M' + " L".join("%g,%g" % q.T((57 + k, v)) for k, v in enumerate(I3)) + f'" fill="none" stroke="{RED}" stroke-width="2"/>')
    for k, v in enumerate(I3):
        q.dot((57 + k, v), color=RED, r=3.6)
        if labels: q.text((57 + k, v), LN[k], at="n" if LN[k] not in ("Gd", "Lu", "La", "Er") else "s", size=13)
    return q.svg()
@fig
def lnthird(): return third("lnthird", True)
@fig
def lnreact():
    p = Pic("lnreact", 520, 300); c = (260, 150); p.circle(c, 26, fill="#c5cae9"); p.text(c, "Ln", size=18, bold=True)
    for a, s, h in ((90, ce("Ln2O3"), "burn in " + ce("O2")), (30, ce("Ln^3+") + " + " + ce("H2"), "acids"), (-30, ce("Ln(OH)3") + " + " + ce("H2"), "water"), (-90, ce("LnC2"), "carbon, 2773 K"), (-150, "LnN", "nitrogen, heat"), (150, ce("Ln2S3"), "sulphur, heat")):
        e = at(c, a, 104 if a % 180 == 90 else 150); p.arrow(at(c, a, 30), e); p.text(at(c, a, (104 if a % 180 == 90 else 150) + 4), s, at={90: "n", 30: "e", -30: "e", -90: "s", -150: "w", 150: "w"}[a], size=15, gap=4)
        m = at(c, a, 68 if a % 180 == 90 else 90); p.text(m, h, at={90: "e", -90: "e", 30: "se", -30: "ne", 150: "sw", -150: "nw"}[a], size=13, color=RED, gap=5)
    p.text((365, 150), "halogens: " + ce("LnX3"), at="e", size=15); p.arrow((290, 150), (360, 150)); return p.svg()


# ------------------------------------------------------------------ JEE part
MNO2_MN2 = (5 * 1.52 - 3 * 1.69) / 2                                # from the two permanganate potentials
FR = {0: 0, 2: -2 * 1.18, 3: -2 * 1.18 + 1.57, 4: -2 * 1.18 + 2 * MNO2_MN2, 7: -2 * 1.18 + 5 * 1.52}; FR[6] = FR[7] - .56
@fig
def frost():
    q = frame("frost", (-.3, 7.6), (-3, 6), 62, 36, "oxidation number of manganese", "$nE$° / V", range(0, 8), range(-3, 7)); K = sorted(FR); q.seg((-.3, 0), (7.6, 0), w=1, color=GREY, dash="5 4")
    q.items.append('<path d="M' + " L".join("%g,%g" % q.T((k, FR[k])) for k in K) + f'" fill="none" stroke="{BLUE}" stroke-width="2.2"/>'); q.seg((4, FR[4]), (7, FR[7]), color=RED, w=1.6, dash="6 4"); q.seg((2, FR[2]), (4, FR[4]), color=RED, w=1.6, dash="6 4")
    for k, s, a in ((0, "Mn", "n"), (2, ce("Mn^2+"), "s"), (3, ce("Mn^3+"), "w"), (4, ce("MnO2"), "se"), (6, ce("MnO4^2-"), "w"), (7, ce("MnO4-"), "n")): q.dot((k, FR[k]), color=BLUE, r=4); q.text((k, FR[k]), s, at=a, size=14)
    line = lambda a, b, x: FR[a] + (FR[b] - FR[a]) * (x - a) / (b - a); assert FR[6] > line(4, 7, 6) and FR[3] > line(2, 4, 3) and FR[4] < line(2, 7, 4); return q.svg()
@fig
def cro5():
    p = Pic("cro5", 260, 190); c = (130, 95); p.text(c, "Cr", size=20); O = {"top": (130, 160), "a": (52, 118), "b": (52, 62), "c": (208, 118), "d": (208, 62)}
    for o in O.values(): p.text(o, "O", size=19)
    bond(p, c, O["top"], 2, 14, 11)
    for k in "abcd": bond(p, c, O[k], 1, 16, 12)
    bond(p, O["a"], O["b"], 1, 11, 11); bond(p, O["c"], O["d"], 1, 11, 11); p.text((130, 20), ce("CrO5") + ": two peroxide groups", size=14); return p.svg()
@fig
def hydrated():
    p = Pic("hydrated", 640, 250)
    for i, (s, n) in enumerate((("Ti^2+", 2), ("V^2+", 3), ("Cr^3+", 3), ("Mn^2+", 5), ("Fe^2+", 6), ("Fe^3+", 5), ("Co^2+", 7), ("Ni^2+", 8), ("Cu^2+", 9))):
        x, y = 30 + 208 * (i % 3), 196 - 76 * (i // 3); occ = [[0, 0] for _ in range(5)]
        for e in range(n):                                             # weak field: one electron in each of the five orbitals first, then pairs from below
            occ[e % 5][e // 5] = 1
        boxes(p, x, y, [tuple(o) for o in occ[:3]], w=24); boxes(p, x + 84, y, [tuple(o) for o in occ[3:]], w=24); p.text((x + 66, y + 30), ce(s) + f": d$^{{{n}}}$", at="n", size=14, gap=2); assert sum(map(sum, occ)) == n
    p.text((66, 10), "left three boxes: $t_{2g}$ (lower), right two boxes: $e_g$ (higher)", at="e", size=13, color=GREY); return p.svg()


# ------------------------------------------------------------------ tests
@fig
def t_third():
    q = frame("t_third", (0, 6.6), (2600, 4000), 58, .17, "", "third ionisation enthalpy / kJ mol$^{−1}$", (), range(2600, 4001, 200))
    for k, (l, s) in enumerate(zip("PQRSTU", ("Cr", "Mn", "Fe", "Co", "Ni", "Cu"))): v = IE[2][S3.index(s)]; q.dot((.8 + k, v), color=RED, r=4); q.text((.8 + k, 2600), l, at="s", size=14)
    q.items.append('<path d="M' + " L".join("%g,%g" % q.T((.8 + k, IE[2][3 + k])) for k in range(6)) + f'" fill="none" stroke="{RED}" stroke-width="2"/>'); return q.svg()
FT = {0: 0, 2: -1.0, 3: -1.6, 4: .6, 5: 1.4}
@fig
def t_frost():
    q = frame("t_frost", (-.3, 5.5), (-2, 2), 78, 62, "oxidation number of M", "$nE$° / V", range(0, 6), (-2, -1, 0, 1, 2)); K = sorted(FT); q.seg((-.3, 0), (5.5, 0), w=1, color=GREY, dash="5 4"); q.items.append('<path d="M' + " L".join("%g,%g" % q.T((k, FT[k])) for k in K) + f'" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
    for k in K: q.dot((k, FT[k]), color=BLUE, r=4); q.text((k, FT[k]), f"{FT[k]:.1f}".replace("-", "−"), at="n" if k in (0, 2, 4, 5) else "s", size=13)
    return q.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
