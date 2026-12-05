"""Figures for class 3 World Around Us Ch 6, Living in Harmony.
The uses-of-plants web places its seven uses evenly round the centre from one list. The legs chart
draws every creature with exactly the number of legs of the group it sits in (each creature's real leg
count is looked up in LEGS and checked against its group). The size ladder draws each creature as a bar
whose height is its rough length, and checks the bars go from smallest to largest. The ant test checks
the three foods sit one foot apart in a straight line."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, PINK, ORANGE, BLUE, YELLOW, BROWN = "#c8e6c9", "#f8bbd0", "#ffe0b2", "#bbdefb", "#fff59d", "#d7ccc8"

# ---------------------------------------------------------------- what plants give us
USES = [("Shade", "cool place to rest"), ("Wood", "houses, furniture"), ("Fibre", "cotton clothes, jute bags"),
        ("Fresh air", "oxygen to breathe"), ("Fruit", "and vegetables, grains"), ("Medicine", "tulsi, neem, haldi"),
        ("Shelter", "homes for animals")]

@fig
def plant_uses():
    f = Fig("plant_uses")
    c, R = P(0, 0), 210
    disc(f, c, 58, GREEN)
    f.text(P(0, 6), "Plants", bold=True, size=18); f.text(P(0, -16), "give us", size=14)
    n = len(USES)
    for i, (name, note) in enumerate(USES):
        a = 90 - i * 360 / n
        p = along(c, a, R)
        f.seg(along(c, a, 60), along(p, a + 180, 46), color=HELP, w=1.6)
        disc(f, p, 46, YELLOW)
        f.text(add(p, (0, -4)), name, bold=True, size=14)
        f.label(add(p, (0, -66)), note, size=13, color=GIVEN)
    assert abs(360 / n * n - 360) < 1e-9 and n == 7
    return f

# ---------------------------------------------------------------- we need each other
LINKS = [  # from, to, what the first gives the second
    ("Plants", "Animals", "food, shelter"),
    ("Animals", "Plants", "spread seeds, manure"),
    ("Plants", "People", "food, wood, air"),
    ("People", "Plants", "water, care"),
    ("Animals", "People", "milk, company"),
    ("People", "Animals", "food, shelter, care"),
]
SPOTS = {"Plants": (P(0, 260), GREEN), "Animals": (P(-300, -140), ORANGE), "People": (P(300, -140), PINK)}

@fig
def need_each_other():
    f = Fig("need_each_other")
    for name, (p, col) in SPOTS.items():
        disc(f, p, 58, col)
        f.text(add(p, (0, -5)), name, bold=True, size=17)
    for a_, b_, what in LINKS:
        p, q = SPOTS[a_][0], SPOTS[b_][0]
        ang = dirto(p, q)
        side = 16                                            # the two arrows of a pair run side by side
        s = along(along(p, ang, 66), ang - 90, side); e = along(along(q, ang + 180, 66), ang - 90, side)
        f.seg(s, e, color=ANS, w=2.4)
        for k in (+1, -1):
            f.seg(along(e, ang + 180 + 28 * k, 13), e, color=ANS, w=2.4)
        mid = along(mul(add(s, e), 0.5), ang - 90, 22 + len(what) * 3.8 * abs(math.sin(math.radians(ang))))   # clear of slanted arrows
        f.label(mid, what, size=13, color=GIVEN)
    pairs = {(a, b) for a, b, _ in LINKS}
    assert all((b, a) in pairs for a, b in pairs)            # every help goes both ways
    return f

# ---------------------------------------------------------------- two, four, six and eight legs
LEGS = {"hen": 2, "crow": 2, "duck": 2, "cow": 4, "dog": 4, "goat": 4, "ant": 6, "butterfly": 6,
        "grasshopper": 6, "spider": 8}
GROUPS = [(2, ["hen", "crow", "duck"]), (4, ["cow", "dog", "goat"]), (6, ["ant", "butterfly", "grasshopper"]), (8, ["spider"])]

def creature(f, c, n, col):
    """A round body with n legs: 2 hang down, 4 stand in pairs, 6 and 8 spread out from the sides."""
    x, y = c
    if n in (2, 4):
        disc(f, c, 22, col)
        xs = [-8, 8] if n == 2 else [-16, -6, 6, 16]
        for dx in xs:
            f.seg(P(x + dx, y - 20), P(x + dx * 1.1, y - 48), w=3)
        drawn = len(xs)
    else:
        disc(f, c, 18, col)
        per = n // 2; drawn = 0
        for s in (+1, -1):
            for k in range(per):
                a = (0 if s > 0 else 180) + (k - (per - 1) / 2) * 32 * s
                p = along(c, a, 17)
                f.seg(p, along(p, a, 26), w=2.6)
                drawn += 1
    disc(f, add(c, (0, 30 if n in (2, 4) else 24)), 9, col)            # head
    return drawn

@fig
def legs_chart():
    f = Fig("legs_chart")
    for row, (n, names) in enumerate(GROUPS):
        y = -row * 130
        box(f, -170, y - 40, 140, 80, fill=YELLOW)
        f.text(P(-100, y - 6), f"{n} legs", bold=True, size=18)
        for k, name in enumerate(names):
            assert LEGS[name] == n, name
            c = P(60 + k * 150, y + 10)
            drawn = creature(f, c, n, [ORANGE, BROWN, BLUE, GREEN][row])
            assert drawn == n, (name, drawn)
            f.label(P(c[0], y - 58), name, size=14, bold=True)
    return f

# ---------------------------------------------------------------- smallest to largest
SIZES = [("ant", 0.5), ("butterfly", 6), ("sparrow", 15), ("crow", 45), ("cat", 70), ("goat", 120),
         ("cow", 220), ("elephant", 600)]      # rough length in cm

@fig
def size_ladder():
    f = Fig("size_ladder")
    assert all(a[1] < b[1] for a, b in zip(SIZES, SIZES[1:])), "not smallest to largest"
    for k, (name, cm) in enumerate(SIZES):
        x = k * 95
        h = 12 + 40 * math.log10(cm * 10)       # a "growing" scale so the ant still shows
        box(f, x - 30, 0, 60, h, fill=[YELLOW, PINK, ORANGE, BROWN, BLUE, GREEN, ORANGE, "#cfd8dc"][k])
        f.label(P(x, -22), name, bold=True, size=14)
        f.label(P(x, -42), (f"{cm:g} cm" if cm < 100 else f"{cm / 100:g} m"), size=12, color=GIVEN)
    f.label(P(-30, -72), "smallest  →  largest   (bars are not to scale: each step up is many times bigger)", anchor="start", size=13)
    return f

# ---------------------------------------------------------------- the ant food test
FOODS = [("sugar", "sweet", PINK), ("papad", "fried", ORANGE), ("chapati", "cooked", BROWN)]
FOOT = 30.48                                    # one foot in cm, drawn 1 cm = 5 units

@fig
def ant_test():
    f = Fig("ant_test")
    xs = [k * FOOT * 5 for k in range(len(FOODS))]
    assert all(abs((b - a) / 5 - FOOT) < 1e-9 for a, b in zip(xs, xs[1:]))    # one foot apart, one straight line
    f.seg(P(xs[0], -36), P(xs[-1], -36), color=HELP, w=1.2)
    for x, (food, kind, col) in zip(xs, FOODS):
        disc(f, P(x, 0), 22, col)
        f.text(P(x, -5), food[0].upper(), bold=True, size=16)
        f.label(P(x, 40), food, bold=True, size=14)
        f.label(P(x, -60), kind, size=13, color=GIVEN)
    for a, b in zip(xs, xs[1:]):
        f.label(P((a + b) / 2, -24), "1 foot", size=12, color=HELP)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
