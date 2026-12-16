"""Recompute the answers in class 11 Maths Ch 6, Permutations and Combinations (notes and tests).

    python3 tools/verify/class11_math_6.py        (plain Python, a few seconds; add --plant to prove that wrong answers are caught)

Counts are found by LISTING the cases (itertools, or a loop over all the numbers), not by the formula taught in the chapter.
Where the full list is too long (words of 11 to 13 letters, 52 cards), words() counts letter by letter: it walks through the word
from left to right and adds up what can follow, and only big() uses C(n, r). The answers are READ from the "**Answer:**" lines.
"""
import json, math, os, re, sys
from collections import Counter
from functools import lru_cache
from itertools import combinations as co, permutations as pe, product as pr, combinations_with_replacement as cr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/6.permutations-and-combinations.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/6.permutations-and-combinations.json"), encoding="utf-8"))["tests"]
count = 0


def ok(c, what):
    global count
    count += 1
    if not c: raise AssertionError(what)
def n_(it, f=lambda x: True): return sum(1 for x in it if f(x))
def nums(lo, hi, f): return n_(range(lo, hi), f)
def diff(n): s = str(n); return len(set(s)) == len(s)
def made(n, digits): return not Counter(str(n)) - Counter(digits)
def subsets(s): return (c for r in range(len(s) + 1) for c in co(s, r))
def apart(p, special): return not any(a in special and b in special for a, b in zip(p, p[1:]))
def together(p, special): i = [k for k, x in enumerate(p) if x in special]; return max(i) - min(i) == len(i) - 1
def big(n, r): return math.factorial(n)//math.factorial(r)//math.factorial(n - r)


def words(letters, length=None, bad=lambda a, b: False):
    """Number of different words of this length (default: all the letters); bad(a, b) forbids a directly before b."""
    keys = sorted(set(letters)); length = length or len(letters)
    @lru_cache(None)
    def go(left, last, todo):
        if not todo: return 1
        return sum(go(left[:i] + (left[i] - 1,) + left[i+1:], k, todo - 1) for i, k in enumerate(keys) if left[i] and not (last and bad(last, k)))
    return go(tuple(letters.count(k) for k in keys), "", length)
def block(letters, group):
    """Words in which all the letters of group (as listed, with repeats) stand together."""
    rest = list(letters)
    for g in group: rest.remove(g)
    return words(tuple(rest) + ("#",)) * words(tuple(group))
def place(w): return sorted(set(pe(w))).index(tuple(w)) + 1
def circles(people, f=lambda c: True): return n_((people[0],) + q for q in pe(people[1:]) if f((people[0],) + q))
def next_to(c, a, b): d = abs(c.index(a) - c.index(b)); return d in (1, len(c) - 1)
def derange(n): return n_(pe(range(n)), lambda p: all(v != i for i, v in enumerate(p)))
def fixed(p): return sum(v == i for i, v in enumerate(p))
def splits(people, sizes):
    """Splits into groups WITHOUT names: a set of frozensets."""
    out = set()
    def go(left, todo, got):
        if not todo: out.add(frozenset(got)); return
        for c in co(sorted(left), todo[0]): go(left - set(c), todo[1:], got + [frozenset(c)])
    go(frozenset(people), tuple(sizes), []); return len(out)
def paths(m, n): return [set_path(u, m, n) for u in co(range(m + n), n)]
def set_path(u, m, n): return "".join("U" if i in u else "R" for i in range(m + n))
def visits(p, at): x = y = 0; return at == (0, 0) or any((x := x + (c == "R"), y := y + (c == "U")) == at for c in p)
def sums(total, r, lo=0, hi=99): return n_(pr(range(lo, min(hi, total) + 1), repeat=r - 1), lambda t: lo <= total - sum(t) <= hi)


# self-tests of the helpers on cases small enough to list
ok(words("ROOT") == len(set(pe("ROOT"))) == 12, "words"); ok(block("AABCD", "AB") == n_(set(pe("ABCDE")), lambda p: together(p, "AB")), "block"); ok(splits("ABCD", (2, 2)) == 3, "splits")


# ---------------------------------------------------------------- reading the notes
def section(head, n=0):
    i = [m.start() for m in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; m = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + m.start()]
