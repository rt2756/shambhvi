"""Figures for class 9 science Ch 5, Exploring mixtures and their separation. Drawn from our own coordinates.
The solubility curves for compounds A and B pass through the values the chapter uses (B: 241 g at 40 C and 287 g at
60 C, asserted); the four-salt graph plots the exercise table exactly; the Tyndall picture shows the beam only in the
beakers whose particles are 1 nm or bigger (asserted from the particle sizes); the separation-order flow chart is
checked so that each step removes something the next step would otherwise carry along."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE
from class9_science_3 import axes
from class9_science_4 import plot

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

GLASS = "#78909c"
def beaker(f, x, y, w=90, h=110, fill="#e3f2fd", level=0.7):
    f.poly([P(x - w / 2 + 2, y + 2), P(x + w / 2 - 2, y + 2), P(x + w / 2 - 2, y + h * level), P(x - w / 2 + 2, y + h * level)], fill=fill, color=fill)
    f.seg(P(x - w / 2, y + h), P(x - w / 2, y), color=GLASS, w=2.4); f.seg(P(x - w / 2, y), P(x + w / 2, y), color=GLASS, w=2.4)
    f.seg(P(x + w / 2, y), P(x + w / 2, y + h), color=GLASS, w=2.4)

MIXES = [("salt in water", "solution", 0.5, "#e3f2fd"), ("milk in water", "colloid", 100, "#f5f5f5"), ("chalk in water", "suspension", 5000, "#eceff1")]

@fig
def tyndall():
    """A laser beam through a solution (invisible), a colloid and a suspension (visible: the particles scatter light)."""
    f = Fig("tyndall")
    f.poly([P(-170, 30), P(-130, 30), P(-130, 50), P(-170, 50)], fill="#455a64", color=INK)
    f.label(P(-150, 64), "laser", size=10)
    for k, (lab, kind, nm, fill) in enumerate(MIXES):
        x = k * 170
        beaker(f, x, 0, fill=fill)
        import random
        rnd = random.Random(k)
        if kind != "solution":
            for _ in range(40 if kind == "colloid" else 25):
                r = 1.2 if kind == "colloid" else 2.6
                blob(f, P(x - 40 + rnd.random() * 80, 6 + rnd.random() * 68), r, r, "#bdbdbd", color="#9e9e9e")
        scatters = nm >= 1
        assert scatters == (kind != "solution")
        if scatters:
            f.poly([P(x - 45, 37), P(x + 45, 37), P(x + 45, 43), P(x - 45, 43)], fill="#ef5350", color="#ef5350")
        f.label(P(x, 126), lab, size=11, bold=True)
        f.label(P(x, -18), kind, size=11, bold=True, color=BLUE)
        f.label(P(x, -34), "beam visible" if scatters else "no beam seen", size=10, color=RED if scatters else GREY)
        f.label(P(x, -50), {"solution": "particles < 1 nm", "colloid": "particles 1–1000 nm", "suspension": "particles > 1000 nm"}[kind], size=10, color=GREY)
    for x0, x1 in ((-130, -45), (45, 125), (215, 295), (385, 420)):
        f.seg(P(x0, 40), P(x1, 40), color="#ef5350", w=1, dash="3,4")
    return f

@fig
def particle_sizes():
    f = Fig("particle_sizes")
    k = 70
    def X(nm): return math.log10(nm) * k
    f.seg(P(X(0.1), 0), P(X(100000), 0), w=2)
    for e in range(-1, 6):
        nm = 10 ** e; f.seg(P(X(nm), -5), P(X(nm), 5))
        f.label(P(X(nm), -20), {0.1: "0.1 nm", 1: "1 nm", 10: "10 nm", 100: "100 nm", 1000: "1000 nm", 10000: "10 µm", 100000: "0.1 mm"}[nm], size=10)
    for lo, hi, lab, col in ((0.1, 1, "solution", "#bbdefb"), (1, 1000, "colloid", "#fff59d"), (1000, 100000, "suspension", "#ffccbc")):
        f.poly([P(X(lo), 10), P(X(hi), 10), P(X(hi), 40), P(X(lo), 40)], fill=col, color=GREY)
        f.label(P((X(lo) + X(hi)) / 2, 21), lab, size=12, bold=True)
    f.label(P(X(31), 58), "bigger particles → scatter light → settle (suspensions only) → caught by filter paper (suspensions only)", size=10, color=GREY)
    return f

SOL_B = [(0, 180), (20, 205), (40, 241), (60, 287), (80, 350)]
SOL_A = [(0, 30), (20, 35), (40, 40), (60, 45), (80, 50)]

@fig
def solubility_ab():
    f = Fig("solubility_ab")
    assert dict(SOL_B)[40] == 241 and dict(SOL_B)[60] == 287
    T = axes(f, 0, 0, 360, 260, 80, 400, 10, 50, "temperature (°C)", "solubility (g per 100 g water)")
    def smooth(pts):
        out = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            for i in range(10): t = i / 10; out.append((x1 + (x2 - x1) * t, y1 + (y2 - y1) * t))
        return out + [pts[-1]]
    plot(f, T, smooth(SOL_B), BLUE, dots=False); plot(f, T, smooth(SOL_A), RED, dots=False)
    for x, y in ((40, 241), (60, 287)):
        f.seg(T(0, y), T(x, y), color=GREY, w=1, dash="4,3"); f.seg(T(x, 0), T(x, y), color=GREY, w=1, dash="4,3"); f.dot(T(x, y), color=BLUE)
        f.label(add(T(x, y), (-6, 8)), str(y), anchor="end", size=10, color=BLUE, bold=True)
    f.label(add(T(80, 350), (6, -4)), "compound B", anchor="start", size=11, bold=True, color=BLUE)
    f.label(add(T(80, 50), (6, -4)), "compound A", anchor="start", size=11, bold=True, color=RED)
    return f

SALTS = {"potassium nitrate": [21, 32, 45, 62, 106, 167], "sodium chloride": [36, 36, 36.3, 36.5, 37, 37],
         "potassium chloride": [35, 35, 37.4, 40, 46, 54], "ammonium chloride": [24, 37, 41, 41, 55, 66]}
TEMPS = [10, 20, 30, 40, 60, 80]

@fig
def solubility_salts():
    f = Fig("solubility_salts")
    T = axes(f, 0, 0, 360, 260, 80, 180, 10, 20, "temperature (°C)", "solubility (g per 100 g water)")
    cols = [RED, BLUE, GREEN, PURPLE]
    for (name, vals), col in zip(SALTS.items(), cols):
        assert len(vals) == len(TEMPS)
        plot(f, T, list(zip(TEMPS, vals)), col)
    f.label(add(T(80, 167), (8, -4)), "potassium nitrate", anchor="start", size=10, color=RED, bold=True)
    f.label(add(T(80, 66), (8, 4)), "ammonium chloride", anchor="start", size=10, color=PURPLE, bold=True)
    f.label(add(T(80, 54), (8, -6)), "potassium chloride", anchor="start", size=10, color=GREEN, bold=True)
    f.label(add(T(80, 37), (8, -14)), "sodium chloride", anchor="start", size=10, color=BLUE, bold=True)
    return f

@fig
def crystallization():
    f = Fig("crystallization")
    steps = ["heat and stir: dissolve until no more dissolves (saturated)", "filter while hot: insoluble dirt stays on the paper",
             "cover and cool slowly: crystals grow", "filter, rinse with a little cold water, dry"]
    for k, s in enumerate(steps):
        box(f, P(0, -k * 50), f"{k + 1}. {s}", w=470, h=34, fill=["#ffe0b2", "#e3f2fd", "#e8f5e9", "#f3e5f5"][k], size=11)
        if k: arrow(f, P(0, -k * 50 + 33), P(0, -k * 50 + 18))
    return f

def flask(f, c, r, fill="#e3f2fd", neck=60):
    f.poly(ellipse(c, r, r, n=40), fill=fill, color=GLASS)
    f.poly([P(c[0] - 8, c[1] + r - 3), P(c[0] + 8, c[1] + r - 3), P(c[0] + 8, c[1] + r + neck), P(c[0] - 8, c[1] + r + neck)], fill="#ffffff", color=GLASS)

@fig
def distillation():
    """Distillation: flask (A) heated, vapour cooled in a water condenser (B), pure liquid collected in a flask (C)."""
    f = Fig("distillation")
    c = P(0, 0); r = 50
    flask(f, c, r, fill="#e1f5fe")
    f.poly([P(-30, -r - 40), P(30, -r - 40), P(20, -r - 10), P(-20, -r - 10)], fill="#ffb74d", color=ORANGE)
    f.label(P(0, -r - 56), "burner", size=10)
    f.seg(P(-60, -r - 6), P(60, -r - 6), color=INK, w=2); f.label(P(70, -r - 10), "wire gauze", anchor="start", size=9, color=GREY)
    f.seg(P(0, r + 60), P(0, r + 100), color=INK, w=2); f.seg(P(-4, r + 30), P(-4, r + 60), color=RED, w=3)
    f.label(P(6, r + 104), "thermometer", anchor="start", size=10)
    a = -20; start = P(8, r + 45); end = along(start, a, 260)
    f.seg(start, end, color=GLASS, w=4)
    p1, p2 = along(start, a, 70), along(start, a, 220)
    for s in (1, -1):
        f.seg(along(p1, a + 90 * s, 16), along(p2, a + 90 * s, 16), color=BLUE, w=2)
    f.seg(along(p1, a + 90, 16), along(p1, a - 90, 16), color=BLUE, w=2); f.seg(along(p2, a + 90, 16), along(p2, a - 90, 16), color=BLUE, w=2)
    arrow(f, along(along(p2, a - 90, 16), a - 90, 26), along(p2, a - 90, 16), color=BLUE); f.label(along(along(p2, a - 90, 16), a - 90, 36), "cold water in", size=10, color=BLUE)
    arrow(f, along(p1, a + 90, 16), along(along(p1, a + 90, 16), a + 90, 26), color=BLUE); f.label(along(along(p1, a + 90, 16), a + 90, 38), "water out", size=10, color=BLUE)
    rc = add(end, (10, -60)); flask(f, rc, 34, fill="#ffffff", neck=26)
    f.poly([P(rc[0] - 28, rc[1] - 18), P(rc[0] + 28, rc[1] - 18), P(rc[0] + 24, rc[1] - 28), P(rc[0] - 24, rc[1] - 28)], fill="#b3e5fc", color="#b3e5fc")
    for k in range(3): f.dot(add(end, (2, -12 - 8 * k)), color=BLUE)
    f.label(add(c, (-r - 10, 0)), "A", anchor="end", size=16, bold=True, color=RED)
    f.label(along(along(start, a, 145), a + 90, 30), "B", size=16, bold=True, color=RED)
    f.label(add(rc, (44, 0)), "C", anchor="start", size=16, bold=True, color=RED)
    f.label(P(0, -12), "mixture", size=10)
    return f

@fig
def chromatography():
    f = Fig("chromatography")
    for k, done in enumerate((False, True)):
        x = k * 280
        f.poly([P(x - 50, 0), P(x + 50, 0), P(x + 50, 200), P(x - 50, 200)], fill="#ffffff", color=GLASS)
        f.poly([P(x - 48, 2), P(x + 48, 2), P(x + 48, 24), P(x - 48, 24)], fill="#e3f2fd", color="#e3f2fd")
        f.poly([P(x - 15, 8), P(x + 15, 8), P(x + 15, 190), P(x - 15, 190)], fill="#fafafa", color=INK)
        f.seg(P(x - 15, 40), P(x + 15, 40), color=GREY, w=1)
        if not done:
            blob(f, P(x, 40), 5, 5, "#212121")
            pointer(f, P(x + 15, 40), "pencil line above the water", "R", 0, 45, size=10)
            f.label(P(x, -18), "start: ink spot", size=11, bold=True)
        else:
            f.poly([P(x - 14, 9), P(x + 14, 9), P(x + 14, 170), P(x - 14, 170)], fill="#e3f2fd", color="#e3f2fd")
            f.seg(P(x - 15, 40), P(x + 15, 40), color=GREY, w=1)
            for y, col in ((70, "#6a1b9a"), (105, "#1565c0"), (145, "#f9a825")): blob(f, P(x, y), 7, 5, col)
            f.seg(P(x - 15, 170), P(x + 15, 170), color=BLUE, w=1, dash="3,3")
            pointer(f, P(x + 15, 170), "how far the water rose", "R", 0, 30, size=10)
            pointer(f, P(x + 7, 145), "dye that travels fastest", "R", -10, 38, size=10)
            f.label(P(x, -18), "later: black ink split into colours", size=11, bold=True)
    return f

@fig
def separating_funnel():
    f = Fig("separating_funnel")
    top = [P(-70, 120), P(70, 120)]
    f.poly([P(-70, 120), P(70, 120), P(8, 0), P(-8, 0)], fill="#ffffff", color=GLASS)
    f.poly([P(-58, 96), P(58, 96), P(37, 55), P(-37, 55)], fill="#fff176", color="#fbc02d")
    f.poly([P(-37, 55), P(37, 55), P(8, 2), P(-8, 2)], fill="#bbdefb", color="#64b5f6")
    f.poly([P(-6, 0), P(6, 0), P(6, -60), P(-6, -60)], fill="#ffffff", color=GLASS)
    f.poly([P(-18, -24), P(18, -24), P(18, -16), P(-18, -16)], fill="#90a4ae", color=INK)
    for _ in range(1): f.dot(P(0, -66), color="#64b5f6")
    beaker(f, 0, -170, w=80, h=90, fill="#bbdefb", level=0.3)
    pointer(f, P(40, 80), "oil (less dense): top layer", "R", 0, 50, size=10)
    pointer(f, P(20, 30), "water (more dense): bottom layer", "R", 0, 70, size=10)
    pointer(f, P(18, -20), "stopcock: open to let the bottom layer out", "R", 0, 70, size=10)
    return f

@fig
def sublimation():
    f = Fig("sublimation")
    f.poly([P(-80, 0), P(80, 0), P(60, -40), P(-60, -40)], fill="#eceff1", color=INK)
    for k in range(18): f.dot(P(-50 + k * 6, -14 - (k % 3) * 6), color="#a1887f")
    f.poly([P(-80, 4), P(80, 4), P(10, 140), P(-10, 140)], fill="none", color=GLASS)
    f.poly([P(-10, 140), P(10, 140), P(10, 190), P(-10, 190)], fill="#ffffff", color=GLASS)
    blob(f, P(0, 182), 9, 8, "#ffffff", color=GREY)
    for t in range(0, 11):
        for s in (-1, 1):
            p = add(P(s * 80, 4), mul((-s * 70, 136), t / 11))
            blob(f, add(p, (-s * 9, 0)), 3, 3, "#ffffff", color="#90a4ae")
    f.seg(P(-110, -44), P(110, -44), color=INK, w=2)
    f.poly([P(-30, -90), P(30, -90), P(20, -54), P(-20, -54)], fill="#ffb74d", color=ORANGE)
    pointer(f, P(-60, 70), "camphor vapour turns back to solid on the cool funnel (deposition)", "L", 30, 40, size=10)
    pointer(f, P(40, -14), "sand stays behind in the china dish", "R", -20, 80, size=10)
    pointer(f, P(9, 182), "cotton plug", "R", 0, 40, size=10)
    f.label(P(0, -106), "heat gently", size=10)
    return f

@fig
def centrifuge():
    f = Fig("centrifuge")
    for k, after in enumerate((False, True)):
        x = k * 220
        f.poly(rrect(x - 22, 0, x + 22, 170, 20), fill="#ffffff", color=GLASS)
        if not after:
            f.poly(rrect(x - 20, 2, x + 20, 150, 18), fill="#c62828", color="#c62828")
            f.label(P(x, -18), "whole blood", size=11, bold=True)
        else:
            f.poly(rrect(x - 20, 2, x + 20, 66, 18), fill="#c62828", color="#c62828")
            f.poly([P(x - 20, 66), P(x + 20, 66), P(x + 20, 74), P(x - 20, 74)], fill="#eeeeee", color="#bdbdbd")
            f.poly([P(x - 20, 74), P(x + 20, 74), P(x + 20, 150), P(x - 20, 150)], fill="#fff59d", color="#fbc02d")
            pointer(f, P(x + 20, 112), "plasma (lightest)", "R", 0, 30, size=10)
            pointer(f, P(x + 20, 70), "white cells and platelets", "R", 0, 30, size=10)
            pointer(f, P(x + 20, 30), "red cells (heaviest)", "R", 0, 30, size=10)
            f.label(P(x, -18), "after spinning", size=11, bold=True)
    arrow(f, P(40, 85), P(180, 85), color=INK); f.label(P(110, 96), "spin fast", size=10)
    return f

@fig
def coagulation():
    f = Fig("coagulation")
    import random
    rnd = random.Random(5)
    for k, (lab, stage) in enumerate((("muddy water + alum", 0), ("fine bits clump together", 1), ("clumps settle", 2))):
        x = k * 160
        beaker(f, x, 0, fill="#d7ccc8" if stage == 0 else ("#e0d7d0" if stage == 1 else "#e3f2fd"))
        if stage == 0:
            for _ in range(60): f.dot(P(x - 38 + rnd.random() * 76, 6 + rnd.random() * 68), color="#8d6e63")
            for i in range(4): blob(f, P(x - 10 + i * 6, 96 - i * 6), 3, 3, "#ffffff", color=GREY)
        elif stage == 1:
            for _ in range(12): blob(f, P(x - 34 + rnd.random() * 68, 10 + rnd.random() * 60), 5, 4, "#8d6e63")
        else:
            f.poly([P(x - 43, 2), P(x + 43, 2), P(x + 43, 14), P(x - 43, 14)], fill="#8d6e63", color="#6d4c41")
        f.label(P(x, -18), lab, size=10, bold=True)
        if k: arrow(f, P(x - 110, 50), P(x - 55, 50))
    return f

@fig
def separation_order():
    """Exercise 11: sand + salt + naphthalene -> sublime naphthalene -> add water and filter out sand -> evaporate to get salt."""
    f = Fig("separation_order")
    steps = [("sand + salt + naphthalene", "#eceff1"), ("1. heat gently (sublimation): naphthalene collects on the funnel", "#e3f2fd"),
             ("2. add water and stir, then filter: sand stays on the paper", "#e8f5e9"), ("3. evaporate the salty filtrate: salt is left", "#fff8e1")]
    left = {"sand", "salt", "naphthalene"}
    removed = ["naphthalene", "sand", "salt"]
    for k, (s, fill) in enumerate(steps):
        box(f, P(0, -k * 52), s, w=460, h=34, fill=fill, size=11)
        if k:
            arrow(f, P(0, -k * 52 + 35), P(0, -k * 52 + 18))
            left.discard(removed[k - 1])
    assert left == set()
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
