"""Figures for class 2-4 English lesson 8, He, she and it.
Every word in these pictures is looked up in one table (KIND: boy / girl / thing), and the
pronoun written for it is worked out from that table by PRONOUN — so a picture can never say
"she" for a boy or "he" for a ball. The point-back picture draws an arrow from each he / she / it
back to the word it stands for and asserts that the pronoun is the right one for that word.
The family picture draws each person as a boy-shape (shorts) or girl-shape (frock) from KIND too."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW, BROWN, SKIN = ("#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2",
                                                  "#fff59d", "#d7ccc8", "#ffccbc")

KIND = {  # boy = a boy or a man; girl = a girl or a woman; thing = a thing or an animal
    "Riya": "girl", "Sahil": "boy", "Meena": "girl", "Raju": "boy", "Dadi": "girl", "Dadaji": "boy",
    "uncle": "boy", "sister": "girl", "Maa": "girl", "Papa": "boy",
    "kite": "thing", "ball": "thing", "top": "thing", "boat": "thing", "cat": "thing", "tree": "thing",
}
PRONOUN = {"boy": "he", "girl": "she", "thing": "it"}
COL = {"he": BLUE, "she": PINK, "it": GREEN}

# ---------------------------------------------------------------- he / she / it chart
CHART = {"he": ["Sahil", "Raju", "uncle", "Papa"],
         "she": ["Riya", "Meena", "sister", "Maa"],
         "it": ["kite", "ball", "boat", "cat"]}
HEAD = {"he": "He — a boy or a man", "she": "She — a girl or a woman", "it": "It — a thing or an animal"}

@fig
def he_she_it():
    f = Fig("he_she_it")
    W, H, gap = 200, 44, 16
    for i, (pr, words) in enumerate(CHART.items()):
        x = i * (W + gap)
        box(f, x, 0, W, H, fill=COL[pr])
        f.text(P(x + W / 2, H / 2 - 6), HEAD[pr], bold=True, size=15)
        for j, w in enumerate(words):
            assert PRONOUN[KIND[w]] == pr, (w, pr)
            y = -40 - j * 42
            box(f, x + 24, y - 14, W - 48, 34, fill="#ffffff", color=HELP)
            f.text(P(x + W / 2, y - 2), w, size=17)
    return f

# ---------------------------------------------------------------- arrows from he / she / it back to the word
LINES = [  # (words of sentence 1, words of sentence 2); a pronoun in sentence 2 is (word, points-back-to)
    (["Riya", "has", "a", "kite."], [("She", "Riya"), "flies", ("it", "kite"), "every", "day."]),
    (["Sahil", "has", "a", "top."], [("He", "Sahil"), "spins", ("it", "top"), "on", "the", "floor."]),
]
CW = 12.5

@fig
def point_back():
    f = Fig("point_back")
    for row, (s1, s2) in enumerate(LINES):
        y0 = -row * 210
        pos = {}
        x = 0
        for w in s1:
            core = w.rstrip(".")
            wd = len(w) * CW + 16
            if core in KIND:
                box(f, x, y0 - 16, wd, 38, fill=YELLOW)
                pos[core] = P(x + wd / 2, y0 - 18)
            f.label(P(x + wd / 2, y0), w, bold=core in KIND, size=21)
            x += wd + 8
        x = 0
        y1 = y0 - 110
        for w in s2:
            if isinstance(w, tuple):
                pr, back = w
                assert PRONOUN[KIND[back]] == pr.lower(), (pr, back)
                wd = len(pr) * CW + 18
                box(f, x, y1 - 16, wd, 38, fill=COL[pr.lower()])
                f.text(P(x + wd / 2, y1), pr, bold=True, size=21)
                top = P(x + wd / 2, y1 + 24)
                tgt = pos[back]
                f.seg(top, add(tgt, (0, -4)), color=GIVEN, w=2.2, dash="7 5")
                f.arrows(add(tgt, (0, -4)), dirto(top, tgt), color=GIVEN)
                f.label(P((top[0] + tgt[0]) / 2 + 8, (top[1] + tgt[1]) / 2), f"{pr} = {back}",
                        color=GIVEN, anchor="start", bold=True, size=14)
            else:
                wd = len(w) * CW + 16
                f.label(P(x + wd / 2, y1), w, size=21)
            x += wd + 8
    return f

# ---------------------------------------------------------------- a family picture
FAMILY = ["Dadaji", "Dadi", "Raju", "Riya", "cat", "ball"]

def person(f, x, kind, h):
    disc(f, P(x, h - 14), 14, SKIN)
    if kind == "girl":                                   # a frock
        f.poly([P(x - 6, h - 30), P(x + 6, h - 30), P(x + 22, 22), P(x - 22, 22)], fill=PINK)
    else:                                                # shirt and shorts
        f.poly([P(x - 14, h - 30), P(x + 14, h - 30), P(x + 14, 30), P(x - 14, 30)], fill=BLUE)
        f.poly([P(x - 14, 30), P(x + 14, 30), P(x + 14, 16), P(x - 14, 16)], fill=BROWN)
    f.seg(P(x - 7, 20), P(x - 7, 0)); f.seg(P(x + 7, 20), P(x + 7, 0))

@fig
def family():
    f = Fig("family")
    for i, w in enumerate(FAMILY):
        x = i * 110
        k = KIND[w]
        if k == "thing":
            if w == "cat":
                disc(f, P(x, 18), 18, ORANGE)
                disc(f, P(x + 18, 40), 11, ORANGE)
                f.poly([P(x + 12, 48), P(x + 16, 60), P(x + 20, 50)], fill=ORANGE)
                f.poly([P(x + 20, 50), P(x + 25, 60), P(x + 28, 47)], fill=ORANGE)
            else:
                disc(f, P(x, 18), 18, YELLOW)
        else:
            person(f, x, k, 120 if w.startswith("Dad") else 96)
        f.seg(P(x - 50, 0), P(x + 50, 0), color=HELP, w=1.4)
        f.text(P(x, -22), w, bold=True, size=17)
        pr = PRONOUN[k]
        box(f, x - 30, -62, 60, 30, fill=COL[pr])
        f.text(P(x, -48), pr, bold=True, size=17)
    return f

# ---------------------------------------------------------------- ⭐ class 4: the pronoun chart
# One table, three forms per row: doing the action, getting the action, whose.
FORMS = [("I", "me", "my"), ("we", "us", "our"), ("you", "you", "your"), ("he", "him", "his"),
         ("she", "her", "her"), ("it", "it", "its"), ("they", "them", "their")]
GETS = {d: g for d, g, _ in FORMS}
OWNS = {d: o for d, _, o in FORMS}
assert PRONOUN["boy"] in GETS and PRONOUN["girl"] in GETS and PRONOUN["thing"] in GETS
assert GETS["he"] == "him" and GETS["she"] == "her" and GETS["they"] == "them" and OWNS["it"] == "its"

@fig
def pronoun_chart():
    f = Fig("pronoun_chart")
    W = 170
    heads = [("doing the action", BLUE), ("getting the action", PINK), ("whose?", YELLOW)]
    for j, (h, col) in enumerate(heads):
        box(f, j * (W + 12), 0, W, 36, fill=col)
        f.text(P(j * (W + 12) + W / 2, 12), h, bold=True, size=16)
    for i, row in enumerate(FORMS):
        y = -44 - i * 40
        for j, w in enumerate(row):
            box(f, j * (W + 12) + 20, y, W - 40, 32, fill="#ffffff", color=HELP)
            f.text(P(j * (W + 12) + W / 2, y + 10), w, bold=True, size=17)
    return f

# ---------------------------------------------------------------- ⭐ class 4: doer and done-to
JOBS = [("Raju", "called", "Meena"), ("Meena", "called", "Raju")]

@fig
def doer_done_to():
    f = Fig("doer_done_to")
    centres = {}
    for row, (doer, verb, gets) in enumerate(JOBS):
        y = -row * 150
        x = 0
        words = [(doer, BLUE), (verb, None), (gets + ".", PINK)]
        pd, pg = PRONOUN[KIND[doer]], GETS[PRONOUN[KIND[gets]]]
        assert (pd, pg) == (("he", "her") if doer == "Raju" else ("she", "him"))
        short = [(pd.capitalize(), BLUE), (verb, None), (pg + ".", PINK)]
        for k in range(3):
            w1, col = words[k]; w2, _ = short[k]
            wd = max(len(w1), len(w2)) * 12.5 + 24
            for yy, w in ((y, w1), (y - 64, w2)):
                if col:
                    box(f, x, yy - 16, wd, 38, fill=col)
                f.text(P(x + wd / 2, yy - 2), w, bold=col is not None, size=20)
            if col:
                f.seg(P(x + wd / 2, y - 22), P(x + wd / 2, y - 40), color=GIVEN, w=2)
                f.arrows(P(x + wd / 2, y - 40), 270, color=GIVEN)
                centres.setdefault(k, x + wd / 2)
            x += wd + 10
    f.label(P(centres[0], 40), "does the action", color="#1565c0", bold=True, size=15)
    f.label(P(centres[2], 40), "gets the action", color="#ad1457", bold=True, size=15)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
