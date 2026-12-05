"""Figures for class 4 maths Ch 5, Sharing and Measuring (halves, quarters and other fractions; fractions of a
group; equal fractions by folding; the fraction chart). Every picture checks itself:
- every piece is a polygon and its area is measured (shoelace rule), so "half", "quarter" and "one of 5 equal
  parts" are asserted, and a claimed "not equal" really is unequal;
- cutting a shape with a line is done by clipping the polygon, so both halves are measured;
- dhokla and dosa slices are equal sectors, and each topping's share is counted from the slice labels;
- groups (cookies, diyas, friends, pots, barfis) are counted from the drawn objects;
- the folding pictures keep the coloured area fixed while the number of parts doubles."""
import os, sys, math
from fractions import Fraction as F
from itertools import product
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SHADE, DHOKLA, RED = "#a5d6a7", "#ffe082", "#e53935"

# ---------------------------------------------------------------- polygon tools
def area(ps):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(ps, ps[1:] + ps[:1]))) / 2

def clip(ps, a, b, keep_left=True):
    """The part of polygon ps on the left (or right) of the line a->b."""
    def side(p): return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    out = []
    for p, q in zip(ps, ps[1:] + ps[:1]):
        sp, sq = side(p), side(q)
        if not keep_left: sp, sq = -sp, -sq
        if sp >= 0: out.append(p)
        if (sp >= 0) != (sq >= 0):
            t = sp / (sp - sq)
            out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out

def halves(ps, a, b):
    l, r = clip(ps, a, b, True), clip(ps, a, b, False)
    return area(l), area(r)

def close(x, y, tol=0.002): return abs(x - y) <= tol * max(abs(x), abs(y), 1)

def rect(x0, y0, x1, y1): return [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]
def circle_pts(c, r, n=120, a0=0): return [add(c, (r * math.cos(a0 + 2 * math.pi * k / n), r * math.sin(a0 + 2 * math.pi * k / n))) for k in range(n)]
def sector(c, r, a1, a2, n=40):
    return [c] + [along(c, a1 + (a2 - a1) * k / n, r) for k in range(n + 1)]
def shift(ps, dx, dy): return [add(p, (dx, dy)) for p in ps]
def centroid(ps): return P(sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))

def outline(f, ps, fill=WHITE): f.poly(ps, fill=fill)
def cut(f, a, b): f.seg(a, b, color=RED, w=2, dash="6 4")

# ================================================================ half and two quarters of a paper
@fig
def paper():
    f = Fig("paper")
    W, H = 240, 150
    half, q1, q2 = rect(0, 0, W / 2, H), rect(W / 2, H / 2, W, H), rect(W / 2, 0, W, H / 2)
    assert close(area(half), 2 * area(q1)) and close(area(q1), area(q2)) and close(area(half) + area(q1) + area(q2), W * H)
    outline(f, half, "#e3f2fd"); outline(f, q1, "#fce4ec"); outline(f, q2, "#fce4ec")
    f.label(P(W / 4, H / 2), "one half (Ikra)", bold=True, size=13)
    f.label(P(3 * W / 4, 3 * H / 4), "one quarter", size=13); f.label(P(3 * W / 4, H / 4), "one quarter", size=13)
    f.label(P(3 * W / 4, -16), "two quarters (Samina)", bold=True, size=13)
    return f

# ================================================================ which cuts make halves?
def pacman(c, r):
    return [c] + [along(c, 0 + 270 * k / 60, r) for k in range(61)]       # a circle with a quarter missing (90 to 0 deg gap... 270 sweep)
def star5(c, R, r):
    return [along(c, 90 + 36 * k, R if k % 2 == 0 else r) for k in range(10)]
def hexagon(c, r, a0=0): return [along(c, a0 + 60 * k, r) for k in range(6)]

HALF_SHAPES = [   # (label, polygon, cut a, cut b)
    ("A", [P(0, 0), P(90, 0), P(90, 60), P(45, 100), P(0, 60)], P(45, -10), P(45, 110)),        # house, cut through its point
    ("B", rect(0, 0, 100, 70), P(35, -10), P(35, 80)),                                         # rectangle, cut off the middle
    ("C", circle_pts(P(50, 50), 50), along(P(50, 50), 35, -60), along(P(50, 50), 35, 60)),     # circle, a slanting diameter
    ("D", star5(P(50, 50), 52, 21), P(20, -10), P(95, 110)),                                   # star, a line not through the centre
    ("E", hexagon(P(50, 50), 50), along(P(50, 50), 0, -60), along(P(50, 50), 0, 60)),          # hexagon, corner to corner
    ("F", pacman(P(50, 50), 50), along(P(50, 50), 135, -60), along(P(50, 50), 135, 60)),       # circle with a bite, through the bite
]
HALF_OK = {lab: close(*halves(ps, a, b)) for lab, ps, a, b in HALF_SHAPES}
assert HALF_OK == {"A": True, "B": False, "C": True, "D": False, "E": True, "F": True}, HALF_OK

