"""Figures for class 3 World Around Us Ch 10, This World of Things.
The classroom picture draws each object from one table (THINGS) and joins its letter to a point that is
asserted to lie inside that object's drawn box, so a letter can't point at the wrong thing. The see-through
chart, the sources chart and the solid/liquid/gas sort are each drawn from one table and checked (every
object in exactly one group; the three see-through panels in order clear -> partial -> none)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_science_1 import disc, box

def rect(f, x0, y0, x1, y1, fill="#ffffff", color=INK):
    """A box given by two corners (box() takes a corner, a width and a height)."""
    box(f, x0, y0, x1 - x0, y1 - y0, fill=fill, color=color)

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "science", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WALL, WOOD, GLASS, BOARD, MAT, LEAF, METAL = "#fff3e0", "#bcaaa4", "#e1f5fe", "#37474f", "#ce93d8", "#81c784", "#b0bec5"

# ---------------------------------------------------------------- Khushi's classroom
# letter, name, material, a box (x0, y0, x1, y1) the object is drawn in, label side
THINGS = [
    ("A", "light bulb", "glass (and metal)", (-25, 285, 25, 330), "top"),
    ("B", "blackboard", "wood, painted black", (-120, 130, 150, 250), "top"),
    ("C", "door", "wood (hinges of metal)", (190, 20, 260, 260), "right"),
    ("D", "switch board", "plastic", (-185, 150, -150, 175), "top"),
    ("E", "window glass", "glass", (-300, 110, -200, 280), "left"),
    ("F", "tree", "natural — not made by people", (-290, 130, -250, 230), "left"),
    ("G", "bird", "natural — not made by people", (-245, 230, -215, 255), "left"),
    ("H", "chair", "wood", (100, 30, 140, 115), "right"),
    ("I", "table", "wood", (-50, 30, 90, 90), "right"),
    ("J", "floor mats", "cloth (cotton)", (-260, -110, 260, -10), "left"),
]

def inside(p, b):
    return b[0] <= p[0] <= b[2] and b[1] <= p[1] <= b[3]

def classroom(f, answers):
    # room: back wall, floor
    rect(f, -300, -120, 300, 340, fill=WALL)
    f.poly([P(-300, -120), P(300, -120), P(260, 20), P(-260, 20)], fill="#ffe0b2")
    # window with tree and bird behind the glass
    rect(f, -300, 110, -200, 280, fill=GLASS)
    f.seg(P(-250, 110), P(-250, 280), color="#6d4c41", w=4)
    f.seg(P(-270, 110), P(-270, 180), color="#6d4c41", w=6)     # trunk
    for c in (P(-275, 200), P(-255, 215), P(-235, 195), P(-265, 170)):
        disc(f, c, 22, LEAF, color="#43a047")
    disc(f, P(-245, 190), 6, "#ffb300")                          # a mango
    f.poly([P(-240, 238), P(-222, 246), P(-218, 238), P(-230, 232)], fill="#263238")   # bird
    # switch board
    rect(f, -185, 150, -150, 175, fill="#ffffff")
    f.dot(P(-174, 162)); f.dot(P(-161, 162))
    # blackboard
    rect(f, -120, 130, 150, 250, fill=BOARD)
    f.text(P(15, 200), "2 + 3 = 5", color="#ffffff", size=18)
    # bulb hanging from the ceiling
    f.seg(P(0, 340), P(0, 318), w=1.6)
    disc(f, P(0, 302), 14, "#fff59d")
    # door
    rect(f, 190, 20, 260, 260, fill=WOOD)
    f.dot(P(200, 140))
    # table and chair
    rect(f, -50, 70, 90, 90, fill=WOOD)
    f.seg(P(-40, 70), P(-40, 30), w=4); f.seg(P(80, 70), P(80, 30), w=4)
    rect(f, 100, 60, 140, 70, fill=WOOD)                         # chair seat
    rect(f, 130, 70, 140, 115, fill=WOOD)                        # chair back
    f.seg(P(103, 60), P(103, 30), w=3); f.seg(P(137, 60), P(137, 30), w=3)
    # striped mats on the floor
    for k in range(3):
        x0 = -240 + k * 170
        f.poly([P(x0, -110), P(x0 + 150, -110), P(x0 + 130, -15), P(x0 + 20, -15)], fill=MAT)
        for s in range(1, 6):
            y = -110 + s * 16
            f.seg(P(x0 + 4 + s * 3, y), P(x0 + 146 - s * 3, y), color="#7e57c2", w=1.4)
    # letters / names with leaders
    slots = {"top": [], "left": [], "right": []}
    for t in THINGS: slots[t[4]].append(t)
    for side, items in slots.items():
        for k, (letter, name, mat, b, _) in enumerate(items):
            tgt = P((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
            if letter == "E": tgt = P(-215, 260)                  # the glass, clear of the tree
            if letter == "F": tgt = P(-268, 150)                  # the trunk
            if letter == "J": tgt = P(-200, -60)
            assert inside(tgt, b), letter
            if side == "top":
                lab = P(-200 + k * 190, 390)
            elif side == "left":
                lab = P(-380, 300 - k * 90)
            else:
                lab = P(380, 220 - k * 90)
            f.seg(lab, tgt, color="#d81b60", w=1.4)
            disc(f, lab, 16, "#ffffff", color="#d81b60")
            f.text(add(lab, (0, -5)), letter, bold=True, size=15, color="#d81b60")
            if answers:
                anchor = {"left": "end", "right": "start", "top": "middle"}[side]
                off = {"left": (-24, -5), "right": (24, -5), "top": (0, 22)}[side]
                f.label(add(lab, off), name, anchor=anchor, bold=True, size=14, color=ANS)
    assert len({t[0] for t in THINGS}) == len(THINGS) == 10
    return f

@fig
def classroom_quiz():
    return classroom(Fig("classroom_quiz"), answers=False)

@fig
def classroom_answer():
    return classroom(Fig("classroom_answer"), answers=True)

# ---------------------------------------------------------------- transparent, translucent, opaque
SEE = [
    ("Transparent", "see through clearly", "clear glass, clear plastic, water", 1.0),
    ("Translucent", "see through partly", "butter paper, frosted glass, thin cloth", 0.45),
    ("Opaque", "cannot see through", "wood, cardboard, metal, brick", 0.0),
]

@fig
def see_through():
    f = Fig("see_through")
    assert [s[3] for s in SEE] == sorted([s[3] for s in SEE], reverse=True)
    for i, (word, meaning, eg, clear) in enumerate(SEE):
        x = -300 + i * 300
        # candle behind the sheet
        rect(f, x - 12, 0, x + 12, 70, fill="#fffde7")
        flame = [P(x, 112), P(x + 10, 90), P(x, 76), P(x - 10, 90)]
        f.poly(flame, fill="#ffb300", color="#ef6c00")
        # the sheet in front: its colour shows how much it hides
        shade = {1.0: "#e3f2fd", 0.45: "#eceff1", 0.0: "#8d6e63"}[clear]
        f.poly([P(x - 70, -20), P(x + 70, -20), P(x + 70, 140), P(x - 70, 140)], fill=shade + ("" if clear == 0 else ""), color=INK)
        if clear == 1.0:            # sharp candle shows through
            rect(f, x - 12, 0, x + 12, 70, fill="#fffde7"); f.poly(flame, fill="#ffb300", color="#ef6c00")
        elif clear > 0:             # only a blurry glow
            disc(f, P(x, 80), 34, "#ffe0b2", color="#ffe0b2"); disc(f, P(x, 88), 16, "#ffcc80", color="#ffcc80")
        f.text(P(x, 175), word, bold=True, size=18, color=GIVEN)
        f.text(P(x, 155), meaning, size=14)
        f.label(P(x, -45), eg, size=13)
    return f

# ---------------------------------------------------------------- where materials come from
SOURCES = [   # material, its source, a note
    ("wood", "trees", ""),
    ("metals", "ores", "rocks dug out of the Earth"),
    ("glass", "sand", ""),
    ("cloth", "plants and animals", "cotton plants, sheep's wool, silkworms"),
    ("clay pots, bricks", "soil (clay)", ""),
    ("natural rubber", "rubber trees", "the sap (juice) of the tree"),
    ("plastic", "petroleum", "a liquid from deep underground"),
]

@fig
def material_sources():
    f = Fig("material_sources")
    for k, (mat, src, note) in enumerate(SOURCES):
        y = -k * 56
        rect(f, -330, y - 20, -150, y + 20, fill="#c8e6c9")
        f.text(P(-240, y - 5), src, bold=True, size=14)
        f.seg(P(-150, y), P(-30, y), w=2)
        f.seg(P(-42, y + 7), P(-30, y)); f.seg(P(-42, y - 7), P(-30, y))
        rect(f, -30, y - 20, 150, y + 20, fill="#ffe0b2")
        f.text(P(60, y - 5), mat, bold=True, size=14)
        if note:
            f.label(P(160, y - 5), note, anchor="start", size=12, color=HELP)
    f.text(P(-240, 45), "comes from", size=13, color=HELP)
    f.text(P(-240, 62), "Source", bold=True, size=16, color=GIVEN)
    f.text(P(60, 62), "Material", bold=True, size=16, color=GIVEN)
    src = {m: s for m, s, _ in SOURCES}
    assert src["glass"] == "sand" and src["wood"] == "trees" and src["metals"] == "ores"
    return f

# ---------------------------------------------------------------- solid, liquid, gas
GROUPS = {
    "solid": ["stone", "ice", "spoon", "bottle", "bag"],
    "liquid": ["ink", "honey", "water"],
    "gas": ["smoke", "steam"],
}
ASKED = ["ink", "stone", "smoke", "ice", "steam", "spoon", "honey", "bottle", "bag", "water"]

@fig
def states():
    f = Fig("states")
    every = [x for v in GROUPS.values() for x in v]
    assert sorted(every) == sorted(ASKED) and len(every) == len(set(every))
    # tray (solid)
    f.poly([P(-330, 0), P(-130, 0), P(-150, -150), P(-310, -150)], fill="#d7ccc8")
    # bottle (liquid)
    f.poly([P(-60, -150), P(60, -150), P(60, 10), P(25, 40), P(25, 70), P(-25, 70), P(-25, 40), P(-60, 10)], fill="#bbdefb")
    # balloon (gas)
    disc(f, P(240, -40), 90, "#ffe0b2")
    f.seg(P(240, -130), P(250, -190), w=1.4)
    for (key, x, y0) in (("solid", -230, -30), ("liquid", 0, -20), ("gas", 240, -10)):
        f.text(P(x, 95 if key != "gas" else 75), key.capitalize(), bold=True, size=18, color=GIVEN)
        for k, item in enumerate(GROUPS[key]):
            f.text(P(x, y0 - k * 24), item, size=15)
    f.text(P(-230, -175), "keeps its shape", size=13, color=HELP)
    f.text(P(0, -175), "flows, stays in a cup", size=13, color=HELP)
    f.text(P(240, -210), "spreads out everywhere", size=13, color=HELP)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
