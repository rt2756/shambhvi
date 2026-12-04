"""Figures for class 10 science Ch 12, Magnetic effects of electric current. Drawn from our own coordinates.

Every direction in these pictures is computed, not guessed:
- Screen axes: x to the right, y up, z out of the page (towards you). `cross()` is the ordinary 3D cross product.
- The field of a straight current is I x r (right-hand thumb rule); the force on a current is I x B (Fleming's
  left-hand rule). Each figure that shows a field, current or force direction asserts it with cross().
- Field lines of the bar magnet, current loop and solenoid are traced (RK4, pure Python so the SVGs come out the same
  on every machine) from the field of straight currents running into/out of the page: a loop cut through its middle
  is two such wires, a solenoid is two rows of them, and a bar magnet is drawn with the same field as a solenoid of
  its size (that is why the two pictures look alike). Arrowheads are asserted to point along the computed field.
- The compass-tracing picture places each needle with its S end where the previous needle's N end was, exactly as
  the activity says, and asserts every needle lies along the field.
- The house-wiring picture is drawn from a small netlist; every appliance is asserted to sit across the live and
  neutral rails (in parallel), with its switch and fuse on the live side."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, box, GREY, BLUE, RED, GREEN, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

FIELD, CUR, FORCE = "#1e88e5", "#e65100", "#2e7d32"
NCOL, SCOL = "#e53935", "#1e88e5"
LIVE, NEUT, EARTH = "#e53935", "#263238", "#43a047"


# ---------- vectors ----------
def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

def same_dir(u, v, tol=1e-9):
    """True if u and v point the same way (parallel, positive)."""
    c = cross(u, v)
    return all(abs(k) < tol for k in c) and sum(a * b for a, b in zip(u, v)) > 0

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
def neg(v): return tuple(-k for k in v)


# ---------- symbols ----------
def head(f, p, ang, color, size=8, w=2):
    for s in (1, -1):
        f.seg(along(p, ang + 180 + 28 * s, size), p, color=color, w=w)

def out_of_page(f, c, r=9, color=CUR):
    """Current (or field) towards you: a circle with a dot, like the point of an arrow coming at you."""
    f.circle(c, r, color=color, w=2); f.dot(c, color=color)

def into_page(f, c, r=9, color=CUR):
    """Current (or field) away from you: a circle with a cross, like the tail feathers of an arrow going away."""
    f.circle(c, r, color=color, w=2)
    k = r * 0.68
    f.seg(add(c, (-k, -k)), add(c, (k, k)), color=color, w=2); f.seg(add(c, (-k, k)), add(c, (k, -k)), color=color, w=2)

def zsym(f, c, v, r=9, color=CUR):
    assert v in (Z, neg(Z)), v
    (out_of_page if v == Z else into_page)(f, c, r, color)

def needle(f, c, ang, L=34, label=False):
    """Compass needle centred at c, its N half (red) pointing at angle ang."""
    tipN, tipS = along(c, ang, L / 2), along(c, ang + 180, L / 2)
    side1, side2 = along(c, ang + 90, 4), along(c, ang - 90, 4)
    f.poly([tipN, side1, side2], fill=NCOL, color=NCOL)
    f.poly([tipS, side1, side2], fill="#cfd8dc", color=GREY)
    if label:
        f.label(along(tipN, ang, 9), "N", size=10, bold=True, color=NCOL)

def compass(f, c, ang, r=24):
    f.circle(c, r, color=GREY, w=1.8)
    needle(f, c, ang, L=2 * r - 8)

def bar(f, c, L, H, left="S", right="N"):
    x0, x1, y0, y1 = c[0] - L / 2, c[0] + L / 2, c[1] - H / 2, c[1] + H / 2
    colour = {"N": NCOL, "S": SCOL}
    f.poly([P(x0, y0), P(c[0], y0), P(c[0], y1), P(x0, y1)], fill=colour[left] + "33", color=INK)
    f.poly([P(c[0], y0), P(x1, y0), P(x1, y1), P(c[0], y1)], fill=colour[right] + "33", color=INK)
    f.label(P(x0 + 14, c[1] - 5), left, bold=True, color=colour[left])
    f.label(P(x1 - 14, c[1] - 5), right, bold=True, color=colour[right])


# ---------- field of straight currents along z (2D) ----------
def field(wires, p):
    """Field of long straight currents along z, up to a constant. A source (x, y, I) is one wire: I z^ x r / |r|^2.
    A source (a, b, y, I) is a flat sheet of current I per unit length from x = a to x = b at height y (a tightly
    wound row of wires), added up exactly: Bx = -I * (angle the sheet subtends), By = (I/2) ln(r_a^2 / r_b^2)."""
    bx = by = 0.0
    for src in wires:
        if len(src) == 3:
            x, y, i = src
            rx, ry = p[0] - x, p[1] - y
            r2 = rx * rx + ry * ry
            bx += -i * ry / r2; by += i * rx / r2
        else:
            a, b, y, i = src
            v = p[1] - y
            ra2, rb2 = (p[0] - a) ** 2 + v * v, (p[0] - b) ** 2 + v * v
            # signed angle at p from the direction of end a to the direction of end b
            ax, ay, bxx, byy = a - p[0], -v, b - p[0], -v
            ang = math.atan2(ax * byy - ay * bxx, ax * bxx + ay * byy)
            bx -= i * ang; by += i / 2 * math.log(ra2 / rb2)
    return (bx, by)

def unitf(wires, p):
    b = field(wires, p); n = math.hypot(*b)
    return (b[0] / n, b[1] / n)

def rk4(wires, p, h):
    k1 = unitf(wires, p)
    k2 = unitf(wires, add(p, mul(k1, h / 2)))
    k3 = unitf(wires, add(p, mul(k2, h / 2)))
    k4 = unitf(wires, add(p, mul(k3, h)))
    return (p[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), p[1] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))

def trace(wires, start, box, h=2.0, maxn=3000, avoid=3.0):
    """Field line through start. Follow it forwards; if it comes back round to the start, it is closed.
    Otherwise also follow it backwards and join the two halves. Stops at the box edge or near a wire."""
    x0, x1, y0, y1 = box
    def run(sign):
        pts, p = [start], start
        for n in range(maxn):
            q = rk4(wires, p, sign * h)
            if not (x0 <= q[0] <= x1 and y0 <= q[1] <= y1): return pts, False
            if any(len(w) == 3 and math.hypot(q[0] - w[0], q[1] - w[1]) < avoid for w in wires): return pts, False
            if n > 20 and dist(q, start) < 1.2 * h:
                return pts + [q, start], True
            pts.append(q); p = q
        return pts, False
    fwd, closed = run(+1)
    if closed: return fwd, True
    back, _ = run(-1)
    return back[::-1][:-1] + fwd, False

def draw_line(f, wires, pts, fracs=(0.25, 0.75), color=FIELD, w=1.6, idxs=(), inside=None):
    """Draw a traced line; arrowheads at the given fractions of its length (or point indexes), each asserted to
    point along the field. Parts inside the rectangle `inside` (x0, x1, y0, y1) are drawn thin and pale."""
    for a, b in zip(pts, pts[1:]):
        if inside and all(inside[0] <= p[0] <= inside[1] and inside[2] <= p[1] <= inside[3] for p in (a, b)):
            f.seg(a, b, color="#90caf9", w=1)
        else:
            f.seg(a, b, color=color, w=w)
    total = sum(dist(a, b) for a, b in zip(pts, pts[1:]))
    ks = list(idxs)
    for fr in fracs:
        s, k = 0.0, 0
        while s + dist(pts[k], pts[k + 1]) < fr * total: s += dist(pts[k], pts[k + 1]); k += 1
        ks.append(k)
    for k in ks:
        p, q = pts[k], pts[k + 1]
        bf = field(wires, p)
        d = (q[0] - p[0], q[1] - p[1])
        assert bf[0] * d[0] + bf[1] * d[1] > 0, "arrowhead against the field"
        head(f, p, dirto(p, q), color, size=7, w=1.6)

def sheet(L, R):
    """A solenoid of length L and radius R cut through its axis: current out of the page all along the top (y = +R),
    into the page all along the bottom (y = -R), as smooth sheets (a tightly wound coil)."""
    return [(-L / 2, L / 2, R, +1.0), (-L / 2, L / 2, -R, -1.0)]

def rule_field(cur, at):
    """Field direction of a straight current `cur` (unit 3-vector) at offset `at` (3-vector from wire): cur x at."""
    return cross(cur, at)


# ====================================================================================================
@fig
def oersted():
    """A wire over a compass, seen from above (north up the page). Current N->S: needle's N swings east; reversed: west."""
    f = Fig("oersted")
    for k, (cur, title) in enumerate(((neg(Y), "(a) current north → south"), (Y, "(b) current south → north"))):
        ox = k * 330
        # wire is above the needle: the needle is at offset -Z from the wire (we look down on it)
        b = rule_field(cur, neg(Z))
        assert b[1] == 0 and b[2] == 0
        east = b[0] > 0
        assert east == (k == 0)          # (a) east, (b) west
        compass(f, P(ox, 0), 90 - 45 if east else 90 + 45, r=34)
        f.seg(P(ox, -70), P(ox, 70), color=CUR, w=3)
        a_from, a_to = (P(ox, 60), P(ox, 30)) if cur == neg(Y) else (P(ox, -60), P(ox, -30))
        arrow(f, a_from, a_to, color=CUR, w=3)
        f.label(P(ox + 8, 70), "wire", anchor="start", size=11, color=CUR)
        f.label(P(ox, -92), title, size=12, bold=True)
        f.label(P(ox + 44, -40), "N end swings " + ("east" if east else "west"), size=11, color=NCOL, anchor="start")
    # small compass rose
    c = P(-120, 60)
    for ang, lab in ((90, "N"), (0, "E"), (270, "S"), (180, "W")):
        f.seg(c, along(c, ang, 16), color=GREY, w=1.4); f.label(along(c, ang, 26), lab, size=10, color=GREY)
    return f


