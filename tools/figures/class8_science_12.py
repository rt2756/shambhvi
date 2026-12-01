"""Figures for class 8 science Ch 12, How Nature Works in Harmony. Food chains and webs are drawn from an edge
list `eats[(food, eater)]` with arrows pointing from food to eater (the way energy flows), and `chains()` asserts every
chain starts at a producer; the pond study multiplies the + / - signs of direct effects along the path fish ->
dragonfly larvae -> pollinators -> seeds to get the indirect effect (asserted +); the pyramid's bars shrink upwards
with the counts (asserted)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, BROWN, BLUE, RED, GREY, YEL = "#a5d6a7", "#d7ccc8", "#bbdefb", "#e53935", "#90a4ae", "#fff59d"

def arrow(f, a, b, color=INK, w=1.8, head=8, gap=0):
    d = dirto(a, b)
    a2, b2 = along(a, d, gap), along(b, d + 180, gap)
    f.seg(a2, b2, color=color, w=w)
    for s in (1, -1): f.seg(along(b2, d + 180 + 25 * s, head), b2, color=color, w=w)

def box(f, c, text, w=None, fill="#ffffff", size=11):
    w = w or max(60, len(text) * size * 0.6 + 16)
    f.poly([P(c[0] - w / 2, c[1] - 14), P(c[0] + w / 2, c[1] - 14), P(c[0] + w / 2, c[1] + 14), P(c[0] - w / 2, c[1] + 14)], fill=fill)
    f.label(c, text, size=size, bold=True)
    return w

PRODUCERS = {"grass", "grasses", "millet", "plants", "grass and plants", "St John's wort"}

def chains(eats, start):
    """All food chains from producer `start` following food -> eater edges."""
    out = []
    def go(path):
        nxt = [e for (fd, e) in eats if fd == path[-1]]
        if not nxt: out.append(path); return
        for n in nxt: go(path + [n])
    go([start])
    assert start in PRODUCERS
    return out

def chain_fig(name, items, fills):
    f = Fig(name)
    x = 0; cs = []
    for t, fl in zip(items, fills):
        w = box(f, P(x, 0), t, fill=fl); cs.append((x, w)); x += w + 46
    for (x1, w1), (x2, w2) in zip(cs, cs[1:]):
        arrow(f, P(x1 + w1 / 2 + 2, 0), P(x2 - w2 / 2 - 2, 0))
    f.label(P(x / 2 - 23, -30), "arrow = 'is eaten by' (food and energy pass along it)", size=10, color=GREY)
    return f

@fig
def food_chain():
    return chain_fig("food_chain", ["grass", "grasshopper", "frog", "snake", "eagle"], [GREEN, YEL, YEL, "#ffcc80", "#ffab91"])

@fig
def levels():
    """Individual -> population -> community -> ecosystem, each inside the next."""
    f = Fig("levels")
    specs = [(200, 130, "ecosystem: community + air, water, soil, sunlight", "#e3f2fd"),
             (150, 92, "community: all the populations together", "#e8f5e9"),
             (95, 56, "population: many of one kind", "#fff8e1"),
             (40, 24, "individual", "#ffffff")]
    prev = None
    for w, h, lab, fill in specs:
        f.poly([P(-w, -h), P(w, -h), P(w, h), P(-w, h)], fill=fill)
        f.label(P(0, h - 12), lab, size=10, bold=True)
        if prev: assert w < prev
        prev = w
    return f

@fig
def pond_study():
    """Pond with fish: fish eat dragonfly larvae (-), dragonflies eat pollinators (-), pollinators help plants make seeds (+).
    The product of the signs along the path gives the indirect effect of fish on seeds: (-)(-)(+) = +."""
    f = Fig("pond_study")
    nodes = {"fish": P(0, 0), "dragonflies": P(170, 0), "bees, butterflies": P(360, 0), "seeds of nearby plants": P(570, 0)}
    links = [("fish", "dragonflies", -1), ("dragonflies", "bees, butterflies", -1), ("bees, butterflies", "seeds of nearby plants", +1)]
    ws = {n: box(f, c, n, fill=BLUE if n == "fish" else (YEL if "seed" not in n else GREEN)) for n, c in nodes.items()}
    sign = 1
    for a, b, s in links:
        pa, pb = nodes[a], nodes[b]
        arrow(f, P(pa[0] + ws[a] / 2 + 2, 0), P(pb[0] - ws[b] / 2 - 2, 0), color=RED if s < 0 else "#2e7d32", w=2.2)
        f.label(P((pa[0] + ws[a] / 2 + pb[0] - ws[b] / 2) / 2, 16), "fewer" if s < 0 else "more", size=10, bold=True, color=RED if s < 0 else "#2e7d32")
        sign *= s
    assert sign == +1
    f.seg(P(0, -30), P(570, -30), color="#2e7d32", w=1.6, dash="5,4"); arrow(f, P(540, -30), P(570, -26), color="#2e7d32", w=1.6)
    f.label(P(285, -46), "overall: more fish → more seeds (an indirect effect)", size=11, bold=True, color="#2e7d32")
    return f

@fig
def pyramid():
    """Activity 12.7: in a crop field, many millet plants, fewer mice, very few eagles: a pyramid of numbers."""
    f = Fig("pyramid")
    counts = [("millet plants", 30), ("mice", 8), ("eagle", 1)]
    assert counts[0][1] > counts[1][1] > counts[2][1]
    y = 0
    for name, n in counts:
        w = 40 + n * 10
        f.poly([P(-w / 2, y), P(w / 2, y), P(w / 2, y + 34), P(-w / 2, y + 34)], fill=GREEN if "millet" in name else (YEL if "mice" in name else "#ffab91"))
        f.label(P(0, y + 17), f"{name}: {n}", size=11, bold=True)
        y += 34
    f.label(P(0, -16), "level 1: producers, then herbivores, then carnivores", size=10, color=GREY)
    return f

WEB = [("grasses", "hare"), ("grasses", "grasshopper"), ("grasses", "mouse"), ("grasshopper", "frog"), ("grasshopper", "bird"),
       ("mouse", "snake"), ("mouse", "owl"), ("mouse", "fox"), ("frog", "snake"), ("hare", "fox"), ("hare", "hawk"),
       ("snake", "hawk"), ("bird", "hawk"), ("bird", "owl")]

@fig
def food_web():
    f = Fig("food_web")
    pos = {"grasses": P(200, 0), "hare": P(40, 90), "grasshopper": P(200, 90), "mouse": P(360, 90),
           "frog": P(120, 180), "bird": P(260, 180), "fox": P(0, 270), "snake": P(140, 270), "owl": P(380, 270), "hawk": P(220, 350)}
    ws = {n: box(f, c, n, fill=GREEN if n == "grasses" else "#ffffff", size=10) for n, c in pos.items()}
    for a, b in WEB:
        pa, pb = pos[a], pos[b]
        d = dirto(pa, pb)
        arrow(f, along(pa, d, 16), along(pb, d + 180, 16), color=GREY, w=1.4, head=6)
    cs = chains(WEB, "grasses")
    assert len(cs) >= 6 and all(c[0] == "grasses" for c in cs)
    return f

@fig
def cascade():
    """One change leads to another: pollution kills pond plants -> less oxygen -> fish die -> more insects -> pests on crops."""
    f = Fig("cascade")
    steps = ["pollution kills pond plants", "less oxygen in water", "fish die", "more insects", "crops damaged by pests", "more pesticides used"]
    for i, s in enumerate(steps):
        y = -i * 44
        box(f, P(0, y), s, w=230, fill="#fff3e0" if i < len(steps) - 1 else "#ffcdd2", size=11)
        if i: arrow(f, P(0, y + 44 - 14), P(0, y + 14))
    return f

@fig
def relationships():
    """Mutualism (+ +), commensalism (+ 0), parasitism (+ -)."""
    f = Fig("relationships")
    rows = [("mutualism", "bee gets nectar", "+", "flower gets pollinated", "+"),
            ("commensalism", "orchid gets support", "+", "tree is unaffected", "0"),
            ("parasitism", "tick feeds on blood", "+", "dog is harmed", "−")]
    for i, (name, a, sa, b, sb) in enumerate(rows):
        y = -i * 50
        f.label(P(0, y), name, anchor="start", size=12, bold=True)
        box(f, P(230, y), f"{a} ({sa})", w=190, fill="#e8f5e9", size=10)
        box(f, P(450, y), f"{b} ({sb})", w=190, fill="#e8f5e9" if sb == "+" else ("#ffffff" if sb == "0" else "#ffcdd2"), size=10)
    return f

@fig
def interactions():
    """Three kinds of interaction in a pond habitat."""
    f = Fig("interactions")
    cols = [("biotic ↔ abiotic", ["earthworms live in moist soil", "a fish lays eggs in water", "plants use sunlight"]),
            ("abiotic ↔ abiotic", ["sunlight warms the day", "sunlight evaporates water", "wind makes ripples"]),
            ("biotic ↔ biotic", ["a frog eats insects", "a water snake eats fish", "frogs and fish compete"])]
    for i, (head, items) in enumerate(cols):
        x = i * 210
        box(f, P(x, 0), head, w=190, fill=BLUE, size=11)
        for j, t in enumerate(items):
            f.label(P(x, -34 - j * 22), t, size=10)
    return f

@fig
def q9_web():
    """Q9: Sun -> grass and plants -> hare and deer; hare -> fox and eagle."""
    f = Fig("q9_web")
    eats = [("grass and plants", "hare"), ("grass and plants", "deer"), ("hare", "fox"), ("hare", "eagle")]
    pos = {"Sun": P(150, 210), "grass and plants": P(150, 140), "hare": P(60, 70), "deer": P(240, 70), "fox": P(0, 0), "eagle": P(120, 0)}
    ws = {n: box(f, c, n, fill=YEL if n == "Sun" else (GREEN if "grass" in n else "#ffffff"), size=10) for n, c in pos.items()}
    arrow(f, P(150, 196), P(150, 156))
    for a, b in eats:
        arrow(f, P(pos[a][0], pos[a][1] - 15), P(pos[b][0], pos[b][1] + 15))
    cs = chains(eats, "grass and plants")
    assert ["grass and plants", "hare", "fox"] in cs
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
