"""Figures for class 4 World Around Us Ch 10, Our Sky.
The Sun's daily path puts three Suns on one arc over the horizon (East low, overhead high, West low), with each
height asserted. The day's shadows are drawn by real geometry: for each time of day a ray from the Sun (at a
given height in the sky) grazes the top of the same stick, and the shadow ends where the ray meets the ground;
the script asserts the morning and evening shadows are longer than the noon one and point opposite ways, away
from the Sun. The torch picture draws rays from the bulb past the top of a stick to a wall, with the torch near
and then far; the shadow heights come from the rays and are asserted (near torch -> bigger shadow). The Moon
shapes are drawn from the phase angle: the lit part is bounded by the Moon's edge and an ellipse, and the lit
fraction is asserted to grow to full Moon and shrink back. Saptarshi's seven stars are asserted to be seven,
and the Pole Star is placed on the line through the two 'pointer' stars of the bowl."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SUN, SKY, GROUND, NIGHT, MOON, DARK, SHADOW = "#ffd54f", "#e3f2fd", "#c5e1a5", "#1a237e", "#fff9c4", "#3949ab", "#616161"

def sun(f, c, r=18):
    for k in range(12):
        f.seg(along(c, k * 30, r + 4), along(c, k * 30, r + 11), color="#f9a825", w=2)
    disc(f, c, r, SUN, color="#f9a825")

# ---------------------------------------------------------------- the Sun's journey across the sky
PATH = [("Morning", 160, "low, in the East"), ("Noon", 90, "high, nearly overhead"), ("Evening", 20, "low, in the West")]

@fig
def sun_path():
    f = Fig("sun_path")
    c, R = P(0, 0), 260
    box(f, -330, -60, 660, 60, fill=GROUND)
    f.carc(c, R, 0, 180, color=HELP, w=1.6, dash="6,6")
    heights = {}
    for name, a, note in PATH:
        s = along(c, a, R)
        heights[name] = s[1]
        sun(f, s)
        off = (0, 44) if a == 90 else (0, -48)
        f.label(add(s, off), name, bold=True, size=15)
        f.label(add(s, (off[0], off[1] - 20)), note, size=12, color=HELP)
    assert heights["Noon"] > heights["Morning"] and heights["Noon"] > heights["Evening"]
    f.label(P(-300, -30), "EAST", bold=True, size=16, color=GIVEN)
    f.label(P(300, -30), "WEST", bold=True, size=16, color=GIVEN)
    return f

# ---------------------------------------------------------------- shadows through the day
STICK = 70
TIMES = [("Morning", 25, "East"), ("Noon", 80, "overhead"), ("Evening", 25, "West")]    # Sun's height in degrees

@fig
def shadows_day():
    f = Fig("shadows_day")
    out = {}
    for k, (name, elev, side) in enumerate(TIMES):
        x0 = k * 330
        base = P(x0, 0)
        top = P(x0, STICK)
        L = STICK / math.tan(math.radians(elev))           # shadow length from the ray
        sgn = {"East": 1, "West": -1, "overhead": 1}[side]  # Sun in the East (left) -> shadow falls right (West)
        tip = P(x0 + sgn * L, 0)
        sunpos = along(top, dirto(tip, top), 110 if elev < 60 else 90)
        out[name] = (L, sgn)
        box(f, x0 - 160, -30, 320, 30, fill=GROUND)
        f.seg(base, tip, color=SHADOW, w=9)
        f.seg(sunpos, tip, color="#f9a825", w=1.4, dash="5,5")
        f.seg(base, top, color="#6d4c41", w=6)
        sun(f, sunpos, 15)
        f.label(P(x0, -52), name, bold=True, size=16)
        f.label(P(x0, -72), ("long shadow" if L > STICK else "short shadow"), size=13, color=HELP)
    assert out["Morning"][0] > out["Noon"][0] and out["Evening"][0] > out["Noon"][0]
    assert out["Morning"][1] == -out["Evening"][1], "morning and evening shadows point opposite ways"
    f.label(P(-150, 150), "East", bold=True, size=14, color=GIVEN)
    f.label(P(2 * 330 + 150, 150), "West", bold=True, size=14, color=GIVEN)
    return f

# ---------------------------------------------------------------- torch near, torch far
WALL, H = 340, 40           # wall distance from the torch; stick height above the torch's level

def torch_scene(f, y0, d, title):
    bulb = P(0, y0)
    box(f, -50, y0 - 10, 44, 20, fill="#90a4ae")
    f.poly([P(-6, y0 - 14), P(6, y0 - 6), P(6, y0 + 6), P(-6, y0 + 14)], fill="#fff176")
    stick = d
    f.seg(P(stick, y0 - H), P(stick, y0 + H), color="#6d4c41", w=6)
    # rays from the bulb past the two ends of the stick to the wall
    ends = []
    for s in (+1, -1):
        e = P(stick, y0 + s * H)
        w = P(WALL, y0 + s * H * WALL / d)
        f.seg(bulb, w, color="#f9a825", w=1.3, dash="5,5")
        ends.append(w)
    f.seg(P(WALL + 8, y0 - 130), P(WALL + 8, y0 + 130), color=INK, w=4)          # the wall
    f.seg(ends[0], ends[1], color=SHADOW, w=12)
    f.label(P(160, y0 - 150), title, bold=True, size=15)
    return ends[0][1] - ends[1][1]

@fig
def torch_shadow():
    f = Fig("torch_shadow")
    near = torch_scene(f, 0, 80, "Torch near the stick: big shadow")
    far = torch_scene(f, -330, 200, "Torch far from the stick: small shadow")
    assert near > far
    return f

# ---------------------------------------------------------------- shapes of the Moon
PHASES = [(0, "Amavasya", "new Moon"), (45, "crescent", ""), (90, "half", ""), (135, "more than half", ""),
          (180, "Poornima", "full Moon"), (225, "more than half", ""), (270, "half", ""), (315, "crescent", ""),
          (360, "Amavasya", "new Moon")]
DAYS = [0, 4, 7, 11, 15, 18, 22, 26, "29–30"]

def moon(f, c, phi, r=30):
    disc(f, c, r, DARK, color="#90a4ae")
    k = math.cos(math.radians(phi))
    lit = (1 - k) / 2                                      # fraction of the face that is lit
    if lit < 1e-6:
        return lit
    side = 1 if (phi % 360) <= 180 else -1                 # growing: lit on the right; shrinking: lit on the left
    limb = [add(c, (side * r * math.cos(math.radians(t)), r * math.sin(math.radians(t)))) for t in range(90, -91, -10)]
    term = [add(c, (side * k * r * math.cos(math.radians(t)), r * math.sin(math.radians(t)))) for t in range(-90, 91, 10)]
    f.poly(limb + term, fill=MOON, color="#f9a825")
    return lit

@fig
def moon_shapes():
    f = Fig("moon_shapes")
    lits = []
    for k, (phi, name, sub) in enumerate(PHASES):
        c = P(k * 84, 0)
        lits.append(moon(f, c, phi))
        f.label(P(c[0], -52), name, bold=name in ("Amavasya", "Poornima"), size=12)
        if sub:
            f.label(P(c[0], -68), sub, size=11, color=HELP)
        f.label(P(c[0], 46), "day " + str(DAYS[k]), size=11, color=GIVEN)
    assert all(lits[i] < lits[i + 1] for i in range(4)) and all(lits[i] > lits[i + 1] for i in range(4, 8))
    assert lits[0] == lits[-1] == 0 and abs(lits[4] - 1) < 1e-9
    return f

# ---------------------------------------------------------------- Saptarshi and the Pole Star
STARS = [P(0, 0), P(70, -12), P(120, -60), P(190, -70), P(200, -150), P(290, -170), P(300, -90)]   # handle .. bowl
NAMES_NOTE = "Saptarshi: seven stars, like a big ladle"

@fig
def saptarshi():
    f = Fig("saptarshi")
    box(f, -60, -230, 500, 440, fill=NIGHT)
    assert len(STARS) == 7
    order = [0, 1, 2, 3, 4, 5, 6, 3]
    for a, b in zip(order, order[1:]):
        f.seg(STARS[a], STARS[b], color="#9fa8da", w=1.6)
    for s in STARS:
        disc(f, s, 7, "#fffde7", color="#fffde7")
    # the two outer stars of the bowl point to the Pole Star
    p1, p2 = STARS[5], STARS[6]
    a = dirto(p1, p2)
    pole = along(p2, a, 2.8 * dist(p1, p2))
    f.seg(p2, pole, color="#ffcc80", w=1.4, dash="6,6")
    assert abs(dirto(p1, pole) - a) < 1e-6                 # on the pointers' line
    disc(f, pole, 9, "#ffe082", color="#ffe082")
    f.label(add(pole, (-20, 18)), "Pole Star (Dhruva Tara)", bold=True, size=14, color="#ffe082")
    f.label(P(170, -205), NAMES_NOTE, size=14, color="#e8eaf6")
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
