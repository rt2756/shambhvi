"""Figures for class 10 maths Ch 11, Areas Related to Circles. Each sector and segment is drawn as a
finely sampled polygon, and its measured area (shoelace formula) is asserted against the formula
used in the notes (θ/360 × πr², sector minus triangle), so the shaded picture and the answer agree."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class8_math_4 import rmark

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, YELLOW, GREY = "#f8bbd0", "#bbdefb", "#c8e6c9", "#fff59d", "#eceff1"

def arc_pts(c, r, a1, a2, n=360):
    sweep = (a2 - a1) % 360 or 360
    return [along(c, a1 + sweep * i / n, r) for i in range(n + 1)]
def area(ps): return abs(sum(ps[i][0] * ps[(i + 1) % len(ps)][1] - ps[(i + 1) % len(ps)][0] * ps[i][1] for i in range(len(ps)))) / 2
def sector(f, c, r, a1, a2, fill, k=1, expect=None):
    ps = [c] + arc_pts(c, r, a1, a2)
    if expect is not None: assert abs(area(ps) / k ** 2 - expect) / expect < 2e-4, (f.name, area(ps) / k ** 2, expect)
    f.poly(ps, fill=fill, color=INK); return ps
def segment(f, c, r, a1, a2, fill, k=1, expect=None):
    ps = arc_pts(c, r, a1, a2)
    if expect is not None: assert abs(area(ps) / k ** 2 - expect) / expect < 2e-4, (f.name, area(ps) / k ** 2, expect)
    f.poly(ps, fill=fill, color=INK); return ps
def name(f, p, n, a, off=14, color=INK):
    f.dot(p, color=color); f.label(add(along(p, a, off), (0, -5)), n, size=14, bold=True, color=color)
def angle(f, c, a1, a2, label, expect, r=22, color=ASK):
    f.angle(c, a1, a2, label, expect, r=r, color=color)
def rlabel(f, c, a, r, text, side=1, color=GIVEN):
    m = along(c, a, r / 2); f.label(add(along(m, a + 90 * side, 12), (0, -5)), text, size=12, bold=True, color=color)

# ---------------------------------------------------------------- definitions
@fig
def sector_segment_defs():
    f = Fig("sector_segment_defs"); r = 70
    O = P(0, 0); f.circle(O, r, color=INK, w=2)
    sector(f, O, r, 20, 95, PINK); f.label(along(O, 57, r * 0.62), "minor sector", size=11, bold=True)
    f.label(along(O, 240, r * 0.45), "major sector", size=11, bold=True, color=HELP)
    name(f, O, "O", 250, off=12); name(f, along(O, 20, r), "A", 20); name(f, along(O, 95, r), "B", 95)
    O2 = P(220, 0); f.circle(O2, r, color=INK, w=2)
    segment(f, O2, r, 20, 130, BLUE); f.seg(along(O2, 20, r), along(O2, 130, r), color=INK)
    f.label(along(O2, 75, r * 0.82), "minor segment", size=11, bold=True)
    f.label(along(O2, 250, r * 0.3), "major segment", size=11, bold=True, color=HELP)
    name(f, along(O2, 20, r), "A", 20); name(f, along(O2, 130, r), "B", 130); f.dot(O2)
    f.label(P(0, -r - 24), "sector: two radii and an arc", size=12, bold=True)
    f.label(P(220, -r - 24), "segment: a chord and an arc", size=12, bold=True)
    return f

@fig
def sector_angle():
    f = Fig("sector_angle"); r = 100; O = P(0, 0); a1, a2 = 15, 85
    f.circle(O, r, color=HELP, w=1.2, dash="4 4"); sector(f, O, r, a1, a2, PINK)
    angle(f, O, a1, a2, "θ", 70, r=26)
    rlabel(f, O, a1, r, "r", side=-1)
    f.label(along(O, (a1 + a2) / 2, r + 16), "arc = (θ/360) × 2πr", size=12, bold=True, color=GIVEN)
    f.label(P(0, -r - 22), "area = (θ/360) × πr²", size=13, bold=True, color=ASK)
    return f

# ---------------------------------------------------------------- worked examples
@fig
def ex1_sector_30():
    f = Fig("ex1_sector_30"); k = 22; r = 4 * k; O = P(0, 0)
    f.circle(O, r, color=INK, w=2); sector(f, O, r, 60, 90, PINK, k, expect=30 / 360 * math.pi * 16)
    f.poly([O] + arc_pts(O, r, 90, 60), fill=GREY, color=INK)
    sector(f, O, r, 60, 90, PINK, k)
    angle(f, O, 60, 90, "30°", 30, r=26); rlabel(f, O, 60, r, "4 cm", side=-1)
    name(f, O, "O", 270); name(f, along(O, 60, r), "A", 60); name(f, along(O, 90, r), "B", 90)
    return f

@fig
def ex2_segment_120():
    f = Fig("ex2_segment_120"); k = 5; r = 21 * k; O = P(0, 0); a1, a2 = 30, 150
    f.circle(O, r, color=INK, w=2)
    A, B = along(O, a1, r), along(O, a2, r); M = mid = mul(add(A, B), 0.5)
    tri = 0.5 * 21 * 21 * math.sin(math.radians(120))
    segment(f, O, r, a1, a2, BLUE, k, expect=120 / 360 * 22 / 7 * 441 * (math.pi / (22 / 7)) - tri)
    f.seg(O, A); f.seg(O, B); f.seg(A, B); f.seg(O, M, color=ASK, dash="5 4"); rmark(f, M, A, O, s=8)
    assert abs(dist(O, M) / k - 10.5) < 1e-9 and abs(dist(A, B) / k - 21 * math.sqrt(3)) < 1e-9
    angle(f, O, a1, a2, "120°", 120, r=22)
    name(f, O, "O", 270); name(f, A, "A", a1); name(f, B, "B", a2); name(f, M, "M", 300, off=12); name(f, along(O, 90, r), "Y", 90)
    rlabel(f, O, a1, r, "21 cm", side=-1)
    return f

# ---------------------------------------------------------------- exercise answers
@fig
def q2_quadrant():
    f = Fig("q2_quadrant"); k = 28; r = 3.5 * k; O = P(0, 0)
    f.circle(O, r, color=INK, w=2); sector(f, O, r, 0, 90, PINK, k, expect=math.pi * 3.5 ** 2 / 4)
    rmark(f, O, along(O, 0, r), along(O, 90, r)); rlabel(f, O, 0, r, "3.5 cm", side=-1)
    f.label(P(0, -r - 22), "circumference 22 cm → r = 3.5 cm", size=12, bold=True, color=GIVEN)
    return f

@fig
def q3_clock():
    f = Fig("q3_clock"); k = 7; r = 14 * k; O = P(0, 0)
    f.circle(O, r, color=INK, w=2.5)
    for h in range(12):
        a = 90 - 30 * h; f.seg(along(O, a, r * 0.9), along(O, a, r), color=INK, w=2)
    sector(f, O, r * 0.86, 60, 90, YELLOW)
    f.seg(O, along(O, 90, r * 0.86), color=ASK, w=3); f.seg(O, along(O, 60, r * 0.86), color=ASK, w=3, dash="5 4")
    angle(f, O, 60, 90, "30°", 30, r=30)
    f.label(P(0, -r - 22), "5 minutes = 5/60 of a turn = 30°", size=12, bold=True, color=GIVEN)
    return f

def chord_figure(name_, rr, theta, k, minor_expect=None, show_major_sector=False, label=""):
    f = Fig(name_); r = rr * k; O = P(0, 0); a1 = 90 - theta / 2; a2 = 90 + theta / 2
    if show_major_sector:
        f.poly([O] + arc_pts(O, r, a2, a1), fill=GREEN, color=INK)
        f.poly([O] + arc_pts(O, r, a1, a2), fill="#ffffff", color=INK)
    else: f.circle(O, r, color=INK, w=2)
    A, B = along(O, a1, r), along(O, a2, r)
    segment(f, O, r, a1, a2, BLUE, k, expect=minor_expect)
    f.seg(O, A); f.seg(O, B); f.seg(A, B)
    if abs(theta - 90) < 1e-9: rmark(f, O, A, B, s=10)
    else: angle(f, O, a1, a2, f"{theta}°", theta, r=22)
    rlabel(f, O, a1, r, f"{rr} cm", side=-1)
    name(f, O, "O", 270); name(f, A, "A", a1); name(f, B, "B", a2)
    if label: f.label(P(0, -r - 22), label, size=12, bold=True, color=GIVEN)
    return f

@fig
def q4_right_chord():
    return chord_figure("q4_right_chord", 10, 90, 9, minor_expect=3.14 * 100 / 4 * math.pi / 3.14 - 50, show_major_sector=True,
                        label="blue: minor segment · green: major sector")

@fig
def q5_60_21():
    return chord_figure("q5_60_21", 21, 60, 5, minor_expect=math.pi * 441 / 6 - math.sqrt(3) / 4 * 441)

@fig
def q6_60_15():
    return chord_figure("q6_60_15", 15, 60, 6, minor_expect=math.pi * 225 / 6 - math.sqrt(3) / 4 * 225,
                        label="blue: minor segment; the rest of the disc: major segment")

@fig
def q7_120_12():
    return chord_figure("q7_120_12", 12, 120, 8, minor_expect=math.pi * 144 / 3 - 0.5 * 144 * math.sin(math.radians(120)))

@fig
def q8_horse():
    f = Fig("q8_horse"); k = 12; s = 15 * k; O = P(0, 0)
    f.poly([O, P(s, 0), P(s, s), P(0, s)], fill="#f1f8e9", color=INK)
    sector(f, O, 10 * k, 0, 90, "#aed581", k, expect=math.pi * 100 / 4)
    sector(f, O, 5 * k, 0, 90, "#689f38", k, expect=math.pi * 25 / 4)
    f.dot(O); f.label(P(-8, -16), "peg", size=12, bold=True, anchor="end")
    f.label(P(2.6 * k, 1.6 * k - 5), "5 m", size=11, bold=True, color="#ffffff")
    f.label(P(7.3 * k, 3 * k - 5), "10 m", size=11, bold=True)
    f.label(P(s / 2, -20), "15 m", size=12, bold=True, color=GIVEN)
    return f

@fig
def q9_brooch():
    f = Fig("q9_brooch"); k = 3; r = 17.5 * k; O = P(0, 0)
    for i in range(10):
        sector(f, O, r, i * 36, (i + 1) * 36, YELLOW if i % 2 else "#ffe082", k, expect=math.pi * 17.5 ** 2 / 10)
    for i in range(5): f.seg(along(O, i * 36, r), along(O, i * 36 + 180, r), color="#9e9e9e", w=2.4)
    f.circle(O, r, color="#9e9e9e", w=3)
    f.label(P(0, -r - 22), "diameter 35 mm: 10 equal sectors", size=12, bold=True, color=GIVEN)
    return f

@fig
def q10_umbrella():
    f = Fig("q10_umbrella"); k = 2; r = 45 * k; O = P(0, 0)
    for i in range(8): sector(f, O, r, i * 45, (i + 1) * 45, "#ef9a9a" if i % 2 else "#90caf9", k, expect=math.pi * 2025 / 8)
    for i in range(8): f.seg(O, along(O, i * 45, r), color=INK, w=2)
    f.label(P(0, -r - 22), "8 ribs: 8 equal sectors of 45°", size=12, bold=True, color=GIVEN)
    return f

@fig
def q11_wipers():
    f = Fig("q11_wipers"); k = 3; r = 25 * k
    for cx in (0, 2 * r + 20):
        O = P(cx, 0); sector(f, O, r, 32.5, 147.5, "#b3e5fc", k, expect=115 / 360 * math.pi * 625)
        f.dot(O); angle(f, O, 32.5, 147.5, "115°", 115, r=20)
    f.label(P(r + 10, -20), "each blade 25 cm; the sweeps do not overlap", size=12, bold=True, color=GIVEN)
    return f

@fig
def q12_lighthouse():
    f = Fig("q12_lighthouse"); k = 9; r = 16.5 * k; O = P(0, 0)
    f.poly([P(-40, -10), P(r + 40, -10), P(r + 40, r * 0.8), P(-40, r * 0.8)], fill="#e3f2fd", color="#e3f2fd")
    sector(f, O, r, 5, 85, "#ef9a9a", k, expect=80 / 360 * math.pi * 16.5 ** 2)
    f.poly([P(-6, -10), P(6, -10), P(3, 14), P(-3, 14)], fill="#ffffff", color=INK)
    angle(f, O, 5, 85, "80°", 80, r=26); rlabel(f, O, 5, r, "16.5 km", side=-1)
    return f

@fig
def q13_table_cover():
    f = Fig("q13_table_cover"); k = 3; r = 28 * k; O = P(0, 0)
    f.circle(O, r, color=INK, w=2)
    tri = math.sqrt(3) / 4 * 28 ** 2
    for i in range(6):
        segment(f, O, r, 90 + 60 * i, 150 + 60 * i, "#ce93d8", k, expect=math.pi * 784 / 6 - tri)
    hexa = [along(O, 90 + 60 * i, r) for i in range(6)]
    for i in range(6): f.seg(hexa[i], hexa[(i + 1) % 6], color=INK)
    f.seg(O, hexa[0], color=GIVEN, dash="4 4"); rlabel(f, O, 90, r, "28 cm", side=1)
    f.dot(O)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
