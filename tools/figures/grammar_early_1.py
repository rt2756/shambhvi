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

# ---------------------------------------------------------------- the short vowel sound in the middle
# each word has exactly one vowel letter, and it is the row's vowel
SHORT = [("a", ["cat", "pan", "bag"]), ("e", ["pen", "hen", "bed"]), ("i", ["pin", "fish", "ship"]),
         ("o", ["top", "fox", "pot"]), ("u", ["bus", "cup", "duck"])]

@fig
def short_vowels():
    f = Fig("short_vowels")
    assert [v for v, _ in SHORT] == list(VOWELS)
    W, H = 96, 40
    for r, (v, words) in enumerate(SHORT):
        y = -r * (H + 8)
        box(f, 0, y, 60, H, fill=PINK)
        f.text(P(30, y + 12), v, bold=True, size=24)
        for c, w in enumerate(words):
            vs = [ch for ch in w if ch in VOWELS]
            assert vs == [v], (v, w)
            i = w.index(v)
            x = 76 + c * (W + 10)
            box(f, x, y, W, H, fill="#ffffff", color=HELP)
            f.text(P(x + W / 2, y + 12), f"{w[:i]} {w[i]} {w[i+1:]}".strip(), size=20)
    f.label(P(200, -5 * (H + 8) + 14), "One vowel in the middle gives each word its sound", color=GIVEN, bold=True, size=15)
    return f

# change only the middle letter: every row is a real word made of the same first and last letter
MIDDLE = ("b", "g", ["bag", "beg", "big", "bog", "bug"],
          ["a cloth bag", "to ask again and again", "not small", "wet, muddy land", "a tiny insect"])

@fig
def change_middle():
    f = Fig("change_middle")
    first, last, words, means = MIDDLE
    assert len(words) == len(means) == 5
    for k, (w, m) in enumerate(zip(words, means)):
        assert w[0] == first and w[-1] == last and len(w) == 3 and w[1] == VOWELS[k], w
        y = -k * 50
        tile_row(f, 0, y, w, W=40)
        box(f, 40, y, 40, 40, fill=PINK)
        f.text(P(60, y + 13), w[1], size=22, bold=True)
        f.label(P(140, y + 13), m, anchor="start", size=16)
    f.label(P(170, 60), f"{first} _ {last}: change the middle sound, get a new word", color=GIVEN, bold=True, size=15)
    return f

# ---------------------------------------------------------------- clapping the beats (syllables)
# each word split into its beats; the beats must join back into the word, each beat must hold a vowel
# letter (or y), and the clap count is the number of beats
BEATS = [["cat"], ["pea", "cock"], ["mon", "key"], ["dust", "bin"], ["but", "ter", "fly"], ["Fa", "ri", "da"],
         ["ba", "na", "na"]]

