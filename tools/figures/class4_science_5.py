"""Figures for class 4 World Around Us Ch 5, Food for Health.
Every picture is drawn from one table, so a label can't disagree with what is drawn:
the six tastes (TASTES) with one example each; the three food groups (GROUPS), with a check that no
food sits in two groups; the balanced plate (PLATE), whose slices are asserted to be in the right order
(protective biggest, then body-building, then energy) and to add up to the whole plate; the cooking
methods (METHODS); our own food label, whose dates are checked to be in order; and our own
find-the-food grid, where every hidden word is read back out of the grid and no other food word may
hide in it by accident."""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, BROWN, YELLOW, PURPLE, RED = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#d7ccc8", "#fff59d", "#e1bee7", "#ffcdd2"

def disc(f, c, r, fill, color=INK):
    f.poly([along(c, k * 10, r) for k in range(36)], fill=fill, color=color)

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

# ---------------------------------------------------------------- the six tastes (shad rasa)
TASTES = [  # English, Hindi, example, colour
    ("sweet", "meetha", "jaggery", PINK),
    ("sour", "khatta", "tamarind", YELLOW),
    ("salty", "namkeen", "salt", BLUE),
    ("pungent", "teekha", "green chilli", RED),
    ("bitter", "karva", "neem", GREEN),
    ("astringent", "kasaila", "raw mango", ORANGE),
]

@fig
def six_tastes():
    f = Fig("six_tastes")
    centre = P(0, 0)
    disc(f, centre, 70, "#fffde7")
    f.text(P(0, 12), "Shad rasa", bold=True, size=17)
    f.text(P(0, -10), "6 tastes", size=14)
    assert len(TASTES) == 6 and len({t[0] for t in TASTES}) == 6
    for i, (eng, hin, eg, col) in enumerate(TASTES):
        a = 90 - i * 60
        c = along(centre, a, 185)
        f.seg(along(centre, a, 72), along(c, a + 180, 62), color=HELP, w=1.6)
        disc(f, c, 60, col)
        f.text(add(c, (0, 18)), eng, bold=True, size=16)
        f.text(add(c, (0, -2)), "(" + hin + ")", size=13)
        f.text(add(c, (0, -22)), "e.g. " + eg, size=12, color=GIVEN)
    return f

# ---------------------------------------------------------------- three food groups
GROUPS = [  # title, what it does, foods, colour
    ("Energy-giving", "gives us energy to work and play",
     ["rice", "wheat", "potato", "maize", "millets", "sweet potato", "honey", "ghee, butter, oil"], YELLOW),
    ("Body-building", "helps us grow and builds muscles",
     ["dal (pulses)", "soybean, tofu", "chickpeas", "peanuts", "milk, cheese", "beans", "eggs", "fish, meat"], PINK),
    ("Protective", "protects us from diseases",
     ["carrot", "orange", "lemon", "papaya", "spinach", "cabbage", "guava, amla", "tomato"], GREEN),
]

@fig
def food_groups():
    f = Fig("food_groups")
    seen = set()
    for k, (title, does, foods, col) in enumerate(GROUPS):
        x = k * 250
        box(f, x, 0, 230, 360, fill=col)
        f.text(P(x + 115, 330), title, bold=True, size=18)
        f.text(P(x + 115, 306), "foods", bold=True, size=16)
        words = does.split()
        f.text(P(x + 115, 280), " ".join(words[:3]), size=12, color=GIVEN)
        f.text(P(x + 115, 264), " ".join(words[3:]), size=12, color=GIVEN)
        for j, food in enumerate(foods):
            for one in food.replace("(", ",").replace(")", "").split(","):
                one = one.strip()
                assert one not in seen, one         # no food listed in two groups
                seen.add(one)
            f.text(P(x + 115, 225 - j * 27), food, size=15)
    return f

# ---------------------------------------------------------------- the balanced plate
PLATE = [  # group, share of the plate, colour
    ("Protective", 0.5, GREEN),
    ("Body-building", 0.3, PINK),
    ("Energy-giving", 0.2, YELLOW),
]
PLATE_SIZE_WORD = {"Protective": "about half", "Body-building": "next most", "Energy-giving": "some"}
PLATE_EXAMPLES = {"Protective": "vegetables, fruit, salad", "Body-building": "dal, curd, paneer, egg",
                  "Energy-giving": "rice, roti, millets"}

@fig
def balanced_plate():
    f = Fig("balanced_plate")
    shares = [s for _, s, _ in PLATE]
    assert abs(sum(shares) - 1) < 1e-9
    assert shares == sorted(shares, reverse=True)           # protective most, then body-building, then energy
    assert PLATE[0][0] == "Protective" and PLATE[1][0] == "Body-building"
    c, R = P(0, 0), 170
    f.circle(c, R + 22, color=INK, w=2.2)                   # the rim of the plate
    a = 90.0
    for name, share, col in PLATE:
        sweep = share * 360
        pts = [c] + [along(c, a - sweep * k / 40, R) for k in range(41)]
        f.poly(pts, fill=col)
        mid = a - sweep / 2
        lp = along(c, mid, R * 0.55)
        f.text(add(lp, (0, 10)), name, bold=True, size=15)
        f.text(add(lp, (0, -10)), PLATE_SIZE_WORD[name], size=13)
        a -= sweep
    # examples beside the plate
    for k, (name, _, col) in enumerate(PLATE):
        y = 120 - k * 90
        box(f, 230, y - 30, 26, 26, fill=col)
        f.label(P(266, y - 12), name + ":", anchor="start", bold=True, size=14)
        f.label(P(266, y - 34), PLATE_EXAMPLES[name], anchor="start", size=13)
    return f

