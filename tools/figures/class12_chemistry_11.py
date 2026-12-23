"""Figures for class 12 chemistry Ch 11, The p-Block Elements. Bars and Frost diagrams are drawn from the tables below (the notes and the verify
script use the same numbers). Lewis structures are counted by the script (electrons and formal charges). Molecules in space (diborane, the
phosphorus oxides, sulphur rings, C60, the sodalite cage) are projected from true coordinates whose distances are checked."""
import itertools, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic
from class12_chemistry_1 import frame
from class11_chemistry_4 import FILL, ball, at, ang, lew, shape, az, TET, UP, DOWN, EQ, OCT, pyr, between, reso, BLUE, RED, GREEN, GREY
from class11_chemistry_11 import ce, bars, flow

OUT = out_dir("assets/img/class12/chemistry/11")
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
IE = {13: dict(B=801, Al=577, Ga=579, In=558, Tl=589), 14: dict(C=1086, Si=786, Ge=762, Sn=709, Pb=716), 15: dict(N=1402, P=1012, As=947, Sb=834, Bi=703),
      16: dict(O=1314, S=1000, Se=941, Te=869, Po=812), 17: dict(F=1681, Cl=1251, Br=1140, I=1008), 18: dict(He=2372, Ne=2080, Ar=1520, Kr=1351, Xe=1170, Rn=1037)}
XX = (("F–F", 159), ("Cl–Cl", 243), ("Br–Br", 193), ("I–I", 151))
FROST_N = (("NH4+", -3, -.82), ("N2", 0, 0), ("N2O", 1, 1.77), ("NO", 2, 3.36), ("HNO2", 3, 4.35), ("N2O4", 4, 5.42), ("NO3-", 5, 6.22))
FROST_CL = (("Cl-", -1, -1.36), ("Cl2", 0, 0), ("HOCl", 1, 1.63), ("HClO2", 3, 4.93), ("ClO3-", 5, 7.29), ("ClO4-", 7, 9.69))
CG, CB, CO, CR, CY, CV = "#c8e6c9", "#bbdefb", "#ffe0b2", "#ffcdd2", "#fff59d", "#e1bee7"
HID = "#b0bec5"


# ------------------------------------------------------------------ helpers
def d3(a, b): return math.dist(a, b)
def mol3(p, c, A, B, k, yaw=20, pitch=15, r=None, dbl=(), names=True, lw=2.2, far=None):
    """A = {'P1': (x, y, z)} in angstrom, z towards the reader after turning; B = pairs; nearer things are drawn later."""
    a, b = math.radians(yaw), math.radians(pitch); r = r or {}
    def T(v): x, y, z = v; x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a); return (x, y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b))
    Q = {n: T(v) for n, v in A.items()}; P = {n: (c[0] + k * v[0], c[1] + k * v[1]) for n, v in Q.items()}; E = lambda n: "".join(ch for ch in n if ch.isalpha()); R = lambda n: r.get(E(n), 12)
    todo = [((Q[u][2] + Q[v][2]) / 2 - .01, 0, (u, v)) for u, v in B] + [(Q[n][2], 1, n) for n in A]
    for z, kind, w in sorted(todo, key=lambda t: (round(t[0], 4), t[1])):
        if kind: 
            if R(w): (ball(p, P[w], E(w) if names else "", R(w), FILL[E(w)]))
            continue
        u, v = w; col = HID if far is not None and z < far else INK; s, e = P[u], P[v]
        if (u, v) in dbl:
            t = ang(s, e); n = (math.cos(math.radians(t + 90)), math.sin(math.radians(t + 90)))
            for h in (-3, 3): p.seg((s[0] + h * n[0], s[1] + h * n[1]), (e[0] + h * n[0], e[1] + h * n[1]), w=1.9, color=col)
        else: p.seg(s, e, w=lw, color=col)
    return P
def bl(p, a, b, n=1, ra=11, rb=11, color=INK, w=1.8, dash=None):
    t = ang(a, b); s, e = at(a, t, ra), at(b, t + 180, rb); o = (math.cos(math.radians(t + 90)), math.sin(math.radians(t + 90)))
    for k in {1: (0,), 2: (-3, 3)}[n]: p.seg((s[0] + k * o[0], s[1] + k * o[1]), (e[0] + k * o[0], e[1] + k * o[1]), w=w, color=color, dash=dash)
def struct(p, A, B, size=16):
    """A = {'P': ('P', x, y)}: letters joined by lines; B = [(a, b, n)]. Labels such as OH sit so that the bond meets their first letter."""
    for a, b, n in B:
        ra, rb = (10 if len(A[k][0]) == 1 or A[k][0] in ("OH", "HO") else 13 for k in (a, b)); bl(p, A[a][1:], A[b][1:], n, ra, rb)
    for s, x, y in A.values():
        if s == "OH": p.text((x - 7, y), "OH", at="e", size=size, gap=0)
        elif s == "HO": p.text((x + 7, y), "HO", at="w", size=size, gap=0)
        else: p.text((x, y), s, size=size)


# ------------------------------------------------------------------ the whole block
@fig
def map6():
    G = (("B", "Al", "Ga", "In", "Tl"), ("C", "Si", "Ge", "Sn", "Pb"), ("N", "P", "As", "Sb", "Bi"), ("O", "S", "Se", "Te", "Po"), ("F", "Cl", "Br", "I", "At"), ("Ne", "Ar", "Kr", "Xe", "Rn"))
    met = {"Al", "Ga", "In", "Tl", "Sn", "Pb", "Bi", "Po"}; semi = {"B", "Si", "Ge", "As", "Sb", "Te"}; p = Pic("map6", 640, 330)
    for g, col in enumerate(G):
        p.text((52 + 72 * g, 318), str(13 + g), size=15, bold=True); p.text((52 + 72 * g, 296), f"s$^{{2}}$p$^{{{g + 1}}}$", size=14)
        for r, s in enumerate(col): p.rect(20 + 72 * g, 232 - 52 * r, 64, 46, fill=CB if s in met else CY if s in semi else CG, lw=1.2); p.text((52 + 72 * g, 255 - 52 * r), s, size=17)
    for y, c, t in ((230, CB, "metal"), (190, CY, "metalloid"), (150, CG, "non-metal")): p.rect(480, y, 20, 16, fill=c, lw=1); p.text((506, y + 8), t, at="e", size=14)
    return p.svg()
