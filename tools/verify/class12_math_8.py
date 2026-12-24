"""Recompute the answers in class 12 Maths Ch 8, Application of Integrals (notes and tests).

    .venv/bin/python tools/verify/class12_math_8.py        (add --plant to prove that wrong answers are caught; --open lists the open steps)

(1) Every chain "a = b = c" on the page is evaluated with the engine of class12_math_7: integrals by numerical quadrature, letters by random numbers.
Steps that don't hold for all letters (equations to solve, namings) are counted as OPEN and were read by hand. (2) Every "**Answer:**" line and every
result of a worked example is recomputed here from the CURVES of the question, not from the solution: the sign changes of the difference are searched
numerically, and its absolute value is integrated between them. Regions given by inequalities are measured strip by strip. (3) The test keys the same way;
each option is evaluated, exactly the right one may agree. The statements of the tick-all questions are decided one by one.
"""
import json, multiprocessing, os, random, re, sys
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class12_math_7 as h
from class12_math_7 import g, ok, equal, ev, answer_line, q, s_, c_, t_, e_, ln, rt, pi, BAD
f_ = lambda p: os.path.join(g.ROOT, "content/class12", p)
NOTES = open(f_("math/8.application-of-integrals.md"), encoding="utf-8").read(); TESTS = json.load(open(f_("tests/8.application-of-integrals.json"), encoding="utf-8"))["tests"]
R0 = lambda x: mp.sqrt(max(q(0), x))


def quad(F, P):
    with mp.workdps(18): return mp.quad(F, P)
def corners(F, a, b, n=997):
    """The places in (a, b) where F changes its sign, by sampling and bisection."""
    P = [a]; X = [a + (b - a)*k/n for k in range(n + 1)]; V = [F(x) for x in X]
    for u, v, y, z in zip(X, X[1:], V, V[1:]):
        if y*z < 0:
            for _ in range(70): m = (u + v)/2; w = F(m); (u, y) = (m, w) if w*y > 0 else (u, y); v = v if w*y > 0 else m
            P.append((u + v)/2)
    return P + [b]
def A(F, a, b, *cuts):
    """The area between y = F(x) and the axis; cuts: places where the formula changes."""
    P = sorted({q(a), q(b), *map(q, cuts)}); return sum(quad(lambda x: abs(F(x)), corners(F, u, v)) for u, v in zip(P, P[1:]))
def between(f, k, a, b, *cuts):
    """Closed region between two graphs that meet at a and at b."""
    for x in (a, b): ok(equal(f(q(x)), k(q(x)), 1e-9), f"the curves don't meet at {x}")
    return A(lambda x: f(x) - k(x), a, b, *cuts)
def region(inside, x0, x1, y0, y1, n=1500):
    """Area of {(x, y): inside} by the midpoints of a fine grid, in plain numbers (good to about 0.3 per cent)."""
    dx, dy = (x1 - x0)/n, (y1 - y0)/n; return sum(inside(x0 + (i + .5)*dx, y0 + (j + .5)*dy) for i in range(n) for j in range(n))*dx*dy
def poly(*P): return abs(sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(P, P[1:] + P[:1])))/q(2)
def root(F, x): return mp.findroot(F, x, tol=1e-20)
a_ = q("1.3")                                                            # the letter a or p in the questions that have one


