"""Figures for class 7 science Ch 4, The World of Metals and Non-metals. The rust bottles draw rust on a nail
only when `rusts(air, water)` says so (both needed); the oxide pathways take each oxide's nature from
metal/non-metal and the litmus colours from the class 7 Ch 2 indicator rules (`class7_science_2.colour`)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class7_science_2 import colour, C as IND

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WATER, OIL, GLASS, NAIL, RUST, GEL = "#bbdefb", "#ffe082", "#f5fbff", "#90a4ae", "#a1521f", "#e0e0e0"

def rusts(air, water): return air and water

def bottle(f, x, label, air, water, capped, gel=False, oil=False, full=True):
    w, h = 60, 130
    if water:
        top = 100 if full else 50
        f.poly([P(x - w / 2, 0), P(x + w / 2, 0), P(x + w / 2, top), P(x - w / 2, top)], fill=WATER, color=WATER)
        if oil: f.poly([P(x - w / 2, top), P(x + w / 2, top), P(x + w / 2, top + 12), P(x - w / 2, top + 12)], fill=OIL, color=OIL)
    if gel:
        for i in range(9): f.poly([along(P(x - 22 + (i % 5) * 11, 6 + (i // 5) * 10), 45 * k, 5) for k in range(8)], fill=GEL)
    f.seg(P(x - w / 2, 0), P(x + w / 2, 0)); f.seg(P(x - w / 2, 0), P(x - w / 2, h)); f.seg(P(x + w / 2, 0), P(x + w / 2, h))
    if capped: f.poly([P(x - w / 2 - 4, h), P(x + w / 2 + 4, h), P(x + w / 2 + 4, h + 14), P(x - w / 2 - 4, h + 14)], fill="#78909c")
    f.seg(P(x, h), P(x, 82), color="#5d4037", w=1.2)                          # thread
    nail_fill = RUST if rusts(air, water) else NAIL
    f.poly([P(x - 3, 82), P(x + 3, 82), P(x + 3, 30), P(x, 22), P(x - 3, 30)], fill=nail_fill)
    f.poly([P(x - 8, 82), P(x + 8, 82), P(x + 8, 86), P(x - 8, 86)], fill=nail_fill)
    f.label(P(x, h + 32), label, size=14, bold=True)
    return rusts(air, water)

BOTTLES = [("A", True, False, True, dict(gel=True), "dry air only (silica gel), capped"),
           ("B", False, True, True, dict(oil=True), "boiled water under oil, capped"),
           ("C", True, True, False, dict(full=False), "water and air, open")]

@fig
def rust_bottles():
    f = Fig("rust_bottles")
    got = []
    for i, (lab, air, water, capped, kw, note) in enumerate(BOTTLES):
        x = i * 170
        got.append(bottle(f, x, lab, air, water, capped, **kw))
        f.label(P(x, -18), note, size=11)
        f.label(P(x, -36), "rusts" if got[-1] else "no rust", size=12, bold=True, color=RUST if got[-1] else INK)
    assert got == [False, False, True]
    return f

@fig
def spoons():
    f = Fig("spoons")
    f.poly([P(-50, 0), P(50, 0), P(55, 110), P(-55, 110)], fill=GLASS)
    f.poly([P(-50, 0), P(50, 0), P(54, 90), P(-54, 90)], fill="#ffccbc", color="#ffccbc")
    f.label(P(0, -14), "hot water (both spoons in for the same time)", size=11)
    f.seg(P(-20, 20), P(-40, 170), color="#78909c", w=6); f.label(P(-60, 182), "metal spoon: top gets hot", size=11, bold=True)
    f.seg(P(20, 20), P(40, 170), color="#8d6e63", w=7); f.label(P(70, 196), "wooden spoon: top stays cool", size=11, bold=True)
    for t in (0.55, 0.7, 0.85):
        p = P(-20 + (-20) * t, 20 + 150 * t)
        f.seg(P(p[0] - 10, p[1] - 6), P(p[0] - 14, p[1] + 6), color="#e65100", w=2)
    return f

def node(f, c, text, fill="#ffffff", w=120):
    x, y = c
    f.poly([P(x - w / 2, y - 16), P(x + w / 2, y - 16), P(x + w / 2, y + 16), P(x - w / 2, y + 16)], fill=fill)
    f.text(P(x, y), text, size=12, bold=True)

def arrow(f, a, b, text=None):
    f.seg(a, b, color=HELP, w=1.8)
    d = dirto(a, b); [f.seg(along(b, d + 180 + 25 * s, 8), b, color=HELP, w=1.8) for s in (1, -1)]
    if text: f.label(P((a[0] + b[0]) / 2 + 8, (a[1] + b[1]) / 2), text, anchor="start", size=11, color=HELP)

def oxide_nature(kind): return "basic" if kind == "metal" else "acidic"

@fig
def oxides():
    f = Fig("oxides")
    for j, (name, kind, oxide) in enumerate([("magnesium", "metal", "magnesium oxide"), ("sulfur", "non-metal", "sulfur dioxide")]):
        x = j * 280
        nat = oxide_nature(kind)
        node(f, P(x, 200), f"{name} ({kind})", fill="#eceff1", w=170)
        arrow(f, P(x, 184), P(x, 146), "burn in air")
        node(f, P(x, 130), oxide, w=150)
        arrow(f, P(x, 114), P(x, 76), "add water")
        node(f, P(x, 60), f"{nat} solution", fill="#fff3e0", w=150)
        for k, ind in enumerate(["blue litmus", "red litmus"]):
            col = colour(ind, nat)
            cx = x - 45 + 90 * k
            f.poly([P(cx - 30, -10), P(cx + 30, -10), P(cx + 30, 14), P(cx - 30, 14)], fill=IND[col])
            f.label(P(cx, -26), f"{ind.split()[0]} → {col}", size=11)
    assert oxide_nature("metal") == "basic" and colour("red litmus", "basic") == "blue"
    assert oxide_nature("non-metal") == "acidic" and colour("blue litmus", "acidic") == "red"
    return f

@fig
def q7_flow():
    f = Fig("q7_flow")
    node(f, P(0, 200), "?", w=70); f.text(P(52, 200), "+", size=14); node(f, P(110, 200), "air", w=70)
    f.text(P(162, 200), "+", size=14); node(f, P(220, 200), "heat", w=70)
    arrow(f, P(258, 200), P(318, 200)); node(f, P(370, 200), "ash", w=90)
    arrow(f, P(370, 184), P(370, 146), "water"); node(f, P(370, 130), "?", w=90)
    arrow(f, P(370, 114), P(370, 86)); node(f, P(370, 70), "add blue and red litmus separately", w=250)
    arrow(f, P(300, 54), P(280, 16)); arrow(f, P(440, 54), P(460, 16))
    node(f, P(280, 0), "change in blue litmus", w=160); node(f, P(460, 0), "change in red litmus", w=160)
    arrow(f, P(280, -16), P(280, -44)); arrow(f, P(460, -16), P(460, -44))
    node(f, P(280, -60), "?", w=90); node(f, P(460, -60), "blue", w=90)
    assert colour("red litmus", "basic") == "blue" and colour("blue litmus", "basic") == "blue"   # so the ash is basic
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
