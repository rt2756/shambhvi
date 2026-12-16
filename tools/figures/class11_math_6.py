"""Figures for class 11 Maths Ch 6, Permutations and Combinations -> assets/img/class11/math/6/*.svg

Everything that is counted in a picture is produced by itertools or by a loop and its number asserted, so a picture can't show
one case too many or too few.
"""
import math, os, sys
from itertools import combinations, permutations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/6")
COL = [GIVEN, ASK, ANS, ORANGE, PURPLE, "#00838f"]


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def blank(name, w, h, unit=40): return Plot(name, (0, w), (0, h), unit)
def ring(p, at, r=14, color=INK, fill="none", w=1.8):
    a, b = p.T(at); p.items.append(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>')
def box(p, x, y, w, h, color=INK, fill="none", sw=1.8, dash=None):
    a, b = p.T((x, y + h)); d = f' stroke-dasharray="{dash}"' if dash else ""
    p.items.append(f'<rect x="{a}" y="{b}" width="{w*p.ux:.1f}" height="{h*p.uy:.1f}" rx="4" fill="{fill}" stroke="{color}" stroke-width="{sw}"{d}/>')
def disc(p, at, s, color=GIVEN, r=14, size=15):
    ring(p, at, r, color, "#ffffff", 2.2); p.text(at, s, color=color, size=size)
def polar(r, k, n, c=(0, 0), start=90): a = math.radians(start - 360*k/n); return c[0] + r*math.cos(a), c[1] + r*math.sin(a)


# ---------------------------------------------------------------- 6.1 counting principle
p = blank("tree", 8, 6.2); ends = 0
for i in range(3):
    y = 5.1 - 2*i; p.seg((0.5, 3.1), (3, y), color=HELP); p.text((3, y), f"$T_{i+1}$", at="n", color=GIVEN, gap=6)
    p.dot((3, y), color=GIVEN)
    for j in range(2):
        z = y + 0.45 - 0.9*j; p.seg((3, y), (5.6, z), color=HELP); p.dot((5.6, z), color=ORANGE); ends += 1
        p.text((5.6, z), f"$S_{j+1}$", at="n", color=ORANGE, size=13, gap=4); p.text((6.1, z), f"$T_{i+1}S_{j+1}$", at="e", color=ANS)
assert ends == 6
p.dot((0.5, 3.1)); p.text((0.5, 3.1), "start", at="s"); p.text((3, 0.2), "trousers", color=GIVEN, at="s"); p.text((5.6, 0.2), "shirt", color=ORANGE, at="s")
fig("tree", p)

p = blank("slots", 7, 2.2, 46)
for k, (a, b) in enumerate(zip(("4 left", "3 left", "2 left", "1 left"), "4321")):
    box(p, 0.3 + 1.7*k, 0.9, 1.1, 0.9, GIVEN, "#f5fbff"); p.text((0.85 + 1.7*k, 1.35), f"${b}$", color=GIVEN, size=20); p.text((0.85 + 1.7*k, 0.9), a, at="s", size=13)
    if k < 3: p.text((1.7 + 1.7*k, 1.35), r"$\times$", size=17)
fig("slots", p)

# ---------------------------------------------------------------- 6.4 identical letters
p = blank("root", 9, 4.4); L = ["R", "O_1", "O_2", "T"]; words = {}
for q in permutations(L): words.setdefault("".join(x[0] for x in q), []).append(q)
assert len(words) == 12 and all(len(v) == 2 for v in words.values())
for k, w in enumerate(("ROOT", "ROTO", "TOOR")):
    y = 3.6 - 1.4*k
    for j, q in enumerate(sorted(words[w], key=lambda q: q.index("O_1"))):
        for i, x in enumerate(q): p.text((0.5 + 0.7*i, y + 0.28 - 0.56*j), f"${x}$", color=ASK if "1" in x else GIVEN if "2" in x else INK, size=17)
    p.arrow((3.5, y + 0.28), (5.3, y + 0.05), color=HELP, w=1.6); p.arrow((3.5, y - 0.28), (5.3, y - 0.05), color=HELP, w=1.6)
    p.text((5.6, y), w, at="e", color=ANS, size=18)
fig("root", p)

# ---------------------------------------------------------------- 6.3 and 6.6 block and gaps
p = blank("block", 9, 1.9, 44); box(p, 0.15, 0.55, 2.6, 0.9, ORANGE, "#fff8ee")
for i, x in enumerate("AUE"): p.text((0.6 + 0.85*i, 1.0), x, color=ORANGE, size=19)
for i, x in enumerate("DGHTR"): box(p, 3.1 + 1.1*i, 0.55, 0.85, 0.9, GIVEN, "#f5fbff"); p.text((3.52 + 1.1*i, 1.0), x, color=GIVEN, size=19)
p.text((1.45, 0.5), "one block", at="s", color=ORANGE, size=14); p.text((5.75, 0.5), "five single letters", at="s", color=GIVEN, size=14); fig("block", p)

p = blank("gaps", 11, 1.7, 40)
for i in range(6): box(p, 0.1 + 1.8*i, 0.65, 0.7, 0.7, ASK, "#fff5f5", 1.6, "4 3"); p.text((0.45 + 1.8*i, 0.6), f"gap {i+1}", at="s", size=12, color=ASK)
for i in range(5): disc(p, (1.35 + 1.8*i, 1.0), "$G$", GIVEN, 15)
fig("gaps", p)

# ---------------------------------------------------------------- 6.5 pairs out of four
p = Plot("pairs", (-2, 2), (-2, 2), 52); V = {x: polar(1.45, k, 4, start=135) for k, x in enumerate("ABCD")}; E = list(combinations("ABCD", 2)); assert len(E) == 6
for a, b in E: p.seg(V[a], V[b], color=HELP)
for x in V: disc(p, V[x], f"${x}$", GIVEN, 15)
fig("pairs", p)

# ---------------------------------------------------------------- J2 choosing with gaps
p = blank("apart", 12.2, 1.5, 36); pick = {2, 5, 7, 11}; assert all(b - a > 1 for a, b in combinations(sorted(pick), 2))
for k in range(1, 13):
    on = k in pick; ring(p, (k - 0.4, 0.95), 12, ASK if on else HELP, "#ffcdd2" if on else "#ffffff"); p.text((k - 0.4, 0.95), f"${k}$", size=13, color=ASK if on else INK)
fig("apart", p)

# ---------------------------------------------------------------- J3 circles
def table(order, cap=None, r=1.15, names=None):
    p = Plot("t", (-1.8, 1.8), (-1.75, 1.75), 38); ring(p, (0, 0), 24, HELP, "#f3f6f8")
    for k, x in enumerate(order): disc(p, polar(r, k, len(order)), f"${x}$", COL["ABCD".index(x)], 13)
    return p
rows = ["ABCD", "BCDA", "CDAB", "DABC"]; nxt = lambda s: {(s[i], s[(i + 1) % 4]) for i in range(4)}; assert all(nxt(s) == nxt(rows[0]) for s in rows)
fig("circle", panels([table(s) for s in rows], cols=4))
m = "ADCB"; assert nxt(m) == {(b, a) for a, b in nxt("ABCD")}
fig("necklace", panels([table("ABCD"), table(m)], cols=2, captions=["seen from the front", "turned over"]))

# ---------------------------------------------------------------- J6 pairs
P = []; splits = {frozenset((frozenset(c), frozenset("ABCD") - frozenset(c))) for c in combinations("ABCD", 2)}; assert len(splits) == 3
for s in (("AB", "CD"), ("AC", "BD"), ("AD", "BC")):
    assert frozenset(map(frozenset, s)) in splits; p = blank("s", 3.4, 2.4, 38)
    for j, g in enumerate(s):
        box(p, 0.5, 1.3 - 1.15*j, 2.3, 0.95, HELP, "#f7fafb")
        for i, x in enumerate(g): disc(p, (1.1 + 1.1*i, 1.77 - 1.15*j), f"${x}$", COL["ABCD".index(x)], 13)
    P.append(p)
fig("split", panels(P, cols=3))

# ---------------------------------------------------------------- J7 stars and bars
def bars(name, parts):
    n, r = sum(parts), len(parts); p = blank(name, n + r - 1 + 0.6, 1.9, 32); x = 0.5
    for k, c in enumerate(parts):
        x0 = x
        for _ in range(c): a, b = p.T((x, 1.15)); p.items.append(f'<circle cx="{a}" cy="{b}" r="9" fill="{COL[k]}"/>'); x += 1
        p.text(((x0 + x - 1)/2 if c else x - 0.5, 0.75), f"${c}$", at="s", color=COL[k], size=17)
        if k < r - 1: p.seg((x, 0.75), (x, 1.6), w=3.2); x += 1
    fig(name, p)
bars("stars", (3, 1, 4, 2))

# ---------------------------------------------------------------- J8 three letters
good = []
A = list(permutations((1, 2, 3)))
p = blank("derange", 9.6, 2.9, 44)
p.text((1.35, 2.5), "envelope", at="w", color="#455a64", size=14)
for i in range(3): p.text((1.2, 1.9 - 0.75*i), f"${i+1}$", at="w", color="#455a64", size=16)
for c, q in enumerate(A):
    x = 2.1 + 1.3*c; none = all(v != i + 1 for i, v in enumerate(q)); good += [q] if none else []
    if none: box(p, x - 0.45, 0.05, 0.9, 2.2, ANS, "#eef8ef", 2)
    for i, v in enumerate(q):
        if v == i + 1: ring(p, (x, 1.9 - 0.75*i), 13, ASK, "#ffebee")
        p.text((x, 1.9 - 0.75*i), f"${v}$", color=ASK if v == i + 1 else INK, size=17)
p.text((5.35, 2.5), "letter that is put into it, in the 6 possible ways", size=14); assert good == [(2, 3, 1), (3, 1, 2)]
fig("derange", p)

# ---------------------------------------------------------------- J9 geometry
def streets(name, m, n, path=None, marks=(), unit=44):
    p = Plot(name, (-0.5, m + 0.5), (-0.5, n + 0.5), unit)
    for x in range(m + 1): p.seg((x, 0), (x, n), color="#b0bec5", w=1.4)
    for y in range(n + 1): p.seg((0, y), (m, y), color="#b0bec5", w=1.4)
    if path:
        assert path.count("R") == m and path.count("U") == n; a = (0, 0)
        for c in path: b = (a[0] + (c == "R"), a[1] + (c == "U")); p.seg(a, b, color=ASK, w=4); a = b
    for at, s, d in marks: p.dot(at, s, at=d, color=GIVEN, r=5, size=17)
    return p
fig("streets", streets("streets", 5, 4, "RURRUURUR", [((0, 0), "$A$", "sw"), ((5, 4), "$B$", "ne"), ((2, 2), "$P$", "nw")]))

p = Plot("hexagon", (-2.1, 2.1), (-2.1, 2.1), 46); V = [polar(1.6, k, 6, start=120) for k in range(6)]; sides = diag = 0
for i, j in combinations(range(6), 2):
    s = (j - i) % 6 in (1, 5); sides += s; diag += not s; p.seg(V[i], V[j], color=INK if s else ORANGE, w=2.6 if s else 1.5, dash=None if s else DASH)
assert (sides, diag) == (6, 9)
for v in V: p.dot(v, color=INK)
fig("hexagon", p)

p = Plot("line_points", (-3.4, 3.4), (-1.7, 1.9), 48); on = [(-2.2 + 1.1*k, -0.9) for k in range(5)]; off = [(-1.9, 1.0), (0.35, 1.45), (2.3, 0.7)]
for a, b, c in combinations(off + on, 3):
    col = abs((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])) < 1e-9; assert col == all(q in on for q in (a, b, c)), (a, b, c)