def notes_answers():
    """(heading, question) -> the values of the answer line, in order, or the letter of the option."""
    W = {}
    W["8.1"] = {1: [A(lambda x: 2*R0(x), 0, 1)], 2: [A(lambda x: (5*x + 7)/2, 2, 8)], 3: [A(lambda x: R0(x - 1), 1, 5)], 4: [A(lambda y: y*y, 3, 4)], 5: [A(lambda x: x*x + x, 2, 5)], 6: [A(lambda y: 2*y + 3, -1, 1)]}
    W["8.2"] = {1: [A(lambda x: 2*c_(x), 0, 2*pi)], 2: [A(c_, 0, pi)], 3: [A(s_, 0, pi), A(s_, 0, pi/2)], 4: [A(lambda x: 1 + abs(x + 1), -3, 3, -1)], 5: [A(lambda x: x + 1, 2, 3)], 6: [A(lambda x: x*x - x - 2, 0, 3)]}
    ell = lambda u, v: 4*A(lambda t: v*s_(t)*u*s_(t), 0, pi/2)
    W["8.3"] = {1: [ell(5, 4), ell(1, 1)], 2: [2*A(lambda t: 4*s_(t)**2, 0, pi/2), 2*A(lambda t: 16*s_(t)**2, 0, pi/2)], 3: [A(lambda t: a_**2*s_(t)**2, 0, pi/2)], 4: [ell(3, 2)], 5: [2*A(lambda x: R0(8*x), 0, 2)], 6: [A(lambda x: 16 - x*x, -4, 4)]}
    up = lambda f, k, a, b: between(f, k, a, b)
    W["8.4"] = {1: [up(lambda x: 3*R0(x), lambda x: 3*x, 0, 1), up(lambda x: 3*R0(x), lambda x: x, 0, 9), up(R0, lambda x: x/2, 0, 4)],
        2: [up(lambda x: R0(2*a_*x), lambda x: x*x/(2*a_), 0, 2*a_), up(lambda x: R0(4*x), lambda x: x*x/4, 0, 4)],
        3: [up(R0, lambda x: x, 0, 1), up(lambda x: x*x, lambda x: x + 2, -1, 2), up(lambda x: -x*x, lambda x: -x - 2, -1, 2)], 4: [up(lambda x: x*x/4, lambda x: (x + 2)/4, -1, 2)],
        5: [A(lambda x: x + 6 - x**3, 0, 2)], 6: [A(R0, 0, 9) - A(lambda x: (x - 3)/2, 3, 9)], 7: [up(lambda x: 3*x*x/4, lambda x: (3*x + 12)/2, -2, 4)], 8: [up(lambda y: y*y/2, lambda y: y + 4, -2, 4)],
        9: [up(c_, s_, pi/4, pi/4) + A(lambda x: c_(x) - s_(x), 0, pi/4)], 10: [poly((-1, 1), (0, 5), (3, 2)), poly((0, 1), (2, 3), (4, -1)), poly((-1, 1), (0, 5), (3, 2))],
        11: [A(lambda x: x, 0, 4) + 32*A(lambda t: s_(t)**2, 0, pi/4)], 12: [2*A(lambda x: min(R0(2*x), R0(4*x - x*x)), 0, 4, 2)], 13: [2*A(lambda x: min(R0(6*a_*x), R0(16*a_**2 - x*x)), 0, 4*a_, 2*a_)]}
    F = lambda x: x*x + x; inv = lambda y: (-1 + rt(1 + 4*y))/2
    W["JEE"] = {1: [A(lambda x: 2*x + 3 - x*x, 0, 3)], 2: [A(lambda x: 2*(3 - abs(x)), -3, 3, 0), A(lambda x: 4 - abs(x - 1), -3, 5, 1)], 3: [up(lambda x: x*x - x, lambda x: 3*x - x*x, 0, 2)],
        4: [A(lambda t: 2*2*s_(t)*2*s_(t), 0, pi)], 5: [2*A(lambda x: R0(12 - x*x), 3, rt(12))], 6: [A(inv, 0, 6)], 7: [root(lambda c: 8*c**q(1.5)*2/3 - A(R0, 0, 9), 2)], 8: [A(lambda x: s_(x) - c_(x), 0, 2*pi)],
        9: [A(lambda x: min(4*x, 1/x) - x if x else q(0), 0, 1, .5)], 10: [A(lambda x: x*x + 1 - 2*abs(x), -1, 1, 0)], 11: [A(lambda x: R0(4*a_*x), a_, 4*a_)], 12: [A(lambda x: x*e_(-x*x), -1, 1)],
        13: [A(lambda x: max(q(0), R0(2*a_*x - x*x) - R0(a_*x)), 0, a_)], 14: [g.slope(lambda c: c*ln(c), mp.e)], 15: [A(lambda y: 2*rt(y*y + 9), -4, 4)]}
    W["### A."] = {1: [ell(4, 3)], 2: [ell(2, 3)], 3: ([A(lambda t: 4*s_(t)**2, 0, pi/2)], "(A)"), 4: ([A(lambda y: y*y/4, 0, 3)], "(B)")}
    W["### B."] = {1: [A(lambda x: x*x, 1, 2), A(lambda x: x**4, 1, 5)], 2: [A(lambda x: x + 3, -6, 0)], 3: [A(s_, 0, 2*pi)], 4: ([A(lambda x: x**3, -2, 1)], "(D)"), 5: ([A(lambda x: x*abs(x), -1, 1)], "(C)")}
    return W
