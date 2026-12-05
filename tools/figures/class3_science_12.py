"""Figures for class 3 World Around Us Ch 12, Taking Charge of Waste.
The two-bins pictures sort the items with one rule (does it rot easily? -> green; made of metal, glass,
plastic, paper or cloth? -> blue) and assert every item lands in exactly one bin. The 3 Rs picture keeps
Reduce, Reuse, Recycle in that order, best first. The waste-journey picture is drawn from a list of
arrows and checks each arrow joins two boxes that exist. The paper-bag steps check that each fold step
leaves the sheet the size it says. The forest cycle draws one arrow per step, in order."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GREEN, BLUE, GREY, PAPER, LEAF, SOIL = "#81c784", "#64b5f6", "#eceff1", "#e3f2fd", "#c8e6c9", "#d7a86e"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def ellipse(f, c, rx, ry, fill, color=INK):
    f.poly([add(c, (rx * math.cos(math.radians(k * 10)), ry * math.sin(math.radians(k * 10)))) for k in range(36)],
           fill=fill, color=color)

def arrow(f, p, q, color=INK, w=2):
    f.seg(p, q, color=color, w=w)
    a = dirto(p, q)
    for s in (+1, -1):
        f.seg(along(q, a + 180 + 30 * s, 10), q, color=color, w=w)

# ---------------------------------------------------------------- sort the waste into two bins
# item, what it is made of
ITEMS = [("plastic bottles", "plastic"), ("leaves", "plant"), ("onion peels", "plant"),
         ("light bulbs (wrapped)", "glass"), ("rotten fruit", "plant"), ("paper", "paper"),
         ("eggshells", "food"), ("used plastic milk packets", "plastic"), ("cloth", "cloth")]
ROTS = {"plant", "food"}
DRY = {"metal", "glass", "plastic", "paper", "cloth"}

def bin_for(material):
    assert (material in ROTS) != (material in DRY), material         # exactly one rule fits
    return "green" if material in ROTS else "blue"

def dustbin(f, x, col, title, sub):
    f.poly([P(x - 90, 0), P(x + 90, 0), P(x + 105, 230), P(x - 105, 230)], fill=col)
    box(f, x - 112, 230, 224, 22, fill=col)
    f.label(P(x, 300), title, bold=True, size=17)
    f.label(P(x, 276), sub, size=13, color=GIVEN)

@fig
def sort_waste_quiz():
    f = Fig("sort_waste_quiz")
    box(f, -300, -10, 600, 130, fill=GREY)
    for k, (item, _) in enumerate(ITEMS):
        r, c = divmod(k, 3)
        f.label(P(-200 + c * 200, 90 - r * 38), item, size=15)
    for x, col, t in ((-160, GREEN, "Green bin"), (160, BLUE, "Blue bin")):
        f.poly([P(x - 60, -200), P(x + 60, -200), P(x + 70, -60), P(x - 70, -60)], fill=col)
        f.label(P(x, -130), "?", bold=True, size=30, color=ASK)
        f.label(P(x, -225), t, bold=True, size=16)
    return f

@fig
def sort_waste_answer():
    f = Fig("sort_waste_answer")
    dustbin(f, -170, GREEN, "Green bin", "rots easily, becomes compost")
    dustbin(f, 170, BLUE, "Blue bin", "can be used again or recycled")
    placed = {"green": [], "blue": []}
    for item, mat in ITEMS:
        placed[bin_for(mat)].append(item)
    assert len(placed["green"]) + len(placed["blue"]) == len(ITEMS)
    for b, x in (("green", -170), ("blue", 170)):
        for k, item in enumerate(placed[b]):
            f.label(P(x, 200 - k * 34), item, size=14)
    assert placed["green"] == ["leaves", "onion peels", "rotten fruit", "eggshells"]
    return f

# ---------------------------------------------------------------- reduce, reuse, recycle
RS = [("1. REDUCE", "make less waste", "cloth bag, buy only what you need"),
      ("2. REUSE", "use things again", "steel bottle, quilt from old sarees"),
      ("3. RECYCLE", "make new things from old", "old paper made into new paper")]

@fig
def three_rs():
    f = Fig("three_rs")
    W = [580, 470, 360]                                   # widest = best, at the top
    assert W == sorted(W, reverse=True) and [r[0][3:] for r in RS] == ["REDUCE", "REUSE", "RECYCLE"]
    for k, ((name, what, eg), w) in enumerate(zip(RS, W)):
        y = -k * 96
        f.poly([P(-w / 2, y), P(w / 2, y), P(w / 2 - 45, y - 80), P(-w / 2 + 45, y - 80)],
               fill=["#a5d6a7", "#c5e1a5", "#e6ee9c"][k])
        f.label(P(0, y - 22), name, bold=True, size=18)
        f.label(P(0, y - 44), what, size=14, color=GIVEN)
        f.label(P(0, y - 64), eg, size=13)
    f.label(P(0, 26), "Best first: try them in this order", bold=True, size=15, color=ANS)
    return f

# ---------------------------------------------------------------- where does waste go?
BOXES = {  # name: (x, y, fill)
    "Waste at home": (0, 0, GREY),
    "Green bin": (-260, -110, GREEN), "Blue bin": (0, -110, BLUE), "Thrown anywhere": (260, -110, "#ffcdd2"),
    "Compost pit": (-260, -220, SOIL), "Sorted and sent away": (0, -220, BLUE),
    "Rubbish piles": (260, -220, "#ffcdd2"),
    "Food for plants": (-260, -330, LEAF), "New things made": (0, -330, BLUE),
    "Cows eat plastic, mosquitoes, smoke": (260, -330, "#ffcdd2"),
}
ARROWS = [("Waste at home", "Green bin"), ("Waste at home", "Blue bin"), ("Waste at home", "Thrown anywhere"),
          ("Green bin", "Compost pit"), ("Compost pit", "Food for plants"),
          ("Blue bin", "Sorted and sent away"), ("Sorted and sent away", "New things made"),
          ("Thrown anywhere", "Rubbish piles"), ("Rubbish piles", "Cows eat plastic, mosquitoes, smoke")]

@fig
def waste_journey():
    f = Fig("waste_journey")
    BW, BH = 220, 50
    for name, (x, y, col) in BOXES.items():
        box(f, x - BW / 2, y - BH / 2, BW, BH, fill=col)
        size = 14 if len(name) < 26 else 12
        f.label(P(x, y), name, bold=name in ("Waste at home",), size=size)
    for a, b in ARROWS:
        assert a in BOXES and b in BOXES, (a, b)
        (x1, y1, _), (x2, y2, _) = BOXES[a], BOXES[b]
        arrow(f, P(x1 + (x2 - x1) * 0.12, y1 - BH / 2), P(x2, y2 + BH / 2), color=INK if x2 <= 0 or x1 != x2 else ASK)
    f.label(P(-130, -385), "good for everyone", bold=True, size=14, color=ANS)
    f.label(P(260, -385), "harms animals and people", bold=True, size=14, color=ASK)
    return f

# ---------------------------------------------------------------- a paper bag from newspaper (no glue, no scissors)
@fig
def paper_bag_steps():
    f = Fig("paper_bag_steps")
    # sheet is 30 wide x 20 high (units), drawn at 6 px per unit
    U = 6
    steps = []
    # step 1: whole sheet, fold top edge down 2 units to make a strong rim
    W, H = 30, 20
    x0 = 0
    box(f, x0, 0, W * U, H * U, fill=PAPER)
    f.seg(P(x0, (H - 2) * U), P(x0 + W * U, (H - 2) * U), color=GIVEN, w=1.6, dash="6,4")
    steps.append((W, H)); H -= 2
    # step 2: fold the two sides in so they overlap: three equal parts of 10, tuck one inside the other
    x0 = 230
    box(f, x0, 0, 30 * U, H * U, fill=PAPER)
    for k in (1, 2):
        f.seg(P(x0 + 10 * k * U, 0), P(x0 + 10 * k * U, H * U), color=GIVEN, w=1.6, dash="6,4")
    W = 30 // 3 * 1 + 2                                     # one third wide, plus a little overlap kept in front
    steps.append((W, H))
    # step 3: a flat tube; fold the bottom up 4 units and tuck the corners in to close it
    x0 = 460
    box(f, x0, 0, W * U, H * U, fill=PAPER)
    f.seg(P(x0, 4 * U), P(x0 + W * U, 4 * U), color=GIVEN, w=1.6, dash="6,4")
    H -= 4
    steps.append((W, H))
    # step 4: open it out - a bag
    x0 = 620
    f.poly([P(x0, 0), P(x0 + W * U, 0), P(x0 + W * U + 18, H * U), P(x0 + 18, H * U)], fill="#bbdefb")
    box(f, x0, 0, W * U, H * U, fill=PAPER)
    f.seg(P(x0 + W * U, H * U), P(x0 + W * U + 18, H * U))
    assert steps == [(30, 20), (12, 18), (12, 14)] and H == 14
    for k, (x, t1, t2) in enumerate([(90, "1. Fold the top edge down", "for a strong rim"),
                                     (320, "2. Fold both sides in,", "tuck one into the other"),
                                     (496, "3. Fold the bottom up,", "tuck in the corners"),
                                     (676, "4. Open it out:", "your bag!")]):
        f.label(P(x, -24), t1, size=13, bold=True, color=GIVEN)
        f.label(P(x, -42), t2, size=13)
        if k < 3:
            arrow(f, P([190, 420, 540][k] + 8, 60), P([190, 420, 540][k] + 30, 60), color=HELP)
    return f

# ---------------------------------------------------------------- nature has no waste: the forest cycle
CYCLE = [("Leaves fall", "and animals leave droppings"), ("Tiny creatures eat them", "worms, insects, fungi"),
         ("They become rich soil", "food for plants"), ("Plants grow", "new leaves come")]

@fig
def forest_cycle():
    f = Fig("forest_cycle")
    R = 190
    for i, (t1, t2) in enumerate(CYCLE):
        a = 90 - i * 90
        c = along(P(0, 0), a, R)
        col = [LEAF, "#ffe0b2", SOIL, "#a5d6a7"][i]
        ellipse(f, c, 112, 40, col)
        f.label(add(c, (0, 8)), t1, bold=True, size=13)
        f.label(add(c, (0, -10)), t2, size=12)
    n = 0
    for i in range(len(CYCLE)):
        a1 = 90 - i * 90 - 30; a2 = a1 - 30
        f.carc(P(0, 0), R + 10, a2, a1, color=ANS, w=2.4)
        f.arrows(along(P(0, 0), a2, R + 10), a2 - 90, color=ANS)
        n += 1
    f.label(P(0, 0), "Nothing is wasted", bold=True, size=15, color=ANS)
    assert n == len(CYCLE)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
