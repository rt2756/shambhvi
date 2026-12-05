"""Figures for class 2 maths Ch 9, Which season is it? Every number in a picture is computed and checked
by the script: the 2023 calendar comes from Python's calendar module (so every date sits under the right
weekday) and its Sundays and month lengths are counted; the knuckle picture is checked against the real
month lengths; each clock places its hour hand from the hour (30 degrees per hour) with the minute hand
on 12; hour lines count their hops; the classroom and the town map work out every direction from grid
positions; the season wheel gives each month exactly one season."""
import os, sys, math, calendar
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, WHITE = "#fff59d", "#f8bbd0", "#cfd8dc", "#c5e1a5", "#bbdefb", "#ffcc80", "#ffffff"
RED, DARK = "#ef9a9a", "#455a64"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK):
    f.poly([along(c, k * 360 / 40, r) for k in range(40)], fill=fill, color=color)

# ---------------------------------------------------------------- the 2023 calendar
YEAR = 2023
CAL = calendar.Calendar(firstweekday=6)          # weeks start on Sunday, as in the book
def month_weeks(m):
    return CAL.monthdayscalendar(YEAR, m)
def days_in(m): return calendar.monthrange(YEAR, m)[1]
def sundays(m): return [w[0] for w in month_weeks(m) if w[0]]

LONG = [m for m in range(1, 13) if days_in(m) == 31]
SHORT30 = [m for m in range(1, 13) if days_in(m) == 30]
FIVE_SUNDAYS = [m for m in range(1, 13) if len(sundays(m)) == 5]
assert LONG == [1, 3, 5, 7, 8, 10, 12] and SHORT30 == [4, 6, 9, 11] and days_in(2) == 28
assert FIVE_SUNDAYS == [1, 4, 7, 10, 12] and sundays(4) == [2, 9, 16, 23, 30]
assert calendar.weekday(YEAR, 8, 15) == calendar.TUESDAY and calendar.weekday(YEAR, 3, 1) == calendar.WEDNESDAY
assert days_in(3) + days_in(4) == 61

DAYS = "SMTWTFS"
def month_block(f, m, x0, y0, cw=22, ch=17, big=False):
    f.label(P(x0 + 3.5 * cw, y0 + ch + 12), calendar.month_name[m], bold=True, size=14 if big else 12)
    for i, d in enumerate(DAYS):
        box(f, x0 + i * cw, y0, cw, ch, fill=PINK if i == 0 else GREY, color=HELP)
        f.text(P(x0 + i * cw + cw / 2, y0 + ch / 2), d, bold=True, size=10 if not big else 13)
    for r, week in enumerate(month_weeks(m)):
        for i, d in enumerate(week):
            y = y0 - (r + 1) * ch
            box(f, x0 + i * cw, y, cw, ch, fill=(RED if (big and i == 0 and d) else WHITE), color=HELP)
            if d: f.text(P(x0 + i * cw + cw / 2, y + ch / 2), str(d), size=10 if not big else 13, bold=big and i == 0)

@fig
def calendar_2023():
    f = Fig("calendar_2023")
    for m in range(1, 13):
        c, r = (m - 1) % 3, (m - 1) // 3
        month_block(f, m, c * 175, -r * 150)
    f.label(P(0, -4 * 150 + 25), "Calendar for 2023 (S = Sunday)", anchor="start", size=12, color=GIVEN)
    return f

@fig
def april_2023():
    f = Fig("april_2023")
    month_block(f, 4, 0, 0, cw=40, ch=28, big=True)
    return f

