"""Figures for class 4 World Around Us Ch 3, Nature Trail.
Every label comes from one table and the script checks the picture agrees with it:
the footprints count the toes or hoof halves they draw against TRACKS; the beaks chart draws each
bird's beak with the shape named for it in BIRDS; the insect-and-spider picture counts legs, body parts,
antennae and wings as it draws them; the vein picture checks parallel veins never meet and net veins
branch; the leaf quiz draws each leaf from its own shape rule; the web of life draws one line per link in
LINKS and, with the deer taken away, checks the tiger is left with no food; the word grid is built from the
word list and every word is read back out of the finished grid (and no extra animal word hides in it)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

LEAF, DARKLEAF, MUD, BROWN, YELLOW, BLUE, ORANGE, GREY, PINK = (
    "#c8e6c9", "#66bb6a", "#d7a86e", "#8d6e63", "#fff59d", "#bbdefb", "#ffcc80", "#eceff1", "#f8bbd0")
BEAKC = "#ffb300"

def ellipse(f, c, rx, ry, fill, color=INK, tilt=0, n=36):
    t = math.radians(tilt)
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        pts.append(add(c, (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t))))
    f.poly(pts, fill=fill, color=color)

def disc(f, c, r, fill, color=INK):
    ellipse(f, c, r, r, fill, color)

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

# ---------------------------------------------------------------- footprints by the pond
# label, kind, number of toe marks (or hoof halves) in one print
TRACKS = [("A", "paw", 4), ("B", "hoof", 2), ("C", "bird", 4)]

def paw(f, c):
    ellipse(f, add(c, (0, -6)), 13, 11, BROWN)              # the big pad
    toes = [add(c, (dx, 16 + (0 if abs(dx) < 10 else -5))) for dx in (-15, -5, 5, 15)]
    for t in toes:
        ellipse(f, t, 4.5, 6, BROWN)
    return len(toes)

def hoof(f, c):
    halves = []
    for s in (-1, 1):
        halves.append([add(c, (s * 2, -14)), add(c, (s * 11, -10)), add(c, (s * 9, 10)), add(c, (s * 3, 16))])
    for h in halves:
        f.poly(h, fill=BROWN)
    return len(halves)

def bird(f, c):
    toes = [100, 60, 140, 270]                                 # three forward, one back
    for a in toes:
        f.seg(c, along(c, a, 22 if a != 270 else 12), color=BROWN, w=3.4)
    return len(toes)

DRAW = {"paw": paw, "hoof": hoof, "bird": bird}

@fig
def footprints():
    f = Fig("footprints")
    for i, (lab, kind, n) in enumerate(TRACKS):
        x0 = -260 + i * 260
        box(f, x0 - 110, -110, 220, 210, fill=MUD, color=BROWN)
        for k, (dx, dy) in enumerate([(-50, -60), (10, -20), (-40, 20), (20, 60)]):
            assert DRAW[kind](f, P(x0 + dx, dy)) == n, (lab, kind)   # the drawing has the toes we say
        f.text(P(x0, -140), lab, bold=True, size=20)
    return f

# ---------------------------------------------------------------- beaks, feet and food
# bird, beak shape, feet, food
BIRDS = [
    ("Eagle", "hooked", "sharp curved claws (talons)", "small animals, fish, snakes"),
    ("Parrot", "curved", "two toes front, two back", "fruits, nuts, seeds"),
    ("Duck", "flat", "webbed feet", "water plants, worms, insects"),
    ("Sparrow", "short", "thin toes for perching", "seeds and grains"),
    ("Sunbird", "long thin", "thin toes for perching", "nectar from flowers"),
    ("Heron", "long pointed", "long legs for wading", "fish, frogs"),
]

def beak(f, c, shape):
    """A head (circle) with the named beak; returns the beak's length so we can check it."""
    disc(f, c, 16, GREY)
    f.dot(add(c, (4, 5)))
    x, y = c
    if shape == "hooked":
        pts = [P(x + 13, y + 8), P(x + 34, y + 6), P(x + 38, y - 6), P(x + 30, y - 3), P(x + 13, y - 6)]
    elif shape == "curved":
        pts = [P(x + 12, y + 10), P(x + 30, y + 4), P(x + 30, y - 12), P(x + 24, y - 6), P(x + 12, y - 8)]
    elif shape == "flat":
        pts = [P(x + 13, y + 2), P(x + 42, y + 2), P(x + 44, y - 4), P(x + 13, y - 6)]
    elif shape == "short":
        pts = [P(x + 14, y + 6), P(x + 26, y), P(x + 14, y - 6)]
    elif shape == "long thin":
        pts = [P(x + 14, y + 3), P(x + 40, y - 6), P(x + 54, y - 18), P(x + 42, y - 10), P(x + 14, y - 3)]
    elif shape == "long pointed":
        pts = [P(x + 14, y + 4), P(x + 62, y), P(x + 14, y - 4)]
    else:
        raise ValueError(shape)
    f.poly(pts, fill=BEAKC)
    return max(p[0] for p in pts) - (x + 14)

