"""Figures for class 2-4 English lesson 6, Action words.
The sorting chart places every word from one table (SORT) and asserts each word is in exactly one
box, and that every action word passes the "I can ___" test list (CAN_DO) while no other word does.
The sentence picture boxes exactly the words listed as action words in SENTENCE. The word-search
grid is built from a placement table (HIDDEN) and asserts every hidden word reads correctly at its
place and appears in the grid exactly once. The who-does-what picture draws one line per pair in
PAIRS and asserts the right-hand column is a shuffle of the same actions."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#fff59d"

# ---------------------------------------------------------------- sort: action word or not?
CAN_DO = {"clap", "sing", "read", "jump", "eat", "sleep", "kick", "climb"}   # "I can ___" makes sense
SORT = {
    "Action words": (GREEN, ["clap", "sing", "read", "jump", "eat", "sleep", "kick", "climb"]),
    "Not action words": (PINK, ["mango", "chair", "sun", "bag", "nose", "cat", "kite", "Dadi"]),
}

@fig
def sort_words():
    f = Fig("sort_words")
    seen = []
    W, gap = 300, 30
    for i, (title, (col, words)) in enumerate(SORT.items()):
        x = i * (W + gap)
        box(f, x, 0, W, 44, fill=col)
        f.text(P(x + W / 2, 16), title, bold=True, size=19)
        for j, w in enumerate(words):
            assert (w in CAN_DO) == (title == "Action words"), w
            r, c = divmod(j, 2)
            bx, by = x + 14 + c * 140, -50 - r * 44
            box(f, bx, by, 132, 34, fill="#ffffff", color=HELP)
            f.text(P(bx + 66, by + 11), w, size=17)
            seen.append(w)
    assert len(seen) == len(set(seen)), "a word is in two boxes"
    f.label(P(W + gap / 2, -232), "Test: “I can ___.”  I can clap ✓   I can mango ✗",
            color=GIVEN, bold=True, size=15)
    return f

# ---------------------------------------------------------------- spot the action words in a sentence
SENTENCE = [("Dadi", False), ("cooks", True), ("dal", False), ("and", False), ("Raju", False),
            ("eats", True), ("it", False), ("happily.", False)]

@fig
def spot_action():
    f = Fig("spot_action")
    x, CW = 0, 12.5
    found = []
    for word, action in SENTENCE:
        w = len(word) * CW + 18
        if action:
            box(f, x, -14, w, 38, fill=GREEN)
            f.seg(P(x + w / 2, -16), P(x + w / 2, -48), color=HELP, w=1.6)
            f.text(P(x + w / 2, -66), "action", color=ANS, bold=True, size=15)
            found.append(word)
        f.label(P(x + w / 2, 0), word, bold=action, size=21)
        x += w + 8
    assert found == ["cooks", "eats"]
    f.label(P(x / 2, 46), "Ask: what does someone DO?  Dadi cooks.  Raju eats.", color=GIVEN, size=15)
    return f

# ---------------------------------------------------------------- word search
N = 7
HIDDEN = [  # word, row, col, direction ("across" = left to right, "down" = top to bottom)
    ("JUMP", 0, 0, "across"),
    ("SWIM", 2, 1, "across"),
    ("CLAP", 5, 0, "across"),
    ("KICK", 6, 2, "across"),
    ("HOP", 0, 6, "down"),
    ("READ", 1, 0, "down"),
    ("SING", 2, 5, "down"),
]
FILL = "QXBZTUVLYWQZBXTUVYWQZXBTUVYWZQXBTUVWYZQX"

def build_grid():
    g = [[None] * N for _ in range(N)]
    for word, r, c, d in HIDDEN:
        for k, ch in enumerate(word):
            rr, cc = (r, c + k) if d == "across" else (r + k, c)
            assert g[rr][cc] in (None, ch), f"{word} clashes at {rr},{cc}"
            g[rr][cc] = ch
    it = iter(FILL)
    for r in range(N):
        for c in range(N):
            if g[r][c] is None:
                g[r][c] = next(it)
    return g

def count_in(g, word):
    lines = ["".join(row) for row in g] + ["".join(g[r][c] for r in range(N)) for c in range(N)]
    return sum(line.count(word) for line in lines)

GRID = build_grid()
for _w, *_ in HIDDEN:
    assert count_in(GRID, _w) == 1, _w

@fig
def word_search():
    f = Fig("word_search")
    S = 44
    for r in range(N):
        for c in range(N):
            box(f, c * S, -r * S, S, S, fill="#ffffff", color=HELP)
            f.text(P(c * S + S / 2, -r * S + 15), GRID[r][c], bold=True, size=20)
    # the first word is done for you: shade JUMP
    w, r, c, d = HIDDEN[0]
    for k in range(len(w)):
        box(f, (c + k) * S + 4, -r * S + 4, S - 8, S - 8, fill=YELLOW, color=ANS)
        f.text(P((c + k) * S + S / 2, -r * S + 15), w[k], bold=True, size=20)
    lx = N * S + 30
    f.text(P(lx, S - 10), "Find 7 action words", anchor="start", bold=True, size=17, color=GIVEN)
    for i, (word, *_rest) in enumerate(HIDDEN):
        f.text(P(lx + 10, S - 46 - i * 34), word.lower() + (" ✓" if i == 0 else ""), anchor="start", size=17,
               color=ANS if i == 0 else INK)
    f.label(P(lx, -(N - 1) * S + 4), "across →  or  down ↓", anchor="start", color=HELP, size=15)
    return f

# ---------------------------------------------------------------- who does what?
PAIRS = [("frog", "hops"), ("fish", "swims"), ("cow", "moos"), ("bee", "buzzes"), ("horse", "gallops")]
RIGHT = ["moos", "gallops", "hops", "buzzes", "swims"]

@fig
def who_does_what():
    f = Fig("who_does_what")
    assert sorted(RIGHT) == sorted(a for _, a in PAIRS) and RIGHT != [a for _, a in PAIRS]
    for i, (who, _) in enumerate(PAIRS):
        box(f, 0, -i * 54, 120, 40, fill=ORANGE)
        f.text(P(60, -i * 54 + 14), who, bold=True, size=18)
    for j, act in enumerate(RIGHT):
        box(f, 300, -j * 54, 140, 40, fill=GREEN)
        f.text(P(370, -j * 54 + 14), act, bold=True, size=18)
    for i, (who, act) in enumerate(PAIRS):
        j = RIGHT.index(act)
        f.seg(P(122, -i * 54 + 20), P(298, -j * 54 + 20), color=GIVEN, w=2)
    f.text(P(60, 56), "Who?", bold=True, size=17, color=GIVEN)
    f.text(P(370, 56), "Does what?", bold=True, size=17, color=ANS)
    return f

# ---------------------------------------------------------------- ⭐ class 4: one word, two jobs
TWO_JOBS = [("I", None), ("swing", "action"), ("on", None), ("a", None), ("swing.", "naming")]
NAMING_MARKERS = {"a", "an", "the", "my"}   # a word right after one of these is naming a thing

@fig
def swing_two_ways():
    f = Fig("swing_two_ways")
    x, CW = 0, 13
    jobs = []
    for i, (word, job) in enumerate(TWO_JOBS):
        w = max(len(word) * CW + 22, 44)
        if job:
            prev = TWO_JOBS[i - 1][0].lower()
            assert (job == "naming") == (prev in NAMING_MARKERS), word
            col, cap1, cap2 = (GREEN, "action word", "what I do") if job == "action" else (ORANGE, "naming word", "a thing")
            box(f, x, -14, w, 40, fill=col)
            f.seg(P(x + w / 2, -16), P(x + w / 2, -46), color=HELP, w=1.6)
            f.label(P(x + w / 2, -64), cap1, color=ANS if job == "action" else GIVEN, bold=True, size=15)
            f.label(P(x + w / 2, -84), cap2, color=HELP, size=14)
            jobs.append(job)
        f.label(P(x + w / 2, 0), word, bold=bool(job), size=22)
        x += w + 10
    assert jobs == ["action", "naming"]
    assert TWO_JOBS[1][0].strip(".") == TWO_JOBS[4][0].strip(".")   # the very same word
    f.label(P(x / 2, 50), "Same word, two jobs: look at what it does in the sentence.", color=GIVEN, size=15)
    return f

# ---------------------------------------------------------------- ⭐ class 4: how-words
HOW_SENTENCES = [
    [("The", None), ("tortoise", None), ("walks", "action"), ("slowly.", "how")],
    [("The", None), ("rabbit", None), ("runs", "action"), ("quickly.", "how")],
]
HOW_FROM = {"slowly": "slow", "quickly": "quick"}   # describing word + ly

@fig
def how_words():
    f = Fig("how_words")
    CW = 13
    for r, sent in enumerate(HOW_SENTENCES):
        y = -r * 120
        x, pos = 0, {}
        for word, job in sent:
            w = len(word) * CW + 22
            if job:
                box(f, x, y - 14, w, 40, fill=GREEN if job == "action" else BLUE)
                pos[job] = (x, w)
            f.label(P(x + w / 2, y), word, bold=bool(job), size=21)
            if job == "how":
                bare = word.strip(".")
                assert bare == HOW_FROM[bare] + "ly", bare
            x += w + 10
        (ax, aw), (hx, hw) = pos["action"], pos["how"]
        assert hx > ax, "the how-word comes after its action here"
        a, b = P(hx + hw / 2, y - 16), P(ax + aw / 2, y - 16)
        f.seg(a, P(a[0], y - 44), color=ANS, w=1.8)
        f.seg(P(a[0], y - 44), P(b[0], y - 44), color=ANS, w=1.8)
        f.seg(P(b[0], y - 44), b, color=ANS, w=1.8)
        f.poly([b, add(b, (-6, -11)), add(b, (6, -11))], fill=ANS, color=ANS)
        f.label(P((a[0] + b[0]) / 2, y - 62), "how?", color=ANS, bold=True, size=15)
    f.label(P(170, 46), "A how-word tells HOW the action is done.", color=GIVEN, bold=True, size=15)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
