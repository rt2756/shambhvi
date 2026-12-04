"""Figures for class 10 science Ch 11, Electricity. Circuit diagrams are drawn from our own component positions with
the standard symbols; every number written on a figure is computed here, and the circuit rules are asserted: in series
the same current flows through each resistor and the voltages add up to the battery's; in parallel each branch has the
battery's voltage and the branch currents add up to the total; the equivalent resistances match R = R1 + R2 + ... and
1/R = 1/R1 + 1/R2 + .... The V-I graph's best straight line through the origin is fitted to the data and its slope
asserted (about 3.3 ohms). The wires' currents follow R = rho l / A. Resistivities are plotted on a 'times 10' scale and
asserted to be in order: metals < alloys < insulators."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, blob, box, ellipse, rrect, pointer, GREY, BLUE, RED, GREEN, ORANGE, PURPLE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "11")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

WIRE = INK
CUR = "#e53935"
ELEC = "#1e88e5"


def nrm(a, b):
    L = dist(a, b); return ((b[0] - a[0]) / L, (b[1] - a[1]) / L)


def perp(d): return (-d[1], d[0])


def flow_arrow(f, a, b, color=CUR, at=0.5, head=8, w=2.2):
    d = nrm(a, b); m = add(a, mul((b[0] - a[0], b[1] - a[1]), at))
    tip = add(m, mul(d, head / 2))
    ang = math.degrees(math.atan2(d[1], d[0]))
    for s in (1, -1): f.seg(along(tip, ang + 180 + 28 * s, head), tip, color=color, w=w)


def comp(f, a, b, kind, lab=None, side=1, size=40, val=None, plus_at_a=True, closed=True, color=WIRE):
    """Draw wire a -> b with a component symbol in the middle. kind: R, rheo, cell, battery, bulb, A, V, key, fuse, wire."""
    d = nrm(a, b); n = perp(d); m = mul(add(a, b), 0.5)
    half = {"cell": 4, "battery": 13, "bulb": 12, "A": 13, "V": 13, "key": 9, "fuse": 16}.get(kind, size / 2)
    s0, s1 = add(m, mul(d, -half)), add(m, mul(d, half))
    if kind == "wire":
        f.seg(a, b, color=color, w=2); return m
    f.seg(a, s0, color=color, w=2); f.seg(s1, b, color=color, w=2)
    if kind in ("R", "rheo"):
        k = 8; pts = [s0]
        for i in range(1, k):
            pts.append(add(add(s0, mul(d, size * i / k)), mul(n, 7 * (1 if i % 2 else -1))))
        pts.append(s1)
        for p, q in zip(pts, pts[1:]): f.seg(p, q, color=color, w=2)
        if kind == "rheo":
            p0 = add(add(m, mul(d, -size * 0.55)), mul(n, -14)); p1 = add(add(m, mul(d, size * 0.55)), mul(n, 14))
            f.seg(p0, p1, color=color, w=1.6)
            ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
            for s in (1, -1): f.seg(along(p1, ang + 180 + 25 * s, 8), p1, color=color, w=1.6)
    elif kind in ("cell", "battery"):
        plates = [(-4, 13, 1.8), (4, 7, 4)] if kind == "cell" else [(-13, 13, 1.8), (-5, 7, 4), (5, 13, 1.8), (13, 7, 4)]
        sg = 1 if plus_at_a else -1
        for off, L, w in plates:
            c = add(m, mul(d, off * sg))
            f.seg(add(c, mul(n, L)), add(c, mul(n, -L)), color=color, w=w)
        if kind == "battery":
            f.seg(add(m, mul(d, -5 * sg)), add(m, mul(d, 5 * sg)), color=color, w=1.2, dash="2,2")
        f.label(add(add(m, mul(d, -14 * sg)), mul(n, 15)), "+", size=12, bold=True)
        f.label(add(add(m, mul(d, 14 * sg)), mul(n, 15)), "−", size=12, bold=True)
    elif kind == "bulb":
        f.circle(m, 12, color=color, w=2)
        for s in (45, 135): f.seg(along(m, s, 12), along(m, s + 180, 12), color=color, w=1.6)
    elif kind in ("A", "V"):
        f.circle(m, 13, color=color, w=2); f.label(add(m, (0, -5)), kind, size=13, bold=True)
        sg = 1 if plus_at_a else -1
        f.label(add(add(m, mul(d, -19 * sg)), mul(n, 11)), "+", size=11, bold=True)
    elif kind == "key":
        f.circle(m, 9, color=color, w=2)
        if closed:
            blob(f, m, 4.5, 4.5, color, color=color)
        else:
            f.dot(add(m, mul(d, -4)), color=color); f.dot(add(m, mul(d, 4)), color=color)
    elif kind == "fuse":
        f.poly([add(add(m, mul(d, sx * 16)), mul(n, sy * 6)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill="#ffffff", color=color)
        f.seg(s0, s1, color=color, w=1.4)
    if abs(n[0]) > 0.5:          # vertical component: labels to the left / right of it
        for txt, sg, sz, col in ((lab, side, 11, INK), (val, -side, 10, GREY)):
            if txt:
                right = n[0] * sg > 0
                f.label(add(m, (22 if right else -22, -4)), txt, size=sz, bold=sz == 11, color=col, anchor="start" if right else "end")
        return m
    if lab:
        f.label(add(m, mul(n, (24 if kind not in ("R", "rheo") else 22) * side + (-4 if side < 0 and abs(n[1]) > 0.5 else 0))), lab, size=11, bold=True)
    if val:
        f.label(add(m, mul(n, -(24 if kind not in ("R", "rheo") else 22) * side - (4 if abs(n[1]) > 0.5 and side > 0 else 0))), val, size=10, color=GREY)
    return m


def path(f, pts, color=WIRE):
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=color, w=2)


# ---------------------------------------------------------------- 11.1 the circuit

@fig
def circuit_basic():
    """A cell, a bulb, an ammeter and a plug key in one closed loop. Conventional current (red) goes from + round to -;
    electrons (blue) go the other way."""
    f = Fig("circuit_basic")
    TL, TR, BR, BL = P(0, 160), P(300, 160), P(300, 0), P(0, 0)
    comp(f, TL, TR, "cell", "cell", plus_at_a=False)
    comp(f, TR, BR, "bulb", "bulb", side=-1)
    comp(f, BR, P(150, 0), "A", "ammeter", side=-1, plus_at_a=True)
    comp(f, P(150, 0), BL, "key", "plug key (closed)", side=-1)
    comp(f, BL, TL, "wire")
    # the cell's + plate is on the right (towards TR), so current leaves to the right along the top
    flow_arrow(f, P(200, 160), P(280, 160)); flow_arrow(f, P(300, 120), P(300, 40))
    flow_arrow(f, P(55, 0), P(15, 0)); flow_arrow(f, P(0, 40), P(0, 120))
    for a, b in ((P(280, 172), P(200, 172)), (P(312, 40), P(312, 120)), (P(10, -12), P(50, -12)), (P(-12, 120), P(-12, 40))):
        f.seg(a, b, color=ELEC, w=1.2, dash="4,3"); flow_arrow(f, a, b, color=ELEC, at=0.9, head=6, w=1.6)
    f.label(P(150, 110), "red: conventional current, + to −", size=11, color=CUR, bold=True)
    f.label(P(150, 92), "blue: electrons, − to +", size=11, color=ELEC, bold=True)
    f.label(P(150, 60), "a closed loop: break it anywhere and the current stops", size=10, color=GREY)
    return f


@fig
def water_analogy():
    """Water flows through a pipe only when one end is higher (a pressure difference); charge flows through a wire only
    when there is a potential difference, provided by a cell."""
    f = Fig("water_analogy")
    W = "#90caf9"
    # (a) level pipe, no tank: no flow
    f.poly([P(0, 40), P(200, 40), P(200, 56), P(0, 56)], fill=W, color=BLUE)
    f.label(P(100, 14), "(a) level pipe, both ends the same: no flow", size=11, bold=True)
    # (b) tank raised at the left
    ox = 280
    f.poly([P(ox, 60), P(ox + 70, 60), P(ox + 70, 150), P(ox, 150)], fill="#ffffff", color=INK)
    f.poly([P(ox + 2, 62), P(ox + 68, 62), P(ox + 68, 130), P(ox + 2, 130)], fill=W, color=W)
    f.poly([P(ox + 70, 62), P(ox + 260, 40), P(ox + 260, 56), P(ox + 70, 78)], fill=W, color=BLUE)
    for k in range(3):
        arrow(f, P(ox + 110 + 45 * k, 66 - 5.2 * k), P(ox + 140 + 45 * k, 62.5 - 5.2 * k), color=BLUE, w=2, head=6)
    f.seg(P(ox + 262, 46), P(ox + 270, 10), color=BLUE, w=3)
    f.label(P(ox + 130, 14), "(b) tank higher at one end: pressure difference → water flows", size=11, bold=True)
    f.seg(P(ox - 14, 130), P(ox - 14, 48), color=GREY, w=1.2); f.label(P(ox - 18, 90), "height", size=10, anchor="end", color=GREY)
    f.label(P(300, -14), "a cell does for charge what the raised tank does for water: it keeps a 'pressure' (potential) difference", size=10, color=GREY)
    return f


@fig
def symbols():
    """The standard symbols used in circuit diagrams."""
    f = Fig("symbols")
    rows = [("cell (long line +)", "cell"), ("battery (cells joined)", "battery"), ("plug key / switch, open", "key0"),
            ("plug key / switch, closed", "key"), ("wires joined", "joint"), ("wires crossing, not joined", "cross"),
            ("bulb", "bulb"), ("resistor, resistance R", "R"), ("variable resistor (rheostat)", "rheo"),
            ("ammeter", "A"), ("voltmeter", "V"), ("fuse", "fuse")]
    for k, (name, kind) in enumerate(rows):
        col, row = k % 2, k // 2
        ox, oy = col * 340, -row * 62
        a, b = P(ox + 170, oy), P(ox + 290, oy)
        f.label(P(ox + 155, oy - 4), name, size=11, anchor="end")
        if kind == "key0": comp(f, a, b, "key", closed=False)
        elif kind == "joint":
            f.seg(a, b, w=2); f.seg(P(ox + 230, oy), P(ox + 230, oy - 24), w=2); f.dot(P(ox + 230, oy))
        elif kind == "cross":
            f.seg(a, b, w=2); f.seg(P(ox + 230, oy + 20), P(ox + 230, oy - 20), w=2)
        else: comp(f, a, b, kind, plus_at_a=True)
    return f


# ---------------------------------------------------------------- Ohm's law

@fig
def ohm_circuit():
    """Ohm's law set-up: cells, a plug key, an ammeter in series, and a nichrome wire XY with a voltmeter across it."""
    f = Fig("ohm_circuit")
    TL, TR, BR, BL = P(0, 170), P(320, 170), P(320, 0), P(0, 0)
    comp(f, TL, P(160, 170), "battery", "cells", plus_at_a=False)
    comp(f, P(160, 170), TR, "key", "plug key")
    comp(f, TR, BR, "A", "ammeter", side=-1, plus_at_a=True)
    X, Y = P(220, 0), P(100, 0)
    comp(f, BR, X, "wire"); comp(f, X, Y, "R", "nichrome wire", side=-1); comp(f, Y, BL, "wire"); comp(f, BL, TL, "wire")
    for p, l in ((X, "X"), (Y, "Y")):
        f.dot(p); f.label(add(p, (0, -18)), l, size=12, bold=True)
    path(f, [X, P(220, 60)]); path(f, [Y, P(100, 60)])
    comp(f, P(220, 60), P(100, 60), "V", "voltmeter (across XY)", side=-1, plus_at_a=True)
    flow_arrow(f, P(270, 170), P(310, 170))
    f.label(P(160, -46), "ammeter in series (the current goes through it); voltmeter in parallel (across the wire)", size=10, color=GREY)
    return f