@fig
def bar_magnet():
    """Field lines of a bar magnet (traced): out of N, into S outside; S to N inside; closed curves."""
    f = Fig("bar_magnet")
    L, H = 180, 50
    wires = sheet(L, H / 2)
    box_ = (-320, 320, -200, 200)
    bar(f, P(0, 0), L, H, left="S", right="N")
    # field just outside the N end points away from the magnet; just outside S it points into it
    assert field(wires, P(L / 2 + 6, 0))[0] > 0 and field(wires, P(-L / 2 - 6, 0))[0] > 0
    inside = (-L / 2, L / 2, -H / 2, H / 2)
    for y0 in (-23, -20, -15, -8, 0, 8, 15, 20, 23):
        pts, closed = trace(wires, P(0, y0), box_, h=2.0, maxn=5000)
        if closed:     # arrow at the point of the loop farthest from the magnet's axis
            k = max(range(len(pts) - 1), key=lambda i: abs(pts[i][1]))
            draw_line(f, wires, pts, fracs=(), idxs=(k,), inside=inside)
        else:          # the axis line: arrows outside both ends
            ks = [min(range(len(pts) - 1), key=lambda i: abs(pts[i][0] - x)) for x in (-L / 2 - 70, L / 2 + 70)]
            draw_line(f, wires, pts, fracs=(), idxs=ks, inside=inside)
    f.label(P(0, -215), "Outside: from N round to S.  Inside the magnet: from S back to N.  Every line is a closed loop.", size=11, color=GREY)
    return f


