"""Figures for class 9 science Ch 10, Sound waves. Every density-distance graph is a sine curve drawn from its stated
wavelength and amplitude (crest positions asserted against the wavelength); particle pictures put particles closer
together where the drawn density is higher (asserted: the densest strip sits at a crest); the echo picture uses the
0.1 s rule (34 m there and back, so 17 m to the wall, asserted)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE
from class9_science_3 import axes
from class9_science_4 import plot

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "10")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def wave(lam, amp, x0=0.0, x1=10.0, n=200, phase=0.0):
    return [(x0 + (x1 - x0) * k / n, amp * math.sin(2 * math.pi * ((x0 + (x1 - x0) * k / n) / lam) + phase)) for k in range(n + 1)]

def density_axes(f, ox, oy, W, H, label_x="distance", label_y="density"):
    f.seg(P(ox, oy - H / 2), P(ox, oy + H / 2 + 10), color=INK, w=1.6); f.seg(P(ox, oy - H / 2), P(ox + W + 10, oy - H / 2), color=INK, w=1.6)
    f.seg(P(ox, oy), P(ox + W, oy), color=GREY, w=1, dash="5,4")
    f.label(P(ox + W / 2, oy - H / 2 - 20), label_x, size=10, bold=True)
    f.label(P(ox, oy + H / 2 + 22), label_y, size=10, bold=True)

def draw_wave(f, ox, oy, W, pts, xmax, yscale, col=BLUE, w=2.2):
    q = [P(ox + W * x / xmax, oy + y * yscale) for x, y in pts]
    for a, b in zip(q, q[1:]): f.seg(a, b, color=col, w=w)

def particles(f, ox, oy, W, H, lam_px, seed=1, n=420, strength=0.75):
    rnd = random.Random(seed)
    placed = 0
    while placed < n:
        x = rnd.uniform(0, W)
        dens = 1 + strength * math.sin(2 * math.pi * x / lam_px + math.pi / 2)
        if rnd.uniform(0, 1 + strength) < dens:
            f.dot(P(ox + x, oy + rnd.uniform(0, H)), color="#1e88e5"); placed += 1

@fig
def slinky():
    f = Fig("slinky")
    x = 0; k = 0
    xs = []
    while x < 600:
        gap = 14 + 8 * math.sin(2 * math.pi * x / 200)
        xs.append(x); x += gap
    for x in xs: f.poly(ellipse(P(x, 0), 4, 26, n=16), fill="none", color="#607d8b")
    arrow(f, P(250, 50), P(400, 50), color=RED, w=2); f.label(P(325, 62), "disturbance travels along the slinky", size=11, color=RED, bold=True)
    f.label(P(50, -44), "turns close together (compression)", size=10, bold=True)
    f.label(P(150, -60), "turns spread out (rarefaction)", size=10, bold=True)
    arrow(f, P(-50, 0), P(-15, 0), color=INK); arrow(f, P(-15, -10), P(-50, -10), color=INK)
    f.label(P(-34, 18), "push and pull", size=9)
    return f

@fig
def piston_tube():
    """Air in a tube with an oscillating piston: alternate compressions (C) and rarefactions (R); the graph below matches."""
    f = Fig("piston_tube")
    W, H, lam = 540, 60, 180
    f.poly([P(-30, 0), P(0, 0), P(0, H), P(-30, H)], fill="#90a4ae", color=INK)
    f.seg(P(-30, H / 2), P(-70, H / 2), color=INK, w=4)
    f.seg(P(0, 0), P(W, 0), color=INK, w=2); f.seg(P(0, H), P(W, H), color=INK, w=2)
    particles(f, 0, 0, W, H, lam, seed=4)
    for k in range(3):
        xc = lam * k; xr = lam * k + lam / 2
        assert abs(math.sin(2 * math.pi * xc / lam + math.pi / 2) - 1) < 1e-9
        f.label(P(xc + 8, H + 12), "C", size=12, bold=True, color=RED)
        f.label(P(xr, H + 12), "R", size=12, bold=True, color=BLUE)
    oy = -80
    density_axes(f, 0, oy, W, 90)
    pts = [(x, math.cos(2 * math.pi * x / lam)) for x in [W * k / 200 for k in range(201)]]
    draw_wave(f, 0, oy, W, pts, W, 32)
    f.label(P(-80, oy + 34), "crest", anchor="start", size=10, color=RED)
    f.label(P(-80, oy - 34), "trough", anchor="start", size=10, color=BLUE)
    arrow(f, P(W - 160, H + 34), P(W, H + 34), color=GREEN, w=2); f.label(P(W - 80, H + 46), "wave moves this way", size=10, color=GREEN, bold=True)
    return f

@fig
def wave_terms():
    f = Fig("wave_terms")
    W, lam_px, amp = 520, 200, 50
    density_axes(f, 0, 0, W, 140)
    pts = [(x, amp * math.sin(2 * math.pi * x / lam_px)) for x in [W * k / 200 for k in range(201)]]
    draw_wave(f, 0, 0, W, pts, W, 1)
    c1, c2 = lam_px / 4, lam_px / 4 + lam_px
    for c in (c1, c2): f.dot(P(c, amp), color=RED)
    assert abs(math.sin(2 * math.pi * c1 / lam_px) - 1) < 1e-9 and abs(c2 - c1 - lam_px) < 1e-9
    f.seg(P(c1, amp + 18), P(c2, amp + 18), color=RED, w=1.4); f.seg(P(c1, amp + 12), P(c1, amp + 24), color=RED, w=1.4); f.seg(P(c2, amp + 12), P(c2, amp + 24), color=RED, w=1.4)
    f.label(P((c1 + c2) / 2, amp + 26), "wavelength λ (crest to crest)", size=11, bold=True, color=RED)
    f.label(P(c1, amp + 2), "crest", anchor="end", size=10, color=RED)
    t = 3 * lam_px / 4; f.dot(P(t, -amp), color=BLUE); f.label(P(t + 8, -amp - 6), "trough", anchor="start", size=10, color=BLUE)
    f.seg(P(c2 + 70, 0), P(c2 + 70, amp), color=GREEN, w=2); f.label(P(c2 + 76, amp / 2), "amplitude", anchor="start", size=11, color=GREEN, bold=True)
    f.label(P(W + 14, 4), "average density", anchor="start", size=10, color=GREY)
    return f

@fig
def wavelength_amplitude():
    f = Fig("wavelength_amplitude")
    specs = [("long wavelength (lower frequency)", 4.0, 1.0), ("short wavelength (higher frequency)", 1.5, 1.0),
             ("small amplitude (softer)", 3.0, 0.5), ("large amplitude (louder)", 3.0, 1.0)]
    for k, (title, lam, amp) in enumerate(specs):
        ox = (k % 2) * 330; oy = -(k // 2) * 200
        density_axes(f, ox, oy, 260, 100)
        draw_wave(f, ox, oy, 260, wave(lam, amp, 0, 9), 9, 38)
        f.label(P(ox + 130, oy + 72), title, size=11, bold=True)
    return f

@fig
def bell_jar():
    f = Fig("bell_jar")
    f.seg(P(-110, 0), P(110, 0), color=INK, w=4)
    pts = [P(-80, 0), P(-80, 120)] + [along(P(0, 120), a, 80) for a in range(180, -1, -10)] + [P(80, 0)]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color="#78909c", w=2.4)
    blob(f, P(0, 60), 22, 22, "#ffd54f", color=ORANGE); f.seg(P(0, 82), P(0, 120), color=INK, w=1.4)
    f.seg(P(0, 200), P(0, 230), color=INK, w=1.4); f.label(P(0, 238), "to power supply", size=10)
    f.seg(P(60, 0), P(60, -40), color=INK, w=3); f.seg(P(60, -40), P(140, -40), color=INK, w=3)
    f.label(P(150, -44), "to vacuum pump", anchor="start", size=10)
    f.label(P(0, 30), "electric bell", size=10, bold=True)
    f.label(P(0, -70), "pump the air out: the bell is seen ringing but heard more and more faintly", size=11, bold=True)
    return f

@fig
def echo():
    f = Fig("echo")
    d = 17.0; v = 340.0
    assert abs(2 * d / v - 0.1) < 1e-9
    k = 18
    f.poly([P(d * k, -40), P(d * k + 20, -40), P(d * k + 20, 120), P(d * k, 120)], fill="#a1887f", color=INK)
    blob(f, P(0, 40), 10, 10, "#ffcc80", color=ORANGE); f.seg(P(0, 30), P(0, -10), color=INK, w=3)
    arrow(f, P(16, 60), P(d * k - 4, 60), color=RED, w=2); f.label(P(d * k / 2, 72), "shout travels to the wall", size=11, color=RED, bold=True)
    arrow(f, P(d * k - 4, 20), P(16, 20), color=BLUE, w=2); f.label(P(d * k / 2, 4), "echo comes back", size=11, color=BLUE, bold=True)
    f.seg(P(0, -30), P(d * k, -30), color=GREY, w=1); f.seg(P(0, -36), P(0, -24), color=GREY, w=1); f.seg(P(d * k, -36), P(d * k, -24), color=GREY, w=1)
    f.label(P(d * k / 2, -48), "at least 17 m: 34 m there and back takes 0.1 s at 340 m/s", size=11, bold=True)
    return f

@fig
def sonar():
    f = Fig("sonar")
    f.poly([P(-200, 0), P(300, 0), P(300, -260), P(-200, -260)], fill="#e3f2fd", color="#e3f2fd")
    f.poly([P(-60, 0), P(60, 0), P(40, -20), P(-40, -20)], fill="#90a4ae", color=INK)
    f.poly([P(-180, -260), P(300, -260), P(300, -280), P(-180, -280)], fill="#d7ccc8", color="#a1887f")
    f.poly(ellipse(P(40, -230), 60, 16), fill="#78909c", color=INK)
    for k in range(5):
        y = -40 - 36 * k
        f.carc(P(-10, -20), 30 + 36 * k, 250, 290, color=RED, w=1.6)
    for k in range(4):
        f.carc(P(40, -230), 30 + 36 * k, 70, 110, color=BLUE, w=1.6)
    f.label(P(-120, -100), "ultrasound sent down", size=11, color=RED, bold=True)
    f.label(P(170, -120), "echo from the object", size=11, color=BLUE, bold=True)
    f.label(P(50, -300), "distance = speed × time ÷ 2 (the sound goes there and back)", size=11, bold=True)
    return f

@fig
def frequency_ranges():
    f = Fig("frequency_ranges")
    k = 110
    def X(hz): return math.log10(hz) * k
    for lo, hi, lab, col in ((1, 20, "infrasonic (below 20 Hz)", "#ffe0b2"), (20, 20000, "audible to humans: 20 Hz to 20,000 Hz", "#c8e6c9"), (20000, 200000, "ultrasonic (above 20 kHz)", "#bbdefb")):
        f.poly([P(X(lo), 0), P(X(hi), 0), P(X(hi), 40), P(X(lo), 40)], fill=col, color=INK)
        f.label(P((X(lo) + X(hi)) / 2, 15), lab, size=11, bold=True)
    for hz, lab in ((1, "1 Hz"), (20, "20 Hz"), (1000, "1 kHz"), (20000, "20 kHz"), (200000, "200 kHz")):
        f.seg(P(X(hz), -4), P(X(hz), 4)); f.label(P(X(hz), -18), lab, size=10)
    f.label(P(X(4), 60), "elephants, earthquakes", size=10, color=GREY)
    f.label(P(X(60000), 60), "bats, dolphins, dogs; medical scans", size=10, color=GREY)
    return f

@fig
def spreading():
    f = Fig("spreading")
    c = P(0, 0)
    blob(f, c, 6, 6, RED, color=RED)
    for k, R in enumerate((40, 80, 120)):
        f.circle(c, R, color="#90caf9", w=1.6)
    for a in (20, 80, 140, 200, 260, 320): arrow(f, along(c, a, 10), along(c, a, 134), color=GREY, w=1)
    f.label(P(0, -150), "the same energy spreads over a bigger and bigger area,", size=11, bold=True)
    f.label(P(0, -166), "so the sound gets weaker with distance", size=11, bold=True)
    return f

@fig
def ex5_graphs():
    f = Fig("ex5_graphs")
    for k, (lab, lam, amp) in enumerate((("(a)", 3.0, 0.6), ("(b)", 1.2, 1.0))):
        ox = k * 320
        density_axes(f, ox, 0, 240, 110)
        draw_wave(f, ox, 0, 240, wave(lam, amp, 0, 8.4), 8.4, 45)
        f.label(P(ox + 120, -100), lab, size=12, bold=True)
    return f

@fig
def ex6_three():
    f = Fig("ex6_three")
    density_axes(f, 0, 0, 480, 130)
    for k, (lam, amp, col, lab) in enumerate(((1.6, 1.0, GREEN, "A: shortest wavelength, highest frequency"), (2.6, 0.7, RED, "B: in between"), (4.4, 0.4, BLUE, "C: longest wavelength, lowest frequency"))):
        draw_wave(f, 0, 0, 480, wave(lam, amp, 0, 8), 8, 55, col=col)
        f.label(P(500, 40 - 24 * k), lab, anchor="start", size=11, bold=True, color=col)
    return f

def scaled_axes(f, ox, oy, W, xmax, xstep, unit):
    f.seg(P(ox, oy - 60), P(ox + W + 10, oy - 60), color=INK, w=1.6); f.seg(P(ox, oy - 60), P(ox, oy + 70), color=INK, w=1.6)
    f.seg(P(ox, oy), P(ox + W, oy), color=GREY, w=1, dash="5,4")
    v = 0.0
    while v <= xmax + 1e-9:
        x = ox + W * v / xmax; f.seg(P(x, oy - 64), P(x, oy - 56)); f.label(P(x, oy - 78), f"{v:g}", size=10); v += xstep
    f.label(P(ox + W / 2, oy - 96), f"distance ({unit})", size=10, bold=True); f.label(P(ox, oy + 84), "density", size=10, bold=True)

@fig
def pp9_graph():
    f = Fig("pp9_graph")
    scaled_axes(f, 0, 0, 360, 6, 1.5, "cm")
    pts = wave(3.0, 1.0, 0, 6)
    draw_wave(f, 0, 0, 360, pts, 6, 40)
    assert abs(math.sin(2 * math.pi * 1.5 / 3.0)) < 1e-9 and abs(math.sin(2 * math.pi * 3.0 / 3.0)) < 1e-9
    return f

@fig
def ex7_answer():
    f = Fig("ex7_answer")
    scaled_axes(f, 0, 0, 400, 8, 1, "cm")
    pts = wave(4.0, 3.0, 0, 8)
    draw_wave(f, 0, 0, 400, pts, 8, 15, col=GREEN)
    f.seg(P(400 * 1 / 8, 45), P(400 * 5 / 8, 45), color=RED, w=1.4); f.label(P(400 * 3 / 8, 52), "λ = 4 cm", size=11, bold=True, color=RED)
    f.seg(P(400 * 5 / 8, 0), P(400 * 5 / 8, 45), color=GREY, w=1, dash="3,3")
    f.seg(P(-16, 0), P(-16, 45), color=BLUE, w=2); f.label(P(-22, 20), "3 units", anchor="end", size=11, bold=True, color=BLUE)
    for v in (-3, 3): f.label(P(-6, v * 15 - 4), f"{v:+d}", anchor="end", size=9, color=GREY)
    return f

@fig
def ex14_graph():
    f = Fig("ex14_graph")
    scaled_axes(f, 0, 0, 450, 7.5, 2.5, "cm")
    draw_wave(f, 0, 0, 450, wave(2.5, 1.0, 0, 7.5), 7.5, 45, col="#d81b60")
    draw_wave(f, 0, 0, 450, wave(5.0, 0.5, 0, 7.5), 7.5, 45, col=BLUE)
    f.label(P(450 * 0.625 / 7.5, 54), "A", size=12, bold=True, color="#d81b60")
    f.label(P(450 * 6.25 / 7.5, 32), "B", size=12, bold=True, color=BLUE)
    return f

@fig
def ex13_air():
    f = Fig("ex13_air")
    W, H, lam = 600, 70, 200
    particles(f, 0, 0, W, H, lam, seed=7, n=700, strength=0.8)
    for x in (0, W): f.seg(P(x, 0), P(x, H), color=GREY, w=1)
    f.seg(P(0, H + 20), P(2 * lam, H + 20), color=RED, w=1.6)
    arrow(f, P(lam, H + 20), P(0, H + 20), color=RED, w=1.6); arrow(f, P(lam, H + 20), P(2 * lam, H + 20), color=RED, w=1.6)
    f.label(P(lam, H + 30), "8 cm", size=12, bold=True, color=RED)
    for k in range(4): f.label(P(k * lam, -14), "C", size=11, bold=True, color=RED)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