def blocks():
    out = {}; sec = lambda i: NOTES[i:]
    def grab(text): return {int(m[1]): m[0] for m in re.finditer(r"^\*\*(\d+)\.\*\*.*?(?=^\*\*\d+\.\*\*|^#|\Z)", text, re.M | re.S)}
    parts = re.split(r"^### Check yourself$", NOTES, flags=re.M)[1:]
    for k, t in zip(("8.1", "8.2", "8.3", "8.4", "JEE"), parts): out[k] = grab(re.split(r"^#{2,3} ", t, flags=re.M)[0])
    for k in ("### A.", "### B."): out[k] = grab(re.split(r"^#{2,3} ", NOTES[NOTES.index(k) + 4:], flags=re.M)[0])
    return out
def values(line, **let): return [ev(m, {k: v for k, v in let.items()})[0] for m in re.findall(r"\$([^$]+)\$", line)]
def options(t): return dict(re.findall(r"\(([A-D])\) \$([^$]+)\$", t.split("> [!ANSWER]")[0]))
def check(where, block, line, want):
    if isinstance(want, tuple):
        o = options(block); right = [k for k in o if equal(ev(o[k])[0], want[0][0], 1e-7)]; ok(len(o) == 4 and right == [want[1][1]] and line.strip() == want[1], f"{where}: {line}, right {right}"); return
    got = values(line, a=a_, p=a_); ok(len(got) == len(want) and all(equal(x, y, 1e-7) for x, y in zip(got, want)), f"{where}: page {line}, recomputed {[mp.nstr(x, 9) for x in want]}")


