"""Figures for class 11 physics Ch 12, Kinetic Theory. Speed curves come from the Maxwell distribution, real-gas curves from van der Waals'
equation, the heat capacity of hydrogen from its quantum levels and that of solids from Debye's model. Marked points are asserted."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/12")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
SEED = 55
GAS, WALL, STEEL = "#bbdefb", "#d7ccc8", "#cfd8dc"
def rect(f, x, y, w, h, fill=GAS): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def fillr(f, x, y, w, h, color): f.fill([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], color)
def T16(f, p, s, **kw): f.tex(p, s, size=16, **kw)
def lab(f, g, x, y, s, dx=0, dy=0, **kw): f.tex(add(g.at(x, y), (dx, dy)), s, **kw)
R = 8.314
def maxw(T, M): a = M / (2 * R * T); return lambda v: 4 * math.pi * (a / math.pi) ** 1.5 * v * v * math.exp(-a * v * v)
def vdw(T, a, b, n=400):
    """(P in atm, Z) points of a van der Waals gas; a in bar L^2/mol^2, b in L/mol."""
    Rl = .08314; out = []
    for i in range(n): V = b * 1.25 * (400 / 1.25) ** (1 - i / (n - 1)); p = Rl * T / (V - b) - a / V ** 2; out.append((p / 1.01325, p * V / Rl / T))
    return out


@fig
def three_states(f):
    d = 9; rnd = random.Random(3)
    for k, (x, s) in enumerate(((0, "solid"), (210, "liquid"), (420, "gas"))):
        rect(f, x, 0, 170, 170, "#ffffff")
        if k == 0: pts = [(12 + 18.2 * i, 12 + 18.2 * j) for i in range(9) for j in range(9)]
        elif k == 1:
            pts = []; tries = 0
            while len(pts) < 62 and tries < 200000:
                tries += 1; q = (rnd.uniform(11, 159), rnd.uniform(11, 128))
                if all(math.hypot(q[0] - a, q[1] - b) >= 2 * d - 1.5 for a, b in pts): pts.append(q)
        else: pts = [(24, 134), (146, 40)]
        for p in pts: f.ball(P(x + p[0], p[1]), d * .95, fill="#90caf9")
        if k == 2:
            close(math.hypot(122, 94) / (2 * d), 8.6, "gas distance in diameters", .1); f.arrow(P(x + 34, 126), P(x + 74, 92), color=RED, w=2.2); f.arrow(P(x + 136, 46), P(x + 100, 26), color=RED, w=2.2)
        T16(f, P(x + 85, -18), s)


@fig
def real_gas(f):
    g = Graph(f, P(0, 0), 430, 260, (0, 800), (0, 11)); g.axes("*P* / atm", "*PV*/(*μT*) / J mol^{–1} K^{–1}"); f.seg(g.at(0, R), g.at(800, R), color=GREY, dash="6 5", w=2); lab(f, g, 660, R, "ideal gas: 8.31", 0, -14, color=GREY, size=16)
    lows = []
    for T, c, dx, dy, at in ((500, RED, 0, 0, 0), (250, PURPLE, 0, 0, 0), (180, BLUE, 0, 0, 0)):
        pts = [(p, z * R) for p, z in vdw(T, 1.370, .0387) if 0 <= p <= 800 and z * R <= 11]; f.path([g.at(*p) for p in pts], color=c); lows.append(min(z for _, z in pts))
    assert lows[0] > lows[1] > lows[2]
    lab(f, g, 480, 9.7, "500 K", 34, 0, color=RED, size=16); lab(f, g, 165, 7.0, "250 K", 26, -2, color=PURPLE, size=16); lab(f, g, 90, 5.2, "180 K", 30, -4, color=BLUE, size=16)
    for x in (200, 400, 600, 800): g.xtick(x, str(x))
    for y in (2, 4, 6, 8, 10): g.ytick(y, str(y))


@fig
def wall_hit(f):
    rect(f, 200, -100, 16, 200, WALL); T16(f, P(208, 116), "wall"); o = P(189, 0); u = 34
    a = 32; L = 150
    f.ball(along(o, 180 + a, 0), 9, fill="#ffcc80"); s = along(o, 180 - a + 0, L); s2 = along(o, 180 + a, L)
    f.arrow(s, along(o, 180 - a, 16), color=BLUE, w=2.8); f.arrow(along(o, 180 + a, 16), s2, color=RED, w=2.8)
    T16(f, add(s, (-6, 14)), "before: (*v*_x, *v*_y)", color=BLUE); T16(f, add(s2, (-6, -16)), "after: (–*v*_x, *v*_y)", color=RED); close(dist(o, s), dist(o, s2), "same speed")
    f.arrow(P(-90, 70), P(-30, 70), w=1.8); T16(f, P(-22, 70), "*x*", anchor="start"); f.arrow(P(-90, 70), P(-90, 10), w=1.8); T16(f, P(-90, -4), "*y*")
    f.arrow(P(222, 0), P(292, 0), color=GREEN, w=4); T16(f, P(300, 0), "push on the wall", anchor="start", color=GREEN)


@fig
def slab(f):
    fillr(f, 0, 0, 260, 150, "#e3f2fd"); fillr(f, 130, 0, 130, 150, "#ffe0b2"); f.path([P(0, 150), P(260, 150)], color=INK, w=2); f.path([P(0, 0), P(260, 0)], color=INK, w=2); rect(f, 260, 0, 14, 150, WALL); f.seg(P(130, 0), P(130, 150), color=GREY, dash="5 4")
    for x, y, s in ((150, 120, 1), (185, 84, -1), (225, 118, -1), (170, 40, 1), (228, 34, 1), (240, 74, -1)):
        f.ball(P(x, y), 5, fill="#ffcc80"); f.arrow(P(x + 7 * s, y), P(x + 28 * s, y), color=GREEN if s > 0 else GREY, w=2, head=8)
    for x, y, s in ((30, 110, 1), (70, 60, -1), (105, 120, -1), (48, 26, 1), (90, 90, 1)):
        f.ball(P(x, y), 5, fill="#cfd8dc"); f.arrow(P(x + 7 * s, y), P(x + 28 * s, y), color=GREY, w=2, head=8)
    f.dim(P(260, -16), P(130, -16), "*v*_x Δ*t*", off=16); T16(f, P(282, 75), "wall, area *A*", anchor="start")


@fig
def maxwell(f):
    g = Graph(f, P(0, 0), 470, 230, (0, 2200), (0, 2.3e-3)); g.axes("*v* / m s^{–1}", "share of molecules per m/s")
    c1, c2 = maxw(300, .032), maxw(1200, .032); close(area(c1, 0, 4000), 1, "area", 1e-3); close(area(c2, 0, 8000), 1, "area", 1e-3); m1, m2 = (max(range(1, 3000), key=c) for c in (c1, c2)); close(m2 / m1, 2, "tops", .005); close(m1, 395, "top 300 K", 1); close(m2, 790, "top 1200 K", 1)
    g.curve(c1, 0, 1500, color=BLUE); g.curve(c2, 0, 2200, color=RED); lab(f, g, 395, c1(395), "300 K", 50, 4, color=BLUE, size=16); lab(f, g, 1150, c2(1150), "1200 K", 40, 14, color=RED, size=16)
    g.vline(m1, 0, c1(m1)); g.vline(m2, 0, c2(m2)); g.xtick(395, "395"); g.xtick(790, "790"); g.xtick(1500, "1500"); g.xtick(2000, "2000")


@fig
def three_speeds(f):
    c = maxw(300, .028); g = Graph(f, P(0, 0), 470, 240, (0, 1300), (0, 2.3e-3)); g.axes("*v* / m s^{–1}", "share of molecules per m/s"); g.curve(c, 0, 1300, color=BLUE)
    vals = [math.sqrt(k * R * 300 / .028) for k in (2, 8 / math.pi, 3)]; top = max(range(1, 2000), key=c); close(top, vals[0], "top", 1)
    mean = area(lambda v: v * c(v), 0, 4000); ms = area(lambda v: v * v * c(v), 0, 4000); close(mean, vals[1], "mean", .5); close(math.sqrt(ms), vals[2], "rms", .5)
    for v, col, s, dx in zip(vals, (GREEN, PURPLE, RED), ("422", "476", "517"), (-14, 0, 14)): g.vline(v, 0, c(v), color=col); f.dot(g.at(v, c(v)), color=col); g.xtick(v, s, dx=dx * 1.2, color=col, size=15)
    lab(f, g, vals[0], c(vals[0]), "most probable", -8, 12, color=GREEN, anchor="end", size=16); lab(f, g, vals[1], c(vals[1]), "average", 14, 14, color=PURPLE, anchor="start", size=16); lab(f, g, vals[2], c(vals[2]), "root mean square", 14, 2, color=RED, anchor="start", size=16); g.xtick(1000, "1000")


@fig
def gases_300(f):
    g = Graph(f, P(0, 0), 480, 230, (0, 3600), (0, 2.6e-3)); g.axes("*v* / m s^{–1}", "share of molecules per m/s")
    for M, c, s, at, dx, dy, w in ((.032, BLUE, "O_2", 400, 34, 6, 484), (.004, PURPLE, "He", 1150, 40, 10, 1368), (.002, RED, "H_2", 2000, 40, 12, 1935)):
        k = maxw(300, M); g.curve(k, 0, 3600 if M < .01 else 1500, color=c, n=160); lab(f, g, at, k(at), s, dx, dy, color=c, size=17); close(math.sqrt(3 * R * 300 / M), w, s, 1)
    for x in (1000, 2000, 3000): g.xtick(x, str(x))


@fig
def moving_wall(f):
    for x, s, vb in ((0, "(a) wall at rest", 0), (330, "(b) wall moves towards the ball", 1)):
        rect(f, x + 170, 0, 18, 110, WALL); f.ball(P(x + 40, 78), 9, fill="#ffcc80"); f.arrow(P(x + 54, 78), P(x + 114, 78), color=BLUE); T16(f, P(x + 84, 94), "*u*", color=BLUE)
        f.ball(P(x + 140, 30), 9, fill="#ffcc80"); L = 60 + (2 * 20 if vb else 0); f.arrow(P(x + 126, 30), P(x + 126 - L, 30), color=RED); T16(f, P(x + 126 - L / 2, 14), "*u* + 2*w*" if vb else "*u*", color=RED)
        if vb: f.arrow(P(x + 218, 55), P(x + 192, 55), color=GREEN); T16(f, P(x + 222, 55), "*w*", color=GREEN, anchor="start")
        T16(f, P(x + 100, -22), s)


def atom(f, p, r=13, fill="#90caf9"): f.ball(p, r, fill=fill)
def turn(f, c, rx, ry, a0=200, a1=500, color=RED):
    """Part of an ellipse round an axis, with an arrow head."""
    p = lambda a: P(c[0] + rx * math.cos(d2r(a)), c[1] + ry * math.sin(d2r(a))); f.path([p(a0 + (a1 - a0) * i / 40) for i in range(41)], color=color, w=2.2); e = p(a1); d = dirto(p(a1 - 4), e)
    for s in (1, -1): f.seg(along(e, d + 180 + 30 * s, 9), e, color=color, w=2.2)


@fig
def freedoms(f):
    # one atom
    c = P(60, 60); atom(f, c)
    for a, s, d in ((0, "*x*", 12), (90, "*z*", 12), (218, "*y*", 12)): f.arrow(along(c, a, 14), along(c, a, 56), color=BLUE, w=2.2); T16(f, along(c, a, 56 + d), s)
    T16(f, P(60, -44), "one atom: 3")
    # dumbbell
    c = P(270, 60); f.seg(P(228, 60), P(312, 60), w=5, color=GREY); atom(f, P(228, 60)); atom(f, P(312, 60)); f.seg(P(270, -8), P(270, 130), color=GREY, dash="6 4"); turn(f, P(270, 112), 18, 6); T16(f, P(296, 118), "1", color=RED)
    f.seg(along(c, 218, 56), along(c, 38, 62), color=GREY, dash="6 4"); turn(f, along(c, 38, 50), 7, 15, 150, 440); T16(f, add(along(c, 38, 50), (22, 6)), "2", color=RED); T16(f, P(270, -44), "two atoms, or a straight chain: 3 + 2 = 5")
    # bent
    c = P(510, 52); q = [P(510, 78), P(474, 40), P(546, 40)]; f.seg(q[0], q[1], w=5, color=GREY); f.seg(q[0], q[2], w=5, color=GREY); atom(f, q[0], 15, "#ef9a9a"); atom(f, q[1], 10, "#ffffff"); atom(f, q[2], 10, "#ffffff")
    f.seg(P(510, -10), P(510, 130), color=GREY, dash="6 4"); turn(f, P(510, 116), 18, 6); f.seg(P(448, 52), P(586, 52), color=GREY, dash="6 4"); turn(f, P(576, 52), 6, 16, 110, 400)
    f.seg(along(c, 218, 52), along(c, 38, 70), color=GREY, dash="6 4"); turn(f, along(c, 38, 58), 7, 15, 150, 440); T16(f, P(510, -44), "bent: 3 + 3 = 6")


@fig
def vibrate(f):
    f.spring(P(13, 0), P(107, 0), coils=7, amp=9); atom(f, P(0, 0)); atom(f, P(120, 0), 15, "#ef9a9a")
    f.arrow(P(-8, 28), P(-38, 28), color=RED, w=2.2); f.arrow(P(-8, 28), P(22, 28), color=RED, w=2.2); f.arrow(P(128, 28), P(158, 28), color=RED, w=2.2); f.arrow(P(128, 28), P(98, 28), color=RED, w=2.2)
    T16(f, P(200, 16), "kinetic energy: ½*k*_B*T*", anchor="start"); T16(f, P(200, -12), "energy of the spring: ½*k*_B*T*", anchor="start")


def cv_h2(T):
    """Molar C_v of hydrogen in units of R: 3/2 + rotation (para:ortho = 1:3, frozen in) + one vibration."""
    def rot(js):
        w = [(2 * j + 1) * math.exp(-j * (j + 1) * 85.3 / T) for j in js]; e = [j * (j + 1) * 85.3 / T for j in js]; z = sum(w); m = sum(a * b for a, b in zip(w, e)) / z; return sum(a * b * b for a, b in zip(w, e)) / z - m * m
    x = 5987 / T; vib = x * x * math.exp(-x) / (1 - math.exp(-x)) ** 2 if x < 500 else 0
    return 1.5 + rot(range(0, 40, 2)) / 4 + rot(range(1, 41, 2)) * 3 / 4 + vib


@fig
def cv_hydrogen(f):
    g = Graph(f, P(0, 0), 470, 250, (math.log10(20), math.log10(5000)), (0, 4)); g.axes("*T* / K", "*C*_v / *R*", x0=math.log10(20)); fn = lambda s: cv_h2(10 ** s)
    for y, s in ((1.5, "3/2"), (2.5, "5/2"), (3.5, "7/2")): g.hline(y); g.ytick(y, s)
    g.curve(fn, math.log10(20), math.log10(5000), color=BLUE, w=3); close(cv_h2(25), 1.5, "cold", .02); close(cv_h2(300), 2.46, "room", .03); close(cv_h2(5000), 3.4, "hot", .1)
    for t in (20, 50, 100, 300, 1000, 3000): g.xtick(math.log10(t), str(t))
    g.vline(math.log10(300), 0, cv_h2(300)); T16(f, add(g.at(math.log10(32), 1.5), (24, -16)), "only flying"); T16(f, add(g.at(math.log10(330), 2.5), (30, -18)), "also turning"); T16(f, add(g.at(math.log10(2300), 3.0), (-16, 22)), "also vibrating", anchor="end")


def debye(T, th):
    x = th / T; n = 400; h = x / n; s = 0
    for i in range(n): y = (i + .5) * h; s += y ** 4 * math.exp(-y) / (1 - math.exp(-y)) ** 2 * h if y < 200 else 0
    return 9 / x ** 3 * s / 3


@fig
def cv_solids(f):
    g = Graph(f, P(0, 0), 430, 230, (0, 600), (0, 30)); g.axes("*T* / K", "*C* / J mol^{–1} K^{–1}"); g.hline(24.9); lab(f, g, 90, 24.9, "3*R* = 24.9", 0, 14, size=16, color=GREY)
    for th, c, s, at, dx, dy in ((105, PURPLE, "lead", 60, 34, -6), (343, RED, "copper", 140, 40, -6), (1860, BLUE, "diamond", 420, 40, -12)):
        k = lambda T, th=th: 24.94 * debye(T, th); g.curve(k, 4, 600, color=c); lab(f, g, at, k(at), s, dx, dy, color=c, size=16)
    close(24.94 * debye(300, 343), 23.4, "copper at 300 K", .2); close(24.94 * debye(300, 1860), 6.1, "diamond at 300 K, as in the table", .3); g.vline(300, 0, 24.9); g.xtick(300, "300"); g.xtick(600, "600"); g.xtick(150, "150"); g.xtick(450, "450"); g.ytick(10, "10"); g.ytick(20, "20")


@fig
def atom_springs(f):
    c = P(0, 0)
    for a in (0, 90, 180, 270): f.spring(along(c, a, 14), along(c, a, 84), coils=5, amp=8); f.seg(along(along(c, a, 84), a + 90, 18), along(along(c, a, 84), a - 90, 18), w=2.4)
    for a in (38, 218): f.spring(along(c, a, 14), along(c, a, 74), coils=5, amp=6, color=GREY)
    f.ball(c, 14, fill="#ffcc80"); T16(f, P(110, 0), "3 directions", anchor="start"); T16(f, P(110, -26), "2 terms each: 3*k*_B*T*", anchor="start")


@fig
def tube(f):
    r = 26; d = 2 * r; y0 = 0; L = 330
    fillr(f, 0, y0 - d, L, 2 * d, "#e3f2fd"); f.seg(P(0, d), P(L, d), color=GREY, dash="6 5"); f.seg(P(0, -d), P(L, -d), color=GREY, dash="6 5"); f.ball(P(0, 0), r, fill="#ffcc80"); f.arrow(P(r + 2, 0), P(r + 62, 0), color=BLUE); T16(f, P(r + 40, 16), "*v*", color=BLUE)
    hits, miss = [P(150, 40), P(255, -30)], [P(205, 86), P(90, -92)]
    for p in hits: assert abs(p[1]) < d; f.ball(p, r, fill="#ef9a9a"); f.dot(p)
    for p in miss: assert abs(p[1]) > d; f.ball(p, r, fill="#cfd8dc"); f.dot(p)
    f.seg(P(0, 0), P(L, 0), color=GREY, w=1.2); f.dim(P(L + 14, 0), P(L + 14, d), "*d*", off=-14); f.dim(P(0, -d - 74), P(L, -d - 74), "*v* Δ*t*", off=-16)
    T16(f, P(L + 40, 40), "red: hit (centre in the tube)", anchor="start", color=RED); T16(f, P(L + 40, -40), "grey: missed", anchor="start", color=GREY)


@fig
def zigzag(f):
    rnd = random.Random(SEED); rect(f, 0, 0, 260, 200, "#ffffff"); p = P(60, 60); ps = [p]; 
    while len(ps) < 14:
        q = along(ps[-1], rnd.uniform(0, 360), 58 * min(2.2, -math.log(1 - rnd.random())) + 8)
        if 14 < q[0] < 246 and 14 < q[1] < 186: ps.append(q)
    f.path(ps, color=BLUE, w=2)
    for q in ps[1:-1]: f.dot(q, color=RED)
    f.dot(ps[0], color=GREEN); f.arrow(ps[-2], ps[-1], color=BLUE, w=2); T16(f, P(280, 150), "each red dot: a collision", anchor="start"); T16(f, P(280, 122), "λ: the average straight piece", anchor="start")


@fig
def hole(f):
    rect(f, 180, 14, 14, 110, WALL); rect(f, 180, -124, 14, 110, WALL); f.seg(P(0, 0), P(300, 0), color=GREY, dash="5 4"); T16(f, P(204, 20), "hole, area *A*", anchor="start"); a = 35; o = P(187, 0)
    s = along(o, 180 - a, 150); f.ball(s, 7, fill="#ffcc80"); f.arrow(along(s, -a, 10), along(o, 180 - a, 66), color=BLUE); T16(f, add(along(o, 180 - a, 108), (14, 16)), "*v*", color=BLUE); f.angle(o, 180 - a, 180, "θ", expect=a, r=42, lr=58, color=INK); T16(f, P(20, -40), "gas"); T16(f, P(260, -40), "vacuum")


@fig
def strips(f):
    r = 90; c = P(0, 0); f.ball(c, r, fill="#e3f2fd")
    for y in (-60, -30, 0, 30, 60): w = math.sqrt(r * r - y * y); f.path([P(w * math.cos(d2r(t)), y + 9 * w / r * math.sin(d2r(t))) for t in range(180, 361, 10)], color=GREY, w=1.4)
    f.arrow(P(0, 0), P(0, 128), color=INK, w=1.8); T16(f, P(12, 128), "towards the wall", anchor="start"); a = 40; f.arrow(P(0, 0), along(c, 90 - a, r), color=BLUE); f.angle(c, 90 - a, 90, "θ", expect=a, r=34, lr=50, color=INK); T16(f, P(110, 0), "strips of equal height", anchor="start"); T16(f, P(110, -24), "have equal areas", anchor="start")


# ---------------------------------------------------------------- practice and exercises
@fig
def vt_two(f):
    g = Graph(f, P(0, 0), 260, 180, (0, 500), (0, 50)); g.axes("*T* / K", "*V* / L"); k1, k2 = .04, .2
    f.seg(g.at(0, 0), g.at(480, 480 * k1), color=BLUE, w=2.8); f.seg(g.at(0, 0), g.at(230, 230 * k2), color=RED, w=2.8); lab(f, g, 480, 480 * k1, "*P*_1", 8, 12, color=BLUE); lab(f, g, 230, 230 * k2, "*P*_2", 18, 2, color=RED)
    for x in (100, 200, 300, 400, 500): g.xtick(x, str(x), size=15)
    for y in (10, 20, 30, 40): g.ytick(y, str(y), size=15)


@fig
def four_graphs(f):
    for i, (x, yl, xl, s, kind) in enumerate(((0, "*V*", "*T*", "*P* constant", 1), (190, "*P*", "*V*", "*T* constant", 2), (380, "*P*", "*T*", "*V* constant", 1), (570, "*PV*", "*T*", "fixed amount", 3))):
        g = Graph(f, P(x, 0), 110, 100, (0, 1), (0, 1)); g.axes(xl, yl, ext=10)
        if kind == 1: f.seg(g.at(0, 0), g.at(.85, .85), color=BLUE, w=2.8)
        if kind == 2: f.seg(g.at(.08, .88), g.at(.88, .08), color=BLUE, w=2.8)
        if kind == 3: f.seg(g.at(0, .6), g.at(.9, .6), color=BLUE, w=2.8)
        T16(f, P(x + 58, -24), s); T16(f, P(x + 58, -48), f"({'abcd'[i]})")


@fig
def piston_up(f):
    fillr(f, 0, 0, 110, 90, GAS); f.path([P(0, 160), P(0, 0), P(110, 0), P(110, 160)], color=INK, w=3); rect(f, 1, 90, 108, 14, STEEL); T16(f, P(55, 45), "gas"); T16(f, P(126, 97), "piston, mass *M*", anchor="start")


@fig
def absorb(f):
    fillr(f, 0, 0, 160, 120, "#e3f2fd"); f.path([P(0, 0), P(0, 120), P(160, 120), P(160, 0)], color=INK, w=3); fillr(f, 0, -12, 160, 12, "#6d4c41"); T16(f, P(172, -6), "bottom face: swallows every molecule", anchor="start"); T16(f, P(172, 120), "top face: ordinary wall", anchor="start")
    for x, y, a in ((40, 60, -90), (120, 60, 90), (68, 92, 0)): f.ball(P(x, y), 5, fill="#ffcc80"); f.arrow(along(P(x, y), a, 7), along(P(x, y), a, 34), color=BLUE, w=2)


@fig
def two_parts(f):
    fillr(f, 0, 0, 120, 80, "#bbdefb"); fillr(f, 120, 0, 180, 80, "#e1bee7"); f.path([P(0, 0), P(300, 0), P(300, 80), P(0, 80), P(0, 0)], color=INK, w=3); f.seg(P(120, 0), P(120, 80), w=4, color="#6d4c41"); close(180 / 120, 3 / 2, "volumes")
    T16(f, P(60, 54), "2.0 L, 4.0 mol"); T16(f, P(60, 26), "1.00 atm"); T16(f, P(210, 54), "3.0 L, 5.0 mol"); T16(f, P(210, 26), "2.00 atm")


@fig
def drag(f):
    rect(f, 0, -40, 110, 80, "#d7ccc8"); T16(f, P(55, 0), "block"); f.arrow(P(112, 0), P(166, 0), color=GREEN); T16(f, P(176, 0), "*v*_0", anchor="start", color=GREEN)
    for y in (-26, 26): f.ball(P(210, y), 5, fill="#ffcc80"); f.arrow(P(203, y), P(150, y), color=BLUE, w=2.2); f.ball(P(-100, y), 5, fill="#ffcc80"); f.arrow(P(-93, y), P(-40, y), color=BLUE, w=2.2)
    T16(f, P(182, 46), "*c*", color=BLUE); T16(f, P(-68, 46), "*c*", color=BLUE); T16(f, P(180, -60), "front: hits at *c* + *v*_0"); T16(f, P(-70, -60), "back: *c* – *v*_0")


def dict_z(pts, p): return min(pts, key=lambda q: abs(q[0] - p))[1]


@fig
def ex_pvt(f):
    k = 8.31 / 32.0; g = Graph(f, P(0, 0), 360, 230, (0, 700), (0, .36)); g.axes("*P*", "*PV*/*T* (J K^{–1})"); f.seg(g.at(0, k), g.at(680, k), color=INK, dash="2 5", w=2.4); lows = []
    for T, c, s in ((330, RED, "*T*_1"), (260, BLUE, "*T*_2")):
        pts = [(p, z * k) for p, z in vdw(T, 1.382, .0319) if 0 <= p <= 680 and z * k <= .35]; f.path([g.at(*p) for p in pts], color=c); lo = min(pts, key=lambda q: q[1]); lows.append(lo[1]); lab(f, g, 575 if c == RED else 60, dict_z(pts, 575) if c == RED else dict_z(pts, 60), s, 16 if c == RED else -6, -14, color=c)
    assert lows[0] > lows[1]; close(k, .26, "1 g of oxygen", .001)


# ---------------------------------------------------------------- tests
@fig
def test_curves(f):
    g = Graph(f, P(0, 0), 430, 210, (0, 2000), (0, 2.4e-3)); g.axes("*v*", "share of molecules")
    for u, c, s, dx in ((400, BLUE, "A", 24), (800, RED, "B", 26)):
        k = lambda v, u=u: 4 / math.sqrt(math.pi) / u ** 3 * v * v * math.exp(-(v / u) ** 2); g.curve(k, 0, 2000 if u > 500 else 1500, color=c); lab(f, g, u, k(u), s, dx, 8, color=c); g.vline(u, 0, k(u)); close(area(k, 0, 6000), 1, s, 1e-3)
    g.xtick(400, "*v*_0"); g.xtick(800, "2*v*_0")


@fig
def test_plate(f):
    rect(f, 0, -70, 12, 140, STEEL); fillr(f, 1, -69, 4, 138, "#ef5350"); T16(f, P(-14, 88), "hot side, 432 K", color=RED, anchor="end"); T16(f, P(26, 88), "cool side, 300 K", color=BLUE, anchor="start"); T16(f, P(-120, 0), "gas, 300 K"); T16(f, P(132, 0), "gas, 300 K")
    for y, s in ((40, 1), (-40, 1)):
        f.arrow(P(-70, y), P(-6, y), color=GREY, w=2.2); f.arrow(P(-6, y - 14), P(-6 - 64 * 1.2, y - 14), color=RED, w=2.2); f.arrow(P(82, y), P(18, y), color=GREY, w=2.2); f.arrow(P(18, y - 14), P(82, y - 14), color=BLUE, w=2.2)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_12: {len(FIGS)} figures ok")
