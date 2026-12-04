"""Figures for class 3 maths Ch 7, Raksha Bandhan (multiplication and division as equal groups).
Reuses the box, number-line and hop helpers of class3_math_6.py / class3_math_3.py and the disc of
class3_math_4.py. Every picture checks its own numbers: groups count what they draw and assert
groups x size = total, the sharing rounds take away one plate-full each round until nothing is left,
skip-jump hops are asserted to land on the times table, stick tables count the crossings of the
sticks they draw, the spoke picture counts its spokes, and the envelope puzzle checks that cards
1-10 are each used once and every pair multiplies to the number on its envelope."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, line, NL, WHITE, YELLOW, PINK, GREEN, BLUE, ORANGE, GREY
from class3_math_3 import blob, hop
from class3_math_4 import disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, LEAF, GOLD, PURPLE, BROWN = "#e53935", "#43a047", "#ffb300", "#7e57c2", "#8d6e63"

# ---------------------------------------------------------------- little things
def ring(f, x0, y0, x1, y1, color=RED, w=1.8):
    """An outline (no fill) round a group: the box from (x0, y0) to (x1, y1)."""
    for p, q in ((P(x0, y0), P(x1, y0)), (P(x1, y0), P(x1, y1)), (P(x1, y1), P(x0, y1)), (P(x0, y1), P(x0, y0))):
        f.seg(p, q, color=color, w=w)

def flower(f, c, r=6, fill="#f06292"):
    for k in range(5):
        disc(f, along(c, 90 + 72 * k, r), r * 0.75, fill)
    disc(f, c, r * 0.6, GOLD)
    return 1

def bead(f, c): disc(f, c, 4.5, PURPLE); return 1

def thread(f, x, y, length=46, color=RED):
    pts = [P(x + length * i / 12, y + 3 * math.sin(i * math.pi / 3)) for i in range(13)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=color, w=2)
    return 1

def laddoo(f, c, r=9):
    disc(f, c, r, GOLD); f.circle(c, r, color="#e65100", w=1.2); return 1

def katli(f, c, s=7):
    f.poly([add(c, (-s, 0)), add(c, (0, s * 0.7)), add(c, (s, 0)), add(c, (0, -s * 0.7))], fill="#ffe0b2", color=BROWN)
    return 1

def peda(f, c): disc(f, c, 6, "#d7a86e"); f.circle(c, 6, color=BROWN, w=1); return 1

def jalebi(f, c):
    disc(f, c, 7, ORANGE); f.circle(c, 7, color="#e65100", w=1.2); f.circle(c, 3.5, color="#e65100", w=1.2); return 1

def plate(f, c, rx=34, ry=16): blob(f, c, rx, ry, fill="#f3e5f5", color="#9575cd")

SPOTS = [(-16, 3), (0, 3), (16, 3), (-8, -7), (8, -7), (0, -7)]   # up to 5 sweets on a plate
def plate_with(f, c, n, item):
    plate(f, c)
    assert n <= len(SPOTS)
    return sum(item(f, add(c, SPOTS[i])) for i in range(n))

# ---------------------------------------------------------------- 7.1 counting at Gopal's house
@fig
def festival_things():
    f = Fig("festival_things")
    # leaves: a string with 4 bunches of 3
    f.label(P(70, 112), "Leaves", bold=True)
    f.seg(P(0, 90), P(150, 90), color=BROWN, w=2)
    leaves = 0
    for b in range(4):
        x = 18 + b * 38
        for k, ang in enumerate((-30, 0, 30)):
            blob(f, P(x + (k - 1) * 9, 70 - abs(k - 1) * 4), 5, 13, ang, fill=LEAF, color="#1b5e20"); leaves += 1
    assert leaves == 12
    # glasses: a tray of 3 rows of 5
    f.label(P(280, 112), "Glasses", bold=True)
    box(f, 205, 18, 150, 80, fill="#ffe0b2", color=BROWN)
    glasses = 0
    for r in range(3):
        for c in range(5):
            x, y = 222 + c * 29, 30 + r * 24
            f.poly([P(x - 7, y + 9), P(x + 7, y + 9), P(x + 5, y - 7), P(x - 5, y - 7)], fill="#e3f2fd", color="#546e7a"); glasses += 1
    assert glasses == 15
    # pomegranates: 4 baskets of 4
    f.label(P(470, 112), "Pomegranates", bold=True)
    pomes = 0
    for b in range(4):
        x = 400 + b * 46
        f.poly([P(x - 20, 64), P(x + 20, 64), P(x + 15, 36), P(x - 15, 36)], fill="#a1887f", color=BROWN)
        for k in range(4):
            disc(f, P(x - 9 + (k % 2) * 18 - (k // 2) * 0, 70 + (k // 2) * 14 - 4), 8, RED); pomes += 1
    assert pomes == 16
    # flowers: 2 garlands of 5
    f.label(P(650, 112), "Flowers", bold=True)
    fl = 0
    for g in range(2):
        for k in range(5):
            fl += flower(f, P(598 + k * 26, 78 - g * 40), r=6)
    assert fl == 10
    return f

# ---------------------------------------------------------------- 7.2 rakhis
def kit(f, x, y):
    """One Rakhi's material: 1 flower, 2 threads, 4 beads. Returns the three counts."""
    box(f, x, y, 92, 86, fill="#fffde7", color=GOLD)
    fl = flower(f, P(x + 18, y + 64), r=7)
    th = thread(f, x + 38, y + 70) + thread(f, x + 38, y + 56)
    be = sum(bead(f, P(x + 16 + k * 20, y + 20)) for k in range(4))
    return fl, th, be

