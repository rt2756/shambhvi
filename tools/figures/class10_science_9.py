"""Figures for class 10 science Ch 9, Light: reflection and refraction. Every ray diagram is computed, not sketched.
Coordinates follow the New Cartesian sign convention: the mirror's pole / the lens's optical centre is the origin, light
comes from the left, distances to the right are +, heights above the axis are +.
Mirrors: a ray parallel to the axis is sent through F (concave) or away from F (convex); a ray to the pole is reflected
at an equal angle. The two reflected rays are intersected numerically and the meeting point is asserted to equal the
mirror formula's v (1/v + 1/u = 1/f) and m = -v/u. Lenses: a parallel ray goes through (or away from) F2; a ray through
O goes straight on; their meeting point is asserted to equal 1/v - 1/u = 1/f and m = v/u. Refraction uses Snell's law
(sin i = n sin r): the slab's emergent ray is asserted parallel to the incident ray, the coin-in-water rays are
asserted to meet above the real coin, and the convex mirror's field of view is asserted wider than a plane mirror's."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, blob, box, ellipse, rrect, pointer, GREY, BLUE, RED, GREEN, ORANGE, PURPLE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "9")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RAY, NORM, GLASSF, WATER = "#e53935", "#757575", "#e1f5fe", "#bbdefb"
OBJ, IMG = "#1565c0", "#2e7d32"


def arrow_on(f, a, b, color=RAY, w=2, at=0.5, head=7, dash=None):
    f.seg(a, b, color=color, w=w, dash=dash)
    if dist(a, b) < 12 or dash: return
    m = add(a, mul((b[0] - a[0], b[1] - a[1]), at)); d = dirto(a, b)
    for s in (1, -1): f.seg(along(m, d + 180 + 25 * s, head), m, color=color, w=w)


def norm(v):
    L = math.hypot(*v); return (v[0] / L, v[1] / L)


def dot2(u, v): return u[0] * v[0] + u[1] * v[1]


def reflect(d, n):
    k = 2 * dot2(d, n); return (d[0] - k * n[0], d[1] - k * n[1])


def meet_lines(p, d, q, e):
    """Intersection of the lines p + s d and q + t e."""
    den = d[0] * e[1] - d[1] * e[0]
    if abs(den) < 1e-12: return None
    s = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den
    return add(p, mul(d, s))


def to_x(p, d, x):
    """Point on the line p + s d where it reaches x."""
    return add(p, mul(d, (x - p[0]) / d[0]))


def clip(p, d, xmin=-155, ymax=70, xmax=1e9):
    """Extend from p along d until x reaches xmin / xmax or |y| reaches ymax."""
    ts = []
    if d[0] < 0: ts.append((xmin - p[0]) / d[0])
    if d[0] > 0: ts.append((xmax - p[0]) / d[0])
    if d[1] > 0: ts.append((ymax - p[1]) / d[1])
    if d[1] < 0: ts.append((-ymax - p[1]) / d[1])
    return add(p, mul(d, min(ts)))


def mirror_x(fl, y):
    """x of the mirror surface at height y (radius 2|f|, pole at the origin)."""
    R = 2 * abs(fl)
    return 2 * fl + (1 if fl < 0 else -1) * math.sqrt(R * R - y * y)


def draw_mirror(f, fl, A):
    pts = [P(mirror_x(fl, y), y) for y in [-A + 2 * A * k / 40 for k in range(41)]]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=INK, w=3)
    for k in range(0, 41, 4):
        p = pts[k]; f.seg(p, add(p, (8, -6)), color=INK, w=1)


def draw_lens(f, fl, A):
    if fl > 0:
        t = 9
        ps = [P(t * (1 - (y / A) ** 2), y) for y in [A - 2 * A * k / 30 for k in range(31)]]
        ps += [P(-t * (1 - (y / A) ** 2), y) for y in [-A + 2 * A * k / 30 for k in range(31)]]
    else:
        t, c = 12, 3
        ps = [P(c + (t - c) * (y / A) ** 2, y) for y in [A - 2 * A * k / 30 for k in range(31)]]
        ps += [P(-c - (t - c) * (y / A) ** 2, y) for y in [-A + 2 * A * k / 30 for k in range(31)]]
    f.poly(ps, fill=GLASSF, color="#0277bd")


def axis(f, xl, xr, marks, oy=0):
    f.seg(P(xl, oy), P(xr, oy), color=NORM, w=1.2)
    for x, t in marks:
        f.seg(P(x, oy - 3), P(x, oy + 3), color=INK, w=1.4)
        f.label(P(x + (9 if t == "P" else 15 if t == "O" else 0), oy - 14), t, size=11, bold=True)


def obj_arrow(f, x, h, color=OBJ, dash=None, w=3, oy=0):
    if abs(h) < 0.5:
        f.dot(P(x, oy), color=color); return
    tip = P(x, oy + h); f.seg(P(x, oy), tip, color=color, w=w, dash=dash)
    s = 1 if h > 0 else -1
    for k in (1, -1): f.seg(tip, add(tip, (5 * k, -7 * s)), color=color, w=w)


def mirror_image(fl, u, h):
    """Build the image from two rays and check it against the formula. Returns (v, m) or None (rays parallel)."""
    O = P(u, h)
    # ray A: parallel to the axis, hits the mirror plane at (0, h), then goes through / away from F = (fl, 0)
    pa, da = P(0, h), norm((fl - 0, 0 - h))
    # ray B: to the pole, reflected with equal angles about the axis (the normal at the pole)
    pb, db = P(0, 0), reflect(norm((0 - u, 0 - h)), (1, 0))
    I = meet_lines(pa, da, pb, db)
    if abs(1 / fl - 1 / u) < 1e-9:
        assert I is None or abs(I[0]) > 1e6
        return None
    v = 1 / (1 / fl - 1 / u); m = -v / u
    assert abs(I[0] - v) < 1e-6 and abs(I[1] - m * h) < 1e-6, (I, v, m * h)
    return v, m


def lens_image(fl, u, h):
    pa, da = P(0, h), norm((fl - 0, 0 - h)) if fl > 0 else norm((0 - fl, h - 0))
    pb, db = P(0, 0), norm((0 - u, 0 - h))
    I = meet_lines(pa, da, pb, db)
    if abs(1 / fl + 1 / u) < 1e-9:
        assert I is None or abs(I[0]) > 1e6
        return None
    v = 1 / (1 / fl + 1 / u); m = v / u
    assert abs(I[0] - v) < 1e-6 and abs(I[1] - m * h) < 1e-6, (I, v, m * h)
    return v, m


def mirror_panel(f, ox, oy, fl, u, h, title, xl=-175, xr=70, A=48, note=None):
    """One labelled ray diagram for a mirror at (ox, oy). u=None means an object very far away."""
    g = lambda p: add(p, (ox, oy))
    seg = lambda a, b, **k: arrow_on(f, g(a), g(b), **k)
    axis(f, ox + xl, ox + xr, [(ox, "P"), (ox + fl, "F"), (ox + 2 * fl, "C")], oy)
    if u is None:
        if fl < 0:
            t = 0.3
            a0 = P(xl, -t * (xl - fl)); seg(a0, P(mirror_x(fl, -t * (0 - fl)), -t * (0 - fl)))
            yF = -t * (0 - fl); seg(P(mirror_x(fl, yF), yF), P(xl, yF))
            b0 = P(xl, -t * xl); seg(b0, P(0, 0)); seg(P(0, 0), P(xl, t * xl))
            I = P(fl, fl * t)
            assert abs(meet_lines(P(0, yF), (-1, 0), P(0, 0), norm((xl, t * xl)))[0] - fl) < 1e-6
            f.dot(g(I), color=IMG)
        else:
            for y in (16, 34):
                x = mirror_x(fl, y); seg(P(xl, y), P(x, y))
                d = norm((x - fl, y)); seg(P(x, y), clip(P(x, y), d, xl + 5, 72))
                f.seg(g(P(x, y)), g(P(fl, 0)), color=RAY, w=1.4, dash="5,4")
            f.dot(g(P(fl, 0)), color=IMG)
    else:
        res = mirror_image(fl, u, h)
        obj_arrow(f, ox + u, h, oy=oy)
        xa = mirror_x(fl, h)
        seg(P(u, h), P(xa, h)); seg(P(u, h), P(0, 0))
        if res is None:
            d1 = norm((fl - xa, -h)); seg(P(xa, h), clip(P(xa, h), d1, xl + 5, 72))
            d2 = norm((u, -h)); seg(P(0, 0), clip(P(0, 0), d2, xl + 5, 72))
        else:
            v, m = res; I = P(v, m * h)
            if v < 0:
                xe = max(xl, v - 25)
                for p in (P(xa, h), P(0, 0)):
                    d = norm((I[0] - p[0], I[1] - p[1])); seg(p, to_x(p, d, xe))
            else:
                for p in (P(xa, h), P(0, 0)):
                    d = norm((p[0] - I[0], p[1] - I[1])); seg(p, clip(p, d, xl + 5, 72))
                    f.seg(g(p), g(I), color=RAY, w=1.4, dash="5,4")
            obj_arrow(f, ox + v, m * h, color=IMG, dash=None if v < 0 else "5,3", oy=oy)
    yb = -max(A, 60) - 20
    f.label(g(P((xl + xr) / 2, yb)), title, size=11, bold=True)
    if note: f.label(g(P((xl + xr) / 2, yb - 16)), note, size=10)
    return g


def lens_panel(f, ox, oy, fl, u, h, title, xl=-175, xr=175, A=50, note=None):
    g = lambda p: add(p, (ox, oy))
    seg = lambda a, b, **k: arrow_on(f, g(a), g(b), **k)
    F = abs(fl)
    axis(f, ox + xl, ox + xr, [(ox, "O"), (ox - F, "F1"), (ox + F, "F2"), (ox - 2 * F, "2F1"), (ox + 2 * F, "2F2")], oy)
    if u is None:
        if fl > 0:
            t = 0.25
            seg(P(xl, -t * xl), P(0, 0)); seg(P(0, 0), P(xr, -t * xr))
            # ray through F1 (going down-right with slope -t) comes out parallel to the axis
            p0 = P(xl, -t * (xl + F))
            seg(p0, P(0, -t * F)); seg(P(0, -t * F), P(xr, -t * F))
            I = P(F, -t * F)
            assert abs(meet_lines(P(0, -t * F), (1, 0), P(0, 0), norm((1, -t)))[0] - F) < 1e-6
            f.dot(g(I), color=IMG)
        else:
            for y in (16, 34):
                seg(P(xl, y), P(0, y)); d = norm((0 - fl, y)); seg(P(0, y), clip(P(0, y), d, xmax=xr - 10, ymax=72))
                f.seg(g(P(0, y)), g(P(fl, 0)), color=RAY, w=1.4, dash="5,4")
            f.dot(g(P(fl, 0)), color=IMG)
    else:
        res = lens_image(fl, u, h)
        obj_arrow(f, ox + u, h, oy=oy)
        seg(P(u, h), P(0, h)); seg(P(u, h), P(0, 0))
        da = norm((fl, -h)) if fl > 0 else norm((-fl, h))
        if res is None:
            seg(P(0, h), clip(P(0, h), da, xmax=xr, ymax=72)); seg(P(0, 0), clip(P(0, 0), norm((-u, -h)), xmax=xr, ymax=72))
        else:
            v, m = res; I = P(v, m * h)
            if v > 0:
                xe = min(xr, v + 25)
                seg(P(0, h), to_x(P(0, h), da, xe)); seg(P(0, 0), to_x(P(0, 0), norm((-u, -h)), xe))
            else:
                seg(P(0, h), clip(P(0, h), da, xmax=xr - 10, ymax=72)); seg(P(0, 0), clip(P(0, 0), norm((-u, -h)), xmax=xr - 10, ymax=72))
                f.seg(g(P(0, h)), g(I), color=RAY, w=1.4, dash="5,4")
                f.seg(g(P(0, 0)), g(I), color=RAY, w=1.4, dash="5,4")
            obj_arrow(f, ox + v, m * h, color=IMG, dash=None if v > 0 else "5,3", oy=oy)
    yb = -max(A, 60) - 20
    f.label(g(P((xl + xr) / 2, yb)), title, size=11, bold=True)
    if note: f.label(g(P((xl + xr) / 2, yb - 16)), note, size=10)
    return g


def place_mirror(f, ox, oy, fl, A=48):
    sub = Fig("m"); draw_mirror(sub, fl, A)
    for it in sub.items:
        if it[0] == "line":
            _, p, q, c, w, dash = it; f.seg(add(p, (ox, oy)), add(q, (ox, oy)), color=c, w=w, dash=dash)


def place_lens(f, ox, oy, fl, A=50):
    sub = Fig("l"); draw_lens(sub, fl, A)
    for it in sub.items:
        if it[0] == "fillpoly":
            _, ps, fill, c = it; f.poly([add(p, (ox, oy)) for p in ps], fill=fill, color=c)


# ---------------------------------------------------------------- 9.2 spherical mirrors

@fig
def mirror_terms():
    """(a) Concave mirror: pole P, centre of curvature C in front, principal focus F half-way, radius R = PC, aperture
    MN; parallel rays meet at F. (b) Convex mirror: C and F behind it; parallel rays spread out as if from F."""
    f = Fig("mirror_terms")
    for ox, fl, t in ((0, -80, "(a) concave mirror"), (380, 80, "(b) convex mirror")):
        f.seg(P(ox - 220 if fl < 0 else ox - 160, 0), P(ox + 60 if fl < 0 else ox + 200, 0), color=NORM, w=1.2)
        for y in (-48, -24, 24, 48):
            x = mirror_x(fl, y)
            arrow_on(f, P(ox - 160, y), P(ox + x, y))
            if fl < 0:
                arrow_on(f, P(ox + x, y), add(to_x(P(x, y), norm((fl - x, -y)), fl - 45), (ox, 0)))
            else:
                d = norm((x - fl, y)); arrow_on(f, P(ox + x, y), add(P(ox + x, y), mul(d, 70)))
                f.seg(P(ox + x, y), P(ox + fl, 0), color=RAY, w=1.2, dash="5,4")
        place_mirror(f, ox, 0, fl, A=64)
        for x, lab in ((0, "P"), (fl, "F"), (2 * fl, "C")):
            f.dot(P(ox + x, 0)); f.label(P(ox + x + (8 if x == 0 else 0), -16), lab, size=13, bold=True)
        yR = 112
        f.seg(P(ox, yR), P(ox + 2 * fl, yR), color=PURPLE, w=1.4)
        f.label(P(ox + fl, yR + 12), "R = PC = 2f", size=11, color=PURPLE, bold=True)
        f.seg(P(ox, 92), P(ox + fl, 92), color=GREEN, w=1.4); f.label(P(ox + fl / 2, 100), "f = PF", size=10, color=GREEN, bold=True)
        xm = mirror_x(fl, 64)
        f.label(P(ox + xm + 6, 70), "M", size=12, bold=True, anchor="start"); f.label(P(ox + xm + 6, -76), "N", size=12, bold=True, anchor="start")
        f.label(P(ox - 40 if fl < 0 else ox + 40, -100), t, size=12, bold=True)
    f.label(P(-120, -122), "MN = aperture; the line through P and C is the principal axis", size=10, color=GREY)
    f.label(P(420, -122), "the shaded back does not reflect", size=10, color=GREY)
    return f


@fig
def mirror_rules():
    """The four easy rays for mirrors, for a concave (left) and a convex (right) mirror. Each reflected ray is checked
    against the law of reflection at the pole, and the rules (through F, parallel, back along itself) are built
    from the focus F = R/2 and centre C."""
    f = Fig("mirror_rules")
    fl = 60
    rows = ["(i) parallel to the axis", "(ii) through F (or aimed at F)", "(iii) through C (or aimed at C)", "(iv) to the pole P"]
    res = [("goes through F", "seems to come from F"), ("comes out parallel", "comes out parallel"),
           ("comes straight back", "comes straight back"), ("equal angles to the axis", "equal angles to the axis")]
    for r, t in enumerate(rows):
        oy = -210 * r
        for ox, F in ((0, -fl), (380, fl)):
            g = lambda p: add(p, (ox, oy))
            f.seg(g(P(-160, 0)), g(P(150, 0)), color=NORM, w=1.2)
            place_mirror(f, ox, oy, F, A=60)
            for x, lab in ((0, "P"), (F, "F"), (2 * F, "C")):
                f.label(g(P(x + (9 if x == 0 else 0), -14)), lab, size=11, bold=True)
            y = 30; x = mirror_x(F, y); hit = P(x, y)
            if r == 0:
                arrow_on(f, g(P(-150, y)), g(hit))
                d = norm((F - x, -y)) if F < 0 else norm((x - F, y))
                arrow_on(f, g(hit), g(clip(hit, d)))
                if F > 0: f.seg(g(hit), g(P(F, 0)), color=RAY, w=1.4, dash="5,4")
            elif r == 1:
                d_in = norm((x - F, y - 0))           # along the line from F to the hit point
                start = clip(hit, (-d_in[0], -d_in[1])) if F < 0 else clip(hit, d_in)
                arrow_on(f, g(start), g(hit))
                if F > 0: f.seg(g(hit), g(P(F, 0)), color=RAY, w=1.4, dash="5,4")
                arrow_on(f, g(hit), g(P(-150, y)))
            elif r == 2:
                C = P(2 * F, 0)
                d = norm((x - C[0], y - C[1]))
                start = clip(hit, (-d[0], -d[1])) if F < 0 else clip(hit, d)
                arrow_on(f, g(start), g(hit), at=0.35)
                f.seg(g(start), g(hit), color=RAY, w=2)
                m2 = add(hit, mul((start[0] - hit[0], start[1] - hit[1]), 0.65)); dd = dirto(hit, start)
                for s_ in (1, -1): f.seg(g(along(m2, dd + 180 + 25 * s_, 7)), g(m2), color=RAY, w=2)
                if F > 0: f.seg(g(hit), g(C), color=RAY, w=1.4, dash="5,4")
            else:
                a = P(-150, 50); b = P(-150, -50)
                arrow_on(f, g(a), g(P(0, 0))); arrow_on(f, g(P(0, 0)), g(b))
                assert abs(dirto(P(0, 0), a) - (360 - dirto(P(0, 0), b))) < 1e-9
            f.label(g(P(-10, -82)), res[r][0 if F < 0 else 1], size=10, color=GREY)
        f.label(P(190, oy + 92), t, size=12, bold=True)
    f.label(P(0, 120), "concave", size=12, bold=True, color=BLUE); f.label(P(380, 120), "convex", size=12, bold=True, color=BLUE)
    return f


@fig
def concave_images():
    """Images by a concave mirror (f = 50 units) for six object positions, built from a parallel ray and a ray to P."""
    f = Fig("concave_images")
    F = -50
    cases = [(None, 0, "object far away (at infinity)", "image at F: tiny dot, real, inverted"),
             (-150, 22, "object beyond C", "image between F and C: smaller, real, inverted"),
             (-100, 22, "object at C", "image at C: same size, real, inverted"),
             (-75, 22, "object between C and F", "image beyond C: bigger, real, inverted"),
             (-50, 22, "object at F", "reflected rays parallel: image at infinity"),
             (-25, 22, "object between P and F", "image behind the mirror: bigger, virtual, erect")]
    for k, (u, h, t, n) in enumerate(cases):
        ox, oy = 300 * (k % 2), -200 * (k // 2)
        mirror_panel(f, ox, oy, F, u, h, t, note=n)
        place_mirror(f, ox, oy, F, A=48)
        if u is not None and u != F:
            v, m = mirror_image(F, u, h)
            expect = {-150: (-75, -0.5), -100: (-100, -1), -75: (-150, -2), -25: (50, 2)}[u]
            assert abs(v - expect[0]) < 1e-6 and abs(m - expect[1]) < 1e-6
    return f


@fig
def convex_images():
    """Images by a convex mirror: object far away (image at F behind, a point) and object at a finite distance (image
    between P and F behind the mirror: smaller, virtual, erect)."""
    f = Fig("convex_images")
    F = 50
    mirror_panel(f, 0, 0, F, None, 0, "object far away", xl=-170, xr=150, note="image at F behind the mirror: a point, virtual")
    place_mirror(f, 0, 0, F)
    v, m = mirror_image(F, -100, 30)
    assert 0 < v < F and 0 < m < 1
    mirror_panel(f, 360, 0, F, -100, 30, "object at a finite distance", xl=-170, xr=150, note="image between P and F, behind: smaller, virtual, erect")
    place_mirror(f, 360, 0, F)
    return f


@fig
def sign_convention():
    """New Cartesian sign convention: pole at the origin, light from the left, distances to the right +, to the left -,
    heights above the axis +, below -."""
    f = Fig("sign_convention")
    f.seg(P(-240, 0), P(160, 0), color=INK, w=1.6); f.seg(P(0, -110), P(0, 110), color=INK, w=1.6)
    place_mirror(f, 0, 0, -120, A=90)
    arrow(f, P(20, 20), P(140, 20), color=GREEN); f.label(P(80, 32), "distances +", size=11, color=GREEN, bold=True)
    arrow(f, P(-20, 20), P(-140, 20), color=RED); f.label(P(-80, 32), "distances −", size=11, color=RED, bold=True)
    arrow(f, P(30, 10), P(30, 96), color=GREEN); f.label(P(38, 80), "heights up +", size=11, color=GREEN, bold=True, anchor="start")
    arrow(f, P(30, -10), P(30, -96), color=RED); f.label(P(38, -80), "heights down −", size=11, color=RED, bold=True, anchor="start")
    obj_arrow(f, -180, 50); f.label(P(-180, 64), "object (always on the left)", size=11)
    arrow_on(f, P(-230, -40), P(-120, -40)); f.label(P(-175, -56), "light travels left → right", size=11, color=RAY)
    f.label(P(-8, -14), "P (origin)", size=11, bold=True, anchor="end")
    f.label(P(-60, -100), "X′", size=12, bold=True); f.label(P(150, -14), "X", size=12, bold=True)
    return f


@fig
def field_of_view():
    """What a driver can see in a plane mirror and in a convex mirror of the same width: the convex mirror's edges tilt
    outwards, so it reflects a much wider fan of the road behind."""
    f = Fig("field_of_view")
    E = P(-150, 0); W = 40
    fans = {}
    for ox, kind in ((0, "plane"), (330, "convex")):
        R = 200
        if kind == "plane":
            pts = [P(0, y) for y in (-W, W)]; nrm = lambda p: (-1, 0)
            f.seg(P(ox, -W), P(ox, W), color=INK, w=3)
            for k in range(9): f.seg(P(ox, -W + 10 * k), P(ox + 8, -W + 10 * k - 6), color=INK, w=1)
        else:
            C = P(R, 0)
            pts = [P(R - math.sqrt(R * R - y * y), y) for y in (-W, W)]
            nrm = lambda p: norm((p[0] - C[0], p[1] - C[1]))
            arc = [P(R - math.sqrt(R * R - y * y), y) for y in [-W + 2 * W * k / 30 for k in range(31)]]
            for p, q in zip(arc, arc[1:]): f.seg(add(p, (ox, 0)), add(q, (ox, 0)), color=INK, w=3)
            for k in range(0, 31, 4): f.seg(add(arc[k], (ox, 0)), add(arc[k], (ox + 8, -6)), color=INK, w=1)
        angs = []
        for p in pts:
            d = norm((p[0] - E[0], p[1] - E[1])); r = reflect(d, nrm(p))
            far = add(p, mul(r, 150))
            f.seg(add(E, (ox, 0)), add(p, (ox, 0)), color=GREY, w=1.2, dash="4,3")
            arrow_on(f, add(far, (ox, 0)), add(p, (ox, 0)), color=RAY)
            angs.append(math.degrees(math.atan2(r[1], -r[0])))
        fans[kind] = abs(angs[1] - angs[0])
        sweep = [add(add(pts[0], mul(norm(reflect(norm((pts[0][0] - E[0], pts[0][1] - E[1])), nrm(pts[0]))), 150)), (ox, 0)),
                 add(add(pts[1], mul(norm(reflect(norm((pts[1][0] - E[0], pts[1][1] - E[1])), nrm(pts[1]))), 150)), (ox, 0))]
        f.seg(sweep[0], sweep[1], color=ORANGE, w=4)
        blob(f, add(E, (ox, 0)), 9, 6, "#ffffff", color=INK); f.dot(add(E, (ox + 3, 0)), color=INK)
        f.label(add(E, (ox, -18)), "eye", size=10)
        f.label(P(ox - 100, -150), f"{kind} mirror: sees a fan of about {fans[kind]:.0f}°", size=11, bold=True)
    assert fans["convex"] > 1.5 * fans["plane"]
    f.label(P(160, -180), "orange = the part of the road behind that the driver can see", size=11, color=ORANGE, bold=True)
    return f


# ---------------------------------------------------------------- 9.3 refraction

def snell(i_deg, n1, n2):
    s = n1 * math.sin(math.radians(i_deg)) / n2
    return math.degrees(math.asin(s))


@fig
def refraction_bend():
    """(a) Air into glass: the ray slows down and bends towards the normal. (b) Glass into air: it speeds up and bends
    away from the normal. (c) Along the normal: no bending. Angles from Snell's law with n = 1.5."""
    f = Fig("refraction_bend")
    n = 1.5; i = 45
    for k, (n1, n2, top, bot, t) in enumerate(((1.0, n, "air", "glass", "(a) air → glass: towards the normal"),
                                                (n, 1.0, "glass", "air", "(b) glass → air: away from the normal"),
                                                (1.0, n, "air", "glass", "(c) along the normal: straight on"))):
        ox = 270 * k
        f.poly([P(ox - 110, 0), P(ox + 110, 0), P(ox + 110, -110), P(ox - 110, -110)], fill=GLASSF if bot == "glass" else "#ffffff", color=GREY)
        if top == "glass": f.poly([P(ox - 110, 0), P(ox + 110, 0), P(ox + 110, 110), P(ox - 110, 110)], fill=GLASSF, color=GREY)
        f.seg(P(ox, 110), P(ox, -110), color=NORM, w=1.2, dash="5,4")
        ii = (i, 30, 0)[k]
        r = snell(ii, n1, n2)
        a = along(P(ox, 0), 90 + ii, 120); b = along(P(ox, 0), 270 + r, 120)
        arrow_on(f, a, P(ox, 0)); arrow_on(f, P(ox, 0), b)
        if k < 2:
            f.carc(P(ox, 0), 34, 90, 90 + ii, color=BLUE, w=1.6); f.label(along(P(ox, 0), 90 + ii / 2, 48), f"i = {ii}°", size=10, color=BLUE, bold=True)
            f.carc(P(ox, 0), 34, 270, 270 + r, color=GREEN, w=1.6); f.label(along(P(ox, 0), 270 + r / 2, 50), f"r ≈ {r:.0f}°", size=10, color=GREEN, bold=True)
            assert (r < ii) == (n2 > n1)
        f.label(P(ox + 80, 90), top, size=11, bold=True); f.label(P(ox + 80, -96), bot, size=11, bold=True)
        f.label(P(ox, -132), t, size=11, bold=True)
    f.label(P(270, 132), "dashed line = the normal (perpendicular to the surface)", size=10, color=GREY)
    return f


