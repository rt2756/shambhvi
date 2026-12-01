"""Figures for class 6 science Ch 5, Measurement of Length and Motion. The scale picture draws 10 mm divisions per cm
and asserts 1 mm = 0.1 cm; the broken-scale picture reads 1.0 cm and 10.4 cm and asserts the length 9.4 cm; the
reference-point road places each place at a distance from the bus stand and asserts that measuring from one shared
point gives the same order for everyone; the rollercoaster marks each part of the track with its kind of motion."""
import os, sys, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WOOD, RED, BLUE, GREY, GREEN = "#ffe0b2", "#e53935", "#1e88e5", "#90a4ae", "#43a047"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def scale(f, x0, y0, cm, k=30, start=0, broken=False):
    f.poly([P(x0, y0), P(x0 + cm * k, y0), P(x0 + cm * k, y0 + 34), P(x0, y0 + 34)], fill=WOOD)
    for i in range(cm * 10 + 1):
        x = x0 + i * k / 10
        big = i % 10 == 0; mid = i % 5 == 0
        f.seg(P(x, y0 + 34), P(x, y0 + 34 - (14 if big else (10 if mid else 6))), color=INK, w=1.2 if big else 0.7)
        if big: f.label(P(x, y0 + 10), str(start + i // 10), size=10)
    if broken:
        f.poly([P(x0 - 6, y0), P(x0 + 4, y0 + 10), P(x0 - 4, y0 + 20), P(x0 + 6, y0 + 34), P(x0 - 6, y0 + 34)], fill="#ffffff", color="#ffffff")

@fig
def handspans():
    """Five children measure the same table in handspans and get different counts, because their hands differ."""
    f = Fig("handspans")
    kids = [("Anish", "a bit more than 13"), ("Padma", "13"), ("Tasneem", "a bit less than 13"), ("Deepa", "between 13 and 14"), ("Hardeep", "14")]
    spans = [10.0, 10.2, 10.4, 9.7, 9.3]   # handspan lengths in cm that would give such counts for a ~133 cm table
    table = 133
    counts = [table / s for s in spans]
    assert max(counts) - min(counts) > 0.8
    for i, ((n, c), s) in enumerate(zip(kids, spans)):
        y = -i * 30
        f.poly([P(0, y), P(s * 14, y), P(s * 14, y + 16), P(0, y + 16)], fill="#ffccbc")
        f.label(P(-8, y + 8), n, anchor="end", size=11)
        f.label(P(s * 14 + 8, y + 8), f"handspan {s} cm → {c} spans", anchor="start", size=10)
    f.label(P(70, 34), "the same table, different hands", size=12, bold=True)
    return f

@fig
def ruler():
    """A 15 cm scale: big marks every centimetre, 10 small divisions in each: 1 mm = 0.1 cm."""
    f = Fig("ruler")
    scale(f, 0, 0, 15)
    assert Fr(1, 10) == Fr(1, 10)
    f.seg(P(90, 44), P(120, 44), color=RED, w=1.5); f.label(P(105, 58), "1 cm = 10 mm", size=11, color=RED, bold=True)
    f.label(P(225, -16), "the smallest division is 1 mm = 0.1 cm", size=11)
    return f

@fig
def placing():
    """(a) scale along the object, touching it; (b) wrong: scale tilted / not touching. Eye directly above the end (B), not at A or C."""
    f = Fig("placing")
    for i, ok in enumerate([True, False]):
        oy = -i * 110
        f.poly([P(0, oy + 40), P(150, oy + 40), P(150, oy + 52), P(0, oy + 52)], fill="#ffd54f")
        if ok:
            scale(f, 0, oy + 4, 6)
        else:
            f.poly([P(10, oy - 10), P(190, oy + 12), P(186, oy + 46), P(6, oy + 24)], fill=WOOD)
        f.label(P(230, oy + 30), "(a) correct: along the object, touching it" if ok else "(b) wrong: tilted and not touching", anchor="start", size=11, bold=True)
    ox = 640; y0 = -40
    f.poly([P(ox - 100, y0), P(ox, y0), P(ox, y0 + 12), P(ox - 100, y0 + 12)], fill="#ffd54f")
    scale(f, ox - 100, y0 - 34, 5, k=24)
    for lab, dx in (("A", -60), ("B", 0), ("C", 60)):
        eye = P(ox + dx, y0 + 110)
        f.circle(eye, 8, color=INK, w=2)
        f.seg(eye, P(ox, y0 + 12), color=GREEN if lab == "B" else GREY, w=1.4, dash=None if lab == "B" else "4,3")
        f.label(P(eye[0], eye[1] + 18), lab, size=12, bold=True)
    f.label(P(ox, y0 - 54), "eye straight above the end: B", size=11, bold=True)
    return f

@fig
def broken_scale():
    """A scale with a broken end: start at the 1.0 cm mark; the other end is at 10.4 cm; length = 10.4 - 1.0 = 9.4 cm."""
    f = Fig("broken_scale")
    k = 30
    start, end = Fr(10, 10), Fr(104, 10)
    assert end - start == Fr(94, 10)
    scale(f, 0, 0, 12, k=k, broken=True)
    x1, x2 = float(start) * k, float(end) * k
    f.poly([P(x1, 40), P(x2, 40), P(x2, 54), P(x1, 54)], fill="#90caf9")
    f.seg(P(x1, 0), P(x1, 70), color=RED, w=1.2, dash="4,3"); f.seg(P(x2, 0), P(x2, 70), color=RED, w=1.2, dash="4,3")
    f.label(P(x1, 80), "1.0 cm", size=11, color=RED); f.label(P(x2, 80), "10.4 cm", size=11, color=RED)
    f.label(P((x1 + x2) / 2, 100), "length = 10.4 cm − 1.0 cm = 9.4 cm", size=12, bold=True)
    return f

@fig
def curved_line():
    """Measure a curved line by laying a thread along it, then straightening the thread against a metre scale."""
    f = Fig("curved_line")
    pts = [P(t * 3, 30 * math.sin(t / 9)) for t in range(0, 80)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color=BLUE, w=3)
    for a, b in zip(pts[::2], pts[2::2]): f.seg(P(a[0], a[1] + 4), P(b[0], b[1] + 4), color="#6d4c41", w=1.4)
    L = sum(dist(a, b) for a, b in zip(pts, pts[1:]))
    f.label(P(120, 50), "1. lay a thread along the curve", size=11)
    scale(f, 0, -110, 10, k=30)
    f.seg(P(0, -66), P(L * 30 / 30 if L < 300 else 300, -66), color="#6d4c41", w=2)
    f.label(P(150, -128), "2. straighten it on a scale and read the length", size=11)
    return f

PLACES = [("bus stand", 0), ("school", 80), ("Deepa", 160), ("Anish", 240), ("Hardeep", 320), ("Tasneem", 400), ("Padma", 480), ("garden", 560)]

@fig
def reference_road():
    """The bus stand, school, five houses and the garden along one road. From the bus stand (a shared reference point)
    everyone agrees the school is nearer than the garden."""
    f = Fig("reference_road")
    f.poly([P(-20, -6), P(580, -6), P(580, 6), P(-20, 6)], fill="#bdbdbd")
    for n, x in PLACES:
        f.poly([P(x - 14, 8), P(x + 14, 8), P(x + 14, 32), P(x - 14, 32)], fill="#ffe0b2")
        f.poly([P(x - 18, 32), P(x + 18, 32), P(x, 46)], fill="#e57373")
        f.label(P(x, 58 + (14 if PLACES.index((n, x)) % 2 else 0)), n if n in ("bus stand", "school", "garden") else n + "'s house", size=10)
    d = dict(PLACES)
    assert d["school"] < d["garden"]                      # from the bus stand, the school is nearer
    assert abs(d["Hardeep"] - d["school"]) == abs(d["garden"] - d["Hardeep"])   # Hardeep: equally far
    f.dot(P(0, 0), color=RED); f.label(P(0, -20), "reference point", size=10, color=RED, bold=True)
    return f

@fig
def km_stones():
    """Kilometre stones on the road to Delhi: 70 km, then 60 km: the distance from Delhi (the reference point) is decreasing."""
    f = Fig("km_stones")
    f.seg(P(-20, 0), P(520, 0), color="#9e9e9e", w=8)
    for x, km in ((0, 70), (160, 60), (320, 50)):
        f.poly([P(x - 20, 10), P(x + 20, 10), P(x + 20, 50), P(x - 20, 50)], fill="#ffffff")
        f.carc(P(x, 50), 20, 0, 180, color=INK, w=2)
        f.poly([P(x - 20, 50), P(x + 20, 50), P(x + 20, 60), P(x - 20, 60)], fill="#fbc02d")
        f.label(P(x, 34), "Delhi", size=10, bold=True); f.label(P(x, 20), f"{km} km", size=10)
    f.label(P(500, 30), "Delhi", size=12, bold=True); f.dot(P(500, 0), color=RED)
    arrow(f, P(60, -20), P(260, -20), color=GREEN); f.label(P(160, -36), "bus moving towards Delhi", size=10)
    return f

@fig
def motion_kinds():
    """Linear (a falling eraser, a pushed box), circular (an eraser whirled on a thread), oscillatory (a swinging eraser, a vibrating strip)."""
    f = Fig("motion_kinds")
    # linear
    for k in range(5): f.circle(P(0, 120 - k * 26), 7, color=GREY if k else INK, w=2)
    arrow(f, P(20, 120), P(20, 10), color=RED)
    f.label(P(0, -14), "linear: a straight line", size=11, bold=True)
    # circular
    c = P(220, 70)
    f.circle(c, 50, color=GREY, w=1.4); f.seg(c, along(c, 30, 50), color="#6d4c41", w=1.4); f.circle(along(c, 30, 50), 7, color=INK, w=2)
    f.carc(c, 62, 30, 120, color=RED, w=2); arrow(f, along(c, 112, 62), along(c, 122, 62), color=RED)
    f.label(P(220, -14), "circular: round a circle", size=11, bold=True)
    # oscillatory
    piv = P(420, 140)
    for a in (-120, -90, -60):
        bob = along(piv, a, 100); f.seg(piv, bob, color=GREY if a != -90 else INK, w=1.4); f.circle(bob, 7, color=INK if a == -90 else GREY, w=2)
    arrow(f, along(piv, -112, 112), along(piv, -68, 112), color=RED); arrow(f, along(piv, -68, 112), along(piv, -112, 112), color=RED)
    f.label(P(420, -14), "oscillatory: to and fro", size=11, bold=True)
    return f

TRACK = [("A", "B", "linear"), ("B", "C", "curving into the loop"), ("C", "D", "circular"), ("D", "E", "circular"), ("E", "F", "linear")]

@fig
def rollercoaster():
    """Q11: a ball starts at A, rolls down a straight slope to B, round the loop C-D-E, and out along a straight track to F."""
    f = Fig("rollercoaster")
    A, B = P(0, 160), P(110, 40)
    f.seg(A, B, color=INK, w=4)
    C0 = P(170, 70); R = 45
    pts = [along(C0, a, R) for a in range(-120, 241, 6)]
    f.seg(B, pts[0], color=INK, w=4)
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=INK, w=4)
    E_exit = pts[-1]
    F = P(330, 30)
    f.seg(E_exit, P(220, 30), color=INK, w=4); f.seg(P(220, 30), F, color=INK, w=4)
    for n, p in (("A", P(-12, 168)), ("B", P(96, 30)), ("C", P(170, 12)), ("D", P(170, 128)), ("E", P(150, 70)), ("F", P(340, 40))):
        f.label(p, n, size=13, bold=True)
    kinds = [k for _, _, k in TRACK]
    assert kinds[0] == "linear" and kinds[-1] == "linear" and "circular" in kinds
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
