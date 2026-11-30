"""Figures for class 7 science Ch 7, Heat Transfer in Nature. Pins fall in order of their distance from the
flame (`fall_order`); the sea/land breeze arrows come from which surface is warmer (`breeze`: air rises over the
warmer one, and cool air flows in along the ground from the cooler one); seepage ranks clay < sand < gravel by
the gap between grains; the Q6 thermometers read higher where convection can carry heat up to them."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

METAL, WAX, FLAME, WATER, HOT, COOL, SAND, CLAY, GRAVEL, SOIL = ("#b0bec5", "#fff8e1", "#ffb300", "#bbdefb", "#ef5350",
                                                               "#42a5f5", "#ffe0b2", "#a1887f", "#9e9e9e", "#8d6e63")

def arrow(f, a, b, color=INK, w=2.0, size=9):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, size), b, color=color, w=w)

def candle(f, x, y, h=50):
    f.poly([P(x - 7, y), P(x + 7, y), P(x + 7, y + h), P(x - 7, y + h)], fill=WAX)
    f.poly([P(x, y + h + 2), P(x - 6, y + h + 12), P(x, y + h + 28), P(x + 6, y + h + 12)], fill=FLAME)

def fall_order(pins, flame_x):
    """Pins (name, x) in the order they fall: nearest the flame first. Ties (equal distance) fall together."""
    return sorted(pins, key=lambda p: abs(p[1] - flame_x))

def strip_set(f, pins, flame_x, ox=0):
    f.seg(P(ox - 20, -60), P(ox - 20, 120), w=4)                                  # stand
    f.poly([P(ox - 50, -66), P(ox + 10, -66), P(ox + 10, -60), P(ox - 50, -60)], fill="#5d4037")
    f.poly([P(ox - 20, 100), P(ox + 230, 100), P(ox + 230, 108), P(ox - 20, 108)], fill=METAL)
    for name, x in pins:
        f.seg(P(ox + x, 100), P(ox + x, 82), color="#6d4c41", w=2.4); f.poly([along(P(ox + x, 100), 45 * k, 3) for k in range(8)], fill=WAX)
        f.text(P(ox + x, 70), name, size=12, bold=True)
    candle(f, ox + flame_x, -60, h=120)

@fig
def pin_strip():
    f = Fig("pin_strip")
    pins = [("IV", 70), ("III", 110), ("II", 150), ("I", 190)]
    strip_set(f, pins, 222)
    order = [n for n, _ in fall_order(pins, 222)]
    assert order == ["I", "II", "III", "IV"]
    arrow(f, P(200, 124), P(40, 124), color=HOT); f.label(P(120, 136), "heat travels along the strip", size=11, color=HOT)
    f.label(P(110, -84), "pins fall in the order I, II, III, IV", size=12, bold=True)
    return f

Q1_PINS = [("IV", 60), ("III", 105), ("II", 165), ("I", 210)]
@fig
def q1_pins():
    f = Fig("q1_pins")
    flame = 135
    strip_set(f, Q1_PINS, flame)
    d = {n: abs(x - flame) for n, x in Q1_PINS}
    assert d["II"] == d["III"] < d["I"] == d["IV"]           # II and III together, then I and IV
    return f

@fig
def saucepan():
    f = Fig("saucepan")
    f.poly([P(0, 0), P(160, 0), P(170, 50), P(-10, 50)], fill="#e53935")
    f.poly([P(-10, 50), P(170, 50), P(170, 56), P(-10, 56)], fill=METAL)
    f.poly([P(170, 48), P(290, 70), P(292, 62), P(172, 40)], fill="#263238")
    f.label(P(80, 22), "A", size=16, bold=True, color="#ffffff"); f.label(P(250, 80), "B", size=16, bold=True)
    return f

@fig
def cups():
    f = Fig("cups")
    a, b = P(0, 140), P(240, 116)                    # the stick tilts: the heated cup's end rises
    f.seg(P(120, 128), P(120, 170), w=1.4); f.seg(a, b, color="#8d6e63", w=5)
    for end, heated in ((a, True), (b, False)):
        top = P(end[0], end[1] - 30)
        f.seg(end, top, w=1.2)
        f.poly([P(top[0] - 15, top[1]), P(top[0] + 15, top[1]), P(top[0] + 22, top[1] - 40), P(top[0] - 22, top[1] - 40)], fill="#ffffff")
    candle(f, 0, -10, h=26)
    for dx in (-8, 8): arrow(f, P(dx, 30), P(dx, 62), color=HOT, w=1.6, size=6)
    assert a[1] > b[1]
    f.label(P(0, -28), "hot air rises into this cup: it goes up", size=11, bold=True)
    f.label(P(240, 30), "cold cup goes down", size=11)
    return f

@fig
def convection():
    f = Fig("convection")
    f.poly([P(-80, 0), P(80, 0), P(80, 120), P(-80, 120)], fill=WATER, color=WATER)
    f.seg(P(-80, 160), P(-80, 0)); f.seg(P(80, 160), P(80, 0)); f.seg(P(-80, 0), P(80, 0))
    arrow(f, P(0, 10), P(0, 105), color=HOT, w=2.6)
    for s in (1, -1):
        arrow(f, P(s * 8, 108), P(s * 55, 108), color="#7e57c2"); arrow(f, P(s * 62, 100), P(s * 62, 18), color=COOL, w=2.6)
        arrow(f, P(s * 55, 12), P(s * 10, 12), color="#7e57c2")
    candle(f, 0, -70, h=40)
    f.label(P(0, 136), "hot water rises in the middle", size=11, color=HOT, bold=True)
    f.label(P(140, 60), "cooler water", anchor="start", size=11, color=COOL, bold=True); f.label(P(140, 44), "sinks at the sides", anchor="start", size=11, color=COOL, bold=True)
    return f

def breeze(land_temp, sea_temp):
    """Air rises over the warmer surface; near the ground air flows from the cooler surface to the warmer one."""
    return ("sea", "land") if land_temp > sea_temp else ("land", "sea")

def breeze_panel(f, ox, land_temp, sea_temp, title):
    f.poly([P(ox, 0), P(ox + 150, 0), P(ox + 150, 30), P(ox, 30)], fill=WATER)
    f.poly([P(ox + 150, 0), P(ox + 300, 0), P(ox + 300, 40), P(ox + 150, 30)], fill=SAND)
    f.text(P(ox + 75, 14), f"sea {'warmer' if sea_temp > land_temp else 'cooler'}", size=11, bold=True)
    f.text(P(ox + 225, 18), f"land {'warmer' if land_temp > sea_temp else 'cooler'}", size=11, bold=True)
    frm, to = breeze(land_temp, sea_temp)
    xs = {"sea": ox + 75, "land": ox + 225}
    arrow(f, P(xs[frm], 56), P(xs[to], 56), color=COOL, w=2.6)                    # cool breeze along the ground
    arrow(f, P(xs[to], 64), P(xs[to], 136), color=HOT, w=2.6)                     # warm air rises
    arrow(f, P(xs[to], 146), P(xs[frm], 146), color="#9e9e9e", w=1.6)             # returns high up
    arrow(f, P(xs[frm], 138), P(xs[frm], 66), color="#9e9e9e", w=1.6)
    if land_temp > sea_temp:
        f.poly([along(P(ox + 280, 190), 30 * k, 14 if k % 2 else 9) for k in range(12)], fill=FLAME)
    else:
        f.poly([along(P(ox + 280, 190), 30 * k, 12) for k in range(12)], fill="#cfd8dc")
    f.label(P(ox + 150, -20), title, size=13, bold=True)
    return frm, to

@fig
def breezes():
    f = Fig("breezes")
    assert breeze_panel(f, 0, 40, 30, "day: sea breeze (sea → land)") == ("sea", "land")
    assert breeze_panel(f, 360, 20, 26, "night: land breeze (land → sea)") == ("land", "sea")
    return f

@fig
def water_cycle():
    f = Fig("water_cycle")
    f.poly([P(0, 0), P(200, 0), P(200, 30), P(0, 30)], fill=WATER)                               # sea
    f.poly([P(200, 0), P(520, 0), P(520, 50), P(440, 160), P(380, 80), P(300, 40), P(200, 30)], fill="#c5e1a5")
    f.poly([P(415, 125), P(440, 160), P(465, 125), P(452, 128), P(440, 140), P(428, 128)], fill="#ffffff")   # snow
    f.seg(P(400, 100), P(330, 45), color="#1e88e5", w=3); f.seg(P(330, 45), P(205, 30), color="#1e88e5", w=3)
    f.poly([along(P(40, 230), 30 * k, 22 if k % 2 else 16) for k in range(12)], fill=FLAME)        # sun
    for c in (P(180, 220), P(330, 230)):
        f.poly([along(c, 20 * k, 32 if k % 3 else 26) for k in range(18)], fill="#eceff1")
    for x in (60, 110, 150): arrow(f, P(x, 40), P(x + 20, 170), color="#ef6c00", w=1.6)
    f.label(P(70, 120), "evaporation", anchor="end", size=11, bold=True)
    f.seg(P(255, 30), P(255, 70), color="#6d4c41", w=4); f.poly([along(P(255, 84), 30 * k, 16) for k in range(12)], fill="#66bb6a")
    arrow(f, P(262, 104), P(275, 180), color="#ef6c00", w=1.6); f.label(P(272, 116), "transpiration", anchor="start", size=11, bold=True)
    arrow(f, P(200, 222), P(300, 226), color="#78909c", w=1.6); f.label(P(255, 276), "condensation (clouds)", size=11, bold=True)
    for x in (320, 340, 360): f.seg(P(x, 198), P(x - 8, 150), color="#1e88e5", w=1.6, dash="4 4")
    f.label(P(372, 176), "precipitation", anchor="start", size=11, bold=True)
    f.label(P(270, 14), "rivers flow back to the sea", size=11, color="#1e88e5", bold=True)
    return f

GAPS = {"clay": 1, "sand": 3, "gravel": 9}         # relative size of the spaces between grains

@fig
def seepage():
    f = Fig("seepage")
    fills = {"clay": CLAY, "sand": SAND, "gravel": GRAVEL}
    order = sorted(GAPS, key=GAPS.get)
    for i, m in enumerate(["clay", "sand", "gravel"]):
        x = i * 150
        f.poly([P(x - 40, 160), P(x + 40, 160), P(x + 40, 100), P(x + 6, 70), P(x - 6, 70), P(x - 40, 100)], fill=fills[m])
        f.seg(P(x, 70), P(x, 50), w=1.6)
        level = 8 + 6 * GAPS[m] / max(GAPS.values()) * 7
        f.poly([P(x - 28, 0), P(x + 28, 0), P(x + 28, level), P(x - 28, level)], fill=WATER, color=WATER)
        f.seg(P(x - 28, 50), P(x - 28, 0)); f.seg(P(x + 28, 50), P(x + 28, 0)); f.seg(P(x - 28, 0), P(x + 28, 0))
        f.label(P(x, 176), m, size=13, bold=True)
        f.label(P(x, -18), ["very slow", "slow", "fast"][order.index(m)], size=12, bold=True)
    assert order == ["clay", "sand", "gravel"]
    f.label(P(150, -38), "water collected in 10 minutes", size=11, color=HELP)
    return f

@fig
def aquifer():
    f = Fig("aquifer")
    layers = [(0, 40, "#a1887f", "clay (water can't pass easily)"), (40, 100, "#90caf9", "aquifer: water in the gaps of sand and gravel"),
              (100, 140, "#d7ccc8", "soil")]
    for a, b, fill, lab in layers:
        f.poly([P(0, a), P(420, a), P(420, b), P(0, b)], fill=fill)
        f.label(P(430, (a + b) / 2), lab, anchor="start", size=11)
    for x in (60, 120, 180): arrow(f, P(x, 170), P(x - 6, 104), color="#1e88e5", w=1.6)
    f.label(P(120, 186), "rain soaks in (infiltration)", size=11, bold=True)
    f.poly([P(300, 50), P(320, 50), P(320, 150), P(300, 150)], fill="#ffffff")
    f.label(P(310, 162), "well", size=11, bold=True)
    return f

def tube(f, ox, heat_at, bulb_at):
    """Tilted test tube from P(ox,0) (bottom) to P(ox+120, 120) (mouth), water up to 3/4 of its length."""
    bottom, mouth = P(ox, 0), P(ox + 120, 120)
    axis = lambda t: P(ox + 120 * t, 120 * t)
    full = 0.75
    f.poly([along(bottom, 135, 12), along(axis(full), 135, 12), along(axis(full), 315, 12), along(bottom, 315, 12)], fill="#bbdefb", color="#bbdefb")
    f.poly([along(bottom, a, 12) for a in range(135, 316, 15)], fill="#bbdefb", color="#bbdefb")
    f.seg(along(bottom, 135, 12), along(mouth, 135, 12), w=2); f.seg(along(bottom, 315, 12), along(mouth, 315, 12), w=2)
    f.carc(bottom, 12, 135, 315, color=INK, w=2)
    t = {"bottom": 0.1, "top": 0.62}
    hp = axis(t[heat_at])
    candle(f, hp[0] + 6, hp[1] - 86, h=50)
    bp = axis(t[bulb_at])
    f.seg(bp, axis(1.3), color="#757575", w=2.4); f.poly([along(bp, 45 * k, 4) for k in range(8)], fill="#e53935")
    # convection carries heat UP from where it is heated; the bulb gets hot if it is above (or at) the heated point
    return t[bulb_at] >= t[heat_at]

@fig
def q6_tubes():
    f = Fig("q6_tubes")
    a = tube(f, 0, "bottom", "top"); b = tube(f, 230, "top", "bottom")
    assert a and not b
    f.label(P(60, -100), "(a) heated at the bottom", size=12, bold=True); f.label(P(290, -100), "(b) heated near the top", size=12, bold=True)
    return f

@fig
def q5_incense():
    f = Fig("q5_incense")
    f.seg(P(0, 120), P(0, 20), color="#6d4c41", w=3)
    f.poly([along(P(0, 18), 45 * k, 3) for k in range(8)], fill="#ff7043")
    pts = [P(0, 18), P(-10, 30), P(8, 50), P(-6, 72), P(10, 96), P(-4, 120), P(12, 150), P(0, 180)]
    pts = [P(p[0] + min(22, 7 * i), p[1]) for i, p in enumerate(pts)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color="#9e9e9e", w=2.4)
    arrow(f, P(22, 160), P(22, 200), color="#9e9e9e")
    f.label(P(60, 150), "smoke rises", anchor="start", size=12, bold=True)
    f.label(P(60, 20), "glowing tip points down", anchor="start", size=11)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
