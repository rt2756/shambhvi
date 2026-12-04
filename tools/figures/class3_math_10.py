"""Figures for class 3 maths Ch 10, Fun at Class Party! (measuring length; the metre, half and quarter
metre). Every picture checks its own numbers: hand spans and pencils are laid end to end and must fill
exactly the length they measure; strings that are compared are drawn with known lengths and the
answer's order is computed from them; the string lights are curves whose lengths are measured along
the wire (bulbs sit at equal steps along it), so "the longer one" is asserted, not guessed; the
children's heights are measured from the floor; folds and cuts of the metre strip are asserted to
give equal pieces."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WOOD, ROPE = "#d7a97a", "#8d6e63"

def strip(f, x, y, length, fill=YELLOW, h=14, color=INK):
    box(f, x, y, length, h, fill=fill, color=color)

def end_marks(f, x0, x1, y, h=10, color=HELP):
    for x in (x0, x1): f.seg(P(x, y - h), P(x, y + h), color=color, w=1.2, dash="4 3")

# ---------------------------------------------------------------- hand spans on a table
TABLE = 240
SPANS = {"Leena": 40, "Adi": 48}

@fig
def spans_table():
    f = Fig("spans_table")
    for k, (who, s) in enumerate(SPANS.items()):
        y = -k * 90
        box(f, 0, y, TABLE, 16, fill=WOOD)
        n = TABLE // s
        assert n * s == TABLE, (who, s)
        for i in range(n):
            f.carc(P(i * s + s / 2, y + 16), s / 2, 0, 180, color=(ASK, GIVEN)[k], w=2)
            f.seg(P(i * s, y + 16), P(i * s, y + 22), color=(ASK, GIVEN)[k], w=1.4)
        f.label(P(-10, y + 8), who, anchor="end", bold=True, color=(ASK, GIVEN)[k], size=14)
        f.label(P(TABLE + 12, y + 8), f"{n} spans", anchor="start", bold=True, color=(ASK, GIVEN)[k], size=14)
    f.label(P(TABLE / 2, -126), "the same table, measured by two children", color=HELP, size=12)
    return f

# ---------------------------------------------------------------- strings that don't start together
STRINGS = [("A", 60, 220, PINK), ("B", 0, 240, GREEN), ("C", 140, 180, BLUE)]     # name, start x, length

def strings_fig(name, lined_up):
    f = Fig(name)
    for k, (nm, x0, L, col) in enumerate(STRINGS):
        y = -k * 40
        x = 0 if lined_up else x0
        strip(f, x, y, L, fill=col)
        f.label(P(-12, y + 7), nm, anchor="end", bold=True, size=14)
    if lined_up:
        f.seg(P(0, 30), P(0, -100), color=ASK, w=2, dash="5 3")
        f.label(P(0, 40), "start line", color=ASK, bold=True, size=12)
        order = sorted(STRINGS, key=lambda s: s[2])
        assert [s[0] for s in order] == ["C", "A", "B"]
        # the trap: C reaches furthest right in the question picture but is the shortest
        assert max(STRINGS, key=lambda s: s[1] + s[2])[0] == "C"
    return f

@fig
def strings_q(): return strings_fig("strings_q", False)
@fig
def strings_ans(): return strings_fig("strings_ans", True)

# ---------------------------------------------------------------- strings as long as the window
WINDOW = 150
WSTRINGS = [("a", 150), ("b", 120), ("c", 150), ("d", 180), ("e", 100)]

def window_fig(name, show):
    f = Fig(name)
    box(f, 0, 0, 90, WINDOW, fill="#e3f2fd")
    f.seg(P(45, 0), P(45, WINDOW), w=1.4); f.seg(P(0, WINDOW / 2), P(90, WINDOW / 2), w=1.4)
    f.label(P(45, -16), "window", bold=True, size=13)
    for k, (nm, L) in enumerate(WSTRINGS):
        x = 140 + k * 50
        y0 = 0 if show else (k * 17) % 40       # in the question they hang at different heights
        box(f, x, y0, 12, L, fill=ORANGE)
        f.label(P(x + 6, -16), nm, bold=True, size=13)
        if show and L == WINDOW:
            f.label(P(x + 6, L + 16), "✓", bold=True, color=ANS, size=18)
    if show:
        f.seg(P(-10, 0), P(400, 0), color=ASK, w=1.4, dash="5 3")
        f.seg(P(-10, WINDOW), P(400, WINDOW), color=ASK, w=1.4, dash="5 3")
        assert {nm for nm, L in WSTRINGS if L == WINDOW} == {"a", "c"}
    return f

@fig
def window_q(): return window_fig("window_q", False)
@fig
def window_ans(): return window_fig("window_ans", True)

# ---------------------------------------------------------------- the board and its border
SC = 24                      # one scallop
PER = 5                      # scallops on one decoration string
BW, BH = 480, 240            # board

def scallops(f, x0, y0, n, horiz=True, fill="#ef5350"):
    for i in range(n):
        if horiz:
            c = P(x0 + i * SC + SC / 2, y0)
            pts = [add(c, (SC / 2 * math.cos(math.radians(a)), SC / 2 * math.sin(math.radians(a)))) for a in range(180, 361, 15)]
        else:
            c = P(x0, y0 - i * SC - SC / 2)
            pts = [add(c, (SC / 2 * math.cos(math.radians(a)), SC / 2 * math.sin(math.radians(a)))) for a in range(-90, 91, 15)]
        f.poly(pts, fill=fill, color="#f9a825")

def board_fig(name, show):
    f = Fig(name)
    box(f, 0, 0, BW, BH, fill="#80cbc4")
    top, side = BW // (SC * PER), BH // (SC * PER)
    assert top * SC * PER == BW and side * SC * PER == BH
    total = 2 * top + 2 * side
    done = [("top", 0), ("top", 1), ("left", 0)]
    # top strings hang from the top edge, left strings hang inside the left edge
    for i in range(top):
        if ("top", i) in done or show: scallops(f, i * SC * PER, BH, PER, fill="#ef5350" if ("top", i) in done else "#a5d6a7")
    for i in range(side):
        if ("left", i) in done or show: scallops(f, 0, BH - i * SC * PER, PER, horiz=False, fill="#ef5350" if ("left", i) in done else "#a5d6a7")
    if show:
        for i in range(side):        # right side: hang inside the right edge
            for j in range(PER):
                c = P(BW, BH - i * SC * PER - j * SC - SC / 2)
                pts = [add(c, (SC / 2 * math.cos(math.radians(a)), SC / 2 * math.sin(math.radians(a)))) for a in range(90, 271, 15)]
                f.poly(pts, fill="#a5d6a7", color="#f9a825")
        for i in range(top):         # bottom: stand inside the bottom edge
            for j in range(PER):
                c = P(i * SC * PER + j * SC + SC / 2, 0)
                pts = [add(c, (SC / 2 * math.cos(math.radians(a)), SC / 2 * math.sin(math.radians(a)))) for a in range(0, 181, 15)]
                f.poly(pts, fill="#a5d6a7", color="#f9a825")
        assert total == 12 and total - len(done) == 9 and total * PER == 60
        f.label(P(BW / 2, -24), "red = already up (3 strings)   green = still needed (9 strings)", bold=True, size=12, color=ANS)
    f.label(P(BW / 2, BH + 30), f"each decoration string has {PER} scallops", color=HELP, size=12)
    return f

@fig
def board_q(): return board_fig("board_q", False)
@fig
def board_ans(): return board_fig("board_ans", True)

# ---------------------------------------------------------------- longer and shorter
@fig
def longer_shorter():
    f = Fig("longer_shorter")
    rows = [("given string", 200, GIVEN), ("a longer one", 260, ANS), ("a shorter one", 130, ASK)]
    for k, (txt, L, col) in enumerate(rows):
        y = -k * 36
        f.seg(P(0, y), P(L, y), color=col, w=4)
        f.label(P(-12, y), txt, anchor="end", bold=True, color=col, size=13)
    f.seg(P(0, 18), P(0, -90), color=HELP, w=1.4, dash="5 3")
    assert 130 < 200 < 260
    return f

# ---------------------------------------------------------------- moustache: draw the other half
HALF = [(0, 14), (18, 18), (40, 20), (60, 28), (72, 40), (70, 24), (54, 10), (32, 4), (12, 4), (0, 6)]

def moustache(name, show):
    f = Fig(name)
    f.circle(P(0, 40), 90, color=INK, w=2.2)
    for x in (-32, 32): f.dot(P(x, 75))
    f.seg(P(0, 62), P(-8, 24), w=1.8); f.seg(P(-8, 24), P(8, 24), w=1.8)
    f.carc(P(0, -8), 22, 220, 320, color=INK, w=1.8)
    right = [P(x, y) for x, y in HALF]
    f.poly(right, fill="#5d4037", color=INK)
    f.seg(P(0, 30), P(0, -60), color=HELP, w=1.2, dash="4 3")
    if show:
        left = [P(-x, y) for x, y in HALF]
        f.poly(left, fill="#a1887f", color=ANS)
        # the drawn half is the exact mirror image of the given half
        assert all(abs(a[0] + b[0]) < 1e-9 and a[1] == b[1] for a, b in zip(left, right))
    return f

@fig
def moustache_q(): return moustache("moustache_q", False)
@fig
def moustache_ans(): return moustache("moustache_ans", True)

# ---------------------------------------------------------------- string lights
def path_len(ps): return sum(dist(a, b) for a, b in zip(ps, ps[1:]))

def wire_a():
    return [P(x, 18 * math.sin(x / 45)) for x in range(0, 361, 2)]

def wire_b():
    """A gentle wave with one full loop in the middle: it ends nearer the start than A does."""
    ps = [P(x, 10 * math.sin(x / 40)) for x in range(0, 111, 2)]
    c = add(ps[-1], (0, 34))
    ps += [along(c, -90 + a, 34) for a in range(4, 361, 4)]
    x1, y1 = ps[-1]
    ps += [P(x, y1 + 10 * math.sin((x - x1) / 40)) for x in range(int(x1) + 2, 271, 2)]
    return ps

def bulbs_on(ps, step):
    """Points every `step` along the wire, starting at the plug end."""
    out, acc, need = [ps[0]], 0.0, step
    for a, b in zip(ps, ps[1:]):
        d = dist(a, b)
        while acc + d >= need:
            t = (need - acc) / d
            out.append(P(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            need += step
        acc += d
    return out

STEP = 30

def lights_fig(name, show):
    f = Fig(name)
    wires = [("A", wire_a(), 0), ("B", wire_b(), -150)]
    info = {}
    for nm, ps, dy in wires:
        ps = [add(p, (0, dy)) for p in ps]
        for a, b in zip(ps, ps[1:]): f.seg(a, b, color=ROPE, w=1.8)
        bl = bulbs_on(ps, STEP)
        for b in bl: f.poly([add(b, (6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a)))) for a in range(0, 360, 30)], fill="#ffee58", color="#f9a825")
        f.label(P(-16, ps[0][1]), nm, anchor="end", bold=True, size=15)
        info[nm] = (path_len(ps), max(p[0] for p in ps) - min(p[0] for p in ps), len(bl))
    (la, wa, na), (lb, wb, nb) = info["A"], info["B"]
    assert wb < wa and lb > la and nb > na          # B looks shorter end to end but is longer
    if show:
        y = -260
        for k, (nm, (L, w, n)) in enumerate(info.items()):
            yy = y - k * 34
            f.seg(P(0, yy), P(L, yy), color=ROPE, w=2)
            for i in range(n):
                f.poly([add(P(i * STEP, yy), (6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a)))) for a in range(0, 360, 30)], fill="#ffee58", color="#f9a825")
            f.label(P(-16, yy), nm, anchor="end", bold=True, size=15)
            f.label(P(L + 14, yy), f"{n} bulbs", anchor="start", bold=True, size=13, color=ANS if nm == "B" else INK)
        f.label(P(0, y + 28), "pulled straight from the same start:", anchor="start", color=HELP, size=12)
    return f, info

@fig
def lights_q(): return lights_fig("lights_q", False)[0]
@fig
def lights_ans(): return lights_fig("lights_ans", True)[0]

def lights_counts():
    _, info = lights_fig("tmp", False)
    return {k: v[2] for k, v in info.items()}

# ---------------------------------------------------------------- the table and the door
DOOR, TL, TB = 100, 150, 80          # door width, table length, table breadth (in the same thread units)

@fig
def threads_compare():
    f = Fig("threads_compare")
    rows = [("door width", DOOR, GIVEN), ("table length", TL, ASK), ("table breadth", TB, ANS)]
    for k, (txt, L, col) in enumerate(rows):
        y = -k * 34
        f.seg(P(0, y), P(L * 2, y), color=col, w=4)
        f.dot(P(0, y), color=col); f.dot(P(L * 2, y), color=col)
        f.label(P(-12, y), txt, anchor="end", bold=True, color=col, size=13)
    f.seg(P(0, 18), P(0, -86), color=HELP, w=1.4, dash="5 3")
    f.seg(P(DOOR * 2, 18), P(DOOR * 2, -86), color=GIVEN, w=1.2, dash="4 3")
    assert TB < DOOR < TL
    return f

@fig
def table_door():
    """Seen from above: the wall with a door gap; the table goes through breadth first."""
    f = Fig("table_door"); s = 1.6
    gap0, gap1 = 120, 120 + DOOR * s
    f.seg(P(0, 0), P(gap0, 0), w=6); f.seg(P(gap1, 0), P(gap1 + 140, 0), w=6)
    f.label(P((gap0 + gap1) / 2, 40), "door", bold=True, color=GIVEN, size=13)
    # right way: breadth across the door, length pointing through it
    tx = (gap0 + gap1) / 2 - TB * s / 2
    box(f, tx, -TL * s - 20, TB * s, TL * s, fill=WOOD)
    f.seg(P(tx + TB * s / 2, -TL * s - 30), P(tx + TB * s / 2, 26), color=ANS, w=1.6, dash="6 4")
    f.label(P(tx + TB * s + 10, -TL * s / 2 - 20), "push it in this way", anchor="start", bold=True, color=ANS, size=13)
    assert gap0 < tx and tx + TB * s < gap1           # it fits the gap
    return f

# ---------------------------------------------------------------- pencil, strip, double strip
PENCIL = 60

def pencil(f, x, y):
    f.poly([P(x, y), P(x + PENCIL - 12, y), P(x + PENCIL, y + 5), P(x + PENCIL - 12, y + 10), P(x, y + 10)], fill="#ffca28")

@fig
def units_chain():
    f = Fig("units_chain")
    rows = [("pencil", 1), ("paper strip (2 pencils)", 2), ("two strips stuck together (4 pencils)", 4)]
    for k, (txt, n) in enumerate(rows):
        y = -k * 46
        if n == 1: pencil(f, 0, y)
        else:
            strip(f, 0, y - 2, n * PENCIL, fill=(PINK, GREEN)[n // 4])
            for i in range(n): pencil(f, i * PENCIL, y - 16)
            for i in range(1, n): f.seg(P(i * PENCIL, y - 2), P(i * PENCIL, y + 12), color=HELP, w=1, dash="3 2")
        f.label(P(n * PENCIL + 12, y + 5), txt, anchor="start", bold=True, size=13)
    assert 2 * PENCIL * 2 == 4 * PENCIL
    return f

# ---------------------------------------------------------------- the metre rope
M = 400            # one metre on the page

@fig
def metre_rope():
    f = Fig("metre_rope")
    box(f, 0, 30, M, 18, fill="#fff59d")
    for i in range(0, 11): f.seg(P(i * M / 10, 30), P(i * M / 10, 38 if i % 5 else 44), w=1)
    f.label(P(M / 2, 62), "metre rod", bold=True, size=13)
    f.seg(P(-30, 0), P(M + 50, 0), color=ROPE, w=3)
    for x in (0, M):
        f.circle(P(x, 0), 6, color=ROPE, w=3)
        f.seg(P(x, 30), P(x, 6), color=ASK, w=1.4, dash="4 3")
    f.label(P(0, -22), "knot", bold=True, color=ASK, size=13); f.label(P(M, -22), "knot", bold=True, color=ASK, size=13)
    f.label(P(M / 2, -22), "1 metre between the knots", bold=True, color=ANS, size=13)
    return f

# ---------------------------------------------------------------- who is the tallest?
KIDS = [("Riya", 0, 128, "#ef5350", 0), ("Meena", 110, 112, "#42a5f5", 24), ("Arjun", 220, 120, "#ffa726", 0)]

def child(f, x, h, col, lift):
    b = lift                       # feet
    head = 16
    f.seg(P(x + 12, b), P(x + 12, b + h * 0.4), w=3); f.seg(P(x + 28, b), P(x + 28, b + h * 0.4), w=3)
    box(f, x + 4, b + h * 0.4, 32, h * 0.6 - 2 * head, fill=col)
    f.circle(P(x + 20, b + h - head), head, color=INK, w=2)

def tall_fig(name, show):
    f = Fig(name)
    f.seg(P(-30, 0), P(310, 0), w=2.4)
    for nm, x, h, col, lift in KIDS:
        if lift: box(f, x - 6, 0, 52, lift, fill=WOOD)
        child(f, x, h, col, lift)
        f.label(P(x + 20, -18), nm, bold=True, size=13)
        if show:
            f.seg(P(x + 50, lift), P(x + 50, lift + h), color=ANS, w=2)
            f.seg(P(x + 44, lift), P(x + 56, lift), color=ANS, w=2); f.seg(P(x + 44, lift + h), P(x + 56, lift + h), color=ANS, w=2)
    looks = max(KIDS, key=lambda k: k[2] + k[4])[0]
    real = max(KIDS, key=lambda k: k[2])[0]
    assert looks == "Meena" and real == "Riya"
    if show:
        f.label(P(140, -44), "measure each child from their own feet", bold=True, color=ANS, size=12)
    return f

@fig
def tallest_q(): return tall_fig("tallest_q", False)
@fig
def tallest_ans(): return tall_fig("tallest_ans", True)

# ---------------------------------------------------------------- metre, half, quarter
@fig
def metre_fold():
    f = Fig("metre_fold")
    rows = [("1 metre", M, YELLOW), ("fold in half: half metre", M / 2, GREEN), ("fold again: quarter metre", M / 4, PINK)]
    for k, (txt, L, col) in enumerate(rows):
        y = -k * 40
        strip(f, 0, y, L, fill=col, h=18)
        f.label(P(L + 12, y + 9), txt, anchor="start", bold=True, size=13)
    for i in (1, 2, 3): f.seg(P(i * M / 4, 0), P(i * M / 4, 18), color=HELP, w=1, dash="3 2")
    assert M / 2 * 2 == M and M / 4 * 4 == M
    return f

@fig
def rope_cuts():
    f = Fig("rope_cuts")
    pieces = 4
    f.seg(P(0, 0), P(M, 0), color=ROPE, w=5)
    cuts = [M * i / pieces for i in range(1, pieces)]
    for k, x in enumerate(cuts):
        f.seg(P(x - 10, 14), P(x + 10, -14), color=ASK, w=2.4); f.seg(P(x - 10, -14), P(x + 10, 14), color=ASK, w=2.4)
        f.label(P(x, 28), f"cut {k + 1}", bold=True, color=ASK, size=12)
    for i in range(pieces):
        f.label(P(M * (i + 0.5) / pieces, -24), "quarter", color=ANS, bold=True, size=12)
    assert len(cuts) == pieces - 1
    return f

# ---------------------------------------------------------------- the jump line
JUMPS = [("Asha", 0.4), ("Bunty", 0.65), ("Chintu", 0.2), ("Deepa", 1.1)]

def jump_fig(name):
    f = Fig(name); W = 360
    for v, txt in ((0, "start"), (0.25, "quarter metre"), (0.5, "half metre"), (1, "1 metre")):
        f.seg(P(v * W, 10), P(v * W, -len(JUMPS) * 30 - 6), color=GIVEN if v else INK, w=2 if v in (0, 1) else 1.4, dash=None if v in (0, 1) else "5 3")
        f.label(P(v * W, 22 + (14 if v == 0.25 else 0)), txt, bold=True, color=GIVEN if v else INK, size=12)
    for k, (nm, d) in enumerate(JUMPS):
        y = -18 - k * 30
        f.seg(P(0, y), P(d * W, y), color=HELP, w=1.2, dash="2 3")
        f.dot(P(d * W, y), color=ASK)
        f.label(P(-10, y), nm, anchor="end", bold=True, size=13)
    return f

@fig
def jumps(): return jump_fig("jumps")

def jump_answers():
    return {nm: ("< ¼" if d < 0.25 else "¼–½" if d < 0.5 else "½–1" if d < 1 else "> 1") for nm, d in JUMPS}
assert jump_answers() == {"Asha": "¼–½", "Bunty": "½–1", "Chintu": "< ¼", "Deepa": "> 1"}

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written", lights_counts())
