"""Figures for class 5 maths Ch 2, Fractions. Every fraction on a picture is computed with exact
Fractions from what is drawn: strips count their shaded parts, grids count shaded squares, number
lines put each mark at its exact value, and comparison pictures assert which side is bigger."""
import math, os, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE, BROWN = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8", "#bcaaa4"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def fs(q):
    """Text for a fraction: 5/2, 3, or 2 1/2 style is chosen by the caller."""
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

def mixed(q):
    q = F(q); w, r = divmod(q.numerator, q.denominator)
    if r == 0: return str(w)
    return f"{r}/{q.denominator}" if w == 0 else f"{w} {r}/{q.denominator}"

def strip(f, x, y, w, h, n, shaded, fill=ORANGE, label=None, size=13, rows=1):
    """A bar cut into n equal parts (n columns x rows), the first `shaded` parts filled. Returns
    the shaded fraction of the whole bar."""
    cols = n // rows; assert cols * rows == n
    cw, rh = w / cols, h / rows
    k = 0
    for c in range(cols):
        for r in range(rows):
            box(f, x + c * cw, y + h - (r + 1) * rh, cw, rh, fill=fill if k < shaded else "#ffffff")
            k += 1
    if label: f.label(P(x + w / 2, y - 16), label, size=size, bold=True)
    return F(shaded, n)

def piece(f, x, y, w, h, q, fill):
    box(f, x, y, w, h, fill=fill)
    f.text(P(x + w / 2, y + h / 2), fs(q), size=12 if w > 28 else 10, bold=True)

# ---------------------------------------------------------------- the same whole?
@fig
def chocolates():
    f = Fig("chocolates")
    s = 26
    # small chocolate 2 x 2, half shaded; big chocolate 3 x 3, a third shaded
    small = 0
    for i in range(2):
        for j in range(2):
            on = j == 0
            box(f, i * s, j * s, s, s, fill=BROWN if on else "#efebe9"); small += on
    big = 0
    for i in range(3):
        for j in range(3):
            on = i == 0
            box(f, 240 + i * s, j * s, s, s, fill=BROWN if on else "#efebe9"); big += on
    assert F(small, 4) == F(1, 2) and F(big, 9) == F(1, 3) and big > small
    f.label(P(s, -18), "1/2 of the small one = 2 squares", size=12)
    f.label(P(240 + 1.5 * s, -18), "1/3 of the big one = 3 squares", size=12)
    f.label(P(160, -46), "3 squares > 2 squares: here 1/3 is MORE than 1/2", size=12, color=ASK, bold=True)
    return f

@fig
def grids_q():
    f = Fig("grids_q")
    for k, name in enumerate("ABC"):
        x0 = k * 190
        for i in range(8):
            for j in range(6):
                box(f, x0 + i * 20, j * 20, 20, 20)
        f.label(P(x0 + 80, 132), name, bold=True)
    return f

@fig
def grids_ans():
    f = Fig("grids_ans")
    plan = [("A", 8, RED, "1/8 = 6 squares"), ("B", 6, BLUE, "1/6 = 8 squares"), ("C", 12, YELLOW, "1/12 = 4 squares")]
    for k, (name, d, col, txt) in enumerate(plan):
        x0 = k * 190
        need = 48 // d; done = 0
        for j in range(5, -1, -1):          # fill from the top row, left to right
            for i in range(8):
                on = done < need
                box(f, x0 + i * 20, j * 20, 20, 20, fill=col if on else "#ffffff"); done += on
        assert F(need, 48) == F(1, d)
        f.label(P(x0 + 80, 132), name, bold=True)
        f.label(P(x0 + 80, -16), txt, size=12, bold=True)
    f.label(P(270, -42), "Each grid has 8 × 6 = 48 squares. 1/3 of a grid would be 48 ÷ 3 = 16 squares (2 whole rows).", size=12, color=HELP)
    return f

@fig
def strip_2_6():
    f = Fig("strip_2_6")
    q = strip(f, 0, 0, 360, 34, 6, 2)
    assert q == F(2, 6) == F(1, 3)
    for k in range(3):
        f.seg(P(k * 120, 40), P(k * 120, -6), color=GIVEN, w=2.4)
    f.seg(P(360, 40), P(360, -6), color=GIVEN, w=2.4)
    f.label(P(120, 52), "2 of 6 equal parts = 2/6", size=12, bold=True)
    f.label(P(120, -20), "1 of 3 equal parts (blue lines) = 1/3", size=12, color=GIVEN, bold=True)
    return f

