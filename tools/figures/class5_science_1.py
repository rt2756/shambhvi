"""Figures for class 5 science Ch 1, Water: the essence of life. Our own drawings.
The glass-and-teaspoon strip has 200 / 5 = 40 equal cells with exactly one coloured (asserted: freshwater is
1/40 = 2.5 % of the glass); the state diagram is built from a table of changes and asserts that every
heating change has an opposite cooling change; the land cross-section of south India puts the highest point
nearer the west coast (asserted), so the long slope runs east and the rivers on it reach the Bay of Bengal;
the soak test lets in rain in proportion to the open ground drawn (asserted: lawn > paved > concrete)."""
from class5_science_kit import *

OUT = out_dir(1)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn


@fig
def glass_teaspoon():
    f = Fig("glass_teaspoon")
    total, fresh = 200, 5
    n = total // fresh
    assert n * fresh == total and n == 40 and abs(fresh / total - 0.025) < 1e-12
    # the glass
    f.poly([P(0, 0), P(70, 0), P(80, 150), P(-10, 150)], fill="#ffffff")
    f.poly([P(1, 1), P(69, 1), P(77, 130), P(-7, 130)], fill=WATER, color=WATER)
    f.label(P(35, -16), "all water: 200 ml", size=12, bold=True)
    # the spoon
    blob(f, P(180, 30), 22, 12, WATER, color=INK); f.seg(P(202, 32), P(270, 50), w=4)
    f.label(P(200, -16), "freshwater: 5 ml", size=12, bold=True)
    # the strip of 40 cells
    cw = 9
    for k in range(n):
        rect(f, -10 + k * cw, -70, -10 + (k + 1) * cw, -50, fill=BLUE if k == 0 else "#e0e0e0", color="#9e9e9e")
    f.label(P(-10, -88), "40 equal spoonfuls make the glass: only 1 of them is fresh (1 in 40)", anchor="start", size=11)
    return f


@fig
def ice_glass():
    f = Fig("ice_glass")
    f.poly([P(0, 0), P(80, 0), P(90, 140), P(-10, 140)], fill="#eceff1")
    for (x, y) in ((15, 20), (45, 25), (30, 55), (60, 60), (20, 90), (55, 95)):
        rect(f, x - 12, y - 12, x + 12, y + 12, fill=ICE, color="#4fc3f7")
    for (x, y) in ((-6, 40), (-3, 85), (88, 50), (86, 100), (-8, 120), (90, 25)):
        drop(f, P(x, y), r=4)
    for k, y in enumerate((40, 80, 120)):
        arrow(f, P(-120, y), P(-20, y), color=GREY, w=1.5)
    f.label(P(-125, 150), "air around the glass has", anchor="start", size=11)
    f.label(P(-125, 135), "invisible water vapour", anchor="start", size=11)
    f.label(P(180, 90), "cold glass cools the air", anchor="middle", size=11)
    f.label(P(180, 74), "touching it: vapour turns", anchor="middle", size=11)
    f.label(P(180, 58), "into droplets OUTSIDE", anchor="middle", size=11, bold=True)
    return f


CHANGES = [("ice (solid)", "water (liquid)", "melting", "heat"), ("water (liquid)", "vapour (gas)", "evaporation", "heat"),
           ("water (liquid)", "ice (solid)", "freezing", "cool"), ("vapour (gas)", "water (liquid)", "condensation", "cool")]


@fig
def state_changes():
    f = Fig("state_changes")
    pos = {"ice (solid)": P(0, 0), "water (liquid)": P(240, 0), "vapour (gas)": P(480, 0)}
    fills = {"ice (solid)": ICE, "water (liquid)": WATER, "vapour (gas)": "#f5f5f5"}
    for k, c in pos.items(): box(f, c, k, w=150, h=40, fill=fills[k], size=12)
    for a, b, name, how in CHANGES:
        assert any(x == b and y == a and h != how for x, y, _, h in CHANGES), name
        up = how == "heat"
        y = 20 if up else -20
        pa, pb = pos[a], pos[b]
        s = 1 if pb[0] > pa[0] else -1
        arrow(f, P(pa[0] + 75 * s, y), P(pb[0] - 75 * s, y), color=RED if up else BLUE)
        f.label(P((pa[0] + pb[0]) / 2, y + (14 if up else -14)), f"{name} ({'heat' if up else 'cool'})", size=11,
                color=RED if up else BLUE, bold=True)
    return f


