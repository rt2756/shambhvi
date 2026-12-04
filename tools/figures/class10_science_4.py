"""Figures for class 10 science Ch 4, Carbon and its compounds. Drawn from our own coordinates.
Electron-dot pictures use class9_science_9.molecule(), which asserts that every atom ends with 8 outer electrons
(2 for hydrogen). Structural formulas are drawn from small text grids (atoms on even columns and rows, bonds between)
and every atom is asserted to have exactly its valency of bonds (C 4, N 3, O 2, H/Cl/Br 1); isomers drawn side by side
are asserted to have the same formula and different carbon skeletons. Equations drawn are checked with chem.balanced()."""
import os, sys, math
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from chem import balanced
from class9_science_2 import arrow, blob, box, GREY, BLUE, RED, GREEN, ORANGE
from class9_science_9 import molecule, electron
from class10_science_1 import tube, GLASS

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

VALENCY = {"C": 4, "H": 1, "O": 2, "N": 3, "Cl": 1, "Br": 1, "S": 2}
CODE = {"C": "C", "H": "H", "O": "O", "N": "N", "L": "Cl", "B": "Br", "S": "S"}
HB = {"-": 1, "=": 2, "#": 3}
VB = {"|": 1, "‖": 2}


def parse(grid):
    """Text grid -> atoms {(r, c): symbol}, bonds [((r, c), (r, c), order)]. Atoms sit on even rows and columns."""
    atoms, bonds = {}, []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch in CODE:
                assert r % 2 == 0 and c % 2 == 0, (grid, r, c)
                atoms[(r, c)] = CODE[ch]
    def at(r, c):
        return grid[r][c] if 0 <= r < len(grid) and 0 <= c < len(grid[r]) else " "
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch in HB:
                bonds.append(((r, c - 1), (r, c + 1), HB[ch]))
            elif ch in VB and at(r - 1, c) != ch:
                # a run of vertical bond marks is one long bond (lets a branch reach past a row of H atoms)
                e = r
                while at(e + 1, c) == ch: e += 1
                bonds.append(((r - 1, c), (e + 1, c), VB[ch]))
    for a, b, _ in bonds:
        assert a in atoms and b in atoms, (grid, a, b)
    return atoms, bonds


def formula(atoms):
    cnt = Counter(atoms.values())
    out = ""
    for el in ["C", "H"] + sorted(e for e in cnt if e not in ("C", "H")):
        if cnt.get(el):
            out += el + (str(cnt[el]) if cnt[el] > 1 else "")
    return out


def check_valency(atoms, bonds, name):
    used = Counter()
    for a, b, o in bonds:
        used[a] += o; used[b] += o
    for p, el in atoms.items():
        assert used[p] == VALENCY[el], f"{name}: {el} at {p} has {used[p]} bonds, needs {VALENCY[el]}"


def struct(f, grid, ox=0, oy=0, s=22, name=None, title=None, size=14, check=True):
    """Draw a structural formula; s = half the distance between neighbouring atoms."""
    atoms, bonds = parse(grid)
    if check: check_valency(atoms, bonds, name or grid[0])
    def X(rc): return P(ox + rc[1] * s, oy - rc[0] * s)
    for a, b, o in bonds:
        pa, pb = X(a), X(b); d = dirto(pa, pb)
        t = 9 if abs(math.sin(math.radians(d))) < 0.5 else 12   # letters are taller than wide
        pa, pb = along(pa, d, t), along(pb, d + 180, t)
        for k in range(o):
            off = (k - (o - 1) / 2) * 5
            f.seg(along(pa, d + 90, off), along(pb, d + 90, off), w=1.8)
    for p, el in atoms.items():
        f.label(add(X(p), (0, -5)), el, size=size, bold=(el != "H"), color=INK if el in ("C", "H") else RED)
    rows = len(grid); cols = max(len(r) for r in grid)
    if title:
        f.label(P(ox + (cols - 1) * s / 2, oy - (rows - 1) * s - 26), title, size=12, bold=True, color=BLUE)
    return atoms


# ---------------------------------------------------------------- electron-dot pictures

@fig
def dots_elements():
    f = Fig("dots_elements")
    molecule(f, [("H", P(0, 0), 1, False), ("H", P(52, 0), 1, True)], [(0, 1, 1)], title="H₂: H–H")
    molecule(f, [("O", P(200, 0), 6, False), ("O", P(252, 0), 6, True)], [(0, 1, 2)], title="O₂: O=O")
    molecule(f, [("N", P(400, 0), 5, False), ("N", P(452, 0), 5, True)], [(0, 1, 3)], title="N₂: N≡N")
    f.label(P(226, 70), "dots: one atom's outer electrons · crosses: the other atom's · shared pairs sit in the overlap", size=11, color=GREY)
    return f


