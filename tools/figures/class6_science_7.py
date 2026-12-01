"""Figures for class 6 science Ch 7, Temperature and its Measurement. `thermo()` draws a laboratory thermometer
from its range, the size of one small division and a reading, and asserts the reading falls on the scale; the
fever chart plots Table 7.4 and asserts the highest value (40.0 °C, day one, 7 pm) and the day the fever ends."""
import os, sys, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "7")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLUE, GREY, GREEN, GLASS = "#e53935", "#1e88e5", "#90a4ae", "#43a047", "#fff8e1"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def thermo(f, x, y0, lo, hi, div, reading=None, k=6, label_every=10, vertical=True):
    """Laboratory thermometer: scale from lo to hi in steps of `div` degrees; k pixels per degree."""
    L = (hi - lo) * k
    f.poly([P(x - 9, y0), P(x + 9, y0), P(x + 9, y0 + L + 20), P(x - 9, y0 + L + 20)], fill=GLASS)
    f.poly([along(P(x, y0 - 8), t, 11) for t in range(0, 360, 20)], fill=RED)
    n = int(round((hi - lo) / div))
    for i in range(n + 1):
        t = lo + i * div; y = y0 + 10 + (t - lo) * k
        big = abs((t / label_every) - round(t / label_every)) < 1e-9
        f.seg(P(x + 9, y), P(x + 9 - (9 if big else 5), y), color=INK, w=1 if big else 0.6)
        if big: f.label(P(x + 14, y), f"{t:g}", anchor="start", size=9)
    if reading is not None:
        assert lo <= reading <= hi and (Fr(str(reading)) - Fr(str(lo))) % (Fr(str(div)) / 2) == 0   # on a mark or halfway
        f.poly([P(x - 2, y0 - 2), P(x + 2, y0 - 2), P(x + 2, y0 + 10 + (reading - lo) * k), P(x - 2, y0 + 10 + (reading - lo) * k)], fill=RED, color=RED)
    return y0 + 10

@fig
def three_bowls():
    """Right hand in warm water (A), left in ice-cold water (C); then both into tap water (B): it feels cool to the right hand, warm to the left."""
    f = Fig("three_bowls")
    for i, (lab, col, t) in enumerate([("A: warm", "#ffccbc", "warm"), ("B: tap water", "#e3f2fd", "tap"), ("C: ice-cold", "#b3e5fc", "cold")]):
        ox = i * 150
        f.poly([P(ox - 55, 0), P(ox + 55, 0), P(ox + 65, 50), P(ox - 65, 50)], fill=col)
        f.label(P(ox, -16), lab, size=12, bold=True)
    f.label(P(150, 74), "after 1–2 minutes, put both hands in B:", size=11)
    f.label(P(150, 92), "the right hand (from A) feels B is cool; the left hand (from C) feels B is warm", size=11, color=RED)
    return f

@fig
def lab_thermometer():
    """A laboratory thermometer, range −10 °C to 110 °C; between 0 and 10 °C there are 10 divisions, so each is 1 °C."""
    f = Fig("lab_thermometer")
    thermo(f, 0, 0, -10, 110, 1, reading=34, k=3)
    assert Fr(10, 10) == 1
    f.label(P(40, 200), "range: −10 °C to 110 °C", anchor="start", size=11, bold=True)
    f.label(P(40, 180), "0 to 10 °C: 10 divisions, so 1 division = 1 °C", anchor="start", size=11)
    f.label(P(40, 160), "reading here: 34 °C", anchor="start", size=11, color=RED)
    return f

@fig
def correct_use():
    """Correct: thermometer upright, bulb fully in the water, not touching the bottom or sides; eye level with the top of the column."""
    f = Fig("correct_use")
    f.poly([P(-60, 0), P(60, 0), P(60, 90), P(-60, 90)], fill="#ffccbc", color="#ffccbc")
    f.seg(P(-60, 0), P(-60, 120)); f.seg(P(60, 0), P(60, 120)); f.seg(P(-60, 0), P(60, 0))
    f.poly([P(-5, 30), P(5, 30), P(5, 230), P(-5, 230)], fill=GLASS)
    f.poly([along(P(0, 26), t, 7) for t in range(0, 360, 30)], fill=RED)
    f.poly([P(-1.5, 26), P(1.5, 26), P(1.5, 170), P(-1.5, 170)], fill=RED, color=RED)
    f.circle(P(110, 170), 8, color=INK, w=2); f.seg(P(102, 170), P(8, 170), color=GREEN, w=1.2, dash="4,3")
    f.label(P(124, 170), "eye level with the column", anchor="start", size=10)
    f.label(P(76, 30), "bulb under water, not touching", anchor="start", size=10)
    f.label(P(76, 12), "the bottom or the sides", anchor="start", size=10)
    f.label(P(0, -18), "upright, read while still in the water", size=11, bold=True)
    return f

