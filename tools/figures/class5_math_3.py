"""Figures for class 5 maths Ch 3, Angles as Turns. Angles are measured in TURNS (exact Fractions of a
full turn); every arc drawn is asserted to sweep exactly the turn written next to it, every
acute/right/obtuse label is computed from the drawn angle, clock hands are placed from the minutes,
and compass directions are worked out by turning step by step."""
import math, os, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8"

def ts(q):
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

def kind(q):
    """Name of an angle given in turns."""
    q = F(q)
    if q < F(1, 4): return "acute"
    if q == F(1, 4): return "right"
    if q < F(1, 2): return "obtuse"
    if q == F(1, 2): return "straight"
    if q < 1: return "more than a straight angle"
    return "full turn"

def sector(f, c, r, a1, q, fill, cw=False):
    """Filled sector from direction a1 turning by q (anticlockwise, or clockwise if cw)."""
    sweep = float(q) * 360 * (-1 if cw else 1)
    n = max(4, int(abs(sweep) / 6))
    pts = [c] + [along(c, a1 + sweep * k / n, r) for k in range(n + 1)]
    f.poly(pts, fill=fill, color=fill)

def arm(f, c, a, L, color=INK, w=3, head=False):
    e = along(c, a, L)
    f.seg(c, e, color=color, w=w)
    if head:
        for s in (1, -1): f.seg(along(e, a + 180 + 28 * s, 11), e, color=color, w=w)
    return e

def turn_pic(f, c, a_start, q, L=70, label=None, cw=False, fill=YELLOW, show_kind=False, r=26):
    """Fixed arm at a_start, turned arm after turning by q. Returns the end direction."""
    q = F(q)
    a_end = a_start + float(q) * 360 * (-1 if cw else 1)
    if q > 0: sector(f, c, r, a_start, q, fill, cw=cw)
    arm(f, c, a_start, L, color=GIVEN)
    arm(f, c, a_end, L, color=ASK)
    f.dot(c)
    mid = a_start + float(q) * 180 * (-1 if cw else 1)
    if label: f.label(along(c, mid, r + 16) if q < 1 else add(c, (0, -r - 16)), label, size=12, bold=True)
    if show_kind: f.label(add(c, (0, -L - 18)), kind(q), size=12, color=ANS, bold=True)
    return a_end

# ---------------------------------------------------------------- kinds of turns
@fig
def turn_kinds():
    f = Fig("turn_kinds")
    items = [(F(1), "full turn"), (F(1, 2), "1/2 turn: straight"), (F(1, 4), "1/4 turn: right"),
             (F(1, 12), "less than 1/4: acute"), (F(3, 8), "between 1/4 and 1/2: obtuse")]
    for k, (q, name) in enumerate(items):
        c = P(k * 170, 0)
        if q == 1:
            f.poly([along(c, t * 10, 26) for t in range(36)], fill=YELLOW, color=YELLOW)
            arm(f, c, 0, 62, color=GIVEN); f.seg(c, along(c, 0, 62), color=ASK, w=2, dash="6,4"); f.dot(c)
        else:
            turn_pic(f, c, 0, q, L=62)
        if q < F(1, 2) and q != 1:
            assert kind(q) in name
        f.label(add(c, (10, -38)), name, size=12, bold=True)
    f.label(P(-20, 92), "blue arm stays still; red arm turns anticlockwise (yellow = the turn)", anchor="start", size=12, color=HELP)
    return f

@fig
def quarter_half_three():
    f = Fig("quarter_half_three")
    for k, q in enumerate([F(1, 4), F(1, 2), F(3, 4)]):
        c = P(k * 190, 0)
        f.circle(c, 60, color=INK, w=1.6)
        sector(f, c, 60, 90, q, YELLOW, cw=True)
        f.circle(c, 60, color=INK, w=1.6)
        arm(f, c, 90, 60, color=GIVEN, w=2); arm(f, c, 90 - float(q) * 360, 60, color=ASK, w=2)
        f.label(P(c[0], -82), f"{ts(q)} turn" + {F(1, 4): " = right angle", F(1, 2): " = straight angle", F(3, 4): ""}[q], size=12, bold=True)
    return f

