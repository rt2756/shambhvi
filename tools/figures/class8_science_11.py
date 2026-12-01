"""Figures for class 8 science Ch 11, Keeping Time with the Skies. Moon phases are computed, not drawn by hand:
`phase_disc(f, c, r, elong, waxing)` draws the Moon as seen from the Earth for a Sun-Earth-Moon angle `elong`
(0 = new, 180 = full), with the terminator as half an ellipse, and asserts that the lit area is the fraction
(1 - cos elong) / 2 of the disc. The orbit picture lights the Sun-facing half of each Moon and draws the phase
seen from the Earth at that place. Seen from India, a waxing Moon is lit on its right (west) side."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class8", "science", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

DARK, LIT, SUN, BLUE, GREY, RED = "#37474f", "#fff9c4", "#ffb300", "#1e88e5", "#90a4ae", "#e53935"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def area(ps):
    return abs(sum(ps[i][0] * ps[(i + 1) % len(ps)][1] - ps[(i + 1) % len(ps)][0] * ps[i][1] for i in range(len(ps)))) / 2

def phase_disc(f, c, r, elong, waxing=True, label=None):
    disc = [along(c, t, r) for t in range(0, 360, 4)]
    f.poly(disc, fill=DARK, color=INK)
    k = (1 - math.cos(math.radians(elong))) / 2
    side = 1 if waxing else -1
    N = 60
    limb = [P(c[0] + side * r * math.sin(math.pi * i / N), c[1] + r * math.cos(math.pi * i / N)) for i in range(N + 1)]
    term = []
    for i in range(N + 1):
        y = r * math.cos(math.pi * (N - i) / N)
        w = math.sqrt(max(0, r * r - y * y))
        term.append(P(c[0] + side * math.cos(math.radians(elong)) * w, c[1] + y))
    lit = limb + term
    if k > 0.002:
        f.poly(lit, fill=LIT, color=LIT)
        f.circle(c, r, color=INK, w=1.4)
        assert abs(area(lit) / (math.pi * r * r) - k) < 0.02, (elong, area(lit) / (math.pi * r * r), k)
    if label: f.label(P(c[0], c[1] - r - 14), label, size=10)
    return k

@fig
def phase_strip():
    """One lunar month: new, waxing crescent, half, gibbous, full, then waning gibbous, half, crescent, new."""
    f = Fig("phase_strip")
    seq = [(0, True, "new"), (45, True, "crescent"), (90, True, "half"), (135, True, "gibbous"), (180, True, "full"),
           (135, False, "gibbous"), (90, False, "half"), (45, False, "crescent"), (0, False, "new")]
    ks = []
    for i, (e, wx, lab) in enumerate(seq):
        ks.append(phase_disc(f, P(i * 70, 0), 26, e, wx, lab))
    assert ks[:5] == sorted(ks[:5]) and ks[4:] == sorted(ks[4:], reverse=True)
    f.seg(P(0, 46), P(280, 46), color=BLUE, w=2); arrow(f, P(240, 46), P(280, 46), color=BLUE)
    f.label(P(140, 60), "waxing (Shukla Paksha): lit part grows", size=11, color=BLUE)
    f.seg(P(280, 46), P(560, 46), color=RED, w=2); arrow(f, P(520, 46), P(560, 46), color=RED)
    f.label(P(420, 60), "waning (Krishna Paksha): lit part shrinks", size=11, color=RED)
    return f

@fig
def orbit():
    """The Moon at eight places A-H round the Earth, sunlight from the right. Each Moon is lit on its Sun side;
    the small disc outside shows what we see from the Earth there."""
    f = Fig("orbit")
    E = P(0, 0); R = 150; r = 16
    f.poly([along(E, t, 26) for t in range(0, 360, 6)], fill="#64b5f6", color=INK)
    f.label(P(0, 0), "Earth", size=10, bold=True)
    for y in (-170, -100, -30, 40, 110, 180):
        arrow(f, P(330, y), P(260, y), color=SUN, w=2)
    f.label(P(300, 205), "sunlight", size=11, color=SUN, bold=True)
    names = "AHGFEDCB"   # A on the far side (left, opposite the Sun), E between Earth and Sun (right); orbit anticlockwise A -> B -> ... seen from above
    # place A at 180 deg, then B at 225, C 270, D 315, E 0, F 45, G 90, H 135 (anticlockwise from A going down)
    pos = {"A": 180, "B": 225, "C": 270, "D": 315, "E": 0, "F": 45, "G": 90, "H": 135}
    for n, a in pos.items():
        m = along(E, a, R)
        f.poly([along(m, t, r) for t in range(0, 360, 6)], fill=DARK, color=INK)
        f.poly([along(m, t, r) for t in range(-90, 91, 6)], fill=LIT, color=INK)   # Sun-facing half (Sun to the right)
        f.label(along(m, a, 30), n, size=12, bold=True)
        elong = 180 - min(a, 360 - a)        # angle Sun-Earth-Moon: 0 at E (towards the Sun), 180 at A
        waning = n in "BCD"
        phase_disc(f, along(m, a, 62), 12, elong, waxing=not waning)
    f.carc(E, R, 0, 359, color=GREY, w=1, dash="4,4")
    f.label(P(-150, -245), "A full Moon (opposite the Sun) · E new Moon (between Earth and Sun)", anchor="start", size=10)
    f.label(P(-150, -262), "big discs: Moon in space, lit half facing the Sun · small discs: what we see from the Earth", anchor="start", size=10)
    return f

@fig
def ball_activity():
    """Activity 11.2 from above: a lamp, your head (the Earth) and the ball held at A (back to the lamp) or E (towards it)."""
    f = Fig("ball_activity")
    f.poly([along(P(260, 0), t, 18) for t in range(0, 360, 10)], fill=SUN, color=INK)
    f.label(P(260, -30), "lamp (Sun)", size=11)
    f.poly([along(P(0, 0), t, 22) for t in range(0, 360, 10)], fill="#ffccbc", color=INK)
    f.label(P(0, -36), "your head (Earth)", size=11)
    for a, n, note in ((180, "A", "all of the lit side faces you: full"), (0, "E", "only the dark side faces you: new")):
        m = along(P(0, 0), a, 110)
        f.poly([along(m, t, 14) for t in range(0, 360, 6)], fill=DARK, color=INK)
        f.poly([along(m, t, 14) for t in range(-90, 91, 6)], fill=LIT, color=INK)
        f.label(P(m[0], 26), n, size=12, bold=True)
        f.label(P(m[0], -56 if a == 180 else 56), note, size=10)
    f.carc(P(0, 0), 110, 0, 359, color=GREY, w=1, dash="4,4")
    arrow(f, along(P(0, 0), 250, 110), along(P(0, 0), 260, 110), color=GREY)
    return f

@fig
def later_each_day():
    """In one day the Earth spins once, but the Moon has moved about 1/30 of its orbit, so the Earth must turn about
    12 degrees more (about 50 minutes) to bring the Moon back overhead."""
    f = Fig("later_each_day")
    E = P(0, 0)
    f.poly([along(E, t, 30) for t in range(0, 360, 6)], fill="#64b5f6", color=INK)
    f.carc(E, 150, 0, 359, color=GREY, w=1, dash="4,4")
    a1, a2 = 90, 90 + 360 / 29.5
    for a, lab, anc, dx in ((a1, "Moon today", "start", 18), (a2, "Moon tomorrow, same clock time", "end", -18)):
        m = along(E, a, 150); f.poly([along(m, t, 12) for t in range(0, 360, 10)], fill="#eceff1", color=INK)
        f.label(P(m[0] + dx, m[1] + 14), lab, anchor=anc, size=10)
    f.seg(E, along(E, a1, 138), color=GREY, w=1); f.seg(E, along(E, a2, 138), color=GREY, w=1)
    minutes = 24 * 60 * (1 / 29.5) / (1 - 1 / 29.5)
    assert 45 < minutes < 55
    f.angle(E, a1, a2, "about 12°", r=70, color=RED)
    f.label(P(0, -50), f"extra turn ≈ {round(minutes)} minutes", size=11, bold=True)
    return f

@fig
def shadow_noon():
    """Activity 11.3, seen from above: the stick's foot is the black dot; the tip of its shadow is marked every
    10 minutes from 11:00 to 1:00; the shortest shadow (pointing due north) marks the Sun's highest point."""
    f = Fig("shadow_noon")
    O = P(0, 0)
    f.dot(O); f.label(P(0, -16), "foot of the 1 m stick (seen from above)", size=10)
    pts = []
    for k in range(-6, 7):
        t = k * 10
        L = 60 + 0.02 * t * t
        ang = 90 - t * 0.9
        p = along(O, ang, L)
        pts.append((L, t, p)); f.dot(p, color=BLUE)
    shortest = min(pts)
    assert shortest[1] == 0
    f.seg(O, shortest[2], color=RED, w=2)
    f.label(P(shortest[2][0], shortest[2][1] + 16), "shortest shadow: Sun at its highest", size=10, color=RED)
    f.label(pts[0][2], "  11:00", anchor="start", size=10); f.label(pts[-1][2], "1:00  ", anchor="end", size=10)
    f.label(P(150, 40), "N ↑", size=11, bold=True)
    return f

