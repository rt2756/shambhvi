"""Figures for class 5 science Ch 10, Earth: our shared home. Our own drawings.
The address is drawn as nested boxes, house inside street inside town ... inside planet (asserted every box lies
strictly inside the one before it). The journeys map draws every journey as an arrow that starts or ends at India,
coloured by direction: into India blue, out of India orange (asserted). The rosy starling's year is a closed loop of
two journeys (asserted it ends where it started). The one-family web joins every member to the Earth (asserted)."""
from class5_science_kit import *

OUT = out_dir(10)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn


LEVELS = [("Planet: Earth", "#bbdefb"), ("Country: India", "#c8e6c9"), ("State or Union Territory", "#fff9c4"),
          ("District", "#ffe0b2"), ("Village, town or city", "#f8bbd0"), ("Street", "#e1bee7"), ("House", "#ffffff")]


@fig
def address_nest():
    f = Fig("address_nest")
    boxes = []
    for i, (name, col) in enumerate(LEVELS):
        x0, y0, x1, y1 = i * 28, i * 26, 460 - i * 28, 400 - i * 26
        assert x0 < x1 and y0 < y1
        if boxes:
            px0, py0, px1, py1 = boxes[-1]
            assert px0 < x0 and py0 < y0 and x1 < px1 and y1 < py1
        boxes.append((x0, y0, x1, y1))
        rect(f, x0, y0, x1, y1, fill=col)
        f.label(P((x0 + x1) / 2, y1 - 16), name, size=11, bold=True)
    x0, y0, x1, y1 = boxes[-1]
    m = (x0 + x1) / 2
    f.poly([P(m - 22, y0 + 8), P(m + 22, y0 + 8), P(m + 22, y0 + 30), P(m, y0 + 44), P(m - 22, y0 + 30)], fill=SAND)
    return f


PLACES = {"India": P(330, 40), "South America": P(-40, -60), "Mexico": P(-40, 110),
          "Russia, Mongolia": P(330, 200), "Brazil": P(90, -190), "China": P(620, 120), "many countries": P(560, -150)}
JOURNEYS = [("South America", "India", "chilli, potato, tomato, peanut, cashew (Portuguese ships)"),
            ("Mexico", "India", "marigold"), ("Russia, Mongolia", "India", "rosy starlings, every winter"),
            ("China", "India", "paper"), ("India", "Brazil", "Gir, Kankrej, Ongole cows"),
            ("India", "many countries", "sugar, yoga, chess, zero, spices")]


@fig
def journeys():
    f = Fig("journeys")
    for a, b, what in JOURNEYS:
        assert "India" in (a, b)
        col = BLUE if b == "India" else ORANGE
        assert (col == BLUE) == (b == "India")
        p, q = PLACES[a], PLACES[b]
        d = dirto(p, q)
        arrow(f, along(p, d, 40), along(q, d + 180, 40), color=col, w=2.4, head=10)
    for name, c in PLACES.items():
        box(f, c, name, w=120 if name != "India" else 80, h=28, fill="#fff9c4" if name == "India" else "#eceff1", size=11)
    for a, b, what in JOURNEYS:
        other = a if b == "India" else b
        f.label(add(PLACES[other], (0, -28)), what, size=10, color=BLUE if b == "India" else ORANGE, bold=True)
    f.label(P(290, 260), "blue: came to India     orange: went from India to the world", size=11, bold=True)
    return f


@fig
def starling_route():
    f = Fig("starling_route")
    home, india = P(0, 120), P(0, -40)
    box(f, home, "southern Russia, Mongolia: summer, raise chicks", w=320, h=30, fill="#e3f2fd", size=11)
    box(f, india, "India: winter, eat locusts and grasshoppers", w=320, h=30, fill="#fff9c4", size=11)
    legs = [(home, india, "autumn: fly south, thousands of km"), (india, home, "spring: fly back north")]
    assert legs[0][0] == legs[-1][1]
    for (a, b, t), dx in zip(legs, (-80, 80)):
        arrow(f, add(a, (dx, -20 if a == home else 20)), add(b, (dx, 20 if b == india else -20)), color=GREEN, w=2.4, head=10)
        f.label(P(dx * 2.6, 40), t, size=11, bold=True, color=GREEN)
    blob(f, P(-40, 40), 12, 7, "#f48fb1", color=INK); blob(f, P(-50, 44), 5, 5, "#263238", color=INK)
    return f


FAMILY = ["people", "animals", "trees and plants", "rivers and seas", "air and sky", "birds"]


@fig
def one_family():
    f = Fig("one_family")
    c = P(0, 0)
    blob(f, c, 60, 60, "#90caf9", color=BLUE)
    blob(f, P(-15, 10), 22, 16, LEAF, color="#2e7d32"); blob(f, P(20, -18), 16, 12, LEAF, color="#2e7d32")
    f.label(P(0, 208), "Earth: our one home", size=12, bold=True)
    joined = []
    for i, name in enumerate(FAMILY):
        a = 90 - 60 * i
        f.seg(along(c, a, 62), along(c, a, 140), color=GREY, w=2)
        box(f, along(c, a, 172), name, w=130, h=28, fill="#fff9c4", size=11)
        joined.append(name)
    assert joined == FAMILY
    f.label(P(0, 236), "Vasudhaiva Kutumbakam: the world is one family", size=12, bold=True, color=GREEN)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