def examples():
    """Results of the examples in the text: (printed words, value recomputed from the curves)."""
    k = q("0.7"); hh = q("1.6"); r, c = q(2), q(1); cap = 2*A(lambda x: R0(r*r - x*x), c, r)
    folded = lambda x: abs(x*x - 4*x)
    T = lambda t: A(lambda x: (x + t)/(2*rt(t)) - R0(x), 0, 9); best = min((T(q(j)/20), q(j)/20) for j in range(20, 180))
    good = lambda p, d: 0 <= p - rt(d) and p + rt(d) <= 3        # d = p^2 - q, a quarter of the discriminant
    rootset = A(lambda p: p*p - max(q(0), 6*p - 9), 0, 3, 1.5); ok(abs(region(lambda p, w: p*p >= w and good(p, p*p - w), 0, 3, 0, 9, 700) - rootset) < .02, 'worked example 5')
    H = lambda x: 2*s_(x)**2 - s_(x)
    return [
        (r"The wall has an area of $4\ ", A(lambda x: 1 + x*x/9, 0, 3), 4), (r"= 8 - \frac{8}{3} = \frac{16}{3}", A(lambda x: 4 - x*x, 0, 2), q(16)/3), (r"\frac{4}{3} + \frac{4}{3} + \frac{4}{3} = 4", A(lambda x: x*x - 4*x + 3, 0, 4), 4),
        (r"\frac{1}{6} + \frac{25}{6} = \frac{13}{3}", A(lambda x: 3*x + 2, -1, 1), q(13)/3), ("The area is $1 + 2 + 1 = 4$", A(c_, 0, 2*pi), 4), (r"= 4 - \frac{8}{3} = \frac{4}{3}$.", A(lambda y: y*y - 2*y, 0, 2), q(4)/3), ("= 20 + 5 = 25$", A(lambda t: 20 - 10*t, 0, 3), 25),
        ("**two thirds** of the box", A(lambda x: k*hh*hh - k*x*x, -hh, hh)/(2*hh*k*hh*hh), q(2)/3), (r"\frac{\pi r^2}{3} - \frac{\sqrt{3}\,r^2}{4}$. That is about $0.61r^2$", cap/4, pi/3 - rt(3)/4), ("$0.61r^2$, a fifth", round(float(cap/4), 2), q("0.61")), ("a fifth of the disc", round(float(cap/(4*pi)), 1), q("0.2")),
        (r"= \frac{8a^2}{3}", 2*A(lambda x: R0(4*a_*x), 0, a_), 8*a_**2/3), (r"= \frac{27}{2} - 9 = \frac{9}{2}", between(lambda x: x*x - 5*x, lambda x: -2*x, 0, 3), q(9)/2), (r"\frac{5}{12} + \frac{8}{3} = \frac{37}{12}", between(lambda x: x**3 - x*x, lambda x: 2*x, -1, 2), q(37)/12),
        (r"\frac{10}{3} + \frac{7}{6} = \frac{9}{2}$.", between(lambda y: y*y, lambda y: y + 2, -1, 2), q(9)/2), ("The area is $7$.", poly((-1, 2), (1, 5), (3, 1)), 7), (r"\frac{3}{\log_e 2} + 8$", A(lambda x: min(2**x, 6 - x), 0, 6, 2), 3/ln(2) + 8),
        ("= 2(8 - 4) = 8", between(lambda x: 3 - abs(x), lambda x: abs(x) - 1, -2, 2, 0), 8), (r"\frac{2 \times 64}{6} = \frac{64}{3}", between(lambda x: 2*x*x - 3*x, lambda x: x + 6, -1, 3), q(64)/3), (r"\frac{1}{3} \times 5 = \frac{10}{3}", A(lambda x: 5*s_(3*x), 0, pi/3), q(10)/3),
        ("Same strips, same area: $\\pi$", region(lambda x, y: 2*x*x - 2*x*y + y*y <= 1, -1, 1, -1.5, 1.5, 700), "3e-3", pi), (r"= \frac{32}{3} - 8 = \frac{8}{3}", A(lambda x: R0(x)*(2 - R0(x)), 0, 4), q(8)/3), ("= 20 - (4 + 2) = 14", A(lambda y: root(lambda x: x**3 + x - y, 1), 0, 10), 14),
        (r"\sqrt[3]{4} \approx 1.59", root(lambda c: 2*c**3 - 8, 1.5), mp.cbrt(4)), (r"\frac{m^3}{6} = \frac{4}{3}$, so $m = 2$", between(lambda x: x*x, lambda x: 2*x, 0, 2), q(4)/3), (r"5 \times \frac{1}{2} = \frac{5}{2}", sum(A(lambda x: x - n, n, n + 1) for n in range(5)), q(5)/2),
        (r"\frac{11}{6} + \frac{13}{6} = \frac{17}{2}", between(folded, lambda x: x, 0, 5, 4), q(17)/2), (r"= \frac{9\pi}{2} + 3 \approx 17.1", 2*A(lambda x: min(R0(3*x), R0(18 - x*x)), 0, rt(18), 3), 9*pi/2 + 3), (r"about $30\%$", round(float((9*pi/2 + 3)/(18*pi)), 1), q("0.3")),
        (r"2 + \frac{\pi}{3} - \sqrt{3} \approx 1.32", A(H, 0, pi), 2 + pi/3 - rt(3)), (r"So $t = \frac{9}{2}$", best[1], q(9)/2), (r"\frac{27\sqrt{2}}{2} - 18 \approx 1.09", best[0], 27*rt(2)/2 - 18), (r"\times 9 = \frac{9}{4}$.", rootset, q(9)/4), (r"\right)\,dx = \frac{3}{4}$. Twice", A(lambda x: 2*x - x/2, 0, 1), q(3)/4), ("the line would be $1$", 2*A(lambda x: x, 0, 1), 1), (r"\approx 59.8", A(lambda y: 2*rt(y*y + 9), -4, 4), 40 + 18*ln(3))]


def kurve(top):
    """T4 Q3: the area under y = top above the curve of the points whose two tangents to y = x^2 enclose 16/3 with it. The height b of such a point over a is searched for."""
    def region_(a, b): d = rt(a*a - b); s, t = a - d, a + d; return A(lambda x: x*x - max(2*s*x - s*s, 2*t*x - t*t), s, t, a)
    low = lambda a: root(lambda b: region_(a, b) - q(16)/3, a*a - 3)
    B = [low(q(x)) for x in (-1, 0, 2)]; c = B[1]; ok(all(equal(low(q(x)), x*x + c, 1e-8) for x in (-3, -1, 1, 2, 5)), "T4 Q3: the curve"); return A(lambda x: top - x*x - c, -rt(top - c), rt(top - c))
