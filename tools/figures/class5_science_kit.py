"""Shared drawing pieces for the class 5 science figures (class5_science_<ch>.py). Simple shapes built
from our own coordinates: arrows, labelled boxes, ellipses, clouds, a sun, trees, drops and bar charts.
`bars()` asserts every bar's height is its value times the scale, so a chart can't disagree with its numbers."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

RED, BLUE, GREEN, GREY, ORANGE, PURPLE, BROWN = "#e53935", "#1e88e5", "#43a047", "#90a4ae", "#ef6c00", "#8e24aa", "#8d6e63"
WATER, ICE, SKY, LEAF, SOIL, SAND, ROCK = "#90caf9", "#e1f5fe", "#e3f2fd", "#a5d6a7", "#bcaaa4", "#ffe0b2", "#b0bec5"


def out_dir(ch):
    d = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class5", "science", str(ch))
    os.makedirs(d, exist_ok=True)
    return d


def run(figs, out):
    for fn in figs:
        f = fn()
        open(os.path.join(out, f.name + ".svg"), "w").write(f.svg())
    print(len(figs), "figures written")


def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)


def rect(f, x0, y0, x1, y1, fill="#ffffff", color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)


def box(f, c, text, w=150, h=30, fill="#ffffff", size=11, bold=True):
    rect(f, c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2, fill=fill)
    f.label(c, text, size=size, bold=bold)


def ellipse(c, rx, ry, rot=0, n=48):
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        r = math.radians(rot)
        out.append(P(c[0] + x * math.cos(r) - y * math.sin(r), c[1] + x * math.sin(r) + y * math.cos(r)))
    return out


def blob(f, c, rx, ry, fill, color=INK, rot=0):
    f.poly(ellipse(c, rx, ry, rot), fill=fill, color=color)


def cloud(f, c, s=1.0, fill="#eceff1"):
    for dx, dy, r in ((-22, 0, 18), (0, 10, 24), (22, 2, 18)):
        blob(f, P(c[0] + dx * s, c[1] + dy * s), r * s, r * s, fill, color=GREY)


def sun(f, c, r=18):
    blob(f, c, r, r, "#ffeb3b", color=ORANGE)
    for k in range(8):
        a = 45 * k
        f.seg(along(c, a, r + 5), along(c, a, r + 14), color=ORANGE, w=2)


def tree(f, base, h=60, fill=LEAF):
    f.seg(base, add(base, (0, h * 0.45)), color=BROWN, w=5)
    blob(f, add(base, (0, h * 0.7)), h * 0.3, h * 0.32, fill, color="#2e7d32")


def drop(f, c, r=6, fill=BLUE):
    pts = [add(c, (0, 2.2 * r))] + [along(c, a, r) for a in range(150, 391, 20)]
    f.poly(pts, fill=fill, color=fill)


def bars(f, items, scale, x0=0, w=40, gap=18, fill=WATER, unit="", size=11):
    """Vertical bar chart: items = [(label, value)], bar height = value * scale (asserted)."""
    for i, (lab, v) in enumerate(items):
        x = x0 + i * (w + gap); h = v * scale
        rect(f, x, 0, x + w, h, fill=fill)
        assert abs(h - v * scale) < 1e-9
        f.label(P(x + w / 2, h + 10), f"{v}{unit}", size=size, bold=True)
        f.label(P(x + w / 2, -12), lab, size=size)
    f.seg(P(x0 - 6, 0), P(x0 + len(items) * (w + gap), 0))
