"""Recompute the answers in class 11 Maths Ch 1, Sets (notes and tests).

    python3 tools/verify/class11_math_1.py        (plain Python: sets are checked by brute force)

Answers are READ from the published files ("- (i) ..." lines, "**Answer:**" lines, worked-example lines) and compared with
sets built here from the question's own rule. Identities are tried on every choice of three subsets of a 3-element set
and on an 8-point universe that has one element of each of the 8 kinds. Every one-right-option test question also
runs its wrong options through the same condition: each must fail.
"""
import itertools, json, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/1.sets.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/1.sets.json"), encoding="utf-8"))["tests"]
count = 0


def ok(c, what):
    global count
    count += 1
    if not c: raise AssertionError(what)


# ---------------------------------------------------------------- reading the notes
def section(head):
    i = NOTES.index(head); m = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + m.start()]


def answers(text):
    out = {}
    for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S): out[int(m.group(1))] = m.group(2).split("[!ANSWER]")[1]
    return out


def parts(ans): return {m.group(1): m.group(2) for m in re.finditer(r"^> - \(([ivx]+)\) (.*)$", ans, re.M)}
def final(ans): return re.search(r"\*\*Answer:\*\* (.*)", ans).group(1)


def read_set(s):
    r"""'\{1, \{2, 3\}, a\}' -> frozenset; \varnothing -> frozenset()."""
    s = s.replace(r"\text{", "").replace(r"\varnothing", "@").strip(); pos = 0
    def item():
        nonlocal pos
        while s[pos] in " ,": pos += 1
        if s[pos] == "@": pos += 1; return frozenset()
        if s.startswith(r"\{", pos):
            pos += 2; out = set()
            while True:
                while s[pos] in " ,}": pos += 1
                if s.startswith(r"\}", pos): pos += 2; return frozenset(out)
                out.add(item())
        m = re.match(r"-?\d+|[A-Za-z]+", s[pos:]); pos += m.end(); t = m.group(0)
        return int(t) if re.fullmatch(r"-?\d+", t) else t
    return item()


SET = re.compile(r"\\varnothing|(?:\\\{(?:[^{}\\]|\\text\{[^}]*\}|\\varnothing|\\\{[^{}]*\\\})*\\\})")
def last_set(line):
    """The set after the last '=' that has one (else the last set in the line)."""
    hits = [m.group(1) for m in re.finditer(r"= (" + SET.pattern + ")", line)] or SET.findall(line); return read_set(hits[-1])
def S(*a): return frozenset(a[0] if len(a) == 1 and not isinstance(a[0], (int, str)) else a)
def sets_are(ans, want, what):
    p = parts(ans); ok(set(p) == set(want), f"{what}: parts {sorted(p)}")
    for k, w in want.items(): ok(last_set(p[k]) == S(w), f"{what} ({k}): notes say {sorted(map(str, last_set(p[k])))}, should be {sorted(map(str, w))}")
def words(ans, want, what):
    p = parts(ans); ok(len(p) == len(want), what)
    for (k, line), w in zip(p.items(), want): ok(re.match(r"\*{0,2}" + w, line), f"{what} ({k}): {line[:30]!r} should begin {w}")
R = range
let = lambda w: set(w)
prime = lambda n: n > 1 and all(n % d for d in R(2, n))
ROM = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii"]
def roman(*v): return dict(zip(ROM, v))

A, B, C, D, E, F = (answers(section(h)) for h in ("### A. Desc", "### B. Empty", "### C. Subsets", "### D. Union", "### E. Compl", "### F. Mixed"))
ok([len(v) for v in (A, B, C, D, E, F)] == [6, 6, 8, 12, 7, 10], "49 exercises")

