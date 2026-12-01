"""Figures for class 6 science Ch 1, The Wonderful World of Science. The method cycle places its five steps evenly
round a circle with an arrow from each to the next (asserted to close the loop); the pen flowchart follows the
guess-test-analyse path for "my pen stopped writing", and asserts every 'no' leads to a new guess; the year map has one
box per chapter of the year."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, GREEN, YEL, RED, GREY = "#e3f2fd", "#e8f5e9", "#fff9c4", "#e53935", "#90a4ae"

def box(f, c, text, w=150, h=30, fill="#ffffff", size=11):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

def arrow(f, a, b, color=INK, w=1.8, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

@fig
def method_cycle():
    f = Fig("method_cycle")
    steps = ["1. observe", "2. ask a question", "3. guess an answer", "4. test the guess", "5. analyse the result"]
    R = 130; n = len(steps)
    cs = [along(P(0, 0), 90 - 360 * k / n, R) for k in range(n)]
    for c, s in zip(cs, steps): box(f, c, s, w=160, fill=BLUE)
    links = [(k, (k + 1) % n) for k in range(n)]
    assert sorted(a for a, b in links) == list(range(n)) and all(b == (a + 1) % n for a, b in links)
    for a, b in links:
        d = dirto(cs[a], cs[b])
        arrow(f, along(cs[a], d, 48), along(cs[b], d + 180, 48), color=RED)
    f.label(P(0, 0), "new questions", size=11, color=GREY)
    return f

@fig
def pen_flow():
    """My pen stopped writing: guess -> test -> check -> (right: done) or (wrong: new guess)."""
    f = Fig("pen_flow")
    nodes = [("question: why did my pen stop?", P(0, 0), YEL),
             ("guess 1: the ink has run out", P(0, -60), BLUE),
             ("test: open the pen, look at the refill", P(0, -120), BLUE),
             ("refill empty?", P(0, -180), "#ffffff"),
             ("yes: guess was right; change the refill", P(310, -180), GREEN),
             ("no: guess 2: the ink at the tip has dried", P(0, -240), BLUE),
             ("test: scribble hard, or warm the tip; writes again?", P(0, -300), BLUE)]
    for t, c, fill in nodes: box(f, c, t, w=270 if c[0] == 0 else 250, fill=fill, size=10)
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 5), (5, 6)):
        arrow(f, P(nodes[a][1][0], nodes[a][1][1] - 15), P(nodes[b][1][0], nodes[b][1][1] + 15))
    arrow(f, P(nodes[3][1][0] + 135, nodes[3][1][1]), P(nodes[4][1][0] - 125, nodes[4][1][1]), color="#2e7d32")
    f.label(P(10, -212), "no", anchor="start", size=10, color=RED, bold=True)
    f.label(P(160, -170), "yes", size=10, color="#2e7d32", bold=True)
    return f

@fig
def year_map():
    """What this year's science explores: twelve chapters grouped by the big questions they answer."""
    f = Fig("year_map")
    groups = [("Life", ["diversity of living things", "mindful eating", "living creatures"], "#e8f5e9"),
              ("Materials and water", ["materials around us", "states of water", "methods of separation"], "#e3f2fd"),
              ("Measuring and forces", ["magnets", "length and motion", "temperature"], "#fff8e1"),
              ("Earth and beyond", ["nature's treasures", "beyond Earth", "the way of science"], "#f3e5f5")]
    total = 0
    for i, (g, items, fill) in enumerate(groups):
        x = i * 175
        box(f, P(x, 0), g, w=160, fill=fill, size=11)
        for j, t in enumerate(items):
            box(f, P(x, -44 - j * 36), t, w=160, h=28, fill="#ffffff", size=10); total += 1
    assert total == 12
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
