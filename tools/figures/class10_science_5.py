"""Figures for class 10 science Ch 5, Life processes. Drawn from our own coordinates as labelled schematics.
Checks: the photosynthesis and respiration equations are balanced (chem.balanced); the glucose pathways keep the carbon
count (6 = 2 x 3 pyruvate = products); folding a strip into villi is asserted to give a longer absorbing surface than the
flat strip; ventricle walls are drawn thicker than atrium walls and artery walls thicker than vein walls; the heart's
flow order is one list (body -> RA -> RV -> lungs -> LA -> LV -> body) that both the heart and the circulation pictures
are drawn from; the nephron's 180 L filtrate vs 1-2 L urine is turned into the share reabsorbed (asserted > 98 %)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from chem import balanced, atoms
from class9_science_2 import arrow, blob, box, ellipse, rrect, pointer, GREY, BLUE, RED, GREEN, ORANGE, PURPLE
from class10_science_1 import tube, GLASS

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

LEAF, LEAFD, CHL = "#c5e1a5", "#558b2f", "#2e7d32"
OXY, DEOXY = "#e53935", "#1e88e5"
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def rect(f, x0, y0, x1, y1, fill="#ffffff", color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)


def flow(f, a, b, color=INK, w=2):
    arrow(f, a, b, color=color, w=w)


# ---------------------------------------------------------------- 5.1 why big bodies need systems

@fig
def diffusion_size():
    """A single cell touches the water all round; in a big body most cells are far from the surface."""
    f = Fig("diffusion_size")
    blob(f, P(0, 0), 34, 26, "#e1f5fe", color=BLUE)
    for a in range(0, 360, 45):
        flow(f, along(P(0, 0), a, 62), along(P(0, 0), a, 40), color=GREEN, w=1.6)
    f.label(P(0, -60), "one cell: every part is close", size=11, bold=True)
    f.label(P(0, -74), "to the outside, diffusion is enough", size=11, color=GREY)
    ox, n, s = 200, 7, 22
    far = 0
    for i in range(n):
        for j in range(n):
            c = P(ox + i * s, -66 + j * s)
            depth = min(i, j, n - 1 - i, n - 1 - j)
            far = max(far, depth)
            f.poly([add(c, (-10, -10)), add(c, (10, -10)), add(c, (10, 10)), add(c, (-10, 10))],
                   fill="#e1f5fe" if depth == 0 else ("#fff3e0" if depth == 1 else "#ffccbc"), color=GREY)
    assert far == 3    # the middle cell is 3 cells away from any surface
    for a in (0, 90, 180, 270):
        flow(f, along(P(ox + 66, 0), a, 110), along(P(ox + 66, 0), a, 86), color=GREEN, w=1.6)
    f.label(P(ox + 66, -110), "many cells: the inner ones are far", size=11, bold=True)
    f.label(P(ox + 66, -124), "from the surface, so a transport system is needed", size=11, color=GREY)
    return f


# ---------------------------------------------------------------- 5.2 nutrition: photosynthesis

@fig
def photosynthesis():
    """Leaf with its four needs: CO2 in by stomata, water up from the roots, sunlight, chlorophyll; out come glucose and O2."""
    eq = "6CO2 + 12H2O -> C6H12O6 + 6O2 + 6H2O"
    assert balanced(eq)
    f = Fig("photosynthesis")
    pts = [P(-150 + 300 * k / 40, 70 * math.sin(math.pi * k / 40)) for k in range(41)]
    pts += [P(150 - 300 * k / 40, -70 * math.sin(math.pi * k / 40)) for k in range(1, 40)]
    f.poly(pts, fill=LEAF, color=LEAFD)
    f.seg(P(-170, 0), P(150, 0), color=LEAFD, w=2)
    for x in (-90, -30, 30, 90):
        f.seg(P(x, 0), P(x + 34, 40), color=LEAFD, w=1.2); f.seg(P(x, 0), P(x + 34, -40), color=LEAFD, w=1.2)
    f.label(P(0, 22), "chlorophyll in chloroplasts", size=11, bold=True, color=CHL)
    # sun
    f.circle(P(-150, 150), 20, color=ORANGE, w=3)
    for a in range(0, 360, 45): f.seg(along(P(-150, 150), a, 26), along(P(-150, 150), a, 36), color=ORANGE, w=2)
    flow(f, P(-120, 125), P(-60, 70), color=ORANGE); f.label(P(-60, 160), "sunlight (energy)", size=11, bold=True, color=ORANGE)
    flow(f, P(120, 140), P(70, 70), color=GREY); f.label(P(150, 160), "carbon dioxide from the air,", size=11, bold=True)
    f.label(P(150, 146), "in through stomata", size=11, color=GREY)
    flow(f, P(-230, 0), P(-172, 0), color=BLUE); f.label(P(-250, -24), "water + minerals from the soil,", size=11, bold=True, color=BLUE)
    f.label(P(-250, -38), "up the xylem", size=11, color=GREY)
    flow(f, P(60, -60), P(110, -130), color=GREEN); f.label(P(140, -146), "oxygen out (through stomata)", size=11, bold=True, color=GREEN)
    flow(f, P(-40, -60), P(-80, -130), color=PURPLE); f.label(P(-90, -146), "glucose → stored as starch", size=11, bold=True, color=PURPLE)
    f.label(P(0, -184), "6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O   (sunlight, chlorophyll)", size=12, bold=True)
    return f


@fig
def leaf_section():
    """A leaf cut across: waxy top skin, tall palisade cells packed with chloroplasts, loose spongy cells with air spaces,
    lower skin with a stoma between two guard cells, and a vein (xylem above phloem)."""
    f = Fig("leaf_section")
    W = 360
    rect(f, 0, 150, W, 160, fill="#fff9c4", color="#f9a825")          # cuticle
    for k in range(18):
        rect(f, k * 20, 132, k * 20 + 20, 150, fill="#f1f8e9", color=LEAFD)   # upper epidermis
    for k in range(18):
        x = k * 20
        rect(f, x + 1, 78, x + 19, 131, fill=LEAF, color=LEAFD)        # palisade
        for j in range(4): f.dot(P(x + 6 + 8 * (j % 2), 86 + j * 12), color=CHL)
    import random
    rng = random.Random(5)
    for k in range(11):
        for j in range(2):
            c = P(18 + k * 32 + (j % 2) * 14, 58 - j * 26)
            if 150 < c[0] < 214: continue
            blob(f, c, 13, 10, "#dcedc8", color=LEAFD)
            f.dot(add(c, (-3, 2)), color=CHL); f.dot(add(c, (4, -2)), color=CHL)
    blob(f, P(182, 45), 30, 22, "#fff3e0", color="#8d6e63")       # vein
    blob(f, P(182, 54), 18, 9, "#bbdefb", color=BLUE); blob(f, P(182, 34), 16, 7, "#ffe0b2", color=ORANGE)
    for k in range(18):
        x = k * 20
        if k in (12, 13): continue
        rect(f, x, 0, x + 20, 16, fill="#f1f8e9", color=LEAFD)    # lower epidermis
    blob(f, P(250, 8), 9, 8, "#a5d6a7", color=CHL); blob(f, P(270, 8), 9, 8, "#a5d6a7", color=CHL)   # guard cells
    flow(f, P(260, -30), P(260, 4), color=GREY); flow(f, P(266, 4), P(266, -30), color=GREEN)
    pointer(f, P(W, 155), "cuticle (waxy)", "R", 14, 30)
    pointer(f, P(W, 140), "upper epidermis", "R", 0, 30)
    pointer(f, P(W - 10, 105), "palisade cells: most chloroplasts", "R", 0, 40)
    pointer(f, P(W - 22, 40), "spongy cells with air spaces", "R", 0, 52)
    pointer(f, P(W, 8), "lower epidermis", "R", 0, 30)
    f.seg(P(150, 40), P(90, -36), color=GREY, w=1.2); f.dot(P(150, 40))
    f.label(P(90, -50), "vein: xylem (blue) brings water in,", size=10)
    f.label(P(90, -64), "phloem (orange) takes food out", size=10)
    f.label(P(266, -44), "stoma between two guard cells:", size=10, anchor="start")
    f.label(P(266, -58), "CO₂ in, O₂ and water vapour out", size=10, color=GREY, anchor="start")
    return f


@fig
def starch_test():
    """Variegated leaf: green middle, white edge. After the iodine test only the parts that were green turn blue-black."""
    f = Fig("starch_test")
    def leaf(ox, outer, inner, title, sub):
        pts = [P(ox + 90 * math.sin(math.pi * k / 40), -110 + 220 * k / 40) for k in range(41)]
        pts += [P(ox - 90 * math.sin(math.pi * k / 40), 110 - 220 * k / 40) for k in range(1, 40)]
        f.poly(pts, fill=outer, color="#8d6e63")
        ins = [P(ox + 52 * math.sin(math.pi * k / 40), -80 + 160 * k / 40) for k in range(41)]
        ins += [P(ox - 52 * math.sin(math.pi * k / 40), 80 - 160 * k / 40) for k in range(1, 40)]
        f.poly(ins, fill=inner, color=inner)
        f.seg(P(ox, -130), P(ox, 105), color="#8d6e63", w=1.6)
        f.label(P(ox, -152), title, size=12, bold=True); f.label(P(ox, -168), sub, size=11, color=GREY)
    leaf(0, "#fffde7", "#43a047", "before: green middle, white edge", "(trace the green part)")
    flow(f, P(110, 0), P(170, 0)); f.label(P(140, 16), "boil, alcohol,", size=10); f.label(P(140, -24), "then iodine", size=10)
    leaf(280, "#d7ccc8", "#1a237e", "after: blue-black only where it was green", "brown where it was white: no starch")
    return f


@fig
def stomata():
    """Open stoma: guard cells swollen with water bow apart. Closed: they lose water, go limp and the pore shuts."""
    f = Fig("stomata")
    for ox, gap, fill, title, sub in ((0, 14, "#a5d6a7", "open", "guard cells take in water and swell"),
                                     (220, 2, "#dcedc8", "closed", "guard cells lose water and shrink")):
        for s in (-1, 1):
            pts = [P(ox + s * (gap + 24 * math.sin(math.pi * k / 30)), -60 + 120 * k / 30) for k in range(31)]
            pts += [P(ox + s * (gap / 2 + 2), 60 - 120 * k / 30) for k in range(1, 30)]
            if gap < 5:
                pts = [P(ox + s * (2 + 20 * math.sin(math.pi * k / 30)), -60 + 120 * k / 30) for k in range(31)] + [P(ox + s * 2, 60 - 120 * k / 30) for k in range(1, 30)]
            f.poly(pts, fill=fill, color=CHL)
            for j in range(3): f.dot(P(ox + s * (gap + 10), -24 + j * 24), color=CHL)
        f.label(P(ox, -86), title, size=13, bold=True); f.label(P(ox, -102), sub, size=11, color=GREY)
    pointer(f, P(0, 40), "pore", "L", 30, 70)
    return f


@fig
def bell_jars():
    """Two de-starched plants under sealed bell jars in sunlight; one jar also has potassium hydroxide, which soaks up CO2."""
    f = Fig("bell_jars")
    for ox, koh, lab in ((0, True, "with potassium hydroxide"), (240, False, "without")):
        rect(f, ox - 90, -10, ox + 90, 0, fill="#eceff1", color=GREY)        # glass plate
        f.poly([P(ox - 26, 0), P(ox + 26, 0), P(ox + 20, 40), P(ox - 20, 40)], fill="#a1887f")   # pot
        f.seg(P(ox, 40), P(ox, 110), color=CHL, w=3)
        for y, s in ((60, 1), (80, -1), (100, 1)):
            blob(f, P(ox + s * 18, y), 16, 7, "#81c784", color=CHL, rot=s * 20)
        pts = [P(ox - 70, 0), P(ox - 70, 120)] + [along(P(ox, 120), 180 - 180 * k / 20, 70) for k in range(21)] + [P(ox + 70, 0)]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=GLASS, w=2.4)
        f.seg(P(ox - 76, 0), P(ox - 64, 0), color="#ffb300", w=5); f.seg(P(ox + 64, 0), P(ox + 76, 0), color="#ffb300", w=5)
        if koh:
            f.poly([P(ox + 34, 0), P(ox + 60, 0), P(ox + 56, 10), P(ox + 38, 10)], fill="#e1f5fe", color=BLUE)
            pointer(f, P(ox + 47, 8), "watch-glass of potassium hydroxide", "R", -24, 24, size=10)
        f.label(P(ox, -50), lab, size=12, bold=True)
    pointer(f, P(240 + 70, 0), "vaseline seal", "R", 40, 24, size=10)
    f.label(P(120, -70), "after 2 hours in sunlight, test one leaf from each for starch", size=11, color=GREY)
    return f


@fig
def amoeba():
    """Amoeba surrounds a food particle with finger-like extensions, which close into a food vacuole; food is digested and
    diffuses into the cytoplasm; the undigested rest is thrown out at the surface."""
    f = Fig("amoeba")
    steps = [("1. reaches out round the food", 0), ("2. food vacuole forms", 1), ("3. digested food diffuses out;", 2)]
    for k, (t, s) in enumerate(steps):
        ox = k * 210
        pts = []
        for j in range(60):
            a = 360 * j / 60
            r = 50 + 8 * math.sin(math.radians(a * 3))
            if s == 0 and (abs(((a - 0 + 180) % 360) - 180) < 40):
                r += 26 * math.cos(math.radians((a - 0) * 2.2))
            pts.append(along(P(ox, 0), a, r))
        f.poly(pts, fill="#fff8e1", color="#8d6e63")
        blob(f, P(ox - 10, -6), 10, 8, "#90a4ae", color=INK)         # nucleus
        if s == 0:
            blob(f, P(ox + 70, 0), 9, 9, "#66bb6a", color=CHL)
        if s == 1:
            f.circle(P(ox + 22, 10), 14, color=INK, w=1.4); blob(f, P(ox + 22, 10), 8, 8, "#66bb6a", color=CHL)
        if s == 2:
            f.circle(P(ox + 22, 10), 14, color=INK, w=1.4); blob(f, P(ox + 22, 10), 4, 4, "#66bb6a", color=CHL)
            for a in (30, 90, 150, 210): f.dot(along(P(ox + 22, 10), a, 22), color=GREEN)
            blob(f, P(ox + 66, -20), 5, 5, "#8d6e63", color=INK); flow(f, P(ox + 50, -14), P(ox + 62, -18), color=GREY, w=1.4)
        f.label(P(ox, -80), t, size=11, bold=True)
    f.label(P(420, -96), "the undigested rest is thrown out", size=11, bold=True)
    pointer(f, P(-10, -6), "nucleus", "L", 0, 60, size=10)
    return f


# ---------------------------------------------------------------- 5.2 nutrition in humans

DIGESTION = [
    ("mouth", "teeth crush; saliva wets; salivary amylase: starch → sugar", "#fff3e0"),
    ("oesophagus (food pipe)", "peristalsis pushes food down", "#ffffff"),
    ("stomach", "gastric glands: HCl, pepsin (proteins), mucus", "#ffe0b2"),
    ("small intestine", "bile (liver) + pancreatic juice + intestinal juice;", "#ffccbc"),
    ("large intestine", "water absorbed", "#d7ccc8"),
    ("anus", "waste out (anal sphincter)", "#ffffff"),
]

@fig
def digestion():
    """The alimentary canal as one tube, top to bottom, with what happens in each part; liver and pancreas pour into the
    small intestine."""
    f = Fig("digestion")
    y = 0
    ys = {}
    for k, (part, what, fill) in enumerate(DIGESTION):
        box(f, P(0, y), part, w=190, h=34, fill=fill, size=12)
        f.label(P(110, y - 4), what, anchor="start", size=11)
        ys[part] = y
        if k < len(DIGESTION) - 1: flow(f, P(0, y - 17), P(0, y - 51))
        y -= 68
    yi = ys["small intestine"]
    f.label(P(110, yi - 18), "complete digestion; villi absorb", anchor="start", size=11)
    box(f, P(-240, yi + 44), "liver → bile", w=130, h=28, fill="#f3e5f5", size=11)
    box(f, P(-240, yi - 4), "pancreas → trypsin, lipase", w=180, h=28, fill="#f3e5f5", size=11)
    flow(f, P(-175, yi + 36), P(-96, yi + 6), color=PURPLE); flow(f, P(-150, yi - 4), P(-96, yi - 4), color=PURPLE)
    f.label(P(-240, yi + 76), "juices poured in", size=11, color=PURPLE, bold=True)
    assert len(DIGESTION) == 6 and ys["stomach"] > ys["small intestine"] > ys["large intestine"]
    return f


@fig
def villi():
    """Why folds help: the same 200-wide strip of lining with finger-like villi has a far longer surface to absorb through."""
    f = Fig("villi")
    W = 200
    f.seg(P(0, 0), P(W, 0), color="#c62828", w=3)
    f.label(P(W / 2, -24), f"flat: surface length {W}", size=11, bold=True)
    ox = 280
    pts = [P(ox, 0)]
    n, h, w = 8, 70, 25
    for k in range(n):
        x = ox + k * w
        pts += [P(x + 2, 0), P(x + 2, h - 8)] + [along(P(x + w / 2, h - 8), 180 - 180 * j / 8, w / 2 - 2) for j in range(9)] + [P(x + w - 2, 0)]
    pts.append(P(ox + W, 0))
    L = sum(dist(a, b) for a, b in zip(pts, pts[1:]))
    assert L > 5 * W, L
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color="#c62828", w=3)
    for k in range(n):
        x = ox + k * w + w / 2
        f.seg(P(x - 4, 4), P(x - 4, h - 14), color=OXY, w=1.2); f.seg(P(x + 4, 4), P(x + 4, h - 14), color=DEOXY, w=1.2)
    f.label(P(ox + W / 2, -24), f"with villi: about {round(L, -1):.0f}, over {int(L // W)}× as much", size=11, bold=True)
    pointer(f, P(ox + W - w / 2, h), "villus (blood vessels inside)", "R", 0, 30, size=11)
    return f


@fig
def saliva_test():
    """Starch solution with saliva (A) and without (B), left 20-30 minutes, then iodine: only B turns blue-black."""
    f = Fig("saliva_test")
    for x, fill, top, bot in ((0, "#fff59d", "A: starch + saliva", "stays yellow-brown: no starch left"),
                              (200, "#283593", "B: starch only", "turns blue-black: starch still there")):
        tube(f, x, 0, h=120, fill=fill, level=0.5)
        f.label(P(x, 140), top, size=12, bold=True)
        f.label(P(x, -24), bot, size=11)
    f.label(P(100, -46), "after 20–30 minutes, add a few drops of iodine to each", size=11, color=GREY)
    return f


# ---------------------------------------------------------------- 5.3 respiration

@fig
def limewater_breath():
    """Breathing out into lime water turns it milky fast; pumping room air through takes much longer."""
    f = Fig("limewater_breath")
    tube(f, 0, 0, h=130, fill="#eceff1", level=0.5)
    f.seg(P(0, 20), P(0, 170), color=GLASS, w=3)
    for k in range(5): f.circle(P(-5 + 10 * (k % 2), 26 + k * 8), 2.5, color=GREY, w=1)
    f.label(P(0, 186), "breathe out through a tube", size=11, bold=True)
    f.label(P(0, -24), "milky quickly", size=12, bold=True); f.label(P(0, -40), "much CO₂ in breathed-out air", size=11, color=GREY)
    tube(f, 240, 0, h=130, fill="#f5fbff", level=0.5)
    f.seg(P(240, 20), P(240, 160), color=GLASS, w=3); f.seg(P(240, 160), P(300, 160), color=GLASS, w=3)
    rect(f, 300, 150, 380, 170, fill="#fafafa", color=GREY); f.seg(P(380, 160), P(410, 160), color=INK, w=3)
    for k in range(5): f.circle(P(235 + 10 * (k % 2), 26 + k * 8), 2.5, color=GREY, w=1)
    f.label(P(340, 186), "syringe pushes room air", size=11, bold=True)
    f.label(P(240, -24), "milky only slowly", size=12, bold=True); f.label(P(240, -40), "little CO₂ in room air", size=11, color=GREY)
    return f


@fig
def yeast():
    """Sugar solution with yeast in a corked tube; its gas, led through a bent tube into lime water, turns it milky."""
    f = Fig("yeast")
    tube(f, 0, 0, h=130, fill="#fff8e1", level=0.55)
    for k in range(6): f.dot(P(-8 + 6 * (k % 3), 14 + k * 8), color="#8d6e63")
    f.poly([P(-17, 120), P(17, 120), P(15, 138), P(-15, 138)], fill="#8d6e63", color=INK)
    f.seg(P(0, 138), P(0, 165), color=GLASS, w=3); f.seg(P(0, 165), P(150, 165), color=GLASS, w=3); f.seg(P(150, 165), P(150, 22), color=GLASS, w=3)
    tube(f, 150, 0, h=130, fill="#eceff1", level=0.55)
    for k in range(6): f.circle(P(144 + 10 * (k % 2), 30 + k * 7), 2.5, color=GREY, w=1)
    f.label(P(0, -24), "sugar solution + yeast", size=11, bold=True); f.label(P(0, -40), "(fruit juice works too)", size=11, color=GREY)
    f.label(P(150, -24), "lime water turns milky", size=11, bold=True); f.label(P(150, -40), "the yeast gives off CO₂", size=11, color=GREY)
    return f


PATHS = [  # (where, condition, products, carbons in products per pyruvate, colour)
    ("yeast", "no oxygen", "ethanol (2C) + CO₂ (1C) + energy", 2 + 1, ORANGE),
    ("our muscle cells", "too little oxygen", "lactic acid (3C) + energy", 3, RED),
    ("mitochondria", "oxygen present", "3CO₂ + water + much more energy", 3, GREEN),
]

@fig
def glucose_paths():
    """Glucose (6 carbons) is split in the cytoplasm into pyruvate (3 carbons); what happens next depends on oxygen."""
    eq = "C6H12O6 + 6O2 -> 6CO2 + 6H2O"
    assert balanced(eq)
    assert atoms("C6H12O6")["C"] == 2 * 3
    f = Fig("glucose_paths")
    box(f, P(0, 0), "glucose (6 carbons)", w=190, h=32, fill="#fff3e0", size=12)
    flow(f, P(0, -16), P(0, -60)); f.label(P(8, -42), "in the cytoplasm", anchor="start", size=11, color=GREY)
    box(f, P(0, -78), "pyruvate (3 carbons) + energy", w=250, h=32, fill="#fff3e0", size=12)
    for k, (where, cond, prod, c, col) in enumerate(PATHS):
        assert c == 3, where
        x = (k - 1) * 290
        flow(f, P(0, -94), P(x, -150), color=col)
        f.label(P(x, -170), f"{cond} ({where})", size=11, bold=True, color=col)
        box(f, P(x, -200), prod, w=270, h=32, size=11)
    f.label(P(-290, -232), "anaerobic: fermentation", size=11, color=GREY)
    f.label(P(0, -232), "anaerobic: causes cramps", size=11, color=GREY)
    f.label(P(290, -232), "aerobic respiration", size=11, color=GREY)
    return f


def airway(f, p, a, L, depth, out):
    q = along(p, a, L)
    f.seg(p, q, color="#ad1457", w=max(1.0, depth * 1.1))
    if depth == 0:
        out.append(q); f.circle(q, 4, color="#ad1457", w=1.2); return
    for s in (-1, 1): airway(f, q, a + s * 32, L * 0.72, depth - 1, out)


@fig
def lungs():
    """Nostrils → throat → windpipe with cartilage rings → two bronchi → smaller and smaller tubes → alveoli; the diaphragm
    below. Inset: one alveolus wrapped in a capillary, O2 into the blood and CO2 out."""
    f = Fig("lungs")
    f.seg(P(0, 200), P(0, 110), color="#ad1457", w=5)
    for y in range(120, 196, 12): f.seg(P(-8, y), P(8, y), color=GREY, w=2)
    ends = []
    for s in (-1, 1):
        lobe = ellipse(P(s * 80, 30), 70, 110)
        f.poly(lobe, fill="#fce4ec", color="#ad1457")
        f.seg(P(0, 110), P(s * 50, 80), color="#ad1457", w=4)
        airway(f, P(s * 50, 80), 270 + s * 25, 40, 4, ends)
    assert len(ends) == 32
    pts = [P(-170 + 340 * k / 30, -100 + 20 * math.sin(math.pi * k / 30)) for k in range(31)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color="#6d4c41", w=4)
    pointer(f, P(-8, 160), "windpipe (trachea): rings of cartilage keep it open", "L", 40, 100, size=10)
    pointer(f, P(-30, 92), "bronchus", "L", 0, 150, size=10)
    pointer(f, P(-150, 30), "lung", "L", 0, 40, size=10)
    pointer(f, P(-150, -84), "diaphragm", "L", 0, 40, size=10)
    pointer(f, ends[-1], "alveoli (air sacs)", "R", -10, 60, size=10)
    # inset alveolus
    c = P(330, 60)
    f.circle(c, 46, color="#ad1457", w=2)
    f.carc(c, 54, 200, 340, color=DEOXY, w=4); f.carc(c, 54, 20, 160, color=OXY, w=4)
    flow(f, along(c, 90, 20), along(c, 90, 50), color=OXY, w=1.6); f.label(add(c, (0, 72)), "O₂ into the blood", size=10, bold=True, color=OXY)
    flow(f, along(c, 270, 50), along(c, 270, 20), color=DEOXY, w=1.6); f.label(add(c, (0, -76)), "CO₂ out of the blood", size=10, bold=True, color=DEOXY)
    f.label(add(c, (0, -4)), "alveolus", size=11, bold=True)
    f.label(add(c, (0, 110)), "one alveolus, wrapped in capillaries", size=11, color=GREY)
    return f


# ---------------------------------------------------------------- 5.4 transport

FLOW = ["body", "right atrium", "right ventricle", "lungs", "left atrium", "left ventricle", "body"]
OXYGENATED = {"lungs→left atrium", "left atrium→left ventricle", "left ventricle→body"}

@fig
def heart():
    """The heart as four chambers, seen from the front (so the heart's right side is on the viewer's left). Ventricle walls
    are drawn thicker than atrium walls; arrows follow FLOW; red = oxygen-rich, blue = oxygen-poor."""
    f = Fig("heart")
    wall = {"atrium": 3, "ventricle": 9}
    assert wall["ventricle"] > wall["atrium"]
    ch = {"right atrium": (-110, 40, -10, 120), "right ventricle": (-110, -100, -10, 30),
          "left atrium": (10, 40, 110, 120), "left ventricle": (10, -100, 110, 30)}
    for name, (x0, y0, x1, y1) in ch.items():
        fill = "#ffcdd2" if name.startswith("left") else "#bbdefb"
        f.poly(rrect(x0, y0, x1, y1, r=14), fill=fill, color="#5d4037")
        w = wall["ventricle" if "ventricle" in name else "atrium"]
        for k in range(w // 3):
            f.poly(rrect(x0 + 3 * k, y0 + 3 * k, x1 - 3 * k, y1 - 3 * k, r=max(4, 14 - 3 * k)), fill=fill, color="#8d6e63")
        f.label(P((x0 + x1) / 2, (y0 + y1) / 2 - 4), name, size=11, bold=True)
    for x in (-60, 60):   # valves between atrium and ventricle
        f.seg(P(x - 20, 35), P(x - 4, 26), color=INK, w=2); f.seg(P(x + 20, 35), P(x + 4, 26), color=INK, w=2)
    pointer(f, P(80, 30), "valve: stops backflow", "R", -10, 60, size=10)
    col = lambda a, b: OXY if f"{a}→{b}" in OXYGENATED else DEOXY
    flow(f, P(-200, 140), P(-112, 100), color=col("body", "right atrium")); f.label(P(-210, 156), "from the body (vena cava)", size=10, color=DEOXY, bold=True)
    flow(f, P(-60, 40), P(-60, 10), color=col("right atrium", "right ventricle"))
    f.seg(P(-30, -60), P(0, -60), color=DEOXY, w=2); flow(f, P(0, -60), P(0, 170), color=col("right ventricle", "lungs")); f.label(P(0, 186), "to the lungs (pulmonary artery)", size=10, color=DEOXY, bold=True)
    flow(f, P(200, 140), P(112, 100), color=col("lungs", "left atrium")); f.label(P(200, 156), "from the lungs (pulmonary vein)", size=10, color=OXY, bold=True)
    flow(f, P(60, 40), P(60, 10), color=col("left atrium", "left ventricle"))
    flow(f, P(80, -60), P(150, -150), color=col("left ventricle", "body")); f.label(P(170, -166), "to the body (aorta)", size=10, color=OXY, bold=True)
    for a, b in zip(FLOW, FLOW[1:]):
        assert (col(a, b) == OXY) == (a in ("lungs", "left atrium", "left ventricle")), (a, b)
    f.label(P(0, -190), "thick walls: ventricles pump out; thin walls: atria collect", size=11, color=GREY)
    return f


@fig
def circulation():
    """Fish: two-chambered heart, blood goes heart → gills → body → heart (through the heart once per round).
    Humans: blood passes through the heart twice per round: heart → lungs → heart → body → heart."""
    f = Fig("circulation")
    def loop(cx, cy, w, h, col, lab):
        pts = rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, r=30)
        for a, b in zip(pts, pts[1:] + pts[:1]): f.seg(a, b, color=col, w=3)
        f.label(P(cx, cy + h / 2 + 10), lab, size=11, bold=True)
    # fish
    loop(0, 0, 120, 220, GREY, "")
    box(f, P(0, 110), "gills: blood gets O₂", w=150, h=28, fill="#e3f2fd", size=11)
    box(f, P(0, -110), "body: blood gives O₂", w=150, h=28, fill="#fff3e0", size=11)
    box(f, P(60, 0), "heart (2 chambers)", w=130, h=28, fill="#ffcdd2", size=11)
    flow(f, P(-60, 30), P(-60, -30), color=OXY); flow(f, P(60, 40), P(60, 90), color=DEOXY); flow(f, P(60, -90), P(60, -40), color=DEOXY)
    f.label(P(0, -150), "fish: through the heart ONCE per round", size=12, bold=True)
    # human
    ox = 340
    order = []
    loop(ox, 70, 160, 120, GREY, "")
    loop(ox, -70, 160, 120, GREY, "")
    box(f, P(ox, 132), "lungs: blood gets O₂", w=160, h=28, fill="#e3f2fd", size=11); order.append("lungs")
    box(f, P(ox, 0), "heart (4 chambers)", w=140, h=30, fill="#ffcdd2", size=11)
    box(f, P(ox, -132), "body: blood gives O₂", w=160, h=28, fill="#fff3e0", size=11); order.append("body")
    flow(f, P(ox + 80, 100), P(ox + 80, 30), color=OXY); flow(f, P(ox - 80, 30), P(ox - 80, 100), color=DEOXY)
    flow(f, P(ox + 80, -30), P(ox + 80, -100), color=OXY); flow(f, P(ox - 80, -100), P(ox - 80, -30), color=DEOXY)
    f.label(P(ox + 92, 4), "heart's left side:", anchor="start", size=10, color=OXY); f.label(P(ox + 92, -10), "oxygen-rich", anchor="start", size=10, color=OXY)
    f.label(P(ox - 92, 4), "heart's right side:", anchor="end", size=10, color=DEOXY); f.label(P(ox - 92, -10), "oxygen-poor", anchor="end", size=10, color=DEOXY)
    assert FLOW.index("lungs") < FLOW.index("body", 1) and FLOW.count("body") == 2   # heart twice per round
    f.label(P(ox, -170), "humans: through the heart TWICE per round", size=12, bold=True)
    f.label(P(ox, -186), "(red: oxygen-rich, blue: oxygen-poor; the halves never mix)", size=10, color=GREY)
    return f


@fig
def vessels():
    """Cross-sections: artery (thick muscular elastic wall), vein (thin wall, wide space, valve), capillary (one cell thick)."""
    f = Fig("vessels")
    walls = {"artery": 16, "vein": 6, "capillary": 2}
    assert walls["artery"] > walls["vein"] > walls["capillary"]
    for k, (name, w, R, lumen_fill, sub) in enumerate((("artery", 16, 50, "#ffcdd2", "thick, elastic wall: high pressure"),
                                                       ("vein", 6, 50, "#bbdefb", "thin wall, valves: blood only one way"),
                                                       ("capillary", 2, 16, "#ffebee", "wall one cell thick: exchange"))):
        ox = k * 190
        f.poly(ellipse(P(ox, 0), R, R if name != "vein" else R * 0.7), fill="#e57373" if name == "artery" else "#90a4ae", color=INK)
        f.poly(ellipse(P(ox, 0), R - w, (R if name != "vein" else R * 0.7) - w), fill=lumen_fill, color=INK)
        if name == "vein":
            f.seg(P(ox - 40, -10), P(ox - 4, 8), color=INK, w=2); f.seg(P(ox + 40, -10), P(ox + 4, 8), color=INK, w=2)
        f.label(P(ox, -66), name, size=13, bold=True); f.label(P(ox, -82), sub, size=10, color=GREY)
    return f


@fig
def transpiration():
    """Water climbs a tree: pulled up by evaporation from the leaves (transpiration pull, the main force by day) and pushed
    from the roots (root pressure, which matters most at night)."""
    f = Fig("transpiration")
    f.poly([P(-14, 0), P(14, 0), P(10, 200), P(-10, 200)], fill="#a1887f", color="#5d4037")
    f.poly(ellipse(P(0, 250), 120, 70), fill="#a5d6a7", color=CHL)
    for a in (-60, -30, 0, 30, 60): f.seg(P(0, 0), along(P(0, 0), 270 + a, 70), color="#5d4037", w=2)
    f.seg(P(-200, 0), P(200, 0), color="#6d4c41", w=2)
    flow(f, P(0, 10), P(0, 190), color=BLUE, w=3)
    for x in (-80, -20, 40, 100): flow(f, P(x, 300), P(x + 10, 350), color=GREY, w=1.6)
    f.label(P(0, 372), "water vapour lost through stomata", size=11, bold=True, color=GREY)
    f.label(P(30, 100), "water + minerals up the xylem", anchor="start", size=11, bold=True, color=BLUE)
    f.label(P(140, 250), "evaporation from leaves sucks water up:", anchor="start", size=11)
    f.label(P(140, 236), "transpiration pull (main force by day)", anchor="start", size=11, bold=True)
    for x in (-100, 100): flow(f, P(x * 1.5, -60), P(x * 0.5, -40), color=BLUE, w=1.6)
    f.label(P(0, -90), "root cells take in ions; water follows into the root:", size=11)
    f.label(P(0, -104), "root pressure (matters most at night)", size=11, bold=True)
    return f


@fig
def plant_stick():
    """A potted plant and a stick of the same height, both bagged in plastic, soil covered: only the plant's bag mists up."""
    f = Fig("plant_stick")
    for ox, plant in ((0, True), (220, False)):
        f.poly([P(ox - 36, 0), P(ox + 36, 0), P(ox + 28, 50), P(ox - 28, 50)], fill="#a1887f")
        f.seg(P(ox - 32, 50), P(ox + 32, 50), color="#455a64", w=4)       # plastic over soil
        if plant:
            f.seg(P(ox, 50), P(ox, 150), color=CHL, w=3)
            for y, s in ((80, 1), (105, -1), (130, 1)): blob(f, P(ox + s * 20, y), 18, 8, "#81c784", color=CHL, rot=s * 20)
            for k in range(10): f.circle(along(P(ox, 110), k * 36, 62), 3, color=BLUE, w=1.4)
        else:
            f.seg(P(ox, 50), P(ox, 150), color="#8d6e63", w=5)
        pts = [P(ox - 70, 10)] + [along(P(ox, 110), 180 - 180 * k / 20, 70) for k in range(21)] + [P(ox + 70, 10)]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=GLASS, w=2, dash="6,4")
    f.label(P(0, -24), "plant: drops of water inside the bag", size=11, bold=True)
    f.label(P(220, -24), "stick: bag stays dry", size=11, bold=True)
    f.label(P(110, -42), "the soil is covered, so the water came out of the plant's leaves", size=11, color=GREY)
    return f