# ---------------------------------------------------------------- the fraction kit (a fraction wall)
@fig
def fraction_wall():
    f = Fig("fraction_wall")
    W, H = 480, 30
    cols = {1: GREY, 2: ORANGE, 3: GREEN, 4: PURPLE, 5: YELLOW, 6: BLUE, 8: PINK, 10: "#b2dfdb", 12: RED}
    for r, d in enumerate([1, 2, 3, 4, 5, 6, 8, 10, 12]):
        y = -r * (H + 6)
        tot = F(0)
        for k in range(d):
            piece(f, k * W / d, y, W / d, H, F(1, d) if d > 1 else 1, cols[d]); tot += F(1, d)
        assert tot == 1
    return f

@fig
def half_quarters():
    f = Fig("half_quarters")
    piece(f, 0, 40, 240, 30, 1, GREY)
    piece(f, 0, 0, 120, 30, F(1, 2), ORANGE)
    piece(f, 120, 0, 60, 30, F(1, 4), PURPLE); piece(f, 180, 0, 60, 30, F(1, 4), PURPLE)
    assert F(1, 2) + 2 * F(1, 4) == 1
    f.label(P(120, -18), "one 1/2 and two 1/4 make a whole, so 1/2 = 2/4", size=12, bold=True)
    return f

def wall_rows(name, top, rows, note):
    """rows: list of (denominator, how many pieces); each row must equal `top`."""
    f = Fig(name)
    W, H = 480, 28
    cols = {2: ORANGE, 3: GREEN, 4: PURPLE, 6: BLUE, 8: PINK, 12: RED, 10: "#b2dfdb", 5: YELLOW, 9: "#c5e1a5", 16: "#ffe082", 7: "#b39ddb", 14: "#80deea"}
    piece(f, 0, 0, W * top, H, top, cols[top.denominator])
    box(f, W * top, 0, W * (1 - top), H, fill="#ffffff")
    for r, (d, n) in enumerate(rows):
        y = -(r + 1) * (H + 6)
        for k in range(n): piece(f, k * W / d, y, W / d, H, F(1, d), cols[d])
        assert F(n, d) == top, (d, n)
        f.label(P(W * top + 10, y + H / 2), f"{n} × 1/{d} = {fs(top)}", anchor="start", size=12, color=ANS, bold=True)
    f.seg(P(W * top, 34), P(W * top, -(len(rows)) * (H + 6) - 4), color=ASK, w=1.6, dash="5,4")
    f.label(P(0, -(len(rows) + 1) * (H + 6) + 12), note, anchor="start", size=12, color=HELP)
    return f

@fig
def kit_third():
    return wall_rows("kit_third", F(1, 3), [(6, 2)], "two 1/6 pieces fit exactly under 1/3")

@fig
def kit_eighths():
    return wall_rows("kit_eighths", F(1, 2), [(4, 2), (8, 4)], "under 1/2: two 1/4 or four 1/8; and 1/4 = two 1/8")

@fig
def kit_twelfths():
    f = Fig("kit_twelfths")
    W, H = 480, 28
    tops = [(2, ORANGE), (3, GREEN), (4, PURPLE), (6, BLUE)]
    for r, (d, col) in enumerate(tops):
        y = -r * (2 * H + 16)
        piece(f, 0, y, W / d, H, F(1, d), col)
        n = 12 // d
        for k in range(n): piece(f, k * W / 12, y - H - 2, W / 12, H, F(1, 12), RED)
        assert F(n, 12) == F(1, d)
        f.label(P(W / d + 12, y - H / 2), f"1/{d} = {n} twelfths", anchor="start", size=12, color=ANS, bold=True)
    return f

@fig
def kit_wholes():
    """Wholes made from the kit: (pieces list) per row, each must add to 1."""
    f = Fig("kit_wholes")
    W, H = 480, 28
    cols = {2: ORANGE, 4: PURPLE, 5: YELLOW, 6: BLUE, 12: RED}
    rows = [[6, 6, 6, 6, 12, 12, 12, 12], [2, 4, 12, 12, 12], [5, 5, 5, 5, 5], [2, 12, 12, 12, 12, 12, 12]]
    notes = ["only sixths and twelfths", "1/2, 1/4 and twelfths", "five pieces of the same size", "seven pieces"]
    for r, row in enumerate(rows):
        y = -r * (H + 22); x = 0; tot = F(0)
        for d in row:
            piece(f, x, y, W / d, H, F(1, d), cols[d]); x += W / d; tot += F(1, d)
        assert tot == 1, row
        f.label(P(W + 12, y + H / 2), notes[r], anchor="start", size=12, color=HELP)
    assert len(rows[3]) == 7 and len(rows[2]) == 5
    return f