@fig
def ie():
    q = frame("ie", (1.7, 6.5), (400, 2250), 88, .13, "period", "first ionisation enthalpy / kJ mol$^{−1}$", (2, 3, 4, 5, 6), (500, 1000, 1500, 2000))
    for (g, D), c in zip(IE.items(), ("#6d4c41", GREY, BLUE, RED, GREEN, "#7b1fa2")):
        v = [x for s, x in D.items() if s != "He"]; P = [(2 + i, x) for i, x in enumerate(v)]
        for a, b in zip(P, P[1:]): q.seg(a, b, color=c, w=2.2)
        for a in P: q.dot(a, color=c)
        q.text((P[0][0], P[0][1] + {15: 25, 16: -35}.get(g, 0)), str(g), at="w", size=14, color=c, gap=8)
    return q.svg()
@fig
def inert():
    p = Pic("inert", 620, 210)
    for x, s, t, c, d in ((20, "Sn", "+4 is more stable", GREEN, 1), (330, "Pb", "+2 is more stable", RED, -1)):
        for y, o in ((150, "+4"), (70, "+2")): p.rect(x, y - 20, 90, 40, fill=CG if (o == "+4") == (d == 1) else "#eceff1", lw=1.3, rx=6); p.text((x + 45, y), f"{s}({o})", size=16)
        a, b = ((x + 45, 92), (x + 45, 128)); p.arrow(*((a, b) if d == 1 else (b, a)), color=c, w=2.4); p.text((x + 105, 150), ("SnCl$_{2}$ gives electrons:" if d == 1 else "PbO$_{2}$ takes electrons:"), at="e", size=14); p.text((x + 105, 128), "a reducing agent" if d == 1 else "an oxidising agent", at="e", size=14, bold=True); p.text((x + 60, 22), t, size=14, color=c)
    return p.svg()


# ------------------------------------------------------------------ boron and aluminium
@fig
def diborane():
    h = math.sqrt(1.33 ** 2 - .885 ** 2); A = {"B1": (-.885, 0, 0), "B2": (.885, 0, 0), "H1": (0, h, 0), "H2": (0, -h, 0)}
    for i, (s, z) in enumerate(itertools.product((-1, 1), (-1, 1))): A[f"H{i + 3}"] = (s * (.885 + 1.19 * math.cos(math.radians(60))), 0, z * 1.19 * math.sin(math.radians(60)))
    assert abs(d3(A["B1"], A["H1"]) - 1.33) < 1e-6 and abs(d3(A["B1"], A["H3"]) - 1.19) < 1e-6
    p = Pic("diborane", 560, 270); c = (190, 140); P = mol3(p, c, A, [("B1", "H1"), ("H1", "B2"), ("B1", "H2"), ("H2", "B2"), ("B1", "H3"), ("B1", "H4"), ("B2", "H5"), ("B2", "H6")], 82, 14, 20, r=dict(H=11, B=15))
    for a, b in (("B1", "H1"), ("H1", "B2"), ("B1", "H2"), ("H2", "B2")): bl(p, P[a], P[b], 1, 16 if a[0] == "B" else 12, 16 if b[0] == "B" else 12, color=BLUE, w=4)
    p.text((340, 200), "blue: two bridges.", at="e", size=14, color=BLUE); p.text((340, 180), "2 electrons hold 3 atoms", at="e", size=14, color=BLUE); p.text((340, 160), "B–H 133 pm", at="e", size=14, color=BLUE)
    p.text((340, 110), "black: four normal bonds.", at="e", size=14); p.text((340, 90), "2 electrons hold 2 atoms", at="e", size=14); p.text((340, 70), "B–H 119 pm", at="e", size=14); return p.svg()
@fig
def boricacid():
    L = 104; bo = 34; p = Pic("boricacid", 420, 380); C = (205, 188); col = {}
    for k in range(6): col[at(C, 30 + 60 * k, L)] = k % 2                          # six molecules at the corners of a hexagon; neighbours are of the two kinds
    O = lambda c, kind: [(at(c, a, bo), a) for a in ((90, 210, 330) if kind else (30 + 120, 270, 30))]
    M = []
    for c, kind in col.items():
        dirs = [ang(c, d) for d in col if abs(dist(c, d) - L) < 1]; o0 = [(dirs[0] + 60 + 120 * j) % 360 for j in range(3)]; M.append((c, o0, 1))
    Os = {}
    for i, (c, o0, s) in enumerate(M):
        for a in o0: Os[(i, a)] = at(c, a, bo)
    for (i, a), o in Os.items():
        c, _, s = M[i]; h = at(o, a - 60 * s, 25); bl(p, c, o, 1, 10, 9); bl(p, o, h, 1, 9, 6, w=1.5)
        near = [q for (j, b), q in Os.items() if j != i and abs(ang(o, q) - (a - 60 * s) % 360) % 360 < 3 and dist(o, q) < 80]
        if near: bl(p, h, near[0], 1, 7, 10, color=RED, w=2, dash="2 4"); assert 60 < dist(o, near[0]) < 78
        p.text(h, "H", size=13)
    for c, _, _ in M: p.text(c, "B", size=16, bold=True)
    for o in Os.values(): p.text(o, "O", size=15)
    assert sum("2 4" in s for s in p.items) == 12
    return p.svg()
@fig
def borax():
    p = Pic("borax", 420, 230); c = (205, 115); A = dict(T=(0, 48), U=(0, -48), M=(0, 0), L=(-104, 0), R=(104, 0), a=(-62, 52), b=(-62, -52), d=(62, 52), e=(62, -52)); Z = {k: (c[0] + x, c[1] + y) for k, (x, y) in A.items()}
    for u, v in ("TM", "MU", "Ta", "aL", "Lb", "bU", "Td", "dR", "Re", "eU"): bl(p, Z[u], Z[v])
    for k, (dx, dy, s, a) in dict(T=(0, 45, "OH", 0), U=(0, -45, "OH", 0), L=(-46, 0, "HO", 0), R=(46, 0, "OH", 0)).items():
        q = (Z[k][0] + dx, Z[k][1] + dy); bl(p, Z[k], q); p.text((q[0] + (-7 if s == "OH" else 7), q[1]), s, at="e" if s == "OH" else "w", size=16, gap=0)
    for k, q in Z.items(): p.text(q, "B" if k in "TULR" else "O", size=16, bold=k in "TU", color=RED if k in "TU" else INK)
    for k, y in (("T", 14), ("U", -14)): p.text((Z[k][0] + 15, Z[k][1] + y), "−", size=16, color=RED)
    assert sum(k in "TULR" for k in Z) == 4 and sum(k not in "TULR" for k in Z) == 5; return p.svg()
