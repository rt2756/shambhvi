"""Figures for class 5 maths Ch 13, Animal Jumps (factors and multiples). Jumps on number lines are
drawn from the jump size and every landing point is computed; common landing points are marked only
if both animals land there; arrays count their squares; the trail marks friends a jump size reaches;
the Venn diagram places each number by testing divisibility."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED, PURPLE = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a", "#ce93d8"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def hops(f, step, top, k, color, up=True, y=0, lab=None):
    pts = []
    for a in range(0, top, step):
        b = a + step
        if b > top: break
        h = 4 + step * k * 0.35
        sgn = 1 if up else -1
        prev = None
        for i in range(17):
            t = i / 16
            p = P((a + (b - a) * t) * k, y + sgn * h * 4 * t * (1 - t))
            if prev: f.seg(prev, p, color=color, w=1.6)
            prev = p
        pts.append(b)
    return pts

def jump_line(name, s1, s2, top, n1, n2):
    f = Fig(name)
    k = 560 / top
    f.seg(P(-6, 0), P(top * k + 8, 0), w=2)
    for v in range(top + 1):
        f.seg(P(v * k, -4), P(v * k, 4), w=1)
        f.text(P(v * k, -16), str(v), size=9)
    a = set(hops(f, s1, top, k, GIVEN, up=True))
    b = set(hops(f, s2, top, k, ASK, up=False))
    common = sorted(a & b)
    assert all(c % s1 == 0 and c % s2 == 0 for c in common)
    for c in common:
        f.poly([P(c * k + 7 * math.cos(t * math.pi / 6), 7 * math.sin(t * math.pi / 6)) for t in range(12)], fill=GREEN)
    f.label(P(0, 44), f"{n1}: jumps of {s1} (blue, above)", anchor="start", size=12, color=GIVEN, bold=True)
    f.label(P(0, -40), f"{n2}: jumps of {s2} (red, below) · both land on: {', '.join(map(str, common))}", anchor="start", size=12, color=ASK, bold=True)
    return f, common

@fig
def jumps_3_4():
    f, c = jump_line("jumps_3_4", 4, 3, 24, "rabbit", "frog")
    assert c == [12, 24]
    return f

@fig
def jumps_3_6():
    f, c = jump_line("jumps_3_6", 6, 3, 24, "grasshopper", "spider")
    assert c == [6, 12, 18, 24]
    return f

@fig
def road():
    f = Fig("road")
    top = 64
    k = 560 / top
    f.seg(P(-6, 0), P(top * k + 8, 0), w=2)
    for v in range(0, top + 1, 4):
        f.seg(P(v * k, -4), P(v * k, 4), w=1)
        f.text(P(v * k, -16), str(v), size=9)
    a = hops(f, 4, top, k, GIVEN, up=True)
    b = hops(f, 6, 66, k, ASK, up=False)
    assert top in a and top not in b and 60 in b and 66 in b
    f.poly([P(top * k + 8 * math.cos(t * math.pi / 6), 8 * math.sin(t * math.pi / 6)) for t in range(12)], fill=ORANGE)
    f.label(P(top * k, 26), "food at 64", size=11, bold=True, color="#e65100")
    f.label(P(0, -44), "rabbit (4s, above) lands on 64; deer (6s, below) goes 60 → 66 and jumps over it", anchor="start", size=12, bold=True)
    return f

# ---------------------------------------------------------------- arrays
def arr(f, x0, rows, cols, s=12, fill=BLUE):
    for i in range(cols):
        for j in range(rows):
            box(f, x0 + i * s, -j * s, s, s, fill=fill)
    return rows * cols

@fig
def arrays12():
    f = Fig("arrays12")
    x = 0
    for r, c, col in ((1, 12, PINK), (2, 6, PURPLE), (3, 4, GREEN)):
        assert arr(f, x, r, c, fill=col) == 12
        f.label(P(x + c * 6, 16), f"{r} × {c}", size=12, bold=True)
        x += c * 12 + 30
    f.label(P(x / 2, -52), "factors of 12: 1, 2, 3, 4, 6, 12", size=12, bold=True, color=ANS)
    return f

@fig
def arrays_more():
    f = Fig("arrays_more")
    items = [(54, [(1, 54), (2, 27), (3, 18), (6, 9)]), (13, [(1, 13)])]
    y = 0
    for n, rects in items:
        x = 0
        for r, c in rects:
            for i in range(c):
                for j in range(r):
                    box(f, x + i * 8, y - j * 8, 8, 8, fill=YELLOW if n == 54 else ORANGE)
            assert r * c == n
            f.label(P(x + c * 4, y + 12), f"{r} × {c}", size=10, bold=True)
            x += c * 8 + 18 if c < 30 else 0
            if c >= 30: y -= 28; x = 0
        facs = sorted({d for r, c in rects for d in (r, c)})
        assert facs == [d for d in range(1, n + 1) if n % d == 0]
        f.label(P(0, y - 40), f"{n}: factors {', '.join(map(str, facs))}" + ("  (only one array: a prime)" if len(facs) == 2 else ""), anchor="start", size=12, bold=True, color=ANS)
        y -= 90
    return f

# ---------------------------------------------------------------- the box machine
@fig
def machine():
    f = Fig("machine")
    box(f, 0, 0, 120, 70, fill="#bcaaa4")
    f.text(P(60, 35), "× ?", size=20, bold=True)
    outs = [28, 36, 48, 72]
    for k, v in enumerate(outs):
        box(f, 160 + k * 52, 20, 40, 30, fill=GREEN); f.text(P(180 + k * 52, 35), str(v), size=14, bold=True)
    f.seg(P(120, 35), P(155, 35), w=2); f.seg(P(148, 41), P(155, 35)); f.seg(P(148, 29), P(155, 35))
    common = [d for d in range(1, 29) if all(v % d == 0 for v in outs)]
    assert common == [1, 2, 4]
    return f

# ---------------------------------------------------------------- trail
@fig
def trail():
    f = Fig("trail")
    friends2 = {4: "ant", 12: "frog", 14: "bird", 50: "rabbit"}
    friends3 = {9: "", 21: "Kaa", 39: "", 57: ""}
    others = {25: "Sher Khan", 30: "Baloo", 35: "Akela"}
    s = 26
    for n in range(0, 60):
        row, col = divmod(n, 20)
        x = (col if row % 2 == 0 else 19 - col) * s; y = -row * 70
        fill = PINK if n in friends2 else (BLUE if n in friends3 else (ORANGE if n in others else "#ffffff"))
        f.poly([P(x + 11 * math.cos(t * math.pi / 6), y + 11 * math.sin(t * math.pi / 6)) for t in range(12)], fill=fill)
        f.text(P(x, y), str(n), size=9, bold=n in friends2 or n in friends3 or n in others)
        lab = friends2.get(n) or friends3.get(n) or others.get(n)
        if lab: f.label(P(x, y + 22), lab, size=9, color=HELP)
    assert all(v % 2 == 0 for v in friends2) and all(v % 3 == 0 for v in friends3)
    f.label(P(0, -190), "pink: friends at 4, 12, 14, 50 (all even) · blue: 9, 21, 39, 57 (all multiples of 3) · orange: houses in Q10", anchor="start", size=11, color=HELP)
    return f

# ---------------------------------------------------------------- Venn diagram
@fig
def venn25():
    f = Fig("venn25")
    nums = [90, 22, 38, 30, 75, 45, 66, 78, 62, 40, 84, 56, 25, 95, 55]
    c2, c5, R = P(0, 0), P(150, 0), 110
    f.circle(c2, R, color=ASK, w=2); f.circle(c5, R, color=GIVEN, w=2)
    f.label(P(-60, R + 14), "divisible by 2", size=12, bold=True, color=ASK)
    f.label(P(210, R + 14), "divisible by 5", size=12, bold=True, color=GIVEN)
    f.label(P(75, -R - 16), "middle: divisible by 2 and 5, so also by 10", size=12, bold=True)
    groups = {"2": [], "5": [], "both": []}
    for n in nums:
        g = "both" if n % 10 == 0 else ("2" if n % 2 == 0 else "5")
        assert (n % 2 == 0) or (n % 5 == 0)
        groups[g].append(n)
    places = {"2": P(-50, 0), "5": P(200, 0), "both": P(75, 0)}
    for g, lst in groups.items():
        for i, n in enumerate(lst):
            c = places[g]
            dy = 20 if g == "both" else 60
            f.text(P(c[0] + (i % 2) * 30 - 15, c[1] + dy - (i // 2) * 30), str(n), size=13, bold=True)
    assert sorted(groups["both"]) == [30, 40, 90] and len(groups["5"]) == 5 and len(groups["2"]) == 7
    return f

# ---------------------------------------------------------------- hunting days
@fig
def hunting():
    f = Fig("hunting")
    s = 30
    for d in range(1, 31):
        x = ((d - 1) % 10) * s; y = -((d - 1) // 10) * s
        t, p = d % 3 == 0, d % 5 == 0
        box(f, x, y, s, s, fill=GREEN if (t and p) else (ORANGE if t else (BLUE if p else "#ffffff")))
        f.text(P(x + s / 2, y + s / 2), str(d), size=11, bold=t and p)
    both = [d for d in range(1, 31) if d % 3 == 0 and d % 5 == 0]
    assert both == [15, 30]
    f.label(P(0, -2.6 * s - 14), "orange: Sher Khan (every 3rd day) · blue: Bagheera (every 5th day) · green: both (15, 30)", anchor="start", size=11, color=HELP)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