@fig
def beaks():
    f = Fig("beaks")
    heads = ["Bird", "Beak", "Feet", "Food"]
    xs = [-330, -200, 20, 290]
    for h, x in zip(heads, xs):
        f.label(P(x + (20 if x > 0 else 0), 40), h, bold=True, size=16, color=GIVEN)
    length = {}
    for i, (name, shape, feet, food) in enumerate(BIRDS):
        y = -i * 60
        box(f, -400, y - 28, 860, 56, fill=LEAF if i % 2 else "#ffffff", color=HELP)
        f.text(P(xs[0], y - 5), name, bold=True)
        length[shape] = beak(f, P(xs[1] - 20, y), shape)
        f.label(P(xs[1] + 50, y - 5), shape, size=13, anchor="start")
        f.label(P(xs[2] + 20, y - 5), feet, size=13)
        f.label(P(xs[3] + 20, y - 5), food, size=13)
    assert length["short"] < length["flat"] < length["long thin"] < length["long pointed"]   # shapes really differ
    return f

# ---------------------------------------------------------------- insect or not?
@fig
def insect_spider():
    f = Fig("insect_spider")
    # --- insect: head, thorax (middle), abdomen — seen from above
    parts = [("head", P(-300, 0), 16, 14), ("thorax", P(-262, 0), 22, 16), ("abdomen", P(-205, 0), 38, 18)]
    wings = 0
    for a, L in ((28, 70), (16, 60)):                            # two pairs of wings, swept back over the abdomen
        for s in (1, -1):
            ellipse(f, along(P(-262, s * 8), s * a, L / 2), L / 2, 10, BLUE, tilt=s * a); wings += 1
    legs = 0
    for dx, lean in ((-14, 35), (0, 0), (14, -35)):              # all six legs come from the thorax
        for s in (1, -1):
            p0 = add(P(-262 + dx, 0), (0, s * 14))
            f.seg(p0, along(p0, s * (90 + lean), 40), w=2.4); legs += 1
    for name, c, rx, ry in parts:
        ellipse(f, c, rx, ry, ORANGE)
    antennae = 0
    for s in (1, -1):
        f.seg(P(-312, s * 6), P(-345, s * 34), w=2); antennae += 1
    assert (len(parts), legs, antennae, wings) == (3, 6, 2, 4)
    for (name, c, rx, ry), lx in zip(parts, (-330, -262, -180)):
        f.seg(add(c, (0, -ry)), P(lx, -62), color=GIVEN, w=1)
        f.label(P(lx, -78), name, size=13, color=GIVEN)
    f.label(P(-262, -105), "Insect: 3 body parts, 6 legs,", size=14, bold=True)
    f.label(P(-262, -125), "1 pair of feelers, often 2 pairs of wings", size=14)
    # --- spider: two body parts, eight legs, no feelers, no wings
    sp = [P(140, 0), P(195, 0)]
    ellipse(f, sp[0], 22, 18, GREY); ellipse(f, sp[1], 34, 26, GREY)
    slegs = 0
    for k in range(4):
        for s in (1, -1):
            p0 = add(sp[0], (-12 + k * 8, s * 14))
            knee = add(p0, (-28 + k * 18, s * 30)); foot = add(knee, (-14 + k * 10, -s * 10 + s * 22))
            f.seg(p0, knee, w=2.2); f.seg(knee, foot, w=2.2); slegs += 1
    assert slegs == 8
    f.label(P(165, -105), "Spider: 2 body parts, 8 legs,", size=14, bold=True)
    f.label(P(165, -125), "no feelers, no wings — NOT an insect", size=14)
    return f

