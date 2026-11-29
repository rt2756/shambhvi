"""Figures for class 10 maths Ch 5, Arithmetic Progressions. Every picture is built from its AP and
asserts the numbers it shows: rung lengths step by the common difference, bar pictures add up to the
sum formula, Gauss's two staircases fill an n × (first + last) rectangle, the semicircle spiral, the
log pile, the potato race and the terrace steps all assert the answers used in the notes."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, PINK, ORANGE, BROWN = "#90caf9", "#fff59d", "#a5d6a7", "#f8bbd0", "#ffcc80", "#bcaaa4"

def rect(f, x, y, w, h, fill, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def ap(a, d, n): return [a + k * d for k in range(n)]

def num(v):
    v = Fr(v)
    s = str(v.numerator) if v.denominator == 1 else f"{float(v):g}"
    return s.replace("-", "−")

def disc(f, c, r, fill, color=INK, n=20):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill, color=color)

# ---------------------------------------------------------------- 5.1 patterns
def ladder(name, lengths, gap, u, note=None):
    f = Fig(name); H = gap * (len(lengths) - 1)
    L = max(lengths)
    for side in (-1, 1):
        f.seg(P(side * (L / 2 + 6) * u, -10), P(side * (lengths[-1] / 2 + 6) * u, H + 10), color=BROWN, w=4)
    for k, l in enumerate(lengths):
        y = k * gap
        f.seg(P(-l / 2 * u, y), P(l / 2 * u, y), color="#6d4c41", w=4)
        f.label(P((L / 2 + 10) * u, y - 5), f"{num(l)} cm", anchor="start", size=12, bold=True, color=GIVEN)
    diffs = {lengths[k + 1] - lengths[k] for k in range(len(lengths) - 1)}
    assert len(diffs) == 1
    if note: f.label(P(0, -32), note, size=12, bold=True, color=ANS)
    return f

@fig
def ladder_rungs(): return ladder("ladder_rungs", ap(45, -2, 8), 26, 3, "each rung 2 cm shorter: 45, 43, 41, …, 31")

@fig
def squares_123():
    f = Fig("squares_123"); u = 18; x = 0
    for n in range(1, 5):
        for i in range(n):
            for j in range(n): rect(f, x + i * u, j * u, u, u, YELLOW)
        f.label(P(x + n * u / 2, -18), f"{n * n}", size=13, bold=True)
        x += n * u + 26
    assert [n * n for n in range(1, 5)] == [1, 4, 9, 16]
    f.label(P(x / 2 - 13, -40), "differences 3, 5, 7: not the same, so not an AP", size=12, color=ASK)
    return f

def jumps(name, a, d, n, lo, hi, u=26, color=GIVEN):
    f = Fig(name); terms = ap(a, d, n)
    f.seg(P(lo * u, 0), P(hi * u, 0), w=1.6)
    for t in range(lo, hi + 1):
        f.seg(P(t * u, -4), P(t * u, 4), color=HELP, w=1)
        f.text(P(t * u, -18), str(t).replace("-", "−"), size=10, color=HELP)
    for k, t in enumerate(terms):
        f.dot(P(t * u, 0), color=ASK)
        if k + 1 < n:
            m = (t + terms[k + 1]) / 2
            r = abs(d) * u / 2 / math.cos(math.radians(52)); cy = -r * math.sin(math.radians(52))
            f.carc(P(m * u, cy), r, 52, 128, color=color, w=1.8)
            f.label(P(m * u, cy + r + 6), ("+" if d > 0 else "−") + num(abs(d)), size=11, bold=True, color=color)
    assert all(terms[k + 1] - terms[k] == d for k in range(n - 1))
    return f

@fig
def jumps_6_3():
    f = jumps("jumps_6_3", 6, 3, 4, -1, 17)
    f.label(P(6 * 26, -40), "6, 9, 12, 15, … : a = 6, d = 3", size=12, bold=True, color=ANS, anchor="start")
    return f

@fig
def jumps_6_minus3():
    f = jumps("jumps_6_minus3", 6, -3, 4, -5, 8)
    f.label(P(-5 * 26, -40), "6, 3, 0, −3, … : a = 6, d = −3", size=12, bold=True, color=ANS, anchor="start")
    return f

# ---------------------------------------------------------------- nth term
@fig
def nth_term_bars():
    """Reena's salaries as bars: the nth bar is the first bar plus (n − 1) equal steps."""
    f = Fig("nth_term_bars"); a, d, n = 8000, 500, 6; s = 0.022; w = 40
    for k, v in enumerate(ap(a, d, n)):
        x = k * (w + 14)
        rect(f, x, 0, w, a * s, BLUE)
        for j in range(k): rect(f, x, (a + j * d) * s, w, d * s, ORANGE)
        f.label(P(x + w / 2, v * s + 8), num(v), size=11, bold=True)
        f.label(P(x + w / 2, -16), f"year {k + 1}", size=10, color=HELP)
        assert v == a + k * d
    f.label(P(-6, a * s / 2), "8000", size=11, color=INK, anchor="end")
    f.label(P(0, -40), "Year n = blue 8000 + (n − 1) orange steps of 500", size=12, bold=True, color=ANS, anchor="start")
    return f