@fig
def glass_slab():
    """A ray through a rectangular glass slab ABCD (n = 1.5): it bends towards the normal at O (air to glass) and
    away from the normal at O' (glass to air), so the emergent ray O'H is parallel to the incident ray EO, but shifted
    sideways."""
    f = Fig("glass_slab")
    n, i, T, W = 1.5, 40, 120, 300
    f.poly([P(-W / 2, 0), P(W / 2, 0), P(W / 2, -T), P(-W / 2, -T)], fill=GLASSF, color="#0277bd")
    O = P(-50, 0)
    r = snell(i, 1, n)
    O2 = add(O, (T * math.tan(math.radians(r)), -T))
    e = snell(r, n, 1)
    assert abs(e - i) < 1e-9
    din = norm((math.sin(math.radians(i)), -math.cos(math.radians(i))))
    E = add(O, mul(din, -150)); Fp = add(O, mul(din, -80))
    H = add(O2, mul(din, 150)); G = add(O2, mul(din, 80))
    arrow_on(f, E, O); arrow_on(f, O, O2); arrow_on(f, O2, H)
    Pp = add(O, mul(din, 160)); f.seg(O, Pp, color=RAY, w=1.4, dash="5,4")
    for p, lab in ((E, "E"), (Fp, "F"), (G, "G"), (H, "H")):
        f.dot(p, color=INK); f.label(add(p, (-12, 4)), lab, size=12, bold=True)
    f.label(add(O, (-12, 10)), "O", size=12, bold=True); f.label(add(O2, (12, -14)), "O′", size=12, bold=True)
    f.label(add(Pp, (8, -4)), "P", size=12, bold=True, anchor="start")
    for p, a, b in ((O, "N", "N′"), (O2, "M", "M′")):
        f.seg(add(p, (0, 70)), add(p, (0, -70)), color=NORM, w=1.2, dash="5,4")
        f.label(add(p, (8, 64)), a, size=11, anchor="start"); f.label(add(p, (8, -66)), b, size=11, anchor="start")
    f.carc(O, 30, 90, 90 + i, color=BLUE, w=1.6); f.label(along(O, 90 + i / 2, 44), "i", size=12, color=BLUE, bold=True)
    f.carc(O, 30, 270, 270 + r, color=GREEN, w=1.6); f.label(along(O, 270 + r / 2, 44), "r", size=12, color=GREEN, bold=True)
    f.carc(O2, 30, 270, 270 + e, color=BLUE, w=1.6); f.label(along(O2, 270 + e / 2, 44), "e", size=12, color=BLUE, bold=True)
    for p, lab in ((P(-W / 2, 0), "A"), (P(W / 2, 0), "B"), (P(W / 2, -T), "C"), (P(-W / 2, -T), "D")):
        f.label(add(p, (-10 if p[0] < 0 else 10, 10 if p[1] == 0 else -14)), lab, size=12, bold=True)
    shift = abs((O2[0] - O[0]) * din[1] - (O2[1] - O[1]) * din[0])
    assert shift > 5
    f.label(P(0, -T - 150), f"i = {i}°, r ≈ {r:.0f}°, e = {e:.0f}°: the emergent ray is parallel to the incident ray, shifted sideways", size=11, bold=True)
    return f


