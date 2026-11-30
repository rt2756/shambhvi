"""Figures for class 5 maths Ch 15, Data Through Pictures. All data sets are our own. Pictographs
draw one icon per `scale` items and assert icons x scale = value; bar graphs draw each bar to its value
on the axis; the children picture is drawn from a list of children with their items, and every
true/false statement in the notes is evaluated on that list."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "15")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def icon(f, c, kind, fill):
    if kind == "ball": f.poly([along(c, 30 * k, 9) for k in range(12)], fill=fill)
    elif kind == "box": box(f, c[0] - 9, c[1] - 7, 18, 14, fill=fill)
    elif kind == "star": f.poly([along(c, 90 + 36 * k, 10 if k % 2 == 0 else 4.5) for k in range(10)], fill=fill)
    elif kind == "bike":
        for dx in (-6, 6): f.poly([P(c[0] + dx + 5 * math.cos(t * math.pi / 6), c[1] - 3 + 5 * math.sin(t * math.pi / 6)) for t in range(12)], fill="#ffffff")
        f.seg(P(c[0] - 6, c[1] - 3), P(c[0] + 2, c[1] + 6), w=1.6); f.seg(P(c[0] + 2, c[1] + 6), P(c[0] + 6, c[1] - 3), w=1.6)
    elif kind == "clock":
        f.poly([along(c, 30 * k, 9) for k in range(12)], fill=fill); f.seg(c, add(c, (0, 6)), w=1.4); f.seg(c, add(c, (5, 0)), w=1.4)

def pictograph(name, rows, scale, kind, unit, fill):
    f = Fig(name)
    for r, (label, value) in enumerate(rows):
        y = -r * 32
        n = value // scale; assert n * scale == value, (label, value, scale)
        f.label(P(-12, y), label, anchor="end", size=12, bold=True)
        for i in range(n): icon(f, P(16 + i * 24, y), kind, fill)
        f.seg(P(0, y + 16), P(24 * 12, y + 16), color=GREY, w=1)
    icon(f, P(30, 36), kind, fill); f.label(P(46, 36), f"= {scale} {unit}", anchor="start", size=12, bold=True)
    return f

TOYS = [("Toys", 40), ("Board games", 30), ("Sports items", 35)]
BIKES = [("Monday", 27), ("Wednesday", 18), ("Friday", 24)]

@fig
def shop():
    f = pictograph("shop", TOYS, 5, "box", "items", ORANGE)
    assert sum(v for _, v in TOYS) == 105
    return f

@fig
def shop10():
    f = Fig("shop10")
    for r, (label, value) in enumerate(TOYS):
        y = -r * 32
        full, half = divmod(value, 10)
        assert half in (0, 5)
        f.label(P(-12, y), label, anchor="end", size=12, bold=True)
        for i in range(full): icon(f, P(16 + i * 24, y), "box", GREEN)
        if half: box(f, 16 + full * 24 - 9, y - 7, 9, 14, fill=GREEN)
    icon(f, P(30, 36), "box", GREEN); f.label(P(46, 36), "= 10 items (half an icon = 5)", anchor="start", size=12, bold=True)
    return f

@fig
def bikes():
    f = pictograph("bikes", BIKES, 3, "bike", "two-wheelers", GREY)
    assert sum(v for _, v in BIKES) == 69
    return f

# ---------------------------------------------------------------- routines
RAMAN = [("Sleeping", 9), ("School", 6), ("Studying", 2), ("Eating and playing", 4), ("Other", 3)]
SHEELA = [("Sleeping", 8), ("School", 6), ("Studying", 3), ("Eating and playing", 4), ("Other", 3)]

@fig
def raman():
    f = pictograph("raman", RAMAN, 1, "clock", "hour", YELLOW)
    assert sum(v for _, v in RAMAN) == 24
    return f

def bar_graph(f, data, top, ylab, fill, x0=0, w=50, gap=26, k=16, title=None):
    f.seg(P(x0, 0), P(x0, top * k + 10), w=2); f.seg(P(x0, 0), P(x0 + len(data) * (w + gap) + gap, 0), w=2)
    for v in range(top + 1):
        f.seg(P(x0 - 4, v * k), P(x0, v * k), w=1); f.text(P(x0 - 14, v * k), str(v), size=10)
        if v: f.seg(P(x0, v * k), P(x0 + len(data) * (w + gap) + gap, v * k), color="#eceff1", w=1)
    for i, (lab, val) in enumerate(data):
        x = x0 + gap + i * (w + gap)
        box(f, x, 0, w, val * k, fill=fill)
        f.text(P(x + w / 2, val * k + 10), str(val), size=11, bold=True)
        for j, word in enumerate(lab.split(" ")[:3]):
            f.text(P(x + w / 2, -14 - 12 * j), word, size=10)
    f.label(P(x0 - 34, top * k / 2), ylab, anchor="end", size=11, bold=True)
    if title: f.label(P(x0 + 150, top * k + 26), title, size=12, bold=True)

@fig
def sheela():
    f = Fig("sheela")
    bar_graph(f, SHEELA, 10, "hours", BLUE)
    assert sum(v for _, v in SHEELA) == 24
    return f

FOOD = [("Mon sandwich", 4), ("Tue paratha", 6), ("Wed khichdi", 8), ("Thu puri-sabzi", 5), ("Fri idli-sambar", 3)]
@fig
def food():
    f = Fig("food")
    bar_graph(f, FOOD, 9, "kg wasted", ORANGE, w=56)
    assert sum(v for _, v in FOOD) == 26
    return f

# ---------------------------------------------------------------- children picture
# (boy?, glasses, cap, book, backpack)
KIDS = [(True, True, True, False, True), (False, True, False, True, True), (True, False, True, True, False), (False, False, False, True, True),
        (True, True, False, True, False), (False, True, True, False, True), (True, False, True, False, True), (False, True, False, False, False),
        (True, True, True, True, False), (False, False, False, True, True)]
def facts():
    boys = [k for k in KIDS if k[0]]; girls = [k for k in KIDS if not k[0]]
    return {
        "all girls glasses": all(k[1] for k in girls),
        "10 caps": sum(k[2] for k in KIDS) == 10,
        "more boys books": sum(k[3] for k in boys) > sum(k[3] for k in girls),
        "more than half glasses": sum(k[1] for k in KIDS) > len(KIDS) / 2,
        "books > caps": sum(k[3] for k in KIDS) > sum(k[2] for k in KIDS),
        "boys glasses > girls glasses": sum(k[1] for k in boys) > sum(k[1] for k in girls),
        "some glasses and caps": any(k[1] and k[2] for k in KIDS),
        "no child cap book backpack": not any(k[2] and k[3] and k[4] for k in KIDS),
        "counts": dict(caps=sum(k[2] for k in KIDS), glasses=sum(k[1] for k in KIDS), books=sum(k[3] for k in KIDS),
                       boy_books=sum(k[3] for k in boys), girl_books=sum(k[3] for k in girls),
                       boy_glasses=sum(k[1] for k in boys), girl_glasses=sum(k[1] for k in girls)),
    }

@fig
def children():
    f = Fig("children")
    for i, (boy, gl, cap, book, bag) in enumerate(KIDS):
        x = i * 62
        f.poly([P(x + 12 * math.cos(t * math.pi / 8), 60 + 12 * math.sin(t * math.pi / 8)) for t in range(16)], fill="#ffe0b2")
        if gl:
            for dx in (-5, 5): f.circle(P(x + dx, 62), 4, color=INK, w=1.4)
            f.seg(P(x - 1, 62), P(x + 1, 62), w=1.2)
        if cap: f.poly([P(x - 13, 68), P(x + 13, 68), P(x + 18, 72), P(x + 8, 76), P(x - 13, 76)], fill=RED)
        body = [P(x - 12, 46), P(x + 12, 46), P(x + 14, 10), P(x - 14, 10)] if boy else [P(x - 10, 46), P(x + 10, 46), P(x + 18, 4), P(x - 18, 4)]
        f.poly(body, fill=BLUE if boy else PINK)
        if bag: box(f, x + 12, 18, 9, 22, fill=GREEN)
        if book: box(f, x - 24, 20, 12, 15, fill=YELLOW)
        f.text(P(x, -10), "boy" if boy else "girl", size=10)
    f.label(P(0, -30), "glasses = two small circles · red = cap · yellow = book · green = backpack", anchor="start", size=11, color=HELP)
    F = facts()
    assert F["counts"] == dict(caps=5, glasses=6, books=6, boy_books=3, girl_books=3, boy_glasses=3, girl_glasses=3), F["counts"]
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