I_DATA = [0.5, 1.0, 2.0, 3.0, 4.0]
V_DATA = [1.6, 3.4, 6.7, 10.2, 13.2]


def best_slope():
    """Best straight line through the origin: slope = sum(V I) / sum(I^2)."""
    return sum(v * i for v, i in zip(V_DATA, I_DATA)) / sum(i * i for i in I_DATA)


@fig
def vi_graph():
    """V against I for a resistor: the points lie close to a straight line through the origin, so V / I is constant
    (Ohm's law). Slope of the best line = resistance, about 3.3 ohms."""
    f = Fig("vi_graph")
    sx, sy = 80, 22          # pixels per ampere, per volt
    R = best_slope()
    assert abs(R - 3.34) < 0.01
    for k in range(0, 5): f.seg(P(k * sx, 0), P(k * sx, 14 * sy), color="#eeeeee", w=1)
    for v in range(0, 15, 2): f.seg(P(0, v * sy), P(4.5 * sx, v * sy), color="#eeeeee", w=1)
    f.seg(P(0, 0), P(4.6 * sx, 0), w=2); f.seg(P(0, 0), P(0, 14.6 * sy), w=2)
    for k in range(0, 5): f.label(P(k * sx, -16), str(k), size=11)
    for v in range(0, 15, 2): f.label(P(-8, v * sy - 4), str(v), size=11, anchor="end")
    f.label(P(2.3 * sx, -36), "current I (A)", size=12, bold=True)
    f.label(P(-34, 15.2 * sy), "potential difference V (V)", size=12, bold=True, anchor="start")
    f.seg(P(0, 0), P(4.3 * sx, 4.3 * R * sy), color=BLUE, w=2)
    for i, v in zip(I_DATA, V_DATA):
        f.dot(P(i * sx, v * sy), color=RED)
        f.label(P(i * sx + 8, v * sy - 16), f"({i}, {v})", size=10, anchor="start", color=RED)
    # slope triangle from I = 1 to 4
    a, b = P(1 * sx, 1 * R * sy), P(4 * sx, 4 * R * sy)
    f.seg(a, P(b[0], a[1]), color=GREEN, w=1.4, dash="4,3"); f.seg(P(b[0], a[1]), b, color=GREEN, w=1.4, dash="4,3")
    f.label(P(2.5 * sx, a[1] - 14), "I goes up by 3 A", size=10, color=GREEN)
    f.label(P(4 * sx + 6, (a[1] + b[1]) / 2), f"V goes up by {3 * R:.1f} V", size=10, color=GREEN, anchor="start")
    f.label(P(2.3 * sx, -56), f"slope = V ÷ I ≈ {R:.1f} Ω = the resistance", size=12, bold=True, color=BLUE)
    return f


