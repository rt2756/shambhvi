"""Recompute the answers in class 11 Maths Ch 5, Linear Inequalities (notes and tests).

    python3 tools/verify/class11_math_5.py        (plain Python; add --plant to prove that wrong answers are caught)

Every "**Answer:**" line that is a set, such as "$(-\\infty, 2) \\cup [4, \\infty)$", is READ from the notes and compared with the
question's own inequality on a fine grid of fractions, with every end point and its close neighbours tried exactly. The same is
done for each option of a test question: the right ones must agree everywhere and each wrong one must fail somewhere.
"""
import json, math, os, re, sys
from fractions import Fraction as Q
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/5.linear-inequalities.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/5.linear-inequalities.json"), encoding="utf-8"))["tests"]
count = 0
INF = math.inf


def ok(c, what):
    global count
    count += 1
    if not c: raise AssertionError(what)


# ---------------------------------------------------------------- reading a set
def num(t):
    t = t.strip().replace(r"\infty", "INF").replace(r"\left", "").replace(r"\right", "")
    while r"\frac" in t: t = re.sub(r"\\frac\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*)\}", r"((\1)*one/(\2))", t, count=1)
    t = re.sub(r"\\sqrt\{([^{}]*)\}", r"math.sqrt(\1)", t)
    return eval(t, {"INF": INF, "math": math, "one": Q(1)})


def read(t):
    """'$[a, b) \\cup \\{3\\}$' -> list of (a, b, a_in, b_in)."""
    t = t.replace("$", "").replace(r"\left", "").replace(r"\right", "").replace(r"\{", "{{").replace(r"\}", "}}").strip()
    if t == r"\varnothing": return []
    out = []
    for part in t.split(r"\cup"):
        part = part.strip()
        if part.startswith("{{"): v = num(part[2:-2]); out.append((v, v, True, True)); continue
        ok(part[0] in "([" and part[-1] in ")]", part); a, b = part[1:-1].rsplit(", ", 1) if part.count(", ") == 1 else part[1:-1].split(", ")
        out.append((num(a), num(b), part[0] == "[", part[-1] == "]"))
    return out


def inside(S, x): return any((a < x or (a == x and i)) and (x < b or (b == x and j)) for a, b, i, j in S)
def holds(f, x):
    try: return bool(f(x))
    except (ValueError, ZeroDivisionError, OverflowError): return False


def agree(S, f, whole=False):
    """None if the set S is exactly where f is true, else the x where they differ."""
    xs = [Q(k, 60) for k in range(-60*40, 60*40 + 1)] + [Q(v) for v in (-30000, -900, 900, 3000, 30000)]
    for a, b, _, _ in S:
        for v in (a, b):
            if math.isinf(v): continue
            xs += [v + d for d in (Q(1, 1000), -Q(1, 1000))] + ([v] if isinstance(v, (int, Q)) else [])
    for x in xs:
        if inside(S, x) != holds(f, x): return x
    return None


def root(v):
    """Exact root of a fraction when there is one."""
    v = Q(v)
    if v < 0: raise ValueError
    a, b = math.isqrt(v.numerator), math.isqrt(v.denominator)
    return Q(a, b) if a*a == v.numerator and b*b == v.denominator else math.sqrt(v)


# ---------------------------------------------------------------- the notes
def section(head, n=0):
    i = [m.start() for m in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; m = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + m.start()]