# ---------------------------------------------------------------- the knuckle trick
@fig
def knuckles():
    f = Fig("knuckles")
    # two fists side by side: knuckle, dip, knuckle, dip ... (Jan to Jul on the first, Aug to Dec on the second)
    seq = [(m, k % 2 == 0) for k, m in enumerate(range(1, 8))] + [(m, k % 2 == 0) for k, m in enumerate(range(8, 13))]
    x = 0
    for i, (m, knuckle) in enumerate(seq):
        if m == 8: x += 40
        assert knuckle == (days_in(m) == 31), m          # every knuckle month has 31 days, every dip fewer
        if knuckle:
            f.carc(P(x, 0), 22, 0, 180, color=INK, w=2.4)
        else:
            f.carc(P(x, 22), 22, 180, 360, color=INK, w=2.4)
        f.label(P(x, 48 if knuckle else -26), calendar.month_abbr[m], bold=True, size=13, color=GIVEN if knuckle else ASK)
        f.label(P(x, 30 if knuckle else -8), str(days_in(m)), size=11, color=GIVEN if knuckle else ASK)
        x += 44
    f.label(P(0, -52), "bump (knuckle) = 31 days  ·  dip = 30 days (February: 28)", anchor="start", size=12)
    return f

# ---------------------------------------------------------------- clocks (o'clock times only)
def clock(f, c, hour, r=46, label=None, hands=True, sub=None):
    disc(f, c, r, WHITE)
    for h in range(1, 13):
        f.text(along(c, 90 - 30 * h, r - 11), str(h), size=11, bold=True)
    if hands:
        a = (90 - 30 * hour) % 360
        assert abs(((90 - a) % 360) / 30 - hour % 12) < 1e-9          # the hour hand points at the hour
        f.seg(c, along(c, a, r * 0.5), color=INK, w=4)             # short hand
        f.seg(c, along(c, 90, r * 0.62), color=ASK, w=2.2)         # long hand on 12
    f.dot(c)
    if label: f.label(add(c, (0, -r - 16)), label, bold=True, size=13)
    if sub: f.label(add(c, (0, -r - 34)), sub, size=12, color=GIVEN)

GARGI = [("wakes up", 6), ("draws water", 7), ("goes to school", 8), ("studies", 10),
         ("comes home", 1), ("has lunch", 2), ("plays", 4), ("goes to sleep", 9)]
