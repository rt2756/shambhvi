"""Figures for class 11 chemistry Ch 12, The s-Block Elements. Bars, curves and energy stairs are drawn from the tables below (the notes and the
verify script use the same numbers); ions are circles to scale; molecules come from bond angles in space."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic
from class12_chemistry_1 import frame
from class11_chemistry_4 import FILL, ball, at, ang, lew, BLUE, RED, GREEN, GREY
from class11_chemistry_11 import ce, bars, flow

OUT = out_dir("assets/img/class11/chemistry/12")
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
G1, G2 = ("Li", "Na", "K", "Rb", "Cs"), ("Be", "Mg", "Ca", "Sr", "Ba")
MP = dict(Li=454, Na=371, K=337, Rb=312, Cs=302, Be=1560, Mg=923, Ca=1115, Sr=1050, Ba=1000)
IE1 = dict(Li=520, Na=496, K=419, Rb=403, Cs=374, Be=899, Mg=737, Ca=590, Sr=549, Ba=503)
RAD = dict(Li=76, Na=102, K=138, Rb=152, Cs=167, Be=45, Mg=72, Ca=100, Sr=118, Ba=135)
MOB = dict(Li=38.7, Na=50.1, K=73.5, Rb=77.8, Cs=77.2)
SUB = dict(Li=162, Na=108, K=89, Rb=82, Cs=78)
HYD = dict(Li=-506, Na=-406, K=-330, Rb=-310, Cs=-276)
HF = dict(F=(-616, -577, -567, -558, -554), Cl=(-409, -411, -437, -435, -443), Br=(-351, -361, -394, -395, -406), I=(-270, -288, -328, -334, -347))
OH = dict(Mg=1.65e-4, Ca=2.3e-2, Sr=.146, Ba=.227)
SO4 = dict(Mg=2.9, Ca=1.5e-2, Sr=7.2e-4, Ba=1.05e-5)
TD = (("MgCO3", 300), ("CaCO3", 840), ("SrCO3", 1100), ("BaCO3", 1290))
FLAME = (("Li", "crimson", "#d81b60"), ("Na", "yellow", "#fdd835"), ("K", "violet", "#b39ddb"), ("Rb", "red-violet", "#ad1457"), ("Cs", "blue", "#42a5f5"), ("Ca", "brick red", "#c1440e"), ("Sr", "crimson", "#e53935"), ("Ba", "apple green", "#9ccc65"))
WAVE = dict(Li=670.8, Na=589.2, K=766.5, Rb=780.0, Cs=455.5)
C1, C2 = "#a5d6a7", "#90caf9"


# ------------------------------------------------------------------ the metals
@fig
def melt():
    a = bars("a", [(k, MP[k]) for k in G1], 1600, 210, w=42, gap=14, colors={k: C1 for k in G1}); b = bars("b", [(k, MP[k]) for k in G2], 1600, 210, w=42, gap=14, colors={k: C2 for k in G2})
    return panels([a, b], cols=2, captions=["group 1: melting point / K", "group 2: melting point / K"], gap=30)
@fig
def ionis():
    p = Pic("ionis", 560, 270); p.seg((20, 34), (545, 34), w=1.6)
    for i, (a, b) in enumerate(zip(G1, G2)):
        for j, (s, c) in enumerate(((a, C1), (b, C2))): x = 34 + i * 104 + j * 42; h = IE1[s] / 900 * 190; p.rect(x, 34, 40, h, fill=c, lw=1.2); p.text((x + 20, 34), s, at="s", size=14); p.text((x + 20, 34 + h), str(IE1[s]), at="n", size=13, gap=3)
    for x, c, t in ((330, C1, "group 1"), (430, C2, "group 2")): p.rect(x, 246, 18, 14, fill=c, lw=1); p.text((x + 22, 253), t, at="e", size=14)
    p.text((330, 230), "first ionisation enthalpy, kJ/mol", at="e", size=13); return p.svg()
@fig
def ladder():
    p = Pic("ladder", 520, 310); top = 7733; k = 230 / top; out = []
    for x, s, v, n in ((90, "Na", (496, 4562), 1), (340, "Mg", (737, 1450, 7733), 2)):
        for i, e in enumerate(v): p.rect(x + 48 * i, 34, 44, e * k, fill="#a5d6a7" if i < n else "#ef9a9a", lw=1.2); p.text((x + 48 * i + 22, 34 + e * k), str(e), at="n", size=13, gap=3); p.text((x + 48 * i + 22, 34), ("1st", "2nd", "3rd")[i], at="s", size=13)
        p.text((x + 24 * len(v), 4), {"Na": "sodium", "Mg": "magnesium"}[s], size=14, bold=True)
    p.text((30, 306), "ionisation enthalpies, kJ/mol", at="e", size=13); p.text((30, 288), "green: outer electrons", at="e", size=13, color=GREEN); p.text((30, 270), "red: from the full shell", at="e", size=13, color=RED); return p.svg()
@fig
def ions():
    p = Pic("ions", 640, 250); x = 60
    for s in G1:
        r = RAD[s] * .24; h = 0; p.circle((x, 175), r, fill="#ffcc80", w=1.2); p.text((x, 175), s + "$^{+}$", size=13); p.text((x, 230), f"{RAD[s]} pm", size=13)
        b = MOB[s]; p.rect(x - 24, 30, 48, b, fill=C2, lw=1.2); p.text((x, 30 + b), f"{b:g}", at="n", size=13, gap=3); p.text((x, 30), s + "$^{+}$", at="s", size=14); x += 95
    p.seg((20, 30), (490, 30), w=1.5); p.text((500, 175), "size of the bare ion", at="e", size=13); p.text((500, 74), "speed in water", at="e", size=13); p.text((500, 56), "(molar conductivity)", at="e", size=13); return p.svg()
@fig
def shell():
    out = []
    for s, n, rr in (("Li", 4, 1), ("Cs", 8, 0)):
        p = Pic(s, 230, 210); c = (115, 105); r = RAD[s] * .24; p.circle(c, r, fill="#ffcc80"); p.text(c, s + "$^{+}$", size=13); R = r + 24 + (0 if rr else 14)
        for k in range(n):
            t = 90 + 360 * k / n; o = at(c, t, R); p.seg(at(c, t, r), at(c, t, R - 12), color=RED, w=1.6 if rr else 1, dash="3 3")
            for d in (-52, 52): q = at(o, t + d, 17); p.seg(o, q, w=1.6); p.circle(q, 5, fill=FILL["H"], w=1)
            p.circle(o, 11, fill=FILL["O"], w=1.2); p.text(o, "O", size=12)
        if rr:
            for k in range(10): t = 18 + 36 * k; p.circle(at(c, t, 88), 7, fill="#e1f5fe", color=BLUE, w=1)
        out.append(p)
    return panels(out, cols=2, captions=["small Li$^{+}$: a tight, thick coat of water", "large Cs$^{+}$: a loose coat"], gap=20)
@fig
def flames():
    p = Pic("flames", 640, 170)
    for i, (s, n, c) in enumerate(FLAME):
        x = 45 + 78 * i; p.poly([(x, 150), (x + 9, 122), (x + 19, 96), (x + 17, 72), (x + 8, 58), (x - 8, 58), (x - 17, 72), (x - 19, 96), (x - 9, 122)], fill=c, lw=1); p.rect(x - 8, 40, 16, 18, fill="#b0bec5", lw=1)
        p.text((x, 28), s, size=15, bold=True); p.text((x, 10), n, size=12)
    return p.svg()
@fig
def jump():
    p = Pic("jump", 520, 200)
    for x, up, t in ((60, 1, "the flame lifts the electron"), (320, 0, "it falls back and gives light")):
        p.seg((x, 50), (x + 130, 50), w=2.4); p.seg((x, 150), (x + 130, 150), w=2.4); p.text((x - 6, 50), "3s", at="w", size=15); p.text((x - 6, 150), "3p", at="w", size=15)
        a, b = ((x + 65, 58), (x + 65, 143)) if up else ((x + 65, 143), (x + 65, 58)); p.arrow(a, b, color=BLUE if up else RED, w=2.2); p.circle((x + 65, 150 if up else 50), 6, fill=BLUE); p.text((x + 65, 20), t, size=13)
    p.arrow((395, 100), (455, 100), color="#f9a825", w=3); p.text((460, 100), "589 nm", at="e", size=14); return p.svg()
@fig
def cycle():
    out = []
    for s in ("Li", "Na", "Cs"):
        p = Pic(s, 200, 290); k = .33; y0 = 34; a, b, c = SUB[s], SUB[s] + IE1[s], SUB[s] + IE1[s] + HYD[s]
        L = lambda y, x0, x1: p.seg((x0, y0 + y * k), (x1, y0 + y * k), w=2.4)
        L(0, 10, 80); L(a, 10, 80); L(b, 10, 150); L(c, 100, 170); p.text((45, y0), s + "(s)", at="s", size=13); p.text((45, y0 + a * k), s + "(g)", at="s" if a > 150 else "n", size=13, gap=4 if a > 150 else 3); p.text((60, y0 + b * k), s + "$^{+}$(g)", at="n", size=13); p.text((135, y0 + c * k), s + "$^{+}$(aq)", at="s", size=13)
        p.arrow((20, y0), (20, y0 + a * k), color=RED); p.arrow((35, y0 + a * k + (18 if a < 150 else 0)), (35, y0 + b * k), color=RED); p.arrow((135, y0 + b * k), (135, y0 + c * k), color=BLUE)
        p.text((14, y0 + a * k / 2), str(a), at="w", size=13, color=RED, gap=2); p.text((40, y0 + (a + b) / 2 * k), str(IE1[s]), at="e", size=13, color=RED); p.text((140, y0 + (b + c) / 2 * k), "−" + str(-HYD[s]), at="e", size=13, color=BLUE); p.text((178, y0 + c * k), f"+{c}", at="e", size=14, bold=True, gap=2); out.append(p)
    return panels(out, cols=3, captions=["lithium", "sodium", "caesium"], gap=26)
@fig
def electride():
    p = Pic("electride", 520, 240)
    for cx, s, c0 in ((125, "Na", "#ffcc80"), (385, "e", "#fff59d")):
        c = (cx, 120); p.circle(c, 26 if s == "e" else 22, fill=c0, w=1.4, dash="4 3" if s == "e" else None); p.text(c, "e$^{−}$" if s == "e" else "Na$^{+}$", size=16)
        for k in range(6):
            t = 60 * k + 30; n = at(c, t, 74 if s == "e" else 56); inn = 180 if s == "e" else 0
            for d in (-50, 0, 50): q = at(n, t + inn + d, 20); p.seg(n, q, w=1.6); p.circle(q, 5, fill=FILL["H"], w=1)
            p.circle(n, 11, fill=FILL["N"], w=1.2); p.text(n, "N", size=12)
    p.text((125, 8), "N points to the metal ion", size=14); p.text((385, 8), "H points to the electron", size=14); return p.svg()


# ------------------------------------------------------------------ oxides, halides
@fig
def oxides():
    out = []; P = lambda n: Pic(n, 170, 90)
    a = P("a"); lew(a, (80, 50), {"O": (0, 0)}, [], q=-2, lp={"O": 4}, lpa={"O": [0, 90, 180, 270]}, fc=False, box=(-26, -26, 26, 26))
    b = P("b"); lew(b, (52, 50), {"O1": (0, 0), "O2": (56, 0)}, [("O1", "O2", 1)], q=-2, lp={"O1": 3, "O2": 3}, lpa={"O1": [90, 180, 270], "O2": [90, 0, 270]}, fc=False, box=(-28, -26, 84, 26))
    c = P("c"); lew(c, (52, 50), {"O1": (0, 0), "O2": (56, 0)}, [("O1", "O2", 1)], q=-1, lp={"O1": 3, "O2": 2}, rad="O2", lpa={"O1": [90, 180, 270], "O2": [90, 270, 0]}, fc=False, box=(-28, -26, 84, 26))
    return panels([a, b, c], cols=3, captions=["oxide: O is −2", "peroxide: O is −1", "superoxide: O is −½"], gap=24)
@fig
def halides():
    q = frame("halides", (0, 5), (-650, -200), 84, .6, "", "enthalpy of formation / kJ mol$^{−1}$", (), (-600, -500, -400, -300, -200))
    for i, s in enumerate(G1): q.text((i + .5, -650), s, at="s", size=14)
    for (h, v), c in zip(HF.items(), (RED, GREEN, "#8d6e63", "#7b1fa2")):
        for i in range(4): q.seg((i + .5, v[i]), (i + 1.5, v[i + 1]), color=c, w=2.4)
        for i in range(5): q.dot((i + .5, v[i]), color=c)
        q.text((4.5, v[4]), {"F": "fluorides", "Cl": "chlorides", "Br": "bromides", "I": "iodides"}[h], at="e", size=13, color=c, gap=9)
    return q.svg()
@fig
def polar():
    out = []
    for s, r, sq in (("Mg", 72, 1), ("Ba", 135, 0)):
        p = Pic(s, 250, 160); c = (55, 80); R = r * .26; p.circle(c, R, fill="#ffcc80"); p.text(c, s + "$^{2+}$", size=13); C = (165, 80); Q = [at(C, k, 42) for k in (180, 60, 300)]
        if sq: p.poly([at(C, k, 40 + 38 * max(0, math.cos(math.radians(k - 180))) ** 3 + 20 * max(0, math.cos(math.radians(3 * (k - 60)))) * (abs(k - 180) > 60)) for k in range(0, 360, 4)], fill="#fce4ec", color=RED, lw=1.2)
        else: p.circle(C, 66, fill="#fce4ec", color=RED, w=1.2)
        for q0 in Q: p.seg(C, q0, w=2); ball(p, q0, "O", 12, FILL["O"])
        ball(p, C, "C", 12, FILL["C"]); out.append(p)
    return panels(out, cols=2, captions=["small Mg$^{2+}$ pulls the cloud to itself", "large Ba$^{2+}$ hardly disturbs it"], gap=20)
@fig
def decomp():
    b = bars("decomp", [(ce(a), b) for a, b in TD], 1400, 180, w=70, gap=34, colors={ce(a): C2 for a, _ in TD}); return panels([b], cols=1, captions=["breaks up against 1 bar of CO$_{2}$ above (°C)"])
@fig
def solub():
    q = frame("solub", (0, 4), (-5.4, 1), 95, 34, "", "solubility at 20 °C / mol L$^{−1}$", (), ()); X = {s: i + .5 for i, s in enumerate(("Mg", "Ca", "Sr", "Ba"))}
    for y in range(-5, 2): a, b = q.T((0, y)); q.seg((0, y), (.05, y), w=1.2); q.text((0, y), {0: "1", 1: "10"}.get(y, "10$^{−" + str(-y) + "}$"), at="w", size=13, gap=8)
    for s, x in X.items(): q.text((x, -5.4), s, at="s", size=14)
    for D, c, t, e in ((OH, BLUE, "hydroxides", "n"), (SO4, RED, "sulphates", "e")):
        P = [(X[s], math.log10(v)) for s, v in D.items()]
        for a, b in zip(P, P[1:]): q.seg(a, b, color=c, w=2.6)
        for a in P: q.dot(a, color=c)
        q.text(P[-1], t, at=e, size=14, color=c, gap=9)
    return q.svg()


# ------------------------------------------------------------------ compounds of sodium
@fig
def solvay():
    B, Y, G, R = "#bbdefb", "#fff59d", "#c8e6c9", "#ffe0b2"
    return flow("solvay", 700, 310, [(90, 245, 130, "brine + " + ce("NH3") + "|(cold)", B), (320, 245, 160, "tower: " + ce("CO2") + "|is blown in", Y), (590, 245, 150, ce("NaHCO3") + "|falls out", G), (590, 140, 150, ce("Na2CO3") + "|product", G), (320, 140, 160, ce("NH4Cl") + "|stays dissolved", B), (100, 35, 180, "lime kiln:|" + ce("CaCO3") + " → CaO + " + ce("CO2"), R), (340, 35, 150, ce("CaCl2") + "|by-product", R)],
        [((156, 245), (239, 245), "", "n"), ((401, 245), (514, 245), "", "n"), ((590, 217), (590, 168), "heat", "e"), ((320, 217), (320, 168), "", "n"), ((239, 150), (110, 216), "", "n"), ((340, 112), (340, 63), "", "n"), ((110, 63), (239, 130), "", "n"), ((514, 150), (400, 218), "", "n")],
        [((160, 170), ce("NH3")), ((236, 92), "slaked lime"), ((476, 194), ce("CO2")), ((100, 298), "The kiln's " + ce("CO2") + " also goes to the tower.")][:3] + [((560, 35), "The " + ce("CO2") + " of the kiln"), ((560, 17), "also goes to the tower.")])
@fig
def membrane():
    p = Pic("membrane", 600, 260); p.rect(110, 40, 380, 165, fill="#e1f5fe", color="none", lw=0); p.poly([(110, 225), (110, 40), (490, 40), (490, 225)], close=False, lw=2); p.rect(296, 40, 8, 185, fill="#ffcc80", lw=1.2); p.text((300, 238), "membrane: lets only Na$^{+}$ pass", size=13)
    for x, c, n in ((150, RED, "+ anode"), (442, BLUE, "− cathode")): p.rect(x, 60, 10, 130, fill="#78909c", lw=1); p.text((x + 5, 20), n, size=14, color=c)
    p.text((222, 170), "2Cl$^{−}$ → " + ce("Cl2") + " + 2e$^{−}$", size=13, color=RED); p.text((373, 170), "2" + ce("H2O") + " + 2e$^{−}$ →", size=13, color=BLUE); p.text((373, 152), ce("H2") + " + 2OH$^{−}$", size=13, color=BLUE); p.arrow((262, 105), (342, 105), color=GREEN, w=2.6); p.text((250, 105), "Na$^{+}$", at="w", size=15, color=GREEN)
    p.arrow((60, 80), (108, 80)); p.text((56, 80), "brine", at="w", size=14); p.arrow((492, 80), (540, 80)); p.text((544, 80), "NaOH", at="e", size=14); p.arrow((130, 190), (130, 245), color=RED); p.text((122, 236), ce("Cl2"), at="w", size=14, color=RED); p.arrow((470, 190), (470, 245), color=BLUE); p.text((478, 236), ce("H2"), at="e", size=14, color=BLUE); return p.svg()


# ------------------------------------------------------------------ beryllium, diagonal, calcium
@fig
def becl():
    a = Pic("a", 190, 130); y = 70
    a.seg((95, y), (35, y), w=2.6); a.seg((95, y), (155, y), w=2.6); ball(a, (35, y), "Cl", 15, FILL["Cl"]); ball(a, (155, y), "Cl", 15, FILL["Cl"]); ball(a, (95, y), "Be", 14, FILL["Be"])
    b = Pic("b", 290, 130); B = ((105, y), (185, y)); X = ((145, y + 40), (145, y - 40)); T = ((45, y), (245, y))
    for u, t in zip(B, T):
        b.seg(u, t, w=2.6)
        for v in X: b.seg(u, v, w=2.6)
    for v in X + T: ball(b, v, "Cl", 15, FILL["Cl"])
    for u in B: ball(b, u, "Be", 14, FILL["Be"])
    d = Pic("d", 560, 130); Z = [70 + 105 * i for i in range(5)]                                     # each Be holds 4 Cl: two bridges on each side
    for i, x in enumerate(Z):
        for s in (-1, 1):
            for v in (-34, 34):
                m = x + s * 52.5
                if 0 < m < 545 and not (i == 0 and s < 0) and not (i == 4 and s > 0): d.seg((x, y), (m, y + v), w=2.6)
                else: d.seg((x, y), (x + s * 40, y + v * 40 / 52.5), w=2, dash="4 3")
    for x in Z[:-1]:
        for v in (-34, 34): ball(d, (x + 52.5, y + v), "Cl", 14, FILL["Cl"])
    for x in Z: ball(d, (x, y), "Be", 14, FILL["Be"])
    top = panels([a, b], cols=2, captions=["hot vapour (above about 1200 K)", "cooler vapour: " + ce("Be2Cl4")], gap=30); FIGS_EXTRA["becl_chain"] = d.svg(); return top
FIGS_EXTRA = {}
@fig
def becl_chain(): becl(); return FIGS_EXTRA["becl_chain"]
@fig
def diagonal():
    p = Pic("diagonal", 330, 170)
    for r, row in enumerate((("Li", "Be", "B", "C"), ("Na", "Mg", "Al", "Si"))):
        for g, s in enumerate(row): p.rect(30 + 70 * g, 95 - 70 * r, 62, 60, fill={"Li": "#ffcc80", "Mg": "#ffcc80", "Be": "#ce93d8", "Al": "#ce93d8"}.get(s, "#f5f5f5"), lw=1.3); p.text((61 + 70 * g, 125 - 70 * r), s, size=18)
    for g in (0, 1): p.arrow((80 + 70 * g, 107), (112 + 70 * g, 73), color=RED, w=2.4, both=True)
    return p.svg()
@fig
def lime():
    return flow("lime", 640, 250, [(320, 215, 190, "limestone|" + ce("CaCO3"), "#eceff1"), (540, 115, 170, "quick lime|CaO", "#ffe0b2"), (320, 32, 190, "slaked lime|" + ce("Ca(OH)2"), "#bbdefb"), (95, 115, 170, "in solution|" + ce("Ca(HCO3)2"), "#c8e6c9")],
        [((418, 205), (540, 145), "", "n"), ((540, 87), (418, 42), "", "n"), ((320, 60), (320, 186), "", "n"), ((224, 222), (110, 146), "", "n")],
        [((548, 188), "heat, − " + ce("CO2")), ((540, 50), "+ " + ce("H2O") + ", hot!"), ((355, 124), "+ " + ce("CO2")), ((98, 196), "+ " + ce("CO2") + " + " + ce("H2O"))])
@fig
def gypsum():
    return flow("gypsum", 700, 130, [(95, 75, 150, "gypsum|" + ce("CaSO4") + "·2" + ce("H2O"), "#bbdefb"), (350, 75, 170, "plaster of Paris|" + ce("CaSO4") + "·½" + ce("H2O"), "#fff59d"), (605, 75, 150, "dead burnt|" + ce("CaSO4"), "#ffcdd2")],
        [((172, 85), (263, 85), "393 K", "n"), ((437, 75), (528, 75), "well above|393 K", "n"), ((263, 63), (172, 63), "", "n")], [((218, 45), "+ water: sets")])


# ------------------------------------------------------------------ tests
@fig
def t_tga():
    q = frame("t_tga", (0, 1200), (1.0, 2.5), .42, 130, "temperature / °C", "mass / g", (0, 200, 400, 600, 800, 1000, 1200), (1.0, 1.5, 2.0, 2.5), yf="{:.1f}")
    P = [(0, 2.343), (380, 2.343), (480, 1.903), (800, 1.903), (910, 1.243), (1200, 1.243)]; assert abs(P[0][1] - (.01 * 84.3 + .015 * 100)) < 1e-9 and abs(P[0][1] - P[2][1] - .01 * 44) < 1e-9 and abs(P[2][1] - P[4][1] - .015 * 44) < 1e-9
    for a, b in zip(P, P[1:]): q.seg(a, b, color=RED, w=2.8)
    q.text((190, 2.343), "2.343 g", at="n", size=14); q.text((640, 1.903), "1.903 g", at="n", size=14); q.text((1055, 1.243), "1.243 g", at="n", size=14); return q.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