p.seg((-3.2, -0.9), (3.2, -0.9), color=HELP)
for q in on: p.dot(q, color=ASK, r=5)
for q in off: p.dot(q, color=GIVEN, r=5)
fig("line_points", p)

# ---------------------------------------------------------------- tests
p = Plot("test_roads", (-0.6, 8.2), (-1.7, 1.7), 44); X = {"A": (0, 0), "B": (3.6, 0), "C": (7.6, 0)}; roads = {}
def road(a, b, h, color=HELP):
    (x0, _), (x1, _) = X[a], X[b]; p.param(lambda t: x0 + (x1 - x0)*t, lambda t: 4*h*t*(1 - t), 0, 1, color=color, w=2.4); roads[a + b] = roads.get(a + b, 0) + 1
for h in (0.8, 0, -0.8): road("A", "B", h)
for h in (0.9, 0.3, -0.3, -0.9): road("B", "C", h)
for h in (1.5, -1.5): road("A", "C", h, ORANGE)
assert roads == {"AB": 3, "BC": 4, "AC": 2}
for k, v in X.items(): disc(p, v, f"${k}$", GIVEN, 14)
fig("test_roads", p)

p = Plot("test_grid", (0, 4), (0, 3), 48)
for x in range(5): p.seg((x, 0), (x, 3))
for y in range(4): p.seg((0, y), (4, y))
p.region([(1, 1), (4, 1), (4, 3), (1, 3)], fill=FILL_ORANGE); fig("test_grid", p)