@fig
def backbond():
    out = []
    for n, s, d1, d2, k in (("a", "F", 2, 1, 1), ("b", "I", 2, 1, 2.1)):
        p = Pic(n, 270, 170); x0, x1 = 70, 70 + (105 if s == "F" else 130); y = 85; p.seg((x0, y), (x1, y), w=2.2); R = 24; 
        for sg in (1, -1): p.poly([at((x0, y + sg * 28), a, 17) for a in range(0, 360, 12)], fill="none", lw=1.4)
        for sg in (1, -1): p.poly([(x1 + 17 * k * math.cos(math.radians(a)), y + sg * (28 if s == "F" else 44) + (17 if s == "F" else 32) * math.sin(math.radians(a))) for a in range(0, 360, 10)], fill=CB, lw=1.4)
        p.text((x0, y), "B", at="w", size=17, gap=8, bold=True); p.text((x1, y), s, at="e", size=17, gap=12 if s == "F" else 14, bold=True)
        if s == "F": p.arrow((x1 - 20, y + 34), (x0 + 20, y + 34), color=RED, w=2.2)
        p.text((x0, 6), "empty 2p", size=13); p.text((x1 + (20 if s == "I" else 14), 6 if s == "F" else -8), "full 2p" if s == "F" else "full 5p", size=13); out.append(p)
    return panels(out, cols=2, captions=["BF$_{3}$: same size, F shares well", "BI$_{3}$: poor fit, B stays hungry"], gap=20)
@fig
def borazine():
    p = Pic("borazine", 330, 230); c = (165, 115); V = [at(c, 90 + 60 * k, 52) for k in range(6)]
    for k in range(6):
        s = "B" if k % 2 == 0 else "N"; bl(p, V[k], V[(k + 1) % 6], 2 if k % 2 else 1); h = at(c, 90 + 60 * k, 94); bl(p, V[k], h, 1, 11, 9); p.text(V[k], s, size=17, bold=True, color=BLUE if s == "N" else RED); p.text(h, "H", size=15)
        q = at(V[k], 90 + 60 * k + 48, 19); p.text(q, "+" if s == "N" else "−", size=13, color=BLUE if s == "N" else RED)
    return p.svg()
@fig
def al2cl6():
    p = Pic("al2cl6", 520, 210); y = 110; L, R = (185, y), (305, y); T, B = (245, y + 48), (245, y - 48); X = {(110, y + 34): L, (110, y - 34): L, (380, y + 34): R, (380, y - 34): R}
    for q, s in X.items(): bl(p, s, q, 1, 15, 15, w=2.2)
    for q, a, b in ((T, L, R), (B, R, L)): bl(p, a, q, 1, 15, 15, w=2.2); t = ang(q, b); p.arrow(at(q, t, 16), at(b, t + 180, 17), color=RED, w=2.2)
    for q in list(X) + [T, B]: ball(p, q, "Cl", 15, FILL["Cl"])
    for q in (L, R): ball(p, q, "Al", 16, FILL["Al"])
    p.text((245, 14), "bridges 221 pm, outer bonds 206 pm", size=14); p.text((420, 140), "red: a lone", at="e", size=13, color=RED); p.text((420, 122), "pair of Cl", at="e", size=13, color=RED); return p.svg()


# ------------------------------------------------------------------ carbon and silicon
@fig
def carbon():
    a = Pic("a", 200, 210); k = 88; O = (92, 105); D = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]; pts = {"C0": (0, 0, 0)}; B = []                 # one carbon, 4 neighbours, 12 next ones
    for i, d in enumerate(D):
        pts[f"C{i + 1}"] = tuple(x / math.sqrt(3) * 1.54 for x in d); B.append(("C0", f"C{i + 1}"))
        for j, e in enumerate(D):
            if j != i: pts[f"C{10 * (i + 1) + j}"] = tuple((x - y) / math.sqrt(3) * 1.54 for x, y in zip(d, e)); B.append((f"C{i + 1}", f"C{10 * (i + 1) + j}"))
    for u, v in B: assert abs(d3(pts[u], pts[v]) - 1.54) < 1e-9
    mol3(a, O, pts, B, 30, 25, 14, r=dict(C=6), names=False, lw=2)
    b = Pic("b", 230, 210); s = 20; ox, oy = 40, 0
    for l, y0 in ((0, 30), (1, 100), (2, 170)):
        dx = 18 * (l % 2); net = {}
        for i in range(5):
            for j in range(3):
                X, Y = math.sqrt(3) * (i + j / 2), 1.5 * j
                for m in range(6): v = (round(X + math.cos(math.radians(30 + 60 * m)), 3), round(Y + math.sin(math.radians(30 + 60 * m)), 3)); w = (round(X + math.cos(math.radians(90 + 60 * m)), 3), round(Y + math.sin(math.radians(90 + 60 * m)), 3)); net[tuple(sorted((v, w)))] = 1
        F = lambda v: (30 + dx + 16 * v[0] + 6 * v[1], y0 + 7 * v[1] - 8)
        for v, w in net: b.seg(F(v), F(w), w=1.5, color=(BLUE, INK, BLUE)[l])
    b.seg((212, 30), (212, 100), color=RED, w=1.6); b.text((212, 65), "335 pm", at="e", size=13, color=RED, gap=5)
    c = Pic("c", 200, 210); g = (1 + 5 ** .5) / 2; V = set()
    for t in ((0, 1, 3 * g), (1, 2 + g, 2 * g), (g, 2, 2 * g + 1)):
        for sg in itertools.product((1, -1), repeat=3):
            for r in range(3): q = [round(x * y, 6) + 0.0 for x, y in zip(t, sg)]; V.add(tuple(q[r:] + q[:r]))
    V = sorted(V); assert len(V) == 60; E = [(f"C{i}", f"C{j}") for i in range(60) for j in range(i) if abs(d3(V[i], V[j]) - 2) < .001]; assert len(E) == 90
    mol3(c, (100, 105), {f"C{i}": v for i, v in enumerate(V)}, E, 17, 12, 8, r=dict(C=3.5), names=False, lw=1.7, far=-.5)
    return panels([a, b, c], cols=3, captions=["diamond: every C holds four", "graphite: flat sheets", "C$_{60}$: 12 pentagons, 20 hexagons"], gap=24)