# ---------------------------------------------------------------- what resistance depends on

RHO = {"nichrome": 100e-6, "copper": 1.62e-8}


@fig
def resistance_factors():
    """Four wires in the same circuit (a 1.5 V cell): (1) nichrome, length l; (2) nichrome, length 2l; (3) nichrome,
    length l but twice the cross-section area; (4) copper, same size as (1). Current I = V / R with R = rho l / A."""
    f = Fig("resistance_factors")
    V, l, A = 1.5, 0.5, 0.5e-6                       # 0.5 m of wire, 0.5 mm^2
    wires = [("(1) nichrome, length l", "nichrome", l, A, 3), ("(2) nichrome, length 2l", "nichrome", 2 * l, A, 3),
             ("(3) nichrome, length l, twice as thick", "nichrome", l, 2 * A, 5.5), ("(4) copper, same size as (1)", "copper", l, A, 3)]
    Rs = [RHO[m] * L / a for _, m, L, a, _ in wires]
    Is = [V / R for R in Rs]
    assert abs(Is[1] - Is[0] / 2) < 1e-12 and abs(Is[2] - 2 * Is[0]) < 1e-12 and Is[3] > 1000 * Is[0]
    for k, ((name, m, L, a, th), R, I) in enumerate(zip(wires, Rs, Is)):
        y = -k * 56
        col = "#8d6e63" if m == "nichrome" else "#ef6c00"
        f.seg(P(0, y), P(220 * L, y), color=col, w=th)
        f.label(P(0, y + 12), name, size=11, anchor="start", bold=True)
        cur = f"{I * 1000:.1f} mA" if I < 1 else "thousands of times more"
        f.label(P(250, y - 4), f"R = {R:.1f} Ω" if R >= 0.1 else f"R = {R:.4f} Ω", size=11, anchor="start")
        f.label(P(360, y - 4), f"current {cur}", size=11, anchor="start", color=CUR, bold=True)
    f.label(P(250, -4 * 56 + 10), "double the length → half the current · double the thickness → double the current", size=10, color=GREY, anchor="start")
    f.label(P(250, -4 * 56 - 6), "(l = 0.5 m, area 0.5 mm², on a 1.5 V cell; worked out with R = ρl/A and I = V/R)", size=10, color=GREY, anchor="start")
    return f