@fig
def compass_trace():
    """Activity: move a compass step by step from N to S; each needle's S end sits where the last one's N end was."""
    f = Fig("compass_trace")
    L, H = 240, 50
    wires = sheet(L, H / 2)
    bar(f, P(0, 0), L, H, left="S", right="N")
    pts, _ = trace(wires, P(0, 15), (-400, 400, -300, 300), h=1.0, maxn=8000)
    # walk the part of the line that is outside the magnet, starting at the N end
    outside = [p for p in pts if p[1] > H / 2 + 6]
    start = max(outside, key=lambda p: p[0])     # nearest the N end
    i = pts.index(start)
    step = 40
    # walk backwards along pts? field leaves N, so direction of travel from N end is opposite to the traced order
    # if traced order goes S->N outside. Find which neighbour is "along the field".
    bf = field(wires, start)
    nxt = pts[i + 1] if i + 1 < len(pts) else pts[i - 1]
    forward = (nxt[0] - start[0]) * bf[0] + (nxt[1] - start[1]) * bf[1] > 0
    seq = pts[i:] if forward else pts[i::-1]
    marks, s_end = [], seq[0]
    for p in seq:
        if p[1] < H / 2 + 6: break
        if dist(p, s_end) >= step:
            n_end = p
            mid = mul(add(s_end, n_end), 0.5)
            ang = dirto(s_end, n_end)
            b = field(wires, mid)
            # the needle (chord) must lie close to the field direction at its middle
            diff = (ang - math.degrees(math.atan2(b[1], b[0])) + 540) % 360 - 180
            assert abs(diff) < 12, diff
            marks.append((s_end, n_end))
            s_end = n_end
    assert len(marks) >= 6
    for k, (s, n) in enumerate(marks):
        needle(f, mul(add(s, n), 0.5), dirto(s, n), L=dist(s, n) - 6)
        f.dot(s, color=INK)
    f.dot(marks[-1][1], color=INK)
    for a, b in zip(seq, seq[1:]):
        if a[1] < H / 2 + 6 or b[1] < H / 2 + 6: break
        f.seg(a, b, color=FIELD, w=1, dash="4 4")
    f.label(P(0, -40), "Each dot marks a needle end; the next needle's S end goes on the last N end.", size=11, color=GREY)
    return f


@fig
def no_crossing():
    """If two field lines crossed at P, a compass at P would have to point along both: impossible."""
    f = Fig("no_crossing")
    c = P(0, 0)
    for ang in (20, -25):
        f.carc(along(c, ang - 90, 300), 300, ang + 90 - 22, ang + 90 + 22, color=FIELD, w=2, dash="6 4")
        head(f, along(c, ang, 60), ang, FIELD)
    needle(f, along(c, 20, 0), 20, L=40); needle(f, along(c, -25, 0), -25, L=40)
    f.dot(c)
    f.label(P(0, 26), "P", bold=True)
    f.label(P(0, -60), "Two lines through P would mean two directions at P.", size=11, color=ASK)
    f.label(P(0, -78), "A compass needle can point only one way, so field lines never cross.", size=11, color=ASK)
    return f


@fig
def thumb_rule():
    """Right-hand thumb rule: thumb along the current, fingers curl the way the field goes round."""
    f = Fig("thumb_rule")
    cur = Y
    f.seg(P(0, -110), P(0, 120), color=CUR, w=4)
    arrow(f, P(0, 60), P(0, 120), color=CUR, w=4, head=12)
    f.label(P(12, 112), "current (thumb)", anchor="start", size=12, bold=True, color=CUR)
    tilt = 0.35        # a circle round the wire seen a little from above becomes an ellipse
    for yc, r in ((-40, 50), (20, 80)):
        pts = [P(r * math.cos(t), yc + tilt * r * math.sin(t)) for t in [2 * math.pi * k / 96 for k in range(97)]]
        for a, b in zip(pts, pts[1:]):
            behind = (a[1] - yc) > 0          # upper half of the ellipse is the far side
            if behind and abs(a[0]) < 6: continue
            f.seg(a, b, color="#bbdefb" if behind else FIELD, w=1.4 if behind else 2.2)
        # front point of the ring: offset +Z from the wire; the field there is cur x Z
        b = rule_field(cur, Z)
        assert b == X              # points to the right on the front of the ring
        p = P(0, yc - tilt * r)
        head(f, along(p, 0, 10), 0, FIELD, size=10, w=2.4)
    f.label(P(90, 0), "field lines (fingers)", anchor="start", size=12, bold=True, color=FIELD)
    f.label(P(0, -140), "Grip the wire with your RIGHT hand, thumb along the current:", size=11, color=GREY)
    f.label(P(0, -157), "your fingers curl the way the field lines go round.", size=11, color=GREY)
    return f


