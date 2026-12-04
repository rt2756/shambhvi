"""Figures for class 10 science Ch 13, Our environment. Drawn from our own coordinates and numbers.
Food chains and the food web come from edge lists `(food, eater)`; every chain is asserted to start at a producer.
The energy ladder computes each level as 10% of the one below (1% of sunlight for the producers) and the bars are asserted
to shrink upwards; the magnification picture gives each animal the pesticide of every organism it eats (5 each) and
asserts the dot counts 1, 5, 25; the ozone equations are checked atom by atom; the nutrient cycle is a closed loop while
energy enters once and leaves as heat (asserted)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from chem import balanced
from class9_science_2 import arrow, blob, box, GREY, BLUE, RED, GREEN, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PLANT, HERB, CARN, TOP, SUN = "#c8e6c9", "#fff59d", "#ffcc80", "#ffab91", "#ffe082"
PRODUCERS = {"trees", "grass", "water plants", "grass and shrubs", "grain crops"}

def chains(eats, start):
    """All food chains from producer `start`, following food -> eater edges to an animal nobody eats."""
    assert start in PRODUCERS
    out = []
    def go(path):
        nxt = [e for (fd, e) in eats if fd == path[-1]]
        if not nxt: out.append(path); return
        for n in nxt:
            assert n not in path       # no loops in a food web
            go(path + [n])
    go([start])
    return out

def fill_for(level):
    return [PLANT, HERB, CARN, TOP, TOP][min(level, 4)]

def larrow(f, a, b, lab, col=INK, side=1, size=10, off=12):
    arrow(f, a, b, color=col, w=1.8)
    m = mul(add(a, b), 0.5); d = dirto(a, b)
    f.label(along(m, d + 90 * side, off), lab, size=size, color=col, bold=True)


@fig
def food_chains():
    """Three chains side by side, each drawn upwards from its producer."""
    f = Fig("food_chains")
    cols = [("in a forest", ["trees", "deer", "tiger"]),
            ("in a grassland", ["grass", "grasshopper", "frog", "snake", "eagle"]),
            ("in a pond", ["water plants", "water insects", "small fish", "heron"])]
    for i, (where, items) in enumerate(cols):
        x = i * 190
        eats = list(zip(items, items[1:]))
        assert chains(eats, items[0]) == [items]
        for k, t in enumerate(items):
            box(f, P(x, k * 62), t, w=140, h=30, fill=fill_for(k), size=11)
            if k: arrow(f, P(x, (k - 1) * 62 + 16), P(x, k * 62 - 16), w=1.8)
        f.label(P(x, -34), where, size=12, bold=True, color=GIVEN)
    f.label(P(190, 4 * 62 + 36), "arrow = 'is eaten by': food and energy pass along it", size=11, color=GREY)
    return f


@fig
def trophic_levels():
    """A stepped pyramid: four trophic levels with what each is and an example from the grassland chain."""
    f = Fig("trophic_levels")
    rows = [("1st level: producers", "grass", PLANT, 440),
            ("2nd level: primary consumers (herbivores)", "grasshopper", HERB, 380),
            ("3rd level: secondary consumers (small carnivores)", "frog", CARN, 320),
            ("4th level: tertiary consumers (large carnivores)", "snake", TOP, 260)]
    prev = None
    for k, (name, eg, fl, w) in enumerate(rows):
        y = k * 46
        if prev: assert w < prev
        prev = w
        f.poly([P(-w / 2, y), P(w / 2, y), P(w / 2, y + 40), P(-w / 2, y + 40)], fill=fl)
        f.label(P(0, y + 27), name, size=11, bold=True)
        f.label(P(0, y + 12), "e.g. " + eg, size=10, color="#455a64")
    f.label(P(0, 4 * 46 + 14), "fewer individuals and less energy at each step up", size=11, color=GIVEN, bold=True)
    return f


WEB = [("grass", "grasshopper"), ("grass", "rabbit"), ("grass", "deer"), ("grass", "mouse"),
       ("grasshopper", "frog"), ("grasshopper", "small bird"), ("mouse", "snake"), ("mouse", "owl"),
       ("frog", "snake"), ("small bird", "hawk"), ("snake", "hawk"), ("rabbit", "fox"), ("rabbit", "hawk"),
       ("deer", "tiger"), ("fox", "tiger")]

@fig
def food_web():
    f = Fig("food_web")
    pos = {"grass": P(270, 0),
           "grasshopper": P(20, 90), "mouse": P(260, 90), "rabbit": P(400, 90), "deer": P(540, 90),
           "frog": P(-40, 180), "small bird": P(110, 180), "fox": P(450, 200),
           "snake": P(100, 270), "owl": P(350, 270),
           "hawk": P(220, 370), "tiger": P(540, 330)}
    for n, c in pos.items():
        box(f, c, n, w=104, h=28, fill=PLANT if n == "grass" else "#ffffff", size=10)
    for a, b in WEB:
        pa, pb = pos[a], pos[b]
        d = dirto(pa, pb)
        # leave each box from its edge: boxes are 104 x 28
        def edge(p, ang):
            ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            t = min(52 / abs(ux) if abs(ux) > 1e-9 else 1e9, 14 / abs(uy) if abs(uy) > 1e-9 else 1e9)
            return along(p, ang, t + 3)
        arrow(f, edge(pa, d), edge(pb, d + 180), color=GREY, w=1.4, head=6)
    cs = chains(WEB, "grass")
    assert len(cs) == 7 and max(len(c) for c in cs) == 5
    f.label(P(270, -34), f"{len(cs)} food chains, all starting from grass, woven into one web", size=11, color=GIVEN, bold=True)
    return f


def energy_levels(sun=1_000_000):
    levels = [("sunlight falling on the leaves", sun)]
    levels.append(("producers (green plants)", sun // 100))          # plants keep about 1%
    for name in ("herbivores", "carnivores", "top carnivores"):
        levels.append((name, levels[-1][1] // 10))                     # each level keeps about 10% of the one below
    return levels

@fig
def energy_flow():
    f = Fig("energy_flow")
    levels = energy_levels()
    assert [e for _, e in levels] == [1_000_000, 10_000, 1_000, 100, 10]
    fills = [SUN, PLANT, HERB, CARN, TOP]
    widths = [520 - 90 * k for k in range(len(levels))]
    assert all(a > b for a, b in zip(widths, widths[1:]))
    for k, ((name, e), fl, w) in enumerate(zip(levels, fills, widths)):
        y = k * 70
        f.poly([P(-w / 2, y), P(w / 2, y), P(w / 2, y + 34), P(-w / 2, y + 34)], fill=fl)
        f.label(P(0, y + 17), f"{name}: {e:,} units", size=11, bold=True)
        if k:
            arrow(f, P(0, y - 36), P(0, y - 2), w=1.8)
            f.label(P(8, y - 19), "1%" if k == 1 else "10%", anchor="start", size=10, bold=True, color=GIVEN)
            # heat lost on the right
            arrow(f, P(w / 2 + 4, y + 17), P(w / 2 + 70, y + 17), color=RED, w=1.6, head=6)
            f.label(P(w / 2 + 74, y + 17), "lost as heat, used in work", anchor="start", size=10, color=RED)
    f.label(P(0, 5 * 70 + 4), "energy only goes up the ladder, never back down", size=11, bold=True, color=GIVEN)
    return f


@fig
def nutrient_cycle():
    """Matter goes round; energy comes in as sunlight and leaves as heat."""
    f = Fig("nutrient_cycle")
    nodes = {"producers": (P(-170, 60), PLANT), "consumers": (P(170, 60), HERB),
             "decomposers": (P(170, -90), "#d7ccc8"), "nutrients in soil, water, air": (P(-170, -90), "#e3f2fd")}
    loop = ["producers", "consumers", "decomposers", "nutrients in soil, water, air", "producers"]
    labels = ["eaten", "dead bodies, wastes", "broken down", "taken up by roots"]
    assert loop[0] == loop[-1]       # matter: a closed loop
    for n, (c, col) in nodes.items():
        box(f, c, n, w=200, h=34, fill=col, size=11)
    for (a, b), lab in zip(zip(loop, loop[1:]), labels):
        pa, pb = nodes[a][0], nodes[b][0]
        d = dirto(pa, pb)
        hor = abs(math.cos(math.radians(d))) > 0.5
        gap = 104 if hor else 20
        larrow(f, along(pa, d, gap), along(pb, d + 180, gap), lab, col=INK, side=1 if hor else (-1 if pa[0] > 0 else 1), size=10, off=12 if hor else 16)
    # energy: in once, out as heat
    box(f, P(-170, 170), "sunlight (energy in)", w=200, h=30, fill=SUN, size=11)
    arrow(f, P(-170, 154), P(-170, 79), color=ORANGE, w=2.2)
    for a, b, lp in ((P(-90, 78), P(-60, 125), P(-40, 132)), (P(250, 78), P(280, 125), P(300, 132)), (P(170, -108), P(170, -150), P(170, -164))):
        arrow(f, a, b, color=RED, w=1.6, head=6)
        f.label(lp, "heat out", size=10, color=RED, bold=True)
    f.label(P(0, -192), "matter goes round and round; energy passes through once", size=11, bold=True, color=GIVEN)
    return f


@fig
def magnification():
    """Each eater keeps the pesticide of every organism it eats (5 each here), so the dots multiply: 1, 5, 25."""
    f = Fig("magnification")
    EATS = 5
    rows = [("a water plant", PLANT), ("a small fish (eats 5 plants)", HERB), ("a big fish-eating bird (eats 5 fish)", TOP)]
    for k, (name, fl) in enumerate(rows):
        dots = EATS ** k
        assert dots == [1, 5, 25][k]
        y = k * 90
        cols = min(dots, 13)
        nrows = -(-dots // cols)
        w = cols * 14 + 20
        h = nrows * 14 + 14
        f.poly([P(-w / 2, y), P(w / 2, y), P(w / 2, y + h), P(-w / 2, y + h)], fill=fl)
        for j in range(dots):
            r, c = divmod(j, cols)
            f.dot(P(-(cols - 1) * 7 + c * 14, y + h - 14 - r * 14), color=RED)
        f.label(P(120, y + h / 2), f"{name}: {dots} unit{'s' if dots > 1 else ''} of pesticide", anchor="start", size=11, bold=True)
        if k: arrow(f, P(0, y - 54), P(0, y - 4), w=1.8)
    f.label(P(0, -20), "the pesticide is not broken down or passed out, so it piles up", size=11, color=GIVEN, bold=True)
    return f


def atoms(f, c, n, col="#90caf9"):
    """n oxygen atoms touching in a row, centred at c; returns n."""
    for i in range(n):
        p = add(c, ((i - (n - 1) / 2) * 22, 0))
        blob(f, p, 12, 12, col)
        f.label(p, "O", size=11, bold=True)
    return n

@fig
def ozone_formation():
    f = Fig("ozone_formation")
    assert balanced("O2 -> O + O") and balanced("O + O2 -> O3")
    # line 1: O2 --UV--> O + O
    left = atoms(f, P(0, 60), 2)
    arrow(f, P(40, 60), P(130, 60), w=2); f.label(P(85, 76), "UV", size=12, bold=True, color="#7b1fa2")
    right = atoms(f, P(160, 60), 1) + atoms(f, P(230, 60), 1)
    f.label(P(195, 60), "+", size=16, bold=True)
    assert left == right == 2
    f.label(P(380, 60), "UV splits an O₂ molecule into two O atoms", anchor="start", size=11)
    # line 2: O + O2 -> O3
    left = atoms(f, P(0, 0), 1) + atoms(f, P(70, 0), 2)
    f.label(P(30, 0), "+", size=16, bold=True)
    arrow(f, P(110, 0), P(180, 0), w=2)
    right = atoms(f, P(230, 0), 3, col="#b39ddb")
    assert left == right == 3
    f.label(P(380, 0), "a free O atom joins an O₂ molecule: ozone, O₃", anchor="start", size=11)
    return f


@fig
def ozone_shield():
    """Left: with a full ozone layer most UV is absorbed. Right: a thinned layer lets more through."""
    f = Fig("ozone_shield")
    for i, (title, thick, through) in enumerate([("ozone layer intact", 40, 1), ("ozone layer thinned", 12, 4)]):
        x0 = i * 330
        f.seg(P(x0, 0), P(x0 + 280, 0), color="#6d4c41", w=3)            # ground
        f.poly([P(x0, 120), P(x0 + 280, 120), P(x0 + 280, 120 + thick), P(x0, 120 + thick)], fill="#d1c4e9")
        f.label(P(x0 + 140, 120 + thick / 2), "ozone", size=10, bold=True, color="#4527a0")
        rays = 5
        assert through <= rays
        for r in range(rays):
            x = x0 + 30 + r * 55
            if r < rays - through:
                arrow(f, P(x, 240), P(x, 124 + thick), color="#7b1fa2", w=1.8, head=6)    # stopped in the layer
            else:
                arrow(f, P(x, 240), P(x, 6), color="#7b1fa2", w=1.8, head=6)              # reaches the ground
        f.label(P(x0 + 140, 256), "UV from the Sun", size=11, bold=True, color="#7b1fa2")
        f.label(P(x0 + 140, -18), title + f": {through} of {rays} rays reach the ground", size=11, bold=True)
    f.label(P(-6, 0), "ground level", anchor="end", size=10, color=GREY)
    f.label(P(-6, 140), "about 15–35 km up", anchor="end", size=10, color=GREY)
    return f


@fig
def waste_paths():
    """Separate at source: biodegradable → compost; non-biodegradable → recycle or safe disposal."""
    f = Fig("waste_paths")
    box(f, P(0, 120), "household waste", w=200, h=32, fill="#eceff1", size=12)
    box(f, P(-180, 40), "biodegradable (green bin)", w=230, h=32, fill=PLANT, size=11)
    box(f, P(180, 40), "non-biodegradable (blue bin)", w=240, h=32, fill="#bbdefb", size=11)
    arrow(f, P(-40, 103), P(-140, 57), w=1.8); arrow(f, P(40, 103), P(140, 57), w=1.8)
    f.label(P(-180, 4), "peels, leftover food, tea leaves, leaves", size=10, color=GREY)
    f.label(P(180, 4), "plastic, glass, metal, foil strips", size=10, color=GREY)
    box(f, P(-180, -50), "compost pit → manure for soil", w=230, h=30, fill="#fff8e1", size=11)
    box(f, P(180, -50), "recycle, or dispose of safely", w=240, h=30, fill="#fff8e1", size=11)
    arrow(f, P(-180, -10), P(-180, -33), w=1.8); arrow(f, P(180, -10), P(180, -33), w=1.8)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
