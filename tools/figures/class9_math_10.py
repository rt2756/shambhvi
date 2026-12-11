"""Figures for class 9 maths Ch 10, How Quantities Combine: Understanding Data.
Every chart is drawn from the numbers in the notes' tables: bar lengths are computed from the data,
and the asserts check what the notes say about it (family totals 8425 / 7286 / 7040, electricity
totals 1000 and 2000 kWh and their percentage shares, both garden 'cases' giving the same 100% bars,
the cricket totals 194 / 292 and 234 / 149 / 103, each IUCN column adding to its printed total, the
play shares coming from the play counts, the triathlon totals, and Suvarna's six new averages)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PAL = ["#1e88e5", "#e53935", "#fbc02d", "#43a047", "#8e24aa", "#9e9e9e", "#8d1b1b", "#ec407a"]
GRID = "#cfd8dc"

def rect(f, x0, y0, x1, y1, fill):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color="#ffffff")

def legend(f, cats, colors, x, y, step=None, size=12):
    for i, c in enumerate(cats):
        xx = x + (step * i if step else sum(len(cc) * size * 0.58 + 34 for cc in cats[:i]))
        rect(f, xx, y - 6, xx + 12, y + 6, colors[i])
        f.label(P(xx + 17, y), c, anchor="start", size=size)

def hstack(f, rows, cats, colors, scale, ticks, tick_fmt=str, bar_h=26, gap=14, label_w=8, show=None, total_labels=False):
    """Horizontal stacked bars. rows: list of (name, values). scale: pixels per unit.
    show(value, row_total) -> text written inside a segment (or None)."""
    n = len(rows)
    top = 0
    for t in ticks:
        x = t * scale
        f.seg(P(x, top + 6), P(x, -n * (bar_h + gap) + gap - 6), color=GRID, w=1)
        f.label(P(x, -n * (bar_h + gap) + gap - 20), tick_fmt(t), size=11)
    for i, (name, vals) in enumerate(rows):
        y1 = -i * (bar_h + gap); y0 = y1 - bar_h
        f.label(P(-label_w, (y0 + y1) / 2), name, anchor="end", size=12, bold=True)
        x = 0
        tot = sum(vals)
        for k, v in enumerate(vals):
            if v <= 0: continue
            rect(f, x * scale, y0, (x + v) * scale, y1, colors[k])
            if show:
                s = show(v, tot)
                if s and v * scale > len(s) * 6.5 + 4:
                    f.label(P((x + v / 2) * scale, (y0 + y1) / 2), s, size=11, color="#ffffff" if colors[k] not in ("#fbc02d", "#9e9e9e") else "#263238", bold=True)
            x += v
        if total_labels:
            f.label(P(x * scale + 8, (y0 + y1) / 2), f"{tot:g}", anchor="start", size=12, bold=True)
    return -n * (bar_h + gap) + gap

def vstack(f, cols, cats, colors, scale, ticks, tick_fmt=str, col_w=40, gap=30, totals=None, show=None):
    """Vertical stacked columns. cols: list of (name, values)."""
    W = len(cols) * (col_w + gap)
    for t in ticks:
        y = t * scale
        f.seg(P(-6, y), P(W, y), color=GRID, w=1)
        f.label(P(-10, y), tick_fmt(t), anchor="end", size=11)
    for i, (name, vals) in enumerate(cols):
        x0 = gap / 2 + i * (col_w + gap); x1 = x0 + col_w
        y = 0
        for k, v in enumerate(vals):
            if v > 0:
                rect(f, x0, y * scale, x1, (y + v) * scale, colors[k])
                if show:
                    s = show(v, sum(vals))
                    if s and v * scale > 13:
                        f.label(P((x0 + x1) / 2, (y + v / 2) * scale), s, size=10, color="#ffffff" if colors[k] not in ("#fbc02d", "#9e9e9e") else "#263238", bold=True)
            y += v
        f.label(P((x0 + x1) / 2, -14), name, size=11, bold=True)
        if totals:
            f.label(P((x0 + x1) / 2, y * scale + 10), totals[i], size=11, bold=True)
    return W

def pct(v, tot): return f"{round(100 * v / tot)}%"

# ---------------------------------------------------------------- data from the notes' tables
FAM_CATS = ["Housing", "Food", "Education", "Transport", "Healthcare", "Recreation"]
FAM = {"Family A": [1940, 1700, 1280, 1200, 1770, 535],
       "Family B": [1750, 1546, 1500, 1280, 1210, 0],
       "Family C": [950, 1700, 1540, 1400, 1300, 150]}
assert [sum(v) for v in FAM.values()] == [8425, 7286, 7040]

@fig
def cluster_by_category():
    f = Fig("cluster_by_category"); s = 0.1; cw = 14
    cols3 = PAL[:3]
    for t in range(0, 2001, 500):
        f.seg(P(-6, t * s), P(6 * (3 * cw + 24), t * s), color=GRID, w=1); f.label(P(-10, t * s), f"{t}", anchor="end", size=11)
    for j, cat in enumerate(FAM_CATS):
        x0 = 12 + j * (3 * cw + 24)
        for i, (fam, vals) in enumerate(FAM.items()):
            rect(f, x0 + i * cw, 0, x0 + (i + 1) * cw, vals[j] * s, cols3[i])
        f.label(P(x0 + 1.5 * cw, -14), cat, size=11)
    legend(f, list(FAM), cols3, 20, 230)
    return f

@fig
def cluster_by_family():
    f = Fig("cluster_by_family"); s = 0.1; cw = 12
    for t in range(0, 2001, 500):
        f.seg(P(-6, t * s), P(3 * (6 * cw + 30), t * s), color=GRID, w=1); f.label(P(-10, t * s), f"{t}", anchor="end", size=11)
    for i, (fam, vals) in enumerate(FAM.items()):
        x0 = 15 + i * (6 * cw + 30)
        for j, v in enumerate(vals):
            if v: rect(f, x0 + j * cw, 0, x0 + (j + 1) * cw, v * s, PAL[j])
        f.label(P(x0 + 3 * cw, -14), fam, size=11, bold=True)
    legend(f, FAM_CATS[:3], PAL[:3], 0, 240); legend(f, FAM_CATS[3:], PAL[3:6], 0, 220)
    return f

@fig
def family_stacked():
    f = Fig("family_stacked")
    bottom = hstack(f, list(FAM.items()), FAM_CATS, PAL, 0.06, range(0, 9001, 1000), total_labels=True)
    legend(f, FAM_CATS, PAL, -60, bottom - 46, size=11)
    return f

@fig
def family_100():
    f = Fig("family_100")
    rows = [(k, [100 * x / sum(v) for x in v]) for k, v in FAM.items()]
    assert all(abs(sum(r[1]) - 100) < 1e-9 for r in rows)
    assert round(rows[1][1][4], 1) == 16.6 and round(rows[0][1][4], 1) == 21.0 and round(rows[2][1][4], 1) == 18.5
    bottom = hstack(f, rows, FAM_CATS, PAL, 5, range(0, 101, 25), tick_fmt=lambda t: f"{t}%", show=lambda v, t: f"{v:.0f}%")
    legend(f, FAM_CATS, PAL, -60, bottom - 46, size=11)
    return f

ELEC_CATS = ["Lighting", "Cooling", "Kitchen", "Other"]
ELEC = [("2005", [360, 300, 120, 220]), ("2025", [220, 800, 460, 520])]
assert [sum(v) for _, v in ELEC] == [1000, 2000]

@fig
def electricity():
    f = Fig("electricity")
    b = hstack(f, ELEC, ELEC_CATS, PAL[:4], 0.25, range(0, 2001, 500), total_labels=True, show=lambda v, t: f"{v}")
    legend(f, ELEC_CATS, PAL[:4], 0, b - 44)
    return f

@fig
def electricity_100():
    f = Fig("electricity_100")
    rows = [(n, [100 * x / sum(v) for x in v]) for n, v in ELEC]
    assert [round(x) for x in rows[0][1]] == [36, 30, 12, 22] and [round(x) for x in rows[1][1]] == [11, 40, 23, 26]
    b = hstack(f, rows, ELEC_CATS, PAL[:4], 5, range(0, 101, 25), tick_fmt=lambda t: f"{t}%", show=lambda v, t: f"{v:.0f}%")
    legend(f, ELEC_CATS, PAL[:4], 0, b - 44)
    return f

SEASONS = ["Summer", "Monsoon", "Winter"]
GARDEN_PCT = [("Fatima", [50, 30, 20]), ("Naveen", [40, 25, 35])]
CASE1 = [("Fatima", [105, 63, 42]), ("Naveen", [48, 30, 42])]
CASE2 = [("Fatima", [90, 54, 36]), ("Naveen", [96, 60, 84])]
for case in (CASE1, CASE2):
    for (n, cnt), (_, p) in zip(case, GARDEN_PCT):
        assert [100 * c / sum(cnt) for c in cnt] == p, (n, cnt)

@fig
def gardens_100():
    f = Fig("gardens_100")
    b = hstack(f, GARDEN_PCT, SEASONS, [PAL[2], PAL[3], PAL[0]], 5, range(0, 101, 25), tick_fmt=lambda t: f"{t}%", show=lambda v, t: f"{v}%")
    legend(f, SEASONS, [PAL[2], PAL[3], PAL[0]], 0, b - 44)
    return f

@fig
def gardens_cases():
    f = Fig("gardens_cases")
    cols = [PAL[2], PAL[3], PAL[0]]
    f.label(P(0, 30), "Case 1", anchor="start", bold=True, size=13)
    b = hstack(f, CASE1, SEASONS, cols, 2, range(0, 251, 50), show=lambda v, t: f"{v}", total_labels=True)
    # second chart drawn lower down in the same picture
    off = b - 90
    f.label(P(0, off + 30), "Case 2", anchor="start", bold=True, size=13)
    for i, (name, vals) in enumerate(CASE2):
        y1 = off - i * 40; y0 = y1 - 26
        f.label(P(-8, (y0 + y1) / 2), name, anchor="end", size=12, bold=True)
        x = 0
        for k, v in enumerate(vals):
            rect(f, x * 2, y0, (x + v) * 2, y1, cols[k]); f.label(P((x + v / 2) * 2, (y0 + y1) / 2), f"{v}", size=11, color="#ffffff" if k else "#263238", bold=True)
            x += v
        f.label(P(x * 2 + 8, (y0 + y1) / 2), f"{x}", anchor="start", size=12, bold=True)
    for t in range(0, 251, 50):
        f.seg(P(t * 2, off + 6), P(t * 2, off - 72), color=GRID, w=1); f.label(P(t * 2, off - 86), str(t), size=11)
    legend(f, SEASONS, cols, 0, off - 112)
    return f

DAY_CATS = ["Sleep", "Personal care", "Paid work", "Unpaid work & care", "Learning", "Leisure, social & travel"]
DAY_COLS = [PAL[3], "#ef6c00", PAL[4], PAL[7], "#546e7a", PAL[2]]
AVG_DAY = [34, 13, 10, 11, 5, 27]
AGES = [("Children 6-14", [38, 13, 0, 1, 22, 26]), ("Youth 15-24", [34, 13, 7, 9, 11, 26]),
        ("Adults 25-59", [32, 13, 14, 15, 0, 26]), ("Elderly 60+", [37, 14, 7, 9, 0, 33])]
assert sum(AVG_DAY) == 100 and all(sum(v) == 100 for _, v in AGES)

@fig
def day_by_age():
    f = Fig("day_by_age")
    W = vstack(f, [("Average", AVG_DAY)] + AGES, DAY_CATS, DAY_COLS, 3, range(0, 101, 25), tick_fmt=lambda t: f"{t}% = {24 * t // 100}h", col_w=62, gap=26, show=lambda v, t: f"{v}%")
    legend(f, DAY_CATS[:3], DAY_COLS[:3], 0, -40); legend(f, DAY_CATS[3:], DAY_COLS[3:], 0, -60)
    return f

IUCN_CATS = ["Mammals", "Reptiles", "Birds", "Insects", "Amphibians", "Molluscs", "Fish", "Others"]
IUCN = [("2007", [1100, 400, 1200, 650, 1800, 1000, 1200, 501]), ("2010", [1100, 600, 1250, 750, 1950, 1200, 1950, 818]),
        ("2013", [1100, 900, 1250, 850, 2000, 1900, 2200, 1012]), ("2016", [1100, 1150, 1450, 1250, 2100, 2000, 2500, 1080]),
        ("2019", [1150, 1450, 1450, 1700, 2300, 2200, 2700, 1284])]
assert [sum(v) for _, v in IUCN] == [7851, 9618, 11212, 12630, 14234]

@fig
def iucn():
    f = Fig("iucn")
    vstack(f, IUCN, IUCN_CATS, ["#283593", "#8d1b1b", "#1e88e5", "#43a047", "#fbc02d", "#ef6c00", "#4fc3f7", "#9e9e9e"], 0.02,
           range(0, 15001, 3000), tick_fmt=lambda t: f"{t:,}", col_w=46, gap=26, totals=[f"{sum(v):,}" for _, v in IUCN])
    cols = ["#283593", "#8d1b1b", "#1e88e5", "#43a047", "#fbc02d", "#ef6c00", "#4fc3f7", "#9e9e9e"]
    legend(f, IUCN_CATS[:4], cols[:4], 0, -38, step=90, size=11); legend(f, IUCN_CATS[4:], cols[4:], 0, -56, step=90, size=11)
    return f

CRICKET = {"Home": [62, 100, 32], "Overseas": [172, 49, 71]}
FORMATS = ["Test", "ODI", "T20"]

@fig
def cricket_place():
    f = Fig("cricket_place")
    assert [sum(v) for v in CRICKET.values()] == [194, 292]
    b = hstack(f, list(CRICKET.items()), FORMATS, PAL[:3], 1.4, range(0, 301, 50), show=lambda v, t: str(v), total_labels=True)
    legend(f, FORMATS, PAL[:3], 0, b - 44)
    return f

@fig
def cricket_format():
    f = Fig("cricket_format")
    rows = [(fm, [CRICKET["Home"][i], CRICKET["Overseas"][i]]) for i, fm in enumerate(FORMATS)]
    assert [sum(v) for _, v in rows] == [234, 149, 103]
    b = hstack(f, rows, ["Home", "Overseas"], [PAL[3], PAL[4]], 1.4, range(0, 301, 50), show=lambda v, t: str(v), total_labels=True)
    legend(f, ["Home", "Overseas"], [PAL[3], PAL[4]], 0, b - 44)
    return f

BODY = ["Lying down", "Sitting", "Standing/moving"]
WATCH = [("Pavani", [20, 3, 1]), ("Raghu", [7, 4, 13]), ("Zakir", [8, 6, 10]), ("Sahana", [8, 9, 7]), ("Julie", [8, 10, 6])]
assert all(sum(v) == 24 for _, v in WATCH)

@fig
def smartwatch_100():
    f = Fig("smartwatch_100")
    rows = [(n, [100 * x / 24 for x in v]) for n, v in WATCH]
    b = hstack(f, rows, BODY, [PAL[0], PAL[2], PAL[3]], 5, range(0, 101, 25), tick_fmt=lambda t: f"{t}%", show=lambda v, t: f"{v:.0f}%", bar_h=22, gap=10)
    legend(f, BODY, [PAL[0], PAL[2], PAL[3]], 0, b - 44)
    return f

@fig
def gold_line():
    """Suvarna's average price per gram (in thousands of rupees) after each purchase, from 15 at 1 g."""
    f = Fig("gold_line"); s = 22
    buys = {"i": (1, 30), "ii": (2, 30), "iii": (1, 10), "iv": (10, 10), "v": (0.5, 30), "vi": (0.5, 15)}
    new = {k: (15 * 1 + g * p) / (1 + g) for k, (g, p) in buys.items()}
    assert new == {"i": 22.5, "ii": 25.0, "iii": 12.5, "iv": 115 / 11, "v": 20.0, "vi": 15.0}
    f.seg(P(0, 0), P(30 * s, 0), w=2)
    for t in range(0, 31, 5):
        f.seg(P(t * s, -5), P(t * s, 5), w=1.6); f.label(P(t * s, -18), str(t), size=12)
    f.dot(P(15 * s, 0), color=ASK); f.label(P(15 * s, 18), "O", bold=True, color=ASK)
    for k, v in new.items():
        if k == "vi": continue
        h = {"i": 40, "ii": 64, "iii": 40, "iv": 64, "v": 88}[k]
        f.seg(P(v * s, 0), P(v * s, h - 10), color=ANS, w=1.4, dash="3 3")
        f.dot(P(v * s, 0), color=ANS)
        f.label(P(v * s, h), f"({k}) {round(v, 2):g}", size=12, color=ANS, bold=True)
    f.seg(P(15 * s, 22), P(15 * s, 102), color=ANS, w=1.4, dash="3 3")
    f.label(P(15 * s, 112), "(vi) stays 15", size=12, color=ANS, bold=True)
    f.label(P(15 * s, -40), "average price per gram, in thousands of rupees", size=12)
    return f

