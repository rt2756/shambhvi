"""Figures for class 3 World Around Us Ch 11, Making Things.
The pot-making flow is drawn from STEPS in order (and the shuffled quiz order is checked to be a
reordering of the same six steps). The two walls are built from brick rows, and the script checks that
in the stacked wall every vertical joint runs straight through all rows, while in the staggered wall no
joint lines up with the joint in the row just below. The pots-with-patterns row counts its patterned pots.
The house types and the safety gear are drawn from tables and labelled from the same tables."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

CLAY, BRICK, SAND, GREEN, BLUE, YELLOW = "#d7a574", "#e57373", "#ffe0b2", "#c8e6c9", "#bbdefb", "#fff59d"

def rect(f, x0, y0, x1, y1, fill="#ffffff", color=INK):
    box(f, x0, y0, x1 - x0, y1 - y0, fill=fill, color=color)

# ---------------------------------------------------------------- how a pot is made
STEPS = [
    ("Sieve", "take out stones,", "leaves and sand"),
    ("Soak", "mix the clay", "with water"),
    ("Knead", "pound and tread", "it like dough"),
    ("Shape", "spin it on", "the potter's wheel"),
    ("Dry", "leave the pots", "in the sun"),
    ("Bake", "fire them hot", "in the kiln"),
]
QUIZ_ORDER = ["Shape", "Dry", "Sieve", "Bake", "Knead", "Soak"]     # how the steps are listed in the question

@fig
def pot_steps():
    f = Fig("pot_steps")
    assert sorted(QUIZ_ORDER) == sorted(s[0] for s in STEPS) and QUIZ_ORDER != [s[0] for s in STEPS]
    W, H, gap = 150, 120, 40
    for i, (name, l1, l2) in enumerate(STEPS):
        row, col = divmod(i, 3)
        x = col * (W + gap) if row == 0 else (2 - col) * (W + gap)       # snake: left->right, then right->left
        y = -row * (H + 70)
        fill = "#ffccbc" if name == "Bake" else (YELLOW if name == "Dry" else SAND)
        rect(f, x, y - H, x + W, y, fill=fill)
        disc(f, P(x + 22, y - 22), 15, "#ffffff")
        f.text(P(x + 22, y - 27), str(i + 1), bold=True, size=16, color=GIVEN)
        f.text(P(x + W / 2 + 12, y - 30), name, bold=True, size=18)
        f.text(P(x + W / 2, y - 70), l1, size=14)
        f.text(P(x + W / 2, y - 90), l2, size=14)
        if i < len(STEPS) - 1:
            if i == 2:                          # down to the next row
                a, b = P(x + W / 2, y - H), P(x + W / 2, y - H - 70)
            elif row == 0:
                a, b = P(x + W, y - H / 2), P(x + W + gap, y - H / 2)
            else:
                a, b = P(x, y - H / 2), P(x - gap, y - H / 2)
            f.seg(a, b, w=2.4)
            d = dirto(a, b)
            f.seg(along(b, d + 150, 10), b, w=2.4); f.seg(along(b, d - 150, 10), b, w=2.4)
    return f

# ---------------------------------------------------------------- make a wall: stacked or staggered
BW, BH, ROWS, PER = 60, 26, 5, 4

def joints(row, staggered):
    """x positions of the vertical joints inside one row (not the two ends)."""
    off = BW / 2 if staggered and row % 2 else 0
    return {round(off + k * BW, 1) for k in range(PER + 1) if 0 < off + k * BW < PER * BW}   # half-bricks at the ends

def wall(f, x0, staggered, title, verdict):
    for r in range(ROWS):
        edges = sorted({0.0, PER * BW * 1.0} | joints(r, staggered))
        for a, b in zip(edges, edges[1:]):
            rect(f, x0 + a, r * BH, x0 + b, (r + 1) * BH, fill=BRICK)
    f.text(P(x0 + PER * BW / 2, ROWS * BH + 26), title, bold=True, size=16, color=GIVEN)
    f.text(P(x0 + PER * BW / 2, -24), verdict, size=14)
    # checks
    for r in range(ROWS - 1):
        same = joints(r, staggered) & joints(r + 1, staggered)
        if staggered: assert not same, r            # every joint is covered by the brick above
        else: assert same == joints(r, staggered)   # joints line up all the way up

@fig
def walls():
    f = Fig("walls")
    wall(f, 0, False, "A: stacked", "joints in a straight line")
    wall(f, 330, True, "B: staggered", "each brick sits across two below")
    return f

# ---------------------------------------------------------------- pots: which have patterns?
POTS = [("A", "zigzag"), ("B", None), ("C", "dots"), ("D", "triangles"), ("E", None), ("F", "stripes")]

@fig
def pots():
    f = Fig("pots")
    for i, (letter, pat) in enumerate(POTS):
        cx = i * 120
        body = [along(P(cx, 50), a, 45) for a in range(-60, 241, 15)]        # round belly
        neck = [P(cx - 22, 92), P(cx - 18, 108), P(cx + 18, 108), P(cx + 22, 92)]
        f.poly(body, fill=CLAY)
        f.poly(neck, fill=CLAY)
        if pat == "zigzag":
            for k in range(6):
                x = cx - 36 + k * 12
                f.seg(P(x, 50), P(x + 6, 62), color="#4e342e", w=2); f.seg(P(x + 6, 62), P(x + 12, 50), color="#4e342e", w=2)
        elif pat == "dots":
            for dx in (-24, -8, 8, 24):
                for dy in (40, 62):
                    disc(f, P(cx + dx, dy), 4, "#ffffff", color="#ffffff")
        elif pat == "triangles":
            for k in range(4):
                x = cx - 32 + k * 16
                f.poly([P(x, 45), P(x + 16, 45), P(x + 8, 65)], fill="#4e342e", color="#4e342e")
        elif pat == "stripes":
            for dy in (32, 48, 64):
                f.seg(P(cx - 40, dy), P(cx + 40, dy), color="#1565c0", w=3)
        f.text(P(cx, -12), letter, bold=True, size=18, color=GIVEN)
    assert sum(1 for _, p in POTS if p) == 4
    return f

# ---------------------------------------------------------------- kinds of houses
HOUSES = [
    ("A", "tent", "cloth (canvas), poles, ropes"),
    ("B", "tall building (block of flats)", "cement, bricks, iron rods, glass"),
    ("C", "stone house", "stones, wood, slate roof"),
    ("D", "houseboat", "wood, bamboo, grass roof"),
]

@fig
def houses():
    f = Fig("houses")
    # A tent
    f.poly([P(-60, 0), P(60, 0), P(0, 90)], fill="#66bb6a")
    f.poly([P(-12, 0), P(12, 0), P(0, 40)], fill="#ffe082")
    f.seg(P(-60, 0), P(-80, -10), w=1.2); f.seg(P(60, 0), P(80, -10), w=1.2)
    # B tall building
    x = 170
    rect(f, x - 40, 0, x + 40, 200, fill="#b0bec5")
    for r in range(9):
        for c in range(3):
            rect(f, x - 30 + c * 22, 12 + r * 20, x - 18 + c * 22, 24 + r * 20, fill="#e3f2fd")
    # C stone house
    x = 360
    rect(f, x - 60, 0, x + 60, 70, fill="#bdbdbd")
    for r in range(3):
        for c in range(5):
            disc(f, P(x - 48 + c * 24 + (r % 2) * 10, 12 + r * 22), 9, "#9e9e9e", color="#757575")
    f.poly([P(x - 75, 70), P(x + 75, 70), P(x + 50, 110), P(x - 50, 110)], fill="#6d4c41")
    rect(f, x - 12, 0, x + 12, 40, fill="#8d6e63")
    # D houseboat
    x = 570
    f.poly([P(x - 90, 20), P(x + 90, 20), P(x + 70, -10), P(x - 70, -10)], fill="#8d6e63")
    f.carc(P(x, 20), 70, 0, 180, color=INK, w=2)
    f.poly([along(P(x, 20), a, 70) for a in range(0, 181, 15)], fill="#e6c48a")
    for k in range(5):
        f.seg(P(x - 80 + k * 40, -16), P(x - 60 + k * 40, -16), color="#42a5f5", w=3)
    for (letter, name, mat), cx in zip(HOUSES, (0, 170, 360, 570)):
        f.text(P(cx, -40), letter, bold=True, size=18, color=GIVEN)
    assert len(HOUSES) == 4
    return f

# ---------------------------------------------------------------- safety gear
GEAR = [("helmet with a strap", "keeps falling bricks and tools off the head", P(0, 190)),
        ("safety vest", "bright colours so drivers and crane operators can see the worker", P(0, 110)),
        ("gloves", "protect hands from cuts and rough bricks", P(-46, 70)),
        ("sturdy shoes", "protect feet from nails and heavy things", P(14, -4))]

@fig
def safety():
    f = Fig("safety")
    # a simple worker
    disc(f, P(0, 165), 22, "#ffcc80")                        # head
    f.poly([along(P(0, 180), a, 28) for a in range(0, 181, 15)], fill="#ffca28")   # helmet
    f.seg(P(-22, 170), P(-12, 148), w=1.6); f.seg(P(22, 170), P(12, 148), w=1.6)  # strap
    f.poly([P(-30, 140), P(30, 140), P(26, 60), P(-26, 60)], fill="#ff7043")       # vest
    f.seg(P(-28, 105), P(28, 105), color="#e0e0e0", w=5)
    f.seg(P(-30, 135), P(-46, 75), w=5); f.seg(P(30, 135), P(46, 75), w=5)         # arms
    disc(f, P(-46, 70), 8, "#fdd835"); disc(f, P(46, 70), 8, "#fdd835")            # gloves
    f.seg(P(-14, 60), P(-14, 4), w=7, color="#455a64"); f.seg(P(14, 60), P(14, 4), w=7, color="#455a64")
    rect(f, -28, -8, -4, 4, fill="#3e2723"); rect(f, 4, -8, 28, 4, fill="#3e2723")
    for k, (name, why, pt) in enumerate(GEAR):
        lab = P(110, 200 - k * 66)
        f.seg(pt, P(104, lab[1] - 4), color=HELP, w=1.4, dash="4 4")
        f.label(add(lab, (0, 6)), name, anchor="start", bold=True, size=15, color=GIVEN)
        f.label(add(lab, (0, -14)), why, anchor="start", size=12)
    assert len(GEAR) == 4
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