@fig
def cocco():
    a = Pic("a", 150, 80); lew(a, (45, 40), {"C": (0, 0), "O": (56, 0)}, [("C", "O", 3)], lp={"C": 1, "O": 1}); b = Pic("b", 210, 80); lew(b, (45, 40), {"O1": (0, 0), "C": (56, 0), "O2": (112, 0)}, [("O1", "C", 2), ("C", "O2", 2)], lp={"O1": 2, "O2": 2})
    return panels([a, b], cols=2, captions=["carbon monoxide: 113 pm", "carbon dioxide: 116 pm"], gap=40)
def tetra(p, a, b, s=1, fill=CB):
    """A tetrahedron from above: triangle on the corners a, b, third corner on the left (s = 1) or right; Si and the top O in the middle."""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); L = dist(a, b); t = ang(a, b) + 90 * s; c = at(m, t, L * math.sqrt(3) / 2); g = tuple(sum(v) / 3 for v in zip(a, b, c)); p.poly([a, b, c], fill=fill, lw=1.5); return c, g
def corners(p, O, G):
    for g in G: p.circle(g, 6.5, fill="#ef9a9a", w=1.1); p.circle(g, 2.2, fill=INK, w=.5)
    seen = []
    for o in O:
        if all(dist(o, q) > 2 for q in seen): seen.append(o); p.circle(o, 5, fill="#ef9a9a", w=1.1)
    return len(seen) + len(G), len(G)                                                                     # oxygen atoms, silicon atoms
def ring(p, c, n, s):
    R = s / 2 / math.sin(math.pi / n); V = [at(c, 90 + 360 * k / n, R) for k in range(n)]; O, G = list(V), []
    for k in range(n): x, g = tetra(p, V[k], V[(k + 1) % n], -1); O.append(x); G.append(g)
    return corners(p, O, G)
@fig
def silicates():
    s = 46; a = Pic("a", 130, 130); x, g = tetra(a, (40, 45), (90, 45)); assert corners(a, [(40, 45), (90, 45), x], [g]) == (4, 1)
    b = Pic("b", 180, 130); m = (90, 65); O, G = [m], []
    for t in (150, -30): e = at(m, t, 50); x, g = tetra(b, m, e, 1); O += [e, x]; G.append(g)
    assert corners(b, O, G) == (7, 2)
    c = Pic("c", 170, 170); assert ring(c, (85, 85), 3, 50) == (9, 3)
    d = Pic("d", 210, 210); assert ring(d, (105, 105), 6, 48) == (18, 6)
    e = Pic("e", 340, 130); O, G = [], []
    for k in range(6): u, v = (20 + 50 * k, 65), (70 + 50 * k, 65); x, g = tetra(e, u, v, 1 if k % 2 else -1); O += [u, v, x]; G.append(g)
    n, si = corners(e, O, G); assert (n - 1) / si == 3
    f = Pic("f", 300, 210); O, G = [], []; h = 34; q = h * math.sqrt(3) / 2; U = {}
    for i in range(-1, 5):
        for j in range(4):
            o = (40 + 2 * h * i + h * (j % 2), 24 + 2 * q * j)
            for tri in ((o, (o[0] + h, o[1]), 1), (o, (o[0] - h, o[1]), 1)): 
                x = [o[0], tri[1][0]]
                if min(x) < 15 or max(x) > 290: continue
                y, g = tetra(f, o, tri[1], 1); O += [o, tri[1], y]; G.append(g)
    corners(f, O, G)
    return panels([a, b, c, d, e, f], cols=3, captions=["SiO$_{4}^{4−}$: alone", "Si$_{2}$O$_{7}^{6−}$: one corner shared", "Si$_{3}$O$_{9}^{6−}$: ring", "Si$_{6}$O$_{18}^{12−}$: ring (beryl)", "(SiO$_{3}^{2−}$)$_{n}$: chain", "(Si$_{2}$O$_{5}^{2−}$)$_{n}$: sheet"], gap=20, cap_size=19)
@fig
def silicone():
    p = Pic("silicone", 640, 170); y = 85; x = 50; A = {}; B = []
    for k in range(5): A[f"S{k}"] = ("Si", 95 + 110 * k, y); A[f"u{k}"] = ("CH$_{3}$", 95 + 110 * k, y + 48); A[f"d{k}"] = ("CH$_{3}$", 95 + 110 * k, y - 48); B += [(f"S{k}", f"u{k}", 1), (f"S{k}", f"d{k}", 1)]
    for k in range(4): A[f"O{k}"] = ("O", 150 + 110 * k, y); B += [(f"S{k}", f"O{k}", 1), (f"O{k}", f"S{k + 1}", 1)]
    A["l"] = ("CH$_{3}$", 40, y); A["r"] = ("CH$_{3}$", 595, y); B += [("S0", "l", 1), ("S4", "r", 1)]; struct(p, A, B); p.rect(68, 12, 54, 146, color=RED, lw=1.4, dash="5 4"); p.rect(508, 12, 54, 146, color=RED, lw=1.4, dash="5 4"); return p.svg()
@fig
def cage():
    V = sorted({q for t in ((0, 1, 2),) for r in itertools.permutations(t) for sg in itertools.product((1, -1), repeat=3) for q in [tuple(x * y + 0.0 for x, y in zip(r, sg))]}); assert len(V) == 24
    E = [(f"Si{i}", f"Si{j}") for i in range(24) for j in range(i) if abs(d3(V[i], V[j]) - 2 ** .5) < 1e-6]; assert len(E) == 36
    p = Pic("cage", 520, 230); mol3(p, (120, 115), {f"Si{i}": v for i, v in enumerate(V)}, E, 44, 28, 16, r=dict(Si=6), names=False, far=-.3)
    p.text((265, 165), "corners: Si or Al", at="e", size=14); p.text((265, 143), "lines: Si–O–Si or Si–O–Al", at="e", size=14); p.text((265, 105), "each Al leaves one − charge,", at="e", size=14, color=RED); p.text((265, 85), "so Na$^{+}$ sits in the holes", at="e", size=14, color=RED); return p.svg()


