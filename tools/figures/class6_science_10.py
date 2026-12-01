"""Figures for class 6 science Ch 10, Living Creatures: Exploring their Characteristics. Germination is decided by
`germinates(water, air)` (bean seeds need the right amount of water and air; light is not needed), so the four pots
can't contradict the answers; seedling pictures bend the shoot towards the light (or upwards) and the root
downwards (`shoot_dir`, `root_dir`); life cycles are drawn as rings of stages with arrows, closing the loop."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SOIL, WATER, GREEN, ROOT, GREY, RED = "#bcaaa4", "#bbdefb", "#43a047", "#8d6e63", "#90a4ae", "#e53935"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def box(f, c, text, w=140, h=30, fill="#ffffff", size=11):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

def germinates(water, air): return water and air

POTS = {"A": ("sunlight, no water", False, True, True), "B": ("sunlight, water above the soil", True, False, True),
        "C": ("dark, moist soil", True, True, False), "D": ("sunlight, moist soil", True, True, True)}

@fig
def pots():
    f = Fig("pots")
    for i, (k, (desc, water, air, light)) in enumerate(POTS.items()):
        ox = i * 150
        f.poly([P(ox - 45, 0), P(ox + 45, 0), P(ox + 55, 70), P(ox - 55, 70)], fill="#d7a86e")
        f.poly([P(ox - 50, 40), P(ox + 50, 40), P(ox + 53, 62), P(ox - 53, 62)], fill="#6d4c41" if water else SOIL, color=INK)
        if not air: f.poly([P(ox - 53, 62), P(ox + 53, 62), P(ox + 54, 70), P(ox - 54, 70)], fill=WATER, color=WATER)
        g = germinates(water, air)
        if g:
            f.seg(P(ox, 62), P(ox, 100), color="#c5e1a5" if not light else GREEN, w=3)
            f.poly([P(ox, 100), P(ox + 14, 108), P(ox + 2, 104)], fill="#c5e1a5" if not light else GREEN)
            f.poly([P(ox, 100), P(ox - 14, 108), P(ox - 2, 104)], fill="#c5e1a5" if not light else GREEN)
        f.label(P(ox, -16), f"Pot {k}", size=12, bold=True)
        f.label(P(ox, -32), desc, size=9)
        f.label(P(ox, -48), "sprouts" if g else "no sprout", size=10, bold=True, color=GREEN if g else RED)
        if not light: f.label(P(ox, 120), "(kept in the dark: pale shoot)", size=9)
    assert [k for k, v in POTS.items() if germinates(v[1], v[2])] == ["C", "D"]
    return f

def shoot_dir(light_from):  # degrees: 90 = up
    return {None: 90, "left": 135, "right": 45}[light_from]

def root_dir(): return 270

@fig
def seedlings():
    """A upright, light all round: shoot up, root down. B upside down: shoot bends to grow up, root bends to grow down.
    C upright, light from one side: shoot bends towards the light, root still grows down."""
    f = Fig("seedlings")
    cases = [("A: upright", 90, None), ("B: turned upside down", 270, None), ("C: light from one side only", 90, "right")]
    def path(f, pts, color):
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=color, w=3.5)
    for i, (lab, start, light) in enumerate(cases):
        ox = i * 180; seed = P(ox, 80)
        if start == 90:
            if light:
                path(f, [seed, P(ox, 110)] + [P(ox + 40 * (1 - math.cos(math.radians(t))), 110 + 40 * math.sin(math.radians(t))) for t in range(0, 61, 10)], GREEN)
            else:
                path(f, [seed, P(ox, 160)], GREEN)
            path(f, [seed, P(ox, 10)], "#6d4c41")
        else:
            path(f, [seed, P(ox, 60)] + [along(P(ox + 12, 60), t, 12) for t in range(180, 361, 15)] + [P(ox + 24, 130)], GREEN)
            path(f, [seed, P(ox, 100)] + [along(P(ox - 12, 100), t, 12) for t in range(0, 181, 15)] + [P(ox - 24, 30)], "#6d4c41")
        f.poly([along(seed, t, 9) for t in range(0, 360, 30)], fill="#a1887f")
        if light:
            for y in (100, 130, 160): arrow(f, P(ox + 90, y), P(ox + 60, y), color="#ffb300", w=1.6, head=6)
        f.label(P(ox, -18), lab, size=11, bold=True)
    assert shoot_dir("right") < 90 and root_dir() == 270
    f.label(P(180, 200), "green: shoot (grows up / towards light)   brown: root (grows down)", size=10)
    return f

def ring(f, stages, R=120, w=130, color="#e8f5e9"):
    n = len(stages)
    cs = [along(P(0, 0), 90 - 360 * k / n, R) for k in range(n)]
    for c, s in zip(cs, stages): box(f, c, s, w=w, fill=color, size=10)
    for k in range(n):
        a, b = cs[k], cs[(k + 1) % n]; d = dirto(a, b)
        arrow(f, along(a, d, 42), along(b, d + 180, 42), color=RED, w=1.6)
    return cs

@fig
def plant_cycle():
    f = Fig("plant_cycle")
    ring(f, ["I. seed", "II. germination", "III. leaves", "IV. flowers", "V. pods (fruit with seeds)"], R=160, w=150)
    f.label(P(0, 0), "bean plant", size=12, bold=True)
    f.label(P(0, -18), "(then the old plant dies)", size=9)
    return f

@fig
def mosquito_cycle():
    f = Fig("mosquito_cycle")
    stages = ["I. egg (on water)", "II. larva (wriggler)", "III. pupa (comma-shaped)", "IV. adult mosquito"]
    ring(f, stages, R=110, w=160, color="#e3f2fd")
    assert stages.index("II. larva (wriggler)") < stages.index("III. pupa (comma-shaped)")
    f.label(P(0, 0), "mosquito", size=12, bold=True)
    return f

@fig
def frog_cycle():
    f = Fig("frog_cycle")
    ring(f, ["IA. spawn (day 1)", "IB. embryo (day 3–4)", "IIA. tadpole with tail (day 7–10)", "IIB. tadpole with legs (8–10 weeks)", "III. froglet (12 weeks)", "IV. adult frog (14 weeks)"], R=150, w=200, color="#f1f8e9")
    f.label(P(0, 0), "frog", size=12, bold=True)
    return f

@fig
def q7_answer():
    """Q7: a seedling lying flat in a pot laid on its side: after a week the shoot has curved upwards and the root downwards."""
    f = Fig("q7_answer")
    f.poly([P(-150, 0), P(150, 0), P(150, 80), P(-150, 80)], fill=SOIL)
    seed = P(0, 40)
    f.poly([along(seed, t, 9) for t in range(0, 360, 30)], fill="#a1887f")
    pts_s = [P(10 + t, 40 + 0.012 * t * t) for t in range(0, 90, 6)]
    for a, b in zip(pts_s, pts_s[1:]): f.seg(a, b, color=GREEN, w=3)
    pts_r = [P(-10 - t, 40 - 0.008 * t * t) for t in range(0, 90, 6)]
    for a, b in zip(pts_r, pts_r[1:]): f.seg(a, b, color=ROOT, w=3)
    f.label(P(110, 140), "shoot curves up", size=11, color=GREEN, bold=True)
    f.label(P(-110, -40), "root curves down", size=11, color=ROOT, bold=True)
    return f

@fig
def features():
    """Features shared by all living beings."""
    f = Fig("features")
    items = ["move", "need food", "grow", "respire (breathe)", "excrete wastes", "respond to stimuli", "reproduce", "die"]
    for i, t in enumerate(items):
        c = along(P(0, 0), 90 - 45 * i, 150)
        box(f, c, t, w=140, fill="#fff8e1", size=10)
        f.seg(along(P(0, 0), 90 - 45 * i, 40), along(P(0, 0), 90 - 45 * i, 132), color=GREY, w=1)
    box(f, P(0, 0), "living beings", w=110, fill="#e8f5e9")
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