@fig
def coin_in_water():
    """(a) Apparent depth: rays from a coin under water bend away from the normal as they leave; traced back, they seem
    to come from a point higher up, so the coin looks raised. (b) A coin hidden behind a bowl's rim comes into view
    when water is poured in, because the ray from it bends over the rim to the eye."""
    f = Fig("coin_in_water")
    n = 1.33; D = 100
    f.poly([P(-150, 0), P(150, 0), P(150, -D - 12), P(-150, -D - 12)], fill=WATER, color=BLUE)
    coin = P(0, -D)
    pts = []
    for a in (10, 22):
        s = P(D * math.tan(math.radians(a)), 0)
        e = snell(a, n, 1)
        arrow_on(f, coin, s)
        d = (math.sin(math.radians(e)), math.cos(math.radians(e)))
        arrow_on(f, s, add(s, mul(d, 110)))
        pts.append((s, d))
    A = meet_lines(pts[0][0], pts[0][1], pts[1][0], pts[1][1])
    assert -D < A[1] < 0, A
    for s_, d_ in pts: f.seg(s_, A, color=RAY, w=1.2, dash="5,4")
    f.poly(ellipse(coin, 14, 4), fill="#ffca28", color="#f57f17")
    f.poly(ellipse(A, 14, 4), fill="#fff8e1", color="#f9a825")
    blob(f, P(60, 120), 10, 6, "#ffffff", color=INK); f.label(P(80, 120), "eye", size=10, anchor="start")
    pointer(f, add(coin, (-14, 0)), "real coin", "L", 0, 60, size=11)
    pointer(f, add(A, (-14, 0)), "where it seems to be: raised", "L", 0, 60, size=11)
    f.label(P(0, -D - 34), "(a) the coin looks nearer the surface than it is", size=11, bold=True)
    ox = 420
    Eye = P(ox - 150, 80); rim = P(ox, 0); Cn = P(ox + 80, -60)
    for xx in ((ox, ox + 200),):
        f.poly([P(ox, 0), P(ox, -60), P(ox + 200, -60), P(ox + 200, 0)], fill=WATER, color=GREY)
    f.poly(ellipse(Cn, 14, 4), fill="#ffca28", color="#f57f17")
    d0 = norm((rim[0] - Eye[0], rim[1] - Eye[1]))
    hit = add(rim, mul(d0, (-60 - rim[1]) / d0[1]))
    assert hit[0] > Cn[0], "without water, the eye's line over the rim lands beyond the coin: coin hidden"
    f.seg(Eye, hit, color=GREY, w=1.4, dash="5,4")
    lo, hi = ox + 0.01, Cn[0] - 0.01
    def err(xs):
        ia = math.atan2(xs - Eye[0], Eye[1]); rw = math.atan2(Cn[0] - xs, -Cn[1])
        return math.sin(ia) - n * math.sin(rw)
    for _ in range(80):
        mid = (lo + hi) / 2
        if err(lo) * err(mid) <= 0: hi = mid
        else: lo = mid
    S = P((lo + hi) / 2, 0)
    assert S[0] > rim[0] and abs(err(S[0])) < 1e-6
    arrow_on(f, Cn, S); arrow_on(f, S, Eye)
    blob(f, Eye, 10, 6, "#ffffff", color=INK); f.label(add(Eye, (0, 16)), "eye", size=10)
    f.label(P(ox + 100, -80), "(b) water poured in: the coin comes into view", size=11, bold=True)
    f.label(P(ox + 100, -96), "(dashed: without water, the rim blocks the view)", size=10, color=GREY)
    return f


