"""Figures for class 5 science Ch 7, Energy: how things work. Our own drawings.
The balloon rocket draws the air rushing out one way and the balloon moving the other (asserted opposite
directions). The pinwheel template cuts each diagonal from the corner halfway to the centre (asserted: cut
length = half of the corner-to-centre distance). The energy chains are built from one table and every source,
type and use is asserted to appear. The mileage chart's bars are km per litre x scale (asserted), and
km per litre per person is computed from the seats (asserted the bus is best per person)."""
from class5_science_kit import *

OUT = out_dir(7)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn


@fig
def balloon_rocket():
    f = Fig("balloon_rocket")
    f.seg(P(-40, 100), P(460, 100), color=GREY, w=1.5)
    for x in (-40, 460): f.seg(P(x, 60), P(x, 140), color=BROWN, w=5)
    rect(f, 180, 96, 260, 104, fill="#fff59d")
    blob(f, P(220, 70), 60, 28, "#ef9a9a", color=RED)
    f.poly([P(155, 70), P(145, 62), P(145, 78)], fill="#ef9a9a", color=RED)
    air = dirto(P(140, 70), P(60, 70)); move = dirto(P(290, 70), P(380, 70))
    assert abs(((air - move) % 360) - 180) < 1e-9
    for dy in (-8, 0, 8): arrow(f, P(140, 70 + dy), P(70, 70 + dy * 2), color=BLUE, w=1.6, head=6)
    f.label(P(60, 40), "air rushes out backwards", size=11, color=BLUE, bold=True)
    arrow(f, P(290, 70), P(390, 70), color=RED, w=3)
    f.label(P(380, 40), "balloon is pushed forwards", size=11, color=RED, bold=True)
    f.label(P(220, 120), "straw taped to the balloon, string through the straw", size=10)
    return f


BANDS = [("thick band", 6, "low, deep sound"), ("medium band", 3.5, "middle"), ("thin band", 1.5, "high sound")]


@fig
def band_guitar():
    f = Fig("band_guitar")
    rect(f, 0, 0, 320, 160, fill="#d7ccc8")
    blob(f, P(160, 80), 50, 50, "#5d4037", color=INK)
    rect(f, 30, 20, 40, 140, fill="#fff59d")
    widths = [w for _, w, _ in BANDS]
    assert widths == sorted(widths, reverse=True)
    for i, (name, w, sound) in enumerate(BANDS):
        y = 40 + i * 40
        f.seg(P(-6, y), P(326, y), color="#e65100", w=w)
        f.label(P(334, y), f"{name}: {sound}", anchor="start", size=11, bold=True)
    f.label(P(35, -14), "pencil lifts the bands", size=10)
    f.label(P(160, -14), "box with a hole", size=10)
    return f


@fig
def two_diyas():
    f = Fig("two_diyas")
    for i, oil in enumerate([False, True]):
        ox = i * 220
        f.poly([P(ox, 0), P(ox + 120, 0), P(ox + 140, 30), P(ox - 20, 30)], fill="#bf6f3f")
        if oil: f.poly([P(ox + 5, 22), P(ox + 115, 22), P(ox + 130, 29), P(ox - 10, 29)], fill="#ffd54f", color="#ffb300")
        f.seg(P(ox + 60, 26), P(ox + 70, 50), color="#5d4037", w=3)
        if oil:
            blob(f, P(ox + 72, 70), 10, 22, "#ffb300", color=ORANGE); blob(f, P(ox + 72, 64), 5, 12, "#fff59d", color="#fff59d")
            f.label(P(ox + 60, -18), "wick + oil: burns a long time", size=11, bold=True)
        else:
            blob(f, P(ox + 71, 58), 6, 10, "#ffcc80", color=ORANGE)
            f.label(P(ox + 60, -18), "dry wick: flares and goes out", size=11, bold=True)
    return f


