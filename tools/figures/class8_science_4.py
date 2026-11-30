"""Figures for class 8 science Ch 4, Electricity: Magnetic and Heating Effects. The compass needle is drawn turned
only when the circuit is closed (`deflected(closed)`); the electromagnet's poles swap when the current is reversed
(`poles(reversed)`); the lemon battery joins copper of one lemon to iron of the next and asserts the chain
alternates; the Q9 cells glow only with a conducting electrolyte (`cell_works`)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLUE, COPPER, IRON, LEMON, WIRE = "#e53935", "#1e88e5", "#d4834a", "#90a4ae", "#fff176", "#37474f"

def arrow(f, a, b, color=HELP, w=1.8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, 8), b, color=color, w=w)

def compass(f, c, angle, r=30):
    f.poly([along(c, 15 * k, r) for k in range(24)], fill="#ffffff")
    f.poly([along(c, angle, r - 6), along(c, angle + 90, 5), c, along(c, angle - 90, 5)], fill=RED)
    f.poly([along(c, angle + 180, r - 6), along(c, angle + 90, 5), c, along(c, angle - 90, 5)], fill=BLUE)
    f.text(along(c, angle, r + 10), "N", size=10, bold=True)

def deflected(closed): return 90 - (50 if closed else 0)

@fig
def compass_wire():
    f = Fig("compass_wire")
    for i, closed in enumerate([False, True]):
        ox = i * 260
        f.poly([P(ox - 90, -50), P(ox + 90, -50), P(ox + 90, 50), P(ox - 90, 50)], fill="#efebe9")
        compass(f, P(ox, 0), deflected(closed))
        f.seg(P(ox - 100, 0), P(ox + 100, 0), color=COPPER if closed else WIRE, w=3)
        if closed: arrow(f, P(ox - 80, 10), P(ox - 40, 10), color=RED)
        f.label(P(ox, -72), "switch ON: current flows, needle turns" if closed else "switch OFF: no current, needle points north", size=11, bold=True)
    assert deflected(False) != deflected(True)
    return f

def poles(reversed_current):
    return ("S", "N") if reversed_current else ("N", "S")

def coil(f, ox, reversed_current, nail=True, clips=True):
    if nail: f.poly([P(ox - 90, -6), P(ox + 90, -6), P(ox + 90, 6), P(ox - 90, 6)], fill=IRON)
    for k in range(12):
        x = ox - 66 + k * 12
        f.circle(P(x, 0), 14, color=COPPER, w=2)
    left, right = poles(reversed_current)
    f.label(P(ox - 100, 18), left, size=14, bold=True, color=RED if left == "N" else BLUE)
    f.label(P(ox + 100, 18), right, size=14, bold=True, color=RED if right == "N" else BLUE)
    if clips:
        for dy in (-16, -30): f.circle(P(ox + 98, dy), 5, color="#757575", w=1.6); f.circle(P(ox - 98, dy), 5, color="#757575", w=1.6)
    return left, right

@fig
def electromagnet():
    f = Fig("electromagnet")
    a = coil(f, 0, False); b = coil(f, 300, True)
    assert a == ("N", "S") and b == ("S", "N")
    f.label(P(0, -56), "current one way: left end N", size=11, bold=True)
    f.label(P(300, -56), "current reversed: the poles swap", size=11, bold=True)
    f.label(P(150, 44), "a coil with an iron nail core attracts paper clips while current flows", size=11)
    return f

@fig
def voltaic():
    f = Fig("voltaic")
    f.poly([P(-80, 0), P(80, 0), P(80, 70), P(-80, 70)], fill="#e1f5fe", color="#e1f5fe")
    f.seg(P(-80, 110), P(-80, 0), w=2); f.seg(P(80, 110), P(80, 0), w=2); f.seg(P(-80, 0), P(80, 0), w=2)
    for x, fill, lab in ((-40, "#bdbdbd", "electrode 1 (e.g. zinc)"), (40, COPPER, "electrode 2 (e.g. copper)")):
        f.poly([P(x - 7, 12), P(x + 7, 12), P(x + 7, 130), P(x - 7, 130)], fill=fill)
        f.label(P(x * 2.2, -18), lab, size=11)
    f.text(P(0, 30), "electrolyte", size=11, bold=True)
    f.seg(P(-40, 130), P(-40, 180), color=WIRE, w=2); f.seg(P(-40, 180), P(-14, 180), color=WIRE, w=2)
    f.seg(P(14, 180), P(40, 180), color=WIRE, w=2); f.seg(P(40, 180), P(40, 130), color=WIRE, w=2)
    f.poly([along(P(0, 180), 15 * k, 14) for k in range(24)], fill="#fff59d")
    f.label(P(0, 204), "lamp", size=11)
    return f

LEMONS = 5
def chain():
    """For each lemon (copper, iron); wires join iron of lemon i to copper of lemon i+1."""
    return [(i, "iron", i + 1, "copper") for i in range(LEMONS - 1)]

@fig
def lemon_battery():
    f = Fig("lemon_battery")
    for i in range(LEMONS):
        x = i * 90
        f.poly([along(P(x, 0), 15 * k, 34 if k % 12 else 36) for k in range(24)], fill=LEMON)
        f.seg(P(x - 12, 10), P(x - 12, 50), color=COPPER, w=4); f.seg(P(x + 12, 10), P(x + 12, 50), color=IRON, w=4)
    for a, ea, b, eb in chain():
        f.seg(P(a * 90 + 12, 50), P(a * 90 + 12, 64), color=WIRE, w=2); f.seg(P(a * 90 + 12, 64), P(b * 90 - 12, 64), color=WIRE, w=2)
        f.seg(P(b * 90 - 12, 64), P(b * 90 - 12, 50), color=WIRE, w=2)
    assert all(ea == "iron" and eb == "copper" and b == a + 1 for a, ea, b, eb in chain())
    end = (LEMONS - 1) * 90 + 12
    f.seg(P(-12, 50), P(-12, 100), color=WIRE, w=2); f.seg(P(-12, 100), P(170, 100), color=WIRE, w=2)
    f.seg(P(end, 50), P(end, 100), color=WIRE, w=2); f.seg(P(end, 100), P(200, 100), color=WIRE, w=2)
    f.poly([P(172, 92), P(186, 92), P(194, 100), P(186, 108), P(172, 108)], fill="#ffeb3b")
    f.label(P(185, 120), "LED", size=11, bold=True)
    f.label(P(-12, -48), "copper", size=10, color="#bf5f20"); f.label(P(12, -60), "iron nail", size=10)
    f.label(P(180, -56), "iron of each lemon joined to copper of the next", size=11)
    return f

@fig
def dry_cell():
    f = Fig("dry_cell")
    f.poly([P(-50, 0), P(50, 0), P(50, 160), P(-50, 160)], fill="#cfd8dc")
    f.poly([P(-42, 8), P(42, 8), P(42, 152), P(-42, 152)], fill="#d7ccc8")
    f.poly([P(-8, 20), P(8, 20), P(8, 170), P(-8, 170)], fill="#424242")
    f.poly([P(-12, 170), P(12, 170), P(12, 180), P(-12, 180)], fill="#b0bec5")
    for p, t, anc in ((P(14, 176), "metal cap (+)", "start"), (P(10, 100), "carbon rod", "start"),
                      (P(-30, 60), "electrolyte paste", "end"), (P(52, 30), "zinc container (−)", "start")):
        tgt = {"metal cap (+)": P(70, 186), "carbon rod": P(70, 120), "electrolyte paste": P(-70, 80), "zinc container (−)": P(70, 20)}[t]
        f.seg(p, tgt, color=HELP, w=1); f.label(tgt, t, anchor=anc, size=11)
    return f

def cell_works(liquid): return liquid in {"lemon juice", "salt water", "vinegar"}

@fig
def q9_cells():
    f = Fig("q9_cells")
    for i, liquid in enumerate(["pure water", "lemon juice"]):
        ox = i * 240
        f.poly([P(ox - 60, 0), P(ox + 60, 0), P(ox + 60, 60), P(ox - 60, 60)], fill="#e3f2fd" if liquid == "pure water" else "#fff9c4", color="#e3f2fd")
        f.seg(P(ox - 60, 90), P(ox - 60, 0), w=2); f.seg(P(ox + 60, 90), P(ox + 60, 0), w=2); f.seg(P(ox - 60, 0), P(ox + 60, 0), w=2)
        f.poly([P(ox - 30, 10), P(ox - 22, 10), P(ox - 22, 110), P(ox - 30, 110)], fill=IRON)
        f.poly([P(ox + 22, 10), P(ox + 30, 10), P(ox + 30, 110), P(ox + 22, 110)], fill=COPPER)
        f.seg(P(ox - 26, 110), P(ox - 26, 140), color=WIRE, w=2); f.seg(P(ox - 26, 140), P(ox - 10, 140), color=WIRE, w=2)
        f.seg(P(ox + 26, 110), P(ox + 26, 140), color=WIRE, w=2); f.seg(P(ox + 26, 140), P(ox + 10, 140), color=WIRE, w=2)
        f.poly([P(ox - 10, 132), P(ox + 4, 132), P(ox + 10, 140), P(ox + 4, 148), P(ox - 10, 148)], fill="#ffffff")
        f.label(P(ox - 40, 24), "iron", anchor="end", size=10); f.label(P(ox + 40, 24), "copper", anchor="start", size=10)
        f.label(P(ox, -18), f"({'ab'[i]}) {liquid}", size=12, bold=True)
    assert not cell_works("pure water") and cell_works("lemon juice")
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