SPACE = [(1965, 500, 100), (1970, 1600, 300), (1975, 2700, 500), (1980, 4000, 800), (1985, 5800, 1100),
         (1990, 7300, 1500), (1995, 8600, 1900), (2000, 9600, 2200), (2005, 10400, 2500), (2010, 14800, 2800),
         (2015, 16200, 3300), (2020, 18700, 4500), (2025, 33000, 17000)]

@fig
def space_objects():
    f = Fig("space_objects")
    cols = [(str(y), [p, t - p]) for y, t, p in SPACE]
    assert all(t > p for _, t, p in SPACE)
    vstack(f, cols, ["Payload", "Other"], ["#9ccc65", "#26a69a"], 0.008, range(0, 35001, 5000), tick_fmt=lambda t: f"{t:,}", col_w=26, gap=12)
    legend(f, ["Payload objects (satellites, spacecraft)", "Other objects (debris, rocket stages)"], ["#9ccc65", "#26a69a"], 0, -40, step=250, size=11)
    return f

STARS = ["5 stars", "4 stars", "3 stars", "2 stars", "1 star"]
PLAYS = [("Play A", [60, 90, 30, 5, 25]), ("Play B", [220, 441, 132, 32, 100]), ("Play C", [150, 50, 15, 40, 125])]
STAR_COLS = [PAL[0], PAL[1], PAL[2], PAL[3], PAL[5]]
assert [sum(v) for _, v in PLAYS] == [210, 925, 380]

