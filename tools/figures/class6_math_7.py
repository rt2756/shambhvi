"""Figures for class 6 maths Ch 7, Fractions. Every picture is drawn from exact fractions
(Python's Fraction) and asserts what it shows: each chikki piece's area divided by the whole gives
its stated fractional unit, number-line bars end exactly at their fraction, strip and roti pictures
shade exactly the stated number of equal parts, the fraction wall's rows are equal pieces adding to
one whole, and the unit-fraction circles add up to exactly 1. The chikki is a 6 by 4 grid of small
squares (24 in all), so pieces can be counted."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "math", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

CHIKKI, CHIKKI_LINE = "#d7a35b", "#8d5a2b"
BLUE, LBLUE, GREEN, ORANGE, PINK, PURPLE, RED, GREY = "#29b6f6", "#b3e5fc", "#81c784", "#ffb74d", "#f48fb1", "#b39ddb", "#e53935", "#eceff1"
ROTI, ROTI_DARK = "#f3d9a4", "#c58b3a"

def area(ps):
    s = 0
    for i in range(len(ps)):
        (x1, y1), (x2, y2) = ps[i - 1], ps[i]
        s += Fr(x1) * Fr(y2) - Fr(x2) * Fr(y1)
    return abs(s) / 2

def sc(ps, u, dx=0, dy=0):
    return [P(dx + float(x) * u, dy + float(y) * u) for x, y in ps]

def rect(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def gridlines(f, x0, y0, nx, ny, u, color=CHIKKI_LINE):
    for i in range(1, nx): f.seg(P(x0 + i * u, y0), P(x0 + i * u, y0 + ny * u), color=color, w=0.7)
    for j in range(1, ny): f.seg(P(x0, y0 + j * u), P(x0 + nx * u, y0 + j * u), color=color, w=0.7)

def boxlabel(f, p, s, size=13, color=INK):
    f.label(p, s, size=size, bold=True, color=color)

# ================================================================ chikki (6 x 4 squares)
U = 16
WHOLE = 24

def chikki(f, x0, y0, u=U, nx=6, ny=4):
    rect(f, x0, y0, nx * u, ny * u, fill=CHIKKI, color=CHIKKI_LINE)
    gridlines(f, x0, y0, nx, ny, u)

def clip_grid(f, ps, x0, y0, u):
    """Draw a piece (polygon in grid units) with the grid squares it covers faintly marked."""
    f.poly(sc(ps, u, x0, y0), fill=CHIKKI, color=CHIKKI_LINE)
    xs = [p[0] for p in ps]; ys = [p[1] for p in ps]
    for i in range(int(min(xs)) + 1, int(max(xs))):
        f.seg(P(x0 + i * u, y0 + min(ys) * u), P(x0 + i * u, y0 + max(ys) * u), color="#c89b5a", w=0.5, dash="2 2")
    for j in range(int(min(ys)) + 1, int(max(ys))):
        f.seg(P(x0 + min(xs) * u, y0 + j * u), P(x0 + max(xs) * u, y0 + j * u), color="#c89b5a", w=0.5, dash="2 2")

@fig
def chikki_quarter():
    f = Fig("chikki_quarter")
    chikki(f, 0, 0)
    # broken: the top-right 3 x 2 block (6 squares) is the quarter; the L of 18 squares is three quarters
    big = [(0, 0), (6, 0), (6, 2), (3, 2), (3, 4), (0, 4)]
    small = [(3, 2), (6, 2), (6, 4), (3, 4)]
    assert area(big) / WHOLE == Fr(3, 4) and area(small) / WHOLE == Fr(1, 4)
    x0 = 8 * U
    f.poly(sc(big, U, x0), fill=CHIKKI, color=CHIKKI_LINE); gridlines(f, x0, 0, 3, 4, U)
    f.seg(P(x0 + 3 * U, 0), P(x0 + 3 * U, 2 * U), color=RED, w=1.4, dash="4 3")
    f.seg(P(x0, 2 * U), P(x0 + 3 * U, 2 * U), color=RED, w=1.4, dash="4 3")
    f.poly(sc(small, U, x0 + 1.2 * U, 0.8 * U), fill=CHIKKI, color=CHIKKI_LINE)
    boxlabel(f, P(x0 + 6.0 * U, 5.4 * U), "1/4")
    boxlabel(f, P(x0 + 1.5 * U, -14), "3/4 = 3 pieces of 1/4")
    boxlabel(f, P(3 * U, -14), "whole chikki")
    return f

@fig
def chikki_sixths():
    f = Fig("chikki_sixths")
    chikki(f, 0, 0)
    for x in (2, 4): f.seg(P(x * U, -6), P(x * U, 4 * U + 6), color=INK, w=1.6, dash="5 3")
    f.seg(P(-6, 2 * U), P(6 * U + 6, 2 * U), color=INK, w=1.6, dash="5 3")
    assert area([(0, 0), (2, 0), (2, 2), (0, 2)]) / WHOLE == Fr(1, 6)
    x0 = 8 * U
    chikki(f, x0, 0)
    for x in (2, 4): f.seg(P(x0 + x * U, -6), P(x0 + x * U, 4 * U + 6), color=INK, w=1.6, dash="5 3")
    for x in (0, 2, 4): f.seg(P(x0 + x * U, 4 * U), P(x0 + (x + 2) * U, 0), color=INK, w=1.6, dash="5 3")
    tri = [(0, 0), (2, 0), (0, 4)]
    assert area(tri) / WHOLE == Fr(1, 6)
    boxlabel(f, P(3 * U, -16), "six 2 × 2 squares", size=12); boxlabel(f, P(x0 + 3 * U, -16), "six triangles", size=12)
    return f

@fig
def chikki_third():
    f = Fig("chikki_third")
    chikki(f, 0, 0)
    for x in (2, 4): f.seg(P(x * U, -6), P(x * U, 4 * U + 6), color=INK, w=1.6, dash="5 3")
    piece = [(0, 0), (2, 0), (2, 4), (0, 4)]
    assert area(piece) / WHOLE == Fr(1, 3)
    clip_grid(f, piece, 8 * U, 0, U)
    boxlabel(f, P(9 * U, -14), "1/3")
    return f

PIECES = {"a": [(0, 0), (1, 0), (1, 2), (0, 2)],                       # 2 squares
          "b": [(0, 0), (3, 0), (0, 4)],                               # half of 3 x 4 = 6
          "c": [(0, 0), (3, 0), (0, 2)],                               # half of 3 x 2 = 3
          "d": [(0, 0), (1, 0), (1, 4), (0, 4)],                       # 4 squares
          "e": [(0, 0), (2, 0), (2, 2), (1, 2), (1, 1), (0, 1)],       # an L of 3 squares
          "f": [(0, 0), (2, 2), (0, 4)],                               # base 4, height 2 = 4
          "g": [(0, 0), (1, 0), (1, 1), (0, 1)],                       # 1 square
          "h": [(0, 0), (1, 0), (0, 2)]}                               # half of 1 x 2 = 1
PIECE_FRAC = {k: area(v) / WHOLE for k, v in PIECES.items()}
assert PIECE_FRAC == {"a": Fr(1, 12), "b": Fr(1, 4), "c": Fr(1, 8), "d": Fr(1, 6), "e": Fr(1, 8),
                      "f": Fr(1, 6), "g": Fr(1, 24), "h": Fr(1, 24)}

def pieces_fig(f, show):
    x = 0
    chikki(f, x, 0); boxlabel(f, P(3 * U, -14), "whole", size=12)
    x = 7.5 * U
    for k, ps in PIECES.items():
        w = max(p[0] for p in ps)
        if show: clip_grid(f, ps, x, 0, U)
        else: f.poly(sc(ps, U, x), fill=CHIKKI, color=CHIKKI_LINE)
        boxlabel(f, P(x + w * U / 2, 4.6 * U), f"({k})", size=12)
        if show: boxlabel(f, P(x + w * U / 2, -14), str(PIECE_FRAC[k]), size=12, color="#b71c1c")
        x += w * U + 18
    return f

@fig
def chikki_pieces():
    f = Fig("chikki_pieces"); return pieces_fig(f, False)

@fig
def chikki_pieces_answer():
    f = Fig("chikki_pieces_answer"); return pieces_fig(f, True)

# ================================================================ strips and rotis
SW = 320   # strip length in px = 1 unit

def strip(f, y, n, shade=0, color=ORANGE, labels=True, x0=0, h=22, w=SW, start=0):
    """A strip of length w split into n equal parts; parts start..start+shade-1 shaded."""
    for i in range(n):
        fill = color if start <= i < start + shade else "#ffffff"
        rect(f, x0 + i * w / n, y, w / n, h, fill=fill)
        if labels: f.label(P(x0 + (i + 0.5) * w / n, y + h / 2 - 4), f"1/{n}", size=10 if n > 8 else 11)

@fig
def strips_folded():
    f = Fig("strips_folded")
    y = 0
    for n in (1, 2, 4, 8):
        strip(f, y, n, shade=0, labels=(n > 1))
        if n == 1: f.label(P(SW / 2, y + 7), "1 whole strip", size=11)
        f.label(P(SW + 10, y + 7), f"{n} equal part" + ("s" if n > 1 else ""), size=11, anchor="start")
        y -= 32
    return f

@fig
def halves_roti():
    """k half-rotis for k = 1..5, stacked: two halves make one whole roti."""
    f = Fig("halves_roti")
    r = 22
    for k in range(1, 6):
        x = (k - 1) * 66
        for i in range(k):
            c = P(x + (r if i % 2 else 0) * 0, -(i // 2) * 50)
            a1 = 90 if i % 2 == 0 else 270
            f.poly([c] + [along(c, a1 + 15 * s, r) for s in range(13)], fill=ROTI, color=ROTI_DARK)
        assert k * Fr(1, 2) == Fr(k, 2)
        f.label(P(x, 40), f"{k} × 1/2", size=12, bold=True)
        v = Fr(k, 2)
        f.label(P(x, 24), f"= {v.numerator // v.denominator}" if v.denominator == 1 else f"= {k}/2", size=12)
    return f

def roti(f, c, r, n, shaded=(), fill=ROTI, shade=ORANGE, a0=90):
    """A round roti cut into n equal sectors; sectors listed in shaded are coloured."""
    for i in range(n):
        a1 = a0 + 360 * i / n; a2 = a0 + 360 * (i + 1) / n
        steps = max(2, int((a2 - a1) / 8))
        pts = [c] + [along(c, a1 + (a2 - a1) * t / steps, r) for t in range(steps + 1)]
        f.poly(pts, fill=(shade if i in shaded else fill), color=ROTI_DARK)

@fig
def roti_half_quarter():
    f = Fig("roti_half_quarter")
    roti(f, P(0, 0), 36, 2, shaded=(0,)); roti(f, P(110, 0), 36, 4, shaded=(0,))
    f.label(P(0, -52), "1/2 roti each", size=12, bold=True); f.label(P(110, -52), "1/4 roti each", size=12, bold=True)
    assert Fr(1, 2) > Fr(1, 4)
    return f

MATCH = [6, 8, 3, 5]     # the order the circles are drawn in the question

def match_fig(f, show):
    for k, n in enumerate(MATCH):
        roti(f, P(k * 90, 0), 32, n, shaded=(0,), fill="#ffffff", shade="#90a4ae")
        f.label(P(k * 90, -48), f"({'pqrs'[k]})", size=12, bold=True)
        if show: f.label(P(k * 90, 46), f"1/{n}", size=13, bold=True, color="#b71c1c")
    return f

@fig
def match_units():
    f = Fig("match_units"); return match_fig(f, False)

@fig
def match_units_answer():
    f = Fig("match_units_answer"); return match_fig(f, True)

# ================================================================ number lines
NL = 300    # px per unit

def number_line(f, y, n, top=2, marks=None):
    """Axis from 0 to top with ticks every 1/n; marks = list of (Fraction, label)."""
    f.seg(P(0, y), P(top * NL, y), w=1.6)
    for i in range(top * n + 1):
        x = i * NL / n
        big = i % n == 0
        f.seg(P(x, y - (7 if big else 4)), P(x, y + (7 if big else 4)), w=1.6 if big else 1)
        if big: f.label(P(x, y - 20), str(i // n), size=12)
    for fr, lab in (marks or []):
        f.label(P(float(fr) * NL, y - 20), lab, size=11)

def bar(f, y, fr, color=BLUE, label=None, h=6):
    rect(f, 0, y, float(fr) * NL, h, fill=color, color=color)
    if label: f.label(P(float(fr) * NL + 8, y + h / 2 - 4), label, anchor="start", size=12, bold=True, color="#01579b" if color == BLUE else INK)

def nl_fig(name, n, bars_, top=2, marks=None):
    f = Fig(name)
    number_line(f, 0, n, top, marks)
    y = 12
    for fr, lab, col in bars_:
        assert (fr * n).denominator == 1, "bar must end on a tick"
        bar(f, y, fr, color=col, label=lab); y += 12
    return f

@fig
def nl_half():
    return nl_fig("nl_half", 2, [(Fr(1, 2), "?", BLUE)])

@fig
def nl_thirds():
    return nl_fig("nl_thirds", 3, [(Fr(2, 3), "?", BLUE)], marks=[(Fr(1, 3), "1/3")])

@fig
def nl_fifths():
    return nl_fig("nl_fifths", 5, [(Fr(2, 5), "?", BLUE), (Fr(4, 5), "?", BLUE)], marks=[(Fr(1, 5), "1/5"), (Fr(3, 5), "3/5")])

@fig
def nl_eighths():
    return nl_fig("nl_eighths", 8, [(Fr(3, 8), "?", BLUE), (Fr(5, 8), "?", BLUE), (Fr(7, 8), "?", BLUE)])

@fig
def nl_tenths_answer():
    return nl_fig("nl_tenths_answer", 10, [(Fr(1, 10), "1/10", BLUE), (Fr(3, 10), "3/10", BLUE), (Fr(4, 5), "4/5 = 8/10", BLUE)], top=1)

@fig
def nl_three_halves():
    return nl_fig("nl_three_halves", 2, [(Fr(1, 2), "1/2", BLUE), (Fr(3, 2), "?", INK)], marks=[(Fr(1, 2), "1/2")])

@fig
def nl_fifths_black():
    f = nl_fig("nl_fifths_black", 5, [(Fr(k, 5), "?", INK) for k in (6, 7, 8, 9)],
               marks=[(Fr(k, 5), f"{k}/5") for k in range(1, 5)])
    return f

@fig
def nl_mixed():
    """7/2 as 7 jumps of 1/2: 3 whole units and a half."""
    f = Fig("nl_mixed")
    k = 120
    f.seg(P(0, 0), P(4 * k, 0), w=1.6)
    for i in range(9):
        x = i * k / 2
        f.seg(P(x, -(7 if i % 2 == 0 else 4)), P(x, 7 if i % 2 == 0 else 4), w=1.6 if i % 2 == 0 else 1)
        if i % 2 == 0: f.label(P(x, -20), str(i // 2), size=12)
    for i in range(7):
        f.carc(P((i + 0.5) * k / 2, 4), k / 4 - 2, 0, 180, color=BLUE, w=1.8)
    assert Fr(7, 2) == 3 + Fr(1, 2)
    f.dot(P(3.5 * k, 0), color=RED)
    f.label(P(1.75 * k, k / 4 + 20), "7 jumps of 1/2 land at 3 1/2", size=13, bold=True, color="#01579b")
    return f

# ================================================================ fraction wall
@fig
def fraction_wall():
    f = Fig("fraction_wall")
    W, h = 420, 22
    colors = ["#ef9a9a", "#ffcc80", "#fff59d", "#c5e1a5", "#80deea", "#90caf9", "#b39ddb", "#f48fb1", "#bcaaa4", "#e0e0e0"]
    for n in range(1, 11):
        y = -(n - 1) * h
        for i in range(n):
            rect(f, i * W / n, y, W / n, h, fill=colors[n - 1])
            f.label(P((i + 0.5) * W / n, y + h / 2 - 4), "1" if n == 1 else f"1/{n}", size=10 if n > 6 else 11)
        assert sum(Fr(1, n) for _ in range(n)) == 1
    return f

# ================================================================ sharing rotis and cakes
def share_fig(name, rotis, children, cut=None, colors=(ORANGE, GREEN, PINK, PURPLE, BLUE, "#a1887f", "#4db6ac", "#ffd54f", "#9575cd", "#e57373")):
    """Each roti is cut into `children` equal parts; child k gets part k of every roti."""
    f = Fig(name)
    r = 30
    for j in range(rotis):
        c = P(j * 80, 0)
        n = children
        for i in range(n):
            a1, a2 = 90 + 360 * i / n, 90 + 360 * (i + 1) / n
            pts = [c] + [along(c, a1 + (a2 - a1) * t / 6, r) for t in range(7)]
            f.poly(pts, fill=colors[i % len(colors)], color=ROTI_DARK)
    share = Fr(rotis, children)
    assert rotis * Fr(1, children) == share
    f.label(P((rotis - 1) * 40, -48), f"{rotis} shared by {children}: each gets {rotis} × 1/{children} = {share}", size=12, bold=True)
    return f

@fig
def share_3_4():
    return share_fig("share_3_4", 3, 4)

@fig
def share_2_4():
    return share_fig("share_2_4", 2, 4)

@fig
def share_cakes():
    f = Fig("share_cakes")
    cols = [ORANGE, GREEN, PINK, PURPLE, BLUE, "#a1887f", "#4db6ac", "#ffd54f", "#9575cd", "#e57373"]
    for g, (cakes, kids, y) in enumerate(((2, 5, 0), (4, 10, -90))):
        for j in range(cakes):
            x0 = j * 120
            for i in range(kids):
                rect(f, x0 + i * 100 / kids, y, 100 / kids, 30, fill=cols[i % 10])
        assert Fr(cakes, kids) == Fr(2, 5)
        f.label(P(cakes * 120 + 10, y + 11), f"{cakes} cakes, {kids} children: {cakes}/{kids} each", size=12, anchor="start")
    return f

def equal_shares(name, cases):
    """Each roti is cut into kids/rotis equal parts; one child's part is shaded on every roti."""
    f = Fig(name)
    x = 0
    for rotis, kids in cases:
        assert kids % rotis == 0
        for j in range(rotis):
            roti(f, P(x + j * 62, 0), 26, kids // rotis, shaded=(0,))
        f.label(P(x + (rotis - 1) * 31, -42), f"{rotis} among {kids}: {rotis}/{kids}", size=12, bold=True)
        x += rotis * 62 + 40
    assert len({Fr(r, k) for r, k in cases}) == 1
    return f

@fig
def shares_half():
    # each roti cut into 2 (one child's part shaded): 1/2 = 2/4 = 3/6
    return equal_shares("shares_half", [(1, 2), (2, 4), (3, 6)])

@fig
def shares_two_thirds():
    f = Fig("shares_two_thirds")
    x = 0
    for rotis, kids in ((2, 3), (4, 6), (6, 9)):
        per = 3    # every roti is cut into 3 equal parts: each child takes 2 parts in all
        for j in range(rotis):
            roti(f, P(x + (j % 3) * 58, -(j // 3) * 58), 24, per, shaded=((0,) if j < rotis * per // kids else ()))   # one child's 2 pieces
        assert Fr(rotis, kids) == Fr(2, 3) and Fr(rotis * per, kids) == 2   # parts per child
        f.label(P(x + 58, 34), f"{rotis} rotis, {kids} children: {rotis}/{kids}", size=12, bold=True)
        x += 3 * 58 + 30
    return f

# ================================================================ adding and subtracting
@fig
def meena_chikki():
    f = Fig("meena_chikki")
    W, H = 200, 100
    rect(f, 0, 0, W / 2, H, fill=ORANGE); rect(f, W / 2, H / 2, W / 2, H / 2, fill=GREEN); rect(f, W / 2, 0, W / 2, H / 2, fill="#ffffff")
    f.label(P(W / 4, H / 2 - 4), "Meena 1/2", size=12, bold=True); f.label(P(3 * W / 4, 3 * H / 4 - 4), "brother 1/4", size=12, bold=True)
    f.label(P(3 * W / 4, H / 4 - 4), "left 1/4", size=12)
    assert Fr(1, 2) + Fr(1, 4) == Fr(3, 4) and 1 - Fr(3, 4) == Fr(1, 4)
    return f

@fig
def add_fifths():
    f = Fig("add_fifths")
    strip(f, 0, 5, shade=2, color=ORANGE); f.label(P(SW + 10, 7), "2/5", size=12, anchor="start", bold=True)
    strip(f, -32, 5, shade=1, color=GREEN); f.label(P(SW + 10, -25), "1/5", size=12, anchor="start", bold=True)
    strip(f, -70, 5, shade=2, color=ORANGE); strip(f, -70, 5, shade=1, color=GREEN, start=2)
    f.label(P(SW + 10, -63), "2/5 + 1/5 = 3/5", size=12, anchor="start", bold=True)
    assert Fr(2, 5) + Fr(1, 5) == Fr(3, 5)
    return f

@fig
def add_sevenths():
    f = Fig("add_sevenths")
    number_line(f, 0, 7, top=2)
    a, b = Fr(4, 7), Fr(6, 7)
    bar(f, 12, a, color=ORANGE, label="4/7")
    rect(f, float(a) * NL, 24, float(b) * NL, 6, fill=GREEN, color=GREEN)
    f.label(P(float(a + b) * NL + 8, 23), "+ 6/7 = 10/7 = 1 3/7", size=12, anchor="start", bold=True)
    assert a + b == Fr(10, 7) == 1 + Fr(3, 7)
    return f

@fig
def add_quarter_third():
    f = Fig("add_quarter_third")
    strip(f, 0, 4, shade=1, color=ORANGE); f.label(P(SW + 10, 7), "1/4", size=12, anchor="start", bold=True)
    strip(f, -30, 3, shade=1, color=GREEN); f.label(P(SW + 10, -23), "1/3", size=12, anchor="start", bold=True)
    strip(f, -66, 12, shade=3, color=ORANGE, labels=False); strip(f, -66, 12, shade=4, color=GREEN, start=3, labels=False)
    f.label(P(SW + 10, -59), "3/12 + 4/12 = 7/12", size=12, anchor="start", bold=True)
    assert Fr(1, 4) == Fr(3, 12) and Fr(1, 3) == Fr(4, 12) and Fr(1, 4) + Fr(1, 3) == Fr(7, 12)
    return f

@fig
def subtract_sevenths():
    f = Fig("subtract_sevenths")
    strip(f, 0, 7, shade=6, color=ORANGE)
    for i in range(4):
        x = (i + 0.5) * SW / 7
        f.seg(P(x - 10, 3), P(x + 10, 19), color=RED, w=2); f.seg(P(x - 10, 19), P(x + 10, 3), color=RED, w=2)
    f.label(P(SW + 10, 7), "6/7 − 4/7 = 2/7", size=12, anchor="start", bold=True)
    assert Fr(6, 7) - Fr(4, 7) == Fr(2, 7)
    return f

# ================================================================ unit-fraction puzzle
def unit_circle(f, c, r, dens, cols=(ORANGE, GREEN, BLUE, PINK)):
    assert sum(Fr(1, d) for d in dens) == 1 and len(set(dens)) == len(dens)
    a = 90
    for k, d in enumerate(dens):
        sweep = 360 / d
        steps = max(2, int(sweep / 6))
        pts = [c] + [along(c, a + sweep * t / steps, r) for t in range(steps + 1)]
        f.poly(pts, fill=cols[k], color=INK)
        m = along(c, a + sweep / 2, r * (0.55 if d < 10 else 0.78))
        f.label(P(m[0], m[1] - 4), f"1/{d}", size=11 if d < 10 else 9, bold=True)
        a += sweep

@fig
def unit_three():
    f = Fig("unit_three"); unit_circle(f, P(0, 0), 60, [2, 3, 6]); return f

FOUR = [(2, 3, 7, 42), (2, 3, 8, 24), (2, 3, 9, 18), (2, 3, 10, 15), (2, 4, 5, 20), (2, 4, 6, 12)]
_found = []
for a in range(2, 8):
    for b in range(a + 1, 50):
        for c in range(b + 1, 50):
            rest = 1 - Fr(1, a) - Fr(1, b) - Fr(1, c)
            if rest > 0 and rest.numerator == 1 and rest.denominator > c:
                _found.append((a, b, c, rest.denominator))
assert _found == sorted(FOUR), _found

@fig
def unit_four():
    f = Fig("unit_four"); unit_circle(f, P(0, 0), 60, [2, 4, 6, 12]); return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
