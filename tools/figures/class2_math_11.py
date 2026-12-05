"""Figures for class 2 maths Ch 11, Data Handling (counting from a picture into a table, picture charts
with one face for each child, reading most / least / more than / less than). Every picture is drawn from
its data table, and the script counts what it drew and asserts it matches the table: children in
coloured clothes, fruits at the picnic, faces in each vehicle, players in each game patch, and faces in
each column of a picture chart."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SKIN = "#d7a27a"

def child(f, x, y, shirt, s=1.0):
    """A small child: round head, a shirt (a coloured triangle) and two legs. Returns 1 (one child drawn)."""
    f.circle(P(x, y + 46 * s), 8 * s, color="#5d4037", w=2)
    f.poly([P(x, y + 37 * s), P(x - 13 * s, y + 12 * s), P(x + 13 * s, y + 12 * s)], fill=shirt)
    f.seg(P(x - 5 * s, y + 12 * s), P(x - 6 * s, y), color="#5d4037", w=2)
    f.seg(P(x + 5 * s, y + 12 * s), P(x + 6 * s, y), color="#5d4037", w=2)
    return 1

# ---------------------------------------------------------------- favourite colours
COLOURS = [("red", 5, "#e53935"), ("green", 3, "#43a047"), ("blue", 6, "#1e88e5"), ("yellow", 4, "#fdd835")]
ORDER = "BRYGBRBYRGBYBRYGBR"     # the children stand in a mixed-up line (first letters of the colours)

@fig
def colour_children():
    f = Fig("colour_children")
    col = {c[0][0].upper(): c[2] for c in COLOURS}
    seen = {k: 0 for k in col}
    for i, k in enumerate(ORDER):
        x, y = (i % 9) * 44, -(i // 9) * 66
        seen[k] += child(f, x, y, col[k])
    for nm, n, _ in COLOURS:
        assert seen[nm[0].upper()] == n, (nm, seen)
    return f

# ---------------------------------------------------------------- picture charts (one face = one child)
def face(f, x, y, r=9):
    f.circle(P(x, y), r, color="#f9a825", w=2)
    f.dot(P(x - 3, y + 2), color=INK); f.dot(P(x + 3, y + 2), color=INK)
    f.carc(P(x, y), r * 0.55, 200, 340, color=INK, w=1.4)

def chart(name, data, show=True, title="Number of children", col_w=86):
    """data: list of (label, count). Faces stacked in columns, like a picture chart."""
    f = Fig(name)
    top = max(n for _, n in data)
    for i, (lab, n) in enumerate(data):
        x = i * col_w
        box(f, x, 0, col_w - 8, (top + 0.6) * 24, fill="#fafafa", color="#cfd8dc")
        drawn = 0
        if show:
            for k in range(n):
                face(f, x + (col_w - 8) / 2, 14 + k * 24); drawn += 1
            assert drawn == n
        f.label(P(x + (col_w - 8) / 2, -16), lab, bold=True, size=12)
    f.label(P(len(data) * col_w / 2, (top + 0.6) * 24 + 18), title + "   (one face = 1)", bold=True, size=13)
    return f

@fig
def colour_chart(): return chart("colour_chart", [(c[0], c[1]) for c in COLOURS])

# ---------------------------------------------------------------- picnic fruits
FRUITS = [("banana", 7, "#ffee58"), ("orange", 2, "#fb8c00"), ("apple", 4, "#e53935"), ("kiwi", 3, "#8d6e63"), ("guava", 4, "#9ccc65")]
PICNIC = "BAGBKOBAGBKBAGOBKGAB"     # first letters, one per child; K = kiwi

@fig
def picnic():
    f = Fig("picnic")
    col = {"B": "#ffee58", "O": "#fb8c00", "A": "#e53935", "K": "#8d6e63", "G": "#9ccc65"}
    seen = {k: 0 for k in col}
    for i, k in enumerate(PICNIC):
        x, y = (i % 10) * 50, -(i // 10) * 80
        child(f, x, y, "#b0bec5")
        f.circle(P(x + 16, y + 28), 7, color=INK, w=1)
        f.dot(P(x + 16, y + 28), color=col[k]); f.circle(P(x + 16, y + 28), 4, color=col[k], w=6)
        seen[k] += 1
    for nm, n, _ in FRUITS:
        k = "K" if nm == "kiwi" else nm[0].upper()
        assert seen[k] == n, (nm, seen)
    assert len(PICNIC) == sum(n for _, n, _ in FRUITS) == 20
    # a key so every fruit can be told apart
    for i, (nm, _, c) in enumerate(FRUITS):
        f.circle(P(i * 100 + 6, -190), 4, color=c, w=6); f.circle(P(i * 100 + 6, -190), 7, color=INK, w=1)
        f.label(P(i * 100 + 20, -190), nm, anchor="start", size=13, bold=True)
    return f

@fig
def fruit_chart(): return chart("fruit_chart", [(n, c) for n, c, _ in FRUITS])

# ---------------------------------------------------------------- how we come to school
MODES = [("on foot", 6), ("autorickshaw", 4), ("bus", 9), ("bike", 2), ("bicycle", 5)]

def window_face(f, x, y):
    f.circle(P(x, y), 6, color="#5d4037", w=1.6)
    return 1

@fig
def school_ways():
    f = Fig("school_ways")
    count = {}
    # on foot: children walking
    n = 0
    for i in range(6): n += child(f, i * 34, 0, "#90caf9", s=0.9)
    count["on foot"] = n
    f.label(P(-30, 20), "on foot", anchor="end", bold=True, size=13)
    # autorickshaw: a small green-yellow box with 4 faces
    y = -90
    f.label(P(-30, y + 20), "autorickshaw", anchor="end", bold=True, size=13)
    box(f, 0, y, 120, 50, fill="#c5e1a5"); box(f, 0, y + 50, 120, 10, fill="#fdd835")
    f.circle(P(20, y - 4), 9, color=INK, w=3); f.circle(P(100, y - 4), 9, color=INK, w=3)
    count["autorickshaw"] = sum(window_face(f, 22 + k * 26, y + 28) for k in range(4))
    # bus with 9 faces in its windows
    y = -190
    f.label(P(-30, y + 30), "bus", anchor="end", bold=True, size=13)
    box(f, 0, y, 330, 70, fill="#fdd835")
    f.circle(P(50, y - 4), 11, color=INK, w=3); f.circle(P(280, y - 4), 11, color=INK, w=3)
    m = 0
    for k in range(9):
        box(f, 12 + k * 35, y + 32, 28, 26, fill="#e1f5fe")
        m += window_face(f, 26 + k * 35, y + 44)
    count["bus"] = m
    # bike: one motorbike with 2 riders
    y = -280
    f.label(P(-30, y + 20), "bike", anchor="end", bold=True, size=13)
    f.circle(P(14, y), 13, color=INK, w=3); f.circle(P(84, y), 13, color=INK, w=3)
    f.seg(P(14, y), P(50, y + 18), color="#c62828", w=5); f.seg(P(50, y + 18), P(84, y), color="#c62828", w=5)
    count["bike"] = child(f, 38, y + 14, "#ffab91", s=0.8) + child(f, 60, y + 14, "#ce93d8", s=0.8)
    # bicycles: 5, one child on each
    y = -370
    f.label(P(-30, y + 20), "bicycle", anchor="end", bold=True, size=13)
    b = 0
    for k in range(5):
        x = k * 70
        f.circle(P(x + 8, y), 10, color=INK, w=2); f.circle(P(x + 48, y), 10, color=INK, w=2)
        f.seg(P(x + 8, y), P(x + 28, y + 14), color="#1565c0", w=3); f.seg(P(x + 28, y + 14), P(x + 48, y), color="#1565c0", w=3)
        b += child(f, x + 28, y + 12, "#fff59d", s=0.75)
    count["bicycle"] = b
    assert count == dict(MODES), count
    return f

@fig
def school_chart(): return chart("school_chart", MODES, col_w=104, title="Number of students")
@fig
def school_chart_empty(): return chart("school_chart_empty", MODES, show=False, col_w=104, title="Number of students")

# ---------------------------------------------------------------- games we play
GAMES = [("gilli-danda", 3, "#ffe0b2"), ("kabaddi", 7, "#e1bee7"), ("pithu", 5, "#b2ebf2"), ("football", 6, "#c8e6c9"), ("cricket", 9, "#fff9c4")]

@fig
def games_ground():
    f = Fig("games_ground")
    for i, (nm, n, col) in enumerate(GAMES):
        x0, y0 = (i % 3) * 230, -(i // 3) * 190
        box(f, x0, y0, 210, 160, fill=col, color="#9e9e9e")
        f.text(P(x0 + 105, y0 + 146), nm, bold=True)
        drawn = 0
        for k in range(n):
            # players spread out over the patch in a fixed zigzag
            x = x0 + 24 + (k % 5) * 40
            y = y0 + 14 + (k // 5) * 62 + (k % 2) * 10
            drawn += child(f, x, y, "#ef9a9a" if k % 2 else "#90caf9", s=0.85)
        assert drawn == n, nm
    return f

@fig
def games_chart(): return chart("games_chart", [(g[0], g[1]) for g in GAMES], title="Number of students")

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
