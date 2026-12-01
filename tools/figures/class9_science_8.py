"""Figures for class 9 science Ch 8, Journey inside the atom. Atom diagrams are drawn from the atomic number by the
filling rules in the notes (K holds 2, L holds 8, outermost at most 8; asserted against the configurations written in
the notes), so the number of electron dots always matches the element; isotope nuclei draw exactly the stated numbers of
protons and neutrons (asserted); the alpha-scattering picture is schematic, with most paths straight, a few bent and one
turned back."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SYMBOLS = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"]

def config(z):
    """Electron distribution for Z up to 20 by the K, L, M filling rules (K 2, L 8, M up to 8 for these elements)."""
    out, left = [], z
    for cap in (2, 8, 8, 2):
        if left <= 0: break
        n = min(cap, left); out.append(n); left -= n
    return out

assert config(11) == [2, 8, 1] and config(17) == [2, 8, 7] and config(13) == [2, 8, 3] and config(12) == [2, 8, 2] and config(18) == [2, 8, 8]

def atom(f, c, z, label=None, r0=14, dr=12, lab_size=12, sub=None):
    shells = config(z)
    blob(f, c, 7, 7, "#212121", color="#212121")
    for i, n in enumerate(shells):
        R = r0 + i * dr
        f.circle(c, R, color=INK, w=1.4)
        for k in range(n):
            blob(f, along(c, 90 + 360 * k / n + i * 17, R), 3, 3, "#1e88e5", color="#0d47a1")
    assert sum(shells) == z
    Rmax = r0 + (len(shells) - 1) * dr
    if label: f.label(add(c, (0, -Rmax - 18)), label, size=lab_size, bold=True)
    if sub: f.label(add(c, (0, -Rmax - 33)), sub, size=10, color=GREY)

@fig
def first_18():
    f = Fig("first_18")
    for z in range(1, 19):
        i = z - 1
        c = P((i % 6) * 120, -(i // 6) * 130)
        atom(f, c, z, SYMBOLS[i], r0=12, dr=10, sub=", ".join(map(str, config(z))))
    return f

@fig
def cathode_tube():
    f = Fig("cathode_tube")
    f.poly(rrect(0, 0, 420, 90, 40), fill="#f5f5f5", color=GREY)
    f.poly([P(30, 25), P(40, 25), P(40, 65), P(30, 65)], fill="#455a64", color=INK); f.label(P(35, -16), "cathode (−)", size=11, bold=True)
    f.poly([P(380, 25), P(390, 25), P(390, 65), P(380, 65)], fill="#c62828", color=INK); f.label(P(385, -16), "anode (+)", size=11, bold=True)
    for y in (35, 45, 55):
        arrow(f, P(48, y), P(370, y), color=GREEN, w=1.6)
    for x in (100, 170, 240, 310): blob(f, P(x, 45), 3, 3, "#1e88e5", color="#0d47a1")
    f.label(P(210, 72), "cathode rays: a stream of tiny negative particles (electrons)", size=10, color=GREEN, bold=True)
    f.seg(P(35, 90), P(35, 130), color=INK, w=1.4); f.seg(P(385, 90), P(385, 130), color=INK, w=1.4); f.seg(P(35, 130), P(385, 130), color=INK, w=1.4)
    f.poly([P(170, 120), P(250, 120), P(250, 140), P(170, 140)], fill="#fff59d", color=INK); f.label(P(210, 126), "high voltage", size=10, bold=True)
    f.seg(P(210, 0), P(210, -30), color=INK, w=1.4); f.label(P(210, -44), "to vacuum pump (gas at very low pressure)", size=10)
    return f

@fig
def plum_pudding():
    f = Fig("plum_pudding")
    c = P(0, 0)
    f.poly(ellipse(c, 80, 80), fill="#ffcdd2", color=RED)
    import random
    rnd = random.Random(3)
    pts = []
    while len(pts) < 12:
        p = (rnd.uniform(-62, 62), rnd.uniform(-62, 62))
        if math.hypot(*p) < 64 and all(math.hypot(p[0] - q[0], p[1] - q[1]) > 24 for q in pts): pts.append(p)
    for p in pts:
        blob(f, P(*p), 8, 8, "#1e88e5", color="#0d47a1"); f.label(P(p[0], p[1] - 4), "−", size=11, color="#ffffff", bold=True)
    for p in ((-40, 50), (45, -45), (55, 30)): f.label(P(*p), "+", size=14, color=RED, bold=True)
    pointer(f, P(80, 0), "sphere of positive charge", "R", 20, 30)
    pointer(f, P(pts[0][0] + 8, pts[0][1]), "electrons spread through it", "R", -60, 120 - pts[0][0])
    return f

@fig
def gold_foil():
    """Alpha particles fired at gold foil: most pass straight through, a few bend a lot, a very few bounce back."""
    f = Fig("gold_foil")
    f.poly([P(-10, -130), P(10, -130), P(10, 130), P(-10, 130)], fill="#ffd54f", color="#f9a825")
    f.label(P(0, 146), "thin gold foil", size=11, bold=True)
    f.poly([P(-260, -14), P(-200, -14), P(-200, 14), P(-260, 14)], fill="#90a4ae", color=INK); f.label(P(-230, 30), "α source", size=11, bold=True)
    for y in (-100, -70, -40, 40, 70, 100):
        arrow(f, P(-200, y * 0.1), P(200, y), color=GREEN, w=1.4)
    arrow(f, P(-200, -2), P(0, -6), color=RED, w=1.6); arrow(f, P(0, -6), P(150, -110), color=RED, w=1.6)
    arrow(f, P(-200, 3), P(0, 8), color=RED, w=1.6); arrow(f, P(0, 8), P(120, 120), color=RED, w=1.6)
    arrow(f, P(-200, 0), P(-4, 0), color=PURPLE, w=2); arrow(f, P(-4, 0), P(-150, -60), color=PURPLE, w=2)
    f.label(P(220, 0), "most go straight through", anchor="start", size=11, color=GREEN, bold=True)
    f.label(P(160, -120), "a few bend sharply", anchor="start", size=11, color=RED, bold=True)
    f.label(P(-150, -76), "very few bounce back", size=11, color=PURPLE, bold=True)
    return f

@fig
def nucleus_scale():
    """Rutherford's atom: almost all empty space, a tiny dense positive nucleus (about 1/100,000 of the atom's width)."""
    f = Fig("nucleus_scale")
    c = P(0, 0)
    f.circle(c, 110, color=GREY, w=1.4, dash="5,4")
    for k, R in enumerate((60, 95)):
        f.circle(c, R, color="#90caf9", w=1)
        for a in (30 + 60 * k, 210 + 60 * k): blob(f, along(c, a, R), 5, 5, "#1e88e5", color="#0d47a1")
    blob(f, c, 3, 3, RED, color=RED)
    pointer(f, c, "nucleus: tiny, dense, all the + charge (drawn far too big here!)", "R", -130, 140)
    pointer(f, along(c, 30, 60), "electrons going round the nucleus", "R", 40, 70)
    f.label(P(0, 128), "atom about 10⁻¹⁰ m across · nucleus about 10⁻¹⁵ m", size=11, bold=True)
    assert 1e-10 / 1e-15 == 1e5
    return f

@fig
def collapse_spiral():
    f = Fig("collapse_spiral")
    c = P(0, 0)
    blob(f, c, 8, 8, RED, color=RED); f.label(P(0, -4), "+", size=12, color="#ffffff", bold=True)
    pts = [along(c, 90 + 25 * k, 100 * (1 - k / 60)) for k in range(57)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color=BLUE, w=1.6)
    blob(f, pts[0], 6, 6, "#1e88e5", color="#0d47a1")
    f.label(P(0, 120), "if a circling electron kept losing energy, it would spiral in", size=11, bold=True)
    f.label(P(0, -120), "and the atom would collapse (but real atoms are stable)", size=11, bold=True)
    return f

@fig
def bohr_shells():
    f = Fig("bohr_shells")
    c = P(0, 0)
    blob(f, c, 10, 10, "#212121", color="#212121")
    for k, (name, cap) in enumerate((("K", 2), ("L", 8), ("M", 18), ("N", 32))):
        R = 36 + 32 * k
        f.circle(c, R, color=INK, w=1.6)
        f.label(add(along(c, 90, R), (0, 4)), f"{name} (n = {k + 1})", size=11, bold=True)
        assert cap == 2 * (k + 1) ** 2
        f.label(add(c, (220, 90 - 36 * k)), f"{name}: at most 2 × {k + 1}² = {cap} electrons", anchor="start", size=11)
    f.label(add(c, (220, -70)), "energy rises from K outwards", anchor="start", size=11, color=RED, bold=True)
    return f

ISOTOPES = [("protium", 1, 0), ("deuterium", 1, 1), ("tritium", 1, 2), ("carbon-12", 6, 6), ("carbon-13", 6, 7), ("carbon-14", 6, 8)]

def nucleus(f, c, p, n):
    import random
    rnd = random.Random(p * 31 + n)
    items = ["p"] * p + ["n"] * n
    rnd.shuffle(items)
    pts = []
    for k, it in enumerate(items):
        if k == 0: q = c
        else:
            a = k * 137.5; r = 6.5 * math.sqrt(k)
            q = along(c, a, r)
        pts.append(q)
        blob(f, q, 6, 6, "#ef5350" if it == "p" else "#bdbdbd", color=INK)
    assert items.count("p") == p and items.count("n") == n

@fig
def isotopes():
    f = Fig("isotopes")
    for k, (name, p, n) in enumerate(ISOTOPES):
        x = (k % 3) * 200; y = -(k // 3) * 150
        nucleus(f, P(x, y), p, n)
        shells = config(p)
        for i, cnt in enumerate(shells):
            R = 34 + i * 16
            f.circle(P(x, y), R, color=GREY, w=1)
            for j in range(cnt): blob(f, along(P(x, y), 90 + 360 * j / cnt, R), 3, 3, "#1e88e5", color="#0d47a1")
        f.label(P(x, y - 72), f"{name}: {p} p, {n} n, {p} e", size=11, bold=True)
    f.label(P(200, 70), "red: proton · grey: neutron · blue: electron", size=11, color=GREY)
    return f

QUIZ_ATOMS = [("(a)", 3), ("(b)", 7), ("(c)", 13), ("(d)", 9)]

@fig
def atom_quiz():
    f = Fig("atom_quiz")
    for k, (lab, z) in enumerate(QUIZ_ATOMS):
        atom(f, P(k * 150, 0), z, lab, r0=18, dr=14, lab_size=13)
    return f

@fig
def magnesium():
    f = Fig("magnesium")
    atom(f, P(0, 0), 12, None, r0=24, dr=20)
    pointer(f, P(5, 5), "nucleus: 12 protons, 12 neutrons", "R", 70, 90, size=11)
    f.label(P(0, -84), "magnesium: K 2, L 8, M 2", size=12, bold=True)
    return f

@fig
def model_timeline():
    f = Fig("model_timeline")
    steps = [("Dalton, 1808", "indivisible solid ball"), ("Thomson, 1897", "positive sphere with electrons in it"),
             ("Rutherford, 1911", "tiny dense nucleus, mostly empty space"), ("Bohr, 1913", "electrons in fixed shells of fixed energy"),
             ("today", "electron clouds (quantum model)")]
    for k, (who, what) in enumerate(steps):
        x = k * 170
        c = P(x, 0)
        if k == 0: f.poly(ellipse(c, 30, 30), fill="#bdbdbd", color=INK)
        elif k == 1:
            f.poly(ellipse(c, 30, 30), fill="#ffcdd2", color=RED)
            for a in range(0, 360, 60): blob(f, along(c, a, 16), 3, 3, "#1e88e5", color="#0d47a1")
        elif k == 2:
            blob(f, c, 4, 4, RED, color=RED)
            for a in (20, 140, 260): f.poly(ellipse(c, 32, 12, rot=a), fill="none", color=GREY); blob(f, along(c, a, 32), 3, 3, "#1e88e5", color="#0d47a1")
        elif k == 3:
            blob(f, c, 5, 5, RED, color=RED)
            for R in (14, 24, 34): f.circle(c, R, color=INK, w=1.2)
            for a, R in ((90, 14), (270, 14), (40, 24), (200, 24)): blob(f, along(c, a, R), 3, 3, "#1e88e5", color="#0d47a1")
        else:
            import random
            rnd = random.Random(9)
            for _ in range(140):
                r = abs(rnd.gauss(0, 14)); a = rnd.uniform(0, 360)
                f.dot(along(c, a, min(r, 34)), color="#90caf9")
            blob(f, c, 4, 4, RED, color=RED)
        f.label(P(x, -50), who, size=11, bold=True)
        f.label(P(x, -66), what, size=9, color=GREY)
        if k: arrow(f, P(x - 130, 0), P(x - 42, 0), color=GREY, w=1.4)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
