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
SOUND_EXCEPTIONS = {"hour": True, "uniform": False,       # word -> starts with a vowel SOUND?
                    # class 4 sound tricks: silent h, u that says "you", one = "wun"
                    "honest": True, "honour": True, "useful": False, "unicorn": False, "one": False,
                    "one-rupee": False, "one-day": False, "one-way": False}

def vowel_sound(word):
    w = word.lower()
    return SOUND_EXCEPTIONS.get(w, w[0] in VOWELS)

def article(next_word):
    return "an" if vowel_sound(next_word) else "a"

for phrase in ["a dog", "an eagle", "an umbrella", "a uniform", "an hour", "a hen", "a big egg", "an old man",
               "an ice-cream man", "a chikoo", "an apricot", "an honest boy", "a useful book", "a unicorn",
               "a one-rupee coin", "an umpire", "an ugly duckling", "an olive", "an old house", "a house"]:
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

# ---------------------------------------------------------------- ⭐ class 4: sound tricks
TRICK_ROWS = [("the letter looks like a vowel, but the sound is a consonant → a", ["useful book", "unicorn", "one-rupee coin"], "a"),
              ("the letter is a consonant, but the h is silent → an", ["honest boy", "hour"], "an")]

@fig
def sound_tricks():
    f = Fig("sound_tricks")
    W = 230
    for r, (title, phrases, want) in enumerate(TRICK_ROWS):
        y = -r * 120
        f.label(P(345, y + 40), title, size=15, bold=True, color="#c62828" if want == "an" else GIVEN)
        for k, ph in enumerate(phrases):
            first = ph.split()[0]
            letter_vowel = first[0] in VOWELS
            assert letter_vowel == (want == "a"), ph          # the letter "says" the opposite of the sound
            assert article(first) == want, ph                  # ...and the sound wins
            x = k * (W + 0)
            box(f, x + 5, y - 22, W - 10, 44, fill=BLUE if want == "a" else ORANGE)
            f.text(P(x + W / 2, y - 6), hl(want, ANS) + " " + hl(ph[0], "#c62828") + ph[1:], size=18)
    f.label(P(345, -190), "say the word out loud: the first SOUND decides, not the first letter", size=15, color=HELP)
    return f

# ---------------------------------------------------------------- ⭐ class 4: a the first time, then the
def article_in_story(word, seen):
    """a / an the first time a thing comes into a story; the once we both know it."""
    if word in seen:
        return "the"
    seen.add(word)
    return article(word)

@fig
def a_then_the():
    from grammar_early_4 import draw_cat
    f = Fig("a_then_the")
    seen = set()
    W = 300
    # panel 1: Didi found a kitten under the car
    box(f, 0, -40, W, 170, fill="#ffffff", color=HELP)
    box(f, 70, 40, 160, 40, fill="#90caf9")                                 # car body
    disc(f, P(100, 40), 14, "#455a64"); disc(f, P(200, 40), 14, "#455a64")
    draw_cat(f, P(150, 2), ORANGE)
    a1 = article_in_story("kitten", seen)
    assert a1 == "a"
    f.text(P(W / 2, -27), "Didi found " + hl(a1, ANS) + " kitten.", size=18)
    f.label(P(W / 2, 108), "new — we don't know it yet", size=14, color=GIVEN)
    # panel 2: the kitten drank the milk
    x = W + 30
    box(f, x, -40, W, 170, fill="#ffffff", color=HELP)
    draw_cat(f, P(x + 120, 30), ORANGE)
    f.poly([P(x + 160, 10), P(x + 200, 10), P(x + 196, 24), P(x + 164, 24)], fill="#ffffff")   # bowl of milk
    a2 = article_in_story("kitten", seen)
    assert a2 == "the"
    f.text(P(x + W / 2, -27), hl(a2.capitalize(), ANS) + " kitten drank some milk.", size=18)
    f.label(P(x + W / 2, 108), "the same kitten — now we both know it", size=14, color=GIVEN)
    f.text(P(W + 15, 50), "→", size=26, color=HELP)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
