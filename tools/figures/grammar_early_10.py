"""Figures for class 2-4 English lesson 10, Yesterday words (-ed).
Every -ed word drawn comes from one spelling function, past(), which follows the three rules taught
in the notes (add -ed; a word ending in e adds only -d; a short word ending vowel + consonant doubles
the last letter). Each chart asserts its written past form equals past(word) and that each word is
shown under the rule past() actually used. The today/yesterday picture asserts its two sentences
differ only in the action word, and that the yesterday form is past(today form)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW = "#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2", "#fff59d"
VOWELS = "aeiou"
SHORT = {"hop", "clap", "hug", "stop", "skip", "pat", "rub", "nod", "drop", "beg", "chat"}  # short words we double

def rule(word):
    if word.endswith("e"):
        return "d"
    if word in SHORT:
        assert len(word) >= 3 and word[-1] not in VOWELS + "wxy" and word[-2] in VOWELS and word[-3] not in VOWELS, word
        return "double"
    return "ed"

def past(word):
    r = rule(word)
    return word + "d" if r == "d" else word + word[-1] + "ed" if r == "double" else word + "ed"

# ---------------------------------------------------------------- today and yesterday
TODAY = ["Today", "I", "walk", "to", "school."]
YESTERDAY = ["Yesterday", "I", "walked", "to", "school."]

def sentence(f, words, y, hi, col):
    x, CW = 0, 12.5
    for k, w in enumerate(words):
        wd = len(w) * CW + 18
        if k in hi:
            box(f, x, y - 14, wd, 38, fill=col)
        f.label(P(x + wd / 2, y), w, bold=k in hi, size=21)
        x += wd + 8
    return x

@fig
def today_yesterday():
    f = Fig("today_yesterday")
    assert len(TODAY) == len(YESTERDAY)
    diff = [k for k in range(len(TODAY)) if TODAY[k] != YESTERDAY[k]]
    assert diff == [0, 2] and YESTERDAY[2] == past(TODAY[2])
    sentence(f, TODAY, 60, {0, 2}, BLUE)
    sentence(f, YESTERDAY, -20, {0, 2}, ORANGE)
    f.label(P(0, 104), "happening now (today)", anchor="start", color=GIVEN, bold=True, size=15)
    f.label(P(0, 24), "already happened (yesterday)", anchor="start", color=ASK, bold=True, size=15)
    f.label(P(310, -74), "walk + ed = walked", color=ANS, bold=True, size=19)
    return f

# ---------------------------------------------------------------- the three spelling rules
RULES = [
    ("Most words: add ed", GREEN, "ed", ["walk", "play", "jump", "help", "kick"]),
    ("Ends in e: add only d", BLUE, "d", ["dance", "smile", "like", "bake", "live"]),
    ("Short word like hop: double, add ed", ORANGE, "double", ["hop", "clap", "hug", "stop", "skip"]),
]

@fig
def ed_rules():
    f = Fig("ed_rules")
    W, gap = 250, 18
    for i, (title, col, r, words) in enumerate(RULES):
        x = i * (W + gap)
        box(f, x, 0, W, 64, fill=col)
        for k, line in enumerate(wrap(title, 24)):
            f.text(P(x + W / 2, 38 - k * 22), line, bold=True, size=16)
        for j, w in enumerate(words):
            assert rule(w) == r, (w, r)
            p = past(w)
            y = -40 - j * 42
            box(f, x + 10, y - 14, W - 20, 34, fill="#ffffff", color=HELP)
            f.text(P(x + 66, y - 2), w, size=17)
            f.text(P(x + 122, y - 2), "→", size=17, color=HELP)
            f.text(P(x + 182, y - 2), p, size=17, bold=True, color=ANS)
    return f

def wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + [cur]

# ---------------------------------------------------------------- clue words that point to the past
NOW_CLUES = ["today", "every day", "now"]
PAST_CLUES = ["yesterday", "last night", "last week", "two days ago"]

@fig
def clue_words():
    f = Fig("clue_words")
    assert not set(NOW_CLUES) & set(PAST_CLUES)
    # a time line: past on the left, now on the right
    f.seg(P(0, 0), P(560, 0), color=INK, w=2.4)
    f.seg(P(560, 0), P(546, 8), color=INK, w=2.4); f.seg(P(560, 0), P(546, -8), color=INK, w=2.4)
    f.seg(P(420, 14), P(420, -14), color=GIVEN, w=3)
    f.text(P(420, 26), "NOW", bold=True, size=17, color=GIVEN)
    f.text(P(180, 26), "BEFORE NOW (the past)", bold=True, size=17, color=ASK)
    for j, c in enumerate(PAST_CLUES):
        box(f, 40 + (j % 2) * 180, -60 - (j // 2) * 46, 160, 34, fill=ORANGE)
        f.text(P(120 + (j % 2) * 180, -48 - (j // 2) * 46), c, size=16)
    for j, c in enumerate(NOW_CLUES):
        box(f, 400 + 0, -60 - j * 46, 130, 34, fill=BLUE)
        f.text(P(465, -48 - j * 46), c, size=16)
    f.label(P(200, -134), "These words mean: use the -ed word", color=ASK, size=15)
    f.label(P(465, -180), "use the action word as it is", color=GIVEN, size=15)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
