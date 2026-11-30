"""Figures for class 5 maths Ch 12, Racing Seconds (time). Clock hands are placed from the time
(hour hand moves with the minutes, the seconds hand 6 degrees per second) and every "took __ seconds"
is recomputed from the two seconds-hand positions; time lines put each mark at its minute and add
up the hops; the 24-hour dial pairs each hour with hour + 12."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class5_math_5 import double_line

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def hand(f, c, a, L, color, w):
    f.seg(c, along(c, a, L), color=color, w=w)

def clock(f, c, h=None, m=None, s=None, R=50, label=None, sec_color=ASK, nums=True):
    f.circle(c, R, color=INK, w=2.2)
    for k in range(60):
        a = 90 - 6 * k
        f.seg(along(c, a, R - (7 if k % 5 == 0 else 3)), along(c, a, R), w=1.4 if k % 5 == 0 else 0.7)
    if nums:
        for k in range(1, 13): f.text(along(c, 90 - 30 * k, R - 15), str(k), size=9)
    if h is not None:
        hand(f, c, 90 - 30 * ((h % 12) + m / 60), R * 0.5, INK, 3.4)
        hand(f, c, 90 - 6 * m, R * 0.75, GIVEN, 2.4)
    if s is not None:
        hand(f, c, 90 - 6 * s, R * 0.88, sec_color, 1.6)
    f.dot(c)
    if label: f.label(P(c[0], c[1] - R - 16), label, size=11, bold=True)

@fig
def yoga():
    f = Fig("yoga")
    clock(f, P(0, 0), 6, 0, label="starts: 6:00 a.m.")
    clock(f, P(160, 0), 6, 45, label="finishes: 6:45 a.m.")
    assert (6 * 60 + 45) - 6 * 60 == 45
    return f

# ---------------------------------------------------------------- seconds clocks
READ = [(45, 0, "Rani: out of bed"), (0, 25, "Raghav: room to kitchen"), (15, 30, "Ritu: picks up paper"), (0, 30, "Raghu: washes spoon and plate")]
def seconds_pairs(name, pairs, show, draw_end=True):
    f = Fig(name)
    for k, (s0, s1, lab) in enumerate(pairs):
        y = -k * 130
        took = (s1 - s0) % 60 or 60
        clock(f, P(0, y), s=s0, label="start")
        clock(f, P(150, y), s=s1 if (draw_end or show) else None, label="end")
        f.label(P(230, y + 10), lab, anchor="start", size=11, bold=True)
        if show: f.label(P(230, y - 10), f"took {took} seconds", anchor="start", size=12, bold=True, color=ANS)
    return f

@fig
def secs_q(): return seconds_pairs("secs_q", READ, False)

@fig
def secs_ans():
    f = seconds_pairs("secs_ans", READ, True)
    assert [((b - a) % 60 or 60) for a, b, _ in READ] == [15, 25, 15, 30]
    return f

DRAW = [(45, 20, "Raghu: 20 seconds"), (15, 30, "Rani: 30 seconds"), (35, 60, "Raghav: 60 seconds"), (0, 40, "Ritu: 40 seconds")]
@fig
def draw_q():
    return seconds_pairs("draw_q", [(s, (s + d) % 60, lab) for s, d, lab in DRAW], False, draw_end=False)

@fig
def draw_ans():
    pairs = [(s, (s + d) % 60, lab) for s, d, lab in DRAW]
    f = seconds_pairs("draw_ans", pairs, True)
    assert [((b - a) % 60 or 60) for a, b, _ in pairs] == [20, 30, 60, 40]
    return f

# ---------------------------------------------------------------- stopwatches
@fig
def race():
    f = Fig("race")
    data = [("Akira", 1, 56), ("Sunita", 1, 55), ("Mary", 1, 57)]
    order = sorted(data, key=lambda d: d[1] * 60 + d[2])
    assert order[0][0] == "Sunita" and order[0][1] * 60 + order[0][2] == 115
    for k, (name, mi, se) in enumerate(data):
        x = k * 150
        box(f, x, 0, 120, 50, fill="#37474f")
        f.text(P(x + 60, 25), f"{mi:02d}:{se:02d}", size=20, bold=True, color="#c6ff00")
        f.label(P(x + 60, -14), name, size=12, bold=True)
        f.label(P(x + 60, 64), f"place {order.index((name, mi, se)) + 1}", size=12, bold=True, color=ANS)
    f.label(P(210, -36), "min:sec  (1 min 55 s is the shortest time, so Sunita won)", size=11, color=HELP)
    return f

# ---------------------------------------------------------------- 24-hour dial
@fig
def dial24():
    f = Fig("dial24")
    c = P(0, 0); R = 90
    f.circle(c, R, color=INK, w=2.2); f.circle(c, R - 34, color=HELP, w=1)
    for k in range(1, 13):
        a = 90 - 30 * k
        f.text(along(c, a, R - 16), str(k), size=12, bold=True)
        f.text(along(c, a, R - 48), "00 / 12" if k == 12 else str(k + 12), size=10, color=GIVEN, bold=True)
    f.label(P(0, -R - 18), "outer: a.m./p.m. hours · inner: 24-hour clock afternoon hours", size=11, color=HELP)
    f.label(P(0, -R - 34), "(12 midnight = 00:00 hours, 12 noon = 12:00 hours)", size=11, color=HELP)
    return f

# ---------------------------------------------------------------- time lines
def timeline(name, start, hops, label):
    """start in minutes after midnight; hops = list of (minutes, text). Hop widths follow the minutes,
    but no hop is narrower than 110 so its label fits."""
    f = Fig(name)
    total = sum(h for h, _ in hops)
    widths = [max(110, 520 * h / total) for h, _ in hops]
    def hm(t):
        t %= 24 * 60
        h, m = divmod(t, 60)
        return f"{(h - 1) % 12 + 1}:{m:02d} {'a.m.' if h < 12 else 'p.m.'}"
    W = sum(widths)
    f.seg(P(-6, 0), P(W + 6, 0), w=2)
    x = 0; t = start
    f.seg(P(0, -6), P(0, 6), w=2); f.label(P(0, -20), hm(t), size=11, bold=True)
    for (mins, txt), w in zip(hops, widths):
        x2 = x + w; t += mins
        hgt = 34
        pts = [P(x + (x2 - x) * i / 20, 2 + hgt * 4 * (i / 20) * (1 - i / 20)) for i in range(21)]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=GIVEN, w=1.6)
        f.label(P((x + x2) / 2, hgt + 14), txt, size=11, bold=True, color=GIVEN)
        f.seg(P(x2, -6), P(x2, 6), w=2); f.label(P(x2, -20), hm(t), size=11, bold=True)
        x = x2
    f.label(P(W / 2, -44), label, size=12, bold=True, color=ANS)
    return f, t

@fig
def tl_jyoti():
    f, t = timeline("tl_jyoti", 18 * 60 + 15, [(45, "+ 45 min"), (60, "+ 1 hour")], "6:15 p.m. + 1 h 45 min = 8:00 p.m.")
    assert t == 20 * 60
    return f

@fig
def tl_night():
    f, t = timeline("tl_night", 20 * 60 + 35, [(25, "+ 25 min"), (8 * 60, "+ 8 hours")], "8:35 p.m. + 8 h 25 min = 5:00 a.m. the next morning")
    assert t % (24 * 60) == 5 * 60
    return f

@fig
def tl_elapsed():
    f, t = timeline("tl_elapsed", 9 * 60 + 15, [(45, "45 min"), (60, "1 hour"), (30, "30 min")], "9:15 a.m. to 11:30 a.m. = 2 h 15 min")
    assert t == 11 * 60 + 30
    return f

@fig
def hr_line():
    f = Fig("hr_line")
    double_line(f, [1, 2, 4, 7, 8, 9, 11, 12], [60, 120, 240, 420, 480, 540, 660, 720], 60, "hr", "min", blanks=(1, 2, 3, 4, 5, 6, 7))
    return f

@fig
def min_line():
    f = Fig("min_line")
    double_line(f, [1, 2, 5, 10, 15, 20, 25], [60, 120, 300, 600, 900, 1200, 1500], 60, "min", "sec", blanks=(1, 2, 3, 4, 5, 6))
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