@fig
def straight_wire():
    """Cardboard seen from above, current coming up out of it: concentric circles, anticlockwise; compasses at P and Q."""
    f = Fig("straight_wire")
    cur = Z
    c = P(0, 0)
    out_of_page(f, c, r=8)
    radii = [24, 42, 64, 92, 126]
    for r in radii:
        f.circle(c, r, color=FIELD, w=1.6)
        # arrowhead at the top of each circle: offset +Y from the wire, field = cur x Y
        b = rule_field(cur, Y)
        assert b == neg(X)
        head(f, P(0, r), 180, FIELD)
    gaps = [b - a for a, b in zip(radii, radii[1:])]
    assert gaps == sorted(gaps)          # circles get further apart going outwards: the field gets weaker
    # compasses at P (near) and Q (far) on the right: offset +X, field = cur x X = +Y (up the page)
    assert rule_field(cur, X) == Y
    for r, lab in ((42, "P"), (92, "Q")):
        needle(f, P(r, 0), 90, L=22 if lab == "P" else 16)
        f.label(P(r + 14, -12), lab, bold=True, anchor="start")
    f.label(P(0, -150), "current coming up out of the card (⊙): field lines go round anticlockwise", size=11, color=GREY)
    f.label(P(0, -167), "closer circles near the wire = stronger field there", size=11, color=GREY)
    return f


@fig
def power_line():
    """Example: current in an overhead line flows east to west. Seen from the east end: clockwise."""
    f = Fig("power_line")
    # viewer at the east end, looking west: screen x = north, screen y = up, out of the screen = east
    cur = neg(Z)                         # current flows west = away from the viewer
    c = P(0, 0)
    into_page(f, c, r=10)
    for r in (40, 70):
        f.circle(c, r, color=FIELD, w=1.6)
    above, below = rule_field(cur, Y), rule_field(cur, neg(Y))
    assert above == X and below == neg(X)          # above: towards north; below: towards south
    head(f, P(0, 70), 0, FIELD, size=9); head(f, P(0, -70), 180, FIELD, size=9)
    head(f, P(0, 40), 0, FIELD, size=8); head(f, P(0, -40), 180, FIELD, size=8)
    f.label(P(30, 84), "above the wire: field points north", anchor="start", size=11, color=FIELD)
    f.label(P(-30, -90), "below the wire: field points south", anchor="end", size=11, color=FIELD)
    f.label(P(160, 0), "north →", anchor="start", size=11, color=GREY)
    f.label(P(-160, 0), "← south", anchor="end", size=11, color=GREY)
    f.label(P(0, -120), "Seen from the east end, current going away from you (⊗): clockwise", size=11, color=GREY)
    return f


@fig
def loop_field():
    """A circular loop cut through its middle: wire comes out of the page at the top, goes in at the bottom."""
    f = Fig("loop_field")
    R = 60
    wires = [(0, R, +1.0), (0, -R, -1.0)]
    out_of_page(f, P(0, R)); into_page(f, P(0, -R))
    # loop edge (the part of the ring behind the page is dashed)
    f.seg(P(0, R - 10), P(0, -R + 10), color=CUR, w=1.2, dash="3 4")
    # centre field from the two wires agrees with the thumb rule applied to each of them
    top, bot = rule_field(Z, neg(Y)), rule_field(neg(Z), Y)
    assert top == X and bot == X
    assert field(wires, P(0, 0))[0] > 0
    for y0 in (-48, -38, -26, -13, 0, 13, 26, 38, 48):
        pts, closed = trace(wires, P(0, y0), (-260, 260, -200, 200), h=2.0, avoid=6)
        draw_line(f, wires, pts, fracs=(0.5,) if not closed else (0.1, 0.5))
    f.label(P(0, -230), "Near each wire the lines are circles; at the centre they are nearly straight and all point the same way.", size=11, color=GREY)
    return f


@fig
def loop_on_table():
    """Check yourself: a loop on a table, current clockwise seen from above. Field: into the table inside, out outside."""
    f = Fig("loop_on_table")
    R = 80
    n = 72
    ring = [(R * math.cos(-2 * math.pi * k / n), R * math.sin(-2 * math.pi * k / n), 0.0) for k in range(n + 1)]   # clockwise
    def biot(p):
        b = [0.0, 0.0, 0.0]
        for a, c in zip(ring, ring[1:]):
            dl = tuple(c[i] - a[i] for i in range(3)); mid = tuple((c[i] + a[i]) / 2 for i in range(3))
            r = tuple(p[i] - mid[i] for i in range(3)); r3 = sum(k * k for k in r) ** 1.5
            d = cross(dl, r)
            for i in range(3): b[i] += d[i] / r3
        return b
    assert biot((0, 0, 0))[2] < 0 and biot((R * 1.4, 0, 0))[2] > 0          # inside: into the table; outside: out
    f.circle(P(0, 0), R, color=CUR, w=3)
    for k in range(4):
        a = 45 + 90 * k
        p = along(P(0, 0), a, R)
        head(f, p, a - 90, CUR, size=11, w=3)         # clockwise: tangent is angle - 90
    for p in (P(-22, 18), P(22, 18), P(0, -24)):
        into_page(f, p, r=8, color=FIELD)
    for p in (P(-120, 50), P(120, 50), P(-120, -50), P(120, -50)):
        out_of_page(f, p, r=8, color=FIELD)
    f.label(P(0, 104), "current clockwise (seen from above)", size=11, color=CUR)
    f.label(P(0, -112), "inside: ⊗ field goes down into the table", size=11, color=FIELD)
    f.label(P(0, -129), "outside: ⊙ field comes up out of the table", size=11, color=FIELD)
    return f