@fig
def flower_bed():
    f = Fig("flower_bed"); rows = ap(23, -2, 10); g = 13
    assert rows[-1] == 5 and len(rows) == 10
    for r, cnt in enumerate(rows):
        y = -r * g
        for i in range(cnt): disc(f, P((i - (cnt - 1) / 2) * g, y), 4.2, "#e57373", n=12)
        f.label(P(12.5 * g, y - 4), str(cnt), size=10, bold=True, color=GIVEN, anchor="start")
    f.label(P(0, -10.4 * g - 8), "23, 21, 19, …, 5: 10 rows", size=12, bold=True, color=ANS)
    return f

# ---------------------------------------------------------------- sum of n terms
def staircase_pair(name, terms, u=14, gap=4, label_rows=True, note=None):
    """Bars of an AP (blue) and the same AP reversed (orange) on top: every column is first + last."""
    f = Fig(name); n = len(terms); top = terms[0] + terms[-1]
    for k, (t, r) in enumerate(zip(terms, terms[::-1])):
        x = k * (u + gap)
        rect(f, x, 0, u, t * u * 0.6, BLUE)
        rect(f, x, t * u * 0.6, u, r * u * 0.6, ORANGE)
        assert t + r == top
        if label_rows:
            f.text(P(x + u / 2, t * u * 0.3 - 5), str(t), size=9, bold=True)
            f.text(P(x + u / 2, (t + r / 2) * u * 0.6 - 5), str(r), size=9, bold=True)
    W = n * (u + gap) - gap
    f.seg(P(-6, 0), P(-6, top * u * 0.6), color=ASK, w=1.6)
    f.label(P(-10, top * u * 0.3 - 5), f"{top}", size=12, bold=True, color=ASK, anchor="end")
    f.label(P(W / 2, -16), f"{n} columns", size=12, bold=True, color=ASK)
    assert 2 * sum(terms) == n * top
    if note: f.label(P(W / 2, -38), note, size=12, bold=True, color=ANS)
    return f

@fig
def gauss_1_to_10():
    return staircase_pair("gauss_1_to_10", list(range(1, 11)), note="two copies = 10 × 11 = 110, so 1 + 2 + … + 10 = 55")

@fig
def sum_bars_general():
    return staircase_pair("sum_bars_general", ap(2, 3, 7), u=18, note="2 + 5 + … + 20: two copies = 7 × 22 = 154, so the sum is 77")

@fig
def sum_78():
    """24, 21, 18, … : the terms from the 5th to the 13th add up to 0, so S4 = S13 = 78."""
    f = Fig("sum_78"); terms = ap(24, -3, 14); u = 22; s = 4
    for k, t in enumerate(terms):
        x = k * u
        fill = GREEN if k < 4 else (YELLOW if k < 13 else "#eeeeee")
        rect(f, x, min(0, t * s), u - 4, abs(t) * s, fill)
        f.text(P(x + (u - 4) / 2, (t * s + 6) if t >= 0 else (t * s - 16)), num(t), size=10, bold=True)
    f.seg(P(-4, 0), P(14 * u, 0), w=1.6)
    assert sum(terms[:4]) == 78 and sum(terms[:13]) == 78 and sum(terms[4:13]) == 0
    f.label(P(0, -88), "first 4 terms: 78", size=12, bold=True, color=ANS, anchor="start")
    f.label(P(0, -110), "terms 5 to 13 cancel: 12 + 9 + 6 + 3 + 0 − 3 − 6 − 9 − 12 = 0", size=12, bold=True, color="#9e9d24", anchor="start")
    return f

# ---------------------------------------------------------------- exercise pictures
@fig
def spiral():
    """13 semicircles, radii 0.5, 1, …, 6.5 cm, centres alternately A and B (B 0.5 cm right of A)."""
    f = Fig("spiral"); u = 20
    A, B = P(0, 0), P(0.5 * u, 0)
    total = Fr(0)
    for k in range(13):
        r = (k + 1) * 0.5; c = A if k % 2 == 0 else B
        f.carc(c, r * u, 0 if k % 2 == 0 else 180, 180 if k % 2 == 0 else 360, color=GIVEN if k % 2 == 0 else ASK, w=2)
        total += Fr(22, 7) * Fr(k + 1, 2)
    # each semicircle starts where the last one ended
    for k in range(12):
        r1, r2 = (k + 1) * 0.5, (k + 2) * 0.5
        c1, c2 = (A, B) if k % 2 == 0 else (B, A)
        end = along(c1, 180 if k % 2 == 0 else 0, r1 * u)
        start = along(c2, 180 if k % 2 == 0 else 0, r2 * u)
        assert dist(end, start) < 1e-9
    assert total == 143
    for p, n in ((A, "A"), (B, "B")):
        f.dot(p); f.label(add(p, (-7 if n == "A" else 7, -16)), n, size=11, bold=True)
    f.label(P(0, -7 * u - 18), "radii 0.5, 1.0, 1.5, … cm", size=12, color=HELP)
    return f

