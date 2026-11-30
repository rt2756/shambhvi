"""Figures for class 7 science Ch 8, Measurement of Time and Motion. The pendulum is drawn with its bob on an
arc of the thread's length; the two trains are drawn from their position tables and `uniform()` (equal
distances in equal times) is asserted for X and not for Y; the sample pendulum readings in the notes are
checked against T = 2*pi*sqrt(L/g); the exercise tables are checked here too (Q7 gaps, Q10 non-uniform)."""
import math, os, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "8")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def uniform(positions):
    gaps = [b - a for a, b in zip(positions, positions[1:])]
    return len(set(gaps)) == 1

# Table 8.3 positions (km) every 10 min from 10:00 to 11:00
X = [0, 20, 40, 60, 80, 100, 120]
Y = [0, 20, 35, 50, 75, 95, 120]
assert uniform(X) and not uniform(Y) and X[-1] == Y[-1] == 120

# Sample pendulum readings used in the notes (L = 100 cm): times for 10 oscillations
T_true = 2 * math.pi * math.sqrt(1.00 / 9.8)
SAMPLE = [20.1, 19.9, 20.2]
assert all(abs(t / 10 - T_true) < 0.03 for t in SAMPLE), T_true

# Exercise checks
Q7 = {0: 0, 10: 8, 20: 16, 30: 24, 40: 32, 50: 40, 60: 48, 70: 56}       # gaps filled at 0.8 m/s
assert all(F(d, t) == F(4, 5) for t, d in Q7.items() if t)
Q10 = [0, 6, 10, 16, 21, 29, 35, 42, 45, 55, 60]
assert not uniform(Q10) and F(Q10[-1], 100) == F(3, 5)

@fig
def pendulum():
    f = Fig("pendulum")
    S, L = P(0, 200), 170
    f.poly([P(-60, 200), P(60, 200), P(60, 212), P(-60, 212)], fill="#8d6e63")
    f.carc(S, L, 270 - 22, 270 + 22, color=HELP, w=1.4, dash="5 4")
    for a, lab, solid in ((270, "O (mean position)", True), (270 - 22, "A (extreme)", False), (270 + 22, "B (extreme)", False)):
        bob = along(S, a, L)
        f.seg(S, bob, w=1.6 if solid else 1, color=INK if solid else "#9e9e9e", dash=None if solid else "4 4")
        f.poly([along(bob, 30 * k, 10) for k in range(12)], fill="#90a4ae" if solid else "#eceff1")
        f.label(P(bob[0], bob[1] - 24), lab, size=11, bold=solid)
    f.label(P(70, 150), "one oscillation: O → A → O → B → O", anchor="start", size=12, bold=True)
    f.label(P(70, 130), "(or A → B → A)", anchor="start", size=12)
    f.label(P(70, 100), "thread", anchor="start", size=11, color=HELP)
    f.label(P(0, 228), "rigid support", size=11)
    return f

@fig
def water_clock():
    f = Fig("water_clock")
    # lower half with minute marks; upper half inverted on top, cap with a hole
    f.poly([P(-50, 0), P(50, 0), P(50, 120), P(-50, 120)], fill="#ffffff")
    f.poly([P(-50, 0), P(50, 0), P(50, 46), P(-50, 46)], fill="#90caf9", color="#90caf9")
    f.seg(P(-50, 0), P(-50, 120)); f.seg(P(50, 0), P(50, 120)); f.seg(P(-50, 0), P(50, 0))
    for i in range(1, 7):
        y = i * 16
        f.seg(P(38, y), P(50, y), w=1.4); f.label(P(58, y), f"{i} min", anchor="start", size=10)
    f.poly([P(-48, 230), P(48, 230), P(48, 160), P(10, 132), P(-10, 132), P(-48, 160)], fill="#ffffff")
    f.poly([P(-48, 200), P(48, 200), P(48, 160), P(10, 132), P(-10, 132), P(-48, 160)], fill="#90caf9", color="#90caf9")
    f.poly([P(-10, 132), P(10, 132), P(10, 122), P(-10, 122)], fill="#b0bec5")
    for y in (110, 96, 82, 66): f.poly([along(P(0, y), 45 * k, 2.5) for k in range(8)], fill="#1e88e5", color="#1e88e5")
    f.label(P(-60, 128), "cap with a pinhole", anchor="end", size=11)
    f.label(P(0, -20), "a mark every minute", size=11, bold=True)
    return f

@fig
def trains():
    f = Fig("trains")
    K = 4.2
    for row, (name, pos) in enumerate((("Train X", X), ("Train Y", Y))):
        y = -row * 70
        f.seg(P(0, y), P(120 * K, y), w=2)
        f.label(P(-12, y), name, anchor="end", size=13, bold=True)
        for i, p in enumerate(pos):
            f.poly([along(P(p * K, y), 45 * k, 5) for k in range(8)], fill="#ef5350" if row else "#42a5f5")
            if i: f.text(P((pos[i - 1] + p) / 2 * K, y + 14), str(p - pos[i - 1]), size=11, bold=True)
        f.text(P(0, y - 16), "0 km", size=10); f.text(P(120 * K, y - 16), "120 km", size=10)
    f.label(P(60 * K, 40), "dots: positions every 10 minutes from 10:00 to 11:00 · numbers: km covered in each 10 minutes", size=11, color=HELP)
    f.label(P(60 * K, -110), "X: equal gaps (uniform)   ·   Y: unequal gaps (non-uniform)", size=12, bold=True)
    return f

@fig
def track():
    f = Fig("track")
    xs = {"A": 0, "B": 120, "C": 340, "D": 440}
    f.seg(P(0, 0), P(440, 0), w=3)
    for k, x in xs.items():
        f.seg(P(x, -8), P(x, 8), w=2); f.label(P(x, -24), k, size=14, bold=True)
    for (a, b, text) in (("A", "B", "speeding up"), ("B", "C", "constant speed: uniform"), ("C", "D", "slowing down")):
        f.label(P((xs[a] + xs[b]) / 2, 22), text, size=11, bold=(a == "B"))
    f.label(P(60, -48), "non-uniform", size=11, color="#c62828"); f.label(P(390, -48), "non-uniform", size=11, color="#c62828")
    f.label(P(230, -48), "uniform", size=11, color="#2e7d32")
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
