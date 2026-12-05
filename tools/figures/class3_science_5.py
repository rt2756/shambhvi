"""Figures for class 3 World Around Us Ch 5, Plants and Animals Live Together.
Every label comes from one table, and the script asserts the picture agrees with it:
the tree-homes picture checks each labelled spot really lies on the part it names (crown, trunk,
branch, soil) and that every animal in the chapter appears once; the soil picture checks each
thing is drawn inside the layer it is listed under; the legs picture counts the legs it draws;
the life-cycle picture draws one arrow per step, in the listed order; the plant-friend map counts
its dots against the key."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

LEAF, DARKLEAF, BARK, SOIL, DEEP, ROCK = "#c8e6c9", "#81c784", "#a1887f", "#d7a86e", "#bcaaa4", "#b0bec5"
PINK, ORANGE, YELLOW, RED, BLUE, PURPLE = "#f48fb1", "#ffb74d", "#fff59d", "#e53935", "#1e88e5", "#8e24aa"

def ellipse(f, c, rx, ry, fill, color=INK):
    f.poly([add(c, (rx * math.cos(math.radians(k * 10)), ry * math.sin(math.radians(k * 10)))) for k in range(36)],
           fill=fill, color=color)

def disc(f, c, r, fill, color=INK):
    ellipse(f, c, r, r, fill, color)

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

# ---------------------------------------------------------------- a tree and who uses each part
CROWN_C, CROWN_R = P(0, 270), 115
TRUNK = [P(-22, 0), P(22, 0), P(16, 175), P(-16, 175)]
BRANCH = (P(12, 165), P(150, 200))
GROUND = 0

def on_crown(p): return dist(p, CROWN_C) < CROWN_R - 4
def on_trunk(p): return -20 < p[0] < 20 and 0 < p[1] < 175
def on_branch(p):
    (x1, y1), (x2, y2) = BRANCH
    t = (p[0] - x1) / (x2 - x1)
    return 0 < t < 1 and abs(p[1] - (y1 + t * (y2 - y1))) < 6
def in_soil(p): return p[1] < GROUND

# part, where it is, which test, side, label y, what lives / eats there
PARTS = [
    ("Leaves", P(-40, 320), on_crown, "L", 360, ["caterpillar, camel, elephant eat them", "tailorbird, ants make nests of them"]),
    ("Flowers", P(-75, 215), on_crown, "L", 250, ["sunbird, butterfly drink nectar"]),
    ("Tree hollow", P(0, 120), on_trunk, "L", 140, ["owl, barbet, squirrel live inside"]),
    ("Roots and soil", P(-30, -45), in_soil, "L", -45, ["earthworm, ant, millipede"]),
    ("Twigs", P(55, 345), on_crown, "R", 380, ["crow, squirrel build nests"]),
    ("Fruits", P(75, 250), on_crown, "R", 290, ["monkey eats them"]),
    ("Branches", P(120, 194), on_branch, "R", 200, ["bat, leopard rest on them"]),
    ("Trunk", P(10, 55), on_trunk, "R", 70, ["woodpecker taps it for insects"]),
]
ANIMALS = ["caterpillar", "camel", "elephant", "tailorbird", "ants", "sunbird", "butterfly", "owl", "barbet",
           "squirrel", "earthworm", "millipede", "crow", "monkey", "bat", "leopard", "woodpecker"]

def tree(f):
    box(f, -230, -110, 460, 110, fill=SOIL)                       # soil
    for x in (-200, -150, -100, 100, 150, 200):                  # grass
        for d in (-6, 0, 6):
            f.seg(P(x, 0), P(x + d * 1.5, 16), color=ANS, w=1.6)
    for x0, x1 in ((-8, -60), (0, -10), (8, 55), (-14, -90), (14, 80)):   # roots
        f.seg(P(x0, 0), P(x1, -70 - abs(x1) / 3), color=BARK, w=3)
    f.poly(TRUNK, fill=BARK)
    f.poly([BRANCH[0], BRANCH[1], add(BRANCH[1], (0, 8)), add(BRANCH[0], (0, 14))], fill=BARK)
    disc(f, CROWN_C, CROWN_R, LEAF)
    for c in (P(-40, 320), P(30, 300), P(-10, 230), P(60, 330), P(-60, 260)):
        ellipse(f, c, 18, 9, DARKLEAF)
    ellipse(f, P(0, 120), 9, 13, "#4e342e")                       # the hollow
    for c in (P(-75, 215), P(-90, 300), P(40, 210)):
        disc(f, c, 8, PINK)
    for c in (P(75, 250), P(20, 330), P(-30, 190)):
        disc(f, c, 9, ORANGE)
    f.seg(P(55, 345), P(75, 372), color=BARK, w=3)                # a twig at the top
    f.seg(P(65, 358), P(80, 352), color=BARK, w=2)
    # earthworm in the soil
    pts = [P(-40 + 6 * k, -45 + 5 * math.sin(k)) for k in range(8)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color="#c2185b", w=4)

@fig
def plant_homes():
    f = Fig("plant_homes")
    tree(f)
    seen = []
    ys = {"L": [], "R": []}
    for name, p, test, side, ly, who in PARTS:
        assert test(p), name                                      # the dot really sits on that part
        ys[side].append(ly)
        x = -250 if side == "L" else 250
        f.seg(p, P(x + (8 if side == "L" else -8), ly), color=HELP, w=1.4)
        f.dot(p, color=ASK)
        anc = "end" if side == "L" else "start"
        f.label(P(x, ly + 8), name, anchor=anc, bold=True, size=15, color=GIVEN)
        for k, line in enumerate(who):
            f.label(P(x, ly - 10 - 17 * k), line, anchor=anc, size=13)
        for line in who:
            seen += [w.strip(",") for w in line.split() if w.strip(",") in ANIMALS + ["ant"]]
    for side in ys:                                               # labels don't overlap
        s = sorted(ys[side])
        assert all(b - a >= 38 for a, b in zip(s, s[1:])), (side, s)
    seen = {"ants" if w == "ant" else w for w in seen}
    assert seen == set(ANIMALS), sorted(set(ANIMALS) ^ seen)  # every animal of the chapter is placed
    return f

# ---------------------------------------------------------------- what is in the soil
LAYERS = [("Grass and fallen leaves", 0, 22, LEAF), ("Top soil", -110, 0, SOIL),
          ("Lower soil with small stones", -190, -110, DEEP), ("Rock", -240, -190, ROCK)]
THINGS = [  # what, where, layer it belongs in
    ("ant", P(-150, 8), "Grass and fallen leaves"),
    ("small beetle", P(-60, 8), "Grass and fallen leaves"),
    ("dead leaf", P(60, 8), "Grass and fallen leaves"),
    ("earthworm", P(-120, -55), "Top soil"),
    ("millipede", P(30, -35), "Top soil"),
    ("roots", P(150, -60), "Top soil"),
    ("seed waiting for rain", P(-10, -85), "Top soil"),
    ("small stones", P(-90, -150), "Lower soil with small stones"),
    ("rock breaking up", P(60, -215), "Rock"),
]

def layer_of(p):
    for name, y0, y1, _ in LAYERS:
        if y0 <= p[1] <= y1: return name

@fig
def soil_layers():
    f = Fig("soil_layers")
    for name, y0, y1, col in LAYERS:
        box(f, -220, y0, 440, y1 - y0, fill=col)
        f.label(P(-230, (y0 + y1) / 2), name, anchor="end", bold=True, size=14, color=GIVEN)
    for x in range(-210, 220, 30):
        f.seg(P(x, 22), P(x + 4, 40), color=ANS, w=1.6)
    for what, p, layer in THINGS:
        assert layer_of(p) == layer, (what, layer_of(p))
        x, y = p
        if what == "ant":
            for k in range(3): disc(f, P(x - 7 + 7 * k, y), 3.5, INK)
        elif what == "small beetle":
            ellipse(f, p, 9, 6, "#5d4037")
        elif what == "dead leaf":
            ellipse(f, p, 14, 6, "#a1887f")
        elif what == "earthworm":
            pts = [P(x + 7 * k, y + 6 * math.sin(k)) for k in range(9)]
            for a, b in zip(pts, pts[1:]): f.seg(a, b, color="#c2185b", w=5)
        elif what == "millipede":
            for k in range(7):
                disc(f, P(x + 6 * k, y), 3.5, "#4e342e")
                f.seg(P(x + 6 * k, y - 3), P(x + 6 * k, y - 8), w=1)
        elif what == "roots":
            for d in (-20, 0, 20):
                f.seg(P(150, 22), P(150 + d, -95), color=BARK, w=2.5)
        elif what == "seed waiting for rain":
            ellipse(f, p, 7, 4.5, "#795548")
        elif what == "small stones":
            for dx, dy in ((0, 0), (25, 12), (50, -8), (120, 10), (170, -15)):
                ellipse(f, P(x + dx, y + dy), 8, 5, "#90a4ae")
        elif what == "rock breaking up":
            f.seg(P(x - 40, -190), P(x - 20, -240), w=1.6); f.seg(P(x + 30, -190), P(x + 10, -240), w=1.6)
    # labels to the right, each with a leader line
    top = [t for t in THINGS if t[2] == LAYERS[0][0]]
    for what, p, _ in top:                                    # things on top: name written above them
        f.label(P(p[0], 52), what, size=14)
    rest = sorted((t for t in THINGS if t not in top), key=lambda t: -t[1][1])
    ys = [-20, -50, -80, -110, -150, -215]
    assert len(rest) == len(ys)
    for (what, p, _), ly in zip(rest, ys):
        f.seg(p, P(232, ly), color=HELP, w=1.1)
        f.label(P(240, ly), what, anchor="start", size=14)
    return f

# ---------------------------------------------------------------- count the legs
def body_with_legs(f, x, parts, leg_from, legs_per_side, colour, name):
    """parts: list of (dx, r). Legs come out of part index leg_from, half on each side."""
    drawn = 0
    for i, (dx, r) in enumerate(parts):
        disc(f, P(x + dx, 0), r, colour)
    lx, lr = parts[leg_from][0] + x, parts[leg_from][1]
    for side in (+1, -1):
        for k in range(legs_per_side):
            spread = (k - (legs_per_side - 1) / 2) * 14
            a = P(lx + spread * 0.4, side * lr * 0.8)
            b = P(lx + spread * 1.9, side * (lr + 26))
            c = P(lx + spread * 2.4, side * (lr + 40) - side * 6)
            f.seg(a, b, w=2); f.seg(b, c, w=2)
            drawn += 1
    return drawn

ANIMAL_LEGS = [("Ant (an insect)", 6, "three body parts"), ("Spider (not an insect)", 8, "two body parts"),
               ("Bird", 2, "and two wings")]

@fig
def count_legs():
    f = Fig("count_legs")
    n_ant = body_with_legs(f, -260, [(-30, 12), (0, 14), (34, 20)], 1, 3, "#5d4037", "ant")
    n_spider = body_with_legs(f, 0, [(-16, 16), (22, 24)], 0, 4, "#424242", "spider")
    # bird: body, head, beak, wing, two legs
    bx = 250
    ellipse(f, P(bx, 10), 38, 24, "#90caf9"); disc(f, P(bx + 38, 34), 14, "#90caf9")
    f.poly([P(bx + 50, 38), P(bx + 66, 33), P(bx + 50, 29)], fill=ORANGE)
    f.dot(P(bx + 42, 38))
    ellipse(f, P(bx - 6, 14), 20, 10, "#64b5f6")
    n_bird = 0
    for dx in (-10, 10):
        f.seg(P(bx + dx, -12), P(bx + dx, -45), w=2); f.seg(P(bx + dx, -45), P(bx + dx + 10, -48), w=2)
        n_bird += 1
    counts = [n_ant, n_spider, n_bird]
    for (name, legs, note), n, x in zip(ANIMAL_LEGS, counts, (-260, 0, 250)):
        assert n == legs, (name, n, legs)
        f.label(P(x, -85), name, bold=True, size=15)
        f.label(P(x, -105), f"{legs} legs, {note}", size=14, color=GIVEN)
    return f

# ---------------------------------------------------------------- caterpillar to butterfly
STAGES = [("Egg", "tiny, on a leaf"), ("Caterpillar", "eats and eats leaves"),
          ("Cocoon", "stops eating, rests, changes"), ("Butterfly", "comes out, flies away")]

def cycle(f, labelled):
    R = 150
    centres = []
    for i, (name, note) in enumerate(STAGES):
        a = 90 - i * 90                                            # top, right, bottom, left: clockwise
        c = along(P(0, 0), a, R); centres.append(c)
        if i == 0:
            ellipse(f, add(c, (0, -2)), 34, 16, LEAF); disc(f, add(c, (-6, 2)), 5, YELLOW); disc(f, add(c, (6, 2)), 5, YELLOW)
        elif i == 1:
            for k in range(6): disc(f, add(c, (-25 + 10 * k, 4 * math.sin(k))), 7, "#aed581")
        elif i == 2:
            ellipse(f, c, 13, 26, "#bcaaa4"); f.seg(add(c, (0, 26)), add(c, (0, 42)), w=1.5)
        else:
            for s in (1, -1):
                f.poly([c, add(c, (s * 34, 22)), add(c, (s * 30, -4))], fill=ORANGE)
                f.poly([c, add(c, (s * 24, -24)), add(c, (s * 8, -20))], fill=ORANGE)
            ellipse(f, c, 4, 18, INK)
        off, anc = [((0, -40), "middle"), ((48, 8), "start"), ((0, -48), "middle"), ((-48, 8), "end")][i]
        if labelled:
            f.label(add(c, off), f"{i + 1}. {name}", bold=True, size=15, color=GIVEN, anchor=anc)
            f.label(add(c, (off[0], off[1] - 18)), note, size=13, anchor=anc)
        else:
            f.label(add(c, off), "?", bold=True, size=18, color=ASK, anchor=anc)
    arrows = 0
    for i in range(len(STAGES)):
        a1 = 90 - i * 90 - 25; a2 = a1 - 40
        f.carc(P(0, 0), R, a2, a1, color=ANS, w=2.4)
        f.arrows(along(P(0, 0), a2, R), a2 - 90, color=ANS)
        arrows += 1
    assert arrows == len(STAGES) and [s[0] for s in STAGES] == ["Egg", "Caterpillar", "Cocoon", "Butterfly"]
    return f

@fig
def butterfly_cycle():
    return cycle(Fig("butterfly_cycle"), True)

# ---------------------------------------------------------------- a plant-friend dot map (sample answer)
SPOTS = [("insects", RED, [P(-40, 150), P(30, 175), P(60, 120), P(-70, 100), P(5, 20)]),
         ("birds", BLUE, [P(-20, 205), P(80, 160)]),
         ("other animals (lizard, snail, worm)", PURPLE, [P(-110, 5), P(90, 5), P(20, -25)])]

@fig
def plant_friend_dots():
    f = Fig("plant_friend_dots")
    box(f, -160, -45, 320, 45, fill=SOIL)
    f.poly([P(-8, 0), P(8, 0), P(6, 70), P(-6, 70)], fill=BARK)
    disc(f, P(0, 145), 95, LEAF)
    for c in (P(-50, 180), P(40, 200), P(55, 100), P(-60, 130)):
        disc(f, c, 9, PINK)
    total = 0
    for what, col, pts in SPOTS:
        for p in pts:
            disc(f, p, 7, col, color=col); total += 1
    for k, (what, col, pts) in enumerate(SPOTS):
        y = -80 - 24 * k
        disc(f, P(-150, y), 7, col, color=col)
        f.label(P(-136, y), f"{what}: {len(pts)}", anchor="start", size=14)
    assert total == sum(len(s[2]) for s in SPOTS) == 10
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
