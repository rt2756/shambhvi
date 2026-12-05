"""Figures for class 3 World Around Us Ch 9, Staying Healthy and Happy.
Moyna's day circle is drawn slice by slice from one table of hours, and the script asserts the
slices add up to exactly 24 and that every slice is the same size (15 degrees). The "cut a circle into
24" steps draw 4, then 12, then 24 equal parts and check each step doubles or triples the last. The
routine timeline is drawn from a list of clock times and checks the healthy-habit rules it shows
(teeth brushed twice, at least 8 hours of sleep, 6-8 glasses of water). The games grid is our own: every
hidden word is read back out of the finished grid."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK):
    f.poly([along(c, k * 10, r) for k in range(36)], fill=fill, color=color)

def wedge(f, c, r, a_from, a_to, fill):
    """Slice of a pie from angle a_from going clockwise to a_to (a_to < a_from)."""
    n = max(2, int((a_from - a_to) / 3))
    pts = [c] + [along(c, a_from - (a_from - a_to) * k / n, r) for k in range(n + 1)]
    f.poly(pts, fill=fill, color="#ffffff")

# ---------------------------------------------------------------- Moyna's 24-hour day
MOYNA = [("Sleeping", 8, "#64b5f6"), ("Eating", 2, "#f48fb1"), ("School and study", 6, "#fff176"),
         ("Playing outside", 2, "#ffb74d"), ("Helping at home", 2, "#e57373"), ("TV or phone", 1, "#a1887f"),
         ("Toilet and bath", 1, "#81c784"), ("Other things", 2, "#ce93d8")]

@fig
def day_circle():
    f = Fig("day_circle")
    assert sum(h for _, h, _ in MOYNA) == 24
    C, R = P(0, 0), 150
    a = 90.0
    for name, h, col in MOYNA:
        for k in range(h):                                   # one slice per hour
            wedge(f, C, R, a, a - 15, col)
            a -= 15
    assert abs(a - (90 - 360)) < 1e-9                          # went exactly once round
    f.circle(C, R, color=INK, w=2)
    for k, (name, h, col) in enumerate(MOYNA):
        y = 120 - 32 * k
        box(f, 200, y - 10, 24, 20, fill=col)
        f.label(P(234, y), f"{name}: {h} hour{'s' if h > 1 else ''}", anchor="start", size=15)
    f.label(P(234, 120 - 32 * len(MOYNA)), "Total: 24 hours", anchor="start", bold=True, size=15, color=GIVEN)
    return f

# ---------------------------------------------------------------- how to cut a circle into 24 equal slices
@fig
def circle_24_steps():
    f = Fig("circle_24_steps")
    R = 90
    counts = []
    for i, (n, title, note) in enumerate([(4, "Step 1: 4 quarters", "one line across, one line down"),
                                          (12, "Step 2: 12 parts", "cut each quarter into 3"),
                                          (24, "Step 3: 24 parts", "cut each part into 2")]):
        c = P(i * 260, 0)
        disc(f, c, R, "#fffde7")
        for k in range(n):
            f.seg(c, along(c, 90 - k * 360 / n, R), color=INK if k * 360 / n % 90 == 0 else HELP, w=2 if k * 360 / n % 90 == 0 else 1.3)
        counts.append(n)
        f.label(add(c, (0, -R - 26)), title, bold=True, size=15, color=GIVEN)
        f.label(add(c, (0, -R - 46)), note, size=13)
    assert counts[1] == counts[0] * 3 and counts[2] == counts[1] * 2 == 24
    return f

# ---------------------------------------------------------------- a healthy day, as a timeline
# (clock time as hours from midnight, what, kind)
ROUTINE = [
    (6.5, "wake up, brush teeth", "brush"), (7.0, "toilet, wash hands, bath", "wash"),
    (7.5, "breakfast, rinse mouth", "eat"), (8.0, "school", "school"), (13.5, "lunch, rinse mouth", "eat"),
    (14.5, "home, wash hands", "wash"), (16.5, "play outside", "play"), (18.0, "wash hands", "wash"),
    (20.0, "dinner, rinse mouth", "eat"), (20.75, "brush teeth", "brush"), (21.0, "sleep", "sleep"),
]
WATER = [7.5, 10, 11.5, 13.5, 15, 17.5, 20]                   # glasses of water through the day
COL = {"brush": "#64b5f6", "wash": "#81c784", "eat": "#f48fb1", "school": "#fff176",
       "play": "#ffb74d", "sleep": "#9575cd"}

@fig
def routine_timeline():
    f = Fig("routine_timeline")
    times = [t for t, _, _ in ROUTINE]
    assert times == sorted(times)
    assert sum(k == "brush" for _, _, k in ROUTINE) == 2         # brush twice
    wake, sleep = ROUTINE[0][0], ROUTINE[-1][0]
    assert 24 - sleep + wake >= 8                                 # at least 8 hours of sleep
    assert 6 <= len(WATER) <= 8                                   # 6 to 8 glasses
    X = lambda t: (t - 6) * 60
    f.seg(P(X(6), 0), P(X(22), 0), w=3)
    for h in range(6, 23, 2):
        f.seg(P(X(h), -6), P(X(h), 6), w=2)
        hh = h if h <= 12 else h - 12
        f.label(P(X(h), -22), f"{hh} {'am' if h < 12 else 'pm'}", size=13, color=HELP)
    for i, (t, what, kind) in enumerate(ROUTINE):
        up = i % 2 == 0                                           # four rows of labels, taking turns
        y = (50 + 48 * (i % 4 // 2)) * (1 if up else -1)
        f.seg(P(X(t), 0), P(X(t), y - (8 if up else -8)), color=HELP, w=1.2)
        disc(f, P(X(t), 0), 6, COL[kind])
        f.label(P(X(t), y), what, size=13, bold=kind in ("brush", "sleep"))
    for t in WATER:                                               # little glasses under the line
        x = X(t)
        f.poly([P(x - 6, -170), P(x + 6, -170), P(x + 8, -152), P(x - 8, -152)], fill="#b3e5fc")
    f.label(P(X(14), -192), f"{len(WATER)} glasses of water through the day", size=14, color=GIVEN)
    f.label(P(X(21.3), 14), f"{24 - sleep + wake:g} hours of sleep", anchor="start", size=13, color=GIVEN)
    return f

# ---------------------------------------------------------------- our own find-the-games grid
GRID = ["KABADDIXQ",
        "HOCKEYWZM",
        "OTENNISPL",
        "KYCHESSZU",
        "HJRWNMBVD",
        "OXIMAGFJO",
        "VLCARROMQ",
        "CRICKETWY",
        "SPEZINUCW"]
WORDS = {  # word: (row, col, direction)  rows and columns counted from 0
    "KABADDI": (0, 0, "across"), "HOCKEY": (1, 0, "across"), "TENNIS": (2, 1, "across"),
    "CHESS": (3, 2, "across"), "CARROM": (6, 2, "across"), "CRICKET": (7, 0, "across"),
    "KHOKHO": (0, 0, "down"), "LUDO": (2, 8, "down"),
}
EXAMPLE = "KABADDI"
OTHER_GAMES = ["TAG", "RUN", "KITE", "SKATE", "POLO", "GOLF", "SWIM", "SKIP", "TOP", "BALL", "BAT", "YOGA"]

def lines_of_grid():
    n = len(GRID)
    across = GRID + [r[::-1] for r in GRID]
    cols = ["".join(GRID[r][c] for r in range(n)) for c in range(n)]
    return across + cols + [c[::-1] for c in cols]

def read(word):
    r, c, d = WORDS[word]
    dr, dc = (0, 1) if d == "across" else (1, 0)
    return "".join(GRID[r + dr * i][c + dc * i] for i in range(len(word)))

def grid(f, answers):
    n = len(GRID)
    assert all(len(row) == n for row in GRID)
    for w in WORDS: assert read(w) == w, (w, read(w))
    for w in OTHER_GAMES:                                  # no extra game word hides by accident
        assert not any(w in line for line in lines_of_grid()), w
    S = 42
    def cell(r, c): return P(c * S, -r * S)
    show = WORDS if answers else {EXAMPLE: WORDS[EXAMPLE]}
    for w, (r, c, d) in show.items():
        k = len(w) - 1
        r2, c2 = (r, c + k) if d == "across" else (r + k, c)
        x0, y0 = cell(r, c); x1, y1 = cell(r2, c2)
        box(f, x0 + 3, y1 + 3, x1 - x0 + S - 6, y0 - y1 + S - 6, fill="#fff59d" if w == EXAMPLE else "#c8e6c9", color=ANS)
    for r in range(n + 1):
        f.seg(P(0, -r * S + S), P(n * S, -r * S + S), color=HELP, w=1.2)
    for c in range(n + 1):
        f.seg(P(c * S, S), P(c * S, -(n - 1) * S), color=HELP, w=1.2)
    for r, row in enumerate(GRID):
        for c, ch in enumerate(row):
            x, y = cell(r, c)
            f.text(P(x + S / 2, y + S / 2 + 1), ch, bold=True, size=18)
    return f

@fig
def games_grid():
    return grid(Fig("games_grid"), answers=False)

@fig
def games_grid_answer():
    return grid(Fig("games_grid_answer"), answers=True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
