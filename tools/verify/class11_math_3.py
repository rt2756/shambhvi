"""Recompute the answers in class 11 Maths Ch 3, Trigonometric Functions (notes and tests).

    .venv/bin/python tools/verify/class11_math_3.py        (add --plant to prove that wrong answers are caught; --open lists the open equations)

Two independent passes. (1) Every chain "a = b = ..." in the notes, answers and test explanations is read from the page and evaluated with
random numbers for the letters, three times: an identity must hold each time. Chains that don't hold for all letters are equations to solve
or conditions; they are counted (OPEN) and were read by hand. (2) The "**Answer:**" lines and test keys are compared with values computed
here from the data of the question, mostly by scanning a full turn for all solutions. General solutions are compared as sets of angles.
"""
import json, math, os, random, re, sys
from math import sin, cos, tan, sqrt, pi, radians as rad
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/3.trigonometric-functions.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/3.trigonometric-functions.json"), encoding="utf-8"))["tests"]
checks = 0


def ok(c, what):
    global checks
    checks += 1
    if not c: raise AssertionError(what)
def equal(a, b, tol=1e-7): return abs(a - b) <= tol*max(1, abs(a), abs(b))
class Unknown(Exception): pass
BAD = (Unknown, TypeError, ValueError, ZeroDivisionError, OverflowError, IndexError)
TOK = re.compile(r"\\operatorname\{cosec\}|\\d?t?frac|\\[A-Za-z]+|\\.|\d+(?:\.\d+)?|[A-Za-z]|\S")
SKIP = {r"\,", r"\;", r"\left", r"\right", r"\!"}
FUN = {r"\sin": sin, r"\cos": cos, r"\tan": tan, r"\cot": lambda t: cos(t)/sin(t), r"\sec": lambda t: 1/cos(t), r"\operatorname{cosec}": lambda t: 1/sin(t)}
GREEK = {r"\alpha", r"\beta", r"\theta", r"\varphi"}
class Reader:
    def __init__(self, s, rnd): s = re.sub(r"(\d+)\\frac\{(\d+)\}\{(\d+)\}", r"(\1 + \\frac{\2}{\3})", s); self.t = [r"\frac" if x in (r"\dfrac", r"\tfrac") else x for x in TOK.findall(s) if x not in SKIP]; self.i = 0; self.rnd = rnd; self.free = False; self.bar = 0
    def peek(self): return self.t[self.i] if self.i < len(self.t) else None
    def next(self): x = self.peek(); self.i += 1; return x
    def need(self, x):
        if self.next() != x: raise Unknown(x)
    def expr(self):
        v = self.term()
        while self.peek() in ("+", "-"): s = 1 if self.next() == "+" else -1; v += s*self.term()
        return v
    def term(self):
        s = 1
        while self.peek() in ("+", "-"): s *= 1 if self.next() == "+" else -1
        v = self.power()
        while True:
            x = self.peek()
            if x in (r"\cdot", r"\times", r"\div"):
                self.next()
                while self.peek() == "-": self.next(); s = -s
                w = self.power(); v = v/w if x == r"\div" else v*w; continue
            if x is None or x in "+-)}]" or (x == "|" and self.bar): return s*v
            v *= self.power()
    def group(self):
        if self.peek() == "{": self.next(); v = self.expr(); self.need("}"); return v
        if self.peek() and self.peek().isdigit() and len(self.peek()) > 1: self.t[self.i:self.i + 1] = list(self.peek())
        return self.atom()
    def power(self):
        v = self.atom()
        while self.peek() == "^":
            self.next()
            if self.peek() == r"\circ": self.next(); v = rad(v)
            else: v = v**self.group()
        return v
    def arg(self):
        """What a function without brackets takes: 2x, n pi, 10^o, x/2 ..."""
        if self.peek() == "(": self.next(); b, self.bar = self.bar, 0; v = self.expr(); self.need(")"); self.bar = b; return v
        v = self.power()
        while self.peek() and (self.peek() in GREEK or self.peek() in (r"\pi", r"\frac") or re.fullmatch("[A-Za-z]", self.peek())): v *= self.power()
        return v
    def atom(self):
        x = self.next()
        if x is None: raise Unknown("end")
        if re.fullmatch(r"\d+(\.\d+)?", x): return float(x)
        if x == "(": b, self.bar = self.bar, 0; v = self.expr(); self.need(")"); self.bar = b; return v
        if x == "|": self.bar += 1; v = self.expr(); self.need("|"); self.bar -= 1; return abs(v)
        if x == "{": self.i -= 1; return self.group()
        if x == r"\frac": a = self.group(); return a/self.group()
        if x == r"\sqrt": return sqrt(self.group())
        if x == r"\pi": return pi
        if x in FUN:
            e = 1
            if self.peek() == "^": self.next(); e = self.group()
            return FUN[x](self.arg())**e
        if x in GREEK or re.fullmatch("[a-eg-zA-DRS]", x):
            if self.peek() == "_": self.next(); x += "_" + self.next()
            self.free = True
            if x not in self.rnd: self.rnd[x] = random.uniform(.2, 1.2) if random.random() < .5 else random.uniform(-4, 4)
            return self.rnd[x]
        raise Unknown(x)
