"""Figures for class 10 science Ch 8, Heredity. Drawn from our own coordinates as labelled schematics.
Checks: in the variation tree every child's DNA is its parent's with exactly one new change, and the four grandchildren
all differ; the Punnett squares are filled by actually combining the gametes, and the counts are asserted (F1 all tall;
F2 1 TT : 2 Tt : 1 tt, i.e. 3 tall : 1 short; dihybrid 9 : 3 : 3 : 1, and the real 315 / 108 / 101 / 32 out of 556
seeds is within 5 seeds of 9/16, 3/16, 3/16, 1/16 of 556); a cell with two chromosome pairs makes exactly four kinds of
germ-cell; X/Y crossing gives two girls and two boys out of four."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, blob, box, ellipse, rrect, pointer, GREY, BLUE, RED, GREEN, ORANGE, PURPLE
from class10_science_7 import rect, wavy, path, smooth, dna_row, GENES, CELL, CELLL, NUC, CHL, LEAF, YELLOW, TEAL, PINK, PINKL

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn


@fig
def variation_tree():
    """One parent -> two children -> four grandchildren. Each generation inherits its parent's DNA plus one new small
    change, so differences build up: the four at the bottom all differ from each other."""
    f = Fig("variation_tree")
    NEW = ["#fbc02d", "#ec407a", "#6d4c41", "#26c6da", "#9ccc65", "#5c6bc0"]
    def child(cols, pos, k):
        c = list(cols); c[pos] = NEW[k]; return c
    g0 = list(GENES)
    g1 = [child(g0, 1, 0), child(g0, 4, 1)]
    g2 = [child(g1[0], 0, 2), child(g1[0], 5, 3), child(g1[1], 2, 4), child(g1[1], 3, 5)]
    for parent, kids in ((g0, g1), (g1[0], g2[:2]), (g1[1], g2[2:])):
        for k in kids: assert sum(a != b for a, b in zip(parent, k)) == 1
    assert len({tuple(k) for k in g2}) == 4 and all(sum(a != b for a, b in zip(g0, k)) == 2 for k in g2)
    pos = {0: [P(0, 0)], 1: [P(-160, -110), P(160, -110)], 2: [P(-240, -220), P(-80, -220), P(80, -220), P(240, -220)]}
    gens = [[g0], g1, g2]
    for gi in (1, 2):
        for k, p in enumerate(pos[gi]):
            par = pos[gi - 1][k // 2]
            f.seg(add(par, (0, -30)), add(p, (0, 30)), color=GREY, w=1.6)
    for gi, ps in pos.items():
        for p, cols in zip(ps, gens[gi]):
            blob(f, p, 50, 28, CELLL, color=CELL); dna_row(f, p, cols)
    f.label(P(0, 44), "parent", size=11, bold=True)
    f.label(P(0, -110), "each child: parent's DNA + 1 new change", size=11)
    f.label(P(0, -270), "grandchildren: 2 changes each (1 inherited + 1 new); all four differ", size=11, bold=True)
    return f


def ear(f, c, free):
    """Side view of an ear on the side of the head (the head is the vertical line on the left)."""
    x0, y0 = c
    f.seg(P(x0 - 20, y0 + 120), P(x0 - 20, y0 - 90), color=CELL, w=2)
    top = [P(x0 - 20, y0 + 70), P(x0 + 10, y0 + 96), P(x0 + 46, y0 + 90), P(x0 + 62, y0 + 56), P(x0 + 58, y0 + 16), P(x0 + 40, y0 - 14)]
    if free:
        low = [P(x0 + 34, y0 - 40), P(x0 + 20, y0 - 58), P(x0 + 2, y0 - 54), P(x0 - 4, y0 - 34), P(x0 - 20, y0 - 22)]
    else:
        low = [P(x0 + 30, y0 - 34), P(x0 + 10, y0 - 48), P(x0 - 20, y0 - 56)]
    pts = smooth(top + low, 6)
    f.poly(pts + [P(x0 - 20, pts[-1][1]), P(x0 - 20, y0 + 70)], fill="#ffe0b2", color=CELL)
    path(f, smooth([P(x0 + 4, y0 + 70), P(x0 + 36, y0 + 74), P(x0 + 44, y0 + 40), P(x0 + 30, y0 + 10), P(x0 + 16, y0 + 20)], 5), color=CELL, w=1.6)


@fig
def earlobes():
    """(a) A free earlobe hangs below the point where the ear joins the head. (b) An attached earlobe joins the side of
    the head directly."""
    f = Fig("earlobes")
    ear(f, P(0, 0), True); ear(f, P(220, 0), False)
    pointer(f, P(14, -54), "lobe hangs free", "R", -30, 50, size=11)
    pointer(f, P(206, -48), "lobe joined to the head", "R", -40, 70, size=11)
    f.label(P(20, -120), "(a) free earlobe", size=12, bold=True)
    f.label(P(240, -120), "(b) attached earlobe", size=12, bold=True)
    return f


def pea(f, base, tall, flower=None):
    h = 110 if tall else 44
    f.seg(base, add(base, (0, h)), color=CHL, w=3)
    for k in range(1, 4 if tall else 2):
        y = base[1] + h * k / (4 if tall else 2)
        for s in (1, -1): blob(f, P(base[0] + s * 11, y), 10, 5, LEAF, color=CHL, rot=s * 25)
    if flower: blob(f, add(base, (0, h + 7)), 7, 7, flower, color=PURPLE if flower != "#ffffff" else GREY)
    f.seg(add(base, (-16, 0)), add(base, (16, 0)), color="#8d6e63", w=3)


def cross(a, b):
    """All offspring genotypes from gametes a x b (lists of strings), each written dominant-first per gene."""
    out = []
    for g in a:
        for h in b:
            out.append("".join("".join(sorted(x + y)) for x, y in zip(g, h)))
    return out


@fig
def monohybrid():
    """Tall TT x short tt -> F1 all Tt (tall). F1 self-pollinated -> F2: TT, Tt, Tt, tt = 3 tall : 1 short
    (genes 1 TT : 2 Tt : 1 tt)."""
    f = Fig("monohybrid")
    F1 = cross(["T"], ["t"])
    assert F1 == ["Tt"]
    F2 = cross(["T", "t"], ["T", "t"])
    assert sorted(F2) == ["TT", "Tt", "Tt", "tt"]
    tall = sum("T" in g for g in F2); assert (tall, 4 - tall) == (3, 1)
    pea(f, P(-150, 230), True); pea(f, P(150, 230), False)
    f.label(P(-150, 210), "tall: TT", size=12, bold=True); f.label(P(150, 210), "short: tt", size=12, bold=True)
    f.label(P(0, 270), "×", size=22, bold=True)
    f.label(P(-150, 192), "gametes: all T", size=10, color=GREY); f.label(P(150, 192), "gametes: all t", size=10, color=GREY)
    f.label(P(-300, 290), "parents", size=12, bold=True, anchor="start")
    arrow(f, P(-120, 180), P(-20, 150), color=GREY); arrow(f, P(120, 180), P(20, 150), color=GREY)
    pea(f, P(0, 30), True)
    f.label(P(0, 12), "F1: all Tt, all tall (no medium plants)", size=12, bold=True)
    f.label(P(-300, 90), "F1", size=12, bold=True, anchor="start")
    f.label(P(0, -6), "self-pollinate: each F1 plant makes T and t gametes, half and half", size=10, color=GREY)
    S, x0, y0 = 70, -70, -40
    f.label(P(x0 - 20, y0 - S), "T", size=14, bold=True, color=BLUE); f.label(P(x0 - 20, y0 - 2 * S), "t", size=14, bold=True, color=BLUE)
    f.label(P(x0 + S / 2, y0 - 16), "T", size=14, bold=True, color=PINK); f.label(P(x0 + 3 * S / 2, y0 - 16), "t", size=14, bold=True, color=PINK)
    for i, gi in enumerate("Tt"):
        for j, gj in enumerate("Tt"):
            g = "".join(sorted(gi + gj))
            assert g in F2
            rect(f, x0 + j * S, y0 - 24 - (i + 1) * S, x0 + (j + 1) * S, y0 - 24 - i * S, fill="#e8f5e9" if "T" in g else "#fff3e0", color=INK)
            f.label(P(x0 + j * S + S / 2, y0 - 24 - i * S - S / 2 + 10), g, size=14, bold=True)
            f.label(P(x0 + j * S + S / 2, y0 - 24 - i * S - S / 2 - 12), "tall" if "T" in g else "short", size=10)
    f.label(P(-300, -100), "F2", size=12, bold=True, anchor="start")
    f.label(P(-300, -116), "(gametes from the", size=10, anchor="start", color=GREY)
    f.label(P(-300, -130), "two F1 parents)", size=10, anchor="start", color=GREY)
    f.label(P(0, -222), "F2: 1 TT : 2 Tt : 1 tt  =  3 tall : 1 short", size=12, bold=True)
    f.label(P(0, -240), "one T is enough for tallness: tall is dominant, short is recessive", size=11)
    return f


PHEN = {(True, True): ("round, yellow", "#fff59d"), (True, False): ("round, green", "#c5e1a5"),
        (False, True): ("wrinkled, yellow", "#ffe0b2"), (False, False): ("wrinkled, green", "#b2dfdb")}


@fig
def dihybrid():
    """Round green RRyy x wrinkled yellow rrYY -> F1 RrYy (round, yellow). F1 x F1: four kinds of gamete each,
    16 squares: 9 round yellow : 3 round green : 3 wrinkled yellow : 1 wrinkled green. Mendel-style counts:
    315 : 108 : 101 : 32 out of 556."""
    f = Fig("dihybrid")
    assert cross(["Ry"], ["rY"]) == ["RrYy"]
    G = ["RY", "Ry", "rY", "ry"]
    F2 = cross(G, G)
    count = {}
    for g in F2:
        k = ("R" in g, "Y" in g); count[k] = count.get(k, 0) + 1
    assert [count[k] for k in ((True, True), (True, False), (False, True), (False, False))] == [9, 3, 3, 1]
    REAL = [315, 108, 101, 32]; N = sum(REAL)
    assert N == 556
    for n, r in zip(REAL, (9, 3, 3, 1)):
        assert abs(n - N * r / 16) < 5   # within 5 seeds of the exact 9:3:3:1 share
    f.label(P(140, 420), "parents: RRyy (round, green)  ×  rrYY (wrinkled, yellow)", size=12, bold=True)
    f.label(P(140, 400), "F1: all RrYy (round, yellow): round and yellow are dominant", size=12, bold=True)
    f.label(P(140, 380), "F1 × F1: each parent makes 4 kinds of gamete, RY, Ry, rY, ry, in equal numbers", size=11, color=GREY)
    S, x0, y0 = 70, 0, 340
    for j, g in enumerate(G):
        f.label(P(x0 + j * S + S / 2, y0 - 6), g, size=13, bold=True, color=PINK)
        f.label(P(x0 - 24, y0 - 20 - j * S - S / 2), g, size=13, bold=True, color=BLUE)
    for i, gi in enumerate(G):
        for j, gj in enumerate(G):
            g = cross([gi], [gj])[0]
            name, col = PHEN[("R" in g, "Y" in g)]
            rect(f, x0 + j * S, y0 - 20 - (i + 1) * S, x0 + (j + 1) * S, y0 - 20 - i * S, fill=col, color=INK)
            f.label(P(x0 + j * S + S / 2, y0 - 20 - i * S - S / 2), g, size=12, bold=True)
    for k, (key, real) in enumerate(zip(((True, True), (True, False), (False, True), (False, False)), REAL)):
        name, col = PHEN[key]; y = y0 - 60 - 56 * k
        rect(f, 320, y - 14, 348, y + 14, fill=col, color=INK)
        f.label(P(358, y + 6), f"{name}: {count[key]} of 16", size=12, bold=True, anchor="start")
        f.label(P(358, y - 10), f"real count: {real} of {N} seeds", size=11, anchor="start")
    f.label(P(140, -16), "9 : 3 : 3 : 1: shape and colour are inherited independently", size=12, bold=True)
    return f


@fig
def gene_to_trait():
    """How a gene controls height: gene -> enzyme -> amount of growth hormone -> height. An altered gene makes a less
    efficient enzyme, so less hormone and a short plant."""
    f = Fig("gene_to_trait")
    rows = [("gene works normally", "efficient enzyme", "lots of growth hormone", "tall plant", True),
            ("gene altered", "less efficient enzyme", "less growth hormone", "short plant", False)]
    for r, (a, b, c, d, tall) in enumerate(rows):
        y = -150 * r
        for k, t in enumerate((a, b, c)):
            box(f, P(200 * k, y), t, w=160, h=34, fill="#e3f2fd" if tall else "#fff3e0", size=11)
            arrow(f, P(200 * k + 84, y), P(200 * k + 116, y), color=INK)
        pea(f, P(640, y - 55), tall)
        f.label(P(640, y - 74), d, size=12, bold=True)
    for k, t in enumerate(("gene (a piece of DNA)", "the protein it makes", "what the protein controls")):
        f.label(P(200 * k, 40), t, size=11, color=GREY)
    return f


@fig
def chromosome_sorting():
    """A body cell with two chromosome pairs: one carries the seed-shape gene (R or r), the other the seed-colour gene
    (Y or y). Each germ-cell takes one chromosome from each pair, either way round, so four kinds of germ-cell form
    equally: RY, Ry, rY, ry. That is why the two traits are inherited independently."""
    f = Fig("chromosome_sorting")
    def chromo(c, letter, col, L=60):
        f.poly(rrect(c[0] - 7, c[1] - L / 2, c[0] + 7, c[1] + L / 2, 6), fill=col, color=INK)
        f.label(add(c, (0, -L / 2 - 12)), letter, size=13, bold=True)
    blob(f, P(0, 0), 120, 82, CELLL, color=CELL)
    chromo(P(-55, 10), "R", "#90caf9"); chromo(P(-30, 10), "r", "#f48fb1")
    chromo(P(30, 10), "Y", "#90caf9", 44); chromo(P(55, 10), "y", "#f48fb1", 44)
    f.label(P(-42, 54), "shape pair", size=10); f.label(P(42, 54), "colour pair", size=10)
    f.label(P(0, 98), "body cell (RrYy): two copies of each chromosome, blue from one parent, pink from the other", size=11, bold=True)
    KINDS = [(a, b) for a in ("R", "r") for b in ("Y", "y")]
    assert len(KINDS) == 4 and len(set(KINDS)) == 4
    for k, (a, b) in enumerate(KINDS):
        c = P(-270 + 180 * k, -190)
        blob(f, c, 54, 54, CELLL, color=CELL)
        chromo(add(c, (-14, 12)), a, "#90caf9" if a == "R" else "#f48fb1")
        chromo(add(c, (14, 12)), b, "#90caf9" if b == "Y" else "#f48fb1", 44)
        f.label(add(c, (0, -70)), f"germ-cell {a}{b}", size=11, bold=True)
        arrow(f, P(0, -84), add(c, (0, 58)), color=GREY, w=1.4)
    f.label(P(0, -286), "one chromosome from each pair, either one: 2 × 2 = 4 kinds, in equal numbers", size=11, bold=True)
    return f


@fig
def sex_determination():
    """Mother XX gives an X in every egg; father XY gives X or Y. X + X -> girl; X + Y -> boy: half and half."""
    f = Fig("sex_determination")
    eggs, sperms = ["X", "X"], ["X", "Y"]
    kids = [e + s for e in eggs for s in sperms]
    girls = sum(k == "XX" for k in kids); boys = sum(k == "XY" for k in kids)
    assert (girls, boys) == (2, 2)
    blob(f, P(-180, 200), 44, 44, PINKL, color=PINK); f.label(P(-180, 200), "XX", size=16, bold=True)
    blob(f, P(180, 200), 44, 44, "#bbdefb", color=BLUE); f.label(P(180, 200), "XY", size=16, bold=True)
    f.label(P(-180, 258), "mother", size=12, bold=True); f.label(P(180, 258), "father", size=12, bold=True)
    for k, e in enumerate(eggs):
        c = P(-230 + 100 * k, 90); blob(f, c, 24, 24, PINKL, color=PINK); f.label(c, e, size=14, bold=True)
        arrow(f, P(-180, 152), add(c, (0, 28)), color=GREY, w=1.4)
    for k, s in enumerate(sperms):
        c = P(130 + 100 * k, 90); blob(f, c, 16, 12, "#bbdefb", color=BLUE); wavy(f, add(c, (16, 0)), add(c, (50, 0)), amp=4, waves=2, color=BLUE)
        f.label(c, s, size=13, bold=True)
        arrow(f, P(180, 152), add(c, (0, 18)), color=GREY, w=1.4)
    f.label(P(-180, 50), "eggs: always X", size=11); f.label(P(180, 50), "sperms: half X, half Y", size=11)
    S, x0, y0 = 90, -90, -10
    for j, sp in enumerate(sperms):
        f.label(P(x0 + j * S + S / 2, y0), "sperm " + sp, size=12, bold=True, color=BLUE)
    for i, e in enumerate(eggs):
        f.label(P(x0 - 40, y0 - 14 - i * S - S / 2), "egg " + e, size=12, bold=True, color=PINK)
        for j, sp in enumerate(sperms):
            kid = e + sp; assert kid in kids
            girl = kid == "XX"
            rect(f, x0 + j * S, y0 - 14 - (i + 1) * S, x0 + (j + 1) * S, y0 - 14 - i * S, fill=PINKL if girl else "#bbdefb", color=INK)
            f.label(P(x0 + j * S + S / 2, y0 - 14 - i * S - S / 2 + 10), kid, size=15, bold=True)
            f.label(P(x0 + j * S + S / 2, y0 - 14 - i * S - S / 2 - 14), "girl" if girl else "boy", size=12, bold=True, color=PINK if girl else BLUE)
    f.label(P(0, -226), "2 girls : 2 boys = 1 : 1. The father's sperm (X or Y) decides the child's sex.", size=12, bold=True)
    return f


@fig
def trait_spread():
    """An asexual population doubling each generation. Trait B (orange) appears early, in 1 of 2 cells; trait A (blue
    ring) appears late, in 1 of 8. Every cell passes its traits to both daughters, so by generation 3 B is in 4 of 8
    cells (50%) and A in 1 of 8 (12.5%): the earlier trait is the commoner one."""
    f = Fig("trait_spread")
    gens = [[set()]]
    for g in range(1, 4):
        nxt = []
        for cell in gens[-1]:
            nxt += [set(cell), set(cell)]
        if g == 1: nxt[1].add("B")
        if g == 3: nxt[0].add("A")
        gens.append(nxt)
    last = gens[-1]
    assert len(last) == 8 and sum("B" in c for c in last) == 4 and sum("A" in c for c in last) == 1
    for g, cells in enumerate(gens):
        y = -90 * g; n = len(cells)
        for k, cell in enumerate(cells):
            x = (k - (n - 1) / 2) * 62
            if g:
                px = ((k // 2) - (len(gens[g - 1]) - 1) / 2) * 62
                f.seg(P(px, y + 72), P(x, y + 20), color=GREY, w=1.2)
            blob(f, P(x, y), 20, 20, "#ffcc80" if "B" in cell else CELLL, color=ORANGE if "B" in cell else CELL)
            if "A" in cell: f.circle(P(x, y), 26, color=BLUE, w=3)
        f.label(P(-270, y), f"generation {g}", size=11, bold=True, anchor="end")
    f.label(P(0, 40), "every cell passes all its traits to both daughter cells", size=11, color=GREY)
    f.label(P(0, -310), "trait B arose early: now 4 of 8 (50%)", size=12, bold=True, color=ORANGE)
    f.label(P(0, -330), "trait A arose late: now 1 of 8 (12.5%)", size=12, bold=True, color=BLUE)
    return f


@fig
def testcross():
    """Exercise 1: tall violet TtWW x short white ttww. The tall parent makes TW and tW gametes, the short parent only
    tw, so the offspring are TtWw (tall, violet) and ttWw (short, violet), half and half: all violet, half short."""
    f = Fig("testcross")
    kids = cross(["TW", "tW"], ["tw"])
    assert sorted(kids) == ["TtWw", "ttWw"]
    assert all("W" in k for k in kids) and sum("T" not in k for k in kids) == len(kids) / 2
    f.label(P(70, 150), "tall, violet: Tt WW  ×  short, white: tt ww", size=13, bold=True)
    S, x0, y0 = 110, 0, 110
    f.label(P(x0 + S / 2, y0 - 4), "gamete tw", size=12, bold=True, color=PINK)
    for i, (g, kid) in enumerate(zip(["TW", "tW"], kids)):
        f.label(P(x0 - 50, y0 - 20 - i * S - S / 2), "gamete " + g, size=12, bold=True, color=BLUE)
        tall = "T" in kid
        rect(f, x0, y0 - 20 - (i + 1) * S, x0 + S, y0 - 20 - i * S, fill="#e8f5e9" if tall else "#fff3e0", color=INK)
        f.label(P(x0 + S / 2, y0 - 20 - i * S - S / 2 + 14), kid, size=14, bold=True)
        f.label(P(x0 + S / 2, y0 - 20 - i * S - S / 2 - 10), ("tall" if tall else "short") + ", violet", size=11)
    f.label(P(70, -150), "all violet (WW parent); half short (Tt parent)", size=12, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        with open(os.path.join(OUT, f.name + ".svg"), "w") as fh:
            fh.write(f.svg())
    print(f"{len(FIGS)} figures written")
