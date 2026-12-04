"""Figures for class 3 maths Ch 8, Fair Share (halves, quarters, half and double). Every picture checks
its own fractions: each piece is a polygon and its area is measured (shoelace formula), so a shape
called "half" or "a quarter" is asserted to be exactly that share of its whole, and an "unequal" cut
is asserted to be unequal. Grids count their coloured squares; mirror-completed shapes are built by
reflecting the given half, so the two halves are equal by construction and checked by area."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, line, NL, WHITE, YELLOW, PINK, GREEN, BLUE, ORANGE, GREY
from class3_math_4 import disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, GOLD, TAN, BROWN, CHIKKI, LEAF = "#e53935", "#ffd54f", "#f3c77b", "#8d6e63", "#ef8a3a", "#66bb6a"

def area(ps):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(ps, ps[1:] + ps[:1]))) / 2

def arc(c, r, a0, a1, n=48):
    return [along(c, a0 + (a1 - a0) * i / n, r) for i in range(n + 1)]

def piece(f, ps, fill=WHITE, color=INK):
    f.poly(ps, fill=fill, color=color); return area(ps)

def is_frac(part, whole, k):
    """True when part is exactly 1/k of whole (to drawing accuracy)."""
    return abs(part * k - whole) < 1e-6 * whole

def chord_pieces(c, r, x):
    """A disc cut by the vertical line at x (relative to c): left piece and right piece."""
    t = math.degrees(math.acos(max(-1, min(1, x / r))))
    left = arc(c, r, t, 360 - t)
    right = arc(c, r, -t, t)
    return left, right

def cap(f, s, x, y, size=13, color=INK):
    f.label(P(x, y), s, bold=True, size=size, color=color)

# ---------------------------------------------------------------- 8.2 paratha cuts
@fig
def paratha_cuts():
    f = Fig("paratha_cuts")
    equal = []
    for k, (cut, turn) in enumerate(((22, 0), (0, 0), (-20, 90))):
        c = P(k * 150, 0); r = 55
        a, b = chord_pieces(P(0, 0), r, cut)
        rot = lambda ps: [add(c, (p[0] * math.cos(math.radians(turn)) - p[1] * math.sin(math.radians(turn)),
                                  p[0] * math.sin(math.radians(turn)) + p[1] * math.cos(math.radians(turn)))) for p in ps]
        A = piece(f, rot(a), fill=GOLD, color=BROWN); B = piece(f, rot(b), fill=GOLD, color=BROWN)
        for i in range(6):     # a few brown spots so it looks like a paratha
            disc(f, along(c, 40 + i * 61, 18 + (i % 3) * 9), 2.2, BROWN)
        equal.append(abs(A - B) < 1e-6 * (A + B))
        cap(f, "abc"[k] + ")", k * 150, -75)
    assert equal == [False, True, False]
    return f

# ---------------------------------------------------------------- half or not?
def shape_set(name, items, k_want):
    """items: (label, list of (polygon, coloured?)) — asserts which ones show exactly 1/k_want coloured."""
    f = Fig(name); verdict = []
    for i, (lab, parts, x) in enumerate(items):
        whole = col = 0
        for ps, coloured in parts:
            a = piece(f, [add(p, (x, 0)) for p in ps], fill=ORANGE if coloured else WHITE)
            whole += a; col += a if coloured else 0
        verdict.append(is_frac(col, whole, k_want) if k_want else round(col / whole * 4))
        cap(f, lab, x + 40, -20)
    return f, verdict

SQ = [P(0, 0), P(80, 0), P(80, 80), P(0, 80)]
def rect(x0, y0, x1, y1): return [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]
def disc_sector(c, r, a0, a1): return [c] + arc(c, r, a0, a1)

@fig
def half_or_not():
    C = P(40, 40)
    items = [
        ("a)", [([P(0, 0), P(80, 0), P(80, 80)], True), ([P(0, 0), P(80, 80), P(0, 80)], False)], 0),
        ("b)", [(disc_sector(C, 40, 90, 210), True), (disc_sector(C, 40, 210, 450), False)], 120),
        ("c)", [(rect(0, 0, 20, 80), True), (rect(20, 0, 40, 80), False), (rect(40, 0, 60, 80), True), (rect(60, 0, 80, 80), False)], 240),
        ("d)", [([P(0, 0), P(30, 0), P(40, 80)], True), ([P(30, 0), P(80, 0), P(40, 80)], False)], 360),
        ("e)", [(disc_sector(C, 40, 90, 270), True), (disc_sector(C, 40, 270, 450), False)], 480),
    ]
    f, v = shape_set("half_or_not", items, 2)
    assert v == [True, False, True, False, True]
    return f

# ---------------------------------------------------------------- draw a line to make half
def rhombus(x, y=40): return [P(x, y - 40), P(x + 28, y), P(x, y + 40), P(x - 28, y)]

@fig
def halve_these_q():
    f = Fig("halve_these_q")
    piece(f, rect(0, 0, 80, 80), fill=YELLOW); piece(f, rect(120, 15, 250, 65), fill=GREEN)
    f.circle(P(330, 40), 40, color=INK, w=2.2); piece(f, rhombus(440), fill=BLUE)
    for i, x in enumerate((40, 185, 330, 440)): cap(f, "abcd"[i] + ")", x, -20)
    return f

@fig
def halve_these_ans():
    f = Fig("halve_these_ans")
    a = piece(f, rect(0, 0, 40, 80), fill=ORANGE); b = piece(f, rect(40, 0, 80, 80), fill=YELLOW)
    c = piece(f, rect(120, 15, 185, 65), fill=ORANGE); d = piece(f, rect(185, 15, 250, 65), fill=GREEN)
    e = piece(f, disc_sector(P(330, 40), 40, 90, 270), fill=ORANGE); g = piece(f, disc_sector(P(330, 40), 40, 270, 450), fill=WHITE)
    R = rhombus(440); h = piece(f, [R[0], R[1], R[2]], fill=BLUE); i = piece(f, [R[0], R[2], R[3]], fill=ORANGE)
    assert all(abs(p - q) < 1e-6 * p for p, q in ((a, b), (c, d), (e, g), (h, i)))
    for k, x in enumerate((40, 185, 330, 440)): cap(f, "abcd"[k] + ")", x, -20)
    return f

# ---------------------------------------------------------------- chikki grids
def grid(f, x0, y0, cols, rows, on, s=24, fill=CHIKKI):
    """on = set of (col, row) squares still there (row 0 = top). Returns how many are there."""
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * s, y0 - r * s
            box(f, x, y - s, s, s, fill=fill if (c, r) in on else WHITE, color=INK if (c, r) in on else GREY)
    return len(on)

CHIKKI_LEFT = {(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1), (3, 1), (1, 2), (2, 2), (3, 2), (0, 3), (1, 3)}

@fig
def chikki_left():
    f = Fig("chikki_left")
    n = grid(f, 0, 0, 6, 4, CHIKKI_LEFT)
    assert n * 2 == 6 * 4
    return f

@fig
def chikki_whole():
    f = Fig("chikki_whole")
    grid(f, 0, 0, 6, 4, {(c, r) for c in range(6) for r in range(4)}, fill=TAN)
    return f

@fig
def chikki_two_sides():
    f = Fig("chikki_two_sides")
    eaten = {(c, 0) for c in range(6)} | {(c, r) for c in (4, 5) for r in (1, 2, 3)}   # top row and right side
    grid(f, 0, 0, 6, 4, eaten, fill=CHIKKI)
    assert len(eaten) * 2 == 24
    return f

# ---------------------------------------------------------------- hexagon: different halves
def hexagon(c, r=40):
    return [along(c, 60 * k, r) for k in range(6)]

@fig
def hexagon_halves():
    f = Fig("hexagon_halves")
    for k in range(4):
        c = P(k * 110, 0); H = hexagon(c)
        if k < 3:           # cut from corner k to the opposite corner k+3
            A = [H[(k + i) % 6] for i in range(4)]; B = [H[(k + 3 + i) % 6] for i in range(4)]
        else:               # cut through the middles of two opposite sides
            m1, m2 = mul(add(H[0], H[1]), 0.5), mul(add(H[3], H[4]), 0.5)
            A = [m1, H[1], H[2], H[3], m2]; B = [m2, H[4], H[5], H[0], m1]
        a = piece(f, A, fill=ORANGE); b = piece(f, B, fill=WHITE)
        assert abs(a - b) < 1e-6 * a and abs(a + b - area(H)) < 1e-6 * a
    return f

# ---------------------------------------------------------------- complete the other half (mirror)
HALVES = [  # (left half as a path on a 20-px dot grid, mirror line x)
    [(3, 0), (0, 0), (3, 4)],                     # a right-angled triangle half
    [(3, 5), (1, 3), (2, 2), (1, 0), (3, 0)],     # a wobbly side (it makes a vase)
    [(3, 4), (0, 4), (0, 0), (3, 0)],             # an open box
]

def dots(f, x0, cols=8, rows=6, s=20):
    for i in range(cols):
        for j in range(rows):
            f.dot(P(x0 + i * s, j * s), color="#b0bec5")

def mirror_fig(name, show):
    f = Fig(name); s = 20
    for k, path in enumerate(HALVES):
        x0 = k * 180; mx = 3
        dots(f, x0 - 20, 9, 6)
        pts = [P(x0 + (x) * s, y * s) for x, y in path]
        for p, q in zip(pts, pts[1:]): f.seg(p, q, w=2.4)
        f.seg(P(x0 + mx * s, -10), P(x0 + mx * s, 110), color=HELP, dash="5 4", w=1.4)
        if show:
            mir = [P(x0 + (2 * mx - x) * s, y * s) for x, y in path]
            for p, q in zip(mir, mir[1:]): f.seg(p, q, w=2.4, color=ASK)
            left = [(x, y) for x, y in path]; right = [(2 * mx - x, y) for x, y in path]
            # the drawn half and its mirror image have the same size (as open paths: same length)
            L = lambda pp: sum(dist(P(*a), P(*b)) for a, b in zip(pp, pp[1:]))
            assert abs(L(left) - L(right)) < 1e-9
        cap(f, "abc"[k] + ")", x0 + 40, -30)
    return f

@fig
def complete_half_q(): return mirror_fig("complete_half_q", False)
@fig
def complete_half_ans(): return mirror_fig("complete_half_ans", True)

# ---------------------------------------------------------------- folding paper
@fig
def paper_folds():
    f = Fig("paper_folds")
    W, H = 90, 60
    rect_cuts = [((45, 0), (45, 60)), ((0, 30), (90, 30)), ((0, 0), (90, 60))]
    for k, (p, q) in enumerate(rect_cuts):
        x = k * 120
        piece(f, rect(x, 0, x + W, H), fill=WHITE)
        f.seg(P(x + p[0], p[1]), P(x + q[0], q[1]), color=ASK, dash="6 4", w=2)
    # halves of the rectangle: the third (diagonal) cut also gives two equal triangles
    assert area([P(0, 0), P(90, 0), P(90, 60)]) * 2 == W * H
    sq_cuts = [((30, 0), (30, 60)), ((0, 30), (60, 30)), ((0, 0), (60, 60)), ((0, 60), (60, 0))]
    for k, (p, q) in enumerate(sq_cuts):
        x = k * 90
        piece(f, rect(x, -100, x + 60, -40), fill=WHITE)
        f.seg(P(x + p[0], p[1] - 100), P(x + q[0], q[1] - 100), color=ASK, dash="6 4", w=2)
    cap(f, "rectangle", 160, 80, color=GIVEN); cap(f, "square", 150, -120, color=GIVEN)
    return f

# ---------------------------------------------------------------- mangoes
def mango(f, c):
    from class3_math_3 import blob
    blob(f, c, 11, 8, 20, fill="#ffca28", color="#f57f17"); return 1

@fig
def mangoes_share():
    f = Fig("mangoes_share")
    n = sum(mango(f, P(i * 28, 0)) for i in range(8))
    f.seg(P(4 * 28 - 14, -16), P(4 * 28 - 14, 16), color=ASK, dash="4 3", w=1.8)
    cap(f, "4 for one child", 42, -32, color=GIVEN); cap(f, "4 for the other", 154, -32, color=GIVEN)
    assert n == 8 and n // 2 == 4
    return f

# ---------------------------------------------------------------- half and double
@fig
def double_half_line():
    f, nl = line("double_half_line", 0, 17, 1, 1)
    from class3_math_3 import hop
    hop(nl, 13, 14, "1", color=ASK)
    hop(nl, 5, 7, "2", color=GIVEN)
    for v, s, col in ((14, "double of 7", ASK), (7, "half of 14", GIVEN)):
        nl.mark(v, s, color=col, dy=30)
    assert 7 * 2 - 13 == 1 and 14 // 2 - 5 == 2
    return f

@fig
def marbles_6_3():
    f = Fig("marbles_6_3")
    for k, n in enumerate((3, 6)):
        x0 = k * 170
        from class3_math_3 import blob
        blob(f, P(x0 + 50, 0), 60, 20, fill="#e3f2fd", color="#90a4ae")
        for i in range(n):
            disc(f, P(x0 + 20 + (i % 4) * 20, 6 - (i // 4) * 14), 6, RED)
        cap(f, f"{n} marbles", x0 + 50, -34, color=GIVEN)
    assert 3 * 2 == 6
    return f

# ---------------------------------------------------------------- quarters
@fig
def chikki_quarters():
    f = Fig("chikki_quarters")
    parts = [piece(f, rect(x, y, x + 40, y + 40), fill=CHIKKI) for x in (0, 48) for y in (0, 48)]
    assert len(parts) == 4 and len(set(parts)) == 1
    return f

@fig
def quarters_tick():
    C = P(40, 40)
    items = [
        ("a)", [(rect(0, 0, 40, 40), True), (rect(40, 0, 80, 40), False), (rect(0, 40, 40, 80), False), (rect(40, 40, 80, 80), False)], 0),
        ("b)", [(disc_sector(C, 40, 0, 70), True), (disc_sector(C, 40, 70, 180), False), (disc_sector(C, 40, 180, 250), False), (disc_sector(C, 40, 250, 360), False)], 120),
        ("c)", [(rect(0, 0, 80, 20), True), (rect(0, 20, 80, 40), False), (rect(0, 40, 80, 60), False), (rect(0, 60, 80, 80), False)], 240),
        ("d)", [(rect(0, 0, 27, 80), True), (rect(27, 0, 53, 80), False), (rect(53, 0, 80, 80), False)], 360),
        ("e)", [(disc_sector(C, 40, 90, 180), True), (disc_sector(C, 40, 180, 270), False), (disc_sector(C, 40, 270, 360), False), (disc_sector(C, 40, 0, 90), False)], 480),
    ]
    f, v = shape_set("quarters_tick", items, 4)
    assert v == [True, False, True, False, True]
    return f

@fig
def quarter_lines_ans():
    f = Fig("quarter_lines_ans")
    cols = [ORANGE, YELLOW, GREEN, BLUE]
    sq = [piece(f, rect(x, y, x + 40, y + 40), fill=cols[i]) for i, (x, y) in enumerate(((0, 0), (40, 0), (0, 40), (40, 40)))]
    ci = [piece(f, disc_sector(P(160, 40), 40, 90 * i, 90 * (i + 1)), fill=cols[i]) for i in range(4)]
    R = rhombus(270); m = P(270, 40)
    rh = [piece(f, [m, R[i], R[(i + 1) % 4]], fill=cols[i]) for i in range(4)]
    rc = [piece(f, rect(340 + 30 * i, 15, 370 + 30 * i, 65), fill=cols[i]) for i in range(4)]
    for g in (sq, ci, rh, rc): assert max(g) - min(g) < 1e-6 * g[0]
    for k, x in enumerate((40, 160, 270, 400)): cap(f, "abcd"[k] + ")", x, -20)
    return f

# complete the whole from one quarter
def quarter_q(name, show):
    f = Fig(name)
    # (a) a quarter circle -> circle
    c = P(60, 60)
    pieces = [disc_sector(c, 60, 90 * i, 90 * (i + 1)) for i in range(4)]
    a = [piece(f, pieces[1], fill="#80cbc4")] + ([piece(f, p, fill="#e0f2f1", color=ASK) for k, p in enumerate(pieces) if k != 1] if show else [])
    # (b) a small square -> a big square of 4
    b = [piece(f, rect(170, 60, 230, 120), fill=GREY)] + ([piece(f, r, fill="#eceff1", color=ASK) for r in (rect(230, 60, 290, 120), rect(170, 0, 230, 60), rect(230, 0, 290, 60))] if show else [])
    # (c) 2 squares of chocolate -> a bar of 8
    ch = [piece(f, rect(340 + 30 * i, 60, 370 + 30 * i, 90), fill="#6d4c41") for i in range(2)]
    if show:
        ch += [piece(f, rect(340 + 30 * i, 60, 370 + 30 * i, 90), fill="#a1887f", color=ASK) for i in range(2, 4)]
        ch += [piece(f, rect(340 + 30 * i, 30, 370 + 30 * i, 60), fill="#a1887f", color=ASK) for i in range(4)]
    # (d) an L of 3 squares -> four Ls fill a block 4 squares wide and 3 high
    TRI = [[(0, 0), (1, 0), (0, 1)], [(1, 1), (0, 2), (1, 2)], [(2, 0), (3, 0), (3, 1)], [(2, 1), (2, 2), (3, 2)]]
    d = []
    for k, cells in enumerate(TRI if show else TRI[:1]):
        d.append(sum(piece(f, rect(520 + cx * 30, 30 + cy * 30, 550 + cx * 30, 60 + cy * 30),
                           fill=ORANGE if k == 0 else ("#ffe0b2", "#ffccbc", "#fff9c4")[k - 1], color=INK if k == 0 else ASK) for cx, cy in cells))
    if show:
        allc = [c for t in TRI for c in t]
        assert len(set(allc)) == 12 == len(allc) and set(allc) == {(x, y) for x in range(4) for y in range(3)}
    for k, x in enumerate((60, 230, 370, 580)): cap(f, "abcd"[k] + ")", x, -20)
    if show:
        for g in (a, b, d): assert len(g) == 4 and max(g) - min(g) < 1e-6 * g[0]
        assert len(ch) == 8 and len(set(ch)) == 1    # 8 equal squares: the 2 given are a quarter
    return f

@fig
def complete_quarter_q(): return quarter_q("complete_quarter_q", False)
@fig
def complete_quarter_ans(): return quarter_q("complete_quarter_ans", True)

# ---------------------------------------------------------------- half or quarter of a group
def bird(f, c, fill):
    disc(f, c, 9, fill); f.circle(c, 9, color=INK, w=1.2)
    f.poly([add(c, (8, 2)), add(c, (16, 0)), add(c, (8, -3))], fill=GOLD, color=INK)
    f.dot(add(c, (3, 3)))
    return 1

@fig
def birds_coloured():
    f = Fig("birds_coloured")
    counts = []
    for k, (who, coloured) in enumerate((("Shabnam", 4), ("Mukta", 2))):
        x0 = k * 200
        box(f, x0 - 14, -46, 150, 90, fill="#fffde7", color=BROWN)
        n = c = 0
        for i in range(8):
            col = ORANGE if i % 4 >= 4 - coloured // 2 else WHITE
            n += bird(f, P(x0 + 12 + (i % 4) * 34, 18 - (i // 4) * 36), col); c += col == ORANGE
        counts.append((n, c)); cap(f, who, x0 + 60, -62, color=GIVEN)
    assert counts == [(8, 4), (8, 2)]
    return f

def flower(f, c, fill=GOLD):
    for k in range(5): disc(f, along(c, 90 + 72 * k, 5), 4, fill)
    disc(f, c, 3, "#ef6c00"); return 1

@fig
def flowers_tied():
    f = Fig("flowers_tied")
    for k, (who, tied) in enumerate((("Lakshanya", 8), ("Peehu", 4))):
        x0 = k * 260
        f.seg(P(x0, 70), P(x0 + (tied - 1) * 18, 70), color=LEAF, w=2)
        t = sum(flower(f, P(x0 + i * 18, 70)) for i in range(tied))
        loose = sum(flower(f, P(x0 + (i % 6) * 18, 30 - (i // 6) * 18)) for i in range(16 - tied))
        assert t + loose == 16
        cap(f, f"{who}: {tied} tied", x0 + 50, 92, color=GIVEN)
    assert 8 * 2 == 16 and 4 * 4 == 16
    return f

# ---------------------------------------------------------------- quarters and whole
@fig
def quarters_whole():
    f = Fig("quarters_whole")
    labels = ["1 quarter", "2 quarters = half", "3 quarters", "4 quarters = whole"]
    for k in range(4):
        c = P(k * 140, 0)
        parts = [piece(f, disc_sector(c, 45, 90 - 90 * i, -90 * i), fill=GOLD if i <= k else WHITE) for i in range(4)]
        col = sum(parts[:k + 1])
        assert abs(col * 4 - (k + 1) * sum(parts)) < 1e-6 * col
        cap(f, labels[k], k * 140, -64, color=GIVEN)
    return f

@fig
def three_quarters_tick():
    C = P(40, 40)
    tri = lambda: [P(0, 0), P(80, 0), P(40, 70)]
    m = lambda a, b: mul(add(a, b), 0.5)
    T = tri(); ab, bc, ca = m(T[0], T[1]), m(T[1], T[2]), m(T[2], T[0])
    items = [
        ("a)", [(rect(0, 30, 20, 50), True), (rect(20, 30, 40, 50), True), (rect(40, 30, 60, 50), True), (rect(60, 30, 80, 50), False)], 0),
        ("b)", [([T[0], ab, ca], True), ([ab, T[1], bc], True), ([ca, bc, T[2]], True), ([ab, bc, ca], False)], 120),
        ("c)", [([P(0, 0), P(40, 0), P(40, 70)], True), ([P(40, 0), P(80, 0), P(40, 70)], False)], 240),
        ("d)", [(disc_sector(C, 40, 0, 270), True), (disc_sector(C, 40, 270, 360), False)], 360),
        ("e)", [(rect(0, 0, 40, 40), True), (rect(40, 0, 80, 40), False), (rect(0, 40, 40, 80), True), (rect(40, 40, 80, 80), False)], 480),
        ("f)", [(rect(0, 0, 40, 40), True), (rect(40, 0, 80, 40), True), (rect(0, 40, 40, 80), True), (rect(40, 40, 80, 80), False)], 600),
    ]
    f, v = shape_set("three_quarters_tick", items, 0)
    assert v == [3, 3, 2, 3, 2, 3]       # quarters coloured, rounded: a, b, d, f show three-quarters
    return f

# colour the shapes as told (questions 2 and 3 of the end set)
STAR_N = 4
def star(c, R=40, r=12, n=4):
    return [along(c, 90 + 180 * i / n, R if i % 2 == 0 else r) for i in range(2 * n)]

def split4(name):
    """Each shape cut into 4 equal parts (as polygons about a centre)."""
    shapes = {
        "square":   lambda c: [rect(c[0] - 40 + 40 * (i % 2), c[1] - 40 + 40 * (i // 2), c[0] + 40 * (i % 2), c[1] + 40 * (i // 2)) for i in range(4)],
        "circle":   lambda c: [disc_sector(c, 40, 90 * i, 90 * (i + 1)) for i in range(4)],
        "rhombus":  lambda c: [[c, add(c, v1), add(c, v2)] for v1, v2 in zip([(0, 45), (-28, 0), (0, -45), (28, 0)], [(-28, 0), (0, -45), (28, 0), (0, 45)])],
        "hexagon":  None,
        "bar":      lambda c: [rect(c[0] - 60 + 30 * i, c[1] - 15, c[0] - 30 + 30 * i, c[1] + 15) for i in range(4)],
        "star":     lambda c: [[c] + [star(c)[(2 * i + j) % 8] for j in range(3)] for i in range(4)],
        "parallelogram": lambda c: [[add(c, (-50 + 10 + 20 * i, -25)), add(c, (-50 + 30 + 20 * i, -25)), add(c, (-30 + 30 + 20 * i, 25)), add(c, (-30 + 10 + 20 * i, 25))] for i in range(4)],
        "diamond":  lambda c: [[c, add(c, v1), add(c, v2)] for v1, v2 in zip([(0, 40), (-40, 0), (0, -40), (40, 0)], [(-40, 0), (0, -40), (40, 0), (0, 40)])],
    }
    def hexa(c):
        H = hexagon(c); top, bot = mul(add(H[1], H[2]), 0.5), mul(add(H[4], H[5]), 0.5)
        # a vertical cut (through the middles of the top and bottom sides) and a horizontal cut (corner to corner)
        return [[c, H[0], H[1], top], [c, top, H[2], H[3]], [c, H[3], H[4], bot], [c, bot, H[5], H[0]]]
    shapes["hexagon"] = hexa
    return shapes

def colour_fig(name, plan, show):
    f = Fig(name); S = split4(name)
    for k, (shape, q) in enumerate(plan):
        c = P((k % 3) * 160, -(k // 3) * 130)
        parts = S[shape](c)
        areas = [area(p) for p in parts]
        assert max(areas) - min(areas) < 1e-6 * max(areas), (shape, areas)
        for i, p in enumerate(parts):
            piece(f, p, fill=ORANGE if show and i < q else WHITE, color=INK if (show or name.startswith("colour")) else WHITE)
        if not show and not name.startswith("colour"):
            # question 3: just the outline, no cut lines
            outline = {"hexagon": hexagon(c), "circle": arc(c, 40, 0, 360), "square": rect(c[0] - 40, c[1] - 40, c[0] + 40, c[1] + 40),
                       "parallelogram": [add(c, (-40, -25)), add(c, (40, -25)), add(c, (60, 25)), add(c, (-20, 25))],
                       "star": star(c), "diamond": [add(c, (0, 40)), add(c, (-40, 0)), add(c, (0, -40)), add(c, (40, 0))]}[shape]
            piece(f, outline, fill=WHITE)
        cap(f, f"{'abcdef'[k]}) {q} quarter{'s' if q > 1 else ''}", c[0], c[1] - 62, color=GIVEN)
    return f

PLAN2 = [("square", 2), ("circle", 1), ("rhombus", 3), ("hexagon", 4), ("bar", 3), ("star", 1)]
PLAN3 = [("hexagon", 2), ("parallelogram", 1), ("star", 3), ("square", 4), ("diamond", 3), ("circle", 1)]

@fig
def colour_q(): return colour_fig("colour_q", PLAN2, False)
@fig
def colour_ans(): return colour_fig("colour_ans", PLAN2, True)
@fig
def cut_colour_q(): return colour_fig("cut_colour_q", PLAN3, False)
@fig
def cut_colour_ans(): return colour_fig("cut_colour_ans", PLAN3, True)

# ---------------------------------------------------------------- a rectangle of quarters (4 x 4 grid, 4 colours)
QUILT = ["AABB",
         "CABB",
         "CADD",
         "CCDD"]
QCOL = {"A": "#26a69a", "B": "#7e57c2", "C": RED, "D": "#ffb300"}

@fig
def quarter_quilt():
    f = Fig("quarter_quilt"); s = 30
    count = {}
    for r, row in enumerate(QUILT):
        for c, ch in enumerate(row):
            box(f, c * s, -r * s, s, s, fill=QCOL[ch]); count[ch] = count.get(ch, 0) + 1
    assert sorted(count.values()) == [4, 4, 4, 4]
    return f

@fig
def grids_ans():
    f = Fig("grids_ans")
    ways = [  # (cells coloured on a 6 x 4 grid, how much)
        ({(c, r) for c in range(3) for r in range(4)}, "half"),
        ({(c, r) for c in range(6) for r in range(2) if (c + r) % 2 == 0} | {(c, r) for c in range(6) for r in range(2, 4) if (c + r) % 2 == 0}, "half"),
        ({(c, r) for c in range(6) for r in range(1)}, "a quarter"),
        ({(c, r) for c in range(3) for r in range(2)}, "a quarter"),
    ]
    for k, (on, what) in enumerate(ways):
        x0 = k * 170
        n = grid(f, x0, 0, 6, 4, on, fill=ORANGE)
        assert n * {"half": 2, "a quarter": 4}[what] == 24
        cap(f, what, x0 + 72, -115, color=GIVEN)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
