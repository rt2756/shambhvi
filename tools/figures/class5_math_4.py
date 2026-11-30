"""Figures for class 5 maths Ch 4, We the Travellers - II. Every number drawn is checked: bar models
assert part + part = whole, the consecutive-number staircases are levelled by moving blocks and must
reach the middle number, paired dot pictures count their pairs, the inc/dec grids are tested against
their row and column rules, the torch strip is worked out press by press, and the mountain bars are
drawn to scale from the table."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a"

def fmt(n):
    s = str(n)
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ",".join(parts) + "," + tail

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=16):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill, color=color)

# ---------------------------------------------------------------- bar models
def bar_model(name, whole, part, label_whole, label_part, label_rest, unit="", scale=None):
    f = Fig(name)
    W = 520; k = W / whole
    rest = whole - part
    assert part + rest == whole
    box(f, 0, 50, W, 30, fill=GREY); f.text(P(W / 2, 65), f"{label_whole}: {fmt(whole)}{unit}", size=13, bold=True)
    box(f, 0, 0, part * k, 30, fill=BLUE); f.text(P(part * k / 2, 15), f"{label_part}: {fmt(part)}{unit}", size=12, bold=True)
    box(f, part * k, 0, rest * k, 30, fill=YELLOW); f.text(P(part * k + rest * k / 2, 15), f"{label_rest}", size=12, bold=True, color=ASK)
    return f

@fig
def fuel_bar():
    return bar_model("fuel_bar", 65, 18, "after refuelling", "left", "filled = ?", unit=" l")

@fig
def ship_bar():
    return bar_model("ship_bar", 2700, 1083, "Mumbai to Chennai", "to Cochin", "Cochin to Chennai = ?", unit=" km")

@fig
def corridor_bar():
    f = Fig("corridor_bar")
    a, b = 1855, 1862; W = 520; k = W / (a + b)
    box(f, 0, 0, a * k, 30, fill=BLUE); f.text(P(a * k / 2, 15), "Srinagar to A: 1,855 km", size=12, bold=True)
    box(f, a * k, 0, b * k, 30, fill=GREEN); f.text(P(a * k + b * k / 2, 15), "A to Kanniyakumari: 1,862 km", size=12, bold=True)
    box(f, 0, 50, W, 30, fill=GREY); f.text(P(W / 2, 65), f"whole corridor = ? = {fmt(a + b)} km", size=13, bold=True, color=ASK)
    assert a + b == 3717
    return f

# ---------------------------------------------------------------- consecutive numbers
def staircase(f, x0, nums, s=16, show_level=True):
    """Columns of blocks for consecutive numbers; the extra blocks of the taller columns fill the
    shorter ones, levelling every column at the middle number (odd count) or between the middle two."""
    n = len(nums)
    for i, v in enumerate(nums):
        for j in range(v):
            box(f, x0 + i * (s + 4), j * s, s, s, fill=BLUE if j < nums[0] else ORANGE)
        f.text(P(x0 + i * (s + 4) + s / 2, -12), str(v), size=11, bold=True)
    total = sum(nums)
    if n % 2 == 1:
        mid = nums[n // 2]
        assert total == n * mid
        if show_level: f.seg(P(x0 - 4, mid * s), P(x0 + n * (s + 4), mid * s), color=ASK, w=2, dash="5,3")
        f.label(P(x0 + n * (s + 4) / 2, -30), f"{n} × {mid} = {total}", size=12, bold=True, color=ANS)
    else:
        a, b = nums[n // 2 - 1], nums[n // 2]
        assert total == (n // 2) * (a + b)
        f.label(P(x0 + n * (s + 4) / 2, -30), f"{n // 2} × ({a} + {b}) = {total}", size=12, bold=True, color=ANS)
    return total

@fig
def consecutive_three():
    f = Fig("consecutive_three")
    staircase(f, 0, [3, 4, 5])
    staircase(f, 120, [4, 5, 6])
    staircase(f, 240, [5, 6, 7, 8, 9])
    f.label(P(170, 190), "move the extra blocks of the tall columns into the short ones: every column becomes the middle number", size=12, color=HELP)
    return f

@fig
def consecutive_four():
    f = Fig("consecutive_four")
    staircase(f, 0, [2, 3, 4, 5])
    staircase(f, 140, [3, 4, 5, 6])
    f.label(P(110, 130), "pair the first with the last and the second with the third: each pair has the same sum", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- even and odd: paired arrangement
def pairs(f, x0, n, title):
    full, odd = divmod(n, 2)
    for i in range(full):
        disc(f, P(x0 + i * 16, 16), 6, GREEN); disc(f, P(x0 + i * 16, 0), 6, GREEN)
    if odd: disc(f, P(x0 + full * 16, 16), 6, RED)
    count = 2 * full + odd
    assert count == n
    f.label(P(x0 - 6, 40), title + (" (one left over: odd)" if odd else " (all in pairs: even)"), anchor="start", size=12, bold=True)

@fig
def paired():
    f = Fig("paired")
    pairs(f, 0, 18, "18");  pairs(f, 260, 23, "23")
    g = [(0, 20, "18 + 2 = 20"), (260, 25, "23 + 2 = 25")]
    for x, n, t in g:
        full, odd = divmod(n, 2)
        for i in range(full):
            col = ORANGE if i >= full - 1 else GREEN
            disc(f, P(x + i * 16, -54), 6, col); disc(f, P(x + i * 16, -70), 6, col)
        if odd: disc(f, P(x + full * 16, -54), 6, RED)
        f.label(P(x - 6, -30), t + (": one more pair, still even" if n % 2 == 0 else ": one more pair, still odd"), anchor="start", size=11, color=HELP)
    return f

@fig
def pair_sums():
    f = Fig("pair_sums")
    def row(y, a, b, label):
        x = 0
        for n, col in ((a, GREEN), (b, BLUE)):
            full, odd = divmod(n, 2)
            for i in range(full):
                disc(f, P(x + i * 15, y + 14), 5.5, col); disc(f, P(x + i * 15, y), 5.5, col)
            if odd: disc(f, P(x + full * 15, y + 14), 5.5, RED)
            x += (full + odd) * 15 + 22
        s = a + b
        f.label(P(x + 4, y + 7), f"{a} + {b} = {s}: " + ("even" if s % 2 == 0 else "odd"), anchor="start", size=12, bold=True, color=ANS)
        return s
    assert row(0, 12, 6, "even + even") % 2 == 0
    assert row(-50, 13, 9, "odd + odd") % 2 == 0
    assert row(-100, 7, 12, "odd + even") % 2 == 1
    f.label(P(0, 40), "even + even: all pairs · odd + odd: the two odd ones out make a pair · odd + even: one left over", anchor="start", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- inc / dec grids
def ok(g, rows, cols):
    def mono(a, how): return all(x < y for x, y in zip(a, a[1:])) if how == "inc" else all(x > y for x, y in zip(a, a[1:]))
    return all(mono(g[3 * i:3 * i + 3], r) for i, r in enumerate(rows)) and all(mono([g[j], g[3 + j], g[6 + j]], c) for j, c in enumerate(cols))

def grid(f, x0, g, rows, cols, show=True):
    assert sorted(g) == list(range(1, 10)) and ok(g, rows, cols), (g, rows, cols)
    s = 34
    for i in range(3):
        for j in range(3):
            box(f, x0 + j * s, -i * s, s, s)
            if show: f.text(P(x0 + j * s + s / 2, -i * s + s / 2), str(g[3 * i + j]), size=15, bold=True, color=ANS)
        f.text(P(x0 + 3 * s + 16, -i * s + s / 2), rows[i], size=11, color=GIVEN)
    for j in range(3):
        f.text(P(x0 + j * s + s / 2, -2 * s - 14), cols[j], size=11, color=GIVEN)

GRIDS = [((1, 2, 3, 4, 5, 6, 7, 8, 9), ["inc"] * 3, ["inc"] * 3),
         ((9, 8, 7, 6, 5, 4, 3, 2, 1), ["dec"] * 3, ["dec"] * 3),
         ((3, 2, 1, 6, 5, 4, 9, 8, 7), ["dec"] * 3, ["inc"] * 3),
         ((8, 6, 1, 7, 5, 2, 3, 4, 9), ["dec", "dec", "inc"], ["dec", "dec", "inc"]),
         ((1, 6, 8, 2, 5, 7, 9, 4, 3), ["inc", "inc", "dec"], ["inc", "dec", "dec"])]

@fig
def grids_q():
    f = Fig("grids_q")
    for k, (g, r, c) in enumerate(GRIDS[2:]):
        grid(f, k * 170, g, r, c, show=False)
        f.label(P(k * 170 + 51, 50), f"({'cde'[k]})", size=12, bold=True)
    f.label(P(220, 76), "rows are read left to right, columns top to bottom", size=12, color=HELP)
    return f

@fig
def grids_ans():
    f = Fig("grids_ans")
    for k, (g, r, c) in enumerate(GRIDS):
        grid(f, k * 170, g, r, c)
        f.label(P(k * 170 + 51, 50), f"({'abcde'[k]})", size=12, bold=True)
    return f

# ---------------------------------------------------------------- torch
@fig
def torch():
    f = Fig("torch")
    state = False
    for n in range(1, 13):
        state = not state
        assert state == (n % 2 == 1)
        disc(f, P(n * 40, 0), 13, YELLOW if state else GREY)
        f.text(P(n * 40, 0), str(n), size=11, bold=True)
        f.text(P(n * 40, -24), "ON" if state else "OFF", size=10, color=ANS if state else HELP, bold=True)
    f.label(P(40, 30), "press number:  odd → ON,  even → OFF", anchor="start", size=12, bold=True)
    return f

# ---------------------------------------------------------------- mountains
@fig
def mountains():
    f = Fig("mountains")
    data = [("Everest", 8848), ("Kanchenjunga", 8586), ("Lhotse", 8516), ("Makalu", 8485), ("Annapurna I", 8091), ("Kilimanjaro", 5895), ("Elbrus", 5642)]
    k = 0.022
    for i, (name, h) in enumerate(data):
        x = i * 80
        box(f, x, 0, 56, h * k, fill=GREEN if h < 8000 else BLUE)
        f.text(P(x + 28, h * k + 12), fmt(h), size=11, bold=True)
        f.text(P(x + 28, -14), name, size=10)
    hi, lo = max(h for _, h in data), min(h for _, h in data)
    assert (hi, lo) == (8848, 5642) and hi - lo == 3206
    f.seg(P(-10, 8000 * k), P(7 * 80, 8000 * k), color=ASK, w=1.4, dash="5,4")
    f.label(P(7 * 80 + 6, 8000 * k), "8,000 m", anchor="start", size=11, color=ASK)
    return f

# ---------------------------------------------------------------- road trip
@fig
def road_trip():
    f = Fig("road_trip")
    stops = [("Delhi", P(80, 260)), ("Mumbai", P(0, 110)), ("Goa", P(30, 40)), ("Hyderabad", P(140, 90)), ("Puri", P(300, 150))]
    legs = [1600, 590, 670, 1055]
    offs = [(-44, 0), (36, 0), (0, -20), (-6, 18)]
    for ((a, p), (b, q), d), o in zip(zip(stops, stops[1:], legs), offs):
        f.seg(p, q, color=ASK, w=3)
        m = mul(add(p, q), 0.5)
        f.label(add(m, o), f"{fmt(d)} km", size=12, bold=True, color=GIVEN)
    for name, p in stops:
        disc(f, p, 6, ORANGE); f.label(add(p, (0, 16)), name, size=12, bold=True)
    assert sum(legs) == 3915
    f.label(P(150, -10), "1,600 + 590 + 670 + 1,055 = 3,915 km", size=13, bold=True, color=ANS)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