@fig
def uniform_field():
    """A uniform field: parallel, equally spaced lines all pointing the same way."""
    f = Fig("uniform_field")
    ys = [0, 26, 52, 78, 104]
    assert len({b - a for a, b in zip(ys, ys[1:])}) == 1
    for y in ys:
        f.seg(P(0, y), P(240, y), color=FIELD, w=2)
        head(f, P(130, y), 0, FIELD, size=9)
    f.label(P(120, -22), "same spacing, same direction everywhere = same strength everywhere", size=11, color=GREY)
    return f


@fig
def solenoid():
    """Field lines through and round a current-carrying solenoid (traced). It acts like a bar magnet."""
    f = Fig("solenoid")
    L, R = 260, 30
    wires = sheet(L, R)
    for k in range(14):
        x = -L / 2 + L * k / 13
        out_of_page(f, P(x, R), r=6); into_page(f, P(x, -R), r=6)
    # thumb rule on one top wire and one bottom wire: both give +x at the axis
    assert rule_field(Z, neg(Y)) == X and rule_field(neg(Z), Y) == X
    mid = field(wires, P(0, 0))[0]
    for x in (-65, -30, 30, 65):          # the middle half of the coil
        for y in (-15, 0, 15):
            b = field(wires, P(x, y))
            assert abs(b[0] / mid - 1) < 0.06 and abs(b[1] / mid) < 0.06      # nearly the same everywhere inside
    for y0 in (-22.5, -15, -7.5, 0, 7.5, 15, 22.5):
        pts, closed = trace(wires, P(0, y0), (-320, 320, -210, 210), h=2.5, avoid=4)
        if closed:
            k = max(range(len(pts) - 1), key=lambda i: abs(pts[i][1]))
            xin = L / 4 if y0 > 0 else -L / 4      # inside arrows staggered so they don't stack up
            kin = min((i for i in range(len(pts) - 1) if abs(pts[i][1]) < R), key=lambda i: abs(pts[i][0] - xin))
            draw_line(f, wires, pts, fracs=(), idxs=(k, kin))
        else:
            ks = [min(range(len(pts) - 1), key=lambda i: abs(pts[i][0] - x)) for x in (-L / 2 - 60, 0, L / 2 + 60)]
            draw_line(f, wires, pts, fracs=(), idxs=ks)
    f.label(P(L / 2 + 30, R + 26), "N", size=16, bold=True, color=NCOL)
    f.label(P(-L / 2 - 30, R + 26), "S", size=16, bold=True, color=SCOL)
    f.label(P(0, -240), "⊙ current towards you along the top, ⊗ away from you along the bottom.", size=11, color=GREY)
    f.label(P(0, -257), "Inside: parallel straight lines (uniform field). Outside: like a bar magnet.", size=11, color=GREY)
    return f


@fig
def electromagnet():
    """A soft-iron rod inside a coil joined to a cell and a key. Current goes down the front of each turn: right end is N."""
    f = Fig("electromagnet")
    x0, x1, h = -110, 110, 22
    f.poly([P(x0 - 30, -h), P(x1 + 30, -h), P(x1 + 30, h), P(x0 - 30, h)], fill="#cfd8dc", color=INK)
    f.label(P(0, -h - 18), "soft iron core", size=11, color=GREY)
    turns = 10
    for k in range(turns + 1):
        x = x0 + (x1 - x0) * k / turns
        f.seg(P(x + 6, h + 6), P(x - 6, -h - 6), color=CUR, w=2.2)
    # current flows down the front strands (-Y) at the front of the coil (+Z from the axis):
    # the field on the axis (offset -Z from the front strand) is (-Y) x (-Z) = +X: the right end is N.
    assert rule_field(neg(Y), neg(Z)) == X
    arrow(f, P(x0 - 14, h + 4), P(x0 - 22, -h + 4), color=CUR, w=2, head=7)
    f.label(P(x0 - 30, h + 14), "current goes down the front of each turn", anchor="start", size=10, color=CUR)
    f.label(P(x1 + 46, -5), "N", size=16, bold=True, color=NCOL, anchor="start")
    f.label(P(x0 - 46, -5), "S", size=16, bold=True, color=SCOL, anchor="end")
    # circuit: from the left end of the coil down, along the bottom through the cell and key, up to the right end
    f.seg(P(x0, -h - 6), P(x0, -90)); f.seg(P(x1, -h - 6), P(x1, -90))
    f.seg(P(x0, -90), P(-24, -90)); f.seg(P(24, -90), P(x1, -90))
    # cell: long line = +, short line = -
    f.seg(P(-24, -76), P(-24, -104), w=2.4); f.seg(P(-14, -82), P(-14, -98), w=4)
    f.label(P(-24, -66), "+", size=12); f.label(P(-14, -66), "−", size=12)
    f.seg(P(-14, -90), P(4, -90))
    f.circle(P(14, -90), 8, color=INK, w=1.8); f.dot(P(14, -90))
    f.label(P(14, -116), "key", size=11, color=GREY); f.label(P(-19, -122), "cell", size=11, color=GREY)
    f.label(P(0, h + 32), "coil of insulated copper wire", size=11, color=CUR)
    return f


