"""Recompute the answers in class 11 Maths Ch 11, Introduction to Three-Dimensional Geometry (notes and tests).

    .venv/bin/python tools/verify/class11_math_11.py        (add --plant to prove that wrong answers are caught; --open lists the open equations)

Same two passes as class11_math_9.py, whose reader and planting are used here. (1) Every chain "a = b = ..." is evaluated with random numbers
for the letters; what doesn't hold for all letters is a condition, a plane or a naming (OPEN, read by hand). (2) Answer lines, worked examples
and test keys are compared with values computed here from the data: right angles from Pythagoras instead of the sum of products, feet and
nearest points by searching the line, sets of points by putting random points of the set back into the condition.
"""
import itertools, json, math, os, random, re, sys
from math import sqrt, pi, cos, sin, acos, degrees, radians, dist
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class11_math_9 as m
from class11_math_9 import base, ok, equal, BAD, ev, near, split, section, answer_line, number_steps, U
ROOT = base.ROOT
NOTES = open(os.path.join(ROOT, "content/class11/math/11.introduction-to-three-dimensional-geometry.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/11.introduction-to-three-dimensional-geometry.json"), encoding="utf-8"))["tests"]
for mod in (m, base): mod.NOTES, mod.TESTS = NOTES, TESTS
O = (0., 0., 0.); X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)


# ------------------------------------------------------------------ space
def sub(P, Q): return tuple(a - b for a, b in zip(P, Q))
def go(P, v, t=1): return tuple(a + t*b for a, b in zip(P, v))
def mean(*P): return tuple(sum(c)/len(P) for c in zip(*P))
def corner(A, V, B): a, b, c = dist(V, A), dist(V, B), dist(A, B); return degrees(acos(max(-1, min(1, (a*a + b*b - c*c)/(2*a*b)))))     # cosine rule
def lines(u, v): t = corner(u, O, v); return min(t, 180 - t)
def low(f, a=-60., b=60.):
    """The t with the least f(t), f with one valley (golden section)."""
    g = (sqrt(5) - 1)/2
    for _ in range(140):
        c, d = b - g*(b - a), a + g*(b - a)
        if f(c) < f(d): b = d
        else: a = c
    return (a + b)/2
def foot(P, A, B): v = sub(B, A); h = 1e-3; f = lambda t: dist(P, go(A, v, t))**2; t = (f(-1) - f(1))/(2*(f(1) + f(-1) - 2*f(0))); ok(f(t) <= min(f(t + h), f(t - h)), "foot"); return go(A, v, t)
def roots(f, a=-60.3, b=60.1): return base.zeros(f, a, b, 40011)
def cut(A, B, i): t = roots(lambda t: go(A, sub(B, A), t)[i], -.5, 1.5)[0]; return go(A, sub(B, A), t), t/(1 - t)
def octant(P): x, y, z = P; ok(all(P), "octant"); return ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"][int(degrees(math.atan2(y, x)) % 360 // 90) + 4*(z < 0)]
def flat(A, B, C, D): a, b, c = sub(B, A), sub(C, A), sub(D, A); return abs(a[0]*(b[1]*c[2] - b[2]*c[1]) - a[1]*(b[0]*c[2] - b[2]*c[0]) + a[2]*(b[0]*c[1] - b[1]*c[0])) < 1e-9
def fourth(A, B, C):
    D = go(A, sub(C, B)); ok(equal(dist(A, B), dist(C, D)) and equal(dist(B, C), dist(A, D)) and flat(A, B, C, D) and near(mean(A, C), mean(B, D)), "parallelogram"); return D
def corners(D, E, F): P = [go(go(D, E), F, -1), go(go(D, F), E, -1), go(go(E, F), D, -1)]; ok(sorted(tuple(round(c, 9) + 0 for c in mean(a, b)) for a, b in itertools.combinations(P, 2)) == sorted(tuple(map(float, q)) for q in (D, E, F)), "midpoints"); return P
def on_line(*P): return all(equal(sum(sorted((dist(a, b), dist(b, c), dist(a, c)))[:2]), max(dist(a, b), dist(b, c), dist(a, c))) for a, b, c in itertools.combinations(P, 3))


# ------------------------------------------------------------------ reading the printed answers
def equation(s): a, b = s.split("=")[-2:]; return lambda P, **k: ev(a, dict(k, x=P[0], y=P[1], z=P[2]))[0] - ev(b, dict(k, x=P[0], y=P[1], z=P[2]))[0]
def item(s):
    s = s.strip().replace("°", ""); core = s.split("=")[-1].strip().replace(r"\left", "").replace(r"\right", "")
    if core.startswith("(") and core.endswith(")"):
        depth, cuts = 0, [0]
        for i, c in enumerate(core):
            depth += (c in "({") - (c in ")}")
            if c == "," and depth == 1: cuts.append(i)
        if len(cuts) == 3: return tuple(ev(core[a + 1:b])[0] for a, b in zip(cuts, cuts[1:] + [len(core) - 1]))
    return ev(core)[0]
