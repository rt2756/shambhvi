"""Figures for class 12 physics Ch 4, Moving Charges and Magnetism. x points right, y up, z out of the page (or, in the pictures in space, x towards you).
No direction is typed in: each force, field and torque comes from a cross product (x3), each field from the Biot-Savart sum over short straight pieces (BS),
each track from the force step by step. The dot or cross in a figure is the sign of the computed z component.
Colours: field green, velocity blue, force red, current orange."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *
from class12_physics_3 import cap, cell, res, key, earth, T16, rect, chg, METAL, wire, meter

OUT = out_dir(__file__, "class12/physics/4")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
pi, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
CUR, FLD, VEL, FRC = "#e65100", "#2e7d32", "#1565c0", "#c62828"
def term(f, p): f.circle(p, 4, color=INK, w=2)
def x3(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot3(a, b): return sum(x * y for x, y in zip(a, b))
def norm(a): return sqrt(dot3(a, a))
def uv(a): n = norm(a); return tuple(x / n for x in a)
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def sym(f, p, z, r=7, color=FLD, w=1.8):
    """Dot in a circle for a vector out of the page (z > 0), cross in a circle for one into it."""
    f.ball(p, r, fill="#ffffff", color=color)
    if z > 0: f.raw(lambda T: f'<circle cx="{T(p)[0]}" cy="{T(p)[1]}" r="{r * .36:.1f}" fill="{color}"/>')
    else:
        for a in (45, 135): f.seg(along(p, a, r * .95), along(p, a + 180, r * .95), color=color, w=w)
def grid(f, x0, y0, x1, y1, z, step=36, color="#81c784"):
    """Uniform field at right angles to the page: small crosses (z < 0) or dots."""
    nx, ny = int((x1 - x0) // step), int((y1 - y0) // step); ox, oy = (x1 - x0 - nx * step) / 2, (y1 - y0 - ny * step) / 2; f._track(P(x0, y0), P(x1, y1))
    for i in range(nx + 1):
        for j in range(ny + 1):
            p = P(x0 + ox + i * step, y0 + oy + j * step)
            if z < 0:
                for a in (45, 135): f.seg(along(p, a, 4), along(p, a + 180, 4), color=color, w=1.3)
            else: f.raw(lambda T, p=p: f'<circle cx="{T(p)[0]}" cy="{T(p)[1]}" r="2.4" fill="{color}"/>')
def BS(pts, p):
    """Field at p, in units of mu0 I / 4 pi, of a current that runs along the points pts (exact for each straight piece)."""
    B = (0., 0., 0.)
    for a, b in zip(pts, pts[1:]):
        r1, r2 = sub(p, a), sub(p, b); c = x3(r1, r2); d = norm(r1) * norm(r2) * (norm(r1) * norm(r2) + dot3(r1, r2))
        if norm(c) > 1e-12: k = (norm(r1) + norm(r2)) / d; B = tuple(u + k * v for u, v in zip(B, c))
    return B
def arc(c, r, a0, a1, n=200): return [(c[0] + r * cos(d2r(a0 + (a1 - a0) * i / n)), c[1] + r * sin(d2r(a0 + (a1 - a0) * i / n)), 0.) for i in range(n + 1)]
def flat(ps): return [P(q[0], q[1]) for q in ps]
def way(f, ps, at=.5, color=CUR, head=13, w=2.6):
    """Arrow head on a path of picture points, in the direction in which it is run through."""
    L = [0.]
    for a, b in zip(ps, ps[1:]): L.append(L[-1] + dist(a, b))
    s = at * L[-1]; i = next(i for i, l in enumerate(L) if l >= s - 1e-9 and i); t = dirto(ps[i - 1], ps[i]); q = along(ps[i - 1], t, s - L[i - 1]); f.arrow(along(q, t + 180, head * .7), along(q, t, head * .5), color=color, w=w, head=head)
def run(q, p, v, B, t, n=400, E=(0, 0)):
    """Track of a charge (mass 1) in the plane: field B along z, E in the plane. Midpoint steps."""
    h = t / n; out = [p]; F = lambda v: tuple(q * (e + c) for e, c in zip(E, x3((v[0], v[1], 0), (0, 0, B))[:2]))
    for _ in range(n): a = F(v); m = (v[0] + a[0] * h / 2, v[1] + a[1] * h / 2); a = F(m); p = P(p[0] + m[0] * h, p[1] + m[1] * h); v = (v[0] + a[0] * h, v[1] + a[1] * h); out.append(p)
    return out, v
def iso(x, y, z): return P(y - .55 * x, z - .42 * x)      # x towards you, y right, z up
def arr3(f, o, v, color, s=None, off=(0, 14), at=1., **kw):
    a, b = iso(*o), iso(*(i + j for i, j in zip(o, v))); f.arrow(a, b, color=color, **kw)
    if s: f.vec(add(add(mul(a, 1 - at), mul(b, at)), off), s, color=color)
def ax3(f, L=(120, 170, 130), names="xyz", o=(0, 0, 0)):
    for v, n, d in (((L[0], 0, 0), names[0], (-10, -8)), ((0, L[1], 0), names[1], (12, 0)), ((0, 0, L[2]), names[2], (0, 13))):
        b = iso(*(i + j for i, j in zip(o, v))); f.arrow(iso(*o), b, color=GREY, w=1.5, head=8); T16(f, add(b, d), f"*{n}*", color=GREY)
def ellipse(f, c, a, b, t0=0, t1=360, **kw): f.path([P(c[0] + a * cos(d2r(t0 + (t1 - t0) * i / 60)), c[1] + b * sin(d2r(t0 + (t1 - t0) * i / 60))) for i in range(61)], **{"color": INK, "w": 2, **kw})


# ---------------------------------------------------------------- the force
@fig
def oersted(f):
    for k, z in enumerate((1, -1)):
        c = P(230 * k, 0); f.circle(c, 66, color="#a5d6a7", w=1.6, dash="4 4"); sym(f, c, z, 12, CUR, 2.4)
        for a in range(0, 360, 45):
            r = unit(a); B = x3((0, 0, z), (*r, 0)); t = math.degrees(math.atan2(B[1], B[0])); m = along(c, a, 66); f.seg(along(m, t + 180, 17), m, color=GREY, w=4); f.arrow(m, along(m, t, 18), color=FLD, w=4, head=12)
        T16(f, P(c[0], -100), "current towards you" if z > 0 else "current away from you", color=CUR)


@fig
def force3d(f):
    th = 50; v = (120, 0, 0); B = (150 * cos(d2r(th)), 150 * sin(d2r(th)), 0); u = uv(x3(v, B)); assert u == (0, 0, 1); F = tuple(105 * i for i in u)
    f.fill([iso(0, -30, 0), iso(150, -30, 0), iso(150, 175, 0), iso(0, 175, 0)], color="#f1f8e9"); arr3(f, (0, 0, 0), v, VEL, "v", (-16, 0)); arr3(f, (0, 0, 0), B, FLD, "B", (18, -2)); arr3(f, (0, 0, 0), F, FRC, "F", (18, -6)); arr3(f, (0, 0, 0), tuple(-.8 * i for i in F), FRC, dash="6 4")
    f.path([iso(42 * cos(d2r(t)), 42 * sin(d2r(t)), 0) for t in range(0, th + 1, 2)], color=INK, w=1.6); T16(f, iso(62 * cos(d2r(th / 2)), 62 * sin(d2r(th / 2)), 0), "*θ*"); chg(f, P(0, 0), 1, r=11)
    T16(f, add(iso(*F), (32, -8)), "on a positive charge", color=FRC, anchor="start", size=15); T16(f, add(iso(0, 0, -84), (14, 6)), "on a negative charge", color=FRC, anchor="start", size=15)


@fig
def force_plane(f):
    for k, q in enumerate((1, -1)):
        x = 220 * k; grid(f, x - 85, -85, x + 85, 85, -1); F = tuple(q * i for i in x3((1, 0, 0), (0, 0, -1))); assert F[0] == 0 and F[1] == q
        f.arrow(P(x, 0), P(x + 66, 0), color=VEL); f.vec(P(x + 60, 20), "v", color=VEL); f.arrow(P(x, 0), P(x, 66 * F[1]), color=FRC); f.vec(P(x + 18, 56 * F[1]), "F", color=FRC); chg(f, P(x, 0), q, r=11)
    f.vec(P(110, 80), "B", color=FLD)


@fig
def hang(f):
    grid(f, -20, -70, 300, 80, -1); rect(f, 20, -6, 240, 12, METAL); F = x3((1, 0, 0), (0, 0, -1)); assert F == (0, 1, 0) or F[1] == 1
    f.arrow(P(32, 16), P(82, 16), color=CUR); T16(f, P(57, 32), "*I*", color=CUR); f.arrow(P(140, 0), P(140, 60), color=FRC); f.vec(P(158, 52), "F", color=FRC); f.arrow(P(140, 0), P(140, -60), color=FRC); T16(f, P(163, -52), "*mg*", color=FRC, halo=True); f.dim(P(20, -84), P(260, -84), "*l*", off=-14); f.vec(P(314, 60), "B", color=FLD)


@fig
def bent(f):
    pts = [P(0, 0), P(30, 60), P(80, 85), P(120, 40), P(165, 10), P(215, 40), P(250, 90)]; n = 12; S = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for j in range(n): t = j / n; S.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    S.append(pts[-1]); grid(f, -20, -30, 290, 130, -1); f.path(S, color=INK, w=3); way(f, S, .3); L = P(250, 90); tot = (0., 0.)
    for a, b in zip(S, S[1:]): d = x3((b[0] - a[0], b[1] - a[1], 0), (0, 0, -1)); tot = (tot[0] + d[0], tot[1] + d[1])
    w = x3((*L, 0), (0, 0, -1)); close(tot[0], w[0], "force on the bent wire", 1e-6); close(tot[1], w[1], "force on the bent wire", 1e-6); f.arrow(P(0, 0), L, color=CUR, w=1.8, dash="6 4"); m = P(125, 45); t = add(m, mul(uv((*tot, 0))[:2], 66)); f.arrow(m, t, color=FRC); f.vec(add(t, (-16, 6)), "F", color=FRC); f.vec(P(190, 54), "L", color=CUR); f.dot(P(0, 0)); f.dot(L); T16(f, P(-14, -8), "A", bold=True); T16(f, P(264, 98), "C", bold=True); f.vec(P(302, 60), "B", color=FLD)


@fig
def circle(f):
    r = 82; grid(f, -120, -120, 120, 120, -1, 40); f.circle(P(0, 0), r, color=VEL, w=2.4); f.dot(P(0, 0)); f.seg(P(0, 0), along(P(0, 0), 82, r), color=GREY, dash="5 4"); T16(f, along(P(0, 0), 64, 44), "*r*")
    for a in (270, 20, 145):
        p = along(P(0, 0), a, r); v = unit(a + 90); F = x3((*v, 0), (0, 0, -1)); close(F[0], -unit(a)[0], "towards the centre", 1e-9); close(F[1], -unit(a)[1], "towards the centre", 1e-9); f.arrow(p, add(p, mul(v, 52)), color=VEL); f.arrow(p, add(p, mul(F[:2], 40)), color=FRC); f.vec(add(add(p, mul(v, 52)), mul(unit(a), 16)), "v", color=VEL); f.vec(add(add(p, mul(F[:2], 40)), mul(v, 15)), "F", color=FRC); chg(f, p, 1, r=10)
    f.vec(P(140, 100), "B", color=FLD)


@fig
def helix(f):
    R, p, N = 48, 74, 3.6; pos = lambda ph: (p * ph / 360, R * cos(d2r(-ph)), R * sin(d2r(-ph)))      # x right (the field), y up, z towards you
    pr = lambda q: P(q[0] - .4 * q[2], q[1] - .15 * q[2]); a = pos(200); b = pos(200.01); v = sub(b, a); F = x3(v, (1, 0, 0)); assert dot3(F, (0, a[1], a[2])) < 0, "force must point to the axis"
    f.arrow(P(-60, 0), P(p * N + 60, 0), color=FLD, w=2); f.vec(P(p * N + 74, 0), "B", color=FLD); n = int(N * 60); Q = [pos(6 * i) for i in range(n + 1)]
    for q, s in zip(Q, Q[1:]): f.seg(pr(q), pr(s), color=VEL if q[2] >= 0 else "#90caf9", w=3 if q[2] >= 0 else 2)
    f.arrow(pr(Q[-4]), pr(Q[-1]), color=VEL, w=3, head=12); f.dim(pr(pos(360)), pr(pos(720)), "pitch", off=16); chg(f, pr(Q[0]), 1, r=10); f.seg(P(0, 0), pr(pos(0)), color=GREY, dash="4 3"); T16(f, P(-10, 22), "*r*")


@fig
def tracks(f):
    grid(f, 0, -110, 220, 110, -1); f.vec(P(236, 90), "B", color=FLD); s = P(-50, 0)
    for q, m, t, n in ((1, 130, 125, "1"), (0, 1, 215, "2"), (-1, 62, 122, "3")):
        ps = run(q, P(0, 0), (1, 0), -1 / m, t)[0]; f.path([s] + ps, color=VEL if q > 0 else INK if q == 0 else PURPLE, w=2.6); f.arrow(ps[-14], ps[-1], color=VEL if q > 0 else INK if q == 0 else PURPLE, w=2.6); T16(f, add(ps[-1], {"1": (16, 6), "2": (0, 16), "3": (-14, 0)}[n]), n, bold=True)
        if q: c = P(0, m * q); assert abs(dist(ps[-1], c) - m) < .5
    f.dot(s)


# ---------------------------------------------------------------- Biot-Savart
@fig
def biot(f):
    S = [P(150 * sin(t / 60 * 1.2) * .35, t) for t in range(-90, 91, 5)]; f.path(S, color=INK, w=4); way(f, S, .86); i = 18; o = S[i]; t = dirto(S[i - 1], S[i + 1]); q = along(o, t, 46); f.arrow(o, q, color=CUR, w=3.4); f.vec(add(q, (26, 4)), "l", color=CUR); T16(f, add(q, (12, 3)), "d", color=CUR); p = P(200, -30)
    f.arrow(o, p, color=INK, w=1.8); f.vec(add(mul(add(o, p), .5), (6, -18)), "r"); z = x3((*unit(t), 0), (*sub(p, o), 0))[2]; assert z < 0; sym(f, p, z, 9); f.vec(add(p, (34, 2)), "B", color=FLD); T16(f, add(p, (20, 1)), "d", color=FLD); T16(f, add(p, (0, -22)), "P", bold=True); a = dirto(o, p); f.carc(o, 24, a - 360 if a > 180 else a, t, color=INK); T16(f, along(o, (t + a - 360) / 2, 40), "*θ*"); T16(f, add(S[-1], (16, 0)), "*I*", color=CUR)


@fig
def loop_axis(f):
    R, x = 84, 190; p = P(x, 0); r = sqrt(R * R + x * x); ellipse(f, P(0, 0), 26, R, 90, 270, w=2.4); ellipse(f, P(0, 0), 26, R, -90, 90, w=3.2); f.arrow(P(-50, 0), P(330, 0), color=GREY, w=1.5, head=8); T16(f, P(338, 0), "*x*", color=GREY, anchor="start")
    for s, w in ((1, 1), (-1, -1)):      # element at the top: current towards you; at the bottom: away from you
        a = (0, s * R, 0); d = (0, 0, w); B = uv(x3(d, sub((x, 0, 0), a))); close(B[0], R / r, "cos", 1e-9); assert (B[1] > 0) == (s > 0); f.seg(P(0, s * R), p, color=INK if s > 0 else GREY, w=1.8, dash=None if s > 0 else "5 4"); t = add(p, mul(B[:2], 92)); f.arrow(p, t, color=FLD if s > 0 else "#a5d6a7", w=2.8 if s > 0 else 2.2)
        if s > 0: T16(f, add(t, (12, 10)), "d", color=FLD); f.vec(add(t, (26, 10)), "B", color=FLD); f.seg(t, P(t[0], 0), color=FLD, dash="4 3", w=1.6); f.arrow(p, P(t[0], 0), color=FLD, w=3.4); T16(f, P(t[0] + 6, -18), "d*B_x*".replace("*B_x*", "*B*_x"), color=FLD); f.carc(p, 30, 0, dirto(p, t), color=INK); T16(f, along(p, dirto(p, t) / 2, 45), "*θ*")
        sym(f, P(0, s * R), w, 8, CUR)
    f.seg(P(0, 0), P(0, R), color=GREY, w=1.6); T16(f, P(-12, 40), "*R*"); T16(f, P(84, 56), "*r*"); f.dim(P(0, -R - 22), P(x, -R - 22), "*x*", off=-14); f.dot(p); T16(f, add(p, (-6, -18)), "P", bold=True); f.dot(P(0, 0)); T16(f, P(-12, -14), "O", bold=True)


def ring(x, R, n=40): return [(x, R * cos(2 * pi * i / n), R * sin(2 * pi * i / n)) for i in range(n + 1)]
def sumB(rings, p):
    b = [BS(g, (*p, 0.)) for g in rings]; return sum(i[0] for i in b), sum(i[1] for i in b)
def lines(f, B, seeds, box, h=4., n=900, at=.0, back=True, color=FLD, w=1.8):
    x0, y0, x1, y1 = box
    for s in seeds:
        half = []
        for sg in (1, -1):
            p = s; out = [p]
            for k in range(n):
                u = B(p); m = math.hypot(*u); q = add(p, mul(u, sg * h / 2 / m)); u = B(q); m = math.hypot(*u); p = add(p, mul(u, sg * h / m)); out.append(p)
                if not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1) or (k > 8 and dist(p, s) < h * .8) or (k > 8 and abs(p[0] - s[0]) < h * .6 and abs(p[1]) > abs(s[1]) + 1): break
            half.append(out)
        ps = half[1][::-1] + half[0][1:]; f.path(ps, color=color, w=w); i = len(half[1]) + int(at / h); f.arrow(ps[i - 2], ps[i + 2], color=color, w=w, head=9)


@fig
def loop_lines(f):
    R = 60; g = [ring(0, R)[::-1]]; B = lambda p: sumB(g, p); s = B(P(0, 0))[0]
    if s < 0: g = [ring(0, R)]; s = -s
    close(s, 2 * pi / R, "field at the centre of the loop", 3e-3 * s); top = 1 if x3((0, 0, 1), (0, -1, 0))[0] > 0 else -1      # which way the current must flow at the top for a field to the right
    lines(f, B, [P(0, y) for y in (0, 17, -17, 31, -31, 42, -42)], (-170, -150, 170, 150)); sym(f, P(0, R), top, 9, CUR); sym(f, P(0, -R), -top, 9, CUR)


@fig
def semis(f):
    for k, up in enumerate((1, -1)):
        x = 260 * k; R = 52; A = arc((x, 0), R, 180, 0 if up > 0 else 360); w = [(x - 110, 0, 0)] + A + [(x + 110, 0, 0)]; z = BS(w, (x, 1e-9, 0))[2]; close(abs(z), pi / R, "half a loop", 1e-3 * pi / R); assert (z < 0) == (up > 0); f.path(flat(w), color=INK, w=3); way(f, flat(w), .1); way(f, flat(w), .35); sym(f, P(x, 0), z, 9); f.seg(P(x, 0), along(P(x, 0), 62 * up, R), color=GREY, dash="4 3", w=1.5); T16(f, P(x + 28, 20 * up), "*R*"); f.vec(P(x - 24, 0 + 14 * up), "B", color=FLD); T16(f, P(x, -78), "(a)" if up > 0 else "(b)"); T16(f, P(x - 98, 18 * up), "*I*", color=CUR)


@fig
def loop_graph(f):
    b = lambda x: (1 + x * x) ** -1.5; close(b(1), 2 ** -1.5, "at x = R"); g = Graph(f, P(0, 0), 340, 130, (-3.2, 3.2), (0, 1)); g.axes("*x*", "*B*"); g.curve(b, -3.2, 3.2, color=FLD, n=120)
    for s in (1, -1): g.vline(s, 0, b(1)); g.xtick(s, "*R*" if s > 0 else "−*R*")
    g.hline(b(1), 0, 1); T16(f, g.at(1.1, .42), "0.35 *B*_0", anchor="start"); T16(f, g.at(.16, 1.03), "*B*_0", anchor="start")


# ---------------------------------------------------------------- Ampere, solenoid
@fig
def ampere(f):
    C = [P(120 * cos(t) + 14 * cos(3 * t), 78 * sin(t) + 10 * sin(2 * t)) for t in (2 * pi * i / 120 for i in range(121))]; f.fill(C, color="#fff8e1"); f.path(C, color=PURPLE, w=2.6)
    for a in (.13, .63): way(f, C, a, color=PURPLE)
    assert sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(C, C[1:])) > 0
    for p, z, s in ((P(-50, 20), 1, "*I*_1"), (P(45, 25), 1, "*I*_2"), (P(0, -30), -1, "*I*_3"), (P(180, 30), 1, "*I*_4")): sym(f, p, z, 10, CUR); T16(f, add(p, (24, 0)), s, color=CUR)
    T16(f, P(-128, -58), "C", color=PURPLE, bold=True)


@fig
def wire_field(f):
    sym(f, P(0, 0), 1, 9, CUR); R0 = 26
    for r in (26, 52, 104): f.circle(P(0, 0), r, color=FLD, w=2)
    for r, L in ((26, 80), (52, 40), (104, 20)):
        a = 0 if r == 26 else 0; p = P(r, 0); B = x3((0, 0, 1), (r, 0, 0)); assert B[1] > 0; close(L * r, 26 * 80, "B goes with 1/r"); f.arrow(p, P(r, L), color=FLD, w=3)
    T16(f, P(12, -14), "*r*"); T16(f, P(62, -14), "2*r*"); T16(f, P(116, -14), "4*r*"); f.seg(P(9, 0), P(104, 0), color=GREY, w=1.4)


@fig
def thick(f):
    a = 60; f.ball(P(0, 0), a, fill="#ffe0b2"); f.circle(P(0, 0), 34, color=PURPLE, w=2.2, dash="6 4"); f.circle(P(0, 0), 96, color=PURPLE, w=2.2, dash="6 4")
    for x, y in ((0, 14), (-20, -8), (20, -8), (0, 46), (40, 24), (-40, 24), (44, -22), (-44, -22), (0, -46)): sym(f, P(x, y), 1, 5, CUR)
    T16(f, along(P(0, 0), 262, 24), "1", color=PURPLE, bold=True, halo=True); T16(f, along(P(0, 0), 140, 108), "2", color=PURPLE, bold=True); f.arrow(P(0, 0), along(P(0, 0), -62, a), color=INK, w=1.6, head=8); T16(f, along(P(0, 0), -48, 48), "*a*", halo=True)


@fig
def thick_graph(f):
    b = lambda r: r if r <= 1 else 1 / r; I = lambda r: min(r * r, 1); assert all(abs(b(r) - I(r) / r) < 1e-12 for r in (.3, .8, 1.5, 3)); g = Graph(f, P(0, 0), 280, 120, (0, 4), (0, 1.1)); g.axes("*r*", "*B*"); g.curve(b, 0, 4, color=FLD, n=200); g.vline(1, 0, 1); g.xtick(1, "*a*"); T16(f, g.at(.35, .62), "∝ *r*", anchor="end"); T16(f, g.at(2.2, .66), "∝ 1/*r*", anchor="start"); g.hline(1, 0, 1); g.ytick(1, "μ_0*I*/2π*a*")


@fig
def sol_lines(f):
    R = 34; xs = [-90 + 20 * i for i in range(10)]; g = [ring(x, R, 16) for x in xs]
    if sumB(g, P(0, 0))[0] < 0: g = [h[::-1] for h in g]
    B = lambda p: sumB(g, p); i, o = B(P(0, 0))[0], B(P(0, 2.2 * R))[0]; assert i > 0 > o and abs(o) < .12 * i; lines(f, B, [P(0, y) for y in (0, 11, -11, 22, -22)], (-215, -140, 215, 140), h=5); top = 1 if x3((0, 0, 1), (0, -1, 0))[0] > 0 else -1
    for x in xs: sym(f, P(x, R), top, 7, CUR); sym(f, P(x, -R), -top, 7, CUR)


@fig
def sol_loop(f):
    L, R = 330, 40; top = 1 if x3((0, 0, 1), (0, -1, 0))[0] > 0 else -1
    for i in range(17): x = 10 + 19.4 * i; sym(f, P(x, R), top, 7, CUR); sym(f, P(x, -R), -top, 7, CUR)
    for y in (-22, -4): f.arrow(P(8, y), P(L - 4, y), color=FLD, w=2)
    f.vec(P(L + 12, -10), "B", color=FLD); a, b, c, d = P(100, 14), P(220, 14), P(220, 86), P(100, 86); assert x3((1, 0, 0), (0, 1, 0))[2] == top      # a-b-c-d runs anticlockwise, so currents towards you count as positive
    f.path([a, b, c, d, a], color=PURPLE, w=2.4, dash="7 4"); way(f, [a, b], .5, color=PURPLE)
    for p, s, o in ((a, "a", (-10, -2)), (b, "b", (10, -2)), (c, "c", (10, 4)), (d, "d", (-10, 4))): T16(f, add(p, o), s, color=PURPLE, bold=True)
    f.dim(P(100, 100), P(220, 100), "*h*", off=13)


# ---------------------------------------------------------------- parallel currents, torque
@fig
def parallel(f):
    for k, s in enumerate((1, -1)):
        x = 270 * k; d = 110; a, b = P(x, 0), P(x + d, 0); Ba = x3((0, 0, 1), (d, 0, 0)); Bb = x3((0, 0, s), (-d, 0, 0)); Fb = x3((0, 0, s), uv(Ba)); Fa = x3((0, 0, 1), uv(Bb)); assert abs(Fa[0] + Fb[0]) < 1e-12 and (Fb[0] < 0) == (s > 0)
        for p, F, B, m, n in ((a, Fa, Ba, 1, "a"), (b, Fb, Ba, s, "b")): f.arrow(p, P(p[0] + 44 * F[0], 0), color=FRC); sym(f, p, m, 10, CUR, 2.2); T16(f, add(p, (-14 if n == "a" and s > 0 or n == "a" else 14, -20)), n, bold=True)
        f.arrow(b, P(b[0], 58), color=FLD, w=2.4); f.vec(P(b[0] + 20, 52), "B_a", color=FLD); assert Ba[1] > 0; T16(f, P(x + d / 2, -44), "same direction: attract" if s > 0 else "opposite: repel", size=15)
        T16(f, P(x + d / 2 + (0 if s > 0 else 0), 18 if s > 0 else 18), "*F*" if s > 0 else "", color=FRC)
        if s < 0: T16(f, P(a[0] - 40, 16), "*F*", color=FRC); T16(f, P(b[0] + 42, 16), "*F*", color=FRC)


@fig
def torque_flat(f):
    a, b = 150, 90; c = [P(0, 0), P(0, b), P(a, b), P(a, 0)]; B = (1, 0, 0); f.path(c + c[:1], color=INK, w=3)      # A bottom left, B top left, C top right, D bottom right; current A-B-C-D (clockwise)
    for y in (-30, 45, 120): f.arrow(P(-60, y), P(a + 60, y), color="#81c784", w=1.8)
    for p, q in zip(c, c[1:] + c[:1]):
        F = x3((*sub(q, p), 0), B); m = mul(add(p, q), .5); f.arrow(along(m, dirto(p, q) + 180, 16), along(m, dirto(p, q), 16), color=CUR, w=2.6)
        if abs(F[2]) > 1: assert (F[2] < 0) == (p[0] == 0); sym(f, add(m, (-20 if p[0] == 0 else 20, 18)), F[2], 9, FRC); f.vec(add(m, (-46 if p[0] == 0 else 46, 18)), "F_1" if p[0] == 0 else "F_2", color=FRC)
    n = x3((*sub(c[1], c[0]), 0), (*sub(c[2], c[1]), 0)); assert n[2] < 0
    for p, s, o in zip(c, "ABCD", ((-12, -12), (-12, 12), (12, 12), (12, -12))): T16(f, add(p, o), s, bold=True)
    f.dim(P(0, -48), P(a, -48), "*a*", off=-14); f.dim(P(a + 78, 0), P(a + 78, b), "*b*", off=-14); f.vec(P(a + 76, 122), "B", color=FLD); f.seg(P(a / 2, -20), P(a / 2, b + 24), color=GREY, dash="8 4", w=1.6); T16(f, P(a / 2, b + 38), "axis", color=GREY, size=15)


@fig
def torque_side(f):
    th = 50; h = 78; m = unit(th); u = (m[1], -m[0]); lo, hi = mul(u, h), mul(u, -h)      # loop seen along its axis; u lies in the plane of the loop
    for y in (-78, 0, 78): f.arrow(P(-130, y), P(150, y), color="#81c784", w=1.8)
    zhi = 1 if x3((*mul(u, -1), 0), (0, 0, 1))[0] * 0 + 1 else 0; best = None
    for zh in (1, -1):      # current at the upper end towards you (1) or away (-1): the one whose moment (right-hand rule) is m
        area = x3((*hi, 0), (0, 0, zh)); 
        if dot3(area, (*m, 0)) > 0: best = zh
    Fh, Fl = x3((0, 0, best), (1, 0, 0)), x3((0, 0, -best), (1, 0, 0)); f.seg(lo, hi, w=4); tq = x3((*hi, 0), Fh)[2] + x3((*lo, 0), Fl)[2]; assert tq * x3((*m, 0), (1, 0, 0))[2] > 0; close(abs(tq), 2 * h * sin(d2r(th)), "arm", 1e-9)
    for p, F, z, n in ((hi, Fh, best, "F_1"), (lo, Fl, -best, "F_2")): f.arrow(p, add(p, mul(F[:2], 62)), color=FRC); f.vec(add(add(p, mul(F[:2], 62)), (18, 0)), n, color=FRC); sym(f, p, z, 9, CUR, 2.2)
    f.arrow(P(0, 0), mul(m, 72), color=PURPLE); f.vec(add(mul(m, 72), (14, 12)), "M", color=PURPLE); f.carc(P(0, 0), 28, 0, th, color=INK); T16(f, along(P(0, 0), th / 2, 44), "*θ*"); f.vec(P(164, 0), "B", color=FLD); f.dot(P(0, 0)); f.dim(add(P(0, 0), mul(u, 0)), hi, "½*a*", off=16)


@fig
def faces(f):
    for k, w in enumerate((1, -1)):
        c = P(190 * k, 0); C = flat(arc(c, 54, 0, 360 * w)); f.path(C, color=INK, w=3); way(f, C, .12); way(f, C, .62); z = BS([(p[0], p[1], 0) for p in C], (c[0], c[1], 0))[2]; assert (z > 0) == (w > 0); sym(f, P(c[0], -14), z, 9); T16(f, P(c[0], 16), "N" if z > 0 else "S", bold=True, size=22, color=RED if z > 0 else BLUE); T16(f, P(c[0], -78), "field out of this face" if z > 0 else "field into this face", size=15)


# ---------------------------------------------------------------- galvanometer
@fig
def mcg(f):
    r, R = 46, 66
    for s, n in ((-1, "N"), (1, "S")):
        A = [along(P(0, 0), (180 if s < 0 else 0) + t, R) for t in range(-52, 53, 4)]; x = 130 * s; f.fill(A + [P(x, 66 if s > 0 else -66), P(x, -66 if s > 0 else 66)], color=FILL_RED if s < 0 else FILL_BLUE); f.path(A, color=INK, w=2); T16(f, P(102 * s, 0), n, bold=True, size=20)
    f.ball(P(0, 0), r, fill="#cfd8dc"); T16(f, P(0, -30), "iron", size=14)
    for t in (-40, -20, 0, 20, 40): f.arrow(along(P(0, 0), 180 + t, R), along(P(0, 0), 180 + t, r), color=FLD, w=1.8, head=8); f.arrow(along(P(0, 0), t, r), along(P(0, 0), t, R), color=FLD, w=1.8, head=8)
    ph = 28; a, b = along(P(0, 0), ph, 56), along(P(0, 0), ph + 180, 56); f.seg(a, b, w=3); tq = 0
    for p, z in ((a, 1), (b, -1)):      # the field runs along the coil on both sides
        F = x3((0, 0, z), (*unit(ph), 0)); q = add(p, mul(F[:2], 46)); f.arrow(p, q, color=FRC); sym(f, p, z, 8, CUR); tq += x3((*p, 0), F)[2]
    close(tq, 112, "full arm at any angle", 1e-9); f.vec(add(add(a, mul(unit(ph + 90), 46)), (16, 4)), "F", color=FRC); f.vec(add(add(b, mul(unit(ph - 90), 46)), (-16, -4)), "F", color=FRC)


@fig
def convert(f):
    x, y, r = 0, 0, 16; term(f, P(-40, 0)); term(f, P(200, 0)); f.seg(P(-36, 0), P(20, 0)); f.seg(P(140, 0), P(196, 0)); meter(f, P(20, 0), P(140, 0), "G"); wire(f, P(20, 0), P(20, -56)); wire(f, P(140, 0), P(140, -56)); res(f, P(20, -56), P(140, -56)); T16(f, P(80, -78), "*r*_s"); f.dot(P(20, 0)); f.dot(P(140, 0)); T16(f, P(80, 28), "*R*_G"); f.arrow(P(-24, 12), P(6, 12), color=CUR, w=2.2, head=9); T16(f, P(-10, 26), "*I*", color=CUR); f.arrow(P(28, 12), P(56, 12), color=CUR, w=2.2, head=9); T16(f, P(40, 26), "*I*_g", color=CUR); T16(f, P(80, -108), "ammeter: shunt in parallel", size=15)
    o = 270; term(f, P(o, 0)); meter(f, P(o + 4, 0), P(o + 80, 0), "G"); res(f, P(o + 80, 0), P(o + 196, 0)); term(f, P(o + 200, 0)); T16(f, P(o + 42, 28), "*R*_G"); T16(f, P(o + 138, 24), "*R*"); f.dim(P(o, -40), P(o + 200, -40), "*V*", off=-15); T16(f, P(o + 100, -108), "voltmeter: large *R* in series", size=15)


@fig
def amm_circuit(f):
    wire(f, P(0, 0), P(0, 80), P(20, 80)); res(f, P(20, 80), P(110, 80)); meter(f, P(110, 80), P(180, 80), "A"); wire(f, P(180, 80), P(180, 0)); cell(f, P(180, 0), P(0, 0)); T16(f, P(65, 104), "3.00 Ω"); T16(f, P(90, -30), "3.00 V")
    for R, I in ((60, .048), (60 * .02 / 60.02, .99), (0, 1.0)): close(3 / (3 + R), I, "ammeter", .005)


@fig
def ranges(f):
    y = 0; term(f, P(0, -70)); wire(f, P(0, -66), P(0, 0)); meter(f, P(0, 0), P(70, 0), "G"); x = 70
    for i, (s, v) in enumerate((("*R*_1", "2 V"), ("*R*_2", "20 V"), ("*R*_3", "200 V"))): res(f, P(x, 0), P(x + 80, 0)); T16(f, P(x + 40, 22), s); f.dot(P(x + 80, 0)); wire(f, P(x + 80, 0), P(x + 80, -66)); term(f, P(x + 80, -70)); T16(f, P(x + 80, -90), v); x += 80


@fig
def ranges_a(f):
    term(f, P(0, -70)); wire(f, P(0, -66), P(0, 0)); meter(f, P(0, 0), P(80, 0), "G"); x = 80; wire(f, P(0, 0), P(0, 60)); f.dot(P(0, 0))
    for s in ("*S*_1", "*S*_2"): res(f, P(x, 0), P(x + 80, 0)); T16(f, P(x + 40, 22), s); x += 80
    wire(f, P(x, 0), P(x + 60, 0), P(x + 60, 60)); res(f, P(x + 60, 60), P(0, 60)); T16(f, P(x / 2 + 30, 82), "*S*_3")
    for p, s in ((80, "10 mA"), (160, "100 mA"), (x + 60, "1 A")): f.dot(P(p, 0)); wire(f, P(p, 0), P(p, -66)); term(f, P(p, -70)); T16(f, P(p, -90), s)


# ---------------------------------------------------------------- practice
@fig
def half_bent(f):
    ax3(f, (120, 130, 130)); R = 78
    A = [(R * cos(d2r(t)), R * sin(d2r(t)), 0) for t in range(90, 271, 4)]; A2 = [(R * cos(d2r(t)), R * sin(d2r(t)), 0) for t in range(-90, 91, 4)]; f.path([iso(*p) for p in A2], color=GREY, w=1.8, dash="5 4"); f.path([iso(*p) for p in A], color=INK, w=3); H = [(0, p[1], p[0]) for p in A2]; f.path([iso(*p) for p in H], color=INK, w=3); way(f, [iso(*p) for p in H], .3); way(f, [iso(*p) for p in A], .6)


@fig
def crossed(f):
    ax3(f, (130, 150, 145)); a = (0, 0, 90); B = x3((1, 0, 0), a); assert B[1] < 0 and B[0] == B[2] == 0; assert norm(x3((0, 1, 0), B)) == 0
    f.seg(iso(110, 0, 0), iso(-90, 0, 0), color=INK, w=4); f.arrow(iso(95, 0, 0), iso(125, 0, 0), color=CUR, w=3); T16(f, add(iso(112, 0, 0), (22, -4)), "*I*_1", color=CUR); f.seg(iso(0, -100, 90), iso(0, 130, 90), color=INK, w=4); f.arrow(iso(0, 90, 90), iso(0, 135, 90), color=CUR, w=3); T16(f, add(iso(0, 135, 90), (16, 2)), "*I*_2", color=CUR); f.seg(iso(0, 0, 0), iso(0, 0, 90), color=GREY, dash="4 3"); T16(f, P(14, 46), "*d*"); f.dot(iso(0, 0, 0)); f.dot(iso(0, 0, 90)); T16(f, P(20, -14), "O_1"); T16(f, P(-20, 106), "O_2")


@fig
def quarters(f):
    R = 100; ax3(f, (145, 145, 140)); q = [(R * cos(d2r(t)), R * sin(d2r(t)), 0) for t in range(0, 91, 3)] + [(0, R * cos(d2r(t)), R * sin(d2r(t))) for t in range(3, 91, 3)] + [(R * sin(d2r(t)), 0, R * cos(d2r(t))) for t in range(3, 91, 3)]
    B = BS(q, (0, 0, 0)); assert max(B) - min(B) < 1e-9; close(B[0], pi / 2 / R, "a quarter of a loop", 1e-3 * pi / R); p = [iso(*a) for a in q]; f.path(p, color=INK, w=3)
    for a in (.17, .5, .83): way(f, p, a)
    f.dot(P(0, 0)); T16(f, P(16, 14), "O"); 


@fig
def floating(f):
    f.ground(P(-30, -14), P(260, -14)); rect(f, -20, -12, 270, 8, METAL); rect(f, 30, 66, 170, 8, METAL); T16(f, P(18, 70), "P", bold=True); T16(f, P(212, 70), "Q", bold=True); f.arrow(P(95, 82), P(140, 82), color=CUR); f.arrow(P(140, 8), P(95, 8), color=CUR); f.dim(P(226, -4), P(226, 66), "*h*", off=-13); F = x3((1, 0, 0), x3((-1, 0, 0), (0, 1, 0))); assert F[1] > 0
    for x in (30, 200): f.seg(P(x, -4), P(x, 66), color=GREY, dash="4 4", w=1.4)


@fig
def balance(f):
    f.seg(P(-110, 120), P(110, 120), w=5); f.poly([P(0, 118), P(-10, 96), P(10, 96)], fill=METAL); f.seg(P(-100, 120), P(-100, 60), w=1.6); f.poly([P(-122, 34), P(-78, 34), P(-86, 60), P(-114, 60)], fill=FILL_ORANGE); T16(f, P(-100, 18), "500 g"); f.seg(P(100, 120), P(100, 80), w=1.6); grid(f, 58, -52, 142, -10, -1, 16)
    c = [P(76, 80), P(124, 80), P(124, -30), P(76, -30)]; f.path(c + c[:1], color=INK, w=2.6); F = x3((-1, 0, 0), (0, 0, -1)); assert F[1] < 0; way(f, [c[0], c[1]], .5); way(f, [c[1], c[2]], .4); way(f, [c[3], c[0]], .6); f.arrow(P(100, -30), P(100, -74), color=FRC); f.vec(P(118, -68), "F", color=FRC)
    for p, s, o in zip(c, "ABCD", ((-12, 4), (12, 4), (12, -2), (-12, -2))): T16(f, add(p, o), s, bold=True)


@fig
def rods(f):
    f.seg(P(0, 0), P(200, 0), w=6); f.seg(P(0, 90), P(200, 90), w=3); f.seg(P(0, 0), P(0, 90), color=GREY, w=3); f.seg(P(200, 0), P(200, 90), color=GREY, w=3); f.dim(P(0, -22), P(200, -22), "*l*", off=-13); f.dim(P(222, 0), P(222, 90), "*d*", off=-13); T16(f, P(130, 16), "*R*"); T16(f, P(100, 106), "2*R*"); wire(f, P(0, 45), P(-34, 45)); wire(f, P(200, 45), P(212, 45)); term(f, P(-38, 45)); term(f, P(216, 45)); T16(f, P(-50, 62), "*V*_0"); 
    for y, L in ((0, 60), (90, 30)): f.arrow(P(40, y + 12 if y == 0 else y - 12), P(40 + L, y + 12 if y == 0 else y - 12), color=CUR, w=2.2, head=9)
    o = P(370, 45); th = 45; u = unit(0); a, b = P(o[0], 0), P(o[0], 90); B = unit(135)      # side view: the plane of the loop is vertical here
    f.seg(a, b, w=3); f.dot(o)
    for t in (-40, 5, 50): f.arrow(P(o[0] + 48 , 0 + t - 8), P(o[0] - 52, 100 + t - 8), color="#81c784", w=1.6, head=8)
    for p, L, r, n in ((a, 60, 6, "F_1"), (b, 30, 4, "F_2")):
        F = uv(x3((0, 0, -1), (*B, 0))); f.arrow(p, add(p, mul(F[:2], L)), color=FRC); f.ball(p, r, fill=METAL); f.vec(add(add(p, mul(F[:2], L)), (14, 8)), n, color=FRC); assert abs(abs(F[0]) - abs(F[1])) < 1e-9
    f.vec(P(o[0] - 62, 146), "B", color=FLD); T16(f, P(o[0], -44), "seen along the wires", size=15)


@fig
def orbits(f):
    R = 70; th = 100; p = unit(th); f.arrow(P(-120, 0), P(130, 0), color=GREY, w=1.5, head=8); T16(f, P(140, 0), "*y*", color=GREY); f.arrow(P(0, -120), P(0, 220), color=GREY, w=1.5, head=8); T16(f, P(-12, 222), "*z*", color=GREY)      # x towards the reader: the field comes out of the page
    cs = []
    for q, o in ((-1, P(0, 0)), (1, P(0, 1.5 * R))): F = tuple(q * i for i in x3((*p, 0), (0, 0, 1))); c = add(o, mul(F[:2], R)); cs.append(c); f.circle(c, R, color=PURPLE if q < 0 else VEL, w=2.4); f.arrow(o, add(o, mul(p, 44)), color=PURPLE if q < 0 else VEL); f.seg(o, c, color=GREY, dash="4 3", w=1.4); f.dot(c); chg(f, o, q, r=9)
    close(dist(*cs) ** 2, R * R * (6.25 - 6 * cos(d2r(th))), "distance of the centres", 1e-6); assert dist(*cs) > 2 * R; sym(f, P(118, 200), 1, 8); f.vec(P(138, 200), "B", color=FLD)


@fig
def axis_path(f):
    ellipse(f, P(0, 0), 16, 46, 90, 270, w=2.2); f.arrow(P(-150, 0), P(150, 0), color=PURPLE, w=2.4); ellipse(f, P(0, 0), 16, 46, -90, 90, w=3); C = [P(150 * cos(d2r(t)), 150 * sin(d2r(t))) for t in range(0, 181, 4)]; f.path(C, color=PURPLE, w=2, dash="7 5"); way(f, C, .5, color=PURPLE); T16(f, P(-152, -16), "−*L*"); T16(f, P(152, -16), "+*L*"); T16(f, P(166, 2), "*z*", anchor="start")


@fig
def pentagon(f):
    R = 80; A = [along(P(0, 0), 90 - 72 * i, R) for i in range(5)]; f.path(A + A[:1], color=GREY, w=1.5); tot = (0., 0., 0.)
    for a, n in zip(A, "ABCDE"): sym(f, a, 1, 9, CUR); T16(f, add(a, mul(unit(dirto(P(0, 0), a)), 20)), n, bold=True); b = x3((0, 0, 1), (-a[0], -a[1], 0)); tot = tuple(i + j / R / R for i, j in zip(tot, b)); 
    assert norm(tot) < 1e-12; b = x3((0, 0, 1), (0, -1, 0)); assert b[0] > 0; f.dot(P(0, 0)); T16(f, P(12, -14), "O", bold=True); f.seg(P(0, 0), P(0, R - 9), color=GREY, w=1.5); T16(f, P(10, 40), "*R*")


# ---------------------------------------------------------------- going further
@fig
def finite(f):
    a, b, d = -60., 100., 80.; f.seg(P(0, a), P(0, b), w=4); way(f, [P(0, a), P(0, b)], .82); T16(f, P(-14, 72), "*I*", color=CUR); p = P(d, 0); z = BS([(0, a, 0), (0, b, 0)], (d, 0, 0))[2]; close(z, -(sin(math.atan(b / d)) + sin(math.atan(-a / d))) / d, "finite wire", 1e-9)
    f.seg(P(0, 0), p, color=GREY, dash="5 4"); f.seg(p, P(0, a), color=GREY, w=1.5); f.seg(p, P(0, b), color=GREY, w=1.5); f.carc(p, 34, 180 - math.degrees(math.atan(b / d)), 180, color=INK); f.carc(p, 26, 180, 180 + math.degrees(math.atan(-a / d)), color=INK); T16(f, along(p, 155, 48), "*φ*_1", halo=True); T16(f, along(p, 199, 44), "*φ*_2", halo=True); T16(f, P(12, 10), "*d*"); sym(f, p, z, 9); T16(f, add(p, (20, 0)), "P", bold=True)


@fig
def strip(f):
    d, m = 110, 220; f.fill([P(0, -30), P(d, -30), P(d, 120), P(0, 120)], color="#f1f8e9"); grid(f, 0, -30, d, 120, -1, 30); al = math.asin(d / m); ps, v = run(1, P(0, 0), (1, 0), -1 / m, m * al); close(ps[-1][0], d, "leaves at the edge", .05); close(math.degrees(math.atan2(v[1], v[0])), 30, "30 degrees", .02)
    f.path([P(-60, 0)] + ps, color=VEL); e = ps[-1]; f.arrow(e, along(e, 30, 60), color=VEL); f.seg(e, P(d + 70, e[1]), color=GREY, dash="4 3"); f.carc(e, 34, 0, 30, color=INK); T16(f, along(e, 14, 50), "*α*"); chg(f, P(-60, 0), 1, r=9); f.arrow(P(-50, 0), P(-14, 0), color=VEL); f.dim(P(0, -44), P(d, -44), "*d*", off=-13); f.seg(P(0, -30), P(0, 120), color=GREY); f.seg(P(d, -30), P(d, 120), color=GREY); f.vec(P(d + 16, 108), "B", color=FLD)


@fig
def selector(f):
    rect(f, 0, 42, 150, 10, FILL_RED); rect(f, 0, -52, 150, 10, FILL_BLUE); grid(f, 4, -34, 146, 34, -1, 28); T16(f, P(75, 66), "+ + + +", color=RED); T16(f, P(75, -68), "− − − −", color=BLUE); Fb = x3((1, 0, 0), (0, 0, -1)); assert Fb[1] > 0
    f.arrow(P(-50, 0), P(196, 0), color=VEL, w=2.2); f.arrow(P(75, 0), P(75, 34), color=FRC); f.arrow(P(75, 0), P(75, -34), color=FRC); T16(f, P(82, 22), "*qvB*", color=FRC, anchor="start", halo=True, size=15); T16(f, P(82, -22), "*qE*", color=FRC, anchor="start", halo=True, size=15); chg(f, P(75, 0), 1, r=9); f.seg(P(200, 8), P(200, 200), w=4); f.seg(P(200, -8), P(200, -60), w=4); grid(f, 210, -50, 350, 200, -1, 36)
    for r, n, c in ((74.7, "^6Li", VEL), (87.15, "^7Li", PURPLE)): ps, v = run(1, P(200, 0), (1, 0), -1 / r, pi * r); close(ps[-1][1], 2 * r, "half a circle", .1); f.path(ps, color=c); T16(f, P(190, 2 * r), n, anchor="end", color=c)


@fig
def arcs(f):
    r1, r2 = 45, 90; w = arc((0, 0), r1, 30, 150) + arc((0, 0), r2, 150, 390); p = flat(w + w[:1]); f.path(p, color=INK, w=3); way(f, p, .09); way(f, p, .5); way(f, p, .75); z = BS(w + w[:1], (0, 0, 0))[2]; close(z, 2 * pi / 3 / r1 + 4 * pi / 3 / r2, "two arcs", 1e-4 * z); sym(f, P(0, 0), z, 9); T16(f, P(16, -14), "O", bold=True)
    f.seg(P(0, 0), along(P(0, 0), 60, r1), color=GREY, dash="4 3", w=1.4); T16(f, along(P(0, 0), 84, 26), "*r*_1"); f.seg(P(0, 0), along(P(0, 0), 250, r2), color=GREY, dash="4 3", w=1.4); T16(f, along(P(0, 0), 238, 56), "*r*_2"); f.dot(along(P(0, 0), 30, r1)); f.dot(along(P(0, 0), 150, r1)); T16(f, along(P(0, 0), 90, r1 + 18), "120°"); T16(f, along(P(0, 0), 290, r2 + 20), "240°")


@fig
def hole(f):
    R, a, d = 90, 30, 45; f.ball(P(0, 0), R, fill="#ffe0b2"); f.ball(P(d, 0), a, fill="#ffffff"); full = lambda p: (-p[1], p[0]); 
    def B(p): u = full(p); q = (p[0] - d, p[1]); r2 = max(q[0] ** 2 + q[1] ** 2, a * a); return (u[0] + q[1] * a * a / r2, u[1] - q[0] * a * a / r2)
    for q in ((d, 0), (d + 11, 12), (d - 13, 7)): b = B(q); close(b[0], 0, "field in the hole", 1e-9); close(b[1], d, "field in the hole", 1e-9)
    assert abs(B((-15, 0))[1]) < 1e-9 and R / 15 == 6 and a / 15 == 2      # 1 cm = 15
    for x in (d - 14, d, d + 14): f.arrow(P(x, -20), P(x, 20), color=FLD, w=2, head=9)
    for t in (100, 130, 160, 200, 230, 260): sym(f, along(P(0, 0), t, 64), 1, 5, CUR)
    f.dot(P(0, 0)); T16(f, P(2, -16), "O", bold=True); f.dot(P(-15, 0), color=RED); T16(f, P(-26, 12), "N", bold=True, color=RED); f.dim(P(0, -R - 16), P(d, -R - 16), "3 cm", off=-14)
    for x in (0, d): f.seg(P(x, 0 if x == 0 else -a), P(x, -R - 20), color=GREY, dash="3 3", w=1.2)


@fig
def loop_wire(f):
    f.seg(P(0, -20), P(0, 150), w=4); way(f, [P(0, -20), P(0, 150)], .9); T16(f, P(-30, 128), "20 A", color=CUR); c = [P(40, 0), P(40, 130), P(120, 130), P(120, 0)]; f.path(c + c[:1], color=INK, w=3); T16(f, P(80, 65), "5 A", color=CUR); F = []
    for a, b in ((c[0], c[1]), (c[2], c[3])): B = x3((0, 1, 0), (a[0], 0, 0)); u = x3((*sub(b, a), 0), uv(B)); k = u[0] / 130 * 40 / a[0]; F.append(k); m = mul(add(a, b), .5); way(f, [a, b], .75); f.arrow(m, P(m[0] + 48 * k if k < 0 else m[0] + 84 * k, m[1]), color=FRC)
    assert F[0] < 0 < F[1] and abs(F[0] + 3 * F[1]) < 1e-9; way(f, [c[1], c[2]], .5); way(f, [c[3], c[0]], .5); f.dim(P(0, -34), P(40, -34), "2 cm", off=-14); f.dim(P(40, -34), P(120, -34), "4 cm", off=-14); f.dim(P(168, 0), P(168, 130), "15 cm", off=-28)


@fig
def incline(f):
    I = Incline(f, P(0, 0), 37, 230); c = I.at(120, 10); f.ball(c, 10, fill=METAL); z = -1; F = x3((0, 0, z), (0, 1, 0)); assert F[0] > 0; sym(f, c, z, 10, CUR, 2.2); f.arrow(c, add(c, (58, 0)), color=FRC); T16(f, add(c, (66, 0)), "*F*", color=FRC, anchor="start"); f.arrow(c, add(c, (0, -62)), color=FRC); T16(f, add(c, (22, -58)), "*mg*", color=FRC); N = along(c, I.normal, 66); f.arrow(c, N, color=FRC); T16(f, add(N, (-14, 4)), "*N*", color=FRC)
    for x in (30, 90, 170): f.arrow(P(x, 150), P(x, 195), color=FLD, w=1.8)
    f.vec(P(186, 184), "B", color=FLD); f.angle(P(0, 0), 0, 37, "37°", expect=37, r=34, lr=54, color=INK)


@fig
def cycloid(f):
    r = 42; ps, v = run(1, P(0, 0), (0, 0), -1, 2 * 2 * pi, 1600, E=(0, r)); top = max(p[1] for p in ps); close(top, 2 * r, "height", .2); close(ps[800][0], 2 * pi * r, "drift", .5) if ps[800][0] > 0 else close(-ps[800][0], 2 * pi * r, "drift", .5)
    s = 1 if ps[800][0] > 0 else -1; x0, x1 = (-30, 4 * pi * r + 30) if s > 0 else (-4 * pi * r - 30, 30); rect(f, x0, -12, x1 - x0, 10, FILL_RED); grid(f, x0, 8, x1, 104, -1, 40); f.path(ps, color=VEL); i = 420; f.arrow(ps[i - 12], ps[i + 12], color=VEL); f.arrow(ps[1220 - 12], ps[1220 + 12], color=VEL); f.arrow(P(x1 + 18, 10), P(x1 + 18, 64), color=ORANGE); f.vec(P(x1 + 34, 40), "E", color=ORANGE); xm = ps[400][0]; f.dim(P(xm, 0), P(xm, top), "2*r*", off=-16); chg(f, P(0, 0), 1, r=8); f.vec(P(x1 + 18, 96), "B", color=FLD)


@fig
def spin(f):
    a, b = 48, 64; f.ball(P(0, 0), b, fill=FILL_RED); f.ball(P(0, 0), a, fill="#ffffff"); f.arrow(P(0, 0), along(P(0, 0), 25, a), color=INK, w=1.5, head=8); T16(f, along(P(0, 0), 45, 24), "*a*"); f.arrow(P(0, 0), along(P(0, 0), -60, b), color=INK, w=1.5, head=8); T16(f, along(P(0, 0), -42, 34), "*b*"); C = flat(arc((0, 0), 78, 60, 120)); f.path(C, color=INK, w=2.2); f.arrow(C[-40], C[-1], color=INK, w=2.2); T16(f, P(0, 94), "*ω*"); z = x3((1, 0, 0), (0, 1, 0))[2]; sym(f, P(-20, -6), z, 9, PURPLE); f.vec(P(-20, 16), "M", color=PURPLE)
    for t in range(0, 360, 45): f.tex(along(P(0, 0), t + 10, 56), "+", size=14, bold=True, color=RED)


@fig
def three_wires(f):
    k = 18; assert abs(8 / 16 - 2 / 4) < 1e-12
    for x, n in ((0, "a"), (12 * k, "b")): f.ball(P(x, 0), 10, fill=METAL); T16(f, P(x, 26), n, bold=True)
    f.seg(P(-30, 0), P(-12, 0), color=GREY, dash="4 4", w=1.3); f.seg(P(12, 0), P(12 * k - 12, 0), color=GREY, dash="4 4", w=1.3); f.seg(P(12 * k + 12, 0), P(18 * k, 0), color=GREY, dash="4 4", w=1.3); f.dot(P(16 * k, 0)); T16(f, P(16 * k, 24), "Z", bold=True); T16(f, P(0, 48), "8.0 A", color=CUR); f.dim(P(0, -26), P(12 * k, -26), "12 cm", off=-14); f.dim(P(12 * k, -26), P(16 * k, -26), "4 cm", off=-14)


@fig
def edge(f):
    r = 90; f.fill([P(-90, 0), P(190, 0), P(190, 190), P(-90, 190)], color="#f1f8e9"); grid(f, -90, 0, 190, 190, 1, 34); f.seg(P(-90, 0), P(190, 0), w=2); o = P(0, 0)
    for t, n, c, a in ((30, "1", VEL, 60), (150, "2", PURPLE, 300)):
        v = unit(t); D = a * pi / 180 * r; ps, _ = run(1, o, v, 1 / r, D)
        f.path(ps, color=c); f.arrow(along(o, t + 180, 60), along(o, t + 180, 8), color=c); T16(f, along(o, t + 180, 72), n, bold=True, color=c); assert abs(ps[-1][1]) < .5 and abs(abs(ps[-1][0]) - r) < .5, (n, ps[-1])
        way(f, ps, .5, color=c)


@fig
def coax(f):
    f.ball(P(0, 0), 85, fill="#ffe0b2"); f.ball(P(0, 0), 68, fill="#ffffff"); f.ball(P(0, 0), 17, fill="#ffe0b2"); sym(f, P(0, 0), 1, 8, CUR)
    for t in range(0, 360, 60): sym(f, along(P(0, 0), t, 76.5), -1, 6, CUR)
    f.arrow(P(0, 0), along(P(0, 0), 30, 68), color=INK, w=1.5, head=8); T16(f, along(P(0, 0), 44, 44), "4 mm"); T16(f, along(P(0, 0), -90, 32), "1 mm")
    f.seg(along(P(0, 0), 80, 85), P(60, 104), color=GREY, w=1.3); T16(f, P(64, 106), "outside: 5 mm", anchor="start")


@fig
def slab(f):
    f.fill([P(0, -30), P(280, -30), P(280, 30), P(0, 30)], color="#ffe0b2"); f.seg(P(0, 30), P(280, 30)); f.seg(P(0, -30), P(280, -30)); f.seg(P(0, 0), P(280, 0), color=GREY, dash="6 4", w=1.4)
    for i in range(7):
        for y in (-15, 15): sym(f, P(20 + 40 * i, y), 1, 6, CUR)
    for y, L in ((56, 100), (-56, 100)): B = x3((0, 0, 1), (0, y, 0)); s = 1 if B[0] > 0 else -1; f.arrow(P(140 - s * L / 2, y), P(140 + s * L / 2, y), color=FLD); f.vec(P(140 + s * 66, y), "B", color=FLD); assert (s < 0) == (y > 0)
    f.dim(P(300, -30), P(300, 30), "4 mm", off=-26)


@fig
def cube_path(f):
    a = 92; V = [(a, 0, 0), (a, a, 0), (0, a, 0), (0, a, a), (0, 0, a), (a, 0, a), (a, 0, 0)]; ax3(f, (150, 145, 145)); A = (0., 0., 0.)
    for p, q in zip(V, V[1:]): c = x3(p, q); A = tuple(i + j / 2 for i, j in zip(A, c))
    assert all(abs(i - a * a) < 1e-6 for i in A), A; E = [((0, 0, 0), (a, 0, 0)), ((0, 0, 0), (0, a, 0)), ((0, 0, 0), (0, 0, a)), ((a, a, a), (a, a, 0)), ((a, a, a), (a, 0, a)), ((a, a, a), (0, a, a))]
    for p, q in E: f.seg(iso(*p), iso(*q), color=GREY, w=1.3, dash="4 3")
    for p, q in zip(V, V[1:]): f.seg(iso(*p), iso(*q), w=3.2); way(f, [iso(*p), iso(*q)], .55)


@fig
def hinged(f):
    th = math.degrees(math.atan(.2)); o = P(0, 0); L = 130; e = along(o, 270 + th, L); f.ground(P(-50, 0), P(50, 0), side=1); f.seg(o, P(0, -L - 10), color=GREY, dash="5 4", w=1.5); f.seg(o, e, w=4); f.ball(o, 5, fill=METAL); z = None
    for s in (1, -1):
        F = x3((0, 0, s), (0, 1, 0))
        if F[0] > 0: z = s; f.arrow(e, add(e, (62, 0)), color=FRC); f.vec(add(e, (76, 0)), "F", color=FRC)
    sym(f, e, z, 9, CUR, 2.2); m = along(o, 270 + th, L / 2); f.arrow(m, add(m, (0, -46)), color=FRC); T16(f, add(m, (-24, -30)), "*mg*", color=FRC); f.carc(o, 46, 270, 270 + th, color=INK); T16(f, along(o, 270 + th / 2, 62), "*θ*")
    for x in (-60, 100): f.arrow(P(x, -110), P(x, -50), color=FLD, w=2)
    f.vec(P(116, -60), "B", color=FLD); close(th, 11.3, "angle", .05); f.arrow(e, add(e, (0, -40)), color=FRC); T16(f, add(e, (26, -36)), "*m*_c*g*", color=FRC)


@fig
def layers(f):
    s = 62; p, v, ps = P(0, 0), (1, 0), [P(-70, 0)]; a0 = 0
    for i, (B, st) in enumerate(((1, 44), (2, 31), (3, 20.6))):
        x = i * s; f.fill([P(x, -44), P(x + s, -44), P(x + s, 96), P(x, 96)], color="#f1f8e9"); grid(f, x, -44, x + s, 96, -1, st); f.seg(P(x, -44), P(x, 96), color=GREY); T16(f, P(x + s / 2, 112), f"0.{B}0 T", color=FLD, size=14); f.dim(P(x, -58), P(x + s, -58), "1.0 cm", off=-13)
        r = 12 / B * s; a1 = math.asin(math.sin(a0) + s / r); q, v = run(1, p, v, -1 / r, r * (a1 - a0)); ps += q; p, a0 = q[-1], a1; close(p[0], x + s, "end of layer", .1)
    f.seg(P(3 * s, -44), P(3 * s, 96), color=GREY); close(math.degrees(a0), 30, "30 degrees", .01); close(p[1], .620 * s, "shift 6.2 mm", .2); f.path(ps, color=VEL); f.arrow(p, along(p, 30, 60), color=VEL); f.arrow(P(-50, 0), P(-14, 0), color=VEL); chg(f, P(-70, 0), 1, r=9); f.seg(p, P(p[0] + 74, p[1]), color=GREY, dash="4 3"); f.carc(p, 34, 0, 30, color=INK); T16(f, along(p, 14, 50), "*α*")


# ---------------------------------------------------------------- tests
@fig
def test_bent(f):
    s = 22; c = [(0, 0), (2, 0), (2, 3), (5, 3), (5, 1), (8, 1), (8, 6)]
    for i in range(-1, 10): f.seg(P(i * s, -s), P(i * s, 7 * s), color="#cfd8dc", w=1)
    for j in range(-1, 8): f.seg(P(-s, j * s), P(9 * s, j * s), color="#cfd8dc", w=1)
    grid(f, -s / 2, -s / 2, 8.5 * s, 6.5 * s, -1, 2 * s); w = [P(x * s, y * s) for x, y in c]; f.path(w, color=INK, w=3); way(f, w, .32); way(f, w, .68); f.dot(w[0]); f.dot(w[-1]); T16(f, P(-12, 12), "A", bold=True, halo=True); T16(f, add(w[-1], (0, 14)), "C", bold=True, halo=True); f.vec(P(9.7 * s, 3 * s), "B", color=FLD); assert norm((8, 6, 0)) == 10


@fig
def test_select(f):
    rect(f, 0, 42, 190, 10, FILL_RED); rect(f, 0, -52, 190, 10, FILL_BLUE); grid(f, 4, -34, 186, 34, -1, 28); T16(f, P(95, 66), "+ + + +", color=RED); T16(f, P(95, -68), "− − − −", color=BLUE); f.arrow(P(-70, 0), P(-8, 0), color=VEL); f.vec(P(-40, 16), "v", color=VEL); f.vec(P(208, 0), "B", color=FLD)


@fig
def test_cross(f):
    s = 11; f.seg(P(-90, 0), P(190, 0), w=3); f.seg(P(0, -70), P(0, 150), w=3); way(f, [P(-90, 0), P(190, 0)], .9); way(f, [P(0, -70), P(0, 150)], .9); T16(f, P(170, -18), "6 A", color=CUR); T16(f, P(-22, 130), "8 A", color=CUR); p = P(12 * s, 9 * s)
    B = lambda x, y: x3((1, 0, 0), (0, y, 0))[2] * 6 / y ** 2 + x3((0, 1, 0), (x, 0, 0))[2] * 8 / x ** 2; close(B(12, 9), 0, "no field at P", 1e-12); f.dot(p); T16(f, add(p, (12, 10)), "P", bold=True); f.seg(P(0, 9 * s), p, color=GREY, dash="5 4", w=1.5); f.seg(P(12 * s, 0), p, color=GREY, dash="5 4", w=1.5); T16(f, P(6 * s, 9 * s + 12), "12 cm"); T16(f, P(12 * s + 12, 4.5 * s), "?", anchor="start")


@fig
def test_square(f):
    s = 13; f.fill([P(0, 0), P(10 * s, 0), P(10 * s, 10 * s), P(0, 10 * s)], color="#f1f8e9"); grid(f, 0, 0, 10 * s, 10 * s, -1, 26); f.path([P(0, 0), P(10 * s, 0), P(10 * s, 10 * s), P(0, 10 * s), P(0, 0)], color=INK, w=1.6); assert x3((1, 0, 0), (0, 0, -1))[1] > 0; close(sqrt(100 + 7.5 ** 2), 12.5, "largest circle"); chg(f, P(-56, 5 * s), 1, r=9); f.arrow(P(-44, 5 * s), P(-2, 5 * s), color=VEL); f.dim(P(0, -16), P(10 * s, -16), "10 cm", off=-13); f.dim(P(10 * s + 16, 0), P(10 * s + 16, 5 * s), "5 cm", off=-30); f.vec(P(10 * s + 18, 10 * s - 8), "B", color=FLD); f.seg(P(-2, 5 * s), P(10 * s + 16, 5 * s), color=GREY, dash="4 4", w=1.3)


@fig
def test_tri(f):
    s = 13; R = 12 / sqrt(3) * s; t = [along(P(0, 0), a, R) for a in (90, 210, 330, 90)]; f.path(t, color=INK, w=3); way(f, t, .17); way(f, t, .5); way(f, t, .83); c = [along(P(0, 0), -a, 5 * s) for a in range(0, 361, 5)]; f.path(c, color=PURPLE, w=3); way(f, c, .1); way(f, c, .6); f.dot(P(0, 0)); f.dim(add(t[1], (0, -30)), add(t[2], (0, -30)), "12 cm", off=-13); T16(f, add(t[0], (12, -2)), "3.0 A", color=CUR, anchor="start"); T16(f, P(26, -15), "5.0 cm", halo=True); f.seg(P(0, 0), along(P(0, 0), 0, 5 * s), color=GREY, dash="4 3", w=1.4)
    z = BS([(*q, 0) for q in t], (0, 0, 0))[2]; y = BS([(*q, 0) for q in c], (0, 0, 0))[2]; assert z > 0 > y; close(3 * z / -y, 3.58, "current that cancels", .02)


@fig
def test_pipe(f):
    b = lambda r: 0 if r <= 3 else (r * r - 9) / 16 / r if r <= 5 else 1 / r; g = Graph(f, P(0, 0), 290, 130, (0, 12), (0, .24)); g.axes("*r* (mm)", "*B* (mT)"); g.curve(b, 0, 12, color=FLD, n=400); g.xtick(3, "3"); g.xtick(5, "5"); g.ytick(.2, "0.80"); g.vline(5, 0, .2); g.hline(.2, 0, 5)


@fig
def test_pump(f):
    a, b, c = 60, 190, 80; o = lambda x, y, z: iso(x, y, z)      # width x towards you, flow y right, height z
    for p, q in (((a, 0, 0), (a, b, 0)), ((a, 0, c), (a, b, c)), ((0, 0, c), (0, b, c)), ((a, 0, 0), (a, 0, c)), ((a, b, 0), (a, b, c)), ((a, 0, c), (0, 0, c)), ((a, b, c), (0, b, c)), ((a, b, 0), (0, b, 0)), ((0, b, 0), (0, b, c))): f.seg(o(*p), o(*q), w=2.2)
    for p, q in (((0, 0, 0), (0, b, 0)), ((0, 0, 0), (a, 0, 0)), ((0, 0, 0), (0, 0, c))): f.seg(o(*p), o(*q), color=GREY, w=1.3, dash="4 4")
    F = x3((1, 0, 0), (0, 0, -1)); assert F[1] > 0 and abs(F[0]) + abs(F[2]) < 1e-9; m = (30, 95, 40); f.arrow(o(-40, 95, 40), o(110, 95, 40), color=CUR); T16(f, add(o(110, 95, 40), (-16, -4)), "*I*", color=CUR); f.arrow(o(30, 45, 120), o(30, 45, 84), color=FLD); f.vec(add(o(30, 45, 120), (14, 0)), "B", color=FLD); f.arrow(o(30, 215, 40), o(30, 262, 40), color=BLUE); T16(f, add(o(30, 238, 40), (0, 16)), "flow", color=BLUE)
    T16(f, add(o(a, b / 2, 0), (0, -16)), "10 cm"); T16(f, add(o(a, 0, c / 2), (-8, 0)), "2.5 cm", anchor="end"); T16(f, add(o(a / 2, b, 0), (10, -8)), "4.0 cm", anchor="start")


@fig
def test_chicane(f):
    s = 14; r = 13 * s; d = 5 * s; al = math.asin(5 / 13)
    for x, z in ((0, -1), (d, 1)): f.fill([P(x, -40), P(x + d, -40), P(x + d, 80), P(x, 80)], color="#f1f8e9"); grid(f, x, -40, x + d, 80, z, 23); f.seg(P(x, -40), P(x, 80), color=GREY)
    f.seg(P(2 * d, -40), P(2 * d, 80), color=GREY); p1, v = run(1, P(0, 0), (1, 0), -1 / r, r * al); p2, v = run(1, p1[-1], v, 1 / r, r * al); close(p2[-1][0], 2 * d, "end", .1); close(p2[-1][1], 2 * s, "shift 2 cm", .1); close(v[1], 0, "parallel again", 1e-3); f.path([P(-70, 0)] + p1 + p2, color=VEL); f.arrow(p2[-1], add(p2[-1], (60, 0)), color=VEL); f.arrow(P(-50, 0), P(-14, 0), color=VEL); chg(f, P(-70, 0), 1, r=9); f.seg(P(0, 0), P(2 * d + 62, 0), color=GREY, dash="4 4", w=1.3)
    T16(f, P(2 * d + 66, s), "2.0 cm", anchor="start"); f.dim(P(0, -54), P(d, -54), "5.0 cm", off=-13); f.dim(P(d, -54), P(2 * d, -54), "5.0 cm", off=-13)


@fig
def test_path(f):
    s = 24; q = [P(0, 0), P(10 * s, 0), P(10 * s, 4 * s), P(0, 4 * s), P(0, 0)]; f.path(q, color=PURPLE, w=2.4, dash="7 5"); [way(f, q, a, color=PURPLE) for a in (.2, .55)]; sym(f, P(2 * s, 2 * s), 1, 10, CUR, 2.2); T16(f, P(2 * s + 16, 2 * s), "10 A", color=CUR, anchor="start"); f.dim(P(0, -14), P(10 * s, -14), "10 cm", off=-13); f.dim(P(10 * s + 14, 0), P(10 * s + 14, 4 * s), "4 cm", off=-22); f.dim(P(0, 2 * s), P(2 * s - 12, 2 * s), ""); T16(f, P(32, 2 * s + 22), "2 cm")
    for p, n, o in zip(q, "ABCD", ((-12, 0), (12, -4), (12, 6), (-12, 6))): T16(f, add(p, o), n, bold=True)


if __name__ == "__main__":
    for fn in FIGS: f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(f"class12_physics_4: {len(FIGS)} figures ok")
