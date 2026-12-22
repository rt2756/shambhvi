"""Figures for class 12 physics Ch 1, Electric Charges and Fields. Forces and fields are added as vectors from Coulomb's law and drawn to one
scale in each figure. Field lines are followed step by step along the computed field; the number of lines at a charge goes with its size."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class12/physics/1")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
pi, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
METAL, GAUSS = "#cfd8dc", "#e65100"
def T16(f, p, s, **kw): f.tex(p, s, **{"size": 16, **kw})
def rect(f, x, y, w, h, fill=FILL_GREY): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def chg(f, p, q, label=None, r=10, off=(0, -24), **kw):
    """Charge: red with + or blue with a minus sign."""
    f.ball(p, r, fill=FILL_RED if q > 0 else FILL_BLUE); f.tex(add(p, (0, 0)), "+" if q > 0 else "−", size=16, bold=True, color=RED if q > 0 else BLUE)
    if label: T16(f, add(p, off), label, **kw)
def field(ch, p):
    """Field of point charges [(q, (x, y))] with k = 1."""
    ex = ey = 0
    for q, c in ch:
        dx, dy = p[0] - c[0], p[1] - c[1]; r3 = (dx * dx + dy * dy) ** 1.5; ex += q * dx / r3; ey += q * dy / r3
    return ex, ey
def trace(E, p, s=1, h=2.5, stop=lambda p: False, n=1200):
    """Points along the field line through p; s = -1 goes against the field."""
    def u(p): e = E(p); m = math.hypot(*e) or 1; return (s * e[0] / m, s * e[1] / m)
    out = [p]
    for _ in range(n):
        a = u(p); b = u(add(p, mul(a, h / 2))); p = add(p, mul(b, h)); out.append(p)
        if stop(p): break
    return out
def draw_line(f, ps, s=1, at=.5, color=BLUE, w=1.8):
    f.path(ps, color=color, w=w); L = [0]
    for a, b in zip(ps, ps[1:]): L.append(L[-1] + dist(a, b))
    i = next(i for i, l in enumerate(L) if l >= at * L[-1]); i = min(max(i, 2), len(ps) - 3); a, b = (ps[i - 2], ps[i + 2]) if s > 0 else (ps[i + 2], ps[i - 2]); f.arrow(a, b, color=color, w=w, head=9)
def lines(f, ch, box, per=12, r=10, only=None, off=.5, at=.5, flux=False):
    """Field lines of a set of charges: `per` lines for each unit of charge, at equal angles, out of the positive (or into the negative) charges in `only`.
    flux=True (all charges on one level line): the lines start so that each carries the same flux in space. Then the number that ends on a charge is right too."""
    x0, y0, x1, y1 = box; E = lambda p: field(ch, p); ends = []
    for i, (q, c) in enumerate(ch):
        if only is not None and i not in only: continue
        n = round(per * abs(q)); s = 1 if q > 0 else -1
        for j in range(n):
            m = n // 2; an = (1 if j < m else -1) * math.degrees(math.acos(1 - 2 * (j % m + .5) / m)) if flux else 360 * (j + off) / n; st = along(c, an, r); hit = lambda p: any(dist(p, d) < r for k, (_, d) in enumerate(ch) if k != i)
            ps = trace(E, st, s, stop=lambda p: hit(p) or not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1)); draw_line(f, ps, s, at); ends.append(ps[-1])
    return ends
def ell(f, c, a, b, t0=0, t1=360, **kw): f.path([P(c[0] + a * cos(d2r(t0 + (t1 - t0) * i / 60)), c[1] + b * sin(d2r(t0 + (t1 - t0) * i / 60))) for i in range(61)], **{"color": INK, "w": 2, **kw})
def cube(f, o, a, sk=(.42, .3), hidden=True):
    """Corner points of a cube: x to the right, y up, z to the back."""
    c = lambda x, y, z: P(o[0] + a * (x + sk[0] * z), o[1] + a * (y + sk[1] * z))
    for p, q in (((0,0,0),(1,0,0)),((1,0,0),(1,1,0)),((1,1,0),(0,1,0)),((0,1,0),(0,0,0)),((1,0,0),(1,0,1)),((1,1,0),(1,1,1)),((0,1,0),(0,1,1)),((1,0,1),(1,1,1)),((0,1,1),(1,1,1))): f.seg(c(*p), c(*q))
    if hidden:
        for q in ((1,0,1),(0,1,1),(0,0,0)): f.seg(c(0,0,1), c(*q), color=GREY, dash="4 4", w=1.4)
    return c


# ---------------------------------------------------------------- charge
@fig
def rods(f):
    for k, (q1, q2, s) in enumerate(((1, 1, "glass and glass: repel"), (-1, -1, "plastic and plastic: repel"), (1, -1, "glass and plastic: attract"))):
        x = 190 * k; same = q1 * q2 > 0; d = 34 if same else 13; f.seg(P(x - 55, 100), P(x + 55, 100), w=3)
        for sg, q in ((-1, q1), (1, q2)):
            top = P(x + 24 * sg, 100); foot = P(x + d * sg, 45); f.rope(top, foot); c = FILL_RED if q > 0 else FILL_BLUE; rect(f, foot[0] - 7, 0, 14, 45, c)
            for y in (10, 23, 36): f.tex(P(foot[0], y), "+" if q > 0 else "−", size=14, bold=True, color=RED if q > 0 else BLUE)
            f.arrow(P(foot[0] + sg * (12 if same else -0), -16), P(foot[0] + sg * (36 if same else -0) + (0 if same else 0), -16), color=GREEN, w=2) if same else f.arrow(P(foot[0] + sg * 30, -16), P(foot[0] + sg * 6, -16), color=GREEN, w=2)
        T16(f, P(x, -38), s, size=14)


@fig
def electroscope(f):
    for k, ang in enumerate((3, 28)):
        x = 230 * k; rect(f, x - 60, 0, 120, 110, "#ffffff"); rect(f, x - 14, 104, 28, 12, "#ffe0b2"); f.seg(P(x, 62), P(x, 140), w=4); f.ball(P(x, 148), 10, fill=METAL)
        for s in (-1, 1): f.seg(P(x, 64), along(P(x, 64), 270 + s * ang, 48), color="#b8860b", w=3)
        if k:
            for s in (-1, 1):
                for t in (22, 40): f.tex(add(along(P(x, 64), 270 + s * ang, t), (s * 9, 3)), "+", size=14, color=RED, bold=True)
            rect(f, x + 11, 142, 90, 13, FILL_RED); T16(f, P(x + 56, 168), "charged rod")
            T16(f, P(x + 70, 84), "case", anchor="start"); T16(f, P(x + 70, 40), "gold leaves", anchor="start"); f.seg(P(x + 66, 40), P(x + 22, 32), color=GREY, w=1.3)
        T16(f, P(x, -18), "no charge" if not k else "charge on the leaves")


@fig
def induction(f):
    for k, s in enumerate(("1 rod comes near", "2 earth connected", "3 wire away", "4 rod away")):
        x = 190 * k; c = P(x + 20, 50); f.ball(c, 30, fill=METAL); f.seg(P(c[0], 20), P(c[0], -12), w=5, color="#8d6e63"); rect(f, c[0] - 18, -20, 36, 8, "#8d6e63")
        if k < 3:
            rect(f, x - 78, 43, 56, 14, FILL_BLUE)
            for j in range(4): f.tex(P(x - 70 + 13 * j, 50), "−", size=14, bold=True, color=BLUE)
        plus = [(150, 22), (180, 22), (210, 22)] if k < 3 else [(90, 22), (210, 22), (330, 22)]
        for a, r in plus: f.tex(along(c, a, r), "+", size=16, bold=True, color=RED)
        if k == 0:
            for a in (-30, 0, 30): f.tex(along(c, a, 22), "−", size=16, bold=True, color=BLUE)
        if k == 1:
            g = P(c[0] + 48, 14); f.path([along(c, 0, 30), P(c[0] + 48, 50), g], color=INK, w=2)
            for j, w in enumerate((12, 8, 4)): f.seg(P(g[0] - w, g[1] - 5 * j), P(g[0] + w, g[1] - 5 * j))
            f.arrow(P(c[0] + 58, 44), P(c[0] + 58, 20), color=BLUE, w=1.8, head=8); f.tex(P(c[0] + 64, 32), "e^–", size=14, color=BLUE, anchor="start")
        T16(f, P(x + 14, -40), s, size=14)


# ---------------------------------------------------------------- Coulomb
@fig
def coulomb_vec(f):
    for k, (q1, q2) in enumerate(((1, 1), (1, -1))):
        y = -100 * k; a, b = P(0, y), P(210, y); f.seg(a, b, color=GREY, dash="5 4", w=1.4); L = 58
        s = 1 if q1 * q2 > 0 else -1; f.arrow(b, add(b, (s * L, 0)), color=RED); f.arrow(a, add(a, (-s * L, 0)), color=RED)
        chg(f, a, q1, "*q*_1", off=(0, -25)); chg(f, b, q2, "*q*_2", off=(0, -25))
        f.vec(add(b, (s * (L - 14), 20)), "F_{21}", color=RED); f.vec(add(a, (-s * (L - 14), 20)), "F_{12}", color=RED)
        T16(f, P(105, y - 14), "*r*"); T16(f, P(290, y), "like charges" if s > 0 else "unlike charges", anchor="start", size=15)
    f.arrow(P(75, 34), P(135, 34), color=GREEN, w=2, head=9); f.tex(P(105, 50), "unit vector from 1 to 2", size=15, color=GREEN)


def forces_on(ch, i):
    q, c = ch[i]; out = []
    for j, (Q, d) in enumerate(ch):
        if j != i: e = field([(Q, d)], c); out.append((q * e[0], q * e[1]))
    return out
def show(f, c, v, k, color=RED, **kw): t = add(c, mul(v, k)); f.arrow(c, t, color=color, **kw); return t


@fig
def superpose(f):
    ch = [(1, P(0, 0)), (1.5, P(-130, 0)), (-1, P(60, -104))]; v = forces_on(ch, 0); k = 7.5e5; tips = [show(f, ch[0][1], u, k) for u in v]; net = add(*v); t = show(f, ch[0][1], net, k, GREEN, w=3.4)
    for a in tips: f.seg(a, t, color=GREY, dash="5 4", w=1.4)
    f.seg(ch[0][1], ch[1][1], color=GREY, dash="3 4", w=1.3); f.seg(ch[0][1], ch[2][1], color=GREY, dash="3 4", w=1.3)
    chg(f, ch[0][1], 1, "*q*_1", off=(-4, 25)); chg(f, ch[1][1], 1, "*q*_2"); chg(f, ch[2][1], -1, "*q*_3"); f.vec(add(tips[0], (18, 8)), "F_{12}", color=RED); f.vec(add(tips[1], (-24, -4)), "F_{13}", color=RED); f.vec(add(t, (22, -4)), "F_1", color=GREEN)


@fig
def centroid(f):
    r = 104; A = [along(P(0, 0), a, r) for a in (90, 210, 330)]; f.path(A + A[:1], color=INK, w=2); ch = [(1, P(0, 0))] + [(1, a) for a in A]; v = forces_on(ch, 0)
    assert math.hypot(sum(x for x, _ in v), sum(y for _, y in v)) < 1e-12
    for u, s, o in zip(v, ("F_1", "F_2", "F_3"), ((18, 2), (6, 16), (-6, 16))): t = show(f, P(0, 0), u, 38 * r * r); f.vec(add(t, o), s, color=RED)
    for a in A: f.seg(a, P(0, 0), color=GREY, dash="3 4", w=1.3)
    chg(f, P(0, 0), 1); T16(f, P(-20, -10), "*Q*", halo=True)
    for a, s, o in zip(A, "ABC", ((0, 25), (-6, -25), (6, -25))): chg(f, a, 1, f"{s}  *q*", off=o)
    f.dim(P(A[1][0], -100), P(A[2][0], -100), "*l*", off=-13)


@fig
def triangle_pm(f):
    l = 150; A, B, C = P(l / 2, l * sqrt(3) / 2), P(0, 0), P(l, 0); f.path([A, B, C, A], color=GREY, w=1.6); ch = [(1, A), (1, B), (-1, C)]; k = 56 * l * l; tot = P(0, 0)
    for i, (n, o) in enumerate((("F_1", (18, 4)), ("F_2", (20, 0)), ("F_3", (-24, 4)))):
        v = forces_on(ch, i); net = add(*v); tot = add(tot, net)
        for u in v: show(f, ch[i][1], u, k, w=1.8, head=8)
        t = show(f, ch[i][1], net, k, GREEN, w=3.4); f.vec(add(t, o), n, color=GREEN); close(math.hypot(*net) * l * l, sqrt(3) if i == 2 else 1, "size of the net force", 1e-9)
    assert math.hypot(*tot) < 1e-12; chg(f, A, 1, "A  +*q*", off=(-36, 6)); chg(f, B, 1, "B  +*q*", off=(-38, 6)); chg(f, C, -1, "C  –*q*", off=(8, -26))


# ---------------------------------------------------------------- field
@fig
def field_point(f):
    for k, q in enumerate((1, -1)):
        o = P(250 * k, 0)
        for a in range(0, 360, 45):
            for r in (38, 62, 92):
                L = 34 * (38 / r) ** 2; c = along(o, a, r); f.arrow(*( (c, along(c, a, L)) if q > 0 else (c, along(c, a + 180, min(L, 26 * (38 / r) ** 2)))), color=BLUE, w=2, head=6 if L < 14 else 8)
        chg(f, o, q); T16(f, add(o, (0, -124)), "field of +*Q*" if q > 0 else "field of –*Q*")


@fig
def field_abc(f):
    d = 170; q1, q2 = P(0, 0), P(d, 0); A, B, C = P(d / 2, 0), P(-d / 2, 0), P(d / 2, d * sqrt(3) / 2); ch = [(1, q1), (-1, q2)]; k = 34 * d * d
    f.seg(B, q2, color=GREY, dash="4 4", w=1.4); f.seg(q1, C, color=GREY, dash="4 4", w=1.4); f.seg(q2, C, color=GREY, dash="4 4", w=1.4); E0 = 9e9 * 1e-8 / .1 ** 2
    for p, n, o, want in ((A, "A", (0, -20), 7.2e4), (B, "B", (0, -20), 3.2e4), (C, "C", (0, 22), 9e3)):
        e = field(ch, p); close(math.hypot(*e) * d * d * E0 / want, 1, "field at " + n, .02)
        if n == "C":
            for one in ch: show(f, p, field([one], p), k * 1.5, BLUE, w=1.8, head=8)
        L = {"A": 58, "B": 26, "C": 51}[n]; u = mul(e, L / math.hypot(*e)); f.arrow(p, add(p, u), color=RED); f.dot(p); T16(f, add(p, o), n, bold=True)
    chg(f, q1, 1, "*q*_1"); chg(f, q2, -1, "*q*_2"); f.dim(P(0, -48), P(d, -48), "0.1 m", off=-13); f.dim(P(-d / 2, -48), P(0, -48), "0.05 m", off=-13)


@fig
def fall(f):
    for k, (up, s, t) in enumerate(((1, "electron", "*t* = 2.9 ns"), (-1, "proton", "*t* = 0.13 μs"))):
        x = 230 * k; rect(f, x - 70, 110, 140, 8, METAL); rect(f, x - 70, -8, 140, 8, METAL)
        for j in (-52, -26, 26, 52): f.arrow(P(x + j, 8 if up > 0 else 102), P(x + j, 102 if up > 0 else 8), color=BLUE, w=1.6, head=8)
        chg(f, P(x, 84), -1 if k == 0 else 1, r=9); f.arrow(P(x, 70), P(x, 28), color=RED); f.vec(P(x + 12, 40), "F", color=RED); T16(f, P(x, -26), f"{s}, {t}"); f.vec(P(x + 66, 60), "E", color=BLUE)


@fig
def lines_one(f):
    for k, q in enumerate((1, -1)):
        o = P(230 * k, 0); ends = lines(f, [(q, o)], (o[0] - 92, -92, o[0] + 92, 92), per=12); assert len(ends) == 12; chg(f, o, q, r=11)


@fig
def lines_pair(f):
    a = 62; e = lines(f, [(1, P(-a, 0)), (1, P(a, 0))], (-190, -130, 190, 130), per=14, at=.45); assert min(abs(p[0]) for p in e) > .5 and field([(1, P(-a, 0)), (1, P(a, 0))], P(0, 0)) == (0, 0)
    chg(f, P(-a, 0), 1, r=11); chg(f, P(a, 0), 1, r=11); f.cross(P(0, 0)); T16(f, P(0, -20), "*E* = 0", color=RED, halo=True)


@fig
def lines_dipole(f):
    a = 70; ch = [(1, P(-a, 0)), (-1, P(a, 0))]; lines(f, ch, (-215, -150, 215, 150), per=16, only=[0])
    for j in range(16):      # lines that come from far away to the negative charge
        ps = trace(lambda p: field(ch, p), along(ch[1][1], 360 * (j + .5) / 16, 10), -1, stop=lambda p: dist(p, ch[0][1]) < 10 or not (-215 <= p[0] <= 215 and -150 <= p[1] <= 150))
        if dist(ps[-1], ch[0][1]) > 14: draw_line(f, ps, -1)
    chg(f, P(-a, 0), 1, r=11); chg(f, P(a, 0), -1, r=11)


@fig
def lines_unequal(f):
    ch = [(3, P(-40, 0)), (-1, P(60, 0))]; x = root1(lambda x: field(ch, P(x, 0))[0], 80, 600); close((x + 40) / (x - 60), sqrt(3), "null point", 1e-6)
    ends = lines(f, ch, (-190, -160, x + 60, 160), per=8, only=[0], flux=True); got = sum(dist(e, ch[1][1]) < 14 for e in ends); assert got == 8, got
    chg(f, ch[0][1], 1, r=12); chg(f, ch[1][1], -1, r=9); T16(f, P(-40, -26), "+3*q*", halo=True); T16(f, P(60, -24), "–*q*", halo=True); f.cross(P(x, 0)); T16(f, P(x + 8, -18), "*E* = 0", color=RED, halo=True)


def root1(fn, a, b):
    fa = fn(a); assert fa * fn(b) < 0
    for _ in range(100):
        m = (a + b) / 2
        if fa * fn(m) > 0: a = m
        else: b = m
    return (a + b) / 2


# ---------------------------------------------------------------- flux and dipole
@fig
def flux_tilt(f):
    for k, (th, s) in enumerate(((0, "*θ* = 0: all lines"), (60, "*θ* = 60°: half"), (90, "*θ* = 90°: none"))):
        x = 180 * k; H = 56; n = 0; ys = [-49 + 14 * j for j in range(8)]; half = H * cos(d2r(th))
        for y in ys: f.arrow(P(x - 62, y), P(x + 62, y), color=BLUE, w=1.5, head=7); n += abs(y) < half
        assert n == (8, 4, 0)[k]; p, q = along(P(x, 0), 90 + th, H), along(P(x, 0), 270 + th, H); f.seg(p, q, color=INK, w=5); m = along(P(x, 0), th, 50); f.arrow(P(x, 0), m, color=RED); f.tex(add(m, (0, 13) if th < 90 else (14, -4)), "*n*", color=RED, size=16, halo=True)
        if th == 60: f.carc(P(x, 0), 20, 0, 60, color=RED)
        T16(f, P(x, -82), s, size=15)


@fig
def dipole_field(f):
    a, r = 32, 190; k = 60 * 158 ** 2 / 1.6; ch = [(-1, P(-a, 0)), (1, P(a, 0))]; Pp = P(r, 0); Q = P(0, 120); f.seg(P(-a, 0), Pp, color=GREY, dash="4 4", w=1.4); f.seg(P(0, 0), Q, color=GREY, dash="4 4", w=1.4)
    for c in ch: f.seg(c[1], Q, color=GREY, dash="3 4", w=1.2)
    v = [field([c], Pp) for c in ch]; f.arrow(add(Pp, (0, 5)), add(add(Pp, (0, 5)), mul(v[1], k)), color=BLUE, w=2); f.arrow(add(Pp, (0, -5)), add(add(Pp, (0, -5)), mul(v[0], k)), color=BLUE, w=2)
    f.vec(P(r + 46, 24), "E_+", color=BLUE); f.vec(P(r - 34, -26), "E_–", color=BLUE); f.dot(Pp); T16(f, add(Pp, (4, -22)), "P", bold=True)
    w = [field([c], Q) for c in ch]; tips = [show(f, Q, u, 1.0e6, BLUE, w=2) for u in w]; t = show(f, Q, add(*w), 1.0e6, RED); f.vec(add(tips[1], (-14, 8)), "E_+", color=BLUE); f.vec(add(tips[0], (-16, -4)), "E_–", color=BLUE); f.vec(add(t, (-14, 2)), "E", color=RED); f.dot(Q); T16(f, add(Q, (16, 6)), "Q", bold=True)
    assert abs(add(*w)[1]) < 1e-12 and add(*w)[0] < 0; chg(f, P(-a, 0), -1, "–*q*", off=(-22, 14)); chg(f, P(a, 0), 1, "+*q*", off=(22, 16)); f.arrow(P(-20, -30), P(20, -30), color=GREEN); f.vec(P(32, -30), "p", color=GREEN); f.dim(P(0, -56), P(r, -56), "*r*", off=-13); f.dim(P(-a, -56), P(0, -56), "*a*", off=-13); T16(f, P(9, 62), "*r*", halo=True)


@fig
def torque(f):
    th = 40; a = 62; m, p = along(P(0, 0), 180 + th, a), along(P(0, 0), th, a)
    for y in (-78, -26, 26, 78): f.arrow(P(-150, y), P(150, y), color=FILL_BLUE, w=2, head=9)
    f.vec(P(162, 78), "E", color=BLUE); f.seg(m, p, w=3); f.arrow(p, add(p, (62, 0)), color=RED); f.arrow(m, add(m, (-62, 0)), color=RED); T16(f, add(p, (74, 0)), "*qE*", color=RED, anchor="start"); T16(f, add(m, (-74, 0)), "*qE*", color=RED, anchor="end")
    f.seg(m, P(p[0], m[1]), color=GREY, dash="4 4", w=1.4); f.dim(P(p[0], m[1]), P(p[0], p[1] - 11), "2*a* sin *θ*", off=-40); close(p[1] - m[1], 2 * a * sin(d2r(th)), "arm"); f.carc(m, 30, 0, th, color=INK); T16(f, along(m, th / 2, 44), "*θ*")
    chg(f, p, 1, "+*q*", off=(0, 24)); chg(f, m, -1, "–*q*", off=(0, 24)); f.arrow(P(-20, 12), P(16, 42), color=GREEN, w=2); f.vec(P(-20, 34), "p", color=GREEN)


@fig
def nonuniform(f):
    S = P(-420, 0)
    for k, d in enumerate((1, -1)):
        y = -140 * k; s = P(-330, y)
        for a in (-13, -6.5, 0, 6.5, 13): f.arrow(along(s, a, 60), along(s, a, 300), color="#90caf9", w=1.8, head=9)
        near, far = P(s[0] + 130, y), P(s[0] + 220, y); f.seg(near, far, w=3); F = lambda c: 46 * (130 / (c[0] - s[0])) ** 2
        qn = -d; f.arrow(add(near, (qn * 9, 0)), add(near, (qn * (9 + F(near)), 0)), color=RED); f.arrow(add(far, (-qn * 9, 0)), add(far, (-qn * (9 + F(far)), 0)), color=RED); assert F(near) > F(far)
        chg(f, near, qn, r=9); chg(f, far, -qn, r=9); T16(f, P(s[0] + 320, y + 12), "net force to the left," if d > 0 else "net force to the right,", anchor="start", size=15); T16(f, P(s[0] + 320, y - 10), "into the strong field" if d > 0 else "into the weak field", anchor="start", size=15); f.vec(P(s[0] + 312, y + 52), "E", color=BLUE)


# ---------------------------------------------------------------- continuous charge and Gauss
@fig
def densities(f):
    f.path([P(x, 14 * sin(x / 22)) for x in range(0, 121, 3)], color=INK, w=3); f.path([P(x, 14 * sin(x / 22)) for x in range(52, 69, 2)], color=RED, w=6); T16(f, P(60, -34), "*λ* = Δ*Q*/Δ*l*")
    f.poly([P(170, -14), P(270, -14), P(300, 26), P(200, 26)], fill=FILL_BLUE); f.poly([P(222, 0), P(238, 0), P(245, 10), P(229, 10)], fill="#ef9a9a"); T16(f, P(235, -34), "*σ* = Δ*Q*/Δ*S*")
    c = cube(f, P(360, -14), 46); cc = P(388, 10); rect(f, cc[0] - 6, cc[1] - 6, 12, 12, "#ef9a9a"); T16(f, P(395, -34), "*ρ* = Δ*Q*/Δ*V*")


@fig
def gauss_sphere(f):
    o = P(0, 0); r = 80; f.circle(o, r, color=GAUSS, w=2.4, dash="7 5")
    for a in range(15, 360, 30): f.arrow(along(o, a, 12), along(o, a, 116), color=BLUE, w=1.8, head=9)
    chg(f, o, 1); f.path([along(o, 8 + i, r) for i in range(15)], color=RED, w=6); f.tex(P(134, 22), "Δ*S*", color=RED, size=16, anchor="start"); f.seg(o, along(o, 270, r), color=GREY, w=1.4, dash="4 4"); T16(f, P(-9, -48), "*r*", halo=True); T16(f, P(124, 66), "*E* = *kq*/*r*^2", anchor="start", color=BLUE)


def blob(c, r, amp=.16, n=3, ph=40): return [along(c, t, r * (1 + amp * cos(d2r(n * t + ph)))) for t in range(0, 361, 5)]


@fig
def gauss_any(f):
    o = P(0, 0); s = blob(o, 84); f.path(s, color=GAUSS, w=2.6)
    for a in range(0, 360, 30): f.arrow(along(o, a, 12), along(o, a, 126), color=BLUE, w=1.6, head=8)
    chg(f, o, 1); T16(f, P(0, -152), "charge inside: all 12 lines go out"); c = P(330, 0); b = blob(c, 66); q = P(200, 0); inn = out = 0; f.path(b, color=GAUSS, w=2.6)
    for a in range(-40, 41, 10):
        L = 250 if abs(a) < 35 else 170; f.arrow(along(q, a, 12), along(q, a, L), color=BLUE, w=1.6, head=8); ins = [dist(along(q, a, t), c) < 66 * (1 + .16 * cos(d2r(3 * dirto(c, along(q, a, t)) + 40))) for t in range(12, L)]
        inn += sum(not x and y for x, y in zip(ins, ins[1:])); out += sum(x and not y for x, y in zip(ins, ins[1:]))
    assert inn == out > 3, (inn, out); chg(f, q, 1); T16(f, P(320, -152), "charge outside: each line that goes in comes out")


@fig
def cyl_flux(f):
    for y in (-46, -23, 0, 23, 46):
        f.arrow(P(-4, y), P(-150, y), color="#90caf9", w=1.6, head=8); f.arrow(P(4, y), P(150, y), color="#90caf9", w=1.6, head=8)
    ell(f, P(-90, 0), 12, 34); ell(f, P(90, 0), 12, 34, color=INK); f.seg(P(-90, 34), P(90, 34)); f.seg(P(-90, -34), P(90, -34)); f.seg(P(0, -54), P(0, 70), color=GREY, dash="5 4"); T16(f, P(0, 82), "*x* = 0"); f.arrow(P(90, 0), P(136, 0), color=RED); f.arrow(P(-90, 0), P(-136, 0), color=RED); T16(f, P(128, 14), "*n*", color=RED, halo=True); T16(f, P(-128, 14), "*n*", color=RED, halo=True); f.dim(P(-90, -60), P(90, -60), "20 cm", off=-13); f.vec(P(162, 46), "E", color=BLUE); f.vec(P(-162, 46), "E", color=BLUE)


@fig
def cube_flux(f):
    a = 90; f.arrow(P(-100, 0), P(330, 0), w=1.6, head=9); T16(f, P(338, 0), "*x*", anchor="start"); f.arrow(P(-60, -40), P(-60, 150), w=1.6, head=9); T16(f, P(-60, 164), "*y*"); c = cube(f, P(60, 0), a)
    E = lambda x: 26 * sqrt(x / 60); f.arrow(P(60 - 46, 70), P(60 - 46 + E(60) * 1.6, 70), color=BLUE); f.arrow(P(195, 70), P(195 + E(120) * 1.6, 70), color=BLUE); close(E(120) / E(60), sqrt(2), "fields"); T16(f, P(10, 88), "*E*_L", color=BLUE); T16(f, P(222, 88), "*E*_R", color=BLUE); f.dim(P(-60, -20), P(60, -20), "*a*", off=-13); f.dim(P(60, -20), P(150, -20), "*a*", off=-13)


@fig
def wire(f):
    for x in range(-150, 151, 25): f.tex(P(x, 0), "+", size=16, bold=True, color=RED)
    f.seg(P(-170, 9), P(170, 9), w=1.8); f.seg(P(-170, -9), P(170, -9), w=1.8); R, h = 58, 80
    ell(f, P(-h, 0), 14, R, color=GAUSS); ell(f, P(h, 0), 14, R, color=GAUSS); f.seg(P(-h, R), P(h, R), color=GAUSS, dash="7 5"); f.seg(P(-h, -R), P(h, -R), color=GAUSS, dash="7 5")
    for x in (-50, 0, 50):
        for s in (1, -1): f.arrow(P(x, 12 * s), P(x, 98 * s), color=BLUE, w=2, head=9)
    f.vec(P(66, 88), "E", color=BLUE); f.dim(P(-h, -114), P(h, -114), "*l*", off=-13); f.seg(P(h, 0), P(h, R), color=INK, w=1.6); T16(f, P(h - 10, 32), "*r*", halo=True); T16(f, P(184, 0), "*λ*", anchor="start")


@fig
def sheet(f):
    f.poly([P(-16, -80), P(16, -40), P(16, 100), P(-16, 60)], fill=FILL_RED)
    for y in (-30, 10, 50): f.tex(P(0, y), "+", size=16, bold=True, color=RED)
    for s in (1, -1):
        ell(f, P(84 * s, 10), 9, 24, color=GAUSS); f.arrow(P(92 * s, 10), P(150 * s, 10), color=BLUE)
        for y in (34, -14): f.seg(P(16 * s, y), P(84 * s, y), color=GAUSS, dash="7 5")
        for y in (70, -50): f.arrow(P(30 * s, y), P(150 * s, y), color="#90caf9", w=1.8, head=9)
    f.vec(P(162, 10), "E", color=BLUE); f.vec(P(-162, 10), "E", color=BLUE); T16(f, P(84, 48), "*A*", color=GAUSS); T16(f, P(-84, 48), "*A*", color=GAUSS); T16(f, P(0, 112), "*σ*")


@fig
def shell(f):
    o = P(0, 0); R = 58
    for r, s in ((92, "2"), (34, "1")): f.circle(o, r, color=GAUSS, w=2.2, dash="7 5"); T16(f, along(o, 135, r + 12 if r > R else r - 14), s, color=GAUSS)
    f.circle(o, R, color=INK, w=3)
    for a in range(0, 360, 30): f.tex(along(o, a, R + 9), "+", size=14, bold=True, color=RED)
    g = Graph(f, P(170, -70), 220, 140, (0, 4), (0, 1.1)); g.axes("*r*", "*E*"); g.curve(lambda r: 1 / r ** 2, 1, 4); f.path([g.at(0, 0), g.at(1, 0)], color=BLUE, w=4); g.vline(1, 0, 1); g.xtick(1, "*R*"); T16(f, g.at(2.6, .5), "∝ 1/*r*^2", color=BLUE); T16(f, g.at(.5, .1), "0", color=BLUE)


@fig
def atom(f):
    o = P(0, 0); f.ball(o, 74, fill=FILL_BLUE); chg(f, o, 1, r=8); T16(f, P(0, 20), "+*Ze*"); T16(f, P(0, -48), "charge –*Ze*", size=15); f.seg(o, along(o, 330, 74), color=GREY, w=1.5); T16(f, along(o, 338, 42), "*R*")
    g = Graph(f, P(150, -70), 220, 140, (0, 1.5), (0, 8)); g.axes("*r*", "*E*"); e = lambda r: 1 / r ** 2 - r; a = root1(lambda r: e(r) - 8, .1, .9); g.curve(e, a, 1); f.path([g.at(1, 0), g.at(1.45, 0)], color=BLUE, w=4); g.xtick(1, "*R*"); close(e(1), 0, "field at R")


@fig
def two_sheets(f):
    for x, q in ((0, 1), (110, -1)):
        rect(f, x - 5, -70, 10, 140, FILL_RED if q > 0 else FILL_BLUE)
        for y in (-54, -27, 0, 27, 54): f.tex(P(x + (-13 if q > 0 else 13), y), "+" if q > 0 else "−", size=15, bold=True, color=RED if q > 0 else BLUE)
    for k, x in enumerate((-90, 38, 150)):
        s1, s2 = (-1, 1, 1)[k], (1, 1, -1)[k]
        for y, s, c in ((34, s1, RED), (8, s2, BLUE)): f.arrow(P(x + (0 if s > 0 else 40), y), P(x + (40 if s > 0 else 0), y), color=c, w=2.2)
        tot = s1 + s2; T16(f, P(x + 20, -28), "*E* = 0" if tot == 0 else "*E* = *σ* / *ε*_0", size=15, halo=True)
    T16(f, P(0, 86), "+*σ*"); T16(f, P(110, 86), "–*σ*")


# ---------------------------------------------------------------- going further
@fig
def null_points(f):
    for k, (q2, s) in enumerate(((1, "like charges: between them, nearer the small one"), (-1, "unlike charges: outside, beyond the small one"))):
        y = -80 * k; ch = [(9, P(0, y)), (4 * q2, P(150, y))]; x = root1(lambda x: field(ch, P(x, y))[0], *((20, 130) if q2 > 0 else (180, 900))); close(x, 90 if q2 > 0 else 450, "null point", 1e-6)
        f.seg(P(-30, y), P(480, y), color=GREY, w=1.4, dash="4 4"); chg(f, ch[0][1], 1, "+9 μC", r=12, off=(0, -26)); chg(f, ch[1][1], q2, "+4 μC" if q2 > 0 else "–4 μC", r=9, off=(0, -26)); f.cross(P(x, y)); T16(f, P(x, y + 18), "*E* = 0", color=RED); T16(f, P(330 if q2 > 0 else 310, y + 18), s, size=14) if q2 > 0 else T16(f, P(270, y + 18), s, size=14)


@fig
def balls(f):
    L = 170; th = math.degrees(math.asin(.2)); O = P(0, 0); f.ground(P(-50, 0), P(50, 0), side=1); a, b = along(O, 270 - th, L), along(O, 270 + th, L); f.rope(O, a); f.rope(O, b); f.seg(O, P(0, -L - 18), color=GREY, dash="4 4", w=1.3)
    W = 120; fbd(f, b, [Force("*mg*", W, 270), Force("*F*", W * math.tan(d2r(th)), 0, off=14), Force("*T*", W / cos(d2r(th)), 90 + th, off=-22, side=-16)], 1); chg(f, a, 1, "*q*", r=8, off=(-20, 0)); chg(f, b, 1, r=8); assert W * math.tan(d2r(th)) > 8 + 16; f.seg(P(a[0], a[1] - 10), P(a[0], a[1] - 44), color=GREY, w=1.2); f.dim(P(a[0], a[1] - 36), P(b[0], a[1] - 36), "0.20 m", off=-14); f.carc(O, 96, 270, 270 + th, color=INK); T16(f, along(O, 270 + th / 2, 114), "*θ*"); T16(f, along(a, 78, 88), "0.50 m  ", anchor="end")


@fig
def ring(f):
    ell(f, P(0, 0), 22, 72, color=RED, w=5); f.arrow(P(-50, 0), P(230, 0), color=GREY, w=1.4, head=8); top, bot, X = P(0, 72), P(0, -72), P(120, 0)
    for t, s in ((top, 1), (bot, -1)): f.seg(t, X, color=GREY, dash="4 4", w=1.4); u = mul(add(X, mul(t, -1)), 1 / dist(t, X)); f.arrow(X, add(X, mul(u, 58)), color=BLUE, w=2)
    c = 120 / math.hypot(120, 72); f.arrow(X, add(X, (2 * 58 * c, 0)), color=RED); f.vec(P(120 + 116 * c - 8, 18), "E", color=RED); T16(f, P(60, 13), "*z*", halo=True); T16(f, P(-12, 30), "*R*"); f.seg(P(0, 0), top, color=INK, w=1.5); f.dot(X); T16(f, P(120, -18), "P", bold=True); T16(f, P(-30, 76), "*Q*", color=RED)
    g = Graph(f, P(320, -65), 210, 130, (0, 4), (0, .44)); g.axes("*z*", "*E*"); e = lambda z: z / (1 + z * z) ** 1.5; g.curve(e, 0, 4); m = 1 / sqrt(2); close(slope(e, m), 0, "maximum", 1e-6); g.vline(m, 0, e(m)); g.xtick(m, "*R*/√2", dx=8)


@fig
def arc(f):
    R, h = 110, 60; O = P(0, 0); f.path([along(O, 90 + t, R) for t in range(-h, h + 1, 3)], color=RED, w=5)
    for t in (-h, h): f.seg(O, along(O, 90 + t, R), color=GREY, dash="4 4", w=1.4)
    f.path([along(O, 90 + 26 + t, R) for t in range(0, 7)], color=INK, w=8); u = along(O, 90 + 29, R); f.seg(u, O, color=GREY, w=1.3); f.arrow(O, along(O, 270 + 29, 62), color=BLUE, w=2); T16(f, P(52, -54), "d*E*", color=BLUE); f.arrow(O, P(0, -80), color=RED); f.vec(P(-14, -66), "E", color=RED); f.carc(O, 40, 90, 119, color=INK); T16(f, along(O, 104, 54), "*θ*"); f.carc(O, 26, 30, 90, color=INK); T16(f, along(O, 60, 40), "*δ* / 2"); T16(f, along(O, 50, 124), "*λ*", color=RED); f.dot(O); T16(f, P(-14, -8), "O", bold=True)


@fig
def rod(f):
    d = 80; a, b = 50, 30; X = P(0, 0); y = lambda t: d * math.tan(d2r(t)); f.seg(P(-d, -y(b)), P(-d, y(a)), color=RED, w=6); f.seg(P(-d, 0), X, color=GREY, dash="4 4", w=1.4); f.seg(P(-d, y(a)), X, color=GREY, w=1.4); f.seg(P(-d, -y(b)), X, color=GREY, w=1.4)
    f.carc(X, 34, 180 - a, 180, color=INK); T16(f, along(X, 180 - a / 2, 48), "*α*"); f.carc(X, 44, 180, 180 + b, color=INK); T16(f, along(X, 180 + b / 2, 56), "*β*"); T16(f, P(-d - 14, 30), "*λ*", color=RED); ex = sin(d2r(a)) + sin(d2r(b)); ey = cos(d2r(a)) - cos(d2r(b)); f.arrow(X, P(56 * ex, 0), color=BLUE); f.arrow(X, P(0, 130 * ey), color=BLUE); T16(f, P(56 * ex + 14, 0), "*E*_⊥", color=BLUE, anchor="start"); T16(f, P(14, 130 * ey - 6), "*E*_∥", color=BLUE, anchor="start"); f.dot(X); T16(f, P(8, 18), "P", bold=True); f.dim(P(-d, -66), P(0, -66), "*d*", off=-13)


@fig
def solid_ball(f):
    g = Graph(f, P(0, 0), 260, 140, (0, 3.2), (0, 1.1)); g.axes("*r*", "*E*"); g.curve(lambda r: r, 0, 1); g.curve(lambda r: 1 / r ** 2, 1, 3.2); g.vline(1, 0, 1); g.xtick(1, "*R*"); g.hline(1, 0, 1); g.ytick(1, "*ρR*/3*ε*_0"); T16(f, g.at(.36, .62), "∝ *r*", color=BLUE); T16(f, g.at(2.1, .48), "∝ 1/*r*^2", color=BLUE)


@fig
def cavity(f):
    O, C = P(0, 0), P(38, 14); f.ball(O, 100, fill=FILL_RED); f.ball(C, 44, fill="#ffffff"); d = dirto(O, C)
    for y in (-26, -9, 9, 26): f.arrow(add(along(C, d + 90, y), mul(unit(d), -30)), add(along(C, d + 90, y), mul(unit(d), 30)), color=BLUE, w=2, head=9)
    f.arrow(O, C, color=GREEN, w=2.4); f.dot(O); f.dot(C); T16(f, P(-14, -4), "O", bold=True); f.tex(P(8, 22), "*d*", color=GREEN, size=16); T16(f, P(-52, 48), "*ρ*"); f.vec(P(100, 76), "E", color=BLUE)


@fig
def disc_flux(f):
    q = P(0, 0); d, R = 90, 60; al = math.degrees(math.atan2(R, d)); ell(f, P(d, 0), 14, R, color=GAUSS, w=2.6); f.seg(q, P(d, R), color=GREY, dash="4 4", w=1.4); f.seg(q, P(d, -R), color=GREY, dash="4 4", w=1.4); rr = math.hypot(d, R)
    f.path([along(q, t * al / 20, rr) for t in range(-20, 21)], color=GREEN, w=2.4)
    for a in (-24, -12, 0, 12, 24): f.arrow(along(q, a, 12), along(q, a, 140), color=BLUE, w=1.6, head=8)
    f.carc(q, 34, 0, al, color=INK); T16(f, along(q, al * .72, 48), "*α*", halo=True); chg(f, q, 1, "*q*"); f.dim(P(0, -78), P(d, -78), "*d*", off=-13); T16(f, P(d - 2, R + 14), "disc", color=GAUSS); T16(f, P(rr + 6, -44), "cap", color=GREEN, anchor="start")


@fig
def dipole_any(f):
    th = 50; r = 150; O = P(0, 0); X = along(O, th, r); f.arrow(P(-30, 0), P(34, 0), color=GREEN); f.vec(P(28, -18), "p", color=GREEN); f.seg(O, along(O, th, r + 74), color=GREY, dash="4 4", w=1.4); f.seg(O, P(120, 0), color=GREY, dash="4 4", w=1.4); f.carc(O, 40, 0, th, color=INK); T16(f, along(O, th / 2, 54), "*θ*"); k = 50; er, et = 2 * cos(d2r(th)) * k, sin(d2r(th)) * k
    a = along(X, th, er); b = along(X, th + 90, et); e = add(a, mul(unit(th + 90), et)); f.arrow(X, a, color=BLUE, w=2); f.arrow(X, b, color=BLUE, w=2); f.arrow(X, e, color=RED); f.seg(a, e, color=GREY, dash="3 3", w=1.2); f.seg(b, e, color=GREY, dash="3 3", w=1.2); al = dirto(X, e) - th; close(math.tan(d2r(al)), .5 * math.tan(d2r(th)), "tan a = half tan th", 1e-9)
    f.dot(X); T16(f, add(X, (12, -10)), "P", bold=True); T16(f, along(a, th - 70, 18), "*E*_r", color=BLUE); T16(f, along(b, th + 90, 16), "*E*_θ", color=BLUE); f.vec(add(e, (-12, 14)), "E", color=RED); T16(f, along(O, th + 9, 90), "*r*"); f.carc(X, 34, th, th + al, color=INK); T16(f, along(X, th + al / 2, 48), "*α*")


@fig
def deflect(f):
    L = 200; rect(f, 0, 56, L, 9, FILL_RED); rect(f, 0, -65, L, 9, FILL_BLUE)
    for x in range(12, L, 25): f.tex(P(x, 74), "+", size=14, bold=True, color=RED); f.tex(P(x, -75), "−", size=14, bold=True, color=BLUE); f.arrow(P(x, 52), P(x, -52), color="#bbdefb", w=1.4, head=7)
    y1 = 36; c = y1 / L ** 2; f.arrow(P(-80, 0), P(-14, 0), color=GREEN, w=2.4); T16(f, P(-52, 14), "*v*", color=GREEN); f.path([P(x, c * x * x) for x in range(0, L + 1, 5)], color=RED); m = 2 * c * L; f.arrow(P(L, y1), P(L + 90, y1 + 90 * m), color=RED); f.seg(P(0, 0), P(L + 90, 0), color=GREY, dash="4 4", w=1.4); f.seg(P(L / 2, 0), P(L, y1), color=GREY, dash="3 4", w=1.4); close(y1 / (L / 2), m, "comes from the middle"); f.dim(P(L + 14, 0), P(L + 14, y1), "*y*", off=-11); f.dim(P(0, -94), P(L, -94), "*L*", off=-13); chg(f, P(-96, 0), -1, r=8); f.carc(P(L / 2, 0), 44, 0, math.degrees(math.atan(m)), color=INK); T16(f, P(L / 2 + 58, 9), "*θ*", halo=True)


# ---------------------------------------------------------------- practice and exercises
@fig
def q_fixed(f):
    f.arrow(P(-150, 0), P(130, 0), w=1.4, head=8, color=GREY); f.arrow(P(0, -80), P(0, 92), w=1.4, head=8, color=GREY); T16(f, P(138, 0), "*x*", anchor="start"); T16(f, P(0, 104), "*y*"); chg(f, P(0, 58), 1, "*q*_2", off=(26, 0)); chg(f, P(0, -58), 1, "*q*_3", off=(26, 0)); f.ball(P(-110, 0), 10, fill="#ffffff"); T16(f, P(-110, -24), "*q*_1"); f.ball(P(80, 0), 10, fill=FILL_RED); f.tex(P(80, 0), "+", size=16, bold=True, color=RED); T16(f, P(80, -24), "*Q*")


@fig
def cscl(f):
    a = 120; c = cube(f, P(0, 0), a)
    for x in (0, 1):
        for y in (0, 1):
            for z in (0, 1): f.ball(c(x, y, z), 9, fill="#ffffff"); f.tex(c(x, y, z), "+", size=14, color=RED, bold=True)
    f.ball(c(.5, .5, .5), 13, fill="#a5d6a7"); f.tex(c(.5, .5, .5), "−", size=16, bold=True); T16(f, add(c(1, 0, 1), (20, 0)), "A", bold=True); f.dim(P(0, -24), P(a, -24), "0.40 nm", off=-13); T16(f, add(c(.5, .5, .5), (0, -24)), "Cl^–"); T16(f, add(c(1, 1, 1), (24, 6)), "Cs^+", anchor="start")


@fig
def ball_lines(f):
    """Field lines of a charge near an isolated neutral metal ball, from the image charges."""
    q = P(-150, 0); R = 50; D = 150; ch = [(1, q), (-R / D, P(-R * R / D, 0)), (R / D, P(0, 0))]; E = lambda p: field(ch, p); f.ball(P(0, 0), R, fill=METAL)
    for a in (0, 30, 80): e = E(along(P(0, 0), a, R)); assert abs(e[0] * -sin(d2r(a)) + e[1] * cos(d2r(a))) < 1e-9 * math.hypot(*e) + 1e-12
    box = lambda p: not (-215 <= p[0] <= 200 and -110 <= p[1] <= 110)
    for j in range(16): ps = trace(E, along(q, 360 * (j + .5) / 16, 10), 1, stop=lambda p: box(p) or dist(p, P(0, 0)) < R); draw_line(f, ps)
    for a in (-70, -42, -14, 14, 42, 70): ps = trace(E, along(P(0, 0), a, R + .5), 1, stop=box); draw_line(f, ps); assert dist(ps[5], P(0, 0)) > R
    chg(f, q, 1); T16(f, P(-150, -22), "+*q*", halo=True)
    for a in (150, 180, 210): f.tex(along(P(0, 0), a, R - 10), "−", size=16, bold=True, color=BLUE)
    for a in (-50, -17, 17, 50): f.tex(along(P(0, 0), a, R - 11), "+", size=15, bold=True, color=RED)


@fig
def four_surfaces(f):
    q = 1
    for k, (r, amp, n, ph, off, s) in enumerate(((44, .3, 2, 60, (-14, 0), "(i)"), (44, 0, 1, 0, (-30, -4), "(ii)"), (56, 0, 1, 0, (0, 0), "(iii)"), (48, .34, 3, 20, (6, -6), "(iv)"))):
        c = P(130 * k, 0); f.path(blob(c, r, amp, n, ph), color=GAUSS, w=2.4); chg(f, add(c, off), 1, r=7); T16(f, P(c[0], -82), s)


@fig
def five_charges(f):
    c = P(0, 0); f.path(blob(c, 58, .22, 3, 10), color=GAUSS, w=2.6); r = lambda p: 58 * (1 + .22 * cos(d2r(3 * dirto(c, p) + 10)))
    for i, p in enumerate((P(-110, 60), P(18, 20), P(100, -40), P(-22, -14), P(-100, -50))): f.dot(p); T16(f, add(p, (-16, 4) if i == 1 else (14, 10)), f"*q*_{i + 1}", halo=True); assert (dist(p, c) < r(p)) == (i in (1, 3))
    T16(f, P(0, 84), "*S*", color=GAUSS)


@fig
def dipole_lines(f):
    s = P(-190, 0)
    for a in (-16, -8, 0, 8, 16): f.arrow(along(s, a, 110), along(s, a, 350), color=BLUE, w=1.8, head=9)
    m, p = P(-36, 0), P(24, 0); f.seg(m, p, w=3); chg(f, m, -1, "–*q*", r=9, off=(-4, -20), halo=True); chg(f, p, 1, "+*q*", r=9, off=(4, -20), halo=True)


@fig
def three_lines(f):
    ch = [(1, P(-150, 0)), (-2, P(60, 70)), (4, P(60, -70))]; e = lines(f, ch, (-230, -190, 200, 150), per=8, at=.5, only=[0, 2], off=.5)
    for (q, c), s in zip(ch, "ABC"): f.ball(c, 13, fill="#ffffff"); f.tex(c, s, size=16, bold=True)
    hits = sum(dist(p, ch[1][1]) < 14 for p in e); assert 13 <= hits <= 17, hits      # B has half the charge of C: about half of the 32 lines
    best = min(((math.hypot(*field(ch, P(x, y))), x, y) for x in range(-200, 0, 2) for y in range(-60, 100, 2) if dist(P(x, y), ch[0][1]) > 14)); assert dist(P(best[1], best[2]), ch[0][1]) < dist(P(best[1], best[2]), ch[2][1]) / 1.5, best


@fig
def pentagon(f):
    O = P(0, 0); v = [along(O, 90 - 72 * i, 84) for i in range(5)]; f.path(v + v[:1], color=INK, w=2); s = field([(1, p) for p in v], O); assert math.hypot(*s) < 1e-12
    for p, s, a in zip(v, "ABCDE", range(5)): chg(f, p, 1); T16(f, along(O, 90 - 72 * a, 108), s, bold=True)
    f.dot(O); T16(f, P(12, -8), "O", bold=True); f.seg(O, v[3], color=GREY, dash="4 4", w=1.4); T16(f, P(-14, -40), "*r*")


@fig
def inside_out(f):
    O = P(0, 0); f.circle(O, 80, color=GAUSS, w=2.4, dash="7 5"); chg(f, O, 1, "*Q*", off=(0, 22)); chg(f, P(0, -40), -1, "–2*Q*", off=(30, 0)); chg(f, P(-160, 0), 1, "5*Q*"); f.seg(O, along(O, 40, 80), color=GREY, w=1.4); T16(f, along(O, 52, 46), "*R*"); T16(f, P(-120, 12), "*R*"); f.seg(P(-150, 0), P(-80, 0), color=GREY, dash="4 4", w=1.4); T16(f, P(-14, -20), "*R*/2", anchor="end")


@fig
def hollow_cyl(f):
    H, R = 60, 34; ch = [(1, (R * cos(2 * pi * j / 12), -H + 10 * i, R * sin(2 * pi * j / 12))) for i in range(13) for j in range(12)]
    def E(p):
        ex = ey = 0
        for q, (x, y, z) in ch: dx, dy = p[0] - x, p[1] - y; r3 = (dx * dx + dy * dy + z * z) ** 1.5; ex += dx / r3; ey += dy / r3
        return ex, ey
    for s in (1, -1):
        for y in (-52, -32, -11, 11, 32, 52): draw_line(f, trace(E, P(s * (R + 6), y), 1, h=4, stop=lambda p: abs(p[0]) > 140 or abs(p[1]) > 130), 1)
        for x in (-16, 16): draw_line(f, trace(E, P(x, s * (H + 6)), 1, h=4, stop=lambda p: abs(p[0]) > 140 or abs(p[1]) > 130), 1)
    rect(f, -R, -H, 2 * R, 2 * H, "#ffffff"); [f.tex(P(s * (R - 8), y), "+", size=14, bold=True, color=RED) for s in (1, -1) for y in range(-48, 49, 16)]; T16(f, P(0, -146), "from the side"); c = P(280, 0); f.circle(c, R, color=INK, w=2.4)
    for a in range(0, 360, 30): f.arrow(along(c, a, R + 2), along(c, a, 110), color=BLUE, w=1.8, head=9)
    [f.tex(along(c, a, R - 9), "+", size=14, bold=True, color=RED) for a in range(15, 360, 45)]; T16(f, P(280, -146), "from above")


@fig
def cube_points(f):
    c = cube(f, P(0, 0), 130)
    for p, s, o in (((1, 0, 0), "A", (4, -18)), ((1, 0, .5), "B", (14, -10)), ((1, .5, .5), "C", (14, 6)), ((1, .25, .5), "D", (14, 0))): f.dot(c(*p), color=RED); T16(f, add(c(*p), o), s, bold=True)
    f.seg(c(1, 0, .5), c(1, .5, .5), color=GREY, dash="4 4", w=1.4)


@fig
def ring_plane(f):
    O = P(0, 0); f.circle(O, 80, color=RED, w=5); T16(f, along(O, 45, 100), "*Q*", color=RED); f.dot(O); T16(f, P(0, -18), "O", bold=True)
    X = P(36, 0); ch = [(1 / 360, along(O, a + .5, 80)) for a in range(360)]; e = field(ch, X); assert e[0] < 0 and abs(e[1]) < 1e-12; f.dot(X); f.arrow(X, P(4, 0), color=BLUE); f.vec(P(20, 20), "E", color=BLUE)


@fig
def three_plates(f):
    for x, s, n, c in ((0, "–*Q*", "*α*", FILL_BLUE), (90, "+*q*", "*β*", FILL_RED), (210, "+*Q*", "*γ*", FILL_RED)): rect(f, x - 5, -60, 10, 120, c); T16(f, P(x, 76), n); T16(f, P(x, -78), s)
    f.dim(P(96, 0), P(204, 0), "*d*", off=13)


@fig
def between(f):
    d = 100; f.seg(P(-d, 0), P(d + 40, 0), color=GREY, dash="4 4", w=1.4); X = P(0, 34); f.seg(P(12, 34), P(d + 40, 34), color=GREY, dash="4 4", w=1.2); f.dim(P(d + 32, 0), P(d + 32, 34), "*x*", off=-13); ch = [(1, X), (-1, P(-d, 0)), (-1, P(d, 0))]; v = forces_on(ch, 0); k = 5.5e5
    for u in v: show(f, X, u, k, BLUE, w=2)
    show(f, X, add(*v), k, RED); assert abs(add(*v)[0]) < 1e-12 > add(*v)[1]
    for s in (-1, 1): f.seg(X, P(s * d, 0), color=GREY, dash="3 4", w=1.2); chg(f, P(s * d, 0), -1, "–*q*")
    chg(f, X, 1, "+*q*, *m*", off=(0, 24)); f.dim(P(-d, -44), P(0, -44), "*d*", off=-13); f.dim(P(0, -44), P(d, -44), "*d*", off=-13); T16(f, P(-13, 11), "*F*", color=RED)


@fig
def tracks(f):
    rect(f, 0, 78, 200, 8, FILL_RED); rect(f, 0, -86, 200, 8, FILL_BLUE)
    for x in range(10, 200, 22): f.tex(P(x, 96), "+", size=14, bold=True, color=RED); f.tex(P(x, -96), "−", size=14, bold=True, color=BLUE)
    for y0, y1, n in ((34, 24, "1"), (0, 14, "2"), (-22, -44, "3")): c = y1 / 200 ** 2; f.arrow(P(-60, y0), P(-10, y0), color=BLUE, w=2); f.path([P(x, y0 + c * x * x) for x in range(-10, 201, 5) if x >= 0], color=BLUE); f.seg(P(-10, y0), P(0, y0), color=BLUE, w=2.6); m = 2 * c * 200; f.arrow(P(200, y0 + y1), P(260, y0 + y1 + 60 * m), color=BLUE); T16(f, P(274, y0 + y1 + 60 * m), n, bold=True)


@fig
def above_square(f):
    a = 130; sk = (55, 60); c = lambda x, z: P(a * x + sk[0] * z, sk[1] * z); f.poly([c(0, 0), c(1, 0), c(1, 1), c(0, 1)], fill=FILL_BLUE); m = c(.5, .5); q = add(m, (0, 84)); f.seg(q, m, color=GREY, dash="4 4", w=1.6); f.dot(m); chg(f, q, 1, "+10 μC", off=(44, 4)); T16(f, add(m, (8, 58)), "5 cm", anchor="start"); f.dim(add(c(0, 0), (0, -14)), add(c(1, 0), (0, -14)), "10 cm", off=-13); T16(f, add(c(1, .5), (12, -4)), "10 cm", anchor="start")


# ---------------------------------------------------------------- tests
@fig
def test_square(f):
    s = 120; ch = [(1, P(0, 0)), (-1, P(s, 0)), (1, P(s, s)), (-1, P(0, s))]; f.path([c for _, c in ch] + [P(0, 0)], color=GREY, w=1.8)
    for (q, c), n, o in zip(ch, "ABCD", ((-20, -14), (20, -14), (20, 14), (-20, 14))): chg(f, c, q); T16(f, add(c, o), n, bold=True)


@fig
def test_lines(f):
    ch = [(2, P(-70, 0)), (-1, P(70, 0))]; e = lines(f, ch, (-190, -180, 220, 180), per=8, only=[0], flux=True); assert sum(dist(p, ch[1][1]) < 14 for p in e) == 8 and len(e) == 16
    for (q, c), s in zip(ch, "PQ"): f.ball(c, 13, fill="#ffffff"); f.tex(c, s, size=16, bold=True)


@fig
def test_slab(f):
    rect(f, -40, -80, 80, 160, FILL_RED); [f.tex(P(x, y), "+", size=14, bold=True, color=RED) for x in (-24, 0, 24) for y in (-60, -30, 30, 60)]; f.arrow(P(-140, 0), P(150, 0), color=GREY, w=1.5, head=8); T16(f, P(156, 0), "*x*", anchor="start"); f.dot(P(0, 0)); T16(f, P(-10, 14), "O", bold=True); f.dim(P(-40, -98), P(40, -98), "2.0 cm", off=-13); T16(f, P(0, 94), "*ρ*")


@fig
def test_sq_wire(f):
    d = 70; O = P(0, 0); c = [P(-d, -d), P(d, -d), P(d, d), P(-d, d)]
    for i in range(4):
        col, s = (BLUE, "–*λ*") if i == 0 else (RED, "+*λ*"); f.seg(c[i], c[(i + 1) % 4], color=col, w=5); T16(f, mul(unit(-90 + 90 * i), d + 22), s, color=col)
    f.dot(O); T16(f, P(12, -10), "O", bold=True); f.seg(O, P(0, d), color=GREY, dash="4 4", w=1.4); T16(f, P(12, 34), "*d*")


if __name__ == "__main__":
    for fn in FIGS: f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(f"class12_physics_1: {len(FIGS)} figures ok")
