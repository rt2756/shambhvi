"""Figures for class 7 science Ch 10, Life Processes in Plants. One rule drives every starch and oxygen result:
`makes_starch(light, chlorophyll, co2, water)` is true only when all four are present (photosynthesis), and a
plant gives off oxygen only when it photosynthesises. The pots, the patchy leaf, the half-leaf-in-a-bottle and
the Q7 answers are all computed from it; iodine colours come from the class 7 Ch 9 `iodine_colour` rule."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class7_science_9 import iodine_colour

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, PALE, YELLOWISH, BROWN, POT, WATER, SUN = "#43a047", "#c5e1a5", "#dce775", "#8d6e63", "#bf6f3f", "#bbdefb", "#ffb300"

def makes_starch(light, chlorophyll, co2, water): return light and chlorophyll and co2 and water

def arrow(f, a, b, color=INK, w=1.8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, 8), b, color=color, w=w)

def sun(f, c, r=16):
    f.poly([along(c, 30 * k, r if k % 2 else r * 0.65) for k in range(12)], fill=SUN)

def pot_plant(f, x, light, water):
    """Grows tall and green with light and water; pale and leggy in the dark; wilts without water."""
    f.poly([P(x - 30, 0), P(x + 30, 0), P(x + 38, 50), P(x - 38, 50)], fill=POT)
    if not water:                                             # wilted
        f.seg(P(x, 50), P(x + 6, 80), color=BROWN, w=3); f.seg(P(x + 6, 80), P(x + 30, 70), color=BROWN, w=3)
        for p in (P(x + 18, 64), P(x + 34, 64)): f.poly([along(p, 45 * k, 6) for k in range(8)], fill="#a1887f")
        return "wilted"
    green = makes_starch(light, True, True, water)
    h = 120 if green else 150                                 # dark: thin, stretched, pale
    f.seg(P(x, 50), P(x, 50 + h), color=GREEN if green else YELLOWISH, w=4 if green else 2)
    for i in range(5 if green else 3):
        y = 70 + i * h / 5
        for s in (1, -1): f.poly([along(P(x + s * 16, y), 30 * k, 12 if green else 7) for k in range(12)], fill=GREEN if green else YELLOWISH)
    return "healthy" if green else "pale"

@fig
def pots():
    f = Fig("pots")
    got = []
    for i, (lab, light, water) in enumerate([("A", True, True), ("B", True, False), ("C", False, True)]):
        x = i * 170
        got.append(pot_plant(f, x, light, water))
        if light: sun(f, P(x + 50, 210))
        f.label(P(x, -18), f"Pot {lab}", size=13, bold=True)
        f.label(P(x, -34), ("sunlight" if light else "dark") + ", " + ("watered" if water else "no water"), size=11)
        f.label(P(x, -50), {"healthy": "grows well, green", "wilted": "dries up", "pale": "thin, pale, yellowish"}[got[-1]], size=11, bold=True)
    assert got == ["healthy", "wilted", "pale"]
    return f

def leaf(f, c, fills, label):
    """A leaf as two halves: fills = (outer colour, inner colour)."""
    x, y = c
    outline = [P(x - 70, y)] + [P(x - 70 + 140 * t / 10, y + 40 * (1 - (2 * t / 10 - 1) ** 2)) for t in range(1, 10)] + [P(x + 70, y)] + \
              [P(x - 70 + 140 * t / 10, y - 40 * (1 - (2 * t / 10 - 1) ** 2)) for t in range(9, 0, -1)]
    f.poly(outline, fill=fills[0])
    f.poly([along(P(x, y), 30 * k, 20) for k in range(12)], fill=fills[1])
    f.seg(P(x - 70, y), P(x - 95, y - 10), color=BROWN, w=2)
    f.label(P(x, y - 56), label, size=12, bold=True)

@fig
def patchy_leaf():
    """Outer part green (chlorophyll), centre patch white (no chlorophyll)."""
    f = Fig("patchy_leaf")
    leaf(f, P(0, 0), (GREEN, "#ffffff"), "before: green with a white patch")
    for j, light in enumerate([True, False]):
        outer = iodine_colour(makes_starch(light, True, True, True))
        inner = iodine_colour(makes_starch(light, False, True, True))
        fills = (outer if outer != "#ef8f2f" else "#f6d7b0", inner if inner != "#ef8f2f" else "#f6d7b0")
        leaf(f, P(200 + j * 200, 0), fills, "plant kept in sunlight" if light else "plant kept in the dark")
    assert makes_starch(True, True, True, True) and not makes_starch(True, False, True, True) and not makes_starch(False, True, True, True)
    f.label(P(300, 70), "after the iodine test: blue-black = starch", size=12, bold=True)
    return f

@fig
def half_leaf():
    f = Fig("half_leaf")
    f.poly([P(-60, 0), P(60, 0), P(60, 120), P(30, 150), P(-30, 150), P(-60, 120)], fill="#ffffff")
    f.poly([P(-60, 0), P(60, 0), P(60, 30), P(-60, 30)], fill="#e1f5fe", color="#e1f5fe")
    f.text(P(0, 14), "caustic soda", size=10)
    f.poly([P(-18, 150), P(18, 150), P(16, 168), P(-16, 168)], fill="#d7ccc8")
    inside = iodine_colour(makes_starch(True, True, False, True))
    outside = iodine_colour(makes_starch(True, True, True, True))
    f.poly([P(0, 160), P(-20, 130), P(0, 70), P(20, 130)], fill="#f6d7b0" if inside != "#1a237e" else inside)
    f.poly([P(0, 160), P(-24, 190), P(0, 250), P(24, 190)], fill=outside)
    f.seg(P(0, 250), P(0, 270), color=BROWN, w=2)
    f.label(P(40, 220), "outside: blue-black (starch)", anchor="start", size=11, bold=True)
    f.label(P(40, 100), "inside: no starch (no carbon dioxide)", anchor="start", size=11, bold=True)
    assert outside != inside
    return f

def oxygen_setup(f, x, light):
    f.poly([P(x - 60, 0), P(x + 60, 0), P(x + 60, 110), P(x - 60, 110)], fill=WATER, color=WATER)
    f.seg(P(x - 60, 130), P(x - 60, 0)); f.seg(P(x + 60, 130), P(x + 60, 0)); f.seg(P(x - 60, 0), P(x + 60, 0))
    f.seg(P(x - 40, 10), P(x - 8, 60), w=1.8); f.seg(P(x + 40, 10), P(x + 8, 60), w=1.8)
    f.seg(P(x - 8, 60), P(x - 8, 100), w=1.8); f.seg(P(x + 8, 60), P(x + 8, 100), w=1.8)
    f.poly([P(x - 8, 100), P(x + 8, 100), P(x + 8, 170), P(x - 8, 170)], fill=WATER, color=WATER)        # inverted tube full of water
    f.seg(P(x - 8, 100), P(x - 8, 170), w=1.8); f.seg(P(x + 8, 100), P(x + 8, 170), w=1.8); f.seg(P(x - 8, 170), P(x + 8, 170), w=1.8)
    for dx in (-20, -8, 4, 16): f.seg(P(x + dx, 6), P(x + dx + 4, 34), color=GREEN, w=3)
    oxygen = makes_starch(light, True, True, True)
    if oxygen:
        for y in (44, 62, 82, 104, 128): f.circle(P(x + (y % 7) - 3, y), 3, color="#1e88e5", w=1.2)
        f.poly([P(x - 7, 148), P(x + 7, 148), P(x + 7, 169), P(x - 7, 169)], fill="#ffffff", color="#ffffff")   # gas collected at the top
        f.label(P(x + 14, 158), "gas", anchor="start", size=10)
        sun(f, P(x + 80, 160))
    f.label(P(x, -18), "A: in sunlight, bubbles of oxygen" if light else "B: in the dark, no bubbles", size=12, bold=True)
    return oxygen

@fig
def oxygen_bubbles():
    f = Fig("oxygen_bubbles")
    assert oxygen_setup(f, 0, True) and not oxygen_setup(f, 230, False)
    return f

@fig
def photosynthesis():
    f = Fig("photosynthesis")
    leaf(f, P(0, 100), (GREEN, GREEN), "")
    sun(f, P(-170, 220), 24)
    arrow(f, P(-145, 200), P(-50, 125), color=SUN, w=2.4); f.label(P(-150, 170), "sunlight", anchor="end", size=12, bold=True)
    arrow(f, P(150, 190), P(55, 120), color="#78909c", w=2.4); f.label(P(156, 196), "carbon dioxide from the air", anchor="start", size=12, bold=True)
    arrow(f, P(40, 80), P(150, 20), color="#1e88e5", w=2.4); f.label(P(156, 14), "oxygen given out", anchor="start", size=12, bold=True)
    arrow(f, P(-170, -40), P(-75, 92), color="#1e88e5", w=2.4); f.label(P(-176, -48), "water and minerals from the roots", anchor="end", size=12, bold=True)
    f.label(P(0, 100), "chlorophyll", size=12, bold=True, color="#ffffff")
    f.label(P(0, 30), "makes glucose (stored as starch)", size=12, bold=True)
    return f

@fig
def transport():
    f = Fig("transport")
    f.seg(P(0, 0), P(0, 200), color=BROWN, w=8)
    for s, y in ((1, 140), (-1, 170), (1, 196)): f.poly([along(P(s * 34, y), 30 * k, 22) for k in range(12)], fill=GREEN)
    for s in (1, -1): f.seg(P(0, 0), P(s * 40, -50), color=BROWN, w=3); f.seg(P(0, 0), P(s * 14, -60), color=BROWN, w=2)
    arrow(f, P(-20, -30), P(-20, 150), color="#1e88e5", w=2.6); f.label(P(-30, 60), "xylem: water and minerals go UP from the roots", anchor="end", size=12, bold=True)
    arrow(f, P(20, 160), P(20, -30), color="#e65100", w=2.6); f.label(P(30, 60), "phloem: food from the leaves to all parts", anchor="start", size=12, bold=True)
    f.label(P(0, -80), "roots", size=11)
    return f

Q7 = {"(a) sunlight, with CO2": (True, True), "(b) sunlight, no CO2": (True, False),
      "(c) dark, with CO2": (False, True), "(d) dark, no CO2": (False, False)}
assert [k for k, (l, c) in Q7.items() if makes_starch(l, True, c, True)] == ["(a) sunlight, with CO2"]


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
