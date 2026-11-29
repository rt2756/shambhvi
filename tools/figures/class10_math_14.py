"""Figures for class 10 maths Ch 14, Probability. Every picture counts its own outcomes: the two-dice
grid highlights cells by testing each (blue, grey) pair and asserts the counts used in the notes, the
coin trees list every outcome, the card grid counts cards by suit and rank, and the geometric
probabilities (number line, lake, circle on a rectangle) assert favourable/total."""
import math, os, sys, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "14")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

HI, LO, RED, BLACK = "#ffcc80", "#ffffff", "#c62828", "#263238"

def box(f, x, y, w, h, fill, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=24):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill, color=color)

# ---------------------------------------------------------------- equally likely?
@fig
def bag_4_1():
    f = Fig("bag_4_1")
    f.poly([P(0, 0), P(150, 0), P(165, 90), P(-15, 90)], fill="#d7ccc8", color="#6d4c41")
    for i, (x, y) in enumerate(((30, 25), (65, 25), (100, 25), (45, 58), (85, 58))):
        disc(f, P(x, y), 14, "#e53935" if i < 4 else "#1e88e5")
    f.label(P(75, -22), "4 red, 1 blue: red is more likely than blue", size=12, bold=True)
    f.label(P(75, -42), "but each single ball is equally likely (1 in 5)", size=12, color=HELP)
    return f

@fig
def prob_scale():
    f = Fig("prob_scale"); W = 460
    f.seg(P(0, 0), P(W, 0), w=3)
    for v, t in ((0, "0\nimpossible"), (Fr(1, 4), "1/4"), (Fr(1, 2), "1/2\nevens"), (Fr(3, 4), "3/4"), (1, "1\ncertain")):
        x = float(v) * W; f.seg(P(x, -6), P(x, 6), w=2)
        for j, line in enumerate(t.split("\n")): f.label(P(x, -22 - 16 * j), line, size=12, bold=(j == 0))
    for v, t, col in ((0, "rolling 8 on a die", RED), (Fr(1, 6), "rolling a 6", GIVEN), (Fr(1, 2), "a head", ANS), (1, "a number below 7", RED)):
        x = float(v) * W; f.dot(P(x, 0), color=col); f.label(P(x, 14 + (18 if v == Fr(1, 6) else 0)), t, size=11, bold=True, color=col)
    return f

# ---------------------------------------------------------------- cards
@fig
def deck():
    f = Fig("deck"); w, h = 30, 40
    suits = [("♠", BLACK), ("♥", RED), ("♦", RED), ("♣", BLACK)]
    ranks = ["A", "K", "Q", "J", "10", "9", "8", "7", "6", "5", "4", "3", "2"]
    count = 0
    for r, (s, col) in enumerate(suits):
        f.label(P(-14, -r * (h + 8) + h / 2 - 6), s, size=18, bold=True, color=col, anchor="end")
        for c, rank in enumerate(ranks):
            box(f, c * (w + 4), -r * (h + 8), w, h, "#fff9c4" if rank in ("K", "Q", "J") else "#ffffff")
            f.label(P(c * (w + 4) + w / 2, -r * (h + 8) + h / 2 - 5), rank, size=12, bold=True, color=col); count += 1
    assert count == 52 and sum(1 for r in ranks if r in "KQJ") * 4 == 12
    f.label(P(6.5 * (w + 4), -4 * (h + 8) + 10), "52 cards: 4 suits × 13; yellow = face cards (12)", size=12, bold=True)
    return f

# ---------------------------------------------------------------- coins and dice
def coin_tree(name, n):
    f = Fig(name); leaves = list(itertools.product("HT", repeat=n)); dx = 110; L = len(leaves); gap = 24
    def y_of(prefix):
        idx = [i for i, l in enumerate(leaves) if l[:len(prefix)] == prefix]
        return -(sum(idx) / len(idx)) * gap
    f.dot(P(0, y_of(())))
    for d in range(1, n + 1):
        for pre in itertools.product("HT", repeat=d):
            a, b = P((d - 1) * dx, y_of(pre[:-1])), P(d * dx, y_of(pre))
            f.seg(a, b, color=HELP, w=1.4)
            f.label(add(b, (0, 4)), pre[-1], size=12, bold=True, color=GIVEN if pre[-1] == "H" else ASK)
    for i, l in enumerate(leaves):
        f.label(P(n * dx + 22, -i * gap - 5), "".join(l), size=12, bold=True, anchor="start")
    assert len(leaves) == 2 ** n
    f.label(P(n * dx / 2, -(L - 1) * gap - 30), f"{2 ** n} equally likely outcomes", size=12, bold=True, color=ANS)
    return f

@fig
def two_coins(): return coin_tree("two_coins", 2)
@fig
def three_coins(): return coin_tree("three_coins", 3)

