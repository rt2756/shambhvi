"""Figures for class 8 science Ch 8, Elements, Compounds, and Mixtures. Particle boxes are built from a list of
particle kinds and the picture's caption is decided by `classify()` (one kind of atom = element, one kind of
molecule with two or more kinds of atom = compound, more than one kind of particle = mixture). The electrolysis
picture asserts twice as much hydrogen as oxygen (water is H:O = 2:1); the iron + sulfur picture asserts
5.6 g : 3.2 g = 7 : 4, the mass ratio in which they combine to iron sulfide."""
import os, sys, math, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

COL = {"H": "#ffffff", "O": "#e53935", "C": "#424242", "Fe": "#78909c", "S": "#fdd835", "N": "#1e88e5", "Na": "#ab47bc", "Cl": "#66bb6a"}
R = {"H": 6, "O": 8, "C": 8, "Fe": 8, "S": 8, "N": 8, "Na": 8, "Cl": 9}
WATER = "#bbdefb"; GREY = "#90a4ae"; RED = "#e53935"; BLUE = "#1e88e5"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def rect(f, x0, y0, x1, y1, fill="#ffffff", color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)

def atom(f, c, el):
    r = R[el]
    f.poly([along(c, 30 * k, r) for k in range(12)], fill=COL[el], color=INK)

def molecule(f, c, parts, ang=0):
    """parts: list of element symbols; drawn in a short chain/bend with touching atoms."""
    if len(parts) == 1:
        atom(f, c, parts[0]); return
    if parts == ["H", "O", "H"]:
        atom(f, c, "O"); atom(f, along(c, ang + 140, 11), "H"); atom(f, along(c, ang + 40, 11), "H"); return
    if parts == ["O", "C", "O"]:
        atom(f, c, "C"); atom(f, along(c, ang, 15), "O"); atom(f, along(c, ang + 180, 15), "O"); return
    n = len(parts); step = 13
    for i, el in enumerate(parts):
        atom(f, along(c, ang, (i - (n - 1) / 2) * step), el)

def classify(kinds):
    kinds = [tuple(k) for k in kinds]
    if len(set(kinds)) > 1: return "mixture"
    k = kinds[0]
    return "element" if len(set(k)) == 1 else "compound"

def box(f, ox, oy, kinds, n_each, title, seed=1, w=120, h=110):
    rect(f, ox, oy, ox + w, oy + h)
    rnd = random.Random(seed)
    cells = [(i, j) for i in range(4) for j in range(4)]; rnd.shuffle(cells)
    placed = []
    for kind, n in zip(kinds, n_each):
        for _ in range(n):
            i, j = cells.pop()
            c = P(ox + 16 + i * (w - 32) / 3 + rnd.uniform(-4, 4), oy + 16 + j * (h - 32) / 3 + rnd.uniform(-4, 4))
            molecule(f, c, list(kind), rnd.uniform(0, 180)); placed.append(kind)
    cls = classify(kinds)
    f.label(P(ox + w / 2, oy - 16), title, size=11, bold=True)
    f.label(P(ox + w / 2, oy - 32), cls, size=11, color=BLUE)
    return cls

@fig
def particle_kinds():
    f = Fig("particle_kinds")
    out = [box(f, 0, 0, [("O", "O")], [6], "oxygen", 1),
           box(f, 170, 0, [("H", "O", "H")], [7], "water", 2),
           box(f, 340, 0, [("O", "O"), ("N", "N"), ("O", "C", "O")], [3, 6, 1], "air", 3),
           box(f, 510, 0, [("Fe",)], [16], "iron", 4)]
    assert out == ["element", "compound", "mixture", "element"]
    return f

@fig
def molecules():
    """Fig 8.10 / 8.11 idea: a hydrogen molecule (H-H), an oxygen molecule (O-O) and a water molecule (H-O-H)."""
    f = Fig("molecules")
    molecule(f, P(0, 0), ["H", "H"]); f.label(P(0, -24), "hydrogen molecule: 2 H", size=11)
    molecule(f, P(180, 0), ["O", "O"]); f.label(P(180, -24), "oxygen molecule: 2 O", size=11)
    molecule(f, P(360, 0), ["H", "O", "H"]); f.label(P(360, -24), "water molecule: 2 H + 1 O", size=11)
    for x, el in ((470, "H"), (530, "O")):
        atom(f, P(x, 0), el); f.label(P(x + 14, 0), {"H": "hydrogen", "O": "oxygen"}[el], anchor="start", size=10)
    assert classify([("H", "H")]) == "element" and classify([("H", "O", "H")]) == "compound"
    return f

