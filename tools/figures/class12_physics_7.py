"""Figures for class 12 physics Ch 7, Alternating Current. Voltages blue, currents orange, power green.
No phase is typed in by hand: ac() gives the complex impedance of a part, and every arrow and every curve is worked out from it.
Curves of switched circuits are integrated step by step and compared with the marked values."""
import os, sys, math, cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *
from class12_physics_3 import cap, cell, res, key, wire, meter, cur
from class12_physics_4 import T16, rect, ellipse, CUR

OUT = out_dir(__file__, "class12/physics/7")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
pi, cos, sin, sqrt, exp = math.pi, math.cos, math.sin, math.sqrt, math.exp
V, I, PW = "#1565c0", CUR, "#2e7d32"
LV, LI, LP = "#bbdefb", "#ffe0b2", "#c8e6c9"
def T(f, p, s, **kw): T16(f, p, s, **kw)

# ---------------------------------------------------------------- physics
def ac(kind, x, w=1.):
    """Complex impedance: a current phasor times this gives the voltage phasor (turning anticlockwise)."""
    return {"R": complex(x, 0), "L": 1j * w * x, "C": 1 / (1j * w * x)}[kind]
def deg(z): return math.degrees(cmath.phase(z))
def c2(z, k=1.): return P(z.real * k, z.imag * k)

# ---------------------------------------------------------------- symbols on the straight wire a -> b
def _m(a, b): return dirto(a, b), mul(add(a, b), .5)
def src(f, a, b, s=None, off=30, r=16, **kw):
    t, m = _m(a, b); f.seg(a, along(m, t + 180, r)); f.seg(along(m, t, r), b); f.circle(m, r, color=INK, w=2.2)
    f.path([P(m[0] - 9 + 18 * i / 24, m[1] + 6 * sin(2 * pi * i / 24)) for i in range(25)], color=INK, w=2)
    if s: T(f, along(m, t + 90, off), s, **kw)
def coil(f, a, b, s=None, off=24, side=1, n=4, r=7, **kw):
    t, m = _m(a, b); u = along(m, t + 180, n * r); f.seg(a, u); f.seg(along(m, t, n * r), b); ps = []
    for k in range(n):
        c = along(u, t, (2 * k + 1) * r); ps += [along(along(c, t, -r * cos(pi * i / 14)), t + 90 * side, r * 1.25 * sin(pi * i / 14)) for i in range(15)]
    f.path(ps, color=INK, w=2.4)
    if s: T(f, along(m, t + 90, off), s, **kw)
def diode(f, a, b, s=None, off=24):
    t, m = _m(a, b); u, v = along(m, t + 180, 9), along(m, t, 9); f.seg(a, u); f.seg(v, b); f.poly([along(u, t + 90, 10), along(u, t - 90, 10), v], fill=INK); f.seg(along(v, t + 90, 10), along(v, t - 90, 10), w=3)
    if s: T(f, along(m, t + 90, off), s)
def gap(f, a, b, s, w=40, h=26, fill="#eceff1"):
    m = mul(add(a, b), .5); rect(f, m[0] - w / 2, m[1] - h / 2, w, h, fill); T(f, m, s)
def ring(f, x, y, w, h, top, bottom):
    """Closed rectangle: the parts in top and bottom are drawn on equal pieces of the two long sides."""
    for parts, yy in ((top, y + h), (bottom, y)):
        n = len(parts)
        for k, d in enumerate(parts): d(P(x + w * k / n, yy), P(x + w * (k + 1) / n, yy))
    f.seg(P(x, y), P(x, y + h)); f.seg(P(x + w, y), P(x + w, y + h))
def ph(f, o, z, k, color, s=None, off=18, side=0, w=2.8):
    """Phasor: arrow from o along the complex number z."""
    q = add(o, c2(z, k)); f.arrow(o, q, color=color, w=w)
    if s: a = dirto(o, q); T(f, along(along(q, a, off), a + 90, side), s, color=color)
    return q

# ---------------------------------------------------------------- 7.1 to 7.3
@fig
def sine(f):
    g = Graph(f, (0, 0), 440, 170, (0, 2.25), (-1.15, 1.15)); g.axes("*t*", "*v*"); g.curve(lambda t: sin(2 * pi * t), 0, 2.2, color=V, n=160, w=3)
    r = 1 / sqrt(2); close(area(lambda t: sin(2 * pi * t) ** 2, 0, 1), r * r, "rms", 1e-6)
    g.hline(1); g.ytick(1, "*v*_m"); g.hline(r, color=PW); g.ytick(r, "*V*", color=PW); g.ytick(-1, "−*v*_m"); g.hline(-1); g.xtick(1); g.xtick(2); T(f, add(g.at(1, 0), (12, -14)), "*T*"); T(f, add(g.at(2, 0), (14, -14)), "2*T*")
    a, b = g.at(.25, 1), g.at(1.25, 1); f.dim(add(a, (0, 14)), add(b, (0, 14)), "*T*", 12); T(f, add(g.at(1.68, r), (0, 12)), "*V* = 0.707 *v*_m", color=PW)
def two(f, o, w, h, i_of, ph0=0., names=True, end=1.12):
    g = Graph(f, o, w, h, (0, end), (-1.15, 1.15)); g.axes("*ωt*", ""); g.curve(lambda t: sin(2 * pi * t), 0, end - .04, color=V, w=2.8); g.curve(i_of, 0, end - .04, color=I, w=2.8); return g
