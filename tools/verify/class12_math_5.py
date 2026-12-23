"""Recompute the answers in class 12 Maths Ch 5, Continuity and Differentiability (notes and tests).

    .venv/bin/python tools/verify/class12_math_5.py        (add --plant to prove that wrong answers are caught; --open lists the open steps)

The engine is that of class11_math_12: every chain "a = b -> c" on the page is evaluated with random numbers, limits and derivatives numerically.
Here: the functions and equations are read from the questions, differentiated numerically (implicit ones by solving for y close to the point, curves
from their parameter), and compared with the printed answers. Breaks and corners are found from the function itself. The test keys are recomputed.
"""
import json, os, random, re, sys
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class11_math_12 as g
from class11_math_12 import ok, equal, limit as L, slope, ev, EPS, BAD, pi, chains, cut, run, pieces, answer_line, body, section, roman, compare, split
OPEN = 661           # namings, conditions, equations to solve; read by hand
f = lambda p: os.path.join(g.ROOT, "content/class12", p)
NOTES = open(f("math/5.continuity-and-differentiability.md"), encoding="utf-8").read(); TESTS = json.load(open(f("tests/5.continuity-and-differentiability.json"), encoding="utf-8"))["tests"]
q, fl, s_, c_, t_, e_, ln, rt, at = mp.mpf, mp.floor, mp.sin, mp.cos, mp.tan, mp.exp, mp.log, mp.sqrt, mp.atan
SEC = ["5.1", "5.2", "5.3", "5.4", "5.5", "5.6", "5.7", "5.8", "5.9", "5.10", "J"]
def blocks(): return {h: split(section(NOTES, "### Check yourself", n).replace(". (Advanced)**", ".**")) for n, h in enumerate(SEC)} | {k: split(section(NOTES, f"### {k}. ", 0)) for k in "ABCDEFGH"}


# ---------------------------------------------------------------- numerical tools
def breaks(F, pts):
    """Points where left limit, right limit and value are not all the same."""
    out = []
    for a in map(q, pts):
        try: same = equal(L(F, a, 1), F(a), 1e-9) and equal(L(F, a, -1), F(a), 1e-9)
        except (ZeroDivisionError, ValueError): same = False
        if not same: out.append(a)
    return out
def sides(F, a): a = q(a); return (F(a) - F(a - EPS))/EPS, (F(a + EPS) - F(a))/EPS
def corners(F, pts): return [a for a in map(q, pts) if not equal(*sides(F, a), 1e-8)]
def second(F, x, h=mp.mpf(10)**-12): return (F(x + h) - 2*F(x) + F(x - h))/h**2
def E(s, **r): return ev(s, {(r"\theta" if k == "th" else k): q(v) for k, v in r.items()} | {k: q(v) for k, v in CONST.items()})[0]
CONST = dict(a="1.7", b="0.6", c="1.1", d="0.3")
def forms(t): return re.findall(r"\$([^$]+)\$", t)
def one(s, printed, lo, hi, what, order=1):
    """Is the derivative of s the printed expression, at random x between lo and hi?"""
    for _ in range(3):
        x = q(random.uniform(lo, hi)); F = lambda z: E(s, x=z); v = slope(F, x) if order == 1 else second(F, x); ok(equal(v, E(printed, x=x), 1e-9), f"{what}: {printed}")
def implicit(eq, printed, x0, y0, what):
    a, b = eq.split("="); G = lambda x, y: E(a, x=x, y=y) - E(b, x=x, y=y); x0 = q(x0); y = mp.findroot(lambda y: G(x0, y), q(y0)); gx, gy = slope(lambda z: G(z, y), x0), slope(lambda z: G(x0, z), y)
    ok(equal(-gx/gy, E(printed, x=x0, y=y), 1e-9), f"{what}: {printed}")
def curve(X, Y, printed, what, order=1, lo=.3, hi=.7):
    for _ in range(3):
        t = q(random.uniform(lo, hi)); x, y = (lambda u: E(X, t=u, th=u)), (lambda u: E(Y, t=u, th=u)); m = lambda u: slope(y, u)/slope(x, u); v = m(t) if order == 1 else (m(t + q(10)**-12) - m(t - q(10)**-12))/(2*q(10)**-12)/slope(x, t); ok(equal(v, E(printed, t=t, th=t), 1e-9), f"{what}: {printed}")
def rhs(s): return s.split("=", 1)[1]


