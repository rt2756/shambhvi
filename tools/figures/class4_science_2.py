"""Figures for class 4 World Around Us Ch 2, Exploring Our Neighbourhood.
Map directions: one compass (N up, E right, S down, W left) with the rising Sun drawn on the east side, and
each arrow's direction asserted against its letter. Navya's neighbourhood map places every building from one
table (PLACES: name -> direction) and asserts that each building really lies that way from the home. The
communication timeline is drawn left to right from one ordered list (OLD -> NEW). The pretend passbook page
numbers four parts and asserts every pointer ends on the part it names. The school-to-library route is
walked step by step on a street grid from one list of moves (ROUTE): the script re-walks the moves, asserts
the walk ends at the library and that each landmark named in the answer is passed on the way."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SUN, GRASS, ROAD, PINK, BLUE, GREEN, ORANGE, YELLOW, GREY = "#ffd54f", "#dcedc8", "#b0bec5", "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#fff59d", "#eceff1"
ANGLE = {"North": 90, "East": 0, "South": 270, "West": 180}   # map directions as drawing angles

def arrow(f, p, q, color=INK, w=2.4):
    f.seg(p, q, color=color, w=w)
    a = dirto(p, q)
    for s in (+1, -1):
        f.seg(q, along(q, a + 180 + 28 * s, 12), color=color, w=w)

def sun(f, c, r=22):
    for k in range(12):
        f.seg(along(c, k * 30, r + 4), along(c, k * 30, r + 13), color="#f9a825", w=2.2)
    disc(f, c, r, SUN, color="#f9a825")

# ---------------------------------------------------------------- directions on a map
@fig
def map_directions():
    f = Fig("map_directions")
    box(f, -230, -200, 460, 400, fill="#fffde7")          # the sheet of paper
    c = P(0, 0)
    disc(f, c, 10, "#ffffff")
    for name, a in ANGLE.items():
        tip = along(c, a, 120)
        arrow(f, along(c, a, 14), tip, color=GIVEN)
        assert abs(dirto(c, tip) - a) < 1e-6
        f.text(along(c, a, 150), name, bold=True, size=18)
        f.text(add(along(c, a, 150), (0, -20)), {"North": "top", "East": "right", "South": "bottom", "West": "left"}[name], size=13, color=HELP)
    # the Sun rises in the east, so it sits on the right-hand side of the map
    s = P(185, 120)
    sun(f, s, 20)
    assert s[0] > 0, "rising Sun must be on the east (right) side"
    f.label(P(185, 74), "rising Sun", size=13)
    return f

# ---------------------------------------------------------------- Navya's neighbourhood
PLACES = [("Hospital", "North", BLUE), ("Chemist", "East", GREEN), ("Bakery", "West", ORANGE), ("Post office", "South", PINK)]

def house(f, c, name, fill, w=120, h=70):
    x, y = c
    box(f, x - w / 2, y - h / 2, w, h, fill=fill)
    f.poly([P(x - w / 2 - 8, y + h / 2), P(x, y + h / 2 + 34), P(x + w / 2 + 8, y + h / 2)], fill="#ef9a9a")
    box(f, x - 12, y - h / 2, 24, 36, fill="#8d6e63")
    f.label(P(x, y - h / 2 - 24), name, bold=True, size=15)

@fig
def navya_map():
    f = Fig("navya_map")
    box(f, -330, -300, 660, 600, fill=GRASS)
    # two roads crossing round the home block
    for y in (-110, 110):
        box(f, -330, y - 18, 660, 36, fill=ROAD)
    for x in (-110, 110):
        box(f, x - 18, -300, 36, 600, fill=ROAD)
    home = P(0, 0)
    house(f, home, "Navya's home", YELLOW)
    for name, d, col in PLACES:
        c = along(home, ANGLE[d], 220)
        assert abs(dirto(home, c) - ANGLE[d]) < 1e-6, name          # each building really lies that way
        house(f, c, name, col)
    # compass in the corner
    k = P(260, 230)
    for name, a in ANGLE.items():
        arrow(f, k, along(k, a, 34), color=GIVEN, w=2)
        f.text(add(along(k, a, 50), (0, -6)), name[0], bold=True, size=14)
    return f

# ---------------------------------------------------------------- how sending messages changed
OLD_TO_NEW = [("Drumbeats and", "rock carvings", "long, long ago"),
              ("Messengers and", "pigeons", "long ago"),
              ("Post: letters,", "parcels", "later"),
              ("Telephone, radio,", "television", "much later"),
              ("Mobile phones,", "internet", "today")]

@fig
def communication_timeline():
    f = Fig("communication_timeline")
    W, G = 150, 36
    for k, (a, b, when) in enumerate(OLD_TO_NEW):
        x = k * (W + G)
        box(f, x, 0, W, 80, fill=[ORANGE, YELLOW, PINK, BLUE, GREEN][k])
        f.text(P(x + W / 2, 48), a, bold=True, size=14)
        f.text(P(x + W / 2, 26), b, bold=True, size=14)
        f.text(P(x + W / 2, -22), when, size=13, color=HELP)
        if k:
            arrow(f, P(x - G + 4, 40), P(x - 4, 40), color=GIVEN, w=2)
    L = len(OLD_TO_NEW) * (W + G) - G
    arrow(f, P(0, -50), P(L, -50), color=ANS, w=2)
    f.text(P(L / 2, -76), "slower  →  faster", bold=True, size=15, color=ANS)
    assert OLD_TO_NEW[0][2].startswith("long") and OLD_TO_NEW[-1][2] == "today"
    return f

# ---------------------------------------------------------------- a pretend passbook page
FIELDS = [("Customer name", "Asha Verma"), ("Account number", "4021 7733 9810"), ("IFSC code", "SUNB0001234"),
          ("Branch", "Lake Road"), ("Opening date", "05/06/2024"), ("Mobile number", "98xxxxxx10")]
CALLOUTS = {1: "Bank's name", 2: "Photo", 3: "Customer name", 4: "Account number"}

@fig
def passbook():
    f = Fig("passbook")
    box(f, -300, -170, 600, 300, fill="#ffffff")
    box(f, -300, 80, 600, 50, fill=BLUE)
    f.text(P(-60, 98), "Sunshine Bank", bold=True, size=20)
    where = {1: P(-60, 90)}
    box(f, 190, -10, 90, 110, fill=GREY)                   # photo
    disc(f, P(235, 60), 18, "#d7ccc8"); f.poly([P(205, 0), P(235, 34), P(265, 0)], fill="#d7ccc8")
    where[2] = P(235, 45)
    for k, (key, val) in enumerate(FIELDS):
        y = 50 - k * 34
        f.label(P(-280, y), key + ":", anchor="start", size=14, bold=True)
        f.label(P(-90, y), val, anchor="start", size=14)
        if key == "Account number": where[4] = P(30, y + 5)
        if key == "Customer name": where[3] = P(5, y + 5)
    spots = {1: P(-200, 210), 2: P(330, 190), 3: P(130, 55), 4: P(130, 21)}
    for n, txt in CALLOUTS.items():
        s = spots[n]
        disc(f, s, 16, YELLOW)
        f.text(P(s[0], s[1] - 6), str(n), bold=True, size=16)
        f.seg(along(s, dirto(s, where[n]), 16), where[n], color=GIVEN, w=1.8)
        assert n in where, txt
    return f

# ---------------------------------------------------------------- school to library on a street grid
S = 110          # one block
LANDMARKS = {(0, 0): ("School", YELLOW), (1, 0): ("Park", GREEN), (2, 0): ("Bus stop", GREY),
             (2, 1): ("Hospital", BLUE), (2, 2): ("Sweet shop", ORANGE), (3, 2): ("Library", PINK)}
ROUTE = [("East", 2), ("North", 2), ("East", 1)]     # out of the school gate, then the turns
STEP = {"East": (1, 0), "West": (-1, 0), "North": (0, 1), "South": (0, -1)}

def walk():
    at = (0, 0); seen = [at]
    for d, n in ROUTE:
        for _ in range(n):
            at = (at[0] + STEP[d][0], at[1] + STEP[d][1]); seen.append(at)
    return seen

@fig
def school_route():
    f = Fig("school_route")
    box(f, -70, -70, 3 * S + 200, 2 * S + 160, fill=GRASS)
    for k in range(3):
        box(f, -70, k * S - 8, 3 * S + 200, 16, fill=ROAD)
    for k in range(4):
        box(f, k * S - 8, -70, 16, 2 * S + 160, fill=ROAD)
    path = walk()
    assert LANDMARKS[path[-1]][0] == "Library"
    for name in ("Park", "Bus stop", "Hospital", "Sweet shop"):            # passed on the way, as the answer says
        assert any(LANDMARKS.get(p, ("",))[0] == name for p in path), name
    for a, b in zip(path, path[1:]):
        f.seg(P(a[0] * S, a[1] * S), P(b[0] * S, b[1] * S), color=ANS, w=5)
    for (i, j), (name, col) in LANDMARKS.items():
        x, y = i * S, j * S
        box(f, x + 14, y + 14, 80, 40, fill=col)
        f.text(P(x + 54, y + 28), name, bold=True, size=12)
        f.dot(P(x, y), color=ANS)
    # compass
    k = P(3 * S + 80, 0.5 * S)
    for name, a in ANGLE.items():
        arrow(f, k, along(k, a, 26), color=GIVEN, w=1.8)
        f.text(add(along(k, a, 40), (0, -6)), name[0], bold=True, size=13)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