def answers(text): return {int(m.group(1)): m.group(2).split("[!ANSWER]")[1] for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def final(a): return [int(x) for x in re.findall(r"\d+", re.search(r"\*\*Answer:\*\* (.*)", a).group(1))]
def check(a, want, what): ok(final(a) == list(want), f"{what}: notes say {final(a)}, listing gives {list(want)}")
def shown(head, until, *bits):
    i = NOTES.index(head); t = NOTES[i + (len(head) if head.startswith("**") else 0):NOTES.index(until, i + 5)]
    for b in bits: ok(re.search(r"(?<!\d)" + re.escape(str(b)) + r"(?!\d)", t), f"{head}: {b!r} missing")


@lru_cache(None)
def truth():
    """Every value found by listing, once."""
    T = {}; D = "0123456789"; f = math.factorial
    # 6.1
    T["6.1"] = {1: [n_(pr("HT", repeat=6))], 2: [n_(pe(range(26), 2))*n_(pe(range(10), 3))], 3: [n_(pe(D, 6), lambda p: p[0] + p[1] in ("41", "42", "46", "62", "64"))], 4: [n_(pr(range(5), repeat=3))]}
    T["6.2"] = {1: [f(9)//f(7)//f(3), f(6) - f(4)], 2: [n for n in range(1, 60) if f(n + 1) == 20*f(n - 1)]}
    T["6.3"] = {1: [sum(n_(pe([c for c in range(1, 9) if c not in w], 3)) for w in pe(range(1, 5), 2))], 2: [nums(7001, 100000, lambda n: diff(n) and made(n, "35789"))],
                3: [n_(pe(range(10), 5), lambda p: 0 in p and 1 not in p and 2 not in p)], 4: [nums(6000, 7000, lambda n: n % 5 == 0 and diff(n))]}
    T["6.4"] = {1: [len(set(pe("COMMITTEE")))], 2: [n_(set(pe("COMMITTEE")), lambda p: "MM" in "".join(p))]}
    ch = lambda n, r: n_(co(range(n), r)); box = "wwbbbrrrr"
    T["6.5"] = {1: [n for n in range(1, 60) if ch(n, 2) == 66], 2: [v for n in range(2, 16) for r in range(1, n) if (big(n, r - 1), big(n, r), big(n, r + 1)) == (36, 84, 126) for v in (n, r)],
                3: [ch(16, 11), n_(co(range(16), 11), lambda c: 0 in c and 1 in c), n_(co(range(16), 11), lambda c: 0 not in c and 1 not in c)], 4: [ch(15, 8) + ch(15, 9) - ch(15, 6) - ch(15, 7)],
                5: [n_(co(range(9), 3), lambda c: any(box[i] == "b" for i in c))]}
    V = "AEIOU"; two = lambda a, b: a in V and b in V
    T["6.6"] = {1: [words("INTERMEDIATE", bad=two)], 2: [place("RACHIT")], 3: [sum(5 for _ in co(range(12), 5))], 4: [n_(co(range(12), 7), lambda c: 2 <= sum(i < 6 for i in c) <= 5)],
                5: [n_(pe(range(7), 5), lambda p: {0, 1, 2} <= set(p) and together(p, (0, 1, 2)))]}
    # JEE practice
    J = {}; J[1] = [nums(10000, 100000, lambda n: n % 3 == 0 and diff(n) and made(n, "012345"))]; L = [int("".join(p)) for p in pe("3456")]; J[2] = [sum(x % 10 for x in L), sum(L)]
    pts = [(k, 0) for k in range(5)] + [(k, 50 + k*k*k + 7*k*k) for k in range(1, 14)]
    flat = lambda t: (t[1][0]-t[0][0])*(t[2][1]-t[0][1]) == (t[1][1]-t[0][1])*(t[2][0]-t[0][0]); col = n_(co(pts, 3), flat); ok(col == 10, "J3 points")
    def line(p, q): a, b = q[1] - p[1], p[0] - q[0]; c = a*p[0] + b*p[1]; g = math.gcd(a, b, c); s = -1 if (a, b) < (0, 0) else 1; return a*s//g, b*s//g, c*s//g
    J[3] = [len({line(p, q) for p, q in co(pts, 2)}), n_(co(pts, 3)) - col]
    J[4] = [n for n in range(3, 60) if n_(co(range(n), 2), lambda c: (c[1] - c[0]) % n not in (1, n - 1)) == 44]
    J[5] = [n_(co(range(8), 6), lambda c: 0 not in c or 1 in c)]; J[6] = [n_(co(range(17), 6), lambda c: sum(i < 10 for i in c) >= 3 and sum(i >= 10 for i in c) >= 2 and not {15, 16} <= set(c))]
    J[7] = [n_(subsets(range(12)), lambda c: any(i < 5 for i in c) and any(5 <= i < 9 for i in c))]
    J[9] = [sums(20, 4, 2), n_(pr(range(2, 15), repeat=3), lambda t: t[0] <= 5 and 20 - sum(t) >= 2)]
    cut = {min(min(c[i:] + c[:i] for i in range(8)) for c in (q, q[::-1])) for q in ((0,) + p for p in pe(range(1, 8)))}
    J[10] = [circles(tuple(range(8)), lambda c: next_to(c, 0, 1)), len(cut)]
    J[11] = [n_(pe(range(5)), lambda p: fixed(p) == 1), n_(pe(range(5)), lambda p: fixed(p) > 0)]
    d = [k for k in range(1, 1081) if 1080 % k == 0]; J[12] = [len(d), n_(d, lambda k: k % 12 == 0), n_(d, lambda k: math.isqrt(k)**2 == k)]
    J[13] = [splits(range(10), (5, 5)), splits(range(10), (4, 3, 3))]; J[14] = [place("KNIGHT")]; J[15] = [n_(paths(5, 3), lambda p: not visits(p, (2, 1)))]
    t = str(f(100)); J[17] = [len(t) - len(t.rstrip("0"))]; J[18] = [n_(paths(6, 4), lambda p: not visits(p, (2, 1)) and not visits(p, (4, 3)))]; J[19] = [sum(k*(k + 1) for k in range(1, 21))]; T["J"] = J
    # exercises
    T["A"] = {1: [n_(pr("12345", repeat=3)), n_(pe("12345", 3))], 2: [n_(pr("123456", repeat=3), lambda p: p[2] in "246")], 3: [n_(pe(range(10), 4))], 4: [n_(pe(D, 5), lambda p: p[:2] == ("6", "7"))], 5: [n_(pr("HT", repeat=3))], 6: [n_(pe(range(5), 2))]}
    T["B"] = {1: [f(8), f(4) - f(3)], 3: [f(8)//f(6)//2], 4: [x for x in range(1, 200) if x*f(6)*f(7) == f(8)*(f(6) + f(7))], 5: [n_(pe(range(6), 2)), n_(pe(range(9), 5))]}
    per = lambda n, r: f(n)//f(n - r) if 0 <= r <= n else None; V2 = "EUAIO"
    T["C"] = {1: [nums(100, 1000, lambda n: diff(n) and "0" not in str(n))], 2: [nums(1000, 10000, diff)], 3: [nums(100, 1000, lambda n: n % 2 == 0 and diff(n) and made(n, "123467"))], 4: [n_(pe("12345", 4)), n_(pe("12345", 4), lambda p: p[3] in "24")],
              5: [n_(pe(range(8), 2))], 6: [n for n in range(4, 60) if 9*per(n - 1, 3) == per(n, 4)], 7: [r for r in range(1, 6) if per(5, r) == 2*per(6, r - 1)] + [r for r in range(1, 6) if per(5, r) == per(6, r - 1)],
              8: [n_(pe("EQUATION"))], 9: [n_(pe("MONDAY", 4)), n_(pe("MONDAY")), n_(pe("MONDAY"), lambda p: p[0] in "OA")], 10: [words("MISSISSIPPI") - block("MISSISSIPPI", "IIII")],
              11: [words("ERMUTATION"), block("PERMUTATIONS", V2), n_(pe(range(12), 2), lambda p: abs(p[0] - p[1]) == 5)*words("ERMUTATION")]}
    T["D"] = {1: [ch(n, 2) for n in range(8, 18) if ch(n, 8) == ch(n, 2)], 2: [n for n in range(3, 20) if ch(2*n, 3) == 12*ch(n, 3)] + [n for n in range(3, 20) if ch(2*n, 3) == 11*ch(n, 3)], 3: [ch(21, 2)],
              4: [n_(co(range(9), 6), lambda c: sum(i < 5 for i in c) == 3)], 5: [n_(co(range(16), 9), lambda c: sum(i < 6 for i in c) == 3 and sum(6 <= i < 11 for i in c) == 3)], 6: [4*ch(48, 4)], 7: [n_(co(range(17), 11), lambda c: sum(i < 5 for i in c) == 4)],
              8: [n_(co(range(11), 5), lambda c: sum(i < 5 for i in c) == 2)], 9: [n_(co(range(9), 5), lambda c: 0 in c and 1 in c)]}
    g = lambda c: sum(i >= 9 for i in c); c7 = Counter(g(c) for c in co(range(13), 7)); EQ = "EUAIO"
    T["E"] = {1: [n_(pe("DAUGHTER", 5), lambda p: sum(x in "AUE" for x in p) == 2)], 2: [n_(pe("EQUATION"), lambda p: together(p, EQ) and together(p, "QTN"))], 3: [c7[3], c7[3] + c7[4], sum(c7[k] for k in range(4))],
              4: [sum(words("".join("EXAMINATION".replace(a, "", 1))) for a in set("EXAMINATION") if a < "E")], 5: [n_(pe("013579"), lambda p: p[0] != "0" and p[5] == "0")],
              6: [n_(co(range(5), 2))*n_(co(range(21), 2))*n_(pe(range(4)))], 7: [n_(co(range(12), 8), lambda c: 3 <= sum(i < 5 for i in c) <= 5)], 8: [4*ch(48, 4)], 9: [n_(pe(range(9)), lambda p: all(p[i] >= 5 for i in (1, 3, 5, 7)))],
              10: [big(22, 7) + big(22, 10)], 11: [block("ASSASSINATION", "SSSS")]}
    return T


def facts():
    """The statements changed after the review: the identities with their limits, and the divisors of 36."""
    ch = lambda n, r: n_(co(range(n), r))
    for m in range(5):
        for n in range(5):
            for r in range(m + n + 1): ok(ch(m + n, r) == sum(ch(m, i)*ch(n, r - i) for i in range(r + 1)), f"third identity {m} {n} {r}")
    ok(n_(range(1, 37), lambda d: 36 % d == 0) == 9 and "but there are $9$" in NOTES, "divisors of 36")


def all_checks(T=None):
    W = truth(); heads = ["6.1", "6.2", "6.3", "6.4", "6.5", "6.6", "J"]
    for n, h in enumerate(heads):
        A = answers(section("### Check yourself", n))
        for q, want in W[h].items(): check(A[q], want, f"{h} Q{q}")
    for h, name in (("A", "### A. The"), ("B", "### B. Fact"), ("C", "### C. Perm"), ("D", "### D. Comb"), ("E", "### E. Mixed")):
        A = answers(section(name))
        for q, want in W[h].items(): check(A[q], want, f"{h}{q}")
    worked(); teaching(); facts(); tests(T or TESTS)


@lru_cache(None)
def examples():
    """(start, next heading, numbers that must be printed there), all from listings."""
    ch = lambda n, r: n_(co(range(n), r)); V = "AEIOU"; IND = "INDEPENDENCE"; R = []
    add = lambda a, b, *v: R.append((a, b, v))
    add("A suitcase has", "In this chapter", n_(pe("0123456789", 4), lambda p: p[0] == "7")); add("A case where it breaks", "### Arranging", nums(10, 100, lambda n: n//10 > n % 10))
    add("**Example 1.**", "**Example 2.**", n_(pe("ROSE")), n_(pr("ROSE", repeat=4))); add("**Example 2.**", "**Example 3.**", n_(pe(range(4), 2))); add("**Example 3.**", "> [!TIP]", nums(10, 100, lambda n: n % 2 == 0 and set(str(n)) <= set("12345")))
    add("**Example 4.**", "> [!IMPORTANT]", sum(n_(pe(range(5), r)) for r in range(2, 6)), *[n_(pe(range(5), r)) for r in range(2, 6)]); add("**Example 5.**", "**Example 6.**", 120, 5040, 4920); add("**Example 7.**", "### Check", 100)
    add("**Example 8.**", "> [!NOTE]", n_(pe(range(12), 2))); add("**Example 9.**", "### When", nums(1000, 10000, lambda n: diff(n) and "0" not in str(n))); add("**Example 10.**", "Two ways, one", nums(101, 1000, lambda n: diff(n) and made(n, "012345")))
    add("**Example 13.**", "> [!WARNING]", n_(pe("DAUGHTER"), lambda p: together(p, "AUE")), n_(pe("DAUGHTER"), lambda p: not together(p, "AUE")))
    add("In INSTITUTE there", "> [!IMPORTANT]", words("INSTITUTE")); add("**Example 14.**", "**Example 15.**", len(set(pe("ALLAHABAD")))); add("**Example 15.**", "**Example 16.**", len(set(pe("RRRRYYYGG"))))
    add("**Example 16.**", "### Check", words(IND), words(IND.replace("P", "")), block(IND, "EEEEI"), words(IND) - block(IND, "EEEEI"), words("NDEENDENCE"))
    add("### Four facts", "Fact 4 is", ch(20, 2)); add("**Example 17.**", "**Example 18.**", 17, 1); add("**Example 18.**", "### Cards", ch(5, 3), n_(co(range(5), 3), lambda c: sum(i < 2 for i in c) == 1))
    hands = Counter(); suit = [0]*13 + [1]*13 + [2]*13 + [3]*13                              # all 270725 hands
    for c in co(range(52), 4):
        s = [suit[i] for i in c]; r = sum(x < 2 for x in s); hands["all"] += 1; hands["same"] += len(set(s)) == 1; hands["four"] += len(set(s)) == 4; hands["22"] += r == 2; hands["col"] += r in (0, 4); hands["face"] += all(i % 13 >= 10 for i in c)
    add("**Example 19.**", "### \"At", *hands.values()); t = lambda f: n_(co(range(11), 5), lambda c: f(sum(i < 4 for i in c)))
    add("**Example 20.**", "> [!WARNING]", t(lambda g: g == 0), t(lambda g: 1 <= g <= 4), t(lambda g: g >= 3)); add("> Don't count \"at least", "### Check", 112, 91)
    add("**Example 21.**", "### No two", n_(pe("INVOLUTE", 5), lambda p: sum(x in V for x in p) == 3)); add("**Example 22.**", "![", n_(pe(range(8)), lambda p: apart(p, (5, 6, 7))))
    w = sorted(set(pe("AGAIN"))); ok("".join(w[48]) == "NAAGI" and "".join(w[49]) == "NAAIG", "Ex 23"); add("**Example 23.**", "### Numbers", len(w), "NAAGI", "NAAIG")
    add("**Example 24.**", "### Check", n_(set(pe("1202424")), lambda p: int("".join(p)) > 1000000), words("1202424"))
    # J
    six = list(pe("ABCDEF")); add("### J2.", "**Why the last row", n_(six, lambda p: together(p, "ABC")), n_(six, lambda p: not together(p, "ABC")), n_(six, lambda p: p.index("A") < p.index("B") < p.index("C")))
    ok(n_(six, lambda p: apart(p, "ABC")) == 144, "J2 apart"); add("**Identical things in gaps.**", "**Choosing", words("WWWWWWWBBB", bad=lambda a, b: a == b == "B"))
    row = lambda c: all(b - a > 1 for a, b in zip(c, c[1:])); add("**Example 25.**", "**When only", n_(co(range(12), 4), row), n_(co(range(12), 4), lambda c: row(c) and c[3] - c[0] < 11))
    ok(len({min(q[i:] + q[:i] for i in range(4)) for q in set(pe("RRBB"))}) == 2 and len(set(pe("RRBB"))) == 6, "two circles")
    add("**Example 26.**", "### J4", circles(tuple(range(10)), lambda c: apart(c + (c[0],), (0, 1, 2, 3)))); add("**Example 27.**", "**The sum", nums(10000, 100000, lambda n: n % 4 == 0 and diff(n) and made(n, "012345")), 72)
    add("**Example 28.**", "If one", sum(int("".join(p)) for p in pe("2357"))); add("**Example 29.**", "**The power", place("ROTOR")); s = str(math.factorial(50)); add("**The power of a prime", "> [!IMPORTANT]", len(s) - len(s.rstrip("0")))
    d = [k for k in range(1, 361) if 360 % k == 0]; add("**Divisors are", "**When it", len(d), n_(d, lambda k: k % 2 == 0), sum(d))
    add("### J6.", "![", splits(range(9), (2, 3, 4))); add("So $12$ students", "**Example 30.**", splits(range(12), (4, 4, 4)), 6*splits(range(12), (4, 4, 4))); add("**Example 30.**", "### J7", n_(pr(range(3), repeat=5), lambda p: len(set(p)) == 3), splits(range(5), (3, 1, 1)), splits(range(5), (2, 2, 1)))
    add("Each solution is one row", "> [!IMPORTANT]", sums(10, 4)); add("**Example 31.**", "### J8", n_(pr(range(1, 7), repeat=3), lambda t: sum(t) == 15), sums(12, 3), 3*n_(pr(range(13), repeat=2), lambda t: t[0] >= 6 and sum(t) <= 12))
    D = [derange(k) for k in range(8)]; ok(all(D[k] == (k - 1)*(D[k-1] + D[k-2]) for k in range(2, 8)), "recurrence"); add("The values are worth", "Also $D_0", *D[1:7]); add("**Example 32.**", "> [!WARNING]", n_(pe(range(6)), lambda p: fixed(p) == 2))
    add("In the picture $n = 8$", "**Diagonals", ch(8, 2) - ch(5, 2) + 1, ch(8, 3) - ch(5, 3)); add("**Rectangles in", "**Shortest", sum((8 - a + 1)*(8 - b + 1) for a in range(1, 9) for b in range(1, 9)), sum((9 - a)**2 for a in range(1, 9)))
    P = paths(5, 4); ok("RURRUURUR" in P, "thick path"); add("Every such path has", "### J10", len(P), n_(P, lambda p: visits(p, (2, 2))), n_(P, lambda p: not visits(p, (2, 2)))); add("- $n$ **even**", "### Worked", max(ch(10, r) for r in range(11)), max(ch(9, r) for r in range(10)))
    add("**Worked example 1.**", "**Worked example 2.**", words("MISSISSIPPI", bad=lambda a, b: a == b == "S")); add("**Worked example 2.**", "**Worked example 3.**", words("COMBINATION", 4)); ok(words("COMBINATION", 4) == len(set(pe("COMBINATION", 4))), "WE2 listing")
    dv = [k for k in range(1, 361) if 360 % k == 0]; add("**Worked example 3.**", "### Worked", n_(pr(dv, repeat=2), lambda t: 360 % (t[0]*t[1]) == 0)); hill = lambda n: (lambda s: s[0] < s[1] < s[2] > s[3] > s[4])(str(n)); add("**Worked example 4.**", "**Worked example 5.**", nums(10000, 100000, hill))
    seven = [p for p in pe(range(7)) if fixed(p) == 0]; add("**Worked example 5.**", "**Worked example 6.**", len(seven), n_(seven, lambda p: p[0] == 1), n_(seven, lambda p: p[0] == 1 and p[1] != 0))
    def runs(p): return sorted(len(x) for x in re.findall("g+", "".join("g" if i < 4 else "b" for i in p)))
    ok(n_(pe(range(7)), lambda p: runs(p) == [1, 3]) == 24*6*12, "WE6 with 3 boys"); add("**Worked example 6.**", "### Check", 24*720*n_(set(pe("ggggbbbbbb")), lambda p: sorted(map(len, re.findall("g+", "".join(p)))) == [1, 3]))
    return R
def worked():
    for a, b, v in examples(): shown(a, b, *v)


def teaching():
    """Formulas and identities, for small n, against listings."""
    f = math.factorial; ch = lambda n, r: n_(co(range(n), r))
    for n in range(0, 8):
        for r in range(0, n + 1):
            ok(n_(pe(range(n), r)) == f(n)//f(n - r) and ch(n, r) == f(n)//f(r)//f(n - r) == ch(n, n - r), "P and C")
            if r: ok(ch(n, r) + ch(n, r - 1) == ch(n + 1, r) and r*ch(n, r) == n*ch(n - 1, r - 1) and ch(n, r)*r == ch(n, r - 1)*(n - r + 1), "Pascal, captain, ratio")
            ok(all(ch(n, r)*ch(r, s) == ch(n, s)*ch(n - s, r - s) for s in range(r + 1)) and sum(ch(k, r) for k in range(r, n + 1)) == ch(n + 1, r + 1), "leaders, largest")
            ok(n_(co(range(n), r), lambda c: all(b - a > 1 for a, b in zip(c, c[1:]))) == (ch(n - r + 1, r) if r <= n - r + 1 else 0), "gaps"); ok(not n or n_(cr(range(n), r)) == ch(n + r - 1, r), "repeats")
        ok(sum(ch(n, r) for r in range(n + 1)) == 2**n and ch(2*n, 2) == 2*ch(n, 2) + n*n, "2^n, 2n"); ok(derange(n) == sum((-1)**k*f(n)//f(k) for k in range(n + 1)), "D_n")
        if n > 2: ok(ch(n, 2) - n == n*(n - 3)//2 and circles(tuple(range(n))) == f(n - 1), "diagonals, circles")
    ok(all(sum(ch(m, k)*ch(n, r - k) for k in range(r + 1)) == ch(m + n, r) for m in range(5) for n in range(5) for r in range(m + n + 1)), "men and women"); ok(all(sums(n, r) == ch(n + r - 1, r - 1) and sums(n, r, 1) == ch(n - 1, r - 1) for n in range(1, 9) for r in range(2, 5)), "stars")
    ok(n_(subsets("aaabbcd")) and len({tuple(c) for c in subsets("aaabbcd")}) == 4*3*2**2, "identical selection")
    A, D, E = (answers(section(h, k)) for h, k in (("### Check yourself", 4), ("### Check yourself", 6), ("### E. Mixed", 0)))
    ok(n_(co(range(8), 5), lambda c: 2 <= sum(i < 4 for i in c) <= 3) == 2*ch(4, 2)*ch(4, 3), "6.5 Q6, small copy"); ok(r"2 \times {}^{20}C_{5} \times {}^{20}C_{6}" in A[6], "6.5 Q6")
    ok(r"{}^{11}C_{5} \times 9! \times 9!" in D[8], "J Q8"); n = sum(1 for s in co(range(6), 3) if {0, 1} <= set(s) and 2 not in s)*36; ok(n == ch(3, 1)*36, "J Q8, small copy"); ok("{}^{22}C_{7} + {}^{22}C_{10}" in E[10], "E10 form")


# ---------------------------------------------------------------- the tests
PIN = {(1, 3): "Giving a gold, a silver and a bronze medal to $3$ of $8$ runners"}
@lru_cache(None)
def keys():
    V = "AEIOU"; ch = lambda n, r: n_(co(range(n), r)); K = {}
    K[1, 1] = n_(pr(range(5), range(4), range(3))); K[1, 2] = math.factorial(9)//math.factorial(7)//2; K[1, 5] = ch(8, 3); K[1, 6] = len(set(pe("APPLE"))); K[1, 7] = n_(pr("2468", repeat=3)); K[1, 8] = n_(pr(range(3), range(4))) + 2; K[1, 9] = [n for n in range(7, 20) if ch(n, 5) == ch(n, 7)][0]; K[1, 10] = 1 + 1 + 2 + 6
    K[2, 1] = nums(1000, 10000, lambda n: n % 2 == 0 and diff(n) and made(n, "012356")); K[2, 2] = n_(pe("LOGARITHM"), lambda p: together(p, "OAI")); K[2, 3] = n_(co(range(10), 5), lambda c: sum(i < 4 for i in c) >= 2); K[2, 4] = [n for n in range(4, 12) if n_(pe(range(n), 4)) == 12*n*(n - 1)][0]
    K[2, 5] = n_(pe(range(8)), lambda p: apart(p, (0, 1, 2, 3))); K[2, 6] = n_(set(pe("11223")), lambda p: p[4] in "13"); K[2, 7] = n_(co(range(15), 2), lambda c: c[1] - c[0] not in (1, 14)); K[2, 8] = n_(pr(range(5), range(5), range(4), range(4)), lambda t: t[0] < t[1] and t[2] < t[3]); K[2, 9] = [n for n in range(5, 25) if ch(n, 5) == 2*ch(n, 4)][0]; K[2, 10] = n_(co(range(16), 2), lambda c: c[0]//2 != c[1]//2)
    K[3, 1] = place("PRIME"); K[3, 2] = len(set(pe("PINEAPPLE", 4))); K[3, 3] = circles(tuple(range(10)), lambda c: all((a % 2) != (b % 2) for a, b in zip(c, c[1:])) and not next_to(c, 0, 1)); K[3, 4] = n_(pr(range(1, 13), range(2, 13), range(3, 13)), lambda t: sum(t) == 12); K[3, 5] = n_(pr(range(3), repeat=6), lambda p: len(set(p)) == 3)
    K[3, 6] = sum(n for n in range(1000, 10000) if sorted(str(n)) == list("0135")); K[3, 7] = nums(1, 7201, lambda d: 7200 % d == 0 and d % 4 == 2); K[3, 8] = n_(pe(range(6)), lambda p: fixed(p) <= 2); side = "a"*3 + "b"*4 + "c"*6; K[3, 9] = n_(co(side, 3), lambda t: len(set(t)) > 1); K[3, 10] = n_(pe(range(10), 3), lambda p: all(abs(a - b) > 1 for a, b in co(p, 2)))
    P = paths(6, 4); turns = lambda p: sum(a != b for a, b in zip(p, p[1:])); K[4, 1] = sum(sorted(c)[2] for c in co(range(1, 13), 4)); K[4, 2] = n_(P, lambda p: turns(p) == 3 and not visits(p, (2, 1)) and not visits(p, (4, 3)))
    three = [p for p in P if turns(p) == 3]; ok([n_(three, lambda p: p[0] == a and (visits(p, (2, 1)), visits(p, (4, 3))) == w) for a in "RU" for w in ((True, False), (False, True), (True, True), (False, False))] == [3, 3, 1, 8]*2, "T4 Q2 explanation")
    def street(p): x = p.find("R", 0); return any(p[i] == "R" and (p[:i].count("R"), p[:i].count("U")) == (3, 2) for i in range(10))
    K["4.3"] = {"even": n_(P, lambda p: turns(p) % 2 == 0), "no two U": n_(P, lambda p: "UU" not in p), "street block": n_(P, street), "max": max(map(turns, P))}
    S = list(pe(range(1, 8))); pos = lambda p, *v: [p.index(x) for x in v]; inc = lambda t: all(a < b for a, b in zip(t, t[1:]))
    K["4.4"] = {"sum of every": n_(S, lambda p: all((a + b) % 2 for a, b in zip(p, p[1:]))), "$2, 4, 6$": n_(S, lambda p: inc(pos(p, 2, 4, 6)) and apart(p, (2, 4, 6))), "neighbour of neither": n_(S, lambda p: abs(p.index(1) - p.index(2)) == 1 and abs(p.index(3) - p.index(1)) > 1 and abs(p.index(3) - p.index(2)) > 1), "somewhere before": n_(S, lambda p: inc(pos(p, 1, 2, 3)))}
    K[4, 5] = n_(S, lambda p: int("".join(map(str, p))) % 11 == 0); K[4, 6] = n_(pe(range(6)), lambda p: fixed(p) == 0 and all(p[p[i]] != i for i in range(6)))
    def obtuse(t):
        Z = [(math.cos(math.radians(30*k)), math.sin(math.radians(30*k))) for k in t]
        return any(sum((Z[j][i] - Z[a][i])*(Z[k][i] - Z[a][i]) for i in (0, 1)) < -1e-9 for a, j, k in ((0, 1, 2), (1, 0, 2), (2, 0, 1)))
    K[4, 7] = n_(co(range(12), 3), obtuse); K[4, 9] = nums(10000, 100000, lambda n: len(set(str(n))) == 3); K[4, 10] = n_(pr([d for d in range(1, 73) if 72 % d == 0], repeat=3), lambda t: math.lcm(*t) == 72)
    rings = n_((p, c) for p in pe(range(5)) for c in co(range(1, 5), 2)); bags = sum(splits(range(6), s) for s in ((4, 1, 1), (3, 2, 1), (2, 2, 2)))
    K["4.8"] = {"P": rings, "Q": bags, "R": splits(range(7), (3, 2, 2)), "S": n_(pr(range(1, 14, 2), repeat=3), lambda t: sum(t) == 13)}
    return K
def tests(T):
    K = keys(); q = lambda L, n: T[L - 1]["q"][n - 1]; seen = 0
    for L in range(1, 5):
        for n in range(1, 11):
            if "n" in q(L, n): ok(q(L, n)["n"] == K[L, n], f"T{L} Q{n}: {q(L, n)['n']}, listing gives {K[L, n]}"); seen += 1
    ok(seen == 35, f"{seen} number questions"); o = q(1, 3)["o"]; ok(o[0] == PIN[1, 3], "T1 Q3"); o = q(1, 4)["o"]; ok([x == f"${n_(pe(range(7), 3))}$" for x in o] == [True] + [False]*3, "T1 Q4")
    for n, who in ((3, "4.3"), (4, "4.4")):
        o = q(4, n)["o"]; right = []
        for s in o:
            if "more than" in s: right.append(K[who]["max"] <= int(re.search(r"\$(\d+)\$ turns", s).group(1))); continue
            v = [v for k, v in K[who].items() if k != "max" and k in s.replace("<b>", "").replace("</b>", "")]; ok(len(v) == 1, f"T4 Q{n}: {s}"); right.append(int(re.search(r"\$(\d+)\$", s).group(1)) == v[0])
        ok(right == [True]*q(4, n)["m"] + [False]*(4 - q(4, n)["m"]), f"T4 Q{n}: {right} {K[who]}")
    num = dict(re.findall(r"\((\d)\) \$(\d+)\$", q(4, 8)["t"])); right = [all(int(num[v]) == K["4.8"][k] for k, v in re.findall(r"([PQRS])–(\d)", s)) for s in q(4, 8)["o"]]; ok(right == [True] + [False]*3, f"T4 Q8 {K['4.8']}")


def plant():
    """Change every Answer line and every test answer in turn, and one number in each worked example. All of them must be caught."""
    global NOTES
    keep, bad, tried = NOTES, [], 0; up = lambda t: re.sub(r"\d+", lambda d: str(int(d.group(0)) + 1), t, count=1)
    for m in list(re.finditer(r"\*\*Answer:\*\* (.*)", keep)):
        NOTES = keep[:m.start(1)] + up(m.group(1)) + keep[m.end(1):]; tried += 1
        try: all_checks(); bad.append(f"notes: {m.group(1)}")
        except AssertionError: pass
    for a, b, v in examples():
        i = keep.index(a); j = keep.index(b, i + 5); x = str(v[0]); part = re.sub(r"(?<!\d)" + re.escape(x) + r"(?!\d)", "99999", keep[i + len(a):j]); NOTES = keep[:i + len(a)] + part + keep[j:]; tried += 1
        try: worked(); bad.append(f"{a}: {x}")
        except (AssertionError, ValueError): pass
    NOTES = keep
    for L in range(4):
        for n in range(10):
            T = json.loads(json.dumps(TESTS)); q = T[L]["q"][n]; tried += 1
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            try: tests(T); bad.append(f"T{L+1} Q{n+1}")
            except AssertionError: pass
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    all_checks(); print(f"class11_math_6: {count} checks passed")
    if "--plant" in sys.argv: plant()
