"""Figures for class 3 World Around Us Ch 3, Celebrating Festivals.
Road signs are drawn from one table (SIGNS) that gives each sign its shape, symbol and meaning; the
quiz copy numbers them and the answer copy writes the meaning, and a check makes sure every
"must not" sign is a red-ringed circle with a slash and every warning sign is a triangle or diamond,
as the notes teach. The hill picture computes the steepness of the straight path and the hairpin path
and checks the hairpin one is gentler. The seasons wheel places each festival in the season the
notes give it (FESTIVALS) and checks every season has at least two."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, YEL, WHITE, BLUE_S = "#d32f2f", "#ffc107", "#ffffff", "#1565c0"
GREEN, PINK, ORANGE, BLUE, YELLOW = "#c8e6c9", "#f8bbd0", "#ffe0b2", "#bbdefb", "#fff59d"

# ---------------------------------------------------------------- road signs
# order on the quiz: our own order, not the book's
SIGNS = [  # (meaning, kind, symbol)
    ("No U-Turn", "ban", "uturn"),
    ("School Ahead", "warn", "children"),
    ("Speed Breaker", "warn-diamond", "hump"),
    ("No Horn Please", "ban", "horn"),
    ("Men at Work", "warn", "digger"),
    ("No Parking", "ban", "P"),
]

def ring(f, c, r, n=40):
    disc(f, c, r, RED, color=RED)
    disc(f, c, r * 0.78, WHITE, color=RED)

def slash(f, c, r):
    f.seg(along(c, 135, r * 0.78), along(c, -45, r * 0.78), color=RED, w=7)

def stick(f, base, h=26, color=INK):
    """A tiny stick person standing on base."""
    hip = add(base, (0, h * 0.45)); neck = add(base, (0, h * 0.85))
    f.seg(base, hip, color=color, w=3); f.seg(add(base, (8, 0)), hip, color=color, w=3)
    f.seg(hip, neck, color=color, w=3)
    disc(f, add(neck, (0, 6)), 5, color, color=color)
    return neck

def symbol(f, c, sym):
    x, y = c
    if sym == "uturn":
        f.seg(P(x - 10, y - 16), P(x - 10, y + 6), w=5)
        f.carc(P(x, y + 6), 10, 0, 180, color=INK, w=5)
        f.seg(P(x + 10, y + 6), P(x + 10, y - 10), w=5)
        f.poly([P(x + 3, y - 8), P(x + 17, y - 8), P(x + 10, y - 18)], fill=INK)
    elif sym == "horn":
        f.poly([P(x - 18, y - 4), P(x - 4, y - 4), P(x + 14, y - 12), P(x + 14, y + 12), P(x - 4, y + 4), P(x - 18, y + 4)], fill=INK)
    elif sym == "P":
        f.text(P(x, y - 11), "P", bold=True, size=34)
    elif sym == "hump":
        f.seg(P(x - 22, y - 8), P(x + 22, y - 8), w=4)
        f.poly([P(x - 12, y - 8)] + [along(P(x, y - 8), a, 12) for a in range(0, 181, 20)][::-1] + [P(x + 12, y - 8)], fill=INK)
    elif sym == "children":
        stick(f, P(x - 9, y - 14), 22); stick(f, P(x + 7, y - 14), 28)
    elif sym == "digger":
        stick(f, P(x - 8, y - 14), 26)
        f.seg(P(x - 2, y + 2), P(x + 12, y - 12), w=3)
        f.poly([P(x + 8, y - 16), P(x + 18, y - 16), P(x + 16, y - 9)], fill=INK)

def sign(f, c, kind, sym, r=40):
    if kind == "ban":
        ring(f, c, r); symbol(f, c, sym); slash(f, c, r)
    elif kind == "warn":
        tri = [along(c, 90, r * 1.15), along(c, 210, r * 1.15), along(c, 330, r * 1.15)]
        f.poly(tri, fill=RED, color=RED)
        f.poly([along(c, 90, r * 0.7), along(c, 210, r * 0.7), along(c, 330, r * 0.7)], fill=WHITE, color=RED)
        symbol(f, add(c, (0, -4)), sym)
    elif kind == "warn-diamond":
        f.poly([along(c, a, r * 1.1) for a in (90, 180, 270, 0)], fill=YEL, color=INK)
        symbol(f, c, sym)

def signs(f, answers):
    for meaning, kind, sym in SIGNS:                     # shapes follow the rule the notes teach
        if meaning.startswith("No "): assert kind == "ban", meaning
        else: assert kind.startswith("warn"), meaning
    for i, (meaning, kind, sym) in enumerate(SIGNS):
        c = P((i % 3) * 190, -(i // 3) * 170)
        sign(f, c, kind, sym)
        f.label(add(c, (0, -72)), meaning if answers else f"Sign {i + 1}", bold=True, size=15, color=ANS if answers else INK)
    return f

@fig
def road_signs_quiz():
    return signs(Fig("road_signs_quiz"), answers=False)

@fig
def road_signs_answer():
    return signs(Fig("road_signs_answer"), answers=True)

# ---------------------------------------------------------------- why mountain roads have hairpin bends
@fig
def hairpin_road():
    f = Fig("hairpin_road")
    W, H = 300, 240
    for x0, title, zig in ((0, "Straight up: too steep", False), (420, "Hairpin bends: gentle", True)):
        f.poly([P(x0, 0), P(x0 + W, 0), P(x0 + W / 2, H)], fill=GREEN)
        f.label(P(x0 + W / 2, -30), title, bold=True, size=15)
        if not zig:
            path = [P(x0 + W / 2, 0), P(x0 + W / 2, H - 10)]
        else:
            n, path = 6, []
            for k in range(n + 1):
                y = k * (H - 10) / n
                half = (W / 2) * (1 - y / H) - 18                # stay inside the hill
                path.append(P(x0 + W / 2 + (half if k % 2 else -half), y))
        for p, q in zip(path, path[1:]):
            f.seg(p, q, color="#8d6e63", w=7)
        climb = path[-1][1] - path[0][1]
        length = sum(dist(p, q) for p, q in zip(path, path[1:]))
        if zig: steep_zig = climb / length
        else: steep_straight = climb / length
        f.label(P(x0 + W / 2, -54), ("short road, but very steep" if not zig else f"road {length / climb:.1f} times as long, but gentle"), size=13, color=GIVEN)
    assert steep_straight == 1.0 and steep_zig < 0.5, (steep_straight, steep_zig)
    return f

# ---------------------------------------------------------------- seasons and festivals
FESTIVALS = {
    "Spring": ["Holi", "Ugadi", "Vishu", "Bihu (Rongali)", "Sarhul", "Tulip festival"],
    "Summer": ["Buddha Purnima", "Rath Yatra", "Ganga Dussehra"],
    "Monsoon": ["Teej", "Raksha Bandhan", "Onam"],
    "Winter": ["Diwali", "Christmas", "Lohri", "Pongal", "Makar Sankranti"],
}
SEASON_COL = {"Spring": PINK, "Summer": YELLOW, "Monsoon": BLUE, "Winter": "#e1f5fe"}

@fig
def seasons_wheel():
    f = Fig("seasons_wheel")
    R = 230
    c = P(0, 0)
    for k, (season, fests) in enumerate(FESTIVALS.items()):
        assert len(fests) >= 2, season
        a0 = 90 - k * 90                                  # spring top-right, then clockwise
        pts = [c] + [along(c, a0 - t, R) for t in range(0, 91, 5)]
        f.poly(pts, fill=SEASON_COL[season])
        mid = a0 - 45
        f.label(along(c, mid, R * 0.80), season, bold=True, size=18)
        for j, name in enumerate(fests):
            p = add(along(c, mid, R * 0.50), (0, 22 - j * 19 + (len(fests) - 4) * 0))
            f.text(p, name, size=13)
    disc(f, c, 34, WHITE)
    f.text(P(0, -5), "a year", bold=True, size=14)
    return f

# ---------------------------------------------------------------- sample school signboards (Exercise C)
SCHOOL = [("School library", "book"), ("Toilet", "WC"), ("Assembly", "flag"), ("Drinking water", "tap"),
          ("Playground", "ball"), ("My classroom", "3-B"), ("Stairs", "steps")]

def pict(f, c, what):
    x, y = c
    if what == "book":
        f.poly([P(x - 22, y - 12), P(x, y - 16), P(x, y + 14), P(x - 22, y + 18)], fill=WHITE)
        f.poly([P(x + 22, y - 12), P(x, y - 16), P(x, y + 14), P(x + 22, y + 18)], fill=WHITE)
    elif what == "flag":
        f.seg(P(x - 14, y - 20), P(x - 14, y + 20), w=3)
        for k, col in enumerate(("#ff9933", WHITE, "#138808")):
            box(f, x - 14, y + 18 - 8 * (k + 1), 32, 8, fill=col)
    elif what == "tap":
        box(f, x - 20, y + 4, 28, 9, fill="#90a4ae"); box(f, x + 2, y - 6, 8, 12, fill="#90a4ae")
        for k in range(3): disc(f, P(x + 6, y - 12 - 7 * k), 3, BLUE_S, color=BLUE_S)
    elif what == "ball":
        disc(f, c, 18, "#ff7043"); f.seg(P(x - 18, y), P(x + 18, y), w=1.6); f.seg(P(x, y - 18), P(x, y + 18), w=1.6)
    elif what == "steps":
        f.poly([P(x - 24, y - 18), P(x + 24, y - 18), P(x + 24, y + 18), P(x + 12, y + 18), P(x + 12, y + 6),
                P(x, y + 6), P(x, y - 6), P(x - 12, y - 6), P(x - 12, y - 18)], fill="#bcaaa4")
    else:
        f.text(P(x, y - 8), what, bold=True, size=22, color=WHITE)

@fig
def school_signs():
    f = Fig("school_signs")
    for i, (name, what) in enumerate(SCHOOL):
        x, y = (i % 4) * 170, -(i // 4) * 150
        box(f, x - 70, y - 50, 140, 100, fill=BLUE_S, color=INK)
        box(f, x - 34, y - 8, 68, 54, fill="#e3f2fd" if what not in ("WC", "3-B") else BLUE_S, color=BLUE_S)
        pict(f, P(x, y + 19), what)
        f.text(P(x, y - 36), name, bold=True, size=13, color=WHITE)
    assert len(SCHOOL) == 7
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
