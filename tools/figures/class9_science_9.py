"""Figures for class 9 science Ch 9, Atomic foundations of matter. Covalent molecules are drawn as overlapping outer
shells: each bond puts its shared pair (or pairs) in the overlap, and every atom is asserted to end with 8 outer
electrons (2 for hydrogen) counting the shared ones. Ion pictures are drawn from electron counts (asserted against
the protons to give the charge written). The salt lattice alternates ions so every Na+ touches only Cl- (asserted)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE
from class9_science_8 import config

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def electron(f, p, cross):
    if cross:
        f.seg(add(p, (-3.5, -3.5)), add(p, (3.5, 3.5)), color=RED, w=2); f.seg(add(p, (-3.5, 3.5)), add(p, (3.5, -3.5)), color=RED, w=2)
    else:
        blob(f, p, 3.6, 3.6, "#1e88e5", color="#0d47a1")

def molecule(f, atoms, bonds, R=34, title=None, ty=-70, lone_dirs=None):
    """atoms: list of (symbol, centre, outer electrons, marker) ; bonds: (i, j, order). Shared pairs go in the overlap.
    lone_dirs: optional {atom index: [angles]} to place that atom's lone pairs by hand where the free sides are crowded."""
    shared = {i: 0 for i in range(len(atoms))}
    used_dirs = {i: [] for i in range(len(atoms))}
    for i, j, order in bonds:
        ci, cj = atoms[i][1], atoms[j][1]
        d = dirto(ci, cj); mid = mul(add(ci, cj), 0.5)
        for k in range(order):
            off = (k - (order - 1) / 2) * 11
            for s, who in ((-1, i), (1, j)):
                p = along(along(mid, d + 90, off), d, s * 4.5)
                electron(f, p, atoms[who][3])
        shared[i] += order; shared[j] += order
        used_dirs[i].append(d); used_dirs[j].append((d + 180) % 360)
    for idx, (sym, c, n, mark) in enumerate(atoms):
        f.circle(c, R, color=GREY, w=1.4)
        f.label(add(c, (0, -6)), sym, size=16, bold=True)
        lone = n - shared[idx]
        full = 2 if sym == "H" else 8
        assert n + shared[idx] == full, f"{sym}: {n} own + {shared[idx]} shared != {full}"
        # place lone electrons in pairs in the free directions
        free = [a for a in range(0, 360, 90) if all(abs(((a - u + 180) % 360) - 180) > 50 for u in used_dirs[idx])]
        if lone_dirs and idx in lone_dirs: free = lone_dirs[idx]
        pairs = lone // 2; single = lone % 2
        for k in range(pairs):
            a = free[k % len(free)]
            for s in (-1, 1): electron(f, along(along(c, a, R), a + 90, s * 5), mark)
        if single: electron(f, along(c, free[pairs % len(free)], R), mark)
    if title: f.label(P(sum(a[1][0] for a in atoms) / len(atoms), ty), title, size=12, bold=True)

@fig
def covalent_elements():
    f = Fig("covalent_elements")
    molecule(f, [("H", P(0, 0), 1, False), ("H", P(52, 0), 1, True)], [(0, 1, 1)], title="H₂: H–H (one shared pair)")
    molecule(f, [("Cl", P(200, 0), 7, False), ("Cl", P(252, 0), 7, True)], [(0, 1, 1)], title="Cl₂: Cl–Cl (one shared pair)")
    molecule(f, [("O", P(400, 0), 6, False), ("O", P(452, 0), 6, True)], [(0, 1, 2)], title="O₂: O=O (two shared pairs)")
    molecule(f, [("N", P(600, 0), 5, False), ("N", P(652, 0), 5, True)], [(0, 1, 3)], title="N₂: N≡N (three shared pairs)")
    f.label(P(330, 60), "blue dots: electrons from one atom · red crosses: from the other · the overlap holds the shared electrons", size=11, color=GREY)
    return f

@fig
def covalent_compounds():
    f = Fig("covalent_compounds")
    molecule(f, [("H", P(0, 0), 1, True), ("Cl", P(52, 0), 7, False)], [(0, 1, 1)], title="HCl: H–Cl")
    molecule(f, [("O", P(240, 0), 6, False), ("H", P(188, 0), 1, True), ("H", P(240, -52), 1, True)], [(0, 1, 1), (0, 2, 1)], title="H₂O: H–O–H", ty=-110)
    molecule(f, [("C", P(430, 0), 4, False), ("O", P(378, 0), 6, True), ("O", P(482, 0), 6, True)], [(0, 1, 2), (0, 2, 2)], title="CO₂: O=C=O")
    molecule(f, [("N", P(650, 0), 5, False), ("H", P(598, 0), 1, True), ("H", P(702, 0), 1, True), ("H", P(650, -52), 1, True)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], title="NH₃: three N–H bonds", ty=-110)
    return f