# ------------------------------------------------------------------ nitrogen
@fig
def haber():
    p = Pic("haber", 700, 220)
    for x, y, w, L, c in ((90, 160, 140, (ce("N2") + " + 3" + ce("H2"), "pure and dry"), CB), (320, 160, 170, ("reactor: iron", "700 K, 200 bar"), CY), (590, 160, 170, ("cooler:", ce("NH3") + " turns liquid"), CG), (590, 40, 130, ("liquid " + ce("NH3"),), CG)):
        h = 22 * len(L) + 12; p.rect(x - w / 2, y - h / 2, w, h, fill=c, lw=1.3, rx=6)
        for i, l in enumerate(L): p.text((x, y + 11 * (len(L) - 1) - 22 * i), l, size=15)
    p.arrow((161, 160), (233, 160)); p.arrow((406, 160), (503, 160)); p.arrow((590, 131), (590, 59)); p.poly([(530, 131), (530, 82), (260, 82)], close=False, color=BLUE, lw=1.8); p.arrow((260, 82), (260, 130), color=BLUE); p.text((395, 66), "left-over " + ce("N2") + " and " + ce("H2") + " go round again", size=14, color=BLUE); return p.svg()
@fig
def ostwald():
    p = Pic("ostwald", 720, 130)
    for x, w, s, c in ((65, 110, ce("NH3") + " + air", CB), (300, 70, "NO", CO), (470, 70, ce("NO2"), CR), (650, 90, ce("HNO3"), CG)): p.rect(x - w / 2, 58, w, 34, fill=c, lw=1.3, rx=6); p.text((x, 75), s, size=16)
    p.arrow((122, 75), (263, 75)); p.text((192, 88), "Pt/Rh gauze", at="n", size=13, gap=0); p.text((192, 60), "500 K, 9 bar", at="s", size=13, gap=0); p.arrow((337, 75), (433, 75)); p.text((385, 88), "+ " + ce("O2"), at="n", size=13, gap=0); p.arrow((507, 75), (603, 75)); p.text((555, 88), "+ " + ce("H2O"), at="n", size=13, gap=0)
    p.poly([(555, 72), (555, 24), (300, 24)], close=False, color=BLUE, lw=1.8); p.arrow((300, 24), (300, 56), color=BLUE); p.text((430, 12), "one NO in three comes back", size=13, color=BLUE); return p.svg()
@fig
def noxides():
    out = []; P = lambda n, w=190, h=120: Pic(n, w, h); o = lambda c, a, r=50: at(c, a, r)
    a = P("a"); lew(a, (40, 60), {"N1": (0, 0), "N2": (54, 0), "O": (108, 0)}, [("N1", "N2", 3), ("N2", "O", 1)], lp={"N1": 1, "O": 3})
    b = P("b"); lew(b, (65, 60), {"N": (0, 0), "O": (56, 0)}, [("N", "O", 2)], lp={"N": 1, "O": 2}, rad="N", lpa={"N": [140, 220]})
    c = P("c"); t = 134 / 2; lew(c, (95, 75), {"N": (0, 0), "O1": at((0, 0), 270 - t, 52), "O2": at((0, 0), 270 + t, 52)}, [("N", "O1", 2), ("N", "O2", 1)], lp={"O1": 2, "O2": 3}, rad="N", fca={"N": 135})
    d = P("d", 230); lew(d, (75, 60), {"N1": (0, 0), "N2": (72, 0), "O1": at((0, 0), 125, 46), "O2": at((72, 0), 60, 46), "O3": at((72, 0), 300, 46)}, [("N1", "N2", 1), ("N1", "O1", 2), ("N2", "O2", 2), ("N2", "O3", 1)], lp={"N1": 1, "O1": 2, "O2": 2, "O3": 3}, fca={"N2": 180 - 45})
    e = P("e", 230); lew(e, (80, 60), {"N1": (0, 0), "N2": (72, 0), "O1": at((0, 0), 120, 46), "O4": at((0, 0), 240, 46), "O2": at((72, 0), 60, 46), "O3": at((72, 0), 300, 46)}, [("N1", "N2", 1), ("N1", "O1", 2), ("N1", "O4", 1), ("N2", "O2", 2), ("N2", "O3", 1)], lp={"O1": 2, "O4": 3, "O2": 2, "O3": 3}, fca={"N1": 180, "N2": 0})
    f = P("f", 230); lew(f, (62, 62), {"N1": (0, 0), "O": (53, -22), "N2": (106, 0), "O1": at((0, 0), 90, 46), "O4": at((0, 0), 215, 46), "O2": at((106, 0), 90, 46), "O3": at((106, 0), 325, 46)}, [("N1", "O", 1), ("O", "N2", 1), ("N1", "O1", 2), ("N1", "O4", 1), ("N2", "O2", 2), ("N2", "O3", 1)], lp={"O": 2, "O1": 2, "O4": 3, "O2": 2, "O3": 3}, fca={"N1": 160, "N2": 20})
    return panels([a, b, c, d, e, f], cols=3, captions=["N$_{2}$O: linear", "NO: one single electron", "NO$_{2}$: bent, one single electron", "N$_{2}$O$_{3}$: long N–N", "N$_{2}$O$_{4}$: flat, long N–N", "N$_{2}$O$_{5}$ (gas): N–O–N"], gap=16)
@fig
def hno3():
    out = []
    for n, k in (("a", 0), ("b", 1)):
        p = Pic(n, 230, 130); lew(p, (120, 62), {"H": (-88, 26), "O1": (-54, 0), "N": (0, 0), "O2": at((0, 0), 60, 50), "O3": at((0, 0), 300, 50)}, [("H", "O1", 1), ("O1", "N", 1), ("N", "O2", 1 if k else 2), ("N", "O3", 2 if k else 1)], lp={"O1": 2, "O2": 3 if k else 2, "O3": 2 if k else 3}, fca={"N": 0}); out.append(p)
    return panels(out, cols=2, captions=["", ""], gap=40)
@fig
def frost():
    q = frame("frost", (-3.6, 5.9), (-1.6, 7), 58, 34, "oxidation number of nitrogen", "nE° / V in acid (energy above " + ce("N2") + ")", range(-3, 6), (0, 2, 4, 6))
    P = [(x, y) for _, x, y in FROST_N]
    for a, b in zip(P, P[1:]): q.seg(a, b, color=BLUE, w=2.4)
    for s, x, y in FROST_N: q.dot((x, y), color=BLUE); q.text((x, y + (.25 if x < 0 else -.42)), ce(s), at="n" if x < 0 else "e", size=14, gap=6)
    return q.svg()