# ranges of x that the questions allow (standard: 0.2 to 1.3)
RANGE = {("B", 7): (.2, 1.2), ("5.7", 2): (1.3, 3), ("D", 8): (1.3, 3), ("D", 9): (1.3, 3), ("D", 5): (-1, .4), ("E", 1): (.1, .5), ("E", 2): (5.2, 8), ("E", 3): (1.3, 3), ("E", 7): (1.3, 3), ("E", 8): (.1, .9), ("E", 10): (1.2, 1.5), ("G", 9): (1.3, 3), ("H", 4): (.1, .9), ("H", 9): (.9, 2.2), ("H", 11): (3.9, 4.3), ("H", 7): (1.3, 3), ("D", 2): (.1, .9)}
IMPL = {("C", k): p for k, p in {1: (.7, .5), 2: (.7, .5), 3: (-1.3, .9), 4: (.7, .4), 5: (2, 8), 6: (1.5, 3), 8: (.7, .7)}.items()} | {("C", 7): (.6, .4), ("E", 12): (.4, 1.3), ("E", 13): (2.2, 3.5), ("E", 14): (.7, .9), ("E", 15): (1.6, .9), ("5.5", 2): (.7, .4)}
def wants():
    W = {}
    W["5.1"] = {1: "yes", 2: [L(lambda x: s_(4*x)/x, 0)], 3: "no"}; F = lambda x: x*x + 1 if x < 2 else 3*x - 1; ok(not breaks(F, [2]), "5.1 Q1"); F = lambda x: abs(x - 1)/(x - 1); ok(not equal(L(F, 1, 1), L(F, 1, -1)), "5.1 Q3")
    F = lambda x: (x*x - 1)/(x - 1) if x < 1 else 3 if x == 1 else 3 - x; ok(breaks(F, [0, 1, 2, 3]) == [1], "5.2 Q1"); W["5.2"] = {1: "$x = 1$ only", 2: [2*c_(+pi)/pi**2], 3: "yes", 4: r"at all real $x$ except $x = n\pi + \frac{\pi}{4}$, $n \in \mathbb{Z}$"}
    ok(not breaks(lambda x: x*x*c_(1/x) if x else q(0), [0]), "5.2 Q3"); ok(all(equal(s_(n*pi + pi/4), c_(n*pi + pi/4)) for n in range(-3, 4)), "5.2 Q4")
    ok(equal(slope(lambda x: x*abs(x), 0), 0, 1e-15), "5.3 Q1"); F = lambda x: 3 - x if x < 1 else 2*x*x; ok(not breaks(F, [1]) and corners(F, [1]) == [1], "5.3 Q2"); F = lambda x: 2*x*x + 5 if x < 2 else 8*x - 3; ok(not breaks(F, [2]) and not corners(F, [2]), "5.3 Q3"); W["5.3"] = {1: "yes, and $f'(0) = 0$", 3: [2, 5]}
    W["5.4"] = {1: "pair", 2: "diff", 3: [slope(lambda x: 1/(5 - 3*(x - 2)), 2), slope(lambda x: (5 - 3*(x - 2))**2, 2)]}; W["5.5"] = {1: "folium", 2: "impl"}; W["5.6"] = {1: "pair", 2: "diff", 3: "branch"}; W["5.7"] = {1: "diff", 2: "diff", 3: "diff"}
    W["5.8"] = {1: "diff", 2: "own", 3: "diff"}; W["5.9"] = {1: "level", 2: "own"}; W["5.10"] = {2: "own"}
    J = {1: "$k = \\frac{1}{2}$", 3: "at $x = 1$ and $x = 3$", 4: "$a = \\frac{3}{2}$, $b = \\frac{7}{2}$", 5: "diff", 11: "between $-1$ and $11$ (both possible)"}; ok(equal(L(lambda x: ln(1 + 3*x)/(e_(x/2) - 1), 0), 6), "J Q1")
    F = lambda x: fl(3*s_(x)); pts = [mp.asin(q(1)/3), mp.asin(q(2)/3), pi/2]; pts += [pi - pts[0], pi - pts[1]]; near = lambda a: equal(F(a + EPS), F(a - EPS)) and equal(F(a + EPS), mp.nint(3*s_(a)) if equal(3*s_(a), mp.nint(3*s_(a)), 1e-20) else F(a)); J[2] = [sum(not near(a) for a in pts)]
    F = lambda x: max(4*x, x*x + 3); ok(corners(F, [-1, 0, 1, 2, 3, 4]) == [1, 3], "J Q3"); F = lambda x: q("1.5")*e_(2*x) + q("3.5") if x <= 0 else 3*s_(x) + 5; ok(not breaks(F, [0]) and not corners(F, [0]), "J Q4")
    J[6] = [slope(lambda x: x**ln(x), +mp.e)]; X, Y = (lambda t: e_(t)*c_(t)), (lambda t: e_(t)*s_(t)); m = lambda t: slope(Y, t)/slope(X, t); J[7] = [(m(q(10)**-12) - m(-q(10)**-12))/(2*q(10)**-12)/slope(X, q(0))]
    inv = lambda y: mp.findroot(lambda x: x**5 + x**3 + x - y, 1); J[8] = [slope(inv, q(3)), second(inv, q(3))]; J[9] = [L(lambda x: (x - at(x))/(x - s_(x)), 0)]; J[13] = [L(lambda x: x**s_(x), 0, 1)]
    F = lambda x: x*x + 3*x + 1; ok(equal(F(q("1.3") + q(".4")), F(q("1.3")) + F(q(".4")) + 2*q("1.3")*q(".4") - 1) and equal(slope(F, q(0)), 3), "J Q14"); J[14] = [F(2)]; h = lambda x: e_(x) + x**3 - 5; ok(h(q(1)) < 0 < h(q(2)), "J Q10"); ok(2 - 3 == -1 and 2 + 9 == 11, "J Q11"); W["J"] = J
    none, no = "none", "no"; P = [i/q(2) for i in range(-12, 25)]
    pw = {6: (lambda x: 2*x + 3 if x <= 2 else 2*x - 3, [2], "$x = 2$"), 7: (lambda x: abs(x) + 3 if x <= -3 else -2*x if x < 3 else 6*x + 2, [3], "$x = 3$"), 8: (lambda x: abs(x)/x if x else q(0), [0], "$x = 0$"), 9: (lambda x: x/abs(x) if x < 0 else q(-1), [], none), 10: (lambda x: x + 1 if x >= 1 else x*x + 1, [], none),
          11: (lambda x: x**3 - 3 if x <= 2 else x*x + 1, [], none), 12: (lambda x: x**10 - 1 if x <= 1 else x*x, [1], "$x = 1$"), 13: (lambda x: x + 5 if x <= 1 else x - 5, [1], "no, it is discontinuous at $x = 1$"), 14: (lambda x: q(3) if x <= 1 else q(4) if x < 3 else q(5), [1, 3], "discontinuous at $x = 1$ and $x = 3$, continuous elsewhere on $[0, 10]$"),
          15: (lambda x: 2*x if x < 0 else q(0) if x <= 1 else 4*x, [1], "discontinuous only at $x = 1$"), 16: (lambda x: q(-2) if x <= -1 else 2*x if x <= 1 else q(2), [], "continuous everywhere"), 23: (lambda x: s_(x)/x if x < 0 else x + 1, [], none), 24: (lambda x: x*x*s_(1/x) if x else q(0), [], "yes, for all real $x$"),
          25: (lambda x: s_(x) - c_(x) if x else q(-1), [], "yes, for all real $x$"), 33: (lambda x: s_(abs(x)), [], "yes"), 34: (lambda x: abs(x) - abs(x + 1), [], none), 5: (lambda x: x if x <= 1 else q(5), [1], "yes; no; yes"), 2: (lambda x: 2*x*x - 1, [], "yes"), 20: (lambda x: x*x - s_(x) + 5, [], "yes")}
    A = {}
    for k, (F, bad, line) in pw.items(): ok(breaks(F, P) == bad, f"A{k}: {breaks(F, P)}"); A[k] = line
    A |= {3: "all four are continuous functions, (b) and (c) on their domains", 17: r"$a = b + \frac{2}{3}$", 18: r"for no $\lambda$; at $x = 1$ it is continuous for every $\lambda$", 21: "all three are continuous everywhere", 22: r"cosine: all real $x$; cosecant and cotangent: all except $x = n\pi$; secant: all except $x = (2n + 1)\frac{\pi}{2}$, with $n \in \mathbb{Z}$"}
    ok(equal(3*(q(".4") + q(2)/3) + 1, 3*q(".4") + 3), "A17"); A[26] = [3/L(lambda x: c_(x)/(pi - 2*x), pi/2)]; A[27] = [q(3)/4]; A[28] = [(c_(+pi) - 1)/pi]; A[29] = [q(15 - 5 - 1)/5]; A[30] = [q(21 - 5)/8, 5 - 2*q(21 - 5)/8]; W["A"] = A
    W["B"] = {k: "diff" for k in range(1, 9)}; W["C"] = {k: "impl" for k in range(1, 9)} | {9: "two"} | {k: "diff" for k in range(10, 16)}; W["D"] = {k: "diff" for k in range(1, 11)}; W["D"][6] = "sum"
    W["E"] = {k: "diff" for k in range(1, 12)} | {k: "impl" for k in (12, 13, 14, 15)} | {16: "own", 17: "own"}; W["F"] = {k: "curve" for k in range(1, 11)}; W["G"] = {k: "diff2" for k in range(1, 11)} | {12: "own"}
    W["H"] = {k: "diff" for k in range(1, 12)} | {12: "curve", 13: "diff", 17: "curve2", 18: "$f''(x) = 6|x|$", 19: r"$\cos(A + B) = \cos A\cos B - \sin A\sin B$", 20: "yes, for example $|x - 1| + |x - 2|$"}; return W