# ---------------------------------------------------------------- two acute turns
@fig
def two_acute():
    f = Fig("two_acute")
    for k, (a, b) in enumerate([(F(1, 12), F(1, 12)), (F(1, 6), F(1, 6))]):
        c = P(k * 260, 0)
        sector(f, c, 30, 0, a, YELLOW); sector(f, c, 40, float(a) * 360, b, GREEN)
        arm(f, c, 0, 80, color=GIVEN); arm(f, c, float(a) * 360, 80, color=HELP, w=2); arm(f, c, float(a + b) * 360, 80, color=ASK)
        f.dot(c)
        tot = a + b
        f.label(add(c, (40, -24)), f"{ts(a)} + {ts(b)} = {ts(tot)} turn: {kind(tot)}", size=12, bold=True, color=ANS if kind(tot) == "acute" else ASK)
        assert kind(a) == kind(b) == "acute"
    return f

# ---------------------------------------------------------------- the house of books
HOUSE = {}
def house(answers):
    """A house built from book covers. Each corner marked with a letter; returns (letter -> turns)."""
    f = Fig("house_ans" if answers else "house_q")
    s = 1.0
    seg = lambda p, q, **k: f.seg(P(*p), P(*q), **k)
    # floor
    f.seg(P(-30, 0), P(430, 0), color=HELP, w=2)
    # left block: two upright covers on the floor, a flat cover on top
    seg((20, 0), (20, 90), w=3); seg((120, 0), (120, 90), w=3); seg((0, 90), (150, 90), w=3)
    # a cover leaning inside the left block, from the floor to the right upright
    lean_foot, lean_top = P(40, 0), P(120, 70)
    f.seg(lean_foot, lean_top, w=3)
    # upper storey: uprights on the flat cover, a roof of two covers
    seg((30, 90), (30, 170), w=3); seg((110, 90), (110, 170), w=3); seg((15, 170), (125, 170), w=3)
    roof_l, roof_top, roof_r = P(10, 160), P(70, 200), P(130, 160)
    f.seg(roof_l, roof_top, w=3); f.seg(roof_top, roof_r, w=3)
    # right part: a tent of two covers on a low table, and a box beside it
    seg((170, 0), (170, 50), w=3); seg((250, 0), (250, 50), w=3); seg((160, 50), (340, 50), w=3)
    tent_l, tent_top, tent_r = P(180, 50), P(215, 150), P(250, 50)
    f.seg(tent_l, tent_top, w=3); f.seg(tent_top, tent_r, w=3)
    seg((300, 0), (300, 50), w=3); seg((340, 0), (340, 50), w=3)
    marks = {
        "A": (roof_top, dirto(roof_top, roof_l), dirto(roof_top, roof_r)),
        "B": (P(30, 90), 0, 90),                       # upright on the flat cover
        "C": (tent_top, dirto(tent_top, tent_l), dirto(tent_top, tent_r)),
        "D": (lean_foot, 0, dirto(lean_foot, lean_top)),
        "E": (lean_top, dirto(lean_top, lean_foot), 270),
        "F": (P(170, 0), 0, 90),
        "G": (P(340, 50), 180, 270),
        "H": (tent_r, 0, dirto(tent_r, tent_top)),
    }
    out = {}
    for L, (v, a1, a2) in marks.items():
        sw = (a2 - a1) % 360
        assert sw < 180, (L, sw)
        out[L] = sw
        f.angle(v, a1, a2, "", r=16, color=ASK)
        mid = a1 + sw / 2
        f.label(along(v, mid, 34), L, size=13, bold=True, color=GIVEN)
    if answers:
        for L, sw in out.items():
            pass
    return f, out

@fig
def house_q():
    f, out = house(False)
    return f

@fig
def house_ans():
    f, out = house(True)
    def k(sw): return "acute" if sw < 89.5 else ("right" if sw < 90.5 else "obtuse")
    names = {L: k(sw) for L, sw in out.items()}
    assert names == {"A": "obtuse", "B": "right", "C": "acute", "D": "acute", "E": "acute",
                     "F": "right", "G": "right", "H": "obtuse"}, names
    HOUSE.update(names)
    y = -30
    txt = "   ".join(f"{L}: {names[L]}" for L in "ABCDEFGH")
    f.label(P(200, y), txt, size=12, color=ANS, bold=True)
    return f

