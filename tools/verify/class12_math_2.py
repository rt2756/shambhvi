"""Recompute the answers in class 12 Maths Ch 2, Inverse Trigonometric Functions (notes and tests).

    .venv/bin/python tools/verify/class12_math_2.py        (add --plant to prove that wrong answers are caught; --open lists the open equations)

Two independent passes. (1) Every chain "a = b = ..." in the notes, answers and test explanations is read from the page and evaluated with
random numbers for the letters. Many rules of this chapter hold only on an interval, so a step counts as right if it holds for some of the
random numbers (random reals don't fit by accident); steps that hold for all and steps that hold on a part are counted apart (PART). A step
that never holds is an equation to solve or a naming ("let a = ..."); these are counted (OPEN) and were read by hand. (2) The "**Answer:**"
lines and test keys are compared with values computed here from the data of the question, mostly by scanning the domain.
The LaTeX reader and the zero finder come from class11_math_3.py; here "^{-1}" after a function name means the inverse function.
"""
import json, math, os, random, re, sys
from fractions import Fraction as F
from math import sin, cos, tan, sqrt, pi, asin, acos, atan
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class11_math_3 as base
from class11_math_3 import ok, equal, BAD, Unknown, GREEK, cut, split, answer_line, values, uniq
ROOT = base.ROOT
NOTES = open(os.path.join(ROOT, "content/class12/math/2.inverse-trigonometric-functions.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class12/tests/2.inverse-trigonometric-functions.json"), encoding="utf-8"))["tests"]
acot = lambda x: pi/2 - atan(x)
asec = lambda x: acos(1/x)
acsc = lambda x: asin(1/x)
INV = {r"\sin": asin, r"\cos": acos, r"\tan": atan, r"\cot": acot, r"\sec": asec, r"\operatorname{cosec}": acsc}


class Reader(base.Reader):
    def arg(self):
        if self.peek() == "(": return super().arg()
        half = self.peek() == r"\frac"; v = self.power()
        while self.peek() and (self.peek() in GREEK or self.peek() in (r"\pi", r"\frac", r"\sqrt") or re.fullmatch("[A-Za-z]", self.peek()) or (half and self.peek() == "(")): v *= self.power()
        return v
    def atom(self):
        x = self.peek()
        if x in base.FUN:
            self.next(); e = 1
            if self.peek() == "^": self.next(); e = self.group()
            if e == -1: return INV[x](self.arg())
            v = base.FUN[x](self.arg()); return v**e
        if x == r"\gamma" or (x and re.fullmatch("[a-zA-Z]", x)) or x in GREEK:
            self.next()
            if self.peek() == "_": self.next(); x += "_" + str(self.group() if self.peek() == "{" else self.next())
            self.free = True
            if x not in self.rnd: self.rnd[x] = random.choice([random.uniform(.05, .95), random.uniform(-.95, -.05), random.uniform(.05, .95), random.uniform(1, 3.1), random.uniform(-3.1, -1), random.uniform(3, 7)])
            return self.rnd[x]
        return super().atom()
base.Reader = Reader
ev = base.ev


def chains(text):
    for c in base.chains(text): yield re.sub(r"\\tan^\{-1\}\((.)\)", r"\\tan^{-1} \1", c)
def run(text, where, opened, part, draws=120):
    n = 0
    for c in chains(text):
        s = cut(c); parts, rel = s[::2], s[1::2]; good, miss, letters = {}, {}, False
        for r in range(draws):
            rnd = {}; vals = []
            for i, p in enumerate(parts):
                try: vals.append((i, *ev(p, rnd)))
                except BAD: pass
            for (i, v, a), (j, w, b) in zip(vals, vals[1:]):
                if isinstance(v, complex) or isinstance(w, complex): continue
                letters |= a or b; good.setdefault((i, j), 0); miss.setdefault((i, j), 0)
                if equal(v, w, 6e-3 if r"\approx" in rel[i:j] else 1e-7): good[i, j] += 1
                else: miss[i, j] += 1
            if not letters and r > 1: break
        if not good: continue
        if any(g == 0 for g in good.values()): opened.append((where, ("" if letters else "NUMBERS ") + c))
        else:
            n += len(good); ok(True, "")
            if any(miss.values()): part.append((where, c))
    return n


HEAD = re.compile(r"^(#{2,3} .*|\*\*(?:Worked example|Example) \d+.*?\*\*|\*\*\d+\.\*\*)", re.M)
def pieces():
    at = [x.start() for x in HEAD.finditer(NOTES)] + [len(NOTES)]; sec = ""; out = []
    for a, b in zip(at, at[1:]):
        t = NOTES[a:b]; h = HEAD.match(t).group(1)
        if h.startswith("#"): sec = h.lstrip("# "); out.append((sec, t))
        else: out.append((f"{sec} {h}", t))
    return out