def ch4_atoms(cx, cy):
    return [("C", P(cx, cy), 4, False), ("H", P(cx - 52, cy), 1, True), ("H", P(cx + 52, cy), 1, True),
            ("H", P(cx, cy + 52), 1, True), ("H", P(cx, cy - 52), 1, True)]


@fig
def dots_methane():
    f = Fig("dots_methane")
    molecule(f, ch4_atoms(0, 0), [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], title="CH₄: four single bonds", ty=-104)
    return f


@fig
def dots_ch2():
    """Ethane, ethene and ethyne: one, two and three shared pairs between the carbons."""
    f = Fig("dots_ch2")
    d = 36.8
    # ethane
    molecule(f, [("C", P(0, 0), 4, False), ("C", P(52, 0), 4, False), ("H", P(-52, 0), 1, True), ("H", P(0, 52), 1, True),
                 ("H", P(0, -52), 1, True), ("H", P(104, 0), 1, True), ("H", P(52, 52), 1, True), ("H", P(52, -52), 1, True)],
             [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 1), (1, 6, 1), (1, 7, 1)], title="ethane C₂H₆: C–C", ty=-104)
    # ethene
    x = 260
    molecule(f, [("C", P(x, 0), 4, False), ("C", P(x + 52, 0), 4, False), ("H", P(x - d, d), 1, True), ("H", P(x - d, -d), 1, True),
                 ("H", P(x + 52 + d, d), 1, True), ("H", P(x + 52 + d, -d), 1, True)],
             [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)], title="ethene C₂H₄: C=C", ty=-104)
    # ethyne
    x = 500
    molecule(f, [("C", P(x, 0), 4, False), ("C", P(x + 52, 0), 4, False), ("H", P(x - 52, 0), 1, True), ("H", P(x + 104, 0), 1, True)],
             [(0, 1, 3), (0, 2, 1), (1, 3, 1)], title="ethyne C₂H₂: C≡C", ty=-104)
    return f


@fig
def dots_small():
    """Answers: water, ammonia, carbon dioxide, chlorine."""
    f = Fig("dots_small")
    molecule(f, [("O", P(0, 0), 6, False), ("H", P(-52, 0), 1, True), ("H", P(0, -52), 1, True)], [(0, 1, 1), (0, 2, 1)], title="H₂O: two single bonds", ty=-110)
    molecule(f, [("N", P(220, 0), 5, False), ("H", P(168, 0), 1, True), ("H", P(272, 0), 1, True), ("H", P(220, -52), 1, True)],
             [(0, 1, 1), (0, 2, 1), (0, 3, 1)], title="NH₃: three single bonds", ty=-110)
    molecule(f, [("C", P(470, 0), 4, False), ("O", P(418, 0), 6, True), ("O", P(522, 0), 6, True)], [(0, 1, 2), (0, 2, 2)], title="CO₂: O=C=O", ty=-110)
    molecule(f, [("Cl", P(670, 0), 7, False), ("Cl", P(722, 0), 7, True)], [(0, 1, 1)], title="Cl₂: Cl–Cl", ty=-110)
    return f


@fig
def dots_exercise():
    """CH3Cl, H2S, F2 for the exercises."""
    f = Fig("dots_exercise")
    molecule(f, [("C", P(0, 0), 4, False), ("H", P(-52, 0), 1, True), ("Cl", P(52, 0), 7, True), ("H", P(0, 52), 1, True), ("H", P(0, -52), 1, True)],
             [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], title="CH₃Cl", ty=-104)
    molecule(f, [("S", P(240, 0), 6, False), ("H", P(188, 0), 1, True), ("H", P(240, -52), 1, True)], [(0, 1, 1), (0, 2, 1)], title="H₂S", ty=-104)
    molecule(f, [("F", P(400, 0), 7, False), ("F", P(452, 0), 7, True)], [(0, 1, 1)], title="F₂", ty=-104)
    return f