INDEX = [("air", 1.0003), ("ice", 1.31), ("water", 1.33), ("alcohol", 1.36), ("kerosene", 1.44), ("fused quartz", 1.46),
         ("turpentine oil", 1.47), ("benzene", 1.50), ("crown glass", 1.52), ("Canada balsam", 1.53), ("rock salt", 1.54),
         ("carbon disulphide", 1.63), ("dense flint glass", 1.65), ("ruby", 1.71), ("sapphire", 1.77), ("diamond", 2.42)]


@fig
def refractive_index():
    """Absolute refractive index of some materials, as bars. Bigger n = optically denser = light slower in it."""
    f = Fig("refractive_index")
    assert all(a[1] < b[1] for a, b in zip(INDEX, INDEX[1:]))
    K = 300
    for k, (name, n) in enumerate(INDEX):
        y = -22 * k
        f.poly([P(0, y - 8), P(K * (n - 1) + 4, y - 8), P(K * (n - 1) + 4, y + 8), P(0, y + 8)], fill="#90caf9" if name != "diamond" else "#ce93d8", color=BLUE)
        f.label(P(-8, y), name, size=11, anchor="end")
        f.label(P(K * (n - 1) + 12, y), f"{n:.2f}" if name != "air" else "1.0003", size=11, anchor="start", bold=True)
        speed = 3e8 / n
        f.label(P(560, y), f"{speed / 1e8:.2f} × 10⁸ m/s", size=10, anchor="end", color=GREY)
    f.label(P(200, 30), "refractive index n (bar length shows n − 1)", size=12, bold=True)
    f.label(P(560, 30), "speed of light = c ÷ n", size=11, anchor="end", color=GREY)
    return f


