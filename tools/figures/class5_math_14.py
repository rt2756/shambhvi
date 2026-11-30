"""Figures for class 5 maths Ch 14, Maps and Locations. All maps are our own: places sit at grid
coordinates, and every direction or distance stated in the notes is computed from those coordinates
(east = larger x, north = larger y). Routes are drawn segment by segment and their lengths checked;
the zoo grid places each animal at its (column, row)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "14")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def compass(f, c, r=22):
    for a, t in ((90, "N"), (0, "E"), (270, "S"), (180, "W")):
        f.seg(c, along(c, a, r), w=1.6)
        f.text(along(c, a, r + 10), t, size=11, bold=True)

def direction(a, b):
    """Compass direction from point a to point b (8 directions)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    ns = "north" if dy > 0 else ("south" if dy < 0 else "")
    ew = "east" if dx > 0 else ("west" if dx < 0 else "")
    if ns and ew and min(abs(dx), abs(dy)) * 3 < max(abs(dx), abs(dy)):
        return ns if abs(dy) > abs(dx) else ew
    return (ns + "-" + ew) if ns and ew else (ns or ew)

def tri_tent(f, c, fill):
    f.poly([add(c, (-14, -10)), add(c, (14, -10)), add(c, (0, 12))], fill=fill)

# ---------------------------------------------------------------- the sun
@fig
def sun():
    f = Fig("sun")
    c = P(0, 0)
    f.poly([along(c, 30 * k, 12) for k in range(12)], fill=ORANGE)
    f.text(P(0, -30), "you", size=12, bold=True)
    sunc = P(0, 90)
    f.poly([along(sunc, 30 * k, 16) for k in range(12)], fill=YELLOW)
    f.label(P(0, 118), "rising Sun: EAST (in front)", size=12, bold=True, color="#e65100")
    f.label(P(-120, 0), "left hand: NORTH", size=12, bold=True)
    f.label(P(120, 0), "right hand: SOUTH", size=12, bold=True)
    f.label(P(0, -60), "behind you: WEST", size=12, bold=True)
    f.seg(P(-18, 0), P(-60, 0), w=2); f.seg(P(18, 0), P(60, 0), w=2); f.seg(P(0, 14), P(0, 70), w=2, color="#e65100")
    return f

# ---------------------------------------------------------------- bird camp
LAKE = (4.5, 1.5)
TENTS = {"A": (0.5, 2.5), "B": (3.2, 2.6), "C": (3.2, 4.4), "D": (4.5, -0.6)}
ROAD_X = 1.6
def camp(ans):
    f = Fig("camp_ans" if ans else "camp_q")
    k = 50
    f.seg(P(ROAD_X * k, -1.4 * k), P(ROAD_X * k, 5.2 * k), color=HELP, w=10)
    f.label(P(ROAD_X * k + 4, 5.4 * k), "road", size=11, color=HELP)
    f.poly([P(LAKE[0] * k + 50 * math.cos(t * math.pi / 12), LAKE[1] * k + 30 * math.sin(t * math.pi / 12)) for t in range(24)], fill="#b3e5fc")
    f.text(P(LAKE[0] * k, LAKE[1] * k), "lake", size=12, bold=True)
    # which tent gets which colour, worked out from the clues
    west = [t for t, p in TENTS.items() if p[0] < ROAD_X]
    closest = min(TENTS, key=lambda t: math.dist(TENTS[t], LAKE))
    north_of = [t for t, p in TENTS.items() if abs(p[0] - TENTS[closest][0]) < 0.3 and p[1] > TENTS[closest][1]]
    south = [t for t, p in TENTS.items() if abs(p[0] - LAKE[0]) < 0.3 and p[1] < LAKE[1]]
    colours = {west[0]: BLUE, closest: GREEN, north_of[0]: PURPLE, south[0]: YELLOW}
    assert len(west) == len(north_of) == len(south) == 1 and len(colours) == 4
    for t, p in TENTS.items():
        tri_tent(f, P(p[0] * k, p[1] * k), colours[t] if ans else "#ffffff")
        f.text(P(p[0] * k, p[1] * k - 22), t, size=11, bold=True)
    if ans:
        tri_tent(f, P(6.8 * k, LAKE[1] * k), ORANGE); f.label(P(6.8 * k, LAKE[1] * k - 22), "new tent (east)", size=10, bold=True)
    compass(f, P(7.2 * k, 4.4 * k))
    return f

