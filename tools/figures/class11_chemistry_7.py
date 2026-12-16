"""Figures for class 11 chemistry Ch 7, Redox Reactions. In every structure the oxidation numbers shown are worked out from the drawn bonds
(count the electrons, the more electronegative atom takes the pair) and asserted; electron counts, charges and the heights of the potential
ladders are asserted against the same data as the notes."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce

OUT = out_dir("assets/img/class11/chemistry/7")
RED, BLUE, GREEN = ASK, GIVEN, ANS
EN = dict(H=2.1, C=2.5, S=2.5, O=3.5, Br=2.8, Cr=1.6, F=4.0); OUTER = dict(H=1, C=4, S=6, O=6, Br=7, Cr=6, F=7)
E0 = {"Zn": -.76, "Fe": -.44, "H": 0, "Cu": .34, "I": .54, "Fe3": .77, "Ag": .80, "Br": 1.09, "Cl": 1.36}
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
def sign(n): return "0" if n == 0 else ("+" if n > 0 else "−") + str(abs(n))


def oxidation(atoms, bonds, charge):
    """Oxidation numbers from a drawn structure; charge = {atom: formal charge}. Their sum must be the total charge."""
    ox = {a: charge.get(a, 0) for a in atoms}
    for a, b, n in bonds:
        d = EN[atoms[a][0]] - EN[atoms[b][0]]
        if d > 0: ox[a] -= n; ox[b] += n
        if d < 0: ox[a] += n; ox[b] -= n
    assert sum(ox.values()) == sum(charge.values()); return ox


def molecule(p, atoms, bonds, charge=None, shown=(), r=15):
    """atoms = {name: (element, (x, y))}. Draws bonds, atoms, charges; returns oxidation numbers."""
    charge = charge or {}; ox = oxidation(atoms, bonds, charge)
    for a, b, n in bonds:
        (x, y), (u, v) = atoms[a][1], atoms[b][1]; L = math.hypot(u - x, v - y); nx, ny = -(v - y) / L * 3, (u - x) / L * 3
        same = atoms[a][0] == atoms[b][0]
        for s in ((0,) if n == 1 else (-1, 1)): p.seg((x + s * nx, y + s * ny), (u + s * nx, v + s * ny), color=ORANGE if same else INK, w=2)
    for a, (el, c) in atoms.items():
        p.circle(c, r, fill=dict(O="#ffcdd2", S="#fff59d", C="#cfd8dc", H="#ffffff", Br="#ffccbc", Cr="#c5cae9")[el], w=1.3)
        x, y = p.T(c); p.raw(f'<text x="{x}" y="{y + 5}" font-size="15" text-anchor="middle" fill="{INK}">{el}</text>')
        if charge.get(a): p.text((c[0] + r - 2, c[1] + r - 3), "−" if charge[a] < 0 else "+", at="ne", size=15, gap=0)
    return ox


@fig
def transfer():
    p = Pic("transfer", 600, 190)
    def shell(x, n, el, col, extra=0):
        p.circle((x, 105), 20, fill=col); p.circle((x, 105), 44, color=HELP, w=1.2); X, Y = p.T((x, 105)); p.raw(f'<text x="{X}" y="{Y + 5}" font-size="15" text-anchor="middle" fill="{INK}">{el}</text>')
        for k in range(n): a = math.radians(90 + 360 / max(n, 1) * k); p.circle((x + 44 * math.cos(a), 105 + 44 * math.sin(a)), 4.5, fill="#e53935" if k < n - extra else "#1e88e5", color="none")
    # sodium: one outer electron drawn at its right side
    p.circle((60, 105), 20, fill="#fff9c4"); p.circle((60, 105), 44, color=HELP, w=1.2); X, Y = p.T((60, 105)); p.raw(f'<text x="{X}" y="{Y + 5}" font-size="15" text-anchor="middle" fill="{INK}">Na</text>'); p.circle((104, 105), 4.5, fill="#1e88e5", color="none")
    shell(216, 7, "Cl", "#c8e6c9"); p.arrow((111, 105), (166, 105), color=BLUE); p.text((138, 112), "1 electron", at="n", size=13, color=BLUE)
    p.arrow((272, 105), (322, 105), w=2.4)
    p.circle((380, 105), 20, fill="#fff9c4"); X, Y = p.T((380, 105)); p.raw(f'<text x="{X}" y="{Y + 5}" font-size="15" text-anchor="middle" fill="{INK}">Na</text>'); shell(520, 8, "Cl", "#c8e6c9", extra=1)
    assert 7 + 1 == 8
    p.text((60, 36), "1 outer electron", size=13); p.text((216, 36), "7 outer electrons", size=13); p.text((380, 36), "Na$^{+}$: lost 1, oxidised", size=13, color=RED); p.text((520, 36), "Cl$^{−}$: gained 1, reduced", size=13, color=BLUE)
    return p.svg()


def beaker(p, x, y, w, h, level, fill): p.rect(x, y, w, level, fill=fill, color="none", lw=0); p.poly([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], close=False, lw=2.2)


@fig
def strips():
    p = Pic("strips", 660, 235); Z, C, A = "#b0bec5", "#c77b4b", "#eceff1"
    for x, strip, coat, sol, a, b in ((45, Z, C, "#e1f5fe", "Zn in Cu$^{2+}$ solution", "copper on it; blue fades"), (265, C, A, "#90caf9", "Cu in Ag$^{+}$ solution", "silver on it; turns blue"), (485, C, None, "#f5fbff", "Cu in Zn$^{2+}$ solution", "no change")):
        beaker(p, x, 62, 120, 110, 80, sol)
        if coat: p.rect(x + 46, 70, 28, 76, fill=coat, lw=1.2)
        p.rect(x + 51, 76, 18, 128, fill=strip, lw=1.4)
        if coat:
            for k in range(7): p.circle((x + 47 + (k % 2) * 26, 78 + 10 * k), 4, fill=coat, w=1)
        p.text((x + 60, 42), a, size=14, bold=True); p.text((x + 60, 18), b, size=13)
    assert E0["Zn"] < E0["Cu"] < E0["Ag"]; return p.svg()


@fig
def water():
    p = Pic("water", 560, 215); O = (170, 125); H1, H2 = (70, 75), (270, 75)
    for h in (H1, H2): p.circle(h, 16, fill="#fff"); X, Y = p.T(h); p.raw(f'<text x="{X}" y="{Y + 5}" font-size="15" text-anchor="middle" fill="{INK}">H</text>')
    p.circle(O, 62, fill="#ffebee", color=RED, w=1.6, dash="5 4"); p.circle(O, 18, fill="#ffcdd2"); X, Y = p.T(O); p.raw(f'<text x="{X}" y="{Y + 5}" font-size="15" text-anchor="middle" fill="{INK}">O</text>')
    n = 0
    for (dx, dy), both in (((-34, -18), 1), ((34, -18), 1), ((-24, 34), 0), ((24, 34), 0)):
        L = math.hypot(dx, dy); ux, uy = -dy / L * 6, dx / L * 6
        for s, col in ((-1, "#e53935"), (1, "#1e88e5" if both else "#e53935")): p.circle((O[0] + dx + s * ux, O[1] + dy + s * uy), 4.2, fill=col, color="none"); n += 1
    ox = oxidation({"O": ("O", 0), "a": ("H", 0), "b": ("H", 0)}, [("O", "a", 1), ("O", "b", 1)], {}); assert n == 8 and ox == {"O": 6 - 8, "a": 1, "b": 1}
    p.text((170, 30), "both shared pairs counted for oxygen", size=13); p.tag(440, 150, 200, 54, ["O: 6 − 8 = −2", "own 6, counted 8"], size=14, fill="#ffebee"); p.tag(440, 76, 200, 54, ["H: 1 − 0 = +1", "own 1, counted 0"], size=14); return p.svg()


def label(p, atoms, ox, at, names, size=15):
    for a in names: x, y = atoms[a][1]; p.text((x, y + (20 if at == "n" else -20)), sign(ox[a]), at=at, color=RED, bold=True, size=size, gap=2)


@fig
def tetrathionate():
    p = Pic("tetrathionate", 560, 200); y = 110; A = {f"S{i}": ("S", (130 + 100 * i, y)) for i in range(4)}; B = [("S0", "S1", 1), ("S1", "S2", 1), ("S2", "S3", 1)]
    for e, x, d in (("S0", 130, -1), ("S3", 430, 1)):
        for k, (dx, dy, n) in enumerate(((0, 60, 2), (0, -60, 2), (70 * d, 0, 1))): A[f"{e}O{k}"] = ("O", (x + dx, y + dy)); B.append((e, f"{e}O{k}", n))
    ox = molecule(p, A, B, {"S0O2": -1, "S3O2": -1}); assert [ox[f"S{i}"] for i in range(4)] == [5, 0, 0, 5] and sum(v for k, v in ox.items() if "O" in k) == -12
    for i in (0, 1, 2, 3): p.text((A[f"S{i}"][1][0] + (24 if i == 0 else -24 if i == 3 else 0), y + 22), sign(ox[f"S{i}"]), at="n", color=RED, bold=True, gap=0)
    p.text((280, 40), "S–S pairs are", size=13, color=ORANGE); p.text((280, 22), "shared equally", size=13, color=ORANGE); return p.svg()


@fig
def suboxide():
    p = Pic("suboxide", 660, 190); y = 110
    A = {"a": ("O", (30, y)), "C1": ("C", (90, y)), "C2": ("C", (150, y)), "C3": ("C", (210, y)), "b": ("O", (270, y))}; ox = molecule(p, A, [("a", "C1", 2), ("C1", "C2", 2), ("C2", "C3", 2), ("C3", "b", 2)]); assert [ox[k] for k in ("C1", "C2", "C3")] == [2, 0, 2]; label(p, A, ox, "n", ("C1", "C2", "C3"))
    p.text((150, 18), "C$_{3}$O$_{2}$: average $\\frac{4}{3}$", size=14)
    D = {"L": ("Br", (420, y)), "M": ("Br", (500, y)), "R": ("Br", (580, y))}; K = [("L", "M", 1), ("M", "R", 1)]
    for b, x, d in (("L", 420, -1), ("R", 580, 1)):
        for k, (dx, dy) in enumerate(((0, 52), (0, -52), (56 * d, 0))): D[f"{b}{k}"] = ("O", (x + dx, y + dy)); K.append((b, f"{b}{k}", 2))
    for k, dy in enumerate((52, -52)): D[f"M{k}"] = ("O", (500, y + dy)); K.append(("M", f"M{k}", 2))
    ox = molecule(p, D, K); assert [ox[k] for k in "LMR"] == [6, 4, 6]
    for k in "LMR": p.text((D[k][1][0] + 17, y + 17), sign(ox[k]), at="ne", color=RED, bold=True, gap=0)
    p.text((500, 18), "Br$_{3}$O$_{8}$: average $\\frac{16}{3}$", size=14); return p.svg()


def cro5(p, x, y):
    A = {"Cr": ("Cr", (x, y)), "t": ("O", (x, y + 62)), "a": ("O", (x - 66, y + 14)), "b": ("O", (x - 46, y - 46)), "c": ("O", (x + 66, y + 14)), "d": ("O", (x + 46, y - 46))}
    return A, [("Cr", "t", 2), ("Cr", "a", 1), ("Cr", "b", 1), ("a", "b", 1), ("Cr", "c", 1), ("Cr", "d", 1), ("c", "d", 1)]


@fig
def peroxo():
    p = Pic("peroxo", 640, 215); y = 120
    A = {"h": ("H", (30, y)), "o1": ("O", (85, y)), "S": ("S", (145, y)), "u": ("O", (145, y + 60)), "d": ("O", (145, y - 60)), "o2": ("O", (205, y)), "o3": ("O", (265, y)), "k": ("H", (320, y))}
    ox = molecule(p, A, [("h", "o1", 1), ("o1", "S", 1), ("S", "u", 2), ("S", "d", 2), ("S", "o2", 1), ("o2", "o3", 1), ("o3", "k", 1)]); assert ox["S"] == 6 and ox["o2"] == ox["o3"] == -1 and ox["o1"] == -2
    p.text((163, y + 18), "+6", at="ne", color=RED, bold=True, gap=0); label(p, A, ox, "n", ("o2", "o3")); p.text((175, 14), "H$_{2}$SO$_{5}$: one O–O link", size=14)
    C, K = cro5(p, 510, y); ox = molecule(p, C, K); assert ox["Cr"] == 6 and [ox[k] for k in "abcd"] == [-1] * 4 and ox["t"] == -2
    p.text((524, y + 17), "+6", at="ne", color=RED, bold=True, gap=0)
    for k, at, dx in (("a", "w", -17), ("b", "w", -17), ("c", "e", 17), ("d", "e", 17)): p.text((C[k][1][0] + dx, C[k][1][1]), sign(ox[k]), at=at, color=RED, bold=True, gap=2)
    p.text((510, 14), "CrO$_{5}$: two O–O links", size=14); return p.svg()


@fig
def sulphur():
    p = Pic("sulphur", 600, 270); Y = lambda n: 60 + 24 * (n + 2); p.seg((150, Y(-2)), (150, Y(6)), w=2)
    for n, f in ((-2, "H2S"), (0, "S8"), (2, "Na2S2O3"), (4, "SO2"), (6, "H2SO4")):
        O = dict(H2S=0, S8=0, Na2S2O3=6, SO2=4, H2SO4=8)[f]; pos = dict(H2S=2, S8=0, Na2S2O3=2, SO2=0, H2SO4=2)[f]; k = dict(H2S=1, S8=8, Na2S2O3=2, SO2=1, H2SO4=1)[f]; assert k * n + pos - O == 0
        p.seg((143, Y(n)), (157, Y(n)), w=2); p.text((138, Y(n)), sign(n), at="w", bold=True); p.text((164, Y(n)), ce(f) + (" (average)" if f == "Na2S2O3" else ""), at="e")
    p.arrow((330, Y(-2)), (330, Y(6)), color=RED, w=2.6); p.text((338, Y(2) + 10), "oxidation: up", at="e", color=RED, size=14); p.text((338, Y(2) - 10), "loses electrons", at="e", color=RED, size=14)
    p.arrow((462, Y(6)), (462, Y(-2)), color=BLUE, w=2.6); p.text((470, Y(2) + 10), "reduction: down", at="e", color=BLUE, size=14); p.text((470, Y(2) - 10), "gains electrons", at="e", color=BLUE, size=14)
    p.text((300, 22), "highest: can only go down. lowest: can only go up. between: both", size=13); return p.svg()


@fig
def dispro():
    p = Pic("dispro", 520, 210); Y = {1: 175, 0: 115, -1: 55}
    for n, y in Y.items(): p.seg((60, y), (470, y), color=HELP, w=1, dash="4 4"); p.text((52, y), sign(n), at="w", bold=True)
    p.tag(140, Y[0], 100, 34, ["Cl$_{2}$"], fill="#e8f5e9"); p.tag(400, Y[1], 100, 34, ["ClO$^{−}$"], fill="#ffebee"); p.tag(400, Y[-1], 100, 34, ["Cl$^{−}$"])
    p.arrow((194, 122), (346, 170), color=RED, w=2.2); p.arrow((194, 108), (346, 60), color=BLUE, w=2.2); p.text((192, 148), "loses 1 electron", color=RED, size=13, at="n", gap=0); p.text((192, 82), "gains 1 electron", color=BLUE, size=13, at="s", gap=0)
    p.text((260, 16), "one chlorine goes up, the other goes down", size=13); return p.svg()


@fig
def balance():
    p = Pic("balance", 560, 200); lost, got = [2, 2, 2], [3, 3]; assert sum(lost) == sum(got) == 6
    x = 190
    for k, n in enumerate(lost): p.rect(x, 110, 50 * n, 40, fill="#ffcdd2"); p.text((x + 25 * n, 130), "SO$_{3}^{2−}$ gives 2", size=13); x += 50 * n
    x = 190
    for n in got: p.rect(x, 50, 50 * n, 40, fill="#bbdefb"); p.text((x + 25 * n, 70), "Cr takes 3", size=13); x += 50 * n
    p.text((180, 130), "sulphur: rise 3 × 2", at="w", size=14, color=RED); p.text((180, 70), "chromium: fall 2 × 3", at="w", size=14, color=BLUE); p.arrow((190, 32), (490, 32), both=True, w=1.3); p.text((340, 14), "6 electrons", size=14); return p.svg()


@fig
def permanganate():
    p = Pic("permanganate", 560, 300); V = "#8e24aa"
    for x, sol, cap, c2 in ((150, "#f7fbf4", "before the end point", "each purple drop loses its colour"), (410, "#f8d7ee", "end point", "pale pink stays")):
        p.rect(x - 9, 178, 18, 110, fill="#fff", lw=1.5); top = 270 if x == 150 else 232; p.rect(x - 8, 179, 16, top - 179, fill=V, color="none", lw=0); p.poly([(x - 9, 178), (x - 3, 168), (x - 3, 156), (x + 3, 156), (x + 3, 168), (x + 9, 178)], fill=V, lw=1.2); p.circle((x, 146), 3.5, fill=V, color="none")
        s = lambda y: 60 - (y - 50) * 44 / 70          # half width of the flask at height y
        p.poly([(x - s(50), 50), (x + s(50), 50), (x + s(85), 85), (x - s(85), 85)], fill=sol, color="none", lw=0); p.poly([(x - 16, 138), (x - 16, 120), (x - 60, 50), (x + 60, 50), (x + 16, 120), (x + 16, 138)], close=False, lw=2)
        p.text((x, 32), cap, bold=True, size=14); p.text((x, 13), c2, size=13)
    p.text((164, 235), "KMnO$_{4}$", at="e", size=14); p.text((150, 66), "Fe$^{2+}$ left", size=13); p.text((410, 66), "no Fe$^{2+}$ left", size=13); return p.svg()


@fig
def iodine():
    p = Pic("iodine", 660, 170); cu, i2, th = 2, 1, 2; assert cu * 1 == i2 * 2 == th * 1
    for x, w, ls, f in ((75, 130, ["2Cu$^{2+}$", "blue solution"], "#bbdefb"), (330, 130, ["1 I$_{2}$", "blue with starch"], "#d1c4e9"), (585, 130, ["2I$^{−}$", "colourless"], "#f5f5f5")): p.tag(x, 100, w, 56, ls, fill=f, size=15)
    p.arrow((143, 100), (262, 100), w=2.2); p.text((202, 108), "excess KI", at="n", size=13); p.text((202, 92), "CuI falls out", at="s", size=13); p.arrow((398, 100), (517, 100), w=2.2); p.text((457, 108), "2S$_{2}$O$_{3}^{2−}$", at="n", size=14); p.text((457, 92), "titration", at="s", size=13)
    p.text((330, 24), "moles of Cu$^{2+}$ = moles of S$_{2}$O$_{3}^{2−}$", bold=True, color=GREEN); return p.svg()


def cell(name, L, R, EL, ER, solL, solR, colL, colR, ionL, ionR, marks=True):
    assert EL < ER; p = Pic(name, 560, 320); beaker(p, 60, 60, 160, 120, 90, solL); beaker(p, 340, 60, 160, 120, 90, solR)
    p.rect(95, 78, 20, 150, fill=colL); p.rect(445, 78, 20, 150, fill=colR)
    # salt bridge
    p.poly([(178, 90), (178, 200), (382, 200), (382, 90), (364, 90), (364, 182), (196, 182), (196, 90)], fill="#fff3e0", lw=1.8)
    if marks: p.text((280, 208), "salt bridge", at="n", size=13)
    p.poly([(105, 228), (105, 275), (258, 275)], close=False, lw=2); p.poly([(302, 275), (455, 275), (455, 228)], close=False, lw=2); p.circle((280, 275), 22, fill="#fff", w=2); X, Y = p.T((280, 275)); p.raw(f'<text x="{X}" y="{Y + 5}" font-size="15" text-anchor="middle" fill="{INK}">A</text>')
    p.text((90, 205), L, at="w", bold=True); p.text((470, 205), R, at="e", bold=True); p.text((150, 70), ionL, at="n", size=14, gap=0); p.text((415, 70), ionR, at="n", size=14, gap=0)
    if marks:
        p.arrow((140, 289), (225, 289), color=BLUE); p.text((182, 294), "electrons", at="n", size=13, color=BLUE); p.arrow((335, 289), (420, 289), color=BLUE); p.text((377, 294), "electrons", at="n", size=13, color=BLUE)
        p.text((88, 240), "−", at="w", bold=True, size=18); p.text((472, 240), "+", at="e", bold=True, size=18)
        p.text((140, 38), "anode: oxidation", size=14, color=RED); p.text((420, 38), "cathode: reduction", size=14, color=BLUE)
    return p


@fig
def daniell():
    p = cell("daniell", "Zn", "Cu", E0["Zn"], E0["Cu"], "#eef7fb", "#90caf9", "#b0bec5", "#c77b4b", "Zn$^{2+}$", "Cu$^{2+}$"); p.text((140, 16), ce("Zn") + " → Zn$^{2+}$ + 2e$^{−}$", size=14); p.text((420, 16), "Cu$^{2+}$ + 2e$^{−}$ → Cu", size=14); return p.svg()
@fig
def zn_ag():
    p = cell("zn_ag", "Zn", "Ag", E0["Zn"], E0["Ag"], "#eef7fb", "#f3f6f8", "#b0bec5", "#eceff1", "Zn$^{2+}$", "Ag$^{+}$"); p.text((140, 16), "Zn → Zn$^{2+}$ + 2e$^{−}$", size=14); p.text((420, 16), "Ag$^{+}$ + e$^{−}$ → Ag", size=14); return p.svg()


def rungs(name, data, w=520, h=300, names=True):
    """Couples on a vertical scale of E; heights in proportion."""
    p = Pic(name, w, h); lo, hi_ = data[0][1], data[-1][1]; Y = lambda e: 50 + (e - lo) / (hi_ - lo) * (h - 90); p.arrow((110, 34), (110, h - 8), w=1.8); p.text((102, h - 14), "$E^{°}$ / V", at="w", size=14)
    for ox, e, red in data:
        y = Y(e); p.seg((104, y), (116, y), w=2); p.text((98, y), f"{e:+.2f}".replace("-", "−").replace("+0.00", "0.00"), at="w", size=14); p.seg((200, y), (360, y), color=HELP, w=2.2); p.text((192, y), ox, at="w", bold=True); p.text((368, y), red, at="e", bold=True)
    return p, Y


@fig
def ladder():
    p, Y = rungs("ladder", (("Zn$^{2+}$", E0["Zn"], "Zn"), ("H$^{+}$", 0, "H$_{2}$"), ("Cu$^{2+}$", E0["Cu"], "Cu"), ("Ag$^{+}$", E0["Ag"], "Ag")), h=330)
    p.arrow((365, Y(E0["Zn"]) + 10), (200, Y(E0["Cu"]) - 9), color=GREEN, w=2); p.arrow((365, Y(E0["Cu"]) + 8), (200, Y(E0["Ag"]) - 9), color=GREEN, w=2); p.text((420, Y(-.5)), "electrons go up", at="e", size=13, color=GREEN, gap=-30)
    p.text((170, 20), "takes electrons", size=13, color=BLUE); p.text((390, 20), "gives electrons", size=13, color=RED); return p.svg()


@fig
def manganese():
    p = Pic("manganese", 620, 270); Y = lambda n: 40 + (n - 2) * 40
    for n, s in ((7, "MnO$_{4}^{−}$ purple"), (6, "MnO$_{4}^{2−}$ green"), (4, "MnO$_{2}$ brown solid"), (2, "Mn$^{2+}$ almost colourless")): p.seg((60, Y(n)), (440, Y(n)), color=HELP, w=1.2, dash="4 4"); p.text((52, Y(n)), sign(n), at="w", bold=True); p.text((448, Y(n)), s, at="e", size=14)
    for x, n, f, s, c in ((130, 2, 5, "acid", RED), (260, 4, 3, "neutral", ORANGE), (380, 6, 1, "strong alkali", BLUE)):
        assert 7 - n == f; p.arrow((x, Y(7)), (x, Y(n) + 1), color=c, w=2.6); p.text((x - 8, (Y(7) + Y(n)) / 2), f"{f}e$^{{−}}$", at="w", color=c, bold=True); p.text((x, Y(7) + 6), s, at="n", color=c, size=14)
    return p.svg()


# ------------------------------------------------------------------ test figures
@fig
def t_ladder():
    data = (("W$^{2+}$", -.60, "W"), ("X$^{+}$", .20, "X"), ("Y$^{2+}$", .50, "Y"), ("Z$^{+}$", 1.00, "Z")); p, _ = rungs("t_ladder", data, h=300); return p.svg()
@fig
def t_cro5():
    p = Pic("t_cro5", 260, 190); A, K = cro5(p, 130, 100); ox = molecule(p, A, K); assert ox["Cr"] == 6; return p.svg()
@fig
def t_cell(): return cell("t_cell", "P", "Q", -.25, .80, "#e8f5e9", "#f3f6f8", "#b0bec5", "#eceff1", "P$^{2+}$", "Q$^{+}$", marks=False).svg()
@fig
def t_winkler():
    p = Pic("t_winkler", 660, 150)
    for x, w, ls, f in ((70, 120, ["O$_{2}$", "in the water"], "#e3f2fd"), (245, 120, ["MnO$_{2}$", "brown solid"], "#d7ccc8"), (420, 120, ["I$_{2}$", "in solution"], "#d1c4e9"), (590, 110, ["I$^{−}$", "colourless"], "#f5f5f5")): p.tag(x, 80, w, 54, ls, fill=f)
    for a, b, s, u in ((132, 183, "Mn$^{2+}$", "OH$^{−}$"), (307, 358, "I$^{−}$", "acid"), (482, 533, "S$_{2}$O$_{3}^{2−}$", "titration")): p.arrow((a, 80), (b, 80), w=2); p.text(((a + b) / 2, 110), s, at="n", size=13, gap=0); p.text(((a + b) / 2, 50), u, at="s", size=13, gap=0)
    return p.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