@fig
def resistor(f):
    z = ac("R", 1.); close(deg(1 / z), 0, "in phase"); ring(f, 0, 20, 130, 90, [lambda a, b: res(f, a, b, "*R*")], [lambda a, b: src(f, a, b, "*v*", -28)])
    g = two(f, P(190, 0), 280, 140, lambda t: .62 * sin(2 * pi * t)); T(f, add(g.at(.25, 1), (0, 13)), "*v*", color=V); T(f, add(g.at(.25, .62), (0, -14)), "*i*", color=I)
    for x, s in ((.5, "π"), (1, "2π")): g.xtick(x); T(f, add(g.at(x, 0), (11, 14) if x < 1 else (15, -14)), s, size=15)
@fig
def power(f):
    p = lambda t: sin(2 * pi * t) ** 2; close(area(p, 0, 1), .5, "mean", 1e-6); close(area(lambda t: max(p(t) - .5, 0), 0, 1), area(lambda t: max(.5 - p(t), 0), 0, 1), "humps fill gaps", 1e-4)
    g = Graph(f, (0, 0), 420, 140, (0, 1.6), (0, 1.1)); up = lambda t: max(p(t), .5); lo = lambda t: min(p(t), .5)
    n = 200; pts = [1.5 * k / n for k in range(n + 1)]
    f.fill([g.at(t, up(t)) for t in pts] + [g.at(1.5, .5), g.at(0, .5)], "#a5d6a7"); f.fill([g.at(t, lo(t)) for t in pts] + [g.at(1.5, .5), g.at(0, .5)], "#eceff1")
    g.axes("*t*", "*p*"); g.curve(p, 0, 1.5, color=PW, n=160, w=3); g.hline(.5, 0, 1.55, color=INK); g.ytick(1, "*i*_m^2*R*"); g.ytick(.5, "*P*"); g.xtick(.5, "½ *T*"); g.xtick(1, "*T*"); T(f, P(g.at(1.5, .5)[0] + 8, g.at(0, .5)[1] + 13), "mean", anchor="start")
@fig
def phasor(f):
    k, a = 90, 40; f.circle(P(0, 0), k, color=GREY, dash="4 4"); f.arrow(P(-108, 0), P(116, 0), w=1.6, head=8); f.arrow(P(0, -108), P(0, 118), w=1.6, head=8); q = ph(f, P(0, 0), cmath.rect(1, d2r(a)), k, V)
    T(f, along(P(0, 0), a + 14, 56), "*v*_m", color=V); f.angle(P(0, 0), 0, a, "", expect=a, r=30, color=INK); T(f, along(P(0, 0), a / 2, 48), "*ωt*")
    f.carc(P(0, 0), k + 12, a + 14, a + 48, color=INK, w=2); e = along(P(0, 0), a + 48, k + 12); f.arrow(along(e, a + 48 - 90, 6), along(e, a + 48 + 90, 9), w=2, head=9)
    g = Graph(f, (175, -k), 290, 2 * k, (0, 385), (-1, 1)); g.axes("*ωt*", "*v*"); g.curve(lambda x: sin(d2r(x)), 0, 375, color=V, n=140, w=2.8); p = g.at(a, sin(d2r(a))); close(p[1], q[1], "same height", 1e-6)
    f.seg(q, p, color=GREY, dash="5 4", w=1.6); f.dot(p, color=V); f.arrow(P(q[0], 0), q, color=RED, w=2.2); f.arrow(g.at(a, 0), p, color=RED, w=2.2); T(f, P(q[0] - 26, -16), "*v*_m sin *ωt*", color=RED, size=15); g.xtick(180); T(f, add(g.at(180, 0), (12, 14)), "π")
@fig
def addph(f):
    a, b = cmath.rect(3, 0), cmath.rect(4, pi / 2); s = a + b; close(abs(s), 5, "sum"); close(deg(s), 53.13, "angle", .01); k = 38; o = P(0, 0)
    ph(f, o, a, k, V); ph(f, o, b, k, V); q = ph(f, o, s, k, RED); f.seg(c2(a, k), q, color=GREY, dash="5 4", w=1.6); f.seg(c2(b, k), q, color=GREY, dash="5 4", w=1.6)
    T(f, P(1.5 * k, -16), "3.0", color=V); T(f, P(-20, 2 * k), "4.0", color=V); T(f, add(c2(s, k * .62), (18, -8)), "5.0", color=RED); f.carc(o, 28, 0, deg(s), color=INK, w=1.8); T(f, along(o, 26, 50), "53°"); f.right(o, 0, 11)

# ---------------------------------------------------------------- 7.4, 7.5: one part
def onepart(f, kind, draw, vname, iname):
    z = ac(kind, 1.); d = deg(1 / z); ring(f, 0, 25, 104, 90, [draw], [lambda a, b: src(f, a, b, "*v*", -28)])
    o = P(178, 62); a = 55; ph(f, o, cmath.rect(1, d2r(a)), 66, V, vname); ph(f, o, cmath.rect(1, d2r(a + d)), 50, I, iname); f.right(o, a if d > 0 else a + d, 11, color=INK); f.arrow(P(o[0] - 30, o[1]), P(o[0] + 78, o[1]), w=1.2, head=7, color=GREY)
    g = two(f, P(300, 0), 220, 125, lambda t: .7 * sin(2 * pi * t + d2r(d))); return d, g
@fig
def inductor(f):
    d, g = onepart(f, "L", lambda a, b: coil(f, a, b, "*L*"), "*v*_m", "*i*_m"); close(d, -90, "coil: current behind")
    T(f, add(g.at(.25, 1), (0, 13)), "*v*", color=V); T(f, add(g.at(.5, .7), (6, 13)), "*i*", color=I); a, b = g.at(.25, -1.1), g.at(.5, -1.1); g.vline(.25, -1.1, 1, w=1.2); g.vline(.5, -1.1, .7, w=1.2); f.dim(a, b, "¼ *T*", -13)
    slope_i = slope(lambda t: -cos(2 * pi * t), .1); assert slope_i > 0 and sin(2 * pi * .1) > 0