RESIST = [("silver", 1.60e-8), ("copper", 1.62e-8), ("aluminium", 2.63e-8), ("tungsten", 5.20e-8), ("nickel", 6.84e-8),
          ("iron", 10.0e-8), ("chromium", 12.9e-8), ("mercury", 94.0e-8), ("manganese", 1.84e-6),
          ("manganin (alloy)", 44e-6), ("constantan (alloy)", 49e-6), ("nichrome (alloy)", 100e-6),
          ("diamond", 1e12), ("paper, dry", 1e12), ("glass", 1e10), ("hard rubber", 1e13), ("ebonite", 1e15)]


@fig
def resistivity():
    """Resistivity on a 'times 10' scale: metals about 10^-8, alloys about 10^-5 to 10^-4, insulators 10^10 and more.
    (Insulators shown at the low end of their range.)"""
    f = Fig("resistivity")
    metals = RESIST[:9]; alloys = RESIST[9:12]; ins = RESIST[12:]
    assert max(r for _, r in metals) < min(r for _, r in alloys) and max(r for _, r in alloys) < min(r for _, r in ins)
    assert min(metals, key=lambda t: t[1])[0] == "silver"
    k = 26                    # pixels per power of ten
    x = lambda r: (math.log10(r) + 9) * k
    for e in range(-8, 17, 2):
        f.seg(P(x(10 ** e), 8), P(x(10 ** e), -len(RESIST) * 20 - 4), color="#eeeeee", w=1)
        f.label(P(x(10 ** e), 14), f"10^{e}" if e != 0 else "1", size=10, color=GREY)
    for i, (name, r) in enumerate(RESIST):
        y = -i * 20 - 8
        col = "#ef6c00" if (name, r) in metals else "#8e24aa" if (name, r) in alloys else "#546e7a"
        f.poly([P(0, y - 7), P(x(r), y - 7), P(x(r), y + 7), P(0, y + 7)], fill=col, color=col)
        f.label(P(-6, y - 4), name, size=10, anchor="end")
    f.label(P(x(1e-7), -len(RESIST) * 20 - 24), "metals", size=11, bold=True, color="#ef6c00")
    f.label(P(x(1e-3), -len(RESIST) * 20 - 24), "alloys", size=11, bold=True, color="#8e24aa")
    f.label(P(x(1e12), -len(RESIST) * 20 - 24), "insulators", size=11, bold=True, color="#546e7a")
    f.label(P(x(1e4), 32), "resistivity ρ in Ω m (each grid line is 100 times the one before)", size=11, bold=True)
    return f


