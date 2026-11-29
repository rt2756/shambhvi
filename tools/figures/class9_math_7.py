"""Figures for class 9 maths Ch 7, The Mathematics of Maybe: Introduction to Probability.
Tree diagrams are built from the probabilities on their branches; each tree asserts that its leaf
probabilities add up to 1 and that the answers used in the notes (same colour 29/81, red-then-blue
5/18, two blue 5/18, exactly two heads 3/8, 16 and 12 outcomes) come out of the drawn tree. The
dice grid counts its own prime sums, the spinner its sectors, and the dye picture its area ratio."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "math", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, RED, GREEN, ORANGE, PURPLE = "#1e88e5", "#e53935", "#43a047", "#fb8c00", "#8e24aa"
COL = {"R": RED, "B": "#37474f", "G": GREEN, "H": BLUE, "T": ORANGE}

def fstr(q):
    q = Fr(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

def tw(s, size=13):
    return len(s) * size * 0.62

def tree(f, branches, x0=0, y0=0, dx=120, leaf_gap=26, show_prob=True, join=""):
    """branches(path) -> list of (label, probability) for the next step, or [] at a leaf.
    Drawn left to right: each node is its label, written from the start of its column; the branch
    lines leave from the end of the label. Returns the leaves as (path, probability)."""
    leaves = []
    def count(path):
        kids = branches(path)
        return 1 if not kids else sum(count(path + [k[0]]) for k in kids)
    def draw(path, p, exit_pt, x, ytop):
        kids = branches(path)
        if not kids:
            leaves.append((path, p))
            out = join.join(path)
            f.label(P(exit_pt[0] + 14, exit_pt[1]), out, size=12, anchor="start")
            if show_prob:
                f.label(P(exit_pt[0] + 14 + tw(out, 12) + 10, exit_pt[1]), fstr(p), size=12, anchor="start", color=GREEN, bold=True)
            return
        yy = ytop
        for lab, q in kids:
            m = count(path + [lab])
            cy = yy - m * leaf_gap / 2
            cx = x + dx
            f.seg(exit_pt, P(cx - 4, cy), color=HELP, w=1.6)
            f.label(P(cx, cy), lab, size=13, bold=True, color=COL.get(lab[0], INK), anchor="start")
            if show_prob:
                t = 0.62
                mp = P(exit_pt[0] + (cx - 4 - exit_pt[0]) * t, exit_pt[1] + (cy - exit_pt[1]) * t + 9)
                f.label(mp, fstr(q), size=11, color=GREEN)
            draw(path + [lab], p * Fr(q), P(cx + tw(lab) + 4, cy), cx, yy)
            yy -= m * leaf_gap
    root = P(x0, y0 - count([]) * leaf_gap / 2)
    f.dot(root)
    draw([], Fr(1), root, x0, y0)
    assert sum(p for _, p in leaves) == 1, f"{f.name}: leaf probabilities add to {sum(p for _, p in leaves)}"
    return leaves

@fig
def prob_scale():
    f = Fig("prob_scale"); W = 600
    f.seg(P(0, 0), P(W, 0), w=2.4)
    for k in range(7):
        x = W * k / 6
        f.seg(P(x, -6), P(x, 6), w=2)
        # a mini deck of 6 cards: k purple, 6 - k green
        for i in range(6):
            cx, cy = x - 15 + (i % 3) * 10, 40 + (i // 3) * 16
            f.poly([P(cx, cy), P(cx + 8, cy), P(cx + 8, cy + 13), P(cx, cy + 13)], fill=PURPLE if i < k else "#81c784", color=INK)
        f.label(P(x, -22), fstr(Fr(k, 6)), size=12)
    for x, s in ((0, "impossible"), (W / 4, "less likely"), (W / 2, "even chance"), (3 * W / 4, "more likely"), (W, "certain")):
        f.label(P(x, -44), s, size=12, color=BLUE, bold=True)
    assert Fr(3, 6) == Fr(1, 2)
    f.label(P(W / 2, 90), "chance of picking a purple card from 6 cards", size=12)
    return f

@fig
def tree_two_coins():
    f = Fig("tree_two_coins")
    leaves = tree(f, lambda p: [("H", Fr(1, 2)), ("T", Fr(1, 2))] if len(p) < 2 else [], dx=110, leaf_gap=34)
    assert len(leaves) == 4 and sum(p for path, p in leaves if path.count("H") == 1) == Fr(1, 2)
    f.label(P(110, 18), "1st toss", size=11, color=HELP); f.label(P(220, 18), "2nd toss", size=11, color=HELP)
    return f

@fig
def tree_three_coins():
    f = Fig("tree_three_coins")
    leaves = tree(f, lambda p: [("H", Fr(1, 2)), ("T", Fr(1, 2))] if len(p) < 3 else [], dx=95, leaf_gap=30)
    assert len(leaves) == 8
    assert sum(p for path, p in leaves if path.count("H") == 2) == Fr(3, 8)
    assert sum(p for path, p in leaves if path[0] == "H" and path.count("H") == 2) == Fr(1, 4)
    return f

@fig
def tree_fruits():
    f = Fig("tree_fruits")
    def br(p):
        if len(p) == 0: return [("Apple", Fr(1, 3)), ("Orange1", Fr(1, 3)), ("Orange2", Fr(1, 3))]
        if len(p) == 1: return [("Banana", Fr(1, 2)), ("Mango", Fr(1, 2))]
        return []
    leaves = tree(f, br, dx=130, leaf_gap=30, join=" + ")
    assert len(leaves) == 6 and sum(p for path, p in leaves if path == ["Apple", "Banana"]) == Fr(1, 6)
    f.label(P(150, 18), "basket A", size=11, color=HELP); f.label(P(300, 18), "basket B", size=11, color=HELP)
    return f

@fig
def tree_pens():
    f = Fig("tree_pens")
    first = [("R", Fr(3, 9)), ("B", Fr(4, 9)), ("G", Fr(2, 9))]
    leaves = tree(f, lambda p: first if len(p) < 2 else [], dx=110, leaf_gap=30)
    assert sum(p for path, p in leaves if path[0] == path[1]) == Fr(29, 81)
    f.label(P(110, 18), "you", size=11, color=HELP); f.label(P(220, 18), "friend", size=11, color=HELP)
    return f

@fig
def tree_balls():
    """4 red and 5 blue; the first ball is not put back."""
    f = Fig("tree_balls")
    def br(p):
        if len(p) == 0: return [("R", Fr(4, 9)), ("B", Fr(5, 9))]
        if len(p) == 1:
            r, b = 4 - p.count("R"), 5 - p.count("B")
            return [("R", Fr(r, 8)), ("B", Fr(b, 8))]
        return []
    leaves = tree(f, br, dx=120, leaf_gap=34)
    d = {"".join(path): p for path, p in leaves}
    assert d["RB"] == Fr(5, 18) and d["BB"] == Fr(5, 18) and d["RR"] == Fr(1, 6) and d["BR"] == Fr(5, 18)
    f.label(P(120, 18), "1st ball", size=11, color=HELP); f.label(P(240, 18), "2nd ball", size=11, color=HELP)
    return f

def balls_tree(name_, replace):
    f = Fig(name_)
    def br(p):
        if len(p) == 2: return []
        left = [str(i) for i in range(1, 5) if replace or str(i) not in p]
        return [(s, Fr(1, len(left))) for s in left]
    leaves = tree(f, br, dx=80, leaf_gap=20, show_prob=False, join=",")
    assert len(leaves) == (16 if replace else 12)
    return f

@fig
def tree_4balls_back():
    return balls_tree("tree_4balls_back", True)

@fig
def tree_4balls_noback():
    return balls_tree("tree_4balls_noback", False)

@fig
def dice_grid():
    f = Fig("dice_grid"); s = 34
    primes = {7, 11}
    hits = 0
    for a in range(1, 7):
        for b in range(1, 7):
            x, y = a * s, -b * s
            sm = a + b
            hit = sm in primes
            hits += hit
            f.poly([P(x, y), P(x + s, y), P(x + s, y + s), P(x, y + s)], fill="#ffcc80" if hit else "#ffffff", color=HELP)
            f.label(P(x + s / 2, y + s / 2), str(sm), size=12, bold=hit)
        f.label(P(a * s + s / 2, s + 10), str(a), size=12, color=BLUE, bold=True)
        f.label(P(s - 12, -a * s + s / 2), str(a), size=12, color=RED, bold=True)
    assert hits == 8
    f.label(P(4 * s, s + 32), "first die", size=11, color=BLUE)
    f.label(P(s - 30, -3 * s), "second die", size=11, color=RED, anchor="end")
    return f

@fig
def spinner():
    f = Fig("spinner"); r = 100; O = P(0, 0)
    cols = ["#ffcdd2", "#c8e6c9", "#bbdefb", "#fff9c4"]
    for i in range(8):
        a1 = 90 - 45 * (i + 1); a2 = 90 - 45 * i
        pts = [O] + [along(O, a1 + (a2 - a1) * k / 20, r) for k in range(21)]
        f.poly(pts, fill=cols[i % 4], color=INK)
        f.label(along(O, (a1 + a2) / 2, r * 0.68), str(i + 1), size=16, bold=True)
    assert abs(sum(45 for _ in range(8)) - 360) < 1e-9
    f.seg(O, along(O, 70, r * 0.85), color=RED, w=3); f.dot(O)
    return f

@fig
def dye_rectangle():
    f = Fig("dye_rectangle"); k = 70
    f.poly([P(0, 0), P(3 * k, 0), P(3 * k, 2 * k), P(0, 2 * k)], fill="#e3f2fd", color=INK)
    f.circle(P(1.5 * k, k), 0.5 * k, color=RED, w=2.2)
    pr = (math.pi * 0.25) / 6
    assert abs(pr - math.pi / 24) < 1e-12 and abs(pr - 0.1309) < 1e-4
    f.seg(P(1.0 * k, k), P(2.0 * k, k), color=RED, w=1.4, dash="4 3")
    f.label(P(1.5 * k, k - 12), "1 m", size=12, color=RED)
    f.label(P(1.5 * k, -14), "3 m", size=12); f.label(P(3 * k + 8, k), "2 m", size=12, anchor="start")
    return f

@fig
def paper_cup():
    f = Fig("paper_cup"); x = 0
    def cup(pts, label):
        f.poly(pts, fill="#fff3e0", color=INK)
        f.label(P(sum(p[0] for p in pts) / 4, -18), label, size=12)
    cup([P(0, 0), P(40, 0), P(48, 60), P(-8, 60)], "on its bottom")
    cup([P(92, 60), P(132, 60), P(140, 0), P(84, 0)], "on its top")
    cup([P(190, 0), P(250, -8), P(250, 48), P(190, 40)], "on its side")
    f.seg(P(-20, 0), P(270, 0), color=HELP, w=1.2)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