@fig
def bag_cycle():
    f = Fig("bag_cycle")
    rect(f, 0, 0, 200, 240, fill="#fafafa")
    f.poly([P(1, 1), P(199, 1), P(199, 70), P(1, 70)], fill=WATER, color=WATER)
    f.label(P(100, 30), "coloured water", size=11, bold=True)
    sun(f, P(260, 210), r=20)
    for k in range(3): arrow(f, P(235, 190 - k * 10), P(205, 170 - k * 30), color=ORANGE, w=1.5)
    for x in (25, 50, 75):
        arrow(f, P(x, 80), P(x, 170), color=RED, w=1.6, head=6)
    f.label(P(85, 110), "1. warms, evaporates", anchor="start", size=10, color=RED, bold=True)
    for x in (30, 60, 90, 120, 150, 175):
        drop(f, P(x, 220), r=4)
    f.label(P(90, 196), "2. vapour cools: droplets", size=10, color=BLUE, bold=True)
    for y in (200, 160, 120):
        drop(f, P(188, y), r=4)
    arrow(f, P(178, 215), P(178, 85), color=BLUE, w=1.6, head=6)
    f.label(P(172, 150), "3. drops run down", anchor="end", size=10, color=BLUE, bold=True)
    f.label(P(100, -18), "a sealed bag on a sunny window", size=12, bold=True)
    return f


@fig
def water_cycle():
    f = Fig("water_cycle")
    f.poly([P(-260, 0), P(-40, 0), P(-40, 40), P(-260, 40)], fill=WATER, color=WATER)
    f.label(P(-150, 20), "sea", size=12, bold=True)
    f.poly([P(-40, 40), P(80, 40), P(160, 140), P(220, 40), P(260, 40), P(260, 0), P(-40, 0)], fill=LEAF)
    f.poly([P(140, 115), P(160, 140), P(180, 115)], fill="#ffffff")
    f.seg(P(170, 118), P(110, 46), color=BLUE, w=4); f.seg(P(110, 46), P(-30, 42), color=BLUE, w=4); f.label(P(150, 70), "river", size=11, color=BLUE)
    rect(f, -20, 6, 240, 14, fill="#64b5f6", color="#64b5f6"); f.label(P(110, -8), "groundwater", size=10, color=BLUE)
    sun(f, P(-230, 220))
    for x in (-200, -140, -80):
        arrow(f, P(x, 46), P(x + 10, 150), color=RED, w=1.6, head=6)
    f.label(P(-250, 110), "evaporation", anchor="start", size=11, color=RED, bold=True)
    for cx in (-60, 40, 130): cloud(f, P(cx, 196))
    f.label(P(-60, 240), "vapour cools: clouds (condensation)", size=11, bold=True)
    for x in (20, 40, 60): f.seg(P(x, 168), P(x - 6, 140), color=BLUE, w=1.4)
    f.label(P(40, 124), "rain", size=10, color=BLUE)
    f.label(P(185, 165), "snow, hail", anchor="start", size=10)
    arrow(f, P(60, 90), P(60, 18), color=BLUE, w=1.4, head=6); f.label(P(66, 80), "soaks in", anchor="start", size=10, color=BLUE)
    return f


SURFACES = [("concrete road", 0.0), ("paved path", 0.3), ("green lawn", 0.9)]