# ---------------------------------------------------------------- veins: parallel and net
def leaf_outline(c, L, W, n=40):
    """A pointed leaf along the x-axis, length L, width W, centred on c."""
    top = [add(c, (-L / 2 + L * k / n, W / 2 * math.sin(math.pi * k / n))) for k in range(n + 1)]
    bot = [add(c, (L / 2 - L * k / n, -W / 2 * math.sin(math.pi * (n - k) / n))) for k in range(n + 1)]
    return top + bot

@fig
def leaf_veins():
    f = Fig("leaf_veins")
    # parallel: a long narrow leaf (like grass, wheat or banana) — veins run side by side, end to end
    c1, L1, W1 = P(-200, 0), 300, 70
    f.poly(leaf_outline(c1, L1, W1), fill=LEAF, color=DARKLEAF)
    par = []
    for off in (-0.3, -0.15, 0, 0.15, 0.3):
        y = c1[1] + off * W1
        half = L1 / 2 * math.sqrt(max(0, 1 - (2 * off) ** 2)) * 0.92
        par.append((P(c1[0] - half, y), P(c1[0] + half, y)))
        f.seg(*par[-1], color=DARKLEAF, w=1.6)
    ys = [p[0][1] for p in par]
    assert len(set(ys)) == len(ys)                              # parallel veins never meet
    f.label(P(-200, -95), "Parallel veins", bold=True, size=16, color=GIVEN)
    f.label(P(-200, -117), "side by side, never joining", size=13)
    # net: an oval leaf (like peepal, mango or hibiscus) — a middle vein with branches, and small veins between
    c2, L2, W2 = P(190, 0), 240, 130
    f.poly(leaf_outline(c2, L2, W2), fill=LEAF, color=DARKLEAF)
    f.seg(add(c2, (-L2 / 2, 0)), add(c2, (L2 / 2, 0)), color=DARKLEAF, w=2.4)   # the middle vein (midrib)
    branches = []
    for k in range(1, 6):
        x = c2[0] - L2 / 2 + k * L2 / 6
        for s in (1, -1):
            end = P(x + 30, c2[1] + s * W2 / 2 * math.sin(math.pi * (x + 30 - (c2[0] - L2 / 2)) / L2) * 0.8)
            branches.append((P(x, c2[1]), end))
            f.seg(P(x, c2[1]), end, color=DARKLEAF, w=1.5)
    for (a, b), (c, d) in zip(branches[0::2], branches[2::2]):          # little cross-veins make the net
        f.seg(mul(add(a, b), 0.5), mul(add(c, d), 0.5), color=DARKLEAF, w=1)
    for (a, b), (c, d) in zip(branches[1::2], branches[3::2]):
        f.seg(mul(add(a, b), 0.5), mul(add(c, d), 0.5), color=DARKLEAF, w=1)
    assert len(branches) == 10 and all(b[0][1] == c2[1] for b in branches)  # every branch starts on the midrib
    f.label(P(190, -95), "Net veins", bold=True, size=16, color=GIVEN)
    f.label(P(190, -117), "branching and joining, like a net", size=13)
    return f

# ---------------------------------------------------------------- whose leaf is it? (our own quiz)
LEAVES = [("A", "peepal"), ("B", "mango"), ("C", "neem"), ("D", "banana")]