# ---------------------------------------------------------------- making equivalent fractions
def thirds_rect(f, x, rows, label):
    w, h = 90, 120
    for c in range(3):
        for r in range(rows):
            box(f, x + c * w / 3, r * h / rows, w / 3, h / rows, fill=YELLOW if c == 1 else "#ffffff")
    q = F(rows, 3 * rows)
    assert q == F(1, 3)
    f.label(P(x + w / 2, -18), label, size=13, bold=True)
    return q

@fig
def sameer_thirds():
    f = Fig("sameer_thirds")
    for k, rows in enumerate([1, 2, 3, 4]):
        thirds_rect(f, k * 120, rows, f"{rows}/{3 * rows}")
    return f

@fig
def more_thirds():
    f = Fig("more_thirds")
    for k, rows in enumerate([5, 6, 8]):
        thirds_rect(f, k * 120, rows, f"{rows}/{3 * rows}")
    return f

@fig
def fifths_two():
    f = Fig("fifths_two")
    for k, rows in enumerate([1, 2, 3, 4]):
        x = k * 120; w, h = 90, 100
        for r in range(5):
            for c in range(rows):
                box(f, x + c * w / rows, r * h / 5, w / rows, h / 5, fill=PURPLE if r in (1, 3) else "#ffffff")
        assert F(2 * rows, 5 * rows) == F(2, 5)
        f.label(P(x + w / 2, -18), f"{2 * rows}/{5 * rows}", size=13, bold=True)
    return f

# ---------------------------------------------------------------- comparing
def compare_bars(name, a, b, la, lb, rel, verdict):
    """rel is the true relation of a to b ('<', '>' or '='), checked before drawing."""
    assert {'<': a < b, '>': a > b, '=': a == b}[rel], (a, b, rel)
    f = Fig(name)
    for k, (q, lab, col) in enumerate(((a, la, ORANGE), (b, lb, BLUE))):
        y = -k * 56
        n = q.denominator
        whole = max(1, math.ceil(q))
        for w in range(whole):
            for i in range(n):
                idx = w * n + i
                box(f, w * 330 + i * 300 / n, y, 300 / n, 30, fill=col if idx < q.numerator else "#ffffff")
        f.label(P(-12, y + 15), lab, anchor="end", size=13, bold=True)
    f.label(P(0, -100), verdict, anchor="start", size=13, color=ANS, bold=True)
    return f

@fig
def chikki():
    return compare_bars("chikki", F(1, 3), F(2, 3), "Sevi 1/3", "Shami 2/3", "<", "same size pieces: 2 pieces > 1 piece, so 2/3 > 1/3")

@fig
def same_numerator():
    return compare_bars("same_numerator", F(4, 6), F(4, 5), "Sevi 4/6", "Shami 4/5", "<", "4 pieces each, but a 1/5 piece is bigger than a 1/6 piece: 4/6 < 4/5")

@fig
def ref_one():
    return compare_bars("ref_one", F(7, 8), F(8, 6), "7/8", "8/6", "<", "7/8 is less than 1 whole; 8/6 is more than 1 whole: 7/8 < 8/6")

@fig
def ref_half():
    f = compare_bars("ref_half", F(5, 8), F(3, 6), "5/8", "3/6", ">", "3/6 is exactly half; 5/8 is more than half: 5/8 > 3/6")
    f.seg(P(150, 40), P(150, -66), color=ASK, w=1.8, dash="5,4")
    f.label(P(150, 52), "half", size=12, color=ASK, bold=True)
    return f

# ---------------------------------------------------------------- number lines
class FL:
    """Number line from 0 to `top` (a whole number) with unit length u, cut into d parts per unit."""
    def __init__(self, f, top, d, u=150, y=0, labels="improper"):
        self.f, self.u, self.y = f, u, y
        f.seg(P(-6, y), P(top * u + 12, y), w=2)
        for k in range(top * d + 1):
            q = F(k, d); x = q * u
            big = q.denominator == 1
            f.seg(P(float(x), y - (8 if big else 5)), P(float(x), y + (8 if big else 5)), w=1.8 if big else 1.2)
            if labels == "improper" or big:
                txt = f"{k}/{d}" if not big else f"{k}/{d} = {q}"
                if big and k == 0: txt = "0"
                f.text(P(float(x), y - 22), txt, size=10 if not big else 11, bold=big)
    def jumps(self, n, d, color=GIVEN, label=None):
        for k in range(n):
            a, b = F(k, d) * self.u, F(k + 1, d) * self.u
            self.f.carc(P(float(a + b) / 2, self.y + 2), float(b - a) / 2, 0, 180, color=color, w=1.6)
        end = F(n, d)
        disc = [P(float(end * self.u) + 5 * math.cos(t / 10 * 2 * math.pi), self.y + 5 * math.sin(t / 10 * 2 * math.pi)) for t in range(10)]
        self.f.poly(disc, fill=ASK, color=ASK)
        if label: self.f.label(P(float(end * self.u), self.y + float(self.u / d) / 2 + 18), label, size=12, color=ASK, bold=True)
        return end