@fig
def students():
    """Q5 (our redraw): four ways of dipping a thermometer: 1 tilted; 2 upright, bulb in the middle of the water; 3 bulb touching the bottom; 4 bulb against the side near the surface."""
    f = Fig("students")
    for i, (bx, by, ang) in enumerate([(0, 40, 60), (0, 40, 90), (0, 4, 90), (-26, 70, 90)]):
        ox = i * 140
        f.poly([P(ox - 32, 0), P(ox + 32, 0), P(ox + 32, 80), P(ox - 32, 80)], fill="#e3f2fd", color="#e3f2fd")
        f.seg(P(ox - 32, 0), P(ox - 32, 100)); f.seg(P(ox + 32, 0), P(ox + 32, 100)); f.seg(P(ox - 32, 0), P(ox + 32, 0))
        b = P(ox + bx, by); top = along(b, ang, 150)
        f.seg(b, top, color="#c49157", w=6); f.dot(b, color=RED)
        f.label(P(ox, -18), f"Student {i + 1}", size=11, bold=True)
    return f

@fig
def q6_answers():
    """Q6: columns at 14 °C, 17 °C and 7.5 °C on thermometers with 1 °C divisions (7.5 lies halfway between 7 and 8)."""
    f = Fig("q6_answers")
    for i, t in enumerate([14, 17, 7.5]):
        x = i * 110
        thermo(f, x, 0, -10, 30, 1, reading=t, k=6)
        f.label(P(x, 270), f"{t:g} °C", size=12, bold=True, color=RED)
    return f

@fig
def fever_chart():
    """Q9: Vaishnavi's temperature over three days (Table 7.4)."""
    f = Fig("fever_chart")
    data = {"One": [38.0, 37.8, 38.0, 38.0, 40.0, 39.0], "Two": [38.6, 38.8, 39.0, 39.0, 39.0, 38.0], "Three": [37.6, 37.4, 37.2, 37.0, 36.8, 36.6]}
    times = ["7am", "10am", "1pm", "4pm", "7pm", "10pm"]
    pts = []
    for d, vals in data.items():
        for t, v in zip(times, vals): pts.append((d, t, v))
    hi = max(pts, key=lambda p: p[2])
    assert hi == ("One", "7pm", 40.0)
    assert all(v <= 37.6 for v in data["Three"]) and data["Three"][3] == 37.0
    kx, ky, base = 22, 60, 36.5
    f.seg(P(0, 0), P(len(pts) * kx, 0), w=1.4); f.seg(P(0, 0), P(0, (40.5 - base) * ky), w=1.4)
    for T in (37, 38, 39, 40):
        y = (T - base) * ky; f.seg(P(0, y), P(len(pts) * kx, y), color="#eeeeee", w=1); f.label(P(-6, y), f"{T} °C", anchor="end", size=10)
    yn = (37 - base) * ky; f.seg(P(0, yn), P(len(pts) * kx, yn), color=GREEN, w=1.2, dash="5,4"); f.label(P(len(pts) * kx + 4, yn), "normal 37 °C", anchor="start", size=10, color=GREEN)
    xy = [P((i + 0.5) * kx, (v - base) * ky) for i, (_, _, v) in enumerate(pts)]
    for a, b in zip(xy, xy[1:]): f.seg(a, b, color=RED, w=2)
    for p in xy: f.dot(p, color=RED)
    for j, d in enumerate(data): f.label(P((j * 6 + 3) * kx, -16), f"day {d.lower()}", size=11, bold=True)
    hx = xy[4]; f.label(P(hx[0], hx[1] + 14), "40.0 °C", size=10, bold=True, color=RED)
    return f

@fig
def q10_thermometers():
    """Q10: three thermometers with small divisions of 1 °C (a), 0.5 °C (b) and 2 °C (c). To read 22.5 °C you need (b)."""
    f = Fig("q10_thermometers")
    for i, div in enumerate([1, 0.5, 2]):
        x = i * 110
        thermo(f, x, 0, -10, 30, div, k=6)
        f.label(P(x, -30), f"({'abc'[i]})", size=12, bold=True)
    assert (Fr(225, 10) / Fr("0.5")).denominator == 1 and (Fr(225, 10) / 1).denominator != 1
    return f

@fig
def q13_scale():
    """Q13: a thermometer scale from 10 °C to 20 °C whose smallest division is 0.5 °C (20 divisions)."""
    f = Fig("q13_scale")
    k = 30
    f.poly([P(0, 0), P(10 * k, 0), P(10 * k, 30), P(0, 30)], fill=GLASS)
    n = int(10 / 0.5)
    assert n == 20
    for i in range(n + 1):
        t = 10 + i * 0.5; x = (t - 10) * k
        big = t == int(t)
        f.seg(P(x, 30), P(x, 30 - (14 if big and int(t) % 5 == 0 else (10 if big else 6))), color=INK, w=1 if big else 0.6)
        if big: f.label(P(x, 8), f"{int(t)}", size=10)
    f.label(P(150, -16), "10 °C to 20 °C: 20 divisions, each 0.5 °C", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
