"""Recompute the answers in class 11 Maths Ch 9, Straight Lines (notes and tests).

    .venv/bin/python tools/verify/class11_math_9.py        (add --plant to prove that wrong answers are caught; --open lists the open equations)

Two independent passes. (1) Every chain "a = b = ..." in the notes, answers and test explanations is read from the page and evaluated with
random numbers for the letters. A chain that does not hold for all letters is the equation of a line, a condition to solve or a naming;
these are counted (OPEN) and were read by hand. (2) The "**Answer:**" lines, the results of the worked examples and the test keys are
compared with values computed here from the data of the question: lines are compared as curves (one a multiple of the other), and the
data are put back into the condition (distances, products of steps, areas by the determinant) instead of using the route on the page.
The LaTeX reader comes from class11_math_3.py.
"""
import itertools, json, math, os, random, re, sys
from fractions import Fraction as F
from math import sqrt, pi, hypot, sin, cos, tan, atan2, degrees, radians
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class11_math_3 as base
from class11_math_3 import ok, equal, BAD, Unknown, cut, split, answer_line
ROOT = base.ROOT
NOTES = open(os.path.join(ROOT, "content/class11/math/9.straight-lines.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/9.straight-lines.json"), encoding="utf-8"))["tests"]
base.NOTES, base.TESTS = NOTES, TESTS
GREEK = base.GREEK | {r"\lambda", r"\omega"}


class Reader(base.Reader):
    """Every letter is a random number; 30° is an angle; a prime makes a new letter."""
    def __init__(self, s, rnd): super().__init__(s.replace("°", r"^\circ").replace(r"\angle", "").replace(r"\lvert", "|").replace(r"\rvert", "|"), rnd)
    def atom(self):
        x = self.peek()
        if x and (re.fullmatch("[a-zA-Z]", x) or x in GREEK):
            self.next()
            if self.peek() == "'": self.next(); x += "'"
            if self.peek() == "_": self.next(); x += "_" + str(self.next())
            self.free = True
            if x not in self.rnd: self.rnd[x] = random.uniform(.2, 1.2) if random.random() < .5 else random.uniform(-4, 4)
            return self.rnd[x]
        return super().atom()
base.Reader = Reader
ev = base.ev


# ------------------------------------------------------------------ geometry from coordinates
def thru(P, Q): return (Q[1] - P[1], P[0] - Q[0], Q[0]*P[1] - P[0]*Q[1])           # (A, B, C): Ax + By + C = 0
def go(P, d): return thru(P, (P[0] + d[0], P[1] + d[1]))                            # through P in the direction d
def at(l, P): return l[0]*P[0] + l[1]*P[1] + l[2]
def dl(P, l): return abs(at(l, P))/hypot(l[0], l[1])
def meet(l, m): D = l[0]*m[1] - m[0]*l[1]; return ((l[1]*m[2] - m[1]*l[2])/D, (l[2]*m[0] - m[2]*l[0])/D)
def same(l, m): return max(map(abs, l[:2])) > 1e-9 and max(map(abs, m[:2])) > 1e-9 and all(abs(l[i]*m[j] - l[j]*m[i]) < 1e-7*(1 + max(map(abs, l))*max(map(abs, m))) for i, j in ((0, 1), (0, 2), (1, 2)))
def par(l, P): return (l[0], l[1], -l[0]*P[0] - l[1]*P[1])
def per(l, P): return (l[1], -l[0], l[0]*P[1] - l[1]*P[0])
def image(P, l): F_ = meet(l, per(l, P)); return (2*F_[0] - P[0], 2*F_[1] - P[1])
def mid(P, Q): return ((P[0] + Q[0])/2, (P[1] + Q[1])/2)
def area(*P): return abs(sum(P[i][0]*P[(i+1) % len(P)][1] - P[(i+1) % len(P)][0]*P[i][1] for i in range(len(P))))/2
def ang(l, m):
    t = abs(degrees(atan2(l[0]*m[1] - m[0]*l[1], l[0]*m[0] + l[1]*m[1]))); return min(t, 180 - t)
def near(P, Q, tol=1e-6): return len(P) == len(Q) and all(abs(a - b) < tol*max(1, abs(a)) for a, b in zip(P, Q))
def circum(A, B, C): return meet(per(thru(A, B), mid(A, B)), per(thru(B, C), mid(B, C)))
def ortho(A, B, C): return meet(per(thru(B, C), A), per(thru(A, C), B))
def incl(l): return degrees(atan2(-l[0], l[1])) % 180                               # inclination
def roots(f, a, b, n=20011): return base.zeros(f, a, b, n)
def turned(P, deg): return go(P, (cos(radians(deg)), sin(radians(deg))))


# ------------------------------------------------------------------ reading the printed answers
def line(s, **k):
    """'ax + by = c' -> (A, B, C), checked to be of the first degree."""
    a, b = s.split("=")[-2:]; f = lambda x, y: ev(a, dict(k, x=x, y=y))[0] - ev(b, dict(k, x=x, y=y))[0]
    C = f(0., 0.); A, B = f(1., 0.) - C, f(0., 1.) - C; ok(equal(f(2.3, -1.7), 2.3*A - 1.7*B + C), f"not a line: {s}"); return ("line", (A, B, C))
def item(s, **k):
    s = s.strip().replace("°", ""); core = s.split("=")[-1].strip().replace(r"\left", "").replace(r"\right", "")
    if re.search("[xyXY]", re.sub(r"\\[a-zA-Z]+", "", s)) and "=" in s: return line(s.replace("X", "x").replace("Y", "y"), **k)
    if core.startswith("(") and core.endswith(")"):
        depth = 0
        for i, c in enumerate(core):
            depth += (c in "({") - (c in ")}")
            if c == "," and depth == 1: return ("point", (ev(core[1:i], dict(k))[0], ev(core[i+1:-1], dict(k))[0]))
    if r"\pm" in core: return ("two", tuple(ev(core.replace(r"\pm", q), dict(k))[0] for q in "+-"))
    return ("number", ev(core, dict(k))[0])