@fig
def rakhi_kits():
    f = Fig("rakhi_kits")
    tot = [0, 0, 0]
    for i in range(5):
        for j, n in enumerate(kit(f, i * 108, 0)): tot[j] += n
        f.label(P(i * 108 + 46, -16), f"Rakhi {i + 1}", size=13, color=HELP)
    assert tot == [5 * 1, 5 * 2, 5 * 4]
    return f

# ---------------------------------------------------------------- 7.3 laddoo boxes
def laddoo_box(f, x, y, rings=False):
    box(f, x, y, 84, 84, fill="#ffcdd2", color="#c62828")
    n = 0
    for r in range(3):
        for c in range(3):
            n += laddoo(f, P(x + 16 + c * 26, y + 16 + r * 26))
        if rings: ring(f, x + 4, y + 5 + r * 26, x + 80, y + 27 + r * 26, color=GIVEN)
    return n

@fig
def laddoo_box_one():
    f = Fig("laddoo_box_one")
    assert laddoo_box(f, 0, 0) == 3 * 3
    return f

@fig
def laddoo_18():
    f = Fig("laddoo_18")
    a = laddoo_box(f, 0, 0) + laddoo_box(f, 100, 0)
    f.label(P(92, -20), "2 boxes of 9:  9 + 9 = 18", bold=True, color=GIVEN)
    b = laddoo_box(f, 320, 0, rings=True) + laddoo_box(f, 420, 0, rings=True)
    f.label(P(412, -20), "6 rows of 3:  3 + 3 + 3 + 3 + 3 + 3 = 18", bold=True, color=GIVEN)
    assert a == 2 * 9 == b == 6 * 3 == 18
    return f

# ---------------------------------------------------------------- 7.4 sharing
@fig
def share_18_9():
    f = Fig("share_18_9")
    n = 0
    for i in range(9):
        n += plate_with(f, P(i * 78, 0), 2, lambda f, c: laddoo(f, c, 7))
        f.text(P(i * 78, -30), str(i + 1), size=13, color=HELP)
    assert n == 18 and n // 9 == 2
    return f

def tray(name, n, item, plates=0, w=6):
    """A tray with n sweets scattered on it (fixed, not random, positions) and empty plates above."""
    f = Fig(name)
    rows = math.ceil(n / w)
    box(f, 0, 0, w * 46 + 20, rows * 34 + 14, fill="#fff3e0", color=BROWN)
    k = 0
    for r in range(rows):
        for c in range(w):
            if k == n: break
            jx, jy = (k * 37) % 11 - 5, (k * 23) % 9 - 4      # a fixed wobble so it does not look like a grid
            k += item(f, P(24 + c * 46 + (r % 2) * 12 + jx, 24 + r * 34 + jy))
    assert k == n
    for p in range(plates):
        plate(f, P(40 + p * 84, rows * 34 + 50))
    return f

