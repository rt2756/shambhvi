"""Figures for class 10 science Ch 1, Chemical reactions and equations. Drawn from our own coordinates.
Every equation drawn is checked with chem.balanced(); the atom pictures are built from the formulas and
asserted to have the same atoms on both sides; the electrolysis tubes hold gas volumes in the ratio of the
equation's coefficients (asserted 2 : 1); the four reaction-type pictures are asserted to keep every atom."""
import os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from chem import atoms, balanced, side
from class9_science_2 import arrow, ellipse, blob, GREY, BLUE, RED, GREEN

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GLASS = "#78909c"
ATOM = {"Fe": ("#8d6e63", 13), "O": ("#ef5350", 10), "H": ("#eceff1", 7), "Cu": ("#e08a3c", 13),
        "C": ("#455a64", 10), "Mg": ("#b0bec5", 12)}


def molecule(f, c, formula):
    """Draw one formula unit as a row/cluster of balls; returns the atoms drawn."""
    cnt = atoms(formula)
    balls = [el for el in ("Fe", "Cu", "Mg", "C", "O", "H") for _ in range(cnt.get(el, 0))]
    assert Counter(balls) == cnt, formula
    xs = []; x = 0
    for el in balls:
        r = ATOM[el][1]; xs.append(x + r); x += 2 * r - 3
    w = x + 3
    for el, bx in zip(balls, xs):
        blob(f, P(c[0] - w / 2 + bx, c[1]), ATOM[el][1], ATOM[el][1], ATOM[el][0], color=INK)
    return Counter(balls), w


@fig
def balance_atoms():
    """3Fe + 4H2O -> Fe3O4 + 4H2 drawn as balls, with the atom tally under each side."""
    eq = "3Fe + 4H2O -> Fe3O4 + 4H2"
    assert balanced(eq)
    f = Fig("balance_atoms")
    groups = [("Fe", 3, 0), ("H2O", 4, 1), ("Fe3O4", 1, 3), ("H2", 4, 4)]
    drawn = [Counter(), Counter()]
    xpos = {0: -330, 1: -170, 3: 80, 4: 250}
    for formula, n, slot in groups:
        x = xpos[slot]
        for k in range(n):
            got, w = molecule(f, P(x, 100 - k * 34), formula)
            for el, c in got.items(): drawn[0 if slot < 2 else 1][el] += c
        shown = formula.translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))
        f.label(P(x, -40), f"{n} {shown}" if n > 1 else shown, size=13, bold=True)
    f.label(P(-250, 60), "+", size=18, bold=True); f.label(P(165, 60), "+", size=18, bold=True)
    arrow(f, P(-75, 60), P(-15, 60), w=2.4)
    assert drawn[0] == drawn[1] == side(eq.split("->")[0])[0]
    for k, (x, d) in enumerate(((-250, drawn[0]), (165, drawn[1]))):
        f.label(P(x, -66), "  ".join(f"{el}: {d[el]}" for el in ("Fe", "H", "O")), size=12, color=GREEN, bold=True)
    f.label(P(-250, -88), "left side", size=11, color=GREY); f.label(P(165, -88), "right side", size=11, color=GREY)
    lx = -330
    for el in ("Fe", "O", "H"):
        col, r = ATOM[el]
        blob(f, P(lx, -116), r, r, col, color=INK); f.label(P(lx + r + 6, -120), {"Fe": "iron", "O": "oxygen", "H": "hydrogen"}[el], anchor="start", size=11)
        lx += 110
    return f


TYPES = [
    ("combination", "A + B → AB", [["A"], ["B"]], [["A", "B"]]),
    ("decomposition", "AB → A + B", [["A", "B"]], [["A"], ["B"]]),
    ("displacement", "A + BC → AC + B", [["A"], ["B", "C"]], [["A", "C"], ["B"]]),
    ("double displacement", "AB + CD → AD + CB", [["A", "B"], ["C", "D"]], [["A", "D"], ["C", "B"]]),
]
TCOL = {"A": "#42a5f5", "B": "#ffca28", "C": "#66bb6a", "D": "#ef5350"}


