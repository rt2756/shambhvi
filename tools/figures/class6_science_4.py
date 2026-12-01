"""Figures for class 6 science Ch 4, Exploring Magnets. `force(p, q)` says whether two facing poles attract or repel,
and every picture of two magnets is drawn from it; the iron-filings picture puts filings densest at the poles
(`filings_at(x)` grows towards the ends); the three-magnet puzzle (Q11) assigns poles so that every pair of touching
ends is unlike (they hold together), starting from end 5 = N, and asserts it."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class6", "science", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLUE, GREY, GREEN = "#e53935", "#1e88e5", "#90a4ae", "#43a047"

def force(p, q): return "attract" if p != q else "repel"
def other(p): return "S" if p == "N" else "N"

def arrow(f, a, b, color=INK, w=2, head=8):
    f.seg(a, b, color=color, w=w); d = dirto(a, b)
    for s in (1, -1): f.seg(along(b, d + 180 + 25 * s, head), b, color=color, w=w)

def bar(f, c, L=120, H=26, left="N", ang=0, label=True):
    """A bar magnet centred at c, at angle ang; `left` is the pole at the start end."""
    d = unit(ang); n = unit(ang + 90)
    a = add(c, mul(d, -L / 2)); m = c; b = add(c, mul(d, L / 2))
    def q(p0, p1):
        return [add(p0, mul(n, -H / 2)), add(p1, mul(n, -H / 2)), add(p1, mul(n, H / 2)), add(p0, mul(n, H / 2))]
    col = {"N": RED, "S": BLUE}
    f.poly(q(a, m), fill=col[left]); f.poly(q(m, b), fill=col[other(left)])
    if label:
        f.label(add(a, mul(d, 14)), left, size=12, bold=True, color="#ffffff")
        f.label(add(b, mul(d, -14)), other(left), size=12, bold=True, color="#ffffff")
    return a, b

@fig
def shapes():
    f = Fig("shapes")
    bar(f, P(0, 0)); f.label(P(0, -30), "bar magnet", size=11)
    ox = 190
    for s in (-1, 1):
        f.poly([P(ox + s * 30 - 12, -10), P(ox + s * 30 + 12, -10), P(ox + s * 30 + 12, 40), P(ox + s * 30 - 12, 40)], fill=RED if s < 0 else BLUE)
    f.carc(P(ox, 40), 30, 0, 180, color=GREY, w=24)
    f.label(P(ox - 30, -2), "N", size=12, bold=True, color="#ffffff"); f.label(P(ox + 30, -2), "S", size=12, bold=True, color="#ffffff")
    f.label(P(ox, -30), "U-shaped magnet", size=11)
    ox = 340
    f.circle(P(ox, 10), 30, color=GREY, w=14); f.circle(P(ox, 10), 10, color=INK, w=1)
    f.label(P(ox, -30), "ring magnet", size=11)
    return f

def filings_at(t):
    """Number of filings sticking near position t along the magnet (t = 0 middle, 1 = end)."""
    return int(2 + 22 * t ** 4)

@fig
def filings():
    f = Fig("filings")
    bar(f, P(0, 0), L=240, H=30)
    rnd = random.Random(4)
    counts = []
    for k in range(-10, 11):
        t = abs(k) / 10; n = filings_at(t); counts.append(n)
        for _ in range(n):
            x = k * 12 + rnd.uniform(-5, 5)
            side = rnd.choice((-1, 1))
            y = side * (16 + rnd.uniform(0, 10 * (0.3 + t)))
            a = rnd.uniform(0, 180)
            f.seg(along(P(x, y), a, 3), along(P(x, y), a + 180, 3), color="#424242", w=1)
    assert counts[0] > 5 * counts[10] and counts[-1] == counts[0]
    f.label(P(0, -60), "most filings cling to the ends: the poles", size=11, bold=True)
    return f

@fig
def suspended():
    """A bar magnet hung by a thread at its middle comes to rest pointing north-south."""
    f = Fig("suspended")
    f.seg(P(-120, 150), P(120, 150), color="#8d6e63", w=4)
    f.seg(P(0, 150), P(0, 40), color=GREY, w=1.4)
    bar(f, P(0, 30), L=140, ang=90 - 90, left="S")
    f.label(P(-90, 30), "south", anchor="end", size=11); f.label(P(90, 30), "north", anchor="start", size=11)
    f.seg(P(-110, -20), P(110, -20), color=GREY, w=1.2, dash="5,4")
    f.label(P(0, -36), "it settles along the north-south line, N pole pointing north", size=11)
    return f

@fig
def compass():
    f = Fig("compass")
    f.circle(P(0, 0), 70, color=INK, w=3); f.circle(P(0, 0), 60, color=GREY, w=1)
    for t, lab in ((90, "N"), (270, "S"), (0, "E"), (180, "W")):
        f.label(along(P(0, 0), t, 48), lab, size=13, bold=True)
    f.poly([P(0, 40), P(6, 0), P(0, -2), P(-6, 0)], fill=RED)
    f.poly([P(0, -40), P(6, 0), P(0, 2), P(-6, 0)], fill="#cfd8dc")
    f.dot(P(0, 0))
    f.label(P(0, -90), "red end of the needle points north", size=11)
    return f

@fig
def make_needle():
    """Stroke a needle 30-40 times from the same end with the same pole, lifting the magnet clear each time;
    then push it through a cork floating in water: a home-made compass."""
    f = Fig("make_needle")
    f.seg(P(-100, 0), P(100, 0), color="#9e9e9e", w=3)
    bar(f, P(-60, 34), L=70, H=20, left="N", ang=0, label=False)
    f.label(P(-90, 34), "N", size=11, bold=True, color="#ffffff")
    arrow(f, P(-40, 54), P(90, 54), color=GREEN); arrow(f, P(90, 70), P(-80, 90), color=GREY, w=1.4)
    f.label(P(0, 104), "stroke one way, lift clear, start again from the same end", size=10)
    ox = 260
    f.poly([P(ox - 70, -40), P(ox + 70, -40), P(ox + 70, 0), P(ox - 70, 0)], fill="#bbdefb", color="#bbdefb")
    f.seg(P(ox - 70, -40), P(ox - 70, 20)); f.seg(P(ox + 70, -40), P(ox + 70, 20)); f.seg(P(ox - 70, -40), P(ox + 70, -40))
    f.poly([P(ox - 14, -6), P(ox + 14, -6), P(ox + 14, 10), P(ox - 14, 10)], fill="#d7a86e")
    f.seg(P(ox - 50, 6), P(ox + 50, 6), color="#616161", w=2)
    f.label(P(ox, -58), "needle through a cork, floating", size=10)
    return f

@fig
def poles_pairs():
    f = Fig("poles_pairs")
    cases = [("N", "S"), ("S", "N"), ("N", "N"), ("S", "S")]
    for i, (p, q) in enumerate(cases):
        y = -i * 50
        bar(f, P(-80, y), L=100, H=22, left=other(p))
        bar(f, P(80, y), L=100, H=22, left=q)
        r = force(p, q)
        if r == "attract":
            arrow(f, P(-20, y + 18), P(-6, y + 18), color=GREEN); arrow(f, P(20, y + 18), P(6, y + 18), color=GREEN)
        else:
            arrow(f, P(-8, y + 18), P(-26, y + 18), color=RED); arrow(f, P(8, y + 18), P(26, y + 18), color=RED)
        f.label(P(160, y), f"{p}–{q}: {r}", anchor="start", size=12, bold=True, color=GREEN if r == "attract" else RED)
    assert force("N", "S") == "attract" and force("S", "S") == "repel"
    return f

@fig
def compass_deflect():
    """A magnet's N pole near the compass needle's N end pushes it away; its S pole pulls it closer.
    A sheet of wood, card, plastic or glass in between makes no difference."""
    f = Fig("compass_deflect")
    for i, pole in enumerate(["N", "S"]):
        ox = i * 260
        f.circle(P(ox, 0), 40, color=INK, w=2)
        ang = 90 + (-40 if force(pole, "N") == "repel" else 30)
        f.poly([along(P(ox, 0), ang, 30), along(P(ox, 0), ang + 90, 4), along(P(ox, 0), ang + 180, 4), along(P(ox, 0), ang - 90, 4)], fill=RED)
        bar(f, P(ox - 10, 110), L=90, H=20, left=other(pole), ang=0, label=False)
        f.label(P(ox + 25, 110), pole, size=12, bold=True, color="#ffffff")
        f.label(P(ox, -58), f"{pole} pole brought near: needle's N end {'pushed away' if pole == 'N' else 'pulled closer'}", size=10)
    return f

@fig
def three_magnets():
    """Q11: three bar magnets: a top bar (ends 1, 2), a vertical bar (ends 3 top, 4 bottom) and a bottom bar (ends 5 = N, 6).
    Touching ends must be unlike poles, or the arrangement would push apart."""
    f = Fig("three_magnets")
    ends = {5: "N"}
    ends[6] = other(ends[5])
    ends[4] = other(ends[5])       # 4 touches the bottom magnet next to end 5
    ends[3] = other(ends[4])
    ends[2] = other(ends[3])       # 2 touches end 3
    ends[1] = other(ends[2])
    assert force(ends[4], ends[5]) == "attract" and force(ends[2], ends[3]) == "attract"
    assert [ends[k] for k in (1, 2, 3, 4, 6)] == ["N", "S", "N", "S", "S"]
    bar(f, P(-60, 150), L=120, H=20, left=ends[1])
    bar(f, P(10, 70), L=140, H=20, left=ends[4], ang=90)
    bar(f, P(70, -10), L=120, H=20, left=ends[5])
    for k, p, anc in ((1, P(-130, 150), "end"), (2, P(10, 172), "middle"), (3, P(30, 140), "start"), (4, P(30, 8), "start"), (5, P(-2, -10), "end"), (6, P(140, -10), "start")):
        f.label(p, f"{k} = {ends[k]}", anchor=anc, size=11, bold=True)
    return f

@fig
def ring_magnets():
    """Q10: magnet X floats above Y because the faces that meet are like poles; turn X over and it drops onto Y."""
    f = Fig("ring_magnets")
    for i, flip in enumerate([False, True]):
        ox = i * 220
        f.poly([P(ox - 6, 0), P(ox + 6, 0), P(ox + 6, 150), P(ox - 6, 150)], fill="#d7a86e")
        def ring(y, bottom):
            f.poly([P(ox - 40, y), P(ox + 40, y), P(ox + 40, y + 12), P(ox - 40, y + 12)], fill=RED if bottom == "N" else BLUE)
            f.poly([P(ox - 40, y + 12), P(ox + 40, y + 12), P(ox + 40, y + 24), P(ox - 40, y + 24)], fill=RED if other(bottom) == "N" else BLUE)
        ring(10, "S")                         # Y: top face N
        xb = "S" if flip else "N"             # X's bottom face
        floats = force("N", xb) == "repel"
        ring(80 if floats else 34, xb)
        f.label(P(ox + 50, 22), "Y", anchor="start", size=12, bold=True)
        f.label(P(ox + 50, 92 if floats else 46), "X", anchor="start", size=12, bold=True)
        f.label(P(ox, -18), "like faces meet: X floats" if floats else "X turned over: it drops onto Y", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
