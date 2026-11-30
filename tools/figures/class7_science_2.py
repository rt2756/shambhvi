"""Figures for class 7 science Ch 2, Exploring Substances: Acidic, Basic and Neutral. Every colour is worked
out from the substance's nature with the indicator rules (`colour(indicator, nature)`), never typed by hand:
blue litmus goes red in acid, red litmus goes blue in base, red rose extract goes red in acid and green in
base, turmeric goes red in base only. The chart asserts the rules give each sample's group from the notes."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

C = {"blue": "#5c8de0", "red": "#e53935", "rose": "#d0457a", "green": "#43a047", "yellow": "#fdd835", "white": "#ffffff", "grey": "#eceff1"}
START = {"blue litmus": "blue", "red litmus": "red", "red rose extract": "rose", "turmeric": "yellow"}

def colour(indicator, nature):
    """The colour an indicator shows with a substance of the given nature."""
    if indicator == "blue litmus": return "red" if nature == "acidic" else "blue"
    if indicator == "red litmus": return "blue" if nature == "basic" else "red"
    if indicator == "red rose extract": return {"acidic": "red", "basic": "green"}.get(nature, "rose")
    if indicator == "turmeric": return "red" if nature == "basic" else "yellow"
    raise ValueError(indicator)

def nature_from(blue_litmus, red_litmus):
    """Read the group back from the two litmus results, as the notes teach."""
    if blue_litmus == "red": return "acidic"
    if red_litmus == "blue": return "basic"
    return "neutral"

SAMPLES = [("Lemon juice", "acidic"), ("Amla juice", "acidic"), ("Tamarind water", "acidic"), ("Vinegar", "acidic"),
           ("Soap solution", "basic"), ("Baking soda solution", "basic"), ("Lime water", "basic"), ("Washing powder solution", "basic"),
           ("Tap water", "neutral"), ("Sugar solution", "neutral"), ("Salt solution", "neutral")]

def swatch(f, c, w, h, col):
    x, y = c
    f.poly([P(x - w / 2, y - h / 2), P(x + w / 2, y - h / 2), P(x + w / 2, y + h / 2), P(x - w / 2, y + h / 2)], fill=C[col])

@fig
def indicator_chart():
    f = Fig("indicator_chart")
    inds = list(START)
    cw, rh = 96, 26
    for j, ind in enumerate(inds):
        x = 200 + j * cw
        f.text(P(x, 34), ind.split(" ")[0] if ind != "red rose extract" else "red rose", size=11, bold=True)
        f.text(P(x, 20), "litmus" if "litmus" in ind else ("extract" if "rose" in ind else "paper"), size=11, bold=True)
        swatch(f, P(x, 6), 60, 8, START[ind])
    f.text(P(200 + 4 * cw - 10, 27), "nature", size=11, bold=True)
    for i, (name, nature) in enumerate(SAMPLES):
        y = -16 - i * rh
        f.label(P(140, y), name, anchor="end", size=11)
        got = {ind: colour(ind, nature) for ind in inds}
        for j, ind in enumerate(inds): swatch(f, P(200 + j * cw, y), 60, 18, got[ind])
        assert nature_from(got["blue litmus"], got["red litmus"]) == nature, name
        f.label(P(200 + 4 * cw - 10, y), nature, size=11, bold=True, color={"acidic": C["red"], "basic": "#1e5bb8", "neutral": INK}[nature])
    # turmeric can't tell acidic from neutral: same colour for both
    assert colour("turmeric", "acidic") == colour("turmeric", "neutral") != colour("turmeric", "basic")
    f.label(P(-10, -16 - len(SAMPLES) * rh - 6), "top strip = the indicator's own colour · each box = its colour after a drop of the sample",
            anchor="start", size=11, color=HELP)
    return f

def tube(f, x, liquid, label, sub):
    top, bot, w = 90, 0, 34
    f.poly([P(x - w / 2, 46), P(x + w / 2, 46), P(x + w / 2, 14), P(x, -2), P(x - w / 2, 14)], fill=C[liquid], color=C[liquid])
    f.seg(P(x - w / 2, top), P(x - w / 2, 14)); f.seg(P(x + w / 2, top), P(x + w / 2, 14))
    f.carc(P(x, 14), w / 2, 180, 360, color=INK, w=2.2)
    f.label(P(x, -22), label, size=12, bold=True); f.label(P(x, -38), sub, size=11)

@fig
def neutralisation():
    f = Fig("neutralisation")
    steps = [("acidic", "lemon juice + water", "+ blue litmus"), ("basic", "after enough", "lime water"), ("acidic", "after one more", "drop of lemon juice")]
    for k, (nat, a, b) in enumerate(steps):
        x = k * 200
        tube(f, x, colour("blue litmus", nat), a, b)
        f.label(P(x, 108), f"turns {colour('blue litmus', nat)}: {nat}" if k else f"red: {nat}", size=12, bold=True)
        if k < 2:
            ar_a, ar_b = P(x + 40, 50), P(x + 160, 50)
            f.seg(ar_a, ar_b, color=HELP, w=2); [f.seg(along(ar_b, 180 + 25 * s, 10), ar_b, color=HELP, w=2) for s in (1, -1)]
            f.text(P(x + 100, 62), ["add lime water", "add lemon juice"][k], size=11, color=HELP)
            f.text(P(x + 100, 36), "drop by drop", size=11, color=HELP)
    assert colour("blue litmus", "acidic") == "red" and colour("blue litmus", "basic") == "blue"
    return f

def strip(f, x, tip):
    """A red-rose-extract paper strip; its lower end dipped in a dish shows `tip`."""
    f.poly([P(x - 8, -44), P(x + 8, -44), P(x + 8, 60), P(x - 8, 60)], fill=C["rose"])
    f.poly([P(x - 8, -44), P(x + 8, -44), P(x + 8, 6), P(x - 8, 6)], fill=C[tip])
    f.poly([P(x - 50, -30), P(x + 50, -30), P(x + 38, -60), P(x - 38, -60)], fill="#e3f2fd")   # dish of solution
    f.poly([P(x - 8, -30), P(x + 8, -30), P(x + 8, 6), P(x - 8, 6)], fill=C[tip])            # strip above the surface
    f.text(P(x, -82), "dipped end changes colour", size=10, color=HELP)

@fig
def rose_strips():
    f = Fig("rose_strips")
    for k, nat in enumerate(["basic", "neutral", "acidic"]):
        x = k * 150
        strip(f, x, colour("red rose extract", nat))
        f.label(P(x, -104), f"container {'PQR'[k]}", size=12, bold=True)
    return f

@fig
def secret_message():
    f = Fig("secret_message")
    for k, (paper, ink_nat, label) in enumerate([("yellow", None, "before: dry turmeric paper,\nmessage written with soap solution"),
                                                ("yellow", "basic", "after spraying: the soap\nwriting shows up red")]):
        x = k * 260
        f.poly([P(x, 0), P(x + 200, 0), P(x + 200, 120), P(x, 120)], fill=C[paper])
        if ink_nat:
            col = colour("turmeric", ink_nat)
            f.text(P(x + 100, 70), "WELCOME", size=26, bold=True, color=C[col])
            f.text(P(x + 100, 40), "to science!", size=18, bold=True, color=C[col])
        for i, line in enumerate(label.split("\n")): f.text(P(x + 100, -18 - 15 * i), line, size=11)
    assert colour("turmeric", "basic") == "red" and colour("turmeric", "neutral") == "yellow"
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
