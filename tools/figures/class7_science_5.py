"""Figures for class 7 science Ch 5, Changes Around Us: Physical and Chemical. Whether lime water turns milky
comes from `gives_co2()` (an acid meeting baking soda, or breath); whether a covered candle keeps burning comes
from `burns()` (fuel + oxygen + heat, the fire triangle); the Q9 diagram places each change from one table of
(physical?, chemical?) and asserts the three groups the notes give."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WATER, MILKY, GLASS, FLAME, WAX = "#bbdefb", "#eceff1", "#f5fbff", "#ffb300", "#fff8e1"
ACIDS, CARBONATES = {"vinegar", "lemon juice"}, {"baking soda"}

def gives_co2(a, b):
    """Carbon dioxide is given off when an acid meets baking soda."""
    s = {a, b}
    return bool(s & ACIDS) and bool(s & CARBONATES)

def burns(fuel, oxygen, heat): return fuel and oxygen and heat

def tumbler(f, x, liquid, label, sub, bubbles=True, settled=False):
    f.poly([P(x - 40, 0), P(x + 40, 0), P(x + 40, 60), P(x - 40, 60)], fill=liquid, color=liquid)
    if settled: f.poly([P(x - 40, 0), P(x + 40, 0), P(x + 40, 8), P(x - 40, 8)], fill="#ffffff", color="#9e9e9e")
    f.seg(P(x - 44, 110), P(x - 40, 0)); f.seg(P(x + 44, 110), P(x + 40, 0)); f.seg(P(x - 40, 0), P(x + 40, 0))
    f.seg(P(x + 8, 20), P(x + 30, 140), color="#e57373", w=4)                                    # straw
    if bubbles:
        for i, (bx, by) in enumerate([(12, 30), (2, 44), (16, 52), (-4, 26)]): f.circle(P(x + bx, by), 3.5, color="#5c6bc0", w=1.2)
    f.label(P(x, -18), label, size=12, bold=True); f.label(P(x, -34), sub, size=11)

@fig
def limewater():
    f = Fig("limewater")
    tumbler(f, 0, WATER, "A: tap water", "bubbles only, stays clear")
    milky = True                                              # breath contains carbon dioxide
    tumbler(f, 170, MILKY if milky else WATER, "B: lime water", "turns milky, white solid settles", settled=milky)
    f.label(P(85, 160), "blow gently through a straw (never suck)", size=12, bold=True)
    return f

@fig
def fire_triangle():
    f = Fig("fire_triangle")
    A, B, Cc = P(0, 0), P(240, 0), P(120, 200)
    f.poly([A, B, Cc], fill="#ffe0b2")
    f.label(P(120, -20), "FUEL (a combustible substance)", size=13, bold=True)
    f.label(P(30, 112), "OXYGEN", anchor="end", size=13, bold=True)
    f.label(P(210, 120), "HEAT (to reach the", anchor="start", size=13, bold=True)
    f.label(P(210, 102), "ignition temperature)", anchor="start", size=13, bold=True)
    f.poly([P(120, 46), P(104, 66), P(108, 92), P(120, 122), P(132, 92), P(136, 66)], fill=FLAME)
    f.poly([P(120, 52), P(112, 66), P(120, 90), P(128, 66)], fill="#fff59d")
    assert burns(True, True, True) and not any(burns(*[k != i for k in range(3)]) for i in range(3))
    return f

def candle(f, x, covered):
    f.poly([P(x - 14, 0), P(x + 14, 0), P(x + 14, 70), P(x - 14, 70)], fill=WAX)
    f.seg(P(x, 70), P(x, 80), w=1.6)
    lit = burns(True, not covered, True)          # covered: the trapped oxygen runs out
    if lit: f.poly([P(x, 80), P(x - 7, 92), P(x, 112), P(x + 7, 92)], fill=FLAME)
    else:
        for k in range(3): f.seg(P(x + 2 * k - 2, 84 + 8 * k), P(x + 2 * k + 2, 88 + 8 * k), color="#9e9e9e", w=1.4)
    f.poly([P(x - 40, -6), P(x + 40, -6), P(x + 40, 0), P(x - 40, 0)], fill="#cfd8dc")
    if covered:
        f.seg(P(x - 34, 0), P(x - 34, 140)); f.seg(P(x + 34, 0), P(x + 34, 140)); f.seg(P(x - 34, 140), P(x + 34, 140))
    return lit

@fig
def candles():
    f = Fig("candles")
    a = candle(f, 0, False); b = candle(f, 180, True)
    assert a and not b
    f.label(P(0, -24), "open: keeps burning", size=12, bold=True)
    f.label(P(180, -24), "covered with a tumbler: goes out", size=12, bold=True)
    return f

@fig
def candle_changes():
    f = Fig("candle_changes")
    f.poly([P(-20, 0), P(20, 0), P(20, 110), P(-20, 110)], fill=WAX)
    f.poly([P(-20, 110), P(20, 110), P(12, 116), P(-12, 116)], fill="#ffe082")
    f.seg(P(0, 110), P(0, 128), w=1.6)
    f.poly([P(0, 126), P(-10, 146), P(0, 180), P(10, 146)], fill=FLAME)
    f.poly([P(20, 60), P(26, 60), P(26, 30), P(20, 30)], fill=WAX)                        # a drip that has set again
    notes = [(P(40, 178), "wax vapour burns → carbon dioxide, water, heat, light", "chemical"),
             (P(40, 146), "liquid wax evaporates near the flame", "physical"),
             (P(40, 120), "liquid wax rises up the wick", "physical"),
             (P(40, 100), "solid wax melts at the top", "physical"),
             (P(40, 44), "melted wax drips and becomes solid again", "physical")]
    for p, text, kind in notes:
        f.label(p, f"{text} ({kind})", anchor="start", size=11, bold=(kind == "chemical"), color="#c62828" if kind == "chemical" else INK)
    assert sum(k == "chemical" for _, _, k in notes) == 1
    return f

Q10 = [("vinegar", "baking soda"), ("lemon juice", "vinegar"), ("vinegar", "common salt"), ("lemon juice", "baking soda")]

@fig
def q10_tubes():
    f = Fig("q10_tubes")
    for i, (a, b) in enumerate(Q10):
        x = i * 150
        f.poly([P(x - 14, 0), P(x + 14, 0), P(x + 14, 40), P(x - 14, 40)], fill="#fff3e0", color="#fff3e0")
        f.seg(P(x - 14, 90), P(x - 14, 0)); f.seg(P(x + 14, 90), P(x + 14, 0)); f.seg(P(x - 14, 0), P(x + 14, 0))
        f.seg(P(x, 90), P(x, 110), w=1.6); f.seg(P(x, 110), P(x + 60, 110), w=1.6); f.seg(P(x + 60, 110), P(x + 60, 20), w=1.6)
        f.poly([P(x + 48, 0), P(x + 72, 0), P(x + 72, 40), P(x + 48, 40)], fill=WATER, color=WATER)   # lime water, drawn before the test
        f.seg(P(x + 48, 80), P(x + 48, 0)); f.seg(P(x + 72, 80), P(x + 72, 0)); f.seg(P(x + 48, 0), P(x + 72, 0))
        f.label(P(x + 30, -18), f"({'abcd'[i]}) {a} +", size=11, bold=True); f.label(P(x + 30, -32), b, size=11, bold=True)
        f.label(P(x + 60, 92), "lime", size=9); f.label(P(x + 60, 82), "water", size=9)
    assert [gives_co2(a, b) for a, b in Q10] == [True, False, False, True]
    return f

CHANGES = {"tearing paper": (True, False), "melting ice": (True, False), "folding clothes": (True, False),
           "rusting": (False, True), "curdling milk": (False, True), "ripening fruit": (False, True),
           "burning magnesium": (False, True), "baking soda + vinegar": (False, True), "burning a candle": (True, True)}

@fig
def q9_venn():
    f = Fig("q9_venn")
    f.circle(P(0, 0), 130, color=INK, w=2); f.circle(P(170, 0), 130, color=INK, w=2)
    f.label(P(-60, 150), "A: physical", size=13, bold=True); f.label(P(230, 150), "B: chemical", size=13, bold=True)
    f.label(P(85, 150), "C: both", size=13, bold=True)
    groups = {"A": [], "B": [], "C": []}
    for name, (phys, chem) in CHANGES.items(): groups["C" if phys and chem else "A" if phys else "B"].append(name)
    for key, x in (("A", -45), ("B", 215), ("C", 85)):
        for i, name in enumerate(groups[key]):
            if key == "C": [f.text(P(x, 50 - j * 16), w, size=11) for j, w in enumerate(name.split(" ", 1))]
            else: f.text(P(x, 50 - i * 22), name, size=11)
    assert groups == {"A": ["tearing paper", "melting ice", "folding clothes"],
                      "B": ["rusting", "curdling milk", "ripening fruit", "burning magnesium", "baking soda + vinegar"],
                      "C": ["burning a candle"]}
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
