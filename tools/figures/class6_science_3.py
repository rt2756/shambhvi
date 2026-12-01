"""Figures for class 6 science Ch 3, Mindful Eating. The food tests draw each food's result from one table
(`FOODS`: starch, fat, protein) so the iodine colour (imported from class 7's `iodine_colour`), the oily patch and
the violet protein colour can never disagree with the answers; the label chart draws the two packets' numbers per
100 g and asserts which has more protein and fibre and less fat."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class7_science_9 import iodine_colour

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

VIOLET, BLUE_PALE, GREY = "#7b1fa2", "#e3f2fd", "#90a4ae"

FOODS = {  # starch, fat, protein (as the simple tests show them)
    "potato": (True, False, False), "cucumber": (False, False, False), "boiled rice": (True, False, False),
    "boiled gram": (True, False, True), "peanuts": (False, True, True), "bread": (True, False, True),
    "butter": (False, True, False), "coconut": (False, True, False)}

def arrow(f, a, b, color=INK, w=1.8, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def box(f, c, text, w=150, h=30, fill="#ffffff", size=11):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

@fig
def nutrient_groups():
    f = Fig("nutrient_groups")
    groups = [("energy-giving", "carbohydrates, fats", "#ffe0b2"), ("body-building", "proteins", "#c8e6c9"),
              ("protective", "vitamins, minerals", "#bbdefb"), ("also needed", "roughage (fibre), water", "#f5f5f5")]
    for i, (g, items, fill) in enumerate(groups):
        x = i * 170
        box(f, P(x, 0), g, w=155, fill=fill, size=11)
        f.label(P(x, -28), items, size=10)
    return f

@fig
def starch_test():
    """Activity 3.5: a few drops of dilute iodine on each food; blue-black means starch."""
    f = Fig("starch_test")
    for i, (food, (starch, fat, prot)) in enumerate(FOODS.items()):
        x = (i % 4) * 150; y = -(i // 4) * 120
        f.poly([along(P(x, y), t, 40) if True else None for t in range(0, 360, 10)], fill="#fafafa", color=GREY)
        f.poly([along(P(x, y), t, 20) for t in range(0, 360, 20)], fill="#fff8e1")
        f.poly([along(P(x + 2, y + 2), t, 9) for t in range(0, 360, 30)], fill=iodine_colour(starch), color=iodine_colour(starch))
        f.label(P(x, y - 52), f"{food}: {'blue-black' if starch else 'stays brown'}", size=10)
    assert FOODS["potato"][0] and not FOODS["cucumber"][0]
    return f

@fig
def fat_test():
    """Activity 3.6: food pressed in paper; a see-through oily patch means fat."""
    f = Fig("fat_test")
    for i, (food, (starch, fat, prot)) in enumerate(FOODS.items()):
        x = (i % 4) * 150; y = -(i // 4) * 120
        f.poly([P(x - 40, y - 30), P(x + 40, y - 30), P(x + 40, y + 30), P(x - 40, y + 30)], fill="#ffffff")
        if fat:
            f.poly([along(P(x, y), t, 18 + 4 * math.sin(3 * math.radians(t))) for t in range(0, 360, 10)], fill="#fff59d", color="#fbc02d")
        f.label(P(x, y - 46), f"{food}: {'oily patch' if fat else 'no patch'}", size=10)
    assert FOODS["peanuts"][1] and FOODS["butter"][1] and not FOODS["potato"][1]
    return f

@fig
def protein_test():
    """Activity 3.7: paste + water + 2 drops copper sulfate + 10 drops caustic soda; violet means protein."""
    f = Fig("protein_test")
    picks = ["boiled gram", "peanuts", "bread", "boiled rice", "potato", "cucumber"]
    for i, food in enumerate(picks):
        x = i * 80; prot = FOODS[food][2]
        col = VIOLET if prot else BLUE_PALE
        f.poly([P(x - 14, 10), P(x + 14, 10), P(x + 14, 60), P(x - 14, 60)], fill=col, color=col)
        f.poly([along(P(x, 10), a, 14) for a in range(180, 361, 15)], fill=col, color=col)
        f.seg(P(x - 14, 100), P(x - 14, 10), w=2); f.seg(P(x + 14, 100), P(x + 14, 10), w=2); f.carc(P(x, 10), 14, 180, 360, color=INK, w=2)
        f.label(P(x, -18), food, size=10)
        f.label(P(x, -34), "violet" if prot else "pale blue", size=10, bold=True, color=VIOLET if prot else "#1e88e5")
    assert FOODS["peanuts"][2] and not FOODS["potato"][2]
    return f

@fig
def labels_compare():
    """Activity 3.9: per 100 g, potato wafers vs roasted chana."""
    f = Fig("labels_compare")
    wafers = {"fat": 35.0, "carbohydrate": 53.0, "protein": 7.0, "fibre": 4.8}
    chana = {"fat": 6.26, "carbohydrate": 58.58, "protein": 18.64, "fibre": 16.8}
    assert chana["protein"] > 2 * wafers["protein"] and chana["fibre"] > 3 * wafers["fibre"] and wafers["fat"] > 5 * chana["fat"]
    k = 2.6
    for i, key in enumerate(wafers):
        x = i * 120
        for j, (data, col) in enumerate(((wafers, "#ffab91"), (chana, "#a5d6a7"))):
            v = data[key]; bx = x + j * 40 - 20
            f.poly([P(bx - 16, 0), P(bx + 16, 0), P(bx + 16, v * k), P(bx - 16, v * k)], fill=col)
            f.label(P(bx, v * k + 10), f"{v:g}", size=10)
        f.label(P(x, -16), f"{key} (g)", size=11, bold=True)
    f.seg(P(-60, 0), P(420, 0), w=1.5)
    f.poly([P(300, 170), P(316, 170), P(316, 184), P(300, 184)], fill="#ffab91"); f.label(P(322, 177), "potato wafers (536 kcal)", anchor="start", size=10)
    f.poly([P(300, 150), P(316, 150), P(316, 164), P(300, 164)], fill="#a5d6a7"); f.label(P(322, 157), "roasted chana (355 kcal)", anchor="start", size=10)
    return f

@fig
def farm_to_plate():
    """The story of a chapati: grow -> thresh and winnow -> store -> grind and pack -> transport to shop -> plate."""
    f = Fig("farm_to_plate")
    steps = ["farmer grows wheat", "threshing and winnowing", "storing the grain", "grinding and packing", "transport to the shop", "chapati on our plate"]
    R = 150; n = len(steps)
    cs = [along(P(0, 0), 90 - 360 * k / n, R) for k in range(n)]
    for c, s in zip(cs, steps): box(f, c, s, w=170, fill="#fff8e1", size=10)
    for k in range(n - 1):
        d = dirto(cs[k], cs[k + 1]); arrow(f, along(cs[k], d, 55), along(cs[k + 1], d + 180, 55), color="#e65100")
    f.label(P(0, 8), "food miles:", size=11, bold=True); f.label(P(0, -10), "the whole distance travelled", size=10)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