def tests(T):
    G = lambda l, n: T[l - 1]["q"][n - 1]; K, O = {}, {}
    K[1, 1] = A(lambda x: 2 + x*(4 - x)/4, 0, 4); P = root(lambda p: p - (12 - p) - 6, 8); K[1, 2] = 12 - P; K[1, 3] = A(lambda y: 4 - R0(y), 0, 9); O[1, 4] = A(lambda x: 6/(x + 1)**2, 0, 2); K[1, 5] = 2*root(lambda b: 32*A(lambda t: b*s_(t)**2, 0, pi/2) - 24*pi, 2)
    K[1, 6] = A(lambda x: (x - 2)**3, 0, 4, 2); O[1, 7] = A(lambda x: 2*c_(x) - 1, 0, pi/2); O[1, 8] = between(lambda x: 6/x, lambda x: (8 - x)/2, 2, 6); K[1, 10] = A(lambda t: 3 - R0(t), 0, 16)
    K[2, 1] = A(lambda x: x*x*(12 - x)/72, 0, 12)/2; K[2, 2] = between(abs, lambda x: (x + 6)/2, -2, 6, 0); K[2, 3] = A(lambda x: min(mp.cbrt(x), 10 - x), 0, 10, 8); O[2, 4] = A(lambda x: min(R0(x), 8/x) if x else q(0), 0, 4*mp.e, 4); O[2, 5] = between(lambda x: 2**abs(x), lambda x: q(8), -3, 3, 0)
    w = A(lambda x: 1/x, 2, 54)/3; K[2, 6] = root(lambda p: A(lambda x: 1/x, 2, p) - w, 5) + root(lambda p: A(lambda x: 1/x, 2, p) - 2*w, 17); O[2, 8] = 3 + A(lambda x: 3 - ln(x)/ln(2), 1, 8); K[2, 9] = A(lambda x: c_(x) - c_(x)**3, 0, pi); O[2, 10] = A(lambda y: 5*y - y*y - 4, 1, 4)
    top = root(lambda x: g.slope(lambda z: ln(z)/z, x), 2.5); O[3, 1] = A(lambda x: ln(x)/x - (x - 1)/(top - 1)*ln(top)/top, 1, top); O[3, 2] = A(lambda x: R0(6*x - x*x) - x/rt(3), 0, 4.5); K[3, 3] = root(lambda c: A(lambda x: x*x - 6*x + c, 3 - rt(9 - c), 3 + rt(9 - c)) - q(4)/3, 7.5); K[3, 4] = sum(A(lambda x: x*x - n*n, n, n + 1) for n in range(3))
    O[3, 5] = A(lambda y: root(lambda x: x + s_(pi*x/2) - y, .5), 0, 2); O[3, 6] = between(lambda x: R0(abs(x)), lambda x: 6 - abs(x), -4, 4, 0); O[3, 7] = 4*A(lambda x: min(3*x/4, 3*R0(1 - x*x/16)), 0, 4, 2*rt(2)); O[3, 8] = A(lambda x: ln(x) - 1, 1, e_(2))
    ok(equal(A(lambda t: 4*R0(t) - 2*t, 0, 4), A(lambda t: 4*R0(t) - 2*t, 4, q(64)/9)), "T3 Q10"); O[3, 10] = q(64)/9
    # Level 4
    K[4, 2] = A(lambda t: 2/(1 + s_(t))**2, 0, pi); K[4, 3] = kurve(5)
    O[4, 4] = region(lambda x, y: (y - x*x)**2 <= 9 - x*x, -3, 3, -3.5, 9.5, 900); ys = [t for j in range(20001) for t in ((9*c_(pi*j/20000)**2 + 3*s_(pi*j/20000)), (9*c_(pi*j/20000)**2 - 3*s_(pi*j/20000)))]; K[4, 5] = 6*(max(ys) - min(ys))
    sg = lambda r: sum(quad(lambda x: s_(pi*x), [n, n + 1])*r**n for n in range(60)); T_ = lambda r: sum(A(lambda x: s_(pi*x), n, n + 1)*r**n for n in range(60)); ratio = root(lambda r: T_(r) - 3*sg(r), .45); O[4, 7] = T_(ratio); W = lambda t: A(lambda x: x*e_(-x), t, t + 1); u, v = q(0), q(3)
    for _ in range(45): m1, m2 = u + (v - u)/3, v - (v - u)/3; (u, v) = (m1, v) if W(m1) < W(m2) else (u, m2)
    O[4, 8] = u; O[4, 9] = 2*A(lambda y: rt(16 + y*y) - 5*y/3, 0, 3); L = lambda m: A(lambda x: x**3 - 6*x*x + 9*x - 2 - m*(x - 2), 2 - rt(m + 3), 2 + rt(m + 3), 2); K[4, 10] = root(lambda m: L(m) - 18, 2.5)
    for (l, n), x in K.items(): ok(abs(G(l, n)["n"] - x) <= max(G(l, n).get("tol", 0), 2e-5), f"T{l} Q{n}: {G(l, n)['n']}, recomputed {mp.nstr(x, 8)}")
    for (l, n), x in O.items():
        tol = 4e-3 if (l, n) == (4, 4) else 1e-5; v = [ev(re.sub(r"\\text\{[^}]*\}|t = ", "", re.search(r"\$([^$]+)\$", o)[1]))[0] for o in G(l, n)["o"]]; good = [i for i, y in enumerate(v) if equal(y, x, tol)]; ok(good == [0] and len({mp.nstr(y, 8) for y in v}) == 4, f"T{l} Q{n}: options {[mp.nstr(y, 6) for y in v]}, recomputed {mp.nstr(x, 8)}")
    many(G); kinds = set(K) | set(O) | set(MANY); ok(kinds == {(l, n) for l in range(1, 5) for n in range(1, 11)} and len(K) + len(O) + len(MANY) == 40, f"not covered: {kinds}")
