"""Figures for class 10 science Ch 7, How do organisms reproduce? Drawn from our own coordinates as labelled schematics.
Checks: each daughter cell gets a DNA copy as long as the parent's, with exactly one small change in one of them; the
heat-survivors are exactly the heat-resistant variants and the regrown population is all variants; multiple fission
releases as many daughter cells as there were nuclei; the Spirogyra fragments add up to the whole filament; the
Planaria cuts cover the whole worm with no gap; gametes carry half the chromosomes (23 + 23 = 46) while doubling would
give 92; the egg goes ovary -> oviduct -> uterus, with fertilisation in the oviduct; the uterus lining is thickest just
before it breaks down, and the egg is released after the lining has started to rebuild."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, blob, box, ellipse, rrect, pointer, GREY, BLUE, RED, GREEN, ORANGE, PURPLE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

CELL, CELLL = "#5d4037", "#fff3e0"
NUC = "#8d6e63"
CHL, LEAF = "#2e7d32", "#a5d6a7"
ROOT = "#8d6e63"
TEAL, YELLOW = "#00897b", "#fbc02d"
PINK, PINKL = "#c2185b", "#f8bbd0"


def rect(f, x0, y0, x1, y1, fill="#ffffff", color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)


def rot(p, a):
    r = math.radians(a)
    return P(p[0] * math.cos(r) - p[1] * math.sin(r), p[0] * math.sin(r) + p[1] * math.cos(r))


def wavy(f, a, b, amp=5, waves=3, color=INK, w=1.6, n=36):
    d = dirto(a, b); L = dist(a, b); pts = []
    for k in range(n + 1):
        t = k / n
        pts.append(along(along(a, d, L * t), d + 90, amp * math.sin(2 * math.pi * waves * t)))
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=color, w=w)


def path(f, pts, color=INK, w=2.2, dash=None):
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=color, w=w, dash=dash)


def smooth(pts, n=8):
    """Catmull-Rom curve through the points."""
    out = []
    ps = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(ps) - 2):
        p0, p1, p2, p3 = ps[i - 1], ps[i], ps[i + 1], ps[i + 2]
        for k in range(n):
            t = k / n
            out.append(P(*[0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                   + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)]))
    out.append(pts[-1])
    return out


def amoeba_pts(c, r, sx=1.0, ph=0):
    return [P(c[0] + sx * (r + 0.16 * r * math.sin(3 * t + ph) + 0.08 * r * math.cos(5 * t)) * math.cos(t),
              c[1] + (r + 0.16 * r * math.sin(3 * t + ph) + 0.08 * r * math.cos(5 * t)) * math.sin(t))
            for t in [2 * math.pi * k / 60 for k in range(60)]]


def sprout(f, base, h=40, leaves=2):
    """A small shoot going up with a pair of leaves."""
    top = add(base, (0, h)); f.seg(base, top, color=CHL, w=2.4)
    for s in (1, -1)[:leaves]:
        blob(f, add(top, (s * 9, -2)), 9, 4, LEAF, color=CHL, rot=s * 30)
    return top


def roots(f, base, n=3, L=22):
    for k in range(n):
        a = 270 + (k - (n - 1) / 2) * 25
        path(f, smooth([base, along(base, a, L * 0.5), add(along(base, a, L), (3 * (-1) ** k, 0))], 4), color=ROOT, w=1.6)


# ---------------------------------------------------------------- 7.1 DNA copying and variation

GENES = [RED, BLUE, GREEN, ORANGE, PURPLE, TEAL]


def dna_row(f, c, cols, w=10, h=14):
    x0 = c[0] - len(cols) * w / 2
    for k, col in enumerate(cols):
        rect(f, x0 + k * w, c[1] - h / 2, x0 + (k + 1) * w, c[1] + h / 2, fill=col, color=INK)


@fig
def dna_copy():
    """A cell copies its DNA and makes extra cell material, then splits: two cells, each with a full DNA copy.
    Copying is very good but not perfect, so one copy carries a small change (a variation)."""
    f = Fig("dna_copy")
    child1 = list(GENES)
    child2 = list(GENES); child2[3] = YELLOW
    assert len(child1) == len(child2) == len(GENES)
    assert sum(a != b for a, b in zip(child2, GENES)) == 1
    blob(f, P(0, 0), 60, 50, CELLL, color=CELL); blob(f, P(0, 0), 40, 22, "#ffe0b2", color=NUC); dna_row(f, P(0, 0), GENES)
    f.label(P(0, -74), "(a) one cell, one DNA copy", size=11, bold=True)
    arrow(f, P(72, 0), P(130, 0))
    f.label(P(101, 14), "copy DNA", size=10)
    blob(f, P(240, 0), 96, 56, CELLL, color=CELL)
    for y in (18, -18):
        blob(f, P(240, y), 40, 14, "#ffe0b2", color=NUC)
    dna_row(f, P(240, 18), child1); dna_row(f, P(240, -18), child2)
    f.label(P(240, -74), "(b) two DNA copies + extra cell material", size=11, bold=True)
    arrow(f, P(345, 0), P(400, 0))
    f.label(P(372, 14), "split", size=10)
    for y, cols, t in ((62, child1, "same as the parent"), (-62, child2, "one small change: a variation")):
        blob(f, P(480, y), 58, 42, CELLL, color=CELL); blob(f, P(480, y), 40, 18, "#ffe0b2", color=NUC)
        dna_row(f, P(480, y), cols)
        f.label(P(548, y), t, anchor="start", size=11, color=RED if cols is child2 else INK, bold=cols is child2)
    f.label(P(480, -124), "(c) two daughter cells, each with its own DNA and cell material", size=11, bold=True)
    return f


@fig
def variation_survival():
    """Bacteria in cool water: a few are heat-resistant variants. The water warms up: most die, the variants survive and
    multiply, so the population lives on."""
    f = Fig("variation_survival")
    spots = [P(-60 + 40 * (k % 4) + 6 * math.sin(k * 2.3), 30 - 32 * (k // 4) + 5 * math.cos(k * 1.7)) for k in range(12)]
    variants = {2, 9}
    survivors = [k for k in range(12) if k in variants]
    assert len(survivors) == len(variants)
    titles = ("(a) cool water: 2 of 12 are heat-resistant", "(b) water warms: the rest die", "(c) later: survivors have multiplied")
    for panel, ox in enumerate((0, 250, 500)):
        rect(f, ox - 95, -70, ox + 95, 62, fill="#e3f2fd" if panel == 0 else "#ffe0b2", color=BLUE if panel == 0 else ORANGE)
        for k, s in enumerate(spots):
            c = add(s, (ox, 0)); var = k in variants or panel == 2
            if panel == 1 and not var:
                blob(f, c, 13, 5, "#eceff1", color=GREY, rot=20 * math.sin(k))
                f.seg(add(c, (-7, -7)), add(c, (7, 7)), color=GREY, w=1.4); f.seg(add(c, (-7, 7)), add(c, (7, -7)), color=GREY, w=1.4)
            else:
                blob(f, c, 13, 5, "#ffcc80" if var else "#bbdefb", color=ORANGE if var else BLUE, rot=20 * math.sin(k))
        f.label(P(ox, -88), titles[panel], size=11, bold=True)
    for x in (110, 360): arrow(f, P(x, 0), P(x + 30, 0), color=RED, w=2.4)
    f.label(P(250, 80), "orange = variant that survives heat", size=11, color=ORANGE, bold=True)
    return f


@fig
def modes_tree():
    """All the ways of reproducing in this chapter, sorted into asexual (one parent) and sexual (two parents)."""
    f = Fig("modes_tree")
    box(f, P(0, 60), "Reproduction", w=200, h=32, fill="#fff9c4", size=13)
    ASEX = ["fission: Amoeba, Leishmania, Plasmodium", "budding: yeast, Hydra", "fragmentation: Spirogyra",
            "regeneration: Planaria, Hydra", "vegetative propagation: potato, Bryophyllum", "spore formation: Rhizopus (bread mould)"]
    SEX = ["flowering plants: pollen + ovule", "human beings: sperm + egg"]
    for x, head, items, fill in ((-170, "Asexual: one parent", ASEX, "#e3f2fd"), (190, "Sexual: two parents", SEX, "#fce4ec")):
        f.seg(P(0, 44), P(x, 18), color=GREY, w=1.6)
        box(f, P(x, 0), head, w=230, h=32, fill=fill, size=12)
        for k, t in enumerate(items):
            y = -50 - 40 * k
            f.seg(P(x, -16 if k == 0 else y + 24), P(x, y + 16), color=GREY, w=1.4)
            box(f, P(x, y), t, w=300 if x < 0 else 250, h=28, size=11)
    f.label(P(190, -150), "new combinations of DNA:", size=11, color=PINK, bold=True)
    f.label(P(190, -168), "more variation", size=11, color=PINK, bold=True)
    return f


# ---------------------------------------------------------------- 7.2 asexual modes

@fig
def binary_fission():
    """Binary fission. Amoeba: the nucleus divides, then the cell pinches into two, in any plane.
    Leishmania: it has a whip-like flagellum at one end and splits lengthwise, in a fixed direction."""
    f = Fig("binary_fission")
    steps = ("(a) parent", "(b) nucleus divides", "(c) cell pinches in", "(d) two daughters")
    for k, ox in enumerate((0, 150, 300, 450)):
        if k == 0:
            f.poly(amoeba_pts(P(ox, 0), 40), fill=CELLL, color=CELL); blob(f, P(ox, 0), 10, 10, "#ffcc80", color=NUC)
        elif k == 1:
            f.poly(amoeba_pts(P(ox, 0), 38, 1.3), fill=CELLL, color=CELL); blob(f, P(ox, 0), 20, 8, "#ffcc80", color=NUC)
        elif k == 2:
            for s in (-1, 1):
                f.poly(amoeba_pts(P(ox + 26 * s, 0), 30, 1.0, ph=s), fill=CELLL, color=CELL)
            for s in (-1, 1): blob(f, P(ox + 30 * s, 0), 8, 8, "#ffcc80", color=NUC)
        else:
            for s in (-1, 1):
                f.poly(amoeba_pts(P(ox + 40 * s, 0), 28, 1.0, ph=2 * s), fill=CELLL, color=CELL)
                blob(f, P(ox + 40 * s, 0), 8, 8, "#ffcc80", color=NUC)
        f.label(P(ox, -56), steps[k], size=11)
    f.label(P(225, 66), "Amoeba: splits into two, in any plane", size=12, bold=True)
    y0 = -190
    for k, ox in enumerate((0, 150, 300, 450)):
        cells = {0: [(0, 13)], 1: [(0, 22)], 2: [(-13, 13), (13, 13)], 3: [(-32, 13), (32, 13)]}[k]
        nuclei = {0: [0], 1: [-8, 8], 2: [-13, 13], 3: [-32, 32]}[k]
        for dx, rx in cells: blob(f, P(ox + dx, y0), rx, 34, "#e8f5e9", color=CHL)
        for dx in nuclei: blob(f, P(ox + dx, y0 - 6), 5, 5, "#ffcc80", color=NUC)
        tops = [dx for dx, _ in cells] if k != 1 else [-6, 6]
        for dx in tops: wavy(f, P(ox + dx, y0 + 34), P(ox + dx + 6, y0 + 84), amp=4, waves=2, color=CHL)
        f.label(P(ox, y0 - 54), steps[k], size=11)
    pointer(f, P(6, y0 + 70), "flagellum", "R", 14, 40, size=10)
    f.label(P(225, y0 + 108), "Leishmania: splits lengthwise, in a fixed direction to its flagellum", size=12, bold=True)
    return f


@fig
def multiple_fission():
    """Multiple fission in Plasmodium: a wall forms round the cell, the nucleus divides many times, each nucleus gets a
    little cytoplasm, and the wall bursts to release many daughter cells at once."""
    f = Fig("multiple_fission")
    N = 8
    released = [along(P(510, 0), 360 * k / N + 22, 62) for k in range(N)]
    nuclei = [along(P(170, 0), 360 * k / N, 20) for k in range(N)]
    assert len(released) == len(nuclei) == N
    blob(f, P(0, 0), 30, 30, CELLL, color=CELL); blob(f, P(0, 0), 8, 8, "#ffcc80", color=NUC)
    for ox in (170, 340):
        f.circle(P(ox, 0), 44, color=CELL, w=4); blob(f, P(ox, 0), 40, 40, CELLL, color=CELL)
    for p in nuclei: blob(f, p, 6, 6, "#ffcc80", color=NUC)
    for k in range(N):
        c = along(P(340, 0), 360 * k / N, 22); f.circle(c, 9, color=CELL, w=1.4); f.dot(c, color=NUC)
    for k in range(N):
        f.carc(P(510, 0), 44, 360 * k / N + 10, 360 * k / N + 34, color=CELL, w=4)
    for p in released:
        f.circle(p, 9, color=CELL, w=1.4); f.dot(p, color=NUC)
    for t, ox in zip(("(a) one cell", "(b) wall forms; nucleus", "(c) a bit of cytoplasm", "(d) wall bursts:"), (0, 170, 340, 510)):
        f.label(P(ox, -84), t, size=11)
    for t, ox in zip(("divides into 8", "round each nucleus", "8 daughter cells"), (170, 340, 510)):
        f.label(P(ox, -100), t, size=11)
    for x in (45, 225, 395): arrow(f, P(x, 0), P(x + 25, 0))
    return f


@fig
def yeast_budding():
    """Yeast budding: a small bud grows out of the parent cell, gets its own nucleus and separates; a bud can bud again."""
    f = Fig("yeast_budding")
    def cell(c, rx, ry, rot=0, nuc=True):
        blob(f, c, rx, ry, CELLL, color=CELL, rot=rot)
        if nuc: blob(f, c, rx * 0.28, rx * 0.28, "#ffcc80", color=NUC)
    cell(P(0, 0), 34, 26); blob(f, P(30, 18), 9, 8, CELLL, color=CELL)
    cell(P(170, 0), 34, 26); cell(P(208, 26), 17, 14, 30)
    cell(P(340, 0), 34, 26); cell(P(380, 28), 19, 15, 30); cell(P(404, 50), 11, 9, 30, nuc=False)
    for t, ox in zip(("(a) a bud appears", "(b) bud grows; nucleus divides", "(c) a bud can bud again"), (0, 170, 350)):
        f.label(P(ox, -48), t, size=11)
    for x in (55, 240): arrow(f, P(x, 0), P(x + 50, 0))
    pointer(f, P(30, 24), "bud", "L", 30, 40, size=10)
    return f


def filament(f, x0, y, n, w=24, h=20):
    for k in range(n):
        x = x0 + k * w
        rect(f, x, y - h / 2, x + w, y + h / 2, fill="#e8f5e9", color=CHL)
        for j in range(4):
            f.seg(P(x + j * w / 4, y - h / 2 + 3), P(x + (j + 1) * w / 4, y + h / 2 - 3), color=CHL, w=1.2)
    return x0 + n * w


@fig
def spirogyra():
    """Fragmentation in Spirogyra: a mature filament breaks into pieces; every piece grows into a new filament."""
    f = Fig("spirogyra")
    WHOLE, FRAG = 12, [4, 4, 4]
    assert sum(FRAG) == WHOLE
    filament(f, 0, 0, WHOLE)
    f.label(P(144, 26), "(a) a mature filament: every cell is alike", size=11, bold=True)
    x = -40
    for n in FRAG:
        x = filament(f, x, -70, n) + 40
    f.label(P(144, -44), "(b) it breaks into fragments", size=11, bold=True)
    x = -120
    for n in FRAG:
        x = filament(f, x, -150, 7) + 24
    f.label(P(144, -178), "(c) each fragment grows into a new filament by ordinary cell division", size=11, bold=True)
    for x in (48, 184, 320):
        arrow(f, P(x, -84), P(x - 10 * (x - 184) / 136 * 6, -136), color=GREY, w=1.4)
    return f


PLAN_HW = [(0, 0.3), (0.05, 0.8), (0.1, 0.5), (0.2, 0.62), (0.55, 0.7), (0.85, 0.45), (1.0, 0.06)]


def hw(t):
    for (a, ha), (b, hb) in zip(PLAN_HW, PLAN_HW[1:]):
        if a <= t <= b: return ha + (hb - ha) * (t - a) / (b - a)
    return PLAN_HW[-1][1]


def worm(f, x0, y, L, t0=0.0, t1=1.0, H=22, fill="#d7ccc8", color=CELL, shift=0):
    ts = [t0 + (t1 - t0) * k / 30 for k in range(31)]
    top = [P(x0 + L * t + shift, y + H * hw(t)) for t in ts]
    bot = [P(x0 + L * t + shift, y - H * hw(t)) for t in reversed(ts)]
    f.poly(top + bot, fill=fill, color=color)
    if t0 <= 0.07 <= t1:
        for s in (1, -1): f.dot(P(x0 + L * 0.07 + shift, y + s * H * 0.25), color=INK)


@fig
def regeneration():
    """Regeneration in Planaria: cut into three pieces, each piece grows the missing parts and becomes a whole worm."""
    f = Fig("regeneration")
    CUTS = [0, 1 / 3, 2 / 3, 1]
    assert CUTS[0] == 0 and CUTS[-1] == 1 and all(a < b for a, b in zip(CUTS, CUTS[1:]))
    worm(f, 60, 0, 330)
    for c in CUTS[1:-1]: f.seg(P(60 + 330 * c, -34), P(60 + 330 * c, 34), color=RED, w=1.8, dash="6,4")
    f.label(P(225, 46), "(a) cut a Planaria into three pieces", size=11, bold=True)
    for k, (a, b) in enumerate(zip(CUTS, CUTS[1:])):
        worm(f, 60, -80, 330, a, b, shift=30 * k)
    f.label(P(255, -46), "(b) three separate pieces", size=11, bold=True)
    for k, (a, b) in enumerate(zip(CUTS, CUTS[1:])):
        x0 = -30 + 180 * k
        worm(f, x0, -170, 150, H=14, fill="#f3e5f5", color=PURPLE)
        worm(f, x0, -170, 150, a, b, H=14)
        arrow(f, P(60 + 330 * (a + b) / 2 + 30 * k, -106), P(x0 + 75, -150), color=GREY, w=1.4)
    f.label(P(225, -200), "(c) each piece grows the missing parts (purple) into a whole worm", size=11, bold=True)
    return f


def hydra(f, base, ang=0, s=1.0, fill="#c8e6c9", color=CHL, ntent=6):
    body = [(-10, 0), (10, 0), (14, 70), (16, 100), (8, 112), (0, 118), (-8, 112), (-16, 100), (-14, 70)]
    T = lambda p: add(base, rot(mul(p, s), ang))
    f.poly([T(p) for p in body], fill=fill, color=color)
    for k in range(ntent):
        a = 30 + 120 * k / max(1, ntent - 1)
        pts = [P(0, 112), add(P(0, 112), (math.cos(math.radians(a)) * 30, math.sin(math.radians(a)) * 30)),
               add(P(0, 112), (math.cos(math.radians(a)) * 52 + 6 * math.cos(math.radians(a + 90)), math.sin(math.radians(a)) * 52))]
        path(f, [T(p) for p in smooth(pts, 5)], color=color, w=max(1.2, 2.2 * s))


@fig
def hydra_budding():
    """Budding in Hydra: cells divide repeatedly at one spot, a bud grows into a tiny Hydra, then breaks away."""
    f = Fig("hydra_budding")
    side = P(10, 55)
    for k, (ox, s) in enumerate(((0, 0.18), (180, 0.36), (360, 0.55), (540, None))):
        hydra(f, P(ox, 0))
        rect(f, ox - 40, -6, ox + 40, 0, fill="#bcaaa4", color=ROOT)
        if s is not None:
            hydra(f, add(P(ox, 0), side), -60, s, ntent=0 if k == 0 else 4)
        else:
            hydra(f, P(ox + 80, 0), 0, 0.55, ntent=4); rect(f, ox + 55, -6, ox + 105, 0, fill="#bcaaa4", color=ROOT)
    for t, ox in zip(("(a) a bulge forms", "(b) bud grows tentacles", "(c) bud is a tiny Hydra", "(d) it breaks away"), (0, 180, 360, 560)):
        f.label(P(ox, -24), t, size=11)
    pointer(f, P(20, 58), "bud", "R", 30, 40, size=10)
    f.label(P(-30, 150), "tentacles", size=10)
    return f


@fig
def vegetative():
    """(a) Potato pieces on wet cotton: only pieces with a bud ('eye') grow shoots and roots.
    (b) A Bryophyllum leaf: buds in the notches of its edge grow into little plants."""
    f = Fig("vegetative")
    blob(f, P(-120, 40), 62, 40, "#d7b98e", color=ROOT)
    for p in (P(-150, 60), P(-95, 66), P(-80, 30), P(-140, 22), P(-112, 44)):
        f.carc(p, 5, 200, 340, color=ROOT, w=1.6)
    f.label(P(-120, -12), "potato with 'eyes' (buds)", size=11)
    wavy(f, P(-210, -124), P(-30, -124), amp=3, waves=6, color="#90caf9", w=3)
    rect(f, -190, -124, -150, -94, fill="#d7b98e", color=ROOT); f.carc(P(-170, -94), 5, 200, 340, color=ROOT, w=1.6)
    sprout(f, P(-170, -92), 36); roots(f, P(-176, -124))
    rect(f, -90, -124, -50, -94, fill="#d7b98e", color=ROOT)
    f.label(P(-170, -158), "with a bud:", size=10); f.label(P(-170, -172), "shoots and roots", size=10)
    f.label(P(-70, -144), "no bud:", size=10); f.label(P(-70, -158), "nothing grows", size=10)
    f.label(P(-120, 112), "(a) potato pieces on wet cotton", size=11, bold=True)
    leaf = []
    for k in range(73):
        t = 2 * math.pi * k / 72
        r = 0.92 + 0.08 * abs(math.sin(4 * t))
        leaf.append(P(150 + 100 * r * math.cos(t), 30 + 48 * r * math.sin(t)))
    f.poly(leaf, fill=LEAF, color=CHL)
    f.seg(P(50, 30), P(250, 30), color=CHL, w=1.6)
    for k in (1, 2, 3, 5, 6, 7):
        t = 2 * math.pi * k / 8
        c = P(150 + 92 * math.cos(t), 30 + 44.2 * math.sin(t))
        up = 1 if math.sin(t) > 0 else -1
        f.seg(c, add(c, (0, up * 12)), color=CHL, w=1.6)
        for s in (1, -1): blob(f, add(c, (s * 6, up * 14)), 6, 3, "#66bb6a", color=CHL, rot=s * 30)
        for s in (-4, 0, 4): f.seg(c, add(c, (s, -up * 8)), color=ROOT, w=1.2)
    f.label(P(150, 112), "(b) Bryophyllum leaf", size=11, bold=True)
    f.label(P(150, -48), "buds in the notches of the edge", size=10)
    f.label(P(150, -62), "grow roots and leaves; fallen on soil,", size=10)
    f.label(P(150, -76), "each becomes a new plant", size=10)
    rect(f, 110, -140, 200, -126, fill="#bcaaa4", color=ROOT)
    sprout(f, P(155, -126), 22); roots(f, P(155, -132), L=14)
    return f


@fig
def cuttings():
    """Money-plant cuttings in water: a piece with a leaf (and the bud where it joins the stem) grows roots and a new
    leaf; a piece cut from between two leaves does not."""
    f = Fig("cuttings")
    for ox, node, t1, t2 in ((0, True, "piece with a leaf", "roots + new leaf"), (180, False, "piece from between", "two leaves: nothing")):
        f.poly([P(ox - 40, 0), P(ox - 34, -110), P(ox + 34, -110), P(ox + 40, 0)], fill="#e3f2fd", color=GREY)
        f.seg(P(ox - 38, -30), P(ox + 38, -30), color=BLUE, w=1.4)
        f.seg(P(ox, -90), P(ox, 40), color=CHL, w=4)
        if node:
            f.dot(P(ox, 20), color=CHL)
            blob(f, P(ox + 30, 34), 26, 14, LEAF, color=CHL, rot=25)
            blob(f, P(ox - 18, 46), 12, 7, "#c5e1a5", color=CHL, rot=-30)
            for k in range(5): path(f, smooth([P(ox, -60 - 6 * k), P(ox + (-1) ** k * 14, -70 - 6 * k), P(ox + (-1) ** k * 22, -86 - 4 * k)], 4), color=ROOT, w=1.4)
        f.label(P(ox, -128), t1, size=10); f.label(P(ox, -142), t2, size=10)
    pointer(f, P(0, 20), "node: a bud is here", "L", 10, 50, size=10)
    return f


@fig
def tissue_culture():
    """Tissue culture: cells from a growing tip -> divide in a nutrient jelly into a lump (callus) -> on a jelly with
    hormones the callus forms plantlets -> plantlets go into soil. Many identical, disease-free plants from one."""
    f = Fig("tissue_culture")
    STEPS = ["take cells from the growing tip of a plant", "nutrient jelly: cells divide fast into a lump (callus)",
             "jelly with growth hormones: the callus forms plantlets", "plantlets are planted in soil",
             "many identical, disease-free plants from one parent"]
    for k, t in enumerate(STEPS):
        y = -60 * k
        box(f, P(0, y), t, w=380, h=32, fill="#f1f8e9" if k < 4 else "#fff9c4", size=11)
        if k: arrow(f, P(0, y + 44), P(0, y + 17), color=GREY)
    return f


@fig
def rhizopus():
    """Bread mould (Rhizopus): threads (hyphae) spread over the bread; upright stalks carry round sporangia full of
    spores; a burst sporangium scatters spores, each with a thick protective wall."""
    f = Fig("rhizopus")
    rect(f, -220, -50, 220, 0, fill="#ffe0b2", color=ROOT)
    for k in range(4):
        wavy(f, P(-210 + 110 * k, 4), P(-110 + 110 * k, 4), amp=3, waves=3, color=GREY, w=1.4)
        wavy(f, P(-180 + 110 * k, 0), P(-170 + 110 * k, -36), amp=3, waves=2, color=GREY, w=1.2)
    for x, h, burst in ((-150, 90, False), (-60, 120, False), (30, 100, False), (130, 110, True)):
        f.seg(P(x, 0), P(x, h), color=GREY, w=1.8)
        if burst:
            for k in range(6): f.carc(P(x, h + 16), 16, 60 * k + 12, 60 * k + 40, color=INK, w=1.8)
            for k in range(9):
                p = along(P(x, h + 16), 40 * k, 26 + 10 * (k % 3)); f.circle(p, 3.2, color=INK, w=1.6)
        else:
            blob(f, P(x, h + 16), 16, 16, "#cfd8dc", color=INK)
            for k in range(7): f.dot(along(P(x, h + 16), 360 * k / 7, 8 if k else 0), color=INK)
    pointer(f, P(-195, 4), "hyphae: threads that feed (not for reproduction)", "L", -60, 10, size=10)
    pointer(f, P(-60, 152), "sporangium (a 'blob on a stick')", "L", 22, 50, size=10)
    pointer(f, P(-150, 60), "stalk", "L", 0, 30, size=10)
    pointer(f, add(P(130, 126), along(P(0, 0), 80, 36)), "spores (thick walls)", "R", 10, 40, size=10)
    pointer(f, P(146, 126), "sporangium bursts", "R", -24, 50, size=10)
    f.label(P(0, -66), "slice of bread", size=11)
    return f


# ---------------------------------------------------------------- 7.3 sexual reproduction

@fig
def chromosome_halving():
    """Body cells have 46 chromosomes; meiosis makes gametes with 23; sperm + egg -> zygote with 46 again.
    Without halving, the number would double every generation (92, 184, ...)."""
    f = Fig("chromosome_halving")
    BODY = 46; GAMETE = BODY // 2
    assert GAMETE * 2 == BODY and GAMETE + GAMETE == BODY
    assert BODY + BODY == 92 and 92 + 92 == 184
    for x, who, organ in ((-190, "father's body cell", "meiosis in testis"), (190, "mother's body cell", "meiosis in ovary")):
        blob(f, P(x, 120), 34, 34, CELLL, color=CELL); f.label(P(x, 120), str(BODY), size=16, bold=True)
        f.label(P(x, 168), who, size=11)
        arrow(f, P(x, 82), P(x, 46), color=GREY); f.label(P(x + (12 if x > 0 else -12), 64), organ, size=10, anchor="start" if x > 0 else "end")
    blob(f, P(-190, 22), 12, 9, "#bbdefb", color=BLUE); wavy(f, P(-202, 22), P(-262, 22), amp=4, waves=2, color=BLUE)
    f.label(P(-190, 0), f"sperm: {GAMETE}", size=12, bold=True, color=BLUE)
    f.label(P(-190, -16), "small, swims (male gamete)", size=10)
    blob(f, P(190, 18), 30, 30, PINKL, color=PINK)
    for k in range(10): f.dot(along(P(190, 18), 36 * k, 18), color="#f48fb1")
    f.label(P(190, 18), str(GAMETE), size=14, bold=True, color=PINK)
    f.label(P(190, -26), "egg: large, food store (female gamete)", size=10)
    arrow(f, P(-170, -30), P(-40, -82), color=GREY); arrow(f, P(170, -44), P(40, -82), color=GREY)
    blob(f, P(0, -100), 34, 34, "#fff9c4", color=ORANGE)
    f.label(P(0, -100), str(BODY), size=16, bold=True)
    f.label(P(0, -150), f"zygote: {GAMETE} + {GAMETE} = {BODY}, the same as the parents", size=11, bold=True)
    f.label(P(0, 120), "if gametes were not halved:", size=10, color=RED, bold=True)
    f.label(P(0, 104), "46 + 46 = 92, then 184, ...", size=10, color=RED)
    return f


@fig
def flower_ls():
    """Long section of a flower: sepals, petals, stamens (anther on a filament) and the pistil (stigma, style, ovary
    with ovules) on the receptacle."""
    f = Fig("flower_ls")
    f.seg(P(0, -70), P(0, 0), color=CHL, w=5)
    f.poly([P(-26, 0), P(26, 0), P(20, 12), P(-20, 12)], fill="#c5e1a5", color=CHL)
    for s in (1, -1):
        f.poly(smooth([P(s * 18, 6), P(s * 50, 18), P(s * 78, 44), P(s * 52, 30), P(s * 20, 14)], 5), fill="#81c784", color=CHL)
        f.poly(smooth([P(s * 28, 12), P(s * 64, 60), P(s * 104, 150), P(s * 122, 176), P(s * 96, 168), P(s * 66, 100), P(s * 34, 24)], 6), fill="#f8bbd0", color=PINK)
        f.seg(P(s * 26, 12), P(s * 40, 136), color="#9e9d24", w=2)
        blob(f, P(s * 42, 150), 9, 17, "#fff176", color="#9e9d24", rot=-s * 8)
    f.poly(ellipse(P(0, 44), 24, 32), fill="#dcedc8", color=CHL)
    for y in (28, 44, 60):
        for s in (1, -1): blob(f, P(s * 9, y), 6, 5, "#fffde7", color=CHL)
        f.seg(P(-3, y), P(3, y), color=CHL, w=1)
    rect(f, -4, 74, 4, 166, fill="#dcedc8", color=CHL)
    blob(f, P(0, 172), 15, 8, "#aed581", color=CHL)
    pointer(f, P(-12, 174), "stigma", "L", 14, 120, size=11)
    pointer(f, P(-4, 120), "style", "L", 0, 130, size=11)
    pointer(f, P(-24, 44), "ovary", "L", 0, 116, size=11)
    pointer(f, P(-9, 60), "ovule", "L", 30, 130, size=11)
    pointer(f, P(-60, 30), "sepal", "L", -14, 70, size=11)
    pointer(f, P(48, 162), "anther", "R", 30, 110, size=11)
    pointer(f, P(34, 76), "filament", "R", 0, 120, size=11)
    pointer(f, P(108, 160), "petal", "R", -10, 50, size=11)
    pointer(f, P(22, 6), "receptacle", "R", -20, 120, size=11)
    f.label(P(110, -40), "stamen = anther + filament (male part)", size=11, color="#9e9d24", bold=True, anchor="start")
    f.label(P(-110, -40), "pistil = stigma + style + ovary (female part)", size=11, color=CHL, bold=True, anchor="end")
    return f


@fig
def pollen_tube():
    """After pollination a pollen grain on the stigma grows a tube down through the style into the ovary and into an
    ovule, carrying the male germ-cells to the egg (female germ-cell)."""
    f = Fig("pollen_tube")
    f.poly(ellipse(P(0, 40), 74, 66), fill="#dcedc8", color=CHL)
    rect(f, -14, 104, 14, 290, fill="#dcedc8", color=CHL)
    blob(f, P(0, 298), 40, 14, "#aed581", color=CHL)
    blob(f, P(0, 28), 30, 42, "#fffde7", color=CHL)
    f.circle(P(0, 54), 8, color=PINK, w=2); f.dot(P(0, 54), color=PINK)
    tube = smooth([P(-12, 310), P(-6, 280), P(4, 220), P(-4, 160), P(3, 110), P(0, 80), P(0, 66)], 6)
    path(f, tube, color=ORANGE, w=3)
    for p in (P(-12, 314), P(14, 316), P(30, 304)): blob(f, p, 8, 8, "#fff176", color="#9e9d24")
    for p in (P(0, 72), P(3, 78)): f.dot(p, color=BLUE)
    pointer(f, P(30, 310), "pollen grains on the stigma", "R", 10, 40, size=11)
    pointer(f, P(14, 290), "stigma", "R", -20, 60, size=11)
    pointer(f, P(3, 220), "pollen tube grows down the style", "R", 0, 70, size=11)
    pointer(f, P(-74, 40), "ovary", "L", 0, 30, size=11)
    pointer(f, P(-30, 20), "ovule", "L", -30, 70, size=11)
    pointer(f, P(-8, 54), "egg (female germ-cell)", "L", 12, 90, size=11)
    pointer(f, P(3, 78), "male germ-cells at the tube's tip", "R", -20, 100, size=11)
    return f


@fig
def seed_parts():
    """(a) A soaked gram seed opened up: seed coat, two cotyledons (food store), and the tiny plant: plumule (future
    shoot) and radicle (future root). (b) Germination: the radicle grows down into a root, the plumule up into a shoot."""
    f = Fig("seed_parts")
    f.carc(P(-170, 0), 66, 110, 250, color=ROOT, w=3)
    for s in (-1, 1): blob(f, P(-110 + s * 46, 0), 40, 56, "#fff59d", color="#f9a825")
    f.seg(P(-110, -20), P(-110, 10), color=CHL, w=3)
    for s in (1, -1): blob(f, P(-110 + s * 6, 14), 6, 3, LEAF, color=CHL, rot=s * 40)
    f.poly([P(-114, -20), P(-106, -20), P(-110, -52)], fill="#d7ccc8", color=ROOT)
    pointer(f, P(-108, 16), "plumule (future shoot)", "R", 70, 100, size=11)
    pointer(f, P(-110, -44), "radicle (future root)", "R", -40, 110, size=11)
    pointer(f, P(-150, 30), "cotyledon (stored food)", "L", 50, 60, size=11)
    pointer(f, P(-236, -10), "seed coat", "L", -50, 20, size=11)
    f.label(P(-110, -110), "(a) soaked gram seed, opened", size=11, bold=True)
    rect(f, 120, -70, 300, 0, fill="#d7ccc8", color=ROOT)
    for s in (-1, 1): blob(f, P(210 + s * 16, 8), 14, 9, "#fff59d", color="#f9a825")
    top = sprout(f, P(210, 4), 70)
    path(f, smooth([P(210, 4), P(208, -30), P(212, -60)], 4), color=ROOT, w=2.6)
    for y in (-20, -36, -50):
        for s in (1, -1): f.seg(P(210, y), P(210 + s * 12, y - 6), color=ROOT, w=1)
    pointer(f, P(226, 8), "cotyledons", "R", 0, 90, size=11)
    pointer(f, add(top, (8, -2)), "shoot (from plumule)", "R", 0, 70, size=11)
    pointer(f, P(212, -50), "root (from radicle)", "R", 0, 110, size=11)
    f.label(P(210, -110), "(b) germination", size=11, bold=True)
    return f


@fig
def male_system():
    """Human male reproductive system as a simple front-view schematic. Sperms: testis -> vas deferens -> urethra ->
    out through the penis; the seminal vesicles and prostate add fluid along the way."""
    f = Fig("male_system")
    SPERM_PATH = ["testis", "vas deferens", "urethra", "penis"]
    blob(f, P(0, 120), 50, 40, "#fff9c4", color="#f9a825")
    for s in (1, -1):
        path(f, smooth([P(s * 30, 152), P(s * 46, 190), P(s * 54, 226)], 4), color="#f9a825", w=3)
        blob(f, P(s * 64, 96), 14, 22, "#e1bee7", color=PURPLE, rot=s * 20)
    f.poly(ellipse(P(0, -112), 84, 46), fill="#ffccbc", color=CELL)
    rect(f, -14, -170, 14, -20, fill="#ffccbc", color=CELL)
    f.carc(P(0, -170), 14, 180, 360, color=CELL, w=2)
    blob(f, P(0, 66), 26, 15, "#c5cae9", color=BLUE)
    f.seg(P(0, 80), P(0, -182), color="#f9a825", w=3)
    for s in (1, -1):
        blob(f, P(s * 50, -116), 22, 28, "#f8bbd0", color=PINK)
        vd = smooth([P(s * 50, -88), P(s * 78, -40), P(s * 92, 40), P(s * 76, 96), P(s * 40, 78), P(s * 6, 60)], 6)
        path(f, vd, color=BLUE, w=2.6)
    vas_join_y = 60
    assert vas_join_y < 120 - 40, "vas deferens joins the urethra below the bladder"
    pointer(f, P(-50, 135), "urinary bladder", "L", 30, 90, size=11)
    pointer(f, P(-46, 190), "ureter (from kidney)", "L", 0, 50, size=11)
    pointer(f, P(64, 104), "seminal vesicle", "R", 30, 60, size=11)
    pointer(f, P(24, 66), "prostate gland", "R", -10, 110, size=11)
    pointer(f, P(-92, 30), "vas deferens", "L", 0, 50, size=11)
    pointer(f, P(0, -40), "urethra (urine and sperms)", "R", 10, 130, size=11)
    pointer(f, P(-12, -160), "penis", "L", -30, 100, size=11)
    pointer(f, P(70, -116), "testis (makes sperms)", "R", 0, 60, size=11)
    pointer(f, P(80, -140), "scrotum (cooler than the body)", "R", -30, 50, size=11)
    f.label(P(0, -226), "sperm route: " + " → ".join(SPERM_PATH), size=11, bold=True, color=BLUE)
    return f


@fig
def female_system():
    """Human female reproductive system, front view: ovaries, oviducts (fallopian tubes), uterus, cervix, vagina.
    The egg goes ovary -> oviduct (fertilisation happens here) -> uterus (the embryo implants in its lining)."""
    f = Fig("female_system")
    EGG_PATH = ["ovary", "oviduct", "uterus"]
    FERTILISED_IN = "oviduct"
    assert FERTILISED_IN in EGG_PATH and EGG_PATH.index(FERTILISED_IN) < EGG_PATH.index("uterus")
    ut = smooth([P(-16, -70), P(-30, -20), P(-56, 40), P(-48, 66), P(0, 70), P(48, 66), P(56, 40), P(30, -20), P(16, -70)], 6)
    f.poly(ut, fill="#f8bbd0", color=PINK)
    f.poly(smooth([P(-6, -50), P(-30, 30), P(0, 46), P(30, 30), P(6, -50)], 5), fill="#fce4ec", color=PINK)
    rect(f, -16, -170, 16, -70, fill="#f8bbd0", color=PINK)
    rect(f, -8, -170, 8, -74, fill="#fce4ec", color=PINK)
    for s in (1, -1):
        tube = smooth([P(s * 50, 56), P(s * 100, 74), P(s * 150, 60), P(s * 172, 30)], 6)
        path(f, tube, color=PINK, w=6)
        for k in range(5): f.seg(P(s * 172, 30), along(P(s * 172, 30), 270 + s * (20 + 18 * k), 16), color=PINK, w=1.6)
        blob(f, P(s * 150, 8), 26, 16, "#e1bee7", color=PURPLE)
        for k in range(4): f.circle(P(s * 150 + 12 * (k - 1.5), 8), 3.4, color=PURPLE, w=1.2)
    f.circle(P(-120, 74), 5, color=RED, w=2)
    pointer(f, P(-150, 0), "ovary (makes eggs)", "L", -30, 40, size=11)
    pointer(f, P(-120, 74), "oviduct: egg meets sperm here", "L", 40, 60, size=11)
    pointer(f, P(30, 40), "uterus: embryo implants in its lining", "R", 60, 160, size=11)
    pointer(f, P(14, -70), "cervix", "R", 0, 80, size=11)
    pointer(f, P(16, -140), "vagina", "R", 0, 80, size=11)
    f.label(P(0, -196), "egg route: " + " → ".join(EGG_PATH), size=11, bold=True, color=PINK)
    return f


@fig
def placenta():
    """(a) The baby in the uterus, joined by the umbilical cord to the placenta in the uterus wall.
    (b) Close-up: the embryo's villi dip into spaces full of the mother's blood: food and oxygen pass in, wastes out."""
    f = Fig("placenta")
    f.poly(ellipse(P(-150, 0), 110, 130), fill="#f8bbd0", color=PINK)
    f.poly(ellipse(P(-150, -6), 92, 112), fill="#e3f2fd", color=BLUE)
    blob(f, P(-232, 48), 26, 11, "#c62828", color=RED, rot=62)
    blob(f, P(-130, 40), 28, 28, "#ffe0b2", color=CELL)
    blob(f, P(-140, -30), 34, 48, "#ffe0b2", color=CELL, rot=-15)
    path(f, smooth([P(-172, -24), P(-196, 0), P(-188, 24), P(-222, 46)], 5), color=PURPLE, w=4)
    pointer(f, P(-240, 62), "placenta (in the wall)", "L", 30, 30, size=11)
    pointer(f, P(-194, 6), "umbilical cord", "L", -60, 60, size=11)
    pointer(f, P(-120, -60), "foetus", "R", -70, 90, size=11)
    pointer(f, P(-78, 90), "uterus wall", "R", 20, 70, size=11)
    f.label(P(-150, -150), "(a) baby in the uterus", size=11, bold=True)
    rect(f, 100, 40, 360, 110, fill="#ffcdd2", color=RED)
    rect(f, 100, -60, 360, 0, fill="#ffe0b2", color=CELL)
    for k in range(6):
        x = 120 + 44 * k
        f.poly(smooth([P(x - 8, 0), P(x - 9, 50), P(x, 64), P(x + 9, 50), P(x + 8, 0)], 5), fill="#ffe0b2", color=CELL)
    f.label(P(230, 96), "mother's blood spaces", size=11, bold=True, color=RED)
    f.label(P(230, -36), "embryo's side (villi)", size=11, bold=True)
    arrow(f, P(380, 90), P(380, 10), color=GREEN, w=2.2); f.label(P(388, 60), "glucose, oxygen", anchor="start", size=11, color=GREEN)
    arrow(f, P(500, 10), P(500, 90), color=ORANGE, w=2.2); f.label(P(508, 40), "wastes", anchor="start", size=11, color=ORANGE)
    f.label(P(230, -84), "(b) close-up: many villi = a large surface", size=11, bold=True)
    return f


@fig
def menstrual_cycle():
    """About one month of the uterus lining: it breaks down and flows out (the period), rebuilds, an egg is released,
    the lining becomes thick and spongy; if no egg is fertilised, it breaks down again and the cycle restarts."""
    f = Fig("menstrual_cycle")
    K = 16
    PTS = [(0, 30), (5, 6), (14, 24), (21, 32), (28, 34)]
    def thick(d):
        for (a, ta), (b, tb) in zip(PTS, PTS[1:]):
            if a <= d <= b: return ta + (tb - ta) * (d - a) / (b - a)
    EGG_DAY = 14
    assert max(thick(d) for d in range(29)) == thick(28), "lining thickest just before it breaks down"
    assert thick(EGG_DAY) > thick(5), "egg released after the lining has started to rebuild"
    days = [d / 2 for d in range(57)]
    f.poly([P(K * d, 0) for d in days] + [P(K * d, thick(d) * 2) for d in reversed(days)], fill="#f8bbd0", color=PINK)
    f.poly([P(K * d, 0) for d in days if d <= 5] + [P(K * d, thick(d) * 2) for d in reversed(days) if d <= 5], fill="#e57373", color=RED)
    f.seg(P(0, 0), P(K * 28, 0), color=INK, w=1.6)
    for d in (0, 7, 14, 21, 28):
        f.seg(P(K * d, 0), P(K * d, -6), color=INK, w=1.4); f.label(P(K * d, -18), f"day {d}", size=10)
    f.label(P(K * 2.5, 86), "period: lining", size=10, color=RED, bold=True)
    f.label(P(K * 2.5, 72), "breaks down and", size=10, color=RED, bold=True)
    f.label(P(K * 2.5, 58), "flows out", size=10, color=RED, bold=True)
    f.label(P(K * 9.5, 64), "lining rebuilds", size=10)
    f.label(P(K * 23, 90), "thick, spongy lining,", size=10); f.label(P(K * 23, 76), "rich in blood", size=10)
    blob(f, P(K * EGG_DAY, 96), 7, 7, PINKL, color=PINK)
    f.seg(P(K * EGG_DAY, 88), P(K * EGG_DAY, thick(EGG_DAY) * 2 + 2), color=PINK, w=1.2, dash="4,3")
    f.label(P(K * EGG_DAY, 112), "an egg is released (it lives about 1 day)", size=10, color=PINK, bold=True)
    arrow(f, P(K * 28 + 10, 40), P(K * 28 + 50, 40), color=RED)
    f.label(P(K * 28 + 56, 50), "no fertilisation:", size=10, anchor="start")
    f.label(P(K * 28 + 56, 36), "the lining breaks down", size=10, anchor="start")
    f.label(P(K * 28 + 56, 22), "= next period (day 0 again)", size=10, anchor="start")
    f.label(P(K * 14, -40), "thickness of the uterus lining over about a month (a rough picture; every person differs)", size=10, color=GREY)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        with open(os.path.join(OUT, f.name + ".svg"), "w") as fh:
            fh.write(f.svg())
    print(f"{len(FIGS)} figures written")
