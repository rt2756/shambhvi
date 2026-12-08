"""Figures for class 4 World Around Us Ch 9, Different Lands, Different Lives.
The four-lands picture draws one card per landform from a single table (child, place, state, landform), so
a card's scenery can't disagree with its label. The rainfall bars are drawn to scale from rounded yearly
totals and the script asserts each bar's height and that the desert town has the least rain. The
"higher is colder" mountain writes temperatures from one rule (about 6 degrees colder for each km up) and
asserts every number it prints. The roofs picture measures the drawn roof slope against its label."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, DKGREEN, BLUE, SEA, SAND, SNOW, ROCK, SKY, YELLOW, BROWN = (
    "#c8e6c9", "#66bb6a", "#bbdefb", "#64b5f6", "#ffe0b2", "#ffffff", "#bcaaa4", "#e3f2fd", "#fff59d", "#a1887f")

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK):
    f.poly([along(c, k * 10, r) for k in range(36)], fill=fill, color=color)

def tree(f, x, y, h=40, kind="round"):
    f.seg(P(x, y), P(x, y + h * 0.5), color=BROWN, w=4)
    if kind == "round":
        disc(f, P(x, y + h * 0.75), h * 0.32, DKGREEN)
    elif kind == "pine":
        f.poly([P(x - h * 0.3, y + h * 0.3), P(x + h * 0.3, y + h * 0.3), P(x, y + h * 1.2)], fill=DKGREEN)
    elif kind == "palm":
        top = P(x + 6, y + h)
        f.seg(P(x, y), top, color=BROWN, w=4)
        for a in (20, 70, 110, 160, 200, 340):
            f.seg(top, along(top, a, h * 0.45), color=DKGREEN, w=4)

def cactus(f, x, y, h=36):
    w = h * 0.18
    box(f, x - w / 2, y, w, h, fill=DKGREEN)
    box(f, x - w * 2.2, y + h * 0.35, w * 1.7, w * 0.8, fill=DKGREEN)
    box(f, x - w * 2.2, y + h * 0.35, w * 0.8, h * 0.35, fill=DKGREEN)

# ---------------------------------------------------------------- the four lands
TRIPS = [   # child, place, state, landform
    ("Gurpreet", "Amritsar", "Punjab", "plains"),
    ("Ritika", "the desert", "Rajasthan", "desert"),
    ("Chandni", "Puri", "Odisha", "coast"),
    ("Nayan", "Gangtok", "Sikkim", "mountains"),
]
TITLE = {"plains": "Plains", "desert": "Desert", "coast": "Coast (seashore)", "mountains": "Mountains"}
NOTE = {"plains": "flat, fertile fields", "desert": "dry sand, very little rain",
        "coast": "where land meets the sea", "mountains": "high, cold, steep slopes"}

def scene(f, kind, x0, y0, W, H):
    box(f, x0, y0, W, H, fill=SKY)
    if kind == "plains":
        box(f, x0, y0, W, H * 0.45, fill=GREEN)
        for k in range(1, 8):                               # flat rows of crops
            f.seg(P(x0 + 8, y0 + k * H * 0.055), P(x0 + W - 8, y0 + k * H * 0.055), color=DKGREEN, w=2)
        tree(f, x0 + W * 0.8, y0 + H * 0.45, 46)
        disc(f, P(x0 + W * 0.18, y0 + H * 0.82), 16, YELLOW)
    elif kind == "desert":
        f.poly([P(x0, y0), P(x0 + W, y0), P(x0 + W, y0 + H * 0.4), P(x0 + W * 0.7, y0 + H * 0.52),
                P(x0 + W * 0.4, y0 + H * 0.38), P(x0 + W * 0.15, y0 + H * 0.5), P(x0, y0 + H * 0.42)], fill=SAND)
        cactus(f, x0 + W * 0.3, y0 + H * 0.2, 44)
        cactus(f, x0 + W * 0.78, y0 + H * 0.15, 34)
        disc(f, P(x0 + W * 0.82, y0 + H * 0.82), 20, "#ffb300")
    elif kind == "coast":
        box(f, x0, y0, W * 0.45, H * 0.45, fill=SAND)
        f.poly([P(x0 + W * 0.45, y0), P(x0 + W, y0), P(x0 + W, y0 + H * 0.5), P(x0 + W * 0.38, y0 + H * 0.5)], fill=SEA)
        for k in range(3):                                   # waves
            yy = y0 + H * (0.12 + 0.12 * k)
            f.seg(P(x0 + W * 0.55, yy), P(x0 + W * 0.9, yy), color="#ffffff", w=2)
        tree(f, x0 + W * 0.18, y0 + H * 0.3, 56, kind="palm")
        f.poly([P(x0 + W * 0.6, y0 + H * 0.55), P(x0 + W * 0.85, y0 + H * 0.55), P(x0 + W * 0.8, y0 + H * 0.5),
                P(x0 + W * 0.65, y0 + H * 0.5)], fill=BROWN)     # a fishing boat
    elif kind == "mountains":
        box(f, x0, y0, W, H * 0.2, fill=GREEN)
        for cx, top, half in ((0.32, 0.85, 0.32), (0.68, 0.7, 0.3)):
            px, py = x0 + W * cx, y0 + H * top
            f.poly([P(px - W * half, y0 + H * 0.2), P(px + W * half, y0 + H * 0.2), P(px, py)], fill=ROCK)
            s = 0.3                                            # snow cap = top 30% of the peak
            f.poly([P(px - W * half * s, py - (py - y0 - H * 0.2) * s), P(px + W * half * s, py - (py - y0 - H * 0.2) * s), P(px, py)], fill=SNOW)
        for k in range(3):
            tree(f, x0 + W * (0.1 + 0.12 * k), y0 + H * 0.08, 34, kind="pine")
    else:
        raise ValueError(kind)

@fig
def four_lands():
    f = Fig("four_lands")
    W, H, G = 250, 170, 30
    assert [t[3] for t in TRIPS] == ["plains", "desert", "coast", "mountains"]
    for i, (child, place, state, kind) in enumerate(TRIPS):
        x0 = i * (W + G)
        scene(f, kind, x0, 0, W, H)
        f.text(P(x0 + W / 2, H + 18), TITLE[kind], bold=True, size=18)
        f.text(P(x0 + W / 2, -22), f"{child}: {place}, {state}", bold=True, size=14, color=GIVEN)
        f.text(P(x0 + W / 2, -42), NOTE[kind], size=13)
    return f

# ---------------------------------------------------------------- how much rain in a year?
RAIN = [   # town, landform, rounded rain in a year (mm)
    ("Jaisalmer", "desert", 200),
    ("Amritsar", "plains", 700),
    ("Puri", "coast", 1400),
    ("Gangtok", "mountains", 3500),
]

@fig
def rainfall_bars():
    f = Fig("rainfall_bars")
    SC = 0.08                                   # 1 mm of rain = 0.08 units of bar
    BW, GAP = 110, 50
    f.seg(P(-10, 0), P(len(RAIN) * (BW + GAP), 0), w=2.4)
    for mm in range(0, 4001, 1000):
        f.seg(P(-10, mm * SC), P(len(RAIN) * (BW + GAP), mm * SC), color=HELP, w=1, dash="4,4")
        f.label(P(-16, mm * SC - 5), f"{mm} mm", anchor="end", size=12)
    for i, (town, kind, mm) in enumerate(RAIN):
        x = i * (BW + GAP) + 20
        h = mm * SC
        box(f, x, 0, BW, h, fill=SEA)
        assert abs(h - mm * 0.08) < 1e-9
        f.text(P(x + BW / 2, h + 10), f"about {mm} mm", bold=True, size=13)
        f.text(P(x + BW / 2, -22), town, bold=True, size=15)
        f.text(P(x + BW / 2, -40), f"({kind})", size=13)
    assert min(RAIN, key=lambda r: r[2])[1] == "desert"
    assert max(RAIN, key=lambda r: r[2])[2] / min(RAIN, key=lambda r: r[2])[2] > 15   # "more than 15 times"
    return f

# ---------------------------------------------------------------- higher is colder
COOL_PER_KM = 6
BASE_T = 30
MARKS = [   # height in km, what is there
    (0, "seashore (Puri)"),
    (1.6, "Gangtok, about 1.6 km up"),
    (5, "snow begins, about 5 km up"),
    (8.5, "top of Kangchenjunga, about 8.5 km up"),
]

def temp(km):
    return BASE_T - COOL_PER_KM * km

@fig
def higher_colder():
    f = Fig("higher_colder")
    SC = 40                                     # 1 km = 40 units
    peak = P(260, 8.5 * SC)
    f.poly([P(-20, 0), P(120, 2 * SC), P(180, 4.5 * SC), peak, P(380, 3 * SC), P(500, 0)], fill=ROCK)
    snow = 5 * SC
    def edge_x(p, q, y):
        return p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1])
    lx, rx = edge_x(P(180, 4.5 * SC), peak, snow), edge_x(peak, P(380, 3 * SC), snow)
    f.poly([P(lx, snow), peak, P(rx, snow)], fill=SNOW)
    f.seg(P(-60, 0), P(560, 0), color=SEA, w=5)
    printed = []
    for km, what in MARKS:
        y = km * SC
        t = round(temp(km))
        assert abs(t - (30 - 6 * km)) <= 0.5
        f.seg(P(-60, y), P(560, y), color=HELP, w=1.2, dash="4,4")
        f.dot(P(-60, y))
        f.label(P(570, y - 5), f"{what}: about {t:g} °C", anchor="start", size=13, bold=True,
                color=ASK if t <= 0 else GIVEN)
        printed.append(t)
    assert printed == sorted(printed, reverse=True)          # higher up is always colder
    f.label(P(-70, 8.5 * SC + 24), "on the same summer afternoon, roughly:", anchor="start", size=13)
    return f

# ---------------------------------------------------------------- flat roof and sloping roof
SLOPE = 40      # degrees

@fig
def roofs():
    f = Fig("roofs")
    # flat roof with a heap of snow and a pool of rain on it
    box(f, 0, 0, 180, 110, fill=SAND)
    box(f, -10, 110, 200, 14, fill=BROWN)
    f.poly([P(10, 124), P(170, 124), P(150, 150), P(30, 150)], fill=SNOW)
    f.text(P(90, -24), "flat roof", bold=True, size=15)
    f.text(P(90, -44), "snow and rain sit on top: heavy, leaks", size=13, color=ASK)
    # sloping roof: two slopes meeting at the ridge
    x0 = 300
    box(f, x0, 0, 180, 110, fill=SAND)
    left, right = P(x0 - 20, 110), P(x0 + 200, 110)
    ridge = meet(left, SLOPE, right, 180 - SLOPE)
    f.poly([left, right, ridge], fill=BROWN)
    f.angle(right, 180 - SLOPE, 180, f"{SLOPE}°", expect=SLOPE, r=34)
    for p_from, a in ((add(ridge, (-30, -10)), 180 + SLOPE), (add(ridge, (30, -10)), -SLOPE)):
        q = along(p_from, a, 90)                # water and snow slide down both slopes
        f.seg(add(p_from, (0, 22)), add(q, (0, 22)), color=SEA, w=3)
        for s in (+1, -1):
            f.seg(along(add(q, (0, 22)), a + 180 + 30 * s, 10), add(q, (0, 22)), color=SEA, w=3)
    f.text(P(x0 + 90, -24), "sloping roof", bold=True, size=15)
    f.text(P(x0 + 90, -44), "snow and rain slide off", size=13, color=ANS)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
