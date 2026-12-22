"""Figures for class 11 physics Ch 9, Mechanical Properties of Fluids. Streamlines round a ball and a wing are computed from the flow of an ideal
fluid, jets are parabolas, liquid surfaces are arcs that meet the wall at the stated angle; each label is asserted against the drawing."""
import os, sys, math, cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/9")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin = lambda a: math.sin(d2r(a))
cos = lambda a: math.cos(d2r(a))
WATER, OIL, HG, GLASS, BROWN = "#bbdefb", "#ffe082", "#b0bec5", "#78909c", "#6d4c41"
def mid(p, q): return mul(add(p, q), 0.5)
def rect(f, x, y, w, h, fill=WATER): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def pool(f, x, y, w, h, color=WATER): f.fill([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], color); f.seg(P(x, y + h), P(x + w, y + h), color=BLUE, w=2)
def walls(f, *ps): f.path(ps, color=INK, w=3)
def vessel(f, x, y, w, h, level, color=WATER): pool(f, x, y, w, level, color); walls(f, P(x, y + h), P(x, y), P(x + w, y), P(x + w, y + h))
def arc(c, r, a1, a2, n=40): return [along(c, a1 + (a2 - a1) * i / n, r) for i in range(n + 1)]
def chevron(f, ps, i, color=BLUE, size=8):
    a = dirto(ps[i - 1], ps[i + 1])
    for s in (1, -1): f.seg(along(ps[i], a + 180 + 28 * s, size), ps[i], color=color, w=1.8)