# ---------------------------------------------------------------- a 5-sided shape
def interior(poly):
    n = len(poly); out = []
    for i in range(n):
        p, v, q = poly[i - 1], poly[i], poly[(i + 1) % n]
        a1, a2 = dirto(v, q), dirto(v, p)
        out.append((a2 - a1) % 360)
    return out

@fig
def pentagon():
    f = Fig("pentagon")
    k = 34
    pts = [P(0, 0), P(6 * k, 0), P(6 * k, 3 * k), P(3 * k, 6 * k), P(0, 2 * k)]
    angs = interior(pts)
    assert abs(sum(angs) - 540) < 1e-6
    kinds = ["right" if abs(a - 90) < 1e-6 else ("acute" if a < 90 else "obtuse") for a in angs]
    assert sorted(kinds) == ["acute", "obtuse", "obtuse", "right", "right"], kinds
    f.poly(pts, fill=GREEN)
    for i, v in enumerate(pts):
        a1 = dirto(v, pts[(i + 1) % 5]); a2 = dirto(v, pts[i - 1])
        if kinds[i] == "right": f.right(v, a1, s=12)
        else: f.angle(v, a1, a2, "", r=18, color=ASK if kinds[i] == "acute" else GIVEN)
        f.label(along(v, a1 + angs[i] / 2, 40), kinds[i], size=12, bold=True, color=ASK if kinds[i] == "acute" else (GIVEN if kinds[i] == "obtuse" else INK))
    return f

# ---------------------------------------------------------------- gymnasts' legs
GYM = [(50, "acute"), (90, "right"), (120, "obtuse"), (155, "obtuse"), (180, "straight")]
def gym(answers):
    f = Fig("gymnasts_ans" if answers else "gymnasts_q")
    for k, (deg, name) in enumerate(GYM):
        c = P(k * 150, 0)
        a1, a2 = 270 - deg / 2, 270 + deg / 2
        arm(f, c, a1, 60, head=True); arm(f, c, a2, 60, head=True); f.dot(c)
        f.angle(c, a1, a2, "", r=16, color=ASK, expect=deg)
        f.label(P(c[0], 20), f"leg pair {k + 1}", size=12, bold=True)
        if answers:
            q = F(deg, 360)
            assert kind(q) == name
            f.label(P(c[0], -78), name, size=13, bold=True, color=ANS)
    return f

@fig
def gymnasts_q(): return gym(False)

@fig
def gymnasts_ans(): return gym(True)

# ---------------------------------------------------------------- angle measuring tools
@fig
def tool8():
    f = Fig("tool8")
    c = P(0, 0); R = 80
    for k in range(8):
        sector(f, c, R, k * 45, F(1, 8), [GREY, "#cfd8dc"][k % 2])
    f.circle(c, R, color=INK, w=1.6)
    for k in range(8): f.seg(c, along(c, k * 45, R), color=HELP, w=1, dash="4,3")
    arm(f, c, 0, R + 14, color=ASK, w=3)
    f.label(along(c, 0, R + 30), "start (A)", size=12, color=ASK, bold=True, anchor="start")
    # the two cut-out tools
    t1 = P(200, -40); sector(f, t1, 80, 0, F(1, 8), YELLOW); f.label(add(t1, (40, -16)), "1/8 tool", size=12, bold=True)
    t2 = P(330, -40); sector(f, t2, 80, 0, F(2, 8), ORANGE); f.label(add(t2, (40, -16)), "2/8 = 1/4 tool", size=12, bold=True)
    return f

@fig
def tool12():
    f = Fig("tool12")
    c = P(0, 0); R = 80
    for k in range(6):
        sector(f, c, R, k * 60, F(1, 6), [GREY, "#cfd8dc"][k % 2])
    f.circle(c, R, color=INK, w=1.6)
    for k in range(12): f.seg(c, along(c, k * 30, R), color=HELP, w=1, dash="2,4" if k % 2 else "4,3")
    t1 = P(170, -40); sector(f, t1, 80, 0, F(1, 6), GREEN); f.label(add(t1, (40, -16)), "1/6 tool", size=12, bold=True)
    t2 = P(290, -40); sector(f, t2, 80, 0, F(2, 6), BLUE); f.label(add(t2, (40, -16)), "2/6 = 1/3 tool", size=12, bold=True)
    t3 = P(410, -40); sector(f, t3, 80, 0, F(1, 12), PINK); f.label(add(t3, (40, -16)), "1/12 tool", size=12, bold=True)
    assert F(1, 6) / 2 == F(1, 12)
    return f

