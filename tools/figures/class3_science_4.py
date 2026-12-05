"""Figures for class 3 World Around Us Ch 4, Getting to Know Plants.
The six kinds of plant are drawn from one table (KINDS) that also gives each kind its stem and height,
and the drawing asserts a tree is drawn taller than a shrub, a shrub taller than a herb, and that the
climber really touches its support while the creeper stays on the ground. The plant sorter is drawn from
one decision tree (SORTER); every example plant in EXAMPLES is run through that same tree and must land
on the kind the notes give it. The tomato plant puts each label's pointer on the part it names. The four
leaves are drawn from outlines whose measured shape is checked (mango long and thin, lotus round,
khejri made of many tiny leaflets)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

LEAF, DARK, WOOD, SOIL, RED, YEL, SKY = "#a5d6a7", "#66bb6a", "#a1887f", "#d7ccc8", "#ef5350", "#fff176", "#e3f2fd"

def ellipse(c, rx, ry, rot=0, n=24):
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        r = math.radians(rot)
        out.append(P(c[0] + x * math.cos(r) - y * math.sin(r), c[1] + x * math.sin(r) + y * math.cos(r)))
    return out

def leaf_at(f, base, ang, size=14, fill=LEAF):
    f.poly(ellipse(along(base, ang, size), size, size * 0.45, rot=ang, n=16), fill=fill)

# ---------------------------------------------------------------- six kinds of plant
# kind, stem, height drawn (px), one example
KINDS = [
    ("Tree", "one thick woody trunk", 230, "mango"),
    ("Shrub", "many woody stems", 120, "hibiscus"),
    ("Herb", "soft green stem", 70, "mint"),
    ("Grass", "soft, hollow stem", 60, "wild grass"),
    ("Climber", "thin stem, climbs", 200, "money plant"),
    ("Creeper", "thin stem, creeps", 30, "pumpkin"),
]

@fig
def plant_kinds():
    f = Fig("plant_kinds")
    W = 170
    tops = {}
    for i, (kind, stem, h, ex) in enumerate(KINDS):
        x = i * W
        f.seg(P(x - 70, 0), P(x + 70, 0), color=WOOD, w=3)           # the ground
        if kind == "Tree":
            box(f, x - 9, 0, 18, h - 90, fill=WOOD)
            for dx, dy, r in ((0, h - 45, 55), (-40, h - 70, 38), (40, h - 70, 38)):
                disc(f, P(x + dx, dy), r, DARK)
            for a in (-110, -90, -70):                              # roots going deep
                f.seg(P(x, 0), along(P(x, 0), a, 34), color=WOOD, w=3)
            top = h - 45 + 55
        elif kind == "Shrub":
            for dx in (-30, -12, 8, 28):
                f.seg(P(x + dx * 0.3, 0), P(x + dx, h - 40), color=WOOD, w=4)
            for dx, dy in ((-32, h - 28), (0, h - 16), (30, h - 28), (-14, h - 40), (16, h - 40)):
                disc(f, P(x + dx, dy), 20, DARK)
            disc(f, P(x - 10, h - 20), 6, RED); disc(f, P(x + 22, h - 34), 6, RED)
            top = h - 16 + 20
        elif kind == "Herb":
            f.seg(P(x, 0), P(x, h), color=DARK, w=3)
            for k, y in enumerate(range(18, h, 16)):
                leaf_at(f, P(x, y), 30 if k % 2 else 150, size=12)
            top = h
        elif kind == "Grass":
            for k in range(-3, 4):
                f.seg(P(x + k * 4, 0), P(x + k * 14, h - abs(k) * 6), color=DARK, w=3)
            top = h
        elif kind == "Climber":
            box(f, x + 24, 0, 8, h + 10, fill=WOOD)                     # a pole to climb on
            pts = [P(x + 28 + 12 * math.sin(y / 14), y) for y in range(0, h + 1, 4)]
            for a, b in zip(pts, pts[1:]):
                f.seg(a, b, color=DARK, w=2.5)
            for k, p in enumerate(pts[6::6]):
                leaf_at(f, p, 160 if k % 2 else 20, size=10)
            assert all(abs(p[0] - (x + 28)) <= 12.01 for p in pts)      # it wraps round the pole
            top = h
        else:                                                         # creeper: along the ground
            pts = [P(x - 60 + t, 6 + 4 * math.sin(t / 10)) for t in range(0, 121, 4)]
            for a, b in zip(pts, pts[1:]):
                f.seg(a, b, color=DARK, w=2.5)
            for k, p in enumerate(pts[4::5]):
                leaf_at(f, p, 70 if k % 2 else 110, size=10)
            disc(f, P(x + 30, 16), 15, "#ffb74d")                     # a pumpkin lying on the ground
            assert max(p[1] for p in pts) < 12                        # it never leaves the ground
            top = h
        tops[kind] = top
        f.text(P(x, -52), kind, bold=True, size=17)
        f.text(P(x, -72), stem, size=12, color=GIVEN)
        f.text(P(x, -90), "e.g. " + ex, size=12)
    assert tops["Tree"] > tops["Shrub"] > tops["Herb"] and tops["Creeper"] < tops["Herb"]
    return f

# ---------------------------------------------------------------- the plant sorter
# Each question node: (question, yes-branch, no-branch). A string is a kind.
SORTER = ("Is the stem hard and woody?",
          ("One thick trunk?", "Tree", "Shrub"),
          ("Can it stand up by itself?",
           ("Long, thin, flat leaves?", "Grass", "Herb"),
           ("Does it climb on a support?", "Climber", "Creeper")))
# plant: answers to the questions it meets on its way down, and the kind the notes give it
EXAMPLES = {
    "mango": ([True, True], "Tree"), "neem": ([True, True], "Tree"), "rose": ([True, False], "Shrub"),
    "tulsi": ([True, False], "Shrub"), "mint": ([False, True, False], "Herb"),
    "wheat": ([False, True, True], "Grass"), "money plant": ([False, False, True], "Climber"),
    "pumpkin": ([False, False, False], "Creeper"), "marigold": ([False, True, False], "Herb"),
}

def walk(answers):
    node = SORTER
    for a in answers:
        node = node[1] if a else node[2]
    assert isinstance(node, str), answers
    return node

@fig
def plant_sorter():
    f = Fig("plant_sorter")
    for name, (ans, kind) in EXAMPLES.items():
        assert walk(ans) == kind, name
    def q(c, text):
        w = len(text) * 8.4 + 24
        box(f, c[0] - w / 2, c[1] - 20, w, 40, fill=SKY)
        f.text(add(c, (0, 0)), text, bold=True, size=14)
    def leaf_box(c, kind):
        box(f, c[0] - 58, c[1] - 20, 116, 40, fill=LEAF)
        f.text(c, kind, bold=True, size=16, color=INK)
    def edge(a, b, yes):
        f.seg(add(a, (0, -20)), add(b, (0, 20)), color=HELP, w=1.8)
        m = mul(add(add(a, (0, -20)), add(b, (0, 20))), 0.5)
        f.text(add(m, (-22 if yes else 22, 4)), "yes" if yes else "no", bold=True, size=13, color=ANS if yes else ASK)
    def draw(node, c, spread):
        if isinstance(node, str):
            leaf_box(c, node); return
        q(c, node[0])
        for yes, child in ((True, node[1]), (False, node[2])):
            cc = P(c[0] + (-spread if yes else spread), c[1] - 100)
            edge(c, cc, yes)
            draw(child, cc, spread / 2)
    draw(SORTER, P(0, 0), 270)
    return f

# ---------------------------------------------------------------- parts of a tomato plant
PARTS = ["roots", "stem", "leaf", "flower", "fruit", "seed"]

def tomato(f, labelled):
    G = P(0, 0)
    f.seg(P(-120, 0), P(120, 0), color=WOOD, w=3)
    box(f, -120, -70, 240, 70, fill=SOIL, color=SOIL)
    roots = [along(G, a, L) for a, L in ((-60, 55), (-80, 62), (-100, 60), (-125, 50), (-145, 40))]
    for r in roots:
        f.seg(G, r, color=WOOD, w=2.4)
    stem_top = P(0, 250)
    f.seg(G, stem_top, color=DARK, w=5)
    anchors = {"roots": roots[1], "stem": P(0, 60)}
    for k, y in enumerate((90, 140, 190)):
        a = 30 if k % 2 == 0 else 150
        f.seg(P(0, y), along(P(0, y), a, 60), color=DARK, w=3)
        for t in (25, 45, 62):
            leaf_at(f, along(P(0, y), a, t), a + 50, size=11)
            leaf_at(f, along(P(0, y), a, t), a - 50, size=11)
        if k == 2:
            anchors["leaf"] = along(along(P(0, y), a, 62), a - 50, 22)
    # flowers at the top
    fl = P(-20, 262)
    f.seg(stem_top, fl, color=DARK, w=2)
    for a in range(0, 360, 72):
        f.poly(ellipse(along(fl, a, 9), 9, 4, rot=a, n=12), fill=YEL)
    disc(f, fl, 4, "#fbc02d")
    anchors["flower"] = along(fl, 180, 18)
    # a fruit hanging off the lowest branch
    fr = along(P(0, 90), 30, 55)
    f.seg(along(P(0, 90), 30, 40), add(fr, (0, -14)), color=DARK, w=2)
    disc(f, add(fr, (0, -34)), 22, RED)
    anchors["fruit"] = add(fr, (22, -34))
    # a cut fruit beside the plant, showing its seeds
    cut = P(230, 150)
    disc(f, cut, 34, "#ff8a80")
    seeds = [add(cut, (dx, dy)) for dx, dy in ((-13, 9), (0, 14), (13, 9), (-13, -9), (0, -14), (13, -9))]
    for sd in seeds:
        f.poly(ellipse(sd, 4.5, 3, n=10), fill="#fff9c4")
    f.text(add(cut, (0, -52)), "a cut tomato", size=12, color=HELP)
    anchors["seed"] = seeds[2]
    assert set(anchors) == set(PARTS)
    # roots, stem and flower are labelled on the left; leaf, fruit and seed on the right
    where = {"flower": P(-150, 290), "stem": P(-150, 60), "roots": P(-150, -40),
             "leaf": P(160, 250), "fruit": P(160, 50), "seed": P(320, 200)}
    for i, part in enumerate(PARTS):
        tip, lab = anchors[part], where[part]
        assert (lab[0] < 0) == (part in ("flower", "stem", "roots"))
        f.seg(lab, tip, color=GIVEN, w=1.4)
        f.dot(tip, color=GIVEN)
        text = part if labelled else chr(ord("A") + i)
        anc = "end" if lab[0] < 0 else "start"
        f.label(add(lab, (-6 if anc == "end" else 6, 0)), text, anchor=anc, bold=True, size=17, color=ANS if labelled else INK)
    return f

@fig
def tomato_parts_quiz():
    return tomato(Fig("tomato_parts_quiz"), labelled=False)

@fig
def tomato_parts():
    return tomato(Fig("tomato_parts"), labelled=True)

# ---------------------------------------------------------------- four leaves
def outline(fn, n=60):
    return [fn(2 * math.pi * k / n) for k in range(n)]

def size_of(ps):
    xs = [p[0] for p in ps]; ys = [p[1] for p in ps]
    return max(xs) - min(xs), max(ys) - min(ys)

@fig
def leaf_shapes():
    f = Fig("leaf_shapes")
    # peepal: a heart shape that ends in a long thin tip (pointing up)
    def peepal(t):
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        return P(x * 3.6, -y * 3.6 + 40)
    pe = outline(peepal)
    tipbase = max(pe, key=lambda p: p[1])
    # mango: long and narrow, pointed both ends
    mango = [P(26 * math.sin(t) * abs(math.sin(t)) ** 0.2 + 190, 100 * math.cos(t) + 40) for t in [2 * math.pi * k / 60 for k in range(60)]]
    # lotus: almost a full circle, stalk joins in the middle
    lotus = [P(400 + 70 * math.cos(t), 40 + 70 * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(60)]]
    w, h = size_of(pe); assert 0.8 < w / h < 1.3
    w, h = size_of(mango); assert h / w > 3, (w, h)            # long and thin
    w, h = size_of(lotus); assert abs(w - h) < 1               # round
    f.poly(pe, fill=DARK)
    f.seg(tipbase, add(tipbase, (0, 40)), color=INK, w=2)       # the long drip tip
    f.seg(P(0, -40), P(0, tipbase[1]), color="#2e7d32", w=1.5)
    f.seg(P(0, -40), P(0, -70), color=WOOD, w=3)
    f.poly(mango, fill=DARK)
    f.seg(P(190, -60), P(190, 140), color="#2e7d32", w=1.5)
    f.seg(P(190, -60), P(190, -85), color=WOOD, w=3)
    f.poly(lotus, fill=LEAF)
    for a in range(0, 360, 30):
        f.seg(P(400, 40), along(P(400, 40), a, 64), color="#2e7d32", w=1.2)
    disc(f, P(400, 40), 5, DARK)
    # khejri: one stalk with tiny leaflets in pairs
    stalk = [P(590, y) for y in range(-60, 141, 1)]
    f.seg(stalk[0], stalk[-1], color=WOOD, w=2.5)
    leaflets = 0
    for y in range(-30, 131, 16):
        for s in (-1, 1):
            f.poly(ellipse(P(590 + s * 12, y), 10, 4, n=12), fill=DARK)
            leaflets += 1
    assert leaflets >= 16                                     # many tiny leaflets, not one big blade
    for x, name, note in ((0, "Peepal", "heart-shaped, long tip"), (190, "Mango", "long and thin"),
                          (400, "Lotus", "big and round"), (590, "Khejri", "many tiny leaflets")):
        f.text(P(x, -110), name, bold=True, size=17)
        f.label(P(x, -132), note, size=13, color=GIVEN)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