def items(text, **k): return [item(s, **k) for s in re.findall(r"\$([^$]+)\$", text) if s not in ("x", "y")]
def fits(got, want):
    kind, v = got
    if kind == "line": return isinstance(want, tuple) and len(want) == 3 and same(v, want)
    if kind in ("point", "two"): return isinstance(want, tuple) and len(want) == 2 and near(v, want)
    return isinstance(want, (int, float)) and equal(v, want, 1e-6)
def compare(text, want, what, **k):
    """want: a list of numbers, points (x, y) and lines (A, B, C) in the printed order; a string is compared as it stands; a function gives (letters, list) for random letters."""
    if isinstance(want, str): ok(text.strip() == want, f"{what}: {text}"); return
    if callable(want):
        for _ in range(40):
            k, w = want(); compare(text, w, what, **k)
        return
    got = items(text, **k); ok(len(got) == len(want), f"{what}: {len(got)} answers printed, {len(want)} recomputed: {text}")
    for g, w in zip(got, want): ok(fits(g, w), f"{what}: page {g}, recomputed {w}")


def section(head, n=0):
    i = [x.start() for x in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; e = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + e.start()]
def blocks(): return {h: split(section("### Check yourself", n)) for n, h in enumerate(["9.1", "9.2", "9.3", "9.4", "9.5", "9.6", "9.7", "J"])} | {k: split(section(f"### {k}. ")) for k in "ABCD"}
U = random.uniform
def wants():
    W = {}; r2, r3 = sqrt(2), sqrt(3); O = (0, 0)
    X = lambda P, Q: meet(thru(P, Q), (0, 1, 0))
    S = lambda k: area((2, 1), (-3, 4), (k, -2)) - 12
    W["9.1"] = {1: [math.dist((-2, 5), (3, -7))], 2: r"$1 : 2$, at $(3, 0)$", 3: roots(S, -50, 6) + roots(S, 6, 50), 4: [(1 + 6 - 4, 2 + 6 - 3)]}
    ok(near(X((2, -3), (5, 6)), (3, 0)) and equal(2*math.dist((2, -3), (3, 0)), math.dist((3, 0), (5, 6))), "9.1 Q2")
    W["9.2"] = {1: [r_ for r_ in (60., 135.)], 2: [meet(thru((5, -1), (-4, 11)), (1, 0, -2))[1]], 4: [tan(radians(30))]}
    ok(equal(incl(thru((2, r3), (5, 4*r3))), 60) and equal(incl(thru((4, -1), (-2, 5))), 135), "9.2 Q1")
    def corner(P, Q, R): return degrees(math.acos(((Q[0]-P[0])*(R[0]-P[0]) + (Q[1]-P[1])*(R[1]-P[1]))/math.dist(P, Q)/math.dist(P, R)))
    A, B = (3, 1), (2, 4)
    W["9.3"] = {1: [corner(O, A, B), corner(A, O, B), corner(B, O, A)], 2: [ang((1, 0, -3), (1, -r3, 0))], 3: [tan(radians(105)), tan(radians(-15))]}
    def recip():
        a = U(2.2, 9)*random.choice((1, -1)); b = 1/(.5 - 1/a); ok(abs(2/a + 2/b - 1) < 1e-6, "9.4 Q3"); return {}, [(2, 2)]
    n = (cos(radians(60)), sin(radians(60)))
    eq = [l for l in (thru((a, 0), (0, b)) for a in (i/10 for i in range(-90, 91) if i) for b in (a, -a)) if abs(at(l, (1, -2))) < 1e-9]
    W["9.4"] = {1: [go((-1, 5), (1, -3))], 2: [thru((2, -3), (2, 8)), thru((2, -3), (-4, -3))], 3: recip, 4: [(*n, -5), (*n, 5)], 5: eq}
    def e952():
        a = U(1, 5); b = U(.1, .99)*a; return {"a": a, "b": b}, [tan(radians(ang(thru((a, 0), (0, b)), thru((a, 0), (0, -b)))))]
    a, b = -6/(2*-8), -6/(2*6)
    W["9.5"] = {1: [5/2, meet((5, -2, 20), (0, 1, 0))[0], meet((5, -2, 20), (1, 0, 0))[1]], 2: e952, 3: [ang((r3, -1, -4), (1, -1, 1))], 4: [a, b], 5: [dl(O, (1, -r3, 8)), degrees(atan2(*reversed(meet((1, -r3, 8), per((1, -r3, 8), O))))) % 360]}
    f = lambda x: dl((x, x + 1), (3, 4, -1)) - 2
    W["9.6"] = {1: [dl(O, (8, 15, -51))], 2: [(x, x + 1) for x in reversed(roots(f, -9, 0) + roots(f, 0, 9))], 3: [dl((0, 8/12), (10, -24, -23))**2], 4: [dl((-1, 2), (3, 4, -25))/sin(radians(60))], 5: r"$2 : 1$, counted from $2x - y + 7 = 0$"}
    P = (0, 1); ok(equal(dl(P, (2, -1, 7)), 2*dl(P, (2, -1, -2))), "9.6 Q5"); l = (2, 1, -1)
    W["9.7"] = {1: [par((4, 5, 0), meet((1, -2, -1), (3, 1, -10)))], 2: [m for m in (turned((3, 5), t) for t in (degrees(math.atan(3)), degrees(math.atan(-1/3)))) if equal(ang(m, l), 45)]}
    M = meet((1, 1, -4), (2, -1, 1)); ok(near(M, (1, 3)), "J2"); fam = [turned(M, t) for t in roots(lambda t: dl((3, 4), turned(M, t)) - 2, 1, 179.9)]; fam.sort(key=lambda l: abs(l[1]))
    def sgn():
        th, G = U(0, 6), (2, 2); l = (cos(th), sin(th), -2*cos(th) - 2*sin(th)); ok(abs(sum(at(l, Q) for Q in ((1, 6), (4, -1), (1, 1)))) < 1e-9, "J1"); return {}, [G]
    def j4():
        b, c = U(-5, 5), U(-5, 5); ok(abs((2*b - 4*c)/4 - b/2 + c) < 1e-9, "J4"); return {}, [(1/4, -1/2)]
    pts = [(1, 1), (6, 6), (3, -3), (-2, 2)]; ok(all(equal(abs(x), abs(y)) and equal(abs(x), dl((x, y), (3, 4, -12))) for x, y in pts), "J10")
    cnt = [r for s_ in (1, -1) for r in roots(lambda x: abs(x) - dl((x, s_*x), (3, 4, -12)), -99.3, 99.1, 60011)]; ok(len(cnt) == 4, f"J10 count {cnt}")
    lam = lambda f: roots(f, -20.1, 20.3); L = lambda k: (1 + 3*k, 2 - k, -3 + 5*k)
    im = image((2, 1), (1, -1, 4)); best = meet(thru(im, (3, 5)), (1, -1, 4)); sq = 2*3*3; ok(equal(area((3, 0), (0, 3), (-3, 0), (0, -3)), sq), "J3")
    W["J"] = {1: sgn, 2: fam, 3: r"a square of area $18$", 4: j4, 5: "no", 6: r"$5x^2 + 5y^2 - 13x - 24y + 26 = 0$", 7: r"$x^2 + y^2 = 25$ without the points $(\pm 5, 0)$ and $(0, \pm 5)$", 8: r"$\frac{1}{x^2} + \frac{1}{y^2} = 1$",
              9: [lam(lambda k: L(k)[0])[0], lam(lambda k: L(k)[1])[0], lam(lambda k: L(k)[2])[0], lam(lambda k: L(k)[0] - L(k)[1])[0]], 10: pts, 11: [tuple(-2*u for u in meet((3, -4, -10), per((3, -4, -10), O)))],
              12: [ortho((1, 0), (5, 2), (3, 6)), circum((1, 0), (5, 2), (3, 6))], 13: [(3, -5, 3*2 + 5 - 11)], 14: [math.dist(im, (3, 5)), best], 15: [min(((1, -1, 0), (1, 1, -4)), key=lambda m: ang(m, (1, -2, 2)))]}
    ok(all(equal(dl(P, (1, -2, 2)), dl(P, (2, -1, -2))) for P in ((0, 0), (5, 5), (0, 4), (9, -5))), "J15")
    for _ in range(200):
        t = U(0, 6.28); P = (1.3 + 2*cos(t), 2.4 + 2*sin(t)); x, y = P
        rr = 1.3**2 + 2.4**2 - 5.2
        if rr > 0: x, y = 1.3 + sqrt(rr)*cos(t), 2.4 + sqrt(rr)*sin(t); same_side = 3*x + 4*y - 1 > 0; ok(equal((x-1)**2 + (y-2)**2, dl((x, y), (3, 4, -1))) and same_side, "J6")
        a, b = 5/cos(t), 5/sin(t); l = thru((a, 0), (0, b)); ok(equal(1/a**2 + 1/b**2, 1/25) and equal(hypot(*meet(l, per(l, O))), 5), "J7")
        l = (cos(t), sin(t), -2); M = mid(meet(l, (0, 1, 0)), meet(l, (1, 0, 0))); ok(equal(1/M[0]**2 + 1/M[1]**2, 1), "J8")
    # A
    f = lambda x: math.dist((x, 0), (7, 6)) - math.dist((x, 0), (3, 4))
    def a2():
        a = U(.5, 5); T = [(0, a), (0, -a), (r3*a, 0), (-r3*a, 0)]; ok(equal(math.dist(T[0], T[2]), 2*a) and equal(math.dist(T[1], T[3]), 2*a), "A2"); return {"a": a}, T
    s10 = [(m, 2*m) for m in (1, .5, -1, -.5)]; ok(all(equal(abs((2*m - m)/(1 + 2*m*m)), 1/3) for m, _ in s10) and len(roots(lambda m: abs(m/(1 + 2*m*m)) - 1/3, -9.03, 9.01)) == 4, "A10")
    def a3(): k = {q: U(-5, 5) for q in ("x_1", "x_2", "y_1", "y_2")}; return k, [math.dist((0, k["y_1"]), (0, k["y_2"])), math.dist((k["x_1"], 0), (k["x_2"], 0))]
    W["A"] = {1: [area((-4, 5), (0, 7), (5, -5), (-4, -2))], 2: a2, 3: a3, 4: [(roots(f, -99.1, 99.3)[0], 0.)], 5: [mid((0, -4), (8, 0))[1]/mid((0, -4), (8, 0))[0]], 7: [tan(radians(90 + 30))], 9: [incl(thru((3, -1), (4, -2)))], 10: [v for pr in s10 for v in pr]}
    # B
    def b3(): m = U(-5, 5); return {"m": m}, [go(O, (1, m))]
    def b10(): n = U(.2, 9); P = ((2 + n)/(1 + n), 3/(1 + n)); ok(equal(n*math.dist(P, (1, 0)), math.dist(P, (2, 3))), "B10"); return {"n": n}, [per(thru((1, 0), (2, 3)), P)]
    def b18(): h, k = U(.5, 5), U(.5, 5); l = thru((3*h/2, 0), (0, 3*k)); ok(abs(at(l, (h, k))) < 1e-9 and equal(2*math.dist((3*h/2, 0), (h, k)), math.dist((h, k), (0, 3*k))), "B18"); return {"h": h, "k": k}, [l]
    b12 = [thru((a, 0), (0, 9 - a)) for a in roots(lambda a: at(thru((a, 0), (0, 9 - a)), (2, 2)), .5, 8.6)]; T = turned
    W["B"] = {1: [(0, 1, 0), (1, 0, 0)], 2: [go((-4, 3), (2, 1))], 3: b3, 4: [T((2, 2*r3), 75)], 5: [go((-3, 0), (1, -2))], 6: [T((0, 2), 30)], 7: [thru((-1, 1), (2, -4))], 8: [thru((4, 5), mid((2, 1), (-2, 3)))], 9: [per(thru((2, 5), (-3, 6)), (-3, 5))], 10: b10, 11: [thru((5, 0), (0, 5))], 12: b12,
              13: [T((0, 2), 120), T((0, -2), 120)], 14: [per(thru(O, (-2, 9)), (-2, 9))], 16: [980 + (17 - 14)*(1220 - 980)/2], 18: b18}; ok(at((1, 1, -5), (2, 3)) == 0, "B11")
    # C
    def c5(): k = {q: U(.3, 5)*random.choice((1, -1)) for q in "lpr"}; l, p, r = k["l"], k["p"], k["r"]; return k, [65/17, dl((0, -p/l), (l, l, -r))]
    f = lambda x: dl((x, 0), (4, 3, -12)) - 4; r8 = ang((r3, 1, -1), (1, r3, -1)); s11 = [turned((2, 3), degrees(math.atan(2)) + s_*60) for s_ in (1, -1)]
    l16 = per(thru((4, -1), (1, 2)), (2, 3)); ok(equal(dl((0, 34/8), (15, 8, 31)), 65/17), "C5"); h9 = meet(per((7, -9, -19), (4, 1)), (0, 1, -3))[0]
    W["C"] = {1: [-1/7, 0, -2, 5/3, 0, 0], 2: [*(v for l in ((3, 2, -12), (4, -3, -6)) for v in (meet(l, (0, 1, 0))[0], meet(l, (1, 0, 0))[1])), -2/3], 3: [dl((-1, 1), (12, -5, 82))], 4: [(x, 0.) for x in sorted(roots(f, -99.3, 3) + roots(f, 3, 99.1), reverse=True)], 5: c5, 6: [par((3, -4, 2), (-2, 3))], 7: [per((1, -7, 5), (3, 0))], 8: [r8, 180 - r8],
              9: [h9], 11: s11, 12: [per(thru((3, 4), (-1, 2)), (1, 3))], 13: [meet((3, -4, -16), per((3, -4, -16), (-1, 3)))], 14: [1/2, meet(per(thru(O, (-1, 2)), (-1, 2)), (1, 0, 0))[1]], 16: [l16, dl((2, 3), thru((4, -1), (1, 2)))]}
    # D
    f = lambda y: dl((0, y), (4, 3, -12)) - 4
    def d4(): a, b = U(0, 6.28), U(0, 6.28); return {r"\theta": a, r"\varphi": b}, [dl(O, thru((cos(a), sin(a)), (cos(b), sin(b))))]
    def d7(): k = U(.3, 5)*random.choice((1, -1)); return {"k": k}, [area(O, (k, k), (k, -k))]
    K = lambda k: (k - 3, -(4 - k*k), k*k - 7*k + 6); ok(all(K(k)[i] == 0 and any(K(k)[:2]) for k, i in ((3, 0), (2, 1), (-2, 1), (1, 2), (6, 2))), "D1"); M = meet((1, -7, 5), (3, 1, 0)); P11 = meet((4, 7, -3), (2, -3, 1))
    d18 = roots(lambda m: ang((m, -1, 0), (3, -1, 0)) - ang((m, -1, 0), (.5, -1, 0)), -9.3, 9.1); mm = meet((2, -3, 4), (3, 4, -5)); q14 = meet((4, 7, 5), (2, -1, 0)); a21 = meet(thru((1, -2), (5, 3)), (0, 1, 0))
    W["D"] = {1: [3, 2, -2, 1, 6], 2: [thru((3, 0), (0, -2)), thru((-2, 0), (0, 3))], 3: [(0., y) for y in sorted(roots(f, -99.3, 4) + roots(f, 4, 99.1), reverse=True)], 4: d4, 5: [(1, 0, -M[0])], 6: [per((6, 4, -24), (0, 6))], 7: d7, 8: [(3 - 2*meet((3, 1, -2), (2, -1, -3))[1])/meet((3, 1, -2), (2, -1, -3))[0]],
              10: [turned((3, 2), degrees(math.atan(.5)) + s_*45) for s_ in (1, -1)], 11: [(1, 1, -sum(P11))], 13: r"$1 : 2$", 14: [math.dist(q14, (1, 2))], 15: "parallel to the $x$-axis or parallel to the $y$-axis", 16: [(1, 0, -1), (0, 1, -1), (1, 0, 4), (0, 1, -3)], 17: [image((3, 8), (1, 3, -7))], 18: [tuple(sorted(d18, reverse=True))],
              20: [(18, 12, 11)], 21: [a21], 23: [per((6, -7, 8), mm)]}
    ok(equal(dl((0, -11/12), (9, 6, -7)), dl((0, -11/12), (3, 2, 6))) and 6*(-11/12) - 7 < 0 < 2*(-11/12) + 6, "D20"); X13 = meet(thru((-1, 1), (5, 7)), (1, 1, -4)); ok(equal(2*math.dist(X13, (-1, 1)), math.dist(X13, (5, 7))), "D13")
    hits = [t for t in range(0, 180) if abs(3*(cos(radians(t)) + sin(radians(t)))) and equal(abs(3/(cos(radians(t)) + sin(radians(t)) or 1e-9)), 3)]; ok(hits == [0, 90], f"D15 {hits}")
    return W
