"""Figures for class 8 science Ch 13, Our Home: Earth, a Unique Life Sustaining Planet. The planet chart draws
average temperatures from a table (`PLANETS`) and asserts the two facts the chapter builds on: temperatures fall with
distance from the Sun except that Venus, not Mercury, is the hottest. The habitable-zone picture places each inner
planet by its real distance (AU) and asserts that only the Earth lies inside the zone drawn. The gamete picture asserts
that half + half instructions = one full set."""
import os, sys, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SUN, BLUE, RED, GREY, GREEN = "#ffb300", "#64b5f6", "#e53935", "#90a4ae", "#a5d6a7"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def disc(f, c, r, fill, color=INK):
    f.poly([along(c, t, r) for t in range(0, 360, 6)], fill=fill, color=color)

# name, distance from Sun (AU), average temperature (deg C), radius (Earth = 1), atmosphere?
PLANETS = [("Mercury", 0.39, 170, 0.38, "no"), ("Venus", 0.72, 450, 0.95, "yes, thick"), ("Earth", 1.0, 15, 1.0, "yes"),
           ("Mars", 1.52, -65, 0.53, "yes, very thin"), ("Jupiter", 5.2, -110, 11.2, "yes"), ("Saturn", 9.6, -140, 9.4, "yes"),
           ("Uranus", 19.2, -195, 4.0, "yes"), ("Neptune", 30.1, -200, 3.9, "yes")]

@fig
def planet_temps():
    f = Fig("planet_temps")
    k = 0.32
    f.seg(P(-20, 0), P(8 * 62, 0), color=INK, w=1.5)
    for i, (n, d, T, r, atm) in enumerate(PLANETS):
        x = i * 62 + 20
        col = RED if T > 100 else (GREEN if n == "Earth" else BLUE)
        f.poly([P(x - 18, 0), P(x + 18, 0), P(x + 18, T * k), P(x - 18, T * k)], fill=col)
        f.label(P(x, T * k + (12 if T >= 0 else -12)), f"{T} °C", size=10, bold=True)
        f.label(P(x, -96), n, size=10)
    temps = [p[2] for p in PLANETS]
    assert max(PLANETS, key=lambda p: p[2])[0] == "Venus" and PLANETS[0][0] == "Mercury"
    assert all(a >= b for a, b in zip(temps[2:], temps[3:]))     # from Earth outwards, colder and colder
    f.label(P(250, 170), "average temperature; Venus is hotter than Mercury", size=11, bold=True)
    return f

@fig
def habitable_zone():
    """Inner planets at their real distances (1 AU = 160 px): the zone where water can stay liquid (about 0.95 to 1.4 AU here)."""
    f = Fig("habitable_zone")
    AU = 160; z0, z1 = 0.95, 1.4
    S = P(0, 0)
    f.poly([along(S, t, z1 * AU) for t in range(-30, 31, 2)] + [along(S, t, z0 * AU) for t in range(30, -31, -2)], fill="#c8e6c9", color="#c8e6c9")
    disc(f, S, 22, SUN)
    inside = []
    for n, d, T, r, atm in PLANETS[:4]:
        c = P(d * AU, 0); disc(f, c, 6 + 4 * r, GREEN if n == "Earth" else ("#ffab91" if d < z0 else "#cfd8dc"))
        f.label(P(c[0], -26), n, size=10)
        if z0 <= d <= z1: inside.append(n)
    assert inside == ["Earth"]
    f.label(P(0.6 * AU, 70), "too hot", size=11, color=RED, bold=True)
    f.label(P((z0 + z1) / 2 * AU, 70), "just right", size=11, color="#2e7d32", bold=True)
    f.label(P(1.75 * AU, 70), "too cold", size=11, color=BLUE, bold=True)
    f.label(P(1.1 * AU, -60), "habitable (Goldilocks) zone: liquid water possible", size=10)
    return f

