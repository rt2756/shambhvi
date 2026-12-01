"""Figures for class 8 science Ch 9, Solutes, Solvents, and Solutions. Numbers are computed with Fractions:
`density(m, V)` gives every density in the pictures; the measuring cylinder's smallest division is (20 - 10) / 10 = 1 mL
and its readings are asserted; the displacement picture asserts 55 - 50 = 5 cm3 and 16.4 / 5 = 3.28 g/cm3;
the saturated beaker draws undissolved solid only once more than `solubility(T)` spoons are added."""
import os, sys, math, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WATER, GREY, RED, BLUE, PINK = "#bbdefb", "#90a4ae", "#e53935", "#1e88e5", "#f48fb1"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def rect(f, x0, y0, x1, y1, fill="#ffffff", color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)

def beaker(f, ox, w=90, h=110, level=80, fill=WATER):
    rect(f, ox, 0, ox + w, level, fill=fill, color=fill)
    f.seg(P(ox, 0), P(ox, h)); f.seg(P(ox + w, 0), P(ox + w, h)); f.seg(P(ox, 0), P(ox + w, 0))

def density(m, V): return Fr(m) / Fr(V)

def solubility(T):
    """Spoons of baking soda a half-glass of water dissolves (a made-up but rising scale for the picture)."""
    return {20: 2, 50: 4, 70: 6}[T]

@fig
def solute_solvent():
    """Magnified: solute particles (pink) spread evenly among solvent particles (blue)."""
    f = Fig("solute_solvent")
    rect(f, 0, 0, 160, 120)
    rnd = random.Random(3)
    k = 0
    for i in range(8):
        for j in range(6):
            c = P(12 + i * 19.5 + rnd.uniform(-2, 2), 12 + j * 19.5 + rnd.uniform(-2, 2))
            solute = (i * 6 + j) % 7 == 3
            f.poly([along(c, 30 * t, 5 if solute else 7) for t in range(12)], fill=PINK if solute else "#64b5f6", color=INK)
            k += solute
    assert k >= 5
    f.label(P(80, -16), "pink: solute; blue: solvent; evenly spread", size=11)
    return f

@fig
def saturation():
    """Adding spoon after spoon of salt: dissolves at first (unsaturated); later some stays at the bottom (saturated)."""
    f = Fig("saturation")
    limit = 4
    for i, spoons in enumerate([1, 3, 6]):
        ox = i * 160
        beaker(f, ox)
        left = max(0, spoons - limit)
        if left:
            f.poly([P(ox + 15, 0), P(ox + 75, 0), P(ox + 60, 4 * left), P(ox + 30, 4 * left)], fill="#ffffff", color=GREY)
        f.label(P(ox + 45, -16), f"{spoons} spoon{'s' if spoons > 1 else ''}", size=11, bold=True)
        f.label(P(ox + 45, -32), "saturated: some left over" if left else "unsaturated: all dissolved", size=10, color=RED if left else BLUE)
    return f

@fig
def heating_soda():
    """Undissolved baking soda dissolves when the saturated solution is warmed; more can then be added."""
    f = Fig("heating_soda")
    added = 4
    for i, T in enumerate([20, 50, 70]):
        ox = i * 160
        beaker(f, ox)
        left = max(0, added - solubility(T))
        if left:
            f.poly([P(ox + 20, 0), P(ox + 70, 0), P(ox + 58, 5 * left), P(ox + 32, 5 * left)], fill="#ffffff", color=GREY)
        f.label(P(ox + 45, -16), f"{T} °C", size=12, bold=True)
        f.label(P(ox + 45, -32), "some left at the bottom" if left else "all dissolved", size=10)
    assert solubility(20) < solubility(50) < solubility(70)
    f.label(P(205, 140), "the same 4 spoons of baking soda, warmed", size=11)
    return f

