"""Figures for class 3 maths Ch 13, Time Goes On (calendar, dates, ages, reading clocks, durations).
Every picture checks its own numbers: the July 2024 calendar is laid out from Python's calendar module
(and July 1, 2024 is asserted to be a Monday); clock hands are drawn at the angles the time gives
(minute hand 6 degrees a minute, hour hand 30 degrees an hour plus half a degree a minute), and the
minutes between two clocks are computed from the two times, never typed."""
import os, sys, math, calendar, datetime
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

# ---------------------------------------------------------------- calendar
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

def month_fig(name, year, month, show, marks=None):
    """Calendar with Monday first. marks: {day: colour} to shade."""
    f = Fig(name); s = 50
    f.label(P(3.5 * s, 40), f"{calendar.month_name[month]} {year}", bold=True, size=16)
    for c, d in enumerate(DAYS):
        box(f, c * s, 0, s - 2, 24, fill="#ffe0b2" if d != "Sun" else "#ffcdd2")
        f.text(P(c * s + s / 2 - 1, 12), d, bold=True, size=13)
    weeks = calendar.Calendar(firstweekday=0).monthdayscalendar(year, month)
    for r, wk in enumerate(weeks):
        for c, d in enumerate(wk):
            y = -(r + 1) * 34
            fill = WHITE
            if d and marks and d in marks: fill = marks[d]
            box(f, c * s, y, s - 2, 32, fill=fill, color="#bdbdbd")
            if d and (show or d == 1):
                f.text(P(c * s + s / 2 - 1, y + 16), str(d), size=14, bold=bool(marks and d in marks))
    return f, weeks

@fig
def july_q():
    assert datetime.date(2024, 7, 1).weekday() == 0          # Monday
    return month_fig("july_q", 2024, 7, False)[0]

SUNDAYS = [d for d in range(1, 32) if datetime.date(2024, 7, d).weekday() == 6]
THURSDAYS = [d for d in range(1, 32) if datetime.date(2024, 7, d).weekday() == 3]
assert SUNDAYS == [7, 14, 21, 28] and THURSDAYS == [4, 11, 18, 25]
assert datetime.date(2024, 1, 1).weekday() == 0                 # January 2024 also starts on a Monday (31 days)
assert (datetime.date(2016, 6, 20) - datetime.date(2016, 6, 4)).days == 16   # our birth certificate
assert datetime.date(2024, 7, 25).weekday() == 3                # 3 days after July 22 is a Thursday
assert datetime.date(2024, 7, 7) + datetime.timedelta(days=15) == datetime.date(2024, 7, 22)

@fig
def july_ans():
    marks = {d: "#ffcdd2" for d in SUNDAYS}; marks.update({d: "#c8e6c9" for d in THURSDAYS})
    return month_fig("july_ans", 2024, 7, True, marks)[0]

# ---------------------------------------------------------------- clocks
def clock(f, cx, cy, h, m, r=48, label=None, show=True, color=INK):
    f.circle(P(cx, cy), r, color=INK, w=2.4)
    for k in range(60):
        a = 90 - k * 6
        p1 = along(P(cx, cy), a, r - (7 if k % 5 == 0 else 3)); p2 = along(P(cx, cy), a, r)
        f.seg(p1, p2, w=1.6 if k % 5 == 0 else 0.6)
    for n in range(1, 13):
        f.text(along(P(cx, cy), 90 - n * 30, r - (16 if r >= 46 else 14)), str(n), size=11 if r >= 46 else 9, bold=True)
    if show:
        am = 90 - m * 6
        ah = 90 - ((h % 12) * 30 + m * 0.5)
        f.seg(P(cx, cy), along(P(cx, cy), ah, r * 0.5), color=color, w=4)
        f.seg(P(cx, cy), along(P(cx, cy), am, r * 0.8), color=color, w=2.4)
    f.dot(P(cx, cy))
    if label: f.label(P(cx, cy - r - 18), label, bold=True, size=13)