# ---------------------------------------------------------------- 5.5 excretion

@fig
def excretory():
    """Two kidneys either side of the backbone → ureters → urinary bladder → urethra."""
    f = Fig("excretory")
    rect(f, -8, -40, 8, 200, fill="#eceff1", color=GREY)
    for s in (-1, 1):
        pts = [along(P(s * 70, 140), a, 1) for a in range(0)]
        f.poly(ellipse(P(s * 62, 140), 26, 44, rot=s * -10), fill="#a1887f", color="#4e342e")
        f.seg(P(s * 44, 120), P(s * 22, 10), color="#f9a825", w=3)
        f.seg(P(s * 80, 150), P(s * 140, 150), color=OXY, w=3)
        f.seg(P(s * 80, 130), P(s * 140, 130), color=DEOXY, w=3)
    f.poly(ellipse(P(0, -10), 34, 26), fill="#fff59d", color="#f9a825")
    f.seg(P(0, -36), P(0, -80), color="#f9a825", w=4)
    pointer(f, P(-62, 140), "kidney: filters blood", "L", 30, 120, size=11)
    pointer(f, P(-34, 70), "ureter", "L", 0, 130, size=11)
    pointer(f, P(-30, -10), "urinary bladder: stores urine", "L", -20, 140, size=11)
    pointer(f, P(0, -70), "urethra", "R", 0, 60, size=11)
    pointer(f, P(120, 150), "artery brings blood in", "R", 14, 30, size=10)
    pointer(f, P(120, 130), "vein takes cleaned blood out", "R", -14, 30, size=10)
    return f