OPEN = 416           # namings and equations to solve; read by hand
def page():
    opened, part, n = [], [], 0
    for where, t in pieces(): n += run(t, where, opened, part)
    for L in range(4):
        for i, q in enumerate(TESTS[L]["q"]): n += run(q["e"], f"T{L+1} Q{i+1}", opened, part)
    return opened, part, n




# ---------------------------------------------------------------- the Answer lines
def section(head, n=0):
    i = [x.start() for x in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; e = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + e.start()]
def blocks(): return {h: split(section("### Check yourself", n)) for n, h in enumerate(["2.2", "2.3", "2.4", "2.5", "2.6", "J"])} | {k: split(section(f"### {k}. ")) for k in "ABC"}
class Rule:
    """An answer with letters: f(letters) must equal the printed expression for 60 random choices on the interval of the question."""
    def __init__(self, f, **box): self.f, self.box = f, box
    def check(self, line, what):
        s = re.search(r"\$([^$]+)\$", line)[1].split("=")[-1]
        for _ in range(60):
            e = {k: random.uniform(*b) for k, b in self.box.items()}; ok(equal(ev(s, {("\\" + k if len(k) > 1 and "_" not in k else k): v for k, v in e.items()})[0], self.f(**e)), f"{what}: {line} at {e}")
def compare(line, want, what):
    if isinstance(want, str): ok(line.strip() == want, f"{what}: {line}"); return
    if isinstance(want, Rule): want.check(line, what); return
    got = values(re.sub(r"^(\$\\left\[.*)\\right\)\$$", r"\1\\right]$", line)); ok(len(got) == len(want), f"{what}: {len(got)} answers printed, {len(want)} recomputed: {line}")
    for g, w in zip(got, want): ok(equal(g, w, 1e-6), f"{what}: page {g}, recomputed {w}")
def where(f, a, b, n=40000):
    """First and last x of [a, b] at which f(x) is defined (for a condition: true)."""
    good = []
    for i in range(n + 1):
        x = a + (b - a)*i/n
        try: v = f(x)
        except (ValueError, ZeroDivisionError): continue
        if v is not False: good.append(x)
    return [round(good[0], 3), round(good[-1], 3)]
def zeros(f, a, b, n=20011):
    def g(x):
        try: return f(x)
        except ValueError: raise ZeroDivisionError
    return base.zeros(g, a, b, n)
def letter(options, v):
    """The option (A)..(D) that has the value v; exactly one may fit."""
    fit = [k for k, x in zip("ABCD", options) if equal(x, v)]; ok(len(fit) == 1, f"options {options}, value {v}"); return f"({fit[0]})"
