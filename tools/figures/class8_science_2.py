"""Figures for class 8 science Ch 2, The Invisible Living World. The cell drawings label the parts each kind of
cell has (from `PARTS`); the Q1 three-circle diagram places every part in the region given by which cells have
it, computed from the same table and asserted; the levels-of-organisation chain is drawn in order."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

PARTS = {   # which cells have each part
    "cell membrane": {"animal", "plant", "bacterial"},
    "cytoplasm": {"animal", "plant", "bacterial"},
    "nucleus": {"animal", "plant"},
    "cell wall": {"plant", "bacterial"},
    "chloroplast": {"plant"},
    "nucleoid": {"bacterial"},
}

def arrow(f, a, b, color=HELP, w=1.8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, 8), b, color=color, w=w)

def callout(f, p, q, text, anchor="start"):
    f.seg(p, q, color=HELP, w=1); f.label(q, text, anchor=anchor, size=11)

@fig
def cells():
    f = Fig("cells")
    # animal cell
    A = P(0, 0)
    f.poly([along(A, 15 * k, 80 + 6 * ((k % 4) - 1.5)) for k in range(24)], fill="#ffe0b2")
    f.poly([along(P(10, 8), 30 * k, 22) for k in range(12)], fill="#ce93d8")
    for p in (P(-40, -30), P(45, -35), P(-35, 40)): f.poly([along(p, 45 * k, 6) for k in range(8)], fill="#bbdefb")
    callout(f, P(10, 8), P(-130, 90), "nucleus", "end")
    callout(f, P(-50, -10), P(-130, -10), "cytoplasm", "end")
    callout(f, along(A, 300, 80), P(-130, -90), "cell membrane", "end")
    f.label(P(0, -118), "animal cell", size=13, bold=True)
    # plant cell
    ox = 300
    f.poly([P(ox - 90, -80), P(ox + 90, -80), P(ox + 90, 80), P(ox - 90, 80)], fill="#a5d6a7")
    f.poly([P(ox - 82, -72), P(ox + 82, -72), P(ox + 82, 72), P(ox - 82, 72)], fill="#e8f5e9")
    f.poly([P(ox - 40, -50), P(ox + 60, -50), P(ox + 60, 40), P(ox - 40, 40)], fill="#e1f5fe")
    f.poly([along(P(ox - 62, 46), 30 * k, 14) for k in range(12)], fill="#ce93d8")
    for p in (P(ox - 66, -40), P(ox - 66, 0), P(ox + 72, 56), P(ox - 20, 58)): f.poly([along(p, 30 * k, 7) for k in range(12)], fill="#43a047")
    callout(f, P(ox + 90, 0), P(ox + 130, 0), "cell wall")
    callout(f, P(ox + 82, -40), P(ox + 130, -40), "cell membrane")
    callout(f, P(ox + 10, -5), P(ox + 130, 40), "vacuole")
    callout(f, P(ox - 62, 46), P(ox + 130, 80), "nucleus")
    callout(f, P(ox - 66, -40), P(ox + 130, -80), "chloroplast")
    f.label(P(ox, -118), "plant cell", size=13, bold=True)
    # bacterial cell
    bx = 640
    f.poly([P(bx - 60, -30), P(bx + 60, -30), P(bx + 70, 0), P(bx + 60, 30), P(bx - 60, 30), P(bx - 70, 0)], fill="#b2dfdb")
    f.poly([P(bx - 52, -22), P(bx + 52, -22), P(bx + 60, 0), P(bx + 52, 22), P(bx - 52, 22), P(bx - 60, 0)], fill="#e0f2f1")
    pts = [P(bx - 25 + 10 * i, 6 * ((-1) ** i)) for i in range(6)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color="#6a1b9a", w=2)
    callout(f, P(bx, 4), P(bx + 20, 70), "nucleoid (no nuclear membrane)")
    callout(f, P(bx - 66, -12), P(bx - 20, -70), "cell wall")
    f.label(P(bx, -118), "bacterial cell", size=13, bold=True)
    return f

def region(cells_with):
    a, p, b = "animal" in cells_with, "plant" in cells_with, "bacterial" in cells_with
    return {(True, True, True): "all", (True, True, False): "animal+plant", (False, True, True): "plant+bacterial",
            (True, False, True): "animal+bacterial", (True, False, False): "animal", (False, True, False): "plant",
            (False, False, True): "bacterial"}[(a, p, b)]

SPOT = {"all": P(0, 6), "animal+plant": P(52, 46), "plant+bacterial": P(0, -64), "animal+bacterial": P(-52, 46),
        "animal": P(0, 140), "plant": P(110, -40), "bacterial": P(-110, -40)}

@fig
def q1_venn():
    f = Fig("q1_venn")
    C = {"animal": P(0, 60), "bacterial": P(-60, -40), "plant": P(60, -40)}
    for name, c in C.items():
        f.circle(c, 110, color=INK, w=2)
    f.label(P(0, 196), "animal cell", size=13, bold=True); f.label(P(-150, -170), "bacterial cell", size=13, bold=True)
    f.label(P(150, -170), "plant cell", size=13, bold=True)
    placed = {}
    for part, has in PARTS.items(): placed.setdefault(region(has), []).append(part)
    for reg, parts in placed.items():
        c = SPOT[reg]
        for i, part in enumerate(parts): f.text(P(c[0], c[1] - 16 * i), part, size=11, bold=(reg == "all"))
    assert placed == {"all": ["cell membrane", "cytoplasm"], "animal+plant": ["nucleus"], "plant+bacterial": ["cell wall"],
                      "plant": ["chloroplast"], "bacterial": ["nucleoid"]}
    return f

LEVELS = ["cell", "tissue", "organ", "organ system", "organism"]

@fig
def levels():
    f = Fig("levels")
    examples = ["a muscle cell", "muscle tissue", "stomach", "digestive system", "a human"]
    for i, (lev, ex) in enumerate(zip(LEVELS, examples)):
        x = i * 150
        f.poly([P(x - 60, -24), P(x + 60, -24), P(x + 60, 24), P(x - 60, 24)], fill=["#e1f5fe", "#b3e5fc", "#81d4fa", "#4fc3f7", "#29b6f6"][i])
        f.text(P(x, 6), lev, size=13, bold=True); f.text(P(x, -12), ex, size=10)
        if i: arrow(f, P(x - 88, 0), P(x - 62, 0))
    f.label(P(300, 44), "similar cells → tissue → organ → organ system → organism", size=12, bold=True)
    return f

@fig
def q9_setup():
    f = Fig("q9_setup")
    f.poly([P(-50, 0), P(50, 0), P(14, 70), P(14, 100), P(-14, 100), P(-14, 70)], fill="#fff8e1")
    f.poly([P(-50, 0), P(50, 0), P(34, 30), P(-34, 30)], fill="#ffe082", color="#ffe082")
    f.label(P(-70, 30), "warm sugar solution + yeast", anchor="end", size=11)
    f.seg(P(0, 100), P(0, 130), w=2); f.seg(P(0, 130), P(150, 130), w=2); f.seg(P(150, 130), P(150, 20), w=2)
    f.poly([P(136, 0), P(164, 0), P(164, 50), P(136, 50)], fill="#e3f2fd", color="#e3f2fd")
    f.seg(P(136, 80), P(136, 0), w=2); f.seg(P(164, 80), P(164, 0), w=2); f.seg(P(136, 0), P(164, 0), w=2)
    f.label(P(180, 30), "lime water", anchor="start", size=11)
    f.label(P(0, -18), "A", size=13, bold=True); f.label(P(150, -18), "B", size=13, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
