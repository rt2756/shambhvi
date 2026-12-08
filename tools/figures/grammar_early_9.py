"""Figures for class 2-4 English lesson 9, Is, are, was, were (class 3: is / are, is / are + -ing;
⭐ class 4: was / were, was / were + -ing — helper_when(n, past) picks the word from how many AND when).
One function, helper(n), gives "is" for one and "are" for more than one; each figure counts the people
or things it actually draws and asserts the sentence under it uses helper(that count). The and-picture
asserts one + one = two, so is becomes are. -ing words come from ing(), which follows the lesson's
spelling tips (drop a quiet e; double the last consonant of a short word like sit)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc
from grammar_early_4 import Fig, hl

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, ORANGE, GREEN, PINK, BROWN, SKIN, YELLOW = ("#bbdefb", "#ffe0b2", "#c8e6c9", "#f8bbd0", "#bcaaa4",
                                                 "#ffccbc", "#fff59d")
ONE_C, MANY_C = GIVEN, "#c62828"

from grammar_early_4 import TSPAN

def say(f, p, s, size=16, color=INK, bold=False):
    """Centred text that may hold coloured parts; keeps its full (plain-text) width inside the picture."""
    plain = TSPAN.sub(lambda m: m.group(2), s)
    w = len(plain) * size * 0.56
    f._track(P(p[0] - w / 2, p[1]), P(p[0] + w / 2, p[1]))
    f.text(p, s, size=size, color=color, bold=bold)

def helper(n):
    assert n >= 1
    return "is" if n == 1 else "are"

PAST = {"is": "was", "are": "were", "am": "was"}
def helper_when(n, past):
    """Class 4: the helping word carries how many (n) AND when (past or now)."""
    h = helper(n)
    return PAST[h] if past else h

assert [helper_when(1, False), helper_when(1, True), helper_when(3, False), helper_when(3, True)] == ["is", "was", "are", "were"]

DOUBLE = {"sit", "run", "swim"}
def ing(w):
    if w in DOUBLE:
        return w + w[-1] + "ing"
    if w.endswith("e") and not w.endswith("ee"):
        return w[:-1] + "ing"
    return w + "ing"

for a, b in [("play", "playing"), ("dance", "dancing"), ("make", "making"), ("sit", "sitting"),
             ("swim", "swimming"), ("watch", "watching"), ("read", "reading"), ("fly", "flying")]:
    assert ing(a) == b, a

def person(f, c, shirt, h=1.0):
    """A simple child: head, body, arms, legs, centred on c (feet at c)."""
    x, y = c
    f.poly([P(x - 11 * h, y + 22 * h), P(x + 11 * h, y + 22 * h), P(x + 9 * h, y + 52 * h), P(x - 9 * h, y + 52 * h)], fill=shirt)
    disc(f, P(x, y + 64 * h), 11 * h, SKIN)
    f.seg(P(x - 5 * h, y + 22 * h), P(x - 7 * h, y), w=2.4)
    f.seg(P(x + 5 * h, y + 22 * h), P(x + 7 * h, y), w=2.4)
    return 1

def tv(f, x, y):
    box(f, x, y, 60, 42, fill="#455a64")
    box(f, x + 5, y + 5, 50, 32, fill=BLUE)
    f.seg(P(x + 22, y), P(x + 16, y - 10), w=2); f.seg(P(x + 38, y), P(x + 44, y - 10), w=2)

# ---------------------------------------------------------------- is for one, are for many
def table(f, x, y):
    box(f, x, y + 40, 90, 10, fill=BROWN)
    f.seg(P(x + 8, y + 40), P(x + 8, y), w=3); f.seg(P(x + 82, y + 40), P(x + 82, y), w=3)
    return 1

@fig
def is_or_are():
    f = Fig("is_or_are")
    balls = 0
    disc(f, P(90, 70), 26, YELLOW); f.seg(P(64, 70), P(116, 70), w=1.4); balls += 1
    tables = table(f, 250, 40) + table(f, 360, 40)
    assert balls == 1 and tables == 2
    f.seg(P(200, 130), P(200, -50), color=HELP, w=1.4, dash="6 5")
    say(f, P(90, 0), f"The {hl('ball', ONE_C)} {hl(helper(balls), ONE_C)} round.", size=19)
    say(f, P(345, 0), f"The {hl('tables', MANY_C)} {hl(helper(tables), MANY_C)} brown.", size=19)
    f.text(P(90, -30), "one → is", size=16, color=ONE_C, bold=True)
    f.text(P(345, -30), "many → are", size=16, color=MANY_C, bold=True)
    return f

# ---------------------------------------------------------------- and makes are
@fig
def and_makes_are():
    f = Fig("and_makes_are")
    n1 = person(f, P(60, 30), GREEN)
    tv(f, 85, 50)
    say(f, P(90, 0), f"Sam {hl(helper(n1), ONE_C)} watching TV.")
    f.text(P(205, 60), "+", size=30, bold=True, color=HELP)
    n2 = person(f, P(310, 30), ORANGE)
    tv(f, 335, 50)
    say(f, P(340, 0), f"Pratham {hl(helper(n2), ONE_C)} watching TV.")
    f.text(P(475, 60), "=", size=30, bold=True, color=HELP)
    both = person(f, P(590, 30), GREEN) + person(f, P(630, 30), ORANGE)
    assert both == n1 + n2 == 2
    tv(f, 660, 50)
    say(f, P(645, 0), f"Sam and Pratham {hl(helper(both), MANY_C)} watching TV.")
    f.label(P(370, -40), "one boy + one boy = two boys, so is becomes are", size=16, color=GIVEN, bold=True)
    return f

# ---------------------------------------------------------------- happening now
@fig
def happening_now():
    f = Fig("happening_now")
    W = 220
    # 1: a bird is flying
    x = 0
    box(f, x, -40, W, 170, fill="#ffffff", color=HELP)
    birds = 0
    for bx, by in [(110, 70)]:
        f.seg(P(x + bx - 30, by + 14), P(x + bx, by), w=3); f.seg(P(x + bx, by), P(x + bx + 30, by + 14), w=3)
        disc(f, P(x + bx, by), 5, BLUE)
        birds += 1
    say(f, P(x + W / 2, 0), f"A bird {hl(helper(birds), ONE_C)} {ing('fly')}.")
    # 2: two children are playing (a ball between them)
    x = W + 14
    box(f, x, -40, W, 170, fill="#ffffff", color=HELP)
    kids = person(f, P(x + 60, 30), PINK) + person(f, P(x + 160, 30), GREEN)
    disc(f, P(x + 110, 50), 10, YELLOW)
    assert kids == 2
    say(f, P(x + W / 2, 0), f"Two children {hl(helper(kids), MANY_C)} {ing('play')}.")
    # 3: a girl is reading
    x = 2 * (W + 14)
    box(f, x, -40, W, 170, fill="#ffffff", color=HELP)
    girls = person(f, P(x + 110, 30), PINK)
    f.poly([P(x + 92, 66), P(x + 110, 60), P(x + 128, 66), P(x + 128, 86), P(x + 110, 80), P(x + 92, 86)], fill="#ffffff")
    say(f, P(x + W / 2, 0), f"A girl {hl(helper(girls), ONE_C)} {ing('read')}.")
    f.label(P(337, -64), "is / are + an -ing word = happening right now", size=15, color=GIVEN, bold=True)
    return f

# ---------------------------------------------------------------- ⭐ class 4: the four helping words
@fig
def four_helpers():
    f = Fig("four_helpers")
    W, H = 190, 90
    f.text(P(W / 2 + 110, 2 * H + 20), "now", size=18, bold=True, color=GIVEN)
    f.text(P(W * 1.5 + 120, 2 * H + 20), "then (past)", size=18, bold=True, color=GIVEN)
    for r, (who, n, col) in enumerate([("one", 1, ONE_C), ("many", 4, MANY_C)]):
        y = (1 - r) * H
        f.label(P(50, y + H / 2 - 6), who, size=18, bold=True, color=col)
        for c, past in enumerate([False, True]):
            x = 110 + c * (W + 10)
            h = helper_when(n, past)
            box(f, x, y + 4, W, H - 8, fill=YELLOW if past else BLUE)
            f.text(P(x + W / 2, y + H / 2 + 4), h, size=26, bold=True, color=col)
            ex = ("The mango " if n == 1 else "The mangoes ") + h + " sweet."
            f.text(P(x + W / 2, y + 18), ex, size=13)
    assert helper_when(1, True) == "was" and helper_when(4, True) == "were"
    f.label(P(310, -26), "ask two questions: how many? and when?", size=15, bold=True, color=GIVEN)
    return f

# ---------------------------------------------------------------- ⭐ class 4: then (was / were + -ing) and now
def pot(f, x, y):
    f.poly([P(x - 18, y), P(x + 18, y), P(x + 14, y - 20), P(x - 14, y - 20)], fill="#90a4ae")
    f.seg(P(x - 24, y - 4), P(x + 24, y - 4), w=2.4)

def bed(f, x, y):
    box(f, x - 50, y, 100, 16, fill=BROWN)
    box(f, x - 50, y + 16, 22, 14, fill="#ffffff")

@fig
def then_and_now():
    f = Fig("then_and_now")
    W = 330
    # time line
    f.seg(P(0, -70), P(2 * W + 30, -70), color=HELP, w=2)
    f.seg(P(2 * W + 30, -70), P(2 * W + 20, -64), color=HELP, w=2)
    f.seg(P(2 * W + 30, -70), P(2 * W + 20, -76), color=HELP, w=2)
    f.dot(P(W / 2, -70)); f.dot(P(W + 30 + W / 2, -70))
    f.text(P(W / 2, -92), "last night, 7 o'clock", size=15, bold=True, color=GIVEN)
    f.text(P(W + 30 + W / 2, -92), "now", size=15, bold=True, color=GIVEN)
    # then
    box(f, 0, -50, W, 190, fill="#fffde7", color=HELP)
    papa = person(f, P(70, 40), BLUE, 1.1)
    pot(f, 120, 70)
    boys = person(f, P(220, 40), GREEN) + person(f, P(270, 40), ORANGE)
    f.poly([P(230, 70), P(245, 66), P(260, 70), P(260, 84), P(245, 80), P(230, 84)], fill="#ffffff")
    assert papa == 1 and boys == 2
    say(f, P(W / 2, 12), f"Papa {hl(helper_when(papa, True), ONE_C)} {ing('cook')}.", size=16)
    say(f, P(W / 2, -16), f"The boys {hl(helper_when(boys, True), MANY_C)} {ing('read')}.", size=16)
    # now
    x = W + 30
    box(f, x, -50, W, 190, fill="#ffffff", color=HELP)
    bed(f, x + W / 2, 50)
    disc(f, P(x + W / 2 - 34, 76), 10, SKIN)
    f.text(P(x + W / 2 + 30, 100), "z z z", size=16, color=HELP)
    papa_now = 1
    say(f, P(x + W / 2, 12), f"Papa {hl(helper_when(papa_now, False), ONE_C)} {ing('sleep')}.", size=16)
    f.label(P(W / 2, 152), "was / were + -ing: going on then", size=14, color=GIVEN)
    f.label(P(x + W / 2, 152), "is / are + -ing: going on now", size=14, color=GIVEN)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
