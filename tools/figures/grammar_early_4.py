"""Figures for class 2-4 English lesson 4, One and many.
Every many word in these pictures is made by one function, plural(), from the same rules the notes
teach (s / es / y→ies / special words); each figure asserts its drawn word equals plural(one word),
so a picture can never show a spelling the notes don't teach. The one-and-many picture draws exactly
as many objects as its number says. The s-or-es chart asserts each word sits in the basket its
ending says. The y-words chart asserts each word's letter before y is a vowel (left) or a consonant
(right)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW, RED, GREY = ("#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2",
                                                "#fff59d", "#ef9a9a", "#eceff1")
VOWELS = "aeiou"
ES_ENDINGS = ("ss", "sh", "ch", "s", "x")
O_ES = {"mango", "potato", "tomato"}
SPECIAL = {"man": "men", "woman": "women", "child": "children", "foot": "feet", "tooth": "teeth", "mouse": "mice"}

def plural(w):
    """The many word, by the lesson's rules, in the lesson's order."""
    if w in SPECIAL:
        return SPECIAL[w]
    if w.endswith(ES_ENDINGS) or w in O_ES:
        return w + "es"
    if w.endswith("y") and w[-2] not in VOWELS:
        return w[:-1] + "ies"
    return w + "s"

# spot-check the rules against words the notes use
for one, many in [("cat", "cats"), ("box", "boxes"), ("class", "classes"), ("bus", "buses"), ("pouch", "pouches"),
                  ("brush", "brushes"), ("mango", "mangoes"), ("toy", "toys"), ("baby", "babies"), ("key", "keys"),
                  ("lady", "ladies"), ("child", "children"), ("zoo", "zoos"), ("bench", "benches")]:
    assert plural(one) == many, (one, plural(one))

def word_w(s, size):
    return len(s) * size * 0.56

TSPAN = re.compile(r"\[\[(#[0-9a-f]{6})\|([^\]]*)\]\]")

class Fig(Fig):
    """geo.Fig plus coloured parts inside one text: write "bo[[#c62828|x]]" and the x is drawn
    bold in that colour as a <tspan>, so the word stays one piece of text and never gaps."""
    def svg(self, *a, **k):
        return TSPAN.sub(r'<tspan fill="\1" font-weight="bold">\2</tspan>', super().svg(*a, **k))

def hl(s, color):
    return f"[[{color}|{s}]]" if s else ""

# ---------------------------------------------------------------- one and many
def draw_cat(f, c, col):
    disc(f, c, 16, col)
    for s in (-1, 1):                                     # two ears
        f.poly([add(c, (s * 14, 8)), add(c, (s * 4, 14)), add(c, (s * 13, 26))], fill=col)
    for s in (-1, 1):
        f.dot(add(c, (s * 6, 3)))

def draw_ball(f, c, col):
    disc(f, c, 15, col)
    f.seg(add(c, (-15, 0)), add(c, (15, 0)), color=INK, w=1.4)

def draw_cup(f, c, col):
    f.poly([add(c, (-14, 16)), add(c, (14, 16)), add(c, (10, -16)), add(c, (-10, -16))], fill=col)
    f.seg(add(c, (14, 8)), add(c, (22, 2)), w=2.4); f.seg(add(c, (22, 2)), add(c, (12, -8)), w=2.4)

ROWS = [("cat", 3, draw_cat, ORANGE), ("ball", 4, draw_ball, BLUE), ("cup", 2, draw_cup, PINK)]

@fig
def one_and_many():
    f = Fig("one_and_many")
    f.text(P(60, 60), "One", bold=True, size=19, color=GIVEN)
    f.text(P(330, 60), "Many", bold=True, size=19, color=GIVEN)
    f.seg(P(140, 70), P(140, -300), color=HELP, w=1.4, dash="6 5")
    for i, (word, n, draw, col) in enumerate(ROWS):
        y = -i * 110
        draw(f, P(60, y), col)
        f.text(P(60, y - 44), f"1 {word}", size=17)
        drawn = 0
        for k in range(n):
            draw(f, P(200 + k * 56, y), col)
            drawn += 1
        assert drawn == n >= 2, "many means more than one"
        many = plural(word)
        assert many == word + "s"
        f.text(P(200 + (n - 1) * 28, y - 44), f"{n} {many}", size=17, bold=True)
    return f

# ---------------------------------------------------------------- -s or -es
S_WORDS = ["cat", "cup", "toy", "shop", "train"]
ES_WORDS = ["bus", "class", "brush", "pouch", "box"]

@fig
def s_or_es():
    f = Fig("s_or_es")
    W, H = 250, 44
    for col_i, (title, words, fill) in enumerate([("just add  -s", S_WORDS, GREEN),
                                                  ("add  -es  (s, ss, sh, ch, x)", ES_WORDS, ORANGE)]):
        x = col_i * (W + 30)
        box(f, x, 0, W, H, fill=fill)
        f.text(P(x + W / 2, H / 2 - 6), title, bold=True, size=17)
        for j, w in enumerate(words):
            y = -44 - j * 44
            many = plural(w)
            if col_i == 0:
                assert not w.endswith(ES_ENDINGS) and many == w + "s", w
                ending = ""
            else:
                ending = next(e for e in ES_ENDINGS if w.endswith(e))
                assert many == w + "es", w
            box(f, x + 10, y - 14, W - 20, 36, fill="#ffffff", color=HELP)
            stem = w[:len(w) - len(ending)]
            added = many[len(w):]
            f.text(P(x + 24, y - 2), stem + hl(ending, ASK), size=17, anchor="start")
            f.text(P(x + 108, y - 2), "→", size=17, color=HELP)
            f.text(P(x + 132, y - 2), stem + hl(ending, ASK) + hl(added, ANS), size=17, anchor="start")
    f.label(P(265, -270), "The e gives the s room, so you can hear it: box-es, bus-es", color=GIVEN, size=15)
    return f

# ---------------------------------------------------------------- words ending in y
VOWEL_Y = ["toy", "boy", "key", "day"]
CONS_Y = ["baby", "lady", "story", "cherry"]

@fig
def y_words():
    f = Fig("y_words")
    W, H = 260, 64
    for col_i, (title, sub, words, fill) in enumerate([
            ("vowel + y", "just add s", VOWEL_Y, BLUE),
            ("consonant + y", "change y to i, add es", CONS_Y, PINK)]):
        x = col_i * (W + 30)
        box(f, x, 0, W, H, fill=fill)
        f.text(P(x + W / 2, 38), title, bold=True, size=18)
        f.text(P(x + W / 2, 12), sub, size=15)
        for j, w in enumerate(words):
            y = -44 - j * 44
            before = w[-2]
            assert (before in VOWELS) == (col_i == 0), w
            many = plural(w)
            box(f, x + 10, y - 14, W - 20, 36, fill="#ffffff", color=HELP)
            keep = w if col_i == 0 else w[:-1]
            added = many[len(keep):]
            assert keep + added == many
            f.text(P(x + 24, y - 2), w[:-2] + hl(before, GIVEN) + "y", size=17, anchor="start")
            f.text(P(x + 118, y - 2), "→", size=17, color=HELP)
            f.text(P(x + 142, y - 2), keep + hl(added, ANS), size=17, anchor="start")
    f.label(P(275, -230), "Look at the letter just before the y", color=GIVEN, bold=True, size=15)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