def wants():
    W = {}; al = atan(4/3); r2, r3, r5 = sqrt(2), sqrt(3), sqrt(5)
    order = sorted([(asin(-1/2), r"$\sin^{-1}\left(-\frac{1}{2}\right)$"), (acos(-1/2), r"$\cos^{-1}\left(-\frac{1}{2}\right)$"), (atan(-1), r"$\tan^{-1}(-1)$"), (acot(-1), r"$\cot^{-1}(-1)$")])
    ok(pi/3 > 1 and pi/4 < 1, "2.2 Q2")
    W["2.2"] = {1: [asin(-r3/2), acos(-r3/2), atan(1/r3), acsc(-1)], 2: r"$\sin^{-1}\frac{\pi}{3}$ and $\sec^{-1}\frac{1}{2}$ do not exist.", 3: [*where(lambda x: acos(2*x - 1), -3, 3), *where(lambda x: asin(sqrt(x - 1)), -3, 3)], 4: [atan(-1/r3) + acot(1/r3) + atan(sin(-pi/2))], 5: ", ".join(t for _, t in order), 6: [min(n for n in range(1, 99) if atan(n/pi) > pi/4)]}
    W["2.3"] = {1: [asin(sin(7*pi/6)), acos(cos(14*pi/3)), atan(tan(2*pi/3)), acos(cos(3*pi/2))], 2: [atan(tan(5*pi/6)) + acos(cos(13*pi/6))], 3: [asin(cos(33*pi/5))], 4: [cos(acos(-r3/2) + pi/6)]}
    c = where(lambda x: acos(x) > asin(x), -1.5, 1.5); ok(c[0] == -1 and abs(c[1] - 1/r2) < 1e-3, "2.4 Q4")
    W["2.4"] = {1: zeros(lambda x: cos(asin(2/5) + acos(x)), -1, 1), 2: zeros(lambda x: 3*atan(x) + acot(x) - pi, -9, 9), 3: [pi - 4*pi/5], 4: r"$-1 \le x < \frac{1}{\sqrt{2}}$", 5: [2*asec(2) + asin(1/2)]}; t = random.uniform(2, 5); y = tan(4*pi/5 - atan(t)); ok(equal(acot(t) + acot(y), pi/5), "2.4 Q3")
    z = zeros(lambda x: cos(atan(x)) - sin(acot(3/4)), -9, 9); ok(len(z) == 2 and equal(z[0], -3/4) and equal(z[1], 3/4), "2.5 Q3")
    W["2.5"] = {1: [sin(2*atan(.75)), 1/tan(acos(7/25)), tan(acos(2/r5)/2)], 2: [sin(2*atan(1/3)) + cos(atan(2*r2))], 3: r"$\pm\frac{3}{4}$", 5: Rule(lambda x: atan((sqrt(1 + x*x) + sqrt(1 - x*x))/(sqrt(1 + x*x) - sqrt(1 - x*x))), x=(-1, -.01))}
    def ap(a, d, n): return tan(sum(atan(d/(1 + (a + k*d)*(a + k*d + d))) for k in range(n - 1)))
    for a, d, n in ((.4, 1.3, 5), (2, .1, 9)): ok(equal(ap(a, d, n), (n - 1)*d/(1 + a*(a + (n - 1)*d))), "2.6 Q6")
    W["2.6"] = {3: [1/tan(pi/4 - 2*acot(3))], 5: [atan(4) + atan(5/3)], 6: r"$\frac{a_n - a_1}{1 + a_1a_n}$"}
    f = lambda x: atan(sqrt(x*(x + 1))) + asin(sqrt(x*x + x + 1)); ok(equal(f(0), pi/2) and equal(f(-1), pi/2) and where(lambda x: atan(sqrt(x*x + x)) + (asin(sqrt(x*x + x + 1)) if x*x + x + 1 <= 1 else asin(2)), -2, 2) == [-1, 0], "J3")
    s8 = asin(12/13) + asin(4/5); g13 = [atan(x)**2 + acot(x)**2 for i in range(-4000, 4001) for x in [i/500*abs(i)**3/1e3 + 1]]
    ok(max(g13) < 5*pi*pi/4 < max(g13) + .01, "J13 end not reached"); g5 = [2*atan(x) + asin(2*x/(1 + x*x)) for x in (i/50 for i in range(-9999, 10000))]
    ok([x for x in [i/1000 for i in range(-5000, 5001) if i] if abs((x*x + 1)/(2*x)) <= 1 + 1e-15] == [-1, 1], "J14")
    W["J"] = {1: [asin(sin(5)) + acos(cos(5)) + atan(tan(5))], 2: Rule(lambda x, alpha: acos(3/5*cos(x) + 4/5*sin(x)), x=(al - pi, al), alpha=(al, al)), 3: [0, -1], 4: [3*(-1)*(-2)], 5: [min(g5), max(g5)], 6: [len(zeros(lambda x: sqrt(1 + cos(2*x)) - r2*acos(cos(x)), pi/2, pi))],
              7: Rule(lambda a: tan(2*atan(a)), a=(.001, r2 - 1)), 8: r"$\pi - \sin^{-1}\frac{56}{65}$", 9: zeros(lambda x: acos(x) - asin(x) - acos(6*x/5), -5/6, 5/6), 10: [tan(sum(atan(1/(1 + k + k*k)) for k in range(1, 11)))], 11: [atan(1/2)], 13: [min(g13), 5*pi*pi/4], 14: r"$\{-1, 1\}$", 15: "(i) false (ii) true (iii) false"}
    ok(equal(s8, pi - asin(56/65)), "J8"); N = 10**6; ok(abs(sum(atan(3/(9*k*k + 3*k - 1)) for k in range(1, 200001)) - atan(1/2)) < 1e-5, "J11"); ok(not equal(acos(.4)**2, 1/cos(.4)**2) and equal(asin(cos(asin(.5))), pi/3) and not equal(atan(.4), asin(.4)/acos(.4)), "J15")
    W["A"] = {k: [v] for k, v in enumerate([asin(-1/2), acos(r3/2), acsc(2), atan(-r3), acos(-1/2), atan(-1), asec(2/r3), acot(r3), acos(-1/r2), acsc(-r2), atan(1) + acos(-1/2) + asin(-1/2), acos(1/2) + 2*asin(1/2)], 1)} | {13: "(B)", 14: letter([pi, -pi/3, pi/3, 2*pi/3], atan(r3) - asec(-2))}
    W["B"] = {3: Rule(lambda x: atan((sqrt(1 + x*x) - 1)/x), x=(-9, 9)), 4: Rule(lambda x: atan(sqrt((1 - cos(x))/(1 + cos(x)))), x=(.01, 3.1)), 5: Rule(lambda x: atan((cos(x) - sin(x))/(cos(x) + sin(x))), x=(-pi/4 + .01, 3*pi/4 - .01)), 6: Rule(lambda x, a: atan(x/sqrt(a*a - x*x)), x=(-1, 1), a=(1.01, 5)), 7: Rule(lambda x, a: atan((3*a*a*x - x**3)/(a**3 - 3*a*x*x)), x=(-1, 1), a=(1.74, 5)),
              8: [atan(2*cos(2*asin(1/2)))], 9: Rule(lambda x, y: tan((asin(2*x/(1 + x*x)) + acos((1 - y*y)/(1 + y*y)))/2), x=(-.99, .99), y=(.01, 1)), 10: [asin(sin(2*pi/3))], 11: [atan(tan(3*pi/4))], 12: [tan(asin(3/5) + acot(3/2))], 13: letter([7*pi/6, 5*pi/6, pi/3, pi/6], acos(cos(7*pi/6))), 14: letter([1/2, 1/3, 1/4, 1], sin(pi/3 - asin(-1/2))), 15: letter([pi, -pi/2, 0, 2*r3], atan(r3) - acot(-r3))}
    z = [x for x in zeros(lambda x: 2*atan(cos(x)) - atan(2/sin(x)), .01, 6.29) if abs(sin(x)) > 1e-6]; ok(len(z) == 2 and abs(z[0] - pi/4) < 1e-6 and abs(z[1] - 5*pi/4) < 1e-6, f"C11 {z}")
    z = zeros(lambda x: asin(1 - x) - 2*asin(x) - pi/2, 0, 1); ok(equal(asin(1) - 0, pi/2) and not equal(asin(1/2) - 2*asin(1/2), pi/2) and all(abs(x) < 1e-6 for x in z), "C14")
    W["C"] = {1: [acos(cos(13*pi/6))], 2: [atan(tan(7*pi/6))], 11: r"$x = n\pi + \frac{\pi}{4}$", 12: zeros(lambda x: atan((1 - x)/(1 + x)) - atan(x)/2, .001, 20), 13: letter([.6/.8, 1/.8, 1/sqrt(1.36), .6/sqrt(1.36)], sin(atan(.6))), 14: "(C)"}
    return W
