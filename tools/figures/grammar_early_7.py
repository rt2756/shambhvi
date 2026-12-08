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

# ---------------------------------------------------------------- ⭐ class 4: tall, taller, tallest
SKIN = "#ffccbc"
KIDS = [("Asha", 100, PINK), ("Bilal", 122, BLUE), ("Kavya", 144, GREEN)]   # name, height, shirt colour

def kid(f, x, h, col):
    disc(f, P(x, h - 13), 13, SKIN)
    f.poly([P(x - 14, h - 27), P(x + 14, h - 27), P(x + 14, h * 0.4), P(x - 14, h * 0.4)], fill=col)
    f.seg(P(x - 7, h * 0.4), P(x - 7, 0)); f.seg(P(x + 7, h * 0.4), P(x + 7, 0))

def compare_words(word, kids):
    """The sentence for each child, worked out from the heights: the shortest is just 'tall', the
    tallest of the whole group gets 'the -est', any other is '-er than' the one just shorter."""
    order = sorted(kids, key=lambda k: k[1])
    out = {}
    for i, (name, h, _) in enumerate(order):
        if i == 0:
            out[name] = f"{name} is {word}."
        elif i == len(order) - 1:
            out[name] = f"{name} is the {word}est."
        else:
            out[name] = f"{name} is {word}er than {order[i - 1][0]}."
    return out

@fig
def tallest():
    f = Fig("tallest")
    words = compare_words("tall", KIDS)
    assert words == {"Asha": "Asha is tall.", "Bilal": "Bilal is taller than Asha.", "Kavya": "Kavya is the tallest."}
    for i, (name, h, col) in enumerate(KIDS):
        x = i * 200
        kid(f, x, h, col)
        f.seg(P(x - 40, h), P(x + 40, h), color=HELP, w=1.4, dash="5 4")
        f.text(P(x, -22), words[name], bold=True, size=16)
    f.seg(P(-90, 0), P(490, 0), color=HELP, w=1.6)
    return f

# ---------------------------------------------------------------- ⭐ class 4: -er / -est spelling
VOWELS = "aeiou"
def er_est(w):
    """-er and -est by the four spelling rules taught in 7.6."""
    if w.endswith("e"):
        return w + "r", w + "st", "ends in e: add -r, -st"
    if w.endswith("y") and w[-2] not in VOWELS:
        return w[:-1] + "ier", w[:-1] + "iest", "y becomes i"
    if len(w) <= 4 and w[-1] not in VOWELS + "wxy" and w[-2] in VOWELS and w[-3] not in VOWELS:
        return w + w[-1] + "er", w + w[-1] + "est", "short word: double the last letter"
    return w + "er", w + "est", "just add -er, -est"

SPELL = ["tall", "large", "big", "happy"]
assert [er_est(w)[:2] for w in SPELL] == [("taller", "tallest"), ("larger", "largest"),
                                          ("bigger", "biggest"), ("happier", "happiest")]
assert [er_est(w)[:2] for w in ("hot", "thin", "heavy", "nice", "long", "busy")] == [
    ("hotter", "hottest"), ("thinner", "thinnest"), ("heavier", "heaviest"), ("nicer", "nicest"),
    ("longer", "longest"), ("busier", "busiest")]

@fig
def er_est_spelling():
    f = Fig("er_est_spelling")
    W = 130
    for j, head in enumerate(["word", "-er (two)", "-est (group)"]):
        box(f, j * (W + 10), 0, W, 36, fill=YELLOW)
        f.text(P(j * (W + 10) + W / 2, 12), head, bold=True, size=16)
    f.label(P(3 * (W + 10) + 4, 12), "the rule", bold=True, size=16, anchor="start")
    for i, w in enumerate(SPELL):
        er, est, rule = er_est(w)
        y = -48 - i * 46
        for j, s in enumerate([w, er, est]):
            box(f, j * (W + 10), y, W, 36, fill="#ffffff", color=HELP)
            f.text(P(j * (W + 10) + W / 2, y + 12), s, bold=j > 0, size=17, color=ANS if j else INK)
        f.label(P(3 * (W + 10) + 4, y + 12), rule, size=15, anchor="start", color=GIVEN)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
