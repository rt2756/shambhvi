"""Figures for class 12 physics Ch 5, Magnetism and Matter. x points right, y up.
Field lines are traced step by step through computed fields: magnets and solenoids are stacks of current rings (exact ring field with elliptic
integrals), charges use Coulomb's law, rods and shells in a uniform field use the exact two-dimensional solution. Directions come from these
fields, not from typing. Colours: field green, moment purple, force red, current orange, north pole red, south pole blue."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *
from class12_physics_4 import T16, rect, chg, sym, arc, flat, way, x3, ellipse, CUR, FLD, FRC, FILL_RED

OUT = out_dir(__file__, "class12/physics/5")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
pi, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
MOM, NP, SP, IRON = "#6a1b9a", "#ef9a9a", "#90caf9", "#cfd8dc"

# ---------------------------------------------------------------- fields
def ring(a, x, y):
    """Field (x part, y part) in the plane of the axis at (x, y), of a ring of radius a round the y axis at the origin. Factor mu0 I / 2 pi left out."""
    s = 1 if x >= 0 else -1; x = max(abs(x), 1e-6); q = (a + x) ** 2 + y * y; d = (a - x) ** 2 + y * y + 1e-9; m = 4 * a * x / q
    u, v, c, S, p = 1., sqrt(1 - m), sqrt(m), m / 2, 1.                       # arithmetic-geometric mean for K and E
    while c > 1e-10: c = (u - v) / 2; u, v = (u + v) / 2, sqrt(u * v); S += p * c * c; p *= 2
    K = pi / 2 / u; E = K * (1 - S); r = sqrt(q)
    return s * y / (x * r) * (-K + (a * a + x * x + y * y) / d * E), (K + (a * a - x * x - y * y) / d * E) / r
close(ring(1, 0, 2)[1], pi / 5 ** 1.5, "ring on its axis", 1e-6)
def bar(c, L, a, ang=90, n=60, k=1.):
    """Bar magnet or solenoid: centre c, length L, radius a, moment in the direction ang."""
    t = d2r(ang - 90); C, S = cos(t), sin(t); hs = [L * ((i + .5) / n - .5) for i in range(n)]
    def B(p):
        dx, dy = p[0] - c[0], p[1] - c[1]; u, w = dx * C + dy * S, -dx * S + dy * C; bx = by = 0.
        for h in hs: r = ring(a, u, w - h); bx += r[0]; by += r[1]
        return k * (bx * C - by * S) / n, k * (bx * S + by * C) / n
    return B
def both(*Bs): return lambda p: tuple(map(sum, zip(*(B(p) for B in Bs))))
def trace(B, p, box, h=2., sgn=1, nmax=4000, stop=None):
    """Field line from p, with steps of length h (midpoint rule). Ends at the box, at the start again, or where stop(p) is true."""
    out = [p]; s = p
    for i in range(nmax):
        b = B(p); g = math.hypot(*b); m = (p[0] + sgn * h / 2 * b[0] / g, p[1] + sgn * h / 2 * b[1] / g); b = B(m); g = math.hypot(*b); p = P(p[0] + sgn * h * b[0] / g, p[1] + sgn * h * b[1] / g); out.append(p)
        if not (box[0] < p[0] < box[2] and box[1] < p[1] < box[3]) or (stop and stop(p)): return out, False
        if i > 30 and dist(p, s) < h * 1.5: return out + [s], True
    return out, False
def thin(ps, k=5): return ps[::k] + ([ps[-1]] if (len(ps) - 1) % k else [])
def lineof(f, B, p, box, w=1.7, at=(.5,), color=FLD, h=2., mirror=None, head=9):
    """Draw the whole line through p, with arrow heads along the field."""
    a, shut = trace(B, p, box, h)
    if not shut: b, _ = trace(B, p, box, h, -1); a = b[::-1] + a[1:]
    for ps in [a] + ([[P(2 * mirror - q[0], q[1]) for q in a]] if mirror is not None else []):
        f.path(thin(ps), color=color, w=w)
        for t in at: way(f, ps, t, color=color, head=head, w=w)
        if at == ():                                                        # one head where a closed line is farthest out, or one near each end of an open line
            i = max(range(len(ps)), key=lambda i: abs(ps[i][0] - (mirror or 0)))
            for t in ((i / len(ps),) if shut else (.07, .9)): way(f, ps, t, color=color, head=head, w=w)
    return a, shut
def mag(f, c, L, a, ang=90, ends=True, size=16, fill=(SP, NP), names="SN"):
    """Bar with its north half red and its south half blue; the moment points from S to N, in the direction ang."""
    u, n = unit(ang), unit(ang + 90)
    for s, F in zip((-1, 1), fill): f.poly([add(c, add(mul(u, s * i * L / 2), mul(n, j * a))) for i, j in ((0, -1), (1, -1), (1, 1), (0, 1))], fill=F)
    if ends:
        for s, t in zip((-1, 1), names): T16(f, add(c, mul(u, s * (L / 2 - min(14, L / 4)))), t, bold=True, size=size)


# ---------------------------------------------------------------- field lines
@fig
def lines3(f):
    H, W, L, a = 185, 118, 130, 20
    for k, kind in enumerate(("magnet", "solenoid", "dipole")):
        X = k * 285; box = (X - W, -H, X + W, H)
        if kind != "dipole":
            B = bar(P(X, 0), L, a); assert B(P(X, 0))[1] > 0 > B(P(X + 60, 0))[1]; assert B(P(X, L / 2 + 30))[1] > 0
            if kind == "magnet": mag(f, P(X, 0), L, a, ends=False)
            for i in range(5): lineof(f, B, P(X + a * sqrt((i + .35) / 5.), 0), box, at=(), mirror=X)
            f.path([P(X, -H), P(X, H)], color=FLD, w=1.7)
            for y in (-H + 34, H - 18): way(f, [P(X, y - 8), P(X, y + 8)], .5, color=FLD, head=9, w=1.7)
            for x, s in ((44, -1), (62, -1), (90, -1)):
                for g in (1, -1): b = B(P(X + g * x, 0)); assert b[1] * s > 0
            for q in (P(X, 0), P(X + 9, 24), P(X - 9, 24)): b = B(q); t = math.degrees(math.atan2(b[1], b[0])); f.arrow(along(q, t + 180, 7), along(q, t, 7), color=FLD, w=1.7, head=9)
            if kind == "solenoid":
                for y in range(-60, 61, 12): ellipse(f, P(X, y), a, 5, 180, 360, color=CUR, w=2.6); ellipse(f, P(X, y), a, 5, 0, 180, color="#ffcc80", w=1.6)
            else: T16(f, P(X - 12, L / 2 - 12), "N", bold=True); T16(f, P(X - 12, -L / 2 + 12), "S", bold=True)
        else:
            d = L / 2; B = lambda p: tuple(sum(q * (p[i] - (X, y)[i]) / (((p[0] - X) ** 2 + (p[1] - y) ** 2) ** 1.5 + 1e-9) for q, y in ((1, d), (-1, -d))) for i in (0, 1)); assert B(P(X, 0))[1] < 0
            for t in (75, 45, 15, -15, -45, -75):
                ps, _ = trace(B, along(P(X, d), t, 10), box, 2., stop=lambda p: dist(p, P(X, -d)) < 9)
                for g in (1, -1): f.path(thin([P(X + g * (q[0] - X), q[1]) for q in ps]), color=FLD, w=1.7)
                if ps[-1][1] > 0:
                    for g in (1, -1): f.path(thin([P(X + g * (q[0] - X), -q[1]) for q in ps]), color=FLD, w=1.7)
                else:
                    for g in (1, -1): way(f, [P(X + g * (q[0] - X), q[1]) for q in ps], .5, color=FLD, head=9, w=1.7)
            f.path([P(X, d + 10), P(X, H)], color=FLD, w=1.7); f.path([P(X, -H), P(X, -d - 10)], color=FLD, w=1.7); f.path([P(X, d), P(X, -d)], color=FLD, w=1.7)
            for y in (H - 18, 0, -H + 34): way(f, [P(X, y + 8), P(X, y - 8)] if y == 0 else [P(X, y - 8), P(X, y + 8)], .5, color=FLD, head=9, w=1.7)
            chg(f, P(X, d), 1, r=11); chg(f, P(X, -d), -1, r=11)
        for c, r, s in ((P(X + 82, 30), 17, "i"), (P(X, L / 2), 32, "ii")): f.circle(c, r, color=FRC, w=1.8, dash="6 4"); T16(f, add(c, (r + 8, r - 4)), s, color=FRC, halo=True)
        T16(f, P(X, -H - 20), {"magnet": "bar magnet", "solenoid": "solenoid", "dipole": "electric dipole"}[kind])


@fig
def rim(f):
    n, s = 4, 46
    for X, whole in ((0, True), (300, False)):
        rect(f, X, 0, n * s, n * s, "#f5f5f5")
        if whole:
            for i in range(n):
                for j in range(n):
                    c = P(X + (i + .5) * s, (j + .5) * s); q = 17; sq = [add(c, d) for d in ((-q, -q), (q, -q), (q, q), (-q, q), (-q, -q))]; f.path(sq, color=CUR, w=1.8)
                    for t in (.14, .39, .64, .89): way(f, sq, t, head=8, w=1.8)
        else:
            q = 6; W = n * s; sq = [P(X - q, -q), P(X + W + q, -q), P(X + W + q, W + q), P(X - q, W + q), P(X - q, -q)]; f.path(sq, color=CUR, w=3.2)
            for t in (.125, .375, .625, .875): way(f, sq, t, head=14, w=3.2)
            c = P(X + W / 2, W / 2); sym(f, c, x3((1, 0, 0), (0, 1, 0))[2], 11, MOM, 2.2); f.vec(add(c, (26, 2)), "m", color=MOM)
        T16(f, P(X + n * s / 2, -28), "many small currents" if whole else "what is left: the rim current")
    f.arrow(P(208, 92), P(268, 92), color=GREY, w=3)


@fig
def sol_axis(f):
    l, a = 110, 34
    for i in range(23): x = -l + 10 * i; ellipse(f, P(x, 0), 6, a, 90, 270, color="#ffcc80", w=1.6)
    f.seg(P(-150, 0), P(330, 0), color=GREY, w=1.5, dash="6 4")
    for i in range(23): x = -l + 10 * i; ellipse(f, P(x, 0), 6, a, -90, 90, color=CUR, w=2.4)
    x = 50; f.fill([P(x - 5, -a - 6), P(x + 5, -a - 6), P(x + 5, a + 6), P(x - 5, a + 6)], color=NP, opacity=.85); T16(f, P(x, a + 18), "d*x*"); p = P(300, 0); f.dot(P(0, 0)); T16(f, P(-8, 14), "O", bold=True, halo=True); f.dot(p); T16(f, P(302, 16), "P", bold=True)
    f.dim(P(0, -a - 20), P(x, -a - 20), "*x*", off=-13); f.dim(P(0, -a - 50), P(300, -a - 50), "*r*", off=-13); f.dim(P(x, a + 34), P(300, a + 34), "*r* − *x*", off=13); f.dim(P(-l, -a - 78), P(l, -a - 78), "2*l*", off=-13); f.dim(P(-l - 20, 0), P(-l - 20, a), "*a*", off=12); f.arrow(P(300, 0), P(352, 0), color=FLD); f.vec(P(366, 2), "B", color=FLD)


@fig
def loop_plane(f):
    s = 70; q = [P(-s / 2, -s / 2), P(s / 2, -s / 2), P(s / 2, s / 2), P(-s / 2, s / 2), P(-s / 2, -s / 2)]; f.path(q, color=CUR, w=3)
    for t in (.125, .375, .625, .875): way(f, q, t, head=12, w=3)
    p = P(300, 0); f.seg(P(0, 0), p, color=GREY, w=1.4, dash="5 4"); f.dot(P(0, 0)); f.dot(p); T16(f, P(300, 18), "P", bold=True); f.dim(P(0, -58), P(300, -58), "*r*", off=-13); f.dim(P(-s / 2, 56), P(s / 2, 56), "*s*", off=13)
    from class12_physics_4 import BS
    b = BS([(*u, 0.) for u in q], (300., 0., 0.))[2]; assert b < 0; close(b * 300 ** 3 / s ** 2, -1, "equator field of a small loop", .05)
    sym(f, P(330, -2), b, 10); f.vec(P(354, 0), "B", color=FLD); sym(f, P(0, 18), 1, 8, MOM); f.vec(P(20, 20), "m", color=MOM); T16(f, P(52, -14), "near", size=14, anchor="start"); T16(f, P(-46, 0), "far", size=14, anchor="end")


@fig
def needle(f):
    for y in (-90, -45, 0, 45, 90): f.arrow(P(-140, y), P(150, y), color="#81c784", w=1.6)
    f.vec(P(168, 90), "B", color=FLD); t = 40; mag(f, P(0, 0), 150, 10, t); f.dot(P(0, 0)); tip = along(P(0, 0), t, 112); f.arrow(along(P(0, 0), t, 78), tip, color=MOM); f.vec(add(tip, (12, 8)), "m", color=MOM); f.carc(P(0, 0), 58, 0, t, color=INK); T16(f, along(P(0, 0), t / 2, 74), "*θ*", halo=True)
    z = x3((*unit(t), 0), (1, 0, 0))[2]; assert z < 0; ps = [along(P(0, 0), a, 97) for a in range(84, 57, -2)]; f.path(ps, color=FRC, w=2.6); f.arrow(ps[-2], along(P(0, 0), 55, 97), color=FRC, w=2.6); T16(f, along(P(0, 0), 88, 108), "torque", color=FRC, halo=True)


@fig
def energy(f):
    G = Graph(f, P(0, 0), 360, 160, (0, 180), (-1, 1)); G.axes("*θ*", "*U*", y0=0); G.curve(lambda x: -cos(d2r(x)), 0, 180)
    for x in (90, 180): G.xtick(x, f"{x}°", dx=0 if x == 180 else 12)
    G.ytick(1, "+*mB*"); G.ytick(-1, "−*mB*"); G.ytick(0, "0"); G.hline(1); f.dot(G.at(0, -1)); f.dot(G.at(180, 1)); T16(f, add(G.at(0, -1), (14, -16)), "stable", anchor="start", color=GREEN); T16(f, add(G.at(180, 1), (0, 18)), "unstable", color=FRC)
    for x, a in ((20, 0), (90, 90), (160, 180)): c = P(G.at(x, 0)[0], -56); mag(f, c, 44, 5, a, ends=False); f.arrow(P(c[0] - 26, -90), P(c[0] + 26, -90), color=FLD, w=1.6, head=8)
    T16(f, P(395, -90), "*B*", color=FLD)


@fig
def cut(f):
    mag(f, P(0, 0), 180, 18, 0); f.seg(P(0, -30), P(0, 30), color=FRC, dash="6 4"); f.arrow(P(105, 0), P(155, 0), color=GREY)
    for x in (215, 325): mag(f, P(x, 0), 90, 18, 0)
    y = -90; mag(f, P(0, y), 180, 18, 0, ends=False); T16(f, P(-76, y + 9), "S", bold=True, size=14); T16(f, P(76, y + 9), "N", bold=True, size=14); f.seg(P(-105, y), P(100, y), color=FRC, dash="6 4"); f.arrow(P(105, y), P(155, y), color=GREY)
    for d in (16, -16): mag(f, P(270, y + d), 180, 9, 0, size=13)


@fig
def ring_q(f):
    R = 105; O = P(0, 0); f.circle(O, R, color=GREY, dash="5 5"); km = lambda p: (lambda r, u: tuple((3 * u[1] * u[i] - (0, 1)[i]) for i in (0, 1)))(dist(O, p), unit(dirto(O, p)))
    def q(p, a, s, off): mag(f, p, 46, 6, a, ends=False); f.arrow(along(p, a, 24), along(p, a, 42), color=MOM, w=2.4, head=10); T16(f, add(p, off), s)
    for p, a, s, off, kind in ((P(-R, 0), 0, "Q_1", (0, 22), 0), (P(R, 0), 0, "Q_2", (0, 22), 0), (P(R + 110, 0), 270, "Q_3", (24, 0), 1), (P(0, R + 20), 270, "Q_4", (26, 0), -1), (P(-R - 110, 0), 90, "Q_5", (-24, 0), -1), (P(0, -R - 20), 90, "Q_6", (26, 0), 1)):
        b = km(p); g = sum(x * y for x, y in zip(b, unit(a))) / math.hypot(*b); close(g, kind, s, 1e-9)
    mag(f, O, 60, 8, 90, ends=False); f.arrow(P(0, 31), P(0, 54), color=MOM, w=2.4, head=10); T16(f, P(24, 0), "P", bold=True); f.dot(O)
    X = 330; f.circle(P(X, 0), R, color=GREY, dash="5 5"); mag(f, P(X, 0), 60, 8, 90, ends=False); f.arrow(P(X, 31), P(X, 54), color=MOM, w=2.4, head=10); T16(f, P(X + 24, 0), "P", bold=True); f.dot(P(X, 0))
    q(P(-R, 0), 0, "Q_1", (0, 22)); q(P(R, 0), 0, "Q_2", (0, 22)); q(P(X + R, 0), 270, "Q_3", (24, 0)); q(P(X, R), 270, "Q_4", (26, 6)); q(P(X - R, 0), 90, "Q_5", (-24, 0)); q(P(X, -R), 90, "Q_6", (26, -6))


@fig
def three(f):
    for a in (90, 210, 330): mag(f, P(0, 0), 190, 9, a, ends=False, fill=("#e0e0e0", "#e0e0e0"))
    s = [sum(unit(a)[i] for a in (90, 210, 330)) for i in (0, 1)]; close(math.hypot(*s), 0, "sum of the three moments", 1e-9); f.dot(P(0, 0))
    for a, t in ((90, "N"), (270, "S"), (30, "?"), (150, "?"), (210, "?"), (330, "?")): T16(f, along(P(0, 0), a, 112), t, bold=True)
    f.carc(P(0, 0), 44, 30, 90, color=GREY); T16(f, along(P(0, 0), 60, 62), "60°")


# ---------------------------------------------------------------- Gauss's law
@fig
def wrong1(f):
    D = 215; T = lambda k, s: T16(f, P(D * k, -98), f"({s})")
    f.ball(P(0, 0), 10, fill="#ffcc80")
    for a in range(0, 360, 45): f.arrow(along(P(0, 0), a, 12), along(P(0, 0), a, 76), color=FLD, w=2)
    T(0, "a"); X = D
    for i in range(4): t = 20 + 45 * i; f.arrow(along(P(X, 10), t + 180, 72), along(P(X, 10), t, 72), color=FLD, w=2)
    for x, y in ((-62, -58), (62, -58), (0, 88)): c = P(X + x, y - 6); ps = flat(arc((c[0], c[1]), 13, 0, 360, 40)); f.path(ps, color=FLD, w=2); way(f, ps, .3, color=FLD, head=9, w=2)
    T(1, "b"); X = 2 * D; f.circle(P(X, 0), 76, color=INK, w=2); f.circle(P(X, 0), 40, color=INK, w=2)
    for i in range(20): a = 18 * i; f.seg(along(P(X, 0), a, 40), along(P(X, 0), a, 76), color=CUR, w=1.8)
    for r in (49, 58, 67): ps = flat(arc((X, 0), r, 0, 360, 60)); f.path(ps, color=FLD, w=1.8); way(f, ps, .25, color=FLD, head=9, w=1.8); way(f, ps, .75, color=FLD, head=9, w=1.8)
    T(2, "c"); X = 3 * D
    for i in range(9): ellipse(f, P(X - 48 + 12 * i, 0), 6, 36, 90, 270, color="#ffcc80", w=1.6)
    for y in (-22, -7, 7, 22): f.arrow(P(X - 92, y), P(X + 92, y), color=FLD, w=1.8, head=9)
    for i in range(9): ellipse(f, P(X - 48 + 12 * i, 0), 6, 36, -90, 90, color=CUR, w=2.4)
    T(3, "d")


@fig
def wrong2(f):
    H = 105; B = bar(P(0, 0), 90, 17, n=45); box = (-90, -H, 90, H); mag(f, P(0, 0), 90, 17, ends=False); f.path([P(0, -H), P(0, H)], color=FLD, w=1.7); way(f, [P(0, -8), P(0, 8)], .5, color=FLD, head=9, w=1.7)
    for i in range(3): lineof(f, B, P(17 * sqrt((i + .5) / 3.2), 0), box, at=(), mirror=0)
    T16(f, P(-9, 35), "N", bold=True, size=14); T16(f, P(-9, -35), "S", bold=True, size=14); T16(f, P(0, -H - 20), "(e)"); X = 250
    for y in (52, -64): rect(f, X - 75, y, 150, 12, "#e0e0e0")
    for x in range(-60, 61, 24): f.arrow(P(X + x, 52), P(X + x, -51), color=FLD, w=1.8, head=9)
    T16(f, P(X, -H - 20), "(f)"); X = 500; g = 16; f.fill(flat(arc((X, 0), 82, g, 360 - g)) + flat(arc((X, 0), 50, 360 - g, g)), color=IRON); f.path(flat(arc((X, 0), 82, g, 360 - g)) + flat(arc((X, 0), 50, 360 - g, g)) + [along(P(X, 0), g, 82)], color=INK, w=2)
    for r in (56, 63, 70, 77): a, b = along(P(X, 0), g, r), along(P(X, 0), -g, r); f.arrow(a, b, color=FLD, w=1.8, head=8)
    T16(f, along(P(X, 0), 27, 66), "N", bold=True, size=14); T16(f, along(P(X, 0), -27, 66), "S", bold=True, size=14); T16(f, P(X, -H - 20), "(g)")


# ---------------------------------------------------------------- rods and shells across a uniform field (exact, two dimensions)
def level(A, c, x, Y):
    """y with A(x, y) = c, where A grows with y."""
    a, b = -Y * 1.6, Y * 1.6
    for _ in range(40):
        m = (a + b) / 2
        if A(x, m) < c: a = m
        else: b = m
    return (a + b) / 2
@fig
def lines_mat(f):
    R = 40; names = (("superconductor", 0), ("diamagnetic", .6), ("paramagnetic", 1.7), ("ferromagnetic", 500))
    for k, (s, mu) in enumerate(names):
        X = k * 210; K = (mu - 1) / (mu + 1); close(1 + K, 2 * mu / (mu + 1), "vector potential is continuous", 1e-9); A = lambda x, y: (1 + K) * y if x * x + y * y < R * R else y * (1 + K * R * R / (x * x + y * y)); f.ball(P(X, 0), R, fill={"d": "#fff3e0", "p": "#e3f2fd", "s": "#ede7f6", "f": IRON}[s[0]], color=INK)
        for j in range(-4, 5):
            if mu == 0 and j == 0: continue      # it would end on the surface, and magnetic lines never end
            c = j * 19.5 if mu else (j - .0) * 19.5; ps = [P(X + x, level(A, c, x, 95)) for x in range(-88, 89, 2)]; f.path(ps, color=FLD, w=1.8)
        for j in range(-4, 5):
            if mu == 0 and j == 0: continue
            x = 80; y = level(A, j * 19.5, x, 95); f.arrow(P(X + x, y), P(X + x + 13, y), color=FLD, w=1.8, head=9)
        T16(f, P(X, -110), s)
@fig
def shell(f):
    a, b, mu = 48, 78, 60; F = 4 * mu * b * b / ((mu + 1) ** 2 * b * b - (mu - 1) ** 2 * a * a); D, E = F * (1 + mu) / 2, a * a * F * (1 - mu) / 2; C = b * b * (D - 1) + E
    close(D - E / b ** 2, mu * (1 - C / b ** 2), "H along the outer surface", 1e-9); assert F < .15
    def A(x, y): r2 = x * x + y * y; return F * y if r2 < a * a else y * (D + E / r2) if r2 < b * b else y * (1 + C / r2)
    f.fill(flat(arc((0, 0), b, 0, 360)), color=IRON); f.circle(P(0, 0), b, color=INK, w=2); f.fill(flat(arc((0, 0), a, 0, 360)), color="#ffffff"); f.circle(P(0, 0), a, color=INK, w=2)
    for j in range(-6, 7): ps = [P(x, level(A, j * 21, x, 150)) for x in range(-170, 171, 2)]; f.path(ps, color=FLD, w=1.7); f.arrow(P(166, ps[-1][1]), P(182, ps[-1][1]), color=FLD, w=1.7, head=9)
    T16(f, P(0, 22), "nearly no field", size=13, halo=True); f.seg(P(56, 66), P(100, 158), color=GREY, w=1.4); T16(f, P(104, 166), "soft iron", anchor="start")


# ---------------------------------------------------------------- magnetisation and materials
@fig
def slice(f):
    a, b = 24, 58
    for x0, x1, col in ((-170, -20, "#eceff1"), (60, 210, "#eceff1"), (5, 35, "#ffe0b2")):
        f.fill([P(x0, -b), P(x1, -b)] + [P(x1 + a * .4 * cos(d2r(t)), b * sin(d2r(t))) for t in range(-90, 91, 5)] + [P(x0, b)], color=col); ellipse(f, P(x0, 0), a * .4, b, 90, 270, color=INK); ellipse(f, P(x1, 0), a * .4, b, color=INK); f.seg(P(x0, b), P(x1, b)); f.seg(P(x0, -b), P(x1, -b)); f.fill([P(x0 + a * .4 * cos(d2r(t)), b * sin(d2r(t))) for t in range(90, 271, 5)], color=col)
    f.arrow(P(-140, 0), P(-60, 0), color=MOM); f.vec(P(-100, 18), "M", color=MOM); f.dim(P(5, -b - 16), P(35, -b - 16), "*t*", off=-13); T16(f, P(35, -26), "*A*")
    ps = [P(20 + a * .4 * cos(d2r(t)), (b + 1) * sin(d2r(t))) for t in range(100, 261, 4)]; p, q = ps[len(ps) // 2 - 4], ps[len(ps) // 2 + 5]
    # the right end faces are visible, so a point of the rim that is nearer to you (z > 0) is drawn further left
    z = P(20, 0)[0] - (p[0] + q[0]) / 2; assert z > 0 and x3((0, 0, z), (0, q[1] - p[1], 0))[0] > 0      # near half, and its current gives a moment to the right
    f.path(ps, color=CUR, w=3.2); f.arrow(p, q, color=CUR, w=3.2, head=13); T16(f, P(20, b + 16), "*I*_{*t*}", color=CUR)


@fig
def domains(f):
    S = 130
    def poly(X, ps, a, col): f.poly([P(X + x, y) for x, y in ps], fill=col); c = [sum(q[i] for q in ps) / len(ps) for i in (0, 1)]; f.arrow(along(P(X + c[0], c[1]), a + 180, 19), along(P(X + c[0], c[1]), a, 19), color=MOM, w=3)
    C = ("#fff3e0", "#e3f2fd", "#f1f8e9", "#fce4ec"); m = S / 2; one = [((0, 0), (S, 0), (m, m)), ((S, 0), (S, S), (m, m)), ((S, S), (0, S), (m, m)), ((0, S), (0, 0), (m, m))]; A = (0, 90, 180, 270)
    ar = lambda p: abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2; net = lambda ps: [sum(ar(p) * unit(a)[i] for p, a in zip(ps, A)) for i in (0, 1)]; assert math.hypot(*net(one)) < 1e-6
    for p, a, c in zip(one, A, C): poly(0, p, a, c)
    h = 92; two = [((0, 0), (S, 0), (S - 38, h), (38, h)), ((S, 0), (S, S), (S - 38, h)), ((S, S), (0, S), (38, h), (S - 38, h)), ((0, S), (0, 0), (38, h))]; n = net(two); assert n[0] > .3 * S * S * .5 and abs(n[1]) < 1e-6
    for p, a, c in zip(two, A, C): poly(210, p, a, c)
    poly(420, ((0, 0), (S, 0), (S, S), (0, S)), 0, C[0])
    for X, s, k in ((0, "no field", 0), (210, "weak field", 1), (420, "strong field", 2)):
        T16(f, P(X + S / 2, -44), s)
        for i in range(k): f.arrow(P(X + 25, -14 - 10 * i), P(X + S - 25, -14 - 10 * i), color=FLD, w=2, head=9)


def meanfield(t):
    if t >= 1: return 0.
    a, b = 1e-9, 1.
    for _ in range(60):
        m = (a + b) / 2
        if math.tanh(m / t) > m: a = m
        else: b = m
    return a
@fig
def curie(f):
    G = Graph(f, P(0, 0), 320, 170, (0, 1.25), (0, 1.1)); G.axes("*T*", "*M*"); f.path([G.at(t / 200, meanfield(max(t, 1) / 200)) for t in range(0, 201)] + [G.at(1, 0), G.at(1.25, 0)], color=BLUE, w=3); G.xtick(1, "*T*_C"); G.ytick(1, "largest value", dx=-9); T16(f, G.at(.45, .5), "ferromagnetic"); T16(f, G.at(1.3, .22), "paramagnetic")


@fig
def chi_t(f):
    G = Graph(f, P(0, 0), 320, 180, (0, 10), (-.8, 4)); G.axes("*T*", "*χ*", y0=0); G.curve(lambda x: 4 / x, 1.02, 10, color=BLUE); G.hline(-.35, 0, 10, color=FRC, dash=None, w=2.6); T16(f, G.at(4.6, 1.75), "paramagnetic: *χ* = *C*/*T*", color=BLUE, anchor="start"); T16(f, G.at(5, -.85), "diamagnetic", color=FRC); G.ytick(0, "0")


@fig
def rods(f):
    for X, a, s in ((0, 0, "aluminium"), (320, 90, "bismuth")):
        for g, n, c in ((-1, "N", NP), (1, "S", SP)): f.poly([P(X + g * 75, -26), P(X + g * 120, -42), P(X + g * 120, 42), P(X + g * 75, 26)], fill=c); T16(f, P(X + g * 102, 0), n, bold=True)
        for y in (-16, 0, 16): f.arrow(P(X - 72, y), P(X + 72, y), color="#81c784", w=1.5, head=9)
        u, n = unit(a), unit(a + 90); f.poly([add(P(X, 0), add(mul(u, i * 44), mul(n, j * 7))) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill="#ffe0b2"); f.dot(P(X, 0)); T16(f, P(X, -64), s)


# ---------------------------------------------------------------- JEE
@fig
def any(f):
    t, R = 50, 190; O = P(0, 0); p = along(O, t, R); br, bt = 2 * cos(d2r(t)), sin(d2r(t)); k = 62; al = math.degrees(math.atan2(bt, br)); close(math.tan(d2r(al)), .5 * math.tan(d2r(t)), "angle of the field"); close(math.hypot(br, bt), sqrt(1 + 3 * cos(d2r(t)) ** 2), "size")
    f.seg(O, along(O, t, R + 120), color=GREY, dash="5 4", w=1.5); f.arrow(P(-45, 0), P(70, 0), color=MOM, w=4); f.vec(P(84, 0), "m", color=MOM); f.dot(O); T16(f, P(-4, -18), "O", bold=True); f.carc(O, 34, 0, t, color=INK); T16(f, along(O, t / 2, 50), "*θ*"); T16(f, along(along(O, t, 110), t + 90, 14), "*r*")
    a, b, c = along(p, t, k * br), along(p, t + 90, k * bt), along(p, t + al, k * math.hypot(br, bt)); f.arrow(p, a, color="#81c784", w=2.2); f.arrow(p, b, color="#81c784", w=2.2); f.arrow(p, c, color=FLD, w=3.4); f.seg(a, c, color=GREY, w=1.2, dash="4 4"); f.seg(b, c, color=GREY, w=1.2, dash="4 4"); T16(f, add(a, (18, -4)), "*B*_{*r*}", color=FLD); T16(f, add(b, (-16, 6)), "*B*_{*θ*}", color=FLD); f.vec(add(c, (2, 14)), "B", color=FLD); f.carc(p, 36, t, t + al, color=INK); T16(f, along(p, t + al / 2, 50), "*α*", halo=True); f.dot(p); T16(f, add(p, (14, -12)), "P", bold=True)


@fig
def bent(f):
    L = 200
    for X, ph, s in ((0, 0, "straight"), (250, 180, "half circle"), (470, 270, "three quarters")):
        if ph == 0: ps = [P(X - L / 2 + L * i / 60, 0) for i in range(61)]; chord = L
        else: R = L / d2r(ph); a0 = 90 + ph / 2; ps = [along(P(X, 0), a0 - ph * i / 60, R) for i in range(61)]; chord = 2 * R * sin(d2r(ph / 2)); close(dist(ps[0], ps[-1]), chord, "chord", 1e-6)
        f.path(ps[:31], color="#42a5f5", w=9); f.path(ps[30:], color="#ef5350", w=9); d = -20 if ph == 0 else 0; a, b = add(ps[0], (0, d)), add(ps[-1], (0, d)); f.arrow(a, b, color=MOM, w=2.4)
        T16(f, add(ps[0], (-14, 0) if ph < 200 else (-10, -16)), "S", bold=True); T16(f, add(ps[-1], (14, 0) if ph < 200 else (10, -16)), "N", bold=True); T16(f, P(X, -72), s)


@fig
def cable(f):
    O = P(0, 0); f.seg(P(0, -120), P(0, 130), color="#ffb74d", w=7); T16(f, P(14, 122), "cable, above", anchor="start", color=CUR); b, h = 36.0, 30.0; k = 2.6
    F = x3((0, 1, 0), (0, 0, -1)); s = 1 if F[0] > 0 else -1                      # current north, point below the wire: field along I x r
    assert s == -1; e, n, t = P(s * b * k, 0), P(0, h * k), P(s * b * k, h * k); close(math.degrees(math.atan(b / h)), 50.2, "angle", .1); f.arrow(P(0, -92), P(0, -62), color=CUR)
    T16(f, P(12, -78), "*I*", color=CUR, anchor="start"); f.arrow(O, n, color=FLD); f.arrow(O, e, color=FLD); f.arrow(O, t, color=FLD, w=3.6); f.seg(e, t, color=GREY, dash="4 4", w=1.3); f.seg(n, t, color=GREY, dash="4 4", w=1.3); T16(f, add(n, (22, -8)), "*B*_H", color=FLD); T16(f, add(e, (-8, -18)), "*B*_{cable}", color=FLD); T16(f, add(t, (-14, 14)), "*B*_{total}", color=FLD)
    mag(f, O, 72, 6, dirto(O, t), ends=False); f.dot(O); f.arrow(P(150, 20), P(150, 80), color=GREY, w=2); T16(f, P(150, 96), "north")


@fig
def float(f):
    f.path([P(-26, 190), P(-26, 0), P(26, 0), P(26, 190)], color=GREY, w=2.4); y = 124; mag(f, P(0, 18), 32, 20, 90, size=14); mag(f, P(0, y), 32, 20, 270, size=14); f.arrow(P(0, y + 16), P(0, y + 62), color=FRC); T16(f, P(38, y + 56), "repulsion", color=FRC, anchor="start"); f.arrow(P(0, y - 16), P(0, y - 62), color=FRC); T16(f, P(38, y - 54), "weight", color=FRC, anchor="start"); f.dim(P(-46, 18), P(-46, y), "*r*", off=13)
    B = bar(P(0, 18), 32, 20)(P(0, y)); assert B[1] > 0


@fig
def quarter(f):
    a, R = 60, 180; f.arrow(P(0, -20), P(0, 225), color=GREY, w=1.5, head=8); f.arrow(P(-20, 0), P(225, 0), color=GREY, w=1.5, head=8); T16(f, P(-2, 240), "*z*"); T16(f, P(238, 0), "*x*"); z = [P(0, a), P(0, R)]; big = flat(arc((0, 0), R, 90, 0)); x = [P(R, 0), P(a, 0)]; sm = flat(arc((0, 0), a, 0, 90))
    for ps in (z, big, x, sm): f.path(ps, color=BLUE, w=3); way(f, ps, .55, color=BLUE)
    f.arrow(P(0, -14), P(0, 26), color=MOM, w=4); f.vec(P(-18, 12), "m", color=MOM); T16(f, P(-14, a), "*a*"); T16(f, P(-14, R), "*R*"); T16(f, P(a, -16), "*a*"); T16(f, P(R, -16), "*R*")


@fig
def hb(f):
    L, a = 190, 34; B = bar(P(0, 0), L, a, 0, n=60); mag(f, P(0, 0), L, a, 0, ends=False); T16(f, P(-L / 2 + 13, -20), "S", bold=True); T16(f, P(L / 2 - 13, -20), "N", bold=True); ps, shut = lineof(f, B, P(0, 25), (-260, -60, 260, 250), at=(.5,), color=BLUE, w=2.2); assert shut and B(P(0, 25))[0] > 0
    M = 1.0; bi = B(P(0, 0))[0]; inf = bar(P(0, 0), 4000, a, 0, n=500)(P(0, 0))[0]; r = bi * L / (inf * 4000); assert .5 < r < 1       # B / mu0 M in the middle; H = B/mu0 - M is negative
    f.arrow(P(-45, 6), P(45, 6), color=FLD, w=3); f.vec(P(60, 6), "B", color=FLD); f.arrow(P(35, -14), P(-35, -14), color=FRC, w=3); f.vec(P(-50, -14), "H", color=FRC); top = max(p[1] for p in ps); b = B(P(0, top)); assert b[0] < 0
    f.arrow(P(40, top + 12), P(-20, top + 12), color=FLD, w=3); f.arrow(P(40, top + 24), P(-20, top + 24), color=FRC, w=3); f.vec(P(56, top + 8), "B", color=FLD); f.vec(P(56, top + 28), "H", color=FRC)


# ---------------------------------------------------------------- tests
@fig
def test_rods(f):
    L, a, d = 110, 16, 95; B = both(bar(P(-d, 0), L, a, 180, n=50), bar(P(d, 0), L, a, 0, n=50)); box = (-270, -135, 270, 135)
    for X in (-d, d): mag(f, P(X, 0), L, a, 0, ends=False, fill=("#e0e0e0", "#e0e0e0"))
    for y in (3, 7.5, 10.5, 13, 15):
        ps, shut = trace(B, P(d, y), box)
        if not shut: b, _ = trace(B, P(d, y), box, 2., -1); ps = b[::-1] + ps[1:]
        for sx in (1, -1):
            for sy in (1, -1): f.path(thin([P(sx * q[0], sy * q[1]) for q in ps]), color=FLD, w=1.7)
    T16(f, P(-d - L / 2 + 12, 0), "N", bold=True, halo=True); T16(f, P(d + L / 2 - 12, 0), "X", bold=True, halo=True)


@fig
def test_curve(f):
    s = math.atanh(.8) / 1.5; G = Graph(f, P(0, 0), 360, 200, (0, 4), (0, 1)); 
    for i in range(1, 9): G.vline(i * .5, 0, color="#e0e0e0", dash=None, w=1)
    for i in range(1, 11): G.hline(i / 10, color="#e0e0e0", dash=None, w=1)
    G.axes("*B*/*T* (T/K)", "*M*/*M*_s"); G.curve(lambda x: math.tanh(s * x), 0, 4); close(math.tanh(s * 1.5), .8, "curve")
    for i in range(1, 5): G.xtick(i, str(i))
    for y in (.2, .4, .6, .8, 1.0): G.ytick(y, f"{y:.1f}")


@fig
def test_turn(f):
    O = P(0, 0); R = 130; f.circle(O, R, color=GREY, dash="5 5"); f.arrow(P(0, -R - 25), P(0, R + 45), color=GREY, w=1.4, head=8); T16(f, P(0, R + 58), "north"); f.arrow(P(-R - 25, 0), P(R + 75, 0), color=GREY, w=1.4, head=8); T16(f, P(R + 104, 0), "east")
    f.ball(O, 20, fill="#ffffff"); mag(f, O, 30, 3.5, 90, ends=False); p = along(O, 45, R); f.seg(O, p, color=GREY, dash="4 4", w=1.4); f.carc(O, 46, 0, 45, color=INK); T16(f, along(O, 22.5, 62), "*φ*"); T16(f, along(along(O, 45, 85), 135, 13), "*r*"); mag(f, p, 56, 7, 0, ends=False); f.arrow(add(p, (30, 0)), add(p, (54, 0)), color=MOM, w=2.4); f.vec(add(p, (68, 2)), "m", color=MOM)


@fig
def test_strip(f):
    k = 9; pts = [P(0, 10 * k - 0), P(0, 0), P(12 * k, 0), P(12 * k, -0)]; A, B, C, D = P(0, 0), P(0, 10 * k), P(12 * k, 10 * k), P(12 * k, 4 * k); f.path([A, B, C, D], color="#78909c", w=8); T16(f, P(-16, 0), "S", bold=True); T16(f, P(12 * k + 16, 4 * k), "N", bold=True); f.dim(P(-26, 0), P(-26, 10 * k), "10 cm", off=28); f.dim(P(0, 10 * k + 18), P(12 * k, 10 * k + 18), "12 cm", off=14); f.dim(P(12 * k + 30, 10 * k), P(12 * k + 30, 4 * k), "6 cm", off=26)
    close(dist(A, D) / k, sqrt(12 ** 2 + 4 ** 2), "ends", 1e-9)


@fig
def test_stack(f):
    S = P(0, 0); f.ball(S, 8, fill="#fff59d"); T16(f, P(0, -22), "sensor"); mag(f, P(-150, 0), 56, 9, 0, size=14); T16(f, P(-150, 26), "A"); mag(f, P(0, 125), 56, 9, 0, size=14); T16(f, P(-48, 125), "B"); f.dim(P(-150, -40), P(0, -40), "10 cm", off=-14); f.dim(P(46, 0), P(46, 125), "*x*", off=-14); f.seg(P(-116, 0), P(-10, 0), color=GREY, dash="5 4", w=1.4); f.seg(P(0, 114), P(0, 10), color=GREY, dash="5 4", w=1.4)


if __name__ == "__main__":
    for fn in FIGS: f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(len(FIGS), "figures")
