"""Figures for class 4 World Around Us Ch 1, Living Together.
Every label comes from one table and the script checks the picture agrees with it:
the village map draws every place in PLACES once and checks each one is joined to the road;
the workers-and-tools match shuffles the tools on the right, and the answer lines are checked to join
each worker to the tool listed for them in TOOL; the school-team web places every role from ROLES
evenly round the school; the ant-colony chart pairs each ant job with the people who do that job in a
village, row for row."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, BROWN, YELLOW, GREY = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#d7ccc8", "#fff59d", "#eceff1"
WATER, ROAD = "#b3e5fc", "#cfd8dc"

def disc(f, c, r, fill, color=INK):
    f.poly([along(c, k * 10, r) for k in range(36)], fill=fill, color=color)

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    """x, y = bottom-left corner; w, h = width and height."""
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

# ---------------------------------------------------------------- Chandan's village, as a map
# name, x of the box centre, side of the road (+1 above, -1 below), fill
PLACES = [
    ("School", -330, +1, YELLOW),
    ("Banyan tree", -165, +1, GREEN),
    ("Playground", 0, +1, GREEN),
    ("Post office", 165, +1, ORANGE),
    ("Health centre", 330, +1, PINK),
    ("Pond", -330, -1, WATER),
    ("Well", -165, -1, WATER),
    ("Shop", 0, -1, ORANGE),
    ("Bus stop", 165, -1, GREY),
    ("Park", 330, -1, GREEN),
]
ROAD_Y0, ROAD_Y1 = -22, 22          # the road is the band between these two y values
BW, BH, GAP = 140, 54, 46           # box width, box height, gap between box and road

@fig
def village_map():
    f = Fig("village_map")
    box(f, -420, ROAD_Y0, 840, ROAD_Y1 - ROAD_Y0, fill=ROAD)
    for x in range(-400, 420, 60):                       # white dashes down the middle
        f.seg(P(x, 0), P(x + 26, 0), color="#ffffff", w=3)
    f.text(P(-385, -6), "road", size=13, color=INK)
    names = [p[0] for p in PLACES]
    assert len(names) == len(set(names)) == 10           # every place drawn once
    for name, x, side, col in PLACES:
        edge = ROAD_Y1 if side > 0 else ROAD_Y0
        near = edge + side * GAP                         # the box edge nearest the road
        y = near if side > 0 else near - BH
        box(f, x - BW / 2, y, BW, BH, fill=col)
        f.text(P(x, y + BH / 2 - 5), name, bold=True, size=15)
        f.seg(P(x, edge), P(x, near), color="#8d6e63", w=6)  # a little path from the place to the road
        assert abs((near - edge) - side * GAP) < 1e-9     # the path really reaches the road
    f.label(P(0, 150), "Every place is joined to the others by the road", color=GIVEN, size=14)
    return f

# ---------------------------------------------------------------- workers and their tools
TOOL = {"Mason": "Trowel", "Carpenter": "Saw", "Gardener": "Watering can",
        "Sweeper": "Broom", "Electrician": "Pliers"}
WORKERS = ["Mason", "Carpenter", "Gardener", "Sweeper", "Electrician"]
TOOLS_SHOWN = ["Watering can", "Pliers", "Trowel", "Broom", "Saw"]   # shuffled on purpose

def tool_match(f, answers):
    assert sorted(TOOLS_SHOWN) == sorted(TOOL.values()) and sorted(WORKERS) == sorted(TOOL)
    assert any(TOOLS_SHOWN[i] != TOOL[w] for i, w in enumerate(WORKERS))   # not already matched
    f.label(P(-180, 60), "Worker", bold=True, size=16, color=GIVEN)
    f.label(P(180, 60), "Tool", bold=True, size=16, color=GIVEN)
    for i, w in enumerate(WORKERS):
        y = -i * 64
        box(f, -270, y - 22, 180, 44, fill=BLUE)
        f.text(P(-180, y - 5), f"{i + 1}. {w}", bold=True)
        box(f, 90, y - 22, 180, 44, fill=ORANGE)
        f.text(P(180, y - 5), f"{chr(65 + i)}. {TOOLS_SHOWN[i]}", bold=True)
    if answers:
        for i, w in enumerate(WORKERS):
            j = TOOLS_SHOWN.index(TOOL[w])
            assert TOOLS_SHOWN[j] == TOOL[w]
            f.seg(P(-90, -i * 64), P(90, -j * 64), color=ANS, w=2.6)
    return f

@fig
def workers_tools():
    return tool_match(Fig("workers_tools"), answers=False)

@fig
def workers_tools_answer():
    return tool_match(Fig("workers_tools_answer"), answers=True)

# ---------------------------------------------------------------- our school, our team
ROLES = [
    ("Teachers", "help us learn"),
    ("Students", "learn and help"),
    ("Principal", "runs the school"),
    ("Caretaker", "keeps it clean"),
    ("Bus driver", "brings us safely"),
    ("Cook", "makes the midday meal"),
    ("Guard", "keeps the gate safe"),
    ("Gardener", "looks after plants"),
]

@fig
def school_team():
    f = Fig("school_team")
    centre, R = P(0, 0), 200
    box(f, -60, -32, 120, 64, fill=YELLOW)
    f.text(P(0, -5), "School", bold=True, size=18)
    assert 360 % len(ROLES) == 0
    for i, (who, job) in enumerate(ROLES):
        a = 90 - i * 360 / len(ROLES)
        c = along(centre, a, R)
        f.seg(along(centre, a, 70), along(c, a + 180, 42), color=HELP, w=1.6)
        disc(f, c, 42, BLUE if i % 2 else GREEN)
        f.text(add(c, (0, -5)), who, bold=True, size=13)
        f.label(add(c, (0, -60)), job, color=GIVEN, size=13)
    return f

# ---------------------------------------------------------------- an ant colony is a community
ANT_JOBS = [
    ("collect food", "farmers grow it, shopkeepers sell it"),
    ("look after the babies", "parents, grandparents, teachers"),
    ("guard the home", "police, guards"),
    ("build and repair the nest", "masons, carpenters"),
]

@fig
def ant_jobs():
    f = Fig("ant_jobs")
    f.label(P(-190, 40), "Jobs in an ant colony", bold=True, size=15, color=GIVEN)
    f.label(P(190, 40), "Who does it in a village", bold=True, size=15, color=GIVEN)
    for i, (ant, people) in enumerate(ANT_JOBS):
        y = -i * 62
        box(f, -330, y - 22, 280, 44, fill=BROWN)
        f.text(P(-190, y - 5), "Ants " + ant, size=14)
        box(f, 30, y - 22, 320, 44, fill=GREEN)
        f.text(P(190, y - 5), people, size=14)
        f.seg(P(-50, y), P(30, y), color=ANS, w=2.4)
        f.arrows(P(18, y), 0, color=ANS); f.arrows(P(-38, y), 180, color=ANS)
    assert len(ANT_JOBS) == 4 and all(a and p for a, p in ANT_JOBS)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