# ------------------------------------------------------------------ phosphorus
def tet4(e):
    h = e / (2 * math.sqrt(2)); return [(h, h, h), (h, -h, -h), (-h, h, -h), (-h, -h, h)]
@fig
def p4():
    V = tet4(2.21); A = {f"P{i}": v for i, v in enumerate(V)}; B = [(f"P{i}", f"P{j}") for i in range(4) for j in range(i)]; assert all(abs(d3(A[u], A[v]) - 2.21) < 1e-9 for u, v in B)
    a = Pic("a", 200, 190); mol3(a, (100, 95), A, B, 52, 25, 12, r=dict(P=15)); b = Pic("b", 420, 190)
    for k in range(3):
        c = (75 + 130 * k, 95); T, U, L, R = (c[0], c[1] + 42), (c[0], c[1] - 42), (c[0] - 38, c[1]), (c[0] + 38, c[1])
        for u, v in ((T, L), (T, R), (U, L), (U, R), (T, U)): b.seg(u, v, w=2.2)                          # one bond of the tetrahedron (L-R) is open
        b.seg(R, (R[0] + (54 if k < 2 else 30), R[1]), w=2.2, dash=None if k < 2 else "4 4")
        if not k: b.seg(L, (L[0] - 26, L[1]), w=2.2, dash="4 4")
        for v in (T, U, L, R): ball(b, v, "P", 12, FILL["P"])
    return panels([a, b], cols=2, captions=["white: separate " + ce("P4") + ", angle 60°", "red: opened " + ce("P4") + " units in a chain"], gap=30)
def pox(top):
    b, ang_ = (1.66, 126) if not top else (1.60, 123.5); e = 2 * b * math.sin(math.radians(ang_ / 2)); V = tet4(e); A = {f"P{i}": v for i, v in enumerate(V)}; B = []; D = []; h = V[0][0]; z = h + math.sqrt(b * b - 2 * h * h)
    for k, (ax, sg) in enumerate(itertools.product(range(3), (1, -1))):
        o = [0, 0, 0]; o[ax] = sg * z; A[f"O{k}"] = tuple(o); near = sorted(range(4), key=lambda i: d3(V[i], o))[:2]
        for i in near: assert abs(d3(V[i], o) - b) < 1e-6; B.append((f"P{i}", f"O{k}"))
    if top:
        for i, v in enumerate(V): m = 1 + 1.43 / d3(v, (0, 0, 0)); A[f"O{6 + i}"] = tuple(x * m for x in v); B.append((f"P{i}", f"O{6 + i}")); D.append((f"P{i}", f"O{6 + i}"))
    return A, B, D
@fig
def poxides():
    out = []
    for t in (0, 1): A, B, D = pox(t); assert len(B) == 12 + 4 * t; p = Pic(str(t), 270, 270); mol3(p, (135, 135), A, B, 40, 14, 9, r=dict(P=13, O=11), dbl=D); out.append(p)
    return panels(out, cols=2, captions=["P$_{4}$O$_{6}$: O on all six edges", "P$_{4}$O$_{10}$: four more O outside"], gap=20)
@fig
def pcl5():
    a = Pic("a", 180, 170); shape(a, (90, 85), "P", [("Cl", UP), ("Cl", DOWN)] + [("Cl", az(k)) for k in EQ]); b = Pic("b", 180, 170); shape(b, (90, 85), "P", [("Cl", v) for v in TET], tilt=8); c = Pic("c", 180, 170); shape(c, (90, 85), "P", [("Cl", UP), ("Cl", DOWN)] + [("Cl", az(k)) for k in OCT])
    return panels([a, b, c], cols=3, captions=["gas: PCl$_{5}$ (214 and 202 pm)", "solid: PCl$_{4}^{+}$ …", "… and PCl$_{6}^{−}$"], gap=20)
@fig
def pacids():
    out = []; S = lambda n, w=150, h=140: Pic(n, w, h)
    for n, L, D, R in (("a", "H", "H", "OH"), ("b", "HO", "H", "OH"), ("c", "HO", "OH", "OH")):
        p = S(n); struct(p, dict(P=("P", 75, 72), O=("O", 75, 118), L=(L, 32, 72), R=(R, 118, 72), D=(D, 75, 26)), [("P", "O", 2), ("P", "L", 1), ("P", "R", 1), ("P", "D", 1)])
        for k, (s, x, y) in dict(L=(L, 32, 72), D=(D, 75, 26)).items():
            if s == "H": p.circle((x, y), 12, color=RED, w=1.6)
        out.append(p)
    p = S("d", 230); struct(p, dict(P=("P", 70, 72), Q=("P", 158, 72), M=("O", 114, 72), O=("O", 70, 118), N=("O", 158, 118), L=("HO", 28, 72), R=("OH", 200, 72), D=("OH", 70, 26), E=("OH", 158, 26)), [("P", "O", 2), ("Q", "N", 2), ("P", "M", 1), ("M", "Q", 1), ("P", "L", 1), ("Q", "R", 1), ("P", "D", 1), ("Q", "E", 1)]); out.append(p)
    q = Pic("e", 230, 230); c = (115, 108); A = {}; B = []
    for k in range(3):
        t = 90 + 120 * k; A[f"P{k}"] = ("P", *at(c, t, 48)); A[f"O{k}"] = ("O", *at(c, t + 60, 48)); A[f"d{k}"] = ("O", *at(at(c, t, 48), t + 38, 42)); w = at(at(c, t, 48), t - 38, 42); A[f"h{k}"] = ("OH" if w[0] > c[0] - 5 else "HO", *w); B += [(f"P{k}", f"O{k}", 1), (f"O{k}", f"P{(k + 1) % 3}", 1), (f"P{k}", f"d{k}", 2), (f"P{k}", f"h{k}", 1)]
    struct(q, A, B); out.append(q)
    return panels(out, cols=3, captions=["H$_{3}$PO$_{2}$: one OH", "H$_{3}$PO$_{3}$: two OH", "H$_{3}$PO$_{4}$: three OH", "H$_{4}$P$_{2}$O$_{7}$: four OH", "(HPO$_{3}$)$_{3}$: a ring"], gap=16)


