"""Figures for class 12 Maths Ch 3, Matrices -> assets/img/class12/math/3/*.svg

Every product, transpose and image point is computed here from the matrices, and the drawn numbers are taken from the result.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class12/math/3")


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def mul(A, B):
    assert len(A[0]) == len(B); return [[sum(A[i][j]*B[j][k] for j in range(len(B))) for k in range(len(B[0]))] for i in range(len(A))]
def turn(A): return [list(r) for r in zip(*A)]
def mv(A, P): return tuple(r[0] for r in mul(A, [[P[0]], [P[1]]]))


def box(p, x0, y0, x1, y1, fill=None, color=INK, w=1.6, opacity=1):
    q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if fill: p.region(q, fill=fill, opacity=opacity)
    if w:
        for u, v in zip(q, q[1:] + q[:1]): p.seg(u, v, color=color, w=w)
def matrix(p, x, y, M, cw=1.0, rh=1.0, row=None, col=None, cell=None, color=lambda i, j: INK, shade=(FILL_BLUE, FILL_ORANGE)):
    """Draws M with its top left corner at (x, y); returns the place of element (i, j). row/col/cell are shaded."""
    m, n = len(M), len(M[0]); at = lambda i, j: (x + (j + 0.5)*cw, y - (i + 0.5)*rh); W, Hh = n*cw, m*rh
    if row is not None: box(p, x + 0.06, y - (row + 1)*rh + 0.08, x + W - 0.06, y - row*rh - 0.08, fill=shade[0], w=0)
    if col is not None: box(p, x + col*cw + 0.08, y - Hh + 0.06, x + (col + 1)*cw - 0.08, y - 0.06, fill=shade[1], w=0)
    if cell: i, j = cell; box(p, x + j*cw + 0.08, y - (i + 1)*rh + 0.08, x + (j + 1)*cw - 0.08, y - i*rh - 0.08, fill=FILL_GREEN, w=0)
    for X, s in ((x - 0.08, 0.2), (x + W + 0.08, -0.2)):
        p.seg((X, y), (X, y - Hh), w=2); p.seg((X, y), (X + s, y), w=2); p.seg((X, y - Hh), (X + s, y - Hh), w=2)
    for i in range(m):
        for j in range(n): p.text(at(i, j), M[i][j] if isinstance(M[i][j], str) else f"${M[i][j]}$", color=color(i, j))
    return at


# ---------------------------------------------------------------- order, types
a = [[f"$a_{{{i}{j}}}$" for j in range(1, 5)] for i in range(1, 4)]
p = Plot("order", (-2.1, 4.4), (-3.3, 1.0), 46); at = matrix(p, 0, 0, a, row=1, col=2, cell=(1, 2))
p.text((-0.35, -1.5), "row $2$", at="w", color=GIVEN); p.text((2.5, 0.15), "column $3$", at="n", color=ORANGE); fig("order", p)

p = Plot("nest", (0, 9.4), (0, 4.9), 44)
for k, (name, fill) in enumerate((("square", "#f5f5f5"), ("diagonal", FILL_BLUE), ("scalar", FILL_GREEN), ("identity $I$", FILL_ORANGE))):
    box(p, 0.1 + 1.0*k, 0.1 + 0.18*k, 9.3 - 0.35*k, 4.8 - 0.95*k, fill=fill); p.text((0.3 + 1.0*k, 4.8 - 0.95*k - 0.48), name, at="e", gap=2)
fig("nest", p)

# ---------------------------------------------------------------- row by column
A, B = [[2, 5], [8, 10]], [[5, 4], [50, 40]]; C = mul(A, B); assert C == [[260, 208], [540, 432]]
p = Plot("rbc", (-0.3, 9.6), (-3.3, 0.9), 46)
matrix(p, 0, 0, A, row=1); matrix(p, 2.7, 0, B, col=0); p.text((5.25, -1), "$=$"); matrix(p, 5.9, 0, C, cw=1.35, cell=(1, 0))
p.text((1, 0.1), "needs", at="n", color=GIVEN); p.text((3.7, 0.1), "prices", at="n", color=ORANGE); p.text((7.25, 0.1), "bills", at="n", color=ANS)
assert A[1][0]*B[0][0] + A[1][1]*B[1][0] == C[1][0]; p.text((4.4, -2.75), r"$8 \times 5 + 10 \times 50 = 540$"); fig("row_by_column", p)

p = Plot("fit", (-0.2, 8.6), (-1.5, 1.9), 48); matrix_order = lambda A, B: (A[0], B[1]) if A[1] == B[0] else None; assert matrix_order((2, 3), (3, 4)) == (2, 4)
for x, n, q in ((0, "$A$", ("2", "3")), (3, "$B$", ("3", "4")), (6.4, "$AB$", ("2", "4"))):
    box(p, x, -0.5, x + 2, 0.5, fill=FILL_BLUE if x < 6 else FILL_GREEN); p.text((x + 1, 0.5), n, at="n"); p.text((x + 0.4, 0), f"${q[0]}$"); p.text((x + 1, 0), r"$\times$"); p.text((x + 1.6, 0), f"${q[1]}$")
p.text((5.7, 0), "$=$"); p.seg((1.6, -0.35), (1.6, -0.8), color=ASK); p.seg((3.4, -0.35), (3.4, -0.8), color=ASK); p.seg((1.6, -0.8), (3.4, -0.8), color=ASK); p.text((2.5, -0.85), "must agree", at="s", color=ASK)
fig("orders_fit", p)

# ---------------------------------------------------------------- matrices as movements
R, M = [[0, -1], [1, 0]], [[1, 0], [0, -1]]; F = [(0.3, 1.2), (0.3, 2.7), (1.1, 2.7), (0.3, 2.0), (0.9, 2.0)]
assert mul(R, M) == [[0, 1], [1, 0]] and mul(M, R) == [[0, -1], [-1, 0]]
def letter(name, stages):
    """stages: (points, colour, dash)."""
    p = Plot(name, (-2.9, 2.9), (-2.9, 2.9), 34); p.axes(ticks=[], yticks=[], origin=None)
    for (a, b, c, d, e), col, dash in stages:
        for u, v in ((a, b), (b, c), (d, e)): p.seg(u, v, color=col, w=3 if not dash else 2, dash=dash)
    return p
go = lambda X, pts: [mv(X, q) for q in pts]
fig("order_matters", panels([letter("F1", [(F, HELP, None), (go(M, F), HELP, DASH), (go(R, go(M, F)), ASK, None)]), letter("F2", [(F, HELP, None), (go(R, F), HELP, DASH), (go(M, go(R, F)), ASK, None)])],
                            captions=["reflect, then turn: $AB$", "turn, then reflect: $BA$"]))
assert go(R, go(M, F)) == go(mul(R, M), F) and go(M, go(R, F)) == go(mul(M, R), F)

P, Q = [[1, 0], [0, 0]], [[0, 0], [0, 1]]; X = (3, 2); Y = mv(P, X); Z = mv(Q, Y); assert Y == (3, 0) and Z == (0, 0) and mul(Q, P) == [[0, 0], [0, 0]]
p = Plot("squash", (-0.8, 4.3), (-0.9, 3), 50); p.axes(ticks=[], yticks=[], origin=None)
p.arrow(X, (Y[0], Y[1] + 0.12), color=GIVEN); p.arrow((Y[0] - 0.12, 0), (0.12, 0), color=ASK, w=3); p.dot(X, "$X$", at="ne"); p.dot(Y, "$PX$", at="s", color=GIVEN); p.dot(Z, "$Q(PX) = O$", at="se", color=ASK)
fig("squash", p)

# ---------------------------------------------------------------- roads
def roads(name, pos, E, unit=50, r=0.27):
    xs, ys = [q[0] for q in pos.values()], [q[1] for q in pos.values()]; p = Plot(name, (min(xs) - 0.6, max(xs) + 0.6), (min(ys) - 0.6, max(ys) + 0.6), unit)
    for a, b in E:
        A, B = pos[a], pos[b]; d = dist(A, B); u = ((B[0] - A[0])/d, (B[1] - A[1])/d); off = 0.1 if (b, a) in E else 0; n = (-u[1]*off, u[0]*off)
        p.arrow((A[0] + u[0]*r + n[0], A[1] + u[1]*r + n[1]), (B[0] - u[0]*r + n[0], B[1] - u[1]*r + n[1]), color=GIVEN, w=2)
    for k, q in pos.items():
        x, y = p.T(q); p.back.append(f'<circle cx="{x}" cy="{y}" r="{r*unit:.1f}" fill="{FILL_BLUE}" stroke="{INK}" stroke-width="1.6"/>'); p.text(q, f"${k}$")
    return p
def table(E, n): return [[int((i, j) in E) for j in range(1, n + 1)] for i in range(1, n + 1)]
E = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 1)]; assert mul(table(E, 4), table(E, 4)) == [[0, 0, 0, 2], [1, 0, 0, 0], [1, 0, 0, 0], [0, 1, 1, 0]]
fig("routes", roads("routes", {1: (0, 1.3), 2: (2, 2.6), 3: (2, 0), 4: (4, 1.3)}, E))

# ---------------------------------------------------------------- transpose, symmetric, free places
A = [[3, 5], [7, 1], [0, -2]]; cols = [GIVEN, ORANGE, ANS]
p = Plot("transpose", (-0.8, 8.2), (-3.2, 0.9), 44); matrix(p, 0, 0, A, color=lambda i, j: cols[i]); matrix(p, 4.6, -0.5, turn(A), color=lambda i, j: cols[j]); assert turn(turn(A)) == A
p.arrow((2.6, -1.5), (4.1, -1.5), color=HELP); p.text((1, 0.1), "$A$", at="n"); p.text((6.1, -0.4), "$A\\prime$", at="n"); fig("transpose", p)

def pattern(name, M, minus):
    p = Plot(name, (-0.35, 3.35), (-3.3, 0.3), 46); c = {(0, 1): GIVEN, (0, 2): ORANGE, (1, 2): ANS}
    for i in range(3):
        for j in range(i): assert M[i][j] == (f"$-{M[j][i][1:-1]}$" if minus else M[j][i])
    for i in range(3): box(p, i + 0.08, -i - 0.92, i + 0.92, -i - 0.08, fill="#eceff1", w=0)
    matrix(p, 0, 0, M, color=lambda i, j: c.get((min(i, j), max(i, j)), INK)); return p
fig("mirror", panels([pattern("sy", [["$p$", "$a$", "$b$"], ["$a$", "$q$", "$c$"], ["$b$", "$c$", "$r$"]], False), pattern("sk", [["$0$", "$a$", "$b$"], ["$-a$", "$0$", "$c$"], ["$-b$", "$-c$", "$0$"]], True)],
                     captions=["symmetric", "skew symmetric"]))
def free(name, skew):
    p = Plot(name, (-0.1, 3.1), (-3.1, 0.1), 50); n = 0
    for i in range(3):
        for j in range(3):
            f = i < j or (i == j and not skew); n += f; box(p, j, -i - 1, j + 1, -i, fill=FILL_GREEN if f else "#eceff1", w=1.4)
            p.text((j + 0.5, -i - 0.5), "free" if f else "$0$" if i == j else "forced", size=13, color=ANS if f else INK)
    return p, n
(a, n1), (b, n2) = free("fs", False), free("fk", True); assert (n1, n2) == (6, 3)
fig("free_places", panels([a, b], captions=["symmetric: $6$ free places", "skew symmetric: $3$ free places"]))

# ---------------------------------------------------------------- rotation, row operation
c = lambda t: (2.6*math.cos(math.radians(t)), 2.6*math.sin(math.radians(t))); s3 = math.sqrt(3)/2; T = [[s3, -0.5], [0.5, s3]]
p = Plot("turns", (-1.2, 4.0), (-0.9, 3.4), 56); p.axes(ticks=[], yticks=[], origin=None); on = lambda x, y: x*x + y*y - 2.6**2
p.param(lambda t: c(t)[0], lambda t: c(t)[1], -18, 116, color=HELP, w=1.6); q = c(15)
for k, n in enumerate(("$X$", "$AX$", "$A^2X$", "$A^3X$")):
    assert dist(q, c(15 + 30*k)) < 1e-9; p.seg((0, 0), q, color=HELP, w=1.5); p.dot(q, n, at=("e", "ne", "ne", "nw")[k], on=on, color=ASK if k else GIVEN)
    if k < 3: p.angle((0, 0), q, mv(T, q), "$30\\circ$", expect=30, r=62 + 6*k)
    q = mv(T, q)
p.text((0, 0), "$O$", at="sw"); fig("turns", p)

p = Plot("lines", (-1.4, 5.8), (-0.9, 4.2), 50); p.axes(ticks=[1], yticks=[2], origin="$O$")
p.line_eq(1, 2, -5, color=GIVEN); p.line_eq(3, -1, -1, color=HELP, dash=DASH, w=2); p.line_eq(0, 7, -14, color=ANS)
for f in (lambda x, y: x + 2*y - 5, lambda x, y: 3*x - y - 1, lambda x, y: 7*y - 14): p.dot((1, 2), on=f, color=ASK)
p.text((4.4, 0.3), "$x + 2y = 5$", at="ne", color=GIVEN); p.text((1.55, 3.65), "$3x - y = 1$", at="e", color=HELP); p.text((4.6, 2), "$7y = 14$", at="n", color=ANS); fig("lines_stay", p)

# ---------------------------------------------------------------- tests
E = [(1, 2), (2, 1), (1, 3), (3, 2), (2, 4), (4, 3), (1, 4)]; assert mul(table(E, 4), table(E, 4))[0] == [1, 1, 1, 1]
fig("test_routes", roads("test_routes", {1: (0, 2.2), 2: (2.9, 2.2), 3: (0, 0), 4: (2.9, 0)}, E))
G = [[2, -1], [1, 1]]; sq = [(0, 0), (1, 0), (1, 1), (0, 1)]; im = [mv(G, q) for q in sq]; assert im == [(0, 0), (2, 1), (1, 2), (-1, 1)]
def shape(name, pts, names, fill, last):
    p = Plot(name, (-1.7, 2.8), (-0.7, 2.7), 40); p.axes(ticks=[-1, 1, 2], yticks=[1, 2]); p.region(pts, fill=fill)
    for u, v in zip(pts, pts[1:] + pts[:1]): p.seg(u, v, color=GIVEN)
    for q, n, w in zip(pts[1:], names, ("se", "ne", last)): p.dot(q, n, at=w)
    return p
fig("test_map", panels([shape("tm1", sq, ("$P$", "$Q$", "$R$"), FILL_BLUE, "ne"), shape("tm2", im, ("$P_1$", "$Q_1$", "$R_1$"), FILL_ORANGE, "nw")], captions=["before", "after"]))
t = 50; X = (2.6*math.cos(math.radians(62)), 2.6*math.sin(math.radians(62))); ct, st = math.cos(math.radians(t)), math.sin(math.radians(t)); Y = mv([[ct, st], [st, -ct]], X)
u = (math.cos(math.radians(t/2)), math.sin(math.radians(t/2))); assert abs((X[0] + Y[0])*u[1] - (X[1] + Y[1])*u[0]) < 1e-9 and abs((X[0] - Y[0])*u[0] + (X[1] - Y[1])*u[1]) < 1e-9
p = Plot("test_mirror", (-0.7, 4.2), (-1.0, 3.0), 54); p.axes(ticks=[], yticks=[], origin=None); p.seg((-0.6*u[0], -0.6*u[1]), (4.2*u[0], 4.2*u[1]), color=ANS, w=2.6); p.seg(X, Y, color=HELP, dash=DASH, w=1.6)
m = ((X[0] + Y[0])/2, (X[1] + Y[1])/2); p.perp(X, m, (3*u[0], 3*u[1])); p.dot(X, "$X$", at="n", color=GIVEN); p.dot(Y, "$S_tX$", at="se", color=ASK); p.angle((0, 0), (1, 0), u, r"$\frac{t}{2}$", expect=t/2, r=58); p.text((0, 0), "$O$", at="sw")
fig("test_mirror", p)
