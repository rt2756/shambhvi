"""Recompute the answers in class 11 Maths Ch 7, Binomial Theorem (notes and tests).

    python3 tools/verify/class11_math_7.py        (plain Python, a few seconds; add --plant to prove that wrong answers are caught)

Powers are MULTIPLIED OUT, bracket by bracket, never expanded with the binomial theorem. Binomial coefficients are read from a Pascal
triangle built by adding. Numbers with a root are kept exact as u + v*sqrt(d). Printed expansions are READ from the notes (a small LaTeX
reader) and compared with the bracket at several points, so a wrong coefficient anywhere in them is found.
"""
import json, math, os, re, sys
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/7.binomial-theorem.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/7.binomial-theorem.json"), encoding="utf-8"))["tests"]
PAS = [[1]]
while len(PAS) < 61: PAS.append([1] + [a + b for a, b in zip(PAS[-1], PAS[-1][1:])] + [1])
C = lambda n, r: PAS[n][r] if 0 <= r <= n else 0
count = 0


def ok(c, what):
    global count
    count += 1
    if not c: raise AssertionError(what)


# ---------------------------------------------------------------- polynomials (exponents may be negative or fractions) and surds
def mul(p, q):
    out = {}
    for a, u in p.items():
        for b, v in q.items(): out[a + b] = out.get(a + b, 0) + u*v
    return out
def power(p, n):
    out = {0: 1}
    for _ in range(n): out = mul(out, p)
    return out
def coef(p, e): return p.get(e, 0)
class S:
    """u + v*sqrt(d), exact (d = -3 and d = -1 give complex numbers)."""
    def __init__(s, u, v, d): s.u, s.v, s.d = Q(u), Q(v), d
    def __mul__(s, o): return S(s.u*o.u + s.v*o.v*s.d, s.u*o.v + s.v*o.u, s.d)
    def __pow__(s, n):
        r = S(1, 0, s.d)
        for _ in range(n): r = r*s
        return r
    def floor(s):
        k = math.isqrt(int(s.v*s.v*s.d)); n = int(s.u) + (k if s.v > 0 else -k - 1); ok(s.more(n) and not s.more(n + 1), "floor"); return n
    def more(s, n):
        """u + v*sqrt(d) >= n, decided with whole numbers."""
        a = n - s.u; left = s.v*s.v*s.d*(1 if s.v >= 0 else -1); return left >= a*a*(1 if a >= 0 else -1)


# ---------------------------------------------------------------- reading the notes
def ev(t, **var):
    """Value of a printed expression such as \\frac{5x^3}{81} - 4a^2x + \\frac{16}{x^4}."""
    t = t.replace("$", "").replace(" ", "").replace(r"\,", "").replace(r"\left", "").replace(r"\right", "")
    while r"\frac" in t:
        i = t.rindex(r"\frac"); j = i + 5; parts = []
        for _ in (0, 1):
            e = j; d = 0
            while True:
                d += (t[e] == "{") - (t[e] == "}"); e += 1
                if d == 0: break
            parts.append(t[j + 1:e - 1]); j = e
        t = t[:i] + f"(({parts[0]})/({parts[1]}))" + t[j:]
    t = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", t); t = re.sub(r"\^(\d)", r"**\1 ", t); out = ""
    for tok in re.findall(r"\d+|\*\*|[a-z]|[()+\-/]", t):
        if out and re.match(r"[a-z(\d]", tok) and re.search(r"[a-zA-Z)\d\]]$", out): out += "*"
        out += f"Q({tok})" if tok.isdigit() and not out.endswith("**") else tok
    return eval(out, {"Q": Q}, {k: Q(v) for k, v in var.items()})
def section(head, n=0):
    i = [m.start() for m in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; m = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + m.start()]
