"""Figures for class 8 science Ch 5, Exploring Forces. Force arrows are drawn from a direction table and the
pictures assert what they show: friction points against the motion (`friction_dir`); ring magnets float only when
like poles face (`floats`); charges repel when alike (`charge_force`); gravity points down at every point of a
vertical throw; the spring-balance pointer sits at the reading it is labelled with (least count 1 N / 5 = 0.2 N);
a floating object's weight equals the weight of water it pushes aside, so the deepest-dipping block is heaviest
(Q10, option (ii))."""
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "5")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLUE, GREEN, BOX, WATER, WOOD, GREY = "#e53935", "#1e88e5", "#43a047", "#ffcc80", "#bbdefb", "#d7a86e", "#90a4ae"

def arrow(f, a, b, color=RED, w=2.4, head=9):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def rect(f, x0, y0, x1, y1, fill=BOX, color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)

@fig
def push_pull_lift():
    """Fig 5.1 idea: a box pushed, pulled and lifted; each force arrow touches the box and points the stated way."""
    f = Fig("push_pull_lift")
    cases = [("push", 0), ("pull", 0), ("lift (pull up)", 90)]
    for i, (name, ang) in enumerate(cases):
        ox = i * 230
        f.seg(P(ox - 90, 0), P(ox + 90, 0), color=GREY, w=2)
        y0 = 0 if ang == 0 else 40
        rect(f, ox - 35, y0, ox + 35, y0 + 60)
        if name == "push":
            arrow(f, P(ox - 95, y0 + 30), P(ox - 37, y0 + 30)); f.label(P(ox - 70, y0 + 48), "hand pushes", size=11)
        elif name == "pull":
            f.seg(P(ox + 35, y0 + 30), P(ox + 60, y0 + 30), color=INK, w=1.6)
            arrow(f, P(ox + 60, y0 + 30), P(ox + 105, y0 + 30)); f.label(P(ox + 80, y0 + 48), "rope pulls", size=11)
        else:
            arrow(f, P(ox, y0 + 62), P(ox, y0 + 115)); f.label(P(ox + 12, y0 + 95), "hands lift", anchor="start", size=11)
        f.label(P(ox, -22), f"({'abc'[i]}) {name}", size=13, bold=True)
    return f

@fig
def four_effects():
    """What a force can do: start, change speed, change direction, change shape (before grey, after colour)."""
    f = Fig("four_effects")
    W = 200
    # (a) start moving: ball at rest, kicked, moves
    ox = 0
    f.circle(P(ox - 40, 20), 16, color=GREY, w=2); f.label(P(ox - 40, 50), "at rest", size=11)
    arrow(f, P(ox - 10, 20), P(ox + 40, 20), color=GREEN); f.circle(P(ox + 62, 20), 16, color=INK, w=2)
    f.label(P(ox + 10, -20), "(a) starts it moving", size=12, bold=True)
    # (b) speed change: long arrow then short arrow
    ox = W * 1.15
    arrow(f, P(ox - 70, 40), P(ox + 30, 40), color=GREEN); f.label(P(ox - 20, 55), "fast", size=11)
    arrow(f, P(ox - 70, 5), P(ox - 30, 5), color=GREEN); f.label(P(ox - 50, 20), "slower after braking", anchor="start", size=11)
    f.label(P(ox, -20), "(b) changes speed", size=12, bold=True)
    # (c) direction change: ball path bends at a bat
    ox = W * 2.3
    a, b, c = P(ox - 70, 50), P(ox, 0), P(ox + 70, 55)
    arrow(f, a, b, color=GREEN); arrow(f, b, c, color=BLUE)
    f.seg(P(ox - 12, -8), P(ox + 12, -8), color=WOOD, w=6); f.label(P(ox + 20, -6), "bat", anchor="start", size=11)
    assert abs(dirto(a, b) - dirto(b, c)) > 30
    f.label(P(ox, -30), "(c) changes direction", size=12, bold=True)
    # (d) shape change: balloon round then squashed
    ox = W * 3.45
    f.circle(P(ox - 45, 25), 22, color=RED, w=2)
    pts = [P(ox + 40 + 32 * math.cos(math.radians(t)), 25 + 14 * math.sin(math.radians(t))) for t in range(0, 360, 15)]
    f.poly(pts, fill="#ffcdd2", color=RED)
    arrow(f, P(ox + 40, 70), P(ox + 40, 42), color=INK, w=2)
    f.label(P(ox, -20), "(d) changes shape", size=12, bold=True)
    return f

def friction_dir(motion_dir):
    return (motion_dir + 180) % 360