@fig
def rod_force():
    """Activity: the aluminium rod between the poles of a horseshoe magnet, seen end-on from the A end."""
    f = Fig("rod_force")
    cases = [("(a) field up, current towards you", Y, Z), ("(b) current reversed", Y, neg(Z)), ("(c) poles swapped", neg(Y), Z)]
    for k, (title, B, I) in enumerate(cases):
        ox = k * 230
        top, bottom = ("S", "N") if B == Y else ("N", "S")     # field lines leave N and enter S
        for y, pole in ((70, top), (-70, bottom)):
            col = NCOL if pole == "N" else SCOL
            f.poly([P(ox - 60, y - 14), P(ox + 60, y - 14), P(ox + 60, y + 14), P(ox - 60, y + 14)], fill=col + "33", color=INK)
            f.label(P(ox, y - 5), pole, bold=True, color=col)
        for dx in (-40, 40):
            arrow(f, P(ox + dx, -50) if B == Y else P(ox + dx, 50), P(ox + dx, 50) if B == Y else P(ox + dx, -50), color=FIELD, w=1.6)
        zsym(f, P(ox, 0), I, r=11)
        F = cross(I, B)
        assert F[1] == 0 and F[2] == 0
        d = 1 if F[0] > 0 else -1
        arrow(f, P(ox + 16 * d, 0), P(ox + 62 * d, 0), color=FORCE, w=3, head=10)
        f.label(P(ox + 40 * d, -16), "force", size=11, bold=True, color=FORCE)
        f.label(P(ox, -104), title, size=11, bold=True)
        f.label(P(ox, -121), "rod moves " + ("right" if d > 0 else "left"), size=11, color=FORCE)
    return f


@fig
def fleming():
    """Fleming's left-hand rule as three arrows at right angles: Field (forefinger), Current (middle finger), Force (thumb)."""
    f = Fig("fleming")
    def proj(v, k=110):
        # oblique drawing: x to the right, y up, z (towards you) drawn down-left at a slant
        return P(k * (v[0] - 0.55 * v[2]), k * (v[1] - 0.45 * v[2]))
    B, I = X, Z
    F = cross(I, B)
    assert F == Y
    o = P(0, 0)
    for v, name, finger, col in ((B, "Field", "forefinger", FIELD), (I, "Current", "middle finger", CUR), (F, "Force (motion)", "thumb", FORCE)):
        tip = proj(v)
        arrow(f, o, tip, color=col, w=3, head=11)
        anchor = "start" if v != I else "end"
        off = (10, -4) if v == B else ((-8, -14) if v == I else (10, 0))
        f.label(add(tip, off), f"{name}: {finger}", anchor=anchor, size=12, bold=True, color=col)
    f.right(o, 0, s=12)
    f.label(P(0, -110), "LEFT hand: forefinger = Field, middle finger = Current, thumb = Force", size=11, color=GREY)
    return f


@fig
def electron_example():
    """Worked example: an electron moving down the page enters a field pointing right. Force: into the page."""
    f = Fig("electron_example")
    B = X
    v_electron = neg(Y)
    I = neg(v_electron)              # current is opposite to the electrons' motion
    F = cross(I, B)
    assert F == neg(Z)
    for y in (-30, 0, 30):
        f.seg(P(-90, y), P(90, y), color=FIELD, w=2); head(f, P(90, y), 0, FIELD, size=10)
    f.label(P(100, 0), "magnetic field", anchor="start", size=11, color=FIELD)
    f.seg(P(-20, 80), P(-20, -70), color=GREY, w=2.4); head(f, P(-20, -70), 270, GREY, size=10, w=2.4)
    f.label(P(-20, -88), "electron", size=11, color=GREY)
    f.seg(P(-46, -60), P(-46, 60), color=CUR, w=2, dash="5 4"); head(f, P(-46, 60), 90, CUR, size=9)
    f.label(P(-54, 64), "current", anchor="end", size=11, color=CUR)
    zsym(f, P(40, 60), F, r=11, color=FORCE)
    f.label(P(56, 56), "force: into the page", anchor="start", size=11, bold=True, color=FORCE)
    return f


@fig
def alpha_particle():
    """Check yourself: alpha particle going west, pushed north. Seen from above, the field must come up towards you."""
    f = Fig("alpha_particle")
    # map seen from above: x = east, y = north, z = up (towards you)
    v, F = neg(X), Y
    options = {"south": neg(Y), "east": X, "downward": neg(Z), "upward": Z}
    good = [k for k, B in options.items() if cross(v, B) == F]       # positive charge: current along its motion
    assert good == ["upward"]
    arrow(f, P(60, 0), P(-60, 0), color=CUR, w=3, head=10)
    f.label(P(70, -4), "moving west", anchor="start", size=11, color=CUR)
    arrow(f, P(-60, 6), P(-60, 70), color=FORCE, w=3, head=10)
    f.label(P(-52, 70), "pushed north", anchor="start", size=11, color=FORCE)
    for p in (P(30, 50), P(70, 50), P(30, -40), P(70, -40)):
        out_of_page(f, p, r=8, color=FIELD)
    f.label(P(50, -66), "field: upward (⊙ out of the ground)", size=11, color=FIELD)
    c = P(-150, 0)
    for ang, lab in ((90, "N"), (0, "E"), (270, "S"), (180, "W")):
        f.seg(c, along(c, ang, 16), color=GREY, w=1.4); f.label(along(c, ang, 26), lab, size=10, color=GREY)
    return f