@fig
def syllables():
    f = Fig("syllables")
    W, H = 70, 38
    for r, beats in enumerate(BEATS):
        y = -r * (H + 12)
        word = "".join(beats)
        assert all(any(ch in "aeiouyAEIOU" for ch in b) for b in beats), beats
        f.label(P(0, y + 11), word, anchor="start", bold=True, size=18)
        for c, b in enumerate(beats):
            x = 130 + c * (W + 8)
            box(f, x, y, W, H, fill=[YELLOW, GREEN, BLUE][c])
            f.text(P(x + W / 2, y + 11), b, size=19)
        n = len(beats)
        f.label(P(130 + 3 * (W + 8) + 14, y + 11), "👏" * n + f"  {n} clap" + ("s" if n > 1 else ""), anchor="start", size=16)
    f.label(P(230, 66), "One clap for each beat", color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- ⭐ class 4: silent letters
# word, indices of the silent letters, the spelling pattern that hides them
SILENT = [("knife", [0], "kn at the start"), ("write", [0], "wr at the start"), ("lamb", [3], "mb at the end"),
          ("calm", [2], "alm"), ("light", [2, 3], "igh"), ("hour", [0], "silent h")]
GREY = "#eceff1"

def tile_row(f, x, y, word, grey=(), W=34, H=40, fill=YELLOW):
    """Draw a word as letter tiles; tiles whose index is in grey are drawn grey and crossed out."""
    for i, ch in enumerate(word):
        g = i in grey
        box(f, x + i * W, y, W, H, fill=GREY if g else fill, color=HELP if g else INK)
        f.text(P(x + i * W + W / 2, y + 13), ch, color=HELP if g else INK, size=22, bold=not g)
        if g:
            f.seg(P(x + i * W + 5, y + 5), P(x + i * W + W - 5, y + H - 5), color=ASK, w=2.4)

@fig
def silent_letters():
    f = Fig("silent_letters")
    pats = {"kn at the start": lambda w, s: w.startswith("kn") and s == [0],
            "wr at the start": lambda w, s: w.startswith("wr") and s == [0],
            "mb at the end": lambda w, s: w.endswith("mb") and s == [len(w) - 1],
            "alm": lambda w, s: "alm" in w and w[s[0]] == "l",
            "igh": lambda w, s: "igh" in w and "".join(w[i] for i in s) == "gh",
            "silent h": lambda w, s: w[0] == "h" and s == [0]}
    for k, (w, s, pat) in enumerate(SILENT):
        assert pats[pat](w, s), w
        assert all(0 <= i < len(w) for i in s)
        col, row = k % 2, k // 2
        x, y = col * 360, -row * 64
        tile_row(f, x, y, w, grey=s)
        silent = "".join(w[i] for i in s)
        f.label(P(x + len(w) * 34 + 12, y + 13), f"silent {silent}", anchor="start", color=ASK, bold=True, size=16)
    f.label(P(345, -150), "The grey letters are written but not said", color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- ⭐ class 4: double letters
DOUBLE = [("hoping", "HOPE-ing", "wishing", "hopping", "HOP-ing", "jumping on one leg"),
          ("taping", "TAPE-ing", "sticking with tape", "tapping", "TAP-ing", "knocking lightly"),
          ("diner", "DIE-ner", "a person eating", "dinner", "DIN-ner", "the night meal")]

@fig
def double_letters():
    f = Fig("double_letters")
    for k, (one, say1, mean1, two, say2, mean2) in enumerate(DOUBLE):
        # the second word is the first with exactly one consonant doubled
        idx = [i for i in range(len(two) - 1) if two[i] == two[i + 1]]
        assert len(idx) == 1 and two[:idx[0]] + two[idx[0] + 1:] == one, (one, two)
        assert two[idx[0]] not in VOWELS and two[idx[0] - 1] in VOWELS
        y = -k * 96
        tile_row(f, 0, y, one, fill=BLUE, W=30)
        f.label(P(0, y - 22), f"{say1} — {mean1}", anchor="start", color=GIVEN, bold=True, size=14)
        x2 = 300
        for i, ch in enumerate(two):
            dbl = i in (idx[0], idx[0] + 1)
            box(f, x2 + i * 30, y, 30, 40, fill=PINK if dbl else GREEN)
            f.text(P(x2 + i * 30 + 15, y + 13), ch, size=22, bold=True)
        f.label(P(x2, y - 22), f"{say2} — {mean2}", anchor="start", color=ANS, bold=True, size=14)
    f.label(P(260, -250), "A double letter keeps the vowel before it short", color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- ⭐ class 4: rhymes by sound
# each word with how it sounds (a simple sound-spelling); all words in a family must end in the family's
# sound, and the family must use at least three different spellings for it
RHYME_SOUNDS = [("-ite", [("kite", "kite"), ("night", "nite"), ("bite", "bite"), ("white", "wite")]),
                ("-ay", [("play", "play"), ("grey", "gray"), ("they", "thay"), ("weigh", "way")]),
                ("-air", [("chair", "chair"), ("bear", "bair"), ("share", "shair"), ("where", "wair")])]

@fig
def rhyme_sounds():
    f = Fig("rhyme_sounds")
    W = 200
    for k, (snd, words) in enumerate(RHYME_SOUNDS):
        end = snd[1:]
        assert all(say.endswith(end) for _, say in words), snd
        spellings = {w[-len(end) - 1:] for w, _ in words}
        assert len(spellings) >= 3, (snd, spellings)
        x = k * (W + 24)
        box(f, x, 0, W, 44, fill=YELLOW)
        f.text(P(x + W / 2, 13), "sound " + snd, bold=True, size=19)
        for j, (w, _) in enumerate(words):
            y = -44 - j * 40
            box(f, x, y, W, 40, fill="#ffffff", color=HELP)
            f.text(P(x + W / 2, y + 13), w, size=19)
    f.label(P((3 * W + 48) / 2, -230), "Same ending sound — different spellings", color=GIVEN, bold=True, size=16)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
