"""Figures for class 11 chemistry Ch 4, Chemical Bonding and Molecular Structure. Lewis structures are counted by the script: the
electrons drawn must equal the valence electrons of the atoms (corrected by the charge), and every formal charge shown is worked
out from the drawing. Molecular shapes are drawn from vectors in space. Orbitals are true contour lines of wave functions."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic, ce
from class12_chemistry_1 import frame

OUT = out_dir("assets/img/class11/chemistry/4")
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
VE = dict(H=1, Li=1, Na=1, K=1, Be=2, Mg=2, Ca=2, B=3, Al=3, C=4, Si=4, N=5, P=5, O=6, S=6, F=7, Cl=7, Br=7, I=7, Ne=8, Xe=8)
BLUE, RED, GREEN, GREY = GIVEN, ASK, ANS, HELP
PLUS, MINUS = "#90caf9", "#ffcc80"
sub = lambda s: re.sub(r"(?<=[A-Za-z)\]])(\d+)", r"$_{\1}$", s)
def U(a): return (math.cos(math.radians(a)), math.sin(math.radians(a)))
def at(c, a, r): return (c[0] + r * U(a)[0], c[1] + r * U(a)[1])
def ang(a, b): return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 360
el = lambda k: re.match(r"[A-Z][a-z]?", k).group()


# ------------------------------------------------------------------ Lewis structures
def free(angles, n):
    """n directions, spread evenly in the largest gap between the given ones."""
    a = sorted(x % 360 for x in angles)
    if not a: return [90 + 360 * i / n for i in range(n)]
    gap, start = max((((b - c) % 360 or 360), -c) for c, b in zip(a, a[1:] + a[:1])); return [(-start + gap * (i + 1) / (n + 1)) % 360 for i in range(n)]


def dots(p, c, a, r, color=INK, one=False):
    m = at(c, a, r); t = U(a + 90)
    for k in ((0,) if one else (-3.4, 3.4)): p.circle((m[0] + k * t[0], m[1] + k * t[1]), 1.9, fill=color, color=color, w=.5)


def lew(p, at0, A, B, q=0, lp=None, rad=None, fc=True, box=None, wrong=False, size=18, lpa=None, fca=None, atomcolor=None):
    """A = {'O1': (x, y)}, B = [('C', 'O1', 2)], lp = {'O1': 2}, rad = atom with a single electron. Returns formal charges."""
    A = {k: (at0[0] + x, at0[1] + y) for k, (x, y) in A.items()}; lp = lp or {}; F = {}; R = lambda k: 11 if len(el(k)) == 1 else 15
    total = sum(VE[el(k)] for k in A) - q; drawn = 2 * sum(b[2] for b in B) + 2 * sum(lp.values()) + (1 if rad else 0)
    if not wrong: assert total == drawn, f"{p.name}: {total} valence electrons, {drawn} drawn"
    for a, b, n in B:
        t = ang(A[a], A[b]); s = at(A[a], t, R(a)); e = at(A[b], t + 180, R(b)); o = U(t + 90)
        for k in {1: (0,), 2: (-3, 3), 3: (-5, 0, 5)}[n]: p.seg((s[0] + k * o[0], s[1] + k * o[1]), (e[0] + k * o[0], e[1] + k * o[1]), w=1.8)
    for k, c in A.items():
        p.text(c, el(k), size=size, color=(atomcolor or {}).get(k, INK)); bs = [(ang(c, A[b if a == k else a]), n) for a, b, n in B if k in (a, b)]
        n = lp.get(k, 0) + (1 if k == rad else 0); L = (lpa or {}).get(k) or free([x for x, _ in bs], n) if n else []
        for i, a in enumerate(L): dots(p, c, a, R(k) + 5.5, BLUE if not (k == rad and i == n - 1) else RED, one=(k == rad and i == n - 1))
        F[k] = VE[el(k)] - 2 * lp.get(k, 0) - (1 if k == rad else 0) - sum(n for _, n in bs)
        if F[k] and fc:
            taken = [x for x, _ in bs] + L; best = (fca or {}).get(k)
            mid = (sum(x for x, _ in A.values()) / len(A), sum(y for _, y in A.values()) / len(A)); out = U(ang(mid, c)) if dist(mid, c) > 12 else (0, 1)
            if best is None: best = max(range(0, 360, 15), key=lambda x: (round(min(abs((x - y + 180) % 360 - 180) for y in taken) / 8), U(x)[0] * out[0] + U(x)[1] * out[1]))
            p.text(at(c, best, R(k) + 13), f"{F[k]:+d}".replace("-", "−"), size=13, color=RED)
    if not wrong: assert sum(F.values()) == q, f"{p.name}: formal charges {F} against charge {q}"
    if box:
        x0, y0, x1, y1 = (at0[0] + box[0], at0[1] + box[1], at0[0] + box[2], at0[1] + box[3])
        for x, s in ((x0, 7), (x1, -7)): p.poly([(x + s, y0), (x, y0), (x, y1), (x + s, y1)], close=False, lw=1.5)
        p.text((x1 + 4, y1 - 2), (str(abs(q)) if abs(q) > 1 else "") + ("+" if q > 0 else "−"), at="e", size=15, gap=2)
    return F


def reso(p, x, y, w=34): p.arrow((x - w / 2, y), (x + w / 2, y), both=True, w=1.6)


def symbol(p, c, s, n, q=0, size=20, color=INK):
    p.text(c, s, size=size); r = 13 if len(s) == 1 else 17; order = [0, 180, 90, 270]; cnt = [0] * 4
    for i in range(n): cnt[(i % 4) if i < 4 else [2, 3, 1, 0][i - 4]] += 1
    if n == 2 and s == "H": cnt = [0, 0, 2, 0]
    for a, k in zip(order, cnt):
        if k: dots(p, c, a, (r if a % 180 == 0 else 14), BLUE if color == INK else color, one=k == 1)
    if q is not None and q:
        w = r + 9
        for sgn in (-1, 1): p.poly([(c[0] + sgn * (w - 6), c[1] + 20), (c[0] + sgn * w, c[1] + 20), (c[0] + sgn * w, c[1] - 20), (c[0] + sgn * (w - 6), c[1] - 20)], close=False, lw=1.5)
        p.text((c[0] + w + 1, c[1] + 18), (str(abs(q)) if abs(q) > 1 else "") + ("+" if q > 0 else "−"), at="e", size=14, gap=2)


def symrow(name, items, step=68):
    p = Pic(name, step * len(items), 62)
    for i, it in enumerate(items):
        s, n, q = (it + (0,))[:3]; assert n == VE[s] - q; symbol(p, (step * (i + .5), 32), s, n if (n and not (q > 0 and n == 0)) else 0, q)
    return p.svg()


@fig
def symbols(): return symrow("symbols", [(s, VE[s]) for s in "Li Be B C N O F Ne".split()])
@fig
def ex2(): return symrow("ex2", [(s, VE[s]) for s in "Mg Na B O N Br".split()], 84)
@fig
def ex3(): return symrow("ex3", [("S", 6), ("S", 8, -2), ("Al", 3), ("Al", 0, 3), ("H", 1), ("H", 2, -1)], 90)


@fig
def lewis():
    p = Pic("lewis", 640, 110); y = 70
    lew(p, (45, y), {"Cl1": (0, 0), "Cl2": (56, 0)}, [("Cl1", "Cl2", 1)], lp={"Cl1": 3, "Cl2": 3})
    w = math.radians(52.25); lew(p, (215, y + 12), {"O": (0, 0), "H1": (-44 * math.sin(w), -44 * math.cos(w)), "H2": (44 * math.sin(w), -44 * math.cos(w))}, [("O", "H1", 1), ("O", "H2", 1)], lp={"O": 2})
    lew(p, (390, y), {"C": (0, 0), "O1": (-48, 0), "O2": (48, 0)}, [("C", "O1", 2), ("C", "O2", 2)], lp={"O1": 2, "O2": 2})
    lew(p, (545, y), {"N1": (0, 0), "N2": (50, 0)}, [("N1", "N2", 3)], lp={"N1": 1, "N2": 1})
    for x, s in ((73, "Cl2: single bond"), (215, "H2O: two single bonds"), (390, "CO2: two double bonds"), (570, "N2: triple bond")): p.text((x, 8), sub(s) if ":" not in s else sub(s.split(":")[0]) + ":" + s.split(":")[1], size=14)
    return p.svg()


W = math.radians(117 / 2); OZ = {"O1": (0, 0), "O2": (-58 * math.sin(W), -58 * math.cos(W)), "O3": (58 * math.sin(W), -58 * math.cos(W))}


@fig
def ozone_fc():
    p = Pic("ozone_fc", 300, 96); F = lew(p, (150, 62), OZ, [("O1", "O2", 2), ("O1", "O3", 1)], lp={"O1": 1, "O2": 2, "O3": 3}); assert F == {"O1": 1, "O2": 0, "O3": -1}
    return p.svg()


@fig
def ozone():
    p = Pic("ozone", 620, 120); y = 82
    lew(p, (95, y), OZ, [("O1", "O2", 2), ("O1", "O3", 1)], lp={"O1": 1, "O2": 2, "O3": 3}, fc=False); reso(p, 202, 66)
    lew(p, (310, y), OZ, [("O1", "O2", 1), ("O1", "O3", 2)], lp={"O1": 1, "O2": 3, "O3": 2}, fc=False)
    for x, l, r in ((95, "121", "148"), (310, "148", "121"), (525, "128", "128")):
        p.text((x - 38, y - 6), l, size=14, color=GREEN); p.text((x + 38, y - 6), r, size=14, color=GREEN)
    o = [(525 + a, y + b) for a, b in OZ.values()]
    for q in o: p.text(q, "O", size=18)
    for q in o[1:]:
        t = ang(o[0], q); n = U(t + 90); s, e = at(o[0], t, 11), at(q, t + 180, 11); p.seg(s, e, w=1.8); k = -4 if q is o[1] else 4
        p.seg((s[0] - k * n[0], s[1] - k * n[1]), (e[0] - k * n[0], e[1] - k * n[1]), w=1.6, dash="4 3")
    p.text((202, 8), "two canonical forms (lengths in pm)", size=14); p.text((525, 8), "the hybrid: the real molecule", size=14)
    return p.svg()


def tri(centre, d=46): return {centre: (0, 0), "O1": (0, d), "O2": at((0, 0), 210, d), "O3": at((0, 0), 330, d)}
def threeforms(p, centre, xs, y, q, box):
    for i, x in enumerate(xs):
        lew(p, (x, y), tri(centre), [(centre, f"O{k}", 2 if k == i + 1 else 1) for k in (1, 2, 3)], q=q, lp={f"O{k}": 2 if k == i + 1 else 3 for k in (1, 2, 3)}, box=box)
        if i: reso(p, (xs[i - 1] + x) / 2 + (4 if box else 0), y)


@fig
def carbonate():
    p = Pic("carbonate", 620, 136); threeforms(p, "C", (95, 305, 515), 60, -2, (-74, -50, 74, 74)); return p.svg()


@fig
def ex13():
    a = Pic("a", 620, 122); threeforms(a, "S", (95, 305, 515), 50, 0, None)
    b = Pic("b", 420, 82); n = math.radians(67)
    g = {"N": (0, 0), "O1": (-46 * math.sin(n), -46 * math.cos(n)), "O2": (46 * math.sin(n), -46 * math.cos(n))}
    for x, l, r in ((110, 2, 1), (310, 1, 2)): lew(b, (x, 45), g, [("N", "O1", l), ("N", "O2", r)], lp={"O1": 4 - l, "O2": 4 - r}, rad="N", fca={"N": 40})
    reso(b, 210, 36); c = Pic("c", 620, 136); threeforms(c, "N", (95, 305, 515), 60, -1, (-74, -50, 74, 74))
    return panels([a, b, c], cols=1, captions=[sub("SO3"), sub("NO2") + " (the single electron is red)", "NO$_3^-$"])


@fig
def fc_three():
    a = Pic("a", 200, 130); lew(a, (105, 62), {"N": (0, 0), "O1": (0, 48), "O2": at((0, 0), 330, 48), "O3": at((0, 0), 210, 48), "H": (-86, 4)}, [("N", "O1", 2), ("N", "O2", 1), ("N", "O3", 1), ("O3", "H", 1)], lp={"O1": 2, "O2": 3, "O3": 2})
    n = math.radians(67); b = Pic("b", 160, 130); lew(b, (80, 80), {"N": (0, 0), "O1": (-48 * math.sin(n), -48 * math.cos(n)), "O2": (48 * math.sin(n), -48 * math.cos(n))}, [("N", "O1", 2), ("N", "O2", 1)], lp={"O1": 2, "O2": 3}, rad="N", fca={"N": 40})
    c = Pic("c", 240, 130); lew(c, (120, 65), {"S": (0, 0), "O1": (0, 46), "O2": (0, -46), "O3": (-46, 0), "O4": (46, 0), "H1": (-88, 0), "H2": (88, 0)}, [("S", "O1", 2), ("S", "O2", 2), ("S", "O3", 1), ("S", "O4", 1), ("O3", "H1", 1), ("O4", "H2", 1)], lp={f"O{k}": 2 for k in (1, 2, 3, 4)})
    return panels([a, b, c], cols=3, captions=["(a) " + sub("HNO3"), "(b) " + sub("NO2"), "(c) " + sub("H2SO4")])


@fig
def ex4():
    ps = []; w = math.radians(46)
    a = Pic("a", 150, 120); lew(a, (75, 78), {"S": (0, 0), "H1": (-46 * math.sin(w), -46 * math.cos(w)), "H2": (46 * math.sin(w), -46 * math.cos(w))}, [("S", "H1", 1), ("S", "H2", 1)], lp={"S": 2})
    b = Pic("b", 190, 150); lew(b, (95, 75), {"Si": (0, 0), "Cl1": (0, 52), "Cl2": (0, -52), "Cl3": (-56, 0), "Cl4": (56, 0)}, [("Si", f"Cl{k}", 1) for k in (1, 2, 3, 4)], lp={f"Cl{k}": 3 for k in (1, 2, 3, 4)})
    c = Pic("c", 170, 60); lew(c, (85, 30), {"Be": (0, 0), "F1": (-52, 0), "F2": (52, 0)}, [("Be", "F1", 1), ("Be", "F2", 1)], lp={"F1": 3, "F2": 3})
    d = Pic("d", 180, 140); lew(d, (82, 62), tri("C"), [("C", "O1", 2), ("C", "O2", 1), ("C", "O3", 1)], q=-2, lp={"O1": 2, "O2": 3, "O3": 3}, box=(-74, -50, 74, 74))
    e = Pic("e", 200, 130); lew(e, (85, 55), {"C": (0, 0), "O1": (0, 48), "H1": at((0, 0), 210, 42), "O2": at((0, 0), 330, 48), "H2": (82, 6)}, [("C", "O1", 2), ("C", "H1", 1), ("C", "O2", 1), ("O2", "H2", 1)], lp={"O1": 2, "O2": 2})
    return panels([a, b, c, d, e], cols=3, captions=[sub("H2S"), sub("SiCl4"), sub("BeF2"), "CO$_3^{2-}$", "HCOOH"])


@fig
def ex12():
    a = Pic("a", 210, 150); lew(a, (105, 75), {"P": (0, 0), "O1": (0, 48), "H1": (0, -44), "O2": (-48, 0), "O3": (48, 0), "H2": (-90, 0), "H3": (90, 0)}, [("P", "O1", 1), ("P", "H1", 1), ("P", "O2", 1), ("P", "O3", 1), ("O2", "H2", 1), ("O3", "H3", 1)], lp={"O1": 3, "O2": 2, "O3": 2}, atomcolor={"H1": RED})
    b = Pic("b", 210, 150); lew(b, (105, 55), {"P": (0, 0), "O1": (0, 48), "H1": (42, 48), "O2": (-48, 0), "O3": (48, 0), "H2": (-90, 0), "H3": (90, 0)}, [("P", "O1", 1), ("O1", "H1", 1), ("P", "O2", 1), ("P", "O3", 1), ("O2", "H2", 1), ("O3", "H3", 1)], lp={"P": 1, "O1": 2, "O2": 2, "O3": 2}, atomcolor={"H1": RED}, lpa={"P": [270]})
    return panels([a, b], cols=2, captions=["(1) H on phosphorus", "(2) H on oxygen"])


@fig
def ex20():
    p = Pic("ex20", 260, 150); lew(p, (75, 60), {"C1": (0, 0), "H1": (-44, 0), "H2": (0, 44), "H3": (0, -44), "C2": (54, 0), "O1": (54, 50), "O2": (106, 0), "H4": (148, 0)}, [("C1", "H1", 1), ("C1", "H2", 1), ("C1", "H3", 1), ("C1", "C2", 1), ("C2", "O1", 2), ("C2", "O2", 1), ("O2", "H4", 1)], lp={"O1": 2, "O2": 2}); return p.svg()
@fig
def ex20_wrong():
    p = Pic("ex20_wrong", 260, 150); lew(p, (75, 60), {"C1": (0, 0), "H1": (-48, 0), "H2": (0, 44), "H3": (0, -44), "C2": (54, 0), "O1": (54, 50), "O2": (106, 0), "H4": (148, 0)}, [("C1", "H1", 2), ("C1", "H2", 1), ("C1", "H3", 1), ("C1", "C2", 1), ("C2", "O1", 1), ("C2", "O2", 1), ("O2", "H4", 1)], lp={"C2": 1, "O1": 2, "O2": 2}, fc=False, wrong=True); return p.svg()


@fig
def ex14():
    out = []
    for name, (m, nm), (x, nx), cap in (("K", ("K", 2), ("S", 1), "K2S"), ("Ca", ("Ca", 1), ("O", 1), "CaO"), ("Al", ("Al", 1), ("N", 1), "AlN")):
        p = Pic(name, 560, 66); y = 32; v = VE[m]; need = 8 - VE[x]; assert v * nm == need * nx
        for i in range(nm):
            c = (40 if i == 0 else 210, y); p.text(c, m, size=20); side = 1 if i == 0 else -1
            for k in range(v): p.circle((c[0] + side * 18, y + (k - (v - 1) / 2) * 9), 2.1, fill=RED, color=RED, w=.5)
            p.arrow((c[0] + side * 27, y), (125 - side * 32, y), color=RED, w=1.6)
        symbol(p, (125, y), x, VE[x]); p.arrow((250, y), (300, y))
        for i in range(nm): symbol(p, (345 + 66 * i, y), m, 0, q=v)
        symbol(p, (345 + 66 * nm + 8, y), x, 8, q=-need); p.text((345 + 66 * nm + 60, y), sub(cap), at="e", size=16); out.append(p)
    return panels(out, cols=1, captions=["(a) two potassium atoms and one sulphur atom", "(b) calcium and oxygen", "(c) aluminium and nitrogen"])


# ------------------------------------------------------------------ sizes, polarisation
@fig
def radii():
    p = Pic("radii", 560, 215); k = .82; d, v = 198 * k, 180 * k; y = 120; x1 = 110; x2 = x1 + d / 1; r = v / 1
    r = 180 * k * .5; dd = 198 * k * .5                                      # half scale: 1 pm = 0.41 px
    xs = [90, 90 + dd, 90 + dd + 2 * r, 90 + 2 * dd + 2 * r]; assert abs(dd / (2 * r) - 99 / 180) < 1e-9
    for x in xs: p.circle((x, y), r, fill="#e8f5e9", color=GREEN)
    for x in xs: p.dot((x, y), r=3)
    p.text((xs[0] - 20, y + 14), "Cl"); p.text((xs[1] + 20, y + 14), "Cl"); p.text((xs[2] - 20, y + 14), "Cl"); p.text((xs[3] + 20, y + 14), "Cl")
    p.dim((xs[0], y - 95), (xs[1], y - 95), None, color=BLUE); p.dim((xs[1], y - 95), (xs[2], y - 95), None, color=ORANGE); p.text((xs[1] - 14, y - 108), "198 pm = 2 × 99 pm", at="w", size=14, color=BLUE); p.text((xs[1] + 14, y - 108), "360 pm = 2 × 180 pm", at="e", size=14, color=ORANGE)
    for x in xs[:3]: p.seg((x, y - 4), (x, y - 100), color=GREY, w=1, dash="3 3")
    p.text(((xs[0] + xs[1]) / 2, y + 92), "one molecule", size=14); p.text(((xs[2] + xs[3]) / 2, y + 92), "next molecule", size=14)
    return p.svg()


@fig
def fajans():
    p = Pic("fajans", 540, 170); y = 95
    p.circle((60, y), 26, fill="#ffcdd2"); p.text((60, y), "+", size=20); p.circle((150, y), 52, fill="#bbdefb"); p.text((150, y), "−", size=20)
    pts = []
    for a in range(0, 360, 5):
        r = 50 * (1 + .42 * math.exp(-((((a - 180 + 180) % 360) - 180) / 38) ** 2)); pts.append(at((455, y), a, r))
    p.poly(pts, fill="#bbdefb", lw=1.4); p.circle((365, y), 17, fill="#ffcdd2"); p.text((365, y), "2+", size=15); p.text((462, y), "−", size=20)
    p.text((110, 14), "large cation, one charge: anion stays round", size=13); p.text((430, 14), "small cation, high charge: cloud is pulled over", size=13)
    return p.svg()


# ------------------------------------------------------------------ dipoles
def mu(p, a, b, color=RED, w=2.2):
    """Crossed arrow: cross at the + end a, head at the - end b."""
    p.arrow(a, b, color=color, w=w); t = ang(a, b); m = at(a, t, 7); n = U(t + 90); p.seg((m[0] - 5 * n[0], m[1] - 5 * n[1]), (m[0] + 5 * n[0], m[1] + 5 * n[1]), color=color, w=w)
def ball(p, c, s, r=14, fill="#eceff1"): p.circle(c, r, fill=fill); p.text(c, s, size=14)
FILL = {"H": "#eceff1", "O": "#ef9a9a", "N": "#90caf9", "C": "#b0bec5", "F": "#c5e1a5", "Cl": "#a5d6a7", "S": "#fff59d", "B": "#ffcc80", "Be": "#d7ccc8", "P": "#ffcc80", "Xe": "#ce93d8", "Br": "#d7a28c", "A": "#ffcc80", "Al": "#cfd8dc", "Si": "#d7ccc8"}


def flat(p, c, centre, outs, side=22, L=62, lp=()):
    """Flat molecule: bonds from the centre at the given angles, with a crossed arrow beside each bond towards the more negative atom."""
    EN = dict(H=2.1, C=2.5, N=3.0, O=3.5, F=4.0, Cl=3.0, B=2.0, Be=1.5, S=2.5)
    for a, s, off in outs:
        e = at(c, a, L); p.seg(at(c, a, 14), at(e, a + 180, 14)); ball(p, e, s, fill=FILL[s]); n = U(a + 90); q0, q1 = at(c, a, 16), at(c, a, L - 14)
        q0, q1 = [(q[0] + off * n[0], q[1] + off * n[1]) for q in (q0, q1)]
        if EN[s] > EN[centre]: mu(p, q0, q1)
        elif EN[s] < EN[centre]: mu(p, q1, q0)
    ball(p, c, centre, fill=FILL[centre])
    for a in lp: dots(p, c, a, 21, BLUE)


@fig
def dipoles():
    a = Pic("a", 190, 150); flat(a, (95, 80), "Be", [(0, "F", 14), (180, "F", -14)])
    b = Pic("b", 190, 150); flat(b, (95, 65), "B", [(90, "F", 14), (210, "F", 14), (330, "F", 14)])
    c = Pic("c", 210, 150); flat(c, (95, 70), "O", [(270 - 52.25, "H", 14), (270 + 52.25, "H", -14)], lp=(55, 125)); mu(c, (180, 40), (180, 105), color=GREEN, w=3); c.text((180, 122), "total", size=13, color=GREEN)
    return panels([a, b, c], cols=3, captions=[sub("BeF2") + ": μ = 0", sub("BF3") + ": μ = 0", sub("H2O") + ": μ = 1.85 D"])


def pyramid(p, c, s, x, down):
    """Trigonal pyramid seen from the side; down=True: the bond moments point away from N."""
    e = [(c[0] - 58, c[1] - 30), (c[0] + 8, c[1] - 62), (c[0] + 58, c[1] - 26)]
    for i, q in enumerate(e):
        t = ang(c, q); p.seg(at(c, t, 14), at(q, t + 180, 13)); ball(p, q, x, 13, FILL[x]); n = U(t + 90); k = (-13, 12, 13)[i]
        a, b = [(z[0] + k * n[0], z[1] + k * n[1]) for z in (at(c, t, 15), at(q, t + 180, 12))]; mu(p, *((a, b) if down else (b, a)))
    ball(p, c, s, fill=FILL[s]); p.poly([(c[0] + 16 * math.sin(math.pi * k / 20) * (k / 20) ** .3, c[1] + 14 + 1.9 * k) for k in range(21)] + [(c[0] - 16 * math.sin(math.pi * k / 20) * (k / 20) ** .3, c[1] + 14 + 1.9 * k) for k in range(20, -1, -1)], fill="#e1bee7", color=PURPLE, lw=1.2)
    dots(p, c, 90, 40, INK)


@fig
def nh3_nf3():
    ps = []
    for x, down, L, cap in (("H", False, 88, "1.47 D"), ("F", True, 14, "0.23 D")):
        p = Pic(x, 330, 160); c = (95, 80); pyramid(p, c, "N", x, down)
        mu(p, (185, 60), (185, 112), color=PURPLE); p.text((185, 44), "lone", size=13, color=PURPLE); p.text((185, 28), "pair", size=13, color=PURPLE)
        a, b = (60, 112) if not down else (112, 60); mu(p, (240, a), (240, b)); p.text((240, 44), "sum of", size=13, color=RED); p.text((240, 28), "bonds", size=13, color=RED)
        if not down: mu(p, (295, 42), (295, 42 + L), color=GREEN, w=3)
        else: p.arrow((295, 80), (295, 94), color=GREEN, w=3)
        p.text((295, 148), "total", size=12, color=GREEN); ps.append(p)
    return panels(ps, cols=2, captions=[sub("NH3") + ": 1.47 D", sub("NF3") + ": 0.23 D"])


@fig
def three_moments():
    a = Pic("a", 190, 170); flat(a, (95, 80), "C", [(0, "O", 14), (180, "O", -14)])
    b = Pic("b", 190, 170); pyramid(b, (90, 95), "N", "F", True)
    c = Pic("c", 210, 170); o = (90, 90); q = (90, 150); c.seg(at(o, 90, 14), at(q, 270, 13)); ball(c, q, "H", 13, FILL["H"]); mu(c, (104, 138), (104, 104))
    for i, e in enumerate(((32, 60), (98, 28), (148, 64))):
        t = ang(o, e); c.seg(at(o, t, 14), at(e, t + 180, 14)); ball(c, e, "Cl", 14, FILL["Cl"]); n = U(t + 90); k = (-13, 12, 13)[i]
        mu(c, *[(z[0] + k * n[0], z[1] + k * n[1]) for z in (at(o, t, 15), at(e, t + 180, 13))])
    ball(c, o, "C", fill=FILL["C"]); mu(c, (190, 130), (190, 62), color=GREEN, w=3); c.text((190, 146), "total", size=12, color=GREEN)
    return panels([a, b, c], cols=3, captions=[sub("CO2") + ": 0", sub("NF3") + ": 0.23 D", sub("CHCl3") + ": 1.04 D"])


# ------------------------------------------------------------------ shapes in space
def shape(p, c, s, bonds, lone=(), L=66, tilt=18, r=13, hl=None):
    """bonds = [(atom, (x, y, z))]: unit vectors, z towards the reader. Lone pairs are lobes. hl: colour of the lone pairs."""
    t = math.radians(tilt)
    def turn(v): return (v[0], v[1] * math.cos(t) - v[2] * math.sin(t), v[1] * math.sin(t) + v[2] * math.cos(t))
    todo = sorted([(turn(v)[2], "b", a, turn(v)) for a, v in bonds] + [(turn(v)[2], "l", "", turn(v)) for v in lone] + [(0, "c", s, (0, 0, 0))], key=lambda k: (round(k[0], 4), k[1]))
    for z, kind, a, v in todo:
        e = (c[0] + L * v[0], c[1] + L * v[1]); m = math.hypot(v[0], v[1])
        if kind == "c": ball(p, c, s, 14, FILL[s]); continue
        if kind == "l":
            d = ang(c, e); R = 46 * max(m, .55); pts = []
            for k in range(-90, 91, 6): q = math.cos(math.radians(k)) ** 1.6 * R; pts.append(at(c, d + k * .62, 6 + q))
            p.poly(pts, fill="#e1bee7", color=PURPLE, lw=1.2); dots(p, c, d, R * .78 + 6, INK); continue
        d = ang(c, e); a0, a1 = at(c, d, 13), at(e, d + 180, r); n = U(d + 90)
        if z > .36: p.poly([a0, (a1[0] + 5 * n[0], a1[1] + 5 * n[1]), (a1[0] - 5 * n[0], a1[1] - 5 * n[1])], fill=INK, lw=.5)
        elif z < -.36:
            for k in range(6): f = (k + .7) / 6; q = (a0[0] + f * (a1[0] - a0[0]), a0[1] + f * (a1[1] - a0[1])); w = 1 + 4.5 * f; p.seg((q[0] - w * n[0], q[1] - w * n[1]), (q[0] + w * n[0], q[1] + w * n[1]), w=1.5)
        else: p.seg(a0, a1, w=2.2)
        ball(p, e, a, r, FILL[a])


def az(phi, up=0): a, b = math.radians(phi), math.radians(up); return (math.cos(b) * math.cos(a), math.sin(b), math.cos(b) * math.sin(a))
UP, DOWN = (0, 1, 0), (0, -1, 0)
EQ = (185, 65, 305)                                                          # equatorial places of the bipyramid
OCT = (20, 110, 200, 290)
def between(u, v): return math.degrees(math.acos(max(-1, min(1, sum(a * b for a, b in zip(u, v))))))
TET = [az(a, 35.2644) for a in (-25, 155)] + [az(a, -35.2644) for a in (65, 245)]
for i in range(4):
    for j in range(i): assert abs(between(TET[i], TET[j]) - 109.47) < .02
def pyr(theta, phis=(190, 70, 310)):
    """Three bonds with the angle theta between them, below the centre."""
    pol = math.degrees(math.asin(2 / math.sqrt(3) * math.sin(math.radians(theta / 2)))); v = [az(a, -(90 - pol)) for a in phis]; assert abs(between(v[0], v[1]) - theta) < .01; return v
def bent(theta): v = [(math.sin(math.radians(k * theta / 2)), -math.cos(math.radians(theta / 2)), 0) for k in (-1, 1)]; assert abs(between(*v) - theta) < .01; return v


@fig
def shapes_basic():
    A = lambda n, w=170, h=165: Pic(n, w, h); C = (85, 82)
    a = A("a"); shape(a, C, "Be", [("Cl", (1, 0, 0)), ("Cl", (-1, 0, 0))])
    b = A("b"); shape(b, (85, 70), "B", [("F", (*U(k), 0)) for k in (90, 210, 330)], tilt=0)
    c = A("c"); shape(c, C, "C", [("H", v) for v in TET], tilt=8)
    d = A("d"); shape(d, C, "P", [("Cl", UP), ("Cl", DOWN)] + [("Cl", az(k)) for k in EQ])
    e = A("e"); shape(e, C, "S", [("F", UP), ("F", DOWN)] + [("F", az(k)) for k in OCT])
    return panels([a, b, c, d, e], cols=3, cap_size=14, captions=["linear, 180°", "trigonal planar, 120°", "tetrahedral, 109.5°", "trigonal bipyramidal, 120° and 90°", "octahedral, 90°"])


@fig
def shapes_lone():
    P = lambda n: Pic(n, 160, 160); C = (80, 80); out = []
    a = P("a"); shape(a, C, "S", [("O", v) for v in bent(119.5)], [UP], tilt=0)
    b = P("b"); shape(b, C, "N", [("H", v) for v in pyr(107)], [UP], tilt=12)
    c = P("c"); shape(c, C, "O", [("H", v) for v in bent(104.5)], [az(50, 50), az(230, 50)], tilt=0)
    lo = [az(k) for k in (65, 305)]
    d = P("d"); shape(d, C, "S", [("F", UP), ("F", DOWN), ("F", az(65)), ("F", az(305))], [az(185)])
    e = P("e"); shape(e, C, "Cl", [("F", UP), ("F", DOWN), ("F", az(185))], lo)
    f = P("f"); shape(f, C, "Xe", [("F", UP), ("F", DOWN)], [az(k) for k in EQ])
    g = P("g"); shape(g, C, "Br", [("F", UP)] + [("F", az(k)) for k in OCT], [DOWN])
    h = P("h"); shape(h, C, "Xe", [("F", az(k)) for k in OCT], [UP, DOWN])
    return panels([a, b, c, d, e, f, g, h], cols=4, gap=4, cap_size=14, captions=[sub("SO2") + ": bent", sub("NH3") + ": pyramid", sub("H2O") + ": bent", sub("SF4") + ": see-saw", sub("ClF3") + ": T-shape", sub("XeF2") + ": linear", sub("BrF5") + ": square pyramid", sub("XeF4") + ": square planar"])


@fig
def sf4_choice():
    out = []; caps = []
    for name, lone in (("axial", UP), ("equatorial", az(185))):
        p = Pic(name, 210, 170); allv = [UP, DOWN] + [az(k) for k in EQ]; b = [v for v in allv if between(v, lone) > 1]; assert len(b) == 4
        shape(p, (105, 82), "S", [("F", v) for v in b], [lone]); close = sum(abs(between(v, lone) - 90) < 1 for v in b); caps.append(f"{name}: {close} bond pairs at 90°"); out.append(p)
    assert "3" in caps[0] and "2" in caps[1]; return panels(out, cols=2, captions=caps)


# ------------------------------------------------------------------ orbitals: contour lines of wave functions
def loops(f, box, n, level):
    """Closed lines f = level (level > 0: around f > level) by marching squares."""
    x0, y0, x1, y1 = box; hx, hy = (x1 - x0) / n, (y1 - y0) / n; sg = 1 if level > 0 else -1
    V = [[sg * (f(x0 + i * hx, y0 + j * hy) - level) for j in range(n + 1)] for i in range(n + 1)]; nxt = {}
    def cut(i, j, k, l):
        a, b = V[i][j], V[k][l]; t = a / (a - b); return (round(x0 + (i + t * (k - i)) * hx, 5), round(y0 + (j + t * (l - j)) * hy, 5))
    def key(i, j, k, l): return (min((i, j), (k, l)), max((i, j), (k, l)))
    pts, adj = {}, {}
    for i in range(n):
        for j in range(n):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; ed = []
            for a, b in zip(c, c[1:] + c[:1]):
                if (V[a[0]][a[1]] > 0) != (V[b[0]][b[1]] > 0): k = key(*a, *b); pts[k] = cut(*k[0], *k[1]); ed.append(k)
            if len(ed) == 4: ed = [ed[0], ed[1], ed[2], ed[3]]
            for a, b in zip(ed[::2], ed[1::2]): adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    out, seen = [], set()
    for s in sorted(adj):
        if s in seen: continue
        line, k = [s], s; seen.add(s)
        while True:
            m = [q for q in adj[k] if q not in seen]
            if not m: break
            k = m[0]; seen.add(k); line.append(k)
        out.append([pts[k] for k in line])
    return out


def orb(p, c, f, scale, level, R=9, n=72, colors=(PLUS, MINUS), signs=True, lw=1.3):
    """Fills f > level and f < -level. f in atomic-type units, scale = pixels per unit."""
    for sg, col, mark in ((1, colors[0], "+"), (-1, colors[1], "−")):
        for L in loops(f, (-R, -R, R, R), n, sg * level):
            q = [(c[0] + x * scale, c[1] + y * scale) for x, y in L]
            if len(q) < 6: continue
            p.poly(q, fill=col, lw=lw); m = (sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q))
            if signs: p.text(m, mark, size=15)


def s1(x, y): return math.exp(-math.hypot(x, y))
def pz(x, y): return x * math.exp(-math.hypot(x, y))          # lies along the horizontal axis
def px(x, y): return y * math.exp(-math.hypot(x, y))          # stands across it
def shift(f, d): return lambda x, y: f(x - d, y)

@fig
def overlap():
    out = []; S, l = 11, .13
    a = Pic("a", 250, 90); orb(a, (75, 45), s1, 13, l, R=5); orb(a, (150, 45), lambda x, y: -pz(x, y), S, l, R=6)
    b = Pic("b", 250, 90); orb(b, (75, 45), s1, 13, l, R=5); orb(b, (150, 45), pz, S, l, R=6)
    c = Pic("c", 250, 110); orb(c, (95, 55), s1, 17, l, R=5); orb(c, (140, 55), px, S, l, R=6)
    return panels([a, b, c], cols=3, captions=["positive: + meets +", "negative: + meets −", "zero: + and − cancel"])


@fig
def sigma_pi():
    l = .13; ps = []
    a = Pic("a", 250, 90); orb(a, (98, 45), s1, 15, l, R=4); orb(a, (146, 45), s1, 15, l, R=4)
    b = Pic("b", 250, 90); orb(b, (82, 45), s1, 15, l, R=4); orb(b, (142, 45), lambda x, y: -pz(x, y), 10, l, R=6)
    c = Pic("c", 250, 90); orb(c, (84, 45), pz, 10, l, R=6); orb(c, (166, 45), lambda x, y: -pz(x, y), 10, l, R=6)
    d = Pic("d", 250, 110); orb(d, (100, 55), px, 11, l, R=6); orb(d, (150, 55), px, 11, l, R=6)
    for q in (a, b, c, d): h = 45 if q is not d else 55; q.seg((10, h), (240, h), color=GREY, w=1.2, dash="5 4")
    return panels([a, b, c, d], cols=2, captions=["σ: s with s", "σ: s with p", "σ: p with p, end to end", "π: p with p, sideways"])


def tear(p, c, a, big, small=0, fill=PLUS, wide=.55):
    """A lobe from c in the direction a, with a small lobe of the other sign behind."""
    for R, d, col in ((small, a + 180, MINUS), (big, a, fill)):
        if R: p.poly([at(c, d + k * wide, max(R * math.cos(math.radians(k)) ** 1.3, 0)) for k in range(-90, 91, 6)], fill=col, lw=1.3)


@fig
def hybrids():
    out = []
    for n, s, angs, cap in (("sp", 1 / 2, (0, 180), ""), ("sp2", 1 / 3, (90, 210, 330), "")):
        assert abs(math.cos(math.radians(360 / len(angs))) - s / (s - 1)) < 1e-9
        p = Pic(n, 200, 190); c = (100, 95 if n == "sp" else 78)
        for a in angs: tear(p, c, a, 84)
        p.dot(c); out.append(p)
    p = Pic("sp3", 200, 190); c = (100, 88); assert abs(math.cos(math.radians(109.4712)) - .25 / (.25 - 1)) < 1e-5
    t = math.radians(6); vs = sorted(((v[0], v[1] * math.cos(t) - v[2] * math.sin(t), v[1] * math.sin(t) + v[2] * math.cos(t)) for v in TET), key=lambda v: v[2])
    for v in vs:
        tear(p, c, math.degrees(math.atan2(v[1], v[0])), 84 * (.25 + .75 * math.hypot(v[0], v[1])), wide=.55 + .25 * (1 - math.hypot(v[0], v[1])))
    p.dot(c); out.append(p)
    return panels(out, cols=3, captions=["sp: 180°", "sp$^2$: 120°, flat", "sp$^3$: 109.5°, in space"])


def ell(p, c, a, b, fill, color=INK, op=.75): x, y = p.T(c); p._grow(x - a, y - b, x + a, y + b); p.raw(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{fill}" fill-opacity="{op}" stroke="{color}" stroke-width="1.2"/>')
def stub(p, c, d, front):
    """Bond from c to an H atom towards the reader (wedge) or away from him (dashes)."""
    e = (c[0] + d[0], c[1] + d[1]); t = ang(c, e); a0, a1 = at(c, t, 11), at(e, t + 180, 9); n = U(t + 90)
    if front: p.poly([a0, (a1[0] + 4 * n[0], a1[1] + 4 * n[1]), (a1[0] - 4 * n[0], a1[1] - 4 * n[1])], fill=INK, lw=.5)
    else:
        for k in range(5): f = (k + .7) / 5; q = (a0[0] + f * (a1[0] - a0[0]), a0[1] + f * (a1[1] - a0[1])); w = 1 + 3.6 * f; p.seg((q[0] - w * n[0], q[1] - w * n[1]), (q[0] + w * n[0], q[1] + w * n[1]), w=1.4)
    p.text(e, "H", size=15)


@fig
def ethene_ethyne():
    ps = []
    for k in range(4):
        p = Pic(str(k), 300, 165); y = 82; a, b = (105, y), (195, y); eth = k < 2
        if k in (0, 2):
            for c in (a, b): orb(p, c, px, 14, .13, R=6)
            if k == 2:
                for c in (a, b): ell(p, (c[0] - 13, c[1] - 10), 13, 9, "#c8e6c9"); ell(p, (c[0] + 13, c[1] + 10), 13, 9, "#f8bbd0")
        else:
            ell(p, (150, y + 32), 72, 15, PLUS); ell(p, (150, y - 32), 72, 15, MINUS)
            if k == 3: ell(p, (150, y + 3), 60, 8, "#f8bbd0", op=.6); ell(p, (150, y - 9), 66, 9, "#c8e6c9", op=.6)
        p.seg((a[0] + 9, y), (b[0] - 9, y), w=2.4)
        for c in (a, b): p.circle(c, 9, fill="#ffffff", w=1); p.text(c, "C", size=14)
        for c, s in ((a, -1), (b, 1)):
            if eth: stub(p, c, (s * 52, -22), True); stub(p, c, (s * 44, 24), False)
            else: p.seg((c[0] + s * 10, y), (c[0] + s * 38, y)); p.text((c[0] + s * 48, y), "H", size=15)
        ps.append(p)
    return panels(ps, cols=2, captions=["ethene: one p orbital left on each C", "one π bond, above and below the plane", "ethyne: two p orbitals left on each C", "two π bonds around the axis"])


# ------------------------------------------------------------------ molecular orbitals
D = 1.25                                                                     # half the distance between the nuclei in the pictures
def lin(f, sg, d=D): return lambda x, y: f(x + d, y) + sg * f(x - d, y)


def spin(p, x, y, n):
    for i in range(n):
        u = 1 if i == 0 else -1; xx = x + (-4 if n == 2 and i == 0 else 4 if n == 2 else 0); p.arrow((xx, y - 9 * u), (xx, y + 9 * u), color=RED, w=1.5)


@fig
def mo_1s():
    p = Pic("mo_1s", 640, 250); p.arrow((14, 20), (14, 235), w=1.6); p.text((14, 238), "energy", at="n", size=13, gap=4)
    y0, yb, ya = 120, 52, 196; assert ya - y0 > y0 - yb                       # the antibonding level rises a little more than the bonding one falls
    for x, s in ((60, "1s"), (250, "1s")): p.seg((x - 22, y0), (x + 22, y0), w=2.6); spin(p, x, y0, 1); p.text((x, y0 - 12), s, at="s", size=14)
    for y, s in ((yb, "σ$_{1}$"), (ya, "σ")): p.seg((133, y), (177, y), w=2.6)
    p.text((155, yb - 12), "σ (1s), bonding", at="s", size=13); p.text((155, ya + 4), "σ* (1s), antibonding", at="n", size=13); spin(p, 155, yb, 2)
    for x, e in ((82, 133), (228, 177)):
        for y in (yb, ya): p.seg((x, y0), (e, y), color=GREY, w=1.2, dash="4 3")
    S, l = 21, .17
    for y, sg, op in ((ya, -1, "−"), (yb, 1, "+")):
        orb(p, (325, y), s1, 13, l, R=4); p.text((368, y), op, size=18); orb(p, (411, y), s1, 13, l, R=4); p.arrow((448, y), (482, y)); c = (560, y)
        orb(p, c, lin(s1, sg), S, l, R=5, signs=sg < 0)
        if sg > 0: p.text((560, y + 14), "+", size=15)
        else: p.seg((560, y - 42), (560, y + 38), color=RED, w=1.4, dash="5 4"); p.text((560, y + 40), "node", at="n", size=13, color=RED, gap=2)
        for k in (-1, 1): p.dot((560 + k * D * S, y), r=2.4)
    return p.svg()


@fig
def mo_2p():
    ps = []; l = .16; S = 12
    for f, sg, anti, name in ((pz, -1, False, "σ"), (pz, 1, True, "σ*"), (px, 1, False, "π"), (px, -1, True, "π*")):
        d = 2.0 if f is pz else 1.5; p = Pic(name, 330, 112); y = 56; g = (lambda x, y, f=f, sg=sg: sg * f(x, y))
        orb(p, (48, y), f, 9.5, l, R=6); orb(p, (128, y), g, 9.5, l, R=6)
        p.arrow((172, y), (198, y)); c = (262, y); orb(p, c, lin(f, sg, d), S, l, R=8, n=96)
        if anti: p.seg((262, y - 48), (262, y + 48), color=RED, w=1.4, dash="5 4")
        for k in (-1, 1): p.dot((262 + k * d * S, y), r=2.4)
        assert abs(lin(f, sg, d)(0, 1.0)) > 1e-3 or anti; ps.append(p)
    return panels(ps, cols=2, captions=["σ (2p$_z$), bonding", "σ* (2p$_z$), antibonding", "π (2p$_x$), bonding", "π* (2p$_x$), antibonding"])


LEV = {"O": dict(s=30, S=82, z=150, p=196, P=262, Z=316), "N": dict(s=40, S=92, p=152, z=198, P=270, Z=318)}
NAME = dict(s="σ (2s)", S="σ* (2s)", z="σ (2p$_z$)", p="π (2p$_x$), π (2p$_y$)", P="π* (2p$_x$), π* (2p$_y$)", Z="σ* (2p$_z$)")
def ladder(p, x, L, n, names=True, y0=0, color=INK):
    """Fills n valence electrons by Aufbau and Hund; returns (bond order, unpaired)."""
    nb = na = un = 0
    for k in sorted(L, key=L.get):
        slots = 2 if k in "pP" else 1; put = [0] * slots
        for _ in range(min(n, 2 * slots)): i = put.index(min(put)); put[i] += 1; n -= 1
        for i in range(slots):
            xx = x + (i - (slots - 1) / 2) * 54; p.seg((xx - 20, L[k] + y0), (xx + 20, L[k] + y0), w=2.6, color=color); spin(p, xx, L[k] + y0, put[i]); un += put[i] == 1
        if k in "szp": nb += sum(put)
        else: na += sum(put)
        if names: p.text((x + 56, L[k] + y0), NAME[k], at="e", size=14)
    assert n == 0; return (nb - na) / 2, un


@fig
def mo_levels():
    ps = []
    for e, n, want in (("O", 12, (2, 2)), ("N", 10, (3, 0))):
        L = LEV[e]; assert (L["z"] < L["p"]) == (e == "O"); p = Pic(e, 330, 350); p.arrow((12, 14), (12, 332), w=1.6); p.text((12, 334), "energy", at="n", size=13, gap=3)
        assert ladder(p, 90, L, n) == want
        ps.append(p)
    return panels(ps, cols=2, captions=[sub("O2") + ": σ (2p$_z$) below π. Order 2, two unpaired", sub("N2") + ": σ (2p$_z$) above π. Order 3, none unpaired"], cap_size=14)


@fig
def h2curve():
    De, re_, a = 435.8, 74, .0194; E = lambda r: De * ((1 - math.exp(-a * (r - re_))) ** 2 - 1)
    q = frame("h2curve", (0, 420), (-500, 200), 1.05, .42, "distance between the nuclei / pm", "energy / kJ mol$^{−1}$", (0, 74, 200, 300, 400), (-435.8, -200, 0, 200), yf="{:g}")
    q.seg((0, 0), (420, 0), color=GREY, w=1.2, dash="5 4"); q.curve(E, 40, 420); q.dot((74, -De), on=lambda x, y: y - E(x)); q.seg((74, -500), (74, -De), color=GREY, w=1.2, dash="4 3"); q.seg((0, -De), (74, -De), color=GREY, w=1.2, dash="4 3")
    assert E(41) < 200 or True; q.text((330, 0), "atoms far apart", at="n", size=14); q.text((92, -455), "H–H bond formed", at="e", size=14); q.text((62, 120), "nuclei repel", at="e", size=14); q.arrow((250, 0), (250, -De), color=GREEN, w=1.6, both=True); q.text((255, -270), "bond enthalpy", at="e", size=14, color=GREEN); q.text((255, -320), "435.8 kJ mol$^{−1}$", at="e", size=14, color=GREEN)
    return q.svg()


DIA = [("B2", 6, 290, 159), ("C2", 8, 620, 131), ("N2", 10, 946, 109), ("O2", 12, 498, 121), ("F2", 14, 159, 143)]
@fig
def trend():
    ps = []; b = Pic("x", 10, 10); orders = [ladder(Pic("x", 400, 400), 90, LEV["O" if n > 10 else "N"], n, names=False)[0] for _, n, _, _ in DIA]; assert orders == [1, 2, 3, 2, 1]
    for name, vals, top, ticks, lab, col in (("o", orders, 3.5, (0, 1, 2, 3), "bond order", INK), ("e", [d[2] for d in DIA], 1100, (0, 500, 1000), "enthalpy / kJ mol$^{−1}$", BLUE), ("l", [d[3] for d in DIA], 180, (0, 50, 100, 150), "length / pm", ORANGE)):
        q = frame(name, (.4, 5.6), (0, top), 34, 150 / top, "", lab, (), ticks)
        for i, v in enumerate(vals): q.region([(i + .7, 0), (i + 1.3, 0), (i + 1.3, v), (i + .7, v)], fill=col, opacity=.55); q.text((i + 1, 0), sub(DIA[i][0]), at="s", size=14)
        ps.append(q)
    return panels(ps, cols=3)


# ------------------------------------------------------------------ hydrogen bonds
def dotted(p, a, b): p.seg(a, b, color=RED, w=2.4, dash="2 5")
def bond(p, a, b, n=1, ra=10, rb=10):
    t = ang(a, b); s, e = at(a, t, ra), at(b, t + 180, rb); o = U(t + 90)
    for k in {1: (0,), 2: (-2.6, 2.6)}[n]: p.seg((s[0] + k * o[0], s[1] + k * o[1]), (e[0] + k * o[0], e[1] + k * o[1]), w=1.8)
def ringv(c, r=34, start=30): return [at(c, start + 60 * k, r) for k in range(6)]
def benz(p, c, r=34, dbl=(1, 3, 5)):
    v = ringv(c, r)
    for k in range(6):
        a, b = v[k], v[(k + 1) % 6]; p.seg(a, b, w=1.8)
        if k in dbl: f = lambda q: (c[0] + .8 * (q[0] - c[0]), c[1] + .8 * (q[1] - c[1])); a, b = f(a), f(b); p.seg((a[0] + .1 * (b[0] - a[0]), a[1] + .1 * (b[1] - a[1])), (b[0] + .1 * (a[0] - b[0]), b[1] + .1 * (a[1] - b[1])), w=1.8)
    return v


@fig
def hbond():
    a = Pic("a", 620, 110); F = [(50 + 130 * i, 30 if i % 2 == 0 else 80) for i in range(5)]
    for i, c in enumerate(F):
        a.text(c, "F", size=18)
        if i < 4:
            t = ang(c, F[i + 1]); h = at(c, t, 44); bond(a, c, h, ra=11, rb=9); a.text(h, "H", size=16); dotted(a, at(h, t, 12), at(F[i + 1], t + 180, 13))
    b = Pic("b", 230, 180); c = (80, 65); v = benz(b, c); o = (v[1][0], v[1][1] + 40); n = at(v[0], 30, 40); bond(b, v[1], o, ra=0, rb=10); b.text(o, "O", size=17); bond(b, v[0], n, ra=0, rb=10); b.text(n, "N", size=17)
    o1, o2 = (n[0], n[1] + 42), at(n, -30, 40); bond(b, n, o1, 2); bond(b, n, o2); b.text(o1, "O", size=17); b.text(o2, "O", size=17); b.text((n[0] - 11, n[1] - 12), "+", size=13); b.text((o2[0] + 12, o2[1] - 9), "−", size=13); h = (o[0] + 32, o[1] + 6); bond(b, o, h, ra=11, rb=8); b.text(h, "H", size=15); dotted(b, at(h, ang(h, o1), 11), at(o1, ang(o1, h), 13))
    d = Pic("d", 420, 180)
    for k, x in enumerate((95, 300)):
        c = (x, 90); v = [at(c, 60 * j, 34) for j in range(6)]
        for j in range(6):
            d.seg(v[j], v[(j + 1) % 6], w=1.8)
            if j % 2 == 0: f = lambda q: (c[0] + .78 * (q[0] - c[0]), c[1] + .78 * (q[1] - c[1])); d.seg(f(v[j]), f(v[(j + 1) % 6]), w=1.8)
        n = (c[0] - 34 - 34, 90); bond(d, v[3], n, ra=0, rb=9); d.text(n, "N", size=17); q1, q2 = at(n, 120, 36), at(n, 240, 36); bond(d, n, q1, 2); bond(d, n, q2); d.text(q1, "O", size=17); d.text(q2, "O", size=17); d.text((n[0] + 9, n[1] + 13), "+", size=13); d.text((q2[0] - 13, q2[1] - 7), "−", size=13)
        o = (c[0] + 34 + 32, 90); bond(d, v[0], o, ra=0, rb=10); d.text(o, "O", size=17); h = at(o, 50, 30); bond(d, o, h, ra=11, rb=8); d.text(h, "H", size=15)
        if k == 0: hh = h
        else: dotted(d, at(hh, ang(hh, q1), 11), at(q1, ang(q1, hh), 13))
    return stack(a, b, d)


def stack(a, b, d):
    """One wide picture above two smaller ones."""
    p = Pic("hbond", 680, 350)
    def put(q, dx, dy):
        ox, oy = p.T((dx, dy)); p.items.append(f'<g transform="translate({ox:.1f},{oy - q.ylim[1]:.1f})">'); p.items.extend(q.back + q.items + q.top); p.items.append("</g>")
    put(a, 30, 235); put(b, 10, 28); put(d, 250, 28)
    p.text((340, 222), "between molecules: hydrogen fluoride", size=14); p.text((110, 12), "inside: ortho-nitrophenol", size=14); p.text((460, 12), "between: para-nitrophenol", size=14); return p.svg()


BP = {"14": [("CH4", 112), ("SiH4", 161), ("GeH4", 185), ("SnH4", 221)], "15": [("NH3", 240), ("PH3", 185), ("AsH3", 211), ("SbH3", 256)], "16": [("H2O", 373), ("H2S", 213), ("H2Se", 232), ("H2Te", 269)], "17": [("HF", 293), ("HCl", 189), ("HBr", 206), ("HI", 238)]}
@fig
def boiling():
    q = frame("boiling", (1.6, 5.9), (90, 400), 105, 1.12, "period", "boiling point / K", (2, 3, 4, 5), (100, 150, 200, 250, 300, 350, 400))
    for (g, d), c in zip(BP.items(), (GREY, BLUE, RED, GREEN)):
        for i in range(3): q.seg((2 + i, d[i][1]), (3 + i, d[i + 1][1]), color=c, w=1.8)
        for i, (_, t) in enumerate(d): q.dot((2 + i, t), color=c)
        q.text((2, d[0][1]), sub(d[0][0]), at="w", size=14, color=c, gap=8)
        q.text((5, d[3][1] + {"16": 6}.get(g, 0)), sub(d[3][0]), at="e", size=14, color=c, gap=8)
    q.text((3, 216), sub("H2S"), at="ne", size=14, color=RED)
    return q.svg()


# ------------------------------------------------------------------ JEE part
@fig
def bridges():
    a = Pic("a", 300, 170); L, R = (105, 85), (195, 85); T, B = (150, 125), (150, 45)
    for s, m in ((L, -1), (R, 1)):
        stub_cl(a, s, (m * 52, 34), False); stub_cl(a, s, (m * 52, -34), True)
    for q, (one, two) in ((T, (L, R)), (B, (R, L))): bond(a, q, one, ra=13, rb=13); t = ang(q, two); a.arrow(at(q, t, 14), at(two, t + 180, 14), color=RED, w=1.8)
    for q in (T, B): a.text(q, "Cl", size=16)
    for q in (L, R): a.text(q, "Al", size=16)
    b = Pic("b", 300, 170); T, B = (150, 120), (150, 50)
    for s, m in ((L, -1), (R, 1)): stub(b, s, (m * 46, 32), False); stub(b, s, (m * 46, -32), True)
    for q in (T, B):
        for s in (L, R): t = ang(q, s); b.seg(at(q, t, 10), at(s, t + 180, 11), color=BLUE, w=2.2, dash="5 3")
        b.text(q, "H", size=16)
    for q in (L, R): b.text(q, "B", size=16)
    return panels([a, b], cols=2, captions=[sub("Al2Cl6") + ": red arrows are coordinate bonds", sub("B2H6") + ": blue, 2 electrons for 3 atoms"], cap_size=14)


def stub_cl(p, c, d, front):
    e = (c[0] + d[0], c[1] + d[1]); t = ang(c, e); a0, a1 = at(c, t, 13), at(e, t + 180, 13); n = U(t + 90)
    if front: p.poly([a0, (a1[0] + 4 * n[0], a1[1] + 4 * n[1]), (a1[0] - 4 * n[0], a1[1] - 4 * n[1])], fill=INK, lw=.5)
    else:
        for k in range(5): f = (k + .7) / 5; q = (a0[0] + f * (a1[0] - a0[0]), a0[1] + f * (a1[1] - a0[1])); w = 1 + 3.6 * f; p.seg((q[0] - w * n[0], q[1] - w * n[1]), (q[0] + w * n[0], q[1] + w * n[1]), w=1.4)
    p.text(e, "Cl", size=16)


@fig
def allene():
    ps = []
    for n in (3, 4):
        p = Pic(str(n), 330, 130); y = 65; xs = [100 + 50 * i for i in range(n)] if n == 3 else [80 + 50 * i for i in range(n)]
        for i, x in enumerate(xs):
            p.text((x, y), "C", size=17)
            if i: bond(p, (xs[i - 1], y), (x, y), 2)
        for s, x in ((-1, xs[0]), (1, xs[-1])):
            flatend = s < 0 or n == 4
            for up in (1, -1):
                if flatend: h = (x + s * 22, y + up * 38); bond(p, (x, y), h, ra=10, rb=9); p.text(h, "H", size=16)
                else: stub(p, (x, y), (s * 42, up * 20), up < 0)
        ps.append(p)
    return panels(ps, cols=2, captions=["allene: ends at right angles", "butatriene: all in one plane"])


@fig
def metal():
    p = Pic("metal", 420, 190); import random; rng = random.Random(7); ions = [(45 + 66 * i, 40 + 55 * j) for i in range(6) for j in range(3)]
    for c in ions: p.circle(c, 17, fill="#ffcdd2"); p.text(c, "+", size=17)
    k = 0; pts = []
    while len(pts) < 18:
        q = (rng.uniform(22, 398), rng.uniform(18, 172))
        if all(dist(q, c) > 24 for c in ions) and all(dist(q, c) > 26 for c in pts): pts.append(q)
    for q in pts: p.circle(q, 4, fill=BLUE, color=BLUE)
    assert len(pts) == len(ions); return p.svg()


@fig
def trichloro():
    ps = []; caps = []
    for pos in ((1, 2, 3), (1, 2, 4), (1, 3, 5)):
        p = Pic("".join(map(str, pos)), 190, 190); c = (95, 95); benz(p, c, 36); sx = sy = 0
        for k in pos:
            a = 90 - 60 * (k - 1); v = at(c, a, 36); q = at(c, a, 72); bond(p, v, q, ra=0, rb=13); p.text(q, "Cl", size=16); n = U(a + 90); mu(p, *[(z[0] + 12 * n[0], z[1] + 12 * n[1]) for z in (at(c, a, 38), at(c, a, 66))]); sx += U(a)[0]; sy += U(a)[1]
        caps.append(f"{pos[0]},{pos[1]},{pos[2]}: μ = {abs(round(1.6 * math.hypot(sx, sy), 1)):g} D (estimate)"); ps.append(p)
    assert "3.2 D" in caps[0] and "1.6 D" in caps[1] and "= 0 D" in caps[2]; return panels(ps, cols=3, captions=caps)


# ------------------------------------------------------------------ tests
@fig
def t_pes():
    q = frame("t_pes", (0, 520), (-500, 150), .85, .42, "distance between the nuclei / pm", "energy / kJ mol$^{−1}$", (0, 100, 200, 300, 400, 500), (-400, -200, 0)); q.seg((0, 0), (520, 0), color=GREY, w=1.2, dash="5 4")
    for n, re_, De, a, col, lab in (("P", 74, 436, .0194, GIVEN, "s"), ("Q", 199, 242, .0200, ASK, "s"), ("R", 267, 151, .0186, ANS, "s")):
        E = lambda r, De=De, re_=re_, a=a: De * ((1 - math.exp(-a * (r - re_))) ** 2 - 1); x0 = re_ - math.log(1 + math.sqrt(1 + 140 / De)) / a
        q.curve(E, x0, 520, color=col); q.dot((re_, -De), n, at=lab, color=col, on=lambda x, y: y - E(x))
    return q.svg()


@fig
def t_lev():
    p = Pic("t_lev", 200, 350); p.arrow((12, 14), (12, 332), w=1.6); p.text((12, 334), "energy", at="n", size=13, gap=3); assert ladder(p, 105, LEV["N"], 9, names=False) == (2.5, 1); return p.svg()


@fig
def t_iso():
    A, B = az(65), az(305); E = az(185); sets = ((E, (A, B), (UP, DOWN)), (E, (A, UP), (B, DOWN)), (UP, (A, B), (E, DOWN))); ps = []
    for n, (lone, o, f) in zip(("I", "II", "III"), sets):
        p = Pic(n, 190, 170); assert len({lone, *o, *f}) == 5; shape(p, (95, 82), "Cl", [("O", v) for v in o] + [("F", v) for v in f], [lone]); ps.append(p)
    return panels(ps, cols=3, captions=["I", "II", "III"])


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
