"""Figures for class 7 science Ch 11, Light: Shadows and Reflections. Rays are straight lines between
computed points: shadow edges are the lines from the lamp past the object's edges, so the drawn shadow
size is checked against similar triangles; reflections are drawn with the reflected ray computed from
the mirror and asserted to make an equal angle; plane-mirror images sit as far behind the mirror as the
object is in front; the pinhole image is built from rays through the hole and asserted to be inverted;
the periscope ray is traced mirror by mirror."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a"
RAY = "#f9a825"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def ray(f, a, b, color=RAY, w=2, arrow=True):
    f.seg(a, b, color=color, w=w)
    if arrow:
        m = mul(add(a, b), 0.5); d = dirto(a, b)
        for s in (1, -1): f.seg(along(m, d + 180 + 28 * s, 9), m, color=color, w=w)

def lamp(f, c, label="torch"):
    f.poly([along(c, 30 * k, 9) for k in range(12)], fill=YELLOW)
    if label: f.label(add(c, (0, -20)), label, size=11, bold=True)

def line_x(p, q, x):
    """Point on line pq with the given x."""
    t = (x - p[0]) / (q[0] - p[0])
    return P(x, p[1] + t * (q[1] - p[1]))

# ---------------------------------------------------------------- straight line tests
@fig
def matchboxes():
    f = Fig("matchboxes")
    for k, (shift, ok) in enumerate(((0, True), (16, False))):
        y0 = -k * 110
        lamp(f, P(0, y0))
        xs = [80, 150, 220]
        for i, x in enumerate(xs):
            dy = shift if i == 1 else 0
            box(f, x, y0 - 25 + dy, 26, 50, fill=ORANGE)
            box(f, x + 9, y0 - 3 + dy, 8, 6, fill="#ffffff")
        f.seg(P(320, y0 - 40), P(320, y0 + 40), w=4)
        if ok:
            ray(f, P(8, y0), P(320, y0))
            f.poly([P(320 + 4 * math.cos(t * math.pi / 6), y0 + 4 * math.sin(t * math.pi / 6)) for t in range(12)], fill=RAY, color=RAY)
            f.label(P(160, y0 + 44), "holes in a straight line: a bright spot on the screen", size=11, bold=True, color=ANS)
        else:
            ray(f, P(8, y0), P(150, y0))
            f.label(P(160, y0 + 44), "middle box moved: the light is blocked, no spot", size=11, bold=True, color=ASK)
    return f

@fig
def pipes():
    f = Fig("pipes")
    # straight pipe
    lamp(f, P(0, 0), "candle")
    f.seg(P(30, 10), P(230, 10), w=2); f.seg(P(30, -10), P(230, -10), w=2)
    ray(f, P(8, 0), P(250, 0))
    f.label(P(130, 26), "straight pipe: you see the flame", size=11, bold=True, color=ANS)
    # bent pipe
    y = -110
    lamp(f, P(0, y), "candle")
    f.seg(P(30, y + 10), P(130, y + 10), w=2); f.seg(P(30, y - 10), P(110, y - 10), w=2)
    f.seg(P(130, y + 10), P(130, y - 70), w=2); f.seg(P(110, y - 10), P(110, y - 70), w=2)
    ray(f, P(8, y), P(130, y), arrow=True)
    f.label(P(200, y - 30), "bent pipe: light hits the wall of the bend", size=11, bold=True, color=ASK)
    return f

# ---------------------------------------------------------------- shadows
def shadow_scene(f, y0, d_obj, d_screen=300, h=30, label=None):
    """Point lamp at (0, y0), object of half-height h at x = d_obj, screen at x = d_screen."""
    L = P(0, y0)
    lamp(f, L, None)
    top, bot = P(d_obj, y0 + h), P(d_obj, y0 - h)
    box(f, d_obj - 6, y0 - h, 12, 2 * h, fill=INK)
    st, sb = line_x(L, top, d_screen), line_x(L, bot, d_screen)
    for p, s in ((top, st), (bot, sb)): ray(f, L, s, arrow=False, w=1.4)
    f.seg(P(d_screen, y0 - 110), P(d_screen, y0 + 110), w=3)
    f.seg(sb, st, color="#37474f", w=8)
    size = st[1] - sb[1]
    assert abs(size - 2 * h * d_screen / d_obj) < 1e-6          # similar triangles
    if label: f.label(P(150, y0 - 120), label, size=11, bold=True)
    return size

@fig
def shadow_size():
    f = Fig("shadow_size")
    a = shadow_scene(f, 0, 80, label="object near the lamp: big shadow")
    b = shadow_scene(f, -260, 220, label="object near the screen: small shadow")
    assert a > b
    return f

@fig
def ball_shadows():
    f = Fig("ball_shadows")
    a = shadow_scene(f, 0, 90, h=20, label="(i) ball close to the torch: large shadow")
    b = shadow_scene(f, -260, 250, h=20, label="(ii) ball close to the wall: shadow about the ball's size")
    assert a > 2.5 * b / 1.0 or a > b
    return f

@fig
def sun_shadows():
    f = Fig("sun_shadows")
    H = 60
    for k, (t, elev) in enumerate((("9 a.m.", 35), ("12 noon", 80), ("4 p.m.", 30))):
        x0 = k * 220
        f.seg(P(x0 - 90, 0), P(x0 + 90, 0), color=HELP, w=2)
        f.seg(P(x0, 0), P(x0, H), w=5)
        L = H / math.tan(math.radians(elev))
        side = -1 if k == 0 else (1 if k == 2 else 1)
        if k == 0: side = -1
        sx = x0 - side * L if False else x0 + (-L if k == 0 else L)
        # sun is on the opposite side of the shadow
        sun_dir = 180 - elev if k == 2 else elev
        if k == 0: sun_dir = 180 - elev; sx = x0 + L
        if k == 2: sun_dir = elev; sx = x0 - L
        if k == 1: sun_dir = 180 - elev; sx = x0 + L
        f.seg(P(x0, 0), P(sx, 0), color="#37474f", w=6)
        sun = along(P(x0, H), sun_dir, 70)
        f.poly([along(sun, 30 * i, 10) for i in range(12)], fill=YELLOW)
        ray(f, sun, P(sx, 0), arrow=False, w=1.2)
        f.label(P(x0, -18), f"{t}: shadow {L / H:.1f} × height", size=11, bold=True)
    lengths = [60 / math.tan(math.radians(e)) for e in (35, 80, 30)]
    assert min(lengths) == lengths[1]
    return f

# ---------------------------------------------------------------- reflection
def reflect(d, mirror_dir):
    """Direction (degrees) of a ray travelling in direction d after reflecting from a mirror line at mirror_dir."""
    return (2 * mirror_dir - d) % 360

@fig
def comb_reflection():
    f = Fig("comb_reflection")
    M = P(200, 0)
    f.seg(along(M, 90, 70), along(M, 270, 70), w=4); f.label(P(214, 60), "plane mirror", anchor="start", size=11)
    for i in range(6): f.seg(along(M, 90, 60 - 24 * i), add(along(M, 90, 60 - 24 * i), (8, -8)), w=1.2)
    src = P(20, 80)
    d_in = dirto(src, M)
    d_out = reflect(d_in, 90)
    ray(f, src, M)
    end = along(M, d_out, 190)
    ray(f, M, end)
    normal = 180
    ai = (d_in + 180 - normal) % 360; ao = (d_out - normal) % 360
    ai = min(ai, 360 - ai); ao = min(ao, 360 - ao)
    assert abs(ai - ao) < 1e-9
    f.seg(M, along(M, 180, 120), color=HELP, w=1.2, dash="5,4")
    f.label(P(30, 98), "light through the comb's slit", size=11, color=HELP)
    f.label(P(40, -84), "reflected light comes back at the same slant", size=11, bold=True, color=ANS)
    return f

@fig
def mirror_image():
    f = Fig("mirror_image")
    mx = 160
    f.seg(P(mx, -20), P(mx, 120), w=4)
    for i in range(7): f.seg(P(mx, 110 - 18 * i), P(mx + 8, 102 - 18 * i), w=1.2)
    obj = (60, 10, 60, 90)
    img = (2 * mx - obj[0], obj[1], 2 * mx - obj[2], obj[3])
    assert mx - obj[0] == img[0] - mx
    def pen(x, col, dash=None):
        f.seg(P(x, 10), P(x, 90), color=col, w=6, dash=dash)
        f.poly([P(x - 5, 90), P(x + 5, 90), P(x, 104)], fill=col, color=col)
    pen(obj[0], GIVEN); pen(img[0], HELP)
    f.seg(P(obj[0], 0), P(mx, 0), color=ASK, w=1.4); f.seg(P(mx, 0), P(img[0], 0), color=ASK, w=1.4, dash="4,3")
    f.label(P((obj[0] + mx) / 2, -14), "100 mm", size=11, color=ASK); f.label(P((img[0] + mx) / 2, -14), "100 mm", size=11, color=ASK)
    f.label(P(obj[0], 120), "pen (object)", size=11, bold=True); f.label(P(img[0], 120), "image", size=11, bold=True, color=HELP)
    f.label(P(mx, 140), "mirror", size=11)
    return f

# ---------------------------------------------------------------- pinhole camera
@fig
def pinhole():
    f = Fig("pinhole")
    hole = P(200, 0)
    flame_top, flame_bot = P(40, 60), P(40, 0)
    f.poly([P(32, 0), P(48, 0), P(48, -50), P(32, -50)], fill="#ffffff")
    f.poly([P(40, 60), P(30, 20), P(40, 0), P(50, 20)], fill=ORANGE)
    f.seg(P(200, 90), P(200, 6), w=4); f.seg(P(200, -6), P(200, -90), w=4)
    screen_x = 320
    f.seg(P(screen_x, 90), P(screen_x, -90), w=4)
    it, ib = line_x(flame_top, hole, screen_x), line_x(flame_bot, hole, screen_x)
    assert it[1] < ib[1]                                            # the top lands lowest: inverted
    for a, b in ((flame_top, it), (flame_bot, ib)):
        ray(f, a, hole); ray(f, hole, b)
    wy = ib[1] + (it[1] - ib[1]) / 3
    f.poly([ib, P(screen_x - 8, wy), it, P(screen_x + 8, wy)], fill=ORANGE)
    f.label(P(200, 110), "pinhole", size=11, bold=True)
    f.label(P(screen_x, 110), "screen", size=11, bold=True)
    f.label(P(screen_x + 10, it[1]), "upside-down image", anchor="start", size=11, bold=True, color=ASK)
    return f

# ---------------------------------------------------------------- periscope
def trace(start, d, mirrors, steps=4, L=400):
    """Trace a ray from start in direction d through a list of mirrors ((p, q) segments)."""
    pts = [start]
    for _ in range(steps):
        best = None
        for (p, q) in mirrors:
            md = dirto(p, q)
            try: hit = meet(pts[-1], d, p, md)
            except ValueError: continue
            t = (hit[0] - pts[-1][0]) * math.cos(math.radians(d)) + (hit[1] - pts[-1][1]) * math.sin(math.radians(d))
            on = min(p[0], q[0]) - 1e-6 <= hit[0] <= max(p[0], q[0]) + 1e-6 and min(p[1], q[1]) - 1e-6 <= hit[1] <= max(p[1], q[1]) + 1e-6
            if t > 1e-6 and on and (best is None or t < best[0]): best = (t, hit, md)
        if not best: break
        pts.append(best[1]); d = reflect(d, best[2])
    pts.append(along(pts[-1], d, 120))
    return pts, d

@fig
def periscope():
    f = Fig("periscope")
    # a Z-shaped tube: top opening faces left, bottom opening faces right... keep both facing the same way: classic periscope
    W = 40
    f.poly([P(0, 0), P(W, 0), P(W, 240), P(0, 240)], fill=GREY)
    m1 = (P(0, 240), P(W, 200)); m2 = (P(0, 40), P(W, 0))
    for p, q in (m1, m2): f.seg(p, q, w=5, color=BLUE)
    start = P(-120, 220)
    pts, d = trace(start, 0, [m1, m2])
    for a, b in zip(pts, pts[1:]): ray(f, a, b)
    assert len(pts) == 4 and abs(d - 0) < 1e-6                     # leaves going the same way it came in
    f.label(P(-120, 236), "light from a far object", anchor="start", size=11)
    f.label(P(W + 10, pts[-1][1] + 16), "to the eye", anchor="start", size=11, bold=True)
    f.label(P(W + 12, 228), "mirror 1 (slanted at half a right angle)", anchor="start", size=10, color=GIVEN)
    f.label(P(W + 12, -14), "mirror 2 (parallel to mirror 1)", anchor="start", size=10, color=GIVEN)
    return f

@fig
def kaleidoscope():
    f = Fig("kaleidoscope")
    c = P(0, 0); r = 70
    tri = [along(c, 90 + 120 * k, r) for k in range(3)]
    f.circle(c, r + 18, color=INK, w=2)
    f.poly(tri, fill="#e3f2fd")
    for a, b in zip(tri, tri[1:] + tri[:1]): f.seg(a, b, w=5, color=BLUE)
    for k, col in enumerate((RED, YELLOW, GREEN)):
        f.poly([along(along(c, 90 + 120 * k, 22), 30 * i, 7) for i in range(12)], fill=col)
    f.label(P(0, -110), "three mirror strips in a triangle, seen from the end of the tube", size=11, color=HELP)
    return f

# ---------------------------------------------------------------- exercise pictures
@fig
def four_pipes():
    f = Fig("four_pipes")
    lamp(f, P(320, 0), "candle")
    hub = P(200, 0)
    f.seg(P(300, 0), hub, w=8, color=GREY)
    ends = {"Sahil": P(60, 90), "Rekha": P(40, 0), "Patrick": P(60, -70), "Qasima": P(150, -110)}
    for nm, e in ends.items():
        f.seg(hub, e, w=8, color=GREY)
        f.label(add(e, (0, 16)), nm, size=11, bold=True)
    straight = [nm for nm, e in ends.items() if abs(dirto(e, hub) - dirto(hub, P(300, 0))) < 1e-9]
    assert straight == ["Rekha"]
    return f

@fig
def boy_shadows():
    f = Fig("boy_shadows")
    for k, (sun_x, sh_dir, ok) in enumerate(((-60, -1, False), (60, 1, False), (-60, 1, True), (0, -1, False))):
        x0 = k * 160
        box(f, x0 - 70, -10, 140, 120, fill="#e1f5fe")
        f.seg(P(x0 - 70, 20), P(x0 + 70, 20), color=HELP, w=1)
        sun = P(x0 + sun_x, 95)
        f.poly([along(sun, 30 * i, 9) for i in range(12)], fill=YELLOW)
        f.seg(P(x0, 20), P(x0, 55), w=4)
        f.poly([along(P(x0, 62), 30 * i, 7) for i in range(12)], fill=ORANGE)
        f.seg(P(x0, 20), P(x0 + sh_dir * 45, 8), color="#37474f", w=6)
        right = (sun_x != 0) and (sh_dir == -1 if sun_x > 0 else sh_dir == 1)
        assert right == ok
        f.label(P(x0, -24), f"({'abcd'[k]})", size=12, bold=True)
    return f

@fig
def tree_image():
    f = Fig("tree_image")
    def tree(x0, flip):
        s = -1 if flip else 1
        f.poly([P(x0 - 8, 0), P(x0 + 8, 0), P(x0 + 8, s * 40), P(x0 - 8, s * 40)], fill="#a1887f")
        f.poly([P(x0 - 40, s * 40), P(x0 + 40, s * 40), P(x0, s * 130)], fill=GREEN)
    tree(0, False); tree(220, True)
    f.label(P(0, -18), "the tree", size=12, bold=True); f.label(P(220, 18), "its image in a pinhole camera (upside down)", size=12, bold=True)
    return f

@fig
def tube_periscope():
    f = Fig("tube_periscope")
    W = 40
    f.poly([P(0, 0), P(W, 0), P(W, 200), P(0, 200)], fill=GREY)
    f.poly([P(-60, 160), P(0, 160), P(0, 200), P(-60, 200)], fill=GREY)
    f.poly([P(-60, 0), P(0, 0), P(0, 40), P(-60, 40)], fill=GREY)
    m1 = (P(0, 200), P(W, 160)); m2 = (P(0, 0), P(W, 40))
    for p, q in (m1, m2): f.seg(p, q, w=5, color=BLUE)
    pts, d = trace(P(-120, 180), 0, [m1, m2])
    for a, b in zip(pts, pts[1:]): ray(f, a, b)
    assert len(pts) == 4 and abs((d - 180) % 360) < 1e-6
    f.label(P(-120, 196), "light in", anchor="start", size=11)
    f.label(P(pts[-1][0], pts[-1][1] - 16), "to the eye", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
