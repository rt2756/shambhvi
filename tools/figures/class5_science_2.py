"""Figures for class 5 science Ch 2, Journey of a river. Our own drawings.
The Godavari strip map places the source, tributaries, dams, sanctuaries and the delta in order along a
1,465 km line (asserted: positions increase from source to sea and stay inside the length); the
perennial/seasonal chart draws twelve monthly bars from a table and asserts the seasonal river is dry
in the dry months while the perennial one never is; the filter's layers go from coarse to fine downwards
(asserted by grain size)."""
from class5_science_kit import *

OUT = out_dir(2)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

LENGTH = 1465
# (km from source, label, side) — positions are rough, only their order matters
STOPS = [(0, "source: Trimbakeshwar, Nashik (Western Ghats)", "T"), (330, "Manjira joins", "B"),
         (560, "Sriram Sagar dam", "T"), (640, "Kawal Tiger Reserve", "B"), (830, "Pranhita joins", "T"),
         (1000, "Indravati joins", "T"), (1150, "Sabari joins", "B"), (1300, "Polavaram dam", "T"),
         (1440, "delta, Coringa mangroves", "B")]
STATES = [(0, 560, "Maharashtra"), (560, 1000, "Telangana"), (1000, LENGTH, "Andhra Pradesh")]


@fig
def godavari_route():
    f = Fig("godavari_route")
    k = 0.6
    xs = [s[0] for s in STOPS]
    assert xs == sorted(xs) and xs[-1] <= LENGTH
    f.seg(P(0, 0), P(LENGTH * k, 0), color=BLUE, w=6)
    rect(f, LENGTH * k, -40, LENGTH * k + 70, 40, fill=WATER, color=WATER)
    f.label(P(LENGTH * k + 35, 0), "Bay of", size=10, bold=True); f.label(P(LENGTH * k + 35, -14), "Bengal", size=10, bold=True)
    for i, (km, lab, side) in enumerate(STOPS):
        x = km * k
        if "joins" in lab:
            y0 = 60 if side == "T" else -60
            arrow(f, P(x - 40, y0), P(x, 3 if side == "T" else -3), color=BLUE, w=2)
        else:
            f.dot(P(x, 0), color=RED)
        ly = (35 + 14 * (i % 2)) if side == "T" else (-35 - 14 * (i % 2))
        if "joins" in lab: ly = 70 if side == "T" else -70
        f.label(P(x, ly), lab, size=10, bold=True, anchor="start" if i == 0 else ("end" if i == len(STOPS) - 1 else "middle"))
    for a, b, name in STATES:
        f.seg(P(a * k, -100), P(b * k - 4, -100), color=GREY, w=3)
        f.label(P((a + b) / 2 * k, -114), name, size=11)
    f.label(P(LENGTH * k / 2, 110), f"Godavari: about {LENGTH} km from source to sea (not to scale)", size=12, bold=True)
    return f


FLOW = {"perennial (Godavari)": [3, 2, 2, 2, 3, 6, 10, 10, 8, 5, 4, 3],
        "seasonal stream": [0, 0, 0, 0, 0, 3, 7, 7, 4, 1, 0, 0]}
MONTHS = "JFMAMJJASOND"


@fig
def river_types():
    f = Fig("river_types")
    dry = [0, 1, 2, 3, 4, 10, 11]
    assert all(v > 0 for v in FLOW["perennial (Godavari)"])
    assert all(FLOW["seasonal stream"][m] == 0 for m in dry)
    for row, (name, vals) in enumerate(FLOW.items()):
        oy = -row * 140
        for m, v in enumerate(vals):
            rect(f, m * 26, oy, m * 26 + 20, oy + v * 9, fill=BLUE if v else "#ffffff")
            f.label(P(m * 26 + 10, oy - 10), MONTHS[m], size=10)
        f.seg(P(-4, oy), P(12 * 26, oy))
        f.label(P(330, oy + 40), name, anchor="start", size=12, bold=True)
    f.label(P(150, 115), "how much water flows each month (rains come June to September)", size=11)
    return f


@fig
def dissolve_test():
    f = Fig("dissolve_test")
    for i, (name, oily) in enumerate([("sugar: dissolves, water stays clear", False), ("oil: does not dissolve, floats on top", True)]):
        ox = i * 230
        f.poly([P(ox, 0), P(ox + 80, 0), P(ox + 90, 150), P(ox - 10, 150)], fill="#ffffff")
        rect(f, ox + 1, 1, ox + 79 + 6, 110, fill="#e3f2fd", color="#e3f2fd")
        if oily:
            rect(f, ox - 4, 110, ox + 86, 124, fill="#ffe082", color="#ffb300")
            for x in (15, 45, 65): blob(f, P(ox + x, 70 - x / 3), 5, 4, "#ffe082", color="#ffb300")
        f.label(P(ox + 40, -18), name, size=11, bold=True)
    return f


