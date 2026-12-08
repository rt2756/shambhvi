"""Figures for class 2-4 English lesson 1, Letters and sounds.
The alphabet chart draws the capital and small letter of every letter from string.ascii_* and asserts
there are 26 and that exactly five (a e i o u) are coloured as vowels. The ABC-order picture sorts its
words in the script and asserts each word's first letter comes later in the alphabet than the one
before it. The ch/sh chart asserts every word in a column really contains that pair of letters. The
blends chart asserts every word starts with its blend. The rhyme picture asserts every word in the
family ends with the family's ending and that no word is repeated."""
import os, string, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#fff59d"
VOWELS = "aeiou"

# ---------------------------------------------------------------- the 26 letters, capital and small
@fig
def alphabet():
    f = Fig("alphabet")
    caps, smalls = string.ascii_uppercase, string.ascii_lowercase
    assert len(caps) == len(smalls) == 26
    W, H, per_row = 62, 56, 9
    vowels_drawn = 0
    for i, (C, s) in enumerate(zip(caps, smalls)):
        assert C.lower() == s
        r, c = divmod(i, per_row)
        x, y = c * (W + 8), -r * (H + 10)
        vowel = s in VOWELS
        vowels_drawn += vowel
        box(f, x, y, W, H, fill=PINK if vowel else BLUE)
        f.text(P(x + W / 2, y + H / 2 - 8), f"{C} {s}", bold=True, size=22)
    assert vowels_drawn == 5
    # key
    ky = -3 * (H + 10) - 4
    box(f, 0, ky, 30, 22, fill=PINK)
    f.label(P(40, ky + 5), "vowels: a, e, i, o, u", anchor="start", size=15)
    box(f, 300, ky, 30, 22, fill=BLUE)
    f.label(P(340, ky + 5), "all the other letters", anchor="start", size=15)
    f.label(P(4.5 * (W + 8) - 4, 2 * (H + 10) - 40), "26 letters — each has a capital and a small form",
            color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- putting words in ABC order
ABC_WORDS = ["mango", "apple", "kiwi", "banana", "grapes"]

@fig
def abc_order():
    f = Fig("abc_order")
    W, H, gap = 112, 40, 14
    f.label(P(0, 110), "Mixed up:", anchor="start", bold=True, size=16)
    for i, w in enumerate(ABC_WORDS):
        x = i * (W + gap)
        box(f, x, 60, W, H, fill="#ffffff", color=HELP)
        f.text(P(x + W / 2, 74), w, size=18)
    ordered = sorted(ABC_WORDS)
    for a, b in zip(ordered, ordered[1:]):
        assert string.ascii_lowercase.index(a[0]) < string.ascii_lowercase.index(b[0]), (a, b)
    f.seg(P(2 * (W + gap) + W / 2, 52), P(2 * (W + gap) + W / 2, 14), color=HELP, w=2)
    f.seg(P(2 * (W + gap) + W / 2 - 7, 24), P(2 * (W + gap) + W / 2, 14), color=HELP, w=2)
    f.seg(P(2 * (W + gap) + W / 2 + 7, 24), P(2 * (W + gap) + W / 2, 14), color=HELP, w=2)
    f.label(P(0, -4), "In ABC order (look at the first letter):", anchor="start", bold=True, size=16)
    for i, w in enumerate(ordered):
        x = i * (W + gap)
        box(f, x, -62, W, H, fill=GREEN)
        f.text(P(x + W / 2, -48), w, size=18)
        f.text(P(x + W / 2, -88), w[0], bold=True, size=20, color=ANS)
    f.label(P(2 * (W + gap) + W / 2, -116), "a  →  b  →  g  →  k  →  m", color=ANS, bold=True, size=16)
    return f

# ---------------------------------------------------------------- ch and sh
CH_SH = {
    "ch": (ORANGE, ["chair", "cheese", "chips", "lunch", "teacher"]),
    "sh": (GREEN, ["ship", "shoe", "fish", "brush", "shirt"]),
}

@fig
def ch_sh():
    f = Fig("ch_sh")
    W = 200
    for i, (pair, (col, words)) in enumerate(CH_SH.items()):
        x = i * (W + 30)
        box(f, x, 0, W, 44, fill=col)
        f.text(P(x + W / 2, 14), f"{pair}  words", bold=True, size=20)
        for j, w in enumerate(words):
            assert pair in w, (pair, w)
            k = w.index(pair)
            y = -42 - j * 40
            box(f, x + 14, y - 12, W - 28, 32, fill="#ffffff", color=HELP)
            # the word, then the word split so the two letters stand out: "lun | ch"
            parts = [q for q in (w[:k], pair, w[k + 2:]) if q]
            f.text(P(x + 58, y - 2), w, size=18)
            f.text(P(x + 136, y - 2), " | ".join(parts), size=14, color=ANS)
    f.label(P(W + 15, -250), "Two letters, ONE new sound", color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- blends sp st sk sw
BLENDS = [("sp", ["spoon", "spin", "spider"]), ("st", ["star", "stone", "story"]),
          ("sk", ["sky", "skip", "skirt"]), ("sw", ["swing", "swim", "sweet"])]

@fig
def blends():
    f = Fig("blends")
    W = 128
    for i, (b, words) in enumerate(BLENDS):
        x = i * (W + 14)
        box(f, x, 0, W, 44, fill=YELLOW)
        f.text(P(x + W / 2, 14), f"{b[0]} + {b[1]} = {b}", bold=True, size=18)
        for j, w in enumerate(words):
            assert w.startswith(b), (b, w)
            y = -42 - j * 40
            box(f, x + 10, y - 12, W - 20, 32, fill="#ffffff", color=HELP)
            f.text(P(x + 40, y - 2), w, size=17)
            f.text(P(x + 96, y - 2), b + " | " + w[2:], size=13, color=ANS)
    f.label(P(2 * (W + 14) - 7, -170), "You can still hear BOTH letters, said quickly together",
            color=GIVEN, bold=True, size=15)
    return f

# ---------------------------------------------------------------- a rhyme family
RHYME_END = "at"
RHYME_WORDS = ["cat", "hat", "mat", "bat", "rat", "fat"]

@fig
def rhyme_family():
    f = Fig("rhyme_family")
    assert len(set(RHYME_WORDS)) == len(RHYME_WORDS)
    c = P(0, 0)
    disc(f, c, 46, YELLOW)
    f.text(P(0, -8), "-" + RHYME_END, bold=True, size=28)
    n = len(RHYME_WORDS)
    for k, w in enumerate(RHYME_WORDS):
        assert w.endswith(RHYME_END), w
        p = along(c, 90 - k * 360 / n, 130)
        f.seg(along(c, 90 - k * 360 / n, 48), along(c, 90 - k * 360 / n, 100), color=HELP, w=1.6)
        box(f, p[0] - 40, p[1] - 18, 80, 36, fill=PINK)
        f.text(P(p[0], p[1] - 7), w[:-len(RHYME_END)] + " | " + RHYME_END, size=20)
    f.label(P(0, -185), "Only the first sound changes — the ending stays the same", color=GIVEN, bold=True, size=15)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