def check(h, k, t, line, want):
    what = f"{h} Q{k}"; b = body(t); F, P = forms(b), forms(line)
    if want in ("diff", "diff2"):
        s = next(z for z in F if "dy" not in z); s = rhs(s) if s.startswith("y =") else s; lo, hi = RANGE.get((h, k), (.2, 1.3)); m = [z for z in F if re.search(r"<.*<|\\le.*\\le", z) and "x" in z]
        if m and (h, k) not in RANGE: lo, hi = [float(E(z.strip())) for z in re.split(r"<|\\le\s", m[0])[::2]]; lo, hi = lo + .02*(hi - lo), hi - .02*(hi - lo)
        one(s, P[0], lo, hi, what, 1 if want == "diff" else 2)
        for z in P[1:]: ok(z.strip() in (r"x \ne n\pi", r"n \in \mathbb{Z}", "-1 < x < 1", r"\cos e^x > 0", "x < 1"), f"{what}: {z}")
    elif want == "pair":
        X = [z for z in F if re.search(r"\\(sin|cos|tan)", z)][:2]; ok(len(P) == 2, what); one(X[0], P[0], .2, .9, what); one(X[1], P[1], .2, .9, what)
    elif want == "impl": eq = next(z for z in F if "=" in z).replace("K", "1.1"); eq = eq.replace("= 1", "= 1.8") if (h, k) == ("E", 12) else eq; x0, y0 = IMPL.get((h, k), (.6, 1.1)); implicit(eq, P[0].split("}{dx} =")[-1], x0, y0, what)
    elif want in ("curve", "curve2"): X, Y = [rhs(next(z for z in F if z.startswith(c + " ="))) for c in "xy"]; curve(X, Y, P[0], what, 1 if want == "curve" else 2); ok(P[1:] in ([], [r"t \ne 0"], [r"t \ne 0", r"\cos t \ne 0"]), what)
    elif want == "folium": implicit(F[1], rhs(P[0]), 3, 3.1, what); implicit(F[1], P[1], 3, 3.1, what)
    elif want == "branch": s = rhs(F[0]); one(s, P[0], .1, .9, what); one(s, P[2], -.9, -.1, what); ok(P[1::2] == ["0 < x < 1", "-1 < x < 0"], what)
    elif want == "two": s = rhs(F[1]); one(s, P[0], -.9, .9, what); one(s, P[2], 1.1, 4, what); one(s, P[2], -4, -1.1, what); ok(P[1] == "-1 < x < 1" and P[3:] == ["x < -1", "x > 1"], what)
    elif want == "level":
        X, Y = [rhs(next(z for z in F if z.startswith(c + " ="))) for c in "xy"]; curve(X, Y, rhs(P[0]), what); got = {tuple(map(int, z.strip("()").split(","))) for z in P[1:]}; ok(got == {(int(E(X, t=t)), int(E(Y, t=t))) for t in (-1, 1)} and all(equal(slope(lambda u: E(Y, t=u), q(t)), 0, 1e-20) for t in (-1, 1)), what)
    elif want == "sum": s = "+".join(f"e^{{x^{i}}}" for i in range(1, 6)); one(s, P[0], .2, 1.1, what)
    elif want == "own":
        if h == "5.8": one(r"\frac{2x}{\log_e x}", P[0], 1.3, 3, what); x = q(2); ok(equal(x**(2*x/ln(x)), e_(2*x)), what)
        elif h == "5.9": x = q(".7"); ok(equal(slope(at, x)/slope(lambda z: ln(1 + z*z), x), E(P[0], x=x)), what)
        elif h == "5.10": x = q(3); y = lambda z: rt(z*z - 4); ok(equal(second(y, x), E(P[0], y=y(x)), 1e-9), what)
        elif h == "G": x = q(".4"); ok(equal(second(mp.acos, x), E(P[0], y=mp.acos(x)), 1e-9), what)
        elif k == 16: s = rhs(F[1]); one(s, rhs(P[0]), .2, 1.3, what); ok(P[1] == r"x \ne -1" and equal(slope(lambda z: E(s, x=z), q(1)), E(P[2].split("=")[-1]), 1e-9), what)
        elif k == 17: one(F[0], P[0], .2, 1.3, what)
    else: compare(line, want, what)