@fig
def greenhouse():
    """Sunlight warms the ground; the warm ground gives off heat rays; gases such as carbon dioxide absorb some and keep the Earth warm."""
    f = Fig("greenhouse")
    f.poly([P(-200, 0), P(200, 0), P(200, 30), P(-200, 30)], fill="#a5d6a7")
    f.poly([P(-200, 140), P(200, 140), P(200, 190), P(-200, 190)], fill="#e3f2fd", color="#bbdefb")
    f.label(P(0, 165), "atmosphere with carbon dioxide and other greenhouse gases", size=10)
    disc(f, P(-170, 260), 20, SUN)
    for x in (-150, -110):
        arrow(f, P(x, 240), P(x + 60, 32), color=SUN, w=2.4)
    f.label(P(-60, 110), "sunlight", size=10, color="#ef6c00")
    arrow(f, P(60, 32), P(90, 140), color=RED, w=2); arrow(f, P(90, 140), P(110, 40), color=RED, w=2)
    f.label(P(120, 90), "heat trapped", anchor="start", size=10, color=RED)
    arrow(f, P(150, 32), P(170, 210), color=RED, w=1.4)
    f.label(P(176, 214), "some escapes", anchor="start", size=10, color=RED)
    return f

@fig
def apple_crust():
    """If the Earth were an apple, the crust (where all life is) would be as thin as the apple's skin."""
    f = Fig("apple_crust")
    layers = [("crust", 120, "#8d6e63"), ("upper mantle", 117, "#ef6c00"), ("lower mantle", 95, "#f57c00"), ("outer core", 60, "#fbc02d"), ("inner core", 28, "#fff59d")]
    for n, r, col in layers:
        f.poly([along(P(0, 0), t, r) for t in range(90, 271, 4)] + [P(0, -r)], fill=col)
    ys = [118, 106, 80, 45, 12]
    for (n, r, col), y in zip(layers, ys):
        f.seg(P(0, y), P(40, y), color=GREY, w=1); f.label(P(46, y), n, anchor="start", size=11)
    assert layers[0][1] - layers[1][1] < 0.03 * layers[0][1]
    f.label(P(-60, -140), "the crust is only a thin skin", size=11, bold=True)
    return f

@fig
def magnetic_shield():
    """The Earth's magnetic field turns aside most high-energy particles from the Sun (solar wind) and space (cosmic rays)."""
    f = Fig("magnetic_shield")
    E = P(0, 0)
    for k in (1.6, 2.4, 3.2):
        pts = [P(40 * k * math.sin(t) ** 2 * math.cos(t) * 1.6, 40 * k * math.sin(t) ** 3) for t in [i * math.pi / 40 for i in range(41)]]
        for s in (1, -1):
            q = [P(s * p[0], p[1]) for p in pts]
            for a, b in zip(q, q[1:]): f.seg(a, b, color=BLUE, w=1.2)
            q2 = [P(s * p[0], -p[1]) for p in pts]
            for a, b in zip(q2, q2[1:]): f.seg(a, b, color=BLUE, w=1.2)
    disc(f, E, 26, "#64b5f6")
    for y in (-60, -20, 20, 60):
        a = P(-260, y); b = P(-140, y); arrow(f, a, b, color=SUN, w=2)
        f.seg(b, P(-150, y + (40 if y > 0 else -40)), color=SUN, w=2)
    f.label(P(-250, 100), "solar wind", size=11, color="#ef6c00", bold=True)
    f.label(P(0, -130), "magnetic field turns most particles aside", size=11)
    return f

@fig
def four_spheres():
    f = Fig("four_spheres")
    spheres = [("atmosphere", "air", P(-130, 70), "#e3f2fd"), ("hydrosphere", "water", P(130, 70), "#bbdefb"),
               ("geosphere", "rocks, soil, minerals", P(-130, -50), "#d7ccc8"), ("biosphere", "all living things", P(130, -50), "#c8e6c9")]
    for n, sub, c, col in spheres:
        disc(f, c, 52, col)
        f.label(P(c[0], c[1] + 6), n, size=11, bold=True); f.label(P(c[0], c[1] - 12), sub, size=10)
    for (a, b) in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
        pa, pb = spheres[a][2], spheres[b][2]; d = dirto(pa, pb)
        f.seg(along(pa, d, 54), along(pb, d + 180, 54), color=GREY, w=1.4, dash="4,3")
    f.label(P(0, 10), "all interact", size=11, color=RED, bold=True)
    return f

