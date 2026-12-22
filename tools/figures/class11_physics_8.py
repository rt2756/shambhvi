"""Figures for class 11 physics Ch 8, Mechanical Properties of Solids. Curves are drawn from formulas, tension diagrams from the balance of
forces, sags and slopes from the results of the notes; each label is asserted against the drawing. Stretches are drawn many times too large, and
the captions say so."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/8")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin = lambda a: math.sin(d2r(a))
cos = lambda a: math.cos(d2r(a))
def mid(p, q): return mul(add(p, q), 0.5)
def rect(f, x, y, w, h, fill=FILL_BLUE): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def ceiling(f, x1, x2, y): f.ground(P(x1, y), P(x2, y), side=1)
def smooth(pts, n=16):
    """Smooth curve through the points (Catmull-Rom)."""
    q = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return out + [tuple(pts[-1])]


# ---------------------------------------------------------------- 8.1 to 8.5
@fig
def atoms_springs(f):
    for x0, s, name in ((0, 1.0, "no load"), (290, 1.28, "pulled")):
        a, b = 52, 52 * s; pts = [[P(x0 + i * a, j * b) for i in range(4)] for j in range(4)]
        for j in range(4):
            for i in range(4):
                if i < 3: f.spring(pts[j][i], pts[j][i + 1], coils=4, amp=5, lead=11, color=GREY)
                if j < 3: f.spring(pts[j][i], pts[j + 1][i], coils=4, amp=5, lead=11, color=BLUE if s > 1 else GREY)
        for row in pts:
            for p in row: f.ball(p, 9, fill=FILL_ORANGE)
        f.tex(P(x0 + 78, -78 if s > 1 else -40), name)
        if s > 1:
            for i in (0, 1, 2, 3): f.arrow(add(pts[3][i], (0, 12)), add(pts[3][i], (0, 44)), color=RED); f.arrow(add(pts[0][i], (0, -12)), add(pts[0][i], (0, -44)), color=RED)


@fig
def atom_curve(f):
    # U = e[(r0/r)^12 - 2 (r0/r)^6]; pull between the atoms = dU/dr
    U = lambda r: r ** -12 - 2 * r ** -6; F = lambda r: -12 * r ** -13 + 12 * r ** -7; close(slope(U, 1.1), F(1.1), "pull", 1e-4); k = slope(F, 1); close(k, 72, "slope at r0", 1e-3)
    g = Graph(f, P(0, 0), 400, 230, (0.92, 1.75), (-4.2, 3.9)); g.axes("*r*", "pull", x0=0.92, y0=0)
    lo = next(x / 1000 for x in range(900, 1000) if F(x / 1000) > -4.2); g.curve(F, lo, 1.75, n=160)
    g.curve(lambda r: k * (r - 1), 1 - 4.2 / 72, 1 + 3.9 / 72, color=RED, dash="6 4", w=2)
    f.dot(g.at(1, 0)); f.tex(add(g.at(1, 0), (14, -16)), "*r*_0", anchor="start"); f.tex(g.at(1.075, 3.6), "straight line", color=RED, anchor="start"); f.tex(g.at(1.3, 1.9), "the bond weakens", color=BLUE, anchor="start")
    f.tex(g.at(1.06, -2.4), "below the axis: the atoms push apart", anchor="start", size=16)


@fig
def cut_wire(f):
    ceiling(f, -50, 50, 230); f.seg(P(0, 230), P(0, 60), w=7, color="#8d6e63"); f.block(P(0, 20), 50, 40, label="*W*"); f.seg(P(-34, 140), P(34, 140), color=RED, dash="5 4"); f.tex(P(44, 140), "cut here", color=RED, anchor="start")
    x = 260; f.seg(P(x, 160), P(x, 60), w=7, color="#8d6e63"); f.block(P(x, 20), 50, 40); fbd(f, P(x, 160), [Force("*T*", 60, 90), Force("*W*", 60, 270, start=P(x, 20))], 1); f.tex(P(x + 40, 100), "at rest: *T* = *W*", anchor="start")


@fig
def stress_kinds(f):
    # (a) stretch
    rect(f, 0, 0, 44, 120, "#ffffff"); rect(f, 80, -10, 38, 140); close(140 / 120 - 1, 1 / 6, "stretch"); f.arrow(P(99, 130), P(99, 172), color=RED); f.arrow(P(99, -10), P(99, -52), color=RED); f.tex(P(114, 160), "*F*", color=RED, anchor="start"); f.tex(P(114, -40), "*F*", color=RED, anchor="start")
    f.dim(P(-16, 0), P(-16, 120), "*L*", off=14); f.dim(P(140, -10), P(140, 130), "*L* + Δ*L*", off=-38)
    # (b) shear
    x = 270; th = 14; dx = 120 * math.tan(d2r(th)); f.poly([P(x, 0), P(x + 90, 0), P(x + 90 + dx, 120), P(x + dx, 120)], fill=FILL_BLUE); f.seg(P(x, 0), P(x, 120), color=GREY, dash="5 4"); f.seg(P(x, 120), P(x + dx, 120), color=GREY, dash="5 4")
    f.angle(P(x, 0), 90 - th, 90, "θ", expect=th, r=60, lr=76, color=INK); f.arrow(P(x + 30, 130), P(x + 92, 130), color=RED); f.arrow(P(x + 60, -10), P(x - 2, -10), color=RED); f.tex(P(x + 106, 134), "*F*", color=RED, anchor="start"); f.tex(P(x - 16, -12), "*F*", color=RED); f.tex(P(x + dx / 2, 146), "Δ*x*"); f.dim(P(x - 16, 0), P(x - 16, 120), "*L*", off=14)
    # (c) squeeze
    c = P(500, 60); f.circle(c, 50, color=GREY, w=1.8, dash="5 4"); f.ball(c, 42, fill=FILL_BLUE)
    for a in range(0, 360, 45): f.arrow(along(c, a, 88), along(c, a, 53), color=RED)
    f.tex(add(along(c, 45, 88), (8, 10)), "*p*", color=RED)
    for x, s in ((60, "(a) pull"), (320, "(b) shear"), (500, "(c) squeeze")): f.tex(P(x, -82), s, size=16)


CURVE = [(0, 0), (.9, 3.0), (1.25, 3.4), (2.0, 3.52), (3.6, 4.2), (5.6, 4.75), (7.4, 5.0), (8.6, 4.92), (9.6, 4.55)]
@fig
def stress_strain(f):
    g = Graph(f, P(0, 0), 430, 260, (0, 10), (0, 5.4)); g.axes("strain", "stress"); A, B, D, E = CURVE[1], CURVE[2], CURVE[6], CURVE[8]
    pts = [CURVE[0], A] + smooth(CURVE[1:])[1:]; f.path([g.at(*p) for p in pts], w=3)
    C = CURVE[4]; m = A[1] / A[0]; s0 = C[0] - C[1] / m; f.seg(g.at(*C), g.at(s0, 0), color=RED, dash="6 4"); close(dirto(g.at(s0, 0), g.at(*C)), dirto(g.at(0, 0), g.at(*A)), "unloading is parallel to OA", 1e-6)
    for p, s, d in ((A, "A", (-14, 4)), (B, "B", (-8, 16)), (C, "C", (0, 18)), (D, "D", (0, 18)), (E, "E", (16, 0))): f.dot(g.at(*p)); f.tex(add(g.at(*p), d), s, bold=True)
    f.tex(add(g.at(0, 0), (-12, -14)), "O", bold=True); g.hline(B[1], 0, B[0]); g.hline(D[1], 0, D[0]); g.ytick(B[1], "σ_y"); g.ytick(D[1], "σ_u")
    f.tex(g.at(s0 + .5, .3), "permanent set", color=RED, anchor="start", size=16); f.arrow(g.at(.06, -.36), g.at(s0, -.36), color=RED, w=1.4, head=7); f.arrow(g.at(s0, -.36), g.at(.06, -.36), color=RED, w=1.4, head=7)
    f.tex(g.at(4.2, 2.6), "unloading from C", color=RED, anchor="start", size=16)


@fig
def elastomer(f):
    fn = lambda x: 1.12 * (math.exp(3.4 * x) - 1) / (math.exp(3.4) - 1); g = Graph(f, P(0, 0), 270, 200, (0, 1.15), (0, 1.2)); g.axes("strain", "stress (10^6 N m^{-2})"); g.curve(fn, 0, 1.0); close(fn(1), 1.12, "top")
    for v, s in ((.5, "0.5"), (1, "1.0")): g.xtick(v, s); g.ytick(v, s)


@fig
def two_materials(f):
    # material 1 bends over early and breaks late; material 2 is straight for longer and breaks soon after
    for k, (pts, name) in enumerate((([(0, 0), (.9, 1.6), (1.8, 2.5), (3.0, 2.95), (3.9, 3.0), (5.4, 2.6)], "material 1"), ([(0, 0), (1.8, 2.4), (2.2, 2.85), (2.5, 3.0), (2.8, 2.9)], "material 2"))):
        g = Graph(f, P(270 * k, 0), 200, 150, (0, 6), (0, 3.4)); g.axes("", "stress"); f.path([g.at(*p) for p in ([pts[0]] + smooth(pts[1:]) if k else smooth(pts))]); f.dot(g.at(*pts[1])); f.dot(g.at(*pts[-1])); f.cross(g.at(*pts[-1]))
        f.tex(add(g.at(*pts[1]), (10, -10)), "end of straight part", anchor="start", size=15); f.tex(add(g.at(*pts[-1]), (0, -20) if k == 0 else (12, 8)), "breaks", color=RED, size=15, anchor="middle" if k == 0 else "start"); f.tex(g.at(3, -.45), "strain"); f.tex(g.at(3, -.95), name, bold=True)


# ---------------------------------------------------------------- 8.6 to 8.11
@fig
def two_wires(f):
    ceiling(f, -45, 45, 260); f.seg(P(0, 260), P(0, 260 - 132), w=5, color="#bf6b3a"); f.seg(P(0, 128), P(0, 32), w=5, color="#607d8b"); close(132 / 96, 2.2 / 1.6, "lengths"); f.dot(P(0, 128)); f.block(P(0, -12), 54, 44, label="*W*")
    f.tex(P(18, 200), "copper, 2.2 m", anchor="start"); f.tex(P(18, 82), "steel, 1.6 m", anchor="start"); f.tex(P(18, 128), "joint", anchor="start", size=15, color=GREY)


@fig
def shear_slab(f):
    s = 150; d = 26; t = [P(0, 0), P(s, 0), P(s + d, s), P(d, s)]; f.poly(t, fill=FILL_BLUE); f.seg(P(0, 0), P(0, s), color=GREY, dash="5 4"); f.seg(P(0, s), P(d, s), color=GREY, dash="5 4"); f.ground(P(-30, 0), P(s + 40, 0))
    o = (26, 16); f.poly([t[3], t[2], add(t[2], o), add(t[3], o)], fill="#e3f2fd"); f.poly([t[1], add(t[1], o), add(t[2], o), t[2]], fill="#90caf9")
    f.arrow(P(d + 40, s + 34), P(d + 130, s + 34), color=RED); f.tex(P(d + 144, s + 36), "*F*", color=RED, anchor="start"); f.tex(P(d / 2, s + 14), "Δ*x*", size=15); f.dim(P(-18, 0), P(-18, s), "50 cm", off=30); f.tex(P(s / 2, -26), "riveted to the floor", size=16); f.tex(P(s / 2 + 10, s / 2), "50 cm × 50 cm face", size=15); f.tex(P(s + 66, 60), "10 cm thick", anchor="start", size=16); f.seg(P(s + 62, 60), P(s + 28, 60), color=GREY, w=1.3)


@fig
def poisson(f):
    L, w, e, n = 210, 60, .16, .4; rect(f, 0, 0, L, w, "#ffffff"); L2, w2 = L * (1 + e), w * (1 - n * e); y = -96 + (w - w2) / 2; rect(f, -(L2 - L) / 2, y, L2, w2); close((1 - w2 / w) / (L2 / L - 1), n, "ratio drawn", 1e-9)
    c = y + w2 / 2; f.arrow(P(-(L2 - L) / 2, c), P(-(L2 - L) / 2 - 46, c), color=RED); f.arrow(P(L + (L2 - L) / 2, c), P(L + (L2 - L) / 2 + 46, c), color=RED); f.tex(P(L + 76, c), "*F*", color=RED, anchor="start"); f.tex(P(-76, c), "*F*", color=RED)
    f.dim(P(0, 76), P(L, 76), "*L*", off=13); f.dim(P(L + 16, 0), P(L + 16, w), "*d*", off=-13); f.dim(P(-(L2 - L) / 2, -116), P(L + (L2 - L) / 2, -116), "*L* + Δ*L*", off=-15); f.tex(P(L / 2, c), "thinner by Δ*d*", size=16)


@fig
def energy_graph(f):
    g = Graph(f, P(0, 0), 300, 180, (0, 5), (0, 5)); g.axes("extension *x*", "pull"); fn = lambda x: x; g.shade(fn, 0, 4); g.curve(fn, 0, 4.6); g.vline(4, 0, 4); g.hline(4, 0, 4); g.xtick(4, "Δ*L*"); g.ytick(4, "*F*"); close(area(fn, 0, 4), .5 * 4 * 4, "triangle"); f.fill([g.at(2, 0), g.at(2.25, 0), g.at(2.25, 2.25), g.at(2, 2)], "#64b5f6"); f.tex(g.at(2.12, 2.9), "thin strip", size=15, anchor="end"); f.tex(g.at(3.1, 1.0), "½*F* Δ*L*")


def sag(x, l, d):
    """Shape of a beam on two end supports, loaded at the middle, with the sag d there."""
    x = min(x, l - x); return d * (3 * x * l * l - 4 * x ** 3) / l ** 3
@fig
def beam(f):
    l, d, t = 340, 44, 26; close(sag(l / 2, l, d), d, "sag"); close(slope(lambda x: sag(x, l, d), l / 2 - .001, 1e-4), 0, "level in the middle", 1e-2); top = [P(i * l / 60, t - sag(i * l / 60, l, d)) for i in range(61)]; bot = [add(p, (0, -t)) for p in top]
    f.fill(top + bot[::-1], FILL_BLUE); f.path(top, color=INK, w=2); f.path(bot, color=INK, w=2); f.seg(top[0], bot[0]); f.seg(top[-1], bot[-1]); f.seg(P(0, 0), P(l, 0), color=GREY, dash="5 4", w=1.6)
    for x in (0, l): f.poly([P(x, 0), P(x - 15, -34), P(x + 15, -34)], fill=FILL_GREY)
    f.ground(P(-40, -34), P(40, -34)); f.ground(P(l - 40, -34), P(l + 40, -34)); m = P(l / 2, t - d); f.arrow(add(m, (0, 62)), add(m, (0, 2)), color=RED); f.tex(add(m, (16, 50)), "*W*", color=RED, anchor="start")
    low = min(p[1] for p in bot); close(0 - low, d, "arrow = sag in the middle", 1e-9); f.seg(P(l / 2, low), P(l / 2 + 84, low), color=GREY, dash="5 4", w=1.6); f.dim(P(l / 2 + 66, 0), P(l / 2 + 66, low), "", off=10); f.tex(P(l / 2 + 66, low - 16), "sag δ"); f.dim(P(0, 62), P(l, 62), "*l*", off=14)


@fig
def sections(f):
    rect(f, 0, 0, 60, 90); f.dim(P(-14, 0), P(-14, 90), "*d*", off=12); f.dim(P(0, 104), P(60, 104), "*b*", off=13)
    n = 30; a = [P(150 + 16 * math.sin(math.pi * i / n), 120 * i / n) for i in range(n + 1)]; b = [add(p, (14, 0)) for p in a]; f.fill(a + b[::-1], FILL_BLUE); f.path(a + b[::-1] + [a[0]], color=INK, w=2)
    x = 250; f.poly([P(x, 0), P(x + 76, 0), P(x + 76, 14), P(x + 45, 14), P(x + 45, 106), P(x + 76, 106), P(x + 76, 120), P(x, 120), P(x, 106), P(x + 31, 106), P(x + 31, 14), P(x, 14)], fill=FILL_BLUE)
    for x, s in ((30, "(a) solid bar"), (160, "(b) thin: buckles"), (300, "(c) I-shape")): f.tex(P(x, -22), s, size=15)


@fig
def frames(f):
    W, H = 70, 40
    for k, (th, name) in enumerate(((35, "(a)"), (90, "(b)"), (58, "(c)"))):
        x = 175 * k; a, b = P(x, 0), P(x + W, 0); l = 74; pa, pb = (along(a, 180 - th, l), along(b, th, l)) if th < 90 else (along(a, 90, l), along(b, 90, l)); close(dist(a, pa), l, "string")
        ceiling(f, pa[0] - 12, pb[0] + 12, pa[1]); f.rope(a, pa); f.rope(b, pb); f.poly([P(x, 0), P(x + W, 0), P(x + W, -H), P(x, -H)], fill=FILL_ORANGE); f.tex(P(x + W / 2, -H - 20), name)


# ---------------------------------------------------------------- Going further
@fig
def loads_bar(f):
    xs = [0, 1.0, 1.5, 2.3]; F = [-40, 30, -20, 30]; close(sum(F), 0, "forces balance"); k = 190; T = []; t = 0
    for q in F[:-1]: t -= q; T.append(t)
    assert T == [40, 10, 30]; f.poly([P(0, 0), P(2.3 * k, 0), P(2.3 * k, 26), P(0, 26)], fill=FILL_BLUE)
    for x, q, s in zip(xs, F, "ABCD"):
        y = {"A": 13, "D": 13, "B": 42, "C": 42}[s]; f.tex(P(x * k + {"A": 10, "D": -10}.get(s, 0), -15), s, bold=True); u = 1 if q > 0 else -1
        if s in "BC": f.seg(P(x * k, 0), P(x * k, 48), w=2)
        x0 = x * k; L = abs(q) * .9; f.arrow(P(x0, y), P(x0 + u * L, y), color=RED); lab = f"{abs(q)} kN"
        if s in "AD": f.tex(P(x0 + u * (L + 8), y), lab, color=RED, size=15, anchor="start" if u > 0 else "end")
        else: f.tex(P(x0 + u * 18, y + 18), lab, color=RED, size=15)
    g = Graph(f, P(0, -170), 2.3 * k, 100, (0, 2.3), (0, 45)); g.axes("", "tension (kN)", ext=10)
    for i, t in enumerate(T): f.fill([g.at(xs[i], 0), g.at(xs[i], t), g.at(xs[i + 1], t), g.at(xs[i + 1], 0)], FILL_ORANGE); f.seg(g.at(xs[i], t), g.at(xs[i + 1], t), color=ORANGE, w=2.6); f.tex(g.at((xs[i] + xs[i + 1]) / 2, t / 2), str(t), size=16)
    for a, b, s in ((0, 1, "1.0 m"), (1, 1.5, "0.5 m"), (1.5, 2.3, "0.8 m")): f.tex(g.at((a + b) / 2, -8.5), s, size=15)


@fig
def own_weight(f):
    ceiling(f, -40, 40, 200); f.poly([P(-9, 0), P(9, 0), P(9, 200), P(-9, 200)], fill=FILL_BLUE); y = 120; rect(f, -9, y, 18, 10, "#1e88e5"); f.dim(P(-26, 0), P(-26, y), "*x*", off=12); f.tex(P(24, y + 5), "small piece d*x*", anchor="start", size=15); f.tex(P(24, 50), "this part hangs below it", anchor="start", size=15); f.seg(P(21, 50), P(2, 50), color=GREY, w=1.3); f.dim(P(-60, 0), P(-60, 200), "*L*", off=12)
    g = Graph(f, P(270, 0), 150, 200, (0, 1.1), (0, 1)); g.axes("tension", "*x*"); f.fill([g.at(0, 0), g.at(1, 1), g.at(0, 1)], FILL_ORANGE); f.seg(g.at(0, 0), g.at(1, 1), color=ORANGE, w=2.6); g.hline(1, 0, 1); g.ytick(1, "*L*"); g.xtick(1, "*Mg*"); g.vline(1, 0, 1); f.tex(g.at(.3, .82), "*Mgx*/*L*", size=15)


@fig
def spin_rod(f):
    L = 260; O = P(0, 0); rect(f, 0, -9, L, 18); f.dot(O); f.tex(P(-6, 26), "axis", size=16, anchor="end"); x = 110; rect(f, x, -9, 12, 18, "#1e88e5"); f.dim(P(0, -26), P(x, -26), "*x*", off=-14); f.dim(P(0, -66), P(L, -66), "*L*", off=-13)
    n = 24; r = 62; f.path([along(O, -40 + 80 * i / n + 180, 44) for i in range(n + 1)], color=GREEN, w=2.2); t = along(O, 220, 44)
    for k in (1, -1): f.seg(along(t, 310 + 180 + 28 * k, 10), t, color=GREEN, w=2.2)
    f.tex(P(-62, 0), "ω", color=GREEN); g = Graph(f, P(0, -230), L, 110, (0, 1), (0, 1.1)); T = lambda u: 1 - u * u; g.axes("*x*", "tension", ext=14); g.shade(T, 0, 1, FILL_ORANGE); g.curve(T, 0, 1, color=ORANGE); g.ytick(1, "½ρ*A*ω^2*L*^2"); g.xtick(1, "*L*"); close(area(T, 0, 1), 2 / 3, "mean tension"); f.tex(g.at(.36, .4), "mean = ⅔ of the greatest", size=15)


@fig
def slant_cut(f):
    phi = 35; h = 60; L = 120; t = h / 2 * math.tan(d2r(phi)); c = P(L, h / 2); a, b = P(L + t, 0), P(L - t, h); f.poly([P(0, 0), a, b, P(0, h)], fill=FILL_BLUE); f.arrow(P(0, h / 2), P(-60, h / 2), color=RED); f.tex(P(-74, h / 2), "*F*", color=RED)
    close(dirto(a, b), 90 + phi, "cut", 1e-6); fbd(f, c, [Force("*F*", 100, 0, off=12), Force("*F* cos φ", 100 * cos(phi), phi, color=BLUE, off=12, side=24), Force("*F* sin φ", 100 * sin(phi), phi - 90, color=ORANGE, off=14, side=32)], 1.15, net=(200, 0))
    f.seg(c, along(c, phi, 160), color=GREY, dash="5 4", w=1.5); f.tex(along(c, phi, 176), "normal", size=15, anchor="start"); f.angle(c, 0, phi, "φ", expect=phi, r=36, lr=50, color=INK); q = add(b, mul(add(a, mul(b, -1)), .08)); f.seg(q, P(q[0] - 14, h + 22), w=1.4); f.tex(P(q[0] - 16, h + 34), "cut: area *A*/cos φ", size=16); f.seg(P(0, 12), P(-16, -14), w=1.4); f.tex(P(-18, -26), "end: area *A*", size=16); close(dist(a, b), h / cos(phi), "longer cut", 1e-6)


@fig
def side_pull(f):
    L, x = 170, 62; a, b, m = P(-L, 0), P(L, 0), P(0, -x); f.seg(a, b, color=GREY, dash="5 4", w=1.6)
    for p, s in ((a, 1), (b, -1)): f.ground(P(p[0], 34 * s), P(p[0], -34 * s), side=-1); f.seg(p, m, w=2.6, color="#6d4c41")
    w = 60; T = w / 2 / sin(dirto(P(0, -x), b)); close(sin(dirto(m, b)), x / math.hypot(L, x), "slope of the wire", 1e-9); f.block(P(0, -x - 44), 34, 26); f.seg(m, P(0, -x - 18), w=2, color="#6d4c41")
    fbd(f, m, [Force("*T*", T, dirto(m, b), side=16, off=0), Force("*T*", T, dirto(m, a), side=-16, off=0), Force("", w, 270, start=P(0, -x - 31))], 1); f.tex(P(14, -x - 80), "*mg*", color=RED, anchor="start"); f.dim(P(0, 0), P(0, -x + 2), "", off=10); f.tex(P(12, -22), "*x*", anchor="start"); f.dim(P(-L, 48), P(0, 48), "*L*", off=13); f.dim(P(0, 48), P(L, 48), "*L*", off=13); f.angle(b, 180, 180 + math.degrees(math.atan(x / L)), "θ", r=62, lr=78, color=INK)


@fig
def gap(f):
    f.ground(P(0, 60), P(0, -30), side=-1); f.ground(P(330, -30), P(330, 60), side=-1); rect(f, 0, 0, 290, 28, FILL_ORANGE); f.tex(P(145, 14), "steel rod, 1.000 m"); f.dim(P(290, 44), P(330, 44), "gap", off=14); f.tex(P(165, -26), "gap 0.50 mm (drawn much too wide)", size=15)


@fig
def bent_piece(f):
    R, w = 230, 46; C = P(0, 0); a = 24; arc = lambda r: [along(C, 270 - a + 2 * a * i / 40, r) for i in range(41)]; inn, out = arc(R - w / 2), arc(R + w / 2); f.fill(inn + out[::-1], FILL_BLUE); f.path(inn, color=INK, w=2); f.path(out, color=INK, w=2); f.seg(inn[0], out[0]); f.seg(inn[-1], out[-1]); f.path(arc(R), color=GREEN, w=2, dash="7 4"); f.path(arc(R + 14), color=RED, w=2)
    f.dot(C); f.seg(C, inn[0], color=GREY, dash="5 4", w=1.4); f.seg(C, inn[-1], color=GREY, dash="5 4", w=1.4); f.tex(add(mid(C, inn[0]), (-14, 0)), "*R*"); f.angle(C, 270 - a, 270 + a, "θ", expect=2 * a, r=34, lr=50, color=INK); close((R + 14) / R - 1, 14 / R, "strain y/R")
    e = arc(R)[-1]; f.tex(add(e, (12, 14)), "neutral layer: length *R*θ", color=GREEN, anchor="start", size=16); e = arc(R + 14)[-1]; f.tex(add(e, (12, -8)), "layer at *y*: length (*R* + *y*)θ", color=RED, anchor="start", size=16); f.tex(P(0, -R + 40), "squeezed side", size=15); f.tex(P(0, -R - 42), "stretched side", size=15)


@fig
def shear_diagonal(f):
    a, th = 130, 12; k = a * math.tan(d2r(th)); O, A, B, C = P(0, 0), P(a, 0), P(a + k, a), P(k, a); f.poly([O, P(a, 0), P(a, a), P(0, a)], fill="#ffffff", color=GREY); f.poly([O, A, B, C], fill=FILL_BLUE)
    s1 = dist(O, B) / (a * math.sqrt(2)) - 1; s2 = dist(A, C) / (a * math.sqrt(2)) - 1; close(s1, d2r(th) / 2, "long diagonal", .02); close(s2, -d2r(th) / 2, "short diagonal", .02)
    f.seg(O, B, color=RED, w=2.4); f.seg(A, C, color=GREEN, w=2.4); f.tex(P(a + k + 14, a + 10), "longer", color=RED, anchor="start"); f.tex(P(k - 14, a + 12), "shorter", color=GREEN, anchor="end"); f.angle(O, 90 - th, 90, "θ", expect=th, r=58, lr=74, color=INK)
    f.arrow(P(48, a + 26), P(118, a + 26), color=BLUE); f.arrow(P(82, -14), P(12, -14), color=BLUE); f.tex(P(132, a + 28), "τ", color=BLUE); f.tex(P(-2, -16), "τ", color=BLUE)
    for base, dx, i, j in ((A, 20, 30, 100), (O, -32, 100, 30)): p, q = (add(along(base, 90 - th, r), (dx, 0)) for r in (i, j)); close(dist(p, q), 70, "equal stresses", 1e-9); f.arrow(p, q, color=BLUE); f.tex(add(q, (0, 14 if j > i else -14)), "τ", color=BLUE)


@fig
def rod_wires(f):
    w = 240; ceiling(f, -20, w + 20, 130); f.seg(P(0, 130), P(0, 10), w=3, color="#607d8b"); f.seg(P(w, 130), P(w, 10), w=6, color="#b0bec5"); f.seg(P(0, 10), P(w, 10), w=9, color="#8d6e63"); x = 100; f.rope(P(x, 6), P(x, -26)); f.ball(P(x, -40), 15, label="*m*"); f.tex(P(14, 82), "steel, 1.0 mm^2", anchor="start", size=16); f.tex(P(w - 12, 58), "aluminium, 2.0 mm^2", anchor="end", size=16); f.tex(P(-16, 70), "A", bold=True); f.tex(P(w + 18, 70), "B", bold=True); f.tex(P(x / 2, -8), "*x*"); f.tex(P((x + w) / 2, -8), "*l* − *x*")


@fig
def cu_al(f):
    s = 170; B, C, A = P(0, 0), P(s, 0), along(P(0, 0), 60, s); close(dist(A, C), s, "equilateral", 1e-6); f.seg(A, B, w=6, color="#bf6b3a"); f.seg(B, C, w=6, color="#bf6b3a"); f.seg(A, C, w=6, color="#90a4ae")
    for p, n, d in ((A, "A", (0, 18)), (B, "B", (-16, -6)), (C, "C", (16, -6))): f.dot(p); f.tex(add(p, d), n, bold=True)
    f.tex(add(mid(A, B), (-34, 8)), "Cu"); f.tex(P(s / 2, -18), "Cu"); f.tex(add(mid(A, C), (30, 8)), "Al"); f.angle(B, 0, 60, "θ", expect=60, r=30, lr=46, color=INK)


# ---------------------------------------------------------------- exercises
@fig
def ex2_graph(f):
    g = Graph(f, P(0, 0), 300, 210, (0, .005), (0, 350)); g.axes("strain", "stress (10^6 N m^{-2})")
    for i in range(1, 6): g.vline(i / 1000, 0, 350, dash=None, w=1); g.xtick(i / 1000, f"0.00{i}", size=15)
    for y in range(50, 351, 50): g.hline(y, dash=None, w=1); g.ytick(y, str(y), size=15)
    f.path([g.at(0, 0), g.at(.002, 150), g.at(.0038, 285)] + [g.at(*p) for p in smooth([(.0038, 285), (.004, 297), (.0042, 298), (.0044, 288)])], w=3); close(285 / .0038, 75000, "slope")


@fig
def ex3_graphs(f):
    for k, (pts, name, m) in enumerate((([(0, 0), (.7, 3.0), (1.1, 3.6), (2.2, 3.95), (3.6, 4.3), (4.4, 4.05)], "A", 3 / .7), ([(0, 0), (1.5, 3.0), (1.75, 3.35), (2.2, 3.2), (2.7, 3.35), (3.0, 3.3)], "B", 2.0))):
        g = Graph(f, P(250 * k, 0), 180, 160, (0, 5), (0, 5)); g.axes("", "stress"); f.path([g.at(0, 0)] + [g.at(*p) for p in smooth(pts[1:])]); close(pts[1][1] / pts[1][0], m, "slope"); f.tex(g.at(2.6, 1.8), name, bold=True); f.tex(g.at(2.6, -.6), "strain")


@fig
def ex5_loads(f):
    ceiling(f, -45, 45, 250); f.seg(P(0, 250), P(0, 130), w=4, color="#607d8b"); f.seg(P(0, 98), P(0, 18), w=4, color="#c9a227"); close(120 / 80, 1.5, "lengths"); f.block(P(0, 98), 54, 32, label="4.0 kg"); f.block(P(0, -20), 64, 38, label="6.0 kg"); f.tex(P(16, 192), "steel, 1.5 m", anchor="start"); f.tex(P(16, 58), "brass, 1.0 m", anchor="start")


# ---------------------------------------------------------------- tests
@fig
def test_curve(f):
    g = Graph(f, P(0, 0), 340, 200, (0, 10), (0, 5.4)); g.axes("strain", "stress"); f.path([g.at(0, 0), g.at(*CURVE[1])] + [g.at(*p) for p in smooth(CURVE[1:])], w=3)
    for p, s, d in ((CURVE[1], "P", (14, -8)), (CURVE[4], "Q", (0, 18)), (CURVE[6], "R", (0, 18)), (CURVE[8], "S", (16, 0))): f.dot(g.at(*p)); f.tex(add(g.at(*p), d), s, bold=True)


@fig
def test_lines(f):
    g = Graph(f, P(0, 0), 270, 180, (0, 5), (0, 100)); g.axes("extension (mm)", "load (N)")
    for i in range(1, 6): g.xtick(i, str(i), size=15)
    for y in (20, 40, 60, 80, 100): g.ytick(y, str(y), size=15)
    a, b = (lambda x: 40 * x), (lambda x: 10 * x); close(slope(a, 1) / slope(b, 1), 4, "ratio", 1e-6); g.curve(a, 0, 2.4, color=RED); g.curve(b, 0, 5); g.hline(40, 0, 4); g.vline(1, 0, 40); g.vline(4, 0, 40); f.tex(g.at(2.6, 92), "P", bold=True, color=RED); f.tex(g.at(5.15, 57), "Q", bold=True, color=BLUE)


@fig
def test_rodwires(f):
    w = 252; ceiling(f, -20, w + 20, 130); f.seg(P(0, 130), P(0, 10), w=3, color="#607d8b"); f.seg(P(w, 130), P(w, 10), w=5, color="#bf6b3a"); f.seg(P(0, 10), P(w, 10), w=9, color="#8d6e63"); f.tex(P(14, 82), "steel, 1 mm^2", anchor="start", size=16); f.tex(P(w - 12, 58), "copper, 2 mm^2", anchor="end", size=16); f.dim(P(0, -14), P(w, -14), "63 cm", off=-15)


@fig
def test_bar(f):
    k = 105; ceiling(f, k - 40, 2 * k + 40, 120); f.seg(P(k, 120), P(k, 8), w=3, color="#607d8b"); f.seg(P(2 * k, 120), P(2 * k, 8), w=5, color="#bf6b3a"); f.poly([P(0, -8), P(3 * k, -8), P(3 * k, 8), P(0, 8)], fill="#d7ccc8"); f.ground(P(-26, 34), P(-26, -34), side=-1); f.seg(P(-26, 0), P(0, 0), w=4); f.ball(P(0, 0), 7, fill="#ffffff"); f.tex(P(0, 24), "*O*"); f.arrow(P(3 * k, -8), P(3 * k, -62), color=RED); f.tex(P(3 * k + 14, -50), "*W*", color=RED, anchor="start"); f.tex(P(k - 10, 70), "steel", anchor="end", size=16); f.tex(P(2 * k + 12, 70), "copper", anchor="start", size=16)
    for i in range(3): f.dim(P(i * k, -28 if i < 2 else -28), P((i + 1) * k, -28), "1 m", off=-14)


@fig
def test_glue(f):
    phi, h = 30, 50; t = h / 2 * math.tan(d2r(phi)); c = P(130, h / 2); a, b = P(130 + t, 0), P(130 - t, h); f.poly([P(0, 0), a, b, P(0, h)], fill=FILL_BLUE); f.poly([a, P(260, 0), P(260, h), b], fill=FILL_ORANGE); f.seg(a, b, color=RED, w=4); f.arrow(P(0, h / 2), P(-55, h / 2), color=RED); f.arrow(P(260, h / 2), P(315, h / 2), color=RED); f.tex(P(-68, h / 2), "*F*", color=RED); f.tex(P(328, h / 2), "*F*", color=RED); f.seg(c, along(c, phi, 110), color=GREY, dash="5 4", w=1.6); f.seg(c, P(245, h / 2), color=GREY, dash="5 4", w=1.6); f.angle(c, 0, phi, "φ", expect=phi, r=44, lr=60, color=INK); f.tex(along(c, phi, 126), "normal", size=15, anchor="start"); f.tex(P(130 + t, -16), "glue", color=RED, size=16)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_8: {len(FIGS)} figures ok")