def ev(s, rnd=None):
    p = Reader(s.strip().rstrip(".,"), {} if rnd is None else rnd); v = p.expr()
    if p.peek() is not None: raise Unknown(p.peek())
    return v, p.free


def chains(text):
    text = re.sub(r"^> ?", "", text, flags=re.M)
    for f in re.findall(r"\$\$(.+?)\$\$|\$([^$]+)\$", text, re.S):
        for piece in re.split(r"\\qquad|\\quad|, *\\;|\\text\{[^}]*\}", f[0] or f[1]):
            if re.search(r"=|\\approx", piece) and not re.search(r"\\(ne|le|ge|to|cdots|ldots|pm)\b|[<>:]", piece): yield piece.strip(" ,")
def cut(c): return re.split(r"(=|\\approx)", c)
def run(text, where, opened):
    n = 0
    for c in chains(text):
        s = cut(c); parts, rel = s[::2], s[1::2]; held = 0; bad = None
        for _ in range(3):
            rnd = {}; vals = []
            for i, p in enumerate(parts):
                try: vals.append((i, *ev(p, rnd)))
                except BAD: pass
            for (i, v, a), (j, w, b) in zip(vals, vals[1:]):
                if equal(v, w, 1.1e-2 if r"\approx" in rel[i:j] else 1e-7): held += 1
                elif a or b: bad = bad or "open"
                else: bad = "false"
        if bad: opened.append((where, ("NUMBERS " if bad == "false" else "") + c))
        elif held: n += held//3; ok(True, "")
    return n


HEAD = re.compile(r"^(#{2,3} .*|\*\*(?:Worked example|Example) \d+.*?\*\*|\*\*\d+\.\*\*)", re.M)
def pieces():
    at = [x.start() for x in HEAD.finditer(NOTES)] + [len(NOTES)]; sec = ""; out = []
    for a, b in zip(at, at[1:]):
        t = NOTES[a:b]; h = HEAD.match(t).group(1)
        if h.startswith("#"): sec = h.lstrip("# "); out.append((sec, t))
        else: out.append((f"{sec} {h}", t))
    return out
OPEN = 524           # equations to solve, conditions and values of one angle; read by hand
def page():
    opened, n = [], 0
    for where, t in pieces(): n += run(t, where, opened)
    for L in range(4):
        for i, q in enumerate(TESTS[L]["q"]): n += run(q["e"], f"T{L+1} Q{i+1}", opened)
    return opened, n


# ---------------------------------------------------------------- the Answer lines
def section(head, n=0):
    i = [x.start() for x in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; e = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + e.start()]