@fig
def gargi_day():
    f = Fig("gargi_day")
    for i, (what, h) in enumerate(GARGI):
        clock(f, P((i % 4) * 140, -(i // 4) * 150), h, label=what)
    return f

READ = [6, 3, 9, 12]
@fig
def read_clocks():
    f = Fig("read_clocks")
    for i, h in enumerate(READ): clock(f, P(i * 130, 0), h, label=f"clock {'ABCD'[i]}")
    return f

DRAW = [3, 11, 4, 9, 12, 6]
@fig
def draw_clocks():
    f = Fig("draw_clocks")
    for i, h in enumerate(DRAW): clock(f, P((i % 3) * 130, -(i // 3) * 140), h, label=f"{h} o'clock")
    return f

@fig
def clock_hands():
    f = Fig("clock_hands")
    clock(f, P(0, 0), 3, r=70)
    f.label(P(110, 20), "short hand = hour hand", anchor="start", bold=True, size=13)
    f.label(P(110, 0), "points at 3", anchor="start", size=13)
    f.label(P(110, 60), "long hand = minute hand", anchor="start", bold=True, size=13, color=ASK)
    f.label(P(110, 40), "on 12 means \"o'clock\"", anchor="start", size=13, color=ASK)
    return f

# ---------------------------------------------------------------- hour lines (how long?)
def next_hours(start, n):
    return [((start - 1 + k) % 12) + 1 for k in range(n + 1)]
assert next_hours(9, 8) == [9, 10, 11, 12, 1, 2, 3, 4, 5]
assert next_hours(11, 6) == [11, 12, 1, 2, 3, 4, 5]

def hour_line(f, y, start, n, title):
    hrs = next_hours(start, n)
    f.seg(P(-10, y), P(n * 60 + 10, y), w=2)
    for k, h in enumerate(hrs):
        f.seg(P(k * 60, y - 6), P(k * 60, y + 6), w=1.6)
        f.text(P(k * 60, y - 20), str(h), bold=True, size=13)
        if k:
            f.carc(P(k * 60 - 30, y), 30, 0, 180, color=GIVEN, w=1.8)
            f.text(P(k * 60 - 30, y + 40), str(k), size=11, color=GIVEN)
    f.label(P(-10, y + 64), title, anchor="start", bold=True, size=13)
    return len(hrs) - 1

@fig
def trip_hours():
    f = Fig("trip_hours")
    a = hour_line(f, 0, 11, 6, "Manglagiri hills: 11 o'clock morning to 5 o'clock evening")
    b = hour_line(f, -130, 9, 8, "Kondapalli fort: 9 o'clock morning, back 8 hours later")
    assert (a, b) == (6, 8)
    return f

# ---------------------------------------------------------------- directions
@fig
def facing_east():
    f = Fig("facing_east")
    c = P(0, 0)
    disc(f, c, 16, ORANGE)                      # the child, seen from above
    for a, word, col in [(0, "EAST (in front)", ASK), (180, "WEST (behind)", INK), (90, "NORTH (left hand)", GIVEN), (270, "SOUTH (right hand)", GIVEN)]:
        f.seg(along(c, a, 20), along(c, a, 85), color=col, w=2.4)
        f.arrows(along(c, a, 78), a, 1, color=col)
        f.label(along(c, a, 112 if a in (90, 270) else 140), word, bold=True, size=13, color=col)
    disc(f, P(250, 0), 20, YELLOW, color="#ffb300")
    f.label(P(250, -34), "rising sun", size=12, color="#e65100")
    return f

# our own classroom: 3 rows of desks, blackboard on the north wall, almirah on the west wall, window on the east wall
DESKS = [["Anil", "Nitin", "Anjali"], ["Sarah", "Haneet", "Hiti"], ["Mira", "Ali", "Daneen"]]
def pos(name):
    for r, row in enumerate(DESKS):
        if name in row: return r, row.index(name)
def compass_word(d_row, d_col):
    """Directions to move d_row rows (positive = south) and d_col columns (positive = east)."""
    words = []
    if d_row: words.append("south" if d_row > 0 else "north")
    if d_col: words.append("east" if d_col > 0 else "west")
    return words
BOARD, ALMIRAH, WINDOW = (-1, 1), (1, -1), (1, 3)      # (row, column) of each thing, outside the desks
assert compass_word(0, pos("Haneet")[1] - pos("Sarah")[1]) == ["east"]
assert compass_word(0, ALMIRAH[1] - pos("Ali")[1]) == ["west"]
assert compass_word(BOARD[0] - pos("Mira")[0], BOARD[1] - pos("Mira")[1]) == ["north", "east"]
assert compass_word(WINDOW[0] - pos("Nitin")[0], WINDOW[1] - pos("Nitin")[1]) == ["south", "east"]

@fig
def classroom():
    f = Fig("classroom")
    W = 110
    box(f, -70, -3 * W - 40, 3 * W + 140, 3 * W + 120, fill="#fce4ec")
    box(f, W * 0.5, 50, W * 2, 22, fill=DARK); f.label(P(W * 1.5, 61), "blackboard", size=12, color=WHITE, bold=True)
    for r, row in enumerate(DESKS):
        for c, name in enumerate(row):
            x, y = c * W + 10, -r * W - 40
            box(f, x, y, W - 30, 50, fill=YELLOW)
            f.text(P(x + (W - 30) / 2, y + 25), name, bold=True, size=13)
    box(f, -62, -W - 40, 24, 80, fill="#a1887f"); f.label(P(-50, -W - 56), "almirah", size=12, bold=True)
    box(f, 3 * W + 40, -W - 30, 24, 70, fill=BLUE); f.label(P(3 * W + 52, -W - 46), "window", size=12, bold=True)
    box(f, W * 1.2, -3 * W - 40, 60, 14, fill="#8d6e63"); f.label(P(W * 1.2 + 30, -3 * W - 56), "door", size=12, bold=True)
    # compass
    cc = P(3 * W + 170, 0)
    for a, w in [(90, "N"), (270, "S"), (0, "E"), (180, "W")]:
        f.seg(cc, along(cc, a, 34), color=ASK if w == "N" else INK, w=2.2)
        f.text(along(cc, a, 48), w, bold=True, size=15, color=ASK if w == "N" else INK)
    return f

# our own town map: streets on a grid, homes and a school at street corners
HOMES = {"Sarah": (0, 0), "Nia": (2, 0), "Aastha": (4, 1)}
SCHOOL = (3, 3)
def route(a, b):
    """East/west first, then north/south: a list of (direction, blocks)."""
    (x1, y1), (x2, y2) = a, b
    r = []
    if x2 != x1: r.append(("east" if x2 > x1 else "west", abs(x2 - x1)))
    if y2 != y1: r.append(("north" if y2 > y1 else "south", abs(y2 - y1)))
    return r
assert route(HOMES["Sarah"], SCHOOL) == [("east", 3), ("north", 3)]
assert route(HOMES["Nia"], SCHOOL) == [("east", 1), ("north", 3)]
assert route(HOMES["Aastha"], SCHOOL) == [("west", 1), ("north", 2)]

def town(name, answers):
    f = Fig(name)
    G = 70
    for i in range(5): f.seg(P(i * G, -10), P(i * G, 3 * G + 10), color=GREY, w=9)
    for j in range(4): f.seg(P(-10, j * G), P(4 * G + 10, j * G), color=GREY, w=9)
    cols = {"Sarah": "#2e7d32", "Nia": "#1565c0", "Aastha": "#c62828"}
    for who, (x, y) in HOMES.items():
        if who == "Sarah" or answers:
            pts = [P(x * G, y * G)]
            cx, cy = x, y
            for d, n in route((x, y), SCHOOL):
                dx, dy = {"east": (1, 0), "west": (-1, 0), "north": (0, 1), "south": (0, -1)}[d]
                cx, cy = cx + dx * n, cy + dy * n
                pts.append(P(cx * G, cy * G))
            assert (cx, cy) == SCHOOL
            for p, q in zip(pts, pts[1:]): f.seg(p, q, color=cols[who], w=3)
        box(f, x * G - 14, y * G - 12, 28, 24, fill=ORANGE)
        f.label(P(x * G, y * G - 26), f"{who}'s home", bold=True, size=12, color=cols[who])
    box(f, SCHOOL[0] * G - 18, SCHOOL[1] * G - 14, 36, 28, fill=PINK)
    f.label(P(SCHOOL[0] * G, SCHOOL[1] * G + 26), "school", bold=True, size=13)
    f.text(P(4 * G + 40, 3 * G), "N", bold=True, size=15, color=ASK)
    f.seg(P(4 * G + 40, 2.3 * G), P(4 * G + 40, 2.8 * G), color=ASK, w=2.2)
    f.arrows(P(4 * G + 40, 2.8 * G), 90, 1, color=ASK)
    return f

@fig
def town_q(): return town("town_q", False)
@fig
def town_ans(): return town("town_ans", True)

# ---------------------------------------------------------------- seasons through the year (a simple wheel)
SEASON_OF = {11: "winter", 12: "winter", 1: "winter", 2: "spring", 3: "spring", 4: "summer", 5: "summer", 6: "summer",
             7: "rainy", 8: "rainy", 9: "autumn", 10: "autumn"}
SEASON_COL = {"winter": BLUE, "spring": GREEN, "summer": YELLOW, "rainy": "#b2dfdb", "autumn": ORANGE}
assert sorted(SEASON_OF) == list(range(1, 13)) and set(SEASON_OF.values()) == set(SEASON_COL)
@fig
def season_wheel():
    f = Fig("season_wheel")
    c, R = P(0, 0), 130
    for m in range(1, 13):
        a1 = 90 - (m - 1) * 30; a2 = a1 - 30
        pts = [c] + [along(c, a1 + (a2 - a1) * k / 8, R) for k in range(9)]
        f.poly(pts, fill=SEASON_COL[SEASON_OF[m]], color=WHITE)
        f.text(along(c, a1 - 15, R * 0.75), calendar.month_abbr[m], bold=True, size=13)
    for s, ms in [("winter", 12), ("spring", 2.5), ("summer", 5), ("rainy", 7.5), ("autumn", 9.5)]:
        a = 90 - (ms - 0.5) * 30
        f.label(along(c, a, R + 30), s, bold=True, size=14)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