@fig
def capacitor(f):
    d, g = onepart(f, "C", lambda a, b: cap(f, a, b, "*C*"), "*v*_m", "*i*_m"); close(d, 90, "capacitor: current ahead")
    T(f, add(g.at(.27, 1), (6, 13)), "*v*", color=V); T(f, add(g.at(1, .7), (0, 13)), "*i*", color=I); g.vline(1, -1.1, .7, w=1.2); g.vline(.75, -1.1, 0, w=1.2)
    assert sin(2 * pi * 1. + pi / 2) > .999 and abs(sin(2 * pi * .25 + pi / 2)) < 1e-9
    f.dim(g.at(0, 1.02), g.at(.25, 1.02), "¼ *T*", 13); g.vline(.25, 0, 1, w=1.2)
@fig
def coilpower(f):
    p = lambda t: -sin(2 * pi * t) * cos(2 * pi * t) * 2; close(area(p, 0, 1), 0, "mean", 1e-9); g = Graph(f, (0, 0), 420, 130, (0, 1.12), (-1.15, 1.15))
    for a, b, c in ((0, .25, "#ffcdd2"), (.25, .5, LP), (.5, .75, "#ffcdd2"), (.75, 1, LP)): g.y0 = 0; g.shade(p, a, b, c)
    g.axes("*t*", "*p*"); g.curve(p, 0, 1, color=PW, w=3, n=120); g.xtick(1); T(f, add(g.at(1, 0), (13, 13)), "*T*"); g.xtick(.5); T(f, add(g.at(.5, 0), (17, 13)), "½ *T*")
    for x, s, y in ((.125, "back", -.45), (.375, "in", .45), (.625, "back", -.45), (.875, "in", .45)): T(f, g.at(x, y), s, size=15); assert p(x) * y > 0
@fig
def reactance(f):
    g = Graph(f, (0, 0), 320, 200, (0, 2.6), (0, 2.6)); g.axes("*f*", "ohms"); g.curve(lambda x: x, 0, 2.5, color=V, w=3); g.curve(lambda x: 1 / x, .4, 2.5, color=I, w=3); g.curve(lambda x: .6, 0, 2.5, color=INK, w=2.4); g.vline(1, 0, 1); f.dot(g.at(1, 1)); g.xtick(1, "*f*_0")
    T(f, add(g.at(2.5, 2.5), (10, 0)), "*X*_L = 2π*fL*", color=V, anchor="start"); T(f, add(g.at(.46, 2.3), (12, 6)), "*X*_C = 1/(2π*fC*)", color=I, anchor="start"); T(f, add(g.at(2.5, .6), (10, 4)), "*R*", anchor="start")
@fig
def devicex(f):
    g = Graph(f, (0, 0), 420, 180, (0, 1.12), (-1.15, 1.15)); vv, ii = (lambda t: .62 * sin(2 * pi * t)), (lambda t: .45 * sin(2 * pi * t - pi / 2)); p = lambda t: vv(t) * ii(t) / (.62 * .45 / 2)
    close(max(p(k / 400) for k in range(401)), 1, "A tallest", 1e-6); close(area(p, 0, 1), 0, "mean", 1e-9); g.axes("*t*", "")
    g.curve(p, 0, 1, color=PW, w=3, n=140); g.curve(vv, 0, 1, color=V, w=2.6); g.curve(ii, 0, 1, color=I, w=2.6)
    T(f, add(g.at(.375, 1), (0, 13)), "A", color=PW, bold=True); T(f, add(g.at(.2, .62), (0, 13)), "B", color=V, bold=True); T(f, add(g.at(.56, .45), (14, 8)), "C", color=I, bold=True)

# ---------------------------------------------------------------- 7.6 to 7.8: series circuit
@fig
def lcr(f):
    ring(f, 0, 0, 330, 100, [lambda a, b: res(f, a, b, "*R*"), lambda a, b: coil(f, a, b, "*L*"), lambda a, b: cap(f, a, b, "*C*")], [lambda a, b: src(f, a, b, "*v* = *v*_m sin *ωt*", -30)]); cur(f, P(0, 14), P(0, 90), "*i*", 14, color=I)
@fig
def lcrph(f):
    R, XL, XC = 3., 2., 5.; zR, zL, zC = ac("R", R), ac("L", XL), ac("C", 1 / XC); Z = zR + zL + zC; k, a = 27, 62; u = cmath.rect(1, d2r(a)); close(abs(Z), sqrt(R * R + (XC - XL) ** 2), "Z"); fi = -deg(Z); close(math.tan(d2r(fi)), (XC - XL) / R, "tan")
    o = P(0, 0); ph(f, o, u * zL, k, V, "*v*_L"); ph(f, o, u * zC, k, V, "*v*_C"); q = ph(f, o, u, 128, I, "*i*", w=2.4); r = ph(f, o, u * zR, k, V, w=4); T(f, add(r, (22, -8)), "*v*_R", color=V); f.arrow(P(-50, 0), P(150, 0), w=1.2, head=7, color=GREY)
    o = P(270, 0); r = ph(f, o, u * zR, k, V); T(f, along(along(o, a, 48), a + 90, 20), "*v*_R", color=V); s = add(o, c2(u * Z, k)); f.arrow(r, s, color=V); T(f, add(mul(add(r, s), .5), (10, 16)), "*v*_C − *v*_L", color=V, anchor="start")
    f.arrow(o, s, color=RED); T(f, along(s, dirto(o, s), 16), "*v*", color=RED); f.arrow(r, along(o, a, 128), color=I, w=2.4); T(f, along(o, a, 146), "*i*", color=I); f.right(r, a + 180, 10); f.arrow(P(230, 0), P(425, 0), w=1.2, head=7, color=GREY)
    f.carc(o, 34, a - fi, a, color=INK, w=1.8); T(f, along(o, a - fi / 2, 48), "*φ*"); close(dirto(o, s), a - fi, "v behind i", 1e-6); f.carc(o, 86, 0, a - fi, color=INK, w=1.4); T(f, along(o, (a - fi) / 2, 104), "*ωt*")