@fig
def dots_acid_ketone():
    """Ethanoic acid and propanone."""
    f = Fig("dots_acid_ketone")
    d = 36.8
    molecule(f, [("C", P(0, 0), 4, False), ("C", P(52, 0), 4, False), ("H", P(-52, 0), 1, True), ("H", P(0, 52), 1, True), ("H", P(0, -52), 1, True),
                 ("O", P(52, 52), 6, True), ("O", P(104, 0), 6, True), ("H", P(156, 0), 1, False)],
             [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (1, 5, 2), (1, 6, 1), (6, 7, 1)], title="ethanoic acid CH₃COOH", ty=-104)
    x = 400
    molecule(f, [("C", P(x, 0), 4, False), ("O", P(x, 52), 6, True), ("C", P(x - 52, 0), 4, False), ("C", P(x + 52, 0), 4, False),
                 ("H", P(x - 104, 0), 1, True), ("H", P(x - 52, 52), 1, True), ("H", P(x - 52, -52), 1, True),
                 ("H", P(x + 104, 0), 1, True), ("H", P(x + 52, 52), 1, True), ("H", P(x + 52, -52), 1, True)],
             [(0, 1, 2), (0, 2, 1), (0, 3, 1), (2, 4, 1), (2, 5, 1), (2, 6, 1), (3, 7, 1), (3, 8, 1), (3, 9, 1)], title="propanone CH₃COCH₃", ty=-104,
             lone_dirs={1: [45, 135]})
    return f


@fig
def dots_s8():
    """Eight sulphur atoms in a crown-shaped ring: each shares one pair with each neighbour and keeps two lone pairs."""
    f = Fig("dots_s8")
    R = 80
    pos = [along(P(0, 0), 90 + k * 45, R) for k in range(8)]
    for k in range(8):
        a, b = pos[k], pos[(k + 1) % 8]
        d = dirto(a, b); mid = mul(add(a, b), 0.5)
        electron(f, along(mid, d, -4.5), k % 2 == 1); electron(f, along(mid, d, 4.5), k % 2 == 0)
    for k, p in enumerate(pos):
        f.label(add(p, (0, -6)), "S", size=16, bold=True)
        out = 90 + k * 45
        for s in (-1, 1):
            q = along(p, out + s * 38, 20)
            for t in (-1, 1): electron(f, along(q, out + s * 38 + 90, t * 4.5), k % 2 == 1)
    shared, lone = 2 * 2, 2 * 2
    assert shared + lone == 8           # each S: 2 bonds (4 electrons) + 2 lone pairs (4 electrons)
    f.label(P(0, -R - 52), "S₈: a ring of eight S atoms, each with two single bonds", size=12, bold=True)
    return f


# ---------------------------------------------------------------- structural formulas

ALKANES = [("methane", ["  H  ", "  |  ", "H-C-H", "  |  ", "  H  "]),
           ("ethane", ["  H H  ", "  | |  ", "H-C-C-H", "  | |  ", "  H H  "]),
           ("propane", ["  H H H  ", "  | | |  ", "H-C-C-C-H", "  | | |  ", "  H H H  "]),
           ("butane", ["  H H H H  ", "  | | | |  ", "H-C-C-C-C-H", "  | | | |  ", "  H H H H  "])]


