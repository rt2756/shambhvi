"""Figures for class 2-4 English lesson 5, A and an.
One function, article(), chooses a / an from the first SOUND of the next word (VOWEL_SOUND_START lists
the words whose first letter and first sound disagree); every a / an drawn in a figure is asserted
to equal article(next word). The alphabet picture draws all 26 letters and asserts exactly five are
vowels. The next-word picture asserts that the article depends on the word straight after it, not on
the naming word at the end."""
import os, string, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc
from grammar_early_4 import Fig, hl

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, ORANGE, GREEN = "#bbdefb", "#ffe0b2", "#c8e6c9"
VOWELS = "aeiou"
SOUND_EXCEPTIONS = {"hour": True, "uniform": False}       # word -> starts with a vowel SOUND?

def vowel_sound(word):
    w = word.lower()
    return SOUND_EXCEPTIONS.get(w, w[0] in VOWELS)

def article(next_word):
    return "an" if vowel_sound(next_word) else "a"

for phrase in ["a dog", "an eagle", "an umbrella", "a uniform", "an hour", "a hen", "a big egg", "an old man",
               "an ice-cream man", "a chikoo", "an apricot"]:
    art, nxt = phrase.split(" ", 1)
    assert article(nxt.split()[0]) == art, phrase

# ---------------------------------------------------------------- the alphabet: vowels and consonants
@fig
def vowels():
    f = Fig("vowels")
    letters = string.ascii_lowercase
    assert len(letters) == 26
    nv = 0
    for i, ch in enumerate(letters):
        row, col = divmod(i, 13)
        x, y = col * 46, -row * 58
        if ch in VOWELS:
            disc(f, P(x, y), 20, ORANGE)
            nv += 1
            f.text(P(x, y - 2), ch, bold=True, size=20, color="#c62828")
        else:
            box(f, x - 18, y - 18, 36, 36, fill=BLUE)
            f.text(P(x, y - 2), ch, size=19)
    assert nv == 5 and 26 - nv == 21
    disc(f, P(40, -128), 12, ORANGE)
    f.label(P(60, -128), "5 vowels: a, e, i, o, u", anchor="start", size=16, bold=True)
    box(f, 300, -140, 24, 24, fill=BLUE)
    f.label(P(334, -128), "21 consonants", anchor="start", size=16, bold=True)
    return f

# ---------------------------------------------------------------- a list and an list
A_WORDS = ["dog", "cow", "sparrow", "pigeon", "hen"]
AN_WORDS = ["ant", "eagle", "ink pot", "owl", "umbrella"]

@fig
def a_or_an():
    f = Fig("a_or_an")
    W, H = 250, 44
    for ci, (title, words, fill, want) in enumerate([("a  + consonant sound", A_WORDS, BLUE, "a"),
                                                     ("an  + vowel sound", AN_WORDS, ORANGE, "an")]):
        x = ci * (W + 30)
        box(f, x, 0, W, H, fill=fill)
        f.text(P(x + W / 2, H / 2 - 6), title, bold=True, size=17)
        for j, w in enumerate(words):
            y = -44 - j * 44
            art = article(w)
            assert art == want, w
            box(f, x + 10, y - 14, W - 20, 36, fill="#ffffff", color=HELP)
            colour = "#c62828" if want == "an" else GIVEN
            f.text(P(x + W / 2, y - 2), hl(art, ANS) + " " + hl(w[0], colour) + w[1:], size=18)
    f.label(P(265, -270), "an puts an n between two open sounds, so they slide: a-n-ant", color=GIVEN, size=15)
    return f

# ---------------------------------------------------------------- the very next word decides
ROWS = [["egg"], ["big", "egg"], ["old", "egg"], ["man"], ["old", "man"]]

@fig
def next_word():
    f = Fig("next_word")
    for i, words in enumerate(ROWS):
        y = -i * 56
        art = article(words[0])
        f.text(P(30, y), art, bold=True, size=20, color=ANS)
        x = 70
        first = words[0]
        colour = "#c62828" if vowel_sound(first) else GIVEN
        box(f, x - 6, y - 18, len(first) * 12 + 22, 38, fill=ORANGE if vowel_sound(first) else BLUE)
        f.text(P(x + 5, y), hl(first[0], colour) + first[1:], size=20, anchor="start")
        f.seg(P(47, y), P(x - 10, y), color=HELP, w=1.6)                 # arrow: a/an → next word
        f.seg(P(x - 10, y), P(x - 15, y + 5), color=HELP, w=1.6)
        f.seg(P(x - 10, y), P(x - 15, y - 5), color=HELP, w=1.6)
        if len(words) > 1:
            f.text(P(x + len(first) * 12 + 30, y), words[1], size=20, anchor="start")
        why = "vowel sound → an" if art == "an" else "consonant sound → a"
        f.label(P(250, y), f"next word starts with {first[0]}: {why}", anchor="start", size=15,
                color="#c62828" if art == "an" else GIVEN)
    # both sides of the point: same naming word, different article
    assert article("egg") == "an" and article("big") == "a"
    assert article("man") == "a" and article("old") == "an"
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