def answers():
    B, W = blocks(), wants(); ok([len(B[k]) for k in "ABCDEFGH"] == [34, 10, 15, 10, 18, 11, 17, 22], "137 end questions"); ok(sum(len(B[h]) for h in SEC) == 42, "42 check-yourself questions")
    for h in B:
        have = {k for k in B[h] if "**Answer:**" in B[h][k]}; ok(have == set(W[h]), f"{h}: {have ^ set(W[h])}")
        for k in W[h]: check(h, k, B[h][k], answer_line(B[h][k]), W[h][k])
def facts():
    """The questions that ask for a proof: is the statement true? And the harder examples in the notes."""
    x = q(".7"); D = lambda F: (F(x), slope(F, x), second(F, x))
    ok(corners(lambda z: abs(z - 1), [0, 1, 2]) == [1], "B9"); ok(breaks(fl, [.5, 1, 1.5, 2, 2.5]) == [1, 2], "B10")
    for F, lhs in ((lambda z: 5*c_(z) - 3*s_(z), lambda y, m, n: n + y), (lambda z: 3*c_(ln(z)) + 4*s_(ln(z)), lambda y, m, n: x*x*n + x*m + y), (lambda z: 2*e_(3*z) + 5*e_(-z), lambda y, m, n: n - 2*m - 3*y), (lambda z: 500*e_(7*z) + 600*e_(-7*z), lambda y, m, n: n - 49*y), (lambda z: -ln(z + 1), lambda y, m, n: n - m*m),
                   (lambda z: at(z)**2, lambda y, m, n: (x*x + 1)**2*n + 2*x*(x*x + 1)*m - 2), (lambda z: e_(q("1.3")*mp.acos(z)), lambda y, m, n: (1 - x*x)*n - x*m - q("1.69")*y), (lambda z: z*c_(z), lambda y, m, n: n + y + 2*s_(x))): ok(equal(lhs(*D(F)) + 1, 1, 1e-9), "a proof in G, H or 5.10")
    y = lambda z: -z/(1 + z); ok(all(equal(z*rt(1 + y(z)) + y(z)*rt(1 + z) + 1, 1) and equal(slope(y, z), -1/(1 + z)**2) for z in (q("-.6"), q(".4"))), "H14")
    for u in (1, -1): y = lambda z: 2 + u*rt(9 - (z - 1)**2); _, m, n = D(y); ok(equal((1 + m*m)**1.5/n, -3*u), "H15")
    a = q("1.2"); X = lambda y: c_(y)/c_(a + y); y0 = q("2.5"); ok(equal(1/slope(X, y0), c_(a + y0)**2/s_(a)), "H16"); ok(all(equal(second(lambda z: abs(z)**3, q(z), q(10)**-20) + 1, 6*abs(q(z)) + 1, 1e-9) for z in (-1.5, 0, .8)), "H18"); ok(corners(lambda z: abs(z - 1) + abs(z - 2), [0, 1, 1.5, 2, 3]) == [1, 2], "H20")
    M = lambda r: mp.det(mp.matrix([r, [2, -1, 3], [1, 4, -2]])); fs = (s_, e_, lambda z: z**3); ok(equal(slope(lambda z: M([F(z) for F in fs]), x), M([slope(F, x) for F in fs])), "H21"); t = q(".3"); A = q("1.7"); X, Y = (lambda t: rt(A**mp.asin(t))), (lambda t: rt(A**mp.acos(t))); ok(equal(slope(Y, t)/slope(X, t), -Y(t)/X(t)), "F11")
    ok(all((q(i)/20)**(q(j)/20) + (q(j)/20)**(q(i)/20) > 1 for i in range(1, 60) for j in range(1, 60)), "E12: more than 1")
    F = lambda x: abs(x*x - 4) - 4*abs(x - 2); ok(corners(F, [-3, -2, 0, 2, 3]) == [-2], "WE2"); t = lambda x: (x - fl(x)) if x != fl(x) else q(0)
    for n in (1, 2, 3): F = lambda x: t(x)**n*(1 - t(x))**n; ok(not breaks(F, [-1, 0, 1]) and corners(F, [-1, 0, 1]) == ([-1, 0, 1] if n == 1 else []), "WE floor")
    for F, w in ((lambda x: x*x*s_(1/x) if x else q(0), 0), (lambda x: x*x*abs(x), 0)): ok(equal(slope(F, 0) + 1, 1), "J3")