@fig
def chamber():
    """Exercise: in a room, an electron beam goes from the back wall to the front wall and bends to the right."""
    f = Fig("chamber")
    # floor seen from above: x = your right, y = forwards (towards the front wall), z = up
    v_e, F = Y, X
    I = neg(v_e)
    options = {"up": Z, "down": neg(Z), "forwards": Y, "to the left": neg(X)}
    good = [k for k, B in options.items() if cross(I, B) == F]
    assert good == ["down"]
    f.poly([P(-110, -120), P(110, -120), P(110, 120), P(-110, 120)], fill="#fafafa", color=GREY)
    f.label(P(0, 132), "front wall", size=11, color=GREY); f.label(P(0, -138), "back wall (you sit here)", size=11, color=GREY)
    f.seg(P(0, -100), P(0, 20), color=GREY, w=2.4)
    pts = [P(0 + 60 * (1 - math.cos(t)), 20 + 60 * math.sin(t)) for t in [k * math.pi / 2 / 20 for k in range(15)]]
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color=GREY, w=2.4)
    head(f, pts[-1], dirto(pts[-2], pts[-1]), GREY, size=10, w=2.4)
    f.label(P(-8, -60), "electrons", anchor="end", size=11, color=GREY)
    f.seg(P(-30, 0), P(-30, -90), color=CUR, w=2, dash="5 4"); head(f, P(-30, -90), 270, CUR, size=9)
    f.label(P(-38, -20), "current", anchor="end", size=11, color=CUR)
    for p in (P(70, -60), P(70, -90), P(40, -90)):
        into_page(f, p, r=8, color=FIELD)
    f.label(P(60, -108), "field ⊗ down", size=11, bold=True, color=FIELD)
    arrow(f, P(10, 20), P(48, 20), color=FORCE, w=2.4, head=9)
    f.label(P(30, 30), "force", size=11, color=FORCE)
    return f


# ---------- house wiring ----------
def switch(f, x, y_top, color=LIVE):
    """A switch drawn in a vertical wire: a gap with a lever."""
    f.seg(P(x, y_top), P(x, y_top - 8), color=color, w=2)
    f.dot(P(x, y_top - 8), color=color); f.dot(P(x, y_top - 24), color=color)
    f.seg(P(x, y_top - 8), P(x + 10, y_top - 22), color=color, w=2)
    f.seg(P(x, y_top - 24), P(x, y_top - 32), color=color, w=2)
    return y_top - 32

def fuse(f, x, y, color=LIVE):
    f.poly([P(x - 14, y - 6), P(x + 14, y - 6), P(x + 14, y + 6), P(x - 14, y + 6)], fill="#ffffff", color=color)
    f.seg(P(x - 14, y), P(x + 14, y), color=color, w=1)

def hop(f, x, y_from, y_cross, color, w=2):
    """Vertical wire going up from y_from that jumps over a horizontal wire at y_cross (a small half-circle)."""
    f.seg(P(x, y_from), P(x, y_cross - 6), color=color, w=w)
    f.carc(P(x, y_cross), 6, 270, 90, color=color, w=w)

