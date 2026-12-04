"""Figures for class 3 maths Ch 11, Filling and Lifting (capacity and weight: litre, half and quarter
litre; kilogram, half and quarter kilogram; the pan balance). Every picture checks its own numbers:
glasses are drawn as cylinders seen from the side, so the milk in each is width x width x height, and
the levels after pouring into same-sized glasses are computed from that; the ladle-bowl-glass-jug
chain multiplies out to the answers; the pan balance tilts only by comparing the weights on its two
pans (level only when they are equal), so a picture can never show a wrong balance."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

MILK, WATER, JUICE = "#f5f0dc", "#b3e5fc", "#ffcc80"

def glass(f, x, w, h, fill_h, fill=MILK, y=0):
    """A straight glass seen from the side, filled up to fill_h."""
    if fill_h > 0:
        box(f, x, y, w, fill_h, fill=fill, color=fill)
        f.seg(P(x, y + fill_h), P(x + w, y + fill_h), color="#a1887f", w=1.4)
    f.seg(P(x, y), P(x, y + h), w=2); f.seg(P(x + w, y), P(x + w, y + h), w=2); f.seg(P(x, y), P(x + w, y), w=2)

# ---------------------------------------------------------------- whose glass holds more milk?
MILKS = [("Ritu", 40, 124, 120), ("Monu", 52, 72, 64), ("Nita", 80, 34, 26)]   # name, width, glass height, milk height
SAME_W = 52

def vol(w, h): return (w / 2) ** 2 * h          # a cylinder: (half the width) x (half the width) x height (pi left out)

def milk_fig(name, show):
    f = Fig(name); x = 0
    for nm, w, gh, mh in MILKS:
        glass(f, x, w, gh, mh)
        f.label(P(x + w / 2, -18), f"{nm}'s glass", bold=True, size=13)
        x += w + 70
    if show:
        x = 0; y = -200; levels = {}
        for nm, w, gh, mh in MILKS:
            lv = vol(w, mh) / (SAME_W / 2) ** 2
            levels[nm] = lv
            glass(f, x, SAME_W, 100, lv, y=y)
            f.label(P(x + SAME_W / 2, y - 18), f"{nm}'s milk", bold=True, size=13, color=ANS)
            x += SAME_W + 90
        f.seg(P(-10, y + levels["Ritu"]), P(x - 80, y + levels["Ritu"]), color=HELP, w=1, dash="4 3")
        f.label(P(0, y + 126), "poured into three glasses of the same size:", anchor="start", color=HELP, size=12)
        assert levels["Ritu"] > levels["Monu"] > levels["Nita"] and max(lv for lv in levels.values()) < 100
    # Nita's glass looks biggest (widest, and the biggest outline) but holds the least milk
    assert max(MILKS, key=lambda m: m[1])[0] == "Nita"
    assert min(MILKS, key=lambda m: vol(m[1], m[3]))[0] == "Nita"
    return f

@fig
def milk_q(): return milk_fig("milk_q", False)
@fig
def milk_ans(): return milk_fig("milk_ans", True)

# ---------------------------------------------------------------- the juice challenge
@fig
def juice_glasses():
    f = Fig("juice_glasses")
    for k, (txt, w, h) in enumerate((("6 small glasses", 26, 46), ("6 big glasses", 40, 80))):
        y = -k * 120
        for i in range(6):
            glass(f, i * (w + 12), w, h, h * 0.9, fill=JUICE, y=y)
        f.label(P(6 * (w + 12) + 10, y + h / 2), txt, anchor="start", bold=True, size=13)
    assert vol(40, 72) > vol(26, 41.4)
    return f

# ---------------------------------------------------------------- ladle, bowl, glass, jug
CHAIN = [("ladle", "bowl", 2), ("bowl", "glass", 2), ("glass", "jug", 2)]
LADLES = {"ladle": 1}
for small, big, n in CHAIN: LADLES[big] = LADLES[small] * n
assert LADLES == {"ladle": 1, "bowl": 2, "glass": 4, "jug": 8}

def icon(f, kind, x, y):
    if kind == "ladle":
        f.carc(P(x + 10, y + 10), 10, 180, 360, color=INK, w=2); f.seg(P(x, y + 10), P(x + 20, y + 10), w=2)
        f.seg(P(x + 20, y + 10), P(x + 34, y + 40), w=2)
    elif kind == "bowl":
        f.poly([add(P(x + 22, y + 22), (22 * math.cos(math.radians(a)), 22 * math.sin(math.radians(a)))) for a in range(180, 361, 15)], fill="#80deea")
    elif kind == "glass":
        glass(f, x, 26, 44, 40, fill=JUICE, y=y)
    elif kind == "jug":
        f.poly([P(x, y), P(x + 40, y), P(x + 44, y + 52), P(x + 50, y + 60), P(x - 4, y + 60), P(x - 2, y + 52)], fill="#ef9a9a")
        f.carc(P(x + 44, y + 30), 12, -80, 80, color=INK, w=2)

@fig
def fill_chain():
    f = Fig("fill_chain")
    for k, (small, big, n) in enumerate(CHAIN):
        y = -k * 80; x = 0
        for i in range(n):
            icon(f, small, x, y); x += 56
        f.label(P(x + 4, y + 22), "fill one", anchor="start", bold=True, size=13)
        icon(f, big, x + 84, y)
        f.label(P(x + 160, y + 22), f"{n} {small}{'es' if small.endswith('s') else 's'} = 1 {big}", anchor="start", bold=True, color=ANS, size=13)
    return f

# ---------------------------------------------------------------- litre, half litre, quarter litre
def bottle(f, x, parts, fill_parts, y=0, w=60, h=160):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x + w * 0.7, y + h + 24), P(x + w * 0.7, y + h + 40),
            P(x + w * 0.3, y + h + 40), P(x + w * 0.3, y + h + 24), P(x, y + h)], fill=WHITE)
    for i in range(fill_parts):
        box(f, x + 2, y + 2 + i * (h - 4) / parts, w - 4, (h - 4) / parts, fill=WATER, color=WATER)
    for i in range(1, parts): f.seg(P(x, y + i * h / parts), P(x + 10, y + i * h / parts), w=1.2)

@fig
def litre_parts():
    f = Fig("litre_parts")
    bottle(f, 0, 1, 1); f.label(P(30, -18), "1 litre bottle", bold=True, size=13)
    bottle(f, 170, 2, 2); f.label(P(200, -18), "2 mugs fill it", bold=True, size=13, color=ANS)
    for i in range(2): f.label(P(200, 40 + i * 80), "mug", size=12, bold=True)
    bottle(f, 340, 4, 4); f.label(P(370, -18), "4 glasses fill it", bold=True, size=13, color=ANS)
    for i in range(4): f.label(P(370, 16 + i * 40), "glass", size=12, bold=True)
    assert 2 * (1 / 2) == 1 and 4 * (1 / 4) == 1
    return f

# ---------------------------------------------------------------- the pan balance
def balance(f, cx, left, right, y=0, beam=220, label=None):
    """left/right: lists of (text, weight, fill). The heavier pan goes down; level only when equal."""
    wl, wr = sum(i[1] for i in left), sum(i[1] for i in right)
    tilt = 0 if wl == wr else (9 if wl > wr else -9)          # degrees; positive = left side down
    top = P(cx, y + 150)
    f.seg(P(cx, y), P(cx, y + 150), color="#e65100", w=5)
    f.seg(P(cx - 40, y), P(cx + 40, y), color="#e65100", w=5)
    a = math.radians(tilt)
    L = add(top, (-beam / 2 * math.cos(a), -beam / 2 * math.sin(a)))
    R = add(top, (beam / 2 * math.cos(a), beam / 2 * math.sin(a)))
    f.seg(L, R, color="#90a4ae", w=4); f.dot(top, color="#e65100")
    for end, items in ((L, left), (R, right)):
        pan_y = end[1] - 90
        f.seg(end, P(end[0] - 40, pan_y), color=INK, w=1); f.seg(end, P(end[0] + 40, pan_y), color=INK, w=1)
        f.poly([P(end[0] - 46, pan_y), P(end[0] + 46, pan_y), P(end[0] + 36, pan_y - 10), P(end[0] - 36, pan_y - 10)], fill="#cfd8dc")
        n = len(items); bw = min(64, 84 / max(n, 1) - 2)
        for i, (txt, wt, fill) in enumerate(items):
            bx = end[0] - n * (bw + 2) / 2 + i * (bw + 2)
            box(f, bx, pan_y, bw, 30 if wt >= 4 else 22, fill=fill)
            f.text(P(bx + bw / 2, pan_y + 12), txt, size=11 if len(txt) * 7 < bw else 9, bold=True)
    if label: f.label(P(cx, y - 20), label, bold=True, size=13)
    return wl, wr

SALT = ("1 kg", 4, WHITE)          # weights counted in quarter kilograms

@fig
def packets_q():
    f = Fig("packets_q")
    wl, wr = balance(f, 0, [("daal", 2, "#ffab91")] * 2, [SALT], label="2 daal packets and the salt packet")
    assert wl == wr
    wl, wr = balance(f, 380, [("tea", 1, "#f48fb1")] * 4, [SALT], label="4 tea packets and the salt packet")
    assert wl == wr
    return f

@fig
def heavier_down():
    f = Fig("heavier_down")
    wl, wr = balance(f, 0, [("books", 6, "#90caf9")], [("pencil box", 1, YELLOW)], label="the heavier pan goes down")
    assert wl > wr
    wl, wr = balance(f, 380, [("A", 2, GREEN)], [("B", 2, PINK)], label="equal weights: the beam is level")
    assert wl == wr
    return f

@fig
def erasers():
    f = Fig("erasers")
    wl, wr = balance(f, 0, [("pencil", 3, YELLOW)], [("e", 1, WHITE)] * 3, label="a pencil balances 3 erasers")
    assert wl == wr
    wl, wr = balance(f, 380, [("ball", 2, ORANGE)], [("e", 1, WHITE)] * 2, label="a ping-pong ball balances 2 erasers")
    assert wl == wr
    return f

# ---------------------------------------------------------------- tricky balls
@fig
def tricky_balls():
    f = Fig("tricky_balls")
    wl, wr = balance(f, 0, [("1", 2, GREY)], [("2", 2, GREY)], label="level: ball 3 is the heavy one")
    f.circle(P(-170, 14), 14, color=INK, w=2); f.text(P(-170, 14), "3", bold=True, size=13)
    assert wl == wr
    wl, wr = balance(f, 380, [("1", 3, GREY)], [("2", 2, GREY)], label="not level: the lower pan has the heavy ball")
    assert wl > wr
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
