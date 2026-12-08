"""Figures for class 4 World Around Us Ch 8, How Things are Made.
Each picture is drawn from one table: the five steps of making recycled paper (STEPS, checked to be in
the order a step needs the one before it), the paper cycle (CYCLE, checked to close up into a loop with
the recycling arrow), the natural dyes (DYES, each a plant part), the types of paper (PAPERS, whose
use is checked against the property that makes it fit), and the 5Rs ladder (FIVE_RS, checked to run from
the best choice, Refuse, to the last choice, Recycle)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "science", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, BROWN, YELLOW, GREY, PURPLE = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#d7ccc8", "#fff59d", "#eceff1", "#e1bee7"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def arrow(f, p, q, color=INK):
    f.seg(p, q, color=color, w=2.2)
    f.arrows(q, dirto(p, q) + 180, color=color)

# ---------------------------------------------------------------- making recycled paper
STEPS = [  # title, two short lines, what it needs first
    ("1. Collect", ["old newspapers,", "methi seeds, water"], None),
    ("2. Tear and soak", ["tear paper, soak with", "methi seeds overnight"], "1. Collect"),
    ("3. Mash", ["grind or mash into", "a wet pulp"], "2. Tear and soak"),
    ("4. Roll out", ["spread the pulp and", "roll it into thin sheets"], "3. Mash"),
    ("5. Dry", ["leave the sheets", "to dry"], "4. Roll out"),
]

@fig
def paper_steps():
    f = Fig("paper_steps")
    for k, (t, lines, needs) in enumerate(STEPS):
        assert needs is None or STEPS[k - 1][0] == needs, t      # each step uses what the step before made
        x = k * 200
        box(f, x, 0, 170, 120, fill=[GREY, BLUE, BROWN, ORANGE, YELLOW][k])
        f.text(P(x + 85, 90), t, bold=True, size=16)
        f.text(P(x + 85, 56), lines[0], size=13)
        f.text(P(x + 85, 36), lines[1], size=13)
        if k < len(STEPS) - 1:
            arrow(f, P(x + 172, 60), P(x + 198, 60))
    f.text(P(490, -24), "Your recycled paper is ready!", bold=True, size=15, color=GIVEN)
    return f

# ---------------------------------------------------------------- the paper cycle
CYCLE = ["trees", "wood chips", "wood pulp", "pressed into sheets", "dried and rolled", "paper we use",
         "used paper", "pulp again"]   # the last joins back to "pressed into sheets"
JOIN = ("pulp again", "pressed into sheets")

@fig
def paper_cycle():
    f = Fig("paper_cycle")
    assert CYCLE[-1] == JOIN[0] and JOIN[1] in CYCLE
    pos = {}
    # top row: from trees to paper
    for k, name in enumerate(CYCLE[:6]):
        pos[name] = P(k * 170, 0)
    # bottom row: back from used paper
    pos["used paper"] = P(5 * 170, -150)
    pos["pulp again"] = P(3 * 170, -150)
    for name, c in pos.items():
        fill = GREEN if name == "trees" else (YELLOW if name in ("used paper", "pulp again") else ORANGE)
        box(f, c[0] - 72, c[1] - 30, 144, 60, fill=fill)
        words = name.split()
        if len(words) > 2:
            f.text(add(c, (0, 6)), " ".join(words[:2]), bold=True, size=14)
            f.text(add(c, (0, -12)), " ".join(words[2:]), bold=True, size=14)
        else:
            f.text(add(c, (0, -4)), name, bold=True, size=14)
    for a, b in zip(CYCLE[:6], CYCLE[1:6]):
        arrow(f, add(pos[a], (73, 0)), add(pos[b], (-73, 0)))
    arrow(f, add(pos["paper we use"], (0, -31)), add(pos["used paper"], (0, 31)), color="#2e7d32")
    arrow(f, add(pos["used paper"], (-73, 0)), add(pos["pulp again"], (73, 0)), color="#2e7d32")
    arrow(f, add(pos["pulp again"], (0, 31)), add(pos[JOIN[1]], (0, -31)), color="#2e7d32")
    f.label(P(3 * 170 + 90, -95), "recycling: no new trees cut", anchor="start", size=14, color="#2e7d32", bold=True)
    f.text(P(2 * 170, 52), "making new paper (in a paper mill)", size=14, color=GIVEN, bold=True)
    return f

# ---------------------------------------------------------------- natural dyes
DYES = [  # ingredient, plant part, colour name, swatch colour
    ("turmeric", "underground stem", "yellow", "#f2c12e"),
    ("spinach", "leaf", "green", "#6a9a3a"),
    ("beetroot", "root", "pinkish red", "#b0305a"),
    ("henna", "leaf", "orange-brown", "#b8763a"),
]
PLANT_PARTS = {"leaf", "flower", "root", "seed", "stem", "underground stem", "bark", "fruit"}

@fig
def natural_dyes():
    f = Fig("natural_dyes")
    for k, (ing, part, colname, sw) in enumerate(DYES):
        assert part in PLANT_PARTS, ing                         # every natural dye comes from a plant part
        x = k * 190
        box(f, x, 0, 160, 110, fill=sw)
        f.text(P(x + 80, -26), ing, bold=True, size=16)
        f.text(P(x + 80, -46), "from its " + part, size=13, color=GIVEN)
        f.text(P(x + 80, -66), "gives " + colname, size=13)
    return f

# ---------------------------------------------------------------- types of paper
PAPERS = [  # type, what it is like, use, the property the use needs
    ("Writing paper", "smooth, takes ink well", "notebooks, letters", "smooth"),
    ("Newspaper", "thin, cheap, rough", "printing news, wrapping", "cheap"),
    ("Art / chart paper", "thick, smooth, stiff", "drawing, school charts", "stiff"),
    ("Cardboard", "thick and hard", "boxes for packing", "hard"),
    ("Tissue paper", "very thin, soft, soaks water", "cleaning, wiping", "soaks"),
]

@fig
def paper_types():
    f = Fig("paper_types")
    f.text(P(110, 40), "Type of paper", bold=True, size=15)
    f.text(P(345, 40), "What it is like", bold=True, size=15)
    f.text(P(590, 40), "Used for", bold=True, size=15)
    for k, (t, like, use, need) in enumerate(PAPERS):
        assert need in like, t                                  # the use matches what the paper is like
        y = -k * 50
        for x0, w, s, col in ((0, 220, t, [GREY, "#f5f5f5", PURPLE, BROWN, PINK][k]), (230, 230, like, "#ffffff"), (470, 240, use, "#ffffff")):
            box(f, x0, y - 20, w, 44, fill=col)
            f.text(P(x0 + w / 2, y - 4), s, bold=(x0 == 0), size=14)
    return f

# ---------------------------------------------------------------- the 5Rs, best choice first
FIVE_RS = [  # R, meaning, paper example
    ("Refuse", "say no to things that make waste", "no single-use paper cups"),
    ("Reduce", "use less, use carefully", "write on both sides of paper"),
    ("Reuse", "use it again before throwing", "use a gift bag again"),
    ("Repurpose", "give it a new use", "make toys from old newspaper"),
    ("Recycle", "turn it into something new", "old newspaper into handmade paper"),
]

@fig
def five_rs():
    f = Fig("five_rs")
    assert [r for r, _, _ in FIVE_RS] == ["Refuse", "Reduce", "Reuse", "Repurpose", "Recycle"]
    cols = ["#a5d6a7", "#c5e1a5", "#e6ee9c", "#fff59d", "#ffe082"]
    for k, (r, means, eg) in enumerate(FIVE_RS):
        y = -k * 70
        x = k * 40
        box(f, x, y, 520, 58, fill=cols[k])
        f.text(P(x + 70, y + 24), r, bold=True, size=18)
        f.label(P(x + 150, y + 36), means, anchor="start", size=14)
        f.label(P(x + 150, y + 14), "e.g. " + eg, anchor="start", size=13, color=GIVEN)
    f.label(P(532, 24), "best: no waste at all", anchor="start", size=14, bold=True, color="#2e7d32")
    f.label(P(692, -256), "last choice", anchor="start", size=14, bold=True, color="#d32f2f")
    arrow(f, P(-30, 40), P(-30, -260), color=GIVEN)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
