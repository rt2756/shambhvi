"""Figures for class 10 science Ch 10, The human eye and the colourful world. Every ray is computed, not sketched.
The eye is drawn as one thin converging lens (cornea + eye lens together) with the retina a fixed distance behind it;
rays are traced through thin lenses (a ray at height y has its slope changed by -y/f), and the point where they meet is
asserted to be on, in front of, or behind the retina as the lens formula 1/v - 1/u = 1/f says. The spectacle lens for
myopia is asserted to send parallel rays out as if from the far point, and for hypermetropia to send rays from the
normal near point out as if from the eye's own near point. Prism rays use Snell's law in vector form; r1 + r2 = A and
D = i + e - A are asserted, violet is asserted to bend most, and the second, upside-down prism is asserted to send every
colour out parallel to the incoming white light. The raindrop's rainbow angles (about 42 degrees for red, 40.6 for
violet) are found by searching all entry heights. Atmospheric bending is traced layer by layer (refractive indices
exaggerated so it shows): the star is asserted to look higher than it is, and the Sun to be seen while it is still
below the horizon. Sunlight's path through the air is asserted to be much longer at sunset than at noon."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, blob, box, ellipse, rrect, pointer, GREY, BLUE, RED, GREEN, ORANGE, PURPLE
from class10_science_9 import arrow_on, norm, dot2, reflect, meet_lines, clip, RAY, NORM, GLASSF

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

EYEF, RETINA, LENSF, IRIS = "#fffde7", "#d81b60", "#e1f5fe", "#5d4037"
SPEC = "#0277bd"
VIBGYOR = [("violet", "#8e24aa"), ("indigo", "#3949ab"), ("blue", "#1e88e5"), ("green", "#43a047"),
           ("yellow", "#fbc02d"), ("orange", "#fb8c00"), ("red", "#e53935")]


def refract(d, n, eta):
    """Snell's law in vector form. d: unit direction; n: unit normal pointing back into the incoming side;
    eta = n1 / n2. Returns the new unit direction, or None for total internal reflection."""
    ci = -dot2(n, d)
    k = 1 - eta * eta * (1 - ci * ci)
    if k < 0: return None
    t = eta * ci - math.sqrt(k)
    return norm((eta * d[0] + t * n[0], eta * d[1] + t * n[1]))


def ang(d): return math.degrees(math.atan2(d[1], d[0])) % 360


def hit_line(p, d, a, b):
    """Where the ray p + s d meets the line through a and b."""
    return meet_lines(p, d, a, norm((b[0] - a[0], b[1] - a[1])))


# ---------------------------------------------------------------- the eye

EYE_C, EYE_R, RET = 40, 60, 100      # eyeball centre x, radius; retina at x = 100 on the axis (lens at x = 0)


def eye_outline():
    yc = 22
    xe = EYE_C - math.sqrt(EYE_R ** 2 - yc ** 2)
    xf = -26
    c = ((xe ** 2 + yc ** 2) - xf ** 2) / (2 * (xe - xf))      # cornea circle centre on the axis
    rc = c - xf
    a0 = math.degrees(math.atan2(yc, xe - EYE_C))
    pts = [along(P(EYE_C, 0), a0 - k * 2 * a0 / 60, EYE_R) for k in range(61)]     # the long way round the back
    b0 = math.degrees(math.atan2(-yc, xe - c)) % 360; b1 = math.degrees(math.atan2(yc, xe - c))
    pts += [along(P(c, 0), b0 - k * (b0 - b1) / 20, rc) for k in range(1, 20)]
    for p in pts[61:]: assert p[0] < xe + 1e-6          # the cornea bulges out in front of the eyeball
    return pts


def draw_eye(f, ox, oy, t=6, parts=False):
    """Eyeball with cornea, iris, lens (half-thickness t), ciliary muscles, retina and optic nerve. Lens at x = ox."""
    g = lambda p: add(p, (ox, oy))
    f.poly([g(p) for p in eye_outline()], fill=EYEF, color=INK)
    ret = [along(P(EYE_C, 0), a, EYE_R - 3) for a in range(-55, 56, 5)]
    for p, q in zip(ret, ret[1:]): f.seg(g(p), g(q), color=RETINA, w=4)
    nerve = [along(P(EYE_C, 0), -14, EYE_R - 2), along(P(EYE_C, 0), -2, EYE_R - 2)]
    nerve += [add(nerve[1], (34, -6)), add(nerve[0], (30, -10))]
    f.poly([g(p) for p in [nerve[0], nerve[1], nerve[2], nerve[3]]], fill="#ffe082", color=INK)
    wall = math.sqrt(EYE_R ** 2 - EYE_C ** 2)
    for s in (1, -1):
        f.poly([g(P(-7, s * 10)), g(P(-4, s * 10)), g(P(-4, s * (wall - 3))), g(P(-7, s * (wall - 3)))], fill=IRIS, color=IRIS)
        blob(f, g(P(2, s * (wall - 9))), 4, 7, "#ef9a9a", color="#c62828")
    f.poly([g(p) for p in ellipse(P(0, 0), t, 22)], fill=LENSF, color="#0277bd")
    return g


def trace(p0, d0, lenses, x_end):
    """Paraxial thin-lens trace: start at p0 with slope d0; each lens (x, fl) changes the slope by -y / fl.
    Returns the corner points up to x = x_end."""
    pts = [p0]; p, m = p0, d0
    for x, fl in lenses:
        q = P(x, p[1] + m * (x - p[0])); pts.append(q)
        m = m - q[1] / fl; p = q
    pts.append(P(x_end, p[1] + m * (x_end - p[0])))
    return pts, m


def focus_of(lenses, u):
    """Where rays from an axial point at x = u (None = very far away) meet after the lenses (lens formula, lens by lens)."""
    x = u
    for xl, fl in lenses:
        if x is None: v = fl
        else:
            uu = x - xl
            v = 1 / (1 / fl + 1 / uu)
        x = xl + v
    return x


def eye_panel(f, ox, oy, fe, t, u, specs=None, title="", where="on", xl=None, mark=None, focus_dot=True):
    """Rays from an axial point at x = u (None: from very far away) through spectacles (x, f) and an eye of focal
    length fe; asserts that they meet on / in front of / behind the retina."""
    lenses = ([specs] if specs else []) + [(0, fe)]
    xf = focus_of(lenses, u)
    want = {"on": abs(xf - RET) < 1e-6, "front": xf < RET - 5, "behind": xf > RET + 5}[where]
    assert want, (title, xf)
    xl = xl if xl is not None else (u if u is not None else -150)
    f.seg(P(ox + xl - 10, oy), P(ox + RET + 50, oy), color=NORM, w=1)
    g = draw_eye(f, ox, oy, t)
    if specs:
        xs, fs = specs
        sub = Fig("s")
        from class10_science_9 import draw_lens
        draw_lens(sub, fs, 30)
        for it in sub.items:
            if it[0] == "fillpoly": f.poly([g(add(p, (xs, 0))) for p in it[1]], fill="#e3f2fd", color=SPEC)
    first_x = specs[0] if specs else 0
    for h in (16, -16):
        if u is None: p0, m0 = P(xl, h), 0.0
        else: p0, m0 = P(u, 0), h / (first_x - u)
        pts, m = trace(p0, m0, lenses, RET)
        for a, b in zip(pts, pts[1:]): arrow_on(f, g(a), g(b), w=1.8, head=6)
        if where == "behind":
            f.seg(g(pts[-1]), g(P(xf, 0)), color=RAY, w=1.3, dash="4,3")
    if focus_dot: f.dot(g(P(xf, 0)), color="#2e7d32")
    if u is not None: f.dot(g(P(u, 0)), color=INK)
    if mark:
        for x, lab in mark: f.label(g(P(x, -16)), lab, size=11, bold=True)
    f.label(g(P((xl + RET + 50) / 2, -82)), title, size=11, bold=True)
    return xf


@fig
def eye_structure():
    """The parts of the eye, with light from a tree forming a small, real, upside-down image on the retina."""
    f = Fig("eye_structure")
    S = 1.9
    g0 = lambda p: mul(p, S)
    sub = Fig("e"); g = draw_eye(sub, 0, 0, 7)
    for it in sub.items:
        if it[0] == "fillpoly": f.poly([g0(p) for p in it[1]], fill=it[2], color=it[3])
        elif it[0] == "line": f.seg(g0(it[1]), g0(it[2]), color=it[3], w=it[4] * 1.4)
    # object: a tree 150 units tall, 900 units away (scaled down); eye focal length chosen so it focuses on the retina
    u, h = -360, 70
    fe = 1 / (1 / RET - 1 / u)
    v = 1 / (1 / fe + 1 / u); m = v / u
    assert abs(v - RET) < 1e-9 and m < 0 and abs(m) < 1
    top = P(u, h)
    for yl in (8.0, 0.0, -8.0):           # through the pupil
        q = P(0, yl); ii = P(RET, m * h)
        arrow_on(f, g0(top), g0(q), color="#43a047", w=1.6, head=6)
        arrow_on(f, g0(q), g0(ii), color="#43a047", w=1.6, head=6)
    # the tree
    f.seg(g0(P(u, 0)), g0(P(u, h * 0.45)), color="#6d4c41", w=6)
    blob(f, g0(P(u, h * 0.72)), 22 * S * 0.6, 30 * S * 0.6, "#a5d6a7", color="#2e7d32")
    # its image on the retina, upside down
    f.seg(g0(P(RET - 2, 0)), g0(P(RET - 2, m * h * 0.45)), color="#6d4c41", w=3)
    blob(f, g0(P(RET - 2, m * h * 0.72)), 3, 4.5, "#a5d6a7", color="#2e7d32")
    f.dot(g0(P(RET, m * h)), color="#2e7d32")
    wall = math.sqrt(EYE_R ** 2 - EYE_C ** 2)
    pointer(f, g0(P(-24, 12)), "cornea", "L", 30, 80)
    pointer(f, g0(P(-6, 26)), "iris", "L", 70, 120)
    pointer(f, g0(P(-6, 0)), "pupil", "L", -30, 105)
    pointer(f, g0(P(5, -14)), "eye lens", "L", -78, 125)
    pointer(f, g0(P(2, wall - 9)), "ciliary muscles", "R", 50, 150)
    pointer(f, g0(along(P(EYE_C, 0), 40, EYE_R - 3)), "retina", "R", 30, 80)
    pointer(f, g0(P(EYE_C + EYE_R + 20, -12)), "optic nerve (to the brain)", "R", -30, 40)
    f.label(g0(P(u, -20)), "object", size=11, bold=True)
    pointer(f, g0(P(RET - 1, m * h)), "image: real, upside down", "R", -70, 60, size=11)
    f.label(g0(P(-120, -110)), "eyeball about 2.3 cm across · picture not to scale", size=10, color=GREY)
    return f


@fig
def accommodation():
    """The same eye looking (a) far away: ciliary muscles relaxed, thin lens, long focal length; (b) at a book 25 cm away:
    muscles tightened, thick lens, short focal length. Both images land on the retina."""
    f = Fig("accommodation")
    near = -150    # stands for 25 cm
    f_far = RET
    f_near = 1 / (1 / RET - 1 / near)
    assert f_near < f_far
    eye_panel(f, 0, 0, f_far, 4, None, title="(a) looking far away: muscles relaxed, thin lens, focal length longer", xl=-170)
    eye_panel(f, 0, -190, f_near, 10, near, title="(b) looking at a book at 25 cm: muscles tighten, thick lens, focal length shorter", xl=-170)
    f.label(P(-150, -205), "book", size=11, bold=True)
    f.label(P(-150, 30), "rays from far away arrive parallel", size=10, color=GREY)
    f.label(P(-40, 70), f"focal length {f_far:.0f}", size=10, color=GREY)
    f.label(P(-40, -120), f"focal length {f_near:.0f} (same retina distance {RET})", size=10, color=GREY)
    return f


@fig
def myopia():
    """Myopia. (a) The eye sees clearly only up to its far point. (b) Light from far away meets in front of the retina.
    (c) A concave spectacle lens spreads the parallel rays as if they came from the far point, and the eye then focuses
    them on the retina. Far point 220 units stands for 80 cm (not to scale)."""
    f = Fig("myopia")
    Fp = -220
    fe = 1 / (1 / RET - 1 / Fp)
    xs = -35
    fs = Fp - xs
    assert fs < 0
    assert abs(focus_of([(xs, fs)], None) - Fp) < 1e-9     # the spectacles make far light seem to come from the far point
    eye_panel(f, 0, 0, fe, 8, Fp, title="(a) a myopic eye sees clearly up to its far point F", mark=[(Fp, "F")], xl=-240)
    xf = eye_panel(f, 0, -180, fe, 8, None, title="(b) light from far away meets IN FRONT of the retina: blurred", where="front", xl=-240)
    eye_panel(f, 0, -360, fe, 8, None, specs=(xs, fs), title="(c) a concave lens corrects it: rays now meet on the retina", xl=-240)
    for h in (16, -16):
        q = P(xs, h); m = 0 - h / fs
        back = add(q, mul((1, m), Fp - xs))
        f.seg(add(back, (0, -360)), add(q, (0, -360)), color=RAY, w=1.2, dash="4,3")
        assert abs(back[1]) < 1e-9
    f.dot(P(Fp, -360), color=INK); f.label(P(Fp - 14, -364), "F", size=11, bold=True)
    f.label(P(Fp + 40, -300), "dashed: the rays seem to come from F", size=10, color=GREY, anchor="start")
    return f


@fig
def hypermetropia():
    """Hypermetropia. (a) The eye sees clearly only from its near point N, farther than the normal N' (25 cm).
    (b) Rays from an object at N' meet behind the retina. (c) A convex spectacle lens bends them so they seem to come
    from N, and the eye focuses them on the retina. N at 300 units stands for 1 m (not to scale)."""
    f = Fig("hypermetropia")
    Nn, Nh = -150, -300
    fe = 1 / (1 / RET - 1 / Nh)
    xs = -35
    uu, vv = Nn - xs, Nh - xs
    fs = 1 / (1 / vv - 1 / uu)
    assert fs > 0
    assert abs(focus_of([(xs, fs)], Nn) - Nh) < 1e-9     # the spectacles make N' look as if it were at N
    eye_panel(f, 0, 0, fe, 5, Nh, title="(a) a hypermetropic eye sees clearly only from its near point N", mark=[(Nh, "N"), (Nn, "N′")], xl=-320)
    eye_panel(f, 0, -180, fe, 5, Nn, title="(b) rays from N′ meet BEHIND the retina: blurred", where="behind", mark=[(Nn, "N′")], xl=-320)
    eye_panel(f, 0, -360, fe, 5, Nn, specs=(xs, fs), title="(c) a convex lens corrects it: rays now meet on the retina", mark=[(Nn, "N′"), (Nh, "N")], xl=-320)
    for h in (16, -16):
        q = P(xs, h); m0 = h / (xs - Nn); m = m0 - h / fs
        back = add(q, mul((1, m), Nh - xs))
        assert abs(back[1]) < 1e-9
        f.seg(add(back, (0, -360)), add(q, (0, -360)), color=RAY, w=1.2, dash="4,3")
    f.dot(P(Nh, -360), color=INK)
    f.label(P(Nh + 20, -300), "dashed: the rays seem to come from N", size=10, color=GREY, anchor="start")
    f.label(P(-90, 60), "N′ = normal near point (25 cm)   N = this eye's near point", size=10, color=GREY)
    return f


# ---------------------------------------------------------------- the prism

PA, PB, PC = P(0, 92.5 * math.sqrt(3)), P(-92.5, 0), P(92.5, 0)


def prism_ray(n, i, E):
    """A ray hitting face AB at E with angle of incidence i; returns (in dir, inside dir, F, out dir, r1, r2, e)."""
    nAB = norm((-(PA[1] - PB[1]), PA[0] - PB[0]))          # outward normal of AB (points left-up)
    assert nAB[0] < 0
    nin = mul(nAB, -1)
    d0 = (math.cos(math.radians(ang(nin) + i)), math.sin(math.radians(ang(nin) + i)))
    d1 = refract(d0, nAB, 1 / n)
    F = hit_line(E, d1, PA, PC)
    nAC = norm((PA[1] - PC[1], -(PA[0] - PC[0])))          # outward normal of AC (points right-up)
    assert nAC[0] > 0
    d2 = refract(d1, mul(nAC, -1), n)
    r1 = math.degrees(math.acos(dot2(d1, nin)))
    r2 = math.degrees(math.acos(dot2(d1, nAC)))
    e = math.degrees(math.acos(dot2(d2, nAC)))
    return d0, d1, F, d2, r1, r2, e


@fig
def prism_refraction():
    """Light through a glass prism (angle A = 60 degrees, n = 1.5, i = 40 degrees): it bends towards the normal going in
    and away from it coming out, and comes out turned through the angle of deviation D."""
    f = Fig("prism_refraction")
    n, i = 1.5, 40
    E = add(PB, mul((PA[0] - PB[0], PA[1] - PB[1]), 0.45))
    d0, d1, F, d2, r1, r2, e = prism_ray(n, i, E)
    A = 60
    assert abs(r1 + r2 - A) < 1e-6
    D = (ang(d0) - ang(d2)) % 360
    assert abs(D - (i + e - A)) < 1e-6
    f.poly([PA, PB, PC], fill=GLASSF, color="#0277bd")
    Pp = add(E, mul(d0, -170)); Q = add(E, mul(d0, -90)); S = add(F, mul(d2, 170)); R = add(F, mul(d2, 90))
    arrow_on(f, Pp, E); arrow_on(f, E, F); arrow_on(f, F, S)
    X = meet_lines(E, d0, F, d2)
    f.seg(E, add(X, mul(d0, 120)), color=GREY, w=1.3, dash="5,4")
    f.seg(F, add(X, mul(d2, -70)), color=GREY, w=1.3, dash="5,4")
    nAB = norm((-(PA[1] - PB[1]), PA[0] - PB[0])); nAC = norm((PA[1] - PC[1], -(PA[0] - PC[0])))
    for p, nn in ((E, nAB), (F, nAC)):
        f.seg(add(p, mul(nn, 60)), add(p, mul(nn, -60)), color=NORM, w=1.2, dash="5,4")
    f.angle(E, ang(nAB), (ang(d0) + 180) % 360, "i", expect=i, r=26, color=BLUE)
    f.angle(E, ang(mul(nAB, -1)), ang(d1), "r", expect=r1, r=30, color=GREEN)
    f.angle(F, ang(d1) + 180, ang(mul(nAC, -1)), "r₂", expect=r2, r=28, color=GREEN)
    f.angle(F, ang(d2), ang(nAC), "e", expect=e, r=26, color=BLUE)
    f.angle(X, ang(d2) + 180, ang(d0) + 180, "D", expect=D, r=52, color=RED, lr=64)
    f.angle(PA, 240, 300, "A", expect=A, r=22, color=PURPLE)
    for p, lab, off in ((PA, "A", (0, 12)), (PB, "B", (-12, -10)), (PC, "C", (12, -10)), (E, "E", (-14, 8)), (F, "F", (16, -12)),
                        (Pp, "P", (-10, 6)), (Q, "Q", (-6, 12)), (R, "R", (4, 12)), (S, "S", (10, 6))):
        if lab in "PQRS": f.dot(p, color=INK)
        f.label(add(p, off), lab, size=12, bold=True)
    f.label(P(0, -40), f"A = 60°, i = {i}°, r ≈ {r1:.0f}°, r₂ ≈ {r2:.0f}°, e ≈ {e:.0f}°, D ≈ {D:.0f}° (glass with n = 1.5)", size=11, bold=True)
    f.label(P(0, -58), "dashed grey: the incoming ray carried straight on, and the outgoing ray traced back", size=10, color=GREY)
    return f


def fan(n_red=1.48, n_violet=1.60):
    return [(name, col, n_red + (n_violet - n_red) * (6 - k) / 6) for k, (name, col) in enumerate(VIBGYOR)]


@fig
def dispersion():
    """White light through a prism splits into a spectrum: violet bends most, red least. The spread is exaggerated
    (n from 1.48 for red to 1.60 for violet) so the colours can be seen apart."""
    f = Fig("dispersion")
    i = 40
    E = add(PB, mul((PA[0] - PB[0], PA[1] - PB[1]), 0.45))
    f.poly([PA, PB, PC], fill=GLASSF, color="#0277bd")
    d0 = prism_ray(1.5, i, E)[0]
    Wd = add(E, mul(d0, -200))
    f.seg(Wd, E, color="#9e9e9e", w=5)
    slit = add(E, mul(d0, -150))
    for s in (1, -1):
        f.seg(add(slit, (0, s * 6)), add(slit, (0, s * 50)), color=INK, w=6)
    f.label(add(slit, (0, 64)), "slit in cardboard", size=10)
    f.label(add(slit, (-14, -34)), "white light", size=11, bold=True, anchor="end")

    Dprev = 999; xs = 380; hits = []
    for name, col, n in fan():
        _, d1, F, d2, r1, r2, e = prism_ray(n, i, E)
        D = (ang(d0) - ang(d2)) % 360
        assert D < Dprev; Dprev = D           # red to violet in this list is violet first: deviation must fall
        Sx = add(F, mul(d2, (xs - F[0]) / d2[0]))
        f.seg(E, F, color=col, w=1.6); f.seg(F, Sx, color=col, w=2.2)
        hits.append((Sx, name, col, D))
    f.seg(P(xs, hits[0][0][1] - 30), P(xs, hits[-1][0][1] + 30), color=INK, w=4)
    for Sx, name, col, D in hits:
        f.label(add(Sx, (10, -4)), name, size=11, anchor="start", color=col, bold=True)
    assert hits[0][3] > hits[-1][3]
    f.label(P(xs, hits[-1][0][1] + 44), "screen", size=11, bold=True)
    f.label(P(100, hits[0][0][1] - 50), "violet bends the most, red the least (spread exaggerated)", size=11, bold=True)
    return f


@fig
def newton_prisms():
    """Newton's test: a second, identical prism turned upside down puts the colours back together. Every colour leaves
    the second prism parallel to the white light that went in, so they overlap again as white light."""
    f = Fig("newton_prisms")
    i, gap = 40, 26
    E = add(PB, mul((PA[0] - PB[0], PA[1] - PB[1]), 0.45))
    nAC = norm((PA[1] - PC[1], -(PA[0] - PC[0])))
    A2, C2 = add(PC, mul(nAC, gap)), add(PA, mul(nAC, gap))
    B2 = add(add(PA, PC), add(mul(PB, -1), mul(nAC, gap)))
    f.poly([PA, PB, PC], fill=GLASSF, color="#0277bd")
    f.poly([A2, B2, C2], fill=GLASSF, color="#0277bd")
    d0 = prism_ray(1.5, i, E)[0]
    f.seg(add(E, mul(d0, -170)), E, color="#9e9e9e", w=5)
    f.label(add(E, add(mul(d0, -170), (20, 14))), "white light", size=11, bold=True)
    nA2B2 = norm((-(A2[1] - B2[1]), A2[0] - B2[0]))
    if dot2(nA2B2, (1, 0)) < 0: nA2B2 = mul(nA2B2, -1)
    outs = []
    for name, col, n in fan():
        _, d1, F, d2, *_ = prism_ray(n, i, E)
        G = hit_line(F, d2, A2, C2)
        d3 = refract(d2, mul(nAC, -1), 1 / n)
        H = hit_line(G, d3, A2, B2)
        d4 = refract(d3, mul(nA2B2, -1), n)
        assert abs(d4[0] - d0[0]) < 1e-9 and abs(d4[1] - d0[1]) < 1e-9    # leaves parallel to the white light
        f.seg(E, F, color=col, w=1.4); f.seg(F, G, color=col, w=1.6); f.seg(G, H, color=col, w=1.4)
        f.seg(H, add(H, mul(d4, 60)), color=col, w=1.6)
        outs.append(add(H, mul(d4, 60)))
    end = outs[3]
    f.seg(end, add(end, mul(d0, 120)), color="#9e9e9e", w=5)
    f.label(add(end, add(mul(d0, 120), (10, 16))), "white light again", size=11, bold=True)
    f.label(P(40, -36), "first prism splits the light · second prism, upside down, joins it back", size=11, bold=True)
    return f


# ---------------------------------------------------------------- rainbow

def drop_path(n, x0, R=1.0):
    """Sunlight travelling in +x enters a drop (centre at the origin) at height b = x0 R: refraction in, one reflection
    at the back, refraction out. Returns the points and the exit direction."""
    d0 = (1.0, 0.0); b = x0 * R
    E = P(-math.sqrt(R * R - b * b), b)
    d1 = refract(d0, norm(E), 1 / n)
    B = add(E, mul(d1, -2 * dot2(E, d1)))
    d2 = reflect(d1, norm(B))
    X = add(B, mul(d2, -2 * dot2(B, d2)))
    d3 = refract(d2, mul(norm(X), -1), n)
    return E, B, X, d3


def bow_angle(n, x0):
    d3 = drop_path(n, x0)[3]
    return math.degrees(math.acos(dot2(d3, (-1.0, 0.0))))


def best_angle(n):
    return max(bow_angle(n, k / 2000) for k in range(1, 2000))


@fig
def rainbow_drop():
    """Inside one raindrop: sunlight is refracted (and split into colours) going in, reflected once off the back, and
    refracted again coming out. Red comes out at about 42 degrees to the sunlight, violet at about 40.6 degrees, so
    you see the bow with the Sun behind you. (Spread inside the drop exaggerated.)"""
    f = Fig("rainbow_drop")
    red, violet = best_angle(1.331), best_angle(1.343)
    assert abs(red - 42.4) < 0.6 and abs(violet - 40.6) < 0.6 and red > violet
    R = 120
    f.poly([mul(p, R) for p in ellipse(P(0, 0), 1, 1, n=72)], fill="#e3f2fd", color=BLUE)
    x0 = 0.86
    for name, col, n in ((VIBGYOR[0][0], VIBGYOR[0][1], 1.40), ("red", VIBGYOR[6][1], 1.331)):
        E, B, X, d3 = drop_path(n, x0, R)
        f.seg(E, B, color=col, w=1.8); f.seg(B, X, color=col, w=1.8)
        arrow_on(f, X, add(X, mul(d3, 190)), color=col, w=2)
        f.label(add(X, add(mul(d3, 200), (0, -12))), name, size=11, color=col, bold=True)
    E = drop_path(1.331, x0, R)[0]
    arrow_on(f, add(E, (-220, 0)), E, color="#9e9e9e", w=4)
    f.label(add(E, (-150, 14)), "sunlight", size=11, bold=True)
    Bp = drop_path(1.331, x0, R)[1]
    pointer(f, E, "1. bends going in: colours split", "R", 70, 150)
    pointer(f, Bp, "2. reflects off the back", "R", 0, 60)
    Xp = drop_path(1.331, x0, R)[2]
    pointer(f, Xp, "3. bends again coming out", "R", -80, 190)
    f.label(P(-30, -R - 180), f"red leaves at about {red:.0f}° to the sunlight, violet at about {violet:.1f}° (spread exaggerated)", size=11, bold=True)
    return f


# ---------------------------------------------------------------- atmospheric refraction

@fig
def star_twinkle():
    """Starlight bends towards the normal as it passes into denser and denser air, so the star seems higher than it
    really is. Refractive indices exaggerated (1.00 to 1.20) so the bending shows."""
    f = Fig("star_twinkle")
    layers = [1.20, 1.15, 1.10, 1.05]          # ground upwards; above the top: space, n = 1
    H = 60; W = 520
    shades = ["#90caf9", "#bbdefb", "#e3f2fd", "#f1f8fe"]
    for k, n in enumerate(layers):
        f.poly([P(0, k * H), P(W, k * H), P(W, (k + 1) * H), P(0, (k + 1) * H)], fill=shades[k], color="#90caf9")
    O = P(W - 60, 0)
    th = 58.0           # angle from the vertical in space
    # trace backwards from the star would need the start point; trace forwards from a start above the top layer
    ns = layers[::-1]   # top layer first
    d = (math.sin(math.radians(th)), -math.cos(math.radians(th)))
    # choose the start so the ray lands on O: trace from a trial start and shift sideways
    def land(x_start):
        p = P(x_start, 4 * H + 90); dd = d; n_prev = 1.0; pts = [p]
        for k, n in enumerate(ns):
            yb = (4 - k) * H
            q = add(p, mul(dd, (yb - p[1]) / dd[1])); pts.append(q)
            dd = refract(dd, (0, 1), n_prev / n); n_prev = n; p = q
        q = add(p, mul(dd, (0 - p[1]) / dd[1])); pts.append(q)
        return pts, dd
    pts, dd = land(0)
    shift = O[0] - pts[-1][0]
    pts, dd = land(shift)
    assert abs(pts[-1][0] - O[0]) < 1e-6
    for a, b in zip(pts, pts[1:]): arrow_on(f, a, b, w=2, head=6)
    star = pts[0]
    L = dist(O, star)
    app = add(O, mul(dd, -L))
    f.seg(O, app, color=GREY, w=1.3, dash="5,4")
    elev_real = math.degrees(math.atan2(star[1] - O[1], O[0] - star[0]))
    elev_app = math.degrees(math.atan2(app[1] - O[1], O[0] - app[0]))
    assert elev_app > elev_real + 3
    for p, col, lab in ((star, "#f9a825", "star: where it really is"), (app, "#fff59d", "where it seems to be: higher")):
        pts5 = [along(p, 90 + 36 * k, 11 if k % 2 == 0 else 4.5) for k in range(10)]
        f.poly(pts5, fill=col, color="#f57f17")
        f.label(add(p, (0, 18)), lab, size=11, bold=True)
    f.seg(pts[1], add(pts[1], (0, -40)), color=NORM, w=1.1, dash="4,3"); f.seg(pts[1], add(pts[1], (0, 30)), color=NORM, w=1.1, dash="4,3")
    blob(f, add(O, (0, 6)), 8, 5, "#ffffff", color=INK); f.label(add(O, (0, -16)), "observer", size=11, bold=True)
    f.label(P(-8, 4 * H + 20), "space", size=11, anchor="end")
    f.label(P(-8, 3.5 * H), "thin air", size=11, anchor="end")
    f.label(P(-8, 0.5 * H), "dense air", size=11, anchor="end")
    f.label(P(W / 2, -40), "light bends towards the normal (dashed) each time it enters denser air (bending exaggerated)", size=10, color=GREY)
    return f


@fig
def sunrise():
    """At sunrise the Sun is still just below the horizon, but the atmosphere bends its light round the curve of the
    Earth, so we see it about 2 minutes early. Traced backwards from the observer's horizontal line of sight through
    air shells whose refractive index falls with height (exaggerated: 1.06 down to 1.00)."""
    f = Fig("sunrise")
    Re, T, K = 520.0, 90.0, 9
    C = P(0, -Re)
    shells = [Re + T * k / K for k in range(1, K + 1)]
    ns = [1.06 - 0.06 * (k + 0.5) / K for k in range(K)]       # n in each shell, inside out
    O = P(0, 0)
    p, d = O, (-1.0, 0.0); pts = [O]
    n_in = ns[0]
    for k, r in enumerate(shells):
        # meet the circle of radius r
        rel = add(p, mul(C, -1)); bq = dot2(rel, d); cq = dot2(rel, rel) - r * r
        s = -bq + math.sqrt(bq * bq - cq)
        q = add(p, mul(d, s)); pts.append(q)
        n_out = ns[k + 1] if k + 1 < K else 1.0
        nrm = norm(add(q, mul(C, -1)))
        d = refract(d, mul(nrm, -1), n_in / n_out); n_in = n_out; p = q
    drop = math.degrees(math.atan2(-d[1], -d[0]))
    assert drop > 2, drop          # the light we see along the horizon came from below it
    sun_real = add(p, mul(d, 150))
    sun_app = P(pts[-1][0] - 150 - 60, 0)
    # earth and air
    arc = [along(C, a, Re) for a in [90 - 40 + k for k in range(81)]]
    f.poly(arc + [along(C, 130, Re - 40), along(C, 50, Re - 40)], fill="#c5e1a5", color="#558b2f")
    for k, r in enumerate(shells):
        a_pts = [along(C, 90 - 38 + j, r) for j in range(77)]
        for a, b in zip(a_pts, a_pts[1:]): f.seg(a, b, color="#90caf9", w=1)
    for a, b in zip(pts, pts[1:]): arrow_on(f, b, a, w=2, head=6)
    arrow_on(f, sun_real, pts[-1], w=2, head=6)
    f.seg(O, sun_app, color=GREY, w=1.3, dash="5,4")
    for c, fill, lab, dy in ((sun_real, "#ffb300", "real Sun: still below the horizon", -36), (sun_app, "#fff59d", "where we see it", 34)):
        f.poly(ellipse(c, 22, 22), fill=fill, color="#f57f17")
        f.label(add(c, (0, dy)), lab, size=11, bold=True)
    blob(f, add(O, (0, 6)), 8, 5, "#ffffff", color=INK); f.label(add(O, (30, 12)), "observer", size=11, bold=True, anchor="start")
    f.label(add(O, (-120, 12)), "horizon (dashed)", size=10, color=GREY)
    f.label(add(O, (-60, -60)), "Earth", size=12, bold=True)
    f.label(add(along(C, 100, shells[-1]), (0, 12)), "air: thinner higher up (bending exaggerated)", size=10, color=GREY)
    return f


# ---------------------------------------------------------------- scattering

@fig
def sky_colour():
    """Sunlight's path through the air is short at noon and long at sunrise or sunset. Along a long path almost all the
    blue is scattered out sideways, so the Sun looks red; the scattered blue is what colours the sky."""
    f = Fig("sky_colour")
    Re, T = 300.0, 60.0
    C = P(0, -Re)
    A = P(0, 0); B = P(Re, -Re)
    noon = T
    yin = -Re + math.sqrt((Re + T) ** 2 - Re ** 2)
    dusk = yin - B[1]
    assert dusk > 3 * noon, (noon, dusk)
    f.poly([along(C, a, Re + T) for a in range(-12, 193, 3)], fill="#e3f2fd", color="#90caf9")
    f.poly([along(C, a, Re) for a in range(-12, 193, 3)], fill="#c5e1a5", color="#558b2f")
    for x in (-24, 0, 24):
        arrow_on(f, P(x, T + 80), P(x, 0), color="#fbc02d", w=3)
    arrow_on(f, P(Re, yin + 80), B, color="#fbc02d", w=3)
    f.seg(P(Re, yin), B, color="#fb8c00", w=3)
    f.seg(add(B, (0, 24)), B, color="#e53935", w=3)
    for k, (x0, y0) in enumerate([(0, 40), (0, 15), (Re, yin - 20), (Re, yin - 70), (Re, yin - 120), (Re, yin - 160)]):
        a = (35 + 70 * k) % 360
        arrow_on(f, P(x0, y0), along(P(x0, y0), a, 26), color="#1e88e5", w=1.6, head=5)
    f.label(P(0, T + 96), "Sun overhead", size=11, bold=True)
    f.label(P(Re + 12, yin + 90), "Sun low on the horizon", size=11, bold=True, anchor="start")
    f.label(P(-30, -30), "A", size=12, bold=True)
    f.label(add(B, (16, -12)), "B", size=12, bold=True)
    f.label(P(0, -Re - 90), f"A at noon: short path through air ({noon:.0f}) · B at sunset: long path ({dusk:.0f})", size=11, bold=True)
    f.label(P(0, -Re - 108), "blue arrows: blue light scattered sideways by air; at B so much is lost that the Sun looks red", size=10, color=GREY)
    f.label(P(0, -Re - 124), "thickness of air exaggerated; really the sunset path is about 38 times the noon path", size=10, color=GREY)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        with open(os.path.join(OUT, f.name + ".svg"), "w") as fh:
            fh.write(f.svg())
    print(f"{len(FIGS)} figures written")