@fig
def ztri(f):
    R, X = 150., 112.; z = complex(R, X); A, B, C = P(0, 0), P(R, 0), P(R, X); f.poly([A, B, C], fill="#e3f2fd"); f.right(B, 90, 12); T(f, P(R / 2, -16), "*R*"); T(f, P(R + 12, X / 2), "*X*_C − *X*_L", anchor="start"); T(f, add(c2(z, .5), (-14, 14)), "*Z*"); f.carc(A, 36, 0, deg(z), color=INK, w=1.8); T(f, along(A, deg(z) / 2, 52), "*φ*")
def lcstep(q0=1.):
    """Free oscillation, integrated in small steps with L = C = 1: charge of the upper plate and current towards it."""
    n = 4000; h = 2 * pi / n; q, i = q0, 0.; out = [(0., q, i)]
    for k in range(n): i -= h * q / 2; q += h * i; i -= h * q / 2; out.append(((k + 1) / n, q, i))
    return out
@fig
def lc(f):
    s = lcstep(); at = lambda t: s[round(t * 4000)][1:]
    for k in range(4):
        q, i = at(k / 4); x = 128 * k; w, h, y = 84, 78, 180; a, b, c, d = P(x, y), P(x, y + h), P(x + w, y + h), P(x + w, y); f.seg(b, c); f.seg(a, d); cap(f, a, b, h=13); coil(f, d, c, side=1, r=6); assert abs(q) > .999 or abs(i) > .999
        if abs(q) > .5:
            up = 1 if q > 0 else -1
            for dx in (-8, 8): T(f, P(x + dx, y + h / 2 + 15), "+" if up > 0 else "−", color=RED if up > 0 else BLUE, bold=True, size=17); T(f, P(x + dx, y + h / 2 - 15), "−" if up > 0 else "+", color=BLUE if up > 0 else RED, bold=True, size=17)
        else:                                                    # i > 0 runs towards the upper plate: right to left on the top wire
            m = P(x + w / 2, y + h + 12); f.arrow(add(m, (16 if i > 0 else -16, 0)), add(m, (-16 if i > 0 else 16, 0)), color=I, w=2.4, head=10); T(f, add(m, (0, 14)), "*i*_m", color=I)
        T(f, P(x + w / 2, y - 20), ("*t* = 0", "¼ *T*", "½ *T*", "¾ *T*")[k], size=15)
    g = Graph(f, (0, 0), 460, 120, (0, 1.08), (-1.15, 1.15)); g.axes("*t*", ""); f.path([g.at(t, q) for t, q, i in s[::40]], color=V, w=2.8); f.path([g.at(t, .75 * i) for t, q, i in s[::40]], color=I, w=2.8)
    T(f, add(g.at(.04, 1), (14, 6)), "*q*", color=V); T(f, add(g.at(.75, .75), (0, 13)), "*i*", color=I)
    for t in (.25, .5, .75, 1): g.xtick(t)
@fig
def resonance(f):
    L, C, vm = 1e-3, 1e-9, 100.; w0 = 1 / sqrt(L * C); close(w0, 1e6, "w0", 1); im = lambda R: (lambda w: vm / abs(ac("R", R) + ac("L", L, w * 1e6) + ac("C", C, w * 1e6))); close(im(100)(1), 1, "100"); close(im(200)(1), .5, "200")
    g = Graph(f, (0, 0), 380, 210, (.5, 2.), (0, 1.1)); g.axes("*ω* (10^6 rad/s)", "*i*_m (A)"); g.curve(im(100), .5, 2, color=V, n=240, w=3); g.curve(im(200), .5, 2, color=I, n=240, w=3)
    for x in (.5, 1, 1.5, 2): g.xtick(x, f"{x:.1f}")
    for y in (.5, 1): g.ytick(y, f"{y:.1f}")
    g.vline(1, 0, 1.0); T(f, add(g.at(1.08, .82), (4, 0)), "*R* = 100 Ω", color=V, anchor="start"); T(f, add(g.at(1.17, .42), (6, 6)), "*R* = 200 Ω", color=I, anchor="start")

# ---------------------------------------------------------------- 7.9 and 7.10
@fig
def pavg(f):
    fi = pi / 3; p = lambda t: sin(2 * pi * t) * sin(2 * pi * t + fi); m = area(p, 0, 1); close(m, .25, "mean", 1e-6); g = Graph(f, (0, 0), 420, 150, (0, 1.12), (-.35, .85)); z = [0, .5 - fi / 2 / pi, .5, 1 - fi / 2 / pi, 1]
    for a, b in zip(z, z[1:]): g.y0 = 0; g.shade(p, a, b, LP if p((a + b) / 2) > 0 else "#ffcdd2")
    g.axes("*t*", "*p*"); g.curve(p, 0, 1, color=PW, w=3, n=140); g.hline(m, 0, 1.05, color=INK); g.ytick(m, "*P*"); T(f, add(g.at(.415, -.2), (0, -26)), "back into the source", size=15); g.xtick(1); T(f, add(g.at(1, 0), (12, -14)), "*T*"); assert p(.42) < 0; g.hline(.75, 0, 1.0); g.ytick(.75, "¾ *v*_m*i*_m"); close(max(p(k / 600) for k in range(601)), .75, "top", 1e-6)