@fig
def katli_tray_20(): return tray("katli_tray_20", 20, lambda f, c: katli(f, c, 11), w=7)
@fig
def katli_tray_16(): return tray("katli_tray_16", 16, lambda f, c: katli(f, c, 11), plates=4)
@fig
def peda_tray_15(): return tray("peda_tray_15", 15, peda, plates=5, w=5)

def share_rounds(name, total, people, item):
    """Round by round: after round r every plate has r sweets and total - r x people are left."""
    f = Fig(name)
    left, r = total, 0
    while left > 0:
        r += 1; left -= people
        y = -r * 62
        f.label(P(-60, y), f"Round {r}", anchor="end", bold=True, size=13)
        got = sum(plate_with(f, P(i * 80, y), r, item) for i in range(people))
        assert got == r * people
        f.label(P(people * 80 - 10, y), f"left: {total} − {got} = {left}", anchor="start", color=GIVEN, bold=True, size=13)
    assert left == 0 and r * people == total
    return f

@fig
def share_20_5(): return share_rounds("share_20_5", 20, 5, katli)
@fig
def share_16_4(): return share_rounds("share_16_4", 16, 4, katli)
@fig
def share_15_5(): return share_rounds("share_15_5", 15, 5, peda)

@fig
def cycles_12():
    f = Fig("cycles_12")
    wheels = 0
    for i in range(6):
        x = i * 100
        for dx in (0, 48):
            f.circle(P(x + dx, 0), 17, color=INK, w=2.2); f.dot(P(x + dx, 0)); wheels += 1
        f.seg(P(x, 0), P(x + 24, 26), w=2.4, color=GIVEN); f.seg(P(x + 24, 26), P(x + 48, 0), w=2.4, color=GIVEN)
        f.seg(P(x + 16, 30), P(x + 32, 30), w=2.4)
        f.text(P(x + 24, -32), f"cycle {i + 1}", size=12, color=HELP)
    assert wheels == 12 and wheels // 2 == 6
    return f

@fig
def jalebi_plates():
    f = Fig("jalebi_plates")
    n = sum(plate_with(f, P(i * 80, 0), 4, jalebi) for i in range(6))
    assert n == 6 * 4 == 24
    return f

# ---------------------------------------------------------------- 7.5 plants: the same array two ways
def dots(f, x0, y0, cols=8, rows=6, s=16):
    for r in range(rows):
        for c in range(cols):
            disc(f, P(x0 + c * s, y0 - r * s), 3.6, BLUEDOT)
    return cols * rows

BLUEDOT = "#1e88e5"

@fig
def plants_groups():
    f = Fig("plants_groups")
    s = 16
    groups = []
    for k, (title, gw, gh) in enumerate((("8 groups of 6 = 8 × 6", 1, 6), ("6 groups of 8 = 6 × 8", 8, 1), ("12 groups of 4 = 12 × 4", 2, 2))):
        x0 = k * 190
        n = dots(f, x0, 0)
        count = 0
        for gy in range(0, 6, gh):
            for gx in range(0, 8, gw):
                ring(f, x0 + gx * s - 6, -(gy + gh - 1) * s - 6, x0 + (gx + gw - 1) * s + 6, -gy * s + 6, w=1.4); count += 1
        assert n == 48 and count * gw * gh == 48
        groups.append(count)
        f.label(P(x0 + 56, -110), title, bold=True, size=13, color=GIVEN)
    assert groups == [8, 6, 12]
    return f

# ---------------------------------------------------------------- 7.6 chickens: the times-2 table
def chicks(name, shown):
    """Row r has r pairs of chicks; the label is filled in for the first `shown` rows."""
    f = Fig(name)
    for r in range(1, 11):
        y = -r * 24
        n = 0
        for p in range(r):
            for d in (0, 11):
                disc(f, P(p * 30 + d, y), 5, "#fdd835"); f.circle(P(p * 30 + d, y), 5, color="#f57f17", w=1); n += 1
        assert n == r * 2
        f.label(P(10 * 30 + 20, y), f"{r} × 2 = {n}" if r <= shown else f"{r} × 2 = ?", anchor="start", bold=True,
                size=13, color=GIVEN if r <= shown else ASK)
    return f

