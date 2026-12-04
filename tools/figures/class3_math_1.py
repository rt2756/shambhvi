"""Figures for class 3 maths Ch 1, What's in a Name? The tally pictures count the marks they draw
and assert the total; the letter-count bars are computed from the words themselves."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WALL, BAR = "#e8c4a0", "#90caf9"

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def tally(f, n, x0, y0, gate=True, per_row=5, struck=0, h=34):
    """Draw n marks in groups of 5 (a 'gate' has a slash across 4 marks). Returns marks drawn."""
    drawn = 0
    for g in range((n + 4) // 5):
        r, c = divmod(g, per_row)
        gx, gy = x0 + c * 70, y0 - r * 52
        k = min(5, n - 5 * g)
        upright = 4 if (gate and k == 5) else k
        for i in range(upright):
            f.seg(P(gx + i * 10, gy), P(gx + i * 10, gy + h), w=2.6); drawn += 1
        if gate and k == 5:
            f.seg(P(gx - 6, gy + 6), P(gx + 36, gy + h - 6), w=2.6, color=ASK); drawn += 1
    return drawn

@fig
def wall_47():
    f = Fig("wall_47")
    box(f, -20, -130, 330, 200, fill=WALL)
    assert tally(f, 47, 0, 20, gate=False, per_row=4) == 47
    return f

@fig
def hemant_tally():
    f = Fig("hemant_tally")
    f.label(P(0, 60), "Cows: 36", anchor="start", bold=True)
    assert tally(f, 36, 0, 0) == 36
    f.label(P(0, -84), "Sheep: 23", anchor="start", bold=True)
    assert tally(f, 23, 0, -144) == 23
    return f

ANIMALS = ["tiger", "snake", "dog", "lion", "goat", "elephant", "ox", "deer", "monkey", "rat"]
@fig
def animal_letters():
    f = Fig("animal_letters")
    for i, a in enumerate(sorted(ANIMALS, key=len)):
        y = -i * 30
        f.label(P(-10, y + 11), a, anchor="end", size=14)
        for k in range(len(a)):
            box(f, k * 26, y, 24, 22, fill=BAR)
            f.text(P(k * 26 + 12, y + 11), a[k], size=13)
        f.label(P(len(a) * 26 + 8, y + 11), str(len(a)), anchor="start", bold=True, color=GIVEN)
    assert max(ANIMALS, key=len) == "elephant" and min(ANIMALS, key=len) == "ox"
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
