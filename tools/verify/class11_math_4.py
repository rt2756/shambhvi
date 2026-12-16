"""Recompute the answers in class 11 Maths Ch 4, Complex Numbers and Quadratic Equations (notes and tests).

    python3 tools/verify/class11_math_4.py        (plain Python)

Answers are READ from the published files ("- (i) ..." lines, "**Answer:**" lines, numbered example lines): cx() turns a formula such as
"-\\frac{19}{5} - \\frac{21}{10} i" into a complex number, which is compared with the value worked out here from the question.
Proofs are tried on many random numbers. Loci, ranges of a parameter and greatest/least values are tried on dense samples.
Every wrong option of a test question is tried in the same way and must fail.
"""
import cmath, json, math, os, random, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/4.complex-numbers-and-quadratic-equations.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/4.complex-numbers-and-quadratic-equations.json"), encoding="utf-8"))["tests"]
count = 0; i = 1j; R = range; pi = math.pi; sq = cmath.sqrt; s2, s3, s5 = map(math.sqrt, (2, 3, 5)); rnd = random.Random(4)


def ok(c, what):
    global count
    count += 1
    if not c: raise AssertionError(what)
def eq(a, b, e=1e-9): return abs(a - b) < e * max(1, abs(b))


# ---------------------------------------------------------------- reading
def section(head, n=0):
    k = [m.start() for m in re.finditer(re.escape(head), NOTES)][n]; m = re.search(r"^#{2,3} ", NOTES[k + len(head):], re.M); return NOTES[k:k + len(head) + m.start()]
