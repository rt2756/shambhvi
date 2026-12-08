"""Figures for class 2-4 English lesson 13, Word friends.
The opposites picture draws four pairs; each asserts its drawing really shows the word under it (the
"big" circle has the larger radius, the "tall" bar is the higher one, the "full" glass holds more,
and the seesaw dips on the side of the heavier fruit). The opposites chart asserts no word appears
twice on the left and no word is its own opposite (a word may have two opposites: fat/thick → thin). The word-friends picture asserts each new word is
exactly the first word followed by the second, with no space. The sun-words picture asserts each word
is "sun" + another real word from the list."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW, RED = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#fff59d", "#ef9a9a"

# ---------------------------------------------------------------- opposites you can see
@fig
def opposites_pictures():
    f = Fig("opposites_pictures")
    PW = 190                      # width of one panel
    def panel(i, title):
        x = i * (PW + 16)
        box(f, x, -40, PW, 200, fill="#ffffff", color=HELP)
        f.text(P(x + PW / 2, 140), title, bold=True, size=17, color=GIVEN)
        return x

    # big / small
    x = panel(0, "big  ↔  small")
    r_big, r_small = 40, 16
    assert r_big > r_small
    disc(f, P(x + 60, 60), r_big, ORANGE); disc(f, P(x + 145, 60), r_small, ORANGE)
    f.text(P(x + 60, -22), "big", bold=True, size=17); f.text(P(x + 145, -22), "small", bold=True, size=17)

    # tall / short
    x = panel(1, "tall  ↔  short")
    h_tall, h_short = 110, 40
    assert h_tall > h_short
    box(f, x + 40, 0, 40, h_tall, fill=GREEN); box(f, x + 115, 0, 40, h_short, fill=GREEN)
    f.text(P(x + 60, -22), "tall", bold=True, size=17); f.text(P(x + 135, -22), "short", bold=True, size=17)

    # full / empty
    x = panel(2, "full  ↔  empty")
    level = {"full": 0.9, "empty": 0.0}
    assert level["full"] > level["empty"]
    for k, (word, gx) in enumerate([("full", x + 55), ("empty", x + 135)]):
        top, bot = 110, 10
        f.poly([P(gx - 30, top), P(gx + 30, top), P(gx + 24, bot), P(gx - 24, bot)], fill="#ffffff", color=INK)
        if level[word] > 0:
            ly = bot + (top - bot) * level[word]
            hw = 24 + 6 * (ly - bot) / (top - bot)
            f.poly([P(gx - hw + 2, ly), P(gx + hw - 2, ly), P(gx + 22, bot + 2), P(gx - 22, bot + 2)], fill=BLUE, color=HELP)
        f.text(P(gx, -22), word, bold=True, size=17)

    # heavy / light: a seesaw that dips on the heavy side
    x = panel(3, "heavy  ↔  light")
    mass = {"watermelon": 5.0, "grapes": 0.5}
    heavy_left = mass["watermelon"] > mass["grapes"]
    assert heavy_left
    piv = P(x + PW / 2, 30)
    f.poly([piv, P(piv[0] - 14, 0), P(piv[0] + 14, 0)], fill="#d7ccc8", color=INK)
    tilt = 14 if heavy_left else -14                    # degrees; positive = left end goes down
    left_end = along(piv, 180 + tilt, 80)
    right_end = along(piv, tilt, 80)
    assert left_end[1] < right_end[1]                   # the heavy (left) end is lower
    f.seg(left_end, right_end, color=INK, w=4)
    disc(f, add(left_end, (8, 26)), 24, GREEN)         # watermelon
    for k in range(5):                                  # a small bunch of grapes
        disc(f, add(right_end, (-14 + (k % 3) * 9, 12 + (k // 3) * 9)), 5, "#ce93d8", n=12)
    f.text(P(left_end[0] + 10, -22), "heavy", bold=True, size=17)
    f.text(P(right_end[0] - 10, -22), "light", bold=True, size=17)
    return f

# ---------------------------------------------------------------- a chart of opposite pairs
PAIRS = [("hot", "cold"), ("up", "down"), ("in", "out"), ("open", "shut"), ("fat", "thin"),
         ("fast", "slow"), ("day", "night"), ("happy", "sad"), ("thick", "thin"), ("long", "short")]

@fig
def opposites_chart():
    f = Fig("opposites_chart")
    # "thin" is the opposite of both "fat" and "thick", and "short" of "long" (and of "tall"):
    # one word can have more than one opposite, so check only the left-hand words are all different.
    lefts = [a for a, _ in PAIRS]
    assert len(set(lefts)) == len(lefts)
    assert all(a != b for a, b in PAIRS)
    W, H = 120, 34
    for i, (a, b) in enumerate(PAIRS):
        col, row = divmod(i, 5)
        x, y = col * 330, -row * (H + 10)
        box(f, x, y, W, H, fill=YELLOW)
        f.text(P(x + W / 2, y + 10), a, size=18)
        f.text(P(x + W + 22, y + 10), "↔", bold=True, size=20, color=GIVEN)
        box(f, x + W + 44, y, W, H, fill=BLUE)
        f.text(P(x + W + 44 + W / 2, y + 10), b, size=18)
    f.label(P(312, 60), "Each word and its opposite — they mean the other end", color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- two words make one new word
FRIENDS = [("rain", "bow", "rainbow"), ("news", "paper", "newspaper"), ("basket", "ball", "basketball"),
           ("earth", "worm", "earthworm"), ("blue", "berry", "blueberry")]

@fig
def word_friends():
    f = Fig("word_friends")
    for i, (a, b, c) in enumerate(FRIENDS):
        assert a + b == c and " " not in c
        y = -i * 50
        box(f, 0, y, 110, 38, fill=YELLOW); f.text(P(55, y + 12), a, size=19)
        f.text(P(130, y + 12), "+", bold=True, size=22)
        box(f, 150, y, 100, 38, fill=PINK); f.text(P(200, y + 12), b, size=19)
        f.text(P(272, y + 12), "=", bold=True, size=22)
        box(f, 294, y, 160, 38, fill=GREEN); f.text(P(374, y + 12), c, bold=True, size=19)
    f.label(P(227, 60), "Two words join, with no space, to make one new word", color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- sun + a word
SUN_FRIENDS = ["light", "flower", "rise", "set", "glasses", "shine"]

@fig
def sun_words():
    f = Fig("sun_words")
    c = P(0, 0)
    for k in range(12):                       # rays
        f.seg(along(c, k * 30, 52), along(c, k * 30, 66), color="#f9a825", w=3)
    disc(f, c, 48, YELLOW, color="#f9a825")
    f.text(P(0, -8), "sun", bold=True, size=26)
    n = len(SUN_FRIENDS)
    for k, w in enumerate(SUN_FRIENDS):
        word = "sun" + w
        assert word.startswith("sun") and word[3:] in SUN_FRIENDS
        a = 90 - k * 360 / n
        p = along(c, a, 165)
        box(f, p[0] - 62, p[1] - 18, 124, 36, fill=ORANGE)
        f.text(P(p[0], p[1] - 6), "sun" + w, size=18)
        f.text(P(p[0], p[1] - 34), "sun + " + w, size=13, color=ANS)
    f.label(P(0, -230), "One word can join with many others", color=GIVEN, bold=True, size=16)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
