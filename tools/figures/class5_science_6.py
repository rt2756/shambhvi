"""Figures for class 5 science Ch 6, Some unique places. Our own drawings.
The journey map plots each place at its real longitude and latitude (rounded) on a plain grid, with no
country outline, and asserts that Indira Point lies south of Kanyakumari (it is India's southernmost
point; Kanyakumari is the mainland's). The paper-tube picture compares the width of the base with and
without paper buttresses (asserted wider with them). The Western Ghats strip lists its six states from
north to south (asserted six, ordered by latitude)."""
from class5_science_kit import *

OUT = out_dir(6)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PLACES = [("Indira Point", 93.84, 6.75), ("Sri Vijaya Puram", 92.73, 11.62), ("Kolkata", 88.36, 22.57),
          ("Sundarbans", 88.9, 21.9), ("Kaziranga (Assam)", 93.4, 26.6), ("Living root bridges (Meghalaya)", 91.7, 25.25),
          ("Silent Valley (Kerala)", 76.45, 11.08), ("Kanyakumari", 77.54, 8.08)]
ROUTE = ["Sri Vijaya Puram", "Kolkata", "Sundarbans", "Kaziranga (Assam)", "Living root bridges (Meghalaya)", "Silent Valley (Kerala)", "Kanyakumari"]


@fig
def journey_map():
    f = Fig("journey_map")
    k = 22
    pos = {n: P((lon - 72) * k, (lat - 6) * k) for n, lon, lat in PLACES}
    lat = {n: la for n, _, la in PLACES}
    assert lat["Indira Point"] < lat["Kanyakumari"] == min(l for n, l in lat.items() if n != "Indira Point")
    for g in range(6, 30, 4):
        f.seg(P(0, (g - 6) * k), P(24 * k, (g - 6) * k), color="#eceff1", w=1)
        f.label(P(-6, (g - 6) * k), f"{g}°N", anchor="end", size=12, color=GREY)
    for a, b in zip(ROUTE, ROUTE[1:]):
        arrow(f, along(pos[a], dirto(pos[a], pos[b]), 6), along(pos[b], dirto(pos[b], pos[a]), 8), color=BLUE, w=1.6, head=6)
    for n, (x, y) in pos.items():
        f.dot(P(x, y), color=RED if n == "Indira Point" else INK)
        right = n in ("Indira Point", "Sri Vijaya Puram", "Kaziranga (Assam)", "Living root bridges (Meghalaya)")
        dy = -12 if n == "Sundarbans" else (10 if n == "Kolkata" else 0)
        f.label(P(x + (8 if right else -8), y + dy), n, anchor="start" if right else "end", size=13, bold=n in ("Indira Point", "Kanyakumari"))
    f.label(P(12 * k, -30), "places on Shanti's journey, at their real latitude and longitude (no borders drawn)", size=13)
    return f


@fig
def paper_buttress():
    f = Fig("paper_buttress")
    tube_w, fin = 20, 30
    base_plain, base_fins = tube_w, tube_w + 2 * fin
    assert base_fins > base_plain
    rect(f, 0, 0, tube_w, 160, fill="#eceff1")
    f.seg(P(-30, 0), P(60, 0), w=3)
    arrow(f, P(10, 165), P(30, 185), color=RED, w=1.5, head=6)
    f.label(P(10, -20), "plain tube: narrow base,", size=11, bold=True); f.label(P(10, -36), "topples easily", size=11, bold=True)
    ox = 220
    rect(f, ox, 0, ox + tube_w, 160, fill="#eceff1")
    f.poly([P(ox, 0), P(ox - fin, 0), P(ox, 60)], fill=SAND); f.poly([P(ox + tube_w, 0), P(ox + tube_w + fin, 0), P(ox + tube_w, 60)], fill=SAND)
    f.seg(P(ox - 60, 0), P(ox + 80, 0), w=3)
    f.label(P(ox + 10, -20), "with paper triangles: wide base,", size=11, bold=True); f.label(P(ox + 10, -36), "stands firm (like buttress roots)", size=11, bold=True)
    f.seg(P(ox - fin, -6), P(ox + tube_w + fin, -6), color=GREEN, w=2); f.seg(P(0, -6), P(tube_w, -6), color=GREEN, w=2)
    return f


