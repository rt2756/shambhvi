"""Figures for class 11 physics Ch 3, Motion in a Plane. Vectors are drawn from their components and sums are drawn by adding them;
paths come from the equations of motion. Sizes, angles, landing points and meeting points written on a figure are asserted."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/3")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin, cos, tan, rad, sqrt = math.sin, math.cos, math.tan, math.radians, math.sqrt
def pol(L, a): return (L * cos(rad(a)), L * sin(rad(a)))
def sub(p, q): return (p[0] - q[0], p[1] - q[1])
def A(f, p, v, label=None, color=BLUE, side=16, at=.5, dash=None, w=2.8, vec=True, size=17):
    """Arrow from p with components v; the label sits `side` to its left (minus: right). Returns the head."""
    q = P(*add(p, v)); f.arrow(P(*p), q, color=color, dash=dash, w=w)
    if label:
        m = along(P(*add(p, mul(v, at))), dirto(P(*p), q) + 90, side)
        f.vec(m, label, color=color, size=size) if vec else f.tex(m, label, color=color, size=size)
    return q
def axes(f, o, xl, yl, neg=0, xn="*x*", yn="*y*"):
    f.arrow(P(o[0] - neg, o[1]), P(o[0] + xl, o[1]), w=1.8, head=9); f.arrow(P(o[0], o[1] - neg), P(o[0], o[1] + yl), w=1.8, head=9)
    if xn: f.tex(P(o[0] + xl + 12, o[1]), xn)
    if yn: f.tex(P(o[0], o[1] + yl + 14), yn)
def rect(f, x0, y0, x1, y1, fill, color=INK): f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)
def ang(f, v, a1, a2, label, expect, r=22, lr=None):
    """Angle mark with an italic (marked-up) label."""
    f.angle(v, a1, a2, "", expect=expect, r=r); f.tex(along(v, a1 + ((a2 - a1) % 360) / 2, lr or r + 15), label, color=GIVEN)
def right(f, v, p, q):
    """Right-angle mark at v between the directions to p and q; asserts that the angle is 90."""
    a, b = dirto(v, p), dirto(v, q); close(min((b - a) % 360, (a - b) % 360), 90, f.name + " right angle", 1e-6); Fig.right(f, v, a if abs((b - a) % 360 - 90) < 1 else b)
def disc(f, c, r, fill): f.poly([along(c, i * 5, r) for i in range(72)], fill=fill)
def flight(v0, th, g=10, y0=0): return lambda t: (v0 * cos(rad(th)) * t, y0 + v0 * sin(rad(th)) * t - g * t * t / 2)
def curve(f, fn, a, b, s=1, o=(0, 0), n=80, **kw): f.path([P(o[0] + s * fn(a + (b - a) * i / n)[0], o[1] + s * fn(a + (b - a) * i / n)[1]) for i in range(n + 1)], **kw)


# ---------------------------------------------------------------- vectors
@fig
def position(f):
    O, p, q = (0, 0), (90, 150), (290, 110)
    A(f, O, p, "r", side=16); q2 = A(f, O, q, "r'", side=-20, dash="7 5"); A(f, p, sub(q, p), None, color=RED)
    f.tex(P(190, 98), "displacement Δ", color=RED, size=16); f.vec(P(254, 98), "r", color=RED, size=16)
    f.path([P(90 + 200 * i / 60, 150 - 40 * i / 60 + 46 * sin(math.pi * i / 60) + 10 * sin(3 * math.pi * i / 60)) for i in range(61)], color=GREY, dash="4 4", w=2); f.tex(P(205, 196), "actual path", size=16, color="#546e7a")
    for c, n, d in ((O, "*O*", (-14, -8)), (p, "*P*", (-12, 14)), (q, "*P*'", (18, 4))): f.dot(P(*c)); f.tex(P(*add(c, d)), n)


@fig
def equal(f):
    v = pol(110, 35); A(f, (0, 0), v, "A"); A(f, (80, -20), v, "B", color=ORANGE); f.tex(P(95, -55), "equal", size=16)
    A(f, (260, 0), v, "C"); A(f, (360, 60), pol(110, -25), "D", color=ORANGE); f.tex(P(355, -55), "same size, not equal", size=16)
    close(dist(P(0, 0), P(*v)), 110, "size")


@fig
def scaled(f):
    v = pol(80, 30)
    for x, k, n in ((0, 1, "*A*"), (110, 2, "2*A*"), (370, -1, "−*A*"), (520, -1.5, "−1.5*A*")):
        p = (x, 0 if k > 0 else -k * v[1]); q = add(p, mul(v, k)); f.arrow(P(*p), P(*q), color=BLUE if k > 0 else RED)
        m = (min(p[0], q[0]) + abs(k * v[0]) / 2, -28); f.tex(P(*m), n)
        w = text_width("A"); tw = text_width(n); ax = m[0] + tw / 2 - w + 2; f.seg(P(ax, -17), P(ax + 11, -17), w=1.3)
        for s in (1, -1): f.seg(P(ax + 7, -17 + 2.6 * s), P(ax + 11, -17), w=1.3)


@fig
def add_(f):
    a, b = (150, 20), (50, 95)
    A(f, (0, 0), a, "A", side=-18); A(f, a, b, "B", color=ORANGE, side=-16); A(f, (0, 0), add(a, b), "C", color=RED, side=16); f.tex(P(100, -32), "triangle rule", size=16)
    o = (270, 0); A(f, o, a, "A", side=-18); A(f, o, b, "B", color=ORANGE, side=16); A(f, o, add(a, b), "C", color=RED, side=14, at=.62)
    for p, v in ((add(o, a), b), (add(o, b), a)): f.seg(P(*p), P(*add(p, v)), color=GREY, dash="5 4", w=1.6)
    f.tex(P(380, -32), "parallelogram rule", size=16)


@fig
def walk(f):
    k = 42; a, b = (3 * k, 0), (0, 4 * k); A(f, (0, 0), a, "3 km", side=-18, vec=False); A(f, a, b, "4 km", side=-28, vec=False)
    A(f, (0, 0), add(a, b), "5 km", color=RED, side=28, vec=False); f.angle(P(0, 0), 0, math.degrees(math.atan2(4, 3)), "53.1°", expect=53.1301, r=34, lr=62); right(f, P(*a), P(0, 0), P(*add(a, b)))
    close(math.hypot(3, 4), 5, "walk"); f.arrow(P(225, 90), P(225, 140), w=2); f.tex(P(225, 154), "N", size=16); f.dot(P(0, 0)); f.tex(P(-12, -14), "start", size=16, anchor="middle")


@fig
def subtract(f):
    a, b = (190, 30), (60, 130); O = (0, 0)
    A(f, O, a, "A", side=-18); A(f, O, b, "B", color=ORANGE, side=16)
    for p, v in ((a, b), (b, a)): f.seg(P(*p), P(*add(p, v)), color=GREY, dash="5 4", w=1.6)
    A(f, O, add(a, b), None, color=GREEN); A(f, b, sub(a, b), None, color=RED)
    close(dist(P(*add(b, sub(a, b))), P(*a)), 0, "difference"); f.vec(P(246, 172), "A", color=GREEN); f.tex(P(263, 172), "+", color=GREEN); f.vec(P(281, 172), "B", color=GREEN)
    f.vec(P(111, 110), "A", color=RED); f.tex(P(128, 110), "−", color=RED); f.vec(P(146, 110), "B", color=RED)


@fig
def components(f):
    axes(f, (0, 0), 240, 170, 20); v = pol(220, 35); A(f, (0, 0), v, "A", side=18)
    A(f, (0, 0), (v[0], 0), None, color=ORANGE, dash="7 5"); A(f, (v[0], 0), (0, v[1]), None, color=GREEN, dash="7 5"); right(f, P(v[0], 0), P(0, 0), P(*v))
    f.tex(P(v[0] / 2, -20), "*A_x* = *A* cos *θ*".replace("*A_x*", "*A*_{*x*}"), color=ORANGE); f.tex(P(v[0] + 14, v[1] / 2), "*A*_{*y*} = *A* sin *θ*", color=GREEN, anchor="start")
    ang(f, P(0, 0), 0, 35, "*θ*", expect=35, r=38, lr=54)


@fig
def cosine(f):
    a, B, ph = 170, 130, 55; b = pol(B, ph); A(f, (0, 0), (a, 0), "A", side=-18); A(f, (a, 0), b, "B", color=ORANGE, side=17); c = A(f, (0, 0), add((a, 0), b), "C", color=RED, side=16)
    close(dist(P(0, 0), c) ** 2, a * a + B * B + 2 * a * B * cos(rad(ph)), "law of cosines", 1e-6)
    f.seg(P(a, 0), P(a + b[0], 0), color=GREY, dash="5 4", w=1.6); f.seg(P(a + b[0], 0), c, color=GREY, dash="5 4", w=1.6); right(f, P(a + b[0], 0), P(0, 0), c)
    f.tex(P(a + b[0] / 2 + 6, -18), "*B* cos *φ*", size=16); f.tex(P(a + b[0] + 10, b[1] / 2), "*B* sin *φ*", size=16, anchor="start")
    ang(f, P(a, 0), 0, ph, "*φ*", expect=ph, r=26, lr=42); al = math.degrees(math.atan2(b[1], a + b[0])); ang(f, P(0, 0), 0, al, "*α*", expect=al, r=50, lr=66)


@fig
def rain_wind(f):
    k = 20; O = (0, 0); A(f, O, (0, -8 * k), "8 m s^{−1}", side=-46, vec=False); A(f, O, (6 * k, 0), "6 m s^{−1}", color=ORANGE, side=18, vec=False); A(f, O, (6 * k, -8 * k), None, color=RED); f.tex(P(47, -128), "10 m s^{−1}", color=RED)
    for p, v in (((0, -8 * k), (6 * k, 0)), ((6 * k, 0), (0, -8 * k))): f.seg(P(*p), P(*add(p, v)), color=GREY, dash="5 4", w=1.6)
    al = math.degrees(math.atan2(6, 8)); f.angle(P(0, 0), 270, 270 + al, "36.9°", expect=al, r=46, lr=74, color=INK); f.tex(P(60, -190), "← west      east →", size=16)
    # umbrella: handle along the rain's line, leaning to the west
    h = P(290, -165); u = 90 + al; top = along(h, u, 120); f.seg(h, top, w=3)
    f.poly([along(top, u + 90 - 180 * i / 24, 62) if 0 < i < 24 else along(top, u + (90 if i == 0 else -90), 62) for i in range(25)], fill=FILL_BLUE)
    for d in (-36, 0, 36): s = along(along(top, u, 138), u + 90, d); f.arrow(s, along(s, u + 180, 55), color=RED, w=2, head=8)
    f.seg(h, P(290, -60), color=GREY, dash="5 4", w=1.6); f.tex(P(330, -100), "vertical", size=16)


@fig
def boat(f):
    k = 11; O = (0, 0); b = (0, 15 * k); c = (8 * k * sin(rad(60)), -8 * k * cos(rad(60))); r = add(b, c); close(math.hypot(*r) / k, 13, "boat")
    A(f, O, b, "15", side=16, vec=False); A(f, O, c, "8", color=ORANGE, side=14, vec=False); A(f, O, r, "13", color=RED, side=-16, vec=False)
    for p, v in ((b, c), (c, b)): f.seg(P(*p), P(*add(p, v)), color=GREY, dash="5 4", w=1.6)
    f.seg(O, P(0, -80), color=GREY, dash="5 4", w=1.6); f.angle(P(0, 0), 270, 330, "60°", expect=60, r=26, lr=44); al = math.degrees(math.atan2(r[0], r[1])); close(al, 32.2, "dir", .05)
    f.angle(P(0, 0), 90 - al, 90, "", expect=al, r=44); f.tex(P(17, 62), "*α*"); f.tex(P(0, 15 * k + 16), "N", size=16); f.tex(P(0, -94), "S", size=16); f.tex(P(125, 130), "in km h^{−1}", size=16, anchor="start")


# ---------------------------------------------------------------- velocity and acceleration
@fig
def tangent(f):
    c = lambda t: P(340 * t, 210 * t * (2 - t)); p = c(.12); f.path([c(i / 60) for i in range(64)], color=BLUE); d = math.degrees(math.atan2(210 * (2 - .24), 340))
    for t, n in ((.95, "*P*_3"), (.65, "*P*_2"), (.40, "*P*_1")): f.seg(p, c(t), color=GREY, w=1.8); f.dot(c(t)); f.tex(add(c(t), (12, -15)), n, halo=True)
    f.seg(along(p, d + 180, 50), along(p, d, 220), color=RED, dash="6 4", w=1.6); f.arrow(p, along(p, d, 150), color=RED); f.vec(add(along(p, d, 150), (-16, 8)), "v", color=RED); f.tex(add(along(p, d, 220), (6, 12)), "tangent at *P*", color=RED, size=16)
    f.dot(p, color=RED); f.tex(add(p, (14, -12)), "*P*")


@fig
def angles(f):
    for i, (a, t1, t2) in enumerate(((50, "faster", "and turning"), (90, "only turning", ""), (130, "slower", "and turning"))):
        o = (i * 175, 0); A(f, o, (110, 0), "v", color=GREEN, side=-16); q = A(f, o, pol(75, a), None, color=RED); f.vec(add(q, (0, 16)), "a", color=RED); f.dot(P(*o))
        f.angle(P(*o), 0, a, "", expect=a, r=20); f.tex(P(o[0] + 45, -42), t1, size=16); f.tex(P(o[0] + 45, -62), t2, size=16)


# ---------------------------------------------------------------- projectiles
@fig
def two_balls(f):
    s = 5.2; v = 12; f.seg(P(-30, 0), P(0, 0), w=3)
    for i in range(5):
        t = i * .7; y = -5 * t * t * s * 1.3; x = v * t * s
        if i: f.seg(P(0, y), P(40 + x, y), color=GREY, dash="4 4", w=1.3)
        f.ball(P(0, y), 8, fill=FILL_BLUE); f.ball(P(40 + x, y), 8)
        if i: f.open_arrow(P(40 + v * (t - .7) * s + 9, 22 - 0), P(40 + x - 4, 22), w=1.6) if i < 5 else None
    f.tex(P(128, 40), "equal steps to the right", size=16, color=GREEN); f.tex(P(-14, -80), "dropped", size=16, anchor="end"); f.tex(P(190, -90), "thrown sideways", size=16, anchor="start")


@fig
def projectile(f):
    v0, th, s, k = 24, 55, 8.2, 3.6; fn = flight(v0, th); T = 2 * v0 * sin(rad(th)) / 10; R = fn(T)[0]; H = fn(T / 2)[1]; close(H, (v0 * sin(rad(th))) ** 2 / 20, "H"); close(R, v0 ** 2 * sin(rad(2 * th)) / 10, "R"); close(fn(T)[1], 0, "lands")
    axes(f, (0, 0), R * s + 75, H * s + 60); curve(f, fn, 0, T, s)
    for i in range(5):
        t = T * i / 4; p = P(*mul(fn(t), s)); vx, vy = v0 * cos(rad(th)), v0 * sin(rad(th)) - 10 * t
        f.arrow(p, add(p, (vx * k, 0)), color=GREEN, w=2, head=8)
        if abs(vy) > .01: f.arrow(p, add(p, (0, vy * k)), color=ORANGE, w=2, head=8); f.arrow(p, add(p, (vx * k, vy * k)), color=RED, w=2.4, head=9)
        f.arrow(add(p, (-12, -4)), add(p, (-12, -44)), color=PURPLE, w=2, head=8); f.tex(add(p, (-24, -30)), "*g*", color=PURPLE)
        f.dot(p)
    ang(f, P(0, 0), 0, th, "*θ*", expect=th, r=20, lr=34); f.vec(P(v0 * cos(rad(th)) * k - 12, v0 * sin(rad(th)) * k + 14), "v0".replace("0", "_0"), color=RED)
    xm = R * s / 2; f.seg(P(xm, 0), P(xm, H * s), color=GREY, dash="5 4", w=1.4); f.tex(P(xm + 16, H * s * .36), "*H*"); f.tex(P(xm + 50, H * s + 16), "top: *v*_{*y*} = 0", size=16, anchor="middle")
    f.dim(P(0, -70), P(R * s, -70), "*R*", off=-15); f.seg(P(R * s, 0), P(R * s, -80), color=GREY, dash="4 4", w=1.2); f.seg(P(0, 0), P(0, -80), color=GREY, dash="4 4", w=1.2)


@fig
def ranges(f):
    s = 4.3; v = 10 * sqrt(10); f.ground(P(-10, 0), P(100 * s + 40, 0))
    for th, c in ((15, GREY), (30, ORANGE), (45, RED), (60, ORANGE), (75, GREY)):
        fn = flight(v, th); T = 2 * v * sin(rad(th)) / 10; close(fn(T)[0], 100 * sin(rad(2 * th)), "range", 1e-9); curve(f, fn, 0, T, s, color=c); t = v * sin(rad(th)) / 10; f.tex(P(fn(t)[0] * s, fn(t)[1] * s + 13), f"{th}°", color=INK if c == GREY else c, size=16)
    for x, n in ((50, "15°, 75°"), (86.60, "30°, 60°"), (100, "45°")): f.dot(P(x * s, 0)); f.tex(P(x * s + (0 if x < 99 else 22), -24 if x < 99 else 15), n, size=16)


@fig
def air(f):
    v0, th, s, k = 25, 50, 6.2, .022; fn = flight(v0, th); T = 2 * v0 * sin(rad(th)) / 10; x = y = 0.0; vx, vy = v0 * cos(rad(th)), v0 * sin(rad(th)); pts = [(0, 0)]; dt = .002; xm = hm = 0
    while y >= 0:
        v = math.hypot(vx, vy); vx -= k * v * vx * dt; vy -= (10 + k * v * vy) * dt; x += vx * dt; y += vy * dt; pts.append((x, y))
        if y > hm: hm, xm = y, x
    assert x < fn(T)[0] and hm < fn(T / 2)[1] and xm > x / 2 and -vy / vx > tan(rad(th)), "air path"
    f.ground(P(-10, 0), P(fn(T)[0] * s + 30, 0)); curve(f, fn, 0, T, s, color=GREY, dash="7 5"); f.path([P(a * s, b * s) for a, b in pts[::12] + [(x, 0)]], color=BLUE)
    f.tex(P(fn(T)[0] * s * .78, fn(T / 2)[1] * s * .9), "no air", size=16, anchor="start"); f.tex(P(xm * s, hm * s - 22), "with air", color=BLUE, size=16)


@fig
def roof(f):
    s = 7; fn = flight(20, 30, y0=15); close(fn(3)[1], 0, "ground"); close(fn(3)[0], 51.96, "lands", .01); rect(f, -70, 0, 0, 15 * s, FILL_GREY); f.ground(P(-80, 0), P(52 * s + 30, 0)); curve(f, fn, 0, 3, s)
    f.seg(P(0, 15 * s), P(150, 15 * s), color=GREY, dash="5 4", w=1.4); A(f, (0, 15 * s), pol(80, 30), "20 m s^{−1}", color=RED, vec=False, side=24); f.angle(P(0, 15 * s), 0, 30, "30°", expect=30, r=40, lr=60)
    f.tex(P(-35, 15 * s / 2), "15 m", size=16); f.dim(P(0, -28), P(fn(3)[0] * s, -28), "52.0 m", off=-15); f.dot(P(fn(3)[0] * s, 0))


@fig
def drop(f):
    t = sqrt(3000 / 9.8); X = 200 * t; s = .105; h = 1500 * s; x = X * s; ph = math.degrees(math.atan2(1500, X)); close(ph, 23.2, "sight", .05)
    f.ground(P(-20, 0), P(x + 40, 0)); f.path([P(200 * i / 60 * t * s, h - 4.9 * (i / 60 * t) ** 2 * s) for i in range(61)]); f.seg(P(0, h), P(x, 0), color=RED, dash="7 5", w=1.8); f.seg(P(0, h), P(170, h), color=GREY, dash="5 4", w=1.4)
    f.poly([P(-34, h - 5), P(18, h - 5), P(30, h + 1), P(18, h + 7), P(-22, h + 7), P(-34, h + 18)], fill=FILL_BLUE); f.arrow(P(38, h + 20), P(110, h + 20), color=GREEN); f.tex(P(118, h + 20), "200 m s^{−1}", color=GREEN, size=16, anchor="start")
    ang(f, P(0, h), -ph, 0, "*φ*", expect=ph, r=76, lr=94); f.dim(P(-12, 0), P(-12, h - 8), "1.5 km", off=34); f.dot(P(x, 0), color=RED); f.tex(P(x, 18), "target", size=16, anchor="start")


# ---------------------------------------------------------------- circles
@fig
def circle(f):
    R, d, k = 110, 40, 85; O = P(0, 0); p, q = P(*pol(R, 60)), P(*pol(R, 60 + d)); f.circle(O, R, color=GREY)
    A(f, (0, 0), pol(R, 60), "r", side=-14, color=INK, w=2); A(f, (0, 0), pol(R, 60 + d), "r'", side=16, color=INK, w=2); f.seg(p, q, color=RED, w=2.4)
    A(f, p, pol(k, 150), None, color=GREEN); A(f, q, pol(k, 150 + d), None, color=GREEN); f.vec(add(p, pol(k, 150)) if 0 else P(p[0] - 46, p[1] + 48), "v", color=GREEN); f.vec(add(q, add(pol(k, 150 + d), (-14, 8))), "v'", color=GREEN)
    ang(f, O, 60, 60 + d, "Δ*θ*", expect=d, r=26, lr=44); f.dot(O); f.tex(P(0, -16), "*O*"); f.dot(p); f.dot(q); f.tex(add(p, (18, 8)), "*P*"); f.tex(add(q, (-6, -20)), "*P*'"); f.tex(add(mul(add(p, q), .5), (10, -12)), "Δ*r*", color=RED, size=16)
    o = (330, -20); kk = 130; a = A(f, o, pol(kk, 150), "v", color=GREEN, side=-16); b = A(f, o, pol(kk, 150 + d), "v'", color=GREEN, side=18); f.arrow(a, b, color=RED); f.tex(add(mul(add(a, b), .5), (-20, 0)), "Δ*v*", color=RED)
    ang(f, P(*o), 150, 150 + d, "Δ*θ*", expect=d, r=30, lr=50)
    u, w = sub(q, p), sub(b, a); close(u[0] * w[0] + u[1] * w[1], 0, "dv is dr turned by 90", 1e-6); close(math.hypot(*w) / kk, math.hypot(*u) / R, "similar", 1e-9)


@fig
def cyclist(f):
    R = 100; O = P(0, 0); disc(f, O, R, FILL_GREEN) ; a, r, b = 0, 45, 90
    f.seg(O, P(R, 0), w=3, color=BLUE); f.path([P(*pol(R, i)) for i in range(0, 91, 3)], w=3.4); f.seg(P(0, R), O, w=3, color=BLUE)
    for p, q in ((P(40, 0), P(62, 0)), (P(*pol(R, 20)), P(*pol(R, 26))), (P(0, 60), P(0, 38))): f.open_arrow(p, q, color=BLUE)
    A(f, pol(R, 45), pol(55, 225), None, color=RED); f.tex(P(52, 22), "*a*_c", color=RED)
    for p, n, d in ((O, "*O*", (-12, -12)), (P(R, 0), "*P*", (16, 0)), (P(*pol(R, 45)), "*R*", (14, 12)), (P(0, R), "*Q*", (0, 17))): f.dot(p); f.tex(add(p, d), n)


@fig
def latitude(f):
    R, l = 120, 40; O = P(0, 0); disc(f, O, R, FILL_BLUE); f.seg(P(0, -R - 30), P(0, R + 30), dash="8 5", color=GREY); f.tex(P(0, R + 44), "axis", size=16)
    p = P(*pol(R, l)); c = P(0, p[1]); f.seg(O, P(R, 0), color=GREY, w=1.6); f.seg(O, p, w=2); f.path([P(p[0] * cos(i * math.pi / 30), p[1] + 14 * sin(i * math.pi / 30)) for i in range(61)], color=GREY, w=1.6, dash="4 4"); f.arrow(p, P(p[0] - 60, p[1]), color=RED); f.seg(P(p[0] - 60, p[1]), c, color=RED, w=1.6, dash="5 4")
    close(dist(c, p), R * cos(rad(l)), "small circle"); ang(f, O, 0, l, "*λ*", expect=l, r=30, lr=46); f.tex(P(62, 34), "*R*_E"); f.tex(P(40, p[1] + 26), "*R*_E cos *λ*", size=16, halo=True); f.dot(p); f.dot(O); f.tex(P(R + 10, 0), "equator", size=16, anchor="start")


# ---------------------------------------------------------------- JEE: relative velocity
@fig
def rain_rel(f):
    k = 36; r, m = (2 * k, -4 * k), (5 * k, 0); A(f, (0, 0), r, None); f.vec(P(54, -62), "v_R", color=BLUE); q = A(f, r, mul(m, -1), None, color=ORANGE); f.tex(P(-20, -4 * k - 20), "−", color=ORANGE); f.vec(P(2, -4 * k - 20), "v_M", color=ORANGE)
    A(f, (0, 0), add(r, mul(m, -1)), None, color=RED); f.vec(P(-82, -66), "v_{RM}", color=RED); f.seg(P(0, 0), P(0, -4 * k + 6), color=GREY, dash="5 4", w=1.4); close((add(r, mul(m, -1)))[0] / k, -3, "rel")
    A(f, (120, -60), (5 * k * .5, 0), None, color=GREEN); f.vec(P(165, -40), "v_M", color=GREEN); f.tex(P(165, -82), "walker, to the east", size=16)


@fig
def river(f):
    k = 22; d = 130
    for o, vx, vy, u, t in ((0, 0, 5, 3, "quickest"), (270, -3, 4, 3, "straight across")):
        rect(f, o - 80, 0, o + 130, d, "#e3f2fd", color="#e3f2fd"); f.ground(P(o - 80, 0), P(o + 130, 0)); f.ground(P(o + 130, d), P(o - 80, d)); close(math.hypot(vx, vy), 5, "swimmer")
        k = d / vy if vx else d / 5; A(f, (o, 0), (vx * k * .94, vy * k * .94), None, color=GREEN); h = (o + vx * k * .94, vy * k * .94); A(f, h, (u * k * .94, 0), None, color=BLUE, w=2.4); A(f, (o, 0), ((vx + u) * k * .94, vy * k * .94), None, color=RED)
        f.vec(P(*add((o, 0), ((vx * k * .5) - 16, vy * k * .5))), "v", color=GREEN); f.vec(P(h[0] + u * k * .47, h[1] - 17), "u", color=BLUE); f.tex(P(o + 25, -32), t, size=16); f.dot(P(o, 0))
        for yy in (30,): f.open_arrow(P(o + 80, yy), P(o + 118, yy), color=BLUE, w=1.6)
    f.angle(P(270, 0), 90, 90 + math.degrees(math.asin(3 / 5)), "", expect=36.8699, r=34); f.tex(P(257, 48), "*α*")


@fig
def drift(f):
    k = 36; u = (5 * k, 0); g = math.degrees(math.asin(3 / 5)); f.ground(P(-20, 0), P(330, 0)); A(f, (0, 0), u, "u", side=-24, color=BLUE); f.circle(P(*u), 3 * k, color=GREY, dash="5 4")
    h = P(*pol(4 * k, g)); close(dist(h, P(*u)), 3 * k, "tangent point"); A(f, u, sub(h, u), "v", color=GREEN, side=-15); A(f, (0, 0), h, None, color=RED); f.seg(h, along(h, g, 110), color=RED, dash="6 4", w=1.6); right(f, h, P(0, 0), P(*u)); ang(f, P(0, 0), 0, g, "*γ*", expect=g, r=36, lr=52)
    f.tex(P(52, 74), "steepest path", color=RED, size=16, anchor="end")
    for a in (60, 20, 170): f.seg(P(0, 0), P(*add(u, pol(3 * k, a))), color=GREY, w=1.2)


@fig
def closest(f):
    s = 11; B = (25 * s, 0); n = math.hypot(15, 20); u = (-15 / n, -20 / n); foot = add(B, mul(u, 15 * s)); close(math.hypot(*foot) / s, 20, "least"); close(foot[0] * u[0] + foot[1] * u[1], 0, "perp", 1e-6)
    f.seg(P(0, 0), P(*B), color=GREY, dash="5 4", w=1.6); f.seg(P(*B), P(*add(B, mul(u, 22 * s))), color=GREEN, dash="7 5", w=1.8); A(f, B, mul(u, 8 * s), None, color=GREEN); f.vec(P(B[0] - 4, -50), "v_{BA}", color=GREEN)
    f.seg(P(0, 0), P(*foot), color=RED, w=2.6); right(f, P(*foot), P(0, 0), P(*B)); f.tex(P(foot[0] / 2 - 14, foot[1] / 2 - 18), "20 km", color=RED, size=16, anchor="end"); f.tex(P(12.5 * s, 15), "25 km", size=16)
    f.dot(P(0, 0)); f.dot(P(*B)); f.tex(P(-4, 18), "*A* (fixed)", size=16); f.tex(P(B[0] + 14, 8), "*B*")


@fig
def fruit(f):
    s = 7.5; fn = lambda t: (20 * t, 15 * t - 5 * t * t); close(fn(2)[0], 40, "x"); close(fn(2)[1], 30 - 20, "meet"); close(math.hypot(40, 30), 50, "aim"); f.ground(P(-15, 0), P(46 * s, 0))
    f.seg(P(0, 0), P(40 * s, 30 * s), color=GREY, dash="7 5", w=1.8); f.tex(P(15 * s, 15 * s + 4), "line of aim", size=16, anchor="end"); curve(f, fn, 0, 2, s); f.arrow(P(40 * s, 30 * s - 12), P(40 * s, 10 * s + 13), color=ORANGE, w=2, dash="6 4"); f.ball(P(40 * s, 30 * s), 9); f.ball(P(40 * s, 10 * s), 9, fill=FILL_RED)
    A(f, (0, 0), pol(62, math.degrees(math.atan2(3, 4))), None, color=RED); f.tex(P(40 * s + 14, 20 * s), "falls 20 m", size=16, anchor="start"); f.tex(P(40 * s + 14, 5 * s), "10 m", size=16, anchor="start"); f.seg(P(40 * s, 0), P(40 * s, 10 * s - 9), color=GREY, dash="3 3", w=1.3); f.tex(P(20 * s, -24), "40 m", size=16); f.tex(P(40 * s + 14, 30 * s), "30 m up", size=16, anchor="start")


@fig
def walls(f):
    s = 25; y = lambda x: x * (1 - x / 16); close(y(4), 3, "wall"); close(y(12), 3, "wall"); f.ground(P(-15, 0), P(17 * s, 0))
    for x in (4, 12): rect(f, x * s - 5, 0, x * s + 5, 3 * s - 2, FILL_ORANGE); f.tex(P(x * s, -24), f"{x} m", size=16); f.tex(P(x * s + (14 if x < 8 else -14), 1.3 * s), "3 m", size=16, anchor="start" if x < 8 else "end")
    f.path([P(16 * i / 60 * s, y(16 * i / 60) * s) for i in range(61)]); f.seg(P(8 * s, 0), P(8 * s, y(8) * s), color=GREY, dash="5 4", w=1.4); f.tex(P(16 * s, -24), "*R*"); ang(f, P(0, 0), 0, 45, "*θ*", expect=45, r=26, lr=40)


@fig
def safety(f):
    s = 11; v, g = 20, 10; e = lambda x: v * v / (2 * g) - g * x * x / (2 * v * v); f.ground(P(-40 * s * .2, 0), P(42 * s, 0))
    for th in (20, 35, 45, 55, 65, 75, 85):
        fn = flight(v, th); T = 2 * v * sin(rad(th)) / g; curve(f, fn, 0, T, s, color=BLUE, w=1.8)
        assert all(fn(T * i / 200)[1] <= e(fn(T * i / 200)[0]) + 1e-9 for i in range(201)); xt = v * v / (g * tan(rad(th))); close(xt * tan(rad(th)) - g * xt * xt / (2 * v * v * cos(rad(th)) ** 2), e(xt), "touches", 1e-9)
    f.path([P(40 * i / 60 * s, e(40 * i / 60) * s) for i in range(61)], color=RED, dash="8 5"); f.tex(P(27 * s, 14 * s), "parabola of safety", color=RED, size=16, anchor="start"); f.dot(P(0, 0))


# ---------------------------------------------------------------- JEE: slopes
@fig
def slope_up(f):
    al, be, v = 25, 35, 20; s = 11.5; fn = flight(v, al + be); T = 2 * v * sin(rad(be)) / (10 * cos(rad(al))); p = fn(T); close(p[1] / p[0], tan(rad(al)), "on the slope", 1e-9); L = math.hypot(*p); close(L, 2 * v * v * sin(rad(be)) * cos(rad(al + be)) / (10 * cos(rad(al)) ** 2), "L", 1e-9)
    W = Incline(f, P(0, 0), al, L * s + 60, "α"); curve(f, fn, 0, T, s); A(f, (0, 0), pol(95, al + be), None, color=RED); f.vec(P(28, 94), "v_0", color=RED); ang(f, P(0, 0), al, al + be, "*β*", expect=be, r=46, lr=60)
    q = P(p[0] * s, p[1] * s); f.dot(q); m = W.at(L * s / 2, -15); f.tex(m, "*L*")
    c = P(L * s * .62 * cos(rad(al)) , L * s * .62 * sin(rad(al)) + 165); g = 70; f.arrow(c, add(c, (0, -g)), color=PURPLE); f.tex(add(c, (14, -g + 4)), "*g*", color=PURPLE)
    f.arrow(c, along(c, al + 180, g * sin(rad(al))), color=ORANGE, w=2.2, head=8); f.arrow(c, along(c, al - 90, g * cos(rad(al))), color=GREEN, w=2.2, head=8); f.tex(add(c, (-36, 2)), "*g* sin *α*", color=ORANGE, size=16, anchor="end"); f.tex(add(along(c, al - 90, g * cos(rad(al))), (12, 12)), "*g* cos *α*", color=GREEN, size=16, anchor="start")


@fig
def slope_down(f):
    s = 10; al = math.degrees(math.atan(.75)); fn = lambda t: (15 * t, -5 * t * t); p = fn(2.25); close(p[1] / p[0], -.75, "slope"); close(math.hypot(*p), 42.19, "L", .01); e = (40 * s, -30 * s)
    f.poly([P(-40, 0), P(0, 0), P(*e), P(-40, e[1])], fill=FILL_GREY); curve(f, fn, 0, 2.25, s); A(f, (0, 0), (80, 0), "15 m s^{−1}", color=RED, side=18, vec=False); f.seg(P(0, 0), P(110, 0), color=GREY, dash="5 4", w=1.4)
    ang(f, P(0, 0), -al, 0, "*α*", expect=al, r=40, lr=56); q = P(p[0] * s, p[1] * s); f.dot(q); m = fn(1.125); M = P(m[0] * s, m[1] * s); d = (m[0] * sin(rad(al)) + m[1] * cos(rad(al))) * s; ft = along(M, al + 180 + 90 - 2 * al - 0, d); n = (sin(rad(al)), cos(rad(al))); ft = P(M[0] - n[0] * d, M[1] - n[1] * d); close(ft[1] / ft[0], -.75, "foot", 1e-9)
    f.seg(M, ft, color=GREEN, w=2.2); f.tex(add(M, (10, 12)), "farthest, at 1.125 s", color=GREEN, size=16, anchor="start"); f.tex(P(11 * s - 24, -13 * s), "42.2 m", size=16)


@fig
def bend(f):
    R = 190; O = P(0, 0); a = 55; p = pol(R, a); f.path([P(*pol(R, i)) for i in range(15, 106, 3)], color=GREY, w=14); f.seg(O, P(*p), color=GREY, dash="5 4", w=1.4); k = 48
    f.arrow(P(*p), P(*add(p, pol(2 * k, a + 180))), color=GREEN); f.arrow(P(*p), P(*add(p, pol(1.5 * k, a + 90))), color=ORANGE); r = add(pol(2 * k, a + 180), pol(1.5 * k, a + 90)); close(math.hypot(*r) / k, 2.5, "a"); f.arrow(P(*p), P(*add(p, r)), color=RED)
    f.tex(P(*add(add(p, pol(2 * k, a + 180)), (20, -8))), "*a*_n = 2", color=GREEN, anchor="start"); f.tex(P(*add(add(p, pol(1.5 * k, a + 90)), (-8, 22))), "*a*_t = 1.5", color=ORANGE); f.tex(P(*add(add(p, r), (-12, -10))), "*a* = 2.5", color=RED, anchor="end")
    f.dot(O); f.tex(P(-12, -12), "*O*"); f.ball(P(*p), 9); f.tex(P(92, 40), "50 m", size=16, anchor="start"); f.tex(P(230, 20), "in m s^{−2}", size=16)


@fig
def curvature(f):
    s = 8.2; fn = flight(20, 60); T = 2 * 20 * sin(rad(60)) / 10; R = fn(T)[0]; top = mul(fn(T / 2), s); f.seg(P(-30, 0), P(R * s + 40, 0), color=GREY, w=1.4)
    close(100 / 10, 10, "rho top"); C = P(top[0], top[1] - 10 * s); f.circle(C, 10 * s, color=RED, dash="6 4"); f.seg(C, P(*top), color=RED, w=1.6); f.tex(add(C, (14, 34)), "10 m", color=RED, size=16, anchor="start"); f.dot(C, color=RED)
    c2 = (80 * sin(rad(60)), -80 * cos(rad(60))); close(math.hypot(*c2), 80, "rho"); a0 = math.degrees(math.atan2(-c2[1], -c2[0])); f.path([P((c2[0] + 80 * cos(rad(a0 + i))) * s, (c2[1] + 80 * sin(rad(a0 + i))) * s) for i in [j * .5 - 10 for j in range(0, 37)][::-1]], color=ORANGE, dash="6 4", w=2.2); f.tex(P(12, 13.2 * s + 26), "part of a circle", color=ORANGE, size=16, anchor="end"); f.tex(P(12, 13.2 * s + 6), "of radius 80 m", color=ORANGE, size=16, anchor="end")
    curve(f, fn, 0, T, s); f.arrow(P(*top), add(P(*top), (0, -52)), color=PURPLE); f.tex(add(P(*top), (-14, -44)), "*g*", color=PURPLE)
    f.arrow(P(0, 0), P(0, -60), color=PURPLE); f.tex(P(-14, -50), "*g*", color=PURPLE); f.arrow(P(0, 0), P(*pol(30, -30)), color=GREEN); f.tex(P(34, -18), "*g* cos 60°", color=GREEN, size=16, anchor="start"); f.seg(P(0, -60), P(*pol(30, -30)), color=GREY, dash="4 4", w=1.3); f.dot(P(0, 0)); f.dot(P(*top))


# ---------------------------------------------------------------- practice
@fig
def match(f):
    k = 90; c = {"a": BLUE, "b": ORANGE, "c": RED}
    for (ox, oy), t, vs in (((0, 170), "(i)", (("a", (0, 0), (0, k)), ("c", (0, k), (k, 0)), ("b", (0, 0), (k, k)))), ((230, 170), "(ii)", (("a", (0, 0), (k, 0)), ("b", (k, 0), (0, k)), ("c", (k, k), (-k, -k)))),
                            ((0, 0), "(iii)", (("c", (k, 0), (-k, 0)), ("b", (0, 0), (k, k)), ("a", (k, 0), (0, k)))), ((230, 0), "(iv)", (("a", (k, k), (-k, 0)), ("b", (0, k), (0, -k)), ("c", (k, k), (-k, -k))))):
        cx, cy = k / 2, k / 2; cen = (sum(p[0] + v[0] / 2 for _, p, v in vs) / 3, sum(p[1] + v[1] / 2 for _, p, v in vs) / 3)
        for n, p, v in vs:
            p = add(p, (ox, oy)); f.arrow(P(*p), P(*add(p, v)), color=c[n]); m = add(p, mul(v, .5)); d = sub(m, add(cen, (ox, oy))); L = math.hypot(*d); f.vec(P(*add(m, mul(d, 17 / L))), n, color=c[n])
        f.tex(P(ox - 38, oy + k - 4), t, size=16); V = {n: v for n, _, v in vs}; z = lambda *q: max(abs(sum(x[0] for x in q)), abs(sum(x[1] for x in q))) < 1e-9; m_ = lambda q: mul(q, -1)
        assert {"(i)": z(V["b"], m_(V["a"]), m_(V["c"])), "(ii)": z(V["a"], V["b"], V["c"]), "(iii)": z(V["a"], m_(V["c"]), m_(V["b"])), "(iv)": z(V["a"], V["b"], m_(V["c"]))}[t], t


@fig
def ridge(f):
    s = .28; T = 1.34215; th = math.atan(T); y = lambda x: x * T - 10 * x * x * (1 + T * T) / (2 * 125 ** 2); close(y(800), 500, "clears", .05); X = 125 ** 2 * sin(2 * th) / 10; assert 740 < X / 2 < 800
    f.ground(P(-15, 0), P(X * s + 20, 0)); f.poly([P(800 * s - 16, 0), P(800 * s + 16, 0), P(800 * s, 500 * s - 2)], fill=FILL_GREY); f.path([P(X * i / 80 * s, y(X * i / 80) * s) for i in range(81)]); f.seg(P(X / 2 * s, 0), P(X / 2 * s, y(X / 2) * s), color=GREY, dash="4 4", w=1.4)
    f.dim(P(0, -26), P(800 * s, -26), "800 m", off=-15); f.tex(P(800 * s + 26, 60), "500 m", size=16, anchor="start"); f.tex(P(X / 2 * s - 8, 500 * s + 20), "top of the path", size=16, anchor="end"); f.tex(P(50, 110), "125 m s^{−1}", color=RED, size=16, anchor="end"); f.arrow(P(0, 0), along(P(0, 0), math.degrees(th), 60), color=RED); f.dot(P(0, 0))


@fig
def gun(f):
    R, d = 260, 70; h = d * (1 + d / R); y = lambda x: h + x - x * x / R; close(y(R), h, "level"); close(y(R + d), 0, "target"); f.ground(P(-30, 0), P(R + d + 30, 0)); rect(f, -14, 0, 14, h - 4, FILL_GREY); f.path([P((R + d) * i / 80, y((R + d) * i / 80)) for i in range(81)])
    f.seg(P(0, h), P(R + 20, h), color=GREY, dash="5 4", w=1.6); A(f, (0, h), pol(70, 45), None, color=RED); f.vec(P(24, h + 56), "v_0", color=RED); f.angle(P(0, h), 0, 45, "45°", expect=45, r=34, lr=56); f.tex(P(-28, h / 2), "*h*"); f.seg(P(R, h), P(R, 0), color=GREY, dash="4 4", w=1.4)
    f.dim(P(0, -24), P(R, -24), "*R*_m", off=-16); f.dim(P(R, -24), P(R + d, -24), "Δ*x*", off=-16); f.dot(P(R + d, 0), color=RED); f.tex(P(R + d + 4, 18), "target", size=16, anchor="start")


@fig
def bounce(f):
    al = 25; s = 1.0; v = 1; L = 4 * sin(rad(al)); k = 170; top = P(0, 0); e = along(top, -al, L * k + 70); f.poly([top, P(top[0], e[1]), e], fill=FILL_GREY); h = along(top, -al, 40)
    d0 = 90 - 2 * al; fn = lambda t: (v * cos(rad(d0)) * t, v * sin(rad(d0)) * t - t * t / 2); p = fn(2); close(math.hypot(*p), L, "L", 1e-9); close(math.degrees(math.atan2(p[1], p[0])), -al, "on slope", 1e-9)
    f.arrow(P(h[0], h[1] + 130), P(h[0], h[1] + 4), color=GREEN); f.tex(P(h[0] - 18, h[1] + 80), "*v*_0", color=GREEN); f.seg(h, along(h, 90 - al, 120), color=GREY, dash="5 4", w=1.4); f.tex(along(h, 90 - al, 134), "normal", size=16); A(f, h, pol(85, d0), None, color=RED); f.tex(add(h, add(pol(85, d0), (18, 6))), "*v*_0", color=RED)
    ang(f, h, 90 - al, 90, "*α*", expect=al, r=48, lr=64); ang(f, h, d0, 90 - al, "*α*", expect=al, r=48, lr=64); curve(f, fn, 0, 2, k, o=h); f.dot(P(h[0] + p[0] * k, h[1] + p[1] * k)); m = along(h, -al, L * k / 2); f.tex(along(m, -al - 90, 17), "*L*")


@fig
def sand(f):
    s = 2.4; q = lambda x, y: P(x * s, y * s); rect(f, 0, 0, 100 * s, 100 * s, FILL_GREEN); rect(f, 25 * s, 25 * s, 75 * s, 75 * s, FILL_ORANGE); f.seg(q(0, 0), q(100, 100), color=RED, w=2.6); f.path([q(0, 0), q(75, 25), q(100, 100)], color=BLUE); close(math.hypot(75, 25), 25 * sqrt(10), "AR")
    for x, y, n, d in ((0, 0, "*A*", (-10, -14)), (100, 0, "*B*", (10, -14)), (100, 100, "*C*", (10, 14)), (0, 100, "*D*", (-10, 14)), (25, 25, "*P*", (-12, 12)), (75, 75, "*Q*", (-14, 12)), (75, 25, "*R*", (16, -10))): f.dot(q(x, y)); f.tex(add(q(x, y), d), n)
    f.tex(q(38, 62), "sand", size=16); f.dim(q(0, -12), q(100, -12), "100 m", off=-15); f.dim(q(25, 81), q(75, 81), "50 m", off=14)


@fig
def chase(f):
    a = 115; ps = [(-a, -a), (a, -a), (a, a), (-a, a)]; f.poly([P(*p) for p in ps], color=GREY, fill="#ffffff"); cur = list(ps); tr = [[p] for p in ps]
    for _ in range(4000):
        nx = []
        for i, p in enumerate(cur): d = sub(cur[(i + 1) % 4], p); L = math.hypot(*d); nx.append(add(p, mul(d, .05 / L)) if L > 1 else p)
        cur = nx
        if _ % 30 == 0: [tr[i].append(p) for i, p in enumerate(cur)]
        if _ == 1500: mid = list(cur)
    for i in range(4): f.path([P(*p) for p in tr[i]], color=BLUE, w=2)
    f.path([P(*p) for p in mid + mid[:1]], color=ORANGE, w=1.8)
    for i, p in enumerate(ps): d = sub(ps[(i + 1) % 4], p); f.arrow(P(*p), P(*add(p, mul(d, 60 / (2 * a)))), color=RED); f.ball(P(*p), 9)
    f.tex(P(0, -a - 22), "10 m", size=16)


# ---------------------------------------------------------------- exercises
@fig
def ex_ineq(f):
    a, b = (150, 10), (60, 90); A(f, (0, 0), a, "a", side=-17); A(f, a, b, "b", color=ORANGE, side=-16); A(f, (0, 0), add(a, b), None, color=RED); f.vec(P(66, 62), "a", color=RED); f.tex(P(82, 62), "+", color=RED); f.vec(P(98, 62), "b", color=RED)
    o = (290, 60); A(f, o, a, "a", side=17); A(f, add(o, a), mul(b, -1), None, color=ORANGE); f.tex(P(436, 12), "−", color=ORANGE); f.vec(P(450, 12), "b", color=ORANGE); A(f, o, sub(a, b), None, color=RED); f.vec(P(300, 4), "a", color=RED); f.tex(P(316, 4), "−", color=RED); f.vec(P(332, 4), "b", color=RED)


@fig
def ex_skate(f):
    R = 115; disc(f, P(0, 0), R, "#e3f2fd"); f.seg(P(0, -R), P(0, R), w=2.6); f.open_arrow(P(0, 10), P(0, 24), color=INK)
    def sm(ps, n=14):
        out = []
        for i in range(len(ps) - 1):
            p0, p1, p2, p3 = ps[max(i - 1, 0)], ps[i], ps[i + 1], ps[min(i + 2, len(ps) - 1)]
            for j in range(n):
                t = j / n; out.append(P(*[.5 * (2 * p1[k] + (p2[k] - p0[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)]))
        return out + [P(*ps[-1])]
    l = sm([(0, -R), (-22, -80), (-28, -20), (-44, 30), (-26, 85), (0, R)]); r = sm([(0, -R), (38, -92), (42, -66), (58, -56), (40, -28), (66, 6), (88, 34), (74, 52), (34, 34), (22, 48), (26, 80), (0, R)])
    for p in (l, r): f.path(p); assert all(dist(P(0, 0), q) <= R + 1e-6 for q in p)
    f.open_arrow(l[36], l[40], color=BLUE); f.open_arrow(r[70], r[74], color=BLUE); f.tex(P(-58, 6), "*A*"); f.tex(P(13, -8), "*B*"); f.tex(P(74, -8), "*C*"); f.dot(P(0, -R)); f.dot(P(0, R)); f.tex(P(0, -R - 17), "*P*"); f.tex(P(0, R + 17), "*Q*")


@fig
def ex_park(f):
    R = 105; disc(f, P(0, 0), R, FILL_GREEN); f.seg(P(0, 0), P(R, 0), color=BLUE, w=3); f.path([P(*pol(R, i)) for i in range(0, 91, 3)], w=3.6); f.seg(P(0, R), P(0, 0), color=BLUE, w=3)
    for p, q in ((P(45, 0), P(66, 0)), (P(*pol(R, 42)), P(*pol(R, 48))), (P(0, 62), P(0, 40))): f.open_arrow(p, q, color=BLUE)
    for p, n, d in (((0, 0), "*O*", (-12, -12)), ((R, 0), "*P*", (16, 0)), ((0, R), "*Q*", (0, 17))): f.dot(P(*p)); f.tex(P(*add(p, d)), n)
    f.tex(P(50, -18), "1 km", size=16); close(2 + math.pi / 2, 3.571, "path", .001)


@fig
def ex_hexagon(f):
    a = 100; p = [(0, 0)]
    for i in range(6): p.append(add(p[-1], pol(a, 60 * i)))
    close(math.hypot(*p[6]), 0, "closed", 1e-9); close(math.hypot(*p[3]), 2 * a, "third", 1e-9); close(math.hypot(*p[2]), a * sqrt(3), "eighth", 1e-9); f.poly([P(*q) for q in p[:6]], color=INK, fill="#ffffff")
    for i in range(6): m = mul(add(p[i], p[i + 1]), .5); f.open_arrow(P(*m), P(*add(m, pol(8, 60 * i))), color=INK)
    A(f, p[0], p[3], "1000 m", color=RED, vec=False, side=38, at=.72); A(f, p[0], p[2], "866 m", color=BLUE, vec=False, side=-15, at=.48); f.seg(P(a, 0), P(a + 70, 0), color=GREY, dash="5 4", w=1.4); f.angle(P(a, 0), 0, 60, "60°", expect=60, r=24, lr=42)
    cen = (a / 2, a * sqrt(3) / 2)
    for i, n in enumerate(("*S*, 6", "1, 7", "2, 8", "3", "4", "5")): d = sub(p[i], cen); L = math.hypot(*d); f.dot(P(*p[i])); f.tex(P(*add(p[i], mul(d, 24 / L))), n, size=16)
    f.tex(P(a / 2, -20), "500 m", size=16)


@fig
def ex_slant(f):
    s = 46; axes(f, (0, 0), 4 * s, 3.4 * s, 40); v = (2 * s, 3 * s); p, q = 5 / sqrt(2), -1 / sqrt(2); close(p * p + q * q, 13, "size"); u, w = pol(1, 45), pol(1, -45); close(dist(P(*add(mul(u, p * s), mul(w, q * s))), P(*v)), 0, "adds up", 1e-9)
    f.seg(P(*pol(-40, 45)), P(*pol(4.6 * s, 45)), color=GREY, dash="5 4", w=1.6); f.seg(P(*pol(-70, -45)), P(*pol(2.2 * s, -45)), color=GREY, dash="5 4", w=1.6); A(f, (0, 0), mul(u, p * s), None, color=ORANGE); A(f, (0, 0), mul(w, q * s), None, color=GREEN); A(f, (0, 0), v, None)
    f.vec(P(2 * s + 4, 3 * s + 18), "A", color=BLUE)
    for h in (mul(u, p * s), mul(w, q * s)): f.seg(P(*v), P(*h), color=GREY, w=1.3, dash="3 3")
    right(f, P(*mul(u, p * s)), P(0, 0), P(*v)); f.tex(P(2.75 * s, 1.95 * s), "3.54", color=ORANGE, size=16, anchor="start"); f.tex(P(-38, 12), "0.71", color=GREEN, size=16, anchor="end"); f.tex(P(*add(pol(4.6 * s, 45), (8, 10))), "along *i* + *j*", size=16, anchor="start"); f.tex(P(*add(pol(2.2 * s, -45), (8, -8))), "along *i* − *j*", size=16, anchor="start")


@fig
def ex_aircraft(f):
    h = 230; d = h * tan(rad(15)); f.ground(P(-130, 0), P(130, 0)); f.seg(P(0, 0), P(-d, h), w=2); f.seg(P(0, 0), P(d, h), w=2); f.seg(P(0, 0), P(0, h), color=GREY, dash="5 4", w=1.6); f.seg(P(-110, h), P(120, h), color=BLUE, dash="7 5", w=1.8); f.arrow(P(90, h), P(128, h), color=BLUE, w=2)
    f.angle(P(0, 0), 75, 105, "", expect=30, r=60); f.tex(P(0, 84), "30°", halo=True); f.dot(P(0, 0)); f.tex(P(16, 14), "*O*"); f.dot(P(-d, h), color=RED); f.dot(P(d, h), color=RED); f.tex(P(-d, h + 18), "*A*"); f.tex(P(d, h + 18), "*B*"); f.dim(P(-112, 4), P(-112, h - 4), "3400 m", off=36)


# ---------------------------------------------------------------- tests
@fig
def test_vectors(f):
    s = 34; g = lambda x, y: P(x * s, y * s)
    for i in range(7): f.seg(g(i, 0), g(i, 5), color="#cfd8dc", w=1)
    for j in range(6): f.seg(g(0, j), g(6, j), color="#cfd8dc", w=1)
    A(f, g(1, 1), (4 * s, 1 * s), "A", side=-17); A(f, g(1, 1), (-1 * s, 3 * s), "B", color=ORANGE, side=-17); f.tex(g(3, -.6), "each square is 1 unit wide", size=16)


@fig
def test_path(f):
    s = 8; fn = flight(20, 50); T = 2 * 20 * sin(rad(50)) / 10; curve(f, fn, 0, T, s); f.ground(P(-10, 0), P(fn(T)[0] * s + 20, 0)); A(f, (0, 0), pol(50, 50), None, color=RED)
    for k, n, d in ((.14, "*P*", (-12, 10)), (.5, "*Q*", (0, 16)), (.8, "*S*", (14, 8))): p = P(*mul(fn(T * k), s)); f.dot(p); f.tex(add(p, d), n)


@fig
def test_vxvy(f):
    s = 4; f.arrow(P(-20, 0), P(90, 0), w=1.8, head=9); f.arrow(P(0, -130), P(0, 130), w=1.8, head=9); f.tex(P(98, 0), "*v*_{*x*} (m s^{−1})", anchor="start", size=16); f.tex(P(0, 144), "*v*_{*y*} (m s^{−1})", size=16)
    f.path([P(15 * s, 25 * s), P(15 * s, -25 * s)], w=3); f.open_arrow(P(15 * s, 40), P(15 * s, 24), color=BLUE)
    for v, n in ((25, "launch"), (-25, "landing")): f.dot(P(15 * s, v * s)); f.tex(P(15 * s + 12, v * s), n, size=16, anchor="start"); f.seg(P(0, v * s), P(15 * s, v * s), color=GREY, dash="4 4", w=1.3); f.tex(P(-10, v * s), str(v).replace("-", "−"), size=16, anchor="end")
    f.tex(P(15 * s + 12, -16), "15", size=16)


@fig
def test_slope(f):
    al = math.degrees(math.atan(.5)); be = 35; Incline(f, P(0, 0), al, 300, None); ang(f, P(0, 0), 0, al, "*α*", expect=al, r=30, lr=48); A(f, pol(0, 0), pol(100, al + be), None, color=RED); f.tex(P(30, 100), "*v*_0", color=RED); ang(f, P(0, 0), al, al + be, "*β*", expect=be, r=66, lr=84)      # beta is asked for, so it is not drawn true


@fig
def test_drop(f):
    """Horizontal throw on to a slope of 45 degrees, landing squarely: see the test question."""
    s = 7; t = 2; x, y = 20 * t, 5 * t * t; fn = lambda q: (20 * q, y - 5 * q * q); e = 45; b = P(x * s, 0); f.ground(P(-20, 0), P(x * s + 110, 0)); f.poly([P(x * s - 0, 0), P(x * s + 100, 0), P(x * s + 100, 100)], fill=FILL_GREY)
    rect(f, -40, 0, 0, y * s, FILL_GREY); f.path([P(*mul(fn(2 * i / 60), s)) for i in range(61)]); f.arrow(P(0, y * s), P(70, y * s), color=RED); f.tex(P(60, y * s + 18), "20 m s^{−1}", color=RED, size=16); close(10 * t / 20, tan(rad(e)), "square on")
    f.angle(b, 0, 45, "45°", expect=45, r=26, lr=46); f.tex(P(-20, y * s / 2), "*h*")


@fig
def test_tower(f):
    """Thrown level at 20 m/s from 40 m; a slope of 45 degrees starts 20 m away; the ball hits it squarely at (40, 20)."""
    s = 5; fn = lambda q: (20 * q, 40 - 5 * q * q); x, y = fn(2); close(y, x - 20, "on the slope"); close(10 * 2 / 20, 1, "45 degrees down"); f.ground(P(-30, 0), P(62 * s, 0)); f.poly([P(20 * s, 0), P(62 * s, 0), P(62 * s, 42 * s)], fill=FILL_GREY)
    rect(f, -30, 0, 0, 40 * s, FILL_GREY); f.path([P(*mul(fn(2 * i / 60), s)) for i in range(61)]); h = P(x * s, y * s); f.arrow(P(0, 40 * s), P(60, 40 * s), color=RED); f.tex(P(74, 40 * s + 4), "*v*", color=RED)
    f.right_angle(h, 135, 225) if hasattr(f, "right_angle") else f.path([add(h, pol(11, 135)), add(h, add(pol(11, 135), pol(11, 225))), add(h, pol(11, 225))], color=INK, w=1.5)
    f.dot(h); f.angle(P(20 * s, 0), 0, 45, "45°", expect=45, r=26, lr=46); f.dim(P(0, -24), P(20 * s, -24), "20 m", off=-14); f.dim(P(-46, 0), P(-46, 40 * s), "40 m", off=22)


@fig
def test_track(f):
    R = 70; L = 200; f.path([P(L, 0)] + [P(L + R * sin(i * math.pi / 30), R - R * cos(i * math.pi / 30)) for i in range(31)] + [P(0, 2 * R)] + [P(-R * sin(i * math.pi / 30), R + R * cos(i * math.pi / 30)) for i in range(31)] + [P(L, 0)], color=INK, w=3)
    f.open_arrow(P(90, 0), P(112, 0)); f.open_arrow(P(112, 2 * R), P(90, 2 * R)); f.dim(P(0, 18), P(L, 18), "100 m", off=15); f.seg(P(L, R), P(L + R * cos(rad(20)), R + R * sin(rad(20))), color=GREY, dash="5 4", w=1.5); f.dot(P(L, R)); f.tex(P(L + 26, R + 26), "35 m", size=16)
    for p, n, d in (((0, 0), "*A*", (0, -16)), ((L, 0), "*B*", (0, -16)), ((L, 2 * R), "*C*", (0, 16)), ((0, 2 * R), "*D*", (0, 16))): f.dot(P(*p)); f.tex(P(*add(p, d)), n)


@fig
def test_relative(f):
    s = 2.6; f.seg(P(-100, 0), P(150, 0), color=GREY, dash="5 4", w=1.4); f.seg(P(0, -20), P(0, 150), color=GREY, dash="5 4", w=1.4)
    f.dot(P(0, 0)); f.tex(P(-14, -14), "*A*"); A(f, (0, 0), (75, 0), "4 m s^{−1}", color=BLUE, side=-20, vec=False); f.dot(P(0, 50 * s)); f.tex(P(-16, 50 * s), "*B*"); A(f, (0, 50 * s), (0, -56), "3 m s^{−1}", color=ORANGE, side=44, vec=False); f.tex(P(-12, 25 * s - 24), "50 m", size=16, anchor="end")


for fn in FIGS:
    f = PhysFig("add" if fn.__name__ == "add_" else fn.__name__); fn(f); write(f, OUT)
print(len(FIGS), "figures")