@fig
def wattless(f):
    a = -52; k = 160; o = P(0, 0); u = cmath.rect(1, d2r(a)); f.arrow(o, P(225, 0), color=V); T(f, P(238, 0), "*V*", color=V); q = ph(f, o, u, k, I); T(f, along(q, a, 16), "*I*", color=I); x = P(q[0], 0); f.arrow(P(0, 0), x, color="#bf360c", w=4); f.arrow(x, q, color=I, w=2.2, dash="6 4"); f.right(x, 180, 10, color=GREY)
    T(f, P(x[0] / 2, 16), "*I* cos *φ*", color="#bf360c"); T(f, P(x[0] + 10, q[1] / 2), "*I* sin *φ* (wattless)", color=I, anchor="start"); f.carc(o, 34, a, 0, color=INK, w=1.8); T(f, along(o, a / 2, 48), "*φ*"); f.arrow(o, P(0, -q[1]), color="#6a1b9a"); T(f, P(10, -q[1] - 10), "current of the capacitor", color="#6a1b9a", anchor="start"); close(-q[1], k * sin(d2r(52)), "cancels", 1e-6)
@fig
def transformer(f):
    core = "#b0bec5"; pc, sc = I, V
    rect(f, 0, 0, 220, 180, core); rect(f, 30, 30, 60, 120, "#ffffff"); rect(f, 130, 30, 60, 120, "#ffffff")
    for y in range(40, 146, 13):
        for x in (82, 138): f.ball(P(x, y), 5, fill=LI, color=pc)
        for x in (64, 156): f.ball(P(x, y), 5, fill=LV, color=sc)
    T(f, P(110, -20), "(a) one over the other", size=15); T(f, P(110, 90), "core", size=15)
    x0 = 300; rect(f, x0, 0, 190, 180, core); rect(f, x0 + 36, 36, 118, 108, "#ffffff")
    def wind(x, w, n, col, out):
        ys = [50 + 80 * i / (n - 1) for i in range(n)]
        for y in ys: f.path([P(x - 5, y - 4), P(x + w + 5, y + 4)], color=col, w=3.2)
        a, b = (P(x - 5, ys[0] - 4), P(x - 5, ys[-1] - 4)) if out < 0 else (P(x + w + 5, ys[0] + 4), P(x + w + 5, ys[-1] + 4))
        for q in (a, b): f.seg(q, add(q, (30 * out, 0)), color=col, w=2.4)
    wind(x0, 36, 5, pc, -1); wind(x0 + 154, 36, 10, sc, 1); T(f, P(x0 + 48, 90), "*N*_p", color=pc, anchor="start"); T(f, P(x0 + 143, 90), "*N*_s", color=sc, anchor="end"); T(f, P(x0 + 95, -20), "(b) on two limbs", size=15)
    T(f, P(x0 - 40, 90), "*V*_p", color=pc); T(f, P(x0 + 230, 90), "*V*_s", color=sc)
@fig
def grid(f):
    xs = (0, 118, 330, 448); names = (("power", "station"), ("step-up", "transformer"), ("step-down", "transformer"), ("houses",))
    for x, n in zip(xs, names):
        for j, s in enumerate(n): T(f, P(x + 35, -18 - 18 * j), s, size=15)
    rect(f, 0, 0, 70, 50, "#cfd8dc"); src(f, P(12, 25), P(58, 25)) 
    for x, a, b in ((118, 3, 7), (330, 7, 3)):
        rect(f, x, 0, 70, 50, "#ffffff")
        for cx, n in ((x + 20, a), (x + 50, b)): f.path([P(cx - 6 + 12 * (i % 2), 8 + 34 * i / (2 * n)) for i in range(2 * n + 1)], color=I if cx < x + 35 else V, w=2)
        for d in (-2, 2): f.seg(P(x + 35 + d, 6), P(x + 35 + d, 44), w=1.8, color=GREY)
    f.poly([P(452, 0), P(514, 0), P(514, 32), P(483, 54), P(452, 32)], fill="#ffe0b2")
    for y in (14, 36): f.seg(P(70, y), P(118, y)); f.seg(P(400, y), P(452, y if y < 30 else 30)) if y < 30 else f.seg(P(400, 30), P(452, 30))
    for x in (222, 296): f.seg(P(x, 0), P(x, 96), w=3, color=GREY); f.seg(P(x - 14, 84), P(x + 14, 84), w=3, color=GREY)
    for d, y in ((-12, 36), (12, 14)):
        pts = [P(188, y), P(222 + d, 80)]; f.path(pts, color=INK, w=1.8); f.path([P(222 + d + 74 * i / 20, 80 - 12 * (1 - (i / 10 - 1) ** 2)) for i in range(21)], color=INK, w=1.8); f.path([P(296 + d, 80), P(330, y)], color=INK, w=1.8)
    T(f, P(259, 112), "high voltage, small current", size=15)

# ---------------------------------------------------------------- JEE part
def rk(fn, x, t1, n=2000):
    h = t1 / n; out = [(0., x)]
    for k in range(n): t = k * h; a = fn(t, x); b = fn(t + h / 2, x + h * a / 2); c = fn(t + h / 2, x + h * b / 2); d = fn(t + h, x + h * c); x += h * (a + 2 * b + 2 * c + d) / 6; out.append((t + h, x))
    return out
def expo(f, up, dn, yl, yr, upl, dnl, cu, cd):
    a = rk(lambda t, x: up - x if up else -x, 0. if up else 1., 4.6); b = rk(lambda t, x: -x, 1., 4.6)
    for o, s, yn, top, c in ((P(0, 0), a, yl, upl, cu), (P(290, 0), b, yr, dnl, cd)):
        g = Graph(f, o, 200, 130, (0, 4.7), (0, 1.12)); g.axes("*t*", yn); f.path([g.at(t, x) for t, x in s[::25]], color=c, w=3); g.hline(1); g.ytick(1, top); x1 = s[round(2000 / 4.6)][1]; g.xtick(1, "*τ*"); g.vline(1, 0, x1); g.hline(x1, 0, 1); g.ytick(x1, "63 %" if x1 > .5 else "37 %", size=14); close(x1, 1 - exp(-1) if x1 > .5 else exp(-1), "after tau", 1e-3); g.xtick(3, "3*τ*")
