"""Figures for class 11 physics Ch 14, Waves. Every wave is plotted from its formula, sums are added point by point, wavefronts are drawn from the
place where the source really was, and marked lengths, nodes and speeds are asserted."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/14")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
WATER, WALL, WOOD = "#bbdefb", "#d7ccc8", "#ffe0b2"
pi, cos, sin, sqrt, exp = math.pi, math.cos, math.sin, math.sqrt, math.exp
def rect(f, x, y, w, h, fill=WATER): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def T16(f, p, s, **kw): f.tex(p, s, **{"size": 16, **kw})
def line(f, fn, x0, x1, y0=0, color=BLUE, n=160, **kw):
    """Curve y0 + fn(x) for x0 <= x <= x1, in picture units."""
    f.path([P(x0 + (x1 - x0) * i / n, y0 + fn(x0 + (x1 - x0) * i / n)) for i in range(n + 1)], color=color, **kw)
def bump(c, h=26, w=20): return lambda x: h * exp(-((x - c) / w) ** 2)
def dash(f, x, y0, y1, color=GREY): f.seg(P(x, y0), P(x, y1), color=color, dash="4 4", w=1.4)
def axis(f, x0, x1, y, s="*x*"): f.arrow(P(x0, y), P(x1, y), w=1.4, head=8, color=GREY); T16(f, P(x1 + 6, y), s, anchor="start")
def pipe(f, x, y, L, h=44, left=False, right=False):
    """Pipe with its axis at height y; left/right True = closed end."""
    f.seg(P(x, y + h / 2), P(x + L, y + h / 2), w=2.6); f.seg(P(x, y - h / 2), P(x + L, y - h / 2), w=2.6)
    if left: f.seg(P(x, y - h / 2), P(x, y + h / 2), w=5)
    if right: f.seg(P(x + L, y - h / 2), P(x + L, y + h / 2), w=5)
def env(f, fn, x0, x1, y, h, color=BLUE):
    line(f, lambda x: h * fn(x), x0, x1, y, color=color, w=2.4); line(f, lambda x: -h * fn(x), x0, x1, y, color=color, w=2, dash="6 5")
def speaker(f, x, y, d=1): rect(f, x - 5, y - 7, 10, 14, FILL_GREY); f.poly([P(x + 5 * d, y - 7), P(x + 17 * d, y - 17), P(x + 17 * d, y + 17), P(x + 5 * d, y + 7)], fill=FILL_GREY)
def person(f, x, y, color=GREEN): f.ball(P(x, y), 8, fill=FILL_GREEN, color=color)


@fig
def spring_chain(f):
    n, gap = 9, 54
    for k, (c, s) in enumerate(((None, "at rest"), (0.8, "a moment later"), (4.8, "later still"))):
        y = -56 * k; xs = [gap * i + (13 * exp(-((i - c) / .75) ** 2) if c is not None else 0) for i in range(n)]
        for a, b in zip(xs, xs[1:]): f.spring(P(a, y), P(b, y), coils=5, amp=7, lead=8)
        for i, x in enumerate(xs): f.ball(P(x, y), 7, fill=FILL_RED if c is not None and abs(i - c) < 1.1 else FILL_ORANGE)
        T16(f, P(gap * (n - 1) + 24, y), s, anchor="start")


@fig
def pulse(f):
    m = 230
    for k, c in enumerate((90, 160, 230, 300)):
        y = -66 * k; b = bump(c); line(f, b, 0, 440, y, w=3); f.dot(P(m, y + b(m)), color=RED); dash(f, m, y - 14, y + 34)
        f.open_arrow(P(c + 30, y + 24), P(c + 66, y + 24)); T16(f, P(-34, y), "*t*_%d" % (k + 1))
    T16(f, P(m, 48), "marked point", color=RED)


@fig
def long_trans(f):
    lam = 130; k = 2 * pi / lam
    T16(f, P(0, 62), "transverse", anchor="start", bold=True); T16(f, P(0, -52), "longitudinal", anchor="start", bold=True)
    for i in range(33):
        x = 13 * i; f.ball(P(x, 24 * sin(k * x)), 3.6, fill=BLUE, color=BLUE); f.ball(P(x + 11 * sin(k * x), -96), 3.6, fill=BLUE, color=BLUE)
        for dy in (-12, 12): f.ball(P(x + 11 * sin(k * x), -96 + dy), 3.6, fill=BLUE, color=BLUE)
    f.arrow(P(97.5, 30), P(97.5, 52), color=RED, w=2.2); f.arrow(P(97.5, 30), P(97.5, 6), color=RED, w=2.2); T16(f, P(108, 48), "point moves up and down", color=RED, anchor="start")
    for j in (0, 1, 2):
        c = lam / 2 + lam * j; T16(f, P(c, -130), "C"); r = lam * j
        if j: T16(f, P(r, -130), "R")
        assert cos(k * c) < -.99      # displacement slopes down steepest here: squeezed
    f.arrow(P(300, -152), P(276, -152), color=RED, w=2.2); f.arrow(P(300, -152), P(324, -152), color=RED, w=2.2); T16(f, P(334, -152), "layer moves to and fro", color=RED, anchor="start")
    f.open_arrow(P(350, 62), P(420, 62)); T16(f, P(300, 62), "wave", color=GREEN)


@fig
def snapshots(f):
    lam, W, a = 150, 330, 24; k = 2 * pi / lam
    for j in range(5):
        y = -78 * j; ph = pi / 2 * j; axis(f, 0, W + 14, y); line(f, lambda x: a * sin(k * x - ph), 0, W, y); c = (pi / 2 + ph) / k; close(sin(k * c - ph), 1, "crest")
        f.cross(P(c, y + a)); f.dot(P(0, y + a * sin(-ph)), color=INK); T16(f, P(-52, y), "*t* = " + ("0", "*T*/4", "*T*/2", "3*T*/4", "*T*")[j])
        if j == 0: x0 = c; dash(f, c, -78 * 4 - 10, y + a)
    f.dim(P(x0, -78 * 4 + a + 14), P(c, -78 * 4 + a + 14), "*λ*", off=13); close(c - x0, lam, "one wavelength in one period")


@fig
def two_graphs(f):
    for i, (xl, s, L) in enumerate((("*x*", "a photo: one moment, all places", "*λ*"), ("*t*", "a film of one point: all times", "*T*"))):
        g = Graph(f, P(0, -190 * i), 380, 110, (0, 2.4), (-1.2, 1.2)); g.axes(xl, "*y*"); g.curve((lambda u: sin(2 * pi * u)) if i == 0 else (lambda u: -sin(2 * pi * u)), 0, 2.4)
        m = .25 if i == 0 else .75; f.dim(g.at(m, 1.12), g.at(m + 1, 1.12), L, off=13); T16(f, add(g.at(1.2, -1.2), (0, -14)), s, bold=True)
        f.seg(g.at(m, 1), g.at(m, 1.2), color=GREY, w=1.3); f.seg(g.at(m + 1, 1), g.at(m + 1, 1.2), color=GREY, w=1.3)
        z = 1.25 if i == 0 else 1.75; f.arrow(g.at(z + .5, 0), g.at(z + .5, -1), color=RED, w=2, head=8); T16(f, add(g.at(z + .5, -.5), (13, 0)), "*a*", color=RED)


@fig
def crest_move(f):
    lam = 180; k = 2 * pi / lam; d = 26; a = 34; axis(f, -10, 400, 0); line(f, lambda x: a * sin(k * x), 0, 380, w=2.8); line(f, lambda x: a * sin(k * (x - d)), 0, 380, color=RED, w=2.2, dash="7 5")
    for c, col in ((lam / 4, BLUE), (lam / 4 + d, RED)): f.dot(P(c, a), color=col); dash(f, c, a, a + 22, col)
    f.arrow(P(lam / 4, a + 18), P(lam / 4 + d, a + 18), w=1.8, head=7); T16(f, P(lam / 4 + d / 2, a + 34), "Δ*x*"); T16(f, P(250, 58), "blue: *t*", color=BLUE, anchor="start"); T16(f, P(320, 58), "red: *t* + Δ*t*", color=RED, anchor="start")


@fig
def particle_v(f):
    lam = 200; k = 2 * pi / lam; a = 40; axis(f, -10, 440, 0); y = lambda x: a * sin(k * x); line(f, y, 0, 420, w=2.8); line(f, lambda x: y(x - 16), 0, 420, color=GREY, w=1.8, dash="5 5")
    for x in range(0, 401, 25):
        v = -a * k * cos(k * x) * 32; now = y(x); assert (y(x - 1) - now) * v >= -1e-6
        if abs(v) > 3: f.arrow(P(x, now), P(x, now + v), color=RED, w=2.2, head=8)
        f.dot(P(x, now), color=INK)
    f.open_arrow(P(330, 74), P(400, 74)); T16(f, P(296, 74), "wave", color=GREEN); T16(f, P(150, 74), "red: velocity of the points", color=RED)


@fig
def pulse_frame(f):
    R, th = 150, 30; O = P(0, 0); pts = [along(O, 90 + q, R) for q in range(-th, th + 1)]; f.path(pts, color=INK, w=4)
    A, B = along(O, 90 + th, R), along(O, 90 - th, R); L = 95
    f.arrow(A, along(A, 180 + th, L), color=RED); f.arrow(B, along(B, -th, L), color=RED); T16(f, along(A, 180 + th, L + 14), "*F*", color=RED); T16(f, along(B, -th, L + 14), "*F*", color=RED)
    close(2 * sin(d2r(th)) * L, abs(L * sin(d2r(180 + th)) + L * sin(d2r(-th))), "net pull")
    f.seg(O, A, color=GREY, dash="5 4", w=1.5); f.seg(O, B, color=GREY, dash="5 4", w=1.5); f.seg(O, P(0, R), color=GREY, dash="5 4", w=1.5); f.dot(O); T16(f, P(0, -16), "centre of the small arc")
    f.angle(O, 90, 90 + th, "", expect=th, r=40); f.angle(O, 90 - th, 90, "", expect=th, r=40); T16(f, P(-15, 54), "*θ*"); T16(f, P(15, 54), "*θ*"); T16(f, along(P(0, 0), 60, 82), "   *R*", anchor="start")
    f.open_arrow(P(35, R + 24), P(-35, R + 24)); T16(f, P(0, R + 42), "string runs through with speed *v*", color=GREEN)
    f.arrow(P(0, R - 6), P(0, R - 6 - 2 * sin(d2r(th)) * 40), color=PURPLE); T16(f, P(10, R - 34), "2*F* sin *θ*", color=PURPLE, anchor="start")


@fig
def piston_front(f):
    L = 420; h = 60; vt, ut = 270, 45
    for k in range(2):
        y = -120 * k; pipe(f, 0, y, L, h); x0 = 0 if k == 0 else ut
        n = 28; dx = vt / 20
        for i in range(20): x = (i + .5) * dx; x = x if k == 0 else ut + x * (vt - ut) / vt; f.seg(P(x, y - h / 2 + 3), P(x, y + h / 2 - 3), color=BLUE, w=1.8)
        x = vt + dx / 2
        while x < L - 4: f.seg(P(x, y - h / 2 + 3), P(x, y + h / 2 - 3), color=BLUE, w=1.8); x += dx
        rect(f, x0 - 10, y - h / 2 + 2, 10, h - 4, FILL_ORANGE); f.seg(P(-60, y), P(x0 - 10, y), w=4); T16(f, P(L + 14, y), "start" if k == 0 else "after *t*", anchor="start")
    f.dim(P(0, -168), P(vt, -168), "*vt*", off=-14); f.dim(P(0, -196), P(ut, -196), "*ut*", off=-14); dash(f, vt, -90, -172); dash(f, ut, -150, -200)
    dash(f, 0, -150, -200)


@fig
def cross_pulses(f):
    for j in range(5):
        y = -70 * j; c1, c2 = 70 + 65 * j, 330 - 65 * j; a, b = bump(c1, 28, 22), bump(c2, -28, 22); line(f, lambda x: a(x) + b(x), 0, 400, y, w=3)
        if j == 2:
            close(c1, c2, "they meet"); line(f, a, 0, 400, y, color=GREY, w=1.6, dash="4 4"); line(f, b, 0, 400, y, color=GREY, w=1.6, dash="4 4"); assert max(abs(a(x) + b(x)) for x in range(400)) < 1e-9
        else: f.open_arrow(P(c1 + 26, y + 20), P(c1 + 54, y + 20)); f.open_arrow(P(c2 - 26, y - 20), P(c2 - 54, y - 20))
        T16(f, P(-40, y), "*t* = %d s" % j)


@fig
def interfere(f):
    lam = 130; k = 2 * pi / lam; a = 22
    for j, (ph, s) in enumerate(((0, "*φ* = 0: 2*a*"), (2 * pi / 3, "*φ* = 120°: *a*"), (pi, "*φ* = 180°: 0"))):
        y = -120 * j; y1 = lambda x: a * sin(k * x); y2 = lambda x: a * sin(k * x + ph); t = lambda x: y1(x) + y2(x); axis(f, 0, 330, y)
        line(f, t, 0, 312, y, color=RED, w=3.2); line(f, y1, 0, 312, y, color=BLUE, w=1.8, dash="6 4"); line(f, y2, 0, 312, y, color=GREEN, w=1.8, dash="2 4")
        close(max(abs(t(i / 10)) for i in range(3000)), 2 * a * abs(cos(ph / 2)), "amplitude", .01); T16(f, P(364, y), s, anchor="start")


@fig
def reflect_fixed(f):
    X = 300
    for j, d in enumerate((-110, -34, 0, 34, 110)):
        y = -72 * j; inc = bump(X + d, 28, 30); ref = bump(X - d, -28, 30); f.ground(P(X, y + 32), P(X, y - 32), side=1)
        s = lambda x: inc(x) + ref(x); line(f, s, 0, X, y, w=3); close(s(X), 0, "the end stays at rest")
        if abs(d) < 100: line(f, inc, 180, X + 70, y, color=GREY, w=1.5, dash="4 4"); line(f, ref, 180, X + 70, y, color=ORANGE, w=1.5, dash="4 4")
    f.open_arrow(P(140, 30), P(180, 30)); f.open_arrow(P(180, -72 * 4 - 30), P(140, -72 * 4 - 30)); T16(f, P(382, -144), "grey: incoming", color=GREY, anchor="start"); T16(f, P(382, -168), "orange: reflected", color=ORANGE, anchor="start")


@fig
def reflect_free(f):
    X = 300
    for j, d in enumerate((-110, -34, 0, 34, 110)):
        y = -88 * j; inc = bump(X + d, 26, 30); ref = bump(X - d, 26, 30); s = lambda x: inc(x) + ref(x); f.seg(P(X, y - 14), P(X, y + 62), color=GREY, w=5); line(f, s, 0, X, y, w=3)
        f.ball(P(X, y + s(X)), 7, fill="#ffffff")
        if d == 0: close(s(X), 52, "twice the height"); dash(f, X + 34, y, y + 52); f.dim(P(X + 34, y), P(X + 34, y + 52), "2*h*", off=-18); f.seg(P(X, y), P(X + 40, y), color=GREY, w=1.2, dash="3 3")
    f.open_arrow(P(140, 28), P(180, 28)); f.open_arrow(P(180, -88 * 4 + 28), P(140, -88 * 4 + 28)); T16(f, P(X + 22, 30), "light ring on a smooth rod", anchor="start")


@fig
def standing(f):
    lam = 160; k = 2 * pi / lam; a = 17
    for j in range(5):
        y = -88 * j; w = 2 * pi * j / 8; r = lambda x: a * sin(k * x - w); l = lambda x: a * sin(k * x + w); s = lambda x: r(x) + l(x); axis(f, 0, 340, y)
        line(f, r, 0, 320, y, color=BLUE, w=1.8, dash="6 4"); line(f, l, 0, 320, y, color=GREEN, w=1.8, dash="2 4"); line(f, s, 0, 320, y, color=RED, w=3)
        for n in range(5): close(s(n * lam / 2), 0, "node", 1e-9); f.dot(P(n * lam / 2, y), color=INK)
        close(s(lam / 4), 2 * a * cos(w), "antinode"); T16(f, P(-54, y), "*t* = " + ("0", "*T*/8", "*T*/4", "3*T*/8", "*T*/2")[j])
    T16(f, P(80, 52), "N"); T16(f, P(160, 52), "N"); T16(f, P(120, 52), "A"); T16(f, P(40, 52), "A"); T16(f, P(0, 52), "N"); f.dim(P(160, 44), P(240, 44), "*λ*/2", off=14)


@fig
def string_modes(f):
    L = 190
    for n in range(1, 7):
        x0 = 270 * ((n - 1) % 2); y = -92 * ((n - 1) // 2); env(f, lambda x: sin(n * pi * (x - x0) / L), x0, x0 + L, y, 22)
        for x, s in ((x0, 1), (x0 + L, -1)): f.ground(P(x, y + 24), P(x, y - 24), side=-s) if s > 0 else f.ground(P(x, y - 24), P(x, y + 24), side=-1)
        for i in range(n + 1): f.dot(P(x0 + i * L / n, y))
        T16(f, P(x0 + L / 2, y - 40), "*n* = %d, " % n + ("*ν*_1" if n == 1 else "%d*ν*_1" % n))


@fig
def closed_modes(f):
    L = 200
    for j in range(6):
        n = 2 * j + 1; x0 = 280 * (j % 2); y = -92 * (j // 2); pipe(f, x0, y, L, 48, left=True); fn = lambda x: sin(n * pi * (x - x0) / 2 / L); env(f, fn, x0, x0 + L, y, 20); close(abs(fn(x0 + L)), 1, "antinode at the open end")
        T16(f, P(x0 + L / 2, y - 40), ("" if n == 1 else str(n)) + "*ν*_1: " + str(n) + " quarter wave" + ("s" if j else ""))


@fig
def open_modes(f):
    L = 200
    for n in range(1, 5):
        x0 = 280 * ((n - 1) % 2); y = -92 * ((n - 1) // 2); pipe(f, x0, y, L, 48); fn = lambda x: cos(n * pi * (x - x0) / L); env(f, fn, x0, x0 + L, y, 20); close(abs(fn(x0 + L)), 1, "antinode at both ends"); close(abs(fn(x0)), 1, "antinode")
        T16(f, P(x0 + L / 2, y - 40), ("" if n == 1 else str(n)) + "*ν*_1: " + str(n) + " half wave" + ("s" if n > 1 else ""))


@fig
def pressure(f):
    L = 330; n = 3
    for j, (fn, s, c) in enumerate(((lambda x: sin(n * pi * x / 2 / L), "displacement", BLUE), (lambda x: -cos(n * pi * x / 2 / L), "extra pressure", RED))):
        y = -84 * j; pipe(f, 0, y, L, 52, left=True); env(f, fn, 0, L, y, 21, c); T16(f, P(L + 14, y), s, color=c, anchor="start")
        if j:      # p = -B ds/dx: opposite in sign to the slope of s
            for x in (0, L / 6, L / 2, .9 * L): assert abs(fn(x) + (sin(n * pi * (x + .01) / 2 / L) - sin(n * pi * (x - .01) / 2 / L)) / .02 * 2 * L / n / pi) < 1e-6
        for i in range(4):
            x = i * L / 3; v = abs(fn(x)); assert v < 1e-9 or abs(v - 1) < 1e-9; T16(f, P(x + (10 if i == 0 else 0), y + 40), "N" if v < .5 else "A", color=c)


@fig
def beats(f):
    a = lambda t: cos(2 * pi * 11 * t); b = lambda t: cos(2 * pi * 9 * t); s = lambda t: a(t) + b(t)
    for j, (fn, l, h, c) in enumerate(((a, "11 Hz", 1.15, BLUE), (b, "9 Hz", 1.15, GREEN), (s, "sum", 2.2, RED))):
        g = Graph(f, P(0, (-80, -165, -310)[j]), 460, 56 if j < 2 else 110, (0, 1.05), (-h, h)); g.axes("*t*", ""); g.curve(fn, 0, 1.05, n=700, color=c, w=2); T16(f, add(g.at(1.05, 0), (24, 20)), l, color=c, anchor="start")
    g.curve(lambda t: 2 * cos(2 * pi * t), 0, 1.05, color=GREY, w=1.5, dash="5 4"); g.curve(lambda t: -2 * cos(2 * pi * t), 0, 1.05, color=GREY, w=1.5, dash="5 4")
    for t in (0, .5, 1): close(abs(s(t)), 2, "loud", 1e-9)
    close(s(.25), 0, "silent", 1e-9)
    f.dim(add(g.at(0, -2.2), (0, -12)), add(g.at(.5, -2.2), (0, -12)), "0.5 s", off=-14); f.dim(add(g.at(.5, -2.2), (0, -12)), add(g.at(1, -2.2), (0, -12)), "0.5 s", off=-14)


# ---------------------------------------------------------------- practice
@fig
def train_graphs(f):
    for j in range(4):
        g = Graph(f, P(270 * (j % 2), -190 * (j // 2)), 190, 120, (0, 10), (0, 10)); g.axes("*t*", "*ν*′")
        if j == 0: g.curve(lambda t: 6 - .06 * (t - 5) ** 2, 0.5, 9.5)
        if j == 1: f.path([g.at(.5, 1), g.at(5, 8), g.at(9.5, 2)], color=BLUE)
        if j == 2: f.path([g.at(0, 7.5), g.at(5, 7.5)], color=BLUE); f.path([g.at(5, 3), g.at(10, 3)], color=BLUE); g.vline(5, 3, 7.5)
        if j == 3: g.curve(lambda t: 3 + 5 * exp(-abs(t - 5) / 2.2), 0.5, 9.5)
        T16(f, P(270 * (j % 2) + 95, -190 * (j // 2) - 24), "PQRS"[j], bold=True)


@fig
def pattern_t(f):
    lam = 100; k = 2 * pi / lam
    for j in range(5):
        y = -66 * j; axis(f, 0, 285, y); c = cos(pi / 2 * j); line(f, lambda x: 20 * c * sin(k * x), 0, 265, y, w=2.8); T16(f, P(-48, y), "*t* = " + ("0", "*T*/4", "*T*/2", "3*T*/4", "*T*")[j])
    for x, s in ((50, "10"), (100, "20"), (150, "30"), (200, "40"), (250, "50")): dash(f, x, 14, -66 * 4 - 22); T16(f, P(x, -66 * 4 - 34), s, size=15)
    T16(f, P(290, -66 * 4 - 34), "*x* in cm", size=15, anchor="start")


@fig
def two_instants(f):
    lam = 170; k = 2 * pi / lam; axis(f, 0, 375, 0); line(f, lambda x: 26 * sin(k * x), 0, 2 * lam, w=3); axis(f, 0, 375, -80); f.seg(P(0, -80), P(2 * lam, -80), color=BLUE, w=3); T16(f, P(-40, 0), "*t* = 0"); T16(f, P(-40, -80), "*t* = ?")
    for i, s in enumerate("ABCDE"): x = i * lam / 2; f.dot(P(x, 0)); close(sin(k * x), 0, "node", 1e-9); T16(f, P(x + 7, -14 if i % 2 == 0 else 15), s)
    for x, s in ((lam / 4, "A′"), (lam * 5 / 4, "C′")): f.dot(P(x, 26), color=RED); T16(f, P(x, 42), s, color=RED)


@fig
def res_tube(f):
    rect(f, 0, 0, 46, 130, WATER); f.seg(P(0, 0), P(0, 220), w=3); f.seg(P(46, 0), P(46, 220), w=3); f.seg(P(0, 0), P(46, 0), w=3); f.dim(P(68, 220), P(68, 130), "17 cm", off=34); f.seg(P(46, 220), P(76, 220), color=GREY, w=1.3); f.seg(P(46, 130), P(76, 130), color=GREY, w=1.3)
    f.path([P(23 + 17 * sin(pi / 2 * i / 30), 130 + 90 * i / 30) for i in range(31)], color=BLUE, w=2.2); f.path([P(23 - 17 * sin(pi / 2 * i / 30), 130 + 90 * i / 30) for i in range(31)], color=BLUE, w=2.2, dash="5 4")
    for dy in (0, 14): f.seg(P(-14, 240 + dy), P(40, 240 + dy), w=4)
    f.seg(P(-14, 240), P(-14, 254), w=4); f.seg(P(-14, 247), P(-44, 247), w=4); T16(f, P(-52, 247), "fork, 512 Hz", anchor="end"); T16(f, P(-14, 60), "water", anchor="end")


@fig
def earth_core(f):
    s = 130 / 6400; O = P(0, 0); rs = (6400, 3500, 1000)
    for r, c in zip(rs, (FILL_ORANGE, WATER, FILL_ORANGE)): f.ball(O, r * s, fill=c)
    f.arrow(P(-130, 0), P(130, 0), color=RED); T16(f, P(-138, 0), "quake", anchor="end"); T16(f, P(138, 0), "station", anchor="start"); T16(f, P(0, 100), "solid"); T16(f, P(0, 46), "molten"); f.seg(along(O, 225, 1000 * s), P(-146, -76), color=GREY, w=1.3); T16(f, P(-152, -76), "solid core", anchor="end")
    for r, l, q, y in ((1000, "1000 km", -20, -58), (3500, "3500 km", -45, -84), (6400, "6400 km", -62, -110)): f.seg(along(O, q, r * s), P(150, y), color=GREY, w=1.3); T16(f, P(156, y), l, anchor="start")


# ---------------------------------------------------------------- going further
@fig
def pressure_wave(f):
    lam = 170; k = 2 * pi / lam
    for j, (fn, s, c) in enumerate(((sin, "displacement *s*", BLUE), (lambda u: -cos(u), "extra pressure *p*", RED))):
        y = -86 * j; axis(f, 0, 380, y); line(f, lambda x: 26 * fn(k * x), 0, 360, y, color=c, w=2.8); T16(f, P(402, y + 12), s, color=c, anchor="start")
    for x, t in ((lam / 2, "C"), (lam, "R"), (1.5 * lam, "C"), (2 * lam, "R")): dash(f, x, 30, -118); T16(f, P(x, -130), t)
    assert -cos(k * lam / 2) > .99


@fig
def junction(f):
    r, t = (1 - 2) / (1 + 2), 2 / (1 + 2); close(1 + r, t, "no jump at the joint")      # v2 = v1/2, so mu2 = 4 mu1
    for j in range(2):
        y = -110 * j; X = 230
        if j == 0: b = bump(110, 36, 26); line(f, b, 0, X, y, w=2.4); f.seg(P(X, y), P(430, y), color=BLUE, w=5.5); f.open_arrow(P(140, y + 32), P(186, y + 32)); T16(f, P(110, 50), "*a*_i")
        else:
            a, b = bump(110, 36 * r, 26), bump(X + 60, 36 * t, 13); line(f, a, 0, X, y, w=2.4); line(f, b, X, 430, y, w=5.5); f.open_arrow(P(80, y - 24), P(34, y - 24)); f.open_arrow(P(X + 84, y + 24), P(X + 112, y + 24)); T16(f, P(110, y - 28), "*a*_r"); T16(f, P(X + 60, y + 42), "*a*_t")
        f.dot(P(X, y), color=RED); T16(f, P(-14, y), "before" if j == 0 else "after", anchor="end")
    T16(f, P(110, -20), "light, fast"); T16(f, P(340, -22), "heavy, slow")


@fig
def two_speakers(f):
    A, B, Q = P(0, 60), P(0, -60), P(360, 60); speaker(f, 0, 60); speaker(f, 0, -60); person(f, *Q); f.seg(P(20, 60), P(350, 60), color=BLUE, dash="6 4"); f.seg(P(20, -55), P(351, 56), color=BLUE, dash="6 4")
    f.dim(P(-26, -60), P(-26, 60), "*d*", off=16); T16(f, P(190, 76), "*r*_1"); T16(f, P(200, -18), "*r*_2"); T16(f, P(376, 60), "listener", anchor="start")


@fig
def end_corr(f):
    L, r = 220, 24; e = .6 * r; pipe(f, 0, 0, L, 2 * r, left=True); fn = lambda x: sin(pi / 2 * x / (L + e)); env(f, fn, 0, L + e, 0, 20); close(fn(L + e), 1, "antinode outside"); dash(f, L + e, -34, 44); f.dim(P(0, -42), P(L, -42), "*L*", off=-14)
    f.arrow(P(L + 50, 40), P(L + e, 40), w=1.4, head=7, color=GREY); f.seg(P(L, 24), P(L, 48), color=GREY, w=1.3); f.arrow(P(L - 36, 40), P(L, 40), w=1.4, head=7, color=GREY); T16(f, P(L + 60, 40), "*e* = 0.6*r*", anchor="start")
    dash(f, 0, -24, -46); dash(f, L, -24, -46)


@fig
def hanging_rope(f):
    f.ground(P(-50, 220), P(50, 220), side=1); b = lambda y: 16 * exp(-((y - 90) / 9) ** 2); f.path([P(b(220 * i / 200), 220 * i / 200) for i in range(201)], color="#6d4c41", w=4); f.dim(P(-26, 0), P(-26, 90), "*x*", off=14); f.dim(P(56, 220), P(56, 0), "*L*", off=14); f.open_arrow(P(30, 86), P(30, 124))
    f.seg(P(-32, 90), P(0, 90), color=GREY, w=1.3); f.seg(P(-32, 0), P(62, 0), color=GREY, w=1.3)


@fig
def two_wires(f):
    L1, L2 = 180, 240; k1, k2 = 3 * pi / 180, 2 * pi / 240      # loops 3 and 2, lengths 0.60 m and 0.80 m
    f.ground(P(0, 30), P(0, -30), side=-1); f.ground(P(L1 + L2, -30), P(L1 + L2, 30), side=-1); env(f, lambda x: sin(k1 * x), 0, L1, 0, 18); env(f, lambda x: sin(k2 * (x - L1)), L1, L1 + L2, 0, 24, PURPLE); close(sin(k1 * L1), 0, "node at the joint", 1e-9)
    f.dot(P(L1, 0), color=RED); T16(f, P(L1, -46), "joint: a node", color=RED); f.dim(P(0, 42), P(L1, 42), "0.60 m", off=14); f.dim(P(L1, 42), P(L1 + L2, 42), "0.80 m", off=14)


@fig
def rod_mid(f):
    L = 300; rect(f, 0, -9, L, 18, FILL_GREY); line(f, lambda x: -30 * cos(pi * x / L), 0, L, 0, w=2.4); line(f, lambda x: 30 * cos(pi * x / L), 0, L, 0, w=2, dash="6 5"); close(cos(pi / 2), 0, "node at the clamp")
    for s in (1, -1): f.poly([P(L / 2 - 9, s * 30), P(L / 2 + 9, s * 30), P(L / 2, s * 10)], fill=FILL_ORANGE)
    T16(f, P(L / 2, 46), "clamp: node"); T16(f, P(0, 46), "antinode"); T16(f, P(L, 46), "antinode"); f.dim(P(0, -46), P(L, -46), "*L* = *λ*/2", off=-14)


def fronts(f, y, vs, n=5, r0=16, obs=()):
    """Wavefronts sent out once a period while the source moves right with vs (as a part of the sound speed)."""
    for i in range(n): x = -vs * r0 * 2 * (i + 1); f.circle(P(x, y), 2 * r0 * (i + 1), color=BLUE, w=1.6); f.dot(P(x, y), color=GREY)
    f.ball(P(0, y), 7, fill=FILL_RED)


@fig
def doppler_src(f):
    vs = .4; fronts(f, 0, vs); r = 32; close((-vs * r + r) - (-2 * vs * r + 2 * r), -(1 - vs) * r, "short in front"); f.arrow(P(0, 0), P(52, 0), color=RED)
    T16(f, P(66, 13), "*v*_s", color=RED, halo=True); person(f, 160, 0); person(f, -290, 0); T16(f, P(160, 24), "hears high"); T16(f, P(-290, 24), "hears low")
    a, b = -vs * r * 4 + 4 * r, -vs * r * 5 + 5 * r; close(b - a, (1 - vs) * r, "wavelength in front"); T16(f, P((a + b) / 2 + 8, -132), "(*v* – *v*_s)*T*"); f.seg(P((a + b) / 2, -118), P((a + b) / 2, -6), color=GREY, w=1.3)
    c, d = -vs * r * 4 - 4 * r, -vs * r * 5 - 5 * r; close(c - d, (1 + vs) * r, "wavelength behind"); T16(f, P((c + d) / 2 - 24, -112), "(*v* + *v*_s)*T*"); f.seg(P((c + d) / 2, -98), P((c + d) / 2, -6), color=GREY, w=1.3)


@fig
def doppler_obs(f):
    f.ball(P(0, 0), 7, fill=FILL_RED)
    for i in range(1, 6): f.path([along(P(0, 0), -32 + 64 * j / 40, 40 * i) for j in range(41)], color=BLUE, w=1.8)
    person(f, 250, 0); f.arrow(P(240, 0), P(190, 0), color=GREEN); T16(f, P(216, 18), "*v*_o", color=GREEN); f.open_arrow(P(66, -34), P(108, -34), color=BLUE); T16(f, P(88, -52), "*v*", color=BLUE); f.dim(P(80, 12), P(120, 12), "*λ*", off=14); T16(f, P(-16, 0), "source at rest", anchor="end")


@fig
def doppler_angle(f):
    S, O = P(0, 0), P(250, 150); f.ball(S, 7, fill=FILL_RED); person(f, *O); f.seg(S, O, color=GREY, dash="5 4", w=1.6); a = dirto(S, O); f.arrow(S, P(130, 0), color=RED); T16(f, P(144, 0), "*v*_s", color=RED, anchor="start")
    c = 130 * cos(d2r(a)); f.arrow(S, along(S, a, c), color=PURPLE); f.seg(P(130, 0), along(S, a, c), color=GREY, dash="4 4", w=1.4); T16(f, add(along(S, a, c), (-46, 12)), "*v*_s cos *θ*", color=PURPLE); f.angle(S, 0, a, "", r=36); T16(f, along(S, a / 2, 54), "*θ*"); T16(f, P(250, 176), "listener"); T16(f, P(0, -22), "source, when it sends the sound")


@fig
def two_walls(f):
    f.ground(P(0, 70), P(0, -20), side=-1); f.ground(P(420, -20), P(420, 70), side=-1); f.seg(P(0, -20), P(420, -20), w=2); f.ball(P(170, 0), 9, fill=FILL_RED); f.arrow(P(182, 0), P(236, 0), color=RED); T16(f, P(250, 0), "*u*", color=RED)
    f.open_arrow(P(186, 34), P(400, 34), color=BLUE); f.open_arrow(P(400, 50), P(186, 50), color=BLUE); f.open_arrow(P(154, 34), P(20, 34), color=ORANGE); f.open_arrow(P(20, 50), P(154, 50), color=ORANGE); T16(f, P(300, 68), "echo from the front", color=BLUE); T16(f, P(86, 68), "echo from behind", color=ORANGE)


# ---------------------------------------------------------------- exercises
@fig
def ex_three(f):
    w = 36; T = 2 * pi / w
    for j, x in enumerate((0, 2, 4)):
        g = Graph(f, P(0, -156 * j), 400, 92, (0, .4), (-3.3, 3.3)); g.axes("*t* (s)", "*y* (cm)"); fn = lambda t: 3 * sin(w * t + .018 * x + pi / 4); g.curve(fn, 0, .4)
        for t in (.1, .2, .3): g.xtick(t, "%.1f" % t, size=14)
        g.ytick(3, "3", size=14); g.ytick(-3, "–3", size=14); T16(f, P(440, -156 * j + 84), "*x* = %d cm" % x, anchor="start"); f.dot(g.at(0, fn(0)), color=RED)


# ---------------------------------------------------------------- tests
@fig
def test_points(f):
    lam = 200; k = 2 * pi / lam; axis(f, -10, 420, 0); y = lambda x: 40 * sin(k * x); line(f, y, 0, 400, w=2.8); f.open_arrow(P(300, 66), P(370, 66)); T16(f, P(270, 66), "wave", color=GREEN)
    for x, s, d in ((0, "P", (-14, 12)), (50, "Q", (0, 16)), (100, "R", (14, 12)), (150, "S", (0, -16))): f.dot(P(x, y(x)), color=RED); T16(f, add(P(x, y(x)), d), s, color=RED)


@fig
def test_ring(f):
    L = 330; f.ground(P(0, 40), P(0, -40), side=-1); env(f, lambda x: sin(3 * pi / 2 * x / L), 0, L, 0, 28); f.seg(P(L, -52), P(L, 52), color=GREY, w=5); f.ball(P(L, -28), 7, fill="#ffffff"); T16(f, P(L + 16, -28), "light ring", anchor="start"); f.dim(P(0, -64), P(L, -64), "1.2 m", off=-14)


@fig
def test_pend(f):
    f.ground(P(-150, -30), P(-150, 60), side=1); C = P(40, 0); f.pulley(C, 18); f.seg(P(-150, 18), P(40, 18), color=BLUE, w=2.6); f.seg(C, P(40, 60), w=3); f.ground(P(10, 60), P(70, 60), side=1); T16(f, P(-60, 36), "wire", color=BLUE); A = P(58, 0); L = 150; f.rope(A, along(A, -90 + 37, L)); f.ball(along(A, -90 + 37, L), 11); f.seg(A, along(A, -90, L), color=GREY, dash="5 4", w=1.5); f.ball(along(A, -90, L), 11, fill="#ffffff", color=GREY)
    f.angle(A, -90, -53, "", expect=37, r=50); T16(f, along(A, -71, 70), "37°")


@fig
def test_swr(f):
    X = 300; k = 2 * pi / 200; amp = lambda x: sqrt(1 + .36 - 2 * .6 * cos(2 * k * (X - x))); close(amp(X), .4, "min at the joint"); close(amp(X - 50), 1.6, "max")
    env(f, amp, 0, X, 0, 25); f.path([P(x, 10) for x in (X, 430)], color=PURPLE, w=2.2); f.path([P(x, -10) for x in (X, 430)], color=PURPLE, w=2, dash="6 5"); f.dot(P(X, 0), color=RED); T16(f, P(X, -30), "J", color=RED); axis(f, 0, 440, 0); T16(f, P(130, 62), "string 1", color=BLUE); T16(f, P(370, 62), "string 2", color=PURPLE)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_14: {len(FIGS)} figures ok")