@fig
def nephron():
    """Glomerulus (a knot of thin capillaries) inside Bowman's capsule → coiled tubule (with a long loop), where useful
    things are taken back into the blood → collecting duct → ureter."""
    filtrate, urine = 180, 1.5
    back = 1 - urine / filtrate
    assert back > 0.98
    f = Fig("nephron")
    c = P(0, 0)
    f.carc(c, 40, 60, 360 + 0, color="#4e342e", w=3)                  # cup, open at the top right
    for k in range(5): f.circle(add(c, (14 * math.cos(k * 1.26), 12 * math.sin(k * 1.26))), 10, color=OXY, w=2)
    f.seg(P(-20, 80), P(-4, 14), color=OXY, w=3); f.seg(P(30, 80), P(10, 14), color=OXY, w=3)
    tub = [P(40, 0)] + [P(40 + 6 * k, 14 * math.sin(k * 0.8)) for k in range(1, 16)]        # first coil
    x = tub[-1][0]
    tub += [P(x + 10, -20), P(x + 10, -170), P(x + 40, -170), P(x + 40, -20)]               # the long loop
    x += 40
    tub += [P(x + 6 * k, -20 + 14 * math.sin(k * 0.8)) for k in range(1, 16)] + [P(x + 100, -20)]
    for a, b in zip(tub, tub[1:]): f.seg(a, b, color="#f9a825", w=4)
    duct = tub[-1][0]
    f.seg(P(duct, 60), P(duct, -230), color="#f9a825", w=7)
    flow(f, P(duct, -200), P(duct, -240), color="#f9a825", w=3)
    for p0 in (tub[8], tub[19], tub[30]):
        flow(f, p0, add(p0, (0, 40 if p0 is not tub[19] else 0)), color=GREEN, w=1.4) if p0 is not tub[19] else None
    pointer(f, P(-40, 0), "Bowman's capsule: cup that collects the filtrate", "L", 0, 40, size=10)
    pointer(f, P(-20, 80), "glomerulus: knot of capillaries, blood filtered", "L", 20, 40, size=10)
    for k, t in enumerate(("along the tubule (green arrows):", "glucose, amino acids, salts and", "most water go back into the blood")):
        f.label(P((tub[19][0] + duct) / 2 - 14, -80 - 14 * k), t, size=10, bold=(k == 0))
    pointer(f, P(duct, -170), "collecting duct → ureter (urine)", "R", 0, 30, size=10)
    f.label(P(40, -270), f"filtered each day: about {filtrate} L; urine: only 1–2 L", size=11, bold=True)
    f.label(P(40, -286), f"so over {int(back * 100)} % of the filtrate is taken back into the blood", size=11, color=GREY)
    return f