@fig
def gametes():
    """Each parent's gamete carries half a set of instructions; joined, the zygote has one full set."""
    f = Fig("gametes")
    half = Fr(1, 2)
    assert half + half == 1
    def cell(c, r, label, n_bars, col):
        disc(f, c, r, col)
        for i in range(n_bars):
            f.seg(P(c[0] - 12 + i * 8, c[1] - 8), P(c[0] - 12 + i * 8, c[1] + 8), color=INK, w=3)
        f.label(P(c[0], c[1] - r - 14), label, size=10)
    cell(P(-180, 40), 30, "father: full set (4)", 4, "#bbdefb")
    cell(P(-180, -60), 30, "mother: full set (4)", 4, "#f8bbd0")
    cell(P(-40, 40), 20, "sperm: half (2)", 2, "#bbdefb")
    cell(P(-40, -60), 24, "egg: half (2)", 2, "#f8bbd0")
    arrow(f, P(-145, 40), P(-62, 40)); arrow(f, P(-145, -60), P(-66, -60))
    arrow(f, P(-20, 30), P(70, -2)); arrow(f, P(-14, -50), P(70, -18))
    cell(P(120, -10), 32, "zygote: full set (2 + 2)", 4, "#e1bee7")
    return f

@fig
def flower():
    """A flower: anthers make pollen (male gametes); ovules deep inside hold the female gametes; after fertilisation ovules become seeds."""
    f = Fig("flower")
    f.seg(P(0, -120), P(0, 0), color="#2e7d32", w=4)
    f.poly([P(-30, 0), P(30, 0), P(18, 50), P(-18, 50)], fill="#c8e6c9")
    for s in (-1, 1):
        f.poly([P(s * 20, 20), P(s * 90, 80), P(s * 70, 100), P(s * 10, 40)], fill="#f8bbd0")
    f.poly([P(-6, 10), P(6, 10), P(6, 70), P(-6, 70)], fill="#a5d6a7")
    disc(f, P(0, 18), 8, "#fff9c4"); f.label(P(14, 14), "ovule", anchor="start", size=10)
    for s in (-1, 1):
        f.seg(P(s * 14, 10), P(s * 30, 70), color="#795548", w=2)
        disc(f, P(s * 30, 74), 6, "#ffd54f")
    f.label(P(40, 78), "anther (pollen)", anchor="start", size=10)
    f.label(P(-60, -30), "stalk", anchor="end", size=10)
    return f

@fig
def vegetative():
    """New plants from parts: a potato's eyes sprout shoots; a money-plant cutting grows roots in water; ginger sprouts."""
    f = Fig("vegetative")
    f.poly([along(P(0, 0), t, 34) if t % 180 else along(P(0, 0), t, 46) for t in range(0, 360, 20)], fill="#d7ccc8")
    for a in (60, 150, 300):
        p = along(P(0, 0), a, 36); f.seg(p, along(p, a, 26), color="#2e7d32", w=3); f.dot(p, color="#5d4037")
    f.label(P(0, -60), "potato: shoots from the 'eyes'", size=10)
    ox = 190
    f.poly([P(ox - 25, -40), P(ox + 25, -40), P(ox + 25, 40), P(ox - 25, 40)], fill="#e3f2fd")
    f.seg(P(ox, -20), P(ox, 90), color="#2e7d32", w=3)
    f.poly([P(ox, 60), P(ox + 30, 80), P(ox + 8, 90)], fill="#81c784")
    for dx in (-10, 0, 10): f.seg(P(ox, -20), P(ox + dx, -36), color="#a1887f", w=1.5)
    f.label(P(ox, -60), "money plant: roots from a cutting", size=10)
    ox = 380
    f.poly([P(ox - 40, -10), P(ox + 30, -14), P(ox + 40, 8), P(ox - 30, 12)], fill="#ffe0b2")
    f.seg(P(ox + 10, 8), P(ox + 14, 60), color="#2e7d32", w=3)
    f.label(P(ox, -60), "ginger: shoots from the stem", size=10)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
