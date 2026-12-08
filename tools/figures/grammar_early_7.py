"""Figures for class 2-4 English lesson 7, Describing words.
The word-pairs picture draws an arrow from each describing word to the naming word it tells about,
and asserts every describing word is in KINDS and every naming word is not (a word can't be both
here). The kinds chart places every word from one table (KINDS) and asserts no word is in two columns.
The big-and-small picture draws the big ball with a larger radius than the small one, and the
tall-and-short picture draws the tall tree taller, so each word matches what you see. The laddoo
picture writes only words from LADDOO, each checked to be a describing word from KINDS."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW, BROWN, RED = ("#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2",
                                                 "#fff59d", "#d7ccc8", "#ef9a9a")
LADDOO_COL = "#ffcc80"

# ---------------------------------------------------------------- kinds of describing words
KINDS = {
    "Colour": (PINK,   ["red", "yellow", "green", "white"]),
    "Size":   (ORANGE, ["big", "small", "tall", "long"]),
    "Taste":  (GREEN,  ["sweet", "sour", "salty", "bitter"]),
    "Feel":   (BLUE,   ["soft", "hard", "hot", "cold"]),
}
KIND_OF = {w: k for k, (_, ws) in KINDS.items() for w in ws}
assert len(KIND_OF) == sum(len(ws) for _, ws in KINDS.values()), "a word is in two columns"
DESCRIBING = set(KIND_OF) | {"happy", "round", "tasty", "kind", "brave"}

@fig
def kinds():
    f = Fig("kinds")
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
    f.label(P(2 * (W + gap) - gap / 2, 70), "Describing words tell what a thing is like",
            color=GIVEN, bold=True, size=15)
    return f

# ---------------------------------------------------------------- describing word -> naming word
PAIRS = [("happy", "boy"), ("red", "cap"), ("cold", "water"), ("soft", "pillow"), ("tall", "tree")]

@fig
def word_pairs():
    f = Fig("word_pairs")
    for i, (d, n) in enumerate(PAIRS):
        assert d in DESCRIBING and n not in DESCRIBING, (d, n)
        y = -i * 56
        box(f, 0, y - 18, 130, 40, fill=YELLOW)
        f.text(P(65, y), d, bold=True, size=19)
        f.seg(P(136, y + 2), P(214, y + 2), color=GIVEN, w=2.4)
        f.arrows(P(204, y + 2), 0, color=GIVEN)
        box(f, 222, y - 18, 130, 40, fill=BLUE)
        f.text(P(287, y), n, size=19)
    f.text(P(65, 46), "describing word", color=ANS, bold=True, size=15)
    f.text(P(287, 46), "naming word", color=GIVEN, bold=True, size=15)
    return f

# ---------------------------------------------------------------- big / small, tall / short
BIG_R, SMALL_R = 46, 18
TALL_H, SHORT_H = 150, 70

def tree(f, x, h):
    f.poly([P(x - 7, 0), P(x + 7, 0), P(x + 7, h * 0.55), P(x - 7, h * 0.55)], fill=BROWN)
    disc(f, P(x, h * 0.55 + h * 0.22), h * 0.24, GREEN)
    return h * 0.55 + h * 0.46          # top of the leaves

@fig
def big_and_small():
    f = Fig("big_and_small")
    assert BIG_R > SMALL_R and TALL_H > SHORT_H
    disc(f, P(60, BIG_R), BIG_R, RED)
    disc(f, P(170, SMALL_R), SMALL_R, RED)
    f.seg(P(0, 0), P(220, 0), color=HELP, w=1.6)
    f.text(P(60, -22), "a big ball", bold=True, size=17)
    f.text(P(170, -22), "a small ball", bold=True, size=17)
    f.seg(P(260, 160), P(260, -40), color=HELP, w=1.4, dash="6 5")
    t1, t2 = tree(f, 330, TALL_H), tree(f, 450, SHORT_H)
    assert t1 > t2, "the tall tree must be drawn taller"
    f.seg(P(290, 0), P(500, 0), color=HELP, w=1.6)
    f.text(P(330, -22), "a tall tree", bold=True, size=17)
    f.text(P(450, -22), "a short tree", bold=True, size=17)
    return f

# ---------------------------------------------------------------- words about a laddoo
LADDOO = ["round", "sweet", "yellow", "tasty", "soft", "small"]

@fig
def laddoo():
    f = Fig("laddoo")
    c = P(0, 0)
    disc(f, c, 56, LADDOO_COL, n=36)
    for k in range(10):                              # little dots of boondi
        f.dot(along(c, 18 + k * 36, 22 + (k % 3) * 9), color="#e65100")
    f.text(P(0, -82), "a laddoo", bold=True, size=19)
    for i, w in enumerate(LADDOO):
        assert w in DESCRIBING, w
        a = 60 - i * 360 / len(LADDOO)      # no word straight below, where the caption sits
        p = along(c, a, 140)
        f.seg(along(c, a, 62), along(c, a, 104), color=HELP, w=1.6)
        box(f, p[0] - 52, p[1] - 17, 104, 36, fill="#ffffff", color=ANS)
        f.text(P(p[0], p[1] - 1), w, color=ANS, bold=True, size=17)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