@fig
def mangrove():
    f = Fig("mangrove")
    rect(f, 0, 0, 420, 40, fill=SOIL); f.label(P(380, 20), "salty mud", size=11, bold=True)
    rect(f, 0, 40, 420, 80, fill=WATER, color=WATER); f.label(P(380, 60), "sea water at high tide", size=10)
    f.seg(P(0, 40), P(420, 40), color=BROWN, w=1)
    trunk = P(140, 110)
    f.seg(trunk, P(140, 200), color=BROWN, w=8)
    blob(f, P(140, 230), 80, 45, LEAF, color="#2e7d32")
    for dx in (-70, -40, 40, 70):
        f.seg(trunk, P(140 + dx, 30), color=BROWN, w=4)
    f.label(P(40, 140), "stilt roots: prop the tree up", size=10, bold=True, anchor="start")
    for x in (230, 250, 270, 290, 310): f.seg(P(x, 20), P(x, 95), color=BROWN, w=3)
    f.seg(P(140, 20), P(320, 20), color=BROWN, w=3)
    f.label(P(270, 112), "breathing roots poke up", size=10, bold=True); f.label(P(270, 98), "above mud and water", size=10, bold=True)
    for x in (20, 60, 100): arrow(f, P(x - 10, 95), P(x + 20, 95), color=BLUE, w=1.4, head=5)
    f.label(P(60, 108), "waves slowed by roots", size=10, color=BLUE)
    return f


@fig
def root_bridge():
    f = Fig("root_bridge")
    f.poly([P(0, 0), P(120, 0), P(120, 80), P(0, 80)], fill=SOIL)
    f.poly([P(320, 0), P(440, 0), P(440, 80), P(320, 80)], fill=SOIL)
    rect(f, 120, 0, 320, 30, fill=WATER, color=WATER); f.label(P(220, 12), "stream", size=11, color=BLUE, bold=True)
    for x in (40, 400):
        f.seg(P(x, 80), P(x, 180), color=BROWN, w=10); blob(f, P(x, 210), 55, 38, LEAF, color="#2e7d32")
    for k, dy in enumerate((0, 6, 12)):
        f.seg(P(40, 90 - k * 4), P(400, 90 - k * 4 + 0), color=BROWN, w=3)
    for x in range(130, 320, 30): f.seg(P(x, 92), P(x, 70), color=BROWN, w=2)
    f.label(P(220, 110), "roots trained across the stream grow thick enough to walk on", size=11, bold=True)
    f.label(P(40, -16), "rubber fig tree", size=10); f.label(P(400, -16), "rubber fig tree", size=10)
    return f


GHATS = [("Gujarat", 21.0), ("Maharashtra", 18.5), ("Goa", 15.4), ("Karnataka", 13.5), ("Kerala", 10.5), ("Tamil Nadu", 9.0)]


@fig
def ghats_states():
    f = Fig("ghats_states")
    lats = [l for _, l in GHATS]
    assert len(GHATS) == 6 and lats == sorted(lats, reverse=True)
    k = 22
    for i, (s, l) in enumerate(GHATS):
        y = (l - 8) * k
        blob(f, P(0 + i * 6, y), 14, 10, "#81c784", color="#2e7d32")
        f.label(P(26 + i * 6, y), s, anchor="start", size=12, bold=True)
    f.seg(P(-30, (21.5 - 8) * k), P(-6, (8.5 - 8) * k), color="#2e7d32", w=6)
    rect(f, -80, (8 - 8) * k, -40, (22 - 8) * k, fill=WATER, color=WATER)
    f.label(P(-60, (15 - 8) * k), "Arabian Sea", size=9)
    f.label(P(40, -20), "Western Ghats, north to south (about 1,600 km)", size=11, bold=True)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