@fig
def reaction_types():
    """The four patterns as coloured balls: who joins, who splits, who swaps."""
    f = Fig("reaction_types")
    for row, (name, pattern, left, right) in enumerate(TYPES):
        y = -row * 70
        assert Counter(sum(left, [])) == Counter(sum(right, [])), name
        f.label(P(-20, y - 4), name, anchor="end", size=13, bold=True)
        x = 10
        def draw(side_):
            nonlocal x
            for k, mol in enumerate(side_):
                if k:
                    f.label(P(x + 8, y - 6), "+", size=16, bold=True); x += 26
                for el in mol:
                    blob(f, P(x + 14, y), 14, 14, TCOL[el], color=INK); f.label(P(x + 14, y - 5), el, size=12, bold=True)
                    x += 25
                x += 8
        draw(left)
        arrow(f, P(x + 4, y), P(x + 44, y), w=2.2); x += 56
        draw(right)
        f.label(P(330, y - 5), pattern, anchor="start", size=12, color=BLUE)
    return f


def tube(f, x, y, h=120, w=30, fill=None, level=0.55, up=True):
    """Upright test tube with its round bottom at y (liquid up to `level` of its height)."""
    if fill:
        f.poly([P(x - w / 2 + 1, y + w / 2), P(x - w / 2 + 1, y + h * level), P(x + w / 2 - 1, y + h * level), P(x + w / 2 - 1, y + w / 2)]
               + [along(P(x, y + w / 2), -k * 15, w / 2 - 1) for k in range(13)], fill=fill, color=fill)
    f.seg(P(x - w / 2, y + h), P(x - w / 2, y + w / 2), color=GLASS); f.seg(P(x + w / 2, y + h), P(x + w / 2, y + w / 2), color=GLASS)
    f.carc(P(x, y + w / 2), w / 2, 180, 360, color=GLASS, w=2.2)


@fig
def electrolysis():
    """Water with a little acid in a mug, two carbon electrodes on a battery, gas collected in two inverted tubes.
    Volumes are in the ratio of the coefficients of 2H2O -> 2H2 + O2 (asserted 2 : 1)."""
    eq = "2H2O -> 2H2 + O2"
    assert balanced(eq)
    n_h2, n_o2 = 2, 1
    f = Fig("electrolysis")
    W, H = 280, 150
    f.poly([P(-W / 2 + 2, 2), P(W / 2 - 2, 2), P(W / 2 - 2, H * 0.8), P(-W / 2 + 2, H * 0.8)], fill="#e3f2fd", color="#e3f2fd")
    f.seg(P(-W / 2, H), P(-W / 2, 0), color=GLASS, w=2.6); f.seg(P(-W / 2, 0), P(W / 2, 0), color=GLASS, w=2.6); f.seg(P(W / 2, 0), P(W / 2, H), color=GLASS, w=2.6)
    tube_h, tube_w = 150, 34
    full = 120            # length of a tube that one 'unit' x 2 of gas fills
    gas = {"H₂": full * n_h2 / 2, "O₂": full * n_o2 / 2}
    assert abs(gas["H₂"] / gas["O₂"] - 2) < 1e-9
    for x, g, sign, col in ((-60, "H₂", "−", BLUE), (60, "O₂", "+", RED)):
        # electrode up through the bottom
        f.poly([P(x - 5, -30), P(x + 5, -30), P(x + 5, 40), P(x - 5, 40)], fill="#424242", color=INK)
        # inverted tube: open end at y = 20, closed round top
        top = 20 + tube_h
        f.poly([P(x - tube_w / 2 + 1, top - tube_w / 2), P(x - tube_w / 2 + 1, top - tube_w / 2 - gas[g] + tube_w / 2),
                P(x + tube_w / 2 - 1, top - tube_w / 2 - gas[g] + tube_w / 2), P(x + tube_w / 2 - 1, top - tube_w / 2)]
               + [along(P(x, top - tube_w / 2), k * 15, tube_w / 2 - 1) for k in range(13)], fill="#ffffff", color="#ffffff")
        f.poly([P(x - tube_w / 2 + 1, 20), P(x + tube_w / 2 - 1, 20), P(x + tube_w / 2 - 1, top - gas[g]), P(x - tube_w / 2 + 1, top - gas[g])], fill="#bbdefb", color="#bbdefb")
        f.seg(P(x - tube_w / 2, 20), P(x - tube_w / 2, top - tube_w / 2), color=GLASS); f.seg(P(x + tube_w / 2, 20), P(x + tube_w / 2, top - tube_w / 2), color=GLASS)
        f.carc(P(x, top - tube_w / 2), tube_w / 2, 0, 180, color=GLASS, w=2.2)
        for k in range(4):
            f.circle(P(x + (-6 if k % 2 else 6), 48 + k * 16), 3, color=GREY, w=1.2)
        f.label(P(x, top + 16), f"{g}", size=14, bold=True, color=col)
        f.label(P(x, top + 32), "twice as much" if g == "H₂" else "half as much", size=11, color=col)
        f.label(P(x + (-22 if g == "H₂" else 22), -24), f"({sign})", size=14, bold=True, color=col)
    # battery and wires
    f.poly([P(-30, -110), P(30, -110), P(30, -80), P(-30, -80)], fill="#fff59d", color=INK)
    f.label(P(0, -100), "6 V", size=12, bold=True)
    f.seg(P(-60, -30), P(-60, -95)); f.seg(P(-60, -95), P(-30, -95))
    f.seg(P(60, -30), P(60, -95)); f.seg(P(60, -95), P(30, -95))
    f.label(P(-20, -76), "−", size=14, bold=True); f.label(P(20, -76), "+", size=14, bold=True)
    f.label(P(W / 2 + 10, 90), "water + a few drops", anchor="start", size=11)
    f.label(P(W / 2 + 10, 74), "of dilute sulphuric acid", anchor="start", size=11)
    f.seg(P(66, -12), P(W / 2 + 6, -12), color=GREY, w=1.2)
    f.label(P(W / 2 + 10, -16), "carbon electrode", anchor="start", size=11, color=GREY)
    return f


