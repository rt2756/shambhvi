"""Figures for class 4 World Around Us Ch 7, How Things Work.
Spinners: each card is drawn from SPINNERS with its stick hole, and the checks say the "balanced" card
really has its hole at the centre and the wobbly one does not. The square spinner's dashed circle is
asserted to pass through all four corners. The colour spinners compute the colour you see when spinning
as the average of the sector colours, so the "looks like" disc is worked out, not picked by eye.
The float-and-sink chart uses one table (OBJECTS) and asserts every object is placed exactly once.
The foil shapes put the flat sheet and the cup on the water line and the ball on the bottom.
The hanging mobile computes the turning push (weight x distance) on each side: the puzzle version is
checked to tip towards A and the answer version to balance exactly."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, BROWN, YELLOW, GREY, WATER = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#d7ccc8", "#fff59d", "#eceff1", "#e3f2fd"

def disc(f, c, r, fill, color=INK):
    f.poly([along(c, k * 10, r) for k in range(36)], fill=fill, color=color)

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

# ---------------------------------------------------------------- four spinners, seen from the top
SPINNERS = [  # name, card shape, hole offset from the centre, extra mark, what happens
    ("Stick at the centre", "circle", (0, 0), None, "spins well"),
    ("Stick away from the centre", "circle", (32, 18), None, "wobbles, falls"),
    ("A square spinner", "square", (0, 0), None, "spins; looks round"),
    ("Ring drawn on a circle", "circle", (0, 0), "ring", "spins; ring stays a ring"),
]

@fig
def spinners():
    f = Fig("spinners")
    R = 70
    for k, (name, shape, off, mark, result) in enumerate(SPINNERS):
        c = P(k * 210, 0)
        if shape == "circle":
            disc(f, c, R, ORANGE)
        else:
            s = R * 0.85
            box(f, c[0] - s, c[1] - s, 2 * s, 2 * s, fill=ORANGE)
        if mark == "ring":
            f.circle(c, 40, color="#d32f2f", w=4)
        hole = add(c, off)
        disc(f, hole, 6, "#5d4037")
        f.dot(c, color=GIVEN)
        f.label(P(c[0], -R - 30), name, bold=True, size=13)
        f.text(P(c[0], -R - 50), "→ " + result, size=13, color=GIVEN if result.startswith("spins") else "#d32f2f")
        balanced = off == (0, 0)
        assert balanced == result.startswith("spins"), name     # only centred cards spin well
        assert dist(c, hole) < (R if shape == "circle" else R * 0.85), name
    f.text(P(315, R + 30), "brown dot = where the toothpick goes;  small blue dot = the centre", size=13, color=GIVEN)
    return f

# ---------------------------------------------------------------- a square looks round when it spins
@fig
def square_spin():
    f = Fig("square_spin")
    s = 80
    corners = [P(s, s), P(-s, s), P(-s, -s), P(s, -s)]
    f.poly(corners, fill=ORANGE)
    r = dist(P(0, 0), corners[0])
    for p in corners:
        assert abs(dist(P(0, 0), p) - r) < 1e-9                 # every corner is the same distance from the centre
        f.dot(p, color="#d32f2f")
    f.circle(P(0, 0), r, color="#d32f2f", w=2, dash="7 6")
    disc(f, P(0, 0), 6, "#5d4037")
    f.carc(P(0, 0), r + 16, 20, 70, color=GIVEN, w=2)
    f.arrows(along(P(0, 0), 70, r + 16), 160, color=GIVEN)
    f.label(P(r + 24, -40), "each corner goes round", anchor="start", size=14, color=GIVEN)
    f.label(P(r + 24, -60), "this dashed circle", anchor="start", size=14, color=GIVEN)
    f.label(P(0, -r - 34), "Spinning fast, your eyes see the circle, not the corners.", size=14)
    return f

# ---------------------------------------------------------------- colour spinners
def hexrgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def rgbhex(t): return "#%02x%02x%02x" % t
def mix(cols):
    rgbs = [hexrgb(c) for c in cols]
    return rgbhex(tuple(round(sum(c[i] for c in rgbs) / len(rgbs)) for i in range(3)))

COLOUR_SPINNERS = [  # sector colours, what you see
    (["#e53935", "#fdd835"], "red + yellow → orange"),
    (["#1e88e5", "#fdd835"], "blue + yellow → greenish grey"),
    (["#e53935", "#fb8c00", "#fdd835", "#43a047", "#1e88e5", "#8e24aa"], "six colours → dull greyish-brown"),
]

@fig
def colour_spinners():
    f = Fig("colour_spinners")
    R = 60
    r, g, b = hexrgb(mix(["#e53935", "#fdd835"]))
    assert r > g > b and r > 200 and 100 < g < 160               # red and yellow average to an orange
    for k, (cols, says) in enumerate(COLOUR_SPINNERS):
        x = k * 370
        c = P(x, 0)
        n = len(cols)
        for i, col in enumerate(cols):
            a0 = 90 - i * 360 / n
            pts = [c] + [along(c, a0 - (360 / n) * j / 20, R) for j in range(21)]
            f.poly(pts, fill=col)
        f.seg(add(c, (R + 12, 0)), add(c, (R + 52, 0)), color=INK, w=2)
        f.arrows(add(c, (R + 52, 0)), 0)
        disc(f, add(c, (R + 125, 0)), R, mix(cols))
        f.text(add(c, (0, -R - 22)), "still", size=13, color=GIVEN)
        f.text(add(c, (R + 125, -R - 22)), "spinning fast", size=13, color=GIVEN)
        f.text(add(c, (95, -R - 46)), says, bold=True, size=14)
    return f

# ---------------------------------------------------------------- what floats, what sinks
OBJECTS = {  # object: floats?
    "wax": True, "marble": False, "thermocol": True, "candle": True, "coin": False,
    "cork": True, "leaf": True, "eraser": False, "steel spoon": False, "ice cube": True,
    "potato": False, "tomato": True, "pumpkin": True, "lemon": True,
}

@fig
def float_sink():
    f = Fig("float_sink")
    floats = [o for o, v in OBJECTS.items() if v]
    sinks = [o for o, v in OBJECTS.items() if not v]
    assert len(floats) + len(sinks) == 14 and not set(floats) & set(sinks)
    rows = max(len(floats), len(sinks))
    H = 80 + rows * 30
    box(f, 0, 0, 260, H, fill=GREEN)
    box(f, 280, 0, 260, H, fill=BROWN)
    f.text(P(130, H - 28), f"Things that float ({len(floats)})", bold=True, size=17)
    f.text(P(410, H - 28), f"Things that sink ({len(sinks)})", bold=True, size=17)
    for j, o in enumerate(floats):
        f.text(P(130, H - 64 - j * 30), o, size=15)
    for j, o in enumerate(sinks):
        f.text(P(410, H - 64 - j * 30), o, size=15)
    return f

# ---------------------------------------------------------------- one piece of foil, three shapes
@fig
def foil_shapes():
    f = Fig("foil_shapes")
    LEVEL, BOTTOM = 0, -120
    titles = [("spread out flat", "floats"), ("pressed into a tight ball", "sinks"), ("shaped like a cup", "floats")]
    for k, (t, res) in enumerate(titles):
        x = k * 240
        box(f, x, BOTTOM, 210, -BOTTOM, fill=WATER, color=HELP)
        f.seg(P(x, LEVEL), P(x + 210, LEVEL), color="#1e88e5", w=2.4)
        if k == 0:
            y = LEVEL                                           # a flat sheet lies on the surface
            f.poly([P(x + 40, y), P(x + 170, y), P(x + 170, y + 5), P(x + 40, y + 5)], fill=GREY)
        elif k == 1:
            y = BOTTOM + 14                                     # the ball lies on the bottom
            disc(f, P(x + 105, y), 14, GREY)
        else:
            y = LEVEL                                           # the cup sits in the water, its rim above it
            f.poly([P(x + 60, y + 22), P(x + 75, y - 18), P(x + 135, y - 18), P(x + 150, y + 22)], fill=GREY)
        assert (y == LEVEL) == (res == "floats"), t
        f.text(P(x + 105, 52), t, bold=True, size=14)
        f.text(P(x + 105, 32), "→ " + res, size=14, color=GIVEN if res == "floats" else "#d32f2f")
    return f

# ---------------------------------------------------------------- the hanging mobile
# toys hang from a stick that is held up in the middle. weights in "toy units", positions in cm from the middle
PUZZLE = [("elephant", 3, -10), ("snake", 1, -5)]                    # all on side A (left)
ANSWER = PUZZLE + [("bird", 3, 10), ("fish", 1, 5)]                  # the same toys copied on side B

def turning(toys):
    return sum(w * x for _, w, x in toys)                          # < 0 tips to A (left), 0 balances

def mobile(f, toys, tilt):
    centre = P(0, 0)
    f.seg(P(0, 70), centre, color=HELP, w=1.6)                      # the string that holds it up
    L = 220
    a, b = along(centre, 180 + tilt, L), along(centre, tilt, L)
    f.seg(a, b, color="#f9a825", w=9)
    disc(f, centre, 5, INK)
    f.text(add(a, (-16, -4)), "A", bold=True, size=18)
    f.text(add(b, (16, -4)), "B", bold=True, size=18)
    for name, w, x in toys:
        top = along(centre, tilt if x > 0 else 180 + tilt, abs(x) * L / 10)
        bottom = add(top, (0, -60))
        f.seg(top, bottom, color=HELP, w=1.4)
        r = 12 + 7 * w
        disc(f, add(bottom, (0, -r)), r, [PINK, BLUE, GREEN, ORANGE][len(name) % 4])
        f.text(add(bottom, (0, -r - 5)), name, size=12, bold=True)
    return f

@fig
def mobile_puzzle():
    f = Fig("mobile_puzzle")
    assert turning(PUZZLE) < 0                                      # it really pulls down on side A
    return mobile(f, PUZZLE, tilt=12)

@fig
def mobile_answer():
    f = Fig("mobile_answer")
    assert turning(ANSWER) == 0                                     # equal toys at equal distances balance
    return mobile(f, ANSWER, tilt=0)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
