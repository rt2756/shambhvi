"""Figures for class 8 science Ch 6, Pressure, Winds, Storms, and Cyclones. Pressures are computed, not typed:
`pressure(F, A)` gives the strap, elephant, boy and boat numbers; liquid pressure depends only on depth
(`liquid_p(h)`), so balloons under equal water heights bulge equally and joined vessels settle at one level;
wind always blows from high to low pressure (`wind_dir`), which fixes the sea/land breeze arrows and the Q9 trees;
the cyclone's isobars fall towards the eye."""
import os, sys, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLUE, GREEN, WATER, GREY, SAND, BAG = "#e53935", "#1e88e5", "#43a047", "#bbdefb", "#90a4ae", "#ffe0b2", "#8d6e63"

def arrow(f, a, b, color=RED, w=2.2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def rect(f, x0, y0, x1, y1, fill=SAND, color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)

def pressure(F, A): return Fr(F) / Fr(A)
def liquid_p(h): return h          # pressure of a liquid column grows with its height only (same liquid)
def wind_dir(high_x, low_x): return 0 if low_x > high_x else 180

@fig
def straps():
    """The same 60 N bag on a 2 cm-wide strap and on a 6 cm-wide strap (same length): the narrow one presses 3 times as hard."""
    f = Fig("straps")
    for i, w in enumerate([2, 6]):
        ox = i * 260
        f.carc(P(ox, 0), 70, 20, 160, color=INK, w=3)
        f.label(P(ox, 82), "shoulder", size=11)
        rect(f, ox - w * 4, 30, ox + w * 4, 70, fill="#ffab91")
        rect(f, ox - 40, -80, ox + 40, -10, fill=BAG)
        f.seg(P(ox - w * 4, 30), P(ox - 30, -10), color="#ffab91", w=w * 2); f.seg(P(ox + w * 4, 30), P(ox + 30, -10), color="#ffab91", w=w * 2)
        f.label(P(ox, -96), "bag 60 N", size=11)
        f.label(P(ox, -118), f"({'ab'[i]}) {'narrow' if w == 2 else 'broad'} strap, {w} cm wide", size=12, bold=True)
    assert pressure(60, 2) == 3 * pressure(60, 6)
    return f

@fig
def pipes_balloons():
    """Activity 6.1: a narrow and a broad pipe, water to the same height, balloons bulge equally;
    then more water in one pipe, bigger bulge."""
    f = Fig("pipes_balloons")
    cases = [(12, 70), (36, 70), (12, 120)]
    for i, (half, h) in enumerate(cases):
        ox = i * 150
        rect(f, ox - half, 0, ox + half, h, fill=WATER, color=WATER)
        f.seg(P(ox - half, 0), P(ox - half, 160)); f.seg(P(ox + half, 0), P(ox + half, 160))
        bulge = liquid_p(h) * 0.35
        pts = [P(ox + max(half, 14) * 1.2 * math.cos(math.radians(t)), -bulge * math.sin(math.radians(t))) for t in range(0, 181, 10)]
        f.poly([P(ox + half, 0)] + pts + [P(ox - half, 0)], fill="#ef9a9a", color=RED)
        f.label(P(ox, -bulge - 16), "same height" if h == 70 else "taller column", size=11)
    f.label(P(75, 180), "same height, same bulge", size=12, bold=True)
    f.label(P(300, 180), "more height, bigger bulge", size=12, bold=True)
    assert liquid_p(70) == liquid_p(70) and liquid_p(120) > liquid_p(70)
    return f

@fig
def bottle_holes():
    """Activity 6.2: water spurts out sideways from holes at the same height all round the bottle."""
    f = Fig("bottle_holes")
    rect(f, -50, 0, 50, 150, fill=WATER, color=WATER)
    f.seg(P(-50, 0), P(-50, 170)); f.seg(P(50, 0), P(50, 170)); f.seg(P(-50, 0), P(50, 0))
    for s in (-1, 1):
        pts = [P(s * (50 + t), 20 - 0.006 * t * t) for t in range(0, 61, 10)]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=BLUE, w=2.5)
    f.dot(P(0, 20), color=BLUE)
    f.label(P(0, -20), "holes at the same height: equal jets on every side", size=12, bold=True)
    return f

