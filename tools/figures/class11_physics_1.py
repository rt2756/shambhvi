"""Figures for class 11 physics Ch 1, Units and Measurement. Lengths on rulers, scales and number lines are drawn to scale
and asserted: unit counts, readings, means, error bands, angles in radians, powers of ten on the length ladder."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/1")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
sin = lambda a: math.sin(d2r(a))
cos = lambda a: math.cos(d2r(a))


def rect(f, x0, y0, x1, y1, fill, color=INK): f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)


def ruler(f, x0, y, cm, n0, n1, h=44, labels=True, half=True):
    """Ruler marked in mm from n0 to n1 cm; mark n0 is at x0 and 1 cm is `cm` pixels. Top edge at y. Returns cm -> x."""
    X = lambda v: x0 + (v - n0) * cm
    rect(f, X(n0) - 10, y - h, X(n1) + 10, y, "#fff8e1")
    for i in range(round((n1 - n0) * 10) + 1):
        L = 18 if i % 10 == 0 else 13 if (i % 5 == 0 and half) else 8
        f.seg(P(X(n0 + i / 10), y), P(X(n0 + i / 10), y - L), w=1.6 if i % 10 == 0 else 1.1)
        if i % 10 == 0 and labels: f.tex(P(X(n0 + i / 10), y - 31), str(n0 + i // 10), size=16)
    return X


@fig
def same_length(f):
    L, u1 = 420, 210; u2 = u1 / 3; close(L / u1, 2, "long units"); close(L / u2, 6, "short units")
    rect(f, 0, 0, L, 30, FILL_ORANGE); f.tex(P(L / 2, 15), "the length to be measured", size=16)
    for y, u, c, s in ((-42, u1, BLUE, "*n*_1 = 2"), (-92, u2, GREEN, "*n*_2 = 6")):
        for i in range(round(L / u)):
            rect(f, i * u, y, (i + 1) * u, y + 24, FILL_BLUE if c == BLUE else FILL_GREEN); f.tex(P((i + .5) * u, y + 12), "*u*_1" if u == u1 else "*u*_2", size=16)
        f.tex(P(L + 14, y + 12), s, anchor="start", color=c)


@fig
def angle_defs(f):
    o, r, th = P(0, 0), 170, 34
    f.seg(o, along(o, 20, r), w=2); f.seg(o, along(o, 20 + th, r), w=2); f.carc(o, r, 20, 20 + th, color=RED, w=3.4)
    f.angle(o, 20, 20 + th, "", expect=th, r=44, color=INK); f.tex(along(o, 20 + th / 2, 64), "d*θ*")
    f.tex(along(o, 20 + th / 2, r + 18), "d*s*", color=RED); f.tex(add(along(o, 20, r / 2), (6, -14)), "*r*"); f.tex(P(-12, -6), "*O*")
    f.tex(P(86, -44), "d*θ* = d*s* / *r*")
    q, R, h = P(290, 20), 190, 13          # cone about direction 25 deg, half-angle h, cap seen as an ellipse
    ax = 18; a, b = along(q, ax - h, R), along(q, ax + h, R); close(dist(a, b), 2 * R * sin(h), "cap width", 1e-6)
    c = mul(add(a, b), .5); f.seg(q, a, w=2); f.seg(q, b, w=2)
    el = [add(c, add(mul(unit(ax), 14 * math.cos(t)), mul(unit(ax + 90), dist(a, b) / 2 * math.sin(t)))) for t in [2 * math.pi * i / 60 for i in range(60)]]
    f.fill(el, FILL_RED); f.path(el + el[:1], color=RED, w=2.2); f.tex(c, "d*A*", color=RED, size=16)
    f.tex(add(along(q, ax - h, R / 2), (4, -15)), "*r*"); f.tex(add(q, (-12, -4)), "*O*"); f.angle(q, ax - h, ax + h, "", expect=2 * h, r=50, color=INK); f.tex(along(q, ax, 72), "dΩ", size=16)
    f.tex(P(400, -44), "dΩ = d*A* / *r*^2")


@fig
def length_ladder(f):
    items = ((-15, 1e-15, "proton"), (-10, 1e-10, "atom"), (-4, 7e-5, "width of a hair"), (0, 1.6, "a person"), (7, 1.28e7, "the Earth"), (11, 1.5e11, "Earth to Sun"), (16, 9.46e15, "one light year"))
    s = 13.5; Y = lambda e: (e + 15) * s
    f.arrow(P(0, Y(-16)), P(0, Y(17.6)), w=2); f.tex(P(0, Y(18.6)), "metres", size=16)
    for e in range(-15, 18): f.seg(P(-5 if e % 5 else -9, Y(e)), P(0, Y(e)), w=1.4)
    for e in (-15, -10, -5, 0, 5, 10, 15): f.tex(P(-16, Y(e)), "10^{%s}" % str(e).replace("-", "−") if e else "1", anchor="end", size=16)
    for o, v, n in items:
        b = math.floor(math.log10(v) + 1e-9); a = v / 10 ** b; assert (b if a <= 5 + 1e-9 else b + 1) == o, (n, a, b)
        y = Y(math.log10(v)); f.dot(P(0, y), color=RED); f.seg(P(6, y), P(40, y), color=GREY, w=1.3); f.tex(P(48, y), n, anchor="start")


@fig
def ruler_reading(f):
    X = ruler(f, 0, 0, 78, 0, 6); tip = 4.63; x = X(tip)
    f.poly([P(X(0), 4), P(x - 40, 4), P(x, 15), P(x - 40, 26), P(X(0), 26)], fill="#ffe082")
    f.poly([P(x - 14, 11.2), P(x, 15), P(x - 14, 18.8)], fill=INK)
    f.circle(P(x, 4), 24, color=BLUE, w=2)
    k = 7; o = P(150, 150); f.circle(o, 80, color=BLUE, w=2.4); f.seg(P(x - 18, 22), add(o, (62, -51)), color=BLUE, w=1.2, dash="4 4")
    f.seg(add(o, (-74, -20)), add(o, (74, -20)), w=2)
    mm = 7.8 * k; m6 = o[0] - 0.3 * mm; m7 = m6 + mm; close((o[0] - m6) / (m7 - m6), (tip - 4.6) / 0.1, "reading in the magnified view", 1e-6)
    for v, m in (("4.6", m6), ("4.7", m7)): f.seg(P(m, o[1] - 20), P(m, o[1] - 42), w=2); f.tex(P(m, o[1] - 53), v, size=16)
    f.seg(P(m6 + mm / 2, o[1] - 20), P(m6 + mm / 2, o[1] - 20.5), w=1)
    f.poly([add(o, (-70, 8)), add(o, (0, -14)), add(o, (-70, 34))], fill="#ffe082"); f.poly([add(o, (-24, -5.6)), add(o, (0, -14)), add(o, (-24, 3.2))], fill=INK)
    f.tex(add(o, (92, 10)), "tip: between 4.6 and 4.7,", anchor="start", size=16); f.tex(add(o, (92, -12)), "about 4.63 cm", anchor="start", size=16)


@fig
def sig_zeros(f):
    def count(s):
        d = s.replace(".", "").lstrip("0"); return len(d) if "." in s else len(d.rstrip("0"))
    for k, (s, n) in enumerate((("0.02308", 4), ("4.700", 4), ("2005", 4), ("12300", 3))):
        assert count(s) == n, s
        y = -46 * k; dig = [c for c in s]; sig, seen = [], False
        for i, c in enumerate(dig):
            seen = seen or c in "123456789"
            sig.append(c != "." and seen and not ("." not in s and set(s[i:]) == {"0"}))
        assert sum(sig) == n
        x = 0
        for c, on in zip(dig, sig):
            w = 12 if c == "." else 26
            if c != ".": rect(f, x, y - 16, x + 24, y + 16, "#c8e6c9" if on else "#eceff1", GREEN if on else GREY)
            f.tex(P(x + (6 if c == "." else 12), y), c, size=20, color=INK if on or c == "." else GREY); x += w
        f.tex(P(190, y), f"{n} significant figures", anchor="start")
    f.tex(P(0, -190), "green = counts, grey = only places the decimal point", anchor="start", size=16)


@fig
def pendulum(f):
    o, L, a = P(0, 0), 190, 24; f.ground(P(-70, 0), P(70, 0), side=1); f.seg(o, P(0, -L - 14), color=GREY, dash="5 4", w=1.4)
    for k in (-1, 1):
        b = along(o, 270 + k * a, L); close(dist(o, b), L, "string"); f.seg(o, b, color="#6d4c41", w=2, dash=None if k > 0 else "5 4"); f.ball(b, 13, fill=FILL_ORANGE if k > 0 else "#ffffff", color=INK if k > 0 else GREY)
    f.carc(o, L, 270 - a, 270 + a, color=GREY, dash="4 5"); b = along(o, 270 + a, L)
    f.tex(add(mul(b, .5), (16, 4)), "*l*"); f.tex(add(b, (28, 0)), "*m*"); f.arrow(P(150, -70), P(150, -130), color=PURPLE); f.tex(P(164, -100), "*g*", color=PURPLE)


@fig
def targets(f):
    sets = ([(34, 30), (42, 36), (36, 40), (44, 28), (39, 33)], [(30, 18), (-34, 12), (4, -38), (-12, 34), (12, -26)])
    for k, (pts, cap) in enumerate(zip(sets, ("precise, not accurate", "accurate, not precise"))):
        o = P(230 * k, 0); m = (sum(p[0] for p in pts) / 5, sum(p[1] for p in pts) / 5); spread = max(dist(p, m) for p in pts)
        assert (dist(m, (0, 0)) > 40 and spread < 10) if k == 0 else (dist(m, (0, 0)) < 1e-9 and spread > 30), (m, spread)
        for r, c in ((84, "#e3f2fd"), (56, "#bbdefb"), (28, "#90caf9")): f.ball(o, r, fill=c, color=BLUE)
        f.dot(o)
        for p in pts: f.cross(add(o, p), r=5)
        f.tex(P(230 * k, -104), cap)


@fig
def readings(f):
    R = [1.32, 1.36, 1.28, 1.34, 1.30]; m = sum(R) / 5; d = sum(abs(r - m) for r in R) / 5; close(m, 1.32, "mean", 1e-9); close(d, 0.024, "mean error", 1e-9)
    X = lambda v: (v - 1.26) * 3600; rect(f, X(1.30), -12, X(1.34), 44, "#e3f2fd", "#e3f2fd"); f.arrow(P(X(1.26), 0), P(X(1.385), 0), w=1.8, head=9)
    for i in range(7): v = 1.26 + .02 * i; f.seg(P(X(v), -5), P(X(v), 5), w=1.5); f.tex(P(X(v), -24), f"{v:.2f}", size=16)
    for r in R: f.dot(P(X(r), 16), color=RED)
    f.seg(P(X(m), 0), P(X(m), 62), color=BLUE, w=2); f.tex(P(X(m), 74), "mean 1.32", color=BLUE, size=16); f.tex(P(X(1.385) + 14, 0), "cm", anchor="start", size=16)
    f.dim(P(X(1.30), 36), P(X(1.32), 36), "0.02", off=11); f.dim(P(X(1.32), 36), P(X(1.34), 36), "0.02", off=11)


@fig
def difference_error(f):
    A, dA, B, dB = 7, .8, 4, .5; s = 44; Y = (0, -62, -138)
    for (v, d, n, c), y in zip(((A, dA, "*A*", BLUE), (B, dB, "*B*", ORANGE), (A - B, dA + dB, "*A* − *B*", RED)), Y):
        f.seg(P(0, y), P(9 * s, y), color=GREY, w=1.6); f.seg(P(0, y - 5), P(0, y + 5), w=1.6)
        rect(f, (v - d) * s, y - 8, (v + d) * s, y + 8, {BLUE: FILL_BLUE, ORANGE: FILL_ORANGE, RED: FILL_RED}[c], c); f.seg(P(v * s, y - 12), P(v * s, y + 12), color=c, w=2.6)
        f.tex(P(-12, y), n, anchor="end", color=c)
    lo, hi = (A - dA) - (B + dB), (A + dA) - (B - dB); close(lo, 3 - 1.3, "low end"); close(hi, 3 + 1.3, "high end")
    f.dim(P(A * s, 22), P((A + dA) * s, 22), "Δ*A*", off=13); f.dim(P(B * s, -40), P((B + dB) * s, -40), "Δ*B*", off=13); f.dim(P(3 * s, -116), P(hi * s, -116), "Δ*A* + Δ*B*", off=13)


@fig
def product_error(f):
    A, B, a, b = 250, 150, 26, 18; rect(f, 0, 0, A, B, FILL_BLUE); rect(f, 0, B, A, B + b, FILL_ORANGE); rect(f, A, 0, A + a, B, FILL_GREEN); rect(f, A, B, A + a, B + b, FILL_RED)
    close((A + a) * (B + b) - A * B, A * b + B * a + a * b, "strips and corner")
    f.tex(P(A / 2, B / 2), "area *AB*"); f.tex(P(A / 2, -14), "*A*"); f.tex(P(-12, B / 2), "*B*"); f.tex(P(A + a / 2, -14), "Δ*A*"); f.tex(P(-18, B + b / 2), "Δ*B*")
    f.tex(P(A / 2, B + b + 15), "strip *A* Δ*B*", color=ORANGE); f.tex(P(A + a + 10, B / 2), "strip *B* Δ*A*", color=GREEN, anchor="start"); f.tex(P(A + a + 10, B + b + 6), "corner Δ*A* Δ*B*", color=RED, anchor="start")


def oval(c, a, b): return [P(c[0] + a * math.cos(2 * math.pi * i / 80), c[1] + b * math.sin(2 * math.pi * i / 80)) for i in range(81)]


@fig
def drop(f):
    o, r = P(0, 0), 62; f.fill(oval(o, r, r), FILL_BLUE); f.path(oval(o, r, r), color=BLUE)
    for a in (1.22, 1 / 1.22 ** 1): b = r / a ** 1; f.path(oval(o, r * a, b), color=GREY, w=1.8, dash="6 5")
    f.seg(o, P(r, 0), w=1.6); f.tex(P(r / 2, 13), "*r*"); f.dot(o); f.tex(P(0, -26), "ρ"); f.seg(along(o, 40, r), along(o, 40, r + 46), color=GREY, w=1.2); f.tex(along(o, 40, r + 54), "surface tension *S*", anchor="start", size=16)


@fig
def parallax(f):
    S, D = P(0, 0), 330; R = 70; star = P(D, 0); E1, E2 = P(0, R), P(0, -R); f.circle(S, R, color=GREY, dash="5 5")
    p = math.degrees(math.atan(R / D)); close(R / math.tan(d2r(p)), D, "distance", 1e-6)
    for e in (E1, E2): f.seg(e, star, color=BLUE, w=1.8); f.ball(e, 8, fill=FILL_BLUE)
    f.seg(S, star, color=GREY, dash="5 4", w=1.4); f.ball(S, 15, fill="#ffe082"); f.tex(P(-34, 0), "Sun", size=16); f.tex(P(-10, R + 18), "Earth in January", size=16); f.tex(P(-10, -R - 18), "Earth in July", size=16)
    f.dot(star, color=RED); f.tex(P(D + 10, 0), "star", anchor="start"); f.angle(star, 180 - p, 180, "", expect=p, r=74, color=INK); f.tex(P(D - 92, 10), "*p*")
    f.seg(S, E1, color=ORANGE, w=2.4); f.tex(P(12, 40), "1 AU", color=ORANGE, anchor="start", size=16); f.dim(P(0, -26), P(D, -26), "", off=10); f.tex(P(D / 2 + 60, -66), "distance *d*")


@fig
def oil_film(f):
    r = 18; A, t = 400, 4; f.ball(P(200, 130), r, fill="#ffe082"); f.tex(P(228, 130), "volume *V*", anchor="start"); f.open_arrow(P(200, 100), P(200, 50))
    rect(f, 0, -60, A, 0, FILL_BLUE, FILL_BLUE); rect(f, 30, 0, 370, 10, "#ffe082"); f.tex(P(200, -32), "water"); f.tex(P(60, 32), "film of area *A*", anchor="start")
    f.dim(P(388, 0), P(388, 10), "", off=10); f.seg(P(370, 10), P(396, 10), color=GREY, w=1); f.tex(P(402, 6), "*t* = *V* / *A*", anchor="start")


@fig
def eclipse(f):
    e = P(0, 0); dm, ds, rm = 130, 430, 20; rs = rm * ds / dm; a = math.degrees(math.asin(rm / dm)); close(a, math.degrees(math.asin(rs / ds)), "same angle", 1e-9)
    for k in (1, -1): f.seg(e, along(e, k * a, 455), color=GREY, w=1.5)
    f.ball(P(ds, 0), rs, fill="#ffe082"); f.ball(P(dm, 0), rm, fill="#cfd8dc"); f.dot(e); f.tex(P(-8, 14), "eye", size=16, anchor="end"); f.tex(P(dm, 40), "Moon", size=16); f.tex(P(ds, 0), "Sun", size=16)
    f.angle(e, -a, a, "", expect=2 * a, r=52, color=INK); f.tex(P(66, 0), "θ"); f.dim(P(0, -54), P(dm, -54), "*d*_{Moon}", off=-14); f.dim(P(0, -92), P(ds, -92), "*d*_{Sun}", off=-14)


@fig
def thread(f):
    n, w = 12, 16; L = n * w; x0 = 90; f.poly([P(0, 0), P(340, 0), P(340, 40), P(0, 40)], fill="#ffe082"); f.poly([P(340, 0), P(380, 20), P(340, 40)], fill="#ffecb3")
    for i in range(n): rect(f, x0 + i * w, -5, x0 + (i + 1) * w, 45, FILL_RED, RED)
    close(L / n, w, "one turn"); f.dim(P(x0, 62), P(x0 + L, 62), "*L* = width of *n* turns", off=15); f.tex(P(x0 + L / 2, -22), "diameter of the thread = *L* / *n*", size=16)


@fig
def train_view(f):
    b = 90; y1, y2 = 110, 330; p, q = P(0, 0), P(b, 0); tree, hill = P(30, y1), P(45, y2)
    f.seg(P(-60, -18), P(180, -18), w=2); rect(f, -16, -16, 16, 8, FILL_ORANGE); rect(f, b - 16, -16, b + 16, 8, "#ffffff", GREY); f.open_arrow(P(24, -4), P(66, -4))
    for o in (p, q): f.seg(add(o, (0, 8)), tree, color=RED, w=1.8); f.seg(add(o, (0, 8)), hill, color=BLUE, w=1.8)
    a1 = abs(dirto(P(0, 8), tree) - dirto(P(b, 8), tree)); a2 = abs(dirto(P(0, 8), hill) - dirto(P(b, 8), hill)); assert a1 > 2.5 * a2, (a1, a2)
    f.ball(tree, 11, fill=FILL_GREEN); f.poly([P(5, y2), P(45, y2 + 34), P(85, y2)], fill=FILL_GREY)
    f.tex(P(46, y1), "near tree: direction turns a lot", anchor="start", size=16, color=RED, halo=True); f.tex(P(96, y2 + 12), "far hill: direction hardly turns", anchor="start", size=16, color=BLUE); f.tex(P(45, -36), "the train moves a little", size=16)


# ---------------------------------------------------------------- tests
@fig
def test_rod(f):
    X = ruler(f, 0, 0, 62, 0, 7); rect(f, X(1.2), 2, X(5.7), 24, FILL_ORANGE); close((X(5.7) - X(1.2)) / 62, 4.5, "rod"); f.tex(P(X(3.45), 13), "rod", size=16); f.tex(P(X(7) + 16, -22), "cm", anchor="start", size=16)


@fig
def test_meter(f):
    o, R = P(0, 0), 150; A = lambda v: 150 - 120 * v / 3          # 0 to 3 A over 120 degrees, 0.1 A a division
    f.poly([P(-165, -18), P(165, -18), P(165, 190), P(-165, 190)], fill="#fffde7"); f.carc(o, R, 30, 150, color=INK, w=2)
    for i in range(31):
        v = i / 10; L = 16 if i % 10 == 0 else 11 if i % 5 == 0 else 7; f.seg(along(o, A(v), R), along(o, A(v), R - L), w=1.8 if i % 10 == 0 else 1.2)
        if i % 10 == 0: f.tex(along(o, A(v), R + 16), str(i // 10), size=16)
    v = 1.8; close(A(v), 78, "needle", 1e-9); f.seg(o, along(o, A(v), R - 4), color=RED, w=2.4); f.ball(o, 8, fill=INK); f.tex(P(0, 50), "A", size=20, bold=True)


@fig
def test_graph(f):
    g = Graph(f, P(0, 0), 290, 200, (0, 5), (0, 5)); g.axes("*x*", "*y*"); fn = lambda x: .16 * x * x; g.curve(fn, 0, 5, color=BLUE)
    for x in (2.5, 5): close(fn(x) * 1.0, {2.5: 1, 5: 4}[x], "curve"); g.vline(x, 0, fn(x)); g.hline(fn(x), 0, x)
    g.xtick(2.5, "*d*"); g.xtick(5, "2*d*"); g.ytick(1, "*h*"); g.ytick(4, "4*h*")


@fig
def test_block(f):
    w, h, d = 190, 90, 46; A, B, C, D = P(0, 0), P(w, 0), P(w, h), P(0, h); k = P(d, d * .6)
    f.poly([A, B, C, D], fill=FILL_ORANGE); f.poly([D, C, add(C, k), add(D, k)], fill="#fff3e0"); f.poly([B, add(B, k), add(C, k), C], fill="#ffcc80")
    f.tex(P(w / 2, -16), "8.0 ± 0.1 cm"); f.tex(P(-12, h / 2), "4.0 ± 0.1 cm", anchor="end"); f.tex(add(add(B, mul(k, .5)), (10, -10)), "2.0 ± 0.1 cm", anchor="start")


@fig
def test_blast(f):
    R = 130; f.ground(P(-190, 0), P(190, 0)); f.fill([along(P(0, 0), a, R) for a in range(0, 181, 3)], FILL_ORANGE); f.carc(P(0, 0), R, 0, 180, color=RED, w=2.6)
    f.arrow(P(0, 0), along(P(0, 0), 50, R), w=1.8, head=9); f.tex(P(30, 62), "*R*"); f.dot(P(0, 0)); f.tex(P(-52, 34), "energy *E*", size=16)
    for a in (20, 90, 160): f.open_arrow(along(P(0, 0), a, R + 6), along(P(0, 0), a, R + 36))
    f.tex(P(-196, 120), "still air, density ρ", size=16)


if __name__ == "__main__":
    for fn in FIGS:
        f = PhysFig(fn.__name__); fn(f); write(f, OUT)
    print(len(FIGS), "figures")
