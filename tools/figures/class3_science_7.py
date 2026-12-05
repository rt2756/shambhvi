"""Figures for class 3 World Around Us Ch 7, Water — A Precious Gift.
Where rainwater goes: a cut-away of the ground in which rain soaks into soil and is stored between the rocks
(a well dips into that stored water — asserted to reach below the water line), stands in a puddle on a hard road
and dries in the sun, and runs down a slope into a stream that joins a river. From the river to the tap: the
tank is asserted to stand higher than every tap it feeds (water runs down by itself), and the pump is the only
place water goes up. The water-use bars are drawn to scale from one table (USE) and their lengths asserted.
The birdbath is drawn in centimetres and asserted to be less than 10 cm deep, with stones standing above the
water. The water story chain is drawn from one ordered list (STORY)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WATER, DEEP, SOIL, ROCK, ROAD, GRASS, SUN, CLOUD, WOOD = "#90caf9", "#42a5f5", "#bcaaa4", "#9e9e9e", "#b0bec5", "#a5d6a7", "#fff176", "#cfd8dc", "#a1887f"

def arrow(f, p, q, color=GIVEN, w=2.2):
    f.seg(p, q, color=color, w=w)
    a = dirto(p, q)
    for s in (+1, -1):
        f.seg(q, along(q, a + 180 + 28 * s, 11), color=color, w=w)

def drops(f, x0, x1, y, n, color=DEEP):
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        yy = y + (k % 3) * 14
        f.seg(P(x, yy), P(x - 4, yy - 12), color=color, w=2)

# ---------------------------------------------------------------- where does the rainwater go?
@fig
def where_rain_goes():
    f = Fig("where_rain_goes")
    # clouds and rain over the whole picture
    for cx in (-260, -60, 160):
        for dx, dy, r in ((-30, 0, 24), (0, 12, 30), (30, 0, 24)):
            disc(f, P(cx + dx, 300 + dy), r, CLOUD, color=HELP)
    drops(f, -330, 260, 230, 26)
    # ground: a slope on the left, flat soil in the middle, a road on the right
    surface = [P(-360, 160), P(-200, 60), P(-120, 40), P(80, 40), P(260, 40)]
    ground = surface + [P(260, -200), P(-360, -200)]
    f.poly(ground, fill=SOIL, color=SOIL)
    f.poly([P(-360, -110), P(260, -110), P(260, -200), P(-360, -200)], fill=ROCK, color=ROCK)
    water_line = -95
    # water stored between rocks and soil, underground
    f.poly([P(-360, water_line), P(260, water_line), P(260, -140), P(-360, -140)], fill=WATER, color=WATER)
    for x in range(-340, 260, 46):
        disc(f, P(x, -125 + (x % 3) * 4), 9, ROCK, color=HELP)
    for a, b in zip(surface, surface[1:]):
        f.seg(a, b, color=INK, w=2.5)
    # 1. the slope: water runs down into a stream
    arrow(f, P(-330, 158), P(-235, 96))
    f.poly([P(-200, 60), P(-120, 40), P(-120, 30), P(-200, 50)], fill=DEEP, color=DEEP)
    f.label(P(-300, 190), "1. runs down a slope", anchor="middle", bold=True, size=14, color=GIVEN)
    f.label(P(-160, 14), "stream → river", size=13, color=GIVEN)
    # 2. soil and grass: water soaks in
    for x in (-60, -20, 20):
        for k in range(5):
            f.seg(P(x + k * 3 - 6, 40), P(x + k * 5 - 10, 54), color="#388e3c", w=2)
        arrow(f, P(x, 30), P(x, -60))
    f.label(P(-20, 110), "2. soaks into the soil", bold=True, size=14, color=GIVEN)
    # 3. the hard road: a puddle that dries in the sun
    box(f, 100, 30, 160, 10, fill=ROAD)
    f.poly([P(140, 40), P(220, 40), P(212, 46), P(148, 46)], fill=DEEP, color=DEEP)
    disc(f, P(240, 200), 22, SUN, color="#f9a825")
    for x in (160, 200):
        for k in range(4):
            f.seg(P(x + 4 * math.sin(k), 56 + k * 12), P(x + 4 * math.sin(k + 1), 66 + k * 12), color="#f9a825", w=2)
    f.label(P(180, 140), "3. puddle on a hard road", bold=True, size=14, color=GIVEN)
    f.label(P(180, 122), "dries up in the sun", size=13, color=GIVEN)
    # a well dug down into the underground water
    wx = -250
    well_bottom = -125
    box(f, wx - 16, well_bottom, 32, 100 - well_bottom - 2, fill="#ffffff")   # top of the well wall sits on the slope
    box(f, wx - 16, well_bottom, 32, water_line - well_bottom, fill=WATER)
    assert well_bottom < water_line < 0, "the well must reach down into the stored water"
    f.label(P(wx - 24, -20), "well", anchor="end", bold=True, size=14)
    f.label(P(60, -80), "water stored under the ground, between rocks and soil", size=13, color=INK)
    return f

# ---------------------------------------------------------------- from the river to the tap
@fig
def river_to_tap():
    f = Fig("river_to_tap")
    # river
    f.poly([P(-380, -20), P(-240, -20), P(-240, 10), P(-380, 10)], fill=WATER, color=DEEP)
    f.text(P(-310, -40), "river, lake or well", bold=True, size=14)
    # pump house
    box(f, -200, -20, 70, 60, fill="#ffe0b2")
    f.text(P(-165, 10), "pump", bold=True, size=14)
    f.seg(P(-240, 0), P(-200, 0), color=DEEP, w=5)
    # big pipe up to the tank
    tank = (40, 230)                     # centre of the tank, high up on the roof
    pipe = [P(-130, 0), P(-60, 0), P(-60, 250), P(tank[0] - 50, 250)]
    for a, b in zip(pipe, pipe[1:]):
        f.seg(a, b, color=DEEP, w=6)
    arrow(f, P(-80, 100), P(-80, 180), color=ASK)
    f.label(P(-90, 140), "pumped up", anchor="end", size=13, color=ASK)
    # house
    f.poly([P(-20, -20), P(220, -20), P(220, 180), P(-20, 180)], fill="#fff8e1")
    f.seg(P(-20, 0), P(220, 0), color=HELP, w=1)
    box(f, tank[0] - 50, 190, 100, 80, fill="#64b5f6")
    f.text(P(tank[0], 230), "tank", bold=True, size=15)
    # small pipes down to the taps
    taps = {"kitchen tap": P(10, 90), "bathroom tap": P(150, 40), "wash basin": P(150, 120)}
    f.seg(P(tank[0] + 30, 190), P(tank[0] + 30, 160), color=DEEP, w=3)
    f.seg(P(0, 160), P(160, 160), color=DEEP, w=3)
    for name, t in taps.items():
        assert t[1] < 190, name + " must be lower than the tank"
        x = t[0] + 10 if t[0] < 100 else t[0] + 10
        f.seg(P(x, 160), P(x, t[1] + 10), color=DEEP, w=3)
        f.seg(P(x, t[1] + 10), P(x + 18, t[1] + 10), color=INK, w=4)
        drops(f, x + 16, x + 22, t[1] - 18, 1)
        f.label(P(x + 26, t[1] + 10), name, anchor="start", size=12)
    arrow(f, P(250, 170), P(250, 50), color=ANS)
    f.label(P(258, 110), "flows down by itself", anchor="start", size=13, color=ANS)
    return f

# ---------------------------------------------------------------- how much water? (about)
# what, litres (about) — a tap left running fills about 6 litres a minute
USE = [("brushing with one mug", 1),
       ("brushing, tap running 2 minutes", 12),
       ("bath with one bucket", 15),
       ("shower for 10 minutes", 60)]

@fig
def water_use():
    f = Fig("water_use")
    S = 7                                   # pixels per litre
    for i, (what, L) in enumerate(USE):
        y = -i * 50
        f.label(P(-12, y), what, anchor="end", size=14)
        box(f, 0, y - 14, L * S, 28, fill=WATER, color=DEEP)
        f.label(P(L * S + 8, y), f"about {L} litre" + ("" if L == 1 else "s"), anchor="start", bold=True, size=14, color=GIVEN)
    assert USE[1][1] == 2 * 6                       # 2 minutes of a running tap
    assert USE[3][1] == 10 * 6                      # 10 minutes of a shower
    assert [L for _, L in USE] == sorted(L for _, L in USE)
    f.seg(P(0, 30), P(0, -len(USE) * 50 + 20), color=INK, w=1.6)
    return f

# ---------------------------------------------------------------- a birdbath, cut in half (centimetres)
@fig
def birdbath():
    f = Fig("birdbath")
    K = 12                                   # pixels per centimetre
    depth, width = 8, 40                     # an old shallow bowl: 8 cm deep, 40 cm across
    assert depth < 10
    rim_y, floor_y = 0, -depth * K
    bowl = [P(-width / 2 * K, rim_y), P(-width / 2 * K + 6 * K, floor_y), P(width / 2 * K - 6 * K, floor_y), P(width / 2 * K, rim_y)]
    f.poly(bowl + [P(width / 2 * K + 10, rim_y), P(width / 2 * K - 6 * K + 6, floor_y - 10), P(-width / 2 * K + 6 * K - 6, floor_y - 10), P(-width / 2 * K - 10, rim_y)], fill="#d7a77a")
    water_y = -2 * K                          # filled to 2 cm below the rim
    def x_at(y, side):                        # the inner wall's x at height y
        t = (rim_y - y) / (rim_y - floor_y)
        return side * (width / 2 * K - 6 * K * t)
    f.poly([P(x_at(water_y, -1), water_y), P(x_at(water_y, 1), water_y), P(x_at(floor_y, 1), floor_y), P(x_at(floor_y, -1), floor_y)], fill=WATER, color=DEEP)
    # a big stone in the middle that sticks out of the water, for birds to stand on
    stone_top = water_y + 2 * K
    f.poly([P(-50, floor_y), P(-40, stone_top - 10), P(0, stone_top), P(40, stone_top - 8), P(55, floor_y)], fill=ROCK)
    assert stone_top > water_y
    # small pebbles along one side, making a gentle slope for insects
    for k in range(5):
        disc(f, P(x_at(floor_y, 1) - 28 + k * 12, floor_y + 8 + k * 13), 8, "#bdbdbd", color=HELP)
    # depth marker
    f.seg(P(-width / 2 * K - 40, rim_y), P(-width / 2 * K - 40, floor_y), color=GIVEN, w=1.6)
    f.seg(P(-width / 2 * K - 48, rim_y), P(-width / 2 * K - 32, rim_y), color=GIVEN, w=1.6)
    f.seg(P(-width / 2 * K - 48, floor_y), P(-width / 2 * K - 32, floor_y), color=GIVEN, w=1.6)
    f.label(P(-width / 2 * K - 52, floor_y / 2), f"{depth} cm deep", anchor="end", bold=True, size=14, color=GIVEN)
    f.label(P(0, stone_top + 30), "a big stone to stand on", bold=True, size=14)
    f.seg(P(x_at(floor_y, 1) + 20, floor_y + 40), P(x_at(floor_y, 1) + 90, floor_y - 30), color=HELP, w=1.2)
    f.label(P(x_at(floor_y, 1) + 94, floor_y - 34), "small pebbles: a slope for insects", anchor="start", size=13)
    f.label(P(-120, water_y - 40), "fresh water", size=13, color=DEEP, bold=True)
    return f

# ---------------------------------------------------------------- the water story
STORY = ["Rain falls", "Fills streams, rivers, ponds, lakes, wells and groundwater",
         "We bring it home", "We store it", "We use it", "Used water: reuse it for plants or flushing"]

@fig
def water_story():
    f = Fig("water_story")
    assert STORY[0].startswith("Rain") and "reuse" in STORY[-1]
    pos = []
    for i, step in enumerate(STORY):
        col, row = i % 3, i // 3
        x = col * 250 if row == 0 else (2 - col) * 250        # snake: left to right, then right to left
        y = -row * 130
        pos.append(P(x, y))
        box(f, x - 105, y - 40, 210, 80, fill=WATER if i < 5 else GRASS)
        words = step.split()
        lines, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 22:
                lines.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        for k, ln in enumerate(lines):
            f.text(P(x, y + 10 * (len(lines) - 1) - 20 * k), ln, bold=(k == 0 and len(lines) == 1), size=14)
        f.text(P(x - 92, y + 28), str(i + 1), bold=True, size=13, color=GIVEN)
    for a, b in zip(pos, pos[1:]):
        if a[1] == b[1]:
            s = 1 if b[0] > a[0] else -1
            arrow(f, P(a[0] + s * 107, a[1]), P(b[0] - s * 107, b[1]))
        else:
            arrow(f, P(a[0], a[1] - 42), P(b[0], b[1] + 42))
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
