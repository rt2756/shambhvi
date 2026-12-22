"""Figures for class 12 chemistry Ch 5, Coordination Compounds. Every complex is drawn from site vectors in space, and the isomers are found by
trying every arrangement on the six (or four) sites and throwing out those that a rotation turns into each other."""
import itertools, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic
from class12_chemistry_1 import frame
from class11_chemistry_4 import az, TET, BLUE, RED, GREEN, GREY, at
from class12_chemistry_4 import ce, boxes

OUT = out_dir("assets/img/class12/chemistry/5")
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn

# ------------------------------------------------------------------ isomers by counting
SITES = {"oct": [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], "sq": [(1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1)], "tet": [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]}
def _ops():
    """All 48 symmetries of the cube as (matrix, determinant)."""
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            m = [[s[i] if p[i] == j else 0 for j in range(3)] for i in range(3)]
            d = sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3]) for i in range(3)); yield m, d
def perms(shape, det):
    S = SITES[shape]; out = set()
    for m, d in _ops():
        im = [tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3)) for v in S]
        if d == det and set(im) == set(S): out.add(tuple(S.index(v) for v in im))
    return out
ROT, MIR = {s: perms(s, 1) for s in SITES}, {s: perms(s, -1) for s in SITES}
assert [len(ROT[s]) for s in ("oct", "sq", "tet")] == [24, 8, 12]
def move(iso, q):
    labels, rings = iso; new = [None] * len(labels)
    for i, l in enumerate(labels): new[q[i]] = l
    return tuple(new), tuple(sorted(tuple(sorted((q[a], q[b]))) for a, b in rings))
def canon(iso, shape): return min(move(iso, q) for q in ROT[shape])
def chiral(iso, shape="oct"): return canon(move(iso, next(iter(MIR[shape]))), shape) != canon(iso, shape)
def isomers(uni, che=(), shape="oct"):
    """uni: list of one-armed ligands. che: donor pairs of the two-armed ones. Returns [(isomer, chiral?)], every mirror image counted."""
    S = SITES[shape]; n = len(S); found = {}; near = [(a, b) for a in range(n) for b in range(n) if a != b and sum(x * y for x, y in zip(S[a], S[b])) == (0 if shape != "tet" else -1)]
    def place(labels, rings, k):
        if k < len(che):
            for a, b in near:
                if labels[a] is None and labels[b] is None: l = list(labels); l[a], l[b] = che[k]; place(l, rings + [(a, b)], k + 1)
            return
        free = [i for i in range(n) if labels[i] is None]
        for order in set(itertools.permutations(uni)):
            l = list(labels)
            for i, x in zip(free, order): l[i] = x
            c = canon((tuple(l), tuple(rings)), shape); found[c] = chiral(c, shape)
    place([None] * n, [], 0); return sorted(found.items(), key=lambda t: (t[1], t[0]))