# ------------------------------------------------------------------ oxygen, sulphur
@fig
def so23():
    out = []; a = Pic("a", 200, 120); t = 119.5 / 2; lew(a, (100, 78), {"S": (0, 0), "O1": at((0, 0), 270 - t, 56), "O2": at((0, 0), 270 + t, 56)}, [("S", "O1", 2), ("S", "O2", 2)], lp={"S": 1, "O1": 2, "O2": 2})
    b = Pic("b", 200, 150); lew(b, (100, 62), {"S": (0, 0), "O1": (0, 56), "O2": at((0, 0), 210, 56), "O3": at((0, 0), 330, 56)}, [("S", "O1", 2), ("S", "O2", 2), ("S", "O3", 2)], lp={"O1": 2, "O2": 2, "O3": 2}); c = Pic("c", 200, 120); lew(c, (100, 78), {"O1": (0, 0), "O2": at((0, 0), 270 - 58.5, 52), "O3": at((0, 0), 270 + 58.5, 52)}, [("O1", "O2", 2), ("O1", "O3", 1)], lp={"O1": 1, "O2": 2, "O3": 3}, fca={"O1": 25})
    return panels([c, a, b], cols=3, captions=["ozone: 117°, 128 pm", "SO$_{2}$: 119.5°, 143 pm", "SO$_{3}$ (gas): flat, 142 pm"], gap=20)
def crown(n, L, th):
    d13 = 2 * L * math.sin(math.radians(th / 2)); r = d13 / 2 / math.sin(2 * math.pi / n); h = math.sqrt(L * L - (2 * r * math.sin(math.pi / n)) ** 2); return [(r * math.cos(2 * math.pi * k / n), (h / 2) * (-1) ** k, r * math.sin(2 * math.pi * k / n)) for k in range(n)]
@fig
def rings():
    out = []
    for n, L, th in ((8, 2.06, 108), (6, 2.06, 102)):
        V = crown(n, L, th); A = {f"S{i}": v for i, v in enumerate(V)}; B = [(f"S{i}", f"S{(i + 1) % n}") for i in range(n)]; assert all(abs(d3(A[u], A[v]) - L) < 1e-9 for u, v in B); u, v = ([x - y for x, y in zip(V[k], V[0])] for k in (1, n - 1)); assert abs(math.degrees(math.acos(sum(x * y for x, y in zip(u, v)) / L ** 2)) - th) < .01
        p = Pic(str(n), 270, 160); mol3(p, (135, 80), A, B, 40, 0 if n == 8 else 14, 42, r=dict(S=13)); out.append(p)
    return panels(out, cols=2, captions=["S$_{8}$: a crown", "S$_{6}$: a chair"], gap=30)
@fig
def contact():
    p = Pic("contact", 720, 190)
    for x, y, w, L, c in ((80, 135, 130, ("burner:", "S or " + ce("FeS2")), CO), (290, 135, 140, ("cleaning, drying", "(dust, " + ce("As2O3") + ")"), "#eceff1"), (500, 135, 120, (ce("V2O5"), "720 K, 2 bar"), CY), (500, 35, 160, (ce("SO3") + " into", "98 % " + ce("H2SO4")), CB), (250, 35, 170, ("oleum", ce("H2S2O7")), CR), (60, 35, 100, (ce("H2SO4"),), CG)):
        h = 22 * len(L) + 10; p.rect(x - w / 2, y - h / 2, w, h, fill=c, lw=1.3, rx=6)
        for i, l in enumerate(L): p.text((x, y + 11 * (len(L) - 1) - 22 * i), l, size=14)
    p.arrow((146, 135), (219, 135)); p.text((182, 137), ce("SO2"), at="n", size=14); p.arrow((361, 135), (439, 135)); p.text((400, 137), "+ " + ce("O2"), at="n", size=14); p.arrow((500, 107), (500, 63)); p.text((506, 85), ce("SO3"), at="e", size=14); p.arrow((419, 35), (337, 35)); p.arrow((164, 35), (111, 35)); p.text((137, 37), "+ " + ce("H2O"), at="n", size=14); return p.svg()
@fig
def sacids():
    out = []; W = 175
    def one(n, tw, extra, w=W):
        p = Pic(n, w, 150); A = dict(S=("S", 75, 75), u=("O", 75, 122), d=("O", 75, 28), L=("HO", 30, 75)); B = [("S", "u", 2), ("S", "d", 2), ("S", "L", 1)]
        if tw:
            x = 75 + 44 * (len(extra) + 1); xs = 75; last = "S"
            for i, s in enumerate(extra): A[f"m{i}"] = (s, 75 + 44 * (i + 1), 75); B.append((last, f"m{i}", 1)); last = f"m{i}"
            A.update(Z=("S", x, 75), U=("O", x, 122), D=("O", x, 28), R=("OH", x + 44, 75)); B += [(last, "Z", 1), ("Z", "U", 2), ("Z", "D", 2), ("Z", "R", 1)]
        else:
            last = "S"
            for i, s in enumerate(extra): A[f"m{i}"] = (s, 75 + 44 * (i + 1), 75); B.append((last, f"m{i}", 1)); last = f"m{i}"
        struct(p, A, B)
        for u, v, k in B:
            if (A[u][0], A[v][0]) in (("O", "O"), ("O", "OH"), ("S", "S")): bl(p, A[u][1:], A[v][1:], 1, 10, 10, color=RED, w=3.2)
        return p
    a = one("a", 0, ["OH"]); b = one("b", 0, ["O", "OH"], 220); c = one("c", 1, ["O"], 230); d = one("d", 1, ["O", "O"], 280); e = one("e", 1, [], 190); f = Pic("f", 175, 150); struct(f, dict(S=("S", 75, 75), u=("O", 75, 122), L=("HO", 30, 75), R=("OH", 119, 75)), [("S", "u", 2), ("S", "L", 1), ("S", "R", 1)])
    from class11_chemistry_4 import dots
    dots(f, (75, 75), 270, 15, BLUE)
    return panels([f, a, b, e, c, d], cols=3, captions=["H$_{2}$SO$_{3}$: S is +4", "H$_{2}$SO$_{4}$", "H$_{2}$SO$_{5}$: one O–O", "H$_{2}$S$_{2}$O$_{6}$: one S–S", "H$_{2}$S$_{2}$O$_{7}$: S–O–S", "H$_{2}$S$_{2}$O$_{8}$: S–O–O–S"], gap=16)


