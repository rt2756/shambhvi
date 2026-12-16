"""Figures for class 11 physics Ch 4, Laws of Motion. Every free-body diagram is drawn to scale by phys.fbd, which asserts that the
forces add up to m*a; accelerations and tensions are worked out here from Newton's laws, not typed in. Where the vertical
and horizontal forces on one body need different scales (a heavy trolley), they are two fbd calls and the notes say so."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/4")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin = lambda a: math.sin(d2r(a))
cos = lambda a: math.cos(d2r(a))
tan = lambda a: math.tan(d2r(a))
def comp(v, a): return (v * cos(a), v * sin(a))
ROPE = "#6d4c41"
A37 = math.degrees(math.atan(0.75))
def acc(f, p, q, s="*a*", off=14):
    f.open_arrow(p, q); a = dirto(p, q); f.tex(along(mul(add(p, q), 0.5), a + 90, off), s, color=GREEN)


# ---------------------------------------------------------------- 4.1 to 4.3
@fig
def galileo(f):
    H, top = 90, 0
    for k, ang in enumerate((38, 16, 0)):
        y = -150 * k; a = P(0, y + H); foot = P(H / tan(38), y)
        if ang: end = along(P(foot[0] + 26, y), ang, H / sin(ang))
        else: end = P(foot[0] + 360, y)
        f.path([a, foot, P(foot[0] + 26, y), end], color=INK, w=3)
        if ang: close(end[1] - y, H, "same height"); f.ball(add(end, (-6, 13)), 10, fill="#ffffff", color=GREY)
        f.ball(add(a, (8, 12)), 10)
        if ang: f.seg(P(-10, y + H), P(end[0] + 40, y + H), color=GREY, dash="5 4", w=1.4)
        else: f.ball(P(foot[0] + 250, y + 11), 10, fill="#ffffff", color=GREY); f.open_arrow(P(foot[0] + 268, y + 11), P(foot[0] + 330, y + 11)); f.tex(P(foot[0] + 230, y + 36), "never stops", size=16, color=GREEN)
    f.dim(P(-24, 0), P(-24, H), "*h*", off=12)


@fig
def balanced(f):
    f.poly([P(-80, -8), P(80, -8), P(80, 0), P(-80, 0)], fill="#d7ccc8")
    for x in (-66, 66): f.seg(P(x, -8), P(x, -90), w=4)
    f.ground(P(-100, -90), P(100, -90)); f.block(P(0, 0), 70, 14, fill=FILL_BLUE)
    fbd(f, P(0, 7), [Force("*N*", 1, 90), Force("*mg*", 1, 270, color=PURPLE)], 62)
    x = 320; f.ground(P(x - 130, -70), P(x + 140, -70)); f.fill([P(x - 13, -86), P(x + 13, -86), P(x + 13, -120), P(x - 13, -120)], "#ffffff")
    f.poly([P(x - 70, -56), P(x + 70, -56), P(x + 70, -30), P(x + 40, -26), P(x + 22, 0), P(x - 34, 0), P(x - 54, -26), P(x - 70, -30)], fill=FILL_ORANGE)
    for dx in (-42, 42): f.ball(P(x + dx, -57), 13, fill=FILL_GREY)
    c = P(x, -28)
    fbd(f, c, [Force("*N*", 1, 90), Force("*mg*", 1, 270, color=PURPLE), Force("road", .7, 0, start=P(x + 70, -44), off=24), Force("drag", .7, 180, color=ORANGE, start=P(x - 70, -44), off=22)], 66)
    f.open_arrow(P(x - 34, 76), P(x + 34, 76)); f.tex(P(x, 92), "constant *v*", size=16, color=GREEN)


@fig
def train_stone(f):
    g, vx, t1 = 34, 62, 2.55; o = P(-58, 39); pt = lambda t: P(o[0] + vx * t, o[1] - g * t * t / 2); ahead = 300 - vx * t1; close(ahead > 0, 1, "the train runs ahead")
    for dx, dash in ((0, None), (300, "5 4")):
        box = lambda x0, x1, y0, y1: [P(x0 + dx, y0), P(x1 + dx, y0), P(x1 + dx, y1), P(x0 + dx, y1)]
        if dash:
            for q in (box(-190, -26, -20, 86), box(-76, -40, 14, 64), box(-160, -110, 14, 64)): f.path(q + [q[0]], color=GREY, w=1.6, dash=dash)
            for x in (-160, -58): f.path([along(P(x + dx, -32), 360 * i / 24, 12) for i in range(25)], color=GREY, w=1.6, dash="4 3")
        else:
            f.poly(box(-190, -26, -20, 86), fill=FILL_BLUE); f.poly(box(-76, -40, 14, 64), fill="#ffffff"); f.poly(box(-160, -110, 14, 64), fill="#ffffff")
            for x in (-160, -58): f.ball(P(x, -32), 12, fill=FILL_GREY)
    f.open_arrow(P(-140, 106), P(-60, 106)); f.tex(P(-100, 122), "train speeds up", size=16, color=GREEN); f.tex(P(192, 104), "the train later", size=16)
    f.path([pt(t1 * i / 40) for i in range(41)], color=GREY, dash="5 5", w=1.8); f.ground(P(-210, -120), P(300, -120))
    for t in (0, 0.9, 1.8, t1): f.ball(pt(t), 7); f.arrow(pt(t), add(pt(t), (0, -38)), color=RED); f.tex(add(pt(t), (13, -26) if t else (-24, -30)), "*g*", color=RED, anchor="start")


@fig
def impulse_area(f):
    F = lambda t: 100 * math.sin(math.pi * (t - 1) / 4) ** 2 if 1 <= t <= 5 else 0
    J = area(F, 1, 5); avg = J / 4; close(avg, 50, "average", 1e-6)
    g = Graph(f, P(0, 0), 320, 180, (0, 6.4), (0, 110)); g.axes("*t*", "*F*"); g.shade(F, 1, 5); g.curve(F, 1, 5)
    g.hline(avg, 1, 5, color=RED, w=2); g.vline(1, 0, avg, color=RED, w=2); g.vline(5, 0, avg, color=RED, w=2); f.tex(g.at(5.1, avg), "average *F*", anchor="start", color=RED, size=16)
    f.tex(g.at(3, 26), "area = *J*"); f.dim(add(g.at(1, 0), (0, -14)), add(g.at(5, 0), (0, -14)), "Δ*t*", off=-14)


# ---------------------------------------------------------------- 4.4 to 4.6
@fig
def pairs(f):
    f.block(P(0, 0), 60, 44, label=None); fbd(f, P(0, 22), [Force("*N* by floor", 1, 90), Force("*mg* by Earth", 1, 270, color=PURPLE)], 78); f.tex(P(0, -96), "on the block", size=16, bold=True)
    x = 200; f.ground(P(x - 70, 22), P(x + 70, 22)); fbd(f, P(x, 22), [Force("*N* by block", 1, 270)], 78, net=(0, -1)); f.tex(P(x, -96), "on the floor", size=16, bold=True)
    x = 400; f.ball(P(x, -14), 44, fill=FILL_BLUE); fbd(f, P(x, -14), [Force("*mg* by block", 1, 90, color=PURPLE)], 78, net=(0, 1)); f.tex(P(x, -96), "on the Earth", size=16, bold=True)


@fig
def wall_balls(f):
    u = 110
    for k, a in enumerate((0, 30)):
        o = P(250 * k, 0); w = P(o[0] + 10, 0)
        f.ground(P(w[0], 110), P(w[0], -110), side=1); hit = P(w[0] - 10, 0)
        f.seg(P(w[0] - 150, 0), w, color=GREY, dash="5 4", w=1.4)
        s = along(hit, 180 + a, u + 14) if a else P(hit[0] - u - 14, 14); t = along(s, dirto(s, hit), u) if a else P(hit[0] - 12, 14)
        e = along(hit, 180 - a, u + 14) if a else P(hit[0] - u - 14, -14); b = along(hit, 180 - a, 14) if a else P(hit[0] - 12, -14)
        close(dist(s, t), dist(b, e), "same speed", 3); f.open_arrow(s, t, color=BLUE); f.open_arrow(b, e, color=GREEN)
        f.tex(add(mul(add(s, t), .5), (0, -18 if a else 16)), "*u*", color=BLUE); f.tex(add(mul(add(b, e), .5), (0, 18 if a else -16)), "*u*", color=GREEN)
        if a:
            f.angle(hit, 180 - a, 180, "30°", expect=30, r=44, lr=64, color=INK); f.angle(hit, 180, 180 + a, "30°", expect=30, r=44, lr=64, color=INK)
        f.ball(hit, 8); J = 2 * cos(a) * 34; f.arrow(P(hit[0] - 4, -86), P(hit[0] - 4 - J, -86), color=RED); f.tex(P(hit[0] - 12 - J, -86), "*J* on ball", color=RED, anchor="end", size=16)


@fig
def triangle(f):
    F = [(70, 25), (84, 140)]; s = add(comp(*F[0]), comp(*F[1])); F.append((math.hypot(*s), dirto(P(0, 0), P(-s[0], -s[1]))))
    cols = (BLUE, GREEN, RED); o = P(0, 0)
    fbd(f, o, [Force(f"*F*_{i+1}", m, a, color=c) for i, ((m, a), c) in enumerate(zip(F, cols))], 1.2); f.dot(o)
    p = P(200, -40); q0 = p
    for i, ((m, a), c) in enumerate(zip(F, cols)):
        q = along(p, a, m * 1.2); f.arrow(p, q, color=c); f.tex(along(mul(add(p, q), .5), a - 90, 16), f"*F*_{i+1}", color=c); p = q
    close(dist(p, q0), 0, "closed triangle", 1e-6)


@fig
def rope_p(f):
    th = math.degrees(math.atan(50 / 60)); close(th, 39.8, "angle", .05)
    L = 100; top = P(0, 0); p = along(top, 270 + th, L); f.ground(P(-50, 0), P(80, 0), side=1); f.seg(top, P(0, -90), color=GREY, dash="5 4", w=1.4)
    f.rope(top, p, add(p, (0, -L))); f.angle(top, 270, 270 + th, "θ", expect=th, r=34, lr=52, color=INK)
    f.dot(p); f.tex(add(p, (-12, -12)), "*P*"); f.arrow(p, add(p, (60, 0)), color=RED); f.tex(add(p, (36, 16)), "50 N", color=RED); f.block(add(p, (0, -L - 34)), 44, 34); f.tex(add(p, (30, -L - 17)), "6 kg", anchor="start", size=16)
    c = P(250, -150); f.block(add(c, (0, -17)), 44, 34); fbd(f, c, [Force("*T*_2 = 60 N", 60, 90), Force("60 N", 60, 270, color=PURPLE)], 1.0)
    f.tex(P(250, -262), "the mass", size=16, bold=True)
    c = P(410, -130); T1 = math.hypot(50, 60); fbd(f, c, [Force("*T*_1", T1, 90 + th), Force("50 N", 50, 0, off=22), Force("*T*_2 = 60 N", 60, 270)], 1.0); f.dot(c); f.tex(add(c, (14, 14)), "*P*")
    f.seg(c, add(c, (0, 60)), color=GREY, dash="5 4", w=1.4); f.angle(c, 90, 90 + th, "θ", expect=th, r=30, lr=46, color=INK); f.tex(P(410, -262), "the point *P*", size=16, bold=True)


# ---------------------------------------------------------------- 4.7
@fig
def lift(f):
    for k, (a, cap) in enumerate(((0, "*a* = 0"), (5, "*a* up"), (-5, "*a* down"))):
        x = 165 * k; f.poly([P(x - 58, -8), P(x + 58, -8), P(x + 58, 196), P(x - 58, 196)], fill="#ffffff"); f.poly([P(x - 26, -8), P(x + 26, -8), P(x + 26, 4), P(x - 26, 4)], fill=FILL_GREY)
        f.ball(P(x - 20, 86), 10, fill="#ffcc80"); f.seg(P(x - 20, 76), P(x - 20, 36), w=3); f.seg(P(x - 20, 36), P(x - 30, 5), w=3); f.seg(P(x - 20, 36), P(x - 10, 5), w=3); f.seg(P(x - 34, 60), P(x - 6, 60), w=3)
        fbd(f, P(x + 22, 88), [Force("*N*", 10 + a, 90), Force("*mg*", 10, 270, color=PURPLE)], 4.8, net=(0, a))
        f.tex(P(x, -34), cap, bold=True)
        if a: f.open_arrow(P(x + 78, 85 - 4 * a), P(x + 78, 85 + 4 * a))


@fig
def two_hanging(f):
    f.ground(P(-50, 0), P(50, 0), side=1); f.rope(P(0, 0), P(0, -60)); f.block(P(0, -96), 54, 36, label="5 kg"); f.rope(P(0, -96), P(0, -150)); f.block(P(0, -184), 46, 34, label="3 kg")
    f.tex(P(12, -32), "string 1", anchor="start", size=16); f.tex(P(12, -123), "string 2", anchor="start", size=16); acc(f, P(120, -150), P(120, -80), "2 m/s^2", off=-34)


@fig
def two_threads(f):
    f.ground(P(-50, 0), P(50, 0), side=1); f.rope(P(0, 0), P(0, -66)); f.block(P(0, -104), 58, 38, label="2 kg"); f.rope(P(0, -104), P(0, -170))
    for y, s in ((-10, "*A*"), (-58, "*B*"), (-114, "*C*"), (-162, "*D*")): f.tex(P(-14, y), s)
    f.arrow(P(0, -170), P(0, -214), color=RED); f.tex(P(14, -204), "pull", color=RED, anchor="start", size=16)


@fig
def four_strings(f):
    o = P(0, 0); F1, F2 = 1 / math.sqrt(2), 3 / math.sqrt(2)
    f.seg(o, P(0, 96), color=GREY, dash="5 4", w=1.4)
    fbd(f, o, [Force("2 N", 2, 45), Force("1 N", 1, 135), Force("*F*_1", F1, 180, color=BLUE), Force("*F*_2", F2, 270, color=BLUE)], 52)
    f.angle(o, 45, 90, "45°", expect=45, r=28, lr=48, color=INK); f.angle(o, 90, 135, "45°", expect=45, r=28, lr=48, color=INK); f.dot(o); f.tex(P(14, -12), "*P*")


# ---------------------------------------------------------------- 4.8 friction
@fig
def two_frictions(f):
    for k, (F, fr, cap, sub) in enumerate(((22, 22, "at rest", "*f*_s = *F*"), (44, 26, "sliding", "*f*_k < *F*"))):
        x = 250 * k; f.ground(P(x - 105, 0), P(x + 100, 0)); f.block(P(x, 0), 60, 44)
        fbd(f, P(x, 22), [Force("*N*", 40, 90), Force("*mg*", 40, 270, color=PURPLE)], 1.5)
        fbd(f, P(x, 22), [Force("*F*", F, 0, start=P(x + 30, 26)), Force("*f*_s" if k == 0 else "*f*_k", fr, 180, color=ORANGE, start=P(x - 30, 14), off=14, side=-5)], 1.5, net=(F - fr, 0))
        f.tex(P(x, -84), cap + ":  " + sub, size=16, bold=False)
        if k: acc(f, P(x + 50, 74), P(x + 92, 74))


@fig
def friction_graph(f):
    g = Graph(f, P(0, 0), 320, 190, (0, 100), (0, 62)); g.axes("applied *F*", "friction *f*"); m, k = 50, 38
    g.curve(lambda x: x, 0, m, color=RED, w=3); f.seg(g.at(m, m), g.at(m, k), color=RED, w=1.6, dash="3 4"); f.seg(g.at(m, k), g.at(98, k), color=RED, w=3)
    g.hline(m, 0, m); g.vline(m, 0, k); g.ytick(m, "μ_s*N*"); g.hline(k, 0, m, w=1.2); g.ytick(k, "μ_k*N*"); close(dirto(g.at(0, 0), g.at(m, m)), math.degrees(math.atan2(m / 62 * 190, m * 3.2)), "line f = F", 1e-6)
    f.tex(g.at(24, 11), "at rest", size=16, anchor="start"); f.tex(g.at(75, 25), "sliding", size=16); f.tex(g.at(57, 55), "about to slip", size=16, anchor="start")


@fig
def slope_static(f):
    th = 24; I = Incline(f, P(0, 0), th, 400, label="θ"); f.block(I.at(270), 62, 42, th); c = I.at(270, 21); s = 100
    fbd(f, c, [Force("*N*", cos(th), I.normal), Force("*mg*", 1, 270, color=PURPLE), Force("*f*_s", sin(th), I.up, color=ORANGE, start=I.at(301, 21), off=17)], s)
    for m, a, lab in ((cos(th), I.normal + 180, "*mg* cos θ"), (sin(th), I.down, "*mg* sin θ")):
        f.arrow(c, along(c, a, s * m), color=BLUE, w=2); close(add(comp(cos(th), I.normal + 180), comp(sin(th), I.down))[1], -1, "parts of mg", 1e-9)
    f.tex(add(along(c, I.normal + 180, s * cos(th)), (12, -8)), "*mg* cos θ", color=BLUE, anchor="start"); f.tex(add(along(c, I.down, s * sin(th)), (-8, 14)), "*mg* sin θ", color=BLUE, anchor="end")
    f.angle(c, 270, 270 + th, "", expect=th, r=48, color=INK); f.tex(along(c, 270 + th / 2, 62), "θ", size=16)


@fig
def trolley(f):
    a = 22 / 23; T = 30 - 3 * a; close(T - 8, 20 * a, "trolley")
    f.ground(P(-60, 0), P(170, 0)); f.seg(P(170, 0), P(170, -120), w=2.4); f.pulley(P(194, 18), 16, hang=P(170, 0))
    f.poly([P(0, 12), P(90, 12), P(90, 44), P(0, 44)], fill=FILL_ORANGE); f.tex(P(45, 28), "20 kg"); f.ball(P(20, 10), 9, fill=FILL_GREY); f.ball(P(70, 10), 9, fill=FILL_GREY)
    f.rope(P(90, 34), P(194, 34)); f.rope(P(210, 18), P(210, -60)); f.block(P(210, -94), 50, 34, label="3 kg")
    c = P(60, -190); f.block(add(c, (0, -20)), 70, 40, label=None); f.tex(c, "20 kg", size=16)
    fbd(f, c, [Force("*T* = 27.1 N", T, 0, start=add(c, (35, 0)), off=-20, side=17), Force("*f*_k = 8 N", 8, 180, color=ORANGE, start=add(c, (-35, 0)), off=40)], 3, net=(20 * a, 0)); f.tex(add(c, (0, -46)), "level forces on the trolley", size=16)
    c = P(300, -170); f.block(add(c, (0, -16)), 46, 32); fbd(f, c, [Force("*T* = 27.1 N", T, 90), Force("30 N", 30, 270, color=PURPLE)], 2.2, net=(0, -3 * a)); acc(f, P(345, -145), P(345, -195))


@fig
def less_friction(f):
    o = P(0, 0); f.ball(o, 78, fill=FILL_GREY); f.ball(o, 58, fill="#ffffff"); f.ball(o, 34, fill=FILL_ORANGE)
    for k in range(8): b = along(o, 45 * k, 46); close(dist(b, o) + 12, 58, "ball fits"); f.ball(b, 11, fill=FILL_BLUE)
    f.tex(o, "axle", size=16); f.tex(P(0, -98), "ball bearing", size=16, bold=True)
    x = 240; f.ground(P(x - 100, -60), P(x + 100, -60)); f.poly([P(x - 70, -50), P(x + 70, -50), P(x + 70, -40), P(x - 70, -40)], fill=FILL_ORANGE)
    f.ball(P(x, 24), 46, fill=FILL_BLUE); f.seg(P(x, -22), P(x, -40), w=5)
    for s in (1, -1): f.arrow(P(x + 12 * s, -55), P(x + 92 * s, -55), color=BLUE, w=1.8, head=8)
    f.tex(P(x + 74, -22), "air", size=16, color=BLUE); f.tex(P(x, -98), "cushion of air", size=16, bold=True); f.tex(P(x, 24), "balloon", size=16)


@fig
def wall_block(f):
    f.ground(P(0, 90), P(0, -90), side=-1); f.poly([P(0, -30), P(96, -30), P(96, 30), P(0, 30)]); c = P(48, 0)
    f.tex(P(78, 14), "*M*")
    fbd(f, c, [Force("*F*", 60, 180, start=P(156, 0), off=-76), Force("*N*", 60, 0, start=P(0, 0), color=BLUE, off=-24, side=15), Force("*f*", 50, 90, color=ORANGE, start=P(14, 30)), Force("*Mg*", 50, 270, color=PURPLE, start=P(48, -30))], 1)


# ---------------------------------------------------------------- 4.9 circles
@fig
def level_road(f):
    f.ground(P(-190, 0), P(120, 0)); f.poly([P(-40, 12), P(40, 12), P(40, 44), P(26, 72), P(-26, 72), P(-40, 44)])
    for x in (-30, 30): f.poly([P(x - 7, 0), P(x + 7, 0), P(x + 7, 22), P(x - 7, 22)], fill=GREY)
    c = P(0, 34); fr = 34; fbd(f, c, [Force("*N*", 70, 90), Force("*mg*", 70, 270, color=PURPLE), Force("*f*", fr, 180, color=ORANGE, start=P(-40, 16), off=14)], 1.2, net=(-fr, 0))
    f.open_arrow(P(-96, 60), P(-160, 60)); f.tex(P(-128, 76), "to the centre", size=16, color=GREEN)


def banked(f, th, mu, sgn, split):
    """Car on a bank rising to the right; centre of the bend to the left. sgn=1: friction down the slope (fastest)."""
    N = 1 / (cos(th) - sgn * mu * sin(th)); fr = mu * N; need = N * sin(th) + sgn * fr * cos(th); close(N * cos(th) - sgn * fr * sin(th), 1, "vertical balance")
    r_g = (tan(th) + sgn * mu) / (1 - sgn * mu * tan(th)); close(need, r_g, "centripetal force over mg", 1e-9)
    I = Incline(f, P(0, 0), th, 300, label="θ"); f.block(I.at(180), 78, 34, th); c = I.at(180, 17); s = 84
    fs = Force("*f*", fr, I.down if sgn > 0 else I.up, color=ORANGE, start=I.at(141 if sgn > 0 else 219, 17), off=14)
    fbd(f, c, [Force("*N*", N, I.normal), Force("*mg*", 1, 270, color=PURPLE), fs], s, net=(-need, 0))
    f.open_arrow(P(70, 182), P(10, 182)); f.tex(P(40, 198), "to the centre", size=16, color=GREEN)
    if split:
        s = 125; o = P(470, 90); fbd(f, o, [Force("*N*", N, I.normal), Force("*mg*", 1, 270, color=PURPLE, side=-2), Force("", fr, I.down, color=ORANGE)], s, net=(-need, 0)); f.tex(add(along(o, I.down, fr * s), (-12, 0)), "*f*", color=ORANGE); f.dot(o)
        n = along(o, I.normal, N * s); up = P(o[0], n[1]); f.arrow(o, up, color=BLUE, w=1.8); f.arrow(o, P(n[0], o[1]), color=BLUE, w=1.8); f.seg(n, up, color=GREY, dash="4 4", w=1.2); f.seg(n, P(n[0], o[1]), color=GREY, dash="4 4", w=1.2)
        f.tex(add(up, (8, 4)), "*N* cos θ", color=BLUE, anchor="start"); f.tex(P(n[0] - 6, o[1] + 8), "*N* sin θ", color=BLUE, anchor="end")
        f.angle(o, 90, 90 + th, "", expect=th, r=40, color=INK); f.tex(along(o, 90 + th / 2, 53), "θ", size=16)
        q = along(o, I.down, fr * s); f.arrow(o, P(o[0], q[1]), color=GREEN, w=1.8, head=8); f.tex(P(o[0] + 9, q[1] + 6), "*f* sin θ", color=GREEN, anchor="start"); f.arrow(P(o[0], q[1]), q, color=GREEN, w=1.8, head=8); f.tex(P(o[0] - 8, q[1] - 15), "*f* cos θ", color=GREEN, anchor="end")


@fig
def banked_fast(f): banked(f, 25, 0.35, 1, True)
@fig
def banked_slow(f): banked(f, 25, 0.2, -1, False)


@fig
def block_cylinder(f):
    f.block(P(0, 0), 70, 34, fill="#ffcc80"); f.tex(P(52, 17), "block", anchor="start", size=16); fbd(f, P(0, 17), [Force("20 N", 20, 90), Force("20 N", 20, 270, color=PURPLE)], 3.2); f.tex(P(0, -104), "(a)", bold=True)
    x = 220; f.block(P(x, 0), 70, 34, fill="#ffcc80"); f.block(P(x, 34), 34, 70, fill=FILL_GREY); f.tex(P(x + 44, 17), "block", anchor="start", size=16); f.tex(P(x + 26, 70), "cylinder", anchor="start", size=16)
    Np = 270 - 27 * 0.1; fbd(f, P(x, 46), [Force("267.3 N", Np, 90), Force("270 N", 270, 270, color=PURPLE)], 0.38, net=(0, -2.7)); f.tex(P(x, -104), "(b)", bold=True); acc(f, P(x + 110, 50), P(x + 110, 10), "0.1 m/s^2", off=40)


# ---------------------------------------------------------------- Going further
@fig
def contact_blocks(f):
    a = 12 / 6; W = [(1, 40, "A"), (2, 56, "B"), (3, 72, "C")]; x = 0; f.ground(P(-90, 0), P(230, 0)); push = 12
    for i, (m, w, n) in enumerate(W):
        f.block(P(x + w / 2, 0), w, 46, label=f"*{n}*"); x += w
    f.arrow(P(-70, 23), P(-2, 23), color=RED); f.tex(P(-40, 40), "12 N", color=RED); acc(f, P(190, 60), P(230, 60))
    x = -60; y = -120
    for i, (m, w, n) in enumerate(W):
        back = push - m * a; c = P(x + w / 2, y); f.block(add(c, (0, -23)), w, 46, label=f"*{n}*")
        L = [Force(f"{push:g} N", push, 0, start=P(x - push * 4.6, y), off=-push * 2.3 - 4, side=16)]
        if back: L.append(Force(f"{back:g} N", back, 180, color=BLUE, start=P(x + w + back * 4.6, y), off=-back * 2.3 - 4, side=-16))
        fbd(f, c, L, 4.6, net=(m * a, 0)); x += w + back * 4.6 + 30 + back * 4.6; push = back
    close(push, 0, "nothing in front of C")


def two_masses(f, o, m1, m2, n1, n2, s, gap=30, y1=-150, y2=-190):
    g = 10; T = 2 * m1 * m2 * g / (m1 + m2); a = (m2 - m1) * g / (m1 + m2)
    f.ground(P(o[0] - 50, o[1] + 60), P(o[0] + 50, o[1] + 60), side=1); f.pulley(o, gap, hang=P(o[0], o[1] + 60))
    f.rope(P(o[0] - gap, o[1]), P(o[0] - gap, o[1] + y1)); f.rope(P(o[0] + gap, o[1]), P(o[0] + gap, o[1] + y2))
    f.block(P(o[0] - gap, o[1] + y1 - 30), 34, 30); f.block(P(o[0] + gap, o[1] + y2 - 40), 44, 40); f.tex(P(o[0] - gap - 24, o[1] + y1 - 15), n1, anchor="end", size=16); f.tex(P(o[0] + gap + 28, o[1] + y2 - 20), n2, anchor="start", size=16)
    return T, a


@fig
def atwood(f):
    T, a = two_masses(f, P(0, 0), 1, 4, "*m*_1", "*m*_2", 1); close(T, 16, "T"); close(a, 6, "a")
    for x, m, up, n in ((190, 1, 1, "*m*_1"), (310, 4, -1, "*m*_2")):
        c = P(x, -100); f.block(add(c, (0, -16)), 34 if m == 1 else 44, 32); fbd(f, c, [Force("*T*", T, 90), Force(n + "*g*", m * 10, 270, color=PURPLE)], 3, net=(0, up * m * a)); acc(f, P(x + 42, -100 - 24 * up), P(x + 42, -100 + 24 * up), "*a*", off=-14 if up > 0 else 14)


@fig
def movable(f):
    f.ground(P(-60, 0), P(140, 0)); f.seg(P(140, 0), P(140, -190), w=2.4); R = 16; c1 = P(172, 8); f.pulley(c1, R, hang=P(140, 0)); f.block(P(10, 0), 56, 40, label="*A*"); f.rope(P(38, 24), P(172, 24))
    c2 = P(188 + R, -110); f.rope(P(188, 8), P(188, -110)); f.pulley(c2, R); f.rope(P(220, -110), P(220, 60)); f.ground(P(190, 60), P(250, 60), side=1); f.rope(P(204, -126), P(204, -150)); f.block(P(204, -190), 50, 40, label="*B*")
    f.dim(P(40, 48), P(172, 48), "*x*_A", off=14); f.seg(P(172, 28), P(172, 56), color=GREY, w=1.2); f.seg(P(40, 42), P(40, 56), color=GREY, w=1.2); f.dim(P(262, 8), P(262, -110), "*x*_B", off=18); f.seg(P(192, 8), P(270, 8), color=GREY, w=1.2); f.seg(P(226, -110), P(270, -110), color=GREY, w=1.2)


@fig
def double_atwood(f):
    R = 28; o = P(0, 0); f.ground(P(-50, 56), P(50, 56), side=1); f.pulley(o, R, hang=P(0, 56)); f.rope(P(-R, 0), P(-R, -130)); f.block(P(-R, -174), 52, 44); f.tex(P(-R, -152), "5 kg", size=16)
    c = P(R, -90); f.rope(P(R, 0), P(R, -90)); f.pulley(c, 22); f.rope(P(R - 22, -90), P(R - 22, -190)); f.rope(P(R + 22, -90), P(R + 22, -216)); f.block(P(R - 22, -222), 34, 32); f.tex(P(R - 44, -206), "1 kg", size=16, anchor="end"); f.block(P(R + 22, -254), 46, 38); f.tex(P(R + 50, -235), "3 kg", size=16, anchor="start")
    f.open_arrow(P(-74, -120), P(-74, -165)); f.tex(P(-88, -142), "*a*", color=GREEN); f.open_arrow(P(84, -110), P(84, -70)); f.tex(P(98, -90), "*a*", color=GREEN)


@fig
def rod_wedge(f):
    th, a = 45, 2.5; N = 3 * a / sin(th); close(10 - N * cos(th), a, "rod")
    f.ground(P(-20, 0), P(220, 0)); f.poly([P(10, 0), P(160, 0), P(10, 150)], fill=FILL_GREY); close(dirto(P(160, 0), P(10, 150)), 135, "slope"); f.angle(P(160, 0), 135, 180, "45°", expect=45, r=34, lr=56, color=INK)
    top = P(85, 75); f.poly([top, P(93, 67), P(93, 190), P(77, 190), P(77, 83)]); f.tex(P(52, 182), "1 kg", size=16); f.tex(P(48, 40), "3 kg", size=16)
    for y in (126, 152):
        for s in (-1, 1): f.poly([P(85 + s * 11, y), P(85 + s * 25, y), P(85 + s * 25, y + 10), P(85 + s * 11, y + 10)], fill=GREY)
    acc(f, P(-14, 60), P(-60, 60), off=-14); acc(f, P(126, 190), P(126, 150))
    c = P(300, 110); s = 5; f.poly([P(292, 80), P(308, 80), P(308, 150), P(292, 150)]); H = N * sin(th)
    fbd(f, c, [Force("*N*", N, 45), Force("*mg*", 10, 270, color=PURPLE), Force("guides", H, 180, color=BLUE, off=30)], s, net=(0, -a)); f.tex(P(300, 6), "on the rod", size=16, bold=True)
    c = P(470, 110); fbd(f, c, [Force("*N*", N, 225), Force("*Mg*", 30, 270, color=PURPLE), Force("floor", 30 + N * cos(th), 90, color=BLUE)], 2.2, net=(-3 * a, 0)); f.dot(c); f.tex(P(470, 6), "on the wedge", size=16, bold=True)


@fig
def two_blocks(f):
    f.ground(P(-70, 0), P(200, 0)); f.block(P(50, 0), 130, 40, label="*B*"); f.block(P(50, 40), 64, 34, label="*A*", fill=FILL_BLUE); f.arrow(P(115, 20), P(180, 20), color=RED); f.tex(P(192, 20), "*F*", color=RED)
    c = P(50, -100); f.block(add(c, (0, -17)), 64, 34, label="*A*", fill=FILL_BLUE); s = 3.2
    fbd(f, c, [Force("*f* = 8 N", 8, 0, color=ORANGE, start=add(c, (32, -10)), off=34)], s, net=(8, 0)); acc(f, add(c, (36, 30)), add(c, (72, 30)), "4 m/s^2")
    c = P(50, -190); f.block(add(c, (0, -20)), 130, 40, label="*B*"); fbd(f, c, [Force("*F* = 26 N", 26, 0, start=add(c, (65, 0)), off=-42, side=17), Force("*f* = 8 N", 8, 180, color=ORANGE, start=add(c, (-65, 14)), off=34)], s, net=(18, 0)); acc(f, add(c, (80, -32)), add(c, (134, -32)), "6 m/s^2", off=-16)


@fig
def pull_angle(f):
    lam = 30; F = 50; N = 100 - F * sin(lam); fr = N * tan(lam); close(F * cos(lam), fr, "balance", 1e-9)
    f.ground(P(-110, 0), P(170, 0)); f.block(P(0, 0), 64, 46); c = P(0, 23); s = 1.3; st = P(32, 34)
    fbd(f, c, [Force("*N*", N, 90), Force("*mg*", 100, 270, color=PURPLE), Force("*F*", F, lam, start=st), Force("*f*", fr, 180, color=ORANGE, start=P(-32, 8), off=-8, side=-14)], s)
    f.seg(st, add(st, (90, 0)), color=GREY, dash="5 4", w=1.4); f.angle(st, 0, lam, "", expect=lam, r=34, color=INK); f.tex(along(st, lam / 2, 48), "α", size=16)


@fig
def slope_range(f):
    for k, (M, d, cap) in enumerate(((8, -1, "*M* = 8 kg: about to go up"), (4, 1, "*M* = 4 kg: about to go down"))):
        o = P(0, -320 * k); I = Incline(f, o, A37, 320, label="θ"); f.block(I.at(195), 52, 38, A37); s = 0.8; c = I.at(195, 19)
        f.rope(I.at(221, 28), I.at(320, 28)); pc = along(I.at(320, 28), I.normal + 180, 15); f.seg(I.at(320), pc, w=3); f.pulley(pc, 15); f.rope(P(pc[0] + 15, pc[1]), P(pc[0] + 15, pc[1] - 70)); f.block(P(pc[0] + 15, pc[1] - 104), 38, 34, label="*M*")
        L = [Force("*N*", 80, I.normal), Force("100 N", 100, 270, color=PURPLE), Force(f"{M * 10} N", M * 10, I.up, start=I.at(221, 28), off=-12, side=17), Force("20 N", 20, I.up if d > 0 else I.down, color=ORANGE, start=I.at(221 if d > 0 else 169, 8), off=14 if d < 0 else 8, side=-17 if d < 0 else -20)]
        fbd(f, c, L, s); f.tex(P(128, o[1] - 24), cap, size=16)


@fig
def pseudo_wedge(f):
    th = 35; N = 1 / cos(th); a = tan(th)
    for k in range(2):
        o = P(285 * k, 0); I = Incline(f, o, th, 250, label="θ"); f.block(I.at(160), 48, 34, th); c = I.at(160, 17); s = 72
        L = [Force("*N*", N, I.normal), Force("*mg*", 1, 270, color=PURPLE)]
        if k: L.append(Force("*ma*", a, 0, color=GREEN))
        fbd(f, c, L, s, net=(0, 0) if k else (-a, 0)); f.tex(P(o[0] + 102, -26), "from the wedge" if k else "from the ground", size=16, bold=True)
        if not k: acc(f, P(50, 130), P(0, 130), off=-14)


@fig
def conical(f):
    L, th = 170, A37; o = P(0, 0); p = along(o, 270 + th, L); r, h = L * sin(th), L * cos(th); close(sin(th), .6, "sin"); f.ground(P(-50, 0), P(50, 0), side=1)
    f.path([P(r * math.cos(t / 30 * math.pi), -h + 24 * math.sin(t / 30 * math.pi)) for t in range(61)], color=GREY, dash="6 5", w=1.6); f.seg(o, P(0, -h), color=GREY, dash="5 4", w=1.4); f.rope(o, p); f.dot(P(0, -h))
    f.seg(P(0, -h), p, color=GREY, w=1.2); f.tex(P(r / 2 - 8, -h - 13), "*r*"); f.ball(p, 10); f.angle(o, 270, 270 + th, "", expect=th, r=40, color=INK); f.tex(along(o, 270 + th / 2, 56), "θ"); f.tex(add(along(o, 270 + th, 46), (15, 8)), "*L*")
    fbd(f, p, [Force("*T*", 5, 90 + th, side=-16, off=-36), Force("*mg*", 4, 270, color=PURPLE)], 18, net=(-3, 0))


@fig
def spinning_rope(f):
    L = 380; o = P(0, 0); f.ball(o, 5, fill=INK); T = lambda x: (1 - (x / L) ** 2)
    f.poly([P(0, -7), P(L, -7), P(L, 7), P(0, 7)], fill="#d7ccc8"); r, dr = 180, 26; f.poly([P(r, -7), P(r + dr, -7), P(r + dr, 7), P(r, 7)], fill=ORANGE)
    f.carc(o, 70, 12, 50, color=GREEN, w=2); e = along(o, 50, 70); f.seg(e, along(e, -20, 11), color=GREEN); f.seg(e, along(e, -70, 11), color=GREEN); f.tex(along(o, 32, 88), "ω", color=GREEN)
    y = 44; f.arrow(P(r, y), P(r - 110 * T(r), y), color=RED); f.tex(P(r - 60, y + 17), "*T*(*r*)", color=RED); f.arrow(P(r + dr, y), P(r + dr + 110 * T(r + dr), y), color=BLUE); f.tex(P(r + dr + 56, y + 17), "*T*(*r* + *dr*)", color=BLUE)
    assert T(r) > T(r + dr); f.dim(P(0, -26), P(r, -26), "*r*", off=-14); f.tex(P(r + dr / 2, -24), "*dr*", color=ORANGE); f.dim(P(0, -58), P(L, -58), "*L*", off=-14)


# ---------------------------------------------------------------- practice and exercises
@fig
def ab_floor(f):
    f.ground(P(-30, 0), P(220, 0)); f.block(P(70, 0), 120, 44, label="*B*"); f.block(P(70, 44), 60, 34, label="*A*", fill=FILL_BLUE); f.arrow(P(130, 22), P(190, 22), color=RED); f.tex(P(204, 22), "*F*", color=RED)


def hill(f, a1, a2, h, b1, b2, l1, l2):
    """Smooth pulley on top of a two-sided hill with base angles a1 (left) and a2 (right)."""
    top = P(0, h); L, R = P(-h / tan(a1), 0), P(h / tan(a2), 0); f.poly([L, R, top], fill=FILL_GREY); s1, s2 = h / sin(a1), h / sin(a2)
    f.angle(L, 0, a1, "", expect=a1, r=34, color=INK); f.angle(R, 180 - a2, 180, "", expect=a2, r=34, color=INK); f.tex(along(L, a1 / 2, 54), l1); f.tex(along(R, 180 - a2 / 2, 50), l2)
    at1 = lambda s, n=0: along(along(top, 180 + a1, s), 90 + a1, n); at2 = lambda s, n=0: along(along(top, -a2, s), 90 - a2, n)
    pc = P(0, h + 20); f.seg(top, pc, w=3); r = 14
    for at, ang, b, m in ((at1, a1, b1, 1), (at2, -a2, b2, -1)):
        n = along(pc, ang + 90, r); q = along(n, (180 + a1) if m > 0 else -a2, b - 24 + 20 * sin(abs(ang))); f.rope(n, q)
        f.block(at(b), 48, 34, ang)
    f.pulley(pc, r); return at1, at2


@fig
def double_slope(f):
    a1, a2 = 32, 50; A, B = hill(f, a1, a2, 150, 120, 90, "θ_1", "θ_2"); f.tex(A(120, 17), "*A*"); f.tex(B(90, 17), "*B*"); f.tex(A(150, -20), "rough", size=16); f.tex(B(95, -38), "smooth", size=16)


@fig
def vx_vy(f):
    for k, (fn, y, nm) in enumerate(((lambda t: 2 * t if t <= 1 else max(0, 4 - 2 * t), 2, "*v*_x (m/s)"), (lambda t: min(t, 1), 1, "*v*_y (m/s)"))):
        g = Graph(f, P(250 * k, 0), 170, 120, (0, 3), (0, 2.3)); g.axes("*t* (s)", nm); kn = ((0, 1, 2, 3)); f.path([g.at(t, fn(t)) for t in kn], color=RED, w=3)
        for t in (1, 2, 3): g.xtick(t, str(t))
        for v in (1, 2): g.ytick(v, str(v))
        close(slope(fn, .5), (2, 1)[k], "slope", 1e-6); close(slope(fn, 1.5), (-2, 0)[k], "slope", 1e-6)
        g.vline(1, 0, y); g.hline(y, 0, 1)


@fig
def spring_cut(f):
    f.ground(P(-50, 0), P(50, 0), side=1); f.rope(P(0, 0), P(0, -46)); f.block(P(0, -80), 50, 34, label="*A*"); f.spring(P(0, -80), P(0, -160)); f.block(P(0, -194), 50, 34, label="*B*"); f.tex(P(14, -23), "string", anchor="start", size=16); f.tex(P(22, -120), "spring", anchor="start", size=16)


@fig
def painter(f):
    f.ground(P(-60, 250), P(60, 250), side=1); f.pulley(P(0, 214), 18, hang=P(0, 250)); f.poly([P(-70, 0), P(80, 0), P(80, 14), P(-70, 14)], fill="#d7ccc8"); f.rope(P(-18, 214), P(-18, 14)); f.rope(P(18, 214), P(18, 74))
    x = 46; f.ball(P(x, 112), 11, fill="#ffcc80"); f.seg(P(x, 101), P(x, 54), w=3.4); f.seg(P(x, 54), P(x - 10, 15), w=3.4); f.seg(P(x, 54), P(x + 10, 15), w=3.4); f.seg(P(x, 90), P(18, 88), w=3); f.seg(P(x, 84), P(18, 76), w=3)
    f.tex(P(x + 20, 70), "60 kg", anchor="start", size=16); f.tex(P(90, 6), "20 kg", anchor="start", size=16)


def hang(f, la, lb):
    f.ground(P(-90, 60), P(110, 60), side=1); R = 18; c = P(-30 - 0, -70); f.rope(P(c[0] - R, 60), P(c[0] - R, -70)); f.rope(P(c[0] + R, -70), P(c[0] + R, 10)); c2 = P(c[0] + 2 * R, 10); f.pulley(c2, R, hang=P(c2[0], 60)); f.pulley(c, R)
    f.rope(P(c2[0] + R, 10), P(c2[0] + R, -90)); f.rope(P(c[0], -70), P(c[0], -110)); f.block(P(c[0], -154), 56, 44); f.tex(P(c[0], -132), "*A*"); f.tex(P(c[0] - 36, -132), la, anchor="end", size=16); f.block(P(c2[0] + R, -120), 32, 30); f.tex(P(c2[0] + R, -105), "*B*"); f.tex(P(c2[0] + R + 24, -105), lb, anchor="start", size=16)


@fig
def hang_movable(f): hang(f, "4 kg", "1 kg")


@fig
def plank(f):
    f.ground(P(-30, 0), P(330, 0)); f.poly([P(0, 0), P(300, 0), P(300, 22), P(0, 22)], fill="#d7ccc8"); f.block(P(16, 22), 32, 28); f.tex(P(16, 68), "1 kg", size=16); f.open_arrow(P(40, 38), P(100, 38)); f.tex(P(130, 40), "3 m/s", color=GREEN, size=16); f.tex(P(180, 10), "2 kg", size=16); f.dim(P(0, -24), P(300, -24), "1.5 m", off=-15)


@fig
def rotor(f):
    r, h = 110, 170; f.seg(P(-r, 0), P(-r, h), w=3); f.seg(P(r, 0), P(r, h), w=3); f.path([P(r * math.cos(t), h + 18 * math.sin(t)) for t in [2 * math.pi * i / 60 for i in range(61)]], color=INK, w=2); f.path([P(r * math.cos(t), 18 * math.sin(t)) for t in [math.pi + math.pi * i / 30 for i in range(31)]], color=INK, w=2)
    f.seg(P(0, -30), P(0, h + 40), color=GREY, dash="8 4 2 4", w=1.4); f.tex(P(16, h + 34), "axis", anchor="start", size=16); p = P(r - 12, 80); f.ball(p, 11); fbd(f, p, [Force("*N*", 70, 180), Force("*f*", 46, 90, color=ORANGE, side=15, off=-10), Force("*mg*", 46, 270, color=PURPLE, side=-22, off=-8)], 1, net=(-70, 0)); f.dim(P(0, 22), P(r, 22), "*r*", off=14)


@fig
def xt_graph(f):
    g = Graph(f, P(0, 0), 300, 130, (-2, 8), (0, 4)); g.axes("*t* (s)", "*x* (m)"); f.path([g.at(-2, 0), g.at(0, 0), g.at(4, 3), g.at(7.6, 3)], color=RED, w=3); g.vline(4, 0, 3); g.hline(3, 0, 4); g.ytick(3, "3"); g.xtick(4, "4"); f.tex(add(g.at(0, 0), (-9, -16)), "0"); close((3 - 0) / 4, .75, "velocity")


@fig
def deflect(f):
    L = 150; o = P(0, 0); a, b = P(L, 0), along(o, 45, L); f.arrow(o, a, color=BLUE); f.arrow(o, b, color=GREEN); f.arrow(a, b, color=RED); f.angle(o, 0, 45, "45°", expect=45, r=34, lr=56, color=INK)
    close(dist(a, b), 2 * L * sin(22.5), "impulse"); f.tex(P(L / 2, -16), "*p* before", color=BLUE); f.tex(add(mul(b, .5), (-12, 14)), "*p* after", color=GREEN, anchor="end"); f.tex(add(mul(add(a, b), .5), (14, 0)), "*J*", color=RED, anchor="start")


# ---------------------------------------------------------------- tests (no answers on these)
@fig
def test_blow(f):
    F = lambda t: 300 * t if t <= 2 else 300 * (6 - t) / 2
    close(area(F, 0, 2) + area(F, 2, 6), 1800, "impulse in mN s"); g = Graph(f, P(0, 0), 300, 170, (0, 7), (0, 680)); g.axes("*t* (ms)", "*F* (N)"); f.path([g.at(0, 0), g.at(2, 600), g.at(6, 0)], color=RED, w=3); g.vline(2, 0, 600); g.hline(600, 0, 2)
    g.ytick(600, "600"); g.xtick(2, "2"); g.xtick(6, "6"); f.tex(add(g.at(0, 0), (-9, -16)), "0")


@fig
def test_atwood(f): two_masses(f, P(0, 0), 2, 3, "2 kg", "3 kg", 1)


@fig
def test_friction_graph(f):
    g = Graph(f, P(0, 0), 320, 180, (0, 16), (0, 10)); g.axes("applied *F* (N)", "friction *f* (N)"); f.path([g.at(0, 0), g.at(8, 8)], color=RED, w=3); f.seg(g.at(8, 8), g.at(8, 6), color=RED, w=1.6, dash="3 4"); f.seg(g.at(8, 6), g.at(15.6, 6), color=RED, w=3)
    for v in (6, 8): g.hline(v, 0, 8, w=1.2); g.ytick(v, str(v))
    g.vline(8, 0, 6, w=1.2); g.xtick(8, "8"); g.xtick(12, "12")


@fig
def test_movable(f):
    f.ground(P(-110, 0), P(140, 0)); f.seg(P(140, 0), P(140, -170), w=2.4); R = 16; h = 14; f.pulley(P(172, 8 + h), R, hang=P(140, 0)); f.block(P(-5, 0), 190, h, fill=FILL_GREY); f.block(P(-50, h), 56, 40, label="*A*"); f.tex(P(-50, 72), "4 kg", size=16); f.rope(P(-22, 24 + h), P(172, 24 + h))
    c2 = P(204, -100); f.rope(P(188, 8 + h), P(188, -100)); f.pulley(c2, R); f.rope(P(220, -100), P(220, 60)); f.ground(P(190, 60), P(250, 60), side=1); f.rope(P(204, -116), P(204, -140)); f.block(P(204, -180), 50, 40, label="*B*"); f.tex(P(238, -160), "8 kg", anchor="start", size=16); f.tex(P(-5, -22), "plank, 2 kg, on a smooth table", size=16)


@fig
def test_wedge_cases(f):
    f.ground(P(-30, 0), P(270, 0)); I = Incline(f, P(0, 0), A37, 260, label="37°"); f.block(I.at(150), 52, 36, A37); f.tex(I.at(150, 18), "2 kg", size=16); acc(f, P(-20, 90), P(-80, 90), off=-16)


@fig
def upper_pull(f):
    f.ground(P(-90, 0), P(100, 0)); f.block(P(0, 0), 130, 36, fill=FILL_BLUE, label="*B*, 2 kg"); f.block(P(0, 36), 76, 36, label="*A*, 4 kg"); f.arrow(P(38, 54), P(94, 54), color=RED); f.tex(P(100, 54), "*F*", color=RED, anchor="start")
    x = 290; s = 3.6; close((20 - 6) / 2, 7, "B"); f.block(P(x, 0), 130, 36, fill=FILL_BLUE, label="*B*"); f.arrow(P(x - 20, 41), P(x - 20 + 20 * s, 41), color=RED); f.tex(P(x + 16, 58), "20 N, from *A*", color=RED, size=16)
    f.arrow(P(x + 11, -6), P(x + 11 - 6 * s, -6), color=ORANGE); f.tex(P(x, -24), "6 N, from the floor", color=ORANGE, size=16); acc(f, P(x + 84, 18), P(x + 124, 18), "7 m/s^2", off=18)


@fig
def test_bucket(f):
    I = Incline(f, P(0, 0), A37, 270, label="37°"); f.block(I.at(130), 56, 40, A37); f.tex(I.at(130, 20), "5 kg", size=16); f.rope(I.at(158, 26), I.at(270, 26)); pc = along(I.at(270, 26), I.normal + 180, 15); f.seg(I.at(270), pc, w=3); f.pulley(pc, 15); x = pc[0] + 15
    f.rope(P(x, pc[1]), P(x, pc[1] - 70)); y = pc[1] - 70; f.path([P(x - 22, y - 12), P(x, y), P(x + 22, y - 12)], color=ROPE, w=2); f.poly([P(x - 22, y - 12), P(x + 22, y - 12), P(x + 16, y - 56), P(x - 16, y - 56)], fill=FILL_BLUE); f.tex(P(x + 30, y - 34), "bucket", anchor="start", size=16)


@fig
def test_two_strings(f):
    s = 260; f.seg(P(0, 40), P(0, -0.8 * s - 40), w=4); a, b, p = P(0, 0), P(0, -0.8 * s), P(0.3 * s, -0.4 * s); close(dist(a, p) / s, .5, "upper string"); close(dist(b, p) / s, .5, "lower string")
    f.rope(a, p); f.rope(b, p); f.ball(p, 10); f.dot(a); f.dot(b); f.tex(add(mul(add(a, p), .5), (26, 12)), "0.5 m", size=16); f.tex(add(mul(add(b, p), .5), (26, -12)), "0.5 m", size=16); f.dim(P(-26, 0), P(-26, -0.8 * s), "0.8 m", off=-34)
    f.carc(P(0, 40), 22, 200, 340, color=GREEN, w=2); e = along(P(0, 40), 340, 22); f.seg(e, along(e, 215, 10), color=GREEN); f.seg(e, along(e, 285, 10), color=GREEN); f.tex(P(36, 44), "ω", color=GREEN)


@fig
def test_wedge_free(f):
    f.ground(P(-30, 0), P(230, 0)); I = Incline(f, P(0, 0), 45, 230, label="45°"); f.block(I.at(160), 44, 34, 45); f.tex(I.at(160, 17), "*m*"); f.tex(P(120, 34), "*M*")


@fig
def test_cart(f):
    f.ground(P(-60, -30), P(250, -30)); f.poly([P(0, -16), P(170, -16), P(170, 90), P(0, 90)], fill=FILL_GREY)
    for x in (34, 136): f.ball(P(x, -18), 12, fill="#ffffff")
    f.block(P(70, 90), 46, 34, label="*A*"); pc = P(170 + 9, 107); f.seg(P(170, 90), pc, w=3); f.rope(P(93, 119), P(179, 119)); f.pulley(pc, 12); f.rope(P(191, 107), P(191, 60)); f.poly([P(171, 26), P(211, 26), P(211, 60), P(171, 60)]); f.tex(P(191, 43), "*B*"); f.tex(P(85, 40), "cart"); acc(f, P(225, 100), P(275, 100))


@fig
def test_turntable(f):
    e = 0.36; R = 225; el = lambda r: [P(r * math.cos(2 * math.pi * i / 80), e * r * math.sin(2 * math.pi * i / 80)) for i in range(81)]; f.fill(el(R), FILL_GREY); f.path(el(R), color=INK, w=2); f.dot(P(0, 0)); f.seg(P(0, 0), P(0, 70), color=GREY, dash="8 4 2 4", w=1.4)
    u = 10; f.rope(P(10 * u, 8), P(15 * u, 8)); f.block(P(10 * u, 0), 18, 16); f.block(P(15 * u, 0), 18, 16, fill=FILL_BLUE); f.tex(P(10 * u, 28), "*A*"); f.tex(P(15 * u, 28), "*B*"); f.dim(P(0, -14), P(10 * u, -14), "", off=-14); f.tex(P(56, -26), "10 cm", size=16); f.dim(P(0, -42), P(15 * u, -42), "", off=-14); f.tex(P(70, -54), "15 cm", size=16)


@fig
def test_pile(f):
    f.ground(P(-30, 0), P(330, 0)); f.block(P(130, 0), 220, 34, label="*B*, 2 kg"); f.block(P(60, 34), 26, 32, fill=FILL_BLUE); f.tex(P(60, 82), "*A*, 2 kg", size=16); f.arrow(P(73, 50), P(124, 50), color=RED); f.tex(P(134, 50), "*F* = 3*t*", color=RED, anchor="start"); f.dim(P(73, -20), P(240, -20), "2 m", off=-15)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_4: {len(FIGS)} figures ok")