@fig
def camp_q(): return camp(False)

@fig
def camp_ans(): return camp(True)

# ---------------------------------------------------------------- room
ROOM = {"window": (0, 2), "bed": (2, 0), "cupboard": (-2, 0), "bedside table": (0, -2)}
@fig
def room():
    f = Fig("room")
    k = 55
    box(f, -2.6 * k, -2.6 * k, 5.2 * k, 5.2 * k, fill="#fffde7")
    for name, p in ROOM.items():
        c = P(p[0] * k, p[1] * k)
        box(f, c[0] - 34, c[1] - 14, 68, 28, fill=[BLUE, PINK, ORANGE, GREEN][list(ROOM).index(name)])
        f.text(c, name, size=11, bold=True)
    f.poly([along(P(0, 0), 30 * t, 10) for t in range(12)], fill=RED); f.text(P(0, -20), "girl", size=11, bold=True)
    assert [direction((0, 0), p) for p in ROOM.values()] == ["north", "east", "west", "south"]
    compass(f, P(3.3 * k, 2.2 * k))
    return f

# ---------------------------------------------------------------- street map
PLACES = {"Lali": (1, 7.2), "Hospital": (3, 7.2), "Tinku": (5.5, 5), "Golu": (8, 5), "Children's Park": (11.6, 7.4),
          "Prem": (11.4, 3), "Rohan": (1, 4), "Jaideep": (6.5, 2), "Ravi": (1, 1), "Raju": (11.4, 1),
          "Basketball court": (2.6, 1.6), "Shopping centre": (7, -1.2)}
S1, S2, PARK_ = (7, 6), (10, 3), (4, -1.2)
ROADS = {"Hospital Road": [(0, 6), (10, 6)], "Park Road": [(10, -0.4), (10, 8)], "Market Road": [(0, 0), (10, 0)], "Central Road": [(4, -0.4), (4, 6)]}
def street(route=None, name="street"):
    f = Fig(name)
    k = 40
    for rname, (a, b) in ROADS.items():
        f.seg(P(a[0] * k, a[1] * k), P(b[0] * k, b[1] * k), color="#cfd8dc", w=14)
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        vert = a[0] == b[0]
        f.label(P(mid[0] * k + (22 if vert else 0), mid[1] * k + (0 if vert else 14)), rname, size=10, color=HELP, anchor="start" if vert else "middle")
    bus = [(4, -1.2), (4, 6), (10, 6), (10, 3)]
    for a, b in zip(bus, bus[1:]):
        f.seg(P(a[0] * k, a[1] * k), P(b[0] * k, b[1] * k), color=GIVEN, w=2, dash="6,4")
    for nm, p in PLACES.items():
        c = P(p[0] * k, p[1] * k)
        box(f, c[0] - 6, c[1] - 6, 12, 12, fill=GREEN if nm in ("Children's Park", "Basketball court") else ORANGE)
        f.label(P(c[0], c[1] + 14), nm, size=10, bold=True)
    for lab, p in (("S1", S1), ("S2", S2)):
        f.poly([P(p[0] * k + 9 * math.cos(t * math.pi / 6), p[1] * k + 9 * math.sin(t * math.pi / 6)) for t in range(12)], fill=RED)
        f.text(P(p[0] * k, p[1] * k), lab, size=9, bold=True)
    box(f, PARK_[0] * k - 22, PARK_[1] * k - 10, 44, 20, fill=GREY); f.text(P(PARK_[0] * k, PARK_[1] * k), "Parking", size=9, bold=True)
    if route:
        for a, b in zip(route, route[1:]):
            f.seg(P(a[0] * k, a[1] * k), P(b[0] * k, b[1] * k), color=ASK, w=3)
    compass(f, P(13 * k, 3 * k))
    return f

@fig
def street_q(): return street(name="street_q")