# ---------------------------------------------------------------- series and parallel

@fig
def series():
    """Three resistors 1, 2 and 3 ohms in series with a 6 V battery: the same 1 A flows through each; the voltages
    1 V + 2 V + 3 V add up to 6 V; total resistance 6 ohms."""
    f = Fig("series")
    Rv, V = [1, 2, 3], 6
    Rs = sum(Rv); I = V / Rs
    Vs = [I * r for r in Rv]
    assert abs(sum(Vs) - V) < 1e-12 and Rs > max(Rv)
    TL, TR, BR, BL = P(0, 180), P(420, 180), P(420, 0), P(0, 0)
    comp(f, TL, P(200, 180), "battery", "battery 6 V", plus_at_a=False)
    comp(f, P(200, 180), TR, "key", "plug key")
    comp(f, TR, BR, "A", "ammeter", side=-1, plus_at_a=True)
    xs = [420, 330, 210, 90, 0]
    for k in range(3):
        a, b = P(xs[k], 0), P(xs[k + 1], 0)
        comp(f, a, b, "R", f"R{k + 1} = {Rv[k]} Ω", side=1, size=50)
        f.label(P((a[0] + b[0]) / 2, 22), f"V{k + 1} = {Vs[k]:.0f} V", size=11, color=BLUE, bold=True)
    comp(f, P(90, 0), BL, "wire"); comp(f, BL, TL, "wire")
    for p, l in ((P(330, 0), "X"), (P(90, 0), "Y")):
        f.dot(p); f.label(add(p, (0, 14)), l, size=12, bold=True)
    for xx in (325, 210, 60): flow_arrow(f, P(xx + 10, 0), P(xx - 10, 0))
    f.label(P(210, 120), f"the same current I = {I:.0f} A flows through every part", size=11, color=CUR, bold=True)
    f.label(P(210, 100), f"V1 + V2 + V3 = {Vs[0]:.0f} + {Vs[1]:.0f} + {Vs[2]:.0f} = {V} V = the battery's voltage", size=11, color=BLUE, bold=True)
    f.label(P(210, 80), f"total resistance Rs = 1 + 2 + 3 = {Rs} Ω", size=11, bold=True)
    return f


