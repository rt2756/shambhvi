"""Figures for class 4 maths Ch 14, Data Handling (asking a good question, recording answers, tally marks,
tables, pictographs with and without a key). Every picture checks itself:
- the 45 favourite-subject answers are typed in once, in order; every count, tally and pictograph row is
  counted from that list, and the counts must add back to 45;
- tally marks are drawn in bundles of 5 (4 strokes and a slanting fifth), and the strokes drawn are counted;
- a pictograph row is drawn from (number / key) pictures, with a half picture only when the number is odd
  and the key is 2; the pictures drawn times the key must give back the number;
- the gola and Bal Mela pictures are drawn from their tables, and the totals in the notes come from the same
  tables."""
import os, sys, math
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "14")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

# ================================================================ the 45 answers
RAW = ("T, A, P.E., A, M, P.E., L, L, P.E., A, T, M, A, P.E., P.E., T, P.E., M, L, P.E., P.E., A, M, A, L, P.E., "
       "M, T, A, T, M, M, P.E., A, L, M, L, P.E., A, T, L, M, M, T, L")
ANSWERS = [a.strip() for a in RAW.split(",")]
COUNT = Counter(ANSWERS)
SUBJECTS = [("Mathematics", "M"), ("Languages", "L"), ("The World Around Us", "T"), ("Physical Education", "P.E."), ("Arts", "A")]
assert len(ANSWERS) == 45 and sum(COUNT.values()) == 45
assert dict(COUNT) == {"M": 10, "L": 8, "T": 7, "P.E.": 11, "A": 9}, COUNT
MOST = max(COUNT, key=COUNT.get); LEAST = min(COUNT, key=COUNT.get)
assert (MOST, LEAST) == ("P.E.", "T")

def tally(f, x, y, n, h=22, gap=7, color=INK):
    """n tally marks: bundles of 4 upright strokes crossed by a fifth. Returns the strokes drawn."""
    drawn = 0
    for b in range(math.ceil(n / 5)):
        k = min(5, n - 5 * b)
        bx = x + b * (4 * gap + 14)
        for i in range(min(k, 4)):
            f.seg(P(bx + i * gap, y), P(bx + i * gap, y + h), color=color, w=2.2); drawn += 1
        if k == 5:
            f.seg(P(bx - 4, y + 4), P(bx + 3 * gap + 4, y + h - 4), color=color, w=2.2); drawn += 1
    assert drawn == n
    return drawn

@fig
def responses():
    f = Fig("responses")
    box(f, -14, -10 - 9 * 26, 330, 9 * 26 + 30, fill="#fffde7")
    for k, a in enumerate(ANSWERS):
        r, c = divmod(k, 5)
        f.label(P(14 + c * 64, -r * 26), a, bold=True, size=14)
    f.label(P(158, 34), "45 answers, in the order the children gave them", bold=True, size=12)
    ox = 610
    for j, (name, code) in enumerate(SUBJECTS):
        y = -j * 46
        f.label(P(ox, y + 6), f"{name} ({code})", anchor="end", bold=True, size=13)
        tally(f, ox + 16, y - 4, COUNT[code])
        f.label(P(ox + 150, y + 6), str(COUNT[code]), bold=True, size=15, color=ANS)
    f.label(P(ox + 50, 34), "tally marks (each bundle = 5)", bold=True, size=12)
    return f

# ================================================================ pictographs
def face(f, c, r=10, half=False, col="#ffcc80"):
    if half:
        f.poly([c] + [add(c, (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))) for a in range(90, 271, 15)], fill=col)
        return
    f.poly([add(c, (r * math.cos(2 * math.pi * k / 20), r * math.sin(2 * math.pi * k / 20))) for k in range(20)], fill=col)
    f.dot(add(c, (-3.5, 2)), color=INK); f.dot(add(c, (3.5, 2)), color=INK)

def picto_row(f, x, y, n, key, draw, step=26):
    whole, rest = divmod(n, key)
    assert rest == 0 or (key == 2 and rest == 1), (n, key)
    for i in range(whole): draw(f, P(x + i * step, y), False)
    if rest: draw(f, P(x + whole * step, y), True)
    assert whole * key + rest == n
    return whole + (0.5 if rest else 0)

@fig
def subject_picto():
    f = Fig("subject_picto")
    for k, key in enumerate((1, 2)):
        ox = k * 470
        for j, (name, code) in enumerate(SUBJECTS):
            y = -j * 30
            f.label(P(ox + 150, y + 4), name, anchor="end", bold=True, size=12)
            pics = picto_row(f, ox + 168, y, COUNT[code], key, lambda f, c, h: face(f, c, half=h), step=24)
            assert pics * key == COUNT[code]
        f.label(P(ox + 200, 34), f"key: one face = {key} child{'ren' if key > 1 else ''}", bold=True, size=13, color=ANS)
    return f