@fig
def h2s():
    f = Fig("h2s")
    molecule(f, [("S", P(0, 0), 6, False), ("H", P(-52, 0), 1, True), ("H", P(0, -52), 1, True)], [(0, 1, 1), (0, 2, 1)], title="H₂S: H–S–H", ty=-110)
    return f

def shells(f, c, counts, label=None, nucleus=None, r0=16, dr=13, charge=None):
    blob(f, c, 8, 8, "#212121", color="#212121")
    if nucleus: f.label(add(c, (0, -4)), nucleus, size=8, color="#ffffff", bold=True)
    for i, n in enumerate(counts):
        R = r0 + i * dr
        f.circle(c, R, color=INK, w=1.3)
        for k in range(n): blob(f, along(c, 90 + 360 * k / n + i * 13, R), 3, 3, "#1e88e5", color="#0d47a1")
    Rm = r0 + (len(counts) - 1) * dr
    if charge: f.label(add(c, (Rm + 6, Rm - 4)), charge, anchor="start", size=14, bold=True, color=RED)
    if label: f.label(add(c, (0, -Rm - 18)), label, size=11, bold=True)

@fig
def ions():
    f = Fig("ions")
    for k, (z, before, after, ch, name1, name2, gain) in enumerate(((11, [2, 8, 1], [2, 8], "+", "sodium atom Na (2, 8, 1)", "sodium ion Na⁺ (2, 8)", False),
                                                                   (17, [2, 8, 7], [2, 8, 8], "−", "chlorine atom Cl (2, 8, 7)", "chloride ion Cl⁻ (2, 8, 8)", True))):
        y = -k * 150
        assert sum(before) == z
        charge = z - sum(after)
        assert (charge == 1 and ch == "+") or (charge == -1 and ch == "−")
        shells(f, P(0, y), before, name1)
        arrow(f, P(70, y), P(160, y), color=INK)
        f.label(P(115, y + 10), "gains 1 e⁻" if gain else "loses 1 e⁻", size=10, color=RED, bold=True)
        shells(f, P(240, y), after, name2, charge=ch)
    return f

@fig
def nacl_transfer():
    f = Fig("nacl_transfer")
    shells(f, P(0, 0), [2, 8, 1], "Na")
    shells(f, P(170, 0), [2, 8, 7], "Cl")
    f.carc(P(85, 20), 60, 30, 150, color=RED, w=2)
    arrow(f, along(P(85, 20), 40, 60), along(P(85, 20), 30, 60), color=RED, w=2)
    f.label(P(85, 92), "one electron moves from Na to Cl", size=11, bold=True, color=RED)
    arrow(f, P(240, 0), P(300, 0))
    shells(f, P(370, 0), [2, 8], "Na⁺", charge="+")
    shells(f, P(500, 0), [2, 8, 8], "Cl⁻", charge="−")
    f.label(P(435, -80), "opposite charges attract: the ionic bond", size=11, bold=True)
    return f

@fig
def nacl_lattice():
    f = Fig("nacl_lattice")
    n = 6; s = 44
    for i in range(n):
        for j in range(n):
            if i < n - 1: f.seg(P(i * s, j * s), P((i + 1) * s, j * s), color=GREY, w=1)
            if j < n - 1: f.seg(P(i * s, j * s), P(i * s, (j + 1) * s), color=GREY, w=1)
    for i in range(n):
        for j in range(n):
            na = (i + j) % 2 == 0
            for di, dj in ((1, 0), (0, 1)):
                if i + di < n and j + dj < n: assert ((i + di + j + dj) % 2 == 0) != na
            blob(f, P(i * s, j * s), 9 if na else 15, 9 if na else 15, "#b39ddb" if na else "#a5d6a7", color=INK)
            f.label(P(i * s, j * s - 4), "Na⁺" if na else "Cl⁻", size=8, bold=True)
    f.label(P((n - 1) * s / 2, -30), "every Na⁺ is surrounded by Cl⁻ ions and every Cl⁻ by Na⁺ (one layer shown)", size=11, bold=True)
    return f

def crisscross(f, ox, a, b, va, vb, result):
    f.label(P(ox, 40), a, size=16, bold=True); f.label(P(ox + 70, 40), b, size=16, bold=True)
    f.label(P(ox, 0), va, size=13, color=RED, bold=True); f.label(P(ox + 70, 0), vb, size=13, color=BLUE, bold=True)
    arrow(f, P(ox + 8, 8), P(ox + 62, 32), color=RED, w=1.6)
    arrow(f, P(ox + 62, 8), P(ox + 8, 32), color=BLUE, w=1.6)
    f.label(P(ox + 35, -40), result, size=15, bold=True)