def answers(text): return {int(m.group(1)): m.group(2).split("[!ANSWER]")[1] for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def line(a): return re.search(r"\*\*Answer:\*\* (.*)", a).group(1)
def span(a, b): i = NOTES.index(a); return NOTES[i:NOTES.index(b, i + 5)]
def says(a, b, *bits):
    t = span(a, b)
    for x in bits: ok(re.search(r"(?<![\d.])" + re.escape(str(x)) + r"(?![\d])", t) if re.match(r"[\d.]", str(x)) else str(x) in t, f"{a}: {x!r} missing")
def equal(text, f, what, names="x"):
    for vals in ((2, 3), (Q(1, 2), -3), (-5, Q(2, 3)), (Q(7, 3), 1)):
        v = {k: Q(u) for k, u in zip(names, vals)}; ok(ev(text, **v) == f(**v), f"{what}: {text} at {v}")
def power_at(u, n):
    r = Q(1)
    for _ in range(n): r *= u
    return r


@lru_cache(None)
def truth():
    """For every question with an Answer line: the numbers that must stand in it, in order, or a function for a printed expansion."""
    f = power_at; T = {}
    T["7.1"] = {1: PAS[7] + PAS[8], 2: ("x", lambda x: f(x + 3, 4)), 3: ("ab", lambda a, b: f(3*a - b, 3))}
    T["7.2"] = {1: ("ab", lambda a, b: f(2*a + b, 5)), 2: [sum(w.count("b") == 4 for w in product("ab", repeat=9))], 3: [21, 13, 7]}
    T["7.3"] = {1: ("x", lambda x: f(x - 1/x, 4)), 2: [sum(PAS[9][1:])], 3: [sum(2**r*C(6, r) for r in range(7))], 4: [2*(S(2, 1, 3)**5).u]}
    T["7.4"] = {1: ["1.4641"], 3: ["0.8335"], 5: [9**40 % 8, 7**41 % 8]}
    k = [Q(v) for v in range(-9, 10) if coef(power({Q(1, 2): 1, -2: -v}, 10), 0) == 405]
    nth = lambda a, b, n, r: coef2(power2({(1, 0): 1, (0, 1): 1}, n), r)*f(a, n - r)*f(b, r)
    J = {1: [abs(coef(power({2: Q(3, 2), -1: Q(-1, 3)}, 15), 0))], 2: k[::-1], 3: [coef(power({1: 1, 2: -1}, 10), 15), coef(power({4: 1, -3: -1}, 15), -17)]}
    p9 = power({1: 3, 3: Q(-1, 6)}, 9); J[4] = [p9[17], p9[19]]; J[5] = [p for p in range(9, -10, -1) if nth(Q(p, 2), 2, 8, 4) == 1120]
    J[7] = [coef(mul({0: 1, 1: -3, 2: 7}, power({0: 1, 1: -1}, 16)), 1), coef(power({0: 1, 1: 1, 2: 1, 3: 1}, 11), 4)]
    J[8] = [coef(mul({0: 1, 1: 1, 3: 2}, power({2: Q(3, 2), -1: Q(-1, 3)}, 9)), 0)]; J[9] = [r for r in range(3, 20) if 2*r + 3 <= 18 and C(18, 2*r + 3) == C(18, r - 3)]
    u, w = 2**(1/3), 3**(-1/3); J[11] = [n for n in range(6, 40) if abs(6*u**(n - 6)*w**6 - w**(n - 6)*u**6) < 1e-9*w**(n - 6)]
    J[14] = [v for r in range(1, 25) if C(24, r) == 4*C(24, r - 1) for v in (r, r + 1)]
    both = power2({(1, 0): 1, (0, 1): 1}, 50); ok(len(both) == 51, "terms of a 50th power")
    J[15] = [len([r for r in range(101) if r % 2 == 0]), len(power2({(1, 0): 2, (0, 3): 1}, 28)), len({(p, q) for p in range(11) for q in range(11 - p)})]
    J[16] = [25**15 % 13, (7**9 + 9**7) % 64]; J[17] = [f"{3**400 % 100:02d}"]; T["J"] = J
    T["A"] = {1: ("x", lambda x: f(1 - 2*x, 5)), 2: ("x", lambda x: f(2/x - x/2, 5)), 3: ("x", lambda x: f(2*x - 3, 6)), 4: ("x", lambda x: f(x/3 + 1/x, 5)), 5: ("x", lambda x: f(x + 1/x, 6)),
              6: [96**3], 7: [102**5], 8: [101**4], 9: [99**5], 11: ("ab", lambda a, b: f(a + b, 4) - f(a - b, 4), r"40\sqrt{6}"), 12: ("x", lambda x: f(x + 1, 6) + f(x - 1, 6), "198")}
    T["B"] = {2: r"$396\sqrt{6}$", 3: ("a", lambda a: root4(a)), 4: ["0.951"], 5: ("x", lambda x: f(1 + x/2 - 2/x, 4)), 6: ("xa", lambda x, a: f(3*x*x - 2*a*x + 3*a*a, 3))}
    return T
def power2(p, n):
    out = {(0, 0): 1}
    for _ in range(n):
        new = {}
        for (a, b), u in out.items():
            for (c, d), v in p.items(): new[a + c, b + d] = new.get((a + c, b + d), 0) + u*v
        out = new
    return out
def coef2(p, r): return next(v for (a, b), v in p.items() if b == r)
def root4(a):
    z = S(a*a, 1, a*a - 1)**4; return 2*z.u


def all_checks(T=None):
    W = truth(); heads = ["7.1", "7.2", "7.3", "7.4", "J"]
    for h, text in [(h, section("### Check yourself", n)) for n, h in enumerate(heads)] + [("A", section("### A. Exp")), ("B", section("### B. Mixed"))]:
        A = answers(text); ok({q for q in A if "**Answer:**" in A[q]} == set(W[h]), f"{h}: which questions have an Answer line")
        for q, want in W[h].items():
            got = line(A[q]); what = f"{h} Q{q}"
            if isinstance(want, str): ok(got == want, what); continue
            if isinstance(want, tuple):
                if len(want) == 3: got, extra = got.split("; "); ok(extra.strip("$") == want[2], f"{what} {extra}")
                equal(got, want[1], what, want[0]); continue
            t = re.sub(r"\((i+)\)|x\^|y\^|x|k|p|r|n|=", " ", got) if (h, q) != ("7.2", 3) and r"\frac" not in got else got
            if what == "J Q4": ok(re.findall(r"x\^\{(\d+)\}", got) == [str(e) for e in sorted(power({1: 3, 3: Q(-1, 6)}, 9))[4:6]], "J Q4 powers"); t = got.replace("x^{17}", "").replace("x^{19}", "")
            nums = [(-1 if s else 1)*Q(int(a), int(b)) for s, a, b in re.findall(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", t)] or ([x for x in re.findall(r"-?\d+(?:\.\d+)?", t)] if isinstance(want[0], str) else [int(x) for x in re.findall(r"-?\d+", t)])
            ok(nums == list(want), f"{what}: notes say {nums}, recomputed {want}")
    teaching(); examples(); tests(T or TESTS)


def teaching():
    """Statements and identities of the notes, tried on many values."""
    for n in range(1, 13):
        ok([coef(power({0: 1, 1: 1}, n), r) for r in range(n + 1)] == PAS[n] == [math.factorial(n)//math.factorial(r)//math.factorial(n - r) for r in range(n + 1)], "theorem")
        c = PAS[n]; alt = [(-1)**r*v for r, v in enumerate(c)]
        ok(sum(c) == 2**n and sum(alt) == 0 and sum(c[::2]) == 2**(n - 1), "sums"); ok(sum(r*v for r, v in enumerate(c)) == n*2**(n - 1), "captain sum")
        ok(sum(Q(v, r + 1) for r, v in enumerate(c)) == Q(2**(n + 1) - 1, n + 1) and sum(Q(v, r + 1) for r, v in enumerate(alt)) == Q(1, n + 1), "divided sums")
        ok(sum(v*v for v in c) == C(2*n, n) and sum(a*b for a, b in zip(c, c[1:])) == C(2*n, n - 1), "squares")
        ok(all(sum(alt[:m + 1]) == (-1)**m*C(n - 1, m) for m in range(n)), "stopped sum")
        ok(all(Q(C(n, r), C(n, r - 1)) == Q(n - r + 1, r) and r*C(n, r) == n*C(n - 1, r - 1) for r in range(1, n + 1)), "neighbours")
        ok((6**n - 5*n) % 25 == 1 and (4**n - 3*n - 1) % 9 == 0 and (9**(n + 1) - 8*n - 9) % 64 == 0 and sum(3**r*v for r, v in enumerate(c)) == 4**n, "divisibility")
        ok((-1)**n*C(2*n, n) == Q(math.prod(range(1, 2*n, 2)), math.factorial(n))*(-2)**n, "J Q6")
        a = [coef(power({0: 1, 1: 1, 2: 1}, n), r) for r in range(2*n + 1)]; ok(a == a[::-1] and sum((-1)**r*v*v for r, v in enumerate(a)) == a[n], "W6")
        N = (S(1, 1, 3)**(2*n)).floor(); ok((N + 1) % 2**(n + 1) == 0, "W5")
        x, d = Q(5, 3), Q(2, 7); t = [C(n, r)*x**(n - r)*d**r for r in range(n + 1)]; O, E = sum(t[::2]), sum(t[1::2]); ok(O*O - E*E == (x*x - d*d)**n and 4*O*E == (x + d)**(2*n) - (x - d)**(2*n), "J Q12")
        for p in range(-2*n, 4*n + 1):
            v = coef(power({2: 1, -1: 1}, 2*n), p)
            if v: ok((4*n - p) % 3 == 0 and v == math.factorial(2*n)//math.factorial((4*n - p)//3)//math.factorial((2*n + p)//3), "J Q13")
    odd = lambda n: all(v % 2 for v in PAS[n]); ok([n for n in range(1, 16) if odd(n)] == [1, 3, 7, 15], "odd rows")
    # J6: p and q with 0 < |p - root(q)| < 1
    for p in range(1, 6):
        for q in range(2, 36):
            if math.isqrt(q)**2 == q or not (p - 1)**2 < q < (p + 1)**2: continue
            for n in range(1, 7):
                z = S(p, 1, q)**n; I = z.floor(); whole = 2*z.u; ok(whole.denominator == 1, "whole")
                ok(I == (2*z.u - 1 if p*p > q or n % 2 == 0 else 2*z.u), f"partner {p} {q} {n}")
    ok([m for m in range(3, 60) if 2*C(m, 2) == m + C(m, 3)] == [7] and [n for n in range(4, 60) if 2*C(n, 5) == C(n, 4) + C(n, 6)][:3] != [], "J Q10")
    ok(all(abs(math.sin(n*math.pi + (-1)**n*math.pi/6) - 0.5) < 1e-9 for n in range(-5, 6)) and 252*Q(1, 32) == Q(63, 8), "J Q18"); ok(sum(PAS[20][:11]) == 2**19 + C(20, 10)//2, "J Q19")


def values():
    """(start, end, printed values that were recomputed) for the worked examples."""
    P = lambda p, n, e: coef(power(p, n), e); s = lambda *a: a
    t15 = [C(10, r)*5**(10 - r)*4**r for r in range(11)]; w = [C(12, r)*Q(2)**((12 - r)//2)*3**(r//3) for r in range(13) if r % 2 == 0 and r % 3 == 0]
    return [("What is $101^4$", "The five", 101**4), ("**A quick check:** put", "> [!WARNING]", 3125, "32 + 240 + 720 + 1080 + 810 + 243"),
        ("**Example 5.**", "### Check", r"= 48\sqrt{5}$"), ("**Example 6.**", "### Comparing", 98**5), ("**Example 8.**", "**When it", "1.1040808032", "1.104"), ("**When it breaks down:** $nx$", "### Divis", "49.95"),
        ("**Example 10.**", "Is there", P({2: 1, -1: 1}, 10, 5)), ("**Example 11.**", "> [!WARNING]", P({1: 2, -2: -1}, 9, 0)), ("**Counting from", "### J2", f"{P({1: 1, 0: -2}, 8, 2)}x^2"), ("**Example 12.**", "**Example 13.**", "= 70x^4y^4$"),
        ("**Example 13.**", "### J3", f"{P({1: 1, 0: 2}, 7, 4)}x^4", f"{P({1: 1, 0: 2}, 7, 3)}x^3"), ("**Example 14.**", "**The greatest coeff", "$n = 10$ and $r = 3$", "45, 120, 210"), ("**Example 15.**", "If the ratio", max(t15), f"The greatest is $T_{t15.index(max(t15)) + 1}$"),
        ("**Example 16.**", "*Why", int(sum(w)), int(w[1]), f"There are ${len(w)}$ such"), ("**Example 17.**", "**Example 18.**", f"The remainder is ${2**75 % 9}$"), ("**Example 18.**", "### J6", f"last two digits are ${7**82 % 100}$"),
        ("**Example 19.**", "> [!IMPORTANT]", f"Its whole part is ${(S(2, 1, 3)**5).floor()}$", int(2*(S(2, 1, 3)**5).u)), ("For example, $(\\sqrt{2} + 1)^5", "**A product", f"is ${(S(1, 1, 2)**5).floor()}$", "= 82$"),
        ("**Example 20.**", "**Simplify", f"= {coef(mul(power({0: 1, 1: 1}, 5), power({0: 1, 1: -2}, 4)), 4)}$"), ("**Simplify first", "**Three terms", f"= {coef(mul(power({0: 1, 1: 1}, 8), power({0: 1, 1: -1}, 6)), 6)}$"),
        ("**Example 21.**", "And $1 + x", f"= {P({0: 1, 1: 1, 2: 1}, 5, 4)}$"), ("**Example 22.**", "You may", f"= {sum(v for e, v in power({0: 1, 1: 1, 2: 1}, 6).items() if e % 2 == 0)}$"), ("You may also", "**Tool 2", f"this sum is ${(S(1, 1, -1)**8).u}$"),
        ("For $n = 4$: $1 + 16", "**Tool 4", f"= {sum(v*v for v in PAS[4])} ="), ("For $n = 6$, $m = 2$", "### Worked", "1 - 6 + 15 = 10"),
        ("**Worked example 1.**", "**Worked example 2.**", " **or** ".join(f"$k = {k}$" for k in range(9, -10, -1) if coef(power({2: 1, -1: k}, 9), 0) == 5376)), ("**Worked example 2.**", "**Worked example 3.**", *[f"$n = {n}$ gives" for n in range(6, 60) if 2*C(n, 5) == C(n, 4) + C(n, 6)]),
        ("**Worked example 3.**", "### Worked", sum(C(n, 8) for n in range(10, 21))), ("**Worked example 4.**", "**Worked example 5.**", sum(r*C(10, r)**2 for r in range(11))), ("Check with $n = 2$: the coeff", "### Check", "1, 2, 3, 2, 1", "1 - 4 + 9 - 4 + 1 = 3")]
def examples():
    for a, b, *v in values(): says(a, b, *v)
    f = power_at
    for a, b, g, names in (("**Example 1.**", "**A quick", lambda x, y: f(2*x + 3*y, 5), "xy"), ("**Example 2.**", "Check with", lambda x: f(x + 2, 6), "x"), ("**Example 3.**", "Notice", lambda x: f(x*x + 3/x, 4), "x"), ("**Example 4.**", "The row", lambda x, y: f(x - 2*y, 5), "xy")):
        t = span(a, b).replace("\\dfrac", "\\frac"); e = [m for m in re.findall(r"\$([^$]+)\$", t) if len(re.findall(r" [+-] ", m)) >= 4 and "cdot" not in m][-1].split(" = ")[-1]; equal(e, g, a, names)
    for n in range(5): equal(re.search(rf"^- \$\(a \+ b\)\^{n}\$? ?=? ?(?:= )?(.*?)\$", NOTES, re.M).group(1), lambda a, b: f(a + b, n), f"(a + b)^{n}", "ab")
    ok(Q(102, 100)**5 == Q("1.1040808032") and 1 + Q(1, 10) + Q(4, 1000) == Q("1.104") and C(6, 2)*Q(9, 10000) - Q(18, 100) + 1 == Q("0.8335") and Q(11, 10)**4 == Q("1.4641") and 1 - Q(5, 100) + Q(1, 1000) == Q("0.951"), "decimals")
    v = [(S(2, 1, 3)**n) for n in range(1, 7)]; pr_ = re.findall(r"\$([\d.]+)\$", NOTES[NOTES.index("**Try this.** You need a calculator"):].split("The numbers creep")[0].split("What you see")[1]); ok(len(pr_) == 6 and all(abs(float(z.u) + float(z.v)*3**.5 - float(t)) <= 0.51*10**-len(t.split(".")[1]) for z, t in zip(v, pr_)), "table of powers")
    z = S(0, 1, 5); u = S(1, 1, 5)**4; ok(u.u - (S(-1, 1, 5)**4).u == 0 and u.v - (S(-1, 1, 5)**4).v == 48, "Ex 5")
    r6 = lambda n: 2*sum(C(n, r)*3**((n - 1 - r)//2)*2**((r - 1)//2) for r in range(1, n, 2)); ok(r6(6) == 396 and r6(4) == 40, "roots of 6"); ok(2*(S(1, 1, 2)**6).u == 198, "198")
    ok(sum(v*100**k for k, v in enumerate([1, 4, 6, 4, 1])) == 101**4, "101^4")


# ---------------------------------------------------------------- tests
def num(s):
    """A printed option as a number: decimals, fractions and powers of 2."""
    t = s.strip("$").split(",")[0].rstrip("$"); m = re.fullmatch(r"(-?)2\^\{(\d+)\}", t)
    if m: return (-1 if m.group(1) else 1)*2**int(m.group(2))
    m = re.fullmatch(r"\\frac\{(\d+)\}\{(\d+)\}", t); return Q(int(m.group(1)), int(m.group(2))) if m else Q(t)
def tests(T):
    q = lambda L, n: T[L - 1]["q"][n - 1]; tri = power({0: 1, 1: 1, 2: 1}, 10); a = [tri[k] for k in range(21)]; K = {}
    K[1, 1] = len(power2({(1, 0): 1, (0, 1): 1}, 9)); K[1, 2] = C(8, 3); K[1, 3] = coef(power({0: 1, 1: 1}, 8), 2); K[1, 5] = sum(PAS[5]); K[1, 7] = [b for (c, b) in power2({(1, 0): 1, (0, 1): 1}, 11) if c == 7][0]; K[1, 8] = sum((-1)**r*v for r, v in enumerate(PAS[9])); K[1, 10] = coef(power({0: 2, 1: 3}, 2), 1)
    K[2, 1] = coef(power({0: 2, 1: 1}, 5), 3); K[2, 2] = coef(power({1: 1, -1: 1}, 6), 0); K[2, 3] = 2*(S(1, 1, 7)**4).u; K[2, 4] = 7**50 % 6; K[2, 7] = [PAS[n][2] for n in range(2, 60) if PAS[n][1] == 12][0]; K[2, 9] = max([p for p in PAS if p[1:2] == [6]][0]); K[2, 10] = coef(power({0: 1, 1: 2}, 4), 2)
    K[3, 1] = coef(power({2: 2, -1: -1}, 9), 0); K[3, 2] = sum((60 - r) % 2 == 0 and r % 4 == 0 for r in range(61)); K[3, 3] = [n for n in range(2, 60) for r in range(1, n) if (14*C(n, r - 1), 14*C(n, r)) == (5*C(n, r + 1), 10*C(n, r + 1))][0]
    t = [coef(power({0: 1, 1: Q(3, 2)}, 12), r) for r in range(13)]; K[3, 4] = t.index(max(t)) + 1; K[3, 5] = 2**2022 % 17; K[3, 7] = sum(v for e, v in power({0: 1, 1: -1, 2: 2}, 6).items() if e % 2 == 0); K[3, 8] = (S(2, 1, 5)**4).floor()
    sol = [(x, y, n) for x in range(1, 9) for y in range(1, 9) for n in range(6, 7) if [C(n, r)*x**(n - r)*y**r for r in range(4)] == [64, 576, 2160, 4320]]; ok(len(sol) == 1, "T3 Q9"); x, y, n = sol[0]; K[3, 9] = C(n, 4)*x**(n - 4)*y**4
    K[3, 10] = [n for n in range(2, 60) if coef(power({0: 1, 1: Q(12, n)}, n), 2) == 64][0]
    K[4, 1] = sum(a[::3]); K[4, 3] = sum(k*v for k, v in enumerate(a)); size = [bin(m).count("1") for m in range(256)]; K[4, 4] = sum(i > j for i in size for j in size); K[4, 6] = pow(23, 23**23, 9)
    K[4, 9] = sum(1 for p in range(31) for s in range(31 - p) if p % 2 == 0 and s % 6 == 0 and (30 - p - s) % 3 == 0)
    seen = {(L, n) for L in range(1, 5) for n in range(1, 11) if "n" in q(L, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (L, n), v in K.items(): ok(q(L, n)["n"] == v, f"T{L} Q{n}: {q(L, n)['n']}, recomputed {v}")
    def choose(L, n, right):
        o = q(L, n)["o"]; m = q(L, n).get("m", 1); got = [bool(right(s)) for s in o]; ok(got == [True]*m + [False]*(len(o) - m), f"T{L} Q{n}: {got}")
    same = lambda f: lambda s: all(ev(s, x=v) == f(Q(v)) for v in (2, 5, -3)); choose(1, 4, same(lambda x: power_at(x - 2, 3)))
    term = power2({(1, 0): 1, (0, 1): 1}, 7); choose(1, 6, lambda s: any(b == 3 and s == f"${v}a^{c}b^{b}$" for (c, b), v in term.items())); choose(1, 9, lambda s: num(s) == Q(51, 50)**3)
    A = 1.001**2000; choose(2, 5, lambda s: {"$A > 3$": A > 3.0001, "$A = 3$": abs(A - 3) < 1e-4, "$2 < A < 3$": 2 < A < 3, "$A < 2$": A < 2}[s]); choose(2, 6, lambda s: num(s) == 1 - Q(5*2, 100) + 10*Q(4, 10000))
    choose(2, 8, lambda s: s == f"${coef(power({1: 1, 0: -3}, 6), 3)}x^3$"); choose(3, 6, lambda s: num(s) == coef(mul(power({0: 1, 1: 1}, 6), power({0: 1, 1: -1}, 9)), 5))
    F = {r"$a_2 = 55$": a[2] == 55, r"$a_0 + a_1 + a_2 + \dots + a_9 = \frac{3^{10} - a_{10}}{2}$": 2*sum(a[:10]) == 3**10 - a[10], r"$a_3 = 210$": a[3] == 210, r"$a_1 + a_3 + a_5 + \dots + a_{19} = \frac{3^{10} + 1}{2}$": 2*sum(a[1::2]) == 3**10 + 1}
    choose(4, 2, lambda s: F[s]); ok(a[3] == C(10, 3) + 10*9, "T4 Q2 explanation")
    R, g = S(5, 3, 3)**7, S(-5, 3, 3)**7; I = R.floor(); ok((R.u - g.u, R.v - g.v) == (I, 0), "T4 Q5: f = g"); pr = R*g; H = {r"$R \times f = 128$": (pr.u, pr.v) == (128, 0), r"$I$ is divisible by $10$": I % 10 == 0, r"$I + 1 = (3\sqrt{3} + 5)^7 + (3\sqrt{3} - 5)^7$": (R.u + g.u, R.v + g.v) == (I + 1, 0), r"$f > \frac{1}{2}$": S(R.u - I, R.v, 3).more(Q(1, 2))}
    choose(4, 5, lambda s: H[s]); choose(4, 7, lambda s: num(s) == sum((-3)**k*C(20, 2*k) for k in range(11)) == (S(1, 1, -3)**20).u); choose(4, 8, lambda s: num(s) == sum(Q((-1)**r*C(8, r), r + 2) for r in range(9)))
    def fourth(x): t = [abs(C(10, r)*(2*x)**(10 - r)*(1/x)**r) for r in range(11)]; return all(t[3] > v for k, v in enumerate(t) if k != 3)
    X = [Q(s*k, 40) for k in range(1, 81) for s in (1, -1)]; B = {r"$\sqrt{\frac{7}{8}} < |x| < \sqrt{\frac{4}{3}}$": lambda x: Q(7, 8) < x*x < Q(4, 3), r"$\frac{7}{8} < |x| < \frac{4}{3}$": lambda x: Q(7, 8) < abs(x) < Q(4, 3), r"$\sqrt{\frac{7}{8}} < x < \sqrt{\frac{4}{3}}$ only": lambda x: x > 0 and Q(7, 8) < x*x < Q(4, 3), r"$|x| > \sqrt{\frac{7}{8}}$": lambda x: x*x > Q(7, 8)}
    four = [x for x in X if fourth(x)]; choose(4, 10, lambda s: [x for x in X if B[s](x)] == four)


def plant():
    """Change every Answer line, every worked example and every test answer in turn. All of them must be caught."""
    global NOTES
    keep, bad, tried = NOTES, [], 0
    def attempt(text, what, f=all_checks, *a):
        global NOTES
        nonlocal tried
        NOTES = text; tried += 1
        try: f(*a); bad.append(what)
        except (AssertionError, ValueError, KeyError, SyntaxError): pass
        NOTES = keep
    for m in list(re.finditer(r"\*\*Answer:\*\* (.*)", keep)):
        for d in {0, -1}:
            n = list(re.finditer(r"\d+", m.group(1)))[d]; at = m.start(1) + n.start(); attempt(keep[:at] + str(int(n.group(0)) + 1) + keep[at + len(n.group(0)):], f"notes: {m.group(1)}")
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
    all_checks(); print(f"class11_math_7: {count} checks passed")
    if "--plant" in sys.argv: plant()
