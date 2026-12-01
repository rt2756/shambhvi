"""Figures for class 9 science Ch 11, Reproduction: how life continues. Drawn from our own coordinates.
The bead-combination grid lists every gamete from three chromosome pairs (asserted 2^3 = 8, all different); the
pollen-to-seed bars use the middle of the stated ranges (ratios asserted); the cycle timeline puts ovulation on day 14
of a 28-day cycle (asserted); the orchard chart plots the exercise values (26/40 fruit set, 35/8 fruit drop)."""
import os, sys, math, itertools
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE
from class9_science_3 import axes

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def leaf(f, p, a, L=26, col="#66bb6a"):
    tip = along(p, a, L); m = along(p, a, L / 2)
    f.poly([p, along(m, a + 90, L / 4), tip, along(m, a - 90, L / 4)], fill=col, color="#2e7d32")

@fig
def vegetative():
    f = Fig("vegetative")
    ground = "#a1887f"
    # cutting
    f.poly([P(-80, 0), P(80, 0), P(80, -40), P(-80, -40)], fill="#d7ccc8", color=ground)
    base = P(-10, -25); top = along(base, 60, 120)
    f.seg(base, top, color="#6d4c41", w=4)
    for t in (0.6, 0.8, 1.0): leaf(f, along(base, 60, 120 * t), 60 + (40 if t != 0.8 else -50))
    for a in (230, 260, 290): f.seg(base, along(base, a, 16), color="#8d6e63", w=1.4)
    f.label(P(0, -60), "cutting: a piece of stem", size=11, bold=True)
    f.label(P(0, -76), "planted at a slant grows roots", size=10, color=GREY)
    # layering
    ox = 260
    f.poly([P(ox - 100, 0), P(ox + 100, 0), P(ox + 100, -40), P(ox - 100, -40)], fill="#d7ccc8", color=ground)
    f.seg(P(ox - 80, -10), P(ox - 80, 120), color="#6d4c41", w=6)
    pts = [P(ox - 80, 80), P(ox - 30, 30), P(ox, -15), P(ox + 30, -15), P(ox + 60, 20), P(ox + 70, 60)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color="#6d4c41", w=3)
    for a in (240, 270, 300): f.seg(P(ox + 15, -15), along(P(ox + 15, -15), a, 14), color="#8d6e63", w=1.4)
    leaf(f, P(ox + 70, 60), 80); leaf(f, P(ox + 66, 50), 20)
    f.label(P(ox, -60), "layering: a bent twig buried", size=11, bold=True)
    f.label(P(ox, -76), "roots where it is under soil, then cut free", size=10, color=GREY)
    # grafting
    ox = 520
    f.poly([P(ox - 60, 0), P(ox + 60, 0), P(ox + 60, -40), P(ox - 60, -40)], fill="#d7ccc8", color=ground)
    f.seg(P(ox, -20), P(ox, 70), color="#5d4037", w=8)
    f.seg(P(ox, 70), P(ox, 140), color="#8bc34a", w=6)
    f.poly([P(ox - 8, 60), P(ox + 8, 60), P(ox + 8, 80), P(ox - 8, 80)], fill="#ffffff", color=GREY)
    blob(f, P(ox + 10, 150), 12, 10, "#ffd54f", color=ORANGE); leaf(f, P(ox, 120), 150); leaf(f, P(ox, 110), 30)
    pointer(f, P(ox + 8, 70), "joint wrapped", "R", 0, 30, size=10)
    pointer(f, P(ox + 4, 30), "rooted plant (stock)", "R", 0, 30, size=10)
    pointer(f, P(ox + 3, 130), "chosen variety (scion)", "R", 0, 30, size=10)
    f.label(P(ox, -60), "grafting: join a cutting onto", size=11, bold=True)
    f.label(P(ox, -76), "another rooted plant", size=10, color=GREY)
    return f

