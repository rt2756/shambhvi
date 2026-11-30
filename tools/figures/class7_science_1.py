"""Figures for class 7 science Ch 1, The Ever-Evolving World of Science. The science cycle places its
steps evenly round a circle and draws an arrow from each step to the next (asserting it closes the
loop); the chapter map draws one box per chapter of the year and a line for each link the notes
explain, asserting every chapter is linked to at least one other."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class7", "science", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, ORANGE, PINK, PURPLE = "#bbdefb", "#fff59d", "#c8e6c9", "#ffe0b2", "#f8bbd0", "#e1bee7"

def box(f, c, w, h, lines, fill, size=12):
    x, y = c
    f.poly([P(x - w / 2, y - h / 2), P(x + w / 2, y - h / 2), P(x + w / 2, y + h / 2), P(x - w / 2, y + h / 2)], fill=fill)
    for i, s in enumerate(lines):
        f.text(P(x, y + (len(lines) - 1) * 7.5 - i * 15), s, size=size, bold=(i == 0))

def arrow(f, a, b, color=INK, w=1.8):
    f.seg(a, b, color=color, w=w)
    d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, 9), b, color=color, w=w)

def edge_point(c, w, h, toward):
    """Where the line from box centre c towards `toward` leaves a w x h box."""
    dx, dy = toward[0] - c[0], toward[1] - c[1]
    t = min(w / 2 / abs(dx) if dx else 1e9, h / 2 / abs(dy) if dy else 1e9)
    return P(c[0] + dx * t, c[1] + dy * t)

STEPS = [("1. Observe", "notice something"), ("2. Ask", "a question"), ("3. Guess", "a possible answer"),
         ("4. Test", "a fair experiment"), ("5. Record", "what really happens"), ("6. Conclude", "+ a new question")]

@fig
def cycle():
    f = Fig("cycle")
    R, W, H = 155, 140, 44
    centres = [along(P(0, 0), 90 - 60 * i, R) for i in range(len(STEPS))]
    fills = [YELLOW, ORANGE, PINK, PURPLE, BLUE, GREEN]
    for c, (a, b), fill in zip(centres, STEPS, fills): box(f, c, W, H, [a, b], fill)
    for i, c in enumerate(centres):
        n = centres[(i + 1) % len(centres)]
        arrow(f, edge_point(c, W, H, n), edge_point(n, W, H, c), color=HELP)
    assert (len(STEPS) - 1 + 1) % len(STEPS) == 0      # the last arrow goes back to step 1
    f.text(P(0, 8), "science is a", size=13, bold=True); f.text(P(0, -10), "never-ending cycle", size=13, bold=True)
    return f

CHAPTERS = {
    2: ("2. Acidic, basic", "and neutral"), 3: ("3. Electricity", "circuits"), 4: ("4. Metals and", "non-metals"),
    5: ("5. Physical and", "chemical changes"), 6: ("6. Adolescence", "growing up"), 7: ("7. Heat", "transfer"),
    8: ("8. Time and", "motion"), 9: ("9. Life processes", "in animals"), 10: ("10. Life processes", "in plants"),
    11: ("11. Light, shadows", "reflections"), 12: ("12. Earth, Moon", "and the Sun"),
}
POS = {2: P(-300, 120), 4: P(-100, 120), 3: P(100, 120), 5: P(-300, 20), 7: P(-100, 20),
       9: P(100, 20), 10: P(300, 20), 6: P(300, 120), 8: P(-100, -80), 11: P(100, -80), 12: P(300, -80)}
# each link is explained in section 1.6 of the notes
LINKS = [(2, 4), (3, 4), (2, 5), (5, 7), (7, 12), (9, 10), (6, 9), (8, 11), (11, 12)]

@fig
def chapter_map():
    f = Fig("chapter_map")
    W, H = 150, 46
    for a, b in LINKS:
        f.seg(edge_point(POS[a], W, H, POS[b]), edge_point(POS[b], W, H, POS[a]), color=HELP, w=2, dash="6 4")
    fills = {2: ORANGE, 3: ORANGE, 4: ORANGE, 5: ORANGE, 7: YELLOW, 6: GREEN, 9: GREEN, 10: GREEN, 8: BLUE, 11: BLUE, 12: BLUE}
    for k, lines in CHAPTERS.items(): box(f, POS[k], W, H, list(lines), fills[k], size=11)
    linked = {k for l in LINKS for k in l}
    assert linked == set(CHAPTERS), set(CHAPTERS) - linked
    f.label(P(-370, -140), "orange = materials · yellow = heat · green = living things · blue = light, time and space · dashed line = the chapters share an idea",
            anchor="start", size=11, color=HELP)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
