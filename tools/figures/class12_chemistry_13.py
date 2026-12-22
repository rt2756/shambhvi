"""Figures for class 12 chemistry Ch 13, Solid State. Every crystal is drawn from its real coordinates (in units of the cell edge) by one
projection. Before a cell is drawn, its atoms are counted by their share (corner 1/8, edge 1/4, face 1/2, inside 1), its neighbours are counted
by distance, and spheres that are said to touch must touch. The glass is a real broken network: the Voronoi net of shifted points."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce

OUT = out_dir("assets/img/class12/chemistry/13")
RED, BLUE, GREEN = ASK, GIVEN, ANS
CORAL, SKY, MINT, SAND, GREY = "#ef9a9a", "#90caf9", "#a5d6a7", "#ffcc80", "#cfd8dc"
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
near = lambda a, b, e=1e-9: abs(a - b) < e


# ------------------------------------------------------------------ crystals
def share(p):
    """Part of an atom at p (in cell edges) that belongs to the cell: half for every wall it lies on."""
    assert all(-1e-9 <= c <= 1 + 1e-9 for c in p), p; return math.prod(.5 if near(c, 0) or near(c, 1) else 1 for c in p)
def count(pts): return sum(map(share, pts))
CORNERS = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
FACES = [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
EDGES = [p for u in (0, 1) for v in (0, 1) for p in ((.5, u, v), (u, .5, v), (u, v, .5))]
CENTRE = [(.5, .5, .5)]
TETRA = [(x, y, z) for x in (.25, .75) for y in (.25, .75) for z in (.25, .75)]
FCC, OCTA = CORNERS + FACES, CENTRE + EDGES
HALF = [p for p in TETRA if round(4 * sum(p)) % 4 == 3]                  # every other small cube
assert [count(s) for s in (CORNERS, CORNERS + CENTRE, FCC, OCTA, TETRA, HALF)] == [1, 2, 4, 4, 8, 4]
def d3(p, q): return math.dist(p, q)
def around(p, lattice, dmin=0):
    """(shortest distance, how many) from p to the points of a lattice, neighbouring cells included."""
    ds = [d3(p, tuple(c + s for c, s in zip(q, sh))) for q in lattice for sh in [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]]
    seen = {tuple(round(c + s, 6) for c, s in zip(q, sh)) for q in lattice for sh in [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]}
    ds = sorted(d3(p, q) for q in seen); ds = [d for d in ds if d > dmin + 1e-6]; return ds[0], sum(near(d, ds[0], 1e-6) for d in ds)
assert around((0, 0, 0), CORNERS) == (1, 6) and around(CENTRE[0], CORNERS)[1] == 8 and around((0, 0, 0), FCC)[1] == 12 and all(around(p, FCC) == (.5, 6) for p in OCTA) and all(around(p, FCC)[1] == 4 for p in TETRA)

YAW, PITCH = math.radians(24), math.radians(15)
class Cell(Pic):
    """A crystal in 3D: x to the right, y up, z towards the reader; s pixels per cell edge."""
    def __init__(self, name, s=150, w=None, h=None, o=(26, 40)): self.s, self.o = s, o; super().__init__(name, w or 1.5 * s + 20, h or 1.5 * s + 10)
    def P(self, p):
        x, y, z = p; a = x * math.cos(YAW) - z * math.sin(YAW); b = x * math.sin(YAW) + z * math.cos(YAW)
        return (self.o[0] + self.s * (a + math.sin(YAW)), self.o[1] + self.s * (y * math.cos(PITCH) - b * math.sin(PITCH) + math.sin(PITCH) * (math.sin(YAW) + math.cos(YAW)) * .55))
    def depth(self, p): x, y, z = p; return y * math.sin(PITCH) + (x * math.sin(YAW) + z * math.cos(YAW)) * math.cos(PITCH)
    def box(self, dims=(1, 1, 1), color=INK, w=1.5):
        X, Y, Z = dims; c = lambda i, j, k: (i * X, j * Y, k * Z)
        for p in CORNERS:
            for ax in range(3):
                if p[ax] == 0:
                    q = list(p); q[ax] = 1; hid = p == (0, 0, 0) or tuple(q) == (0, 0, 0)
                    self.seg(self.P(c(*p)), self.P(c(*q)), color=HELP if hid else color, w=1.1 if hid else w, dash="4 4" if hid else None)
    def link(self, p, q, color=HELP, w=1.6, dash=None): self.seg(self.P(p), self.P(q), color=color, w=w, dash=dash)
    def balls(self, *groups):
        """groups of (points, radius in pixels, fill); far ones first."""
        L = [(self.depth(p), p, r, f) for pts, r, f in groups for p in pts]
        for _, p, r, f in sorted(L, key=lambda t: (round(t[0], 6), t[1])): x, y = self.P(p); self.circle((x, y), r, fill=f, w=1.3)


@fig
def order():
    """Left: a perfect honeycomb. Right: the same net with its centres shifted at random: rings of 5, 6 and 7."""
    def net(jit):
        seed = [7]
        def rnd(): seed[0] = (seed[0] * 16807) % 2147483647; return seed[0] / 2147483647 - .5
        S = [(i + (j % 2) / 2 + jit * rnd(), j * math.sqrt(3) / 2 + jit * rnd()) for j in range(-2, 9) for i in range(-2, 9)]; rings = []
        for a in S:
            poly = [(a[0] - 2, a[1] - 2), (a[0] + 2, a[1] - 2), (a[0] + 2, a[1] + 2), (a[0] - 2, a[1] + 2)]
            for b in S:
                if a == b or dist(a, b) > 3: continue
                mx, my, nx, ny = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, b[0] - a[0], b[1] - a[1]; f = lambda p: (p[0] - mx) * nx + (p[1] - my) * ny; new = []
                for p, q in zip(poly, poly[1:] + poly[:1]):
                    u, v = f(p), f(q)
                    if u <= 0: new.append(p)
                    if u * v < 0: t = u / (u - v); new.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
                poly = new
            out = []
            for p in poly:
                if not out or dist(p, out[-1]) > 1e-6: out.append(p)
            if len(out) > 1 and dist(out[0], out[-1]) < 1e-6: out.pop()
            if .3 < a[0] < 5.2 and .3 < a[1] < 4.6: rings.append(out)
        return rings
    ps = []
    for name, jit in (("crystal", 0), ("glass", .62)):
        R = net(jit); sizes = {len(r) for r in R}; assert sizes == {6} if jit == 0 else {5, 6, 7} <= sizes, sizes
        p = Pic(name, 230, 200); k = 38; T = lambda q: (14 + q[0] * k, 14 + q[1] * k); seen, bonds = set(), set()
        for r in R:
            for a, b in zip(r, r[1:] + r[:1]):
                key = tuple(sorted(((round(a[0], 3), round(a[1], 3)), (round(b[0], 3), round(b[1], 3)))))
                if key not in bonds: bonds.add(key); p.seg(T(a), T(b), color=HELP, w=1.8)
                seen.add((round(a[0], 3), round(a[1], 3)))
        for a in sorted(seen): p.circle(T(a), 5, fill=SKY, w=1.1)
        ps.append(p)
    return panels(ps, cols=2, captions=["crystal: every ring the same", "glass: rings of different sizes"])


@fig
def anisotropy():
    p = Pic("anisotropy", 430, 200); k = 34; fill = lambda i, j: SAND if j % 2 else SKY
    for i in range(9):
        for j in range(5): p.circle((40 + i * k, 30 + j * k), 12, fill=fill(i, j), w=1.1)
    a, b = (40, 30 + 2 * k), (40 + 8 * k + 34, 30 + 2 * k); p.arrow(a, b, color=RED, w=2.6); p.text(b, "all of one kind", at="e", color=RED, size=14)
    c, d = (40 + 2 * k, 30), (40 + 2 * k, 30 + 4 * k + 34); p.arrow(c, d, color=GREEN, w=2.6); p.text(d, "both kinds, in turn", at="e", color=GREEN, size=14); return p.svg()


@fig
def cells():
    ps = []
    for name, extra, n in (("primitive", [], 1), ("body", CENTRE, 2), ("face", FACES, 4), ("end", FACES[2:4], 2)):
        assert count(CORNERS + extra) == n; dims = (1, 1, 1) if name != "end" else (.8, 1.15, .62)
        c = Cell(name, 118); c.box(dims); m = lambda pts: [tuple(a * b for a, b in zip(q, dims)) for q in pts]; c.balls((m(CORNERS), 8, SKY), (m(extra), 8, CORAL)); ps.append(c)
    return panels(ps, cols=2, captions=["primitive", "body-centred", "face-centred", "end-centred"])
@fig
def shares():
    """One small piece of the crystal: how many cells meet at a corner, an edge, a face."""
    ps = []
    for name, dims, at, n in (("corner", (2, 2, 2), (1, 1, 1), 8), ("edge", (2, 1, 2), (1, .5, 1), 4), ("face", (2, 1, 1), (1, .5, .5), 2), ("inside", (1, 1, 1), (.5, .5, .5), 1)):
        cells_ = [(i, j, k) for i in range(dims[0]) for j in range(dims[1]) for k in range(dims[2]) if all(o - 1e-9 <= a <= o + 1 + 1e-9 for a, o in zip(at, (i, j, k)))]; assert len(cells_) == n
        c = Cell(name, 62, w=170, h=165, o=(34, 40))
        for i, j, k in cells_:
            for p in CORNERS:
                for ax in range(3):
                    if p[ax] == 0: q = list(p); q[ax] = 1; c.link(tuple(a + b for a, b in zip(p, (i, j, k))), tuple(a + b for a, b in zip(q, (i, j, k))), color=HELP, w=1.1)
        c.balls(([at], 11, CORAL)); ps.append(c)
    return panels(ps, cols=2, captions=["corner: 8 cells, share $\\frac{1}{8}$", "edge: 4 cells, share $\\frac{1}{4}$", "face: 2 cells, share $\\frac{1}{2}$", "inside: 1 cell, share 1"])


@fig
def two_d():
    r = 17; ps = []
    sq = [(i * 2 * r, j * 2 * r) for i in range(5) for j in range(5)]; hx = [((2 * i + j % 2) * r, j * math.sqrt(3) * r) for j in range(5) for i in range(5)]
    for name, L, mid, n in (("square", sq, sq[12], 4), ("hexagonal", hx, hx[12], 6)):
        p = Pic(name, 210, 190); N = [q for q in L if near(dist(q, mid), 2 * r, 1e-6)]; assert len(N) == n and min(dist(a, b) for i, a in enumerate(L) for b in L[i + 1:]) > 2 * r - 1e-6
        for q in L: p.circle((q[0] + 26, q[1] + 26), r, fill=CORAL if q == mid else SAND if q in N else "#eceff1", w=1.2)
        ps.append(p)
    return panels(ps, cols=2, captions=["square: 4 neighbours", "hexagonal: 6 neighbours"])


A0 = [(i + j / 2, j * math.sqrt(3) / 2) for j in range(-3, 5) for i in range(-4, 6)]
SB = (.5, .5 / math.sqrt(3)); SC = (1, 1 / math.sqrt(3))
assert near(math.hypot(*SB), 1 / math.sqrt(3)) and near(dist(SB, SC), 1 / math.sqrt(3))
@fig
def layers():
    """Seen from above. Spheres have diameter 1; a layer sits in the hollows of the one below."""
    ps = []; k = 46; box = lambda q: -.1 < q[0] < 3.6 and -.1 < q[1] < 2.7
    for name, third in (("a", None), ("hcp", (0, 0)), ("ccp", SC)):
        p = Pic(name, 210, 170); T = lambda q: (26 + q[0] * k, 26 + q[1] * k)
        for q in filter(box, A0): p.circle(T(q), k / 2, fill=SKY, w=1.2)
        B = [(q[0] + SB[0], q[1] + SB[1]) for q in A0]; assert all(sum(near(dist(b, a), 1 / math.sqrt(3), 1e-6) for a in A0) == 3 for b in B if box(b) and b[1] < 2)
        small = lambda q: .2 < q[0] < 3.3 and .2 < q[1] < 2.2
        for b in filter(small, B): p.circle(T(b), k / 2, fill=SAND, w=1.2)
        if third:
            for q in A0:
                t = (q[0] + third[0], q[1] + third[1])
                if .8 < t[0] < 2.8 and .5 < t[1] < 2: assert any(dist(t, a) < 1e-9 for a in A0) == (third == (0, 0)); p.circle(T(t), k / 2, fill="none" if not third else (SKY if third == (0, 0) else MINT), color=INK, w=2.2); p.text(T(t), "A" if third == (0, 0) else "C", bold=True)
        ps.append(p)
    return panels(ps, cols=3, captions=["A (blue), then B", "third layer over A: ABAB...", "third layer over new hollows: ABCABC..."])
@fig
def hcp_cell():
    """Hexagonal prism with a = 1, c = sqrt(8/3)."""
    c = math.sqrt(8 / 3); hexa = [(math.cos(math.radians(60 * i)), math.sin(math.radians(60 * i))) for i in range(6)]; mid = [(math.cos(math.radians(30 + 120 * i)) / math.sqrt(3), math.sin(math.radians(30 + 120 * i)) / math.sqrt(3)) for i in range(3)]
    assert near(12 / 6 + 2 / 2 + 3, 6) and all(near(math.hypot(dist(m, h), c / 2), 1) for m in mid for h in sorted(hexa, key=lambda h: dist(h, m))[:2] + [(0, 0)])
    q = Cell("hcp_cell", 100, w=330, h=250, o=(118, 40)); P = lambda u, h: (u[0], h, -u[1]); top, bot = [P(u, c) for u in hexa], [P(u, 0) for u in hexa]; M = [P(m, c / 2) for m in mid]
    for i in range(6): hid = i in (1, 2) ; q.link(top[i], top[(i + 1) % 6], INK, 1.5); q.link(bot[i], bot[(i + 1) % 6], HELP if i in (0, 1, 2) else INK, 1.4, "4 4" if i in (0, 1, 2) else None); q.link(top[i], bot[i], HELP if hid else INK, 1.4, "4 4" if hid else None)
    for i in range(3): q.link(M[i], M[(i + 1) % 3], ORANGE, 1.3)
    q.balls((top + bot, 9, SKY), ([(0, 0, 0), (0, c, 0)], 9, CORAL), (M, 9, SAND)); x, y = q.P((1, c / 2, 0)); q.text((x + 14, y), "$c$ = 1.633 $a$", at="e", size=14); x, y = q.P((.75, 0, .433)); q.text((x + 6, y - 2), "$a$", at="se", size=14); return q.svg()


@fig
def holes():
    """The two gaps, to scale: spheres that touch, and the largest ball that fits."""
    ps = []; R = .5
    T = [(0, 0, 0), (1, 0, 0), (.5, 0, math.sqrt(3) / 2), (.5, math.sqrt(2 / 3), math.sqrt(3) / 6)]; g = tuple(sum(p[i] for p in T) / 4 for i in range(3)); assert all(near(d3(a, b), 1) for i, a in enumerate(T) for b in T[i + 1:]); rt = d3(g, T[0]) - R; assert near(rt / R, math.sqrt(1.5) - 1)
    h = math.sqrt(.5); O = [(h, 0, 0), (-h, 0, 0), (0, h, 0), (0, -h, 0), (0, 0, h), (0, 0, -h)]; ro = h - R; assert near(ro / R, math.sqrt(2) - 1) and near(d3(O[0], O[2]), 1)
    for name, S, mid, r in (("tetra", T, g, rt), ("octa", O, (0, 0, 0), ro)):
        c = Cell(name, 92, w=220, h=205, o=(30, 34) if name == "tetra" else (74, 90)); k = .42
        for i, a in enumerate(S):
            for b in S[i + 1:]:
                if near(d3(a, b), 1): c.link(a, b, INK, 1.5)
        for a in S: c.link(mid, a, HELP, 1.1, "4 3")
        c.balls((S, 92 * R * k, SKY), ([mid], 92 * r, CORAL)); ps.append(c)
    return panels(ps, cols=2, captions=["tetrahedral: 4 spheres around", "octahedral: 6 spheres around"])
@fig
def void_places():
    a = Cell("octa", 150); a.box(); a.balls((FCC, 7, SKY), (OCTA, 7, CORAL)); b = Cell("tetra", 150); b.box()
    for t in TETRA:
        near4 = [p for p in FCC if near(d3(p, t), math.sqrt(3) / 4, 1e-6)]; assert len(near4) == 4
        if t == (.25, .75, .75): [b.link(t, p, RED, 1.6) for p in near4]
    b.balls((FCC, 7, SKY), (TETRA, 6, MINT)); return panels([a, b], cols=2, captions=["octahedral voids (red): centre and edges", "tetrahedral voids (green): 8 inside"])


@fig
def packing():
    """The plane in which the spheres touch, to scale. The cell edge a is the same in all three."""
    a = 116; ps = []
    for name, w, r, mid, lab in (("sc", a, a / 2, False, "$a$ = 2$r$"), ("bcc", a * math.sqrt(2), a * math.sqrt(3) / 4, True, "$\\sqrt{3}a$ = 4$r$"), ("fcc", a, a * math.sqrt(2) / 4, True, "$\\sqrt{2}a$ = 4$r$")):
        p = Pic(name, 60 + w, 60 + a + 20); o = (30 + a / 4, 30 + a / 4); C = [(o[0] + x, o[1] + y) for x in (0, w) for y in (0, a)] + ([(o[0] + w / 2, o[1] + a / 2)] if mid else [])
        dm = min(dist(x, y) for i, x in enumerate(C) for y in C[i + 1:]); assert near(dm, 2 * r, 1e-6), (name, dm, 2 * r)
        for c in C: p.circle(c, r, fill=SKY if c != C[-1] or not mid else CORAL, w=1.1)
        p.rect(o[0], o[1], w, a, color=RED, lw=2)
        if mid: p.seg(C[0], C[3], color=GREEN, w=2)
        else: p.seg(C[0], C[2], color=GREEN, w=3)
        p.text((o[0] + w / 2, o[1]), "$a$" if name != "bcc" else "$\\sqrt{2}a$", at="s", size=14, color=RED); p.text((o[0], o[1] + a / 2), "$a$", at="w", size=14, color=RED); ps.append(p)
    return panels(ps, cols=3, captions=["simple: $a$ = 2$r$", "body-centred: $\\sqrt{3}a$ = 4$r$", "face-centred: $\\sqrt{2}a$ = 4$r$"])


@fig
def ratio():
    """Section through an octahedral hole, to scale; r- = 40 px."""
    R = 40; ps = []
    for name, q in (("small", .28), ("fits", math.sqrt(2) - 1), ("large", .60)):
        d = max(R * math.sqrt(2), R * (1 + q)); p = Pic(name, 190, 190); c = (95, 95); C = [(c[0] + d * math.cos(math.radians(45 + 90 * i)), c[1] + d * math.sin(math.radians(45 + 90 * i))) for i in range(4)]
        gap = dist(C[0], C[1]) - 2 * R; assert (gap > 5) == (q > .5) and (d - R - q * R > 3) == (q < .4)
        for x in C: p.circle(x, R, fill=MINT, w=1.2)
        p.circle(c, q * R, fill=CORAL, w=1.2); ps.append(p)
    return panels(ps, cols=3, captions=["below 0.414: it rattles", "0.414: all touch", "above 0.414: anions pushed apart"])
@fig
def structures():
    """Salt, caesium chloride, zinc blende, fluorite: anions green, cations red."""
    ps = []; rock = [p for p in OCTA]
    assert count(FCC) == count(rock) and around(rock[0], FCC)[1] == 6 and around(CENTRE[0], CORNERS)[1] == 8 and around(HALF[0], FCC)[1] == 4 and around((0, 0, 0), HALF)[1] == 4 and around((0, 0, 0), TETRA)[1] == 8
    c = Cell("NaCl", 140); c.box(color=HELP, w=1.1); pts = FCC + rock
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            if near(d3(a, b), .5): c.link(a, b, HELP, 1.1)
    c.balls((FCC, 11, MINT), (rock, 7, CORAL)); ps.append(c)
    c = Cell("CsCl", 140); c.box(); [c.link(CENTRE[0], p, HELP, 1.1) for p in CORNERS]; c.balls((CORNERS, 11, MINT), (CENTRE, 11, CORAL)); ps.append(c)
    c = Cell("ZnS", 140); c.box(); [c.link(t, p, RED, 1.3) for t in HALF for p in FCC if near(d3(t, p), math.sqrt(3) / 4, 1e-6)]; c.balls((FCC, 11, MINT), (HALF, 7, CORAL)); ps.append(c)
    c = Cell("CaF2", 140); c.box(); [c.link((x, y, z), tuple(v if i != ax else .75 for i, v in enumerate((x, y, z))), HELP, 1.1) for x, y, z in TETRA for ax in range(3) if (x, y, z)[ax] == .25]; c.balls((TETRA, 11, MINT), (FCC, 7, CORAL)); ps.append(c)
    return panels(ps, cols=2, captions=["rock salt, NaCl: 6 and 6", "CsCl: 8 and 8", "zinc blende, ZnS: 4 and 4", "fluorite, " + ce("CaF2") + ": 8 and 4"])


# ------------------------------------------------------------------ defects
def ionic(name, n=6, m=5, miss=(), put=(), inter=(), k=36, w=None):
    """Flat piece of an MX crystal. miss: empty places; put: {place: (radius, fill, label)}; inter: extra ions between places."""
    p = Pic(name, w or (n - 1) * k + 60, (m - 1) * k + 60); put = dict(put); q = 0; T = lambda i, j: (30 + i * k, 30 + j * k)
    for i in range(n):
        for j in range(m):
            cat = (i + j) % 2 == 0; r, f, l = (11, CORAL, "+") if cat else (16, MINT, "−")
            if (i, j) in miss: p.rect(T(i, j)[0] - 11, T(i, j)[1] - 11, 22, 22, color=PURPLE, lw=1.6, dash="4 3"); continue
            if (i, j) in put: r, f, l = put[i, j]
            q += {"+": 1, "−": -1, "2+": 2, "3+": 3, "e": -1}[l]; p.circle(T(i, j), r, fill=f, w=1.2); p.text(T(i, j), l if l != "e" else "$e^{-}$", size=14, bold=True)
    for i, j in inter: q += 1; p.circle(T(i, j), 9, fill=CORAL, w=1.2); p.text(T(i, j), "+", size=14, bold=True)
    p.charge = q; return p
@fig
def point_defects():
    a = ionic("perfect"); b = ionic("schottky", miss=((2, 2), (4, 3))); c = ionic("frenkel", miss=((2, 2),), inter=((3.5, 2.5),)); d = ionic("impurity", miss=((4, 2),), put={(1, 3): (12, SAND, "2+")})
    assert a.charge == b.charge == c.charge == d.charge == 0; return panels([a, b, c, d], cols=2, captions=["perfect", "Schottky: one + and one − missing", "Frenkel: a + has moved", "impurity: one 2+ and one empty + place"])
@fig
def colour_centre():
    a = ionic("f", n=7, put={(3, 2): (13, "#fff59d", "e")}); b = ionic("feo", n=7, miss=((3, 1),), put={(1, 1): (11, "#ff8a65", "3+"), (4, 4): (11, "#ff8a65", "3+"), **{(i, j): (12, CORAL, "2+") for i in range(7) for j in range(5) if (i + j) % 2 == 0 and (i, j) not in ((3, 1), (1, 1), (4, 4))}})
    assert a.charge + 0 == 1; cat = sum((i + j) % 2 == 0 for i in range(7) for j in range(5)); assert 2 * (cat - 3) + 6 == 2 * cat
    b = ionic("feo2", n=7, miss=((3, 1),), put={**{(i, j): (12, CORAL, "2+") for i in range(7) for j in range(5) if (i + j) % 2 == 0 and (i, j) != (3, 1)}, (1, 1): (11, "#ff8a65", "3+"), (4, 4): (11, "#ff8a65", "3+")})
    return panels([a, b], cols=2, captions=["an electron in the place of an anion", "one 2+ missing, two 3+ make up for it"])


# ------------------------------------------------------------------ electrons
@fig
def bands():
    ps = []
    for name, gap, half in (("metal", 0, True), ("insulator", 74, False), ("semi", 20, False)):
        p = Pic(name, 130, 190); p.rect(25, 20, 80, 50, fill=SKY, color="none", lw=0); p.rect(25, 20, 80, 50); y = 70 + (gap if not half else 0)
        if half: p.rect(25, 70, 80, 44, fill="#ffffff"); p.rect(25, 20, 80, 50, fill=SKY)
        else: p.rect(25, y, 80, 34, fill="#ffffff"); p.text((65, 70 + gap / 2), "gap" if gap > 30 else "small gap", size=13)
        p.text((65, 45), "filled", size=13); p.text((65, 90 if half else y + 17), "empty", size=13); ps.append(p)
    return panels(ps, cols=3, captions=["metal", "insulator", "semiconductor"])
@fig
def doping():
    ps = []
    for name, el, e in (("P", "As", 5), ("Q", "B", 3), ("R", "P", 5), ("S", "Al", 3)):
        k = 40; p = Pic(name, 4 * k + 30, 4 * k + 24); T = lambda i, j: (34 + i * k, 32 + j * k); n = 0
        for i in range(4):
            for j in range(4):
                sp = (i, j) == (2, 2); p.circle(T(i, j), 12, fill=SAND if sp else SKY, w=1.1); p.text(T(i, j), el if sp else "Si", size=12)
                for dx, dy in ((1, 0), (0, 1)):
                    if i + dx < 4 and j + dy < 4:
                        x, y = T(i, j); mx, my = x + dx * k / 2, y + dy * k / 2; miss = e == 3 and (i, j) == (2, 2) and (dx, dy) == (1, 0)
                        for s in (-3.5, 3.5):
                            q = (mx + (s if dy else 0), my + (s if dx else 0))
                            if miss and s > 0: p.circle(q, 3.2, fill="#ffffff", color=RED, w=1.6)
                            else: p.circle(q, 2, fill=INK, w=.6); n += 1
        if e == 5: x, y = T(2, 2); p.circle((x + 17, y + 17), 3.4, fill=RED, color=RED, w=1); n += 1
        assert n - 24 * 2 == e - 4; ps.append(p)
    return panels(ps, cols=2, captions=["(i) arsenic", "(ii) boron", "(iii) phosphorus", "(iv) aluminium"])
@fig
def magnets():
    p = Pic("magnets", 470, 190); rows = (("ferromagnetic", (1,) * 6), ("antiferromagnetic", (1, -1) * 3), ("ferrimagnetic", (1, -1, 1) * 2))
    for r, (n, s) in enumerate(rows):
        y = 155 - 58 * r; assert (sum(s) == 0) == (n == "antiferromagnetic"); p.text((150, y), n, at="w", size=15)
        for i, u in enumerate(s): x = 180 + 46 * i; p.circle((x, y), 18, w=1.2, fill="#fafafa"); p.arrow((x, y - 11 * u), (x, y + 11 * u), color=RED if u > 0 else BLUE, w=2.2)
    return p.svg()
@fig
def ex_magnets():
    p = Pic("ex_magnets", 400, 200)
    for r, (n, s) in enumerate((("(i)", (1,) * 6), ("(ii)", (-1,) * 6), ("(iii)", (1, 1, -1, 1, 1, -1)), ("(iv)", (1, -1) * 3))):
        y = 172 - 48 * r; p.text((44, y), n, at="w", size=15)
        for i, u in enumerate(s): x = 80 + 46 * i; p.circle((x, y), 18, w=1.2, fill="#fafafa"); p.arrow((x, y - 11 * u), (x, y + 11 * u), color=INK, w=2.2)
    return p.svg()


# ------------------------------------------------------------------ JEE and tests
@fig
def reo3():
    c = Cell("reo3", 170); c.box(); assert count(CORNERS) == 1 and count(EDGES) == 3 and around((0, 0, 0), EDGES) == (.5, 6) and around(EDGES[0], CORNERS)[1] == 2 and around(CENTRE[0], EDGES)[1] == 12
    c.balls((CORNERS, 9, CORAL), (EDGES, 12, MINT)); x, y = c.P((.5, .5, .5)); c.text((x, y), "empty", size=14, color=PURPLE); return c.svg()
@fig
def t_cell():
    c = Cell("t_cell", 165); c.box(); assert (count(CORNERS), count(FACES), count(CENTRE)) == (1, 3, 1); c.balls((CORNERS, 10, SKY), (FACES, 12, MINT), (CENTRE, 8, CORAL)); y = 60
    for f, s in ((SKY, "A"), (MINT, "X"), (CORAL, "B")): c.circle((285, y), 9, fill=f); c.text((299, y), s, at="e", size=15); y += 32
    return c.svg()
@fig
def t_layer():
    """Flat layer of small and large atoms: small ones in the hollows of a hexagonal layer, one hollow in two."""
    k = 54; p = Pic("t_layer", 400, 210); T = lambda q: (30 + q[0] * k, 24 + q[1] * k); L = [q for q in A0 if -.01 < q[0] < 5.2 and -.01 < q[1] < 3.3]; S = [(q[0] + SB[0], q[1] + SB[1]) for q in L if q[1] < 2.6 and q[0] < 4.7]
    for q in L: p.circle(T(q), 15, fill=SKY)
    for s in S: assert sum(near(dist(s, q), 1 / math.sqrt(3), 1e-6) for q in A0) == 3; p.circle(T(s), 8, fill=CORAL)
    p.circle((356, 120), 12, fill=SKY); p.text((372, 120), "Y", at="e"); p.circle((356, 80), 8, fill=CORAL); p.text((372, 80), "X", at="e"); return p.svg()
@fig
def t_bcc():
    """bcc cell with its two kinds of holes: P in the middle of the top face, Q on the right face a quarter above the lower edge."""
    Pp, Qq = (.5, 1, .5), (1, .25, .5); c = Cell("t_bcc", 190, w=330); c.box()
    near_atoms = lambda q: sorted(d3(q, a) for a in [(i, j, k) for i in range(-1, 3) for j in range(-1, 3) for k in range(-1, 3)] + [(i + .5, j + .5, k + .5) for i in range(-1, 2) for j in range(-1, 2) for k in range(-1, 2)])
    dP, dQ = near_atoms(Pp), near_atoms(Qq); r = math.sqrt(3) / 4
    assert near(dP[1], .5) and near(dP[2], math.sqrt(.5)) and near(dP[5], math.sqrt(.5)) and dP[6] > .8 and near(dQ[3], math.sqrt(5) / 4) and dQ[4] > .6
    assert abs(dP[0] / r - 1.1547) < 1e-3 and abs(dQ[0] / r - 1.2910) < 1e-3
    c.balls((CORNERS, 12, SKY), (CENTRE, 12, SKY), ([Pp], 5, CORAL), ([Qq], 5, MINT))
    for q, s in ((Pp, "P"), (Qq, "Q")): x, y = c.P(q); c.text((x + 9, y + 8), s, at="e", size=15)
    return c.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