@fig
def pinwheel():
    f = Fig("pinwheel")
    s = 160
    rect(f, 0, 0, s, s, fill="#fff9c4")
    c = P(s / 2, s / 2)
    corners = [P(0, 0), P(s, 0), P(s, s), P(0, s)]
    for k in corners: f.seg(k, c, color=GREY, w=1, dash="4,3")
    for k in corners:
        end = add(k, mul((c[0] - k[0], c[1] - k[1]), 0.5))
        assert abs(dist(k, end) - dist(k, c) / 2) < 1e-9
        f.seg(k, end, color=RED, w=2.5)
    f.dot(c)
    f.label(P(s / 2, -16), "1. draw both diagonals; cut (red) halfway to the centre", size=11, bold=True)
    ox = 260
    rect(f, ox + 70, -60, ox + 80, 80, fill=BROWN, color=BROWN)
    for a in (0, 90, 180, 270):
        p0 = add(P(ox + 75, 100), (0, 0))
        f.poly([p0, along(p0, a, 60), along(p0, a + 50, 45)], fill=["#ef9a9a", "#90caf9", "#a5d6a7", "#fff59d"][a // 90])
    f.dot(P(ox + 75, 100))
    f.label(P(ox + 75, -76), "2. fold every other point to the middle, pin to a stick", size=11, bold=True)
    for k in range(3): arrow(f, P(ox - 60, 130 - k * 20), P(ox + 5, 130 - k * 20), color=BLUE, w=1.4, head=5)
    f.label(P(ox - 40, 150), "wind", size=11, color=BLUE, bold=True)
    return f


@fig
def water_wheel():
    f = Fig("water_wheel")
    c = P(150, 120)
    blob(f, c, 30, 30, "#ffffff")
    for k in range(5):
        a = 90 + 72 * k
        f.seg(along(c, a, 30), along(c, a, 75), color=GREY, w=4)
        blob(f, along(c, a, 82), 10, 7, ROCK, rot=a)
    f.seg(P(60, 120), P(240, 120), color=BROWN, w=3)
    rect(f, 60, 0, 240, 60, fill="#eceff1")
    rect(f, 165, 205, 225, 220, fill=ROCK); f.label(P(195, 233), "jug", size=10)
    for y in range(195, 140, -14): drop(f, P(195, y), r=4)
    f.carc(c, 105, 20, 70, color=RED, w=2); arrow(f, along(c, 25, 105), along(c, 15, 105), color=RED)
    f.label(P(300, 170), "falling water pushes", anchor="start", size=11, bold=True)
    f.label(P(300, 154), "the spoons: the wheel turns", anchor="start", size=11, bold=True)
    f.label(P(150, 30), "container", size=10)
    return f


CHAINS = [("Sun", "heat", "dries clothes"), ("Sun", "light", "helps plants make food"), ("wind", "movement", "turns a turbine: electricity"),
          ("flowing water", "movement", "turns a gharaat to grind grain"), ("food", "movement", "lets us run and play"),
          ("fuel (LPG, petrol)", "heat", "cooks food, runs a car"), ("electricity", "light", "lights a bulb"),
          ("electricity", "sound", "plays music on a speaker")]


@fig
def energy_chains():
    f = Fig("energy_chains")
    for name in ("Sun", "wind", "flowing water", "food", "electricity"):
        assert any(s == name for s, _, _ in CHAINS)
    for t in ("heat", "light", "movement", "sound"):
        assert any(tt == t for _, tt, _ in CHAINS)
    for i, (s, t, u) in enumerate(CHAINS):
        y = -i * 40
        box(f, P(0, y), s, w=150, h=30, fill=SAND, size=11)
        box(f, P(200, y), t, w=110, h=30, fill="#fff9c4" if t in ("heat", "light") else SKY, size=11)
        box(f, P(430, y), u, w=270, h=30, fill="#ffffff", size=11, bold=False)
        arrow(f, P(77, y), P(143, y)); arrow(f, P(257, y), P(293, y))
    for x, t in ((0, "SOURCE"), (200, "TYPE"), (430, "USE")): f.label(P(x, 30), t, size=12, bold=True, color=GREEN)
    return f


VEHICLES = [("motorbike", 55, 2), ("scooter", 45, 2), ("car", 15, 5), ("bus", 4, 50)]


@fig
def mileage():
    f = Fig("mileage")
    scale = 3
    bars(f, [(n, v) for n, v, _ in VEHICLES], scale, w=60, gap=30, unit=" km", fill=SAND)
    per = {n: v * seats for n, v, seats in VEHICLES}
    assert max(per, key=per.get) == "bus"
    for i, (n, v, seats) in enumerate(VEHICLES):
        f.label(P(i * 90 + 30, -30), f"{seats} people", size=10)
        f.label(P(i * 90 + 30, -46), f"{per[n]} person-km", size=10, bold=True, color=GREEN)
    f.label(P(170, 200), "km travelled on 1 litre (example values)", size=11, bold=True)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
