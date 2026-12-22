"""Figures for class 12 chemistry Ch 2, Electrochemistry. Every graph is calculated: Nernst lines, molar conductivity from the measured points or from
Ka, titration curves from ionic conductivities. The directions of electrons and ions are drawn from the electrode potentials and asserted."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce
from class11_chemistry_7 import cell
from class12_chemistry_1 import frame, root

OUT = out_dir("assets/img/class12/chemistry/2")
RED, BLUE, GREEN = ASK, GIVEN, ANS
ZN, CU, AG, PT, GR = "#b0bec5", "#c77b4b", "#eceff1", "#cfd8dc", "#546e7a"
SZN, SCU, CLEAR = "#eef7fb", "#90caf9", "#e3f2fd"
E0 = {"Zn": -.76, "Fe": -.44, "H": 0, "Cu": .34, "Fe3": .77, "Ag": .80, "O2": 1.23, "Cl": 1.36, "Na": -2.71, "w": -.83, "S2O8": 1.96}
LAM = dict(H=349.6, OH=199.1, Na=50.1, Cl=76.3, Ac=40.9)            # S cm2/mol
S = .059
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
def cap(s): return s.replace("-", "−")
def pot(p, x, y, w, h, level, fill): p.rect(x, y, w, level, fill=fill, color="none", lw=0); p.poly([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], close=False, lw=2.2)
def bridge(p, a, b, y, top, t=14): p.poly([(a, y), (a, top + t), (b, top + t), (b, y), (b - t, y), (b - t, top), (a + t, top), (a + t, y)], fill="#fff3e0", lw=1.6)
def small(p, x, y, s, **kw): p.text((x, y), s, size=kw.pop("size", 13), gap=0, **kw)


# ------------------------------------------------------------------ cells
def against(ext):
    p = Pic(f"against{ext}", 260, 330); pot(p, 12, 60, 105, 85, 62, SZN); pot(p, 143, 60, 105, 85, 62, SCU); bridge(p, 84, 176, 82, 128, 12)
    p.rect(38, 72, 15, 118, fill=ZN); p.rect(207, 72, 15, 118, fill=CU); small(p, 30, 172, "Zn", bold=True, at="w", size=15); small(p, 230, 172, "Cu", bold=True, at="e", size=15)
    p.poly([(45, 190), (45, 250), (85, 250)], close=False, lw=2); p.poly([(175, 250), (215, 250), (215, 190)], close=False, lw=2); p.rect(85, 232, 90, 36, fill="#fff8e1"); p.text((130, 250), f"{ext:.1f} V", bold=True, size=16)
    small(p, 74, 262, "−", bold=True, size=17); small(p, 187, 262, "+", bold=True, size=17)
    d = 0 if abs(ext - 1.1) < 1e-9 else (1 if ext < E0["Cu"] - E0["Zn"] else -1)
    if d: a, b = (80, 180) if d > 0 else (180, 80); p.arrow((a, 292), (b, 292), color=BLUE if d > 0 else RED, w=2.4); small(p, 130, 306, "electrons", color=BLUE if d > 0 else RED)
    else: small(p, 130, 298, "no current", color="#546e7a")
    t = {1: ("Zn dissolves", "Cu is deposited"), 0: ("nothing", "changes"), -1: ("Zn is deposited", "Cu dissolves")}[d]; small(p, 64, 40, t[0]); small(p, 196, 40, t[1]); return p
@fig
def opposing(): return panels([against(v) for v in (1.0, 1.1, 1.2)], cols=3, captions=["outside less than 1.1 V", "exactly 1.1 V", "outside more than 1.1 V"], gap=14)
@fig
def she():
    p = Pic("she", 430, 290); pot(p, 70, 30, 230, 150, 110, CLEAR)
    p.poly([(150, 197), (150, 120), (138, 95), (138, 60), (212, 60), (212, 95), (172, 120), (172, 240), (150, 240), (150, 213)], fill="#ffffff", lw=0, color="none", close=False)
    p.poly([(110, 197), (150, 197), (150, 120), (138, 95), (138, 60)], lw=1.8, close=False); p.poly([(212, 60), (212, 95), (172, 120), (172, 240), (150, 240), (150, 213), (110, 213)], lw=1.8, close=False)
    p.rect(163, 66, 24, 36, fill=GR); p.seg((161, 270), (161, 104), w=2); p.seg((161, 104), (175, 102), w=2)
    p.arrow((92, 205), (146, 205), color=GREEN, w=2.2); small(p, 88, 205, ce("H2") + " gas, 1 bar", at="w", color=GREEN, size=14)
    for c in ((147, 80), (153, 92), (200, 78), (196, 92), (158, 118), (166, 128), (205, 66), (145, 68)): p.circle(c, 3, fill="#ffffff", color=GREEN, w=1.2)
    p.seg((187, 84), (318, 112), color=HELP, w=1.3); small(p, 322, 112, "platinum foil coated", at="e", size=14); small(p, 322, 95, "with platinum black", at="e", size=14)
    p.seg((270, 60), (318, 52), color=HELP, w=1.3); small(p, 322, 52, "H$^{+}$(aq), 1 M", at="e", size=14); small(p, 172, 268, "wire to the other electrode", at="e", size=14); return p.svg()
def electrode(kind):
    p = Pic("electrode_" + kind, 190, 190); pot(p, 25, 20, 140, 100, 75, {"metal": SCU, "redox": "#fff3e0"}.get(kind, CLEAR)); p.seg((95, 185), (95, 150), w=2)
    if kind == "metal": p.rect(87, 34, 16, 118, fill=CU); small(p, 112, 135, "Cu", at="e", size=14); small(p, 135, 60, "Cu$^{2+}$", size=14)
    if kind == "gas":
        p.rect(87, 40, 16, 40, fill=GR); p.seg((95, 150), (95, 80), w=2); p.arrow((55, 160), (55, 62), color=GREEN, w=2); small(p, 48, 168, ce("Cl2"), at="w", color=GREEN, size=14); small(p, 103, 135, "Pt", at="e", size=14); small(p, 136, 60, "Cl$^{−}$", size=14)
        for c in ((62, 46), (70, 58), (78, 70), (76, 44)): p.circle(c, 3, fill="#fff", color=GREEN, w=1.2)
    if kind == "redox": p.rect(87, 34, 16, 118, fill=PT); small(p, 112, 135, "Pt", at="e", size=14); small(p, 58, 60, "Fe$^{2+}$", size=14); small(p, 135, 60, "Fe$^{3+}$", size=14)
    if kind == "salt": p.rect(82, 34, 26, 62, fill="#d7ccc8"); p.rect(89, 34, 12, 118, fill=AG); small(p, 112, 135, "Ag", at="e", size=14); small(p, 78, 74, "AgCl", at="w", size=13); small(p, 138, 60, "Cl$^{−}$", size=14)
    return p
@fig
def electrodes(): return panels([electrode(k) for k in ("metal", "gas", "redox", "salt")], cols=4, captions=["metal and its ion", "gas", "two ions", "metal and its salt"], gap=8, cap_size=14)


# ------------------------------------------------------------------ Nernst
@fig
def e_logq():
    E = lambda x: 1.10 - S / 2 * x; z = 2 * 1.10 / S; assert abs(z - 37.3) < .02 and abs(E(z)) < 1e-9
    q = frame("e_logq", (-5, 42), (0, 1.35), 10.5, 185, "log $Q$", "$E$ of the cell / V", (0, 10, 20, 30, 40), (0, .5, 1.0)); q.curve(E, -5, z, color=RED, w=3); q.dot((0, 1.10)); q.seg((0, 0), (0, 1.10), color=HELP, w=1.4, dash=DASH); q.text((0, 1.10), "$Q$ = 1: $E$ = $E^{°}$ = 1.10 V", at="ne", size=14)
    q.dot((z, 0)); q.text((z, 0), "$Q$ = $K$: $E$ = 0", at="ne", size=14, gap=6); q.text((20, E(20)), "falls 0.0295 V for each power of ten", at="ne", size=14, color=RED, gap=4); return q.svg()
@fig
def triangle():
    p = Pic("triangle", 480, 250); A, B, C = (240, 215), (85, 45), (395, 45); p.seg((205, 190), (105, 72), color=HELP, w=2.4); p.seg((275, 190), (375, 72), color=HELP, w=2.4); p.seg((130, 45), (350, 45), color=HELP, w=2.4)
    p.tag(*A, 96, 44, ["$Δ_{r}G^{°}$"], size=18); p.tag(*B, 80, 44, ["$E^{°}$"], fill=FILL_GREEN, size=18); p.tag(*C, 80, 44, ["$K$"], fill=FILL_ORANGE, size=18)
    p.text((150, 135), "$Δ_{r}G^{°}$ = −$nFE^{°}$", at="w", size=15); p.text((328, 135), "$Δ_{r}G^{°}$ = −$RT$ ln $K$", at="e", size=15); p.text((240, 50), "$E^{°}$ = (0.059 V/$n$) log $K$", at="n", size=15); return p.svg()


# ------------------------------------------------------------------ conductance
@fig
def cond_cell():
    p = Pic("cond_cell", 470, 230); x0, x1 = 95, 285; p.rect(x0, 50, x1 - x0, 110, fill="#e1f5fe", color="none", lw=0); p.poly([(x0, 160), (x0 + 28, 188), (x1 + 28, 188), (x1, 160)], fill="#f1fbff", color=HELP, lw=1); p.poly([(x1, 160), (x1 + 28, 188), (x1 + 28, 78), (x1, 50)], fill=GR, lw=1.6)
    p.poly([(x0, 160), (x0 + 28, 188), (x0 + 28, 78), (x0, 50)], fill="none", color=INK, lw=1.4); p.seg((x0, 50), (x0, 160), w=4); p.seg((x0, 50), (x1, 50), color=HELP, w=1.2); p.seg((x0, 160), (x1, 160), color=HELP, w=1.2)
    p.seg((x0, 110), (45, 110), w=2); p.seg((x1 + 14, 118), (365, 118), w=2); small(p, 190, 105, "solution, conductivity $κ$", size=14); p.dim((x0, 32), (x1, 32), "$l$", at="s"); small(p, 322, 165, "electrode, area $A$", at="e", size=14); return p.svg()
@fig
def wheatstone():
    p = Pic("wheatstone", 460, 300); L, T, Rr, B = (70, 160), (230, 270), (390, 160), (230, 50)
    def res(a, b, s, at, fill="#fff", dx=0):
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); d = math.dist(a, b); u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); n = (-u[1] * 9, u[0] * 9); e = [(m[0] + k * u[0] * 30, m[1] + k * u[1] * 30) for k in (-1, 1)]
        p.seg(a, e[0]); p.seg(e[1], b); p.poly([(e[0][0] + n[0], e[0][1] + n[1]), (e[1][0] + n[0], e[1][1] + n[1]), (e[1][0] - n[0], e[1][1] - n[1]), (e[0][0] - n[0], e[0][1] - n[1])], fill=fill); p.text(m, s, at=at, size=15, gap=22)
    res(L, T, "$R_{1}$ (variable)", "nw"); res(T, Rr, "$R_{2}$ (cell with solution)", "ne", fill="#bbdefb"); res(L, B, "$R_{3}$", "sw"); res(B, Rr, "$R_{4}$", "se")
    p.seg(T, (230, 178)); p.seg((230, 142), B); p.circle((230, 160), 18, fill="#fff", w=2); p.text((230, 160), "P", size=15, bold=True); p.text((252, 160), "detector", at="e", size=13)
    for c in (L, T, Rr, B): p.circle(c, 4, fill=INK)
    p.poly([L, (30, 160), (30, 14), (212, 14)], close=False, lw=2); p.poly([(248, 14), (430, 14), (430, 160), Rr], close=False, lw=2); p.circle((230, 14), 18, fill="#fff", w=2); p.text((230, 14), "~", size=20, bold=True); p.text((254, 14), "a.c. source", at="ne", size=13, gap=12); return p.svg()
@fig
def dilute():
    p = Pic("dilute", 500, 215); n = 8; dens = {}
    for k, (x, h) in enumerate(((40, 70), (280, 140))):
        p.rect(x, 30, 180, h, fill="#e1f5fe", color="none", lw=0); p.seg((x, 185), (x, 30), w=5, color=GR); p.seg((x + 180, 185), (x + 180, 30), w=5, color=GR); p.seg((x, 30), (x + 180, 30), w=1.6)
        for i in range(n): p.circle((x + 28 + 40 * (i % 4) + 6 * (i // 4), 30 + h * (.28 + .46 * (i // 4))), 7, fill=FILL_ORANGE if i % 2 else FILL_GREEN)
        p.rect(x + 64, 36, 52, 52, color=RED, dash="5 4", lw=1.6); dens[k] = n / h; p.text((x + 90, 6), ("volume $V$", "volume 2$V$")[k], size=14, gap=0)
    assert dens[0] == 2 * dens[1]; return p.svg()
KCL = ((.000198, 148.61), (.000309, 148.29), (.000521, 147.81), (.000989, 147.09)); NACL = ((.001, 1.237), (.010, 11.85), (.020, 23.15), (.050, 55.53), (.100, 106.74))
def fit(P): n = len(P); mx = sum(x for x, _ in P) / n; my = sum(y for _, y in P) / n; m = sum((x - mx) * (y - my) for x, y in P) / sum((x - mx) ** 2 for x, _ in P); return my - m * mx, m
def weak(c, K=1.78e-5, L=390.5): a = (-K + math.sqrt(K * K + 4 * K * c)) / (2 * c); return L * a
@fig
def kohlrausch():
    q = frame("kohlrausch", (0, .2), (0, 400), 2300, .72, "√$c$ / (mol L$^{−1}$)$^{1/2}$", "$Λ_{m}$ / S cm$^{2}$ mol$^{−1}$", (0, .05, .1, .15, .2), (0, 100, 200, 300, 400)); f = lambda r: 150.0 - 87.46 * r; g = lambda r: weak(r * r) if r > 1e-6 else 390.5
    q.curve(f, 0, .2, color=BLUE, w=3); q.param(lambda t: t, g, .0012, .2, color=RED, w=3); q.dot((0, 150), color=BLUE); q.text((.12, 139), "KCl (strong)", at="n", color=BLUE, size=14); q.text((.021, 100), "acetic acid (weak)", at="ne", color=RED, size=14, gap=2); assert g(.0012) > 350; return q.svg()
@fig
def kcl_line():
    P = [(math.sqrt(c), L) for c, L in KCL]; a, m = fit(P); assert abs(a - 149.85) < .3 and -92 < m < -84, (a, m)
    q = frame("kcl_line", (0, .035), (146, 151), 13000, 48, "√$c$ / (mol L$^{−1}$)$^{1/2}$", "$Λ_{m}$ / S cm$^{2}$ mol$^{−1}$", (0, .01, .02, .03), (146, 147, 148, 149, 150)); q.curve(lambda x: a + m * x, 0, .035, color=BLUE)
    for r in P: q.dot(r); assert abs(a + m * r[0] - r[1]) < .05
    q.dot((0, a), color=RED); q.text((0, a), "$Λ°_{m}$", at="ne", color=RED, size=15); return q.svg()
@fig
def ex_nacl():
    P = [(math.sqrt(c), k * 1e-2 / (c * 1000) * 1e4) for c, k in NACL]; a, m = fit(P[:3]); assert abs(a - 126) < 1, a
    q = frame("ex_nacl", (0, .34), (100, 130), 1300, 9, "√$c$ / (mol L$^{−1}$)$^{1/2}$", "$Λ_{m}$ / S cm$^{2}$ mol$^{−1}$", (0, .1, .2, .3), (100, 105, 110, 115, 120, 125, 130)); q.curve(lambda x: a + m * x, 0, .34, color=BLUE)
    for r in P: q.dot(r)
    q.dot((0, a), color=RED); q.text((0, a), "$Λ°_{m}$ ≈ 126", at="ne", color=RED, size=14, gap=10); return q.svg()


# ------------------------------------------------------------------ electrolysis
@fig
def refining():
    p = Pic("refining", 480, 290); pot(p, 90, 40, 280, 130, 100, SCU); p.rect(130, 62, 34, 128, fill="#a1662f"); p.rect(310, 62, 14, 128, fill=CU); p.poly([(147, 190), (147, 250), (205, 250)], close=False, lw=2); p.poly([(255, 250), (317, 250), (317, 190)], close=False, lw=2); p.rect(205, 234, 50, 32, fill="#fff8e1"); p.text((219, 250), "+", bold=True, size=18); p.text((241, 250), "−", bold=True, size=18)
    p.arrow((178, 100), (296, 100), color=GREEN, w=2.2); small(p, 237, 114, "Cu$^{2+}$", color=GREEN, size=14); p.arrow((135, 205), (135, 240), color=BLUE); p.arrow((329, 240), (329, 205), color=BLUE); small(p, 128, 224, "electrons", at="w", color=BLUE); small(p, 338, 224, "electrons", at="e", color=BLUE)
    small(p, 82, 140, "impure copper", at="w", size=14); small(p, 82, 122, "anode", at="w", size=14, color=RED); small(p, 378, 140, "pure copper", at="e", size=14); small(p, 378, 122, "cathode", at="e", size=14, color=BLUE)
    for i in range(7): p.circle((128 + 7 * i, 45 + 2 * (i % 2)), 3, fill="#5d4037", w=.8)
    p.seg((150, 42), (150, 22), color=HELP, w=1.2); small(p, 150, 12, "anode mud (Ag, Au)", size=13); return p.svg()
def series_cells(name, items, amp=None):
    n = len(items); W = 40 + 150 * n; p = Pic(name, W, 230); y = 175
    for i, (tag, sol, fill) in enumerate(items):
        x = 40 + 150 * i; pot(p, x, 40, 110, 80, 58, fill); p.rect(x + 22, 52, 8, 95, fill=GR); p.rect(x + 80, 52, 8, 95, fill=GR); small(p, x + 55, 70, sol, size=14); small(p, x + 55, 20, tag, size=14, bold=True)
        small(p, x + 14, 133, "+", size=16, bold=True); small(p, x + 97, 133, "−", size=16, bold=True)
        if i: p.poly([(x - 66, 147), (x - 66, y), (x + 26, y), (x + 26, 147)], close=False, lw=2)
    x9 = 40 + 150 * (n - 1) + 84; m = W / 2; p.poly([(66, 147), (66, 212), (m - 26, 212)], close=False, lw=2); p.poly([(m + 26, 212), (x9, 212), (x9, 147)], close=False, lw=2); p.rect(m - 26, 197, 52, 30, fill="#fff8e1"); p.text((m - 12, 212), "+", bold=True, size=17); p.text((m + 12, 212), "−", bold=True, size=17); return p
@fig
def in_series(): return series_cells("in_series", (("silver cell", "Ag$^{+}$", CLEAR), ("copper cell", "Cu$^{2+}$", SCU), ("gold cell", "Au$^{3+}$", "#fff8e1"))).svg()
def rungs2(name, rows, w=560, h=250, lo=-3, hi=2):
    p = Pic(name, w, h); Y = lambda e: 25 + (e - lo) / (hi - lo) * (h - 50); p.arrow((80, 12), (80, h - 4), w=1.8); p.text((74, h - 8), "$E$ / V", at="w", size=14)
    for e, t, c in rows: y = Y(e); p.seg((74, y), (86, y)); small(p, 68, y, f"{e:+.2f}".replace("-", "−"), at="w", size=14); p.seg((110, y), (170, y), color=c, w=2.6); small(p, 180, y, t, at="e", size=14, color=c)
    return p
@fig
def brine():
    assert E0["Na"] < E0["w"] and E0["O2"] < E0["Cl"]
    a = Pic("brine_c", 330, 170); Y = lambda e: 30 + (e + 3) / 2.6 * 110
    for e, t, c, s in ((E0["Na"], "Na$^{+}$ → Na", HELP, "loses"), (E0["w"], ce("H2O") + " → " + ce("H2") + " + OH$^{−}$", GREEN, "wins: higher $E$")): a.seg((80, Y(e)), (130, Y(e)), color=c, w=3); small(a, 72, Y(e), cap(f"{e:.2f} V"), at="w", size=14); small(a, 138, Y(e) + 9, t, at="e", size=14); small(a, 138, Y(e) - 10, s, at="e", size=13, color=c)
    b = Pic("brine_a", 330, 170)
    for y, e, t, c, s in ((60, E0["O2"], ce("H2O") + " → " + ce("O2") + " + H$^{+}$", HELP, "should win, but is slow"), (125, E0["Cl"], "Cl$^{−}$ → " + ce("Cl2"), GREEN, "wins in practice")): b.seg((80, y), (130, y), color=c, w=3); small(b, 72, y, f"+{e:.2f} V", at="w", size=14); small(b, 138, y + 9, t, at="e", size=14); small(b, 138, y - 10, s, at="e", size=13, color=c)
    return panels([a, b], cols=2, captions=["cathode: who takes electrons?", "anode: who gives electrons?"], gap=20)


# ------------------------------------------------------------------ batteries, corrosion
@fig
def dry_cells():
    p = Pic("dry", 330, 290); p.rect(60, 25, 120, 210, fill=ZN); p.rect(72, 37, 96, 198, fill="#fffde7"); p.rect(86, 45, 68, 180, fill="#616161"); p.rect(111, 52, 18, 200, fill="#212121"); p.rect(106, 252, 28, 10, fill="#fbc02d")
    for y, s, x in ((242, "carbon rod (cathode, +)", 129), (175, ce("MnO2") + " + carbon", 150), (110, "paste of " + ce("NH4Cl") + ", " + ce("ZnCl2"), 162), (55, "zinc can (anode, −)", 176)): p.seg((x, y), (205, y), color=HELP, w=1.3); small(p, 210, y, s, at="e", size=13)
    q = Pic("button", 330, 290); q.rect(40, 90, 150, 26, fill="#8d6e63"); q.rect(40, 116, 150, 18, fill="#e1f5fe"); q.rect(40, 134, 150, 40, fill=ZN); q.poly([(32, 170), (32, 82), (198, 82), (198, 170)], close=False, lw=4); q.poly([(46, 176), (46, 180), (184, 180), (184, 176)], close=False, lw=4)
    for y, s in ((154, "zinc amalgam (anode, −)"), (125, "KOH + ZnO"), (103, "HgO + carbon (cathode, +)")): q.seg((180, y), (212, y), color=HELP, w=1.3); small(q, 216, y, s, at="e", size=13)
    return panels([p, q], cols=2, captions=["dry cell", "mercury cell"], gap=16)
@fig
def lead():
    p = Pic("lead", 520, 270); pot(p, 120, 30, 280, 150, 115, CLEAR); p.rect(165, 48, 22, 150, fill="#90a4ae"); p.rect(333, 48, 22, 150, fill="#6d4c41"); p.poly([(176, 198), (176, 240), (238, 240)], close=False, lw=2); p.poly([(282, 240), (344, 240), (344, 198)], close=False, lw=2); p.circle((260, 240), 22, fill="#fff9c4", w=2); p.text((260, 240), "lamp", size=12)
    p.arrow((186, 252), (228, 252), color=BLUE); p.arrow((292, 252), (334, 252), color=BLUE); small(p, 207, 264, "electrons", color=BLUE, size=12); small(p, 313, 264, "electrons", color=BLUE, size=12)
    small(p, 112, 170, "Pb", at="w", bold=True, size=15); small(p, 112, 150, "anode (−)", at="w", size=13, color=RED); small(p, 408, 170, ce("PbO2"), at="e", bold=True, size=15); small(p, 408, 150, "cathode (+)", at="e", size=13, color=BLUE); small(p, 260, 95, ce("H2SO4") + ", 38%", size=14); small(p, 260, 60, "both plates turn", size=13); small(p, 260, 44, "into " + ce("PbSO4"), size=13); return p.svg()
@fig
def fuel():
    p = Pic("fuel", 540, 280); p.rect(100, 40, 70, 160, fill="#fff"); p.rect(170, 40, 24, 160, fill=GR); p.rect(194, 40, 152, 160, fill=CLEAR); p.rect(346, 40, 24, 160, fill=GR); p.rect(370, 40, 70, 160, fill="#fff")
    p.arrow((40, 170), (125, 170), color=GREEN, w=2.4); small(p, 36, 170, ce("H2"), at="w", bold=True, size=15, color=GREEN); p.arrow((500, 170), (415, 170), color=RED, w=2.4); small(p, 504, 170, ce("O2"), at="e", bold=True, size=15, color=RED); p.arrow((135, 60), (135, 12), color=BLUE, w=2.2); small(p, 128, 18, "water", at="w", size=13, color=BLUE)
    p.arrow((335, 110), (205, 110), color=PURPLE, w=2.4); small(p, 270, 124, "OH$^{−}$", color=PURPLE, size=15); small(p, 270, 65, "NaOH solution", size=13); p.poly([(182, 200), (182, 245), (248, 245)], close=False, lw=2); p.poly([(292, 245), (358, 245), (358, 200)], close=False, lw=2); p.circle((270, 245), 22, fill="#fff9c4", w=2); p.text((270, 245), "lamp", size=12)
    p.arrow((196, 257), (238, 257), color=BLUE); p.arrow((302, 257), (344, 257), color=BLUE); small(p, 217, 269, "electrons", color=BLUE, size=12); small(p, 323, 269, "electrons", color=BLUE, size=12); small(p, 172, 215, "anode (−)", at="w", size=13, color=RED); small(p, 368, 215, "cathode (+)", at="e", size=13, color=BLUE); small(p, 270, 24, "porous electrodes with a catalyst", size=13); return p.svg()
@fig
def rust():
    p = Pic("rust", 540, 230); p.rect(30, 20, 480, 70, fill="#b0bec5"); xs = [120 + 3 * i for i in range(101)]; top = lambda x: 90 + 85 * math.sin(math.pi * (x - 120) / 300) ** .6 if 120 < x < 420 else 90
    p.poly([(x, top(x)) for x in xs], fill="#bbdefb", color=BLUE, lw=1.8); p.poly([(245, 90)] + [(245 + 5 * i, 90 - 20 * math.sin(math.pi * i / 10)) for i in range(11)] + [(295, 90)], fill="#bbdefb", color=INK, lw=1.4)
    small(p, 270, 52, "anode: Fe → Fe$^{2+}$ + 2e$^{−}$", size=14, color=RED); p.arrow((270, 82), (270, 122), color=RED, w=2); small(p, 270, 134, "Fe$^{2+}$", size=14, color=RED); p.arrow((185, 72), (138, 72), color=BLUE, w=2); p.arrow((355, 72), (402, 72), color=BLUE, w=2); small(p, 112, 72, "e$^{−}$", size=14, color=BLUE); small(p, 428, 72, "e$^{−}$", size=14, color=BLUE)
    for x, s in ((95, 1), (445, -1)): p.arrow((x, 165), (x + s * 43, 108), color=GREEN, w=2)
    small(p, 88, 178, ce("O2") + " from air", size=14, color=GREEN); small(p, 452, 178, ce("O2") + " from air", size=14, color=GREEN); small(p, 270, 196, "water drop", size=14); small(p, 270, 30, "iron", size=14, bold=True); small(p, 75, 106, "cathode", size=13, color=BLUE); small(p, 465, 106, "cathode", size=13, color=BLUE); return p.svg()


# ------------------------------------------------------------------ going further
@fig
def iron_path():
    p = Pic("iron_path", 560, 200); X = (70, 290, 500); g1, g2 = -1 * .77, -2 * -.44; assert abs((g1 + g2) - .11) < 1e-9 and round(-(g1 + g2) / 3, 2) == -.04
    for x, s in zip(X, ("Fe$^{3+}$", "Fe$^{2+}$", "Fe")): p.text((x, 130), s, bold=True, size=18)
    for a, b, e, n, g in ((X[0], X[1], "+0.77 V", "1 e$^{−}$", "−0.77 $F$"), (X[1], X[2], "−0.44 V", "2 e$^{−}$", "+0.88 $F$")): m = (a + b) / 2; p.arrow((a + 32, 130), (b - 32, 130), color=BLUE, w=2.2); small(p, m, 160, e + ",  " + n, size=14, color=BLUE); small(p, m, 110, g, size=14, color=RED)
    p.poly([(70, 108), (70, 50), (500, 50)], close=False, color=GREEN, lw=2.2); p.arrow((500, 50), (500, 110), color=GREEN, w=2.2); small(p, 285, 66, "3 e$^{−}$:  −0.77 $F$ + 0.88 $F$ = +0.11 $F$", size=14, color=RED); small(p, 285, 32, "$E^{°}$ = −0.11/3 = −0.04 V", size=14, color=GREEN); small(p, 285, 186, "potentials above the arrows, $Δ_{r}G^{°}$ below", size=13, color="#546e7a"); return p.svg()
@fig
def e_ph():
    q = frame("e_ph", (0, 14), (-1, 1.4), 26, 105, "pH", "$E$ / V", range(0, 15, 2), (-1, -.5, 0, .5, 1)); f = lambda x: -S * x; g = lambda x: 1.23 - S * x; q.curve(f, 0, 14, color=BLUE, w=3); q.curve(g, 0, 14, color=RED, w=3); assert abs(f(14) + .83) < .005 and abs(g(14) - .40) < .005
    q.text((7, g(7)), ce("O2") + ", H$^{+}$ / " + ce("H2O"), at="ne", color=RED, size=14); q.text((7, f(7)), "H$^{+}$ / " + ce("H2"), at="ne", color=BLUE, size=14); q.text((14, g(14)), "0.40 V", at="e", size=13); q.text((14, f(14)), "−0.83 V", at="e", size=13); q.text((3.5, .42), "always 1.23 V apart", size=14); q.arrow((.8, f(.8) + .02), (.8, g(.8) - .02), color=HELP, both=True); return q.svg()
def titre(acid, x, n=1.0, V=100.0, c=5.0):
    """kappa (S/cm) after x mL of 5 M NaOH into 100 mL holding n mmol of acid."""
    v = (V + x) / 1000; b = c * x / 1000 * 1; A = n / 1000; cA, cB = A / v, b / v; Kw = 1e-14
    if acid == "HCl": h = (cA - cB + math.sqrt((cA - cB) ** 2 + 4 * Kw)) / 2; an = cA * LAM["Cl"]
    else: Ka = 1.78e-5; h = root(lambda h: h + cB - cA * Ka / (Ka + h) - Kw / h, 1e-14, 1); an = cA * Ka / (Ka + h) * LAM["Ac"]
    return (h * LAM["H"] + Kw / h * LAM["OH"] + cB * LAM["Na"] + an) / 1000
def titration(name, acid, title=None):
    q = frame(name, (0, .4), (0, 4.6), 620, 45, "NaOH added", "$κ$", (), ()); f = lambda x: titre(acid, x) * 1000; q.curve(f, 0, .4, color=BLUE, w=2.8, n=300); q.seg((.2, 0), (.2, f(.2)), color=HELP, w=1.5, dash=DASH); q.text((.2, .0), "end point", at="ne", size=13, gap=5)
    if acid == "HCl": assert f(0) > f(.1) > f(.2) < f(.3)
    else: assert f(.05) < f(.1) < f(.2) < f(.3) and (f(.3) - f(.25)) > 2 * (f(.15) - f(.1))
    return q
@fig
def titrations(): return panels([titration("tit_s", "HCl"), titration("tit_w", "HAc")], cols=2, captions=["strong acid (HCl)", "weak acid (acetic)"], gap=24)
@fig
def zn_ag(): return cell("zn_ag", "Zn", "Ag", E0["Zn"], E0["Ag"], SZN, "#f3f6f8", ZN, AG, "Zn$^{2+}$", "Ag$^{+}$").svg()


# ------------------------------------------------------------------ test figures
@fig
def t_lines():
    q = frame("t_lines", (-4, 0), (.1, 1.0), 95, 270, "log [ion]", "$E$ / V", range(-4, 1), (.2, .4, .6, .8, 1.0)); 
    for e, n, s, c in ((.80, 1, "P", RED), (.34, 2, "Q", BLUE)): f = lambda x, e=e, n=n: e + S / n * x; q.curve(f, -4, 0, color=c, w=3); q.text((0, f(0)), s, at="e", bold=True, color=c)
    return q.svg()
@fig
def t_joined():
    p = Pic("t_joined", 520, 270); assert E0["Ag"] - E0["Zn"] > E0["Cu"] - E0["Zn"]
    for x, l, r, cl, cr, sl, sr, n in ((20, "Ag", "Zn", AG, ZN, "Ag$^{+}$", "Zn$^{2+}$", "cell 1"), (290, "P", "Q", ZN, CU, "Zn$^{2+}$", "Cu$^{2+}$", "cell 2")):
        pot(p, x, 45, 90, 80, 58, SZN); pot(p, x + 120, 45, 90, 80, 58, SCU if cr == CU else CLEAR); bridge(p, x + 66, x + 144, 66, 112, 11); p.rect(x + 24, 55, 13, 110, fill=cl); p.rect(x + 173, 55, 13, 110, fill=cr); small(p, x + 18, 148, l, at="w", bold=True, size=15); small(p, x + 192, 148, r, at="e", bold=True, size=15); small(p, x + 46, 32, sl, size=13); small(p, x + 164, 32, sr, size=13); small(p, x + 105, 10, n, bold=True, size=14)
    p.poly([(50, 165), (50, 245), (470, 245), (470, 165)], close=False, lw=2); p.poly([(200, 165), (200, 210), (320, 210), (320, 165)], close=False, lw=2); return p.svg()
@fig
def t_lambda():
    q = frame("t_lambda", (0, .2), (0, 300), 2000, .8, "√$c$", "$Λ_{m}$", (), ()); q.curve(lambda r: 130 - 80 * r, 0, .2, color=BLUE, w=3); q.param(lambda t: t, lambda r: weak(r * r, L=270), .0012, .2, color=RED, w=3); q.text((.13, 121), "P", at="n", bold=True, color=BLUE, size=16); q.text((.022, 68), "Q", at="ne", bold=True, color=RED, size=16); q.dot((0, 130), color=BLUE); q.text((0, 130), "R", at="w", bold=True, size=16); return q.svg()
@fig
def t_titr():
    q = frame("t_titr", (0, .4), (0, 4.6), 620, 45, "volume of NaOH", "$κ$", (), ()); q.curve(lambda x: titre("HCl", x) * 1000, 0, .4, color=BLUE, w=2.8, n=300)
    for x, s in ((.08, "P"), (.2, "Q"), (.33, "R")): q.dot((x, titre("HCl", x) * 1000), s, at="ne" if s != "R" else "nw")
    return q.svg()
@fig
def t_series(): return series_cells("t_series", (("cell 1", "Ag$^{+}$", CLEAR), ("cell 2", "M$^{3+}$", "#e8f5e9"))).svg()
@fig
def t_logk():
    q = frame("t_logk", (0, .6), (0, 25), 560, 9, "$E^{°}$ / V", "log $K$", (0, .1, .2, .3, .4, .5, .6), (0, 5, 10, 15, 20, 25))
    for n, s, c in ((1, "P", BLUE), (2, "Q", RED)): b = min(.6, 25 * S / n); q.curve(lambda x, n=n: n * x / S, 0, b, color=c, w=3); q.text((b, n * b / S), s, at="e", bold=True, color=c)
    return q.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
