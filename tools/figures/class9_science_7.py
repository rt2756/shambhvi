"""Figures for class 9 science Ch 7, Work, energy and simple machines. Drawn from our own coordinates and numbers.
Areas under force-displacement graphs equal the work in the worked answers (asserted); the falling-ball energy bars
always add to the same total mgh (asserted); the 3-4-5 ramp has length 50 cm for a 30 cm rise and 40 cm run (asserted);
lever pictures balance effort x effort arm = load x load arm (asserted); the potential-energy track marks the 30 J
total-energy line the ball can never rise above."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE
from class9_science_3 import axes
from class9_science_4 import plot, shade, area
from class9_science_6 import force, block

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

@fig
def work_area():
    """Work = area under the force-displacement graph: a constant 10 N over 1 m gives 10 J."""
    f = Fig("work_area")
    T = axes(f, 0, 0, 300, 180, 1, 12, 1, 2, "displacement (m)", "force (N)")
    pts = [(0, 10), (1, 10)]
    shade(f, T, pts, "#bbdefb"); plot(f, T, pts, BLUE, dots=False)
    assert area(pts) == 10
    f.label(T(0.5, 5), "area = 10 N × 1 m = 10 J", size=12, bold=True)
    for k in range(1, 5): f.seg(T(k / 5, -0.3), T(k / 5, 0.3), color=INK, w=1)
    return f

@fig
def work_signs():
    f = Fig("work_signs")
    block(f, P(0, 0), w=70, h=44, fill="#e3f2fd", text="trolley")
    force(f, P(35, 6), 9, 0, RED, "force"); arrow(f, P(-35, -40), P(80, -40), color=BLUE, w=2.4); f.label(P(22, -58), "displacement", size=11, color=BLUE, bold=True)
    f.label(P(20, 60), "same direction: POSITIVE work", size=12, bold=True, color=GREEN)
    ox = 340
    blob(f, P(ox, 0), 22, 22, "#ffffff", color=INK)
    force(f, P(ox - 22, 6), 9, 180, RED); f.label(P(ox - 70, 24), "force of the hands", size=11, color=RED, bold=True); arrow(f, P(ox - 60, -40), P(ox + 50, -40), color=BLUE, w=2.4); f.label(P(ox, -58), "displacement of the ball", size=11, color=BLUE, bold=True)
    f.label(P(ox - 20, 60), "opposite directions: NEGATIVE work", size=12, bold=True, color=RED)
    return f

@fig
def falling_energy():
    """A 1 kg ball dropped from 20 m (g = 10): PE + KE = 200 J at every height."""
    f = Fig("falling_energy")
    m, g, H = 1.0, 10.0, 20.0
    for k, h in enumerate((20, 15, 10, 5, 0)):
        pe = m * g * h; ke = m * g * (H - h)
        assert pe + ke == m * g * H
        x = k * 110
        f.poly([P(x, 0), P(x + 34, 0), P(x + 34, pe), P(x, pe)], fill="#90caf9", color=BLUE)
        f.poly([P(x + 40, 0), P(x + 74, 0), P(x + 74, ke), P(x + 40, ke)], fill="#ffab91", color=RED)
        f.label(P(x + 37, -18), f"height {h} m", size=11, bold=True)
        f.label(P(x + 17, pe + 6), f"{pe:g}", size=10, color=BLUE)
        f.label(P(x + 57, ke + 6), f"{ke:g}", size=10, color=RED)
    f.label(P(220, 236), "blue: potential energy (J) · red: kinetic energy (J) · total always 200 J", size=11, bold=True)
    return f

@fig
def pendulum():
    f = Fig("pendulum")
    top = P(0, 200); L = 180
    f.seg(P(-60, 200), P(60, 200), color=INK, w=4)
    for ang, lab, desc in ((-35, "P", "at rest for an instant: all potential energy"), (0, "Q", "lowest and fastest: all kinetic energy"), (35, "R", "rises to the same height: all potential again")):
        b = along(top, 270 + ang, L)
        f.seg(top, b, color=GREY if ang else INK, w=1.6, dash=None if ang == 0 else "5,4")
        blob(f, b, 12, 12, "#ffcc80", color=ORANGE)
        f.label(add(b, (0, -26)), lab, size=13, bold=True)
    f.carc(top, L, 235, 305, color=BLUE, w=1.6, dash="4,4")
    hP = L - L * math.cos(math.radians(35))
    yb = 200 - L
    f.seg(P(-160, yb + hP), P(160, yb + hP), color=RED, w=1, dash="6,4")
    f.seg(P(140, yb), P(140, yb + hP), color=RED, w=1.4); f.label(P(150, yb + hP / 2), "h", anchor="start", size=13, bold=True, color=RED)
    f.label(P(0, yb - 50), "P and R: highest, at rest for an instant (all PE) · Q: lowest, fastest (all KE)", size=11, bold=True)
    return f

@fig
def slides():
    """Three slides of the same height: without friction every child reaches the bottom at v = root(2gh)."""
    f = Fig("slides")
    h = 120
    shapes = [[P(0, h), P(160, 0)], [P(220, h), P(250, 60), P(280, 20), P(380, 0)], [P(440, h)] + [P(440 + 140 * t / 10, h * (1 - t / 10) ** 2) for t in range(1, 11)]]
    for pts in shapes:
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=BLUE, w=4)
        blob(f, pts[0], 8, 8, "#ffcc80", color=ORANGE)
    f.seg(P(-20, 0), P(600, 0), color="#8d6e63", w=2)
    f.seg(P(-20, h), P(600, h), color=RED, w=1, dash="6,4"); f.label(P(604, h - 4), "same height h", anchor="start", size=11, color=RED, bold=True)
    v = math.sqrt(2 * 9.8 * 3)
    f.label(P(290, -26), f"no friction: every child arrives with v = √(2gh) (for h = 3 m, about {v:.1f} m/s), whatever the shape or mass", size=11, bold=True)
    return f

@fig
def ramp_345():
    f = Fig("ramp_345")
    k = 6
    A, B, C = P(0, 30 * k), P(0, 0), P(40 * k, 0)
    assert abs(dist(A, C) - 50 * k) < 1e-9
    f.poly([A, B, C], fill="#ffe0b2", color=INK)
    f.right(B, 0)
    f.label(P(-10, 15 * k), "30 cm", anchor="end", size=12, bold=True)
    f.label(P(20 * k, -18), "40 cm", size=12, bold=True)
    f.label(add(mul(add(A, C), 0.5), (14, 10)), "ramp 50 cm", anchor="start", size=12, bold=True, color=RED)
    for p, n in ((A, "A"), (B, "B"), (C, "C")): f.label(add(p, (-12 if n != "C" else 10, 6 if n == "A" else -16)), n, size=12, bold=True)
    f.label(P(20 * k, -44), "mechanical advantage = L ÷ h = 50 ÷ 30 ≈ 1.67", size=12, bold=True)
    return f

@fig
def incline_effort():
    """Same height, longer ramp: smaller effort over a longer distance; effort x length = mgh is the same."""
    f = Fig("incline_effort")
    W, h = 600, 1.0   # weight 600 N, height 1 m
    for k, L in enumerate((1.0, 2.0, 4.0)):
        ox = k * 230
        if L == 1.0:
            f.seg(P(ox, 0), P(ox, 100), color=INK, w=3)
            run = 0
        else:
            run = 100 * math.sqrt(L * L - h * h) / L * L / L * (L / 2)
            run = min(180, 100 * math.sqrt(L * L - 1))
            f.poly([P(ox, 0), P(ox + run, 0), P(ox + run, 100)], fill="#ffe0b2", color=INK)
        effort = W * h / L
        assert abs(effort * L - W * h) < 1e-9
        f.label(P(ox + 60, -24), f"length {L:g} m: effort {effort:g} N", size=11, bold=True)
        f.label(P(ox + 60, -42), f"work = {effort:g} × {L:g} = {effort * L:g} J", size=10, color=GREY)
    f.label(P(300, 130), "lifting a 600 N load 1 m high", size=12, bold=True)
    return f

def lever(f, ox, oy, fulcrum_x, load_x, effort_x, load_lab, effort_lab, title, L=300):
    f.seg(P(ox, oy), P(ox + L, oy), color="#6d4c41", w=6)
    f.poly([P(ox + fulcrum_x - 14, oy - 26), P(ox + fulcrum_x + 14, oy - 26), P(ox + fulcrum_x, oy - 3)], fill="#90a4ae", color=INK)
    block(f, P(ox + load_x, oy + 18), w=34, h=30, fill="#ffcc80")
    f.label(P(ox + load_x, oy + 44), load_lab, size=10, bold=True)
    arrow(f, P(ox + effort_x, oy + 60), P(ox + effort_x, oy + 6), color=RED, w=2.4)
    f.label(P(ox + effort_x, oy + 68), effort_lab, size=10, bold=True, color=RED)
    f.label(P(ox + fulcrum_x, oy - 42), "fulcrum", size=10, color=GREY)
    f.label(P(ox + L / 2, oy - 66), title, size=11, bold=True)

@fig
def lever_parts():
    """A crowbar: load 600 N at 0.2 m from the fulcrum, effort 100 N at 1.2 m."""
    f = Fig("lever_parts")
    load, la, ea = 600, 0.2, 1.2
    effort = load * la / ea
    assert effort == 100
    k = 250
    f.seg(P(0, 0), P((la + ea) * k, 0), color="#6d4c41", w=6)
    fx = la * k
    f.poly([P(fx - 14, -26), P(fx + 14, -26), P(fx, -3)], fill="#90a4ae", color=INK)
    blob(f, P(0, 34), 34, 26, "#bdbdbd", color=INK); f.label(P(0, 30), "rock", size=11, bold=True)
    arrow(f, P(0, 4), P(0, 60), color=BLUE, w=2.4)
    arrow(f, P((la + ea) * k, 70), P((la + ea) * k, 6), color=RED, w=2.4)
    f.label(P((la + ea) * k, 78), f"effort {effort:g} N", size=11, bold=True, color=RED)
    f.label(P(-40, 70), f"load {load} N", size=11, bold=True, color=BLUE)
    for a, b, lab, y in ((0, fx, "load arm 0.2 m", -46), (fx, (la + ea) * k, "effort arm 1.2 m", -46)):
        f.seg(P(a, y + 6), P(b, y + 6), color=GREY, w=1); f.seg(P(a, y), P(a, y + 12), color=GREY, w=1); f.seg(P(b, y), P(b, y + 12), color=GREY, w=1)
        f.label(P((a + b) / 2, y - 12), lab, size=10)
    f.label(P(fx, -82), "fulcrum", size=10, color=GREY)
    f.label(P(170, -110), "100 N × 1.2 m = 600 N × 0.2 m: mechanical advantage = 1.2 ÷ 0.2 = 6", size=11, bold=True)
    return f

@fig
def lever_classes():
    f = Fig("lever_classes")
    lever(f, 0, 0, 150, 30, 280, "load", "effort", "class I: fulcrum in the middle (seesaw, scissors, crowbar)")
    lever(f, 0, -170, 20, 140, 280, "load", "effort", "class II: load in the middle (nutcracker, wheelbarrow, bottle opener)")
    lever(f, 0, -340, 20, 280, 140, "load", "effort", "class III: effort in the middle (tongs, tweezers, broom)")
    return f

@fig
def pulleys():
    f = Fig("pulleys")
    # fixed pulley
    f.seg(P(-60, 200), P(60, 200), color=INK, w=4)
    f.seg(P(0, 200), P(0, 170), color=INK, w=2)
    f.circle(P(0, 150), 20, color=INK, w=3)
    f.seg(P(-20, 150), P(-20, 40), color="#8d6e63", w=2); f.seg(P(20, 150), P(20, 70), color="#8d6e63", w=2)
    block(f, P(-20, 24), w=40, h=32, fill="#ffcc80", text="load")
    arrow(f, P(20, 90), P(20, 30), color=RED, w=2.4); f.label(P(30, 50), "pull down", anchor="start", size=10, color=RED, bold=True)
    f.label(P(0, -24), "fixed pulley: effort = load (MA 1),", size=11, bold=True)
    f.label(P(0, -40), "but you pull DOWN, which is easier", size=11, bold=True)
    # movable pulley
    ox = 300
    f.seg(P(ox - 80, 200), P(ox + 60, 200), color=INK, w=4)
    f.circle(P(ox + 20, 90), 20, color=INK, w=3)
    f.seg(P(ox, 200), P(ox, 90), color="#8d6e63", w=2); f.seg(P(ox + 40, 90), P(ox + 40, 180), color="#8d6e63", w=2)
    f.seg(P(ox + 20, 70), P(ox + 20, 50), color=INK, w=2)
    block(f, P(ox + 20, 34), w=46, h=32, fill="#ffcc80", text="200 N")
    arrow(f, P(ox + 40, 110), P(ox + 40, 160), color=RED, w=2.4); f.label(P(ox + 50, 140), "pull up 100 N", anchor="start", size=10, color=RED, bold=True)
    f.label(P(ox + 20, -24), "movable pulley: two strands share", size=11, bold=True)
    f.label(P(ox + 20, -40), "the load, effort = half (MA 2)", size=11, bold=True)
    return f

@fig
def ex9_seesaw():
    f = Fig("ex9_seesaw")
    child, adult = 1.0, 2.0
    dc, da = 2.0, 1.0
    assert child * dc == adult * da
    k = 110
    f.seg(P(-dc * k - 20, 0), P(da * k + 120, 0), color="#6d4c41", w=6)
    f.poly([P(-16, -30), P(16, -30), P(0, -3)], fill="#90a4ae", color=INK)
    blob(f, P(-dc * k, 26), 14, 20, "#90caf9", color=BLUE); f.label(P(-dc * k, 56), "child (weight W)", size=11, bold=True, color=BLUE)
    blob(f, P(da * k, 32), 20, 28, "#ffab91", color=RED); f.label(P(da * k, 70), "adult (weight 2W)", size=11, bold=True, color=RED)
    for a, b, lab in ((-dc * k, 0, "2d"), (0, da * k, "d")):
        f.seg(P(a, -46), P(b, -46), color=GREY, w=1); f.seg(P(a, -52), P(a, -40), color=GREY, w=1); f.seg(P(b, -52), P(b, -40), color=GREY, w=1)
        f.label(P((a + b) / 2, -64), lab, size=12, bold=True)
    f.label(P(0, -92), "W × 2d = 2W × d: balanced", size=12, bold=True)
    return f

FX = [(0, 0), (1, 50), (3, 50), (4, 0)]

@fig
def ex11_force():
    f = Fig("ex11_force")
    T = axes(f, 0, 0, 320, 180, 4, 60, 1, 10, "displacement (m)", "force (N)")
    shade(f, T, FX, "#c8e6c9"); plot(f, T, FX, GREEN)
    assert area(FX) == 150
    f.label(T(2, 25), "area = 25 + 100 + 25 = 150 J", size=12, bold=True)
    return f

CAR = [(0, 35), (1, 35), (3, 0)]

@fig
def ex13_car():
    f = Fig("ex13_car")
    T = axes(f, 0, 0, 300, 180, 3, 40, 1, 5, "time (s)", "speed (m/s)")
    plot(f, T, CAR, BLUE)
    for (t, v), n in zip(CAR, "ABC"): f.label(add(T(t, v), (8, 8)), n, anchor="start", size=13, bold=True, color=RED)
    ke = 0.5 * 1000 * 35 ** 2; assert ke == 612500
    return f

PE_TRACK = [(0, 28), (0.5, 30), (1.2, 12), (1.7, 7), (2.5, 18), (3.0, 19), (3.6, 13), (4.2, 11), (4.9, 20), (5.4, 30), (6.0, 41)]

@fig
def ex14_pe():
    f = Fig("ex14_pe")
    T = axes(f, 0, 0, 340, 200, 6, 45, 1, 10, "displacement (m)", "potential energy (J)")
    def smooth(pts, n=8):
        out = []
        for i in range(len(pts) - 1):
            p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
            for s in range(n):
                t = s / n
                out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
        return out + [pts[-1]]
    plot(f, T, smooth(PE_TRACK), BLUE, dots=False)
    f.seg(T(0, 30), T(6, 30), color=RED, w=1.4, dash="6,4"); f.label(add(T(6, 30), (6, -4)), "total energy 30 J", anchor="start", size=10, color=RED, bold=True)
    for (x, y), n in (((0.5, 30), "O"), ((4.9, 20), "P"), ((5.4, 30), "Q"), ((6.0, 41), "R")):
        f.dot(T(x, y), color=INK); f.label(add(T(x, y), (-10, 8)), n, size=12, bold=True)
    f.seg(T(4.9, 20), T(4.9, 30), color=GREEN, w=2); f.label(add(T(4.9, 25), (-6, 0)), "KE 10 J", anchor="end", size=10, color=GREEN, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
