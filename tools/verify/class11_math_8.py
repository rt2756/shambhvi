"""Recompute the answers in class 11 Maths Ch 8, Sequences and Series (notes and tests).

    .venv/bin/python tools/verify/class11_math_8.py        (needs SymPy; add --plant to prove that wrong answers are caught)

Sums are made by ADDING the terms one by one, never with the sum formulas. Printed answers are read from the notes by a small LaTeX reader
and compared exactly. An answer with letters (n, x, p, ...) is compared at several values.
"""
import json, math, os, re, sys
from fractions import Fraction as Q
from itertools import count as upfrom
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/8.sequences-and-series.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/8.sequences-and-series.json"), encoding="utf-8"))["tests"]
R, rt = sp.Rational, sp.sqrt
checks = 0


def ok(c, what):
    global checks
    checks += 1
    if not c: raise AssertionError(what)
def same(a, b): return abs(sp.N(sp.sympify(a) - sp.sympify(b), 40)) < sp.Float("1e-25")


# ---------------------------------------------------------------- a small LaTeX reader
def group(s, i):
    if s[i] != "{": return s[i], i + 1
    d, j = 1, i + 1
    while d: d += {"{": 1, "}": -1}.get(s[j], 0); j += 1
    return s[i + 1:j - 1], j
def py(t):
    t = re.sub(r"\\text\{[^{}]*\}|\\left|\\right|\\,|\\ |\s|°", "", t).replace(r"\times", "*").replace(r"\cdot", "*").replace(r"\dfrac", r"\frac").replace("[", "(").replace("]", ")").replace(r"\sqrt(", r"\sqrt[")
    out, i = "", 0
    def put(x):
        nonlocal out
        if out and re.search(r"[\w)]$", out) and re.match(r"[\w(]", x) and not re.search(r"(R|sqrt)$", out): out += "*"
        out += x
    while i < len(t):
        if t.startswith(r"\frac", i): a, i = group(t, i + 5); b, i = group(t, i); put(f"(({py(a)})/({py(b)}))")
        elif t.startswith(r"\sqrt[", i): j = t.index(")", i); n = t[i + 6:j]; a, i = group(t, j + 1); put(f"(({py(a)})**(1/R('{n}')))")
        elif t.startswith(r"\sqrt", i): a, i = group(t, i + 5); put(f"(({py(a)})**(1/R('2')))")
        elif t[i] == "^": a, i = group(t, i + 1); out += f"**({py(a)})"
        elif m := re.match(r"\d+(\.\d+)?", t[i:]): i += m.end(); put(f"R('{m.group(0)}')")
        elif t[i].isalpha(): put(t[i]); i += 1
        elif t[i] == "(": put("("); i += 1
        elif t[i] in ")+-*/": out += t[i]; i += 1
        else: raise ValueError(f"can't read {t[i:]!r}")
    return out
def ev(t, **v): return eval(py(t), {"R": R}, {k: sp.sympify(x) for k, x in v.items()})


# ---------------------------------------------------------------- reading the notes
def section(head, n=0):
    i = [m.start() for m in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; m = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + m.start()]