@fig
def lrgrow(f): expo(f, 1, 1, "*i*", "*i*", "*ε*/*R*", "*i*_0", I, I)
@fig
def rc(f): expo(f, 1, 1, "*v*_C", "*i*", "*ε*", "*ε*/*R*", V, I)
@fig
def switching(f):
    a, tau, th = d2r(75), math.tan(d2r(75)), 0.; st = lambda x: sin(x + th - a); ex = lambda x: -sin(th - a) * exp(-x / tau); s = rk(lambda x, i: (sin(x + th) / cos(a) - i) / tau, 0., 26., 5200)
    close(max(abs(i - st(x) - ex(x)) for x, i in s), 0, "sum solves the circuit", 1e-6); g = Graph(f, (0, 0), 430, 200, (0, 26.5), (-1.1, 1.75)); g.axes("*t*", "*i*"); g.curve(st, 0, 26, color=V, n=300, w=1.6); g.curve(ex, 0, 26, color=PW, w=2, dash="7 4"); f.path([g.at(x, i) for x, i in s[::20]], color=I, w=3)
    T(f, add(g.at(3.1, 1.6), (12, 4)), "whole current", color=I, anchor="start"); T(f, add(g.at(12, ex(12)), (6, 90)), "extra part", color=PW); f.seg(add(g.at(12, ex(12)), (6, 80)), add(g.at(12, ex(12)), (2, 6)), color=PW, w=1.2); T(f, add(g.at(6.0, -1), (-6, -14)), "steady part", color=V)
@fig
def sharp(f):
    Q = 4.; im = lambda x: 1 / sqrt(1 + Q * Q * (x - 1 / x) ** 2); x1 = -1 / (2 * Q) + sqrt(1 + 1 / (4 * Q * Q)); x2 = x1 + 1 / Q; close(im(x1), 1 / sqrt(2), "w1"); close(im(x2), 1 / sqrt(2), "w2"); close(x1 * x2, 1, "product")
    g = Graph(f, (0, 0), 360, 190, (.5, 1.6), (0, 1.1)); g.axes("*ω*", "*I*"); g.curve(im, .5, 1.6, color=V, n=240, w=3); g.hline(1 / sqrt(2), .5, x2 + .12); g.ytick(1 / sqrt(2), "0.707 *I*_{max}"); g.ytick(1, "*I*_{max}"); g.hline(1, .5, 1); g.vline(1, 0, 1); g.xtick(1, "*ω*_0")
    for x, s, d in ((x1, "*ω*_1", -6), (x2, "*ω*_2", 6)): g.vline(x, 0, 1 / sqrt(2)); g.xtick(x, s, dx=d); f.dot(g.at(x, im(x)))
    f.dim(g.at(x1, .2), g.at(x2, .2), "", 14); T(f, add(g.at(x2, .2), (8, 0)), "Δ*ω* = *R*/*L*", anchor="start", halo=True)
@fig
def parph(f):
    k = 46; IR, IC, IL = 1 / ac("R", 1 / 3.), 1 / ac("C", 3.4), 1 / ac("L", 1 / 1.6); close(deg(IC), 90, "C"); close(deg(IL), -90, "L"); o = P(0, 0); f.arrow(o, P(235, 0), color=V, w=2.4); T(f, P(248, 0), "*V*", color=V); r = ph(f, o, IR, k, I, w=3.4); T(f, add(r, (-14, -16)), "*I*_R", color=I)
    c = ph(f, o, IC, k, I); T(f, add(c, (0, 15)), "*I*_C", color=I); l = ph(f, o, IL, k, I); T(f, add(l, (0, -15)), "*I*_L", color=I); s = IR + IC + IL; q = ph(f, o, s, k, RED); T(f, add(q, (10, 10)), "*I*", color=RED, anchor="start"); f.seg(r, q, color=GREY, dash="5 4", w=1.6); T(f, add(mul(add(r, q), .5), (8, -4)), "*I*_C − *I*_L", anchor="start", size=15); close(abs(s), sqrt(9 + 1.8 ** 2), "sum")
@fig
def dimmer(f):
    th = 1 / 6.; g = Graph(f, (0, 0), 430, 170, (0, 1.12), (-1.15, 1.15)); s = lambda t: sin(2 * pi * t); g.y0 = 0; close(area(lambda t: s(t) ** 2, th, .5) / area(lambda t: s(t) ** 2, 0, .5), 1 - 1 / 3 + sin(2 * pi / 3) / 2 / pi, "part left", 1e-6)
    for a in (0, .5): g.shade(s, a + th, a + .5, LV); g.curve(s, a, a + th, color=GREY, w=1.8, dash="5 4", n=30); f.path([g.at(a, 0), g.at(a + th, 0)] + g.pts(s, a + th, a + .5, 60), color=V, w=3)
    g.axes("*ωt*", "*v*"); 
    for a, n in ((th, "*θ*"), (.5, "π"), (1, "2π")): g.xtick(a); T(f, add(g.at(a, 0), (0 if a == th else 12, -15 if a < 1 else 14)) if a != .5 else add(g.at(a, 0), (12, 14)), n)
