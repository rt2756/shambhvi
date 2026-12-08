"""Figures for class 2-4 English lesson 12, Joining words (and, but).
The pairs picture draws one line per pair in PAIRS and asserts the right column is a shuffle of the
same partners. The joining picture builds the joined sentence from the two short ones by rule (keep
what is the same once, put 'and' between the two different parts) and asserts it equals the sentence
written in the notes. The and/but picture marks each sentence pair as liked/not liked and asserts the
joining word is 'and' when both parts point the same way and 'but' when they point opposite ways."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#fff59d"

# ---------------------------------------------------------------- word pairs that go together
PAIRS = [("cup", "saucer"), ("bread", "butter"), ("shoes", "socks"), ("brush", "paste"), ("dal", "rice")]
RIGHT = ["socks", "rice", "saucer", "paste", "butter"]

@fig
def and_pairs():
    f = Fig("and_pairs")
    assert sorted(RIGHT) == sorted(b for _, b in PAIRS) and RIGHT != [b for _, b in PAIRS]
    for i, (a, _) in enumerate(PAIRS):
        box(f, 0, -i * 54, 120, 40, fill=ORANGE)
        f.text(P(60, -i * 54 + 14), a, bold=True, size=18)
    for j, b in enumerate(RIGHT):
        box(f, 300, -j * 54, 120, 40, fill=BLUE)
        f.text(P(360, -j * 54 + 14), b, bold=True, size=18)
    for i, (a, b) in enumerate(PAIRS):
        j = RIGHT.index(b)
        f.seg(P(122, -i * 54 + 20), P(298, -j * 54 + 20), color=GIVEN, w=2)
    f.label(P(210, 60), "cup and saucer · bread and butter", color=ANS, bold=True, size=16)
    return f

# ---------------------------------------------------------------- two sentences become one
S1 = ["The", "cat", "sat", "on", "the", "mat."]
S2 = ["The", "dog", "sat", "on", "the", "mat."]
JOINED = "The cat and the dog sat on the mat."

def join(a, b):
    diff = [k for k in range(len(a)) if a[k] != b[k]]
    assert len(a) == len(b) and len(diff) == 1, "the two sentences differ in exactly one word"
    k = diff[0]
    before = a[:k]
    out = before + [a[k], "and"] + ([w.lower() for w in before] if before else []) + [b[k]] + a[k + 1:]
    return " ".join(out)

def strip(f, words, y, hi, col, x0=0):
    x, CW = x0, 12.5
    for k, w in enumerate(words):
        wd = len(w) * CW + 18
        if k in hi:
            box(f, x, y - 14, wd, 38, fill=col)
        f.label(P(x + wd / 2, y), w, bold=k in hi, size=20)
        x += wd + 6
    return x

@fig
def join_sentences():
    f = Fig("join_sentences")
    assert join(S1, S2) == JOINED
    strip(f, S1, 120, {1}, ORANGE)
    strip(f, S2, 70, {1}, ORANGE)
    f.seg(P(180, 40), P(180, 8), color=HELP, w=2)
    f.seg(P(180, 8), P(172, 20), color=HELP, w=2); f.seg(P(180, 8), P(188, 20), color=HELP, w=2)
    words = JOINED.split()
    strip(f, words, -20, {1, 2, 4}, GREEN)
    f.label(P(0, -64), "Say the same part (sat on the mat) only once.", anchor="start", color=GIVEN, size=15)
    return f

# ---------------------------------------------------------------- and or but?
ROWS = [  # part 1, is it a yes (+) or a no (-), part 2, + or -, joining word
    ("I like mangoes", +1, "I like grapes", +1, "and"),
    ("I like milk", +1, "I don't like tea", -1, "but"),
    ("Dadu is old", -1, "he is strong", +1, "but"),
    ("It was hot", -1, "we were thirsty", -1, "and"),
]

@fig
def and_or_but():
    f = Fig("and_or_but")
    for i, (a, sa, b, sb, word) in enumerate(ROWS):
        assert word == ("and" if sa == sb else "but"), (a, b)
        y = -i * 62
        box(f, 0, y, 230, 42, fill=GREEN if sa > 0 else PINK)
        f.text(P(115, y + 15), a, size=17)
        box(f, 250, y, 80, 42, fill=YELLOW if word == "and" else ORANGE)
        f.text(P(290, y + 15), word, bold=True, size=19, color=GIVEN if word == "and" else ASK)
        box(f, 350, y, 230, 42, fill=GREEN if sb > 0 else PINK)
        f.text(P(465, y + 15), b, size=17)
    f.text(P(115, 60), "first part", bold=True, size=16, color=HELP)
    f.text(P(465, 60), "second part", bold=True, size=16, color=HELP)
    f.label(P(290, -244), "same way → and      opposite way → but", color=INK, bold=True, size=16)
    f.label(P(290, -272), "green = a happy part, pink = a not-so-happy part", color=HELP, size=15)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
