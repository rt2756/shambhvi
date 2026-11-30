"""Figures for class 5 maths Ch 10, Symmetrical Designs. Every design is a list of coloured polygons;
a small checker turns or reflects the whole design and tests whether it lands exactly on itself, so
every "looks the same after a 1/4 turn" or "this is a line of symmetry" on a picture is computed."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8"

def key(poly, col):
    pts = sorted((round(x, 4) + 0.0, round(y, 4) + 0.0) for x, y in poly)
    return (col, tuple(pts))

def rot(p, a, c=(0, 0)):
    x, y = p[0] - c[0], p[1] - c[1]; r = math.radians(a)
    return (c[0] + x * math.cos(r) - y * math.sin(r), c[1] + x * math.sin(r) + y * math.cos(r))

def refl(p, a, c=(0, 0)):
    """Reflect in the line through c at angle a."""
    x, y = p[0] - c[0], p[1] - c[1]; r = math.radians(2 * a)
    return (c[0] + x * math.cos(r) + y * math.sin(r), c[1] + x * math.sin(r) - y * math.cos(r))

def same(design, mapper):
    A = {key(p, col) for p, col in design}
    B = {key([mapper(q) for q in p], col) for p, col in design}
    return A == B

def turns(design, c=(0, 0)):
    """The turns (in quarters) after which the design looks the same: subset of [1/4, 1/2, 3/4]."""
    return [q for q in (1, 2, 3) if same(design, lambda p: rot(p, -90 * q, c))]

def mirror_lines(design, c=(0, 0)):
    return [a for a in (0, 45, 90, 135) if same(design, lambda p: refl(p, a, c))]

def draw(f, design, dx=0, dy=0):
    for p, col in design:
        f.poly([P(x + dx, y + dy) for x, y in p], fill=col)

def lines(f, ls, c, L, color=ASK):
    for a in ls:
        f.seg(along(c, a, L), along(c, a + 180, L), color=color, w=1.6, dash="6,4")

# ---------------------------------------------------------------- letters (as thick strokes)
def bar(p, q, w=7):
    a = dirto(p, q)
    return [along(p, a + 90, w), along(q, a + 90, w), along(q, a - 90, w), along(p, a - 90, w)]

LETTERS = {
    "E": [bar((-20, -40), (-20, 40)), bar((-27, 40), (25, 40)), bar((-27, 0), (18, 0)), bar((-27, -40), (25, -40))],
    "N": [bar((-25, -40), (-25, 40)), bar((25, -40), (25, 40)), bar((-25, 40), (25, -40))],
    "X": [bar((-30, -30), (30, 30)), bar((-30, 30), (30, -30))],
    "T": [bar((-30, 40), (30, 40)), bar((0, 40), (0, -40))],
    "K": [bar((-20, -40), (-20, 40)), bar((-20, 0), (25, 40)), bar((-20, 0), (25, -40))],
    "V": [bar((-28, 40), (0, -40)), bar((28, 40), (0, -40))],
    "O": [[(-22, -40), (22, -40), (30, -30), (30, 30), (22, 40), (-22, 40), (-30, 30), (-30, -30)]],
    "H": [bar((-22, -40), (-22, 40)), bar((22, -40), (22, 40)), bar((-22, 0), (22, 0))],
    "I": [bar((0, -40), (0, 40))],
    "Y": [bar((0, -40), (0, 5)), bar((0, 5), (-28, 40)), bar((0, 5), (28, 40))],
}
# the O is a solid ring: approximate as an octagon outline made of 8 bars
o = LETTERS["O"][0]
LETTERS["O"] = [bar(o[i], o[(i + 1) % 8], 6) for i in range(8)]

def letter(L, col=GREEN):
    return [(p, col) for p in LETTERS[L]]

def sym_names(L):
    d = letter(L)
    ls = mirror_lines(d)
    return ls, turns(d)

@fig
def letters_lines():
    f = Fig("letters_lines")
    want = {"E": ([0], []), "N": ([], [2]), "X": ([0, 90], [1, 2, 3]), "T": ([90], []), "K": ([0], []), "V": ([90], []), "O": ([0, 90], [2])}
    for k, L in enumerate("ENXTKVO"):
        d = letter(L)
        ls, ts = mirror_lines(d), turns(d)
        ls = [a for a in ls if a in (0, 90)]
        assert (ls, ts) == want[L], (L, ls, ts)
        draw(f, d, dx=k * 95)
        lines(f, ls, P(k * 95, 0), 52)
        lab = {0: "—", 90: "|"}
        f.label(P(k * 95, -62), "half" if len(ls) == 1 else ("quarter" if len(ls) == 2 else "no"), size=11, bold=True, color=ANS if ls else ASK)
    f.label(P(285, 66), "red dashed lines = lines of symmetry; label = how much of the letter you need to draw", size=12, color=HELP)
    return f

@fig
def letters_turn():
    f = Fig("letters_turn")
    for r, L in enumerate("HIXY"):
        d = letter(L, col=PINK)
        ts = turns(d)
        want = {"H": [2], "I": [2], "X": [1, 2, 3], "Y": []}
        assert ts == want[L], (L, ts)
        for q in range(5):
            dd = [([rot(p, -90 * q) for p in poly], col) for poly, col in d]
            draw(f, dd, dx=q * 100, dy=-r * 100)
            dot = rot((22, 30) if L != "I" else (0, 30), -90 * q)
            f.poly([P(dot[0] + q * 100 + 4 * math.cos(t), dot[1] - r * 100 + 4 * math.sin(t)) for t in [i * math.pi / 6 for i in range(12)]], fill=ASK, color=ASK)
        f.label(P(500, -r * 100), ("yes, at 1/4, 1/2, 3/4 turns" if ts == [1, 2, 3] else "yes, at 1/2 turn") if ts else "no", anchor="start", size=12, bold=True, color=ANS if ts else ASK)
    for q, t in enumerate(["start", "1/4 turn", "1/2 turn", "3/4 turn", "full turn"]):
        f.label(P(q * 100, 66), t, size=12, bold=True)
    return f

# ---------------------------------------------------------------- firki
def firki():
    d = []
    for k in range(4):
        a = 90 * k
        tri = [(0, 0), rot((50, 0), a), rot((50, 50), a)]
        d.append((tri, YELLOW))
        d.append(([(0, 0), rot((50, 50), a), rot((0, 50), a)], ORANGE))
    return d

@fig
def firki_turns():
    f = Fig("firki_turns")
    d = firki()
    assert turns(d) == [1, 2, 3] and mirror_lines(d) == []
    for q in range(5):
        dd = [([rot(p, -90 * q) for p in poly], col) for poly, col in d]
        draw(f, dd, dx=q * 140)
        dot = rot((40, 40), -90 * q)
        f.poly([P(dot[0] + q * 140 + 5 * math.cos(t), dot[1] + 5 * math.sin(t)) for t in [i * math.pi / 6 for i in range(12)]], fill=ASK, color=ASK)
        f.label(P(q * 140, -70), ["start", "1/4 turn", "1/2 turn", "3/4 turn", "full turn"][q], size=12, bold=True)
    return f

# ---------------------------------------------------------------- making designs
def tri(c, a, s=22):
    return [along(c, a, s), along(c, a + 120, s), along(c, a + 240, s)]

def circ(c, r=16):
    return [along(c, 15 * k, r) for k in range(24)]

def design(level):
    d = [(circ((0, 0), 18), BLUE)]
    arms = {90: "tri", 270: "tri", 180: "tri", 0: "circ"}
    for a, kind in arms.items():
        c = along((0, 0), a, 50)
        d.append((tri(c, a) if kind == "tri" else circ(c), BLUE))
    if level >= 1:   # add a triangle on the right and a circle on the left
        d.append((tri(along((0, 0), 0, 50), 0), BLUE)); d = [x for x in d if not (x[0] == circ(along((0, 0), 0, 50)))]
        d.append((circ(along((0, 0), 0, 92)), BLUE)); d.append((circ(along((0, 0), 180, 92)), BLUE))
    if level >= 2:
        d.append((circ(along((0, 0), 90, 92)), BLUE)); d.append((circ(along((0, 0), 270, 92)), BLUE))
    return d

@fig
def designs():
    f = Fig("designs")
    expect = {0: ([], "no"), 1: ([2], "1/2 turn"), 2: ([1, 2, 3], "1/4 turn")}
    for lv in range(3):
        d = design(lv)
        ts = turns(d)
        assert ts == expect[lv][0], (lv, ts)
        draw(f, d, dx=lv * 260)
        ls = mirror_lines(d)
        if lv: lines(f, ls, P(lv * 260, 0), 115)
        f.label(P(lv * 260, -125), ["(a) the design", "(b) same after a 1/2 turn", "(c) same after a 1/4 turn"][lv], size=12, bold=True)
        f.label(P(lv * 260, -143), f"lines of symmetry: {len(ls)}", size=11, color=HELP)
    assert mirror_lines(design(0)) == [0] and len(mirror_lines(design(1))) == 2 and len(mirror_lines(design(2))) == 4
    return f

# ---------------------------------------------------------------- let us think: coloured squares
def checker():
    return [([(0, 0), (40, 0), (40, 40), (0, 40)], GREEN), ([(-40, 0), (0, 0), (0, 40), (-40, 40)], PINK),
            ([(-40, -40), (0, -40), (0, 0), (-40, 0)], GREEN), ([(0, -40), (40, -40), (40, 0), (0, 0)], PINK)]

def pinwheel_square():
    d = []
    for k in range(4):
        a = 90 * k
        d.append(([(0, 0), rot((40, 0), a), rot((40, 40), a)], BLUE))
        d.append(([(0, 0), rot((40, 40), a), rot((0, 40), a)], "#ffffff"))
    return d

@fig
def think_squares():
    f = Fig("think_squares")
    c = checker()
    assert turns(c) == [2] and mirror_lines(c) == [45, 135]
    draw(f, c); lines(f, [45, 135], P(0, 0), 60)
    f.label(P(0, -62), "same after a 1/2 turn, not a 1/4 turn", size=11, bold=True)
    f.label(P(0, -78), "2 lines of symmetry (the diagonals)", size=11, color=HELP)
    p = pinwheel_square()
    assert turns(p) == [1, 2, 3] and mirror_lines(p) == []
    draw(f, p, dx=260)
    f.label(P(260, -62), "same after every 1/4 turn (4 times a turn)", size=11, bold=True)
    f.label(P(260, -78), "no lines of symmetry", size=11, color=HELP)
    return f

@fig
def sq_tri_shape():
    f = Fig("sq_tri_shape")
    s = 40
    d = [([(-s, 0), (0, 0), (0, s), (-s, s)], BLUE), ([(0, 0), (s, 0), (s, s), (0, s)], BLUE),
         ([(-s, -s), (0, -s), (0, 0), (-s, 0)], BLUE), ([(0, -s), (s, -s), (s, 0), (0, 0)], BLUE)]
    for sx in (1, -1):
        for y0 in (0, -s):
            d.append(([(sx * s, y0), (sx * s, y0 + s), (sx * (s + s * math.sqrt(3) / 2), y0 + s / 2)], YELLOW))
    ls, ts = mirror_lines(d), turns(d)
    assert ls == [0, 90] and ts == [2], (ls, ts)
    draw(f, d); lines(f, ls, P(0, 0), 80)
    f.label(P(0, -96), "2 lines of symmetry; same after a 1/2 turn", size=12, bold=True)
    return f

# ---------------------------------------------------------------- block prints
def leaf(a, col):
    pts = [(0, 6), (14, 18), (24, 40), (18, 62), (0, 74), (-18, 62), (-24, 40), (-14, 18)]
    return ([rot(p, a) for p in pts], col)

def heart(a, col):
    pts = [(0, 10), (16, 26), (30, 44), (26, 62), (12, 66), (0, 56), (-12, 66), (-26, 62), (-30, 44), (-16, 26)]
    return ([rot(p, a) for p in pts], col)

@fig
def prints():
    f = Fig("prints")
    A = [leaf(90 * k, GREEN) for k in range(4)]
    B = [heart(90 * k, PURPLE) for k in range(4)]
    assert turns(A) == [1, 2, 3] and turns(B) == [1, 2, 3]
    assert len(mirror_lines(B)) == 4
    draw(f, A); draw(f, B, dx=280)
    f.label(P(0, -95), "A: same after every 1/4 turn", size=12, bold=True)
    f.label(P(280, -95), "B: same after every 1/4 turn", size=12, bold=True)
    f.label(P(280, -112), "and it has 4 lines of symmetry", size=11, color=HELP)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