@fig
def concentration():
    """2 spoons in 100 mL versus 4 spoons in 50 mL: per 100 mL that is 2 and 8 spoons."""
    f = Fig("concentration")
    cases = [(2, 100), (4, 50)]
    per100 = [Fr(s * 100, v) for s, v in cases]
    assert per100 == [2, 8]
    for i, (s, v) in enumerate(cases):
        ox = i * 200
        beaker(f, ox, level=v * 0.8)
        rnd = random.Random(i)
        for k in range(s * 6):
            f.dot(P(ox + rnd.uniform(6, 84), rnd.uniform(4, v * 0.8 - 4)), color="#ffffff" if False else "#e65100")
        f.label(P(ox + 45, -16), f"{s} spoons in {v} mL", size=11, bold=True)
        f.label(P(ox + 45, -32), f"= {per100[i]} spoons per 100 mL", size=10, color=RED)
    return f

@fig
def crowded():
    """Density as crowding: the same box holds many or few particles; more mass in the same volume = denser."""
    f = Fig("crowded")
    for i, (n, lab) in enumerate([(30, "dense: many particles in the box"), (8, "less dense: few particles")]):
        ox = i * 200
        rect(f, ox, 0, ox + 130, 100)
        rnd = random.Random(i + 5)
        cells = [(a, b) for a in range(6) for b in range(5)]; rnd.shuffle(cells)
        for a, b in cells[:n]:
            c = P(ox + 13 + a * 21, 12 + b * 19)
            f.poly([along(c, 30 * t, 7) for t in range(12)], fill="#64b5f6", color=INK)
        f.label(P(ox + 65, -16), lab, size=11, bold=True)
    return f

@fig
def cylinder():
    """A 100 mL measuring cylinder: numbered marks every 10 mL, 10 small divisions between them (1 mL each);
    water at 50 mL read at the bottom of the meniscus with the eye level with it."""
    f = Fig("cylinder")
    per_mL = 2.6
    least = Fr(20 - 10, 10)
    assert least == 1
    level = 50
    x0, x1 = 0, 50
    rect(f, x0, 0, x1, level * per_mL, fill=WATER, color=WATER)
    f.seg(P(x0, 0), P(x0, 110 * per_mL)); f.seg(P(x1, 0), P(x1, 110 * per_mL)); f.seg(P(x0 - 12, 0), P(x1 + 12, 0), w=3)
    for v in range(0, 101):
        y = v * per_mL
        big = v % 10 == 0
        f.seg(P(x1 - (14 if big else 6), y), P(x1, y), color=INK, w=1.4 if big else 0.7)
        if big and v: f.label(P(x1 + 6, y), f"{v}", anchor="start", size=10)
    f.carc(P(25, level * per_mL + 22), 25, 220, 320, color=BLUE, w=2)
    f.label(P(x1 + 32, 104 * per_mL), "mL", anchor="start", size=10)
    f.seg(P(-90, level * per_mL), P(-10, level * per_mL), color=RED, w=1.4, dash="4,3")
    f.circle(P(-100, level * per_mL), 7, color=INK, w=2); f.dot(P(-97, level * per_mL))
    f.label(P(-100, level * per_mL - 22), "eye level with the bottom of the curve", size=10)
    f.label(P(110, 60 * per_mL), "10 small divisions between 10 and 20", anchor="start", size=11)
    f.label(P(110, 60 * per_mL - 18), "1 division = 10 mL ÷ 10 = 1 mL", anchor="start", size=11, bold=True)
    f.label(P(110, level * per_mL), "reading: 50 mL", anchor="start", size=11, color=RED)
    return f

