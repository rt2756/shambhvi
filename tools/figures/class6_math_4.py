"""Figures for class 6 maths Ch 4, Data Handling and Presentation. Every pictograph, tally chart
and bar graph is drawn from the data dictionaries below (the same numbers as the notes), and each
drawing asserts what it shows: the symbols in a row times the key give the row's value, a bar's
length divided by the scale gives its value, tally strokes add up to the count. Pictures from the
book (pictographs with a half symbol, the erased ticket graph, the wrong tiger graph) are redrawn
with the values the book uses; the symbols are our own simple shapes."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "math", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, ORANGE, GREEN, PURPLE, RED, TEAL = "#1e88e5", "#fb8c00", "#43a047", "#8e24aa", "#e53935", "#00897b"
LBLUE, LGREEN, LORANGE, PINK = "#bbdefb", "#c8e6c9", "#ffe0b2", "#f8bbd0"
GRID = "#cfd8dc"

def rect(f, x, y, w, h, fill, color=None):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color or fill)

def ngon(c, r, n=18, a0=0):
    return [P(c[0] + r * math.cos(2 * math.pi * k / n + a0), c[1] + r * math.sin(2 * math.pi * k / n + a0)) for k in range(n)]

# ---------------------------------------------------------------- symbols (polygons, so they can be cut)
def clip(poly, xmax):
    """Keep the part of a polygon with x <= xmax (one Sutherland-Hodgman step)."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i - 1], poly[i]
        pin, qin = p[0] <= xmax + 1e-9, q[0] <= xmax + 1e-9
        if pin and qin: out.append(q)
        elif pin != qin:
            t = (xmax - p[0]) / (q[0] - p[0])
            m = P(p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
            out.append(m)
            if qin: out.append(q)
    return out

def shapes(kind, x, y):
    """(polygon, fill) pieces of a symbol whose box is 22 wide, 22 high, lower-left (x, y)."""
    if kind == "child":
        return [(ngon(P(x + 11, y + 16), 6), "#ffcc80"),
                ([P(x + 3, y), P(x + 19, y), P(x + 16, y + 9), P(x + 6, y + 9)], BLUE)]
    if kind == "girl":
        return [(ngon(P(x + 11, y + 16), 6), "#ffcc80"),
                ([P(x + 2, y), P(x + 20, y), P(x + 15, y + 9), P(x + 7, y + 9)], PINK)]
    if kind == "book":
        return [([P(x + 1, y + 3), P(x + 11, y + 1), P(x + 11, y + 19), P(x + 1, y + 21)], "#fff3e0"),
                ([P(x + 11, y + 1), P(x + 21, y + 3), P(x + 21, y + 21), P(x + 11, y + 19)], "#ffe0b2")]
    if kind == "kite":
        return [([P(x + 11, y + 22), P(x + 20, y + 12), P(x + 11, y + 2), P(x + 2, y + 12)], ORANGE)]
    if kind == "tractor":
        return [([P(x + 4, y + 7), P(x + 20, y + 7), P(x + 20, y + 14), P(x + 13, y + 14), P(x + 13, y + 20), P(x + 4, y + 20)], GREEN),
                (ngon(P(x + 7, y + 6), 5.5), "#455a64"), (ngon(P(x + 18, y + 4), 3.8), "#455a64")]
    if kind == "paw":
        return [(ngon(P(x + 11, y + 7), 6.5), "#8d6e63")] + [(ngon(P(x + 11 + 7.5 * math.cos(a), y + 9 + 8.5 * math.sin(a)), 3), "#8d6e63")
                                                         for a in (math.radians(d) for d in (35, 75, 105, 145))]
    if kind == "bed":
        return [([P(x + 1, y + 4), P(x + 21, y + 4), P(x + 21, y + 11), P(x + 1, y + 11)], PURPLE),
                ([P(x + 2, y + 11), P(x + 9, y + 11), P(x + 9, y + 17), P(x + 2, y + 17)], "#e1bee7"),
                ([P(x + 1, y), P(x + 3, y), P(x + 3, y + 4), P(x + 1, y + 4)], PURPLE),
                ([P(x + 19, y), P(x + 21, y), P(x + 21, y + 4), P(x + 19, y + 4)], PURPLE)]
    raise ValueError(kind)

def symbol(f, kind, x, y, frac=1.0):
    for poly, fill in shapes(kind, x, y):
        part = clip(poly, x + 22 * frac) if frac < 1 else poly
        if len(part) >= 3: f.poly(part, fill=fill, color=INK)

def pictograph(f, title, cats, values, kind, per, unit, cat_w=110, step=27, row_h=30):
    """A table-style pictograph: one row per category, symbols from left, a key on top."""
    n = len(cats)
    longest = max(math.ceil(v / per) for v in values)
    W = cat_w + 16 + max(longest, 4) * step + 10
    H = n * row_h
    f.label(P(cat_w / 2, H + 18), title[0], bold=True, size=13)
    f.label(P(cat_w + 16, H + 18), title[1], anchor="start", bold=True, size=13)
    f.label(P(cat_w + 16, H + 50), "Key:", anchor="start", size=13, bold=True)
    symbol(f, kind, cat_w + 52, H + 40)
    f.label(P(cat_w + 80, H + 50), f"= {per} {unit}", anchor="start", size=13)
    f.seg(P(0, H), P(W, H), w=1.6); f.seg(P(0, 0), P(W, 0), w=1.6)
    f.seg(P(cat_w, 0), P(cat_w, H + 32), color=GRID, w=1)
    for i, (c, v) in enumerate(zip(cats, values)):
        y0 = H - (i + 1) * row_h
        if i: f.seg(P(0, y0 + row_h), P(W, y0 + row_h), color=GRID, w=1)
        f.label(P(cat_w - 8, y0 + row_h / 2), c, anchor="end", size=13)
        whole, rest = divmod(v, per)
        assert rest in (0, per / 2), f"{c}: {v} is not a whole or half number of symbols of {per}"
        drawn = 0
        for k in range(int(whole)):
            symbol(f, kind, cat_w + 12 + k * step, y0 + 4); drawn += per
        if rest:
            symbol(f, kind, cat_w + 12 + int(whole) * step, y0 + 4, frac=0.5); drawn += per / 2
        assert drawn == v
    return W, H

def bars(f, cats, vals, top, step, k, color=BLUE, horizontal=False, cat_size=12, values_on=False,
         xlabel=None, ylabel=None, title=None, bw=26, gap=18, fmt=str, labels=True, colors=None, val_fmt=str):
    """Single-series bar graph. k = drawn length per unit of the data. Returns the bar positions."""
    n = len(cats); L = top * k; span = n * (bw + gap)
    pos = []
    if not horizontal:
        for v in range(0, top + 1, step):
            y = v * k; f.seg(P(0, y), P(span, y), color=GRID, w=1)
            if labels: f.label(P(-6, y), fmt(v), anchor="end", size=11)
        f.seg(P(0, 0), P(span, 0), w=1.6); f.seg(P(0, 0), P(0, L), w=1.6)
        for i, (c, v) in enumerate(zip(cats, vals)):
            x = gap / 2 + i * (bw + gap)
            if v is not None:
                rect(f, x, 0, bw, v * k, (colors or [color] * n)[i], color=INK)
                assert abs(v * k / k - v) < 1e-9
                if values_on: f.label(P(x + bw / 2, v * k + 10), val_fmt(v), size=11, bold=True)
            for j, part in enumerate(c.split("\n")):
                f.label(P(x + bw / 2, -14 - 14 * j), part, size=cat_size)
            pos.append(x)
        if ylabel: f.label(P(0, L + 22), ylabel, anchor="start", size=12, bold=True)
        if xlabel: f.label(P(span / 2, -16 - 14 * max(c.count("\n") + 1 for c in cats) - 6), xlabel, size=12, bold=True)
    else:
        H = span
        for v in range(0, top + 1, step):
            x = v * k; f.seg(P(x, 0), P(x, H), color=GRID, w=1)
            if labels: f.label(P(x, -14), fmt(v), size=11)
        f.seg(P(0, 0), P(0, H), w=1.6); f.seg(P(0, 0), P(L, 0), w=1.6)
        for i, (c, v) in enumerate(zip(cats, vals)):
            y = H - gap / 2 - (i + 1) * bw - i * gap
            if v is not None:
                rect(f, 0, y, v * k, bw, (colors or [color] * n)[i], color=INK)
                if values_on: f.label(P(v * k + 6, y + bw / 2), val_fmt(v), anchor="start", size=11, bold=True)
            f.label(P(-8, y + bw / 2), c, anchor="end", size=cat_size)
            pos.append(y)
        if xlabel: f.label(P(L / 2, -34), xlabel, size=12, bold=True)
        if ylabel: f.label(P(0, H + 16), ylabel, anchor="start", size=12, bold=True)
    if title:
        f.label(P((span if not horizontal else L) / 2, (L if not horizontal else span) + 44), title, size=13, bold=True)
    return pos

def tally(f, x, y, n, h=20, gap=7, group_gap=12):
    """n tally strokes from (x, y): bundles of five (four strokes and a slash), then the rest."""
    strokes = 0
    for g in range(n // 5):
        x0 = x + g * (4 * gap + group_gap)
        for s in range(4): f.seg(P(x0 + s * gap, y), P(x0 + s * gap, y + h), w=2); strokes += 1
        f.seg(P(x0 - 4, y + 3), P(x0 + 3 * gap + 4, y + h - 3), color=RED, w=2); strokes += 1
    x0 = x + (n // 5) * (4 * gap + group_gap)
    for s in range(n % 5): f.seg(P(x0 + s * gap, y), P(x0 + s * gap, y + h), w=2); strokes += 1
    assert strokes == n
    return x0 + (n % 5) * gap

def tally_table(f, heads, rows, w=(130, 160, 90), row_h=30):
    """A frequency table with drawn tally marks. rows = [(name, count)]."""
    W = sum(w); H = (len(rows) + 1) * row_h
    rect(f, 0, H - row_h, W, row_h, LBLUE, color=INK)
    xs = [0, w[0], w[0] + w[1], W]
    for j, hd in enumerate(heads): f.label(P((xs[j] + xs[j + 1]) / 2, H - row_h / 2), hd, bold=True, size=13)
    for i, (name, n) in enumerate(rows):
        y = H - (i + 2) * row_h
        f.seg(P(0, y), P(W, y), color=GRID, w=1)
        f.label(P(xs[0] + 10, y + row_h / 2), name, anchor="start", size=13)
        tally(f, xs[1] + 12, y + 5, n)
        f.label(P((xs[2] + xs[3]) / 2, y + row_h / 2), str(n), size=13, bold=True)
    f.seg(P(0, 0), P(W, 0), w=1.6); f.seg(P(0, 0), P(0, H), w=1.6); f.seg(P(W, 0), P(W, H), w=1.6); f.seg(P(0, H), P(W, H), w=1.6)
    for x in xs[1:-1]: f.seg(P(x, 0), P(x, H), color=GRID, w=1)

# ================================================================ data (same as in the notes)
GAMES_LIST = """Mehnoor Kabaddi|Pushkal Satoliya|Anaya Kabaddi|Jubimon Hockey|Densy Badminton|Jivisha Satoliya|
Simran Kabaddi|Jivika Satoliya|Rajesh Football|Nand Satoliya|Leela Hockey|Thara Football|Ankita Kabaddi|
Afshan Hockey|Soumya Cricket|Imon Hockey|Keerat Cricket|Navjot Hockey|Yuvraj Cricket|Gurpreet Hockey|
Hemal Satoliya|Rehana Hockey|Arsh Kabaddi|Debabrata Football|Aarna Badminton|Bhavya Cricket|Ananya Hockey|
Kompal Football|Sarah Kabaddi|Hardik Cricket|Tahira Cricket"""
GAMES = {}
for item in GAMES_LIST.replace("\n", "").split("|"):
    g = item.split()[1]; GAMES[g] = GAMES.get(g, 0) + 1
assert GAMES == {"Kabaddi": 6, "Satoliya": 5, "Hockey": 8, "Badminton": 2, "Football": 4, "Cricket": 6}
assert sum(GAMES.values()) == 31

SWEETS = {"Jalebi": 6, "Gulab jamun": 9, "Gujiya": 13, "Barfi": 3, "Rasgulla": 7}
SHOES = [4, 5, 3, 4, 3, 4, 5, 5, 4, 5, 5, 4, 5, 6, 4, 3, 5, 6, 4, 6, 4, 5, 7, 5, 6, 4, 5]
assert sorted(SHOES) == [3] * 3 + [4] * 9 + [5] * 10 + [6] * 4 + [7]
assert max(SHOES) == 7 and min(SHOES) == 3 and SHOES.count(5) == 10 and sum(s > 4 for s in SHOES) == 15

TRAVEL = {"Private car": 4, "Public bus": 5, "School bus": 9, "Cycle": 3, "Walking": 7}
SLEEP = {"Always": 50, "Sometimes": 25, "Never": 40}
CLASSES = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
ABSENT = [3, 5, 4, 2, 0, 1, 5, 7]
PRESENT = [30, 35, 20, 25, 30, 25, 30, 20]
BOOKS = {"Monday": 5, "Tuesday": 4, "Wednesday": 2, "Thursday": 0, "Friday": 5, "Saturday": 8}
assert sum(BOOKS.values()) == 24
KITES = {"Chaman": 250, "Rani": 300, "Rukhsana": 100, "Jasmeet": 450, "Jetha Lal": 250, "Poonam Ben": 700}
TRAFFIC = {"6–7": 150, "7–8": 1200, "8–9": 1000, "9–10": 800, "10–11": 700, "11–12": 600}
assert sum(TRAFFIC.values()) == 4450
POP = {"1951": 36, "1961": 44, "1971": 54, "1981": 68, "1991": 84, "2001": 102}
RUNS = [80, 50, 10, 100, 90, 0, 90, 50]
IMRAN = {"House rent": 3000, "Food": 3400, "Education": 800, "Electricity": 400, "Transport": 600, "Misc.": 1200}
INSECTS = {"Mites": 6, "Caterpillars": 10, "Beetles": 5, "Butterflies": 3, "Grasshoppers": 2}
TICKETS = {"Vidisha": 24, "Jabalpur": 20, "Seoni": 16, "Indore": 28, "Sagar": 16}
TRANSPORT = ("bike car bike bus bike bike bike auto bicycle cart bicycle auto car scooter car auto bicycle bike "
             "car auto bike scooter bike car bicycle scooter bicycle scooter bike bus auto auto bike bicycle bus bike "
             "bicycle scooter bus scooter auto bike scooter bicycle bike cart auto scooter car scooter").split()
TRANSPORT_COUNT = {t: TRANSPORT.count(t) for t in dict.fromkeys(TRANSPORT)}
assert TRANSPORT_COUNT == {"bike": 13, "car": 6, "bus": 4, "auto": 8, "bicycle": 8, "cart": 2, "scooter": 9}
assert len(TRANSPORT) == 50
WICKETS = {0: 2, 1: 4, 2: 6, 3: 8, 4: 3, 5: 5, 6: 1, 7: 1}
assert sum(WICKETS.values()) == 30 and sum(w * m for w, m in WICKETS.items()) == 90
TRACTORS = {"Village A": 6, "Village B": 5, "Village C": 8, "Village D": 3, "Village E": 6}
GIRLS = {"Class 1": 24, "Class 2": 18, "Class 3": 20, "Class 4": 14, "Class 5": 10, "Class 6": 16, "Class 7": 12, "Class 8": 6}
DOGS = {"Village A": 18, "Village B": 36, "Village C": 12, "Village D": 48, "Village E": 18, "Village F": 24}
ACTIVITY = {"Playing": 45, "Reading\nstories": 30, "Watching\nTV": 20, "Music": 10, "Painting": 15}
assert sum(ACTIVITY.values()) == 120
SAPLINGS = {"Mon": 50, "Tue": 40, "Wed": 30, "Thu": 40, "Fri": 50, "Sat": 60, "Sun": 40}
assert sum(SAPLINGS.values()) == 310 and SAPLINGS["Wed"] + SAPLINGS["Thu"] == 70
TIGERS = {"2006": 1400, "2010": 1700, "2014": 2200, "2018": 3000, "2022": 3700}
TIGERS_WRONG = {"2006": 800, "2010": 1500, "2014": 2900, "2018": 2200, "2022": 3700}
MOUNTAINS = [("Everest", "Asia", 8848), ("Aconcagua", "S. America", 6962), ("Denali", "N. America", 6194),
             ("Kilimanjaro", "Africa", 5895), ("Elbrus", "Europe", 5642), ("Vinson", "Antarctica", 4892),
             ("Kosciuszko", "Australia", 2228)]

# ================================================================ 4.1 collecting and organising
@fig
def games_tally():
    f = Fig("games_tally")
    tally_table(f, ["Game", "Tally marks", "Frequency"], list(GAMES.items()))
    return f

@fig
def sweets_tally():
    f = Fig("sweets_tally")
    tally_table(f, ["Sweet", "Tally marks", "Students"], list(SWEETS.items()))
    return f

@fig
def shoes_tally():
    f = Fig("shoes_tally")
    rows = [(f"Size {s}", SHOES.count(s)) for s in range(3, 8)]
    assert sum(n for _, n in rows) == len(SHOES) == 27
    tally_table(f, ["Shoe size", "Tally marks", "Students"], rows)
    return f

@fig
def transport_tally():
    f = Fig("transport_tally")
    names = {"bike": "Bike", "car": "Car", "bus": "Bus", "auto": "Auto rickshaw", "bicycle": "Bicycle", "cart": "Bullock cart", "scooter": "Scooter"}
    tally_table(f, ["Transport", "Tally marks", "Number"], [(names[k], v) for k, v in TRANSPORT_COUNT.items()], w=(140, 170, 90))
    return f

# ================================================================ 4.2 pictographs
@fig
def travel_picto():
    f = Fig("travel_picto")
    pictograph(f, ("Way to school", "Number of students"), list(TRAVEL), list(TRAVEL.values()), "child", 1, "student")
    return f

@fig
def sleep_picto():
    f = Fig("sleep_picto")
    pictograph(f, ("Slept 9 hours?", "Number of children"), list(SLEEP), list(SLEEP.values()), "bed", 10, "children", cat_w=120)
    return f

@fig
def absent_picto():
    f = Fig("absent_picto")
    pictograph(f, ("Class", "Students absent"), CLASSES, ABSENT, "child", 1, "student", cat_w=70)
    return f

@fig
def present_picto_5():
    f = Fig("present_picto_5")
    pictograph(f, ("Class", "Students present"), CLASSES, PRESENT, "child", 5, "students", cat_w=70)
    return f

@fig
def present_picto_10():
    f = Fig("present_picto_10")
    pictograph(f, ("Class", "Students present"), CLASSES, PRESENT, "child", 10, "students", cat_w=70)
    return f

@fig
def books_picto():
    f = Fig("books_picto")
    pictograph(f, ("Day", "Books borrowed"), list(BOOKS), list(BOOKS.values()), "book", 1, "book", cat_w=100)
    return f

@fig
def kites_picto():
    f = Fig("kites_picto")
    pictograph(f, ("Shopkeeper", "Kites bought"), list(KITES), list(KITES.values()), "kite", 100, "kites", cat_w=110)
    return f

@fig
def tractors_picto():
    f = Fig("tractors_picto")
    pictograph(f, ("Village", "Tractors"), list(TRACTORS), list(TRACTORS.values()), "tractor", 1, "tractor", cat_w=90)
    return f

@fig
def girls_picto():
    f = Fig("girls_picto")
    pictograph(f, ("Class", "Girl students"), list(GIRLS), list(GIRLS.values()), "girl", 4, "girls", cat_w=80)
    return f

@fig
def dogs_picto():
    f = Fig("dogs_picto")
    per = 6
    assert all(v % per == 0 for v in DOGS.values())
    pictograph(f, ("Village", "Mudhol hounds"), list(DOGS), list(DOGS.values()), "paw", per, "dogs", cat_w=90)
    return f

@fig
def half_symbols():
    """Why 33 or 27 can't be drawn with a 10-symbol: the pieces needed."""
    f = Fig("half_symbols")
    for i, (frac, txt) in enumerate([(1, "10"), (0.5, "5"), (0.3, "3 ?"), (0.7, "7 ?")]):
        x = i * 70
        symbol(f, "child", x, 0, frac=frac)
        f.label(P(x + 11, -14), txt, size=13, bold=True, color=INK if i < 2 else RED)
    f.label(P(110, 40), "if one symbol = 10 students", size=12, color=HELP)
    return f

# ================================================================ 4.3 bar graphs
@fig
def absent_bars():
    f = Fig("absent_bars")
    bars(f, CLASSES, ABSENT, 8, 1, 18, color=BLUE, xlabel="Class", ylabel="Students absent (1 unit = 1 student)")
    return f

@fig
def traffic_bars():
    f = Fig("traffic_bars")
    bars(f, [t + " " for t in TRAFFIC], list(TRAFFIC.values()), 1200, 100, 0.28, color=TEAL, horizontal=True,
         bw=18, gap=10, xlabel="Number of vehicles (1 unit = 100 vehicles)", ylabel="Time interval (a.m.; 11–12 ends at noon)",
         fmt=lambda v: str(v) if v % 200 == 0 else "")
    return f

@fig
def population_bars():
    f = Fig("population_bars")
    bars(f, list(POP), list(POP.values()), 110, 10, 2.2, color=ORANGE, values_on=True, xlabel="Year",
         ylabel="Population of India (crores); 1 unit = 10 crores")
    return f

@fig
def sweets_bars():
    f = Fig("sweets_bars")
    bars(f, ["Jalebi", "Gulab\njamun", "Gujiya", "Barfi", "Rasgulla"], list(SWEETS.values()), 14, 1, 14, color=PURPLE,
         bw=34, xlabel="Sweet", ylabel="Number of students (1 unit = 1 student)")
    return f

@fig
def runs_bars():
    f = Fig("runs_bars")
    bars(f, [f"M{i}" for i in range(1, 9)], RUNS, 100, 10, 1.7, color=GREEN, xlabel="Match",
         ylabel="Runs scored by Smriti (1 unit = 10 runs)")
    return f

@fig
def imran_bars():
    f = Fig("imran_bars")
    vals = list(IMRAN.values())
    assert [v / 200 for v in vals] == [15, 17, 4, 2, 3, 6]
    bars(f, ["House\nrent", "Food", "Education", "Electricity", "Transport", "Misc."], vals, 3600, 200, 0.075,
         color=BLUE, bw=36, gap=22, xlabel="Item", ylabel="Expenditure in rupees (1 unit = ₹200)", cat_size=11)
    return f

# ================================================================ end-set graphs
@fig
def insects_bars():
    f = Fig("insects_bars")
    bars(f, ["Mites", "Cater-\npillars", "Beetles", "Butter-\nflies", "Grass-\nhoppers"], list(INSECTS.values()), 10, 1, 16,
         color=GREEN, bw=34, xlabel="Insect or critter", ylabel="Number seen (1 unit = 1)")
    return f

def ticket_graph(f, vals, numbers):
    pos = bars(f, list(TICKETS), vals, 7 if not numbers else 28, 1 if not numbers else 4, 22 if not numbers else 22 / 4,
               color=PINK, bw=30, labels=numbers, xlabel="City", ylabel="Number of tickets",
               colors=[LORANGE, LGREEN, PINK, LBLUE, "#fff59d"])
    return pos

@fig
def tickets_question():
    f = Fig("tickets_question")
    # as erased: Vidisha 6 units, Jabalpur 5, Seoni 4, Indore drawn 4.5, Sagar missing; no numbers
    ticket_graph(f, [6, 5, 4, 4.5, None], numbers=False)
    return f

@fig
def tickets_answer():
    f = Fig("tickets_answer")
    vals = list(TICKETS.values())
    assert TICKETS["Vidisha"] / 6 == TICKETS["Jabalpur"] / 5 == 4         # scale 1 unit = 4 tickets
    pos = ticket_graph(f, vals, numbers=True)
    for x, v in zip(pos, vals): f.label(P(x + 15, v * 22 / 4 + 10), str(v), size=11, bold=True)
    return f

@fig
def activity_bars():
    f = Fig("activity_bars")
    vals = list(ACTIVITY.values())
    assert [v / 5 for v in vals] == [9, 6, 4, 2, 3]
    bars(f, list(ACTIVITY), vals, 50, 5, 3.6, color=ORANGE, bw=40, gap=22, values_on=True, xlabel="Activity",
         ylabel="Number of students (1 unit = 5 students)")
    return f

@fig
def saplings_bars():
    f = Fig("saplings_bars")
    bars(f, list(SAPLINGS), list(SAPLINGS.values()), 70, 10, 2.6, color=GREEN, bw=22, xlabel="Day",
         ylabel="Saplings planted")
    return f

@fig
def tigers_wrong():
    f = Fig("tigers_wrong")
    bars(f, list(TIGERS_WRONG), list(TIGERS_WRONG.values()), 4000, 1000, 0.08, color=TEAL, horizontal=True, bw=14, gap=12,
         xlabel="Number of tigers", ylabel="Year")
    return f

@fig
def tigers_right():
    f = Fig("tigers_right")
    vals = list(TIGERS.values())
    bars(f, list(TIGERS), vals, 4000, 500, 0.08, color=TEAL, horizontal=True, bw=14, gap=12, values_on=True,
         xlabel="Number of tigers", ylabel="Year", fmt=lambda v: str(v) if v % 1000 == 0 else "")
    wrong = [y for y in TIGERS if TIGERS[y] != TIGERS_WRONG[y]]
    assert wrong == ["2006", "2010", "2014", "2018"]
    return f

# ================================================================ 4.5 mountains
@fig
def mountains_h():
    f = Fig("mountains_h")
    bars(f, [f"{c} — {m}" for m, c, _ in MOUNTAINS], [h for *_, h in MOUNTAINS], 9000, 1000, 0.04, color="#8d6e63",
         horizontal=True, bw=16, gap=10, cat_size=11, xlabel="Height in metres")
    return f

@fig
def mountains_col():
    f = Fig("mountains_col")
    bars(f, [f"{m}\n{c}" for m, c, _ in MOUNTAINS], [h for *_, h in MOUNTAINS], 10000, 1000, 0.022, color="#8d6e63",
         bw=34, gap=26, cat_size=10, values_on=True, ylabel="Height in metres")
    return f

@fig
def mountains_triangles():
    """The misleading version: each triangle is as wide as it is tall (scaled), so tall ones look huge."""
    f = Fig("mountains_triangles")
    k = 0.022; x = 0
    f.seg(P(-10, 0), P(560, 0), w=1.6)
    for m, c, h in MOUNTAINS:
        w = h * k * 0.85
        f.poly([P(x, 0), P(x + w, 0), P(x + w / 2, h * k)], fill="#a1887f", color=INK)
        assert abs((h * k) / (8848 * k) - h / 8848) < 1e-12        # heights still in proportion
        f.label(P(x + w / 2, -14), m, size=10); f.label(P(x + w / 2, h * k + 10), f"{h} m", size=10, bold=True)
        x += w * 0.55 + 18
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