def fits(g, w): return near(g, w) if isinstance(g, tuple) and isinstance(w, tuple) else not isinstance(g, tuple) and not isinstance(w, tuple) and equal(g, w, 1e-6)
def compare(text, want, what):
    """want: text as it stands, a list of numbers and points in the printed order, or ("set", f, g): the page's equation must be 0 exactly where f is 0 (f has the sign of the equation, up to one factor)."""
    if isinstance(want, str): ok(text.strip() == want, f"{what}: {text}"); return
    if isinstance(want, tuple):
        e = equation(re.search(r"\$([^$]+)\$", text)[1]); extra = want[2] if len(want) > 2 else (lambda: {}); r = None
        for _ in range(40):
            P = tuple(U(-6, 6) for _ in range(3)); k = extra(); a, b = e(P, **k), want[1](P, **k); r = r or a/b; ok(equal(a, r*b, 1e-6) and abs(r) > 1e-6, f"{what}: {text}")
        return
    got = [item(s) for s in re.findall(r"\$([^$]+)\$", text)]; ok(len(got) == len(want), f"{what}: {len(got)} answers printed, {len(want)} recomputed: {text}")
    for g, w in zip(got, want): ok(fits(g, w), f"{what}: page {g}, recomputed {w}")


def blocks(): return {h: split(section("### Check yourself", n)) for n, h in enumerate(["11.1", "11.2", "11.3", "11.4", "11.5", "J"])} | {k: split(section(f"### {k}. ")) for k in "ABCD"}
def two(x): return sorted(x)
def rightat(A, V, B): return equal(corner(A, V, B), 90, 1e-6)
def wants():
    W = {}; r = lambda f, a=-60.3, b=60.1: roots(f, a, b); a3 = (X, Y, Z); eq = lambda A, B: ("set", lambda P: dist(P, A)**2 - dist(P, B)**2)
    P = (-4, 3, 12); W["11.1"] = {1: ", ".join(map(octant, ((5, 1, -2), (-1, -6, 3), (-2, 7, -7), (3, -3, 3)))),
        2: [dist(P, (-4, 3, 0)), dist(P, (0, 3, 12)), dist(P, (-4, 0, 12)), *(dist(P, foot(P, O, v)) for v in a3)], 3: " or ".join(sorted({octant(q) for q in itertools.product((1, -1), repeat=3) if q[0]*q[1] > 0 > q[2]})),
        4: [(3, 0, 0), (0, -2, 0), (0, 0, 4), (3, -2, 0), (3, 0, 4), (0, -2, 4)]}
    W["11.2"] = {1: "$y = -5$", 2: "$x = 1$ and $y = 4$", 3: "all points of the three coordinate planes together", 4: "the planes $z = 3$ and $z = -3$"}
    T = [(1, 2, 3), (2, 3, 1), (3, 1, 2)]; ok(len({round(dist(a, b), 9) for a, b in itertools.combinations(T, 2)}) == 1, "11.3 Q2"); Q = [(1, 0, 0), (2, 2, 1), (4, 1, 3), (3, -1, 2)]; ok(near(fourth(*Q[:3]), Q[3]) and dist(Q[0], Q[2]) != dist(Q[1], Q[3]), "11.3 Q5")
    W["11.3"] = {1: [dist((-1, 4, 2), (3, -4, 3))], 2: "an equilateral triangle with side $\\sqrt{6}$", 3: two(r(lambda k: dist((k, 1, -2), (3, -1, 4)) - 7)), 4: [(0, 0, r(lambda z: dist((0, 0, z), (2, -3, 1)) - dist((0, 0, z), (4, 1, -1)))[0])], 5: "a parallelogram, but not a rectangle"}
    ok(equal(dist(*T[:2]), sqrt(6)), "11.3 Q2")
    A, B = (1, -2, 6), (7, 4, -3); c, q = cut((2, 1, -3), (5, -2, 6), 2); ok(near(c, (3, 0, 0)) and equal(q, .5), "11.4 Q3"); ok(on_line((3, 1, 0), (5, 4, 2), (9, 10, 6)), "11.4 Q4"); ok(near(mean((3, 0, 0), (0, -6, 0), (0, 0, 9)), (1, -2, 3)), "11.4 Q5")
    W["11.4"] = {1: [go(A, sub(B, A), 1/3), go(A, sub(B, A), 2/3)], 2: corners((1, 0, 2), (3, 1, -1), (2, 4, 0)), 3: "$1 : 2$, at $(3, 0, 0)$", 4: [10, 0], 5: [3, -6, 9]}
    M = mean((4, 1, -2), (0, 3, 2)); W["11.5"] = {1: eq((3, -1, 2), (1, 3, -2)), 2: ("set", lambda P: dist(P, (2, -3, 6))**2 - dist(O, (2, -3, 6))**2), 3: ("set", lambda P: dist(P, M)**2 - dist(M, (0, 3, 2))**2), 4: ("set", lambda P: dist(P, (1, 1, 0))**2 - dist(P, (3, 0, 2))**2 - 12), 5: [(0, 0, 3), sqrt(25 - 9)]}
    A, B = (3, -1, 2), (1, 1, 3); d = [(1 if v else 0) for v in (1,)]; l = [cos(radians(corner(B, A, go(A, v)))) for v in a3]; P5, F5 = (5, 1, 7), foot((5, 1, 7), (1, 1, 0), (2, 3, 2)); C, P8 = (1, -1, 2), (3, 2, 8)
    def sums(): u = tuple(U(-3, 3) for _ in a3); a = [radians(corner(u, O, v)) for v in a3]; return [sum(sin(x)**2 for x in a), sum(cos(2*x) for x in a)]
    ok(all(near(sums(), (2, -1)) for _ in range(20)), "J6"); near8 = go(C, sub(P8, C), 4/dist(C, P8)); ok(equal(dist(near8, C), 4) and all(dist(P8, near8) <= dist(P8, go(C, v, 4/dist(O, v))) + 1e-9 for v in (tuple(random.gauss(0, 1) for _ in a3) for _ in range(300))), "J8")
    k4 = r(lambda k: dist((k, 2, -3), (4, k, 6))**2 - dist(O, (k, 2, -3))**2 - dist(O, (4, k, 6))**2)[0]; ok(all(max(corner((k, 2, -3), O, (4, k, 6)), 0) < 179.9 and corner((k, 2, -3), O, (4, k, 6)) > .1 for k in (i/50 for i in range(-500, 500))), "J4")
    plane = min((dist(O, (9 - 2*y - 2*z, y, z)), (9 - 2*y - 2*z, y, z)) for y in (i/20 for i in range(-100, 101)) for z in (i/20 for i in range(-100, 101))); w = 1/sqrt(3)
    W["J"] = {1: l, 2: [degrees(acos(s*sqrt(1 - cos(radians(135))**2 - .25))) for s in (1, -1)], 3: [corner((3, 1, 1), (2, 0, 1), (2, 1, 0))], 4: f"perpendicular for $k = {k4:.0f}$, never parallel", 5: [F5, go(F5, sub(F5, P5))], 6: [2, -1], 7: [dist((2, 3, -5), (2, 3, 5))], 8: [near8, dist(near8, P8)], 9: [plane[0]**2, plane[1]],
              10: [min(low_box(2, 3, 6))], 11: [go((4, 4, 8), go(go((1, 2, 3), (3, 0, 1)), (-2, 4, 5)), -1)], 12: [go((2, 0, 1), (w, w, w), s*6*sqrt(3)) for s in (1, -1)]}
    W["A"] = {1: "both are $0$", 2: "it is $0$", 3: ", ".join(map(octant, ((1, 2, 3), (4, -2, 3), (4, -2, -5), (4, 2, -5), (-4, 2, -5), (-4, 2, 5), (-3, -1, 6), (-2, -4, -7)))), 4: "(i) XY-plane; (ii) $(x, y, 0)$; (iii) $8$"}
    ell = lambda P: 9*P[0]**2 + 25*P[1]**2 + 25*P[2]**2 - 225
    for _ in range(60):
        u = tuple(random.gauss(0, 1) for _ in a3); t = roots(lambda t: dist(go(O, u, t), (4, 0, 0)) + dist(go(O, u, t), (-4, 0, 0)) - 10, 0, 30/dist(O, u)); ok(len(t) == 1 and abs(ell(go(O, u, t[0]))) < 1e-5, "B5")
    a, b, c = (0, 7, -10), (1, 6, -6), (4, 9, -6); ok(equal(dist(a, b), dist(b, c)) and not on_line(a, b, c), "B3 i"); ok(rightat((0, 7, 10), (-1, 6, 6), (-4, 9, 6)), "B3 ii"); ok(near(fourth((-1, 2, 1), (1, -2, 5), (4, -7, 8)), (2, -3, 4)) and not on_line((-1, 2, 1), (1, -2, 5), (4, -7, 8)), "B3 iii"); ok(on_line((-2, 3, 5), (1, 2, 3), (7, 0, -1)), "B2")
    W["B"] = {1: [dist(p, q) for p, q in (((2, 3, 5), (4, 3, 1)), ((-3, 7, 2), (2, 4, -1)), ((-1, 3, -4), (1, -3, 4)), ((2, -1, 3), (-2, 1, 3)))], 2: "shown; $Q$ is between $P$ and $R$", 3: "shown", 4: eq((1, 2, 3), (3, 2, -1)), 5: ("set", ell)}
    A, B, C = (0, 0, 6), (0, 4, 0), (6, 0, 0); k = lambda: {"k": U(1, 30)}
    W["C"] = {1: [fourth((3, -1, 2), (1, 2, -4), (-1, 1, 2))], 2: [dist(A, mean(B, C)), dist(B, mean(C, A)), dist(C, mean(A, B))], 3: [r(lambda a: 2*a - 4 + 8)[0], r(lambda b: 2 + 3*b + 14)[0], r(lambda c: 6 - 10 + 2*c)[0]], 4: ("set", lambda P, k: dist(P, (3, 4, 5))**2 + dist(P, (-1, 3, -7))**2 - k*k, k)}
    A, B, C = (2, 2, -3), (5, 6, 9), (2, 7, 9); D = go(B, sub(C, B), low(lambda t: abs(corner(B, A, go(B, sub(C, B), t)) - corner(go(B, sub(C, B), t), A, C)), 0, 1)); P = (3, 4, 5)
    ok(on_line((1, -1, 3), (2, -4, 5), (5, -13, 11)) and on_line((2, 3, 4), (-1, 2, -3), (-4, 1, -10)) and on_line((0, -1, -7), (2, 1, -9), (6, 5, -13)), "D3, 10, 12"); ok(rightat((0, 4, 1), (2, 3, -1), (4, 5, 0)) and dist((0, 4, 1), (2, 3, -1)) == dist((2, 3, -1), (4, 5, 0)) == 3, "D5")
    ok(equal(dist((2, 3, 4), (-4, 1, -10)), 2*dist((-4, 1, -10), (-1, 2, -3))) and equal(3*dist((2, 1, -9), (0, -1, -7)), dist((0, -1, -7), (6, 5, -13))), "D10, D12"); ok(all(equal(dist(O, (x, y, sqrt(1 - x*x - y*y))), 1) for x, y in ((.3, .4), (-.6, .7), (0, 0))), "D2")
    c21 = fourth((1, 2, 3), (-1, -2, -1), (2, 3, 2)); ok(near(c21, (4, 7, 6)) and dist((1, 2, 3), (2, 3, 2)) != dist((-1, -2, -1), c21), "D21"); M3 = [(1, 5, -1), (0, 4, -2), (2, 3, 4)]
    W["D"] = {1: sorted(r(lambda a: dist((a, 0, 1), (0, 1, 2)) - sqrt(27)), reverse=True), 2: "shown", 3: "shown", 4: [fourth((6, -2, 4), (2, 4, -8), (-2, 2, 4))], 5: "right angle at $B$, and isosceles with $AB = BC = 3$", 6: [mean(*corners((1, 2, -3), (3, 0, 1), (-1, 1, -4)))], 7: corners((5, 7, 11), (0, 8, 5), (2, 3, -1)),
              8: [go((2, 1, -3), (3, -9, 6), t) for t in (1/3, 2/3)], 9: [D], 10: "$2 : 1$ externally", 11: corners(*M3) + [mean(*M3)], 12: "$1 : 3$ externally", 13: [(0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0), (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2)], 14: [dist((5, 8, 10), (3, 6, 8))], 15: [dist(O, (10, 13, 8))], 16: sorted(r(lambda a: dist((a, 2, 1), (1, -1, 1)) - 5), reverse=True),
              17: [go(O, go((2, 4, 6), (0, -2, -5)), -1)], 18: [-2, -8, 2], 19: [dist(P, (0, 4, 5)), dist(P, foot(P, O, Y)), dist(P, O)], 20: "(i) the $y$-axis; (ii) a line parallel to the $x$-axis; (iii) a plane parallel to the XY-plane; (iv) a line parallel to the $z$-axis", 21: "$D = (4, 7, 6)$; not a rectangle"}
    ok(near(mean((-2, 1, 3), (-2, -8, -5), (4, 7, 2)), O), "D18"); return W
