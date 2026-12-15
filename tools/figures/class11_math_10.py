"""Figures for class 11 Maths Ch 10, Conic Sections -> assets/img/class11/math/10/*.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/10")
R = math.sqrt
rad, tan, sin, cos = math.radians, math.tan, math.sin, math.cos


BasePlot, SCALE = Plot, 1.3    # drawn for the desktop column (776 px): curves 1.3 times larger, lettering unchanged


def Plot(name, xlim, ylim, unit=40, yunit=None, scale=SCALE, **kw): return BasePlot(name, xlim, ylim, unit*scale, yunit and yunit*scale, **kw)


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())


# ================================================================ the cone, seen from a little above
AL = 30                        # semi-vertical angle of every cone below
TA = tan(rad(AL))


class Cam:
    """Straight-on (orthographic) view of 3D points: turn about the vertical axis by az, look down by el."""
    def __init__(s, el=18, az=35): s.el, s.az = rad(el), rad(az)
    def __call__(s, x, y, z):
        u, v = x*cos(s.az) - y*sin(s.az), x*sin(s.az) + y*cos(s.az)
        return (u, z*cos(s.el) + v*sin(s.el))


def ring(cam, z, r, **kw): return lambda t: cam(r*cos(t), r*sin(t), z)


def draw_cone(p, cam, zs=(-2.6, 2.6)):
    """Rims and the two outline generators of each nappe. The outline is where the generator's picture is
    tangent to the rim's picture: sin(u) = -tan(alpha) tan(el), u measured in the camera's own frame."""
    u0 = math.asin(-TA * tan(cam.el))
    for u in (u0, math.pi - u0):
        ends = [(z*TA*cos(u), z*cos(cam.el) + z*TA*sin(u)*sin(cam.el)) for z in zs]
        p.seg(*ends, w=2)
    for z in zs:
        f = ring(cam, z, abs(z)*TA)
        p.param(lambda t: f(t)[0], lambda t: f(t)[1], 0, 2*math.pi, color=INK, w=1.8)


def section(p, cam, be, d, H=2.6, half=1.75, s=(-2.0, 2.0)):
    """Cut the cone by the plane z = d + x cot(be) (angle be with the axis). Draws the plane and the true cut."""
    k = TA / tan(rad(be)) if be < 90 else 0.0
    sb, cb = sin(rad(be)), cos(rad(be))
    corners = [cam(q*sb, t, d + q*cb) for q, t in ((s[0], -half), (s[1], -half), (s[1], half), (s[0], half))]
    p.region(corners, fill="#90caf9", opacity=0.45)
    for i in range(4): p.seg(corners[i], corners[(i+1) % 4], color=GIVEN, w=1.4)
    pieces, run = [], []
    N = 1440
    for i in range(N + 1):
        u = 2*math.pi*i/N + (math.acos(min(1, 1/k)) if k >= 1 else 0)      # start where the cut runs off to infinity
        den = 1 - k*cos(u); z = d/den if abs(den) > 1e-9 else 1e9
        if abs(z) <= H:
            x, y = z*TA*cos(u), z*TA*sin(u)
            assert abs(x*x + y*y - (z*TA)**2) < 1e-9 and abs(z - d - x*(cb/sb)) < 1e-9        # on the cone and on the plane
            run.append(cam(x, y, z))
        elif run: pieces.append(run); run = []
    if run: pieces.append(run)
    for r in pieces:
        p.region(r, fill="#ef9a9a", opacity=0.75)
        for a, b in zip(r, r[1:]): p.seg(a, b, color=ASK, w=2.6)
    return len(pieces)


def blank(name, xl=(-2.1, 2.1), yl=(-3.1, 3.1), unit=40, **kw): return Plot(name, xl, yl, unit=unit, **kw)


# parts of the cone
p = blank("cone_parts", (-3.2, 3.2), (-3.4, 3.4), 46)
cam = Cam(16, 0); draw_cone(p, cam)
p.arrow((0, -3.3), (0, 3.3), w=1.5, dash=DASH)
g = [cam(z*TA, 0, z) for z in (-2.6, 2.6)]
p.seg(*g, color=ASK, w=2.6)
p.dot((0, 0)); p.text((-0.12, 0), "vertex $V$", at="w")
# the slanted red line is seen side-on (el tilts only the vertical), so write the angle without measuring it
p.param(lambda t: 0.8*sin(t), lambda t: 0.8*cos(t), 0, math.atan2(g[1][0], g[1][1]), color=GIVEN, w=1.8)
p.text((0.22, 1.0), r"$\alpha$", color=GIVEN)
p.text((0.05, 3.2), "axis $l$", at="e")
p.text((1.62, 2.1), "generator $m$", at="e", color=ASK)
p.text((-1.75, 1.6), "upper nappe", at="w"); p.text((-1.75, -1.6), "lower nappe", at="w")
fig("cone_parts", p)

# four cuts
cuts = []
for name, be, d, s, half, want in (("circle", 90, 1.5, (-1.5, 1.5), 1.5, 1), ("ellipse", 60, 1.35, (-1.55, 1.7), 1.5, 1),
                                   ("parabola", AL, 0.9, (-1.3, 2.1), 1.7, 1), ("hyperbola", 8, -3.2, (-.15, 6.6), 1.55, 2)):
    p = blank(name, yl=(-3.6, 3.6), scale=1); cam = Cam(22, 55 if name == "hyperbola" else 35); draw_cone(p, cam)
    n = section(p, cam, be, d, s=s, half=half); assert n == want, (name, n)
    cuts.append(p)
fig("cone_cuts", panels(cuts, 4, [r"circle: $\beta = 90°$", r"ellipse: $\alpha < \beta < 90°$", r"parabola: $\beta = \alpha$", r"hyperbola: $0 \le \beta < \alpha$"]))

# the same cuts seen exactly from the side: true angles
sides = []
for name, be, h in (("circle", 90, 1.6), ("ellipse", 60, 1.5), ("parabola", 30, 0.9), ("hyperbola", 12, -3.2)):
    p = blank(name + "_side", (-2.0, 2.0), (-2.7, 2.7), 40, scale=1)
    z = 2.5
    p.seg((-z*TA, -z), (z*TA, z)); p.seg((z*TA, -z), (-z*TA, z)); p.seg((0, -2.6), (0, 2.6), color=HELP, w=1.5, dash=DASH)
    V, up = (0, 0), (0, 2)
    if name == "hyperbola":
        # steeper than the sides: meets both nappes, off to the right of V
        m = 1 / tan(rad(be)); f = lambda y: (y + 3.2) / m
        a, b = (f(-2.6), -2.6), (f(2.6), 2.6); p.seg(a, b, color=GIVEN, w=2.6)
        q = (f(-1.95), -1.95); p.seg(q, (q[0], -0.75), color=HELP, w=1.2, dash="3 3")
        p.angle(q, b, (q[0], 2), "", expect=be, r=32); p.text((f(-1.7), -1.7), r"$\beta$", at="e", color=GIVEN)
    else:
        A, B = (lambda t: (t*sin(rad(be)), h + t*cos(rad(be)))), None
        p.seg(A(-1.9 if name != "parabola" else -1.5), A(1.9), color=GIVEN, w=2.6)
        p.angle((0, h), A(1), (0, h + 1), r"$\beta$", expect=be, r=20)
    p.angle(V, (TA, 1), up, r"$\alpha$", expect=AL, r=24, color=ASK)
    sides.append(p)
fig("cone_sides", panels(sides, 4, ["circle", "ellipse", "parabola", "hyperbola"]))

# cuts through the vertex
deg = []
for name, be, s in (("point", 75, (-1.5, 1.5)), ("one line", AL, (-2.8, 2.8)), ("two lines", 12, (-2.5, 2.5))):
    p = blank(name.replace(" ", "_"), (-1.9, 1.9)); cam = Cam(22, 40); draw_cone(p, cam)
    sb, cb = sin(rad(be)), cos(rad(be)); H = 1.45
    cs = [cam(q*sb, t, q*cb) for q, t in ((s[0], -H), (s[1], -H), (s[1], H), (s[0], H))]
    p.region(cs, fill="#90caf9", opacity=0.45)
    for i in range(4): p.seg(cs[i], cs[(i+1) % 4], color=GIVEN, w=1.4)
    k = TA / tan(rad(be))                          # generators in the plane: cos u = 1/k
    if name == "point": assert k < 1
    else:
        us = [0] if abs(k - 1) < 1e-9 else [math.acos(1/k), -math.acos(1/k)]
        assert len(us) == (1 if name == "one line" else 2)
        for u in us:
            e = [(z*TA*cos(u), z*TA*sin(u), z) for z in (-2.6, 2.6)]
            for x, y, z in e: assert abs(z - x*cb/sb) < 1e-9
            p.seg(cam(*e[0]), cam(*e[1]), color=ASK, w=3)
    p.dot((0, 0), color=ASK, r=4.5); deg.append(p)
fig("cone_degenerate", panels(deg, 3, ["a single point", "one straight line", "two crossing lines"]))

# ================================================================ circle
p = Plot("circle", (-1, 7), (-1, 6), 44)
p.axes(); C = (3, 2.6); r = 2.2; th = rad(40); P = (C[0] + r*cos(th), C[1] + r*sin(th)); N = (P[0], C[1])
p.conic(A=1, C=1, D=-2*C[0], E=-2*C[1], F=C[0]**2 + C[1]**2 - r*r)
p.seg(C, P, color=ASK, w=2.4, expect=r); p.text(((C[0]+P[0])/2 - .1, (C[1]+P[1])/2 + .05), "$r$", at="nw", color=ASK)
p.seg(C, N, color=HELP, dash=DASH); p.seg(N, P, color=HELP, dash=DASH); p.perp(C, N, P)
p.text(((C[0]+N[0])/2, C[1]), "$x - h$", at="s"); p.text((N[0] + .5, (N[1]+P[1])/2 + .1), "$y - k$", at="e")
p.dot(C, "$C(h, k)$", at="w"); p.dot(P, "$P(x, y)$", at="ne", on=lambda x, y: (x-C[0])**2 + (y-C[1])**2 - r*r)
fig("circle", p)

# ================================================================ parabola
par = lambda a: (lambda x, y: y*y - 4*a*x)
p = Plot("parabola_def", (-2, 4.6), (-3.6, 4.2), 46); a = 1.2; F = (a, 0)
p.conic(C=1, D=-4*a); p.vline(-a, color=ASK, w=2.2)
for y, n in ((1.5, 1), (2.7, 2), (3.8, 3)):
    P = (y*y/(4*a), y); M = (-a, y); p.equal((P, F), (P, M))
    p.seg(P, F, color=ORANGE, w=1.8); p.seg(P, M, color=ORANGE, w=1.8)
    p.dot(P, f"$P_{n}$", at="se" if n > 1 else "e", on=par(a)); p.dot(M, f"$M_{n}$", at="w", r=2.6)
p.dot(F, "focus $F$", at="se", color=GIVEN); p.text((-a, -3.2), "directrix", at="e", color=ASK)
p.seg((-2, 0), (4.6, 0), color=HELP, w=1.3, dash=DASH); p.text((4.5, 0), "axis", at="n", color="#455a64")
p.dot((0, 0), "vertex", at="sw")
fig("parabola_def", p)

p = Plot("parabola_derive", (-2.6, 4.6), (-3, 4.2), 46); a = 1.5; P = (2.4, R(4*a*2.4)); M = (-a, P[1]); F = (a, 0)
p.axes(); p.conic(C=1, D=-4*a); p.vline(-a, color=ASK, w=2.2); p.equal((P, F), (P, M))
p.seg(P, M, color=ORANGE); p.seg(P, F, color=ORANGE); p.perp(P, M, (-a, 0))
p.dot(P, "$P(x, y)$", at="se", on=par(a)); p.dot(M, "$M(-a, y)$", at="nw"); p.dot(F, "$F(a, 0)$", at="s", color=GIVEN)
p.dot((-a, 0), "$(-a, 0)$", at="sw", r=2.6); p.text((-a, -2.6), "$x = -a$", at="e", color=ASK)
fig("parabola_derive", p)

four = []
for sgn, horiz in ((1, True), (-1, True), (1, False), (-1, False)):
    p = Plot(f"par{sgn}{horiz}", (-2.2, 2.2), (-2.2, 2.2), 33.5, scale=1); a = 0.8; p.axes()
    kw = dict(C=1, D=-4*a*sgn) if horiz else dict(A=1, E=-4*a*sgn)
    assert p.conic(**kw) == "parabola"
    F = (a*sgn, 0) if horiz else (0, a*sgn)
    (p.vline if horiz else p.hline)(-a*sgn, color=ASK, w=2)
    p.dot(F, color=GIVEN)
    sg, op = ("", "-") if sgn > 0 else ("-", "")
    if horiz:
        p.text((F[0] - .18*sgn, 0), f"$F({sg}a, 0)$", at="se" if sgn > 0 else "sw", color=GIVEN, size=13)
        p.text((-a*sgn, -1.95), f"$x = {op}a$", at="w" if sgn > 0 else "e", color=ASK, size=13)
    else:
        p.text((0, F[1] - (.28 if sgn < 0 else 0)), f"$F(0, {sg}a)$", at="e", color=GIVEN, size=13, gap=5)
        p.text((-2.1, -a*sgn), f"$y = {op}a$", at="s" if sgn > 0 else "n", color=ASK, size=13)
    four.append(p)
fig("parabola_four", panels(four, 4, ["$y^2 = 4ax$", "$y^2 = -4ax$", "$x^2 = 4ay$", "$x^2 = -4ay$"]))

p = Plot("parabola_lr", (-2.4, 4.2), (-3.6, 3.6), 46); a = 1.5; p.axes(); p.conic(C=1, D=-4*a); p.vline(-a, color=ASK, w=2.2)
A, B, C, F = (a, 2*a), (a, -2*a), (-a, 2*a), (a, 0); p.equal((A, F), (A, C), ((-a, 0), F))
p.seg(A, B, color=ANS, w=3, expect=4*a); p.seg(A, C, color=ORANGE, dash=DASH); p.perp(A, C, (-a, 0))
p.dot(A, "$L(a, 2a)$", at="se", on=par(a)); p.dot(B, "$L'(a, -2a)$".replace("'", r"\prime "), at="ne", on=par(a)); p.dot(C, "$M$", at="w"); p.dot(F, "$F(a, 0)$", at="se", color=GIVEN)
p.text((0.25, 2*a), "$2a$", at="n", color=ORANGE); p.text((a, 1.5), "$2a$", at="e", color=ANS); p.dot((-a, 0), r=2.6)
fig("parabola_lr", p)

# ================================================================ ellipse
ell = lambda a, b: (lambda x, y: x*x/a/a + y*y/b/b - 1)
p = Plot("ellipse_def", (-3.6, 3.6), (-2.6, 2.7), 48); a, b = 3.2, 2.2; c = R(a*a - b*b)
p.conic(A=1/a/a, C=1/b/b, F=-1); F1, F2 = (-c, 0), (c, 0)
for t, n, col, at in ((128, 1, ORANGE, "nw"), (75, 2, ANS, "n"), (25, 3, PURPLE, "e")):
    P = (a*cos(rad(t)), b*sin(rad(t))); assert abs(dist(P, F1) + dist(P, F2) - 2*a) < 1e-9
    p.seg(P, F1, color=col, w=1.8); p.seg(P, F2, color=col, w=1.8); p.dot(P, f"$P_{n}$", at=at, on=ell(a, b))
p.dot(F1, "$F_1$", at="s", color=GIVEN); p.dot(F2, "$F_2$", at="s", color=GIVEN)
fig("ellipse_def", p)

p = Plot("ellipse_abc", (-3.9, 3.9), (-3.1, 2.8), 46); p.axes(); a, b, c = 3.25, 1.95, 2.6
p.conic(A=1/a/a, C=1/b/b, F=-1); B = (0, b); assert abs(a*a - b*b - c*c) < 1e-9
p.region([(0, 0), (c, 0), B], fill=FILL_ORANGE, opacity=.7)
p.seg(B, (c, 0), color=ASK, w=2.6, expect=a); p.seg(B, (-c, 0), color=ASK, w=1.6, dash=DASH, expect=a)
p.text((c/2, b/2), "$a$", at="ne", color=ASK); p.text((-c/2, b/2), "$a$", at="nw", color=ASK)
p.text((0, b*.45), "$b$", at="w", color=ANS); p.text((c*.45, 0), "$c$", at="s", color=GIVEN)
p.seg((0, 0), B, color=ANS, w=2.8); p.seg((0, 0), (c, 0), color=GIVEN, w=2.8)
p.dot((-c, 0), "$F_1$", at="s", color=GIVEN); p.dot((c, 0), "$F_2$", at="s", color=GIVEN)
p.dot((-a, 0), "$A_1$", at="nw"); p.dot((a, 0), "$A_2$", at="ne"); p.dot(B, "$B_1$", at="ne"); p.dot((0, -b), "$B_2$", at="se")
p.dim((-a, -2.6), (a, -2.6), "", expect=2*a); p.text((a/2, -2.6), "major axis $= 2a$", at="s", color="#455a64")
for x in (-a, a): p.seg((x, 0), (x, -2.7), color=HELP, w=1, dash="3 3")
fig("ellipse_abc", p)

two = []
for up in (False, True):
    p = Plot(f"ell{up}", (-2.5, 2.5) if not up else (-1.9, 1.9), (-2.5, 2.5), 34); p.axes(); a, b = 2, 1.3; c = R(a*a - b*b)
    p.conic(**(dict(A=1/b/b, C=1/a/a, F=-1) if up else dict(A=1/a/a, C=1/b/b, F=-1)))
    for s in (1, -1):
        m = "" if s > 0 else "-"
        F = (0, s*c) if up else (s*c, 0); V = (0, s*a) if up else (s*a, 0)
        p.dot(F, color=GIVEN); p.dot(V)
        if up: p.text(F, f"${m}c$", at="e", color=GIVEN, size=13); p.text(V, f"${m}a$", at="ne" if s > 0 else "se", size=13)
        else: p.text(F, f"${m}c$", at="s", color=GIVEN, size=13); p.text(V, f"${m}a$", at="ne" if s > 0 else "nw", size=13)
    two.append(p)
fig("ellipse_two", panels(two, 2, [r"$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$", r"$\frac{x^2}{b^2} + \frac{y^2}{a^2} = 1$"]))

p = Plot("ellipse_lr", (-3.9, 3.9), (-2.6, 2.7), 46); p.axes(); a, b = 3.2, 2.1; c = R(a*a - b*b); l = b*b/a
p.conic(A=1/a/a, C=1/b/b, F=-1)
for s in (1, -1): p.seg((s*c, l), (s*c, -l), color=ANS, w=3, expect=2*b*b/a)
p.dot((c, l), r"$L(c, \frac{b^2}{a})$", at="ne", on=ell(a, b)); p.dot((c, -l), r"$L\prime$", at="se", on=ell(a, b))
p.dot((-c, 0), "$F_1$", at="se", color=GIVEN); p.dot((c, 0), "$F_2$", at="sw", color=GIVEN); p.text((-c, l*.55), "latus rectum", at="e", color=ANS)
fig("ellipse_lr", p)

# ================================================================ hyperbola
hyp = lambda a, b: (lambda x, y: x*x/a/a - y*y/b/b - 1)
p = Plot("hyperbola_def", (-4, 4), (-3, 3), 44); a, b = 1.5, 2.0; c = 2.5
p.conic(A=1/a/a, C=-1/b/b, F=-1); F1, F2 = (-c, 0), (c, 0)
p.seg((-4, 0), (4, 0), color=HELP, w=1.3, dash=DASH)
for s, y, n, col, at in ((1, 2.6, 1, ORANGE, "e"), (-1, 1.5, 2, ANS, "w")):
    P = (s*a*R(1 + y*y/b/b), y); assert abs(abs(dist(P, F1) - dist(P, F2)) - 2*a) < 1e-9
    p.seg(P, F1, color=col, w=1.8); p.seg(P, F2, color=col, w=1.8); p.dot(P, f"$P_{n}$", at=at, on=hyp(a, b))
p.dot(F1, "$F_1$", at="s", color=GIVEN); p.dot(F2, "$F_2$", at="s", color=GIVEN)
p.dot((-a, 0), "$A_1$", at="se"); p.dot((a, 0), "$A_2$", at="sw")
fig("hyperbola_def", p)

p = Plot("hyperbola_abc", (-3.9, 3.9), (-3.5, 3.5), 46); p.axes(); a, b, c = 1.8, 1.35, 2.25
p.conic(A=1/a/a, C=-1/b/b, F=-1); assert abs(a*a + b*b - c*c) < 1e-9
p.line((0, 0), (a, b), color=ORANGE, w=1.6, dash=DASH); p.line((0, 0), (a, -b), color=ORANGE, w=1.6, dash=DASH)
for q, r_ in (((-a, b), (a, b)), ((-a, -b), (a, -b)), ((-a, -b), (-a, b))): p.seg(q, r_, color=HELP, w=1.4)
p.seg((a, -b), (a, b), color=HELP, w=1.4); p.region([(0, 0), (a, 0), (a, b)], fill=FILL_ORANGE, opacity=.7)
p.seg((0, 0), (a, 0), color=ANS, w=2.8); p.seg((a, 0), (a, b), color=PURPLE, w=2.8); p.seg((0, 0), (a, b), color=ASK, w=2.6, expect=c)
p.text((a*.5, 0), "$a$", at="s", color=ANS); p.text((a, b*.4), "$b$", at="w", color=PURPLE); p.text((a*.45, b*.5), "$c$", at="nw", color=ASK)
p.dot((-c, 0), "$F_1$", at="s", color=GIVEN); p.dot((c, 0), "$F_2$", at="s", color=GIVEN); p.dot((-a, 0), "$A_1$", at="se"); p.dot((a, 0), r=3.6)
p.text((a, 0), "$A_2$", at="sw")
p.text((3.2, 3.2*b/a), "asymptote", at="nw", color=ORANGE)
p.dot((0, b), "$B_1$", at="nw", r=2.8); p.dot((0, -b), "$B_2$", at="sw", r=2.8)
fig("hyperbola_abc", p)

two = []
for up in (False, True):
    p = Plot(f"hyp{up}", (-2.5, 2.5), (-2.5, 2.5), 34); p.axes(); a, b = .9, 1.0; c = R(a*a + b*b)
    p.conic(**(dict(A=-1/b/b, C=1/a/a, F=-1) if up else dict(A=1/a/a, C=-1/b/b, F=-1)))
    for s in (1, -1):
        m = "" if s > 0 else "-"
        F = (0, s*c) if up else (s*c, 0); V = (0, s*a) if up else (s*a, 0)
        p.dot(F, color=GIVEN); p.dot(V)
        if up: p.text(F, f"${m}c$", at="ne" if s > 0 else "se", color=GIVEN, size=13); p.text(V, f"${m}a$", at="se" if s > 0 else "ne", size=13)
        else: p.text(F, f"${m}c$", at="s", color=GIVEN, size=13); p.text(V, f"${m}a$", at="nw" if s > 0 else "ne", size=13)
    two.append(p)
fig("hyperbola_two", panels(two, 2, [r"$\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$", r"$\frac{y^2}{a^2} - \frac{x^2}{b^2} = 1$"]))

# ================================================================ conics at work
p = Plot("mirror", (-8, 60), (-36, 36), 5.4); p.between(lambda x: R(20*x), lambda x: -R(20*x), 0, 45)
p.axes(); p.curve(lambda x: R(20*x), 0, 45); p.curve(lambda x: -R(20*x), 0, 45); f = lambda x, y: y*y - 20*x
p.seg((45, -30), (45, 30), color=ASK, w=2.4, expect=60); p.dot((45, 30), "$A(45, y)$", at="e", on=f); p.dot((45, -30), "$B$", at="e", on=f)
p.dot((5, 0), "$F(5, 0)$", at="se", color=GIVEN); p.dim((0, -34), (45, -34), "45 cm", at="s", expect=45); p.seg((45, -30), (45, -35), color=HELP, w=1, dash="3 3")
fig("mirror", p)

p = Plot("beam", (-7.2, 7.2), (-0.7, 4.4), 26, yunit=42)      # heights in cm, lengths in m: not to scale
g = lambda x: x*x*3/36; p.axes(); p.curve(g, -6, 6)
p.seg((-6, 3), (6, 3), color=HELP, dash=DASH); p.dim((-6, 3.75), (6, 3.75), None, expect=12); p.text((-3, 3.75), "12 m", at="n")
x = 2*R(6); assert abs(g(x) - 2) < 1e-9
p.seg((x, 0), (x, 2), color=ANS, w=2); p.seg((x, 2), (x, 3), color=ASK, w=2.4)
p.text((x, 2.5), "1 cm", at="w", color=ASK); p.text((x, 1), "2 cm", at="e", color=ANS); p.dot((x, 2), "$B$", at="se"); p.dot((x, 3), "$A$", at="n")
p.dot((6, 3), r"$(6, \frac{3}{100})$", at="e"); p.dot((-6, 3)); p.text((0, 1.6), "3 cm", at="w")
fig("beam", p)


def rod(name, total, ap, th, lab, note):
    """Rod of length total with A on the x-axis, B on the y-axis, P at distance ap from A."""
    bp = total - ap; A = (total*cos(rad(th)), 0); B = (0, total*sin(rad(th))); P = (bp*cos(rad(th)), ap*sin(rad(th)))
    u = 260 / A[0]; p = Plot(name, (-.09*A[0], 1.15*A[0]), (-.12*A[0], B[1] + .16*A[0]), u); p.axes()
    p.seg(A, B, w=3.2, color=GIVEN, expect=total); p.seg(A, P, color=GIVEN, w=3.2, expect=ap); p.seg(P, B, color=GIVEN, w=3.2, expect=bp)
    p.seg((0, P[1]), P, color=ORANGE, dash=DASH); p.seg((P[0], 0), P, color=ORANGE, dash=DASH); p.perp((0, 0), (0, P[1]), P); p.perp((0, 0), (P[0], 0), P)
    O = (0, 0); p.angle(A, B, O, r"$\theta$", expect=th, r=30); p.angle(P, B, (0, P[1]), r"$\theta$", expect=th, r=30)
    p.dot(A, "$A$", at="s"); p.dot(B, "$B$", at="w"); p.dot(P, "$P(x, y)$", at="ne", color=ASK)
    p.text((0, P[1]), "$Q$", at="w"); p.text((P[0], 0), "$R$", at="s")
    p.text((P[0]/2, P[1]), "$x$", at="s", color=ORANGE); p.text((P[0], P[1]*.62), "$y$", at="w", color=ORANGE)
    p.text(((P[0]+B[0])/2, (P[1]+B[1])/2), f"{bp} cm", at="ne", color=GIVEN); p.text(((P[0]+A[0])/2, (P[1])/2), f"{ap} cm", at="ne", color=GIVEN)
    assert abs((P[0]/bp)**2 + (P[1]/ap)**2 - 1) < 1e-9
    fig(name, p)


rod("rod", 15, 6, 38, None, None)
rod("rod_12", 12, 3, 50, None, None)

# ================================================================ going further
p = Plot("eccentricity", (-3.4, 4.6), (-4, 4), 44); FX = 0                      # focus at the origin, directrix x = -2
p.seg((-3.4, 0), (4.6, 0), color=HELP, w=1.2, dash=DASH); p.vline(-2, color=ASK, w=2.2)
for e, col in ((.5, ANS), (1, GIVEN), (2, ORANGE)):
    k = e*e; kind = p.conic(A=1 - k, C=1, D=-4*k, F=-4*k, color=col)
    assert kind == {.5: "ellipse", 1: "parabola", 2: "hyperbola"}[e]
f = lambda x, y: x*x + y*y - (x + 2)**2
P = (1.25, 3.0); assert abs(f(*P)) < 1e-9; p.equal((P, (0, 0)), (P, (-2, 3.0)))
p.seg(P, (0, 0), color=GIVEN, w=1.6); p.seg(P, (-2, 3), color=GIVEN, w=1.6); p.dot(P, "$P$", at="e", on=f); p.dot((-2, 3), "$M$", at="w", r=2.8)
p.dot((0, 0), "$F$", at="s", color=INK); p.text((-2, -3.7), "directrix", at="w", color=ASK)
p.text((1.9, -1.15), "$e = 0.5$", color=ANS); p.text((3.3, -3.35), "$e = 1$", color=GIVEN, at="ne"); p.text((-.35, -3.4), "$e = 2$", color=ORANGE, at="w");
fig("eccentricity", p)

# Dandelin spheres: side view. Two circles touching both sides of the cone and the cutting plane's edge.
def touch(nl, z):     # distance from (0, z) to the line n.x = c
    (n1, n2), c = nl; return abs(n1*0 + n2*z - c)
p = Plot("dandelin", (-2.9, 2.9), (-5.6, .5), 56); BE = 62; d = -2.7
L = ((-cos(rad(BE)), sin(rad(BE))), d*sin(rad(BE)))                            # edge of the plane: z = d + x cot(be)
sa = sin(rad(AL)); sb = sin(rad(BE))
z1 = d*sb/(sb + sa); z2 = d*sb/(sb - sa)                                      # |z| sin(alpha) = distance to the plane's edge
for z in (z1, z2): assert abs(touch(L, z) - abs(z)*sa) < 1e-9
H = -5.3; p.seg((0, 0), (H*TA, H)); p.seg((0, 0), (-H*TA, H)); p.seg((0, .4), (0, H), color=HELP, w=1.3, dash=DASH)
ends = []
for s in (1, -1):                                                            # where the plane's edge meets the two sides x = +-z tan(alpha)
    x = s*TA*d/(1 - s*TA/tan(rad(BE))); ends.append((x, d + x/tan(rad(BE))))
feet, rings = [], []
for z in (z1, z2):
    r = abs(z)*sa; p.conic(A=1, C=1, E=-2*z, F=z*z - r*r, color=ORANGE, w=2)
    off = (L[0][0]*0 + L[0][1]*z - L[1]); feet.append((-off*L[0][0], z - off*L[0][1]))
    zt = z*cos(rad(AL))**2; rings.append(zt); p.seg((zt*TA, zt), (-zt*TA, zt), color=ANS, w=2, dash="4 3")
q = lambda t: (t*sin(rad(BE)), d + t*cos(rad(BE))); p.seg(q(-2.75), q(2.75), color=GIVEN, w=2.6)
A = max(ends, key=lambda e: e[0]); a1, a2 = [(-zt*TA, zt) for zt in rings]
assert abs(dist(A, feet[0]) - dist(A, a1)) < 1e-9 and abs(dist(A, feet[1]) - dist(A, a2)) < 1e-9   # equal tangents from A
A_, B_ = ends; assert abs(dist(A, feet[0]) + dist(A, feet[1]) - dist(a1, a2)) < 1e-9
p.dot(feet[0], "$F_1$", at="s", color=GIVEN); p.dot(feet[1], "$F_2$", at="n", color=GIVEN)
p.dot(A, "$P$", at="e", color=ASK); p.dot(a1, "$C_1$", at="e", color=ANS); p.dot(a2, "$C_2$", at="e", color=ANS)
p.dot((0, 0), "$V$", at="e"); p.text(q(2.6), "cutting plane", at="n", color=GIVEN)
fig("dandelin", p)

pa = Plot("chord", (-3, 3), (-3, 3), 32); r = 2.5; h = 1.5; m = R(r*r - h*h); pa.conic(A=1, C=1, F=-r*r)
pa.hline(-h, color=ASK, w=2.2); pa.seg((0, 0), (0, -h), color=ANS, w=2.4); pa.seg((0, 0), (m, -h), color=GIVEN, expect=r); pa.perp((0, 0), (0, -h), (m, -h))
pa.dot((0, 0), "$C$", at="n"); on = lambda x, y: x*x + y*y - r*r; pa.dot((m, -h), "$B$", at="se", on=on); pa.dot((-m, -h), "$A$", at="sw", on=on); pa.dot((0, -h), "$N$", at="s", r=2.6)
pa.text((0, -h/2), "$p$", at="w", color=ANS); pa.text((m/2, -h/2), "$r$", at="ne", color=GIVEN)
pb = Plot("tang", (-2.2, 3.8), (-3, 3), 32); r = 2.0; D = 3.4; pb.conic(A=1, C=1, F=-r*r); tx = r*r/D; ty = R(r*r - tx*tx); T = (tx, ty); P = (D, 0)
for s in (1, -1): pb.seg(P, (tx, s*ty), color=ASK, w=2.4, expect=R(D*D - r*r))
pb.seg((0, 0), T, color=GIVEN, expect=r); pb.seg((0, 0), P, color=HELP, dash=DASH); pb.perp((0, 0), T, P)
pb.dot((0, 0), "$C$", at="w"); pb.dot(P, "$P$", at="n"); pb.dot(T, "$T$", at="ne", on=lambda x, y: x*x + y*y - r*r); pb.dot((tx, -ty), r"$T\prime$", at="se")
pb.text((tx/2, ty/2), "$r$", at="w", color=GIVEN)
fig("circle_line", panels([pa, pb], 2, ["a chord", "two tangents from $P$"]))

p = Plot("auxiliary", (-3.7, 3.7), (-3.6, 3.7), 48); a, b = 3, 1.8; p.axes()
p.conic(A=1, C=1, F=-a*a, color=HELP, w=1.8, dash=DASH); p.conic(A=1/a/a, C=1/b/b, F=-1); th = 50; t = rad(th)
Q = (a*cos(t), a*sin(t)); P = (a*cos(t), b*sin(t)); N = (a*cos(t), 0)
p.seg((0, 0), Q, color=ORANGE, expect=a); p.seg(Q, N, color=HELP, dash="4 3"); p.angle((0, 0), N, Q, r"$\theta$", expect=th, r=32, color=ORANGE); p.perp((0, 0), N, P)
p.dot(Q, "$Q$", at="ne", on=lambda x, y: x*x + y*y - a*a); p.dot(P, "$P$", at="ne", color=ASK, on=ell(a, b)); p.dot(N, "$N$", at="s", r=2.8)
p.text((2.3, 2.2), "auxiliary circle", at="ne", color="#455a64"); fig("auxiliary", p)

p = Plot("focal_chord", (-2.4, 5.4), (-3, 5), 46); a = 1; t = 2; P = (a*t*t, 2*a*t); Q = (a/t/t, -2*a/t); F = (1, 0); S = (-a, a*(t - 1/t))
p.axes(origin=None); p.text((.12, 0), "$O$", at="se"); p.conic(C=1, D=-4*a); p.vline(-a, color=ASK, w=2.2); p.seg(P, Q, color=ANS, w=2.4, expect=a*(t + 1/t)**2)
assert abs((F[0]-P[0])*(Q[1]-P[1]) - (F[1]-P[1])*(Q[0]-P[0])) < 1e-9
for X in (P, Q): p.seg(S, X, color=ORANGE, w=2)
tm = lambda x, y, X: X[1]*y - 2*a*(x + X[0]); assert abs(tm(*S, P)) < 1e-9 and abs(tm(*S, Q)) < 1e-9        # both really are tangents
p.perp(P, S, Q); on = par(a); p.dot(P, "$P(t)$", at="se", on=on); p.dot(Q, on=on); p.text((Q[0] + .12, Q[1]), r"$Q(-1/t)$", at="e"); p.dot(F, "$F$", at="se", color=GIVEN); p.dot(S, "$S$", at="w", color=ORANGE)
p.text((-a, -2.7), "directrix", at="w", color=ASK); fig("focal_chord", p)

p = Plot("reflect", (-3.2, 5), (-1.6, 4.6), 46); a = 1; t = 1.5; P = (a*t*t, 2*a*t); T = (-a*t*t, 0); F = (a, 0)
p.axes(origin=None); p.curve(lambda x: 2*R(a*x), 0, 5); p.curve(lambda x: -2*R(a*x), 0, 5); p.equal((F, T), (F, P))
p.line(T, P, color=ORANGE, w=1.8); p.arrow((4.9, P[1]), P, color=ASK, w=2.2); p.arrow(P, F, color=ASK, w=2.2)
al = math.degrees(math.atan2(P[1] - T[1], P[0] - T[0])); up = (P[0] + 1, P[1] + 1*(P[1]-T[1])/(P[0]-T[0]))
p.angle(P, (4.9, P[1]), up, r"$\phi$", expect=al, r=30); p.angle(P, T, F, r"$\phi$", expect=al, r=30); p.angle(T, F, P, r"$\phi$", expect=al, r=34)
p.dot(P, "$P$", at="n", on=par(a)); p.dot(T, "$T$", at="s"); p.dot(F, "$F$", at="s", color=GIVEN); p.text((3.9, P[1]), "incoming ray", at="s", color=ASK); p.text((-1.5, .55), "tangent", at="nw", color=ORANGE)
fig("reflect", p)

pa = Plot("rect1", (-2.6, 2.6), (-2.6, 2.6), 32); pa.axes(); pa.conic(A=1, C=-1, F=-1.44)
for m in (1, -1): pa.line((0, 0), (1, m), color=ORANGE, w=1.6, dash=DASH)
pb = Plot("rect2", (-2.6, 2.6), (-2.6, 2.6), 32); pb.axes(); assert pb.conic(B=1, F=-.72) == "hyperbola"; k = R(.72); pb.dot((k, k), "$(c, c)$", at="ne", on=lambda x, y: x*y - .72, size=13)
fig("rectangular", panels([pa, pb], 2, ["$x^2 - y^2 = a^2$", "$xy = c^2$"]))

p = Plot("shifted", (-1.6, 7.4), (-3, 5), 42); p.axes(); p.conic(A=9, C=16, D=-54, E=-32, F=-47)      # 9(x-3)^2 + 16(y-1)^2 = 144
c = R(7); C = (3, 1); p.arrow((-1.4, 1), (7.4, 1), color=ORANGE, w=1.4, dash=DASH); p.arrow((3, -2.6), (3, 4.9), color=ORANGE, w=1.4, dash=DASH)
f = lambda x, y: 9*(x-3)**2 + 16*(y-1)**2 - 144; p.text((7.3, 1), "$X$", at="n", color=ORANGE); p.text((3, 4.8), "$Y$", at="e", color=ORANGE)
p.dot((7, 1), "$(7, 1)$", at="se", on=f, size=13); p.dot((-1, 1), "$(-1, 1)$", at="nw", on=f, size=13); p.dot((3 + c, 1), "$F_2$", at="s", color=GIVEN); p.dot((3 - c, 1), "$F_1$", at="s", color=GIVEN); p.dot(C, "$(3, 1)$", at="se")
fig("shifted", p)

# ================================================================ exercises
p = Plot("arch_parabola", (-3.2, 3.2), (-11, 1), 30); g = lambda x: -1.6*x*x; p.axes(origin=None); p.text((0, 0), "$O$", at="nw"); p.curve(g, -2.5, 2.5)
f = lambda x, y: x*x + .625*y; w = R(1.25); p.seg((-2.5, -10), (2.5, -10), color=HELP); p.dot((2.5, -10), "$(2.5, -10)$", at="e", on=f, size=13); p.dot((-2.5, -10), on=f)
p.seg((-w, -2), (w, -2), color=ASK, w=2.4); p.dot((w, -2), "$(x, -2)$", at="e", on=f, size=13); p.dot((-w, -2), on=f); p.dim((-2.5, -10.6), (2.5, -10.6), "", expect=5); p.text((1.2, -10.6), "5 m", at="s", color="#455a64"); fig("arch_parabola", p)

p = Plot("bridge", (-58, 64), (-11.5, 34), 3.4, yunit=5.2); g = lambda x: 24*x*x/2500 ; p.axes(); p.curve(g, -50, 50)
for x in range(-40, 41, 10): p.seg((x, -6), (x, g(x)), color=HELP, w=1.2) if x else None
for x in (-50, 50): p.seg((x, -6), (x, g(x)), w=2.2)
p.seg((-50, -6), (50, -6), w=3); p.seg((18, -6), (18, g(18)), color=ASK, w=3); p.dot((50, 24), "$(50, 24)$", at="nw", on=lambda x, y: 2500*y - 24*x*x, size=13); p.dot((18, g(18)), color=ASK)
p.text((18, -6), "18 m from the middle", at="se", color=ASK, size=13) ; p.text((50, 8), "30 m", at="e", size=13); p.text((0, -3), "6 m", at="e", size=13); p.dim((-50, -11), (50, -11), "100 m", at="s", expect=100); fig("bridge", p)

p = Plot("arch_ellipse", (-5, 5), (-.8, 2.9), 40); p.axes(); p.param(lambda t: 4*cos(t), lambda t: 2*sin(t), 0, math.pi); y = R(39)/4
p.seg((2.5, 0), (2.5, y), color=ASK, w=2.6); p.dot((2.5, y), "$(2.5, y)$", at="ne", on=ell(4, 2), size=13); p.dot((4, 0), "$4$", at="se", size=13); p.dot((-4, 0), "$-4$", at="sw", size=13); p.dot((0, 2), "$2$", at="ne", size=13)
p.dim((2.5, -.35), (4, -.35), "1.5 m", at="s", expect=1.5, size=13); fig("arch_ellipse", p)

p = Plot("triangle_lr", (-7.5, 7.8), (-1.5, 5.5), 24); p.region([(0, 0), (6, 3), (-6, 3)], fill=FILL_ORANGE); p.axes(); p.conic(A=1, E=-12); f = lambda x, y: x*x - 12*y
for s in (1, -1): p.seg((0, 0), (6*s, 3), color=ORANGE); p.dot((6*s, 3), f"$({6*s}, 3)$", at="se" if s > 0 else "sw", on=f, size=13)
p.seg((-6, 3), (6, 3), color=ANS, w=2.6, expect=12); p.dot((0, 3), "$F(0, 3)$", at="ne", color=GIVEN, size=13); fig("triangle_lr", p)

p = Plot("triangle_eq", (-2, 14.5), (-8, 8), 22); a = 1; l = 8*a*R(3); A, B = (l*R(3)/2, l/2), (l*R(3)/2, -l/2); p.region([(0, 0), A, B], fill=FILL_ORANGE); p.axes(); p.conic(C=1, D=-4*a)
p.equal(((0, 0), A), (A, B), (B, (0, 0)))
for q, r_ in (((0, 0), A), (A, B), (B, (0, 0))): p.seg(q, r_, color=ORANGE)
M = (A[0], 0); p.angle((0, 0), M, A, "30°", expect=30, r=44, lr=66); p.perp((0, 0), M, A); p.dot(A, "$P$", at="n", on=par(a)); p.dot(B, "$Q$", at="s", on=par(a)); p.dot(M, "$M$", at="se", r=2.8); p.text((A[0]/2, A[1]/2), "$l$", at="nw"); p.text((A[0], A[1]/2), r"$\frac{l}{2}$", at="e")
fig("triangle_eq", p)
# ================================================================ figures for the tests (nothing here may give an answer away)
p = Plot("test_ellipse", (-9, 9), (-12, 12.5), 13); p.axes(); p.conic(A=1/36, C=1/100, F=-1); E_ = ell(6, 10)
for q, l, w_ in (((6, 0), "$6$", "se"), ((-6, 0), "$-6$", "sw"), ((0, 10), "$10$", "ne"), ((0, -10), "$-10$", "se")): p.dot(q, l, at=w_, on=E_)
fig("test_ellipse", p)

p = Plot("test_parabola", (-15, 15.5), (-13.5, 3), 13); p.axes(); p.conic(A=1, E=16)
p.dot((12, -9), "$P(12, -9)$", at="w", on=lambda x, y: x*x + 16*y); fig("test_parabola", p)

p = Plot("test_chord", (-8.6, 9.6), (-8.4, 9.6), 19); p.axes(origin=None); p.conic(A=1, C=1, F=-50); p.seg((-4.4, 9.55), (8.2, .1), color=ASK, w=2.4)
A, B = (7, 1), (-1, 7); on = lambda x, y: x*x + y*y - 50; p.seg((0, 0), A); p.seg((0, 0), B); p.perp(A, (0, 0), B, s=12)
p.dot(A, "$A$", at="ne", on=on); p.dot(B, "$B$", at="n", on=on); p.dot((0, 0), "$O$", at="sw"); p.text((-6.2, 9.1), "$3x + 4y = k$", at="sw", color=ASK); fig("test_chord", p)

p = Plot("test_equilateral", (-3.4, 3.5), (-3.2, 3.3), 42); c = R(3); L, M, F1 = (c, 2), (c, -2), (-c, 0); p.equal((L, M), (M, F1), (F1, L))
p.region([L, M, F1], fill=FILL_ORANGE); p.axes(); p.conic(A=1, C=-1/2, F=-1); on = lambda x, y: x*x - y*y/2 - 1
for q, r_ in ((L, M), (M, F1), (F1, L)): p.seg(q, r_, color=ORANGE)
p.dot(L, "$L$", at="e", on=on); p.dot(M, r"$M$", at="e", on=on); p.dot(F1, "$F_1$", at="sw", color=GIVEN); p.dot((c, 0), "$F_2$", at="se", color=GIVEN); fig("test_equilateral", p)

p = Plot("test_passage", (-3.1, 4.4), (-3.9, 4), 40); p.axes(); p.conic(A=1, C=1, F=-5, color=ORANGE); p.conic(C=1, D=-4)
for y, n in ((2, "A"), (-2, "B")): p.dot((1, y), f"${n}$", at="n" if y > 0 else "s", on=lambda x, y: abs(y*y - 4*x) + abs(x*x + y*y - 5))
fig("test_passage", p)

print("drawn:", len(os.listdir(OUT)))