@fig
def tool_turns():
    f = Fig("tool_turns")
    for k, q in enumerate([F(1, 8), F(2, 8), F(3, 8), F(4, 8), F(6, 8), F(8, 8)]):
        c = P(k * 130, 0)
        f.circle(c, 44, color=HELP, w=1)
        sector(f, c, 44, 0, q, YELLOW)
        f.circle(c, 44, color=HELP, w=1)
        arm(f, c, 0, 48, color=GIVEN, w=2)
        if q < 1: arm(f, c, float(q) * 360, 48, color=ASK, w=2)
        name = {F(1, 8): "1/8", F(1, 4): "2/8 = 1/4: right", F(3, 8): "3/8", F(1, 2): "4/8 = 1/2: straight", F(3, 4): "6/8 = 3/4", F(1): "8/8 = full"}[q]
        f.label(P(c[0], -64), name, size=11, bold=True)
    return f

# ---------------------------------------------------------------- where did the turn start? (clockwise turns)
LUT = [(F(1, 2), -45), (F(1, 2), 55), (F(1, 8), 0), (F(1, 8), -45), (F(1, 4), 135), (F(1, 4), 270)]
def lut(answers):
    f = Fig("start_ans" if answers else "start_q")
    for k, (q, end) in enumerate(LUT):
        c = P((k // 2) * 200, -(k % 2) * 150)
        f.circle(c, 55, color=INK, w=2)
        f.seg(add(c, (-62, 0)), add(c, (62, 0)), color=HELP, w=1, dash="4,4"); f.seg(add(c, (0, -62)), add(c, (0, 62)), color=HELP, w=1, dash="4,4")
        start = end + float(q) * 360          # the turn was CLOCKWISE from start to end
        if answers:
            sector(f, c, 30, start, q, YELLOW, cw=True)
            arm(f, c, start, 50, color=GIVEN, w=2.4, head=True)
            assert abs(((start - float(q) * 360) - end) % 360) < 1e-9
        arm(f, c, end, 50, color=ASK, w=2.4, head=True)
        if k % 2 == 0: f.label(P(c[0], 80), f"{ts(q)} turn clockwise", size=12, bold=True)
    if answers: f.label(P(200, -235), "red = where the arm ended; blue = where it started", size=12, color=HELP)
    return f

@fig
def start_q(): return lut(False)

@fig
def start_ans(): return lut(True)

# ---------------------------------------------------------------- guess the angles on dot paper
DOTS = [(F(1, 8), 0), (F(1, 4), 30), (F(3, 8), 90), (F(1, 12), 0), (F(1, 6), 180), (F(1, 3), 0), (F(5, 12), 120)]
def dotgrid(f, x0, y0, x1, y1, s=20):
    for i in range(int(x0 // s), int(x1 // s) + 1):
        for j in range(int(y0 // s), int(y1 // s) + 1):
            f.items.append(("dot", P(i * s, j * s), "#b0bec5"))
            f._track(P(i * s, j * s))

def guess(answers):
    f = Fig("guess_ans" if answers else "guess_q")
    dotgrid(f, -80, -320, 720, 100)
    for k, (q, a0) in enumerate(DOTS):
        c = P((k % 4) * 200, -(k // 4) * 210)
        a1 = a0 + float(q) * 360
        arm(f, c, a0, 70, w=2.6); arm(f, c, a1, 70, w=2.6); f.dot(c)
        f.angle(c, a0, a1, "", r=18, color=ASK, expect=float(q) * 360)
        txt = f"({'abcdefg'[k]})" + (f" {ts(q)} turn: {kind(q)}" if answers else "")
        f.label(add(c, (0, -88)), txt, size=12, bold=True, color=ANS if answers else GIVEN)
    return f

@fig
def guess_q(): return guess(False)

@fig
def guess_ans(): return guess(True)

# ---------------------------------------------------------------- arrow turns (b)-(d)
ARROWS = [(F(3, 8), "a"), (F(5, 8), "b"), (F(1, 8), "c"), (F(7, 12), "d")]
def arrows(answers):
    f = Fig("arrows_ans" if answers else "arrows_q")
    for k, (q, L) in enumerate(ARROWS):
        c = P(k * 170, 0)
        f.circle(c, 60, color=INK, w=1.6)
        f.seg(add(c, (-60, 0)), add(c, (60, 0)), color=HELP, w=1, dash="4,4"); f.seg(add(c, (0, -60)), add(c, (0, 60)), color=HELP, w=1, dash="4,4")
        if answers: sector(f, c, 30, 90, q, YELLOW, cw=True)
        arm(f, c, 90, 56, color=GIVEN, w=2.4, head=True)
        arm(f, c, 90 - float(q) * 360, 56, color=ASK, w=2.4, head=True)
        f.carc(c, 40, 90 - float(q) * 360, 90, color=ASK, w=1.4, dash="4,3")
        f.label(P(c[0] - 60, 66), f"({L})", size=12, bold=True)
        if answers:
            parts = {F(3, 8): "1/4 + 1/8 = 3/8", F(5, 8): "1/2 + 1/8 = 5/8", F(1, 8): "1/8", F(7, 12): "1/2 + 1/12 = 7/12"}[q]
            a, b = (parts.split(" = ")[0].split(" + ") + ["0"])[:2]
            assert F(a) + F(b) == q
            f.label(P(c[0], -80), parts + " turn", size=12, bold=True, color=ANS)
    f.label(P(170 * 1.5, 92), "the arrow starts pointing up (blue) and turns clockwise to the red arrow", size=12, color=HELP)
    return f

@fig
def arrows_q(): return arrows(False)

@fig
def arrows_ans(): return arrows(True)

# ---------------------------------------------------------------- shapes (a)-(c)
def shapes(answers):
    f = Fig("shapes_ans" if answers else "shapes_q")
    out = {}
    def mark(name, v, p, q, dx=0, dy=0):
        a1, a2 = dirto(v, p), dirto(v, q)
        sw = (a2 - a1) % 360
        if sw > 180: a1, a2, sw = a2, a1, 360 - sw
        tq = F(round(sw), 360)
        assert abs(sw - round(sw)) < 1e-6
        out[name] = tq
        if tq == F(1, 4): f.right(v, a1, s=11, color=ASK)
        else: f.angle(v, a1, a2, "", r=18, color=ASK)
        f.label(add(along(v, a1 + sw / 2 + 180, 18), (dx, dy)), name, size=13, bold=True, color=GIVEN)
        if answers:
            f.label(along(v, a1 + sw / 2, 46), f"{ts(tq)}", size=12, bold=True, color=ANS)
    # (a) two crossing lines and a third line: a triangle A, B', C with turns 1/6, 1/12, 1/4
    A = P(0, 0); C = along(A, 0, 120)
    Bp = meet(A, 60, C, 90)
    f.seg(A, along(A, 60, dist(A, Bp) + 20), w=2.4); f.seg(along(C, 90, dist(C, Bp) + 20), along(C, 270, 50), w=2.4)
    f.seg(along(A, 180, 10), along(C, 0, 50), w=2.4)
    mark("A", A, C, Bp); mark("B'", Bp, A, C); mark("C", C, Bp, A)
    f.label(P(70, -40), "(a)", size=12, bold=True)
    # (b) a rhombus D E D' E' with turns 1/6 and 1/3
    o = P(230, 20); s = 120
    D = o; E = along(D, 30, s); Dp = along(E, -30, s); Ep = along(D, -30, s)
    f.poly([D, E, Dp, Ep], fill="#ffffff")
    mark("D", D, E, Ep, dx=-6); mark("E", E, Dp, D, dy=6); mark("D'", Dp, Ep, E, dx=6); mark("E'", Ep, D, Dp, dy=-6)
    f.label(P(o[0] + s * math.cos(math.radians(30)), -90), "(b)", size=12, bold=True)
    # (c) a right trapezium: right angles at F and G', 1/8 at G and 3/8 at F'
    Gp, Fp, Fq = P(500, 90), P(630, 90), P(500, -40)
    G = P(630 + 130, -40)
    f.poly([Fq, G, Fp, Gp], fill="#ffffff")
    mark("F", Fq, G, Gp); mark("G", G, Fp, Fq); mark("F'", Fp, Gp, G); mark("G'", Gp, Fq, Fp)
    f.label(P(620, -76), "(c)", size=12, bold=True)
    want = {"A": F(1, 6), "B'": F(1, 12), "C": F(1, 4), "D": F(1, 6), "E": F(1, 3), "D'": F(1, 6), "E'": F(1, 3),
            "F": F(1, 4), "G": F(1, 8), "F'": F(3, 8), "G'": F(1, 4)}
    assert out == want, out
    return f

@fig
def shapes_q(): return shapes(False)

@fig
def shapes_ans(): return shapes(True)

# ---------------------------------------------------------------- draw angles on given lines
LINES = [(F(1, 2), 90, "a"), (F(1, 4), -45, "b"), (F(1, 8), 90, "c"), (F(1, 12), 30, "d"), (F(1, 4), 0, "e")]
def given_lines(answers):
    f = Fig("lines_ans" if answers else "lines_q")
    for k, (q, a, L) in enumerate(LINES):
        c = P(k * 150, 0)
        arm(f, c, a, 80, w=2.6); f.dot(c)
        f.label(add(c, (0, 100)), f"({L}) {ts(q)} turn", size=12, bold=True)
        if answers:
            a2 = a + float(q) * 360
            arm(f, c, a2, 80, color=ASK, w=2.6)
            f.angle(c, a, a2, "", r=20, color=ASK, expect=float(q) * 360)
    return f

@fig
def lines_q(): return given_lines(False)

@fig
def lines_ans(): return given_lines(True)

# ---------------------------------------------------------------- draw these turns
DRAW = [(F(1, 2), "1/2"), (F(1, 4), "1/4"), (F(2, 4), "2/4"), (F(1, 6), "1/6"), (F(4, 6), "4/6"), (F(3, 12), "3/12"),
        (F(1, 2) + F(1, 4), "1/2 + 1/4"), (F(1, 8) + F(1, 6), "1/8 + 1/6")]
@fig
def draw_turns():
    f = Fig("draw_turns")
    for k, (q, txt) in enumerate(DRAW):
        c = P((k % 4) * 170, -(k // 4) * 170)
        turn_pic(f, c, 0, q, L=60, r=22)
        f.label(P(c[0], c[1] - 78), f"{txt} = {ts(q)} turn" if txt != ts(q) else f"{txt} turn", size=12, bold=True)
        f.label(P(c[0], c[1] - 96), kind(q), size=12, bold=True, color=ANS)
    assert F(1, 8) + F(1, 6) == F(7, 24) and kind(F(7, 24)) == "obtuse"
    return f

# ---------------------------------------------------------------- clocks
def clock(f, c, minutes, label, R=50):
    f.circle(c, R, color=INK, w=2)
    for h in range(12):
        a = 90 - h * 30
        f.seg(along(c, a, R - 6), along(c, a, R), w=1.6)
        f.text(along(c, a, R - 15), str(12 if h == 0 else h), size=9)
    arm(f, c, 90, R - 18, color=GIVEN, w=2)
    end = 90 - minutes * 6
    if minutes % 60: sector(f, c, 18, 90, F(minutes, 60), YELLOW, cw=True)
    arm(f, c, end, R - 10, color=ASK, w=2.6, head=True)
    f.dot(c)
    f.label(P(c[0], c[1] - R - 18), label, size=12, bold=True)

@fig
def clocks():
    f = Fig("clocks")
    items = [(15, "(a) 15 min = 1/4 turn"), (30, "(b) 30 min = 1/2 turn"), (45, "(c) 45 min = 3/4 turn"), (5, "(d) 1/12 turn = 5 min"),
             (60, "(e) full turn = 60 min"), (10, "(f) 1/6 turn = 10 min"), (20, "(g) 4/12 turn = 20 min")]
    for k, (m, lab) in enumerate(items):
        clock(f, P((k % 4) * 170, -(k // 4) * 150), m, lab)
        q = F(m, 60)
        txt = lab.split(") ")[1]
        left, right = txt.split(" = ")
        if "min" in left: assert F(right.split()[0]) == q, txt          # "15 min = 1/4 turn"
        else:
            turn = F(1) if left.startswith("full") else F(left.split()[0])
            assert turn * 60 == int(right.split()[0]) == m, txt     # "1/12 turn = 5 min"
    assert F(15, 60) == F(1, 4) and F(45, 60) == F(3, 4) and 60 * F(1, 12) == 5 and 60 * F(1, 6) == 10 and 60 * F(4, 12) == 20
    f.label(P(-50, 90), "Every clock starts with the minute hand at 12 (blue); red shows where it ends.", anchor="start", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- creatures turning
def bug(f, c, a, fill):
    """A little bug pointing in direction a (head = small circle)."""
    body = [along(c, a + t * 10, 16 if t % 18 == 0 else 12) for t in range(36)]
    f.poly([along(c, a + 180 + d, 14) for d in (-40, 40)] + [along(c, a, 22)], fill=fill)
    head = along(c, a, 24)
    f.poly([along(head, t * 30, 6) for t in range(12)], fill=INK, color=INK)

BUGS = [(180, 90, "ladybird"), (0, 270, "snail"), (180, 270, "bee"), (90, 0, "ant")]
def bugs(answers):
    f = Fig("bugs_ans" if answers else "bugs_q")
    for k, (a0, a1, name) in enumerate(BUGS):
        x = (k % 2) * 300; y = -(k // 2) * 110
        bug(f, P(x, y), a0, [RED, ORANGE, YELLOW, GREY][k])
        f.seg(P(x + 50, y), P(x + 100, y), w=2); f.seg(P(x + 92, y + 6), P(x + 100, y)); f.seg(P(x + 92, y - 6), P(x + 100, y))
        bug(f, P(x + 150, y), a1, [RED, ORANGE, YELLOW, GREY][k])
        d = (a1 - a0) % 360
        assert d in (90, 270)
        way = "anticlockwise" if d == 90 else "clockwise"
        f.label(P(x + 75, y - 40), f"({'abcd'[k]}) {name}" + (f": {way}" if answers else ""), size=12, bold=True, color=ANS if answers else INK)
    return f

@fig
def bugs_q(): return bugs(False)

@fig
def bugs_ans(): return bugs(True)

# ---------------------------------------------------------------- directions
DIRS = ["North", "East", "South", "West"]          # clockwise order
def turn_dir(start, quarters):
    """quarters > 0 clockwise, < 0 anticlockwise (may be a Fraction of a right angle; must total whole)."""
    q = F(quarters); assert q.denominator == 1
    return DIRS[(DIRS.index(start) + int(q)) % 4]

TABLE = [("North", 2, "South"), ("South", -2, "North"), ("East", -4, "East"), ("West", 4, "West"), ("North", 5, "East"),
         ("South", 3 + F(1, 2) + F(1, 2), "South"), ("West", 2 - 4 * F(1, 2), "West")]

@fig
def compass():
    f = Fig("compass")
    c = P(0, 0)
    f.circle(c, 22, color=INK, w=1.6)
    for a, name in ((90, "NORTH"), (0, "EAST"), (270, "SOUTH"), (180, "WEST")):
        arm(f, along(c, a, 22), a, 40, head=True, w=2)
        f.label(along(c, a, 82 if a in (0, 180) else 76), name, size=12, bold=True)
    f.label(P(0, -110), "clockwise: North → East → South → West → North", size=12, color=ASK, bold=True)
    for s, q, e in TABLE:
        assert turn_dir(s, q) == e, (s, q, e)
    return f

@fig
def padma():
    f = Fig("padma")
    c = P(0, 0)
    places = [(90, "toy shop", PINK), (180, "bookshop", BLUE), (0, "parking", GREY), (270, "ice-cream cart", YELLOW)]
    for a, name, col in places:
        p = along(c, a, 110)
        w = 120
        f.poly([add(p, (-w / 2, -16)), add(p, (w / 2, -16)), add(p, (w / 2, 16)), add(p, (-w / 2, 16))], fill=col)
        f.text(p, name, size=12, bold=True)
    f.poly([along(c, t * 30, 12) for t in range(12)], fill=ORANGE)
    arm(f, c, 90, 50, color=ASK, w=3, head=True)
    f.label(P(0, -30), "Padma", size=12, bold=True, color=ASK)
    f.label(P(0, -150), "seen from above: Padma faces the toy shop", size=12, color=HELP)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
