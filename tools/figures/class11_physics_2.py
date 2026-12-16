"""Figures for class 11 physics Ch 2, Motion in a Straight Line. Every graph is drawn from its equation of motion; areas, slopes,
turning points and meeting times written on a figure are asserted against the drawn curve."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/2")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
def rect(f, x0, y0, x1, y1, fill, color=INK): f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)
def pl(*pts):
    """Piecewise-linear function through the points."""
    def fn(t):
        for (a, u), (b, v) in zip(pts, pts[1:]):
            if t <= b: return u + (v - u) * (t - a) / (b - a)
        return pts[-1][1]
    return fn
def line(g, *pts, **kw): g.f.path([g.at(*p) for p in pts], color=kw.pop("color", BLUE), **kw)
def ticks(g, xs=(), ys=()):
    for x in xs: g.xtick(x, str(x).replace("-", "−"))
    for y in ys: g.ytick(y, str(y).replace("-", "−"))
def panel(f, o, title, xl="*t*", yl="*x*", w=130, h=100, yr=(0, 1), xr=(0, 1)):
    g = Graph(f, o, w, h, xr, yr); g.axes(xl, yl, ext=12)
    if title: f.tex(P(o[0] + w / 2, o[1] - 30), title, size=16)
    return g


@fig
def axis(f):
    s = 62; X = lambda v: v * s
    f.arrow(P(X(-2.6), 0), P(X(6.8), 0), w=2); f.tex(P(X(7.1), 0), "*x* (m)", anchor="start", size=16)
    for i in range(-2, 7): f.seg(P(X(i), -5), P(X(i), 5), w=1.8); f.tex(P(X(i), -20), str(i).replace("-", "−"), size=16)
    for v, n in ((0, "*O*"), (5, "*P*"), (2, "*Q*")): f.dot(P(X(v), 0), color=RED); f.tex(P(X(v) - (14 if v == 2 else 0), 20), n, color=RED)
    close(abs(5) + abs(2 - 5), 8, "path length")
    f.open_arrow(P(X(0), 44), P(X(5), 44)); f.seg(P(X(5), 44), P(X(5), 60), color=GREEN); f.open_arrow(P(X(5), 60), P(X(2), 60)); f.tex(P(X(2.5), 80), "path: 5 m + 3 m = 8 m", color=GREEN, size=16)
    f.arrow(P(X(0), -46), P(X(2), -46), color=BLUE); f.tex(P(X(2.2), -46), "displacement: +2 m", color=BLUE, anchor="start", size=16)
    f.arrow(P(X(5.2), 100), P(X(6.6), 100), w=2); f.tex(P(X(5.9), 116), "positive", size=16)


@fig
def xt_lines(f):
    for i, (pts, t) in enumerate(((((0, .55), (1, .55)), "at rest"), (((0, .15), (1, .9)), "*v* > 0"), (((0, .9), (1, .15)), "*v* < 0"))):
        g = panel(f, P(i * 180, 0), t); line(g, *pts)


@fig
def chord_tangent(f):
    x = lambda t: .08 * t ** 3; g = Graph(f, P(0, 0), 400, 290, (0, 5.6), (0, 14)); g.axes("*t* (s)", "*x* (m)"); ticks(g, (1, 2, 3, 4, 5), (5, 10))
    g.curve(x, 0, 5.5); mc = (x(5) - x(3)) / 2; close(mc, 3.92, "chord"); close(slope(x, 4), 3.84, "tangent", 1e-5)
    ch = lambda t: x(3) + mc * (t - 3); ta = lambda t: x(4) + 3.84 * (t - 4)
    line(g, (2.6, ch(2.6)), (5.4, ch(5.4)), color=ORANGE, w=2); line(g, (2.75, ta(2.75)), (5.5, ta(5.5)), color=RED, w=2)
    for t in (3, 5): g.f.seg(g.at(t, 0), g.at(t, x(t)), color=GREY, dash="4 4", w=1.3)
    for t, n, c, d in ((3, "*P*_1", ORANGE, (-18, 10)), (5, "*P*_2", ORANGE, (-18, 12)), (4, "*P*", RED, (12, -14))): f.dot(g.at(t, x(t)), color=c); f.tex(add(g.at(t, x(t)), d), n, color=c)
    f.tex(P(20, 262), "chord: slope 3.92", color=ORANGE, anchor="start", size=16); f.tex(P(20, 238), "tangent at 4 s: slope 3.84", color=RED, anchor="start", size=16)


@fig
def turning(f):
    x = lambda t: t ** 3 - 6 * t * t + 9 * t; g = Graph(f, P(0, 0), 380, 200, (0, 4.3), (0, 5)); g.axes("*t* (s)", "*x* (m)"); ticks(g, (1, 2, 3, 4), (2, 4)); g.curve(x, 0, 4.08)
    for t, v in ((0, 0), (1, 4), (3, 0), (4, 4)): close(x(t), v, "turning"); f.dot(g.at(t, v), color=RED)
    for t in (1, 3): close(slope(x, t), 0, "v = 0", 1e-6)
    f.tex(add(g.at(1, 4), (0, 18)), "*v* = 0", color=RED, size=16); f.tex(add(g.at(3, 0), (0, 22)), "*v* = 0", color=RED, size=16)


@fig
def corridor(f):
    g = Graph(f, P(0, 0), 400, 220, (0, 10), (-5, 7)); g.axes("*t* (s)", "*x* (m)"); p = ((0, 0), (3, 6), (5, 6), (10, -4))
    for x in range(1, 11): g.xtick(x, str(x) if x not in (9,) else "9", dy=-17 if x < 8 else 17)
    ticks(g, (), (-4, 2, 4, 6)); line(g, *p); g.f.seg(g.at(0, -4), g.at(10, -4), color=GREY, dash="4 4", w=1.3); close((-4 - 6) / 5, -2, "slope")


@fig
def xt_curves(f):
    for i, (fn, t) in enumerate(((lambda t: .1 + .8 * t * t, "*a* > 0"), (lambda t: .1 + .8 * (2 * t - t * t), "*a* < 0"), (lambda t: .1 + .8 * t, "*a* = 0"))):
        g = panel(f, P(i * 180, 0), t); g.curve(fn, 0, 1)


@fig
def vt_four(f):
    for i, (p, t, yr) in enumerate(((((0, .25), (1, .9)), "(a)", (0, 1)), (((0, .9), (1, .25)), "(b)", (0, 1)), (((0, -.25), (1, -.9)), "(c)", (-1, 0)), (((0, .7), (1, -.5)), "(d)", (-.6, .8)))):
        o = P((i % 2) * 230, -(i // 2) * 185); g = Graph(f, o, 160, 110, (0, 1), yr); g.axes("*t*", "*v*", ext=12); line(g, *p); f.tex(P(o[0] + 80, o[1] - 28), t, size=16)
        if i == 3: t1 = .7 / 1.2; close(pl(*p)(t1), 0, "t1"); f.dot(g.at(t1, 0), color=RED); f.tex(add(g.at(t1, 0), (14, 14)), "*t*_1", color=RED)


@fig
def area_rect(f):
    g = Graph(f, P(0, 0), 280, 150, (0, 1.15), (0, 1.2)); g.axes("*t*", "*v*"); g.shade(lambda t: .8, 0, 1); line(g, (0, .8), (1.1, .8)); g.f.seg(g.at(1, 0), g.at(1, .8), color=GREY, dash="4 4")
    g.ytick(.8, "*u*"); g.xtick(1, "*T*"); f.tex(g.at(.5, .4), "area = *uT*")


@fig
def area_strips(f):
    v = lambda t: 1 + .9 * t - .12 * t * t; g = Graph(f, P(0, 0), 340, 190, (0, 5.4), (0, 3)); g.axes("*t*", "*v*"); n = 10; w = .5; s = 0
    for i in range(n):
        a = i * w; m = v(a + w / 2); s += m * w; hot = i == 6; f.poly([g.at(a, 0), g.at(a + w, 0), g.at(a + w, m), g.at(a, m)], fill=FILL_ORANGE if hot else FILL_BLUE, color=GREY)
        if hot: f.tex(add(g.at(a + w / 2, 0), (0, -18)), "Δ*t*"); f.tex(g.at(a + w / 2, m / 2), "*v*")
    close(s, area(v, 0, 5), "strips", .02); g.curve(v, 0, 5.2)


@fig
def signed_area(f):
    v = lambda t: 6 - 2 * t; g = Graph(f, P(0, 0), 330, 220, (0, 5.5), (-5, 7)); close(area(v, 0, 3), 9, "9", 1e-4); close(area(v, 3, 5), -4, "-4", 1e-4); g.y0 = 0
    g.shade(v, 0, 3); g.shade(v, 3, 5, color=FILL_RED); g.axes("*t* (s)", "*v* (m s^{−1})"); g.curve(v, 0, 5.2); g.f.seg(g.at(5, 0), g.at(5, -4), color=GREY, w=1.3); g.xtick(3, "3", dx=8, dy=17); g.xtick(5, "5", dy=17); ticks(g, (), (6, -4))
    f.tex(g.at(.9, 1.7), "+9 m", color=BLUE); f.tex(g.at(4.46, -1.3), "−4 m", color=RED, size=16)


@fig
def tram(f):
    p = ((0, 0), (5, 10), (15, 10), (20, 0)); v = pl(*p); close(area(v, 0, 20), 150, "tram", 1e-3); g = Graph(f, P(0, 0), 380, 150, (0, 21), (0, 12)); g.y0 = 0; g.shade(v, 0, 20); g.axes("*t* (s)", "*v* (m s^{−1})"); line(g, *p); ticks(g, (5, 10, 15, 20), (5, 10))


@fig
def area_linear(f):
    v = lambda t: .45 + .5 * t; g = Graph(f, P(0, 0), 300, 200, (0, 1.2), (0, 1.15)); g.y0 = 0; g.shade(lambda t: .45, 0, 1); f.fill([g.at(0, .45), g.at(1, .45), g.at(1, .95)], FILL_ORANGE); g.axes("*t*", "*v*"); g.curve(v, 0, 1.1)
    g.f.seg(g.at(0, .45), g.at(1, .45), color=GREY, dash="4 4"); g.f.seg(g.at(1, 0), g.at(1, .95), color=GREY); g.ytick(.45, "*v*_0"); g.hline(.95, 0, 1); g.ytick(.95, "*v*"); g.xtick(1, "*t*")
    f.tex(g.at(.5, .22), "*v*_0*t*"); f.tex(g.at(.72, .59), "½*at*^2"); g.f.dim(g.at(1.07, .45), g.at(1.07, .95), "", color=GREY); f.tex(add(g.at(1.09, .62), (4, 0)), "*at*", anchor="start")


@fig
def free_fall(f):
    for i, (yl, fn, yr, lab, yv) in enumerate((("*a* (m s^{−2})", lambda t: -9.8, (-12, 3), "−9.8", -9.8), ("*v* (m s^{−1})", lambda t: -9.8 * t, (-22, 4), "−19.6", -19.6), ("*y* (m)", lambda t: -4.9 * t * t, (-22, 4), "−19.6", -19.6))):
        g = Graph(f, P(0, -i * 190), 260, 130, (0, 2.3), yr); g.axes("*t* (s)", yl); g.curve(fn, 0, 2, color=(RED, BLUE, GREEN)[i]); close(fn(2), yv, "value at 2 s"); g.ytick(yv, lab)
        for t in (1, 2): g.xtick(t, str(t), dy=15)
        if i: g.f.seg(g.at(0, yv), g.at(2, yv), color=GREY, dash="4 4", w=1.3); g.f.seg(g.at(2, 0), g.at(2, yv), color=GREY, dash="4 4", w=1.3)


@fig
def building(f):
    s = 6; y = lambda t: 25 + 20 * t - 5 * t * t; close(max(y(i / 1000) for i in range(5000)), 45, "top"); close(y(5), 0, "ground")
    rect(f, -110, 0, 0, 25 * s, FILL_GREY); f.ground(P(-130, 0), P(190, 0))
    for r in range(3):
        for c in range(3): rect(f, -98 + 34 * c, 18 + 44 * r, -80 + 34 * c, 42 + 44 * r, "#ffffff", color=GREY)
    up, dn = 18, 40; A, B, C_ = P(up, 25 * s), P((up + dn) / 2, 45 * s), P(dn, 11)
    f.path([A, P(up, 43 * s), P(up + 4, 44.6 * s), B, P(dn - 4, 44.6 * s), P(dn, 43 * s), P(dn, 14)], color=GREY, w=1.6, dash="5 4")
    for q in (A, B, C_): f.ball(q, 8)
    f.arrow(P(up, 26.5 * s), P(up, 36 * s), color=GREEN); f.tex(P(up - 10, 33 * s), "20 m s^{−1}", anchor="end", color=GREEN, size=16)
    f.tex(P(up - 22, 25 * s + 14), "*A*"); f.tex(P(B[0], 45 * s + 20), "*B*"); f.tex(P(dn + 18, 14), "*C*")
    f.dim(P(90, 0), P(90, 25 * s), "", color=GREY); f.tex(P(98, 12.5 * s), "25 m", anchor="start"); f.dim(P(90, 25 * s), P(90, 45 * s), ""); f.tex(P(98, 35 * s), "20 m", anchor="start"); f.seg(P(0, 25 * s), P(90, 25 * s), color=GREY, dash="4 4", w=1.2); f.seg(B, P(90, 45 * s), color=GREY, dash="4 4", w=1.2)
    f.arrow(P(160, 60), P(160, 130), w=2); f.tex(P(160, 146), "+*y*"); f.tex(P(150, -26), "*y* = 0", size=16)


@fig
def odd_numbers(f):
    s = 17; ds = [n * n for n in range(5)]
    for n, d in enumerate(ds):
        f.ball(P(0, -d * s), 8); f.seg(P(14, -d * s), P(150, -d * s), color=GREY, w=1.2, dash="4 4"); f.tex(P(-18, -d * s), "0" if n == 0 else "*τ*" if n == 1 else f"{n}*τ*", anchor="end"); f.tex(P(158, -d * s), f"{d}", anchor="start", color=BLUE)
    for n in range(1, 5):
        a, b = ds[n - 1], ds[n]; close(b - a, 2 * n - 1, "odd"); f.dim(P(70, -b * s), P(70, -a * s), ""); f.tex(P(84, -(a + b) / 2 * s), str(b - a), anchor="start", color=RED)
    f.tex(P(-26, 34), "time", size=16); f.tex(P(74, 34), "gap", color=RED, size=16); f.tex(P(170, 34), "total fall", color=BLUE, size=16)


@fig
def relative_xt(f):
    g = Graph(f, P(0, 0), 190, 160, (0, 4), (0, 10)); g.axes("*t*", "*x*"); line(g, (0, 1), (4, 6)); line(g, (0, 4), (4, 9), color=ORANGE)
    for t in (1, 3): g.f.dim(g.at(t, 1 + 1.25 * t), g.at(t, 4 + 1.25 * t), "")
    f.tex(add(g.at(4, 6), (8, 0)), "*A*", color=BLUE, anchor="start"); f.tex(add(g.at(4, 9), (8, 0)), "*B*", color=ORANGE, anchor="start"); f.tex(P(95, -24), "*v*_B = *v*_A", size=16)
    g = Graph(f, P(270, 0), 190, 160, (0, 4), (0, 10)); g.axes("*t*", "*x*"); a = lambda t: 1 + 2 * t; b = lambda t: 4 + .8 * t; close(a(2.5), b(2.5), "meet"); line(g, (0, 1), (4, 9)); line(g, (0, 4), (4, 7.2), color=ORANGE); f.dot(g.at(2.5, 6), color=RED); f.tex(add(g.at(2.5, 6), (-26, 14)), "meet", color=RED, size=16)
    f.tex(add(g.at(4, 9), (8, 0)), "*A*", color=BLUE, anchor="start"); f.tex(add(g.at(4, 7.2), (8, -4)), "*B*", color=ORANGE, anchor="start"); f.tex(P(365, -24), "*v*_A > *v*_B", size=16)


@fig
def trains(f):
    s = 1.0; LA, LB = 180 * s, 120 * s
    for y, a0, t in ((0, -LA, "start of passing"), (-130, LB, "end of passing")):
        rect(f, 0, y, LB, y + 22, FILL_ORANGE); rect(f, a0, y + 34, a0 + LA, y + 56, FILL_BLUE); f.tex(P(LB / 2, y + 11), "120 m", size=16); f.tex(P(a0 + LA / 2, y + 45), "180 m", size=16)
        f.seg(P(-LA - 10, y), P(LA + LB + 10, y), color=GREY, w=1.4); f.seg(P(-LA - 10, y + 34), P(LA + LB + 10, y + 34), color=GREY, w=1.4); f.tex(P(-LA, y + 72), t, anchor="start", size=16)
    close(LB + LA - 0, 300, "front moves"); f.dot(P(0, 34), color=RED); f.dot(P(LB + LA, -96), color=RED); f.dim(P(0, -158), P(300, -158), "", color=RED); f.tex(P(150, -176), "its front moves 300 m past the other train", color=RED, size=16)
    for x in (0, 300): f.seg(P(x, 34 if x == 0 else -96), P(x, -164), color=RED, dash="3 4", w=1.1)


# ---- JEE
@fig
def start_stop(f):
    a, b = 1, 1.5; vm, T = 3, 5; close(vm / a + vm / b, T, "T"); g = Graph(f, P(0, 0), 320, 150, (0, 5.4), (0, 3.6)); v = pl((0, 0), (3, 3), (5, 0)); g.y0 = 0; g.shade(v, 0, 5); g.axes("*t*", "*v*"); line(g, (0, 0), (3, 3), (5, 0)); g.hline(3, 0, 3); g.ytick(3, "*v*_m"); g.vline(3, 0, 3)
    close(area(v, 0, 5), .5 * vm * T, "area", 1e-3); g.xtick(3, "*t*_1"); g.xtick(5, "*T*"); f.tex(add(g.at(1.5, 1.5), (-16, 14)), "slope *α*", anchor="end", size=16, halo=True); f.tex(add(g.at(4, 1.5), (14, 14)), "slope −*β*", anchor="start", size=16); f.tex(g.at(2.75, .85), "area = *d*")


@fig
def graph_chain(f):
    v = pl((0, 0), (4, 8), (8, 8), (11, -4)); X = lambda t: t * t if t <= 4 else 16 + 8 * (t - 4) if t <= 8 else 48 + 8 * (t - 8) - 2 * (t - 8) ** 2
    for t, q in ((4, 16), (8, 48), (10, 56), (11, 54)): close(X(t), q, "x"); close(area(v, 0, t), q, "area", 2e-2)
    g = Graph(f, P(0, 0), 380, 100, (0, 11.5), (-5, 3)); g.axes("*t* (s)", "*a* (m s^{−2})"); line(g, (0, 2), (4, 2), color=RED); line(g, (4, 0), (8, 0), color=RED, w=3.6); line(g, (8, -4), (11, -4), color=RED); ticks(g, (), (2, -4))
    for t, (u, w) in ((4, (2, 0)), (8, (0, -4)), (11, (0, -4))): g.f.seg(g.at(t, u), g.at(t, w), color=GREY, dash="3 4", w=1.3)
    h = Graph(f, P(0, -190), 380, 120, (0, 11.5), (-5, 9)); h.axes("*t* (s)", "*v* (m s^{−1})"); line(h, (0, 0), (4, 8), (8, 8), (11, -4)); ticks(h, (), (8, -4))
    k = Graph(f, P(0, -390), 380, 130, (0, 11.5), (0, 62)); k.axes("*t* (s)", "*x* (m)"); k.curve(X, 0, 11, color=GREEN); ticks(k, (2, 4, 6, 8, 10), (16, 48)); f.dot(k.at(10, 56), color=RED)
    for t in (4, 8, 10): f.seg(g.at(t, -5), k.at(t, 0), color="#cfd8dc", dash="3 5", w=1.1)
    for q in (g, h):
        for t in (4, 8): q.xtick(t, str(t), dy=15 if (q is g and t == 8) else -16, dx=0 if not (q is g and t == 4) else -10)
        q.xtick(10, "10", dy=15 if q is h else 15, dx=8 if q is h else 0)


@fig
def a_x(f):
    a = lambda x: 2 + 3 * x; close(area(a, 0, 2), 10, "area", 1e-4); g = Graph(f, P(0, 0), 260, 170, (0, 2.4), (0, 10)); g.y0 = 0; g.shade(a, 0, 2); g.axes("*x* (m)", "*a* (m s^{−2})"); g.curve(a, 0, 2.25); g.vline(2, 0, 8); g.hline(8, 0, 2); ticks(g, (1, 2), (2, 8)); f.tex(g.at(1.15, 2.2), "area = 10")


@fig
def terminal(f):
    v = lambda t: 20 * (1 - math.exp(-.5 * t)); close(slope(v, 1.3), 10 - .5 * v(1.3), "a = g - bv", 1e-5); g = Graph(f, P(0, 0), 360, 190, (0, 9), (0, 23)); g.axes("*t* (s)", "*v* (m s^{−1})"); g.curve(v, 0, 8.8); g.hline(20); ticks(g, (2, 4, 6, 8), (10, 20)); t = 2 * math.log(2); close(v(t), 10, "half"); f.dot(g.at(t, 10), color=RED); g.hline(10, 0, t); g.vline(t, 0, 10); f.tex(add(g.at(t, 10), (12, -6)), "1.39 s: half the steady speed", anchor="start", size=16, color=RED); f.tex(g.at(6, 21.6), "terminal velocity", size=16)


@fig
def balloon(f):
    y = lambda t: 75 + 10 * t - 5 * t * t; b = lambda t: 75 + 10 * t; close(y(5), 0, "lands"); close(b(5), 125, "balloon"); close(slope(y, 0), slope(b, 0), "same start", 1e-5)
    g = Graph(f, P(0, 0), 330, 220, (0, 5.8), (0, 140)); g.axes("*t* (s)", "*y* (m)"); line(g, (0, 75), (5.4, b(5.4)), color=ORANGE); g.curve(y, 0, 5); ticks(g, (1, 2, 3, 4, 5), (75, 125)); g.hline(125, 0, 5); g.vline(5, 0, 125); f.tex(g.at(2.4, 112), "balloon", color=ORANGE, size=16); f.tex(g.at(2.6, 40), "packet", color=BLUE, size=16); f.dot(g.at(5, 0), color=RED); f.dot(g.at(0, 75), color=RED)


@fig
def bus(f):
    b = lambda t: 32 + t * t / 2; close(b(4), 40, "4 s"); close(b(16), 160, "16 s"); close(b(8), 64, "tangent"); close(slope(b, 8), 8, "touch", 1e-5)
    g = Graph(f, P(0, 0), 360, 240, (0, 19), (0, 190)); g.axes("*t* (s)", "*x* (m)"); g.curve(b, 0, 17.5, color=ORANGE); line(g, (0, 0), (18.4, 184)); line(g, (0, 0), (18.4, 18.4 * 8), color=GREY, dash="6 4", w=2); ticks(g, (4, 8, 12, 16), (32, 64, 160))
    for t in (4, 16): f.dot(g.at(t, 10 * t), color=RED); g.vline(t, 0, 10 * t)
    g.hline(160, 0, 16, w=1.1); g.hline(64, 0, 8, w=1.1); f.dot(g.at(8, 64), color=GREY)
    f.tex(g.at(1.6, 48), "bus", color=ORANGE, size=16); f.tex(add(g.at(18.4, 184), (6, 4)), "10 m s^{−1}", color=BLUE, anchor="start", size=16); f.tex(add(g.at(18.4, 18.4 * 8), (6, -2)), "8 m s^{−1}", color=GREY, anchor="start", size=16)


@fig
def two_stops(f):
    a, b = pl((0, 20), (4, 0), (6, 0)), pl((0, 20), (5, 0), (6, 0)); close(area(b, 0, 5) - area(a, 0, 5), 10, "gap", 1e-3); g = Graph(f, P(0, 0), 340, 190, (0, 5.7), (0, 23)); f.fill([g.at(0, 20), g.at(5, 0), g.at(4, 0)], FILL_ORANGE); g.axes("*t* (s)", "*v* (m s^{−1})"); line(g, (0, 20), (4, 0)); line(g, (0, 20), (5, 0), color=RED); ticks(g, (1, 2, 3, 4, 5), (10, 20))
    f.tex(g.at(1.1, 8), "front car", color=BLUE, size=16); f.tex(g.at(3.5, 11), "rear car", color=RED, size=16); f.tex(add(g.at(4.45, 1.5), (34, 34)), "area 10 m", size=16, anchor="start"); f.seg(add(g.at(4.2, 1.7), (0, 0)), add(g.at(4.45, 1.5), (30, 30)), color=GREY, w=1.2)


def sm(t): return t * t * (3 - 2 * t)
@fig
def four_xt(f):
    A = lambda t: -.75 + 1.35 * math.sin(math.pi / 2 * t / .7) if t < .7 else .6 - .25 * ((t - .7) / .3) ** 2
    B = lambda t: .42 + .18 * math.cos(math.pi * (t - .3) / .8); B2 = lambda t: B(t) + .2
    C_ = lambda t: .1 + .8 * math.exp(-2.2 * t); D = lambda t: .85 * (1 - math.exp(-4 * t))
    for i, (fn, n, yr) in enumerate(((A, "A", (-.85, .75)), (B2, "B", (0, 1)), (C_, "C", (0, 1)), (D, "D", (0, 1)))):
        o = P((i % 2) * 230, -(i // 2) * 180); g = Graph(f, o, 160, 110, (0, 1), yr); g.axes("*t*", "*x*", ext=12); g.curve(fn, 0, 1); f.tex(P(o[0] + 80, o[1] - 26), n, size=16)
    assert any(abs(B2(t / 100) - B2(0)) < .01 for t in range(30, 100)), "B comes back to its start"; assert all(A(t / 100) > A(0) for t in range(1, 101)); close(slope(B2, .3), 0, "peak", 1e-4); assert slope(B2, .97) < -.1, "B still falls at the end"


def vabc(t): return .0006 * (t * t + 6) * -t * (t - 2) * (t - 4) ** 2 * (7 - t) * (8.6 - t) if t < 7 else 9 * math.sin(math.pi * (t - 7) / 1.6)
XA = [0.0]
for _i in range(8600): XA.append(XA[-1] + vabc((_i + .5) / 1000) / 1000)
@fig
def abcde(f):
    off = -XA[5600]; X = lambda t: XA[min(8600, round(t * 1000))] + off; lo, hi = X(7), X(2); assert X(0) > 0 and lo < 0; g = Graph(f, P(0, 0), 400, 210, (0, 9), (lo * 1.1, hi * 1.25)); g.axes("*t*", "*x*"); g.curve(X, 0, 8.6, n=172)
    for t, n, d in ((0, "*A*", (14, 15)), (2, "*B*", (0, 17)), (4, "*C*", (6, 17)), (5.6, "*D*", (16, 14)), (8.6, "*E*", (4, 17))): f.dot(g.at(t, X(t)), color=RED); f.tex(add(g.at(t, X(t)), d), n, color=RED)
    for t in (0, 2, 4, 8.6): close(vabc(t), 0, "v = 0"); close(slope(vabc, 4), 0, "a = 0 at C", 1e-4) if t == 4 else None
    assert abs(vabc(5.6)) > 2 * abs(vabc(8.6))


def bounces(e=.8, T=1.0, n=5):
    """(start time, launch speed in units of g) of each flight after the first half-flight of length T."""
    t, u, out = T, e * T, []
    for _ in range(n): out.append((t, u)); t += 2 * u; u *= e
    return out, t
@fig
def bounce_x(f):
    b, end = bounces(); g = Graph(f, P(0, 0), 400, 130, (0, end + .2), (0, .56)); g.axes("*t*", "*x*"); g.curve(lambda t: .5 - t * t / 2, 0, 1)
    for t0, u in b: g.curve(lambda t: u * (t - t0) - (t - t0) ** 2 / 2, t0, t0 + 2 * u, n=40)


@fig
def bounce_va(f):
    b, end = bounces(); g = Graph(f, P(0, 0), 400, 150, (0, end + .2), (-1.1, 1.1)); g.axes("*t*", "*v*"); line(g, (0, 0), (1, -1)); last = -1
    h = Graph(f, P(0, -200), 400, 130, (0, end + .2), (-.4, 1.6)); h.axes("*t*", "*a*"); h.ytick(-.2, "−*g*"); prev = 0
    for t0, u in b:
        g.f.seg(g.at(t0, last), g.at(t0, u), color=BLUE, dash="4 3", w=1.6); line(g, (t0, u), (t0 + 2 * u, -u)); close(slope(lambda t: u - (t - t0), t0 + .1), -1, "slope -g", 1e-6); last = -u
        line(h, (prev, -.2), (t0 - .03, -.2), (t0, .5 + u), (t0 + .03, -.2), color=RED, w=2.2); prev = t0 + .03
    line(h, (prev, -.2), (end, -.2), color=RED, w=2.2)


@fig
def v_x(f):
    g = Graph(f, P(0, 0), 240, 160, (0, 1.2), (0, 1.2)); g.axes("*x*", "*v*"); line(g, (0, 1), (1, 0)); g.ytick(1, "*v*_0"); g.xtick(1, "*x*_0")


@fig
def a_of_x(f):
    v = lambda x: 1 - x; g = Graph(f, P(0, 0), 240, 170, (0, 1.2), (-1.15, .2)); g.axes("*x*", "*a*"); a = lambda x: v(x) * slope(v, x); line(g, (0, a(0)), (1, a(1))); close(a(.5), -.5, "middle"); g.ytick(-1, "−*v*_0^2/*x*_0"); g.xtick(1, "*x*_0", dy=17)


@fig
def safe_gap(f):
    T = lambda t: 20 - 4 * t; C_ = lambda t: 20 if t < .5 else 20 - 20 / 3 * (t - .5); close(T(1.25), C_(1.25), "equal"); close(area(C_, 0, 1.25) - area(T, 0, 1.25), 1.25, "gap", 1e-3)
    g = Graph(f, P(0, 0), 340, 220, (0, 2.3), (8, 22)); f.fill([g.at(0, 20), g.at(.5, 20), g.at(1.25, 15)], FILL_ORANGE); g.axes("*t* (s)", "*v* (m s^{−1})"); line(g, (0, 20), (2.2, T(2.2))); line(g, (0, 20), (.5, 20), (2.1, C_(2.1)), color=RED); g.vline(.5, 8, 20); g.vline(1.25, 8, 15); ticks(g, (.5, 1.25, 2), (15, 20)); g.ytick(8, "8"); f.tex(g.at(1.75, 14.6), "truck", color=BLUE, size=16); f.tex(g.at(1.52, 9.4), "car", color=RED, size=16); f.tex(g.at(1.1, 19.2), "area 1.25 m", size=16, anchor="start")


@fig
def monkey(f):
    v = lambda t: 2 * t * (3 - t) if t < 3 else -(t - 3) * (6 - t); close(v(1.5), 4.5, "top"); close(v(4.5), -2.25, "low"); close(area(v, 0, 3), 9, "climb", 1e-3); close(area(v, 3, 6), -4.5, "slip", 1e-3)
    g = Graph(f, P(0, 0), 360, 190, (0, 6.4), (-3, 5.2)); g.y0 = 0; g.shade(v, 0, 3); g.shade(v, 3, 6, color=FILL_RED); g.axes("*t* (s)", "*v* (m s^{−1})"); g.curve(v, 0, 6, n=120)
    for t in (1, 2, 4, 5): g.xtick(t, str(t), dy=-17 if t < 3 else 16)
    g.xtick(3, "3", dx=8, dy=16); g.xtick(6, "6", dy=16); ticks(g, (), (4.5, -2.25)); g.hline(4.5, 0, 1.5); g.hline(-2.25, 0, 4.5); f.tex(g.at(1.5, 1.7), "+9 m", color=BLUE, size=16); f.tex(g.at(4.5, -1.1), "−4.5 m", color=RED, size=16)


# ---- exercises
@fig
def ex_two(f):
    A = lambda t: 1.2 * t; B = lambda t: 4.5 * (t - 1.9); tA, tB = 4.6, 3.35; assert tB < tA and B(tB) > A(tA) and B(1.9) == 0; g = Graph(f, P(0, 0), 320, 210, (0, 5.3), (0, 7.4)); g.axes("*t*", "*x*"); line(g, (0, 0), (tA, A(tA))); line(g, (1.9, 0), (tB, B(tB)), color=ORANGE)
    g.ytick(A(tA), "*P*"); g.ytick(B(tB), "*Q*"); g.hline(A(tA), 0, tA, w=1.1); g.hline(B(tB), 0, tB, w=1.1); g.vline(tA, 0, A(tA), w=1.1); g.vline(tB, 0, B(tB), w=1.1); f.tex(P(-14, -12), "*O*"); f.tex(g.at(1.3, 2.4), "*A*", color=BLUE); f.tex(g.at(2.6, 1.5), "*B*", color=ORANGE)


@fig
def ex_office(f):
    g = Graph(f, P(0, 0), 420, 150, (9, 17.6), (0, 3)); g.axes("time", "*x* (km)", x0=9); p = ((9, 0), (9.5, 2.5), (17, 2.5), (17.1, 0)); close(2.5 / .5, 5, "walk"); close(2.5 / .1, 25, "auto", 1e-6); line(g, *p); ticks(g, (), (1, 2)); g.ytick(2.5, "2.5")
    for t, n in ((9, "9 am"), (11, "11 am"), (13, "1 pm"), (15, "3 pm"), (17, "5 pm")): g.xtick(t, n, size=16)
    f.tex(add(g.at(9.5, 2.5), (6, 16)), "9.30", size=16, color=RED); f.tex(add(g.at(17.1, 0), (8, 26)), "5.06", size=16, color=RED, anchor="start")


@fig
def ex_steps(f):
    p = [(0, 0)]
    while p[-1][1] < 13:
        t, x = p[-1]; p.append((t + 5, x + 5)); t, x = p[-1]
        if x < 13: p.append((t + 3, x - 3))
    assert p[-1] == (37, 13), p[-1]; g = Graph(f, P(0, 0), 430, 220, (0, 42), (0, 15)); g.axes("*t* (s)", "*x* (m)"); line(g, *p); g.hline(13); ticks(g, (5, 8, 13, 16, 21, 24, 29, 32, 37), (5, 8, 13)); f.dot(g.at(37, 13), color=RED); f.tex(g.at(12, 14), "pit", color=RED, size=16); g.vline(37, 0, 13)


@fig
def ex_bounce(f):
    t1 = math.sqrt(180 / 9.8); v1 = 9.8 * t1; v2 = .9 * v1; t2 = t1 + v2 / 9.8; t3 = t2 + v2 / 9.8; close(v1, 42, "42", 1e-9); close(t3, 12, "12 s", 1e-9); g = Graph(f, P(0, 0), 400, 200, (0, 13), (0, 48)); g.axes("*t* (s)", "speed (m s^{−1})"); line(g, (0, 0), (t1, v1), (t1, v2), (t2, 0), (t3, v2))
    g.hline(v1, 0, t1, w=1.1); g.hline(v2, 0, t3, w=1.1); g.ytick(v1, "42", dy=5); g.ytick(v2, "37.8", dy=-5); g.xtick(t1, "4.3"); g.xtick(t2, "8.1"); g.xtick(t3, "12"); g.vline(t1, 0, v2, w=1.1); g.vline(t3, 0, v2, w=1.1)


@fig
def ex_impossible(f):
    def mk(i, yl, t, xr, yr): o = P((i % 2) * 250, -(i // 2) * 195); g = Graph(f, o, 170, 120, xr, yr); g.axes("*t*", yl, ext=12); f.tex(P(o[0] + 85, o[1] - 28), t, size=16); return g
    g = mk(0, "*x*", "(a)", (-1.2, 1.2), (-1.1, 1.1)); f.path([g.at(math.cos(a) * math.sqrt(max(0, math.sin(2 * a))) * .75 + .0 * a, math.sin(a) * math.sqrt(max(0, math.sin(2 * a))) * 1.05) for a in [math.pi / 2 * k / 60 for k in range(61)] + [math.pi + math.pi / 2 * k / 60 for k in range(61)]])
    g = mk(1, "*v*", "(b)", (-1.2, 1.2), (-.85, .85)); r = g.h / 1.7 * .6; f.circle(g.at(0, 0), r, color=BLUE, w=2.6)
    g = mk(2, "speed", "(c)", (-1, 1.6), (-1, 1.2)); g.curve(lambda t: .8 * math.cos(math.pi * (t - .75) / .75), -1, 1.5)
    g = mk(3, "path length", "(d)", (0, 1), (0, 1)); line(g, (0, 0), (.32, .7), (.66, 0), (.97, .65))


@fig
def ex_parabola(f):
    g = Graph(f, P(0, 0), 300, 170, (-1, 1.4), (-.1, 1.5)); g.axes("*t*", "*x*"); line(g, (-1, 0), (0, 0)); g.curve(lambda t: t * t, 0, 1.2); f.tex(add(g.at(0, 0), (10, -14)), "0", size=16)


@fig
def ex_stories(f):
    g = Graph(f, P(0, 0), 330, 110, (-3, 4), (-.6, 1.1)); g.axes("*t*", "*x*"); s1, s2 = 1 / .8, 1 / 1.2; assert s1 > s2; line(g, (-3, 0), (-.8, 0), (0, 1), (1.2 * 1.35, -.35), (3.6, -.35)); f.tex(P(165, -22), "(a)", size=16)
    h = Graph(f, P(0, -190), 330, 130, (-.6, 6), (-1.1, 1.1)); h.axes("*t*", "*v*"); t, u = -.45, .95
    for k in range(6): line(h, (t, u), (t + 2 * u, -u)); t += 2 * u; u *= .62
    f.tex(P(165, -212), "(b)", size=16)
    k = Graph(f, P(0, -370), 330, 110, (-.4, 3), (-.15, 1.1)); k.axes("*t*", "*a*"); k.curve(lambda t: math.exp(-((t - 1.2) / .13) ** 2), -.4, 2.9, n=200, color=RED); f.tex(P(165, -392), "(c)", size=16)


@fig
def ex_wave(f):
    x = lambda t: -math.sin(math.pi * t); d = lambda t: slope(x, t); dd = lambda t: slope(d, t, 1e-3); sg = lambda u: 1 if u > 0 else -1
    assert [(sg(x(t)), sg(d(t)), sg(dd(t))) for t in (.3, 1.2, -1.2)] == [(-1, -1, 1), (1, 1, -1), (-1, 1, 1)]
    g = Graph(f, P(0, 0), 430, 130, (-2.3, 4.3), (-1.25, 1.25)); g.axes("*t* (s)", "*x*"); g.curve(x, -2.25, 4.2, n=200)
    for t in (-2, -1, 1, 2, 3, 4): g.xtick(t, str(t).replace("-", "−"), dx=-9 if t % 2 else 9, halo=True)
    f.tex(add(g.at(0, 0), (-11, -16)), "0", size=16)


@fig
def ex_intervals(f):
    x = lambda t: .3 + .5 * (t / 1.3) ** 1.6 if t < 1.3 else .8 + (.5 * 1.6 / 1.3) * ((t - 1.3) - (t - 1.3) ** 2 / .8) if t < 1.7 else .8 + .5 * 1.6 / 1.3 * .2 - 1.9 * sm((t - 1.7) / 1.3) if t < 3 else x(2.9999) + .45 * ((t - 3) / .5) ** 2
    g = Graph(f, P(0, 0), 350, 220, (0, 3.9), (-1.15, 1.25)); g.y0 = 0; iv = ((.7, .95), (1.45, 1.7), (2.25, 2.5)); r = [abs(x(b) - x(a)) for a, b in iv]; assert r[2] > r[0] > r[1], r; assert x(.95) > x(.7) and x(1.7) > x(1.45) and x(2.5) < x(2.25)
    for a, b in iv: g.shade(x, a, b, color=FILL_GREY)
    g.axes("*t*", "*x*"); g.curve(x, 0, 3.45, n=140)
    for k, (a, b) in enumerate(iv):
        for q in (a, b): g.f.seg(g.at(q, 0), g.at(q, x(q)), color=GREY, dash="3 3", w=1.3)
        f.tex(add(g.at((a + b) / 2, 0), (0, -17 if k < 2 else 17)), str(k + 1), color=RED)


@fig
def ex_speed(f):
    pts = ((0, .22), (1.7, .8), (2.5, .33), (3.6, 1.0), (4.0, .8))
    def v(t):
        for (a, u), (b, w) in zip(pts, pts[1:]):
            if t <= b: return u + (w - u) * sm((t - a) / (b - a)) if b < 4 else u + (w - u) * ((t - a) / (b - a)) ** 2
    iv = ((.65, .9), (2.0, 2.25), (3.3, 3.55)); ac = [(v(b) - v(a)) / (b - a) for a, b in iv]; assert abs(ac[1]) > max(abs(ac[0]), abs(ac[2])) and ac[0] > 0 > ac[1] and ac[2] > 0, ac
    av = [area(v, a, b) for a, b in iv]; assert av[2] == max(av); g = Graph(f, P(0, 0), 370, 200, (0, 4.3), (0, 1.15)); g.y0 = 0
    for a, b in iv: g.shade(v, a, b, color=FILL_GREY)
    g.axes("*t*", "speed"); g.curve(v, 0, 3.95, n=160)
    for k, (a, b) in enumerate(iv):
        for q in (a, b): g.f.seg(g.at(q, 0), g.at(q, v(q)), color=GREY, dash="3 3", w=1.3)
        f.tex(add(g.at((a + b) / 2, 0), (0, -17)), str(k + 1), color=RED)
    for t, n, d in ((0, "*A*", (14, 15)), (1.7, "*B*", (0, 16)), (2.5, "*C*", (0, -16)), (3.6, "*D*", (4, 16))): close(slope(v, t) if t else 0, 0, n, 1e-3); f.dot(g.at(t, v(t)), color=BLUE); f.tex(add(g.at(t, v(t)), d), n, color=BLUE)


# ---- tests
@fig
def test_xt(f):
    g = Graph(f, P(0, 0), 340, 160, (0, 8.6), (0, 14)); g.axes("*t* (s)", "*x* (m)"); line(g, (0, 0), (3, 12), (5, 12), (8, 0)); ticks(g, range(1, 9), (4, 8, 12)); g.hline(12, 0, 3, w=1.1); g.vline(3, 0, 12, w=1.1); g.vline(5, 0, 12, w=1.1)


@fig
def test_vt(f):
    v = pl((0, 4), (4, 12), (10, 0)); close(area(v, 0, 10), 68, "68", 1e-3); g = Graph(f, P(0, 0), 340, 170, (0, 10.8), (0, 14)); g.axes("*t* (s)", "*v* (m s^{−1})"); line(g, (0, 4), (4, 12), (10, 0)); ticks(g, (2, 4, 6, 8, 10), (4, 8, 12)); g.hline(12, 0, 4, w=1.1); g.vline(4, 0, 12, w=1.1)


@fig
def test_at(f):
    g = Graph(f, P(0, 0), 340, 150, (0, 10.8), (-3, 4)); g.axes("*t* (s)", "*a* (m s^{−2})"); line(g, (0, 3), (4, 3), color=RED); line(g, (4, -2), (10, -2), color=RED); g.f.seg(g.at(4, 3), g.at(4, -2), color=GREY, dash="4 4"); g.f.seg(g.at(10, 0), g.at(10, -2), color=GREY, dash="4 4"); g.hline(-2, 0, 4, w=1.1)
    for t in (2, 4, 6, 8, 10): g.xtick(t, str(t), dy=-16 if t < 4 else 16, dx=9 if t == 4 else 0)
    ticks(g, (), (3, -2))


@fig
def test_ax(f):
    close(area(lambda x: 6 - 1.5 * x, 0, 4), 12, "12", 1e-4); g = Graph(f, P(0, 0), 260, 160, (0, 4.6), (0, 7)); g.axes("*x* (m)", "*a* (m s^{−2})"); line(g, (0, 6), (4, 0), color=RED); ticks(g, (1, 2, 3, 4), (2, 4, 6))


@fig
def test_v2(f):
    g = Graph(f, P(0, 0), 280, 160, (0, 13.5), (0, 42)); g.axes("*x* (m)", "*v*^2 (m^2 s^{−2})"); line(g, (0, 36), (12, 0)); ticks(g, (4, 8, 12), (12, 24, 36))


@fig
def test_meet(f):
    p = lambda t: 8 * t; q = lambda t: t * t + 12; close(p(2), q(2), "2"); close(p(6), q(6), "6"); g = Graph(f, P(0, 0), 320, 210, (0, 7.6), (0, 66)); g.axes("*t*", "*x*"); line(g, (0, 0), (7.4, p(7.4))); g.curve(q, 0, 7.2, color=ORANGE); g.ytick(12, "*c*")
    for t in (2, 6): f.dot(g.at(t, p(t)), color=RED)
    f.tex(add(g.at(7.4, p(7.4)), (10, -4)), "*P*", color=BLUE, anchor="start"); f.tex(add(g.at(7.2, q(7.2)), (6, 12)), "*Q*", color=ORANGE, anchor="start")


@fig
def test_vx(f):                                                        # not used since the review: delete this function and its SVG together
    g = Graph(f, P(0, 0), 270, 170, (0, 7), (0, 9.5)); g.axes("*x* (m)", "*v* (m s^{−1})"); line(g, (0, 2), (6, 8)); ticks(g, (2, 4, 6), (2, 4, 6, 8)); g.vline(6, 0, 8, w=1.1); g.hline(8, 0, 6, w=1.1)


@fig
def test_invv(f):
    w = lambda x: .2 + .05 * x; close(area(w, 0, 2), .5, "0.5 s", 1e-3); close(w(6), .5, "end"); g = Graph(f, P(0, 0), 270, 170, (0, 7), (0, .6)); g.axes("*x* (m)", "1/*v* (s m^{−1})"); line(g, (0, .2), (6, .5)); ticks(g, (2, 4, 6), (.1, .2, .3, .4, .5)); g.vline(6, 0, .5, w=1.1); g.hline(.5, 0, 6, w=1.1)


@fig
def test_chase(f):
    po = pl((0, 0), (2, 0), (10, 40), (28, 40)); close(area(po, 0, 24), 720, "meet", 2e-2); g = Graph(f, P(0, 0), 380, 180, (0, 28), (0, 46)); g.axes("*t* (s)", "*v* (m s^{−1})"); line(g, (0, 30), (28, 30), color=ORANGE); line(g, (0, 0), (2, 0), (10, 40), (28, 40)); ticks(g, (2, 10, 20), (10, 20, 30, 40)); g.hline(40, 0, 10, w=1.1); g.vline(10, 0, 40, w=1.1); f.tex(g.at(22, 26), "car", color=ORANGE, size=16); f.tex(g.at(21, 43.5), "motorcycle", color=BLUE, size=16)


if __name__ == "__main__":
    for fn in FIGS:
        f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(len(FIGS), "figures")
