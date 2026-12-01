"""Figures for class 6 science Ch 6, Materials Around Us. Each picture is drawn from a property table so the drawing
and the answers can't disagree: `SEE` (transparent / translucent / opaque) decides how much of the object behind shows;
`SOLUBLE` decides whether a tumbler is clear or has a layer at the bottom or top; `BOUNCE` orders the balls."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WATER, GREY, RED, GREEN = "#bbdefb", "#90a4ae", "#e53935", "#43a047"

SEE = {"window glass": "transparent", "butter paper": "translucent", "wooden board": "opaque",
       "frosted glass": "translucent", "glass tumbler": "transparent", "eraser": "opaque", "air": "transparent", "water": "transparent"}
SOLUBLE = {"sugar": "dissolves", "salt": "dissolves", "chalk powder": "settles", "sand": "settles", "sawdust": "floats"}
BOUNCE = {"tennis ball": 70, "cricket ball": 35, "hand exercise ball": 12}   # bounce height as % of drop height (rough)

def star(f, c, r, fill):
    f.poly([along(c, 90 + 36 * k, r if k % 2 == 0 else r * 0.45) for k in range(10)], fill=fill)

@fig
def see_through():
    """A star behind three sheets: seen clearly through a transparent sheet, faintly through a translucent one, not at all through an opaque one."""
    f = Fig("see_through")
    for i, (name, kind, col) in enumerate([("window glass", "transparent", "#e3f2fd"), ("butter paper", "translucent", "#f5f5f5"), ("wooden board", "opaque", "#a1887f")]):
        ox = i * 200
        assert SEE[name] == kind
        star(f, P(ox, 60), 34, "#fbc02d")
        f.poly([P(ox - 60, 0), P(ox + 60, 0), P(ox + 60, 120), P(ox - 60, 120)], fill=col, color=INK)
        if kind == "transparent": star(f, P(ox, 60), 34, "#fbc02d")
        elif kind == "translucent":
            star(f, P(ox, 60), 30, "#fff3c4")
        f.label(P(ox, -18), f"{name}: {kind}", size=11, bold=True)
        f.label(P(ox, -34), {"transparent": "seen clearly", "translucent": "seen, but not clearly", "opaque": "not seen at all"}[kind], size=10)
    return f

@fig
def dissolving():
    """Five tumblers after stirring: sugar and salt disappear (dissolve); chalk and sand settle; sawdust floats."""
    f = Fig("dissolving")
    rnd = random.Random(2)
    for i, (m, r) in enumerate(SOLUBLE.items()):
        ox = i * 110
        f.poly([P(ox - 35, 0), P(ox + 35, 0), P(ox + 35, 90), P(ox - 35, 90)], fill=WATER, color=WATER)
        f.seg(P(ox - 35, 0), P(ox - 35, 110)); f.seg(P(ox + 35, 0), P(ox + 35, 110)); f.seg(P(ox - 35, 0), P(ox + 35, 0))
        if r == "settles":
            for k in range(40): f.dot(P(ox + rnd.uniform(-30, 30), rnd.uniform(2, 10)), color="#ffffff" if m == "chalk powder" else "#a1887f")
        if r == "floats":
            for k in range(25): f.dot(P(ox + rnd.uniform(-30, 30), rnd.uniform(84, 92)), color="#8d6e63")
        f.label(P(ox, -18), m, size=11, bold=True)
        f.label(P(ox, -34), {"dissolves": "disappears: soluble", "settles": "settles: insoluble", "floats": "floats: insoluble"}[r], size=10, color=GREEN if r == "dissolves" else RED)
    assert [m for m, r in SOLUBLE.items() if r == "dissolves"] == ["sugar", "salt"]
    return f

@fig
def bounce():
    """Balls of the same size dropped from the same height bounce to different heights."""
    f = Fig("bounce")
    H = 150
    f.seg(P(-60, 0), P(420, 0), color=INK, w=2)
    f.seg(P(-40, 0), P(-40, H), color=GREY, w=1, dash="4,3"); f.label(P(-46, H), "drop height", anchor="end", size=10)
    order = sorted(BOUNCE, key=lambda k: -BOUNCE[k])
    assert order == ["tennis ball", "cricket ball", "hand exercise ball"]
    for i, b in enumerate(BOUNCE):
        x = i * 140 + 40
        h = H * BOUNCE[b] / 100
        f.circle(P(x, h + 12), 12, color=INK, w=2)
        f.seg(P(x + 20, 0), P(x + 20, h), color=GREEN, w=2)
        f.label(P(x, -16), b, size=11, bold=True)
        f.label(P(x, -32), {"tennis ball": "high", "cricket ball": "medium", "hand exercise ball": "low"}[b], size=10)
    return f

@fig
def tumbler_materials():
    """Materials for a tumbler must hold water: glass, steel, copper, clay, plastic yes; paper, cloth no."""
    f = Fig("tumbler_materials")
    good = ["glass", "steel", "copper", "brass", "clay", "plastic"]
    bad = ["cloth", "paper (uncoated)", "sponge"]
    f.poly([P(-30, -40), P(30, -40), P(36, 40), P(-36, 40)], fill="#e3f2fd")
    f.label(P(0, 0), "tumbler", size=11, bold=True)
    for i, m in enumerate(good):
        a = 150 - i * 20; p = along(P(0, 0), a, 140)
        f.seg(along(P(0, 0), a, 45), along(p, a + 180, 30), color=GREEN, w=1.4); f.label(p, m, size=11, color="#2e7d32", bold=True)
    for i, m in enumerate(bad):
        a = -30 - i * 25; p = along(P(0, 0), a, 140)
        f.seg(along(P(0, 0), a, 45), along(p, a + 180, 40), color=RED, w=1.4, dash="4,3"); f.label(p, m + " ✗", size=11, color=RED)
    f.label(P(0, -175), "a tumbler must hold water without leaking or going soft", size=11)
    return f

@fig
def volume_tumblers():
    """Two identical tumblers: one half full, one nearly full: the water takes up different amounts of space (volume)."""
    f = Fig("volume_tumblers")
    for i, lev in enumerate([50, 92]):
        ox = i * 150
        f.poly([P(ox - 35, 0), P(ox + 35, 0), P(ox + 35, lev), P(ox - 35, lev)], fill=WATER, color=WATER)
        f.seg(P(ox - 35, 0), P(ox - 35, 100)); f.seg(P(ox + 35, 0), P(ox + 35, 100)); f.seg(P(ox - 35, 0), P(ox + 35, 0))
        f.label(P(ox, -18), "(a) half full: less volume" if i == 0 else "(b) nearly full: more volume", size=11, bold=True)
    return f

@fig
def matter():
    """Matter has mass and takes up space; light, heat and sound are not matter."""
    f = Fig("matter")
    f.poly([P(-200, 0), P(0, 0), P(0, 120), P(-200, 120)], fill="#e8f5e9")
    f.label(P(-100, 104), "matter: has mass and volume", size=11, bold=True)
    for j, t in enumerate(["water", "sand, pebbles", "a cup, a book", "air (yes!)", "you"]): f.label(P(-100, 80 - j * 18), t, size=10)
    f.poly([P(20, 0), P(220, 0), P(220, 120), P(20, 120)], fill="#fff3e0")
    f.label(P(120, 104), "not matter", size=11, bold=True)
    for j, t in enumerate(["light", "heat", "sound", "a shadow", "a thought"]): f.label(P(120, 80 - j * 18), t, size=10)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