@fig
def friction_surfaces():
    """Fig 5.5 / 5.6 idea: a box sliding right; friction points left; the zoomed bumps of the two surfaces interlock."""
    f = Fig("friction_surfaces")
    f.seg(P(-40, 0), P(220, 0), color=INK, w=2)
    rect(f, 20, 0, 100, 50)
    motion = 0
    arrow(f, P(110, 25), along(P(110, 25), motion, 55), color=GREEN); f.label(P(140, 38), "motion", size=11)
    fr = friction_dir(motion)
    arrow(f, P(60, 4), along(P(60, 4), fr, 60), color=RED); f.label(P(25, -14), "friction", size=11, color=RED)
    assert abs(((fr - motion) % 360) - 180) < 1e-9
    # magnified view
    ox = 330
    import random
    rnd = random.Random(5)
    top = [P(ox + x, 30 + (8 if x % 20 == 0 else 0) + rnd.randint(0, 4)) for x in range(0, 181, 10)]
    bot = [P(ox + x, 30 - (8 if x % 20 == 10 else 0) - rnd.randint(0, 4)) for x in range(0, 181, 10)]
    f.poly([P(ox, 80)] + [P(p[0], p[1] - 4) for p in top] + [P(ox + 180, 80)], fill=BOX)
    f.poly([P(ox, -20)] + [P(p[0], p[1] + 4) for p in bot] + [P(ox + 180, -20)], fill="#cfd8dc")
    f.label(P(ox + 90, 92), "magnified: tiny bumps lock into each other", size=11)
    f.label(P(ox + 90, 55), "box's surface", size=11); f.label(P(ox + 90, -5), "floor's surface", size=11)
    return f

def floats(lower_top_pole, upper_bottom_pole):
    """The upper ring magnet floats when the faces that meet are like poles (they repel)."""
    return lower_top_pole == upper_bottom_pole

@fig
def ring_magnets():
    f = Fig("ring_magnets")
    for i, (low, up) in enumerate([(("S", "N"), ("N", "S")), (("S", "N"), ("S", "N"))]):
        ox = i * 220
        f.poly([P(ox - 70, 0), P(ox + 70, 0), P(ox + 70, 10), P(ox - 70, 10)], fill=WOOD)
        f.poly([P(ox - 4, 10), P(ox + 4, 10), P(ox + 4, 200), P(ox - 4, 200)], fill="#bcaaa4")
        def ring(y, poles):
            bottom, top = poles
            f.poly([P(ox - 40, y), P(ox + 40, y), P(ox + 40, y + 15), P(ox - 40, y + 15)], fill=RED if bottom == "N" else BLUE)
            f.poly([P(ox - 40, y + 15), P(ox + 40, y + 15), P(ox + 40, y + 30), P(ox - 40, y + 30)], fill=RED if top == "N" else BLUE)
            f.label(P(ox - 52, y + 7), bottom, size=11, bold=True); f.label(P(ox - 52, y + 22), top, size=11, bold=True)
        ring(10, low)
        fl = floats(low[1], up[0])
        ring(100 if fl else 40, up)
        f.label(P(ox, -20), "like poles face: it floats" if fl else "unlike poles face: they stick", size=12, bold=True)
        if fl:
            arrow(f, P(ox + 55, 60), P(ox + 55, 98), color=GREEN, w=2); f.label(P(ox + 62, 78), "push up", anchor="start", size=11)
    assert floats("N", "N") and not floats("N", "S")
    return f

def charge_force(a, b):
    return "repel" if a == b else "attract"

@fig
def balloons():
    f = Fig("balloons")
    def balloon(c, sign):
        pts = [P(c[0] + 26 * math.cos(math.radians(t)), c[1] + 34 * math.sin(math.radians(t))) for t in range(0, 360, 15)]
        f.poly(pts, fill="#ffcdd2", color=RED)
        for dx, dy in ((-10, 8), (8, -6), (-4, -14), (10, 14)):
            f.label(P(c[0] + dx, c[1] + dy), sign, size=12, bold=True, color=BLUE if sign == "−" else RED)
    # (a) two rubbed balloons hanging, pushed apart
    for sx in (-1, 1):
        top = P(sx * 20, 170); c = P(sx * 55, 70)
        f.seg(top, P(c[0], c[1] + 34), color=GREY, w=1.4); balloon(c, "−")
    f.seg(P(-60, 170), P(60, 170), color=INK, w=3)
    assert charge_force("−", "−") == "repel"
    arrow(f, P(-40, 22), P(-85, 22), color=GREEN, w=2); arrow(f, P(40, 22), P(85, 22), color=GREEN, w=2)
    f.label(P(0, 0), "(a) both rubbed: like charges repel", size=12, bold=True)
    f.label(P(0, 22), "pushed apart", size=10, color=GREEN)
    # (b) balloon and the wool cloth attract
    ox = 300
    f.seg(P(ox, 170), P(ox, 104), color=GREY, w=1.4); balloon(P(ox, 70), "−")
    f.poly([P(ox + 70, 40), P(ox + 120, 40), P(ox + 120, 100), P(ox + 70, 100)], fill="#fff59d")
    for dx, dy in ((80, 55), (100, 85), (110, 50)):
        f.label(P(ox + dx, dy), "+", size=12, bold=True, color=RED)
    f.label(P(ox + 95, 112), "wool cloth", size=10)
    assert charge_force("−", "+") == "attract"
    arrow(f, P(ox + 30, 70), P(ox + 62, 70), color=GREEN, w=2)
    f.label(P(ox + 40, 0), "(b) balloon and cloth: unlike charges attract", size=12, bold=True)
    return f