# ---------------------------------------------------------------- tests
def tests(Q):
    get = lambda l, n: Q[l - 1]["q"][n - 1]; K = {}
    K[1, 1] = L(lambda x: (x*x + 2*x - 15)/(x - 3), 3); y = lambda x: (-x*x + rt(x**4 + 48))/2; ok(equal(y(q(2)), 2), "T1 Q5"); K[1, 5] = slope(y, q(2)); K[1, 6] = slope(lambda x: (x*x + 1)*e_(3*x), q(0)); K[1, 8] = slope(lambda t: 2*t**3 - 5, q(4))/slope(lambda t: 3*t*t + 1, q(4))
    F = lambda x: fl(x)*c_(pi*x/4); K[2, 2] = sum(not equal(L(F, q(n), 1) + 5, L(F, q(n), -1) + 5, 1e-8) for n in range(1, 10)); K[2, 3] = slope(lambda x: at(rt(x*x - 4*x + 4)), q(-1)); K[2, 4] = slope(lambda x: (3*x - 2)**(x + 4), q(1)); h = q(10)**-12
    m = lambda t: slope(lambda t: t**3 + 3*t*t, t)/slope(lambda t: t*t + 2*t, t); K[2, 5] = (m(h) - m(-h))/(2*h)/2; a, b = mp.lu_solve(mp.matrix([[2, .5], [1, -.25]]), mp.matrix([4, 4])); F = lambda x: a*x + b/x if x < 2 else x*x; ok(not breaks(F, [2]) and not corners(F, [2]), "T2 Q6"); K[2, 6] = a - b; K[2, 8] = slope(lambda x: x*rt(1 + x*x), q(2))/slope(lambda x: rt(1 + x*x), q(2))
    P = [i/q(20) for i in range(-100, 140)]; F = lambda x: min(x*x, 6 - x, q(2)); K[2, 9] = len(corners(F, P + [-rt(2), rt(2)]))
    al = q(4); F = lambda x: (ln(1 + al*x) - al*s_(x))/x**2; ok(equal(L(F, 0), -8), "T3 Q1"); K[3, 1] = al*al; K[3, 3] = slope(lambda x: mp.asin(s_(x)) + mp.acos(c_(2*x)), q(2)); y = lambda x: mp.findroot(lambda y: e_(x*y) + y - x - 3, 2); K[3, 4] = second(y, q(0))
    m = lambda t: slope(lambda t: 3*s_(2*t), t)/slope(lambda t: 4*s_(t), t); K[3, 5] = abs((m(q(0)) - m(+pi))/(1 + m(q(0))*m(+pi))); F = lambda z: 3 + 4*(z - 2) + q(5)/2*(z - 2)**2; K[3, 7] = second(lambda x: x*F(x*x - 2), q(2))
    def rough(k): r = rt(9 - q(k)) if k < 9 else q(0); return corners(lambda x: abs(x*x - 6*x + k), [3 - r, 3 + r, 0, 3])
    ok(rough(8) and rough(8.99) and not rough(9) and not rough(10), "T3 Q8"); K[3, 8] = 9; K[3, 9] = len(corners(lambda x: abs(abs(x) - 3) + abs(x*x - x), P)); G = lambda x: 1 + 2*x if x <= 2 else 5 - (x - 2)/2; ok(G(q(0)) == 1 and G(q(6)) == 3, "T3 Q10"); K[3, 10] = slope(lambda x: x*G(G(x)), q(1))
    F = lambda x: 2*at(2*x) - 3*at(x); N = [q(i)/50 + q("0.0001") for i in range(-3000, 3000)]; K[4, 2] = sum(F(a)*F(b) < 0 for a, b in zip(N, N[1:])); F = lambda x: 5 + q("0.7")*x + 2*x*x; ok(equal(L(lambda x: (F(3*x) - 3*F(x) + 10)/x**2, 0), 12), "T4 Q5"); K[4, 5] = F(0) + second(F, q(0))
    y = lambda x: mp.findroot(lambda y: y - s_(y)/2 - x, x); K[4, 8] = max(second(y, x)/slope(y, x)**3 for x in (z - s_(z)/2 for z in (-pi + i*pi/40 for i in range(81))))
    for r in ((-3, -1, 0, 2), (1, 2, 5, 9)): p = mp.taylor(lambda x: (x - r[0])*(x - r[1])*(x - r[2])*(x - r[3]), 0, 4)[::-1]; d = [0] + [c*(4 - i) for i, c in enumerate(p[:-1])]; z = mp.polyroots([u - 2*v for u, v in zip(d, p)], maxsteps=300, extraprec=300); K[4, 10] = sum(abs(mp.im(w)) < 1e-15 for w in z)
    seen = {(l, n) for l in range(1, 5) for n in range(1, 11) if "n" in get(l, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (l, n), v in K.items(): ok(abs(get(l, n)["n"] - v) <= get(l, n).get("tol", 1e-6), f"T{l} Q{n}: {get(l, n)['n']}, recomputed {mp.nstr(v, 8)}")
    def choose(l, n, right): o = get(l, n)["o"]; j = get(l, n).get("m", 1); got = [bool(right(t)) for t in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{l} Q{n}: {got}")
    is_ = lambda l, n, v: choose(l, n, lambda t: equal(ev(t.strip("$"))[0], v, 1e-6)); at_ = lambda l, n, v, **r: choose(l, n, lambda t: equal(E(t.strip("$"), **r), v, 1e-6)); x = q(".7")
    F = lambda x: (x + 4)/(x*x - 4*x); bad = {a for a in (-4, 0, 4) if a*a - 4*a == 0}; choose(1, 2, lambda t: {int(z) for z in re.findall(r"x = (-?\d)", t)} == bad); at_(1, 3, slope(lambda x: t_(2*x**3), x), x=x); at_(1, 7, slope(lambda x: mp.asin(x/5), x), x=x); at_(1, 9, slope(lambda x: x**(3*x), x), x=x)
    F = lambda x: x*x + x if x < 2 else 5*x - 4; ok(not breaks(F, [2]) and not corners(F, [2]), "T1 Q4"); choose(1, 4, lambda t: "continuous and differentiable" in t); y = lambda x: (x + 4)*e_(-x); v = (y(x), slope(y, x), second(y, x)); choose(1, 10, lambda t: abs(E(re.sub(r"y''", "u", t.strip("$")).replace("y'", "v"), y=v[0], v=v[1], u=v[2])) < 1e-12)
    is_(2, 1, L(lambda x: (x**x - 4)/(x - 2), 2)); is_(2, 7, slope(lambda y: mp.findroot(lambda x: 3*x + s_(x) - y, 3), 3*pi)); y = lambda x: s_(x*x); at_(2, 10, x*second(y, x) - slope(y, x), x=x, y=y(x))
    F = lambda x: fl(x) + s_(pi/2*(x - fl(x))); ok(not breaks(F, P) and corners(F, P) == [a for a in P if a == fl(a)], "T3 Q2"); choose(3, 2, lambda t: "exactly at the integers" in t); g_ = lambda y: mp.findroot(lambda x: x**3 - 6*x*x + 15*x - y, 2); is_(3, 6, slope(lambda x: x*g_(x), q(14)))
    F = lambda x: x*x*fl(1/x) if x else q(0); far = [1/q(n) for n in range(3, 400, 40)]; T = {"continuous at $0$": not breaks(F, [0]), "f'(0) = 1": all(equal(z, 1, 1e-9) for z in sides(F, 0)), "discontinuous": not equal(F(q(1)/3 + EPS), F(q(1)/3 - EPS)), "number $d": not any(not equal(F(a + EPS), F(a - EPS)) for a in far)}; choose(4, 1, lambda t: next(v for k, v in T.items() if k in t))
    def kind(p, r):                                                       # sizes of h^(p-1) and of f' along points close to 0
        d = lambda x: p*x**(p - 1)*s_(x**-r) - r*x**(p - r - 1)*c_(x**-r)
        if p <= 1: return 1
        big = max(abs(d((2*pi*n)**(-q(1)/r))) for n in (10**6, 10**8)); return 4 if big < .01 else 2 if big < 1.01 else 3
    pr = {a: (int(b), int(c)) for a, b, c in re.findall(r"([PQRS]): \$p = (\d)\$, \$q = (\d)\$", get(4, 3)["t"])}; choose(4, 3, lambda t: all(kind(*pr[a]) == int(b) for a, b in re.findall(r"([PQRS])–(\d)", t)))
    FS = [lambda x: x, lambda x: x*x, rt, lambda x: s_(pi*x/2), lambda x: x + s_(3*pi*x), lambda x: 2*x*x*x - x]; N = [q(i)/400 + q('0.0011') for i in range(0, 399)]; hit = lambda G: any(G(a)*G(b) < 0 for a, b in zip(N, N[1:])) or all(abs(G(a)) < 1e-9 for a in N)
    T = {"f'(c) = 2c": lambda F: hit(lambda c: slope(F, c) - 2*c), "1 - c": lambda F: hit(lambda c: F(c) - 1 + c), "= c^2": lambda F: hit(lambda c: F(c) - c*c), "f'(c) = f(c)": lambda F: hit(lambda c: c*slope(F, c) - F(c))}; choose(4, 4, lambda t: all(next(v for k, v in T.items() if k in t)(F) for F in FS))
    d = lambda x: min(x - fl(x), fl(x) + 1 - x); F = lambda x: d(x)*s_(pi*x); w = lambda s: (sides(F, 1 + s*q(10)**-6)[0] - 0)/(s*q(10)**-6); T = {"every integer": not corners(F, [0, 1, 2, 3, 4]), "5}{2}": corners(F, [2.5]) == [2.5], "F''(1)": equal(w(1), w(-1), 1e-3), "exactly $8$": len(corners(F, [i/q(4) for i in range(1, 16)])) == 8}; choose(4, 6, lambda t: next(v for k, v in T.items() if k in t))
    y = lambda x: mp.findroot(lambda y: y - s_(y)/2 - x, x); sl = [1/(1 - c_(q(i)/100)/2) for i in range(0, 700)]; ok(abs(min(sl) - q(2)/3) < 1e-3 and abs(max(sl) - 2) < 1e-3 and equal(slope(y, q("1.1")), 1/(1 - c_(y(q("1.1")))/2)), "T4 Q7"); choose(4, 7, lambda t: r"from $\frac{2}{3}$ to $2$" in t); x = q(10)**-6; choose(4, 9, lambda t: abs(ev(t.strip("$"))[0] - (y(x) - 2*x)/x**3) < 1e-6)


def all_checks():
    opened, n = g.page(NOTES, TESTS)
    if "--open" in sys.argv: print("\n".join(" | ".join(x) for x in opened))
    ok(not [x for x in opened if x[1] == "NUMBERS"], "a chain of plain numbers is wrong"); ok(len(opened) == OPEN, f"{len(opened)} open steps, expected {OPEN}: read them with --open"); answers(); facts(); tests(TESTS); return n
def plant():
    """Raise one number at a time in the last step of a chain, in an Answer line and in a test key: each must be caught."""
    bad, tried = [], 0
    def attempt(what, F, *a):
        nonlocal tried
        tried += 1; random.seed(tried)
        try: F(*a)
        except (AssertionError, KeyError, StopIteration, IndexError, *BAD): return
        bad.append(what)
    up = lambda s, z: s[:z.start()] + str(int(z.group(0)) + 1) + s[z.end():]
    for where, t in pieces(NOTES):
        fl_ = g.INT(where + t); head = body(t)
        for c in chains(t):
            o = []; s = cut(c)
            if len(s) < 3 or r"\approx" in c or not run(head + f" ${c}$", "", o, fl_) or o: continue
            try: ev(s[-1], None, fl_)
            except BAD: continue
            off = len(c) - len(s[-1])
            def chain(x): o = []; run(head + f" ${x}$", "", o, fl_); ok(not o, "open")
            for z in re.finditer(r"(?<![\d_^{.])\d+(?!\.)", s[-1]): attempt(f"{where}: {c} at {z.start()}", chain, up(c, re.compile(r"\d+").match(c, off + z.start())))
    B, W = blocks(), wants()
    for h in W:
        for k, want in W[h].items():
            line = answer_line(B[h][k])
            for z in re.finditer(r"(?<![\d_])\d+", line): attempt(f"{h} Q{k}: {line} at {z.start()}", check, h, k, B[h][k], up(line, z), want)
    for l in range(4):
        for n in range(10):
            Q = json.loads(json.dumps(TESTS)); u = Q[l]["q"][n]
            if "n" in u: u["n"] += 1
            else: u["o"][0], u["o"][-1] = u["o"][-1], u["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, Q)
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    random.seed(5); n = all_checks(); print(f"class12_math_5: {g.checks} checks passed ({n} equal pairs and limits read from the page)")
    if "--plant" in sys.argv: plant()
