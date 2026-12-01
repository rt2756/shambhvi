"""Figures for class 9 science Ch 13, Earth as a system. Drawn from our own coordinates and numbers.
The latitude picture spreads the same beam over a strip whose length is beam width / sin(sun's angle) (asserted);
the albedo bars use typical values (snow and ice as in the chapter's table); the CO2 curve is our own smooth
approximation of the measured record (about 315 ppm in 1960 rising to about 425 ppm by 2025, asserted ~35% rise)
with a small yearly up-and-down; cycle diagrams are boxes and labelled arrows."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE
from class9_science_3 import axes
from class9_science_4 import plot

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def larrow(f, a, b, lab, col=INK, side=1, size=10, off=12):
    arrow(f, a, b, color=col, w=1.8)
    m = mul(add(a, b), 0.5); d = dirto(a, b)
    f.label(along(m, d + 90 * side, off), lab, size=size, color=col, bold=True)

@fig
def spheres():
    f = Fig("spheres")
    pos = {"atmosphere (air)": P(0, 130), "hydrosphere (water)": P(-190, 20), "cryosphere (ice, snow)": P(-110, -120),
           "geosphere (rock, soil)": P(110, -120), "biosphere (life)": P(190, 20)}
    cols = ["#e3f2fd", "#bbdefb", "#e0f7fa", "#d7ccc8", "#c8e6c9"]
    for (name, c), col in zip(pos.items(), cols): box(f, c, name, w=170, h=34, fill=col, size=11)
    links = [("cryosphere (ice, snow)", "hydrosphere (water)", "snow melts into lakes"), ("hydrosphere (water)", "atmosphere (air)", "evaporation"),
             ("atmosphere (air)", "biosphere (life)", "CO₂, O₂, rain"), ("biosphere (life)", "geosphere (rock, soil)", "roots, decay make soil"),
             ("geosphere (rock, soil)", "hydrosphere (water)", "minerals dissolve")]
    for a, b, lab in links:
        pa, pb = pos[a], pos[b]
        d = dirto(pa, pb)
        larrow(f, along(pa, d, 60), along(pb, d + 180, 60), lab, col=GREY, size=9)
    return f

BANDS = [("gamma rays", "#7e57c2"), ("X-rays", "#5c6bc0"), ("UV", "#42a5f5"), ("visible", None), ("IR", "#ef5350"), ("microwaves", "#ffa726"), ("radio waves", "#8d6e63")]

@fig
def em_spectrum():
    f = Fig("em_spectrum")
    x = 0
    for name, col in BANDS:
        w = 110 if name != "visible" else 90
        if col:
            f.poly([P(x, 0), P(x + w, 0), P(x + w, 34), P(x, 34)], fill=col, color=INK)
        else:
            for k, c in enumerate(["#8e24aa", "#3949ab", "#1e88e5", "#43a047", "#fdd835", "#fb8c00", "#e53935"]):
                f.poly([P(x + k * w / 7, 0), P(x + (k + 1) * w / 7, 0), P(x + (k + 1) * w / 7, 34), P(x + k * w / 7, 34)], fill=c, color=c)
            f.poly([P(x, 0), P(x + w, 0), P(x + w, 34), P(x, 34)], fill="none", color=INK)
        f.label(P(x + w / 2, 12), name, size=10, bold=True, color="#ffffff" if col else INK)
        x += w
    arrow(f, P(0, -20), P(x, -20), color=GREY); f.label(P(x / 2, -36), "longer wavelength, lower frequency, less energy →", size=10)
    f.poly([P(220, 44), P(530, 44), P(530, 52), P(220, 52)], fill="#ffe082", color="#ffb300")
    f.label(P(375, 62), "about 99% of the Sun's energy: UV + visible + IR", size=10, bold=True)
    return f

@fig
def energy_budget():
    f = Fig("energy_budget")
    f.poly([P(-260, 0), P(260, 0), P(260, -40), P(-260, -40)], fill="#a1887f", color="#6d4c41")
    f.label(P(0, -24), "Earth's surface", size=11, bold=True, color="#ffffff")
    f.poly([P(-260, 0), P(260, 0), P(260, 160), P(-260, 160)], fill="#e3f2fd", color="#e3f2fd")
    for x in (-120, 60): blob(f, P(x, 130), 40, 14, "#ffffff", color=GREY)
    blob(f, P(-230, 230), 26, 26, "#ffd54f", color=ORANGE); f.label(P(-230, 226), "Sun", size=11, bold=True)
    arrow(f, P(-210, 210), P(-130, 150), color=ORANGE, w=2.4); arrow(f, P(-130, 150), P(-170, 250), color=GREY, w=1.6)
    f.label(P(-150, 262), "some reflected by clouds and air", size=10, color=GREY)
    arrow(f, P(-200, 200), P(-40, 2), color=ORANGE, w=2.4); arrow(f, P(-40, 2), P(10, 120), color=GREY, w=1.6)
    f.label(P(70, 100), "some reflected by the ground (albedo)", anchor="start", size=10, color=GREY)
    arrow(f, P(-200, 200), P(-70, 60), color=ORANGE, w=1.4); f.label(P(-60, 70), "some absorbed by air and clouds", anchor="start", size=10, color=ORANGE)
    for x in (90, 150, 210):
        pts = [P(x + 6 * math.sin(k), k * 8) for k in range(20)]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=RED, w=1.6)
        arrow(f, pts[-2], pts[-1], color=RED, w=1.6)
    f.carc(P(150, 150), 30, 200, 340, color=PURPLE, w=2); arrow(f, along(P(150, 150), 330, 30), along(P(150, 150), 340, 30), color=PURPLE, w=2)
    f.label(P(150, 196), "greenhouse gases send some heat back down", size=10, color=PURPLE, bold=True)
    f.label(P(150, 20), "ground gives off heat (infrared)", size=10, color=RED, bold=True)
    return f

ALBEDO = [("fresh snow", 0.85), ("ice", 0.6), ("light-coloured soil", 0.35), ("crushed rock", 0.27), ("forest", 0.15), ("black soil", 0.1), ("ocean water", 0.07)]

@fig
def albedo():
    f = Fig("albedo")
    for k, (name, a) in enumerate(ALBEDO):
        y = -k * 30
        f.poly([P(0, y), P(a * 400, y), P(a * 400, y + 20), P(0, y + 20)], fill="#90caf9", color=INK)
        f.label(P(-8, y + 6), name, anchor="end", size=10, bold=True)
        f.label(P(a * 400 + 6, y + 6), f"{a:.2f}", anchor="start", size=10)
    assert [a for _, a in ALBEDO] == sorted((a for _, a in ALBEDO), reverse=True)
    f.label(P(200, 40), "albedo: the fraction of sunlight a surface reflects (typical values)", size=11, bold=True)
    return f

@fig
def latitude():
    """The same beam (width 60) lands on a strip 60 / sin(angle) long: longer near the poles, so each part gets less."""
    f = Fig("latitude")
    c = P(0, 0); R = 140
    f.poly(ellipse(c, R, R, n=90), fill="#c8e6c9", color="#2e7d32")
    f.seg(P(-R - 20, 0), P(R + 20, 0), color=GREY, w=1, dash="4,4"); f.label(P(R + 26, -4), "equator", anchor="start", size=10, color=GREY)
    for lat, col, lab in ((0, ORANGE, "near the equator: sunlight on a small area, strong heating"), (60, RED, "near the poles: same sunlight on a larger area, weak heating")):
        p = along(c, 180 - lat, R)
        ang = 90 - lat
        strip = 60 / math.sin(math.radians(ang)) if ang > 0 else 0
        assert abs(strip - 60 / math.cos(math.radians(lat))) < 1e-9
        tang = 180 - lat + 90
        a1, a2 = along(p, tang, strip / 2), along(p, tang + 180, strip / 2)
        f.seg(a1, a2, color=col, w=6)
        for q in (a1, a2): arrow(f, add(q, (-180, 0)), q, color=col, w=1.6)
        f.label(add(p, (60, 46 if lat else -40)), lab, anchor="start", size=10, bold=True, color=col)
    f.label(P(-330, 160), "parallel sunlight", size=10, color=ORANGE)
    return f

LAYERS = [("troposphere", 0, 12, "weather happens here; colder as you go up (about 6.5 °C per km)", "#bbdefb"),
          ("stratosphere", 12, 50, "ozone layer absorbs UV; warmer as you go up", "#c5cae9"),
          ("mesosphere", 50, 80, "", "#d1c4e9"), ("thermosphere", 80, 100, "outer space begins near 100 km", "#e1bee7")]

@fig
def atmosphere_layers():
    f = Fig("atmosphere_layers")
    k = 3.2
    for name, lo, hi, note, col in LAYERS:
        f.poly([P(0, lo * k), P(220, lo * k), P(220, hi * k), P(0, hi * k)], fill=col, color=INK)
        f.label(P(110, (lo + hi) / 2 * k - 4), name, size=11, bold=True)
        f.label(P(-8, hi * k - 4), f"{hi} km", anchor="end", size=10)
        if note: f.label(P(230, (lo + hi) / 2 * k - 4), note, anchor="start", size=10)
    f.label(P(-8, -4), "0 km", anchor="end", size=10)
    f.poly([P(0, 18 * k), P(220, 18 * k), P(220, 24 * k), P(0, 24 * k)], fill="#9fa8da", color="#5c6bc0")
    f.label(P(110, 21 * k - 4), "ozone", size=9, color="#ffffff", bold=True)
    f.poly([P(150, 0), P(175, 8.8 * k), P(200, 0)], fill="#eceff1", color=GREY); f.label(P(175, 9.5 * k), "Everest 8.8 km", size=9)
    return f

@fig
def breezes():
    f = Fig("breezes")
    for k, (title, day) in enumerate((("day: valley breeze (up the slopes)", True), ("night: mountain breeze (down the slopes)", False))):
        ox = k * 360
        f.poly([P(ox - 150, 0), P(ox - 60, 110), P(ox, 20), P(ox + 60, 110), P(ox + 150, 0)], fill="#a5d6a7" if day else "#78909c", color=INK)
        if day:
            blob(f, P(ox + 130, 170), 16, 16, "#ffd54f", color=ORANGE)
            for s in (-1, 1): arrow(f, P(ox + s * 15, 35), P(ox + s * 55, 95), color=RED, w=2.4)
            f.label(P(ox, 140), "sunlit slopes warm fastest; warm air rises", size=10, color=RED)
        else:
            blob(f, P(ox + 130, 170), 12, 12, "#eceff1", color=GREY)
            for s in (-1, 1): arrow(f, P(ox + s * 55, 95), P(ox + s * 15, 35), color=BLUE, w=2.4)
            f.label(P(ox, 140), "slopes cool fastest; cold, dense air sinks", size=10, color=BLUE)
        f.label(P(ox, -20), title, size=11, bold=True)
    return f

BELTS = [(90, "polar high", "H"), (60, "sub-polar low", "L"), (30, "sub-tropical high", "H"), (0, "equatorial low", "L"),
         (-30, "sub-tropical high", "H"), (-60, "sub-polar low", "L"), (-90, "polar high", "H")]

@fig
def pressure_belts():
    f = Fig("pressure_belts")
    c = P(0, 0); R = 150
    f.poly(ellipse(c, R, R, n=90), fill="#e8f5e9", color="#2e7d32")
    for lat, name, hl in BELTS:
        p = along(c, lat, R)
        f.label(add(p, (14 if lat != 90 and lat != -90 else 0, -4 + (12 if lat == 90 else -10 if lat == -90 else 0))), f"{name} ({hl})", anchor="start" if abs(lat) != 90 else "middle", size=10, bold=True, color=RED if hl == "L" else BLUE)
        if abs(lat) not in (90,): f.seg(along(c, lat, R - 6), along(c, 180 - lat, R - 6), color=GREY, w=0.8, dash="3,4")
    assert [hl for _, _, hl in BELTS] == ["H", "L", "H", "L", "H", "L", "H"]
    for lat0, lat1 in ((30, 5), (-30, -5), (30, 55), (-30, -55), (85, 65), (-85, -65)):
        arrow(f, along(c, lat0 + (0 if lat0 > 0 else 0), R - 20), along(c, lat1, R - 20), color=PURPLE, w=2)
    f.label(P(0, 0), "surface winds blow from high (H) to low (L)", size=10, bold=True, color=PURPLE)
    f.label(P(0, -16), "and are bent by Earth's spin", size=10, color=PURPLE)
    return f

def cycle(f, nodes, edges, size=10):
    for name, c, col in nodes: box(f, c, name, w=max(150, 7 * len(name)), h=32, fill=col, size=size)
    pos = {n: c for n, c, _ in nodes}
    for e in edges:
        a, b, lab, side = e[:4]; off = e[4] if len(e) > 4 else 12
        pa, pb = pos[a], pos[b]
        d = dirto(pa, pb)
        larrow(f, along(pa, d, 52), along(pb, d + 180, 52), lab, col=GREY, side=side, size=9, off=off)

@fig
def water_cycle():
    f = Fig("water_cycle")
    cycle(f, [("clouds", P(0, 140), "#eceff1"), ("ocean, lakes, rivers", P(-170, -20), "#bbdefb"), ("land and plants", P(170, -20), "#c8e6c9"), ("groundwater", P(0, -150), "#d7ccc8")],
          [("ocean, lakes, rivers", "clouds", "evaporation", 1), ("land and plants", "clouds", "transpiration", -1), ("clouds", "land and plants", "rain, snow (precipitation)", -1),
           ("land and plants", "groundwater", "infiltration", -1), ("land and plants", "ocean, lakes, rivers", "run-off", 1), ("groundwater", "ocean, lakes, rivers", "seeps back", -1)])
    f.label(P(0, 170), "water vapour condenses into clouds (condensation)", size=10, color=GREY)
    return f

@fig
def carbon_cycle():
    f = Fig("carbon_cycle")
    cycle(f, [("CO₂ in the air", P(0, 150), "#eceff1"), ("plants", P(-190, 20), "#c8e6c9"), ("animals", P(-60, -120), "#ffe0b2"),
              ("dead matter, soil", P(130, -120), "#d7ccc8"), ("fossil fuels", P(230, 20), "#bdbdbd"), ("oceans", P(-230, 150), "#bbdefb")],
          [("CO₂ in the air", "plants", "photosynthesis", 1), ("plants", "animals", "eating", 1), ("animals", "CO₂ in the air", "respiration", -1),
           ("plants", "dead matter, soil", "death", -1), ("dead matter, soil", "CO₂ in the air", "decomposition", -1),
           ("dead matter, soil", "fossil fuels", "buried for millions of years", -1), ("fossil fuels", "CO₂ in the air", "burning", -1), ("CO₂ in the air", "oceans", "dissolves / released", 1)])
    return f

@fig
def nitrogen_cycle():
    f = Fig("nitrogen_cycle")
    cycle(f, [("N₂ in the air", P(0, 150), "#eceff1"), ("ammonia (in soil)", P(-210, -20), "#fff9c4"), ("nitrite", P(-140, -150), "#ffe0b2"),
              ("nitrate", P(140, -150), "#ffcc80"), ("plants and animals", P(220, -20), "#c8e6c9")],
          [("N₂ in the air", "ammonia (in soil)", "fixation (Rhizobium, Azotobacter, lightning)", 1), ("ammonia (in soil)", "nitrite", "nitrification (Nitrosomonas)", 1),
           ("nitrite", "nitrate", "nitrification (Nitrobacter)", -1, 22), ("nitrate", "plants and animals", "assimilation", -1),
           ("plants and animals", "ammonia (in soil)", "ammonification (decomposers)", 1, 14), ("nitrate", "N₂ in the air", "denitrification (Pseudomonas)", -1, 30)])
    return f

@fig
def oxygen_cycle():
    f = Fig("oxygen_cycle")
    cycle(f, [("O₂ in the air", P(0, 130), "#e3f2fd"), ("plants (photosynthesis)", P(-220, -20), "#c8e6c9"), ("animals and plants (respiration)", P(-60, -160), "#ffe0b2"),
              ("burning fuels", P(200, -160), "#ffccbc")],
          [("plants (photosynthesis)", "O₂ in the air", "O₂ released", 1), ("O₂ in the air", "animals and plants (respiration)", "O₂ used", 1),
           ("O₂ in the air", "burning fuels", "O₂ used", -1), ("animals and plants (respiration)", "plants (photosynthesis)", "CO₂", -1), ("burning fuels", "plants (photosynthesis)", "CO₂", 1)])
    return f

KEEL = [(1960, 317), (1970, 325), (1980, 339), (1990, 354), (2000, 369), (2010, 389), (2020, 414), (2025, 425)]

@fig
def keeling():
    f = Fig("keeling")
    T = axes(f, 0, 0, 420, 220, 65, 120, 10, 20, "years after 1960 (1960 → 2025)", "CO₂ above 310 ppm")
    def trend(year):
        for (y1, c1), (y2, c2) in zip(KEEL, KEEL[1:]):
            if y1 <= year <= y2: return c1 + (c2 - c1) * (year - y1) / (y2 - y1)
        return KEEL[-1][1]
    pts = [(t / 4, trend(1960 + t / 4) + 3 * math.sin(2 * math.pi * t / 4) - 310) for t in range(0, 261)]
    plot(f, T, pts, RED, w=1.4, dots=False)
    rise = (KEEL[-1][1] - 315) / 315
    assert 0.33 < rise < 0.37
    f.label(add(T(5, 20), (0, 0)), "1960: about 315 ppm", anchor="start", size=10, bold=True)
    f.label(add(T(12, 100), (0, 0)), "2025: about 425 ppm (≈ 35% higher)", anchor="start", size=10, bold=True)
    f.label(P(210, -60), "the small yearly wiggle: plants in spring and summer take in CO₂", size=10, color=GREY)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