@fig
def iron_nail():
    """Copper sulphate solution: A untouched, B after an iron nail has sat in it for 20 minutes."""
    f = Fig("iron_nail")
    tube(f, -110, 0, fill="#64b5f6", level=0.6)
    tube(f, 30, 0, fill="#b2dfdb", level=0.6)
    # nail in B: brown coat on the dipped part
    f.poly([P(26, 30), P(34, 30), P(34, 140), P(26, 140)], fill="#9e9e9e", color=INK)
    f.poly([P(26, 30), P(34, 30), P(34, 70), P(26, 70)], fill="#a1532c", color=INK)
    f.seg(P(22, 140), P(38, 140), w=3)
    # nail kept aside
    f.poly([P(140, 20), P(148, 20), P(148, 130), P(140, 130)], fill="#9e9e9e", color=INK)
    f.seg(P(136, 130), P(152, 130), w=3)
    f.label(P(-110, -20), "A", size=14, bold=True); f.label(P(-110, -38), "deep blue", size=11, color=BLUE)
    f.label(P(30, -20), "B", size=14, bold=True); f.label(P(30, -38), "pale green", size=11, color=GREEN)
    f.label(P(144, -20), "nail kept aside", size=11); f.label(P(144, -38), "still grey", size=11, color=GREY)
    f.seg(P(36, 50), P(70, 80), color=GREY, w=1.2); f.label(P(72, 84), "brown copper coat", anchor="start", size=11)
    assert balanced("Fe + CuSO4 -> FeSO4 + Cu")
    f.label(P(20, 170), "Fe + CuSO₄ → FeSO₄ + Cu", size=13, bold=True, color=BLUE)
    return f


