"""Figures for class 10 science Ch 3, Metals and non-metals. Drawn from our own coordinates.
The reactivity ladder is built from one ordered list (SERIES); the water and extraction groupings drawn beside it are
asserted to be unbroken runs of that list in the same order. Ion pictures come from electron counts and are asserted
against the protons for the charge written. Every equation drawn is checked with chem.balanced(). The rusting tubes
draw a rusty nail exactly where both air and water are present (asserted)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from chem import balanced
from class9_science_2 import arrow, blob, box, GREY, BLUE, RED, GREEN, ORANGE
from class9_science_9 import shells
from class10_science_1 import tube, GLASS

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SERIES = ["K", "Na", "Ca", "Mg", "Al", "Zn", "Fe", "Pb", "H", "Cu", "Hg", "Ag", "Au"]
NAMES = {"K": "potassium", "Na": "sodium", "Ca": "calcium", "Mg": "magnesium", "Al": "aluminium", "Zn": "zinc", "Fe": "iron",
         "Pb": "lead", "H": "[hydrogen]", "Cu": "copper", "Hg": "mercury", "Ag": "silver", "Au": "gold"}
WATER = [("cold water", ["K", "Na", "Ca"]), ("hot water", ["Mg"]), ("steam", ["Al", "Zn", "Fe"]), ("no reaction", ["Pb", "Cu", "Hg", "Ag", "Au"])]
EXTRACT = [("electrolysis of the molten compound", ["K", "Na", "Ca", "Mg", "Al"]), ("reduce the oxide with carbon", ["Zn", "Fe", "Pb"]),
           ("heat the sulphide ore in air", ["Cu", "Hg"]), ("found free (native)", ["Ag", "Au"])]


def runs_in_order(groups):
    metals = [m for m in SERIES if m != "H"]
    flat = [m for _, g in groups for m in g]
    idx = [metals.index(m) for m in flat]
    assert idx == sorted(idx), groups
    for _, g in groups:
        ii = [metals.index(m) for m in g]
        assert ii == list(range(ii[0], ii[0] + len(ii))), g


@fig
def reactivity():
    f = Fig("reactivity")
    rh = 26
    y = {m: -k * rh for k, m in enumerate(SERIES)}
    for m in SERIES:
        col = "#fff3e0" if m != "H" else "#eceff1"
        f.poly([P(0, y[m] - 11), P(150, y[m] - 11), P(150, y[m] + 11), P(0, y[m] + 11)], fill=col, color=GREY)
        f.label(P(10, y[m] - 5), m, anchor="start", size=12, bold=True)
        f.label(P(46, y[m] - 5), NAMES[m], anchor="start", size=11)
    arrow(f, P(-20, y["Au"]), P(-20, y["K"]), color=RED, w=2)
    f.label(P(-28, y["Fe"]), "more reactive", anchor="end", size=11, color=RED, bold=True)
    runs_in_order(WATER); runs_in_order(EXTRACT)
    for x0, groups, title, col in ((170, WATER, "reacts with", BLUE), (330, EXTRACT, "how the metal is extracted", GREEN)):
        f.label(P(x0, y["K"] + 26), title, anchor="start", size=11, bold=True, color=col)
        for name, g in groups:
            top, bot = y[g[0]] + 9, y[g[-1]] - 9
            f.seg(P(x0, top), P(x0, bot), color=col, w=2); f.seg(P(x0, top), P(x0 + 6, top), color=col, w=2); f.seg(P(x0, bot), P(x0 + 6, bot), color=col, w=2)
            f.label(P(x0 + 10, (top + bot) / 2 - 4), name, anchor="start", size=11, color=col)
    f.label(P(0, y["Au"] - 34), "Metals above hydrogen push H₂ out of dilute acids; metals below it can't.", anchor="start", size=11, color=GREY)
    return f


@fig
def ionic_bonds():
    """Na gives 1 electron to Cl; Mg gives 2 electrons, one to each of two Cl atoms."""
    f = Fig("ionic_bonds")
    rows = [(0, [("Na", 11, [2, 8, 1], [2, 8])], [("Cl", 17, [2, 8, 7], [2, 8, 8])], "NaCl"),
            (-190, [("Mg", 12, [2, 8, 2], [2, 8])], [("Cl", 17, [2, 8, 7], [2, 8, 8]), ("Cl", 17, [2, 8, 7], [2, 8, 8])], "MgCl₂")]
    for y, metals, nonmetals, name in rows:
        given = sum(sum(b) - sum(a) for _, z, b, a in metals)
        taken = sum(sum(a) - sum(b) for _, z, b, a in nonmetals)
        assert given == taken, name
        x = 0
        for sym, z, before, after in metals + nonmetals:
            assert sum(before) == z
            shells(f, P(x, y), before, label=f"{sym} ({', '.join(map(str, before))})")
            x += 130
        arrow(f, P(x - 60, y), P(x - 10, y))
        f.label(P(x - 35, y + 12), f"{given} e⁻ move", size=10, color=RED, bold=True)
        x += 60
        x_ions = x
        for sym, z, before, after in metals + nonmetals:
            ch = z - sum(after)
            txt = ("+" if ch > 0 else "−") if abs(ch) == 1 else (f"{abs(ch)}+" if ch > 0 else f"{abs(ch)}−")
            shells(f, P(x, y), after, label=f"{sym}{'⁺' if ch == 1 else '²⁺' if ch == 2 else '⁻'} ({', '.join(map(str, after))})", charge=txt)
            x += 130
        f.label(P((x_ions + x - 130) / 2, y + 72), f"ions held together by attraction: {name}", size=12, bold=True, color=BLUE)
    return f


@fig
def rusting():
    """Three tubes: A air + water (rusts), B boiled water under oil (no air), C dry air over calcium chloride (no water)."""
    f = Fig("rusting")
    tubes = [("A", True, True, "air and water"), ("B", False, True, "water, no air"), ("C", True, False, "air, no water")]
    for k, (lab, air, water, desc) in enumerate(tubes):
        x = k * 130
        rusts = air and water
        assert rusts == (lab == "A")
        if water:
            tube(f, x, 0, h=150, w=40, fill="#e3f2fd", level=0.55)
            if not air:
                f.poly([P(x - 19, 82), P(x + 19, 82), P(x + 19, 92), P(x - 19, 92)], fill="#ffe082", color="#ffe082")
                f.seg(P(x + 20, 87), P(x + 45, 100), color=GREY, w=1.2); f.label(P(x + 47, 100), "oil", anchor="start", size=10)
        else:
            tube(f, x, 0, h=150, w=40)
            for j in range(8):
                blob(f, P(x - 12 + (j % 4) * 8, 10 + (j // 4) * 7), 4, 3, "#ffffff", color=GREY)
            f.seg(P(x + 20, 14), P(x + 45, 30), color=GREY, w=1.2); f.label(P(x + 47, 30), "calcium chloride", anchor="start", size=10)
        f.poly([P(x - 15, 150), P(x + 15, 150), P(x + 13, 166), P(x - 13, 166)], fill="#8d6e63", color=INK)
        f.poly([P(x - 3, 25), P(x + 3, 25), P(x + 3, 130), P(x - 3, 130)], fill="#a1532c" if rusts else "#9e9e9e", color=INK)
        f.seg(P(x - 7, 130), P(x + 7, 130), w=3)
        f.label(P(x, -22), lab, size=14, bold=True)
        f.label(P(x, -38), desc, size=11)
        f.label(P(x, -54), "nail rusts" if rusts else "no rust", size=11, bold=True, color=RED if rusts else GREEN)
    return f


@fig
def refining():
    """Electrolytic refining of copper: impure anode, pure cathode, acidified copper sulphate, anode mud."""
    f = Fig("refining")
    f.poly([P(-118, 2), P(118, 2), P(118, 110), P(-118, 110)], fill="#90caf9", color="#90caf9")
    f.seg(P(-120, 140), P(-120, 0), color=GLASS, w=2.6); f.seg(P(-120, 0), P(120, 0), color=GLASS, w=2.6); f.seg(P(120, 0), P(120, 140), color=GLASS, w=2.6)
    f.poly([P(-75, 30), P(-45, 30), P(-45, 160), P(-75, 160)], fill="#a1887f", color=INK)      # impure anode
    f.poly([P(55, 30), P(65, 30), P(65, 160), P(55, 160)], fill="#e08a3c", color=INK)          # thin pure cathode
    for k in range(7):
        blob(f, P(-80 + k * 6, 8), 4, 3, "#5d4037", color="#5d4037")
    f.seg(P(-60, 160), P(-60, 190)); f.seg(P(-60, 190), P(-20, 190)); f.seg(P(60, 160), P(60, 190)); f.seg(P(60, 190), P(20, 190))
    f.seg(P(-20, 180), P(-20, 200), w=3); f.seg(P(-8, 184), P(-8, 196), w=3); f.seg(P(8, 180), P(8, 200), w=3); f.seg(P(20, 184), P(20, 196), w=3)
    f.label(P(-28, 206), "+", size=13, bold=True); f.label(P(28, 206), "−", size=13, bold=True)
    arrow(f, P(-40, 70), P(50, 70), color=ORANGE, w=2)
    f.label(P(5, 78), "Cu²⁺", size=11, bold=True, color=ORANGE)
    f.label(P(-60, -18), "anode: impure copper (+)", size=11)
    f.label(P(60, -36), "cathode: thin strip of pure copper (−)", size=11)
    f.seg(P(-75, 8), P(-150, -10), color=GREY, w=1.2); f.label(P(-152, -14), "anode mud", anchor="end", size=11)
    f.label(P(160, 60), "acidified copper", anchor="start", size=11); f.label(P(160, 46), "sulphate solution", anchor="start", size=11)
    return f


@fig
def extraction():
    """Steps from ore to pure metal, by reactivity."""
    f = Fig("extraction")
    box(f, P(0, 0), "ore", w=120, h=30, fill="#eceff1", size=12)
    box(f, P(0, -60), "concentration (remove gangue)", w=260, h=30, fill="#eceff1", size=12)
    arrow(f, P(0, -15), P(0, -45))
    cols = [(-300, "high reactivity", ["electrolysis of", "the molten ore"], "#ffebee"),
            (0, "medium reactivity", ["carbonate: calcination", "sulphide: roasting", "→ oxide → reduce", "with carbon"], "#fff8e1"),
            (300, "low reactivity", ["sulphide ore:", "roasting alone", "gives the metal"], "#e8f5e9")]
    for x, title, lines, fill in cols:
        arrow(f, P(x * 0.4, -75), P(x, -110))
        box(f, P(x, -125), title, w=200, h=30, fill=fill, size=12)
        for k, t in enumerate(lines):
            f.label(P(x, -160 - 16 * k), t, size=11)
        arrow(f, P(x, -165 - 16 * len(lines)), P(x, -195 - 16 * 3))
    box(f, P(0, -275), "metal  →  refining (electrolytic)  →  pure metal", w=820, h=30, fill="#e3f2fd", size=12)
    return f


@fig
def sulphur_gas():
    """Burning sulphur on a spatula; the gas is caught in an upside-down test tube."""
    assert balanced("S + O2 -> SO2") and balanced("SO2 + H2O -> H2SO3")
    f = Fig("sulphur_gas")
    f.seg(P(-120, 0), P(0, 0), color="#616161", w=4)
    blob(f, P(6, 2), 14, 5, "#fdd835", color=INK)
    blob(f, P(6, -26), 12, 14, "#64b5f6", color="#1e88e5")
    f.poly([P(-6, -50), P(18, -50), P(14, -40), P(-2, -40)], fill="#455a64", color=INK)
    # inverted test tube above
    f.seg(P(-14, 20), P(-14, 120), color=GLASS); f.seg(P(14, 20), P(14, 120), color=GLASS); f.carc(P(0, 120), 14, 0, 180, color=GLASS, w=2.2)
    for k in range(4):
        f.circle(P(-4 + 8 * (k % 2), 40 + k * 18), 3, color=GREY, w=1)
    f.label(P(40, 90), "gas collects", anchor="start", size=11)
    f.label(P(-60, 12), "spatula", size=11)
    f.label(P(40, -30), "burner", anchor="start", size=11)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
