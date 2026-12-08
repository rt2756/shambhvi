"""Figures for class 2-4 English lesson 11, Where words (in, on, under, here, there).
Every where-word written in these pictures is WORKED OUT from the drawing by where(): a thing is
"in" a holder when it sits inside the holder's walls, "on" it when its bottom rests on the holder's
top, and "under" it when it is below the holder's top within its width. Each label is asserted to
equal where() for what is drawn, so a picture can never say "on" for a ball that is drawn inside.
The here-and-there picture asserts the "here" thing is nearer the child than the "there" thing."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from grammar_early_3 import box, disc

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "grammar-early", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PINK, BLUE, GREEN, ORANGE, YELLOW, BROWN, RED, SKIN, GREY = ("#f8bbd0", "#bbdefb", "#c8e6c9", "#ffe0b2",
                                                             "#fff59d", "#d7ccc8", "#ef9a9a", "#ffccbc", "#cfd8dc")

def where(thing, holder):
    """thing = (left, bottom, right, top); holder = (left, bottom, right, top, open_box)."""
    l, b, r, t = thing
    hl, hb, hr, ht, hollow = holder
    across = l >= hl - 1e-6 and r <= hr + 1e-6
    if hollow and across and b >= hb - 1e-6 and b < ht:
        return "in"
    if l < hr and r > hl and abs(b - ht) < 1e-6:
        return "on"
    if l < hr and r > hl and t <= hb + 1e-6:
        return "under"
    return None

def ball(f, cx, b, r=16, col=RED):
    disc(f, P(cx, b + r), r, col)
    return (cx - r, b, cx + r, b + 2 * r)

def open_box(f, x, y, w, h, fill=ORANGE):
    """A box with no lid, drawn from the front: back wall lighter, front wall cut low so you can see in."""
    box(f, x, y, w, h, fill="#fff3e0")
    return (x, y, x + w, y + h, True)

# ---------------------------------------------------------------- in / on / under
@fig
def in_on_under():
    f = Fig("in_on_under")
    W, H = 110, 70
    for i, word in enumerate(["in", "on", "under"]):
        x0 = i * 220
        if word == "under":                      # a box held up on legs, so there is space under it
            hold = (x0, 60, x0 + W, 60 + H, False)
            f.seg(P(x0 + 8, 60), P(x0 + 8, 0), w=4); f.seg(P(x0 + W - 8, 60), P(x0 + W - 8, 0), w=4)
            box(f, x0, 60, W, H, fill=ORANGE)
            th = ball(f, x0 + W / 2, 0)
        else:
            hold = open_box(f, x0, 0, W, H)
            if word == "in":
                th = ball(f, x0 + W / 2, 8)
                f.poly([P(x0, 0), P(x0 + W, 0), P(x0 + W, 20), P(x0, 20)], fill=ORANGE)   # low front wall
            else:
                box(f, x0, 0, W, H, fill=ORANGE)
                th = ball(f, x0 + W / 2, H)
        f.seg(P(x0 - 20, 0), P(x0 + W + 20, 0), color=HELP, w=1.4)
        got = where(th, hold)
        assert got == word, (word, got)
        f.label(P(x0 + W / 2, -26), f"The ball is {word} the box.", bold=True, size=16)
        box(f, x0 + W / 2 - 36, 150, 72, 32, fill=YELLOW)
        f.text(P(x0 + W / 2, 165), word, bold=True, size=20, color=GIVEN)
    return f

# ---------------------------------------------------------------- a room
@fig
def room():
    f = Fig("room")
    f.seg(P(-20, 0), P(640, 0), color=HELP, w=1.6)
    labels = []
    # table: top from y=90 to 100, legs down to 0
    table = (40, 90, 260, 100, False)
    box(f, 40, 90, 220, 10, fill=BROWN)
    f.seg(P(52, 90), P(52, 0), w=4); f.seg(P(248, 90), P(248, 0), w=4)
    # a book on the table
    book = (90, 100, 150, 112); box(f, 90, 100, 60, 12, fill=BLUE)
    labels.append(("notebook", book, table, P(120, 128)))
    # a cup on the table with pencils in it
    cup = (190, 100, 226, 140, True); box(f, 190, 100, 36, 40, fill=PINK)
    labels.append(("cup", (190, 100, 226, 140), table, P(208, 190)))
    for k, dx in enumerate((198, 208, 218)):
        f.seg(P(dx, 104), P(dx + (k - 1) * 3, 162), color=["#1565c0", "#2e7d32", "#c62828"][k], w=4)
    pencils = (196, 104, 221, 162)
    # cat under the table
    cat_l, cat_b = 110, 0
    disc(f, P(140, 18), 20, ORANGE); disc(f, P(165, 38), 12, ORANGE)
    f.poly([P(158, 47), P(162, 60), P(166, 49)], fill=ORANGE); f.poly([P(166, 49), P(171, 60), P(174, 46)], fill=ORANGE)
    cat = (118, 0, 177, 60)
    labels.append(("cat", cat, table, P(140, -24)))
    # a box on the floor with a ball in it
    bx = open_box(f, 330, 0, 100, 60)
    ball_t = ball(f, 380, 6, r=15)
    f.poly([P(330, 0), P(430, 0), P(430, 16), P(330, 16)], fill=ORANGE)
    labels.append(("ball", ball_t, bx, P(380, -24)))
    # shelf on the wall with books on it
    shelf = (480, 150, 620, 156, False)
    box(f, 480, 150, 140, 6, fill=BROWN)
    for k in range(4):
        box(f, 492 + k * 30, 156, 22, 44, fill=[GREEN, YELLOW, BLUE, PINK][k])
    books = (492, 156, 604, 200)
    labels.append(("books", books, shelf, P(550, 222)))
    WANT = {"notebook": "on", "cup": "on", "cat": "under", "ball": "in", "books": "on"}
    HOLDER = {"notebook": "table", "cup": "table", "cat": "table", "ball": "box", "books": "shelf"}
    for name, th, hold, at in labels:
        got = where(th, hold)
        assert got == WANT[name], (name, got)
        f.label(at, f"{name} {got} the {HOLDER[name]}", color=GIVEN, bold=True, size=14)
    assert where(pencils, cup) == "in"
    f.label(P(208, 210), "pencils in the cup", color=GIVEN, bold=True, size=14)
    return f

# ---------------------------------------------------------------- here and there
def child(f, x):
    disc(f, P(x, 106), 14, SKIN)
    f.poly([P(x - 14, 90), P(x + 14, 90), P(x + 14, 34), P(x - 14, 34)], fill=GREEN)
    f.seg(P(x - 7, 34), P(x - 7, 0)); f.seg(P(x + 7, 34), P(x + 7, 0))
    return P(x, 60)

@fig
def here_there():
    f = Fig("here_there")
    f.seg(P(-30, 0), P(600, 0), color=HELP, w=1.6)
    me = child(f, 0)
    f.label(P(0, 150), "“My bag is here.", color=INK, bold=True, size=15, anchor="start")
    f.label(P(0, 130), "The ball is there.”", color=INK, bold=True, size=15, anchor="start")
    bag = P(60, 20)
    box(f, 44, 0, 34, 38, fill=BLUE)
    far = P(520, 16)
    ball(f, 520, 0)
    assert dist(me, bag) < dist(me, far), "the 'here' thing must be nearer"
    f.text(P(61, -24), "here = near me", color=ANS, bold=True, size=16)
    f.text(P(520, -24), "there = far from me", color=ASK, bold=True, size=16)
    f.seg(P(100, 60), P(490, 60), color=HELP, w=1.6, dash="7 6")
    f.arrows(P(490, 60), 0, color=HELP)
    return f

# ================================================================ ⭐ class 4: more where words
# A rectangle is (left, bottom, right, top). Each class 4 word is worked out from the drawing:
#   between a and b — the thing sits in the gap between a and b, at the same height as them;
#   beside — right next to it, side by side, with only a small gap;
#   above — higher up, over it, NOT touching (on = touching);
#   below / under — lower down, under it, not touching;
#   in front of / behind — in a flat picture the thing in front is drawn later and hides part of
#   the thing behind it (FRONT records what was drawn over what).
NEXT_GAP = 14

def vert_overlap(a, b): return a[1] < b[3] and b[1] < a[3]
def across(a, b): return a[0] < b[2] and b[0] < a[2]

def between(x, a, b):
    a, b = sorted([a, b])
    return a[2] <= x[0] and x[2] <= b[0] and vert_overlap(x, a) and vert_overlap(x, b)

def beside(x, a):
    gap = max(a[0] - x[2], x[0] - a[2])
    return 0 <= gap <= NEXT_GAP and vert_overlap(x, a)

def above(x, a): return across(x, a) and x[1] > a[3] + 1e-6
def below(x, a): return across(x, a) and x[3] < a[1] - 1e-6
def resting_on(x, a): return across(x, a) and abs(x[1] - a[3]) < 1e-6

FRONT = set()          # (front thing, back thing) pairs, filled in as the pictures are drawn
def in_front(x, a): return (x, a) in FRONT
def behind(x, a): return (a, x) in FRONT

def flower(f, x, base, h=70, col=PINK):
    f.seg(P(x, base), P(x, base + h), color="#2e7d32", w=3)
    for k in range(5):
        disc(f, along(P(x, base + h), 90 + k * 72, 11), 8, col, n=12)
    disc(f, P(x, base + h), 7, YELLOW, n=12)
    return (x - 19, base + h - 19, x + 19, base + h + 19)

def pot(f, x, w=60, h=46):
    f.poly([P(x - w / 2, h), P(x + w / 2, h), P(x + w / 2 - 9, 0), P(x - w / 2 + 9, 0)], fill="#ffab91")
    return (x - w / 2, 0, x + w / 2, h)

def bug(f, c, r, col):
    disc(f, c, r, col, n=16)
    return (c[0] - r, c[1] - r, c[0] + r, c[1] + r)

@fig
def garden():
    f = Fig("garden")
    f.seg(P(-60, 0), P(560, 0), color=HELP, w=1.6)
    p1, p2 = pot(f, 60), pot(f, 260)
    fl1, fl2 = flower(f, 60, 46), flower(f, 260, 46, col=BLUE)
    lady = bug(f, P(160, 12), 12, RED)                       # on the ground between the pots
    f.dot(P(156, 14)); f.dot(P(164, 9))
    can = (304, 0, 374, 44)                                  # watering can beside the second pot
    box(f, 304, 0, 70, 44, fill=GREY); f.seg(P(374, 34), P(404, 60), w=4)
    bfly_c = P(60, 196)                                      # butterfly above the first flower
    f.poly([bfly_c, add(bfly_c, (-24, 16)), add(bfly_c, (-24, -14))], fill=ORANGE)
    f.poly([bfly_c, add(bfly_c, (24, 16)), add(bfly_c, (24, -14))], fill=ORANGE)
    bfly = (36, 182, 84, 212)
    bee = bug(f, P(260, fl2[3] + 9), 9, YELLOW)              # bee resting on top of the second flower
    f.seg(P(254, fl2[3] + 9), P(266, fl2[3] + 9), w=2)
    things = {"ladybird": lady, "watering can": can, "butterfly": bfly, "bee": bee}
    assert between(lady, p1, p2)
    assert beside(can, p2) and not beside(can, p1)
    assert above(bfly, fl1) and not resting_on(bfly, fl1)
    assert resting_on(bee, fl2)
    f.label(P(160, -24), "ladybird between the pots", color=GIVEN, bold=True, size=14)
    f.label(P(400, -24), "can beside the pot", color=GIVEN, bold=True, size=14)
    f.label(P(60, 232), "butterfly above the flower", color=GIVEN, bold=True, size=14)
    f.label(P(300, fl2[3] + 44), "bee on the flower", color=GIVEN, bold=True, size=14)
    return f

@fig
def above_on_below():
    f = Fig("above_on_below")
    f.seg(P(-40, 0), P(330, 0), color=HELP, w=1.6)
    f.seg(P(-40, 260), P(330, 260), color=HELP, w=1.6)                      # the ceiling
    table = (40, 100, 260, 112)
    box(f, 40, 100, 220, 12, fill=BROWN)
    f.seg(P(52, 100), P(52, 0), w=4); f.seg(P(248, 100), P(248, 0), w=4)
    f.seg(P(150, 260), P(150, 214), w=2)                                    # a lamp hanging from the ceiling
    f.poly([P(122, 190), P(178, 190), P(162, 214), P(138, 214)], fill=YELLOW)
    lamp = (122, 190, 178, 214)
    cup = (90, 112, 122, 146); box(f, 90, 112, 32, 34, fill=PINK)
    ball_t = ball(f, 170, 0, r=18)
    assert above(lamp, table) and not resting_on(lamp, table)
    assert resting_on(cup, table)
    assert below(ball_t, table) and where(ball_t, (40, 100, 260, 112, False)) == "under"
    f.label(P(240, 202), "lamp above the table", color=GIVEN, bold=True, size=14, anchor="start")
    f.label(P(-30, 130), "cup on the table", color=GIVEN, bold=True, size=14, anchor="end")
    f.label(P(170, -24), "ball below (under) the table", color=GIVEN, bold=True, size=14)
    return f

def building(f, x, w, h, name, col):
    box(f, x, 0, w, h, fill=col)
    for k in range(int(w // 40)):
        box(f, x + 12 + k * 40, h - 34, 20, 20, fill="#e3f2fd")
    f.text(P(x + w / 2, h + 14), name, bold=True, size=15)
    return (x, 0, x + w, h)

@fig
def street():
    f = Fig("street")
    tree_r = (366, 0, 446, 196)                       # the tree is drawn first, so the school can hide it
    f.poly([P(400, 0), P(412, 0), P(412, 130), P(400, 130)], fill=BROWN)
    disc(f, P(406, 156), 40, GREEN)
    hosp = building(f, 0, 120, 110, "Hospital", "#ffffff")
    post = building(f, 132, 110, 90, "Post office", YELLOW)
    school = building(f, 254, 170, 120, "School", ORANGE)
    FRONT.add((school, tree_r))
    bank = building(f, 436, 110, 100, "Bank", BLUE)
    amb = (150, -14, 226, 28)                         # the ambulance is drawn last, over the post office
    box(f, 150, -14, 76, 42, fill="#ffffff"); f.text(P(188, 4), "+", color="#c62828", bold=True, size=22)
    disc(f, P(166, -14), 9, GREY, n=12); disc(f, P(210, -14), 9, GREY, n=12)
    FRONT.add((amb, post))
    f.seg(P(-20, -24), P(570, -24), color=HELP, w=1.6)
    assert between(post, hosp, school)
    assert beside(bank, school) and not beside(bank, hosp)
    assert in_front(amb, post) and behind(tree_r, school)
    assert across(tree_r, school) and tree_r[3] > school[3]           # the tree peeps out over the roof
    f.label(P(188, -50), "ambulance in front of the post office", color=GIVEN, bold=True, size=14)
    f.label(P(500, 200), "tree behind the school", color=GIVEN, bold=True, size=14)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