# ---------------------------------------------------------------- lenses

@fig
def lens_terms():
    """(a) A convex lens bends parallel rays to meet at the principal focus F2. (b) A concave lens spreads them so they
    seem to come from F1. O = optical centre; C1, C2 = centres of curvature; f = focal length."""
    f = Fig("lens_terms")
    F = 80
    for ox, fl, t in ((0, F, "(a) convex (converging) lens"), (420, -F, "(b) concave (diverging) lens")):
        f.seg(P(ox - 190, 0), P(ox + 190, 0), color=NORM, w=1.2)
        for y in (-40, -20, 20, 40):
            arrow_on(f, P(ox - 170, y), P(ox, y))
            d = norm((fl, -y)) if fl > 0 else norm((-fl, y))
            arrow_on(f, P(ox, y), add(P(ox, y), mul(d, 150 if fl > 0 else 110)))
            if fl < 0: f.seg(P(ox, y), P(ox + fl, 0), color=RAY, w=1.2, dash="5,4")
        place_lens(f, ox, 0, fl, 56)
        for x, lab in ((0, "O"), (-F, "F1"), (F, "F2"), (-2 * F, "C1"), (2 * F, "C2")):
            f.dot(P(ox + x, 0)); f.label(P(ox + x + (10 if x == 0 else 0), -16), lab, size=12, bold=True)
        side = F if fl > 0 else -F
        f.seg(P(ox, 66), P(ox + side, 66), color=GREEN, w=1.4); f.label(P(ox + side / 2, 78), "f", size=12, color=GREEN, bold=True)
        f.label(P(ox, -90), t, size=12, bold=True)
    return f