def answers():
    B, W = blocks(), wants()
    for h in B:
        have = {q for q in B[h] if "**Answer:**" in B[h][q]}; ok(have == set(W[h]), f"{h}: Answer lines {have ^ set(W[h])}")
        for q in W[h]: compare(answer_line(B[h][q]), W[h][q], f"{h} Q{q}")


def facts():
    """The rules with cases, the 'show that' questions, the worked examples and the graphs in words."""
    say = lambda s: ok(s in NOTES, f"missing on the page: {s}"); r2, r3 = sqrt(2), sqrt(3); U = random.uniform
    for _ in range(4000):
        x, y = U(-1, 1), U(-1, 1); A, B = asin(x), asin(y); s = x*sqrt(1 - y*y) + y*sqrt(1 - x*x); c = x*y - sqrt(1 - x*x)*sqrt(1 - y*y)
        ok(equal(A + B, asin(s) if x*y <= 0 or x*x + y*y <= 1 else pi - asin(s) if x > 0 else -pi - asin(s)) and equal(acos(x) + acos(y), acos(c) if x + y >= 0 else 2*pi - acos(c)), "J2 cases")
        ok(equal(asin(3*x - 4*x**3), 3*A if abs(x) <= .5 else pi - 3*A if x > 0 else -pi - 3*A) and equal(acos(4*x**3 - 3*x), 3*acos(x) if x >= .5 else 2*pi - 3*acos(x) if x >= -.5 else 3*acos(x) - 2*pi), "J3 triple")
        ok(equal(asin(-x), -A) and equal(acos(-x), pi - acos(x)) and equal(A + acos(x), pi/2), "2.4 signs")
        x, y = U(-9, 9), U(-9, 9); T = atan(x); q = atan((x + y)/(1 - x*y)); ok(equal(T + atan(y), q if x*y < 1 else q + pi if x > 0 else q - pi), "2.6 cases")
        ok(equal(asin(2*x/(1 + x*x)), 2*T if abs(x) <= 1 else pi - 2*T if x > 0 else -pi - 2*T) and equal(acos((1 - x*x)/(1 + x*x)), abs(2*T)) and equal(atan(2*x/(1 - x*x)), 2*T if abs(x) < 1 else 2*T - pi if x > 1 else 2*T + pi), "J3 double")
        n = round(x/pi); m = round(x/2/pi); ok(equal(asin(sin(x)), (-1)**n*(x - n*pi)) and equal(acos(cos(x)), abs(x - 2*m*pi)) and equal(atan(tan(x)), x - n*pi), "J1")
        ok(equal(acot(-x), pi - acot(x)) and (abs(x) < 1 or equal(asec(x), acos(1/x))) and equal(acot(x), atan(1/x) + (pi if x < 0 else 0)), "2.4 cot")
    for h in (r"\sin^{-1}(3x - 4x^3)$ | $3\sin^{-1} x$ for $\lvert x\rvert \le \frac{1}{2}$ | $\pi - 3\sin^{-1} x$ for $\frac{1}{2} < x \le 1$, $\;-\pi - 3\sin^{-1} x$ for $-1 \le x < -\frac{1}{2}$", r"$3\cos^{-1} x$ for $\frac{1}{2} \le x \le 1$ | $2\pi - 3\cos^{-1} x$ for $-\frac{1}{2} \le x < \frac{1}{2}$, $\;3\cos^{-1} x - 2\pi$ for $-1 \le x < -\frac{1}{2}$", r"$2\tan^{-1} x$ for $\lvert x\rvert < 1$ | $2\tan^{-1} x - \pi$ for $x > 1$, $\;2\tan^{-1} x + \pi$ for $x < -1$", r"$2\tan^{-1} x$ for $x \ge 0$ | $-2\tan^{-1} x$ for $x < 0$"): say(h)
    pairs = [(tan(asin(3/4)/2), (4 - sqrt(7))/3), (atan(1/4) + atan(2/9), asin(1/sqrt(5))), (2*atan(-3), -pi/2 + atan(-4/3)), (cos(2*atan(1/7)), sin(4*atan(1/3))), (4*atan(1/5) - atan(1/239), pi/4), (asin(4/5) + acos(15/17), atan(84/13)), (atan(1) + atan(2) + atan(3), pi), (2*asin(3/5), atan(24/7)), (asin(8/17) + asin(3/5), atan(77/36)), (acos(4/5) + acos(12/13), acos(33/65)), (acos(12/13) + asin(3/5), asin(56/65)),
             (atan(63/16), asin(5/13) + acos(3/5)), (asin(4/5) + asin(15/17), pi - asin(77/85)), (asin(sin(3*pi/5)), 2*pi/5), (acos(cos(5*pi/4)), 3*pi/4), (atan(tan(5*pi/4)), pi/4), (sin(acot(cos(atan(1)))), sqrt(2/3)), (asin(sin(10)), 3*pi - 10), (acos(cos(10)), 4*pi - 10), (atan(tan(10)), 10 - 3*pi)]
    for a, b in pairs: ok(equal(a, b), f"show that: {a}, {b}")
    for _ in range(300):
        x = U(.001, .999); ok(equal(atan(sqrt(x)), acos((1 - x)/(1 + x))/2), "C8"); y = U(-1/r2, .999); ok(equal(atan((sqrt(1 + y) - sqrt(1 - y))/(sqrt(1 + y) + sqrt(1 - y))), pi/4 - acos(y)/2), "C10"); t = U(.01, pi/4); p, q = sqrt(1 + sin(t)), sqrt(1 - sin(t)); ok(equal(acot((p + q)/(p - q)), t/2), "C9")
        t = U(-3*pi/2 + .01, pi/2 - .01); ok(equal(atan(cos(t)/(1 - sin(t))), pi/4 + t/2), "Ex 11"); v = U(1.01, 9); ok(equal(acot(1/sqrt(v*v - 1)), asec(v)), "Ex 12"); w = U(pi, 3*pi/2); ok(equal(asin(sin(w)) + acos(cos(w)) + atan(tan(w)), 2*pi - w), "WE1")
    say(r"$\frac{\pi}{4} + \frac{x}{2}$"); near = lambda f, a, b, L: ok(len(z := zeros(f, a, b)) == len(L) and all(abs(p - q) < 1e-4 for p, q in zip(z, sorted(L))), f"{z} {sorted(L)}")
    near(lambda x: atan(x) - acot(x) - atan(1/r3), -9, 9, [r3]); near(lambda x: atan(x) + atan(x + 1) - 3*pi/4, -9, 9, [2]); near(lambda x: acos(x) + acos(2*x) - 2*pi/3, -.5, .5, [sqrt(21)/14]); near(lambda x: 4*asin(sin(x)) - x, -9, 9, [0, 4*pi/5, -4*pi/5]); near(lambda x: 6*asin(sin(x)) - x, -12, 12, [v*c for v in (6*pi/7, 12*pi/5, 18*pi/7) for c in (1, -1)] + [0]); ok(equal(5*asin(sin(5*pi/2)), 5*pi/2) and len(zeros(lambda x: 5.001*asin(sin(x)) - x, -9, 9, 200011)) == 7 and len(zeros(lambda x: 4.999*asin(sin(x)) - x, -9, 9)) == 3, "WE4"); near(lambda x: acos((1 - x*x)/(1 + x*x)) - asin(2*x/(1 + x*x)) - pi/2, -20, 20, [1 + r2, 1 - r2])
    th = lambda x: atan(9/x) - atan(4/x); b = max((th(i/1000), i/1000) for i in range(1, 60000)); ok(b[1] == 6 and equal(b[0], atan(5/12)) and equal(math.degrees(b[0]), 22.6, .002), "WE2")
    e = where(lambda x: asin(x) > acos(x*x), -1, 1, 200000); ok(abs(e[0] - sqrt((sqrt(5) - 1)/2)) < 2e-3 and e[1] == 1 and equal(e[0], .786, 2e-3), "WE3"); v = [sin(a) + sin(2*pi/3 - a) for a in (pi/6 + i*pi/3/9999 for i in range(10000))]; ok(equal(min(v), 1.5) and equal(max(v), r3), "WE5")
    e = where(lambda x: acos(3*x - 1) >= pi/3, -1, 2); ok(e == [0, .5], "Ex 22"); v = [asin(i/5000)**2 + acos(i/5000)**2 for i in range(-5000, 5001)]; ok(equal(min(v), pi*pi/8, 1e-6) and equal(max(v), 5*pi*pi/4), "Ex 21"); ok(where(lambda x: asin(2*x - 3), -5, 5) == [1, 2], "Ex 4"); v = [2*asin(i/500) + acos(i/500) for i in range(-500, 501)]; ok(equal(min(v), 0) and equal(max(v), pi), "Ex 8"); say(r"= \tan^{-1}(2n + 1) - \frac{\pi}{4}$")
    for n in (1, 5, 30): ok(equal(sum(atan(1/2/k/k) for k in range(1, n + 1)), atan(2*n + 1) - pi/4), "Ex 23")


