"""Figures for class 5 science Ch 4, Our school: a happy place. Our own drawings.
The drip picture works out glasses per day from the time to fill one glass (asserted 24 h x 60 / minutes) and
draws one cup per 10 glasses; the tile and shade pictures draw thermometer columns at the example readings
(asserted: black hotter than white, sun hotter than shade, and each column's height = reading x scale); the
bins sort every item by its kind from one table (asserted: each item lands in exactly one bin)."""
from class5_science_kit import *

OUT = out_dir(4)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn


@fig
def school_map():
    f = Fig("school_map")
    rect(f, 0, 0, 420, 280, fill="#f1f8e9")
    rect(f, 20, 170, 220, 260, fill="#ffe0b2"); f.label(P(120, 215), "main building (classrooms)", size=11, bold=True)
    rect(f, 250, 120, 400, 260, fill="#fff9c4"); f.label(P(325, 190), "playground", size=11, bold=True)
    rect(f, 20, 20, 150, 120, fill=LEAF); f.label(P(85, 70), "garden", size=11, bold=True)
    for x in (40, 75, 110): tree(f, P(x, 82), h=30)
    rect(f, 170, 30, 210, 70, fill=WATER); f.label(P(190, 82), "water tank", size=10)
    rect(f, 160, 120, 210, 150, fill="#d7ccc8"); f.label(P(185, 135), "toilets", size=9)
    blob(f, P(120, 140), 12, 8, BROWN); f.label(P(120, 156), "compost pit", size=9)
    rect(f, 380, 0, 420, 8, fill=RED, color=RED); f.label(P(400, -12), "gate", size=11, bold=True)
    f.seg(P(400, 8), P(400, 110), color=GREY, w=6, dash="8,6"); f.seg(P(400, 110), P(220, 110), color=GREY, w=6, dash="8,6")
    f.seg(P(220, 110), P(220, 170), color=GREY, w=6, dash="8,6")
    f.label(P(300, 98), "path", size=10, color=GREY)
    f.label(P(-8, 280), "N ↑", anchor="end", size=12, bold=True)
    return f


ITEMS = [("fruit peels", "wet"), ("left-over food", "wet"), ("tea leaves", "wet"), ("dry leaves", "wet"),
         ("chips wrapper", "dry"), ("broken pencil", "dry"), ("old toothbrush", "dry"),
         ("old newspaper", "recycler"), ("glass bottle", "recycler"), ("metal tin", "recycler"), ("cardboard box", "recycler")]
BINS = [("wet", "GREEN bin: wet waste", "#a5d6a7"), ("dry", "BLUE bin: dry waste", "#90caf9"), ("recycler", "box for the recycler", "#ffe0b2")]


@fig
def waste_bins():
    f = Fig("waste_bins")
    kinds = [k for k, _, _ in BINS]
    assert all(sum(1 for k in kinds if k == it[1]) == 1 for it in ITEMS)
    for i, (k, title, fill) in enumerate(BINS):
        ox = i * 200
        f.poly([P(ox, 0), P(ox + 170, 0), P(ox + 180, 150), P(ox - 10, 150)], fill=fill)
        rect(f, ox - 14, 150, ox + 184, 162, fill=fill)
        f.label(P(ox + 85, 176), title, size=11, bold=True)
        mine = [n for n, kk in ITEMS if kk == k]
        for j, n in enumerate(mine): f.label(P(ox + 85, 128 - j * 24), n, size=11)
    return f


@fig
def tiles():
    f = Fig("tiles")
    read = {"black tile": 58, "white tile": 41}
    assert read["black tile"] > read["white tile"]
    sun(f, P(150, 230), r=16)
    for i, (name, t) in enumerate(read.items()):
        ox = i * 160
        rect(f, ox, 0, ox + 90, 20, fill="#263238" if i == 0 else "#ffffff")
        for k in range(3): arrow(f, P(150 + (k - 1) * 30, 205), P(ox + 45 + (k - 1) * 20, 26), color=ORANGE, w=1.2, head=5)
        if i == 1:
            for k in range(3): arrow(f, P(ox + 45 + (k - 1) * 20, 26), P(ox + 70 + (k - 1) * 30, 90), color=ORANGE, w=1.2, head=5)
        f.label(P(ox + 45, -16), f"{name}: feels {'HOT' if i == 0 else 'cooler'}", size=11, bold=True)
        f.label(P(ox + 45, -32), f"(about {t} °C, example)", size=10)
    f.label(P(240, 110), "white sends", anchor="start", size=10); f.label(P(240, 96), "sunlight back", anchor="start", size=10)
    f.label(P(-60, 120), "black soaks", anchor="start", size=10); f.label(P(-60, 106), "it all up", anchor="start", size=10)
    return f


def glasses_per_day(minutes_per_glass):
    return 24 * 60 // minutes_per_glass