def hm(t): return f"{t[0]}:{t[1]:02d}"
def minutes(a, b): return (b[0] * 60 + b[1]) - (a[0] * 60 + a[1])

@fig
def breakfast():
    f = Fig("breakfast")
    clock(f, 0, 0, 7, 0, label="started 7:00")
    clock(f, 160, 0, 7, 15, label="finished 7:15")
    assert minutes((7, 0), (7, 15)) == 15
    f.label(P(80, 70), "the minute hand moved 3 numbers: 3 × 5 = 15 minutes", color=ANS, bold=True, size=12)
    return f

@fig
def quarter_half():
    f = Fig("quarter_half")
    clock(f, 0, 0, 8, 15, label="8:15 — quarter past 8")
    clock(f, 200, 0, 8, 30, label="8:30 — half past 8")
    return f

DAY = [("wakes up", 6), ("yoga", 7), ("goes to school", 8), ("comes home", 1), ("lunch", 2), ("plays", 4),
       ("studies", 5), ("goes to sleep", 9)]

@fig
def hetal_day():
    f = Fig("hetal_day")
    for k, (txt, h) in enumerate(DAY):
        cx, cy = (k % 4) * 180, -(k // 4) * 150
        clock(f, cx, cy, h, 0, r=44, label=f"{txt}: {h} o'clock")
    return f

PAIRS = [((2, 10), (2, 15)), ((4, 20), (4, 30)), ((6, 30), (6, 45)), ((9, 15), (9, 45)), ((11, 0), (11, 20)), ((3, 5), (4, 5))]
assert [minutes(a, b) for a, b in PAIRS] == [5, 10, 15, 30, 20, 60]

def pairs_fig(name, show):
    f = Fig(name)
    for k, (a, b) in enumerate(PAIRS):
        y = -k * 120
        clock(f, 0, y, *a, r=40); clock(f, 130, y, *b, r=40)
        f.label(P(-60, y), "abcdef"[k] + ")", anchor="end", bold=True, size=14)
        if show:
            f.label(P(200, y + 8), f"{hm(a)} → {hm(b)}", anchor="start", bold=True, size=13)
            f.label(P(200, y - 12), f"{minutes(a, b)} minutes", anchor="start", bold=True, size=13, color=ANS)
    return f

@fig
def pairs_q(): return pairs_fig("pairs_q", False)
@fig
def pairs_ans(): return pairs_fig("pairs_ans", True)

@fig
def analog_digital():
    f = Fig("analog_digital")
    clock(f, 0, 0, 8, 30, label="analog clock")
    box(f, 110, -24, 150, 48, fill="#263238")
    f.text(P(185, 0), "08:30", bold=True, size=26, color="#69f0ae")
    f.label(P(185, -66), "digital clock", bold=True, size=13)
    return f

@fig
def draw_hands_q():
    f = Fig("draw_hands_q")
    for k, t in enumerate(("8:15", "8:30")):
        clock(f, k * 160, 0, 0, 0, show=False, label=t)
    return f

# ---------------------------------------------------------------- ages on a time line
BIRTH = 2016

@fig
def age_line():
    f = Fig("age_line")
    W = 600; y0, y1 = 2016, 2030
    x = lambda y: (y - y0) / (y1 - y0) * W
    f.seg(P(-10, 0), P(W + 10, 0), w=2)
    for y in range(y0, y1 + 1):
        f.seg(P(x(y), -6), P(x(y), 6), w=1.4)
        f.text(P(x(y), -20), str(y), size=10, bold=y in (2016, 2024, 2026, 2030))
        f.text(P(x(y), 18), str(y - BIRTH), size=11, bold=True, color=GIVEN)
    f.label(P(-16, 18), "age", anchor="end", bold=True, size=12, color=GIVEN)
    f.label(P(-16, -20), "year", anchor="end", bold=True, size=12)
    for y in (2016, 2024, 2026, 2030):
        f.dot(P(x(y), 0), color=ASK)
    assert 2026 - BIRTH == 10 and 2030 - BIRTH == 14 and BIRTH + 8 == 2024
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
