"""Figures for class 9 science Ch 6, How forces affect motion. Force arrows are drawn with length proportional to the
force (asserted), net forces are computed from the arrows, and every graph is plotted from the numbers in this script:
the acceleration-mass curve is a = 5 N / m and the matching force-mass line is flat at 5 N (asserted); the velocity-time
graphs use the worked examples' values (slopes asserted)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE
from class9_science_3 import axes
from class9_science_4 import plot

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

K = 9.0   # pixels per newton

def block(f, c, w=60, h=40, fill="#ffe0b2", text=""):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill, color=INK)
    if text: f.label(add(c, (0, -4)), text, size=11, bold=True)

def force(f, start, newtons, direction, col=RED, lab=None, above=True, size=11):
    """Arrow whose length is newtons * K, pointing 'direction' degrees."""
    end = along(start, direction, newtons * K)
    assert abs(dist(start, end) - newtons * K) < 1e-9
    arrow(f, start, end, color=col, w=2.6)
    if lab:
        m = mul(add(start, end), 0.5)
        f.label(add(m, (0, 10 if above else -22)), lab, size=size, color=col, bold=True)
    return end

CASES = [((10, 0), (6, 0)), ((10, 0), (6, 180)), ((10, 180), (6, 0))]

@fig
def net_force():
    """Two forces of 10 N and 6 N on a block: same way (16 N right), opposite (4 N right), opposite (4 N left)."""
    f = Fig("net_force")
    for k, ((F1, d1), (F2, d2)) in enumerate(CASES):
        y = -k * 110
        c = P(0, y); block(f, c)
        net = F1 * math.cos(math.radians(d1)) + F2 * math.cos(math.radians(d2))
        for F, d, col in ((F1, d1, RED), (F2, d2, BLUE)):
            off = 8 if col == RED else -8
            st = P(30, y + off) if d == 0 else P(-30, y + off)
            force(f, st, F, d, col, f"{F} N", above=(col == RED))
        assert net in (16, 4, -4)
        f.label(P(240, y - 4), f"net force = {abs(net):g} N to the {'right' if net > 0 else 'left'}", anchor="start", size=12, bold=True)
        nx = 300 if net > 0 else 300 + abs(net) * K
        force(f, P(nx, y - 26), abs(net), 0 if net > 0 else 180, INK)
    return f

@fig
def forces_on_box():
    f = Fig("forces_on_box")
    f.seg(P(-150, -30), P(150, -30), color="#8d6e63", w=3)
    block(f, P(0, 0), w=100, h=60, fill="#d7ccc8", text="box")
    force(f, P(50, 0), 12, 0, RED, "push by hand")
    force(f, P(-50, -24), 8, 180, BLUE, "friction", above=False)
    force(f, P(0, -30), 10, 270, GREEN); f.label(P(10, -110), "weight (Earth's pull)", anchor="start", size=11, color=GREEN, bold=True)
    force(f, P(0, 30), 10, 90, PURPLE); f.label(P(10, 116), "push of the floor (normal force)", anchor="start", size=11, color=PURPLE, bold=True)
    f.label(P(0, -150), "up and down balance; push (12 N) > friction (8 N) → net 4 N forward", size=11, bold=True)
    assert 12 - 8 == 4
    return f

SURFACES = [("wooden table", 38), ("laminated table", 62), ("polished marble", 95)]

@fig
def coin_slide():
    """Our own sample results: same flick, the coins slide further where friction is smaller."""
    f = Fig("coin_slide")
    for k, (name, cm) in enumerate(SURFACES):
        y = -k * 46
        f.poly([P(0, y), P(cm * 4, y), P(cm * 4, y + 28), P(0, y + 28)], fill=["#d7ccc8", "#ffe0b2", "#e3f2fd"][k], color=INK)
        f.label(P(-8, y + 10), name, anchor="end", size=11, bold=True)
        f.label(P(cm * 4 + 8, y + 10), f"{cm} cm", anchor="start", size=11)
    assert [c for _, c in SURFACES] == sorted(c for _, c in SURFACES)
    f.label(P(190, 50), "distance slid by the coin stack (same stretch of rubber band)", size=11, color=GREY)
    f.label(P(190, -120), "smoother surface → less friction → slows more gently → slides further", size=11, bold=True)
    return f

@fig
def first_law_graphs():
    f = Fig("first_law_graphs")
    specs = [("position", [(0, 3), (6, 3)], "at rest: position constant"), ("velocity", [(0, 0), (6, 0)], "at rest: velocity zero"),
             ("position", [(0, 0), (6, 5)], "steady motion: straight line"), ("velocity", [(0, 3), (6, 3)], "steady motion: velocity constant")]
    for k, (yl, pts, title) in enumerate(specs):
        ox = (k % 2) * 260; oy = -(k // 2) * 200
        T = axes(f, ox, oy, 180, 120, 6, 6, 1, 1, "time", yl, size=8)
        plot(f, T, pts, BLUE if k < 2 else RED, dots=False)
        f.label(P(ox + 90, oy + 150), title, size=11, bold=True, color=BLUE if k < 2 else RED)
    return f

@fig
def second_law():
    """a is proportional to F (fixed 2 kg mass) and to 1/m (fixed 6 N force)."""
    f = Fig("second_law")
    T = axes(f, 0, 0, 220, 170, 10, 5, 2, 1, "net force (N)", "acceleration (m/s²)")
    pts = [(F, F / 2) for F in range(0, 11, 2)]
    plot(f, T, pts, BLUE)
    assert all(abs(a * 2 - F) < 1e-9 for F, a in pts)
    f.label(P(110, 200), "same mass (2 kg): double the force → double a", size=11, bold=True, color=BLUE)
    T2 = axes(f, 320, 0, 220, 170, 6, 6, 1, 1, "mass (kg)", "acceleration (m/s²)")
    curve = [(m / 4, 6 / (m / 4)) for m in range(4, 25)]
    plot(f, T2, curve, RED, dots=False)
    for m in (1, 2, 3, 6): f.dot(T2(m, 6 / m), color=RED)
    f.label(P(430, 200), "same force (6 N): double the mass → half a", size=11, bold=True, color=RED)
    return f

@fig
def car_vt():
    """The sports car: 0 to 10 m/s in 5 s, steady for 5 s, back to 0 in 5 s; mass 1500 kg."""
    f = Fig("car_vt")
    pts = [(0, 0), (5, 10), (10, 10), (15, 0)]
    T = axes(f, 0, 0, 330, 180, 15, 12, 5, 2, "time (s)", "velocity (m/s)")
    plot(f, T, pts, BLUE)
    m = 1500
    forces = []
    for (t1, v1), (t2, v2) in zip(pts, pts[1:]):
        a = (v2 - v1) / (t2 - t1); forces.append(m * a)
    assert forces == [3000, 0, -3000]
    f.label(P(165, -62), "0–5 s: a = +2 m/s², F = +3000 N", size=11, bold=True, color=GREEN)
    f.label(P(165, -80), "5–10 s: a = 0, F = 0", size=11, bold=True, color=GREY)
    f.label(P(165, -98), "10–15 s: a = −2 m/s², F = −3000 N (backwards)", size=11, bold=True, color=RED)
    return f

@fig
def stopping_time():
    """Same ball (0.16 kg) stopped from 30 m/s: stopping over a longer time needs a much smaller force."""
    f = Fig("stopping_time")
    m, u = 0.16, 30
    rows = [("hands held stiff: stops in 0.01 s", 0.01), ("hands pulled back: stops in 0.1 s", 0.1)]
    for k, (lab, t) in enumerate(rows):
        F = m * u / t; y = -k * 50
        w = F * 0.6
        f.poly([P(0, y), P(w, y), P(w, y + 28), P(0, y + 28)], fill=[RED, GREEN][k], color=INK)
        f.label(P(-8, y + 10), lab, anchor="end", size=11, bold=True)
        f.label(P(w + 8, y + 10), f"force ≈ {F:g} N", anchor="start", size=11)
    assert abs(m * u / 0.01 - 480) < 1e-9 and abs(m * u / 0.1 - 48) < 1e-9
    return f

@fig
def third_law_pairs():
    f = Fig("third_law_pairs")
    # walking
    f.seg(P(-60, 0), P(60, 0), color="#8d6e63", w=3)
    f.poly([P(-20, 4), P(20, 4), P(24, 20), P(-14, 22)], fill="#455a64", color=INK)
    force(f, P(-10, -10), 6, 180, BLUE); f.label(P(-40, -30), "foot pushes ground back", size=10, color=BLUE)
    force(f, P(10, 30), 6, 0, RED); f.label(P(40, 46), "ground pushes foot forward", size=10, color=RED)
    f.label(P(0, -60), "walking", size=12, bold=True)
    # canoe
    ox = 260
    f.poly([P(ox - 70, 10), P(ox + 70, 10), P(ox + 50, -6), P(ox - 50, -6)], fill="#a1887f", color=INK)
    f.seg(P(ox - 20, 40), P(ox - 40, -30), color="#6d4c41", w=4)
    f.poly([P(ox + 200, -6), P(ox - 200, -6)], fill="#bbdefb", color="#90caf9")
    force(f, P(ox - 45, -24), 6, 180, BLUE); f.label(P(ox - 72, -44), "paddle pushes water back", size=10, color=BLUE)
    force(f, P(ox + 20, 26), 6, 0, RED); f.label(P(ox + 48, 42), "water pushes canoe forward", size=10, color=RED)
    f.label(P(ox, -60), "rowing", size=12, bold=True)
    # rocket
    ox = 520
    f.poly([P(ox - 14, -20), P(ox + 14, -20), P(ox + 14, 60), P(ox, 84), P(ox - 14, 60)], fill="#eceff1", color=INK)
    force(f, P(ox, -26), 6, 270, BLUE); f.label(P(ox + 12, -60), "rocket pushes gas down", anchor="start", size=10, color=BLUE)
    force(f, P(ox, 90), 6, 90, RED); f.label(P(ox + 12, 130), "gas pushes rocket up", anchor="start", size=10, color=RED)
    f.label(P(ox, -90), "rocket", size=12, bold=True)
    f.label(P(260, -110), "each pair: equal size, opposite directions, acting on two DIFFERENT objects", size=11, bold=True)
    return f

@fig
def spring_balances():
    f = Fig("spring_balances")
    for k, x in enumerate((0, 180)):
        f.poly(rrect(x, -14, x + 150, 14, 8), fill="#fff8e1", color=INK)
        for i in range(11): f.seg(P(x + 20 + i * 11, -8), P(x + 20 + i * 11, -2 if i % 5 else 4), color=GREY, w=1)
        f.poly([P(x + 20 + 6 * 11 - 3, -14), P(x + 20 + 6 * 11 + 3, -14), P(x + 20 + 6 * 11, 0)], fill=RED, color=RED)
        f.label(P(x + 75, 24), "reads 6 N", size=11, bold=True, color=RED)
    f.seg(P(150, 0), P(180, 0), color=INK, w=3)
    f.poly([P(-30, -40), P(-10, -40), P(-10, 40), P(-30, 40)], fill="#9e9e9e", color=INK); f.seg(P(-10, 0), P(0, 0), color=INK, w=3)
    force(f, P(330, 0), 6, 0, BLUE, "pull 6 N")
    f.label(P(170, -40), "hooked together and pulled: both always show the same reading", size=11)
    return f

@fig
def two_boxes():
    f = Fig("two_boxes")
    f.seg(P(-120, -22), P(260, -22), color="#8d6e63", w=3)
    block(f, P(-60, 0), w=80, h=44, fill="#e3f2fd", text="box 2 (m₂)")
    block(f, P(120, 0), w=80, h=44, fill="#ffe0b2", text="box 1 (m₁)")
    f.seg(P(-20, 0), P(80, 0), color=INK, w=2)
    force(f, P(-20, 8), 3, 0, PURPLE, "T", size=12); force(f, P(80, 8), 3, 180, PURPLE, "T", size=12)
    force(f, P(160, 0), 8, 0, RED, "F (pull)")
    f.label(P(70, -50), "whole system: a = F ÷ (m₁ + m₂); the two T's are inside the system and cancel out", size=11, bold=True)
    return f

@fig
def ex6_graphs():
    f = Fig("ex6_graphs")
    shapes = {"A": [(0, 0), (6, 5)], "B": [(0, 3.5), (6, 3.5)], "C": [(t / 2, (t / 2) ** 2 * 5 / 36) for t in range(13)], "D": [(0, 5), (6, 0)]}
    for k, (name, pts) in enumerate(shapes.items()):
        ox = k * 200
        T = axes(f, ox, 0, 140, 110, 6, 6, 6, 6, "time", "position", size=8)
        plot(f, T, pts, BLUE, dots=False)
        f.label(P(ox + 70, -60), f"object {name}", size=12, bold=True)
    return f

@fig
def ex10_graphs():
    """a = F/m with F = 5 N: a falls as m rises; the force-mass graph is a flat line at 5 N."""
    f = Fig("ex10_graphs")
    F = 5.0
    T = axes(f, 0, 0, 260, 180, 5, 10, 1, 2.5, "mass (kg)", "acceleration (m/s²)")
    curve = [(m / 10, F / (m / 10)) for m in range(5, 51)]
    plot(f, T, curve, BLUE, dots=False)
    for m, a in ((0.5, 10), (1, 5), (2, 2.5)):
        assert abs(m * a - F) < 1e-9; f.dot(T(m, a), color=BLUE)
    f.label(P(130, 210), "given: acceleration against mass", size=11, bold=True, color=BLUE)
    T2 = axes(f, 360, 0, 260, 180, 5, 10, 1, 2, "mass (kg)", "force (N)")
    plot(f, T2, [(0.5, 5), (5, 5)], RED, dots=False)
    for m in (0.5, 1, 2, 4): f.dot(T2(m, F), color=RED)
    f.label(P(490, 210), "answer: force = m × a = 5 N for every mass", size=11, bold=True, color=RED)
    return f

@fig
def ex11_vt():
    f = Fig("ex11_vt")
    T = axes(f, 0, 0, 260, 200, 8, 30, 2, 5, "time (s)", "velocity (m/s)")
    pts = [(0, 10), (4, 20), (8, 30)]
    plot(f, T, pts, BLUE)
    a = (30 - 10) / 8; assert a == 2.5 and 10 * a == 25
    f.seg(T(4, 20), T(8, 20), color=RED, w=1.4, dash="4,3"); f.seg(T(8, 20), T(8, 30), color=RED, w=1.4, dash="4,3")
    f.label(add(T(6, 20), (0, -16)), "4 s", size=10, color=RED); f.label(add(T(8, 25), (8, 0)), "10 m/s", anchor="start", size=10, color=RED)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