# ---------------------------------------------------------------- tests
def tests(Q):
    K = {}; q = lambda L, n: Q[L - 1]["q"][n - 1]; r2, r3 = sqrt(2), sqrt(3); f = lambda x: acos(cos(x)); g = lambda x: asin(sin(x))
    e = where(lambda x: acos((x - 1)/3), -9, 9); K[1, 2] = e[1] - e[0] + 1; K[1, 5] = math.degrees(atan(3/7) + atan(2/5)); K[2, 2] = (f(8*pi/7) + g(8*pi/7))*7/pi; K[2, 4] = tan(2*atan(2/3))
    K[3, 1] = len(zeros(lambda x: f(x) - x/8, 0, 4*pi)); t = [tan(sum(atan((2*k + 1)/(1 + k*k*(k + 1)**2)) for k in range(1, n + 1))) for n in range(1, 30)]; K[3, 4] = 1 + next(i for i, v in enumerate(t) if v > .9); K[3, 9] = len([x for x in range(-99, 100) if equal(g(x), x - 2*pi)])
    K[4, 1] = len([n for n in range(1, 21) if equal(f(n), abs(g(n)))]); pairs = lambda m: sum(1 for x in range(m - m*m - 1, m*m + m + 2) if x and x != m and (m*x + 1) % (x - m) == 0 and (m*x + 1) and equal(atan(1/x) + atan((x - m)/(m*x + 1)), atan(1/m), 1e-12)); ok(pairs(5) == 8, 'pairs'); K[4, 3] = sum(pairs(m) == 4 for m in range(2, 21)); N = 100000; K[4, 4] = round(sum(abs(f(2*pi*(i + .5)/N) - g(2*pi*(i + .5)/N)) for i in range(N))*2*pi/N/pi**2, 6)
    K[4, 7] = sum(1 for n in range(-110, 30) if len(zeros(lambda u: u*(pi/2 - u) - n*pi*pi/200, -pi/2 - 1e-9, pi/2 + 1e-9, 1001)) == 2); a = r3
    for _ in range(5): a = sqrt(1 + a*a) - a
    K[4, 9] = atan(a)*192/pi; seen = {(L, n) for L in range(1, 5) for n in range(1, 11) if "n" in q(L, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (L, n), v in K.items(): ok(abs(q(L, n)["n"] - v) < 1e-5, f"T{L} Q{n}: {q(L, n)['n']}, recomputed {v}")
    def choose(L, n, right): o = q(L, n)["o"]; j = q(L, n).get("m", 1); got = [bool(right(t)) for t in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{L} Q{n}: {got}")
    num = lambda t, **k: ev(t.strip("$").split("=")[-1], dict(k))[0]; is_ = lambda L, n, v: choose(L, n, lambda t: near(num(t), v))
    def near(a, b): return abs(a - b) < 1e-6
    def fails(t):
        try: num(t); return False
        except BAD: return True
    def interval(t, truth, grid):
        """The printed condition describes exactly the x of the grid for which truth(x) holds."""
        def inside(x):
            for part in t.replace("$", "").split(" or "):
                w = re.split(r"(\\le|\\ge|<|>)", part); vals = [abs(x) if p.strip() == "|k|" else x if p.strip() in ("x", "k") else ev(p)[0] for p in w[::2]]
                if all({r"\le": u <= v + 1e-9, r"\ge": u >= v - 1e-9, "<": u < v - 1e-9, ">": u > v + 1e-9}[r] for u, r, v in zip(vals, w[1::2], vals[1:])): return True
            return False
        return all(inside(x) == truth(x) for x in grid)
    def sets(t): return [(m[0] == "[", ev(m[1])[0], ev(m[2])[0], m[3] == "]") for m in re.findall(r"(?:\\left)?([\[(])([^,]+), (.+?)(?:\\right)?([\])])", t.replace("$", ""))]
    def member(t, x): return any((x > a - 1e-9 if p else x > a + 1e-9) and (x < b + 1e-9 if r else x < b - 1e-9) for p, a, b, r in sets(t))
    def T_(h, d=False):
        try: return h()
        except (ValueError, ZeroDivisionError): return d
    grid = [i/100 for i in range(-300, 301)]
    is_(1, 1, asec(-2/r3)); is_(1, 3, f(9*pi/5)); is_(1, 4, sin(acos(-5/13))); choose(1, 6, fails); x = sin(pi/5); is_(1, 7, acos(x)); x = cos(.7); is_(1, 8, acos(-x)); choose(1, 9, lambda t: not fails(t) and near(sin(num(t)), 40/50)); big = max(num(t) for t in q(1, 10)["o"]); is_(1, 10, big)
    choose(2, 1, lambda t: near(num(t, x=-1.), 0) and near(num(t, x=0.), pi/2) and near(num(t, x=1.), pi) and near(num(t, x=.5), pi/2 + asin(.5))); choose(2, 3, lambda t: interval(t, lambda x: T_(lambda: acos(x) > 2*pi/3 + 1e-9), grid)); is_(2, 5, zeros(lambda x: 5*asin(x) + 2*acos(x) - 2*pi, -1, 1)[0])
    choose(2, 6, lambda t: all(member(t, x) == T_(lambda: asin(x*x - 3) < 9) for x in grid + [r2, -r2] if abs(abs(x) - 1.414) > 1e-3 or x in (r2, -r2))); is_(2, 7, acos((3*1 + 1*3)/10)); is_(2, 8, atan(-5) + atan(-1/5)); is_(2, 9, asin(5/13)); is_(2, 10, sin(acos(1/9)/2))
    choose(3, 2, lambda t: interval(t, lambda k: len(zeros(lambda x: asin(x) - atan(k*x), -1, 1, 401)) == 3, [-3, -1.5, -1, -.5, .3, .8, 1, 1.05, 1.5, 3])); v = [acot(x*x - 2*x + 2) for x in [1 + i*abs(i)/50 for i in range(-600, 601)]]; choose(3, 3, lambda t: all(member(t, y) for y in v) and not member(t, 0) and not member(t, max(v) + .01) and member(t, min(v)) and near(max(v), pi/4))
    P = [(cos(b), sin(b)) for b in (i*pi/2/2000 for i in range(2001))]; ok(all(equal(asin(min(1, a)) + asin(min(1, b)), pi/2) for a, b in P) and not any(equal(asin(a) + asin(b), pi/2) for a, b in ((.6, -.8), (-.6, .8), (-.6, -.8))), "T3 Q5"); is_(3, 5, round(sum(math.dist(a, b) for a, b in zip(P, P[1:])), 6) and pi/2)
    h = lambda x: asin(2*x/(1 + x*x)); is_(3, 6, h(r3) + h(-1/r3) + h(2 + r3)); choose(3, 7, lambda t: interval(t, lambda x: T_(lambda: 12*acos(x)**2 - 7*pi*acos(x) + pi**2 <= 1e-9), [i/100 for i in range(-120, 121)] + [1/r2])); is_(3, 8, cos(pi - 2*acos(1/3)))
    X = [i/50 for i in range(-50, 51)]; two = lambda t, xs, **k: all(near(*(ev(p, {"x": x})[0] for p in t.strip("$").split("="))) for x in xs); choose(3, 10, lambda t: two(t, X))
    F2 = lambda x: 3*asin(x) + asin(max(-1, min(1, 3*x - 4*x**3))); cnt = lambda k: sum(2 for _ in zeros(lambda x: F2(x) - k*x, .01, 1, 4001)) + 1
    def five(t):
        w = re.split(r"(\\le|<|>)", t.strip("$")); n = [None if p.strip() == "k" else ev(p)[0] for p in w[::2]]; r = w[1::2]
        inside = (lambda k: k > n[1]) if r == [">"] else (lambda k: (n[0] <= k if r[0] == r"\le" else n[0] < k) and (k <= n[2] if r[1] == r"\le" else k < n[2]))
        return all(inside(k) == (cnt(k) == 5) for k in (1, 3, 3.2, 4, 5.5, 5.9, 6.02, 6.1, 6.2, 6.27, 6.3, 7, 9))
    choose(4, 2, five); Y = [i*pi/60 for i in range(121)]; s = lambda x: f(x) + g(x); truth = [all(near(s(x), pi) for x in Y[30:61]), all(near(s(x), 0) for x in Y[90:]), near(min(map(s, Y)), 0) and near(max(map(s, Y)), pi), all(near(s(x), 2*f(x)) for x in Y)]; keys = [r"= \pi$ for", "= 0$ for", "The range", "2f(x)"]
    choose(4, 5, lambda t: next(v for k, v in zip(keys, truth) if k in t)); M = sum(f(2*pi*(i + .5)/60000) > 2*g(2*pi*(i + .5)/60000) for i in range(60000))*2*pi/60000; choose(4, 6, lambda t: abs(num(t) - M) < 1e-3); z = zeros(lambda x: x**3 - 7*x*x + 14*x - 7, -9, 9); ok(len(z) == 3, "T4 Q8"); is_(4, 8, sum(map(acot, z)))
    H = lambda x: acos((1 - x*x)/(1 + x*x)) + atan(2*x/(1 - x*x)); Z = zeros(lambda x: H(x) - 1, -.999, .999) + zeros(lambda x: H(x) - 1, 1.001, 99); a, b = Z; r_ = zeros(lambda x: H(x) - 2*pi/3, -.999, .999)[0]; ok(all(near(H(x), pi) for x in (-1.01, -2, -90)), "T4 Q10")
    val = dict(P=len(Z), Q=b - a - a*b, R=sum(near(H(x), pi) for x in range(-5, 6) if abs(x) != 1), S=1/r_**2); choose(4, 10, lambda t: all(abs(val[a] - int(b)) < 1e-6 for a, b in re.findall(r"([PQRS])–(\d)", t)))


def all_checks():
    opened, part, n = page()
    if "--open" in sys.argv: print("\n".join(f"{a} :: {b}" for a, b in opened)); print("--- hold on a part only:"); print("\n".join(f"{a} :: {b}" for a, b in part))
    ok(len(opened) == OPEN, f"{len(opened)} open equations, expected {OPEN}: read them with --open"); answers(); facts(); tests(TESTS); return n, len(part)


def plant():
    """All planted errors are tried in parallel, so that it takes seconds."""
    from concurrent.futures import ProcessPoolExecutor
    n = 6
    with ProcessPoolExecutor(n) as ex: parts = list(ex.map(plant_part, [(k, n) for k in range(n)]))
    bad = [b for _, x in parts for b in x]; tried = sum(t for t, _ in parts); print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")
def plant_part(job):
    k0, parts = job; bad, tried, seen = [], 0, 0
    def attempt(what, f, *a):
        nonlocal tried, seen
        seen += 1
        if seen % parts != k0: return
        tried += 1; random.seed(seen)
        try: f(*a)
        except (AssertionError, KeyError, StopIteration, *BAD): return
        bad.append(what)
    up = lambda s, z: s[:z.start()] + str(int(z.group(0)) + 1) + s[z.end():]
    def one(c): o = []; run(f"${c}$", "", o, []); ok(not o, "open")
    for wh, t in pieces():
        for c in chains(t):
            o = []; run(f"${c}$", "", o, []); s = cut(c)
            if o or len(s) < 3 or r"\approx" in c: continue
            try: ev(s[-1]); ev(s[-3])
            except BAD: continue
            off = len(c) - len(s[-1])
            for z in re.finditer(r"(?<![\d_^{.])\d+(?!\.)", s[-1]): attempt(f"{wh}: {c} at {z.start()}", one, up(c, re.compile(r"\d+").match(c, off + z.start())))
    B, W = blocks(), wants()
    for h in W:
        for k, want in W[h].items():
            line = answer_line(B[h][k])
            for z in re.finditer(r"(?<![\d_^{])\d+|(?<=\{)\d+(?=\})", line): attempt(f"{h} Q{k}: {line}", compare, up(line, z), want, "planted")
    for l in range(4):
        for n in range(10):
            Q = json.loads(json.dumps(TESTS)); q = Q[l]["q"][n]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, Q)
    return tried, bad


if __name__ == "__main__":
    random.seed(5); n, p = all_checks(); print(f"class12_math_2: {base.checks} checks passed ({n} equal pairs read from the page; {p} chains hold on a part only)")
    if "--plant" in sys.argv: plant()