@fig
def relay(f):
    close(12 / 50, .24, "end"); close(.24 * 150, 36, "36 V"); L, M, R = 0, 140, 270; h = 130; cell(f, P(L, 0), P(L, h), "12 V", 40); key(f, P(L, h), P(M, h), "S", closed=False); f.seg(P(L, 0), P(R, 0)); f.seg(P(M, h), P(R, h)); res(f, P(M, 0), P(M, h), "150 Ω", 40); coil(f, P(R, h / 2), P(R, h), "0.50 H", -52, side=-1, n=3); res(f, P(R, 0), P(R, h / 2), "50 Ω", -46); f.dot(P(M, 0)); f.dot(P(M, h))
    f.path([P(R - 20, 6), P(R + 18, 6), P(R + 18, h - 6), P(R - 20, h - 6), P(R - 20, 6)], color=GREY, w=1.4, dash="5 4"); T(f, P(R, -18), "relay coil", size=15)
@fig
def twocaps(f):
    w, h = 300, 120; f.seg(P(0, 0), P(w, 0)); cap(f, P(0, 0), P(0, h), "*C*_1", 34); T(f, P(-34, h / 2 - 22), "20 µF", size=15); cap(f, P(w, 0), P(w, h), "*C*_2", -34); key(f, P(0, h), P(90, h)); coil(f, P(90, h), P(200, h), "*L*"); diode(f, P(200, h), P(w, h)); T(f, P(24, h / 2 + 14), "+", color=RED, bold=True); T(f, P(24, h / 2 - 14), "−", color=BLUE, bold=True); T(f, P(-34, h / 2 + 24), "100 V", size=15)
@fig
def hf(f):
    w, y1, y2 = 420, 170, 80; q = w / 3; res(f, P(0, y1), P(q, y1), "*R*_1"); cap(f, P(q, y1), P(1.72 * q, y1), "*C*_1"); m = 2 * q; f.seg(P(1.72 * q, y1), P(m, y1)); coil(f, P(m, y1), P(w, y1), "*L*_1"); coil(f, P(0, y2), P(q, y2), "*L*_2", side=1); res(f, P(q, y2), P(m, y2), "*R*_2", -22); res(f, P(m, y2), P(w, y2), "*R*_3", -22); cap(f, P(m, y2), P(m, y1), "*C*_2", -34)
    f.seg(P(0, 0), P(0, y1)); f.seg(P(w, 0), P(w, y1)); src(f, P(0, 0), P(w, 0))
    for p in (P(m, y1), P(m, y2), P(0, y2), P(w, y2)): f.dot(p)
    om = 1e9; R1, R2, R3 = 10., 20., 30.; zl, zc = ac("L", 1e-3, om), ac("C", 1e-6, om)              # nodes: a (left), b (right), n (C1-C2-L1), k (R2-C2-R3); solve with 1 V
    Ya, Yb, Yc = 1 / (R1 + zc), 1 / zl, 1 / zc; Yd, Ye = 1 / (zl + R2), 1 / R3; det = (Ya + Yb + Yc) * (Yc + Yd + Ye) - Yc * Yc; n = (Ya * (Yc + Yd + Ye) + Yc * Yd) / det; kk = ((Ya + Yb + Yc) * Yd + Yc * Ya) / det; Z = 1 / ((1 - n) * Ya + (1 - kk) * Yd); close(abs(Z), R1 + R3, "Z at high frequency", .02)
@fig
def bw(f):
    Q = 2.5; im = lambda x: 1 / sqrt(1 + Q * Q * (x - 1 / x) ** 2) if x > 0 else 0; g = Graph(f, (0, 0), 360, 190, (0, 2.1), (0, 1.1)); w1 = sqrt(1 + 1 / 4 / Q ** 2) - 1 / 2 / Q; w2 = w1 + 1 / Q
    close(im(w1), 1 / sqrt(2), "w1"); close(im(w2), 1 / sqrt(2), "w2"); close(w1 * w2, 1, "w1 w2 = w0^2"); close(w1, .82, "0.82", .005); close(w2, 1.22, "1.22", .005)
    for x in (.2, .4, .6, .8, 1, 1.2, 1.4, 1.6, 1.8, 2.): f.seg(g.at(x, 0), g.at(x, 1.05), color="#cfd8dc", w=1)
    for y in (.1, .2, .3, .4, .5, .6, .7, .8, .9, 1.): f.seg(g.at(0, y), g.at(2.05, y), color="#cfd8dc", w=1)
    g.axes("*ω* (rad/s)", "*i*_m (A)"); g.curve(im, .02, 2.05, color=V, n=240, w=3)
    for x in (.4, .8, 1.2, 1.6, 2.): g.xtick(x, f"{x:.1f}")
    for y in (.5, 1.): g.ytick(y, f"{y:.1f}")
@fig
def square(f):
    g = Graph(f, (0, 0), 400, 150, (0, 4.3), (-2.4, 1.5)); g.axes("*t*", "*i* (A)"); pts = []
    for n in range(4): y = 1 if n % 2 == 0 else -2; pts += [g.at(n, y), g.at(n + 1, y)]
    f.path([g.at(0, 0)] + pts, color=I, w=3); g.ytick(1, "+1"); g.ytick(-2, "−2"); g.xtick(2); T(f, add(g.at(2, 0), (-12, -14)), "*T*"); g.xtick(4); T(f, add(g.at(4, 0), (16, -14)), "2*T*"); close(sqrt((1 + 4) / 2), 1.58, "rms", .002)
@fig
def parallel(f):
    w, a, b = 280, 180, 100; src(f, P(0, 0), P(w, 0), "*v*_m sin *ωt*", -30); f.seg(P(0, 0), P(0, a)); f.seg(P(w, 0), P(w, a)); res(f, P(0, a), P(w, a), "*R*"); cap(f, P(0, b), P(w / 2, b), "*C*"); coil(f, P(w / 2, b), P(w, b), "*L*"); f.dot(P(0, b)); f.dot(P(w, b)); cur(f, P(10, a), P(80, a), "*i*_1", 13, color=I); cur(f, P(4, b), P(50, b), "*i*_2", -13, color=I); cur(f, P(0, 14), P(0, 84), "*i*", 14, color=I)
