"""Figures for class 12 physics Ch 6, Electromagnetic Induction. x points right, y up, z out of the page (towards you).
No direction of an induced current is typed in. One function, lenz(), gives the sign of -(change of flux) for a normal and the right-hand way round it;
the arrows are then drawn from cross products. Rods use v x B. Where the notes name an order of letters, the script asserts it.
Colours: field green, velocity blue, force red, current orange, north pole red, south pole blue."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *
from phys import slope as dslope
from class12_physics_3 import cap, cell, res, wire, meter
from class12_physics_4 import T16, rect, chg, sym, grid, arc, flat, way, x3, dot3, ellipse, CUR, FLD, VEL, FRC, METAL
from class12_physics_5 import mag, NP, SP

OUT = out_dir(__file__, "class12/physics/6")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
pi, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
LIGHT = "#ffcc80"

# ---------------------------------------------------------------- the one sign rule
def lenz(before, after):
    """Flux along the chosen normal before and after. +1: the current runs the right-hand way round the normal, -1: the other way, 0: none."""
    d = -(after - before); return (d > 1e-12) - (d < -1e-12)
def area2(ps):
    """Signed area of a polygon in the page: positive if it is run through anticlockwise (right-hand way round the normal towards you)."""
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ps, ps[1:] + ps[:1])) / 2
def order(ps, s):
    """The closed path ps (list of points) run through in the sense s = +1 anticlockwise, -1 clockwise."""
    return ps if area2(ps) * s > 0 else ps[::-1]
def emfdir(v, bz):
    """Direction of v x B for a velocity in the page and a field along z."""
    return x3((*v, 0.), (0., 0., bz))[:2]
assert lenz(0, 1) == -1 and area2([P(0, 0), P(1, 0), P(1, 1)]) > 0 and emfdir((1, 0), -1) == (0, 1)
def loop(f, ps, s=0, color=INK, w=3, heads=(.5,), cc=CUR, head=13):
    q = order(ps, s or 1); q = q + [q[0]]; f.path(q, color=color, w=w)
    if s:
        for t in heads: way(f, q, t, color=cc, head=head, w=w)
def T(f, p, s, **kw): T16(f, p, s, **kw)
def velo(f, a, b, s="v", off=(0, 16)):
    f.arrow(a, b, color=VEL)
    if s: f.vec(add(b, off), s, color=VEL)

# ---------------------------------------------------------------- coils in space: axis along x, z towards you; the near half is on the left
def pr(q): return P(q[0] - .3 * q[2], q[1] - .06 * q[2])
def ringpts(x, R, n=72): return [(x, R * cos(2 * pi * i / n), R * sin(2 * pi * i / n)) for i in range(n + 1)]
def draw3(f, pts, near=INK, far="#90a4ae", w=2.6):
    for want in (0, 1):
        seg = []
        for a, b in zip(pts, pts[1:]):
            if ((a[2] + b[2]) / 2 >= 0) == bool(want): seg = seg or [a]; seg.append(b)
            elif seg: f.path([pr(q) for q in seg], color=near if want else far, w=w if want else w * .62); seg = []
        if seg: f.path([pr(q) for q in seg], color=near if want else far, w=w if want else w * .62)
def mark3(f, x, R, ax, side, color=CUR, dphi=16, head=13):
    """Arrow head on a ring at x: current whose own field points along ax (+1 or -1 on x). side 1: near half, -1: far half."""
    c = (0, 0, side); t = x3((ax, 0, 0), c); up = 1 if t[1] > 0 else -1; g = lambda a: (x, R * sin(d2r(a)), side * R * cos(d2r(a)))
    f.arrow(pr(g(-up * dphi)), pr(g(up * dphi * .6)), color=color, w=3, head=head); return up
def helix(x0, x1, R, turns, hand, top=True, n=48):
    """Winding from left to right; hand = +1 if, run through from left to right, its own field points to the right."""
    s = 1 if top else -1; N = int(turns * n); out = []
    for i in range(N + 1):
        a = 2 * pi * i / n * hand; out.append((x0 + (x1 - x0) * i / N, s * R * cos(a), s * R * sin(a)))
    m = sum(x3(a, tuple(b[k] - a[k] for k in range(3)))[0] for a, b in zip(out, out[1:])); assert m * hand > 0; return out
def coilmarks(f, h, ax, R, color=CUR, every=1):
    """Arrow heads on the near half of each turn for a current whose own field points along ax."""
    x = [q for a, q in zip(h, h[1:]) if a[1] * q[1] <= 0 and q[2] > 0]
    for q in x[::every]: mark3(f, q[0], R, ax, 1, color)
def through(h, ax):
    """+1 if a current with its own field along ax runs through the winding h from the left end to the right end."""
    m = sum(x3(a, tuple(b[k] - a[k] for k in range(3)))[0] for a, b in zip(h, h[1:])); return 1 if m * ax > 0 else -1
def poleB(xm, nleft, x):
    """Sign (and rough size) of the field along x on the axis of a bar magnet centred at xm, at x."""
    return (-1 if nleft else 1) / abs(x - xm) ** 3


# ---------------------------------------------------------------- 6.1 - 6.4
@fig
def magnet(f):
    R = 38
    for k, (x0, x1, s) in enumerate(((170, 140, "nearer"), (140, 140, "at rest"), (140, 170, "away"))):
        X = 205 * k; h = helix(X, X + 60, R, 4, 1, top=False); draw3(f, h, near="#5d4037", far="#bcaaa4", w=2.8); ax = lenz(poleB(x0, True, 30), poleB(x1, True, 30)); xm = X + 142
        a, b = pr(h[0]), pr(h[-1]); y = -88; wire(f, a, P(a[0], y)); wire(f, b, P(b[0], y)); m = P((a[0] + b[0]) / 2, y); f.seg(P(a[0], y), P(m[0] - 17, y)); f.seg(P(m[0] + 17, y), P(b[0], y)); f.circle(m, 17, color=INK, w=2.2)
        t = 90 - 40 * ax; f.arrow(along(m, t + 180, 9), along(m, t, 13), color=INK, w=2, head=7); mag(f, P(xm, 0), 60, 11, 180, size=14)
        if ax: coilmarks(f, h, ax, R); d = 1 if x1 > x0 else -1; f.arrow(P(xm - 22 * d, 28), P(xm + 22 * d, 28), color=VEL); assert ax == (1 if k == 0 else -1)
        T(f, P(X + 78, -130), {"nearer": "comes nearer", "at rest": "rests", "away": "goes away"}[s])


@fig
def flux(f):
    for k, t in enumerate((0, 60, 90)):
        X = 195 * k; c = P(X, 0); L = 62
        for y in (-48, -24, 0, 24, 48): f.arrow(P(X - 78, y), P(X + 78, y), color="#81c784", w=1.6, head=8)
        u = unit(90 + t); f.seg(along(c, 90 + t, -L), along(c, 90 + t, L), w=5); n = unit(t); f.arrow(c, along(c, t, 58), color=PURPLE, w=2.4); T(f, add(along(c, t, 58), (14, 12) if t < 90 else (14, 4)), "*n*", color=PURPLE)
        if 0 < t < 90: f.carc(c, 26, 0, t, color=INK); T(f, along(c, t / 2, 42), "*θ*", halo=True)
        close(abs(u[0] * n[0] + u[1] * n[1]), 0, "normal", 1e-9); T(f, P(X, -88), {0: "*θ* = 0:  *Φ* = *BA*", 60: "*Φ* = *BA* cos *θ*", 90: "*θ* = 90°:  *Φ* = 0"}[t], size=15)
    f.vec(P(485, 58), "B", color=FLD)


@fig
def rule(f):
    a, b = 120, 30; pts = [P(a * cos(d2r(t)), b * sin(d2r(t))) for t in range(0, 361, 4)]; f.path(pts, color=INK, w=3)
    # horizontal loop seen from above: x right, z towards you (down in the picture), normal y up
    for t in (20, 90, 160, 200, 270, 340):
        r = (cos(d2r(t)), 0, -sin(d2r(t))); d = x3((0, 1, 0), r); q = P(a * r[0], -b * r[2]); g = P(a * d[0], -b * d[2]); L = math.hypot(*g); f.arrow(add(q, mul(g, -9 / L)), add(q, mul(g, 9 / L)), color=CUR, w=3, head=14)
    f.arrow(P(0, 0), P(0, 110), color=PURPLE); T(f, P(16, 104), "*n*", color=PURPLE); T(f, P(30, 78), "right thumb", anchor="start", color=PURPLE); T(f, P(0, -52), "fingers: the positive way round", color=CUR)


@fig
def four(f):
    for k, (z, g) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
        c = P(150 * k, 0); s = lenz(z * 1, z * (2 if g > 0 else .5)); assert s == {(1, 1): -1, (1, -1): 1, (-1, 1): 1, (-1, -1): -1}[(z, g)]
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if abs(i) + abs(j) < 2 or 1: sym(f, add(c, (24 * i, 24 * j)), z, 6)
        loop(f, flat(arc(c, 54, 0, 360, 72)[:-1]), s, heads=(.125, .625)); T(f, add(c, (0, -78)), "grows" if g > 0 else "falls"); T(f, add(c, (0, 78)), "clockwise" if s < 0 else "anticlockwise", color=CUR, size=15)


@fig
def loops3(f):
    bz = -1
    def panel(X, x0, x1, ps, names, inside_grows, want, vx):
        grid(f, X + x0, -75, X + x1, 75, bz, 30); f.seg(P(X + (x0 if x0 > 0 else x1), -80), P(X + (x0 if x0 > 0 else x1), 80), color=GREY, dash="5 4", w=1.4); q = [P(X + p[0], p[1]) for p in ps]
        def inside(sh):
            n = 0
            for i in range(-100, 260, 4):
                for j in range(-90, 91, 4):
                    p = (i + .5, j + .5); c = False
                    for a, b in zip(ps, ps[1:] + ps[:1]):
                        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]: c = not c
                    n += c and x0 <= p[0] + sh <= x1
            return n
        s = lenz(bz * inside(0), bz * inside(12)); assert (inside(12) > inside(0)) == inside_grows; loop(f, q, s, heads=(.3, .8)); path = order(q, s); nm = "".join(names[q.index(p)] for p in path); assert want in nm + nm, (nm, want)
        m = P(sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q))
        for p, n in zip(q, names): T(f, along(p, dirto(m, p), 15), n, bold=True, halo=True)
        xr = max(p[0] for p in q); velo(f, P(xr + 24, vx), P(xr + 62, vx), off=(-14, 16))
    panel(0, 20, 110, [(-55, -32), (55, -32), (55, 32), (-55, 32)], "abcd", True, "abcd", 48)
    panel(235, -40, 45, [(5, -45), (5, 45), (90, 0)], "bac", False, "bac", 38)
    panel(450, -40, 45, [(-8, -42), (-22, 28), (52, 52), (80, -20)], "cdab", False, "cdab", 50); f.vec(P(20, 92), "B", color=FLD)


@fig
def capring(f):
    R = 74; mag(f, P(-170, 0), 96, 14, 0); mag(f, P(170, 0), 96, 14, 0); f.seg(P(-118, 0), P(118, 0), color=GREY, dash="5 5", w=1.4)
    f.arrow(P(-200, -34), P(-140, -34), color=VEL); f.arrow(P(200, -34), P(140, -34), color=VEL)
    B0 = poleB(-170, False, 0) + poleB(170, False, 0); B1 = poleB(-150, False, 0) + poleB(150, False, 0); assert B0 > 0; ax = lenz(B0, B1); assert ax == -1
    pts = ringpts(0, R); far = [q for q in pts if q[2] <= 0]; up = [q for q in far if q[1] >= 9]; dn = [q for q in far if q[1] <= -9]; near = [q for q in pts if q[2] >= 0]; near.sort(key=lambda q: q[1]); up.sort(key=lambda q: q[1]); dn.sort(key=lambda q: q[1])
    for s in (up, dn): f.path([pr(q) for q in s], color="#90a4ae", w=2.2)
    x = pr(up[0])[0]; f.seg(P(x - 15, 9), P(x + 15, 9), color=INK, w=3.2); f.seg(P(x - 15, -9), P(x + 15, -9), color=INK, w=3.2); f.seg(pr(up[0]), P(x, 9), color="#90a4ae", w=2.2); f.seg(pr(dn[-1]), P(x, -9), color="#90a4ae", w=2.2)
    f.path([pr(q) for q in near], color=INK, w=3); u = mark3(f, 0, R, ax, 1); assert u == 1
    d = x3((ax, 0, 0), (0, 0, -1))[1]; assert d < 0        # far side: the current runs down, so it brings positive charge to the upper plate
    T(f, P(x + 28, 14), "A", bold=True); T(f, P(x + 28, -14), "B", bold=True); T(f, P(-34, 64), "near side", size=14, anchor="end"); T(f, P(34, 64), "far side", size=14, anchor="start")


@fig
def corner(f):
    L = 110; iso = lambda x, y, z: P(y - .5 * x, z - .4 * x); V = {"A": (0, 0, 0), "B": (1, 0, 0), "C": (1, 1, 0), "D": (0, 1, 0), "E": (0, 1, 1), "F": (0, 0, 1)}; q = {k: iso(*(L * i for i in v)) for k, v in V.items()}
    f.fill([q[k] for k in "ABCD"], color="#e3f2fd"); f.fill([q[k] for k in "ADEF"], color="#f1f8e9")
    for v, n, d in (((1.55, 0, 0), "x", (-10, -6)), ((0, 1.5, 0), "y", (12, 0)), ((0, 0, 1.45), "z", (0, 13))): e = iso(*(L * i for i in v)); f.arrow(q["A"], e, color=GREY, w=1.4, head=8); T(f, add(e, d), f"*{n}*", color=GREY)
    f.seg(q["A"], q["D"], color=GREY, dash="5 4"); ps = [q[k] for k in "ABCDEFA"]; f.path(ps, color=INK, w=3.2); at = [(i + .5) / 6 for i in range(6)]
    for a, b in zip(ps, ps[1:]): way(f, [a, b], .55, color=INK, head=12)
    S = tuple(sum(c) / 2 for c in zip(*(x3(V[a], V[b]) for a, b in zip("ABCDEF", "BCDEFA")))); assert S == (1, 0, 1), S
    for k, d in {"A": (-13, 10), "B": (-14, 0), "C": (12, -10), "D": (15, -10), "E": (14, 8), "F": (-14, 4)}.items(): T(f, add(q[k], d), k, bold=True)


# ---------------------------------------------------------------- 6.5 moving wires
def rails(f, w=300, h=120, x=220, bz=-1, R=True, step=36, wR=0, lab="*R*"):
    grid(f, -10, -30, w + 20, h + 30, bz, step)
    if R: res(f, P(0, 0), P(0, h), lab, 22, anchor="end")
    else: f.seg(P(0, 0), P(0, h))
    f.seg(P(0, h), P(w, h)); f.seg(P(0, 0), P(w, 0))
def rodv(f, x, h, a=8, ex=14): rect(f, x - a / 2, -ex, a, h + 2 * ex, METAL)


@fig
def rail(f):
    h, x = 120, 190; rails(f, 320, h, x); rodv(f, x, h); v = (1, 0); e = emfdir(v, -1); assert e == (0, 1); s = lenz(-1, -1.1); assert s == 1       # flux into the page grows: anticlockwise, up in the rod
    f.arrow(P(x + 14, 30), P(x + 14, 72), color=CUR); T(f, P(x + 28, 50), "*I*", color=CUR); way(f, [P(x, h), P(0, h)], .5); way(f, [P(0, 0), P(x, 0)], .5); F = x3((0, 1, 0), (0, 0, -1)); assert F[0] == -1
    f.arrow(P(x - 4, 60), P(x - 62, 60), color=FRC); f.vec(P(x - 54, 78), "F", color=FRC); f.arrow(P(x + 4, 92), P(x + 62, 92), color=PURPLE); T(f, P(x + 70, 92), "your pull", color=PURPLE, anchor="start", halo=True); velo(f, P(x + 50, 22), P(x + 104, 22), off=(14, 4)); f.dim(P(-56, 0), P(-56, h), "*l*", off=14); f.dim(P(0, -46), P(x, -46), "*x*", off=-14); f.vec(P(354, h + 20), "B", color=FLD); T(f, P(x + 4, h + 30), "+", bold=True, color=FRC, size=20); T(f, P(x + 4, -30), "−", bold=True, color=VEL, size=20)


@fig
def rod(f):
    grid(f, -100, -30, 170, 190, -1, 36); rect(f, -11, 0, 22, 160, METAL); u = emfdir((1, 0), -1); assert u == (0, 1)
    for y in (150, 134): chg(f, P(0, y), 1, r=7)
    for y in (10, 26): chg(f, P(0, y), -1, r=7)
    c = P(0, 80); f.arrow(c, P(0, 122), color=FRC); f.arrow(c, P(0, 38), color=PURPLE); chg(f, c, 1, r=8); T(f, P(20, 112), "*qvB*", color=FRC, anchor="start", halo=True); T(f, P(20, 48), "*qE*", color=PURPLE, anchor="start", halo=True); velo(f, P(70, 80), P(130, 80)); f.dim(P(-36, 0), P(-36, 160), "*l*", off=14); f.vec(P(188, 180), "B", color=FLD)


@fig
def spin(f):
    R = 100; grid(f, -125, -125, 125, 125, -1, 40); f.circle(P(0, 0), R, color="#78909c", w=6); t = 35; f.seg(P(0, 0), along(P(0, 0), t, R), w=6, color="#546e7a"); r1, r2 = 58, 70; f.seg(along(P(0, 0), t, r1), along(P(0, 0), t, r2), w=9, color=CUR); f.dot(P(0, 0)); T(f, P(-14, -8), "O", bold=True)
    m = along(P(0, 0), t, 64); d = unit(t - 90); f.arrow(m, add(m, mul(d, 50)), color=VEL); T(f, add(m, (-4, -46)), "*v* = *ωr*", color=VEL, halo=True); T(f, along(along(P(0, 0), t, 66), t + 90, 18), "d*r*", halo=True); f.dim(along(P(0, 0), t + 90, 12), along(along(P(0, 0), t + 90, 12), t, 50), "*r*", off=11)
    ps = [along(P(0, 0), a, 34) for a in range(250, 184, -3)]; f.path(ps, color=VEL, w=2.2); f.arrow(ps[-6], along(P(0, 0), 178, 34), color=VEL, w=2.2); T(f, along(P(0, 0), 215, 50), "*ω*", color=VEL, halo=True); f.vec(P(142, 108), "B", color=FLD); e = emfdir(d, -1); close(e[0], unit(t)[0], "outwards", 1e-9)


@fig
def strip(f):
    k = 200; a, W, v, B, Rr = .20, .50, .50, .60, .40; X0 = 100; grid(f, X0, -10, X0 + W * k, 100, -1, 25); f.vec(P(X0 + 116, 90), "B", color=FLD); y = 25; q = [P(X0 - a * k - 30, y), P(X0 - 30, y), P(X0 - 30, y + a * k), P(X0 - a * k - 30, y + a * k)]; f.path(q + [q[0]], color=INK, w=3); velo(f, P(X0 - 26, y + 20), P(X0 + 20, y + 20), off=(8, 14)); f.dim(P(X0, 114), P(X0 + W * k, 114), "50 cm", off=14); f.dim(P(q[0][0], y - 14), P(q[1][0], y - 14), "20 cm", off=-14)
    G = Graph(f, P(20, -178), 300, 100, (0, 1.6), (-.2, .2)); G.axes("*t* (s)", "*I* (A)")
    def cover(t): x = v * t; return max(0, min(x, W) - max(x - a, 0))
    def I(t): h = 1e-5; return -(-B * a * (cover(t + h) - cover(t - h)) / 2 / h) / Rr       # normal towards you, field into the page
    close(I(.2), .15, "in", 1e-6); close(I(.7), 0, "inside", 1e-6); close(I(1.2), -.15, "out", 1e-6)
    ps = [G.at(0, .15), G.at(.4, .15), G.at(.4, 0), G.at(1, 0), G.at(1, -.15), G.at(1.4, -.15), G.at(1.4, 0), G.at(1.55, 0)]; f.path([G.at(0, 0)] + ps, color=CUR, w=3)
    for t, d in ((.4, (0, -17)), (1.0, (0, 17)), (1.4, (0, 17))): G.xtick(t, f"{t:.1f}", dx=d[0], dy=d[1])
    for y in (.15, -.15): G.ytick(y, f"{y:.2f}".replace("-", "−"))
    T(f, add(G.at(.2, .15), (18, 14)), "anticlockwise", size=14, halo=True); T(f, add(G.at(1.2, -.15), (0, -14)), "clockwise", size=14)


@fig
def slant(f):
    d = 110; grid(f, -10, -28, 330, d + 28, 1, 36); res(f, P(0, 0), P(0, d), "*R*", 22, anchor="end"); f.seg(P(0, 0), P(310, 0)); f.seg(P(0, d), P(310, d)); th = 60; Q = P(140, 0); Pp = P(140 + d / math.tan(d2r(th)), d); f.seg(along(Q, th + 180, 14), along(Pp, th, 14), w=6, color="#546e7a"); f.carc(Q, 28, 0, th, color=INK); T(f, along(Q, th / 2, 44), "*θ*", halo=True); T(f, add(Q, (-4, -20)), "Q", bold=True); T(f, add(Pp, (0, 24)), "P", bold=True); m = mul(add(Q, Pp), .5); velo(f, m, add(m, (64, 0)), off=(8, 16)); f.dim(P(300, 0), P(300, d), "*d*", off=-14); f.vec(P(346, d + 16), "B", color=FLD); assert lenz(1, 1.1) == -1


# ---------------------------------------------------------------- 6.6, 6.7
@fig
def efield(f):
    R = 90; s = lenz(-1, -1.2); assert s == 1; f.ball(P(0, 0), R, fill="#f1f8e9", color="#81c784")
    for i in range(-2, 3):
        for j in range(-2, 3):
            if i * i + j * j < 6: sym(f, P(34 * i, 34 * j), -1, 5, "#81c784", 1.4)
    for r in (51, 118): ps = flat(arc(P(0, 0), r, 0, 360 * s, 120)); f.path(ps, color=PURPLE, w=2.2); [way(f, ps, t, color=PURPLE, head=12, w=2.2) for t in (.06, .31, .56, .81)]
    f.vec(P(134, 40), "E", color=PURPLE); T(f, P(104, -108), "*B* grows", color=FLD, anchor="start"); f.seg(P(0, 0), P(-R, 0), color=GREY, dash="4 3"); T(f, P(-72, 12), "*R*", halo=True)


@fig
def egraph(f):
    G = Graph(f, P(0, 0), 330, 130, (0, 3), (0, 1.1)); G.axes("*r*", "*E*"); G.curve(lambda x: x, 0, 1, color=PURPLE, n=4); G.curve(lambda x: 1 / x, 1, 3, color=PURPLE); G.vline(1, 0, 1); G.hline(1, 0, 1); G.xtick(1, "*R*"); G.ytick(1, "½*R* d*B*/d*t*"); T(f, add(G.at(.5, .5), (-14, 14)), "∝ *r*", anchor="end"); T(f, add(G.at(1.7, 1 / 1.7), (12, 14)), "∝ 1/*r*", anchor="start")


@fig
def eddy(f):
    for X, slots in ((0, False), (270, True)):
        edge = X - 4; grid(f, X + 8, -52, X + 92, 52, -1, 28); f.seg(P(edge, -56), P(edge, 56), color=GREY, dash="5 4", w=1.4); w, h = 84, 74; x0 = X - 46; f.seg(P(x0 + w / 2, h / 2), P(X - 12, 150), w=4, color="#8d6e63"); f.dot(P(X - 12, 150)); rect(f, x0, -h / 2, w, h, "#ffccbc")
        s = lenz(0, -1); assert s == 1
        if slots:
            for i in range(1, 5): rect(f, x0 + w * i / 5 - 2, -h / 2, 4, h * .78, "#ffffff")
            c = x0 + w * 2.5 / 5; q = [P(c - 4.5, -h / 2 + 7), P(c + 4.5, -h / 2 + 7), P(c + 4.5, 15), P(c - 4.5, 15)]; loop(f, q, s, color=CUR, w=1.4, heads=(.3, .85), head=6)      # the finger that the edge of the field cuts
        else:
            q = [P(X - 26 + 0, -26), P(X + 28, -26), P(X + 28, 26), P(X - 26, 26)]; loop(f, q, s, color=CUR, w=2.6, heads=(.13, .4, .63, .9), head=12); F = x3((0, 1, 0), (0, 0, -1)); assert F[0] < 0        # up on the side inside the field: the force points back
        assert min(p[0] for p in q) < edge - 3 and max(p[0] for p in q) > edge + 3, "no flux change: the loop doesn't cross the edge of the field"
        F = 58 if not slots else 20; f.arrow(P(x0 - 4, 0), P(x0 - 4 - F, 0), color=FRC); f.vec(P(x0 - 4 - F / 2, 18), "F", color=FRC); velo(f, P(X + 46, 74), P(X + 92, 74), off=(12, 2)); T(f, P(X + 20, -76), "with slots" if slots else "solid")
    f.vec(P(378, 40), "B", color=FLD)


@fig
def unipolar(f):
    R, H = 40, 130; f.fill([P(-R, 0), P(R, 0), P(R, H), P(-R, H)], color=NP); f.fill([P(-R, 0), P(R, 0), P(R, H / 2), P(-R, H / 2)], color=SP); ellipse(f, P(0, 0), R, 11, 180, 360); f.fill([P(R * cos(d2r(t)), 11 * sin(d2r(t))) for t in range(180, 361, 6)], color=SP); ellipse(f, P(0, H / 2), R, 11, 180, 360, color="#90a4ae", w=1.4); f.fill([P(R * cos(d2r(t)), H + 11 * sin(d2r(t))) for t in range(0, 361, 6)], color="#ffcdd2"); ellipse(f, P(0, H), R, 11); f.seg(P(-R, 0), P(-R, H)); f.seg(P(R, 0), P(R, H)); T(f, P(0, H - 30), "N", bold=True); T(f, P(0, 16), "S", bold=True)
    f.seg(P(0, H), P(0, H + 40)); f.seg(P(0, H + 40), P(110, H + 40)); f.seg(P(110, H + 40), P(110, 118)); f.circle(P(110, 102), 16, color=INK, w=2.2); T(f, P(110, 102), "A", bold=True); f.seg(P(110, 86), P(110, 50)); f.arrow(P(110, 50), P(R + 1, 50), color=INK, w=2.4); T(f, P(74, 34), "contact", size=14)
    f.seg(P(0, -12), P(0, -34), color=GREY, dash="5 4"); ps = [P(30 * cos(d2r(t)), -26 + 8 * sin(d2r(t))) for t in range(200, 335, 6)]; f.path(ps, color=VEL, w=2.2); f.arrow(ps[-2], add(ps[-1], (5, 4)), color=VEL, w=2.2); T(f, P(48, -26), "*ω*", color=VEL)


# ---------------------------------------------------------------- 6.8 - 6.10
@fig
def coax(f):
    r1, r2, L = 26, 56, 300
    for x in range(0, L + 1, 20): f.path([pr(q) for q in ringpts(x, r2) if q[2] <= 0], color="#ffcc80", w=1.6)
    for x in range(0, L + 1, 12): f.path([pr(q) for q in ringpts(x, r1)], color="#64b5f6", w=1.5)
    for x in range(0, L + 1, 20): f.path([pr(q) for q in ringpts(x, r2) if q[2] >= 0], color=CUR, w=2)
    f.seg(P(-60, 0), P(L + 90, 0), color=GREY, dash="6 4", w=1.4); f.dim(P(0, -78), P(L, -78), "*l*", off=-14); f.dim(P(L + 40, 0), P(L + 40, r1), "", off=0); T(f, P(L + 58, 13), "*r*_1"); f.dim(P(L + 78, 0), P(L + 78, r2), "", off=0); T(f, P(L + 96, 30), "*r*_2"); f.seg(P(L + 6, r1), P(L + 44, r1), color=GREY, w=1); f.seg(P(L + 6, r2), P(L + 82, r2), color=GREY, w=1); T(f, P(70, 76), "outer: *n*_2", color=CUR); T(f, P(220, 76), "inner: *n*_1", color=VEL)


@fig
def energy(f):
    G = Graph(f, P(0, 0), 230, 130, (0, 1.15), (0, 1.15)); G.y0 = 0; G.shade(lambda x: x, 0, 1, FILL_ORANGE); G.axes("*I*", "*NΦ*"); G.curve(lambda x: x, 0, 1.12); G.vline(1, 0, 1); G.hline(1, 0, 1); G.xtick(1, "*I*"); G.ytick(1, "*LI*"); T(f, G.at(.68, .28), "½*LI*^2"); close(area(lambda x: x, 0, 1), .5, "half")


@fig
def current(f):
    p = [(0, 0), (5, 1), (10, -2), (30, 0), (40, 0)]; G = Graph(f, P(0, 0), 400, 170, (0, 41), (-2.2, 1.4)); G.axes("*t* (s)", "*I* (A)"); f.path([G.at(*q) for q in p], color=CUR, w=3)
    for t in (5, 10, 15, 20, 25, 30, 35, 40): G.xtick(t, str(t), dy=17 if t in (10, 15, 20, 25) else -17)
    for y in (1, -1, -2): G.ytick(y, str(y).replace("-", "−"))
    G.hline(-2, 0, 10); f.dot(G.at(5, 1)); f.dot(G.at(10, -2)); s = lambda i: (p[i + 1][1] - p[i][1]) / (p[i + 1][0] - p[i][0]); close(s(1) / s(0), -3, "slopes", 1e-9); close(s(2) / s(0), .5, "slopes", 1e-9)


@fig
def generator(f):
    pj = lambda q: P(q[0] - .42 * q[2], q[1] - .26 * q[2])       # y: axis (upright), z towards you
    b, H, t = 62, 112, 40; u = (cos(d2r(t)), 0, sin(d2r(t))); q = lambda s, y: pj((s * b * u[0], y, s * b * u[2])); circ = lambda y, r: [pj((r * cos(d2r(k)), y, r * sin(d2r(k)))) for k in range(0, 361, 6)]
    def pole(x0, x1, fill, n): f.poly([P(x0, -8), P(x1, -8), P(x1, H + 8), P(x0, H + 8)], fill=fill); T(f, P((x0 + x1) / 2, H / 2), n, bold=True, size=22)
    pole(-200, -118, NP, "N"); pole(118, 200, SP, "S")
    for y in (22, 56, 90): f.arrow(P(-112, y), P(112, y), color="#a5d6a7", w=1.6, head=9)
    f.vec(P(98, 106), "B", color=FLD); f.seg(P(0, H + 6), P(0, H + 34), color="#b0bec5", w=6); f.seg(P(0, -12), P(0, -150), color="#b0bec5", w=6)
    y1, y2, r = -66, -112, 22; g1, g2 = P(12, 0), P(-12, 0)
    for y in (y1, y2): c = circ(y, r); f.path(c[30:] + c[:1], color="#a1887f", w=5)
    f.path([g1, P(12, y1 + 4)], color=CUR, w=3.4); f.path([g2, P(-12, y2 + 4)], color=CUR, w=3.4)
    for y in (y1, y2): c = circ(y, r); f.path(c[:31], color="#5d4037", w=6)
    f.path([g2, q(-1, 0), q(-1, H), q(1, H), q(1, 0), g1], color=CUR, w=4.2)
    for y in (y1, y2): rect(f, r + 4, y - 7, 18, 14, "#424242"); f.seg(P(r + 22, y), P(150, y)); f.seg(P(150, y), P(150, (y1 + y2) / 2 + (11 if y == y1 else -11)))
    m = P(150, (y1 + y2) / 2); f.circle(m, 11, color=INK, w=2.2); f.cross(m, color=INK, r=10); T(f, add(m, (20, 0)), "lamp", anchor="start"); T(f, P(-r - 16, (y1 + y2) / 2), "slip rings", anchor="end"); T(f, P(r + 14, y1 + 20), "brushes", anchor="start"); T(f, P(-78, H + 24), "coil", color=CUR)
    ps = [pj((26 * cos(d2r(k)), H + 26, 26 * sin(d2r(k)))) for k in range(150, 20, -6)]; f.path(ps, color=VEL, w=2.2); f.arrow(ps[-2], add(ps[-1], (5, 5)), color=VEL, w=2.2); T(f, P(44, H + 30), "*ω*", color=VEL)


@fig
def sine(f):
    for y, fn, n, c in ((150, lambda x: cos(2 * pi * x), "*Φ*", FLD), (0, lambda x: sin(2 * pi * x), "*ε*", CUR)):
        G = Graph(f, P(0, y - 45), 400, 90, (0, 1.05), (-1, 1)); G.axes("*t*", n); G.curve(fn, 0, 1, color=c, w=3); G.ytick(1, "*BA*" if c == FLD else "*NBAω*")
        for i in range(1, 5): G.vline(i / 4, -1, 1); G.xtick(i / 4, ("*T*/4", "*T*/2", "3*T*/4", "*T*")[i - 1] if c == CUR else None, dy=-17 if i == 1 else 17, dx=16 if i in (1, 2) else -18 if i == 3 else -10)
    for i in range(5):
        x = 400 / 1.05 * i / 4; c = P(x, 262); a = 90 * i; f.arrow(P(x - 34, 262), P(x + 34, 262), color="#a5d6a7", w=1.4, head=7); f.seg(along(c, a + 90, 20), along(c, a - 90, 20), w=4); f.arrow(c, along(c, a, 22), color=PURPLE, w=2, head=8)
    for x in (.1, .3, .6): close(-dslope(lambda t: cos(2 * pi * t), x), 2 * pi * sin(2 * pi * x), "emf", 1e-4)


# ---------------------------------------------------------------- JEE part
@fig
def bent(f):
    pts = [P(0, 0), P(34, 26), P(14, 58), P(60, 78), P(44, 112), P(70, 140)]; n = 12; S = []
    for i in range(len(pts) - 1):
        a, b, c, d = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for j in range(n): t = j / n; S.append(tuple(.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t + (3 * q - p - 3 * r + s) * t ** 3) for p, q, r, s in zip(a, b, c, d)))
    S.append(pts[-1]); grid(f, -50, -25, 210, 165, -1, 36); f.path(S, color="#546e7a", w=5); e = emfdir((1, 0), -1); tot = sum((b[0] - a[0]) * e[0] + (b[1] - a[1]) * e[1] for a, b in zip(S, S[1:])); close(tot, 140, "only the height counts", 1e-6)
    f.seg(P(0, 0), P(70, 140), color=GREY, dash="6 4"); f.vec(P(20, 84), "L"); velo(f, P(110, 70), P(170, 70)); f.dim(P(-30, 0), P(-30, 140), "", off=0); T(f, P(-36, 70), "this counts", anchor="end", size=15); f.seg(P(-34, 140), P(70, 140), color=GREY, w=1, dash="3 3"); f.seg(P(-34, 0), P(0, 0), color=GREY, w=1, dash="3 3"); f.vec(P(228, 150), "B", color=FLD)


@fig
def three(f):
    W = 1.4      # chosen so that the coil's highest speed, 1/W, is clearly not the limit of the resistor
    G = Graph(f, P(0, 0), 340, 170, (0, 6.6), (-1.1, 2.3)); G.axes("*t*", "*v*"); G.curve(lambda t: t, 0, 2.25, color=GREY, dash="5 4"); G.curve(lambda t: 1 - math.exp(-t), 0, 6.4, color=CUR); G.curve(lambda t: .36 * t, 0, 6.2, color=VEL); G.curve(lambda t: sin(W * t) / W, 0, 6.4, color=PURPLE)
    def sim(kind):
        x = v = 0.; h = 1e-3; out = []
        for i in range(6000): Fm = v if kind == "R" else W * W * x; a = 1 - Fm; v += a * h; x += v * h; out.append(v)
        return out
    close(sim("R")[1999], 1 - math.exp(-2), "resistor", 2e-3); close(sim("L")[1999], sin(2 * W) / W, "coil", 2e-3); assert 1 / W < .8; G.hline(1); G.ytick(1, "*v*_t")
    T(f, add(G.at(2.25, 2.25), (8, 4)), "no field", color=GREY, anchor="start", size=15); T(f, add(G.at(6.2, 2.2), (4, 8)), "capacitor", color=VEL, anchor="start", size=15); T(f, add(G.at(6.4, 1), (6, -2)), "resistor", color=CUR, anchor="start", size=15); T(f, add(G.at(1.5 * pi / W, -1 / W), (0, -15)), "coil", color=PURPLE, size=15)


@fig
def wireloop(f):
    H = 170; f.seg(P(0, -20), P(0, H + 20), w=4); f.arrow(P(0, H - 10), P(0, H + 24), color=CUR); T(f, P(-16, H + 14), "*I*", color=CUR); a, b, y0, l = 70, 200, 30, 110; r, d = 120, 12; rect(f, r, y0, d, l, FILL_ORANGE); f.path([P(a, y0), P(b, y0), P(b, y0 + l), P(a, y0 + l), P(a, y0)], color=INK, w=3); z = x3((0, 1, 0), (1, 0, 0))[2]; assert z < 0
    for q in (P(95, 60), P(95, 112), P(165, 60), P(165, 112)): sym(f, q, z, 6)
    f.vec(P(183, 88), "B", color=FLD); f.dim(P(0, 8), P(a, 8), "*a*", off=-13); f.dim(P(0, -18), P(b, -18), "*b*", off=-13); f.dim(P(0, y0 + l + 14), P(r, y0 + l + 14), "*r*", off=13); T(f, P(r + d / 2 + 14, y0 + l + 14), "d*r*"); f.dim(P(b + 18, y0), P(b + 18, y0 + l), "*l*", off=-13)


@fig
def meters(f):
    R = 74; f.ball(P(0, 0), 36, fill="#f1f8e9", color="#81c784"); s = lenz(-1, -1.2)
    for x, y in ((0, 0), (17, 0), (-17, 0), (0, 17), (0, -17)): sym(f, P(x, y), -1, 5, FLD, 1.4)
    top, bot = P(0, R), P(0, -R)
    for sg, n in ((-1, "*R*_1"), (1, "*R*_2")):
        f.path([P(sg * R * sin(d2r(t)), R * cos(d2r(t))) for t in range(0, 61, 3)], color=INK, w=2.4); f.path([P(sg * R * sin(d2r(t)), R * cos(d2r(t))) for t in range(120, 181, 3)], color=INK, w=2.4)
        out = [P(sg * (R + 7 * (1 if i % 2 else -1)) * sin(d2r(60 + 60 * (i + .5) / 9)), (R + 7 * (1 if i % 2 else -1)) * cos(d2r(60 + 60 * (i + .5) / 9))) for i in range(9)]; f.path([P(sg * R * sin(d2r(60)), R * cos(d2r(60)))] + out + [P(sg * R * sin(d2r(120)), R * cos(d2r(120)))], color=INK, w=2.4); T(f, P(sg * (R - 25), 0), n, halo=True, size=15)
        X = sg * 150; c = P(X, 0); f.path([top, P(0, R + 26), P(X, R + 26), P(X, 16)], color=INK, w=2); f.path([bot, P(0, -R - 26), P(X, -R - 26), P(X, -16)], color=INK, w=2); f.circle(c, 16, color=INK, w=2.2); T(f, c, "V", bold=True); T(f, P(X + sg * 24, 0), "*IR*_1" if sg < 0 else "*IR*_2", anchor="end" if sg < 0 else "start")
    f.dot(top); f.dot(bot); T(f, add(top, (12, 13)), "P", bold=True, anchor="start"); T(f, add(bot, (12, -13)), "Q", bold=True, anchor="start")
    for t0 in (35, 215): ps = flat(arc(P(0, 0), R, t0, t0 + 14 * s, 8)); way(f, ps, .5)


@fig
def both(f):
    h, x = 90, 190; rails(f, 300, h, x, R=False); rodv(f, x, h); velo(f, P(x + 8, 45), P(x + 66, 45)); f.dim(P(0, -44), P(x, -44), "*x*", off=-14); f.dim(P(-22, 0), P(-22, h), "40 cm", off=30); f.vec(P(336, h + 18), "B", color=FLD); T(f, P(336, 40), "falls", color=FLD, size=15)
    Ph = lambda t: -(.5 - .1 * t) * .4 * (2 + .5 * t); assert lenz(Ph(0), Ph(.01)) == 1 and lenz(Ph(2), Ph(2.01)) == -1


@fig
def disc(f):
    R = 92; grid(f, -96, -96, 96, 96, -1, 32); f.circle(P(0, 0), R, color="#bf6a3a", w=4); e = emfdir((1, 0), -1); assert e == (0, 1)     # clockwise: the top moves to the right, v x B points outwards, so the rim is +
    f.circle(P(0, 0), 13, color=INK, w=2.4); wire(f, P(0, 0), P(0, 128), P(-150, 128), P(-150, 104)); res(f, P(-150, 104), P(-150, 24), "*R*", 24); wire(f, P(-150, 24), P(-150, 0), P(-R, 0)); f.dot(P(0, 0)); f.dot(P(-R, 0)); f.arrow(P(-150, -0), P(-150, 22), color=CUR); f.arrow(P(-100, 128), P(-62, 128), color=CUR); T(f, P(-80, 144), "*I*", color=CUR)
    f.arrow(P(-22, 0), P(-66, 0), color=CUR); T(f, P(-112, 14), "+", bold=True); f.rope(P(13, 0), P(13, -128)); rect(f, -3, -160, 32, 32, FILL_ORANGE); f.arrow(P(48, -128), P(48, -168), color=VEL); f.vec(P(64, -152), "v", color=VEL)
    ps = [along(P(0, 0), t, 108) for t in range(66, 19, -4)]; f.path(ps, color=VEL, w=2.2); f.arrow(ps[-2], along(P(0, 0), 17, 108), color=VEL, w=2.2); T(f, along(P(0, 0), 42, 124), "*ω*", color=VEL); f.vec(P(112, -80), "B", color=FLD)


@fig
def enter(f):
    x0, x1, s = 0, 210, 100; grid(f, x0 + 6, -80, x1 - 6, 80, -1, 33)
    for x in (x0, x1): f.seg(P(x, -86), P(x, 86), color=GREY, dash="5 4", w=1.4)
    x = 38; q = [P(x - s, -s / 2), P(x, -s / 2), P(x, s / 2), P(x - s, s / 2)]; sg = lenz(-.3, -.4); assert sg == 1; loop(f, q, sg, heads=(.13, .375, .63, .88)); F = x3((0, 1, 0), (0, 0, -1)); assert F[0] == -1       # anticlockwise: up in the front side
    f.arrow(P(x, 0), P(x - 56, 0), color=FRC); f.vec(P(x - 48, 16), "F", color=FRC); velo(f, P(x + 14, 0), P(x + 62, 0)); f.dim(P(x - s - 16, -s / 2), P(x - s - 16, s / 2), "*s*", off=14); f.vec(P(x1 + 18, 70), "B", color=FLD)


@fig
def sweep(f):
    l = 100; grid(f, -l - 10, -10, l + 10, l + 10, -1, 30); f.seg(P(-l, 0), P(0, 0), color=GREY, dash="6 5"); f.path([P(-l, 0), P(-l, l), P(l, l), P(l, 0), P(0, 0)], color=INK, w=3.4); t = 180 - 62; O = P(0, 0); f.seg(O, along(O, t, 138), color="#546e7a", w=5); f.dot(O); T(f, P(0, -18), "O", bold=True); f.carc(O, 34, t, 180, color=INK); T(f, along(O, 150, 50), "*ωt*", halo=True); ps = [along(O, a, 126) for a in range(t - 4, t - 26, -2)]; f.path(ps, color=VEL, w=2.2); f.arrow(ps[-2], along(O, t - 29, 126), color=VEL, w=2.2); T(f, along(O, t - 20, 142), "*ω*", color=VEL); f.dim(P(-l, -34), P(0, -34), "*l*", off=-13); f.dim(P(0, -34), P(l, -34), "*l*", off=-13); f.dim(P(l + 24, 0), P(l + 24, l), "*l*", off=-13); f.vec(P(-l - 24, l + 4), "B", color=FLD); e = emfdir(unit(t - 90), -1); close(e[0], unit(t)[0], "outwards", 1e-9)


@fig
def slope(f):
    th = 28; I = Incline(f, P(0, 0), th, 260); f.carc(P(0, 0), 42, 0, th, color=INK); T(f, along(P(0, 0), th / 2, 58), "*θ*"); c = I.at(150, 9); f.ball(c, 9, fill=METAL)
    # x right, y up, z towards you. B up; velocity down the slope; current along z from v x B; force from current x B
    v = (-cos(d2r(th)), -sin(d2r(th)), 0); B = (0, 1, 0); e = x3(v, B); i = (0, 0, 1 if e[2] > 0 else -1); F = x3(i, B); assert F[0] > 0 and F[1] == 0 and F[0] * v[0] + F[1] * v[1] < 0
    f.arrow(c, add(c, (62, 0)), color=FRC); f.vec(add(c, (72, 4)), "F", color=FRC, size=17); f.arrow(c, add(c, (0, -62)), color=FRC); T(f, add(c, (22, -56)), "*mg*", color=FRC); s = add(c, mul(unit(th + 90), 24)); velo(f, s, along(s, th + 180, 52), off=(-6, 14))
    for x in (30, 90): f.arrow(P(x, 110), P(x, 160), color=FLD, w=2)
    f.vec(P(60, 150), "B", color=FLD)


@fig
def ring(f):
    a, b = 84, 20; ellipse(f, P(0, 0), a, b, 0, 360, w=4); f.arrow(P(a + 26, 14), P(a + 26, -38), color=VEL); f.vec(P(a + 42, -30), "v", color=VEL); f.arrow(P(-a - 40, -80), P(-a - 40, 90), color=GREY, w=1.4, head=8); T(f, P(-a - 40, 102), "*z*", color=GREY)
    for x0 in (-3, -2, -1, 0, 1, 2, 3): ps = [P(x0 * 22 / sqrt(1 + .0042 * y), y) for y in range(-78, 92, 5)]; f.path(ps, color="#81c784", w=1.7); f.arrow(ps[-2], ps[-1], color="#81c784", w=1.7, head=9)
    f.vec(P(66, 88), "B", color=FLD); ellipse(f, P(0, 0), a, b, 180, 360, w=4)


@fig
def tworods(f):
    l = 56; grid(f, -20, -70, 330, 70, -1, 36); f.path([P(0, l), P(150, l), P(150, l / 2), P(320, l / 2)], color=INK, w=2.4); f.path([P(0, -l), P(150, -l), P(150, -l / 2), P(320, -l / 2)], color=INK, w=2.4); rect(f, 66, -l - 10, 8, 2 * l + 20, METAL); rect(f, 206, -l / 2 - 10, 8, l + 20, METAL); T(f, P(70, -l - 26), "2"); T(f, P(210, -l / 2 - 26), "1"); velo(f, P(218, 0), P(280, 0)); f.dim(P(20, -l), P(20, l), "2*l*", off=18); f.dim(P(308, -l / 2), P(308, l / 2), "*l*", off=-13); f.vec(P(346, 62), "B", color=FLD); s = lenz(-1, -1.1); up = x3((0, s, 0), (0, 0, -1)); assert up[0] < 0; assert x3((0, -s, 0), (0, 0, -1))[0] > 0        # rod 1 is held back, rod 2 is pushed along


# ---------------------------------------------------------------- exercises
def coil(f, x0, R, hand, ax, top, w=84, turns=4, show=False):
    h = [(x + 0, y, z) for x, y, z in helix(x0, x0 + w, R, turns, hand, top)]; draw3(f, h, near="#5d4037", far="#bcaaa4", w=3)
    if show: coilmarks(f, h, ax, R)
    return h
def outer(f, h, names, top, d=58):
    a, b = pr(h[0]), pr(h[-1]); s = 1 if top else -1; A, B = P(a[0] - 14, a[1] + s * 6), P(b[0] + 14, b[1] + s * 6); y = a[1] + s * d; f.path([a, A, P(A[0], y), P(B[0], y), B, b], color=INK, w=2.2)
    for p, n, o in ((A, names[0], (-13, 0)), (B, names[1], (13, 0)), (P((A[0] + B[0]) / 2, y), names[2], (0, s * 15))): f.dot(p); T(f, add(p, o), n, bold=True)
def outside(h, ax, names):
    """Letters in the order in which the current runs through the outer wire."""
    return names[1] + names[2] + names[0] if through(h, ax) > 0 else names[0] + names[2] + names[1]


@fig
def ex1ab(f):
    R = 40; Y = 0; B = lambda xm, x: poleB(xm, False, x); f.seg(P(-60, 0), P(300, 0), color=GREY, dash="4 5", w=1.2); ax = lenz(B(230, 40), B(210, 40)); assert ax == -1; h = coil(f, 0, R, -1, ax, True); outer(f, h, "pqr", True); assert outside(h, ax, "pqr") == "qrp"
    mag(f, P(215, 0), 84, 13, 0); f.arrow(P(240, -32), P(186, -32), color=VEL); T(f, P(42, -66), "(a)")
    g = PhysFig("t"); X = 0; y = -235; sh = lambda q: P(q[0], q[1] + y)
    # lower row: shift by drawing into a helper figure
    class S:
        def __getattr__(s, n):
            m = getattr(f, n)
            def call(*a, **k): return m(*[sh(q) if isinstance(q, tuple) and len(q) == 2 else ([sh(p) for p in q] if isinstance(q, list) else q) for q in a], **k)
            return call
    s = S(); s.seg(P(-60, 0), P(480, 0), color=GREY, dash="4 5", w=1.2); a1 = lenz(B(210, 40), B(190, 40)); a2 = lenz(B(210, 380), B(190, 380)); assert (a1, a2) == (-1, 1)
    h1 = coil(s, 0, R, 1, a1, False); outer(s, h1, "pqr", False); assert outside(h1, a1, "pqr") == "prq"; h2 = coil(s, 330, R, 1, a2, False); outer(s, h2, "xyz", False); assert outside(h2, a2, "xyz") == "yzx"; mag(s, P(205, 0), 84, 13, 0); s.arrow(P(232, 34), P(178, 34), color=VEL); T(s, P(205, -66), "(b)")


def lettered(f, x, R, xnear):
    draw3(f, ringpts(x, R), w=3); T(f, add(pr((x, R, 0)), (0, 15)), "*y*"); T(f, add(pr((x, -R, 0)), (0, -16)), "*z*"); T(f, add(pr((x, 0, R if xnear else -R)), (-14 if xnear else 14, 12)), "*x*")
def letters(ax, xnear):
    """Order of x, y, z round the ring for a current whose own field points along ax."""
    up = x3((ax, 0, 0), (0, 0, 1 if xnear else -1))[1] > 0; return "zxy" if up else "yxz"


@fig
def ex1cd(f):
    R = 62; f.seg(P(-50, 0), P(210, 0), color=GREY, dash="5 5", w=1.2); f.seg(P(290, 0), P(530, 0), color=GREY, dash="5 5", w=1.2)
    draw3(f, ringpts(0, R), w=3); u = mark3(f, 0, R, -1, 1); mark3(f, 0, R, -1, -1); assert u == 1; ax = lenz(0, -1); assert ax == 1; lettered(f, 150, R, False); o = letters(ax, False); assert "yzx" in o * 2, o
    ax = lenz(-1, -1.3); lettered(f, 340, R, True); o = letters(ax, True); assert "zyx" in o * 2, o; draw3(f, ringpts(480, R), w=3); mark3(f, 480, R, -1, 1); mark3(f, 480, R, -1, -1)
    T(f, P(0, -84), "just switched on", size=15); T(f, P(480, -84), "current grows", size=15); T(f, P(75, -108), "(c)"); T(f, P(410, -108), "(d)")


@fig
def ex1ef(f):
    R = 34
    def core(x): f.fill([P(x - 26, -22), P(x + 116, -22), P(x + 116, 22), P(x - 26, 22)], color="#cfd8dc"); f.path([P(x - 26, -22), P(x + 116, -22), P(x + 116, 22), P(x - 26, 22), P(x - 26, -22)], color="#78909c", w=1.6)
    core(0); core(200); h = coil(f, 0, R, 1, 0, False); a, b = pr(h[0]), pr(h[-1]); y = -96; f.seg(a, P(a[0], y)); f.seg(b, P(b[0], y)); m = a[0] + 24; f.seg(P(a[0], y), P(m, y)); f.seg(P(m, y - 8), P(m, y + 8), w=5); f.seg(P(m + 8, y - 15), P(m + 8, y + 15), w=2.4); k = m + 32; f.seg(P(m + 8, y), P(k, y)); f.dot(P(k, y)); f.seg(P(k, y), P(k + 20, y + 14), w=2.6); f.seg(P(k + 24, y), P(b[0], y)); f.dot(P(k + 24, y))
    # the long line of the battery (+) is on the right: outside the current runs from the right end of the battery to the right lead, through the coil from right to left
    ax1 = -1 if through(h, 1) > 0 else 1; coilmarks(f, h, ax1, R); ax = lenz(ax1, 0); assert ax == ax1; h2 = coil(f, 200, R, 1, ax, False); outer(f, h2, "xyr", False, 62); assert outside(h2, ax, "xyr") == "xry"; T(f, P(140, -130), "(e)"); T(f, P(k + 10, y - 22), "just opened", size=14)
    X = 430; ellipse(f, P(X, 0), 74, 20, 0, 180, color="#90a4ae", w=2.2); f.seg(P(X, -84), P(X, 78), w=3, color=INK); f.arrow(P(X, 40), P(X, 74), color=CUR, w=3); ellipse(f, P(X, 0), 74, 20, 180, 360, w=3.2); f.seg(P(X, -10), P(X, 40), w=3); f.arrow(P(X, -70), P(X, -44), color=CUR, w=3); T(f, P(X + 14, 62), "*I* falls", color=CUR, anchor="start"); T(f, P(X, -130), "(f)")


@fig
def ex2(f):
    grid(f, -95, -95, 95, 95, -1, 34); irr = [P(*q) for q in ((-62, -34), (-10, -38), (18, -58), (50, -56), (52, 6), (30, 14), (14, 34), (-8, 8), (-34, 10), (-48, 44), (-66, 38), (-56, 4))]; per = sum(dist(a, b) for a, b in zip(irr, irr[1:] + irr[:1])); r = per / 2 / pi; f.poly(irr, fill="#eceff1"); f.circle(P(0, 0), r, color=INK, w=2.4, dash="3 6"); s = lenz(-abs(area2(irr)), -pi * r * r); assert s == 1
    for n, a in (("a", 270), ("d", 0), ("c", 90), ("b", 180)): T(f, along(P(0, 0), a, r + 13), n, bold=True, halo=True)
    f.arrow(P(-8, 14), P(-8, 48), color=VEL, w=2); f.arrow(P(-8, -44), P(-8, -66), color=VEL, w=2); X = 250; grid(f, X - 118, -95, X + 118, 95, 1, 34); R = 72; f.circle(P(X, 0), R, w=3, color=INK); q = 12; L = (2 * pi * R - 2 * pi * q) / 2; ps = [P(X + L / 2 + q * cos(d2r(t)), q * sin(d2r(t))) for t in range(-90, 91, 10)] + [P(X - L / 2 + q * cos(d2r(t)), q * sin(d2r(t))) for t in range(90, 271, 10)]; f.path(ps + [ps[0]], color=INK, w=2.4, dash="3 6")
    s = lenz(pi * R * R, 2 * q * L); assert s == 1
    for n, p in (("a′", (0, -26)), ("c′", (0, 26)), ("d′", (L / 2 + 26, 0)), ("b′", (-L / 2 - 28, 0))): T(f, P(X + p[0], p[1]), n, bold=True, halo=True)
    for d in (1, -1): f.arrow(P(X, d * 92), P(X, d * 60), color=VEL, w=2)
    T(f, P(0, -118), "(a)"); T(f, P(X, -118), "(b)")


# ---------------------------------------------------------------- tests
@fig
def test_ell(f):
    grid(f, -40, -36, 200, 150, -1, 37); A, C, D = P(0, 120), P(0, 0), P(160, 0); close(dist(A, C) / dist(C, D), 30 / 40, "arms"); f.path([A, C, D], color=INK, w=5)
    for p, n, o in ((A, "P", (-4, 16)), (C, "Q", (-15, -12)), (D, "S", (16, 0))): f.dot(p); T(f, add(p, o), n, bold=True, halo=True)
    T(f, P(-24, 60), "30 cm", size=15, halo=True, anchor="end"); T(f, P(80, -18), "40 cm", size=15, halo=True); f.vec(P(214, 140), "B", color=FLD)


@fig
def test_pulse(f):
    B = lambda t: .4 * t if t < 1 else .4 if t < 3 else .4 * (7 - t) / 4; G = Graph(f, P(0, 0), 350, 120, (0, 7.6), (0, .46)); G.axes("*t* in s", "*B* in T"); G.curve(B, 0, 7, n=700); close(B(3), .4, "flat"); close(B(7), 0, "end")
    for x in (1, 3, 7): G.xtick(x, str(x))
    G.vline(1, 0, .4); G.vline(3, 0, .4); G.hline(.4, 0, 1); G.ytick(.4, "0.40")


@fig
def test_detector(f):
    r = 62; d = 88; f.circle(P(0, 0), r, color=CUR, w=3.4); f.circle(P(d, 0), r, color=INK, w=3.4); way(f, [along(P(0, 0), t, r) for t in range(150, 211, 5)], .5); T(f, P(-26, 0), "T", bold=True); T(f, P(d + 26, 0), "R", bold=True); T(f, P(-r - 16, 12), "*I*", color=CUR); f.arrow(P(d + r + 14, 0), P(d + r + 64, 0), color=VEL)


@fig
def test_springs(f):
    h, x, w = 120, 150, 300; grid(f, 20, -26, w - 20, h + 26, -1, 36)
    for y in (0, h): f.seg(P(0, y), P(w, y))
    rect(f, -96, -6, 34, h + 12, "#eceff1"); rect(f, -90, h / 2 - 16, 22, 32, "#ffffff"); T(f, P(-79, h / 2), "X", bold=True); wire(f, P(0, h), P(-79, h), P(-79, h / 2 + 16)); wire(f, P(-79, h / 2 - 16), P(-79, 0), P(0, 0)); rodv(f, x, h); f.ground(P(w + 44, 40), P(w + 44, 80), side=1) if False else f.seg(P(w + 34, 36), P(w + 34, 84), w=5)
    f.spring(P(x + 5, h / 2 + 12), P(w + 34, h / 2 + 12)); f.spring(P(x + 5, h / 2 - 12), P(w + 34, h / 2 - 12)); f.arrow(P(x, -40), P(x + 60, -40), color=GREY, w=1.6, head=8); f.seg(P(x, -46), P(x, -34), color=GREY, w=1.6); T(f, P(x + 72, -40), "*x*"); f.vec(P(w - 6, h + 24), "B", color=FLD)


if __name__ == "__main__":
    for fn in FIGS: f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(len(FIGS), "figures")