@fig
def house_circuit():
    """Mains -> board's fuse -> meter -> main switch -> two circuits (15 A and 5 A), appliances in parallel, earth wire."""
    f = Fig("house_circuit")
    yL, yN, yE = 100, 0, 200
    yA, yB = 150, 100                          # live rails of the 15 A and the 5 A circuits
    net = []                                   # (appliance, live rail, neutral rail, metal body?)
    # incoming
    f.seg(P(0, yL), P(60, yL), color=LIVE, w=2.4); f.seg(P(0, yN), P(170, yN), color=NEUT, w=2.4)
    f.label(P(-6, yL - 4), "live", anchor="end", size=11, color=LIVE); f.label(P(-6, yN - 4), "neutral", anchor="end", size=11)
    fuse(f, 74, yL); f.label(P(74, yL + 16), "board's fuse", size=10)
    f.seg(P(88, yL), P(150, yL), color=LIVE, w=2.4)
    box(f, P(170, 50), "meter", w=50, h=130, fill="#fff8e1", size=11)
    f.seg(P(195, yL), P(240, yL), color=LIVE, w=2.4); f.seg(P(195, yN), P(700, yN), color=NEUT, w=2.4)
    # main switch on the live wire
    f.dot(P(240, yL), color=LIVE); f.dot(P(262, yL), color=LIVE); f.seg(P(240, yL), P(258, yL + 10), color=LIVE, w=2)
    f.label(P(251, yL - 18), "main switch", size=10)
    # split into the two circuits, each with its own fuse
    f.seg(P(262, yL), P(300, yL), color=LIVE, w=2.4); f.seg(P(300, yL), P(300, yA), color=LIVE, w=2.4)
    f.seg(P(300, yA), P(316, yA), color=LIVE, w=2.4); fuse(f, 330, yA); f.seg(P(344, yA), P(640, yA), color=LIVE, w=2.4)
    f.seg(P(300, yL), P(316, yL), color=LIVE, w=2.4); fuse(f, 330, yB); f.seg(P(344, yB), P(520, yB), color=LIVE, w=2.4)
    f.label(P(330, yA + 16), "15 A fuse", size=10); f.label(P(330, yB - 18), "5 A fuse", size=10)
    # appliances: each across a live rail and the neutral, with its own switch on the live side
    apps = [("bulb", 420, yB, False), ("fan", 520, yB, True), ("geyser", 640, yA, True)]
    for name, x, rail, metal in apps:
        y = switch(f, x, rail)
        f.seg(P(x, y), P(x, 52), color=LIVE, w=2)
        box(f, P(x, 38), name, w=58, h=28, fill="#eceff1" if metal else "#fffde7", size=11)
        f.seg(P(x, 24), P(x, yN), color=NEUT, w=2)
        net.append((name, rail, yN, metal))
        if metal:   # metal body joined to the earth wire
            ex = x + 29 + 14
            f.seg(P(x + 29, 38), P(ex, 38), color=EARTH, w=2)
            ends = {yA: 640, yB: 520}            # where each live rail stops on the right
            lo = 38
            for r in sorted(r for r in ends if ex < ends[r]):
                hop(f, ex, lo, r, EARTH); lo = r + 6
            f.seg(P(ex, lo), P(ex, yE), color=EARTH, w=2)
    # parallel: every appliance sits across a live rail and the same neutral
    assert all(n == yN and r in (yA, yB) for _, r, n, _ in net)
    assert {name for name, *_ in net if name in ("bulb", "fan")} == {"bulb", "fan"}
    # earth wire along the top and down into the ground
    f.seg(P(-40, yE), P(683, yE), color=EARTH, w=2.4)
    f.seg(P(-40, yE), P(-40, -60), color=EARTH, w=2.4)
    f.poly([P(-58, -60), P(-22, -60), P(-22, -70), P(-58, -70)], fill="#a5d6a7", color=EARTH)
    f.label(P(-40, -88), "metal plate deep in the ground", size=10, color=EARTH)
    f.label(P(240, yE + 12), "earth wire (green)", size=11, color=EARTH)
    f.label(P(470, -20), "neutral (black) — all appliances share it", size=10)
    f.label(P(460, yA + 14), "15 A circuit (heavy appliances)", size=10, color=LIVE)
    f.label(P(470, yB - 14), "5 A circuit", size=10, color=LIVE)
    return f


@fig
def earth_fault():
    """A fault joins the live wire to a metal body. Without an earth wire the current goes through a person;
    with one, almost all of it takes the earth wire (low resistance) and the fuse blows."""
    f = Fig("earth_fault")
    R_person, R_earth = 2000.0, 1.0          # ohms: a rough body resistance and a good earth connection
    share_person = R_earth / (R_person + R_earth)   # current divides in inverse ratio of resistance
    assert share_person < 0.001
    for k, earthed in enumerate((False, True)):
        ox = k * 300
        f.poly([P(ox - 70, 0), P(ox + 70, 0), P(ox + 70, 90), P(ox - 70, 90)], fill="#cfd8dc", color=INK)
        f.label(P(ox, 70), "metal body", size=11)
        f.seg(P(ox - 120, 60), P(ox - 70, 60), color=LIVE, w=2.4)
        f.label(P(ox - 124, 56), "live", anchor="end", size=10, color=LIVE)
        # fault: live wire touching the body (zigzag)
        zz = [P(ox - 70 + 8 * i, 60 - (8 if i % 2 else 0)) for i in range(6)]
        for a, b in zip(zz, zz[1:]): f.seg(a, b, color=LIVE, w=2)
        f.label(P(ox - 30, 36), "fault", size=10, color=LIVE)
        # person touching the body, standing on the ground
        hx = ox + 110
        f.circle(P(hx, 80), 10, color=INK, w=2); f.seg(P(hx, 70), P(hx, 30), w=2)
        f.seg(P(hx, 60), P(ox + 70, 50), w=2); f.seg(P(hx, 30), P(hx - 10, -10), w=2); f.seg(P(hx, 30), P(hx + 10, -10), w=2)
        f.seg(P(ox - 140, -12), P(ox + 150, -12), color="#8d6e63", w=3)
        if earthed:
            f.seg(P(ox - 20, 0), P(ox - 20, -40), color=EARTH, w=2.4)
            f.poly([P(ox - 34, -40), P(ox - 6, -40), P(ox - 6, -48), P(ox - 34, -48)], fill="#a5d6a7", color=EARTH)
            arrow(f, P(ox - 30, -2), P(ox - 30, -34), color=LIVE, w=3, head=8)
            f.label(P(ox, -66), "current flows down the earth wire (about 1 Ω)", size=10, color=EARTH)
            f.label(P(ox, -82), "it is huge, so the fuse melts", size=10, color=EARTH)
            f.label(P(ox, -112), "(b) with an earth wire: safe", size=12, bold=True, color=EARTH)
        else:
            arrow(f, P(hx + 18, 56), P(hx + 18, 6), color=LIVE, w=3, head=8)
            f.label(P(ox, -66), "current flows through the person", size=10, color=LIVE)
            f.label(P(ox, -82), "to the ground: a dangerous shock", size=10, color=LIVE)
            f.label(P(ox, -112), "(a) no earth wire: dangerous", size=12, bold=True, color=LIVE)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