# ================================================================ golas
GOLA = {"red": (5, 3), "blue": (2, 3), "orange": (3, 4), "yellow": (4, 6)}       # (boys, girls)
GOLA_COL = {"red": "#e53935", "blue": "#42a5f5", "orange": "#fb8c00", "yellow": "#fdd835"}
GOLA_TOTAL = {c: b + g for c, (b, g) in GOLA.items()}
assert GOLA_TOTAL == {"red": 8, "blue": 5, "orange": 7, "yellow": 10}
assert max(GOLA_TOTAL, key=GOLA_TOTAL.get) == "yellow" and min(GOLA_TOTAL, key=GOLA_TOTAL.get) == "blue"
assert max(GOLA, key=lambda c: GOLA[c][0]) == "red" and max(GOLA, key=lambda c: GOLA[c][1]) == "yellow"

def gola(f, c, col, h=False):
    x, y = c
    f.poly([P(x - 7, y), P(x + 7, y), P(x + 6, y + 18), P(x - 6, y + 18)], fill=col)
    f.seg(P(x, y), P(x, y - 8), color="#8d6e63", w=2)

def child(f, c, girl):
    x, y = c
    f.circle(P(x, y + 18), 4, color=INK, w=1.6)
    f.seg(P(x, y + 14), P(x, y + 4), w=1.6)
    if girl: f.poly([P(x, y + 12), P(x - 6, y), P(x + 6, y)], fill="#f8bbd0")
    f.seg(P(x - 6, y + 10), P(x + 6, y + 10), w=1.6)
    f.seg(P(x, y + 4), P(x - 5, y - 6), w=1.6); f.seg(P(x, y + 4), P(x + 5, y - 6), w=1.6)

@fig
def golas():
    f = Fig("golas")
    f.label(P(150, 40), "Rohan's record (one figure per child; skirt = girl)", bold=True, size=12)
    f.label(P(560, 40), "Anjali's record (one gola per child)", bold=True, size=12)
    for j, (col, (b, g)) in enumerate(GOLA.items()):
        y = -j * 40
        gola(f, P(0, y), GOLA_COL[col])
        kids = [False] * b + [True] * g
        for i, girl in enumerate(kids): child(f, P(30 + i * 24, y), girl)
        assert len(kids) == GOLA_TOTAL[col]
        for i in range(GOLA_TOTAL[col]): gola(f, P(420 + i * 24, y), GOLA_COL[col])
    return f

# ================================================================ Bal Mela
CHAAT = {"Day 1": 7, "Day 2": 12, "Day 3": 9}
SANDWICH = {"Day 1": 12, "Day 2": 16, "Day 3": 18}
assert sum(CHAAT.values()) == 28 and sum(SANDWICH.values()) == 46
DAY_TOTAL = {d: CHAAT[d] + SANDWICH[d] for d in CHAAT}
assert DAY_TOTAL == {"Day 1": 19, "Day 2": 28, "Day 3": 27} and max(DAY_TOTAL, key=DAY_TOTAL.get) == "Day 2"
assert max(SANDWICH, key=SANDWICH.get) == "Day 3" and SANDWICH["Day 2"] > CHAAT["Day 2"]

def chaat(f, c, h=False):
    x, y = c
    f.poly([P(x - 9, y), P(x + 9, y), P(x + 6, y - 6), P(x - 6, y - 6)], fill="#eeeeee")
    f.poly([P(x - 6, y), P(x - 3, y + 6), P(x + 3, y + 6), P(x + 6, y)], fill="#ef9a9a")

def sandwich(f, c, h=False):
    x, y = c
    f.poly([P(x - 9, y - 6), P(x + 9, y - 6), P(x, y + 8)], fill="#ffe082")

@fig
def balmela():
    f = Fig("balmela")
    for k, (title, data, draw) in enumerate((("Anjali: fruit chaats", CHAAT, chaat), ("Rohan: sandwiches", SANDWICH, sandwich))):
        ox = k * 330
        f.label(P(ox + 140, 36), title, bold=True, size=13)
        for j, (day, n) in enumerate(data.items()):
            y = -j * 50
            f.label(P(ox, y + 4), day, anchor="start", bold=True, size=12)
            for i in range(n):
                r, c = divmod(i, 9)
                draw(f, P(ox + 66 + c * 24, y + 10 - r * 20))
        f.label(P(ox + 140, -150), "one picture = 1 item sold", size=12, color=ANS, bold=True)
    return f

# ================================================================ a pictograph with a key of 5
BOOKS = {"Monday": 20, "Tuesday": 35, "Wednesday": 15, "Thursday": 40, "Friday": 25}
KEY = 5
assert all(n % KEY == 0 for n in BOOKS.values()) and sum(BOOKS.values()) == 135

def book(f, c, h=False):
    x, y = c
    box(f, x - 8, y - 9, 16, 20, fill="#90caf9"); f.seg(P(x - 4, y - 9), P(x - 4, y + 11), w=1.4)

@fig
def library():
    f = Fig("library")
    for j, (day, n) in enumerate(BOOKS.items()):
        y = -j * 32
        f.label(P(90, y + 2), day, anchor="end", bold=True, size=12)
        pics = picto_row(f, 112, y, n, KEY, book, step=24)
        assert pics * KEY == n
    f.label(P(170, 34), "Books borrowed from the class library", bold=True, size=13)
    f.label(P(170, -168), "key: one book = 5 books", bold=True, size=13, color=ANS)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