@fig
def displacement():
    """Volume of a stone: water 50 mL, stone lowered in on a thread, 55 mL; stone = 5 cm3. Mass 16.4 g -> 3.28 g/cm3."""
    f = Fig("displacement")
    a, b = 50, 55
    V = b - a
    assert V == 5 and density(Fr(164, 10), V) == Fr(328, 100)
    k = 2.2
    for i, lev in enumerate([a, b]):
        ox = i * 170
        rect(f, ox, 0, ox + 40, lev * k, fill=WATER, color=WATER)
        f.seg(P(ox, 0), P(ox, 80 * k)); f.seg(P(ox + 40, 0), P(ox + 40, 80 * k)); f.seg(P(ox - 10, 0), P(ox + 50, 0), w=3)
        for v in range(0, 81, 10):
            f.seg(P(ox + 30, v * k), P(ox + 40, v * k), w=1)
        f.seg(P(ox - 6, lev * k), P(ox + 46, lev * k), color=RED, w=1.4)
        f.label(P(ox + 52, lev * k), f"{lev} mL", anchor="start", size=11, color=RED)
        if i:
            f.seg(P(ox + 20, 80 * k + 20), P(ox + 20, 30), color=GREY, w=1)
            f.poly([P(ox + 12, 14), P(ox + 28, 12), P(ox + 30, 28), P(ox + 14, 32)], fill="#8d6e63")
        f.label(P(ox + 20, -18), "(a) water only" if not i else "(b) stone in", size=11, bold=True)
    f.label(P(100, -42), "stone's volume = 55 − 50 = 5 mL = 5 cm³", size=11, bold=True)
    return f

@fig
def earth_layers():
    """Layers of the Earth: crust, upper mantle, lower mantle, outer core (liquid), inner core (solid); denser inwards."""
    f = Fig("earth_layers")
    layers = [("crust", 150, "#a1887f", 2.7), ("upper mantle", 140, "#ef6c00", 3.4), ("lower mantle", 105, "#f57c00", 5.0),
              ("outer core (liquid)", 70, "#fbc02d", 11.0), ("inner core (solid)", 35, "#fff59d", 13.0)]
    assert all(a[3] < b[3] for a, b in zip(layers, layers[1:]))
    for name, r, col, d in layers:
        f.poly([along(P(0, 0), t, r) for t in range(90, 271, 6)] + [P(0, -r)], fill=col)
    for i, (name, r, col, d) in enumerate(layers):
        nxt = layers[i + 1][1] if i + 1 < len(layers) else 0
        y = (r + nxt) / 2
        f.seg(P(0, y), P(40, y), color=GREY, w=1)
        f.label(P(46, y), name, anchor="start", size=11)
    arrow(f, P(-170, 140), P(-170, 10), color=RED)
    f.label(P(-176, 80), "denser", anchor="end", size=11, color=RED)
    return f

@fig
def oranges():
    """Q8: an unpeeled orange floats; the peeled orange sinks."""
    f = Fig("oranges")
    for i, (lab, peeled) in enumerate([("(a) with peel: floats", False), ("(b) peeled: sinks", True)]):
        ox = i * 180
        beaker(f, ox, w=120, h=140, level=110)
        y = 100 if not peeled else 24
        r = 24 if not peeled else 20
        f.poly([along(P(ox + 60, y), 15 * t, r) for t in range(24)], fill="#ff9800" if not peeled else "#ffcc80")
        f.label(P(ox + 60, -16), lab, size=11, bold=True)
    return f

@fig
def q12_setup():
    """Q12: a test tube full of water closed by a cork with a thin glass tube; placed in hot water, the level in the thin tube rises."""
    f = Fig("q12_setup")
    for i, hot in enumerate([False, True]):
        ox = i * 200
        if hot:
            rect(f, ox - 50, 0, ox + 50, 90, fill="#ffccbc", color="#ffccbc")
            f.seg(P(ox - 50, 0), P(ox - 50, 110)); f.seg(P(ox + 50, 0), P(ox + 50, 110)); f.seg(P(ox - 50, 0), P(ox + 50, 0))
            f.label(P(ox + 56, 40), "hot water (about 70 °C)", anchor="start", size=10)
        rect(f, ox - 14, 10, ox + 14, 130, fill=WATER); f.carc(P(ox, 10), 14, 180, 360, color=INK, w=2)
        rect(f, ox - 16, 120, ox + 16, 138, fill="#8d6e63")
        lev = 170 if not hot else 205
        rect(f, ox - 3, 138, ox + 3, 230); rect(f, ox - 3, 138, ox + 3, lev, fill=BLUE, color=BLUE)
        f.seg(P(ox + 6, lev), P(ox + 24, lev), color=RED, w=1.4)
        f.label(P(ox, -18), "(a) at room temperature" if not hot else "(b) in hot water: level rises", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
