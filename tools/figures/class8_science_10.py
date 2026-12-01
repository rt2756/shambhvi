"""Figures for class 8 science Ch 10, Light: Mirrors and Lenses. Ray diagrams are computed, not sketched:
`reflect(d, n)` reflects a direction about a surface normal, so every reflected ray obeys i = r (asserted);
parallel rays hitting a concave mirror (a circle arc, centre C) are reflected and asserted to cross the axis near
half the radius (they converge), and on a convex mirror their backward extensions meet behind it (they diverge);
thin lenses send parallel rays through (convex) or away from (concave) a focus. Picture questions (images in
mirrors and lenses, the graph sheet) draw the image at the size `image_scale(kind)` says."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RAY, NORM, GLASS, SILVER, GREY, RED, BLUE = "#e53935", "#757575", "#b3e5fc", "#90a4ae", "#90a4ae", "#e53935", "#1e88e5"

def arrow_on(f, a, b, color=RAY, w=2, at=0.55, head=8):
    f.seg(a, b, color=color, w=w)
    m = add(a, mul((b[0] - a[0], b[1] - a[1]), at)); d = dirto(a, b)
    for s in (1, -1): f.seg(along(m, d + 180 + 25 * s, head), m, color=color, w=w)

def dot2(u, v): return u[0] * v[0] + u[1] * v[1]
def norm(v):
    L = math.hypot(*v); return (v[0] / L, v[1] / L)
def reflect(d, n):
    k = 2 * dot2(d, n); return (d[0] - k * n[0], d[1] - k * n[1])
def ang_between(u, v):
    return math.degrees(math.acos(max(-1, min(1, dot2(norm(u), norm(v))))))

def hatch_line(f, a, b, side=1, n=10, color=INK):
    """A mirror line a-b with short hatch marks on its back (non-reflecting) side."""
    f.seg(a, b, color=INK, w=3)
    d = dirto(a, b)
    for k in range(n + 1):
        p = add(a, mul((b[0] - a[0], b[1] - a[1]), k / n))
        f.seg(p, along(p, d + 90 * side + 45 * side, 9), color=color, w=1)

def mirror_arc(f, C, R, a1, a2, back_out, n=14):
    """Arc of radius R about C from angle a1 to a2; hatch on the outside (back_out=True) or inside."""
    pts = [along(C, a1 + (a2 - a1) * k / 40, R) for k in range(41)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=INK, w=3)
    for k in range(n + 1):
        a = a1 + (a2 - a1) * k / n
        p = along(C, a, R)
        f.seg(p, along(p, a + (20 if back_out else 200), 9) if back_out else along(p, a + 200, 9), color=INK, w=1)

@fig
def mirror_kinds():
    """Concave (curves in, hatch on the bulging back) and convex (bulges out towards you) mirrors, with their symbols."""
    f = Fig("mirror_kinds")
    R = 120
    # concave: reflecting side faces right; centre to the right
    C1 = P(R - 40, 0)
    mirror_arc(f, C1, R, 155, 205, back_out=True)
    f.label(P(-40, -70), "concave: curves in", size=12, bold=True)
    f.label(P(40, 0), "light comes from this side", anchor="start", size=10, color=GREY)
    # convex: bulges towards the right; centre to the left
    ox = 330
    C2 = P(ox - R, 0)
    pts = [along(C2, -25 + 50 * k / 40, R) for k in range(41)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=INK, w=3)
    for k in range(15):
        a = -25 + 50 * k / 14; p = along(C2, a, R)
        f.seg(p, along(p, a + 160, 9), color=INK, w=1)
    f.label(P(ox, -70), "convex: bulges out", size=12, bold=True)
    f.label(P(ox + 20, 0), "light comes from this side", anchor="start", size=10, color=GREY)
    return f

@fig
def law_of_reflection():
    """A ray hits a plane mirror at O; the normal at O; angle i = angle r = 40 degrees."""
    f = Fig("law_of_reflection")
    O = P(0, 0)
    hatch_line(f, P(-160, 0), P(160, 0), side=-1, n=16)
    f.seg(O, P(0, 150), color=NORM, w=1.4, dash="6,4")
    f.label(P(0, 162), "normal", size=11, color=NORM)
    i = 40
    A = along(O, 90 + i, 150)
    d_in = norm((O[0] - A[0], O[1] - A[1]))
    d_out = reflect(d_in, (0, 1))
    B = add(O, mul(d_out, 150))
    arrow_on(f, A, O); arrow_on(f, O, B)
    r = ang_between(d_out, (0, 1))
    assert abs(r - i) < 1e-9
    f.angle(O, 90, 90 + i, "i", expect=i, r=40, color=BLUE)
    f.angle(O, 90 - r, 90, "r", expect=r, r=40, color=BLUE)
    f.label(along(A, 90 + i, 0), "", size=1)
    f.label(P(A[0] - 6, A[1] + 12), "incident ray", anchor="middle", size=11)
    f.label(P(B[0] + 6, B[1] + 12), "reflected ray", anchor="middle", size=11)
    f.label(P(0, -24), "O: point of incidence", size=11)
    return f

def concave_rays(R=220, heights=(-60, -40, -20, 0, 20, 40, 60)):
    """Rays travelling left hit a concave mirror (centre at origin, mirror on the left); return segments and crossings."""
    C = P(0, 0); out = []
    for y in heights:
        x = -math.sqrt(R * R - y * y); Pt = P(x, y)
        n = norm((C[0] - x, C[1] - y))
        d = reflect((-1, 0), n)
        assert abs(ang_between((1, 0), n) - ang_between(d, n)) < 1e-9   # i = r
        out.append((Pt, d))
    return out

@fig
def parallel_mirrors():
    """Parallel rays on (a) a plane mirror: stay parallel; (b) a concave mirror: converge to a point; (c) a convex mirror: spread out."""
    f = Fig("parallel_mirrors")
    hs = (-45, -22, 0, 22, 45)
    # (a) plane mirror tilted: rays come in at 30 deg below horizontal and leave parallel
    ox = 0
    hatch_line(f, P(ox - 40, -80), P(ox - 40, 80), side=1, n=12)
    for y in hs:
        a = P(ox + 120, y + 60); o = P(ox - 40, y)
        d = norm((o[0] - a[0], o[1] - a[1])); dout = reflect(d, (1, 0))
        arrow_on(f, a, o); arrow_on(f, o, add(o, mul(dout, 160)))
    f.label(P(ox + 40, -110), "(a) plane: stay parallel", size=12, bold=True)
    # (b) concave
    ox = 320; R = 220
    C = P(ox + R - 30, 0)
    pts = [along(C, 180 + t, R) for t in range(-16, 17)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=INK, w=3)
    for t in range(-16, 17, 4):
        p = along(C, 180 + t, R); f.seg(p, along(p, 180 + t + 20, 9), color=INK, w=1)
    xs = []
    for y in hs:
        x = C[0] - math.sqrt(R * R - y * y); Pt = P(x, y)
        n = norm((C[0] - x, C[1] - y)); d = reflect((-1, 0), n)
        arrow_on(f, P(x + 200, y), Pt)
        end = add(Pt, mul(d, 150)); f.seg(Pt, end, color=RAY, w=2)
        if y: xs.append(Pt[0] - y * d[0] / d[1])
    F = (min(xs) + max(xs)) / 2
    assert max(xs) - min(xs) < 6 and abs((F - (C[0] - R)) - R / 2) < 6
    f.dot(P(F, 0), color=BLUE); f.label(P(F, -14), "rays meet", size=10, color=BLUE)
    f.label(P(ox + 60, -110), "(b) concave: converge", size=12, bold=True)
    # (c) convex
    ox = 650
    C = P(ox - R + 30, 0)
    pts = [along(C, t, R) for t in range(-16, 17)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=INK, w=3)
    for t in range(-16, 17, 4):
        p = along(C, t, R); f.seg(p, along(p, t + 160, 9), color=INK, w=1)
    back = []
    for y in hs:
        x = C[0] + math.sqrt(R * R - y * y); Pt = P(x, y)
        n = norm((x - C[0], y - C[1])); d = reflect((-1, 0), n)
        arrow_on(f, P(x + 170, y), Pt)
        f.seg(Pt, add(Pt, mul(d, 140)), color=RAY, w=2)
        if y:
            f.seg(Pt, add(Pt, mul(d, -60)), color=GREY, w=1.2, dash="4,3")
            back.append(Pt[0] - y * d[0] / d[1])
        if y:
            assert abs(d[1]) > 0 and (d[1] > 0) == (y > 0)   # spreading away from the axis
    f.label(P(ox + 60, -110), "(c) convex: spread out", size=12, bold=True)
    return f

@fig
def lens_kinds():
    """A convex lens (thicker in the middle) and a concave lens (thicker at the edges), with their symbols."""
    f = Fig("lens_kinds")
    # convex
    L = [P(12 * math.cos(math.radians(t)) * 1, 70 * math.sin(math.radians(t))) for t in range(-90, 91, 10)]
    R_ = [P(-p[0], p[1]) for p in reversed(L)]
    f.poly(L + R_, fill=GLASS)
    f.label(P(0, -90), "convex lens: thick middle", size=12, bold=True)
    # concave
    ox = 220
    pts = [P(ox + 4 + 10 * (1 - math.cos(math.radians(t))), 70 * math.sin(math.radians(t))) for t in range(-90, 91, 10)]
    left = [P(2 * ox - p[0], p[1]) for p in reversed(pts)]
    f.poly(pts + left, fill=GLASS)
    f.label(P(ox, -90), "concave lens: thick edges", size=12, bold=True)
    return f

@fig
def parallel_lenses():
    """Parallel rays through (a) a flat glass plate: unchanged; (b) a convex lens: converge at a focus; (c) a concave lens: spread out."""
    f = Fig("parallel_lenses")
    hs = (-40, -20, 0, 20, 40); fl = 110
    for i, kind in enumerate(["plate", "convex", "concave"]):
        ox = i * 300
        if kind == "plate":
            f.poly([P(ox - 5, -60), P(ox + 5, -60), P(ox + 5, 60), P(ox - 5, 60)], fill=GLASS)
        elif kind == "convex":
            L = [P(ox + 12 * math.cos(math.radians(t)), 60 * math.sin(math.radians(t))) for t in range(-90, 91, 10)]
            f.poly(L + [P(2 * ox - p[0], p[1]) for p in reversed(L)], fill=GLASS)
        else:
            pts = [P(ox + 3 + 9 * (1 - math.cos(math.radians(t))), 60 * math.sin(math.radians(t))) for t in range(-90, 91, 10)]
            f.poly(pts + [P(2 * ox - p[0], p[1]) for p in reversed(pts)], fill=GLASS)
        for y in hs:
            a = P(ox - 110, y); o = P(ox, y)
            arrow_on(f, a, o)
            if kind == "plate": d = (1, 0)
            elif kind == "convex": d = norm((fl, -y))
            else: d = norm((fl, y))
            f.seg(o, add(o, mul(d, 150)), color=RAY, w=2)
            if kind == "convex":
                end = add(o, mul(d, fl / d[0])); assert abs(end[1]) < 1e-9
            if kind == "concave" and y:
                f.seg(o, add(o, mul(d, -fl / d[0])), color=GREY, w=1.2, dash="4,3")
        if kind == "convex": f.dot(P(ox + fl, 0), color=BLUE); f.label(P(ox + fl, -14), "focus", size=10, color=BLUE)
        f.label(P(ox + 20, -86), {"plate": "(a) glass plate: straight through", "convex": "(b) convex: converge", "concave": "(c) concave: spread out"}[kind], size=12, bold=True)
    return f

@fig
def burning_spot():
    """Sunlight converged by a concave mirror (left) and by a convex lens (right) onto a small bright spot on paper."""
    f = Fig("burning_spot")
    R = 240; C = P(R - 20, 0)
    pts = [along(C, 180 + t, R) for t in range(-14, 15)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=INK, w=3)
    xs = []
    for y in (-40, -20, 20, 40):
        x = C[0] - math.sqrt(R * R - y * y); Pt = P(x, y)
        n = norm((C[0] - x, C[1] - y)); d = reflect((-1, 0), n)
        arrow_on(f, P(x + 190, y), Pt)
        t = -y / d[1]; hit = add(Pt, mul(d, t)); f.seg(Pt, hit, color=RAY, w=2); xs.append(hit[0])
    Fx = sum(xs) / 4
    f.seg(P(Fx, -30), P(Fx, 30), color="#795548", w=3); f.dot(P(Fx, 0), color="#ff6f00")
    f.label(P(Fx + 6, 44), "paper: bright hot spot", size=10)
    f.label(P(70, -70), "concave mirror", size=12, bold=True)
    ox = 420
    L = [P(ox + 12 * math.cos(math.radians(t)), 55 * math.sin(math.radians(t))) for t in range(-90, 91, 10)]
    f.poly(L + [P(2 * ox - p[0], p[1]) for p in reversed(L)], fill=GLASS)
    for y in (-40, -20, 20, 40):
        arrow_on(f, P(ox - 90, y), P(ox, y)); f.seg(P(ox, y), P(ox + 120, 0), color=RAY, w=2)
    f.seg(P(ox + 120, -30), P(ox + 120, 30), color="#795548", w=3); f.dot(P(ox + 120, 0), color="#ff6f00")
    f.label(P(ox + 40, -70), "convex lens", size=12, bold=True)
    return f

def image_scale(kind, near=True):
    """How big the image looks compared with the object, for an object close to the mirror or lens."""
    return {"plane": 1.0, "glass": 1.0, "concave mirror": 1.7, "convex lens": 1.7, "convex mirror": 0.55, "concave lens": 0.55}[kind]

def cap(f, base, s, color="#1e3a8a"):
    w, h = 22 * s, 46 * s
    f.poly([P(base[0] - w / 2, base[1]), P(base[0] + w / 2, base[1]), P(base[0] + w / 2, base[1] + h), P(base[0] - w / 2, base[1] + h)], fill=color)
    f.poly([P(base[0] - w / 4, base[1] + h), P(base[0] + w / 4, base[1] + h), P(base[0] + w / 4, base[1] + h + 8 * s), P(base[0] - w / 4, base[1] + h + 8 * s)], fill=color)

@fig
def q3_caps():
    """Q3: a pen cap in front of three mirrors; the image in (i) is small, in (ii) big, in (iii) the same size."""
    f = Fig("q3_caps")
    order = ["convex mirror", "concave mirror", "plane"]
    for i, kind in enumerate(order):
        ox = i * 180
        f.circle(P(ox - 15, 60), 58, color=GREY, w=3)
        cap(f, P(ox - 15, 60 - 23 * image_scale(kind) - 5), image_scale(kind), color="#3949ab")
        cap(f, P(ox + 55, 0), 1.0)
        f.label(P(ox + 20, -18), f"({'i' * (i + 1) if i < 3 else ''})", size=12, bold=True)
    assert image_scale("convex mirror") < 1 < image_scale("concave mirror")
    return f

@fig
def q4_caps():
    """Q4: a pen cap seen through three pieces of glass: (i) looks big, (ii) small, (iii) the same size."""
    f = Fig("q4_caps")
    order = ["convex lens", "concave lens", "glass"]
    for i, kind in enumerate(order):
        ox = i * 160
        f.circle(P(ox, 60), 58, color=BLUE, w=2)
        s = image_scale(kind)
        cap(f, P(ox, 60 - 23 * s - 4), s, color="#c62828")
        f.poly([P(ox - 20, -20), P(ox + 20, -20), P(ox + 20, 0), P(ox - 20, 0)], fill="#8d6e63")
        f.seg(P(ox, 0), P(ox, 2), w=1)
        f.label(P(ox, -36), f"({['i', 'ii', 'iii'][i]})", size=12, bold=True)
    return f

@fig
def q6_grids():
    """Q6: a graph sheet seen in three round mirrors: left squares tiny, middle unchanged, right squares big."""
    f = Fig("q6_grids")
    for i, kind in enumerate(["convex mirror", "plane", "concave mirror"]):
        ox = i * 150; R = 60; step = 12 * image_scale(kind)
        f.circle(P(ox, 0), R, color=INK, w=2)
        k = -int(R / step) - 1
        while k * step <= R:
            v = k * step
            if abs(v) < R:
                h = math.sqrt(R * R - v * v)
                f.seg(P(ox + v, -h), P(ox + v, h), color=GREY, w=0.8); f.seg(P(ox - h, v), P(ox + h, v), color=GREY, w=0.8)
            k += 1
        f.label(P(ox, -78), ["A", "B", "C"][i], size=13, bold=True)
    return f

@fig
def q11_omi():
    """Q11: object O, mirror M and image I on a line. (a) image the same size and the same distance behind;
    (b) image taller and farther behind."""
    f = Fig("q11_omi")
    for i, (dO, dI, hI) in enumerate([(80, 80, 30), (60, 120, 50)]):
        oy = -i * 90
        M = P(100, oy)
        f.seg(P(0, oy), P(280, oy), color=GREY, w=1)
        f.dot(M); f.label(P(100, oy - 16), "M", size=12)
        O = P(M[0] - dO, oy); I = P(M[0] + dI, oy)
        for p, h, lab in ((O, 30, "O"), (I, hI, "I")):
            f.seg(p, P(p[0], p[1] + h), color=INK, w=2); f.seg(P(p[0] - 5, p[1] + h - 7), P(p[0], p[1] + h), w=2); f.seg(P(p[0] + 5, p[1] + h - 7), P(p[0], p[1] + h), w=2)
            f.label(P(p[0], oy - 16), lab, size=12)
        f.label(P(310, oy + 10), "(a)" if i == 0 else "(b)", anchor="start", size=12, bold=True)
    return f

@fig
def q2_answers():
    """Q2: (a) ray along the normal of a flat mirror: reflected straight back (i = r = 0);
    (b) mirror tilted, ray still along its normal: straight back; (c) ray 20 degrees from the normal: reflected 20 degrees on the other side."""
    f = Fig("q2_answers")
    for i, (tilt, inc) in enumerate([(0, 0), (30, 0), (30, 20)]):
        ox = i * 230
        O = P(ox, 0)
        a1, a2 = along(O, 180 + tilt, 80), along(O, tilt, 80)
        hatch_line(f, a1, a2, side=-1, n=10)
        nrm = 90 + tilt
        f.seg(O, along(O, nrm, 110), color=NORM, w=1.2, dash="5,4")
        A = along(O, nrm + inc, 110)
        d_in = norm((O[0] - A[0], O[1] - A[1])); n = (math.cos(math.radians(nrm)), math.sin(math.radians(nrm)))
        d_out = reflect(d_in, n)
        r = ang_between(d_out, n)
        assert abs(r - inc) < 1e-9
        if inc == 0:
            f.seg(A, O, color=RAY, w=2.4)
            arrow_on(f, A, O, at=0.35); arrow_on(f, O, A, color=BLUE, w=1.4, at=0.7)
            f.label(along(O, nrm, 125), "in and back along the normal", size=10)
        else:
            arrow_on(f, A, O); arrow_on(f, O, add(O, mul(d_out, 110)), color=BLUE)
            f.angle(O, nrm, nrm + inc, "20°", expect=inc, r=45, color=RED)
            f.angle(O, nrm - r, nrm, "20°", expect=r, r=45, color=BLUE)
        f.label(P(ox, -40), f"({'abc'[i]}) angle of reflection = {round(r)}°", size=11, bold=True)
    return f

@fig
def pencil_glass():
    """Q12: a pencil behind a glass tumbler half full of water: the part seen through the water looks wider and shifted."""
    f = Fig("pencil_glass")
    for i, water in enumerate([False, True]):
        ox = i * 220
        f.poly([P(ox - 50, 0), P(ox + 50, 0), P(ox + 50, 150), P(ox - 50, 150)], fill="#ffffff")
        if water: f.poly([P(ox - 50, 0), P(ox + 50, 0), P(ox + 50, 75), P(ox - 50, 75)], fill=GLASS, color=GLASS)
        f.seg(P(ox - 50, 0), P(ox - 50, 150)); f.seg(P(ox + 50, 0), P(ox + 50, 150)); f.seg(P(ox - 50, 0), P(ox + 50, 0))
        if not water:
            f.poly([P(ox - 4, -10), P(ox + 4, -10), P(ox + 4, 180), P(ox - 4, 180)], fill="#ffca28")
        else:
            f.poly([P(ox - 4, 75), P(ox + 4, 75), P(ox + 4, 180), P(ox - 4, 180)], fill="#ffca28")
            f.poly([P(ox + 4, -10), P(ox + 18, -10), P(ox + 18, 75), P(ox + 4, 75)], fill="#ffca28")
        f.label(P(ox, -28), "(a) empty glass" if not water else "(b) half full of water", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