def count(uni, che=(), shape="oct"):
    """(geometrical isomers, optically active pairs, stereoisomers in all)"""
    r = isomers(uni, che, shape); c = sum(ch for _, ch in r); return (len(r) - c // 2, c // 2, len(r))
EN, OX, GLY = ("N", "N"), ("O", "O"), ("N", "O")
COUNTS = {"MA5B": count("AAAAAB"), "MA4B2": count("AAAABB"), "MA3B3": count("AAABBB"), "MA2B2C2": count("AABBCC"), "MA4BC": count("AAAABC"), "MA3B2C": count("AAABBC"), "MABCDEF": count("ABCDEF"), "M(AA)3": count("", [EN] * 3), "M(AA)2B2": count("BB", [EN] * 2),
    "M(AA)2BC": count("BC", [EN] * 2), "M(AA)B2C2": count("BBCC", [EN]), "M(AA)B4": count("BBBB", [EN]), "M(AB)3": count("", [GLY] * 3), "sq MA2B2": count("AABB", (), "sq"), "sq MA2BC": count("AABC", (), "sq"), "sq MA3B": count("AAAB", (), "sq"), "sq MABCD": count("ABCD", (), "sq"), "sq M(AB)2": count("", [GLY] * 2, "sq"),
    "tet MA2B2": count("AABB", (), "tet"), "tet MA2BC": count("AABC", (), "tet"), "tet MABCD": count("ABCD", (), "tet")}

# ------------------------------------------------------------------ drawing in space
WORLD = {"oct": [az(38), az(218), (0, 1, 0), (0, -1, 0), az(128), az(308)], "sq": [az(40), az(130), az(220), az(310)], "tet": TET}
TXT = {"N": "", "NH3": ("NH3", "H3N"), "H2O": ("OH2", "H2O"), "NO2": ("NO2", "O2N"), "CN": ("CN", "NC"), "CO": ("CO", "OC")}
def lab(l, left): a = TXT.get(l, (l, l)); return ce(a[1 if left else 0]) if a else ""
COL = {"Cl": GREEN, "Br": "#8d5524", "NH3": BLUE, "NO2": RED, "CN": PURPLE, "H2O": "#00838f", "py": PURPLE, "F": GREEN}
def cplx(p, c, metal, labels, rings=(), ring="en", shape="oct", L=52, tilt=20, flip=False, size=15, view=None, donors=False):
    t = math.radians(tilt); V = view or WORLD[shape]
    def turn(v): x = -v[0] if flip else v[0]; return (x, v[1] * math.cos(t) - v[2] * math.sin(t), v[1] * math.sin(t) + v[2] * math.cos(t))
    W = [turn(v) for v in V]; P = lambda v, r: (c[0] + r * v[0], c[1] + r * v[1]); inring = {i for r in rings for i in r}
    for a, b in itertools.combinations(range(len(V)), 2): assert math.hypot(P(W[a], L)[0] - P(W[b], L)[0], P(W[a], L)[1] - P(W[b], L)[1]) > 15, (p.name, a, b)
    def arc(a, b):
        u, v = W[a], W[b]; pts = []
        for k in range(0, 25):
            f = k / 24; g = math.radians(90 * f); w = [math.cos(g) * x + math.sin(g) * y for x, y in zip(u, v)]; r = L * (.93 + .42 * math.sin(math.pi * f) ** .7); pts.append(P(w, r))
        mid = [(x + y) / math.sqrt(2) for x, y in zip(u, v)]; return pts, mid, u[2] + v[2]
    todo = [(W[i][2], "b", i) for i in range(len(V))] + [(z, "r", (a, b)) for a, b in rings for z in [arc(a, b)[2] / 2]] + [(0, "c", None)]
    for z, kind, i in sorted(todo, key=lambda k: (round(k[0], 4), k[1])):
        if kind == "c": p.circle(c, 13, fill="#ffe0b2", w=1.2); p.text(c, metal, size=14, bold=True); continue
        if kind == "r":
            pts, mid, _ = arc(*i); p.poly(pts, close=False, color=GREY if z < -.2 else BLUE, lw=2.4); q = P(mid, L * 1.6); m = math.hypot(mid[0], mid[1])
            if m < .45: k = max(i, key=lambda j: abs(W[j][0]) + (.01 if j == i[0] else 0)); g = P(W[k], L); p.text(g, ring, at="w" if W[k][0] < 0 else "e", size=14, color=BLUE, gap=6) if ring else None; continue
            (p.text(q, ring, size=14, color=BLUE) if ring else None); continue
        v = W[i]; e = P(v, L); m = math.hypot(e[0] - c[0], e[1] - c[1]); u = ((e[0] - c[0]) / m, (e[1] - c[1]) / m); a0 = (c[0] + 13.5 * u[0], c[1] + 13.5 * u[1]); s = lab(labels[i], u[0] < -.3); back = 0 if i in inring else 4
        a1 = (e[0] - back * u[0], e[1] - back * u[1]); n = (-u[1], u[0])
        if abs(V[i][1]) < .99 and v[2] > .3: p.poly([a0, (a1[0] + 4 * n[0], a1[1] + 4 * n[1]), (a1[0] - 4 * n[0], a1[1] - 4 * n[1])], fill=INK, lw=.5)
        elif abs(V[i][1]) < .99 and v[2] < -.3:
            for k in range(5): f = (k + .7) / 5; q = (a0[0] + f * (a1[0] - a0[0]), a0[1] + f * (a1[1] - a0[1])); w = 1 + 3.5 * f; p.seg((q[0] - w * n[0], q[1] - w * n[1]), (q[0] + w * n[0], q[1] + w * n[1]), w=1.4)
        else: p.seg(a0, a1, w=2.2)
        if i in inring:
            if donors: p.circle(e, 10, fill="#fff", color=BLUE, w=1.2); p.text(e, labels[i], size=13, bold=True, color=BLUE)
            else: p.dot(e, r=3, color=BLUE)
            continue
        if s: p.text(e, s, at="n" if u[1] > .85 else "s" if u[1] < -.85 else "w" if u[0] < 0 else "e", size=size, color=COL.get(labels[i], INK), gap=3)
def charge(p, x, y, q, h=14): p.poly([(x - 9, y), (x, y), (x, y - h)], close=False, lw=1.6); p.text((x + 3, y), q, at="e", size=14, gap=1)
def cell(name, *a, w=196, h=178, q=None, cy=None, **k):
    p = Pic(name, w, h); cplx(p, (w / 2, cy or h / 2), *a, **k)
    if q: charge(p, w - 32, h - 10, q)
    return p
def pair(name, *a, w=196, h=178, q=None, **k):
    """A form and its mirror image with the mirror between them."""
    p = Pic(name, 2 * w + 20, h + 14); cplx(p, (w / 2, h / 2 + 14), *a, **k); k["flip"] = not k.get("flip", False); cplx(p, (1.5 * w + 20, h / 2 + 14), *a, **k)
    p.seg((w + 10, 18), (w + 10, h + 8), color=GREY, w=1.4, dash="6 5"); p.text((w + 10, 6), "mirror", size=13, color=GREY)
    if q: charge(p, w - 14, h + 6, q); charge(p, 2 * w - 2, h + 6, q)
    return p
def same(labels, rings=(), shape="oct"): return canon((tuple(labels), tuple(rings)), shape)

# sites of "oct": 0 right, 1 left, 2 top, 3 bottom, 4 front, 5 back
CIS2, TRANS2 = lambda A, B: [B, A, B, A, A, A], lambda A, B: [A, A, B, B, A, A]
RCIS, RTRANS = [(3, 1), (4, 5)], [(0, 4), (1, 5)]
R_CIS = [(1, 5), (3, 4)]                       # two rings that leave top and right free
R_TR = [(4, 1), (0, 5)]                        # two rings around the belt, top and bottom free
R_TRIS = [(0, 2), (1, 5), (3, 4)]
assert not chiral((tuple("NNXXNN"), tuple(R_TR))) and chiral((tuple("XNXNNN"), tuple(R_CIS))) and chiral((tuple("N" * 6), tuple(R_TRIS)))


@fig
def polyhedra():
    P = lambda n: Pic(n, 170, 170); C = (85, 85); out = []; TBP = [(0, 1, 0), (0, -1, 0), az(185), az(65), az(305)]
    for n, shape, view, k in (("a", "oct", [az(0), az(180)], 2), ("b", "tet", None, 4), ("c", "sq", None, 4), ("d", "oct", TBP, 5), ("e", "oct", None, 6)):
        p = P(n); cplx(p, C, "M", ["L"] * k, shape=shape, view=view); out.append(p)
    return panels(out, cols=5, gap=2, cap_size=14, captions=["2: linear", "4: tetrahedral", "4: square planar", "5: trigonal bipyramidal", "6: octahedral"])
@fig
def pt_cistrans():
    a = cell("a", "Pt", ["Cl", "Cl", "NH3", "NH3"], shape="sq", h=130); b = cell("b", "Pt", ["Cl", "NH3", "Cl", "NH3"], shape="sq", h=130)
    assert COUNTS["sq MA2B2"] == (2, 0, 2); return panels([a, b], cols=2, captions=["cis: equal ligands are neighbours", "trans: equal ligands are opposite"])
@fig
def mabcd():
    L = "ABXL"; forms = [["A", o, *[x for x in "BXL" if x != o][:1], *[x for x in "BXL" if x != o][1:]] for o in "BXL"]
    out = []
    for n, opp in zip("abc", "BXL"):
        r = [x for x in "BXL" if x != opp]; l = ["A", r[0], opp, r[1]]; out.append((cell(n, "M", l, shape="sq", w=170, h=126), same(l, (), "sq"), opp))
    assert len({o[1] for o in out}) == 3 == COUNTS["sq MABCD"][0]; return panels([o[0] for o in out], cols=3, captions=[f"{o[2]} opposite A" for o in out])
@fig
def ma4b2():
    a = cell("a", "Co", CIS2("NH3", "Cl"), q="+"); b = cell("b", "Co", TRANS2("NH3", "Cl"), q="+"); assert COUNTS["MA4B2"] == (2, 0, 2); return panels([a, b], cols=2, captions=["cis (violet)", "trans (green)"])
@fig
def coen2():
    a = cell("a", "Co", ["Cl", "", "Cl", "", "", ""], R_CIS, q="+"); b = cell("b", "Co", ["", "", "Cl", "Cl", "", ""], R_TR, q="+", w=230); return panels([a, b], cols=2, captions=["cis", "trans"])
@fig
def facmer():
    f = ["NO2", "NH3", "NO2", "NH3", "NO2", "NH3"]; m = ["NO2", "NH3", "NO2", "NO2", "NH3", "NH3"]; assert same(f) != same(m) and COUNTS["MA3B3"] == (2, 0, 2)
    return panels([cell("a", "Co", f), cell("b", "Co", m)], cols=2, captions=["fac: three on one face", "mer: three round the middle"])
@fig
def en3():
    assert COUNTS["M(AA)3"] == (1, 1, 2); p = pair("en3", "Co", [""] * 6, R_TRIS, q="3+"); return p.svg()
@fig
def ptcl2en2():
    assert COUNTS["M(AA)2B2"] == (2, 1, 3); return pair("ptcl2en2", "Pt", ["Cl", "", "Cl", "", "", ""], R_CIS, q="2+").svg()
@fig
def fecn4():
    return panels([cell("a", "Fe", CIS2("CN", "NH3"), q="−"), cell("b", "Fe", TRANS2("CN", "NH3"), q="−")], cols=2, captions=["cis", "trans"])
@fig
def crox2():
    return panels([cell("a", "Cr", ["Cl", "", "Cl", "", "", ""], R_CIS, "ox", q="3−"), cell("b", "Cr", ["", "", "Cl", "Cl", "", ""], R_TR, "ox", q="3−", w=230)], cols=2, captions=["cis: chiral", "trans: not chiral"])
@fig
def crox3(): return pair("crox3", "Cr", [""] * 6, R_TRIS, "ox", q="3−").svg()
@fig
def ptnh3():
    out = []
    for n, opp in zip("abc", ("py", "Cl", "Br")):
        r = [x for x in ("Br", "Cl", "py") if x != opp]; out.append(cell(n, "Pt", ["NH3", r[0], opp, r[1]], shape="sq", w=180, h=126))
    return panels(out, cols=3, captions=["py opposite " + ce("NH3"), "Cl opposite " + ce("NH3"), "Br opposite " + ce("NH3")])
def mixed(name, metal, X, Y, q):
    """M X2 Y2 (en): all forms. The en ring always sits at the back and at the left."""
    ring = [(1, 5)]; F = {}
    for t in ((X, X, Y, Y), (Y, Y, X, X), (X, Y, X, Y), (Y, X, Y, X), (X, Y, Y, X), (Y, X, X, Y)):
        l = [t[0], "N", t[1], t[2], t[3], "N"]; F.setdefault(same(l, ring), l)
    r = [(l, chiral(k)) for k, l in F.items()]; ach = [l for l, c in r if not c]; ch = [l for l, c in r if c]; assert len(ach) == 2 and len(ch) == 2 and COUNTS["M(AA)B2C2"] == (3, 1, 4); return ring, ach, ch
def trans_of(l):
    opp = [(0, 1), (2, 3), (4, 5)]; return {l[a] for a, b in opp if l[a] == l[b]}
def mixedfig(name, metal, X, Y, q):
    ring, ach, ch = mixed(name, metal, X, Y, q); ach.sort(key=lambda l: trans_of(l) != {X}); blank = lambda l: ["" if x == "N" else x for x in l]
    a = [cell(n, metal, blank(l), ring, q=q) for n, l in zip("ab", ach)]; b = cell("c", metal, blank(ch[0]), ring, q=q); d = cell("d", metal, blank(ch[0]), ring, q=q, flip=True)
    return panels(a + [b, d], cols=2, captions=[f"{ce(X)} trans to {ce(X)}", f"{ce(Y)} trans to {ce(Y)}", "both cis: first form", "both cis: its mirror image"])
@fig
def crnh3en(): return mixedfig("crnh3en", "Cr", "Cl", "NH3", "+")
@fig
def conh3en(): return mixedfig("conh3en", "Co", "Cl", "NH3", "+")
@fig
def coclnh3():
    assert COUNTS["M(AA)2BC"] == (2, 1, 3); K = dict(q="2+"); l = ["Cl", "", "NH3", "", "", ""]
    return panels([cell("a", "Co", ["", "", "Cl", "NH3", "", ""], R_TR, w=230, **K), cell("b", "Co", l, R_CIS, **K), cell("c", "Co", l, R_CIS, flip=True, **K)], cols=3, captions=["trans", "cis: first form", "cis: its mirror image"])
@fig
def tetcheck():
    a = cell("a", "M", ["A", "A", "B", "B"], shape="tet", tilt=8); b = cell("b", "M", ["A", "B", "A", "B"], shape="tet", tilt=8); assert COUNTS["tet MA2B2"] == (1, 0, 1) and same("AABB", (), "tet") == same("ABAB", (), "tet")
    return panels([a, b], cols=2, captions=["one arrangement", "the same one, turned round"])

@fig
def werner():
    out = []
    for n, l, q, cap in (("a", ["NH3"] * 6, "3+", "3 Cl$^−$ outside: 3 AgCl"), ("b", ["NH3", "NH3", "Cl", "NH3", "NH3", "NH3"], "2+", "2 Cl$^−$ outside: 2 AgCl"), ("c", TRANS2("NH3", "Cl"), "+", "1 Cl$^−$ outside: 1 AgCl"), ("d", CIS2("NH3", "Cl"), "+", "1 Cl$^−$ outside: 1 AgCl")):
        assert int(cap[0]) + l.count("Cl") == 3; out.append((cell(n, "Co", l, q=q, w=170), cap))
    return panels([o[0] for o in out], cols=4, gap=2, cap_size=14, captions=[o[1] for o in out])
@fig
def edta():
    p = Pic("edta", 250, 220); l = ["O", "N", "O", "O", "N", "O"]; r = [(1, 4), (1, 5), (1, 2), (4, 0), (4, 3)]; assert l.count("O") == 4 and all(SITES["oct"][a] != tuple(-x for x in SITES["oct"][b]) for a, b in r)
    cplx(p, (125, 110), "Ca", l, r, "", L=66, donors=True); charge(p, 215, 205, "2−"); return p.svg()
def lone(p, c, a, R=15):
    for k in (-1, 1): q = at(c, a + 14 * k, R); p.circle(q, 1.8, fill=RED, color=RED, w=.5)
@fig
def ambident():
    from class11_chemistry_4 import bond as _b
    def bond(q, u, v, n):
        if n < 3: return _b(q, u, v, n)
        m = dist(u, v); o = (-(v[1] - u[1]) / m, (v[0] - u[0]) / m); f = lambda t, k: (u[0] + t * (v[0] - u[0]) + k * o[0], u[1] + t * (v[1] - u[1]) + k * o[1])
        for k in (-4, 0, 4): q.seg(f(11 / m, k), f(1 - 11 / m, k), w=1.6)
    a = Pic("a", 180, 110); M, N, O1, O2 = (24, 55), (84, 55), (122, 88), (122, 22); a.arrow((74, 55), (40, 55), color=RED); bond(a, N, O1, 2); bond(a, N, O2, 1)
    for q, s in ((M, "Co"), (N, "N"), (O1, "O"), (O2, "O")): a.text(q, s, size=18, bold=s == "Co")
    a.text((133, 32), "−", size=16, color=RED)
    b = Pic("b", 200, 110); O, N, Q = (84, 38), (124, 66), (166, 44); b.arrow((74, 40), (42, 50), color=RED); bond(b, O, N, 1); bond(b, N, Q, 2)
    for q, s in (((24, 55), "Co"), (O, "O"), (N, "N"), (Q, "O")): b.text(q, s, size=18, bold=s == "Co")
    c = Pic("c", 200, 80); S, C, N = (84, 25), (126, 48), (170, 72); c.arrow((74, 28), (42, 38), color=RED); bond(c, S, C, 1); bond(c, C, N, 3)
    for q, s in (((24, 42), "M"), (S, "S"), (C, "C"), (N, "N")): c.text(q, s, size=18, bold=s == "M")
    d = Pic("d", 200, 80); N, C, S = (84, 42), (128, 42), (172, 42); d.arrow((74, 42), (42, 42), color=RED); bond(d, N, C, 2); bond(d, C, S, 2)
    for q, s in (((24, 42), "M"), (N, "N"), (C, "C"), (S, "S")): d.text(q, s, size=18, bold=s == "M")
    return panels([a, b, c, d], cols=2, captions=["nitrito-N: through nitrogen", "nitrito-O: through oxygen", "thiocyanato-S: through sulphur", "thiocyanato-N: through nitrogen"])


# ------------------------------------------------------------------ valence bond boxes
def hund(n, orb=5): return [(1 if n > i else 0, 1 if n > orb + i else 0) for i in range(orb)]
def squeeze(n, orb): return [(1, 1)] * (n // 2) + ([(1, 0)] if n % 2 else []) + [(0, 0)] * (orb - (n + 1) // 2)
KEYS = [("3d", 5), ("4s", 1), ("4p", 3), ("4d", 5)]
def vrow(p, y, d, use, title, four=True, w=22):
    """use: how many ligand pairs go into (3d, 4s, 4p, 4d). Metal electrons black, ligand pairs red."""
    x = 118; p.text((108, y + 14), title, at="w", size=14); spans = []
    for (n, k), u in zip(KEYS if four else KEYS[:3], use):
        occ = list(d) if n == "3d" else [(0, 0)] * k; hot = set()
        slots = [i for i in range(k) if occ[i] == (0, 0)]; slots = slots[-u:] if n == "3d" and u else slots[:u]; assert len(slots) == u, (p.name, title, n)
        for i in slots: occ[i] = (1, 1); hot |= {(i, True), (i, False)}
        boxes(p, x, y, occ, w=w, hot=hot)
        if u: spans += [(x + i * w, x + (i + 1) * w) for i in slots]
        x += k * w + 16
    return spans
def vhead(p, y, four, w=22):
    x = 118
    for n, k in KEYS if four else KEYS[:3]: p.text((x + k * w / 2, y), n, size=14, color=GREY); x += k * w + 16
def vbt(name, rows, four=True):
    """rows: (label of the ion, d electrons, paired?, use, hybrid, label of the complex)."""
    H = 108 * len(rows) + 22; p = Pic(name, 482 if four else 356, H); vhead(p, H - 8, four); y = H - 54
    for ion, n, low, use, hyb, comp, unp in rows:
        occ = squeeze(n, 5 - use[0]) + [(0, 0)] * use[0] if low else hund(n)
        assert sum(map(sum, occ)) == n and sum(a != b for a, b in occ) == unp
        vrow(p, y, hund(n), (0, 0, 0, 0), ion, four); sp = vrow(p, y - 42, occ, use, comp, four); a, b = min(s[0] for s in sp), max(s[1] for s in sp)
        p.seg((a, y - 48), (b, y - 48), color=RED, w=1.6); p.text(((a + b) / 2, y - 49), hyb + f", {unp or 'no'} unpaired electron" + ("" if unp == 1 else "s"), at="s", size=13, color=RED, gap=3); y -= 108
    return p.svg()
D2, SD2, SP3, DSP = ("d$^2$sp$^3$", (2, 1, 3, 0)), ("sp$^3$d$^2$", (0, 1, 3, 2)), ("sp$^3$", (0, 1, 3, 0)), ("dsp$^2$", (1, 1, 2, 0))
br = lambda s, q: "[" + ce(s) + "]$^{" + q + "}$"
@fig
def vbt_co(): return vbt("vbt_co", [(ce("Co^3+"), 6, True, D2[1], D2[0], br("Co(NH3)6", "3+"), 0), (ce("Co^3+"), 6, False, SD2[1], SD2[0], br("CoF6", "3−"), 4)])
@fig
def vbt_ni(): return vbt("vbt_ni", [(ce("Ni^2+"), 8, False, SP3[1], SP3[0], br("NiCl4", "2−"), 2), (ce("Ni^2+"), 8, True, DSP[1], DSP[0], br("Ni(CN)4", "2−"), 0), ("Ni", 10, False, SP3[1], SP3[0], "[" + ce("Ni(CO)4") + "]", 0)], False)
@fig
def vbt_ex(): return vbt("vbt_ex", [(ce("Fe^2+"), 6, True, D2[1], D2[0], br("Fe(CN)6", "4−"), 0), (ce("Fe^3+"), 5, False, SD2[1], SD2[0], br("FeF6", "3−"), 5), (ce("Co^3+"), 6, True, D2[1], D2[0], br("Co(ox)3", "3−"), 0), (ce("Co^3+"), 6, False, SD2[1], SD2[0], br("CoF6", "3−"), 4)])


# ------------------------------------------------------------------ crystal field
def clover(p, c, turn, R=46, fill="#90caf9"):
    for k in range(4):
        a = turn + 90 * k; p.poly([c] + [at(c, a + t, R * max(0, math.cos(math.radians(2 * t))) ** .8) for t in range(-45, 46, 5)], fill=fill if k % 2 == 0 else "#ffcc80", color=BLUE, lw=1.2)
@fig
def dlobes():
    out = []
    for n, t in (("a", 0), ("b", 45)):
        p = Pic(n, 210, 210); c = (105, 105); clover(p, c, t)
        for k in range(4): e = at(c, 90 * k, 78); p.circle(e, 13, fill="#ffcdd2", w=1.2); p.text(e, "L", size=14); p.seg(at(c, 90 * k, 48 if t == 0 else 5), at(c, 90 * k, 64), color=GREY, w=1, dash="3 3")
        out.append(p)
    return panels(out, cols=2, captions=["d$_{x²−y²}$: lobes point at the ligands", "d$_{xy}$: lobes point between them"])
def level(p, x, y, n, w=30, gap=8, color=INK, up=()):
    for k in range(n): a = x + (k - n / 2) * (w + gap) + gap / 2; p.seg((a, y), (a + w, y), color=color, w=2.6); [p.arrow((a + w / 2 + dx, y + s), (a + w / 2 + dx, y + e), color=RED, w=1.8) for dx, s, e in ([(-5, -11, 13), (5, 13, -11)] if len(up) > k and up[k] == 2 else [(0, -11, 13)] if len(up) > k and up[k] else [])]
@fig
def octsplit():
    p = Pic("octsplit", 600, 240); D, b = 130, 108; assert abs(3 * .4 - 2 * .6) < 1e-9; level(p, 80, 34, 5, 18, 5); level(p, 270, b, 5, 18, 5); level(p, 450, b + .6 * D, 2, color=RED); level(p, 450, b - .4 * D, 3, color=BLUE)
    p.text((80, 24), "free ion", at="s", size=14); p.text((270, b - 8), "even field all round", at="s", size=14); p.seg((330, b), (560, b), color=GREY, w=1, dash="5 4")
    for y in (b + .6 * D, b - .4 * D): p.seg((332, b), (386, y), color=GREY, w=1, dash="4 4")
    p.seg((142, 34), (208, b), color=GREY, w=1, dash="4 4"); p.text((450, b + .6 * D + 6), "$e_g$", at="n", size=16, color=RED); p.text((450, b - .4 * D - 6), "$t_{2g}$", at="s", size=16, color=BLUE)
    p.arrow((525, b), (525, b + .6 * D), both=True, w=1.4); p.text((529, b + .3 * D), "+0.6 $Δ_o$", at="e", size=14); p.arrow((525, b), (525, b - .4 * D), both=True, w=1.4); p.text((529, b - .2 * D), "−0.4 $Δ_o$", at="e", size=14); return p.svg()
@fig
def tetsplit():
    p = Pic("tetsplit", 560, 210); D, b = 135, 95; T = D * 4 / 9; assert abs(3 * .4 - 2 * .6) < 1e-9
    level(p, 130, b + .6 * D, 2, color=RED); level(p, 130, b - .4 * D, 3, color=BLUE); level(p, 420, b + .4 * T, 3, color=RED); level(p, 420, b - .6 * T, 2, color=BLUE); p.seg((60, b), (500, b), color=GREY, w=1, dash="5 4")
    p.text((130, b + .6 * D + 6), "$e_g$", at="n", size=16, color=RED); p.text((130, b - .4 * D - 6), "$t_{2g}$", at="s", size=16, color=BLUE); p.text((420, b + .4 * T + 6), "$t_2$", at="n", size=16, color=RED); p.text((420, b - .6 * T - 6), "$e$", at="s", size=16, color=BLUE)
    p.arrow((212, b - .4 * D), (212, b + .6 * D), both=True, w=1.4); p.text((216, b + 24), "$Δ_o$", at="e", size=16); p.arrow((500, b - .6 * T), (500, b + .4 * T), both=True, w=1.4); p.text((504, b + 8), "$Δ_t$ = $\\frac{4}{9}Δ_o$", at="e", size=16)
    p.text((130, -12), "octahedral", size=14); p.text((420, -12), "tetrahedral", size=14); return p.svg()
def octfill(n, low):
    """(t2g, eg) occupation as lists"""
    o = [0] * 5
    if low:
        for e in range(n): o[e % 3 if e < 6 else 3 + (e - 6) % 2] += 1
    else:
        for e in range(n): o[e % 5] += 1
    return o[:3], o[3:]
@fig
def d4two():
    p = Pic("d4two", 560, 225)
    for x, D, low, c1, c2 in ((130, 55, False, "$Δ_o$ < $P$: weak field", "high spin, 4 unpaired"), (400, 120, True, "$Δ_o$ > $P$: strong field", "low spin, 2 unpaired")):
        t, e = octfill(4, low); assert sum(v == 1 for v in t + e) == int(c2.split()[2]); level(p, x, 72, 3, up=t); level(p, x, 72 + D, 2, up=e); p.arrow((x + 78, 72), (x + 78, 72 + D), both=True, w=1.4); p.text((x + 82, 72 + D / 2), "$Δ_o$", at="e", size=15); p.text((x, 36), c1, size=14); p.text((x, 14), c2, size=14, color=RED)
    return p.svg()
def cfse(n, low=False): t, e = octfill(n, low); return -.4 * sum(t) + .6 * sum(e)
@fig
def cfsegraph():
    q = frame("cfsegraph", (-.4, 10.6), (0, 2.6), 46, 78, "number of d electrons", "stabilisation / $Δ_o$", range(0, 11), (0, .4, .8, 1.2, 1.6, 2, 2.4), yf="{:.1f}")
    for low, c, dash in ((False, BLUE, None), (True, RED, "6 4")):
        da = f' stroke-dasharray="{dash}"' if dash else ""; q.items.append('<path d="M' + " L".join("%g,%g" % q.T((n, -cfse(n, low))) for n in range(11)) + f'" fill="none" stroke="{c}" stroke-width="2"{da}/>')
        for n in range(11): q.dot((n, -cfse(n, low)), color=c, r=3.4)
    q.text((8.1, 1.95), "low spin", size=14, color=RED); q.text((7.3, .3), "high spin", size=14, color=BLUE); return q.svg()
HYD = dict(Mn=-1862, Fe=-1998, Co=-2079, Ni=-2121, Cu=-2121, Zn=-2059)
@fig
def hump():
    q = frame("hump", (4.6, 10.6), (1800, 2200), 72, .55, "number of d electrons", "− hydration enthalpy / kJ mol$^{−1}$", range(5, 11), range(1800, 2201, 100)); K = list(HYD); L = lambda n: 1862 + (n - 5) * (2059 - 1862) / 5
    q.seg((5, L(5)), (10, L(10)), color=GREY, w=1.6, dash="6 5"); q.items.append('<path d="M' + " L".join("%g,%g" % q.T((5 + k, -HYD[s])) for k, s in enumerate(K)) + f'" fill="none" stroke="{RED}" stroke-width="2.2"/>')
    for k, s in enumerate(K): q.dot((5 + k, -HYD[s]), color=RED, r=4); q.text((5 + k, -HYD[s]), ce(s + "^2+"), at="n" if k else "s", size=14); q.seg((5 + k, L(5 + k)), (5 + k, -HYD[s]), color=BLUE, w=1, dash="3 3")
    return q.svg()


# ------------------------------------------------------------------ colour
@fig
def ti():
    p = Pic("ti", 540, 200)
    for x, t, e, s in ((100, [1, 0, 0], [0, 0], "ground state $t_{2g}^{1}$"), (400, [0, 0, 0], [1, 0], "excited state $e_g^{1}$")): level(p, x, 60, 3, up=t); level(p, x, 140, 2, up=e); p.text((x, 24), s, size=14)
    p.arrow((190, 100), (305, 100)); p.text((247, 104), "takes in 498 nm", at="n", size=14, gap=3); p.text((247, 97), "(blue-green)", at="s", size=13, color=GREEN, gap=3); p.arrow((490, 60), (490, 140), both=True, w=1.4); p.text((494, 100), "$Δ_o$", at="e", size=16); return p.svg()
WHEEL = [("red", "#e53935"), ("orange", "#fb8c00"), ("yellow", "#fdd835"), ("green", "#43a047"), ("blue", "#1e88e5"), ("violet", "#8e24aa")]
@fig
def wheel():
    p = Pic("wheel", 280, 230); c = (140, 115)
    for k, (n, col) in enumerate(WHEEL):
        a = 90 - 60 * k; p.poly([c] + [at(c, a + t, 72) for t in range(-30, 31, 6)], fill=col, color="#fff", lw=1.5); p.text(at(c, a, 74), n, at="n" if k == 0 else "s" if k == 3 else "e" if k < 3 else "w", size=14, gap=4)
    p.arrow(at(c, 270, 50), at(c, 90, 50), both=True, color="#fff", w=2.4); return p.svg()
@fig
def nien():
    p = Pic("nien", 640, 120)
    for k, (s, col, w) in enumerate((("[" + ce("Ni(H2O)6") + "]$^{2+}$", "#66bb6a", "green"), ("[" + ce("Ni(en)(H2O)4") + "]$^{2+}$", "#90caf9", "pale blue"), ("[" + ce("Ni(en)2(H2O)2") + "]$^{2+}$", "#7986cb", "blue-purple"), ("[" + ce("Ni(en)3") + "]$^{2+}$", "#9c5fc4", "violet"))):
        x = 10 + 160 * k; p.rect(x + 25, 45, 90, 42, fill=col, lw=1.2); p.text((x + 70, 88), s, at="n", size=13, gap=3); p.text((x + 70, 42), w, at="s", size=13, gap=3)
        if k: p.arrow((x - 32, 66), (x + 14, 66), w=1.8); p.text((x - 10, 68), "+ en", at="n", size=13, gap=2)
    return p.svg()


# ------------------------------------------------------------------ carbonyls
@fig
def carbonyls():
    a = cell("a", "Ni", ["CO"] * 4, shape="tet", tilt=8); b = Pic("b", 196, 178); cplx(b, (98, 89), "Fe", ["CO"] * 5, view=[(0, 1, 0), (0, -1, 0), az(185), az(65), az(305)]); c = cell("c", "Cr", ["CO"] * 6); return panels([a, b, c], cols=3, captions=["[" + ce("Ni(CO)4") + "]", "[" + ce("Fe(CO)5") + "]", "[" + ce("Cr(CO)6") + "]"])
@fig
def dimers():
    a = Pic("a", 290, 190); A, B = (95, 95), (195, 95); a.seg((109, 95), (181, 95), w=2.4, color=RED); n = 0
    for c, s in ((A, -1), (B, 1)):
        for e, at_ in (((c[0], 150), "n"), ((c[0], 40), "s"), ((c[0] + s * 46, 95), "w" if s < 0 else "e"), ((c[0] - 22, 128 if s < 0 else 62), None), ((c[0] + 22, 62 if s < 0 else 128), None)):
            if at_: a.seg(c, e, w=2); a.text(e, "CO" if s > 0 or at_ != "w" else "OC", at=at_, size=14, gap=2)
            else:
                f = (e[0] + (8 if e[0] > c[0] else -8), e[1] + (12 if e[1] > 95 else -12)); a.seg(c, e, w=2); a.text(f, "CO" if e[0] > c[0] else "OC", size=13)
            n += 1
    assert n == 10
    for c in (A, B): a.circle(c, 14, fill="#ffe0b2", w=1.2); a.text(c, "Mn", size=13, bold=True)
    b = Pic("b", 290, 190); A, B = (95, 95), (195, 95); b.seg(A, B, w=2.4, color=RED); n = 0
    for y, o in ((138, 166), (52, 24)): b.seg(A, (145, y), w=2); b.seg(B, (145, y), w=2); b.seg((142, y), (142, o), w=1.8); b.seg((148, y), (148, o), w=1.8); b.circle((145, y), 9, fill="#fff", color="#fff"); b.text((145, y), "C", size=15); b.circle((145, o), 9, fill="#fff", color="#fff"); b.text((145, o), "O", size=15); n += 1
    for c, s in ((A, -1), (B, 1)):
        for dx, dy in ((46, 0), (24, 44), (24, -44)): e = (c[0] + s * dx, c[1] + dy); b.seg(c, e, w=2); b.text(e, "CO" if s > 0 else "OC", at="w" if s < 0 else "e", size=14, gap=2); n += 1
    assert n == 8
    for c in (A, B): b.circle(c, 14, fill="#ffe0b2", w=1.2); b.text(c, "Co", size=13, bold=True)
    return panels([a, b], cols=2, captions=["[" + ce("Mn2(CO)10") + "]", "[" + ce("Co2(CO)8") + "]"])
def lobe(p, c, a, R, fill, wide=26): p.poly([at(c, a + t, R * max(0, math.cos(math.radians(90 * t / wide))) ** .6) for t in range(-wide, wide + 1, 2)], fill=fill, color=INK, lw=1.2)
@fig
def synergic():
    p = Pic("synergic", 560, 210); M, C, O = (150, 105), (330, 105), (430, 105)
    lobe(p, M, 0, 62, "#fff"); lobe(p, C, 180, 74, "#90caf9")
    for s in (1, -1): lobe(p, M, 38 * s, 80, "#ffcc80", 20); lobe(p, M, 180 - 38 * s, 80, "#ffcc80", 20); lobe(p, C, 180 - 48 * s, 70, "#fff", 20); lobe(p, O, 48 * s, 48, "#fff", 20)
    for y in (100, 105, 110): p.seg((342, y), (418, y), w=1.8)
    for c, s, f in ((M, "M", "#ffe0b2"), (C, "C", "#fff"), (O, "O", "#fff")): p.circle(c, 13, fill=f, w=1.2); p.text(c, s, size=15, bold=True)
    p.arrow((272, 105), (196, 105), color=BLUE, w=2.6); p.text((236, 60), "σ: lone pair of C to the metal", at="s", size=14, color=BLUE, gap=42); p.arrow((226, 166), (280, 166), color=RED, w=2.6); p.text((253, 172), "π: filled d orbital to the empty π* of CO", at="n", size=14, color=RED, gap=4); return p.svg()


# ------------------------------------------------------------------ tests
@fig
def t_iso():
    F = [("P", ["Cl", "", "Cl", "", "", ""], R_CIS), ("Q", ["", "", "Cl", "Cl", "", ""], R_TR), ("R", [""] * 6, R_TRIS), ("S", ["NH3", "", "Cl", "Cl", "NH3", ""], [(1, 5)])]; ans = []
    for n, l, r in F: ans.append(chiral((tuple(x or "N" for x in l), tuple(r))))
    assert ans == [True, False, True, False]; return panels([cell(n, "Co", l, r, w=184) for n, l, r in F], cols=4, gap=2, captions=[f[0] for f in F])
@fig
def t_abs():
    q = frame("t_abs", (380, 760), (0, 1.15), 1.35, 170, "wavelength / nm", "absorption", range(400, 751, 50), ())
    for m, c, s in ((450, BLUE, "X"), (600, RED, "Y")): q.curve(lambda x: math.exp(-((x - m) / 42) ** 2), color=c, w=2.4); q.text((m, 1), s, at="n", size=15, color=c, bold=True)
    return q.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
    if "-v" in sys.argv:
        for k, v in COUNTS.items(): print(k, v)