@fig
def chicks_stairs_q(): return chicks("chicks_stairs_q", 3)
@fig
def chicks_stairs(): return chicks("chicks_stairs", 10)

# ---------------------------------------------------------------- 7.7 skip jumping
def skip(name, b, step, end, labelled=None, width=620, big=1):
    f, nl = line(name, 0, b, 1, big, labelled=labelled, width=width)
    v = 0
    while v + step <= end:
        hop(nl, v, v + step, "+" + str(step)); v += step
        f.dot(P(nl.x(v), nl.y), color=ASK)
    assert v == end and end % step == 0
    return f

@fig
def track_skip3_q(): return skip("track_skip3_q", 30, 3, 9)
@fig
def track_skip3(): return skip("track_skip3", 30, 3, 30)
@fig
def track_skip6(): return skip("track_skip6", 30, 6, 30)
@fig
def line_skip4(): return skip("line_skip4", 50, 4, 48, labelled=set(range(0, 51, 4)), width=1000)
@fig
def gopal_9_q(): return skip("gopal_9_q", 50, 9, 27, labelled={0, 9, 18, 27, 50}, width=1000)
@fig
def gopal_9_ans(): return skip("gopal_9_ans", 50, 9, 45, labelled={0, 9, 18, 27, 36, 45, 50}, width=1000)
@fig
def frog_7(): return skip("frog_7", 50, 7, 49, labelled=set(range(0, 50, 7)) | {50}, width=1000)

@fig
def frog_back_7():
    f, nl = line("frog_back_7", 0, 50, 1, 1, labelled={50, 43, 36, 29, 22, 15, 8, 1, 0}, width=1000)
    v = 50
    while v - 7 >= 0:
        hop(nl, v, v - 7, "−7"); v -= 7
    f.dot(P(nl.x(v), nl.y), color=ASK)
    assert v == 1 and v - 7 < 0
    return f

@fig
def flower_12():
    f = Fig("flower_12")
    for k, step in enumerate((6, 4, 3, 2)):
        nl = NL(f, 0, 12, 360, y=-k * 86)
        for v in range(13): nl.tick(v, str(v), True)
        v, n = 0, 0
        while v < 12: hop(nl, v, v + step, "+" + str(step)); v += step; n += 1
        assert v == 12 and n * step == 12
        flower(f, P(nl.x(12), nl.y + 14), r=6)
        f.label(P(390, nl.y + 10), f"jumps of {step}: {n} jumps", anchor="start", bold=True, size=13,
                color=ANS if k == 0 else GIVEN)
    return f

@fig
def roro_toto():
    f = Fig("roro_toto")
    for k, (who, steps) in enumerate((("Roro", [3] * 6), ("Toto", [2, 4, 3, 5, 1, 3]))):
        nl = NL(f, 0, 18, 540, y=-k * 96)
        for v in range(19): nl.tick(v, str(v), True)
        v = 0
        for s in steps: hop(nl, v, v + s, "+" + str(s)); v += s
        assert v == 18 and len(steps) == 6
        f.label(P(-24, nl.y + 10), who, anchor="end", bold=True)
    return f

# ---------------------------------------------------------------- 7.8 tables with sticks
def stick_grid(f, x0, y0, rows, cols, gap=22):
    """rows sticks lying across, cols sticks standing up; a red dot where two sticks cross."""
    across = [(P(x0 - 14, y0 - r * gap), P(x0 + (cols - 1) * gap + 14, y0 - r * gap)) for r in range(rows)]
    up = [(P(x0 + c * gap, y0 + 14), P(x0 + c * gap, y0 - (rows - 1) * gap - 14)) for c in range(cols)]
    for p, q in across + up: f.seg(p, q, color="#e0b56a", w=5)
    n = 0
    for (a, b) in across:
        for (c, d) in up:
            x, y = c[0], a[1]          # a crossing exists when the upright stick's x lies on the lying stick
            if a[0] <= x <= b[0] and d[1] <= y <= c[1]:
                f.dot(P(x, y), color=RED); n += 1
    return n

@fig
def sticks_mithu():
    f = Fig("sticks_mithu")
    assert stick_grid(f, 0, 0, 4, 3) == 12
    return f