def draw_leaf(f, c, kind):
    if kind == "peepal":              # heart shape whose point is drawn out into a long tail
        pts = []
        for k in range(61):
            t = math.pi * 2 * k / 60
            x = 16 * math.sin(t) ** 3
            y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            pts.append(add(c, (x * 3.2, -y * 3.2 - 20)))
        notch, point = add(c, (0, -5 * 3.2 - 20)), add(c, (0, 17 * 3.2 - 20))   # t = 0 and t = pi
        assert abs(max(p[1] for p in pts) - point[1]) < 1e-6                  # the point really is the top
        f.poly(pts, fill=LEAF, color=DARKLEAF)
        f.poly([add(point, (-9, -8)), add(point, (0, 50)), add(point, (9, -8))], fill=LEAF, color=DARKLEAF)  # the tail
        f.seg(notch, add(point, (0, 46)), color=DARKLEAF, w=1.6)               # middle vein
        f.seg(notch, add(notch, (0, -40)), color=BROWN, w=3)                    # stalk
        return "heart with a long tail"
    if kind == "mango":               # long, narrow, pointed
        flat = leaf_outline(P(0, 0), 180, 50)                  # drawn lying down, then stood up
        f.poly([add(c, (y, x)) for x, y in flat], fill=LEAF, color=DARKLEAF)
        f.seg(add(c, (0, -90)), add(c, (0, 90)), color=DARKLEAF, w=1.6)
        f.seg(add(c, (0, -90)), add(c, (0, -110)), color=BROWN, w=3)
        return "long and narrow"
    if kind == "neem":                # many small toothed leaflets along one stalk
        f.seg(add(c, (0, -110)), add(c, (0, 90)), color=BROWN, w=2.4)
        n = 0
        for k in range(5):
            y = 70 - k * 38
            for s in (1, -1):
                lc = add(c, (s * 24, y - 6))
                pts = []
                for j in range(24):
                    a = 2 * math.pi * j / 24
                    r = 1 + (0.12 if j % 2 else 0)          # saw-tooth edge
                    pts.append(add(lc, (r * 22 * math.cos(a), r * 8 * math.sin(a))))
                f.poly([add(lc, ((p[0] - lc[0]) * math.cos(s * -0.4) - (p[1] - lc[1]) * math.sin(s * -0.4),
                                 (p[0] - lc[0]) * math.sin(s * -0.4) + (p[1] - lc[1]) * math.cos(s * -0.4))) for p in pts],
                       fill=LEAF, color=DARKLEAF)
                n += 1
        assert n == 10
        return "many small leaflets"
    if kind == "banana":              # very long and wide, parallel side veins from a thick middle
        pts = [add(c, (x, y)) for x, y in [(-45, -100), (45, -100), (52, 80), (0, 100), (-52, 80)]]
        f.poly(pts, fill=LEAF, color=DARKLEAF)
        f.seg(add(c, (0, -115)), add(c, (0, 95)), color=DARKLEAF, w=3)
        for y in range(-85, 85, 18):
            for s in (1, -1):
                f.seg(add(c, (0, y)), add(c, (s * 44, y + 10)), color=DARKLEAF, w=1)
        return "very big and long"
    raise ValueError(kind)

def leaf_quiz(f, answers):
    for i, (lab, kind) in enumerate(LEAVES):
        c = P(-300 + i * 200, 0)
        desc = draw_leaf(f, c, kind)
        f.text(P(c[0], -150), lab, bold=True, size=20)
        if answers:
            f.label(P(c[0], -178), kind.capitalize(), bold=True, size=15, color=ANS)
            f.label(P(c[0], -198), desc, size=12, color=ANS)
    assert [l for l, _ in LEAVES] == ["A", "B", "C", "D"]
    return f

@fig
def leaf_quiz_q():
    return leaf_quiz(Fig("leaf_quiz"), answers=False)

@fig
def leaf_quiz_answer():
    return leaf_quiz(Fig("leaf_quiz_answer"), answers=True)

# ---------------------------------------------------------------- the web of life
NODES = ["Sun", "Water", "Grass", "Deer", "Tiger", "Tree", "Bird", "Insect", "Fish", "Kingfisher"]
LINKS = [  # (giver, taker): the giver helps the taker live
    ("Sun", "Grass"), ("Sun", "Tree"), ("Water", "Grass"), ("Water", "Tree"), ("Water", "Fish"),
    ("Water", "Deer"), ("Grass", "Deer"), ("Deer", "Tiger"), ("Tree", "Bird"), ("Bird", "Tree"),
    ("Tree", "Insect"), ("Insect", "Tree"), ("Insect", "Bird"), ("Fish", "Kingfisher"), ("Tree", "Kingfisher"),
]
COL = {"Sun": YELLOW, "Water": BLUE, "Grass": LEAF, "Tree": LEAF, "Deer": ORANGE, "Tiger": ORANGE,
       "Bird": PINK, "Insect": PINK, "Fish": BLUE, "Kingfisher": PINK}

