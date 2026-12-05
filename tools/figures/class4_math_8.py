"""Figures for class 4 maths Ch 8, Weigh It, Pour It (kilograms and grams, litres and millilitres, the pan
balance, packing 1 kg or 1 litre into smaller packets). Every picture checks its own numbers:
- every weight is kept in grams and every amount of liquid in millilitres;
- the pan balance tilts only by comparing the grams on its two pans (level only when they are equal), so a
  picture can never show a wrong balance; the question pictures are drawn level on purpose (no tilt shown);
- a split bar asserts that (number of parts) x (size of a part) = the whole before it is drawn;
- the milk cans are drawn with the same width, so their heights are in the same ratio as what they hold."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WATER, KG = "#b3e5fc", "#cfd8dc"
SOAP, CHOC, HALDI, TEA, SALT, DAAL = "#ff8a65", "#9575cd", "#fff176", "#c5e1a5", WHITE, "#ffcc80"

# ================================================================ the pan balance
def balance(f, cx, left, right, y=0, label=None, show_tilt=True, beam=300):
    """left/right: lists of (text, grams, fill). The heavier pan goes down; level only when equal.
    With show_tilt=False the beam is drawn level whatever the weights (for a question picture)."""
    wl, wr = sum(i[1] for i in left), sum(i[1] for i in right)
    tilt = 0 if (wl == wr or not show_tilt) else (8 if wl > wr else -8)      # degrees; positive = left side down
    top = P(cx, y + 170)
    f.seg(P(cx, y), top, color="#455a64", w=6)
    f.poly([P(cx - 50, y), P(cx + 50, y), P(cx + 40, y + 12), P(cx - 40, y + 12)], fill="#78909c")
    a = math.radians(tilt)
    L = add(top, (-beam / 2 * math.cos(a), -beam / 2 * math.sin(a)))
    R = add(top, (beam / 2 * math.cos(a), beam / 2 * math.sin(a)))
    f.seg(L, R, color="#90a4ae", w=5); f.dot(top, color="#455a64")
    for end, items in ((L, left), (R, right)):
        pan_y = end[1] - 80
        f.seg(end, P(end[0] - 66, pan_y), color=INK, w=1); f.seg(end, P(end[0] + 66, pan_y), color=INK, w=1)
        f.poly([P(end[0] - 74, pan_y), P(end[0] + 74, pan_y), P(end[0] + 62, pan_y - 12), P(end[0] - 62, pan_y - 12)], fill="#b0bec5")
        n = len(items); per_row = 1 if n == 1 else (2 if n <= 4 else (3 if n <= 9 else 5))
        bw = 128 / per_row - 3; bh = 24 if per_row < 5 else 20
        for i, (txt, g, fill) in enumerate(items):
            r, c = divmod(i, per_row)
            in_row = min(per_row, n - r * per_row)
            bx = end[0] - in_row * (bw + 3) / 2 + c * (bw + 3)
            by = pan_y + r * (bh + 2)
            box(f, bx, by, bw, bh, fill=fill)
            f.text(P(bx + bw / 2, by + bh / 2 - 4), txt, size=11 if per_row < 5 else 9, bold=True)
    if label: f.label(P(cx, y - 22), label, bold=True, size=13)
    return wl, wr

def arrow_note(f, cx, y, wl, wr):
    """Say in words which pan goes down (from the weights)."""
    s = "level" if wl == wr else ("left pan goes down" if wl > wr else "right pan goes down")
    f.label(P(cx, y - 42), s, bold=True, size=13, color=ANS)

# ================================================================ split bars: a whole cut into equal packets
def split_bar(f, y, whole, part, unit, fill, title=None, W=500, H=34, show=True):
    n, rest = divmod(whole, part)
    assert rest == 0 and n * part == whole, (whole, part)
    for k in range(n):
        box(f, k * W / n, y, W / n, H, fill=fill)
        if show and W / n >= 44: f.text(P((k + 0.5) * W / n, y + H / 2 - 4), f"{part} {unit}", size=11, bold=True)
    if title: f.label(P(W + 12, y + H / 2 - 4), title, anchor="start", bold=True, size=13)
    return n

def kg_text(g): return f"{g // 1000} kg" if g % 1000 == 0 else f"{g} g"
def l_text(ml): return f"{ml // 1000} l" if ml % 1000 == 0 else f"{ml} ml"

def bars(name, whole, parts, unit, fill, head):
    f = Fig(name)
    box(f, 0, 0, 500, 34, fill=fill); f.text(P(250, 13), head, size=13, bold=True)
    f.label(P(512, 13), "the whole", anchor="start", bold=True, size=13)
    for k, p in enumerate(parts):
        n = whole // p
        split_bar(f, -(k + 1) * 50, whole, p, unit, fill, title=f"{n} × {p} {unit}")
    return f

# ================================================================ pictures
@fig
def pumpkin():
    f = Fig("pumpkin")
    PUMPKIN, HALF, BEANS = 1000, 500, 500
    assert 2 * HALF == PUMPKIN
    wl, wr = balance(f, 0, [("pumpkin", PUMPKIN, ORANGE)], [("1 kg", 1000, KG)], label="1. whole pumpkin and a 1 kg weight")
    assert wl == wr
    wl, wr = balance(f, 480, [("half", HALF, ORANGE)], [("half", HALF, ORANGE)], label="2. the two halves")
    assert wl == wr
    wl, wr = balance(f, 240, [("half", HALF, ORANGE)], [("beans", BEANS, GREEN)], y=-290, label="3. one half and some beans")
    assert wl == wr
    return f

@fig
def kg_parts(): return bars("kg_parts", 1000, [500, 250, 100], "g", DAAL, "1 kg = 1000 g")

@fig
def daal():
    f = Fig("daal")
    wl, wr = balance(f, 0, [("500 g", 500, DAAL)], [("250 g", 250, DAAL)] * 2, label="one 500 g packet balances two 250 g packets")
    assert wl == wr
    return f

TILTS = {   # (left pan items, count, grams each) against a 1 kg salt packet
    "a": ("soap", 6, 200, SOAP),
    "b": ("choc", 8, 100, CHOC),
    "c": ("haldi", 5, 50, HALDI),
    "d": ("tea", 4, 250, TEA),
}
TILT_RESULT = {k: (n * g > 1000) - (n * g < 1000) for k, (_, n, g, _) in TILTS.items()}
assert TILT_RESULT == {"a": 1, "b": -1, "c": -1, "d": 0}     # left down, right down, right down, level

def tilt_fig(name, show):
    f = Fig(name)
    for k, (lab, (nm, n, g, col)) in enumerate(TILTS.items()):
        cx, y = (k % 2) * 480, -(k // 2) * 290
        wl, wr = balance(f, cx, [(f"{g} g", g, col)] * n, [("salt 1 kg", 1000, SALT)], y=y, show_tilt=show,
                         label=f"({lab}) {n} {nm} packets of {g} g")
        if show: arrow_note(f, cx, y, wl, wr)
    return f

@fig
def tilt_q(): return tilt_fig("tilt_q", False)
@fig
def tilt_ans(): return tilt_fig("tilt_ans", True)

ERASER = 10
@fig
def erasers():
    f = Fig("erasers")
    for k, (thing, g, col) in enumerate((("haldi", 50, HALDI), ("soap", 100, SOAP))):
        n = g // ERASER; assert n * ERASER == g
        wl, wr = balance(f, k * 480, [(f"{thing} {g} g", g, col)], [("10 g", ERASER, WHITE)] * n,
                         label=f"{thing} {g} g = {n} erasers of 10 g")
        assert wl == wr
    return f

@fig
def kaju_boxes(): return bars("kaju_boxes", 1000, [500, 250, 100, 50], "g", "#fff8e1", "1 kg kaju katli = 1000 g")

@fig
def litre_parts(): return bars("litre_parts", 1000, [500, 250, 100], "ml", WATER, "1 litre = 1000 ml")

@fig
def ml_count():
    f = Fig("ml_count")
    for k, (whole, part) in enumerate(((500, 250), (750, 250), (500, 100), (800, 100))):
        W = 500 * whole / 1000
        n = split_bar(f, -k * 50, whole, part, "ml", WATER, W=W, title=None)
        f.label(P(W + 12, -k * 50 + 13), f"{l_text(whole) if whole != 500 else '1/2 l = 500 ml'}: {n} × {part} ml", anchor="start", bold=True, size=13)
    return f

@fig
def dosing():
    f = Fig("dosing")
    for k, whole in enumerate((100, 250, 500, 1000)):
        W = 500 * whole / 1000
        n = split_bar(f, -k * 50, whole, 10, "ml", WATER, W=W, show=False)
        f.label(P(W + 12, -k * 50 + 13), f"{l_text(whole)} = {n} cups of 10 ml", anchor="start", bold=True, size=13)
    return f

@fig
def oil_bottles(): return bars("oil_bottles", 1000, [500, 200, 100, 50], "ml", "#ffe082", "1 litre of perfumed oil = 1000 ml")

CANS = [50, 100, 200, 500, 1000]
@fig
def milk_cans():
    f = Fig("milk_cans")
    x = 0
    for ml in CANS:
        h = ml * 0.16                    # same width, so height is in step with how much each holds
        box(f, x, 0, 44, h, fill="#eceff1"); f.seg(P(x + 44, h * 0.8), P(x + 66, h * 0.9 + 6), w=3)
        f.label(P(x + 22, -18), l_text(ml) if ml < 1000 else "1000 ml", bold=True, size=12)
        x += 100
    assert CANS[-1] == 2 * CANS[3] == 10 * CANS[1] == 20 * CANS[0]
    return f

KG_BAGS = {"a": 10, "b": 20, "c": 50, "d": 25}
@fig
def kg_bags():
    f = Fig("kg_bags")
    for k, (lab, kg) in enumerate(KG_BAGS.items()):
        y = -k * 50
        per = 500 / 50
        for j in range(kg):
            box(f, j * per, y, per, 30, fill=DAAL)
        f.label(P(kg * per + 12, y + 11), f"({lab}) {kg} kg = {kg} packets of 1 kg", anchor="start", bold=True, size=13)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