def answers(text): return {int(m.group(1)): m.group(2).split("[!ANSWER]")[1] for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def final(a): return re.search(r"\*\*Answer:\*\* (.*)", a).group(1).strip()
def part(a, k): return re.search(r"^> - \(" + k + r"\) (.*)$", a, re.M).group(1)
def check(a, f, what): d = agree(read(final(a)), f); ok(d is None, f"{what}: {final(a)} fails at x = {d}")


CY = [i for i in range(len(re.findall(r"^### Check yourself", NOTES, re.M)))]
def all_checks(T=None):
    A = {}                                                                   # section 5.3, 5.4, 5.5, JEE
    for n in CY: A[n] = answers(section("### Check yourself", n))
    c53, c54, c55, J = (A[n] for n in CY[1:])
    check(c53[1], lambda x: 3*(2 - x) > x - 10, "5.3 Q1"); check(c53[2], lambda x: Q(x)/2 - Q(x - 1)/3 >= 1, "5.3 Q2")
    ok(final(c53[3]) == f"${len([x for x in range(1, 99) if 7*x - 5 <= 4*x + 13])}$", "5.3 Q3")
    check(c54[1], lambda x: -7 < 3 - 2*x <= 9, "5.4 Q1"); check(c54[2], lambda x: 2*x - 1 > 5 and 4 - x >= -2, "5.4 Q2"); check(c54[3], lambda x: 4*x + 3 >= 2*x + 17 and 3*x - 5 < -2, "5.4 Q3")
    ok(final(c55[1]) == f"${max(x for x in range(99) if 50 + 14*x <= 300)}$ km", "5.5 Q1"); ok(f"₹{50 + 14*18}" in c55[1], "5.5 Q1 cost")
    d = agree(read("$(" + re.sub(r"(\d+)\.(\d\d)", lambda m: r"\frac{" + m.group(1) + m.group(2) + "}{100}", final(c55[2])[2:])), lambda x: Q(72, 10) < (Q(748, 100) + Q(785, 100) + x)/3 < Q(78, 10)); ok(d is None, f"5.5 Q2 {d}")
    ok(final(c55[3]) == f"${min(x for x in range(99) if 2*(x + 3*x) >= 160)}$ cm", "5.5 Q3")
    # JEE practice
    check(J[1], lambda x: x > 0 and Q(4)/(x + 1) <= 3 <= Q(6)/(x + 1), "J1"); check(J[2], lambda x: (abs(x - 2) - 1)/Q(abs(x - 2) - 2) <= 0, "J2"); check(J[3], lambda x: Q(1)/(abs(x) - 3) <= Q(1, 2), "J3")
    check(J[4], lambda x: abs(x - 1) <= 5 and abs(x) >= 2, "J4"); check(J[5], lambda x: (abs(x + 3) + x)/Q(x + 2) > 1, "J5")
    check(J[6], lambda x: (2*x + 1)/Q(7*x - 1) > 5 and (x + 7)/Q(x - 8) > 2, "J6"); check(J[7], lambda x: root(2*x + 9) <= x + 3, "J7")
    box = [(Q(a, 10), Q(b, 10)) for a in range(20, 51) for b in range(-30, 11)]
    v = [2*x - 3*y for x, y in box]; ok((min(v), max(v)) == (1, 19) and "from $1$ to $19$" in J[8], "J8 i"); v = [x*x + y*y for x, y in box]; ok((min(v), max(v)) == (4, 34) and "from $4$ to $34$" in J[8], "J8 ii")
    for p, e in (((2, 0), lambda x, y: x + y - 2), ((0, 2), lambda x, y: x + y - 2), ((6, 3), lambda x, y: x + 2*y - 12), ((0, 6), lambda x, y: x + 2*y - 12)): ok(e(*p) == 0, "J9")
    ok(not any(x + 2*y <= 3 and 3*x + 4*y >= 12 for x in (Q(i, 10) for i in range(0, 200)) for y in (Q(i, 10) for i in range(10, 200))), "J10")
    ok(final(J[11]) == f"${len([k for k in range(-50, 90) if len([x for x in range(-99, 99) if 3*x - 2 > 10 and 2*x + 1 < k]) == 2])}$", "J11")
    b = min(x for x in range(9999) if 43*x > 26000 + 30*x); ok(final(J[12]) == f"more than ${b - 1}$, so at least ${b}$", "J12")
    # exercises A
    E = answers(section("### A. One inequality at a time"))
    a = {5: lambda x: 4*x + 3 < 5*x + 7, 6: lambda x: 3*x - 7 > 5*x - 1, 7: lambda x: 3*(x - 1) <= 2*(x - 3), 8: lambda x: 3*(2 - x) >= 2*(1 - x), 9: lambda x: x + Q(x)/2 + Q(x)/3 < 11, 10: lambda x: Q(x)/3 > Q(x)/2 + 1,
         11: lambda x: 3*Q(x - 2)/5 <= 5*Q(2 - x)/3, 12: lambda x: (3*Q(x)/5 + 4)/2 >= Q(x - 6)/3, 13: lambda x: 2*(2*x + 3) - 10 < 6*(x - 2), 14: lambda x: 37 - (3*x + 5) >= 9*x - 8*(x - 3), 15: lambda x: Q(x)/4 < Q(5*x - 2)/3 - Q(7*x - 3)/5,
         16: lambda x: Q(2*x - 1)/3 >= Q(3*x - 2)/4 - Q(2 - x)/5, 17: lambda x: 3*x - 2 < 2*x + 1, 18: lambda x: 5*x - 3 >= 3*x - 5, 19: lambda x: 3*(1 - x) < 2*(x + 4), 20: lambda x: Q(x)/2 >= Q(5*x - 2)/3 - Q(7*x - 3)/5}
    for k, f in a.items(): check(E[k], f, f"A{k}")
    for k, f, lo, hi in ((1, lambda x: 24*x < 100, -3, 4), (2, lambda x: -12*x > 30, -5, -3), (3, lambda x: 5*x - 3 < 7, -2, 1)):
        s = [x for x in range(-60, 60) if f(x)]; ok(max(s) == hi and len(s) == hi + 61, f"A{k}"); ok(r"\{\dots, " + ", ".join(map(str, range(lo, hi + 1))) + r"\}" in part(E[k], "ii" if k < 3 else "i"), f"A{k} list")
    ok(r"\{" + ", ".join(str(x) for x in range(1, 99) if 24*x < 100) + r"\}" in part(E[1], "i"), "A1 i"); ok(r"\varnothing" in part(E[2], "i"), "A2 i"); ok(r"\{-1, 0, 1, 2, 3, \dots\}" in part(E[4], "i") and min(x for x in range(-60, 60) if 3*x + 8 > 2) == -1, "A4 i")
    ok(agree(read(part(E[3], "ii")), lambda x: 5*x - 3 < 7) is None, "A3 ii"); ok(agree(read(part(E[4], "ii")), lambda x: 3*x + 8 > 2) is None, "A4 ii")
    ok(final(E[21]) == f"${min(x for x in range(101) if Q(70 + 75 + x, 3) >= 60)}$ marks", "A21"); ok(final(E[22]) == f"${min(x for x in range(101) if Q(87 + 92 + 94 + 95 + x, 5) >= 90)}$ marks", "A22")
    P = lambda t: [tuple(map(int, m)) for m in re.findall(r"\((\d+), (\d+)\)", t)]
    ok(P(final(E[23])) == [(x, x + 2) for x in range(1, 99, 2) if x + 2 < 10 and 2*x + 2 > 11], "A23"); ok(P(final(E[24])) == [(x, x + 2) for x in range(2, 99, 2) if x > 5 and 2*x + 2 < 23], "A24")
    ok(final(E[25]) == f"${min(x for x in range(99) if x + 3*x + 3*x - 2 >= 61)}$ cm", "A25"); s = [x for x in range(99) if 4*x + 3 <= 91 and 2*x >= x + 8]; ok(final(E[26]) == f"at least ${min(s)}$ cm and at most ${max(s)}$ cm", "A26")
    # exercises B
    E = answers(section("### B. Double inequalities"))
    b = {1: lambda x: 2 <= 3*x - 4 <= 5, 2: lambda x: 6 <= -3*(2*x - 4) < 12, 3: lambda x: -3 <= 4 - 7*Q(x)/2 <= 18, 4: lambda x: -15 < 3*Q(x - 2)/5 <= 0, 5: lambda x: -12 < 4 - 3*Q(x)/-5 <= 2, 6: lambda x: 7 <= Q(3*x + 11)/2 <= 11,
         7: lambda x: 5*x + 1 > -24 and 5*x - 1 < 24, 8: lambda x: 2*(x - 1) < x + 5 and 3*(x + 2) > 2 - x, 9: lambda x: 3*x - 7 > 2*(x - 6) and 6 - x > 11 - 2*x, 10: lambda x: 5*(2*x - 7) - 3*(2*x + 3) <= 0 and 2*x + 19 <= 6*x + 47}
    for k, f in b.items(): check(E[k], f, f"B{k}")
    def band(a, f, what):
        lo, hi = [Q(v) for v in re.findall(r"\$([\d.]+)\$", final(a))]
        ok(f(lo + Q(1, 100)) and f(hi - Q(1, 100)) and not f(lo - Q(1, 100)) and not f(hi + Q(1, 100)), what); return f(lo), f(hi)
    ok(band(E[11], lambda c: 68 < Q(9, 5)*c + 32 < 77, "B11") == (False, False), "B11 ends"); ok(band(E[12], lambda x: Q(4, 100) < (2*x + 8*640)/(100*(x + 640)) < Q(6, 100), "B12") == (False, False), "B12 ends")
    ok(band(E[13], lambda x: Q(25, 100) < Q(45, 100)*1125/(1125 + x) < Q(30, 100), "B13") == (False, False), "B13 ends"); ok(band(E[14], lambda m: 80 <= m*100/12 <= 140, "B14") == (True, True), "B14 ends")
    worked(); root_rules()
    tests(T or TESTS)


def shown(head, until, *bits):
    i = NOTES.index(head); t = NOTES[i:NOTES.index(until, i)]
    for b in bits: ok(b in t, f"{head}: {b!r} missing")


def root_rules():
    """J4: the four rules, for u and v on a grid of exact squares and their neighbours."""
    for i in range(-9, 37):
        for j in range(-12, 13):
            u, v = Q(i, 4), Q(j, 2); lt, le, gt, ge = (holds(f, u) for f in (lambda u: root(u) < v, lambda u: root(u) <= v, lambda u: root(u) > v, lambda u: root(u) >= v))
            ok(lt == (u >= 0 and v > 0 and u < v*v) and le == (u >= 0 and v >= 0 and u <= v*v) and gt == (u >= 0 and (v < 0 or u > v*v)) and ge == (u >= 0 and (v < 0 or u >= v*v)), f"root rule {u} {v}")


def worked():
    """Worked examples: (heading, next heading, published set, inequality)."""
    for head, until, pub, f in (
        ("**Example 3.**", "**Example 4.**", r"(-2, \infty)", lambda x: 4*x + 3 < 6*x + 7), ("**Example 4.**", "### Showing", r"[8, \infty)", lambda x: Q(5 - 2*x)/3 <= Q(x)/6 - 5), ("**Example 7.**", "**Example 8.**", "[-1, 2)", lambda x: -8 <= 5*x - 3 < 7),
        ("**Example 8.**", "> [!WARNING]", r"\left[-\frac{11}{3}, 5\right]", lambda x: -5 <= Q(5 - 3*x)/2 <= 8), ("**Example 9.**", "![", "[2, 6)", lambda x: 3*x - 7 < 5 + x and 11 - 5*x <= 1),
        ("**Example 19.**", "> [!WARNING]", "[-2, 4]", lambda x: abs(x - 1) + abs(x + 2) <= x + 5), ("**Example 20.**", "Three things", "(2, 5]", lambda x: Q(3)/(x - 2) >= 1), ("**Example 21.**", "![", "[-3, 4)", lambda x: Q((x - 1)**2*(x + 3))/((x - 4)*(x*x + x + 1)) <= 0),
        ("> With $<$ instead", "**A quadratic", r"(-3, 1) \cup (1, 4)", lambda x: Q((x - 1)**2*(x + 3))/((x - 4)*(x*x + x + 1)) < 0), ("> With $<$ instead", "**A quadratic", r"\{1\} \cup [3, \infty)", lambda x: (x - 1)**2*(x - 3) >= 0),
        ("**A quadratic that", "**A quadratic in", r"[2 - \sqrt{3}, 2 + \sqrt{3}]", lambda x: x*x - 4*x + 1 <= 0), ("**A quadratic in", "### J4", r"(-3, -2) \cup (2, 3)", lambda x: x*x - 5*abs(x) + 6 < 0), ("**Example 22.**", "![", r"(-\infty, 1)", lambda x: root(5 - x) > x + 1),
        ("**Worked example 1.**", "**Worked example 2.**", r"(-\infty, -3) \cup (-2, 3)", lambda x: Q(2*x)/(x*x - 9) <= Q(1)/(x + 2)), ("**Worked example 6.**", "### Check", r"(-\infty, 1) \cup (3, 4)", lambda x: abs(x*x - 5*x + 4) + abs(x - 3) > abs(x*x - 4*x + 1))):
        shown(head, until, "$" + pub + "$"); d = agree(read(pub), f); ok(d is None, f"{head} {pub} fails at {d}")
    shown("**Worked example 3.**", "### Worked", r"$(-\infty, -2] \cup [4, 4.4)$"); ok(agree(read(r"(-\infty, -2] \cup [4, \frac{44}{10})"), lambda x: x < 6 and x*x - 2*x - 8 >= 0 and x*x - 2*x - 8 < (6 - x)**2) is None, "WE3")
    for pub, f in (((-1, 3, 0, 0), lambda x: x*x - 2*x < 3), ((Q(4, 3), 6, 0, 0), lambda x: abs(2*x - 5) < x + 1), ((-4, Q(2, 3), 0, 0), lambda x: abs(x - 3) > abs(2*x + 1)), ((-4, 3, 0, 0), lambda x: x - 1 < 2*x + 3 < 9), ((2, 9, 0, 0), lambda x: x + 7 > (x - 5)**2)):
        ok(agree([pub], f) is None, f"example {pub}")
    ok(all((x*x - 4*abs(x) - 5 <= 0 and abs(x - 2) > 3) == (x in (-5, -4, -3, -2)) for x in range(-40, 40)), "WE2")
    n3 = lambda a: len([x for x in range(1, 60) if 2*x <= a]) == 3; ok([a for a in (Q(i, 4) for i in range(80)) if n3(a)] == [Q(i, 4) for i in range(24, 32)], "Ex 23")
    al = lambda a: all(a*Q(x, 10) + 3 > 0 for x in range(-10, 21)); ok([a for a in (Q(i, 4) for i in range(-40, 40)) if al(a)] == [Q(i, 4) for i in range(-5, 12)], "Ex 24")
    s = [(Q(a, 4), Q(b, 4)) for a in range(4, 21) for b in range(-4, 5)]; v = [2*a + b for a, b in s]; ok((min(v), max(v)) == (1, 11), "Ex 16")
    we4 = lambda a: any(abs(x - a) + abs(x - 2*a) <= 3 for x in (Q(i, 12) for i in range(48, 73))); ok([a for a in (Q(i, 6) for i in range(-60, 60)) if we4(a)] == [Q(i, 6) for i in range(10, 19)], "WE4")
    b = min(b for b in range(1, 99) for a in range(1, 99) if Q(7, 10) < Q(a, b) < Q(11, 15)); ok(b == 7, "WE5"); shown("**Worked example 5.**", "**Worked example 6.**", "The least $b$ is $7$")


# ---------------------------------------------------------------- the tests
def tests(T):
    sets = {(1, 1): lambda x: 7 - 2*x >= 1, (1, 6): lambda x: -3 < 2*x + 1 <= 9, (1, 10): lambda x: 2*x > 6 and x - 1 <= 7, (2, 1): lambda x: abs(3*x - 2) <= 7, (2, 5): lambda x: Q(1)/x < Q(1, 3), (2, 6): lambda x: 2 < abs(x - 1) <= 5, (2, 10): lambda x: (x - 3)**2*(x + 1) <= 0,
            (3, 2): lambda x: root(2*x + 5) > x + 1, (3, 4): lambda x: Q(x - 1)/(x*x - x - 6) >= 0, (3, 7): lambda x: 0 < x - 1 < 5 - x, (3, 9): lambda x: abs(2*x - 1) > abs(x + 4),
            (4, 5): lambda x: ((x*x - 3*x + 3) - 1)*(2*x*x - 11*x + 12) < 0, (4, 8): lambda x: all(3*x - 1 > m*(x*x - 1) for m in (Q(i, 8) for i in range(-8, 9)))}
    for (L, n), f in sets.items():
        q = T[L - 1]["q"][n - 1]
        for i, o in enumerate(q["o"]):
            d = agree(read(o), f); ok((d is None) == (i < q.get("m", 1)), f"T{L} Q{n} option {o}: {'fails at ' + str(d) if d is not None else 'also right'}")
    def choose(L, n, right): q = T[L - 1]["q"][n - 1]; ok([right(o) for o in q["o"]] == [True]*q.get("m", 1) + [False]*(len(q["o"]) - q.get("m", 1)), f"T{L} Q{n}")
    def number(L, n, v): ok(T[L - 1]["q"][n - 1]["n"] == v, f"T{L} Q{n}: {v}")
    I = {r"$-5 \le 2x - 1 < 5$": lambda x: -5 <= 2*x - 1 < 5, r"$-5 < 2x - 1 \le 5$": lambda x: -5 < 2*x - 1 <= 5, r"$-3 \le 2x + 1 < 5$": lambda x: -3 <= 2*x + 1 < 5, r"$-2 < x < 3$": lambda x: -2 < x < 3}
    choose(1, 3, lambda o: agree([(-2, 3, True, False)], I[o]) is None)
    R = {r"$ac > bc$": lambda a, b, c: a*c > b*c, r"$ac < bc$": lambda a, b, c: a*c < b*c, r"$a + c > b + c$": lambda a, b, c: a + c > b + c, r"$a - c > b - c$": lambda a, b, c: a - c > b - c}
    choose(1, 4, lambda o: all(R[o](a, b, c) for a in range(-5, 5) for b in range(a + 1, 6) for c in range(-4, 0)))
    number(1, 2, max(x for x in range(99) if 6*x < 45)); number(1, 5, len([x for x in range(1, 99) if 5*x - 4 < 3*x + 8])); number(1, 7, min(x for x in range(101) if Q(64 + 71 + x, 3) >= 70))
    salt = lambda x: Q(16, 100) < (50 + Q(4, 10)*x)/(500 + x) < Q(25, 100); choose(2, 4, lambda o: [x for x in range(0, 2000) if salt(x)] == list(range(int(re.findall(r"\d+", o)[0]) + 1, int(re.findall(r"\d+", o)[1]))))
    choose(2, 7, lambda o: read(o) == [(-2 - 4, 3 - 1, False, False)])
    H = [(Q(i, 7), Q(j, 7)) for i in range(-40, 40) for j in range(-40, 40)]; shade = lambda x, y: y < Q(2, 3)*x + 2; G = {r"$2x - 3y > -6$": lambda x, y: 2*x - 3*y > -6, r"$2x - 3y < -6$": lambda x, y: 2*x - 3*y < -6, r"$2x - 3y \ge -6$": lambda x, y: 2*x - 3*y >= -6, r"$3x - 2y > -6$": lambda x, y: 3*x - 2*y > -6}
    H += [(0, 2), (-3, 0)]; choose(2, 8, lambda o: all(G[o](x, y) == shade(x, y) for x, y in H))
    number(2, 2, len([x for x in range(-99, 99) if x != -5 and Q(x - 2, x + 5) <= 0])); number(2, 3, sum(x for x in range(-99, 99) if x*x - x < 12)); number(2, 9, min(x for x in range(999) if 400 + 12*x < 150 + 17*x))
    number(3, 1, len([x for x in range(-99, 99) if abs(x - 2) + abs(x + 3) <= 9])); number(3, 3, sum(a for a in range(-50, 50) if len([x for x in range(1, 99) if 2*x - a < 3]) == 4))
    number(3, 5, max(5*Q(s + d, 8) - Q(s - d, 8) for s in range(8, 25) for d in range(-4, 13)))
    tri = [(Q(i, 2), Q(j, 2)) for i in range(0, 13) for j in range(0, 13) if j >= i and i + 2*j <= 24]; A = [Q(i, 8) for i in range(-40, 41)]             # level 3 Q6: where is ax + y greatest?
    only = [a for a in A if [p for p in tri if a*p[0] + p[1] == max(a*x + y for x, y in tri)] == [(4, 4)]]; W = {r"$a > \frac{1}{2}$": lambda a: 2*a > 1, r"$a > -1$": lambda a: a > -1, r"$a \ge \frac{1}{2}$": lambda a: 2*a >= 1, r"$0 < a < \frac{1}{2}$": lambda a: 0 < 2*a < 1}
    choose(3, 6, lambda o: [a for a in A if W[o](a)] == only)
    number(3, 8, len([k for k in range(-50, 50) if all(k*Q(i, 9) + 5 > 0 for i in range(-18, 28))])); number(3, 10, len([x for x in range(-50, 50) if 2*max(x + 1, x + 4, 3*x - 2) < (x + 1) + (x + 4) + (3*x - 2)]))
    # level 4
    # Q1: the quadratics through (-1, p), (0, q), (1, r), with p, q, r on a grid in [-1, 1] that has the corners in it; each statement is then tried on all of them
    G = [Q(i, 4) for i in range(-4, 5)]; quad = [((p + r)/2 - q0, (r - p)/2, q0) for p in G for q0 in G for r in G]; ok(all(abs(a - b + c) <= 1 and abs(c) <= 1 and abs(a + b + c) <= 1 for a, b, c in quad), "T4 Q1 family")
    V = {r"The greatest possible value of $f(2)$ is $7$": max(4*a + 2*b + c for a, b, c in quad) == 7, r"$|a| + |b| + |c| \le 3$": max(abs(a) + abs(b) + abs(c) for a, b, c in quad) <= 3,
         r"The greatest possible value of $2a + b$ is $5$": max(2*a + b for a, b, c in quad) == 5, r"$|f(x)| \le 1$ for every $x$ in $[-1, 1]$": all(abs(a*x*x + b*x + c) <= 1 for a, b, c in quad for x in G)}
    choose(4, 1, lambda o: V[o]); ok(max(2*a + b for a, b, c in quad) == 4 and Q(5, 4) == 1 + Q(1, 2) - Q(1, 4), "T4 Q1 explanation")
    R = [(Q(i, 8), Q(j, 8)) for i in range(-48, 49) for j in range(-48, 49) if abs(i) + abs(j) <= 40 and abs(i - j) <= 16]
    c = [(Q(7, 2), Q(3, 2)), (Q(3, 2), Q(7, 2)), (Q(-7, 2), Q(-3, 2)), (Q(-3, 2), Q(-7, 2))]; number(4, 2, Q(abs(sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(c, c[1:] + c[:1]))), 2)); number(4, 3, len([1 for x, y in R if x == int(x) and y == int(y)]))
    V = [max(x*x + x*y + y*y for x, y in R) == Q(79, 4), max(2*x + y for x, y in R) == Q(17, 2), all(abs(i) + abs(j) <= 40 and abs(i - j) <= 16 for i in range(-20, 21) for j in range(-20, 21) if i*i + j*j <= 128), max(x*x + y*y for x, y in R) == 25]; ok(V == [True]*3 + [False], f"T4 Q4 {V}")
    ks = [Q(i, 8) for i in range(-80, 120)]; two = [k for k in ks if len([x for x in range(1, 7) if abs(x - k) <= 2]) == 2]
    K = [lambda k: 0 <= k < 1 or 6 < k <= 7, lambda k: 0 < k <= 1 or 6 <= k < 7, lambda k: 0 <= k <= 1 or 6 <= k <= 7, lambda k: 0 <= k < 1]; ok([[k for k in ks if f(k)] == two for f in K] == [True, False, False, False], "T4 Q6")
    q = T[3]["q"][5]["o"]; ok(q == [r"$0 \le k < 1$ or $6 < k \le 7$", r"$0 < k \le 1$ or $6 \le k < 7$", r"$0 \le k \le 1$ or $6 \le k \le 7$", r"$0 \le k < 1$ only"], "T4 Q6 options")
    a = T[3]["q"][6]["n"]; g = [Q(i, 100) for i in range(-2000, 2000)]; h = [x for x in g if x + a >= 0 and (x < 0 or x*x <= x + a)]; ok(max(h) - min(h) == 9 and len(h) == 901, "T4 Q7")
    # Q9: all values on a fine grid of the triangle; the ends must be reached, and nothing may lie outside
    v = {Q(y + 24, x + 24) + Q(x + 24, y + 24) for x in range(0, 97) for y in range(24, 121) if x + y <= 120}; choose(4, 9, lambda o: (read(o)[0][0], read(o)[0][1]) == (min(v), max(v)) and all(read(o)[0][2:])); gaps = sorted(v); ok(max(b - a for a, b in zip(gaps, gaps[1:])) < Q(1, 10), "T4 Q9 no holes")
    # Q10: each condition is tried for many a on a grid of x, and the a that pass are compared with the four sets
    X = [Q(i, 24) for i in range(-480, 481)]; A = [Q(i, 4) for i in range(-40, 41)]; C = {"P": lambda a: all(abs(x - 1) + abs(x + 2) > a for x in X), "Q": lambda a: any(abs(x - 1) - abs(x + 2) >= a for x in X),
         "R": lambda a: all(x*x - 2*a*x + a + 6 > 0 for x in X if x >= 0), "S": lambda a: all(x*x - (a + 1)*x + a < 0 for x in X + [3 - Q(1, 10**6)] if 1 < x < 3)}
    true = {k: [a for a in A if f(a)] for k, f in C.items()}; sets4 = {n: read(t) for n, t in re.findall(r"\((\d)\) (\$.*?\$)", T[3]["q"][9]["t"])}; ok(len(sets4) == 4, "T4 Q10 sets")
    choose(4, 10, lambda o: all([a for a in A if inside(sets4[v], a)] == true[k] for k, v in re.findall(r"([PQRS])–(\d)", o)))

    # statements worked out above, or a matter of words: the order of the options is pinned
    ok(T[0]["q"][7]["o"][0] == '$x + 35 \\le 240$' and T[0]["q"][7]["o"][-1] == '$x \\le 240$', "T1 Q8 options")
    ok(T[0]["q"][8]["o"][0] == '$4 - 3x \\le 7$' and T[0]["q"][8]["o"][-1] == '$5x - 2 = 8$', "T1 Q9 options")
    ok(T[3]["q"][3]["o"][0] == 'The greatest value of $x^2 + xy + y^2$ is $\\frac{79}{4}$' and T[3]["q"][3]["o"][-1] == 'The greatest value of $x^2 + y^2$ is $25$', "T4 Q4 options")


def plant():
    """Change every Answer line and every test answer in turn. All of them must be caught."""
    global NOTES
    keep, bad, tried = NOTES, [], 0
    for m in list(re.finditer(r"\*\*Answer:\*\* (.*)", keep)):
        old = m.group(1); new = re.sub(r"\d+", lambda d: str(int(d.group(0)) + 1), old, count=1) if re.search(r"\d", old) else "$(0, 1)$"
        NOTES = keep[:m.start(1)] + new + keep[m.end(1):]; tried += 1
        try: all_checks(); bad.append(f"notes: {old}")
        except (AssertionError, KeyError, ValueError): pass
    NOTES = keep
    for L in range(4):
        for n in range(10):
            T = json.loads(json.dumps(TESTS)); q = T[L]["q"][n]; tried += 1
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            try: tests(T); bad.append(f"T{L+1} Q{n+1}")
            except (AssertionError, KeyError): pass
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    all_checks(); print(f"class11_math_5: {count} checks passed")
    if "--plant" in sys.argv: plant()
