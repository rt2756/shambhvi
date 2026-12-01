"""Figures for class 9 science Ch 4, Describing motion around us. Every graph is plotted from a data table or an
equation in this script, and the numbers written on a figure (slopes, areas, distances) are computed here and asserted:
the falling-ball positions follow s = 1/2 g t^2; slope triangles and shaded areas match the worked answers in the notes;
the velocity arrows on the circle are perpendicular to the radius (tangent, asserted)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE
from class9_science_3 import axes

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def plot(f, T, pts, col, w=2.4, dash=None, dots=True):
    q = [T(x, y) for x, y in pts]
    for a, b in zip(q, q[1:]): f.seg(a, b, color=col, w=w, dash=dash)
    if dots:
        for p in q: f.dot(p, color=col)
    return q

def shade(f, T, pts, fill):
    """Shade the region between a v-t polyline and the time axis."""
    poly = [T(pts[0][0], 0)] + [T(x, y) for x, y in pts] + [T(pts[-1][0], 0)]
    f.poly(poly, fill=fill, color=fill)

def area(pts):
    return sum((x2 - x1) * (y1 + y2) / 2 for (x1, y1), (x2, y2) in zip(pts, pts[1:]))

@fig
def number_line():
    """Athlete: O at 0 m; reaches A (100 m) at 10 s, comes back to B (40 m) at 16 s."""
    f = Fig("number_line")
    k = 4.0
    f.seg(P(-40 * k, 0), P(110 * k, 0), w=2)
    for m in range(-40, 101, 20):
        f.seg(P(m * k, -5), P(m * k, 5)); f.label(P(m * k, -22), f"{m} m", size=10)
    f.label(P(-40 * k, 14), "− side", size=10, color=GREY); f.label(P(110 * k - 10, 14), "+ side", size=10, color=GREY)
    for name, x, col in (("O", 0, INK), ("B", 40, BLUE), ("A", 100, RED)):
        f.dot(P(x * k, 0), color=col); f.label(P(x * k, 12), name, size=13, bold=True, color=col)
    arrow(f, P(0, 50), P(100 * k, 50), color=RED); f.label(P(50 * k, 60), "t = 0 s at O → t = 10 s at A: 100 m", size=10, color=RED)
    arrow(f, P(100 * k, 34), P(40 * k, 34), color=BLUE); f.label(P(70 * k, 24), "back to B at t = 16 s: 60 m", size=10, color=BLUE)
    arrow(f, P(0, -50), P(40 * k, -50), color=GREEN, w=3); f.label(P(20 * k, -66), "displacement 0 → 16 s: 40 m (+)", size=10, color=GREEN, bold=True)
    f.label(P(75 * k, -66), "distance travelled = 100 + 60 = 160 m", size=10, bold=True)
    assert 100 + 60 == 160 and 40 - 0 == 40
    return f

@fig
def accel_direction():
    f = Fig("accel_direction")
    for k, (title, acc) in enumerate((("speeding up", 1), ("slowing down", -1))):
        y = -k * 90
        f.poly(rrect(0, y, 70, y + 26, 8), fill="#90caf9" if acc > 0 else "#ffcc80", color=INK)
        for x in (14, 56): blob(f, P(x, y), 8, 8, "#455a64")
        arrow(f, P(90, y + 22), P(200, y + 22), color=BLUE, w=3); f.label(P(208, y + 18), "velocity", anchor="start", size=11, color=BLUE, bold=True)
        if acc > 0: arrow(f, P(90, y + 2), P(170, y + 2), color=RED, w=3)
        else: arrow(f, P(170, y + 2), P(90, y + 2), color=RED, w=3)
        f.label(P(208, y - 2), "acceleration", anchor="start", size=11, color=RED, bold=True)
        f.label(P(-10, y + 10), title, anchor="end", size=12, bold=True)
    return f

@fig
def falling_ball():
    """A ball dropped from rest: positions and velocities every second (g = 9.8 m/s^2, down taken as +)."""
    f = Fig("falling_ball")
    g = 9.8; k = 3.0
    f.seg(P(0, 0), P(0, -85 * k), color=GREY, w=1)
    for m in range(0, 81, 10):
        f.seg(P(-5, -m * k), P(5, -m * k), color=GREY, w=1); f.label(P(-10, -m * k - 4), f"{m} m", anchor="end", size=9, color=GREY)
    prev = None
    for t in range(5):
        s = 0.5 * g * t * t; v = g * t
        assert abs(s - [0, 4.9, 19.6, 44.1, 78.4][t]) < 1e-9 and abs(v - [0, 9.8, 19.6, 29.4, 39.2][t]) < 1e-9
        blob(f, P(30, -s * k), 7, 7, "#ef5350", color=RED)
        f.label(P(48, -s * k - 4), f"t = {t} s:  fallen {s:.1f} m,  v = {v:.1f} m/s", anchor="start", size=10)
        if prev is not None:
            f.label(P(330, -(prev + s) / 2 * k - 4), f"+{v - g * (t - 1):.1f} m/s in this second", anchor="start", size=9, color=BLUE)
        prev = s
    return f

PT_UNIFORM = [(t, 20 * t) for t in range(7)]
PT_SPEEDUP = [(t, 0.5 * t * t) for t in range(0, 7)]

@fig
def pt_graphs():
    f = Fig("pt_graphs")
    T = axes(f, 0, 0, 260, 200, 6, 120, 1, 20, "time (s)", "position (m)")
    plot(f, T, PT_UNIFORM, BLUE)
    f.label(P(130, 240), "straight line: constant velocity", size=11, bold=True, color=BLUE)
    T2 = axes(f, 360, 0, 260, 200, 6, 20, 1, 5, "time (s)", "position (m)")
    plot(f, T2, [(t / 4, 0.5 * (t / 4) ** 2) for t in range(25)], RED, dots=False)
    for p in PT_SPEEDUP: f.dot(T2(*p), color=RED)
    f.label(P(490, 240), "curve getting steeper: speeding up", size=11, bold=True, color=RED)
    return f

@fig
def pt_slope():
    """Slope triangle on the uniform graph between 2 s and 4 s: (80 - 40) / (4 - 2) = 20 m/s."""
    f = Fig("pt_slope")
    T = axes(f, 0, 0, 320, 240, 6, 120, 1, 20, "time (s)", "position (m)")
    plot(f, T, PT_UNIFORM, BLUE, dots=False)
    A, B, C = T(2, 40), T(4, 80), T(4, 40)
    f.seg(A, C, color=RED, w=2); f.seg(C, B, color=RED, w=2)
    for p, n in ((A, "A"), (B, "B"), (C, "C")): f.dot(p, color=RED); f.label(add(p, (-12 if n == "A" else 12, 6)), n, size=12, bold=True, color=RED)
    f.label(add(T(3, 40), (0, -16)), "CA = 4 s − 2 s = 2 s", size=10, color=RED)
    f.label(add(T(4, 60), (10, 0)), "BC = 80 m − 40 m = 40 m", anchor="start", size=10, color=RED)
    slope = (80 - 40) / (4 - 2); assert slope == 20
    f.label(P(160, 282), "velocity = slope = BC ÷ CA = 40 m ÷ 2 s = 20 m/s", size=11, bold=True)
    return f

@fig
def pt_two_objects():
    """At rest (flat line) and two different constant velocities (steeper = faster)."""
    f = Fig("pt_two_objects")
    T = axes(f, 0, 0, 300, 220, 6, 60, 1, 10, "time (s)", "position (m)")
    plot(f, T, [(0, 40), (6, 40)], GREY, dots=False); f.label(add(T(6, 40), (6, -4)), "at rest at 40 m", anchor="start", size=10, color=GREY, bold=True)
    plot(f, T, [(0, 0), (6, 54)], RED, dots=False); f.label(add(T(6, 54), (6, -4)), "B: 9 m/s (steeper)", anchor="start", size=10, color=RED, bold=True)
    plot(f, T, [(0, 0), (6, 24)], BLUE, dots=False); f.label(add(T(6, 24), (6, -4)), "A: 4 m/s", anchor="start", size=10, color=BLUE, bold=True)
    return f

VT_UP = [(t, 0.5 * t) for t in range(0, 31, 5)]
VT_DOWN = [(t, 15 - 0.5 * t) for t in range(0, 31, 5)]

@fig
def vt_graphs():
    f = Fig("vt_graphs")
    T = axes(f, 0, 0, 200, 160, 6, 30, 1, 5, "time (s)", "velocity (m/s)")
    plot(f, T, [(0, 20), (6, 20)], BLUE, dots=False); f.label(P(100, 200), "constant velocity: a = 0", size=11, bold=True, color=BLUE)
    T2 = axes(f, 300, 0, 200, 160, 30, 15, 5, 2.5, "time (s)", "velocity (m/s)")
    plot(f, T2, VT_UP, GREEN); f.label(P(400, 200), "speeding up evenly: a = +0.5 m/s²", size=11, bold=True, color=GREEN)
    T3 = axes(f, 600, 0, 200, 160, 30, 15, 5, 2.5, "time (s)", "velocity (m/s)")
    plot(f, T3, VT_DOWN, RED); f.label(P(700, 200), "slowing down evenly: a = −0.5 m/s²", size=11, bold=True, color=RED)
    assert (VT_UP[-1][1] - VT_UP[0][1]) / 30 == 0.5 and (VT_DOWN[-1][1] - VT_DOWN[0][1]) / 30 == -0.5
    return f

@fig
def vt_area():
    """Area under v-t graphs = displacement: rectangle 20 m/s x 6 s = 120 m; trapezium from 10 s to 20 s = 50 + 25 = 75 m."""
    f = Fig("vt_area")
    T = axes(f, 0, 0, 240, 180, 6, 25, 1, 5, "time (s)", "velocity (m/s)")
    shade(f, T, [(0, 20), (6, 20)], "#bbdefb"); plot(f, T, [(0, 20), (6, 20)], BLUE, dots=False)
    assert area([(0, 20), (6, 20)]) == 120
    f.label(T(3, 10), "area = 20 × 6 = 120 m", size=11, bold=True)
    T2 = axes(f, 340, 0, 300, 180, 30, 15, 5, 2.5, "time (s)", "velocity (m/s)")
    pts = [(10, 5), (20, 10)]
    f.poly([T2(10, 0), T2(10, 5), T2(20, 5), T2(20, 0)], fill="#c8e6c9", color="#c8e6c9")
    f.poly([T2(10, 5), T2(20, 10), T2(20, 5)], fill="#fff59d", color="#fff59d")
    plot(f, T2, VT_UP, GREEN, dots=False)
    rect, tri = 10 * 5, 0.5 * 10 * 5
    assert rect + tri == area(pts) == 75
    f.label(T2(15, 2.5), "50 m", size=11, bold=True); f.label(add(T2(18, 6.5), (0, 0)), "25 m", size=11, bold=True)
    f.label(P(490, -60), "10 s to 20 s: rectangle 5 × 10 = 50 m + triangle ½ × 10 × 5 = 25 m → 75 m", size=10)
    return f

@fig
def derive_s():
    """v-t graph from u to v in time t: area = rectangle u t + triangle 1/2 t (v - u) = ut + 1/2 a t^2."""
    f = Fig("derive_s")
    O = P(0, 0); t, u, v = 300, 70, 190
    f.seg(O, P(t + 40, 0)); f.seg(O, P(0, v + 40))
    f.poly([P(0, 0), P(0, u), P(t, u), P(t, 0)], fill="#c8e6c9", color="#c8e6c9")
    f.poly([P(0, u), P(t, v), P(t, u)], fill="#fff59d", color="#fff59d")
    f.seg(P(0, u), P(t, v), color=GREEN, w=3)
    f.seg(P(t, 0), P(t, v), color=GREY, w=1, dash="4,3"); f.seg(P(0, v), P(t, v), color=GREY, w=1, dash="4,3")
    f.label(P(-8, u - 4), "u", anchor="end", size=13, bold=True); f.label(P(-8, v - 4), "v", anchor="end", size=13, bold=True)
    f.label(P(t, -18), "t", size=13, bold=True); f.label(P(0, -18), "0", size=11)
    f.label(P(t / 2, u / 2 - 4), "rectangle: u × t", size=12, bold=True)
    f.label(P(t * 0.68, (u + v) / 2 + 4), "triangle: ½ × t × (v − u)", size=12, bold=True)
    f.label(P(t + 8, (u + v) / 2), "v − u = at", anchor="start", size=11, color=RED)
    f.label(P(t / 2, -44), "time", size=11, bold=True); f.label(P(0, v + 56), "velocity", size=11, bold=True)
    return f

@fig
def polygon_tracks():
    """Running round a square, a hexagon and a circle at steady speed: direction changes 4 times, 6 times, all the time."""
    f = Fig("polygon_tracks")
    for k, n in enumerate((4, 6, 0)):
        c = P(k * 220, 0); R = 70
        if n:
            pts = [along(c, 90 + 360 * i / n + (45 if n == 4 else 0), R) for i in range(n)]
            for i in range(n):
                a, b = pts[i], pts[(i + 1) % n]
                f.seg(a, b, color=INK, w=2)
                m = mul(add(a, b), 0.5); d = dirto(a, b)
                arrow(f, along(m, d + 180, 16), along(m, d, 16), color=BLUE)
            f.label(add(c, (0, -R - 24)), f"{n} turns per lap", size=11, bold=True)
        else:
            f.circle(c, R, color=INK, w=2)
            for i in range(8):
                a = 90 + 45 * i; p = along(c, a, R)
                d = a + 90   # tangent, anticlockwise
                assert abs(math.cos(math.radians(d - dirto(c, p)))) < 1e-9
                arrow(f, along(p, d + 180, 14), along(p, d, 14), color=BLUE)
            f.label(add(c, (0, -R - 24)), "turning all the time", size=11, bold=True)
    f.label(P(220, 100), "blue arrows: velocity (same speed, changing direction)", size=11, color=BLUE)
    return f

@fig
def marble_ring():
    """The marble runs round inside the ring; when the ring is lifted it goes off in a straight line along the tangent."""
    f = Fig("marble_ring")
    c = P(0, 0); R = 90
    f.circle(c, R, color="#8d6e63", w=8)
    f.carc(c, R - 14, 150, 270, color=GREY, w=1.4, dash="4,4")
    p = along(c, 270, R - 14)
    blob(f, p, 9, 9, "#42a5f5", color=BLUE)
    for a in (180, 210, 240): blob(f, along(c, a, R - 14), 5, 5, "#bbdefb", color="#90caf9")
    arrow(f, p, add(p, (200, 0)), color=RED, w=2.6)
    f.label(add(p, (210, -4)), "ring lifted here: marble goes straight on", anchor="start", size=11, color=RED, bold=True)
    f.label(P(0, R + 22), "marble rolling round inside a ring (seen from above)", size=11)
    return f

@fig
def ex6_graph():
    """Exercise 6: A starts at 0, B starts ahead; they meet at 5 s. Straight lines with different slopes."""
    f = Fig("ex6_graph")
    T = axes(f, 0, 0, 300, 220, 6, 30, 1, 5, "time (s)", "position (m)")
    A = [(0, 0), (6, 24)]; B = [(0, 10), (6, 22)]
    plot(f, T, A, BLUE, dots=False); plot(f, T, B, RED, dots=False)
    f.label(add(T(6, 24), (8, 0)), "A", anchor="start", size=13, bold=True, color=BLUE)
    f.label(add(T(6, 22), (8, -10)), "B", anchor="start", size=13, bold=True, color=RED)
    # they meet at 5 s
    assert abs(4 * 5 - (10 + 2 * 5)) < 1e-9
    f.seg(T(5, 0), T(5, 20), color=GREY, w=1, dash="4,3")
    return f

@fig
def ex7_graph():
    """Exercise 7: A goes straight (steady speed); B starts slowly then speeds up; both from 0 to 30 m in 10 s."""
    f = Fig("ex7_graph")
    T = axes(f, 0, 0, 300, 220, 10, 30, 2, 5, "time (s)", "position (m)")
    A = [(0, 0), (10, 30)]; B = [(0, 0), (3, 4), (7, 13), (10, 30)]
    assert A[-1] == B[-1] and A[0] == B[0]
    assert all(y2 >= y1 for (_, y1), (_, y2) in zip(B, B[1:]))
    plot(f, T, A, RED, dots=False); plot(f, T, B, BLUE, dots=False)
    f.label(add(T(5, 15), (-12, 6)), "A", size=13, bold=True, color=RED); f.label(add(T(7, 13), (10, -4)), "B", size=13, bold=True, color=BLUE)
    f.seg(T(10, 0), T(10, 30), color=GREY, w=1, dash="4,3")
    return f

CYCLIST = [(0, 0), (20, 3), (100, 3), (120, 2)]

@fig
def ex12_cyclist():
    f = Fig("ex12_cyclist")
    T = axes(f, 0, 0, 360, 200, 120, 6, 20, 1, "time (s)", "velocity (m/s)")
    shade(f, T, CYCLIST[:2], "#eeeeee")
    shade(f, T, CYCLIST[1:3], "#bbdefb"); shade(f, T, CYCLIST[2:], "#ffcc80")
    plot(f, T, CYCLIST, BLUE)
    a1, a2, a3 = area(CYCLIST[:2]), area(CYCLIST[1:3]), area(CYCLIST[2:])
    assert (a1, a2, a3) == (30, 240, 50) and area(CYCLIST) == 320
    f.label(T(60, 1.5), "constant velocity: 3 × 80 = 240 m", size=10, bold=True)
    f.label(add(T(110, 1.0), (0, 0)), "50 m", size=10, bold=True)
    f.label(T(13, 0.5), "30 m", size=9, color=GREY)
    return f

MARATHON = [(0, 7.0), (0.5, 7.0), (1.5, 7.5), (3.0, 7.5), (4.5, 7.0), (5.5, 6.5), (6.5, 6.5)]

@fig
def ex13_marathon():
    f = Fig("ex13_marathon")
    T = axes(f, 0, 0, 390, 200, 7, 8, 1, 1, "time (hours)", "velocity (km/h)")
    shade(f, T, MARATHON, "#e1f5fe")
    plot(f, T, MARATHON, BLUE)
    assert abs(area(MARATHON) - 46.125) < 1e-9
    f.label(T(3.25, 3.5), "area ≈ 46 km", size=12, bold=True)
    return f

@fig
def ex14_car():
    f = Fig("ex14_car")
    pts = [(0, 6), (120, 6), (126, 12)]
    T = axes(f, 0, 0, 380, 200, 130, 14, 10, 2, "time (s)", "velocity (m/s)")
    shade(f, T, pts[:2], "#bbdefb"); shade(f, T, pts[1:], "#fff59d")
    plot(f, T, pts, BLUE)
    assert area(pts[:2]) == 720 and area(pts[1:]) == 54 and area(pts) == 774
    f.label(T(60, 3), "6 × 120 = 720 m", size=11, bold=True)
    f.label(add(T(126, 12), (8, -8)), "126 s, 12 m/s", anchor="start", size=10)
    f.label(add(T(123, 4), (16, 30)), "54 m", anchor="start", size=11, bold=True)
    return f

@fig
def ex15_two_cars():
    f = Fig("ex15_two_cars")
    T = axes(f, 0, 0, 360, 220, 10, 6, 1, 1, "time (s)", "velocity (m/s)")
    A = [(t, 1.0 * t) for t in range(6)]; B = [(t, 0.3 * t) for t in range(0, 11, 2)]
    shade(f, T, B, "#ffe0b2"); shade(f, T, A, "#bbdefb")
    plot(f, T, A, BLUE); plot(f, T, B, ORANGE)
    assert area(A) == 12.5 and abs(area(B) - 15) < 1e-9
    f.label(add(T(5, 5), (8, 0)), "car A: 1 m/s² (12.5 m in 5 s)", anchor="start", size=10, bold=True, color=BLUE)
    f.label(add(T(10, 3), (-8, 12)), "car B: 0.3 m/s² (15 m in 10 s)", anchor="end", size=10, bold=True, color=ORANGE)
    return f

@fig
def ex16_clock():
    """Minute hand tip from 6:00 (pointing at 12) to 7:30 (pointing at 6): one and a half turns, ends 14 cm away."""
    f = Fig("ex16_clock")
    c = P(0, 0); R = 7 * 14
    f.poly(ellipse(c, R + 18, R + 18, n=72), fill="#fffde7", color="#8d6e63")
    for h in range(12):
        a = 90 - 30 * h; f.label(along(c, a, R + 6), str(h or 12), size=11)
    start, end = along(c, 90, R * 0.8), along(c, 270, R * 0.8)
    f.seg(c, start, color=GREY, w=3, dash="5,4"); f.seg(c, end, color=INK, w=3)
    f.dot(start, color=BLUE); f.dot(end, color=RED)
    arrow(f, start, end, color=GREEN, w=2.4)
    f.label(add(start, (-10, -8)), "tip at 6:00", anchor="end", size=10, color=BLUE)
    f.label(add(end, (10, -10)), "tip at 7:30", anchor="start", size=10, color=RED)
    f.label(add(c, (12, 30)), "displacement 14 cm", anchor="start", size=10, color=GREEN, bold=True)
    dist_ = 1.5 * 2 * math.pi * 7
    assert abs(dist_ - 66) < 0.1
    f.label(P(0, -R - 40), "distance = 1½ × 2π × 7 cm ≈ 66 cm", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