@fig
def dialysis():
    """Artificial kidney: the patient's blood runs through tubes with a semi-permeable lining in a tank of dialysing fluid;
    wastes diffuse out; the cleaned blood goes back. No reabsorption."""
    f = Fig("dialysis")
    rect(f, 0, 0, 300, 120, fill="#e1f5fe", color=GLASS)
    ys = [100, 60, 20]
    pts = [P(-60, ys[0])]
    for k, y in enumerate(ys):
        xa, xb = (20, 280) if k % 2 == 0 else (280, 20)
        if k: pts.append(P(xa, y))
        pts.append(P(xb, y))
    pts.append(P(360, ys[-1]))
    for k in range(len(pts) - 1):
        a, b = pts[k], pts[k + 1]
        if k and a[0] == b[0]:   # vertical turn at the tank ends
            f.seg(a, b, color=OXY, w=4)
        else:
            f.seg(a, b, color=OXY, w=4)
    for y in ys:
        for x in (90, 190):
            flow(f, P(x, y - 3), P(x, y - 11), color="#6d4c41", w=1.2)
    f.label(P(-60, 116), "blood from the patient", size=11, bold=True, color=OXY)
    f.label(P(360, 38), "cleaned blood back", size=11, bold=True, color=OXY)
    f.label(P(150, -20), "tank of dialysing fluid: like blood but with no nitrogen wastes", size=11)
    f.label(P(150, -36), "wastes (urea) diffuse out through the tube lining", size=11, color="#6d4c41", bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        with open(os.path.join(OUT, f.name + ".svg"), "w") as fh:
            fh.write(f.svg())
    print(f"{len(FIGS)} figures written")