@fig
def sticks_times5():
    f = Fig("sticks_times5")
    for k in range(1, 4):
        x0 = (k - 1) * 150
        n = stick_grid(f, x0, 0, 5, k)
        assert n == k * 5
        f.label(P(x0 + (k - 1) * 11, -120), f"{k} × 5 = {n}", bold=True, color=GIVEN)
    return f

@fig
def sticks_6x7():
    f = Fig("sticks_6x7")
    assert stick_grid(f, 0, 0, 6, 7) == 42
    return f

# ---------------------------------------------------------------- 7.10 spokes
def wheel(f, c, spokes=5, r=14):
    f.circle(c, r, color=INK, w=2)
    for k in range(spokes): f.seg(c, along(c, 90 + 360 * k / spokes, r), color=GIVEN, w=1.4)
    return spokes

@fig
def spokes_20():
    f = Fig("spokes_20")
    total = 0
    for row in range(2):
        n = sum(wheel(f, P(i * 36, -row * 50)) for i in range(10))
        assert n == 10 * 5
        f.label(P(10 * 36, -row * 50), f"10 × 5 = {n}", anchor="start", bold=True, size=13, color=GIVEN)
        total += n
    assert total == 20 * 5 == 100
    return f

# ---------------------------------------------------------------- 7.12 sea-shells
@fig
def necklace_bar():
    f = Fig("necklace_bar")
    s, left = 4, 112
    for k in range(4):
        box(f, k * 28 * s, 0, 28 * s, 34, fill=(PINK, BLUE, GREEN, YELLOW)[k])
        f.text(P(k * 28 * s + 14 * s, 17), "28", bold=True, size=14)
        left -= 28
        f.text(P((k + 1) * 28 * s, -16), str(left), size=13, color=GIVEN, bold=True)
    f.text(P(0, -16), "112", size=13, color=GIVEN, bold=True)
    f.label(P(0, 52), "112 shells: take 28 for each necklace", anchor="start", bold=True, size=13)
    assert left == 0 and 4 * 28 == 112
    return f

# ---------------------------------------------------------------- jars of cookies (exercise 1a)
@fig
def cookie_jars():
    f = Fig("cookie_jars")
    n = 0
    for j in range(5):
        x = j * 80
        box(f, x, 0, 60, 70, fill="#e3f2fd", color="#546e7a")
        box(f, x + 8, 70, 44, 10, fill="#90a4ae", color="#546e7a")
        for k in range(4):
            disc(f, P(x + 18 + (k % 2) * 24, 20 + (k // 2) * 28), 9, "#bcaaa4"); n += 1
    assert n == 5 * 4 == 20
    return f

# ---------------------------------------------------------------- the envelope puzzle
ENVELOPES = [7, 18, 32, 20, 45]
CARDS = {7: (1, 7), 18: (3, 6), 32: (4, 8), 20: (2, 10), 45: (5, 9)}

def envelope(f, x, y, n):
    box(f, x, y, 90, 56, fill="#fff8e1", color=BROWN)
    f.seg(P(x, y + 56), P(x + 45, y + 26), color=BROWN, w=1.6); f.seg(P(x + 45, y + 26), P(x + 90, y + 56), color=BROWN, w=1.6)
    f.text(P(x + 45, y + 10), str(n), bold=True, size=16, color=GIVEN)

def card(f, x, y, n):
    box(f, x, y, 28, 34, fill=WHITE, color=INK); f.text(P(x + 14, y + 17), str(n), bold=True, size=14)

def envelopes(name, show):
    f = Fig(name)
    used = []
    for i, n in enumerate(ENVELOPES):
        x = i * 112
        envelope(f, x, 0, n)
        a, b = CARDS[n]
        assert a * b == n
        if show or n == 45:
            card(f, x + 12, -46, a); card(f, x + 50, -46, b)
        used += [a, b]
    assert sorted(used) == list(range(1, 11))
    # and the answer is the only one: no other way of pairing 1-10 gives these five products
    def ways(left, todo):
        if not todo: return 1
        n = todo[0]
        return sum(ways(left - {a, n // a}, todo[1:]) for a in left if n % a == 0 and n // a in left and a < n // a)
    assert ways(set(range(1, 11)), ENVELOPES) == 1
    return f

@fig
def envelopes_q(): return envelopes("envelopes_q", False)
@fig
def envelopes_ans(): return envelopes("envelopes_ans", True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