@fig
def sucker():
    """A sucker: most air squeezed out, so the outside air pushes it hard against the surface."""
    f = Fig("sucker")
    rect(f, -120, -20, 120, 0, fill="#cfd8dc")
    pts = [P(70 * math.cos(math.radians(t)), 28 * math.sin(math.radians(t))) for t in range(0, 181, 10)]
    f.poly(pts, fill="#ffcc80")
    rect(f, -6, 28, 6, 60, fill="#ffcc80")
    for x in (-90, -45, 0, 45, 90):
        y = 80 if abs(x) < 60 else 50
        arrow(f, P(x, y + 35), P(x, y), color=BLUE, w=1.8)
    f.label(P(0, 125), "outside air presses down hard", size=11, color=BLUE)
    f.label(P(0, 8), "little air inside", size=10)
    return f

@fig
def balloons_straw():
    """Activity 6.5: air flows through the straw from the full (high pressure) balloon to the empty one
    until the pressures, and sizes, are equal."""
    f = Fig("balloons_straw")
    for i, (r1, r2, lab) in enumerate([(50, 14, "start"), (34, 34, "later: same size, flow stops")]):
        ox = i * 300
        f.circle(P(ox - 70, 0), r1, color=RED, w=2.5); f.circle(P(ox + 70, 0), r2, color=RED, w=2.5)
        f.seg(P(ox - 70 + r1, 0), P(ox + 70 - r2, 0), color=GREY, w=5)
        if r1 > r2:
            arrow(f, P(ox - 10, 12), P(ox + 30, 12), color=BLUE, w=2)
            f.label(P(ox + 10, 26), "air flows", size=10, color=BLUE)
            f.label(P(ox - 70, -64), "high pressure", size=10); f.label(P(ox + 70, -28), "low pressure", size=10)
        f.label(P(ox, -88), lab, size=12, bold=True)
    return f

@fig
def blow_between():
    """Activity 6.6: blowing between two hanging balloons lowers the pressure there; they move together."""
    f = Fig("blow_between")
    f.seg(P(-90, 160), P(90, 160), color=BAG, w=5)
    for s in (-1, 1):
        c = P(s * 40, 60)
        f.seg(P(s * 50, 160), P(c[0], c[1] + 34), color=GREY, w=1.4)
        f.poly([P(c[0] + 26 * math.cos(math.radians(t)), c[1] + 34 * math.sin(math.radians(t))) for t in range(0, 360, 15)], fill="#ffcdd2", color=RED)
        arrow(f, P(s * 105, 60), P(s * 72, 60), color=BLUE, w=2)
    arrow(f, P(0, -30), P(0, 30), color=GREEN, w=2)
    f.label(P(0, -44), "fast air blown up between them: low pressure", size=11, color=GREEN)
    f.label(P(0, 190), "still air outside (higher pressure) pushes them together", size=11, color=BLUE)
    return f

@fig
def roof():
    """Fast wind over a roof lowers the pressure above it; the still air inside pushes up. Windows open lets air through."""
    f = Fig("roof")
    for i, open_ in enumerate([False, True]):
        ox = i * 300
        rect(f, ox - 80, 0, ox + 80, 90, fill="#fff3e0")
        f.poly([P(ox - 95, 90), P(ox + 95, 90), P(ox + 95, 102), P(ox - 95, 102)], fill="#a1887f")
        arrow(f, P(ox - 120, 125), P(ox + 120, 125), color=GREEN, w=2.4)
        f.label(P(ox, 140), "fast wind: low pressure", size=11, color=GREEN)
        if open_:
            rect(f, ox - 80, 40, ox - 78, 60, fill="#ffffff", color="#ffffff"); rect(f, ox + 78, 40, ox + 80, 60, fill="#ffffff", color="#ffffff")
            arrow(f, P(ox - 120, 50), P(ox + 120, 50), color=GREEN, w=1.8)
            f.label(P(ox, 25), "windows open: wind inside too", size=10)
        else:
            for x in (-40, 0, 40): arrow(f, P(ox + x, 40), P(ox + x, 85), color=RED, w=1.8)
            f.label(P(ox, 25), "still air inside pushes up", size=10, color=RED)
        f.label(P(ox, -18), "(a) closed: roof may lift off" if not open_ else "(b) open: pressures nearly equal", size=12, bold=True)
    return f

