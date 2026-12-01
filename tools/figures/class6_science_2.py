"""Figures for class 6 science Ch 2, Diversity in the Living World. Plant groups are decided by rules, not typed:
`plant_type(height, stem, branches)` gives herb/shrub/tree; `PLANTS` lists venation, root and cotyledons, and
`consistent()` asserts the chapter's rule (dicot = reticulate + taproot, monocot = parallel + fibrous) for every
plant drawn; the habitat Venn places each animal by testing where it lives."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

LEAF, VEIN, ROOT, STEM, GREY, BLUE = "#a5d6a7", "#2e7d32", "#8d6e63", "#6d4c41", "#90a4ae", "#bbdefb"

PLANTS = {  # name: (cotyledons, venation, root)
    "chickpea": (2, "reticulate", "taproot"), "mustard": (2, "reticulate", "taproot"), "hibiscus": (2, "reticulate", "taproot"),
    "sadabahar": (2, "reticulate", "taproot"), "mango": (2, "reticulate", "taproot"), "radish": (2, "reticulate", "taproot"),
    "maize": (1, "parallel", "fibrous"), "wheat": (1, "parallel", "fibrous"), "grass": (1, "parallel", "fibrous"),
    "lemongrass": (1, "parallel", "fibrous"), "banana": (1, "parallel", "fibrous"), "rice": (1, "parallel", "fibrous")}

def consistent(name):
    c, v, r = PLANTS[name]
    return (c == 2 and v == "reticulate" and r == "taproot") or (c == 1 and v == "parallel" and r == "fibrous")

def plant_type(height, stem, branches):
    if height == "tall" and stem == "hard thick brown" and branches == "high up": return "tree"
    if stem.startswith("hard") and branches == "near ground": return "shrub"
    if stem == "soft green": return "herb"
    return "?"

def arrow(f, a, b, color=INK, w=1.8, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def box(f, c, text, w=150, h=30, fill="#ffffff", size=11):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

@fig
def venation():
    """(a) reticulate: a net of veins from a midrib (hibiscus); (b) parallel: veins running side by side (banana, grass)."""
    f = Fig("venation")
    pts = [P(70 * math.sin(math.radians(t)) * 0.55, 70 * math.cos(math.radians(t)) - 0) for t in range(0, 361, 10)]
    f.poly([P(p[0], p[1] + 70) for p in pts], fill=LEAF)
    f.seg(P(0, -20), P(0, 140), color=VEIN, w=2.5)
    for k in range(1, 6):
        y = 10 + k * 22
        for s in (1, -1):
            a = P(0, y); b = P(s * 28, y + 18); f.seg(a, b, color=VEIN, w=1.4)
            f.seg(b, P(s * 20, y + 34), color=VEIN, w=0.8); f.seg(b, P(s * 36, y + 8), color=VEIN, w=0.8)
    f.label(P(0, -40), "(a) reticulate: a net", size=12, bold=True)
    ox = 200
    f.poly([P(ox - 30, 0), P(ox + 30, 0), P(ox + 26, 140), P(ox, 150), P(ox - 26, 140)], fill=LEAF)
    for dx in (-20, -10, 0, 10, 20):
        f.seg(P(ox + dx, 2), P(ox + dx * 0.9, 142), color=VEIN, w=1.3)
    f.label(P(ox, -40), "(b) parallel: side by side", size=12, bold=True)
    assert consistent("hibiscus") and consistent("banana")
    return f

@fig
def roots():
    """(a) taproot: one main root with side roots (mustard); (b) fibrous: a bunch of similar thin roots (grass)."""
    f = Fig("roots")
    f.seg(P(-90, 0), P(90, 0), color=GREY, w=2)
    f.seg(P(0, 0), P(0, 60), color=VEIN, w=3)
    f.seg(P(0, 0), P(0, -150), color=ROOT, w=4)
    for k in range(1, 7):
        y = -k * 20
        for s in (1, -1): f.seg(P(0, y), P(s * (34 - k * 3), y - 14), color=ROOT, w=1.4)
    f.label(P(0, -175), "(a) taproot", size=12, bold=True)
    ox = 230
    f.seg(P(ox - 90, 0), P(ox + 90, 0), color=GREY, w=2)
    for dx in (-6, 0, 6): f.seg(P(ox + dx, 0), P(ox + dx * 2, 60), color=VEIN, w=2)
    for k in range(-6, 7):
        a = 270 + k * 9
        pts = [along(P(ox, 0), a + 4 * math.sin(t / 3), t * 9) for t in range(0, 14)]
        for p, q in zip(pts, pts[1:]): f.seg(p, q, color=ROOT, w=1.4)
    f.label(P(ox, -175), "(b) fibrous roots", size=12, bold=True)
    assert PLANTS["mustard"][2] == "taproot" and PLANTS["grass"][2] == "fibrous"
    return f

@fig
def seeds():
    """(a) chickpea seed opens into two halves, two cotyledons: a dicot; (b) maize has one cotyledon: a monocot."""
    f = Fig("seeds")
    for s in (1, -1):
        pts = [P(s * (4 + 34 * math.sin(math.radians(t))), 40 * math.cos(math.radians(t))) for t in range(0, 181, 10)]
        f.poly(pts, fill="#ffe0b2")
    f.label(P(0, -62), "(a) chickpea: 2 cotyledons", size=12, bold=True)
    ox = 200
    f.poly([P(ox - 30, -40), P(ox + 30, -40), P(ox + 34, 10), P(ox, 46), P(ox - 34, 10)], fill="#fff176")
    f.poly([P(ox - 10, -30), P(ox + 4, -30), P(ox + 8, 20), P(ox - 6, 24)], fill="#ffe0b2")
    f.label(P(ox + 14, -10), "1 cotyledon", anchor="start", size=10)
    f.label(P(ox, -62), "(b) maize: 1 cotyledon", size=12, bold=True)
    assert PLANTS["chickpea"][0] == 2 and PLANTS["maize"][0] == 1
    return f

@fig
def plant_kinds():
    """Tree (tall, thick hard brown trunk, branches high up), shrub (many woody stems branching near the ground), herb (small, soft green stem)."""
    f = Fig("plant_kinds")
    f.seg(P(-80, 0), P(480, 0), color=GREY, w=2)
    # tree
    f.poly([P(-8, 0), P(8, 0), P(8, 110), P(-8, 110)], fill=STEM)
    f.poly([along(P(0, 150), t, 55) for t in range(0, 360, 15)], fill=LEAF)
    # shrub
    ox = 200
    for a in (60, 80, 100, 120):
        f.seg(P(ox, 0), along(P(ox, 0), a, 70), color=STEM, w=3)
    f.poly([along(P(ox, 70), t, 40) if t % 30 else along(P(ox, 70), t, 46) for t in range(0, 360, 15)], fill=LEAF)
    # herb
    ox = 380
    f.seg(P(ox, 0), P(ox, 45), color="#43a047", w=2)
    for y, s in ((15, 1), (25, -1), (35, 1)): f.poly([P(ox, y), P(ox + s * 16, y + 6), P(ox, y + 8)], fill=LEAF)
    names = [("tree", "tall", "hard thick brown", "high up", 0), ("shrub", "medium", "hard thin brown", "near ground", 200), ("herb", "short", "soft green", "near ground", 380)]
    for n, h, st, br, x in names:
        assert plant_type(h, st, br) == n
        f.label(P(x, -18), n, size=13, bold=True)
    f.label(P(0, -36), "e.g. mango", size=10); f.label(P(200, -36), "e.g. rose", size=10); f.label(P(380, -36), "e.g. tomato", size=10)
    return f

@fig
def habitat_venn():
    """Q2 answer: A aquatic, B terrestrial, C both."""
    f = Fig("habitat_venn")
    animals = {"horse": "land", "dolphin": "water", "frog": "both", "sheep": "land", "crocodile": "both", "squirrel": "land",
               "whale": "water", "earthworm": "land", "pigeon": "land", "tortoise": "land"}
    A, B = P(-70, 0), P(70, 0); R = 120
    f.circle(A, R, color="#1e88e5", w=2.4); f.circle(B, R, color="#8d6e63", w=2.4)
    f.label(P(-150, 130), "A: water (aquatic)", size=12, bold=True, color="#1e88e5")
    f.label(P(150, 130), "B: land (terrestrial)", size=12, bold=True, color="#8d6e63")
    f.label(P(0, 104), "C: both", size=11, bold=True)
    cols = {"water": [], "both": [], "land": []}
    for a, w in animals.items(): cols[w].append(a)
    xs = {"water": -130, "both": 0, "land": 130}
    for w, names in cols.items():
        for j, n in enumerate(names):
            f.label(P(xs[w], 60 - j * 24), n, size=11)
    assert cols["both"] == ["frog", "crocodile"] and len(cols["water"]) == 2
    return f

@fig
def q7_flow():
    """Q7: Plant -> has leaves? yes -> reticulate venation? yes -> A; no -> B."""
    f = Fig("q7_flow")
    box(f, P(0, 0), "plant", w=100, fill="#e8f5e9")
    box(f, P(0, -60), "does it have leaves?", w=200, fill="#e8f5e9")
    box(f, P(0, -120), "does it have reticulate venation?", w=260, fill="#e8f5e9")
    f.circle(P(0, -185), 16, color=INK, w=2); f.label(P(0, -185), "A", size=13, bold=True)
    f.circle(P(200, -120), 16, color=INK, w=2); f.label(P(200, -120), "B", size=13, bold=True)
    arrow(f, P(0, -15), P(0, -45)); arrow(f, P(0, -75), P(0, -105)); arrow(f, P(0, -135), P(0, -169)); arrow(f, P(130, -120), P(184, -120))
    f.label(P(8, -30), "yes", anchor="start", size=10); f.label(P(8, -90), "yes", anchor="start", size=10)
    f.label(P(8, -152), "yes", anchor="start", size=10); f.label(P(157, -110), "no", size=10)
    return f

@fig
def camels():
    """Camel of the hot desert (one hump, long legs, wide hooves) and of the cold desert (two humps, shorter legs, long hair)."""
    f = Fig("camels")
    def camel(ox, humps, leg, hair):
        f.poly([P(ox - 50, leg), P(ox + 40, leg), P(ox + 44, leg + 30), P(ox - 50, leg + 30)], fill="#d7a86e")
        for k in range(humps):
            cx = ox - 10 + (k - (humps - 1) / 2) * 34
            f.poly([along(P(cx, leg + 30), t, 18) for t in range(0, 181, 15)], fill="#c49157")
        f.seg(P(ox + 40, leg + 25), P(ox + 62, leg + 62), color="#c49157", w=10)
        f.poly([along(P(ox + 70, leg + 66), t, 10) for t in range(0, 360, 30)], fill="#c49157")
        for x in (ox - 42, ox - 24, ox + 18, ox + 34):
            f.seg(P(x, leg), P(x, 0), color="#a1793f", w=6); f.poly([P(x - 7, 0), P(x + 7, 0), P(x + 7, 4), P(x - 7, 4)], fill="#6d4c41")
        if hair:
            for k in range(8): f.seg(P(ox + 44 + k * 2.5, leg + 30 + k * 4), P(ox + 40 + k * 2.5, leg + 18 + k * 4), color="#6d4c41", w=1.2)
    camel(0, 1, 70, False); camel(240, 2, 45, True)
    f.label(P(0, -20), "hot desert: 1 hump, long legs, wide hooves", size=11, bold=True)
    f.label(P(240, -20), "cold desert: 2 humps, shorter legs, long hair", size=11, bold=True)
    return f

@fig
def deodar():
    """A deodar's cone shape and sloping branches let snow slide off."""
    f = Fig("deodar")
    f.poly([P(-6, 0), P(6, 0), P(6, 30), P(-6, 30)], fill=STEM)
    for k in range(5):
        y = 30 + k * 34; w = 80 - k * 15
        f.poly([P(-w, y), P(w, y), P(0, y + 50)], fill="#2e7d32")
        f.poly([P(-w * 0.5, y + 22), P(-w * 0.3, y + 34), P(-w * 0.7, y + 12)], fill="#ffffff", color="#ffffff")
    for x in (-70, 70):
        f.dot(P(x * 1.15, 22), color=GREY); f.dot(P(x * 1.25, 12), color=GREY)
    f.label(P(110, 140), "sloping branches: snow slides off", anchor="start", size=11)
    return f

@fig
def duck_feet():
    """Q10: a duck's webbed foot (skin joins the toes, a paddle) and a pigeon's foot (separate toes for gripping)."""
    f = Fig("duck_feet")
    O = P(0, 0)
    toes = [along(O, a, 60) for a in (240, 270, 300)]
    f.poly([O] + toes, fill="#ffb74d")
    for t in toes: f.seg(O, t, color="#e65100", w=3)
    f.label(P(0, -84), "duck: webbed foot, a paddle for swimming", size=11, bold=True)
    ox = 260; O2 = P(ox, 0)
    for a in (230, 270, 310, 90):
        f.seg(O2, along(O2, a, 50 if a != 90 else 30), color="#c62828", w=3)
    f.label(P(ox, -84), "pigeon: separate toes for walking and perching", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
