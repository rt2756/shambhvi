"""Figures for class 6 science Ch 8, A Journey through States of Water. The state diagram is built from a table of
changes (`CHANGES`: from-state, to-state, name, heat added or removed) and asserts each pair of opposite changes;
the condensation balance readings rise every five minutes (asserted); the evaporation pictures use
`evap_time(area, sun, wind)`, which shortens with more area, sun and wind (asserted)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WATER, ICE, RED, BLUE, GREY, GREEN = "#bbdefb", "#e1f5fe", "#e53935", "#1e88e5", "#90a4ae", "#43a047"

CHANGES = [("solid", "liquid", "melts", "heat"), ("liquid", "gas", "evaporates", "heat"),
           ("liquid", "solid", "freezes", "cool"), ("gas", "liquid", "condenses", "cool")]

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def box(f, c, text, w=120, h=34, fill="#ffffff", size=12):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

@fig
def state_changes():
    """Fig 8.5 completed: A solid (ice), B liquid (water), C gas (water vapour); 1 melts, 2 evaporates, 3 freezes, 4 condenses."""
    f = Fig("state_changes")
    pos = {"solid": P(0, 0), "liquid": P(240, 0), "gas": P(480, 0)}
    names = {"solid": "A. solid (ice)", "liquid": "B. liquid (water)", "gas": "C. gas (vapour)"}
    for s, c in pos.items(): box(f, c, names[s], w=150, fill=ICE if s == "solid" else (WATER if s == "liquid" else "#f5f5f5"))
    for i, (a, b, name, how) in enumerate(CHANGES):
        up = how == "heat"
        y = 30 if up else -30
        pa, pb = pos[a], pos[b]
        arrow(f, P(pa[0] + (78 if pb[0] > pa[0] else -78), y), P(pb[0] + (-78 if pb[0] > pa[0] else 78), y), color=RED if up else BLUE)
        f.label(P((pa[0] + pb[0]) / 2, y + (14 if up else -14)), f"{i + 1}. {name} ({'heat' if up else 'cool'})", size=11, bold=True, color=RED if up else BLUE)
    for a, b, n, h in CHANGES:
        assert any(x == b and y == a and hh != h for x, y, nn, hh in CHANGES)
    return f

@fig
def plate_test():
    """A spoonful of water on a steel plate: the underside stays dry, yet the water disappears: it evaporates."""
    f = Fig("plate_test")
    for i, (t, r) in enumerate([("start", 30), ("1 hour", 18), ("later: gone", 0)]):
        ox = i * 190
        f.poly([along(P(ox, 0), a, 70 if a % 180 else 70) for a in range(0, 360, 10)], fill="#eceff1")
        if r: f.poly([along(P(ox, 0), a, r) for a in range(0, 360, 20)], fill=WATER, color=BLUE)
        f.label(P(ox, -40), t, size=11, bold=True)
    f.label(P(190, 92), "the underside stays dry: the water goes into the air as vapour", size=11)
    return f

@fig
def cold_tumbler():
    """Ice-cold water in a glass: droplets form on the outside; the balance reading rises (water from the air) while the water level inside stays at the mark."""
    f = Fig("cold_tumbler")
    readings = [250.0, 250.4, 250.9, 251.3, 251.7, 252.0, 252.3]
    assert all(b > a for a, b in zip(readings, readings[1:]))
    f.poly([P(-40, 20), P(40, 20), P(46, 120), P(-46, 120)], fill=WATER, color=WATER)
    f.seg(P(-40, 20), P(-48, 140)); f.seg(P(40, 20), P(48, 140)); f.seg(P(-40, 20), P(40, 20))
    for k in range(4): f.poly([P(-20 + k * 12, 90 + (k % 2) * 10), P(-10 + k * 12, 90 + (k % 2) * 10), P(-10 + k * 12, 100 + (k % 2) * 10), P(-20 + k * 12, 100 + (k % 2) * 10)], fill=ICE)
    rnd = random.Random(3)
    for k in range(20):
        s = rnd.choice((-1, 1)); y = rnd.uniform(26, 128); x = s * (41 + (y - 20) * 6 / 100 + 3)
        f.circle(P(x, y), 2.5, color=BLUE, w=1.2)
    f.seg(P(-50, 120), P(-60, 120), color=RED, w=2); f.label(P(-64, 120), "level mark", anchor="end", size=10, color=RED)
    f.poly([P(-80, 0), P(80, 0), P(80, 20), P(-80, 20)], fill="#cfd8dc")
    f.label(P(0, 9), "250.0 g → 252.3 g in 30 min", size=10, bold=True)
    f.label(P(110, 80), "droplets on the outside", anchor="start", size=11, color=BLUE)
    f.label(P(110, 62), "come from water vapour in the air", anchor="start", size=11, color=BLUE)
    return f

def evap_time(area, sun=False, wind=False, humid=False):
    t = 120 / area
    if sun: t *= 0.5
    if wind: t *= 0.6
    if humid: t *= 1.8
    return t

@fig
def evaporation_rate():
    """The same amount of water: a bottle cap (small surface) vs a plate (large surface); a cap in the shade vs in the sun."""
    f = Fig("evaporation_rate")
    t_cap, t_plate = evap_time(1), evap_time(8)
    t_shade, t_sun = evap_time(1), evap_time(1, sun=True)
    assert t_plate < t_cap and t_sun < t_shade
    f.poly([P(-24, 0), P(24, 0), P(24, 18), P(-24, 18)], fill="#ffffff"); f.poly([P(-22, 2), P(22, 2), P(22, 14), P(-22, 14)], fill=WATER, color=WATER)
    f.label(P(0, -16), "bottle cap: small surface, slow", size=10, bold=True)
    f.poly([P(80, 0), P(260, 0), P(270, 10), P(70, 10)], fill="#eceff1"); f.poly([P(90, 4), P(250, 4), P(250, 8), P(90, 8)], fill=WATER, color=WATER)
    f.label(P(170, -16), "plate: large surface, fast", size=10, bold=True)
    ox = 380
    f.poly([along(P(ox + 120, 90), t, 18) for t in range(0, 360, 20)], fill="#ffb300")
    for a in range(0, 360, 45): f.seg(along(P(ox + 120, 90), a, 22), along(P(ox + 120, 90), a, 30), color="#ffb300", w=2)
    f.poly([P(ox - 60, 60), P(ox + 20, 60), P(ox + 20, 70), P(ox - 60, 70)], fill="#8d6e63")
    for x in (ox - 20, ox + 120):
        f.poly([P(x - 20, 0), P(x + 20, 0), P(x + 20, 14), P(x - 20, 14)], fill="#ffffff"); f.poly([P(x - 18, 2), P(x + 18, 2), P(x + 18, 10), P(x - 18, 10)], fill=WATER, color=WATER)
    f.label(P(ox - 20, -16), "in shade: slower", size=10, bold=True); f.label(P(ox + 120, -16), "in sunlight: faster", size=10, bold=True)
    return f

@fig
def pot_in_pot():
    """A pot-in-pot cooler: a small pot inside a big one, wet sand between them, a wet cloth on top; evaporation from the sand cools the inner pot."""
    f = Fig("pot_in_pot")
    f.poly([P(-110, 0), P(110, 0), P(130, 130), P(-130, 130)], fill="#d7a86e")
    f.poly([P(-100, 10), P(100, 10), P(118, 124), P(-118, 124)], fill="#ffe0b2")
    f.poly([P(-60, 30), P(60, 30), P(72, 130), P(-72, 130)], fill="#c49157")
    f.poly([P(-80, 130), P(80, 130), P(80, 142), P(-80, 142)], fill="#a1887f")
    for x in (-115, 115):
        for k in range(3): arrow(f, P(x, 60 + k * 25), P(x + (-30 if x < 0 else 30), 70 + k * 25), color=BLUE, w=1.4, head=6)
    f.label(P(0, 80), "small pot", size=11, bold=True)
    f.label(P(-150, 20), "wet sand", anchor="end", size=11)
    f.label(P(0, 158), "wet cloth or lid", size=11)
    f.label(P(170, 100), "water evaporates", anchor="start", size=10, color=BLUE)
    f.label(P(170, 84), "and takes heat away", anchor="start", size=10, color=BLUE)
    return f

@fig
def water_cycle():
    """The water cycle: evaporation from the ocean, lakes and rivers; vapour rises and cools; condensation forms clouds; rain and snow fall; water flows back in rivers and as groundwater."""
    f = Fig("water_cycle")
    f.poly([P(-260, 0), P(-40, 0), P(-40, 40), P(-260, 40)], fill="#90caf9", color="#90caf9")
    f.label(P(-150, 20), "ocean", size=12, bold=True)
    f.poly([P(-40, 40), P(80, 40), P(160, 130), P(220, 40), P(260, 40), P(260, 0), P(-40, 0)], fill="#a5d6a7")
    f.poly([P(140, 108), P(160, 130), P(178, 108)], fill="#ffffff")
    f.seg(P(200, 60), P(-30, 42), color=BLUE, w=4); f.label(P(100, 62), "river", size=11, color=BLUE)
    f.poly([P(-20, 6), P(220, 6), P(220, 14), P(-20, 14)], fill="#64b5f6", color="#64b5f6"); f.label(P(100, -8), "groundwater", size=10, color=BLUE)
    for x in (-200, -140, -80):
        arrow(f, P(x, 46), P(x + 10, 150), color=RED, w=1.6, head=6)
    f.label(P(-240, 110), "evaporation", size=11, color=RED, bold=True)
    for cx in (-60, 40, 130):
        for dx, dy, r in ((-22, 0, 18), (0, 10, 24), (22, 2, 18)):
            f.poly([along(P(cx + dx, 196 + dy), t, r) for t in range(0, 360, 15)], fill="#eceff1", color=GREY)
    f.label(P(-120, 230), "condensation: clouds", size=11, bold=True)
    for x in (20, 40, 60):
        f.seg(P(x, 168), P(x - 6, 140), color=BLUE, w=1.4)
    f.label(P(40, 124), "rain", size=10, color=BLUE)
    for x in (130, 150):
        f.label(P(x, 150), "*", size=14, color=GREY)
    f.label(P(185, 160), "snow", anchor="start", size=10)
    return f

@fig
def bottle_cloud():
    """Activity 8.10: squeezing and releasing a closed bottle with a little water; with smoke particles from burnt paper, a cloud appears."""
    f = Fig("bottle_cloud")
    for i, smoke in enumerate([False, True]):
        ox = i * 200
        f.poly([P(ox - 40, 0), P(ox + 40, 0), P(ox + 40, 160), P(ox + 15, 190), P(ox - 15, 190), P(ox - 40, 160)], fill="#ffffff")
        f.poly([P(ox - 40, 0), P(ox + 40, 0), P(ox + 40, 30), P(ox - 40, 30)], fill=WATER, color=WATER)
        f.poly([P(ox - 15, 190), P(ox + 15, 190), P(ox + 15, 204), P(ox - 15, 204)], fill="#e53935")
        if smoke:
            rnd = random.Random(1)
            for k in range(60): f.dot(P(ox + rnd.uniform(-34, 34), rnd.uniform(40, 150)), color="#cfd8dc")
        f.label(P(ox, -18), "with smoke: a cloud forms" if smoke else "without smoke: clear", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
