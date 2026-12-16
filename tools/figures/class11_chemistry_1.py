"""Figures for class 11 chemistry Ch 1, Some Basic Concepts of Chemistry. Every particle picture is counted: atoms before and
after a reaction are asserted equal, product amounts in graphs and bars are worked out from the balanced equation, and the
three temperature scales are drawn from their conversion formulas.

Pic (a pixel canvas on top of plot.Plot, with circles, boxes, atoms and beakers) is also used by the Ch 2 and Ch 5 scripts."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *

OUT = out_dir("assets/img/class11/chemistry/1")
ATOM = {"H": (9, "#eceff1"), "O": (13, "#e57373"), "C": (14, "#78909c"), "N": (13, "#64b5f6"), "Cl": (16, "#81c784"), "Na": (11, "#ce93d8"),
        "A": (11, "#ffb74d"), "B": (11, "#4fc3f7"), "He": (9, "#fff176"), "S": (14, "#ffd54f")}


def ce(f):
    """'H2SO4' -> label text with subscripts."""
    return re.sub(r"(?<=[A-Za-z)])(\d+)", r"$_{\1}$", f)


class Pic(Plot):
    """Plain drawing board: coordinates are pixels, y up."""
    def __init__(self, name, w, h, size=15): super().__init__(name, (0, w), (0, h), unit=1, size=size)
    def raw(self, s): self.items.append(s)
    def circle(self, c, r, fill="none", color=INK, w=1.4, dash=None):
        x, y = self.T(c); self._grow(x - r, y - r, x + r, y + r); da = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{w}"{da}/>')
    def rect(self, x, y, w, h, fill="none", color=INK, lw=1.8, rx=0, dash=None):
        a, b = self.T((x, y + h)); self._grow(a, b, a + w, b + h); da = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<rect x="{a}" y="{b}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{fill}" stroke="{color}" stroke-width="{lw}"{da}/>')
    def poly(self, pts, fill="none", color=INK, lw=1.8, close=True):
        q = [self.T(p) for p in pts]
        for a, b in q: self._grow(a, b, a, b)
        self.raw(f'<{"polygon" if close else "polyline"} points="' + " ".join(f"{a},{b}" for a, b in q) + f'" fill="{fill}" stroke="{color}" stroke-width="{lw}" stroke-linejoin="round"/>')
    def atom(self, el, c, letter=False, k=1.0):
        r, col = ATOM[el]; self.circle(c, round(r * k, 1), fill=col, w=1.2)
        if letter:
            x, y = self.T(c); self.raw(f'<text x="{x}" y="{y + 4.2}" font-size="12" text-anchor="middle" fill="{INK}">{el}</text>')
    def mol(self, kind, c, letter=False, k=1.0, turn=0):
        """Draws one molecule; returns its atoms as a list."""
        x, y = c; R = lambda el: ATOM[el][0] * k
        def put(el, d, a): a = math.radians(a + turn); self.atom(el, (x + d * math.cos(a), y + d * math.sin(a)), letter, k)
        if len(re.findall("[A-Z][a-z]?", kind)) == 1 and not kind[-1].isdigit(): self.atom(kind, c, letter, k); return [kind]
        m = re.fullmatch(r"([A-Z][a-z]?)2", kind)
        if m:
            e = m.group(1); put(e, R(e) * .85, 0); put(e, R(e) * .85, 180); return [e, e]
        if kind == "H2O": put("H", 17 * k, -38); put("H", 17 * k, 218); put("O", 0, 0); return ["H", "H", "O"]
        if kind == "CO2": put("O", 22 * k, 0); put("O", 22 * k, 180); put("C", 0, 0); return ["C", "O", "O"]
        if kind == "CO": put("O", 11 * k, 0); put("C", 11 * k, 180); return ["C", "O"]
        if kind == "NH3": [put("H", 17 * k, a) for a in (-90, 30, 150)]; put("N", 0, 0); return ["N", "H", "H", "H"]
        if kind == "AB2": put("B", 17 * k, 0); put("B", 17 * k, 180); put("A", 0, 0); return ["A", "B", "B"]
        raise ValueError(kind)
    def tag(self, x, y, w, h, lines, fill="#e3f2fd", size=15, color=INK, bold=True):
        """Rounded box centred at (x, y) with centred lines of text."""
        self.rect(x - w / 2, y - h / 2, w, h, fill=fill, color=color, rx=8); n = len(lines); gap = size * 1.35
        for i, s in enumerate(lines):
            assert _w(s, size) < w - 4, f"{self.name}: {s!r} is wider than its box"
            self.text((x, y + (n - 1) * gap / 2 - i * gap), s, bold=bold and i == 0, size=size)


def _w(s, size):
    from plot import _label_width
    return _label_width(s, size)


FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn


@fig
def states():
    p = Pic("states", 620, 190); import random; rng = random.Random(4)
    for k, (cap, sub) in enumerate((("Solid", "packed, in order"), ("Liquid", "touching, no order"), ("Gas", "far apart, fast"))):
        x = 15 + 205 * k; p.rect(x, 50, 180, 130, fill="#fafafa"); r = 10
        if k == 0: pts = [(x + 11 + 20 * i, 61 + 20 * j) for i in range(8) for j in range(4)]
        elif k == 1:
            pts = []
            for row in range(4):
                y = 61 + 17.4 * row; n = 8 if row % 2 == 0 else 7; gap = 22.2 if n == 8 else 24.5
                pts += [(x + 12 + gap * i + (9 if n == 7 else 0) + rng.uniform(-.8, .8), y + rng.uniform(0, 1.2)) for i in range(n) if (row, i) not in ((3, 2), (2, 5), (3, 6))]
        else:
            pts = []
            while len(pts) < 8:
                c = (rng.uniform(x + 25, x + 150), rng.uniform(75, 158))
                if all(dist(c, q) > 38 for q in pts): pts.append(c)
        for q in pts: p.circle(q, r, fill="#90caf9", w=1)
        if k == 2:
            for q in pts:
                a = rng.uniform(0, 6.28); s = (q[0] + 11 * math.cos(a), q[1] + 11 * math.sin(a)); p.arrow(s, (q[0] + 25 * math.cos(a), q[1] + 25 * math.sin(a)), color=ASK, w=1.4)
        p.text((x + 90, 30), cap, bold=True); p.text((x + 90, 10), sub, size=14)
    return p.svg()


@fig
def matter_tree():
    p = Pic("matter_tree", 660, 270)
    p.tag(330, 250, 110, 34, ["Matter"], fill="#fff9c4")
    p.tag(170, 170, 250, 50, ["Mixture", "any ratio; separated physically"], size=14); p.tag(490, 170, 250, 50, ["Pure substance", "one kind of particle throughout"], fill="#e8f5e9", size=14)
    kids = [(85, "Homogeneous", "same all through", "air, sugar in water", 170), (252, "Heterogeneous", "parts differ", "salt mixed with sand", 170), (410, "Element", "one kind of atom", "Na, Cu, " + ce("H2"), 490), (577, "Compound", "fixed atom ratio", ce("H2O") + ", " + ce("CO2"), 490)]
    for x in (170, 490): p.seg((330, 233), (x, 195), w=1.6)
    for i, (x, a, b, c, par) in enumerate(kids):
        p.seg((par, 145), (x, 108), w=1.6); p.tag(x, 72, 148, 72, [a, b, c], fill="#e3f2fd" if i < 2 else "#e8f5e9", size=14)
    return p.svg()


@fig
def particles():
    p = Pic("particles", 640, 100)
    for k, (m, cap) in enumerate((("Na", "sodium atom"), ("H2", "hydrogen molecule"), ("O2", "oxygen molecule"), ("H2O", "water molecule"), ("CO2", "carbon dioxide"))):
        x = 60 + 130 * k; p.mol(m, (x, 62), letter=True, k=1.25); p.text((x, 18), cap, size=14)
    return p.svg()


@fig
def volume_units():
    """1 m3, 1 dm3 and 1 cm3 as cubes; each side is 10 times the next (drawn as separate zooms)."""
    p = Pic("volume_units", 640, 200)
    def cube(x, y, s, fill):
        d = s * .38
        p.poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill); p.poly([(x, y + s), (x + d, y + s + d), (x + s + d, y + s + d), (x + s, y + s)], fill=fill); p.poly([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], fill=fill)
    for k, (cap, side, sub) in enumerate((("1 m$^3$ = 1000 L", "1 m", "1000 dm$^3$"), ("1 dm$^3$ = 1 L", "10 cm", "1000 cm$^3$"), ("1 cm$^3$ = 1 mL", "1 cm", "1000 mm$^3$"))):
        x = 30 + 215 * k; cube(x, 62, 90, ("#bbdefb", "#c8e6c9", "#ffe0b2")[k])
        s = 9; p.poly([(x, 62), (x + s, 62), (x + s, 62 + s), (x, 62 + s)], fill=("#c8e6c9", "#ffe0b2", "#ffffff")[k], lw=1.2)
        p.text((x + 45, 47), "side " + side, size=14); p.text((x + 60, 24), cap, bold=True); p.text((x + 60, 4), "holds " + sub, size=14)
        if k < 2: p.seg((x + s, 62 + s), (x + 215, 152), color=HELP, w=1, dash="4 4"); p.seg((x + s, 62), (x + 215, 62), color=HELP, w=1, dash="4 4")
    return p.svg()


@fig
def thermometers():
    p = Pic("thermometers", 560, 290); C2F = lambda c: 9 * c / 5 + 32; C2K = lambda c: c + 273.15
    assert abs(C2F(-40) + 40) < 1e-9 and C2F(37) == 98.6
    Y = lambda c: 70 + 1.25 * (c + 45); marks = [(100, "water boils"), (37, "body"), (0, "ice melts"), (-40, "°C and °F agree")]
    for k, (nm, f, unit) in enumerate((("Celsius", lambda c: c, "°C"), ("Fahrenheit", C2F, "°F"), ("Kelvin", C2K, "K"))):
        x = 150 + 150 * k; p.rect(x - 7, 60, 14, 200, fill="#ffffff", rx=7); p.rect(x - 4, 60, 8, Y(37) - 60, fill="#ef5350", color="none", lw=0); p.circle((x, 52), 13, fill="#ef5350")
        p.text((x, 22), nm, bold=True)
        for c, _ in marks:
            v = f(c); p.seg((x + 7, Y(c)), (x + 16, Y(c)), w=1.5); p.text((x + 14, Y(c)), (f"{v:.2f}" if unit == "K" else f"{v:g}".replace("-", "−")) + " " + unit, at="e", size=14)
    for c, nm in marks: p.text((118, Y(c)), nm, at="w", size=14, color="#455a64")
    return p.svg()


@fig
def targets():
    p = Pic("targets", 620, 195); sets = (("Precise and accurate", [(3, 4), (-5, 2), (2, -5), (-2, -2)]), ("Precise, not accurate", [(34, 25), (40, 30), (32, 34), (40, 22)]), ("Neither", [(-38, 20), (30, 38), (12, -42), (-20, -22)]))
    for k, (cap, sh) in enumerate(sets):
        cx = 100 + 210 * k
        for r, f in ((62, "#e3f2fd"), (42, "#ffffff"), (22, "#e3f2fd"), (5, "#ef9a9a")): p.circle((cx, 115), r, fill=f, color="#78909c")
        for a, b in sh: p.seg((cx + a - 4, 115 + b - 4), (cx + a + 4, 115 + b + 4), color=ASK, w=2.4); p.seg((cx + a - 4, 115 + b + 4), (cx + a + 4, 115 + b - 4), color=ASK, w=2.4)
        mean = math.hypot(sum(a for a, _ in sh) / 4, sum(b for _, b in sh) / 4); spread = max(dist(u, v) for u in sh for v in sh)
        assert (mean < 5, spread < 20) == ((True, True), (False, True), (False, False))[k] or k == 2 and spread > 60
        p.text((cx, 28), cap, bold=True, size=14)
    return p.svg()


@fig
def multiple():
    p = Pic("multiple", 540, 190); rows = ((("CO", 3), 130), (("CO2", 3), 55)); oxy = []
    for (m, n), y in rows:
        got = []
        for i in range(n): got += p.mol(m, (158 + 88 * i, y), letter=True, k=1.15)
        oxy.append(got.count("O")); assert got.count("C") == 3
        p.text((60, y + 10), ce(m), bold=True, size=17); p.text((60, y - 12), "carbon monoxide" if m == "CO" else "carbon dioxide", size=13)
        p.text((470, y + 10), "36 g of C", size=14); p.text((470, y - 10), f"{got.count('O') * 16} g of O", size=14, color=ASK, bold=True)
    assert oxy == [3, 6]; p.text((260, 8), "for the same carbon, oxygen is in the ratio 48 : 96 = 1 : 2", size=14)
    p.seg((20, 92), (500, 92), color="#cfd8dc", w=1.2)
    return p.svg()


@fig
def gas_volumes():
    p = Pic("gas_volumes", 690, 170); tot = {}
    boxes = [("H2", 20, 1), ("H2", 145, 1), ("O2", 300, 1), ("H2O", 455, -1), ("H2O", 580, -1)]
    for m, x, side in boxes:
        p.rect(x, 45, 112, 112, fill="#fafafa"); n = 0
        for i in range(3):
            for j in range(2):
                for a in p.mol(m, (x + 21 + 32 * i + (3 if j else -1), 76 + 48 * j + (6 if i == 1 else -2)), k=.72, turn=(35 * i + 60 * j) % 180): tot[a] = tot.get(a, 0) + side
                n += 1
        assert n == 6
    assert all(v == 0 for v in tot.values()), tot                              # atoms conserved
    p.text((278.5, 100), "+", size=22); p.arrow((418, 100), (450, 100), w=2.4)
    p.text((138, 25), "2 volumes of hydrogen", size=14); p.text((356, 25), "1 volume of oxygen", size=14); p.text((573, 25), "2 volumes of water vapour", size=14)
    p.text((345, 4), "every box: same size, same temperature and pressure, same number of molecules (6 drawn)", size=13, color="#455a64")
    return p.svg()


@fig
def nacl():
    p = Pic("nacl", 400, 270)
    for i in range(6):
        for j in range(5):
            c = (30 + 48 * i, 35 + 48 * j); na = (i + j) % 2 == 0
            p.circle(c, 17 if na else 30, fill="#ce93d8" if na else "#a5d6a7", w=1.1); x, y = p.T(c)
            p.raw(f'<text x="{x - 2}" y="{y + 5}" font-size="14" text-anchor="middle" fill="{INK}">{"Na" if na else "Cl"}<tspan font-size="10" dy="-6">{"+" if na else "−"}</tspan></text>')
    p.text((318, 170), "no separate NaCl", at="e", size=14); p.text((318, 150), "molecule anywhere:", at="e", size=14); p.text((318, 130), "1 : 1 is only a ratio", at="e", size=14)
    return p.svg()


@fig
def mole_map():
    p = Pic("mole_map", 680, 300)
    p.tag(340, 150, 130, 64, ["MOLES", "$n$"], fill="#fff9c4", size=18)
    sides = ((105, 250, ["Mass", "in grams"], "× molar mass", "÷ molar mass"), (575, 250, ["Particles", "atoms, molecules, ions"], "× $N_A$", "÷ $N_A$"),
             (105, 50, ["Volume of a gas", "in litres"], "× molar volume", "÷ molar volume"), (575, 50, ["Volume of solution", "in litres"], "÷ molarity", "× molarity"))
    for x, y, t, out, back in sides:
        p.tag(x, y, 190, 54, t); sx = 1 if x > 340 else -1; sy = 1 if y > 150 else -1
        a = (340 + sx * 67, 150 + sy * 26); b = (x - sx * 60, y - sy * 29)
        n = (-(b[1] - a[1]), b[0] - a[0]); L = math.hypot(*n); n = (n[0] / L * 5, n[1] / L * 5)
        p.arrow((a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), color=GIVEN); p.arrow((b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1]), color=ASK)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        p.text((m[0] + sx * 70, m[1] - sy * 14), back, color=ASK, size=14); p.text((m[0] - sx * 62, m[1] + sy * 16), out, color=GIVEN, size=14)
    p.text((340, 290), "blue: from moles outwards", color=GIVEN, size=13); p.text((340, 8), "red: back to moles", color=ASK, size=13)
    return p.svg()


@fig
def limiting():
    p = Pic("limiting", 660, 215); cnt = []
    sets = ((20, [("N2", 3), ("H2", 6)]), (370, [("N2", 1), ("NH3", 4)]))
    assert 6 // 3 == 2 and 3 - 2 == 1 and 2 * 2 == 4                            # N2 + 3H2 -> 2NH3: H2 allows 2 times
    for x, ms in sets:
        p.rect(x, 45, 270, 150, fill="#fafafa"); spots = [(x + 35 + 66 * (i % 4) + (12 if i // 4 % 2 else 0), 170 - 48 * (i // 4)) for i in range(12)]; k = 0; c = {}
        order = [m for m, n in ms for _ in range(n)]; order = order[::2] + order[1::2]
        for m in order:
            for a in p.mol(m, spots[k], k=.95, turn=(50 * k) % 180): c[a] = c.get(a, 0) + 1
            k += 1
        cnt.append(c)
    assert cnt[0] == cnt[1] == {"N": 6, "H": 12}, cnt
    p.arrow((302, 120), (358, 120), w=3)
    p.text((155, 24), "before: 3 " + ce("N2") + " and 6 " + ce("H2"), bold=True); p.text((505, 24), "after: 4 " + ce("NH3") + " and 1 " + ce("N2") + " left over", bold=True)
    return p.svg()


def beaker(p, x, y, w, h, level, fill="#bbdefb"):
    p.rect(x, y, w, level, fill=fill, color="none", lw=0); p.poly([(x - 6, y + h + 5), (x, y + h), (x, y), (x + w, y), (x + w, y + h), (x + w + 6, y + h + 5)], close=False, lw=2.4)


@fig
def dilution():
    p = Pic("dilution", 560, 215); assert abs(1.0 * 200 - 0.2 * 1000) < 1e-9    # M1 V1 = M2 V2
    V1, V2 = 24, 120                                                            # heights in the ratio 200 : 1000
    beaker(p, 40, 45, 150, 150, V1, "#64b5f6"); beaker(p, 360, 45, 150, 150, V2, "#e3f2fd")
    for i in range(10): p.circle((54 + 13.5 * i, 51 + 12 * (i % 2)), 4.5, fill=ASK, w=1)
    for i in range(10): p.circle((384 + 25 * (i % 5) + 6 * (i // 5), 75 + 55 * (i // 5) + 9 * (i % 2)), 4.5, fill=ASK, w=1)
    p.arrow((215, 110), (335, 110), w=2.6); p.text((275, 128), "add water", size=14)
    p.text((115, 25), "200 mL of 1.0 M", bold=True); p.text((435, 25), "1000 mL of 0.20 M", bold=True); p.text((275, 5), "0.20 mol of solute (the dots) in both", size=14, color=ASK)
    return p.svg()


@fig
def molar_molal():
    p = Pic("molar_molal", 600, 250)
    # volumetric flask
    p.poly([(138, 215), (138, 135), (90, 60), (90, 50), (210, 50), (210, 60), (162, 135), (162, 215)], fill="#ffffff")
    p.poly([(138, 170), (138, 135), (90, 60), (90, 50), (210, 50), (210, 60), (162, 135), (162, 170)], fill="#bbdefb", lw=1.4)
    p.seg((132, 170), (168, 170), color=ASK, w=2.4); p.text((172, 170), "mark: 1 L of solution", at="e", size=14, color=ASK)
    p.text((150, 28), "1 molar (1 M)", bold=True); p.text((150, 7), "1 mol solute, water added up to 1 L", size=14)
    beaker(p, 400, 50, 120, 140, 95, "#c8e6c9"); p.text((460, 98), "1 kg of", size=14); p.text((460, 80), "water", size=14); p.arrow((460, 225), (460, 155), w=2.2, color=ASK); p.text((468, 212), "1 mol solute added", at="e", size=14, color=ASK)
    p.text((460, 28), "1 molal (1 m)", bold=True); p.text((460, 7), "1 mol solute plus 1 kg of water", size=14)
    return p.svg()


@fig
def limiting_graph():
    """Mass of AgCl when 0.10 M AgNO3 is run into 50 mL of 0.10 M NaCl."""
    f = lambda v: min(v, 50) * 0.10 / 1000 * 143.5
    p = Plot("limiting_graph", (-8, 112), (-.12, .95), unit=3.8, yunit=240)
    p.axes(x="", y="", origin=None, ticks=[25, 50, 75, 100], yticks={.25: "0.25", .5: "0.50", .75: "0.75"})
    top = f(50); assert abs(top - .7175) < 1e-9 and f(100) == top
    p.seg((0, 0), (50, top), color=GIVEN, w=3); p.seg((50, top), (106, top), color=GIVEN, w=3); p.seg((50, 0), (50, top), color=HELP, dash=DASH, w=1.5)
    p.dot((50, top)); p.text((50, top), "just enough", at="n"); p.text((22, .12), ce("AgNO3") + " limits", at="e", size=14); p.text((80, .62), "NaCl limits", size=14)
    p.text((55, -.14), "volume of " + ce("AgNO3") + " added (mL)", at="s", size=14); p.text((0, .98), "mass of AgCl (g)", at="n", size=14)
    return p.svg()


@fig
def eudiometer():
    """10 mL CH4 + 30 mL O2: volumes after sparking, cooling, KOH."""
    a, o = 10, 30; co2, left = a, o - 2 * a; stages = (("before", [("CH4", a), ("O2", o)]), ("after the spark, hot", [("CO2", co2), ("H2O", 2 * a), ("O2", left)]), ("cooled", [("CO2", co2), ("O2", left)]), ("after KOH", [("O2", left)]))
    assert [sum(v for _, v in s) for _, s in stages] == [40, 40, 20, 10]
    p = Pic("eudiometer", 640, 250); col = {"CH4": "#ffcc80", "O2": "#ef9a9a", "CO2": "#b0bec5", "H2O": "#90caf9"}
    for k, (cap, s) in enumerate(stages):
        x = 40 + 155 * k; y = 45
        for m, v in s: p.rect(x, y, 90, v * 4.4, fill=col[m]); p.text((x + 45, y + v * 2.2), f"{v} mL " + ce(m), size=14); y += v * 4.4
        p.text((x + 45, 26), cap, size=14, bold=True); p.text((x + 45, 5), f"total {sum(v for _, v in s)} mL", size=14)
        if k < 3: p.arrow((x + 102, 120), (x + 144, 120), w=2)
    return p.svg()


@fig
def oleum():
    """100 g of 109% oleum: 40 g SO3 + 60 g H2SO4, with 9 g of water gives 109 g H2SO4."""
    so3 = 9 / 18 * 80; assert so3 == 40
    p = Pic("oleum", 560, 225); k = 1.55
    for x, parts in ((60, (("60 g " + ce("H2SO4"), 60, "#ffe082"), ("40 g " + ce("SO3"), 40, "#ffab91"), ("9 g " + ce("H2O"), 9, "#90caf9"))), (340, (("60 g " + ce("H2SO4"), 60, "#ffe082"), ("49 g new " + ce("H2SO4"), 49, "#ffcc80")))):
        assert sum(v for _, v, _ in parts) == 109; y = 40
        for s, v, f in parts: p.rect(x, y, 160, v * k, fill=f); p.text((x + 80, y + v * k / 2) if v > 10 else (x, y + v * k / 2), s, at="c" if v > 10 else "w", size=14); y += v * k
    p.arrow((235, 120), (325, 120), w=2.6); p.text((280, 138), "react", size=14)
    p.text((140, 20), "100 g oleum + 9 g water", bold=True); p.text((420, 20), "109 g pure " + ce("H2SO4"), bold=True); p.text((280, 0), "so it is labelled 109%", size=14, color=ASK)
    return p.svg()


@fig
def back_titration():
    """1.00 g impure CaCO3 in 25.0 mL of 1.00 M HCl; excess acid needs 10.0 mL of 1.00 M NaOH."""
    total, back = 25.0, 10.0; used = total - back; assert abs(used / 2 * 100 / 1000 - .75) < 1e-9
    p = Pic("back_titration", 560, 120); k = 20
    p.rect(30, 60, total * k, 34, fill="#ffffff"); p.rect(30, 60, used * k, 34, fill="#c8e6c9"); p.rect(30 + used * k, 60, back * k, 34, fill="#ffe0b2")
    p.text((30 + used * k / 2, 77), "15.0 mmol used by the " + ce("CaCO3"), size=14); p.text((30 + (used + back / 2) * k, 77), "10.0 mmol left over", size=14)
    p.dim((30, 108), (530, 108), "25.0 mmol of HCl added at the start"); p.arrow((430, 25), (430, 57), color=ASK, w=2); p.text((420, 25), "measured with NaOH", at="w", color=ASK, size=14)
    return p.svg()


# ---- figures used in the tests
@fig
def t_mixture():
    """4 A and 6 B2 before A + B2 -> AB2; A limits."""
    p = Pic("t_mixture", 300, 190); p.rect(10, 35, 280, 145, fill="#fafafa"); n = {"A": 0, "B": 0}; order = ["A", "B2", "B2", "A", "B2", "A", "B2", "B2", "A", "B2"]
    for i, m in enumerate(order):
        for a in p.mol(m, (42 + 70 * (i % 4) + (20 if i // 4 == 1 else 0) + (60 if i // 4 == 2 else 0) - (12 if i // 4 == 1 else 0), 155 - 46 * (i // 4)), k=1, turn=40 * i % 180): n[a] += 1
    assert n == {"A": 4, "B": 12}
    p.atom("A", (70, 16)); p.text((82, 16), "A atom", at="e", size=14); p.mol("B2", (178, 16)); p.text((200, 16), "B$_2$ molecule", at="e", size=14)
    return p.svg()


@fig
def t_graph():
    """Mass of BaSO4 against volume of 0.50 M H2SO4 added to 40 mL of BaCl2."""
    f = lambda v: min(v, 20) * .5 / 1000 * 233; top = f(20); assert abs(top - 2.33) < 1e-9
    p = Plot("t_graph", (-4, 44), (-.3, 3), unit=8.5, yunit=70)
    p.axes(x="", y="", origin=None, ticks=[10, 20, 30, 40], yticks={1: "1.00", 2: "2.00"})
    p.seg((0, 0), (20, top), color=GIVEN, w=3); p.seg((20, top), (42, top), color=GIVEN, w=3); p.seg((20, 0), (20, top), color=HELP, dash=DASH, w=1.4); p.seg((0, top), (20, top), color=HELP, dash=DASH, w=1.4); p.text((0, top), "2.33", at="w", size=13)
    p.text((21, -.42), "volume of 0.50 M " + ce("H2SO4") + " added (mL)", at="s", size=14); p.text((0, 3.05), "mass of " + ce("BaSO4") + " (g)", at="n", size=14)
    return p.svg()


@fig
def t_two_stage():
    """CO2 passed into limewater: CaCO3 rises to 0.020 mol at 0.020 mol CO2, then dissolves by 0.040."""
    f = lambda n: n if n <= .02 else .04 - n; assert abs(f(.04)) < 1e-12 and f(.02) == .02
    p = Plot("t_two_stage", (-4, 46), (-3, 25), unit=8.5, yunit=8.5)
    p.axes(x="", y="", origin=None, ticks={20: "20", 40: "40"}, yticks={8: "8", 20: "20"})
    p.seg((0, 0), (20, 20), color=GIVEN, w=3); p.seg((20, 20), (40, 0), color=GIVEN, w=3); p.seg((0, 8), (32, 8), color=HELP, dash=DASH, w=1.4)
    for q, s in (((8, 8), "P"), ((20, 20), "Q"), ((32, 8), "R")): assert abs(f(q[0] / 1000) * 1000 - q[1]) < 1e-9; p.dot(q); p.text(q, s, at="nw" if s == "P" else "ne", bold=True)
    p.text((22, -4), ce("CO2") + " passed in (mmol)", at="s", size=14); p.text((0, 25.5), ce("CaCO3") + " present (mmol)", at="n", size=14)
    return p.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
    print(len(FIGS), "figures ->", OUT)