@fig
def budding_spores():
    f = Fig("budding_spores")
    # yeast
    blob(f, P(0, 0), 26, 22, "#fff9c4", color=ORANGE); blob(f, P(30, 18), 12, 10, "#fff9c4", color=ORANGE)
    blob(f, P(46, 30), 6, 5, "#fff9c4", color=ORANGE)
    f.label(P(10, -40), "yeast: a bud grows out", size=11, bold=True)
    # hydra
    ox = 200
    f.poly([P(ox - 14, -40), P(ox + 14, -40), P(ox + 12, 60), P(ox - 12, 60)], fill="#c8e6c9", color=GREEN)
    for a in (60, 80, 100, 120): f.seg(P(ox, 60), along(P(ox, 60), a, 40), color=GREEN, w=2)
    f.poly([P(ox + 12, 0), P(ox + 40, 14), P(ox + 40, 24), P(ox + 12, 16)], fill="#c8e6c9", color=GREEN)
    for a in (20, 50): f.seg(P(ox + 40, 20), along(P(ox + 40, 20), a, 16), color=GREEN, w=1.4)
    f.label(P(ox, -60), "hydra: bud grows, then breaks off", size=11, bold=True)
    # mould
    ox = 420
    f.seg(P(ox - 70, -30), P(ox + 70, -30), color="#8d6e63", w=3)
    for dx in (-40, 0, 40):
        f.seg(P(ox + dx, -30), P(ox + dx, 50 + abs(dx) / 2), color=GREY, w=1.6)
        blob(f, P(ox + dx, 58 + abs(dx) / 2), 12, 12, "#455a64", color=INK)
        for k in range(5): f.dot(along(P(ox + dx, 58 + abs(dx) / 2), 72 * k, 6), color="#b0bec5")
    pointer(f, P(ox + 52, 78), "sac full of spores", "R", 0, 30, size=10)
    pointer(f, P(ox + 40, 10), "thread-like hyphae", "R", 0, 40, size=10)
    f.label(P(ox, -60), "bread mould: spores in sacs", size=11, bold=True)
    return f