# ------------------------------------------------------------------ halogens, noble gases
@fig
def xx():
    return bars("xx", XX, 280, 170, w=60, gap=34, colors={"F–F": "#ef9a9a"}).svg()
@fig
def clacids():
    out = []
    for n in range(4):
        p = Pic(str(n), 150, 140); A = dict(C=("Cl", 85, 70), H=("HO", 36, 70)); B = [("C", "H", 1)]; pos = [(132, 70)] if n == 1 else [(118, 106), (118, 34)] if n == 2 else [(85, 118), (132, 70), (85, 22)]
        for i in range(n): A[f"O{i}"] = ("O", *pos[i]); B.append(("C", f"O{i}", 2))
        struct(p, A, B); out.append(p)
    return panels(out, cols=4, captions=["HOCl: +1", "HClO$_{2}$: +3", "HClO$_{3}$: +5", "HClO$_{4}$: +7"], gap=14)
@fig
def interhal():
    P = lambda n: Pic(n, 170, 170); C = (85, 85); a = P("a"); shape(a, C, "Cl", [("F", UP), ("F", DOWN), ("F", az(185))], [az(k) for k in (65, 305)]); b = P("b"); shape(b, C, "Br", [("F", UP)] + [("F", az(k)) for k in OCT], [DOWN]); c = P("c"); FILL.setdefault("I", "#ce93d8"); shape(c, C, "I", [("F", UP), ("F", DOWN)] + [("F", az(15 + 72 * k)) for k in range(5)], tilt=26)
    return panels([a, b, c], cols=3, captions=["ClF$_{3}$: bent T", "BrF$_{5}$: square pyramid", "IF$_{7}$: pentagonal bipyramid"], gap=16)
@fig
def xenon():
    P = lambda n: Pic(n, 170, 170); C = (85, 85); a = P("a"); shape(a, C, "Xe", [("F", UP), ("F", DOWN)], [az(k) for k in EQ]); b = P("b"); shape(b, C, "Xe", [("F", az(k)) for k in OCT], [UP, DOWN]); c = P("c")
    lone = az(150, 55); v = []                                                                              # six F pushed away from the lone pair over one face
    base = [az(k) for k in OCT] + [UP, DOWN]
    for q in base: m = [x - .22 * y for x, y in zip(q, lone)]; l = math.sqrt(sum(x * x for x in m)); v.append(tuple(x / l for x in m))
    shape(c, C, "Xe", [("F", q) for q in v], [lone]); d = P("d"); shape(d, (85, 72), "Xe", [("O", q) for q in pyr(103)], [UP], tilt=12); e = P("e"); shape(e, C, "Xe", [("O", UP)] + [("F", az(k)) for k in OCT], [DOWN]); f = P("f"); shape(f, C, "Xe", [("O", q) for q in TET], tilt=8)
    return panels([a, b, c, d, e, f], cols=3, captions=["XeF$_{2}$: linear", "XeF$_{4}$: square planar", "XeF$_{6}$: distorted octahedron", "XeO$_{3}$: pyramid", "XeOF$_{4}$: square pyramid", "XeO$_{4}$: tetrahedron"], gap=14)
@fig
def xemap():
    p = Pic("xemap", 640, 210)
    for x, y, s, c in ((60, 170, "XeF$_{2}$", CB), (60, 105, "XeF$_{4}$", CB), (60, 40, "XeF$_{6}$", CB), (560, 170, "Xe + O$_{2}$ + HF", CG), (560, 105, "XeO$_{3}$ (+ Xe, O$_{2}$)", CO), (560, 40, "XeO$_{3}$ + HF", CO), (300, 40, "XeOF$_{4}$, XeO$_{2}$F$_{2}$", CY)):
        w = {60: 80, 560: 150, 300: 140}[x]; p.rect(x - w / 2, y - 17, w, 34, fill=c, lw=1.3, rx=6); p.text((x, y), s, size=15)
    for a, b, y in ((102, 483, 170), (102, 483, 105), (102, 228, 40), (372, 483, 40)): p.arrow((a, y), (b, y))
    p.text((292, 173), "water: redox", at="n", size=14); p.text((292, 108), "water: redox, disproportionation", at="n", size=14); p.text((165, 43), "+ H$_{2}$O", at="n", size=14); p.text((427, 43), "+ H$_{2}$O", at="n", size=14); p.text((300, 5), "Xe stays +6 all along this row", size=13, color=RED); return p.svg()


# ------------------------------------------------------------------ tests
@fig
def t_sil():
    p = Pic("t_sil", 220, 220); assert ring(p, (110, 110), 4, 56) == (12, 4); return p.svg()
@fig
def t_frost():
    q = frame("t_frost", (-1.6, 9), (-2.4, 10.6), 54, 26, "oxidation number of chlorine", "nE° / V in acid", range(-1, 8), (0, 2, 4, 6, 8, 10)); P = [(x, y) for _, x, y in FROST_CL]
    for a, b in zip(P, P[1:]): q.seg(a, b, color=BLUE, w=2.4)
    for s, x, y in FROST_CL: q.dot((x, y), color=BLUE); q.text((x, y - .55), ce(s) + ("" if s == "Cl2" else f" ({y:.2f})".replace("-", "−")), at="e", size=14, gap=8)
    return q.svg()
@fig
def t_loop():
    p = Pic("t_loop", 660, 220)
    for x, y, w, s, c in ((330, 160, 110, "reactor", CY), (520, 160, 100, "cooler", CG)): p.rect(x - w / 2, y - 22, w, 44, fill=c, lw=1.3, rx=6); p.text((x, y), s, size=16)
    p.arrow((60, 160), (273, 160)); p.text((130, 163), "fresh gas, 100 mol/s", at="n", size=14); p.text((130, 157), "1.0 % argon", at="s", size=14); p.arrow((386, 160), (468, 160)); p.arrow((571, 160), (640, 160)); p.text((606, 163), "liquid NH$_{3}$", at="n", size=14)
    p.poly([(520, 137), (520, 70), (240, 70)], close=False, lw=1.9, color=BLUE); p.arrow((240, 70), (240, 157), color=BLUE); p.text((330, 66), "gas goes round again", at="s", size=14, color=BLUE); p.arrow((450, 70), (450, 18), color=RED); p.text((458, 34), "let out: 10 % argon", at="e", size=14, color=RED); return p.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
