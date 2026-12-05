"""Figures for class 3 World Around Us Ch 8, Food We Eat.
Every picture is drawn from one table, and the table is checked: each food in the plant-parts chart is
filed under the part it really is (PART_OF), the food-sources chart puts each food in exactly one box,
the season chart keeps summer and winter foods apart, and the thali draws one bowl per food group and
counts them."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, LEAF, BROWN, ORANGE, RED, YELLOW, BLUE, GREY, PINK = (
    "#c8e6c9", "#66bb6a", "#d7ccc8", "#ffe0b2", "#ef9a9a", "#fff59d", "#bbdefb", "#eceff1", "#f8bbd0")

# ---------------------------------------------------------------- which part of the plant do we eat?
# The one table every plant-part question in the notes is answered from.
PART_OF = {
    "spinach (palak)": "leaves", "fenugreek (methi)": "leaves", "cabbage": "leaves",
    "mustard leaves": "leaves", "coriander (dhaniya)": "leaves",
    "guava": "fruits", "sapota (chikoo)": "fruits", "apple": "fruits", "mango": "fruits",
    "carrot": "roots", "radish (mooli)": "roots", "beetroot": "roots",
    "potato": "stems", "bamboo shoots": "stems", "ginger": "stems", "onion": "stems",
    "grains (rice, wheat)": "seeds", "pulses (dal)": "seeds", "dry fruits (nuts)": "seeds",
}
PARTS = ["leaves", "fruits", "seeds", "stems", "roots"]      # top of the plant to the bottom

@fig
def plant_parts():
    f = Fig("plant_parts")
    ground = 0
    # soil
    box(f, -150, -170, 300, 170, fill=BROWN, color=BROWN)
    f.seg(P(-150, ground), P(150, ground), color=INK, w=2)
    # roots (below the soil): a main root and side roots
    f.seg(P(0, ground), P(0, -150), color="#8d6e63", w=5)
    for y, s in ((-40, 1), (-60, -1), (-85, 1), (-105, -1), (-125, 1)):
        f.seg(P(0, y), P(s * 55, y - 30), color="#8d6e63", w=3)
    # underground stem part (a potato-like swelling on the stem, just below the soil)
    disc(f, P(-60, -28), 18, "#ffe082")
    f.seg(P(0, -10), P(-44, -24), color="#8d6e63", w=3)
    # stem
    f.seg(P(0, ground), P(0, 260), color="#558b2f", w=7)
    # leaves
    for y, s in ((70, 1), (120, -1), (170, 1), (215, -1)):
        tip = P(s * 95, y + 30)
        f.poly([P(0, y), P(s * 40, y + 32), tip, P(s * 55, y - 2)], fill=LEAF)
    # fruits hanging from the top
    for x in (-34, 34):
        f.seg(P(0, 250), P(x, 232), color="#558b2f", w=3)
        disc(f, P(x, 216), 17, "#ffb74d")
    # seeds shown in a cut fruit beside the plant
    disc(f, P(-150, 300), 26, "#ffcc80")
    for dx, dy in ((-8, 6), (8, 6), (0, -8)):
        disc(f, P(-150 + dx, 300 + dy), 4, "#5d4037")
    # labels on the right: part -> foods
    where = {"leaves": P(60, 160), "fruits": P(48, 216), "seeds": P(-124, 300), "stems": P(4, 30), "roots": P(30, -110)}
    rows = {"fruits": 300, "leaves": 190, "seeds": 400, "stems": 70, "roots": -60}
    for part in PARTS:
        foods = [k for k, v in PART_OF.items() if v == part]
        assert foods, part
        y = rows[part]
        f.seg(where[part], P(230, y), color=HELP, w=1.4, dash="4 4")
        f.label(P(240, y + 10), part.capitalize(), anchor="start", bold=True, size=17, color=GIVEN)
        line = ", ".join(foods)
        if len(line) > 44:                     # two lines so the chart stays narrow
            cut = line.rfind(", ", 0, 44)
            f.label(P(240, y - 10), line[:cut + 1], anchor="start", size=13)
            f.label(P(240, y - 28), line[cut + 2:], anchor="start", size=13)
        else:
            f.label(P(240, y - 10), line, anchor="start", size=13)
    f.label(P(-140, 345), "seeds inside a fruit", size=12, color=HELP)
    f.label(P(-100, -185), "under the soil", size=12, color=INK)
    assert set(PART_OF.values()) == set(PARTS)
    assert all(PART_OF[k] == "stems" for k in ("potato", "ginger", "onion"))      # underground, but stems
    assert all(PART_OF[k] == "roots" for k in ("carrot", "radish (mooli)", "beetroot"))
    return f

# ---------------------------------------------------------------- where does food come from?
SOURCES = [
    ("From plants", GREEN, ["rice", "wheat", "dal", "vegetables", "fruits", "sugar", "nuts", "spices"]),
    ("From animals", ORANGE, ["milk", "curd", "ghee", "paneer", "cheese", "honey", "eggs", "meat"]),
    ("From neither", BLUE, ["salt", "water"]),
]

@fig
def food_sources():
    f = Fig("food_sources")
    box(f, -90, 150, 180, 50, fill=YELLOW)
    f.text(P(0, 168), "Our food", bold=True, size=18)
    for i, (title, col, foods) in enumerate(SOURCES):
        x = -260 + i * 260
        f.seg(P(0, 150), P(x, 110), color=HELP, w=1.6)
        top = 110
        h = 44 + 24 * len(foods)
        box(f, x - 100, top - h, 200, h, fill=col)
        f.text(P(x, top - 28), title, bold=True, size=16)
        for k, food in enumerate(foods):
            f.text(P(x, top - 56 - k * 24), food, size=14)
    every = [food for _, _, foods in SOURCES for food in foods]
    assert len(every) == len(set(every)), "a food is in two boxes"
    assert SOURCES[2][2] == ["salt", "water"]
    return f

# ---------------------------------------------------------------- summer and winter foods
SUMMER = ["mangoes", "melons", "kulfi, ice-cream", "tender coconut water", "aam panna", "nimbu pani", "buttermilk (chhaachh)", "sugarcane juice"]
WINTER = ["apples", "oranges", "carrots, peas", "mustard leaves (saag)", "hot soups and stews", "til and gur laddoos", "hot milk, tea"]

@fig
def seasons():
    f = Fig("seasons")
    assert not set(SUMMER) & set(WINTER)
    for x, title, col, foods in ((-170, "Summer — hot", ORANGE, SUMMER), (170, "Winter — cold", BLUE, WINTER)):
        h = 70 + 26 * max(len(SUMMER), len(WINTER))
        box(f, x - 160, -h + 60, 320, h, fill=col)
        f.text(P(x, 30), title, bold=True, size=18)
        for k, food in enumerate(foods):
            f.text(P(x, -4 - k * 26), food, size=14)
    # a sun and a snowflake
    sun = P(-170, 100)
    disc(f, sun, 22, "#ffd54f")
    for k in range(8):
        f.seg(along(sun, k * 45, 28), along(sun, k * 45, 40), color="#f9a825", w=3)
    flake = P(170, 100)
    for k in range(3):
        f.line(flake, k * 60, -30, 30, color="#1e88e5", w=3)
    return f

# ---------------------------------------------------------------- a balanced thali
THALI = [
    ("roti / rice", "grains", "energy to run and play", "#ffe082"),
    ("dal", "pulses", "helps the body grow", "#ffcc80"),
    ("sabzi", "vegetables", "keeps us well", "#a5d6a7"),
    ("salad / fruit", "fruits and salad", "keeps us well", "#ef9a9a"),
    ("curd", "milk food", "strong bones and teeth", "#e3f2fd"),
]

@fig
def thali():
    f = Fig("thali")
    c = P(0, 0)
    disc(f, c, 150, "#cfd8dc")                       # the steel plate
    disc(f, c, 138, "#eceff1")
    n = len(THALI)
    for i, (dish, group, job, col) in enumerate(THALI):
        a = 90 - i * 360 / n
        b = along(c, a, 82)
        disc(f, b, 40, col)
        f.text(add(b, (0, -4)), dish, bold=True, size=13)
        lab = along(c, a, 210)
        anchor = "middle" if abs(unit(a)[0]) < 0.3 else ("start" if unit(a)[0] > 0 else "end")
        f.seg(along(c, a, 124), along(c, a, 180), color=HELP, w=1.2, dash="4 4")
        f.label(add(lab, (0, 8)), group, anchor=anchor, bold=True, size=14, color=GIVEN)
        f.label(add(lab, (0, -12)), job, anchor=anchor, size=13)
    assert n == 5 and len({g for _, g, _, _ in THALI}) == 5
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
