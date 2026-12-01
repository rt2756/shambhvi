"""Figures for class 9 science Ch 2, Cell: the building block of life. All drawn from our own coordinates.
The size ladder places each object at log10(size) on the axis (asserted), with the eye / light microscope / electron
microscope limits marked; the field-of-view picture fits exactly 25 cells across a 5 mm (5000 um) field (asserted 200 um
each); the tonicity picture draws each cell's size from where water moves (in, none, out: asserted from the solute
comparison); mitosis and meiosis count chromosomes in every cell (asserted 4 -> 4+4, and 4 -> 2+2 -> 2+2+2+2)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLUE, GREEN, GREY, PURPLE, ORANGE = "#e53935", "#1e88e5", "#43a047", "#90a4ae", "#8e24aa", "#ef6c00"
WALL, MEMB, CYTO = "#a1887f", "#5d4037", "#f1f8e9"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def ellipse(c, rx, ry, rot=0, n=48):
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        r = math.radians(rot)
        out.append(P(c[0] + x * math.cos(r) - y * math.sin(r), c[1] + x * math.sin(r) + y * math.cos(r)))
    return out

def blob(f, c, rx, ry, fill, color=INK, rot=0):
    f.poly(ellipse(c, rx, ry, rot), fill=fill, color=color)

def rrect(x0, y0, x1, y1, r=18, n=6):
    pts = []
    for (cx, cy, a0) in ((x1 - r, y0 + r, 270), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(n + 1): pts.append(along(P(cx, cy), a0 + 90 * k / n, r))
    return pts

def box(f, c, text, w=150, h=30, fill="#ffffff", size=11):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

def pointer(f, tip, lab, side, dy=0, length=70, size=11):
    """Label line from a part (tip) out to the left or right edge."""
    end = add(tip, (-length if side == "L" else length, dy))
    f.seg(tip, end, color=GREY, w=1.2); f.dot(tip, color=INK)
    f.label(add(end, (-4 if side == "L" else 4, -4)), lab, anchor="end" if side == "L" else "start", size=size)

# ---------------------------------------------------------------- sizes
SIZES = [("atom", 1e-10), ("small molecule", 1e-9), ("ribosome", 2.5e-8), ("virus", 1e-7), ("bacterium", 2e-6),
         ("mitochondrion", 2e-6), ("nucleus", 1e-5), ("typical plant/animal cell", 5e-5), ("onion peel cell", 2e-4),
         ("amoeba", 5e-4), ("fish egg", 1.5e-3), ("hen's egg", 5e-2), ("you", 1.5)]

@fig
def size_ladder():
    """Sizes on a 'times 10' scale from 0.1 nm to 1 m, and what can see them."""
    f = Fig("size_ladder")
    k = 46   # pixels per power of ten
    def X(m): return (math.log10(m) + 10) * k
    f.seg(P(0, 0), P(X(10), 0), w=2)
    for e, lab in [(-10, "0.1 nm"), (-9, "1 nm"), (-8, "10 nm"), (-7, "100 nm"), (-6, "1 µm"), (-5, "10 µm"), (-4, "100 µm"),
                   (-3, "1 mm"), (-2, "1 cm"), (-1, "10 cm"), (0, "1 m")]:
        f.seg(P(X(10 ** e), -5), P(X(10 ** e), 5)); f.label(P(X(10 ** e), -20), lab, size=10)
    for i, (n, m) in enumerate(SIZES):
        x = X(m); assert abs(x / k - 10 - math.log10(m)) < 1e-9
        h = 26 + 18 * (i % 4)
        f.seg(P(x, 0), P(x, h), color=GREY, w=1); f.dot(P(x, 0), color=RED)
        f.label(P(x, h + 6), n, size=9)
    for lo, lab, col, y in [(1e-4, "unaided eye: about 0.1 mm and bigger", GREEN, -44), (2e-7, "light microscope: down to about 0.2 µm", BLUE, -64),
                            (1e-10, "electron microscope: down to about 0.1 nm", PURPLE, -84)]:
        arrow(f, P(X(lo), y), P(X(10), y), color=col, w=3); f.seg(P(X(lo), y - 6), P(X(lo), y + 6), color=col, w=3)
        f.label(P(X(lo) + 6, y - 14), lab, anchor="start", size=10, color=col, bold=True)
    return f

@fig
def field_of_view():
    """Activity: a 5 mm (5000 um) field of view with 25 onion cells across it, so each cell is about 200 um."""
    f = Fig("field_of_view")
    D_um, n = 5000, 25
    size = D_um / n; assert size == 200
    R = 150; c = P(0, 0)
    f.poly(ellipse(c, R, R), fill="#fffde7", color=INK)
    cw = 2 * R / n
    for i in range(n):
        x = -R + i * cw
        f.poly([P(x, -9), P(x + cw, -9), P(x + cw, 9), P(x, 9)], fill="#c5e1a5", color="#558b2f")
    for y in (-27, 27):
        for i in range(n):
            x = -R + i * cw
            if dist(c, P(x, y)) < R - 4 and dist(c, P(x + cw, y)) < R - 4:
                f.poly([P(x, y - 9), P(x + cw, y - 9), P(x + cw, y + 9), P(x, y + 9)], fill="#dcedc8", color="#9ccc65")
    arrow(f, P(0, -R - 22), P(R, -R - 22), color=BLUE); arrow(f, P(0, -R - 22), P(-R, -R - 22), color=BLUE)
    f.label(P(0, -R - 42), "field of view: 5 mm = 5000 µm", size=12, color=BLUE, bold=True)
    f.label(P(0, R + 16), "25 cells across one diameter → 5000 ÷ 25 = 200 µm each", size=12, bold=True)
    return f

# ---------------------------------------------------------------- osmosis
SOLUTIONS = [("isotonic", 1.0, 1.0), ("hypotonic", 0.3, 1.0), ("hypertonic", 3.0, 1.0)]   # outside vs inside solute

def water_moves(outside, inside):
    if abs(outside - inside) < 1e-9: return "none"
    return "in" if outside < inside else "out"   # water goes to the side with MORE solute

@fig
def tonicity():
    """An animal cell in three kinds of solution: same size, swells, shrinks."""
    f = Fig("tonicity")
    for i, (name, out, inn) in enumerate(SOLUTIONS):
        cx = i * 230; c = P(cx, 0)
        f.poly([P(cx - 100, -95), P(cx + 100, -95), P(cx + 100, 95), P(cx - 100, 95)], fill="#e3f2fd", color=GREY)
        mv = water_moves(out, inn)
        r = {"none": 45, "in": 62, "out": 30}[mv]
        assert (mv == "in") == (out < inn) and (mv == "out") == (out > inn)
        blob(f, c, r, r * 0.9, "#ffcdd2", color=RED)
        for a in (20, 140, 260):
            p_out, p_in = along(c, a, r + 34), along(c, a, r + 6)
            if mv == "in": arrow(f, p_out, p_in, color=BLUE)
            elif mv == "out": arrow(f, p_in, p_out, color=BLUE)
            else:
                arrow(f, along(p_out, a + 90, 6), along(p_in, a + 90, 6), color=BLUE, w=1.4); arrow(f, along(p_in, a - 90, 6), along(p_out, a - 90, 6), color=BLUE, w=1.4)
        f.label(P(cx, 112), name, size=13, bold=True)
        f.label(P(cx, -112), {"none": "same in and out: no change", "in": "water moves in: cell swells", "out": "water moves out: cell shrinks"}[mv], size=10)
        f.label(P(cx, -128), {"none": "outside = inside", "in": "outside weaker than inside", "out": "outside stronger than inside"}[mv], size=10, color=GREY)
    return f

@fig
def potato_osmosis():
    """Activity: potato pieces in plain water (swells) and 20% salt solution (shrinks)."""
    f = Fig("potato_osmosis")
    for i, (lab, fill, grow) in enumerate([("A: plain water", "#e3f2fd", 1.15), ("B: 20% salt solution", "#fff3e0", 0.8)]):
        x = i * 240
        f.poly([P(x - 80, 0), P(x + 80, 0), P(x + 90, 160), P(x - 90, 160)], fill="#ffffff", color=GREY)
        f.poly([P(x - 82, 2), P(x + 82, 2), P(x + 88, 120), P(x - 88, 120)], fill=fill, color=fill)
        f.poly(rrect(x - 30, 30, x + 30, 80, 12), fill="#fff59d", color=GREY)
        s = grow
        f.poly(rrect(x - 30 * s, 55 - 25 * s, x + 30 * s, 55 + 25 * s, 12), fill="#fdd835", color=INK)
        for a in (0, 180):
            p, q = along(P(x, 55), a, 30 * s + 26), along(P(x, 55), a, 30 * s + 4)
            arrow(f, p, q, color=BLUE) if grow > 1 else arrow(f, q, p, color=BLUE)
        f.label(P(x, -18), lab, size=12, bold=True)
        f.label(P(x, -36), "water moves in: piece swells, gets heavier" if grow > 1 else "water moves out: piece shrinks, gets lighter", size=10)
    f.label(P(120, 178), "pale outline = size at the start", size=10, color=GREY)
    return f

@fig
def membrane():
    """Fluid-mosaic model: lipid bilayer (heads out, tails in) with proteins set into it like tiles."""
    f = Fig("membrane")
    proteins = [(95, 34, "#ce93d8"), (255, 22, "#80cbc4"), (380, 30, "#ffcc80")]
    for side, y, s in (("top", 22, -1), ("bottom", -22, 1)):
        for k in range(30):
            x = k * 16 + 8
            if any(abs(x - px) < w for px, w, _ in proteins): continue
            f.seg(P(x - 3, y), P(x - 3, y + s * 18), color="#bcaaa4", w=1.4); f.seg(P(x + 3, y), P(x + 3, y + s * 18), color="#bcaaa4", w=1.4)
            f.poly(ellipse(P(x, y), 7, 7, n=16), fill="#4fc3f7", color="#0288d1")
    for px, w, col in proteins:
        f.poly(ellipse(P(px, 0), w, 44 if w > 25 else 34, n=32), fill=col, color=INK)
    f.poly(ellipse(P(255, 0), 6, 34, n=20), fill="#e0f2f1", color="#26a69a")
    arrow(f, P(255, 70), P(255, 40), color=BLUE); f.label(P(255, 78), "water / small substances pass", size=10, color=BLUE)
    pointer(f, P(8, 22), "water-loving head", "L", 18)
    pointer(f, P(8, 8), "water-hating tails", "L", -10)
    pointer(f, P(472, 0), "lipid bilayer: 7–10 nm thick", "R", 0, length=40)
    f.label(P(95, -62), "protein (gatekeeper)", size=10); f.label(P(380, -62), "protein", size=10)
    f.label(P(240, -84), "outside the cell above · cytoplasm below · molecules can slide sideways (fluid)", size=10, color=GREY)
    return f

@fig
def plasmolysis():
    """Plant cell in water vs strong sugar solution (membrane pulls away from the wall), and a cheek cell that just shrinks."""
    f = Fig("plasmolysis")
    for i, (lab, shrink) in enumerate([("plant cell in water", False), ("plant cell in 20% sugar", True), ("cheek cell in 20% sugar", None)]):
        x = i * 200
        if shrink is None:
            blob(f, P(x, 0), 36, 26, "#ffcdd2", color=RED); f.poly(ellipse(P(x, 0), 62, 44), fill="none", color="#e0e0e0")
            blob(f, P(x, 0), 36, 26, "#ffcdd2", color=RED); blob(f, P(x - 5, 2), 8, 8, "#7e57c2")
            f.label(P(x, -66), "no wall: whole cell shrinks", size=10)
        else:
            f.poly(rrect(x - 70, -50, x + 70, 50, 10), fill="#d7ccc8", color=WALL)
            if shrink:
                f.poly(rrect(x - 63, -43, x + 63, 43, 8), fill="#e3f2fd", color="#e3f2fd")
                blob(f, P(x, 0), 38, 26, "#c5e1a5", color=MEMB)
                f.label(P(x, -66), "wall keeps its shape; contents pull away", size=10)
            else:
                f.poly(rrect(x - 63, -43, x + 63, 43, 8), fill="#c5e1a5", color=MEMB)
                f.label(P(x, -66), "membrane pressed against wall", size=10)
            blob(f, P(x - 18, 6), 9, 9, "#7e57c2")
        f.label(P(x, 66), lab, size=12, bold=True)
    return f

# ---------------------------------------------------------------- the three cells
def plant_cell(f, ox=0, oy=0, labels=True, letters=None):
    T = lambda x, y: P(ox + x, oy + y)
    f.poly(rrect(ox - 120, oy - 150, ox + 120, oy + 150, 22), fill="#a5d6a7", color=WALL)            # wall
    f.poly(rrect(ox - 110, oy - 140, ox + 110, oy + 140, 16), fill=CYTO, color=MEMB)                 # membrane + cytoplasm
    f.poly(ellipse(T(35, -45), 58, 82), fill="#bbdefb", color="#64b5f6")                             # vacuole
    blob(f, T(-50, 50), 38, 38, "#d1c4e9", color=PURPLE); blob(f, T(-50, 50), 12, 12, "#7e57c2", color=PURPLE)   # nucleus
    for k in range(4): f.carc(T(-50, 50), 48 + 8 * k, 20, 120, color="#ab47bc", w=1.4)              # ER
    for x, y in ((-12, 95), (8, 82), (-2, 70), (18, 98)): f.dot(T(x, y), color="#6d4c41")              # ribosomes
    for k in range(4): f.carc(T(-75, -45), 18 + 6 * k, 200, 340, color="#ef6c00", w=2.4)             # golgi
    blob(f, T(70, 105), 26, 12, "#66bb6a", color="#2e7d32", rot=-20)                                  # chloroplast
    blob(f, T(-75, -110), 26, 12, "#66bb6a", color="#2e7d32", rot=15)
    blob(f, T(-80, 0), 20, 9, "#ffab91", color="#d84315", rot=60)                                     # mitochondrion
    for k in range(3): f.seg(T(-85 + 4 * k, -10 + 6 * k), T(-75 + 4 * k, -4 + 6 * k), color="#d84315", w=1)
    parts = {"cell wall": (T(120, 0), "R"), "cell membrane": (T(110, -110), "R"), "vacuole": (T(60, -45), "R"),
             "chloroplast": (T(80, 108), "R"), "nucleus": (T(-50, 50), "L"), "endoplasmic reticulum": (T(-90, 95), "L"),
             "mitochondrion": (T(-80, 0), "L"), "Golgi apparatus": (T(-75, -63), "L"), "cytoplasm": (T(-10, -120), "L"),
             "ribosome": (T(-2, 70), "R")}
    if labels:
        for name, (tip, side) in parts.items():
            pointer(f, tip, name, side, 0, length=(80 if side == "L" else 70) + (abs(tip[0] - ox) < 100) * (120 - abs(tip[0] - ox)), size=10)
    if letters:
        for (name, lt) in letters:
            tip, side = parts[name]
            pointer(f, tip, lt, side, 0, length=60 + (120 - abs(tip[0] - ox)), size=13)
    return parts

@fig
def plant_cell_fig():
    f = Fig("plant_cell"); plant_cell(f); f.label(P(0, -172), "a plant cell (as seen with an electron microscope, simplified)", size=11, bold=True); return f

@fig
def animal_cell():
    f = Fig("animal_cell")
    f.poly(ellipse(P(0, 0), 140, 110), fill=CYTO, color=MEMB)
    blob(f, P(-15, 15), 36, 36, "#d1c4e9", color=PURPLE); blob(f, P(-15, 15), 11, 11, "#7e57c2", color=PURPLE)
    for k in range(3): f.carc(P(-15, 15), 46 + 8 * k, 30, 150, color="#ab47bc", w=1.4)
    for k in range(4): f.carc(P(60, -30), 18 + 6 * k, 200, 340, color="#ef6c00", w=2.4)
    blob(f, P(-80, -45), 20, 9, "#ffab91", color="#d84315", rot=30); blob(f, P(85, 40), 20, 9, "#ffab91", color="#d84315", rot=-40)
    blob(f, P(10, -70), 12, 12, "#fff176", color="#f9a825"); blob(f, P(-90, 30), 10, 10, "#bbdefb", color="#64b5f6")
    for x, y in ((20, 70), (35, 62), (-50, 75), (40, 0)): f.dot(P(x, y), color="#6d4c41")
    for name, tip, side, dy in [("cell membrane", P(140, 0), "R", 0), ("nucleus", P(-15, 15), "L", -12), ("Golgi apparatus", P(60, -50), "R", 0),
                            ("mitochondrion", P(-80, -45), "L", 0), ("lysosome", P(10, -70), "R", -8), ("small vacuole", P(-90, 30), "L", 12),
                            ("endoplasmic reticulum", P(-15, 75), "L", 0), ("ribosome", P(40, 0), "R", 28), ("cytoplasm", P(60, 75), "R", 0)]:
        L = 70 + max(0, 140 - abs(tip[0]))
        pointer(f, tip, name, side, dy, length=L, size=10)
    f.label(P(0, -132), "an animal cell: no cell wall, no plastids, no big central vacuole", size=11, bold=True)
    return f

@fig
def bacterial_cell():
    f = Fig("bacterial_cell")
    f.poly(rrect(-140, -55, 140, 55, 50), fill="#e0e0e0", color=WALL)
    f.poly(rrect(-130, -45, 130, 45, 42), fill="#fff8e1", color=MEMB)
    pts = [P(-50 + 100 * k / 30, 12 * math.sin(k * 1.3) + 8 * math.cos(k * 0.7)) for k in range(31)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color=PURPLE, w=2)
    for x, y in ((70, 20), (85, -10), (-80, 15), (-90, -20), (40, -30)): f.dot(P(x, y), color="#6d4c41")
    p = P(140, 0)
    for k in range(20): f.seg(add(p, (k * 4, 6 * math.sin(k))), add(p, ((k + 1) * 4, 6 * math.sin(k + 1))), color=INK, w=1.6)
    for name, tip, side, dy in [("cell wall", P(-140, 0), "L", 0), ("cell membrane", P(-130, -30), "L", -20), ("nucleoid (DNA, no membrane round it)", P(0, 10), "R", 70),
                                ("ribosome", P(85, -10), "R", -60), ("tail for moving", P(200, 0), "R", 0), ("cytoplasm", P(-100, 10), "L", 30)]:
        pointer(f, tip, name, side, dy, length=50 if abs(tip[0]) > 120 else 60, size=10)
    f.label(P(0, -100), "a bacterial cell (prokaryotic): 1 to 10 µm long", size=11, bold=True)
    return f

QUIZ = [("mitochondrion", "(a)"), ("nucleus", "(b)"), ("Golgi apparatus", "(c)"), ("chloroplast", "(d)"),
        ("cell membrane", "(e)"), ("cell wall", "(f)"), ("vacuole", "(g)")]

@fig
def cell_quiz():
    """For Exercise 3: the plant cell with seven parts lettered (a) to (g)."""
    f = Fig("cell_quiz")
    parts = plant_cell(f, labels=False, letters=QUIZ)
    assert len({n for n, _ in QUIZ}) == 7 and all(n in parts for n, _ in QUIZ)
    return f

# ---------------------------------------------------------------- organelles
@fig
def mito_chloro():
    """Mitochondrion (folded inner membrane = cristae) and chloroplast (stacked discs in stroma): both have two membranes, own DNA and ribosomes."""
    f = Fig("mito_chloro")
    blob(f, P(0, 0), 120, 55, "#ffccbc", color="#bf360c")
    blob(f, P(0, 0), 110, 46, "#ffe0b2", color="#d84315")
    for k in range(7):
        x = -84 + k * 28; up = k % 2 == 0
        y0 = -46 if up else 46
        f.seg(P(x - 6, y0 * 0.95), P(x - 6, y0 * 0.95 + (30 if up else -30)), color="#d84315", w=2)
        f.seg(P(x + 6, y0 * 0.95), P(x + 6, y0 * 0.95 + (30 if up else -30)), color="#d84315", w=2)
        f.carc(P(x, y0 * 0.95 + (30 if up else -30)), 6, 0 if up else 180, 180 if up else 360, color="#d84315", w=2)
    f.dot(P(40, 4), color=PURPLE); f.dot(P(-50, -6), color="#6d4c41")
    pointer(f, P(-120, 0), "outer membrane (smooth)", "L", 30, 40, size=10)
    pointer(f, P(-110, -10), "inner membrane", "L", -20, 30, size=10)
    pointer(f, P(-84, -16), "cristae (folds: more surface)", "L", -28, 50, size=10)
    f.label(P(0, -78), "mitochondrion: releases energy from food (respiration)", size=11, bold=True)
    cx = 380
    blob(f, P(cx, 0), 120, 55, "#c8e6c9", color="#1b5e20"); blob(f, P(cx, 0), 110, 46, "#e8f5e9", color="#2e7d32")
    for sx in (-60, -10, 40):
        for k in range(4): f.poly([P(cx + sx, -16 + 8 * k), P(cx + sx + 30, -16 + 8 * k), P(cx + sx + 30, -10 + 8 * k), P(cx + sx, -10 + 8 * k)], fill="#43a047", color="#1b5e20")
    for a, b in ((-30, -10), (20, 40)): f.seg(P(cx + a, 0), P(cx + b, 0), color="#1b5e20", w=1.4)
    pointer(f, P(cx + 120, 0), "two membranes", "R", 30, 30, size=10)
    pointer(f, P(cx + 55, 14), "discs with chlorophyll", "R", 50, 90, size=10)
    pointer(f, P(cx + 70, -30), "stroma (fluid; stores sugar, starch)", "R", -20, 60, size=10)
    f.label(P(cx, -78), "chloroplast: makes food using sunlight", size=11, bold=True)
    return f

@fig
def secretion_path():
    """Exercise 14: proteins made on RER ribosomes, lipids made in SER, both sent through the Golgi to the cell membrane."""
    f = Fig("secretion_path")
    steps = [("ribosomes on RER\nmake proteins", "#e1bee7"), ("SER makes lipids", "#f3e5f5"), ("vesicle", "#fff9c4"), ("Golgi apparatus\nsorts and packs", "#ffe0b2"),
             ("vesicle", "#fff9c4"), ("cell membrane\n(vesicle joins it)", "#c8e6c9")]
    box(f, P(0, 30), "RER: ribosomes make proteins", w=200, fill="#e1bee7", size=10)
    box(f, P(0, -30), "SER: makes lipids", w=200, fill="#f3e5f5", size=10)
    box(f, P(220, 0), "vesicle", w=90, fill="#fff9c4", size=10)
    box(f, P(380, 0), "Golgi: sorts, packs", w=150, fill="#ffe0b2", size=10)
    box(f, P(540, 0), "vesicle", w=90, fill="#fff9c4", size=10)
    box(f, P(700, 0), "cell membrane", w=140, fill="#c8e6c9", size=10)
    arrow(f, P(100, 30), P(175, 6)); arrow(f, P(100, -30), P(175, -6))
    for a, b in ((265, 305), (455, 495), (585, 630)): arrow(f, P(a, 0), P(b, 0))
    f.label(P(350, -52), "new membrane is built from the proteins and lipids these vesicles carry", size=10, color=GREY)
    assert len(steps) == 6
    return f

# ---------------------------------------------------------------- division
def chromo_cell(f, c, n_pairs_full, r=34, col=("#e53935", "#1e88e5"), pairs=True):
    """Cell with chromosomes: 'pairs' True draws both of each pair (2n); False draws one of each (n)."""
    blob(f, c, r, r * 0.85, "#fffde7", color=MEMB)
    count = 0
    shapes = [(-12, 6, 12), (10, 6, 8)]   # (x, y, length) for chromosome type 1 and 2
    for t, (x, y, L) in enumerate(shapes[:n_pairs_full]):
        for k in range(2 if pairs else 1):
            px = c[0] + x + 6 * k; py = c[1] + y - 12 * t
            f.seg(P(px, py - L / 2), P(px, py + L / 2), color=col[k] if pairs else col[t % 2], w=4); count += 1
    return count

@fig
def mitosis_meiosis():
    f = Fig("mitosis_meiosis")
    # mitosis
    n0 = chromo_cell(f, P(0, 0), 2)
    a = chromo_cell(f, P(150, 45), 2); b = chromo_cell(f, P(150, -45), 2)
    assert n0 == a == b == 4
    arrow(f, P(40, 8), P(110, 40)); arrow(f, P(40, -8), P(110, -40))
    f.label(P(75, 105), "MITOSIS: one division", size=12, bold=True)
    f.label(P(75, -100), "2 identical cells, 4 chromosomes each (same as parent)", size=10)
    # meiosis
    ox = 360
    m0 = chromo_cell(f, P(ox, 0), 2)
    h = [chromo_cell(f, P(ox + 130, y), 2, pairs=False) for y in (50, -50)]
    q = [chromo_cell(f, P(ox + 260, y), 2, pairs=False, r=26) for y in (90, 30, -30, -90)]
    assert m0 == 4 and h == [2, 2] and q == [2, 2, 2, 2]
    arrow(f, P(ox + 40, 8), P(ox + 92, 44)); arrow(f, P(ox + 40, -8), P(ox + 92, -44))
    for y0, ys in ((50, (90, 30)), (-50, (-30, -90))):
        for y in ys: arrow(f, P(ox + 168, y0), P(ox + 228, y))
    f.label(P(ox + 130, 140), "MEIOSIS: two divisions", size=12, bold=True)
    f.label(P(ox + 130, -140), "4 cells (gametes), 2 chromosomes each = half", size=10)
    f.label(P(ox + 65, -70), "1st: number halves", size=9, color=GREY); f.label(P(ox + 200, 125), "2nd: like mitosis", size=9, color=GREY)
    return f

@fig
def potato_cups():
    """Exercise 10: four potato cups standing in water; water gathers only in the raw cups with sugar or salt."""
    f = Fig("potato_cups")
    cups = [("A: empty", None, False), ("B: sugar", "sugar", False), ("C: salt", "salt", False), ("D: boiled + sugar", "sugar", True)]
    for i, (lab, solute, boiled) in enumerate(cups):
        x = i * 170
        f.poly([P(x - 70, -40), P(x + 70, -40), P(x + 70, 60), P(x - 70, 60)], fill="#ffffff", color=GREY)
        f.poly([P(x - 69, -39), P(x + 69, -39), P(x + 69, 20), P(x - 69, 20)], fill="#e3f2fd", color="#e3f2fd")
        f.poly([P(x - 40, -30), P(x + 40, -30), P(x + 40, 40), P(x - 40, 40)], fill="#d7ccc8" if boiled else "#fff59d", color=INK)
        f.poly([P(x - 22, -5), P(x + 22, -5), P(x + 22, 40), P(x - 22, 40)], fill="#ffffff", color=INK)
        gathers = solute is not None and not boiled
        if solute: f.label(P(x, 30), solute, size=9)
        if gathers:
            f.poly([P(x - 22, -5), P(x + 22, -5), P(x + 22, 15), P(x - 22, 15)], fill="#90caf9", color="#90caf9")
            arrow(f, P(x - 55, -20), P(x - 25, 0), color=BLUE, w=1.6)
        f.label(P(x, -58), lab, size=11, bold=True)
        f.label(P(x, -74), "water gathers" if gathers else "stays dry", size=10, color=BLUE if gathers else GREY)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