def answers(text): return {int(m.group(1)): m.group(2) for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def span(a, b): i = NOTES.index(a); return NOTES[i:NOTES.index(b, i + 5)]
def says(a, b, *bits):
    t = span(a, b)
    for x in bits: ok(re.search(r"(?<![\d.])" + re.escape(str(x)) + r"(?![\d])", t) if re.match(r"[\d.]", str(x)) else str(x) in t, f"{a}: {x!r} missing")


# ---------------------------------------------------------------- the truth, by adding terms
def seq(f, n): return [f(k) for k in range(1, n + 1)]
def rec(start, f, n):
    s = list(start)
    while len(s) < n: s.append(f(s, len(s) + 1))
    return s
def ap(a, d, n): return rec([a], lambda s, k: s[-1] + d, n)
def gp(a, r, n): return rec([a], lambda s, k: s[-1]*r, n)
def first(cond, start=1): return next(n for n in upfrom(start) if cond(n))
def rep(d, n): return int(str(d)*n)
NS = [dict(n=k) for k in (1, 2, 3, 6)]
def truth():
    T = {}; f = lambda *v: list(v)
    T["8.1"] = {1: [R(3, 2), 2, R(38, 7)], 2: [rec([5], lambda s, k: 2*s[-1] - 3, 5)[-1]], 3: [first(lambda n: n*n - 4*n == 77)]}
    T["8.2"] = {1: [sum(k*k + 2 for k in range(1, 5))]}
    T["8.3"] = {1: [first(lambda a: sum(ap(a, 200, 20)) == 66000)], 2: [ap(5200, 320, 10)[-1], sum(ap(5200, 320, 12))], 3: [first(lambda n: sum(ap(5, 2, n)) == 192)], 4: [2*sum(ap(24, 4, 20))],
                5: [ap(275, first(lambda d: sum(ap(275, d, 16)) == 8000), 16)[-1]], 6: [ap(180, 180, 19)[-1]]}
    T["8.4"] = {1: [gp(R(1, 4), -2, 9)[-1]], 2: [sum(gp(5, 3, 6))], 3: [max(sp.solve(sp.Symbol("r")**2 + sp.Symbol("r") - 1))], 5: [gp(20000, R(11, 10), 4)[-1]]}
    T["8.5"] = {1: [rt(12*75)], 2: gp(5, first(lambda r: gp(5, r, 6)[-1] == 160), 6)[1:5]}
    T["8.6"] = {1: [(a, b) for a in range(1, 35) for b in range(a, 35) if a + b == 34 and a*b == 225][0]}
    PQ = [dict(p=5, q=2), dict(p=7, q=3), dict(p=4, q=1)]
    def spq(p, q):
        A, B = sp.symbols("A B"); s = sp.solve([A*p*p + B*p - q, A*q*q + B*q - p], [A, B]); g = lambda n: s[A]*n*n + s[B]*n; ok(g(p + q) == -(p + q), "J8"); return g(p - q)
    T["J"] = {4: [(NS, lambda n: sum((2*k + 1)**3 - (2*k)**3 for k in range(1, n + 1))), sum((2*k + 1)**3 - (2*k)**3 for k in range(1, 11))], 5: [([dict(m=k) for k in (1, 2, 7)], lambda m: 2*m + 3*m*m - 2*(m - 1) - 3*(m - 1)**2)],
              8: [(PQ, spq)], 10: [ap(-21*3, 3, 22)[-1]], 11: [min(sp.solve(3*sp.Symbol("r")**2 - 4*sp.Symbol("r") + 1))], 12: [three_blocks()],
              13: [min(2**(2*k/R(8)) + 2**(2 - 2*k/R(8)) for k in range(-16, 17))], 14: [(NS, lambda n: sum(R(sum(j**3 for j in range(1, k + 1)), sum(range(1, k + 1))) for k in range(1, n + 1)))],
              15: [[c for a in range(1, 40) for b in range(a + 1, 40) for c in range(b + 1, 217) if b*b == a*c and a*b*c == 216 and 2*(a*b + b*c + c*a) == 252][0]], 17: [gp(60, R(1, 2), 7)[-1], sp.limit(60*(1 - R(1, 2)**sp.Symbol("n"))/(1 - R(1, 2)), sp.Symbol("n"), sp.oo)],
              20: [sum(k*math.factorial(k) for k in range(1, 8))]}
    fib = rec([1, 1], lambda s, k: s[-1] + s[-2], 6)
    T["A"] = {1: seq(lambda n: n*(n + 2), 5), 2: seq(lambda n: R(n, n + 1), 5), 3: gp(2, 2, 5), 4: seq(lambda n: R(2*n - 3, 6), 5), 5: seq(lambda n: (-1)**(n - 1)*5**(n + 1), 5), 6: seq(lambda n: R(n*(n*n + 5), 4), 5), 7: [ap(1, 4, 17)[-1], ap(1, 4, 24)[-1]],
              8: [R(49, 2**7)], 9: [(-1)**8*9**3], 10: [R(20*18, 23)], 11: rec([3], lambda s, k: 3*s[-1] + 2, 5), 12: rec([sp.Integer(-1)], lambda s, k: s[-1]/k, 5), 13: rec([2, 2], lambda s, k: s[-1] - 1, 5), 14: [R(b, a) for a, b in zip(fib, fib[1:])]}
    B = {1: [gp(R(5, 2), R(1, 2), 20)[-1], (NS, lambda n: gp(R(5, 2), R(1, 2), n)[-1])], 2: [gp(192, 2, 5)[-1]], 4: [[gp(-3, r, 7)[-1] for r in range(-9, 10) if r and gp(-3, r, 4)[3] == gp(-3, r, 2)[1]**2][0]],
         5: [first(lambda n: same(2*rt(2)**(n - 1), 128)), first(lambda n: same(rt(3)**n, 729)), first(lambda n: R(1, 3)**n == R(1, 19683))], 6: [x for x in (1, -1) if x*x == R(-2, 7)*R(-7, 2)], 7: [sum(gp(R(15, 100), R(1, 10), 20))],
         8: [(NS, lambda n: sum(gp(rt(7), rt(3), n)))], 9: [([dict(n=n, a=a) for n in (1, 2, 5) for a in (2, R(-1, 3))], lambda n, a: sum(gp(1, -a, n)))], 10: [([dict(n=n, x=x) for n in (1, 2, 5) for x in (2, R(-1, 3))], lambda n, x: sum(gp(x**3, x*x, n)))], 11: [sum(2 + 3**k for k in range(1, 12))],
         13: [first(lambda n: sum(gp(3, 3, n)) == 120)], 16: gp(R(-4, 3), 2, 3) + gp(4, -2, 4), 18: [(NS, lambda n: sum(rep(8, k) for k in range(1, n + 1)))], 19: [sum(a*b for a, b in zip(gp(2, 2, 5), gp(128, R(1, 4), 5)))],
         20: [([dict(r=2, R_=3), dict(r=5, R_=7)], None)], 21: [g for a in range(-20, 21) for r in range(-9, 10) if a and r for g in [gp(a, r, 4)] if g[2] - g[0] == 9 and g[1] - g[3] == 18][0], 26: gp(3, first(lambda r: 3*r**3 == 81), 3)[1:], 27: [R(-1, 2)], 30: [120, 480, (NS, lambda n: gp(30, 2, n + 1)[-1])], 31: [gp(500, R(11, 10), 11)[-1]],
         32: [([dict(x=x) for x in (0, 1, 5)], lambda x: (x - (8 + rt(39)))*(x - (8 - rt(39))))]}
    B[12] = [R(5, 2), R(2, 5), 1, R(5, 2), R(2, 5), R(5, 2), 1, R(2, 5)]; B[14] = [R(16, 7), 2, (NS, lambda n: sum(gp(R(16, 7), 2, n)))]; B[15] = [sum(gp(729, s*R(2, 3), 7)) for s in (1, -1)]
    ok(sum(gp(R(16, 7), 2, 6)[:3]) == 16 and sum(gp(R(16, 7), 2, 6)[3:]) == 128 and all(sum(t) == R(39, 10) and t[0]*t[1]*t[2] == 1 for t in (B[12][1:4], B[12][5:])), "B12, B14"); ok(all(gp(729, s*R(2, 3), 7)[-1] == 64 for s in (1, -1)) and all(g[0] + g[1] == -4 and g[4] == 4*g[2] for g in (gp(R(-4, 3), 2, 5), gp(4, -2, 5))), "B15, B16")
    ok(all(same((a**(n + 1) + b**(n + 1))/(a**n + b**n), rt(a*b)) for n in [R(-1, 2)] for a, b in ((2, 3), (5, 7))), "B27"); ok(same(8**2 - 39, 25), "B32"); T["B"] = B
    work = lambda n: sum(ap(150, -4, n)) == 150*(n - 8)
    T["C"] = {1: [first(lambda n: sum(3**x for x in range(1, n + 1)) == 120)], 2: [160, first(lambda n: sum(gp(5, 2, n)) == 315)], 3: [r for r in (3, -3) if r**2 + r**4 == 90], 4: [(a, b, c) for a in range(1, 55) for b in range(a, 55) for c in [56 - a - b] if c >= b and b*b == a*c and a - 1 + c - 21 == 2*(b - 7)][0],
              5: [first(lambda r: sum(gp(3, r, 8)) == 5*sum(gp(3, r, 8)[::2]))], 11: [(NS, lambda n: sum(rep(5, k) for k in range(1, n + 1))), (NS, lambda n: sum(R(rep(6, k), 10**k) for k in range(1, n + 1)))], 12: [2*20*(2*20 + 2)], 13: [loan(12000, 6000, 500, R(12, 100))], 14: [loan(22000, 4000, 1000, R(10, 100))],
              15: [sum(gp(4, 4, 8))*R(1, 2)], 16: [ap(10000, 500, 15)[-1], ap(10000, 500, 21)[-1]], 17: [gp(15625, R(4, 5), 6)[-1]], 18: [first(work, 9)]}
    ok(gp(5, 2, 6)[-1] == 160 and 31 + -13 == 2*9 and 32*8 == 16**2, "C2, C4"); return T
def three_blocks():
    d, out = sp.Integer(2), set()                           # S_2n = 3 S_n: solve for the first term, for several n
    for n in (1, 2, 3, 5):
        x = sp.Symbol("x"); s = lambda m: sum(x + k*d for k in range(m)); a = sp.solve(s(2*n) - 3*s(n), x)[0]; out.add(sp.simplify((s(3*n)/s(n)).subs(x, a)))
    ok(len(out) == 1, "J12"); return out.pop()
def loan(price, down, part, rate):
    left, paid = price - down, down
    while left: paid += part + rate*left; left -= part
    return paid


def flat(v): return [y for x in v for y in (flat(x) if isinstance(x, list) or (isinstance(x, tuple) and not isinstance(x[0], list)) else [x])]
def compare(line, want, what):
    want = flat(want); segs = re.findall(r"\$([^$]+)\$", line); ok(len(segs) == len(want), f"{what}: {len(segs)} answers printed, {len(want)} recomputed")
    for s, w in zip(segs, want):
        sides = [x for x in s.split("=")]
        sides = [x for x in sides if not re.fullmatch(r"\s*(a|r|n|x|p|q|S_n|a_\{?\d+\}?)\s*", x)] or sides
        for x in sides:
            if x.strip() == "0": continue                   # the right side of an equation
            if isinstance(w, tuple):
                if w[1] is None: ok(x.strip() == "rR", what); continue
                for v in w[0]: ok(same(ev(x, **v), w[1](**v)), f"{what}: {x} at {v}")
            else: ok(same(ev(x), w), f"{what}: notes say {x}, recomputed {w}")


def all_checks(T=None):
    W = truth(); heads = ["8.1", "8.2", "8.3", "8.4", "8.5", "8.6", "J"]
    for h, text in [(h, section("### Check yourself", n)) for n, h in enumerate(heads)] + [(k, section(f"### {k}. ")) for k in "ABC"]:
        A = answers(text); ok({q for q in A if "**Answer:**" in A[q]} == set(W[h]), f"{h}: which questions have an Answer line {({q for q in A if '**Answer:**' in A[q]}) ^ set(W[h])}")
        for q, want in W[h].items(): compare(re.search(r"\*\*Answer:\*\* (.*)", A[q]).group(1), want, f"{h} Q{q}")
    examples(); identities(); tests(T or TESTS)


# ---------------------------------------------------------------- worked examples: (from, to, printed values that were recomputed)
def values():
    m = lambda x: sp.latex(sp.nsimplify(x)); g = lambda x: str(x); A, B = ap(1000, 1000, 30), gp(1, 2, 30); inf = lambda a, r: R(a)/(1 - R(r))
    ok(first(lambda k: B[k - 1] > A[k - 1]) == 15, "offers"); t = lambda f, n: sum(f(k) for k in range(1, n + 1))
    e23 = max(x*x*(15 - x) for x in [R(k, 10) for k in range(1, 150)]); w4 = max(x*x*((10 - 2*x)/3)**3 for x in [R(k, 10) for k in range(1, 50)])
    return [("On day $10$ it pays", "![Daily", B[9]), ("**Back to the job.**", "### Three", sum(A), sum(B)), ("**Example 1.**", "**Example 2.**", "= -4$", "= -1$", "= 2$"), ("**Example 2.**", "**Example 3.**", f"a_{{12}} = {10*-7*13}$"), ("**Example 3.**", "### Check", "4, 7, 10, 13, 16"),
        ("**Example 4.**", "### Check", f"= {t(lambda k: 4*k - 1, 5)}$"), ("**Example 5.**", "### The arith", sum(ap(18, 2, 25)), ap(18, 2, 25)[-1]), ("**Example 6.**", "*Why may", f"$n = {first(lambda n: gp(3, 4, n)[-1] == 49152)}$"), ("**Example 7.**", "> [!WARN", gp(3, 2, 11)[-1]),
        ("**Example 8.**", "**Example 9.**", m(sum(gp(sp.Integer(1), R(3, 4), 5)))), ("**Example 9.**", "**Example 10.**", f"$n = {first(lambda n: sum(gp(sp.Integer(4), R(1, 2), n)) == R(255, 32))}$"), ("**Example 10.**", "**Back", sum(gp(2, 2, 10))), ("**Example 12.**", "### GPs", f"= {4 + 44} = 4 + 44"),
        ("**Example 13.**", "It has", 409.6), ("**Example 14.**", "### Check", "$6, 18, 54$", "$-6, 18, -54$"), ("**Example 15.**", "A question", "$1$ and $25$"), ("**Example 17.**", "**Tool 3", 12*75), ("**Example 18.**", "**When it", f"$m = {len(set(ap(5, 3, 100)) & set(ap(3, 5, 100)))}$"),
        ("**Example 19.**", "**New GPs", "$a = 2$"), ("**Example 20.**", "**Example 21.**", m(R(2, 10) + inf(R(7, 100), R(1, 10)))), ("**Example 21.**", "**Try", f"${2*inf(9, R(2, 3)) - 9}$ m"), ("**Example 22.**", "**Example 23.**", "The least value is $10$", "The least value is $12$"),
        ("**Example 23.**", "> [!WARN", f"greatest value is ${e23}$"), ("the sums must start at $1$", "**Example 24.**", f"= {sum(k*k for k in range(11, 21))}$", 2870, 385), ("**Example 24.**", "### J6", "4 + 14 = 18"), ("**Example 27.**", "### J8", m(inf(1, R(1, 5)) + 3*R(1, 5)/(1 - R(1, 5))**2)),
        ("**Example 28.**", "**Example 29.**", rec([2], lambda s, k: s[-1] + 2*k - 3, 50)[-1]), ("**Worked example 1.**", "**Worked example 2.**", "$9, 27, 81$"), ("**Worked example 2.**", "**Worked example 3.**", "p = 1 \\times 3 = 3$", "q = 9 \\times 27 = 243$"), ("**Worked example 3.**", "### Worked", f"= {float(t(lambda k: R(2, k*(k + 1)), 19))}$"),
        ("**Worked example 4.**", "**What if", f"greatest value is ${w4}$"), ("**Worked example 5.**", "Each shift", "$S = 6$"), ("**Worked example 6.**", "### Check", r"\frac{27}{8}")]
def examples():
    for a, b, *v in values(): says(a, b, *v)
    for n in range(1, 9):
        S = lambda f: sum(f(k) for k in range(1, n + 1)); T_ = n*(n + 1)//2
        ok(same(sum(gp(sp.Integer(1), R(3, 4), n)), 4*(1 - R(3, 4)**n)) and same(sum(rep(4, k) for k in range(1, n + 1)), R(4, 9)*(R(10*(10**n - 1), 9) - n)), "Ex 8, 12")
        ok(S(lambda k: k) == T_ and S(lambda k: k*k) == n*(n + 1)*(2*n + 1)//6 and S(lambda k: k**3) == T_**2 and S(lambda k: k*(3*k + 1)) == n*(n + 1)**2, "power sums"); ok(S(lambda k: R(1, k*(k + 1))) == R(n, n + 1) and S(lambda k: R(1, k) - R(1, k + 2)) == R(3, 2) - R(1, n + 1) - R(1, n + 2), "folding")
        ok(R(1, n*(n + 1)*(n + 2)) == R(1, 2)*(R(1, n*(n + 1)) - R(1, (n + 1)*(n + 2))) and all(R(1, n*(n + d)) == R(1, d)*(R(1, n) - R(1, n + d)) for d in (1, 2, 3)), "split")
        for x in (3, R(-2, 5)): ok(S(lambda k: k*x**(k - 1)) == (1 - x**n)/(1 - x)**2 - n*x**n/(1 - x), "Ex 26")
        ok(sum(rec([1], lambda s, k: s[-1] + 2**(k - 1), n)) == 2**(n + 1) - 2 - n and rec([4], lambda s, k: s[-1] + 3, n)[-1] == 3*n + 1 and S(lambda k: R(2, k*(k + 1))) == R(2*n, n + 1), "Ex 29, 3, W3")
    x = sp.Symbol("x", positive=True); ok(sum(R(k*k, 2**k) for k in range(1, 200)) - 6 < 0 and same(sum(R(k*k, 2**k) for k in range(1, 200)), 6), "W5")
    ok(sp.solve(sp.diff(x**2 + 16/x)) == [2] and 4 + 8 == 12 and min(R(k, 100) + 2500/R(k) for k in range(1, 2000)) == 10, "Ex 22"); ok(set(sp.solve(-1/x - 1 - x - R(7, 6), x)) == set() and all(-1/r - 1 - r == R(7, 6) for r in (R(-3, 2), R(-2, 3))), "Ex 11")
    ok(2**42*1e-7 > 384000 and abs(2**42*1e-7 - 440000) < 1000, "folding paper"); ok([ap(3, 6, 14)[i - 1] for i in (2, 5, 14)] == [9, 27, 81] and sum(ap(3, 6, 10)) == 300, "W1"); G = gp(2, 2, 8); ok(sum(G[:4]) == 30 and sum(G) == 510, "Ex 19")
    lst = [R(k, 4) for k in range(1, 23)]; f = lambda a, b, c: (1 + 1/a)*(1 + 1/b)*(1 + 1/c); trip = [(a, b, 6 - a - b) for a in lst for b in lst if a + b < 6]; ok(min(f(*t) for t in trip) == R(27, 8) == f(*[sp.Integer(2)]*3) and max(a*b*c for a, b, c in trip) == 8, "W6")


def identities():
    """The 'show that' questions, tried with numbers."""
    pr = sp.prod
    for a, d, p, q in ((7, 3, 5, 4), (-2, R(1, 3), 3, 6)):
        d = R(-2*a, p - 1); L = ap(sp.Integer(a), d, p + q); ok(sum(L[:p]) == 0 and sum(L[p:]) == R(-a*(p + q)*q, p - 1), "J1")
    for p, q in ((2, 5), (7, 3)):
        r = R(q, p)**R(1, p - q); a = q/r**(p - 1); ok(same(a*r**(q - 1), p) and same(a*r**(p + q - 1), (sp.Integer(q)**p/sp.Integer(p)**q)**R(1, p - q)), "J2")
    L = ap(sp.Integer(2), 3, 7); ok(same(sum(1/(rt(u) + rt(v)) for u, v in zip(L, L[1:])), 6/(rt(L[0]) + rt(L[-1]))), "J3"); r = R(5, 2); a = 8; g1, g2, b = a*r, a*r*r, a*r**3; ok(g1**2/g2 + g2**2/g1 == a + b, "J6")
    th = [0.3 + 0.2*k for k in range(6)]; ok(abs(sum(1/math.cos(u)/math.cos(v) for u, v in zip(th, th[1:])) - (math.tan(th[-1]) - math.tan(th[0]))/math.sin(0.2)) < 1e-12, "J7")
    for P in ((2, 5, 9), (1, 4, 6), (7, 3, 5)):                         # J9 and B22: the power of r is 0
        ok(sum((P[i] - 1)*(P[(i + 1) % 3] - P[(i + 2) % 3]) for i in range(3)) == 0, "J9, B22"); a, b, c = [gp(R(3), R(-2), 9)[k - 1] for k in P]; ok(a**(P[1] - P[2])*b**(P[2] - P[0])*c**(P[0] - P[1]) == 1, "B22")
    for A, D, n in ((3, 2, 6), (R(1, 2), 5, 4)): L = ap(sp.sympify(A), D, n); a, b, c = L[0], L[1], L[-1]; ok(sum(L) == (b + c - 2*a)*(a + c)/(2*(b - a)), "J18")
    # J21: S_m = next n = next p
    A, B = sp.symbols("A B")
    for m, n in ((6, 2), (10, 5)):                                      # choose A, B from the first condition, then p from the second
        S = lambda k: A*k*k + B*k; s = {A: 1}; b = sp.solve((S(m + n) - 2*S(m)).subs(A, 1), B)[0]; x = sp.Symbol("x"); ps = [v for v in sp.solve((S(m + x) - 2*S(m)).subs({A: 1, B: b}), x) if v != n]
        for p in ps: ok(sp.simplify((m + n)*(R(1, m) - 1/p) - (m + p)*(R(1, m) - R(1, n))) == 0, "J21")
    for a, r, n in ((3, R(-2, 3), 5), (2, 3, 4), (5, 1, 3)):
        G = gp(sp.sympify(a), r, 2*n); H = G[:n]; ok(pr(H)**2 == (H[0]*H[-1])**n and sum(H)/sum(G[n:]) == 1/sp.sympify(r)**n, "B23, B24"); ok(pr(H)**2*sum(1/v for v in H)**n == sum(H)**n, "C7")
        a, b, c, d = G[:4]; ok((a*a + b*b + c*c)*(b*b + c*c + d*d) == (a*b + b*c + c*d)**2, "B25"); ok((b**3 + c**3)**2 == (a**3 + b**3)*(c**3 + d**3) and (b*b - c*c)**2 == (a*a - b*b)*(c*c - d*d), "C8, 8.4 Q4")
        x = R(1, 7); F = lambda u, v: (u + v*x)/(u - v*x); ok(F(a, b) == F(b, c) == F(c, d), "C6")
    t = 3 + 2*rt(2); ok(same(t*t, t/(3 - 2*rt(2))) and same(t*t + 1, 6*t), "B28"); A_, G_ = 13, 5; ok({A_ + rt(18*8), A_ - rt(18*8)} == {25, 1}, "B29, C10")
    for r in (2, -2): a = R(3, 1 + r); p, q = a*a*r, a*a*r**5; ok(a*r*r*(1 + r) == 12 and (q + p)/(q - p) == R(17, 15), "C9")
    for a, b in ((1, 9), (2, 11)): ok(R(a + b, 2) >= rt(a*b), "means")
    ok(all((x + y)*(y + z)*(z + x) > 8*x*y*z for x, y, z in ((1, 2, 3), (1, 1, 2), (5, 1, 1))), "8.6 Q3"); ok(4*7 > 1*10 and 1 + 27 > 3 + 9, "8.6 Q2")


# ---------------------------------------------------------------- tests
def tests(T):
    q = lambda L, n: T[L - 1]["q"][n - 1]; K = {}
    K[1, 1] = 5*5 - 15; K[1, 2] = rec([2], lambda s, k: 3*s[-1] - 1, 4)[-1]; K[1, 4] = gp(3, 2, 7)[-1]; K[1, 5] = first(lambda n: gp(5, 3, n)[-1] == 3645); K[1, 6] = sum(gp(2, 3, 6)); K[1, 7] = first(lambda x: x*x == 100); K[1, 9] = 3 + 5 + 7 + 9; K[1, 10] = gp(80000, R(9, 10), 4)[-1]
    s = lambda n: 3*n*n + 5*n; K[2, 1] = s(10) - s(9); L = ap(-R(8), 4, 15); ok(sum(L) == 300, "T2 Q2"); K[2, 2] = L[2] + L[12]; K[2, 3] = sp.prod(gp(2/R(27), 3, 7)); r4 = R(96, 6)**R(1, 6); K[2, 4] = 6*r4**3
    K[2, 7] = R(13, 2) - 6; K[2, 8] = min(4*R(k, 6) + 9*25/R(k, 6) for k in range(1, 300)); K[2, 10] = sum(gp(3, 2, 6)[1:5])
    K[3, 2] = len(set(ap(2, 3, 1000)) & set(gp(2, 2, 40))); K[3, 4] = sum((-1)**(k + 1)*k*k for k in range(1, 26)); num = iter(range(1, 10**6)); K[3, 7] = [sum(next(num) for _ in range(g)) for g in range(1, 21)][-1]
    K[3, 8] = min((R(k, 20)**2 + 9)/(R(k, 20) + 4) for k in range(1, 400)); K[3, 9] = sum(rec([1], lambda s, k: 2*s[-1] + 3, 10))
    hits = {c for n in range(2, 14) for c in range(1, 200) if sum(ap(c, 4, n)) == sum(gp(c, 2, n))}; ok(hits == {3, 4}, "T4 Q1"); K[4, 1] = len(hits)
    x, y = [sp.Integer(2)], [sp.Integer(20)]
    for _ in range(90): x.append((2*x[-1] + y[-1])/3); y.append((x[-2] + 2*y[-1])/3)
    K[4, 3] = first(lambda n: y[n - 1]/x[n - 1] < R(101, 100)); K[4, 5] = sp.nsimplify(sum(b*b - a*a for a, b in zip(x, y)), rational=True, tolerance=1e-20); v = sum(k/(k**4 + 4) for k in range(1, 20001)); ok(0 < 0.375 - v < 1e-8, "T4 Q6"); K[4, 6] = sp.nsimplify(v, rational=True, tolerance=1e-7); K[4, 8] = first(lambda n: sum(R(k + 2, k*(k + 1)*2**k) for k in range(1, n + 1)) > R(999, 1000))
    seen = {(L, n) for L in range(1, 5) for n in range(1, 11) if "n" in q(L, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (L, n), v in K.items(): ok(same(R(str(q(L, n)["n"])), v), f"T{L} Q{n}: {q(L, n)['n']}, recomputed {v}")
    def choose(L, n, right): o = q(L, n)["o"]; m = q(L, n).get("m", 1); got = [bool(right(s.strip("$"))) for s in o]; ok(got == [True]*m + [False]*(len(o) - m), f"T{L} Q{n}: {got}")
    is_ = lambda v: lambda s: same(ev(s), v)
    choose(1, 3, is_(R(-4, 12))); choose(1, 8, lambda s: (lambda a, b: a + b == 26 and a*b == 144)(*map(int, re.findall(r"\d+", s)))); choose(2, 5, is_(sp.nsimplify(sum(gp(sp.Integer(8), R(-1, 2), 120)), rational=True, tolerance=1e-25))); choose(2, 6, lambda s: abs(float(sum(gp(6, ev(s), 200)[1:])) - 3) < 1e-9); choose(3, 3, lambda s: s == r"only $\frac{1}{3}" and abs(float(sum((k + 1)*R(1, 3)**k for k in range(80))) - 2.25) < 1e-9)
    trip = [(1, 2, 4), (3, 6, 12), (9, 3, 1)]; mid = lambda g: all(same(2*g(b), g(a) + g(c)) for a, b, c in trip); P = {r"\log a, \log b, \log c": sp.log, "a^2, b^2, c^2": lambda t: t*t, r"\frac{1}{a}, \frac{1}{b}, \frac{1}{c}": lambda t: R(1, t), "2^a, 2^b, 2^c": lambda t: 2**t}; choose(2, 9, lambda s: mid(P[s]))
    choose(3, 1, is_(sum(R(1, (3*k - 2)*(3*k + 1)) for k in range(1, 21)))); a, r = sp.symbols("a r"); sol = [z for z in sp.solve([a - 4*(1 - r), 3*a*a - 16*(1 - r*r)], [a, r]) if z[0] != 0]; ok(sol == [(2, R(1, 2))], "T3 Q5"); choose(3, 5, is_(sum(gp(sp.Integer(8), R(1, 8), 60))))
    tri = lambda r: 1 + r > r*r and 1 + r*r > r and r + r*r > 1; lo, hi = (rt(5) - 1)/2, (rt(5) + 1)/2; I = {r"\frac{\sqrt{5}-1}{2} < r < \frac{\sqrt{5}+1}{2}": (lo, hi), r"0 < r < \frac{\sqrt{5}+1}{2}": (0, hi), "1 < r < 2": (1, 2), r"\frac{1}{2} < r < 2": (R(1, 2), 2)}; rs = [R(k, 97) for k in range(1, 300)]; choose(3, 6, lambda s: [z for z in rs if tri(z)] == [z for z in rs if I[s][0] < z < I[s][1]])
    side, tot, pt = 8.0, 0, [(0, 0), (8, 0), (8, 8), (0, 8)]
    for _ in range(120): tot += sum(math.dist(pt[i], pt[(i + 1) % 4]) for i in range(4)); pt = [((pt[i][0] + pt[(i + 1) % 4][0])/2, (pt[i][1] + pt[(i + 1) % 4][1])/2) for i in range(4)]
    choose(3, 10, lambda s: abs(float(ev(s)) - tot) < 1e-9); z = sp.Symbol("z"); c = sp.Poly((z - 2)**4, z).all_coeffs(); choose(4, 2, lambda s: [int(k) for k in re.findall(r"-?\d+", s)] == [c[2], -c[3]])
    choose(4, 4, lambda s: all(same(ev(s, n=n), x[n - 1]) for n in (1, 2, 3, 6))); choose(4, 7, is_(sp.nsimplify(sum(R(1, 2**i*3**j) for i in range(60) for j in range(i + 1, 100)), rational=True, tolerance=1e-15)))
    ver = {k: True for k in q(4, 9)["o"]}
    for r_ in (R(3, 2), R(1, 3), 5):
        a1 = (sp.Integer(2)**15/sp.sympify(r_)**45)**R(1, 10); G = gp(a1, r_, 10); ok(same(sum(sp.log(g, 2) for g in G), 15), "T4 Q9"); fl = [float(g) for g in G]
        for k, b in zip([r"$a_4a_7 = 8$", r"$a_5 + a_6 > 4\sqrt{2}$", r"$a_1a_2 \cdots a_{10} = 2^{15}$", r"$a_1 + a_{10} < a_5 + a_6$"], [same(G[3]*G[6], 8), fl[4] + fl[5] > 4*2**.5 + 1e-9, same(sp.prod(G), 2**15), fl[0] + fl[9] < fl[4] + fl[5]]): ver[k] &= b
    choose(4, 9, lambda s: ver[f"${s}$"]); pts = [(Q(i, 60), Q(j, 60), Q(60 - i - j, 60)) for i in range(1, 59) for j in range(1, 60 - i)]
    V = {r"The least value of $\frac{1}{a} + \frac{4}{b} + \frac{9}{c}$ is $36$": min(1/a + 4/b + 9/c for a, b, c in pts) == 36, r"The least value of $\frac{1}{a} + \frac{1}{b} + \frac{1}{c}$ is $9$": min(1/a + 1/b + 1/c for a, b, c in pts) == 9, r"$a^2b$ is always less than $\frac{4}{27}$": all(a*a*b < Q(4, 27) for a, b, c in pts), r"$a^2 + b^2 + c^2$ can be less than $\frac{1}{3}$": any(a*a + b*b + c*c < Q(1, 3) for a, b, c in pts)}
    V = {k.strip("$"): v for k, v in V.items()}; choose(4, 10, lambda s: V[s])


def plant():
    """Change every Answer line, every worked example and every test answer in turn. All of them must be caught."""
    global NOTES
    keep, bad, tried = NOTES, [], 0
    def attempt(text, what, f, *a):
        global NOTES
        nonlocal tried
        NOTES = text; tried += 1
        try: f(*a); bad.append(what)
        except (AssertionError, ValueError, KeyError, SyntaxError, ZeroDivisionError, TypeError, NameError): pass
        NOTES = keep
    W = truth(); heads = ["8.1", "8.2", "8.3", "8.4", "8.5", "8.6", "J"]
    for h, text in [(h, section("### Check yourself", n)) for n, h in enumerate(heads)] + [(k, section(f"### {k}. ")) for k in "ABC"]:
        A = answers(text)
        for q, want in W[h].items():
            line = re.search(r"\*\*Answer:\*\* (.*)", A[q]).group(1)
            for m in ([m for s in re.finditer(r"\$([^$]+)\$", line) for m in re.finditer(r"(?<![_\d{])(?<!a_\{)\d+(?!\})|(?<=\{)\d+(?=\})(?<!a_\{\d\d)", line[s.start(1):s.end(1)]) for m in [(s.start(1) + m.start(), m.group(0))]]): attempt(keep, f"{h} Q{q}: {line} at {m}", compare, line[:m[0]] + str(int(m[1]) + 1) + line[m[0] + len(m[1]):], want, "")
    for a, b, *v in values():
        i = keep.index(a); j = keep.index(b, i + 5); attempt(keep[:i + len(a)] + keep[i + len(a):j].replace(str(v[0]), "99999") + keep[j:], f"{a}: {v[0]}", examples)
    for L in range(4):
        for n in range(10):
            T = json.loads(json.dumps(TESTS)); q = T[L]["q"][n]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            attempt(keep, f"T{L+1} Q{n+1}", tests, T)
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    all_checks(); print(f"class11_math_8: {checks} checks passed")
    if "--plant" in sys.argv: plant()
