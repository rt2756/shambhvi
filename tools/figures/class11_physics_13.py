"""Figures for class 11 physics Ch 13, Oscillations. Curves come from the formulas, forces are drawn to scale and add up to the stated net force,
and marked points, times and angles are asserted."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/13")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
WATER, WALL, STEEL, WOOD = "#bbdefb", "#d7ccc8", "#cfd8dc", "#ffe0b2"
pi, cos, sin, sqrt = math.pi, math.cos, math.sin, math.sqrt
def rect(f, x, y, w, h, fill=WATER): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def fillr(f, x, y, w, h, color): f.fill([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], color)
def T16(f, p, s, **kw): f.tex(p, s, **{"size": 16, **kw})
def lab(f, g, x, y, s, dx=0, dy=0, **kw): f.tex(add(g.at(x, y), (dx, dy)), s, **kw)
def wall(f, x, y0, y1, side): f.ground(P(x, y0), P(x, y1), side=side)
def turn(f, c, r, a1, a2, color=RED, w=2.4):
    """Curved arrow round c from angle a1 to a2 (degrees)."""
    n = 30; f.path([along(c, a1 + (a2 - a1) * i / n, r) for i in range(n)], color=color, w=w); s = 1 if a2 > a1 else -1; q = along(c, a2, r); f.arrow(along(q, a2 - 90 * s, 12), q, color=color, w=w)


@fig
def periodic3(f):
    for k, (s, ylab) in enumerate((("(a) insect on a ramp", "*h*"), ("(b) child on a step", "*h*"), ("(c) bouncing ball", "*h*"))):
        g = Graph(f, P(0, -190 * k), 420, 100, (0, 3), (0, 1.1)); g.axes("*t*", ylab); T16(f, P(470, -190 * k + 78), s, anchor="start")
        if k == 0: ps = [(i + a, b) for i in range(3) for a, b in ((0, 0), (.7, 1), (1, 0))]; t0 = 0
        elif k == 1: ps = [(i + a, b) for i in range(3) for a, b in ((0, 0), (.3, 0), (.38, 1), (.75, 1), (.83, 0), (1, 0))]; t0 = 0
        else: ps = [(i / 100, 1 - (2 * (i / 100 % 1)) ** 2 if i / 100 % 1 <= .5 else 1 - (2 * (1 - i / 100 % 1)) ** 2) for i in range(300)]; t0 = 0
        f.path([g.at(*p) for p in ps], color=BLUE); a = t0 + (1 if k < 2 else 1); f.dim(add(g.at(a, 0), (0, -22)), add(g.at(a + 1, 0), (0, -22)), "*T*", off=-14)
        for t in (a, a + 1): f.seg(g.at(t, 0), add(g.at(t, 0), (0, -28)), color=GREY, w=1.4)


@fig
def sum_sines(f):
    g = Graph(f, P(0, 0), 440, 220, (0, 2), (-5.6, 5.6)); g.axes("*t*", "*x*")
    a = lambda t: 3 * sin(2 * pi * t); b = lambda t: 4 * cos(2 * pi * t); s = lambda t: a(t) + b(t); ph = math.atan2(4, 3); m = (pi / 2 - ph) / 2 / pi
    g.curve(a, 0, 2, color=GREEN, w=2, dash="6 5"); g.curve(b, 0, 2, color=PURPLE, w=2, dash="6 5"); g.curve(s, 0, 2, color=RED, w=3); close(s(m), 5, "top of the sum"); close(s(m + 1), 5, "again after T")
    f.dot(g.at(m, 5), color=RED); f.dot(g.at(m + 1, 5), color=RED); f.dim(g.at(m, 5.3), g.at(m + 1, 5.3), "*T*", off=12)
    for y, t in ((3, "3"), (4, "4"), (5, "5")): g.ytick(y, t, size=15)
    T16(f, P(470, 200), "sum", color=RED, anchor="start"); T16(f, P(470, 175), "3 sin *ωt*", color=GREEN, anchor="start"); T16(f, P(470, 150), "4 cos *ωt*", color=PURPLE, anchor="start")


@fig
def snap(f):
    A = 150
    for k, s in enumerate(("0", "*T*/8", "*T*/4", "3*T*/8", "*T*/2", "5*T*/8", "3*T*/4", "7*T*/8", "*T*")):
        y = -34 * k; x = A * cos(k * pi / 4); f.seg(P(-A - 12, y), P(A + 12, y), color=GREY, w=1.2); f.ball(P(x, y), 9); T16(f, P(-A - 62, y), "*t* = " + s, size=15)
        v = -sin(k * pi / 4)
        if abs(v) > .01: f.arrow(P(x, y + 13), P(x + 48 * v, y + 13), color=GREEN, w=2.2, head=8)
    for x, s in ((-A, "–*A*"), (0, "0"), (A, "*A*")): f.seg(P(x, 14), P(x, -34 * 8 - 14), color=GREY, dash="4 5", w=1.4); T16(f, P(x, 28), s)
    T16(f, P(A + 40, -34), "green: velocity", color=GREEN, anchor="start")


@fig
def compare3(f):
    for k, (s, u, w) in enumerate((("amplitude", lambda t: .5 * cos(2 * pi * t), "2 and 1"), ("phase constant", lambda t: cos(2 * pi * t - pi / 4), "0 and –*π*/4"), ("angular frequency", lambda t: cos(4 * pi * t), "*ω* and 2*ω*"))):
        g = Graph(f, P(250 * k, 0), 180, 130, (0, 2), (-1.15, 1.15)); g.axes("*t*", "*x*"); g.curve(lambda t: cos(2 * pi * t), 0, 2, color=BLUE); g.curve(u, 0, 2, color=RED, w=2.4)
        T16(f, P(250 * k + 95, -24), "different"); T16(f, P(250 * k + 95, -44), s, bold=True)


@fig
def ref_circle(f):
    R, a = 110, 50; o = P(0, 0); f.circle(o, R); f.arrow(P(-140, 0), P(145, 0), w=1.8, head=9); f.arrow(P(0, -130), P(0, 140), w=1.8, head=9); f.tex(P(158, 0), "*x*"); f.tex(P(0, 153), "*y*")
    p = along(o, a, R); q = P(p[0], 0); f.seg(o, p, color=BLUE, w=2.6); f.seg(p, q, color=GREY, dash="5 4"); f.ball(p, 7); f.dot(q, color=RED); s = along(o, 15, R); f.seg(o, s, color=GREY, dash="5 4")
    T16(f, add(p, (16, 12)), "P"); T16(f, P(q[0] + 4, -17), "P′", color=RED); T16(f, along(o, a + 14, 62), "*A*", color=BLUE); T16(f, along(o, 15, R + 46), "P at *t* = 0", color=GREY)
    f.angle(o, 0, 15, "*φ*".replace("*", ""), expect=15, r=44, lr=60, color=PURPLE); f.angle(o, 15, a, "ωt", expect=35, r=34, lr=54, color=RED); turn(f, o, R + 14, 62, 88); T16(f, along(o, 76, R + 30), "*ω*", color=RED)
    f.arrow(P(0, -150), P(q[0], -150), color=RED, w=2.4); f.seg(P(0, -140), P(0, -158), w=1.4); T16(f, P(q[0] / 2, -170), "*x* = *A* cos(*ωt* + *φ*)", color=RED); close(q[0], R * cos(d2r(a)), "x")


def circ(f, c, r, start, sense, T, rad, name=None):
    """One circle with axes, start point P at angle `start`, arrow for the sense (1 anticlockwise)."""
    f.circle(c, r); f.arrow(add(c, (-r - 26, 0)), add(c, (r + 30, 0)), w=1.8, head=9); f.arrow(add(c, (0, -r - 26)), add(c, (0, r + 30)), w=1.8, head=9); T16(f, add(c, (r + 42, 0)), "*x*"); T16(f, add(c, (0, r + 42)), "*y*")
    p = along(c, start, r); f.seg(c, p, color=BLUE, w=2.6); f.ball(p, 7); turn(f, c, r + 13, start + 14 * sense, start + 50 * sense)
    return p


@fig
def two_circles(f):
    p = circ(f, P(0, 0), 80, 45, 1, 4, "A"); T16(f, add(p, (52, 4)), "P (*t* = 0)"); f.angle(P(0, 0), 0, 45, "45°", expect=45, r=26, lr=45); T16(f, along(P(0, 0), 62, 48), "*A*", color=BLUE); T16(f, P(0, -130), "(a) *T* = 4 s, anticlockwise")
    c = P(330, 0); p = circ(f, c, 80, 90, -1, 30, "B"); T16(f, add(p, (-46, 10)), "P (*t* = 0)"); T16(f, add(c, (-14, 42)), "*B*", color=BLUE); T16(f, P(330, -130), "(b) *T* = 30 s, clockwise")


@fig
def circle_va(f):
    R, a = 120, 45
    for x0, kind in ((0, "v"), (330, "a")):
        o = P(x0, 0); f.circle(o, R); f.arrow(P(x0 - 130, 0), P(x0 + 140, 0), w=1.8, head=9); f.tex(P(x0 + 153, 0), "*x*"); p = along(o, a, R); f.seg(o, p, color=GREY, w=1.8); f.ball(p, 7); f.angle(o, 0, a, "ωt + φ", expect=a, r=22, lr=59)
        q = P(p[0], 0); f.seg(p, q, color=GREY, dash="5 4"); f.dot(q, color=RED)
        L = 80; ang = a + 90 if kind == "v" else a + 180; tip = along(p, ang, L); f.arrow(p, tip, color=BLUE if kind == "v" else GREEN); f.seg(tip, P(tip[0], 0), color=GREY, dash="3 4")
        f.arrow(P(p[0], -24), P(tip[0], -24), color=RED); close(tip[0] - p[0], -L * (sin(d2r(a)) if kind == "v" else cos(d2r(a))), kind)
        T16(f, along(tip, ang, 18) if kind == "v" else add(tip, (-24, 6)), "*ωA*" if kind == "v" else "*ω*^2*A*", color=BLUE if kind == "v" else GREEN); T16(f, P((p[0] + tip[0]) / 2, -44), "–*ωA* sin(*ωt* + *φ*)" if kind == "v" else "–*ω*^2*A* cos(*ωt* + *φ*)", color=RED)
        T16(f, P(x0, -146), "velocity" if kind == "v" else "acceleration", bold=True)


@fig
def xva(f):
    for k, (s, fn, c, top) in enumerate((("*x*", lambda t: cos(2 * pi * t), BLUE, "*A*"), ("*v*", lambda t: -sin(2 * pi * t), GREEN, "*ωA*"), ("*a*", lambda t: -cos(2 * pi * t), RED, "*ω*^2*A*"))):
        g = Graph(f, P(0, -150 * k), 430, 96, (0, 1.75), (-1.1, 1.1)); g.axes("*t*", s); g.curve(fn, 0, 1.7, color=c); g.ytick(1, top); g.ytick(-1, "–" + top)
        for t in (.25, .5, .75, 1, 1.25, 1.5): g.xtick(t)
        if k == 2:
            for t, u in ((.25, "*T*/4"), (.5, "*T*/2"), (.75, "3*T*/4"), (1, "*T*")): T16(f, P(430 * t / 1.75, -150 * k - 20), u, size=15)
    for t in (.25, .5, .75, 1): f.seg(P(430 * t / 1.75, 100), P(430 * t / 1.75, -308), color=GREY, dash="3 5", w=1.2)


@fig
def spring_block(f):
    for k, (x, s) in enumerate(((0, "centre: spring relaxed"), (45, "pulled right: force to the left"), (-45, "pushed left: force to the right"))):
        y = -105 * k; wall(f, 0, y, y + 62, 1); f.ground(P(0, y), P(330, y)); f.spring(P(0, y + 22), P(140 + x, y + 22)); mid = f.block(P(162 + x, y), 44, 44, label="*m*"); f.seg(P(162, y - 4), P(162, y + 66), color=GREY, dash="4 4", w=1.4)
        if x: f.arrow(P(162 + x, y + 54), P(162, y + 54), color=RED); T16(f, P(162 + (x + 34 if x > 0 else x - 24), y + 56), "*F*", color=RED)
        T16(f, P(350, y + 24), s, anchor="start")
    T16(f, P(162, 80), "*x* = 0", color=GREY)


@fig
def two_springs(f):
    for k, x in enumerate((0, 40)):
        y = -115 * k; wall(f, 0, y, y + 62, 1); wall(f, 380, y, y + 62, -1); f.ground(P(0, y), P(380, y)); f.spring(P(0, y + 22), P(168 + x, y + 22)); f.spring(P(212 + x, y + 22), P(380, y + 22)); f.block(P(190 + x, y), 44, 44, label="*m*"); f.seg(P(190, y - 4), P(190, y + 74), color=GREY, dash="4 4", w=1.4)
        T16(f, P(84, y + 46), "*k*"); T16(f, P(300 + x / 2, y + 46), "*k*")
        if x: f.dim(P(190, y + 66), P(190 + x, y + 66), "*x*", off=12)
    y = -165; T16(f, P(-6, y), "horizontal forces on the block:", anchor="start"); c = P(330, y); f.arrow(c, P(270, y), color=RED); f.arrow(P(330, y - 24), P(270, y - 24), color=PURPLE); f.dot(c); f.dot(P(330, y - 24)); T16(f, P(345, y + 2), "*kx*: left spring pulls", color=RED, anchor="start"); T16(f, P(345, y - 24), "*kx*: right spring pushes", color=PURPLE, anchor="start")


@fig
def vertical_spring(f):
    k = 20.; mg = 60 / k * k                                           # mg = 60, scale: 1 unit = 1 px of sag
    for i, (x, ext, s) in enumerate(((0, 0, "no load"), (130, 60, "balance"), (260, 95, "pulled down by *x*"))):
        f.ground(P(x - 30, 0), P(x + 30, 0), side=1); L = 90 + ext; f.spring(P(x, 0), P(x, -L)); 
        if i: f.block(P(x, -L - 36), 40, 36, label="*m*")
        T16(f, P(x, 28), s)
    f.seg(P(-30, -90), P(170, -90), color=GREY, dash="4 4", w=1.4); f.seg(P(100, -150), P(330, -150), color=GREY, dash="4 4", w=1.4); f.dim(P(74, -90), P(74, -150), "*δ*", off=-14); f.dim(P(310, -150), P(310, -185), "*x*", off=14); f.seg(P(262, -185), P(330, -185), color=GREY, dash="4 4", w=1.4)
    c1, c2 = P(440, -120), P(570, -120)
    for c, F, s in ((c1, 60, "*kδ*"), (c2, 95, "*k*(*δ* + *x*)")):
        fbd(f, c, [Force(s, F, 90), Force("*mg*", 60, -90, color=BLUE)], 1, net=(0, F - 60)); f.dot(c)
    T16(f, P(440, 28), "balance: net 0"); T16(f, P(590, 28), "pulled down: net *kx* up")


@fig
def series_parallel(f):
    f.ground(P(-30, 0), P(30, 0), side=1); f.spring(P(0, 0), P(0, -70), coils=5); f.dot(P(0, -70)); f.spring(P(0, -70), P(0, -150), coils=6); f.block(P(0, -184), 40, 34, label="*m*"); T16(f, P(26, -34), "*k*_1"); T16(f, P(26, -110), "*k*_2"); T16(f, P(0, -206), "in series")
    x = 170; f.ground(P(x - 40, 0), P(x + 40, 0), side=1); f.spring(P(x - 22, 0), P(x - 22, -120)); f.spring(P(x + 22, 0), P(x + 22, -120)); f.block(P(x, -154), 70, 34, label="*m*"); T16(f, P(x - 48, -60), "*k*_1"); T16(f, P(x + 50, -60), "*k*_2"); T16(f, P(x, -206), "in parallel")
    x = 350; y = -154; wall(f, x, y, y + 60, 1); wall(f, x + 230, y, y + 60, -1); f.ground(P(x, y), P(x + 230, y)); f.spring(P(x, y + 20), P(x + 95, y + 20), coils=6); f.spring(P(x + 135, y + 20), P(x + 230, y + 20), coils=6); f.block(P(x + 115, y), 40, 40, label="*m*"); T16(f, P(x + 48, y + 44), "*k*_1"); T16(f, P(x + 184, y + 44), "*k*_2"); T16(f, P(x + 115, -206), "one on each side")


@fig
def energy_t(f):
    g = Graph(f, P(0, 0), 430, 150, (0, 1.25), (0, 1.1)); g.axes("*t*", "energy"); K = lambda t: sin(2 * pi * t) ** 2; U = lambda t: cos(2 * pi * t) ** 2
    g.curve(K, 0, 1.25, color=RED); g.curve(U, 0, 1.25, color=BLUE); f.seg(g.at(0, 1), g.at(1.25, 1), color=GREEN, w=2.6)
    for t, u in ((.25, "*T*/4"), (.5, "*T*/2"), (.75, "3*T*/4"), (1, "*T*")): g.xtick(t, u); close(K(t) + U(t), 1, "sum")
    T16(f, P(455, 150), "*E* = ½*kA*^2", color=GREEN, anchor="start"); T16(f, P(455, 120), "*K* (starts at 0)", color=RED, anchor="start"); T16(f, P(455, 95), "*U* (starts at *E*)", color=BLUE, anchor="start"); f.dim(add(g.at(.25, 0), (0, -38)), add(g.at(.75, 0), (0, -38)), "period of *K*: *T*/2", off=-15)


@fig
def energy_x(f):
    g = Graph(f, P(0, 0), 380, 190, (-1.2, 1.2), (0, 1.15)); g.axes("*x*", "energy"); U = lambda x: x * x; K = lambda x: 1 - x * x
    g.curve(U, -1, 1, color=BLUE); g.curve(K, -1, 1, color=RED); f.seg(g.at(-1, 1), g.at(1, 1), color=GREEN, w=2.6); q = sqrt(.5); close(U(q), K(q), "crossing")
    for x, s in ((-1, "–*A*"), (1, "*A*"), (q, "*A*/√2")): g.vline(x, 0, 1 if abs(x) == 1 else .5); g.xtick(x, s)
    f.dot(g.at(q, .5)); lab(f, g, 1, 1, "*E*", 26, 0, color=GREEN); lab(f, g, -.84, U(.84), "*U*", 18, 12, color=BLUE); lab(f, g, -.42, K(.42), "*K*", -14, 8, color=RED)


@fig
def pendulum(f):
    o, L, th, mg = P(0, 0), 210, 25, 80.; f.ground(P(-40, 0), P(40, 0), side=1); b = along(o, -90 + th, L); f.seg(o, P(0, -L - 14), color=GREY, dash="5 4"); f.rope(o, b); f.path([along(o, -90 + a, L) for a in range(-28, 32, 2)], color=GREY, w=1.4, dash="4 5")
    f.angle(o, 270, 270 + th, "θ", expect=th, r=44, lr=62); T16(f, add(along(o, -90 + th, L / 2), (20, 6)), "*L*"); f.ball(b, 10); T16(f, P(-14, -L - 26), "centre", color=GREY); f.tex(add(along(o, -90 + th / 2, L), (-2, 16)), "*s* = *Lθ*", size=15)
    c = P(290, -110); t = mg * cos(d2r(th)); f.seg(along(c, 270 + th, 100), along(c, 90 + th, 20), color=GREY, dash="4 4", w=1.3)
    fbd(f, c, [Force("*T*", t, 90 + th, color=GREEN), Force("*mg*", mg, -90, color=BLUE)], 1, net=(-t * sin(d2r(th)), t * cos(d2r(th)) - mg)); close(math.hypot(t * sin(d2r(th)), t * cos(d2r(th)) - mg), mg * sin(d2r(th)), "net at the end of the swing")
    f.angle(c, 270, 270 + th, "θ", expect=th, r=34, lr=50); f.dot(c); T16(f, P(290, 6), "forces on the bob")
    d = P(470, -110); f.arrow(d, along(d, 270, mg), color=BLUE); e = along(d, 270 + th, mg * cos(d2r(th))); f.arrow(d, e, color=PURPLE, w=2.2); g2 = along(d, 180 + th, mg * sin(d2r(th))); f.arrow(d, g2, color=RED); f.seg(e, along(d, 270, mg), color=GREY, dash="3 4"); f.seg(g2, along(d, 270, mg), color=GREY, dash="3 4"); f.dot(d)
    T16(f, add(along(d, 270, mg), (0, -15)), "*mg*", color=BLUE); T16(f, add(e, (44, -4)), "*mg* cos *θ*", color=PURPLE); T16(f, add(g2, (-40, 0)), "*mg* sin *θ*", color=RED); T16(f, P(470, 6), "the weight in two parts")


@fig
def sin_theta(f):
    g = Graph(f, P(0, 0), 360, 230, (0, 90), (0, 1.6)); g.axes("*θ*", None or "value"); g.curve(lambda a: d2r(a), 0, 90, color=RED); g.curve(lambda a: sin(d2r(a)), 0, 90, color=BLUE)
    for a in (20, 45, 90): g.xtick(a, f"{a}°")
    for y in (.5, 1, 1.5): g.ytick(y, str(y))
    g.vline(20, 0, .8); lab(f, g, 74, d2r(74), "*θ* in radians", -62, 14, color=RED); lab(f, g, 78, sin(d2r(78)), "sin *θ*", 0, -20, color=BLUE); assert (d2r(20) - sin(d2r(20))) / sin(d2r(20)) < .021


def agm(a, b):
    while abs(a - b) > 1e-14: a, b = (a + b) / 2, sqrt(a * b)
    return a
@fig
def period_error(f):
    ex = lambda a: 1 / agm(1, cos(d2r(a) / 2)); g = Graph(f, P(0, 0), 380, 200, (0, 90), (1, 1.2)); g.axes("amplitude *θ*_0", "*T* / *T*_0", y0=1); g.curve(ex, 0, 90, color=BLUE); close(ex(20), 1.0077, "20 deg", 1e-4); close(ex(90), 1.1803, "90 deg", 1e-4)
    for a in (20, 45, 60, 90): g.xtick(a, f"{a}°")
    for y in (1, 1.05, 1.1, 1.15, 1.2): g.ytick(y, f"{y:.2f}")
    for a, s, dx in ((45, "1.040", -26), (90, "1.180", -30)): f.dot(g.at(a, ex(a)), color=BLUE); lab(f, g, a, ex(a), s, dx, 10, size=15); close(ex(a), float(s), s, 6e-4)


@fig
def phase_graph(f):
    g = Graph(f, P(0, 0), 430, 120, (0, 7.3), (-1.15, 1.15)); g.axes("*t* / s", "*x*"); fn = lambda t: cos(pi * t / 2); g.curve(fn, 0, 7.2)
    for t in range(1, 8): g.xtick(t, str(t), size=15)
    for t in (0, 1, 2, 4, 5, 6, 7): f.dot(g.at(t, fn(t)), color=RED)


@fig
def points_graph(f):
    g = Graph(f, P(0, 0), 430, 120, (0, 1.9), (-1.15, 1.15)); g.axes("*t*", "*x*"); fn = lambda t: cos(2 * pi * t); g.curve(fn, 0, 1.85)
    for i, s in enumerate("ABCDEFGH"):
        t = i / 4; y = fn(t); f.dot(g.at(t, y), color=RED); lab(f, g, t, y, s, 15 if i % 2 else 12 if not i else 0, (-14 if i % 4 == 3 else 12) if i % 2 else (15 if y > 0 else -16), color=RED)


@fig
def ab_line(f):
    f.seg(P(0, 0), P(300, 0), w=2.4)
    for x, s in ((0, "A"), (150, "O"), (300, "B")): f.seg(P(x, -7), P(x, 7), w=2); T16(f, P(x, 24), s)
    f.dim(P(0, -26), P(300, -26), "10 cm", off=-15); f.arrow(P(330, 0), P(390, 0), color=GREEN); T16(f, P(360, 17), "positive", color=GREEN)


@fig
def pulley_spring(f):
    f.ground(P(-60, 0), P(60, 0), side=1); c = P(0, -170); r = 24; f.rope(P(-r, 0), P(-r, -170)); f.spring(P(r, 0), P(r, -100)); f.rope(P(r, -100), P(r, -170)); f.rope(*[along(c, 180 + a, r) for a in range(0, 181, 10)]); f.pulley(c, r - 2); f.seg(c, P(0, -215), w=2.4); f.block(P(0, -251), 40, 36, label="*M*"); T16(f, P(r + 28, -50), "*k*"); T16(f, P(-62, -80), "string")
    d = P(230, -150); f.dot(d); f.arrow(P(222, -150), P(222, -90), color=GREEN); f.arrow(P(238, -150), P(238, -90), color=GREEN); f.arrow(d, P(230, -270), color=BLUE); T16(f, P(204, -96), "*F*", color=GREEN); T16(f, P(256, -96), "*F*", color=GREEN); T16(f, P(256, -262), "*Mg*", color=BLUE); T16(f, P(230, -20), "pulley and block, at rest:"); T16(f, P(230, -42), "2*F* = *Mg*")


@fig
def platform(f):
    w = 98.; n1, n2 = 177., 19.                                          # units: 5 N, m = 50 kg, A w^2 = 7.9
    for x, n, s in ((0, n1, "lowest point: *a* up"), (230, n2, "highest point: *a* down")):
        c = P(x, 0); f.dot(c); fbd(f, c, [Force("*N*", n, 90), Force("*mg*", w, -90, color=BLUE)], .7, net=(0, n - w)); T16(f, P(x, -106), s); f.open_arrow(P(x + 62, 0 if n > w else 50), P(x + 62, 50 if n > w else 0)); T16(f, P(x + 80, 25), "*a*", color=GREEN)
    a = .05 * (4 * pi) ** 2; close(50 * (9.8 + a) / 5, n1, "N down", 1); close(50 * (9.8 - a) / 5, n2, "N up", 1.1)


@fig
def snap_string(f):
    L, H, a0, a1 = 170, 130, 16, 8; o = P(0, 0); f.ground(P(-40, 0), P(40, 0), side=1); g = -L - H; f.ground(P(-150, g), P(170, g)); f.seg(o, P(0, g), color=GREY, dash="4 5")
    f.path([along(o, 270 + a, L) for a in range(-a0, a0 + 1)], color=GREY, w=1.4, dash="4 5"); f.seg(o, along(o, 270 + a0, L), color=GREY, w=1.6); f.ball(along(o, 270 + a0, L), 7, fill="#eeeeee"); b = along(o, 270 + a1, L); f.rope(o, b); f.ball(b, 8); f.arrow(b, add(b, (-62, 0)), color=GREEN); T16(f, add(b, (-74, 10)), "*u*", color=GREEN)
    X = 105.; f.path([P(b[0] - X * i / 30, b[1] - (b[1] - g) * (i / 30) ** 2) for i in range(31)], color=RED, dash="6 4", w=2.2); T16(f, P(14, g + 14), "A"); f.dim(P(112, g), P(112, -L), "*H*", off=-14); f.seg(P(20, -L), P(118, -L), color=GREY, dash="3 4", w=1.2); f.angle(o, 270, 270 + a0, "", expect=a0, r=60); T16(f, add(along(o, 270 + a0, 62), (18, 4)), "*θ*_0", color=BLUE)


@fig
def cork(f):
    for i, (x, dx) in enumerate(((0, 0), (190, 22))):
        fillr(f, x - 80, -120, 160, 100, WATER); f.seg(P(x - 80, -20), P(x + 80, -20), color=BLUE, w=2); rect(f, x - 28, -80 - dx, 56, 90, WOOD); T16(f, P(x, 34), "balance" if not i else "pushed down by *x*")
        if not i: f.dim(P(x + 44, -20), P(x + 44, -80), "*d*", off=14)
        else: f.dim(P(x + 44, -80), P(x + 44, -102), "*x*", off=14); f.seg(P(x + 28, -80), P(x + 54, -80), color=GREY, dash="3 3", w=1.4)
    c = P(360, -50); fbd(f, c, [Force("*F*_b", 82, 90), Force("*mg*", 60, -90, color=BLUE)], 1, net=(0, 22)); f.dot(c); close(82 / 60, 82 / 60, "ratio of depths"); T16(f, P(440, -50), "net *ρ*_l*Agx* up", anchor="start", color=RED)


@fig
def utube(f):
    w, D = 34, 150; x1, x2, y0, up = 0, 150, 0, 34
    out = [P(-w / 2, 190), P(-w / 2, 0)] + [along(P(75, 0), 180 + a, 75 + w / 2) for a in range(0, 181, 6)] + [P(150 + w / 2, 190)]; inn = [P(w / 2, 190), P(w / 2, 0)] + [along(P(75, 0), 180 + a, 75 - w / 2) for a in range(0, 181, 6)] + [P(150 - w / 2, 190)]
    l = 100; liq = [P(-w / 2, l - up)] + [P(-w / 2, 0)] + [along(P(75, 0), 180 + a, 75 + w / 2) for a in range(0, 181, 6)] + [P(150 + w / 2, l + up), P(150 - w / 2, l + up)] + [along(P(75, 0), 360 - a, 75 - w / 2) for a in range(0, 181, 6)] + [P(w / 2, 0), P(w / 2, l - up)]
    f.fill(liq, "#90caf9"); fillr(f, 150 - w / 2, l - up, w, 2 * up, "#ef9a9a"); f.path(out, color=INK, w=2.2); f.path(inn, color=INK, w=2.2); f.seg(P(-40, l), P(200, l), color=GREY, dash="5 4", w=1.4); f.dim(P(-34, l), P(-34, l - up), "*x*", off=-14); f.dim(P(184, l), P(184, l + up), "*x*", off=-14)
    T16(f, P(230, l + 24), "red: not balanced,", anchor="start", color=RED); T16(f, P(230, l + 2), "height 2*x*", anchor="start", color=RED)


@fig
def vtube(f):
    a = 45; o = P(0, 0); L, y, hw = 130, 28, 13
    def arm(ang, l, col): u, n = unit(ang), unit(ang + 90); f.fill([add(o, mul(n, -hw)), add(mul(u, l), mul(n, -hw)), add(mul(u, l), mul(n, hw)), add(o, mul(n, hw))], col)
    arm(135, L - y, "#90caf9"); arm(45, L + y, "#90caf9"); f.fill([P(-hw * sqrt(2), 0), P(0, -hw * sqrt(2)), P(hw * sqrt(2), 0), P(0, hw * sqrt(2))], "#90caf9")
    for s in (1, -1): f.path([P(s * 145 + s * 9, 145 - 9), P(0, -hw * sqrt(2)), P(0, -hw * sqrt(2))], w=2.2, color=INK); f.path([P(s * 145 - s * 9, 145 + 9), P(0, hw * sqrt(2))], w=2.2, color=INK)
    f.seg(P(-150, 0), P(150, 0), color=GREY, dash="4 4", w=1.4); f.angle(o, 0, 45, "45°", expect=45, r=44, lr=64); f.angle(o, 135, 180, "45°", expect=45, r=44, lr=64)
    for ang in (45, 135): q = along(o, ang, L); n = ang - 90 if ang == 45 else ang + 90; f.seg(along(q, n, 18), along(q, n + 180, 18), color=GREY, dash="4 3", w=1.6)
    f.dim(along(along(o, 45, L), -45, 26), along(along(o, 45, L + y), -45, 26), "*y*", off=-14); f.dim(along(along(o, 135, L), 225, 26), along(along(o, 135, L - y), 225, 26), "*y*", off=-14)


@fig
def cone(f):
    h, r = 110, 55; fillr(f, -110, -130, 220, 130, WATER); f.seg(P(-110, 0), P(110, 0), color=BLUE, w=2); f.poly([P(0, -h), P(r * 1.4, h * .4), P(-r * 1.4, h * .4)], fill=WOOD); f.seg(P(-r, 0), P(r, 0), color=BLUE, w=2); f.dim(P(0, 0), P(r, 0), "*r*", off=12); f.dim(P(86, 0), P(86, -h), "*h*", off=14); close(r / h, (r * 1.4) / (h * 1.4), "similar")


@fig
def bowl(f):
    o, R, th = P(0, 0), 150, 25; f.path([along(o, 270 + a, R + 9) for a in range(-62, 63, 2)], color=INK, w=3); b = along(o, 270 + th, R); f.seg(o, b, color=GREY, dash="5 4"); f.seg(o, P(0, -R), color=GREY, dash="5 4"); f.dot(o); T16(f, P(-16, 6), "O"); T16(f, add(along(o, 270 + th, R * .3), (16, 4)), "*R*"); f.angle(o, 270, 270 + th, "θ", expect=th, r=46, lr=64)
    f.block(along(o, 270 + th, R + 8), 22, 14, ang=th); mg = 62.; N = mg * cos(d2r(th)); fbd(f, b, [Force("*N*", N, 90 + th, color=GREEN, off=-6, side=17), Force("*mg*", mg, -90, color=BLUE)], 1, net=(-N * sin(d2r(th)), N * cos(d2r(th)) - mg))


@fig
def physical(f):
    o = P(0, 0); th = 22; d = 90; g = along(o, 270 + th, d); n = 60; f.poly([add(g, add(mul(unit(270 + th), 105 * cos(2 * pi * i / n) * (1 + .12 * sin(4 * pi * i / n)) + 8), mul(unit(th), 58 * sin(2 * pi * i / n)))) for i in range(n)], fill=WOOD); f.seg(o, P(0, -190), color=GREY, dash="5 4"); f.seg(o, g, color=INK, w=1.8); f.dot(o); f.dot(g, color=RED); T16(f, P(-26, 14), "O"); T16(f, add(g, (18, 6)), "G", color=RED)
    f.angle(o, 270, 270 + th, "θ", expect=th, r=36, lr=52); T16(f, add(mul(g, .5), (14, 4)), "*d*"); f.arrow(g, add(g, (0, -80)), color=BLUE); T16(f, add(g, (22, -62)), "*Mg*", color=BLUE)
    c = .69; t = 80 * sin(d2r(th)); fx = add(mul(unit(90 + th), 80 * cos(d2r(th))), mul(unit(th), t * (1 - c)))  # at release: M a_G = -c Mg sin(theta) along the arc, c = Md^2/I_O
    net = add(fx, (0, -80)); want = mul(unit(th), -c * t); close(net[0], want[0], "axis x"); close(net[1], want[1], "axis y"); f.arrow(o, add(o, fx), color=GREEN); T16(f, add(fx, (0, 14)), "push of the axis", color=GREEN)
    f.dim(P(0, -205), P(g[0], -205), "*d* sin *θ*", off=-15); f.seg(add(g, (0, -104)), P(g[0], -210), color=GREY, dash="3 4", w=1.2)
    x = 230; f.ground(P(x - 30, 40), P(x + 30, 40), side=1); f.seg(P(x, 40), P(x, -90), w=2); f.path([P(x + 60 * cos(d2r(a)), -100 + 16 * sin(d2r(a))) for a in range(0, 361, 6)], color=INK, w=2); f.fill([P(x + 60 * cos(d2r(a)), -100 + 16 * sin(d2r(a))) for a in range(0, 360, 6)], STEEL); f.path([P(x + 80 * cos(d2r(a)), -100 + 24 * sin(d2r(a))) for a in range(200, 326, 5)], color=RED, w=2.4); q = P(x + 80 * cos(d2r(325)), -100 + 24 * sin(d2r(325))); f.arrow(add(q, (-11, -7)), q, color=RED, w=2.4); T16(f, P(x, -146), "*θ*", color=RED); T16(f, P(x + 30, -20), "wire"); T16(f, P(x, -180), "twist pendulum")


@fig
def two_bodies(f):
    f.ground(P(-150, -20), P(150, -20)); f.spring(P(-74, 0), P(74, 0)); f.block(P(-92, -20), 36, 40, label="*m*_1"); f.block(P(96, -20), 44, 40, label="*m*_2"); m1, m2 = 2, 3; c = (-92 * m1 + 96 * m2) / (m1 + m2); f.seg(P(c, -30), P(c, 44), color=RED, dash="4 4"); T16(f, P(c, 58), "centre of mass, at rest", color=RED); T16(f, P(-40, 22), "*k*")


@fig
def hoop(f):
    wall(f, -190, -50, 30, 1); f.ground(P(-190, -50), P(130, -50)); f.circle(P(20, 0), 50, color=INK, w=4); f.spring(P(-190, 0), P(20, 0), coils=10); f.dot(P(20, 0)); T16(f, P(-90, 24), "*k*"); f.arrow(P(20, 0), P(84, 0), color=GREEN); T16(f, P(94, 12), "*v*", color=GREEN); f.dot(P(20, -50), color=RED); T16(f, P(20, -74), "point at rest", color=RED); turn(f, P(20, 0), 34, 130, 60, color=PURPLE)


@fig
def wall_bounce(f):
    R = 95; o = P(0, 0); f.circle(o, R); w = -R * sqrt(3) / 2; f.arrow(P(-130, 0), P(135, 0), w=1.8, head=9); f.tex(P(148, 0), "*x*"); f.path([along(o, a, R) for a in range(0, 151, 3)], color=RED, w=4); f.path([along(o, a, R) for a in range(210, 361, 3)], color=RED, w=4); f.path([along(o, a, R) for a in range(150, 211, 3)], color="#ffffff", w=5); f.path([along(o, a, R) for a in range(150, 211, 3)], color=GREY, w=2, dash="4 4")
    f.seg(P(w, -115), P(w, 115), w=3); T16(f, P(w, 130), "wall"); f.seg(o, along(o, 150, R), color=GREY, dash="4 4"); f.seg(o, along(o, 210, R), color=GREY, dash="4 4"); f.angle(o, 0, 150, "150°", expect=150, r=28, lr=46); close(along(o, 150, R)[0], w, "wall meets the circle"); T16(f, P(R + 14, -16), "*A*"); T16(f, P(w - 48, -18), "–0.87 *A*", size=15)


@fig
def phasors(f):
    o = P(0, 0); a, b, ph = 90, 70, 60; p = along(o, 20, a); q = along(p, 20 + ph, b); f.arrow(o, p, color=BLUE); f.arrow(p, q, color=GREEN); f.arrow(o, q, color=RED); f.seg(p, along(p, 20, 70), color=GREY, dash="4 4"); f.angle(p, 20, 20 + ph, "Δφ", expect=60, r=22, lr=42); close(dist(o, q), sqrt(a * a + b * b + 2 * a * b * cos(d2r(ph))), "R"); T16(f, add(mul(p, .5), (6, -16)), "*A*_1", color=BLUE); T16(f, add(q, (14, 12)), "*A*_2", color=GREEN); T16(f, add(mul(q, .5), (-14, 12)), "*A*", color=RED)
    for k, (d, s) in enumerate(((0, "0"), (45, "45°"), (90, "90°"))):
        c = P(290 + 150 * k, 45); f.path([add(c, (55 * cos(2 * pi * i / 90), 55 * cos(2 * pi * i / 90 - d2r(d)))) for i in range(91)], color=PURPLE); f.arrow(add(c, (-66, 0)), add(c, (68, 0)), w=1.3, head=7); f.arrow(add(c, (0, -66)), add(c, (0, 68)), w=1.3, head=7); T16(f, add(c, (0, -84)), "Δ*φ* = " + s)


@fig
def damped(f):
    g = Graph(f, P(0, 0), 430, 190, (0, 10), (-1.1, 1.1)); g.axes("*t*", "*x*"); e = lambda t: math.exp(-.25 * t); g.curve(e, 0, 10, color=GREY, dash="6 5", w=2); g.curve(lambda t: -e(t), 0, 10, color=GREY, dash="6 5", w=2); g.curve(lambda t: e(t) * cos(2 * pi * t / 1.6), 0, 10, n=300); lab(f, g, 4.6, e(4.6), "*A*_0 e^{–bt/2m}", 56, 20, color=GREY); g.ytick(1, "*A*_0")
    g = Graph(f, P(530, 0), 230, 190, (0, 10), (-1.1, 1.1)); g.axes("*t*", "*x*"); w = 1.2; g.curve(lambda t: (1 + w * t) * math.exp(-w * t), 0, 10, color=RED); a, b = .35, w * w / .35; g.curve(lambda t: (b * math.exp(-a * t) - a * math.exp(-b * t)) / (b - a), 0, 10, color=PURPLE); T16(f, P(620, 66), "red: critical", color=RED, anchor="start"); T16(f, P(650, 168), "purple: heavy", color=PURPLE, anchor="start")


@fig
def forced_phasor(f):
    m, k, b, wd = 1, 1, .3, .85; A = 200; ka, ia, ba = k * A, m * wd * wd * A, b * wd * A; o = P(0, 0); F = math.hypot(ka - ia, ba); p = P(ka, 0); q = P(ka, ba); r = P(ka - ia, ba); f.arrow(o, p, color=BLUE); f.arrow(p, q, color=GREEN); f.arrow(q, r, color=PURPLE); f.arrow(o, r, color=RED); close(dist(o, r), F, "F0")
    T16(f, P(ka / 2 + 20, -16), "*kA*", color=BLUE); T16(f, P(ka + 30, ba / 2), "*bω*_d*A*", color=GREEN); T16(f, P(ka - ia / 2, ba + 16), "*mω*_d^2*A*", color=PURPLE); T16(f, add(mul(r, .5), (-20, 8)), "*F*_0", color=RED); f.angle(o, 0, dirto(o, r), "δ", r=26, lr=44)


@fig
def resonance(f):
    g = Graph(f, P(0, 0), 400, 240, (0, 2), (0, 10.5)); g.axes("*ω*_d / *ω*", "*A* / (*F*_0/*k*)"); 
    for z, c, s in ((.1, RED, "light damping"), (.2, PURPLE, "twice as much"), (.6, BLUE, "strong damping")):
        A = lambda x, z=z: 1 / sqrt((1 - x * x) ** 2 + (z * x) ** 2); g.curve(A, 0, 2, color=c, n=400); close(A(1), 1 / z, s)
    T16(f, P(250, 200), "light damping: *b* = 0.1 *mω*", color=RED, anchor="start"); T16(f, P(250, 176), "*b* = 0.2 *mω*", color=PURPLE, anchor="start"); T16(f, P(250, 152), "strong: *b* = 0.6 *mω*", color=BLUE, anchor="start")
    g.vline(1, 0, 10); g.xtick(1, "1"); g.xtick(2, "2"); g.ytick(1, "1"); g.ytick(5, "5"); g.ytick(10, "10")


@fig
def four_pendulums(f):
    for s in (-190, 190): rect(f, s - 14, -14, 28, 28, WALL)
    f.rope(P(-176, 0), P(176, 0))
    for x, l, s in ((-110, 190, "D"), (-35, 140, "C"), (40, 95, "B"), (115, 140, "A")): f.seg(P(x, 0), P(x, -l), w=1.8); f.ball(P(x, -l - 9), 9); T16(f, P(x, -l - 32), s)


# ---------------------------------------------------------------- exercises
@fig
def ex_xt(f):
    for k, s in enumerate("abcd"):
        ox, oy = (k % 2) * 400, -(k // 2) * 190
        if k == 0: g = Graph(f, P(ox, oy), 290, 110, (0, 10), (0, 1.1)); g.axes("*t* / s", "*x*"); g.curve(lambda t: .03 * t + .007 * t * t, 0, 10)
        elif k == 1:
            g = Graph(f, P(ox, oy), 290, 110, (-4, 4), (-1.15, 1.15)); g.axes("*t* / s", "*x*"); ps = []
            for j in (-3, -1, 1): ps += [(j + u, v) for u, v in ((0, 0), (.25, .2), (.45, .7), (.7, 1), (.9, -1), (1.2, -.75), (1.6, -.4), (2, 0))]
            f.path([g.at(*p) for p in ps], color=BLUE)
            for t in (-3, -1, 1, 3): g.xtick(t, str(t).replace("-", "–"), dx=9 if t > -4 else 0, size=14)
        elif k == 2:
            g = Graph(f, P(ox, oy), 290, 110, (0, 13.5), (0, 1.1)); g.axes("*t* / s", "*x*"); f.path([g.at(*p) for p in ((0, .15), (1, 0), (1.3, .35), (1.8, .33), (3, .6), (3.6, .3), (4, 0), (4.9, .25), (5.6, .17), (6.6, .17), (7, 0), (8.3, .95), (8.8, .25), (9.5, .3), (10, 0), (12.2, .35), (13, 0))], color=BLUE)
            for t in (1, 4, 7, 10, 13): g.xtick(t, str(t), size=14)
        else:
            g = Graph(f, P(ox, oy), 290, 110, (-3.2, 3.4), (-1.15, 1.15)); g.axes("*t* / s", "*x*"); g.curve(lambda t: sin(pi * t), -3.1, 3.3, n=200)
            for t in (-3, -2, -1, 1, 2, 3): g.xtick(t, str(t).replace("-", "–"), dx=9 if t % 2 == 0 else -9, size=14)
        T16(f, P(ox + 270, oy + 134), f"({s})")


@fig
def ex_circles(f):
    p = circ(f, P(0, 0), 60, 270, -1, 2, "3"); T16(f, add(p, (48, -14)), "P (*t* = 0)"); T16(f, P(26, -30), "3 cm", color=BLUE); T16(f, P(0, -120), "(a) *T* = 2 s, clockwise")
    c = P(330, 0); p = circ(f, c, 85, 180, 1, 4, "2"); T16(f, add(p, (-52, 20)), "P (*t* = 0)"); T16(f, add(c, (-42, 14)), "2 m", color=BLUE); T16(f, P(330, -130), "(b) *T* = 4 s, anticlockwise")


@fig
def ex_ref4(f):
    for k, (s, A, w, ph) in enumerate((("a", 2, "3", 150), ("b", 1, "1", -30), ("c", 3, "2*π*", -45), ("d", 2, "*π*", 0))):
        c = P(215 * k, 0); r = 26 * A; f.circle(c, r); f.arrow(add(c, (-88, 0)), add(c, (92, 0)), w=1.6, head=8); f.arrow(add(c, (0, -88)), add(c, (0, 92)), w=1.6, head=8); p = along(c, ph, r); f.seg(c, p, color=BLUE, w=2.4); f.ball(p, 6); t0 = ph + (65 if A == 1 else 22); turn(f, c, r + 10, t0, t0 + 50 * 40 / max(r, 40)); T16(f, add(c, (0, -106)), f"({s}) radius {A} cm"); T16(f, add(c, (0, -126)), "*ω* = " + w + " rad/s")
        if ph: a, b = min(0, ph), max(0, ph); f.angle(c, a, b, "", expect=abs(ph), r=15); T16(f, add(c, {150: (24, 26), -30: (52, -14), -45: (42, -16)}[ph]), f"{abs(ph)}°", color=BLUE)
    for t in (0, .3): close(-2 * sin(3 * t + pi / 3), 2 * cos(3 * t + d2r(150)), "a"); close(cos(pi / 6 - t), cos(t - pi / 6), "b"); close(3 * sin(2 * pi * t + pi / 4), 3 * cos(2 * pi * t - pi / 4), "c")


@fig
def ex_springs(f):
    wall(f, 0, 0, 62, 1); f.ground(P(0, 0), P(220, 0)); f.spring(P(0, 20), P(110, 20)); f.block(P(130, 0), 40, 40, label="*m*"); f.arrow(P(150, 20), P(205, 20), color=RED); T16(f, P(217, 22), "*F*", color=RED); T16(f, P(55, 44), "*k*"); T16(f, P(105, -28), "(a)")
    x = 330; f.ground(P(x, 0), P(x + 270, 0)); f.block(P(x + 70, 0), 40, 40, label="*m*"); f.block(P(x + 200, 0), 40, 40, label="*m*"); f.spring(P(x + 90, 20), P(x + 180, 20)); f.arrow(P(x + 50, 20), P(x, 20), color=RED); f.arrow(P(x + 220, 20), P(x + 270, 20), color=RED); T16(f, P(x - 12, 22), "*F*", color=RED); T16(f, P(x + 282, 22), "*F*", color=RED); T16(f, P(x + 135, 44), "*k*"); T16(f, P(x + 135, -28), "(b)")


@fig
def car(f):
    g, a = 80., 46.; c = P(0, 0); t = math.hypot(g, a); th = math.degrees(math.atan2(a, g)); fbd(f, c, [Force("*T*", t, 90 - th, color=GREEN), Force("*Mg*", g, -90, color=BLUE)], 1, net=(a, 0)); f.dot(c); T16(f, P(0, -120), "seen from the road:"); T16(f, P(0, -140), "net force *Mv*^2/*R*, to the centre"); f.open_arrow(P(60, -30), P(60 + a, -30)); T16(f, P(88, -48), "*v*^2/*R*", color=GREEN)
    d = P(330, 0); f.arrow(d, add(d, (0, -g)), color=BLUE); f.arrow(d, add(d, (-a, 0)), color=PURPLE); f.arrow(d, add(d, (-a, -g)), color=RED); f.seg(add(d, (-a, 0)), add(d, (-a, -g)), color=GREY, dash="4 4"); f.seg(add(d, (0, -g)), add(d, (-a, -g)), color=GREY, dash="4 4"); T16(f, add(d, (16, -g)), "*g*", color=BLUE); T16(f, add(d, (-a - 26, 4)), "*v*^2/*R*", color=PURPLE); T16(f, add(d, (-a - 22, -g)), "*g*_{eff}", color=RED); T16(f, P(320, -120), "inside the car:"); T16(f, P(320, -140), "a new “weight”")


# ---------------------------------------------------------------- tests
@fig
def test_xt(f):
    g = Graph(f, P(0, 0), 430, 160, (0, 2.6), (-5, 5)); g.axes("*t* / s", "*x* / cm"); fn = lambda t: 4 * sin(2 * pi * t / 1.6); g.curve(fn, 0, 2.55, n=200); close(fn(.4), 4, "top")
    for t in (.4, .8, 1.2, 1.6, 2.0, 2.4): g.xtick(t, f"{t:.1f}", dx={.8: -16, 1.6: 16, 2.4: -16}.get(t, 0), size=15)
    for y in (-4, -2, 2, 4): g.ytick(y, str(y).replace("-", "–"), size=15)
    g.hline(4); g.hline(-4)


@fig
def test_rod(f):
    L, th = 130, 8
    for x0, up, name in ((0, 1, "A"), (300, -1, "B")):
        o = P(x0, 0); a = 90 - th if up > 0 else -90 + th; q = along(o, a, L); top = P(x0, up * L)
        if up > 0: f.ground(P(x0 - 90, 0), P(x0 + 70, 0))
        else: f.ground(P(x0 - 90, 0), P(x0 + 70, 0), side=1)
        wall(f, x0 - 90, min(up * L - 26, up * L + 26), max(up * L - 26, up * L + 26), 1)
        f.seg(o, top, color=GREY, dash="5 4"); f.spring(P(x0 - 90, q[1]), q, coils=7, amp=7); f.seg(o, q, color="#8d6e63", w=8); f.dot(o)
        T16(f, P(x0 - 40, q[1] + up * 22), "*k*"); T16(f, add(along(o, a, L * .5), (18, 0)), "*L*"); T16(f, P(x0 - 26, up * 14), "hinge"); T16(f, P(x0, -30 if up > 0 else 34), f"**{name}**")
        close(q[0] - x0, L * sin(math.radians(th)), "both rods lean to the right by the same distance", 1e-6)


@fig
def test_wire(f):
    wall(f, 0, -40, 40, 1); wall(f, 360, -40, 40, -1); f.rope(P(0, 0), P(180, 24), P(360, 0)); f.seg(P(0, 0), P(360, 0), color=GREY, dash="5 4"); f.ball(P(180, 24), 9); f.dim(P(0, -30), P(360, -30), "1.0 m", off=-14); f.arrow(P(180, 40), P(180, 66), color=GREEN); f.arrow(P(180, 66), P(180, 40), color=GREEN)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_13: {len(FIGS)} figures ok")
