"""Figures for class 5 science Ch 5, Our vibrant country. Our own drawings.
The flag is drawn 3 : 2 with three equal bands and a 24-spoke chakra whose width is about three-quarters of the
white band (asserted); the timeline places 1947, 1949 and 1950 events in date order (asserted); the currency
strip lists each note's monument and state from one table (asserted six notes, values rising); the garden/forest
picture counts kinds of living things (asserted the forest has more kinds)."""
import datetime
from class5_science_kit import *

OUT = out_dir(5)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

SAFFRON, NAVY, INDIA_GREEN = "#ff9933", "#000080", "#138808"


@fig
def flag():
    f = Fig("flag")
    W, H = 300, 200
    assert W * 2 == H * 3
    band = H / 3
    rect(f, 0, 2 * band, W, H, fill=SAFFRON); rect(f, 0, band, W, 2 * band, fill="#ffffff"); rect(f, 0, 0, W, band, fill=INDIA_GREEN)
    c, r = P(W / 2, H / 2), band * 0.75 / 2 * 1.0
    assert abs(2 * r / band - 0.75) < 1e-9
    f.circle(c, r, color=NAVY, w=2.5)
    for k in range(24):
        f.seg(c, along(c, 15 * k, r), color=NAVY, w=1)
    f.seg(P(-8, -40), P(-8, H + 10), color=BROWN, w=6)
    for y, t in ((H - band / 2, "saffron: strength and courage"), (H / 2, "white: peace and truth; chakra (24 spokes): duty"),
                 (band / 2, "green: growth and prosperity")):
        f.label(P(W + 14, y), t, anchor="start", size=11, bold=True)
    f.label(P(W / 2, -20), "length : width = 3 : 2", size=11)
    return f


EVENTS = [(datetime.date(1947, 8, 15), "15 Aug 1947", "India becomes free: Independence Day"),
          (datetime.date(1949, 11, 26), "26 Nov 1949", "the Constitution is accepted (Constitution Day)"),
          (datetime.date(1950, 1, 26), "26 Jan 1950", "the Constitution comes into force: Republic Day")]


@fig
def timeline():
    f = Fig("timeline")
    d0 = EVENTS[0][0]
    xs = [(d - d0).days * 0.5 for d, _, _ in EVENTS]
    assert xs == sorted(xs)
    f.seg(P(-20, 0), P(xs[-1] + 40, 0), w=3); arrow(f, P(xs[-1] + 20, 0), P(xs[-1] + 50, 0))
    for i, ((d, ds, what), x) in enumerate(zip(EVENTS, xs)):
        f.dot(P(x, 0), color=RED)
        y = 40 if i % 2 == 0 else -40
        f.seg(P(x, 0), P(x, y * 0.6), color=GREY)
        f.label(P(x, y), ds, size=12, bold=True, anchor="start" if i == 0 else "end" if i == 2 else "middle")
        f.label(P(x, y - 16 if y > 0 else y - 16), what, size=10, anchor="start" if i == 0 else "end" if i == 2 else "middle")
    return f


NOTES = [(10, "chocolate brown", "Sun Temple, Konark", "Odisha", "#8d6e63"), (20, "greenish yellow", "Ellora Caves", "Maharashtra", "#cddc39"),
         (50, "fluorescent blue", "Hampi, stone chariot", "Karnataka", "#4fc3f7"), (100, "lavender", "Rani ki Vav (stepwell)", "Gujarat", "#b39ddb"),
         (200, "bright yellow", "Sanchi Stupa", "Madhya Pradesh", "#ffeb3b"), (500, "stone grey", "Red Fort", "Delhi", "#9e9e9e")]


@fig
def currency_notes():
    f = Fig("currency_notes")
    vals = [n[0] for n in NOTES]
    assert len(NOTES) == 6 and vals == sorted(vals)
    for i, (v, colname, mon, st, col) in enumerate(NOTES):
        y = -i * 46
        rect(f, 0, y, 110, y + 36, fill=col)
        f.label(P(55, y + 18), f"₹{v}", size=14, bold=True)
        f.label(P(125, y + 24), mon, anchor="start", size=12, bold=True)
        f.label(P(125, y + 8), f"{st} · {colname}", anchor="start", size=10)
    f.label(P(170, 54), "monument on the back of each note (Mahatma Gandhi series)", size=11, bold=True)
    return f


GARDEN = ["rose", "lawn grass", "marigold"]
FOREST = ["sal tree", "bamboo", "fern", "creeper", "mushroom", "deer", "monkey", "hornbill", "beetle", "frog", "butterfly", "snake"]


@fig
def garden_forest():
    f = Fig("garden_forest")
    assert len(set(FOREST)) > len(set(GARDEN))
    for i, (name, kinds, fill) in enumerate([("a garden: few kinds, needs watering and care", GARDEN, "#f1f8e9"),
                                             ("a forest: many kinds that look after each other", FOREST, "#c8e6c9")]):
        ox = i * 330
        rect(f, ox, 0, ox + 300, 180, fill=fill)
        for k, n in enumerate(kinds):
            f.label(P(ox + 55 + (k % 3) * 95, 155 - (k // 3) * 36), n, size=11)
        f.label(P(ox + 150, -16), name, size=11, bold=True)
        f.label(P(ox + 150, -32), f"{len(kinds)} kinds", size=11, color=GREEN, bold=True)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
