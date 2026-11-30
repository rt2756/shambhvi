"""Figures for class 7 science Ch 9, Life Processes in Animals. The stretched-out alimentary canal is drawn to
scale for the intestines (small 6 m, large 1.5 m); iodine tubes take their colour from `iodine_colour(starch)`
(blue-black only if starch is left, which saliva removes); the breathing model inflates the balloons when the
sheet is pulled down (more room inside); the gas bars are drawn to the percentages in the notes."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUEBLACK, IODINE, PINK = "#1a237e", "#ef8f2f", "#f8bbd0"

def arrow(f, a, b, color=INK, w=1.8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, 8), b, color=color, w=w)

def iodine_colour(starch_left): return BLUEBLACK if starch_left else IODINE

def tube(f, x, colour, label, sub=""):
    f.poly([P(x - 14, 20), P(x + 14, 20), P(x + 14, 80), P(x - 14, 80)], fill=colour, color=colour)
    f.poly([along(P(x, 20), a, 14) for a in range(180, 361, 15)], fill=colour, color=colour)
    f.seg(P(x - 14, 120), P(x - 14, 20), w=2); f.seg(P(x + 14, 120), P(x + 14, 20), w=2); f.carc(P(x, 20), 14, 180, 360, color=INK, w=2)
    f.label(P(x, -14), label, size=12, bold=True)
    if sub: f.label(P(x, -30), sub, size=11)

# what each tube contains, and whether starch is still there when iodine is added
ACT91 = [("A", "boiled rice", True), ("B", "chewed boiled rice", False)]
Q9 = [("A", "rice flour + water", True), ("B", "rice flour + water + saliva", False)]
Q2 = [("A", "chapati pieces", True), ("B", "chewed chapati", False), ("C", "boiled mashed potato", True)]

@fig
def iodine_rice():
    f = Fig("iodine_rice")
    for i, (lab, what, starch) in enumerate(ACT91): tube(f, i * 170, iodine_colour(starch), lab, what)
    f.label(P(85, 140), "after adding iodine solution", size=12, bold=True)
    f.label(P(0, -50), "blue-black:", size=11, color=BLUEBLACK); f.label(P(0, -66), "starch present", size=11, color=BLUEBLACK)
    f.label(P(170, -50), "little or no blue-black:", size=11); f.label(P(170, -66), "starch broken down", size=11)
    return f

@fig
def q9_tubes():
    f = Fig("q9_tubes")
    for i, (lab, what, starch) in enumerate(Q9): tube(f, i * 200, iodine_colour(starch), lab, what)
    f.label(P(100, 140), "after 35–45 minutes, iodine solution added", size=12, bold=True)
    return f

@fig
def q2_tubes():
    f = Fig("q2_tubes")
    for i, (lab, what, starch) in enumerate(Q2): tube(f, i * 170, iodine_colour(starch), lab, what)
    assert [s for *_, s in Q2] == [True, False, True]
    return f

CANAL = [("mouth", 0.1), ("food pipe", 0.25), ("stomach", 0.25), ("small intestine", 6.0), ("large intestine", 1.5)]

@fig
def canal():
    f = Fig("canal")
    K = 60
    x = 0
    fills = ["#ffccbc", "#ffe0b2", "#ffcc80", "#c5e1a5", "#b3e5fc"]
    for (name, m), fill in zip(CANAL, fills):
        w = max(m * K, 40)
        h = 30 if "large" in name else 20 if "small" in name else 26
        f.poly([P(x, -h / 2), P(x + w, -h / 2), P(x + w, h / 2), P(x, h / 2)], fill=fill)
        f.label(P(x + w / 2, 30 if CANAL.index((name, m)) % 2 == 0 else -32), name, size=11, bold=True)
        if m >= 1: f.text(P(x + w / 2, 0), f"about {m:g} m", size=11)
        x += w
    f.label(P(x + 10, 0), "anus", anchor="start", size=11, bold=True)
    small, large = dict(CANAL)["small intestine"], dict(CANAL)["large intestine"]
    assert small / large == 4
    f.label(P(x / 2, 60), "the alimentary canal stretched out (intestines to scale; the short parts enlarged so they show)", size=11, color=HELP)
    f.label(P(160, -62), "liver and pancreas pour their juices into the small intestine", size=11)
    return f

def model(f, ox, pulled):
    """Bottle (chest) with two balloons (lungs) on a Y-tube and a rubber sheet (diaphragm) at the bottom."""
    sheet_y = -20 if pulled else 12                   # pulled down = more room inside
    inflated = sheet_y < 0
    f.seg(P(ox - 60, 0), P(ox - 60, 170), w=2); f.seg(P(ox + 60, 0), P(ox + 60, 170), w=2)
    f.seg(P(ox - 60, 170), P(ox - 15, 190), w=2); f.seg(P(ox + 60, 170), P(ox + 15, 190), w=2)
    f.seg(P(ox, 230), P(ox, 120), w=3); f.seg(P(ox, 120), P(ox - 24, 100), w=3); f.seg(P(ox, 120), P(ox + 24, 100), w=3)
    r = 26 if inflated else 13
    for s in (-1, 1): f.poly([along(P(ox + s * 28, 100 - r), 30 * k, r) for k in range(12)], fill=PINK)
    f.seg(P(ox - 60, 0), P(ox, sheet_y), color="#6d4c41", w=3); f.seg(P(ox, sheet_y), P(ox + 60, 0), color="#6d4c41", w=3)
    arrow(f, P(ox, sheet_y + (-6 if pulled else 30)), P(ox, sheet_y + (-36 if pulled else 4)), color="#c62828")
    f.label(P(ox, -64), "sheet pulled down: balloons fill" if pulled else "sheet let go: balloons empty", size=12, bold=True)
    arrow(f, P(ox + 30, 250) if pulled else P(ox + 30, 214), P(ox + 30, 214) if pulled else P(ox + 30, 250), color="#1e88e5")
    return inflated

@fig
def breathing_model():
    f = Fig("breathing_model")
    assert model(f, 0, True) and not model(f, 220, False)
    f.label(P(-90, 100), "balloons = lungs", anchor="end", size=11); f.label(P(-90, 0), "rubber sheet = diaphragm", anchor="end", size=11)
    f.label(P(-90, 50), "bottle = chest", anchor="end", size=11)
    return f

GASES = {"inhaled": {"oxygen": 21, "carbon dioxide": 0.04}, "exhaled": {"oxygen": 16.5, "carbon dioxide": 4.5}}

@fig
def gas_bars():
    f = Fig("gas_bars")
    K = 10
    for i, gas in enumerate(["oxygen", "carbon dioxide"]):
        for j, kind in enumerate(["inhaled", "exhaled"]):
            v = GASES[kind][gas]
            y = -(i * 80 + j * 28)
            f.poly([P(0, y), P(v * K, y), P(v * K, y + 20), P(0, y + 20)], fill="#64b5f6" if kind == "inhaled" else "#ef5350")
            f.label(P(-10, y + 10), f"{gas}, {kind}", anchor="end", size=11)
            f.label(P(v * K + 8, y + 10), {21: "about 21%", 0.04: "about 0.04%", 16.5: "about 16–17%", 4.5: "about 4–5%"}[v], anchor="start", size=11, bold=True)
    assert GASES["exhaled"]["oxygen"] < GASES["inhaled"]["oxygen"] and GASES["exhaled"]["carbon dioxide"] > 100 * GASES["inhaled"]["carbon dioxide"]
    return f

@fig
def alveolus():
    f = Fig("alveolus")
    f.poly([along(P(0, 0), 15 * k, 60) for k in range(24)], fill="#fce4ec")
    f.text(P(0, 0), "air in an alveolus", size=12, bold=True)
    f.carc(P(0, 0), 78, 200, 340, color="#c62828", w=10)
    f.label(P(0, -100), "tiny blood vessel wrapped round it", size=11)
    arrow(f, along(P(0, 0), 235, 84), along(P(0, 0), 235, 30), color="#1e88e5", w=2.4)
    f.label(along(P(0, 0), 235, 96), "carbon dioxide: blood → air", anchor="end", size=11, bold=True)
    arrow(f, along(P(0, 0), 305, 30), along(P(0, 0), 305, 84), color="#2e7d32", w=2.4)
    f.label(along(P(0, 0), 305, 96), "oxygen: air → blood", anchor="start", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
