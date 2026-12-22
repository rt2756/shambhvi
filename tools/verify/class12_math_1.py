"""Recompute the answers in class 12 Maths Ch 1, Relations and Functions (notes and tests).

    .venv/bin/python tools/verify/class12_math_1.py        (needs SymPy; add --plant to prove that wrong answers are caught)

Relations are tested pair by pair and functions are counted by listing all of them, never with the formulas of the notes. On an infinite set
the test runs on a sample that holds the counterexample; a "yes" there means that no counterexample was found in the sample.
"""
import json, math, os, re, sys
from fractions import Fraction as Q
from itertools import combinations, product
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class12/math/1.relations-and-functions.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class12/tests/1.relations-and-functions.json"), encoding="utf-8"))["tests"]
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
        if out and re.search(r"[\w)]$", out) and re.match(r"[\w(]", x) and not re.search(r"(R|sqrt|log|fact)$", out): out += "*"
        out += x
    while i < len(t):
        if t.startswith(r"\frac", i): a, i = group(t, i + 5); b, i = group(t, i); put(f"(({py(a)})/({py(b)}))")
        elif t.startswith(r"\sqrt[", i): j = t.index(")", i); n = t[i + 6:j]; a, i = group(t, j + 1); put(f"(({py(a)})**(1/R('{n}')))")
        elif t.startswith(r"\sqrt", i): a, i = group(t, i + 5); put(f"(({py(a)})**(1/R('2')))")
        elif t[i] == "^": a, i = group(t, i + 1); out += f"**({py(a)})"
        elif m := re.match(r"\d+(\.\d+)?", t[i:]): i += m.end(); put(f"R('{m.group(0)}')")
        elif m := re.match(r"\\log_(\{\d+\}|\d)", t[i:]): i += m.end(); a, i = group(t, i) if t[i] != "\\" else (lambda g: (f"\\frac{{{g[0]}}}{{{g[1]}}}", g[2]))((lambda a, j: (lambda b, k: (a, b, k))(*group(t, j)))(*group(t, i + 5))); put(f"(log({py(a)})/log(R('{m.group(1).strip('{}')}')))")
        elif t.startswith("n!", i): put("fact(n)"); i += 2
        elif t[i].isalpha(): put(t[i]); i += 1
        elif t[i] == "(": put("("); i += 1
        elif t[i] in ")+-*/": out += t[i]; i += 1
        else: raise ValueError(f"can't read {t[i:]!r}")
    return out
def ev(t, **v): return eval(py(t), {"R": R, "log": sp.log, "fact": sp.factorial}, {k: sp.sympify(x) for k, x in v.items()})



# ---------------------------------------------------------------- reading the notes
def section(head, n=0):
    i = [m.start() for m in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; m = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + m.start()]