def web(f, gone=None):
    assert all(a in NODES and b in NODES for a, b in LINKS)
    R = 220
    pos = {n: along(P(0, 0), 90 - i * 36, R) for i, n in enumerate(NODES)}
    assert 360 % len(NODES) == 0
    drawn = set()
    for a, b in LINKS:
        key = frozenset((a, b))
        broken = gone in (a, b)
        if key in drawn and not broken: continue
        drawn.add(key)
        pa, pb = pos[a], pos[b]
        ang = dirto(pa, pb)
        f.seg(along(pa, ang, 40), along(pb, ang + 180, 40), color=ASK if broken else ANS,
              w=1.8, dash="6 5" if broken else None)
    for n in NODES:
        disc(f, pos[n], 40, GREY if n == gone else COL[n])
        f.text(add(pos[n], (0, -5)), n, bold=True, size=13 if len(n) > 6 else 15)
    if gone:
        food_left = [a for a, b in LINKS if b == "Tiger" and a != gone]
        assert gone == "Deer" and food_left == []               # the tiger is left with no food at all
        f.label(P(0, 0), "No deer…", bold=True, size=16, color=ASK)
        f.label(P(0, -22), "red dashed links break", size=13, color=ASK)
    return f

@fig
def web_of_life():
    return web(Fig("web_of_life"))

@fig
def web_no_deer():
    return web(Fig("web_no_deer"), gone="Deer")

# ---------------------------------------------------------------- our own forest word grid
N = 10
WORDS = {  # word: (row, col, direction)
    "HORNBILL": (0, 0, "across"), "TIGER": (2, 1, "across"), "SQUIRREL": (4, 2, "across"),
    "PEACOCK": (6, 0, "across"), "BANYAN": (8, 3, "across"), "NEEM": (9, 0, "across"), "ANT": (9, 5, "across"),
    "GAUR": (0, 8, "down"), "DEER": (0, 9, "down"), "OWL": (2, 0, "down"), "FROG": (5, 9, "down"),
}
FILLER = "QZXJVKWYUMDHPCZQJXVKMWYU"
AVOID = ["CAT", "RAT", "COW", "BAT", "APE", "YAK", "EEL", "HEN", "DOG", "PIG", "EMU", "ELK", "FOX", "ASS", "OX",
         "CROW", "DOVE", "LION", "BEAR", "CRAB", "MOTH", "BEE", "FLY", "KITE", "MYNA", "TEAK"]

def build_grid():
    g = [[None] * N for _ in range(N)]
    for w, (r, c, d) in WORDS.items():
        dr, dc = (0, 1) if d == "across" else (1, 0)
        for i, ch in enumerate(w):
            rr, cc = r + dr * i, c + dc * i
            assert g[rr][cc] in (None, ch), (w, rr, cc, g[rr][cc])   # crossing words must share the letter
            g[rr][cc] = ch
    k = 0
    for r in range(N):
        for c in range(N):
            if g[r][c] is None:
                g[r][c] = FILLER[k % len(FILLER)]; k += 1
    return ["".join(row) for row in g]

GRID = build_grid()

def lines_of_grid():
    rows = GRID + [r[::-1] for r in GRID]
    cols = ["".join(GRID[r][c] for r in range(N)) for c in range(N)]
    return rows + cols + [c[::-1] for c in cols]

def read(w):
    r, c, d = WORDS[w]
    dr, dc = (0, 1) if d == "across" else (1, 0)
    return "".join(GRID[r + dr * i][c + dc * i] for i in range(len(w)))

def word_grid(f, answers):
    for w in WORDS: assert read(w) == w, w
    for w in AVOID: assert not any(w in line for line in lines_of_grid()), w
    S = 40
    def cell(r, c): return P(c * S, -r * S)
    if answers:
        for w, (r, c, d) in WORDS.items():
            n = len(w) - 1
            r2, c2 = (r, c + n) if d == "across" else (r + n, c)
            x0, y0 = cell(r, c); x1, y1 = cell(r2, c2)
            box(f, x0 + 3, y1 + 3, x1 - x0 + S - 6, y0 - y1 + S - 6, fill=LEAF if d == "across" else YELLOW, color=ANS)
    for r in range(N + 1):
        f.seg(P(0, -r * S + S), P(N * S, -r * S + S), color=HELP, w=1.2)
    for c in range(N + 1):
        f.seg(P(c * S, S), P(c * S, -(N - 1) * S), color=HELP, w=1.2)
    for r, row in enumerate(GRID):
        for c, ch in enumerate(row):
            x, y = cell(r, c)
            f.text(P(x + S / 2, y + S / 2 - 6), ch, bold=True, size=18)
    return f

@fig
def forest_grid():
    return word_grid(Fig("forest_grid"), answers=False)

@fig
def forest_grid_answer():
    return word_grid(Fig("forest_grid_answer"), answers=True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
    print("\n".join(GRID))