@fig
def plays_share():
    f = Fig("plays_share")
    rows = [(n, [100 * x / sum(v) for x in v]) for n, v in PLAYS]
    assert [round(r[1][0]) for r in rows] == [29, 24, 39] and [round(r[1][4]) for r in rows] == [12, 11, 33]
    b = hstack(f, rows, STARS, STAR_COLS, 5, range(0, 101, 25), tick_fmt=lambda t: f"{t}%", show=lambda v, t: f"{v:.0f}%")
    legend(f, STARS, STAR_COLS, 0, b - 44, size=11)
    return f

@fig
def plays_count():
    f = Fig("plays_count")
    b = hstack(f, PLAYS, STARS, STAR_COLS, 0.5, range(0, 1001, 250), show=lambda v, t: str(v), total_labels=True)
    legend(f, STARS, STAR_COLS, 0, b - 44, size=11)
    return f

TRI = [("Athlete 1", [68, 300, 195]), ("Athlete 2", [65, 310, 215]), ("Athlete 3", [82, 355, 230])]

@fig
def triathlon():
    f = Fig("triathlon")
    assert [sum(v) for _, v in TRI] == [563, 590, 667]   # 9 h 23 min, 9 h 50 min, 11 h 7 min
    b = hstack(f, TRI, ["Swim", "Cycle", "Run"], [PAL[0], PAL[2], PAL[1]], 0.75, range(0, 721, 120), tick_fmt=lambda t: f"{t // 60}h", show=lambda v, t: f"{v // 60}:{v % 60:02d}")
    legend(f, ["Swim", "Cycle", "Run"], [PAL[0], PAL[2], PAL[1]], 0, b - 44)
    return f