@fig
def three_cycles():
    """Three natural cycles: the Earth's spin (a day), the Moon's phases (a month, ~29.5 days), the Earth round the Sun (a year, ~365 1/4 days)."""
    f = Fig("three_cycles")
    S = P(0, 0)
    f.poly([along(S, t, 26) for t in range(0, 360, 10)], fill=SUN, color=INK); f.label(P(0, -40), "Sun", size=11)
    f.carc(S, 170, 0, 359, color=GREY, w=1, dash="4,4")
    Ep = along(S, 20, 170)
    f.poly([along(Ep, t, 14) for t in range(0, 360, 10)], fill="#64b5f6", color=INK)
    f.carc(Ep, 45, 0, 359, color=GREY, w=1, dash="3,3")
    M = along(Ep, 120, 45); f.poly([along(M, t, 6) for t in range(0, 360, 20)], fill="#eceff1", color=INK)
    f.carc(Ep, 22, 200, 340, color=BLUE, w=1.6)
    f.label(P(Ep[0] + 60, Ep[1] + 10), "spin: 1 day", anchor="start", size=11, color=BLUE)
    f.label(P(Ep[0] + 60, Ep[1] + 40), "Moon's phases: about 29.5 days (a month)", anchor="start", size=11)
    f.label(P(0, 190), "Earth round the Sun: about 365¼ days (a year, one cycle of seasons)", size=11)
    return f

