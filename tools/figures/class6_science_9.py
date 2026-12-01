"""Figures for class 6 science Ch 9, Methods of Separation in Everyday Life. Each separation picture applies a rule:
the sieve lets through only particles smaller than its holes (`passes(size, hole)`); winnowing carries each particle
a distance that grows as it gets lighter (`blown(mass)`); the filter keeps insoluble bits and lets dissolved salt
through. The Q9 flow chart checks that every component ends up on its own."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WATER, GREY, RED, BLUE, GREEN, HUSK, GRAIN = "#bbdefb", "#90a4ae", "#e53935", "#1e88e5", "#43a047", "#ffe082", "#a1887f"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def box(f, c, text, w=150, h=30, fill="#ffffff", size=11):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

def blown(mass, wind=1.0): return 20 + wind * 160 / mass
def passes(size, hole): return size < hole

@fig
def winnowing():
    """A farmer on a raised platform tips threshed grain from a soop into the wind: heavy grains fall close by, light husk is blown further."""
    f = Fig("winnowing")
    f.poly([P(-20, 0), P(40, 0), P(40, 60), P(-20, 60)], fill="#bcaaa4")
    f.poly([P(-10, 100), P(50, 100), P(40, 86), P(0, 86)], fill="#d7ccc8")
    rnd = random.Random(1)
    gx = blown(10); hx = blown(1)
    assert hx > 3 * gx
    for k in range(30):
        f.dot(P(40 + gx * rnd.uniform(0.3, 1.0), 2 + rnd.uniform(0, 6)), color=GRAIN)
        f.dot(P(40 + hx * rnd.uniform(0.6, 1.0), 2 + rnd.uniform(0, 6)), color=HUSK)
    for t in range(0, 6):
        f.dot(P(50 + gx * t / 6, 86 - t * 14), color=GRAIN)
        f.dot(P(50 + hx * t / 6, 86 - t * 14), color=HUSK)
    arrow(f, P(-60, 120), P(60, 120), color=BLUE); f.label(P(0, 134), "wind", size=11, color=BLUE)
    f.label(P(40 + gx * 0.65, -14), "heavy grains: fall near", size=10, bold=True)
    f.label(P(40 + hx * 0.8, -14), "light husk: blown far", size=10, bold=True)
    f.seg(P(-40, 0), P(240, 0), color=GREY, w=2)
    return f

@fig
def sieving():
    """A sieve: fine flour (smaller than the holes) falls through; bran and small stones (bigger than the holes) stay on top."""
    f = Fig("sieving")
    hole = 6
    f.seg(P(-100, 100), P(100, 100), color=INK, w=2)
    for x in range(-96, 97, 10): f.seg(P(x, 100), P(x + 6, 100), color="#ffffff", w=3)
    items = [("bran", 10, "#8d6e63"), ("stone", 12, "#616161"), ("flour", 3, "#bdbdbd")]
    rnd = random.Random(2)
    for name, size, col in items:
        for k in range(8):
            x = rnd.uniform(-90, 90)
            y = 106 + size / 2 if not passes(size, hole) else rnd.uniform(10, 60)
            f.poly([along(P(x, y), t, size / 2) for t in range(0, 360, 45)], fill=col, color=INK)
    assert passes(2, hole) and not passes(10, hole)
    f.poly([P(-80, 0), P(80, 0), P(90, 20), P(-90, 20)], fill="#fafafa")
    f.label(P(140, 108), "bran and stones stay on the sieve", anchor="start", size=11)
    f.label(P(140, 30), "fine flour falls through", anchor="start", size=11)
    return f

@fig
def evaporating_dish():
    """Salt solution heated in a china dish: the water boils away as vapour; the salt is left behind."""
    f = Fig("evaporating_dish")
    f.carc(P(0, 60), 60, 200, 340, color=INK, w=3)
    f.poly([along(P(0, 60), a, 56) for a in range(205, 336, 5)], fill=WATER, color=WATER)
    f.seg(P(-80, 0), P(80, 0), color=GREY, w=4); f.label(P(90, 0), "wire gauze", anchor="start", size=10)
    f.poly([P(-12, -60), P(12, -60), P(12, -30), P(-12, -30)], fill="#eceff1")
    f.poly([P(0, -6), P(6, -18), P(0, -28), P(-6, -18)], fill="#ffb300")
    for x in (-30, 0, 30): arrow(f, P(x, 70), P(x + 4, 110), color=GREY, w=1.4)
    f.label(P(0, 120), "water evaporates", size=11, color=GREY)
    ox = 230
    f.carc(P(ox, 60), 60, 200, 340, color=INK, w=3)
    rnd = random.Random(4)
    for k in range(40): f.dot(P(ox + rnd.uniform(-40, 40), 8 + rnd.uniform(0, 8)), color="#9e9e9e")
    f.label(P(ox, -24), "salt left behind", size=11, bold=True)
    return f

@fig
def decanting():
    """Tea leaves settle (sedimentation); the tea is poured off gently by tilting the pan (decantation)."""
    f = Fig("decanting")
    f.poly([P(-60, 0), P(60, 0), P(60, 60), P(-60, 60)], fill="#bcaaa4", color="#bcaaa4")
    f.seg(P(-60, 0), P(-60, 80)); f.seg(P(60, 0), P(60, 80)); f.seg(P(-60, 0), P(60, 0))
    rnd = random.Random(5)
    for k in range(30): f.dot(P(rnd.uniform(-55, 55), rnd.uniform(2, 8)), color="#3e2723")
    f.label(P(0, -18), "(a) leaves settle: sedimentation", size=11, bold=True)
    ox = 230
    c = P(ox, 40); a = 25
    corners = [P(-60, -40), P(60, -40), P(60, 40), P(-60, 40)]
    def rot(p): return add(c, (p[0] * math.cos(math.radians(a)) - p[1] * math.sin(math.radians(a)), p[0] * math.sin(math.radians(a)) + p[1] * math.cos(math.radians(a))))
    f.poly([rot(P(-60, -40)), rot(P(60, -40)), rot(P(60, 10)), rot(P(-60, 10))], fill="#bcaaa4", color="#bcaaa4")
    for p, q in ((P(-60, -40), P(-60, 40)), (P(60, -40), P(60, 40)), (P(-60, -40), P(60, -40))): f.seg(rot(p), rot(q))
    for k in range(25): f.dot(rot(P(rnd.uniform(-50, -10), -36 + rnd.uniform(0, 5))), color="#3e2723")
    lip = rot(P(60, 20))
    f.seg(lip, P(lip[0] + 20, lip[1] - 60), color="#bcaaa4", w=5)
    f.poly([P(lip[0] + 2, -30), P(lip[0] + 46, -30), P(lip[0] + 40, -80), P(lip[0] + 8, -80)], fill="#ffffff")
    f.label(P(ox, -100), "(b) pour off the tea: decantation", size=11, bold=True)
    return f

@fig
def filtration():
    """Filter paper folded twice into a cone in a funnel: muddy water poured in; mud stays on the paper (residue), clear water drips through (filtrate)."""
    f = Fig("filtration")
    steps = ["filter paper", "fold once", "fold again", "open into a cone"]
    for i, s in enumerate(steps):
        x = i * 80
        if i == 0: f.circle(P(x, 160), 26, color=INK, w=1.6)
        elif i == 1: f.carc(P(x, 150), 26, 0, 180, color=INK, w=1.6); f.seg(P(x - 26, 150), P(x + 26, 150), w=1.6)
        elif i == 2: f.carc(P(x - 13, 150), 26, 0, 90, color=INK, w=1.6); f.seg(P(x - 13, 150), P(x + 13, 150), w=1.6); f.seg(P(x - 13, 150), P(x - 13, 176), w=1.6)
        else: f.poly([P(x - 22, 176), P(x + 22, 176), P(x, 140)], fill="#ffffff")
        f.label(P(x, 124), s, size=9)
    ox = 380
    f.poly([P(ox - 50, 120), P(ox + 50, 120), P(ox + 6, 70), P(ox - 6, 70)], fill="#e3f2fd")
    f.poly([P(ox - 40, 116), P(ox + 40, 116), P(ox, 74)], fill="#ffffff")
    f.poly([P(ox - 30, 104), P(ox + 30, 104), P(ox, 82)], fill="#a1887f", color="#a1887f")
    f.seg(P(ox - 4, 70), P(ox - 4, 30)); f.seg(P(ox + 4, 70), P(ox + 4, 30))
    f.poly([P(ox - 40, 0), P(ox + 40, 0), P(ox + 14, 50), P(ox - 14, 50)], fill="#ffffff")
    f.poly([P(ox - 36, 2), P(ox + 36, 2), P(ox + 28, 18), P(ox - 28, 18)], fill=WATER, color=WATER)
    f.label(P(ox + 60, 100), "mud: the residue", anchor="start", size=10, bold=True)
    f.label(P(ox + 60, 10), "clear water: the filtrate", anchor="start", size=10, bold=True)
    return f

@fig
def magnet_sawdust():
    """Iron nails dropped in sawdust are pulled out with a magnet: magnetic separation."""
    f = Fig("magnet_sawdust")
    rnd = random.Random(7)
    f.poly([P(-120, 0), P(120, 0), P(90, 40), P(-90, 40)], fill="#ffe0b2")
    for k in range(60): f.dot(P(rnd.uniform(-100, 100), rnd.uniform(2, 36)), color="#d7a86e")
    f.poly([P(-30, 80), P(30, 80), P(30, 100), P(-30, 100)], fill=RED)
    for k in range(4):
        x = -24 + k * 16; f.seg(P(x, 78), P(x + 4, 52), color="#616161", w=2.5)
    f.label(P(60, 92), "iron nails cling to the magnet", anchor="start", size=11)
    f.label(P(0, -18), "sawdust is not attracted", size=11)
    return f

@fig
def churning():
    """Churning curd: the lighter butter collects at the top; buttermilk is left below."""
    f = Fig("churning")
    f.poly([P(-50, 0), P(50, 0), P(60, 110), P(-60, 110)], fill="#d7a86e")
    f.poly([P(-48, 4), P(48, 4), P(56, 90), P(-56, 90)], fill="#fafafa", color="#fafafa")
    f.poly([P(-56, 80), P(56, 80), P(56, 90), P(-56, 90)], fill="#fff176", color="#fff176")
    f.seg(P(0, 20), P(0, 170), color="#8d6e63", w=5)
    for dx in (-14, 14): f.seg(P(dx, 20), P(dx, 40), color="#8d6e63", w=4)
    f.label(P(70, 85), "butter (lighter) rises", anchor="start", size=11, bold=True)
    f.label(P(70, 40), "buttermilk", anchor="start", size=11)
    return f

@fig
def q9_flow():
    """Q9: potatoes + salt + sawdust. Pick out potatoes by hand; stir the rest into water (salt dissolves); filter out sawdust; evaporate the water to get salt."""
    f = Fig("q9_flow")
    steps = [("potatoes + salt + sawdust", "#fff8e1"), ("1. handpick the potatoes", "#e8f5e9"), ("2. stir salt + sawdust into water", "#e3f2fd"),
             ("3. filter: sawdust stays on the paper", "#e3f2fd"), ("4. evaporate the filtrate: salt left", "#e3f2fd")]
    got = set()
    for i, (t, fill) in enumerate(steps):
        y = -i * 52
        box(f, P(0, y), t, w=280, fill=fill)
        if i: arrow(f, P(0, y + 52 - 15), P(0, y + 15))
    for t, side in (("potatoes", 1), ("sawdust (dry it)", 3), ("salt", 4)):
        y = -side * 52
        arrow(f, P(140, y), P(190, y), color=GREEN); f.label(P(196, y), t, anchor="start", size=11, bold=True, color="#2e7d32"); got.add(t.split()[0])
    assert got == {"potatoes", "sawdust", "salt"}
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