@fig
def parallel():
    """Three resistors 5, 10 and 30 ohms in parallel across a 12 V battery: each gets the full 12 V; the branch currents
    2.4 + 1.2 + 0.4 add up to 4 A; total resistance 3 ohms (smaller than the smallest)."""
    f = Fig("parallel")
    Rv, V = [5, 10, 30], 12
    Is = [V / r for r in Rv]; I = sum(Is); Rp = 1 / sum(1 / r for r in Rv)
    assert abs(I - 4) < 1e-12 and abs(Rp - 3) < 1e-12 and abs(V / Rp - I) < 1e-12 and Rp < min(Rv)
    X, Y = P(100, 0), P(340, 0)
    ys = [70, 0, -70]
    path(f, [P(100, 70), P(100, -70)]); path(f, [P(340, 70), P(340, -70)])
    for r, i, y in zip(Rv, Is, ys):
        comp(f, P(100, y), P(340, y), "R", f"{r} Ω", size=60)
        f.label(P(220, y - 26), f"{i:.1f} A", size=11, color=CUR, bold=True)
        flow_arrow(f, P(130, y), P(160, y))
    f.dot(X); f.dot(Y); f.label(P(88, 10), "X", size=12, bold=True); f.label(P(354, 10), "Y", size=12, bold=True)
    path(f, [X, P(0, 0), P(0, 160)]); path(f, [Y, P(440, 0), P(440, 160)])
    comp(f, P(0, 160), P(220, 160), "battery", "battery 12 V", plus_at_a=True)
    comp(f, P(220, 160), P(440, 160), "A", "ammeter", plus_at_a=False)
    flow_arrow(f, P(440, 100), P(440, 140)); flow_arrow(f, P(0, 140), P(0, 100))
    f.label(P(220, 210), f"each branch has the full {V} V across it", size=11, color=BLUE, bold=True)
    f.label(P(220, -116), f"total current = 2.4 + 1.2 + 0.4 = {I:.0f} A · 1/Rp = 1/5 + 1/10 + 1/30 = 1/3, so Rp = {Rp:.0f} Ω", size=11, bold=True)
    return f


def par(*rs): return 1 / sum(1 / r for r in rs)


@fig
def combo():
    """Worked example: 10 and 40 ohms in parallel (8 ohms), then in series with 30, 20 and 60 ohms in parallel (10 ohms):
    18 ohms in all; with 12 V the current is 0.67 A."""
    f = Fig("combo")
    R1, R2, R3, R4, R5 = 10, 40, 30, 20, 60
    Ra, Rb = par(R1, R2), par(R3, R4, R5)
    assert abs(Ra - 8) < 1e-12 and abs(Rb - 10) < 1e-12
    I = 12 / (Ra + Rb)
    assert abs(I - 2 / 3) < 1e-12
    # first group
    path(f, [P(60, 40), P(60, -40)]); path(f, [P(200, 40), P(200, -40)])
    comp(f, P(60, 40), P(200, 40), "R", f"R1 = {R1} Ω", size=46)
    comp(f, P(60, -40), P(200, -40), "R", f"R2 = {R2} Ω", side=-1, size=46)
    path(f, [P(200, 0), P(260, 0)])
    path(f, [P(260, 70), P(260, -70)]); path(f, [P(400, 70), P(400, -70)])
    for r, y, nm in ((R3, 70, "R3"), (R4, 0, "R4"), (R5, -70, "R5")):
        comp(f, P(260, y), P(400, y), "R", f"{nm} = {r} Ω", size=46, side=1 if y >= 0 else -1)
    for p in (P(60, 0), P(200, 0), P(260, 0), P(400, 0)): f.dot(p)
    path(f, [P(60, 0), P(0, 0), P(0, 150)]); path(f, [P(400, 0), P(460, 0), P(460, 150)])
    comp(f, P(0, 150), P(230, 150), "battery", "12 V", plus_at_a=False)
    comp(f, P(230, 150), P(460, 150), "key", "plug key")
    f.label(P(130, -96), f"R1 ∥ R2 = {Ra:.0f} Ω", size=11, color=BLUE, bold=True)
    f.label(P(330, -116), f"R3 ∥ R4 ∥ R5 = {Rb:.0f} Ω", size=11, color=BLUE, bold=True)
    f.label(P(230, -140), f"total = {Ra:.0f} + {Rb:.0f} = {Ra + Rb:.0f} Ω · current = 12 ÷ 18 ≈ {I:.2f} A", size=11, bold=True)
    return f