def answers(text): return {int(m.group(1)): m.group(2) for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def sol(a): return a.split("[!ANSWER]")[1]
def parts(a): return {m.group(1): m.group(2) for m in re.finditer(r"^(?:> )?- \(([ivx]+)\) (.*)$", a, re.M)}
def final(a): return re.search(r"\*\*Answer:\*\* (.*)", a).group(1)
def maths(t): return re.findall(r"\$([^$]+)\$", t)
def cx(t, **v):
    """The value of a LaTeX expression in numbers, i, \\pi and the letters given."""
    t = t.strip().strip("$").strip(".").strip()
    for a, b in ((r"\left", ""), (r"\right", ""), (r"\,", " "), (r"\ ", " "), (r"\pi", " π "), (r"\sqrt", " S "), (r"\frac", " F "), (r"\times", "*"), (r"\cdot", "*"), (r"\alpha", " A "), (r"\beta", " B "), (r"\cos", " C "), (r"\sin", " N "), ("[", "("), ("]", ")"), ("^", "**")): t = t.replace(a, b)
    while re.search(r"F\s*\{", t) or re.search(r"S\s*\{", t):
        t, n = re.subn(r"F\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"((\1)/(\2))", t); t, k = re.subn(r"S\s*\{([^{}]*)\}", r"(S_(\1))", t)
        if not n + k: raise ValueError(t)
    t = re.sub(r"\|([^|]+)\|", r" M (\1)", t).replace("{", "(").replace("}", ")")
    if re.search(r"[^\w\s.+*/()-]", t): raise ValueError(t)
    tok = re.findall(r"S_|\*\*|\d+\.?\d*|[A-Za-zπ]|[-+*/()]", t); out = []
    for k, w in enumerate(tok):
        if k and (re.match(r"[\dA-Za-zπ(]", w)) and (re.match(r"[\dA-Za-zπ)]", tok[k-1]) and tok[k-1] not in ("S_", "M", "C", "N")): out.append("*")
        out.append({"i": "1j", "π": repr(pi), "M": "abs", "C": "cos", "N": "sin"}.get(w, w))
    return complex(eval("".join(out), {"S_": sq, "cos": cmath.cos, "sin": cmath.sin, **v}))
def same(t, v, what):
    """The last formula piece of t (after its last '=') has the value v."""
    g = maths(t)[-1].split("=")[-1]; ok(eq(cx(g), v), f"{what}: {g} is {cx(g)}, should be {v}")
def chain(t, what, **v):
    """Every '=' chain inside one formula must agree, when it is made of numbers only."""
    for g in (h for g in maths(t.replace("$$", "$")) for h in g.split(r"\qquad")):
        p = g.split("=")
        if len(p) < 2: continue
        q = []
        for x in p:
            try: q.append(cx(x, **v))
            except Exception: pass      # a piece with letters
        for x in q[1:]: ok(eq(x, q[0]), f"{what}: {g}")
def quad(a, b, c): d = sq(b*b - 4*a*c); return ((-b + d)/(2*a), (-b - d)/(2*a))
def sameset(a, b): return len(a) == len(b) and all(any(eq(x, y) for y in b) for x in a) and all(any(eq(x, y) for y in a) for x in b)
def Z(): return complex(rnd.uniform(-4, 4), rnd.uniform(-4, 4))
def U(): return cmath.rect(1, rnd.uniform(-pi, pi))

# every chain of equalities in numbers, anywhere in the notes (and in the tests' explanations)
for line in NOTES.split("\n"):
    if "If it were true" not in line and "Top traps" not in line: chain(line, "notes")
for k, t in enumerate(TESTS):
    for j, q in enumerate(t["q"]): chain(q["e"], f"T{k+1} Q{j+1} explanation")

# ---------------------------------------------------------------- exercises
A, B = answers(section("### A. Calculating")), answers(section("### B. Mixed")); ok(len(A) == 14 and len(B) == 14, "28 exercises")
for k, v in {1: 5*i*(-3/5*i), 2: i**9 + i**19, 3: i**-39, 4: 3*(7+7*i) + i*(7+7*i), 5: (1-i) - (-1+6*i), 6: (1/5+2/5*i) - (4+5/2*i), 7: (1/3+7/3*i) + (4+i/3) - (-4/3+i), 8: (1-i)**4, 9: (1/3+3*i)**3, 10: (-2-i/3)**3,
             11: 1/(4-3*i), 12: 1/(s5+3*i), 13: 1/-i, 14: (3+i*s5)*(3-i*s5)/((s3+i*s2)-(s3-i*s2))}.items():
    q = A[k].split("> [!ANSWER]")[0]; ok(eq(cx(final(A[k])), v), f"A{k}: {final(A[k])} should be {v}"); g = cx(maths(q)[0]); ok(eq(1/g if 11 <= k <= 13 else g, v), f"A{k} question")
for k, v in {1: (i**18 + (1/i)**25)**3, 3: (1/(1-4*i) - 2/(1+i))*(3-4*i)/(5+i), 5: abs((2-i+1+i+1)/(2-i-1-i+1)), 9: abs((1+i)/(1-i) - (1-i)/(1+i)), 12: sum(eq(s2**x, 2.0**x, 1e-12) for x in R(-40, 41) if x), 14: next(m for m in R(1, 50) if eq(((1+i)/(1-i))**m, 1))}.items(): ok(eq(cx(final(B[k])), v), f"B{k}: {final(B[k])} should be {v}")
ok(eq(cx(maths(B[1])[0]), 2-2*i) and eq(cx(maths(B[3])[0]), (307+599*i)/442), "B1, B3 questions")
p = parts(sol(B[7])); same(p["i"], ((2-i)*(-2+i)/(2+i)).real, "B7 i"); same(p["ii"], (1/((2-i)*(2+i))).imag, "B7 ii")
x, y = (cx(g.split("=")[1]).real for g in maths(final(B[8]))); ok(eq((x - i*y)*(3+5*i), (-6-24*i).conjugate()), "B8")
for _ in R(200):
    a, b, c, d = Z(), Z(), Z(), Z(); x, y = a.real, a.imag; u = b.real
    ok(eq((a*b).real, a.real*b.real - a.imag*b.imag), "B2"); w = sq(a/b); ok(eq(abs(w)**4, abs(a)**2/abs(b)**2), "B4"); ok(eq(abs((x+i)**2/(2*x*x+1))**2, (x*x+1)**2/(2*x*x+1)**2), "B6")
    w = (x+i*y)**3; ok(eq(w.real/x + w.imag/y, 4*(x*x-y*y), 1e-6), "B10"); t = U(); ok(eq(abs((t-a)/(1-a.conjugate()*t)), 1, 1e-7), "B11"); ok(eq(abs(a*b*c*d), abs(a)*abs(b)*abs(c)*abs(d)), "B13")
ok(cx(final(B[11])) == 1, "B11 answer")

# ---------------------------------------------------------------- board sections
c = answers(section("### Check yourself", 0)); p = parts(sol(c[1]))
for k, z in zip(("i", "ii", "iii"), (4-3*i, -7*i, s2)): g = [cx(m.split("=")[1]) for m in maths(p[k])[:2]]; ok(eq(g[0], complex(z).real) and eq(g[1], complex(z).imag), f"4.1 Q1 {k}")
x, y = (cx(g.split("=")[1]).real for g in maths(final(c[2]))); ok(x + y == 5 and x - 2*y == -4, "4.1 Q2")
ok("$x = \\frac{3}{4}$" in NOTES and "= \\frac{33}{4}$" in NOTES and eq(4*.75, 3) and eq(3*.75 - 33/4, -6), "Example 1")
def lines(n): k = NOTES.index(f"**Example {n}.**"); return NOTES[k:NOTES.index("\n\n", NOTES.index("\n\n", k) + 2)]
p = parts(lines(2)); same(p["i"], (2+3*i) + (-6+5*i), "Ex 2"); same(p["ii"], (6+3*i) - (2-i), "Ex 2"); same(p["iii"], (3+5*i)*(2+6*i), "Ex 2")
same(lines(3), (5-3*i)**3, "Ex 3"); p = parts(lines(4)); ok(maths(p["i"])[-1].endswith("= -i") and eq(i**35, -i), "Ex 4 i"); ok("i^{-35} = i$" in p["ii"] and eq(i**-35, i), "Ex 4 ii"); same(p["iii"], -i*2*i*(-i/8)**3, "Ex 4 iii")
same(lines(5), (-s3+i*s2)*(2*s3-i), "Ex 5"); same(lines(6), (5+i*s2)/(1-i*s2), "Ex 6"); same(lines(7), 1/(2-3*i), "Ex 7"); same(lines(8), ((3-2*i)*(2+3*i)/((1+2*i)*(2-i))).conjugate(), "Ex 8")
c = answers(section("### Check yourself", 1)); p = parts(sol(c[1])); same(p["i"], i**2026, "4.3"); same(p["ii"], i**-97, "4.3"); same(p["iii"], sum((1, i, -1, -i)[k % 4] for k in R(1, 1001)), "4.3"); same(final(c[2]), (1+i)**6 + (1-i)**3, "4.3 Q2")
c = answers(section("### Check yourself", 2)); w = (1+i)**2/(2-i); same(final(c[1]), w.real + w.imag, "4.4 Q1"); same(final(c[2]), ((2-i)/(1-2*i)**2).conjugate(), "4.4 Q2"); same(final(c[3]), abs((1+i)*(2+i)/(3+i)), "4.4 Q3")
c = answers(section("### Check yourself", 3)); Qd = lambda z: {(1, 1): "First", (0, 1): "Second", (0, 0): "Third", (1, 0): "Fourth"}[(int(z.real > 0), int(z.imag > 0))]; p = parts(sol(c[1]))
for k, z in (("i", 2-3*i), ("ii", (-1-i).conjugate()), ("iii", 1/(1-i))): ok(p[k].startswith(Qd(z)), f"4.5 Q1 {k}")
g = [cx(m) for m in maths(final(c[2]))]; ok(g == [5, 5, 3+4*i] and eq(i*(4-3*i), g[2]), "4.5 Q2")
def pm(t): return [cx(t.replace(r"\pm", s)) for s in "+-"]
p = parts(sol(answers(section("### Check yourself", 4))[1]))
for k, q in (("i", (1, 0, 9)), ("ii", (1, -4, 13)), ("iii", (3, 2, 1))): ok(sameset(pm(maths(p[k])[-1].split("=")[-1]), quad(*q)), f"4.6 {k}")
ok(sameset(pm(r"\frac{-1 \pm i\sqrt{3}}{2}"), quad(1, 1, 1)) and r"$x = \frac{-1 \pm i\sqrt{3}}{2}$" in NOTES, "Ex 10"); ok(sameset(pm(re.search(r"\\frac\{6 \\pm 2i\}\{4\} = (.*?)\$", NOTES).group(1)), quad(2, -6, 5)), "Ex 11")
for k in (-3, 1, 5): ok(sameset(quad(1, -2, k), {-3: (3, -1), 1: (1, 1), 5: (1+2*i, 1-2*i)}[k]) , "Try this, 4.6")

# ---------------------------------------------------------------- JEE teaching
for row in re.findall(r"^\| (?:first|second|third|fourth) \|.*\| \$(.*?)\$: \$(.*?)\$ \|$", NOTES, re.M): ok(eq(cmath.phase(cx(row[0])), cx(row[1]).real), f"argument table {row}")
ok(eq((s3+i)**6, -64) and r"= 64(\cos\pi + i\sin\pi) = -64$" in NOTES, "J2 example"); ok(eq((2+i)**2, 3+4*i) and r"\pm(2 + i)" in NOTES, "J4 example"); om = cmath.rect(1, 2*pi/3)
for _ in R(300):
    a, b, c, z = Z(), Z(), Z(), Z(); th = rnd.uniform(-3, 3); n = rnd.randint(-6, 6)
    ok(abs(abs(a)-abs(b)) <= abs(a+b)+1e-9 and abs(a-b) <= abs(a)+abs(b)+1e-9 and eq(abs(a+b)**2 + abs(a-b)**2, 2*abs(a)**2 + 2*abs(b)**2) and eq(abs(a+b)**2, abs(a)**2 + abs(b)**2 + 2*(a*b.conjugate()).real, 1e-7), "J3")
    ok(eq(cmath.rect(1, th)**n, cmath.rect(1, n*th)), "De Moivre"); ok(eq(a**3 + b**3, (a+b)*(a+om*b)*(a+om**2*b), 1e-7) and eq(a*a+b*b+c*c-a*b-b*c-c*a, (a+om*b+om**2*c)*(a+om**2*b+om*c), 1e-7), "J5")
    r = quad(a, b, c); S, P = -b/a, c/a; ok(eq(r[0]+r[1], S, 1e-6) and eq(r[0]*r[1], P, 1e-6) and eq(r[0]**2+r[1]**2, S*S-2*P, 1e-6) and eq(r[0]**3+r[1]**3, S**3-3*P*S, 1e-6) and eq((r[0]-r[1])**2, (b*b-4*a*c)/a**2, 1e-5), "J8")
    w = a + (b-a)*cmath.rect(1, pi/3); ok(eq(abs(w-a), abs(b-a)) and eq(abs(w-b), abs(b-a)), "J6 equilateral"); x = sq(z); ok(eq(x.real**2, (abs(z)+z.real)/2) and eq(x.imag**2, (abs(z)-z.real)/2) and x.real*x.imag*z.imag >= 0, "J4")
for n in R(1, 13): ok(eq(1 + om**n + om**(2*n), 0 if n % 3 else 3), "J5 sums"); ok(n == 1 or abs(sum(cmath.rect(1, 2*pi*k/n) for k in R(n))) < 1e-9, "J5 n-th roots")
D = [3+4*i + cmath.rect(2*r/20, 2*pi*k/720) for r in R(21) for k in R(720)]
# location table: each row of conditions must pick exactly the quadratics whose roots are where the row says
F = lambda b, c: (lambda x: x*x + b*x + c)
for _ in R(3000):
    b, c = rnd.uniform(-8, 8), rnd.uniform(-8, 12); f = F(b, c); d = b*b - 4*c; r = sorted(z.real for z in quad(1, b, c)) if d >= 0 else None; ax = -b/2
    for k in (-1, 0, 2):
        ok((d >= 0 and ax > k and f(k) > 0) == bool(r and r[0] > k), "J9 > k"); ok((d >= 0 and ax < k and f(k) > 0) == bool(r and r[1] < k), "J9 < k"); ok((f(k) < 0) == bool(r and r[0] < k < r[1]), "J9 between")
        q = k + 3; ok((d >= 0 and k < ax < q and f(k) > 0 and f(q) > 0) == bool(r and r[0] > k and r[1] < q), "J9 both"); ok((f(k)*f(q) < 0) == bool(r and sum(k < t < q for t in r) == 1), "J9 one")

# ---------------------------------------------------------------- worked examples (JEE)
def worked(n): k = NOTES.index(f"**Worked example {n}.**"); return NOTES[k:re.search(r"\n\n(?:\*\*W|###|!\[)", NOTES[k:]).start() + k]
same(worked(1), ((1+i*s3)/2)**100, "W1"); a, b = quad(1, -8, -3); u = lambda n: a**n - b**n; ok(eq((u(10)-3*u(8))/(2*u(9)), cx(re.search(r"\{2a_9\} = (\S+)\$", worked(2)).group(1))), "W2")
def region(t, f, lo=-15, hi=15, n=6007):
    """t is a chain such as 'k < 2' or '-1 < m < 5' or 'm \\ge 4': is it the set where f is true? (one letter)"""
    t = re.sub(r"\\le(?![a-z])", "<=", re.sub(r"\\ge(?![a-z])", ">=", t)); t = re.sub(r"\\frac\{(-?\d+)\}\{(\d+)\}", r"(\1/\2)", t).replace("$", ""); v = re.search(r"[a-z]", t.replace("or", "")).group()
    xs = [lo + (hi-lo)*k/n for k in R(n+1)] + [k/2 for k in R(2*lo, 2*hi+1)] + [2/3]; return all(bool(eval(t, {v: x})) == bool(f(x)) for x in xs)
def rl(a, b, c): d = b*b - 4*a*c; return None if d < -1e-12 else sorted(((-b - s*math.sqrt(max(d, 0)))/(2*a) for s in (1, -1)))
ok(region(re.search(r"All three together: (.*)\.", worked(3)).group(1), lambda k: (r := rl(1, -2*k, k*k+k-3)) and r[1] < 3 - 1e-12), "W3")
ok(region(re.search(r"Both must hold: (.*)\.", worked(6)).group(1), lambda m: all(abs((x*x+m*x+1)/(x*x+x+1)) < 3 - 1e-12 for x in [k/10 for k in R(-40, 41)]), n=1201), "W6")
for k in R(1, 400): t = -pi/4 + 1.5*pi*k/400; z = i + s2*cmath.exp(i*t); ok(eq(cmath.phase((z-1)/(z+1)), pi/4, 1e-7), "W4 arc")
for k in R(1, 100): z = i + s2*cmath.exp(i*(-3*pi/4 + pi/2*k/100)); ok(eq(cmath.phase((z-1)/(z+1)), -3*pi/4, 1e-7), "W4 lower arc")
ok("centre $i$ and radius $\\sqrt{2}$" in worked(4), "W4 text")
for _ in R(50): a = U(); q = [a, a*om, a*om**2]; ok(abs(sum(q)) < 1e-9 and abs(sum(v*v for v in q)) < 1e-9 and eq(abs(q[0]-q[1]), s3), "W5")

# ---------------------------------------------------------------- practice (JEE)
J = answers(section("### Check yourself", 5)); ok(len(J) == 16, "16 JEE practice questions"); p = parts(sol(J[1]))
for k, z in (("i", -1-i), ("ii", (1+i*s3)**2), ("iii", (i-1)/cmath.rect(1, pi/3))): m = re.search(r"modulus is (\$[^$]+\$)", p[k].split("So the")[-1] if "So the" in p[k] else p[k].split(": the")[-1] if ": the" in p[k] else p[k]).group(1); ok(eq(cx(m), abs(z)), f"JEE1 {k} modulus {m}"); same(p[k], cmath.phase(z), f"JEE1 {k}")
g = [cx(m.split("=")[1]) for m in maths(final(J[2]))]; ok(len(g) == 4 and all(eq(z*z, z.conjugate()) for z in g) and len({(round(z.real, 6), round(z.imag, 6)) for z in g}) == 4, "JEE2")
z = cx(maths(final(J[3]))[0].split("=")[1]); ok(eq(abs(z), z+1+2*i), "JEE3"); c0, r0 = (cx(m).real for m in maths(final(J[4]))); ok(all(eq(abs(z-2), 2*abs(z-3)) for z in (c0 + cmath.rect(r0, k) for k in R(60))), "JEE4")
for _ in R(60): z = U(); ok(abs(((z-1)/(z+1)).real) < 1e-6, "JEE5")
E = [-4 + cmath.rect(3*r/30, 2*pi*k/720) for r in R(31) for k in R(720)]; g = [cx(m).real for m in maths(final(J[6]))]; ok(eq(max(abs(z+1) for z in E), g[0]) and abs(min(abs(z+1) for z in E) - g[1]) < 1e-9, "JEE6")
for _ in R(60): a, b, c = U(), U(), U(); ok(eq(abs(a+b+c), abs(1/a+1/b+1/c), 1e-7), "JEE7")
ok(final(J[7]) == "$2$" and "= 2$. Find" in J[7], "JEE7 value"); g = [cx(m.split("=")[1]) for m in maths(final(J[8]))]; ok(sameset(g, quad(1, -(3-i), 4-3*i)) and eq((1+3*i)**2, -8+6*i) and r"\pm(1 + 3i)" in J[8], "JEE8")
same(final(J[9]), (1-om+om**2)**5 + (1+om-om**2)**5, "JEE9"); x = -2-i*s3; same(final(J[10]), 2*x**4+5*x**3+7*x*x-x+41, "JEE10"); P = pm(maths(final(J[11]))[0].split("=")[1]); ok(all(eq(abs(a-b), 2) for a, b in (quad(1, -v, 8) for v in P)) and not eq(P[0], P[1]), "JEE11")
g = maths(final(J[12])); ss = lambda a: sum(t*t for t in quad(1, -(a-2), -(a+1))).real; best = min((ss(k/100), k/100) for k in R(-1000, 1001)); ok(eq(best[1], cx(g[0].split("=")[1])) and eq(best[0], cx(g[1]), 1e-6), "JEE12")
a, b = quad(2, -3, 4); m = re.fullmatch(r"\$(\d+)x\^2 \+ (\d+)x \+ (\d+) = 0\$", final(J[13])); ok(sameset(quad(*map(int, m.groups())), (a/b, b/a)), "JEE13")
m = re.fullmatch(r"\$\[(\d+), \\infty\)\$", final(J[14])); ok(region(f"m \\ge {m.group(1)}", lambda m: (r := rl(1, -2*(m-1), m+5)) and r[0] > 1e-12), "JEE14")
g = [cx(m.split("=")[1]).real for m in maths(final(J[15]))]; ok(sorted(g) == sorted(-(x*x+3)/x for x in (2, 3)), "JEE15"); a, b = (cx(m.split("=")[1]) for m in maths(final(J[16]))); ok(eq((1-i)**2 + a*(1-i) + b, 0), "JEE16")

# ---------------------------------------------------------------- tests
T = [t["q"] for t in TESTS]; done = set(); X = {"First": 1+i, "Second": -1+i, "Third": -1-i, "Fourth": 1-i}
def one(t, q, good):
    """good(option) must be true for the right options (the first m) and false for the rest."""
    z = T[t-1][q-1]; m = z.get("m", 1); done.add((t, q))
    for k, s in enumerate(z["o"]): ok(bool(good(s)) == (k < m), f"T{t} Q{q}: option {s!r}")
def val(t, q, v): done.add((t, q)); ok(eq(T[t-1][q-1]["n"], v), f"T{t} Q{q}: {T[t-1][q-1]['n']} should be {v}")
def is_(v): return lambda s: "$" in s and eq(cx(s), v)
def pick(d): return lambda s: next(v for k, v in d.items() if k in s)
def eqn(s): m = re.fullmatch(r"\$x\^2 ([+-]) (\d+)x ([+-]) (\d+) = 0\$", s).groups(); return quad(1, int(m[0]+m[1]), int(m[2]+m[3]))
one(1, 1, is_(-7)); ok(T[0][0]["o"][1] == "$-7i$", "T1 Q1"); val(1, 2, (i**50).real); one(1, 3, is_((2+3*i)*(4-i))); val(1, 4, abs(5-12*i)); one(1, 5, is_((3-4*i).conjugate())); one(1, 6, is_(sq(-4)*sq(-9))); val(1, 7, 3 + (3-1)); one(1, 8, is_(1/(1+2*i)))
one(1, 9, lambda s: Qd((-3+2*i).conjugate()) == s); one(1, 10, lambda s: sameset(pm(s), quad(1, -2, 5)))
val(2, 1, ((1+i)**8).real); one(2, 2, is_((2+i)/(1-i))); val(2, 3, abs((3+4*i)*(5-12*i)/(6-8*i))); one(2, 4, is_(sum((1, i, -1, -i)[k % 4] for k in R(1, 2028)))); z = 1+3*i; fig = {"$A$": i*z, "$B$": i*z.conjugate(), "$C$": -z, "$D$": z.conjugate()}; one(2, 5, lambda s: fig[s] == i*z)
val(2, 6, next(x/10 for x in R(-50, 51) if abs(((1+i*x/10)/(1-i)).real) < 1e-12)); z = 3-2*i; b, c = -2*z.real, abs(z)**2; ok(eq(z*z + b*z + c, 0), "T2 Q7"); val(2, 7, b + c); val(2, 8, sum(t*t for t in quad(2, -5, 1)).real)
def rng(s, f, **k): return region(s.replace("$", ""), f, **k)
one(2, 9, lambda s: rng(s, lambda k: k*k - 36 < 0)); pairs = [(Z(), Z()) for _ in R(50)]; one(2, 10, lambda s: all(eq(a, b, 1e-7) for a, b in ({"z_1 z_2": (abs(x*y), abs(x)*abs(y)), "|z_1 + z_2|": (abs(x+y), abs(x)+abs(y)), "z_1^2": (x*x, abs(x)**2), "|z_1 - z_2|": (abs(x-y), abs(x)-abs(y))}[next(k for k in ("z_1 z_2", "|z_1 + z_2|", "z_1^2", "|z_1 - z_2|") if k in s)] for x, y in pairs)))
one(3, 1, is_(cmath.phase((1+i*s3)/(-1-i)))); one(3, 2, lambda s: abs(cx(s) - ((1+i)/s2)**2026) < 1e-9); one(3, 3, lambda s: eq(cx(s.replace(r"\pm", ""))**2, 5-12*i)); val(3, 4, max(abs(5+12*i + cmath.rect(4, math.atan2(12, 5) + k/50)) for k in R(315)))
pts = {"line $y = x$": [complex(t, t) for t in R(-5, 6)], "x + y = 2": [complex(t, 2-t) for t in R(-5, 6)], "circle": [1+i + cmath.rect(s2, t) for t in R(9)], "y = -x": [complex(t, -t) for t in R(-5, 6)]}; one(3, 5, lambda s: all(eq(abs(z-2), abs(z-2*i)) for z in pick(pts)(s)))
val(3, 6, sum(t**4 for t in quad(1, -3, 1)).real); one(3, 7, lambda s: sameset(eqn(s), [2*t+1 for t in quad(1, -3, 5)])); one(3, 8, lambda s: rng(s, lambda a: (r := rl(1, a-3, a)) and r[0] < 2-1e-12 and r[1] > 2+1e-12))
sg = (-0.5, 1, 1.5); ok(all(eq(sg[0]*x*x + sg[1]*x + sg[2], 0) for x in (-1, 3)), "T3 Q9 figure"); one(3, 9, lambda s: all((v > 0) == (o == ">") for v, o in zip(sg, re.findall(r"[<>]", s)))); ok(sameset(quad(3, 6, 15), quad(1, 2, 5)), "T3 Q10"); val(3, 10, 6+15)
lot = [(2*a, i*a*t) for a, t in ((Z(), rnd.uniform(.2, 3)) for _ in R(60))]; ok(all(eq(abs(a+b), abs(a-b), 1e-7) for a, b in lot), "T4 Q1"); one(4, 1, lambda s: all(pick({"Re}(z": abs((a*b.conjugate()).real) < 1e-7, "frac": abs((a/b).real) < 1e-7, "^2 =": eq(abs(a+b)**2, abs(a)**2+abs(b)**2, 1e-7), "|z_1| = |z_2|$": eq(abs(a), abs(b))})(s) for a, b in lot))
reg = [cmath.rect(2+2*a/400, pi/4 + pi/4*b/100) for a in R(401) for b in R(101)]; lo = min(abs(z-4) for z in reg); one(4, 3, lambda s: abs(cx(s)-lo) < 1e-4); rim = [z for k, z in enumerate(reg) if k % 101 in (0, 100) or k < 101 or k >= 400*101]; far = max(abs(u-v)**2 for u in rim[::3]+[rim[-1], rim[-101]] for v in rim); ok(abs(far - (32-16*s2)) < 1e-9 and max(abs(u-v)**2 for u in reg[::97] for v in reg[::89]) <= far, "T4 Q2 greatest"); val(4, 2, round(far, 2)); w = [z*z for z in reg]; N = 400; jac = sum(4*r*r*r*(2/N) for r in (2 + 2*(k+.5)/N for k in R(N)))*pi/4
one(4, 4, pick({"|w|": eq(min(map(abs, w)), 4) and eq(max(map(abs, w)), 16), "Re} w": all(v.real <= 1e-9 for v in w), "60\\pi": abs(jac - 60*pi) < .01, "Im} w": any(v.imag < -1e-9 for v in w)})); a, b = 1, 4+i; c = b + i*(b-a); e = b + (c-b)*cmath.rect(1, -pi/3); ok(eq(abs(e-c), abs(b-c)) and eq(abs(e-b), abs(b-c)) and abs(e-a) > abs(c-a), "T4 Q5 figure"); one(4, 5, lambda s: eq(cx(s), abs(e-a)**2))
val(4, 6, sum(eq(abs(a + b*om + c*om*om)**2, 3) for a, b, c in __import__("itertools").permutations(R(1, 7), 3))); one(4, 7, lambda s: rng(s, lambda a: (r := rl(1, -2*a, a+2)) and r[1] - r[0] > 1e-6 and r[0] > 1+1e-12))
line = lambda f, zs: all(f(z) for z in zs); ok(line(lambda z: eq(abs(z-i), abs(z+i)), map(complex, R(-9, 9))) and line(lambda z: eq(abs(z+4)+abs(z-4), 8), [k/4 for k in R(-16, 17)]) and line(lambda z: abs((z*z).real) < 1e-9, [t*u for t in R(-5, 6) for u in (1+i, 1-i)]) and line(lambda z: abs(z*z.conjugate()+z+z.conjugate()) < 1e-9, [-1+cmath.rect(1, t) for t in R(9)]), "T4 Q8 sets")
one(4, 8, lambda s: re.findall(r"–(\d)", s) == ["2", "3", "4", "1"]); val(4, 9, round(max(abs(1+z)+abs(1-z+z*z) for z in (cmath.rect(1, pi*k/200000) for k in R(200001))), 7))
al = [cmath.rect(1, k*pi/360) for k in R(-359, 360) if k]; P = [-2*a.real for a in al]; tri = [abs((a-1).real*a.imag) for a in al]; top = max(tri)      # area: half of base 2|Im a| times height 1 - Re a
ok(eq(top, 3*s3/4) and eq(tri[al.index(min(al, key=lambda a: abs(a-i)))], 1), "T4 Q10 areas"); one(4, 10, pick({"2 + p": all(eq(abs(a-1)**2, 2+p) for a, p in zip(al, P)), "^3": {round(p, 9) for a, p in zip(al, P) if abs((a**3).imag) < 1e-9} == {1, -1}, "equilateral": {round(p, 9) for a, p in zip(al, P) if eq(abs(a-1), 2*abs(a.imag))} == {1}, "greatest area": all(abs(p) < 1e-9 for p, t in zip(P, tri) if eq(t, top))}))
ok(done == {(a, b) for a in R(1, 5) for b in R(1, 11)}, "all 40 test questions")
print(f"class11_math_4: {count} checks passed (28 exercises, 26 practice questions, worked examples, 40 test questions with every wrong option)")