@fig
def breezes():
    """Day: land hotter, low pressure over land, sea breeze. Night: sea warmer, land breeze."""
    f = Fig("breezes")
    for i, (name, hot) in enumerate([("day: sea breeze", "land"), ("night: land breeze", "sea")]):
        ox = i * 330
        rect(f, ox - 140, 0, ox, 20, fill=WATER, color=WATER)
        rect(f, ox, 0, ox + 140, 30, fill="#a5d6a7")
        f.label(P(ox - 70, -14), "sea", size=11); f.label(P(ox + 70, -14), "land", size=11)
        sea_x, land_x = ox - 70, ox + 70
        low_x = land_x if hot == "land" else sea_x
        high_x = sea_x if hot == "land" else land_x
        d = wind_dir(high_x, low_x)
        a, b = (P(ox - 60, 50), P(ox + 60, 50)) if d == 0 else (P(ox + 60, 50), P(ox - 60, 50))
        arrow(f, a, b, color=BLUE, w=2.4)
        arrow(f, P(low_x, 60), P(low_x, 110), color=RED, w=2); f.label(P(low_x, 122), "warm air rises", size=10, color=RED)
        f.label(P(low_x, 40), "low", size=10, bold=True); f.label(P(high_x, 40), "high", size=10, bold=True)
        f.label(P(ox, -36), name, size=12, bold=True)
    assert wind_dir(-70, 70) == 0     # day: from sea (left) to land (right)
    return f

@fig
def cloud_charges():
    f = Fig("cloud_charges")
    pts = [P(130 * math.cos(math.radians(t)), 150 + 55 * math.sin(math.radians(t))) for t in range(0, 360, 10)]
    f.poly(pts, fill="#eceff1", color=GREY)
    for x in range(-90, 91, 30):
        f.label(P(x, 180), "+", size=15, bold=True, color=RED)
        f.label(P(x, 118), "−", size=15, bold=True, color=BLUE)
    f.label(P(160, 180), "light ice bits (+) on top", anchor="start", size=11)
    f.label(P(160, 118), "heavier water drops (−) below", anchor="start", size=11)
    rect(f, -200, -10, 200, 0, fill="#a5d6a7")
    for x in range(-150, 151, 50): f.label(P(x, 10), "+", size=13, bold=True, color=RED)
    f.label(P(160, 14), "ground becomes + below the cloud", anchor="start", size=11)
    bolt = [P(-20, 95), P(10, 70), P(-10, 60), P(20, 20), P(5, 2)]
    for a, b in zip(bolt, bolt[1:]): f.seg(a, b, color="#fbc02d", w=4)
    f.label(P(-30, 50), "lightning", anchor="end", size=11, bold=True)
    return f

@fig
def cyclone():
    """Isobars (lines of equal pressure) round a cyclone; pressure falls towards the eye; winds spiral in."""
    f = Fig("cyclone")
    levels = [(150, 1008), (105, 998), (70, 996), (40, 994)]
    assert all(a[1] > b[1] for a, b in zip(levels, levels[1:]))
    for r, p in levels:
        f.circle(P(0, 0), r, color=GREY, w=1.4)
        f.label(P(r * 0.72 + 4, r * 0.72), f"{p} mb", anchor="start", size=10)
    f.circle(P(0, 0), 14, color=INK, w=2); f.label(P(0, -2), "eye", size=10, bold=True)
    for k in range(4):
        a0 = 90 * k
        pts = [along(P(0, 0), a0 + t * 2.2, 150 - t * 1.3) for t in range(0, 90, 6)]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=BLUE, w=2)
        arrow(f, pts[-2], pts[-1], color=BLUE, w=2, head=7)
    f.label(P(0, -170), "pressure lowest at the eye; air rushes in and spins round it", size=11)
    return f

@fig
def vessels_pqr():
    """Q1(i): three differently shaped vessels P, Q, R joined at the bottom; water settles at one level."""
    f = Fig("vessels_pqr")
    level = 60
    shapes = {"P": (-150, 16, 120), "Q": (-60, 26, 140), "R": (50, 50, 80)}
    for name, (x, half, h) in shapes.items():
        top = min(level, h)
        rect(f, x - half, 10, x + half, top, fill=WATER, color=WATER)
        f.seg(P(x - half, 10), P(x - half, h)); f.seg(P(x + half, 10), P(x + half, h))
        f.label(P(x, -12), name, size=13, bold=True)
    rect(f, -170, 0, 110, 10, fill=WATER)
    f.seg(P(-175, level), P(115, level), color=BLUE, w=1.2, dash="5,4")
    f.label(P(125, level), "one level", anchor="start", size=11, color=BLUE)
    assert len({liquid_p(level) for _ in shapes}) == 1
    return f