def answers(text): return {int(m.group(1)): m.group(2) for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
HEADS = ["1.1", "1.2", "1.3", "1.4", "J"]
def blocks(): return {h: answers(t) for h, t in [(h, section("### Check yourself", n)) for n, h in enumerate(HEADS)] + [(k, section(f"### {k}. ")) for k in "ABC"]}
def span(a, b): i = NOTES.index(a); return NOTES[i:NOTES.index(b, i + 5)]
def pairs(s): return {tuple(int(v) if re.fullmatch(r"-?\d+", v) else v for v in m) for m in re.findall(r"\((-?\w+), (-?\w+)\)", s)}


# ---------------------------------------------------------------- relations
def refl(P, A): return all((a, a) in P for a in A)
def symm(P): return all((b, a) in P for a, b in P)
def trans(P):
    nxt = {}
    for a, b in P: nxt.setdefault(a, set()).add(b)
    return all(c in nxt[a] for a in nxt for b in nxt[a] for c in nxt.get(b, ()))
def rel(A, rule): return {(a, b) for a in A for b in A if rule(a, b)}
def props(A, rule): P = rel(A, rule); return refl(P, A), symm(P), trans(P)
def partitions(S):
    if not S: yield []; return
    for P in partitions(S[1:]):
        yield [[S[0]]] + P
        for i in range(len(P)): yield P[:i] + [[S[0]] + P[i]] + P[i + 1:]
def equivalences(n): return [{(a, b) for c in P for a in c for b in c} for P in partitions(list(range(1, n + 1)))]
def every_relation(n, must=()):
    A = range(1, n + 1); free = [p for p in product(A, A) if p not in must]
    for bits in product((0, 1), repeat=len(free)): yield set(must) | {p for p, b in zip(free, bits) if b}
def closure(P, A):
    P = set(P) | {(a, a) for a in A} | {(b, a) for a, b in P}
    while not trans(P): P |= {(a, d) for a, b in P for c, d in P if b == c}
    return P
# ---------------------------------------------------------------- functions
def maps(m, n): return product(range(1, n + 1), repeat=m)       # f(1), f(2), ... as a tuple
def count(m, n, cond): return sum(1 for f in maps(m, n) if cond(f))
def inj(f): return len(set(f)) == len(f)
def onto(n): return lambda f: len(set(f)) == n
def sq(n): return math.isqrt(n)**2 == n


H = Q(1, 2); REALS = [Q(k, 10) for k in range(-40, 41)] + [Q(k) for k in range(5, 10)] + [Q(-7)]
def verdicts():
    """Every 'Reflexive ... Symmetric ... Transitive' line, in the order of the page."""
    N = range(1, 60); r2 = rt(2); T14 = range(1, 15); V = {}
    V["1.1", 2] = [props(N, lambda x, y: x > y), props(N, lambda x, y: x + y == 10), props(N, lambda x, y: sq(x*y)), props(N, lambda x, y: x + 4*y == 10)]; V["1.1", 3] = [props(N, lambda x, y: 2*x + y == 41)]
    irr = lambda v: not sp.nsimplify(v).is_rational
    V["J", 1] = [props(N, lambda a, b: 2*a + 3*b == 30)]; V["J", 2] = [props(range(1, 6), lambda a, b: abs(a*a - b*b) < 8)]
    V["J", 18] = [props([Q(k, 4) for k in range(-16, 17)], lambda a, b: 1 + a*b > 0), props([0, 1, 2, r2, 2*r2, 1 + r2], lambda a, b: irr(a - b + r2))]
    V["A", 1] = [props(T14, lambda x, y: 3*x - y == 0), props(N, lambda x, y: y == x + 5 and x < 4), props(range(1, 7), lambda x, y: y % x == 0), props(range(-6, 7), lambda x, y: isinstance(x - y, int)),
                 props(range(12), lambda x, y: x % 3 == y % 3), props(range(12), lambda x, y: x % 4 == y % 4), props(range(150, 190), lambda x, y: x - y == 7), props(range(6), lambda x, y: (x, y) in {(0, 1), (2, 3)}), props(range(6), lambda x, y: (x, y) in {(0, 1), (1, 2), (3, 4)})]
    V["A", 3] = [props(range(1, 7), lambda a, b: b == a + 1)]; V["A", 5] = [props(REALS, lambda a, b: a <= b**3)]; F15 = {(1, 2), (2, 2), (1, 1), (4, 4), (1, 3), (3, 3), (3, 2)}; V["A", 15] = [(refl(F15, range(1, 5)), symm(F15), trans(F15))]
    subsets = [frozenset(c) for k in range(4) for c in combinations((1, 2, 3), k)]; V["C", 3] = [props(subsets, lambda a, b: a <= b)]; return V
def fun(dom, f, cod=None, reach=None): L = [f(x) for x in dom]; return len(set(L)) == len(L), (set(cod) <= set(L)) if reach is None else reach
def fverdicts():
    """Every 'One-one ... Onto' line. For a rule on R the onto test solves f(x) = y for many y."""
    Z = range(-30, 31); NN = range(1, 61); y9 = range(1, 31); I = [Q(k, 20) for k in range(-20, 21)]; s = lambda y: math.copysign(math.sqrt(abs(y)), y); V = {}; one = [Q(k, 7) for k in range(-40, 41)]
    V["1.2", 2] = [(fun(I, lambda x: x/2, I)), fun(I, abs, I), fun(I, lambda x: x*abs(x), reach=all(abs(s(y)*abs(s(y)) - y) < 1e-12 and -1 <= s(y) <= 1 for y in I)), fun(I, lambda x: x*x, I)]
    V["1.2", 5] = [fun(Z, lambda x: x**3, range(-9, 10)), fun(Z, lambda x: x + 2, range(-9, 10)), fun(Z, lambda x: 2*x + 1, range(-9, 10)), fun(Z, lambda x: x*x + 1, range(-9, 10))]
    p = lambda x: 2*x if x > 3 else x*x if x > 1 else 3*x; inv = lambda y: y/3 if y <= 3 else y/2 if y > 6 else math.sqrt(y)
    V["J", 10] = [fun([Q(k, 4) for k in range(-40, 41)], p, reach=all(abs(p(inv(y)) - y) < 1e-9 for y in one))]; V["B", 1] = [fun(NN, lambda x: Q(1, x), [Q(2)])]
    V["B", 2] = [fun(NN, lambda x: x*x, y9), fun(Z, lambda x: x*x, Z), fun(one, lambda x: x*x, one), fun(NN, lambda x: x**3, y9), fun(Z, lambda x: x**3, range(-9, 10))]
    V["B", 7] = [fun(one, lambda x: 3 - 4*x, reach=all(3 - 4*((3 - y)/4) == y for y in one)), fun(one, lambda x: 1 + x*x, [Q(0)])]; V["B", 9] = [fun(NN, lambda n: (n + 1)//2, y9)]
    g = lambda x: (x - 2)/(x - 3); V["B", 10] = [fun([x for x in one if x != 3], g, reach=all(g(3 + 1/(y - 1)) == y for y in one if y != 1))]; V["B", 11] = [fun(one, lambda x: x**4, [Q(-1)])]; V["B", 12] = [fun(one, lambda x: 3*x, reach=True)]; return V


def number_lines():
    """The Answer lines. A list holds the values of the $...$ parts in order; a function gets the whole line and returns True or False."""
    E4, E5, S3 = equivalences(4), equivalences(5), list(every_relation(3)); xs = [R(k, 7) for k in (-9, -2, 3, 11)]; T = {}
    def poly(*F):                                         # each printed rule is compared with the computed function at four values
        def test(line): segs = [s.split("=")[-1] for s in re.findall(r"\$([^$]+)\$", line)]; return len(segs) == len(F) and all(same(ev(s, x=x), f(x)) for s, f in zip(segs, F) for x in xs)
        return test
    f, g = lambda x: x*x + 3*x + 1, lambda x: 2*x - 3; q = lambda x: x*x - 3*x + 2; F, G = {1: 2, 3: 5, 4: 1}, {2: 3, 5: 1, 1: 3}
    T["1.1"] = {1: [min(len(P) - 3 for P in every([("a", "a"), ("b", "c"), ("a", "b")], "abc") if refl(P, "abc") and trans(P))], 4: lambda s: pairs(s) == {(c, d) for c in range(1, 10) for d in range(1, 10) if 2 + d == 5 + c}}
    T["1.3"] = {1: poly(lambda x: f(g(x)), lambda x: g(f(x)), lambda x: f(f(x)), lambda x: g(g(x))), 2: lambda s: [pairs(t) for t in s.split(" and ")] == [{(a, G[b]) for a, b in F.items()}, {(a, F[b]) for a, b in G.items()}], 3: poly(lambda x: q(q(x))), 4: lambda s: s.strip() == "$(f \\circ f)(x) = x$ for every $x$ in $[0, 1]$"}
    def undo(*F):                                         # f(printed inverse) must give x back
        def test(line): segs = [s.split("=")[-1] for s in re.findall(r"\$([^$]+)\$", line)]; return len(segs) == len(F) and all(same(h(ev(s, x=x)), x) for s, (h, X) in zip(segs, F) for x in X)
        return test
    m4 = {"a": "b", "b": "d", "c": "a", "d": "c"}; big = [R(20), R(9), R(13, 2)]
    T["1.4"] = {1: undo((lambda x: 2*x - 3, xs)), 2: lambda s: pairs(s) == {(b, a) for a, b in m4.items()}, 3: undo((lambda x: x**3 + 5, big), (lambda x: 4 - (x - 7)**3, [R(1), R(-4), R(7, 2)]))}
    h = lambda x: x/rt(1 + x*x); pc = lambda x: 2*x if x > 3 else x*x if x > 1 else 3*x; t = lambda x: 1/(1 - x); v = sp.Integer(3)
    for _ in range(100): v = t(v)
    sb = lambda x: (3*x + 2)/(5*x - 3); rs = 0; sy = 0; both = 0
    for bits in product((0, 1), repeat=16):                 # all relations on {1, 2, 3, 4} as 4 x 4 tables
        a = all(bits[5*i] for i in range(4)); b = all(bits[4*i + j] == bits[4*j + i] for i in range(4) for j in range(i)); rs += a; sy += b; both += a and b
    T["J"] = {2: [len(rel(range(1, 6), lambda a, b: abs(a*a - b*b) < 8))], 3: [rs, sy, both, sy - both], 4: [sum((1, 2) in P and (1, 3) not in P for P in E5)], 5: [count(5, 6, inj), count(5, 6, lambda f: inj(f) and onto(6)(f)), count(5, 2, onto(2))],
              6: [count(4, 6, lambda f: inj(f) and f[0] + f[1] == 7)], 7: [count(6, 4, onto(4))], 8: poly(lambda x: (3*x*x - 5)/((3*x*x - 5)**2 + 1)), 9: poly(lambda x: h(h(h(x)))), 10: [pc(-1) + pc(2) + pc(4)],
              11: lambda s: r"$x \ge 1$" in s and undo((lambda x: (x - 2)**2 + 1 if x >= 2 else 1/R(0), [R(1), R(5), R(3, 2)]))(s.split(",")[0]), 13: lambda s: s.strip() == r"$a \ge 0$" and cubic(), 15: [v],
              16: lambda s: [int(k) for k in re.findall(r"x = (-?\d+)", s)] == [x for x in range(-1, 50) if (x + 1)**2 - 1 == x], 17: [len(rel(range(1, 11), lambda a, b: (a + 3*b) % 4 == 0))],
              20: lambda s: undo((sb, xs))(s.split(" and ")[0]) and s.strip().endswith("(2) = 2$") and sb(sb(R(2))) == 2}
    cls = lambda rule: {x for x in range(13) if rule(x, 1)}; ints = lambda s: {int(k) for k in s.split(",")}
    T["A"] = {9: lambda s: [ints(k) for k in re.findall(r"\\\{([^}]*)\\\}", s)] == [cls(lambda a, b: abs(a - b) % 4 == 0), cls(lambda a, b: a == b)], 14: lambda s: "$y = 2x + c$" in s,
              15: lambda s: s.strip() == "(B)" and verdicts()["A", 15] == [(True, False, True)], 16: lambda s: s.strip() == "(C)" and [a == b - 2 and b > 6 for a, b in ((2, 4), (3, 8), (6, 8), (8, 7))] == [False, False, True, False]}
    T["B"] = {11: lambda s: s.strip() == "(D)" and fverdicts()["B", 11] == [(False, False)], 12: lambda s: s.strip() == "(A)" and fverdicts()["B", 12] == [(True, True)]}
    n6 = sum(refl(P, (1, 2, 3)) and symm(P) and not trans(P) and {(1, 2), (1, 3)} <= P for P in S3); n7 = sum((1, 2) in P for P in equivalences(3)); opt = {1: "(A)", 2: "(B)", 3: "(C)", 4: "(D)"}
    T["C"] = {4: lambda s: s.strip() == "$n!$" and all(count(n, n, onto(n)) == math.factorial(n) for n in range(1, 7)), 6: lambda s: s.strip() == f"{opt[n6]} ${n6}$", 7: lambda s: s.strip() == f"{opt[n7]} ${n7}$"}
    return T
def every(must, A):
    free = [p for p in product(A, A) if p not in must]
    for bits in product((0, 1), repeat=len(free)): yield set(must) | {p for p, b in zip(free, bits) if b}
def cubic():
    f = lambda x, a: x**3 + a*x; X = [Q(k, 10) for k in range(-60, 61)]
    return all(all(f(u, a) < f(v, a) for u, v in zip(X, X[1:])) for a in (Q(0), Q(1, 50), Q(3))) and all(abs(f(math.sqrt(-a), a)) < 1e-9 for a in (-0.01, -2, -9))


def verdict_check(B, V, words):
    pat = re.compile(r"\. ".join(f"{w}: (yes|no)" for w in words)); seen = {(h, q) for h in B for q in B[h] if pat.search(B[h][q])}
    ok(seen == set(V), f"{words}: {seen ^ set(V)}")
    for (h, q), want in V.items():
        got = [tuple(x == "yes" for x in m) for m in pat.findall(B[h][q])]; ok(got == [tuple(map(bool, w)) for w in want], f"{h} Q{q}: notes say {got}, recomputed {want}")
def answer_line(text): return re.search(r"\*\*Answer:\*\* (.*)", text).group(1)
def line_check(line, want, what):
    if callable(want): ok(want(line), f"{what}: {line}"); return
    segs = re.findall(r"\$([^$]+)\$", line); ok(len(segs) == len(want), f"{what}: {len(segs)} answers printed, {len(want)} recomputed")
    for s, w in zip(segs, want): ok(same(ev(s), w), f"{what}: notes say {s}, recomputed {w}")


# ---------------------------------------------------------------- the teaching: (from, to, texts that must stand there, each with a recomputed number)
def values():
    B = [len(equivalences(n)) for n in range(1, 7)]; S3 = list(every_relation(3)); A = range(1, 7)
    yield "**Example 2.**", "**Example 3.**", "$(1, 3) \\notin R$"
    yield "**Example 7.**", "**Example 8.**", "$[1] = \\{1, 3, 5, 7\\}$", "$[2] = \\{2, 4, 6\\}$"
    yield "**Example 15.**", "**Example 16.**", *(f"({k}) = g({f}) = {g}$" for k, f, g in ((2, 3, 7), (3, 4, 7), (4, 5, 11), (5, 5, 11)))
    yield "**The order matters:**", "**Brackets", f"= {round(1.18*(1100 - 100))}$", f"= {round(1.18*1100 - 100)}$", f"${round(1.18*1100)} - 100"
    yield "**Example 19.**", "> [!TIP]", f"= {len(closure({(1, 2), (3, 2), (4, 5)}, A))}$"
    good = [P for P in S3 if {(1, 2), (2, 3)} <= P and refl(P, (1, 2, 3)) and trans(P) and not symm(P)]; yield "**Example 20.**", "### J3", f"The answer is ${len(good)}$"
    yield "### J3", "**With conditions", f"has ${B[2]}$ equivalence", "| " + " | ".join(f"${b}$" for b in B) + " |", f"1 \\times 5 = {B[3]}$"
    E4 = equivalences(4); yield "**Example 21.**", "### J4", f"$B_3 = {sum((1, 2) in P for P in E4)}$", f"= {sum((1, 2) not in P for P in E4)}$"
    yield "**Example 24.**", "**Order in", f"= {count(6, 3, onto(3))}$", f"= {count(6, 3, lambda f: len(set(f)) < 3)}$"
    yield "**Order in the outputs.**", "**Example 25.**", f"= {count(3, 5, lambda f: f[0] < f[1] < f[2])}$", f"= {count(3, 5, lambda f: f[0] <= f[1] <= f[2])}$"
    twice = lambda f: all(f[f[i] - 1] == i + 1 for i in range(len(f))); yield "**Example 25.**", "### J6", f"Total ${count(4, 4, twice)}$"
    r5 = lambda a: a*a % 5; yield "**Worked example 1.**", "**Worked example 2.**", f"= {sum(r5(a) == r5(b) for a in range(1, 11) for b in range(1, 11))}$"
    yield "**Worked example 2.**", "**Worked example 3.**", f"24 + 36 = {count(5, 4, lambda f: onto(4)(f) and f[0] == 1)}$", f"= {count(5, 4, onto(4))}$", f"4! = {count(5, 4, lambda f: f[0] == 1 and len(set(f[1:])) == 4)}$", f"+ 3 = {count(5, 4, lambda f: f[0] == 1 and set(f[1:]) == {2, 3, 4})}$"
    yield "**Worked example 4.**", "**Worked example 5.**", f"= {count(6, 6, lambda f: all(f[f[f[i] - 1] - 1] == i + 1 for i in range(6)))}$"
    B1 = span("### B. Types", "### C. Mixed"); C5 = lambda x: x*x - x; D5 = lambda x: 2*abs(x - R(1, 2)) - 1; ok(all(C5(x) == D5(x) for x in (-1, 0, 1, 2)), "C5"); yield "**5.** $A = \\{-1", "**6.** $A = \\{1, 2, 3\\}$. How many relations", "| $f(x)$ | " + " | ".join(f"${C5(x)}$" for x in (-1, 0, 1, 2)) + " |", f"$f(3) = {C5(3)}$", f"$g(3) = {D5(3)}$"
    yield "**17.** On $\\mathbb{Z}$", "**18.** Test", "$\\{1, 5, 9\\}$", "$\\{4, 8\\}$"
def examples(L=None):
    for a, b, *bits in L or values():
        t = span(a, b)
        for x in bits: ok(x in t, f"{a}: {x!r} missing")


def identities():
    """Claims in the teaching and in 'show that' answers, tried on numbers."""
    x, y, a, b, c = sp.symbols("x y a b c"); z = lambda e: ok(sp.simplify(e) == 0, f"identity {e}")
    ok(props(range(-9, 10), lambda u, v: (u - v) % 3 == 0) == (True,)*3, "Example 5"); PP = [(p, q) for p in range(1, 7) for q in range(1, 7)]; ok(props(PP, lambda u, v: u[0]*v[1] == u[1]*v[0]) == (True,)*3 and not props(PP + [(0, 0)], lambda u, v: u[0]*v[1] == u[1]*v[0])[2], "Example 6")
    cards = [(s, n) for s in range(4) for n in range(13)]; ok(props(cards, lambda u, v: u[0] % 2 == v[0] % 2 or u[1] == v[1])[2] is False, "cards"); ok(trans({(1, 2)}) and trans({(1, 1)}) and symm({(1, 1)}) and trans(set()), "Example 4")
    ok(props(range(1, 7), lambda u, v: (u, v) in {(1, 2)})[2] and symm({(3, 1), (1, 3), (3, 3)}) and not trans({(3, 1), (1, 3), (3, 3)}) and not refl({(1, 1), (1, 2), (2, 1), (3, 3)}, (1, 2, 3)), "1.1 Q5")
    fams = [("no boy", {}), ("one", {0}), ("two", {0, 1})]; got = [props(range(4), lambda u, v, B=B: u in B and u != v)[2] for _, B in fams]; ok(got == [True, True, False], "J19")
    for k, P in enumerate([re.search(r"- \(" + r + r"\) \$(.*?)\$", span("**10.** Give an example of a relation", "**11.** On the points").split("[!ANSWER]")[1]).group(1) for r in ("i", "ii", "iii", "iv", "v")]):
        P = pairs(P); want = [(0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)][k]; ok((refl(P, (1, 2, 3)), symm(P), trans(P)) == tuple(map(bool, want)), f"A10 ({k + 1})")
    A2 = props(REALS, lambda u, v: u <= v*v); ok(A2 == (False,)*3 and 3 <= 4 and Q(2) <= Q(9, 4) < 3, "A2"); ok(props(REALS, lambda u, v: u <= v) == (True, False, True), "A4"); ok(Q(3) <= Q(27, 8) and Q(3, 2) <= Q(6, 5)**3 == Q(1728, 1000) < 3, "A5"); ok((lambda P: (refl(P, (1, 2, 3)), symm(P), trans(P)))({(1, 2), (2, 1)}) == (False, True, False), "A6")
    ok(props(range(1, 6), lambda u, v: abs(u - v) % 2 == 0) == (True,)*3 and props(range(13), lambda u, v: abs(u - v) % 4 == 0) == (True,)*3, "A8, A9")
    for n in (1, 2, 3):                                      # the table of J2
        L = list(every_relation(n)); A = range(1, n + 1); ok([len(L), sum(refl(P, A) for P in L), sum(symm(P) for P in L), sum(refl(P, A) and symm(P) for P in L)] == [2**(n*n), 2**(n*n - n), 2**(n*(n + 1)//2), 2**(n*(n - 1)//2)], "J2")
    for i in range(1, 6): ok(len(equivalences(i + 1)) == sum(math.comb(i, k)*len(equivalences(k)) for k in range(i + 1)), "J3")
    for m in range(1, 6):
        for n in range(1, 5): ok(count(m, n, inj) == math.perm(n, m) and count(m, n, onto(n)) == (sum((-1)**k*math.comb(n, k)*(n - k)**m for k in range(n + 1)) if m >= n else 0), "J5")
        ok(count(m, 2, onto(2)) == 2**m - 2 and (m > 4 or count(m + 1, m, onto(m)) == math.comb(m + 1, 2)*math.factorial(m)), "J5")
    f = lambda t: 1 + t if t <= 2 else 3 - t; ok(all(f(f(t)) == (2 + t if t <= 1 else 2 - t if t <= 2 else 4 - t) for t in [Q(k, 20) for k in range(61)]), "Example 27")
    t = lambda u: 1/(1 - u); z(t(t(x)) - (x - 1)/x); z(t(t(t(x))) - x); z(x/(1 + x)/(1 + x/(1 + x)) - x/(1 + 2*x)); g = lambda u: u*u - 2*u + 6; z(g(2*x + 3) - 4*x*x - 8*x - 9); z(2*(3*x*x - 2) + 3 - 6*x*x + 1)
    s = lambda u: (a*u + b)/(c*u - a); z(s(s(x)) - x); s5 = (rt(5) - 1)/2; ok(all(same(1 - v**2, sp.sqrt(1 - v)) for v in (0, 1, s5)), "Example 29"); z(x**3 + 2*x - y**3 - 2*y - (x - y)*(x*x + x*y + y*y + 2)); z(x*x + x*y + y*y - (x + y/2)**2 - 3*y*y/4)
    z((x*x - 2)**2 - 2 - x - (x*x - x - 2)*(x*x + x - 1)); e = (-1 + rt(5))/2; ok(same(e**2 - 2, (-1 - rt(5))/2), "Worked example 5"); ok(all((v + 4/v + sp.sqrt((v + 4/v)**2 - 16))/2 == v for v in (R(2), R(4), R(7, 2))) and r"f^{-1}(x) = \frac{x + \sqrt{x^2 - 16}}{2}$. Check: $f(4) = 5$" in NOTES, "Worked example 3")
    X = [Q(k, 8) for k in range(-80, 81)]; w = lambda A: [A*u + abs(u - 1) + abs(u - 3) for u in X]; mono = lambda L: all(p < q for p, q in zip(L, L[1:])) or all(p > q for p, q in zip(L, L[1:]))
    ok(all(mono(w(A)) for A in (Q(21, 10), Q(-21, 10), 5)) and not any(mono(w(A)) for A in (-2, 0, 1, Q(-3, 2), 2)), "Worked example 6"); z((x - 2)**2 + 3 - (x*x - 4*x + 7)); ok(R(8, 7) == (3*2 + 2)/R(7) and (R(24, 7) + 2)/(R(40, 7) - 3) == 2, "J20")
    for v in (R(-3, 5), R(1, 9), R(6, 7)): u = sp.log((1 + v)/(1 - v), 10)/2; ok(same((10**u - 10**-u)/(10**u + 10**-u), v), "J14")
    for v in (R(-3, 5), R(1, 9), R(0), R(6, 7)): u = v/(1 - v) if v >= 0 else v/(1 + v); ok(u/(1 + abs(u)) == v, "C1")
    sw = lambda n: n + 1 if n % 2 else n - 1; ok(all(sw(sw(n)) == n for n in range(1, 99)), "Example 12"); ok(math.isclose(math.hypot(3, 4), 5) and math.hypot(5, 12) == 13 and math.hypot(6, 8) == 10, "A12")
    ok(all(count(3, 3, lambda f: inj(f) != onto(3)(f)) == 0 for _ in [0]), "Example 13")


# ---------------------------------------------------------------- tests
def tent(x): return 2*x if x <= H else 2 - 2*x
def tests(T):
    q = lambda L, n: T[L - 1]["q"][n - 1]; K = {}; E = equivalences
    K[1, 3] = first(lambda x: 3*x - 4 == 11); K[1, 4] = (3 + 2)**2; K[1, 7] = count(3, 5, inj); K[1, 8] = count(4, 4, onto(4))
    D = {(k, k) for k in range(1, 5)} | {(1, 2), (2, 1), (2, 3), (3, 2), (3, 4), (4, 3)}; K[2, 1] = min(len(P) - len(D) for P in E(4) if D <= P); up = lambda x: x*x if x < 0 else -x; K[2, 2] = first(lambda x: up(x) == 4) + first(lambda x: up(x) == -3)
    K[2, 4] = sum(len(P) == 2 for P in partitions([1, 2, 3, 4])); K[2, 5] = sum(refl(P, (1, 2, 3)) and not symm(P) for P in every_relation(3)); K[2, 6] = count(4, 3, onto(3)); a, b = [(a, b) for a in range(1, 9) for b in range(-9, 10) if a*a == 9 and a*b + b == 8][0]; K[2, 8] = 5*a + b
    K[3, 1] = len(closure({(1, 2), (2, 3), (4, 5), (6, 5)}, range(1, 8))); K[3, 2] = count(4, 7, lambda f: inj(f) and f[0] < f[1]); K[3, 3] = [x for x in range(3, 60) if x*x - 6*x + 14 == 21][0]; v = R(5)
    for _ in range(10): v = (v - 1)/(v + 1)
    K[3, 5] = v; K[3, 6] = count(5, 5, lambda f: all(f[f[i] - 1] == i + 1 for i in range(5)) and sum(f[i] == i + 1 for i in range(5)) == 1); K[3, 7] = len(rel(range(1, 13), lambda a, b: sq(a*b))); K[3, 8] = first(lambda x: x**3 + x - 8 == x); K[3, 9] = count(5, 3, lambda f: onto(3)(f) and f[0] == 3)
    K[4, 1] = sum(len(P) == 12 for P in E(6)); K[4, 2] = count(5, 3, lambda f: onto(3)(f) and f[0] < f[1]); K[4, 3] = count(5, 5, lambda f: all(f[y - 1] == y for y in f) and f[0] != 1)
    roots = {Q(k, d) for d in (7, 9) for k in range(d + 1) if tent(tent(tent(Q(k, d)))) == Q(k, d)}; grid = [Q(k, 8) for k in range(9)]; h3 = lambda x: tent(tent(tent(x))); cross = 0
    for l, r in zip(grid, grid[1:]): p, s = h3(l), (h3(r) - h3(l))/(r - l); u = (p - s*l)/(1 - s); ok(l <= u <= r and h3(u) == u and h3((l + r)/2) == (h3(l) + h3(r))/2, "tent"); cross += 1; ok(u in roots, "tent roots")
    ok(len(roots) == cross, "T4 Q4"); K[4, 4] = len(roots); s = sum(x for x in roots if tent(x) != x); K[4, 5] = s.numerator + s.denominator
    u = sp.Symbol("u"); K[4, 7] = sum(1 for k in range(-20, 21) if sp.discriminant(R(3, 4)*u*u + k*u + 3, u) <= 0); f3 = lambda x: x**3 + 3*x*x + 3*x + 1; ok(sp.expand((u + 1)**3) == sp.expand(f3(u)), "T4 Q7")
    a, b, d = sp.symbols("a b d"); so = sp.solve([b - d, a + b - 3*(1 + d), 3*a + b], [a, b, d]); F = lambda x: (so[a]*x + so[b])/(x + so[d]); w = R(2)
    for _ in range(100): w = F(w)
    ok((F(R(0)), F(R(1)), F(R(3))) == (1, 3, 0), "T4 Q8"); K[4, 8] = w
    PP = [(p, r) for p in range(1, 7) for r in range(1, 7)]; K[4, 9] = sum(w[0]*v[1] == w[1]*v[0] for v in PP for w in PP)
    seen = {(L, n) for L in range(1, 5) for n in range(1, 11) if "n" in q(L, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (L, n), v in K.items(): ok(same(R(str(q(L, n)["n"])), R(v.numerator, v.denominator) if isinstance(v, Q) else v), f"T{L} Q{n}: {q(L, n)['n']}, recomputed {v}")
    def choose(L, n, right): o = q(L, n)["o"]; m = q(L, n).get("m", 1); got = [bool(right(s.strip("$"))) for s in o]; ok(got == [True]*m + [False]*(len(o) - m), f"T{L} Q{n}: {got}")
    say = {(1, 1, 1): "an equivalence relation", (1, 1, 0): "reflexive and symmetric, but not transitive", (1, 0, 1): "reflexive and transitive, but not symmetric", (0, 1, 1): "symmetric and transitive, but not reflexive"}
    P = {(1, 1), (2, 2), (3, 3), (4, 4), (1, 3), (3, 1)}; choose(1, 1, lambda s: s == say[refl(P, range(1, 5)), symm(P), trans(P)]); ok(props(range(20), lambda a, b: a < b) == (False, False, True), "T1 Q2"); choose(1, 2, lambda s: s == "transitive only")
    X = [k/8 for k in range(-60, 61)] + [2*math.pi]; C = {"$5 - 2x$": lambda x: 5 - 2*x, "$x^2 - 2x$": lambda x: x*x - 2*x, "$|x - 1|$": lambda x: abs(x - 1), r"$\cos x$": lambda x: round(math.cos(x), 12)}; choose(1, 5, lambda s: inj([C[f"${s}$"](x) for x in X]))
    kind = lambda i, o: {(True, True): "one-one and onto", (True, False): "one-one but not onto", (False, True): "onto but not one-one", (False, False): "neither one-one nor onto"}[i, o]; choose(1, 6, lambda s: s == kind(inj("aba"), set("aba") == set("ab")))
    choose(1, 9, lambda s: (int(s) - 3) % 5 == 0); dom = {r"(-\infty, 0]": (-99, 0), r"\mathbb{R}": (-99, 99), r"[0, \infty)": (0, 99), r"[-3, \infty)": (-3, 99)}
    def bij(s): d, c = s.split(r" \to "); lo, hi = dom[d]; L = [k/4 for k in range(-396, 397) if lo <= k/4 <= hi]; return inj([x*x for x in L]) and c == r"[-9, \infty)" and 0 in L
    choose(1, 10, bij); pts = [R(5), R(-2), R(7, 3)]; choose(2, 3, lambda s: all(same((2*ev(s, x=x) + 1)/(ev(s, x=x) - 3), x) for x in pts)); choose(2, 7, lambda s: s == r"x$, for $x \ge 1$ only"); hf = lambda n: n//2 if n % 2 == 0 else 0
    choose(2, 9, lambda s: s == kind(*fun(range(-40, 41), hf, range(-9, 10)))); must = {"$g$ is onto": True, "$f$ is onto": True, "$f$ is one-one": True, "$g$ is one-one": True}
    for f in maps(2, 3):
        for g in [g for n in (1, 2) for g in maps(3, n) if len({g[f[0] - 1], g[f[1] - 1]}) == n]: n = max(g); must["$g$ is onto"] &= len(set(g)) == n; must["$f$ is onto"] &= onto(3)(f); must["$f$ is one-one"] &= inj(f); must["$g$ is one-one"] &= inj(g)
    choose(2, 10, lambda s: must.get(s if s[0] == "$" else "$" + s)); choose(3, 4, lambda s: all(same(sp.log(ev(s, x=x) + sp.sqrt(ev(s, x=x)**2 + 1), 2), x) for x in (R(3), R(1, 2), R(2)))) ; choose(3, 10, lambda s: all(2*ev(s, x=x) + 1 == 6*x*x - 4*x + 9 for x in pts))
    grid = [Q(k, 12) for k in range(13)]; ok(all({x for x in [y/2, 1 - y/2] if tent(x) == y} == {y/2, 1 - y/2} for y in grid) and tent(Q(0)) == tent(Q(1)) == 0, "T4 Q6"); choose(4, 6, lambda s: s.startswith("There are infinitely many") or s.startswith("Every $g$"))
    for f in (lambda x: 2*x + 1, lambda x: -2*x - 3): ok(all(f(f(x)) == 4*x + 3 for x in pts) and f(-1) == -1, "T4 Q10")
    choose(4, 10, lambda s: s in ("f$ is one-one", "f$ is onto", "f(-1) = -1"))
def first(c): return next(x for k in range(10**4) for x in (k, -k) if c(x))


def all_checks():
    B = blocks(); verdict_check(B, verdicts(), ("Reflexive", "Symmetric", "Transitive")); verdict_check(B, fverdicts(), ("One-one", "Onto")); W = number_lines()
    for h in B:
        have = {q for q in B[h] if "**Answer:**" in B[h][q]}; ok(have == set(W.get(h, {})), f"{h}: which questions have an Answer line {have ^ set(W.get(h, {}))}")
        for q in have: line_check(answer_line(B[h][q]), W[h][q], f"{h} Q{q}")
    examples(); identities(); tests(TESTS)


def plant():
    """Turn round every verdict, change every number in the Answer lines, the checked numbers of the teaching and every test answer. All must be caught."""
    global NOTES
    keep, bad, tried = NOTES, [], 0
    def attempt(what, f, *a):
        nonlocal tried
        tried += 1
        try: f(*a); bad.append(what)
        except (AssertionError, ValueError, KeyError, SyntaxError, ZeroDivisionError, TypeError, NameError, IndexError): pass
    B, W, V, F = blocks(), number_lines(), verdicts(), fverdicts()
    for v, words in ((V, ("Reflexive", "Symmetric", "Transitive")), (F, ("One-one", "Onto"))):
        for h, q in v:
            for m in re.finditer("|".join(f"(?<={w}: )(yes|no)" for w in words), B[h][q]):
                B2 = {k: dict(d) for k, d in B.items()}; t = B[h][q]; B2[h][q] = t[:m.start()] + {"yes": "no", "no": "yes"}[m.group(0)] + t[m.end():]; attempt(f"{h} Q{q} verdict at {m.start()}", verdict_check, B2, v, words)
    for h in W:
        for q, want in W[h].items():
            line = answer_line(B[h][q])
            for m in re.finditer(r"(?<!\^\{-)\d+", line): attempt(f"{h} Q{q}: {line} at {m.start()}", line_check, line[:m.start()] + str(int(m.group(0)) + 1) + line[m.end():], want, "planted")
            if m := re.match(r"\(([A-D])\)", line): attempt(f"{h} Q{q} option", line_check, "(" + "BCDA"["ABCD".index(m.group(1))] + line[2:], want, "planted")
    L = list(values())
    for a, b, *bits in L:
        i = keep.index(a); j = keep.index(b, i + 5)
        for x in bits:
            t = keep[i:j]; k = t.rindex(x); d = [m for m in re.finditer(r"\d+", x)][-1]
            if t.count(x) > 1: NOTES = keep; continue
            NOTES = keep[:i] + t[:k + d.start()] + str(int(d.group(0)) + 1) + t[k + d.end():] + keep[j:]; attempt(f"{a}: {x}", examples, [(a, b, x)]); NOTES = keep
    for l in range(4):
        for n in range(10):
            T = json.loads(json.dumps(TESTS)); q = T[l]["q"][n]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, T)
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    all_checks(); print(f"class12_math_1: {checks} checks passed")
    if "--plant" in sys.argv: plant()