def low_box(a, b, c):
    """Shortest way over one edge of the box, by searching the crossing point on the edge."""
    out = []
    for p, q, e in ((a, b, c), (a, c, b), (b, c, a)): t = low(lambda t: math.hypot(p, t) + math.hypot(q, e - t), 0, e); out.append(math.hypot(p, t) + math.hypot(q, e - t))
    return out
def answers():
    B, W = blocks(), wants(); ok([len(B[h]) for h in B] == [4, 4, 5, 5, 5, 12, 4, 5, 4, 21], str([len(B[h]) for h in B]))
    for h in B:
        ok(set(W[h]) == set(B[h]), f"{h}: {set(W[h]) ^ set(B[h])}")
        for q in W[h]: compare(answer_line(B[h][q]), W[h][q], f"{h} Q{q}")


def facts():
    """Examples, worked examples and statements of the text, from their own data."""
    def say(s): ok(s in NOTES, f"missing on the page: {s}")
    ok(near(foot((2, 5, 3), O, X), (2, 0, 0)) and equal(dist((2, 5, 3), (2, 0, 0)), sqrt(34)) and octant((-2, 3, 1)) == "II" and octant((2, -1, -4)) == "VIII", "Ex 1, 2"); ok(dist((1, -2, 3), (3, 1, 9)) == 7, "Ex 4")
    for t in ((1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (3, 4, 12, 13)): ok(dist(O, t[:3]) == t[3], "tip"); say(f"$({t[0]}, {t[1]}, {t[2]}) \\to {t[3]}$")
    ok(on_line((1, 2, -1), (3, 3, 1), (9, 6, 7)), "Ex 5"); A, B, D, C = (2, 1, 3), (4, 2, 5), (3, 3, 1), (5, 4, 3); ok(rightat(B, A, D) and dist(A, B) == dist(A, D) == 3 and near(fourth(A, B, C), D) and equal(dist(A, C), dist(B, D)), "Ex 6, 7")
    T = [(0, 0, 0), (2, 2, 0), (2, 0, 2), (0, 2, 2)]; ok(all(equal(dist(a, b), 2*sqrt(2)) for a, b in itertools.combinations(T, 2)) and not flat(*T), "tetrahedron")
    ok(equal(dist((0, -2, 0), (3, 2, 1)), dist((0, -2, 0), (1, -2, 5))), "Ex 8"); P, Q = (2, -1, 4), (7, 4, -6); R, S = (4, 1, 0), (-8, -11, 24); ok(on_line(P, Q, R, S) and all(equal(3*dist(P, x), 2*dist(x, Q)) for x in (R, S)), "Ex 9")
    c, q = cut((-4, 6, 1), (2, 3, -5), 0); ok(near(c, (0, 4, -3)) and equal(q, 2), "Ex 10"); ok(near(mean((4, 0, 5), (-1, 6, 2), (3, -3, 2)), (2, 1, 3)) and near(fourth((2, 1, -1), (5, 3, 0), (4, -2, 6)), (1, -4, 5)), "Ex 11")
    def same(f, g):
        r = None
        for _ in range(30): P = tuple(U(-5, 5) for _ in X); r = r or f(P)/g(P); ok(equal(f(P), r*g(P)), "set")
    page = lambda s: (say(s), equation(s))[1]
    same(page("x - 2y + z + 3 = 0"), lambda P: dist(P, (2, 0, 1))**2 - dist(P, (0, 4, -1))**2); same(page("x^2 + y^2 + z^2 - 4x + 6y - 2z + 5 = 0"), lambda P: dist(P, (2, -3, 1))**2 - 9); same(page("x^2 + y^2 + z^2 - 4x - 2z = 11"), lambda P: dist(P, (1, 2, 3))**2 + dist(P, (3, -2, -1))**2 - 50); same(page("(x - 2)^2 + y^2 + (z - 1)^2 = 16"), lambda P: dist(P, (1, 2, 3))**2 + dist(P, (3, -2, -1))**2 - 50)
    ok(equal(dist((2, -1, 3), (5, 3, 15)), 13) and equal(corner((2, 1, 2), (1, 1, 1), (0, 2, 1)), 120) and rightat((1, 2, -1), O, (1, -1, -1)) and rightat((3, 1, 2), O, (1, -1, -1)), "Ex 15-18"); F = foot((5, 0, 3), (1, 0, -2), (3, 1, 0)); ok(near(F, (5, 2, 2)) and equal(dist(F, (5, 0, 3)), sqrt(5)) and near(go(F, sub(F, (5, 0, 3))), (5, 4, 1)), "Ex 19")
    ok(equal(lines((1, 1, 1), (-1, 1, 1)), degrees(acos(1/3))) and equal(degrees(acos(1/3)), 70.5, .001) and equal(sorted(low_box(3, 4, 5))[0], sqrt(74)) and near(sorted(low_box(3, 4, 5)), (sqrt(74), sqrt(80), sqrt(90))), "Ex 20, box"); ok(equal(dist((4, 3, 10), (2, -3, 1)), 11), "Ex 21")
    ok(max(2*u[0] + 3*u[1] + 6*u[2] for u in (tuple(c/dist(O, v) for c in v) for v in (tuple(random.gauss(0, 1) for _ in X) for _ in range(3000)))) <= 7 and equal(2*2/7 + 3*3/7 + 6*6/7, 7), "Ex 22")
    # worked examples
    A, B = (2, 1, 1), (1, -4, 2); z = [t for f in ((A, None, B), (None, A, B), (A, B, None)) for t in roots(lambda p: (lambda V: dist(V[0], V[1])**2 + dist(V[1], V[2])**2 - dist(V[0], V[2])**2)([x or (0, 0, p) for x in f]))]; ok(near(sorted(z), (-6, 0, 3, 21)), f"WE1 {z}"); say("$(0, 0, 0)$, $(0, 0, 3)$, $(0, 0, -6)$ and $(0, 0, 21)$")
    P = (4, 1, 2); sh = lambda Q, i: dist([c for j, c in enumerate(P) if j != i], [c for j, c in enumerate(Q) if j != i])**2; q = [Q for Q in itertools.product(range(1, 12), repeat=3) if (round(sh(Q, 2)), round(sh(Q, 0)), round(sh(Q, 1))) == (13, 20, 25)]; ok(sorted(q) == [(1, 3, 6), (7, 3, 6)] and all(equal(dist(P, Q), sqrt(29)) for Q in q), f"WE2 {q}"); say("$Q$ is $(7, 3, 6)$ or $(1, 3, 6)$")
    A, B, D = (1, 1, -2), (3, 2, 0), (0, 5, 6); C = fourth(D, A, B); F = foot(D, A, B); ok(near(C, (2, 6, 8)) and near(F, (5, 3, 2)) and equal(dist(A, B)*dist(D, F), 9*sqrt(5)), "WE3"); say("$C = B + D - A = (2, 6, 8)$"); say("(5, 3, 2)$. It is on"); say(r"\frac{\sqrt{5}}{3} = 9\sqrt{5}$.")
    A, B, C = (1, 0, 2), (4, 6, -4), (0, -2, 4); same(page("x^2 + (y + 2)^2 + (z - 4)^2 = 36"), lambda P: dist(P, B)**2 - 4*dist(P, A)**2); same(page("x^2 + y^2 + z^2 + 4y - 8z = 16"), lambda P: dist(P, B)**2 - 4*dist(P, A)**2); ok(on_line(A, B, C) and dist(A, B) == 9, "WE4"); FF = (8/5, 6/5, 4/5); say(r"\left(\frac{8}{5}, \frac{6}{5}, \frac{4}{5}\right)$"); u = tuple(c/9 for c in sub(B, A)); n1 = (2/sqrt(5), -1/sqrt(5), 0); n2 = (u[1]*n1[2] - u[2]*n1[1], u[2]*n1[0] - u[0]*n1[2], u[0]*n1[1] - u[1]*n1[0])
    for t in (.3, 1.7, 4):
        ring = lambda c, r: go(go(c, n1, r*cos(t)), n2, r*sin(t)); ok(all(equal(dist(p, B), 2*dist(p, A)) for p in (ring(A, 3*sqrt(3)), ring(FF, 18/5))) and rightat(ring(A, 3*sqrt(3)), A, B) and rightat(A, ring(FF, 18/5), B), "WE4 circles")
    hit = {"A": set(), "B": set(), "P": set()}
    for t in [i*pi/20000 for i in range(1, 20000)]:
        p = go(go(C, u, 6*cos(t)), n1, 6*sin(t)); a, b = dist(p, A)**2, dist(p, B)**2
        for w, v in (("A", a + 81 - b), ("B", b + 81 - a), ("P", a + b - 81)): hit[w].add(v > 0)
    ok(len(hit["A"]) == 2 and len(hit["B"]) == 1 and len(hit["P"]) == 2, "WE4 corners")
    c1, c2 = (1, 2, 5), (4, 6, 7); R = (9/4, 11/3, 0); f = lambda x, y: dist(c1, (x, y, 0)) + dist((x, y, 0), c2) - 5; ok(equal(f(*R[:2]), 8) and all(f(R[0] + i/50, R[1] + j/50) >= 8 - 1e-9 for i in range(-50, 51) for j in range(-50, 51)) and equal(dist(c1, R), 65/12) and equal(dist((4, 6, -7), R), 91/12), "WE5"); say(r"\left(\frac{9}{4}, \frac{11}{3}, 0\right)")
    def count(th): c = cos(radians(th)); q = 1 - 2*c*c; return 0 if q < -1e-12 else len({max(v, tuple(-x for x in v)) for a in (1, -1) for b in (1, -1) for s in (1, -1) for v in [tuple(round(x, 9) + 0. for x in (a*c, b*c, s*sqrt(max(q, 0))))]})
    ok([count(t) for t in (10, 44, 45, 46, 60, 89, 90)] == [0, 0, 2, 4, 4, 4, 1] and equal(degrees(acos(1/sqrt(3))), 54.7, .001), "WE6")


def tests(Q):
    q = lambda L, n: Q[L - 1]["q"][n - 1]
    def key(L, n, v): ok(equal(q(L, n)["n"], v, 1e-7), f"T{L} Q{n}: {v}")
    def choose(L, n, right): o = q(L, n)["o"]; j = q(L, n).get("m", 1); got = [bool(right(t)) for t in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{L} Q{n}: {got}")
    val = lambda t: item(re.search(r"\$([^$]+)\$", t)[1]); pt = lambda P: (lambda t: fits(val(t), P)); txt = lambda s: (lambda t: t == s)
    choose(1, 1, lambda t: val(t) == dist((-3, 4, -2), (-3, 4, 0))); choose(1, 2, txt(octant((-5, 2, -1)))); key(1, 3, dist((1, -1, 2), (5, 6, 6))); choose(1, 4, txt("the $z$-axis")); choose(1, 5, pt((4, 0, 6))); choose(1, 6, pt(mean((3, -4, 1), (7, 2, -5)))); choose(1, 7, pt(mean((1, 0, 4), (2, 5, -1), (3, -2, 3)))); P = (7, -5, 12); key(1, 8, dist(P, foot(P, O, X))); choose(1, 9, pt((4, 0, 3)))
    def sph(t): e = equation(t.strip("$")); return all(abs(e(go((1, -2, 0), v, 3/dist(O, v)))) < 1e-6 for v in ((1, 2, 3), (-1, .3, 2), (0, 0, 1)))
    choose(1, 10, sph)
    c, k = cut((2, -3, 5), (8, 6, -1), 1); choose(2, 1, lambda t: (lambda z: equal(int(z[1])/int(z[2]), k) and near(tuple(map(int, z.groups()[2:])), c))(re.match(r"\$(\d) : (\d)\$, at \$\((.+), (.+), (.+)\)\$", t))); key(2, 2, next(k for k in range(-20, 30) if on_line((1, 2, 3), (3, 5, k), (7, 11, 15))))
    choose(2, 3, lambda t: equal(dist(val(t), (1, 3, 2)), dist(val(t), (5, 1, 2)))); choose(2, 4, pt(fourth((2, 0, 1), (3, 4, -2), (-1, 5, 6)))); A, B = (4, 1, -2), (2, 7, 1); choose(2, 5, lambda t: near([ev(x)[0] for x in t.strip("$").split(", ")], [cos(radians(corner(B, A, go(A, v)))) for v in (X, Y, Z)]))
    key(2, 6, next(g for g in range(0, 91) if equal(cos(radians(g))**2 + .5 + .25, 1))); T = [(4, 1, 1), (2, 3, 1), (2, 1, 3)]; ok(len({dist(a, b) for a, b in itertools.combinations(T, 2)}) == 1, "T2 Q7"); choose(2, 7, txt("equilateral")); key(2, 8, lines((2, -1, 1), (1, 1, 2)))
    choose(2, 9, lambda t: t.startswith("a circle with radius $2$ around")); choose(2, 10, lambda t: "It is a line" not in t)
    P = (3, 0, 3); key(3, 1, dist(P, foot(P, O, (2, 2, 1)))); turn = [t for t in range(-60, 61) if equal(corner((t, 2, 4), (2, 1, 3), (3, 1, 2)), 120, 1e-6)]; ok(len(roots(lambda t: corner((t, 2, 4), (2, 1, 3), (3, 1, 2)) - 120)) == 1 and equal(corner((6, 2, 4), (2, 1, 3), (3, 1, 2)), 60), "T3 Q2"); choose(3, 2, lambda t: [int(x) for x in re.findall(r"= (\d)", t)] == turn)
    choose(3, 3, lambda t: rightat(val(t), O, (2, 1, -1)) and rightat(val(t), O, (1, -1, 3)))
    e = lambda P: P[0]**2 + P[1]**2 + P[2]**2 - 4*P[0] - 8*P[1] + 8*P[2] + 32; far = [t for t in roots(lambda t: e(go(O, (2, 4, -4), t/6)), 0, 20)]; key(3, 4, max(far)); A, B = (1, 0, 3), (3, 4, -1); key(3, 5, min(dist(go(A, sub(B, A), t/1000), A)**2 + dist(go(A, sub(B, A), t/1000), B)**2 for t in range(-500, 1500)))
    A, B, C = O, (1, 2, 2), (2, -2, 1); D, E = (3, 0, 3), (5/2, 1/2, 1/2); same3 = lambda p: equal(dist(p, A), dist(p, B)) and equal(dist(p, A), dist(p, C))
    s3 = {"square": near(fourth(C, A, B), D) and rightat(B, A, C) and dist(A, B) == dist(A, C), "nearest": near(foot(A, B, C), (3/2, 0, 3/2)), "The point $": same3(E), "Exactly one": not (same3(E) and same3((3/2, 0, 3/2)))}; choose(3, 6, lambda t: next(v for k, v in s3.items() if k in t)); key(3, 7, min(low_box(2, 4, 8)))
    def refl(t): return {"reflection in the origin": lambda x, y, z: (-x, -y, -z), "reflection in the $x$-axis": lambda x, y, z: (x, -y, -z), "reflection in the YZ-plane": lambda x, y, z: (-x, y, z), "reflection in the $y$-axis": lambda x, y, z: (-x, y, -z)}[t](2, -3, 4)
    choose(3, 8, lambda t: refl(t) == (-2, 3, -4)); A, B, C = (1, 1, 1), (3, 2, 3), (5, -1, 5); choose(3, 9, lambda t: on_line(B, val(t), C) and equal(corner(B, A, val(t)), corner(val(t), A, C), 1e-6)); R = range(-5, 6); key(3, 10, sum(equal(dist(p, foot(p, O, X)), 5) and equal(dist(p, foot(p, O, Y)), 5) for p in itertools.product(R, repeat=3)))
    B, D = (3, 0, 0), (-3, 0, 0); ring = [(0, 4*cos(t), 4*sin(t)) for t in (i*pi/36000 for i in range(1, 36001))]; ok(all(equal(dist(p, x), 5) for p in ring[::997] for x in (B, D)), "T4 Q1"); s = [dist((0, 4, 0), p) for p in ring]; key(4, 1, sum(min(s) - 1e-9 < w < max(s) + 1e-9 for w in range(1, 20)))
    key(4, 2, sum(equal(dist(O, p)**2, 14) and equal(dist(p, (4, 3, 1)), dist(p, (0, -1, 5))) for p in itertools.product(R, repeat=3))); L = (2, 4, 6)
    def shadow(P): t = roots(lambda t: go(L, sub(P, L), t)[2], 0, 60)[0]; return go(L, sub(P, L), t)
    choose(4, 3, pt(shadow((4, 3, 2))))
    def curve(t): z = re.findall(r"\$([^$]+)\$", t); c, r = item(z[0]), item(z[1]); return all(equal(dist(shadow(go(c, (r*cos(a), r*sin(a), 0))), L), 10, 1e-6) for a in (.1, 2, 4.4))
    choose(4, 4, curve); a, b = (3, 4, 2), (2, 6, 4); s = [shadow(x) for x in (a, mean(a, b), b)]; choose(4, 5, lambda t: (lambda z: equal(int(z[0])*dist(s[1], s[2]), int(z[1])*dist(s[0], s[1]), 1e-6))(re.findall(r"\d", t)))
    c = [cos(radians(d)) for d in (30, 45, 60, 90, 120, 135, 150)]; dirs = {tuple(round(x, 9) + 0. for x in v) for v in itertools.product(c, repeat=3) if equal(sum(x*x for x in v), 1)}; key(4, 6, len({max(v, tuple(-x + 0. for x in v)) for v in dirs}))
    key(4, 7, max(3*4*cos(t) + 4*4*sin(t) + 15 for t in [math.atan2(4, 3)] + [i*pi/500 for i in range(1000)]))
    def every(f): return all(f(*(U(.3, 6) for _ in X)) for _ in range(400))
    def tri(a, b, c): return (a, 0, 0), (0, b, 0), (0, 0, c)
    def ar(P, Q, R): return dist(P, Q)*dist(R, foot(R, P, Q))/2
    st = {"acute": every(lambda a, b, c: (lambda A, B, C: max(corner(A, B, C), corner(B, C, A), corner(C, A, B)) < 90)(*tri(a, b, c))), "centroid": every(lambda a, b, c: equal(dist(O, mean(*tri(a, b, c))), sqrt(a*a + b*b + c*c)/3)), "square of the area": every(lambda a, b, c: equal(ar(*tri(a, b, c))**2, (a*a*b*b + b*b*c*c + c*c*a*a)/4, 1e-6)), "equilateral": every(lambda a, b, c: (lambda A, B, C: equal(dist(A, B), dist(B, C)))(*tri(a, a, c)))}
    choose(4, 8, lambda t: next(v for k, v in st.items() if k in t)); A, B = (9, 1, 5), (1, 5, -1)
    n = 0
    for v in (X, Y, Z):
        g = lambda t: dist(go(O, v, t), A)**2 + dist(go(O, v, t), B)**2 - dist(A, B)**2; t0 = low(g); n += 2 if g(t0) < -1e-6 else abs(g(t0)) <= 1e-6
    key(4, 9, n); A, B = (-4, 0, 0), (4, 0, 0); pa, pb = (lambda P: dist(P, A)), (lambda P: dist(P, B)); rnd = lambda: tuple(U(-9, 9) for _ in X)
    ok(all(equal(pa(p), 3*pb(p), 1e-6) for p in (go((5, 0, 0), v, 3/dist(O, v)) for v in (rnd() for _ in range(50)))) and all(equal(pa((x, 0, 0)) + pb((x, 0, 0)), 8) for x in (-4, -1, 3, 4)) and all(equal(pa((x, 0, 0)) - pb((x, 0, 0)), 8) for x in (4, 5, 50)) and pa(O)**2 + pb(O)**2 == 32, "T4 Q10")
    for _ in range(3000): p = rnd(); ok(pa(p) + pb(p) > 8 and pa(p) - pb(p) < 8 and pa(p)**2 + pb(p)**2 > 32, "T4 Q10")
    choose(4, 10, lambda t: t == "P–1, Q–3, R–2, S–4")


OPEN = 398           # planes, conditions and namings; read by hand
def all_checks():
    opened, n = base.page(); steps = sum(number_steps(c) for _, c in m.all_chains()); ok(steps >= 60, f"{steps} number steps")
    if "--open" in sys.argv: print("\n".join(f"{a} :: {b}" for a, b in opened))
    bad = [(a, b) for a, b in opened if b.startswith("NUMBERS")]; ok(not bad or "--open" in sys.argv, f"false number chains {bad}")
    answers(); facts(); tests(TESTS); ok(len(opened) == OPEN or "--open" in sys.argv, f"{len(opened)} open equations, expected {OPEN}: read them with --open"); return n
m.blocks, m.wants, m.compare, m.tests = blocks, wants, compare, tests          # the planting in class11_math_9 uses these


if __name__ == "__main__":
    random.seed(5); n = all_checks(); print(f"class11_math_11: {base.checks} checks passed ({n} equal pairs read from the page)")
    if "--plant" in sys.argv: m.plant()