MANY = {(1, 9), (2, 7), (3, 9), (4, 1), (4, 6)}
def many(G):
    """Tick-all questions: decide each statement, found by a word that only it contains."""
    def judge(l, n, table):
        x = G(l, n); truth = []
        for o in x["o"]: hit = [v for w, v in table if w in o]; ok(len(hit) == 1, f"T{l} Q{n}: {o} matches {len(hit)}"); truth.append(bool(hit[0]))
        ok(truth == [i < x["m"] for i in range(4)], f"T{l} Q{n}: {truth}, m = {x['m']}")
    plain = lambda F, a, b: equal(quad(F, [q(a), q(b)]), A(F, a, b), 1e-7)
    judge(1, 9, [("e^x", plain(lambda x: e_(x) - 1, 0, 2)), (r"\sin", plain(s_, pi/6, 5*pi/6)), ("x^2", plain(lambda x: x*x - 2*x, 1, 3)), (r"\cos", plain(c_, 0, 2*pi/3))])
    f = lambda x: 3*x*x - x**3; over, under = A(f, 0, 3), A(f, 3, 4); num = lambda l, n, w: ev(re.findall(r"\$([^$]+)\$", next(o for o in G(l, n)["o"] if w in o))[-1])[0]
    judge(2, 7, [(r"\int_0^4 f(x)\,dx = 0", abs(quad(f, [0, 4])) < 1e-9), ("total area", equal(over + under, num(2, 7, "total area"))), ("equal areas", equal(over, under)), ("smaller than $4$", under < 4)])
    R = between(lambda x: x*x, lambda x: q(9), -3, 3); low = lambda H: A(lambda x: H - x*x, -rt(H), rt(H)); tri = A(lambda x: x*x - 6*abs(x) + 9, -3, 3, 0)
    judge(3, 9, [("The area of $R$ is", equal(R, num(3, 9, "The area of $R$ is"))), ("y = 1", equal(low(q(1))/R, q(1)/27)), ("tangents", equal(tri, R/2)), ("halves", equal(low(q(9)/2), R/2))])
    def S(m): d = rt(m*m - 4*m + 12); x, y = (m - d)/2, (m + d)/2; return between(lambda x: x*x, lambda x: m*(x - 1) + 3, x, y), (x + y)/2
    best = min((S(q(j)/10)[0], q(j)/10) for j in range(-20, 61))
    judge(4, 1, [("least possible", equal(best[0], num(4, 1, "least possible"))), ("midpoint", equal(S(best[1])[1], 1)), ("m = 0", equal(S(q(0))[0], S(q(4))[0])), ("horizontal", best[1] == 0)])
    lo, hi_ = q(1)/2, q(11)/6; half = lambda x: x*hi_/lo if x <= lo else hi_ + (x - lo)*(3 - hi_)/(3 - lo); F = lambda x: half(x) if x <= 3 else 6 - half(6 - x)        # one such f, with a bend at 1/2
    gi = lambda y: y*lo/hi_ if y <= hi_ else lo + (y - hi_)*(3 - lo)/(3 - hi_); ok(all(F(q(j)/50) < F(q(j + 1)/50) and F(q(j)/50) >= q(j)/50 - 1e-9 for j in range(150)) and equal(F(q(1)) + F(q(5)), 6) and all(equal(gi(F(q(j)/7)), q(j)/7) for j in range(1, 21)), "T4 Q6: the sample f")
    I = quad(F, [0, lo, 3]); J = quad(F, [3, 6 - lo, 6]); mid = quad(gi, [0, hi_, 3]); ok(equal(I - q(9)/2, 2), "T4 Q6: the area 2")
    judge(4, 6, [(r"\int_0^6", equal(I + J, 18)), ("g(x)\\,dx", equal(mid, q(5)/2, 1e-5)), ("total area", equal(2*(I - mid), 8)), (r"\int_3^6", equal(I, J))])