@fig
def logs():
    f = Fig("logs"); r = 7
    rows = ap(20, -1, 16)
    assert sum(rows) == 200 and rows[-1] == 5
    for k, cnt in enumerate(rows):
        y = k * r * 1.75
        for i in range(cnt): disc(f, P((i - (cnt - 1) / 2) * 2 * r, y), r - 0.6, "#d7ccc8", color="#6d4c41", n=14)
        f.label(P(11 * 2 * r, y - 4), str(cnt), size=9, color=GIVEN, anchor="start", bold=True)
    f.label(P(0, -22), "20 + 19 + … + 5 = 200 logs in 16 rows", size=12, bold=True, color=ANS)
    return f

@fig
def logs_question():
    f = Fig("logs_question"); r = 7
    for k, cnt in enumerate([20, 19, 18]):
        y = k * r * 1.75
        for i in range(cnt): disc(f, P((i - (cnt - 1) / 2) * 2 * r, y), r - 0.6, "#d7ccc8", color="#6d4c41", n=14)
        f.label(P(11 * 2 * r, y - 4), str(cnt), size=10, color=GIVEN, anchor="start", bold=True)
    f.label(P(0, 3 * r * 1.75 + 2), "⋮", size=16, bold=True)
    return f

@fig
def potato_race():
    f = Fig("potato_race"); u = 11
    f.seg(P(0, 0), P(34 * u, 0), color=HELP, w=1.2)
    f.poly([P(-12, 0), P(12, 0), P(15, 24), P(-15, 24)], fill="#b0bec5"); f.label(P(0, 30), "bucket", size=11, bold=True)
    pos = [5 + 3 * k for k in range(10)]
    for p in pos: disc(f, P(p * u, 6), 6, "#d7a86e", n=14)
    f.label(P(2.5 * u, -16), "5 m", size=11, bold=True, color=GIVEN)
    for k in range(3): f.label(P((6.5 + 3 * k) * u, -16), "3 m", size=11, bold=True, color=GIVEN)
    run = sum(2 * p for p in pos)
    assert run == 370
    f.label(P(17 * u, -40), "runs: 2 × 5, 2 × 8, 2 × 11, …, 2 × 32 → total 370 m", size=12, bold=True, color=ANS)
    return f

@fig
def ladder_wood():
    lengths = ap(45, -2, 11)
    assert lengths[-1] == 25 and len(lengths) == 250 // 25 + 1 and sum(lengths) == 385
    return ladder("ladder_wood", lengths, 18, 3, "11 rungs, 25 cm apart: 45 + 43 + … + 25 = 385 cm")

@fig
def terrace():
    """15 steps, each rise 1/4 m and tread 1/2 m, 50 m long: step k is a block (k/4) m high."""
    f = Fig("terrace"); n = 15; rise, tread = 16, 24
    vol = Fr(0)
    for k in range(1, n + 1):
        x = (k - 1) * tread
        rect(f, x, 0, tread, k * rise, "#cfd8dc" if k % 2 else "#b0bec5")
        vol += Fr(k, 4) * Fr(1, 2) * 50
    assert vol == 750
    f.label(P(tread / 2, rise + 6), "¼ m", size=10, bold=True, color=GIVEN)
    f.label(P(tread / 2, -14), "½ m", size=10, bold=True, color=GIVEN)
    f.label(P(n * tread / 2, -36), "side view: step k is k/4 m high, ½ m deep, 50 m long", size=12, color=INK)
    return f

@fig
def houses():
    f = Fig("houses"); u = 9
    for h in range(1, 50):
        fill = ASK if h == 35 else (BLUE if h < 35 else GREEN)
        rect(f, (h - 1) * u, 0, u - 1.5, 16, fill, color=fill)
    left, right = sum(range(1, 35)), sum(range(36, 50))
    assert left == right == 595
    f.label(P(17 * u, 24), "1 + 2 + … + 34 = 595", size=11, bold=True, color=GIVEN)
    f.label(P(42 * u, 24), "36 + … + 49 = 595", size=11, bold=True, color=ANS)
    f.label(P(34.5 * u, -16), "house 35", size=11, bold=True, color=ASK)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
