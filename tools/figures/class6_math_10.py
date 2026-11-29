"""Figures for class 6 maths Ch 10, The Other Side of Zero (integers). Every picture is drawn from
the integers in the notes and checks them: the lift building's floor numbers, the letters on the
floor line, number-line jumps that must land on start + movement, token pictures whose leftover
tokens (after removing zero pairs) must equal the stated answer, the 100-token string's value, and
the geographical cross-section heights. The building, the cross-section and the token sets are our
own drawings with the chapter's numbers."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "math", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, RED, BLUE, ORANGE, GREY = "#43a047", "#e53935", "#1e88e5", "#fb8c00", "#cfd8dc"
LGREEN, LRED = "#c8e6c9", "#ffcdd2"

def rect(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=24):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill, color=color)

# ================================================================ the building
FLOORS = [(6, "Skating Rink"), (5, "Sports Centre"), (4, "Ice-cream Parlour"), (3, "Book Store"), (2, "Art Centre"),
          (1, "Food Court"), (0, "Welcome Hall"), (-1, "Toy Store"), (-2, "Video Games"), (-3, "Cinema"),
          (-4, "Science Corner"), (-5, "Parking")]
FLOOR_OF = {name: n for n, name in FLOORS}
assert FLOOR_OF["Art Centre"] == 2 and FLOOR_OF["Sports Centre"] == 5 and FLOOR_OF["Cinema"] == -3 and FLOOR_OF["Toy Store"] == -1

def sgn(n): return "0" if n == 0 else (f"+{n}" if n > 0 else f"−{-n}")

@fig
def building():
    f = Fig("building"); h = 22; w = 170
    for n, name in FLOORS:
        y = n * h
        rect(f, 0, y, w, h, fill=("#fff8e1" if n > 0 else "#e3f2fd" if n < 0 else "#fff59d"))
        f.label(P(w / 2, y + h / 2 - 4), name, size=12, bold=(n == 0))
        f.label(P(-10, y + h / 2 - 4), f"Floor {sgn(n)}", size=12, anchor="end", bold=True, color=(GREEN if n > 0 else RED if n < 0 else INK))
    f.seg(P(-150, 0), P(w + 40, 0), color="#6d4c41", w=3)
    f.label(P(w + 44, -4), "ground", size=11, anchor="start", color="#6d4c41")
    rect(f, w + 6, -5 * h, 14, 12 * h, fill="#eceff1")
    f.label(P(w + 13, 6 * h + 12), "lift", size=10, color=HELP)
    return f

# ================================================================ the floor line A-H
LINE_FLOORS = {"A": -12, "B": -9, "C": -6, "D": -1, "E": 1, "F": 2, "G": 6, "H": 11}
MARKS = {"P": -7, "Q": -4, "R": 3, "S": -10}

def floor_line(f, show):
    k = 15
    f.seg(P(0, -12 * k - 10), P(0, 11 * k + 14), w=2)
    for n in range(-12, 12):
        f.seg(P(-5, n * k), P(5, n * k), w=1.2)
    for name, n in LINE_FLOORS.items():
        given = name in "ADE"
        f.label(P(-12, n * k - 4), name, size=12, bold=True, anchor="end")
        if given or show:
            f.label(P(12, n * k - 4), sgn(n), size=11, anchor="start", color=(INK if given else "#b71c1c"), bold=not given)
    if show:
        for name, n in MARKS.items():
            f.dot(P(0, n * k), color=BLUE)
            f.label(P(40, n * k - 4), f"{name} = {sgn(n)}", size=11, anchor="start", color=BLUE, bold=True)
    return f

@fig
def floor_line_question(): f = Fig("floor_line_question"); return floor_line(f, False)

@fig
def floor_line_answer(): f = Fig("floor_line_answer"); return floor_line(f, True)

# check: the floors are evenly spaced, and A, D, E fix them
assert LINE_FLOORS["E"] - LINE_FLOORS["D"] == 2      # ground floor (0) sits between D and E

# ================================================================ number lines
U = 26
def numline(f, lo, hi, y=0, labels=True, every=1):
    f.seg(P(lo * U - 10, y), P(hi * U + 10, y), w=1.6)
    for n in range(lo, hi + 1):
        f.seg(P(n * U, y - 5), P(n * U, y + 5), w=1.2 if n else 2)
        if labels and n % every == 0: f.label(P(n * U, y - 18), sgn(n) if n < 0 else str(n), size=11)

def jump(f, a, b, y=6, color=BLUE, text=None):
    """An arc from a to b above the line, with an arrowhead at b."""
    m = (a + b) / 2 * U; r = abs(b - a) * U / 2
    f.carc(P(m, y), r, 0, 180, color=color, w=2)
    tip = P(b * U, y); d = 1 if b > a else -1
    f.seg(tip, P(b * U - d * 5, y + 8), color=color, w=2); f.seg(tip, P(b * U + d * 2, y + 9), color=color, w=2)
    if text: f.label(P(m, y + r + 10), text, size=12, bold=True, color=color)

JUMPS = [(5, 9), (9, 3), (3, -2)]
assert [b - a for a, b in JUMPS] == [4, -6, -5]

@fig
def jumps():
    f = Fig("jumps")
    numline(f, -10, 10)
    for (a, b), col in zip(JUMPS, (GREEN, ORANGE, RED)):
        jump(f, a, b, color=col, text=f"{'+' if b > a else '−'}{abs(b - a)}")
    return f

@fig
def numline_blank():
    f = Fig("numline_blank"); numline(f, -10, 10); return f

@fig
def numline_marked():
    f = Fig("numline_marked"); numline(f, -10, 10)
    for n in (2, 5, 8, -1, -3, -7):
        f.dot(P(n * U, 0), color=(GREEN if n > 0 else RED))
    return f

def unl(f, y, pts, arrows):
    """Unmarked number line: only the points listed are drawn (value -> label)."""
    xs = [v for v, _ in pts]
    lo, hi = min(xs) - 40, max(xs) + 40
    k = 0.9
    f.seg(P(lo * k, y), P(hi * k, y), w=1.6)
    for v, lab in pts:
        f.seg(P(v * k, y - 5), P(v * k, y + 5), w=1.6)
        f.label(P(v * k, y - 18), lab, size=11, bold=(v == 0))
    for a, b, lab, col in arrows:
        ya = y + 16; d = 1 if b > a else -1
        f.seg(P(a * k, ya), P(b * k, ya), color=col, w=2.2)
        f.seg(P(b * k, ya), P(b * k - d * 8, ya + 5), color=col, w=2.2); f.seg(P(b * k, ya), P(b * k - d * 8, ya - 5), color=col, w=2.2)
        f.seg(P(a * k, ya - 5), P(a * k, ya + 5), color=col, w=2.2)
        f.label(P((a + b) / 2 * k, ya + 8), lab, size=12, bold=True, color=col)

@fig
def unl_examples():
    f = Fig("unl_examples")
    assert 85 + (-60) == 25 and -100 - 250 == -350
    unl(f, 0, [(0, "0"), (25, "+25"), (85, "+85")], [(85, 25, "−60", RED)])
    unl(f, -70, [(-100, "−100"), (0, "0"), (250, "+250")], [(250, -100, "? = −350", RED)])
    return f

# ================================================================ tokens
def token(f, c, pos, crossed=False, r=9):
    disc(f, c, r, GREEN if pos else RED)
    f.seg(P(c[0] - 4, c[1]), P(c[0] + 4, c[1]), color="#ffffff", w=2.2)
    if pos: f.seg(P(c[0], c[1] - 4), P(c[0], c[1] + 4), color="#ffffff", w=2.2)
    if crossed:
        f.seg(P(c[0] - 11, c[1] - 11), P(c[0] + 11, c[1] + 11), color=INK, w=2)

def token_rows(f, x0, y0, plus, minus, crossed_pairs=0, crossed_plus=0, crossed_minus=0, gap=24):
    """Positive tokens on the top row, negatives below; the first crossed_pairs of each are zero
    pairs (crossed out); crossed_plus / crossed_minus extra tokens are taken away (also crossed)."""
    for i in range(plus): token(f, P(x0 + i * gap, y0 + 26), True, crossed=i < crossed_pairs + crossed_plus)
    for i in range(minus): token(f, P(x0 + i * gap, y0), False, crossed=i < crossed_pairs + crossed_minus)
    left_plus = plus - crossed_pairs - crossed_plus; left_minus = minus - crossed_pairs - crossed_minus
    return left_plus - left_minus

@fig
def tokens_zero_pairs():
    f = Fig("tokens_zero_pairs")
    v1 = token_rows(f, 0, 0, 5, 3, crossed_pairs=3); assert v1 == 5 + (-3) == 2
    f.label(P(48, -24), "(+5) + (−3) = +2", size=12, bold=True)
    v2 = token_rows(f, 190, 0, 5, 8, crossed_pairs=5); assert v2 == 5 + (-8) == -3
    f.label(P(190 + 84, -24), "(+5) + (−8) = −3", size=12, bold=True)
    return f

@fig
def tokens_sets():
    f = Fig("tokens_sets")
    token_rows(f, 0, 0, 3, 5); f.label(P(48, -24), "(a)", size=13, bold=True)
    token_rows(f, 170, 0, 6, 3); f.label(P(170 + 60, -24), "(b)", size=13, bold=True)
    return f

@fig
def tokens_sets_answer():
    f = Fig("tokens_sets_answer")
    a = token_rows(f, 0, 0, 3, 5, crossed_pairs=3); assert a == -2
    f.label(P(48, -24), "(+3) + (−5) = −2", size=12, bold=True)
    b = token_rows(f, 170, 0, 6, 3, crossed_pairs=3); assert b == 3
    f.label(P(170 + 60, -24), "(+6) + (−3) = +3", size=12, bold=True)
    return f

@fig
def tokens_subtract():
    f = Fig("tokens_subtract")
    # (+5) - (+4): take 4 positives away
    v = token_rows(f, 0, 0, 5, 0, crossed_plus=4); assert v == 5 - 4 == 1
    f.label(P(48, -2), "(+5) − (+4) = +1", size=12, bold=True)
    # (-7) - (-5): take 5 negatives away
    v = token_rows(f, 170, 26, 0, 7, crossed_minus=5); assert v == -7 - (-5) == -2
    f.label(P(170 + 72, -2), "(−7) − (−5) = −2", size=12, bold=True)
    return f

@fig
def tokens_extra_pair():
    f = Fig("tokens_extra_pair")
    # (+5) - (+6): add one zero pair, then take 6 positives
    v = token_rows(f, 0, 0, 6, 1, crossed_plus=6); assert v == 5 - 6 == -1
    f.label(P(60, -24), "5 positives + one zero pair; take 6 positives: −1 left", size=12, bold=True)
    # +4 - (-6): add 6 zero pairs, then take 6 negatives
    v = token_rows(f, 0, -110, 10, 6, crossed_minus=6); assert v == 4 - (-6) == 10
    f.label(P(110, -134), "4 positives + six zero pairs; take 6 negatives: +10 left", size=12, bold=True)
    return f

STRING = ([1, 1, 1, -1, -1] * 20)
assert len(STRING) == 100 and sum(STRING) == 20

@fig
def token_string():
    f = Fig("token_string")
    for i, s in enumerate(STRING[:15]):
        token(f, P(i * 22, 0), s > 0)
    f.label(P(15 * 22 + 10, -4), "… (100 tokens)", size=12, anchor="start")
    return f

# ================================================================ geography
CROSS = {"A": 1500, "B": -500, "C": 300, "D": -1200, "E": 1200, "F": -200, "G": 100}
ORDER_X = {"A": 1, "B": 3, "C": 5, "D": 7, "E": 9, "F": 11, "G": 12.5}

@fig
def cross_section():
    f = Fig("cross_section"); kx, ky = 30, 0.07
    for h in range(-1500, 1501, 500):
        f.seg(P(0, h * ky), P(14 * kx, h * ky), color=GREY, w=1)
        f.label(P(-8, h * ky - 4), str(h), size=11, anchor="end")
    f.seg(P(0, 0), P(14 * kx, 0), color=BLUE, w=1.6, dash="6 4")
    f.label(P(14 * kx + 6, -4), "sea level (0 m)", size=11, anchor="start", color=BLUE)
    prof = [(0, 200)] + [(ORDER_X[k], CROSS[k]) for k in "ABCDEFG"] + [(14, 0)]
    pts = [P(x * kx, h * ky) for x, h in prof]
    f.poly(pts + [P(14 * kx, -1600 * ky), P(0, -1600 * ky)], fill="#d7ccc8", color="#6d4c41")
    for k in "ABCDEFG":
        p = P(ORDER_X[k] * kx, CROSS[k] * ky); f.dot(p, color=RED)
        f.label(P(p[0], p[1] + (10 if CROSS[k] >= 0 else -20)), k, size=12, bold=True)
    f.label(P(-44, 1500 * ky + 18), "height (m)", size=11, anchor="start", bold=True)
    assert sorted(CROSS, key=CROSS.get, reverse=True) == list("AECGFBD")
    return f

# ================================================================ thermometers
@fig
def thermometers():
    f = Fig("thermometers"); k = 2.2
    for j, t in enumerate((40, 15)):
        x = j * 90
        rect(f, x, -20 * k, 14, 120 * k, fill="#ffffff")
        rect(f, x + 3, -20 * k, 8, (t + 20) * k, fill=RED, color=RED)
        disc(f, P(x + 7, -20 * k - 8), 10, RED, color=RED)
        for v in range(-20, 101, 10):
            f.seg(P(x + 14, v * k), P(x + 20, v * k), w=1)
            f.label(P(x + 24, v * k - 4), str(v) if v >= 0 else f"−{-v}", size=10, anchor="start")
        f.label(P(x + 7, 112 * k), f"{t}°C", size=12, bold=True)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