OPEN = 676      # steps that do not hold for all letters: equations of curves, equations to solve, namings (each read by hand)
def all_checks():
    opened, n = h.page(NOTES, TESTS)
    if "--open" in sys.argv: print("\n".join(" | ".join(map(str, x)) for x in opened))
    ok(len(opened) == OPEN, f"{len(opened)} open steps, expected {OPEN}: read them with --open"); B, W = blocks(), notes_answers()
    ok({k: set(v) for k, v in B.items()} == {k: set(v) for k, v in W.items()}, "questions without a recomputation")
    for s in W:
        for k, w in W[s].items(): check(f"{s} Q{k}", B[s][k], answer_line(B[s][k]), w)
    for text, got, *want in examples():
        ok(NOTES.count(text) >= 1, f"not on the page: {text}"); tol, want = (float(want[0]), want[1]) if len(want) == 2 else (1e-6, want[0]); ok(equal(q(got), q(want), tol), f"{text}: recomputed {got}")
    tests(TESTS); return n
def planted_test(k):
    """Swap or change one key; -> its name if nobody notices."""
    l, n = divmod(k, 10); T = json.loads(json.dumps(TESTS)); x = T[l]["q"][n]
    if "n" in x: x["n"] += .05
    else: x["o"][0], x["o"][-1] = x["o"][-1], x["o"][0]
    try: tests(T)
    except (AssertionError, *BAD): return None
    return f"T{l+1} Q{n+1}"
def plant():
    bad, tried = [], 0; B, W = blocks(), notes_answers(); N = re.compile(r"(?<![\d_^.])\d+(?!\.)")
    def attempt(what, f, *x):
        nonlocal tried; tried += 1
        try: f(*x)
        except (AssertionError, *BAD): return
        bad.append(what)
    for s in W:
        for k, w in W[s].items():
            line = answer_line(B[s][k])
            for z in N.finditer(line): attempt(f"{s} Q{k}: {line}", check, "", B[s][k], line[:z.start()] + str(int(z[0]) + 1) + line[z.end():], w)
            if line.startswith("("): 
                for z in set("ABCD") - {line[1]}: attempt(f"{s} Q{k}", check, "", B[s][k], f"({z})", w)
    with multiprocessing.Pool(max(1, (os.cpu_count() or 2)//2)) as pool: bad += [x for x in pool.imap_unordered(planted_test, range(40)) if x]; tried += 40
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    random.seed(8); n = all_checks(); print(f"class12_math_8: {g.checks} checks passed ({n} chains read from the page)")
    if "--plant" in sys.argv: plant()
