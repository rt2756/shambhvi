"""Figures for class 6 science Ch 11, Nature's Treasures. The air grid colours 100 squares from the composition table
and asserts 78 + 21 + 1 = 100; the water bar splits the Earth's water by rough shares (about 97 parts salty in 100,
3 fresh, most of the fresh water locked in ice or underground) and asserts the parts add up; the resource tree places
each resource by `renewable(name)`."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREY, RED, BLUE, GREEN = "#90a4ae", "#e53935", "#1e88e5", "#43a047"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def box(f, c, text, w=140, h=30, fill="#ffffff", size=11):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

AIR = [("nitrogen", 78, "#90caf9"), ("oxygen", 21, "#a5d6a7"), ("argon, carbon dioxide and others", 1, "#ffcc80")]

@fig
def air_grid():
    f = Fig("air_grid")
    assert sum(n for _, n, _ in AIR) == 100
    cells = []
    for name, n, col in AIR: cells += [col] * n
    s = 16
    for i, col in enumerate(cells):
        r, c = divmod(i, 10)
        x, y = c * s, -r * s
        f.poly([P(x, y), P(x + s, y), P(x + s, y + s), P(x, y + s)], fill=col, color="#ffffff")
    for j, (name, n, col) in enumerate(AIR):
        y = 10 - j * 24
        f.poly([P(190, y), P(204, y), P(204, y + 14), P(190, y + 14)], fill=col)
        f.label(P(210, y + 7), f"{name}: {n}%", anchor="start", size=11)
    f.label(P(80, 36), "100 squares = all the air", size=11, bold=True)
    return f

@fig
def water_share():
    """Of all the Earth's water, about 97 parts in 100 are salty (oceans and seas); about 3 are fresh, and most of
    that is frozen or underground; only a tiny part is in lakes, rivers and ponds."""
    f = Fig("water_share")
    parts = [("salty: oceans and seas", 97.0, "#90caf9"), ("fresh: ice and snow", 2.0, "#e1f5fe"), ("fresh: underground", 0.9, "#a1887f"), ("fresh: lakes, rivers, ponds", 0.1, GREEN)]
    assert abs(sum(p for _, p, _ in parts) - 100) < 1e-9
    k = 5.0
    x = 0
    for name, p, col in parts:
        w = max(p * k, 6)
        f.poly([P(x, 0), P(x + w, 0), P(x + w, 40), P(x, 40)], fill=col)
        x += w
    f.label(P(240, 20), "97 in every 100 drops are salty", size=12, bold=True)
    f.label(P(505, 70), "the fresh water: mostly ice or underground;", anchor="end", size=10)
    f.label(P(505, 54), "only a tiny part is in lakes and rivers", anchor="end", size=10)
    f.seg(P(497, 44), P(500, 50), color=GREY, w=1)
    return f

@fig
def windmill():
    """Wind turns a firki, and in the same way turns the blades of a windmill, which can grind grain, pump water or make electricity."""
    f = Fig("windmill")
    c = P(0, 60)
    for k in range(4):
        a = 45 + 90 * k
        f.poly([c, along(c, a, 40), along(c, a + 40, 30)], fill=["#ef5350", "#42a5f5", "#66bb6a", "#ffca28"][k])
    f.dot(c); f.seg(c, P(0, -40), color="#8d6e63", w=4)
    f.label(P(0, -60), "firki (pinwheel)", size=11, bold=True)
    ox = 220
    f.poly([P(ox - 12, -40), P(ox + 12, -40), P(ox + 4, 120), P(ox - 4, 120)], fill="#eceff1")
    hub = P(ox, 124)
    for a in (90, 210, 330): f.poly([hub, along(along(hub, a, 70), a + 90, 6), along(hub, a, 74), along(hub, a - 4, 70)], fill="#ffffff")
    f.circle(hub, 6, color=INK, w=2)
    f.label(P(ox, -60), "windmill", size=11, bold=True)
    for y in (40, 80, 120): arrow(f, P(-120, y), P(-70, y), color=BLUE, w=1.6)
    f.label(P(-95, 140), "wind", size=11, color=BLUE)
    return f

@fig
def energy_flow():
    """The Sun feeds us all: sunlight → grass (makes food) → cow (eats grass) → milk for us."""
    f = Fig("energy_flow")
    f.poly([along(P(0, 0), t, 30) for t in range(0, 360, 15)], fill="#ffb300")
    f.label(P(0, 0), "Sun", size=11, bold=True)
    items = [("grass makes food using sunlight", P(220, 0), "#c8e6c9"), ("cow eats grass", P(440, 0), "#fff3e0"), ("we drink milk, eat grains", P(660, 0), "#e3f2fd")]
    prev = P(34, 0)
    for t, c, fill in items:
        box(f, c, t, w=190, fill=fill, size=10)
        arrow(f, prev, P(c[0] - 97, 0), color=RED)
        prev = P(c[0] + 97, 0)
    return f

def renewable(name):
    return name in {"air", "water", "forest", "sunlight", "wind"}

@fig
def resources_tree():
    """Q14: natural resources → renewable (air, water, forest) and non-renewable (fossil fuels: coal, petroleum, natural gas; minerals)."""
    f = Fig("resources_tree")
    box(f, P(0, 0), "natural resources", w=170, fill="#fff8e1")
    box(f, P(-200, -70), "renewable", w=140, fill="#e8f5e9")
    box(f, P(200, -70), "non-renewable", w=150, fill="#ffebee")
    for x in (-200, 200): f.seg(P(0, -15), P(x, -55), color=GREY, w=1.5)
    ren = ["air", "water", "forest"]
    for i, r in enumerate(ren):
        assert renewable(r)
        box(f, P(-280 + i * 80, -140), r, w=70, fill="#ffffff", size=10); f.seg(P(-200, -85), P(-280 + i * 80, -125), color=GREY, w=1)
    box(f, P(200, -140), "fossil fuels", w=130, fill="#ffffff", size=10); f.seg(P(200, -85), P(200, -125), color=GREY, w=1)
    for i, r in enumerate(["coal", "petroleum", "natural gas"]):
        assert not renewable(r)
        box(f, P(100 + i * 100, -210), r, w=90, fill="#ffffff", size=10); f.seg(P(200, -155), P(100 + i * 100, -195), color=GREY, w=1)
    return f

@fig
def stepwell():
    """A stepwell (bawadi / vav): steps lead down to water collected from rain and from seepage through stone-lined walls."""
    f = Fig("stepwell")
    f.poly([P(-200, 0), P(200, 0), P(200, 20), P(-200, 20)], fill="#d7ccc8")
    for k in range(6):
        y = -k * 20; x = 180 - k * 25
        f.poly([P(-x, y - 20), P(x, y - 20), P(x, y), P(-x, y)], fill="#ffe0b2")
    f.poly([P(-55, -120), P(55, -120), P(55, -100), P(-55, -100)], fill="#90caf9", color="#90caf9")
    for x in (-150, 150): arrow(f, P(x, 70), P(x * 0.6, 10), color=BLUE, w=1.6)
    f.label(P(0, 80), "rainwater runs in", size=11, color=BLUE)
    f.label(P(0, -140), "water collects at the bottom; steps lead down to it", size=11)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