@fig
def street_ans():
    route = [(1, 1), (1, 0), (10, 0), (10, 7.4), (11.6, 7.4)]
    f = street(route, "street_ans")
    east_of_j = [n for n, p in PLACES.items() if p[0] > PLACES["Jaideep"][0] + 0.5 and n not in ("Shopping centre", "Children's Park")]
    assert sorted(east_of_j) == ["Golu", "Prem", "Raju"]
    assert math.dist(PLACES["Lali"], S1) < math.dist(PLACES["Lali"], S2)
    assert math.dist(PLACES["Golu"], S1) < math.dist(PLACES["Golu"], S2)
    assert direction(PLACES["Prem"], S2) == "west"
    return f

# ---------------------------------------------------------------- metro (made-up city)
LINES = {
    "Yellow": ("#fbc02d", ["Tower", "Garden", "Lakeview", "Market", "Central"]),
    "Magenta": ("#c2185b", ["Lakeview", "Riverside"]),
    "Violet": ("#7b1fa2", ["Riverside", "Fort", "Theatre"]),
    "Blue": ("#1565c0", ["Central", "Square", "Theatre", "Court"]),
}
POS = {"Tower": (0, 0), "Garden": (0, 1), "Lakeview": (0, 2), "Market": (0, 3), "Central": (0, 4), "Riverside": (3, 2),
       "Fort": (3, 3), "Theatre": (3, 4), "Square": (1.5, 4), "Court": (4.5, 4)}
def routes():
    """All simple paths from Tower to Court; returns list of (stations, line changes)."""
    adj = {}
    for nm, (_, st) in LINES.items():
        for a, b in zip(st, st[1:]):
            adj.setdefault(a, []).append((b, nm)); adj.setdefault(b, []).append((a, nm))
    out = []
    def go(path, lines):
        if path[-1] == "Court":
            out.append((path[:], lines[:])); return
        for nb, ln in adj[path[-1]]:
            if nb not in path: go(path + [nb], lines + [ln])
    go(["Tower"], [])
    return out

@fig
def metro():
    f = Fig("metro")
    k = 80
    for nm, (col, st) in LINES.items():
        for a, b in zip(st, st[1:]):
            f.seg(P(POS[a][0] * k, POS[a][1] * k), P(POS[b][0] * k, POS[b][1] * k), color=col, w=6)
    inter = {s for s in POS if sum(s in st for _, st in LINES.values()) > 1}
    for s, p in POS.items():
        c = P(p[0] * k, p[1] * k)
        r = 9 if s in inter else 6
        f.poly([P(c[0] + r * math.cos(t * math.pi / 6), c[1] + r * math.sin(t * math.pi / 6)) for t in range(12)], fill="#ffffff")
        if p[0] == 0: f.label(P(c[0] - 14, c[1]), s, size=11, bold=True, anchor="end")
        else: f.label(P(c[0], c[1] - 18), s, size=11, bold=True)
    for i, (nm, (col, _)) in enumerate(LINES.items()):
        f.seg(P(5.6 * k, (3.5 - 0.4 * i) * k), P(5.9 * k, (3.5 - 0.4 * i) * k), color=col, w=6)
        f.label(P(6.0 * k, (3.5 - 0.4 * i) * k), nm + " line", anchor="start", size=11)
    f.label(P(5.6 * k, 1.6 * k), "big circle = change lines here", anchor="start", size=11, color=HELP)
    rs = routes()
    assert sorted(inter) == ["Central", "Lakeview", "Riverside", "Theatre"]
    stops = sorted(len(p) - 2 for p, _ in rs)
    assert len(rs) == 2 and stops == [5, 6], rs   # Yellow-Blue: 6 stations between, 1 change; via Magenta-Violet: 5 between, 3 changes
    return f

