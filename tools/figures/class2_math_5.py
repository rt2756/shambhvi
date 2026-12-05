"""Figures for class 2 maths Ch 5, Playing with Lines. Every "what kind of line" answer is computed from
the drawing: each straight stroke is classified by its own angle (standing = straight up and down,
sleeping = flat, slanting = anything between), curved strokes are drawn as arcs and marked curved. The
yoga poses, playground parts, letters, dot pictures and borders are lists of strokes, and the counts the
notes give are asserted against these lists. Paper-folding creases are made by folding a model sheet,
so the 1, 3, 7 crease counts come from the folds themselves."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLU, GRN, ORG, PUR, BROWN = "#e53935", "#1e88e5", "#43a047", "#fb8c00", "#8e24aa", "#8d6e63"
COL = {"standing": RED, "sleeping": BLU, "slanting": GRN, "curved": PUR}
SKIN, GRASS, SAND = "#ffcc80", "#c5e1a5", "#ffe0b2"

def kind(p, q):
    a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) % 180
    if a < 1 or a > 179: return "sleeping"
    if abs(a - 90) < 1: return "standing"
    return "slanting"

class Strokes:
    """A picture made of straight strokes ("S", p, q) and curved strokes ("C", centre, r, a1, a2)."""
    def __init__(self): self.items = []
    def s(self, p, q): self.items.append(("S", P(*p), P(*q))); return self
    def c(self, c, r, a1, a2): self.items.append(("C", P(*c), r, a1, a2)); return self
    def kinds(self):
        return [kind(it[1], it[2]) if it[0] == "S" else "curved" for it in self.items]
    def has(self): return set(self.kinds())
    def count(self, k): return self.kinds().count(k)
    def draw(self, f, dx=0, dy=0, color=None, w=4, k=1.0):
        for it in self.items:
            if it[0] == "S":
                _, p, q = it; col = color or COL[kind(p, q)]
                f.seg(P(p[0] * k + dx, p[1] * k + dy), P(q[0] * k + dx, q[1] * k + dy), color=col, w=w)
            else:
                _, c, r, a1, a2 = it; col = color or COL["curved"]
                if a2 - a1 == 360: f.circle(P(c[0] * k + dx, c[1] * k + dy), r * k, color=col, w=w); continue
                f.carc(P(c[0] * k + dx, c[1] * k + dy), r * k, a1, a2, color=col, w=w)

def head(f, c, r=9):
    f.poly([along(c, i * 15, r) for i in range(24)], fill=SKIN)

def legend(f, x, y, kinds=("standing", "sleeping", "slanting", "curved")):
    for i, kd in enumerate(kinds):
        f.seg(P(x + i * 135, y), P(x + i * 135 + 28, y), color=COL[kd], w=4)
        f.label(P(x + i * 135 + 36, y), kd, anchor="start", size=13, color=COL[kd], bold=True)

# ---------------------------------------------------------------- what is straight? (the thread)
@fig
def thread():
    f = Fig("thread")
    panels = [("sleeping", (0, 40), (110, 40)), ("standing", (55, 0), (55, 100)), ("slanting", (10, 5), (100, 90))]
    for i, (name, a, b) in enumerate(panels):
        x = i * 170
        f.seg(P(a[0] + x, a[1]), P(b[0] + x, b[1]), color=COL[name], w=3)
        f.dot(P(a[0] + x, a[1]), color=INK); f.dot(P(b[0] + x, b[1]), color=INK)
        assert kind(a, b) == name
        f.label(P(55 + x, -28), "pulled tight:", size=13)
        f.label(P(55 + x, -46), name, bold=True, color=COL[name])
    x = 3 * 170                               # hands closer: the thread sags into a curve
    f.carc(P(x + 55, 95), 50, 180 + 25, 360 - 25, color=COL["curved"], w=3)
    f.dot(along(P(x + 55, 95), 205, 50), color=INK); f.dot(along(P(x + 55, 95), 335, 50), color=INK)
    f.label(P(55 + x, -28), "hands closer:", size=13)
    f.label(P(55 + x, -46), "curved", bold=True, color=COL["curved"])
    return f

@fig
def line_kinds():
    f = Fig("line_kinds")
    Strokes().s((0, 0), (0, 90)).draw(f)
    f.label(P(0, -24), "standing", bold=True, color=RED)
    Strokes().s((70, 45), (180, 45)).draw(f)
    f.label(P(125, -24), "sleeping", bold=True, color=BLU)
    Strokes().s((230, 0), (300, 90)).draw(f)
    f.label(P(265, -24), "slanting", bold=True, color=GRN)
    Strokes().c((395, 10), 55, 20, 160).draw(f)
    f.label(P(395, -24), "curved", bold=True, color=PUR)
    return f

# ---------------------------------------------------------------- yoga poses (our own stick figures)
def pose(n):
    S = Strokes()
    if n == 1:      # standing tall, arms straight up
        S.s((0, 0), (0, 100)).s((-15, 88), (-15, 150)).s((15, 88), (15, 150)); H = (0, 112)
    elif n == 2:    # lying flat on the back
        S.s((-70, 0), (-10, 0)).s((-10, 0), (50, 0)).s((-10, 6), (40, 6)); H = (62, 4)
    elif n == 3:    # plank: body tilted, arms straight down
        S.s((-70, 0), (40, 40)).s((40, 40), (40, 0)); H = (54, 46)
    elif n == 4:    # cobra: legs flat on the floor, back curved up, arms straight down
        S.s((-80, 0), (-20, 0)).c((-20, 60), 60, 270, 340).s((36, 40), (36, 0)); H = (58, 52)
    elif n == 5:    # triangle pose: legs apart (tilted), body tilted, one arm up and one arm down
        S.s((-40, 0), (0, 60)).s((40, 0), (0, 60)).s((0, 60), (35, 95)).s((35, 95), (35, 145)).s((35, 95), (35, 45)); H = (50, 108)
    elif n == 6:    # wheel: the whole body bent into an arch
        S.c((0, 0), 55, 0, 180); H = (-66, 4)
    elif n == 7:    # warrior: legs apart (tilted), body up, arms out flat
        S.s((-40, 0), (0, 55)).s((40, 0), (0, 55)).s((0, 55), (0, 110)).s((-55, 100), (55, 100)); H = (0, 124)
    return S, H

POSES = {n: pose(n)[0] for n in range(1, 8)}
HAS = {n: POSES[n].has() for n in POSES}
assert HAS == {1: {"standing"}, 2: {"sleeping"}, 3: {"slanting", "standing"},
               4: {"sleeping", "curved", "standing"}, 5: {"slanting", "standing"}, 6: {"curved"},
               7: {"slanting", "standing", "sleeping"}}, HAS
YOGA = {"standing": [n for n in POSES if "standing" in HAS[n]],
        "standing+slanting": [n for n in POSES if {"standing", "slanting"} <= HAS[n]],
        "curved": [n for n in POSES if "curved" in HAS[n]],
        "sleeping": [n for n in POSES if "sleeping" in HAS[n]]}
assert YOGA == {"standing": [1, 3, 4, 5, 7], "standing+slanting": [3, 5, 7], "curved": [4, 6], "sleeping": [2, 4, 7]}

def yoga(name, coloured):
    f = Fig(name)
    xs = [0, 170, 340, 510, 0, 170, 340]; ys = [0, 0, 0, 0, -230, -230, -230]
    for n, x, y in zip(range(1, 8), xs, ys):
        S, H = pose(n)
        f.seg(P(x - 85, y - 6), P(x + 85, y - 6), color="#9e9e9e", w=1.5)      # the floor
        S.draw(f, dx=x, dy=y, color=None if coloured else INK, w=4)
        head(f, P(H[0] + x, H[1] + y))
        f.label(P(x, y - 30), f"pose {n}", bold=True, size=14)
    if coloured: legend(f, -60, -290)
    return f

@fig
def yoga_q(): return yoga("yoga_q", False)
@fig
def yoga_ans(): return yoga("yoga_ans", True)

# ---------------------------------------------------------------- the playground
def playground():
    parts = {}
    parts["swing poles"] = Strokes().s((0, 0), (0, 120)).s((90, 0), (90, 120))
    parts["swing top bar"] = Strokes().s((0, 120), (90, 120))
    parts["swing ropes"] = Strokes().s((30, 120), (30, 40)).s((60, 120), (60, 40))
    parts["slide"] = Strokes().s((170, 110), (290, 0))
    parts["ladder steps"] = Strokes().s((150, 25), (170, 25)).s((150, 55), (170, 55)).s((150, 85), (170, 85))
    parts["see-saw plank"] = Strokes().s((330, 10), (450, 50))
    parts["climbing arch"] = Strokes().c((560, 0), 55, 0, 180)
    parts["lamp post"] = Strokes().s((660, 0), (660, 140))
    return parts

PARTS = playground()
PART_KIND = {k: S.has() for k, S in PARTS.items()}
assert PART_KIND == {"swing poles": {"standing"}, "swing top bar": {"sleeping"}, "swing ropes": {"standing"},
                     "slide": {"slanting"}, "ladder steps": {"sleeping"}, "see-saw plank": {"slanting"},
                     "climbing arch": {"curved"}, "lamp post": {"standing"}}

def park(name, coloured):
    f = Fig(name)
    f.poly([P(-30, -12), P(700, -12), P(700, 0), P(-30, 0)], fill=GRASS, color=GRASS)
    for k, S in PARTS.items():
        S.draw(f, color=None if coloured else INK, w=4)
    # extra bits that are not asked about: the swing seat, the ladder sides, the see-saw stand, the lamp
    f.poly([P(22, 34), P(68, 34), P(68, 40), P(22, 40)], fill=BROWN)
    f.seg(P(150, 0), P(150, 110), color=HELP, w=2); f.seg(P(170, 0), P(170, 110), color=HELP, w=2)
    f.poly([P(380, 0), P(400, 0), P(390, 27)], fill=BROWN)
    f.poly([P(650, 140), P(670, 140), P(660, 155)], fill="#fdd835")
    labels = {"swing poles": (45, -32), "slide": (240, -32), "see-saw plank": (390, -32),
              "climbing arch": (560, -32), "lamp post": (660, -55)}
    letters = "abcde"
    for (k, (x, y)), L in zip(labels.items(), letters):
        f.label(P(x, y), f"({L}) {k}", bold=True, size=13)
    f.label(P(45, 140), "(f) top bar", bold=True, size=13)
    f.label(P(176, 40), "(g) steps", bold=True, size=13, anchor="start")
    if coloured: legend(f, 0, -85)
    return f

@fig
def park_q(): return park("park_q", False)
@fig
def park_ans(): return park("park_ans", True)

# ---------------------------------------------------------------- letters made of lines
LETTERS = {
    "T": Strokes().s((0, 80), (50, 80)).s((25, 80), (25, 0)),
    "L": Strokes().s((0, 80), (0, 0)).s((0, 0), (45, 0)),
    "H": Strokes().s((0, 0), (0, 80)).s((45, 0), (45, 80)).s((0, 40), (45, 40)),
    "E": Strokes().s((0, 0), (0, 80)).s((0, 80), (45, 80)).s((0, 40), (35, 40)).s((0, 0), (45, 0)),
    "A": Strokes().s((0, 0), (25, 80)).s((50, 0), (25, 80)).s((10, 32), (40, 32)),
    "V": Strokes().s((0, 80), (25, 0)).s((25, 0), (50, 80)),
    "N": Strokes().s((0, 0), (0, 80)).s((0, 80), (45, 0)).s((45, 0), (45, 80)),
    "D": Strokes().s((0, 0), (0, 80)).c((0, 40), 40, 270, 90),
    "O": Strokes().c((25, 40), 30, 0, 360),
    "C": Strokes().c((30, 40), 35, 50, 310),
}
LCOUNT = {L: {k: S.count(k) for k in ("standing", "sleeping", "slanting", "curved")} for L, S in LETTERS.items()}
assert LCOUNT["T"] == {"standing": 1, "sleeping": 1, "slanting": 0, "curved": 0}
assert LCOUNT["H"] == {"standing": 2, "sleeping": 1, "slanting": 0, "curved": 0}
assert LCOUNT["E"] == {"standing": 1, "sleeping": 3, "slanting": 0, "curved": 0}
assert LCOUNT["A"] == {"standing": 0, "sleeping": 1, "slanting": 2, "curved": 0}
assert LCOUNT["N"] == {"standing": 2, "sleeping": 0, "slanting": 1, "curved": 0}
assert LCOUNT["V"]["slanting"] == 2 and LCOUNT["D"] == {"standing": 1, "sleeping": 0, "slanting": 0, "curved": 1}

def letters(name, which, coloured=True):
    f = Fig(name)
    for i, L in enumerate(which):
        LETTERS[L].draw(f, dx=i * 90, color=None if coloured else INK, w=5)
    if coloured: legend(f, 0, -35)
    return f

@fig
def letters_teach(): return letters("letters_teach", "TLH")
@fig
def letters_q(): return letters("letters_q", "EAVNDO", coloured=False)
@fig
def letters_ans(): return letters("letters_ans", "EAVNDO")

# ---------------------------------------------------------------- pictures on dots
def dots(f, nx, ny, s=30, dx=0, dy=0):
    for i in range(nx):
        for j in range(ny): f.dot(P(dx + i * s, dy + j * s), color="#9fa8da")

BOAT = Strokes()
for p, q in [((1, 1), (7, 1)), ((0, 2), (1, 1)), ((8, 2), (7, 1)), ((0, 2), (8, 2)),      # hull
             ((4, 2), (4, 7)), ((4, 7), (7, 3)), ((4, 3), (7, 3))]:                        # mast and sail
    BOAT.s(p, q)
BOAT_COUNT = {k: BOAT.count(k) for k in ("standing", "sleeping", "slanting")}
assert BOAT_COUNT == {"standing": 1, "sleeping": 3, "slanting": 3}, BOAT_COUNT

@fig
def dot_boat_q():
    f = Fig("dot_boat_q"); dots(f, 10, 9)
    BOAT.draw(f, k=30, color=INK, w=3); return f
@fig
def dot_boat_ans():
    f = Fig("dot_boat_ans"); dots(f, 10, 9)
    BOAT.draw(f, k=30, w=3); legend(f, 0, -30, ("standing", "sleeping", "slanting")); return f

@fig
def dot_flower():
    """Four petals, each petal two arcs between the centre dot and an outer dot."""
    f = Fig("dot_flower"); s = 30; dots(f, 7, 7, s)
    c = P(3 * s, 3 * s); r = s * 2 / math.sqrt(2)          # chord of 2 dots, arcs bulge out
    for ang in (0, 90, 180, 270):
        tip = along(c, ang, 2 * s)
        m = P((c[0] + tip[0]) / 2, (c[1] + tip[1]) / 2)
        for side in (+1, -1):
            cc = along(m, ang + 90 * side, s)                # arc centre: the chord is seen at 90 degrees
            a1 = math.degrees(math.atan2(c[1] - cc[1], c[0] - cc[0])); a2 = math.degrees(math.atan2(tip[1] - cc[1], tip[0] - cc[0]))
            lo, hi = (a1, a2) if side == -1 else (a2, a1)
            f.carc(cc, r, lo, hi, color=PUR, w=3)
    return f

# ---------------------------------------------------------------- borders (designs)
BORDERS = {
    "fence": Strokes(), "zigzag": Strokes(), "waves": Strokes(), "mix": Strokes(),
}
for i in range(8):
    BORDERS["fence"].s((i * 40, 0), (i * 40, 60))
BORDERS["fence"].s((0, 20), (280, 20)).s((0, 45), (280, 45))
for i in range(8):
    BORDERS["zigzag"].s((i * 35, 0 if i % 2 == 0 else 50), ((i + 1) * 35, 50 if i % 2 == 0 else 0))
for i in range(4):                       # half circles, bulging up and down in turn
    BORDERS["waves"].c((35 + i * 70, 20), 35, 0, 180) if i % 2 == 0 else BORDERS["waves"].c((35 + i * 70, 20), 35, 180, 360)
BORDERS["mix"].s((0, 0), (280, 0)).s((0, 60), (280, 60))
for i in range(4):
    BORDERS["mix"].s((i * 70, 0), (i * 70 + 35, 60)).s((i * 70 + 35, 60), (i * 70 + 70, 0))
    BORDERS["mix"].c((i * 70 + 35, 0), 14, 0, 180)
    BORDERS["mix"].s((i * 70 + 35, 14), (i * 70 + 35, 40))
BORDER_HAS = {k: S.has() for k, S in BORDERS.items()}
assert BORDER_HAS == {"fence": {"standing", "sleeping"}, "zigzag": {"slanting"}, "waves": {"curved"},
                      "mix": {"standing", "sleeping", "slanting", "curved"}}, BORDER_HAS

def borders(name, coloured):
    f = Fig(name)
    for i, k in enumerate(["fence", "zigzag", "waves", "mix"]):
        y = -i * 110
        BORDERS[k].draw(f, dy=y, color=None if coloured else INK, w=3)
        f.label(P(-20, y + 30), f"({'abcd'[i]})", bold=True, anchor="end")
    if coloured: legend(f, 0, -400)
    return f

@fig
def borders_q(): return borders("borders_q", False)
@fig
def borders_ans(): return borders("borders_ans", True)

# ---------------------------------------------------------------- paper folding
def creases_after(n):
    """Fold a strip in half n times in the same direction; open it; return the crease positions (0..1)."""
    pos = []
    for k in range(1, n + 1):
        pos = sorted(set(pos) | {j / 2 ** k for j in range(1, 2 ** k)})
    return pos

assert [len(creases_after(n)) for n in (1, 2, 3)] == [1, 3, 7]

@fig
def folds():
    f = Fig("folds"); W, H = 120, 90
    def sheet(x, y):
        f.poly([P(x, y), P(x + W, y), P(x + W, y + H), P(x, y + H)], fill="#fffde7")
    for i, n in enumerate((1, 2, 3)):
        x = i * 165; sheet(x, 0)
        for c in creases_after(n): f.seg(P(x + c * W, 0), P(x + c * W, H), color=RED, w=2, dash="6,4")
        f.label(P(x + W / 2, -22), f"folded {n} time{'s' if n > 1 else ''}:", size=13)
        f.label(P(x + W / 2, -40), f"{len(creases_after(n))} crease{'s' if n > 1 else ''}", bold=True, size=14)
    x = 3 * 165; sheet(x, 0)
    f.seg(P(x + W / 2, 0), P(x + W / 2, H), color=RED, w=2, dash="6,4")
    f.seg(P(x, H / 2), P(x + W, H / 2), color=RED, w=2, dash="6,4")
    f.label(P(x + W / 2, -22), "half one way,", size=13); f.label(P(x + W / 2, -40), "then the other", bold=True, size=14)
    x = 4 * 165; sheet(x, 0)
    f.seg(P(x, 0), P(x + W, H), color=GRN, w=2, dash="6,4")
    assert kind((0, 0), (W, H)) == "slanting"
    f.label(P(x + W / 2, -22), "corner to corner:", size=13); f.label(P(x + W / 2, -40), "a slanting crease", bold=True, size=14)
    return f

@fig
def many_folds():
    """A curve made of many short straight folds: the more folds, the rounder it looks."""
    f = Fig("many_folds")
    for i, n in enumerate((3, 6, 12)):
        x = i * 190; c = P(x + 80, 0)
        pts = [along(c, 180 * j / n, 70) for j in range(n + 1)]
        for p, q in zip(pts, pts[1:]): f.seg(p, q, color=GRN, w=3)
        f.label(P(x + 80, -24), f"{n} straight folds", bold=True, size=14)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