@fig
def q_series_circuit():
    """Check yourself: three 2 V cells (6 V), 5, 8 and 12 ohm resistors and a plug key in series; (b) the same with an
    ammeter in the loop and a voltmeter across the 12 ohm resistor: 0.24 A and 2.88 V."""
    f = Fig("q_series_circuit")
    V, Rv = 3 * 2, [5, 8, 12]
    I = V / sum(Rv); V12 = I * 12
    assert abs(I - 0.24) < 1e-12 and abs(V12 - 2.88) < 1e-12
    for panel, oy in ((0, 0), (1, -260)):
        TL, TR, BR, BL = P(0, oy + 160), P(440, oy + 160), P(440, oy), P(0, oy)
        comp(f, TL, P(220, oy + 160), "battery", "3 cells × 2 V = 6 V", plus_at_a=False)
        if panel == 0:
            comp(f, P(220, oy + 160), TR, "key", "plug key"); comp(f, TR, BR, "wire")
        else:
            comp(f, P(220, oy + 160), TR, "key", "plug key")
            comp(f, TR, BR, "A", f"A reads {I:.2f} A", side=-1, plus_at_a=True)
        xs = [440, 330, 220, 110, 0]
        for k in range(3):
            comp(f, P(xs[k], oy), P(xs[k + 1], oy), "R", f"{Rv[k]} Ω", side=-1, size=50)
        comp(f, P(110, oy), BL, "wire"); comp(f, BL, TL, "wire")
        if panel == 1:
            a, b = P(205, oy), P(125, oy)
            f.dot(a); f.dot(b)
            path(f, [a, P(205, oy + 60)]); path(f, [b, P(125, oy + 60)])
            comp(f, P(205, oy + 60), P(125, oy + 60), "V", "", plus_at_a=True)
            f.label(P(165, oy + 96), f"V reads {V12:.2f} V", size=11, bold=True, color=BLUE)
        f.label(P(220, oy - 50), "(a) the circuit" if panel == 0 else "(b) ammeter in series; voltmeter across the 12 Ω resistor", size=11, bold=True)
    return f


@fig
def combinations():
    """Ways to join resistors: (a) 2 ohm in series with (3 ohm parallel 6 ohm) = 4 ohm; (b) 2, 3 and 6 ohm all in parallel
    = 1 ohm; (c) 6 ohm in series with (6 parallel 6) = 9 ohm; (d) (6 + 6) in parallel with 6 = 4 ohm."""
    f = Fig("combinations")
    vals = [2 + par(3, 6), par(2, 3, 6), 6 + par(6, 6), par(6 + 6, 6)]
    assert [round(v, 9) for v in vals] == [4, 1, 9, 4]

    def series_then_par(ox, oy, r0, ra, rb, tag, tot):
        comp(f, P(ox, oy), P(ox + 90, oy), "R", f"{r0} Ω", size=40)
        f.dot(P(ox + 90, oy)); f.dot(P(ox + 200, oy))
        path(f, [P(ox + 90, oy + 30), P(ox + 90, oy - 30)]); path(f, [P(ox + 200, oy + 30), P(ox + 200, oy - 30)])
        comp(f, P(ox + 90, oy + 30), P(ox + 200, oy + 30), "R", f"{ra} Ω", size=40)
        comp(f, P(ox + 90, oy - 30), P(ox + 200, oy - 30), "R", f"{rb} Ω", side=-1, size=40)
        f.label(P(ox + 100, oy - 95), f"{tag} {r0} + ({ra} ∥ {rb}) = {r0} + {par(ra, rb):g} = {tot:g} Ω", size=11, bold=True)

    series_then_par(0, 0, 2, 3, 6, "(a)", vals[0])
    ox = 330
    for r, y in ((2, 50), (3, 0), (6, -50)):
        comp(f, P(ox + 40, y), P(ox + 160, y), "R", f"{r} Ω", size=40, side=1 if y >= 0 else -1)
    path(f, [P(ox + 40, 50), P(ox + 40, -50)]); path(f, [P(ox + 160, 50), P(ox + 160, -50)])
    path(f, [P(ox, 0), P(ox + 40, 0)]); path(f, [P(ox + 160, 0), P(ox + 200, 0)])
    f.label(P(ox + 100, -95), f"(b) 1/R = 1/2 + 1/3 + 1/6 = 1, so R = {vals[1]:g} Ω", size=11, bold=True)
    series_then_par(0, -170, 6, 6, 6, "(c)", vals[2])
    oy = -170
    path(f, [P(ox, oy), P(ox + 30, oy)]); path(f, [P(ox + 30, oy + 30), P(ox + 30, oy - 30)])
    comp(f, P(ox + 30, oy + 30), P(ox + 100, oy + 30), "R", "6 Ω", size=36); comp(f, P(ox + 100, oy + 30), P(ox + 170, oy + 30), "R", "6 Ω", size=36)
    comp(f, P(ox + 30, oy - 30), P(ox + 170, oy - 30), "R", "6 Ω", side=-1, size=40)
    path(f, [P(ox + 170, oy + 30), P(ox + 170, oy - 30)]); path(f, [P(ox + 170, oy), P(ox + 200, oy)])
    f.label(P(ox + 100, oy - 95), f"(d) (6 + 6) ∥ 6 = 12 × 6 ÷ 18 = {vals[3]:g} Ω", size=11, bold=True)
    return f


