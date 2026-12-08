"""Figures for class 4 World Around Us Ch 4, Growing up with Nature.
The solar village chain is drawn left to right from one ordered list (Sun -> panel -> wires -> bulb and fan) and
asserts each arrow points to the next box. The natural-dye steps are drawn from one list (STEPS) in order; the
boiling step is asserted to carry the "ask an elder" warning. The grain-store picture draws an earthen pot whose
neem leaves are asserted to lie INSIDE the pot's wall, and a bamboo basket whose cow-dung coat is asserted to lie
OUTSIDE the basket's wall, with the bottle-gourd tumri beside them. The herbal garden plan has one bed per herb
in HERBS (asserted), each labelled with what the herb is used for."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SUN, PANEL, CLAY, BAMBOO, DUNG, NEEM, GOURD, SOIL, GREEN, PINK, BLUE, YELLOW, ORANGE = (
    "#ffd54f", "#5c6bc0", "#d7a27a", "#e6c88a", "#8d6e63", "#66bb6a", "#dce775", "#bcaaa4", "#c8e6c9", "#f8bbd0", "#bbdefb", "#fff59d", "#ffe0b2")

def arrow(f, p, q, color=GIVEN, w=2.4):
    f.seg(p, q, color=color, w=w)
    a = dirto(p, q)
    for s in (+1, -1):
        f.seg(q, along(q, a + 180 + 28 * s, 12), color=color, w=w)

def leaf(f, c, a, L=16, fill=NEEM):
    tip, base = along(c, a, L / 2), along(c, a + 180, L / 2)
    f.poly([base, along(c, a + 90, L / 4), tip, along(c, a - 90, L / 4)], fill=fill, color="#2e7d32")

# ---------------------------------------------------------------- sunlight to light and breeze
CHAIN = [("Sunlight", SUN), ("Solar panel", BLUE), ("Electricity", YELLOW), ("Bulb and fan", GREEN)]
NOTES = ["falls on the panel", "turns light into electricity", "flows through wires", "light and breeze at home"]

@fig
def solar_village():
    f = Fig("solar_village")
    W, G = 150, 50
    centres = []
    for k, (name, col) in enumerate(CHAIN):
        x = k * (W + G)
        box(f, x, 0, W, 90, fill=col)
        f.text(P(x + W / 2, 52), name, bold=True, size=16)
        f.text(P(x + W / 2, -24), NOTES[k], size=12, color=HELP)
        centres.append(P(x + W / 2, 45))
    for k in range(1, len(CHAIN)):
        p, q = P(centres[k - 1][0] + W / 2 + 4, 45), P(centres[k][0] - W / 2 - 4, 45)
        arrow(f, p, q)
        assert p[0] < q[0]                                  # every arrow points on to the next box
    # little pictures: a sun, a tilted panel, a bulb
    c = P(W / 2, 22)
    for k in range(8):
        f.seg(along(c, k * 45, 14), along(c, k * 45, 20), color="#f9a825", w=2)
    disc(f, c, 12, SUN, color="#f9a825")
    x1 = W + G
    f.poly([P(x1 + 45, 12), P(x1 + 105, 12), P(x1 + 115, 32), P(x1 + 55, 32)], fill=PANEL)
    x3 = 3 * (W + G)
    disc(f, P(x3 + 60, 26), 11, "#fffde7", color="#f9a825")
    box(f, x3 + 55, 6, 10, 9, fill="#9e9e9e")
    for k in range(3):
        f.seg(P(x3 + 105, 20), along(P(x3 + 105, 20), 90 + k * 120, 14), color=INK, w=3)
    return f

# ---------------------------------------------------------------- making a natural dye
STEPS = [("1. Collect", ["beetroot, hibiscus,", "marigold, leaves, bark"]),
         ("2. Boil", ["30 min to 1 hour,", "lid on — with an elder!"]),
         ("3. Strain", ["pour through a cloth;", "keep the coloured water"]),
         ("4. Dye the cloth", ["soak overnight, squeeze,", "dry next morning"])]

@fig
def dye_steps():
    f = Fig("dye_steps")
    W, H, G = 190, 100, 40
    cols = [PINK, ORANGE, YELLOW, GREEN]
    for k, (head, lines) in enumerate(STEPS):
        x = k * (W + G)
        box(f, x, 0, W, H, fill=cols[k])
        f.text(P(x + W / 2, 70), head, bold=True, size=16)
        for j, ln in enumerate(lines):
            f.text(P(x + W / 2, 42 - j * 20), ln, size=12.5)
        if k:
            arrow(f, P(x - G + 4, H / 2), P(x - 4, H / 2))
    assert "elder" in " ".join(STEPS[1][1]), "boiling must say to work with an elder"
    assert [s[0][0] for s in STEPS] == ["1", "2", "3", "4"]
    return f

# ---------------------------------------------------------------- keeping grain safe from insects
def inside(p, x0, x1, y0, y1):
    return x0 < p[0] < x1 and y0 < p[1] < y1

@fig
def grain_store():
    f = Fig("grain_store")
    # earthen pot, cut open: a wall, and neem leaves lining the inside of the wall
    px0, px1, py0, py1 = -360, -180, 0, 200
    f.poly([P(px0 + 20, py0), P(px1 - 20, py0), P(px1, 120), P(px1 - 30, py1), P(px0 + 30, py1), P(px0, 120)], fill=CLAY)
    inner = (px0 + 22, px1 - 22, py0 + 16, py1 - 14)
    f.poly([P(inner[0] + 12, inner[2]), P(inner[1] - 12, inner[2]), P(inner[1], 120), P(inner[1] - 18, inner[3]),
            P(inner[0] + 18, inner[3]), P(inner[0], 120)], fill="#fff8e1")
    for k in range(9):                                     # grain in the middle
        f.dot(P(-300 + (k % 3) * 30, 50 + (k // 3) * 30), color="#a1887f")
    leaves = [P(inner[0] + 14, 50 + k * 34) for k in range(4)] + [P(inner[1] - 14, 50 + k * 34) for k in range(4)] + \
             [P(-310 + k * 30, inner[2] + 12) for k in range(3)]
    for c in leaves:
        assert inside(c, *inner), "neem leaves must line the INSIDE of the pot"
        leaf(f, c, 90 if c[1] > inner[2] + 20 else 0)
    f.label(P(-270, -28), "Earthen pot", bold=True, size=15)
    f.label(P(-270, -50), "neem leaves inside", size=13, color="#2e7d32")
    # bamboo basket with a cow-dung coat on the OUTSIDE
    bx0, bx1, by0, by1 = -110, 70, 0, 170
    coat = 12
    box(f, bx0 - coat, by0 - coat, (bx1 - bx0) + 2 * coat, (by1 - by0) + coat, fill=DUNG)
    box(f, bx0, by0, bx1 - bx0, by1 - by0, fill=BAMBOO)
    for k in range(1, 6):
        f.seg(P(bx0, by0 + k * 28), P(bx1, by0 + k * 28), color="#a1887f", w=1.4)
        f.seg(P(bx0 + k * 30, by0), P(bx0 + k * 30, by1), color="#a1887f", w=1.4)
    assert bx0 - coat < bx0 and bx1 + coat > bx1, "the cow-dung coat must be OUTSIDE the basket"
    f.label(P(-20, -28), "Bamboo basket", bold=True, size=15)
    f.label(P(-20, -50), "cow dung coat outside", size=13, color=DUNG)
    # tumri: a dried bottle gourd with a stopper
    g = P(220, 70)
    disc(f, g, 62, GOURD, color="#827717")
    disc(f, P(220, 160), 34, GOURD, color="#827717")
    box(f, 210, 190, 20, 20, fill="#8d6e63")
    f.label(P(220, -28), "Tumri", bold=True, size=15)
    f.label(P(220, -50), "a dried bottle gourd", size=13, color="#827717")
    return f

# ---------------------------------------------------------------- a herbal garden plan
HERBS = [("Tulsi", "cough and cold"), ("Mint (pudina)", "tummy, fresh taste"), ("Aloe vera", "burns, dry skin"),
         ("Ajwain", "stomach ache"), ("Lemongrass", "tea, keeps bugs off"), ("Curry leaves", "flavour, digestion")]

@fig
def herbal_garden():
    f = Fig("herbal_garden")
    cols, W, H = 3, 200, 110
    rows = (len(HERBS) + cols - 1) // cols
    box(f, -20, -20 - rows * (H + 20) + 20, cols * (W + 20) + 20, rows * (H + 20) + 20, fill="#efebe9")
    beds = 0
    for k, (name, use) in enumerate(HERBS):
        r, c = divmod(k, cols)
        x, y = c * (W + 20), -r * (H + 20) - H
        box(f, x, y, W, H, fill=SOIL)
        for j in range(5):
            cx = x + 25 + j * 38
            f.seg(P(cx, y + 20), P(cx, y + 42), color="#2e7d32", w=2)
            leaf(f, P(cx - 6, y + 40), 135, 14, fill=GREEN if k % 2 else NEEM)
            leaf(f, P(cx + 6, y + 40), 45, 14, fill=GREEN if k % 2 else NEEM)
        f.text(P(x + W / 2, y + H - 26), name, bold=True, size=15)
        f.text(P(x + W / 2, y + H - 46), use, size=12)
        beds += 1
    assert beds == len(HERBS) == 6
    f.label(P(cols * (W + 20) / 2 - 10, 28), "My herbal garden", bold=True, size=18, color=ANS)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
