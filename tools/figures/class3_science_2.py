"""Figures for class 3 World Around Us Ch 2, Going to the Mela.
The town sketch is our own (not the book's map): places sit on a small road network (ROADS), and the
answers drawn on the answer copy are worked out from that network by a shortest-path search, so the
route and "whose house is closer" can never disagree with the roads drawn. The ticket picture counts
the grown-ups and children it draws and checks they make five full and four half tickets. The sample
home-to-school route is checked to pass its landmarks in the order the notes list them."""
import heapq, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, BROWN, YELLOW, ROAD = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#d7ccc8", "#fff59d", "#e8d9b0"

# ---------------------------------------------------------------- our own town sketch
PLACES = {  # name: (x, y, fill)
    "Parade ground": (-330, 140, GREEN),
    "Library": (-110, 230, ORANGE),
    "Nita and Radha's house": (140, 230, PINK),
    "Sneha and Rohit's house": (370, 230, PINK),
    "Bank": (-110, 40, BLUE),
    "School": (370, 20, YELLOW),
    "Post office": (-110, -150, ORANGE),
    "Police station": (140, -150, BLUE),
}
ROADS = [("Parade ground", "Library"), ("Library", "Nita and Radha's house"),
         ("Nita and Radha's house", "Sneha and Rohit's house"), ("Parade ground", "Bank"),
         ("Library", "Bank"), ("Bank", "Post office"), ("Post office", "Police station"),
         ("Police station", "School"), ("School", "Sneha and Rohit's house")]

def xy(n): return P(*PLACES[n][:2])

def shortest(a, b):
    """Dijkstra over ROADS with straight-line road lengths: (length, [places on the way])."""
    nb = {}
    for u, v in ROADS:
        nb.setdefault(u, []).append(v); nb.setdefault(v, []).append(u)
    q, seen = [(0.0, [a])], set()
    while q:
        d, path = heapq.heappop(q)
        u = path[-1]
        if u == b: return d, path
        if u in seen: continue
        seen.add(u)
        for v in nb[u]:
            if v not in seen: heapq.heappush(q, (d + dist(xy(u), xy(v)), path + [v]))

ROUTE = ["Police station", "Post office", "Bank", "Parade ground"]   # what the notes say
NEARER = "Nita and Radha's house"

def town(f, answers):
    for u, v in ROADS:
        f.seg(xy(u), xy(v), color=ROAD, w=22)
    if answers:
        d, path = shortest("Police station", "Parade ground")
        assert path == ROUTE, path
        for u, v in zip(path, path[1:]):
            f.seg(xy(u), xy(v), color="#c62828", w=4, dash="10 7")
        dn = shortest(NEARER, "Parade ground")[0]
        ds = shortest("Sneha and Rohit's house", "Parade ground")[0]
        assert dn < ds, (dn, ds)
    for name, (x, y, col) in PLACES.items():
        words = name.split(" ")
        lines = [name] if len(name) <= 14 else [" ".join(words[:3]), " ".join(words[3:])]
        w = max(len(s) for s in lines) * 9 + 22
        h = 26 + 18 * len(lines)
        box(f, x - w / 2, y - h / 2, w, h, fill=col)
        for k, s in enumerate(lines):
            f.text(P(x, y + (len(lines) - 1) * 9 - k * 18 - 5), s, bold=True, size=14)
        if answers and "house" in name:
            f.circle(P(x, y), w / 2 + 12, color=ANS, w=3)
    if answers:
        f.label(P(-330, -230), "red dashes: police station → post office → bank → parade ground", anchor="start", size=14, color="#c62828")
    return f

@fig
def town_sketch():
    return town(Fig("town_sketch"), answers=False)

@fig
def town_sketch_answer():
    return town(Fig("town_sketch_answer"), answers=True)

# ---------------------------------------------------------------- five full and four half tickets
TRAVELLERS = [("Dadiji", "A"), ("Nita's father", "A"), ("Nita's mother", "A"), ("Sneha's father", "A"),
              ("Sneha's mother", "A"), ("Nita", "C"), ("Radha", "C"), ("Sneha", "C"), ("Rohit", "C")]

@fig
def bus_tickets():
    f = Fig("bus_tickets")
    grown = [n for n, k in TRAVELLERS if k == "A"]; kids = [n for n, k in TRAVELLERS if k == "C"]
    assert (len(grown), len(kids)) == (5, 4) and len(TRAVELLERS) == 9
    for row, (who, r, col, tick, y) in enumerate(((grown, 30, ORANGE, "FULL", 0), (kids, 22, BLUE, "HALF", -150))):
        f.label(P(-40, y + 4), "Grown-ups" if row == 0 else "Children", anchor="end", bold=True, size=15)
        for k, n in enumerate(who):
            c = P(40 + k * 130, y)
            disc(f, c, r, col)
            for j, s in enumerate(n.split(" ")):
                f.text(P(c[0], y - r - 20 - 16 * j), s, size=13)
            box(f, c[0] - 26, y + r + 8, 52, 24 if tick == "FULL" else 18, fill="#ffffff", color=GIVEN)
            f.text(P(c[0], y + r + 14 + (3 if tick == "FULL" else 0)), tick, size=11, color=GIVEN, bold=True)
    f.label(P(40, -250), f"{len(grown)} full tickets + {len(kids)} half tickets = {len(TRAVELLERS)} people", anchor="start", bold=True, size=16)
    return f

# ---------------------------------------------------------------- a sample route from home to school
LANDMARKS = [("Home", 0, 0, PINK), ("Temple", 160, 0, ORANGE), ("Park", 160, -130, GREEN),
             ("Milk booth", 320, -130, BLUE), ("School", 320, -260, YELLOW)]
SAID = ["Home", "Temple", "Park", "Milk booth", "School"]          # order the sample answer gives

@fig
def route_to_school():
    f = Fig("route_to_school")
    assert [n for n, *_ in LANDMARKS] == SAID
    pts = [P(x, y) for _, x, y, _ in LANDMARKS]
    for p, q in zip(pts, pts[1:]):
        assert p[0] == q[0] or p[1] == q[1]                         # roads only turn at landmarks
        f.seg(p, q, color=ROAD, w=20)
        f.seg(p, q, color="#c62828", w=3, dash="9 6")
    turns = []                                                       # walking along, which way at each landmark?
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        cross = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        turns.append("left" if cross > 0 else "right")
    assert turns == ["right", "left", "right"], turns
    for n, x, y, col in LANDMARKS:
        w = len(n) * 10 + 24
        box(f, x - w / 2, y - 18, w, 36, fill=col)
        f.text(P(x, y - 5), n, bold=True, size=14)
    f.label(P(-60, -300), "turn right at the temple · left at the park · right at the milk booth", anchor="start", size=13, color=GIVEN)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
