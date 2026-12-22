"""Figures for class 11 physics Ch 15, Experimental Skills. Every scale is drawn line by line from its divisions, and the line that must coincide,
the reading and the zero error are asserted. Graph points come from the numbers in the notes."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys import *

OUT = out_dir(__file__, "class11/physics/15")
FIGS = []
def fig(fn): FIGS.append(fn); return fn
WATER, WOOD, STEEL, OIL = "#bbdefb", "#ffe0b2", "#eceff1", "#fff3c4"
pi, cos, sin, sqrt, exp = math.pi, math.cos, math.sin, math.sqrt, math.exp
def rect(f, x, y, w, h, fill=WATER): f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill)
def T16(f, p, s, **kw): f.tex(p, s, **{"size": 16, **kw})
def lead(f, p, q): f.seg(P(*p), P(*q), color=GREY, w=1.3)


def vernier(f, x0, y0, u, first, last, r, n, line=None, mains=None, labels=5, vdiv=None):
    """Main scale (1 division = u picture units, drawn from `first` to `last`) above, vernier with n divisions below, its zero at the main value r.
    line: the vernier line that must coincide with a main line. vdiv: length of a vernier division in main divisions (usual: (n-1)/n)."""
    vdiv = vdiv or (n - 1) / n; X = lambda m: x0 + (m - first) * u
    lo, hi = min(first - .6, r - .8), max(last + .6, r + n * vdiv + .8)
    rect(f, X(first - .8), y0, (last - first + 1.6) * u, 46, STEEL); rect(f, X(r - .7), y0 - 46, (n * vdiv + 1.4) * u, 46, WOOD)
    for m in range(first, last + 1):
        big = m % labels == 0; f.seg(P(X(m), y0), P(X(m), y0 + (22 if big else 14)), w=1.8)
        if big: T16(f, P(X(m), y0 + 33), mains(m) if mains else str(m))
    hit = []
    for k in range(n + 1):
        v = r + k * vdiv; big = k % (5 if n <= 20 else 10) == 0; f.seg(P(X(v), y0), P(X(v), y0 - (22 if big else 14)), w=1.8, color=RED if k == line else INK)
        if big: T16(f, P(X(v), y0 - 33), str(k))
        if abs(v - round(v)) < 1e-6: hit.append(k)
    if line is not None: assert line in hit, (f.name, hit); f.arrow(P(X(r + line * vdiv), y0 + 78), P(X(r + line * vdiv), y0 + 50), color=RED, w=2)
    return X


def thimble(f, x0, y0, shown, turn, N, per, half=True, near=5, umm=46, mm=None):
    """Screw gauge scale: sleeve with a line every `per` mm, edge of the thimble at `mm`, thimble mark `turn` on the line."""
    X = lambda v: x0 + v * umm; e = X(mm); H = 34
    rect(f, x0 - 26, y0 - H, e - x0 + 26, 2 * H, STEEL); f.seg(P(x0 - 26, y0), P(e, y0), w=2)
    i = 0
    while i * per <= mm + 1e-9:
        v = i * per; whole = abs(v - round(v)) < 1e-9; f.seg(P(X(v), y0), P(X(v), y0 + (14 if whole else -11)), w=1.8)
        if whole and shown and round(v) % shown == 0: T16(f, P(X(v), y0 + 24), str(round(v)))
        i += 1
    R = 58; f.poly([P(e, y0 - H - 8), P(e + 26, y0 - R), P(e + 118, y0 - R), P(e + 118, y0 + R), P(e + 26, y0 + R), P(e, y0 + H + 8)], fill=WOOD)
    gap = 11
    for j in range(-near, near + 1):
        if abs(j * gap) > R: continue
        m = (turn + j) % N; big = m % 5 == 0; f.seg(P(e + max(3, (abs(j * gap) - 42) / 16 * 26 + 2), y0 + j * gap), P(e + (30 if big else 20), y0 + j * gap), w=1.8, color=RED if j == 0 else INK)
        if big: T16(f, P(e + 46, y0 + j * gap), str(m), size=15)
    return X


# ---------------------------------------------------------------- vernier callipers
@fig
def vernier_parts(f):
    rect(f, 0, 0, 470, 36, STEEL); f.poly([P(0, 0), P(0, -120), P(26, -92), P(26, 0)], fill=STEEL); f.poly([P(26, 36), P(26, 86), P(44, 36)], fill=STEEL)      # small jaws: the straight edges face outwards, to the walls of the bore
    s = 90                                                             # jaw opening
    rect(f, 26 + s, -30, 130, 78, WOOD); f.poly([P(26 + s, -30), P(26 + s, -92), P(52 + s, -120), P(52 + s, -30)], fill=WOOD); f.poly([P(26 + s, 48), P(26 + s, 86), P(8 + s, 48)], fill=WOOD)
    rect(f, 40 + s, 6, 106, 30, STEEL)
    for i in range(43):
        x = 46 + 10 * i
        if not (26 + s <= x < 40 + s or 146 + s < x <= 156 + s): f.seg(P(x, 6), P(x, 18 if i % 5 else 24), w=1.2)      # not on the slide beside its window
    for k in range(11): f.seg(P(26 + s + 20 + 9 * k, 6), P(26 + s + 20 + 9 * k, -6 if k % 5 else -12), w=1.4, color=RED)
    rect(f, 470, 12, s, 10, STEEL)                                     # depth rod comes out as far as the jaws are open
    f.ball(P(26 + s / 2, -60), s / 2, fill=FILL_GREEN)
    f.dim(P(26, -136), P(26 + s, -136), "outer size", off=-14); lead(f, (26, 82), (26, 122)); lead(f, (26 + s, 82), (26 + s, 122)); f.dim(P(26, 116), P(26 + s, 116), "inner size"); f.dim(P(470, -8), P(470 + s, -8), "depth", off=-14)
    T16(f, P(250, 80), "slide with vernier scale", anchor="start"); lead(f, (246, 76), (222, 50)); T16(f, P(350, -30), "main scale"); lead(f, (350, -20), (350, 4)); T16(f, P(515, 44), "depth rod")


@fig
def vernier_idea(f):
    vernier(f, 0, 0, 42, 0, 11, 0, 10, line=0)
    close(1 - .9, .1, "one division shorter by a tenth"); T16(f, P(505, 23), "main scale (mm)", anchor="start"); T16(f, P(505, -23), "vernier: 10 divisions = 9 mm", anchor="start")


@fig
def vernier_read(f):
    close(34 + 7 * .1, 34.7, "reading"); X = vernier(f, 0, 0, 30, 30, 47, 34.7, 10, line=7, mains=lambda m: str(m))
    T16(f, P(X(41), 90), "line 7 fits", color=RED); f.arrow(P(X(34.7), -78), P(X(34.7), -50), color=BLUE, w=2); T16(f, P(X(34.7), -90), "vernier zero: past 34 mm", color=BLUE)


@fig
def vernier_zero(f):
    for y, e, k, s in ((0, .3, 3, "zero error + 0.3 mm"), (-190, -.4, 6, "zero error – 0.4 mm")):
        close(e if e > 0 else e + 1, k * .1, "line"); X = vernier(f, 0, y, 38, 0, 10, e, 10, line=k); T16(f, P(X(10) + 44, y), s, anchor="start")
        T16(f, P(X(e + k * .9), y + 90), "line %d fits" % k, color=RED)


@fig
def vernier_wide(f):
    vernier(f, 0, 0, 26, 0, 20, 0, 10, line=0, vdiv=1.9); T16(f, P(560, 23), "main scale (mm)", anchor="start"); T16(f, P(560, -23), "vernier: 10 divisions = 19 mm", anchor="start"); close(2 - 1.9, .1, "least count")


# ---------------------------------------------------------------- screw gauge
@fig
def screw_parts(f):
    arc = [P(37 + 73 * cos(math.radians(a)), 73 * sin(math.radians(a))) for a in range(180, 361, 4)]
    f.path(arc, color=INK, w=20); f.path(arc, color="#eceff1", w=16)
    y = 0; rect(f, -52, y - 9, 40, 18, STEEL); rect(f, -44, y - 32, 16, 64, STEEL); f.ball(P(4, 0), 15, fill=FILL_GREEN); rect(f, 19, y - 9, 86, 18, STEEL); rect(f, 105, y - 18, 86, 36, STEEL); rect(f, 191, y - 28, 96, 56, WOOD); rect(f, 287, y - 13, 34, 26, STEEL)
    f.seg(P(105, 0), P(191, 0), w=1.5)
    for i in range(8): f.seg(P(112 + 10 * i, 0), P(112 + 10 * i, 10 if i % 2 == 0 else -8), w=1.3)
    for j in range(-4, 5): f.seg(P(191, 6 * j), P(203 if j % 2 else 210, 6 * j), w=1.3)
    for x, y1, y2, s in ((-24, 62, 11, "anvil"), (4, 40, 17, "object"), (62, 62, 11, "spindle"), (148, 88, 20, "sleeve (linear scale)"), (239, 112, 30, "thimble (circular scale)"), (304, 62, 15, "ratchet")): T16(f, P(x, y1), s); lead(f, (x, y1 - 10), (x, y2))
    T16(f, P(37, -98), "frame")


@fig
def screw_read(f):
    close(2.5 + 28 * .01, 2.78, "reading"); X = thimble(f, 0, 0, 1, 28, 50, .5, mm=2.78)
    f.arrow(P(X(2.5), -78), P(X(2.5), -40), color=BLUE, w=2); T16(f, P(X(2.5) - 4, -90), "2.5 mm is the last mark seen", color=BLUE); f.arrow(P(X(2.78) + 168, 0), P(X(2.78) + 124, 0), color=RED, w=2); T16(f, P(X(2.78) + 174, 0), "28 on the line", color=RED, anchor="start")


@fig
def screw_zero(f):
    for x, m, e, s in ((0, 3, 3, "+ 0.03 mm"), (270, 46, -4, "– 0.04 mm")):
        close((m - 50 if m > 25 else m), e, "zero error in divisions"); thimble(f, x, 0, 0, m, 50, .5, mm=max(0, e * .01)); T16(f, P(x + 50, -84), "reads %d with the jaws closed" % m, size=15); T16(f, P(x + 50, -106), "zero error " + s, color=RED)


# ---------------------------------------------------------------- scale and moments
@fig
def moments(f):
    u = 5.0; X = lambda cm: cm * u; G, a, b = 50.2, 20.2, 74.2; close(100 * (G - a), 125 * (b - G), "moments"); rect(f, 0, 0, 500, 18, WOOD)
    for c in range(0, 101, 2): f.seg(P(X(c), 18), P(X(c), 9 if c % 10 == 0 else 13), w=1.2)
    for c in range(0, 101, 10): T16(f, P(X(c), 30), str(c), size=14)
    f.poly([P(X(G), 0), P(X(G) - 13, -26), P(X(G) + 13, -26)], fill=FILL_GREY)
    for c, s in ((a, "100 g"), (b, "*m*")): f.rope(P(X(c), 0), P(X(c), -46)); f.block(P(X(c), -78), 50, 32); T16(f, P(X(c), -62), s)
    f.dim(P(X(a), 58), P(X(G), 58), "30.0 cm"); f.dim(P(X(G), 58), P(X(b), 58), "24.0 cm"); T16(f, P(X(G), -42), "knife edge at 50.2", size=15)
    for c in (a, G, b): lead(f, (X(c), 40), (X(c), 64))


@fig
def scale_mass(f):
    u = 5.0; X = lambda cm: cm * u; G, piv, a = 50, 40, 15; close(50 * (piv - a), 125 * (G - piv), "moments"); rect(f, 0, 0, 500, 18, WOOD)
    f.poly([P(X(piv), 0), P(X(piv) - 13, -26), P(X(piv) + 13, -26)], fill=FILL_GREY); f.rope(P(X(a), 0), P(X(a), -40)); f.block(P(X(a), -72), 50, 32); T16(f, P(X(a), -56), "50 g")
    f.dot(P(X(G), 9), color=RED); f.arrow(P(X(G), 9), P(X(G), -62), color=RED); T16(f, P(X(G) + 12, -56), "weight of the scale", color=RED, anchor="start"); f.dim(P(X(a), 34), P(X(piv), 34), "25 cm"); f.dim(P(X(piv), 34), P(X(G), 34), "10 cm")


# ---------------------------------------------------------------- pendulum
@fig
def pendulum(f):
    L, r = 200, 16; f.ground(P(-50, 0), P(50, 0), side=1); f.rope(P(0, 0), P(0, -L)); f.ball(P(0, -L), r, fill=FILL_ORANGE); f.dot(P(0, -L)); f.dim(P(-60, 0), P(-60, -L + r), "*l*", off=-14); f.dim(P(60, 0), P(60, -L), "*L* = *l* + *a*", off=48); lead(f, (6, -L), (68, -L)); lead(f, (-6, -L + r), (-68, -L + r)); f.dim(P(100, -L), P(100, -L - r), "", off=0); lead(f, (6, -L - r), (106, -L - r)); lead(f, (68, -L), (106, -L)); T16(f, P(114, -L - r / 2), "*a*", anchor="start")
    q = 9; top = P(0, 0); f.path([along(top, -90 + a, L) for a in (i * .5 - q for i in range(4 * q + 1))], color=GREY, w=1.4, dash="4 4"); T16(f, P(0, -L - 40), "count here", color=RED); f.arrow(P(0, -L - 32), P(0, -L - 18), color=RED, w=2)


@fig
def t2_graph(f):
    g = Graph(f, P(0, 0), 380, 210, (-.1, 1.1), (0, 4.4)); k = 4 * pi ** 2 / 9.8; g.axes("*l* (m)", "*T*^2 (s²)", x0=0); fn = lambda l: k * (l + .06); g.curve(fn, 0, 1.05, color=BLUE); g.curve(fn, -.06, 0, color=BLUE, dash="5 5")
    for l in (.2, .4, .6, .8, 1.0): g.xtick(l, "%.1f" % l, size=14); f.dot(g.at(l, fn(l)), color=RED)
    for y in (1, 2, 3, 4): g.ytick(y, str(y), size=14)
    close(fn(-.06), 0, "cuts the axis at -a"); T16(f, add(g.at(-.06, 0), (0, -17)), "–*a*", color=RED, halo=True); T16(f, g.at(.38, 3.3), "slope 4π^2/*g*", color=BLUE)


@fig
def a2_graph(f):
    A2 = lambda t: 64 * .5 ** (t / 60)
    for t, a in ((0, 8.0), (30, 6.7), (60, 5.7), (90, 4.8), (120, 4.0), (150, 3.4), (180, 2.8)): close(round(sqrt(A2(t)), 1), a, "table")
    g = Graph(f, P(0, 0), 380, 200, (0, 190), (0, 70)); g.axes("*t* (s)", "*A*^2 (cm²)"); g.curve(A2, 0, 185)
    for t in (0, 30, 60, 90, 120, 150, 180): f.dot(g.at(t, A2(t)), color=RED); t and g.xtick(t, str(t), size=14)
    for y in (16, 32, 64): g.ytick(y, str(y), size=14)
    for t, y in ((60, 32), (120, 16)): g.hline(y, 0, t); g.vline(t, 0, y)


# ---------------------------------------------------------------- Young's modulus
@fig
def searle(f):
    f.ground(P(-90, 0), P(90, 0), side=1); L = 210
    for x, s in ((-34, "reference wire"), (34, "test wire")): f.seg(P(x, 0), P(x, -L), w=2, color=GREY if x < 0 else BLUE)
    T16(f, P(-46, -100), "reference wire", anchor="end"); T16(f, P(46, -100), "test wire", anchor="start", color=BLUE)
    for x in (-34, 34): rect(f, x - 14, -L - 64, 28, 64, STEEL); f.rope(P(x, -L - 64), P(x, -L - 100))
    rect(f, -30, -L - 30, 60, 12, FILL_GREEN); f.ball(P(0, -L - 24), 4, fill="#ffffff"); rect(f, 26, -L - 58, 16, 28, WOOD); lead(f, (42, -L - 44), (80, -L - 44)); T16(f, P(84, -L - 44), "micrometer screw", anchor="start"); lead(f, (-6, -L - 24), (-80, -L - 24)); T16(f, P(-84, -L - 24), "spirit level", anchor="end")
    f.block(P(-34, -L - 128), 46, 28); T16(f, P(-64, -L - 114), "fixed load", anchor="end"); f.block(P(34, -L - 128), 46, 28, fill=FILL_BLUE); T16(f, P(64, -L - 114), "load *M*, changed step by step", anchor="start"); f.dim(P(140, -L), P(140, 0), "*L*", off=-14); lead(f, (40, -L), (146, -L))


@fig
def ext_load(f):
    g = Graph(f, P(0, 0), 360, 190, (0, 5.4), (0, 3)); fn = lambda M: .2 + .5 * M; g.axes("*M* (kg)", "screw reading (mm)"); g.curve(fn, 0, 5.2); close((fn(5) - fn(1)) / 4, .5, "slope")
    for m in range(1, 6): f.dot(g.at(m, fn(m)), color=RED); g.xtick(m, str(m), size=14)
    for y in (1, 2, 3): g.ytick(y, str(y), size=14)
    g.hline(fn(1), 1, 5); g.vline(5, fn(1), fn(5)); T16(f, add(g.at(3, fn(1)), (0, -13)), "4 kg"); T16(f, add(g.at(5, 1.7), (10, 0)), "2.00 mm", anchor="start")


# ---------------------------------------------------------------- liquids
@fig
def capillary(f):
    rect(f, -120, -110, 240, 110, WATER); [f.seg(P(x, 24), P(x, -110), w=2.6) for x in (-120, 120)]; f.seg(P(-120, -110), P(120, -110), w=2.6)
    h = 130; rect(f, -9, -70, 18, 70 + h, WATER); f.seg(P(-10, -70), P(-10, 180), w=2.6); f.seg(P(10, -70), P(10, 180), w=2.6)
    f.fill([P(-9, h + 9)] + [P(9 * cos(math.radians(a)), h + 9 + 9 * sin(math.radians(a))) for a in range(180, 361, 12)] + [P(9, h - 4), P(-9, h - 4)], WATER); f.path([P(9 * cos(math.radians(a)), h + 9 + 9 * sin(math.radians(a))) for a in range(180, 361, 12)], color=BLUE, w=2)
    f.seg(P(62, 180), P(62, 14), w=2.4); f.poly([P(59, 14), P(65, 14), P(62, 0)], fill=INK); f.seg(P(-10, 160), P(62, 160), w=3, color=GREY); T16(f, P(72, 100), "pointer: tip just touches", anchor="start"); T16(f, P(72, 80), "the water surface", anchor="start")
    f.dim(P(-40, 0), P(-40, h), "*h*"); lead(f, (-46, h), (-12, h)); T16(f, P(0, 196), "tube, inner radius *a*")


@fig
def falling_ball(f):
    H = 270; rect(f, -50, -H, 100, H - 16, OIL)
    for x in (-50, 50): f.seg(P(x, 0), P(x, -H), w=2.6)
    f.seg(P(-50, -H), P(50, -H), w=2.6)
    ys = [-22, -34, -52, -76]; [f.ball(P(0, y), 6, fill=FILL_GREY) for y in ys]; m = (-100, -165, -230); close(m[0] - m[1], m[1] - m[2], "equal stretches")
    for y, s in zip(m, "PQR"): f.seg(P(-50, y), P(-28, y), w=2, color=RED); T16(f, P(-64, y), s, color=RED); f.ball(P(0, y), 6, fill=FILL_GREY)
    f.dim(P(72, m[0]), P(72, m[1]), "*s*, time *t*_1", off=46); f.dim(P(72, m[1]), P(72, m[2]), "*s*, time *t*_2", off=46); T16(f, P(62, -40), "speeding up", anchor="start"); T16(f, P(62, -58), "(not to scale)", anchor="start", size=14)


@fig
def v_a2(f):
    g = Graph(f, P(0, 0), 330, 180, (0, 4.4), (0, 72)); k = 2 * (7800 - 1260) * 9.8 / 9 / .862 * 1e-6 * 1e3; g.axes("*a*² (mm²)", "*v*_t (mm s⁻¹)"); g.curve(lambda x: k * x, 0, 4.15)
    for a in (.5, 1.0, 1.5, 2.0): f.dot(g.at(a * a, k * a * a), color=RED)
    for x in (1, 2, 3, 4): g.xtick(x, str(x), size=14)
    for y in (20, 40, 60): g.ytick(y, str(y), size=14)
    close(k, 16.53, "speed of the 1 mm ball", .02)


# ---------------------------------------------------------------- heat, sound
@fig
def mix_curve(f):
    g = Graph(f, P(0, 0), 380, 190, (0, 10), (20, 36)); g.axes("*t*", "*T* (°C)", y0=20); fn = lambda t: 25 if t < 2 else 25 + 7.6 * (1 - exp(-(t - 2) * 2.2)) / (1 - exp(-6.6)) if t < 5 else 32.6 - .22 * (t - 5); g.curve(fn, 0, 9.6, n=200)
    close(fn(5), 32.6, "highest"); g.ytick(25, "25.0", size=14); g.ytick(32.6, "32.6", size=14); g.hline(32.6, 0, 5); f.arrow(g.at(2, 22), g.at(2, 24.6), color=RED, w=2); T16(f, add(g.at(2, 22), (8, 0)), "hot solid goes in", anchor="start", color=RED); T16(f, g.at(7.6, 33.9), "slow loss to the room")


@fig
def resonance(f):
    lam = 4 * 16.94; e = .94; s = 3.4
    for x, L, q, t in ((0, 16.0, 1, "*L*_1 = 16.0 cm"), (190, 49.9, 3, "*L*_2 = 49.9 cm")):
        close(L + e, q * lam / 4, "quarter waves", .03); rect(f, x - 20, -62 * s, 40, (62 - L) * s, WATER); [f.seg(P(x + d, 0), P(x + d, -62 * s), w=2.6) for d in (-20, 20)]; f.seg(P(x - 20, -62 * s), P(x + 20, -62 * s), w=2.6)
        w = lambda y: 17 * abs(sin(2 * pi / lam * (L + y))); ys = [e - (L + e) * i / 90 for i in range(91)]
        for sg in (1, -1): f.path([P(x + sg * 17 * sin(2 * pi / lam * (L + y)), y * s) for y in ys], color=BLUE, w=2, dash=None if sg > 0 else "5 4")
        rect(f, x - 34, 22, 68, 5, FILL_GREY); f.dim(P(x + 36, -L * s), P(x + 36, 0), t, off=-58)
    T16(f, P(95, 26), "fork 512 Hz")


# ---------------------------------------------------------------- lines and errors
@fig
def best_line(f):
    g = Graph(f, P(0, 0), 340, 190, (0, 6), (0, 6)); g.axes("*x*", "*y*"); d = (.12, -.15, .1, .13, -.14); xs = (1, 2, 3, 4, 5); ys = [.6 + .9 * x + e for x, e in zip(xs, d)]; m = sum((x - 3) * y for x, y in zip(xs, ys)) / 10; c = sum(ys) / 5 - 3 * m
    g.curve(lambda x: m * x + c, 0, 5.7); [f.dot(g.at(x, y), color=RED) for x, y in zip(xs, ys)]; g.hline(m * .8 + c, .8, 5.4); g.vline(5.4, m * .8 + c, m * 5.4 + c); T16(f, add(g.at(3.1, m * .8 + c), (0, -13)), "Δ*x*, long"); T16(f, add(g.at(5.4, 3.3), (10, 0)), "Δ*y*", anchor="start"); T16(f, add(g.at(0, c), (-12, 0)), "*c*", anchor="end")


# ---------------------------------------------------------------- questions
@fig
def q_vernier(f):      # practice: 20 divisions = 19 mm, zero past 12, line 13 fits: 12.65 mm
    close(12 + 13 * .05, 12.65, "reading"); vernier(f, 0, 0, 23, 10, 34, 12.65, 20, line=None, labels=5); hit = 12.65 + 13 * .95; close(hit, round(hit), "line 13 fits")


@fig
def q_screw(f):        # practice: pitch 1 mm, 100 divisions, 4 mm, line 37
    close(4 + 37 * .01, 4.37, "reading"); thimble(f, 0, 0, 1, 37, 100, 1, mm=4.37, umm=36)


@fig
def test_vernier(f):   # test: 10 divisions = 9 mm, zero past 21, line 4 fits: 21.4 mm
    close(21 + .4, 21.4, "reading"); vernier(f, 0, 0, 32, 18, 34, 21.4, 10, labels=5); close((21.4 + 4 * .9) % 1, 0, "line 4 fits")


@fig
def test_screw(f):     # test: pitch 0.5 mm, 50 divisions, 3.5 mm seen, line 12
    close(3.5 + .12, 3.62, "reading"); thimble(f, 0, 0, 1, 12, 50, .5, mm=3.62, umm=44)


for fn in FIGS:
    f = PhysFig(fn.__name__); fn(f); write(f, OUT)
if __name__ == "__main__": print(f"class11_physics_15: {len(FIGS)} figures ok")