@fig
def vertical_throw():
    """A ball thrown straight up: velocity arrow (green) shrinks to zero at the top then grows downward;
    gravity (red) points down at every stage."""
    f = Fig("vertical_throw")
    stages = [("going up", 1, 40), ("at the top", 0, 0), ("coming down", -1, 40)]
    for i, (name, sgn, v) in enumerate(stages):
        ox = i * 170; y = 120 if sgn == 0 else 70
        f.seg(P(ox - 60, 0), P(ox + 60, 0), color=GREY, w=2)
        f.circle(P(ox, y), 12, color=INK, w=2)
        if v:
            arrow(f, P(ox - 30, y), P(ox - 30, y + sgn * v), color=GREEN, w=2)
            f.label(P(ox - 38, y + sgn * v / 2), "motion", anchor="end", size=10, color=GREEN)
        else:
            f.label(P(ox - 22, y + 18), "stops for a moment", anchor="end", size=10, color=GREEN)
        g_end = P(ox + 25, y - 45)
        assert abs(dirto(P(ox + 25, y), g_end) - 270) < 1e-9
        arrow(f, P(ox + 25, y), g_end, color=RED, w=2)
        f.label(P(ox + 32, y - 25), "gravity", anchor="start", size=10, color=RED)
        f.label(P(ox, -20), name, size=12, bold=True)
    return f

@fig
def spring_balance():
    """Fig 5.13 idea: 0-10 N scale, big marks every 1 N, 5 small divisions in each; pointer at 3.4 N."""
    f = Fig("spring_balance")
    top, per_N, rng, divs = 300, 26, 10, 5
    reading = Fr(17, 5)
    least = Fr(1, divs)
    assert least == Fr(1, 5) and (reading / least).denominator == 1
    f.poly([P(-40, top + 20), P(40, top + 20), P(40, top - rng * per_N - 20), P(-40, top - rng * per_N - 20)], fill="#eceff1")
    f.seg(P(0, top + 20), P(0, top + 45), color=INK, w=2); f.circle(P(0, top + 52), 7, color=INK, w=2)
    for k in range(rng * divs + 1):
        y = top - k * per_N / divs
        big = k % divs == 0
        f.seg(P(10, y), P(10 + (16 if big else 8), y), color=INK, w=1.6 if big else 1)
        if big: f.label(P(32, y), f"{k // divs}", anchor="start", size=11)
    f.label(P(55, top + 12), "newton (N)", anchor="start", size=11)
    py = top - float(reading) * per_N
    f.poly([P(-8, py - 4), P(8, py), P(-8, py + 4)], fill=RED, color=RED)
    f.label(P(-50, py), f"pointer: {float(reading)} N", anchor="end", size=11, color=RED)
    # hook and load
    bot = top - rng * per_N - 20
    f.seg(P(0, bot), P(0, bot - 20), color=INK, w=2)
    rect(f, -22, bot - 60, 22, bot - 20)
    f.label(P(0, bot - 78), "object", size=11)
    f.label(P(100, top - 5 * per_N - 30), "1 N = 5 small divisions", anchor="start", size=11, bold=True)
    f.label(P(100, top - 5 * per_N - 50), "1 division = 1 N ÷ 5 = 0.2 N", anchor="start", size=11, bold=True)
    return f