@fig
def prac42(f):
    close(12 / (4 + 8), 1, "start"); close(12 / (4 + 4), 1.5, "end"); L, M, R, h = 0, 200, 320, 140; cell(f, P(L, 0), P(L, h), "12 V", 40); key(f, P(L, h), P(90, h), "S"); res(f, P(90, h), P(M, h), "4 Ω"); f.seg(P(M, h), P(R, h)); f.seg(P(L, 0), P(R, 0)); res(f, P(M, 0), P(M, h), "8 Ω", 32); coil(f, P(R, h / 2), P(R, h), "*L*", -28, side=-1); res(f, P(R, 0), P(R, h / 2), "8 Ω", -32); f.dot(P(M, 0)); f.dot(P(M, h))
@fig
def ex8(f):
    close(1 / sqrt(5 * 80e-6), 50, "w0"); ring(f, 0, 0, 340, 110, [lambda a, b: coil(f, a, b, "5.0 H"), lambda a, b: cap(f, a, b, "80 µF"), lambda a, b: res(f, a, b, "40 Ω")], [lambda a, b: src(f, a, b, "230 V, variable frequency", -32)])

# ---------------------------------------------------------------- tests
@fig
def test_ignition(f):
    h = 150; cell(f, P(0, 0), P(0, h), "12 V", 40); res(f, P(0, h), P(90, h), "3.0 Ω"); coil(f, P(90, h), P(210, h), "6.0 mH"); f.seg(P(210, h), P(300, h)); f.seg(P(0, 0), P(300, 0)); key(f, P(210, 0), P(210, h), "S", off=22); cap(f, P(300, 0), P(300, h), "0.24 µF", -56); f.dot(P(210, 0)); f.dot(P(210, h))
    for d in (-3, 3): f.seg(P(120, h + 40 + d), P(180, h + 40 + d), color=GREY, w=2)
    coil(f, P(80, h + 62), P(220, h + 62), None, side=-1, n=8, r=6); T(f, P(150, h + 82), "secondary coil", size=15); f.dot(P(80, h + 62)); f.dot(P(220, h + 62))
def unitc(f, x, y, s, series, react):
    """Battery with (series) R + (R || part) or (not series) R || (R + part)."""
    h, w = 84, 170; cell(f, P(x, y), P(x, y + h)); f.seg(P(x, y), P(x + w, y)); part = (lambda a, b: coil(f, a, b, "*L*", -20, side=-1, n=3, r=6)) if react == "L" else (lambda a, b: cap(f, a, b, "*C*", -24, h=12))
    if series: res(f, P(x, y + h), P(x + 100, y + h), "*R*", 20); f.seg(P(x + 100, y + h), P(x + w, y + h)); res(f, P(x + 100, y), P(x + 100, y + h), "*R*", 20); part(P(x + w, y), P(x + w, y + h))
    else: f.seg(P(x, y + h), P(x + 80, y + h)); res(f, P(x + 80, y), P(x + 80, y + h), "*R*", 20); res(f, P(x + 80, y + h), P(x + w, y + h), "*R*", 20); part(P(x + w, y), P(x + w, y + h))
    xx = x + (100 if series else 80); f.dot(P(xx, y)); f.dot(P(xx, y + h)); T(f, P(x + w / 2, y - 18), s, bold=True)
@fig
def test_match(f):
    unitc(f, 0, 170, "P", True, "L"); unitc(f, 260, 170, "Q", True, "C"); unitc(f, 0, 0, "S", False, "L"); unitc(f, 260, 0, "T", False, "C")
def bulb(f, a, b, s, off=30):
    t, m = _m(a, b); r = 15; f.seg(a, along(m, t + 180, r)); f.seg(along(m, t, r), b); f.circle(m, r, color=INK, w=2.2)
    for u in (45, 135): f.seg(along(m, t + u, r), along(m, t + u + 180, r), w=1.8)
    T(f, along(m, t + 90, off), s)
@fig
def test_lamps(f):
    w, a, b = 280, 180, 90; src(f, P(0, 0), P(w, 0)); f.seg(P(0, 0), P(0, a)); f.seg(P(w, 0), P(w, a)); bulb(f, P(0, a), P(w / 2, a), "lamp 1"); coil(f, P(w / 2, a), P(w, a)); bulb(f, P(0, b), P(w / 2, b), "lamp 2", 28); cap(f, P(w / 2, b), P(w, b)); f.dot(P(0, b)); f.dot(P(w, b))
@fig
def test_pulses(f):
    close((12 * 12 * 2 + 16 * 6) / 8, 48, "mean square"); close(12 * 2 - 4 * 6, 0, "mean"); g = Graph(f, (0, 0), 420, 160, (0, 17.5), (-6, 14)); g.axes("*t* (ms)", "*i* (A)"); pts = [g.at(0, 0)]
    for n in (0, 8): pts += [g.at(n, 12), g.at(n + 2, 12), g.at(n + 2, -4), g.at(n + 8, -4)]
    f.path(pts + [g.at(16, 0)], color=I, w=3); g.ytick(12, "12"); g.ytick(-4, "−4")
    for x in (2, 8, 10, 16): g.xtick(x); T(f, add(g.at(x, 0), (12 if x > 9 else (-9 if x == 8 else 11), 14 if x != 16 else 15)), str(x), size=15)


if __name__ == "__main__":
    for fn in FIGS: f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(len(FIGS), "figures")