@fig
def soak_test():
    f = Fig("soak_test")
    prev = -1
    for i, (name, open_frac) in enumerate(SURFACES):
        ox = i * 190
        rect(f, ox, 0, ox + 160, 60, fill=SOIL)
        if name.startswith("concrete"):
            rect(f, ox, 60, ox + 160, 72, fill="#9e9e9e")
        elif name.startswith("paved"):
            for k in range(4): rect(f, ox + k * 40 + 4, 60, ox + k * 40 + 32, 72, fill="#bdbdbd")
        else:
            for k in range(16): f.seg(P(ox + 5 + k * 10, 60), P(ox + 8 + k * 10, 74), color=GREEN, w=2)
        soak = round(4 * open_frac)          # arrows going down = how much water gets in
        run = 4 - soak
        assert soak + run == 4 and open_frac > prev
        prev = open_frac
        for k in range(4): drop(f, P(ox + 20 + k * 40, 110), r=4)
        for k in range(soak): arrow(f, P(ox + 20 + k * 40, 90), P(ox + 20 + k * 40, 20), color=BLUE, w=1.6, head=6)
        if run: arrow(f, P(ox + 30, 82), P(ox + 150, 82), color=RED, w=1.6, head=6)
        f.label(P(ox + 80, -14), name, size=12, bold=True)
        f.label(P(ox + 80, -30), "most water soaks in" if soak >= 3 else ("some soaks in" if soak else "runs off, none soaks in"), size=10,
                color=BLUE if soak else RED)
    return f


# a west-east cross-section of south India (heights only roughly to shape)
PROFILE = [(0, 0), (30, 0), (60, 160), (90, 140), (200, 110), (320, 80), (440, 40), (520, 0), (560, 0)]


@fig
def land_slope():
    f = Fig("land_slope")
    pts = [P(x, y) for x, y in PROFILE]
    top = max(PROFILE, key=lambda p: p[1])
    assert top[0] - 30 < 520 - top[0], "the highest ground must be nearer the west coast"
    assert all(PROFILE[k][1] >= PROFILE[k + 1][1] for k in range(2, len(PROFILE) - 1)), "east of the hills the land only goes down"
    f.poly([P(0, -30)] + pts + [P(560, -30)], fill=SAND)
    rect(f, -60, -30, 30, 0, fill=WATER, color=WATER); rect(f, 520, -30, 620, 0, fill=WATER, color=WATER)
    f.label(P(-15, -15), "Arabian Sea", size=10, bold=True); f.label(P(570, -15), "Bay of Bengal", size=10, bold=True)
    f.label(P(60, 180), "Western Ghats (high)", size=11, bold=True)
    arrow(f, P(110, 160), P(480, 60), color=BLUE, w=2.5)
    f.label(P(320, 140), "long, gentle slope: rivers flow EAST", size=11, color=BLUE, bold=True)
    arrow(f, P(50, 130), P(25, 20), color=BLUE, w=2)
    f.label(P(-40, 90), "short, steep:", size=10, color=BLUE); f.label(P(-40, 76), "small streams west", size=10, color=BLUE)
    f.label(P(280, -50), "west  ←  a slice across south India  →  east", size=11)
    return f


@fig
def wax_drop():
    f = Fig("wax_drop")
    for i, (name, waxed) in enumerate([("plain paper", False), ("paper coloured with wax crayon", True)]):
        ox = i * 260
        rect(f, ox, 0, ox + 200, 20, fill="#fff8e1" if not waxed else "#ffcc80")
        if waxed:
            blob(f, P(ox + 100, 34), 16, 14, WATER, color=BLUE)
            f.label(P(ox + 100, 70), "drop stays round, rolls off", size=11, color=BLUE, bold=True)
        else:
            f.poly([P(ox + 60, 20), P(ox + 140, 20), P(ox + 130, 26), P(ox + 70, 26)], fill=WATER, color=BLUE)
            rect(f, ox + 66, 4, ox + 134, 19, fill="#bbdefb", color="#bbdefb")
            f.label(P(ox + 100, 70), "drop spreads and soaks in", size=11, color=BLUE, bold=True)
        f.label(P(ox + 100, -16), name, size=12, bold=True)
    return f


CHAIN = ["water plants, algae", "insects, tadpoles", "small fish", "big fish", "heron, otter, crocodile"]


@fig
def food_chain():
    f = Fig("food_chain")
    for k, name in enumerate(CHAIN):
        box(f, P(k * 170, 0), name, w=150, h=36, fill=LEAF if k == 0 else WATER if k < 4 else SAND, size=11)
        if k: arrow(f, P(k * 170 - 95, 0), P(k * 170 - 75, 0), color=GREEN, w=2)
    f.label(P(340, 34), "arrow = \"is eaten by\"", size=11, color=GREEN, bold=True)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