DIS_CATS = ["Seeing", "Hearing", "Speech", "Movement", "Intellectual", "Mental illness", "Any other", "Multiple"]
DIS = [("0-19", [18, 20, 9, 13, 8, 2, 21, 9]), ("20-39", [15, 18, 9, 22, 7, 3, 20, 6]),
       ("40-59", [19, 18, 8, 23, 5, 4, 17, 6]), ("60+", [25, 19, 4, 25, 2, 2, 11, 12])]
assert all(sum(v) == 100 for _, v in DIS)

@fig
def disability():
    f = Fig("disability")
    b = hstack(f, DIS, DIS_CATS, PAL, 5.5, range(0, 101, 20), tick_fmt=lambda t: f"{t}%", show=lambda v, t: f"{v}", bar_h=24, gap=10)
    legend(f, DIS_CATS[:4], PAL[:4], 0, b - 44, step=120, size=11); legend(f, DIS_CATS[4:], PAL[4:], 0, b - 64, step=120, size=11)
    return f

@fig
def mix_line():
    """Weighted mean of 10% and 20%: equal amounts land in the middle; 500 mL vs 200 mL lands nearer 10%."""
    f = Fig("mix_line"); s = 30
    f.seg(P(10 * s, 0), P(20 * s, 0), w=2.4)
    for v in (10, 15, 20):
        f.seg(P(v * s, -6), P(v * s, 6), w=1.8); f.label(P(v * s, -20), f"{v}%", size=12)
    m = (500 * 10 + 200 * 20) / 700
    assert abs(m - 90 / 7) < 1e-12 and abs((m - 10) / (20 - m) - 200 / 500) < 1e-12
    f.dot(P(15 * s, 0), color=PAL[0]); f.label(P(15 * s, 22), "equal amounts: 15%", size=12, color=PAL[0], bold=True)
    f.dot(P(m * s, 0), color=ANS); f.label(P(m * s, -44), f"500 mL + 200 mL: {m:.1f}%", size=12, color=ANS, bold=True)
    f.seg(P(m * s, -8), P(m * s, -32), color=ANS, w=1.4, dash="3 3")
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