@fig
def green_blanket():
    f = Fig("green_blanket")
    for i, covered in enumerate([False, True]):
        ox = i * 260
        rect(f, ox, 0, ox + 220, 120, fill=WATER, color=BLUE)
        sun(f, P(ox + 200, 170), r=12)
        if covered:
            rect(f, ox, 110, ox + 220, 128, fill="#66bb6a", color="#2e7d32")
            for x in (60, 150): blob(f, P(ox + x, 40), 18, 8, "#cfd8dc", color=GREY)
            f.label(P(ox + 110, 60), "dark below, little oxygen", size=10, bold=True)
            f.label(P(ox + 110, -18), "fertiliser-fed weeds and algae cover it", size=11, bold=True)
        else:
            for x in (50, 120, 170): blob(f, P(ox + x, 50 + x / 6), 16, 7, ORANGE, color=INK)
            for x in (30, 90, 200): f.dot(P(ox + x, 100), color="#ffffff")
            f.label(P(ox + 110, -18), "clean: sunlight reaches in, fish thrive", size=11, bold=True)
    return f


@fig
def trees_floods():
    f = Fig("trees_floods")
    for i, trees in enumerate([True, False]):
        ox = i * 300
        f.poly([P(ox, 0), P(ox + 240, 0), P(ox + 240, 30), P(ox, 110)], fill=SOIL)
        for k in range(4): drop(f, P(ox + 30 + k * 55, 170), r=4)
        if trees:
            for x in (40, 100, 160): tree(f, P(ox + x, 110 - x / 3), h=70)
            for x in (50, 120, 190): arrow(f, P(ox + x, 108 - x / 3), P(ox + x, 30), color=BLUE, w=1.6, head=6)
            f.label(P(ox + 120, -18), "trees slow the rain; it soaks in", size=11, bold=True)
        else:
            arrow(f, P(ox + 20, 120), P(ox + 230, 45), color=BLUE, w=3)
            f.label(P(ox + 120, -18), "bare slope: water rushes off, floods below", size=11, bold=True)
    return f


@fig
def dam():
    f = Fig("dam")
    f.poly([P(0, 0), P(200, 0), P(200, 120), P(0, 160)], fill=WATER, color=BLUE)
    f.label(P(90, 70), "reservoir (stored water)", size=11, bold=True)
    f.poly([P(200, 0), P(260, 0), P(220, 140), P(200, 140)], fill=ROCK)
    f.label(P(232, 155), "dam wall", size=11, bold=True)
    f.poly([P(260, 0), P(460, 0), P(460, 20), P(260, 20)], fill=WATER, color=BLUE)
    arrow(f, P(230, 40), P(330, 40), color=BLUE)
    f.label(P(360, 52), "water let out when needed:", anchor="start", size=10)
    f.label(P(360, 38), "canals, taps, power", anchor="start", size=10)
    f.seg(P(0, 160), P(-40, 175), color=GREY, dash="5,4"); f.label(P(-40, 190), "old villages and forest now under water", anchor="start", size=10, color=RED)
    return f


LAYERS = [("cotton / cloth", 0.01), ("fine sand", 0.2), ("coarse sand", 1), ("small pebbles", 8), ("big pebbles", 25)]


@fig
def water_filter():
    f = Fig("water_filter")
    sizes = [g for _, g in LAYERS]
    assert sizes == sorted(sizes), "layers listed from the bottom (finest) up"
    h = 40
    for k, (name, g) in enumerate(LAYERS):
        rect(f, 0, 30 + k * h, 120, 30 + (k + 1) * h, fill=["#ffffff", SAND, "#ffcc80", ROCK, "#90a4ae"][k])
        f.label(P(130, 30 + k * h + h / 2), name, anchor="start", size=11)
    f.poly([P(0, 30), P(120, 30), P(70, 0), P(50, 0)], fill="#eceff1")
    for k in range(3): drop(f, P(60, -16 - 18 * k), r=4)
    arrow(f, P(60, 270), P(60, 236), color=BROWN, w=2); f.label(P(70, 262), "muddy water in", anchor="start", size=11)
    f.label(P(80, -70), "clearer water out (boil it before drinking)", size=11, bold=True)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
