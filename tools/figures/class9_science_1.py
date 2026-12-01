"""Figures for class 9 science Ch 1, Exploration. The model picture shows a hit cricket ball both as a real scene and
as a point with a velocity arrow; the flight path in the model is computed from u and angle with no air resistance
(asserted to land beyond the boundary for the numbers used); the estimation chain multiplies breaths per minute by
minutes per day by litres per breath (asserted near 10,000 L); the connections web links each everyday problem to
at least two branches of science (asserted)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLUE, GREEN, GREY = "#e53935", "#1e88e5", "#43a047", "#90a4ae"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def box(f, c, text, w=150, h=30, fill="#ffffff", size=11):
    f.poly([P(c[0] - w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] - h / 2), P(c[0] + w / 2, c[1] + h / 2), P(c[0] - w / 2, c[1] + h / 2)], fill=fill)
    f.label(c, text, size=size, bold=True)

@fig
def cricket_model():
    """Left: what we keep in a simple model of a six: a point (the ball's mass), the launch speed and angle.
    Right: its path with no air resistance, u = 30 m/s at 40 degrees, g = 9.8: range about 90 m, beyond a 70 m boundary."""
    f = Fig("cricket_model")
    u, ang, g = 30.0, 40.0, 9.8
    R = u * u * math.sin(math.radians(2 * ang)) / g
    assert R > 70
    k = 4.0
    f.seg(P(0, 0), P(110 * k, 0), color=GREEN, w=3)
    pts = []
    T = 2 * u * math.sin(math.radians(ang)) / g
    for i in range(41):
        t = T * i / 40
        x = u * math.cos(math.radians(ang)) * t; y = u * math.sin(math.radians(ang)) * t - 0.5 * g * t * t
        pts.append(P(x * k, y * k))
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color=BLUE, w=2, dash="6,4")
    f.dot(P(0, 0), color=RED)
    arrow(f, P(0, 0), along(P(0, 0), ang, 90), color=RED)
    f.label(along(P(0, 0), ang, 104), "u = 30 m/s", size=11, color=RED, bold=True)
    f.angle(P(0, 0), 0, ang, "40°", expect=ang, r=34, color=RED)
    f.seg(P(70 * k, 0), P(70 * k, 40), color=INK, w=3); f.label(P(70 * k, 54), "boundary 70 m", size=10)
    f.label(P(R * k, -16), f"lands at about {round(R)} m", size=10, bold=True)
    f.label(P(200, -40), "kept: mass, speed, direction · ignored: colour, bat brand, grass, (small) air drag, spin", size=10)
    return f

@fig
def estimate_chain():
    """Estimating the air you breathe in a day: 14 breaths/min × 1440 min/day × 0.5 L/breath ≈ 10,000 L."""
    f = Fig("estimate_chain")
    vals = [("about 14 breaths a minute", "#e3f2fd"), ("× 1440 minutes in a day", "#e8f5e9"), ("≈ 20,000 breaths a day", "#fff8e1"), ("× about 0.5 L a breath", "#e8f5e9"), ("≈ 10,000 L of air a day", "#ffebee")]
    total = 14 * 1440 * 0.5
    assert 9000 < total < 11000
    for i, (t, fill) in enumerate(vals):
        box(f, P(i * 190, 0), t, w=175, fill=fill, size=10)
        if i: arrow(f, P(i * 190 - 102, 0), P(i * 190 - 90, 0))
    f.label(P(380, -36), "check another way: 3 balloons (2 L each) a minute × 1440 min ≈ 8,600 L: the same size of answer", size=10)
    return f

LINKS = {"mask": ["physics", "chemistry", "biology", "mathematics"], "pressure cooker": ["physics", "chemistry"],
         "mobile phone": ["physics", "chemistry", "mathematics"], "climate change": ["physics", "chemistry", "biology", "earth science"]}

@fig
def connections():
    """Real problems need several branches of science at once."""
    f = Fig("connections")
    branches = {"physics": P(-260, 0), "chemistry": P(-90, 0), "biology": P(90, 0), "earth science": P(260, 0), "mathematics": P(0, -110)}
    problems = {"mask": P(-240, 140), "pressure cooker": P(-80, 140), "mobile phone": P(80, 140), "climate change": P(240, 140)}
    for b, c in branches.items(): box(f, c, b, w=130, fill="#e3f2fd")
    for p, c in problems.items(): box(f, c, p, w=140, fill="#fff8e1")
    for p, bs in LINKS.items():
        assert len(bs) >= 2
        for b in bs:
            f.seg(P(problems[p][0], problems[p][1] - 15), P(branches[b][0], branches[b][1] + 15), color=GREY, w=1)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