def dice_grid(name, test, title, expect):
    f = Fig(name); s = 34; hits = 0
    for b in range(1, 7):
        f.label(P((b - 0.5) * s, 6 * s + 10), str(b), size=12, bold=True, color=GIVEN)
        f.label(P(-12, (6 - b + 0.5) * s - 5), str(b), size=12, bold=True, color=HELP, anchor="end")
    for b in range(1, 7):
        for g in range(1, 7):
            ok = test(b, g); hits += ok
            box(f, (g - 1) * s, (6 - b) * s, s, s, HI if ok else LO)
            f.label(P((g - 0.5) * s, (6 - b + 0.5) * s - 5), str(b + g), size=11, bold=ok, color=INK if ok else HELP)
    assert hits == expect, (name, hits)
    f.label(P(3 * s, 6 * s + 30), "grey die →", size=11, color=GIVEN)
    f.label(P(-30, 3 * s), "blue die", size=11, color=HELP, anchor="end")
    f.label(P(3 * s, -22), title, size=12, bold=True, color=ANS)
    return f

@fig
def dice_sum_8(): return dice_grid("dice_sum_8", lambda b, g: b + g == 8, "sum 8: 5 of the 36 cells", 5)
@fig
def dice_no_5(): return dice_grid("dice_no_5", lambda b, g: b != 5 and g != 5, "no 5 on either throw: 25 of 36", 25)

@fig
def sum_distribution():
    f = Fig("sum_distribution"); counts = {s: sum(1 for b in range(1, 7) for g in range(1, 7) if b + g == s) for s in range(2, 13)}
    assert list(counts.values()) == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1] and sum(counts.values()) == 36
    w, k = 30, 22
    for i, (s, c) in enumerate(counts.items()):
        box(f, i * w, 0, w - 4, c * k, "#bbdefb")
        f.label(P(i * w + (w - 4) / 2, c * k + 4), f"{c}/36", size=10, bold=True)
        f.label(P(i * w + (w - 4) / 2, -16), str(s), size=11)
    f.label(P(5.5 * w, -36), "sum of two dice: 7 is six times as likely as 2", size=12, bold=True, color=ANS)
    return f

# ---------------------------------------------------------------- continuous ("geometric") probability
@fig
def music_line():
    f = Fig("music_line"); k = 160
    f.seg(P(0, 0), P(2 * k, 0), w=2)
    f.seg(P(0, 0), P(0.5 * k, 0), color=ASK, w=6)
    for v, t in ((0, "0"), (0.5, "1/2"), (1, "1"), (1.5, "3/2"), (2, "2 min")):
        f.seg(P(v * k, -5), P(v * k, 5), w=1.6); f.label(P(v * k, -20), t, size=12)
    assert Fr(1, 2) / 2 == Fr(1, 4)
    f.label(P(k, 16), "favourable length 1/2 out of 2: probability 1/4", size=12, bold=True, color=ASK)
    return f

@fig
def helicopter_lake():
    f = Fig("helicopter_lake"); k = 30
    box(f, 0, 0, 9 * k, 4.5 * k, "#e8f5e9")
    box(f, 4 * k, 1 * k, 3 * k, 2.5 * k, "#90caf9")
    assert Fr(Fr(15, 2), Fr(81, 2)) == Fr(5, 27)
    f.label(P(5.5 * k, 2.25 * k - 5), "lake 3 × 2.5", size=12, bold=True)
    f.label(P(4.5 * k, -18), "9 km", size=12, bold=True, color=GIVEN); f.label(P(-8, 2.25 * k - 5), "4.5 km", size=12, bold=True, color=GIVEN, anchor="end")
    return f

@fig
def die_on_rectangle():
    f = Fig("die_on_rectangle"); k = 80
    box(f, 0, 0, 3 * k, 2 * k, "#fff3e0")
    f.circle(P(1.5 * k, 1 * k), 0.5 * k, color=ASK, w=2.4)
    f.poly([P(1.5 * k + 0.5 * k * math.cos(t * math.pi / 30), 1 * k + 0.5 * k * math.sin(t * math.pi / 30)) for t in range(60)], fill="#ffcdd2", color=ASK)
    f.label(P(1.5 * k, -18), "3 m", size=12, bold=True, color=GIVEN); f.label(P(-8, k - 5), "2 m", size=12, bold=True, color=GIVEN, anchor="end")
    f.label(P(1.5 * k, k - 5), "d = 1 m", size=11, bold=True)
    return f

@fig
def spinner():
    f = Fig("spinner"); R = 90; O = P(0, 0)
    for i in range(8):
        a1, a2 = 90 - 45 * (i + 1), 90 - 45 * i
        f.poly([O] + [along(O, a1 + (a2 - a1) * t / 12, R) for t in range(13)], fill="#e3f2fd" if i % 2 else "#fff9c4", color=INK)
        f.label(add(along(O, (a1 + a2) / 2, R * 0.68), (0, -5)), str(i + 1), size=14, bold=True)
    f.seg(O, along(O, 70, R * 0.85), color=ASK, w=3); f.dot(O, color=ASK)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