@fig
def planets():
    """Weight of a 1 kg mass on Earth, Moon, Mars, Venus and Jupiter (bars to scale); mass stays 1 kg."""
    f = Fig("planets")
    data = [("Earth", 10), ("Moon", 1.6), ("Mars", 3.8), ("Venus", 9), ("Jupiter", 25.4)]
    k = 7
    for i, (name, w) in enumerate(data):
        x = i * 80
        f.poly([P(x - 22, 0), P(x + 22, 0), P(x + 22, w * k), P(x - 22, w * k)], fill="#90caf9" if name != "Earth" else "#a5d6a7")
        f.label(P(x, w * k + 12), f"{w} N", size=11, bold=True)
        f.label(P(x, -14), name, size=11)
        f.label(P(x, -30), "1 kg", size=10, color=GREY)
    f.seg(P(-40, 0), P(360, 0), color=INK, w=2)
    f.label(P(160, -50), "same mass (1 kg) everywhere; weight depends on the pull of the planet or Moon", size=11)
    assert abs(10 / 1.6 - 6) < 0.3
    return f

@fig
def float_sink():
    """In water: weight (red, down) and upthrust (blue, up). Coin: weight > upthrust, sinks. Block: equal, floats."""
    f = Fig("float_sink")
    for i, (name, w, u, depth) in enumerate([("coin sinks", 40, 10, None), ("wooden block floats", 50, 50, 30)]):
        ox = i * 240
        f.poly([P(ox - 80, 0), P(ox + 80, 0), P(ox + 80, 120), P(ox - 80, 120)], fill=WATER, color=WATER)
        f.seg(P(ox - 80, 150), P(ox - 80, 0)); f.seg(P(ox + 80, 150), P(ox + 80, 0)); f.seg(P(ox - 80, 0), P(ox + 80, 0))
        if depth is None:
            c = P(ox, 6); rect(f, ox - 12, 0, ox + 12, 5, fill="#ffd54f")
            arrow(f, P(ox + 30, 40), P(ox + 30, 40 - w), color=RED, w=2); f.label(P(ox + 38, 22), "weight", anchor="start", size=10, color=RED)
            arrow(f, P(ox - 30, 20), P(ox - 30, 20 + u), color=BLUE, w=2); f.label(P(ox - 38, 30), "upthrust", anchor="end", size=10, color=BLUE)
            assert w > u
        else:
            rect(f, ox - 30, 120 - depth, ox + 30, 120 - depth + 50, fill=WOOD)
            arrow(f, P(ox, 120 - depth + 25), P(ox, 120 - depth + 25 - w), color=RED, w=2); f.label(P(ox + 8, 120 - depth - 15), "weight", anchor="start", size=10, color=RED)
            arrow(f, P(ox - 50, 60), P(ox - 50, 60 + u), color=BLUE, w=2); f.label(P(ox - 50, 60 + u + 12), "upthrust", anchor="middle", size=10, color=BLUE)
            assert w == u
        f.label(P(ox, -20), name, size=12, bold=True)
    return f

def q10_depths():
    return {1: 60, 2: 40, 3: 22}   # how deep each same-size block sits in the water (from Fig 5.17)

@fig
def q10_blocks():
    f = Fig("q10_blocks")
    d = q10_depths()
    for i in (1, 2, 3):
        ox = (i - 1) * 160
        f.poly([P(ox - 50, 0), P(ox + 50, 0), P(ox + 50, 80), P(ox - 50, 80)], fill=WATER, color=WATER)
        f.seg(P(ox - 50, 110), P(ox - 50, 0)); f.seg(P(ox + 50, 110), P(ox + 50, 0)); f.seg(P(ox - 50, 0), P(ox + 50, 0))
        rect(f, ox - 25, 80 - d[i], ox + 25, 80 - d[i] + 75, fill="#e0e0e0")
        f.label(P(ox, 80 - d[i] + 90), str(i), size=14, bold=True)
    # floating: weight = upthrust = weight of water displaced, proportional to depth (same base)
    order = sorted(d, key=lambda k: -d[k])
    assert order == [1, 2, 3]   # w1 > w2 > w3, option (ii)
    return f

@fig
def ramp():
    """Fig 5.16 idea: ball released at P rolls down a slope and stops at A on the flat."""
    f = Fig("ramp")
    Ptop, foot, A, end = P(0, 120), P(120, 0), P(300, 0), P(420, 0)
    f.poly([P(0, 0), Ptop, foot], fill="#d7ccc8")
    f.seg(foot, end, color=INK, w=2)
    f.circle(P(Ptop[0] + 12, Ptop[1] + 4), 10, color=INK, w=2); f.label(P(-12, Ptop[1] + 6), "P", size=14, bold=True)
    f.dot(A); f.label(P(A[0], -16), "A", size=14, bold=True)
    f.seg(P(foot[0] + 10, 12), P(A[0] - 10, 12), color=GREY, w=1.4, dash="5,4")
    arrow(f, P(A[0] - 40, 12), P(A[0] - 12, 12), color=GREY, w=1.4, head=6)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