@fig
def precipitates():
    """Two double displacement reactions that each make an insoluble solid (a precipitate)."""
    f = Fig("precipitates")
    rows = [(-120, "Na2SO4 + BaCl2 -> BaSO4 + 2NaCl", "#fafafa", "white BaSO₄", "Na₂SO₄ + BaCl₂ → BaSO₄↓ + 2NaCl"),
            (120, "Pb(NO3)2 + 2KI -> PbI2 + 2KNO3", "#fdd835", "yellow PbI₂", "Pb(NO₃)₂ + 2KI → PbI₂↓ + 2KNO₃")]
    for x, eq, col, name, shown in rows:
        assert balanced(eq)
        tube(f, x, 0, fill="#e1f5fe", level=0.6)
        f.poly([along(P(x, 15), 180 + k * 15, 14) for k in range(13)] + [P(x + 14, 26), P(x - 14, 26)], fill=col, color=GREY)
        for k in range(8):
            f.dot(P(x - 10 + (k * 37) % 21, 34 + (k * 13) % 30), color="#bdbdbd" if col == "#fafafa" else "#f9a825")
        f.seg(P(x + 15, 20), P(x + 45, 20), color=GREY, w=1.2); f.label(P(x + 48, 16), name, anchor="start", size=11, bold=True)
        f.label(P(x, -24), shown, size=12, bold=True, color=BLUE)
    return f


@fig
def redox():
    """CuO + H2 -> Cu + H2O: copper oxide loses oxygen (reduced), hydrogen gains it (oxidised)."""
    eq = "CuO + H2 -> Cu + H2O"
    assert balanced(eq)
    f = Fig("redox")
    xs = {"CuO": -150, "+1": -95, "H₂": -50, "→": 15, "Cu": 80, "+2": 125, "H₂O": 175}
    for k, x in xs.items():
        f.label(P(x, -6), k[0] if k.startswith("+") else k, size=20, bold=True)
    # top bracket: CuO -> Cu, loses O
    f.seg(P(-150, 18), P(-150, 50), color=RED); f.seg(P(-150, 50), P(80, 50), color=RED); arrow(f, P(80, 50), P(80, 20), color=RED)
    f.label(P(-35, 58), "loses oxygen: CuO is REDUCED", size=12, bold=True, color=RED)
    f.seg(P(-50, -24), P(-50, -56), color=GREEN); f.seg(P(-50, -56), P(175, -56), color=GREEN); arrow(f, P(175, -56), P(175, -26), color=GREEN)
    f.label(P(62, -74), "gains oxygen: H₂ is OXIDISED", size=12, bold=True, color=GREEN)
    return f


@fig
def rust_paint():
    """Why paint stops rust: iron needs both oxygen (air) and water; paint keeps both off the surface."""
    f = Fig("rust_paint")
    for x, painted in ((-120, False), (120, True)):
        f.poly([P(x - 90, 0), P(x + 90, 0), P(x + 90, 30), P(x - 90, 30)], fill="#90a4ae", color=INK)
        if painted:
            f.poly([P(x - 90, 30), P(x + 90, 30), P(x + 90, 38), P(x - 90, 38)], fill="#43a047", color=INK)
        else:
            for k in range(6):
                f.poly([P(x - 80 + k * 28, 30), P(x - 66 + k * 28, 30), P(x - 70 + k * 28, 36)], fill="#a1532c", color="#a1532c")
        for k in range(5):
            gx = x - 70 + k * 35
            blob(f, P(gx, 62 + (k % 2) * 14), 6, 6, "#ef5350", color=INK)                 # O2
            blob(f, P(gx + 14, 58 + ((k + 1) % 2) * 16), 5, 7, "#90caf9", color=INK)     # water drop
            if painted:
                f.seg(P(gx, 54), P(gx, 42), color=GREY, w=1); f.label(P(gx, 44), "✕", size=10, color=RED)
            else:
                arrow(f, P(gx, 54), P(gx, 38), color=GREY, w=1, head=5)
        f.label(P(x, -18), "painted: air and water kept off" if painted else "bare iron: rusts", size=12, bold=True,
                color=GREEN if painted else RED)
    f.label(P(-60, 100), "red = oxygen in air", size=11, color=RED); f.label(P(60, 100), "blue = water", size=11, color=BLUE)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