# ---------------------------------------------------------------- methods of cooking
METHODS = [  # method, how the heat reaches the food, foods
    ("Boiling", "in bubbling hot water or milk", "rice, kheer, eggs"),
    ("Steaming", "in hot steam above water", "idli, idiyappam, dhokla"),
    ("Frying", "in very hot oil", "samosa, papad, gulab jamun"),
    ("Roasting", "on a hot pan or over fire", "corn, papad, peanuts"),
    ("Grilling", "on bars over hot coals", "paneer tikka, vegetables"),
    ("Baking", "in hot air inside an oven", "bread, cake, baati"),
]

@fig
def cooking_methods():
    f = Fig("cooking_methods")
    assert len(METHODS) == 6
    for k, (m, how, foods) in enumerate(METHODS):
        col, row = k % 3, k // 3
        x, y = col * 270, -row * 150
        box(f, x, y, 250, 130, fill=[BLUE, "#e0f7fa", ORANGE, BROWN, RED, YELLOW][k])
        f.text(P(x + 125, y + 100), m, bold=True, size=18)
        f.text(P(x + 125, y + 72), how, size=13, color=GIVEN)
        f.text(P(x + 125, y + 36), foods, size=14)
    return f

# ---------------------------------------------------------------- our own food label
LABEL = {"name": "Peanut Chikki", "made of": "peanuts, jaggery", "weight": "200 gram",
         "packed": datetime.date(2026, 1, 15), "best": datetime.date(2026, 4, 14)}

@fig
def food_label():
    f = Fig("food_label")
    assert LABEL["packed"] < LABEL["best"]
    box(f, 0, 0, 340, 250, fill=ORANGE)
    f.text(P(170, 215), LABEL["name"], bold=True, size=22)
    f.text(P(170, 186), "Crunchy and fresh", size=14, color=GIVEN)
    rows = [("Ingredients:", LABEL["made of"]), ("Net weight:", LABEL["weight"]),
            ("Packed on:", LABEL["packed"].strftime("%d.%m.%Y")), ("Best before:", LABEL["best"].strftime("%d.%m.%Y"))]
    for k, (a, b) in enumerate(rows):
        y = 140 - k * 34
        f.text(P(24, y), a, anchor="start", bold=True, size=15)
        f.text(P(150, y), b, anchor="start", size=15)
    return f

# ---------------------------------------------------------------- our own find-the-food grid
GRID = ["MANGOBQZ",
        "IXRICEPD",
        "LVWATERA",
        "KQAMLAYL",
        "HCURDTFS",
        "ZOPEXSNU",
        "BTROTIYQ",
        "QGUVNEWX"]
WORDS = {  # word: (row, col, direction), counted from 0
    "MANGO": (0, 0, "across"), "RICE": (1, 2, "across"), "WATER": (2, 2, "across"), "AMLA": (3, 2, "across"),
    "CURD": (4, 1, "across"), "ROTI": (6, 2, "across"), "MILK": (0, 0, "down"), "DAL": (1, 7, "down"),
}
EXAMPLE = "MANGO"
OTHER_FOODS = ["EGG", "PEA", "OAT", "NUT", "FIG", "TEA", "YAM", "BEAN", "SAGO", "LIME", "OIL", "SALT", "JAM",
               "TOFU", "GHEE", "HONEY", "MEAT", "FISH", "NAAN", "IDLI", "DOSA", "RAGI", "CHANA", "GUR", "LEMON",
               "PEAR", "PLUM", "DATE", "KIWI", "BER", "AAM", "CORN", "RAI", "ATTA", "MAIDA", "KHEER", "PURI",
               "UPMA", "POHA", "SOUP", "CAKE", "JUICE", "BUN", "PIE", "CHAI", "LASSI", "SUGAR", "RAJMA"]

def read(word):
    r, c, d = WORDS[word]
    dr, dc = (0, 1) if d == "across" else (1, 0)
    return "".join(GRID[r + dr * i][c + dc * i] for i in range(len(word)))

def lines_of_grid():
    cols = ["".join(GRID[r][c] for r in range(8)) for c in range(8)]
    return GRID + [r[::-1] for r in GRID] + cols + [c[::-1] for c in cols]

def grid(f, answers):
    assert len(GRID) == 8 and all(len(r) == 8 for r in GRID)
    for w in WORDS: assert read(w) == w, w
    for w in OTHER_FOODS:
        assert not any(w in line for line in lines_of_grid()), w
    S = 44
    def cell(r, c): return P(c * S, -r * S)
    show = WORDS if answers else {EXAMPLE: WORDS[EXAMPLE]}
    for w, (r, c, d) in show.items():
        n = len(w) - 1
        r2, c2 = (r, c + n) if d == "across" else (r + n, c)
        x0, y0 = cell(r, c); x1, y1 = cell(r2, c2)
        inset = 3 if d == "across" else 7
        box(f, x0 + inset, y1 + inset, x1 - x0 + S - 2 * inset, y0 - y1 + S - 2 * inset,
            fill="#fff59d" if w == EXAMPLE else ("#c8e6c9" if d == "across" else "#bbdefb"), color=ANS)
    for r in range(9):
        f.seg(P(0, -r * S + S), P(8 * S, -r * S + S), color=HELP, w=1.2)
    for c in range(9):
        f.seg(P(c * S, S), P(c * S, -7 * S), color=HELP, w=1.2)
    for r, row in enumerate(GRID):
        for c, ch in enumerate(row):
            x, y = cell(r, c)
            f.text(P(x + S / 2, y + S / 2 - 6), ch, bold=True, size=18)
    return f

@fig
def food_grid():
    return grid(Fig("food_grid"), answers=False)

@fig
def food_grid_answer():
    return grid(Fig("food_grid_answer"), answers=True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