@fig
def year_lengths():
    """12 lunar months = 354 days, about 11 days short of the 365-day solar year; after about 3 years the gap is a month."""
    f = Fig("year_lengths")
    k = 1.0
    f.poly([P(0, 40), P(365 * k, 40), P(365 * k, 64), P(0, 64)], fill="#ffe082"); f.label(P(370 * k, 52), "solar year: 365 days", anchor="start", size=11)
    f.poly([P(0, 0), P(354 * k, 0), P(354 * k, 24), P(0, 24)], fill="#cfd8dc"); f.label(P(370 * k, 12), "12 lunar months: 354 days", anchor="start", size=11)
    for m in range(1, 12):
        x = m * 29.5 * k; f.seg(P(x, 0), P(x, 24), color=INK, w=1)
    assert round(12 * 29.5) == 354 and 365 - 354 == 11 and 3 * 11 >= 29.5
    f.label(P(180, -18), "short by 11 days a year: 33 days in 3 years, more than a month", size=11, bold=True)
    return f

@fig
def sunrise_points():
    """Where the Sun rises on the eastern horizon: north of east in June, due east at the equinoxes, south of east in December."""
    f = Fig("sunrise_points")
    f.seg(P(-200, 0), P(200, 0), color="#8d6e63", w=3)
    for x, lab, col in ((-120, "June 21", RED), (0, "March 21 / Sept 23", INK), (120, "December 21", BLUE)):
        f.carc(P(x, 0), 20, 0, 180, color=SUN, w=3); f.label(P(x, 34), lab, size=10, color=col)
    f.label(P(-190, -18), "north", anchor="start", size=11); f.label(P(0, -18), "east", size=11, bold=True); f.label(P(190, -18), "south", anchor="end", size=11)
    arrow(f, P(110, 60), P(-110, 60), color=RED); f.label(P(0, 74), "Uttarayan (Dec → June): sunrise moves north", size=10, color=RED)
    arrow(f, P(-110, 90), P(110, 90), color=BLUE); f.label(P(0, 104), "Dakshinayan (June → Dec): sunrise moves south", size=10, color=BLUE)
    return f

