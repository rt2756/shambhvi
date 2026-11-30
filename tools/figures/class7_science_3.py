"""Figures for class 7 science Ch 3, Electricity: Circuits and their Components.

Circuit diagrams are drawn from a loop description (`Loop`): components sit on the top or bottom side of a
rectangle, each with a direction relative to going round the loop clockwise. `glows()` works out from the
same description whether current flows (every switch closed, every lamp whole, all cells pushing the same
way, every LED pointing along the current), so a drawing and its answer can never disagree; each figure
asserts the result the notes give. Picture-style figures (cells, torch lamps, wires) use `wired()`: a lamp
glows only if its two different terminals are joined to the two different terminals of the cell."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, YELLOW, GLASS, METAL, CARD, GREEN = "#e53935", "#fff176", "#e3f2fd", "#cfd8dc", "#b0bec5", "#c5e1a5"
CURRENT = "#e65100"

# ------------------------------------------------------------------ circuit diagrams
class Loop:
    """A one-loop circuit. parts: list of (side, x, kind, opt) with side 'top' or 'bottom';
    kind: 'cell' (opt = cells, list of True if + faces clockwise-forward), 'lamp' (opt = broken?),
    'led' (opt = True if it points clockwise), 'switch' (opt = closed?)."""
    def __init__(self, W, H, parts, labels=None):
        self.W, self.H, self.parts, self.labels = W, H, parts, labels or {}

    def glows(self):
        cells = [c for side, x, k, o in self.parts if k == "cell" for c in o]
        if not cells or any(k == "switch" and not o for _, _, k, o in self.parts): return False
        if any(k == "lamp" and o for _, _, k, o in self.parts): return False          # broken filament
        if len(set(cells)) > 1: return False                                           # cells push against each other
        clockwise = cells[0]
        return all(o == clockwise for _, _, k, o in self.parts if k == "led")

SPAN = {"lamp": 16, "led": 14, "switch": 20}
def span(kind, opt): return 8 * len(opt) if kind == "cell" else SPAN[kind]

def draw_loop(f, L, ox=0, oy=0, lit=False, arrows=False):
    W, H = L.W, L.H
    for side, y, d in (("top", H, 1), ("bottom", 0, -1)):
        items = sorted([(x, k, o) for s, x, k, o in L.parts if s == side])
        stops = [0] + [v for x, k, o in items for v in (x - span(k, o), x + span(k, o))] + [W]
        for a, b in zip(stops[::2], stops[1::2]): f.seg(P(ox + a, oy + y), P(ox + b, oy + y))
        for x, k, o in items: component(f, P(ox + x, oy + y), k, o, d, lit)
    f.seg(P(ox, oy), P(ox, oy + H)); f.seg(P(ox + W, oy), P(ox + W, oy + H))
    for (side, x, k, o) in L.parts:
        lab = L.labels.get(x)
        if lab: f.label(P(ox + x, oy + (H + 30 if side == "top" else -26)), lab, size=13, bold=True)
    if arrows:
        cw = [c for s, x, k, o in L.parts if k == "cell" for c in o][0]
        for p, a in ((P(ox + W / 2 + 60, oy + H), 0), (P(ox + W, oy + H / 2), 270), (P(ox + W / 2 - 60, oy), 180), (P(ox, oy + H / 2), 90)):
            a = a if cw else (a + 180) % 360
            for s in (1, -1): f.seg(along(p, a + 180 + 28 * s, 10), p, color=CURRENT, w=2.4)

def component(f, c, kind, opt, d, lit):
    x, y = c
    if kind == "cell":
        n = len(opt); x0 = x - (n - 1) * 8 * d / 2 * 1.0
        for i, fwd in enumerate(opt):
            cx = x - d * 8 * (n - 1) / 2 + d * 8 * i * 1.0
            plus_x, minus_x = (cx + d * 3, cx - d * 3) if fwd else (cx - d * 3, cx + d * 3)
            f.seg(P(plus_x, y - 15), P(plus_x, y + 15), w=2.2)
            f.seg(P(minus_x, y - 8), P(minus_x, y + 8), w=4)
            if i < n - 1: f.seg(P(cx + d * 3, y), P(cx + d * 5, y))
    elif kind == "lamp":
        f.poly([along(c, 15 * k, 14) for k in range(24)], fill=YELLOW if lit else "#ffffff")
        f.seg(along(c, 45, 14), along(c, 225, 14), w=1.8); f.seg(along(c, 135, 14), along(c, 315, 14), w=1.8)
        if opt: f.text(P(x, y + 24), "broken", size=10, color=RED)
    elif kind == "led":
        s = d * (1 if opt else -1)                      # +1: triangle points to +x
        f.poly([P(x - s * 12, y + 11), P(x - s * 12, y - 11), P(x + s * 10, y)], fill=YELLOW if lit else "#ffffff")
        f.seg(P(x + s * 10, y - 12), P(x + s * 10, y + 12), w=2.4)
        f.seg(P(x - 14, y), P(x + 14, y), w=2.2)
        for dx in (-4, 4):
            a, b = P(x + dx, y + 14), P(x + dx + 8, y + 26)
            f.seg(a, b, w=1.6); [f.seg(along(b, dirto(a, b) + 180 + 30 * t, 6), b, w=1.6) for t in (1, -1)]
    elif kind == "switch":
        a, b = P(x - 14, y), P(x + 14, y)
        f.circle(a, 3, color=INK, w=1.6); f.circle(b, 3, color=INK, w=1.6)
        f.seg(P(x - 20, y), P(x - 17, y)); f.seg(P(x + 17, y), P(x + 20, y))
        f.seg(a, b if opt else P(x + 10, y + 13), w=2.2)

# ------------------------------------------------------------------ picture-style parts
def p_cell(f, c, vertical=True, flip=False):
    """A torch cell; returns its (+, -) terminal points. vertical: + on top unless flip."""
    x, y = c
    if vertical:
        s = -1 if flip else 1
        f.poly([P(x - 12, y - 38), P(x + 12, y - 38), P(x + 12, y + 38), P(x - 12, y + 38)], fill=RED)
        f.poly([P(x - 5, y + s * 38), P(x + 5, y + s * 38), P(x + 5, y + s * 44), P(x - 5, y + s * 44)], fill=METAL)
        f.text(P(x, y + s * 26), "+", size=14, bold=True, color="#ffffff"); f.text(P(x, y - s * 26), "−", size=14, bold=True, color="#ffffff")
        return P(x, y + s * 44), P(x, y - s * 38)
    s = -1 if flip else 1                               # + on the right unless flip
    f.poly([P(x - 38, y - 12), P(x + 38, y - 12), P(x + 38, y + 12), P(x - 38, y + 12)], fill=RED)
    f.poly([P(x + s * 38, y - 5), P(x + s * 44, y - 5), P(x + s * 44, y + 5), P(x + s * 38, y + 5)], fill=METAL)
    f.text(P(x + s * 26, y), "+", size=14, bold=True, color="#ffffff"); f.text(P(x - s * 26, y), "−", size=14, bold=True, color="#ffffff")
    return P(x + s * 44, y), P(x - s * 38, y)

def p_lamp(f, c, lit=False):
    """A torch lamp standing on its base; returns (case terminal, tip terminal)."""
    x, y = c
    f.poly([along(P(x, y + 22), 15 * k, 15) for k in range(24)], fill=YELLOW if lit else GLASS)
    f.seg(P(x - 4, y + 9), P(x - 3, y + 24), w=1); f.seg(P(x + 4, y + 9), P(x + 3, y + 24), w=1)
    f.poly([P(x - 3, y + 24), P(x, y + 28), P(x + 3, y + 24)], fill=GLASS, color=INK)
    f.poly([P(x - 9, y - 8), P(x + 9, y - 8), P(x + 9, y + 8), P(x - 9, y + 8)], fill=METAL)
    f.poly([P(x - 4, y - 8), P(x + 4, y - 8), P(x + 2, y - 13), P(x - 2, y - 13)], fill="#90a4ae")
    return P(x + 9, y), P(x, y - 13)

def wire(f, pts, color="#37474f"):
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color=color, w=2.4)

def wired(links, plus, minus, case, tip):
    """Does the lamp glow? links: list of (end, end) joined by a wire or a conducting object (None = loose end).
    Ends joined through a chain count as connected; the lamp glows when its two terminals are connected to the
    two different terminals of the cell (and the cell is not simply short-circuited by wire)."""
    parent = {}
    def root(p):
        parent.setdefault(p, p)
        while parent[p] != p: p = parent[p]
        return p
    for a, b in links:
        if a is not None and b is not None: parent[root(a)] = root(b)
    rp, rm, rc, rt = root(plus), root(minus), root(case), root(tip)
    return rp != rm and {rc, rt} == {rp, rm}


# ------------------------------------------------------------------ teaching figures
# (what the + wire goes to, what the - wire goes to); None = a loose end, "both" = two wires from +
ARRANGE = [("case", "tip"), ("case", "case"), ("case", None), ("both", None), ("tip", "tip"), ("tip", "case")]
GLOW = [True, False, False, False, False, True]

def routes(ox, oy):
    """Hand-placed wire paths (cell at ox, oy; lamp at ox + 110, oy + 10) so no two wires overlap."""
    P_ = lambda x, y: P(ox + x, oy + y)
    return {
        ("+", "case"): [P_(-4, 44), P_(-4, 62), P_(150, 62), P_(150, 13), P_(119, 13)],
        ("+", "tip"): [P_(4, 44), P_(4, 52), P_(64, 52), P_(64, -13), P_(110, -13)],
        ("-", "tip"): [P_(0, -38), P_(0, -56), P_(110, -56), P_(110, -13)],
        ("-", "case"): [P_(0, -38), P_(0, -56), P_(166, -56), P_(166, 5), P_(119, 5)],
        ("-", None): [P_(0, -38), P_(0, -56), P_(70, -56)],
    }

@fig
def arrangements():
    f = Fig("arrangements")
    for i, (to_plus, to_minus) in enumerate(ARRANGE):
        ox, oy = (i % 3) * 230, -(i // 3) * 200
        p_cell(f, P(ox, oy)); p_lamp(f, P(ox + 110, oy + 10), lit=GLOW[i])
        R = routes(ox, oy)
        wires = [("+", "case"), ("+", "tip")] if to_plus == "both" else [("+", to_plus)]
        wires.append(("-", to_minus))
        for w in wires:
            wire(f, R[w])
            if w[1] is None: f.dot(R[w][-1])
        links = [w for w in wires if w[1] is not None]
        assert wired(links, "+", "-", "case", "tip") == GLOW[i], i
        f.label(P(ox + 70, oy - 82), f"({i + 1}) " + ("glows" if GLOW[i] else "does not glow"), size=12, bold=True,
                color=INK if GLOW[i] else RED)
    return f

@fig
def current_path():
    f = Fig("current_path")
    L = Loop(220, 120, [("top", 110, "lamp", False), ("bottom", 110, "cell", [True])], labels={})
    assert L.glows()
    draw_loop(f, L, lit=True, arrows=True)
    f.label(P(110, -30), "cell: long line = +, short line = −", size=12)
    f.label(P(110, 160), "current flows from + round the circuit back to −", size=12, color=CURRENT, bold=True)
    return f

@fig
def symbols():
    f = Fig("symbols")
    rows = [("electric cell", "cell", [True]), ("battery (two cells)", "cell", [True, True]), ("electric lamp", "lamp", False),
            ("LED", "led", True), ("switch ON (closed)", "switch", True), ("switch OFF (open)", "switch", False), ("wire", None, None)]
    for i, (name, kind, opt) in enumerate(rows):
        y = -i * 50
        f.label(P(0, y), name, anchor="start", size=13, bold=True)
        if kind: f.seg(P(210, y), P(240, y)); f.seg(P(300, y), P(330, y)); component(f, P(270, y), kind, opt, 1, False)
        else: f.seg(P(210, y), P(330, y))
    f.text(P(256, 22), "−", size=13, bold=True); f.text(P(282, 22), "+", size=13, bold=True)
    return f

@fig
def diagrams():
    f = Fig("diagrams")
    A = Loop(200, 110, [("top", 100, "lamp", False), ("bottom", 60, "cell", [True]), ("bottom", 140, "switch", True)])
    B = Loop(200, 110, [("top", 100, "led", True), ("bottom", 60, "cell", [True, True]), ("bottom", 140, "switch", True)])
    assert A.glows() and B.glows()
    draw_loop(f, A, lit=True); draw_loop(f, B, ox=280, lit=True)
    f.label(P(100, -40), "(a) cell, lamp and switch", size=12, bold=True); f.label(P(380, -40), "(b) battery, LED and switch", size=12, bold=True)
    return f

@fig
def led_polarity():
    f = Fig("led_polarity")
    good = Loop(200, 110, [("top", 100, "led", True), ("bottom", 100, "cell", [True, True])])
    bad = Loop(200, 110, [("top", 100, "led", False), ("bottom", 100, "cell", [True, True])])
    assert good.glows() and not bad.glows()
    draw_loop(f, good, lit=True, arrows=True); draw_loop(f, bad, ox=280)
    f.label(P(100, -40), "LED points along the current: glows", size=12, bold=True)
    f.label(P(380, -40), "LED turned round: does not glow", size=12, bold=True, color=RED)
    return f

def pin_switch(f, ox, closed):
    f.poly([P(ox, 0), P(ox + 150, 0), P(ox + 150, 90), P(ox, 90)], fill=CARD)
    a, b = P(ox + 35, 45), P(ox + 115, 45)
    for p in (a, b): f.poly([along(p, 30 * k, 7) for k in range(12)], fill="#ffb300")
    end = P(ox + 108, 45) if closed else P(ox + 95, 80)
    f.seg(a, end, color="#78909c", w=5); f.seg(a, end, color="#eceff1", w=2)
    f.seg(P(ox - 30, 45), a, color="#37474f", w=2.4); f.seg(b, P(ox + 180, 45), color="#37474f", w=2.4)
    f.label(P(ox + 75, -20), "ON: pin touches both drawing pins" if closed else "OFF: gap, circuit open", size=12, bold=True,
            color=INK if closed else RED)

@fig
def safety_pin_switch():
    f = Fig("safety_pin_switch")
    pin_switch(f, 0, False); pin_switch(f, 260, True)
    return f

@fig
def tester():
    f = Fig("tester")
    plus, minus = p_cell(f, P(0, 0))
    case, tip = p_lamp(f, P(110, 50), lit=True)
    wire(f, [plus, P(0, 60), P(150, 60), P(150, 50), case])
    a = P(200, -20); b = P(300, -20)
    wire(f, [tip, P(110, 20), P(200, 20), a]); wire(f, [minus, P(0, -60), P(300, -60), b])
    f.poly([P(200, -26), P(300, -26), P(300, -14), P(200, -14)], fill="#b0bec5")
    f.label(P(250, -42), "a metal key between the free ends", size=11)
    f.dot(a); f.dot(b)
    assert wired([(plus, case), (tip, a), (a, b), (b, minus)], plus, minus, case, tip)            # the key closes the loop
    assert not wired([(plus, case), (tip, a), (b, minus)], plus, minus, case, tip)              # an insulator: gap stays open
    f.label(P(130, -90), "the key completes the circuit, so the lamp glows", size=12, bold=True)
    return f

# ------------------------------------------------------------------ exercise figures
@fig
def q2_gap():
    f = Fig("q2_gap")
    plus, minus = p_cell(f, P(0, 0))
    case, tip = p_lamp(f, P(110, 50))
    wire(f, [plus, P(0, 60), P(150, 60), P(150, 50), case])
    A, B = P(220, 10), P(220, -40)
    wire(f, [tip, P(110, 10), A]); wire(f, [minus, P(0, -40), B])
    f.dot(A); f.dot(B); f.label(P(236, 10), "A", size=14, bold=True); f.label(P(236, -40), "B", size=14, bold=True)
    return f

@fig
def q3_series():
    f = Fig("q3_series")
    L = Loop(240, 100, [("top", 80, "lamp", False), ("top", 160, "lamp", True), ("bottom", 120, "cell", [True, True])])
    assert not L.glows()
    draw_loop(f, L)
    return f

Q6 = lambda s1, s2: Loop(300, 110, [("top", 60, "lamp", False), ("top", 150, "switch", s2), ("top", 240, "lamp", False),
                                    ("bottom", 220, "cell", [True, True]), ("bottom", 90, "switch", s1)],
                         labels={60: "L1", 150: "S2", 240: "L2", 90: "S1"})
@fig
def q6_switches():
    f = Fig("q6_switches")
    draw_loop(f, Q6(False, False))
    for s1, s2, both in ((False, True, False), (True, False, False), (True, True, True), (False, False, False)):
        assert Q6(s1, s2).glows() == both
    return f

Q8 = [Loop(180, 100, [("top", 90, "lamp", False), ("bottom", 50, "cell", [True]), ("bottom", 130, "switch", True)]),
      Loop(180, 100, [("top", 90, "lamp", False), ("bottom", 50, "cell", [False]), ("bottom", 130, "switch", True)]),
      Loop(180, 100, [("top", 90, "led", True), ("bottom", 50, "cell", [False, False]), ("bottom", 130, "switch", True)]),
      Loop(180, 100, [("top", 90, "led", True), ("bottom", 50, "cell", [True, True]), ("bottom", 130, "switch", True)])]
Q8_GLOW = [True, True, False, True]

@fig
def q8_four():
    f = Fig("q8_four")
    for i, L in enumerate(Q8):
        assert L.glows() == Q8_GLOW[i], i
        ox, oy = (i % 2) * 250, -(i // 2) * 180
        draw_loop(f, L, ox, oy)
        f.label(P(ox + 90, oy - 34), f"({'abcd'[i]})", size=13, bold=True)
    return f

@fig
def q5_torch():
    f = Fig("q5_torch")
    L = Loop(220, 110, [("top", 110, "lamp", False), ("bottom", 60, "cell", [True, True]), ("bottom", 160, "switch", True)])
    assert L.glows()
    draw_loop(f, L, lit=True)
    f.label(P(60, -30), "battery (two cells)", size=11); f.label(P(160, -30), "switch", size=11); f.label(P(110, 140), "lamp", size=11)
    return f

def p_led(f, c, lit=False):
    """LED on its side, legs to the left: returns (+ long leg end, − short leg end)."""
    x, y = c
    f.poly([P(x, y - 9), P(x + 14, y - 9), P(x + 20, y), P(x + 14, y + 9), P(x, y + 9)], fill=YELLOW if lit else "#f0f4c3")
    plus_end, minus_end = P(x - 40, y - 4), P(x - 26, y + 4)
    f.seg(P(x, y - 4), plus_end, color="#8d6e63", w=1.4); f.seg(P(x, y + 4), minus_end, color="#8d6e63", w=1.4)
    f.text(P(x - 46, y - 14), "+", size=12, bold=True); f.text(P(x - 30, y + 16), "−", size=12, bold=True)
    return plus_end, minus_end

def series_ok(top_flip, bottom_flip, joins):
    """Two cells joined by one wire: they work together only if the wire joins + of one to − of the other."""
    t_plus, b_plus = not top_flip, not bottom_flip
    return joins in (("top-", "bottom+"), ("top+", "bottom-"))

@fig
def q11_tanya():
    f = Fig("q11_tanya")
    tp, tm = p_cell(f, P(0, 40), vertical=False); bp, bm = p_cell(f, P(0, -10), vertical=False)
    wire(f, [tm, P(-60, 40), P(-60, -10), bm], color="#212121")
    lp, lm = p_led(f, P(200, 15))
    wire(f, [tp, P(90, 40), lm], color="#7cb342"); wire(f, [bp, P(90, -10), lp], color="#fbc02d")
    assert not series_ok(False, False, ("top-", "bottom-"))
    return f

@fig
def q11_fixed():
    f = Fig("q11_fixed")
    tp, tm = p_cell(f, P(0, 40), vertical=False); bp, bm = p_cell(f, P(0, -10), vertical=False, flip=True)
    lp, lm = p_led(f, P(200, 15), lit=True)
    wire(f, [tm, P(-60, 40), P(-60, -10), bp], color="#212121")
    wire(f, [tp, P(90, 40), lp], color="#7cb342"); wire(f, [bm, P(90, -10), lm], color="#fbc02d")
    assert series_ok(False, True, ("top-", "bottom+"))
    f.label(P(60, -44), "bottom cell turned round: − of the top cell joined to + of the bottom cell", size=11)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
