"""Figures for class 5 maths Ch 8, Weight and Capacity. Dial scales put the pointer at the angle of
the reading (and the reading is recomputed from the angle); measuring jugs fill to their level and
the total is added up from the levels; double number lines (imported from the Ch 5 script) assert
every pair is in the right ratio; bar models assert part + part = whole."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class5_math_5 import double_line, fmt

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def kg_g(g):
    k, r = divmod(g, 1000)
    return (f"{k} kg {r} g" if k else f"{r} g") if r else f"{k} kg"

# ---------------------------------------------------------------- dial scales
DIALS = [("a", 4000, 750), ("b", 2000, 1250), ("c", 6000, 2500), ("d", 4000, 3250), ("e", 1000, 600), ("f", 1000, 850)]
def dial(f, c, full, reading, show):
    R = 60
    f.circle(c, R, color=INK, w=2.2)
    major = 1000 if full > 1000 else 250
    minor = major // 5 if full > 1000 else 50
    for m in range(0, full, minor):
        a = 90 - 360 * m / full
        big = m % major == 0
        f.seg(along(c, a, R - (12 if big else 6)), along(c, a, R), w=1.6 if big else 0.9)
        if big:
            lab = "0" if m == 0 else (f"{m // 1000} kg" if m % 1000 == 0 else f"{m} g")
            f.text(along(c, a, R - 24), lab, size=9, bold=True)
    a = 90 - 360 * reading / full
    back = (90 - a) % 360 / 360 * full
    assert abs(back - reading) < 1e-6
    f.seg(c, along(c, a, R - 8), color=ASK, w=2.6)
    f.dot(c)
    if show: f.label(P(c[0], c[1] - R - 18), kg_g(reading), size=13, bold=True, color=ANS)

def dials(show):
    f = Fig("dials_ans" if show else "dials_q")
    for k, (name, full, r) in enumerate(DIALS):
        c = P((k % 3) * 160, -(k // 3) * 170)
        dial(f, c, full, r, show)
        f.label(P(c[0] - 62, c[1] + 62), f"({name})", size=12, bold=True)
    return f

@fig
def dials_q(): return dials(False)

@fig
def dials_ans(): return dials(True)

# ---------------------------------------------------------------- double number lines
@fig
def kg_line():
    f = Fig("kg_line")
    double_line(f, [1, 3, 8, 15, 20, 25, 30], [1000, 3000, 8000, 15000, 20000, 25000, 30000], 1000, "kg", "g", blanks=(1, 2, 3, 4, 5, 6))
    return f

@fig
def mg_line():
    f = Fig("mg_line")
    double_line(f, [1, 5, 12, 20, 25, 31], [1000, 5000, 12000, 20000, 25000, 31000], 1000, "g", "mg", blanks=(1, 3, 4, 5))
    return f

@fig
def l_line():
    f = Fig("l_line")
    double_line(f, [2, 6, 8, 12, 14, 20, 25], [2000, 6000, 8000, 12000, 14000, 20000, 25000], 1000, "l", "ml", blanks=(1, 2, 3, 4, 5, 6))
    return f

@fig
def cost_lines():
    f = Fig("cost_lines")
    double_line(f, [10, 20], [200, 400], 20, "kg", "", blanks=(1,), title="(b) iron: ₹200 for 10 kg", bot_prefix="₹", W=300)
    double_line(f, [5, 10], [30, 60], 6, "kg", "", blanks=(1,), title="(c) plastic: ₹30 for 5 kg", bot_prefix="₹", y=-140, W=300)
    return f

# ---------------------------------------------------------------- measuring jugs
def jug(f, x, cap, level, h_per_ml):
    H = cap * h_per_ml; W = 40 if cap >= 500 else 26
    f.poly([P(x, 0), P(x + W, 0), P(x + W, level * h_per_ml), P(x, level * h_per_ml)], fill=BLUE, color=BLUE)
    f.seg(P(x, 0), P(x, H + 6), w=2); f.seg(P(x + W, 0), P(x + W, H + 6), w=2); f.seg(P(x, 0), P(x + W, 0), w=2)
    step = 100 if cap >= 500 else 50
    for m in range(step, cap + 1, step):
        f.seg(P(x + W - 7, m * h_per_ml), P(x + W, m * h_per_ml), w=1)
    f.label(P(x + W / 2, H + 16), f"{cap if cap < 1000 else 1} {'ml' if cap < 1000 else 'l'}", size=10, color=HELP)
    return W

SETS = [[(1000, 1000), (500, 300), (100, 50)], [(1000, 500), (500, 500)], [(100, 100), (100, 50), (500, 400)], [(1000, 1000), (1000, 500), (100, 100)]]
def jugs(show):
    f = Fig("jugs_ans" if show else "jugs_q")
    k = 0.09; x0 = 0
    for i, st in enumerate(SETS):
        x = x0
        for cap, lev in st:
            w = jug(f, x, cap, lev, k); x += w + 12
        tot = sum(l for _, l in st)
        f.label(P((x0 + x) / 2, -16), f"({'abcd'[i]})" + (f" {tot // 1000} l {tot % 1000} ml" if show else ""), size=12, bold=True, color=ANS if show else INK)
        x0 = x + 30
    assert [sum(l for _, l in st) for st in SETS] == [1350, 1000, 550, 1600]
    return f

@fig
def jugs_q(): return jugs(False)

@fig
def jugs_ans(): return jugs(True)

# ---------------------------------------------------------------- bar models
def bar(name, whole, part, lw, lp, lr):
    f = Fig(name)
    W = 520; k = W / whole
    box(f, 0, 50, W, 30, fill=GREY); f.text(P(W / 2, 65), lw, size=12, bold=True)
    box(f, 0, 0, part * k, 30, fill=BLUE); f.text(P(part * k / 2, 15), lp, size=11, bold=True)
    box(f, part * k, 0, (whole - part) * k, 30, fill=YELLOW); f.text(P(part * k + (whole - part) * k / 2, 15), lr, size=12, bold=True, color=ASK)
    return f

@fig
def rice_bar():
    f = bar("rice_bar", 2500, 1750, "household rice: 2 kg 500 g", "Pongal rice: 1 kg 750 g", "extra = ?")
    assert 2500 - 1750 == 750
    return f

@fig
def fuel_bar():
    f = bar("fuel_bar", 9000, 5300, "full: 9 l", "filled: 5 l 300 ml", "before = ?")
    assert 9000 - 5300 == 3700
    return f

# ---------------------------------------------------------------- petrol pump
@fig
def petrol():
    f = Fig("petrol")
    data = [("truck", 3, 500), ("bus", 6, 300), ("car", 10, 50), ("auto", 12, 8), ("two-wheeler", 25, 5)]
    k = 0.12
    tot = 0
    for i, (name, n, q) in enumerate(data):
        x = i * 90; v = n * q; tot += v
        box(f, x, 0, 56, v * k, fill=ORANGE)
        f.text(P(x + 28, v * k + 12), f"{fmt(v)} l", size=11, bold=True)
        f.text(P(x + 28, -14), name, size=10)
        f.text(P(x + 28, -28), f"{n} × {q}", size=10, color=HELP)
    assert tot == 4021
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
