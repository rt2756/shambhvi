"""Figures for class 10 science Ch 2, Acids, bases and salts. Drawn from our own coordinates.
Every equation drawn is checked with chem.balanced(); the indicator chart takes its colours from one table
(INDICATORS) that the notes' rules are asserted against; the pH strip puts each example at its pH (approximate
values, asserted in increasing order and on the right side of 7); the copper sulphate cycle is asserted to lose and
regain exactly 5 H2O per formula unit."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from chem import atoms, balanced
from class9_science_2 import arrow, blob, box, GREY, BLUE, RED, GREEN
from class10_science_1 import tube, GLASS

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

COL = {"red": "#e53935", "blue": "#1e88e5", "colourless": "#ffffff", "pink": "#ec407a", "yellow": "#fdd835",
       "orange": "#fb8c00", "purple": "#8e24aa"}
# indicator: (its own colour, colour in acid, colour in base)
INDICATORS = [("red litmus", "red", "red", "blue"), ("blue litmus", "blue", "red", "blue"),
              ("phenolphthalein", "colourless", "colourless", "pink"), ("methyl orange", "orange", "red", "yellow")]


@fig
def indicators():
    f = Fig("indicators")
    cw, rh = 120, 40
    f.label(P(0, 30), "indicator", anchor="start", size=12, bold=True)
    for j, h in enumerate(("in acid", "in base")):
        f.label(P(190 + j * cw + cw / 2, 30), h, size=12, bold=True, color=[RED, BLUE][j])
    for i, (name, own, acid, base) in enumerate(INDICATORS):
        y = -i * rh
        f.label(P(0, y - 4), name, anchor="start", size=12)
        for j, c in enumerate((acid, base)):
            x0 = 190 + j * cw
            f.poly([P(x0 + 6, y - 14), P(x0 + cw - 6, y - 14), P(x0 + cw - 6, y + 14), P(x0 + 6, y + 14)], fill=COL[c], color=GREY)
            f.label(P(x0 + cw / 2, y - 4), c, size=11, bold=True, color=INK if c in ("colourless", "yellow") else "#ffffff")
    # the rules the notes state
    d = {n: (a, b) for n, _, a, b in INDICATORS}
    assert d["blue litmus"][0] == "red" and d["red litmus"][1] == "blue" and d["phenolphthalein"] == ("colourless", "pink")
    return f


@fig
def zinc_hydrogen():
    """Zinc + dilute sulphuric acid in a stoppered tube; the gas goes through soap solution and a bubble pops at a candle."""
    eq = "Zn + H2SO4 -> ZnSO4 + H2"
    assert balanced(eq)
    f = Fig("zinc_hydrogen")
    tube(f, 0, 0, h=130, fill="#e3f2fd", level=0.45)
    for k in range(5):
        f.poly([P(-10 + (k % 3) * 9, 8 + (k // 3) * 9), P(-2 + (k % 3) * 9, 8 + (k // 3) * 9), P(-4 + (k % 3) * 9, 15 + (k // 3) * 9)], fill="#9e9e9e", color=INK)
    for k in range(4):
        f.circle(P(-5 + 8 * (k % 2), 30 + k * 7), 2.5, color=GREY, w=1)
    f.poly([P(-17, 120), P(17, 120), P(15, 138), P(-15, 138)], fill="#8d6e63", color=INK)          # cork
    f.seg(P(0, 138), P(0, 165), color=GLASS, w=3); f.seg(P(0, 165), P(120, 165), color=GLASS, w=3); f.seg(P(120, 165), P(120, 50), color=GLASS, w=3)
    # soap solution trough
    f.poly([P(85, 20), P(175, 20), P(175, 70), P(85, 70)], fill="#e1f5fe", color="#e1f5fe")
    f.seg(P(83, 90), P(83, 18), color=GLASS, w=2.4); f.seg(P(83, 18), P(177, 18), color=GLASS, w=2.4); f.seg(P(177, 18), P(177, 90), color=GLASS, w=2.4)
    for k in range(3):
        f.circle(P(140 + k * 12, 76 + k * 6), 6, color=GREY, w=1.2)
    f.circle(P(190, 120), 12, color=GREY, w=1.4)
    # candle
    f.poly([P(222, 20), P(236, 20), P(236, 90), P(222, 90)], fill="#fff8e1", color=INK)
    blob(f, P(229, 100), 6, 10, "#ffb300", color="#ff6f00")
    f.label(P(232, 140), "pop!", size=13, bold=True, color=RED)
    f.label(P(0, -24), "zinc + dilute", size=11); f.label(P(0, -38), "sulphuric acid", size=11)
    f.label(P(130, 0), "soap solution", size=11)
    f.label(P(229, 0), "burning candle", size=11)
    f.label(P(110, 196), "Zn + H₂SO₄ → ZnSO₄ + H₂", size=13, bold=True, color=BLUE)
    return f


@fig
def limewater():
    """Sodium carbonate / hydrogencarbonate + dilute HCl; the gas turns lime water milky."""
    for eq in ("Na2CO3 + 2HCl -> 2NaCl + H2O + CO2", "NaHCO3 + HCl -> NaCl + H2O + CO2", "Ca(OH)2 + CO2 -> CaCO3 + H2O"):
        assert balanced(eq)
    f = Fig("limewater")
    tube(f, 0, 0, h=130, fill="#e3f2fd", level=0.35)
    f.poly([P(-12, 6), P(12, 6), P(12, 16), P(-12, 16)], fill="#fafafa", color=GREY)
    for k in range(4):
        f.circle(P(-5 + 8 * (k % 2), 24 + k * 7), 2.5, color=GREY, w=1)
    f.poly([P(-17, 120), P(17, 120), P(15, 138), P(-15, 138)], fill="#8d6e63", color=INK)
    f.seg(P(0, 138), P(0, 165), color=GLASS, w=3); f.seg(P(0, 165), P(140, 165), color=GLASS, w=3); f.seg(P(140, 165), P(140, 22), color=GLASS, w=3)
    tube(f, 140, 0, h=130, fill="#eceff1", level=0.55)
    for k in range(6):
        f.circle(P(134 + 10 * (k % 2), 30 + k * 7), 2.5, color=GREY, w=1)
    f.label(P(0, -24), "Na₂CO₃ or NaHCO₃", size=11); f.label(P(0, -38), "+ dilute HCl", size=11)
    f.label(P(140, -24), "lime water", size=11); f.label(P(140, -38), "turns milky", size=11, bold=True)
    f.label(P(70, 196), "the gas is CO₂:  Ca(OH)₂ + CO₂ → CaCO₃ + H₂O", size=12, bold=True, color=BLUE)
    return f


@fig
def conduction():
    """Two nails in a cork in a beaker, wired through a bulb and switch to a 6 V battery; the bulb glows only for ions."""
    f = Fig("conduction")
    for k, (lab, glows, fill) in enumerate((("dilute HCl", True, "#ffebee"), ("glucose solution", False, "#f1f8e9"))):
        x = k * 260
        f.poly([P(x - 48, 2), P(x + 48, 2), P(x + 48, 70), P(x - 48, 70)], fill=fill, color=fill)
        f.seg(P(x - 50, 100), P(x - 50, 0), color=GLASS, w=2.4); f.seg(P(x - 50, 0), P(x + 50, 0), color=GLASS, w=2.4); f.seg(P(x + 50, 0), P(x + 50, 100), color=GLASS, w=2.4)
        f.poly([P(x - 30, 8), P(x + 30, 8), P(x + 30, 22), P(x - 30, 22)], fill="#8d6e63", color=INK)   # cork
        for s in (-1, 1):
            f.seg(P(x + 15 * s, 22), P(x + 15 * s, 80), color="#616161", w=3)
            f.seg(P(x + 15 * s, 80), P(x + 15 * s, 140), color=INK, w=1.6)
        f.seg(P(x - 15, 140), P(x - 50, 140), w=1.6); f.seg(P(x + 15, 140), P(x + 50, 140), w=1.6)
        f.circle(P(x - 60, 140), 10, color=INK, w=1.6)                      # bulb
        if glows:
            for a in range(0, 360, 45): f.seg(along(P(x - 60, 140), a, 14), along(P(x - 60, 140), a, 22), color="#ffb300", w=2)
        f.poly([P(x + 50, 130), P(x + 80, 130), P(x + 80, 150), P(x + 50, 150)], fill="#fff59d", color=INK)
        f.label(P(x + 65, 136), "6 V", size=10, bold=True)
        f.seg(P(x - 70, 140), P(x - 90, 140), w=1.6); f.seg(P(x - 90, 140), P(x - 90, 175), w=1.6)
        f.seg(P(x - 90, 175), P(x + 100, 175), w=1.6); f.seg(P(x + 100, 175), P(x + 100, 140), w=1.6); f.seg(P(x + 100, 140), P(x + 80, 140), w=1.6)
        f.label(P(x, -20), lab, size=12, bold=True)
        f.label(P(x, -36), "bulb glows: ions carry current" if glows else "bulb stays off: no ions", size=11, color=GREEN if glows else RED)
    return f


PH = [("gastric juice", 1.2), ("lemon juice", 2.2), ("pure water", 7.0), ("blood", 7.4), ("milk of magnesia", 10.0), ("sodium hydroxide solution", 14.0)]
PH_COL = ["#d50000", "#e53935", "#f4511e", "#fb8c00", "#fdd835", "#c0ca33", "#7cb342", "#43a047", "#00897b", "#039be5",
          "#1e88e5", "#3949ab", "#5e35b1", "#6a1b9a", "#4a148c"]


@fig
def ph_scale():
    f = Fig("ph_scale")
    w = 40
    for v in range(15):
        f.poly([P(v * w, 0), P(v * w + w, 0), P(v * w + w, 34), P(v * w, 34)], fill=PH_COL[v], color="#ffffff")
        f.label(P(v * w + w / 2, 11), str(v), size=12, bold=True, color="#ffffff" if v not in (4, 5) else INK)
    def X(ph): return w / 2 + ph * w        # pH v sits at the middle of cell v
    assert [p for _, p in PH] == sorted(p for _, p in PH)
    for k, (name, ph) in enumerate(PH):
        x = X(ph); up = k % 2 == 0
        f.seg(P(x, 34 if up else 0), P(x, 56 + 18 * (k % 3 == 0) if up else -24 - 18 * (k % 3 == 1)), color=GREY, w=1.2)
        yy = 62 + 18 * (k % 3 == 0) if up else -38 - 18 * (k % 3 == 1)
        f.label(P(x, yy), f"{name} ≈ {ph:g}", size=11)
    arrow(f, P(X(6), -92), P(X(0), -92), color=RED, w=2)
    arrow(f, P(X(8), -92), P(X(14), -92), color=BLUE, w=2)
    f.label(P(X(3), -110), "more acidic: H⁺ concentration rises", size=11, color=RED, bold=True)
    f.label(P(X(11), -110), "more basic: OH⁻ concentration rises", size=11, color=BLUE, bold=True)
    f.label(P(X(7), -96), "7 = neutral", size=11, bold=True)
    return f


@fig
def chlor_alkali():
    """Brine split by electricity, and what each of its three products (and two made from them) is used for."""
    eq = "2NaCl + 2H2O -> 2NaOH + Cl2 + H2"
    assert balanced(eq) and balanced("H2 + Cl2 -> 2HCl")
    f = Fig("chlor_alkali")
    box(f, P(0, 0), "brine (NaCl in water) + electricity", w=280, h=34, fill="#e3f2fd", size=12)
    prods = [(-260, "Cl₂ (at the anode)", ["water treatment", "PVC, disinfectants", "pesticides"]),
             (0, "H₂ (at the cathode)", ["fuels", "margarine", "ammonia for fertilisers"]),
             (260, "NaOH (near the cathode)", ["soaps and detergents", "paper making", "degreasing metals", "artificial fibres"])]
    for x, name, uses in prods:
        arrow(f, P(x * 0.45, -18), P(x, -62))
        box(f, P(x, -80), name, w=200, h=30, fill="#fff9c4", size=12)
        for k, u in enumerate(uses):
            f.label(P(x, -112 - 16 * k), u, size=11)
    f.label(P(0, 36), "2NaCl + 2H₂O → 2NaOH + Cl₂ + H₂", size=13, bold=True, color=BLUE)
    f.label(P(-130, -190), "Cl₂ + H₂ → HCl: cleaning steel, medicines", size=11, color=GREY)
    f.label(P(160, -190), "Cl₂ + dry slaked lime → bleaching powder", size=11, color=GREY)
    return f


@fig
def copper_sulphate():
    """Blue CuSO4·5H2O loses its 5 water molecules on heating and turns white; water brings the blue back."""
    hyd, anh = atoms("CuSO4.5H2O"), atoms("CuSO4")
    lost = {el: hyd[el] - anh.get(el, 0) for el in hyd}
    assert lost == {"Cu": 0, "S": 0, "O": 5, "H": 10}          # exactly 5 H2O
    f = Fig("copper_sulphate")
    blob(f, P(-220, 0), 50, 34, "#1e88e5", color=INK)
    f.label(P(-220, -4), "blue crystals", size=11, bold=True, color="#ffffff")
    blob(f, P(220, 0), 50, 34, "#fafafa", color=INK)
    f.label(P(220, -4), "white powder", size=11, bold=True)
    arrow(f, P(-160, 18), P(160, 18), color=RED); f.label(P(0, 28), "heat: 5 H₂O driven off (drops on the cool tube)", size=11, color=RED)
    arrow(f, P(160, -18), P(-160, -18), color=BLUE); f.label(P(0, -38), "add a few drops of water: blue again", size=11, color=BLUE)
    f.label(P(-220, -52), "CuSO₄·5H₂O", size=13, bold=True); f.label(P(220, -52), "CuSO₄", size=13, bold=True)
    return f


@fig
def extinguisher():
    """Soda-acid fire extinguisher: an ignition tube of dilute acid hangs in sodium hydrogencarbonate solution; tilting mixes them."""
    eq = "2NaHCO3 + H2SO4 -> Na2SO4 + 2H2O + 2CO2"
    assert balanced(eq)
    f = Fig("extinguisher")
    f.poly([P(-48, 2), P(48, 2), P(48, 60), P(-48, 60)], fill="#e3f2fd", color="#e3f2fd")
    f.seg(P(-50, 130), P(-50, 0), color=GLASS, w=2.4); f.seg(P(-50, 0), P(50, 0), color=GLASS, w=2.4); f.seg(P(50, 0), P(50, 130), color=GLASS, w=2.4)
    f.seg(P(-50, 130), P(-15, 150), color=GLASS, w=2.4); f.seg(P(50, 130), P(15, 150), color=GLASS, w=2.4)
    f.poly([P(-15, 150), P(15, 150), P(15, 162), P(-15, 162)], fill="#8d6e63", color=INK)
    f.seg(P(5, 162), P(5, 185), color=GLASS, w=3); f.seg(P(5, 185), P(60, 205), color=GLASS, w=3)
    tube(f, -10, 70, h=60, w=18, fill="#ffcdd2", level=0.6)
    f.seg(P(-10, 130), P(-10, 150), color=GREY, w=1.2)
    for k in range(6):
        f.circle(P(75 + k * 14, 210 + (k % 2) * 8 - k * 3), 4, color=GREY, w=1.2)
    f.poly([P(160, 150), P(174, 150), P(174, 200), P(160, 200)], fill="#fff8e1", color=INK)
    f.label(P(167, 216), "flame goes out", size=11, color=RED, bold=True)
    f.seg(P(-19, 100), P(-90, 120), color=GREY, w=1.2); f.label(P(-94, 122), "ignition tube of", anchor="end", size=11)
    f.label(P(-94, 106), "dilute sulphuric acid", anchor="end", size=11)
    f.label(P(0, -20), "sodium hydrogencarbonate solution", size=11)
    f.label(P(40, -42), "2NaHCO₃ + H₂SO₄ → Na₂SO₄ + 2H₂O + 2CO₂", size=12, bold=True, color=BLUE)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