@fig
def maa_halves():
    f = Fig("maa_halves")
    nl = FL(f, 3, 2, u=140)
    e = nl.jumps(5, 2, label="5 halves = 5/2 = 2 1/2")
    assert e == F(5, 2) and mixed(e) == "2 1/2"
    return f

@fig
def dadaji_quarters():
    f = Fig("dadaji_quarters")
    nl = FL(f, 3, 4, u=160)
    e = nl.jumps(9, 4, label="9 quarters = 9/4 = 2 1/4")
    assert e == F(9, 4) and mixed(e) == "2 1/4"
    return f

def family(name, d, who, top):
    f = Fig(name)
    total = 0
    for r, (person, n) in enumerate(who):
        nl = FL(f, top, d, u=120, y=-r * 70, labels="whole")
        e = nl.jumps(n, d, label=None)
        f.label(P(-14, -r * 70 + 4), person, anchor="end", size=12, bold=True)
        f.label(P(top * 120 + 24, -r * 70 + 4), f"{n}/{d} = {mixed(e)}", anchor="start", size=12, color=ANS, bold=True)
        total += F(n, d)
    return f, total

@fig
def halves_family():
    f, total = family("halves_family", 2, [("Maa", 5), ("Radhika", 6), ("Dadiji", 7), ("Raman", 6), ("Dadaji", 7), ("Baba", 5)], 4)
    assert total == 18
    return f

@fig
def quarters_family():
    f, total = family("quarters_family", 4, [("Dadaji", 9), ("Raman", 7), ("Radhika", 6), ("Maa", 8), ("Dadiji", 10), ("Baba", 12)], 3)
    assert total == 13
    return f

def pair_lines(name, d, a, b, top, u=150):
    f = Fig(name)
    for r, n in enumerate((a, b)):
        nl = FL(f, top, d, u=u, y=-r * 70)
        e = nl.jumps(n, d)
        f.label(P(top * u + 26, -r * 70 + 4), f"{n}/{d}" + ("" if e < 1 else f" = {mixed(e)}"), anchor="start", size=13, color=ANS, bold=True)
    return f

@fig
def show_thirds():
    return pair_lines("show_thirds", 3, 2, 5, 2)

@fig
def show_quarters():
    return pair_lines("show_quarters", 4, 3, 5, 2)

@fig
def show_eighths():
    return pair_lines("show_eighths", 8, 4, 9, 2, u=270)

@fig
def ant_line():
    f = Fig("ant_line")
    nl = FL(f, 4, 4, u=150, labels="whole")
    e = nl.jumps(16, 4, label="16 ants × 1/4 cm = 16/4 cm = 4 cm")
    assert e == 4
    return f

# ---------------------------------------------------------------- pizza
def pizza(f, c, r, slices, mine, label):
    for k in range(slices):
        a1, a2 = 90 + k * 360 / slices, 90 + (k + 1) * 360 / slices
        pts = [c] + [along(c, a1 + (a2 - a1) * t / 12, r) for t in range(13)]
        f.poly(pts, fill=ORANGE if k < mine else "#ffffff")
    f.label(P(c[0], c[1] - r - 18), label, size=12, bold=True)

@fig
def pizza_share():
    f = Fig("pizza_share")
    pizza(f, P(0, 0), 50, 3, 3, "Raman: 3/3 = 1")
    pizza(f, P(150, 0), 50, 3, 3, "Radhika: 3/3 = 1")
    f.label(P(75, 74), "after the grandparents and parents give away their slices", size=12, color=HELP)
    return f

@fig
def pizza_after():
    f = Fig("pizza_after")
    pizza(f, P(0, 0), 50, 3, 2, "Raman: 2/3")
    pizza(f, P(150, 0), 50, 3, 3, "Radhika: 3/3")
    pizza(f, P(270, 0), 50, 3, 1, "+ 1/3")
    assert F(3, 3) + F(1, 3) == F(4, 3) and mixed(F(4, 3)) == "1 1/3"
    f.label(P(210, 74), "Radhika now has 4/3 = 1 1/3 pizzas", size=12, color=ANS, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
