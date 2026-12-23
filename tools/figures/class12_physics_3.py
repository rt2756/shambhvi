"""Figures for class 12 physics Ch 3, Current Electricity. The circuit symbols (cell, res, cap, key, term, earth) come from class12_physics_2.py.
Every current that is written on a network is worked out here from the junction rule (solve for the potentials) and compared with the label."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *
from class12_physics_2 import cap, cell, res, key, term, earth, T16, rect, chg, sgn, METAL, DIEL, EQ

OUT = out_dir(__file__, "class12/physics/3")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
pi, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
CUR = "#c62828"
def wire(f, *ps):
    for a, b in zip(ps, ps[1:]): f.seg(a, b)
def cur(f, a, b, s=None, off=14, at=.5, L=30, loff=16, color=CUR, **kw):
    """Current arrow beside the wire a -> b, on the side given by the sign of off, with its label farther out."""
    t = dirto(a, b); m = along(add(mul(a, 1 - at), mul(b, at)), t + 90, off); f.arrow(along(m, t + 180, L / 2), along(m, t, L / 2), color=color, w=2.2, head=9)
    if s: T16(f, along(m, t + 90, math.copysign(loff, off)), s, color=color, **{"size": 15, **kw})
def meter(f, a, b, s="G", r=14):
    t = dirto(a, b); m = mul(add(a, b), .5); f.seg(a, along(m, t + 180, r)); f.seg(along(m, t, r), b); f.circle(m, r, color=INK, w=2.2); T16(f, m, s, bold=True)
def solve(A, b):
    n = len(b); M = [list(r) + [x] for r, x in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i: q = M[r][i] / M[i][i]; M[r] = [x - q * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
def net(br, zero):
    """Branches (from, to, R, emf that drives from -> to). Returns the current of each branch."""
    pts = [p for p in dict.fromkeys(x for b in br for x in b[:2]) if p != zero]; A = [[0.] * len(pts) for _ in pts]; c = [0.] * len(pts)
    for a, b, R, E in br:
        for x, y, s in ((a, b, -1), (b, a, 1)):
            if x in pts:
                i = pts.index(x); A[i][i] += 1 / R; c[i] += s * E / R
                if y in pts: A[i][pts.index(y)] -= 1 / R
    V = {**dict(zip(pts, solve(A, c))), zero: 0.}; return [(V[a] - V[b] + E) / R for a, b, R, E in br], V


# ---------------------------------------------------------------- current and drift
@fig
def current(f):
    rect(f, 0, 0, 320, 70, METAL); f.path([P(170, 0), P(180, 35), P(170, 70)], color=GREY, w=2, dash="5 4")
    for x, y in ((40, 18), (75, 48), (120, 22), (215, 50), (250, 18), (290, 44)): chg(f, P(x, y), -1, r=8); f.arrow(P(x - 9, y), P(x - 31, y), color=BLUE, w=2, head=8)
    f.arrow(P(110, 92), P(210, 92), color=CUR); T16(f, P(160, 108), "current *I*", color=CUR); f.arrow(P(230, -20), P(300, -20), color=GREEN); f.vec(P(265, -38), "E", color=GREEN); f.arrow(P(110, -20), P(40, -20), color=BLUE); T16(f, P(75, -38), "electrons", color=BLUE, size=15)


@fig
def drift(f):
    p = P(0, 0); a = [p]
    for t in (48, -40, 75, -25, 140, 20, -70, 35, -20): p = along(p, t, 58); a.append(p)
    k = 6.; b = [P(0, 0)]
    for i in range(9): b.append(add(a[i + 1], (-k * (i + 1), 0)))
    f.path(a, color=INK, w=2.2); f.path(b, color=BLUE, w=2, dash="6 4")
    for q in a[1:-1]: f.dot(q)
    f.dot(a[0]); T16(f, add(a[0], (-4, -18)), "A", bold=True); T16(f, add(a[-1], (16, 8)), "B", bold=True); T16(f, add(b[-1], (4, -16)), "B′", bold=True, color=BLUE); close(a[-1][0] - b[-1][0], 9 * k, "drift")
    lo = min(q[1] for q in a) - 40; hi = max(q[0] for q in a); f.arrow(P(hi - 80, lo), P(hi, lo), color=GREEN); f.vec(P(hi - 40, lo - 20), "E", color=GREEN)


@fig
def flow(f):
    L = 130; ell_ = lambda x, **kw: f.path([P(x + 14 * cos(d2r(t)), 45 + 45 * sin(d2r(t))) for t in range(0, 361, 6)], **{"color": INK, "w": 2, **kw})
    f.fill([P(110, 0), P(110 + L, 0), P(110 + L, 90), P(110, 90)])
    f.seg(P(0, 0), P(330, 0)); f.seg(P(0, 90), P(330, 90)); ell_(0); ell_(330); ell_(110, color=GREY, dash="5 4"); ell_(110 + L, color=BLUE)
    for x, y in ((135, 25), (160, 62), (190, 30), (215, 68), (180, 78)): chg(f, P(x, y), -1, r=8); f.arrow(P(x + 9, y), P(x + 27, y), color=BLUE, w=2, head=8)
    f.dim(P(110, 0), P(110 + L, 0), "*v*_d Δ*t*", off=-18); T16(f, P(110 + L, 106), "area *A*"); f.arrow(P(320, 118), P(262, 118), color=GREEN); f.vec(P(291, 136), "E", color=GREEN)


@fig
def slabs(f):
    def slab(x, y, w, h, s): rect(f, x, y, w, h, METAL); T16(f, P(x + w / 2, y + h / 2), s)
    slab(0, 0, 90, 50, "*R*"); f.dim(P(0, 0), P(90, 0), "*l*", off=-16); T16(f, P(-12, 25), "*A*", anchor="end")
    slab(160, 0, 90, 50, "*R*"); slab(250, 0, 90, 50, "*R*"); f.dim(P(160, 0), P(340, 0), "2*l*", off=-16); T16(f, P(250, 68), "2*R*", bold=True)
    slab(410, 25, 90, 25, "2*R*"); slab(410, 0, 90, 25, "2*R*"); f.dim(P(410, 0), P(500, 0), "*l*", off=-16); T16(f, P(508, 37), "½*A*", anchor="start"); T16(f, P(508, 12), "½*A*", anchor="start")


@fig
def vi(f):
    g = Graph(f, P(0, 0), 120, 120, (0, 1.2), (0, 1.2)); g.axes("*V*", "*I*"); g.curve(lambda x: x, 0, 1.15, color=GREY, dash="5 4"); g.curve(lambda x: x - .3 * x ** 3, 0, 1.0); T16(f, P(60, -34), "a metal that gets hot", size=15)
    h = Graph(f, P(250, 40), 100, 80, (0, 1), (0, 1)); h.axes("*V*", "*I*"); h.curve(lambda x: .02 * (math.exp(5 * x) - 1), 0, .77); f.seg(P(180, 40), P(250, 40)); f.path([P(250, 40), P(240, 36), P(185, 35), P(178, 5)], color=BLUE); T16(f, P(270, -34), "diode", size=15)
    j = Graph(f, P(430, 0), 130, 120, (0, 6), (0, 1.3)); j.axes("*V*", "*I*"); y = lambda x: .9 * x * math.exp(1 - x) + .045 * x * x
    j.curve(y, 0, 5); j.hline(.85, 0, 5); xs = [x / 100 for x in range(1, 500) if (y(x / 100) - .85) * (y((x + 1) / 100) - .85) < 0]; assert len(xs) == 3
    for x in xs: f.dot(j.at(x, .85))
    T16(f, P(495, -34), "GaAs", size=15)


@fig
def rho_t(f):
    a = Graph(f, P(0, 0), 130, 110, (0, 160), (0, .45)); a.axes("*T* (K)", "*ρ*"); r = lambda T: .02 + .4 * T * T / (T + 60) / 160 * 1.0; a.curve(r, 0, 160); a.xtick(50, "50"); a.xtick(150, "150"); T16(f, P(65, -44), "copper", size=15)
    b = Graph(f, P(200, 0), 130, 110, (0, 1), (0, 1)); b.axes("*T*", "*ρ*"); b.curve(lambda x: .72 + .08 * x, .15, 1); T16(f, P(265, -44), "nichrome", size=15)
    c = Graph(f, P(400, 0), 130, 110, (0, 1), (0, 1)); c.axes("*T*", "*ρ*"); c.curve(lambda x: .06 + .9 * math.exp(-4.5 * (x - .1)), .1, 1); T16(f, P(465, -44), "semiconductor", size=15)


# ---------------------------------------------------------------- energy, cells
@fig
def simple(f):
    cell(f, P(0, 0), P(200, 0), "*ε*", -30); wire(f, P(200, 0), P(240, 0), P(240, 110), P(200, 110)); res(f, P(0, 110), P(200, 110), "*R*"); wire(f, P(0, 110), P(-40, 110), P(-40, 0), P(0, 0)); cur(f, P(200, 0), P(240, 0), None); cur(f, P(240, 30), P(240, 90), "*I*", -14)
    f.dot(P(40, 110)); f.dot(P(160, 110)); T16(f, P(160, 128), "A", bold=True); T16(f, P(40, 128), "B", bold=True)


@fig
def transmit(f):
    cell(f, P(0, 0), P(0, 110), "power station", 24, anchor="end"); res(f, P(0, 110), P(220, 110), "cable *R*_c"); f.seg(P(0, 0), P(220, 0)); res(f, P(220, 110), P(220, 0), "device, power *P*, voltage *V*", 22, anchor="start"); cur(f, P(150, 110), P(220, 110), "*I*", -14)


@fig
def cell_in(f):
    rect(f, 20, -34, 160, 68, "#f4f4f4"); cell(f, P(20, 0), P(100, 0), "*ε*", 26); res(f, P(100, 0), P(180, 0), "*r*"); wire(f, P(20, 0), P(-30, 0), P(-30, 100), P(30, 100)); res(f, P(30, 100), P(170, 100), "*R*"); wire(f, P(170, 100), P(230, 100), P(230, 0), P(180, 0)); f.dot(P(20, 0)); f.dot(P(180, 0))
    T16(f, P(8, -16), "N", bold=True); T16(f, P(194, -16), "P", bold=True); cur(f, P(230, 10), P(230, 90), "*I*", -14); T16(f, P(100, -50), "the real cell", size=15)


@fig
def vi_cell(f):
    g = Graph(f, P(0, 0), 230, 130, (0, 1.12), (0, 1.15)); g.axes("*I*", "*V*"); g.curve(lambda x: 1 - x, 0, 1); g.ytick(1, "*ε*"); g.xtick(1, "*ε*/*r*"); T16(f, add(g.at(.5, .5), (12, 12)), "slope –*r*", anchor="start"); T16(f, add(g.at(0, 1), (14, 14)), "open", anchor="start", size=15); T16(f, add(g.at(1, 0), (4, 26)), "short circuit", anchor="start", size=15); f.dot(g.at(0, 1)); f.dot(g.at(1, 0))


@fig
def charging(f):
    rect(f, 30, -34, 170, 68, "#f4f4f4"); cell(f, P(30, 0), P(110, 0), "*ε*", 26); res(f, P(110, 0), P(200, 0), "*r*"); T16(f, P(115, -50), "battery that is charged", size=15); wire(f, P(200, 0), P(240, 0), P(240, 110)); res(f, P(240, 110), P(120, 110), "*R*", -22); cell(f, P(0, 110), P(120, 110), "supply", 28); wire(f, P(0, 110), P(-20, 110), P(-20, 0), P(30, 0)); f.dot(P(30, 0)); f.dot(P(200, 0)); cur(f, P(240, 90), P(240, 20), "*I*", 14)


@fig
def cells_series(f):
    y = 0; f.dot(P(0, y)); cell(f, P(110, y), P(20, y), "*ε*_1, *r*_1", -28); f.seg(P(0, y), P(20, y)); f.dot(P(130, y)); f.seg(P(110, y), P(150, y)); cell(f, P(240, y), P(150, y), "*ε*_2, *r*_2", -28); f.seg(P(240, y), P(260, y)); f.dot(P(260, y))
    for x, s in ((0, "A"), (130, "B"), (260, "C")): T16(f, P(x, -20), s, bold=True)
    cur(f, P(0, y), P(-50, y), "*I*", -14); f.seg(P(0, y), P(-50, y)); f.seg(P(260, y), P(310, y)); cur(f, P(310, y), P(260, y), "*I*", -14)


@fig
def cells_parallel(f):
    for y, s, i in ((45, "*ε*_1, *r*_1", "*I*_1"), (-45, "*ε*_2, *r*_2", "*I*_2")): cell(f, P(200, y), P(60, y), s, -28); f.seg(P(20, y), P(60, y)); f.seg(P(200, y), P(230, y)); cur(f, P(100, y), P(30, y), i, 14)
    f.seg(P(20, -45), P(20, 45)); f.seg(P(230, -45), P(230, 45)); f.dot(P(20, 0)); f.dot(P(230, 0)); f.seg(P(20, 0), P(-60, 0)); f.seg(P(230, 0), P(290, 0)); cur(f, P(10, 0), P(-50, 0), "*I*", -14); T16(f, P(38, 0), "A", bold=True); T16(f, P(212, 0), "C", bold=True)


@fig
def res_both(f):
    res(f, P(0, 0), P(90, 0), "*R*_1"); res(f, P(90, 0), P(180, 0), "*R*_2"); f.dot(P(0, 0)); f.dot(P(180, 0)); T16(f, P(90, -40), "series: same *I*", size=15)
    x = 260; res(f, P(x + 30, 30), P(x + 150, 30), "*R*_1"); res(f, P(x + 30, -20), P(x + 150, -20), "*R*_2"); f.seg(P(x + 30, 30), P(x + 30, -20)); f.seg(P(x + 150, 30), P(x + 150, -20)); wire(f, P(x, 5), P(x + 30, 5)); wire(f, P(x + 150, 5), P(x + 180, 5)); f.dot(P(x, 5)); f.dot(P(x + 180, 5)); T16(f, P(x + 90, -48), "parallel: same *V*", size=15)


# ---------------------------------------------------------------- Kirchhoff
@fig
def junction(f):
    O = P(0, 0); f.dot(O); f.arrow(P(-110, 0), P(-12, 0), color=CUR); f.arrow(along(O, 35, 8), along(O, 35, 105), color=CUR); f.arrow(along(O, -35, 8), along(O, -35, 105), color=CUR); T16(f, P(-70, 18), "*I*_3 = 5 A", color=CUR); T16(f, add(along(O, 35, 110), (8, 6)), "*I*_1 = 2 A", color=CUR, anchor="start"); T16(f, add(along(O, -35, 110), (8, -6)), "*I*_2 = 3 A", color=CUR, anchor="start"); close(5, 2 + 3, "junction")


@fig
def signs(f):
    def row(x, y, kind, rev, s):
        a, b = P(x, y), P(x + 110, y)
        if kind == "r": res(f, a, b, None); cur(f, a, b, "*I*", 18, loff=14) if not rev else cur(f, b, a, "*I*", -18, loff=14)
        elif not rev: cell(f, a, b, None)
        else: cell(f, b, a, None)
        f.arrow(P(x + 25, y - 26), P(x + 85, y - 26), color=GREEN, w=2.2, head=9); T16(f, P(x + 55, y - 44), s, bold=True)
    row(0, 0, "r", False, "–*IR*"); row(140, 0, "r", True, "+*IR*"); row(280, 0, "c", False, "+*ε*"); row(420, 0, "c", True, "–*ε*")


@fig
def loops(f):
    I, V = net([("h", "a", 30, 0.), ("h", "a", 21, 80.), ("a", "h", 41, 45.)], "a"); i1, i2, i3 = I; close(-30 * i1 - 41 * i3 + 45, 0, "loop 1"); close(-30 * i1 + 21 * i2 - 80, 0, "loop 2"); close(i3, i1 + i2, "junction")


@fig
def cube(f):
    s, d = 130, P(58, 42); A = P(0, 0); pt = lambda i, j, k: P(i * s + j * d[0], k * s + j * d[1]); E = [((i, j, k), (i + di, j + dj, k + dk)) for i in (0, 1) for j in (0, 1) for k in (0, 1) for di, dj, dk in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if i + di < 2 and j + dj < 2 and k + dk < 2]; assert len(E) == 12
    V = [(a, b, 1., 0.) for a, b in E] + [((1, 1, 1), (0, 0, 0), 1e-9, 10.)]; I, _ = net(V, (0, 0, 0)); close(I[-1], 12, "total", 1e-4)
    for (a, b), i in zip(E, I):
        p, q = pt(*a), pt(*b); full = sum(a) in (0, 2); close(i, 4 if full else 2, "edge current", 1e-4); f.seg(p, q, color=INK, w=2.2); m = mul(add(p, q), .5); t = dirto(p, q); f.arrow(along(m, t + 180, 12), along(m, t, 12), color=CUR if full else BLUE, w=2.6, head=10)
    for c in {x for e in E for x in e}: f.dot(pt(*c))
    T16(f, add(pt(0, 0, 0), (-14, -12)), "A", bold=True); T16(f, add(pt(1, 1, 1), (16, 12)), "G", bold=True); f.arrow(add(pt(0, 0, 0), (-60, 0)), add(pt(0, 0, 0), (-10, 0)), color=CUR); T16(f, add(pt(0, 0, 0), (-44, 16)), "12 A", color=CUR); f.arrow(add(pt(1, 1, 1), (10, 0)), add(pt(1, 1, 1), (60, 0)), color=CUR); T16(f, add(pt(1, 1, 1), (44, 16)), "12 A", color=CUR)
    x = 250; f.arrow(P(x + 20, 60), P(x + 50, 60), color=CUR); T16(f, P(x + 60, 60), "4 A", anchor="start", color=CUR); f.arrow(P(x + 20, 34), P(x + 50, 34), color=BLUE); T16(f, P(x + 60, 34), "2 A", anchor="start", color=BLUE)


@fig
def network(f):
    A, C, B, D = P(0, 0), P(270, 0), P(270, 160), P(270, -160)
    br = [("A", "B", 4, 0.), ("A", "D", 4, 0.), ("C", "A", 1, 10.), ("B", "C", 2, 0.), ("C", "D", 2, 0.), ("D", "B", 1e-9, 5.)]; I, V = net(br, "C")
    for i, w in zip(I, (.625, 1.875, 2.5, 2.5, 0, 1.875)): close(i, w, "network current", 1e-5)
    res(f, A, B, "4 Ω", 24); res(f, A, D, "4 Ω", -24); cell(f, P(150, 0), P(60, 0), "10 V", 28); res(f, P(150, 0), C, "1 Ω", -22); res(f, B, C, "2 Ω", -20, anchor="end"); res(f, C, D, "2 Ω", -20, anchor="end"); wire(f, B, P(370, 160)); wire(f, D, P(370, -160)); wire(f, A, P(60, 0)); cell(f, P(370, -160), P(370, 160), "5 V", -26, anchor="start")
    for p, s, o in ((A, "A", (-14, 0)), (B, "B", (0, 16)), (C, "C", (14, 0)), (D, "D", (0, -18))): f.dot(p); T16(f, add(p, o), s, bold=True)
    cur(f, A, B, "*I*_1", 14, at=.2, loff=14); cur(f, C, P(150, 0), "*I*_1+*I*_2", -16, at=.5, loff=14); cur(f, A, D, "*I*_2", -14, at=.2, loff=14); cur(f, P(370, 60), P(370, 130), "*I*_3", -14, loff=14)


@fig
def wheat(f):
    A, B, C, D = P(0, 0), P(120, 100), P(240, 0), P(120, -100); res(f, A, B, "*R*_1", 24); res(f, B, C, "*R*_3", 24); res(f, A, D, "*R*_2", -24); res(f, D, C, "*R*_4", -24); meter(f, B, D); wire(f, A, P(-30, 0), P(-30, -150), P(80, -150)); cell(f, P(160, -150), P(80, -150), "*ε*", 28); wire(f, P(160, -150), P(270, -150), P(270, 0), C)
    for p, s, o in ((A, "A", (-2, 16)), (B, "B", (0, 16)), (C, "C", (2, 16)), (D, "D", (0, -18))): f.dot(p); T16(f, add(p, o), s, bold=True)
    cur(f, A, B, "*I*_1", 14, at=.17, loff=14); cur(f, A, D, "*I*_2", -14, at=.17, loff=14); cur(f, P(120, 70), P(120, 20), "*I*_g", -14, at=0, L=22, loff=15)


@fig
def bridge15(f):
    A, B, C, D = P(0, 0), P(120, 100), P(240, 0), P(120, -100); I, V = net([("A", "B", 100, 0.), ("B", "C", 10, 0.), ("A", "D", 60, 0.), ("D", "C", 5, 0.), ("B", "D", 15, 0.), ("C", "A", 1e-9, 10.)], "C"); close(I[4] * 1000, 4.87, "galvanometer", .006)
    res(f, A, B, "100 Ω", 28); res(f, B, C, "10 Ω", 28); res(f, A, D, "60 Ω", -28); res(f, D, C, "5 Ω", -28); meter(f, B, D); T16(f, P(142, 0), "15 Ω", anchor="start", size=15); wire(f, A, P(-30, 0), P(-30, -150), P(80, -150)); cell(f, P(160, -150), P(80, -150), "10 V", 28); wire(f, P(160, -150), P(270, -150), P(270, 0), C)
    for p, s, o in ((A, "A", (-2, 16)), (B, "B", (0, 16)), (C, "C", (2, 16)), (D, "D", (0, -18))): f.dot(p); T16(f, add(p, o), s, bold=True)


def bridge_m(f, X="*R*", Y="*S*", l="*l*", r="100 cm – *l*", frac=.4, name=True):
    L = 320; y = 110; x = L * frac; f.seg(P(0, 0), P(L, 0), color="#8d6e63", w=3.4); f.seg(P(0, 0), P(0, y), w=6); f.seg(P(L, 0), P(L, y), w=6); f.seg(P(110, y), P(210, y), w=6); res(f, P(0, y), P(110, y), X); res(f, P(210, y), P(L, y), Y); f.dot(P(160, y)); T16(f, P(160, y + 18), "B", bold=True)
    d = P(x, 0); meter(f, P(160, y), P(160, 40)); f.seg(P(160, 40), P(x, 40)); f.arrow(P(x, 40), P(x, 2), w=2.2, head=9); f.dim(P(0, -14), P(x, -14), l, off=-16); f.dim(P(x, -14), P(L, -14), r, off=-16); T16(f, P(-14, 0), "A", bold=True); T16(f, P(L + 14, 0), "C", bold=True); T16(f, P(x + 14, 14), "D", bold=True)
    wire(f, P(0, 0), P(0, -70), P(110, -70)); cell(f, P(200, -70), P(110, -70), None); wire(f, P(200, -70), P(L, -70), P(L, 0))
@fig
def meter_bridge(f): bridge_m(f)


# ---------------------------------------------------------------- practice
@fig
def ring_j(f):
    R = 80; O = P(0, 0); f.circle(O, R, color="#8d6e63", w=9)
    for a in (20, 80, 140, 200, 260, 320): p = along(O, a, R); t = a + 90; f.arrow(along(p, t + 180, 4), along(p, t, 40), color=CUR, w=2.4); close(cos(d2r(t - a)), 0, "tangent")
    f.vec(along(O, 50, R + 44), "j", color=CUR)


@fig
def rod_faces(f):
    w, h, d = 230, 60, P(26, 20); rect(f, 0, 0, w, h, METAL); f.poly([P(0, h), P(w, h), add(P(w, h), d), add(P(0, h), d)], fill="#e3e8ea"); f.poly([P(w, 0), P(w, h), add(P(w, h), d), add(P(w, 0), d)], fill="#b8c4c9"); f.dim(P(0, 0), P(w, 0), "10 cm", off=-16); f.dim(P(0, 0), P(0, h), "1 cm", off=34); T16(f, P(w + 24, 4), "½ cm", anchor="start")


@fig
def v_r(f):
    g = Graph(f, P(0, 0), 260, 120, (0, 8), (0, 1.15)); g.axes("*R*", "*V*"); g.curve(lambda x: x / (x + 1), 0, 8); g.hline(1, 0, 8); g.ytick(1, "*ε*"); g.ytick(.5, "½*ε*"); g.xtick(1, "*r*"); g.vline(1, 0, .5); g.hline(.5, 0, 1); f.dot(g.at(1, .5))


@fig
def opposed(f):
    I, V = net([("n", "x", 2, 6.), ("n", "x", 8, 4.)], "n"); close(V["x"], 5.6, "5.6 V"); close(I[0], .2, "0.2 A"); close(I[1], -.2, "back through the second")
    cell(f, P(0, 0), P(120, 0), "6 V, 2 Ω", 30); cell(f, P(240, 0), P(120, 0), "4 V, 8 Ω", -30); f.dot(P(120, 0)); f.dot(P(250, 0)); f.seg(P(240, 0), P(260, 0)); T16(f, P(120, -20), "A", bold=True); T16(f, P(250, -20), "B", bold=True); wire(f, P(260, 0), P(290, 0), P(290, -80), P(-30, -80), P(-30, 0), P(0, 0)); cur(f, P(200, -80), P(60, -80), "*I*", 14)


@fig
def two_same(f):
    cell(f, P(0, 0), P(110, 0), "*ε*, *r*_1", 30); cell(f, P(110, 0), P(220, 0), "*ε*, *r*_2", 30); f.dot(P(110, 0)); wire(f, P(220, 0), P(250, 0), P(250, -80), P(170, -80)); res(f, P(50, -80), P(170, -80), "*R*"); wire(f, P(50, -80), P(-30, -80), P(-30, 0), P(0, 0))


@fig
def anti(f):
    I, V = net([("b", "a", 10, 10.), ("a", "b", 5, 2.)], "b"); close(V["a"], 2, "effective voltage")
    cell(f, P(0, 0), P(0, 130), "10 V, 10 Ω", 26, anchor="end"); cell(f, P(110, 130), P(110, 0), "2 V, 5 Ω", 26, anchor="start"); f.seg(P(0, 130), P(290, 130)); f.seg(P(0, 0), P(290, 0)); res(f, P(290, 130), P(290, 0), "*R*", 22, anchor="start"); f.dot(P(110, 130)); f.dot(P(110, 0))


@fig
def var_r(f):
    y, h = 80, 62; f.dot(P(0, y)); f.dot(P(240, y)); res(f, P(0, y), P(240, y), "*R*", -22); wire(f, P(0, y), P(0, y + h)); wire(f, P(240, y), P(240, y + h)); res(f, P(0, y + h), P(240, y + h), None); f.arrow(P(100, y + h - 24), P(142, y + h + 24), color=INK, w=2, head=9); T16(f, P(156, y + h + 22), "*R*′", anchor="start"); T16(f, P(-14, y), "A", bold=True); T16(f, P(254, y), "B", bold=True)
    wire(f, P(0, y), P(0, 0), P(30, 0)); cell(f, P(100, 0), P(30, 0), "*ε*", 28); res(f, P(120, 0), P(240, 0), "*r*", -22); f.seg(P(100, 0), P(120, 0)); f.seg(P(240, 0), P(240, y)); cur(f, P(0, 10), P(0, 70), "*I*", 14)


@fig
def ex7(f):
    I, V = net([("A", "B", 10, 0.), ("B", "C", 5, 0.), ("B", "D", 5, 0.), ("A", "D", 5, 0.), ("D", "C", 10, 0.), ("C", "A", 10, 10.)], "C")
    for i, w in zip(I, (4, 6, -2, 6, 4, 10)): close(i, w / 17, "exercise 7")
    A, B, C, D = P(0, 0), P(120, 100), P(240, 0), P(120, -100); res(f, A, B, "10 Ω", 26); res(f, B, C, "5 Ω", 26); res(f, A, D, "5 Ω", -26); res(f, D, C, "10 Ω", -26); res(f, B, D, "5 Ω", 24, anchor="start"); wire(f, A, P(-30, 0), P(-30, -150), P(30, -150)); res(f, P(30, -150), P(130, -150), "10 Ω", -24); cell(f, P(210, -150), P(130, -150), "10 V", 28); wire(f, P(210, -150), P(270, -150), P(270, 0), C)
    for p, s, o in ((A, "A", (-2, 16)), (B, "B", (0, 16)), (C, "C", (2, 16)), (D, "D", (0, -18))): f.dot(p); T16(f, add(p, o), s, bold=True)


# ---------------------------------------------------------------- going further
@fig
def electrode(f):
    a = 46; f.seg(P(-200, 0), P(260, 0), w=2.6); f.poly([along(P(0, 0), 180 + t, a) for t in range(0, 181, 5)], fill=METAL); f.seg(P(0, 0), P(0, 60)); f.arrow(P(16, 60), P(16, 14), color=CUR, w=2.4); T16(f, P(32, 44), "*I*", color=CUR)
    for t in (200, 230, 270, 310, 340): f.arrow(along(P(0, 0), t, a + 4), along(P(0, 0), t, a + 56), color=CUR, w=2)
    f.path([along(P(0, 0), 180 + t, 125) for t in range(0, 181, 5)], color=GREY, w=1.8, dash="5 4"); f.dim(P(0, 0), along(P(0, 0), 292, 125), "*x*", off=12); T16(f, P(-22, 14), "*a*"); T16(f, P(-160, -24), "soil *ρ*"); f.seg(P(-a, 0), P(-a, 8)); f.dot(P(0, 0))


@fig
def ladder(f):
    x = 0
    for i in range(3): res(f, P(x, 90), P(x + 90, 90), "2 Ω"); res(f, P(x + 90, 90), P(x + 90, 0), "4 Ω", -16, anchor="end"); f.dot(P(x + 90, 90)); f.dot(P(x + 90, 0)); x += 100; f.seg(P(x - 10, 90), P(x, 90))
    f.seg(P(0, 0), P(320, 0)); f.seg(P(300, 90), P(320, 90)); T16(f, P(345, 90), "…"); T16(f, P(345, 0), "…"); term(f, P(0, 90), "A", (-16, 0)); term(f, P(0, 0), "B", (-16, 0)); f.seg(P(118, 118), P(118, -22), color=GREEN, dash="6 4"); T16(f, P(128, -26), "the rest is again *x*", color=GREEN, anchor="start", size=15); r = 4.
    for _ in range(99): r = 2 + 4 * r / (4 + r)
    close(r, 4, "ladder", 1e-9)


@fig
def node(f):
    I, V = net([("g", "P", 2, 12.), ("g", "P", 3, 6.), ("P", "g", 6, 0.)], "g"); close(V["P"], 8, "node"); p = P(120, 110); f.dot(p); T16(f, add(p, (0, 18)), "P", bold=True)
    for x, R, E in ((0, "2 Ω", "12 V"), (120, "3 Ω", "6 V")): res(f, P(x, 110), P(x, 50), R, 22, anchor="start"); cell(f, P(x, 0), P(x, 50), E, -26, anchor="start")
    res(f, P(240, 110), P(240, 0), "6 Ω", 22, anchor="start"); f.seg(P(0, 110), P(240, 110)); f.seg(P(0, 0), P(240, 0)); f.dot(P(120, 0)); f.seg(P(120, 0), P(120, -14)); earth(f, P(120, -14))


@fig
def lamp(f):
    g = Graph(f, P(0, 0), 280, 150, (0, 17), (0, 1.7)); g.axes("*V* (volt)", "*I* (ampere)"); g.curve(lambda v: .2 * sqrt(v), 0, 16.8); g.curve(lambda v: (15 - v) / 10, 0, 15, color=RED); close(.2 * sqrt(9), .6, "lamp"); close((15 - 9) / 10, .6, "line"); f.dot(g.at(9, .6)); g.vline(9, 0, .6); g.hline(.6, 0, 9); g.xtick(9, "9"); g.xtick(15, "15"); g.ytick(.6, "0.6"); g.ytick(1.5, "1.5"); T16(f, add(g.at(16.8, .82), (6, 4)), "lamp", color=BLUE, anchor="start"); T16(f, add(g.at(3, 1.2), (10, 10)), "battery with 10 Ω", color=RED, anchor="start", size=15)


@fig
def meter_half(f):
    a = 50 / 2; b = 50.; close(a + 5, (a + b) * 4 / 10, "balance at 55 cm"); bridge_m(f, "4 Ω", "6 Ω", "55 cm", "45 cm", .55); f.seg(P(0, 0), P(160, 0), color="#8d6e63", w=8)


@fig
def joint(f):
    rect(f, 0, 0, 150, 56, "#ffe0c2"); rect(f, 150, 0, 150, 56, METAL); T16(f, P(75, 74), "copper"); T16(f, P(225, 74), "nichrome"); f.arrow(P(-50, 28), P(-6, 28), color=CUR); T16(f, P(-28, 46), "*I*", color=CUR); f.arrow(P(306, 28), P(350, 28), color=CUR); f.arrow(P(60, 28), P(84, 28), color=GREEN, w=2)
    for y in (12, 28, 44): f.arrow(P(180, y), P(270, y), color=GREEN, w=2); f.tex(P(158, y), "+", size=16, bold=True, color=RED)
    f.vec(P(225, -18), "E", color=GREEN); T16(f, P(75, -18), "weak field", color=GREEN, size=15)


@fig
def cap_bridge(f):
    A, B, C, D = P(0, 0), P(120, 90), P(240, 0), P(120, -90); I, V = net([("A", "B", 2, 0.), ("B", "C", 4, 0.), ("A", "D", 6, 0.), ("D", "C", 2, 0.), ("C", "A", 1e-9, 24.)], "C"); close(V["B"], 16, "upper", 1e-6); close(V["D"], 6, "lower", 1e-6)
    res(f, A, B, "2 Ω", 24); res(f, B, C, "4 Ω", 24); res(f, A, D, "6 Ω", -24); res(f, D, C, "2 Ω", -24); cap(f, B, D, "5 μF", 24, anchor="start"); wire(f, A, P(-30, 0), P(-30, -140), P(20, -140)); cell(f, P(110, -140), P(20, -140), "24 V", 28); key(f, P(110, -140), P(220, -140), "K", closed=True, off=-22); wire(f, P(220, -140), P(270, -140), P(270, 0), C)
    for p, s, o in ((A, "A", (-2, 16)), (B, "P", (0, 16)), (C, "C", (2, 16)), (D, "Q", (0, -18))): f.dot(p); T16(f, add(p, o), s, bold=True)


@fig
def frustum(f):
    L, a, b = 240, 26, 62; f.poly([P(0, -a), P(L, -b), P(L, b), P(0, a)], fill=METAL); f.dim(P(0, -b), P(L, -b), "*L*", off=-16); f.dim(P(0, 0), P(0, a), "*a*", off=14); f.dim(P(L, 0), P(L, b), "*b*", off=-14); x = 130; r = a + (b - a) * x / L; f.fill([P(x, -r), P(x + 12, -r - .6), P(x + 12, r + .6), P(x, r)], color="#ffcc80"); f.seg(P(0, 0), P(L, 0), color=GREY, dash="8 4 2 4", w=1.4); T16(f, P(x + 6, r + 18), "d*x*"); f.dim(P(0, -2), P(x, -2), "*x*", off=-10)


@fig
def coax(f):
    O = P(0, 0); f.ball(O, 100, fill=METAL); f.ball(O, 86, fill=DIEL); f.ball(O, 26, fill=METAL)
    for t in range(0, 360, 45): f.arrow(along(O, t, 30), along(O, t, 80), color=CUR, w=2)
    f.dim(O, along(O, 112, 26), "*a*", off=9); f.dim(O, along(O, 202, 86), "*b*", off=12)


@fig
def cube_edge(f):
    s, d = 130, P(58, 42); pt = lambda i, j, k: P(i * s + j * d[0], k * s + j * d[1]); E = [((i, j, k), (i + di, j + dj, k + dk)) for i in (0, 1) for j in (0, 1) for k in (0, 1) for di, dj, dk in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if i + di < 2 and j + dj < 2 and k + dk < 2]
    A, B = (0, 0, 0), (1, 0, 0); I, V = net([(a, b, 1., 0.) for a, b in E] + [(B, A, 1e-9, 7.)], B); close(I[-1], 12, "7/12", 1e-5)
    for a, b in E: f.seg(pt(*a), pt(*b), w=2.2)
    for c in {x for e in E for x in e}:
        t = f"{V[c]:.1f}".rstrip("0").rstrip(".") + " V"; o, an = ((-10, -14 if not c[1] else 14), "end") if c[0] == 0 else ((10, -14 if not c[2] else 14), "start")
        if c == (1, 0, 1): o, an = (-10, -16), "end"
        f.dot(pt(*c)); T16(f, add(pt(*c), o), {A: "A, ", B: "B, "}.get(c, "") + t, size=15, color=BLUE, anchor=an, bold=c in (A, B))


@fig
def ring_res(f):
    R = 85; O = P(0, 0); f.circle(O, R, color="#8d6e63", w=5); A, B = along(O, 120, R), along(O, 60, R); f.dot(A); f.dot(B); f.seg(A, along(O, 120, R + 36)); f.seg(B, along(O, 60, R + 36)); T16(f, along(O, 134, R + 16), "A", bold=True); T16(f, along(O, 46, R + 16), "B", bold=True); f.seg(O, A, color=GREY, dash="5 4", w=1.4); f.seg(O, B, color=GREY, dash="5 4", w=1.4); T16(f, P(0, 32), "60°"); f.dot(O)


@fig
def delta(f):
    A, B, C = P(0, 0), P(180, 0), P(90, 140); res(f, A, B, "*c*", -22); res(f, B, C, "*a*", -22); res(f, A, C, "*b*", 22)
    for p, s, o in ((A, "A", (-14, -8)), (B, "B", (14, -8)), (C, "C", (0, 16))): f.dot(p); T16(f, add(p, o), s, bold=True)
    x = 270; a, b, c = P(x, 0), P(x + 180, 0), P(x + 90, 140); o = P(x + 90, 52); res(f, a, o, "*x*", 22); res(f, o, b, "*y*", 22); res(f, o, c, "*z*", -22); f.dot(o)
    for p, s, q in ((a, "A", (-14, -8)), (b, "B", (14, -8)), (c, "C", (0, 16))): f.dot(p); T16(f, add(p, q), s, bold=True)
    a_, b_, c_ = 3., 5., 2.; S = a_ + b_ + c_; close(b_ * c_ / S + c_ * a_ / S, c_ * (a_ + b_) / S, "between A and B")


@fig
def pow_r(f):
    g = Graph(f, P(0, 0), 260, 130, (0, 6), (0, .29)); g.axes("*R*", "power in *R*"); p = lambda x: x / (x + 1) ** 2; g.curve(p, 0, 6); g.xtick(1, "*r*"); g.vline(1, 0, .25); g.hline(.25, 0, 1); g.ytick(.25, "*ε*²/4*r*"); f.dot(g.at(1, .25)); assert max(p(x / 100) for x in range(600)) <= .25


# ---------------------------------------------------------------- tests
@fig
def test_iv(f):
    g = Graph(f, P(0, 0), 200, 140, (0, 4), (0, 1.1)); g.axes("*V*", "*I*"); g.curve(lambda x: .4 * x, 0, 2.6); g.curve(lambda x: .15 * x, 0, 4, color=RED); T16(f, add(g.at(2.6, 1.04), (12, 4)), "X", bold=True, color=BLUE, anchor="start"); T16(f, add(g.at(4, .6), (8, 6)), "Y", bold=True, color=RED, anchor="start")


@fig
def test_junc(f):
    A, B = P(0, 0), P(150, 0); f.dot(A); f.dot(B); f.seg(A, B); T16(f, P(75, 18), "*I* = ?", color=CUR); close(7 + 1.5, 2.5 + 4 + 2, "junctions")
    for o, t, s, inn, an in ((A, 145, "7 A", 1, "end"), (A, 215, "2.5 A", 0, "end"), (B, 90, "1.5 A", 1, "start"), (B, 35, "4 A", 0, "start"), (B, -35, "*I*′ = 2 A", 0, "start")):
        a, b = along(o, t, 90), along(o, t, 7); f.seg(a, b); m = along(o, t, 48); u = t + 180 if inn else t; f.arrow(along(m, u + 180, 16), along(m, u, 16), color=CUR, w=2.6, head=10); T16(f, add(along(o, t, 98), (8, 0) if an == "start" else (-6, 0)), s if s[0] != "*" else "?", anchor=an, color=CUR)


@fig
def test_two_cells(f):
    g = Graph(f, P(0, 0), 260, 150, (0, 6.4), (0, 6.6)); g.axes("*I* (A)", "*V* (V)"); p = lambda i: 6 - i; q = lambda i: 5 - .5 * i; close(p(2), q(2), "crossing"); g.curve(p, 0, 5.6); g.curve(q, 0, 6.2, color=RED); f.dot(g.at(2, 4)); g.vline(2, 0, 4); g.hline(4, 0, 2)
    for y in (4, 5, 6): g.ytick(y, str(y))
    for x in (2, 4, 6): g.xtick(x, str(x))
    T16(f, add(g.at(5.6, .4), (-8, 24)), "P", bold=True, color=BLUE, anchor="end"); T16(f, add(g.at(6.2, 1.9), (8, 4)), "Q", bold=True, color=RED, anchor="start")


@fig
def test_net1(f):
    I, V = net([("A", "B", 12, 0.), ("B", "C", 6, 0.), ("C", "D", 4, 0.), ("A", "C", 1e-9, 0.), ("B", "D", 1e-9, 0.), ("D", "A", 1e-9, 12.)], "D"); close(I[-1], 6, "battery current", 1e-5)
    xs = (0, 110, 220, 330)
    for a, b, s in zip(xs, xs[1:], ("12 Ω", "6 Ω", "4 Ω")): res(f, P(a, 0), P(b, 0), s, -22)
    wire(f, P(0, 0), P(0, 50), P(220, 50), P(220, 0)); wire(f, P(110, 0), P(110, -50), P(330, -50), P(330, 0)); wire(f, P(0, 0), P(0, -100), P(130, -100)); cell(f, P(210, -100), P(130, -100), "12 V", 28); wire(f, P(210, -100), P(330, -100), P(330, -50))
    for x in xs: f.dot(P(x, 0))
    f.dot(P(330, -50))


def bulb(f, a, b, s, off=30):
    t = dirto(a, b); m = mul(add(a, b), .5); r = 15; f.seg(a, along(m, t + 180, r)); f.seg(along(m, t, r), b); f.circle(m, r, color=INK, w=2.2)
    for u in (45, 135): f.seg(along(m, t + u, r), along(m, t + u + 180, r), w=1.8)
    T16(f, along(m, t + 90, off), s)
@fig
def test_lamps(f):
    I, V = net([("m", "b", 1, 0.), ("a", "m", 1, 0.), ("m", "b", 1, 0.), ("b", "a", 1e-9, 1.)], "b"); close(I[1], 2 / 3, "L3", 1e-6); close(I[0], 1 / 3, "L2", 1e-6)
    y = 90; bulb(f, P(0, y), P(120, y), "L_1"); bulb(f, P(120, y), P(240, y), "L_2"); bulb(f, P(0, 0), P(120, 0), "L_3", -30); bulb(f, P(120, 0), P(240, 0), "L_4", -30); f.seg(P(120, 0), P(120, y)); f.dot(P(120, 0)); f.dot(P(120, y))
    f.seg(P(0, 0), P(0, y)); f.seg(P(240, 0), P(240, y)); f.dot(P(0, 45)); f.dot(P(240, 45)); wire(f, P(0, 45), P(-40, 45), P(-40, -80), P(80, -80)); cell(f, P(160, -80), P(80, -80)); wire(f, P(160, -80), P(280, -80), P(280, 45), P(240, 45))


@fig
def test_tetra(f):
    I, V = net([("A", "B", 3, 0.), ("A", "C", 6, 0.), ("A", "D", 6, 0.), ("B", "C", 6, 0.), ("B", "D", 6, 0.), ("C", "D", 17, 0.), ("B", "A", 1e-9, 2.)], "B"); close(I[-1], 1, "2 ohm", 1e-6); close(I[5], 0, "bridge", 1e-6)
    A, B, C, D = P(0, 0), P(300, 0), P(150, 230), P(150, 82); res(f, A, B, "3 Ω", -22); res(f, A, C, "6 Ω", 24); res(f, B, C, "6 Ω", -24); res(f, A, D, "6 Ω", 22); res(f, D, B, "6 Ω", 22); res(f, D, C); T16(f, P(164, 122), "17 Ω", anchor="start")
    for p, s, o in ((A, "A", (-14, -4)), (B, "B", (14, -4)), (C, "C", (0, 18)), (D, "D", (0, -20))): f.dot(p); T16(f, add(p, o), s, bold=True)


LAMP = ((0, 0), (1, .10), (2, .18), (3, .24), (4, .28), (5, .31))
@fig
def test_lampgraph(f):
    g = Graph(f, P(0, 0), 250, 175, (0, 5), (0, .35))
    for i in range(1, 6): g.vline(i, 0, color="#d5dadd", dash=None, w=1)
    for i in range(1, 8): g.hline(.05 * i, color="#d5dadd", dash=None, w=1)
    g.axes("*V* (V)", "*I* (A)")
    for i in range(1, 6): g.xtick(i, str(i))
    for y in (.1, .2, .3): g.ytick(y, f"{y:.1f}")
    def y(x):
        i = min(int(x), 4); q = [LAMP[max(0, min(5, j))][1] for j in (i - 1, i, i + 1, i + 2)]; u = x - i
        if i == 0: q[0] = -.10
        if i == 4: q[3] = .33
        return .5 * (2 * q[1] + (q[2] - q[0]) * u + (2 * q[0] - 5 * q[1] + 4 * q[2] - q[3]) * u * u + (3 * q[1] - q[0] - 3 * q[2] + q[3]) * u ** 3)
    for a, b in LAMP: close(y(a) if a < 5 else y(4.999999), b, "lamp curve", 1e-5)
    close(3 + 10 * y(3), 5.4, "loop"); g.curve(y, 0, 4.999)


@fig
def test_cable(f):
    L = 330; rect(f, 0, 0, L, 34, "#ffe9b8"); f.seg(P(-60, 17), P(L, 17), color="#b0622d", w=6); T16(f, P(L + 18, 17), "…"); f.fill([P(-20, -8), P(L, -8), P(L, -52), P(-20, -52)], color="#efe3d3")
    for i, x in enumerate((30, 95, 160, 225, 290)): h = 34 * .8 ** i; f.arrow(P(x, 10), P(x, 6 - h), color=CUR, w=2, head=8)
    wire(f, P(-60, 17), P(-110, 17), P(-110, -10)); cell(f, P(-110, -80), P(-110, -10), "battery", 26, anchor="end"); f.seg(P(-110, -80), P(-110, -94)); earth(f, P(-110, -94)); T16(f, P(L / 2, 54), "wire with insulation"); T16(f, P(L / 2, -68), "wet ground"); cur(f, P(-60, 17), P(-10, 17), "*I*", 14)


@fig
def test_five(f):
    I, V = net([("A", "D", 10, 0.), ("A", "E", 10, 0.), ("B", "C", 10, 0.), ("B", "D", 10, 0.), ("B", "E", 10, 0.), ("C", "D", 10, 0.), ("C", "E", 10, 0.), ("D", "E", 10, 0.), ("B", "A", 10 / 3, 30.)], "B"); close(I[-1], 2.4828, "after AC burns out", 1e-4)
    R = 115; Q = dict(zip("ABCDE", (along(P(0, 0), a, R) for a in (234, 306, 18, 90, 162))))
    for a, b in ("AC", "AD", "AE", "BC", "BD", "BE", "CD", "CE", "DE"): f.seg(Q[a], Q[b], color="#8d6e63", w=3)
    for n, a in zip("ABCDE", (200, -20, 18, 90, 162)): f.dot(Q[n]); T16(f, along(Q[n], a, 17), n, bold=True)
    y = Q["A"][1] - 60; wire(f, Q["A"], P(Q["A"][0], y), P(-34, y)); cell(f, P(34, y), P(-34, y), "30 V, 10/3 Ω", 30); wire(f, P(34, y), P(Q["B"][0], y), Q["B"]); T16(f, P(R + 40, 70), "each line: 10 Ω", anchor="start")


@fig
def test_shell(f):
    O = P(0, 0); a = 36; f.ball(O, 3 * a + 9, fill=METAL); f.ball(O, 3 * a, fill="#fff3d6"); f.ball(O, a, fill=METAL)
    for t in range(0, 360, 45): f.arrow(along(O, t, a + 6), along(O, t, 3 * a - 10), color=CUR, w=2)
    f.dim(O, along(O, 112, a), "*a*", off=10); f.dim(O, along(O, 203, 3 * a), "3*a*", off=13); f.dot(O)


@fig
def test_sensor(f):
    A, B, C, D = P(0, 0), P(120, 100), P(240, 0), P(120, -100); I, V = net([("A", "B", 100, 0.), ("B", "C", 100, 0.), ("A", "D", 100, 0.), ("D", "C", 110, 0.), ("B", "D", 100, 0.), ("C", "A", 1e-9, 10.)], "C"); close(abs(I[4]) * 1000, 1.176, "galvanometer", .001)
    res(f, A, B, "100 Ω", 28); res(f, B, C, "100 Ω", 28); res(f, A, D, "100 Ω", -28); res(f, D, C, "sensor", -32); meter(f, B, D); T16(f, P(142, 0), "100 Ω", anchor="start", size=15); wire(f, A, P(-30, 0), P(-30, -150), P(80, -150)); cell(f, P(160, -150), P(80, -150), "10 V", 28); wire(f, P(160, -150), P(270, -150), P(270, 0), C)
    for p in (A, B, C, D): f.dot(p)


@fig
def test_ring(f):
    close((6 + 4.5 + 3) / (2 + 1.5 + 1 + 4.5), 1.5, "current"); cell(f, P(0, 0), P(110, 0), "6 V, 2 Ω", 30); cell(f, P(110, 0), P(230, 0), "4.5 V, 1.5 Ω", 30); cell(f, P(230, 0), P(340, 0), "3 V, 1 Ω", 30); wire(f, P(340, 0), P(370, 0), P(370, -80), P(230, -80)); res(f, P(110, -80), P(230, -80), "4.5 Ω", -22); wire(f, P(110, -80), P(-30, -80), P(-30, 0), P(0, 0))


FIGS.remove(loops)
if __name__ == "__main__":
    loops(None)
    for fn in FIGS: f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(f"class12_physics_3: {len(FIGS)} figures ok")
