"""Figures for class 2-4 English lesson 2, Sentences.
The sentence-or-not chart asserts every word group in the "sentence" column starts with a capital and
ends with a full stop or question mark, and every group in the "not a sentence" column does not.
The capital-and-full-stop picture asserts its sentence really starts with a capital and ends with '.'.
The telling-and-asking picture asserts the telling sentence ends with '.' and the asking one with '?'.
The jumbled-words picture asserts the word cards above and the sentence below use exactly the same
words (only the order, the capital and the full stop change). The sentence-builder table asserts every
row is "who" + "did what" + "more", so any row read across makes a sentence."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#fff59d"

def is_sentence(s):
    return s[0].isupper() and s[-1] in ".?"

# ---------------------------------------------------------------- sentence or not?
YES = ["Riya plays with a ball.", "The cat drinks milk.", "Where is my bag?"]
NO = ["the big red", "plays with a", "my bag in"]

@fig
def sentence_or_not():
    f = Fig("sentence_or_not")
    W = 300
    for i, (head, col, items, ok) in enumerate([("A sentence ✓", GREEN, YES, True),
                                                 ("Not a sentence ✗", PINK, NO, False)]):
        x = i * (W + 30)
        box(f, x, 0, W, 44, fill=col)
        f.text(P(x + W / 2, 14), head, bold=True, size=20)
        for j, s in enumerate(items):
            assert is_sentence(s) == ok, s
            y = -44 - j * 44
            box(f, x + 12, y - 14, W - 24, 36, fill="#ffffff", color=HELP)
            f.text(P(x + W / 2, y - 2), s, size=18)
    f.label(P(W + 15, -180), "A sentence makes complete sense on its own", color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- capital letter and full stop
CAP_SENT = "Dadi makes hot rotis."

@fig
def capital_and_stop():
    f = Fig("capital_and_stop")
    assert CAP_SENT[0].isupper() and CAP_SENT.endswith(".")
    CW = 15.4
    w = len(CAP_SENT) * CW
    box(f, -10, -16, w + 20, 46, fill=YELLOW)
    f.text(P(w / 2, 0), CAP_SENT, size=26)
    # arrow to the first letter
    f.seg(P(6, -20), P(6, -62), color=ANS, w=2.2)
    f.seg(P(0, -28), P(6, -20), color=ANS, w=2.2); f.seg(P(12, -28), P(6, -20), color=ANS, w=2.2)
    f.label(P(-6, -82), "starts with a CAPITAL letter", anchor="start", color=ANS, bold=True, size=16)
    # arrow to the full stop
    f.seg(P(w - 4, -20), P(w - 4, -62), color=ASK, w=2.2)
    f.seg(P(w - 10, -28), P(w - 4, -20), color=ASK, w=2.2); f.seg(P(w + 2, -28), P(w - 4, -20), color=ASK, w=2.2)
    f.label(P(w + 10, -112), "ends with a full stop", anchor="end", color=ASK, bold=True, size=16)
    return f

# ---------------------------------------------------------------- telling and asking sentences
TELL = "The mango is sweet."
ASK_S = "Is the mango sweet?"

@fig
def telling_asking():
    f = Fig("telling_asking")
    assert TELL.endswith(".") and ASK_S.endswith("?")
    assert sorted(TELL.lower().strip(".").split()) == sorted(ASK_S.lower().strip("?").split())
    W, H = 280, 120
    for i, (head, s, col, mark) in enumerate([("Telling sentence", TELL, GREEN, "a full stop  ."),
                                               ("Asking sentence", ASK_S, BLUE, "a question mark  ?")]):
        x = i * (W + 40)
        box(f, x, 0, W, H, fill=col)
        f.text(P(x + W / 2, H - 30), head, bold=True, size=19)
        f.text(P(x + W / 2, H / 2 - 12), s, size=20)
        assert s.endswith(mark[-1])
        f.text(P(x + W / 2, 14), f"ends with {mark}", color=GIVEN, bold=True, size=16)
    f.label(P(W + 20, -26), "Same words — different order, different end mark", color=INK, size=15)
    return f

# ---------------------------------------------------------------- jumbled words
JUMBLED = ["kite", "flies", "a", "Raju"]
FIXED = "Raju flies a kite."

@fig
def jumbled():
    f = Fig("jumbled")
    assert sorted(w.lower() for w in JUMBLED) == sorted(FIXED.lower().strip(".").split())
    assert is_sentence(FIXED)
    W, gap = 96, 14
    f.label(P(0, 104), "Mixed-up word cards:", anchor="start", bold=True, size=16)
    for i, w in enumerate(JUMBLED):
        x = i * (W + gap)
        box(f, x, 50, W, 40, fill=ORANGE)
        f.text(P(x + W / 2, 64), w, size=19)
    mid = 2 * (W + gap) - gap / 2
    f.seg(P(mid, 44), P(mid, 6), color=HELP, w=2)
    f.seg(P(mid - 7, 16), P(mid, 6), color=HELP, w=2); f.seg(P(mid + 7, 16), P(mid, 6), color=HELP, w=2)
    labels = ["who?", "does what?", "", "what?"]
    for i, w in enumerate(FIXED.strip(".").split()):
        x = i * (W + gap)
        box(f, x, -50, W, 40, fill=GREEN)
        f.text(P(x + W / 2, -36), w + ("." if i == 3 else ""), size=19)
        if labels[i]:
            f.text(P(x + W / 2, -76), labels[i], color=GIVEN, bold=True, size=15)
    return f

# ---------------------------------------------------------------- sentence builder
BUILD = [("Maa", "cooks", "dal for us."), ("The dog", "chases", "the cat."),
         ("I", "fly", "a kite."), ("Rahul", "reads", "a story.")]

@fig
def sentence_builder():
    f = Fig("sentence_builder")
    cols = [("Who?", PINK, 150), ("Does what?", ORANGE, 150), ("What / where?", BLUE, 190)]
    x = 0
    for k, (head, col, W) in enumerate(cols):
        box(f, x, 0, W, 40, fill=col)
        f.text(P(x + W / 2, 13), head, bold=True, size=18)
        for j, row in enumerate(BUILD):
            assert len(row) == 3 and row[0][0].isupper() and row[2].endswith(".")
            y = -40 - j * 40
            box(f, x, y, W, 40, fill="#ffffff", color=HELP)
            f.text(P(x + W / 2, y + 13), row[k], size=17)
        x += W
    f.label(P(x / 2, -200), "Read any row across: it makes a sentence", color=GIVEN, bold=True, size=16)
    return f

# ---------------------------------------------------------------- ⭐ class 4: word chunks
CARDS = ["garden", "in", "the", "Dadi", "flowers", "waters", "the", "morning", "every"]
CHUNKS = [("Dadi", "who?", PINK), ("waters", "does what?", ORANGE), ("the flowers", "what?", BLUE),
          ("in the garden", "where?", GREEN), ("every morning", "when?", YELLOW)]

@fig
def chunks():
    f = Fig("chunks")
    words = " ".join(c for c, _, _ in CHUNKS).split()
    assert sorted(words) == sorted(CARDS), "the chunks must use exactly the cards"
    sent = " ".join(words) + "."
    assert is_sentence(sent) and len(words) == len(CARDS)
    W = 76
    f.label(P(0, 132), f"{len(CARDS)} mixed-up word cards:", anchor="start", bold=True, size=16)
    for i, w in enumerate(CARDS):
        box(f, i * (W + 6), 80, W, 38, fill="#ffffff", color=HELP)
        f.text(P(i * (W + 6) + W / 2, 93), w, size=16)
    f.label(P(0, 52), f"glued into {len(CHUNKS)} chunks:", anchor="start", bold=True, size=16)
    x = 0
    for c, q, col in CHUNKS:
        cw = 26 + len(c) * 10.5
        box(f, x, -4, cw, 40, fill=col)
        f.text(P(x + cw / 2, 9), c, size=17, bold=True)
        f.text(P(x + cw / 2, -24), q, color=GIVEN, bold=True, size=14)
        x += cw + 8
    f.label(P(x / 2, -62), sent, color=ANS, bold=True, size=18)
    return f

# ---------------------------------------------------------------- ⭐ class 4: who - does - what
SVO = ("The dog", "chased", "the cat")

@fig
def who_does_what():
    f = Fig("who_does_what")
    who, does, what = SVO
    swapped = (what[0].upper() + what[1:], does, who[0].lower() + who[1:])
    rows = [SVO, swapped]
    # same words, only who and what change places
    assert sorted(" ".join(rows[0]).lower().split()) == sorted(" ".join(rows[1]).lower().split())
    assert rows[1][0].lower() == rows[0][2].lower() and rows[1][2].lower() == rows[0][0].lower()
    cols = [("Who? (doer)", PINK, 150), ("Does?", ORANGE, 120), ("What?", BLUE, 150)]
    x = 0
    for head, col, W in cols:
        box(f, x, 0, W, 38, fill=col)
        f.text(P(x + W / 2, 12), head, bold=True, size=16)
        x += W
    for j, row in enumerate(rows):
        y = -58 - j * 92
        x = 0
        for k, (part, (_, col, W)) in enumerate(zip(row, cols)):
            box(f, x, y, W, 40, fill="#ffffff", color=INK)
            f.text(P(x + W / 2, y + 13), part + ("." if k == 2 else ""), size=18)
            x += W
        # arrow from the doer, over the action, down to the thing it is done to
        f.seg(P(75, y - 4), P(75, y - 24), color=ASK, w=2)
        f.seg(P(75, y - 24), P(345, y - 24), color=ASK, w=2)
        f.seg(P(345, y - 24), P(345, y - 4), color=ASK, w=2)
        f.seg(P(339, y - 12), P(345, y - 4), color=ASK, w=2); f.seg(P(351, y - 12), P(345, y - 4), color=ASK, w=2)
        doer = row[0].split()[-1]
        f.label(P(440, y + 13), f"the {doer} does the chasing", anchor="start", color=ASK, bold=True, size=15)
    return f

# ---------------------------------------------------------------- ⭐ class 4: growing a sentence
GROW = ["Meera sang", "a song", "on the stage", "on Friday", "because her teacher asked her"]
GROW_Q = ["who + does", "what?", "where?", "when?", "why?"]

@fig
def grow_sentence():
    f = Fig("grow_sentence")
    lines = [" ".join(GROW[:k + 1]) + "." for k in range(len(GROW))]
    for a, b in zip(lines, lines[1:]):
        assert b.startswith(a[:-1] + " ") and len(b) > len(a), (a, b)   # each step keeps the last one
    assert all(is_sentence(s) for s in lines)
    for k, s in enumerate(lines):
        y = -k * 46
        w = 24 + len(s) * 9.2
        box(f, k * 14, y, w, 38, fill=[PINK, ORANGE, BLUE, GREEN, YELLOW][k])
        f.text(P(k * 14 + 12, y + 12), s, anchor="start", size=16)
        f.label(P(-14, y + 12), GROW_Q[k], anchor="end", color=GIVEN, bold=True, size=15)
    f.label(P(-90, -k * 46 - 34), "Each line keeps the one above and adds one chunk", anchor="start",
            color=GIVEN, bold=True, size=16)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