def split(text): return {int(x.group(1)): x.group(2) for x in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def blocks(): return {h: split(section("### Check yourself", n)) for n, h in enumerate(["3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "J"])} | {k: split(section(f"### {k}. ")) for k in "ABCD"}
def answer_line(t): return re.search(r"\*\*Answer:\*\* (.*)", t).group(1)
def dms(s):
    z = re.fullmatch(r"(-?)(\d+)\^\\circ(?: (\d+)')?(?: (\d+)'')?", s)
    return (-1 if z[1] else 1)*(int(z[2]) + int(z[3] or 0)/60 + int(z[4] or 0)/3600) if z else None
def values(line):
    """All numbers of an answer line; angles written in degrees stay degrees."""
    out = []
    for s in re.findall(r"\$([^$]+)\$", line):
        s = s.split("=")[-1].strip(); r = re.fullmatch(r"(?:\\left)?\[(.+), (.+?)(?:\\right)?\]", s)
        for p in (r.groups() if r else s.split(":")): v = dms(p.strip()); out.append(ev(p)[0] if v is None else v)
    return out
def compare(line, want, what):
    if isinstance(want, str): ok(line.strip() == want, f"{what}: {line}"); return
    got = values(line); ok(len(got) == len(want), f"{what}: {len(got)} answers printed, {len(want)} recomputed: {line}")
    for g, w in zip(got, want): ok(equal(g, w, 1e-6), f"{what}: page {g}, recomputed {w}")
def printed(line, a, b):
    """All angles in [a, b] that the general solution on the page gives."""
    out = []
    for s in re.findall(r"\$([^$]+)\$", line):
        s = s.split("=", 1)[-1]
        for t in ((s.replace(r"\pm", "+"), s.replace(r"\pm", "-")) if r"\pm" in s else (s,)):
            for n in range(-40, 41):
                v = ev(t.replace("(-1)^n", "(1)" if n % 2 == 0 else "(-1)"), {"n": n})[0]
                if a - 1e-9 <= v <= b + 1e-9: out.append(v)
    return uniq(out)
def uniq(v):
    out = []
    for x in sorted(v):
        if not out or x - out[-1] > 1e-6: out.append(x)
    return out
def zeros(f, a=0, b=2*pi, n=20011):
    """All zeros of f in [a, b], also those where f only touches 0; places where f isn't defined are no zeros."""
    def F(x):
        try: v = f(x); return v if abs(v) < 1e6 else None
        except (ZeroDivisionError, ValueError): return None
    out = []; h = (b - a)/n; xs = [a + i*h for i in range(n + 1)]; ys = [F(x) for x in xs]
    for i in range(n + 1):
        if ys[i] is not None and abs(ys[i]) < 1e-11: out.append(xs[i])
    for i in range(n):
        u, v = ys[i], ys[i + 1]
        if u is None or v is None or u*v >= 0: continue
        p, q, fp = xs[i], xs[i + 1], u
        for _ in range(70):
            m = (p + q)/2; fm = F(m)
            if fm is None: break
            if fp*fm <= 0: q = m
            else: p, fp = m, fm
        if fm is not None and abs(fm) < 1e-6: out.append(p)
    for i in range(1, n):
        y = ys[i - 1:i + 2]
        if None in y or not (abs(y[1]) <= abs(y[0]) and abs(y[1]) <= abs(y[2])) or abs(y[1]) > 1e-2 or y[0]*y[2] < 0: continue
        p, q = xs[i - 1], xs[i + 1]
        for _ in range(100):
            m1, m2 = p + (q - p)/3, q - (q - p)/3; f1, f2 = F(m1), F(m2)
            if f1 is None or f2 is None: break
            if abs(f1) < abs(f2): q = m2
            else: p = m1
        if f1 is not None and abs(F((p + q)/2) or 0) < 1e-10 and not bare(f, (p + q)/2): out.append((p + q)/2)
    out = [x for x in out if not bare(f, x)]; res = []
    for x in sorted(out):
        if not res or x - res[-1] > 1e-4: res.append(x)
    return res
def bare(f, x):
    """True where f has a gap at x: a multiple of pi/2 (or close) at which one of its functions is not defined."""
    for m in range(0, 146):
        c = m*pi/24
        if abs(x - c) < 1e-5:
            try: f(Exact(m))
            except ZeroDivisionError: return True
            except TypeError: return False
    return False
class Exact(float):
    """The angle m*pi/24, so that tan and sec can see that they are not defined."""
    def __new__(cls, m): o = super().__new__(cls, m*pi/24); o.m = m; return o
    def __mul__(self, k): return Exact(self.m*k) if isinstance(k, int) else float(self)*k
    __rmul__ = __mul__
def T(x):
    if isinstance(x, Exact) and x.m % 24 == 12: raise ZeroDivisionError
    return tan(x)
def SE(x):
    if isinstance(x, Exact) and x.m % 24 == 12: raise ZeroDivisionError
    return 1/cos(x)
def CS(x):
    if isinstance(x, Exact) and x.m % 24 == 0: raise ZeroDivisionError
    return 1/sin(x)
def CT(x):
    if isinstance(x, Exact) and x.m % 24 == 0: raise ZeroDivisionError
    return cos(x)/sin(x)
def rng(f, a=0, b=2*pi, n=200000): v = [f(a + (b - a)*i/n) for i in range(n + 1)]; return min(v), max(v)
def quad(q): return {1: (1, 1), 2: (1, -1), 3: (-1, -1), 4: (-1, 1)}[q]
def six(q, **k):
    """sin, cos, tan, cot, sec, cosec from one of them and the quadrant."""
    (n, v), = k.items(); ss, cs = quad(q)
    x = {"s": lambda: math.asin(abs(v)), "c": lambda: math.acos(abs(v)), "t": lambda: math.atan(abs(v)), "ct": lambda: math.atan(1/abs(v)), "se": lambda: math.acos(1/abs(v))}[n]()
    s, c = ss*sin(x), cs*cos(x); d = dict(s=s, c=c, t=s/c, ct=c/s, se=1/c, cs=1/s); ok(equal(d[n], v), "the quadrant fits the given sign"); return d
def half(q, **k): d = six(q, **k); x = math.atan2(d["s"], d["c"]) % (2*pi); return [sin(x/2), cos(x/2), tan(x/2)]


SOLVE = {17: lambda x: sin(x) + cos(x) - 1, 18: lambda x: abs(T(x) + 1) + abs(cos(x) - 1/sqrt(2)), 19: lambda x: CT(x) + T(x) - 2*CS(x), 22: lambda x: 5*cos(x)**2 + 7*sin(x)**2 - 6, 23: lambda x: sin(x) - 3*sin(2*x) + sin(3*x) - cos(x) + 3*cos(2*x) - cos(3*x),
         24: lambda x: (sqrt(3) - 1)*cos(x) + (sqrt(3) + 1)*sin(x) - 2, 25: lambda x: CS(x) - 1 - CT(x), 26: lambda x: T(x) + T(2*x) + sqrt(3)*T(x)*T(2*x) - sqrt(3)}
def wants():
    W = {}
    W["3.1"] = {1: [rad(75), -rad(22.5)], 2: [90/60*4*2*pi], 3: [(35 - 20)/10, .5*100*1.5]}
    d = six(4, c=7/25); W["3.2"] = {1: [d["s"], d["t"]], 2: [sin(rad(330)), tan(17*pi/4), 1/cos(2*pi/3)], 3: "only (iii)", 4: r"$\sin 1$"}; ok(sin(1) > sin(rad(1)), "3.2 Q4")
    W["3.3"] = {1: [*rng(lambda x: 5*cos(x) - 1), *rng(lambda x: 2 + abs(sin(x))), *rng(lambda x: 1/(2 + cos(x)))], 2: "yes, both", 3: [len(zeros(lambda x: sin(x) - .5, 0, 4*pi))]}; ok(cos(2) < cos(1) and tan(2) < tan(1), "3.3 Q2")
    W["3.4"] = {1: [sin(rad(105))], 2: [math.atan(2) + math.atan(3)], 3: [cos(rad(70))*cos(rad(10)) + sin(rad(70))*sin(rad(10))]}; a = math.acos(1/3)
    q4 = [x for x in zeros(lambda x: cos(x) + 7/25, pi, 2*pi)]; ok(len(q4) == 1, "3.5 Q4"); W["3.5"] = {1: [cos(2*a), cos(3*a)], 2: [(4/3)**2 - 1], 4: [cos(q4[0]/2)]}
    W["3.6"] = {1: r"(i) $2\sin 3x\cos 2x$ (ii) $2\sin 5x\sin 3x$", 2: [sin(rad(75))*sin(rad(15))]}
    s, x = rad, .77; al = (math.acos(4/5) + math.asin(5/13))/2; ok(0 < al < pi/4 and 0 < math.acos(4/5) - al < pi/4, "J2")
    p = 1.
    for i in range(1, 90): p *= tan(s(i))
    aa, bb, cc = 2., 1.5, 1.1; z = zeros(lambda x: aa*cos(2*x) + bb*sin(2*x) - cc, 0, pi); ok(len(z) == 2 and equal(tan(z[0]) + tan(z[1]), 2*bb/(aa + cc)), "J29")
    W["J"] = {2: [tan(2*al)], 5: [3*(sin(3*pi/2 - x)**4 + sin(3*pi + x)**4) - 2*(sin(pi/2 + x)**6 + sin(5*pi - x)**6)], 6: [sum(cos(k*pi/8)**4 for k in (1, 3, 5, 7))], 7: [p, 0.], 8: [sum(cos(s(v)) for v in (12, 84, 156, 132))], 9: [sin(pi/10)*sin(13*pi/10)], 10: [cos(s(48))**2 - sin(s(12))**2],
              12: [sin(pi/18)*sin(5*pi/18)*sin(7*pi/18)], 14: [3*(sin(x) - cos(x))**4 + 6*(sin(x) + cos(x))**2 + 4*(sin(x)**6 + cos(x)**6)], 15: [-3., 3.], 20: zeros(lambda x: 2*sin(x)**2 - 3*cos(x)), 21: zeros(lambda x: SE(x)*cos(5*x) + 1, 0, pi/2 + 1e-9), 27: [len(zeros(lambda x: T(x) + SE(x) - 2*cos(x)))], 30: [sqrt(9 + 25 + 15), 13/14]}
    ok(equal((25 + 49 - 9)/70, 13/14), "J30")
    W["A"] = {1: [s(25), -s(47.5), s(240), s(520)], 2: [180*7/22*11/16, None, 300, 210], 3: [360/60*2*pi], 4: [22/100*180*7/22], 5: [2*math.asin(10/20)*20], 6: [5, 4], 7: [10/75, 15/75, 21/75]}; W["A"][2][1] = -(229 + 5/60 + 27/3600); ok(abs(W["A"][2][1] + 4*180*7/22) < .5/3600, "A2")
    g = lambda d, k: [d[t] for t in k.split()]
    W["B"] = {1: g(six(3, c=-1/2), "s t ct se cs"), 2: g(six(2, s=3/5), "c t ct se cs"), 3: g(six(3, ct=3/4), "s c t se cs"), 4: g(six(4, se=13/5), "s c t ct cs"), 5: g(six(2, t=-5/12), "s c ct se cs"), 6: [sin(s(765))], 7: [1/sin(s(-1410))], 8: [tan(19*pi/3)], 9: [sin(-11*pi/3)], 10: [1/tan(-15*pi/4)]}
    W["C"] = {5: [sin(s(75)), tan(s(15))]}; W["D"] = {8: half(2, t=-4/3), 9: half(3, c=-1/3), 10: half(2, s=1/4)}; return W
def answers():
    B, W = blocks(), wants()
    for h in B:
        have = {q for q in B[h] if "**Answer:**" in B[h][q]}; mine = set(W[h]) | (set(SOLVE) | {13, 29} if h == "J" else set()); ok(have == mine, f"{h}: Answer lines {have ^ mine}")
        for q in W[h]: compare(answer_line(B[h][q]), W[h][q], f"{h} Q{q}")
    for q, f in SOLVE.items(): solved(answer_line(B["J"][q]), f, f"J Q{q}")
    thirteen(answer_line(B["J"][13])); ok(answer_line(B["J"][29]) == r"$\frac{2b}{a + c}$", "J29")
def solved(line, f, what): got, want = printed(line, .001, 6*pi + .001), zeros(f, .001, 6*pi + .001); ok(len(got) == len(want) and all(abs(a - b) < 1e-4 for a, b in zip(got, want)), f"{what}: page {got}, found {want}")
def thirteen(line):
    for x in (.3, 1.1, 2.5): a = sin(x) + cos(x); g = [ev(s, {"a": a})[0] for s in re.findall(r"\$([^$]+)\$", line)]; ok(equal(g[0], sin(x)**6 + cos(x)**6) and equal(g[1], abs(sin(x) - cos(x))), "J13")


def facts():
    """The teaching in words: general solutions, ranges, counts, the worked examples."""
    say = lambda s: ok(s in NOTES, f"missing on the page: {s}")
    for al in (.4, -.9, 2.2):
        fam = lambda g: uniq([v for n in range(-20, 21) for v in g(n) if -6 <= v <= 6]); same = lambda f, g, w: ok(len(a := zeros(f, -6, 6)) == len(b := fam(g)) and all(abs(p - q) < 1e-4 for p, q in zip(a, b)), w)
        same(lambda x: sin(x) - sin(al), lambda n: [n*pi + (-1)**n*al], "sin general"); same(lambda x: cos(x) - cos(al), lambda n: [2*n*pi + al, 2*n*pi - al], "cos general"); same(lambda x: tan(x) - tan(al), lambda n: [n*pi + al], "tan general"); same(lambda x: sin(x)**2 - sin(al)**2, lambda n: [n*pi + al, n*pi - al], "squares")
    near = lambda f, a, b, L: ok(len(z := zeros(f, a, b)) == len(L) and all(abs(p - q) < 1e-4 for p, q in zip(z, sorted(L))), f"{z} {sorted(L)}")
    near(lambda x: sin(2*x) - cos(3*x), .01, 6.29, [(4*n + 1)*pi/10 for n in range(5)] + [3*pi/2]); say(r"x = \frac{(4n + 1)\pi}{10}")
    near(lambda x: sqrt(3)*cos(x) + sin(x) - 1, 0, 6.28, [pi/2, 11*pi/6]); near(lambda x: sin(2*x) - sin(x), 0, 6.28, [0, pi, pi/3, 5*pi/3]); near(lambda x: sin(x) - cos(x) - 1, 0, 6.28, [pi/2, pi])
    near(lambda x: sin(x) - x/10, -11, 11, zeros(lambda x: sin(x) - x/10, -10, 10)); ok(len(zeros(lambda x: sin(x) - x/10, -11, 11.03)) == 7, "J7 count"); near(lambda x: 3*cos(4*x) - 2*sin(3*x) - 5, 0, 6.28, [pi/2])
    near(lambda x: sin(5*x) - sin(x), -.01, 6.27, [k*pi/6 for k in (0, 1, 3, 5, 6, 7, 9, 11)]); ok(equal(math.degrees(math.asin(2/3)), 41.8, .02) and not any(equal((sin(4*x + 4*T) - sin(4*x))**2 + (cos(6*x + 6*T) - cos(6*x))**2, 0) for T in (pi/2, pi/3, pi/4, pi/6) for x in (.3,)), "J8, J7"); say("So there are $4 + 6 - 2 = 8$ solutions.")
    near(lambda x: cos(x) + cos(3*x) - sin(4*x), 0, 6.28, [pi/6, pi/4, pi/2, 3*pi/4, 5*pi/6, 5*pi/4, 3*pi/2, 7*pi/4]); say(r"So there are $8$ solutions, and their sum is $7\pi$."); near(lambda x: sqrt(max(0, 1 - sin(2*x))) - sqrt(2)*cos(x), 0, 6.28, [3*pi/8, 15*pi/8])
    r = rng(lambda x: 7*cos(x)**2 + 8*sin(x)*cos(x) + sin(x)**2); ok(equal(r[0], -1, 1e-6) and equal(r[1], 9, 1e-6), "Ex 20"); r = rng(lambda x: 2*cos(x)**2 + 3*sin(x)); ok(equal(r[0], -3, 1e-6) and equal(r[1], 25/8, 1e-6), "J2 quadratic")
    ok([a for a in range(-12, 13) if len(zeros(lambda x: a*sin(x) + (a + 1)*cos(x) - a - 2, 0, 6.28)) == 1] == [-1, 3], "WE1"); say("$a = 3$ or $a = -1$")
    x = math.atan(24/7) + pi; ok(equal(sin(x/2) + cos(x/2), 1/5), "WE2"); cs = [pi - a - b for i in range(1, 900) for a in [i*pi/1800] for b in [math.atan(3/tan(a))]]; ok(abs(min(cs) - pi/3) < 1e-5 and pi/2 - .01 < max(cs) < pi/2, "WE5")
    for k, n in ((.45, 0), (.5, 2), (.55, 4), (2, 4)): ok(len(zeros(lambda x: sin(x)**4 + cos(x)**4 - k*sin(2*x), 0, 6.28)) == n, f"WE6 k={k}")
    ok(equal(5*8/2*sin(pi/3), 10*sqrt(3)) and equal(sqrt(64 + 25 - 40), 7) and equal(7/sin(pi/3)/2, 7/sqrt(3)), "Ex 28"); ok(equal(tan(rad(20))*tan(rad(40))*tan(rad(80)), sqrt(3)) and equal(sum(cos(k*pi/11) for k in (1, 3, 5, 7, 9)), .5), "Ex 19, 22")
    a, d = .7, .43
    for n in (1, 4, 9): ok(equal(sum(sin(a + k*d) for k in range(n)), sin(n*d/2)/sin(d/2)*sin(a + (n - 1)*d/2)) and equal(sum(cos(a + k*d) for k in range(n)), sin(n*d/2)/sin(d/2)*cos(a + (n - 1)*d/2)), "J4")
    for n in (2, 3, 5):
        p = 1
        for k in range(n): p *= cos(2**k*a)
        ok(equal(p, sin(2**n*a)/(2**n*sin(a))), "J1")


# ---------------------------------------------------------------- tests
def tests(Q):
    K = {}; q = lambda L, n: Q[L - 1]["q"][n - 1]; Z = lambda f, a=0, b=2*pi: len(zeros(f, a, b)); s = rad
    K[1, 2] = 28*45/180*22/7; K[1, 4] = sin(-25*pi/6); K[1, 5] = sin(math.atan2(.8, -.6) + pi); K[1, 10] = tan(2*math.atan(1/3))
    K[2, 2] = 1/25 - 1; K[2, 3] = rng(lambda x: 5*cos(x) - 12*sin(x) + 3)[1]; K[2, 4] = cos(pi/7)*cos(2*pi/7)*cos(4*pi/7); K[2, 5] = (1 + tan(s(75)))*(1 - tan(s(30))); K[2, 7] = Z(lambda x: 2*sin(x)**2 - 3*sin(x) + 1); K[2, 8] = tan((pi - math.asin(3/5))/2)
    K[3, 2] = sum(cos(k*pi/12)**2 for k in range(1, 13)); K[3, 3] = rng(lambda x: 4*sin(x)**2 + 9/sin(x)**2, .1, 3)[0]; K[3, 4] = Z(lambda x: sin(x) + sin(3*x) - cos(x)); K[3, 5] = Z(lambda x: 100*cos(x) - x*x, -11, 11.02); S = math.atan(3 + sqrt(2)) + math.atan(3 - sqrt(2)); K[3, 6] = sin(S)**2 - 6*sin(S)*cos(S) + 7*cos(S)**2
    h = math.atan2(1.2, .4); dd = math.acos(sqrt(1.6)/2); x, y = h + dd, h - dd; ok(equal(sin(x) + sin(y), 1.2) and equal(cos(x) + cos(y), .4), "T3 Q7"); K[3, 7] = cos(x + y); K[3, 8] = rng(lambda x: 5*sin(x)**2 + 6*sin(x)*cos(x) - 3*cos(x)**2)[1]
    K[4, 1] = Z(lambda x: 4*cos(x)*cos(2*x)*cos(4*x) - cos(x))
    lo, hi = rng(lambda A: 8*cos(A)*cos(2*pi/3 - A), 0, 2*pi/3); K[4, 2] = sum(1 for m in range(-9, 9) if lo + 1e-9 < m <= hi + 1e-9); f = lambda x: abs(sin(x)) + abs(cos(x)); K[4, 4] = sum(1 for v in [1, sqrt(2), sqrt(1 + 1/sqrt(2))] + [1.01 + .01*j for j in range(40)] if (lambda z: len(z) > 2 and max(b - a for a, b in zip(z, z[1:])) - min(b - a for a, b in zip(z, z[1:])) < 1e-3)(zeros(lambda x: f(x) - v, -.01, 6.3))); K[4, 6] = sum(1 for k in range(0, 721) if equal(f(k*pi/360), cos(4*k*pi/360), 1e-12))
    a = math.atan(2)/3; K[4, 7] = sum(1/(1 + tan(a + k*pi/3)) for k in range(3)); K[4, 8] = rng(lambda t: 10*sin(t)*(10*cos(t) - 10*sin(t)), 0, pi/4)[1]/(sqrt(2) - 1); c = 0; K[4, 9] = 0
    for n in range(1, 101): c += cos(n*pi/10); K[4, 9] += abs(c) < 1e-9
    good = [v/20 for v in range(-60, 61) if len(zeros(lambda x: cos(2*x) - (2*v/20 + 1)*cos(x) + v/20 + 1, -1e-3, 2*pi + 1e-3, 5003)) - (2 if v == 20 else 0) == 3]; ok(good == [-1.], f"T4 Q10 {good}"); K[4, 10] = good[0]
    seen = {(L, n) for L in range(1, 5) for n in range(1, 11) if "n" in q(L, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (L, n), v in K.items(): ok(abs(q(L, n)["n"] - v) < 1e-5, f"T{L} Q{n}: {q(L, n)['n']}, recomputed {v}")
    def choose(L, n, right): o = q(L, n)["o"]; j = q(L, n).get("m", 1); got = [bool(right(t)) for t in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{L} Q{n}: {got}")
    num = lambda t, **k: ev(t.strip("$").split("=")[-1], dict(k))[0]; is_ = lambda L, n, v: choose(L, n, lambda t: equal(num(t), v))
    is_(1, 1, s(108)); is_(1, 3, six(3, c=-8/17)["t"]); is_(1, 6, sin(s(30))); choose(1, 7, lambda t: num(t) > 0); is_(1, 8, cos(s(105))); choose(1, 9, lambda t: "or" in t and "ge 1" in t)
    choose(2, 1, lambda t: equal(num(t, x=0), 1) and equal(num(t, x=pi/4), -1) and equal(num(t, x=3*pi/4), 3)); per = lambda f, T_: all(equal(f(x + T_), f(x)) for x in (.1, .7, 1.9, 2.3)); g = lambda x: sin(6*x) + cos(10*x); choose(2, 6, lambda t: per(g, num(t)) and num(t) < 6); ok(not any(per(g, pi/k) for k in range(2, 13)), "T2 Q6")
    choose(2, 9, lambda t: all(equal(num(t, x=x), (sin(5*x) + sin(x))/(cos(5*x) + cos(x))) for x in (.2, 1.3))); choose(2, 10, lambda t: equal(num(t, C=pi - 1.9), cos(.8)*cos(1.1) - sin(.8)*sin(1.1) + cos(pi - 1.9)))
    choose(3, 1, lambda t: all(equal(num(t, x=x), sqrt((1 - cos(x))/(1 + cos(x)))) for x in (3.3, 4, 4.6))); is_(3, 9, round(sum(abs(sin(2*pi*(i + .5)/600000)) > .5 for i in range(600000))*2*pi/600000, 4) and 4*pi/3); ok(abs(sum(abs(sin(2*pi*(i + .5)/6000)) > .5 for i in range(6000))*2*pi/6000 - 4*pi/3) < 1e-2, "T3 Q9")
    def full(t, f): z = zeros(f, .01, 6.28); p = printed(t, .01, 6.28); return len(z) == len(p) and all(abs(a - b) < 1e-4 for a, b in zip(z, p))
    choose(3, 10, lambda t: full(t, lambda x: T(x) + CT(x) - 4)); choose(4, 3, lambda t: all(abs(sin(x) + cos(x) - sqrt(2)*cos(3*x)) < 1e-9 for x in printed(t, -7, 7)))
    truth = {"f\\left(x +": per(f, pi/2), "f\\left(\\frac": all(equal(f(pi/2 - x), f(x)) for x in (.2, 2, 3.3)), "$1 \\le": equal(rng(f)[0], 1, 1e-6) and equal(rng(f)[1], sqrt(2), 1e-6), "The smallest": not per(f, pi/2)}; choose(4, 5, lambda t: next(v for k, v in truth.items() if k in t))


def all_checks():
    opened, n = page()
    if "--open" in sys.argv: print("\n".join(f"{a} :: {b}" for a, b in opened))
    ok(len(opened) == OPEN, f"{len(opened)} open equations, expected {OPEN}: read them with --open"); answers(); facts(); tests(TESTS); return n


def plant():
    """All planted errors are tried in parallel, so that it takes seconds."""
    from concurrent.futures import ProcessPoolExecutor
    n = 8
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
    def one(c, n0): o = []; run(f"${c}$", "", o); ok(len(o) == n0, "open")
    for where, t in pieces():
        for c in chains(t):
            o = []; run(f"${c}$", "", o)
            s = cut(c)
            if o or len(s) < 3 or r"\approx" in c: continue
            try: ev(s[-1]); ev(s[-3])
            except BAD: continue
            off = len(c) - len(s[-1])
            for z in re.finditer(r"(?<![\d_^{.])\d+(?!\.)", s[-1]): attempt(f"{where}: {c} at {z.start()}", one, up(c, re.compile(r"\d+").match(c, off + z.start())), 0)
    B, W = blocks(), wants()
    for h in W:
        for k, want in W[h].items():
            line = answer_line(B[h][k])
            for z in re.finditer(r"(?<![\d_^{])\d+", line): attempt(f"{h} Q{k}: {line}", compare, up(line, z), want, "planted")
    for k, f in SOLVE.items():
        line = answer_line(B["J"][k])
        for z in re.finditer(r"\d+", line): attempt(f"J Q{k}: {line}", solved, up(line, z), f, "planted")
    for l in range(4):
        for n in range(10):
            Q = json.loads(json.dumps(TESTS)); q = Q[l]["q"][n]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, Q)
    return tried, bad


if __name__ == "__main__":
    random.seed(11); n = all_checks(); print(f"class11_math_3: {checks} checks passed ({n} equal pairs read from the page)")
    if "--plant" in sys.argv: plant()
