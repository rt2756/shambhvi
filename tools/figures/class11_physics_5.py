"""Figures for class 11 physics Ch 5, Work, Energy and Power. Forces are drawn to scale and their sum is asserted
against m*a (phys.fbd); shaded areas are integrated and asserted against the work quoted; velocity arrows in the
collision figures are asserted to conserve momentum, and kinetic energy when the collision is elastic."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/5")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin = lambda a: math.sin(d2r(a))
cos = lambda a: math.cos(d2r(a))
def comp(v, a): return v * cos(a), v * sin(a)


@fig
def dot_product(f):
    A, B, th = 150, 140, 50
    for k, name in enumerate(("B onto A", "A onto B")):
        o = P(260 * k, 0); a, b = add(o, (A, 0)), along(o, th, B)
        if k == 0:
            foot = P(b[0], 0); close(dist(o, foot), B * cos(th), "projection of B")
            f.seg(b, foot, color=GREY, dash="5 4"); f.right(foot, 90, s=10, color=GREY)
            f.seg(o, foot, color=ORANGE, w=7); f.tex(P(foot[0] / 2, -18), "*B* cos θ", color=ORANGE)
        else:
            foot = along(o, th, A * cos(th)); close(dist(a, foot), A * sin(th), "projection of A")
            f.seg(a, foot, color=GREY, dash="5 4"); f.right(foot, th + 180, s=10, color=GREY)
            f.seg(o, foot, color=ORANGE, w=7); f.tex(along(along(o, th, A * cos(th) / 2), th + 90, 34), "*A* cos θ", color=ORANGE)
        f.arrow(o, a, color=BLUE); f.arrow(o, b, color=RED)
        f.vec(add(a, (14, 0)), "A", color=BLUE); f.vec(along(b, th, 15), "B", color=RED)
        f.angle(o, 0, th, "", expect=th, r=26, color=INK); f.tex(along(o, th / 2, 40), "θ")


@fig
def work_angle(f):
    f.ground(P(-50, 0), P(340, 0))
    c = f.block(P(0, 0), 56, 40)
    f.poly([P(212, 0), P(268, 0), P(268, 40), P(212, 40)], fill="#ffffff", color=GREY)
    th, F = 35, 110
    s = P(28, 20); t = along(s, th, F)
    f.arrow(s, t, color=RED); f.vec(along(t, th, 14), "F", color=RED)
    f.seg(t, P(t[0], s[1]), color=GREY, dash="5 4"); f.arrow(s, P(t[0], s[1]), color=ORANGE)
    f.tex(P(t[0] + 10, s[1] - 1), "*F* cos θ", color=ORANGE, anchor="start")
    f.angle(s, 0, th, "", expect=th, r=30, color=INK); f.tex(along(s, th / 2, 44), "θ")
    f.open_arrow(P(0, -28), P(240, -28)); f.tex(P(120, -44), "displacement *d*", color=GREEN)


@fig
def work_signs(f):
    for k, (a, cap, sub) in enumerate(((40, "*W* > 0", "gives energy"), (90, "*W* = 0", "gives none"), (140, "*W* < 0", "takes energy"))):
        x = 175 * k; f.ground(P(x - 68, 0), P(x + 68, 0)); c = f.block(P(x, 0), 44, 32)
        f.arrow(c, along(c, a, 72), color=RED); f.tex(along(c, a, 86), "*F*", color=RED)
        f.open_arrow(P(x - 34, -26), P(x + 34, -26)); f.tex(P(x + 46, -26), "*d*", color=GREEN)
        f.tex(P(x, -54), cap, bold=True); f.tex(P(x, -76), sub, size=16)


@fig
def area_strips(f):
    F = lambda x: 2.2 + 1.1 * math.sin(0.9 * x - 0.6)
    a, b, n = 0.8, 5.2, 11; dx = (b - a) / n
    for k in range(2):
        g = Graph(f, P(0, -235 * k), 330, 150, (0, 6), (0, 4))
        if k == 0:
            tot = 0
            for i in range(n):
                x = a + i * dx; tot += F(x + dx / 2) * dx
                q = [g.at(x, 0), g.at(x + dx, 0), g.at(x + dx, F(x + dx / 2)), g.at(x, F(x + dx / 2))]
                f.poly(q, fill="#90caf9" if i == 4 else "#e3f2fd", color=BLUE)
            assert abs(tot - area(F, a, b)) < 0.01 * tot
            f.seg(g.at(a + 4.5 * dx, 3.1), g.at(3.3, 3.95), color=GREY, w=1.4)
            f.tex(add(g.at(3.4, 4.1), (0, 0)), "one strip: Δ*W* = *F*(*x*) Δ*x*", anchor="start", size=16)
        else:
            g.axes("", ""); g.shade(F, a, b); f.seg(g.at(a, 0), g.at(a, F(a)), w=1.6); f.seg(g.at(b, 0), g.at(b, F(b)), w=1.6)
            f.tex(g.at(3, 1.1), "area = total work *W*")
        g.axes("*x*", "*F*(*x*)"); g.curve(F, 0.3, 5.7, color=RED)
        g.xtick(a, "*x*_i"); g.xtick(b, "*x*_f")


@fig
def trunk_graph(f):
    F = lambda x: 100 if x <= 10 else 100 - 5 * (x - 10)
    close(area(F, 0, 10), 1000, "flat part"); close(area(F, 10, 20), 750, "sloping part")
    g = Graph(f, P(0, 0), 300, 210, (0, 20), (-65, 110)); g.axes("*x* (m)", "*F* (N)")
    g.shade(F, 0, 20, n=200); g.shade(lambda x: -50, 0, 20, color=FILL_RED)
    f.path([g.at(0, 100), g.at(10, 100), g.at(20, 50)], color=BLUE); f.seg(g.at(20, 0), g.at(20, 50), color=BLUE, w=1.6)
    f.seg(g.at(0, -50), g.at(20, -50), color=RED, w=2.6); f.seg(g.at(20, 0), g.at(20, -50), color=RED, w=1.6)
    g.vline(10, 0, 100)
    f.tex(g.at(5, 50), "1000 J"); f.tex(g.at(14.6, 38), "750 J"); f.tex(g.at(10, -35), "friction: −1000 J", color=RED)
    for y in (100, 50, -50): g.ytick(y, str(y).replace("-", "−"))
    g.xtick(10, "10", dx=13); g.xtick(20, "20", dx=13)


@fig
def drop_energy(f):
    H = 210; f.fill([P(-90, 0), P(0, 0), P(0, H), P(-90, H)], FILL_GREY)
    f.seg(P(-90, H), P(0, H), w=2.4); f.seg(P(0, H), P(0, 0), w=2.4); f.ground(P(-90, 0), P(400, 0))
    h, L = 90, 190
    f.tex(P(250, H + 44), "energy of the ball", size=16)
    f.seg(P(26, H), P(26, 12), color=GREY, dash="4 5")
    for y, v in ((H, "*v* = 0"), (h, "*v*_h"), (12, "*v*_f")):
        f.ball(P(26, y), 10); f.tex(P(46, y), v, anchor="start")
        y0 = 0 if y == 12 else y; pe = L * y0 / H; x = 130
        if pe: f.poly([P(x, y - 11), P(x + pe, y - 11), P(x + pe, y + 11), P(x, y + 11)], fill=FILL_ORANGE)
        if pe < L: f.poly([P(x + pe, y - 11), P(x + L, y - 11), P(x + L, y + 11), P(x + pe, y + 11)], fill=FILL_BLUE)
        if pe: f.tex(P(x + pe / 2, y), "*U*")
        if pe < L: f.tex(P(x + (pe + L) / 2, y), "*K*")
    f.dim(P(345, 0), P(345, h), "*h*", off=-14); f.dim(P(380, 0), P(380, H), "*H*", off=-14)


@fig
def vertical_circle(f):
    R, s = 130, 20; o = P(0, 0); f.circle(o, R, color=GREY, w=1.8, dash="6 5"); f.dot(o); f.tex(P(-14, 0), "*O*")
    A, B, C = P(0, -R), P(R, 0), P(0, R)
    f.seg(o, A, color="#6d4c41", w=1.6); f.seg(o, B, color="#6d4c41", w=1.6); f.seg(o, C, color="#6d4c41", w=1.6, dash="3 4")
    f.tex(P(-12, 62), "*L*")
    for p in (A, B, C): f.ball(p, 9)
    # v^2/(gL) is 5, 3, 1 at A, B, C, so T/mg = 6, 3, 0
    fbd(f, A, [Force("", 6, 90), Force("*mg*", 1, 270, color=PURPLE)], s, net=(0, 5)); f.tex(P(12, -56), "*T*_A = 6*mg*", color=RED, anchor="start")
    fbd(f, B, [Force("", 3, 180), Force("*mg*", 1, 270, color=PURPLE)], s, net=(-3, -1)); f.tex(P(62, 17), "*T*_B = 3*mg*", color=RED)
    fbd(f, C, [Force("*mg*", 1, 270, color=PURPLE, off=-8, side=24)], s, net=(0, -1)); f.tex(P(-16, R - 26), "*T*_C = 0", color=RED, anchor="end")
    q = 24
    f.open_arrow(P(14, -R), P(14 + q * math.sqrt(5), -R)); f.tex(P(78, -R - 2), "*v*_0", color=GREEN, anchor="start")
    f.open_arrow(P(R, 12), P(R, 12 + q * math.sqrt(3))); f.tex(P(R + 16, 46), "*v*_B", color=GREEN)
    f.open_arrow(P(-12, R), P(-12 - q, R)); f.tex(P(-52, R + 2), "*v*_C", color=GREEN)
    f.tex(P(-16, -R - 14), "*A*", bold=True); f.tex(P(R + 20, -8), "*B*", bold=True); f.tex(P(0, R + 24), "*C*", bold=True)


@fig
def spring_states(f):
    for k, (x, cap) in enumerate(((0, "*x* = 0,  *F*_s = 0"), (55, "*x* > 0,  *F*_s < 0"), (-55, "*x* < 0,  *F*_s > 0"))):
        y = -115 * k; f.ground(P(0, y), P(0, y + 62), side=1); f.ground(P(0, y), P(370, y))
        e = 170 + x; f.spring(P(0, y + 22), P(e, y + 22)); f.block(P(e + 24, y), 48, 44)
        if x:
            f.arrow(P(e, y + 22) if x > 0 else P(e + 48, y + 22), P(e - x if x > 0 else e + 48 - x, y + 22), color=RED)
            f.tex(P(e - x / 2 if x > 0 else e + 48 - x + 14, y + (45 if x > 0 else 22)), "*F*_s", color=RED)
            f.open_arrow(P(170, y - 30), P(e, y - 30)); f.tex(P(170 + x / 2, y - 46), "*x*", color=GREEN)
        f.tex(P(368, y + 30), cap, anchor="end", size=16) if x <= 0 else f.tex(P(368, y + 58), cap, anchor="end", size=16)
    f.seg(P(170, 70), P(170, -268), color=GREY, dash="5 4", w=1.4)


@fig
def spring_work(f):
    k, xm = 1.0, 2.0; Fs = lambda x: -k * x
    close(area(Fs, 0, xm), -0.5 * k * xm ** 2, "spring work")
    g = Graph(f, P(0, 0), 300, 220, (-2.6, 2.6), (-2.6, 2.6)); g.axes("*x*", "*F*_s")
    g.shade(Fs, 0, xm, color=FILL_RED); g.curve(Fs, -2.4, 2.4, color=RED); g.vline(xm, 0, -xm, color=RED)
    f.tex(add(g.at(xm, 0), (0, 15)), "*x*_m"); f.tex(g.at(2.15, -1.2), "area = −½ *kx*_m^2", anchor="start", color=RED)
    f.tex(g.at(-1.6, 2.3), "*F*_s = −*kx*", color=RED, anchor="start")


@fig
def spring_energy(f):
    U = lambda x: x * x; K = lambda x: 1 - x * x
    g = Graph(f, P(0, 0), 320, 200, (-1.25, 1.25), (0, 1.25)); g.axes("*x*", "energy")
    g.hline(1, -1.15, 1.15, color=INK, dash=None, w=2.2); g.curve(U, -1.08, 1.08, color=ORANGE); g.curve(K, -1, 1, color=BLUE)
    g.vline(0.45, 0, 1)
    f.tex(g.at(1.18, 1.0), "*E* = *K* + *U*", anchor="start"); f.tex(g.at(1.12, 1.19), "*U* = ½ *kx*^2", color=ORANGE, anchor="start")
    f.tex(g.at(-0.36, 0.72), "*K*", color=BLUE)
    for x in (-1, 1): f.dot(g.at(x, 1)); f.dot(g.at(x, 0))
    g.xtick(-1, "−*x*_m"); g.xtick(1, "*x*_m"); f.tex(g.at(0.52, 0.10), "*U*", color=ORANGE, anchor="start"); f.tex(g.at(0.49, 0.45), "*K*", color=BLUE, anchor="start")


@fig
def spring_friction(f):
    f.ground(P(0, 0), P(0, 110), side=1); f.ground(P(0, 0), P(330, 0))
    c = P(170, 34); f.spring(P(0, 34), P(130, 34)); f.block(P(170, 0), 80, 68)
    # units of 10^3 N, drawn at x = 1 m while the car still moves left: spring 6.25, friction 5, weight = normal = 10
    s = 7
    fbd(f, c, [Force("*N*", 10, 90), Force("*mg*", 10, 270), Force("*kx*", 6.25, 0, start=P(210, 48), off=18), Force("*f* = μ*mg*", 5, 0, color=ORANGE, start=P(210, 12), off=48)], s, net=(11.25, 0))
    f.open_arrow(P(150, 124), P(90, 124)); f.tex(P(72, 124), "*v*", color=GREEN)


@fig
def collision_energy(f):
    # equal masses, one at rest, ideal spring between them: K = 1/2 + 1/2 cos^2, U = 1/2 sin^2 of the total during contact
    K = lambda t: 1 if not 2 <= t <= 5 else 0.5 + 0.5 * math.cos(math.pi * (t - 2) / 3) ** 2
    U = lambda t: 1 - K(t)
    close(K(3.5), 0.5, "least K")
    g = Graph(f, P(0, 0), 330, 180, (0, 7), (0, 1.2)); g.axes("*t*", "energy")
    f.fill([g.at(2, 0), g.at(5, 0), g.at(5, 1.12), g.at(2, 1.12)], "#f5f5f5")
    f.tex(g.at(3.5, 1.19), "in contact", size=16); g.hline(1, 0, 7, color=INK, dash="6 4", w=1.6)
    g.curve(K, 0, 7, n=280, color=BLUE); g.curve(U, 0, 7, n=280, color=ORANGE)
    f.tex(g.at(1, 0.87), "*K*", color=BLUE); f.tex(g.at(1, 0.11), "*U*", color=ORANGE); f.tex(g.at(7.1, 1), "*K* + *U*", anchor="start")


@fig
def collision_2d(f):
    u, t1, t2 = 100, 53.13, 36.87; v1, v2 = u * cos(t1), u * sin(t1)
    close(v1 * cos(t1) + v2 * cos(t2), u, "x momentum", 0.01); close(v1 * sin(t1), v2 * sin(t2), "y momentum", 0.01); close(v1 ** 2 + v2 ** 2, u * u, "energy", 0.5)
    f.seg(P(-170, 0), P(150, 0), color=GREY, dash="5 5", w=1.4)
    f.ball(P(-150, 0), 13, label=None); f.arrow(P(-137, 0), P(-137 + u, 0), color=GREEN); f.tex(P(-100, 19), "*u*", color=GREEN)
    f.tex(P(-150, -28), "*m*_1"); f.ball(P(0, 0), 13, fill="#ffffff", color=GREY); f.tex(P(-6, -30), "*m*_2 at rest", anchor="end")
    for a, v, n, c in ((t1, v1, "1", FILL_ORANGE), (-t2, v2, "2", FILL_BLUE)):
        p = along(P(0, 0), a, 88); f.seg(P(0, 0), p, color=GREY, dash="3 4", w=1.4); f.ball(p, 13, fill=c)
        f.arrow(along(p, a, 13), along(p, a, 13 + v), color=GREEN); f.tex(along(p, a, 31 + v), f"*v*_{n}", color=GREEN)
        f.tex(along(p, a + (90 if a > 0 else -90), 30), f"*m*_{n}")
    f.angle(P(0, 0), 0, t1, "", expect=t1, r=32, color=INK); f.angle(P(0, 0), -t2, 0, "", expect=t2, r=38, color=INK)
    f.tex(along(P(0, 0), t1 / 2, 50), "θ_1"); f.tex(along(P(0, 0), -t2 / 2, 56), "θ_2")


# ---------------------------------------------------------------- Going further
@fig
def pe_curve(f):
    U = lambda x: x ** 3 - 6 * x * x + 9 * x
    close(slope(U, 1), 0, "hilltop", 1e-6); close(slope(U, 3), 0, "bottom", 1e-6); close(U(2), 2, "left turn"); close(U(2 + math.sqrt(3)), 2, "right turn", 1e-9)
    g = Graph(f, P(0, 0), 340, 220, (0, 4.2), (-0.5, 5)); g.axes("*x* (m)", "*U* (J)")
    f.fill(g.pts(lambda x: 2, 2, 2 + math.sqrt(3)) + g.pts(U, 2 + math.sqrt(3), 2), FILL_BLUE)
    g.curve(U, 0, 4.07, color=ORANGE); g.hline(2, 0, 4.2, color=INK); f.tex(g.at(4.27, 2), "*E* = 2 J", anchor="start")
    f.dot(g.at(1, 4), color=RED); f.tex(add(g.at(1, 4), (0, 17)), "unstable", color=RED, size=16)
    f.dot(g.at(3, 0), color=GREEN); f.tex(add(g.at(2.9, 0), (0, 22)), "stable", color=GREEN, size=16)
    for x in (2, 2 + math.sqrt(3)): f.dot(g.at(x, 2)); g.vline(x, 0, 2)
    for x, s in ((1, "1"), (2, "2"), (3, "3")): g.xtick(x, s)
    g.xtick(2 + math.sqrt(3), "3.73"); g.ytick(2, "2"); g.ytick(4, "4")


@fig
def pulley_blocks(f):
    m1, m2, mu, gr, s = 4, 6, 0.25, 10, 1.35
    a = (m2 - mu * m1) * gr / (m1 + m2); T = m2 * (gr - a); close(a, 5, "a"); close(T, 30, "T")
    f.ground(P(-30, 0), P(190, 0)); f.seg(P(190, 0), P(190, -150), w=2.4); pc = P(214, 14)
    f.pulley(pc, 18, hang=P(190, 0)); c1, c2 = P(60, 0), P(232, -110)
    f.rope(P(88, 32), P(214, 32)); f.rope(P(232, 14), P(232, -72))
    f.block(c1, 56, 44); f.block(c2, 54, 38)
    fbd(f, P(60, 22), [Force("*N*", 40, 90), Force("*m*_1*g*", 40, 270, side=-2), Force("*T*", 30, 0, start=P(88, 32), off=-12, side=18), Force("*f*", 10, 180, color=ORANGE, start=P(32, 12))], s, net=(m1 * a, 0))
    fbd(f, P(232, -91), [Force("*T*", 30, 90, start=P(232, -72), off=-18, side=-16), Force("*m*_2*g*", 60, 270)], s, net=(0, -m2 * a))
    f.tex(P(36, 33), "", size=10); f.open_arrow(P(286, -60), P(286, -112)); f.tex(P(302, -86), "*a*", color=GREEN)


@fig
def incline_spring(f):
    ang = math.degrees(math.atan(0.75)); I = Incline(f, P(0, 0), ang, 400, label=None)
    f.angle(I.foot, 0, ang, "37°", expect=ang, r=40, lr=64, color=INK)
    u = 90                                  # 90 px per metre
    s0 = 30; nat = s0 + 1.5 * u             # spring: foot stop at s0, natural end at nat
    f.seg(I.at(s0), I.at(s0, 34), w=4); f.spring(I.at(s0, 17), I.at(nat, 17)); f.seg(I.at(nat, 4), I.at(nat, 30), w=3)
    b = nat + 1.5 * u; f.block(I.at(b + 22), 44, 36, ang); f.tex(I.at(b + 22, 18), "*m*")
    f.seg(I.at(b, 40), I.at(b, 74), color=GREY, w=1.2); f.seg(I.at(nat, 34), I.at(nat, 74), color=GREY, w=1.2); f.seg(I.at(nat - 0.5 * u, 30), I.at(nat - 0.5 * u, 74), color=GREY, w=1.2)
    f.dim(I.at(nat, 62), I.at(b, 62), "1.5 m", off=34); f.dim(I.at(nat - 0.5 * u, 62), I.at(nat, 62), "*x*", off=15)


@fig
def circle_general(f):
    L, th, s = 150, 50, 52; o = P(0, 0); p = P(L * sin(th), -L * cos(th))
    f.carc(o, L, 235, 15, color=GREY, dash="6 5"); f.dot(o); f.tex(P(-14, 4), "*O*")
    f.seg(o, P(0, -L), color=GREY, dash="5 4"); f.seg(o, p, color="#6d4c41", w=2); f.angle(o, 270, 270 + th, "", expect=th, r=30, color=INK); f.tex(along(o, 270 + th / 2, 46), "θ")
    f.ball(p, 10); up = dirto(p, o); w = 1.0                    # v^2/(gL) = 1 here
    T = cos(th) + w; net = add(comp(w, up), comp(sin(th), up + 90))
    fbd(f, p, [Force("*T*", T, up, off=-16, side=-17), Force("*mg*", 1, 270, color=PURPLE)], s, net=net)
    f.arrow(p, along(p, up + 180, s * cos(th)), color=ORANGE, w=2); f.tex(along(p, up + 180, s * cos(th) + 12), "*mg* cos θ", color=ORANGE, anchor="start")
    f.arrow(p, along(p, up + 90, s * sin(th)), color=ORANGE, w=2); f.tex(along(p, up + 90, s * sin(th) + 12), "*mg* sin θ", color=ORANGE, anchor="end", halo=True)
    f.open_arrow(along(p, up - 90, 14), along(p, up - 90, 64)); f.tex(along(p, up - 90, 78), "*v*", color=GREEN)
    f.tex(P(0, -L - 18), "lowest point", size=16, color=GREY)


@fig
def leave_circle(f):
    L, th = 150, 120; o = P(0, 0); w = 3.5 - 2 * (1 - cos(th)); close(w, 0.5, "v^2/gL at P"); close(w + cos(th), 0, "tension at P", 1e-9)
    p = P(L * sin(th), -L * cos(th)); f.circle(o, L, color=GREY, dash="5 5", w=1.4); f.dot(o); f.tex(P(-14, -4), "*O*")
    f.path([along(o, 270 + th * i / 60, L) for i in range(61)], color=BLUE, w=3)
    v = math.sqrt(w * L); vx, vy = v * cos(th), v * sin(th); pt = lambda t: P(p[0] + vx * t, p[1] + vy * t - t * t / 2)   # g = 1 px
    top = pt(vy); close((top[1] + L) / L, 1.6875, "greatest height", 1e-9)
    assert all(dist(pt(t / 10), o) <= L + 1e-6 for t in range(1, 290)), "string goes tight again"
    f.path([pt(29 * i / 60) for i in range(61)], color=BLUE, w=2.6, dash="7 5")
    f.seg(o, p, color="#6d4c41", w=1.8); f.ball(p, 9); f.tex(add(p, (20, 4)), "*P*", bold=True)
    vl = 70 * math.sqrt(w / 3.5); close(dirto(P(0, 0), P(vx, vy)), 120, "direction of v at P", 1e-9)        # same scale as the arrow for u
    f.open_arrow(along(p, 120, 11), along(p, 120, 11 + vl)); f.tex(add(along(p, 120, 11 + vl), (9, 10)), "*v*", color=GREEN)
    f.seg(o, P(0, L * 0.5), color=GREY, dash="4 4"); f.angle(o, 30, 90, "", expect=60, r=24, color=INK); f.tex(along(o, 60, 40), "60°", size=16)
    f.ball(P(0, -L), 9); f.open_arrow(P(12, -L), P(82, -L)); f.tex(P(100, -L), "*u*", color=GREEN); f.dot(top, color=RED); f.tex(add(top, (-20, 13)), "top", size=16, color=RED)
    f.seg(P(-L - 40, -L), P(-12, -L), color=GREY, dash="4 4", w=1.2); f.seg(P(-L - 40, top[1]), P(top[0] - 8, top[1]), color=GREY, dash="4 4", w=1.2)
    f.dim(P(-L - 30, -L), P(-L - 30, top[1]), "", off=14); f.tex(P(-L - 40, 0), "1.69*L*", anchor="end")


@fig
def sphere_slide(f):
    R, th, s = 150, 30, 75; o = P(0, 0); end = math.degrees(math.acos(2 / 3))
    f.carc(o, R, 0, 180, color=INK, w=2.4); f.ground(P(-R - 10, 0), P(R + 60, 0)); f.dot(o); f.seg(o, P(0, R), color=GREY, dash="5 4")
    p = along(o, 90 - th, R); f.seg(o, p, color=GREY, dash="5 4"); f.angle(o, 90 - th, 90, "", expect=th, r=34, color=INK); f.tex(along(o, 90 - th / 2, 50), "θ")
    f.block(p, 24, 18, -th); c = along(o, 90 - th, R + 9); N = 3 * cos(th) - 2; w = 2 * (1 - cos(th))
    net = add(comp(w, 270 - th), comp(sin(th), -th))
    fbd(f, c, [Force("*N*", N, 90 - th), Force("*mg*", 1, 270, color=PURPLE, off=14)], s, net=net)
    f.open_arrow(along(c, -th, 14), along(c, -th, 58)); f.tex(along(along(c, -th, 46), 90 - th, 15), "*v*", color=GREEN)
    q = along(o, 90 - end, R); f.seg(o, q, color=RED, dash="3 4", w=1.6); f.dot(q, color=RED); f.tex(add(q, (20, -12)), "leaves here", color=RED, anchor="start", size=16)
    f.tex(P(-58, 52), "*R*"); f.seg(o, along(o, 130, R), color=GREY, w=1.4)


@fig
def hanging_spring(f):
    e = 46; f.ground(P(-50, 0), P(330, 0), side=1)
    for k, (ext, cap) in enumerate(((0, "released"), (e, "passing through"), (2 * e, "lowest"))):
        x = 130 * k; y = -90 - ext; f.spring(P(x, 0), P(x, y)); f.block(P(x, y - 34), 42, 34, label="*m*"); f.tex(P(x, -272), cap, size=16)
        for y2, n, c in ((y, ext / e, RED),):
            if n: f.arrow(P(x + 12, y), P(x + 12, y + 28 * n), color=RED); f.tex(P(x + 20, y + 28 * n - 4), "*mg*" if n == 1 else "2*mg*", color=RED, anchor="start")
        f.arrow(P(x, y - 34), P(x, y - 62), color=PURPLE); f.tex(P(x + 8, y - 54), "*mg*", color=PURPLE, anchor="start")
    f.seg(P(-30, -90), P(330, -90), color=GREY, dash="4 5", w=1.2)
    f.dim(P(330, -90), P(330, -90 - 2 * e), "2*mg*/*k*", off=38); f.seg(P(285, -90 - 2 * e), P(338, -90 - 2 * e), color=GREY, dash="4 5", w=1.2)


@fig
def const_power(f):
    v = lambda t: math.sqrt(t); x = lambda t: 2 / 3 * t ** 1.5
    assert all(abs(v(t) * slope(v, t) - 0.5) < 1e-6 and abs(slope(x, t) - v(t)) < 1e-6 for t in (0.5, 1, 2, 3))
    for k, (fn, lab, cap, ym) in enumerate(((v, "*v*", "*v* ∝ *t*^{1/2}", 2.2), (x, "*x*", "*x* ∝ *t*^{3/2}", 6))):
        g = Graph(f, P(255 * k, 0), 180, 140, (0, 4), (0, ym)); g.axes("*t*", lab); g.curve(fn, 0, 4, color=(BLUE, RED)[k]); f.tex(g.at(*((2.6, ym * 0.45) if k == 0 else (1.5, ym * 0.62))), cap)


@fig
def bounces(f):
    g0, h, e = 10, 1.25, 0.8; t, v = math.sqrt(2 * h / g0), math.sqrt(2 * g0 * h); close(v, 5, "v")
    g = Graph(f, P(0, 0), 390, 170, (0, 2.6), (0, 1.35)); g.axes("*t*", "height")
    g.curve(lambda s: h - 5 * s * s, 0, t, color=BLUE)
    for n in range(1, 3):
        v *= e; T = 2 * v / g0; a = t; g.curve(lambda s: v * (s - a) - 5 * (s - a) ** 2, a, a + T, color=BLUE)
        H = v * v / 20; close(H, h * e ** (2 * n), "bounce height", 1e-9); g.vline(a + T / 2, 0, H); f.tex(add(g.at(a + T / 2, H), (0, 16)), ("", "*e*^2*h*", "*e*^4*h*")[n]); t += T
    g.ytick(h, "*h*")


@fig
def oblique_floor(f):
    u, i, e = 120, 45, 0.5; f.ground(P(-130, 0), P(150, 0)); o = P(0, 0); f.seg(o, P(0, 130), color=GREY, dash="5 4")
    un, ut = u * cos(i), u * sin(i); vn, vt = e * un, ut; r = math.degrees(math.atan2(vt, vn)); close(math.tan(d2r(r)), math.tan(d2r(i)) / e, "tan", 1e-9)
    a = P(-ut, un); f.arrow(a, along(o, 90 + i, 10), color=BLUE); f.tex(add(a, (-12, 10)), "*u*", color=BLUE)
    b = P(vt, vn); f.arrow(o, b, color=RED); f.tex(add(b, (14, 10)), "*v*", color=RED)
    f.angle(o, 90, 90 + i, "", expect=i, r=36, color=INK); f.tex(along(o, 90 + i / 2, 52), "α"); f.angle(o, 90 - r, 90, "", expect=r, r=30, color=INK); f.tex(along(o, 90 - r / 2, 46), "β")
    f.tex(P(0, 142), "normal", size=16, color=GREY); f.ball(P(0, 0), 5)
    f.tex(P(-75, -26), "", size=16)


@fig
def oblique_balls(f):
    r, al, u = 34, 30, 8; s = 13; c1 = P(0, 0); c2 = along(c1, al, 2 * r); n1, n2, t = math.sqrt(3), 3 * math.sqrt(3), 4
    close(n1 + n2, u * cos(al), "momentum along the line", 1e-9); close((n2 - n1) / (u * cos(al)), 0.5, "e", 1e-9); close(t, u * sin(al), "along the tangent", 1e-9)
    f.seg(along(c1, al + 180, 70), along(c2, al, 110), color=GREY, dash="5 4", w=1.4)
    f.ball(c1, r); f.ball(c2, r, fill=FILL_BLUE); f.dot(c1); f.dot(c2)
    f.arrow(P(-r - u * s - 16, 0), P(-r - 16, 0), color=GREEN); f.tex(P(-r - 16 - u * s / 2, 17), "*u*", color=GREEN); f.seg(P(-r - 16, 0), c1, color=GREY, dash="4 4", w=1.2)
    f.seg(c1, P(96, 0), color=GREY, dash="4 4", w=1.2); f.angle(c1, 0, al, "", expect=al, r=52, color=INK); f.tex(along(c1, al / 2, 69), "30°", size=16)
    v1 = add(comp(n1, al), comp(t, al - 90)); e1 = add(c1, mul(v1, s * 1.6)); f.arrow(c1, e1, color=RED); f.tex(add(e1, (6, -14)), "*v*_1", color=RED)
    e2 = along(c2, al, n2 * s * 1.6); f.arrow(c2, e2, color=RED); f.tex(add(e2, (4, 16)), "*v*_2", color=RED)
    f.tex(add(along(c1, al + 180, 76), (-6, -10)), "line of impact", color=GREY, size=16)


# ---------------------------------------------------------------- questions
def pe_axes(f, w, h, xr, yr): g = Graph(f, P(0, 0), w, h, xr, yr); g.axes("*x*", "*U*(*x*)"); return g
def step(f, g, pts, color=BLUE): f.path([g.at(*p) for p in pts], color=color, w=3)
def mark_E(f, g, E, side=-1): f.cross(g.at(0, E)); f.tex(add(g.at(0, E), (14 * side, 0)), "*E*", color=RED, anchor="end" if side < 0 else "start")

@fig
def pe_a(f):
    g = pe_axes(f, 300, 130, (-1, 4), (-0.4, 2)); step(f, g, [(-1, 0), (1.3, 0), (1.3, 1.3), (4, 1.3)])
    mark_E(f, g, 0.85); g.ytick(1.3, "*U*_0"); g.hline(1.3, 0, 1.3); g.xtick(1.3, "*a*")

@fig
def pe_b(f):
    g = pe_axes(f, 340, 190, (-0.8, 5), (-0.3, 3)); lv = [0.75, 1.3, 1.75, 2.15, 2.5, 1.0]; assert min(lv) == lv[0] > 0.4
    xs = [-0.8, 0, 1.5, 2.4, 3.3, 4.1, 5]; step(f, g, [q for i, y in enumerate(lv) for q in ((xs[i], y), (xs[i + 1], y))])
    mark_E(f, g, 0.4); g.ytick(1.3, "*U*_0"); g.ytick(2.5, "*U*_3"); g.hline(2.5, 0, 3.3); f.tex(add(g.at(-0.8, 0.75), (-6, 0)), "*U*_1", anchor="end")
    for x, s in ((1.5, "*a*"), (2.4, "*c*"), (3.3, "*b*"), (4.1, "*d*")): g.xtick(x, s)

@fig
def pe_c(f):
    g = pe_axes(f, 320, 170, (-1.2, 4), (-1, 2)); step(f, g, [(-1.2, 1.3), (1.5, 1.3), (1.5, -0.7), (2.7, -0.7), (2.7, 1.3), (4, 1.3)])
    mark_E(f, g, 0.75, 1); g.ytick(1.3, "*U*_0", dy=13); g.ytick(-0.7, "−*U*_1"); g.xtick(1.5, "*a*", dx=-12); g.xtick(2.7, "*b*", dx=12)

@fig
def pe_d(f):
    a, b = 0.9, 1.9; U = lambda x: 1.5 * ((3.0 - x) / (3.0 - a)) ** 2.2; E = U(b)
    g = pe_axes(f, 380, 200, (-3.2, 3.2), (-1, 2))
    f.path(g.pts(lambda x: U(-x), -3, -a) + [g.at(-a, -0.75), g.at(a, -0.75)] + g.pts(U, a, 3), color=BLUE, w=3)
    g.hline(E, -b, b); g.vline(-b, 0, E); g.vline(b, 0, E); f.cross(g.at(0, E)); f.tex(add(g.at(0, E), (14, -13)), "*E*", color=RED); g.ytick(1.5, "*U*_0", dx=9, anchor="start")
    f.tex(add(g.at(0, -0.75), (8, -14)), "−*U*_1", anchor="start")
    for x, s, d in ((-b, "−*b*/2", -8), (-a, "−*a*/2", -23), (a, "*a*/2", 19), (b, "*b*/2", 6)): g.xtick(x, s, dx=d)

@fig
def shm_well(f):
    U = lambda x: 0.25 * x * x; close(U(2), 1, "U(2)"); g = Graph(f, P(0, 0), 300, 170, (-3, 3), (0, 2.1)); g.axes("*x* (m)", "*U* (J)")
    g.curve(U, -2.8, 2.8, color=ORANGE); g.hline(1, -2.8, 2.8, color=INK); f.tex(g.at(2.9, 1), "*E* = 1 J", anchor="start")
    for x in (-2, 2): f.dot(g.at(x, 1), color=RED); g.vline(x, 0, 1); g.xtick(x, str(x).replace("-", "−"))


def person(f, x, y=0, hand=None, hand2=None, lean=0):
    """Stick person walking left, feet at (x, y)."""
    hip, neck = P(x, y + 46), P(x + lean, y + 92); f.ball(add(neck, (0, 13)), 12, fill="#fff3e0")
    for a, b in ((hip, P(x - 15, y)), (hip, P(x + 17, y)), (hip, neck), (add(neck, (0, -8)), hand), (add(neck, (0, -8)), hand2 or hand)): f.seg(a, b, w=3)

@fig
def two_walkers(f):
    f.ground(P(-90, 170), P(330, 170)); person(f, 60, 170, hand=P(22, 236), hand2=P(26, 230)); f.block(P(6, 232), 34, 28)
    f.arrow(P(6, 260), P(6, 300), color=RED); f.tex(P(18, 296), "*F*", color=RED, anchor="start"); f.open_arrow(P(-20, 246), P(-80, 246)); f.tex(P(-50, 262), "2 m", color=GREEN)
    f.tex(P(130, 246), "(i) carries 15 kg", anchor="start", size=16)
    f.ground(P(-90, 0), P(180, 0)); f.seg(P(180, 0), P(180, -40), w=2.4); pc = P(212, 56); f.seg(P(180, 0), pc, w=3); f.pulley(pc, 18)
    f.rope(P(50, 74), P(212, 74)); f.rope(P(230, 56), P(230, 8)); f.block(P(230, -22), 36, 30); person(f, 30, 0, hand=P(50, 74), lean=-12)
    f.arrow(P(48, 74), P(8, 74), color=RED); f.tex(P(-4, 66), "*F*", color=RED); f.open_arrow(P(0, 32), P(-70, 32)); f.tex(P(-40, 16), "2 m", color=GREEN)
    f.open_arrow(P(266, -20), P(266, 30)); f.tex(P(276, 4), "2 m", color=GREEN, anchor="start"); f.tex(P(230, -38), "15 kg", size=16); f.tex(P(90, 106), "(ii) pulls a rope", anchor="start", size=16)


@fig
def three_balls(f):
    r = 13; cols = {1: FILL_ORANGE, 2: FILL_GREY, 3: FILL_BLUE}
    def row(y, xs, cap, arrow, lab):
        f.seg(P(-30, y - r - 1), P(330, y - r - 1), color=GREY, w=1.6); f.tex(P(-45, y), cap, anchor="end")
        for n, x in xs.items(): f.ball(P(x, y), r, fill=cols[n]); f.tex(P(x, y + 24), str(n), size=16)
        f.open_arrow(P(arrow, y), P(arrow + 44, y)); f.tex(P(arrow + 52, y), lab, color=GREEN, anchor="start")
    row(0, {1: 0, 2: 120, 3: 120 + 2 * r}, "before", 17, "*V*")
    row(-80, {1: 94, 2: 150, 3: 150 + 2 * r}, "(i)", 195, "*V*/2 each"); row(-150, {1: 94, 2: 94 + 2 * r, 3: 200}, "(ii)", 218, "*V*"); row(-220, {1: 150, 2: 150 + 2 * r, 3: 150 + 4 * r}, "(iii)", 221, "*V*/3 each")


@fig
def pendulum_30(f):
    L = 190; o = P(0, 0); f.ground(P(-60, 0), P(60, 0), side=1); a = P(L * sin(30), -L * cos(30)); b = P(0, -L)
    f.seg(o, b, color=GREY, dash="5 4"); f.seg(o, a, color="#6d4c41"); f.angle(o, 270, 300, "", expect=30, r=44, color=INK); f.tex(along(o, 285, 62), "30°", size=16)
    f.ball(a, 10); f.tex(add(a, (20, 4)), "*A*"); f.ground(P(-90, -L - 10), P(130, -L - 10)); f.ball(b, 10, fill=FILL_BLUE); f.tex(P(-20, -L + 4), "*B*")
    f.carc(o, L, 273, 296, color=GREEN, dash="5 4", w=1.8)


@fig
def two_tracks(f):
    h, a1, a2 = 130, 35, 62; top = P(0, h); l, r = P(-h / math.tan(d2r(a1)), 0), P(h / math.tan(d2r(a2)), 0)
    f.poly([l, r, top], fill=FILL_GREY); f.ground(add(l, (-20, 0)), add(r, (30, 0))); f.tex(P(0, h + 24), "*A*")
    f.angle(l, 0, a1, "", expect=a1, r=34, color=INK); f.tex(along(l, a1 / 2, 50), "θ_1"); f.angle(r, 180 - a2, 180, "", expect=a2, r=26, color=INK); f.tex(along(r, 180 - a2 / 2, 42), "θ_2")
    f.tex(add(mul(add(l, top), 0.5), (-18, 12)), "I"); f.tex(add(mul(add(r, top), 0.5), (18, 8)), "II")


@fig
def spring_blocks(f):
    f.ground(P(-30, 0), P(340, 0)); f.block(P(20, 0), 56, 48, label="*M*_1"); f.open_arrow(P(52, 24), P(102, 24)); f.tex(P(116, 24), "*v*", color=GREEN)
    f.spring(P(180, 24), P(250, 24), coils=6); f.seg(P(180, 8), P(180, 40), w=3); f.block(P(278, 0), 56, 48, fill=FILL_BLUE, label="*M*_2")


U34 = lambda x: 2 - x * x / 2 if x <= 2 else 0 if x <= 4 else 2.5 * (x - 4)
@fig
def well_given(f):
    g = Graph(f, P(0, 0), 320, 170, (0, 6.6), (0, 6)); g.axes("*x* (m)", "*U* (J)"); close(U34(6), 5, "U(6)")
    f.seg(g.at(0, 2), g.at(0, 5.9), color=ORANGE, w=4); f.path([g.at(x / 20, U34(x / 20)) for x in range(0, 127)], color=ORANGE, w=3)
    g.hline(5, 0, 6, color=INK); f.tex(g.at(3, 5.45), "*E* = 5 J"); f.dot(g.at(6, 5)); f.tex(add(g.at(6, 5), (14, -8)), "*F*", anchor="start"); g.vline(6, 0, 5)
    for x in (2, 4, 6): g.xtick(x, str(x))
    g.ytick(5, "5"); g.ytick(2, "2")

@fig
def well_answer(f):
    K = lambda x: 5 - U34(x); g = Graph(f, P(0, 0), 300, 130, (0, 6.6), (0, 6)); g.axes("*x* (m)", "*K* (J)")
    xs = [x / 20 for x in range(0, 121)]; f.path([g.at(x, K(x)) for x in xs], color=BLUE, w=3); f.seg(g.at(0, 0), g.at(0, 3), color=BLUE, w=3)
    for y in (3, 5): g.ytick(y, str(y))
    for x in (2, 4, 6): g.xtick(x, str(x))
    g = Graph(f, P(0, -260), 300, 170, (0, 6.6), (-2.6, 2.6)); g.axes("*x* (m)", "*v* (m/s)"); v = lambda x: math.sqrt(max(0, K(x)))
    xs = [6 * (1 - (1 - i / 120) ** 2) for i in range(121)]
    f.path([g.at(x, v(x)) for x in xs] + [g.at(x, -v(x)) for x in xs[::-1]], color=RED, w=3); f.seg(g.at(0, v(0)), g.at(0, -v(0)), color=RED, w=3)
    g.ytick(math.sqrt(5), "2.2"); g.ytick(-math.sqrt(5), "−2.2")
    for x in (2, 4, 6): g.xtick(x, str(x), dx=10 if x == 6 else 0)
    f.open_arrow(g.at(2.6, 1.6), g.at(3.6, 1.6), color=RED); f.open_arrow(g.at(3.6, -1.6), g.at(2.6, -1.6), color=RED)


@fig
def pendulum_pair(f):
    for k, up in enumerate((lambda q: q < 1 or 3 <= q < 5 or q >= 7, lambda q: 1 <= q < 3 or 5 <= q < 7)):
        g = Graph(f, P(0, -165 * k), 320, 90, (0, 8), (0, 1.3)); g.axes("*t*", f"*E*_{'AB'[k]}"); ps = []
        for q in range(8): ps += [g.at(q, 1 if up(q) else 0), g.at(q + 1, 1 if up(q) else 0)]
        f.path(ps, color=(ORANGE, BLUE)[k], w=3); g.ytick(1, "*E*_0")
        for q, s in ((1, "*T*/4"), (3, "3*T*/4"), (5, "5*T*/4"), (7, "7*T*/4")): g.xtick(q, s, size=16)


# ---- figures used in the tests (they show only what the question gives)
def poly_graph(f, pts, yr, yl, xs, ys, w=320, h=170):
    """Straight-line graph through the data points, with dashed guides to the corners a student must read."""
    g = Graph(f, P(0, 0), w, h, (0, pts[-1][0]), yr); g.axes("*x* (m)", yl)
    for x, y in pts:
        if x > 0 and y != 0: g.vline(x, 0, y); g.hline(y, 0, x)
    f.path([g.at(*q) for q in pts], color=BLUE, w=3)
    for x in xs: g.xtick(x, str(x), dy=17 if any(a == x and b < 0 for a, b in pts) else -17)
    for y in ys: g.ytick(y, str(y).replace("-", "−"))
    return g

def line_area(pts): return sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(pts, pts[1:]))

@fig
def test_force_rise(f):
    pts = [(0, 0), (4, 12), (7, 12)]; close(line_area(pts), 60, "work"); poly_graph(f, pts, (0, 13), "*F* (N)", (4, 7), (12,))

@fig
def test_force_sign(f):
    pts = [(0, 6), (2, 6), (6, -6)]; close(line_area(pts), 12, "work"); poly_graph(f, pts, (-7, 7), "*F* (N)", (2, 4, 6), (6, -6))

@fig
def test_energy_line(f):
    pts = [(0, 7), (2, 1), (4, 1), (8, 13)]; close(1 + 3 * (7 - 4), 10, "U at 7 m"); poly_graph(f, pts, (0, 13.5), "*U* (J)", (2, 4, 8), (1, 7, 13), h=200)

@fig
def test_drop_spring(f):
    u = 190; nat, gap = 0.75 * u, 0.4 * u                       # u px per metre; the drop is to scale
    f.ground(P(-70, 0), P(70, 0)); f.spring(P(0, 0), P(0, nat), coils=7, amp=13); f.seg(P(-26, nat), P(26, nat), w=3)
    b = nat + gap; f.block(P(0, b), 46, 34, label="2 kg"); f.seg(P(-26, b), P(-66, b), color=GREY, w=1.2); f.seg(P(-32, nat), P(-66, nat), color=GREY, w=1.2)
    f.dim(P(-56, b), P(-56, nat), "0.4 m", off=-32); f.tex(P(26, nat / 2), "*k* = 600 N/m", anchor="start")

@fig
def test_rough_slope(f):
    ang = math.degrees(math.atan(0.75)); I = Incline(f, P(0, 0), ang, 330, label=None); f.angle(I.foot, 0, ang, "37°", expect=ang, r=40, lr=64, color=INK)
    f.block(I.at(80), 44, 32, ang); f.open_arrow(I.at(108, 16), I.at(178, 16)); f.tex(I.at(140, 36), "10 m/s", color=GREEN, anchor="end"); f.tex(P(190, 60), "*μ* = 0.5")

@fig
def test_spring_pair(f):
    f.ground(P(-30, 0), P(350, 0)); f.block(P(20, 0), 60, 46, label="2 kg"); f.open_arrow(P(56, 23), P(112, 23)); f.tex(P(84, 42), "5 m/s", color=GREEN)
    f.seg(P(160, 6), P(160, 40), w=3); f.spring(P(160, 23), P(250, 23), coils=7); f.block(P(280, 0), 60, 46, fill=FILL_BLUE, label="3 kg")

@fig
def test_track_loop(f):
    R, H = 62, 62 * 1.25 / 0.4                                   # loop radius 0.4 m and H = 1.25 m on one scale
    ease = lambda t: (1 + math.cos(math.pi * t)) / 2
    f.path([P(-150 + 150 * i / 60, H * ease(i / 60)) for i in range(61)], color=INK, w=2.6); f.seg(P(0, 0), P(330, 0), w=2.6)
    f.seg(P(-200, H), P(-150, H), w=2.6); f.block(P(-168, H), 26, 22, label="*A*"); f.block(P(80, 0), 24, 20, fill=FILL_BLUE, label="*B*")
    c = P(215, R); f.circle(c, R, color=INK, w=2.6); f.dot(c); f.seg(c, add(c, (R, 0)), color=GREY, w=1.4); f.tex(add(c, (R / 2, 14)), "0.4 m", size=16)
    f.seg(P(-200, 0), P(0, 0), color=GREY, dash="5 4", w=1.4); f.dim(P(-190, 0), P(-190, H), "*H*", off=16)

@fig
def test_wedge(f):
    R = 150; f.ground(P(-50, 0), P(300, 0)); arc = [P(R + 40 - R * sin(a), 14 + R - R * cos(a)) for a in range(0, 91, 2)]
    close(arc[0][1], 14, "level at its foot"); f.poly([P(R + 40, 0)] + arc + [P(0, 14 + R), P(0, 0)], fill=FILL_GREY)
    a, C = 65, P(R + 40, 14 + R); b = P(C[0] - (R - 11) * sin(a), C[1] - (R - 11) * cos(a)); y = 14 + R * (1 - cos(a))
    f.block(along(C, 270 - a, R - 0.5), 26, 20, -a); f.tex(add(b, (20, 14)), "1 kg", anchor="start"); f.tex(P(50, 34), "2 kg"); x = R + 85
    f.seg(P(b[0] + 14, y), P(x + 10, y), color=GREY, dash="5 4", w=1.4); f.seg(P(R + 44, 14), P(x + 10, 14), color=GREY, w=1.2); f.dim(P(x, 14), P(x, y), "1.2 m", off=-32)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_5: {len(FIGS)} figures ok")
