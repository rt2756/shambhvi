"""Figures for class 11 chemistry Ch 11, Hydrogen. Bars and curves are drawn from the tables below, the water and peroxide molecules from
bond angles in space (checked), the ice net from a true hexagon lattice, and the enrichment curve from its equation."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce as _ce
from class12_chemistry_1 import frame
from class11_chemistry_4 import FILL, shape, az, TET, pyr, between, lew, ball, at, ang, BLUE, RED, GREEN, GREY

def ce(s):
    m = re.fullmatch(r"(.+?)(?:\^(\d)([+-])|([+-]))", s)
    return _ce(m[1]) + "$^{" + (m[2] or "") + (m[3] or m[4]).replace("-", "−") + "}$" if m else _ce(s)
OUT = out_dir("assets/img/class11/chemistry/11")
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
IE = dict(H=1312, Li=520, Na=496, K=419, Rb=403, Cs=374, F=1681, Cl=1251, Br=1140, I=1008)
BE = (("Cl–Cl", 243), ("H–H", 436), ("O=O", 498), ("N≡N", 946))
FUEL = (("hydrogen", 141.9, 10.0), ("methane", 55.6, None), ("butane (LPG)", 49.1, 27.7), ("petrol", 46.4, 34.2))
WATER = "#e1f5fe"


def bars(name, rows, ymax, h, w=46, gap=18, unit="", colors=None, fmt="{:g}"):
    p = Pic(name, 20 + len(rows) * (w + gap), h + 60)
    p.seg((10, 34), (14 + len(rows) * (w + gap), 34), w=1.6)
    for i, (s, v) in enumerate(rows):
        x = 20 + i * (w + gap); p.rect(x, 34, w, round(v / ymax * h, 1), fill=(colors or {}).get(s, "#90caf9"), lw=1.2)
        p.text((x + w / 2, 34), s, at="s", size=14); p.text((x + w / 2, 34 + v / ymax * h), fmt.format(v), at="n", size=13, gap=3)
    return p


# ------------------------------------------------------------------ place and isotopes
@fig
def ionis():
    c = {k: "#a5d6a7" for k in ("Li", "Na", "K", "Rb", "Cs")}; c.update({k: "#ffcc80" for k in ("F", "Cl", "Br", "I")}); c["H"] = "#ef9a9a"
    p = bars("ionis", [(k, IE[k]) for k in ("Li", "Na", "K", "Rb", "Cs", "H", "F", "Cl", "Br", "I")], 1700, 190, w=42, gap=16, colors=c)
    p.text((165, 125), "group 1", size=14, color=GREEN); p.text((515, 235), "group 17", size=14, color="#ef6c00"); return p.svg()
@fig
def isotopes():
    p = Pic("isotopes", 600, 190)
    for i, (n, s, nm, sh) in enumerate(((0, "$^{1}$H", "protium", "99.985 %"), (1, "$^{2}$H or D", "deuterium", "0.015 %"), (2, "$^{3}$H or T", "tritium", "traces, radioactive"))):
        c = (100 + 200 * i, 122); p.circle(c, 54, color=GREY, w=1.3, dash="4 4"); p.circle((c[0] + 54 * math.cos(.7), c[1] + 54 * math.sin(.7)), 5, fill=BLUE, color=BLUE)
        pts = {0: [(0, 0)], 1: [(-10, 0), (10, 0)], 2: [(-10, -6), (10, -6), (0, 11)]}[n]
        for k, d in enumerate(pts): p.circle((c[0] + d[0], c[1] + d[1]), 10, fill="#ef9a9a" if k == 0 else "#cfd8dc", w=1.2); p.text((c[0] + d[0], c[1] + d[1]), "p" if k == 0 else "n", size=12)
        assert len(pts) == 1 + n; p.text((c[0], 50), s, size=16, bold=True); p.text((c[0], 30), nm, size=14); p.text((c[0], 12), sh, size=13, color=GREY)
    return p.svg()


# ------------------------------------------------------------------ making it
@fig
def cell():
    p = Pic("cell", 560, 290); p.rect(130, 40, 300, 110, fill=WATER, color="none", lw=0); p.poly([(130, 185), (130, 40), (430, 40), (430, 185)], close=False, lw=2)
    for x, gas, h, c in ((200, "H2", 150, BLUE), (360, "O2", 75, RED)):
        p.rect(x - 24, 70, 48, 175, fill=WATER, color="none", lw=0); p.poly([(x - 24, 70), (x - 24, 245), (x + 24, 245), (x + 24, 70)], close=False, lw=1.8); p.rect(x - 23, 244 - h * .8, 46, h * .8, fill="#ffffff", color="none", lw=0); p.seg((x - 24, 244 - h * .8), (x + 24, 244 - h * .8), color=BLUE, w=1.4)
        p.text((x, 244 - h * .4), ce(gas), size=16); p.rect(x - 4, 48, 8, 60, fill="#78909c", lw=1); p.poly([(x, 48), (x, 22), (x + (-110 if x < 280 else 110), 22)], close=False, lw=2)
    p.text((84, 22), "−", at="w", size=20, bold=True); p.text((476, 22), "+", at="e", size=18, bold=True); p.text((120, 130), "cathode", at="w", size=14, color=BLUE); p.text((440, 130), "anode", at="e", size=14, color=RED)
    p.text((280, 100), "water with", size=13); p.text((280, 82), "some alkali", size=13); p.text((280, 268), "twice as much hydrogen as oxygen", size=14); return p.svg()
def flow(name, w, h, nodes, arrows, notes=()):
    p = Pic(name, w, h)
    for x, y, ww, s, c in nodes:
        L = s.split("|"); hh = 22 * len(L) + 10; p.rect(x - ww / 2, y - hh / 2, ww, hh, fill=c, lw=1.3, rx=6)
        for i, l in enumerate(L): p.text((x, y + 11 * (len(L) - 1) - 22 * i), l, size=15)
    for a, b, s, side in arrows:
        p.arrow(a, b); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); L = [l for l in s.split("|") if l]
        for i, l in enumerate(L): p.text((m[0], m[1] + (16 * (len(L) - 1 - i) if side == "n" else -16 * i if side == "s" else 8 * (len(L) - 1) - 16 * i)), l, at=side, size=13, gap=6)
    for q, t in notes: p.text(q, t, size=13)
    return p.svg()
@fig
def routes():
    return flow("routes", 700, 210, [(70, 165, 120, "natural gas|" + ce("CH4"), "#ffe0b2"), (70, 45, 120, "coal, coke|C", "#cfd8dc"), (320, 105, 130, "synthesis gas|CO + " + ce("H2"), "#fff59d"), (610, 105, 130, ce("CO2") + " + " + ce("H2"), "#c8e6c9")],
        [((132, 155), (252, 120), "", "n"), ((132, 55), (252, 90), "", "s"), ((388, 105), (542, 105), "more steam, 673 K|iron chromate", "n"), ((610, 78), (610, 30), "wash out " + ce("CO2"), "w")],
        [((215, 158), "steam, 1270 K, Ni"), ((205, 48), "steam, 1270 K")])


# ------------------------------------------------------------------ properties and fuel
@fig
def bonds(): return bars("bonds", BE, 1000, 170, w=60, gap=34, colors={"H–H": "#ef9a9a"}).svg()
@fig
def fuel():
    a = bars("fa", [(n.split(" ")[0], m) for n, m, _ in FUEL], 150, 150, w=52, gap=26, colors={"hydrogen": "#ef9a9a"}, fmt="{:.1f}"); b = bars("fb", [("liquid " + ce("H2"), 10.0), ("butane", 27.7), ("petrol", 34.2)], 37, 150, w=52, gap=34, colors={"liquid " + ce("H2"): "#ef9a9a"}, fmt="{:.1f}")
    return panels([a, b], cols=2, captions=["heat of burning per kilogram, MJ/kg", "heat of burning per litre of liquid, MJ/L"], gap=34)
@fig
def fuelcell():
    p = Pic("fuelcell", 560, 260); p.rect(230, 40, 100, 150, fill="#fff8e1", lw=1.3); p.rect(206, 40, 24, 150, fill="#90a4ae", lw=1.3); p.rect(330, 40, 24, 150, fill="#90a4ae", lw=1.3)
    p.text((280, 165), "lets only", size=13); p.text((280, 149), "H$^{+}$ pass", size=13); p.arrow((240, 110), (320, 110), color=GREEN, w=2.4); p.text((280, 114), "H$^{+}$", at="n", size=15, color=GREEN)
    p.arrow((100, 110), (200, 110)); p.text((95, 110), ce("H2"), at="w", size=17); p.arrow((460, 140), (360, 140)); p.text((465, 140), ce("O2") + " (air)", at="e", size=16); p.arrow((360, 75), (460, 75)); p.text((465, 75), ce("H2O"), at="e", size=16)
    p.poly([(218, 190), (218, 230), (262, 230)], close=False, lw=2); p.poly([(298, 230), (342, 230), (342, 190)], close=False, lw=2); p.circle((280, 230), 18, fill="#fff59d"); p.text((280, 230), "M", size=15, bold=True)
    p.arrow((218, 198), (218, 224), color=BLUE); p.arrow((342, 224), (342, 198), color=BLUE); p.text((208, 212), "electrons", at="w", size=13, color=BLUE); p.text((218, 34), "anode", at="s", size=14, color=RED); p.text((342, 34), "cathode", at="s", size=14, color=BLUE); return p.svg()


# ------------------------------------------------------------------ hydrides
P1 = ["H", "He"]; ROWS = {2: "Li Be B C N O F Ne", 3: "Na Mg Al Si P S Cl Ar", 4: "K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr", 5: "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe", 6: "Cs Ba La Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn"}
@fig
def hydmap():
    p = Pic("hydmap", 690, 250); w, h = 36, 28; ION, COV, MET, GAP, NO = "#ffcc80", "#a5d6a7", "#90caf9", "#eeeeee", "#ffffff"
    metal = set("Sc Ti V Cr Y Zr Nb La Hf Ta Pd".split()); gapg = {7, 8, 9}
    for r, s in ROWS.items():
        E = s.split(); G = [1, 2] + list(range(13, 19)) if len(E) == 8 else list(range(1, 19))
        for g, e in zip(G, E):
            c = NO if g == 18 else ION if g <= 2 and e not in ("Be", "Mg") else COV if g >= 13 or e in ("Be", "Mg") else MET if e in metal else GAP if g in gapg else NO
            x, y = 20 + (g - 1) * w, 200 - (r - 1) * h; p.rect(x, y, w, h, fill=c, lw=1); p.text((x + w / 2, y + h / 2), e, size=13)
    p.rect(20, 200, w, h, fill=NO, lw=1); p.text((20 + w / 2, 200 + h / 2), "H", size=13, bold=True); x = 20 + 6 * w; p.rect(x, 60, 3 * w, 3 * h, color=RED, lw=2.4); p.text((x + 1.5 * w, 60 + 3 * h), "hydride gap", at="n", size=14, color=RED)
    for i, (c, t) in enumerate(((ION, "ionic"), (COV, "covalent"), (MET, "metallic"), (NO, "none, or unstable"))): x = 40 + 150 * i; p.rect(x, 16, 20, 16, fill=c, lw=1); p.text((x + 24, 24), t, at="e", size=14)
    return p.svg()
@fig
def interstitial():
    p = Pic("interstitial", 330, 190); a = 44; r = 21; s = a / math.sqrt(2) - r; assert s > 9
    for i in range(6):
        for j in range(4): p.circle((40 + a * i, 32 + a * j), r, fill="#cfd8dc", w=1.2)
    for i, j in ((0, 0), (1, 0), (3, 0), (4, 1), (0, 1), (2, 1), (3, 2), (1, 2), (4, 2), (0, 2)): p.circle((40 + a * (i + .5), 32 + a * (j + .5)), 8, fill="#ef9a9a", w=1.2)
    return p.svg()
@fig
def classes():
    out = []; P = lambda n, w=165: Pic(n, w, 170)
    b = P("b", 215); B1, B2 = (72, 85), (142, 85)
    for c, s in ((B1, -1), (B2, 1)):
        for u in (52, -52): e = at(c, 180 + u if s < 0 else u, 48); p0 = at(c, ang(c, e), 13); b.seg(p0, at(e, ang(e, c), 11), w=2.2); ball(b, e, "H", 11, FILL["H"])
    for y in (120, 50):
        h = (107, y)
        for c in (B1, B2): b.seg(at(c, ang(c, h), 14), at(h, ang(h, c), 11), color=RED, w=2.2, dash="5 3")
        ball(b, h, "H", 11, FILL["H"])
    for c in (B1, B2): ball(b, c, "B", 14, FILL["B"])
    c = P("c"); shape(c, (82, 85), "C", [("H", v) for v in TET], tilt=8, L=56); n = P("n"); shape(n, (82, 85), "N", [("H", v) for v in pyr(107)], [(0, 1, 0)], tilt=12, L=56)
    w = math.radians(52.25); o = P("o"); shape(o, (82, 85), "O", [("H", (math.sin(w), -math.cos(w), 0)), ("H", (-math.sin(w), -math.cos(w), 0))], [az(50, 50), az(230, 50)], tilt=0, L=56)
    return panels([b, c, n, o], cols=4, cap_size=14, captions=[ce("B2H6") + ": too few electrons", ce("CH4") + ": just enough", ce("NH3") + ": 1 lone pair", ce("H2O") + ": 2 lone pairs"])


# ------------------------------------------------------------------ water
@fig
def water():
    p = Pic("water", 520, 190); w = math.radians(52.25); O = (110, 125); L = 80
    for s in (-1, 1): h = (O[0] + s * L * math.sin(w), O[1] - L * math.cos(w)); p.seg(at(O, ang(O, h), 17), at(h, ang(h, O), 13), w=2.4); ball(p, h, "H", 14, FILL["H"]); p.text((h[0] + s * 18, h[1] - 10), "δ+", size=15, color=RED, at="e" if s > 0 else "w", gap=2)
    ball(p, O, "O", 18, FILL["O"]); p.text((110, 150), "2δ−", at="n", size=15, color=BLUE); p.text((110, 78), "104.5°", size=14); p.text((165, 118), "95.7 pm", size=14, at="e")
    c = (390, 112); shape(p, c, "O", [("H", v) for v in TET[:2]], tilt=0, L=52)                             # four neighbours of one molecule
    for v in TET:
        k = (93, 84) if v in TET[:2] else (118, 118); e = (c[0] + k[0] * v[0], c[1] + k[1] * v[1]); s = (c[0] + (70 if v in TET[:2] else 18) * v[0], c[1] + (70 if v in TET[:2] else 18) * v[1]); up = v not in TET[:2]; q = at(e, ang(e, s), 27)
        if up: p.seg(e, q, w=2.4)
        p.seg(s, at(e, ang(e, s), 37 if up else 14), color=RED, w=2.4, dash="2 5"); ball(p, e, "O", 13, FILL["O"])                # each bond has one H: near the centre above, near the neighbour below
        if up: ball(p, q, "H", 9, FILL["H"])
    p.text((390, 8), "one molecule, four hydrogen bonds", size=13); p.text((110, 8), "a bent, polar molecule", size=13); return p.svg()
@fig
def ice():
    p = Pic("ice", 480, 270); a = 50; V = set(); Ed = set(); cen = [(95 + a * math.sqrt(3) * (i + .5 * (j % 2)), 75 + 1.5 * a * j) for j in range(2) for i in range(4 - j)]
    for c in cen:
        v = [(round(c[0] + a * math.cos(math.radians(30 + 60 * k)), 1), round(c[1] + a * math.sin(math.radians(30 + 60 * k)), 1)) for k in range(6)]
        near = lambda q: next((u for u in V if dist(u, q) < 1), q)
        v = [near(q) for q in v]; V |= set(v)
        for k in range(6): Ed.add(tuple(sorted((v[k], v[(k + 1) % 6]))))
    # give each edge one H, nearer to its own O: at most two H for one O
    cnt = {v: 0 for v in V}
    order = sorted(Ed); own = {}
    def solve(i):
        if i == len(order): return True
        for o in sorted(order[i], key=lambda v: (cnt[v], v)):
            if cnt[o] < 2:
                cnt[o] += 1; own[order[i]] = o
                if solve(i + 1): return True
                cnt[o] -= 1
        return False
    assert solve(0) and max(cnt.values()) <= 2
    for e in order:
        o = own[e]; q = e[1] if e[0] == o else e[0]; t = ang(o, q); h = at(o, t, a * .37); p.seg(o, h, w=2.4); p.seg(at(o, t, a * .5), q, color=RED, w=2.2, dash="2 4")
    for e in order: o = own[e]; q = e[1] if e[0] == o else e[0]; p.circle(at(o, ang(o, q), a * .4), 5, fill="#eceff1", w=1)
    for v in sorted(V): p.circle(v, 9, fill=FILL["O"], w=1.2)
    for c in cen[:4]: p.text(c, "empty", size=12, color=GREY)
    return p.svg()
def rho(t): return 999.83952 + 16.945176 * t - 7.9870401e-3 * t ** 2 - 46.170461e-6 * t ** 3 + 105.56302e-9 * t ** 4 - 280.54253e-12 * t ** 5
def rw(t): return rho(t) / (1 + 16.879850e-3 * t) / 1000
@fig
def density():
    best = max(range(0, 1200), key=lambda k: rw(k / 100)) / 100; assert abs(best - 3.98) < .03 and abs(rw(25) - .99705) < 2e-5
    q = frame("density", (0, 12), (.9994, 1.0001), 36, 260000, "temperature / °C", "density of liquid water / g cm$^{−3}$", range(0, 13, 2), (.9994, .9996, .9998, 1.0), yf="{:.4f}"); q.curve(rw, 0, 12, color=BLUE, w=3); q.dot((best, rw(best)), color=RED); q.text((best, rw(best)), "4 °C: densest", at="n", size=14, color=RED)
    q.text((3, .99955), "ice at 0 °C: 0.917, far below this graph", at="e", size=13, color=GREY); return q.svg()
@fig
def lake():
    p = Pic("lake", 460, 200); p.poly([(20, 160), (90, 30), (370, 30), (440, 160)], fill="#b3e5fc", lw=2); p.poly([(20, 160), (29, 143), (431, 143), (440, 160)], fill="#f5f5f5", lw=1.6)
    for y, t in ((151, "ice, 0 °C and colder"), (126, "water, 0 °C"), (96, "2 °C"), (48, "4 °C: the densest water sinks here")): p.text((230, y), t, size=14)
    p.text((230, 180), "cold air, −10 °C", size=14, color=GREY); return p.svg()
@fig
def exchange():
    p = Pic("exchange", 640, 250)
    for x, s, i, o, r in ((190, "H$^{+}$ resin", "Ca$^{2+}$, Mg$^{2+}$, Na$^{+}$", "H$^{+}$", "takes cations"), (420, "OH$^{−}$ resin", "Cl$^{−}$, SO$_{4}$$^{2−}$, HCO$_{3}$$^{−}$", "OH$^{−}$", "takes anions")):
        p.rect(x - 45, 60, 90, 130, fill="#fff8e1", lw=1.8, rx=8); p.text((x, 200), s, at="n", size=15, bold=True); p.text((x, 142), r, size=13)
        p.text((x, 112), "gives", size=13); p.text((x, 92), o, size=15, color=RED); p.text((x, 48), "keeps back:", at="s", size=13, color=GREY, gap=0); p.text((x, 30), i, at="s", size=13, color=BLUE, gap=0)
    for a, b in ((85, 140), (240, 370), (470, 540)): p.arrow((a, 125), (b, 125), color=BLUE, w=2.4)
    p.text((80, 134), "hard", at="w", size=14); p.text((80, 116), "water", at="w", size=14); p.text((305, 130), "acidic water", at="n", size=13, gap=3); p.text((545, 134), "pure", at="e", size=14); p.text((545, 116), "water", at="e", size=14); return p.svg()


# ------------------------------------------------------------------ hydrogen peroxide
def hooh(dih, th):
    """Unit vectors: O1 at the origin, O2 along x. Returns H1 (from O1) and H2 (from O2)."""
    t = math.radians(th); d = math.radians(dih); u1 = (math.cos(t), math.sin(t), 0); u2 = (-math.cos(t), math.sin(t) * math.cos(d), math.sin(t) * math.sin(d))
    assert abs(between(u1, (1, 0, 0)) - th) < 1e-6 and abs(between(u2, (-1, 0, 0)) - th) < 1e-6; n1 = (0, u1[1], u1[2]); n2 = (0, u2[1], u2[2]); s = math.sin(t)
    assert abs(between(tuple(v / s for v in n1), tuple(v / s for v in n2)) - dih) < 1e-6; return u1, u2
def book(p, c, dih, th, oo, oh, L=100, l=66):
    a, b = (c[0] - L / 2, c[1]), (c[0] + L / 2, c[1]); u1, u2 = hooh(dih, th); pr = lambda v: (v[0] + .42 * v[2], v[1] - .34 * v[2])
    H1 = (a[0] + l * u1[0], a[1] + l * u1[1]); k = pr(u2); H2 = (b[0] + l * k[0], b[1] + l * k[1])
    pg = [(a[0] - 34, a[1]), (b[0] + 34, b[1]), (b[0] + 34, b[1] + 88), (a[0] - 34, a[1] + 88)]; p.poly(pg, fill="#e3f2fd", color=GREY, lw=1)
    v = pr((0, math.cos(math.radians(dih)), math.sin(math.radians(dih)))); p.poly([pg[0], pg[1], (pg[1][0] + 84 * v[0], pg[1][1] + 84 * v[1]), (pg[0][0] + 84 * v[0], pg[0][1] + 84 * v[1])], fill="#fff8e1", color=GREY, lw=1)
    p.seg(a, b, w=2.6); p.seg(a, H1, w=2.6); p.seg(b, H2, w=2.6)
    for q, s in ((a, "O"), (b, "O"), (H1, "H"), (H2, "H")): ball(p, q, s, 13 if s == "O" else 11, FILL[s])
    p.text((c[0], c[1] + 5), f"{oo} pm", at="n", size=13); p.text((pg[2][0] - 4, pg[2][1] - 4), f"planes at {dih:g}°", at="sw", size=13, color=RED, gap=2); p.text((H1[0] - 8, H1[1] - 32), f"{oh} pm", at="w", size=13, gap=4)
@fig
def peroxide():
    a, b = Pic("pa", 270, 220), Pic("pb", 270, 220); book(a, (130, 105), 111.5, 94.8, "147.5", "95.0"); book(b, (130, 105), 90.2, 101.9, "145.8", "98.8"); return panels([a, b], cols=2, captions=["gas", "crystal"], gap=30)
@fig
def plewis():
    p = Pic("plewis", 260, 90); F = lew(p, (70, 45), {"H1": (-46, 0), "O1": (0, 0), "O2": (56, 0), "H2": (102, 0)}, [("H1", "O1", 1), ("O1", "O2", 1), ("O2", "H2", 1)], lp={"O1": 2, "O2": 2}, lpa={"O1": [90, 270], "O2": [90, 270]}); assert not any(F.values()); return p.svg()
@fig
def anthra():
    return flow("anthra", 620, 210, [(150, 105, 190, "2-ethylanthraquinol|(holds 2 H)", "#ffe0b2"), (470, 105, 190, "2-ethylanthraquinone|(has lost 2 H)", "#c8e6c9"), (310, 190, 70, ce("O2"), "#ef9a9a"), (560, 190, 90, ce("H2O2"), "#fff59d"), (310, 20, 90, ce("H2") + ", Pd", "#90caf9")],
        [((248, 122), (372, 122), "air", "n"), ((372, 88), (248, 88), "", "n"), ((310, 172), (310, 142), "", "n"), ((500, 135), (540, 170), "", "n"), ((310, 38), (310, 80), "", "n")])
@fig
def ladder():
    p = Pic("ladder", 560, 130)
    for x, n, s, c in ((80, "−2", ce("H2O"), "#b3e5fc"), (280, "−1", ce("H2O2"), "#fff59d"), (480, "0", ce("O2"), "#ef9a9a")): p.rect(x - 50, 50, 100, 34, fill=c, lw=1.3, rx=6); p.text((x, 67), s, size=17); p.text((x, 46), "O is " + n, at="s", size=14)
    p.arrow((226, 67), (134, 67), color=BLUE, w=2.4); p.arrow((334, 67), (426, 67), color=RED, w=2.4); p.text((180, 92), "takes 2 electrons:", at="n", size=13, color=BLUE, gap=16); p.text((180, 92), "oxidising agent", at="n", size=13, color=BLUE, gap=0); p.text((380, 92), "gives 2 electrons:", at="n", size=13, color=RED, gap=16); p.text((380, 92), "reducing agent", at="n", size=13, color=RED, gap=0); return p.svg()


# ------------------------------------------------------------------ JEE part
@fig
def zeropoint():
    De, a = 458.0, 1.94; q = frame("zeropoint", (.3, 3.2), (-500, 60), 130, .44, "distance between the nuclei / 100 pm", "energy / kJ mol$^{−1}$", (.5, 1, 1.5, 2, 2.5, 3), (-400, -300, -200, -100, 0)); E = lambda r: De * (1 - math.exp(-a * (r - .741))) ** 2 - De
    q.curve(E, .42, 3.2, color=INK, w=2.4); q.seg((.3, 0), (3.2, 0), color=GREY, w=1, dash="5 4")
    for D, c, n, at_ in ((432.1, RED, "H$_{2}$: 432", 1.45), (439.6, BLUE, "D$_{2}$: 440", 2.15)):
        inn = [r / 1000 for r in range(420, 2500) if E(r / 1000) < -D]; q.seg((inn[0], -D), (inn[-1], -D), color=c, w=2.2); q.seg((inn[-1], -D), (at_, -D), color=c, w=1, dash="2 3"); q.arrow((at_, -D), (at_, 0), color=c, w=1.6, both=True); q.text((at_, -230), n, at="e", size=14, color=c)
    return q.svg()
@fig
def enrich():
    q = frame("enrich", (0, 1), (0, 8), 380, 25, "share of the light hydrogen still in the liquid", "ratio D/H, times the starting value", (0, .2, .4, .6, .8, 1), range(0, 9, 2)); f = lambda x: x ** (1 / 6 - 1); q.curve(f, 8 ** (-6 / 5), 1, color=RED, w=3); q.dot((.1, f(.1))); q.text((.1, f(.1)), f"one tenth left: {f(.1):.1f} times", at="e", size=14, gap=10); return q.svg()


# ------------------------------------------------------------------ tests
@fig
def t_newman():
    out = []
    for n, d in (("P", 20), ("Q", 60), ("R", 112), ("S", 180)):
        p = Pic(n, 150, 150); c = (75, 70); f = at(c, 90, 58); b = at(c, 90 - d, 58)
        p.circle(c, 24, fill="#ef9a9a"); p.seg(c, at(f, 270, 11), w=2.2); p.seg(at(c, 90 - d, 24), at(b, 270 - d, 11), w=2.2)
        ball(p, b, "H", 11, FILL["H"]); ball(p, f, "H", 11, "#fff59d"); p.circle(c, 3, fill=INK); out.append(p)
    return panels(out, cols=4, captions=["P: 20°", "Q: 60°", "R: 112°", "S: 180°"])


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
