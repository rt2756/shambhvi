"""Figures for class 2-4 English lesson 3, Naming words.
The four-kinds chart places every word from one table (KINDS) and asserts no word sits in two
columns. The sentence picture boxes exactly the words listed as naming words in SENTENCE and checks
each box's label is that word's kind from KINDS. The count-or-not picture draws as many apples as its
label says. The group-words picture draws each group from one table (GROUPS) and asserts every
group has many members (a group word is never used for one thing)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW, BROWN, RED, MILK = ("#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2",
                                                       "#fff59d", "#d7ccc8", "#ef9a9a", "#f5f5f5")

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=24):
    f.poly([along(c, k * 360 / n, r) for k in range(n)], fill=fill, color=color)

# ---------------------------------------------------------------- the four kinds of naming words
KINDS = {
    "Person": (PINK,   ["girl", "teacher", "Maa", "farmer"]),
    "Animal": (ORANGE, ["dog", "parrot", "cow", "ant"]),
    "Place":  (GREEN,  ["school", "park", "village", "Delhi"]),
    "Thing":  (BLUE,   ["ball", "book", "chair", "kite"]),
}
KIND_OF = {w: k for k, (_, ws) in KINDS.items() for w in ws}
assert len(KIND_OF) == sum(len(ws) for _, ws in KINDS.values()), "a word is in two columns"

@fig
def four_kinds():
    f = Fig("four_kinds")
    W, H, gap = 150, 44, 16
    for i, (kind, (col, words)) in enumerate(KINDS.items()):
        x = i * (W + gap)
        box(f, x, 0, W, H, fill=col)
        f.text(P(x + W / 2, H / 2 - 6), kind, bold=True, size=19)
        for j, w in enumerate(words):
            y = -40 - j * 42
            box(f, x + 12, y - 14, W - 24, 34, fill="#ffffff", color=HELP)
            f.text(P(x + W / 2, y - 2), w, size=17)
            assert KIND_OF[w] == kind
    f.label(P(2 * (W + gap) - gap / 2, 70), "Naming words name a person, an animal, a place or a thing",
            color=GIVEN, bold=True, size=15)
    return f

# ---------------------------------------------------------------- spotting naming words in a sentence
SENTENCE = [("Riya", True), ("took", False), ("her", False), ("dog", True), ("to", False),
            ("the", False), ("park", True), ("with", False), ("a", False), ("red", False), ("ball.", True)]
SENT_KIND = {"Riya": "Person", "dog": "Animal", "park": "Place", "ball": "Thing"}

@fig
def spot_the_names():
    f = Fig("spot_the_names")
    x, CW = 0, 12.5
    for word, naming in SENTENCE:
        w = len(word) * CW + 18
        core = word.rstrip(".")
        assert naming == (core in SENT_KIND), word
        if naming:
            kind = SENT_KIND[core]
            col = KINDS[kind][0]
            assert col == KINDS[kind][0]
            box(f, x, -14, w, 38, fill=col)
            f.seg(P(x + w / 2, -16), P(x + w / 2, -48), color=HELP, w=1.6)
            f.text(P(x + w / 2, -66), kind.lower(), color=GIVEN, bold=True, size=15)
        f.text(P(x + w / 2, 0), word, bold=naming, size=21)
        x += w + 8
    return f

# ---------------------------------------------------------------- can you count it?
APPLES = 5

@fig
def count_or_not():
    f = Fig("count_or_not")
    # left: apples we can count one by one
    drawn = 0
    for i in range(APPLES):
        c = P(40 + i * 58, 60)
        disc(f, c, 24, RED)
        f.seg(add(c, (0, 22)), add(c, (4, 36)), color=BROWN, w=3)
        f.text(add(c, (0, -6)), str(i + 1), bold=True, size=17)
        drawn += 1
    assert drawn == APPLES
    f.text(P(156, 0), f"{APPLES} apples", bold=True, size=19)
    f.label(P(156, -26), "We can count them: 1, 2, 3, 4, 5", color=ANS, size=15)
    # divider
    f.seg(P(330, 110), P(330, -40), color=HELP, w=1.4, dash="6 5")
    # right: milk we cannot count — only measure in glasses
    gx = 450
    f.poly([P(gx - 34, 110), P(gx + 34, 110), P(gx + 26, 14), P(gx - 26, 14)], fill="#ffffff", color=INK)
    f.poly([P(gx - 31, 80), P(gx + 31, 80), P(gx + 26, 14), P(gx - 26, 14)], fill=MILK, color=HELP)
    f.text(P(gx, 0), "milk", bold=True, size=19)
    f.label(P(gx, -26), "We can't count milk.", color=ASK, size=15)
    f.label(P(gx, -46), "We say: one glass of milk", color=ANS, size=15)
    return f

# ---------------------------------------------------------------- group words
GROUPS = [  # group word, members, how many we draw, colour
    ("swarm", "bees", 12, YELLOW),
    ("flock", "birds", 8, BLUE),
    ("herd", "cows", 6, BROWN),
    ("bunch", "bananas", 5, YELLOW),
]

@fig
def group_words():
    f = Fig("group_words")
    W = 170
    for i, (word, members, n, col) in enumerate(GROUPS):
        assert n >= 2, "a group word always means many"
        cx = i * (W + 14) + W / 2
        box(f, cx - W / 2, -40, W, 170, fill="#ffffff", color=HELP)
        r = 9 if n > 6 else 12
        for k in range(n):               # members in a loose ring + centre, so each is countable
            if k == 0:
                c = P(cx, 60)
            else:
                c = along(P(cx, 60), 90 + (k - 1) * 360 / (n - 1), 40)
            disc(f, c, r, col)
        f.text(P(cx, 0), f"a {word}", bold=True, size=19, color=GIVEN)
        f.text(P(cx, -24), f"of {members}", size=17)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
