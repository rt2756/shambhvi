"""Figures for class 11 physics Ch 6, System of Particles and Rotational Motion. Centres of mass are computed from the drawn pieces,
velocities of turning and rolling bodies from v + omega x r, and `still` asserts that forces AND torques balance in every drawing of
a body at rest. Curved green arrows show the sense of turning (spin()), and a circle with a dot or a cross is a vector out of or into the page."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/6")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin = lambda a: math.sin(d2r(a))
cos = lambda a: math.cos(d2r(a))
tan = lambda a: math.tan(d2r(a))
def sub(p, q): return (p[0] - q[0], p[1] - q[1])
def mid(p, q): return mul(add(p, q), 0.5)
def com(parts):
    """Centre of mass of [(mass, point)]."""
    M = sum(m for m, _ in parts); return P(sum(m * p[0] for m, p in parts) / M, sum(m * p[1] for m, p in parts) / M)
def still(f, parts, tol=1e-6):
    """parts = [(point, (Fx, Fy))]: assert that forces and torques add up to zero."""
    big = max(math.hypot(*F) for _, F in parts)
    for s in (sum(F[0] for _, F in parts), sum(F[1] for _, F in parts)): assert abs(s) < tol * big, f"{f.name}: forces {s}"
    t = sum(p[0] * F[1] - p[1] * F[0] for p, F in parts); assert abs(t) < tol * big * 100, f"{f.name}: torque {t}"
def spin(f, c, r, a1, a2, label=None, color=GREEN, off=14, w=2.2):
    """Curved arrow about c from angle a1 to a2 (a2 > a1 anticlockwise, a2 < a1 clockwise)."""
    n = 40; f.path([along(c, a1 + (a2 - a1) * i / n, r) for i in range(n + 1)], color=color, w=w)
    s = 1 if a2 > a1 else -1; tip = along(c, a2, r); d = a2 + 90 * s - s * 12
    for k in (1, -1): f.seg(along(tip, d + 180 + 28 * k, 10), tip, color=color, w=w)
    if label: f.tex(along(c, (a1 + a2) / 2, r + off), label, color=color)
def outof(f, c, r=8, color=GREEN): f.circle(c, r, color=color, w=2); f.ball(c, 2.2, fill=color, color=color)
def into(f, c, r=8, color=GREEN): f.circle(c, r, color=color, w=2); f.cross(c, color=color, r=r * 0.7)
def ell(c, a, b, t1=0, t2=360, n=60): return [P(c[0] + a * cos(t1 + (t2 - t1) * i / n), c[1] + b * sin(t1 + (t2 - t1) * i / n)) for i in range(n + 1)]
def vel(f, p, v, label=None, off=14, side=0, color=GREEN):
    q = add(p, v); f.open_arrow(p, q, color=color)
    if label: a = dirto(p, q); f.tex(along(along(q, a, off), a + 90, side), label, color=color)
def iso(x, y, z, s=1): return P(s * (-0.62 * x + 0.95 * y), s * (-0.42 * x - 0.14 * y + z))      # x towards us, y to the right, z up
def axis(f, p, q, color=GREY): f.seg(p, q, color=color, w=1.6, dash="10 4 2 4")
def wheel(f, c, r, fill=FILL_ORANGE): f.ball(c, r, fill=fill); f.dot(c)


# ---------------------------------------------------------------- 6.1 to 6.4
@fig
def motions(f):
    s = Incline(f, P(0, 0), 24, 170); b = f.block(s.at(95), 60, 36, ang=24)
    for p in (s.at(75, 10), s.at(112, 26)): vel(f, p, mul(unit(204), 46))
    f.tex(P(78, -22), "only translation", size=16)
    c = P(255, 45); wheel(f, c, 48)
    for r, a in ((22, 80), (48, 80), (48, 200), (22, 320)): vel(f, along(c, a, r), mul(unit(a + 90), 0.9 * r))
    f.tex(P(255, -22), "only rotation", size=16)
    c = P(425, 45); f.ground(P(350, -3), P(520, -3)); wheel(f, c, 48); V = 44
    for r, a in ((0, 0), (48, 90), (48, 180)):
        p = along(c, a, r); v = add((V, 0), mul(unit(a - 90), V * r / 48)); vel(f, p, v)
    close(add((V, 0), mul(unit(180), V))[0], 0, "contact at rest"); f.ball(P(425, -3), 4, fill=RED, color=RED)
    f.tex(P(430, -22), "both: rolling", size=16)


@fig
def cm_two(f):
    a, b = P(0, 0), P(320, 0); c = com([(1, a), (3, b)]); close(dist(a, c), 3 * dist(c, b), "inverse ratio")
    f.seg(a, b, w=4, color=GREY); f.ball(a, 12); f.ball(b, 18); f.dot(c, color=RED); f.tex(add(c, (0, 20)), "C", color=RED, bold=True)
    f.tex(P(0, 30), "1 kg"); f.tex(P(320, 36), "3 kg"); f.dim(P(0, -30), P(240, -30), "*d*_1 = 3*d*", off=-15); f.dim(P(240, -30), P(320, -30), "*d*_2 = *d*", off=-15)


@fig
def cm_triangle(f):
    k = 440; O, A = P(0, 0), P(.5 * k, 0); B = P(.25 * k, .5 * sin(60) * k); close(dist(A, B), .5 * k, "equilateral")
    c = com([(100, O), (150, A), (200, B)]); close(c[0] / k, 5 / 18, "x"); close(c[1] / k, 1 / (3 * math.sqrt(3)), "y")
    f.arrow(P(-20, 0), P(290, 0), w=1.8, head=9); f.arrow(P(0, -20), P(0, 225), w=1.8, head=9); f.tex(P(302, 0), "*x*"); f.tex(P(0, 238), "*y*")
    f.poly([O, A, B], fill="#ffffff")
    for p, s, d in ((O, "*O*, 100 g", (-48, -18)), (A, "*A*, 150 g", (18, -24)), (B, "*B*, 200 g", (0, 24))): f.ball(p, 9); f.tex(add(p, d), s)
    f.seg(P(c[0], 0), c, color=GREY, dash="4 4", w=1.4); f.seg(P(0, c[1]), c, color=GREY, dash="4 4", w=1.4)
    f.dot(c, color=RED); f.tex(add(c, (16, 8)), "C", color=RED, bold=True); f.tex(P(c[0] - 4, -16), "0.28 m", size=16); f.tex(P(-8, c[1]), "0.19 m", size=16, anchor="end")


@fig
def cm_lamina(f):
    A, B, C = P(0, 0), P(300, 0), P(95, 200); G = com([(1, A), (1, B), (1, C)]); f.poly([A, B, C], fill=FILL_BLUE)
    for i in range(1, 9):
        t = i / 9; p, q = add(mul(A, 1 - t), mul(C, t)), add(mul(B, 1 - t), mul(C, t)); f.seg(p, q, color="#90a4ae", w=1.2)
    for v, (p, q) in ((A, (B, C)), (B, (A, C)), (C, (A, B))):
        m = mid(p, q); f.seg(v, m, color=RED if v == C else GREY, w=2, dash=None if v == C else "5 4"); close(dist(v, G), 2 * dist(G, m), "2:1")
    f.tex(P(-14, -10), "*L*"); f.tex(P(314, -10), "*M*"); f.tex(P(95, 216), "*N*"); f.tex(P(150, -14), "middle of *LM*", size=16)
    f.dot(G, color=RED); f.tex(add(G, (16, 12)), "G", color=RED, bold=True, halo=True)


@fig
def cm_ell(f):
    k = 100; f.poly([P(0, 0), P(2 * k, 0), P(2 * k, k), P(k, k), P(k, 2 * k), P(0, 2 * k)], fill=FILL_BLUE)
    f.seg(P(k, 0), P(k, k), color=GREY, dash="5 4", w=1.5); f.seg(P(0, k), P(k, k), color=GREY, dash="5 4", w=1.5)
    cs = [P(.5 * k, .5 * k), P(1.5 * k, .5 * k), P(.5 * k, 1.5 * k)]; c = com([(1, p) for p in cs]); close(c[0] / k, 5 / 6, "x"); close(c[1] / k, 5 / 6, "y")
    for p, s in zip(cs, ("*C*_1", "*C*_2", "*C*_3")): f.dot(p); f.tex(add(p, (0, -17)), s)
    f.dot(c, color=RED); f.tex(add(c, (-14, 2)), "C", color=RED, bold=True)
    f.arrow(P(0, 0), P(245, 0), w=1.8, head=9); f.arrow(P(0, 0), P(0, 240), w=1.8, head=9); f.tex(P(257, 0), "*x*"); f.tex(P(0, 253), "*y*"); f.tex(P(-12, -10), "*O*")
    f.dim(P(0, -20), P(k, -20), "1 m", off=-14); f.dim(P(k, -20), P(2 * k, -20), "1 m", off=-14)


@fig
def shell(f):
    k = .8; top = 110; y = lambda x: top * (1 - ((x - 200 * k) / (200 * k)) ** 2); f.ground(P(-10, 0), P(510, 0))
    f.path([P(x * k, y(x * k)) for x in range(0, 201, 4)], color=BLUE); f.path([P(x * k, y(x * k)) for x in range(200, 401, 4)], color=RED, w=2, dash="7 5")
    two = lambda x: P(2 * x * k - 200 * k, y(x * k)); f.path([two(x) for x in range(200, 401, 4)], color=BLUE); f.seg(P(200 * k, top), P(200 * k, 0), color=BLUE, w=2.6)
    x = 320; p1, p2 = P(200 * k, y(x * k)), two(x); c = com([(1, p1), (1, p2)]); close(c[1], y(x * k), "on parabola"); close(c[0], x * k, "on parabola")
    f.seg(p1, p2, color=GREY, dash="3 4", w=1.4); f.ball(p1, 8); f.ball(p2, 8); f.dot(c, color=RED); f.tex(add(c, (12, 13)), "C", color=RED, bold=True)
    f.tex(P(200 * k, top + 22), "burst"); close(two(400)[0] / k, 600, "lands")
    for x, s in ((0, "0"), (200, "200 m"), (400, "400 m"), (600, "600 m")): f.tex(P(x * k, -22), s, size=16)
    f.ball(P(200 * k, top), 5, fill=RED, color=RED)


@fig
def binary(f):
    r, w = 38, 250; pos = lambda t, s: P(w * t + s * r * cos(90 - 360 * 1.5 * t), s * r * sin(90 - 360 * 1.5 * t))
    for s, c in ((1, BLUE), (-1, ORANGE)): f.path([pos(i / 90, s) for i in range(91)], color=c, w=2.2); f.ball(pos(0, s), 9, fill=FILL_BLUE if s > 0 else FILL_ORANGE); f.ball(pos(1, s), 9, fill=FILL_BLUE if s > 0 else FILL_ORANGE)
    f.seg(P(0, 0), P(w, 0), color=RED, dash="6 4", w=1.8); f.open_arrow(P(w, 0), P(w + 46, 0), color=RED); f.tex(P(w + 58, 0), "C", color=RED, bold=True)
    f.tex(P(125, -72), "seen from far away", size=16)
    c = P(435, 0); f.circle(c, 46, color=GREY, dash="5 4"); f.dot(c, color=RED); f.tex(add(c, (0, 16)), "C", color=RED, bold=True)
    for a, fl in ((20, FILL_BLUE), (200, FILL_ORANGE)): p = along(c, a, 46); f.ball(p, 9, fill=fl); vel(f, along(p, a - 90, 10), mul(unit(a - 90), 34))
    f.tex(P(435, -72), "seen from C", size=16)


# ---------------------------------------------------------------- 6.5 to 6.7
@fig
def cross_product(f):
    for x0, sgn in ((0, 1), (290, -1)):
        pr = lambda p: add(iso(*p, 1), (x0, 0)); O = pr((0, 0, 0))
        f.fill([pr(q) for q in ((-60, -70, 0), (110, -70, 0), (110, 130, 0), (-60, 130, 0))], FILL_BLUE, .6)
        a, b = (100, 10, 0), (20, 112, 0); f.arrow(O, pr(a), color=ORANGE); f.arrow(O, pr(b), color=PURPLE)
        f.vec(add(pr(a), (-14, -4)), "a", color=ORANGE); f.vec(add(pr(b), (14, 0)), "b", color=PURPLE)
        z = a[0] * b[1] - a[1] * b[0]; assert z > 0
        tip = pr((0, 0, 95 * sgn)); f.arrow(O, tip, color=RED)
        for k, s in enumerate(("a", "×", "b") if sgn > 0 else ("b", "×", "a")):
            q = add(tip, (-18 + 18 * k, 16 * sgn)); (f.tex(q, s, color=RED) if s == "×" else f.vec(q, s, color=RED))
        arc = [pr((34 * cos(t), 34 * sin(t), 0)) for t in range(round(math.degrees(math.atan2(a[1], a[0]))), round(math.degrees(math.atan2(b[1], b[0]))) + 1, 3)]
        if sgn < 0: arc = arc[::-1]
        f.path(arc, color=GREEN, w=2); d = dirto(arc[-3], arc[-1])
        for k in (1, -1): f.seg(along(arc[-1], d + 180 + 28 * k, 9), arc[-1], color=GREEN, w=2)
        f.tex(pr((58, 46, 0)), "θ", color=GREEN)


@fig
def omega_vector(f):
    O = P(0, 0); c = P(0, 90); A, B = 120, 36; f.arrow(P(0, -40), P(0, 200), color=GREY, w=2); f.tex(P(0, 214), "axis", size=16)
    f.fill(ell(c, A, B), FILL_BLUE, .7); f.path(ell(c, A, B), color=INK, w=2); f.arrow(c, P(0, 170), color=RED, w=3.4); f.tex(P(16, 162), "*ω*", color=RED)
    t = -35; p = P(c[0] + A * cos(t), c[1] + B * sin(t)); d = (-A * sin(t), B * cos(t)); vel(f, p, mul(d, 70 / math.hypot(*d)), "*v*", off=12)
    f.seg(c, p, color=GREY, w=2, dash="5 4"); f.tex(add(mid(c, p), (16, 9)), "*r* sin *φ*", size=16); f.dot(c); f.arrow(O, p, color=PURPLE); f.vec(add(mid(O, p), (12, -10)), "r", color=PURPLE)
    f.dot(O); f.tex(P(-14, -4), "*O*"); f.ball(p, 6); f.tex(add(p, (12, -14)), "*P*"); f.path([along(O, 90 - i * (90 - dirto(O, p)) / 20, 34) for i in range(21)], color=INK, w=1.6); f.tex(along(O, (90 + dirto(O, p)) / 2, 48), "*φ*", size=16)


@fig
def torque_arm(f):
    O, a, r, F = P(0, 0), 25, 210, 115; p = along(O, a, r); d = a + 55; foot = along(p, d + 180, r * cos(55)); close(dist(O, foot), r * sin(55), "arm")
    f.arrow(O, p, color=PURPLE); f.vec(add(mid(O, p), (-6, 18)), "r", color=PURPLE); f.arrow(p, along(p, d, F), color=RED); f.vec(along(p, d, F + 18), "F", color=RED)
    f.seg(p, along(foot, d + 180, 26), color=GREY, dash="6 4", w=1.6); f.seg(p, along(p, a, 70), color=GREY, dash="6 4", w=1.6); f.seg(O, foot, color=GREEN, w=2.6); f.right(foot, d, s=11)
    f.angle(p, a, d, "θ", expect=55, r=26, lr=40, color=INK); f.dot(O); f.tex(P(-14, 2), "*O*"); f.ball(p, 5); f.tex(add(p, (-12, 14)), "*P*"); f.tex(add(mid(O, foot), (-10, -18)), "*r* sin *θ*", color=GREEN)


@fig
def straight_line(f):
    O, h = P(0, 0), 110; M = P(0, h); f.seg(P(-110, h), P(330, h), color=GREY, dash="6 4", w=1.6); f.seg(O, M, color=GREEN, w=2.6); f.right(M, 270)
    f.tex(P(-14, 55), "*OM*", color=GREEN, anchor="end"); f.tex(P(0, h + 16), "*M*"); f.dot(O); f.tex(P(-14, -6), "*O*")
    for x in (95, 245): p = P(x, h); f.seg(O, p, color=PURPLE, w=2); f.ball(p, 8); vel(f, add(p, (9, 0)), (52, 0), "*v*" if x > 200 else None, off=0, side=13)
    f.vec(P(150, 50), "r", color=PURPLE); p = P(245, h); a = dirto(O, p); f.angle(p, 180, 180 + a, "θ", expect=a, r=40, lr=54, color=INK)


@fig
def wall_bounce(f):
    f.arrow(P(-20, 0), P(290, 0), w=1.8, head=9); f.arrow(P(0, -20), P(0, 150), w=1.8, head=9); f.tex(P(303, 0), "*y*"); f.tex(P(0, 163), "*z*"); f.tex(P(-12, -12), "*O*")
    f.ground(P(250, 20), P(250, 130)); f.seg(P(0, 80), P(250, 80), color=GREY, dash="5 4", w=1.5); f.ball(P(90, 80), 9); vel(f, P(100, 80), (62, 0), "*v*", off=0, side=13); f.dim(P(40, 0), P(40, 80), "*a*", off=12)


@fig
def opposite_lines(f):
    A = P(150, 170); d1, d2 = 60, 130; f.dot(A); f.tex(add(A, (0, 16)), "*A*")
    for d, x, s, n in ((d1, 40, 1, "1"), (d2, 270, -1, "2")):
        y = 170 - d; f.seg(P(0, y), P(330, y), color=GREY, dash="6 4", w=1.5); p = P(x, y); f.ball(p, 9); vel(f, along(p, 0 if s > 0 else 180, 10), (58 * s, 0), "*v*", off=0, side=13 * s); f.tex(add(p, (0, -21)), n); f.arrow(A, along(p, dirto(p, A), 10), color=PURPLE, w=1.8, head=9)
        t = (p[0] - A[0]) * 0 - (y - A[1]) * s; assert (t > 0) == (n == "1")       # 1 anticlockwise, 2 clockwise about A
    f.dim(P(268, 110), P(268, 170), "*d*_1", off=-15); f.dim(P(345, 40), P(345, 170), "*d*_2", off=-15); f.seg(A, P(352, 170), color=GREY, w=1.2, dash="3 4")


# ---------------------------------------------------------------- 6.8
@fig
def couple(f):
    for x0, s in ((0, 1), (290, -1)):
        a, b, c = P(x0, 0), P(x0 + 200, 0), P(x0 + 100, 0); f.seg(a, b, w=6, color=GREY); f.dot(c); f.tex(add(c, (0, -18)), "*C*"); f.tex(add(a, (-12, -12)), "*A*"); f.tex(add(b, (12, -12)), "*B*")
        f.arrow(a, add(a, (0, 72)), color=RED); f.tex(add(a, (0, 86)), "*F*", color=RED); f.arrow(b, add(b, (0, 72 * s)), color=RED); f.tex(add(b, (0, 86 * s)), "*F*", color=RED)
        tau = -100 * 72 + 100 * 72 * s; assert (tau == 0) == (s == 1)
        if s > 0: f.open_arrow(P(x0 + 100, 14), P(x0 + 100, 66)); f.tex(P(x0 + 100, 80), "moves", size=16, color=GREEN)
        else: spin(f, c, 30, 160, 20); f.tex(P(x0 + 100, 46), "turns", size=16, color=GREEN)
    f.tex(P(100, -110), "net force, no torque", size=16); f.tex(P(390, -110), "a couple: torque, no net force", size=16)


@fig
def lever(f):
    d1, d2, F1 = 80, 240, 90; F2 = F1 * d1 / d2; O = P(0, 0); a, b = P(-d1, 8), P(d2, 8); still(f, [(a, (0, -F1)), (b, (0, -F2)), (P(0, 8), (0, F1 + F2))])
    f.block(P((d2 - d1) / 2, 0), d1 + d2 + 24, 8, fill=FILL_GREY); f.poly([O, P(-18, -32), P(18, -32)], fill=FILL_ORANGE); f.ground(P(-50, -32), P(50, -32))
    f.arrow(a, add(a, (0, -F1)), color=RED); f.tex(add(a, (0, -F1 - 14)), "*F*_1", color=RED); f.arrow(b, add(b, (0, -F2)), color=RED); f.tex(add(b, (0, -F2 - 14)), "*F*_2", color=RED); f.arrow(P(0, 8), P(0, 8 + F1 + F2), color=BLUE); f.tex(P(12, 124), "*R* = *F*_1 + *F*_2", color=BLUE, anchor="start")
    f.dim(P(-d1, 36), P(0, 36), "*d*_1", off=14); f.dim(P(0, 36), P(d2, 36), "*d*_2", off=14); f.tex(P(-d1 - 14, -50), "load", size=16, anchor="end"); f.tex(P(d2 + 14, -18), "effort", size=16, anchor="start")


CARD = [P(-70, -20), P(-60, 60), P(0, 85), P(70, 50), P(50, 0), P(80, -60), P(10, -80), P(-40, -70)]
def centroid(ps):
    A = cx = cy = 0
    for p, q in zip(ps, ps[1:] + ps[:1]): k = p[0] * q[1] - q[0] * p[1]; A += k / 2; cx += (p[0] + q[0]) * k / 6; cy += (p[1] + q[1]) * k / 6
    return P(cx / A, cy / A)
@fig
def cg_card(f):
    G = centroid(CARD)
    for x0, pin, name in ((0, P(-2, 76), "*A*"), (230, P(62, 46), "*B*")):
        turn = -90 - dirto(pin, G); rot = lambda p: add(P(x0, 80), (dist(pin, p) * cos(dirto(pin, p) + turn), dist(pin, p) * sin(dirto(pin, p) + turn)) if p != pin else (0, 0))
        g = rot(G); close(g[0], x0, "G below the pin"); f.poly([rot(p) for p in CARD], fill=FILL_ORANGE); f.seg(P(x0, 80), P(x0, -110), color=RED, w=1.8, dash="6 4"); f.ball(P(x0, -118), 7, fill=FILL_GREY)
        if x0: q = rot(P(-2, 76)); a = dirto(q, g); f.seg(q, along(g, a, 60), color=GREY, w=1.8, dash="6 4"); f.tex(add(q, (-20, 8)), "*A*")
        f.ball(P(x0, 80), 4, fill=INK); f.tex(P(x0 + 14, 92), name); f.dot(g, color=RED)
        if x0: f.tex(add(g, (14, -10)), "G", color=RED, bold=True)


@fig
def knife_edges(f):
    k, g, s = 6.4, 9.8, .9; R1, R2 = 54.88, 43.12; a, b, pt, G = P(10 * k, 0), P(60 * k, 0), P(30 * k, 0), P(35 * k, 0); still(f, [(a, (0, R1)), (b, (0, R2)), (pt, (0, -6 * g)), (G, (0, -4 * g))])
    f.block(P(35 * k, 0), 70 * k, 12, fill=FILL_GREY)
    for q, R, n in ((a, R1, "*R*_1"), (b, R2, "*R*_2")): f.poly([q, add(q, (-10, -24)), add(q, (10, -24))], fill=FILL_ORANGE); f.arrow(add(q, (0, 12)), add(q, (0, 12 + R * s)), color=BLUE); f.tex(add(q, (0, 26 + R * s)), n, color=BLUE)
    f.arrow(pt, add(pt, (0, -6 * g * s)), color=RED); f.tex(add(pt, (-8, -6 * g * s - 12)), "58.8 N", color=RED, anchor="end"); f.arrow(G, add(G, (0, -4 * g * s)), color=PURPLE); f.tex(add(G, (12, -4 * g * s - 4)), "39.2 N", color=PURPLE, anchor="start"); f.tex(add(G, (6, 24)), "*G*"); f.tex(add(pt, (-6, 24)), "*P*"); f.dot(add(G, (0, 6)))
    f.ground(P(a[0] - 26, -24), P(a[0] + 26, -24)); f.ground(P(b[0] - 26, -24), P(b[0] + 26, -24)); f.dim(P(0, -95), P(70 * k, -95), "70 cm", off=-15)


@fig
def ladder(f):
    k = 86; foot, top = P(0, 0), P(k, 2 * math.sqrt(2) * k); close(dist(foot, top), 3 * k, "length"); W = 196; F1 = W / (4 * math.sqrt(2)); s = .5; m = mid(foot, top)
    still(f, [(foot, (F1, W)), (top, (-F1, 0)), (m, (0, -W))]); f.ground(P(-70, 0), P(k, 0)); f.ground(P(k, 0), P(k, 285)); f.seg(foot, top, w=5, color="#8d6e63")
    f.arrow(foot, add(foot, (0, W * s)), color=BLUE); f.tex(P(-12, W * s), "*N*", color=BLUE, anchor="end"); f.arrow(foot, add(foot, (F1 * s * 2, 0)), color=ORANGE); f.tex(P(56, 14), "*f*", color=ORANGE, anchor="start"); f.arrow(top, add(top, (-F1 * s * 2, 0)), color=RED); f.tex(add(top, (-F1 * s * 2 - 8, 0)), "*F*_1", color=RED, anchor="end")
    f.arrow(m, add(m, (0, -W * s)), color=PURPLE); f.tex(add(m, (8, -W * s + 22)), "*W*", color=PURPLE, anchor="start"); f.dot(m); f.tex(P(-16, -12), "*A*"); f.dim(P(0, -26), P(k, -26), "1 m", off=-15); f.tex(add(m, (-20, 18)), "3 m", size=16, anchor="end")


@fig
def cube_lift(f):
    a, mg, F, s = 120, 1, .25, 92; x = a / 3; still(f, [(P(a, a), (0, F)), (P(a / 2, a / 2), (0, -mg)), (P(x, 0), (0, mg - F))]); f.ground(P(-60, 0), P(190, 0)); f.block(P(a / 2, 0), a, a)
    f.arrow(P(a, a), P(a, a + F * s * 1.0), color=RED); f.tex(P(a + 12, a + 18), "*F*", color=RED, anchor="start"); f.arrow(P(a / 2, a / 2), P(a / 2, a / 2 - mg * s), color=PURPLE); f.tex(P(a / 2 + 10, -36), "*mg*", color=PURPLE, anchor="start"); f.dot(P(a / 2, a / 2))
    f.arrow(P(x, 0), P(x, .75 * s), color=BLUE); f.tex(P(x - 8, 64), "*N*", color=BLUE, anchor="end"); f.tex(P(-14, 12), "*A*"); f.dim(P(0, -18), P(x, -18), "*x*", off=-14); f.dim(P(a + 46, 0), P(a + 46, a), "*a*", off=-14)


# ---------------------------------------------------------------- 6.9 to 6.12
@fig
def mi_table(f):
    cell = [(60 + 135 * (i % 4), -170 * (i // 4)) for i in range(8)]; names = ["ring", "ring", "rod", "disc", "disc", "hollow cylinder", "solid cylinder", "solid sphere"]
    I = ["*MR*^2", "½*MR*^2", "*Mℓ*^2/12", "½*MR*^2", "¼*MR*^2", "*MR*^2", "½*MR*^2", "⅖*MR*^2"]
    for i, (c, n, v) in enumerate(zip(cell, names, I)):
        c = P(*c); up, dn = add(c, (0, 62)), add(c, (0, -46))
        if i in (0, 3):
            axis(f, dn, up)
            if i: f.fill(ell(c, 46, 15), FILL_ORANGE)
            f.path(ell(c, 46, 15), color=INK if i else ORANGE, w=2 if i else 4); axis(f, c, up); f.dot(c)
        elif i in (1, 4): f.fill(ell(c, 38, 38), FILL_ORANGE) if i == 4 else None; f.path(ell(c, 38, 38), color=INK if i == 4 else ORANGE, w=2 if i == 4 else 4); axis(f, dn, up)
        elif i == 2: f.seg(add(c, (-48, 0)), add(c, (48, 0)), w=7, color=ORANGE); axis(f, dn, up)
        elif i in (5, 6):
            t, b = add(c, (0, 30)), add(c, (0, -30)); f.fill([add(b, (-26, 0)), add(b, (26, 0)), add(t, (26, 0)), add(t, (-26, 0))], FILL_ORANGE if i == 6 else "#ffffff"); f.fill(ell(b, 26, 8, 180, 360), FILL_ORANGE if i == 6 else "#ffffff"); f.fill(ell(t, 26, 8), FILL_ORANGE if i == 6 else "#ffffff")
            f.path(ell(t, 26, 8), color=INK, w=2); f.path(ell(b, 26, 8, 180, 360), color=INK, w=2); [f.seg(add(b, (x, 0)), add(t, (x, 0)), w=2) for x in (-26, 26)]; axis(f, add(c, (0, -56)) if i == 5 else add(c, (0, -38)), up)
        else: f.ball(c, 38); f.path(ell(c, 38, 11, 180, 360), color=GREY, w=1.5); axis(f, dn, up)
        f.tex(add(c, (0, -66)), n, size=16); f.tex(add(c, (0, -88)), v, color=RED)


@fig
def work_torque(f):
    c, r, a, da = P(0, 0), 130, 30, 22; body = [add(c, (x, y)) for x, y in ((-70, -60), (60, -80), (150, -10), (165, 100), (60, 150), (-60, 110))]
    f.poly(body, fill=FILL_GREY); p, q = along(c, a, r), along(c, a + da, r); f.seg(c, p, color=PURPLE); f.seg(c, q, color=PURPLE, dash="5 4", w=1.6); f.carc(c, r, a, a + da, color=GREEN, w=3); f.tex(add(mid(c, p), (6, -14)), "*r*", color=PURPLE)
    f.angle(c, a, a + da, "", expect=da, r=40); f.tex(along(c, a + da / 2, 60), "*dθ*", size=16); f.tex(along(c, a + da / 2 + 2, r + 22), "*r dθ*", color=GREEN); f.arrow(p, along(p, a + 22, 80), color=RED); f.vec(along(p, a + 22, 97), "F", color=RED)
    f.dot(c); f.tex(P(-14, -6), "*C*"); f.ball(p, 5); f.tex(add(p, (6, -18)), "*P*")


@fig
def flywheel(f):
    c, R = P(0, 0), 74; wheel(f, c, R); f.rope(P(R, 0), P(R, -110)); f.arrow(P(R, -60), P(R, -118), color=RED); f.tex(P(R + 12, -112), "*F* = 25 N", color=RED, anchor="start"); f.seg(c, P(-R, 0), color=PURPLE, w=1.8); f.tex(P(-34, 14), "20 cm", size=16, color=PURPLE)
    spin(f, c, R + 14, 120, 50, "*α*"); f.tex(P(0, -26), "20 kg")


@fig
def stool(f):
    for x0, arm, s in ((0, 78, 60), (270, 26, 250)):
        axis(f, P(x0, -70), P(x0, 190)); f.ground(P(x0 - 50, -60), P(x0 + 50, -60)); f.seg(P(x0, -60), P(x0, 0), w=5, color=GREY); f.fill(ell(P(x0, 0), 40, 10), FILL_GREY); f.path(ell(P(x0, 0), 40, 10), color=INK, w=2)
        f.poly([P(x0 - 16, 8), P(x0 + 16, 8), P(x0 + 20, 92), P(x0 - 20, 92)], fill=FILL_BLUE); f.ball(P(x0, 116), 20)
        for k in (1, -1):
            if arm > 40: f.seg(P(x0 + 18 * k, 84), P(x0 + arm * k, 84), w=6)
            else: f.path([P(x0 + 18 * k, 86), P(x0 + 38 * k, 58), P(x0 + 14 * k, 56)], color=INK, w=6)
            f.block(P(x0 + (arm if arm > 40 else 8) * k, 74 if arm > 40 else 46), 14, 22, fill=FILL_ORANGE)
        el = ell(P(x0, 160), 40, 11, 215, 215 + s); f.path(el, color=GREEN, w=2.6); d = dirto(el[-4], el[-1])
        for k in (1, -1): f.seg(along(el[-1], d + 180 + 28 * k, 10), el[-1], color=GREEN, w=2.6)
        f.tex(P(x0 + 52, 168), "small *ω*" if arm > 40 else "large *ω*", size=16, color=GREEN, anchor="start"); f.tex(P(x0, -88), "large *I*" if arm > 40 else "small *I*", size=16)


@fig
def theta_t(f):
    g = Graph(f, P(0, 0), 240, 150, (0, 4), (-1, 2)); g.axes("*t*", "*θ*"); fn = lambda t: -.8 + .62 * t; assert slope(fn, 1) > 0; g.curve(fn, 0, 4); g.ytick(0, "0")


@fig
def two_discs(f):
    axis(f, P(-40, 0), P(330, 0))
    for x, r, I, w, fl, d in ((60, 62, "*I*_1", "*ω*_1", FILL_ORANGE, 1), (210, 48, "*I*_2", "*ω*_2", FILL_BLUE, 1)):
        f.fill(ell(P(x, 0), 15, r), fl); f.fill([P(x, r), P(x + 16, r), P(x + 16, -r), P(x, -r)], fl); f.fill(ell(P(x + 16, 0), 15, r), fl); f.path(ell(P(x, 0), 15, r, 90, 270), color=INK, w=2); f.path(ell(P(x + 16, 0), 15, r), color=INK, w=2); f.seg(P(x, r), P(x + 16, r)); f.seg(P(x, -r), P(x + 16, -r)); f.dot(P(x + 16, 0))
        el = ell(P(x + 46, 0), 9, 26, -70, 70) ; f.path(el, color=GREEN, w=2.2); a = dirto(el[-4], el[-1]); [f.seg(along(el[-1], a + 180 + 28 * k, 10), el[-1], color=GREEN, w=2.2) for k in (1, -1)]
        f.tex(P(x + 76, 22), w, color=GREEN); f.tex(P(x + 8, -r - 18), I)
    f.arrow(P(-30, 0), P(30, 0), color=RED); f.arrow(P(320, 0), P(280, 0), color=RED)


# ---------------------------------------------------------------- Going further
def halfring(c, r, r2, n=60): return [along(c, 180 * i / n, r) for i in range(n + 1)] + [along(c, 180 - 180 * i / n, r2) for i in range(n + 1)]
@fig
def half_ring(f):
    R = 120
    c = P(0, 0); f.path([along(c, 3 * i, R) for i in range(61)], color=ORANGE, w=4); f.path([along(c, 58 + i, R) for i in range(9)], color=RED, w=8); f.seg(c, along(c, 62, R), color=PURPLE, w=1.8); f.angle(c, 0, 62, "θ", expect=62, r=26, color=INK)
    p = along(c, 62, R); f.tex(add(p, (20, 12)), "*dm*", color=RED); f.seg(p, P(p[0], 0), color=GREY, dash="5 4", w=1.6); f.tex(P(p[0] + 8, 46), "*y*", anchor="start"); y = 2 * R / math.pi; close(area(lambda t: R * math.sin(t), 0, math.pi) / math.pi, y, "half ring")
    f.dot(P(0, y), color=RED); f.tex(P(-14, y), "C", color=RED, bold=True)
    c = P(290, 0); f.fill([along(c, 3 * i, R) for i in range(61)], FILL_BLUE); f.fill(halfring(c, 66, 56), FILL_RED); f.path([along(c, 3 * i, R) for i in range(61)] + [along(c, 0, R)], color=INK, w=2); f.seg(c, along(c, 140, 61), color=PURPLE, w=1.8); f.tex(along(c, 140, 32), "*r*", color=PURPLE, halo=True)
    y = 4 * R / (3 * math.pi); close(area(lambda r: 2 * r / math.pi * 2 * r / R ** 2, 0, R), y, "half disc"); f.dot(add(c, (0, y)), color=RED); f.tex(add(c, (16, y)), "C", color=RED, bold=True)
    for x0 in (0, 290): f.arrow(P(x0 - 132, 0), P(x0 + 132, 0), w=1.8, head=9); f.arrow(P(x0, 0), P(x0, 146), w=1.8, head=9); f.tex(P(x0 + 130, -14), "*x*"); f.tex(P(x0 + 13, 148), "*y*")


@fig
def boat(f):
    k = 62; Lb, mp, mb = 4, 60, 180; d = mp * Lb / (mp + mb); close(d, 1, "shift"); cs = []
    for y, left, px in ((110, 0, 0), (0, -d, Lb - d)):
        x0 = left * k; f.poly([P(x0 - 6, y), P(x0 + Lb * k + 6, y), P(x0 + Lb * k - 16, y - 26), P(x0 + 16, y - 26)], fill="#d7ccc8"); q = P(px * k, y); f.ball(add(q, (0, 46)), 8); f.seg(add(q, (0, 38)), add(q, (0, 16)), w=4); f.seg(add(q, (0, 16)), add(q, (-6, 0)), w=3); f.seg(add(q, (0, 16)), add(q, (6, 0)), w=3)
        cs.append((mp * px + mb * (left + Lb / 2)) / (mp + mb)); f.seg(P(-90, y - 14), P(x0, y - 14), color=BLUE, w=1.4, dash="8 5"); f.seg(P(x0 + Lb * k, y - 14), P(300, y - 14), color=BLUE, w=1.4, dash="8 5"); m = P((left + Lb / 2) * k, y - 12); f.dot(m); f.tex(add(m, (16, 0)), "*B*", size=16)
    close(cs[0], cs[1], "CM at rest"); f.seg(P(cs[0] * k, 170), P(cs[0] * k, -40), color=RED, w=1.8, dash="6 4"); f.tex(P(cs[0] * k, 182), "CM of boat and person", color=RED, size=16)
    f.dim(P(-d * k, -44), P(0, -44), "*d*", off=-14); f.seg(P(0, 80), P(0, -50), color=GREY, w=1.2, dash="3 4"); f.open_arrow(P(60, 16), P(140, 16)); f.dim(P(0, 152), P(Lb * k, 152), "", off=12); f.tex(P(205, 164), "4 m", size=16)


@fig
def perpendicular(f):
    pr = lambda *p: iso(*p, 1.15); f.fill([pr(x, y, 0) for x, y in ((-50, -70), (120, -50), (140, 60), (70, 150), (-40, 120))], FILL_BLUE); f.path([pr(x, y, 0) for x, y in ((-50, -70), (120, -50), (140, 60), (70, 150), (-40, 120), (-50, -70))], color=INK, w=2)
    O = pr(0, 0, 0)
    for q, s in (((165, 0, 0), "*x*"), ((0, 185, 0), "*y*"), ((0, 0, 130), "*z*")): f.arrow(O, pr(*q), w=1.8, head=9); f.tex(along(pr(*q), dirto(O, pr(*q)), 13), s)
    x, y = 84, 100; p = pr(x, y, 0); f.seg(pr(x, 0, 0), p, color=GREY, dash="5 4", w=1.8); f.seg(pr(0, y, 0), p, color=GREY, dash="5 4", w=1.8); f.seg(O, p, color=RED); f.ball(p, 6); f.tex(add(p, (14, -10)), "*m*")
    f.tex(add(mid(pr(x, 0, 0), p), (-4, -14)), "*y*"); f.tex(add(mid(pr(0, y, 0), p), (14, 2)), "*x*"); f.tex(add(mid(O, p), (13, 4)), "*r*", color=RED); f.tex(add(O, (-14, 4)), "*O*")


@fig
def parallel(f):
    O, C, q = P(0, 0), P(130, 18), P(196, 92); f.path([add(C, (95 * cos(t) * (1 + .12 * cos(2 * t + 40)), 80 * sin(t) * (1 + .1 * sin(3 * t)))) for t in range(0, 361, 5)], color=INK, w=2); f.fill([add(C, (95 * cos(t) * (1 + .12 * cos(2 * t + 40)), 80 * sin(t) * (1 + .1 * sin(3 * t)))) for t in range(0, 361, 5)], "#fff3e0")
    f.arrow(O, C, color=PURPLE); f.vec(add(mid(O, C), (-6, 18)), "d", color=PURPLE); f.arrow(C, q, color=ORANGE); f.tex(add(mid(C, q), (13, -12)), "*r*′", color=ORANGE); f.arrow(O, q, color=GREEN, w=1.8, dash="6 4")
    for p, s, d in ((O, "*O*, new axis", (0, -18)), (C, "C", (8, -16))): f.dot(p, color=RED if s == "C" else INK); f.tex(add(p, d), s, color=RED if s == "C" else INK, bold=s == "C", size=16)
    f.ball(q, 6); f.tex(add(q, (16, 4)), "*m*")


@fig
def slices(f):
    f.seg(P(-75, 0), P(75, 0), w=8, color=FILL_ORANGE); f.seg(P(32, 0), P(44, 0), w=8, color=RED); axis(f, P(0, -60), P(0, 70)); f.dim(P(0, 18), P(38, 18), "*x*", off=12); f.tex(P(38, -16), "*dx*", color=RED); f.dim(P(-75, -32), P(75, -32), "", off=-14); f.tex(P(26, -46), "*ℓ*")
    c = P(185, 0); f.ball(c, 62, fill=FILL_BLUE); f.fill([along(c, 6 * i, 42) for i in range(61)] + [along(c, 360 - 6 * i, 34) for i in range(61)], FILL_RED); f.circle(c, 42, color=RED); f.circle(c, 34, color=RED); f.dot(c); f.seg(c, along(c, 60, 38), color=PURPLE, w=1.8); f.tex(add(c, (2, 17)), "*r*", color=PURPLE, anchor="end")
    c, R, x = P(360, 0), 66, 34; y = math.sqrt(R * R - x * x); f.ball(c, R); f.fill(ell(add(c, (x, 0)), 9, y), FILL_RED); f.path(ell(add(c, (x, 0)), 9, y), color=RED, w=2); axis(f, P(280, 0), P(448, 0)); f.seg(c, add(c, (x, y)), color=PURPLE, w=1.8); f.seg(add(c, (x, 0)), add(c, (x, y)), color=GREEN, w=1.8); f.tex(add(c, (8, 34)), "*R*", color=PURPLE); f.tex(add(c, (x + 18, 22)), "*y*", color=GREEN); f.tex(add(c, (16, -14)), "*x*"); f.dot(c)


@fig
def heavy_pulley(f):
    a = 3; T1, T2 = 26, 35; close(T1 - 20, 2 * a, "2 kg"); close(50 - T2, 5 * a, "5 kg"); close(T2 - T1, 3 * a, "pulley"); c, R, s = P(0, 0), 50, 1.5; f.seg(P(0, 88), c, w=3); f.ground(P(-40, 88), P(40, 88), side=1); wheel(f, c, R, fill=FILL_GREY); f.tex(P(0, 22), "6 kg", size=16)
    for x, y, m, T, w, h, k in ((-R, -120, "2", T1, 40, 34, 1), (R, -170, "5", T2, 50, 46, -1)):
        f.rope(P(x, 0), P(x, y + h)); f.block(P(x, y), w, h, label=m + " kg"); f.arrow(P(x, 0), P(x, -T * s), color=RED); f.tex(P(x - 12 * k, -T * s + 8), "*T*_" + ("1" if k > 0 else "2"), color=RED, anchor="end" if k > 0 else "start")
        f.open_arrow(P(x - 40 * k, y + 5 if k > 0 else y + 40), P(x - 40 * k, y + 40 if k > 0 else y + 5)); f.tex(P(x - 54 * k, y + 22), "*a*", color=GREEN)
    spin(f, c, R + 12, 75, 22, "*α*")


@fig
def falling_rod(f):
    L, s = 170, 60; O = P(0, 0); f.ground(P(0, 34), P(0, -34), side=-1); f.block(P(L / 2, -5), L, 10); f.dot(O); f.tex(P(-18, 0), "*O*", anchor="end"); c = P(L / 2, 0); F = .25
    fbd(f, O, [Force("*F*", F, 90, color=RED, start=O, off=10, side=-14), Force("*Mg*", 1, 270, color=PURPLE, start=c)], s, net=(0, -.75)); f.dot(c); vel(f, P(L, -8), (0, -60), "3*g*/2", off=15); f.tex(P(L / 2, 20), "level, just let go", size=16)
    O = P(330, 60); f.ground(P(296, 60), P(364, 60), side=1); f.poly([P(325, 60), P(335, 60), P(335, 60 - L), P(325, 60 - L)]); f.dot(O); f.tex(P(313, 46), "*O*"); c = P(330, 60 - L / 2)
    fbd(f, O, [Force("5*Mg*/2", 2.5, 90, start=O, off=14), Force("*Mg*", 1, 270, color=PURPLE, start=c, off=-6, side=20)], 34, net=(0, 1.5)); f.dot(c); vel(f, P(325, 60 - L + 4), (-70, 0)); f.tex(P(380, -60), "vertical", size=16, anchor="start")


@fig
def topple(f):
    th = math.degrees(math.atan(.5)); s = Incline(f, P(0, 0), th, 300); b, h = 60, 120; c = s.at(170, h / 2); low = s.at(170 - b / 2); close(c[0], low[0], "vertical through the edge"); f.block(s.at(170), b, h, ang=th); f.angle(P(0, 0), 0, th, "θ", expect=th, r=44, lr=58, color=INK)
    mg = 74; f.arrow(c, add(c, (0, -mg)), color=PURPLE); f.tex(add(c, (8, -24)), "*Mg*", color=PURPLE, anchor="start"); f.seg(add(c, (0, -mg)), add(low, (0, -30)), color=GREY, dash="4 4", w=1.6); f.dot(c); f.dot(low, color=RED); f.tex(add(low, (-12, 14)), "edge", color=RED, anchor="end", size=16)
    q = s.at(200, h); f.dim(s.at(140, h + 12), s.at(200, h + 12), "*b*", off=13); f.dim(s.at(212, 0), s.at(212, h), "*h*", off=-14)


@fig
def rolling(f):
    c, R, V = P(0, 62), 62, 62; f.ground(P(-110, 0), P(230, 0)); wheel(f, c, R); w = V / R
    for a, r in ((90, R), (0, 0), (0, R), (180, R)):
        p = along(c, a, r); rel = mul(unit(a - 90), w * r); v = add((V, 0), rel); vel(f, p, v, {(90, R): "2*v*", (0, 0): "*v*"}.get((a, r)))
    b = add((V, 0), mul(unit(180), w * R)); close(math.hypot(*b), 0, "contact"); f.dot(P(0, 0), color=RED); f.tex(P(0, -22), "at rest", color=RED, size=16); spin(f, c, R * .55, 250, 130, None); f.tex(add(c, (-20, 2)), "*ω*", color=GREEN)


@fig
def roll_slope(f):
    th, R, Mg, k2 = 30, 44, 1, .5; a = sin(th) / (1 + k2); fr = k2 * a; s = Incline(f, P(0, 0), th, 290, "θ"); c, q = s.at(160, R), s.at(160); wheel(f, c, R); S = 92
    fbd(f, c, [Force("*Mg*", Mg, 270, color=PURPLE, start=c), Force("*N*", cos(th), th + 90, color=BLUE, start=q), Force("*f*", fr, th, color=ORANGE, start=q, off=12, side=-10)], S, net=mul(unit(th + 180), a)); acc = along(c, th + 90, R + 24); vel(f, acc, mul(unit(th + 180), 54), "*a*"); f.dot(q); spin(f, c, R * .62, 10, 80)


@fig
def pull_cylinder(f):
    c, R, h = P(0, 60), 60, 34; f.ground(P(-100, 0), P(200, 0)); wheel(f, c, R); x = math.sqrt(R * R - h * h); p = P(0, 60 + h); f.arrow(P(x, 60 + h), P(x + 80, 60 + h), color=RED); f.seg(p, P(x, 60 + h), color=GREY, dash="4 4", w=1.5); f.tex(P(x + 94, 60 + h), "*F*", color=RED)
    f.dim(c, p, "*h*", off=12); f.arrow(P(0, 0), P(52, 0), color=ORANGE); f.tex(P(64, 13), "*f*", color=ORANGE); f.seg(c, along(c, 215, R), color=PURPLE, w=1.8); f.tex(add(along(c, 215, R / 2), (8, -12)), "*R*", color=PURPLE); f.open_arrow(P(R + 28, 60), P(R + 84, 60)); f.tex(P(R + 97, 60), "*a*", color=GREEN)


@fig
def slide_roll(f):
    c, R = P(0, 50), 50; f.ground(P(-110, 0), P(190, 0)); wheel(f, c, R); vel(f, c, (95, 0), "*v*"); f.arrow(P(0, 0), P(-66, 0), color=ORANGE); f.tex(P(-72, 15), "*f* = *μ*_k*N*", color=ORANGE); spin(f, c, R + 13, 125, 65, "*α*")


@fig
def hinged_hit(f):
    O = P(0, 0); f.block(P(0, -180), 10, 180); f.ball(O, 6, fill=GREY); f.tex(P(16, 10), "pin", size=16, anchor="start"); p = P(-70, -172); f.ball(p, 9, fill=FILL_GREY); vel(f, P(-58, -172), (42, 0)); f.tex(P(-60, -150), "12 m/s", size=16, color=GREEN); f.tex(P(-82, -192), "0.5 kg", size=16); f.tex(P(14, -86), "3 kg, 1 m", size=16, anchor="start"); spin(f, O, 150, 278, 305, "*ω*", off=16)


@fig
def free_hit(f):
    L, k = 150, 110; v0 = 1; V, w = v0 / 4, 1.5 * v0 / L; close(L * L / 12 * 4 * w, v0 * L / 2, "L"); close(v0 ** 2, 4 * V ** 2 + 4 * L * L / 12 * w * w, "energy")
    f.block(P(0, -L / 2), 10, L); f.dot(P(0, 0)); f.ball(P(-100, L / 2 - 6), 9, fill=FILL_GREY); vel(f, P(-90, L / 2 - 6), (v0 * 70, 0)); f.tex(P(-56, L / 2 + 12), "*v*_0", color=GREEN); f.tex(P(-100, L / 2 - 28), "*m*"); f.tex(P(14, -40), "*M*, *ℓ*", anchor="start"); f.tex(P(-20, -100), "before", size=16)
    c = P(260, 0); f.seg(P(215, L / 2 + 6), P(215, -L / 2), color=GREY, dash="4 4", w=1.4); f.ball(P(200, L / 2 - 6), 9, fill=FILL_GREY); f.tex(P(184, L / 2 + 12), "at rest", size=16); a = 90 - 24; f.poly([add(along(c, a, L / 2 * s1), along(P(0, 0), a + 90, 5 * s2)) for s1, s2 in ((1, 1), (1, -1), (-1, -1), (-1, 1))], fill=FILL_ORANGE); f.dot(c); vel(f, c, (52, 0), "*V*"); spin(f, c, 58, 45, 12, "*ω*", off=14); f.tex(P(245, -100), "after", size=16)


# ---------------------------------------------------------------- practice and exercises
@fig
def cube_axes(f):
    a = 120; h = a / 2; pr = lambda x, y, z: iso(x, y, z); e = [(x, y) for x, y in ((1, -1), (1, 1), (-1, 1), (-1, -1))]
    for z in (-h, h):
        for (x1, y1), (x2, y2) in zip(e, e[1:] + e[:1]): hid = z < 0 and -1 in (x1, ) and -1 in (x2, ) or z < 0 and y1 == y2 == -1; f.seg(pr(x1 * h, y1 * h, z), pr(x2 * h, y2 * h, z), color=GREY if hid else INK, dash="5 4" if hid else None, w=1.6 if hid else 2.2)
    for x, y in e: hid = (x, y) == (-1, -1); f.seg(pr(x * h, y * h, -h), pr(x * h, y * h, h), color=RED if (x, y) == (1, 1) else GREY if hid else INK, dash="5 4" if hid else None, w=3.4 if (x, y) == (1, 1) else 1.6 if hid else 2.2)
    O = pr(0, 0, 0); f.dot(O)
    for q, s in (((155, 0, 0), "*x*"), ((0, 115, 0), "*y*"), ((0, 0, 120), "*z*")): f.arrow(O, pr(*q), color=GREY, w=1.8, head=9); f.tex(along(pr(*q), dirto(O, pr(*q)), 13), s)
    t, k = pr(0, 0, h), pr(h, h, h); close(math.hypot(h, h), a / math.sqrt(2), "half diagonal"); f.seg(t, k, color=PURPLE, w=2); f.tex(add(mid(t, k), (15, 14)), "*a*/√2", color=PURPLE, size=16, halo=True); f.tex(add(pr(h, h, -h), (4, -16)), "edge", color=RED, size=16)


@fig
def drums(f):
    R = 46; a, b = P(0, 0), P(3 * R, 0); close(dist(a, b), R + 2 * R, "touching"); wheel(f, a, R); wheel(f, b, 2 * R, fill=FILL_BLUE); spin(f, a, R * .62, 120, 300); spin(f, b, 2 * R * .7, 60, -80); f.tex(P(0, -R - 18), "*R*, *ω*"); f.tex(P(3 * R, -2 * R - 18), "2*R*, *ω*")
    f.arrow(P(R - 4, 0), P(R - 4, 64), color=RED); f.tex(P(R - 18, 66), "*F*", color=RED); f.arrow(P(R + 5, 0), P(R + 5, -64), color=RED); f.tex(P(R + 18, -72), "*F*", color=RED)


@fig
def struck_sphere(f):
    R = 60; c = P(0, R); h = 1.4 * R; f.ground(P(-150, 0), P(120, 0)); wheel(f, c, R); x = -math.sqrt(R * R - (h - R) ** 2); f.arrow(P(x - 70, h), P(x, h), color=RED); f.tex(P(x - 82, h), "*J*", color=RED); f.dim(P(x - 22, 0), P(x - 22, h), "*h*", off=12); f.seg(c, along(c, 320, R), color=PURPLE, w=1.8); f.tex(add(along(c, 320, R / 2), (8, 12)), "*R*", color=PURPLE)


@fig
def unwind(f):
    R = 50; c = P(0, 0); close(1 - 1 / 3, 2 / 3, "net"); f.ground(P(R - 34, 130), P(R + 34, 130), side=1); f.rope(P(R, 130), P(R, 0)); wheel(f, c, R); s = 75
    fbd(f, c, [Force("*T*", 1 / 3, 90, start=P(R, 22), off=-12, side=-16), Force("*Mg*", 1, 270, color=PURPLE, start=c)], s * 1.2, net=(0, -2 / 3)); f.open_arrow(P(-R - 22, 20), P(-R - 22, -36)); f.tex(P(-R - 36, -8), "*a*", color=GREEN); spin(f, c, R * .6, 125, 235)


@fig
def hole_string(f):
    O = P(0, 0); f.fill([P(-190, -50), P(150, -50), P(200, 60), P(-140, 60)], "#efebe9"); f.path([P(-190, -50), P(150, -50), P(200, 60), P(-140, 60), P(-190, -50)], color=INK, w=2); f.path(ell(O, 110, 34), color=GREY, dash="6 5", w=1.8); t = -40; p = P(110 * cos(t), 34 * sin(t)); f.rope(O, p); f.ball(O, 5, fill="#ffffff"); f.rope(P(0, -50), P(0, -110)); f.seg(P(0, -5), P(0, -50), color="#bcaaa4", dash="4 4", w=1.6); f.arrow(P(0, -100), P(0, -150), color=RED); f.tex(P(12, -142), "pull", color=RED, anchor="start", size=16)
    f.ball(p, 9); d = (-110 * sin(t), 34 * cos(t)); vel(f, p, mul(d, 62 / math.hypot(*d)), "*v*"); f.tex(add(mid(O, p), (-4, 14)), "*r*", color=PURPLE)


@fig
def spool(f):
    R, r = 66, 33; th = math.degrees(math.acos(r / R)); c = P(0, R); f.ground(P(-120, 0), P(190, 0)); f.ball(c, R, fill=FILL_GREY); f.ball(c, r); f.dot(c); q = along(c, th - 90, r); Pt = P(0, 0); close(dirto(Pt, q), th, "line through the contact point"); end = along(q, th, 120); f.rope(q, end); f.arrow(along(q, th, 70), end, color=RED); f.tex(along(end, th, 14), "*F*", color=RED)
    f.seg(Pt, q, color=RED, dash="5 4", w=1.6); f.angle(Pt, 0, th, "θ", expect=th, r=34, lr=48, color=INK); f.seg(c, q, color=PURPLE, w=2); f.tex(add(mid(c, q), (2, 12)), "*r*", color=PURPLE, size=16); f.seg(c, Pt, color=PURPLE, w=1.6); f.tex(P(-12, 22), "*R*", color=PURPLE); f.dot(Pt); f.tex(P(-12, -16), "*P*")


@fig
def ex_triangle(f):
    O, a, b, t = P(0, 0), 230, 160, 48; A, B = P(a, 0), along(O, t, b); f.poly([O, A, B], fill=FILL_BLUE); f.arrow(O, A, color=ORANGE); f.arrow(O, B, color=PURPLE); f.vec(P(a / 2, -18), "a", color=ORANGE); f.vec(add(mid(O, B), (-16, 10)), "b", color=PURPLE); D = P(B[0], 0); close(dist(B, D), b * sin(t), "height"); f.seg(B, D, color=GREEN, dash="6 4"); f.right(D, 0); f.tex(P(B[0] + 8, 46), "*b* sin *θ*", color=GREEN, anchor="start"); f.angle(O, 0, t, "θ", expect=t, r=30, lr=45, color=INK)


@fig
def ex_box(f):
    b, c, a = (95, 0, 0), (0, 190, 0), (-10, 45, 125); pr = lambda *v: iso(sum(x[0] for x in v), sum(x[1] for x in v), sum(x[2] for x in v)); O = pr((0, 0, 0))
    f.fill([O, pr(b), pr(b, c), pr(c)], FILL_BLUE, .7)
    for s in ((), (a,)):
        for p, q in (((), (b,)), ((b,), (b, c)), ((c,), (b, c)), ((), (c,))): hid = False; f.seg(pr((0, 0, 0), *s, *p), pr((0, 0, 0), *s, *q), color=GREY, w=1.6)
    for p in ((), (b,), (c,), (b, c)): f.seg(pr((0, 0, 0), *p), pr(a, *p), color=GREY, w=1.6)
    up = (0, 0, 175); assert b[0] * c[1] > 0 and sum(x * y for x, y in zip(a, up)) > 0
    f.arrow(O, pr(a), color=RED); f.arrow(O, pr(b), color=ORANGE); f.arrow(O, pr(c), color=PURPLE); f.arrow(O, pr(up), color=GREEN); f.vec(add(pr(a), (2, 16)), "a", color=RED); f.vec(add(pr(b), (-14, -6)), "b", color=ORANGE); f.vec(add(pr(c), (14, -4)), "c", color=PURPLE)
    for k, s in enumerate("b×c"): q = add(pr(up), (-18 + 18 * k, 15)); (f.tex(q, s, color=GREEN) if s == "×" else f.vec(q, s, color=GREEN))
    d = dirto(O, pr(a)); f.angle(O, d, 90, "", r=46); f.tex(along(O, (d + 90) / 2, 60), "*φ*", size=16); h = pr((0, 0, 125)); f.seg(h, pr(a), color=GREY, dash="4 4", w=1.4); f.dim(P(-16, 0), P(-16, 125), "*a* cos *φ*", off=44)


@fig
def ex_bar(f):
    k, t1, t2 = 80, math.degrees(math.asin(.6)), math.degrees(math.asin(.8)); T1, T2, W, d = .8, .6, 1, .72; A, B = P(0, 0), P(2 * k, 0); G = P(d * k, 0)
    still(f, [(A, (-T1 * sin(t1), T1 * cos(t1))), (B, (T2 * sin(t2), T2 * cos(t2))), (G, (0, -W))]); H1, H2 = 130, 90; p, q = P(-H1 * tan(t1), H1), P(2 * k + H2 * tan(t2), H2)
    f.rope(A, p); f.rope(B, q); f.block(P(k, -8), 2 * k, 8, fill=FILL_GREY); f.ground(P(p[0], 170), P(p[0], -70)); f.ground(P(q[0], -70), P(q[0], 170)); f.angle(p, 270, 270 + t1, "36.9°", expect=t1, r=30, lr=56, color=INK); f.angle(q, 270 - t2, 270, "53.1°", expect=t2, r=26, lr=50, color=INK)
    f.arrow(add(G, (0, -8)), add(G, (0, -64)), color=PURPLE); f.tex(add(G, (14, -62)), "*W*", color=PURPLE); f.dim(P(0, -26), P(G[0], -26), "*d*", off=-13); f.dim(P(0, 16), P(2 * k, 16), "2 m", off=13)


@fig
def ex_car(f):
    k, W = 150, 17640; F, B = 7350, 10290; a, b, g = P(0, 0), P(1.8 * k, 0), P(1.05 * k, 46); s = 92 / B; still(f, [(a, (0, F)), (b, (0, B)), (g, (0, -W))]); f.ground(P(-80, 0), P(370, 0))
    f.poly([P(-60, 22), P(330, 22), P(330, 62), P(285, 70), P(230, 112), P(105, 112), P(50, 70), P(-60, 58)], fill=FILL_ORANGE)
    for q in (a, b): f.ball(add(q, (0, 22)), 22, fill=FILL_GREY)
    f.dot(g); f.arrow(g, add(g, (0, -118)), color=PURPLE); f.tex(add(g, (12, -112)), "*W*", color=PURPLE, anchor="start"); f.tex(add(g, (14, 12)), "*G*"); f.arrow(a, add(a, (0, F * s)), color=RED); f.tex(P(0, F * s + 14), "*F*", color=RED); f.arrow(b, add(b, (0, B * s)), color=RED); f.tex(P(b[0] + 2, B * s + 14), "*B*", color=RED); f.dim(P(0, -88), P(g[0], -88), "1.05 m", off=-15); f.dim(P(0, -116), P(b[0], -116), "1.8 m", off=-15); f.tex(P(-66, 86), "front", size=16, anchor="middle")


@fig
def ex_hole(f):
    R = 100; O, H = P(0, 0), P(R / 2, 0); G = com([(4, O), (-1, H)]); close(G[0], -R / 6, "CM"); f.ball(O, R, fill=FILL_BLUE); f.ball(H, R / 2, fill="#ffffff"); f.seg(P(-R - 20, 0), P(R + 20, 0), color=GREY, dash="5 4", w=1.4); f.dot(O); f.tex(P(-6, -17), "*O*"); f.dot(H); f.dot(G, color=RED); f.tex(add(G, (-2, 16)), "G", color=RED, bold=True); f.dim(P(0, -20), P(R / 2, -20), "", off=-13); f.tex(P(34, -34), "*R*/2", size=16); f.seg(O, along(O, 235, R), color=PURPLE, w=1.8); f.tex(add(along(O, 235, 62), (-14, 8)), "*R*", color=PURPLE)


# ---------------------------------------------------------------- tests
@fig
def t_beam(f):
    L = 220; f.ground(P(0, -50), P(0, 170), side=1); f.block(P(L / 2, -6), L, 12); f.ball(P(0, 0), 5, fill=GREY); top = P(0, L * tan(30)); f.rope(P(L, 6), add(top, (0, 6))); f.angle(P(L, 6), 150, 180, "30°", expect=30, r=44, lr=64, color=INK); f.rope(P(L, -6), P(L, -50)); f.block(P(L, -86), 50, 36, fill=FILL_BLUE); f.tex(P(L, -68), "15 kg", size=16); f.tex(P(100, -22), "10 kg, 2 m", size=16); f.tex(P(128, 76), "*T*", color=RED)


@fig
def t_table(f):
    f.poly([P(-200, 0), P(0, 0), P(0, -14), P(-200, -14)], fill="#d7ccc8"); f.seg(P(-180, -14), P(-180, -120), w=4); c = P(22, 0); R = 24; f.seg(P(0, -7), c, w=3); f.ball(c, R, fill=FILL_GREY); f.dot(c); f.block(P(-140, 0), 60, 46, label="4 kg"); f.rope(P(-110, 24), P(22, 24)); f.rope(P(46, 0), P(46, -70)); f.block(P(46, -116), 54, 46, fill=FILL_BLUE, label="6 kg"); f.tex(P(56, 26), "4 kg disc", size=16, anchor="start")


@fig
def t_cube(f):
    a = 130; f.ground(P(-90, 0), P(a + 60, 0)); f.block(P(a / 2, 0), a, a); f.arrow(P(-70, 92), P(0, 92), color=RED); f.tex(P(-82, 92), "*F*", color=RED); f.dim(P(-24, 0), P(-24, 92), "*h*", off=12); f.dim(P(0, a + 14), P(a, a + 14), "0.6 m", off=13); f.tex(P(a + 24, 14), "*μ*_s = 0.6", size=16, anchor="start")


@fig
def t_hole(f):
    k = 17; O, H = P(0, 0), P(3 * k, 0); f.ball(O, 6 * k, fill=FILL_BLUE); f.ball(H, 2 * k, fill="#ffffff"); f.dot(O); f.tex(P(-12, -12), "*O*"); f.dot(H); f.dim(P(0, 48), P(3 * k, 48), "3 cm", off=13); f.seg(H, P(3 * k, 48), color=GREY, dash="3 4", w=1.3); f.seg(O, P(0, 48), color=GREY, dash="3 4", w=1.3); f.seg(O, along(O, 215, 6 * k), color=PURPLE, w=1.8); f.tex(add(along(O, 215, 3 * k), (14, -16)), "6 cm", color=PURPLE, size=16); f.seg(H, along(H, 300, 2 * k), color=PURPLE, w=1.8); f.tex(P(3 * k + 2, -50), "2 cm", color=PURPLE, size=16)


@fig
def t_ice(f):
    c, R = P(0, 0), 62; wheel(f, c, R, fill=FILL_BLUE); f.rope(P(0, R), P(100, R)); f.arrow(P(100, R), P(160, R), color=RED); f.tex(P(176, R), "*F*", color=RED); f.tex(P(0, -20), "2 kg", size=16); f.tex(P(0, -R - 18), "seen from above", size=16)


@fig
def t_plank(f):
    f.ground(P(-60, -18), P(400, -18)); f.block(P(160, -18), 320, 18, fill="#d7ccc8"); wheel(f, P(130, 46), 46); f.tex(P(130, 64), "3 kg", size=16); f.tex(P(40, 14), "4 kg", size=16); f.arrow(P(320, -9), P(380, -9), color=RED); f.tex(P(368, 10), "10 N", color=RED)


@fig
def t_step(f):
    R, h = 75, 21; close(h / R, .14 / .5, "step"); x = math.sqrt(R * R - (R - h) ** 2); f.ground(P(-160, 0), P(x + 46, 0)); f.ground(P(x + 46, h), P(x + 150, h)); f.seg(P(x + 46, 0), P(x + 46, h), w=2.4); c = P(0, R); wheel(f, c, R); vel(f, c, (110, 0), "*v*"); f.seg(c, along(c, 230, R), color=PURPLE, w=1.8); f.tex(add(along(c, 230, R / 2), (-14, 8)), "*R*", color=PURPLE); f.dim(P(x + 60, 0), P(x + 60, h), "", off=-12); f.tex(P(x + 78, 8), "*h*")


@fig
def t_loop(f):
    r = 56; h = 190; ps = [P(-280 + 210 * (i / 40), h * (1 - i / 40) ** 2) for i in range(41)]; f.path(ps + [P(0, 0)], color=INK, w=3); f.path([along(P(0, r), -90 + 6 * i, r) for i in range(61)], color=BLUE, w=3); f.path([P(0, 0), P(120, 0)], color=BLUE, w=3); f.ball(add(ps[0], (8, 6)), 8); f.dot(P(0, r)); f.seg(P(0, r), P(r, r), color=PURPLE, w=1.8); f.tex(P(r / 2, r + 12), "*r*", color=PURPLE); f.dim(P(-300, 0), P(-300, h), "*h*", off=12); f.seg(P(-310, 0), P(-70, 0), color=GREY, dash="5 4", w=1.4); f.tex(P(-150, 110), "rough", size=16); f.tex(P(84, 110), "smooth", size=16, color=BLUE)


@fig
def t_rod(f):
    O = P(0, 0); L = 200; f.ground(P(0, 34), P(0, -34), side=-1); f.seg(O, P(L, 0), color=GREY, dash="6 4", w=1.6); n = unit(60); a = -30; f.poly([add(O, mul(n, 5)), add(along(O, a, L), mul(n, 5)), add(along(O, a, L), mul(n, -5)), add(O, mul(n, -5))]); f.dot(O); f.tex(P(-18, 0), "*O*", anchor="end"); f.angle(O, 330, 0, "30°", expect=30, r=50, lr=72, color=INK); f.dot(along(O, a, L / 2)); f.tex(add(along(O, a, L / 2), (-14, -18)), "40 N", size=16)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_6: {len(FIGS)} figures ok")
