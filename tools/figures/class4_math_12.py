"""Figures for class 4 maths Ch 12, Ticking Clocks and Turning Calendar. Every number in a picture is
checked by the script: calendars are laid out by Python's own calendar module (so each date sits under
its real weekday); the leap-year line marks exactly the years divisible by 4; the doctor's day is a
24-hour ring whose activity hours add up to 24; every clock face places its hands from the time it is
given (minute hand 6 degrees a minute, hour hand 30 degrees an hour plus half a degree a minute), and the
time-after pictures add the minutes and check the result; the hour-parts clocks shade 60, 30, 15 and 45
minutes; the 24-hour strip pairs every AM/PM hour with its 24-hour name."""
import os, sys, math, calendar
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, WHITE, NIGHT = "#fff59d", "#f8bbd0", "#cfd8dc", "#c5e1a5", "#bbdefb", "#ffcc80", "#ffffff", "#9fa8da"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def sector(f, c, r, a_from, a_to, fill, color=INK, step=3):
    """Filled wedge from compass angle a_from to a_to, going clockwise (angles in our maths sense)."""
    pts = [c]
    a = a_from
    while a > a_to:
        pts.append(along(c, a, r)); a -= step
    pts.append(along(c, a_to, r))
    f.poly(pts, fill=fill, color=color)

# ---------------------------------------------------------------- clock faces
def hand_angles(h, m):
    """Maths angles (0 = right, anticlockwise) of the hour and minute hands at h:m."""
    assert 0 <= m < 60
    return 90 - 30 * ((h % 12) + m / 60), 90 - 6 * m

def clock(f, c, h, m, r=48, caption=None, cap_color=INK, shade=None):
    if shade:
        sector(f, c, r - 2, 90, 90 - 6 * shade, YELLOW, color=YELLOW)
    f.circle(c, r, color=INK, w=2.2)
    for k in range(60):
        a = 90 - 6 * k
        f.seg(along(c, a, r - (7 if k % 5 == 0 else 3)), along(c, a, r), color=INK, w=1.6 if k % 5 == 0 else 0.8)
    for n in range(1, 13):
        f.label(add(along(c, 90 - 30 * n, r - 15), (0, -4)), str(n), size=10, bold=True)
    ha, ma = hand_angles(h, m)
    f.seg(c, along(c, ha, r * 0.5), color=INK, w=4)
    f.seg(c, along(c, ma, r * 0.8), color=GIVEN, w=2.4)
    f.dot(c)
    if caption:
        f.label(add(c, (0, -r - 18)), caption, bold=True, size=13, color=cap_color)

def hm(t):
    h, m = t.split(":"); return int(h), int(m)

def plus(t, mins):
    h, m = hm(t); tot = h * 60 + m + mins
    return f"{tot // 60}:{tot % 60:02d}"

# ---------------------------------------------------------------- 12.1 calendars
def month_grid(f, x0, y0, year, month, title, ring=(), cell=34):
    f.label(P(x0 + 3.5 * cell, y0 + 22), title, bold=True, size=14)
    days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    for i, d in enumerate(days):
        box(f, x0 + i * cell, y0, cell, -22, fill=PINK)
        f.label(P(x0 + i * cell + cell / 2, y0 - 16), d, size=10, bold=True)
    cal = calendar.Calendar(firstweekday=6)  # weeks start on Sunday
    weeks = cal.monthdayscalendar(year, month)
    for r, wk in enumerate(weeks):
        for i, d in enumerate(wk):
            x, y = x0 + i * cell, y0 - 22 - (r + 1) * 28
            box(f, x, y, cell, 28, fill=(YELLOW if d in ring else WHITE))
            if d:
                f.label(P(x + cell / 2, y + 9), str(d), size=12, bold=d in ring)
    return weeks

@fig
def feb_calendars():
    f = Fig("feb_calendars")
    w24 = month_grid(f, 0, 0, 2024, 2, "FEBRUARY 2024", ring=(29,))
    w25 = month_grid(f, 280, 0, 2025, 2, "FEBRUARY 2025")
    assert max(max(w) for w in w24) == 29 and max(max(w) for w in w25) == 28
    assert calendar.weekday(2024, 2, 1) == 3 and calendar.weekday(2025, 2, 1) == 5  # Thu, Sat
    return f

@fig
def july_2024():
    f = Fig("july_2024")
    mondays = (1, 8, 15, 22, 29)
    for d in mondays:
        assert calendar.weekday(2024, 7, d) == 0
    month_grid(f, 0, 0, 2024, 7, "JULY 2024", ring=mondays)
    return f