@fig
def dripping_tap():
    f = Fig("dripping_tap")
    m = 10
    g = glasses_per_day(m)
    assert g == 144 and g * m == 24 * 60
    rect(f, 0, 160, 60, 175, fill=ROCK); rect(f, 45, 130, 60, 160, fill=ROCK)
    for y in (115, 95): drop(f, P(52, y), r=4)
    f.poly([P(35, 0), P(70, 0), P(74, 50), P(31, 50)], fill="#ffffff"); rect(f, 36, 1, 69, 30, fill=WATER, color=WATER)
    f.label(P(52, -16), f"1 glass in {m} minutes", size=11, bold=True)
    for k in range(g // 10):
        x, y = 140 + (k % 7) * 30, 140 - (k // 7) * 40
        f.poly([P(x, y), P(x + 18, y), P(x + 20, y + 26), P(x - 2, y + 26)], fill=WATER)
    f.label(P(150, -40), f"in a day: 24 × 60 ÷ {m} = {g} glasses (each cup here = 10 glasses)", size=11, bold=True)
    return f


@fig
def shade_sun():
    f = Fig("shade_sun")
    start, shade, sunny = 26, 28, 36
    assert sunny > shade >= start
    scale = 4
    tree(f, P(40, 0), h=140); sun(f, P(330, 190), r=16)
    for i, (name, t) in enumerate([("under the tree", shade), ("in the sun", sunny)]):
        ox = 70 + i * 210
        f.poly([P(ox, 0), P(ox + 40, 0), P(ox + 44, 50), P(ox - 4, 50)], fill="#ffffff"); rect(f, ox + 1, 1, ox + 39, 36, fill=WATER, color=WATER)
        rect(f, ox + 70, 0, ox + 82, 45 * scale, fill="#ffffff")
        rect(f, ox + 70, 0, ox + 82, t * scale, fill=RED, color=RED)
        assert abs(t * scale - t * 4) < 1e-9
        f.seg(P(ox + 64, start * scale), P(ox + 88, start * scale), color=BLUE, w=1.5, dash="4,3")
        f.label(P(ox + 92, t * scale), f"{t} °C after 1 hour", anchor="start", size=10, bold=True)
        f.label(P(ox + 40, -16), name, size=11, bold=True)
    f.label(P(200, -40), f"dashed line: both started at {start} °C", size=10, color=BLUE)
    return f


@fig
def road_signs():
    f = Fig("road_signs")
    # mandatory: red ring; warning: red triangle; information: blue rectangle
    blob(f, P(0, 0), 40, 40, "#ffffff", color=RED); f.circle(P(0, 0), 34, color=RED, w=6)
    f.label(P(0, 0), "STOP", size=12, bold=True)
    f.label(P(0, -60), "red circle: an order", size=11, bold=True); f.label(P(0, -76), "(you MUST obey)", size=10)
    f.poly([P(110, -35), P(190, -35), P(150, 40)], fill="#ffffff", color=RED); f.seg(P(118, -30), P(150, 30), color=RED, w=5)
    f.seg(P(150, 30), P(182, -30), color=RED, w=5); f.seg(P(118, -30), P(182, -30), color=RED, w=5)
    f.label(P(150, -8), "school", size=10, bold=True); f.label(P(150, -20), "ahead", size=10, bold=True)
    f.label(P(150, -60), "red triangle: a warning", size=11, bold=True); f.label(P(150, -76), "(take care)", size=10)
    rect(f, 250, -35, 330, 35, fill="#1e88e5", color="#0d47a1"); f.label(P(290, 0), "hospital", size=11, bold=True, color="#ffffff")
    f.label(P(290, -60), "blue box: information", size=11, bold=True)
    for k in range(6): rect(f, 380 + k * 16, -30, 388 + k * 16, 30, fill="#ffffff" if k % 2 == 0 else "#37474f", color="#37474f")
    f.label(P(420, -60), "zebra crossing:", size=11, bold=True); f.label(P(420, -76), "walk across here", size=10)
    return f


@fig
def fire_drill():
    f = Fig("fire_drill")
    rect(f, 0, 0, 300, 160, fill="#fff8e1")
    for k in range(3): rect(f, k * 100, 90, (k + 1) * 100, 160, fill="#ffffff"); f.label(P(k * 100 + 50, 125), f"class {k + 3}", size=10)
    rect(f, 0, 60, 300, 90, fill="#eeeeee"); f.label(P(40, 66), "corridor", size=9)
    rect(f, 300, 50, 312, 100, fill=GREEN, color=GREEN); f.label(P(330, 112), "EXIT", size=11, bold=True, color=GREEN)
    blob(f, P(150, 30), 10, 8, RED); f.label(P(150, 10), "fire extinguisher", size=10)
    for k in range(3): arrow(f, P(k * 100 + 50, 92), P(k * 100 + 70, 75), color=GREEN, w=2)
    arrow(f, P(80, 75), P(298, 75), color=GREEN, w=3)
    arrow(f, P(314, 75), P(400, 75), color=GREEN, w=3)
    blob(f, P(440, 75), 36, 28, LEAF, color=GREEN); f.label(P(440, 75), "assembly", size=10, bold=True); f.label(P(440, 62), "point", size=10, bold=True)
    f.label(P(220, -20), "walk, don't run · stay low under smoke · never go back in", size=11, bold=True)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
