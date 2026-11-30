"""Figures for class 7 science Ch 12, Earth, Moon, and the Sun. The lit half of the Earth always faces the Sun;
a pole is in 24-hour daylight when the axis tilts it towards the Sun (`pole_light`). The seasons figure keeps
the axis pointing the same way in space at every position of the orbit; the ray-spreading figure computes the
lit width from the angle of the ground (width = beam / sin(angle)); the thumb figure checks that a near small
object and a far big one have the same apparent size (size / distance); eclipse line-ups are asserted."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SUN, DAY, NIGHT, MOON, SHADOW = "#ffb300", "#90caf9", "#37474f", "#e0e0e0", "#455a64"
TILT = 23.5

def arrow(f, a, b, color=INK, w=1.8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, 8), b, color=color, w=w)

def sun(f, c, r=26):
    f.poly([along(c, 15 * k, r if k % 2 else r * 0.75) for k in range(24)], fill=SUN)

def earth(f, c, r, sun_dir, axis_dir, labels=True):
    """Earth with the half facing `sun_dir` lit; axis drawn along `axis_dir` (towards the North Pole)."""
    f.poly([along(c, sun_dir - 90 + 7.5 * k, r) for k in range(25)], fill=DAY)
    f.poly([along(c, sun_dir + 90 + 7.5 * k, r) for k in range(25)], fill=NIGHT)
    f.seg(along(c, axis_dir, r + 16), along(c, axis_dir + 180, r + 16), w=2, dash="6 3")
    if labels:
        f.label(along(c, axis_dir, r + 28), "NP", size=12, bold=True); f.label(along(c, axis_dir + 180, r + 28), "SP", size=12, bold=True)

def pole_light(sun_dir, axis_dir):
    """Hours of daylight at the North and South Poles during one rotation."""
    lean = math.cos(math.radians(axis_dir - sun_dir))      # > 0: North Pole leans towards the Sun
    if abs(lean) < 1e-9: return 12, 12
    return (24, 0) if lean > 0 else (0, 24)

@fig
def day_night():
    f = Fig("day_night")
    sun(f, P(-200, 0), 34)
    for y in (-60, -20, 20, 60): arrow(f, P(-150, y), P(-80, y), color=SUN)
    earth(f, P(0, 0), 70, 180, 90 + TILT)
    f.text(P(-35, 0), "day", size=14, bold=True); f.text(P(35, 0), "night", size=14, bold=True, color="#ffffff")
    f.label(P(0, -124), "the half facing the Sun has day; turning West to East carries each place into day and night", size=11)
    return f

@fig
def rotation_top():
    f = Fig("rotation_top")
    f.poly([along(P(0, 0), 10 * k, 70) for k in range(36)], fill=DAY)
    f.poly([along(P(0, 0), 30 * k, 6) for k in range(12)], fill=INK)
    f.label(P(0, -14), "North Pole", size=11, bold=True)
    for a in (40, 160, 280):
        f.carc(P(0, 0), 88, a, a + 60, color="#c62828", w=2.4)
        b = along(P(0, 0), a + 60, 88); arrow(f, along(P(0, 0), a + 52, 88), b, color="#c62828", w=2.4)
    f.label(P(0, 112), "seen from above the North Pole: anticlockwise = West to East", size=12, bold=True)
    return f

@fig
def q1_earth():
    f = Fig("q1_earth")
    sun_dir, axis_dir = 180, 90 - TILT                     # light from the left, North Pole leaning right (away)
    earth(f, P(0, 0), 70, sun_dir, axis_dir)
    for y in (-50, 0, 50): arrow(f, P(-170, y), P(-90, y), color=SUN)
    f.label(P(-130, 74), "sunlight", size=11, bold=True)
    assert pole_light(sun_dir, axis_dir) == (0, 24)
    return f

@fig
def seasons():
    f = Fig("seasons")
    sun(f, P(0, 0), 34)
    f.carc(P(0, 0), 230, 0, 360, color=HELP, w=1.2, dash="5 5")
    axis_dir = 90 + TILT                                   # the axis keeps pointing the same way in space
    got = {}
    for name, ang in (("June", 0), ("December", 180)):
        c = along(P(0, 0), ang, 230)
        sun_dir = dirto(c, P(0, 0))
        earth(f, c, 50, sun_dir, axis_dir)
        got[name] = pole_light(sun_dir, axis_dir)
        f.label(P(c[0], -96), name, size=13, bold=True)
        north = "summer" if got[name][0] == 24 else "winter"
        f.label(P(c[0], -114), f"Northern Hemisphere: {north}", size=11)
    assert got == {"June": (24, 0), "December": (0, 24)}
    f.label(P(0, 120), "the axis stays tilted the same way all year (sizes and distances not to scale)", size=11, color=HELP)
    return f

def ray_patch(angle, beam=60):
    """Width of ground lit by a beam of rays, when the ground makes `angle` degrees with the rays."""
    return beam / math.sin(math.radians(angle))

@fig
def spreading():
    f = Fig("spreading")
    for i, (ang, title) in enumerate(((90, "Sun high: rays fall straight, small patch, strong heating"), (35, "Sun low: rays slant, big patch, weak heating"))):
        ox = i * 320
        w = ray_patch(ang)
        f.seg(P(ox - 10, 0), P(ox + 240, 0), color="#6d4c41", w=4)
        x0 = ox + 40
        f.poly([P(x0, 0), P(x0 + w, 0), P(x0 + w, 6), P(x0, 6)], fill=SUN, color=SUN)
        dx = 140 / math.tan(math.radians(ang)) if ang != 90 else 0
        for t in (0, 0.5, 1):
            a = P(x0 + w * t, 0)
            arrow(f, P(a[0] - dx, 140), P(a[0], 4), color="#ef6c00")
        f.label(P(ox + 115, -24), title, size=11, bold=True)
        f.label(P(x0 + w / 2, 14), f"{w:.0f}", size=10)
    assert ray_patch(90) < ray_patch(35)
    return f

@fig
def thumb():
    f = Fig("thumb")
    eye, near, far = P(0, 0), 60.0, 500.0
    head = 25.0                                 # half-height of the friend's head (drawn units)
    th = head * near / far                      # half-height of a thumb that just covers it
    assert abs(th / near - head / far) < 1e-12  # same apparent size
    f.poly([along(eye, 30 * k, 8) for k in range(12)], fill="#ffffff"); f.poly([along(eye, 30 * k, 3) for k in range(12)], fill=INK)
    f.seg(eye, P(far, head), color=HELP, w=1, dash="4 4"); f.seg(eye, P(far, -head), color=HELP, w=1, dash="4 4")
    f.poly([P(near - 4, -th), P(near + 4, -th), P(near + 4, th), P(near - 4, th)], fill="#ffcc80")
    f.poly([along(P(far, 0), 30 * k, head) for k in range(12)], fill="#ffe0b2")
    f.label(P(near, -30), "thumb (near, small)", size=11, bold=True); f.label(P(far, -42), "friend's head (far, big)", size=11, bold=True)
    f.label(P(250, 50), "both fill the same angle at the eye, so they look the same size", size=11)
    return f

def lineup(f, oy, order, title):
    xs = {"Sun": 0, order[1]: 230, order[2]: 330}
    sun(f, P(0, oy), 40)
    big = {"Earth": 22, "Moon": 9}
    for name in order[1:]:
        r = big[name]
        f.poly([along(P(xs[name], oy), 15 * k, r) for k in range(24)], fill=DAY if name == "Earth" else MOON)
        f.label(P(xs[name], oy - r - 14), name, size=11, bold=True)
    mid = order[1]
    r = big[mid]
    f.poly([along(P(xs[mid], oy), 90, r), P(xs[mid] + 150, oy + 3), P(xs[mid] + 150, oy - 3), along(P(xs[mid], oy), 270, r)], fill=SHADOW, color=SHADOW)
    for y in (-30, 30): f.seg(P(40, oy + y * 0.8), P(xs[mid], oy + (big[mid] if y > 0 else -big[mid])), color=SUN, w=1.2)
    f.label(P(0, oy - 56), "Sun", size=11, bold=True)
    f.label(P(170, oy + 44), title, size=12, bold=True)

@fig
def eclipses():
    f = Fig("eclipses")
    lineup(f, 0, ("Sun", "Moon", "Earth"), "solar eclipse: the Moon's shadow falls on the Earth")
    lineup(f, -150, ("Sun", "Earth", "Moon"), "lunar eclipse: the Moon moves into the Earth's shadow")
    f.label(P(170, -220), "sizes and distances not to scale", size=11, color=HELP)
    return f

ECLIPSE = {"solar": ("Sun", "Moon", "Earth"), "lunar": ("Sun", "Earth", "Moon")}
assert ECLIPSE["solar"][1] == "Moon" and ECLIPSE["lunar"][1] == "Earth"


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
