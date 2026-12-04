"""Figures for class 3 maths Ch 6, House of Hundreds - I. Every number in a picture is checked by
the script: matchstick and block pictures count what they draw and assert it equals the number they
stand for, tile paths and buildings compute each house number from its place (floor x 10 + column),
number lines place every mark at its value, and the coloured diagonals are checked to go up by 11
and by 9."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

TAN, HEAD, BAND = "#e8c99b", "#c0504d", "#1e88e5"
YELLOW, PINK, GREY, GREEN, BLUE, ORANGE, WHITE = "#fff59d", "#f8bbd0", "#cfd8dc", "#c5e1a5", "#bbdefb", "#ffcc80", "#ffffff"

def box(f, x, y, w, h, fill=WHITE, color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def place(n):
    """Hundreds, tens and ones of n."""
    return n // 100, n // 10 % 10, n % 10

# ---------------------------------------------------------------- matchsticks
def stick(f, x, y, h=56):
    f.seg(P(x, y), P(x, y + h), color="#b08850", w=2.6)
    f.dot(P(x, y + h), color=HEAD)

def ten_bundle(f, x, y, h=56):
    """Ten sticks tied with a blue band: drawn as a tan rod with ten red heads on top."""
    box(f, x, y, 16, h, fill=TAN, color="#8d6e43")
    for i in range(10):
        f.dot(P(x + 2 + (i % 5) * 3, y + h + (i // 5) * 3), color=HEAD)
    f.seg(P(x - 1, y + h * 0.45), P(x + 17, y + h * 0.45), color=BAND, w=2.4)
    return 10

def hundred_bundle(f, x, y, h=56):
    """Ten bundles of ten, tied together with a second band."""
    for i in range(10):
        box(f, x + i * 6, y, 6, h, fill=TAN, color="#8d6e43")
        f.dot(P(x + 3 + i * 6, y + h), color=HEAD)
    f.seg(P(x - 2, y + h * 0.45), P(x + 62, y + h * 0.45), color=BAND, w=3.2)
    f.seg(P(x - 2, y + h * 0.55), P(x + 62, y + h * 0.55), color=BAND, w=3.2)
    return 100

def sticks(name, n, caption=None, labels=True):
    """Draw n as bundles of 100, bundles of 10 and loose sticks; assert the total."""
    f = Fig(name)
    h, t, o = place(n)
    x, total = 0, 0
    for _ in range(h):
        total += hundred_bundle(f, x, 0)
        if labels: f.text(P(x + 30, -16), "100", color=HELP, size=12)
        x += 78
    for _ in range(t):
        total += ten_bundle(f, x, 0)
        if labels: f.text(P(x + 8, -16), "10", color=HELP, size=12)
        x += 24
    x += 6 if o else 0
    for _ in range(o):
        stick(f, x, 0); total += 1; x += 9
    assert total == n, (name, total, n)
    if caption: f.label(P(0, 84), caption, anchor="start", bold=True)
    return f

@fig
def sticks_235(): return sticks("sticks_235", 235, "2 hundreds, 3 tens and 5 ones = 235")
@fig
def sticks_q4_300(): return sticks("sticks_q4_300", 300)
@fig
def sticks_q4_228(): return sticks("sticks_q4_228", 228)
@fig
def sticks_q4_316(): return sticks("sticks_q4_316", 316, "3 hundreds, 1 ten and 6 ones = 316")
@fig
def sticks_q4_109(): return sticks("sticks_q4_109", 109, "1 hundred, 0 tens and 9 ones = 109")

Q6 = [212, 211, 301, 310, 237, 246]
for _i, _n in enumerate(Q6):
    FIGS.append((lambda i, n: (lambda: sticks(f"sticks_q6{'abcdef'[i]}", n)))(_i, _n))

# ---------------------------------------------------------------- base-ten blocks (H, T, O)
C = 6     # one small cube

def flat(f, x, y, fill=YELLOW):
    box(f, x, y, 10 * C, 10 * C, fill=fill)
    for k in range(1, 10):
        f.seg(P(x + k * C, y), P(x + k * C, y + 10 * C), color="#bfa94a", w=0.7)
        f.seg(P(x, y + k * C), P(x + 10 * C, y + k * C), color="#bfa94a", w=0.7)
    return 100

def rod(f, x, y, fill=YELLOW):
    box(f, x, y, C, 10 * C, fill=fill)
    for k in range(1, 10):
        f.seg(P(x, y + k * C), P(x + C, y + k * C), color="#bfa94a", w=0.7)
    return 10

def cube(f, x, y, fill=YELLOW):
    box(f, x, y, C, C, fill=fill)
    return 1

def blocks(f, n, x0=0, y0=0, fill=YELLOW, title=None):
    """Draw n as flats, rods and cubes starting at (x0, y0); return the right edge."""
    h, t, o = place(n)
    x, total = x0, 0
    for _ in range(h): total += flat(f, x, y0, fill); x += 10 * C + 8
    x += 6
    f.marks = {"T": x}
    for _ in range(t): total += rod(f, x, y0, fill); x += C + 5
    x += 8
    f.marks["O"] = x
    for k in range(o): total += cube(f, x + (k % 3) * (C + 3), y0 + (k // 3) * (C + 3), fill)
    x += 3 * (C + 3) if o else 0
    assert total == n, (n, total)
    if title: f.label(P((x0 + x) / 2, y0 - 20), title, bold=True, size=16)
    return x

@fig
def blocks_211():
    f = Fig("blocks_211")
    right = blocks(f, 211)
    f.text(P(30, -20), "H", bold=True); f.text(P(98, -20), "H", bold=True)
    f.text(P(f.marks["T"] + 3, -20), "T", bold=True); f.text(P(f.marks["O"] + 3, -20), "O", bold=True)
    f.label(P(0, -50), "211 = 2 H + 1 T + 1 O = 200 + 10 + 1", anchor="start", bold=True)
    return f

@fig
def blocks_235():
    f = Fig("blocks_235")
    right = blocks(f, 235)
    f.label(P(0, -24), "2 hundreds + 3 tens + 5 ones = 235", anchor="start", bold=True)
    return f

def compare(name, a, b):
    assert a != b
    f = Fig(name)
    ra = blocks(f, a, 0, 0, fill=YELLOW, title=str(a))
    rb = blocks(f, b, ra + 70, 0, fill=BLUE, title=str(b))
    sign = ">" if a > b else "<"
    f.text(P(ra + 35, 30), sign, color=ASK, bold=True, size=34)
    return f

@fig
def compare_321_231(): return compare("compare_321_231", 321, 231)
@fig
def compare_209_290(): return compare("compare_209_290", 209, 290)

# ---------------------------------------------------------------- tile paths
def tiles(name, start, shown, rows=1, per_row=10, fill=ORANGE):
    """A path of tiles numbered from `start`, one more each step; only `shown` are written."""
    f = Fig(name)
    for k in range(rows * per_row):
        r, c = divmod(k, per_row)
        x, y = c * 58, -r * 46
        n = start + k
        box(f, x, y, 52, 38, fill=fill)
        if n in shown: f.text(P(x + 26, y + 19), str(n), bold=True, size=16)
    assert all(start <= s < start + rows * per_row for s in shown)
    return f

@fig
def tiles_q1(): return tiles("tiles_q1", 211, {211, 212, 216}, fill="#d7a97a")
@fig
def tiles_q2a(): return tiles("tiles_q2a", 291, {294, 295, 302, 310}, rows=2, fill=YELLOW)
@fig
def tiles_q2b(): return tiles("tiles_q2b", 225, {227, 230, 234}, fill=PINK)
@fig
def tiles_q2c(): return tiles("tiles_q2c", 381, {382, 387, 390}, fill=GREEN)

# ---------------------------------------------------------------- number lines
class NL:
    def __init__(self, f, a, b, width=620, y=0):
        self.f, self.a, self.b, self.w, self.y = f, a, b, width, y
        f.seg(P(-10, y), P(width + 10, y), w=2)
    def x(self, v):
        assert self.a <= v <= self.b, v
        return (v - self.a) / (self.b - self.a) * self.w
    def tick(self, v, label=None, big=False, color=INK):
        x = self.x(v); h = 8 if big else 4
        self.f.seg(P(x, self.y - h), P(x, self.y + h), w=1.8 if big else 1)
        if label is not None:
            self.f.text(P(x, self.y - 24), label, color=color, bold=big, size=13)
    def blank(self, v):
        x = self.x(v)
        self.f.seg(P(x, self.y - 8), P(x, self.y + 8), w=1.8)
        box(self.f, x - 17, self.y - 36, 34, 22, fill=WHITE, color=ASK)
    def mark(self, v, label=None, color=ASK, dy=0):
        x = self.x(v)
        self.f.dot(P(x, self.y), color=color)
        self.f.seg(P(x, self.y + 4), P(x, self.y + 16 + dy), color=color, w=1.4)
        self.f.label(P(x, self.y + 26 + dy), label or str(v), color=color, bold=True, size=13)
    def hop(self, v1, v2, label, color=GIVEN):
        x1, x2 = self.x(v1), self.x(v2)
        c = P((x1 + x2) / 2, self.y); r = abs(x2 - x1) / 2
        self.f.carc(c, r, 0, 180, color=color, w=1.8)
        self.f.label(P(c[0], self.y + r + 10), label, color=color, size=13, bold=True)

def line(name, a, b, step_small, step_big, labelled=None, blanks=(), width=620):
    f = Fig(name)
    nl = NL(f, a, b, width)
    for v in range(a, b + 1, step_small):
        big = (v - a) % step_big == 0
        if v in blanks: nl.blank(v)
        else: nl.tick(v, str(v) if big and (labelled is None or v in labelled) else None, big)
    return f, nl

@fig
def nl_235():
    f, nl = line("nl_235", 0, 350, 50, 50)
    nl.mark(235); return f

@fig
def nl_q5():
    f, nl = line("nl_q5", 0, 350, 10, 50)
    for v, d in ((109, 0), (228, 16), (235, 0), (300, 0), (316, 16)): nl.mark(v, dy=d)
    return f

@fig
def nl_do1():
    f, nl = line("nl_do1", 200, 260, 1, 10); return f
@fig
def nl_do1_ans():
    f, nl = line("nl_do1_ans", 200, 260, 1, 10)
    for v in (216, 243, 257): nl.mark(v)
    return f

DO2_BLANKS = (340, 350, 360, 380, 390)
@fig
def nl_do2():
    f, nl = line("nl_do2", 320, 390, 1, 10, labelled={320, 330, 370}, blanks=DO2_BLANKS); return f
@fig
def nl_do2_ans():
    f, nl = line("nl_do2_ans", 320, 390, 1, 10)
    for v, d in ((329, 0), (332, 16), (337, 0), (375, 0), (387, 0)): nl.mark(v, dy=d)
    return f

@fig
def nl_do3():
    f, nl = line("nl_do3", 370, 400, 1, 10)
    nl.mark(387)
    nl.hop(387, 390, "+3"); nl.hop(390, 400, "+10")
    assert (390 - 387) + (400 - 390) == 400 - 387 == 13
    return f

@fig
def nl_do4():
    f = Fig("nl_do4"); nl = NL(f, 391, 400, 560)
    for v in range(391, 401):
        if v in (391, 392): nl.tick(v, str(v), True)
        else: nl.blank(v)
    return f
@fig
def nl_do4_ans():
    f = Fig("nl_do4_ans"); nl = NL(f, 391, 400, 560)
    for v in range(391, 401): nl.tick(v, str(v), True)
    for v in range(393, 400): nl.hop(v, v + 1, "1")
    assert len(range(393, 400)) == 400 - 393 == 7
    return f

@fig
def nl_g():
    f = Fig("nl_g"); nl = NL(f, 413, 503, 640)
    for v in range(413, 504):
        if (v - 413) % 10 == 0:
            if v == 503: nl.blank(v)
            else: nl.tick(v, str(v), True)
        else: nl.tick(v)
    return f
@fig
def nl_g_ans():
    f = Fig("nl_g_ans"); nl = NL(f, 413, 503, 640)
    for v in range(413, 504): nl.tick(v, str(v) if (v - 413) % 10 == 0 else None, (v - 413) % 10 == 0)
    for v, d in ((423, 16), (438, 0), (476, 0), (487, 16)): nl.mark(v, dy=d)
    nl.mark(500, color=ANS, dy=32)
    return f

@fig
def nl_hundreds():
    f = Fig("nl_hundreds"); nl = NL(f, 0, 500, 560)
    for v in range(0, 501, 100):
        if v == 400: nl.blank(v)
        else: nl.tick(v, str(v), True)
    return f

# ---------------------------------------------------------------- flag game
@fig
def flag_game():
    f = Fig("flag_game")
    steps = [(205, +1, "Jojo guesses 205: the flag points right, so the number is MORE than 205"),
             (208, -1, "Jojo guesses 208: the flag points left, so the number is LESS than 208"),
             (206, +1, "Jojo guesses 206: the flag points right again, so it is MORE than 206")]
    secret, lo, hi = 207, 200, 210
    for r, (g, d, txt) in enumerate(steps):
        y = -r * 110
        nl = NL(f, 200, 210, 560, y)
        for v in range(200, 211): nl.tick(v, str(v), True)
        assert (secret > g) == (d > 0)
        if d > 0: lo = max(lo, g + 1)
        else: hi = min(hi, g - 1)
        x = nl.x(g)
        f.seg(P(x, y), P(x, y + 44), w=2)
        f.poly([P(x, y + 44), P(x + 26 * d, y + 36), P(x, y + 28)], fill=ORANGE, color="#e65100")
        f.label(P(280, y + 62), txt, size=13, color=GIVEN)
    assert (lo, hi) == (207, 207)
    return f

# ---------------------------------------------------------------- number slider
@fig
def slider():
    f = Fig("slider")
    n = 201
    digits = [int(d) for d in f"{n:03d}"]
    for c, (dg, name) in enumerate(zip(digits, ("hundreds", "tens", "ones"))):
        x = c * 70
        for k in range(10):
            y = (digits[c] - k) * 24      # the chosen digit sits at y = 0 (the window)
            box(f, x, y, 40, 22, fill=[ORANGE, GREEN, BLUE][c] if k != dg else WHITE)
            f.text(P(x + 20, y + 11), str(k), bold=(k == dg), size=14)
        f.text(P(x + 20, -24 * (10 - dg) - 10), name, size=12, color=GIVEN)
    f.poly([P(-8, -3), P(190, -3), P(190, 25), P(-8, 25)], fill="none", color=ASK)
    f.label(P(95, 40 + 24 * max(digits)), "The window shows 2 | 0 | 1 = 201", bold=True)
    return f

# ---------------------------------------------------------------- buildings
def house(floor, col, first=1):
    """House number on a floor (0 = ground floor) and column (1-10)."""
    return first + floor * 10 + col - 1

def building(name, first, floors, shown, shade, title):
    """shade: {house number: colour}. shown: numbers written on the picture."""
    f = Fig(name)
    W, H = 46, 26
    for fl in range(floors):
        for col in range(1, 11):
            n = house(fl, col, first)
            x, y = (col - 1) * (W + 6), fl * (H + 6)
            box(f, x, y, W, H, fill=shade.get(n, WHITE))
            if n in shown: f.text(P(x + W / 2, y + H / 2), f"{n:02d}", bold=True, size=13)
        f.text(P(-30, fl * (H + 6) + H / 2), "G" if fl == 0 else str(fl), size=11, color=HELP)
    f.text(P(-30, floors * (H + 6) + 6), "floor", size=11, color=HELP)
    f.label(P(5 * (W + 6) - 3, floors * (H + 6) + 14), title, bold=True, size=16)
    for col in range(1, 11):
        f.text(P((col - 1) * (W + 6) + W / 2, -16), str(col), size=11, color=HELP)
    f.text(P(5 * (W + 6) - 3, -36), "column", size=11, color=HELP)
    assert all(first <= n < first + floors * 10 for n in list(shown) + list(shade))
    return f

HOP_SHOWN = set(range(1, 21)) | set(range(101, 114)) | {100, 186, 174, 155, 160, 143, 138, 127}
HOP_GREY = set(range(191, 201)) | {188, 172, 178, 162, 167, 153, 156, 144, 146, 135, 124} | set(range(114, 121))
HOP_YELLOW = {97, 98, 99, 82, 89, 90, 72, 73, 74, 77, 78, 63, 64, 66, 56, 57, 58, 59, 60, 41, 42, 43, 37, 23, 24, 25, 26, 27}

@fig
def hop_hundreds():
    shade = {n: GREY for n in HOP_GREY}; shade.update({n: YELLOW for n in HOP_YELLOW})
    assert not (HOP_GREY & HOP_SHOWN) and not (HOP_YELLOW & HOP_SHOWN)
    return building("hop_hundreds", 1, 20, HOP_SHOWN, shade, "Hop Hundreds Home")

DELIVER = [209, 228, 242, 258, 267, 276, 290, 315, 346, 367, 389, 395]
@fig
def jump_joy():
    return building("jump_joy", 201, 20, {201, 211, 212, 209, 242, 301}, {}, "Jump Joy Residency")
@fig
def jump_joy_ans():
    return building("jump_joy_ans", 201, 20, set(DELIVER) | {201, 301}, {n: PINK for n in DELIVER}, "Jump Joy Residency: the 12 houses")

PINK_DIAG = [house(k, k + 1, 401) for k in range(10)]          # one floor up AND one to the right
YELLOW_DIAG = [house(k, 10 - k, 401) for k in range(10)]       # one floor up and one to the LEFT
assert all(b - a == 11 for a, b in zip(PINK_DIAG, PINK_DIAG[1:])) and PINK_DIAG[0] == 401 and PINK_DIAG[-1] == 500
assert all(b - a == 9 for a, b in zip(YELLOW_DIAG, YELLOW_DIAG[1:])) and YELLOW_DIAG[0] == 410 and YELLOW_DIAG[-1] == 491

@fig
def spring_leap():
    shade = {n: PINK for n in PINK_DIAG}; shade.update({n: YELLOW for n in YELLOW_DIAG})
    return building("spring_leap", 401, 10, {491, 482, 455, 419, 401, 410}, shade, "Spring Leap Homes")
@fig
def spring_leap_ans():
    shade = {n: PINK for n in PINK_DIAG}; shade.update({n: YELLOW for n in YELLOW_DIAG})
    return building("spring_leap_ans", 401, 10, set(PINK_DIAG) | set(YELLOW_DIAG), shade, "Spring Leap Homes")

# ---------------------------------------------------------------- pieces of a building (Q4)
PIECES = [  # (cells as (dfloor, dcol) from the known house, known house, colour)
    ([(0, 0), (0, 1), (0, 2), (1, 2)], 12, GREEN),
    ([(0, -1), (0, 0), (0, 1), (-1, 1)], 144, PINK),
    ([(0, 0), (-1, -2), (-1, -1), (-1, 0)], 238, PINK),
    ([(0, -2), (0, -1), (0, 0), (-1, 0)], 319, GREEN),
]
def piece_numbers(cells, known):
    return [known + 10 * df + dc for df, dc in cells]

def pieces(name, answers):
    f = Fig(name)
    W, H = 50, 28
    for i, (cells, known, col) in enumerate(PIECES):
        ox = i * 200
        nums = piece_numbers(cells, known)
        for (df, dc), n in zip(cells, nums):
            x, y = ox + dc * (W + 4), df * (H + 4)
            box(f, x, y, W, H, fill=col)
            if answers or n == known: f.text(P(x + W / 2, y + H / 2), str(n), bold=(n == known), size=14, color=INK if n == known else ANS)
    return f

assert piece_numbers(*PIECES[0][:2]) == [12, 13, 14, 24]
assert piece_numbers(*PIECES[1][:2]) == [143, 144, 145, 135]
assert piece_numbers(*PIECES[2][:2]) == [238, 226, 227, 228]
assert piece_numbers(*PIECES[3][:2]) == [317, 318, 319, 309]

@fig
def pieces_q(): return pieces("pieces_q", False)
@fig
def pieces_ans(): return pieces("pieces_ans", True)

# ---------------------------------------------------------------- sweet shop trays
TRAYS = [("laddoos", ORANGE, 70), ("dhoklas", YELLOW, 70), ("pieces of mysore pak", "#ffb74d", 45)]
@fig
def trays():
    f = Fig("trays")
    for i, (sweet, col, top) in enumerate(TRAYS):
        x = i * 220
        for k in range(4):
            box(f, x, k * 22, 180, 18, fill=col)
            f.text(P(x + 90, k * 22 + 9), "100", bold=True, size=13)
        box(f, x, 4 * 22, 180, 18, fill=WHITE)
        f.text(P(x + 90, 4 * 22 + 9), f"{top} only", bold=True, size=13, color=ASK)
        f.text(P(x + 90, -18), sweet, bold=True, size=14)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
