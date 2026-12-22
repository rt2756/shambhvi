"""Figures for class 11 Maths Ch 11, Introduction to Three-Dimensional Geometry -> assets/img/class11/math/11/*.svg
Every point is given by its three real coordinates. pr() draws it: y to the right, z up, x slanted towards the reader."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/11")
SX, SY = -.52, -.42
O = (0, 0, 0)


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def pr(P): x, y, z = P; return (y + SX*x, z + SY*x)
def sub(P, Q): return tuple(a - b for a, b in zip(P, Q))
def add(P, v, t=1): return tuple(a + t*b for a, b in zip(P, v))
def dot3(u, v): return sum(a*b for a, b in zip(u, v))
def size3(u): return math.sqrt(dot3(u, u))
def unit(u): return tuple(a/size3(u) for a in u)


class Space(Plot):
    def ax(self, a, b, c, neg=0):
        for P, lab, at in (((a, 0, 0), "$x$", "w"), ((0, b, 0), "$y$", "e"), ((0, 0, c), "$z$", "n")):
            self.arrow(pr(tuple(-neg*(v > 0) for v in P)), pr(P), w=1.5); self.text(pr(P), lab, at=at)
    def s(self, P, Q, length=None, **kw):
        if length is not None: assert abs(size3(sub(P, Q)) - length) < 1e-9, f"{self.name}: length {size3(sub(P, Q))}, not {length}"
        self.seg(pr(P), pr(Q), **kw)
    def d(self, P, lab=None, **kw): self.dot(pr(P), lab, **kw)
    def t(self, P, lab, **kw): self.text(pr(P), lab, **kw)
    def face(self, *pts, **kw): self.region([pr(P) for P in pts], **kw)
    def right(self, A, V, B, s=.28, color=INK):
        u, v = unit(sub(A, V)), unit(sub(B, V)); assert abs(dot3(u, v)) < 1e-9, f"{self.name}: no right angle at {V}"
        P = [add(V, u, s), add(add(V, u, s), v, s), add(V, v, s)]
        for a, b in zip(P, P[1:]): self.s(a, b, color=color, w=1.3)
    def arc(self, A, V, B, lab, r, color, lr, expect=None):
        """Arc in the plane AVB from VA to VB, drawn from the real angle."""
        u, w = unit(sub(A, V)), unit(sub(B, V)); th = math.acos(dot3(u, w)); n = unit(add(w, u, -dot3(u, w)))
        if expect is not None: assert abs(math.degrees(th) - expect) < 1e-6
        at = lambda k, r: add(V, tuple(math.cos(k)*a + math.sin(k)*b for a, b in zip(u, n)), r)
        self.param(lambda k: pr(at(k, r))[0], lambda k: pr(at(k, r))[1], 0, th, color=color, w=1.8, n=40); self.t(at(th/2, lr), lab, color=color)
    def box(self, x, y, z, hidden=True, base=O, color=HELP):
        c = lambda i, j, k: add(base, (i*x, j*y, k*z)); n = 0
        for i in (0, 1):
            for j in (0, 1):
                for a, b in ((c(0, i, j), c(1, i, j)), (c(i, 0, j), c(i, 1, j)), (c(i, j, 0), c(i, j, 1))):
                    back = c(0, 0, 0) in (a, b); n += 1; self.s(a, b, color=color, w=1.6, dash=DASH if back else None)
        assert n == 12


# box with P: OA = x, AM = y, MP = z
X, Y, Z = 2.6, 3.6, 2.4
p = Space("box", (-2.6, 5.2), (-1.8, 4), 56); p.face((0, 0, 0), (X, 0, 0), (X, Y, 0), (0, Y, 0)); p.box(X, Y, Z); p.ax(4.2, 4.8, 3.4)
A, M, P = (X, 0, 0), (X, Y, 0), (X, Y, Z)
p.s(O, A, color=GIVEN, w=3); p.s(A, M, color=ORANGE, w=3); p.s(M, P, color=PURPLE, w=3); p.right(A, M, P); p.right(O, A, M)
p.t((X/2, 0, 0), "$x$", at="nw", color=GIVEN); p.t((X, Y/2, 0), "$y$", at="s", color=ORANGE); p.t((X, Y, .3*Z), "$z$", at="e", color=PURPLE)
p.d(O, "$O$", at="ne"); p.d(A, "$A$", at="s"); p.d((0, Y, 0), "$B$", at="ne"); p.d((0, 0, Z), "$C$", at="ne"); p.d(M, "$M$", at="se"); p.d(P, "$P(x, y, z)$", at="nw", color=ASK)
fig("box", p)

# octants from above: x to the right, y up, as in the plane
NAMES = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
def octant(x, y, z): return NAMES[{(1, 1): 0, (0, 1): 1, (0, 0): 2, (1, 0): 3}[(x > 0, y > 0)] + (0 if z > 0 else 4)]
assert [octant(*v) for v in ((1, 2, 3), (4, -2, 3), (4, -2, -5), (4, 2, -5), (-4, 2, -5), (-4, 2, 5), (-3, -1, 6), (-2, -4, -7))] == ["I", "IV", "VIII", "V", "VI", "II", "III", "VII"]
def view(name, z, fill):
    p = Plot(name, (-2.3, 2.3), (-2.1, 2.1), 42); p.region([(-2, -1.9), (2, -1.9), (2, 1.9), (-2, 1.9)], fill=fill, opacity=.5); p.axes()
    for x in (-1, 1):
        for y in (-1, 1): p.text((x*1.1, y*1.05), octant(x, y, z), bold=True, size=20)
    return p
fig("octants", panels([view("a", 1, FILL_BLUE), view("b", -1, FILL_ORANGE)], captions=["above the floor, $z > 0$", "below the floor, $z < 0$"]))

# plane x = 3
p = Space("plane", (-3, 4.6), (-2.6, 3.6), 52); a = 3
p.face((a, -.9, -.7), (a, 3.2, -.7), (a, 3.2, 2.5), (a, -.9, 2.5)); c = [(a, -.9, -.7), (a, 3.2, -.7), (a, 3.2, 2.5), (a, -.9, 2.5)]
for u, v in zip(c, c[1:] + c[:1]): p.s(u, v, color=GIVEN, w=1.8)
p.ax(4.8, 4, 3.2); p.d((a, 0, 0), "$(3, 0, 0)$", at="se", color=ASK); p.s((a, 0, 0), (a, 2.9, 0), color=HELP, dash=DASH); p.s((a, 0, 0), (a, 0, 2.3), color=HELP, dash=DASH)
p.t((a, 2.55, 2.15), "$x = 3$", color=GIVEN); p.d(O, "$O$", at="ne"); fig("plane", p)

# distance: box with diagonal PQ
p = Space("distance", (-2.2, 5.4), (-1.6, 3.6), 62); X, Y, Z = 2.4, 4, 2.4; p.box(X, Y, Z)
P, N, Q, K = (X, 0, 0), (0, Y, 0), (0, Y, Z), (X, Y, 0)
p.face(P, N, Q); p.s(P, N, color=ORANGE, w=2.8); p.s(N, Q, color=PURPLE, w=2.8); p.s(P, Q, color=ASK, w=3); p.right(P, N, Q); p.right(P, K, N)
p.d(P, "$P$", at="sw"); p.d(N, "$N$", at="e"); p.d(Q, "$Q$", at="ne"); p.t((X, Y/2, 0), "$y_2 - y_1$", at="s", color="#455a64"); p.t((X/2, Y, 0), "$x_2 - x_1$", at="se", color="#455a64"); p.t((0, Y, Z/2), "$z_2 - z_1$", at="e", color=PURPLE)
fig("distance", p)

# regular tetrahedron in a cube
SX, SY = -.36, -.25          # another slant, so that no edge runs through a corner
p = Space("tetra", (-1.8, 3.6), (-1.6, 3.2), 74); S = 2.6; p.box(S, S, S)
A, B, C, D = O, (S, S, 0), (S, 0, S), (0, S, S)
for u, v in ((A, B), (B, C), (C, D), (D, A)): p.s(u, v, length=S*math.sqrt(2), color=ASK, w=3)
for u, v in ((A, C), (B, D)): p.s(u, v, length=S*math.sqrt(2), color=GIVEN, w=2.4)
p.d(A, "$A$", at="s"); p.d(B, "$B$", at="se"); p.d(C, "$C$", at="w"); p.d(D, "$D$", at="ne"); fig("tetra", p); SX, SY = -.52, -.42

# section formula with shadows, 2 : 3
p = Space("section", (-2.9, 6), (-2.2, 4.6), 56); P, Q = (3.4, 1, 2), (1, 5.6, 3.8); R = add(P, sub(Q, P), .4); fl = lambda P: (P[0], P[1], 0)
assert abs(size3(sub(R, P))*3 - size3(sub(Q, R))*2) < 1e-9 and abs(size3(sub(fl(R), fl(P)))*3 - size3(sub(fl(Q), fl(R)))*2) < 1e-9
p.face(fl(P), fl(Q), Q, P); p.ax(5, 6, 4)
for u in (P, Q, R): p.s(fl(u), u, color=HELP, dash=DASH)
p.s(fl(P), fl(Q), color=ORANGE, w=2.6); p.s(P, Q, color=GIVEN, w=3); p.right(P, fl(P), fl(Q), color=HELP)
p.d(P, "$P$", at="nw"); p.d(Q, "$Q$", at="n"); p.d(R, "$R$", at="n", color=ASK); p.d(O, "$O$", at="ne")
for u, l in ((P, "$P$′"), (Q, "$Q$′"), (R, "$R$′")): p.d(fl(u), l, at="s", color=ORANGE)
p.t(add(P, sub(R, P), .5), "$p$", at="nw", color=GIVEN); p.t(add(R, sub(Q, R), .5), "$q$", at="nw", color=GIVEN); fig("section", p)

# direction angles
SX, SY = -.36, -.5           # another slant: with the usual one the angle alpha is seen from the side
p = Space("dircos", (-2.2, 4.8), (-2.6, 3.4), 64); P = (2.2, 3.6, 2.2); p.ax(4.4, 4.7, 3.2)
p.s(O, P, color=ASK, w=3); p.d(P, "$P(x, y, z)$", at="ne", color=ASK); p.d(O, "$O$", at="nw"); p.t(add(O, P, .8), "$r$", at="nw", color=ASK)
A = (P[0], 0, 0); p.s(A, P, color=HELP, dash=DASH); p.right(O, A, P, s=.3, color=HELP); p.d(A, "$A(x, 0, 0)$", at="se")
p.arc((1, 0, 0), O, P, "$\\alpha$", 1, GIVEN, 1.35); p.arc((0, 1, 0), O, P, "$\\beta$", 2, ORANGE, 2.3); p.arc((0, 0, 1), O, P, "$\\gamma$", 1.4, PURPLE, 1.7); fig("dircos", p); SX, SY = -.52, -.42

# angle between two unit steps
p = Space("angle", (-2.6, 4.6), (-1.9, 4), 62); k = 3.2; u, v = unit((1.2, .5, 2.2)), unit((.9, 2.6, .9)); P, Q = tuple(k*a for a in u), tuple(k*a for a in v); p.ax(3.9, 4.2, 3.7)
p.face(O, P, Q); p.s(O, P, length=k, color=GIVEN, w=3); p.s(O, Q, length=k, color=ORANGE, w=3); p.s(P, Q, color=ASK, w=2.6)
p.arc(P, O, Q, "$\\theta$", .9, INK, 1.25); p.d(O, "$O$", at="nw"); p.d(P, "$P(l_1, m_1, n_1)$", at="w", color=GIVEN); p.d(Q, "$Q(l_2, m_2, n_2)$", at="e", color=ORANGE)
p.t(add(O, P, .55), "$1$", at="w", color=GIVEN); p.t(add(O, Q, .72), "$1$", at="se", color=ORANGE); fig("angle", p)

# unfolded box 3, 4, 5
p = Plot("unfold", (-.6, 7.6), (-.8, 5.6), 50); a, b, c = 3, 4, 5
p.region([(0, 0), (a, 0), (a, c), (0, c)]); p.region([(a, 0), (a + b, 0), (a + b, c), (a, c)], fill=FILL_ORANGE)
for u, v in (((0, 0), (a + b, 0)), ((a + b, 0), (a + b, c)), ((a + b, c), (0, c)), ((0, c), (0, 0))): p.seg(u, v)
p.seg((a, 0), (a, c), dash=DASH, color=HELP); p.seg((0, 0), (a + b, c), color=ASK, w=3, expect=math.sqrt(74)); p.dot((0, 0), "start", at="sw", color=ASK); p.dot((a + b, c), "end", at="ne", color=ASK)
p.text((a/2, 0), "$a = 3$", at="s"); p.text((a + b/2, 0), "$b = 4$", at="s"); p.text((a + b, c/2), "$c = 5$", at="e"); p.text((a, 4.3), "edge", at="w", color="#455a64"); fig("unfold", p)

# tests: a box with lettered corners, and a lamp with one shadow
p = Space("test_box", (-3, 7), (-2.4, 4), 44); p.box(4, 6, 3); p.ax(5.4, 7, 4)
for P, l, at in ((O, "$O$", "ne"), ((4, 0, 0), "$E$", "s"), ((0, 6, 0), "$F$", "ne"), ((0, 0, 3), "$G$", "ne"), ((4, 6, 0), "$H$", "se"), ((4, 0, 3), "$K$", "w"), ((0, 6, 3), "$L$", "e"), ((4, 6, 3), "$N$", "ne")): p.d(P, l, at=at)
p.t((4, 3, 0), "$6$", at="s"); p.t((2, 6, 0), "$4$", at="se"); p.t((0, 6, 1.5), "$3$", at="e"); fig("test_box", p)

# the lamp and P stand at their true places in the question; the ray stops above the floor, so the picture doesn't show the answer
p = Space("test_lamp", (-3.6, 9), (-2.9, 6.6), 42); Lm, P = (2, 4, 6), (4, 3, 2); END = add(Lm, sub(P, Lm), 1.27); assert END[2] > 0
p.face((6, 0, 0), (6, 8.6, 0), (0, 8.6, 0), O); p.ax(6.6, 9.2, 6); p.s(Lm, (2, 4, 0), color=HELP, dash=DASH); p.s(P, (4, 3, 0), color=HELP, dash=DASH); p.s(Lm, P, color=ORANGE, w=2.2); p.s(P, END, color=ORANGE, w=2.2, dash=DASH)
p.d(Lm, "lamp", at="n", color=ORANGE); p.d(P, "$P$", at="nw", color=GIVEN); p.d(O, "$O$", at="nw"); fig("test_lamp", p)