def smoothstep(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def pipe(f, mid_y, half, x1, x2, fill=WATER, n=80):
    """Pipe with centre line mid_y(x) and half-width half(x)."""
    xs = [x1 + (x2 - x1) * i / n for i in range(n + 1)]; up = [P(x, mid_y(x) + half(x)) for x in xs]; lo = [P(x, mid_y(x) - half(x)) for x in xs]
    f.fill(up + lo[::-1], fill); f.path(up, color=INK, w=2.6); f.path(lo, color=INK, w=2.6)
def curl(f, c, r, a0=0, sweep=300, color=BLUE):
    ps = [along(c, a0 + sweep * i / 30, r * (.35 + .65 * i / 30)) for i in range(31)]; f.path(ps, color=color, w=1.8); chevron(f, ps, 29, color, 6)


# ---------------------------------------------------------------- 9.1 to 9.5 fluids at rest
@fig
def normal_force(f):
    vessel(f, 0, 0, 260, 200, 170); c = P(130, 85); a = 20; s = 62; q = [along(c, a + 45 + 90 * k, s / math.sqrt(2)) for k in range(4)]; f.poly(q, fill=FILL_ORANGE)
    for k in range(4):
        p1, p2 = q[k], q[(k + 1) % 4]; n = dirto(p1, p2) - 90
        for t in (.25, .75): e = add(mul(p1, 1 - t), mul(p2, t)); f.arrow(along(e, n, 34), along(e, n, 2), color=RED, w=2.2, head=9)
        close(abs(math.cos(d2r(n - dirto(p1, p2)))), 0, "right angle", 1e-9)
    for y in (45, 105): f.arrow(P(26, y), P(2, y), color=RED, w=2.2, head=9); f.arrow(P(234, y), P(258, y), color=RED, w=2.2, head=9)
    for x in (60, 200): f.arrow(P(x, 26), P(x, 2), color=RED, w=2.2, head=9)


@fig
def wedge(f):
    th = 35; L = 170; A, B, C = P(0, 0), P(L * cos(th), 0), P(0, L * sin(th)); f.poly([A, B, C], fill=WATER); f.angle(B, 180 - th, 180, "θ", expect=th, r=40, lr=56, color=INK)
    m = mid(B, C); n = dirto(B, C) - 90; Fb = 100; f.arrow(along(m, n, 74), along(m, n, 3), color=RED); f.tex(along(m, n, 90), "*F*_b", color=RED)
    f.arrow(P(-74 * sin(th) / 1, C[1] / 2), P(-3, C[1] / 2), color=RED); f.tex(P(-74 * sin(th) - 16, C[1] / 2), "*F*_c", color=RED); f.arrow(P(B[0] / 2, -74 * cos(th)), P(B[0] / 2, -3), color=RED); f.tex(P(B[0] / 2 + 20, -56), "*F*_a", color=RED)
    close(cos(n) * Fb, Fb * sin(th), "level part", 1e-9); close(dist(A, C) / dist(B, C), sin(th), "side", 1e-9); f.tex(P(-16, 82), "*A*_c", size=16); f.tex(P(110, -13), "*A*_a", size=16); f.tex(add(m, (-34, 42)), "*A*_b", size=16)


@fig
def column(f):
    vessel(f, 0, 0, 260, 230, 205); rect(f, 90, 50, 80, 100, "#64b5f6"); p1, mg, p2 = 20, 24, 44; close(p1 + mg, p2, 'block in balance', 1e-9); f.arrow(P(130, 152 + p1), P(130, 152), color=RED); f.arrow(P(130, 48 - p2), P(130, 48), color=RED); f.arrow(P(130, 100 + mg / 2), P(130, 100 - mg / 2), color=INK); f.tex(P(120, 90), "*mg*", anchor="end")
    f.tex(P(142, 168), "*P*_1*A*", color=RED, anchor="start"); f.tex(P(142, 22), "*P*_2*A*", color=RED, anchor="start"); f.dim(P(222, 50), P(222, 150), "*h*", off=-14)
    for y in (70, 130): L = p1 + mg * (150 - y) / 100; f.arrow(P(173 + L, y), P(173, y), color=GREY, w=1.8, head=8); f.arrow(P(87 - L, y), P(87, y), color=GREY, w=1.8, head=8)      # grows with the depth, by the same rule as P1A and P2A
    f.tex(P(102, 138), "1", size=15); f.tex(P(102, 62), "2", size=15)


@fig
def paradox(f):
    h = 110; W = lambda *ps: f.fill(ps, WATER); W(P(-10, 0), P(400, 0), P(400, -26), P(-10, -26)); L, R = [], []
    shapes = [((20, 50), (20, 50)), ((120, 170), (90, 200)), ((250, 350), (280, 320))]      # (bottom), (top)
    top = 140; edge = [P(-10, 0)]
    for (b1, b2), (t1, t2) in shapes:
        at = lambda b, t, y: b + (t - b) * y / top; W(P(b1, 0), P(b2, 0), P(at(b2, t2, h), h), P(at(b1, t1, h), h)); f.seg(P(at(b1, t1, h), h), P(at(b2, t2, h), h), color=BLUE); edge += [P(b1, 0), P(t1, top)]; f.path(edge, color=INK, w=3); edge = [P(t2, top), P(b2, 0)]
    f.path(edge + [P(400, 0), P(400, -26), P(-10, -26), P(-10, 0)], color=INK, w=3); f.seg(P(-10, h), P(400, h), color=GREY, dash="5 4", w=1.4)
    for x, s in ((35, "A"), (145, "B"), (300, "C")): f.tex(P(x, 156), s, bold=True); f.dot(P(x, -13))


@fig
def gauges(f):
    # (a) barometer
    k = 2.1; h = 76 * k; pool(f, -70, 0, 140, 34, HG); walls(f, P(-70, 52), P(-70, 0), P(70, 0), P(70, 52)); f.fill([P(-10, 10), P(10, 10), P(10, 34 + h), P(-10, 34 + h)], HG); f.seg(P(-10, 34 + h), P(10, 34 + h), color=INK); f.path([P(-10, 10), P(-10, 226), P(10, 226), P(10, 10)], color=GLASS, w=2.6)
    f.dim(P(30, 34), P(30, 34 + h), "76 cm", off=-28); f.tex(P(-20, 210), "nearly empty", size=15, anchor="end"); f.dot(P(0, 214)); f.tex(P(16, 220), "A", bold=True, size=15, anchor="start"); f.dot(P(0, 34)); f.tex(P(-20, 46), "B", bold=True, size=15); f.dot(P(-46, 34)); f.tex(P(-54, 20), "C", bold=True, size=15)
    f.arrow(P(52, 84), P(52, 38), color=RED, w=2.2); f.tex(P(62, 72), "*P*_0", color=RED, anchor="start"); close(h / k, 76, "column"); f.tex(P(0, -20), "(a) barometer", size=16)
    # (b) manometer
    x = 250; f.circle(P(x - 95, 160), 38, color=INK, w=2.6); f.tex(P(x - 95, 160), "gas, *P*", size=16); w = 20; y1, y2 = 70, 150
    f.fill([P(x, y1), P(x + w, y1), P(x + w, 40)] + arc(P(x + 40, 40), 20, 180, 360) + [P(x + 60, y2), P(x + 80, y2), P(x + 80, 40)] + arc(P(x + 40, 40), 40, 360, 180) + [P(x, y1)], HG)
    f.path([P(x - 57, 170), P(x + w, 170), P(x + w, 40)] + arc(P(x + 40, 40), 20, 180, 360) + [P(x + 60, 200)], color=GLASS, w=2.6); f.path([P(x - 57, 150), P(x, 150), P(x, 40)] + arc(P(x + 40, 40), 40, 180, 360) + [P(x + 80, 200)], color=GLASS, w=2.6)
    f.seg(P(x, y1), P(x + w, y1), color=INK); f.seg(P(x + 60, y2), P(x + 80, y2), color=INK); f.seg(P(x + w, y1), P(x + 104, y1), color=GREY, dash="5 4", w=1.4); f.dim(P(x + 98, y1), P(x + 98, y2), "*h*", off=-14); f.dot(P(x + 10, y1)); f.tex(P(x - 12, y1), "A", bold=True, size=15); f.dot(P(x + 70, y1)); f.tex(P(x + 90, y1 - 14), "B", bold=True, size=15)
    f.arrow(P(x + 70, 226), P(x + 70, 192), color=RED, w=2.2); f.tex(P(x + 84, 218), "*P*_0", color=RED, anchor="start"); f.tex(P(x + 20, -20), "(b) open-tube manometer", size=16)


@fig
def hydraulic(f):
    f.fill([P(0, 0), P(330, 0), P(330, 80), P(190, 80), P(190, 30), P(50, 30), P(50, 100), P(0, 100)], OIL); walls(f, P(0, 150), P(0, 0), P(330, 0), P(330, 150)); walls(f, P(50, 150), P(50, 30), P(190, 30), P(190, 150)); rect(f, 1, 100, 48, 14, FILL_GREY); rect(f, 191, 80, 138, 14, FILL_GREY)
    F1 = 25; F2 = F1 * 138 / 48; close(F2 / F1, 138 / 48, "force grows like the drawn piston width", 1e-9); f.arrow(P(15, 116 + F1), P(15, 116), color=RED); f.tex(P(22, 130), "*F*_1", color=RED, anchor="start"); f.arrow(P(260, 78 - F2), P(260, 78), color=RED); f.tex(P(276, 42), "*F*_2", color=RED, anchor="start"); f.block(P(260, 94), 70, 34, label="load"); f.tex(P(-10, 107), "*A*_1", anchor="end", size=16); f.tex(P(342, 87), "*A*_2", anchor="start", size=16)


@fig
def buoyancy(f):
    vessel(f, 0, 0, 230, 200, 180); rect(f, 75, 50, 80, 80, FILL_ORANGE); d = .55; t, b = 50 * d, 130 * d
    for x in (92, 115, 138): f.arrow(P(x, 131 + t), P(x, 132), color=RED, w=2.2, head=9); f.arrow(P(x, 48 - 16 - 130 * .22), P(x, 48), color=RED, w=2.8, head=10)
    for y in (70, 110): L = 16 + (180 - y) * .22; f.arrow(P(74 - L, y), P(73, y), color=GREY, w=1.8, head=8); f.arrow(P(156 + L, y), P(157, y), color=GREY, w=1.8, head=8)
    f.tex(P(115, 90), "volume *V*", size=16); f.tex(P(244, 150), "smaller pressure", anchor="start", size=16); f.tex(P(244, 30), "larger pressure", anchor="start", size=16)


# ---------------------------------------------------------------- 9.6 to 9.8 flow
@fig
def streamlines(f):
    half = lambda x: 62 - 34 * smoothstep((x - 90) / 150); pipe(f, lambda x: 0, half, 0, 340)
    for t in (-.75, -.45, -.15, .15, .45, .75):
        ps = [P(x, t * half(x)) for x in range(0, 341, 5)]; f.path(ps, color=BLUE, w=1.8); chevron(f, ps, 11); chevron(f, ps, 60)
    for x, s in ((40, "R"), (290, "Q")): f.seg(P(x, -half(x)), P(x, half(x)), color=RED, dash="5 4"); f.tex(P(x, half(x) + 16), s, bold=True, color=RED)
    f.tex(P(-10, 0), "wide: slow", anchor="end", size=16); f.tex(P(350, 0), "narrow: fast", anchor="start", size=16)


@fig
def laminar_turbulent(f):
    for i in range(6): ps = [P(x, 12 + 22 * i) for x in range(0, 151, 10)]; f.path(ps, color=BLUE, w=2); chevron(f, ps, 9)
    f.tex(P(75, -22), "(a) laminar", size=16); x0 = 250
    for s in (1, -1):
        for i in range(3):
            y0 = 9 + 20 * i; ps = [P(x0 + x, 67 + s * (y0 + (44 - 8 * i) * smoothstep((x - 40) / 60))) for x in range(0, 211, 10)]; f.path(ps, color=BLUE, w=2); chevron(f, ps, 3)
        for cx, cy, r, a in ((132, 14, 11, 0), (166, 26, 10, 90), (192, 10, 9, 200)): curl(f, P(x0 + cx, 67 + s * cy), r, a, 300 * s)
    rect(f, x0 + 98, 29, 10, 76, FILL_GREY); f.tex(P(x0 + 105, -22), "(b) turbulent behind the plate", size=16)


def bern_y(x): return 40 + 90 * smoothstep((x - 90) / 170)
def bern_h(x): return 34 - 15 * smoothstep((x - 90) / 170)
@fig
def bernoulli(f):
    pipe(f, bern_y, bern_h, 0, 360); A1, A2 = bern_h(0), bern_h(360); d1 = 34; d2 = d1 * A1 / A2; close(d1 * A1, d2 * A2, "equal volumes")
    f.poly([P(2, 40 - A1), P(2 + d1, 40 - A1), P(2 + d1, 40 + A1), P(2, 40 + A1)], fill="#64b5f6"); f.poly([P(298, 130 - A2), P(298 + d2, 130 - A2), P(298 + d2, 130 + A2), P(298, 130 + A2)], fill="#64b5f6"); close(bern_h(298), A2, "level end", 1e-6)
    f.arrow(P(-52, 40), P(0, 40), color=RED); f.tex(P(-64, 40), "*P*_1", color=RED, anchor="end"); f.arrow(P(298 + d2 + 54, 130), P(298 + d2 + 2, 130), color=RED); f.tex(P(298 + d2 + 64, 130), "*P*_2", color=RED, anchor="start")
    f.open_arrow(P(50, 40), P(80, 40)); f.tex(P(66, 56), "*v*_1", color=GREEN, size=16); f.open_arrow(P(238, bern_y(238)), P(290, 130)); f.tex(P(250, 158), "*v*_2", color=GREEN, size=16); f.tex(P(20, 88), "*v*_1Δ*t*", size=15); f.tex(P(298 + d2 / 2, 164), "*v*_2Δ*t*", size=15)
    f.seg(P(-20, -50), P(400, -50), color=GREY, w=1.6); f.dim(P(140, -50), P(140, 40), "", off=0); f.seg(P(38, 40), P(146, 40), color=GREY, dash="4 4", w=1.3); f.tex(P(154, -14), "*h*_1", anchor="start"); f.dim(P(330, -50), P(330, 110), "", off=0); f.tex(P(342, 20), "*h*_2", anchor="start"); f.tex(P(20, 22), "*A*_1", size=15); f.tex(P(298 + d2 / 2, 130), "*A*_2", size=15)


def tank(f, w, H, hole, level): pool(f, 0, 0, w, level); walls(f, P(0, level + 28), P(0, 0), P(w, 0), P(w, hole - 5)); walls(f, P(w, hole + 5), P(w, level + 28))
@fig
def torricelli(f):
    tank(f, 170, 0, 70, 200); v = .62; h = 130; jet = [P(170 + 2 * math.sqrt(h * y), 70 - y) for y in range(0, 71, 2)]; close(jet[-1][0] - 170, 2 * math.sqrt(130 * 70), "range"); f.path(jet, color=BLUE, w=6); f.seg(P(-20, 0), P(400, 0), color=INK, w=2)
    f.dot(P(80, 200)); f.tex(P(64, 214), "2", bold=True, size=16); f.dot(P(172, 70)); f.tex(P(186, 88), "1", bold=True, size=16); f.dim(P(130, 70), P(130, 200), "*h*", off=14); f.seg(P(120, 70), P(168, 70), color=GREY, dash="4 4", w=1.4); f.open_arrow(P(196, 108), P(256, 108)); f.tex(P(272, 110), "*v*_1", color=GREEN); f.tex(P(85, 222), "*P*_0", color=RED, anchor="start"); f.tex(P(214, 52), "*P*_0", color=RED, anchor="end", size=16)


def ball_line(c, a, k, x):
    g = lambda y: y * (1 - a * a / (x * x + y * y)) + k * math.log(math.hypot(x, y) / a) - c; s = 1 if c > 0 else -1; y = s * 6 * a; lim = math.sqrt(a * a - x * x) if abs(x) < a else -6 * a
    step = -s * a / 50
    while g(y) * s > 0: y += step
    lo, hi = y, y - step
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (lo, m) if g(m) * s > 0 else (m, hi)
    return (lo + hi) / 2
@fig
def balls(f):
    a = 30
    for x0, k, name in ((0, 0, "(a) no spin"), (330, .7 * a, "(b) with spin")):
        for c in [q * 16 for q in (-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6)]:
            ps = [P(x0 + x, ball_line(c + (0 if k == 0 else 12), a, k, x)) for x in range(115, -116, -5)] if c + (0 if k == 0 else 12) != 0 else []
            if ps and max(abs(p[1]) for p in ps) < 125: f.path(ps, color=BLUE, w=1.7); chevron(f, ps, 5, size=7); chevron(f, ps, 41, size=7)
        f.ball(P(x0, 0), a, fill=FILL_ORANGE); f.tex(P(x0, -132), name, size=16)
        if k:
            up = [ball_line(c, a, k, 0) for c in (12 + 16, 12 + 32)]; dn = [ball_line(c, a, k, 0) for c in (12 - 32, 12 - 48)]; assert up[1] - up[0] < dn[0] - dn[1], "closer lines above"
            ps = arc(P(x0, 0), 18, 20, 300); f.path(ps, color=GREEN, w=2.2); chevron(f, ps, 38, GREEN); f.arrow(P(x0, a + 2), P(x0, a + 62), color=RED); f.tex(P(x0 + 12, a + 74), "lift", color=RED, anchor="start")
    f.arrow(P(145, 0), P(195, 0), color=GREEN, w=2.2); f.tex(P(166, 18), "ball moves", color=GREEN, size=15); f.tex(P(166, -20), "air past it", color=BLUE, size=15); f.arrow(P(195, -36), P(145, -36), color=BLUE, w=2.2)


@fig
def wing(f):
    mu = complex(-.10, .16); R = abs(1 - mu); beta = math.asin(mu.imag / R); al = d2r(5); S = 62; G = 4 * math.pi * R * math.sin(al + beta)
    dw = lambda z: cmath.exp(-1j * al) - cmath.exp(1j * al) * R * R / (z - mu) ** 2 + 1j * G / (2 * math.pi) / (z - mu); J = lambda z: z + 1 / z; inv = lambda z: (z + cmath.sqrt(z - 2) * cmath.sqrt(z + 2)) / 2
    vel = lambda z: dw(z) / (1 - 1 / z ** 2); rot = cmath.exp(-1j * al); pic = lambda z: P(S * (J(z) * rot).real, S * (J(z) * rot).imag)
    top, bot = mu + R * 1.02 * cmath.exp(1j * 1.6), mu + R * 1.02 * cmath.exp(-1j * 1.5); assert abs(vel(top)) > 1.15 * abs(vel(bot)), "faster above"
    for j in range(-6, 8):
        z = inv(complex(-3.4, j * .30 + .0) * cmath.exp(1j * al)); ps = [pic(z)]
        for _ in range(900):
            d = dw(z).conjugate() / abs(1 - 1 / z ** 2) ** 2; z += d / abs(d * (1 - 1 / z ** 2)) * .012 if abs(1 - 1 / z ** 2) > .05 else .01; ps.append(pic(z))
            if ps[-1][0] > 3.3 * S: break
        if any(abs(inv(complex(*mul(p, 1 / S)) * cmath.exp(1j * al)) - mu) < R * .995 for p in ps[::8]): continue
        f.path(ps[::6], color=BLUE, w=1.7); q = ps[::6]; chevron(f, q, 6, size=7); chevron(f, q, len(q) - 8, size=7)
    f.fill([pic(mu + R * cmath.exp(1j * 2 * math.pi * i / 90)) for i in range(90)], FILL_ORANGE); f.path([pic(mu + R * cmath.exp(1j * 2 * math.pi * i / 90)) for i in range(91)], color=INK, w=2)
    f.arrow(P(-20, 28), P(-20, 92), color=RED); f.tex(P(-8, 96), "lift", color=RED, anchor="start", halo=True); f.tex(P(-10, 166), "faster air, lower pressure", size=16); f.tex(P(-10, -146), "slower air, higher pressure", size=16)


@fig
def shear_flow(f):
    w, h, dx = 150, 80, 44; f.fill([P(0, 0), P(w, 0), P(w + dx, h), P(dx, h)], WATER); f.seg(P(0, 0), P(0, h), color=GREY, dash="5 4"); f.seg(P(w, 0), P(w, h), color=GREY, dash="5 4"); f.seg(P(0, 0), P(dx, h), color=BLUE); f.seg(P(w, 0), P(w + dx, h), color=BLUE)
    f.seg(P(-30, h), P(330, h), w=4); f.seg(P(-30, 0), P(330, 0), w=4); f.arrow(P(230, h + 22), P(290, h + 22), color=RED); f.tex(P(304, h + 22), "*F*", color=RED, anchor="start"); f.tex(P(dx / 2, h + 18), "*v*Δ*t*", size=16); f.dim(P(-44, 0), P(-44, h), "*l*", off=12)
    for i in range(1, 6): y = h * i / 6; f.arrow(P(236, y), P(236 + 80 * i / 6, y), color=GREEN, w=2, head=8)
    f.seg(P(236, 0), P(236, h), color=GREY, w=1.3); f.seg(P(236, 0), P(236 + 80, h), color=GREY, dash="4 4", w=1.3); f.tex(P(150, -20), "(a) between two plates", size=16)
    x0, r, L = 430, 46, 92; f.seg(P(x0 - 10, h / 2 + r), P(x0 + 150, h / 2 + r), w=4); f.seg(P(x0 - 10, h / 2 - r), P(x0 + 150, h / 2 - r), w=4); prof = lambda y: L * (1 - (y / r) ** 2); f.path([P(x0 + prof(y), h / 2 + y) for y in range(-r, r + 1, 2)], color=GREY, w=1.5, dash="4 4")
    for y in (-30, -15, 0, 15, 30): f.arrow(P(x0, h / 2 + y), P(x0 + prof(y), h / 2 + y), color=GREEN, w=2, head=8)
    f.seg(P(x0, h / 2 - r), P(x0, h / 2 + r), color=GREY, w=1.3); f.tex(P(x0 + 70, -24), "(b) in a pipe", size=16)


@fig
def film_block(f):
    f.fill([P(20, 0), P(120, 0), P(120, 8), P(20, 8)], OIL); f.block(P(70, 8), 100, 40, label="block"); f.path([P(-10, 0), P(220, 0), P(220, -120)], color=INK, w=2.6); f.pulley(P(238, 12), 16, P(220, 0)); f.rope(P(120, 28), P(238, 28)); f.rope(P(254, 12), P(254, -60)); f.ball(P(254, -73), 13); f.tex(P(276, -73), "0.010 kg", anchor="start"); f.tex(P(10, -20), "liquid film, 0.30 mm", anchor="start", size=16); f.seg(P(50, -12), P(60, 3), color=GREY, w=1.3); f.open_arrow(P(140, 48), P(190, 48)); f.tex(P(165, 64), "*v*", color=GREEN)


@fig
def terminal(f):
    c = P(0, 90); f.fill([P(-60, 0), P(60, 0), P(60, 200), P(-60, 200)], OIL); walls(f, P(-60, 215), P(-60, 0), P(60, 0), P(60, 215)); W, U, D = 84, 32, 52; close(U + D, W, "balance"); f.ball(c, 12, fill=FILL_GREY)
    fbd(f, c, [Force("*W*", W, 270, side=18, off=-6), Force("*U*", U, 90, start=P(-6, 102), color=BLUE, side=14, off=-4), Force("*F*", D, 90, start=P(6, 102), color=ORANGE, side=-14, off=-4)], .85); f.open_arrow(P(36, 110), P(36, 70)); f.tex(P(48, 90), "*v*_t", color=GREEN)
    g = Graph(f, P(150, 20), 210, 150, (0, 5), (0, 1.2)); g.axes("*t*", "*v*"); fn = lambda t: 1 - math.exp(-1.2 * t); g.curve(fn, 0, 4.8); g.hline(1, 0, 5); g.ytick(1, "*v*_t"); g.curve(lambda t: 1.2 * t, 0, .8, color=RED, dash="5 4", w=1.8); close(slope(fn, 0), 1.2, "start slope", 1e-4)


# ---------------------------------------------------------------- 9.9 to 9.12 surfaces
@fig
def surface(f):
    pool(f, 0, 0, 440, 140); c = P(90, 62); r = 11
    for k in range(6): q = along(c, 60 * k + 30, 40); f.ball(q, r, fill="#64b5f6"); f.arrow(along(c, 60 * k + 30, 13), along(c, 60 * k + 30, 27), color=RED, w=2, head=7)
    f.ball(c, r, fill=FILL_ORANGE); f.tex(P(90, -18), "inside: no net pull", size=16); c = P(325, 129); assert c[1] + r == 140
    for a in (180, 240, 300, 0): f.ball(along(c, a, 40), r, fill="#64b5f6"); f.arrow(along(c, a, 13), along(c, a, 27), color=RED, w=2, head=7)
    f.ball(c, r, fill=FILL_ORANGE); f.tex(P(325, -18), "at the surface: fewer neighbours", size=16)


@fig
def slider(f):
    l, d = 130, 34; f.fill([P(0, 0), P(120, 0), P(120, l), P(0, l)], WATER); f.fill([P(120, 0), P(120 + d, 0), P(120 + d, l), P(120, l)], "#e3f2fd"); f.path([P(230, 0), P(0, 0), P(0, l), P(230, l)], color=BROWN, w=4); f.seg(P(120, -8), P(120, l + 8), color=GREY, dash="5 4", w=2); f.seg(P(120 + d, -8), P(120 + d, l + 8), color=BROWN, w=5)
    f.arrow(P(120 + d + 2, l / 2), P(120 + d + 56, l / 2), color=RED); f.tex(P(120 + d + 70, l / 2), "*F*", color=RED, anchor="start"); f.dim(P(-20, 0), P(-20, l), "*l*", off=13); f.dim(P(120, l + 22), P(120 + d, l + 22), "*d*", off=13); f.tex(P(60, l / 2), "film", size=16)
    x = 330; f.fill([P(x, 20), P(x + 120, 20), P(x + 120, 44), P(x, 44)], WATER); f.seg(P(x, 44), P(x + 120, 44), color=BLUE); f.seg(P(x, 20), P(x + 120, 20), color=BLUE); f.ball(P(x + 132, 32), 13, fill="#a1887f"); f.arrow(P(x + 118, 44), P(x + 76, 44), color=ORANGE, w=2.2); f.arrow(P(x + 118, 20), P(x + 76, 20), color=ORANGE, w=2.2); f.tex(P(x + 60, 62), "*Sl*", color=ORANGE); f.tex(P(x + 60, 2), "*Sl*", color=ORANGE); f.tex(P(x + 70, 100), "seen from the edge: two surfaces", size=16)


def drop_shape(c, w, th, n=50):
    """Arc over the base c ± w/2 that meets the base at the angle th inside the liquid."""
    r = w / 2 / sin(th); m = add(c, (0, -r * cos(th))); a = 90 - th; return arc(m, r, a, 180 - a, n)
@fig
def contact(f):
    for x0, th, w, name in ((0, 125, 86, "water on a lotus leaf"), (300, 40, 130, "water on clean plastic")):
        c = P(x0, 0); d = drop_shape(c, w, th); f.fill(d, WATER); f.path(d, color=BLUE, w=2.2); f.seg(P(x0 - 125, 0), P(x0 + 125, 0), w=2.6); L = d[-1]; close(L[0], x0 - w / 2, "left end", 1e-6); t = dirto(d[-1], d[-2]); close(t, th, "tangent", 4)
        for a, s, off in ((th, "*S*_{la}", 16), (180, "*S*_{sa}", 20), (0, "*S*_{sl}", -4)):
            tip = along(L, a, 62); f.arrow(L, tip, color=RED, w=2.2, head=9); f.tex(add(tip, (0, -16)) if a in (0, 180) else along(tip, a, 14), s, color=RED, size=16)
        f.angle(L, 0, th, "θ", expect=th, r=20, lr=33, color=INK); f.tex(P(x0, -44), name, size=16)


@fig
def wall_angle(f):
    for x0, th, col, name in ((0, 25, WATER, "water, θ < 90°"), (230, 140, HG, "mercury, θ > 90°")):
        r = 60; s = 1 if th < 90 else -1; a = 90 - th      # surface leaves the wall at th from the wall, measured inside the liquid
        fn = lambda x: 80 + s * 60 * abs(cos(th)) * math.exp(-x / (60 * sin(th))); close(math.degrees(math.atan2(1, -slope(fn, .001))) if s > 0 else 180 - math.degrees(math.atan2(1, slope(fn, .001))), th, "contact angle", .02)
        top = [P(x0 + x, fn(x)) for x in range(0, 151, 3)]; f.fill([P(x0, 0)] + top + [P(x0 + 150, 0)], col); f.path(top, color=INK, w=2); f.fill([P(x0 - 16, 0), P(x0, 0), P(x0, 170), P(x0 - 16, 170)], "#cfd8dc"); f.seg(P(x0, 0), P(x0, 170), color=GLASS, w=2.6)
        c = P(x0, fn(0)); f.line(c, th - 90, -30 if s < 0 else 0, 70, color=RED, dash="5 4", w=1.8); f.angle(c, 270, 270 + th, "θ", expect=th, r=24, lr=38, color=INK); f.tex(P(x0 + 70, -18), name, size=16)
    f.tex(P(-24, 150), "glass", size=15, anchor="end")


@fig
def drops(f):
    r = 44
    for x, k, s in ((0, "drop", "(a) drop: 1 surface"), (180, "cav", "(b) air bubble in liquid: 1"), (380, "bub", "(c) soap bubble: 2")):
        c = P(x, 0)
        if k == "cav": f.fill(arc(c, 72, 0, 360), WATER); f.ball(c, r, fill="#ffffff")
        else: f.ball(c, r, fill=WATER)
        if k == "bub": f.ball(c, r - 8, fill="#ffffff")
        f.arrow(c, along(c, 205, r - (4 if k == "bub" else 0)), color=GREY, w=1.6, head=7); f.tex(add(c, (-14, 6)), "*r*", size=16); f.tex(add(c, (14, 10)), "*P*_i", color=RED, size=16); f.tex(P(x, 60), "*P*_o", color=RED, size=16); f.tex(P(x, -90), s, size=15)


@fig
def half_drop(f):
    r = 70; f.fill(arc(P(0, 0), r, 90, 270), WATER); f.path(arc(P(0, 0), r, 90, 270), color=BLUE, w=2.4); f.path([P(12 * math.cos(t / 20 * math.pi), r * math.sin(t / 20 * math.pi)) for t in range(41)], color=BLUE, w=1.8)
    for y in (-44, -22, 0, 22, 44): f.arrow(P(56, y), P(14, y), color=RED, w=2, head=8)
    for y in (r, -r): f.arrow(P(0, y), P(56, y), color=ORANGE, w=2.6)
    f.tex(P(66, 0), "(*P*_i − *P*_o) × π*r*^2", color=RED, anchor="start"); f.tex(P(66, r), "*S* × 2π*r*", color=ORANGE, anchor="start"); f.arrow(P(-4, 0), along(P(0, 0), 150, r), color=GREY, w=1.6, head=7); f.tex(P(-30, 32), "*r*", size=16)


@fig
def capillary(f):
    pool(f, 0, 0, 200, 60); walls(f, P(0, 90), P(0, 0), P(200, 0), P(200, 90)); h = 110; a = 13; f.fill([P(100 - a, 18), P(100 + a, 18), P(100 + a, 60 + h), P(100 - a, 60 + h)], WATER); m = arc(P(100, 60 + h + a), a, 180, 360); f.fill([P(100 - a, 60 + h)] + m + [P(100 + a, 60 + h)], WATER); f.path(m, color=BLUE, w=2)
    for s in (1, -1): f.seg(P(100 + s * a, 18), P(100 + s * a, 210), color=GLASS, w=3)
    f.dim(P(132, 60), P(132, 60 + h), "*h*", off=-13); f.dot(P(100, 60 + h - 10)); f.tex(P(78, 60 + h - 10), "C", bold=True, size=15); f.dot(P(100, 60)); f.tex(P(76, 72), "B", bold=True, size=15); f.dot(P(36, 60)); f.tex(P(36, 74), "A", bold=True, size=15); f.tex(P(100, -20), "(a) the column", size=16)
    x, A, th = 340, 60, 35; R = A / cos(th); c = P(x, 150); men = arc(c, R, 180 + th, 360 - th); close(men[0][0], x - A, "wall", 1e-6); f.fill([P(x - A, 20)] + men + [P(x + A, 20)], WATER); f.path(men, color=BLUE, w=2.4)
    for s in (1, -1): f.seg(P(x + s * A, 20), P(x + s * A, 180), color=GLASS, w=5)
    e = men[-1]; f.seg(c, e, color=GREY, dash="5 4", w=1.6); f.seg(c, P(x + A, 150), color=GREY, dash="5 4", w=1.6); f.dot(c); f.tex(add(mid(c, e), (-6, -13)), "*r*", size=16); f.tex(P(x + 32, 162), "*a*", size=16); f.angle(c, 360 - th, 360, "θ", expect=th, r=24, lr=37, color=INK); f.line(e, 270 - th, 0, 52, color=RED, dash="5 4", w=1.8); f.angle(e, 270 - th, 270, "θ", expect=th, r=26, lr=40, color=INK); f.tex(P(x, -20), "(b) the top, enlarged", size=16)


# ---------------------------------------------------------------- Going further
@fig
def accel_tank(f):
    L, d, th = 220, 80, 20; k = L / 2 * math.tan(d2r(th)); f.fill([P(0, 0), P(L, 0), P(L, d - k), P(0, d + k)], WATER); f.seg(P(0, d + k), P(L, d - k), color=BLUE); close(dirto(P(L, d - k), P(0, d + k)), 180 - th, "tilt", 1e-6); f.seg(P(0, d), P(L, d), color=GREY, dash="5 4", w=1.5); walls(f, P(0, 150), P(0, 0), P(L, 0), P(L, 150)); f.angle(P(L / 2, d), 180 - th, 180, "θ", expect=th, r=60, lr=74, color=INK)
    for x in (36, L - 36): f.ball(P(x, -14), 12, fill=FILL_GREY)
    f.ground(P(-30, -28), P(L + 60, -28)); f.open_arrow(P(L + 14, 60), P(L + 64, 60)); f.tex(P(L + 78, 60), "*a*", color=GREEN, anchor="start"); f.dot(P(16, 14)); f.dot(P(L - 16, 14)); f.tex(P(30, 26), "1", size=15); f.tex(P(L - 30, 26), "2", size=15)


@fig
def spin_tank(f):
    R, d, e = 70, 90, 80; fn = lambda x: d - e / 2 + e * (x / R) ** 2; s = [P(x, fn(x)) for x in range(-R, R + 1, 2)]; f.fill([P(-R, 0)] + s + [P(R, 0)], WATER); f.path(s, color=BLUE); walls(f, P(-R, 160), P(-R, 0), P(R, 0), P(R, 160)); f.seg(P(0, -10), P(0, 176), color=GREY, dash="8 4 2 4", w=1.4); f.seg(P(-R, d), P(R + 26, d), color=GREY, dash="5 4", w=1.4)
    close(2 * math.pi * area(lambda x: x * fn(abs(x)), 0, R), math.pi * R * R * d, "same volume", 1e-3); f.dim(P(R + 16, fn(0)), P(R + 16, fn(R)), "", off=0); f.seg(P(0, fn(0)), P(R + 22, fn(0)), color=GREY, dash="5 4", w=1.2); f.seg(P(R, fn(R)), P(R + 22, fn(R)), color=GREY, dash="5 4", w=1.2); f.tex(P(R + 32, 74), "*H*", anchor="start"); ps = [P(26 * math.cos(d2r(t)), 176 + 8 * math.sin(d2r(t))) for t in range(200, 481, 8)]; f.path(ps, color=GREEN, w=2.2); chevron(f, ps, len(ps) - 2, GREEN); f.tex(P(40, 182), "ω", color=GREEN)


@fig
def dam(f):
    H = 150; pool(f, -170, 0, 170, H); f.poly([P(0, 0), P(60, 0), P(26, 168), P(0, 168)], fill=FILL_GREY); f.ground(P(-170, 0), P(90, 0))
    for i in range(1, 6): y = H * (1 - i / 5); f.arrow(P(-14 * i - 4, y + 4), P(-3, y + 4), color=RED, w=2, head=8)
    f.seg(P(-3, H), P(-78, 0), color=RED, dash="4 4", w=1.3); f.dim(P(-150, 0), P(-150, H), "*H*", off=-14); y = H / 3; f.arrow(P(1, y), P(100, y), color=INK); f.dot(P(1, y)); f.tex(P(108, y), "½ρ*gbH*^2", anchor="start"); f.dim(P(80, 0), P(80, y), "", off=0); f.tex(P(90, 22), "*H*/3", size=15, anchor="start"); g = lambda y: H - y; close(area(lambda y: y * g(y), 0, H) / area(g, 0, H), H / 3, "centre of the push", 1e-4)


def ven(f, x0=0, tubes=True, h1=78, h2=30, arrows=True):
    half = lambda x: 34 - 17 * (smoothstep((x - 90) / 50) - smoothstep((x - 220) / 50)); pipe(f, lambda x: 0, lambda x: half(x - x0), x0, x0 + 320)
    for x, h in ((50, h1), (180, h2)):
        X = x0 + x; y = half(x); f.fill([P(X - 7, y - 3), P(X + 7, y - 3), P(X + 7, y + h), P(X - 7, y + h)], WATER); f.seg(P(X - 7, y + h), P(X + 7, y + h), color=BLUE)
        for s in (1, -1): f.seg(P(X + 7 * s, y), P(X + 7 * s, 140), w=2.6)
    return half
@fig
def venturi(f):
    half = ven(f); h1, h2 = 34 + 78, 17 + 30; f.dim(P(110, h2), P(110, h1), "*h*", off=-12); f.seg(P(110, h2), P(173, h2), color=GREY, dash="4 4", w=1.3); f.seg(P(57, h1), P(116, h1), color=GREY, dash="4 4", w=1.3)
    f.open_arrow(P(34, 0), P(64, 0)); f.tex(P(78, 0), "*v*_1", color=GREEN, anchor="start"); f.open_arrow(P(150, 0), P(200, 0)); f.tex(P(210, 0), "*v*_2", color=GREEN, anchor="start"); f.tex(P(20, -48), "*A*_1"); f.tex(P(180, -32), "*A*_2"); close(half(180), 17, "throat")


@fig
def jets(f):
    H = 200; pool(f, 0, 0, 110, H); walls(f, P(0, H + 24), P(0, 0), P(110, 0)); hs = (40, 100, 160); y0 = 0
    for h, col in zip(hs, (GREEN, RED, BLUE)):
        y = H - h; walls(f, P(110, y0), P(110, y - 4)); y0 = y + 4; R = 2 * math.sqrt(h * y); f.path([P(110 + 2 * math.sqrt(h * t), y - t) for t in [y * (i / 40) ** 2 for i in range(41)]], color=col, w=3); close(R, {40: 160, 100: 200, 160: 160}[h], "range"); f.tex(P(98, y), f"{h // 2} cm" if h != 100 else "50 cm", anchor="end", size=15)
    walls(f, P(110, y0), P(110, H + 24)); f.ground(P(-20, 0), P(350, 0)); f.dim(P(110, -26), P(310, -26), "*H*", off=-14); f.dim(P(-16, 0), P(-16, H), "*H* = 100 cm", off=52)


@fig
def siphon(f):
    pool(f, 0, 0, 120, 110); walls(f, P(0, 130), P(0, 0), P(120, 0), P(120, 130)); w = 9; r1, r2 = 30, 30 + 2 * w; c = P(120, 160); end = 110 - 89 * 2.0 / 1.5; close((110 - end) / 89, 2.0 / 1.5, 'lengths as labelled', 1e-9)
    o = [P(120 - r2, 30), P(120 - r2, 160)] + arc(c, r2, 180, 0) + [P(120 + r2, end)]; i = [P(120 - r1, 30), P(120 - r1, 160)] + arc(c, r1, 180, 0) + [P(120 + r1, end)]; f.fill(o + i[::-1], WATER); f.path(o, color=INK); f.path(i, color=INK)
    f.dot(P(30, 110)); f.tex(P(30, 124), "1", bold=True, size=16); f.dot(P(120, 160 + 39)); f.tex(P(120, 222), "2", bold=True, size=16); f.dot(P(120 + 39, end)); f.tex(P(144 + 40, end), "3", bold=True, size=16); f.seg(P(120, 110), P(250, 110), color=GREY, dash="5 4", w=1.3); f.seg(P(120, 199), P(250, 199), color=GREY, dash="5 4", w=1.3); f.seg(P(195, end), P(250, end), color=GREY, dash="5 4", w=1.3); f.dim(P(236, 110), P(236, 199), "1.5 m", off=-30); f.dim(P(236, end), P(236, 110), "2.0 m", off=-30); f.arrow(P(159, end - 8), P(159, end - 38), color=GREEN, w=2.4)


@fig
def two_bubbles(f):
    # (a) joined bubbles that touch: radii 2 and 3, common wall of radius 6
    k = 24; r1, r2 = 2 * k, 3 * k; r = 1 / (1 / r1 - 1 / r2); close(r, 6 * k, "common wall"); d = math.sqrt(r1 * r1 + r2 * r2 - r1 * r2); a, b = P(0, 0), P(d, 0); x = (r1 * r1 - r2 * r2 + d * d) / (2 * d); y = math.sqrt(r1 * r1 - x * x); t1, t2 = math.degrees(math.atan2(y, x)), math.degrees(math.atan2(y, x - d)); c = P(x - math.sqrt(r * r - y * y), 0)
    A = arc(a, r1, t1, 360 - t1); B = arc(b, r2, t2, -t2); u = math.degrees(math.atan2(y, x - c[0])); W = arc(c, r, u, -u); J = P(x, y); close(abs(dirto(J, c) - dirto(J, a)), 60, "films at 120 degrees", 1e-6); assert c[0] + r > x, "bulges into the larger one"; f.fill(A, "#e3f2fd"); f.fill(B, "#e3f2fd"); f.path(A, color=BLUE, w=3); f.path(B, color=BLUE, w=3); f.path(W, color=RED, w=3); close(math.hypot(W[0][0] - x, W[0][1] - y), 0, "walls meet", 1e-6)
    f.tex(P(-8, 0), "*r*_1", size=17); f.tex(P(d + 14, 0), "*r*_2", size=17); f.tex(P(d / 2 - 6, -96), "(a) touching", size=16)
    x0 = 330; f.ball(P(x0, 0), 32, fill="#e3f2fd", color=BLUE); f.ball(P(x0 + 160, 0), 58, fill="#e3f2fd", color=BLUE); f.fill([P(x0 + 28, -6), P(x0 + 106, -6), P(x0 + 106, 6), P(x0 + 28, 6)], "#e3f2fd")
    for s in (6, -6): f.seg(P(x0 + 31, s), P(x0 + 103, s), w=2.4)
    f.arrow(P(x0 + 44, 0), P(x0 + 92, 0), color=RED, w=2.2); f.tex(P(x0 + 68, 22), "air", color=RED, size=16); f.tex(P(x0 + 90, -96), "(b) joined by a tube", size=16)


@fig
def plates(f):
    d, w = 40, 200; r = d / 2; L, R = arc(P(-r * .0, r), r, 90, -90), arc(P(w, r), r, 90, 270); f.fill(L + R[::-1], WATER); f.path(L, color=BLUE); f.path(R, color=BLUE)
    for y in (0, d): f.fill([P(-30, y), P(w + 30, y), P(w + 30, y + (14 if y else -14)), P(-30, y + (14 if y else -14))], "#cfd8dc"); f.seg(P(-30, y), P(w + 30, y), color=GLASS)
    f.dim(P(w + 46, 0), P(w + 46, d), "*d*", off=-13); f.tex(P(w / 2, d / 2), "*P*_0 − 2*S*/*d*", size=17); f.tex(P(-46, d / 2), "*P*_0", color=RED); f.arrow(P(60, d + 58), P(60, d + 17), color=RED); f.arrow(P(140, d + 58), P(140, d + 17), color=RED); f.arrow(P(60, -58), P(60, -17), color=RED); f.arrow(P(140, -58), P(140, -17), color=RED)


@fig
def short_tube(f):
    a = 16
    for x0, h, R, name in ((0, 100, a, "long tube"), (170, 60, a * 100 / 60, "short tube")):
        close(h * R, 100 * a, "h r is constant"); top = 150 if h == 100 else 34 + h; pool(f, x0 - 60, 0, 120, 34); walls(f, P(x0 - 60, 54), P(x0 - 60, 0), P(x0 + 60, 0), P(x0 + 60, 54)); q = math.degrees(math.asin(a / R)); c = P(x0, 34 + h + R * math.cos(d2r(q))); m = arc(c, R, 270 - q, 270 + q)
        f.fill([P(x0 - a, 10), P(x0 - a, 34 + h)] + m + [P(x0 + a, 34 + h), P(x0 + a, 10)], WATER); f.path(m, color=BLUE)
        for s in (1, -1): f.seg(P(x0 + s * a, 10), P(x0 + s * a, top), color=GLASS, w=3)
        f.tex(P(x0, -20), name, size=16)


# ---------------------------------------------------------------- practice and exercises
@fig
def vt_graphs(f):
    fns = [lambda t: .45 * t, lambda t: max(0, .7 * (t - 1.2)), lambda t: 1.4 * (1 - math.exp(-1.1 * t)), lambda t: min(1.4, .7 * t)]
    for k, fn in enumerate(fns): g = Graph(f, P(150 * k, 0), 95, 90, (0, 4), (0, 1.9)); g.axes("*t*", "*v*", ext=10); g.curve(fn, 0, [3.9, 3.7, 3.9, 3.9][k]); f.tex(P(150 * k + 48, -24), f"({'abcd'[k]})", size=16)


@fig
def flow_patterns(f):
    def put(ps, i=None): f.path(ps, color=BLUE, w=2); chevron(f, ps, i or len(ps) - 2)
    for i in range(4): put([P(t, 10 + 17 * i + .006 * t * t * (1 - .12 * i)) for t in range(0, 101, 5)])
    for i in range(-2, 3): put([P(200 + i * (13 + .13 * t), t) for t in range(0, 101, 5)])
    for i in range(4): put([P(310 + 24 * i + 14 * math.sin(math.pi * t / 100), 100 - t) for t in range(0, 101, 5)])
    for i in range(3): put([P(460 + t, 22 + 26 * i) for t in range(0, 111, 5)])
    put([P(470 + t, 4 + .95 * t) for t in range(0, 96, 5)])
    for x, s in ((50, "(a)"), (200, "(b)"), (350, "(c)"), (515, "(d)")): f.tex(P(x, -18), s, size=16)


@fig
def coin_block(f):
    vessel(f, 0, 0, 220, 170, 130); rect(f, 60, 96, 90, 54, FILL_ORANGE); rect(f, 90, 150, 30, 8, "#ffca28"); f.tex(P(134, 162), "coin", anchor="start", size=16); f.dim(P(48, 96), P(48, 130), "*l*", off=13); f.dim(P(180, 0), P(180, 130), "*h*", off=-13)


@fig
def ex_utube(f):
    x, w, r = 0, 34, 42; y = 40; f.fill([P(0, y), P(w, y), P(w, 0)] + arc(P(w + r - w / 2 + 0, 0), r - w / 2, 180, 360) + [P(2 * r, y), P(2 * r + w, y), P(2 * r + w, 0)] + arc(P(r + w / 2, 0), r + w / 2, 360, 180), HG); k = 10
    close(100 * 1.0, 125 * .8, "equal pressures"); f.fill([P(0, y), P(w, y), P(w, y + 10 * k), P(0, y + 10 * k)], WATER); f.fill([P(2 * r, y), P(2 * r + w, y), P(2 * r + w, y + 12.5 * k), P(2 * r, y + 12.5 * k)], OIL); f.seg(P(0, y), P(w, y), w=1.6); f.seg(P(2 * r, y), P(2 * r + w, y), w=1.6)
    f.path([P(0, 200), P(0, 0)] + arc(P(r + w / 2, 0), r + w / 2, 180, 360) + [P(2 * r + w, 200)], color=GLASS, w=2.8); f.path([P(w, 200), P(w, 0)] + arc(P(r + w / 2, 0), r - w / 2, 180, 360) + [P(2 * r, 200)], color=GLASS, w=2.8); f.dim(P(-14, y), P(-14, y + 100), "water, 10.0 cm", off=66); f.dim(P(2 * r + w + 14, y), P(2 * r + w + 14, y + 125), "spirit, 12.5 cm", off=-68); f.tex(P(r + w / 2, -80), "mercury", size=16)


@fig
def ex_venturis(f):
    for x0, h1, h2, s in ((0, 40, 74, "(a)"), (400, 78, 40, "(b)")):
        ven(f, x0, h1=h1, h2=h2); f.open_arrow(P(x0 + 22, 0), P(x0 + 70, 0)); f.open_arrow(P(x0 + 255, 0), P(x0 + 303, 0)); f.tex(P(x0 + 160, -54), s, size=16)


@fig
def ex_films(f):
    w = 80
    for x0, h, s in ((0, 62, "(a)"), (170, 96, "(b)"), (340, 62, "(c)")):
        top = [P(x0, h), P(x0 + w, h)] if s != "(c)" else [P(x0, h), P(x0 + w / 2, h + 42), P(x0 + w, h)]; f.fill([P(x0, 0)] + top + [P(x0 + w, 0)], WATER); f.path([P(x0, -14)] + top + [P(x0 + w, -14)], color=BROWN, w=4); f.seg(P(x0 - 5, 0), P(x0 + w + 5, 0), color=INK, w=4); f.seg(P(x0 + w / 2, max(p[1] for p in top)), P(x0 + w / 2, 130), w=2); f.rope(P(x0 + w / 2, 0), P(x0 + w / 2, -14)); f.block(P(x0 + w / 2, -30), 20, 16); f.tex(P(x0 + w / 2, -48), "40 cm", size=15); f.tex(P(x0 + w / 2, -70), s, size=16)


# ---------------------------------------------------------------- tests
@fig
def test_utube(f):
    w, r = 30, 42; y1, y2 = 40, 70; f.fill([P(0, y1), P(w, y1), P(w, 0)] + arc(P(r + w / 2, 0), r - w / 2, 180, 360) + [P(2 * r, y2), P(2 * r + w, y2), P(2 * r + w, 0)] + arc(P(r + w / 2, 0), r + w / 2, 360, 180), WATER); f.fill([P(0, y1), P(w, y1), P(w, 80), P(0, 80)], OIL); close((80 - y1) * .75, y2 - y1, "oil balances water"); f.seg(P(0, y1), P(w, y1), w=1.6); f.seg(P(0, 80), P(w, 80), w=1.6); f.seg(P(2 * r, y2), P(2 * r + w, y2), w=1.6)
    f.path([P(0, 120), P(0, 0)] + arc(P(r + w / 2, 0), r + w / 2, 180, 360) + [P(2 * r + w, 120)], color=GLASS, w=2.8); f.path([P(w, 120), P(w, 0)] + arc(P(r + w / 2, 0), r - w / 2, 180, 360) + [P(2 * r, 120)], color=GLASS, w=2.8); f.dim(P(-14, y1), P(-14, 80), "oil, 16 cm", off=48); f.seg(P(w, y1), P(2 * r + w + 30, y1), color=GREY, dash="5 4", w=1.4); f.dim(P(2 * r + w + 20, y1), P(2 * r + w + 20, y2), "*h*", off=-13); f.tex(P(r + w / 2, -76), "water", size=16)


@fig
def test_pipe(f):
    half = lambda x: 36 - 18 * smoothstep((x - 110) / 80); pipe(f, lambda x: 0, half, 0, 300); f.seg(P(50, -36), P(50, 36), color=RED, dash="5 4"); f.seg(P(250, -18), P(250, 18), color=RED, dash="5 4"); f.tex(P(50, 52), "X", bold=True, color=RED); f.tex(P(250, 34), "Y", bold=True, color=RED); f.open_arrow(P(70, 0), P(110, 0)); f.tex(P(50, -52), "4.0 cm across", size=15); f.tex(P(250, -36), "2.0 cm across", size=15); close(half(0) / half(300), 2, "diameters")


@fig
def test_two_liquids(f):
    pool(f, 0, 0, 220, 90); pool(f, 0, 90, 220, 70, OIL); walls(f, P(0, 185), P(0, 0), P(220, 0), P(220, 185)); rect(f, 75, 66, 70, 60, FILL_GREY); close(24 / 60, .4, "part in water"); f.tex(P(14, 146), "oil", anchor="start", size=16); f.tex(P(14, 20), "water", anchor="start", size=16); f.tex(P(110, 104), "block", size=16)


@fig
def test_tank(f):
    H, h = 180, 45; pool(f, 0, 0, 120, H); walls(f, P(0, H + 24), P(0, 0), P(120, 0), P(120, H - h - 4)); walls(f, P(120, H - h + 4), P(120, H + 24)); y = H - h; R = 2 * math.sqrt(h * y); f.path([P(120 + 2 * math.sqrt(h * t), y - t) for t in [y * (i / 40) ** 2 for i in range(41)]], color=BLUE, w=3.4); f.ground(P(-30, 0), P(330, 0)); f.dim(P(-16, 0), P(-16, H), "2.0 m", off=26); f.dim(P(96, y), P(96, H), "*h*", off=13); f.dim(P(120, -24), P(120 + R, -24), "*R*", off=-14)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_9: {len(FIGS)} figures ok")
