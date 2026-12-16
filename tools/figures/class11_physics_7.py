"""Figures for class 11 physics Ch 7, Gravitation. Orbits are drawn from the conic r = p/(1 + e cos(angle from the nearest point)) with the
centre of force at a focus (orbit(), launch()); areas, neutral points, tangents and force sums are asserted. Pictures that can't be to scale say so."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/7")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin = lambda a: math.sin(d2r(a))
cos = lambda a: math.cos(d2r(a))
def sub(p, q): return (p[0] - q[0], p[1] - q[1])
def mid(p, q): return mul(add(p, q), 0.5)
def ell(c, a, b, t1=0, t2=360, n=90): return [P(c[0] + a * cos(t1 + (t2 - t1) * i / n), c[1] + b * sin(t1 + (t2 - t1) * i / n)) for i in range(n + 1)]
def conic(S, p, e, near, t):
    """Point of the orbit with focus S at the direction t; `near` is the direction of the nearest point."""
    return along(S, t, p / (1 + e * cos(t - near)))
def orbit(S, p, e, near, t1=0, t2=360, n=120): return [conic(S, p, e, near, t1 + (t2 - t1) * i / n) for i in range(n + 1)]
def sector(S, p, e, near, t1, t2): return area(lambda t: 0.5 * (p / (1 + e * cos(t - near))) ** 2 * math.pi / 180, t1, t2, 400)
def planet(f, c, r, fill=FILL_BLUE): f.ball(c, r, fill=fill)
def sun(f, c, r=11): f.ball(c, r, fill="#ffd54f", color=ORANGE)
def axis(f, p, q, color=GREY): f.seg(p, q, color=color, w=1.6, dash="10 4 2 4")
def vel(f, p, v, label=None, off=14, side=0, color=GREEN):
    q = add(p, v); f.open_arrow(p, q, color=color)
    if label: a = dirto(p, q); f.tex(along(along(q, a, off), a + 90, side), label, color=color)
def spin(f, c, r, a1, a2, label=None, color=GREEN, off=14, w=2.2):
    n = 40; f.path([along(c, a1 + (a2 - a1) * i / n, r) for i in range(n + 1)], color=color, w=w)
    s = 1 if a2 > a1 else -1; tip = along(c, a2, r); d = a2 + 90 * s - s * 12
    for k in (1, -1): f.seg(along(tip, d + 180 + 28 * k, 10), tip, color=color, w=w)
    if label: f.tex(along(c, (a1 + a2) / 2, r + off), label, color=color)
GM = 1.0


# ---------------------------------------------------------------- 7.2 and 7.3
@fig
def ellipse(f):
    a, e = 190, 0.6; b = a * math.sqrt(1 - e * e); c = a * e; O, S, S2 = P(0, 0), P(-c, 0), P(c, 0); A, Pp, B, C = P(a, 0), P(-a, 0), P(0, b), P(0, -b)
    f.path(ell(O, a, b)); axis(f, Pp, A); axis(f, B, C); sun(f, S); f.dot(S2, color=GREY); f.dot(O)
    for q in (P(*ell(O, a, b, 60, 61, 1)[0]), B, A): close(dist(q, S) + dist(q, S2), 2 * a, "sum of distances", 1e-6)
    for p, s, d in ((S, "*S*", (0, -24)), (S2, "*S*′", (0, -20)), (O, "*O*", (12, -14)), (A, "*A*", (16, 0)), (Pp, "*P*", (-16, 0)), (B, "*B*", (0, 16)), (C, "*C*", (0, -16))): f.tex(add(p, d), s, bold=p in (A, Pp, B, C))
    f.dim(P(-a, -b - 42), P(a, -b - 42), "2*a*", off=-15); f.dim(P(a + 42, -b), P(a + 42, b), "2*b*", off=-18)
    for p in (Pp, A, B, C): f.dot(p)


@fig
def areas(f):
    a, e = 190, 0.6; p = a * (1 - e * e); S = P(0, 0); want = sector(S, p, e, 180, 180 - 40, 180 + 40)
    lo, hi = 1, 60
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if sector(S, p, e, 180, -m, m) < want else (lo, m)
    close(sector(S, p, e, 180, -lo, lo), want, "equal areas", 1e-3)
    for t1, t2, col in ((140, 220, FILL_ORANGE), (-lo, lo, FILL_GREEN)): f.fill([S] + orbit(S, p, e, 180, t1, t2), col)
    f.path(orbit(S, p, e, 180))
    for t in (140, 220, -lo, lo): f.seg(S, conic(S, p, e, 180, t), w=1.6)
    sun(f, S); f.tex(P(6, -24), "*S*"); f.tex(P(-118, 0), "fast"); f.tex(P(340, 0), "slow"); f.tex(P(-38, 0), "Δ*A*", size=15); f.tex(P(215, 0), "Δ*A*")


@fig
def apple_moon(f):
    O = P(0, 0); R = 46; planet(f, O, R); f.dot(O); ap = P(0, R); f.ball(P(0, R + 7), 7, fill="#ef9a9a"); m = P(390, 0); f.path([along(O, t / 2, 390) for t in range(-40, 41)], color=GREY, w=1.6, dash="6 5"); f.ball(m, 13, fill=FILL_GREY)
    f.open_arrow(P(34, R + 48), P(34, R + 12), color=RED); f.tex(P(46, R + 34), "*g* = 9.8 m/s²", color=RED, anchor="start"); f.tex(P(-14, R + 16), "apple", anchor="end")
    f.arrow(add(m, (-13, 0)), add(m, (-80, 0)), color=RED); f.tex(P(322, 22), "*g*/3600", color=RED); f.tex(P(410, 24), "Moon", anchor="start")
    f.seg(O, P(0, R), w=1.4, color=GREY); f.tex(P(14, 22), "*R*_E", size=15); f.dim(P(0, -70), P(390, -70), "60 *R*_E  (not to scale)", off=-16); f.tex(P(-60, -20), "Earth", anchor="end")


@fig
def triangle(f):
    G0 = P(0, 0); r = 125; cs = [along(G0, a, r) for a in (90, 210, 330)]; f.poly(cs, fill="#ffffff")
    fbd(f, G0, [Force("", 1, a) for a in (90, 210, 330)], 62)
    for c, s, d in zip(cs, "ABC", ((0, 26), (-38, -2), (38, -2))): f.ball(c, 12); f.tex(add(c, d), f"*{s}*, *m*")
    f.ball(G0, 9, fill=FILL_RED); f.tex(P(26, 14), "2*m*"); f.tex(P(-12, -26), "*G*_0"); f.seg(G0, cs[2], color=GREY, dash="4 4", w=1.4); f.tex(P(52, -48), "1 m", size=15); close(dist(cs[0], cs[1]), r * math.sqrt(3), "side")


@fig
def shell(f):
    R = 78; O = P(0, 0); m = P(215, 0); f.circle(O, R, color=INK, w=4); f.dot(O); f.tex(P(0, -18), "centre", size=15)
    u = [along(O, s * 55, R) for s in (1, -1)]; fs = []
    for q in u: f.seg(m, q, color=GREY, dash="4 4", w=1.4); f.ball(q, 7, fill=FILL_RED); t = along(m, dirto(m, q), 62); f.arrow(m, t, color=RED); fs.append(sub(t, m))
    s = (fs[0][0] + fs[1][0], fs[0][1] + fs[1][1]); close(s[1], 0, "across"); f.ball(m, 7); f.tex(P(232, 0), "*m*", anchor="start")
    f.tex(P(95, -R - 26), "outside: the parts across cancel", size=16)
    O = P(420, 0); f.circle(O, R, color=INK, w=4); p = P(388, 22); ax = 145
    def hit(a):
        d = unit(a); w = sub(p, O); b = w[0] * d[0] + w[1] * d[1]; return along(p, a, -b + math.sqrt(b * b - w[0] ** 2 - w[1] ** 2 + R * R))
    near, far = [hit(ax + k) for k in (-11, 11)], [hit(ax + 180 + k) for k in (-11, 11)]; assert dist(p, far[0]) > 2.2 * dist(p, near[0])
    for q in near + far: f.seg(p, q, color=GREY, w=1.4)
    for a in (ax, ax + 180):
        t1 = dirto(O, hit(a - 11)); t2 = dirto(O, hit(a + 11)); f.path([along(O, t1 + ((t2 - t1 + 180) % 360 - 180) * i / 20, R) for i in range(21)], color=RED, w=8)
    f.ball(p, 6); f.tex(add(p, (4, 22)), "*m*"); f.tex(P(336, 72), "small, near", size=15, anchor="end"); f.tex(P(505, -48), "large, far", size=15, anchor="start"); f.tex(P(420, -R - 26), "inside: the two pulls cancel", size=16)


def gaxes(f, xr, yr, xl, yl, w=330, h=190): g = Graph(f, P(0, 0), w, h, xr, yr); g.axes(xl, yl); return g

@fig
def shell_graph(f):
    g = gaxes(f, (0, 4), (0, 1.15), "*r*", "*F*"); F = lambda r: 1 / r ** 2; g.curve(F, 1, 4, color=RED); f.path([g.at(0, 0), g.at(1, 0)], color=RED, w=4); g.vline(1, 0, 1); g.xtick(1, "*R*"); g.ytick(1, "*GMm*/*R*^2"); g.hline(1, 0, 1); f.tex(g.at(.5, .1), "zero", color=RED, size=16); f.tex(g.at(2.0, .45), "falls as 1/*r*^2", color=RED, anchor="start")


@fig
def three_line(f):
    x = 110; a, b, c = P(0, 0), P(x, 0), P(3 * x, 0); f.seg(a, c, color=GREY, w=1.6); close(dist(b, c), 2 * dist(a, b), "BC = 2AB")
    f.ball(a, 20); f.ball(b, 7, fill=FILL_RED); f.ball(c, 15)
    for p, s, t in ((a, "*A*", "2*M*"), (b, "*B*", "*m*"), (c, "*C*", "*M*")): f.tex(add(p, (0, 34)), t); f.tex(add(p, (0, -34)), s, bold=True)
    f.dim(P(0, -58), P(x, -58), "*x*", off=-14); f.dim(P(x, -58), P(3 * x, -58), "2*x*", off=-14)


@fig
def hexagon(f):
    l = 140; O = P(0, 0); cs = [along(O, 180 - 60 * k, l) for k in range(6)]; A = cs[0]; f.poly(cs, fill="#ffffff"); tot = (0, 0)
    for q in cs[1:]:
        F = 1 / dist(A, q) ** 2; tot = add(tot, mul(unit(dirto(A, q)), F)); f.seg(A, q, color=GREY, dash="4 4", w=1.3); f.arrow(A, along(A, dirto(A, q), F * l * l * 112), color=RED)
    close(tot[0] * l * l, 1.25 + 1 / math.sqrt(3), "sum"); close(tot[1], 0, "no part across")
    for q, s, a in zip(cs, "ABCDEF", (180, 120, 60, 0, -60, -120)): f.ball(q, 9); f.tex(along(q, a, 22), s, bold=True)
    f.tex(add(mid(cs[1], cs[2]), (0, 14)), "*l*")


# ---------------------------------------------------------------- 7.4 to 7.6
@fig
def cavendish(f):
    O = P(0, 0); L = 150; f.seg(P(-L, 0), P(L, 0), w=5, color="#8d6e63"); s = 62
    for k in (1, -1):
        m = P(k * L, 0); M = P(k * L, k * s); M2 = P(k * L, -k * s); f.circle(M2, 30, color=GREY, dash="5 4"); f.ball(M, 30, fill="#b0bec5"); f.ball(m, 11); f.tex(M, "*M*"); f.arrow(add(m, (0, k * 2)), add(m, (0, k * 30)), color=RED, head=9); f.tex(add(m, (k * 22, k * 17)), "*F*", color=RED); f.tex(add(m, (k * 24, -k * 12)), "*m*")
    f.dot(O); f.tex(P(0, -24), "wire (end on)", size=16); spin(f, O, 34, 25, 155, "turns"); f.dim(P(-L, -112), P(L, -112), "ℓ", off=-15); f.dim(P(-L - 52, 0), P(-L - 52, -s), "*s*", off=-14)
    f.seg(P(-L - 58, 0), P(-L - 14, 0), color=GREY, w=1); f.seg(P(-L - 58, -s), P(-L - 32, -s), color=GREY, w=1)


@fig
def depth(f):
    O = P(0, 0); R = 130; r = 85; f.ball(O, R, fill=FILL_GREY); f.ball(O, r, fill=FILL_ORANGE); p = P(0, r); f.dot(O); f.tex(P(0, -18), "centre", size=15); f.dot(p, color=RED); f.arrow(p, P(0, r - 45), color=RED); f.tex(P(14, r - 34), "*g*(*d*)", color=RED, anchor="start")
    f.dim(p, P(0, R), "*d*", off=-13); q = along(O, 205, R); f.seg(O, q, color=GREY, w=1.4); f.tex(along(O, 205, 108), "*R*_E", halo=True); q = along(O, -25, r); f.seg(O, q, color=GREY, w=1.4); f.tex(add(along(O, -25, 46), (6, 16)), "*r*"); f.seg(along(O, -25, 70), P(165, -32), color=GREY, w=1.2); f.tex(P(170, -32), "*r* = *R*_E − *d*", anchor="start", size=16)
    f.seg(along(O, 35, 108), P(165, 92), color=GREY, w=1.2); f.tex(P(170, 92), "this shell: no force", anchor="start", size=16); f.seg(along(O, 5, 70), P(165, 30), color=GREY, w=1.2); f.tex(P(170, 30), "this sphere pulls", anchor="start", size=16)


@fig
def g_graph(f):
    g = gaxes(f, (0, 3.2), (0, 1.15), "*r*", "*g*(*r*)", w=390); F = lambda r: r if r < 1 else 1 / r ** 2; g.curve(F, 0, 1, color=RED, n=2); g.curve(F, 1, 3.2, color=RED); g.vline(1, 0, 1); g.hline(1, 0, 1); g.xtick(1, "*R*_E"); g.ytick(1, "*g*"); g.vline(2, 0, F(2)); g.hline(.25, 0, 2); g.xtick(2, "2*R*_E"); g.ytick(.25, "*g*/4"); f.tex(g.at(.31, .1), "grows as *r*", color=RED, anchor="start", size=15); f.tex(g.at(1.6, .62), "falls as 1/*r*^2", color=RED, anchor="start")


# ---------------------------------------------------------------- 7.7 to 7.10
@fig
def u_graph(f):
    g = Graph(f, P(0, 0), 340, 200, (0, 5), (-1.15, .15)); U = lambda r: -1 / r; g.axes("*r*", "*U*"); g.curve(U, 1, 5, color=BLUE); g.vline(1, 0, -1); g.hline(-1, 0, 1); g.xtick(1, "*R*_E", dy=15); g.ytick(-1, "−*GM*_E*m*/*R*_E"); close(slope(U, 1), 1, "slope", 1e-6)
    f.seg(g.at(1, -1), g.at(1.75, -.25), color=RED, dash="6 4", w=1.8); f.tex(g.at(1.9, -.22), "slope *mg*", color=RED, anchor="start", size=16); f.dot(g.at(1, -1), color=BLUE)


@fig
def square(f):
    l = 170; cs = [P(0, 0), P(l, 0), P(l, l), P(0, l)]; f.poly(cs, fill="#ffffff"); O = mid(cs[0], cs[2])
    for a, b in ((0, 2), (1, 3)): f.seg(cs[a], cs[b], color=GREY, dash="5 4", w=1.6)
    for c, d in zip(cs, ((-24, -8), (24, -8), (24, 8), (-24, 8))): f.ball(c, 10); f.tex(add(c, d), "*m*")
    f.dot(O, color=RED); f.tex(P(l / 2, -18), "*l*"); f.tex(add(mid(O, cs[2]), (-12, 10)), "*r*"); close(dist(O, cs[2]), l / math.sqrt(2), "half diagonal")


@fig
def neutral(f):
    R = 46; a, b = P(0, 0), P(6 * R, 0); N = P(2 * R, 0); close(1 / dist(a, N) ** 2, 4 / dist(b, N) ** 2, "equal pulls"); f.ball(a, R, fill=FILL_BLUE); f.ball(b, R, fill=FILL_ORANGE); f.seg(P(R, 0), P(5 * R, 0), color=GREY, dash="5 4", w=1.6)
    f.dot(a); f.dot(b); f.tex(P(0, 20), "*M*"); f.tex(P(6 * R, 20), "4*M*"); f.dot(N, color=RED); f.tex(add(N, (0, 18)), "*N*", color=RED); f.seg(a, along(a, 240, R), color=GREY, w=1.4); f.tex(P(2, -24), "*R*", size=15)
    f.dim(P(0, -R - 16), P(2 * R, -R - 16), "2*R*", off=-14); f.dim(P(2 * R, -R - 16), P(6 * R, -R - 16), "4*R*", off=-14); f.dim(P(0, -R - 56), P(6 * R, -R - 56), "6*R*", off=-14)


@fig
def cannon(f):
    O = P(0, 0); R = 110; r0 = 1.35 * R; planet(f, O, R); f.poly([P(-7, R - 1), P(7, R - 1), P(4, r0), P(-4, r0)], fill="#bcaaa4"); f.dot(O)
    for k, col, s in ((.3, BLUE, "1"), (.82, PURPLE, "2"), (1, RED, "3")):      # k = (v/v0)^2; the start is the farthest point
        e = 1 - k; near = 270; p = k * r0; close(dist(O, conic(O, p, e, near, 90)), r0, "start")
        end = 360 if k == 1 else math.degrees(math.acos((1 - p / R) / e)); q = [conic(O, p, e, near, 90 - end * i / 120) for i in range(121)]
        if k < 1: close(dist(O, q[-1]), R, "lands", 1e-6); f.ball(q[-1], 4, fill=col, color=col)
        f.path(q, color=col); at = q[{"1": 95, "2": 78, "3": 100}[s]]; f.tex(along(at, dirto(O, at), {"1": 16, "2": 12, "3": 14}[s]), s, color=col, bold=True)
    f.open_arrow(P(6, r0 + 12), P(48, r0 + 12)); f.tex(P(60, r0 + 14), "*v*", color=GREEN)


def eng(f, names, scale=1):
    g = Graph(f, P(0, 0), 340, 230, (0, 5), (-1.1, .62)); g.axes("*r*", "energy"); K, U, E = (lambda r: .5 / r), (lambda r: -1 / r), (lambda r: -.5 / r)
    for x in (1, 2, 4): close(K(x) + U(x), E(x), "E = K + U")
    for fn, c, s, x, dy in ((K, GREEN, names[0], 1.6, .46), (E, RED, names[1], 2.2, -.12), (U, BLUE, names[2], 1.9, -.75)): g.curve(fn, 1, 5, color=c); f.tex(g.at(x, dy), s, color=c, anchor="start")
    return g

@fig
def energies(f): g = eng(f, ("*K* = *GMm*/2*r*", "*E*", "*U* = −*GMm*/*r*")); g.xtick(1, "*R*_E", dy=-16, dx=-14); g.vline(1, -1, .5)

@fig
def which_energy(f): eng(f, ("*P*", "*Q*", "*S*"))


# ---------------------------------------------------------------- Going further
@fig
def ring(f):
    O = P(0, 0); R = 95; x = 190; f.path(ell(O, 26, R), color=INK, w=5); axis(f, P(-60, 0), P(x + 70, 0)); p = P(x, 0); f.dot(O); t = P(0, R); b = P(0, -R)
    f.seg(O, t, color=GREY, w=1.6); f.seg(p, t, color=GREY, dash="5 4", w=1.6); f.seg(p, b, color=GREY, dash="5 4", w=1.6); fs = []
    for q in (t, b): h = along(p, dirto(p, q), 66); f.arrow(p, h, color=RED); f.ball(q, 6, fill=FILL_RED); fs.append(sub(h, p))
    close(fs[0][1] + fs[1][1], 0, "across"); f.ball(p, 5); f.tex(add(p, (10, 18)), "*P*", bold=True); f.tex(P(-12, 50), "*R*", halo=True); f.tex(add(mid(p, t), (8, 16)), "*s*"); f.angle(p, dirto(p, t), 180, "φ", r=74, lr=88, color=INK); f.dim(P(0, -R - 22), P(x, -R - 22), "*x*", off=-14); f.tex(P(-44, 72), "*M*")


@fig
def shell_proof(f):
    O = P(0, 0); R = 105; r = 265; p = P(r, 0); th = 58; f.circle(O, R, color=INK, w=2.6); a1, a2 = th - 5, th + 5
    f.fill([along(O, a1 + i, R) for i in range(11)] + [along(O, -a1 - 10 + i, R) for i in range(11)], "#ffcc80"); x = R * cos(th); h = R * sin(th)
    for a in (a1, a2): f.seg(along(O, a, R), along(O, -a, R), w=1.4)
    q = along(O, th, R); f.seg(O, p, color=GREY, w=1.8); f.seg(O, q, w=1.8); f.seg(q, p, color=BLUE, w=2); f.dot(O); f.ball(p, 5); f.angle(O, 0, th, "θ", expect=th, r=24, lr=36, color=INK); close(dist(p, q) ** 2, R * R + r * r - 2 * R * r * cos(th), "cosine rule", 1e-6)
    f.tex(P(-12, -14), "*O*"); f.tex(add(p, (14, -12)), "*P*", bold=True); f.tex(add(mid(O, q), (-13, 8)), "*R*"); f.tex(add(mid(q, p), (10, 14)), "*s*", color=BLUE); f.tex(P(180, -15), "*r*"); f.seg(along(O, -th, R + 3), P(100, -R - 12), color=GREY, w=1.2); f.tex(P(104, -R - 14), "ring d*M*", anchor="start", size=16)


@fig
def v_graph(f):
    g = Graph(f, P(0, 0), 350, 215, (0, 4), (-1.7, .15)); out = lambda r: -1 / r; ins = lambda r: -(3 - r * r) / 2; close(ins(1), out(1), "joins"); close(slope(ins, 1), 1, "same slope", 1e-4); g.axes("*r*", "*V*"); g.curve(out, 1, 4, color=PURPLE); g.curve(ins, 0, 1, color=RED); f.path([g.at(0, -1), g.at(1, -1)], color=BLUE, w=2.6)
    g.vline(1, 0, -1); g.xtick(1, "*R*", dy=15); g.ytick(-1, "−*GM*/*R*"); g.ytick(-1.5, "−3*GM*/2*R*"); f.tex(g.at(.5, -.9), "shell", color=BLUE, size=16); f.tex(g.at(.75, -1.42), "solid sphere", color=RED, size=16, anchor="start"); f.tex(g.at(2, -.75), "both", color=PURPLE, size=16, anchor="start")


@fig
def cavity(f):
    O = P(0, 0); R = 130; C = P(58, 26); rh = 56; f.ball(O, R, fill=FILL_ORANGE); f.ball(C, rh, fill="#ffffff"); d = unit(dirto(C, O)); p = P(62, 64); assert dist(p, C) < rh
    for s in (20, 40): q = along(add(C, mul(d, -19)), dirto(C, O) + 90, s); f.arrow(q, add(q, mul(d, 40)), color=RED, w=2, head=9)
    f.arrow(O, p, color=BLUE, w=2); f.arrow(C, p, color=PURPLE, w=2); f.dot(O); f.dot(C); f.dot(p, color=GREEN); f.tex(P(-14, -8), "*O*"); f.tex(add(C, (15, 2)), "*C*"); f.tex(add(p, (12, 8)), "*P*", color=GREEN); f.vec(P(14, 38), "r", color=BLUE); f.tex(add(mid(C, p), (14, 0)), "*r*′", color=PURPLE); f.tex(P(-70, 60), "ρ"); f.seg(add(C, (34, -30)), P(150, -62), color=GREY, w=1.2); f.vec(P(162, -64), "g", color=RED)


@fig
def latitude(f):
    O = P(0, 0); R = 125; la = 40; planet(f, O, R); axis(f, P(0, -R - 28), P(0, R + 34)); f.seg(P(-R, 0), P(R, 0), color=GREY, dash="5 4", w=1.6); p = along(O, la, R); c = P(0, p[1]); close(dist(c, p), R * cos(la), "radius"); f.seg(O, p, color=GREY, w=1.6); f.seg(c, p, color=GREY, dash="5 4", w=1.6); f.tex(add(mid(c, p), (-4, 13)), "*R*_E cos λ", size=16)
    f.arrow(p, along(p, la + 180, 62), color=RED); f.tex(add(along(p, la + 180, 42), (14, -14)), "*g*", color=RED); f.arrow(p, add(p, (52, 0)), color=PURPLE); f.tex(add(p, (60, 0)), "ω^2*R*_E cos λ", color=PURPLE, anchor="start"); f.ball(p, 6); f.angle(O, 0, la, "λ", expect=la, r=32, lr=46, color=INK); f.dot(O); spin(f, P(0, R + 22), 15, 200, 340); f.tex(P(28, R + 24), "ω", color=GREEN); f.tex(P(60, -14), "equator", size=15); f.tex(P(-14, R + 30), "axis", size=15, anchor="end")


@fig
def launch(f):
    O = P(0, 0); r = 75; planet(f, O, 30); s = P(0, r)
    for k, col, lab, t1, t2 in ((.75, BLUE, "less than *v*_0", 90, 450), (1, GREEN, "*v*_0", 90, 450), (1.4, ORANGE, "more than *v*_0", 90, 450), (2, RED, "√2 *v*_0", 90, -10)):
        e = abs(k - 1); near = 90 if k > 1 else 270; p = k * r; close(dist(O, conic(O, p, e, near, 90)), r, "start"); assert k * r / (1 + e) > 30; f.path(orbit(O, p, e, near, t1, t2), color=col)
    f.dot(O); f.ball(s, 5); f.open_arrow(P(4, r + 8), P(50, r + 8)); f.tex(P(62, r + 10), "*v*", color=GREEN)
    for a, b, lab, col, an in ((P(-40, -22), P(-150, -30), "less than *v*_0", BLUE, "end"), (along(O, 150, r), P(-150, 60), "*v*_0", GREEN, "end"), (conic(O, 1.4 * r, .4, 90, 245), P(-150, -125), "between *v*_0 and √2 *v*_0", ORANGE, "end"), (conic(O, 2 * r, 1, 90, 25), P(200, 80), "√2 *v*_0", RED, "start")): f.seg(a, b, color=col, w=1.1, dash="2 3"); f.tex(add(b, (-5 if an == "end" else 5, 0)), lab, color=col, anchor=an, size=16)


@fig
def transfer(f):
    R = 34; O = P(0, 0); planet(f, O, R); f.circle(O, 4 * R, color=BLUE, w=2.2, dash="7 5"); a, e = 2.5 * R, .6; p = a * (1 - e * e); q = orbit(O, p, e, 180, 0, 180); close(q[0][0], 4 * R, "far point"); close(q[-1][0], -R, "touches"); f.path(q, color=RED); f.dot(O); f.ball(P(4 * R, 0), 6)
    f.dim(O, P(4 * R, 0), "4*R*", off=-14); f.tex(P(-R - 14, 0), "*R*", anchor="end"); f.ball(P(-R, 0), 4, fill=RED, color=RED); vel(f, P(4 * R + 2, 4), (0, 46), "*v*"); f.tex(P(40, 78), "half of an ellipse", color=RED, size=15); close(add(q[0], mul(sub(q[-1], q[0]), .5))[0], 4 * R - a, "centre")


@fig
def double_star(f):
    C = P(0, 0); r1, r2 = 140, 70; a = 20; p1, p2 = along(C, a, r1), along(C, a + 180, r2); close(1 * r1, 2 * r2, "m1 r1 = m2 r2"); f.circle(C, r1, color=GREY, dash="6 5"); f.circle(C, r2, color=GREY, dash="6 5"); f.seg(p1, p2, w=1.8); f.cross(C); f.tex(P(6, -20), "*C*", color=RED)
    f.ball(p1, 12, fill="#ffe082"); f.ball(p2, 17, fill="#ffcc80"); f.tex(add(p1, (18, 12)), "*m*_1", anchor="start"); f.tex(add(p2, (-24, 16)), "*m*_2", anchor="end"); vel(f, p1, mul(unit(a + 90), 56)); vel(f, p2, mul(unit(a - 90), 28)); f.tex(add(along(C, a, 98), (-5, 16)), "*r*_1"); f.tex(add(mid(C, p2), (4, -16)), "*r*_2")


@fig
def paths(f):
    R = 48
    O = P(0, 0); planet(f, O, R); f.dot(O); t = 50; e = .55; p = R * (1 - e * cos(t)); q = orbit(O, p, e, 270, 90 - t, 90 + t); close(dist(O, q[0]), R, "on the ground", 1e-6); f.path(q, color=RED)
    for a in (90 - t, 90 + t): f.ball(along(O, a, R), 4, fill=RED, color=RED)
    f.tex(P(0, -R - 20), "*P*", bold=True); f.tex(P(0, -14), "*O*", size=15)
    O = P(185, 0); planet(f, O, R); f.dot(O); s = along(O, 100, R); f.path([P(s[0] + 16 * u, s[1] + 9 * u + 3.2 * u * u) for u in [i / 10 for i in range(41)]], color=RED); f.ball(s, 4, fill=RED, color=RED); f.tex(P(185, -R - 20), "*Q*", bold=True); f.tex(P(185, -14), "*O*", size=15)
    O = P(400, 0); planet(f, O, R); f.dot(O); f.path(ell(O, 1.75 * R, R + 1.5), color=RED); f.tex(P(400, -R - 20), "*R*", bold=True); f.tex(P(400, -14), "*O*", size=15)


@fig
def coverage(f):
    O = P(0, 0); R = 46; r = 6.6 * R; S = P(r, 0); th = math.degrees(math.acos(1 / 6.6)); planet(f, O, R)
    for s in (1, -1): t = along(O, s * th, R); close(abs((dirto(t, S) - dirto(t, O) + 180) % 360 - 180), 90, "tangent", 1e-6); f.seg(O, t, w=1.6); f.seg(t, S, color=BLUE, w=1.8)
    f.seg(O, S, color=GREY, dash="5 4", w=1.6); f.dot(O); f.ball(S, 6, fill=FILL_RED); f.angle(O, 0, th, "θ", r=18, lr=30, color=INK); f.tex(add(S, (12, 0)), "satellite", anchor="start", size=16); f.tex(P(-8, 22), "*R*_E", anchor="end", size=15); f.tex(P(125, -11), "*r* = 6.6 *R*_E", size=14); t = along(O, th, R); f.right(t, dirto(t, O), dirto(t, S), 8)


@fig
def sidereal(f):
    S = P(0, 0); r = 175; al = 26; sun(f, S, 16); f.path([along(S, t, r) for t in range(250, 316)], color=GREY, w=1.5, dash="6 5"); f.tex(P(-24, 0), "Sun", anchor="end")
    for k, a in enumerate((270, 270 + al)):
        c = along(S, a, r); planet(f, c, 24); f.arrow(c, along(c, 90, 66), color=BLUE, w=2.2); m = along(c, 90, 24); f.ball(m, 4, fill=RED, color=RED); f.tex(add(c, (4 if k else 0, -38)), ("noon today", "one full turn later")[k], size=15, anchor="start" if k else "middle")
        if k: close((dirto(c, S) - 90) % 360, al, "extra angle", 1e-6); f.seg(c, S, color=ORANGE, w=1.8, dash="5 4"); f.angle(c, 90, 90 + al, "", r=52, color=RED); f.tex(add(along(c, 90 + al / 2, 78), (-2, 0)), "1°", color=RED); f.tex(add(c, (12, 66)), "to the star", color=BLUE, anchor="start", size=15)
        else: f.seg(c, S, color=ORANGE, w=1.8, dash="5 4")
    f.tex(P(60, 24), "(the angle is drawn much too large)", size=14, anchor="start")


@fig
def hole_force(f):
    k = 90; O = P(0, 0); f.ball(O, k, fill=FILL_ORANGE); H = P(k / 2, 0); f.ball(H, k / 2, fill="#ffffff"); m = P(2 * k, 0); f.seg(O, m, color=GREY, dash="5 4", w=1.5); f.dot(O); f.dot(H); f.ball(m, 6, fill=FILL_RED); f.tex(add(m, (0, 18)), "*m*"); f.tex(P(-14, 0), "*O*", anchor="end"); f.dim(P(0, -k - 18), P(2 * k, -k - 18), "2*R*", off=-14); f.dim(H, add(H, (0, k / 2)), "*R*/2", off=-17)


@fig
def bowl(f):
    C = P(0, 0); R = 125; f.path([along(C, t, R) for t in range(180, 361, 3)], color=INK, w=5); f.seg(P(-R, 0), P(R, 0), color=GREY, dash="5 4", w=1.6); p = P(66, 0); L = 44
    for o, rays in ((C, (("*a*", 180), ("*b*", 90), ("*c*", 270))), (p, (("*d*", 180 + 45), ("*e*", 270), ("*f*", 315), ("*g*", 90)))):
        for s, a in rays: f.arrow(o, along(o, a, L), color=BLUE, w=2.2); f.tex(add(along(o, a, L + 13), (0, 11 if s == "*a*" else 0)), s)
    f.dot(C); f.dot(p); f.tex(P(13, 14), "*C*", bold=True); f.tex(add(p, (14, 14)), "*P*", bold=True)


# ---------------------------------------------------------------- tests
@fig
def test_orbit(f):
    a, e = 170, .55; p = a * (1 - e * e); S = P(0, 0); f.path(orbit(S, p, e, 180)); sun(f, S); f.tex(P(0, -24), "*S*")
    for t, s in ((180, "1"), (100, "2"), (0, "3"), (-40, "4")): q = conic(S, p, e, 180, t); f.ball(q, 6); f.tex(along(q, {180: 180, 100: 100, 0: 0, -40: -60}[t], 18), s, bold=True)

@fig
def test_bound(f):
    g = Graph(f, P(0, 0), 350, 210, (0, 5), (-66, 8)); U = lambda r: -60 / r; g.axes("*r*", "energy (MJ)"); g.curve(U, 1, 5); g.vline(1, 0, -60); g.xtick(1, "*R*", dy=15); g.ytick(-60, "−60"); g.ytick(-20, "−20"); g.hline(-60, 0, 1); f.seg(g.at(0, -20), g.at(5, -20), color=RED, w=2.2); f.tex(g.at(4.8, -25), "*E*", color=RED); f.tex(g.at(1.75, -44), "*U*", color=BLUE); close(U(3), -20, "meets at 3R")

@fig
def test_semi(f):
    C = P(0, 0); R = 110; f.path([along(C, t, R) for t in range(0, 181, 3)], color=INK, w=5); f.seg(P(-R, 0), P(R, 0), color=GREY, dash="5 4", w=1.5); f.ball(C, 7, fill=FILL_RED); f.tex(P(0, -20), "*m*"); f.tex(along(C, 60, R + 18), "*M*"); f.tex(along(C, 130, R + 24), "length *L*", anchor="end")

@fig
def test_thick(f):
    big = lambda r: 0 if r < 1 else (r - 1 / r ** 2) if r < 2 else 7 / r ** 2
    top = big(2); close(top, 1.75, "top")
    fs = {"P": big, "Q": lambda r: r * .875 if r < 2 else 7 / r ** 2, "R": lambda r: 0 if r < 2 else 7 / r ** 2, "S": lambda r: top if r < 2 else 7 / r ** 2}
    for i, (s, fn) in enumerate(fs.items()):
        g = Graph(f, P(235 * (i % 2), -175 * (i // 2)), 170, 105, (0, 5), (0, 2)); g.axes("*r*", "*g*"); g.curve(fn, 0, 1.9999, color=RED, n=200); g.curve(fn, 2, 5, color=RED); g.xtick(1, "*a*"); g.xtick(2, "2*a*"); f.tex(g.at(3.6, 1.6), s, bold=True)
        if s == "R": f.seg(g.at(2, 0), g.at(2, top), color=GREY, dash="4 4", w=1.4)

@fig
def test_cavity(f):
    O = P(0, 0); R = 105; f.ball(O, R, fill=FILL_ORANGE); H = P(R / 2, 0); f.ball(H, R / 2, fill="#ffffff"); f.dot(O); f.tex(P(-12, 0), "*O*", anchor="end"); f.ball(P(R - 7, 0), 6, fill=FILL_RED); f.tex(P(R + 16, 0), "*S*", bold=True); f.seg(O, along(O, 135, R), color=GREY, w=1.5); f.tex(add(along(O, 135, 60), (12, 8)), "*R*"); f.tex(P(-50, -50), "ρ")

@fig
def test_angle(f):
    O = P(0, 0); R = 100; planet(f, O, R); a, e = R, .5; p = a * (1 - e * e); t = 60; q = orbit(O, p, e, 270, 90 - t, 90 + t); close(dist(O, q[0]), R, "ground", 1e-6); close(dist(O, q[60]), 1.5 * R, "top", 1e-6)
    s = q[-1]; d = dirto(q[-1], q[-2]); close((dirto(O, s) - d) % 360, 60, "60 degrees to the vertical", 1.2); f.seg(O, along(s, dirto(O, s), 52), color=GREY, dash="5 4", w=1.5); f.open_arrow(s, along(s, dirto(O, s) - 60, 56)); f.angle(s, dirto(O, s) - 60, dirto(O, s), "60°", expect=60, r=22, lr=40, color=INK); f.ball(s, 5); f.dot(O); f.tex(P(14, -12), "*O*"); f.tex(add(along(s, dirto(O, s) - 60, 70), (0, 0)), "*v*", color=GREEN)

@fig
def test_core(f):
    O = P(0, 0); R = 125; f.ball(O, R, fill=FILL_GREY); f.ball(O, R / 2, fill="#ffab91"); f.dot(O); f.poly([P(-5, R / 2 - 1), P(5, R / 2 - 1), P(5, R + 2), P(-5, R + 2)], fill="#ffffff"); f.ball(P(0, R - 4), 4, fill=RED, color=RED); f.tex(P(0, 22), "9ρ"); f.tex(P(82, 42), "ρ"); f.tex(P(16, R + 16), "shaft", anchor="start", size=16); f.dim(O, P(R / 2, 0), "*R*/2", off=-13); q = along(O, 215, R); f.seg(O, q, color=GREY, w=1.5); f.tex(add(along(O, 215, 95), (-4, 14)), "*R*")

@fig
def test_horizon(f):
    O = P(0, 0); R = 80; planet(f, O, R); f.path([along(O, t, 2 * R) for t in range(0, 181, 3)], color=GREY, dash="6 5", w=1.6); s = P(0, R); y = 2 * R * sin(30); close(y, R, "horizon meets orbit at 60 degrees from overhead"); f.seg(P(-2 * R * cos(30) - 16, R), P(2 * R * cos(30) + 16, R), color=BLUE, w=2); f.ball(s, 5, fill=FILL_RED); f.dot(O); f.tex(P(0, R + 18), "person", size=16); f.tex(P(165, R + 14), "horizon", color=BLUE, size=16, anchor="start"); f.ball(along(O, 62, 2 * R), 6); f.tex(add(along(O, 62, 2 * R), (12, 10)), "satellite", size=16, anchor="start"); f.tex(P(14, 36), "*R*"); f.seg(O, s, color=GREY, w=1.5); q = along(O, 180, 2 * R); f.dim(O, q, "", off=13); f.tex(P(-122, -14), "2*R*")

@fig
def test_kick(f):
    O = P(0, 0); r = 90; planet(f, O, 24); f.circle(O, r, color=GREY, dash="6 5"); f.dot(O); s = P(r, 0); f.ball(s, 6, fill=FILL_RED); vel(f, add(s, (0, 6)), (0, 60), "*v*_0"); f.open_arrow(add(s, (6, 0)), add(s, (36, 0)), color=RED); f.tex(add(s, (46, 0)), "push", color=RED, anchor="start", size=16); f.dim(O, s, "*r*_0", off=-14)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_7: {len(FIGS)} figures ok")
