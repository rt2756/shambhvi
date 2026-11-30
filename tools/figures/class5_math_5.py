"""Figures for class 5 maths Ch 5, Far and Near. Every length drawn is checked: double number lines
assert that each pair of marks is in the given ratio, ruler pictures place each millimetre mark,
the race track and the train route put every mark at its distance, statue bars are drawn to scale,
and the operation-sign grid is checked to use each sign once in every row and column."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "math", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a"

def fmt(n):
    s = str(n)
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ",".join(parts) + "," + tail

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=16):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill, color=color)

# ---------------------------------------------------------------- double number lines
def double_line(f, top, bottom, ratio, top_unit, bot_unit, y=0, W=600, blanks=(), title=None, bot_prefix=""):
    """Two number lines sharing marks: bottom = top x ratio. Values in `blanks` (by index) are
    shown in red as the filled-in answers."""
    assert all(b == t * ratio for t, b in zip(top, bottom)), (top, bottom, ratio)
    mx = max(top)
    f.seg(P(-10, y), P(W + 10, y), w=1.8); f.seg(P(-10, y - 50), P(W + 10, y - 50), w=1.8)
    for i, (t, b) in enumerate(zip(top, bottom)):
        x = t / mx * W
        f.seg(P(x, y - 6), P(x, y + 6), w=1.4); f.seg(P(x, y - 56), P(x, y - 44), w=1.4)
        col = ASK if i in blanks else INK
        f.text(P(x, y + 18), f"{fmt(t)} {top_unit}", size=11, color=col, bold=i in blanks)
        f.text(P(x, y - 72), f"{bot_prefix}{fmt(b)} {bot_unit}".strip(), size=11, color=col, bold=i in blanks)
    f.label(P(-24, y - 25), f"× {fmt(ratio)}", anchor="end", size=12, color=GIVEN, bold=True)
    if title: f.label(P(0, y + 42), title, anchor="start", size=12, bold=True)

@fig
def sari_line():
    f = Fig("sari_line")
    double_line(f, [1, 2, 4, 5, 7], [100, 200, 400, 500, 700], 100, "m", "cm", blanks=(1, 2, 3, 4))
    return f

@fig
def dnl_a():
    f = Fig("dnl_a")
    double_line(f, [1, 7, 15, 25, 32, 45, 50], [10, 70, 150, 250, 320, 450, 500], 10, "cm", "mm", blanks=(1, 2, 3, 4, 5, 6))
    return f

@fig
def dnl_b():
    f = Fig("dnl_b")
    double_line(f, [1, 4, 10, 12, 14, 17, 21], [100, 400, 1000, 1200, 1400, 1700, 2100], 100, "m", "cm", blanks=(0, 1, 2, 3, 4, 5, 6))
    return f

@fig
def dnl_c():
    f = Fig("dnl_c")
    double_line(f, [1, 9, 25, 41, 55, 67, 82], [1000, 9000, 25000, 41000, 55000, 67000, 82000], 1000, "km", "m", blanks=(1, 2, 3, 4, 5, 6))
    return f

@fig
def cloth_line():
    f = Fig("cloth_line")
    double_line(f, [5, 10, 20, 40, 100], [100, 200, 400, 800, 2000], 20, "m", "", blanks=(1, 2, 3, 4), bot_prefix="₹")
    f.label(P(0, -110), "1 m costs ₹100 ÷ 5 = ₹20, so every length × 20 gives its cost", anchor="start", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- ruler
def ruler(f, cm, y=0, k=60, show_mm=True):
    box(f, -10, y, cm * k + 20, 46, fill=YELLOW)
    for m in range(cm * 10 + 1):
        x = m * k / 10
        h = 20 if m % 10 == 0 else (13 if m % 5 == 0 else 8)
        f.seg(P(x, y + 46), P(x, y + 46 - h), w=1.6 if m % 10 == 0 else 1)
        if m % 10 == 0: f.text(P(x, y + 14), str(m // 10), size=12, bold=True)

@fig
def ruler_mm():
    f = Fig("ruler_mm")
    ruler(f, 3, k=120)
    f.seg(P(120, 60), P(240, 60), color=ASK, w=2)
    for x in (120, 240): f.seg(P(x, 54), P(x, 66), color=ASK, w=2)
    f.label(P(180, 74), "1 cm = 10 equal small parts = 10 mm", size=12, color=ASK, bold=True)
    return f

def drawn_line(f, mm, y, k=60):
    ruler(f, 9, y=y, k=k)
    f.seg(P(0, y + 58), P(mm * k / 10, y + 58), color=ASK, w=4)
    cm_, r = divmod(mm, 10)
    f.label(P(mm * k / 10 + 10, y + 58), f"{mm} mm = {cm_} cm {r} mm", anchor="start", size=12, color=ASK, bold=True)

@fig
def draw_lines():
    f = Fig("draw_lines")
    for i, mm in enumerate([55, 36, 83, 67]):
        drawn_line(f, mm, -i * 90)
    return f

# ---------------------------------------------------------------- race
@fig
def race():
    f = Fig("race")
    W = 640; L = 3000; k = W / L
    rows = [("water every 500 m", 500, BLUE), ("children every 300 m", 300, ORANGE), ("flags every 50 m", 50, None)]
    for r, (name, step, col) in enumerate(rows):
        y = -r * 70
        f.seg(P(0, y), P(W, y), w=2)
        for d in range(0, L + 1, 500):
            f.seg(P(d * k, y - 4), P(d * k, y + 4), w=1.2)
            f.text(P(d * k, y - 16), fmt(d), size=9)
        n = 0
        for d in range(step, L + 1, step):
            n += 1
            if col: disc(f, P(d * k, y + 10), 5, col)
            else: disc(f, P(d * k, y + 8), 2.6, RED if n % 2 else BLUE, color=RED if n % 2 else BLUE)
        f.label(P(0, y + 28), f"{name}: {n} marks up to the finish", anchor="start", size=12, bold=True)
        assert n == L // step
    assert (L // 500, L // 300, L // 50) == (6, 10, 60)
    f.label(P(W, -170), "start 0 m ... finish 3,000 m", anchor="end", size=11, color=HELP)
    return f

# ---------------------------------------------------------------- train route
@fig
def train_route():
    f = Fig("train_route")
    st = [("Dibrugarh", 0), ("Dimapur", 306), ("Guwahati", 556), ("Jalpaiguri Rd", 983), ("Bhubaneswar", 2007),
          ("Visakhapatnam", 2450), ("Vijayawada", 2800), ("Coimbatore", 3675), ("Kanniyakumari", 4187)]
    W = 660; k = W / 4187
    f.seg(P(0, 0), P(W, 0), w=2.4, color=GIVEN)
    for i, (name, d) in enumerate(st):
        x = d * k
        disc(f, P(x, 0), 4, ORANGE)
        up = i % 2 == 0
        f.label(P(x, 16 if up else -18), name, size=10, bold=True)
        f.label(P(x, 30 if up else -32), f"{fmt(d)} km", size=10, color=GIVEN)
    return f

# ---------------------------------------------------------------- statues
@fig
def statues():
    f = Fig("statues")
    data = [("Statue of Unity", 182), ("Spring Temple Buddha", 128), ("Guanyin of Nanshan", 108), ("Statue of Liberty", 93), ("Motherland Calls", 91), ("Christ the Redeemer", 38)]
    k = 1.2
    for i, (name, h) in enumerate(data):
        x = i * 105
        box(f, x, 0, 64, h * k, fill=BLUE if i else ORANGE)
        f.text(P(x + 32, h * k + 12), f"{h} m", size=12, bold=True)
        for j, word in enumerate(name.split(" ", 1) if len(name) > 14 else [name]):
            f.text(P(x + 32, -14 - j * 13), word, size=10)
    hs = sorted(h for _, h in data)
    assert min(b - a for a, b in zip(hs, hs[1:])) == 2 and hs[-1] - hs[0] == 144 and 91 * 2 == 182
    return f

# ---------------------------------------------------------------- bar model
@fig
def sanchi_bar():
    f = Fig("sanchi_bar")
    W = 520; whole = 48700; part = 17900; k = W / whole
    box(f, 0, 50, W, 30, fill=GREY); f.text(P(W / 2, 65), "Bhopal to Sanchi: 48 km 700 m", size=12, bold=True)
    box(f, 0, 0, part * k, 30, fill=BLUE); f.text(P(part * k / 2, 15), "to waterfall: 17 km 900 m", size=11, bold=True)
    box(f, part * k, 0, (whole - part) * k, 30, fill=YELLOW); f.text(P(part * k + (whole - part) * k / 2, 15), "waterfall to Sanchi = ?", size=12, bold=True, color=ASK)
    assert whole - part == 30800
    return f

# ---------------------------------------------------------------- ropes for 1 km
@fig
def ropes():
    f = Fig("ropes")
    W = 600
    for r, L in enumerate([1000, 500, 250, 200, 100]):
        y = -r * 34; n = 1000 // L
        assert n * L == 1000
        for i in range(n):
            box(f, i * W / n, y, W / n, 22, fill=[ORANGE, GREEN][i % 2])
        f.label(P(W + 12, y + 11), f"{n} ropes of {fmt(L)} m", anchor="start", size=12, bold=True)
    f.label(P(W / 2, 40), "each row is 1 km = 1,000 m", size=12, color=HELP)
    return f

# ---------------------------------------------------------------- sign puzzle
SOL = ["÷−×+", "+×−÷", "−÷+×", "×+÷−"]
GIVEN_CELLS = {(0, 0), (0, 3), (1, 1), (2, 2), (3, 3)}
def signs(answers):
    f = Fig("signs_ans" if answers else "signs_q")
    for r in range(4):
        assert len(set(SOL[r])) == 4
    for c in range(4):
        assert len({SOL[r][c] for r in range(4)}) == 4
    for R in (0, 2):
        for C in (0, 2):
            assert len({SOL[r][c] for r in (R, R + 1) for c in (C, C + 1)}) == 4
    s = 48
    for r in range(4):
        for c in range(4):
            box(f, c * s, -r * s, s, s)
            g = (r, c) in GIVEN_CELLS
            if g or answers:
                f.text(P(c * s + s / 2, -r * s + s / 2), SOL[r][c], size=20, bold=True, color=INK if g else ANS)
    f.seg(P(2 * s, s), P(2 * s, -3 * s), w=3); f.seg(P(0, -s), P(4 * s, -s), w=3)
    return f

@fig
def signs_q(): return signs(False)

@fig
def signs_ans(): return signs(True)


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
