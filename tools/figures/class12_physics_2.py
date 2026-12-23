"""Figures for class 12 physics Ch 2, Electrostatic Potential and Capacitance. Equipotential lines are followed along the computed potential
of the charges, and every point of a line is checked to have that potential. Circuit symbols (cap, cell, res, key) are defined here."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class12/physics/2")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
pi, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
METAL, DIEL = "#cfd8dc", "#fff3c4"
def T16(f, p, s, **kw): f.tex(p, s, **{"size": 16, **kw})
def rect(f, x, y, w, h, fill=FILL_GREY): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def sgn(f, p, q, size=14): f.tex(p, "+" if q > 0 else "−", size=size, bold=True, color=RED if q > 0 else BLUE)
def chg(f, p, q, label=None, r=10, off=(0, -24), **kw):
    f.ball(p, r, fill=FILL_RED if q > 0 else FILL_BLUE); sgn(f, p, q, 16)
    if label: T16(f, add(p, off), label, **kw)
def field(ch, p):
    ex = ey = 0
    for q, c in ch:
        dx, dy = p[0] - c[0], p[1] - c[1]; r3 = (dx * dx + dy * dy) ** 1.5; ex += q * dx / r3; ey += q * dy / r3
    return ex, ey
def pot(ch, p): return sum(q / dist(p, c) for q, c in ch)
def root1(fn, a, b):
    fa = fn(a); assert fa * fn(b) < 0
    for _ in range(100):
        m = (a + b) / 2
        if fa * fn(m) > 0: a = m
        else: b = m
    return (a + b) / 2
def contour(ch, p, h=2, n=2000, stop=lambda p: False):
    """Closed line of constant potential through p: step at right angles to the field, then slide back onto the potential."""
    v = pot(ch, p); out = [p]
    for i in range(n):
        e = field(ch, p); m = math.hypot(*e); p = add(p, (-e[1] / m * h, e[0] / m * h))
        for _ in range(3): e = field(ch, p); p = add(p, mul(e, (pot(ch, p) - v) / (e[0] ** 2 + e[1] ** 2)))
        assert abs(pot(ch, p) - v) < 1e-6 * max(abs(v), 1e-3); out.append(p)
        if stop(p) or (i > 8 and dist(p, out[0]) < h * .8): break
    return out + ([out[0]] if dist(out[-1], out[0]) < 2 * h else [])
def ell(f, c, a, b, t0=0, t1=360, **kw): f.path([P(c[0] + a * cos(d2r(t0 + (t1 - t0) * i / 60)), c[1] + b * sin(d2r(t0 + (t1 - t0) * i / 60))) for i in range(61)], **{"color": INK, "w": 2, **kw})
EQ = "#2e7d32"

# ---------------------------------------------------------------- circuit symbols, drawn on the straight wire a -> b
def _mid(a, b, g):
    t = dirto(a, b); m = mul(add(a, b), .5); return t, m, along(m, t + 180, g), along(m, t, g)
def cap(f, a, b, s=None, off=26, h=15, dx=0, **kw):
    t, m, u, v = _mid(a, b, 5); f.seg(a, u); f.seg(v, b)
    for p in (u, v): f.seg(along(p, t + 90, h), along(p, t - 90, h), w=3.4)
    if s: T16(f, add(along(m, t + 90, off), (dx, 0)), s, **kw)
    return u, v
def cell(f, neg, pos, s=None, off=26, **kw):
    """Cell: the long thin line is the positive pole."""
    t, m, u, v = _mid(neg, pos, 4); f.seg(neg, u); f.seg(v, pos); f.seg(along(u, t + 90, 8), along(u, t - 90, 8), w=5); f.seg(along(v, t + 90, 16), along(v, t - 90, 16), w=2.2)
    if s: T16(f, along(m, t + 90, off), s, **kw)
def res(f, a, b, s=None, off=22, **kw):
    t, m, u, v = _mid(a, b, 24); f.seg(a, u); f.seg(v, b); f.path([u] + [along(along(u, t, 4 + 8 * i), t + (90 if i % 2 else -90), 8) for i in range(6)] + [v], color=INK, w=2.2)
    if s: T16(f, along(m, t + 90, off), s, **kw)
def key(f, a, b, s=None, closed=False, off=24, **kw):
    t, m, u, v = _mid(a, b, 13); f.seg(a, u); f.seg(v, b); f.dot(u); f.dot(v); f.seg(u, v if closed else along(u, t + 28, 27))
    if s: T16(f, along(m, t + 90, off), s, **kw)
def term(f, p, s, off): f.ball(p, 4, fill="#ffffff"); T16(f, add(p, off), s, bold=True)
def earth(f, p):
    for j, w in enumerate((13, 9, 4)): f.seg(P(p[0] - w, p[1] - 5 * j), P(p[0] + w, p[1] - 5 * j))


# ---------------------------------------------------------------- work and potential
@fig
def bring(f):
    Q, p, r = P(0, 0), P(130, 0), P(330, 0); f.seg(Q, r, color=GREY, dash="5 4", w=1.4); chg(f, Q, 1, "*Q* (fixed)", r=13, off=(0, -30)); c = P(225, 0)
    f.dot(p); f.dot(r); T16(f, P(130, -20), "P", bold=True); T16(f, P(330, -20), "R", bold=True); chg(f, c, 1, "*q*", off=(0, -24))
    f.arrow(P(236, 0), P(292, 0), color=RED); f.arrow(P(214, 0), P(158, 0), color=GREEN); T16(f, P(270, 24), "electric force", color=RED, size=15); T16(f, P(176, 24), "outer force", color=GREEN, size=15); close(292 - 236, 214 - 158, "equal forces")


@fig
def paths(f):
    Q = P(0, 0); R = along(Q, 8, 250); Pp = along(Q, 62, 120); arc = lambda r, a, b: [along(Q, a + (b - a) * i / 40, r) for i in range(41)]
    a = arc(250, 8, 62) + [Pp]; b = [R] + arc(120, 8, 62); f.path(a, color=BLUE); f.path(b, color=GREEN)
    f.arrow(a[20], a[22], color=BLUE); f.arrow(along(Q, 62, 190), along(Q, 62, 178), color=BLUE); f.arrow(along(Q, 8, 185), along(Q, 8, 173), color=GREEN); f.arrow(b[20], b[22], color=GREEN)
    for r in (120, 250): f.path(arc(r, -8, 78), color=GREY, w=1, dash="3 4")
    chg(f, Q, 1, "*Q*", r=12, off=(0, -26)); f.dot(R); f.dot(Pp); T16(f, add(R, (18, -8)), "R", bold=True); T16(f, add(Pp, (-18, 4)), "P", bold=True)
    w = lambda ps: sum(field([(1, Q)], mul(add(u, v), .5))[0] * (v[0] - u[0]) + field([(1, Q)], mul(add(u, v), .5))[1] * (v[1] - u[1]) for u, v in zip(ps, ps[1:]))
    fine = lambda ps: [add(u, mul(add(v, mul(u, -1)), i / 50)) for u, v in zip(ps, ps[1:]) for i in range(51)]; close(w(fine(a)), w(fine(b)), "same work on both paths", 2e-5); close(w(fine(a)), 1 / 250 - 1 / 120, "work", 2e-5)


@fig
def v_e_graph(f):
    g = Graph(f, P(0, 0), 330, 230, (0, 5), (0, 4)); g.axes("*r*", ""); V, E = lambda r: 1 / r, lambda r: 1 / r ** 2; g.curve(V, .25, 5, BLUE); g.curve(E, .5, 5, RED)
    T16(f, add(g.at(3.4, V(3.4)), (0, 18)), "*V* ∝ 1/*r*", color=BLUE); T16(f, add(g.at(.62, 3), (14, 8)), "*E* ∝ 1/*r*^2", color=RED, anchor="start"); g.xtick(1, "1"); g.ytick(1, "1"); f.dot(g.at(1, 1)); assert V(1) == E(1) and E(3) < V(3) and E(.6) > V(.6)
    T16(f, P(0, 256), "*V* or *E*")


@fig
def zero_points(f):
    k = 8; X = lambda x: P(k * x, 0); f.arrow(X(-6), X(52), color=GREY, w=1.6, head=8); T16(f, add(X(52), (8, 0)), "*x*", anchor="start"); V = lambda x: 3 / abs(x) - 2 / abs(x - 15); assert abs(V(9)) < 1e-12 and abs(V(45)) < 1e-12 and V(-5) > 0
    chg(f, X(0), 1, "3 × 10^{–8} C", off=(0, 26)); chg(f, X(15), -1, "–2 × 10^{–8} C", off=(20, 26))
    for x in (9, 45): f.cross(X(x)); T16(f, add(X(x), (0, 48 if x < 20 else 24)), "*V* = 0", color=RED)
    f.seg(add(X(9), (0, 8)), add(X(9), (0, 38)), color=GREY, dash="3 3", w=1.2)
    f.dim(P(0, -28), P(72, -28), "9 cm", off=-13); f.dim(P(0, -62), P(120, -62), "15 cm", off=-13); f.dim(P(0, -96), P(360, -96), "45 cm", off=-13)


@fig
def shell_graph(f):
    for k, (n, col) in enumerate((("E", RED), ("V", BLUE))):
        g = Graph(f, P(300 * k, 0), 210, 140, (0, 4), (0, 1.15)); g.axes("*r*", f"*{n}*")
        if k == 0: f.seg(g.at(0, 0), g.at(1, 0), color=col, w=4); g.vline(1, 0, 1); g.curve(lambda r: 1 / r ** 2, 1, 4, col); T16(f, add(g.at(1, 1), (8, 6)), "*kq*/*R*^2", anchor="start")
        else: g.curve(lambda r: 1 if r <= 1 else 1 / r, 0, 4, col, n=160); g.vline(1, 0, 1); T16(f, add(g.at(1, 1), (10, 6)), "*kq*/*R*", anchor="start")
        g.xtick(1, "*R*")


@fig
def dipole_geo(f):
    a, th, r = 42, 52, 210; O, pl, mi = P(0, 0), P(0, a), P(0, -a); Q = along(O, 90 - th, r); f.seg(mi, pl, w=2); f.arrow(P(-34, -26), P(-34, 26), color=GREEN); f.vec(P(-50, 0), "p", color=GREEN)
    f.seg(O, Q, color=INK, w=1.8); f.seg(pl, Q, color=GREY, w=1.6); f.seg(mi, Q, color=GREY, w=1.6); r1, r2 = dist(pl, Q), dist(mi, Q); close(r1 ** 2, r * r + a * a - 2 * a * r * cos(d2r(th)), "r1", 1e-6); close(r2 ** 2, r * r + a * a + 2 * a * r * cos(d2r(th)), "r2", 1e-6)
    f.carc(O, 26, 90 - th, 90, color=RED); T16(f, along(O, 90 - th / 2, 38), "*θ*", color=RED); f.dot(Q); T16(f, add(Q, (14, 6)), "P", bold=True); T16(f, add(mul(add(pl, Q), .5), (0, 14)), "*r*_1", halo=True); T16(f, add(mul(Q, .56), (0, -12)), "*r*", halo=True); T16(f, add(mul(add(mi, Q), .5), (10, -14)), "*r*_2", halo=True)
    chg(f, pl, 1, "+*q*", off=(-26, 8)); chg(f, mi, -1, "–*q*", off=(-26, -8)); f.dim(P(-84, -a), P(-84, a), "2*a*", off=18)


# ---------------------------------------------------------------- equipotentials
@fig
def equi_point(f):
    o = P(0, 0); c = 3000
    rs = [c / v for v in (110, 85, 60, 35)]
    for r in rs: f.circle(o, r, color=EQ, w=2)
    gaps = [b - a for a, b in zip(rs, rs[1:])]; assert gaps == sorted(gaps)
    for a in range(0, 360, 45): f.arrow(along(o, a, 11), along(o, a, 106), color=BLUE, w=1.6, head=8)
    chg(f, o, 1); T16(f, P(118, 60), "equal steps of *V*:", anchor="start", size=15); T16(f, P(118, 40), "wider gaps outside", anchor="start", size=15)


@fig
def equi_uniform(f):
    for y in (-55, -18, 18, 55): f.arrow(P(-30, y), P(300, y), color=BLUE, w=1.8, head=9)
    for i, v in enumerate((40, 30, 20, 10)): x = 30 + 70 * i; f.seg(P(x, -78), P(x, 78), color=EQ, w=2.6); T16(f, P(x, 94), f"{v} V", color=EQ)
    f.vec(P(314, 55), "E", color=BLUE)


def two(f, ch, seeds, box=170):
    for x in seeds: f.path(contour(ch, x), color=EQ, w=1.9)

@fig
def equi_dipole(f):
    a = 60; ch = [(1, P(-a, 0)), (-1, P(a, 0))]
    for v in (1 / 28, 1 / 55, 1 / 110):
        x = root1(lambda x: pot(ch, P(x, 0)) - v, -a + 1, -1e-3); L = contour(ch, P(x, 0)); f.path(L, color=EQ, w=1.9); f.path([P(-p[0], p[1]) for p in L], color=EQ, w=1.9)
    f.seg(P(0, -130), P(0, 130), color=EQ, w=2.6); assert pot(ch, P(0, 77)) == 0; T16(f, P(10, 122), "*V* = 0", color=EQ, anchor="start"); chg(f, ch[0][1], 1); chg(f, ch[1][1], -1); T16(f, P(-150, 100), "*V* > 0", color=EQ); T16(f, P(150, 100), "*V* < 0", color=EQ)


@fig
def equi_like(f):
    a = 60; ch = [(1, P(-a, 0)), (1, P(a, 0))]; mid = pot(ch, P(0, 0))
    for v in (1 / 18, 1 / 23, 1 / 27.5):
        x = root1(lambda x: pot(ch, P(x, 0)) - v, -a + 1, -1e-3); L = contour(ch, P(x, 0), 1.5); assert v > mid and all(p[0] < 0 for p in L); f.path(L, color=EQ, w=1.9); f.path([P(-p[0], p[1]) for p in L], color=EQ, w=1.9)
    for v in (1 / 33, 1 / 41, 1 / 55): x = root1(lambda x: pot(ch, P(x, 0)) - v, a + 1, 900); L = contour(ch, P(x, 0)); assert v < mid and min(p[0] for p in L) < 0; f.path(L, color=EQ, w=1.9)
    chg(f, ch[0][1], 1); chg(f, ch[1][1], 1)


@fig
def e_from_v(f):
    c = lambda x, d: P(x, 26 * sin(x / 90) + d)
    for d, s in ((0, "*V*"), (46, "*V* + *δV*")): f.path([c(-120 + 6 * i, d) for i in range(41)], color=EQ); T16(f, add(c(120, d), (10, 0)), s, color=EQ, anchor="start")
    t = math.degrees(math.atan(26 / 90)); L = 46 * cos(d2r(t)); up = along(P(0, 0), t + 90, L); f.seg(P(0, 0), up, color=GREY, dash="4 3", w=1.6); T16(f, P(8, 28), "*δl*", anchor="start"); f.arrow(P(0, 0), along(P(0, 0), t - 90, 56), color=BLUE); f.vec(along(P(0, 0), t - 90, 70), "E", color=BLUE); f.dot(P(0, 0))


@fig
def signs(f):
    for k, (q, n, m, a) in enumerate(((1, "P", "Q", 60), (-1, "A", "B", -30))):
        o = P(250 * k, 0)
        for t in range(0, 360, 45): f.arrow(*((along(o, t, 11), along(o, t, 100)) if q > 0 else (along(o, t, 100), along(o, t, 11))), color=BLUE, w=1.7, head=8)
        chg(f, o, q); u, v = along(o, a, 48), along(o, a, 92); f.dot(u); f.dot(v); T16(f, add(u, (13, 4)), n, bold=True, halo=True); T16(f, add(v, (13, 4)), m, bold=True); s = lambda p: q / dist(p, o); assert (s(u) > s(v)) == (q > 0)


# ---------------------------------------------------------------- energy
@fig
def three(f):
    a, b, c = P(0, 0), P(190, 10), P(80, 120)
    for p, q, s, o in ((a, b, "*r*_{12}", (0, -14)), (a, c, "*r*_{13}", (-18, 8)), (b, c, "*r*_{23}", (20, 8))): f.seg(p, q, color=GREY, dash="5 4", w=1.6); T16(f, add(mul(add(p, q), .5), o), s)
    chg(f, a, 1, "*q*_1", off=(-22, -10)); chg(f, b, 1, "*q*_2", off=(24, -8)); chg(f, c, -1, "*q*_3", off=(0, 24))


@fig
def square4(f):
    d = 140; c = [P(0, d), P(d, d), P(d, 0), P(0, 0)]; f.path(c + c[:1], color=GREY, w=1.6); f.seg(c[0], c[2], color=GREY, dash="4 4", w=1.3); f.seg(c[1], c[3], color=GREY, dash="4 4", w=1.3); qs = (1, -1, 1, -1)
    u = sum(qs[i] * qs[j] * d / dist(c[i], c[j]) for i in range(4) for j in range(i)); close(u, -(4 - sqrt(2)), "energy", 1e-9)
    for q, p, n, o in zip(qs, c, "ABCD", ((-26, 14), (26, 14), (26, -14), (-26, -14))): chg(f, p, q, f"{n}  {'+' if q > 0 else '–'}*q*", off=(o[0] * 1.2, o[1]))
    f.dim(P(0, -30), P(d, -30), "*d*", off=-13)


@fig
def pair_outer(f):
    f.seg(P(-150, 0), P(150, 0), color=GREY, w=1.5); chg(f, P(-110, 0), 1, "7 μC", off=(0, 25)); chg(f, P(110, 0), -1, "–2 μC", off=(0, 25)); f.cross(P(0, 0)); T16(f, P(0, 22), "origin"); f.dim(P(-110, -26), P(0, -26), "9 cm", off=-13); f.dim(P(0, -26), P(110, -26), "9 cm", off=-13)
    for s in (-1, 1): f.arrow(P(s * 20, 48), P(s * 70, 48), color=BLUE, w=2); f.vec(P(s * 84, 48), "E", color=BLUE)


@fig
def dipole_turn(f):
    th = 50; a = 56; p, m = along(P(0, 0), th, a), along(P(0, 0), th + 180, a)
    for y in (-66, -22, 22, 66): f.arrow(P(-130, y), P(130, y), color="#90caf9", w=2, head=9)
    f.vec(P(142, 66), "E", color=BLUE); f.seg(m, p, w=3); f.carc(P(0, 0), 30, 0, th, color=RED); T16(f, along(P(0, 0), th / 2, 44), "*θ*", color=RED); chg(f, p, 1, "+*q*", off=(-8, 23)); chg(f, m, -1, "–*q*", off=(8, -24)); f.arrow(P(-46, -14), add(P(-46, -14), mul(unit(th), 46)), color=GREEN, w=2.2); f.vec(P(-50, 16), "p", color=GREEN)


@fig
def dipole_u(f):
    g = Graph(f, P(0, 0), 330, 150, (0, 360), (-1, 1)); g.axes("*θ*", "*U*", y0=0); U = lambda t: -cos(d2r(t)); g.curve(U, 0, 360); g.ytick(1, "+*pE*"); g.ytick(-1, "–*pE*")
    for t in (90, 180, 270, 360): g.xtick(t, f"{t}°", dx=14 if t in (90, 270) else 0, dy=-17 if t != 90 else -17)
    f.dot(g.at(0, -1)); f.dot(g.at(180, 1)); T16(f, add(g.at(0, -1), (14, -14)), "stable", color=GREEN, anchor="start", size=15); T16(f, add(g.at(180, 1), (0, 14)), "unstable", color=RED, size=15)


# ---------------------------------------------------------------- conductors, dielectrics
@fig
def pillbox(f):
    rect(f, -150, -80, 300, 80, METAL); T16(f, P(-90, -56), "metal: *E* = 0")
    for x in (-120, -90, -60, -30, 0, 30, 60, 90, 120): sgn(f, P(x, -8), 1); f.arrow(P(x, 6), P(x, 64), color=BLUE, w=1.8, head=8)
    f.path([P(-18, -28), P(-18, 30)], color="#e65100", w=2.2); f.path([P(18, -28), P(18, 30)], color="#e65100", w=2.2); ell(f, P(0, 30), 18, 6, color="#e65100"); ell(f, P(0, -28), 18, 6, color="#e65100"); T16(f, P(28, -36), "*δS*", color="#e65100", anchor="start"); T16(f, P(134, 44), "*E* = *σ*/*ε*_0", color=BLUE, anchor="start")


@fig
def shield(f):
    xs = 95; rect(f, -xs, -60, 2 * xs, 120, METAL); ell(f, P(0, 0), 50, 32); f.fill([P(50 * cos(d2r(t)), 32 * sin(d2r(t))) for t in range(0, 360, 6)], "#ffffff"); ell(f, P(0, 0), 50, 32)
    for y in (-45, -15, 15, 45): bend = [P(-190 + 2 * t * (1 - t) * 50 + t * t * 78, 1.25 * y * (1 - t) ** 2 + y * (2 * t * (1 - t) + t * t)) for t in [i / 20 for i in range(21)]]; close(bend[-2][1], bend[-1][1], "meets the metal at right angles", .06); f.path(bend, color=BLUE, w=1.8); f.arrow(bend[-1], P(-xs - 2, y), color=BLUE, w=1.8, head=9); f.path([P(-q[0], q[1]) for q in bend], color=BLUE, w=1.8); f.arrow(P(xs, y), P(xs + 20, y), color=BLUE, w=1.8, head=9); sgn(f, P(-xs + 9, y), -1); sgn(f, P(xs - 9, y), 1)
    for y in (88, -88): f.arrow(P(-190, y), P(190, y), color=BLUE, w=1.8, head=9)
    T16(f, P(0, 8), "hole"); T16(f, P(0, -12), "*E* = 0"); T16(f, P(0, 47), "*E* = 0", size=15)


@fig
def two_balls(f):
    R, r = 60, 20; a, b = P(0, 0), P(280, 0); f.path([P(R, 0), P(130, -14), P(200, -14), P(280 - r, 0)], color=INK, w=1.8); f.ball(a, R, fill=METAL); f.ball(b, r, fill=METAL); n1, n2 = 24, 14; close((R / n1) ** 2 / (r / n2) ** 2, R / r, "area density goes with 1/radius", .1)
    for i in range(n1): sgn(f, along(a, 360 * i / n1, R + 9), 1)
    for i in range(n2): sgn(f, along(b, 360 * (i + .5) / n2, r + 9), 1)
    f.dim(a, along(a, 90, R), "*R*_1", off=16); T16(f, P(280, -44), "*R*_2")


@fig
def polar(f):
    def mol(c, ang, s=8):
        ell(f, c, 0.1, 0.1); u = along(c, ang, s); v = along(c, ang + 180, s); ps = [add(c, add(mul(unit(ang), (s + 8) * cos(d2r(t))), mul(unit(ang + 90), 10 * sin(d2r(t))))) for t in range(0, 366, 6)]; f.fill(ps, "#ffffff"); f.path(ps, color=INK, w=1.6); sgn(f, u, 1, 13); sgn(f, v, -1, 13)
    for k, y in ((0, 0), (1, -130)):
        T16(f, P(-14, y + 56), "non-polar" if k == 0 else "polar", bold=True, anchor="start")
        for j, x0 in enumerate((0, 250)):
            for i, (dx, dy) in enumerate(((10, 24), (60, 24), (110, 24), (10, -14), (60, -14), (110, -14))):
                c = P(x0 + dx, y + dy)
                if k == 0 and j == 0: f.ball(c, 11, fill="#ffffff"); T16(f, c, "±", size=14)
                else: mol(c, 0 if k == 0 else ((100, 215, 330, 20, 250, 145) if j == 0 else (18, -22, 10, -14, 25, -8))[i])
            T16(f, P(x0 + 60, y - 42), "no field" if j == 0 else "field", size=15)
        f.arrow(P(385, y + 5), P(425, y + 5), color=BLUE); f.vec(P(405, y + 22), "E", color=BLUE)


@fig
def slab_charges(f):
    rect(f, -112, -70, 10, 140, FILL_RED); rect(f, 102, -70, 10, 140, FILL_BLUE); rect(f, -70, -70, 140, 140, DIEL)
    for y in (-54, -18, 18, 54):
        sgn(f, P(-107, y), 1, 13); sgn(f, P(107, y), -1, 13); f.arrow(P(-99, y), P(-74, y), color=BLUE, w=1.6, head=7); f.arrow(P(74, y), P(99, y), color=BLUE, w=1.6, head=7)
        for i in range(4): x = -53 + 35.3 * i; ell(f, P(x, y), 16, 8, color=GREY, w=1.3); sgn(f, P(x - 8, y), -1, 12); sgn(f, P(x + 8, y), 1, 12)
    f.arrow(P(-22, 86), P(22, 86), color=GREEN); f.vec(P(38, 86), "P", color=GREEN); T16(f, P(-66, -86), "–*σ*_p", color=BLUE); T16(f, P(66, -86), "+*σ*_p", color=RED); T16(f, P(-107, 86), "+*σ*", color=RED); T16(f, P(107, 86), "–*σ*", color=BLUE)


# ---------------------------------------------------------------- capacitors
@fig
def two_cond(f):
    a, b = P(0, 0), P(200, 0); ell(f, a, 40, 52); ell(f, b, 46, 40); f.fill([P(40 * cos(d2r(t)), 52 * sin(d2r(t))) for t in range(0, 360, 6)], FILL_RED); f.fill([P(200 + 46 * cos(d2r(t)), 40 * sin(d2r(t))) for t in range(0, 360, 6)], FILL_BLUE); ell(f, a, 40, 52); ell(f, b, 46, 40)
    T16(f, a, "+*Q*", color=RED); T16(f, b, "–*Q*", color=BLUE)
    for t, bow in ((50, 40), (25, 16), (0, 0), (-25, -16), (-50, -40)):
        p = P(40 * cos(d2r(t)), 52 * sin(d2r(t))); q = P(200 - 46 * cos(d2r(t)), 40 * sin(d2r(t))); ps = [add(add(mul(p, 1 - s / 30), mul(q, s / 30)), (0, bow * 4 * s / 30 * (1 - s / 30) * .7)) for s in range(31)]; f.path(ps, color=BLUE, w=1.8); f.arrow(ps[15], ps[18], color=BLUE, w=1.8, head=9)


@fig
def plates(f):
    f.poly([P(0, 60), P(230, 60), P(270, 84), P(40, 84)], fill=FILL_RED); f.poly([P(0, 0), P(230, 0), P(270, 24), P(40, 24)], fill=FILL_BLUE)
    for x in range(20, 240, 30): f.arrow(P(x, 58), P(x, 4), color=BLUE, w=1.8, head=8)
    T16(f, P(135, 72), "+*Q*,  area *A*", color=RED); T16(f, P(115, -14), "–*Q*", color=BLUE); f.dim(P(-14, 0), P(-14, 60), "*d*"); f.vec(P(246, 42), "E", color=BLUE); T16(f, P(290, 100), "*E* = 0", anchor="start"); T16(f, P(290, -8), "*E* = 0", anchor="start")


def gap(f, layers, w=220, s=1, names=True):
    """Horizontal plates with layers [(height, fill, label)] from the bottom up."""
    y = 0; H = sum(h for h, *_ in layers); rect(f, 0, -9, w, 9, FILL_BLUE); rect(f, 0, H, w, 9, FILL_RED)
    for h, c, t in layers:
        if c: rect(f, 0, y, w, h, c)
        if t: T16(f, P(w / 2, y + h / 2), t)
        y += h
    return H


@fig
def slab_part(f):
    d = 100; H = gap(f, [(75, DIEL, "dielectric *K*"), (25, None, "free")]); close(H, d, "gap"); f.dim(P(-14, 0), P(-14, 100), "*d*"); f.dim(P(234, 0), P(234, 75), "¾ *d*", off=-24); f.dim(P(234, 75), P(234, 100), "¼ *d*", off=-24)


@fig
def series(f):
    y = 70; cap(f, P(0, y), P(130, y), "*C*_1", 46); cap(f, P(130, y), P(260, y), "*C*_2", 46); f.seg(P(0, 0), P(0, y)); f.seg(P(260, 0), P(260, y)); cell(f, P(260, 0), P(0, 0), "*V*", 28)
    for x, q in ((41, 1), (89, -1), (171, 1), (219, -1)): T16(f, P(x, y + 14), "+*Q*" if q > 0 else "–*Q*", size=15, color=RED if q > 0 else BLUE)
    f.dim(P(20, y - 26), P(110, y - 26), "*V*_1", off=-13); f.dim(P(150, y - 26), P(240, y - 26), "*V*_2", off=-13)
    f.path([P(66, y + 28), P(66, y - 20), P(194, y - 20), P(194, y + 28), P(66, y + 28)], color=GREEN, w=1.5, dash="4 4"); T16(f, P(132, y + 14), "island", color=GREEN, size=15)


@fig
def parallel(f):
    for x, s in ((0, None), (100, "*C*_1"), (200, "*C*_2")):
        a, b = P(x, 100), P(x, 0)
        if s: cap(f, a, b, s, 32)
        else: cell(f, b, a, "*V*", 28)
    f.seg(P(0, 100), P(200, 100)); f.seg(P(0, 0), P(200, 0)); f.dot(P(100, 100)); f.dot(P(100, 0))
    for x, n in ((100, "1"), (200, "2")): T16(f, P(x - 36, 64), f"+*Q*_{n}", size=15, color=RED); T16(f, P(x - 36, 36), f"–*Q*_{n}", size=15, color=BLUE)


@fig
def net4(f):
    y = 90
    for i in range(3): cap(f, P(90 * i, y), P(90 * i + 90, y), f"*C*_{i + 1}", 28)
    cap(f, P(0, 34), P(270, 34), "*C*_4", 28)
    for x in (0, 270): f.seg(P(x, -40), P(x, y)); f.dot(P(x, 34))
    cell(f, P(270, -40), P(0, -40), "500 V", 28); close(10 / 3 + 10, 13.33, "total", .01); T16(f, P(286, y), "each 10 μF", anchor="start")


@fig
def qv_area(f):
    g = Graph(f, P(0, 0), 230, 160, (0, 1.15), (0, 1.15)); g.axes("charge", "voltage"); g.shade(lambda x: x, 0, 1); g.curve(lambda x: x, 0, 1.1); g.vline(1, 0, 1); g.hline(1, 0, 1); g.xtick(1, "*Q*"); g.ytick(1, "*V*"); g.shade(lambda x: x, .55, .6, "#64b5f6"); T16(f, g.at(.7, .2), "½*QV*"); close(area(lambda x: x, 0, 1), .5, "area")


@fig
def share(f):
    for k, x in enumerate((0, 210)):
        cap(f, P(x, 90), P(x, 0), "*C*", 28); T16(f, P(x - 12, 62), "+*Q*" if k == 0 else "+½*Q*", size=15, color=RED, anchor="end"); T16(f, P(x - 12, 28), "–*Q*" if k == 0 else "–½*Q*", size=15, color=BLUE, anchor="end")
        if k: cap(f, P(x + 110, 90), P(x + 110, 0), "*C*", 28); f.seg(P(x, 90), P(x + 110, 90)); f.seg(P(x, 0), P(x + 110, 0)); T16(f, P(x + 98, 62), "+½*Q*", size=15, color=RED, anchor="end"); T16(f, P(x + 98, 28), "–½*Q*", size=15, color=BLUE, anchor="end")
    f.arrow(P(60, 45), P(110, 45), color=GREY); T16(f, P(0, -20), "*V*"); T16(f, P(265, -20), "½*V* on each")


@fig
def keys2(f):
    y = 100; key(f, P(0, y), P(120, y), "*K*_1", closed=True); key(f, P(120, y), P(240, y), "*K*_2"); cell(f, P(0, 0), P(0, y), "*V*_0", 30); cap(f, P(120, y), P(120, 0), "*C*_1", -30); cap(f, P(240, y), P(240, 0), "*C*_2", -30); f.seg(P(0, 0), P(240, 0)); f.dot(P(120, y)); f.dot(P(120, 0))


@fig
def keys3(f):
    y = 100; cap(f, P(0, y), P(110, y), "*C*_1 = 6 μF", 28); key(f, P(110, y), P(210, y), "*K*_1", closed=True); key(f, P(210, y), P(320, y), "*K*_2"); cell(f, P(0, 0), P(0, y), "9 V", 34); cap(f, P(210, y), P(210, 0), "*C*_2 = 3 μF", -22, anchor="end"); cap(f, P(320, y), P(320, 0), "*C*_3 = 3 μF", 22, anchor="start"); f.seg(P(0, 0), P(320, 0)); f.dot(P(210, y)); f.dot(P(210, 0))


@fig
def cap_circuit(f):
    cap(f, P(0, 120), P(120, 120), "4 μF", 28); res(f, P(120, 120), P(240, 120), "10 Ω"); res(f, P(0, 60), P(240, 60), "2 Ω"); f.poly([P(40, -26), P(200, -26), P(200, 26), P(40, 26)], fill="#f5f5f5"); cell(f, P(120, 0), P(0, 0)); res(f, P(120, 0), P(240, 0)); T16(f, P(60, -42), "2.5 V"); T16(f, P(180, -42), "0.5 Ω")
    for x in (0, 240): f.seg(P(x, 0), P(x, 120)); f.dot(P(x, 60))
    close(2.5 / 2.5 * 2 * 4, 8, "charge in microcoulomb")


# ---------------------------------------------------------------- JEE
@fig
def ball_v(f):
    g = Graph(f, P(0, 0), 320, 190, (0, 4), (0, 1.6)); g.axes("*r*", "*V*"); s = lambda r: 1.5 - r * r / 2 if r < 1 else 1 / r; g.curve(s, 0, 4, RED, n=160); f.seg(g.at(0, 1), g.at(1, 1), color=BLUE, w=2.6); g.vline(1, 0, 1); g.xtick(1, "*R*"); g.ytick(1, "*kQ*/*R*"); g.ytick(1.5, "1.5 *kQ*/*R*"); T16(f, add(g.at(.8, 1.25), (16, 6)), "solid ball", color=RED, anchor="start"); T16(f, g.at(.5, .88), "shell", color=BLUE); close(slope(s, .999, 1e-6), slope(s, 1.001, 1e-6), "same slope", .01)


@fig
def shells2(f):
    o = P(0, 0); f.circle(o, 90, color=INK, w=3); f.circle(o, 30, color=INK, w=3); T16(f, P(0, 0), "2 nC"); T16(f, P(-62, 84), "6 nC", anchor="end"); f.fill([P(87, 6), P(94, 6), P(94, -6), P(87, -6)], "#ffffff"); f.seg(P(30, 0), P(120, 0)); key(f, P(120, 0), P(175, 0)); f.seg(P(175, 0), P(175, -30)); earth(f, P(175, -30)); T16(f, P(0, -44), "10 cm"); T16(f, P(0, -108), "30 cm"); close(90 / 30, 3, "radii")


@fig
def ball_thick(f):
    o = P(0, 0); k = 20; f.fill([along(o, t, 6 * k) for t in range(0, 360, 4)], METAL); f.fill([along(o, t, 3 * k) for t in range(0, 360, 4)], "#ffffff"); f.circle(o, 6 * k, color=INK, w=2); f.circle(o, 3 * k, color=INK, w=2); f.ball(o, 2 * k, fill=METAL); T16(f, o, "40 nC")
    for t in range(0, 360, 30): sgn(f, along(o, t, 3 * k + 8), -1); sgn(f, along(o, t, 6 * k - 9), 1); sgn(f, along(o, t + 15, 2 * k - 7), 1, 12)
    for r, a, s in ((2, 62, "2 cm"), (3, 4, "3 cm"), (6, -20, "6 cm")): p = along(o, a, r * k); f.seg(p, P(150, p[1]), color=GREY, w=1.2); T16(f, P(156, p[1]), s, anchor="start")


@fig
def three_layers(f):
    H = gap(f, [(40, METAL, "metal, 2 mm"), (40, DIEL, "*K* = 4, 2 mm"), (40, None, "air, 2 mm")]); f.dim(P(-14, 0), P(-14, H), "6 mm", off=28); close(2 / 4 + 2, 2.5, "effective gap")


@fig
def unequal_plates(f):
    a, b, c, d = 1.77, 3.54, -3.54, 1.77; close(a + b, 5.31, "left"); close(c + d, -1.77, "right"); rect(f, 0, 0, 26, 150, METAL); rect(f, 130, 0, 26, 150, METAL)
    for x, q, an in ((-8, a, "end"), (34, b, "start"), (122, c, "end"), (164, d, "start")): T16(f, P(x, 75 if x not in (122,) else 45), f"{'+' if q > 0 else '–'}{abs(q)}", anchor=an, color=RED if q > 0 else BLUE)
    for y in (18, 110, 134): f.arrow(P(28, y), P(128, y), color=BLUE, w=1.7, head=8)
    T16(f, P(13, -18), "5.31 nC"); T16(f, P(143, -18), "–1.77 nC"); T16(f, P(78, 168), "all in nC", size=15)


@fig
def bridge(f, C6="6 μF"):
    A, B, Pp, Q = P(0, 0), P(300, 0), P(150, 85), P(150, -85); f.seg(P(-30, 0), A); f.seg(B, P(330, 0)); cap(f, A, Pp, "2 μF", 30, dx=-14); cap(f, Pp, B, "4 μF", 30, dx=14); cap(f, A, Q, "3 μF", -30, dx=-14); cap(f, Q, B, C6, -30, dx=14); cap(f, Pp, Q, "5 μF", 22, anchor="start")
    for p, s, o in ((Pp, "P", (0, 18)), (Q, "Q", (0, -18)), (P(-30, 0), "A", (-14, 0)), (P(330, 0), "B", (14, 0))): f.dot(p); T16(f, add(p, o), s, bold=True)
    for p in (A, B): f.dot(p)


@fig
def switch_heat(f):
    cap(f, P(0, 90), P(120, 90), "3 μF", 32); cap(f, P(120, 90), P(240, 90), "6 μF", 32); f.seg(P(0, 0), P(0, 90)); f.seg(P(240, 0), P(240, 90)); key(f, P(240, 0), P(150, 0)); cell(f, P(150, 0), P(0, 0), "30 V", 28); T16(f, P(38, 106), "+60", size=15, color=RED); T16(f, P(82, 106), "–60", size=15, color=BLUE); T16(f, P(180, 66), "uncharged", size=15); T16(f, P(60, 66), "60 μC", size=15); close((60 + 20) / 3 + 20 / 6, 30, "loop")


@fig
def slab_force(f):
    rect(f, 0, 60, 200, 9, FILL_RED); rect(f, 0, -9, 200, 9, FILL_BLUE); rect(f, 95, 4, 210, 52, DIEL); T16(f, P(250, 30), "*K*"); f.arrow(P(95, 30), P(38, 30), color=RED); f.vec(P(28, 30), "F", color=RED); f.dim(P(95, 86), P(200, 86), "*x*"); f.dim(P(318, 0), P(318, 60), "*d*", off=-14); f.seg(P(0, 64), P(-50, 64)); f.seg(P(0, -4), P(-50, -4)); cell(f, P(-50, -4), P(-50, 64), "*V*", 26)


@fig
def two_slabs(f):
    H = gap(f, [(35, "#dcedc8", "*k*_2"), (60, DIEL, "*k*_1")], w=180); f.dim(P(194, 0), P(194, 35), "*d*_2", off=-18); f.dim(P(194, 35), P(194, 95), "*d*_1", off=-18)


@fig
def ring_u(f):
    g = Graph(f, P(0, 0), 330, 140, (-4, 4), (-1.1, 0)); U = lambda z: -1 / sqrt(1 + z * z); g.axes("*z*", "*U*", y0=0); g.curve(U, -4, 4); f.dot(g.at(0, -1)); T16(f, add(g.at(0, -1), (10, -12)), "–*kQq*/*R*", anchor="start"); close(slope(U, 0), 0, "slope"); [g.xtick(z, s, dy=15) for z, s in ((-1, "–*R*"), (1, "*R*"))]


@fig
def mid_u(f):
    g = Graph(f, P(0, 0), 300, 170, (-1, 1), (-5, 0)); U = lambda x: -2 / (1 - x * x); g.axes("*x*", "*U*", y0=0); e = sqrt(1 - .4); g.curve(U, -e, e); f.dot(g.at(0, -2)); T16(f, add(g.at(0, -2), (6, 16)), "–2*kq*^2/*d*", anchor="start")
    for x, s in ((-1, "–*d*"), (1, "*d*")): g.vline(x, -5, 0); T16(f, add(g.at(x, 0), (0, 15)), s)
    close(slope(U, 0), 0, "slope"); assert U(.3) < U(0)


@fig
def lift_disc(f):
    gap(f, [(100, None, None)], w=260); rect(f, 100, 0, 60, 8, "#ffcc80"); f.arrow(P(130, 8), P(130, 62), color=RED); f.vec(P(144, 52), "F", color=RED); f.arrow(P(130, -9), P(130, -50), color=INK); T16(f, P(152, -40), "*mg*"); f.dim(P(276, 0), P(276, 100), "*d*", off=-14); f.dim(P(100, 80), P(160, 80), "2*r*")


# ---------------------------------------------------------------- tests
@fig
def test_invr(f):
    g = Graph(f, P(0, 0), 270, 170, (0, 6), (0, 120)); g.axes("1/*r* (m^{–1})", "*V* (volt)"); g.curve(lambda x: 18 * x, 0, 6)
    for x in (1, 2, 3, 4, 5, 6): g.xtick(x, str(x))
    for y in (30, 60, 90): g.ytick(y, str(y))
    g.vline(5, 0, 90); g.hline(90, 0, 5); f.dot(g.at(5, 90)); close(9e9 * 2e-9 * 5, 90, "point on the line", 1e-9)


@fig
def test_net(f):
    cap(f, P(0, 60), P(110, 60), "3 μF", 28); cap(f, P(130, 100), P(250, 100), "2 μF", 28); cap(f, P(130, 20), P(250, 20), "4 μF", 28)
    f.seg(P(110, 60), P(130, 60)); f.seg(P(130, 20), P(130, 100)); f.seg(P(250, 20), P(250, 100)); f.seg(P(250, 60), P(280, 60)); f.seg(P(280, 60), P(280, -40)); f.seg(P(0, 60), P(0, -40)); cell(f, P(280, -40), P(0, -40), "36 V", 28); f.dot(P(130, 60)); f.dot(P(250, 60))


@fig
def test_vx(f):
    g = Graph(f, P(0, 0), 300, 150, (0, 7), (0, 70)); g.axes("*x* (cm)", "*V* (volt)"); f.path([g.at(*p) for p in ((0, 0), (2, 60), (5, 60), (6, 0), (7, 0))])
    for x in range(1, 8): g.xtick(x, str(x))
    for y in (20, 40, 60): g.ytick(y, str(y)); g.hline(y, 0, 7, w=.8)


@fig
def test_pump(f):
    y = 110; cell(f, P(0, 0), P(0, y), "60 V", 44); f.seg(P(0, y), P(110, y)); f.seg(P(170, y), P(280, y)); f.dot(P(110, y)); f.dot(P(170, y)); T16(f, P(110, y + 18), "1"); T16(f, P(170, y + 18), "2")
    arm = P(140, 72); f.dot(arm); f.seg(arm, P(114, y - 5)); f.seg(arm, P(140, 65)); cap(f, P(140, 72), P(140, 0), "2 μF", 24, anchor="start"); cap(f, P(280, y), P(280, 0), "10 μF", 24, anchor="start"); f.seg(P(0, 0), P(280, 0)); f.dot(P(140, 0)); T16(f, P(158, 78), "S", bold=True)


@fig
def test_hoop(f):
    R = 100; o = P(0, 0); f.circle(o, R, color=INK, w=2.4); s = (9e9 * 4e-14 * .5 / (5e-4 * 9.8)) ** (1 / 3); a = 2 * math.degrees(math.asin(s / 1.0)); b = along(o, 40, R); chg(f, P(0, -R), 1, "*Q* (fixed)", off=(0, -26)); chg(f, b, 1, "bead *q*", off=(48, 6)); f.dot(P(0, R)); T16(f, P(0, R + 16), "top"); f.dim(o, along(o, 180, R), "*R*", off=-12); f.dot(o); f.arrow(P(-150, 40), P(-150, -10), color=GREY, w=2); f.vec(P(-166, 14), "g")


@fig
def test_star(f):
    O = P(0, 0); f.dot(O); T16(f, P(-12, -18), "O", bold=True)
    for a, c, v, d, an in ((150, "2 μF", "30 V", 30, "middle"), (30, "3 μF", "10 V", 30, "middle"), (270, "5 μF", "–6 V", 24, "start")):
        e = along(O, a, 120); cap(f, O, e, c, d if a != 150 else -30, anchor=an); f.ball(e, 4, fill="#ffffff"); T16(f, add(along(e, a, 30 if a != 270 else 18), (0, 0)), v)


if __name__ == "__main__":
    for fn in FIGS: f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(f"class12_physics_2: {len(FIGS)} figures ok")
