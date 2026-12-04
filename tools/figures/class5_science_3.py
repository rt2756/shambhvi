"""Figures for class 5 science Ch 3, The mystery of food. Our own drawings.
The microbe-needs picture and the preservation grid come from one table (METHODS: which of moisture, air and
warmth each method takes away); every method is asserted to remove at least one need, which is the whole
reason it works. The jaw has 2 incisors, 1 canine, 2 premolars and 3 molars on each side (asserted 16 in the
upper jaw, 32 in all for an adult). The idli batter is drawn rising to about double its height (asserted)."""
from class5_science_kit import *

OUT = out_dir(3)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

NEEDS = ["moisture", "air", "warmth"]
METHODS = [("sun-drying", {"moisture"}), ("covering with oil", {"air"}), ("fridge / freezer", {"warmth"}),
           ("salt or sugar", {"moisture"}), ("airtight cans and packs", {"air"}), ("boiling butter into ghee", {"moisture"})]


@fig
def microbe_needs():
    f = Fig("microbe_needs")
    pos = [P(0, 150), P(-150, -40), P(150, -40)]
    for n, c in zip(NEEDS, pos): box(f, c, n, w=120, h=34, fill=WATER if n == "moisture" else SKY if n == "air" else SAND, size=12)
    for k in range(3):
        a, b = pos[k], pos[(k + 1) % 3]
        f.seg(along(a, dirto(a, b), 40), along(b, dirto(b, a), 40), color=GREY, w=2)
    blob(f, P(0, 40), 34, 26, "#c5e1a5", color=GREEN)
    for (x, y) in ((-12, 46), (8, 36), (14, 52), (-6, 30)): f.dot(P(x, y), color=GREEN)
    f.label(P(0, 40), "microbes", size=11, bold=True)
    f.label(P(0, -84), "take away ANY ONE of the three and microbes cannot grow", size=12, bold=True, color=RED)
    return f


@fig
def preserve_grid():
    f = Fig("preserve_grid")
    cw, rh = 110, 30
    for j, n in enumerate(NEEDS): f.label(P(250 + j * cw, 20), "takes away " + n, size=10, bold=True)
    for i, (m, gone) in enumerate(METHODS):
        assert gone and gone <= set(NEEDS), m
        y = -i * rh
        f.label(P(0, y - 10), m, anchor="start", size=11, bold=True)
        for j, n in enumerate(NEEDS):
            rect(f, 195 + j * cw, y - 25, 195 + (j + 1) * cw, y + 5, fill="#c8e6c9" if n in gone else "#ffffff", color=GREY)
            if n in gone: f.label(P(250 + j * cw, y - 10), "✓", size=13, bold=True, color=GREEN)
    return f


@fig
def tomato_drying():
    f = Fig("tomato_drying")
    for i, (name, r, col) in enumerate([("fresh slices: juicy", 30, "#e53935"), ("after a few sunny days: dry, shrunk, leathery", 20, "#8e2a1e")]):
        ox = i * 280
        rect(f, ox - 10, -10, ox + 230, 0, fill=ROCK)
        for k in range(3):
            c = P(ox + 40 + k * 75, r + 2)
            blob(f, c, r, r * 0.9, col)
            for a in (90, 210, 330): blob(f, along(c, a, r * 0.45), r * 0.18, r * 0.12, "#ffe082", color="#ffe082", rot=a)
        f.label(P(ox + 110, -30), name, size=11, bold=True)
    sun(f, P(240, 110), r=14)
    return f


@fig
def butter_ghee():
    f = Fig("butter_ghee")
    steps = ["1. heat butter", "2. water separates out", "3. water evaporates", "4. ghee: almost no water left"]
    water = [3, 3, 1, 0]
    assert water == sorted(water, reverse=True) and water[-1] == 0
    for k, (s, w) in enumerate(zip(steps, water)):
        ox = k * 170
        f.poly([P(ox, 0), P(ox + 110, 0), P(ox + 120, 60), P(ox - 10, 60)], fill="#ffffff")
        rect(f, ox + 2, 2, ox + 108, 40, fill="#fff59d" if k < 3 else "#ffd54f", color="#fbc02d")
        for d in range(w): drop(f, P(ox + 20 + d * 30, 20), r=5)
        if k in (1, 2):
            for d in range(3 - w): arrow(f, P(ox + 30 + d * 25, 62), P(ox + 30 + d * 25, 92), color=GREY, w=1.4, head=5)
        for x in (25, 55, 85): f.seg(P(ox + x, -6), P(ox + x, -16), color=ORANGE, w=3)
        f.label(P(ox + 55, -32), s, size=11, bold=True)
        if k < 3: arrow(f, P(ox + 125, 30), P(ox + 155, 30))
    return f


@fig
def idli_batter():
    f = Fig("idli_batter")
    h0, h1 = 50, 100
    assert abs(h1 / h0 - 2) < 1e-9
    for i, (name, h) in enumerate([("evening: ground batter", h0), ("next morning: risen, bubbly", h1)]):
        ox = i * 200
        f.poly([P(ox, 0), P(ox + 110, 0), P(ox + 120, 130), P(ox - 10, 130)], fill="#ffffff")
        rect(f, ox + 2, 2, ox + 108 + h / 25, h, fill="#fffde7", color="#fbc02d")
        if i:
            for (x, y, r) in ((20, 30, 5), (50, 60, 4), (80, 40, 6), (35, 80, 4), (90, 85, 3), (60, 20, 3)):
                f.circle(P(ox + x, y), r, color=GREY, w=1.2)
        f.label(P(ox + 55, -18), name, size=11, bold=True)
    arrow(f, P(128, 60), P(182, 60)); f.label(P(155, 44), "overnight", size=10)
    return f


TEETH_SIDE = [("incisor", 2), ("canine", 1), ("premolar", 2), ("molar", 3)]
TCOL = {"incisor": "#bbdefb", "canine": "#ffcdd2", "premolar": "#fff9c4", "molar": "#c8e6c9"}


@fig
def teeth():
    f = Fig("teeth")
    seq = [t for t, n in TEETH_SIDE for _ in range(n)]
    upper = list(reversed(seq)) + seq
    assert len(upper) == 16 and 2 * len(upper) == 32
    n = len(upper)
    for k, t in enumerate(upper):
        a = 180 - 180 * (k + 0.5) / n
        c = P(160 * math.cos(math.radians(a)), 130 * math.sin(math.radians(a)))
        size = {"incisor": 9, "canine": 10, "premolar": 12, "molar": 15}[t]
        blob(f, c, size, size * 0.8, TCOL[t], rot=a)
    for i, (t, cnt) in enumerate(TEETH_SIDE):
        rect(f, -150, -40 - i * 24, -132, -24 - i * 24, fill=TCOL[t])
        job = {"incisor": "cut (bite)", "canine": "tear", "premolar": "crush", "molar": "grind"}[t]
        f.label(P(-124, -32 - i * 24), f"{t}: {job}  ({cnt} on each side)", anchor="start", size=11)
    f.label(P(0, 150), "front", size=11, bold=True)
    f.label(P(0, 40), "upper jaw seen from below", size=11)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
