"""Figures for class 11 chemistry Ch 9, Hydrocarbons. Structures are drawn with org.py, which checks the valency of every
atom, the formula and charge of every molecule, and that each curly arrow moves electrons that are really there.
tools/verify/class11_chemistry_9.py reads the same molecules into RDKit.
Added here and worth sharing: fused() (ring systems from a honeycomb), newman(), sawhorse() (from 3D coordinates), arenium()."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from org import *
from org import ang, bez, dist, step, unit

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class11", "chemistry", "9")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
PINK, SKY, SAND = "#f8bbd0", "#bbdefb", "#ffe0b2"
NN = "[N+](=O)[O-]"
GROUPS.update({
    "nPr": ("[C]H_{2}CH_{2}CH_{3}", "CH_{3}CH_{2}H_{2}[C]", [("C", 0, 2), ("C", 0, 2), ("C", 0, 3)], [(0, 1, 1), (1, 2, 1)]),
    "CHO": ("[C]HO", "OH[C]", [("C", 0, 1), ("O", 0, 0)], [(0, 1, 2)]),
    "OSO2OH": ("[O]SO_{2}OH", "HOSO_{2}[O]", [("O", 0, 0), ("S", 0, 0), ("O", 0, 0), ("O", 0, 0), ("O", 0, 1)], [(0, 1, 1), (1, 2, 2), (1, 3, 2), (1, 4, 1)])})


# ------------------------------------------------------------------------------- helpers
def mk(cap, build, formula, smiles, q=0, gives=None, **kw):
    m = Mol(cap=cap, **kw); build(m); return m.done(formula, q=q, smiles=smiles, gives=gives)

def zig(m, n, up=True, at=(0, 0)):
    ids = [m.atom(at=at)]
    for k in range(n - 1): ids.append(m.go(ids[-1], 30 if (k % 2 == 0) == up else -30))
    return ids

def ph(cap, subs, formula, smiles, double=(0, 2, 4)): return mk(cap, lambda m: m.benzene(subs=subs, double=double), formula, smiles)

def hook(cv, p, q, bend, color=RED, w=1.9):
    """A half-headed (fish-hook) arrow from p to q: one electron moves. + bend curves to the left of the straight path."""
    a, d = ang(p, q), dist(p, q); off = bend * d * 4 / 3; s = 1 if bend > 0 else -1
    c1 = step(step(p, a, .18 * d), a + 90, off); c2 = step(step(p, a, .82 * d), a + 90, off); back = ang(q, c2)
    cv.path([p, c1, c2, q], color, w); cv.poly([q, step(step(q, back, 9), back - 90 * s, 5.5), step(q, back, 7)], color)

def lobe(cv, c, angle, length, wide, fill, stroke=GREY):
    ps = [step(c, angle, 0)]
    for sgn, ks in ((90, range(1, 24)), (-90, range(23, 0, -1))):
        if sgn == -90: ps.append(step(c, angle, length))
        for k in ks:
            t = math.pi * k / 24; x = length * (1 - math.cos(t)) / 2; y = wide / 2 * math.sin(t) * (.35 + .65 * x / length) * 1.15
            ps.append(step(step(c, angle, x), angle + sgn, y))
    cv.poly(ps, fill, stroke, 1.2)

def arrow(cv, p, q, color=INK, w=1.8, head=8):
    a = ang(p, q); cv.line(p, step(q, a, -head + 1), color, w); b = step(q, a, -head); cv.poly([q, step(b, a + 90, head * .5), step(b, a - 90, head * .5)], color)

def ellipse(cv, c, rx, ry, color=INK, w=1.4, fill=None):
    k = .5523; x, y = c
    ps = [(x + rx, y), (x + rx, y + k * ry), (x + k * rx, y + ry), (x, y + ry), (x - k * rx, y + ry), (x - rx, y + k * ry), (x - rx, y), (x - rx, y - k * ry), (x - k * rx, y - ry), (x, y - ry), (x + k * rx, y - ry), (x + rx, y - k * ry), (x + rx, y)]
    if fill: cv.poly([bez(ps[j:j + 4], t / 8) for j in range(0, 12, 3) for t in range(8)], fill)
    cv.path(ps, color, w)

def fused(m, cells, subs=()):
    """Benzene rings on a honeycomb: cells are ring centres (x in ring widths, y in rows). Double bonds: one Kekule structure, found by
    pairing the atoms. subs: [(cell number, corner, group)]."""
    R3 = math.sqrt(3); key, ids, ringat = {}, [], []
    for cx, cy in cells:
        c = (cx * R3, cy * 1.5); at = []
        for k in range(6):
            q = step((c[0] * L, c[1] * L), 90 - 60 * k, L); t = (round(q[0]), round(q[1]))
            t = next((u for u in key if abs(u[0] - t[0]) < 3 and abs(u[1] - t[1]) < 3), t)
            if t not in key: key[t] = m.atom(at=(q[0] / L, q[1] / L))
            at.append(key[t])
        m.rings.append(((c[0] * L, c[1] * L), set(at))); ringat.append(at)
        for k in range(6):
            if m.find(at[k], at[(k + 1) % 6]) is None: m.bond(at[k], at[(k + 1) % 6])
    def pair(free):
        if not free: return []
        i = min(free, key=lambda a: sum(1 for b in m.b if a in (b["i"], b["j"]) and b["i"] in free and b["j"] in free))
        for b in m.b:
            if i in (b["i"], b["j"]) and b["i"] in free and b["j"] in free:
                r = pair(free - {b["i"], b["j"]})
                if r is not None: return [b] + r
        return None
    for b in pair(frozenset(key.values())): b["o"] = 2
    for cell, k, g in subs: m.go(ringat[cell][k], 90 - 60 * k, g)
    return ringat

def alkene(l1, l2, r1, r2, spec=("C", "C"), **kw):
    """C=C with l1 (upper left), l2 (lower left), r1 (upper right), r2 (lower right)."""
    def b(m):
        a = m.atom("C"); c = m.go(a, 0, "C", 2, len=1.3)
        for i, w, g in ((a, 120, l1), (a, 240, l2), (c, 60, r1), (c, 300, r2)): m.go(i, w, g, len=1.05, side="l" if i == a else "r")
    return b


# ------------------------------------------------------------------------------- families and alkanes
@fig
def families():
    p = Page("families", OUT)
    p.grid([[mk("hexane\nalkane", lambda m: zig(m, 6), "C6H14", "CCCCCC"), mk("cyclohexane\ncycloalkane", lambda m: m.ring(6), "C6H12", "C1CCCCC1")],
            [mk("hex-1-ene\nalkene", lambda m: (zig(m, 6), m.b[0].update(o=2, side=-1)), "C6H12", "C=CCCCC"),
             mk("hex-1-yne\nalkyne", lambda m: hexyne(m), "C6H10", "C#CCCCC")],
            [mk("benzene\narene", lambda m: m.benzene(), "C6H6", "c1ccccc1"), mk("naphthalene\narene", lambda m: fused(m, [(0, 0), (1, 0)]), "C10H8", "c1ccc2ccccc2c1")]], 250, space=0)
    return p
def hexyne(m):
    a = m.atom(); b = m.go(a, 0, "", 3); c = m.go(b, 0); m.chain(c, (60, 0, 60))

@fig
def pentanes():
    p = Page("pentanes", OUT)
    def iso(m): c = zig(m, 4); m.go(c[1], 90)
    def neo(m): c = m.atom(); [m.go(c, a) for a in (45, 135, 225, 315)]
    return p.row([mk("pentane\n309.1 K", lambda m: zig(m, 5), "C5H12", "CCCCC"), mk("2-methylbutane\n300.9 K", iso, "C5H12", "CC(C)CC"), mk("2,2-dimethylpropane\n282.5 K", neo, "C5H12", "CC(C)(C)C")], gap=50)

@fig
def hexanes():
    p = Page("hexanes", OUT)
    def g(n, br):
        def b(m):
            c = zig(m, n)
            for k in br:
                up = k % 2 == 1
                if br.count(k) == 1: m.go(c[k], 90 if up else 270)
            for k in set(x for x in br if br.count(x) == 2): m.go(c[k], 65 if k % 2 else 295); m.go(c[k], 115 if k % 2 else 245)
        return b
    p.row([mk("hexane", g(6, []), "C6H14", "CCCCCC"), mk("2-methylpentane", g(5, [1]), "C6H14", "CC(C)CCC"), mk("3-methylpentane", g(5, [2]), "C6H14", "CCC(C)CC")], gap=44, space=22)
    return p.row([mk("2,3-dimethylbutane", g(4, [1, 2]), "C6H14", "CC(C)C(C)C"), mk("2,2-dimethylbutane", g(4, [1, 1]), "C6H14", "CC(C)(C)CC")], gap=60)

BP = {1: (111.0, 90.5), 2: (184.4, 101.0), 3: (230.9, 85.3), 4: (272.4, 134.6), 5: (309.1, 143.3), 6: (341.9, 178.5), 7: (371.4, 182.4), 8: (398.7, 216.2), 9: (423.8, 222.0), 10: (447.1, 243.3)}
@fig
def bp_mp():
    """Boiling and melting points of the straight-chain alkanes, to scale."""
    p = Page("bp_mp", OUT); cv = Canvas(); X = lambda n: n * 44; Y = lambda t: t * .62
    for t in range(100, 501, 100): cv.line((22, Y(t)), (X(10.4), Y(t)), "#cfd8dc", 1); cv.text((14, Y(t)), str(t), 13, INK, "end")
    cv.line((22, Y(50)), (22, Y(500)), INK, 1.8); cv.line((22, Y(50)), (X(10.4), Y(50)), INK, 1.8)
    for n in BP: cv.text((X(n), Y(50) - 13), str(n), 13)
    for k, col, name in ((0, RED, "boiling point"), (1, BLUE, "melting point")):
        for n in range(1, 10): cv.line((X(n), Y(BP[n][k])), (X(n + 1), Y(BP[n + 1][k])), col, 2)
        for n in BP: cv.circle((X(n), Y(BP[n][k])), 4, col, 1, col if n % 2 == 0 else "#ffffff")
    cv.text((X(5), Y(309.1) + 26), "boiling point", 14, RED, "end", True); cv.text((X(7.5), Y(182) - 14), "melting point", 14, BLUE, "middle", True)
    cv.text((X(5.2), Y(50) - 33), "number of carbon atoms (filled dot: even)", 13); cv.text((22, Y(500) + 13), "T / K", 13)
    return p.add(cv)

@fig
def kolbe():
    p = Page("kolbe", OUT)
    def ac(m, st):
        a = m.atom("CH3", side="l"); c = m.go(a, 0, "C", len=1.3); m.go(c, 90, "O", 2, side=0, len=1.1); o = m.go(c, 0, "O", q=-1 if st == 0 else 0, qat=0, rad=st == 1, len=1.3)
    me = lambda: mk("methyl\nradical", lambda m: m.atom("CH3", rad=True, qat=0), "CH3", "[CH3]")
    p.row([mk("ethanoate ion", lambda m: ac(m, 0), "C2H3O2", "CC(=O)[O-]", q=-1), To("anode", "− e^{−}"), mk("ethanoate radical", lambda m: ac(m, 1), "C2H3O2", "CC(=O)[O]"), To("", "− CO_{2}"), me()], gap=16, space=24)
    return p.row([me(), Plus(), me(), To(), mk("ethane", lambda m: m.go(m.atom("CH3", side="l"), 0, "CH3", len=1.4), "C2H6", "CC")], gap=16)

@fig
def chain():
    p = Page("chain", OUT)
    cl = lambda: mk(None, lambda m: m.atom("Cl", rad=True, qat=90), "Cl", "[Cl]"); me = lambda: mk(None, lambda m: m.atom("CH3", rad=True, qat=90), "CH3", "[CH3]")
    def cl2(m):
        m.atom("Cl"); m.go(0, 0, "Cl", len=1.9); mid = L * .95
        m.extra.append(lambda cv: (hook(cv, (mid - 4, 5), (7, 11), -.5), hook(cv, (mid + 4, 5), (1.9 * L - 7, 11), .5)))
    pair = lambda a, b, f, s: mk(None, lambda m: m.go(m.atom(a, side="l"), 0, b, len=1.45, side="r"), f, s)
    p.say("1. Initiation: light or heat splits a few chlorine molecules", 14, BLUE, bold=True)
    p.row([mk(None, cl2, "Cl2", "ClCl"), To("hν"), cl(), Plus(), cl()], gap=16, space=22)
    p.say("2. Propagation: each step uses one radical and makes another", 14, BLUE, bold=True)
    p.row([cl(), Plus(), pair("H", "CH3", "CH4", "C"), To(), pair("H", "Cl", "HCl", "Cl"), Plus(), me()], gap=16, space=14)
    p.row([me(), Plus(), pair("Cl", "Cl", "Cl2", "ClCl"), To(), pair("CH3", "Cl", "CH3Cl", "CCl"), Plus(), cl()], gap=16, space=22)
    p.say("3. Termination: two radicals meet", 14, BLUE, bold=True)
    return p.row([cl(), Plus(), me(), To(), pair("CH3", "Cl", "CH3Cl", "CCl"), Say("     or     "), me(), Plus(), me(), To(), pair("CH3", "CH3", "C2H6", "CC")], gap=12)


# ------------------------------------------------------------------------------- conformations
def newman(cv, c, phi, front=("H",) * 3, back=("H",) * 3, r=30, arm=30, show=None):
    """Front groups at 90, 210, 330 degrees; the back ones turned clockwise by phi. Labels are placed from the drawn angles."""
    x, y = c; fa = [90, 210, 330]; ba = [(90 - phi) % 360, (210 - phi) % 360, (330 - phi) % 360]
    ecl = min(gapdeg(a, b) for a in fa for b in ba) < 1                    # truly behind: drawn 20 degrees off, so that both can be seen
    for a, t in zip(ba, back):
        d = a - 20 if ecl else a; far = (23 if len(t) > 1 and d % 360 in (70, 310) else 15) if len(t) > 1 else 9
        cv.line(step(c, d, r), step(c, d, r + arm * .75), BLUE, 2.4); cv.text(step(c, d, r + arm * .75 + far), t, 15, BLUE)
    cv.circle(c, r, INK, 2, "#ffffff")
    for a, t in zip(fa, front):
        far = 15 if len(t) > 1 else 9
        cv.line(c, step(c, a, r + arm * .75), INK, 2.4); cv.text(step(c, a, r + arm * .75 + far), t, 15, INK, "middle", True)
    cv.circle(c, 2.6, INK, 1, INK)
    if show: cv.text((x, y - r - arm - 38), show, 14)
    return fa, ba
def gapdeg(a, b): return abs((a - b + 180) % 360 - 180)

@fig
def newman_ethane():
    p = Page("newman_ethane", OUT); cv = Canvas()
    fa, ba = newman(cv, (0, 0), 0, show="eclipsed: angle 0°"); assert all(min(gapdeg(a, b) for b in ba) < 1e-9 for a in fa)
    fa, ba = newman(cv, (230, 0), 60, show="staggered: angle 60°"); assert all(abs(min(gapdeg(a, b) for b in ba) - 60) < 1e-9 for a in fa)
    ps = [step((230, 0), 90 - 60 * t / 12, 44) for t in range(13)]
    for a, b in zip(ps, ps[1:]): cv.line(a, b, RED, 1.8)
    cv.text(step((230, 0), 60, 60), "60°", 13, RED)
    p.add(cv); return p.say("black: front carbon and its H atoms; blue: back carbon (the circle) and its H atoms", 13, GREY)

@fig
def sawhorse():
    """Front carbon at the lower left, back carbon at the upper right; both ends come from 3D coordinates."""
    p = Page("sawhorse", OUT); cv = Canvas(); t = math.radians(109.5)
    def P(v): x, y, z = v; return (62 * x * .62 + 30 * y, 62 * x * .62 + 34 * z - 9 * y)      # x: along C-C, y: to the right, z: up
    for x0, phi, cap in ((0, 0, "eclipsed"), (220, 60, "staggered")):
        cen = {0: (0, 0, 0), 1: (2.4, 0, 0)}; H = []
        for end, s, turn in ((0, -1, 0), (1, 1, phi)):
            for k in range(3):
                a = math.radians(90 - 120 * k - turn); H.append((end, (cen[end][0] + s * -math.cos(t), 1.25 * math.sin(t) * math.cos(a), 1.25 * math.sin(t) * math.sin(a))))
        for e, h in H:
            v = [h[i] - cen[e][i] for i in range(3)]; assert v[0] * (1 if e else -1) > 0      # H atoms point away from the C-C bond
        sh = lambda q: (q[0] + x0, q[1])
        A, B = sh(P(cen[0])), sh(P(cen[1])); cv.line(A, B, INK, 2.6)
        for e, h in H:
            c, q = (A, B)[e], sh(P(h)); a = ang(c, q); cv.line(c, q, INK if e == 0 else BLUE, 2.4); cv.text(step(q, a, 10), "H", 15, INK if e == 0 else BLUE, "middle", e == 0)
        cv.text((x0 + 60, -84), cap, 14)
    p.add(cv); return p.say("black: front carbon; blue: back carbon", 13, GREY)

def curve(points, xs, ylab, w=420, h=150, top=20):
    """Smooth curve through (angle, energy) turning points: a cosine piece between neighbours, so each point is a true turning point."""
    cv = Canvas(); X = lambda d: d * w / 360; Y = lambda e: e * h / top; cv.points = {}
    cv.line((-10, 0), (w + 14, 0), INK, 1.8); cv.line((-10, 0), (-10, h + 18), INK, 1.8); path = []
    def E(d):
        for (a, u), (b, v) in zip(points, points[1:]):
            if a <= d <= b: return u + (v - u) * (1 - math.cos(math.pi * (d - a) / (b - a))) / 2
    for d in range(0, 360, 4): cv.line((X(d), Y(E(d))), (X(d + 4), Y(E(d + 4))), BLUE, 2.6)
    for d in xs: cv.line((X(d), 0), (X(d), -5), INK, 1.5); cv.text((X(d), -16), f"{d}°", 13)
    cv.text((-14, h + 30), ylab, 13, INK, "start"); cv.X, cv.Y, cv.E = X, Y, E
    return cv

@fig
def ethane_energy():
    p = Page("ethane_energy", OUT); pts = [(d, 12.5 if d % 120 == 0 else 0) for d in range(0, 361, 60)]
    cv = curve(pts, range(0, 361, 60), "energy / kJ mol^{−1}", top=13)
    x = cv.X(120); arrow(cv, (x, 6), (x, cv.Y(12.5) - 5), RED, 1.6); cv.text((x + 7, cv.Y(5)), "12.5", 14, RED, "start")
    for d in range(0, 361, 60): cv.text((cv.X(d), -33), "staggered" if d % 120 else "eclipsed", 13, BLUE if d % 120 else RED)
    p.add(cv); return p.say("angle between a front C–H and a back C–H", 13)

BUT = [(0, 19.0), (60, 3.8), (120, 16.0), (180, 0.0), (240, 16.0), (300, 3.8), (360, 19.0)]
@fig
def butane_newman():
    p = Page("butane_newman", OUT); cv = Canvas()
    for k, (phi, cap) in enumerate(((0, "0°: CH_{3} behind CH_{3}\n(fully eclipsed)"), (60, "60°: gauche\n(staggered)"), (120, "120°: CH_{3} behind H\n(eclipsed)"), (180, "180°: anti\n(staggered)"))):
        c = (k * 172, 0); fa, ba = newman(cv, c, phi, ("CH_{3}", "H", "H"), ("CH_{3}", "H", "H")); assert abs(gapdeg(fa[0], ba[0]) - phi) < 1e-9
        for j, t in enumerate(cap.split("\n")): cv.text((c[0], -88 - 17 * j), t, 13)
        cv.text((c[0], -124), f"{dict(BUT)[phi]:g} kJ mol^{{−1}}", 13, RED, "middle", True)
    return p.add(cv)

@fig
def butane_energy():
    p = Page("butane_energy", OUT); cv = curve(BUT, range(0, 361, 60), "energy / kJ mol^{−1}")
    for d, t, dy in ((60, "gauche", -13), (180, "anti", 30), (300, "gauche", -13)): cv.text((cv.X(d), cv.Y(cv.E(d)) + dy), t, 13)
    for d, t in ((0, "19"), (60, ""), (120, "16"), (240, "16"), (360, "19")): cv.text((cv.X(d) + (12 if d == 0 else 0), cv.Y(cv.E(d)) + 12), t, 13, RED)
    cv.text((cv.X(60), cv.Y(3.8) + 13), "3.8", 13, RED)
    p.add(cv); return p.say("angle between the two C–CH_{3} bonds", 13)


# ------------------------------------------------------------------------------- alkenes
@fig
def ethene():
    """Left: p orbitals side by side. Right: angles and lengths, drawn at their true values."""
    p = Page("ethene", OUT); cv = Canvas(); a, b = (0, 0), (84, 0)
    ellipse(cv, (42, 34), 60, 15, "#f48fb1", 1.2, "#fce4ec"); ellipse(cv, (42, -34), 60, 15, "#90caf9", 1.2, "#e3f2fd")
    for q in (a, b): lobe(cv, q, 90, 56, 34, PINK); lobe(cv, q, 270, 56, 34, SKY)
    cv.line((9, 0), (75, 0), INK, 2.4); cv.text(a, "C", 16, bold=True); cv.text(b, "C", 16, bold=True); cv.text((42, -78), "π bond: overlap above and below", 13)
    s = .62; A, B = (270, 0), (270 + 134 * s, 0); hs = []
    for off in (2.6, -2.6): cv.line((A[0] + 10, off), (B[0] - 10, off), INK, 2)
    for c, base in ((A, 180), (B, 0)):
        for sg in (1, -1): d = base + sg * 58.3; q = step(c, d, 110 * s); cv.line(step(c, d, 10), step(q, d, -9), INK, 2); cv.text(q, "H", 15); hs.append(d % 360)
    assert abs(gapdeg(hs[0], hs[1]) - 116.6) < 1e-9 and abs(gapdeg(hs[1], 0) - 121.7) < 1e-9
    cv.text(A, "C", 16, bold=True); cv.text(B, "C", 16, bold=True)
    cv.text(((A[0] + B[0]) / 2, 14), "134 pm", 13, RED); cv.text((B[0] + 44, -26), "110 pm", 13, RED, "start"); cv.text((A[0] - 20, 0), "116.6°", 13, BLUE, "end")
    m = (A[0] + 26, -24); cv.text(m, "121.7°", 13, BLUE, "start"); cv.text(((A[0] + B[0]) / 2, -78), "flat molecule, true angles", 13)
    return p.add(cv)

@fig
def but2ene():
    p = Page("but2ene", OUT)
    def tag(kind):
        def f(m):
            alkene("CH3", "H", "CH3" if kind == "cis" else "H", "H" if kind == "cis" else "CH3")(m)
            y0 = -1.55
            if kind == "cis": m.extra.append(lambda cv: (arrow(cv, (.65 * L, 1.6 * L), (.65 * L, .5 * L), RED, 2.2, 9)))
        return f
    return p.row([mk("cis: the two pushes add up\n277 K, 0.33 D", tag("cis"), "C4H8", "C/C=C\\C"), mk("trans: the pushes cancel\n274 K, 0 D", tag("trans"), "C4H8", "C/C=C/C")], gap=70)

@fig
def pentenes():
    p = Page("pentenes", OUT)
    def g(n, d, br):
        def b(m):
            c = zig(m, n); m.b[d]["o"] = 2; m.b[d]["side"] = -1 if d % 2 == 0 else 1
            for k in br: m.go(c[k], 90 if k % 2 else 270)
        return b
    p.row([mk("pent-1-ene", g(5, 0, []), "C5H10", "C=CCCC"), mk("pent-2-ene\n(cis and trans)", g(5, 1, []), "C5H10", "CC=CCC"), mk("2-methylbut-1-ene", g(4, 0, [1]), "C5H10", "C=C(C)CC")], gap=46, space=22)
    return p.row([mk("3-methylbut-1-ene", g(4, 2, [1]), "C5H10", "CC(C)C=C"), mk("2-methylbut-2-ene", g(4, 1, [1]), "C5H10", "CC(C)=CC")], gap=60)

@fig
def two_reductions():
    p = Page("two_reductions", OUT)
    yne = lambda: mk("but-2-yne", lambda m: m.go(m.go(m.go(m.atom("CH3", side="l"), 0, "C", len=1.3), 0, "C", 3, len=1.1), 0, "CH3", len=1.3), "C4H6", "CC#CC")
    p.row([yne(), To("H_{2}, Lindlar's catalyst", w=170), mk("cis-but-2-ene", alkene("CH3", "H", "CH3", "H"), "C4H8", "C/C=C\\C")], gap=20, space=24)
    return p.row([yne(), To("Na in liquid NH_{3}", w=170), mk("trans-but-2-ene", alkene("CH3", "H", "H", "CH3"), "C4H8", "C/C=C/C")], gap=20)

def prop(m, at=(0, 0)):
    a = m.atom("CH3", at=at, side="l"); b = m.go(a, 0, "CH", len=1.4); c = m.go(b, 0, "CH2", 2, len=1.5, side="r"); m.a[c]["side"] = "r"; return a, b, c
BRM = dict(q=-1, lp=[0, 90, 180, 270], qat=45)
@fig
def markov():
    p = Page("markov", OUT)
    def s1(m):
        a, b, c = prop(m); h = m.atom("H", at=(2.9, 1.55)); x = m.go(h, 0, "Br", len=1.5)
        m.push(("b", b, c), ("a", h), bend=.3, via=c); m.push(("b", h, x), ("a", x), bend=.6)
    def cat(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "CH", len=1.4, q=1, qat=90); m.go(b, 0, "CH3", len=1.4)
    p.say("Step 1 (slow): the π pair takes the proton; H joins the end carbon", 14, BLUE)
    p.row([mk(None, s1, "C3H7Br", "CC=C.Br", gives="C[CH+]C.[Br-]"), To("slow"), mk("2° cation", cat, "C3H7", "C[CH+]C", q=1), Plus(), mk(None, lambda m: m.atom("Br", **BRM), "Br", "[Br-]", q=-1)], gap=16, space=24)
    def s2(m):
        a = m.atom("CH3", side="l"); b = m.go(a, 0, "CH", len=1.4, q=1, qat=310); m.go(b, 0, "CH3", len=1.4); x = m.atom("Br", at=(1.4, 1.9), q=-1, lp=[0, 90, 180, 270], qat=45); m.push(("lp", x, 270), ("a", b), bend=.35)
    def pr(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "CH", len=1.4); m.go(b, 0, "CH3", len=1.4); m.go(b, 90, "Br", len=1.2)
    p.say("Step 2 (fast): bromide joins the plus", 14, BLUE)
    return p.row([mk(None, s2, "C3H7Br", "C[CH+]C.[Br-]", gives="CC(Br)C"), To("fast"), mk("2-bromopropane", pr, "C3H7Br", "CC(Br)C")], gap=20)

@fig
def markov_energy():
    p = Page("markov_energy", OUT); cv = Canvas(); w, h = 400, 190
    ways = {"1": (BLUE, [(0, .22), (.30, .74), (.50, .52), (.68, .62), (1, .02)]), "2": (RED, [(0, .22), (.30, .95), (.50, .80), (.68, .86), (1, .05)])}
    assert ways["1"][1][1][1] < ways["2"][1][1][1] and ways["1"][1][2][1] < ways["2"][1][2][1]            # lower cation, lower barrier
    cv.line((-10, -10), (w + 10, -10), INK, 1.8); cv.line((-10, -10), (-10, h + 14), INK, 1.8)
    for col, pts in ways.values():
        P = [(x * w, e * h) for x, e in pts]; path = [P[0]]
        for a, b in zip(P, P[1:]): path += [(a[0] + (b[0] - a[0]) * .5, a[1]), (a[0] + (b[0] - a[0]) * .5, b[1]), b]
        cv.path(path, col, 2.6)
    cv.text((.5 * w, .80 * h - 13), "CH_{3}CH_{2}CH_{2}^{+} (1°)", 13, RED); cv.text((.5 * w, .52 * h - 13), "CH_{3}CH^{+}CH_{3} (2°)", 13, BLUE)
    cv.text((0, .22 * h - 15), "propene + HBr", 13, INK, "start"); cv.text((w + 14, .05 * h + 7), "1-bromopropane", 13, RED, "start"); cv.text((w + 14, .02 * h - 9), "2-bromopropane", 13, BLUE, "start")
    cv.text((w * .4, -28), "progress of reaction", 13); cv.text((-14, h + 24), "energy", 13, INK, "start")
    return p.add(cv)

@fig
def peroxide():
    p = Page("peroxide", OUT)
    def line(specs, rad=None, br=None, dbl=None):
        def b(m):
            ids = [m.atom(specs[0], side="l", rad=rad == 0, qat=90)]
            for k, s in enumerate(specs[1:], 1): ids.append(m.go(ids[-1], 0, s, 2 if dbl == k else 1, len=1.45, rad=rad == k, qat=90)); m.a[ids[-1]]["side"] = "r"
            if br is not None: m.go(ids[br], 270, "Br", len=1.1)
        return b
    br = lambda: mk(None, lambda m: m.atom("Br", rad=True, qat=90), "Br", "[Br]")
    p.say("Br• adds to the end carbon: a 2° radical is left (preferred)", 14, GREEN, bold=True)
    p.row([br(), Plus(), mk(None, line(["CH3", "CH", "CH2"], dbl=2), "C3H6", "CC=C"), To(), mk("2° radical", line(["CH3", "CH", "CH2", "Br"], rad=1), "C3H6Br", "C[CH]CBr")], gap=16, space=20)
    p.say("Br• adds to the middle carbon: a 1° radical is left (hardly happens)", 14, RED, bold=True)
    p.row([br(), Plus(), mk(None, line(["CH3", "CH", "CH2"], dbl=2), "C3H6", "CC=C"), To(), mk("1° radical", line(["CH3", "CH", "CH2"], rad=2, br=1), "C3H6Br", "CC(Br)[CH2]")], gap=16, space=20)
    p.say("The 2° radical takes H from HBr and sets a new Br• free", 14, BLUE, bold=True)
    return p.row([mk(None, line(["CH3", "CH", "CH2", "Br"], rad=1), "C3H6Br", "C[CH]CBr"), Plus(), mk(None, line(["H", "Br"]), "HBr", "Br"), To(), mk("1-bromopropane", line(["CH3", "CH2", "CH2", "Br"]), "C3H7Br", "CCCBr"), Plus(), br()], gap=14)

def bromonium(m, me=False, qat=0):
    """The three-membered ring with Br plus on top; carbons written out."""
    a = m.atom("CH" if me else "CH2", at=(0, 0), side="l"); b = m.atom("CH2", at=(1.5, 0), side="r"); x = m.atom("Br", at=(.75, 1.25), q=1, lp=[60, 120], qat=qat)
    m.bond(a, b); m.bond(a, x); m.bond(b, x); return a, b, x
@fig
def bromine_add():
    p = Page("bromine_add", OUT)
    def s1(m):
        a = m.atom("CH2", side="l"); b = m.go(a, 0, "CH2", 2, len=1.5, side="r"); m.a[b]["side"] = "r"
        x = m.atom("Br", at=(.75, 1.7), lp=[0, 180, 225]); y = m.go(x, 90, "Br", len=1.4)
        m.push(("b", a, b), ("a", x), bend=-.35, via=b); m.push(("lp", x, 225), ("a", a), bend=.35); m.push(("b", x, y), ("a", y), bend=-.7)
    p.say("Step 1: the π pair attacks bromine; the same Br closes a ring, Br^{−} leaves", 14, BLUE)
    p.row([mk(None, s1, "C2H4Br2", "C=C.BrBr", gives="C1C[Br+]1.[Br-]"), To(), mk("bromonium ion", bromonium, "C2H4Br", "C1C[Br+]1", q=1), Plus(), mk(None, lambda m: m.atom("Br", **BRM), "Br", "[Br-]", q=-1)], gap=18, space=24)
    def s2(m):
        a, b, x = bromonium(m, qat=180); y = m.atom("Br", at=(2.1, -1.8), q=-1, lp=[0, 90, 180, 270], qat=315); m.push(("lp", y, 90), ("a", b), bend=.3); m.push(("b", b, x), ("a", x), bend=-.6)
    def pr(m): a = m.atom("CH2", side="l"); b = m.go(a, 0, "CH2", len=1.6, side="r"); m.a[b]["side"] = "r"; m.go(a, 90, "Br", len=1.2); m.go(b, 270, "Br", len=1.2)
    p.say("Step 2: Br^{−} attacks from the side opposite to the ring bromine", 14, BLUE)
    return p.row([mk(None, s2, "C2H4Br2", "C1C[Br+]1.[Br-]", gives="BrCCBr"), To(), mk("1,2-dibromoethane:\nthe two Br came from opposite sides", pr, "C2H4Br2", "BrCCBr")], gap=24)

@fig
def ozonide():
    p = Page("ozonide", OUT)
    def oz(m): r = m.ring(5, specs={0: "O", 1: "CH2", 2: "O", 3: "O", 4: "C"}, r=1.05); m.a[r[1]]["side"] = "r"; m.go(r[4], 145, "CH3", side="l", len=1.1); m.go(r[4], 215, "CH3", side="l", len=1.1)
    def al(m): a = m.atom("C"); m.go(a, 120, "CH3", side="l"); m.go(a, 240, "CH3", side="l"); m.go(a, 0, "CH2", 2, len=1.4)
    def ke(m): a = m.atom("C"); m.go(a, 120, "CH3", side="l"); m.go(a, 240, "CH3", side="l"); m.go(a, 0, "O", 2, len=1.2)
    def me(m): m.go(m.atom("O"), 0, "CH2", 2, len=1.3)
    return p.row([mk("2-methylpropene", al, "C4H8", "CC(C)=C"), To("O_{3}"), mk("ozonide", oz, "C4H8O3", "CC1(C)OCOO1"), To("Zn, H_{2}O"), mk("propanone", ke, "C3H6O", "CC(C)=O"), Plus(), mk("methanal", me, "CH2O", "C=O")], gap=14)


# ------------------------------------------------------------------------------- alkynes
@fig
def ethyne():
    p = Page("ethyne", OUT); cv = Canvas(); a, b = (0, 0), (92, 0)
    ellipse(cv, (46, 40), 64, 14, "#f48fb1", 1, "#fce4ec"); ellipse(cv, (46, -40), 64, 14, "#f48fb1", 1, "#fce4ec")
    for q in (a, b):
        lobe(cv, q, 90, 60, 30, PINK); lobe(cv, q, 270, 60, 30, PINK); lobe(cv, q, 25, 40, 22, SKY); lobe(cv, q, 205, 40, 22, SKY)
    cv.line((10, 0), (82, 0), INK, 2.4); cv.line((-10, 0), (-62, 0), INK, 2.4); cv.line((102, 0), (154, 0), INK, 2.4)
    for q, t in ((a, "C"), (b, "C"), ((-72, 0), "H"), ((164, 0), "H")): cv.text(q, t, 16, bold=True)
    cv.text((46, -80), "pink pair: one π bond. blue pair, at right angles to it: the second π bond", 13)
    p.add(cv, space=20)
    c2 = Canvas(); s = 1.1; xs = [0, 106 * s, 226 * s, 332 * s]
    for i, t in enumerate("HCCH"): c2.text((xs[i], 0), t, 16, bold=True)
    c2.line((xs[0] + 10, 0), (xs[1] - 10, 0), INK, 2); c2.line((xs[2] + 10, 0), (xs[3] - 10, 0), INK, 2)
    for o in (-4, 0, 4): c2.line((xs[1] + 10, o), (xs[2] - 10, o), INK, 2)
    c2.text(((xs[1] + xs[2]) / 2, 17), "120 pm", 13, RED); c2.text((xs[1], -20), "180°", 13, BLUE); c2.text((xs[2], -20), "180°", 13, BLUE)
    return p.add(c2)

@fig
def alkyne_hbr():
    p = Page("alkyne_hbr", OUT)
    def yne(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "C", len=1.3); m.go(b, 0, "CH", 3, len=1.2)
    def ene(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "C", len=1.3); m.go(b, 0, "CH2", 2, len=1.3); m.go(b, 90, "Br", len=1.1)
    def gem(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "C", len=1.3); m.go(b, 0, "CH3", len=1.3); m.go(b, 90, "Br", len=1.1); m.go(b, 270, "Br", len=1.1)
    return p.row([mk("propyne", yne, "C3H4", "CC#C"), To("HBr"), mk("2-bromopropene", ene, "C3H5Br", "CC(Br)=C"), To("HBr"), mk("2,2-dibromopropane", gem, "C3H6Br2", "CC(Br)(Br)C")], gap=16)

@fig
def enol():
    p = Page("enol", OUT)
    def yne(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "C", len=1.3); m.go(b, 0, "CH", 3, len=1.2)
    def en(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "C", len=1.3); m.go(b, 0, "CH2", 2, len=1.3); m.go(b, 90, "OH", len=1.1, side="r")
    def ke(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "C", len=1.3); m.go(b, 0, "CH3", len=1.3); m.go(b, 90, "O", 2, len=1.1, side=0)
    return p.row([mk("propyne", yne, "C3H4", "CC#C"), To("H_{2}O, Hg^{2+}/H^{+}", "333 K"), mk("enol: OH on a C=C\n(cannot be kept)", en, "C3H6O", "CC(O)=C"), To("H moves", "over"), mk("propanone", ke, "C3H6O", "CC(C)=O")], gap=14)

@fig
def trimer():
    p = Page("trimer", OUT)
    def three(m):
        r = [step((0, 0), 90 - 60 * k, 1.25) for k in range(6)]
        for k in (0, 2, 4):
            a = m.atom("CH", at=r[k], side="r" if k == 2 else "l"); b = m.atom("CH", at=r[k + 1], side="r" if k + 1 in (1, 2) else "l"); m.bond(a, b, 3)
    return p.row([mk("three ethyne molecules", three, "C6H6", "C#C.C#C.C#C"), To("red-hot iron tube", "873 K"), mk("benzene", lambda m: m.benzene(), "C6H6", "c1ccccc1")], gap=26)


# ------------------------------------------------------------------------------- benzene
@fig
def arenes():
    p = Page("arenes", OUT); w = 150
    def bi(m): r = m.ring(6, double=(0, 2, 4), start=0); m.aryl(r[0], 0)
    p.grid([[ph("methylbenzene\n(toluene)", {0: "CH3"}, "C7H8", "Cc1ccccc1"), mk("naphthalene", lambda m: fused(m, [(0, 0), (1, 0)]), "C10H8", "c1ccc2ccccc2c1"), mk("biphenyl", bi, "C12H10", "c1ccc(cc1)c1ccccc1")]], 165, space=22)
    return p.grid([[ph("1,2-dimethylbenzene\n(o-xylene)", {0: "CH3", 1: "CH3"}, "C8H10", "Cc1ccccc1C"), ph("1,3-dimethylbenzene\n(m-xylene)", {0: "CH3", 2: "CH3"}, "C8H10", "Cc1cccc(C)c1"), ph("1,4-dimethylbenzene\n(p-xylene)", {0: "CH3", 3: "CH3"}, "C8H10", "Cc1ccc(C)cc1")]], 165)

@fig
def kekule():
    p = Page("kekule", OUT)
    p.say("If the double bonds stood still, there would be two 1,2-dibromobenzenes", 14, RED, bold=True)
    p.row([ph("C=C between the two C–Br", {0: "Br", 1: "Br"}, "C6H4Br2", "Brc1ccccc1Br"), Say("and"), ph("C–C between the two C–Br", {0: "Br", 1: "Br"}, "C6H4Br2", "Brc1ccccc1Br", (1, 3, 5))], gap=40, space=24)
    p.say("Benzene is one molecule, the hybrid of the two", 14, GREEN, bold=True)
    h = Mol(); h = Canvas(); ps = [step((0, 0), 90 - 60 * j, L) for j in range(6)]
    for j in range(6): h.line(ps[j], ps[(j + 1) % 6], INK, 2)
    h.circle((0, 0), L * .58, INK, 2)
    class Hy:
        cap = "hybrid"; capsize = 14; capcolor = INK
        def draw(self): return h
    return p.row([ph(None, {}, "C6H6", "c1ccccc1"), Res(), ph(None, {}, "C6H6", "c1ccccc1", (1, 3, 5)), Say("="), Hy()], gap=22)

@fig
def benzene_orb():
    p = Page("benzene_orb", OUT); cv = Canvas()
    for x0, cloud in ((0, False), (300, True)):
        P = [(x0 + 70 * math.cos(math.radians(60 * k + 30)), 24 * math.sin(math.radians(60 * k + 30))) for k in range(6)]
        if cloud:
            for y, c, f in ((38, "#f48fb1", "#fce4ec"), (-38, "#f48fb1", "#fce4ec")): ellipse(cv, (x0, y), 84, 26, c, 1.4, f); ellipse(cv, (x0, y), 38, 10, c, 1.4, "#ffffff")
        for j in range(6): cv.line(P[j], P[(j + 1) % 6], INK, 2.4)
        if not cloud:
            for q in sorted(P, key=lambda q: -q[1]): lobe(cv, q, 90, 50, 24, PINK); lobe(cv, q, 270, 50, 24, PINK)
        for q in P: cv.circle(q, 3, INK, 1, INK)
        cv.text((x0, -94), "a ring of rings: π cloud above and below" if cloud else "six p orbitals, all upright", 13)
    return p.add(cv)

HYD = [("cyclohexene\n(one C=C)", 120, None), ("cyclohexa-1,3-diene\n(two C=C)", 232, 240), ("benzene", 208, 360)]
@fig
def hydrogenation():
    """Heat given out per mole on hydrogenation to cyclohexane: measured (solid) and expected from n x 120 (dashed)."""
    p = Page("hydrogenation", OUT); cv = Canvas(); s = .5
    cv.line((-20, 0), (440, 0), INK, 1.8)
    for k, (name, got, want) in enumerate(HYD):
        x = 40 + 150 * k
        if want: cv.poly([(x, 0), (x + 60, 0), (x + 60, want * s), (x, want * s)], "#ffffff", GREY, 1.5); cv.text((x + 30, want * s + 10), f"expected {want}", 13, GREY)
        cv.poly([(x + 6, 0), (x + 54, 0), (x + 54, got * s), (x + 6, got * s)], SAND if k < 2 else "#a5d6a7", INK, 1.2)
        cv.text((x + 30, got * s - 12), str(got), 14, INK, "middle", True)
        for j, t in enumerate(name.split("\n")): cv.text((x + 30, -15 - 16 * j), t, 13)
    x = 40 + 300 + 72; arrow(cv, (x, 284 * s), (x, 360 * s), RED, 1.6); arrow(cv, (x, 284 * s), (x, 208 * s), RED, 1.6); cv.text((x + 6, 284 * s), f"{360 - 208}", 14, RED, "start", True)
    p.add(cv); return p.say("heat given out / kJ mol^{−1}", 13)

@fig
def aromatic():
    p = Page("aromatic", OUT); w = 170
    def c7(m): r = m.ring(7, double=(1, 3, 5)); m.a[r[0]].update(q=1, qat=90)
    def cp(m): r = m.ring(5, double=(1, 3)); m.a[r[0]].update(q=-1, qat=90)
    p.grid([[mk("benzene\n6 π electrons", lambda m: m.benzene(), "C6H6", "c1ccccc1"), mk("cyclopentadienyl anion\n6 π electrons", cp, "C5H5", "[CH-]1C=CC=C1", q=-1), mk("cycloheptatrienyl cation\n6 π electrons", c7, "C7H7", "[CH+]1C=CC=CC=C1", q=1)]], w, space=22)
    return p.grid([[mk("naphthalene\n10 π electrons", lambda m: fused(m, [(0, 0), (1, 0)]), "C10H8", "c1ccc2ccccc2c1"), mk("anthracene\n14 π electrons", lambda m: fused(m, [(0, 0), (1, 0), (2, 0)]), "C14H10", "c1ccc2cc3ccccc3cc2c1"),
                    mk("phenanthrene\n14 π electrons", lambda m: fused(m, [(0, 0), (1, 0), (1.5, 1)]), "C14H10", "c1ccc2c(c1)ccc1ccccc12")]], 200)

@fig
def nitronium():
    p = Page("nitronium", OUT)
    def nitro(m, o, dots=()): n = m.go(o, 0, "N", q=1, qat=90, len=1.3); m.go(n, 35, "O", 2, side=0, len=1.1); y = m.go(n, 325, "O", q=-1, qat=10, len=1.3 if dots else 1.1, lp=list(dots)); return n, y
    def s1(m):
        s = m.atom("SO3H", side="l"); o1 = m.go(s, 0, "O", len=1.3, lp=[90, 270]); h = m.go(o1, 0, "H", len=1.2); o = m.atom("OH", at=(4.6, 0), lp=[180, 270], side="r"); m.a[o]["side"] = "l"
        n, y = nitro(m, o); m.push(("lp", o, 180), ("a", h), bend=-.5); m.push(("b", o1, h), ("a", o1), bend=-.7)
    def pn(m, arrows):
        o = m.atom("OH2", q=1, lp=[270], qat=90, side="l"); n, y = nitro(m, o, (55, 235, 325) if arrows else ())
        if arrows: m.push(("b", o, n), ("a", o), bend=.7); m.push(("lp", y, 235), ("b", n, y), bend=.5)
    def hs(m): s = m.atom("SO3H", side="l"); m.go(s, 0, "O", q=-1, len=1.3, lp=[0, 90, 270], qat=45)
    p.say("Sulphuric acid gives a proton to the –OH of nitric acid", 14, BLUE)
    p.row([mk(None, s1, "H3NSO7", "OS(=O)(=O)O.O[N+](=O)[O-]", gives="OS(=O)(=O)[O-].[OH2+][N+](=O)[O-]"), To(back=True), mk(None, lambda m: pn(m, False), "H2NO3", "[OH2+][N+](=O)[O-]", q=1), Plus(), mk(None, hs, "HSO4", "OS(=O)(=O)[O-]", q=-1)], gap=14, space=24)
    p.say("Water leaves with the bond pair; the nitronium ion is left", 14, BLUE)
    return p.row([mk(None, lambda m: pn(m, True), "H2NO3", "[OH2+][N+](=O)[O-]", q=1, gives="O.O=[N+]=O"), To(back=True), mk("nitronium ion", lambda m: (lambda n: (m.go(n, 180, "O", 2, len=1.3), m.go(n, 0, "O", 2, len=1.3)))(m.atom("N", q=1, qat=90)), "NO2", "O=[N+]=O", q=1), Plus(), mk(None, lambda m: m.atom("OH2", side="l"), "H2O", "O")], gap=18)

@fig
def acylium():
    p = Page("acylium", OUT)
    def a(m, st):
        x = m.atom("CH3", side="l"); c = m.go(x, 0, "C", len=1.35, q=1 - st, qat=90); o = m.go(c, 0, "O", 2 + st, len=1.3, side=0, q=st, lp=[90, 270] if st == 0 else [0], qat=90 if st else None)
        if st == 0: m.push(("lp", o, 270), ("b", c, o), bend=.8)
    return p.row([mk(None, lambda m: a(m, 0), "C2H3O", "C[C+]=O", q=1, gives="CC#[O+]"), Res(), mk("every atom has an octet", lambda m: a(m, 1), "C2H3O", "CC#[O+]", q=1)], gap=20)

def arsmi(plus, e, subs):
    """SMILES of the arenium ion drawn by arenium()."""
    dbl = {1: (2, 4), 3: (1, 4), 5: (1, 3)}[plus]; s = f"C1({e})"
    for k in range(1, 6):
        g = subs.get(k); at = ("[C+]" if g else "[CH+]") if k == plus else "C"; s += ("=" if k - 1 in dbl else "") + at + ("1" if k == 5 else "") + (f"({g})" if g else "")
    return s
SM = {"CH3": "C", "NO2": NN, "Cl": "Cl", "OCH3": "OC", "Br": "Br", "D": "[2H]"}
def arenium(plus, e="Br", subs=None, arrow_=False, cap=None, good=None, esmi=None, capcolor=INK):
    """Arenium ion: sp3 carbon at the top with H and e; plus on corner 1, 3 or 5; subs {corner: group}."""
    subs = subs or {}; m = Mol(cap=cap, capsize=13, capcolor=capcolor); r = m.ring(6, double={1: (2, 4), 3: (1, 4), 5: (1, 3)}[plus])
    m.go(r[0], 120, "H", side="l"); m.go(r[0], 60, e, side="r"); has = plus in subs
    m.a[r[plus]].update(q=1, qat={1: 330 if has else 30, 3: 215 if has else 270, 5: 150}[plus])
    for k, g in subs.items(): m.go(r[k], 90 - 60 * k, g, side="r")
    if good: m.spot(r[plus], good, 11)
    nx = {1: (2, 3, 1), 3: (4, 5, 3)}.get(plus)
    if arrow_ and nx: j, k, i = (r[n] for n in nx); m.push(("b", j, k), ("b", i, j), bend=.6)
    f = {"C": 6, "H": 6 - len(subs)}
    for g in [e, *subs.values()]:
        for t, n in {"CH3": [("C", 1), ("H", 3)], "NO2": [("N", 1), ("O", 2)], "Cl": [("Cl", 1)], "Br": [("Br", 1)], "OCH3": [("O", 1), ("C", 1), ("H", 3)]}[g]: f[t] = f.get(t, 0) + n
    ss = {k: SM[g] for k, g in subs.items()}
    return m.done("".join(f"{t}{n}" for t, n in f.items()), q=1, smiles=arsmi(plus, SM[e], ss), gives=arsmi({1: 3, 3: 5}[plus], SM[e], ss) if m.arrows else None)

@fig
def se_mech():
    p = Page("se_mech", OUT)
    def s1(m):
        r, _ = m.benzene(); n = m.atom("NO2", at=(1.9, 2.0), q=0)
    p.say("Slow step: the ring gives a π pair to NO_{2}^{+}. The ring is no longer aromatic, the plus is shared by three carbons", 14, BLUE)
    p.row([ph(None, {}, "C6H6", "c1ccccc1"), Plus(), Say("NO_{2}^{+}"), To("slow"), Open(110), arenium(1, "NO2", arrow_=True), Res(28), arenium(3, "NO2", arrow_=True), Res(28), arenium(5, "NO2"), Close(110, "")], gap=9, space=24)
    def s2(m):
        r = m.ring(6, double=(2, 4)); h = m.go(r[0], 120, "H", side="l"); m.go(r[0], 60, "NO2", side="r"); m.a[r[1]].update(q=1, qat=30); m.push(("b", r[0], h), ("b", r[0], r[1]), bend=-.55)
    p.say("Fast step: H^{+} is taken away by HSO_{4}^{−}; its bond pair returns to the ring", 14, BLUE)
    return p.row([mk(None, s2, "C6H6NO2", arsmi(1, NN, {}), q=1, gives=f"[H+].{NN}c1ccccc1".replace(f"{NN}c", "O=[N+]([O-])c")), To("fast", "− H^{+}"), ph("nitrobenzene", {0: "NO2"}, "C6H5NO2", "O=[N+]([O-])c1ccccc1")], gap=20)

@fig
def se_energy():
    p = Page("se_energy", OUT); cv = Canvas(); w, h = 400, 180
    sub = [(0, .40), (.30, .95), (.52, .70), (.70, .80), (1, .10)]; add = [(.52, .70), (.70, .86), (1, .52)]
    assert add[-1][1] > sub[0][1] > sub[-1][1]                                       # addition would end above the start, substitution below it
    cv.line((-10, -8), (w + 10, -8), INK, 1.8); cv.line((-10, -8), (-10, h + 14), INK, 1.8)
    for pts, col, da in ((sub, BLUE, None), (add, RED, "5 5")):
        P = [(x * w, e * h) for x, e in pts]; path = [P[0]]
        for a, b in zip(P, P[1:]): path += [(a[0] + (b[0] - a[0]) * .5, a[1]), (a[0] + (b[0] - a[0]) * .5, b[1]), b]
        cv.path(path, col, 2.6, da)
    cv.text((0, .40 * h - 13), "benzene + E^{+}", 13, INK, "start"); cv.text((.51 * w, .70 * h - 13), "arenium ion", 13); cv.text((w + 14, .10 * h), "substitution:\u00a0ring kept", 13, BLUE, "start"); cv.text((w + 14, .52 * h), "addition:\u00a0ring lost", 13, RED, "start")
    cv.text((w * .4, -26), "progress of reaction", 13); cv.text((-14, h + 24), "energy", 13, INK, "start")
    return p.add(cv)

def directing(name, g, mark, notes):
    p = Page(name, OUT)
    for pos, k, title in (("ortho", 1, "ortho"), ("meta", 2, "meta"), ("para", 3, "para")):
        row = [Say(title, 15, INK, True)]
        for n, pl in enumerate((1, 3, 5)):
            if n: row.append(Res(28))
            row.append(arenium(pl, "NO2", {k: g}, good=mark if pl == k else None))
        p.row(row, gap=16, space=14)
    for t, c in notes: p.say(t, 13, c)
    return p
@fig
def direct_ch3(): return directing("direct_ch3", "CH3", "#a5d6a7", [("green: the plus sits on the carbon that holds CH_{3} (a 3° cation, the best structure)", GREEN)])
@fig
def direct_no2(): return directing("direct_no2", "NO2", "#ef9a9a", [("red: the plus sits next to the plus on nitrogen (the worst structure)", RED)])

@fig
def direct_cl():
    """Para attack on chlorobenzene and the extra structure in which Cl shares a lone pair."""
    p = Page("direct_cl", OUT)
    def s(m, st):
        r = m.ring(6, double=(1, 4)); m.go(r[0], 120, "H", side="l"); m.go(r[0], 60, "NO2", side="r")
        x = m.go(r[3], 270, "Cl", 1 + st, side=0, q=st, lp=[0, 180, 270] if st == 0 else [225, 315], qat=0 if st else None, len=1.4)
        if st == 0: m.a[r[3]].update(q=1, qat=215); m.push(("lp", x, 0), ("b", r[3], x), bend=-.5)
    a, b = arsmi(3, NN, {3: "Cl"}), f"C1({NN})C=CC(=[Cl+])C=C1"
    return p.row([mk("attack at para: plus on C–Cl", lambda m: s(m, 0), "C6H5ClNO2", a, q=1, gives=b), Res(), mk("Cl lends a lone pair:\nevery atom has an octet", lambda m: s(m, 1), "C6H5ClNO2", b, q=1)], gap=24)

@fig
def ese_products():
    p = Page("ese_products", OUT); w = 132
    return p.grid([[ph("nitration:\nnitrobenzene", {0: "NO2"}, "C6H5NO2", "O=[N+]([O-])c1ccccc1"), ph("halogenation:\nchlorobenzene", {0: "Cl"}, "C6H5Cl", "Clc1ccccc1"), ph("sulphonation:\nbenzenesulphonic acid", {0: "SO3H"}, "C6H6O3S", "OS(=O)(=O)c1ccccc1"),
                    ph("alkylation:\ntoluene", {0: "CH3"}, "C7H8", "Cc1ccccc1"), ph("acylation:\nacetophenone", {0: "COCH3"}, "C8H8O", "CC(=O)c1ccccc1")]], 150)

@fig
def additions():
    p = Page("additions", OUT)
    p.row([ph(None, {}, "C6H6", "c1ccccc1"), To("3H_{2}, Ni, heat", w=120), mk("cyclohexane", lambda m: m.ring(6), "C6H12", "C1CCCCC1")], gap=22, space=22)
    def bhc(m): r = m.ring(6); [m.go(r[k], 90 - 60 * k, "Cl") for k in range(6)]
    return p.row([ph(None, {}, "C6H6", "c1ccccc1"), To("3Cl_{2}, UV", "500 K", w=120), mk("benzene hexachloride, C_{6}H_{6}Cl_{6}", bhc, "C6H6Cl6", "ClC1C(Cl)C(Cl)C(Cl)C(Cl)C1Cl")], gap=22)

@fig
def propyl_shift():
    p = Page("propyl_shift", OUT)
    def a(m):
        x = m.atom("CH3", side="l"); c = m.go(x, 0, "CH", len=1.5); y = m.go(c, 0, "CH2", len=1.6, q=1, qat=50); m.a[y]["side"] = "r"; m.a[c]["side"] = "r"; h = m.go(c, 90, "H", len=1.1); m.push(("b", c, h), ("a", y), bend=.5, via=h)
    def b(m): x = m.atom("CH3", side="l"); c = m.go(x, 0, "CH", len=1.5, q=1, qat=90); m.go(c, 0, "CH3", len=1.6)
    def cu(m): r, _ = m.benzene(); c = m.go(r[1], 30, "CH", side="r"); m.go(c, 90, "CH3", side="r"); m.go(c, -30, "CH3", side="r", len=1.3)
    return p.row([mk("1° (would form)", a, "C3H7", "CC[CH2+]", q=1, gives="C[CH+]C"), To("H^{−} shift"), mk("2° (more stable)", b, "C3H7", "C[CH+]C", q=1), To("benzene", "− H^{+}"), mk("2-phenylpropane\n(cumene)", cu, "C9H12", "CC(C)c1ccccc1")], gap=14)

@fig
def pah():
    p = Page("pah", OUT)
    return p.row([mk("1,2-benzanthracene", lambda m: fused(m, [(0, 0), (1, 0), (2, 0), (2.5, 1)]), "C18H12", "c1ccc2cc3c(ccc4ccccc43)cc2c1"), mk("1,2-benzpyrene", lambda m: fused(m, [(0, 0), (1, 0), (.5, 1), (.5, -1), (1, 2)]), "C20H12", "c1ccc2c(c1)cc1ccc3cccc4ccc2c1c34"),
                  mk("1,2,5,6-dibenzanthracene", lambda m: fused(m, [(0, 0), (1, 0), (2, 0), (2.5, 1), (-.5, -1)]), "C22H14", "c1ccc2c(c1)ccc1cc3c(ccc4ccccc43)cc12")], gap=34)


# ------------------------------------------------------------------------------- JEE part
@fig
def shift():
    """HCl and 3-methylbut-1-ene: hydride shift from the 2 degree to the 3 degree cation."""
    p = Page("shift", OUT)
    def a(m):
        c = m.atom("C"); m.go(c, 180, "CH3", side="l"); m.go(c, 270, "CH3", side="r"); h = m.go(c, 90, "H"); d = m.go(c, 0, "CH", len=1.5, q=1, qat=50); m.go(d, 0, "CH3", len=1.4); m.push(("b", c, h), ("a", d), bend=.5, via=h)
    def b(m): c = m.atom("C", q=1, qat=90); m.go(c, 180, "CH3", side="l"); m.go(c, 270, "CH3", side="r"); d = m.go(c, 0, "CH2", len=1.4); m.go(d, 0, "CH3", len=1.6)
    def x(m): c = m.atom("C"); m.go(c, 90, "Cl"); m.go(c, 180, "CH3", side="l"); m.go(c, 270, "CH3", side="r"); d = m.go(c, 0, "CH2", len=1.4); m.go(d, 0, "CH3", len=1.6)
    return p.row([mk("2° cation, first formed", a, "C5H11", "CC(C)[CH+]C", q=1, gives="C[C+](C)CC"), To("H^{−} shift"), mk("3° cation", b, "C5H11", "C[C+](C)CC", q=1), To("Cl^{−}"), mk("2-chloro-2-methylbutane", x, "C5H11Cl", "CC(C)(Cl)CC")], gap=14)

@fig
def allyl_radical():
    p = Page("allyl_radical", OUT)
    def a(m, st):
        x = m.atom("CH2", side="l", rad=st == 1, qat=90); y = m.go(x, 30, "CH", 2 - st, len=1.35, side=0); z = m.go(y, -30, "CH2", 1 + st, len=1.35, side=0, rad=st == 0, qat=90); m.a[z]["side"] = "r"
    def bz(m, st):
        if st == 0: r, _ = m.benzene(); x = m.go(r[0], 90, "CH2", rad=True, qat=90); m.a[x]["side"] = "r"
        else: r = m.ring(6, double=(1, 4) if st == 2 else (2, 4)); x = m.go(r[0], 90, "CH2", 2, side=0); m.a[x]["side"] = "r"; m.a[r[3 if st == 2 else 1]].update(rad=True, qat=270 if st == 2 else 30)
    p.row([mk("allyl radical", lambda m: a(m, 0), "C3H5", "C=C[CH2]"), Res(), mk("the same, turned round", lambda m: a(m, 1), "C3H5", "[CH2]C=C")], space=24)
    return p.row([mk("benzyl radical", lambda m: bz(m, 0), "C7H7", "[CH2]c1ccccc1"), Res(), mk("on ortho", lambda m: bz(m, 1), "C7H7", "C=C1[CH]C=CC=C1"), Res(), mk("on para", lambda m: bz(m, 2), "C7H7", "C=C1C=C[CH]C=C1")], gap=22)

@fig
def halohydrin():
    p = Page("halohydrin", OUT)
    def s(m):
        a, b, x = bromonium(m, True); m.go(a, 200, "CH3", side="l", len=1.35); o = m.atom("OH2", at=(-.2, -1.75), lp=[90, 270], side="l"); m.push(("lp", o, 90), ("a", a), bend=-.3); m.push(("b", a, x), ("a", x), bend=.6)
    def e(m): a = m.atom("CH3", side="l"); b = m.go(a, 0, "CH", len=1.4); c = m.go(b, 0, "CH2", len=1.4); m.go(c, 0, "Br", len=1.6); m.go(b, 270, "OH", len=1.2, side="r")
    return p.row([mk("water attacks the carbon that\nbears more of the plus", s, "C3H8OBr", "CC1C[Br+]1.O", q=1, gives="CC([OH2+])CBr"), To("", "− H^{+}"), mk("1-bromopropan-2-ol", e, "C3H7BrO", "CC(O)CBr")], gap=24)

DIB = ("C[C@@H](Br)[C@@H](C)Br", "C[C@H](Br)[C@H](C)Br", "C[C@H](Br)[C@@H](C)Br")
@fig
def dibromide():
    """2,3-dibromobutane, both Br turned upwards: the mirror pair (from cis) and the meso form (from trans)."""
    p = Page("dibromide", OUT); a, b = Page(p.name, OUT), Page(p.name, OUT)
    def f(lw, rw, plane=False):
        def g(m):
            x = m.atom("C"); y = m.go(x, 0, "C", len=1.9); m.go(x, 100, "Br", side="l"); m.go(y, 80, "Br", side="r")
            for c, w, st in ((x, (212, 258), lw), (y, (328, 282), rw)):
                for d, t in zip(w, ("CH3", "H") if st else ("H", "CH3")): m.go(c, d, t, style="wedge" if (t == "CH3") == st else "dash", len=1.15, side="l" if d < 270 else "r")
            if plane: m.extra.append(lambda cv: cv.line((.95 * L, 1.35 * L), (.95 * L, -1.6 * L), RED, 1.6, "6 5"))
        return g
    a.say("from cis-but-2-ene", 14, BLUE, bold=True).row([mk(None, f(True, False), "C4H8Br2", DIB[0]), Mirror(110), mk(None, f(False, True), "C4H8Br2", DIB[1])], gap=26)
    b.say("from trans-but-2-ene", 14, BLUE, bold=True).row([mk("meso", f(True, True, True), "C4H8Br2", DIB[2])])
    return p.beside([a, b], gap=50)


# ------------------------------------------------------------------------------- exercise figures
@fig
def ex_names():
    p = Page("ex_names", OUT)
    def d(m): r, _ = m.benzene(); c = m.go(r[1], 30); c = m.go(c, -30); c = m.go(c, 30); m.go(c, -30, "", 2)
    def c4(m): c = zig(m, 4, up=False); m.b[0]["o"] = m.b[2]["o"] = 2
    return p.row([mk("(c)", c4, "C4H6", "C=CC=C"), mk("(d)", d, "C10H12", "C=CCCc1ccccc1"), ph("(e)", {1: "CH3", 2: "OH"}, "C7H8O", "Cc1ccccc1O")], gap=60)

@fig
def hexenes():
    p = Page("hexenes", OUT)
    return p.row([mk("cis-hex-2-ene", alkene("CH3", "H", "nPr", "H"), "C6H12", "C/C=C\\CCC"), mk("trans-hex-2-ene", alkene("CH3", "H", "H", "nPr"), "C6H12", "C/C=C/CCC")], gap=70)

@fig
def not_aromatic():
    p = Page("not_aromatic", OUT)
    def a(m): r = m.ring(6, double=(1, 4)); m.go(r[0], 90, "CH2", 2, side=0); m.a[r[3]]
    return p.row([mk("(i)", a, "C7H8", "C=C1C=CCC=C1"), mk("(ii)", lambda m: m.ring(5, double=(0, 3)), "C5H6", "C1C=CC=C1"), mk("(iii)", lambda m: m.ring(8, double=(0, 2, 4, 6), start=112.5), "C8H8", "C1=CC=CC=CC=C1")], gap=60)

@fig
def convert():
    p = Page("convert", OUT); B = lambda: ph(None, {}, "C6H6", "c1ccccc1"); g = 14; W = 126
    o = "O=[N+]([O-])"
    p.row([Say("(i)"), B(), To("Br_{2}, FeBr_{3}", w=W), ph(None, {0: "Br"}, "C6H5Br", "Brc1ccccc1"), To("HNO_{3}, H_{2}SO_{4}", w=W), ph(None, {0: "Br", 3: "NO2"}, "C6H4BrNO2", f"{o}c1ccc(Br)cc1")], gap=g, space=20)
    p.row([Say("(ii)"), B(), To("HNO_{3}, H_{2}SO_{4}", w=W), ph(None, {0: "NO2"}, "C6H5NO2", f"{o}c1ccccc1"), To("Cl_{2}, FeCl_{3}", w=W), ph(None, {0: "NO2", 2: "Cl"}, "C6H4ClNO2", f"{o}c1cccc(Cl)c1")], gap=g, space=20)
    p.row([Say("(iii)"), B(), To("CH_{3}Cl, AlCl_{3}", w=W), ph(None, {0: "CH3"}, "C7H8", "Cc1ccccc1"), To("HNO_{3}, H_{2}SO_{4}", w=W), ph(None, {0: "CH3", 3: "NO2"}, "C7H7NO2", f"{o}c1ccc(C)cc1")], gap=g, space=20)
    return p.row([Say("(iv)"), B(), To("CH_{3}COCl, AlCl_{3}", w=W + 6), ph(None, {0: "COCH3"}, "C8H8O", "CC(=O)c1ccccc1")], gap=g)

@fig
def xylene_ozone():
    p = Page("xylene_ozone", OUT)
    def di(a, b):
        def f(m): x = m.atom("C"); y = m.go(x, 270, "C", len=1.2); m.go(x, 150, a, side="l"); m.go(y, 210, b, side="l"); m.go(x, 30, "O", 2, side=0); m.go(y, 330, "O", 2, side=0)
        return f
    A = lambda c: mk(c, di("CH3", "CH3"), "C4H6O2", "CC(=O)C(C)=O"); Bq = lambda c: mk(c, di("CH3", "H"), "C3H4O2", "CC(=O)C=O"); C = lambda c: mk(c, di("H", "H"), "C2H2O2", "O=CC=O")
    p.row([ph("C=C between the\ntwo C–CH_{3}", {0: "CH3", 1: "CH3"}, "C8H10", "Cc1ccccc1C"), To("O_{3}, then Zn/H_{2}O", w=130), A("butane-2,3-dione\n(1 molecule)"), Plus(), C("ethanedial\n(2 molecules)")], gap=16, space=24)
    return p.row([ph("C–C between the\ntwo C–CH_{3}", {0: "CH3", 1: "CH3"}, "C8H10", "Cc1ccccc1C", (1, 3, 5)), To("O_{3}, then Zn/H_{2}O", w=130), Bq("2-oxopropanal\n(2 molecules)"), Plus(), C("ethanedial\n(1 molecule)")], gap=16)


# ------------------------------------------------------------------------------- test figures
@fig
def t_ring_alkene():
    p = Page("t_ring_alkene", OUT)
    def b(m): r = m.ring(5, double=(0,)); a = m.go(r[0], 90); m.go(a, 30)
    return p.row([mk(None, b, "C7H12", "CCC1=CCCC1")])

@fig
def t_newman():
    p = Page("t_newman", OUT); cv = Canvas(); fa, ba = newman(cv, (0, 0), 60, ("CH_{3}", "H", "CH_{3}"), ("H", "CH_{3}", "C_{2}H_{5}"), r=34, arm=34)
    assert fa == [90, 210, 330] and ba == [30, 150, 270]
    return p.add(cv)

@fig
def t_rings():
    p = Page("t_rings", OUT)
    def b(m):
        c = m.atom("C"); m.go(c, 90, "O", 2, side=0); m.aryl(c, 210, subs={3: "CH3"}); m.aryl(c, 330)
        for ring, k, t in ((210, 5, "P"), (210, 4, "Q"), (330, 2, "R"), (330, 3, "S")):
            q = step(step((0, 0), ring, 2), ring + 180 - 60 * k, 1.38); m.note(q, t, 16, BLUE, bold=True)      # just outside corner k
    return p.row([mk(None, b, "C14H12O", "Cc1ccc(cc1)C(=O)c1ccccc1")])


SIZES = {}
for fn in FIGS: SIZES[fn.__name__] = fn().save()
if __name__ == "__main__":
    for k, (w, h) in SIZES.items(): print(f"{k:26s} {w:5.0f} x {h:5.0f}" + ("   wide" if w > 660 else ""))