SHOW = {"9.2": {3}, "9.7": {3}, "A": {6, 8, 11}, "B": {17, 19, 15}, "C": {10, 15, 17}, "D": {9, 12, 19, 22}}
def answers():
    B, W = blocks(), wants(); ok([len(B[h]) for h in B] == [4, 5, 3, 5, 5, 5, 3, 15, 11, 19, 17, 23], str([len(B[h]) for h in B]))
    for h in B:
        have = {q for q in B[h] if "**Answer:**" in B[h][q]}
        for q in sorted(have - set(W[h])): print("no recomputation:", h, q, answer_line(B[h][q])) if "--open" in sys.argv else ok((h, q) in ONLY, f"{h} Q{q}")
        ok(set(W[h]) <= have, f"{h}: no Answer line for {set(W[h]) - have}")
        for q in W[h]: compare(answer_line(B[h][q]), W[h][q], f"{h} Q{q}")
ONLY = {("B", 15), ("9.2", 5)}


def facts():
    """The 'show that' questions, the examples and the worked examples, from their own data."""
    say = lambda s: ok(s in NOTES, f"missing on the page: {s}"); r3 = sqrt(3); O = (0, 0)
    L = lambda C: float(F("0.192")/90)*(C - 20) + 124.942; ok(equal(L(110), 125.134), "B15"); say(r"**Answer:** $L = \frac{0.192}{90}(C - 20) + 124.942$")
    P, Q = (1, 2), (5, -1); ok(math.dist(P, Q) == 5 and area((1, 1), (5, 3), (2, 6)) == 9 and near(meet(thru((2, 3), (5, 9)), (0, 1, -1)), (1, 1)), "Ex 1-3")
    ok(equal(ang((5, -1, 0), (2/3, -1, 0)), 45), "Ex 7"); ok(equal(ang((3, -1, 0), (.5, -1, 0)), 45) and all(equal(ang((2, -1, 0), (m, -1, 0)), 45) for m in (1/3, -3)), "Ex 8")
    for l, m, s in ((thru((-2, 1), (4, -3)), (2, 3, 1), "2x + 3y + 1 = 0"),): ok(same(l, m), s)
    ok(equal(dl((2, -1), (5, -12, 4)), 2) and equal(dl((0, 5/8), (3, 4, 10)), 5/2), "Ex 21, 22"); ok(near(image((4, 1), (1, -2, 8)), (0, 9)), "Ex 27")
    m = meet((1, 1, -3), (2, -1, -3)); ok(near(m, (2, 1)), "Ex 25"); d = 1/sqrt(2); ok(equal((14 - 5)/(3*d), 3*sqrt(2)), "Ex 26")
    for _ in range(300):
        m1, m2, c1, c2 = (U(-4, 4) for _ in range(4))
        if abs(m1 - m2) < .1: continue
        X = meet((m1, -1, c1), (m2, -1, c2)); ok(equal(area((0, c1), (0, c2), X), (c1 - c2)**2/2/abs(m1 - m2)), "Ex 29")
        c3 = U(-4, 4); m3 = (X[1] - c3)/X[0]; ok(abs(m1*(c2 - c3) + m2*(c3 - c1) + m3*(c1 - c2)) < 1e-6*(1 + abs(m3)), "D9")
        a, b = U(1.1, 5), U(.1, 1); t, k = U(0, 6.28), U(-4, 4); f = sqrt(a*a - b*b); l = (cos(t)/a, sin(t)/b, -1); ok(equal(dl((f, 0), l)*dl((-f, 0), l), b*b), "D22")
        p, q = dl(O, (cos(t), -sin(t), -k*cos(2*t))), dl(O, (1/cos(t), 1/sin(t), -k)); ok(abs(p*p + 4*q*q - k*k) < 1e-6, "C15"); l = thru((a, 0), (0, b)); ok(equal(1/dl(O, l)**2, 1/a**2 + 1/b**2), "C17")
        al, th = U(0, 3.1), U(.05, 1.4); mm = tan(al); ok(all(equal(tan(al + s*th), (mm + s*tan(th))/(1 - s*mm*tan(th)), 1e-5) for s in (1, -1)), "D12")
        h, kk = U(-4, 4), U(-4, 4); l = thru((2*h, 0), (0, 2*kk)); ok(abs(at(l, (h, kk))) < 1e-9 and equal(2*h/h, 2), "B17")
    ok(equal(ang(thru((4, 4), (3, 5)), thru((4, 4), (-1, -1))), 90) and 3 + -3 == 4 - 2 - 2 and -1 + 3 == 0 + 2 and abs(at(thru((3, 0), (-2, -2)), (8, 2))) == 0, "A6 A8 B19"); R = [(1, 2), (5, 4), (4, 6), (0, 4)]; ok(near(mid(R[0], R[2]), mid(R[1], R[3])) and equal(ang(thru(R[0], R[1]), thru(R[1], R[2])), 90), "9.2 Q3")
    # D19: the four corners, on the given lines, make a rectangle
    g = lambda P: dl(P, (1, 1, -5)) + dl(P, (3, -2, 7)); C0 = meet((1, 1, -5), (3, -2, 7)); u, v = (1, -1), (2, 3); s = 10/dl((C0[0] + 1, C0[1] - 1), (3, -2, 7)); w = 10/dl((C0[0] + 2, C0[1] + 3), (1, 1, -5))
    V = [(C0[0] + s*u[0], C0[1] + s*u[1]), (C0[0] + w*v[0], C0[1] + w*v[1]), (C0[0] - s*u[0], C0[1] - s*u[1]), (C0[0] - w*v[0], C0[1] - w*v[1])]
    for i in range(4): A, B, C = V[i], V[(i+1) % 4], V[(i+2) % 4]; ok(all(equal(g((A[0] + t*(B[0] - A[0]), A[1] + t*(B[1] - A[1]))), 10) for t in (0, .3, .8)) and equal(ang(thru(A, B), thru(B, C)), 90), "D19")
    # worked examples
    A, B, C = (3, 1), (-1, 3), (5, 5); ok(at((1, 2, -5), B) == 0 == at((3, -4, 5), C) == at((3, -4, 5), mid(A, B)) and equal(ang((1, 2, -5), thru(A, C)), 90), "WE1"); say("$B = (-1, 3)$"); say("$C = (5, 5)$")
    first = lambda a: (2 - 5*a)/6; ok(all(equal(first(a), -a + (a + 2)/6) and (first(a) < 0) == (a > .4) for a in (.1, .3, .39, .41, 1, 6)), "WE2 i")
    T1, T2 = (0, 14/3), (7/2, 0); ok(equal(math.dist((1, 6), T1) + math.dist(T1, T2) + math.dist(T2, (5, 2)), 10) and equal((6 - 14/3)/1, (14/3)/(7/2)) and equal((14/3)/(7/2), 2/(5 - 7/2)), "WE2"); say(r"$\left(0, \frac{14}{3}\right)$"); say(r"$\left(\frac{7}{2}, 0\right)$"); say(r"$a > \frac{2}{5}$")
    X = meet((14/25, -1, 0), thru((8, 0), (6, 4))); ok(equal(area(O, (8, 0), X), 14) and area(O, (8, 0), (6, 4), (0, 4)) == 28, "WE3"); say(r"\div \frac{25}{4} = \frac{14}{25}$")
    fam = lambda k: (2*k + 1, k - 1, -7*k - 2); K = [math.tan(i*pi/200000 + 1e-7) for i in range(-99999, 100000)]
    for d, want in ((3, 2), (sqrt(5), 1), (6, 0)): v = [dl((-1, 4), fam(k)) - d for k in K]; ok(sum(a*b < 0 for a, b in zip(v, v[1:])) == want, f"WE4 {d}")
    ok(abs(max(dl((-1, 4), fam(k)) for k in K) - 5) < 1e-6, "WE4"); say("(i) $2$, (ii) only $1$, (iii) $1$, (iv) $0$"); A, B, C = (4, 6), (1, -3), (-3, 5); ok(near(circum(A, B, C), (1, 2)) and near(ortho(A, B, C), (0, 4)) and area(A, B, C) == 30 and same(thru(B, C), (2, 1, 1)), "WE5"); say("$(1, -3)$ and $(-3, 5)$")
    best = 9
    for i in range(-3000, 3000): a = 4 + i/500; b = (25 - 4*a)/3; M = (a/2, b/2); ok(equal(8*M[0] + 6*M[1], 25) and abs((a - 4)*(-4) - 3*(b - 3)) < 1e-9, "WE6"); best = min(best, hypot(a, b))
    ok(equal(best, 5), "WE6 least"); say("the least $AB$ is $5$")