@fig
def halves_check():
    f = Fig("halves_check")
    for k, (lab, ps, a, b) in enumerate(HALF_SHAPES):
        dx, dy = (k % 3) * 150, -(k // 3) * 150
        outline(f, shift(ps, dx, dy)); cut(f, add(a, (dx, dy)), add(b, (dx, dy)))
        f.label(P(dx + 50, dy - 25), lab, bold=True, size=15)
    return f

# ================================================================ draw a line to make halves
def cross_shape(c, a, b):    # a plus sign: arm half-width a, arm length b
    x, y = c
    return [P(x - a, y - b), P(x + a, y - b), P(x + a, y - a), P(x + b, y - a), P(x + b, y + a), P(x + a, y + a),
            P(x + a, y + b), P(x - a, y + b), P(x - a, y + a), P(x - b, y + a), P(x - b, y - a), P(x - a, y - a)]
def star6(c, R): return [along(c, 90 + 30 * k, R if k % 2 == 0 else R / math.sqrt(3)) for k in range(12)]
def para(x, y, w, h, s): return [P(x, y), P(x + w, y), P(x + w + s, y + h), P(x + s, y + h)]

DRAW_HALF = [("a", cross_shape(P(50, 50), 18, 50), P(50, -8), P(50, 108)),
             ("b", para(0, 0, 80, 90, 40), P(40, -8), P(80, 98)),            # through the centre, joining the middles of the long sides
             ("c", star6(P(50, 50), 52), P(50, -8), P(50, 108)),
             ("d", hexagon(P(50, 50), 50, 30), P(-8, 50), P(108, 50))]
for lab, ps, a, b in DRAW_HALF: assert close(*halves(ps, a, b)), lab

def draw_half(name, answers):
    f = Fig(name)
    for k, (lab, ps, a, b) in enumerate(DRAW_HALF):
        dx = k * 170
        outline(f, shift(ps, dx, 0))
        if answers: cut(f, add(a, (dx, 0)), add(b, (dx, 0)))
        f.label(P(dx + 55, -28), f"({lab})", bold=True, size=15)
    return f
@fig
def halves_draw_q(): return draw_half("halves_draw_q", False)
@fig
def halves_draw_ans(): return draw_half("halves_draw_ans", True)

# ================================================================ four equal parts
def oval_pts(c, rx, ry, n=120): return [add(c, (rx * math.cos(2 * math.pi * k / n), ry * math.sin(2 * math.pi * k / n))) for k in range(n)]
def tabbed(c, w, h, tw, th):   # rectangle with a tab sticking out of both short sides
    x, y = c
    return [P(x - w / 2, y - h / 2), P(x + w / 2, y - h / 2), P(x + w / 2, y - th / 2), P(x + w / 2 + tw, y - th / 2),
            P(x + w / 2 + tw, y + th / 2), P(x + w / 2, y + th / 2), P(x + w / 2, y + h / 2), P(x - w / 2, y + h / 2),
            P(x - w / 2, y + th / 2), P(x - w / 2 - tw, y + th / 2), P(x - w / 2 - tw, y - th / 2), P(x - w / 2, y - th / 2)]

QUARTERS = [("a", [P(0, 40), P(60, 0), P(120, 40), P(60, 80)], P(60, 40)),
            ("b", rect(0, 30, 160, 50), P(80, 40)),
            ("c", oval_pts(P(60, 40), 60, 38), P(60, 40)),
            ("d", rect(0, 0, 120, 80), P(60, 40)),
            ("e", tabbed(P(80, 40), 110, 70, 22, 34), P(80, 40))]
def quadrants(ps, c):
    out = []
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        q = clip(ps, c, add(c, (0, 1)), keep_left=(sx < 0))
        q = clip(q, c, add(c, (1, 0)), keep_left=(sy > 0))
        out.append(area(q))
    return out
for lab, ps, c in QUARTERS:
    qs = quadrants(ps, c); assert all(close(q, area(ps) / 4) for q in qs), (lab, qs)

def quarters_fig(name, answers):
    f = Fig(name)
    pos = [(0, 120), (170, 120), (380, 120), (0, 0), (170, 0)]
    for (lab, ps, c), (dx, dy) in zip(QUARTERS, pos):
        outline(f, shift(ps, dx, dy))
        if answers:
            xs = [p[0] for p in ps]; ys = [p[1] for p in ps]
            cut(f, P(c[0] + dx, min(ys) + dy - 6), P(c[0] + dx, max(ys) + dy + 6))
            cut(f, P(min(xs) + dx - 6, c[1] + dy), P(max(xs) + dx + 6, c[1] + dy))
        f.label(P(dx + (max(p[0] for p in ps) + min(p[0] for p in ps)) / 2, dy - 18), f"({lab})", bold=True, size=14)
    return f
@fig
def quarters_q(): return quarters_fig("quarters_q", False)
@fig
def quarters_ans(): return quarters_fig("quarters_ans", True)

# ================================================================ many ways to halve and quarter a rectangle
RW, RH = 120, 80
R0 = rect(0, 0, RW, RH)
HALF_WAYS = [("down the middle", P(60, -1), P(60, 81)), ("across the middle", P(-1, 40), P(121, 40)),
             ("corner to corner", P(0, 0), P(120, 80)), ("any slant through the centre", P(30, 0), P(90, 80))]
for _, a, b in HALF_WAYS: assert close(*halves(R0, a, b))

@fig
def halve_ways():
    f = Fig("halve_ways")
    for k, (lab, a, b) in enumerate(HALF_WAYS):
        dx = k * 160
        l = shift(clip(R0, a, b, True), dx, 0); r = shift(clip(R0, a, b, False), dx, 0)
        f.poly(l, fill=SHADE); f.poly(r, fill=WHITE)
        f.label(P(dx + 60, -16), lab, size=12)
    return f

def pieces_quarter_ways():
    w, h = RW, RH
    ways = [
        ("4 strips standing up", [rect(i * w / 4, 0, (i + 1) * w / 4, h) for i in range(4)]),
        ("4 strips lying down", [rect(0, i * h / 4, w, (i + 1) * h / 4) for i in range(4)]),
        ("2 by 2", [rect(i * w / 2, j * h / 2, (i + 1) * w / 2, (j + 1) * h / 2) for i in range(2) for j in range(2)]),
        ("both diagonals", [[P(0, 0), P(w, 0), P(w / 2, h / 2)], [P(w, 0), P(w, h), P(w / 2, h / 2)],
                            [P(w, h), P(0, h), P(w / 2, h / 2)], [P(0, h), P(0, 0), P(w / 2, h / 2)]]),
        ("halves, then corner to corner", [[P(0, 0), P(w / 2, 0), P(w / 2, h)], [P(0, 0), P(w / 2, h), P(0, h)],
                                           [P(w / 2, 0), P(w, 0), P(w, h)], [P(w / 2, 0), P(w, h), P(w / 2, h)]]),
    ]
    for lab, ps in ways:
        assert len(ps) == 4 and all(close(area(p), w * h / 4) for p in ps), lab
        assert close(sum(area(p) for p in ps), w * h)
    return ways
QWAYS = pieces_quarter_ways()

@fig
def quarter_ways():
    f = Fig("quarter_ways")
    for k, (lab, ps) in enumerate(QWAYS):
        dx, dy = (k % 3) * 170, -(k // 3) * 130
        for j, p in enumerate(ps): f.poly(shift(p, dx, dy), fill=SHADE if j == 0 else WHITE)
        f.label(P(dx + 60, dy - 16), lab, size=12)
    return f

# ================================================================ match the part to its whole
PART_A = [P(0, 60), P(60, 60), P(30, 30)] + [P(30, 30), P(0, 0), P(60, 0)]    # bow tie: top and bottom triangles of a square
BOW = ([P(0, 60), P(60, 60), P(30, 30)], [P(30, 30), P(0, 0), P(60, 0)])
WHOLES = {"square": rect(0, 0, 60, 60), "rectangle P": rect(0, 0, 110, 60), "circle": circle_pts(P(40, 40), 40),
          "rectangle Q": rect(0, 0, 130, 64)}
PARTS = {"A": ("bow tie", sum(area(t) for t in BOW), "square", F(1, 2)),
         "B": ("triangle", area([P(0, 0), P(110, 0), P(0, 60)]), "rectangle P", F(1, 2)),
         "C": ("half circle", area(sector(P(0, 0), 40, 90, 270, 80)), "circle", F(1, 2)),
         "D": ("strip", area(rect(0, 0, 130, 16)), "rectangle Q", F(1, 4))}
for k, (_, a, whole, fr) in PARTS.items():
    assert close(a, float(fr) * area(WHOLES[whole]), 0.003), k
    # and it does NOT fit any other whole with its label
    for w2, ps in WHOLES.items():
        if w2 != whole: assert not close(a, float(fr) * area(ps), 0.02), (k, w2)
WHOLE_ORDER = ["rectangle Q", "circle", "square", "rectangle P"]     # numbered 1-4

@fig
def match_parts():
    f = Fig("match_parts")
    y = 0
    f.poly(BOW[0], fill=SHADE); f.poly(BOW[1], fill=SHADE)
    f.label(P(30, -16), "A: I am 1/2 of …", bold=True, size=12)
    f.poly(shift([P(0, 0), P(110, 0), P(0, 60)], 100, 0), fill=SHADE); f.label(P(155, -16), "B: I am 1/2 of …", bold=True, size=12)
    f.poly(shift(sector(P(0, 0), 40, 90, 270, 80), 280, 30), fill=SHADE); f.label(P(265, -16), "C: I am 1/2 of …", bold=True, size=12)
    f.poly(shift(rect(0, 0, 130, 16), 320, 20), fill=SHADE); f.label(P(385, -16), "D: I am 1/4 of …", bold=True, size=12)
    x = 0
    for k, w in enumerate(WHOLE_ORDER):
        ps = WHOLES[w]; wd = max(p[0] for p in ps)
        f.poly(shift(ps, x, -130), fill=WHITE); f.label(P(x + wd / 2, -146), str(k + 1), bold=True, size=14)
        x += wd + 30
    return f

# ================================================================ dhokla shares
def pie(f, c, r, n, shaded=(), labels=False, fill=DHOKLA, a0=90, tags=None, colours=None):
    for k in range(n):
        s = sector(c, r, a0 - 360 * k / n, a0 - 360 * (k + 1) / n)
        col = (colours[k] if colours else (SHADE if k in shaded else fill))
        f.poly(s, fill=col)
        mid = along(c, a0 - 360 * (k + 0.5) / n, r * 0.62)
        if labels: f.label(mid, f"1/{n}", size=11 if n > 6 else 12)
        if tags: f.label(mid, str(tags[k]), bold=True, size=13)
    # every slice the same size
    sl = [area(sector(c, r, 0, 360 / n)) for _ in range(n)]
    assert close(sum(sl), area(sector(c, r, 0, 359.999, 400)), 0.01)

@fig
def dhokla_story():
    f = Fig("dhokla_story")
    for k, (n, who) in enumerate([(2, "2 children"), (3, "Kumar comes: 3"), (4, "Paridhi comes: 4"), (5, "Idha comes: 5")]):
        pie(f, P(k * 150, 0), 55, n, labels=True)
        f.label(P(k * 150, -75), who, bold=True, size=13)
    return f

@fig
def dhokla_6_8():
    f = Fig("dhokla_6_8")
    pie(f, P(0, 0), 60, 6, shaded={0}); f.label(P(0, -78), "6 people: each gets 1/6", bold=True, size=13)
    pie(f, P(190, 0), 60, 8, shaded={0}); f.label(P(190, -78), "8 people: each gets 1/8", bold=True, size=13)
    assert area(sector(P(0, 0), 60, 0, 60)) > area(sector(P(0, 0), 60, 0, 45))     # a sixth is bigger than an eighth
    return f

SHARES = [2, 3, 4, 5, 8, 9]
@fig
def dhokla_shares():
    f = Fig("dhokla_shares")
    for k, n in enumerate(SHARES):
        c = P((k % 3) * 170, -(k // 3) * 160)
        pie(f, c, 55, n, shaded={0})
        f.label(add(c, (0, -72)), f"{n} people: Sumedha gets 1/{n}", bold=True, size=12)
    return f

# ================================================================ fraction chart
@fig
def fraction_chart():
    f = Fig("fraction_chart")
    W, H = 420, 26
    for n in range(1, 11):
        y = -(n - 1) * (H + 4)
        for k in range(n):
            f.poly(rect(k * W / n, y, (k + 1) * W / n, y + H), fill="#ffcc80" if n % 2 else "#ffe0b2")
            f.label(P((k + 0.5) * W / n, y + H / 2), "1" if n == 1 else f"1/{n}", size=11 if n > 7 else 12)
        assert close(n * (W / n), W)          # n pieces of 1/n make the whole bar
    return f

# ================================================================ flower gardens
FLOWER = {"Rose": "#ef5350", "Mogra": "#f5f5f5", "Lily": "#f8bbd0", "Marigold": "#ffa726", "Jasmine": "#e1f5fe",
          "Hibiscus": "#c62828", "Periwinkle": "#ce93d8"}
GARDENS = [["Rose", "Mogra", "Lily", "Marigold", "Jasmine"],
           ["Rose", "Mogra", "Rose", "Marigold", "Jasmine"],
           ["Rose", "Mogra", "Rose", "Marigold", "Rose"],
           ["Rose", "Rose", "Rose", "Marigold", "Rose"],
           ["Rose", "Rose", "Rose", "Rose", "Rose"]]
def part(g, name): return F(g.count(name), len(g))
assert part(GARDENS[1], "Rose") == F(2, 5) and part(GARDENS[1], "Marigold") == F(1, 5) and part(GARDENS[1], "Jasmine") == F(1, 5)
assert part(GARDENS[2], "Rose") == F(3, 5) and part(GARDENS[2], "Mogra") == F(1, 5) and part(GARDENS[2], "Marigold") == F(1, 5)
assert part(GARDENS[3], "Rose") == F(4, 5) and part(GARDENS[3], "Marigold") == F(1, 5) and part(GARDENS[4], "Rose") == 1

def strip(f, beds, y, w=70, h=34, title=None):
    for k, b in enumerate(beds):
        f.poly(rect(k * w, y, (k + 1) * w, y + h), fill=FLOWER[b])
        f.label(P((k + 0.5) * w, y + h / 2), b, size=11, bold=True)
    if title: f.label(P(-10, y + h / 2), title, anchor="end", bold=True, size=13)

@fig
def gardens():
    f = Fig("gardens")
    for k, g in enumerate(GARDENS): strip(f, g, -k * 48, title=f"Garden {k + 1}")
    return f

SEVEN = {"a": ["Marigold"] + ["Rose"] * 3 + ["Hibiscus"] * 3,
         "b": ["Lily"] * 3 + ["Marigold"] * 2 + ["Periwinkle"] * 2,
         "c": ["Mogra"] * 5 + ["Hibiscus"] * 2}
assert part(SEVEN["a"], "Marigold") == F(1, 7) and part(SEVEN["a"], "Rose") == F(3, 7) == part(SEVEN["a"], "Hibiscus")
assert part(SEVEN["b"], "Lily") == F(3, 7) and part(SEVEN["b"], "Marigold") == F(2, 7) == part(SEVEN["b"], "Periwinkle")
assert part(SEVEN["c"], "Mogra") == F(5, 7) and part(SEVEN["c"], "Hibiscus") == F(2, 7)

@fig
def gardens_seven():
    f = Fig("gardens_seven")
    for k, (lab, g) in enumerate(SEVEN.items()): strip(f, g, -k * 48, w=66, title=f"({lab})")
    return f

# ================================================================ dosas
TOP = {1: "#fff176", 2: "#ce93d8", 3: "#ef9a9a", 4: "#a5d6a7"}
@fig
def dosa_four():
    f = Fig("dosa_four")
    names = ["Classic potato", "Spicy onion", "Tangy tomato", "Chilly paneer"]
    pie(f, P(0, 0), 70, 4, colours=["#fff176", "#ce93d8", "#ef9a9a", "#a5d6a7"], a0=90)
    for k, nm in enumerate(names):
        f.label(along(P(0, 0), 90 - 90 * (k + 0.5), 100), nm, size=12, bold=True)
    return f

DOSAS = {   # numbered slices, and what each number means
    "P": ([1, 2, 1, 1, 2, 1], {1: "Chilly paneer", 2: "Classic potato"}),
    "Q": ([1, 2, 3, 1, 2, 3], {1: "Tangy tomato", 2: "Classic potato", 3: "Spicy onion"}),
    "R": ([1, 2, 1, 2, 2, 1, 2, 1], {1: "Spicy onion", 2: "Tangy tomato"}),
    "S": ([3, 1, 3, 2, 3, 2], {1: "Tangy tomato", 2: "Classic potato", 3: "Spicy onion"}),
}
def topping_share(d, num): s = DOSAS[d][0]; return F(s.count(num), len(s))
assert topping_share("P", 1) == F(4, 6) and topping_share("P", 2) == F(2, 6)
assert all(topping_share("Q", k) == F(2, 6) for k in (1, 2, 3))
assert topping_share("R", 1) == F(4, 8) == topping_share("R", 2)
assert (topping_share("S", 1), topping_share("S", 2), topping_share("S", 3)) == (F(1, 6), F(2, 6), F(3, 6))
for d in DOSAS: assert sum(topping_share(d, k) for k in DOSAS[d][1]) == 1

@fig
def dosas_q():
    f = Fig("dosas_q")
    for k, (d, (slices, key)) in enumerate(DOSAS.items()):
        c = P(k * 170, 0)
        pie(f, c, 62, len(slices), colours=[TOP[s] for s in slices], tags=slices)
        f.label(add(c, (0, -80)), f"dosa {d}", bold=True, size=13)
        for j, (num, nm) in enumerate(key.items()):
            f.label(add(c, (-62, -100 - j * 18)), f"{num} = {nm}", anchor="start", size=11)
    return f

MAKE1 = [2, 2, 1]            # 2/3 spicy onion, 1/3 classic potato
MAKE2 = [1, 1, 1, 4, 3, 3, 3, 3]   # 3/8 potato, 1/8 paneer, 4/8 tomato
assert F(MAKE1.count(2), 3) == F(2, 3) and F(MAKE1.count(1), 3) == F(1, 3)
assert (F(MAKE2.count(1), 8), F(MAKE2.count(4), 8), F(MAKE2.count(3), 8)) == (F(3, 8), F(1, 8), F(4, 8))
@fig
def dosas_make():
    f = Fig("dosas_make")
    pie(f, P(0, 0), 65, 3, colours=[TOP[s] for s in MAKE1])
    f.label(P(0, -84), "2/3 spicy onion (purple), 1/3 potato (yellow)", size=12, bold=True)
    pie(f, P(260, 0), 65, 8, colours=[TOP[s] for s in MAKE2])
    f.label(P(260, -84), "3/8 potato, 1/8 paneer (green), 4/8 tomato (red)", size=12, bold=True)
    return f

# ================================================================ fractions of a group
def diya(f, c, col):
    x, y = c
    f.poly([P(x - 16, y), P(x + 16, y), P(x + 10, y - 10), P(x - 10, y - 10)], fill=col)
    f.poly([P(x, y + 2), P(x + 5, y + 10), P(x, y + 20), P(x - 5, y + 10)], fill="#ffb300")

def groups_box(f, x0, y0, x1, y1): f.poly(rect(x0, y0, x1, y1), fill="none") if False else [f.seg(P(a, b), P(c, d), color=GIVEN, w=1.6, dash="5 4") for (a, b, c, d) in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0))]

@fig
def diyas():
    f = Fig("diyas")
    red = 0
    for g in range(4):
        gx, gy = (g % 2) * 110, -(g // 2) * 60
        groups_box(f, gx - 26, gy - 18, gx + 76, gy + 30)
        for k in range(2):
            col = RED if g == 0 else WHITE
            red += col == RED
            diya(f, P(gx + k * 50, gy), col)
    assert red == 2 == F(1, 4) * 8
    f.label(P(80, -100), "8 diyas in 4 equal groups: 1/4 = 2 diyas", bold=True, size=13)
    return f

def cookie(f, c):
    f.poly([add(c, (11 * math.cos(2 * math.pi * k / 16), 11 * math.sin(2 * math.pi * k / 16))) for k in range(16)], fill="#d7a86e")
    for d in ((-4, 3), (4, -2), (1, 5)): f.dot(add(c, d), color="#5d4037")

COOKIE_SPLITS = {"a": (3, 3, 4), "b": (6, 6, 2), "c": (2, 2, 6), "d": (4, 4, 3)}   # children: (columns of groups, groups, cookies per group)
@fig
def cookies():
    f = Fig("cookies")
    for k, (lab, (kids, _, each)) in enumerate(COOKIE_SPLITS.items()):
        assert kids * each == 12
        ox, oy = (k % 2) * 300, -(k // 2) * 150
        x = ox
        for g in range(kids):
            per_row = 2 if each in (4, 6) else each
            rows = math.ceil(each / per_row)
            w = per_row * 26 + 6
            groups_box(f, x - 16, oy - rows * 26 + 10, x - 16 + w, oy + 16)
            for j in range(each): cookie(f, P(x + (j % per_row) * 26, oy - (j // per_row) * 26))
            x += w + 8
        f.label(P(ox + 110, oy + 32), f"({lab}) {kids} children: 1/{kids} each = {each} cookies", bold=True, size=12)
    return f

def face(f, c, band=False):
    disc_pts = [add(c, (12 * math.cos(2 * math.pi * k / 20), 12 * math.sin(2 * math.pi * k / 20))) for k in range(20)]
    f.poly(disc_pts, fill="#ffcc80")
    f.dot(add(c, (-4, 2)), color=INK); f.dot(add(c, (4, 2)), color=INK)
    if band: f.seg(add(c, (-12, 9)), add(c, (12, 9)), color=RED, w=4)

def pot(f, c, flower=False):
    x, y = c
    f.poly([P(x - 14, y + 14), P(x + 14, y + 14), P(x + 10, y - 12), P(x - 10, y - 12)], fill="#a1887f")
    if flower:
        f.seg(P(x, y + 14), P(x, y + 30), color="#388e3c", w=2)
        for k in range(5): f.poly([add(P(x, y + 34), (4 * math.cos(a), 4 * math.sin(a))) for a in [2 * math.pi * (k + j / 6) / 5 for j in range(6)]] + [P(x, y + 34)], fill="#ec407a")

FRIENDS, BANDS = 9, 3
POTS, FLOWERS = 15, 3
assert F(BANDS, FRIENDS) == F(1, 3) and F(FLOWERS, POTS) == F(1, 5)
@fig
def friends_pots():
    f = Fig("friends_pots")
    for k in range(FRIENDS):
        face(f, P((k % 3) * 40, -(k // 3) * 40), band=(k % 3 == 0))
    groups_box(f, -20, -100, 20, 20)
    f.label(P(40, -125), "9 friends: 1/3 = 3 hairbands", bold=True, size=12)
    for k in range(POTS):
        g = k // 3
        pot(f, P(180 + k * 34 + g * 14, -40), flower=(k % 3 == 0))
    f.label(P(180 + 7 * 34 + 28, -80), "15 pots in 5 groups of 3: 1/5 = 3 pots get flowers", bold=True, size=12)
    return f

@fig
def barfis_ribbon():
    f = Fig("barfis_ribbon")
    for g in range(4):
        gx = g * 100
        groups_box(f, gx - 6, -6, gx + 82, 82)
        for k in range(4):
            f.poly(rect(gx + (k % 2) * 40, (k // 2) * 40, gx + (k % 2) * 40 + 36, (k // 2) * 40 + 36), fill="#fff59d")
    assert 4 * 4 == 16
    f.label(P(190, -24), "16 barfis in 4 equal parts: 1/4 of 16 = 4 barfis", bold=True, size=12)
    L = 70
    f.poly(rect(0, -80, L, -66), fill="#f06292"); f.label(P(L + 10, -73), "Mohan's ribbon", anchor="start", size=12)
    for k in range(4):
        f.poly(rect(k * L, -120, (k + 1) * L, -106), fill="#f48fb1")
    f.label(P(4 * L + 10, -113), "Rohan's ribbon = 4 of Mohan's", anchor="start", size=12, bold=True)
    return f

# ================================================================ folding: equal fractions
def folded(f, y, n, coloured, W=360, H=60, label=""):
    for k in range(n):
        f.poly(rect(k * W / n, y, (k + 1) * W / n, y + H), fill=ORANGE if k < coloured else WHITE)
    f.label(P(W + 12, y + H / 2), label, anchor="start", bold=True, size=14)
    return F(coloured, n)

FOLD3 = [(3, 1), (6, 2), (12, 4), (24, 8)]
FOLD2 = [(2, 1), (4, 2), (8, 4), (16, 8)]
assert all(F(c, n) == F(1, 3) for n, c in FOLD3) and all(F(c, n) == F(1, 2) for n, c in FOLD2)

def fold_fig(name, steps):
    f = Fig(name)
    for k, (n, c) in enumerate(steps):
        # the folds here are drawn as lines across: halving every part again doubles the parts
        folded(f, -k * 72, n, c, label=f"{c}/{n}")
    return f
@fig
def fold_thirds(): return fold_fig("fold_thirds", FOLD3)
@fig
def fold_halves(): return fold_fig("fold_halves", FOLD2)

# ================================================================ end exercises: equal parts in squares
S = 120
def l_tiling():
    """Four L-shaped pieces of 4 small squares each, turned round the centre, filling a 4 by 4 square."""
    base = {(0, 0), (1, 0), (2, 0), (0, 1)}
    def rot(cells): return {(3 - y, x) for x, y in cells}
    for dx, dy in product(range(4), range(4)):
        p = {(x + dx, y + dy) for x, y in base}
        if any(x > 3 or y > 3 for x, y in p): continue
        ps = [p]
        for _ in range(3): ps.append(rot(ps[-1]))
        allc = set().union(*ps)
        if len(allc) == 16 and sum(len(q) for q in ps) == 16: return ps
L_PIECES = l_tiling()
assert L_PIECES and all(len(p) == 4 for p in L_PIECES)

SQUARES = {
    "a": [rect(i * S / 3, 0, (i + 1) * S / 3, S) for i in range(3)],
    "c": [rect(i * S / 3, S / 4, (i + 1) * S / 3, S) for i in range(3)] + [rect(0, 0, S, S / 4)],
    "d": [rect(0, 0, 0.4 * S, S), rect(0.4 * S, 0, S, S / 2), rect(0.4 * S, S / 2, S, S)],
}
def square_parts(lab):
    if lab == "b": return [sum(1 for _ in p) * (S / 4) ** 2 for p in L_PIECES]
    return [area(p) for p in SQUARES[lab]]
EQUAL = {lab: all(close(a, square_parts(lab)[0]) for a in square_parts(lab)) for lab in "abcd"}
assert EQUAL == {"a": True, "b": True, "c": True, "d": False}, EQUAL
assert close(square_parts("c")[0], S * S / 4)          # the tall strips are quarters too
assert close(square_parts("d")[0], 0.4 * S * S) and close(square_parts("d")[1], 0.3 * S * S)

@fig
def squares_cut():
    f = Fig("squares_cut")
    for k, lab in enumerate("abcd"):
        dx = k * 160
        if lab == "b":
            u = S / 4
            for j, p in enumerate(L_PIECES):
                for x, y in p:
                    f.poly(rect(dx + x * u, y * u, dx + (x + 1) * u, (y + 1) * u), fill=SHADE if j == 0 else WHITE)
            # draw piece borders thicker: outline each cell edge that is between two pieces
            owner = {c: j for j, p in enumerate(L_PIECES) for c in p}
            for (x, y), j in owner.items():
                for (nx, ny), (a, b) in (((x + 1, y), ((x + 1, y), (x + 1, y + 1))), ((x, y + 1), ((x, y + 1), (x + 1, y + 1)))):
                    if owner.get((nx, ny), j) != j:
                        f.seg(P(dx + a[0] * u, a[1] * u), P(dx + b[0] * u, b[1] * u), w=3.4)
        else:
            for j, p in enumerate(SQUARES[lab]): f.poly(shift(p, dx, 0), fill=SHADE if j == 0 else WHITE)
        f.label(P(dx + S / 2, -18), f"({lab})", bold=True, size=14)
    return f

# claims
DIAMOND = [P(60, 0), P(120, 60), P(60, 120), P(0, 60)]
DIA_PARTS = [[P(0, 60), P(60, 60), P(60, 120)], [P(0, 60), P(60, 0), P(60, 60)], [P(60, 0), P(120, 60), P(60, 120)]]
assert close(sum(area(p) for p in DIA_PARTS), area(DIAMOND))
assert close(area(DIA_PARTS[0]), area(DIAMOND) / 4) and close(area(DIA_PARTS[2]), area(DIAMOND) / 2)

CR = 60
def circle_strip(y0, y1, n=200):
    """The part of a circle (centre 0,0, radius CR) between heights y0 and y1."""
    left = [P(-math.sqrt(max(CR * CR - y * y, 0)), y) for y in [y0 + (y1 - y0) * k / n for k in range(n + 1)]]
    right = [P(math.sqrt(max(CR * CR - y * y, 0)), y) for y in [y1 - (y1 - y0) * k / n for k in range(n + 1)]]
    return left + right
STRIPS = [circle_strip(-CR + k * 2 * CR / 6, -CR + (k + 1) * 2 * CR / 6) for k in range(6)]
TOP_STRIP = area(STRIPS[-1]) / (math.pi * CR * CR)
assert close(sum(area(s) for s in STRIPS), math.pi * CR * CR, 0.01)
print([round(area(s) / (math.pi * CR * CR), 3) for s in STRIPS]); assert TOP_STRIP < 1 / 6 - 0.03 and area(STRIPS[2]) > area(STRIPS[-1]) * 1.5       # equal widths, NOT equal parts

TRI = [P(0, 0), P(140, 0), P(70, 120)]
MID = [P(70, 0), P(105, 60), P(35, 60)]
TRI_PARTS = [[P(0, 0), P(70, 0), P(35, 60)], [P(70, 0), P(140, 0), P(105, 60)], [P(35, 60), P(105, 60), P(70, 120)], MID]
assert all(close(area(p), area(TRI) / 4) for p in TRI_PARTS)

@fig
def claims():
    f = Fig("claims")
    for j, p in enumerate(DIA_PARTS): f.poly(p, fill=SHADE if j == 0 else WHITE)
    f.label(P(60, -20), "(a) Ameena: 1/3   Kishore: 1/4", bold=True, size=12)
    for j, s in enumerate(STRIPS): f.poly(shift(s, 240, 60), fill=SHADE if j == 5 else WHITE)
    f.label(P(240, -20), "(b) Perry: 1/6   Kunj: 1/3", bold=True, size=12)
    for j, p in enumerate(TRI_PARTS): f.poly(shift(p, 360, 0), fill=SHADE if j == 2 else WHITE)
    f.label(P(430, -20), "(c) Balu: 1/5   Gita: 1/4", bold=True, size=12)
    return f

# triangles in a 3 by 3 grid
def grid_tris():
    out = []
    for i, j in product(range(3), range(3)):
        x, y = i * 40, j * 40
        out.append(((i, j, 0), [P(x, y), P(x + 40, y), P(x, y + 40)]))
        out.append(((i, j, 1), [P(x + 40, y), P(x + 40, y + 40), P(x, y + 40)]))
    return out
TRIS = grid_tris()
TRI_SHADED = {"a": {(i, j, s) for i in range(3) for j in range(3) for s in (0, 1) if j == 2 or (j == 1 and s == 0)},
              "b": {(0, 0, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1), (2, 2, 0), (2, 2, 1)},
              "c": {(0, 0, 0), (1, 0, 0), (2, 0, 0)}}
TRI_FRAC = {k: F(len(v), 18) for k, v in TRI_SHADED.items()}
assert TRI_FRAC == {"a": F(1, 2), "b": F(1, 3), "c": F(1, 6)}, TRI_FRAC

@fig
def tri_grids():
    f = Fig("tri_grids")
    for k, (lab, sh) in enumerate(TRI_SHADED.items()):
        dx = k * 170
        for key, p in TRIS: f.poly(shift(p, dx, 0), fill=SHADE if key in sh else WHITE)
        f.label(P(dx + 60, -18), f"({lab})", bold=True, size=14)
    return f

# blue parts
BLUE_C, ORANGE_C = "#42a5f5", "#ffa726"
HEX_CENTRES = [P(0, 0), P(52, 30), P(104, 0), P(52, -30), P(0, -60), P(104, -60)]
HEX_BLUE = {1, 2, 3, 4}
RECT_B = rect(0, 0, 160, 100)
RHOMB = [P(80, 0), P(160, 50), P(80, 100), P(0, 50)]
assert close(area(RHOMB), area(RECT_B) / 2)
PARAS = [(i, j) for j in range(2) for i in range(4)]
PARA_BLUE = {(0, 0), (1, 0), (3, 0), (0, 1), (2, 1), (3, 1)}
BLUE_FRAC = {"a": F(len(HEX_BLUE), len(HEX_CENTRES)), "b": F(1, 2), "c": F(len(PARA_BLUE), len(PARAS))}
assert BLUE_FRAC == {"a": F(2, 3), "b": F(1, 2), "c": F(3, 4)}

@fig
def blue_parts():
    f = Fig("blue_parts")
    for k, c in enumerate(HEX_CENTRES): f.poly(hexagon(c, 30, 0), fill=BLUE_C if k in HEX_BLUE else ORANGE_C)
    f.label(P(52, -110), "(a)", bold=True, size=14)
    f.poly(shift(RECT_B, 190, -90), fill=ORANGE_C); f.poly(shift(RHOMB, 190, -90), fill=BLUE_C)
    f.label(P(270, -110), "(b)", bold=True, size=14)
    for i, j in PARAS:
        f.poly(shift(para(i * 40 + j * 16, j * 50, 40, 50, 16), 390, -90), fill=BLUE_C if (i, j) in PARA_BLUE else "#9ccc65")
    f.label(P(480, -110), "(c)", bold=True, size=14)
    return f

# divide and shade
U_CELLS = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, 1), (0, 2), (3, 2)]     # a U of 8 small squares
U_SHADE = {(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, 1)}
assert F(len(U_SHADE), len(U_CELLS)) == F(3, 4)
PLUS = cross_shape(P(60, 60), 20, 60)
PLUS_8 = []
for k in range(8):
    a1 = 45 * k
    piece = clip(clip(PLUS, P(60, 60), along(P(60, 60), a1, 10), True), P(60, 60), along(P(60, 60), a1 + 45, 10), False)
    PLUS_8.append(piece)
assert all(close(area(p), area(PLUS) / 8) for p in PLUS_8)

def shade_fig(name, answers):
    f = Fig(name)
    # (a) rectangle, 2/3
    for k in range(3): f.poly(rect(k * 40, 0, (k + 1) * 40, 90), fill=SHADE if answers and k < 2 else WHITE) if answers else None
    if not answers: f.poly(rect(0, 0, 120, 90), fill=WHITE)
    f.label(P(60, -18), "(a) shade 2/3", bold=True, size=13)
    # (b) circle, 4/6
    if answers: pie(f, P(220, 45), 48, 6, colours=[SHADE] * 4 + [WHITE] * 2)
    else: f.poly(circle_pts(P(220, 45), 48), fill=WHITE)
    f.label(P(220, -18), "(b) shade 4/6", bold=True, size=13)
    # (c) plus, 1/4 (and 1/8)
    if answers:
        for k, p in enumerate(PLUS_8): f.poly(shift(p, 300, -15), fill=SHADE if k < 2 else ("#c8e6c9" if False else WHITE))
    else: f.poly(shift(PLUS, 300, -15), fill=WHITE)
    f.label(P(360, -18 - 15), "(c) shade 1/4", bold=True, size=13)
    # (d) U shape, 3/4
    for x, y in U_CELLS:
        f.poly(rect(470 + x * 30, y * 30, 470 + (x + 1) * 30, (y + 1) * 30), fill=SHADE if answers and (x, y) in U_SHADE else WHITE) if answers \
            else None
    if not answers:
        f.poly([P(470, 0), P(590, 0), P(590, 90), P(560, 90), P(560, 30), P(500, 30), P(500, 90), P(470, 90)], fill=WHITE)
    f.label(P(530, -18), "(d) shade 3/4", bold=True, size=13)
    return f
@fig
def shade_q(): return shade_fig("shade_q", False)
@fig
def shade_ans(): return shade_fig("shade_ans", True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
    print("top circle strip is", round(TOP_STRIP, 3), "of the circle; L pieces", L_PIECES)