# ---------------------------------------------------------------- ant grid
ANT_START = (0, 0)
FOOD = {"laddoos": (2, 0), "sugar": (0, 3), "bread": (3, 2), "apple": (3, 4)}
PUDDLE = [(1, 1), (2, 1), (1, 2), (2, 2)]           # cells (lower-left corners) the ant must go round
APPLE_ROUTE = [(0, 0), (0, 3), (3, 3), (3, 4)]
def ant(ans):
    f = Fig("ant_ans" if ans else "ant_q")
    k = 50
    for i in range(6):
        f.seg(P(i * k, 0), P(i * k, 5 * k), color=HELP, w=1, dash="3,4"); f.seg(P(0, i * k), P(5 * k, i * k), color=HELP, w=1, dash="3,4")
    for (x, y) in [(1, 1)]:
        box(f, x * k + 4, y * k + 4, 2 * k - 8, 1 * k - 8, fill="#b3e5fc")
    f.text(P(2 * k, 1.5 * k), "puddle", size=10, color=GIVEN)
    f.poly([P(5 * math.cos(t), 5 * math.sin(t)) for t in [i * math.pi / 6 for i in range(12)]], fill=INK)
    f.label(P(-8, -16), "ant", size=11, bold=True)
    for nm, (x, y) in FOOD.items():
        box(f, x * k - 8, y * k - 8, 16, 16, fill=ORANGE)
        f.label(P(x * k + 12, y * k + 12), nm, anchor="start", size=11, bold=True)
    if ans:
        for a, b in zip(APPLE_ROUTE, APPLE_ROUTE[1:]):
            f.seg(P(a[0] * k, a[1] * k), P(b[0] * k, b[1] * k), color=ASK, w=3)
        f.seg(P(0, 0), P(3 * k, 0), color=ANS, w=2, dash="6,3"); f.seg(P(3 * k, 0), P(3 * k, 4 * k), color=ANS, w=2, dash="6,3")
    L = sum(abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in zip(APPLE_ROUTE, APPLE_ROUTE[1:]))
    assert L == 7 == FOOD["apple"][0] + FOOD["apple"][1]
    compass(f, P(6 * k, 4 * k))
    f.label(P(0, -40), "each square is 1 cm by 1 cm; the ant crawls only along the dotted lines", anchor="start", size=11, color=HELP)
    return f

@fig
def ant_q(): return ant(False)

@fig
def ant_ans(): return ant(True)

# ---------------------------------------------------------------- zoo grid
ANIMALS = {(1, 1): "panda", (4, 1): "tortoise", (1, 4): "giraffe", (11, 11): "peacock", (2, 6): "zebra", (6, 4): "camel",
           (3, 10): "monkey", (11, 3): "bear", (10, 9): "kangaroo", (7, 8): "lion", (9, 5): "elephant", (5, 11): "deer", (12, 6): "crocodile"}
DOTS = {(8, 3): RED, (2, 9): GREEN, (7, 3): BLUE, (3, 8): ORANGE, (8, 6): INK, (6, 6): PINK}
def zoo(ans):
    f = Fig("zoo_ans" if ans else "zoo_q")
    k = 36
    for i in range(13):
        f.seg(P(i * k, 0), P(i * k, 12 * k), color="#cfd8dc", w=1); f.seg(P(0, i * k), P(12 * k, i * k), color="#cfd8dc", w=1)
        f.text(P(i * k, -14), str(i), size=10, bold=True); f.text(P(-14, i * k), str(i), size=10, bold=True)
    for (x, y), nm in ANIMALS.items():
        f.poly([P(x * k + 5 * math.cos(t), y * k + 5 * math.sin(t)) for t in [i * math.pi / 6 for i in range(12)]], fill=GREEN)
        f.label(P(x * k, y * k + 12), nm, size=9, bold=True)
    assert not set(DOTS) & set(ANIMALS)
    if ans:
        for (x, y), col in DOTS.items():
            f.poly([P(x * k + 7 * math.cos(t), y * k + 7 * math.sin(t)) for t in [i * math.pi / 6 for i in range(12)]], fill=col, color=col)
            f.label(P(x * k, y * k - 14), f"({x},{y})", size=9, color=col if col != INK else INK)
    compass(f, P(14 * k, 10 * k))
    f.label(P(0, -34), "(column, row): first go east along the bottom, then north", anchor="start", size=11, color=HELP)
    return f

@fig
def zoo_q(): return zoo(False)

@fig
def zoo_ans(): return zoo(True)


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
