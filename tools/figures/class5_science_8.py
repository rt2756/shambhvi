"""Figures for class 5 science Ch 8, Clothes: how things are made. Our own drawings.
The paper-mat weave is drawn cell by cell from the over/under rule: each crossing is the opposite of the ones
beside it in the same row and column (asserted), which is what locks the strips together. The silk moth's life
cycle goes egg -> caterpillar -> cocoon -> moth -> egg (asserted a closed loop of four). The running stitch has
equal stitches and gaps (asserted A-B = B-C = C-D). The fibre tree sorts each fibre by its source (asserted
every fibre is either natural or made by people, never both)."""
from class5_science_kit import *

OUT = out_dir(8)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn


def over(r, c):
    """True when the across (yellow) strip passes OVER the up-down (blue) strip at row r, column c."""
    return (r + c) % 2 == 0


@fig
def paper_weave():
    f = Fig("paper_weave")
    n, s = 6, 30
    for r in range(n):
        for c in range(n):
            if c + 1 < n: assert over(r, c) != over(r, c + 1)
            if r + 1 < n: assert over(r, c) != over(r + 1, c)
    for r in range(n):
        for c in range(n):
            x, y = c * s, -r * s
            rect(f, x, y - s, x + s, y, fill="#fff176" if over(r, c) else "#64b5f6", color="#455a64")
    for c in range(n): f.seg(P(c * s + s / 2, 8), P(c * s + s / 2, 30), color="#1e88e5", w=6)
    rect(f, -10, 30, n * s + 10, 40, fill="#bdbdbd")
    f.label(P(n * s / 2, 52), "blue strips taped at the top", size=11)
    f.label(P(n * s + 14, -s / 2), "yellow goes over, under, over, under…", anchor="start", size=11, bold=True)
    f.label(P(n * s + 14, -3 * s / 2), "and the next row starts the opposite way", anchor="start", size=11, bold=True)
    return f


@fig
def spinning():
    f = Fig("spinning")
    blob(f, P(0, 0), 45, 38, "#fafafa", color=GREY)
    for k in range(12):
        a = 30 * k
        f.seg(along(P(0, 0), a, 10), along(P(0, 0), a + 20, 38), color="#cfd8dc", w=1)
    f.label(P(0, -56), "cotton: loose, short fibres", size=11, bold=True)
    for k in range(9):
        x = 50 + k * 18
        f.seg(P(x, 6), P(x + 14, -6), color="#9e9e9e", w=2.4)
    f.seg(P(48, 0), P(212, 0), color="#bdbdbd", w=1)
    f.label(P(130, 26), "pull out and twist: fibres grip each other", size=11, bold=True)
    rect(f, 230, -8, 380, 8, fill="#ffcc80")
    for k in range(8): f.seg(P(240 + k * 8, -10), P(246 + k * 8, 10), color="#757575", w=2)
    f.label(P(305, -28), "wind the thread on a pencil", size=11, bold=True)
    return f


STAGES = ["eggs", "caterpillar (silkworm) eats mulberry leaves", "cocoon of silk thread", "silk moth"]
NEXT = {0: 1, 1: 2, 2: 3, 3: 0}


@fig
def silk_cycle():
    f = Fig("silk_cycle")
    seen, k = [], 0
    for _ in range(4):
        seen.append(k); k = NEXT[k]
    assert k == 0 and sorted(seen) == [0, 1, 2, 3]
    pos = [P(0, 120), P(220, 0), P(0, -120), P(-220, 0)]
    for i, (st, c) in enumerate(zip(STAGES, pos)):
        box(f, c, f"{i + 1}. {st}", w=300 if i == 1 else 170, h=34, fill=["#fff9c4", LEAF, "#fafafa", "#e1bee7"][i], size=11)
    for i in range(4):
        a, b = pos[i], pos[NEXT[i]]
        arrow(f, along(a, dirto(a, b), 80), along(b, dirto(b, a), 80), color=GREEN, w=2)
    f.label(P(0, 170), "life cycle of the silk moth", size=13, bold=True)
    f.label(P(0, -160), "silk is taken from the cocoon, put in hot water and unwound", size=11)
    return f


@fig
def running_stitch():
    f = Fig("running_stitch")
    rect(f, 0, 0, 380, 90, fill="#e3f2fd")
    pts = [20 + 40 * k for k in range(9)]
    gaps = [b - a for a, b in zip(pts, pts[1:])]
    assert len(set(gaps)) == 1
    for k in range(0, 8, 2):
        f.seg(P(pts[k], 45), P(pts[k + 1], 45), color=RED, w=4)
        f.seg(P(pts[k + 1], 45), P(pts[k + 2], 45), color="#ef9a9a", w=1.5, dash="3,4")
    for k, lab in enumerate("ABCD"):
        f.dot(P(pts[k], 45)); f.label(P(pts[k], 62), lab, size=12, bold=True)
    for k, t in ((0, "up"), (1, "down"), (2, "up"), (3, "down")):
        f.label(P(pts[k], 28), t, size=10, color=GREY)
    f.label(P(190, -16), "solid = thread on top; dotted = thread underneath", size=11)
    f.label(P(190, -32), "every stitch and every gap the same length", size=11, bold=True)
    return f


FIBRES = {"natural, from plants": ["cotton", "jute", "linen (flax)", "bamboo", "coir (coconut)"],
          "natural, from animals": ["wool (sheep, goat)", "silk (silk moth)", "pashmina (Changthangi goat)"],
          "made by people (synthetic)": ["nylon", "polyester", "terylene", "acrylic"],
          "made by people from wood pulp": ["rayon"]}


@fig
def fibre_tree():
    f = Fig("fibre_tree")
    allf = [x for v in FIBRES.values() for x in v]
    assert len(allf) == len(set(allf))
    box(f, P(330, 60), "FIBRES", w=120, h=30, fill="#fff9c4", size=12)
    for i, (k, v) in enumerate(FIBRES.items()):
        x = i * 220
        box(f, P(x, 0), k, w=200, h=30, fill=LEAF if k.startswith("natural") else SKY, size=10)
        f.seg(P(330, 45), P(x, 15), color=GREY, w=1.5)
        for j, name in enumerate(v): f.label(P(x, -32 - j * 22), name, size=13)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
