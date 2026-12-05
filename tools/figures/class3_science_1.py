"""Figures for class 3 World Around Us Ch 1, Family and Friends.
The family web places Bela's eight family members evenly round her and labels each from one table
(RELATION), so a picture and its label can't disagree. The relatives tree draws both sides from SIDES
and asserts every name sits on the side its owner belongs to. The family-size rows count the faces
they draw. The word grid is built from the word list, and every hidden word is read back out of the
finished grid (and every other cell is checked not to spell a second game word by accident)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, BROWN, GREY = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#d7ccc8", "#eceff1"

def disc(f, c, r, fill, color=INK):
    f.poly([along(c, k * 10, r) for k in range(36)], fill=fill, color=color)

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

# ---------------------------------------------------------------- Bela's family web
# name, what Bela calls them / who they are to Bela, colour
RELATION = [
    ("Banku", "elder brother", BLUE),
    ("Dadiji", "father's mother", GREEN),
    ("Dadaji", "father's father", GREEN),
    ("Bishu", "younger brother", BLUE),
    ("Shiru", "pet dog", BROWN),
    ("Kusum Mausi", "mother's close friend", ORANGE),
    ("Maa", "mother", PINK),
    ("Papa", "father", PINK),
]

def web(f, labelled):
    centre, R = P(0, 0), 190
    disc(f, centre, 46, "#fff59d")
    f.text(P(0, 6), "Bela", bold=True, size=18)
    f.text(P(0, -16), "(me)", size=13)
    for i, (name, rel, col) in enumerate(RELATION):
        a = 90 - i * 45                      # start at the top, go clockwise
        c = along(centre, a, R)
        f.seg(along(centre, a, 48), along(c, a + 180, 42), color=HELP, w=1.6)
        disc(f, c, 40, col)
        if labelled:
            if " " in name:                       # "Kusum Mausi" on two lines, to fit the circle
                a1, b1 = name.split()
                f.text(add(c, (0, 12)), a1, bold=True, size=13); f.text(add(c, (0, -6)), b1, bold=True, size=13)
            else:
                f.text(add(c, (0, 6)), name, bold=True, size=15)
            f.label(add(c, (0, -58)), rel, color=GIVEN, size=13)
        else:
            f.text(add(c, (0, -2)), chr(ord("A") + i), bold=True, size=20)
            f.label(add(c, (0, -58)), name, color=GIVEN, size=13)
    assert len(RELATION) == 8 and 360 % len(RELATION) == 0
    return f

@fig
def family_web():
    return web(Fig("family_web"), labelled=True)

@fig
def family_web_quiz():
    return web(Fig("family_web_quiz"), labelled=False)

# ---------------------------------------------------------------- father's side and mother's side
SIDES = {
    "father": [("Dadaji", "father's father"), ("Dadiji", "father's mother"),
               ("Chacha", "father's brother"), ("Bua", "father's sister")],
    "mother": [("Nanaji", "mother's father"), ("Naniji", "mother's mother"),
               ("Mama", "mother's brother"), ("Mausi", "mother's sister")],
}

@fig
def relatives_tree():
    f = Fig("relatives_tree")
    for side, x0, col in (("father", -330, GREEN), ("mother", 30, ORANGE)):
        people = SIDES[side]
        for name, rel in people:
            assert rel.startswith(side + "'s"), (name, rel)   # every name is on its own side
        f.label(P(x0 + 150, 250), ("Father's side" if side == "father" else "Mother's side"), bold=True, size=17, color=GIVEN)
        # grandparents on top
        for k, (name, rel) in enumerate(people[:2]):
            x = x0 + 75 + k * 150
            box(f, x - 65, 160, 130, 56, fill=col)
            f.text(P(x, 196), name, bold=True)
            f.text(P(x, 174), rel, size=12)
        f.seg(P(x0 + 140, 188), P(x0 + 160, 188))          # the couple
        f.seg(P(x0 + 150, 188), P(x0 + 150, 130))          # their children below
        f.seg(P(x0 + 30, 130), P(x0 + 270, 130))
        kids = [("Papa" if side == "father" else "Maa", "father" if side == "father" else "mother")] + people[2:]
        for k, (name, rel) in enumerate(kids):
            x = x0 + 30 + k * 120
            f.seg(P(x, 130), P(x, 106))
            box(f, x - 56, 50, 112, 56, fill=PINK if k == 0 else col)
            f.text(P(x, 86), name, bold=True)
            f.text(P(x, 64), rel, size=12)
    # you, below both parents
    f.seg(P(-300, 50), P(-300, -10)); f.seg(P(60, 50), P(60, -10)); f.seg(P(-300, -10), P(60, -10))
    f.seg(P(-120, -10), P(-120, -40))
    box(f, -180, -96, 120, 56, fill="#fff59d")
    f.text(P(-120, -62), "You", bold=True, size=17)
    return f

# ---------------------------------------------------------------- big and small families
# G = grandparent, P = parent, C = child, A = animal
FAMILIES = [
    ("Family 1", "PPC"),
    ("Family 2 (Bela's)", "GGPPCCCA"),
    ("Family 3", "PCC"),
    ("Family 4", "GC"),
    ("Family 5", "PPCCA"),
]
KIND = {"G": ("grandparent", GREEN), "P": ("parent", PINK), "C": ("child", BLUE), "A": ("pet", BROWN)}

@fig
def family_sizes():
    f = Fig("family_sizes")
    for row, (name, who) in enumerate(FAMILIES):
        y = -row * 70
        f.label(P(-20, y + 4), name, anchor="end", bold=True, size=14)
        for k, ch in enumerate(who):
            disc(f, P(26 + k * 54, y), 22, KIND[ch][1])
            f.text(P(26 + k * 54, y + 1), ch, bold=True, size=15)
    # key
    y = -len(FAMILIES) * 70 - 10
    for k, ch in enumerate("GPCA"):
        x = -150 + k * 150
        disc(f, P(x, y), 16, KIND[ch][1])
        f.text(P(x, y + 1), ch, bold=True, size=13)
        f.label(P(x + 24, y + 1), KIND[ch][0], anchor="start", size=13)
    assert sum(c != "A" for c in FAMILIES[1][1]) == 7          # Bela's family: 7 people + Shiru
    return f

# ---------------------------------------------------------------- our own find-the-games grid
GRID = ["KITEXRB",
        "QZLUDOA",
        "CHESSPT",
        "WMNOJIG",
        "TOPVYUF",
        "SKIPDAH",
        "LBALLRN"]
WORDS = {  # word: (row, col, direction)  rows and columns counted from 0
    "KITE": (0, 0, "across"), "LUDO": (1, 2, "across"), "CHESS": (2, 0, "across"),
    "TOP": (4, 0, "across"), "SKIP": (5, 0, "across"), "BALL": (6, 1, "across"), "BAT": (0, 6, "down"),
}
EXAMPLE = "BAT"

def read(word):
    r, c, d = WORDS[word]
    dr, dc = (0, 1) if d == "across" else (1, 0)
    return "".join(GRID[r + dr * i][c + dc * i] for i in range(len(word)))

OTHER_GAMES = ["TAG", "NET", "HOP", "RUN", "KHO", "DICE", "CARD", "KABADDI", "SWING", "DOLL", "GOLI", "PITTHOO", "KITES", "BALLS"]

def lines_of_grid():
    across = GRID + ["".join(r[::-1]) for r in GRID]
    cols = ["".join(GRID[r][c] for r in range(7)) for c in range(7)]
    return across + cols + [c[::-1] for c in cols]

def grid(f, answers):
    assert all(len(row) == 7 for row in GRID) and len(GRID) == 7
    for w in WORDS: assert read(w) == w, w
    for w in OTHER_GAMES:                                  # no extra game word hides in the grid by accident
        assert not any(w in line for line in lines_of_grid()), w
    S = 44
    def cell(r, c): return P(c * S, -r * S)
    show = WORDS if answers else {EXAMPLE: WORDS[EXAMPLE]}
    for w, (r, c, d) in show.items():
        n = len(w) - 1
        r2, c2 = (r, c + n) if d == "across" else (r + n, c)
        x0, y0 = cell(r, c); x1, y1 = cell(r2, c2)
        box(f, x0 + 3, y1 + 3, x1 - x0 + S - 6, y0 - y1 + S - 6, fill="#fff59d" if w == EXAMPLE else "#c8e6c9", color=ANS)
    for r in range(8):
        f.seg(P(0, -r * S + S), P(7 * S, -r * S + S), color=HELP, w=1.2)
    for c in range(8):
        f.seg(P(c * S, S), P(c * S, -6 * S), color=HELP, w=1.2)
    for r, row in enumerate(GRID):
        for c, ch in enumerate(row):
            x, y = cell(r, c)
            f.text(P(x + S / 2, y + S / 2 + 1), ch, bold=True, size=18)
    return f

@fig
def game_grid():
    return grid(Fig("game_grid"), answers=False)

@fig
def game_grid_answer():
    return grid(Fig("game_grid_answer"), answers=True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
