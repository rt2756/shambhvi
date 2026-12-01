"""Figures for class 9 science Ch 3, Tissues in action. Drawn from our own coordinates and our own numbers.
The onion-root graph uses our own measurements (jar B stops growing once its tips are cut on day 3: asserted flat);
the tree-ring picture has one ring per year (asserted equal to the age); the teak graph plots the exercise table
(diameter and ring count against age, rings asserted equal to age); blood is drawn 55 : 45 plasma to cells (asserted);
the cutting picture shows a node only on cutting B (asserted)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "3")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def axes(f, x0, y0, W, H, xmax, ymax, xstep, ystep, xlab, ylab, size=10):
    f.seg(P(x0, y0), P(x0 + W, y0)); f.seg(P(x0, y0), P(x0, y0 + H))
    for v in range(0, xmax + 1, xstep):
        x = x0 + W * v / xmax; f.seg(P(x, y0 - 4), P(x, y0 + 4)); f.label(P(x, y0 - 18), str(v), size=size)
    k = 0
    while k * ystep <= ymax + 1e-9:
        v = k * ystep; y = y0 + H * v / ymax
        f.seg(P(x0 - 4, y), P(x0 + 4, y)); f.seg(P(x0, y), P(x0 + W, y), color="#eceff1", w=1)
        f.label(P(x0 - 8, y - 4), (f"{v:g}"), anchor="end", size=size); k += 1
    f.label(P(x0 + W / 2, y0 - 38), xlab, size=11, bold=True)
    f.label(P(x0, y0 + H + 16), ylab, size=11, bold=True)
    return lambda vx, vy: P(x0 + W * vx / xmax, y0 + H * vy / ymax)

ROOT_A = [1.0, 2.0, 3.0, 3.9, 4.8, 5.6, 6.4]
ROOT_B = [1.0, 2.0, 3.0, 2.0, 2.0, 2.0, 2.0]   # 1 cm cut off on day 3, then no growth

@fig
def root_growth():
    f = Fig("root_growth")
    assert len(set(ROOT_B[3:])) == 1 and ROOT_B[3] == ROOT_B[2] - 1.0
    T = axes(f, 0, 0, 420, 260, 7, 7, 1, 1, "day", "root length (cm)")
    for data, col, lab in ((ROOT_A, GREEN, "jar A: tips left alone"), (ROOT_B, RED, "jar B: 1 cm of tips cut on day 3")):
        pts = [T(d + 1, v) for d, v in enumerate(data)]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=col, w=2.4)
        for p in pts: f.dot(p, color=col)
        f.label(add(pts[-1], (8, -4)), lab, anchor="start", size=10, color=col, bold=True)
    f.seg(T(3, 3.0), T(3, 2.0), color=RED, w=1.4, dash="4,3"); f.label(add(T(3, 2.5), (-6, 0)), "cut", anchor="end", size=10, color=RED)
    return f

def leaf(f, p, a, L=34, col="#66bb6a"):
    tip = along(p, a, L); m = along(p, a, L / 2)
    f.poly([p, along(m, a + 90, L / 4), tip, along(m, a - 90, L / 4)], fill=col, color="#2e7d32")

@fig
def meristems():
    """Where the three meristems are: apical (shoot and root tips), lateral (a ring inside the stem), intercalary (at nodes, e.g. grass)."""
    f = Fig("meristems")
    f.seg(P(-160, 0), P(160, 0), color="#8d6e63", w=2)
    f.seg(P(0, -150), P(0, 190), color="#6d4c41", w=6)
    for y, a in ((60, 30), (100, 150), (140, 35)): leaf(f, P(0, y), a)
    for a in (-60, -100, -125): f.seg(P(0, -60), along(P(0, -60), a, 60), color="#6d4c41", w=2)
    for c in (P(0, 190), P(0, -150)): blob(f, c, 9, 9, "#ef5350", color=RED)
    pointer(f, P(0, 190), "shoot apical meristem: grows in length", "R", 0, 40)
    pointer(f, P(0, -150), "root apical meristem: grows in length", "R", 0, 40)
    # stem cross-section inset
    c = P(-230, 120); R = 50
    f.poly(ellipse(c, R, R), fill="#d7ccc8", color="#6d4c41")
    f.poly(ellipse(c, R * 0.62, R * 0.62), fill="#fff3e0", color="#ef5350")
    f.circle(c, R * 0.62, color=RED, w=3)
    f.label(add(c, (0, -R - 16)), "stem cut across: lateral meristem", size=10, color=RED, bold=True)
    f.label(add(c, (0, -R - 30)), "(red ring) adds girth", size=10, color=RED)
    f.seg(add(c, (R, 0)), P(-3, 120), color=GREY, w=1, dash="3,3")
    # grass inset
    gx = 230
    for k, dx in enumerate((-12, 0, 12)):
        f.seg(P(gx + dx, 0), P(gx + dx * 2.2, 110 - 10 * k), color="#43a047", w=3)
        blob(f, P(gx + dx * 1.15, 22), 5, 4, "#ef5350", color=RED)
    f.label(P(gx, 130), "grass", size=11, bold=True)
    pointer(f, P(gx + 14, 22), "intercalary meristem (at the base, near nodes): regrows after cutting or grazing", "R", -40, 10)
    return f

@fig
def tree_rings():
    """A trunk cut across: one ring a year (wide in good years, narrow in poor ones)."""
    f = Fig("tree_rings")
    widths = [9, 8, 4, 8, 9, 3, 7, 8, 6, 9, 4, 7]
    r = 6; c = P(0, 0)
    f.poly(ellipse(c, sum(widths) + r + 10, sum(widths) + r + 10), fill="#8d6e63", color="#4e342e")
    rings = 0
    for i, w in enumerate(reversed(widths)):
        R = r + sum(widths) - sum(list(reversed(widths))[:i])
        f.poly(ellipse(c, R, R, n=60), fill="#ffe0b2" if i % 2 else "#ffcc80", color="#a1887f"); rings += 1
    assert rings == len(widths) == 12
    f.poly(ellipse(c, r, r), fill="#6d4c41", color="#4e342e")
    pointer(f, P(sum(widths) + r + 10, 0), "bark", "R", 0, 30)
    pointer(f, P(r + 9 + 8 + 2, 0), "a wide ring: a good year (plenty of rain)", "R", 40, 120)
    pointer(f, P(-(r + 9 + 8 + 4 + 8 + 9 + 1.5), 0), "a narrow ring: a poor year", "L", -40, 60)
    f.label(P(0, -sum(widths) - 40), "12 rings → the tree is about 12 years old", size=12, bold=True)
    return f

def cellgrid(f, ox, oy, kind):
    """3 x 3 block of cells of one simple permanent tissue."""
    s = 34
    for i in range(3):
        for j in range(3):
            c = P(ox + i * s + (j % 2) * s / 2, oy + j * s * 0.9)
            if kind == "parenchyma":
                f.poly(ellipse(c, 14, 13, n=20), fill="#e8f5e9", color="#558b2f"); blob(f, add(c, (3, 3)), 3, 3, "#7e57c2")
            elif kind == "collenchyma":
                pts = [along(c, 30 + 60 * k, 17) for k in range(6)]
                f.poly(pts, fill="#f1f8e9", color="#33691e")
                for p in pts: f.poly(ellipse(along(p, dirto(p, c), 3), 4, 4, n=10), fill="#aed581", color="#aed581")
                blob(f, c, 3, 3, "#7e57c2")
            else:
                pts = [along(c, 30 + 60 * k, 17) for k in range(6)]
                f.poly(pts, fill="#8d6e63", color="#3e2723")
                f.poly(ellipse(c, 4, 4, n=12), fill="#ffffff", color="#3e2723")

@fig
def simple_tissues():
    f = Fig("simple_tissues")
    for k, (kind, a, b) in enumerate([("parenchyma", "thin walls, spaces between", "living: stores food, makes food"),
                                      ("collenchyma", "thick only at the corners", "living: support that can bend"),
                                      ("sclerenchyma", "very thick walls (lignin)", "mostly dead: hard and strong")]):
        ox = k * 190
        cellgrid(f, ox, 0, kind)
        f.label(P(ox + 50, 95), kind, size=13, bold=True)
        f.label(P(ox + 50, -30), a, size=10); f.label(P(ox + 50, -46), b, size=10, color=GREY)
    return f

@fig
def xylem_phloem():
    f = Fig("xylem_phloem")
    # vessel: tube of stacked open cells
    for k in range(4):
        y = k * 50
        f.poly([P(0, y), P(30, y), P(30, y + 48), P(0, y + 48)], fill="#ffe0b2", color="#6d4c41")
        for yy in (y + 12, y + 24, y + 36): f.seg(P(4, yy), P(26, yy), color="#bcaaa4", w=1.2)
    pointer(f, P(0, 100), "vessel (open-ended dead tubes)", "L", 0, 30, size=10)
    for k in range(3):
        y = k * 66 + 4
        f.poly([P(50, y + 6), P(62, y), P(74, y + 6), P(74, y + 60), P(62, y + 66), P(50, y + 60)], fill="#ffe0b2", color="#6d4c41")
    pointer(f, P(74, 160), "tracheid (tapering dead cell)", "R", 30, 30, size=10)
    arrow(f, P(110, 0), P(110, 190), color=BLUE, w=2.4); f.label(P(122, 40), "water + minerals up", anchor="start", size=10, color=BLUE, bold=True)
    f.label(P(40, -18), "XYLEM", size=13, bold=True)
    # phloem
    ox = 440
    for k in range(3):
        y = k * 66
        f.poly([P(ox, y), P(ox + 30, y), P(ox + 30, y + 64), P(ox, y + 64)], fill="#c8e6c9", color="#2e7d32")
        for dx in (6, 15, 24): f.dot(P(ox + dx, y + 64), color="#2e7d32")
        f.poly([P(ox + 32, y + 6), P(ox + 44, y + 6), P(ox + 44, y + 58), P(ox + 32, y + 58)], fill="#a5d6a7", color="#1b5e20")
        blob(f, P(ox + 38, y + 32), 3, 4, "#7e57c2")
    pointer(f, P(ox, 100), "sieve tube (living, end walls with pores)", "L", 60, 40, size=10)
    pointer(f, P(ox + 15, 64), "sieve plate", "L", -30, 50, size=10)
    pointer(f, P(ox + 44, 160), "companion cell", "R", 20, 30, size=10)
    arrow(f, P(ox + 90, 190), P(ox + 90, 0), color=ORANGE, w=2.4); arrow(f, P(ox + 100, 0), P(ox + 100, 190), color=ORANGE, w=2.4)
    f.label(P(ox + 112, 95), "food, both ways", anchor="start", size=10, color=ORANGE, bold=True)
    f.label(P(ox + 22, -18), "PHLOEM", size=13, bold=True)
    return f

@fig
def stem_section():
    """Tissue systems in a young stem cut across: dermal (epidermis), ground, vascular (bundles with phloem outside, xylem inside)."""
    f = Fig("stem_section")
    c = P(0, 0)
    f.poly(ellipse(c, 150, 150, n=72), fill="#e8f5e9", color="#1b5e20")
    f.poly(ellipse(c, 142, 142, n=72), fill="#f9fbe7", color="#9e9d24")
    for k in range(8):
        a = k * 45 + 22.5
        b = along(c, a, 95)
        f.poly([along(b, a, 26), along(b, a + 90, 14), along(b, a + 180, 4), along(b, a - 90, 14)], fill="#ffe0b2", color="#e65100")   # phloem outside
        f.poly([along(b, a + 180, 4), along(b, a + 90, 14), along(b, a + 180, 30), along(b, a - 90, 14)], fill="#90caf9", color="#1565c0")   # xylem inside
    pointer(f, P(150, 0), "epidermis (dermal system)", "R", 0, 40)
    pointer(f, along(c, 22.5, 112), "phloem", "R", 60, 60)
    pointer(f, along(c, 22.5, 75), "xylem (vascular system)", "R", 20, 100)
    pointer(f, P(0, -30), "ground tissue (parenchyma, collenchyma, sclerenchyma)", "R", -150, 180)
    return f

@fig
def epithelia():
    f = Fig("epithelia")
    W = 150
    def base(ox, lab, sub):
        f.seg(P(ox, 0), P(ox + W, 0), color="#6d4c41", w=2)
        f.label(P(ox + W / 2, -20), lab, size=11, bold=True); f.label(P(ox + W / 2, -36), sub, size=9, color=GREY)
    # squamous
    ox = 0
    for k in range(5): f.poly([P(ox + k * 30, 0), P(ox + k * 30 + 30, 0), P(ox + k * 30 + 30, 10), P(ox + k * 30, 10)], fill="#ffcdd2", color=RED); blob(f, P(ox + k * 30 + 15, 5), 6, 2.5, "#7e57c2")
    base(ox, "thin and flat, one layer", "exchange: lungs, blood vessels")
    # stratified
    ox = 190
    for row in range(4):
        h = 18 - row * 3; y = sum(18 - r * 3 for r in range(row))
        for k in range(5 + row):
            w = W / (5 + row)
            f.poly([P(ox + k * w, y), P(ox + k * w + w, y), P(ox + k * w + w, y + h), P(ox + k * w, y + h)], fill="#ffe0b2", color=ORANGE)
    base(ox, "many layers", "protection: skin, mouth")
    # cuboidal gland
    ox = 380
    for k in range(5): f.poly([P(ox + k * 30, 0), P(ox + k * 30 + 30, 0), P(ox + k * 30 + 30, 30), P(ox + k * 30, 30)], fill="#e1bee7", color=PURPLE); blob(f, P(ox + k * 30 + 15, 14), 5, 5, "#7e57c2")
    for k in range(3): f.dot(P(ox + 30 + k * 40, 42), color=PURPLE)
    base(ox, "cube or pillar cells", "secretion: glands, stomach")
    # ciliated / columnar
    ox = 570
    for k in range(5):
        f.poly([P(ox + k * 30, 0), P(ox + k * 30 + 30, 0), P(ox + k * 30 + 30, 60), P(ox + k * 30, 60)], fill="#c8e6c9", color=GREEN); blob(f, P(ox + k * 30 + 15, 18), 5, 7, "#7e57c2")
        for j in range(4): f.seg(P(ox + k * 30 + 5 + j * 7, 60), P(ox + k * 30 + 5 + j * 7, 72), color=GREEN, w=1.4)
    base(ox, "tall pillar cells, hair-like tops", "absorption: small intestine")
    return f

@fig
def blood():
    f = Fig("blood")
    plasma, cells = 55, 45
    assert plasma + cells == 100
    H = 240; x0 = 0
    f.poly([P(0, 0), P(60, 0), P(60, H), P(0, H)], fill="#ffffff", color=INK)
    hc = H * cells / 100
    f.poly([P(0, 0), P(60, 0), P(60, hc), P(0, hc)], fill="#c62828", color=INK)
    f.poly([P(0, hc), P(60, hc), P(60, H), P(0, H)], fill="#fff59d", color=INK)
    f.poly([P(0, hc - 3), P(60, hc - 3), P(60, hc + 3), P(0, hc + 3)], fill="#eeeeee", color="#9e9e9e")
    pointer(f, P(60, (hc + H) / 2), "plasma (watery matrix) about 55%", "R", 0, 30)
    pointer(f, P(60, hc), "white blood cells and platelets (thin layer)", "R", 0, 30)
    pointer(f, P(60, hc / 2), "red blood cells about 45%", "R", 0, 30)
    for k, (lab, col, r) in enumerate([("red blood cell: carries oxygen (haemoglobin)", "#e53935", 10), ("white blood cell: fights germs", "#e1bee7", 13), ("platelets: help clotting", "#ffcc80", 4)]):
        y = 200 - k * 50; x = 380
        blob(f, P(x, y), r, r * (0.6 if k == 0 else 1), col)
        if k == 1: blob(f, P(x, y), 6, 5, "#7e57c2")
        f.label(P(x + 22, y - 4), lab, anchor="start", size=10)
    f.label(P(30, -20), "blood left to settle in a tube", size=10, color=GREY)
    return f

@fig
def muscles():
    f = Fig("muscles")
    # skeletal
    for r in range(2):
        y = r * 34
        f.poly(rrect(0, y, 200, y + 28, 10), fill="#ffcdd2", color=RED)
        for k in range(24): f.seg(P(10 + k * 8, y + 3), P(10 + k * 8, y + 25), color="#e57373", w=1.6 if k % 2 else 0.8)
        for x in (40, 100, 160): blob(f, P(x, y + 2), 6, 3, "#7e57c2")
    f.label(P(100, -20), "skeletal: long, striped, many nuclei", size=11, bold=True)
    f.label(P(100, -36), "voluntary (you control it)", size=10, color=GREY)
    # smooth
    ox = 260
    for k in range(3):
        c = P(ox + 60 + (k % 2) * 30, 10 + k * 22)
        f.poly([along(c, 0, 60), along(c, 90, 8), along(c, 180, 60), along(c, 270, 8)], fill="#f8bbd0", color="#ad1457")
        blob(f, c, 6, 3, "#7e57c2")
    f.label(P(ox + 75, -20), "smooth: spindle-shaped, one nucleus, no stripes", size=11, bold=True)
    f.label(P(ox + 75, -36), "involuntary: stomach, intestines", size=10, color=GREY)
    # cardiac
    ox = 560
    f.poly([P(ox, 10), P(ox + 70, 10), P(ox + 90, 40), P(ox + 160, 40), P(ox + 160, 56), P(ox + 86, 56), P(ox + 66, 26), P(ox, 26)], fill="#ef9a9a", color="#b71c1c")
    f.poly([P(ox + 70, 10), P(ox + 90, -6), P(ox + 160, -6), P(ox + 160, 10), P(ox + 96, 10), P(ox + 80, 24)], fill="#ef9a9a", color="#b71c1c")
    for k in range(18): f.seg(P(ox + 6 + k * 8.5, 12), P(ox + 6 + k * 8.5, 24), color="#e57373", w=0.8)
    blob(f, P(ox + 30, 18), 5, 3, "#7e57c2"); blob(f, P(ox + 125, 48), 5, 3, "#7e57c2")
    f.label(P(ox + 80, -26), "cardiac: branched, faint stripes, one nucleus", size=11, bold=True)
    f.label(P(ox + 80, -42), "involuntary, never tires: heart only", size=10, color=GREY)
    return f

@fig
def neuron():
    f = Fig("neuron")
    c = P(0, 0)
    f.poly([along(c, a, 34 + 6 * math.sin(a * 3)) for a in range(0, 360, 15)], fill="#d1c4e9", color=PURPLE)
    blob(f, c, 11, 11, "#7e57c2", color=PURPLE)
    for a in (110, 150, 200, 240, 70):
        p = along(c, a, 34); q = along(p, a, 40)
        f.seg(p, q, color=PURPLE, w=3)
        for s in (-30, 30): f.seg(q, along(q, a + s, 18), color=PURPLE, w=2)
    f.poly([P(30, -6), P(330, -6), P(330, 6), P(30, 6)], fill="#ede7f6", color=PURPLE)
    for x in range(60, 320, 40): f.poly(rrect(x, -9, x + 32, 9, 8), fill="#fff9c4", color="#f9a825")
    for a in (-40, 0, 40):
        q = along(P(330, 0), a, 40); f.seg(P(330, 0), q, color=PURPLE, w=2); blob(f, q, 6, 6, "#7e57c2")
    pointer(f, along(c, 150, 74), "dendrites: receive messages", "L", 20, 30)
    pointer(f, P(0, -11), "cell body with nucleus", "L", -50, 80)
    pointer(f, P(200, 9), "axon: carries the message away", "R", 40, 10)
    pointer(f, along(P(330, 0), 40, 40), "axon terminals: pass it on", "R", 10, 20)
    arrow(f, P(100, -40), P(280, -40), color=RED, w=2.4); f.label(P(190, -58), "direction of the message", size=10, color=RED)
    return f

@fig
def knee_joint():
    """A joint: two bones capped with cartilage, held by ligaments; a muscle joined to bone by a tendon."""
    f = Fig("knee_joint")
    f.poly(rrect(-30, 20, 30, 220, 26), fill="#eceff1", color=INK)          # thigh bone
    f.poly(rrect(-28, -220, 28, -20, 24), fill="#eceff1", color=INK)        # shin bone
    f.poly(rrect(-30, 12, 30, 30, 8), fill="#b3e5fc", color="#0288d1")     # cartilage caps
    f.poly(rrect(-28, -30, 28, -12, 8), fill="#b3e5fc", color="#0288d1")
    for x in (-34, 34): f.poly([P(x - 4, 50), P(x + 4, 50), P(x + 4, -50), P(x - 4, -50)], fill="#fff176", color="#f9a825")   # ligaments
    f.poly([P(36, 200), P(80, 190), P(86, 90), P(50, 60), P(38, 80)], fill="#ef9a9a", color="#c62828")     # muscle
    f.poly([P(50, 60), P(56, 62), P(40, -40), P(34, -40)], fill="#ffffff", color="#6d4c41")                  # tendon
    pointer(f, P(0, 150), "bone (hard matrix: calcium, phosphorus)", "L", 0, 60)
    pointer(f, P(-20, 22), "cartilage (smooth cushion)", "L", 20, 50)
    pointer(f, P(-36, 0), "ligament: bone to bone", "L", -40, 40)
    pointer(f, P(78, 160), "muscle", "R", 0, 40)
    pointer(f, P(45, 10), "tendon: muscle to bone", "R", 0, 70)
    return f

@fig
def joint_types():
    f = Fig("joint_types")
    # ball and socket
    c = P(0, 0)
    f.poly([along(c, a, 34) for a in range(110, 251, 10)] + [along(c, a, 46) for a in range(250, 109, -10)], fill="#cfd8dc", color=INK)
    blob(f, c, 26, 26, "#eceff1"); f.poly([P(10, -10), P(110, -24), P(110, 10), P(14, 14)], fill="#eceff1", color=INK)
    f.carc(c, 64, -60, 60, color=BLUE, w=2); f.carc(c, 64, 120, 140, color=BLUE, w=0.1)
    f.label(P(40, -66), "ball and socket: moves in all directions", size=10, bold=True); f.label(P(40, -82), "shoulder, hip", size=10, color=GREY)
    # hinge
    ox = 300
    f.poly([P(ox - 100, -8), P(ox - 6, -8), P(ox - 6, 8), P(ox - 100, 8)], fill="#eceff1", color=INK)
    blob(f, P(ox, 0), 12, 12, "#cfd8dc")
    f.poly([along(P(ox, 0), 50, 6) , along(P(ox, 0), 50, 96), along(along(P(ox, 0), 50, 96), 140, 16), along(along(P(ox, 0), 50, 6), 140, 16)], fill="#eceff1", color=INK)
    f.carc(P(ox, 0), 70, 5, 80, color=BLUE, w=2)
    f.label(P(ox - 10, -66), "hinge: bends one way only", size=10, bold=True); f.label(P(ox - 10, -82), "elbow, knee, fingers", size=10, color=GREY)
    # pivot
    ox = 540
    f.poly([P(ox - 10, -60), P(ox + 10, -60), P(ox + 10, 20), P(ox - 10, 20)], fill="#cfd8dc", color=INK)
    f.poly(ellipse(P(ox, 30), 50, 14), fill="#eceff1", color=INK)
    f.carc(P(ox, 30), 66, 200, 340, color=BLUE, w=2)
    f.label(P(ox, -66), "pivot: turns side to side", size=10, bold=True); f.label(P(ox, -82), "skull on the neck (saying 'no')", size=10, color=GREY)
    # fixed
    ox = 740
    pts = [P(ox - 60 + k * 10, 6 * (1 if k % 2 else -1)) for k in range(13)]
    f.poly([P(ox - 60, 40)] + pts + [P(ox + 60, 40)], fill="#eceff1", color=INK)
    f.poly([P(ox - 60, -40)] + pts + [P(ox + 60, -40)], fill="#cfd8dc", color=INK)
    f.label(P(ox, -66), "fixed: no movement", size=10, bold=True); f.label(P(ox, -82), "bones of the skull", size=10, color=GREY)
    return f

TEAK = [(5, 4, 5), (10, 8, 10), (20, 24, 20), (25, 28, 25), (30, 32, 30), (40, 40, 40)]

@fig
def teak_graph():
    f = Fig("teak_graph")
    assert all(age == rings for age, _, rings in TEAK)
    T = axes(f, 0, 0, 400, 260, 40, 40, 5, 5, "age of the teak tree (years)", "diameter (cm) / number of rings")
    for idx, col, lab in ((1, GREEN, "diameter at breast height (cm)"), (2, ORANGE, "number of annual rings")):
        pts = [T(r[0], r[idx]) for r in TEAK]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=col, w=2.4, dash=None if idx == 1 else "6,4")
        for p in pts: f.dot(p, color=col)
    f.label(add(T(14, 40), (0, 0)), "green: diameter (cm)", anchor="start", size=10, color=GREEN, bold=True)
    f.label(add(T(14, 36), (0, 0)), "orange, dashed: rings", anchor="start", size=10, color=ORANGE, bold=True)
    return f

@fig
def cuttings():
    """Exercise 10: cutting A is a piece of stem between two nodes; cutting B includes a node (with a bud)."""
    f = Fig("cuttings")
    has_node = {"A": False, "B": True}
    for k, (lab, node) in enumerate(has_node.items()):
        x = k * 160
        f.poly(rrect(x - 14, -70, x + 14, 70, 6), fill="#aed581", color="#33691e")
        if node:
            f.poly([P(x - 15, -4), P(x + 15, -4), P(x + 15, 4), P(x - 15, 4)], fill="#8e24aa", color="#4a148c")
            blob(f, P(x + 18, 10), 5, 7, "#ffb74d", color="#e65100")
            pointer(f, P(x + 15, 0), "node with a bud", "R", -30, 20, size=10)
        f.label(P(x, 86), f"cutting {lab}", size=12, bold=True)
        f.label(P(x, -88), "no node: did not sprout" if not node else "has a node: sprouted", size=10, color=GREY)
    assert has_node["B"] and not has_node["A"]
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
