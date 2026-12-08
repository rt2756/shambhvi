"""Figures for class 4 World Around Us Ch 6, Happy and Healthy Living.
The grain's journey is drawn from one list of 12 steps laid out as a snake (4 a row), and the script
asserts that each arrow joins a step to the very next one. The dish-and-ingredient match is our own:
the ingredients are listed in a fixed shuffled order, and the answer lines are drawn from the same
pairs, checking that no dish sits level with its own ingredient (so the puzzle is not given away).
The sleep bars work out each child's hours from the clock times and assert the number written on
each bar. The balanced plate checks that its parts add up to one whole plate."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, BLUE, ORANGE, YELLOW, BROWN, PINK, GREY = "#c8e6c9", "#bbdefb", "#ffe0b2", "#fff59d", "#d7ccc8", "#f8bbd0", "#eceff1"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def arrow(f, p, q, color=INK):
    f.seg(p, q, color=color, w=2.4)
    a = dirto(p, q)
    for s in (+1, -1):
        f.seg(along(q, a + 180 + 30 * s, 11), q, color=color, w=2.4)

# ---------------------------------------------------------------- the journey of the grain
STEPS = [
    ("1. Sowing", "farmer sows seeds", BROWN),
    ("2. Sun and water", "pump waters the field", BLUE),
    ("3. Rain", "rain soaks the soil", BLUE),
    ("4. Manure", "cow dung feeds soil", BROWN),
    ("5. Earthworms", "they loosen the soil", BROWN),
    ("6. Growing", "scarecrow keeps birds off", GREEN),
    ("7. Weeding", "farmer pulls out weeds", GREEN),
    ("8. Harvest", "ripe crop is cut", YELLOW),
    ("9. Into sacks", "grain is filled in sacks", YELLOW),
    ("10. Shop", "grain is sold", ORANGE),
    ("11. Kitchen", "cleaned and cooked", PINK),
    ("12. Our plate", "we eat — thank you!", PINK),
]

@fig
def grain_journey():
    f = Fig("grain_journey")
    W, H, GX, GY = 190, 70, 60, 50
    centres = []
    for i, (title, line, col) in enumerate(STEPS):
        row, k = divmod(i, 4)
        col_i = k if row % 2 == 0 else 3 - k          # snake: left-to-right, then right-to-left
        x, y = col_i * (W + GX), -row * (H + GY)
        box(f, x, y, W, H, fill=col)
        f.text(P(x + W / 2, y + 42), title, bold=True, size=15)
        f.text(P(x + W / 2, y + 18), line, size=13)
        centres.append((row, col_i, x, y))
    for i in range(len(STEPS) - 1):
        r1, c1, x1, y1 = centres[i]; r2, c2, x2, y2 = centres[i + 1]
        assert abs(r1 - r2) + abs(c1 - c2) == 1, (i, centres[i], centres[i + 1])   # neighbours only
        if r1 == r2:
            if c2 > c1: arrow(f, P(x1 + W + 6, y1 + H / 2), P(x2 - 6, y2 + H / 2))
            else:       arrow(f, P(x1 - 6, y1 + H / 2), P(x2 + W + 6, y2 + H / 2))
        else:
            arrow(f, P(x1 + W / 2, y1 - 6), P(x2 + W / 2, y2 + H + 6))
    assert len(STEPS) == 12
    return f

# ---------------------------------------------------------------- our own dish-and-ingredient match
PAIRS = [
    ("Idli", "rice and urad dal"),
    ("Makki di roti", "maize (corn) flour"),
    ("Rajma", "kidney beans"),
    ("Upma", "semolina (from wheat)"),
    ("Peanut chikki", "peanuts and jaggery"),
    ("Matar paneer", "green peas and milk"),
]
ORDER = [3, 5, 0, 4, 1, 2]          # the order the ingredients are listed in, top to bottom

def match(f, answers):
    assert sorted(ORDER) == list(range(len(PAIRS)))
    assert all(ORDER[row] != row for row in range(len(PAIRS)))   # no dish is level with its own ingredient
    f.label(P(90, 60), "Dishes", bold=True, size=16, color=GIVEN)
    f.label(P(470, 60), "Main ingredients", bold=True, size=16, color=GIVEN)
    for row, (dish, _) in enumerate(PAIRS):
        y = -row * 62
        box(f, 0, y, 180, 44, fill=ORANGE)
        f.text(P(90, y + 16), dish, bold=True, size=15)
        f.dot(P(186, y + 22))
    for row, k in enumerate(ORDER):
        y = -row * 62
        box(f, 360, y, 220, 44, fill=GREEN)
        f.text(P(470, y + 16), PAIRS[k][1], size=14)
        f.dot(P(354, y + 22))
    if answers:
        for k, (dish, ing) in enumerate(PAIRS):
            row = ORDER.index(k)
            assert PAIRS[ORDER[row]][1] == ing
            f.seg(P(186, -k * 62 + 22), P(354, -row * 62 + 22), color=ANS, w=2.2)
    return f

@fig
def dish_match():
    return match(Fig("dish_match"), answers=False)

@fig
def dish_match_answer():
    return match(Fig("dish_match_answer"), answers=True)

# ---------------------------------------------------------------- how long did they sleep?
# name, went to bed (24-hour clock), got up, hours written on the bar
SLEEP = [
    ("Asha", 21.0, 6.0, "9 hours"),
    ("Ravi", 22.0, 6.0, "8 hours"),
    ("Meena", 23.5, 6.5, "7 hours"),
]
START = 19          # the time line runs from 7 pm ...
END = 9 + 24        # ... to 9 am the next morning

def clock(h):
    h = h % 24
    hh, mm = int(h), int(round((h - int(h)) * 60))
    ampm = "am" if hh < 12 else "pm"
    h12 = hh % 12 or 12
    return f"{h12}:{mm:02d} {ampm}" if mm else f"{h12} {ampm}"

@fig
def sleep_bars():
    f = Fig("sleep_bars")
    U = 46                                     # width of one hour
    def X(h): return (h - START) * U
    for h in range(START, END + 1):
        x = X(h)
        f.seg(P(x, 30), P(x, -len(SLEEP) * 60 + 10), color=HELP, w=1 if h % 3 else 1.6, dash="3,4" if h % 3 else None)
        if h % 2 == 1:
            f.text(P(x, 40), clock(h), size=12)
    f.label(P(X(24), 66), "midnight", size=12, color=GIVEN)
    for i, (name, bed, up, written) in enumerate(SLEEP):
        y = -i * 60 - 30
        hours = (up + 24) - bed
        assert written == f"{hours:g} hours", (name, hours, written)
        x0, x1 = X(bed), X(up + 24)
        box(f, x0, y - 16, x1 - x0, 32, fill=BLUE if hours >= 9 else ORANGE)
        f.text(P((x0 + x1) / 2, y - 5), f"{written} ({clock(bed)} to {clock(up)})", bold=True, size=13)
        f.label(P(-14, y - 5), name, anchor="end", bold=True, size=15)
    return f

# ---------------------------------------------------------------- a balanced plate
PLATE = [   # part of the plate, share of the plate, colour
    ("vegetables", 4, GREEN),
    ("fruit", 1, "#ffccbc"),
    ("grains: rice, roti", 3, YELLOW),
    ("dal, milk, curd, eggs", 2, ORANGE),
]   # shares are in tenths

def wedge(f, c, r, a_from, a_to, fill):
    n = max(2, int(abs(a_from - a_to) / 3))
    f.poly([c] + [along(c, a_from + (a_to - a_from) * k / n, r) for k in range(n + 1)], fill=fill, color="#ffffff")

@fig
def balanced_plate():
    f = Fig("balanced_plate")
    assert sum(s for _, s, _ in PLATE) == 10         # the parts make one whole plate
    c, R = P(0, 0), 150
    f.circle(c, R + 22, color=HELP, w=2)
    a = 90
    for k, (name, share, col) in enumerate(PLATE):
        b = a - share * 36
        wedge(f, c, R, a, b, col)
        mid = (a + b) / 2
        side = "start" if math.cos(math.radians(mid)) >= 0 else "end"
        tip = along(c, mid, R + 30)
        f.seg(along(c, mid, R * 0.7), tip, color=HELP, w=1.4)
        f.label(add(tip, (10 if side == "start" else -10, -4)), f"{name} ({share}/10)", anchor=side, size=14, bold=True)
        a = b
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