@fig
def lens_rules():
    """The three easy rays for lenses: (i) parallel to the axis -> through F2 (convex) or as if from F1 (concave);
    (ii) through F1 (or aimed at F2 of a concave lens) -> parallel; (iii) through O -> straight on."""
    f = Fig("lens_rules")
    F = 60
    rows = ["(i) parallel to the axis", "(ii) through F1 (or aimed at F2)", "(iii) through the optical centre O"]
    for r, t in enumerate(rows):
        oy = -160 * r
        for ox, fl in ((0, F), (400, -F)):
            f.seg(P(ox - 170, oy), P(ox + 170, oy), color=NORM, w=1.2)
            place_lens(f, ox, oy, fl, 54)
            for x, lab in ((-F, "F1"), (F, "F2"), (0, "O")):
                f.label(P(ox + x + (10 if x == 0 else 0), oy - 14), lab, size=11, bold=True)
            g = lambda p: add(p, (ox, oy))
            if r == 0:
                y = 34; arrow_on(f, g(P(-160, y)), g(P(0, y)))
                d = norm((fl, -y)) if fl > 0 else norm((-fl, y))
                arrow_on(f, g(P(0, y)), g(clip(P(0, y), d, xmax=160, ymax=70)))
                if fl < 0: f.seg(g(P(0, y)), g(P(fl, 0)), color=RAY, w=1.4, dash="5,4")
            elif r == 1:
                y = 34
                if fl > 0:
                    a = to_x(P(-F, 0), norm((F, y)), -160)
                    arrow_on(f, g(a), g(P(0, y)))
                else:
                    a = clip(P(0, y), norm((-F, y)), xmin=-160, ymax=70)
                    arrow_on(f, g(a), g(P(0, y))); f.seg(g(P(0, y)), g(P(F, 0)), color=RAY, w=1.4, dash="5,4")
                arrow_on(f, g(P(0, y)), g(P(160, y)))
            else:
                arrow_on(f, g(P(-160, 40)), g(P(0, 0))); arrow_on(f, g(P(0, 0)), g(P(160, -40)))
        f.label(P(200, oy + 76), t, size=12, bold=True)
    f.label(P(0, 112), "convex", size=12, bold=True, color=BLUE); f.label(P(400, 112), "concave", size=12, bold=True, color=BLUE)
    return f