@fig
def same_date():
    """The 15th of July, August, September and October 2024, each under its weekday."""
    f = Fig("same_date")
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    rows = [("15 July", 7), ("15 August", 8), ("15 September", 9), ("15 October", 10)]
    days_in = {7: 31, 8: 31, 9: 30}
    prev = None
    for r, (lab, mo) in enumerate(rows):
        wd = calendar.weekday(2024, mo, 15)
        if prev is not None:
            assert (prev + days_in[mo - 1]) % 7 == wd
        y = -r * 40
        f.label(P(-10, y + 8), lab, anchor="end", bold=True, size=13)
        for i, n in enumerate(names):
            box(f, i * 46, y, 46, 30, fill=YELLOW if i == wd else WHITE)
            f.label(P(i * 46 + 23, y + 10), n, size=11, bold=i == wd)
        if prev is not None:
            f.label(P(7 * 46 + 12, y + 28), f"+{days_in[mo - 1] - 28} days on", anchor="start", color=ANS, size=12, bold=True)
        prev = wd
    return f

@fig
def leap_years():
    f = Fig("leap_years")
    years = list(range(2012, 2033))
    w = 40
    for i, y in enumerate(years):
        leap = calendar.isleap(y)
        assert leap == (y % 4 == 0)
        x = i * w
        box(f, x, 0, w - 2, 30, fill=YELLOW if leap else WHITE, color=ASK if leap else GREY)
        f.label(P(x + w / 2 - 1, 10), str(y), size=10, bold=leap, color=INK if leap else "#78909c")
        if leap and y + 4 <= years[-1]:
            f.label(P(x + 2 * w, 40), "+4 →", size=11, bold=True, color=ANS)
    f.label(P(4 * w + w / 2, -16), "Parv born", size=11, color=ASK, bold=True)
    f.label(P(12 * w + w / 2, -16), "8 years old", size=11, color=ASK, bold=True)
    assert years[4] == 2016 and years[12] == 2024
    return f

# ---------------------------------------------------------------- 12.2 a day of 24 hours
DAY = [(6, 8, "gets ready", ORANGE), (8, 9, "travel", GREEN), (9, 16, "at hospital", YELLOW),
       (16, 17, "travel", GREEN), (17, 18, "rest", BLUE), (18, 19, "cook", ORANGE),
       (19, 20, "kids", PINK), (20, 22, "dinner, TV", "#e1bee7"), (22, 30, "sleeps", NIGHT)]

@fig
def doctor_day():
    f = Fig("doctor_day")
    c, R = P(0, 0), 210
    total = 0
    for i, (a, b, lab, col) in enumerate(DAY):
        if i:
            assert a == DAY[i - 1][1]
        total += b - a
        # 24-hour ring: 6 AM at the top, 15 degrees an hour, clockwise
        sector(f, c, R, 90 - 15 * (a - 6), 90 - 15 * (b - 6), col)
        mid = 90 - 15 * ((a + b) / 2 - 6)
        rr = R * (0.6 if b - a > 2 else 0.8)
        f.label(add(along(c, mid, rr), (0, 2)), lab, size=10, bold=True)
        f.label(add(along(c, mid, rr), (0, -12)), f"{b - a} h", size=11, bold=True, color=ANS)
    assert total == 24 and DAY[0][0] == 6 and DAY[-1][1] == 30
    for hr in range(24):
        a = 90 - 15 * hr
        clock_hr = (hr + 6) % 24
        name = "12 noon" if clock_hr == 12 else "12 midnight" if clock_hr == 0 else f"{(clock_hr - 1) % 12 + 1} {'AM' if clock_hr < 12 else 'PM'}"
        f.seg(along(c, a, R), along(c, a, R + 7))
        f.label(add(along(c, a, R + 30), (0, -4)), name, size=10, bold=clock_hr in (0, 6, 12, 18))
    f.circle(c, R, color=INK, w=2)
    f.label(P(0, R + 56), "wakes up", bold=True, size=12, color=GIVEN)
    return f

@fig
def am_pm():
    f = Fig("am_pm")
    for i, (t, sky, cap, digital) in enumerate(((8, YELLOW, "8:00 AM — morning", "08:00"), (20, NIGHT, "8:00 PM — night", "20:00"))):
        x = i * 220
        box(f, x - 70, -70, 140, 140, fill=sky, color=GREY)
        clock(f, P(x, 0), t, 0, r=55)
        f.label(P(x, -90), cap, bold=True, size=13)
        box(f, x - 45, -150, 90, 36, fill="#263238")
        f.label(P(x, -138), digital, bold=True, size=18, color="#76ff03")
        assert int(digital[:2]) == t
    return f