@fig
def alkanes():
    f = Fig("alkanes")
    x = 0
    for k, (name, g) in enumerate(ALKANES):
        atoms = struct(f, g, ox=x, oy=0, title=None)
        n = sum(1 for v in atoms.values() if v == "C")
        assert formula(atoms) == (f"C{n}H{2 * n + 2}" if n > 1 else "CH4")
        f.label(P(x + (len(g[0]) - 1) * 11, -112), f"{name}", size=12, bold=True)
        f.label(P(x + (len(g[0]) - 1) * 11, -128), formula(atoms).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")), size=12, color=BLUE)
        x += (len(g[0]) + 2) * 22
    f.label(P(x / 2 - 30, 34), "each step adds one –CH₂– unit", size=11, color=GREY)
    return f


@fig
def ethene_steps():
    """Building ethene: join the carbons, fill with H, one valency left on each C, so make a double bond."""
    f = Fig("ethene_steps")
    struct(f, ["C-C"], ox=0, oy=0, check=False)
    f.label(P(22, -40), "1. join the carbons", size=11)
    struct(f, ["  H H  ", "  | |  ", "H-C-C-H"], ox=150, oy=44, check=False)
    f.label(P(150 + 66, -40), "2. add H: each C has", size=11); f.label(P(150 + 66, -54), "only 3 bonds", size=11, color=RED)
    atoms = struct(f, ["  H H  ", "  | |  ", "H-C=C-H"], ox=350, oy=44)
    assert formula(atoms) == "C2H4"
    f.label(P(350 + 66, -40), "3. make a double bond:", size=11); f.label(P(350 + 66, -54), "every C has 4 ✓", size=11, color=GREEN)
    arrow(f, P(60, 0), P(130, 0)); arrow(f, P(300, 0), P(340, 0))
    return f


BUTANES = [("butane (straight chain)", ["  H H H H  ", "  | | | |  ", "H-C-C-C-C-H", "  | | | |  ", "  H H H H  "]),
           ("2-methylpropane (branched)", ["    H    ", "    |    ", "  H-C-H  ", "    |    ", "  H | H  ", "  | | |  ", "H-C-C-C-H", "  | | |  ", "  H H H  "])]
PENTANES = [("pentane", ["  H H H H H  ", "  | | | | |  ", "H-C-C-C-C-C-H", "  | | | | |  ", "  H H H H H  "]),
            ("2-methylbutane", ["    H      ", "    |      ", "  H-C-H    ", "    |      ", "  H | H H  ", "  | | | |  ", "H-C-C-C-C-H", "  | | | |  ", "  H H H H  "]),
            ("2,2-dimethylpropane", ["    H    ", "    |    ", "  H-C-H  ", "    |    ", "  H | H  ", "  | | |  ", "H-C-C-C-H", "  | | |  ", "  H | H  ", "    |    ", "  H-C-H  ", "    |    ", "    H    "])]


def carbon_signature(atoms, bonds):
    cs = {p for p, e in atoms.items() if e == "C"}
    deg = Counter()
    for a, b, o in bonds:
        if a in cs and b in cs: deg[a] += 1; deg[b] += 1
    return tuple(sorted(deg[c] for c in cs))


def isomer_set(f, items, name):
    x, forms, sigs = 0, set(), set()
    for title, g in items:
        atoms = struct(f, g, ox=x, oy=0)
        _, bonds = parse(g)
        forms.add(formula(atoms)); sigs.add(carbon_signature(atoms, bonds))
        f.label(P(x + (max(len(r) for r in g) - 1) * 11, -(len(g) - 1) * 22 - 28), title, size=12, bold=True)
        x += (max(len(r) for r in g) + 3) * 22
    assert len(forms) == 1 and len(sigs) == len(items), name
    return forms.pop()


@fig
def butane_isomers():
    f = Fig("butane_isomers")
    assert isomer_set(f, BUTANES, "butane") == "C4H10"
    return f


@fig
def pentane_isomers():
    f = Fig("pentane_isomers")
    assert isomer_set(f, PENTANES, "pentane") == "C5H12"
    return f


def ring(f, n, c, R, kind="skeleton", doubles=(), title=None):
    pos = [along(c, 90 + k * 360 / n, R) for k in range(n)]
    hcount = {}
    for k in range(n):
        a, b = pos[k], pos[(k + 1) % n]; d = dirto(a, b)
        pa, pb = along(a, d, 12), along(b, d + 180, 12)
        f.seg(pa, pb, w=1.8)
        if k in doubles:
            inward = dirto(mul(add(a, b), 0.5), c)
            f.seg(along(along(pa, d, 4), inward, 6), along(along(pb, d + 180, 4), inward, 6), w=1.8)
    for k, p in enumerate(pos):
        f.label(add(p, (0, -5)), "C", size=14, bold=True)
        nbond = 2 + (k in doubles) + ((k - 1) % n in doubles)
        h = 4 - nbond if kind == "full" else 0
        hcount[k] = 4 - nbond
        out = 90 + k * 360 / n
        for j in range(h):
            a = out + (0 if h == 1 else (-25 if j == 0 else 25))
            q = along(p, a, 40)
            f.seg(along(p, a, 10), along(q, a + 180, 9), w=1.8)
            f.label(add(q, (0, -5)), "H", size=13)
    if title: f.label(add(c, (0, -R - (60 if kind == "full" else 34))), title, size=12, bold=True, color=BLUE)
    return sum(hcount.values())


@fig
def rings():
    f = Fig("rings")
    assert ring(f, 6, P(0, 0), 46, title="cyclohexane skeleton") == 12
    assert ring(f, 6, P(200, 0), 46, kind="full", title="cyclohexane C₆H₁₂") == 12
    assert ring(f, 5, P(420, 0), 42, kind="full", title="cyclopentane C₅H₁₀") == 10
    assert ring(f, 6, P(630, 0), 46, kind="full", doubles=(0, 2, 4), title="benzene C₆H₆") == 6
    return f


@fig
def functional():
    """Answers: ethanoic acid, bromopentane, butanone, hexanal."""
    f = Fig("functional")
    items = [("ethanoic acid", ["  H O    ", "  | ‖    ", "H-C-C-O-H", "  |      ", "  H      "], "C2H4O2"),
             ("1-bromopentane", ["  H H H H H  ", "  | | | | |  ", "B-C-C-C-C-C-H", "  | | | | |  ", "  H H H H H  "], "C5H11Br"),
             ("butanone", ["  H O H H  ", "  | ‖ | |  ", "H-C-C-C-C-H", "  |   | |  ", "  H   H H  "], "C4H8O"),
             ("hexanal", ["  H H H H H O", "  | | | | | ‖", "H-C-C-C-C-C-C", "  | | | | | |", "  H H H H H H"], "C6H12O")]
    x, y = 0, 0
    for k, (name, g, want) in enumerate(items):
        if k == 2: x, y = 0, -170
        atoms = struct(f, g, ox=x, oy=y)
        assert formula(atoms) == want, (name, formula(atoms))
        f.label(P(x + (max(len(r) for r in g) - 1) * 11, y - (len(g) - 1) * 22 - 28), name, size=12, bold=True)
        x += (max(len(r) for r in g) + 4) * 22
    return f


@fig
def name_these():
    """The three compounds to name."""
    f = Fig("name_these")
    g1 = ["  H H    ", "  | |    ", "H-C-C-B  ", "  | |    ", "  H H    "]
    g2 = ["  H  ", "  |  ", "H-C=O"]
    g3 = ["  H H H H      ", "  | | | |      ", "H-C-C-C-C-C#C-H", "  | | | |      ", "  H H H H      "]
    a1 = struct(f, g1, ox=0, oy=0); a2 = struct(f, g2, ox=200, oy=-22); a3 = struct(f, g3, ox=340, oy=0)
    assert formula(a1) == "C2H5Br" and formula(a2) == "CH2O" and formula(a3) == "C6H10"
    for x, t in ((66, "(i)"), (222, "(ii)"), (494, "(iii)")):
        f.label(P(x, -116), t, size=13, bold=True)
    return f


@fig
def allotropes():
    """Diamond: each C joined to 4 others in 3-D; graphite: flat layers of hexagons, each C joined to 3 others."""
    f = Fig("allotropes")
    c = P(0, 0)
    for a in (90, 210, 330):
        p = along(c, a, 60); f.seg(c, p, w=2.4); blob(f, p, 9, 9, "#90a4ae", color=INK)
    p = P(14, -22); f.seg(c, p, w=2.4, dash="5,4"); blob(f, p, 9, 9, "#cfd8dc", color=INK)
    blob(f, c, 10, 10, "#455a64", color=INK)
    f.label(P(0, -88), "diamond: each C bonded to 4 others", size=12, bold=True)
    f.label(P(0, -104), "in a rigid 3-D network → very hard", size=11, color=GREY)
    # graphite layers
    s = 22
    for layer, (ox, oy, col) in enumerate(((220, 30, INK), (232, -30, GREY))):
        for i in range(3):
            cx = ox + i * s * math.sqrt(3)
            pts = [along(P(cx, oy), 30 + 60 * k, s) for k in range(6)]
            for k in range(6): f.seg(pts[k], pts[(k + 1) % 6], color=col, w=1.8 if layer == 0 else 1.4)
    f.label(P(270, -88), "graphite: each C bonded to 3 others", size=12, bold=True)
    f.label(P(270, -104), "in flat hexagon layers → layers slide; free electrons conduct", size=11, color=GREY)
    return f


@fig
def micelle():
    """Soap molecules: ionic heads in the water, hydrocarbon tails in the oily dirt at the centre."""
    f = Fig("micelle")
    blob(f, P(0, 0), 40, 40, "#ffe082", color="#f9a825")
    f.label(P(0, -5), "oily dirt", size=11, bold=True)
    n = 16
    for k in range(n):
        a = k * 360 / n
        head = along(P(0, 0), a, 78)
        tail = [along(P(0, 0), a + (6 if j % 2 else -6), 74 - j * 9) for j in range(5)]
        for j in range(len(tail) - 1): f.seg(tail[j], tail[j + 1], color=GREY, w=1.6)
        blob(f, head, 6, 6, "#1e88e5", color="#0d47a1")
        f.label(add(head, (0, -3)), "−", size=9, bold=True, color="#ffffff")
    # one molecule explained
    x0 = 160
    for j in range(7): f.seg(P(x0 + j * 12, (j % 2) * 6), P(x0 + (j + 1) * 12, ((j + 1) % 2) * 6), color=GREY, w=1.6)
    blob(f, P(x0 + 92, 3), 7, 7, "#1e88e5", color="#0d47a1")
    f.label(P(x0 + 40, 22), "tail: hydrocarbon chain", size=11); f.label(P(x0 + 40, 8 - 30), "hydrophobic: likes oil", size=10, color=GREY)
    f.label(P(x0 + 140, 22), "head: ionic", size=11); f.label(P(x0 + 140, 8 - 46), "hydrophilic: likes water", size=10, color=BLUE)
    f.label(P(0, -104), "a micelle in water", size=12, bold=True)
    return f


@fig
def micelle_reversed():
    """Soap in a hydrocarbon solvent: now the tails face out into the oil and the ionic heads huddle round a drop of water."""
    f = Fig("micelle_reversed")
    blob(f, P(0, 0), 26, 26, "#bbdefb", color="#1e88e5")
    f.label(P(0, -5), "water", size=11, bold=True)
    n = 12
    for k in range(n):
        a = k * 360 / n
        head = along(P(0, 0), a, 34)
        tail = [along(P(0, 0), a + (6 if j % 2 else -6), 42 + j * 9) for j in range(5)]
        assert dist(head, P(0, 0)) < dist(tail[-1], P(0, 0))   # heads inside, tails outside
        for j in range(len(tail) - 1): f.seg(tail[j], tail[j + 1], color=GREY, w=1.6)
        blob(f, head, 6, 6, "#1e88e5", color="#0d47a1")
        f.label(add(head, (0, -3)), "−", size=9, bold=True, color="#ffffff")
    f.label(P(0, -104), "soap in a hydrocarbon: turned inside out", size=12, bold=True)
    f.label(P(0, -120), "tails out in the oil, heads in", size=11, color=GREY)
    return f


@fig
def ester():
    """Ethanol + ethanoic acid warmed in a water bath with a little concentrated sulphuric acid gives a sweet-smelling ester."""
    assert balanced("CH3COOH + CH3CH2OH -> CH3COOCH2CH3 + H2O")
    f = Fig("ester")
    f.poly([P(-78, 2), P(78, 2), P(78, 70), P(-78, 70)], fill="#e3f2fd", color="#e3f2fd")
    f.seg(P(-80, 100), P(-80, 0), color=GLASS, w=2.4); f.seg(P(-80, 0), P(80, 0), color=GLASS, w=2.4); f.seg(P(80, 0), P(80, 100), color=GLASS, w=2.4)
    tube(f, 0, 14, h=130, fill="#fff9c4", level=0.35)
    f.seg(P(-110, -6), P(110, -6), w=3)
    for k in range(3): f.seg(P(-60 + 60 * k, -6), P(-60 + 60 * k, -40), w=2)
    blob(f, P(0, -52), 10, 14, "#64b5f6", color="#1e88e5")
    f.label(P(140, 50), "warm water bath", anchor="start", size=11)
    f.label(P(140, 30), "(at least 5 minutes)", anchor="start", size=11, color=GREY)
    f.label(P(0, 170), "ethanol + ethanoic acid + a few drops of conc. H₂SO₄", size=11)
    return f


@fig
def hard_water():
    """Soap in soft and hard water, and soap vs detergent in hard water."""
    f = Fig("hard_water")
    cases = [("distilled water + soap", "lots of foam", False, 4), ("hard water + soap", "little foam, scum", True, 1),
             ("hard water + detergent", "lots of foam", False, 4)]
    for k, (lab, res, scum, foam) in enumerate(cases):
        x = k * 150
        tube(f, x, 0, h=140, w=36, fill="#e3f2fd", level=0.5)
        for j in range(foam * 3):
            f.circle(P(x - 12 + (j % 4) * 8, 72 + (j // 4) * 8), 4, color=GREY, w=1.2)
        if scum:
            for j in range(9): blob(f, P(x - 12 + (j % 5) * 6, 64 + (j // 5) * 4), 3, 2, "#eeeeee", color=GREY)
        f.label(P(x, -22), lab, size=11, bold=True)
        f.label(P(x, -38), res, size=11, color=RED if scum else GREEN)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