@fig
def uniform_nonuniform():
    """Sprout salad (pieces visible: non-uniform) and sugar water (looks the same everywhere: uniform)."""
    f = Fig("uniform_nonuniform")
    f.carc(P(0, 60), 70, 180, 360, color=INK, w=2.5); f.seg(P(-70, 60), P(70, 60), color=INK, w=2)
    rnd = random.Random(5)
    cols = ["#8bc34a", "#d7a86e", "#e53935", "#fff59d"]
    for k in range(26):
        a = rnd.uniform(200, 340); r = rnd.uniform(10, 55)
        c = along(P(0, 60), a, r)
        f.poly([along(c, 60 * t, 5) for t in range(6)], fill=cols[k % 4], color=INK)
    f.label(P(0, -30), "sprout salad: non-uniform", size=12, bold=True)
    f.label(P(0, -46), "you can see each part", size=10)
    rect(f, 160, -10, 240, 80, fill=WATER, color=WATER)
    f.seg(P(160, -10), P(160, 95)); f.seg(P(240, -10), P(240, 95)); f.seg(P(160, -10), P(240, -10))
    f.label(P(200, -30), "sugar in water: uniform", size=12, bold=True)
    f.label(P(200, -46), "same everywhere", size=10)
    return f

@fig
def lime_water():
    """Clear lime water left open turns milky: carbon dioxide from the air forms calcium carbonate."""
    f = Fig("lime_water")
    for i, (lab, fill) in enumerate([("at the start: clear", "#e3f2fd"), ("a few hours later: milky", "#eceff1")]):
        ox = i * 220
        f.poly([P(ox - 70, 0), P(ox + 70, 0), P(ox + 76, 22), P(ox - 76, 22)], fill=fill)
        if i:
            rnd = random.Random(1)
            for k in range(40): f.dot(P(ox + rnd.uniform(-66, 66), rnd.uniform(3, 19)), color="#ffffff")
            for x in (-40, 0, 40): arrow(f, P(ox + x, 70), P(ox + x, 30), color=GREY, w=1.6)
            f.label(P(ox, 82), "carbon dioxide from the air", size=10)
        f.label(P(ox, -16), lab, size=12, bold=True)
    return f

@fig
def electrolysis():
    """Activity 8.3 idea: water with a little acid, a 9 V battery; gas collects in two upturned tubes,
    twice as much at the negative terminal (hydrogen) as at the positive (oxygen)."""
    f = Fig("electrolysis")
    rect(f, -120, 0, 120, 150, fill=WATER, color=WATER)
    f.seg(P(-120, 0), P(-120, 170)); f.seg(P(120, 0), P(120, 170)); f.seg(P(-120, 0), P(120, 0))
    rect(f, -40, 8, 40, 45, fill="#455a64")
    f.label(P(0, 26), "9 V battery", size=10, color="#ffffff")
    gas = {"H": 60, "O": 30}
    assert Fr(gas["H"], gas["O"]) == 2
    for x, el, sign in ((-22, "H", "−"), (22, "O", "+")):
        top = 45 + 110
        rect(f, x - 13, 45, x + 13, top, fill=WATER)
        rect(f, x - 13, top - gas[el], x + 13, top, fill="#fffde7")
        f.label(P(x, 52), sign, size=12, bold=True)
        rnd = random.Random(len(el) + x)
        for k in range(4): f.circle(P(x + rnd.uniform(-6, 6), 60 + k * 14), 2.5, color=GREY, w=1)
    f.label(P(-60, 190), "hydrogen (2 parts)", anchor="end", size=11); f.seg(P(-58, 186), P(-26, 140), color=GREY, w=1)
    f.label(P(60, 190), "oxygen (1 part)", anchor="start", size=11); f.seg(P(58, 186), P(26, 145), color=GREY, w=1)
    return f

@fig
def gas_tests():
    """Fig 8.9 idea: a lit candle at the mouth of the hydrogen tube makes a 'pop'; at the oxygen tube it burns brighter."""
    f = Fig("gas_tests")
    for i, (gas, result) in enumerate([("hydrogen", "pop!"), ("oxygen", "burns brighter")]):
        ox = i * 220
        rect(f, ox - 12, 0, ox + 12, 90, fill="#ffffff"); f.carc(P(ox, 0), 12, 180, 360, color=INK, w=2)
        cx = ox + 34
        f.poly([P(cx - 4, 40), P(cx + 4, 40), P(cx + 4, 88), P(cx - 4, 88)], fill="#fff8e1")
        r = 10 if gas == "hydrogen" else 18
        f.poly([P(cx, 92 + 2 * r), P(cx + r * 0.45, 92 + r), P(cx, 90), P(cx - r * 0.45, 92 + r)], fill="#ffb300", color="#ff6f00")
        f.label(P(cx + 18, 112), result, anchor="start", size=12, bold=True, color=RED)
        f.label(P(ox, -24), f"{gas} test", size=12, bold=True)
    return f