@fig
def bead_combinations():
    """Three chromosome pairs, each gamete gets one of each pair: 2 x 2 x 2 = 8 different gametes."""
    f = Fig("bead_combinations")
    pairs = [("#a5d6a7", "#2e7d32"), ("#90caf9", "#1565c0"), ("#ef9a9a", "#c62828")]
    combos = list(itertools.product((0, 1), repeat=3))
    assert len(combos) == 2 ** 3 == 8 and len(set(combos)) == 8
    for k, combo in enumerate(combos):
        x = (k % 4) * 110; y = -(k // 4) * 70
        f.poly(rrect(x - 40, y - 22, x + 40, y + 22, 10), fill="#fafafa", color=GREY)
        for j, pick in enumerate(combo):
            blob(f, P(x - 22 + 22 * j, y), 8, 8, pairs[j][pick], color=INK)
    f.label(P(165, 44), "light or dark from each of 3 pairs: 2 × 2 × 2 = 8 different gametes", size=11, bold=True)
    return f

@fig
def flower_parts():
    f = Fig("flower_parts")
    c = P(0, 0)
    f.seg(P(0, -140), P(0, -40), color="#558b2f", w=6)
    for s in (-1, 1): f.poly([P(0, -40), P(s * 70, -10), P(s * 30, -30)], fill="#81c784", color="#2e7d32")
    for s in (-1, 1): f.poly([P(s * 10, -30), P(s * 120, 90), P(s * 60, 110), P(s * 20, 10)], fill="#f8bbd0", color="#c2185b")
    f.poly(ellipse(P(0, -12), 18, 22), fill="#c5e1a5", color="#33691e")
    for dy in (-6, -18): blob(f, P(0, dy), 4, 5, "#fff59d", color="#f9a825")
    f.seg(P(0, 10), P(0, 80), color="#7cb342", w=4)
    f.poly(ellipse(P(0, 86), 12, 7), fill="#aed581", color="#33691e")
    for s in (-1, 1):
        f.seg(P(s * 14, -4), P(s * 40, 70), color="#9e9d24", w=2)
        f.poly(ellipse(P(s * 42, 76), 7, 11, rot=s * -20), fill="#ffca28", color="#f57f17")
    pointer(f, P(0, 86), "stigma (sticky top)", "R", 30, 130)
    pointer(f, P(0, 50), "style", "R", 10, 130)
    pointer(f, P(14, -12), "ovary", "R", -20, 110)
    pointer(f, P(0, -18), "ovules (egg inside each)", "R", -50, 150)
    pointer(f, P(-42, 80), "anther (makes pollen)", "L", 20, 110)
    pointer(f, P(-28, 30), "filament", "L", 0, 120)
    pointer(f, P(-90, 80), "petal", "L", -10, 70)
    pointer(f, P(-55, -16), "sepal", "L", -20, 90)
    f.label(P(-190, 150), "stamen = anther + filament (male)", anchor="start", size=10, color=ORANGE, bold=True)
    f.label(P(60, 150), "pistil = stigma + style + ovary (female)", anchor="start", size=10, color=GREEN, bold=True)
    return f

def mini_flower(f, c, col):
    for a in range(0, 360, 60): blob(f, along(c, a, 14), 9, 6, col, color=INK, rot=a)
    blob(f, c, 6, 6, "#fff59d", color="#f9a825")

@fig
def pollination():
    f = Fig("pollination")
    a1, b1 = P(0, 0), P(70, 40)
    mini_flower(f, a1, "#f8bbd0"); mini_flower(f, b1, "#f8bbd0")
    f.seg(P(0, -20), P(0, -90), color="#558b2f", w=3); f.seg(P(70, 20), P(40, -90), color="#558b2f", w=3)
    arrow(f, P(4, 8), P(64, 36), color=RED, w=1.8)
    f.carc(P(0, 0), 26, 30, 150, color=RED, w=1.8); arrow(f, along(P(0, 0), 140, 26), along(P(0, 0), 150, 26), color=RED, w=1.8)
    f.label(P(35, -110), "self-pollination: same flower or", size=11, bold=True)
    f.label(P(35, -126), "another flower of the SAME plant", size=11, bold=True)
    ox = 330
    mini_flower(f, P(ox, 0), "#bbdefb"); mini_flower(f, P(ox + 150, 0), "#bbdefb")
    f.seg(P(ox, -20), P(ox, -90), color="#558b2f", w=3); f.seg(P(ox + 150, -20), P(ox + 150, -90), color="#558b2f", w=3)
    arrow(f, P(ox + 16, 10), P(ox + 134, 10), color=BLUE, w=1.8)
    blob(f, P(ox + 75, 30), 9, 6, "#ffcc80", color=ORANGE); f.label(P(ox + 75, 44), "bee carries pollen", size=10, color=GREY)
    f.label(P(ox + 75, -110), "cross-pollination: to a flower", size=11, bold=True)
    f.label(P(ox + 75, -126), "of ANOTHER plant of the same kind", size=11, bold=True)
    return f

@fig
def fertilisation():
    f = Fig("fertilisation")
    f.poly([P(-20, 200), P(20, 200), P(10, 170), P(-10, 170)], fill="#fff59d", color="#f9a825")
    f.seg(P(-6, 170), P(-6, 60), color="#aed581", w=6); f.seg(P(6, 170), P(6, 60), color="#aed581", w=6)
    f.poly(ellipse(P(0, 20), 46, 44), fill="#dcedc8", color="#558b2f")
    blob(f, P(0, 4), 16, 20, "#ffffff", color="#33691e"); blob(f, P(0, 0), 5, 5, "#e91e63", color="#ad1457")
    pts = [P(-4, 204), P(0, 160), P(-2, 110), P(2, 60), P(0, 30), P(0, 6)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color=ORANGE, w=2.4)
    blob(f, P(-4, 206), 7, 7, "#ffb74d", color=ORANGE)
    blob(f, P(0, 14), 3, 3, BLUE, color=BLUE)
    pointer(f, P(-4, 206), "pollen grain on the stigma", "L", 0, 60, size=10)
    pointer(f, P(2, 120), "pollen tube grows down the style", "R", 0, 50, size=10)
    pointer(f, P(0, 0), "egg cell in the ovule", "R", -40, 70, size=10)
    pointer(f, P(0, 14), "male gamete arrives and fuses with the egg", "L", -50, 70, size=10)
    pointer(f, P(40, 30), "ovary (becomes the fruit)", "R", 20, 40, size=10)
    return f

POLLEN = [("wind-pollinated grass", 750000, 125), ("insect-pollinated (sunflower)", 30000, 900)]

@fig
def pollen_ratio():
    f = Fig("pollen_ratio")
    k = 60
    for i, (lab, pollen, seeds) in enumerate(POLLEN):
        y = -i * 60
        ratio = pollen / seeds
        f.poly([P(0, y), P(math.log10(ratio) * k, y), P(math.log10(ratio) * k, y + 30), P(0, y + 30)], fill=["#ffe0b2", "#c8e6c9"][i], color=INK)
        f.label(P(-8, y + 11), lab, anchor="end", size=11, bold=True)
        f.label(P(math.log10(ratio) * k + 8, y + 11), f"about {round(ratio):,} pollen grains per seed", anchor="start", size=11)
    assert round(750000 / 125) == 6000 and round(30000 / 900) == 33
    f.label(P(120, 50), "bar length on a ×10 scale (middle of each range)", size=10, color=GREY)
    return f

@fig
def life_cycle():
    f = Fig("life_cycle")
    c = P(0, 0); R = 100
    stages = [("egg", 90, "#fff59d"), ("larva (caterpillar): feeds and grows", 0, "#c5e1a5"), ("pupa: body is rebuilt", 270, "#d7ccc8"), ("adult butterfly: lays eggs", 180, "#f8bbd0")]
    for lab, a, col in stages:
        p = along(c, a, R)
        blob(f, p, 20, 16, col, color=INK)
        anchor = {0: "start", 180: "end"}.get(a, "middle")
        f.label(along(p, a, 28) if a in (0, 180) else along(p, a, 36), lab, anchor=anchor, size=11, bold=True)
    for k in range(4):
        a1 = stages[k][1]; a2 = stages[(k + 1) % 4][1]
        f.carc(c, R, a2 + 18, a1 - 18 if a1 > a2 else a1 + 342, color=GREY, w=1.6)
    for a in (45, 315, 225, 135): arrow(f, along(c, a + 6, R), along(c, a - 6, R), color=GREY, w=1.6)
    return f

@fig
def cycle_28():
    f = Fig("cycle_28")
    k = 18
    segs = [(1, 5, "#ef9a9a", "days 1–5: lining sheds (period)"), (6, 13, "#fff59d", "days 6–13: lining rebuilds, egg ripens"),
            (14, 14, "#90caf9", "day 14: ovulation"), (15, 28, "#c8e6c9", "days 15–28: lining thick, ready")]
    for a, b, col, lab in segs:
        f.poly([P((a - 1) * k, 0), P(b * k, 0), P(b * k, 30), P((a - 1) * k, 30)], fill=col, color=INK)
    for d in (1, 5, 14, 28): f.label(P((d - 0.5) * k, -16), str(d), size=10)
    assert [s for s in segs if s[2] == "#90caf9"][0][0] == 14
    for i, (a, b, col, lab) in enumerate(segs):
        y = 60 + 18 * (3 - i)
        f.seg(P(((a + b) / 2 - 0.5) * k, 30), P(((a + b) / 2 - 0.5) * k, y - 4), color=GREY, w=1)
        f.label(P(((a + b) / 2 - 0.5) * k + 4, y), lab, anchor="start", size=10)
    f.label(P(14 * k, -36), "a typical 28-day cycle (real cycles vary from about 21 to 35 days)", size=11, bold=True)
    return f

@fig
def orchard():
    f = Fig("orchard")
    T = axes(f, 0, 0, 300, 220, 4, 45, 4, 5, "", "per cent")
    data = [("fruit set", 26, 40), ("fruit drop", 35, 8)]
    for i, (lab, a, b) in enumerate(data):
        x0 = 0.4 + i * 2
        for j, (v, col) in enumerate(((a, "#e64a19"), (b, "#546e7a"))):
            f.poly([T(x0 + j * 0.6, 0), T(x0 + j * 0.6 + 0.55, 0), T(x0 + j * 0.6 + 0.55, v), T(x0 + j * 0.6, v)], fill=col, color=INK)
            f.label(add(T(x0 + j * 0.6 + 0.27, v), (0, 6)), f"{v}%", size=10, bold=True)
        f.label(add(T(x0 + 0.6, 0), (0, -36)), lab, size=11, bold=True)
    f.poly([P(200, 210), P(212, 210), P(212, 222), P(200, 222)], fill="#e64a19", color=INK); f.label(P(218, 212), "A: natural pollinators", anchor="start", size=10)
    f.poly([P(200, 190), P(212, 190), P(212, 202), P(200, 202)], fill="#546e7a", color=INK); f.label(P(218, 192), "B: with bee colonies", anchor="start", size=10)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