p = Plot("test_sides", (-0.4, 6.4), (-0.5, 4.6), 52); A, B, C = (0, 0), (6, 0), (2.2, 4.2)
for a, b, n, c in ((A, C, 3, GIVEN), (C, B, 4, ANS), (A, B, 6, ASK)):
    p.seg(a, b)
    for k in range(1, n + 1): t = k/(n + 1); p.dot((a[0] + (b[0] - a[0])*t, a[1] + (b[1] - a[1])*t), color=c, r=4.6)
fig("test_sides", p)

fig("test_paths", streets("test_paths", 6, 4, None, [((0, 0), "$A$", "sw"), ((6, 4), "$B$", "ne"), ((2, 1), "$P$", "nw"), ((4, 3), "$Q$", "nw")]))

p = Plot("test_dodecagon", (-2.2, 2.2), (-2.2, 2.2), 48); V = [polar(1.8, k, 12) for k in range(12)]; ring(p, (0, 0), 1.8*48, HELP, w=1.3)
for k in range(12): p.seg(V[k], V[(k + 1) % 12], w=1.8)
T = [V[0], V[2], V[5]]; p.region(T, fill=FILL_BLUE)
for a, b in combinations(T, 2): p.seg(a, b, color=GIVEN, w=2.4)
for v in V: p.dot(v)
p.dot((0, 0), "$O$", at="sw", color=HELP, lcolor="#455a64"); fig("test_dodecagon", p)