@fig
def q3_picture():
    """Q3 (our own redraw): a crescent Moon among clouds and stars, drawn with two mistakes."""
    f = Fig("q3_picture")
    def cloud(cx, cy):
        for dx, dy, r in ((-30, 0, 18), (-10, 10, 24), (15, 8, 22), (35, 0, 16)):
            f.poly([along(P(cx + dx, cy + dy), t, r) for t in range(0, 360, 12)], fill="#eceff1", color=GREY)
    cloud(-90, 0)
    phase_disc(f, P(0, 4), 34, 50, waxing=False)
    cloud(95, 6)
    for p in (P(-12, 18), P(10, -12), P(-60, 40), P(60, 46)):
        f.label(p, "★", size=12, color=SUN)
    return f

@fig
def q4_moons():
    """Q4 (our own redraw): six Moon pictures A-F."""
    f = Fig("q4_moons")
    specs = [("A", 150, True), ("B", 0, True), ("C", 90, True), ("D", 40, True), ("E", 180, True)]
    for i, (n, e, wx) in enumerate(specs):
        phase_disc(f, P(i * 80, 0), 28, e, wx); f.label(P(i * 80, 44), n, size=12, bold=True)
    # F: an impossible shape: a dark "bite" whose edge does not run from pole to pole
    c = P(400, 0); r = 28
    f.poly([along(c, t, r) for t in range(0, 360, 4)], fill=LIT, color=INK)
    bite = [along(c, t, r) for t in range(95, 186, 5)] + [along(P(c[0] - 34, c[1] + 34), t, 32) for t in range(-20, -80, -5)]
    f.poly(bite, fill=DARK, color=DARK)
    f.circle(c, r, color=INK, w=1.4)
    f.label(P(400, 44), "F", size=12, bold=True)
    return f

@fig
def q5_answer():
    """Q5: at sunset the Sun is on the western horizon; a Moon overhead is 90 degrees from it: a half Moon lit on its western side (waxing)."""
    f = Fig("q5_answer")
    f.seg(P(-160, 0), P(160, 0), color="#8d6e63", w=3)
    f.carc(P(0, 0), 150, 0, 180, color=GREY, w=1, dash="4,4")
    f.carc(P(150, 0), 16, 0, 180, color=SUN, w=3); f.label(P(150, -16), "Sun setting (west)", size=10)
    f.label(P(-150, -16), "east", size=10)
    phase_disc(f, P(0, 150), 20, 90, waxing=True)
    f.label(P(0, 182), "half Moon overhead, lit on the side facing the Sun", size=10)
    f.label(P(0, -36), "facing south: east on your left, west on your right", size=10)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