@fig
def clock24_strip():
    f = Fig("clock24_strip")
    for hr in range(25):
        x = hr * 26
        f.seg(P(x, 0), P(x, 10 if hr % 3 == 0 else 6))
        if hr % 3 == 0:
            f.label(P(x, 18), f"{hr:02d}:00" if hr < 24 else "24:00", size=9, bold=True, color=GIVEN)
            ampm = "12 midnight" if hr in (0, 24) else "12 noon" if hr == 12 else f"{(hr - 1) % 12 + 1} {'AM' if hr < 12 else 'PM'}"
            assert hr in (0, 12, 24) or (hr % 12 == int(ampm.split()[0]) % 12)
            f.label(P(x, -16), ampm, size=9, bold=True, color=ASK)
    box(f, 0, -4, 12 * 26, 4, fill=YELLOW, color=YELLOW)
    box(f, 12 * 26, -4, 12 * 26, 4, fill=NIGHT, color=NIGHT)
    f.seg(P(0, 0), P(24 * 26, 0))
    f.label(P(6 * 26, -34), "AM: midnight to noon", bold=True, size=11)
    f.label(P(18 * 26, -34), "PM: noon to midnight (add 12)", bold=True, size=11)
    return f

# ---------------------------------------------------------------- 12.3 hours and minutes
def before_after(name, t0, mins, ampm):
    f = Fig(name)
    t1 = plus(t0, mins)
    h0, m0 = hm(t0); h1, m1 = hm(t1)
    assert (h1 * 60 + m1) - (h0 * 60 + m0) == mins
    clock(f, P(0, 0), h0, m0, caption=f"{t0} {ampm}")
    clock(f, P(230, 0), h1, m1, caption=f"{t1} {ampm}", cap_color=ANS)
    f.seg(P(65, 10), P(165, 10), color=ANS, w=2)
    f.seg(P(165, 10), P(156, 16), color=ANS, w=2); f.seg(P(165, 10), P(156, 4), color=ANS, w=2)
    f.label(P(115, 20), f"{mins} minutes later", size=12, bold=True, color=ANS)
    return f

@fig
def milk_trip(): return before_after("milk_trip", "8:20", 15, "AM")
@fig
def homework(): return before_after("homework", "10:20", 25, "AM")
@fig
def story(): return before_after("story", "4:15", 45, "PM")

AKIRA = [("leaves home", 0), ("reaches school", 15), ("assembly ends", 15), ("dance ends", 20), ("break ends", 10)]

@fig
def akira():
    f = Fig("akira")
    t = "8:00"
    total = 0
    for i, (lab, add_m) in enumerate(AKIRA):
        t = plus(t, add_m); total += add_m
        x = i * 130
        clock(f, P(x, 0), *hm(t), r=44, caption=f"{t} AM", cap_color=ANS if i else INK)
        f.label(P(x, -82), lab, size=11, bold=True)
        if i:
            f.seg(P(x - 84, 0), P(x - 46, 0), color=GIVEN, w=2)
            f.seg(P(x - 46, 0), P(x - 53, 5), color=GIVEN, w=2); f.seg(P(x - 46, 0), P(x - 53, -5), color=GIVEN, w=2)
            f.label(P(x - 65, 8), f"+{add_m}", size=11, bold=True, color=GIVEN)
    assert t == "9:00" and total == 60
    return f

@fig
def hour_parts():
    f = Fig("hour_parts")
    for i, (mins, lab) in enumerate(((60, "1 hour = 60 min"), (30, "half hour = 30 min"), (15, "quarter hour = 15 min"), (45, "three quarters = 45 min"))):
        assert mins * 4 % 60 == 0
        clock(f, P(i * 140, 0), 12 if mins == 60 else 0, mins % 60, r=50, shade=mins)
        f.label(P(i * 140, -70), lab, size=11, bold=True)
    return f

@fig
def minute_marks():
    """Clock with the minute value written outside each number: the minute hand on 7 means 35 minutes."""
    f = Fig("minute_marks")
    c = P(0, 0)
    clock(f, c, 5, 35, r=80)
    for n in range(12):
        f.label(add(along(c, 90 - 30 * n, 102), (0, -4)), str(5 * n if n else 0), size=11, bold=True, color=GIVEN)
    f.label(P(0, -120), "5:35: long hand on 7, and 7 × 5 = 35", size=12, bold=True)
    return f

CHECK = [("4:00", "12:04", "12:20", "04:00"), ("5:35", "07:07", "07:25", "05:35"), ("7:15", "03:07", "03:35", "07:15")]

@fig
def who_is_right():
    f = Fig("who_is_right")
    for i, (t, *reads) in enumerate(CHECK):
        h, m = hm(t)
        assert reads[2] == f"{h:02d}:{m:02d}"           # Rani reads every clock right
        clock(f, P(i * 150, 0), h, m, r=55)
        f.label(P(i * 150, -78), f"clock {i + 1}", bold=True, size=12)
    return f

@fig
def check_clocks():
    """Our own Check yourself clocks: read them."""
    f = Fig("check_clocks")
    for i, t in enumerate(("2:30", "9:45", "11:10", "6:05")):
        clock(f, P(i * 130, 0), *hm(t), r=50)
        f.label(P(i * 130, -70), "abcd"[i], bold=True, size=13)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