@fig
def criss_cross():
    f = Fig("criss_cross")
    crisscross(f, 0, "Ca", "Cl", "2+", "1−", "CaCl₂")
    crisscross(f, 190, "Al", "O", "3+", "2−", "Al₂O₃")
    crisscross(f, 380, "Mg", "O", "2+", "2−", "Mg₂O₂ → MgO")
    crisscross(f, 570, "Al", "SO₄", "3+", "2−", "Al₂(SO₄)₃")
    f.label(P(320, 80), "write the charges under the symbols, swap the numbers, then simplify", size=11, color=GREY)
    return f

@fig
def conductivity():
    f = Fig("conductivity")
    f.seg(P(0, 0), P(0, 140), color=GREY, w=2.4); f.seg(P(160, 0), P(160, 140), color=GREY, w=2.4)
    f.seg(P(-20, 0), P(-20, 120), color=GREY, w=2.4); f.seg(P(180, 0), P(180, 120), color=GREY, w=2.4)
    f.seg(P(-20, 0), P(180, 0), color=GREY, w=2.4)
    f.poly([P(-18, 2), P(178, 2), P(178, 80), P(-18, 80)], fill="#e3f2fd", color="#e3f2fd")
    f.poly([P(40, 30), P(52, 30), P(52, 150), P(40, 150)], fill="#424242", color=INK)
    f.poly([P(108, 30), P(120, 30), P(120, 150), P(108, 150)], fill="#424242", color=INK)
    f.poly([P(10, 150), P(150, 150), P(150, 160), P(10, 160)], fill="#d7ccc8", color=INK)
    f.seg(P(46, 160), P(46, 220), color=INK, w=1.6); f.seg(P(46, 220), P(80, 220), color=INK, w=1.6)
    f.poly([P(80, 210), P(120, 210), P(120, 230), P(80, 230)], fill="#fff59d", color=INK); f.label(P(100, 214), "9 V", size=10, bold=True)
    f.seg(P(120, 220), P(170, 220), color=INK, w=1.6)
    blob(f, P(184, 220), 14, 14, "#fff176", color=ORANGE); f.label(P(184, 244), "bulb", size=10)
    f.seg(P(198, 220), P(230, 220), color=INK, w=1.6); f.seg(P(230, 220), P(230, 180), color=INK, w=1.6); f.seg(P(230, 180), P(114, 180), color=INK, w=1.6); f.seg(P(114, 180), P(114, 160), color=INK, w=1.6)
    for x, y, s in ((20, 50, "+"), (70, 30, "−"), (90, 60, "+"), (140, 40, "−"), (30, 20, "−"), (150, 66, "+")):
        f.label(P(x, y), s, size=13, bold=True, color=RED if s == "+" else BLUE)
    pointer(f, P(178, 50), "salt water: free ions carry the current, so the bulb glows", "R", 0, 70, size=10)
    pointer(f, P(46, 120), "electrodes", "L", 0, 70, size=10)
    return f

QUIZ = [("(i)", [2, 7, 8]), ("(ii)", [2, 8, 8]), ("(iii)", [2, 8, 9]), ("(iv)", [2, 8, 7])]

@fig
def chloride_quiz():
    f = Fig("chloride_quiz")
    for k, (lab, cnt) in enumerate(QUIZ):
        shells(f, P(k * 140, 0), cnt, lab, r0=16, dr=15)
    assert [sum(c) for _, c in QUIZ] == [17, 18, 19, 17]
    return f

@fig
def mass_balance():
    f = Fig("mass_balance")
    for k, (lab, sealed, reading) in enumerate((("open flask: gas escapes", False, "61.4 g → 60.5 g"), ("balloon on top: gas trapped", True, "61.4 g → 61.4 g"))):
        x = k * 260
        f.poly([P(x - 80, 0), P(x + 80, 0), P(x + 80, 20), P(x - 80, 20)], fill="#cfd8dc", color=INK)
        f.label(P(x, 4), reading, size=11, bold=True, color=RED if not sealed else GREEN)
        f.poly([P(x - 40, 22), P(x + 40, 22), P(x + 12, 90), P(x + 12, 120), P(x - 12, 120), P(x - 12, 90)], fill="#e3f2fd", color=GREY)
        f.poly([P(x - 36, 24), P(x + 36, 24), P(x + 22, 56), P(x - 22, 56)], fill="#fff9c4", color="#fff9c4")
        if sealed:
            f.poly(ellipse(P(x, 150), 26, 32), fill="#ef9a9a", color=RED)
        else:
            for dx in (-10, 4, 14): arrow(f, P(x + dx, 122), P(x + dx * 1.6, 160), color=GREY, w=1.4)
            f.label(P(x + 40, 150), "CO₂ escapes", anchor="start", size=10, color=GREY)
        f.label(P(x, -18), lab, size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
