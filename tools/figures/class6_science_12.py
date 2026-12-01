"""Figures for class 6 science Ch 12, Beyond Earth. Star patterns are drawn from our own coordinates (not traced from
the book): the Pole Star is placed five times the pointer stars' gap beyond them (asserted), and Sirius lies on the
line of Orion's belt (asserted collinear). The planet row is drawn in order of distance from the Sun (asserted), and
the night-time picture turns the Big Dipper round the Pole Star by 15 degrees an hour (anticlockwise)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SKY, STAR, LINE, GOLD = "#0d1b2a", "#ffffff", "#ef5350", "#ffd54f"

def sky(f, x0, y0, x1, y1):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=SKY, color=SKY)

def star(f, p, r=3.0, col=STAR):
    f.poly([along(p, t, r) for t in range(0, 360, 45)], fill=col, color=col)

DIPPER = [P(0, 0), P(30, 8), P(55, 12), P(78, 10), P(82, -15), P(115, -12), P(112, 15)]   # handle ... bowl; last two are the pointers
def polaris():
    merak, dubhe = DIPPER[5], DIPPER[6]
    v = (dubhe[0] - merak[0], dubhe[1] - merak[1])
    return add(dubhe, mul(v, 5))
def little_dipper():
    p = polaris()
    return [p, add(p, (-17, -10)), add(p, (-27, -22)), add(p, (-31, -38)), add(p, (-49, -42)), add(p, (-51, -58)), add(p, (-33, -54))]

def dipper_scene(f, show_lines, ox=40, oy=40):
    sky(f, 0, 0, 300, 240)
    def T(p): return add(p, (ox, oy))
    for p in DIPPER: star(f, T(p), 3.2)
    for p in little_dipper(): star(f, T(p), 2.2)
    star(f, T(polaris()), 3.4, GOLD if show_lines else STAR)
    for p in (P(220, 30), P(250, 200), P(20, 210), P(180, 110), P(260, 90)): star(f, p, 1.4)
    if show_lines:
        for a, b in zip(DIPPER, DIPPER[1:] + [DIPPER[3]]): f.seg(T(a), T(b), color=LINE, w=1.4)
        ld = little_dipper()
        for a, b in zip(ld, ld[1:] + [ld[3]]): f.seg(T(a), T(b), color="#64b5f6", w=1.4)
        f.seg(T(DIPPER[6]), T(polaris()), color=GOLD, w=1, dash="4,4")
        f.label(T(P(40, -30)), "Big Dipper (Saptarishi)", size=10, color=LINE, bold=True)
        f.label(add(T(polaris()), (8, 8)), "Pole Star (Dhruva tara)", anchor="start", size=10, color=GOLD, bold=True)
        f.label(add(T(polaris()), (-60, -70)), "Little Dipper", size=10, color="#64b5f6", bold=True)

@fig
def dipper_stars():
    f = Fig("dipper_stars"); dipper_scene(f, False); return f

@fig
def dipper_answer():
    f = Fig("dipper_answer")
    merak, dubhe = DIPPER[5], DIPPER[6]
    assert abs(dist(dubhe, polaris()) - 5 * dist(merak, dubhe)) < 1e-6
    dipper_scene(f, True)
    return f

ORION = {"Betelgeuse": P(0, 60), "Bellatrix": P(50, 55), "belt1": P(12, 10), "belt2": P(25, 5), "belt3": P(38, 0), "Saiph": P(10, -50), "Rigel": P(55, -45)}
def sirius():
    a, b = ORION["belt1"], ORION["belt3"]
    return add(b, mul((b[0] - a[0], b[1] - a[1]), 3.5))

def orion_scene(f, show_lines, ox=60, oy=110):
    sky(f, 0, 0, 340, 230)
    def T(p): return add(p, (ox, oy))
    for n, p in ORION.items(): star(f, T(p), 3.4 if n in ("Betelgeuse", "Rigel") else 2.6, "#ffab91" if n == "Betelgeuse" else STAR)
    star(f, T(sirius()), 4.2)
    for p in (P(300, 200), P(20, 20), P(280, 40), P(150, 210), P(320, 120)): star(f, p, 1.4)
    if show_lines:
        o = ORION
        for a, b in (("Betelgeuse", "belt1"), ("Bellatrix", "belt3"), ("belt1", "belt2"), ("belt2", "belt3"), ("belt1", "Saiph"), ("belt3", "Rigel"), ("Betelgeuse", "Bellatrix")):
            f.seg(T(o[a]), T(o[b]), color=LINE, w=1.4)
        f.seg(T(o["belt3"]), T(sirius()), color=GOLD, w=1, dash="4,4")
        f.label(T(P(25, 85)), "Orion (the hunter)", size=10, color=LINE, bold=True)
        f.label(add(T(sirius()), (0, -16)), "Sirius", size=10, color=GOLD, bold=True)
        f.label(T(P(8, 74)), "Betelgeuse (Ardra)", anchor="start", size=9, color="#ffab91")

@fig
def orion_stars():
    f = Fig("orion_stars"); orion_scene(f, False); return f

@fig
def orion_answer():
    f = Fig("orion_answer")
    a, b, c = ORION["belt1"], ORION["belt3"], sirius()
    cross = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    assert abs(cross) < 1e-6
    orion_scene(f, True)
    return f

PLANETS = [("Mercury", 0.39, 4, "#b0bec5"), ("Venus", 0.72, 7, "#ffe0b2"), ("Earth", 1.0, 7, "#64b5f6"), ("Mars", 1.52, 5, "#ef6c00"),
           ("Jupiter", 5.2, 20, "#d7ccc8"), ("Saturn", 9.6, 17, "#fff59d"), ("Uranus", 19.2, 11, "#b2ebf2"), ("Neptune", 30.1, 11, "#5c6bc0")]

@fig
def solar_system():
    """The planets in order from the Sun (sizes and distances not to scale), with the asteroid belt between Mars and Jupiter."""
    f = Fig("solar_system")
    assert [p[1] for p in PLANETS] == sorted(p[1] for p in PLANETS)
    f.poly([P(-80, -70), P(640, -70), P(640, 70), P(-80, 70)], fill=SKY, color=SKY)
    f.poly([along(P(-40, 0), t, 46) for t in range(-90, 91, 10)], fill="#ffb300")
    f.label(P(-30, -56), "Sun", size=11, color="#ffffff", bold=True)
    x = 30
    for i, (n, d, r, col) in enumerate(PLANETS):
        f.poly([along(P(x, 0), t, r) for t in range(0, 360, 20)], fill=col)
        if n == "Saturn": f.seg(P(x - 28, -4), P(x + 28, 4), color="#fff59d", w=2)
        f.label(P(x, -30 if i % 2 else 30), n, size=10, color="#ffffff")
        x += 42 if i < 3 else (90 if i == 3 else 78)
        if n == "Mars":
            for k in range(14): star(f, P(x - 60 + (k % 7) * 6, -20 + (k // 7) * 40 + (k % 3) * 3), 1.2, "#bdbdbd")
            f.label(P(x - 44, 50), "asteroid belt", size=9, color="#bdbdbd")
    return f

@fig
def dipper_night():
    """Q10: the Big Dipper at 8 pm, 11 pm and 2 am: it turns round the Pole Star (anticlockwise), while the Pole Star stays put."""
    f = Fig("dipper_night")
    sky(f, -170, -170, 170, 170)
    pole = P(0, 0); star(f, pole, 4, GOLD)
    f.label(P(8, -12), "Pole Star", anchor="start", size=10, color=GOLD)
    base = [add(p, (-polaris()[0], -polaris()[1])) for p in DIPPER]
    for k, (lab, col) in enumerate([("8 pm", "#ffffff"), ("11 pm", "#90caf9"), ("2 am", "#a5d6a7")]):
        ang = 45 * k   # 15 degrees per hour, 3 hours apart
        assert ang == 15 * 3 * k
        pts = [along(pole, dirto(pole, p) + ang, dist(pole, p) * 0.75) for p in base]
        for p in pts: star(f, p, 2.6, col)
        for a, b in zip(pts, pts[1:] + [pts[3]]): f.seg(a, b, color=col, w=1)
        f.label(add(pts[0], (0, -14)), lab, size=10, color=col, bold=True)
    return f

@fig
def sun_earth_size():
    """The Sun's diameter is about 100 times the Earth's."""
    f = Fig("sun_earth_size")
    R = 150
    f.poly([along(P(0, 0), t, R) for t in range(0, 360, 5)], fill="#ffe082", color="#ffb300")
    f.label(P(0, 0), "Sun", size=14, bold=True)
    e = 2 * R / 100
    f.poly([along(P(R + 30, 0), t, e / 2 + 0.5) for t in range(0, 360, 30)], fill="#1e88e5")
    f.label(P(R + 30, 14), "Earth", size=10, bold=True)
    f.label(P(40, -170), "Sun and Earth drawn to the same scale: about 100 Earths fit across the Sun", size=10)
    assert abs(2 * R / e - 100) < 1e-9
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