@fig
def convex_lens_images():
    """Images by a convex lens (f = 50 units) for six object positions."""
    f = Fig("convex_lens_images")
    F = 50
    cases = [(None, 0, "object far away (at infinity)", "image at F2: tiny dot, real, inverted"),
             (-150, 22, "object beyond 2F1", "image between F2 and 2F2: smaller, real, inverted"),
             (-100, 22, "object at 2F1", "image at 2F2: same size, real, inverted"),
             (-75, 22, "object between F1 and 2F1", "image beyond 2F2: bigger, real, inverted"),
             (-50, 22, "object at F1", "rays come out parallel: image at infinity"),
             (-25, 22, "object between F1 and O", "image on the object's side: bigger, virtual, erect")]
    for k, (u, h, t, n) in enumerate(cases):
        ox, oy = 390 * (k % 2), -200 * (k // 2)
        lens_panel(f, ox, oy, F, u, h, t, note=n)
        place_lens(f, ox, oy, F)
        if u is not None and u != -F:
            v, m = lens_image(F, u, h)
            expect = {-150: (75, -0.5), -100: (100, -1), -75: (150, -2), -25: (-50, 2)}[u]
            assert abs(v - expect[0]) < 1e-6 and abs(m - expect[1]) < 1e-6
    return f


@fig
def concave_lens_images():
    """Images by a concave lens: always virtual, erect and smaller, between F1 and O (at F1 for a far object)."""
    f = Fig("concave_lens_images")
    F = -50
    lens_panel(f, 0, 0, F, None, 0, "object far away", note="image at F1: a point, virtual")
    place_lens(f, 0, 0, F)
    v, m = lens_image(F, -100, 30)
    assert F < v < 0 and 0 < m < 1
    lens_panel(f, 390, 0, F, -100, 30, "object at a finite distance", note="image between F1 and O: smaller, virtual, erect")
    place_lens(f, 390, 0, F)
    return f


@fig
def half_lens():
    """A convex lens with its top half covered still forms the whole image: every point of the object sends rays
    through the uncovered half too, and they still meet at the same image point. The image is just dimmer."""
    f = Fig("half_lens")
    F, u, h = 60, -150, 30
    v, m = lens_image(F, u, h)
    f.seg(P(-180, 0), P(230, 0), color=NORM, w=1.2)
    place_lens(f, 0, 0, F, 60)
    f.poly([P(-6, 2), P(6, 2), P(6, 64), P(-6, 64)], fill="#212121", color="#212121")
    obj_arrow(f, u, h); obj_arrow(f, v, m * h, color=IMG)
    I = P(v, m * h)
    for y in (-8, -28, -48):
        arrow_on(f, P(u, h), P(0, y)); arrow_on(f, P(0, y), I)
    for y in (20, 45):
        f.seg(P(u, h), P(-6, y), color=GREY, w=1.2, dash="4,3")
    pointer(f, P(6, 50), "black paper (top half covered)", "R", 30, 60, size=11)
    f.label(P(v, m * h - 24), "full image, only dimmer", size=11, bold=True, color=IMG)
    f.label(P(u, h + 14), "object", size=11, bold=True, color=OBJ)
    return f


def scaled_case(name, kind, fl_cm, u_cm, h_cm, k, title):
    f = Fig(name)
    fl, u, h = fl_cm * k, u_cm * k, h_cm * k
    if kind == "mirror":
        res = mirror_image(fl, u, h); xr = max(30, res[0] + 40); xl = min(u, 2 * fl, res[0]) - 30
        mirror_panel(f, 0, 0, fl, u, h, title, xl=xl, xr=xr, A=max(50, abs(h) + 10))
        place_mirror(f, 0, 0, fl, A=max(50, abs(h) + 10))
    else:
        res = lens_image(fl, u, h); xl = min(u, -2 * abs(fl), res[0]) - 30; xr = max(2 * abs(fl), res[0]) + 40
        lens_panel(f, 0, 0, fl, u, h, title, xl=xl, xr=xr, A=max(50, abs(h) + 12))
        place_lens(f, 0, 0, fl, A=max(50, abs(h) + 12))
    return f, res


@fig
def ex7_mirror():
    """Exercise 7: concave mirror, f = 15 cm, object 10 cm away (between P and F): virtual, erect, enlarged image."""
    f, (v, m) = scaled_case("ex7_mirror", "mirror", -15, -10, 2, 6, "concave mirror, f = 15 cm, object 10 cm away")
    assert abs(v - 30 * 6) < 1e-6 and abs(m - 3) < 1e-9
    f.label(P(-20, -96), "image 30 cm behind the mirror, 3 times bigger, virtual and erect", size=10)
    return f


@fig
def ex10_lens():
    """Exercise 10: object 5 cm tall, 25 cm from a convex lens of f = 10 cm: image 16.7 cm behind the lens, 3.3 cm,
    real and inverted (drawn at 4 units per cm)."""
    k = 4
    f, (v, m) = scaled_case("ex10_lens", "lens", 10, -25, 5, k, "convex lens, f = 10 cm, object 5 cm tall at 25 cm")
    assert abs(v / k - 50 / 3) < 1e-6 and abs(m * 5 + 10 / 3) < 1e-6
    return f


@fig
def ex11_lens():
    """Exercise 11: concave lens, f = 15 cm, image 10 cm from the lens: object at 30 cm (drawn at 4 units per cm)."""
    k = 4
    f, (v, m) = scaled_case("ex11_lens", "lens", -15, -30, 5, k, "concave lens, f = 15 cm, object at 30 cm")
    assert abs(v / k + 10) < 1e-6 and abs(m - 1 / 3) < 1e-6
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        with open(os.path.join(OUT, f.name + ".svg"), "w") as fh:
            fh.write(f.svg())
    print(f"{len(FIGS)} figures written")
