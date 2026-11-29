"""Figures for class 9 maths Ch 3, The World of Numbers. Number-line points are placed at their exact
values (Fractions), the square-root constructions are built from right triangles with legs 1 and
asserted to have hypotenuse sqrt(n), and compass arcs land on the number line at exactly sqrt(n)."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE, PURPLE, GREY = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#8e24aa", "#cfd8dc"

def numline(f, lo, hi, k, sub=1, y=0, labels=True):
    f.seg(P(lo * k - 12, y), P(hi * k + 12, y), w=1.6)
    for i in range(lo * sub, hi * sub + 1):
        x = i / sub * k
        big = i % sub == 0
        f.seg(P(x, y - (6 if big else 3)), P(x, y + (6 if big else 3)), w=1.6 if big else 1)
        if big and labels: f.label(P(x, y - 18), str(i // sub).replace("-", "−"), size=11)

def mark(f, v, k, text, color=RED, above=True, y=0):
    x = float(v) * k
    f.dot(P(x, y), color=color)
    f.label(P(x, y + (12 if above else -34)), text, size=12, bold=True, color=color)

@fig
def ishango():
    f = Fig("ishango"); x = 0
    for n in (11, 13, 17, 19):
        for i in range(n):
            f.seg(P(x + i * 5, 0), P(x + i * 5, 22), color="#6d4c41", w=2)
        f.label(P(x + (n - 1) * 2.5, -16), str(n), size=12, bold=True)
        x += n * 5 + 20
    f.label(P(x / 2, 40), "four groups of notches: the primes between 10 and 20", size=12, color=HELP)
    return f

@fig
def integer_line():
    f = Fig("integer_line"); k = 34
    numline(f, -5, 5, k)
    f.label(P(-3 * k, 46), "← debts (ṛiṇa): negative", size=12, bold=True, color=RED)
    f.label(P(3 * k, 46), "fortunes (dhana): positive →", size=12, bold=True, color=GREEN)
    f.label(P(0, 24), "śhūnya", size=12, bold=True)
    return f

@fig
def rationals_line():
    f = Fig("rationals_line"); k = 120
    numline(f, -1, 3, k, sub=4)
    for v, t in ((Fr(1, 2), "1/2"), (Fr(-3, 4), "−3/4"), (Fr(3, 4), "3/4"), (Fr(9, 4), "9/4 = 2 1/4")):
        mark(f, v, k, t)
    return f

@fig
def ex34_line():
    f = Fig("ex34_line"); k = 70
    numline(f, -2, 2, k, sub=12)
    for v, t, c in ((Fr(2, 3), "2/3", RED), (Fr(-5, 4), "−5/4", BLUE), (Fr(3, 2), "1 1/2", GREEN), (Fr(8, 5), "8/5", PURPLE), (Fr(-7, 4), "−7/4", ORANGE)):
        mark(f, v, k, t, color=c, above=(v not in (Fr(8, 5),)))
    return f

@fig
def distance_line():
    f = Fig("distance_line"); k = 34
    numline(f, -5, 4, k)
    a, b = 3, -4
    f.dot(P(a * k, 0), color=RED); f.dot(P(b * k, 0), color=BLUE)
    f.label(P(a * k, 12), "a = 3", size=12, bold=True, color=RED); f.label(P(b * k, 12), "b = −4", size=12, bold=True, color=BLUE)
    f.seg(P(b * k, 34), P(a * k, 34), color=INK, w=1.4)
    f.label(P((a + b) / 2 * k, 42), "|a − b| = 7", size=12, bold=True)
    assert abs(a - b) == 7
    return f

@fig
def average_line():
    f = Fig("average_line"); k = 160
    numline(f, 1, 2, k, sub=4)
    for v, t in ((Fr(1), "1"), (Fr(5, 4), "5/4"), (Fr(3, 2), "3/2")):
        mark(f, v, k, t, color=(RED if v == Fr(5, 4) else BLUE))
    assert (1 + Fr(3, 2)) / 2 == Fr(5, 4)
    return f

def sqrt2_construction(f, k, n_extra=0):
    numline(f, -3, 3, k)
    O = P(0, 0); A = P(k, 0); B = P(k, k)
    f.seg(O, B, color=BLUE, w=2); f.seg(A, B, color=BLUE, w=2)
    f.right(A, 90)
    f.carc(O, k * math.sqrt(2), 0, 45, color=RED, w=1.6, dash="5 3")
    Pp = P(k * math.sqrt(2), 0); f.dot(Pp, color=RED)
    assert abs(dist(O, B) - k * math.sqrt(2)) < 1e-9 and abs(dist(O, Pp) - dist(O, B)) < 1e-9
    f.label(P(k + 10, k / 2), "1", size=12, anchor="start"); f.label(P(k / 2, -30), "", size=1)
    f.label(P(k * 0.35, k * 0.6), "√2", size=13, bold=True, color=BLUE)
    for nm, p, d in (("O", O, (-8, 12)), ("A", A, (8, 12)), ("B", B, (8, 6)), ("P", Pp, (6, 12))):
        f.label(P(p[0] + d[0], p[1] + d[1]), nm, size=12, bold=True)
    return f

@fig
def sqrt2_line():
    f = Fig("sqrt2_line"); return sqrt2_construction(f, 60)

@fig
def sqrt_n_line():
    """√3 and √5: a perpendicular of 1 at √2 gives √3; legs 2 and 1 give √5."""
    f = Fig("sqrt_n_line"); k = 60
    numline(f, 0, 3, k)
    O = P(0, 0)
    # sqrt 2 then sqrt 3
    s2 = P(k * math.sqrt(2), 0)
    top3 = P(k * math.sqrt(2), k)
    assert abs(dist(O, top3) - k * math.sqrt(3)) < 1e-9
    f.seg(O, top3, color=GREEN, w=2); f.seg(s2, top3, color=GREEN, w=2); f.right(s2, 90)
    f.carc(O, k * math.sqrt(3), 0, math.degrees(math.atan2(1, math.sqrt(2))), color=GREEN, w=1.6, dash="5 3")
    f.dot(P(k * math.sqrt(3), 0), color=GREEN); f.label(P(k * math.sqrt(3), -32), "√3", size=12, bold=True, color=GREEN)
    f.dot(s2, color=BLUE); f.label(P(k * math.sqrt(2) - 14, 10), "√2", size=12, bold=True, color=BLUE)
    # sqrt 5 from legs 2 and 1
    A2 = P(2 * k, 0); B5 = P(2 * k, -k)
    assert abs(dist(O, B5) - k * math.sqrt(5)) < 1e-9
    f.seg(O, B5, color=PURPLE, w=2); f.seg(A2, B5, color=PURPLE, w=2); f.right(A2, 270)
    f.carc(O, k * math.sqrt(5), -math.degrees(math.atan2(1, 2)), 0, color=PURPLE, w=1.6, dash="5 3")
    f.dot(P(k * math.sqrt(5), 0), color=PURPLE); f.label(P(k * math.sqrt(5) + 4, 12), "√5", size=12, bold=True, color=PURPLE)
    return f

@fig
def spiral():
    f = Fig("spiral"); k = 34
    O = P(0, 0); prev = P(k, 0)
    f.seg(O, prev, w=2)
    cols = ["#80deea", "#ce93d8", "#a5d6a7", "#ffcc80", "#ef9a9a", "#90caf9", "#fff59d", "#b0bec5", "#f48fb1", "#c5e1a5", "#ffab91", "#b39ddb"]
    for n in range(1, 13):
        r = dist(O, prev)
        assert abs(r - k * math.sqrt(n)) < 1e-6
        a = dirto(O, prev)
        nxt = along(prev, a + 90, k)
        f.poly([O, prev, nxt], fill=cols[n - 1], color=INK)
        m = mul(add(O, nxt), 0.5)
        f.label(P(m[0], m[1] - 4), f"√{n + 1}", size=10, bold=True)
        prev = nxt
    assert abs(dist(O, prev) - k * math.sqrt(13)) < 1e-6
    return f

@fig
def locate_decimals():
    f = Fig("locate_decimals"); k = 300
    numline(f, 0, 1, k, sub=10)
    mark(f, Fr("0.532"), k, "0.532")
    f.label(P(0.53 * k, -34), "between 0.53 and 0.54", size=11, color=HELP)
    y = -90
    f.seg(P(1 * k - 12, y), P(1.2 * k + 12, y), w=1.6)
    for i in range(0, 21):
        x = (1 + i / 100) * k
        f.seg(P(x, y - (6 if i % 10 == 0 else 3)), P(x, y + (6 if i % 10 == 0 else 3)), w=1.2)
        if i % 10 == 0: f.label(P(x, y - 18), f"{1 + i / 100:.1f}", size=11)
    v = Fr(52, 45)
    assert v == 1 + Fr(1, 10) + Fr(5, 90)
    f.dot(P(float(v) * k, y), color=BLUE); f.label(P(float(v) * k, y + 12), "1.15555… = 52/45", size=12, bold=True, color=BLUE)
    return f

@fig
def number_sets():
    f = Fig("number_sets")
    def box(x0, y0, x1, y1, fill, text, ty):
        f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=INK)
        f.label(P(x0 + 8, ty), text, size=12, bold=True, anchor="start")
    box(0, 0, 460, 230, "#f5f5f5", "Real numbers ℝ", 212)
    box(10, 10, 300, 195, "#e3f2fd", "Rational numbers ℚ  (1/2, −3/4, 0.375, 0.45…)", 178)
    box(20, 20, 200, 150, "#e8f5e9", "Integers ℤ  (−2, 0, 5)", 133)
    box(30, 30, 170, 100, "#fff8e1", "Natural ℕ: 1, 2, 3, …", 63)
    box(310, 10, 450, 195, "#fce4ec", "Irrational", 178)
    f.label(P(380, 150), "√2, √3, π", size=12)
    f.label(P(380, 125), "1.0100100010…", size=11)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