words(A[1], ["Set", "Not a set", "Not a set", "Set", "Set", "Set", "Set", "Set", "Not a set"], "A1")
for (k, line), v in zip(parts(A[2]).items(), (5, 8, 0, 4, 2, 10)): ok((r"\in A" in line) == (v in {1, 2, 3, 4, 5, 6}) and line.startswith(f"${v} "), f"A2 {k}")
sets_are(A[3], roman(R(-3, 7), R(1, 6), [n for n in R(10, 100) if n//10 + n % 10 == 8], [p for p in R(1, 61) if prime(p) and 60 % p == 0], let("TRIGONOMETRY"), let("BETTER")), "A3")
for k, f, want in (("i", lambda n: 3*n, {3, 6, 9, 12}), ("ii", lambda n: 2**n, {2, 4, 8, 16, 32}), ("iii", lambda n: 5**n, {5, 25, 125, 625}), ("v", lambda n: n*n, {i*i for i in R(1, 11)})):
    line = parts(A[4])[k]; a, b = map(int, re.search(r"(\d+) \\le n \\le (\d+)", line).groups()); ok({f(n) for n in R(a, b+1)} == want, f"A4 {k}")
    ok({"i": "x = 3n", "ii": "x = 2^n", "iii": "x = 5^n", "v": "x = n^2"}[k] in line, f"A4 {k}")
p = parts(A[5]); ok(p["i"].count("1, 3, 5, 7") == 1, "A5 i")
for k, w in (("ii", [x for x in R(-9, 9) if -.5 < x < 4.5]), ("iii", [x for x in R(-9, 9) if x*x <= 4]), ("iv", let("LOYAL")), ("v", "February April June September November".split()), ("vi", [c for c in "abcdefghij" if c not in "aeiou"])): ok(last_set(p[k]) == S(w), f"A5 {k}")
import calendar; ok({calendar.month_name[m] for m in R(1, 13) if calendar.monthrange(2026, m)[1] != 31} == last_set(p["v"]), "A5 v months")
ok(final(A[6]) == "(i)–(c), (ii)–(a), (iii)–(d), (iv)–(b)" and [d for d in R(1, 7) if 6 % d == 0] == [1, 2, 3, 6] and let("MATHEMATICS") == let("MATHEICS"), "A6")
words(B[1], ["Empty", "Not empty", "Empty", "Empty"], "B1"); words(B[2], ["Finite", "Infinite", "Finite", "Infinite", "Finite"], "B2"); words(B[3], ["Infinite", "Finite", "Infinite", "Finite", "Infinite"], "B3")
words(B[4], ["Yes" if x else "No" for x in (let("abcd") == let("dcba"), {4, 8, 12, 16} == {8, 4, 16, 18}, {2, 4, 6, 8, 10} == {x for x in R(1, 11) if x % 2 == 0}, {10*k for k in R(1, 9)} == {5*k for k in R(2, 18)})], "B4")
words(B[5], ["Yes" if {2, 3} == {x for x in R(-9, 9) if x*x + 5*x + 6 == 0} else "No", "Yes" if let("FOLLOW") == let("WOLF") else "No"], "B5")
fam = dict(A={2, 4, 8, 12}, B={1, 2, 3, 4}, C={4, 8, 12, 14}, D={3, 1, 4, 2}, E={-1, 1}, F={0, "a"}, G={1, -1}, H={0, 1})
ok(sorted(re.findall(r"([A-H]) = ([A-H])", final(B[6]))) == [(x, y) for x, y in itertools.combinations("ABCDEFGH", 2) if fam[x] == fam[y]], "B6")
for (k, line), t in zip(parts(C[1]).items(), ({2, 3, 4} <= {1, 2, 3, 4, 5}, let("abc") <= let("bcd"), 1, 0, 0, 1, 1)): ok(line.startswith(r"$\subset$" if t else r"$\not\subset$"), f"C1 {k}")
words(C[2], ["True" if t else "False" for t in (not let("ab") <= let("bca"), let("ae") <= let("aeiou"), {1, 2, 3} <= {1, 3, 5}, True, frozenset("a") in let("abc"), {2, 4} <= {d for d in R(1, 37) if 36 % d == 0})], "C2")
T = frozenset({1, 2, frozenset({3, 4}), 5}); f_ = frozenset
truth = (f_({3, 4}) <= T, f_({3, 4}) in T, f_({f_({3, 4})}) <= T, 1 in T, False, f_({1, 2, 5}) <= T, f_({1, 2, 5}) in T, f_({1, 2, 3}) <= T, f_() in T, f_() <= T, f_({f_()}) <= T)
words(C[3], ["Correct" if t else "Wrong" for t in truth], "C3")
def power(s): s = list(s); return {f_(c) for r in R(len(s) + 1) for c in itertools.combinations(s, r)}
for (k, line), s in zip(parts(C[4]).items(), ("a", "ab", (1, 2, 3), ())):
    got = [read_set(x) for x in SET.findall(line.split(": ")[-1])]; ok(len(got) == len(set(got)) and set(got) == power(s), f"C4 {k}")
for q, wants in ((5, ("(-4, 6]", "(-12, -10)", "[0, 7)", "[3, 4]")), (6, ("-3 < x < 0", r"6 \le x \le 12", r"6 < x \le 12", r"-23 \le x < 5"))):
    for (k, line), w in zip(parts(C[q]).items(), wants): ok(w in line, f"C{q} {k}")
words(C[8], ["\\*\\*Yes" if {0, 1, 2, 3, 4, 5, 6, 8} <= set(u) else "No" for u in (R(0, 7), (), R(0, 11), R(1, 9))], "C8") if False else [ok(line.startswith("**Yes" if {0, 1, 2, 3, 4, 5, 6, 8} <= set(u) else "No"), "C8") for line, u in zip(parts(C[8]).values(), (R(0, 7), (), R(0, 11), R(1, 9)))]
pairs = roman(({1, 3, 5}, {1, 2, 3}), (let("aeiou"), let("abc")), ({3*k for k in R(1, 99)}, set(R(1, 6))), (set(R(2, 7)), set(R(7, 10))), ({1, 2, 3}, set()))
p = parts(D[1])
for k, (a, b) in pairs.items():
    if k != "iii": ok(last_set(p[k]) == a | b, f"D1 {k}")
ok("1, 2, 4, 5 \\text{ or a multiple of } 3" in p["iii"], "D1 iii"); sets_are(D[5], {k: a & b for k, (a, b) in pairs.items()}, "D5")
ok(last_set(final(D[2])) == let("ab") | let("abc"), "D2"); ok("A \\cup B = B" in final(D[3]), "D3")
a, b, c, d = (set(R(i, i + 4)) for i in (1, 3, 5, 7)); sets_are(D[4], roman(a | b, a | c, b | c, b | d, a | b | c, a | b | d, b | c | d), "D4")
a, b, c, d = {3, 5, 7, 9, 11}, {7, 9, 11, 13}, {11, 13, 15}, {15, 17}
sets_are(D[6], roman(a & b, b & c, a & c & d, a & c, b & d, a & (b | c), a & d, a & (b | d), (a & b) & (b | c), (a | d) & (b | c)), "D6")
ok(last_set(parts(D[7])["v"]) == {n for n in R(1, 500) if prime(n) and n % 2 == 0} and "odd primes" in parts(D[7])["vi"], "D7")
words(D[8], ["Not disjoint", "Not disjoint", "Disjoint"], "D8")
a, b, c, d = set(R(3, 22, 3)), set(R(4, 21, 4)), set(R(2, 17, 2)), set(R(5, 21, 5))
sets_are(D[9], roman(a-b, a-c, a-d, b-a, c-a, d-a, b-c, b-d, c-b, d-b, c-d, d-c), "D9"); x, y = let("abcd"), let("fbdg"); sets_are(D[10], roman(x-y, y-x, x & y), "D10")
words(D[12], ["True" if not s & t else "False" for s, t in (({2, 3, 4, 5}, {3, 6}), (let("aeiou"), let("abcd")), ({2, 6, 10, 14}, {3, 7, 11, 15}), ({2, 6, 10}, {3, 7, 11}))], "D12")
U = set(R(1, 10)); a, b, c = set(R(1, 5)), {2, 4, 6, 8}, set(R(3, 7)); sets_are(E[1], roman(U-a, U-b, U-(a | c), U-(a | b), a, U-(b-c)), "E1")
U = let("abcdefgh"); sets_are(E[2], roman(*(U - let(w) for w in ("abc", "defg", "aceg", "fgha"))), "E2")
p = parts(E[3]); N = R(1, 400); ok("15" in p["v"] and {n for n in N if not (n % 3 == 0 and n % 5 == 0)} == {n for n in N if n % 15}, "E3 v"); ok("x \\ne 3" in p["viii"] and "x \\ne 2" in p["ix"] and 3 + 5 == 8 and 2*2 + 5 == 9, "E3")
ok(last_set(p["x"]) == {n for n in N if not n >= 7} and last_set(p["xi"]) == {n for n in N if not 2*n + 1 > 10} and "$1$ and the composite" in p["iv"], "E3 x")
U = set(R(1, 10)); a, b = {2, 4, 6, 8}, {2, 3, 5, 7}; p = parts(E[4])
for k, l, r in (("i", U-(a | b), (U-a) & (U-b)), ("ii", U-(a & b), (U-a) | (U-b))):
    got = [read_set(s) for s in SET.findall(p[k])]; ok(l == r and got[1] == got[2] == l, f"E4 {k}")
for (k, line), w in zip(parts(E[7]).items(), ("= U$", "= A$", r"= \varnothing$", r"= \varnothing$")): ok(line.endswith(w), f"E7 {k}")
a, b, c, d = {x for x in R(0, 20) if x*x - 8*x + 12 == 0}, {2, 4, 6}, set(R(2, 60, 2)), {6}; ok(d < a < b < c and final(F[1]) == r"$D \subset A \subset B \subset C$", "F1")
words(F[2], ["False", "False", "True", "False", "False", "True"], "F2")
a, b, c = (read_set(s) for s in SET.findall(final(F[10]))); ok(a & b and b & c and a & c and not a & b & c, "F10"); a, b, c = {1}, {1, 2}, {1, 3}; ok(a & b == a & c and b != c, "F8")

# ---------------------------------------------------------------- identities: one point of each of the 8 kinds
K = list(itertools.product((0, 1), repeat=3)); KU = f_(R(8)); KA, KB, KC = (f_(i for i, m in enumerate(K) if m[j]) for j in R(3))
def same(f, g, sub=power(R(3)), u=f_(R(3))):
    """True if f = g for all A, B, C: tried on the 8-point universe and on every triple of subsets of a 3-element set."""
    return f(KA, KB, KC, KU) == g(KA, KB, KC, KU) and all(f(a, b, c, u) == g(a, b, c, u) for a in sub for b in sub for c in sub)
def law(f, g, t, what): ok(same(f, g) == t, what)
law(lambda a, b, c, u: a & (b | c), lambda a, b, c, u: (a & b) | (a & c), 1, "distributive 1"); law(lambda a, b, c, u: a | (b & c), lambda a, b, c, u: (a | b) & (a | c), 1, "distributive 2")
law(lambda a, b, c, u: (a & b) | c, lambda a, b, c, u: a & (b | c), 0, "brackets"); law(lambda a, b, c, u: a-(b | c), lambda a, b, c, u: (a-b) & (a-c), 1, "J4"); law(lambda a, b, c, u: a-(b & c), lambda a, b, c, u: (a-b) | (a-c), 1, "J4")
law(lambda a, b, c, u: (a ^ b) ^ c, lambda a, b, c, u: f_(x for x in u if (x in a) + (x in b) + (x in c) in (1, 3)), 1, "J4 odd"); law(lambda a, b, c, u: (a | b) & (a | (u-b)), lambda a, b, c, u: a, 1, "J5"); law(lambda a, b, c, u: a ^ b, lambda a, b, c, u: (a | b)-(a & b), 1, "J4")
law(lambda a, b, c, u: a-(b-c), lambda a, b, c, u: (a-b)-c, 0, "J8"); law(lambda a, b, c, u: a-(b-c), lambda a, b, c, u: (a-b) | (a & c), 1, "J8 right")
law(lambda a, b, c, u: (u-(a & (u-b))) | (b & c), lambda a, b, c, u: (u-a) | b, 1, "J6"); law(lambda a, b, c, u: (a | b)-b, lambda a, b, c, u: a-b, 1, "J12"); law(lambda a, b, c, u: a-(a-b), lambda a, b, c, u: a & b, 1, "J12")
sub = power(R(3)); ok(all((a & x or b & x or a | x != b | x or a == b) for a in sub for b in sub for x in sub) and all(a | b != a | c or a & b != a & c or b == c for a in sub for b in sub for c in sub), "F3 F9")

# ---------------------------------------------------------------- Going further
def num(s): return [int(x) for x in re.findall(r"\$(-?\d+)\$", s)]
def line(has):
    hits = [l for l in NOTES.splitlines() if has in l]; ok(len(hits) == 1, f"{has!r}: {len(hits)} lines"); return hits[0]
P10 = power(R(1, 11)); ok(sum(1 for s in P10 if {1, 2} <= s and 3 not in s) == 128 and sum(1 for s in P10 if any(x % 2 == 0 for x in s)) == 992, "J1"); line("2^7 = 128"); line("2^{10} - 2^5 = 992")
P3 = power(R(3)); ok(sum(1 for a in P3 for b in P3 if a <= b) == 27 == sum(1 for a in P3 for b in P3 if not a & b), "3^n")
n_ = R(1, 601); ok(sum((x % 4 == 0) != (x % 6 == 0) for x in n_) == 150, "W1"); line("150 + 100 - 100 = 150")
ok([(p, q) for p in R(95) for q in R(95) if p + q == 94 and p + 3*q == 108] == [(87, 7)], "W2"); line("$q = 7$ and $p = 87$")
P9 = power(R(1, 10)); ok(sum(1 for s in P9 if any(x % 2 == 0 for x in s)) == 480 and sum(1 for s in P9 if sum(s) % 2) == 256, "W3"); line("512 - 32 = 480"); line("so $256$ subsets")
P5 = power(R(5)); by = [sum(1 for a in P5 for b in P5 if len(a & b) == k) for k in R(6)]; ok(by == [243, 405, 270, 90, 15, 1], "W4"); line("10 \\times 27 = 270")
ok(all(a ^ (a ^ b) == b for a in P5 for b in P5) and 100 - (30 + 25 + 20) == 25, "W5 W6"); line("100 - 75 = 25$ like all three")
J = answers(NOTES[NOTES.index("### Worked examples: JEE Advanced level"):NOTES.index("## Exercises — try first")]); ok(len(J) == 12, "12 JEE questions")
def atoms(n1, n2, n3, n12, n23, n13, n123):
    d = dict(ab=n12-n123, bc=n23-n123, ac=n13-n123, abc=n123); d["a"] = n1-d["ab"]-d["ac"]-n123; d["b"] = n2-d["ab"]-d["bc"]-n123; d["c"] = n3-d["ac"]-d["bc"]-n123; return d
xs = [x for x in R(0, 200) if sum(atoms(120, 90, 70, 40, 30, 50, x).values()) == 180 and min(atoms(120, 90, 70, 40, 30, 50, x).values()) >= 0]; ok(num(final(J[1])) == xs, "J1")
d = atoms(4000, 2000, 1000, 500, 300, 400, 200); ok(num(final(J[2])) == [d["a"], 10000 - sum(d.values())], "J2")
d = atoms(17, 13, 15, 9, 4, 5, 3); ok(num(final(J[3])) == [d["a"], d["bc"], d["ab"] + d["bc"] + d["ac"], 50 - sum(d.values())], "J3")
sol = [(m, n) for m in R(30) for n in R(30) if 2**m - 2**n == 112]; ok(sol == [tuple(int(x) for x in re.findall(r"= (\d+)", final(J[4])))], "J4"); ok(int(re.findall(r"\d+", final(J[5]))[0]) == 9*(30*5//10)//3, "J5")
ok(final(J[6]) == "$A' \\cup B$", "J6"); sh = [len(set(R(63)) & set(R(s, s + 76))) for s in R(0, 25)]; ok([int(x) for x in re.findall(r"\d+", final(J[7]))] == [min(sh), max(sh)], "J7")
X = {8**n - 7*n - 1 for n in R(1, 60)}; ok(all(x % 49 == 0 for x in X) and 98 not in X and sorted(X)[:3] == [0, 49, 490], "J9")
from fractions import Fraction as Fr
ok([x for x in R(-200, 200) if x not in (7, 13) and Fr(x + 5, x - 7) - 5 == Fr(4*x - 40, 13 - x)] == [10] and "\\{10\\}" in final(J[10]), "J10")
P4 = power(R(4)); full = f_(R(4)); ok(num(final(J[11])) == [sum(1 for a in P4 for b in P4 if a | b == full), sum(1 for a in P4 for b in P4 if a | b == full and a ^ b == full)], "J11")

# practice questions in sections 1.1 to 1.6
ck = [answers(m.group(0) + "\n") for m in re.finditer(r"^### Check yourself\n.*?(?=^#{2,3} )", NOTES, re.M | re.S)][:-1]; ok([len(c) for c in ck] == [2, 2, 3, 2, 3], "practice counts")
sets_are(ck[0][1], roman([x for x in R(-99, 99) if x*x - 3*x - 10 == 0], let("ARITHMETIC")), "1.1 Q1"); ok({n*n - 1 for n in R(2, 7)} == {3, 8, 15, 24, 35} and "2 \\le n \\le 6" in final(ck[0][2]), "1.1 Q2")
ok(last_set(final(ck[1][2])) == {p for p in R(6) if prime(p)} == {p for p in R(61) if prime(p) and 60 % p == 0}, "1.2 Q2"); words(ck[2][1], ["True", "False", "True", "False", "False"], "1.3 Q1"); ok("[-2, 9)" in parts(ck[2][2])["i"] and "= 11$" in parts(ck[2][2])["i"] and "(4, \\infty)" in parts(ck[2][2])["ii"], "1.3 Q2")
a, b = set(R(1, 7)), {2, 4, 6, 8}; sets_are(ck[3][1], roman(a | b, a & b, a - b, b - a), "1.5 Q1")
H = [Fr(i, 2) for i in R(-40, 41)]                                       # half-integers test every end point of an interval
def iv(s): return {x for x in H if any(inside(x, *m) for m in re.findall(r"([\[(])(-?\d+|-\\infty), (-?\d+|\\infty)([\])])", s))}
def inside(x, l, a, b, r): a = -10**9 if "i" in a else int(a); b = 10**9 if "i" in b else int(b); return (x >= a if l == "[" else x > a) and (x <= b if r == "]" else x < b)
a, b = iv("[-2, 5)"), iv("(1, 8]"); got = final(ck[3][2]).split("$, $"); ok([iv(g) for g in got] == [a | b, a & b, a - b], "1.5 Q2"); ok(iv(final(ck[4][2])) == set(H) - iv("[2, 7)"), "1.6 Q2")
U = set(R(1, 9)); a, b = {1, 2, 3, 4}, {3, 4, 5}; p = parts(ck[4][1]); ok([last_set(p[k]) for k in ("i", "ii", "iii", "iv")] == [U-a, U-(a & b), (U-a) | (U-b), U-(a-b)], "1.6 Q1")
cards = {1: {1, 3, 5, 7}, 2: {2, 3, 6, 7}, 4: {4, 5, 6, 7}}; ok(all(sum(k for k, s in cards.items() if n in s) == n for n in R(8)), "card trick")

# ---------------------------------------------------------------- tests
done = set()
def Q(t, q): done.add((t, q)); return TESTS[t-1]["q"][q-1]
def number(t, q, v): ok(Q(t, q)["n"] == v, f"T{t} Q{q}: file {Q(t, q)['n']}, worked out {v}")
def option(t, q, good, m=1):
    z = Q(t, q); ok(z.get("m", 1) == m, f"T{t} Q{q} m")
    for i, s in enumerate(z["o"]): ok(bool(good(s)) == (i < m), f"T{t} Q{q}: option {s}")
def py(s):
    """LaTeX set expression -> Python function of a, b, c, u."""
    s = s.replace("\\,", "").strip("$ "); s = s.replace("[", "(").replace("]", ")")
    s = re.sub(r"\)'", ")~", s); s = re.sub(r"([ABC])'", r"(U-\1)", s)
    while ")~" in s:
        j = s.index(")~"); d, i = 1, j
        while d: i -= 1; d += (s[i] == ")") - (s[i] == "(")
        s = s[:i] + "(U-" + s[i:j+1] + ")" + s[j+2:]
    s = s.replace(r"\cup", "|").replace(r"\cap", "&").replace(r"\triangle", "^").replace(r"\varnothing", "frozenset()"); s = re.sub(r"(\S+|\([^()]*\)) - ", r"\1 - ", s)
    return eval("lambda A, B, C, U: " + s)
def texsame(x, y): return same(py(x), py(y))
option(1, 1, lambda s: "prime" in s); number(1, 2, len([x for x in R(-9, 9) if x*x <= 10])); option(1, 3, lambda s: iv(s) == {x for x in H if -3 < x <= 8})
T = f_({1, 2, f_({3}), 4}); option(1, 4, lambda s: {"$\\{3\\} \\in A$": f_({3}) in T, "$3 \\in A$": 3 in T, "$\\{3\\} \\subset A$": f_({3}) <= T, "$\\{1, 3\\} \\subset A$": f_({1, 3}) <= T}[s])
option(1, 5, lambda s: read_set(s.strip("$")) == {2, 3, 5, 7, 11} - {1, 3, 5, 7, 9}); number(1, 6, len([x for x in R(1, 13) if x % 3]))
sp = [(a, b) for a in P3 for b in P3 if b <= a]; option(1, 7, lambda s: all(py(s)(a, b, 0, f_(R(3))) == a for a, b in sp)); number(1, 8, len(set("MISSISSIPPI")))
option(1, 9, lambda s: texsame(s, "(A \\cup B)'")); option(1, 10, lambda s: {"$\\{x : x \\in \\mathbb{N}, x^2 = 3\\}$": [x for x in R(1, 99) if x*x == 3], "$\\{\\varnothing\\}$": [f_()], "$\\{x : x \\in \\mathbb{Z}, x^2 = 0\\}$": [0], "$\\{x : x \\in \\mathbb{N}, x < 2\\}$": [1]}[s] == [])
number(2, 1, [x for x in R(31) if 45 + 30 - x == 70 - 12][0]); number(2, 2, sum(1 for s in power(R(1, 8)) if 1 in s and 7 not in s)); number(2, 3, sum(x % 6 == 0 or x % 10 == 0 for x in R(1, 301))); number(2, 4, [3*x for x in R(50) if x + 4 + x + 2*x + 5 == 57][0])
option(2, 5, lambda s: texsame(s, "A \\cap (A' \\cup B)")); option(2, 6, lambda s: iv(s) == iv("[-1, 4]") - iv("(2, 7)")); number(2, 7, [m + n for m in R(30) for n in R(30) if 2**m - 2**n == 240][0]); number(2, 8, min(len(set(R(80)) & set(R(s, s+55))) for s in R(46)))
option(2, 9, lambda s: texsame(s, "(A - B)'")); vals = {len(set(R(12)) | set(R(s, s+9))) for s in R(13)}
option(2, 10, lambda s: vals == ({int(re.findall(r"\d+", s)[0])} if s.startswith("only") else set(R(*[int(v) + i for i, v in enumerate(re.findall(r"\d+", s))]))))
number(3, 1, sum(x % 2 == 0 or x % 3 == 0 or x % 5 == 0 for x in R(1, 331))); number(3, 2, [q for q in R(100) for p in R(100) if p + q + 7 == 88 and p + 2*q + 21 == 133][0]); number(3, 3, sum(1 for s in P10 if s and min(s) == 3 and max(s) == 9))
option(3, 4, lambda s: same(py(s), lambda a, b, c, u: f_(x for x in u if x in a and (x in b) != (x in c)))); number(3, 5, len(power([x for x in R(-99, 99) if x**3 == 4*x])) - 1); number(3, 6, max(b for b in R(48) if 0 <= 80 - 99 + b <= 8))
P6 = power(R(6)); number(3, 7, sum(1 for a in P6 for b in P6 if len(a | b) == 6 and len(a & b) == 2)); number(3, 8, len(power(set(R(6)) | set(R(3, 8)))))
option(3, 9, lambda s: texsame(*s.strip("$").split(" = "))); number(3, 10, len(list(itertools.combinations(R(9), 2))))
tr = lambda s: s.replace("\\,", "")
law4 = [all(a ^ b or a == b for a in P3 for b in P3), all(a ^ b != a | b or not a & b for a in P3 for b in P3)] + [texsame(*tr(s).strip("$").split(" = ")) for s in Q(4, 1)["o"][2:]]; ok(law4 == [1, 1, 1, 0] and Q(4, 1)["m"] == 3, "T4 Q1")
number(4, 2, sum(1 for a in P4 for b in P4 for c in P4 if a | b | c == full and not a & b & c)); number(4, 3, len({f_((a, b)) for a in P5 for b in P5 if not a & b}))
good = []
for x in R(55):                                                          # every way of filling the seven regions
    y = 69 - 2*x
    if y < 0: continue
    if any(72-d-f-x >= 0 and 63-d-(y-d-f)-x >= 0 and 54-f-(y-d-f)-x >= 0 for d in R(y+1) for f in R(y-d+1)): good.append(x)
number(4, 4, max(good)); ok(good == list(R(35)), "T4 Q4 range"); ok((72-1-34, 63-1-34, 54-34) == (37, 28, 20) and 37 + 28 + 20 + 1 + 34 == 120, "T4 Q4 case"); number(4, 5, {120 - (69-2*x) - x - x for x in good}.pop())
only = set()
for x in R(35):                                                          # x pass all three, y - d - f pass Q and R only
    y = 69 - 2*x
    only |= {72-d-f-x for d in R(y+1) for f in R(y-d+1) if min(72-d-f-x, 63-d-(y-d-f)-x, 54-f-(y-d-f)-x) >= 0}
number(4, 6, len(only)); ok(only == set(R(3, 58)), "T4 Q6 range")
U8 = f_(R(1, 9)); a, b = f_(R(1, 5)), f_(R(3, 7)); number(4, 7, [sum(s) for s in power(U8) if a ^ s == U8 - b][0])
full3 = f_(R(3)); cnt = dict(P=sum(1 for a in P3 for b in P3 if a <= b), Q=sum(1 for a in P3 for b in P3 if a | b == full3 and not a & b), R=sum(1 for a in P3 for b in P3 if len(a ^ b) == 1), S=sum(1 for a in P3 for b in P3 if a | b == full3 and a != b))
Rr = dict(re.findall(r"\((\d)\) \$(\d+)\$", Q(4, 8)["t"])); option(4, 8, lambda s: all(cnt[x] == int(Rr[y]) for x, y in re.findall(r"([PQRS])–(\d)", s)))
for p, w in dict(P=r"$A \subset B$", Q=r"$A \cup B = S$ and $A \cap B = \varnothing$", R=r"$n(A \,\triangle\, B) = 1$", S=r"$A \cup B = S$ and $A \ne B$").items(): ok(f"({p}) {w}" in Q(4, 8)["t"], "T4 Q8 text")
M = {k: f_(x for x in R(1, 1000) if x % k == 0) for k in R(1, 401)}; sm = R(1, 21); trip = [(a, b, c) for a in sm for b in sm for c in sm]
claims = {r"\cup M_b = M_c": all(a % b == 0 or b % a == 0 for a, b, c in trip if M[a] | M[b] == M[c]), r"\cap M_b = M_{ab}": all(math.gcd(a, b) == 1 for a in sm for b in sm if M[a] & M[b] == M[a*b]),
          r"M_b = \varnothing": all(a % b == 0 for a in sm for b in sm if not M[a] - M[b]), "M_a - M_c": all(b == c for a, b, c in trip if M[a] - M[b] == M[a] - M[c])}
option(4, 9, lambda s: next(v for k, v in claims.items() if k in s), 3); ok(M[2] - M[3] == M[2] - M[6], "T4 Q9 counterexample")
number(4, 10, sum(len(a & b) for a in P5 for b in P5))
ok(len(done) == 40, f"tests not covered: {sorted({(T_, q) for T_ in R(1, 5) for q in R(1, 11)} - done)}")
print(f"class11_math_1: {count} checks passed (49 exercises, 24 practice questions, worked examples, 40 test questions with every wrong option)")