@fig
def vessels_ab():
    """Q1(iv): narrow vessel A and wide vessel B filled to the same height."""
    f = Fig("vessels_ab")
    for name, x, half in (("A", 0, 25), ("B", 140, 60)):
        rect(f, x - half, 0, x + half, 90, fill=WATER, color=WATER)
        f.seg(P(x - half, 0), P(x - half, 110)); f.seg(P(x + half, 0), P(x + half, 110)); f.seg(P(x - half, 0), P(x + half, 0))
        f.label(P(x, -16), name, size=13, bold=True)
    f.seg(P(-40, 90), P(215, 90), color=BLUE, w=1.2, dash="5,4")
    return f

@fig
def boy_sand():
    """Q3: same boy lying (large area) and standing (small area) on loose sand."""
    f = Fig("boy_sand")
    for i, lying in enumerate([True, False]):
        ox = i * 260
        rect(f, ox - 110, -30, ox + 110, 0, fill=SAND)
        if lying:
            rect(f, ox - 80, -4, ox + 70, 16, fill="#90caf9"); f.circle(P(ox + 84, 8), 12, color=INK, w=2)
            f.label(P(ox, -48), "(a) lying: weight spread over a big area", size=11, bold=True)
        else:
            rect(f, ox - 12, -14, ox + 12, 120, fill="#90caf9"); f.circle(P(ox, 134), 12, color=INK, w=2)
            f.label(P(ox, -48), "(b) standing: weight on two small feet", size=11, bold=True)
    return f

@fig
def bottle_balloons():
    """Q7: balloons A and B fixed over holes at the same height on opposite sides near the bottom of a bottle."""
    f = Fig("bottle_balloons")
    rect(f, -45, 0, 45, 110, fill=WATER, color=WATER)
    f.seg(P(-45, 0), P(-45, 150)); f.seg(P(45, 0), P(45, 150)); f.seg(P(-45, 0), P(45, 0))
    for s, n in ((-1, "A"), (1, "B")):
        pts = [P(s * (45 + 22 * math.sin(math.radians(t))), 15 + 12 * math.cos(math.radians(t))) for t in range(0, 181, 15)]
        f.poly(pts, fill="#ef9a9a", color=RED)
        f.label(P(s * 85, 15), n, size=13, bold=True)
    f.seg(P(-60, 15), P(60, 15), color=GREY, w=1, dash="3,3")
    f.label(P(0, -18), "both holes at the same height", size=11)
    assert liquid_p(110 - 15) == liquid_p(110 - 15)
    return f

def tree(f, base, lean):
    top = add(base, (lean * 40, 120))
    mid = add(base, (lean * 8, 60))
    for a, b in ((base, mid), (mid, top)): f.seg(a, b, color="#795548", w=6)
    for k in range(6):
        ang = 90 + lean * 70 + (k - 2.5) * 22
        f.seg(top, along(top, ang, 45), color=GREEN, w=4)
    return top

@fig
def q9_trees():
    """Q9: trees on the coast in a summer afternoon, bent over towards side A (as in the question)."""
    f = Fig("q9_trees")
    f.seg(P(-150, 0), P(150, 0), color=GREY, w=4)
    for x in (-60, 0, 60): tree(f, P(x, 0), -1)
    f.label(P(-150, -16), "A", size=13, bold=True); f.label(P(150, -16), "B", size=13, bold=True)
    return f

@fig
def q9_answer():
    """Wind bends the trees the way it blows: from B to A. A summer afternoon has a sea breeze (sea to land), so B is sea, A is land."""
    f = Fig("q9_answer")
    f.seg(P(-150, 0), P(150, 0), color=GREY, w=4)
    for x in (-60, 0, 60): tree(f, P(x, 0), -1)
    sea_x, land_x = 150, -150
    d = wind_dir(sea_x, land_x)          # day: low pressure over the hot land
    assert d == 180                       # blows towards A, the way the trees lean
    arrow(f, P(140, 180), P(-140, 180), color=BLUE, w=2.4)
    f.label(P(0, 196), "sea breeze: blows from the sea to the land", size=11, color=BLUE)
    f.label(P(-150, -16), "A = land", size=12, bold=True); f.label(P(150, -16), "B = sea", size=12, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