# ------------------------------------------------------------------ tests
def tests(Q):
    q = lambda L, n: Q[L - 1]["q"][n - 1]; K = {}; O = (0, 0); r3 = sqrt(3); box = range(-60, 61)
    K[1, 2] = math.dist((-3, 2), (5, 17)); K[1, 6] = dl((3, 1), (8, -6, 12)); K[1, 8] = area(O, (10, 0), (0, 6)); X = meet((2, 3, -12), (1, -1, -1)); K[2, 4] = (23 - 4*X[1])/X[0]
    K[2, 5] = tan(radians(ang((2, 1, -4), (1, -3, -6)))); K[2, 6] = math.dist((1, 2), meet(go((1, 2), (3, 4)), (1, 1, -17))); K[2, 7] = area(O, (4, 4), (4, 12)); f = lambda k: dl((k, 2), (4, -3, 1)) - 3; K[2, 10] = sum(roots(f, -99.3, 1.25) + roots(f, 1.25, 99.1))
    g = lambda k: (3*-2 + 2*4)/5 + (3*3 + 2*k)/5 - 5; K[3, 1] = roots(g, -99.3, 99.1)[0]; K[3, 4] = min(math.dist((t, t), (1, 6)) + math.dist((t, t), (3, 5)) for t in (i/7000*7 + .0 for i in range(0, 8000))); K[3, 7] = sum(at((2, 3, -20), (a, a + 1))*at((2, 3, 12), (a, a + 1)) < 0 for a in box)
    f = lambda y: dl((0, y), (4, 3, -12)) - dl((0, y), (3, 4, -9)); z = roots(f, -99.3, 99.1); K[3, 8] = max(z) - min(z)
    def walk(a, b): return math.dist((10, 1), (a, 0)) + math.dist((a, 0), (b, b)) + math.dist((b, b), (14, 2))
    a, b, h = 5., 5., 4.
    while h > 1e-5:
        c = min(((a + i*h, b + j*h) for i in (-1, 0, 1) for j in (-1, 0, 1)), key=lambda p: walk(*p)); h, a, b = (h/2 if c == (a, b) else h), *c
    K[4, 1] = walk(a, b); s = lambda x, y: dl((x, y), (3, -4, 0)) + dl((x, y), (4, 3, 0)); C = [(8, 6), (-6, 8), (-8, -6), (6, -8)]; ok(all(equal(s(*p), 10) for p in C + [mid(C[0], C[1]), mid(C[1], C[2])]), "F"); K[4, 4] = area(*C); K[4, 5] = sum(equal(s(x, y), 10, 1e-12) for x in box for y in box)
    def iso(t):
        A, B = meet(turned((3, 1), t), (0, 1, 0)), meet(turned((3, 1), t), (1, -1, 0)); d = sorted((math.dist(O, A), math.dist(O, B), math.dist(A, B))); return A, B, (math.dist(O, A) - math.dist(O, B), math.dist(O, A) - math.dist(A, B), math.dist(O, B) - math.dist(A, B))
    hits = set()
    for i in range(3):
        for t in [45.0001 + j*134.9998/9001 for j in range(9002)] + [.001 + j*44.99/3001 for j in range(3002)]:
            pass
        for lo, hi in ((.01, degrees(math.atan(1/3)) - .01), (degrees(math.atan(1/3)) + .01, 44.99), (45.01, 179.99)):
            for z in roots(lambda t: iso(t)[2][i], lo, hi, 5003):
                if hypot(*iso(z)[0]) > 1e-6 and hypot(*iso(z)[0]) < 1e4: hits.add(round(z, 3))
    ok(hits == {22.5, 90., 112.5, 135.}, f"T4 Q7 {hits}"); K[4, 7] = len(hits)
    def tri(t): l = turned((5, 3), t); A, B = meet(l, (1, -1, 0)), meet(l, (1, 1, 0)); return area(O, A, B) if A[0] > 0 and B[0] > 0 else 9e9
    K[4, 8] = sum(equal(abs(6*a + 6*b - a*b)/math.hypot(a, b), 6) for a in range(1, 300) for b in range(1, 300)); K[4, 9] = math.dist((5, 12), image(image((5, 12), (1, -r3, 0)), (r3, -1, 0)))
    seen = {(L, n) for L in range(1, 5) for n in range(1, 11) if "n" in q(L, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (L, n), v in K.items(): ok(abs(q(L, n)["n"] - v) < 1e-4, f"T{L} Q{n}: {q(L, n)['n']}, recomputed {v}")
    def choose(L, n, right): o = q(L, n)["o"]; j = q(L, n).get("m", 1); got = [bool(right(t)) for t in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{L} Q{n}: {got}")
    one = lambda t: item(re.findall(r"\$([^$]+)\$", t)[0])[1]; ln = lambda L, n, l: choose(L, n, lambda t: same(one(t), l)); num = lambda L, n, v: choose(L, n, lambda t: equal(one(t), v)); pt = lambda L, n, P: choose(L, n, lambda t: near(one(t), P))
    num(1, 1, (-5 - 7)/(4 + 2)); num(1, 3, incl((1, -r3, 7))); ln(1, 4, (1, 0, -4)); ln(1, 5, go((0, 5), (3, -2))); choose(1, 7, lambda t: equal(ang((one(t), -1, 0), (5, -2, 1)), 90)); choose(1, 9, lambda t: abs(at(thru((1, 2), (3, 8)), one(t))) < 1e-9); num(1, 10, dl((0, 7/12), (5, 12, 32)))
    right = [k for k in range(-50, 51) if k*3 + -(k + 2)*k == 0 and (k or k + 2)]; choose(2, 1, lambda t: sorted(ev(u.split("=")[1])[0] for u in re.findall(r"\$([^$]+)\$", t)) == right); pt(2, 2, meet((2, 1, -1), per((2, 1, -1), (5, 1))))
    choose(2, 3, lambda t: near(tuple(v/3 for v in (meet(one(t), (0, 1, 0))[0], meet(one(t), (1, 0, 0))[1])), (2, 3))); pt(2, 8, circum((1, 1), (7, 3), (5, 9))); sl = dict(P=3, Q=.5, R=-.4, S=-2); choose(2, 9, lambda t: [sl[c] for c in t.split(", ")] == sorted(sl.values()))
    pt(3, 2, ortho((1, 5), (-1, 1), (7, 1))); A, B = (8, 0), (0, 6); say = [8 + 6 + math.dist(A, B) == 24, equal(dl(O, (3, 4, -24)), 24/5), all(equal(math.dist((4, 3), V), 5) for V in (O, A, B)), equal(dl((3, 3), (3, 4, -24)), 3)]; keys = ["perimeter", "distance", "(4, 3)", "(3, 3)"]; choose(3, 3, lambda t: next(v for k, v in zip(keys, say) if k in t))
    loc = lambda x, y: (x-1)**2 + (y-3)**2 - (x-5)**2 - (y+1)**2 - 16; choose(3, 5, lambda t: "$" in t and all(abs(loc(*P)) < 1e-9 for P in (meet(one(t), (1, 0, -7)), meet(one(t), (1, 0, 2))))); pt(3, 6, meet((2, 1, -9), (3, -1, -1)))
    def square(t): l = one(t); return same((3, -4, 5), (l[0], l[1], 5*l[0]/3)) and equal(dl((2, -1), l), dl((2, -1), (3, -4, 5))) and at(l, (2, -1))*at((3, -4, 5), (2, -1)) < 0 and equal(ev(re.search(r"area \$(\d+)", t)[1])[0], dl((0, 5/4), l)**2)
    choose(3, 9, square); choose(3, 10, lambda t: abs(at(thru((8, 6), (5, 0)), one(t))) < 1e-9 and equal(ang(thru(O, one(t)), (0, 1, 0)), ang(thru(O, one(t)), thru(O, (8, 6)))))
    A, B, C2 = (5, 0), (-3, 4), (-4, -3); H = ortho(A, B, C2); say = [near(H, (-2, 1)), equal(ang(thru(A, B), thru(A, C2)), 45), equal(hypot(*image(H, thru(B, C2))), 5), False]; d = sorted((math.dist(A, B)**2, math.dist(B, C2)**2, math.dist(A, C2)**2)); say[3] = d[2] > d[0] + d[1] + 1e-9; keys = ["orthocentre is", "angle at", "mirror", "obtuse"]; choose(4, 2, lambda t: next(v for k, v in zip(keys, say) if k in t))
    side = [thru(C[i], C[(i+1) % 4]) for i in range(4)]; choose(4, 3, lambda t: any(same(one(t), l) for l in side)); hs = [ortho((t, 6), (-3, 0), (3, 0)) for t in (-5, -1.5, .7, 2, 4)]
    def curve(t): a, b = re.search(r"\$([^$]+)\$", t)[1].split("="); return all(equal(ev(a, dict(x=X, y=Y))[0], ev(b, dict(x=X, y=Y))[0]) for X, Y in hs)
    choose(4, 6, curve)
    def kind(k):
        l = [(1, k, -1), (k, 1, -1), (1, 1, -k)]; pairs = list(itertools.combinations(l, 2)); eqs = [same(a, b) for a, b in pairs]; prl = [a[0]*b[1] == a[1]*b[0] for a, b in pairs]
        if all(eqs): return "2"
        if any(prl): return "4" if not any(eqs) else "?"
        return "3" if abs(at(l[2], meet(l[0], l[1]))) < 1e-9 else "1"
    def turns(f, n=72000):
        w = [f(math.radians((i + .37)*360/n)) for i in range(n)]; c = sum(w[i - 1]*w[i] < 0 for i in range(n)); return c + sum(abs(w[i]) < 1e-6 and abs(w[i]) < abs(w[i - 1]) and abs(w[i]) <= abs(w[(i + 1) % n]) and w[i - 1]*w[(i + 1) % n] > 0 and w[i - 1]*w[i] > 0 for i in range(n))
    L5 = lambda p: lambda w: p[0]*cos(w) + p[1]*sin(w) - 5; val = dict(P=turns(L5((7, 1))), Q=turns(lambda w: 1 - abs(sin(2*w))), S=turns(lambda w: 10 - abs(L5((3, 4))(w))), R=turns(lambda w: L5((9, 2))(w) - L5((1, -2))(w)) + turns(lambda w: L5((9, 2))(w) + L5((1, -2))(w)))
    ok(val == dict(P=2, Q=4, R=3, S=1), f"T4 Q10 {val}"); choose(4, 10, lambda t: all(val[a] == int(b) for a, b in re.findall(r"([PQRS])–(\d)", t)))


OPEN = 1083             # equations of lines, conditions and namings; read by hand
def number_steps(c):
    """In 'x = (5 + 6)/2 = 11/2' the letter stands for a value, but the steps between the numbers must hold. Returns how many were checked."""
    s = cut(c); n = 0
    for i in range(0, len(s) - 2, 2):
        try: (a, f), (b, g) = ev(s[i]), ev(s[i + 2])
        except BAD: continue
        if f or g or r"\approx" in s[i + 1] or c == "-3 = 1": continue
        n += 1; ok(equal(a, b), f"numbers: {c}")
    return n
def all_chains():
    for wh, t in base.pieces():
        for c in base.chains(t): yield wh, c
    for L in range(4):
        for i, q in enumerate(TESTS[L]["q"]):
            for c in base.chains(q["e"]): yield f"T{L+1} Q{i+1}", c
def all_checks():
    opened, n = base.page(); steps = sum(number_steps(c) for _, c in all_chains()); ok(steps >= 200, f"{steps} number steps")
    if "--open" in sys.argv: print("\n".join(f"{a} :: {b}" for a, b in opened))
    bad = [(a, b) for a, b in opened if b.startswith("NUMBERS") and "-3 = 1" not in b and r"\tan^{-1}" not in b]; ok(equal(degrees(math.atan(1/12)), 4.8, .01) and not bad, f"false number chains {bad}")
    answers(); facts(); tests(TESTS); ok(len(opened) == OPEN or "--open" in sys.argv, f"{len(opened)} open equations, expected {OPEN}: read them with --open"); return n


def plant():
    from concurrent.futures import ProcessPoolExecutor
    n = 6
    with ProcessPoolExecutor(n) as ex: parts = list(ex.map(plant_part, [(k, n) for k in range(n)]))
    bad = [b for _, x in parts for b in x]; tried = sum(t for t, _ in parts); print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")
def plant_part(job):
    k0, parts = job; bad, tried, seen = [], 0, 0
    def attempt(what, f, *a):
        nonlocal tried, seen
        seen += 1
        if seen % parts != k0: return
        tried += 1; random.seed(seen)
        try: f(*a)
        except (AssertionError, KeyError, StopIteration, *BAD): return
        bad.append(what)
    up = lambda s, z: s[:z.start()] + str(int(z.group(0)) + 1) + s[z.end():]
    def one(c): o = []; base.run(f"${c}$", "", o); ok(not o, "open")
    for wh, t in base.pieces():
        for c in base.chains(t):
            o = []; base.run(f"${c}$", "", o); s = cut(c)
            if o or len(s) < 3 or r"\approx" in c: continue
            try: ev(s[-1]); ev(s[-3])
            except BAD: continue
            off = len(c) - len(s[-1])
            for z in re.finditer(r"(?<![\d_^{.])\d+(?!\.)", s[-1]): attempt(f"{wh}: {c} at {z.start()}", one, up(c, re.compile(r"\d+").match(c, off + z.start())))
    for wh, c in all_chains():
        if not number_steps(c): continue
        i = max(j for j in range(0, len(cut(c)) - 2, 2) if number_steps("".join(cut(c)[j:j + 3]))); head = "".join(cut(c)[:i + 2]); part = cut(c)[i + 2]
        for z in re.finditer(r"(?<![\d_^{.])\d+(?![.\d])", part): attempt(f"{wh}: {c}", number_steps, up(c, re.compile(r"\d+").match(c, len(head) + z.start())))
    B, W = blocks(), wants()
    for h in W:
        for k, want in W[h].items():
            text = answer_line(B[h][k])
            for z in re.finditer(r"(?<![\d_^{])\d+|(?<=\{)\d+(?=\})", text): attempt(f"{h} Q{k}: {text}", compare, up(text, z), want, "planted")
    for l in range(4):
        for n in range(10):
            Q = json.loads(json.dumps(TESTS)); q = Q[l]["q"][n]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, Q)
    return tried, bad


if __name__ == "__main__":
    random.seed(5); n = all_checks(); print(f"class11_math_9: {base.checks} checks passed ({n} equal pairs read from the page)")
    if "--plant" in sys.argv: plant()
