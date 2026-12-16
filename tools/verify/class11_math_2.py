"""Recompute the answers in class 11 Maths Ch 2, Relations and Functions (notes and tests).

    python3 tools/verify/class11_math_2.py        (plain Python)

Answers are READ from the published files ("- (i) ..." lines, "**Answer:**" lines) and compared with values worked out here
from the question's own rule. Relations are built pair by pair. A published domain or range such as "(-\\infty, -2) \\cup [4, \\infty)"
is read as a set and tried on a fine grid: the domain against "does the formula have a value?", the range against a dense
sample of outputs, with the end points tried exactly. Every wrong option of a test question is tried in the same way and must fail.
"""
import itertools, json, math, os, re
from fractions import Fraction as Q
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/2.relations-and-functions.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/2.relations-and-functions.json"), encoding="utf-8"))["tests"]
count = 0


def ok(c, what):
    global count
    count += 1
    if not c: raise AssertionError(what)


# ---------------------------------------------------------------- reading
def section(head, n=0):
    i = [m.start() for m in re.finditer(re.escape(head), NOTES)][n]; m = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + m.start()]
def answers(text):
    return {int(m.group(1)): m.group(2).split("[!ANSWER]")[1] for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def parts(ans): return {m.group(1): m.group(2) for m in re.finditer(r"^> - \(([ivx]+)\) (.*)$", ans, re.M)}
def final(ans): return re.search(r"\*\*Answer:\*\* (.*)", ans).group(1)
def has(text, *bits):
    for b in bits: ok(b in text, f"{b!r} not in {text[:150]!r}")


def clean(t):
    for a, b in ((r"\left", ""), (r"\right", ""), (r"\big", ""), (r"\,", ""), (r"\ ", " "), ("$", ""), (r"\text", ""), (r"\mathbb", "")): t = t.replace(a, b)
    return t
def num(t):
    t = clean(t).strip(); m = re.fullmatch(r"(-?)\\frac\{(-?\d+)\}\{(\d+)\}", t)
    if m: return Q(int(m.group(2)), int(m.group(3))) * (-1 if m.group(1) else 1)
    if "infty" in t: return -math.inf if t.startswith("-") else math.inf
    return Q(t)


class RSet:
    r"""'(-\infty, -2) \cup [4, \infty)', '\mathbb{R} - \{1, 4\}', '\{2, 3\}', '\mathbb{R}', '\varnothing'."""
    def __init__(s, t):
        t = clean(t).strip().rstrip("."); s.t, s.iv, s.pts, s.out = t, [], set(), set()
        if t.startswith("{R}"):
            s.iv = [(-math.inf, math.inf, False, False)]
            if "-" in t: s.out = {num(v) for v in re.search(r"\\\{(.*)\\\}", t).group(1).split(", ")}
            return
        if t == r"\varnothing": return
        for piece in t.split(r" \cup "):
            if piece.startswith(r"\{"): s.pts |= {num(v) for v in piece[2:-2].split(", ")}; continue
            m = re.fullmatch(r"([\[(])(.+), (.+)([\])])", piece.strip()); assert m, t
            s.iv.append((num(m.group(2)), num(m.group(3)), m.group(1) == "[", m.group(4) == "]"))
    def __contains__(s, x):
        return x in s.pts or (x not in s.out and any((a < x or (c and x == a)) and (x < b or (d and x == b)) for a, b, c, d in s.iv))
    def ends(s): return {e for a, b, _, _ in s.iv for e in (a, b) if abs(e) != math.inf} | s.pts | s.out


def exists(f, x):
    try: v = f(x)
    except (ValueError, ZeroDivisionError): return False
    return isinstance(v, (int, float, Q)) and v == v
GRID = [Q(k, 60) for k in range(-720, 721)]
def dom_ok(t, f): s = RSet(t); return all((x in s) == exists(f, x) for x in list(GRID) + list(s.ends()))
def ran_ok(t, f, hit=(), miss=(), xs=None):
    """hit: {y: x} every included end point with an input that gives it; miss: end points that are not outputs."""
    s = RSet(t); xs = xs or [k/400 + 1e-7 for k in range(-40000, 40001)] + [k/4000.3 for k in range(-12000, 12001)] + [n + d*10**(-k/200) for n in range(-12, 13) for d in (1, -1) for k in range(1400)]
    ys = sorted(f(x) for x in xs if exists(f, x)); import bisect
    for k in range(-160, 161):
        y = k/20 + 0.013; i = bisect.bisect(ys, y); near = min([abs(ys[j] - y) for j in (i - 1, i) if 0 <= j < len(ys)] or [9])
        edge = min([abs(y - float(e)) for e in s.ends()] or [9])
        if edge < 0.03: continue
        if (near < 0.012) != (y in s): return False
    hit = dict(hit); return all(abs(f(x) - float(y)) < 1e-9 and y in s for y, x in hit.items()) and all(y not in s for y in miss) and set(hit) | set(miss) == s.ends()


PAIR = re.compile(r"\((-?\w+(?:, -?\w+)+)\)")
def pairs(t): return {tuple(int(v) if re.fullmatch(r"-?\d+", v) else v for v in m.group(1).split(", ")) for m in PAIR.finditer(clean(t))}
def ints(t): return {int(v) for v in re.search(r"\\\{([^{}]*)\\\}", t).group(1).replace(r"\dots, ", "").split(", ")}
R = range; sqrt, log, fl = math.sqrt, math.log, math.floor
def isfun(p, A=None): f = [a for a, _ in p]; return len(f) == len(set(f)) and (A is None or set(f) == set(A))
def functions(m, B): return itertools.product(B, repeat=m)
prime = lambda n: n > 1 and all(n % d for d in R(2, n))

# ---------------------------------------------------------------- exercises
A, B, C, D = (answers(section(h)) for h in ("### A. Ordered", "### B. Relations", "### C. Functions", "### D. Mixed"))
ok([len(v) for v in (A, B, C, D)] == [10, 9, 5, 12], "36 exercises")
X = [Q(k, 3) for k in R(-30, 30)]
ok(re.findall(r"= (\d+)", final(A[1])) == [str(next(x for x in X if x/3 + 1 == Q(5, 3))), str(next(y for y in X if y - Q(2, 3) == Q(1, 3)))], "A1"); ok(final(A[2]) == f"${3*3}$", "A2")
G, H = [7, 8], [5, 4, 2]; p = parts(A[3]); ok(pairs(p["i"]) == set(itertools.product(G, H)) and pairs(p["ii"]) == set(itertools.product(H, G)), "A3"); ok(not set(itertools.product(G, H)) & set(itertools.product(H, G)), "A3 common")
p = parts(A[4]); ok(p["i"].startswith("False") and p["ii"].startswith("True") and p["iii"].startswith("True") and pairs(p["i"].split("Q = ")[1]) == set(itertools.product("mn", "nm")), "A4")
ok(pairs(final(A[5])) == set(itertools.product((-1, 1), repeat=3)), "A5"); ok(final(A[6]) == r"$A = \{a, b\}$, $B = \{x, y\}$", "A6")
p = parts(A[7]); ok(pairs(p["ii"].split(". In")[0]) == set(itertools.product((1, 2), (5, 6))) <= set(itertools.product(R(1, 5), R(5, 9))) and not set(R(1, 5)) & {5, 6}, "A7")
AB = sorted(itertools.product((1, 2), (3, 4))); got = [frozenset(pairs(t)) for t in re.findall(r"\\\{(\([^{}]*\))\\\}", A[8].split("2. With")[1])]
ok(set(got) | {frozenset(), frozenset(AB)} == {frozenset(c) for r in R(5) for c in itertools.combinations(AB, r)} and len(got) == 14 and "$16$" in final(A[8]), "A8")
ok(final(A[9]) == r"$A = \{x, y, z\}$, $B = \{1, 2\}$", "A9"); ok(pairs(final(A[10])) == set(itertools.product((-1, 0, 1), repeat=2)) - {(-1, 0), (0, 1)}, "A10")

r = {(x, y) for x in R(1, 15) for y in R(1, 15) if 3*x - y == 0}; p = parts(B[1]); ok(ints(p["i"]) == {a for a, b in r} and ints(p["iii"]) == {b for a, b in r} and r"\{1, 2, 3, \dots, 14\}" in p["ii"] and pairs(B[1].split("> - (i)")[0]) == r, "B1")
r = {(x, x + 5) for x in R(1, 4)}; p = parts(B[2]); ok(pairs(p["i"]) == r and ints(p["ii"]) == {a for a, b in r} and ints(p["iii"]) == {b for a, b in r}, "B2")
ok(pairs(final(B[3])) == {(x, y) for x in (1, 2, 3, 5) for y in (4, 6, 9) if (x - y) % 2}, "B3")
r = {(x, y) for x in (5, 6, 7) for y in (3, 4, 5) if y == x - 2}; p = parts(B[4]); ok("y = x - 2" in p["i"] and pairs(p["ii"]) == r and ints(p["iii"]) == {5, 6, 7} and ints(p["iv"]) == {3, 4, 5}, "B4")
S5 = (1, 2, 3, 4, 6); r = {(a, b) for a in S5 for b in S5 if b % a == 0}; p = parts(B[5]); ok(pairs(p["i"]) == r and ints(p["ii"]) == set(S5) == ints(p["iii"]), "B5")
p = parts(B[6]); ok(ints(p["i"]) == set(R(6)) and ints(p["ii"]) == {x + 5 for x in R(6)}, "B6"); ok(pairs(final(B[7])) == {(x, x**3) for x in R(10) if prime(x)}, "B7"); ok(final(B[8]) == f"${2**(3*2)}$", "B8"); has(final(B[9]), r"domain $= \mathbb{Z}$, range $= \mathbb{Z}$")

p = parts(C[1]); c1 = {(k, 1) for k in (2, 5, 8, 11, 14, 17)}; c2 = {(2*k, k) for k in R(1, 8)}
q = section("### C. Functions").split("[!ANSWER]")[0]; rel = {m.group(1): pairs(m.group(2)) for m in re.finditer(r"^- \(([ivx]+)\) (.*)$", q, re.M)}
ok(rel["i"] == c1 and rel["ii"] == c2 and rel["iii"] == {(1, 3), (1, 5), (2, 5)}, "C1 question")
for k in rel: ok(p[k].startswith("Yes") == isfun(rel[k]), f"C1 {k}")
for k in ("i", "ii"): d, g = re.findall(r"\\\{[^{}]*\\\}", p[k]); ok(ints(d) == {a for a, b in rel[k]} and ints(g) == {b for a, b in rel[k]}, f"C1 {k} sets")
def after(line, word): return re.search(word + r"[^$]*\$([^$]*)\$", line).group(1).split("= ")[-1]
p = parts(C[2]); f = lambda x: -abs(x); ok(dom_ok(after(p["i"], "domain is"), f) and ran_ok(after(p["i"], "range is"), f, {0: 0}), "C2 i"); f = lambda x: sqrt(9 - x*x); ok(dom_ok(after(p["ii"], "domain is"), f) and ran_ok(after(p["ii"], "range is"), f, {0: 3, 3: 0}), "C2 ii")
p = parts(C[3]); ok([int(re.findall(r"= (-?\d+)\$", v)[-1]) for v in p.values()] == [2*x - 5 for x in (0, 7, -3)], "C3")
t = lambda c: Q(9*c, 5) + 32; p = parts(C[4]); ok(p["i"].endswith(f"= {t(0)}$") and r"\frac{412}{5}$" in p["ii"] and t(28) == Q(412, 5) == Q(824, 10) and p["iii"].endswith(f"= {t(-10)}$") and "= 100$" in p["iv"] and t(100) == 212, "C4")
p = parts(C[5]); f = lambda x: 2 - 3*x if x > 0 else math.log(-1); ok(ran_ok(after(p["i"], "range is"), f, {}, [2]), "C5 i"); ok(ran_ok(after(p["ii"], "range is"), lambda x: x*x + 2, {2: 0}), "C5 ii"); ok(ran_ok(after(p["iii"], "range is"), lambda x: x), "C5 iii")

ok(3**2 == 9 == 3*3 and 2**2 == 4 != 3*2 == 6, "D1"); has(D[1], "heights 4 and 6", "(3, 9)"); ok(Q(final(D[2]).strip("$")) == (Q(11, 10)**2 - 1)/(Q(11, 10) - 1), "D2")
ok(dom_ok(final(D[3]), lambda x: (x*x + 2*x + 1)/(x*x - 8*x + 12)), "D3")
for k, f, h in ((4, lambda x: sqrt(x - 1), {0: 1}), (5, lambda x: abs(x - 1), {0: 1})): p = parts(D[k]); ok(dom_ok(after(p["i"], "domain is"), f) and ran_ok(after(p["ii"], "range is"), f, h), f"D{k}")
ok(ran_ok(final(D[6]), lambda x: x*x/(1 + x*x), {0: 0}, [1]), "D6")
p = parts(D[7]); ok(p["i"].endswith("= 3x - 2$") and p["ii"].endswith("= -x + 4$") and all(x + 1 + 2*x - 3 == 3*x - 2 and x + 1 - (2*x - 3) == -x + 4 for x in X) and r"x \ne \frac{3}{2}" in p["iii"], "D7")
a_, b_ = next((a, b) for a in R(-9, 9) for b in R(-9, 9) if all(a*x + b == y for x, y in ((1, 1), (2, 3), (0, -1), (-1, -3)))); ok(final(D[8]) == f"$a = {a_}$, $b = {b_}$", "D8")
p = parts(D[9]); r = lambda a, b: a == b*b; ok(all(v.startswith("No") for v in p.values()) and not r(2, 2) and r(4, 2) and not r(2, 4) and r(16, 4) and not r(16, 2), "D9")
f10 = {(1, 5), (2, 9), (3, 1), (4, 5), (2, 11)}; p = parts(D[10]); ok(p["i"].startswith("Yes") == all(a in R(1, 5) and b in (1, 5, 9, 11, 15, 16) for a, b in f10) and p["ii"].startswith("No") and not isfun(f10), "D10")
ok(final(D[11]).startswith("No") and 1*1 == (-1)*(-1) and 1 + 1 != -1 - 1, "D11"); ok(ints(final(D[12])) == {max(q for q in R(2, n + 1) if n % q == 0 and prime(q)) for n in R(9, 14)}, "D12")

# ---------------------------------------------------------------- practice (board)
c = [answers(section("### Check yourself", i)) for i in R(6)]; ok([len(v) for v in c] == [2, 3, 3, 3, 2, 15], "28 practice questions")
m = re.findall(r"\\frac\{(\d+)\}\{(\d+)\}", final(c[0][1])); a, b = (Q(int(x), int(y)) for x, y in m); ok(2*a + b == 8 and a - b == 3, "1.1")
p = parts(c[0][2]); ok(pairs(p["i"]) == set(itertools.product((0, 1), {2, 3, 4} & {3, 5})) and pairs(p["ii"]) == set(itertools.product((0, 1), {2, 3, 4, 5})), "1.2")
p = parts(c[1][1]); W = set(itertools.product(R(1, 6), repeat=2)); ok([pairs(v) for v in p.values()] == [{w for w in W if sum(w) == 5}, {w for w in W if sum(w) < 5}, {w for w in W if sum(w) > 8}], "2.1")
r = {(x, x + 6//x) for x in R(1, 6) if 6 % x == 0}; ok(pairs(c[1][2].split("R = ")[1]) == r and [ints(v) for v in re.findall(r"\\\{[^{}]*\\\}", final(c[1][2]))] == [{a for a, b in r}, {b for a, b in r}], "2.2"); ok(pairs(final(c[1][3])) == {(x, y) for x in R(-8, 9) for y in R(-8, 9) if x*x + y*y == 64}, "2.3")
ok([v.startswith("Yes") for v in parts(c[2][1]).values()] == [False, True, True, True, False], "3.1")
p = parts(c[2][2]); f, g = (lambda x: x*x + 7), (lambda x: 3*x + 5); ok(p["i"].endswith(f"is ${f(3) + g(-5)}$.") and r"\frac{1363}{4}$" in p["ii"] and f(Q(1, 2))*g(14) == Q(1363, 4) and "= t^2 - 4$" in p["iii"] and "$t + 5$" in p["iv"] and all(f(t) - f(-2) == t*t - 4 and (t == 5 or (f(t) - f(5))/(t - 5) == t + 5) for t in X), "3.2")
ok(final(c[2][3]) == r"$\alpha = 2$, $\beta = -1$" and all(2*x - 1 == y for x, y in ((1, 1), (2, 3), (3, 5), (4, 7))), "3.3")
p = parts(c[3][1]); f = lambda x: abs(x - 4)/(x - 4); ok(dom_ok(after(p["i"], "domain is"), f) and after(p["i"], "range is") == r"\{-1, 1\}" and {f(x) for x in X if x != 4} == {-1, 1}, "4.1 i"); f = lambda x: 1 - abs(x - 2); ok(dom_ok(after(p["ii"], "domain is"), f) and ran_ok(after(p["ii"], "range is"), f, {1: 2}), "4.1 ii")
p = parts(c[3][2]); ok([int(re.match(r"\$(-?\d+)", p[k]).group(1)) for k in ("i", "ii", "iii")] == [fl(4.99), fl(-.5), fl(-7)], "4.2"); s = RSet(p["iv"].split("that is ")[1]); ok(all((x in s) == (fl(x) == -2) for x in GRID), "4.2 iv")
ok(RSet(final(c[3][3]).split("set ")[1]).pts == {x for x in GRID if 2*x*x - 1 == 1 - 3*x}, "4.3")
p = parts(c[4][1]); ok(p["i"] == "$x^2 + 2x + 2$" and p["ii"].endswith("= 2x - x^2$") and p["iii"].endswith("= 2x^3 + x^2 + 2x + 1$") and all((2*x + 1) + (x*x + 1) == x*x + 2*x + 2 and (2*x + 1) - (x*x + 1) == 2*x - x*x and (2*x + 1)*(x*x + 1) == 2*x**3 + x*x + 2*x + 1 for x in X), "5.1")
f, g = {2: 4, 5: 6, 8: -1, 10: -3}, {2: 5, 7: 1, 8: 4, 10: 13, 11: 5}; com = sorted(set(f) & set(g)); p = parts(c[4][2]); ok(pairs(p["i"].split("=")[1]) == {(x, f[x] + g[x]) for x in com} and pairs(p["ii"].split("=")[1]) == {(x, f[x]*g[x]) for x in com}, "5.2")
ok([(int(a), num(b)) for a, b in re.findall(r"\((\d+), (-?\\frac\{\d+\}\{\d+\})\)", clean(p["iii"]))] == [(x, Q(f[x], g[x])) for x in com], "5.2 iii")

# ---------------------------------------------------------------- practice (JEE)
J = c[5]
s = RSet(final(J[1])); ok(all((x in s) == (fl(x)**2 - 5*fl(x) + 6 == 0) for x in GRID), "J1"); f = lambda x: 1/sqrt(fl(x)**2 - fl(x) - 6); ok(dom_ok(final(J[2]), f), "J2")
p = parts(J[3]); ok(ran_ok(after(p["i"], "The range is"), lambda x: 3/(2 - x*x), {Q(3, 2): 0}, [0]), "J3 i"); ok(ran_ok(after(p["ii"], "The range is"), lambda x: 1/(1 - 2*math.cos(x)), {-1: 0, Q(1, 3): math.pi}), "J3 ii")
ok(dom_ok(final(J[4]), lambda x: sqrt(4 - x) + 1/sqrt(x*x - 1)), "J4")
f = lambda x: abs(x - 2) + abs(2 + x); ok(all(f(x) == (-2*x if x < -2 else 4 if x < 2 else 2*x) for x in GRID if -3 <= x <= 3) and RSet(re.search(r"range \$(.*)\$", final(J[5])).group(1)).iv[0][:2] == (min(f(x) for x in GRID if abs(x) <= 3), max(f(x) for x in GRID if abs(x) <= 3)), "J5")
f = lambda x: (x - 1)/(x + 1); ok(all(f(1/x) == -f(x) and (x == 1 or f(-1/x) == -1/f(x)) for x in X if x not in (0, -1)), "J6")
for a, b, k in ((2, 3, 5), (1, 4, -2), (3, 1, 1)): f = lambda x: (a*x - b)/(k*x - a); ok(all(f(f(x)) == x for x in X if k*x != a), "J7")
f = lambda x: sqrt(1 + x*x); ok(all(f(x*y) <= f(x)*f(y) + 1e-12 for x in X for y in X), "J8")
p = parts(J[9]); ok(after(p["i"], "domain is") == r"\varnothing" and not any(exists(lambda x: 1/sqrt(x - abs(x)), x) for x in GRID), "J9 i"); ok(dom_ok(after(p["ii"], "domain is"), lambda x: 1/sqrt(x + abs(x))), "J9 ii"); ok(dom_ok(after(p["iii"], "domain is"), lambda x: sqrt(-math.log2(x - 1))), "J9 iii")
sol = {x for x in GRID if 4*(x - fl(x)) == x + fl(x)}; ok({num(v) for v in re.findall(r"x = ([^$]+)\$", final(J[10]))} == sol, "J10")
f = lambda x: x*x - 4*x if x > 0 else 0 if x == 0 else -x*x - 4*x; ok(all(f(-x) == -f(x) for x in X) and {x for x in GRID if f(x) == x} == {int(v) for v in re.search(r"are \$(.*)\$", final(J[11])).group(1).split(", ")} and "-x^2 - 4x$" in final(J[11]), "J11")
f = lambda x: 2/x - x; ok(all(f(x) + 2*f(1/x) == 3*x for x in X if x) and abs(f(sqrt(2)) - f(-sqrt(2))) < 1e-12 and r"\frac{2}{x} - x$, and $x = \pm\sqrt{2}$" in final(J[12]), "J12")
f = lambda x: 4**x/(4**x + 2); ok(abs(sum(f(k/100) for k in R(1, 100)) - float(final(J[13]).strip("$"))) < 1e-9, "J13")
p = parts(J[14]); F5 = list(functions(5, R(1, 5))); ok([int(re.findall(r"= (\d+)\$", v)[-1]) for v in p.values()] == [2**20 - 1, sum(f[0] != f[1] for f in F5), sum(any(v % 2 == 0 for v in f) for f in F5)], "J14")
a, b = set(R(1, 11)), set(R(6, 21)); AB, BA = set(itertools.product(a, b)), set(itertools.product(b, a)); p = parts(J[15]); ok(f"= {len(AB & BA)}$" in p["i"] and p["ii"].endswith(f"= {len(AB | BA)}$."), "J15")

# ---------------------------------------------------------------- teaching text and worked examples
g = section("### J1. "); sq = lambda A, B: set(itertools.product(A, B)); ok(len(sq({1}, {1}) | sq({2}, {2})) == 2 and len(sq({1, 2}, {1, 2})) == 4, "J1 text")
ok(sum(f[0] < f[1] for f in functions(4, R(1, 6))) == 250 and "= 250$" in section("### J2. "), "J2 text")
ok(dom_ok(re.search(r"The solution is \$(.*?)\$", section("### J3. ")).group(1), lambda x: sqrt((x - 3)*(x - 5)/(x - 1))), "J3 text"); ok(all((1/x < 1) == (x < 0 or x > 1) for x in GRID if x), "J3 warning")
for x in GRID:
    n = fl(x); ok(fl(-x) == (-n if x == n else -n - 1) and all((n >= k) == (x >= k) and (n > k) == (x >= k + 1) and (n < k) == (x < k) and (n <= k) == (x < k + 1) for k in (-2, 0, 3)), "J6 rules")
g = section("### J7. "); ok(ran_ok(r"\left(0, \frac{1}{2}\right]", lambda x: 1/(x*x + 2), {Q(1, 2): 0}, [0]), "J7 build"); ok(ran_ok(r"[2, \infty)", lambda x: x*x - 6*x + 11, {2: 3}), "J7 square"); ok(ran_ok(re.search(r"The range is \$(.*?)\$", g).group(1), lambda x: x/(1 + x*x), {Q(1, 2): 1, Q(-1, 2): -1}), "J7 worked")
h = lambda x: (x*x - 4)/(x*x - 3*x + 2); ok(ran_ok(r"\mathbb{R} - \{1, 4\}", h, {}, [1, 4], [1 + d*10**(k/3000) for d in (1, -1) for k in R(-9000, 9000)]), "J7 warning"); ok(all(h(x) not in (1, 4) for x in GRID if x not in (1, 2)), "J7 warning values")
q = lambda x: abs(x*x - 2*x)
for k, w in ((-1, 0), (0, 2), (.5, 4), (1, 3), (2, 2)): roots = {round(1 + s*sqrt(1 + t*k), 9) for t in (1, -1) for s in (1, -1) if 1 + t*k >= 0}; ok(len([x for x in roots if abs(q(x) - k) < 1e-6]) == w, f"J8 count {k}")
f = lambda x: 9**x/(9**x + 3); ok(abs(sum(f(k/10) for k in R(1, 10)) - 4.5) < 1e-12 and "sum is $4.5$" in NOTES, "J10 type 2"); ok(1 + 4**3 == 65 and 1 + 3**3 == 28 and "f(3) = 28" in NOTES, "J10 type 4")
w = {int(m.group(1)): m.group(2) for m in re.finditer(r"\*\*Worked example (\d)\.\*\*(.*?)(?=\*\*Worked example \d|^### )", NOTES, re.M | re.S)}; ok(len(w) == 6, "6 worked")
ok(dom_ok(re.search(r"All three together: \$(.*?)\$", w[1]).group(1), lambda x: sqrt(4 - x*x)/(log(x + 1)/log(3))), "W1"); ok(ran_ok(re.search(r"The range is \$(.*?)\$", w[2]).group(1), lambda x: (x*x + x + 1)/(x*x - x + 1), {3: 1, Q(1, 3): -1}), "W2")
has(w[3], f"= {sum(f[0] + f[1] == f[2] for f in functions(4, R(1, 7)))}$"); vals = {fl(x) + fl(2*x) + fl(3*x) for x in (Q(k, 12) for k in R(0, 300))}; has(w[4], f"The answer is ${len([v for v in vals if 1 <= v <= 100])}$")
f2 = Q(1, 2)*(2 - (-1) + Q(1, 2)); ok(f2 == Q(7, 4), "W5"); has(w[5], r"f(2) = \frac{7}{4}$"); F = lambda x: sum(abs(x - k) for k in R(1, 11)); lo = min(map(F, GRID)); ok(lo == 25 and {x for x in GRID if F(x) == lo} == {x for x in GRID if 5 <= x <= 6} and {x for x in GRID if F(x) == 55} == {0, 11}, "W6"); has(w[6], "least value is $25$, on the whole of $[5, 6]$", "gives $x = 11$", "$11 - 11 = 0$")
ok(dom_ok(r"\mathbb{R} - \{1, 4\}", lambda x: (x*x + 3*x + 5)/(x*x - 5*x + 4)), "Ex 10"); ok(dom_ok("[-3, 3]", lambda x: sqrt(9 - x*x)), "Ex 11")

ok(abs(log(4)/log(8) - 2/3) < 1e-12 and 8**2 == 4**3 and r"\log_8 4 = \frac{\log_2 4}{\log_2 8} = \frac{2}{3}" in NOTES, "J4 base"); u = lambda x: 2*x + 1; ok(u(u(3)) == 15 and "f(f(3)) = f(7) = 15" in NOTES, "J10 f(f)")
g = [2**x - x*x for x in (k/100 + .003 for k in R(-500, 2000))]; ok(sum(a*b < 0 for a, b in zip(g, g[1:])) == 3 and 2**4 == 4**2 and 2**2 == 2*2, "three solutions")

# ---------------------------------------------------------------- tests: right options must pass, wrong ones must fail
T = [t["q"] for t in TESTS]; done = set()
def one(t, q, good):
    """good(option) must be true for the right options (the first m) and false for the rest."""
    z = T[t-1][q-1]; m = z.get("m", 1); done.add((t, q))
    for i, s in enumerate(z["o"]): ok(bool(good(s)) == (i < m), f"T{t} Q{q}: option {s!r}")
def val(t, q, v): done.add((t, q)); ok(abs(T[t-1][q-1]["n"] - float(v)) < 1e-9, f"T{t} Q{q}: {T[t-1][q-1]['n']} should be {v}")
def ispairs(s, A, B): return pairs(s) <= set(itertools.product(A, B))
one(1, 1, lambda s: [int(v) for v in re.findall(r"= (-?\d+)", s)] == [2 + 3, 1 - 4]); val(1, 2, len(sq(R(4), R(6)))); one(1, 3, lambda s: ispairs(s, "ab", (1, 2, 3))); one(1, 4, lambda s: ispairs(s, (1, 2, 3), (4, 5, 6)) and isfun(pairs(s), (1, 2, 3)))
val(1, 5, 3*4 + 4 + 1); one(1, 6, lambda s: dom_ok(s, lambda x: (x + 1)/(x*x - 9))); val(1, 7, fl(4.8) + fl(-4.8)); one(1, 8, lambda s: ran_ok(s, lambda x: abs(x) + 3, {3: 0}))
POLY = {r"$\sqrt{x} + 2$": False, r"$\sqrt{2}\,x + 1$": True, r"$x^3 - \frac{x}{2}$": True, "$7$": True}; one(1, 9, lambda s: not POLY[s]); pol = lambda s: (lambda x: eval(re.sub(r"(\d)x", r"\1*x", clean(s).replace("^", "**")), {"x": x})); one(1, 10, lambda s: all(pol(s)(x) == x*x - (x - 1) for x in X))
val(2, 1, 2**6); val(2, 2, len(list(functions(3, (5, 6)))))
r = {(x, y) for x in R(1, 5) for y in (2, 4, 6, 8) if y % x == 0 and 2*x <= y <= 6}; ok([sum(a == k for a, _ in r) for k in R(1, 5)] == [3, 2, 1, 0], "T2 Q3 figure"); one(2, 3, lambda s: s.startswith("$1$ has three images, $2$ has two, and $4$ has none"))
one(2, 4, lambda s: dom_ok(s, lambda x: sqrt(x - 2) + sqrt(5 - x))); one(2, 5, lambda s: ran_ok(s, lambda x: sqrt(16 - x*x), {0: 4, 4: 0})); one(2, 6, lambda s: RSet(s).out == {6} and ran_ok(s, lambda x: (x*x - 9)/(x - 3), {}, [6]))
val(2, 7, 3*10 + 2); ok(3 + 2 == 5 and 12 + 2 == 14, "T2 Q7"); f, g = {1: 2, 2: 5, 3: 0, 4: 7}, {2: 1, 3: 4, 4: 0, 5: 6}; one(2, 8, lambda s: ints(s) == {x for x in f if g.get(x)}); one(2, 9, lambda s: all((x in RSet(s)) == (fl(x) == -3) for x in GRID)); val(2, 10, sum({1, 3, 5, 7}))
one(3, 1, lambda s: dom_ok(s, lambda x: sqrt((x - 1)/(x + 2)))); sol = [x for x in GRID if fl(x)**2 - 7*fl(x) + 12 == 0]; val(3, 2, min(sol) + math.ceil(max(sol))); one(3, 3, lambda s: ran_ok(s, lambda x: 2*x/(1 + x*x), {1: 1, -1: -1}))
st = {"$y = 1 - [x]$": lambda x: 1 - fl(x), "$y = [1 - x]$": lambda x: fl(1 - x), "$y = [x] - 1$": lambda x: fl(x) - 1, "$y = [-x]$": lambda x: fl(-x)}; one(3, 4, lambda s: all(st[s](Q(k, 4)) == 1 - k//4 for k in R(-8, 16)))
f = lambda x: 2*(1 - x)**2 - x*x; ok(all(f(x) + 2*f(1 - x) == 3*x*x for x in X), "T3 Q5 rule"); val(3, 5, f(2)); val(3, 6, sum(3 in f for f in functions(5, (1, 2, 3))))
one(3, 7, lambda s: all((x in RSet(s)) == (abs(x - 2) + abs(x - 7) == 5) for x in GRID)); one(3, 8, lambda s: dom_ok(s, lambda x: 1/math.log10(3 - x))); val(3, 9, (15 + 12 - 20)**2); a, b = set(R(15)), set(R(8, 20)); ok(len(a | b) == 20 and len(sq(a, b) & sq(b, a)) == 49, "T3 Q9")
def inv(s): a = int(s.strip("$")); f = lambda x: (a*x + 3)/(x - 2); return all(f(f(x)) == x for x in X if x != 2 and f(x) != 2)
one(3, 10, inv)
def ends(k): v = [(x*x + k*x + 1)/(x*x + x + 1) for x in X9]; return min(v), max(v)      # least and greatest value, tried on a fine set of x
X9 = sorted({Q(k, 40) for k in R(-400, 401)} | {Q(40, k) for k in R(-400, 401) if k}); K9 = [Q(k, 4) for k in R(-48, 49) if k != 4]; en = {k: ends(k) for k in K9}
ok(all(v == tuple(sorted((2 - k, (k + 2)/3))) for k, v in en.items()), "T4 Q1 ends"); f = lambda x, k: (x*x + k*x + 1)/(x*x + x + 1)
truth = {r"f\left(\frac{1}{x}\right)": all(f(1/x, k) == f(x, k) for x in X if x for k in K9), "[-2, 2]": en[4] == (-2, 2), "length $4$": [k for k, (a, b) in en.items() if b - a == 4] == [-2, 4], "greatest value": all(b == (k + 2)/3 for k, (a, b) in en.items())}
one(4, 1, lambda s: next(v for k, v in truth.items() if k in s))
f = lambda x: fl(x)*(x - fl(x)); val(4, 2, f(Q(7, 2)) + f(Q(-7, 2))); val(4, 3, len({n + Q(1, n) for n in R(2, 11) if n + Q(1, n) <= 10 and f(n + Q(1, n)) == 1}))
tr = {"for every $x \\ge 0$": all(f(x) >= 0 for x in GRID if x >= 0), "for every $x < 0$": all(f(x) <= 0 for x in GRID if x < 0), "0 \\le x < 1": all(f(x) == 0 for x in GRID if 0 <= x < 1), "f(-x)": all(f(-x) == -f(x) for x in GRID)}; one(4, 4, lambda s: next(v for k, v in tr.items() if k in s))
w5 = lambda x: abs(abs(x - 1) - 2); sol = [x for x in R(-60, 61) if w5(w5(x)) == 1]; val(4, 5, len(sol)); ok(sol == [-5, -3, -1, 1, 3, 5, 7] == [x for x in GRID if w5(w5(x)) == 1], "T4 Q5")
ok([sum(w5(x) == u for x in GRID) for u in (4, -2, 2, 0)] == [2, 0, 3, 2], "T4 Q5 heights"); f = lambda x: 4.0**x - 2.0**x; H = [k/4 for k in R(-12, 13)]; ok(f(1) == 2 and all(abs(f(x + y) - 2**x*f(y) - 4**y*f(x)) < 1e-6 for x in H for y in H), "T4 Q6 rule"); val(4, 6, min(f(k/64) for k in R(-640, 200))); ok(f(-1) == -.25, "T4 Q6 least")
val(4, 7, sum(f[0] + f[1] == 6 and f[2] <= f[3] for f in functions(5, R(1, 6))))
f = lambda x: 2 - abs(x) if abs(x) < 2 else 0; cnt = (sum(f(x) == 1 for x in GRID), sum(f(x - 3) == 2 for x in GRID), sum(f(x) + f(x - 4) == 2 for x in GRID), sum(f(x) >= x*x + 3 for x in GRID)); one(4, 8, lambda s: tuple(int(v) - 1 for v in re.findall(r"–(\d)", s)) == cnt)
f = lambda x: log(6 + x - x*x)/log(x - 1); s9 = {"The domain": dom_ok(r"(1, 2) \cup (2, 3)", f), "1 < x < 2": all(f(x) < 0 for x in GRID if 1 < x < 2), "f(x) = 2$": [x for x in GRID if exists(f, x) and 6 + x - x*x == (x - 1)**2] == [Q(5, 2)], "2 < x < 3": all(f(x) > 0 for x in GRID if 2 < x < 3)}; one(4, 9, lambda s: next(v for k, v in s9.items() if k in s)); ok(f(2.9) < 0 and abs(6 + 2.9 - 2.9**2 - .49) < 1e-9, "T4 Q9")
sol = {s*sqrt(v) for v in R(0, 2000) for s in (1, -1) if (v + 3) % 4 == 0 and fl(s*sqrt(v)) == (v + 3)//4}; ok(len(sol) == 3, "T4 Q10"); val(4, 10, sum(x*x for x in sol))
ok(done == {(a, b) for a in R(1, 5) for b in R(1, 11)}, "all 40 test questions")
print(f"class11_math_2: {count} checks passed (36 exercises, 28 practice questions, worked examples, 40 test questions with every wrong option)")