# ---------------------------------------------------------------- heating

@fig
def heater_cord():
    """The same current flows through the copper cord and the nichrome element (they are in series), but the element's
    resistance is about 1000 times bigger, so it makes about 1000 times as much heat each second (H = I^2 R t)."""
    f = Fig("heater_cord")
    I, R_el, R_cord = 4.0, 55.0, 0.05
    P_el, P_cord = I * I * R_el, I * I * R_cord
    assert P_el / P_cord > 500
    path(f, [P(0, 60), P(200, 60)]); path(f, [P(0, 0), P(200, 0)])
    f.poly([P(-40, -10), P(0, -10), P(0, 70), P(-40, 70)], fill="#eeeeee", color=INK); f.label(P(-20, 26), "plug", size=10)
    f.label(P(100, 72), "copper cord", size=11, bold=True)
    pts = [P(200, 60)]
    for k in range(1, 12): pts.append(P(200 + 10 * k, 30 + (24 if k % 2 else -24)))
    pts.append(P(320, 30)); pts2 = [P(320, 30), P(320, 0), P(200, 0)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color="#ef6c00", w=4)
    path(f, pts2, color=INK)
    f.label(P(260, 72), "nichrome element (glows)", size=11, bold=True, color="#ef6c00")
    f.label(P(160, -24), f"same current {I:.0f} A through both", size=11, color=CUR, bold=True)
    f.label(P(160, -44), f"cord: R ≈ {R_cord} Ω → heat ≈ {P_cord:.1f} J each second", size=11)
    f.label(P(160, -62), f"element: R ≈ {R_el:.0f} Ω → heat ≈ {P_el:.0f} J each second", size=11)
    f.label(P(160, -82), "(heat each second = I × I × R)", size=10, color=GREY)
    return f


@fig
def fuse():
    """A fuse is joined in series with the appliance. If too much current flows, its thin wire gets hot enough to melt,
    which breaks the circuit."""
    f = Fig("fuse")
    TL, TR, BR, BL = P(0, 140), P(360, 140), P(360, 0), P(0, 0)
    comp(f, TL, P(180, 140), "wire"); f.label(P(90, 154), "from the supply", size=11)
    comp(f, P(180, 140), TR, "fuse", "fuse")
    comp(f, TR, BR, "R", "appliance", side=-1, size=60)
    comp(f, BR, BL, "wire"); comp(f, BL, TL, "wire")
    flow_arrow(f, P(60, 140), P(120, 140))
    # cartridge fuse drawing
    ox, oy = 470, 70
    f.poly([P(ox, oy - 14), P(ox + 120, oy - 14), P(ox + 120, oy + 14), P(ox, oy + 14)], fill="#fafafa", color=INK)
    for x in (ox - 14, ox + 120):
        f.poly([P(x, oy - 16), P(x + 14, oy - 16), P(x + 14, oy + 16), P(x, oy + 16)], fill="#bdbdbd", color=INK)
    f.seg(P(ox, oy), P(ox + 120, oy), color="#ef6c00", w=1.6)
    f.label(P(ox + 60, oy + 28), "cartridge fuse", size=11, bold=True)
    pointer(f, P(ox + 60, oy), "thin fuse wire", "R", -50, 70, size=10)
    pointer(f, P(ox + 30, oy - 12), "porcelain case", "L", -50, 60, size=10)
    pointer(f, P(ox + 127, oy + 14), "metal end", "R", 30, 40, size=10)
    f.label(P(180, -40), "too much current → the fuse wire heats up and melts → the circuit is broken", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        with open(os.path.join(OUT, f.name + ".svg"), "w") as fh:
            fh.write(f.svg())
    print(f"{len(FIGS)} figures written")