@fig
def heating_sugar():
    """Activity 8.4: sugar heated in a tube turns brown, then black (carbon); water droplets collect near the mouth."""
    f = Fig("heating_sugar")
    for i, (lab, fill) in enumerate([("(a) sugar", "#ffffff"), ("(b) turns brown", "#a1887f"), ("(c) black carbon left", "#212121")]):
        ox = i * 170
        base = P(ox, 0); a = 30
        tube = [along(base, a, t) for t in (0, 120)]
        for s in (1, -1): f.seg(along(tube[0], a + 90, 9 * s), along(tube[1], a + 90, 9 * s), color=INK, w=2)
        f.carc(tube[0], 9, a + 90, a + 270, color=INK, w=2)
        f.poly([along(along(base, a, t), a + 90, 8 * s) for t, s in ((0, 1), (30, 1), (30, -1), (0, -1))], fill=fill)
        if i:
            for t in (95, 105): f.circle(along(along(base, a, t), a + 90, 5), 2.5, color=BLUE, w=1.5)
            f.label(along(base, a, 130), "water drops", anchor="start", size=10, color=BLUE)
        f.label(P(ox + 40, -30), lab, size=11, bold=True)
    return f

@fig
def iron_sulfur():
    """Activity 8.5: A = iron + sulfur mixed (both visible, magnet pulls the iron out); B = heated: black iron sulfide,
    the same throughout, not attracted by the magnet."""
    f = Fig("iron_sulfur")
    assert Fr(56, 10) / Fr(32, 10) == Fr(7, 4)
    rnd = random.Random(9)
    for i, (lab, sub) in enumerate([("Sample A: mixture", "magnet pulls out the iron"), ("Sample B: compound (iron sulfide)", "magnet pulls nothing")]):
        ox = i * 260
        f.carc(P(ox, 30), 80, 200, 340, color=INK, w=2)
        for k in range(50):
            x = rnd.uniform(-45, 45); y = rnd.uniform(-44, -30)
            c = P(ox + x, y)
            if i == 0: f.dot(c, color=COL["Fe"] if k % 2 else COL["S"])
            else: f.dot(c, color="#212121")
        # magnet
        f.poly([P(ox - 30, 80), P(ox + 30, 80), P(ox + 30, 95), P(ox - 30, 95)], fill="#e53935")
        if i == 0:
            for k in range(8): f.dot(P(ox + rnd.uniform(-26, 26), 76), color=COL["Fe"])
            for k in range(6): f.dot(P(ox + rnd.uniform(-40, 40), rnd.uniform(-44, -30)), color=COL["S"])
        f.label(P(ox, 110), sub, size=10)
        f.label(P(ox, -68), lab, size=12, bold=True)
    return f

@fig
def classification():
    """Matter -> pure substances (elements, compounds) and mixtures (uniform, non-uniform)."""
    f = Fig("classification")
    def node(c, t, w=120):
        rect(f, c[0] - w / 2, c[1] - 14, c[0] + w / 2, c[1] + 14, fill="#e3f2fd")
        f.label(c, t, size=11, bold=True)
    tree = {"matter": (P(0, 200), ["pure substance", "mixture"]),
            "pure substance": (P(-170, 130), ["element", "compound"]),
            "mixture": (P(170, 130), ["uniform", "non-uniform"]),
            "element": (P(-250, 60), []), "compound": (P(-90, 60), []), "uniform": (P(90, 60), []), "non-uniform": (P(250, 60), [])}
    for name, (c, kids) in tree.items():
        for k in kids: f.seg(P(c[0], c[1] - 14), P(tree[k][0][0], tree[k][0][1] + 14), color=GREY, w=1.6)
    for name, (c, kids) in tree.items(): node(c, name)
    ex = {"element": "iron, oxygen, gold", "compound": "water, salt, sugar", "uniform": "air, seawater, brass", "non-uniform": "salad, muddy water"}
    for k, t in ex.items(): f.label(P(tree[k][0][0], 30), t, size=10)
    return f

@fig
def q10_tube():
    """Q10: iron filings in dilute hydrochloric acid; gas A bubbles off."""
    f = Fig("q10_tube")
    rect(f, -18, 0, 18, 130); f.carc(P(0, 0), 18, 180, 360, color=INK, w=2)
    rect(f, -17, 0, 17, 60, fill=WATER, color=WATER)
    rnd = random.Random(2)
    for k in range(14): f.dot(P(rnd.uniform(-12, 12), rnd.uniform(-10, 4)), color=COL["Fe"])
    for k in range(6): f.circle(P(rnd.uniform(-10, 10), rnd.uniform(10, 55)), 2.5, color=GREY, w=1)
    arrow(f, P(0, 135), P(0, 170), color=GREY)
    f.label(P(8, 175), "gas A ?", anchor="start", size=12, bold=True)
    f.label(P(26, 40), "dilute hydrochloric acid", anchor="start", size=10)
    f.label(P(26, 0), "iron filings", anchor="start", size=10)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
