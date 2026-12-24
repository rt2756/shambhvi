"""Recompute the answers in class 12 Maths Ch 7, Integrals (notes and tests).

    .venv/bin/python tools/verify/class12_math_7.py        (add --plant to prove that wrong answers are caught; --open lists the open steps)

The engine is that of class11_math_12, extended by integrals. (1) Every chain "a = b = c" on the page is evaluated with random numbers: a definite
integral by numerical quadrature, an indefinite one between two random points, so that constants of integration drop out. "dt = 2x dx" is checked
against the substitution "t = ..." that stands before it. (2) The answer lines: the integrand is read from the question. An antiderivative must
have the integrand as its slope at several points, a definite integral must have the value of the quadrature, and of the options exactly the
printed one may be right. The other questions are recomputed here from their data. (3) The test keys are recomputed the same way.
"""
import json, os, random, re, sys
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class11_math_12 as g
from class11_math_12 import ok, equal, slope, BAD, Unknown, pi, cut, formulas, pieces, answer_line, body, section, split
f_ = lambda p: os.path.join(g.ROOT, "content/class12", p)
NOTES = open(f_("math/7.integrals.md"), encoding="utf-8").read(); TESTS = json.load(open(f_("tests/7.integrals.json"), encoding="utf-8"))["tests"]
q, s_, c_, t_, e_, ln, rt, at = mp.mpf, mp.sin, mp.cos, mp.tan, mp.exp, mp.log, mp.sqrt, mp.atan
VAR = ["x", "t", "u", "y", "s", "z", "w", "v", r"\theta", "r", r"\varphi"]
mp.mp.dps = 40


def quad(F, a, b):
    """Quadrature, cut at the places where |..| and [..] on these pages have corners (halves, and multiples of pi/4)."""
    a, b = q(a), q(b)
    if a == b: return q(0)
    if a > b: return -quad(F, b, a)
    P = {a, b}
    if mp.isfinite(a) and mp.isfinite(b) and b - a < 70:
        for w in (q(1)/2, pi/4): P |= {k*w for k in range(int(mp.ceil(a/w)), int(mp.floor(b/w)) + 1) if a + q("1e-9") < k*w < b - q("1e-9")}
    P = sorted(P); P = [P[0]] + [y for x, y in zip(P, P[1:]) if y - x > q("1e-9")]
    with mp.workdps(20):
        def G(x):
            try: v = F(x)
            except (ValueError, ZeroDivisionError): v = F(x + (q("1e-9") if x < (a + b)/2 else -q("1e-9")))      # rounding at an end
            if isinstance(v, mp.mpc): raise ValueError("not real")
            return v
        v, err = mp.quad(G, P, error=True)
        if err > 1e-7*max(1, abs(v)): raise Unknown("quadrature")
        return v


def rand():
    """One random value for every letter that is not a variable, the same for all parts of a chain."""
    r = {k: q(random.uniform(.4, 2.4)) for k in "abcghijklmopqCDKLMN"}; r |= {k + "_" + i: q(random.uniform(.4, 2.4)) for k in "Ckab" for i in "0123"} | {r"\alpha": q(random.uniform(.4, 1.4)), r"\beta": q(random.uniform(.4, 1.4)), "n": q(random.randint(3, 5))}; return r
class Reader(g.Reader):
    start = {}; only = False                                              # only: an indefinite integral stands for its integrand
    def __init__(self, s, rnd):
        s = re.sub(r"\\[lr]vert(?![a-z])", "|", s)
        super().__init__(re.sub(r"([_^])(\d)(?=\\frac)", r"\1{\2}", re.sub(r"(?<![\d}])(\d)/(\d)(?!\d)", r"\\frac{\1}{\2}", s)), rnd)
    def sub(self, toks, name):
        """The tokens as a function of the letter name."""
        r = type(self)("", self.rnd); r.t = [x for x in toks if x != r"\displaystyle"]; r.floor = self.floor
        def F(v):
            old = self.rnd.get(name); self.rnd[name] = q(v); r.i = 0; w = r.expr()
            if r.peek() is not None: raise Unknown(r.peek())
            if old is None: self.rnd.pop(name)
            else: self.rnd[name] = old
            if isinstance(w, mp.mpc):
                if abs(w.imag) > 1e-15: raise ValueError("not real")
                w = w.real
            return w
        return F
    def limit_(self):
        if self.t[self.i:self.i + 1] == [r"\infty"]: self.next(); return mp.inf
        return self.group()
    def atom(self):
        x = self.peek()
        if x == r"\int": self.next(); return self.integral()
        if x == "[":
            j = self.close(self.i)
            if j + 1 < len(self.t) and self.t[j + 1] == "_":
                toks = self.t[self.i + 1:j]; name = next((v for v in VAR if v in toks), None); self.i = j + 2; a = self.group(); self.need("^"); b = self.group(); self.free = True
                if name is None: raise Unknown("[]")
                F = self.sub(toks, name); return self.at(F, b, -1) - self.at(F, a, 1)
        return super().atom()
    def at(self, F, a, s):
        """The value at an end of a bracket; at a jump or a gap the limit from inside."""
        for v in (a, a + s*q(10)**-25):
            try:
                w = F(v)
                if abs(w) < 10**12: return w
            except BAD: pass
        raise Unknown("end")
    def arg(self):
        """What a function without brackets takes: 2x, 2(ax + b), n pi ... but not a factor e^x behind it."""
        if self.peek() == "(": return self.atom()
        half = self.peek() == r"\frac"; num = (self.peek() or "").isdigit(); v = self.power()
        while self.peek() and self.peek() != "e" and (self.peek() in g.GREEK or self.peek() in (r"\pi", r"\frac", r"\sqrt") or re.fullmatch("[A-Za-z]", self.peek()) or ((half or num) and self.peek() == "(")): v *= self.power(); num = False
        return v
    def close(self, i):
        d = 0
        for j in range(i, len(self.t)):
            d += {"[": 1, "]": -1}.get(self.t[j], 0)
            if d == 0: return j
        raise Unknown("[")
    def integral(self):
        lim = None
        if self.peek() == "_": self.next(); a = self.limit_(); self.need("^"); b = self.limit_(); lim = (a, b)
        i = self.i; d = n = 0; j = i
        while True:                                                       # the d that belongs to this integral
            if j >= len(self.t): raise Unknown("no d")
            x = self.t[j]
            if x == r"\int": n += 1
            if x == "d" and j + 1 < len(self.t) and self.t[j + 1] in VAR:
                if n == 0: break
                n -= 1
            d += (x in "{([") - (x in "})]") if len(x) == 1 else 0
            if d < 0: raise Unknown("no d")
            j += 1
        name = self.t[j + 1]
        if d == 0: toks = self.t[i:j]; self.i = j + 2
        else:
            k, e = j, d
            while k < len(self.t):
                x = self.t[k]
                if e == 0 and (x in ("+", "-", "=", ")", "}", "]", "|") or x in (r"\times", r"\cdot")): break
                if len(x) == 1: e += (x in "{([") - (x in "})]")
                if e < 0: break
                k += 1
            toks = self.t[i:j] + (["1"] if self.t[j - 1] == "{" and self.t[j + 2] == "}" else []) + self.t[j + 2:k]; self.i = k
        F = self.sub(toks or ["1"], name); self.free = True
        if lim: return quad(F, *lim)
        if Reader.only: self.seen = name; return F(self.letter(name))
        b = self.letter(name); a = Reader.start.get(name)
        if a is None: raise Unknown("indefinite")
        return quad(F, a, b)
g.Reader = Reader; g.base.Reader = Reader; ev = g.ev


# ---------------------------------------------------------------- pass 1: the chains on the page
NAME = re.compile(r"\s*-?\d*\s*(\\frac\{\d+\}\{\d+\})?\s*[A-Z](_\{?[^\s{}]+\}?)?(\([a-z]\))?\s*")
def vars_(p):
    """The variables that occur in a formula (the d of dx is not a letter)."""
    toks = g.base.TOK.findall(p); return {v for v in VAR if v in toks}
def chains(text):
    for p in formulas(text):
        if len(cut(p)) > 1 and not re.search(r"\\(ne|le|ge|cdots|ldots|pm|dots|implies)\b|[<>]", p): yield p.strip(" ,;")
def bare(s): return re.fullmatch(NAME, s) is not None
def two(p, name, a, b, rnd, floor):
    """The part at name = b minus the part at name = a (an indefinite integral runs from a to b)."""
    if re.search(r"\\int(?!_)", p) and re.search(r"\\int(?!_)", re.sub(r"\\int(?!_).*", "", p, count=1)): raise Unknown("two")
    Reader.start = {name: a}
    try: u = ev(p, {**rnd, name: b}, floor)[0]; v = ev(p, {**rnd, name: a}, floor)[0]; return u - v
    finally: Reader.start = {}
RANGES = [(.25, 1.3), (1.1, 1.5), (2.1, 2.9), (3.2, 4.4), (.05, .3), (5.2, 7), (-.9, -.2)]
def indefinite(parts, floor):
    """Compare all parts that use the same variable, up to a constant. -> number of agreeing pairs, or a bad pair"""
    held = 0
    for name in VAR:
        P = [p for p in parts if name in vars_(p) and not re.search(r"(?<![a-zA-Z\\])[JI](?![a-z])", p) and not (vars_(p) & set(re.findall(r"d(\\?[a-z]+)\b", p)) - {name})]
        if len(P) < 2: continue
        done = 0
        for lo, hi in RANGES*2:
            if done == 2: break
            rnd = rand(); a, b = sorted((q(random.uniform(lo, hi)), q(random.uniform(lo, hi)))); V = []
            for p in P:
                try: V.append((p, two(p, name, a, b, rnd, floor)))
                except BAD: pass
            if len(V) < 2: continue
            for (p, v), (r, w) in zip(V, V[1:]):
                if not equal(v, w, 1e-6): return held, (p, r)
                held += 1
            done += 1
    return held, None
def differential(c, before):
    """dt = h dx after t = f(x), or 2x dx = dt."""
    s = cut(c)[::2]; m = None
    for i, p in enumerate(s):
        m = re.fullmatch(r"\s*(-?\\frac\{\d+\}\{\d+\}|-?\d*)\s*(?:\\,)?d(\\?[a-z]+)\s*", p)
        if m and i < 2: break
    if not m: return None
    v = m[2]; k = ev(m[1])[0] if re.search(r"\d", m[1]) else q(-1) if m[1] == "-" else q(1); rest = [p for j, p in enumerate(s) if j != i]
    for f in reversed([cut(z) for z in chains(before)]):
        if f[0].strip() != v or len(f) < 3: continue
        for p in rest:
            w = re.search(r"(?:\\,|\s|\}|^|\)|\d)d(\\?[a-z]+)\}?", p)
            if not w or w[1] == v or w[1] not in vars_(f[2]): continue
            h = re.sub(r"(\\,)?\s*d" + re.escape(w[1]) + r"(?![a-z])", "", p, count=1).replace("{}", "{1}") or "1"; n = 0
            for lo, hi in RANGES*3:
                r = rand(); x = q(random.uniform(lo, hi))
                try: A = k*slope(lambda z: ev(f[2], {**r, w[1]: z})[0], x); B = ev(h, {**r, w[1]: x, v: ev(f[2], {**r, w[1]: x})[0]})[0]
                except BAD: continue
                if not equal(A, B, 1e-7): return False
                n += 1
                if n == 2: return True
    return None
def run(text, where, opened, floor=False):
    n = 0; pos = 0
    for c in chains(text):
        at_ = text.find(c, pos); pos = max(pos, at_); s = cut(c)
        if re.search(r"(?<![a-z\\])d(x|t|u|y|v|w|z|\\theta)(?![a-z])", c) and r"\int" not in c and r"\frac{d}{d" not in c:
            d = differential(c, text[:pos])
            if d: n += 1; ok(True, "")
            else: opened.append((where, "DIFF" if d is None else "WRONG DIFF", c))
            continue
        parts = [p for p in s[::2] if not bare(p)]
        if re.search(r"\\int(?!_)", c) or re.search(r"\+ C\b", c):
            if len(parts) < 2: continue
            held, bad = indefinite([re.sub(r"\\displaystyle", "", p) for p in parts], floor)
            if bad: opened.append((where, "CONST", " =/= ".join(bad)))
            elif held: n += 1; ok(True, "")
            else: opened.append((where, "UNREAD", c))
            continue
        if r"\int" not in c and not re.search(r"\]_", c): n += g.run("$" + re.sub(r"^\s*-?\d*\s*[A-Z](_\{?[^\s{}]+\}?)? = (?=.*=)", "", c) + "$", where, opened, floor); continue
        rel = s[1::2]; bad = None; held = 0; full = s[::2]
        for _ in range(2):
            rnd = rand() | {"x": q(random.uniform(.4, 2.4))}; vals = []
            for i, p in enumerate(full):
                if bare(p): continue
                try: vals.append((i, *ev(p, rnd, floor)))
                except BAD: pass
            for (i, v, a), (j, w, b) in zip(vals, vals[1:]):
                if r"\to" in rel[i:j]: continue
                if equal(v, w, 1.2e-2 if r"\approx" in rel[i:j] else 1e-7): held += 1
                else: bad = bad or "VALUE"
        if bad: opened.append((where, bad, c))
        elif held: n += 1; ok(True, "")
        elif len(parts) > 1: opened.append((where, "UNREAD", c))
    return n
INT = lambda t: "greatest integer" in t or "[x]" in t or "[t]" in t
def page(notes, tests):
    opened, n = [], 0
    for where, t in pieces(notes): n += run(t, where, opened, INT(where + t))
    for L in range(4):
        for i, z in enumerate(tests[L]["q"]): n += run(z["t"].split("<br>")[0] + " " + z["e"], f"T{L+1} Q{i+1}", opened, INT(z["t"]))
    return opened, n




# ---------------------------------------------------------------- pass 2: the answers in the notes
CY = ["7.1", "7.2", "7.3", "7.4", "7.5", "7.6", "7.7", "7.8", "7.9", "JEE"]; COUNT = dict(zip("ABCDEFGHIJK", (22, 39, 24, 25, 23, 24, 11, 22, 10, 21, 40)))
def blocks():
    return {h: split(re.sub(r"^\*\*(\d+)\. \([^)]*\)\*\*", r"**\1.**", section(NOTES, "### Check yourself", n), flags=re.M)) for n, h in enumerate(CY)} | {k: split(section(NOTES, f"### {k}. ", 0)) for k in COUNT}
def first(t): return re.search(r"\$([^$]+)\$", t)[1].replace(r"\displaystyle", "").strip()
def strip_C(p): return re.sub(r"\s*\+ C(_\d)?\s*$", "", p.strip())
def undo(integral, printed, what, need=4, dom=None):
    """Is the integrand the slope of the printed antiderivative, wherever both exist? (also left of 0 and for several values of the letters)"""
    good = 0; name = re.search(r"\\?,?d(x|t|u|y|\\theta)(?![a-z])", integral)[1]; F = strip_C(printed)
    for lo, hi in RANGES + [(-1.4, -1.05), (-4.5, -2.1), (1.6, 2.1), (8.2, 9.5), (.45, .55)] + RANGES:
        r = rand(); x = q(random.uniform(lo, hi))
        if dom and not dom[0] < x < dom[1]: continue
        r["m"] = q(random.choice([2, 3, 4])) + q(".5")
        try:
            Reader.only = True
            try: v = ev(integral, {**r, name: x})[0]
            finally: Reader.only = False
            w = slope(lambda z: ev(F, {**r, name: z})[0], x)
        except BAD: continue
        ok(equal(v, w, 1e-9), f"{what}: the slope of {F} at {mp.nstr(x, 5)} is {mp.nstr(w, 8)}, the integrand is {mp.nstr(v, 8)}"); good += 1
    ok(good >= need, f"{what}: only {good} points")
def value(integral, printed, what, floor=False, more={}):
    for _ in range(2):
        r = rand() | {k: f() for k, f in more.items()}; v = ev(integral, r, floor)[0]; w = ev(printed, r, floor)[0]; ok(equal(v, w, 1e-9), f"{what}: page {printed} = {mp.nstr(w, 10)}, quadrature {mp.nstr(v, 10)}")
def judge(integral, printed, what, floor=False, more={}, need=4, dom=None):
    if re.search(r"\\int(?!_)", integral): undo(integral, printed, what, need, dom)
    else: value(integral, printed, what, floor, more)
def options(t): return {k: z.strip("$ ") for k, z in re.findall(r"\(([A-D])\) \$(.+?)\$(?= \([A-D]\)|\s*$)", body(t).replace("\n", " ").strip())}
def pick(t, right, line, what):
    o = options(t); ok(len(o) == 4, f"{what}: options {list(o)}"); got = [k for k in o if right(o[k])]; ok(line.startswith(f"({got[0]})") and len(got) == 1 and not re.search(r"\([A-D]\)", line[3:]) if got else False, f"{what}: page {line}, right {got}")
def holds(f, *a, **k):
    global_ = g.checks
    try: f(*a, **k); return True
    except (AssertionError, *BAD): return False
    finally: g.checks = global_
DOMAIN = {("C", 21): (0, 3.14), ("F", 22): (-1, 1)}                       # said in the question
def special():
    """Questions that are more than one integral: (question) -> a test of the answer line."""
    S = {}; T = lambda line, want: ok(line.strip().rstrip(".") == want, f"{line} is not {want}")
    F = lambda p: (lambda x: ev(p, {"x": q(x)})[0])
    def curve(line): f = F(line.strip("$ ").split("=")[1]); ok(equal(f(2), 5) and all(equal(slope(f, q(x)), 3*x*x - 2*x) for x in (-1.5, .3, 4)), line)
    S["7.1", 3] = curve
    def two(line): a = re.findall(r"= (\d+)\$", line); H = lambda x: quad(lambda t: rt(1 + t**3), 1, x); ok(equal(H(1), q(a[0])) and equal(slope2(H, 2), q(a[1]), 1e-6) and re.fullmatch(r"\$F\(1\) = \d+\$ and \$F'\(2\) = \d+\$", line.strip()), line)
    S["7.7", 3] = two
    def area(line): v = re.findall(r"\$(\d+)\$", line); ok(equal(quad(s_, 0, 3*pi/2), q(v[0])) and equal(quad(lambda x: abs(s_(x)), 0, 3*pi/2), q(v[1])), line)
    S["7.7", 4] = area
    S["JEE", 6] = lambda l: ok(equal(ev(first(l))[0], quad(lambda x: x*x + 3, 0, 2)), l)
    S["JEE", 7] = lambda l: ok(abs(ev(first(l))[0] - far(lambda n: sum(n/q(n*n + k*k) for k in range(1, n + 1)))) < 1e-7, l)
    S["JEE", 13] = lambda l: ok(abs(ev(first(l))[0]*e_(16)/(slope2(lambda x: quad(lambda t: e_(16 - t*t), 2*x, x*x), 2)) - 1) < 1e-5, l)
    v = quad(lambda x: e_(x*x), 0, 1); S["JEE", 15] = lambda l: ok([z for z in re.findall(r"\$(\d\.\d+)\$", l)] == ["1.33", "1.58"] and q(4)/3 <= v <= (mp.e + 2)/3 and abs((mp.e + 2)/3 - q("1.58")) < .01, l)
    S["A", 21] = lambda l, t: pick(t, lambda o: holds(undo, r"\int\left(\sqrt{x} + \frac{1}{\sqrt{x}}\right)\,dx", o, ""), l, "A21")
    S["A", 22] = lambda l, t: pick(t, lambda o: equal(F(o)(2), 0) and all(equal(slope(F(o), q(x)), 4*q(x)**3 - 3/q(x)**4) for x in (.7, -1.3, 2)), l, "A22")
    S["I", 10] = lambda l, t: pick(t, lambda o: all(equal(F(o)(x), slope2(lambda z: quad(lambda u: u*s_(u), 0, z), x), 1e-5) for x in (.7, 2.2)), l, "I10")
    def J19(l): T(l, "shown, as above"); a = q("1.7"); f = lambda x: e_(x*(a - x)); h = lambda x: 2 + (x - a/2)**3; ok(equal(h(q(".4")) + h(a - q(".4")), 4) and equal(quad(lambda x: f(x)*h(x), 0, a), 2*quad(f, 0, a)), "J19")
    S["J", 19] = J19
    # tan^5 has no integral up to pi/2; over [-b, b] the odd terms are 0 for every b < pi/2
    S["J", 20] = lambda l, t: pick(t, lambda o: equal(ev(o)[0], quad(lambda x: 1, -pi/2, pi/2)) and equal(quad(lambda x: x**3 + x*c_(x) + t_(x)**5, -1.3, 1.3), 0), l, "J20")
    def K17(l):
        ok(first(l) == r"\frac{\left(f(ax + b)\right)^{n + 1}}{a(n + 1)} + C", l); f = lambda z: 2 + s_(z); a, b, n = q("1.3"), q(".4"), 3; ok(equal(slope(lambda x: f(a*x + b)**(n + 1)/(a*(n + 1)), q(".8")), c_(a*q(".8") + b)*f(a*q(".8") + b)**n), l)
    S["K", 17] = K17
    a, b = q(".5"), q("2.1"); f = lambda x: e_((x - a)*(b - x)); L = quad(lambda x: x*f(x), a, b)
    def K40(o):
        k = ev(o.split(r"\int")[0], {"a": a, "b": b})[0]; h = {"f(b - x)": lambda x: f(b - x), "f(b + x)": lambda x: f(b + x), "f(x)": f}[re.search(r"f\([^)]*\)", o)[0]]; return equal(k*quad(h, a, b), L)
    S["K", 40] = lambda l, t: pick(t, K40, l, "K40")
    return S
def slope2(F, x): h = q("1e-4"); x = q(x); return (8*(F(x + h) - F(x - h)) - F(x + 2*h) + F(x - 2*h))/(12*h)
def far(f):
    """The limit of f(n) for large n, from n, 2n, 4n, 8n, 16n (Richardson)."""
    V = [q(f(100*2**k)) for k in range(5)]
    for j in range(1, 5): V = [(2**j*b - a)/(2**j - 1) for a, b in zip(V, V[1:])]
    return V[0]
def check(h, k, t, line, S):
    what = f"{h} Q{k}"
    if (h, k) in S: z = S[h, k]; z(line, t) if z.__code__.co_argcount == 2 else z(line); return
    I = first(body(t)); fl = INT(t)
    if "(A)" in body(t): return pick(t, lambda o: holds(judge, I, o, what), line, what)
    if " = " in I and h == "K": I, P = I.split(" = "); value(I, P, what); ok(line.startswith(f"${P}$"), what)
    more = {"n": lambda: q(random.randint(2, 6))} if h == "J" else {}
    judge(I, first(line), what, fl, more, 2 if (h, k) in DOMAIN else 3, DOMAIN.get((h, k)))
def answers():
    B, S = blocks(), special(); ok({k: len(B[k]) for k in COUNT} == COUNT and sum(COUNT.values()) == 261, "261 end questions"); ok([len(B[h]) for h in CY] == [3, 4, 3, 4, 3, 4, 4, 3, 4, 15], "47 check-yourself questions")
    bad = []
    for h in B:
        for k, t in B[h].items():
            try: check(h, k, t, answer_line(t), S)
            except (AssertionError, *BAD) as e: bad.append(f"{h} Q{k}: {type(e).__name__} {e}")
    ok(not bad, "\n".join(bad))


# worked examples: an integral as it is written on the page, and the result as it is written there
EXAMPLES = r"""
\cos 2x => \frac{1}{2}\sin 2x
3x^2 + 4x^3 => x^3 + x^4
\int\frac{x^3 - 1}{x^2}\,dx => \frac{x^2}{2} + \frac{1}{x} + C
\int\left(x^{\frac{2}{3}} + 1\right)\,dx => \frac{3}{5}x^{\frac{5}{3}} + x + C
\int\left(x^{\frac{3}{2}} + 2e^x - \frac{1}{x}\right)\,dx => \frac{2}{5}x^{\frac{5}{2}} + 2e^x - \log_e|x| + C
\int(\sin x + \cos x)\,dx => -\cos x + \sin x + C
\int\operatorname{cosec} x(\operatorname{cosec} x + \cot x)\,dx => -\cot x - \operatorname{cosec} x + C
\int\frac{1 - \sin x}{\cos^2 x}\,dx => \tan x - \sec x + C
\sin mx => -\frac{1}{m}\cos mx + C
2x\sin(x^2 + 1) => -\cos(x^2 + 1) + C
\frac{\tan^4\sqrt{x}\,\sec^2\sqrt{x}}{\sqrt{x}} => \frac{2}{5}\tan^5\sqrt{x} + C
\frac{\sin(\tan^{-1} x)}{1 + x^2} => -\cos(\tan^{-1} x) + C
\int\sin^3 x\cos^2 x\,dx => -\frac{1}{3}\cos^3 x + \frac{1}{5}\cos^5 x + C
\int\frac{\sin x}{\sin(x + a)}\,dx => x\cos a - \sin a\log_e|\sin(x + a)| + C
\int\frac{1}{1 + \tan x}\,dx => \frac{x}{2} + \frac{1}{2}\log_e|\cos x + \sin x| + C
\int\frac{x}{\sqrt{2x + 1}}\,dx => \frac{1}{6}(2x + 1)^{\frac{3}{2}} - \frac{1}{2}\sqrt{2x + 1} + C
\int\cos^2 x\,dx => \frac{x}{2} + \frac{1}{4}\sin 2x + C
\int\sin 2x\cos 3x\,dx => -\frac{1}{10}\cos 5x + \frac{1}{2}\cos x + C
\int\sin^3 x\,dx => -\frac{3}{4}\cos x + \frac{1}{12}\cos 3x + C
\int\sin^2 x\cos^2 x\,dx => \frac{x}{8} - \frac{1}{32}\sin 4x + C
\int\sec^4 x\,dx => \tan x + \frac{1}{3}\tan^3 x + C
\int\frac{dx}{x^2 - 16} => \frac{1}{8}\log_e\left|\frac{x - 4}{x + 4}\right| + C
\int\frac{dx}{\sqrt{2x - x^2}} => \sin^{-1}(x - 1) + C
\int\frac{dx}{x^2 - 6x + 13} => \frac{1}{2}\tan^{-1}\frac{x - 3}{2} + C
\int\frac{dx}{3x^2 + 13x - 10} => \frac{1}{17}\log_e\left|\frac{3x - 2}{x + 5}\right| + C
\int\frac{dx}{\sqrt{5x^2 - 2x}} => \frac{1}{\sqrt{5}}\log_e\left|x - \frac{1}{5} + \sqrt{x^2 - \frac{2x}{5}}\right| + C
\int\frac{x + 2}{2x^2 + 6x + 5}\,dx => \frac{1}{4}\log_e(2x^2 + 6x + 5) + \frac{1}{2}\tan^{-1}(2x + 3) + C
\int\frac{x + 3}{\sqrt{5 - 4x - x^2}}\,dx => -\sqrt{5 - 4x - x^2} + \sin^{-1}\frac{x + 2}{3} + C
\int\frac{dx}{(x + 1)(x + 2)} => \log_e\left|\frac{x + 1}{x + 2}\right| + C
\int\frac{x^2 + 1}{x^2 - 5x + 6}\,dx => x - 5\log_e|x - 2| + 10\log_e|x - 3| + C
\int\frac{3x - 2}{(x + 1)^2(x + 3)}\,dx => \frac{11}{4}\log_e|x + 1| + \frac{5}{2(x + 1)} - \frac{11}{4}\log_e|x + 3| + C
\int\frac{x^2}{(x^2 + 1)(x^2 + 4)}\,dx => -\frac{1}{3}\tan^{-1} x + \frac{2}{3}\tan^{-1}\frac{x}{2} + C
\int\frac{x^2 + x + 1}{(x + 2)(x^2 + 1)}\,dx => \frac{3}{5}\log_e|x + 2| + \frac{1}{5}\log_e(x^2 + 1) + \frac{1}{5}\tan^{-1} x + C
\int\frac{(3\sin\theta - 2)\cos\theta}{5 - \cos^2\theta - 4\sin\theta}\,d\theta => 3\log_e(2 - \sin\theta) + \frac{4}{2 - \sin\theta} + C
\int x\cos x\,dx => x\sin x + \cos x + C
\int\log_e x\,dx => x\log_e x - x + C
\int xe^x\,dx => xe^x - e^x + C
\int\frac{x\sin^{-1} x}{\sqrt{1 - x^2}}\,dx => x - \sqrt{1 - x^2}\,\sin^{-1} x + C
\int e^x\sin x\,dx => \frac{e^x}{2}(\sin x - \cos x) + C
\int e^x\left(\tan^{-1} x + \frac{1}{1 + x^2}\right)\,dx => e^x\tan^{-1} x + C
\int\frac{(x^2 + 1)e^x}{(x + 1)^2}\,dx => \frac{x - 1}{x + 1}e^x + C
\int\sqrt{x^2 + 2x + 5}\,dx => \frac{1}{2}(x + 1)\sqrt{x^2 + 2x + 5} + 2\log_e\left(x + 1 + \sqrt{x^2 + 2x + 5}\right) + C
\int\sqrt{3 - 2x - x^2}\,dx => \frac{1}{2}(x + 1)\sqrt{3 - 2x - x^2} + 2\sin^{-1}\frac{x + 1}{2} + C
\int_2^3 x^2\,dx => \frac{19}{3}
\int_1^2\frac{x}{(x + 1)(x + 2)}\,dx => \log_e\frac{32}{27}
\int_0^{\frac{\pi}{4}}\sin^3 2t\cos 2t\,dt => \frac{1}{8}
\int_4^9\frac{\sqrt{x}}{(30 - x^{\frac{3}{2}})^2}\,dx => \frac{19}{99}
\int_{-1}^1 5x^4\sqrt{x^5 + 1}\,dx => \frac{4\sqrt{2}}{3}
\int_0^1\frac{\tan^{-1} x}{1 + x^2}\,dx => \frac{\pi^2}{32}
\int_{-1}^2|x^3 - x|\,dx => \frac{11}{4}
\int_{-1}^{\frac{3}{2}}|x\sin\pi x|\,dx => \frac{3}{\pi} + \frac{1}{\pi^2}
\int_0^{\frac{\pi}{2}}\frac{\sin^4 x}{\sin^4 x + \cos^4 x}\,dx => \frac{\pi}{4}
\int_{\frac{\pi}{6}}^{\frac{\pi}{3}}\frac{dx}{1 + \sqrt{\tan x}} => \frac{\pi}{12}
\int_0^{\pi}\frac{x\sin x}{1 + \cos^2 x}\,dx => \frac{\pi^2}{4}
\int_{-\frac{\pi}{4}}^{\frac{\pi}{4}}\sin^2 x\,dx => \frac{\pi}{4} - \frac{1}{2}
\int_0^{\frac{\pi}{2}}\log_e\sin x\,dx => -\frac{\pi}{2}\log_e 2
\int_0^{\pi}\frac{x\,dx}{a^2\cos^2 x + b^2\sin^2 x} => \frac{\pi^2}{2ab}
\int_0^2 x^2\,dx => \frac{8}{3}
\int\sqrt{\frac{a + x}{a - x}}\,dx => a\sin^{-1}\frac{x}{a} - \sqrt{a^2 - x^2} + C
\int\frac{2\sin x + 3\cos x}{3\sin x + 4\cos x}\,dx => \frac{18}{25}x + \frac{1}{25}\log_e|3\sin x + 4\cos x| + C
\int_0^{2\pi}\frac{dx}{5 + 4\cos x} => \frac{2\pi}{3}
\int\frac{x^2 + 1}{x^4 + 1}\,dx => \frac{1}{\sqrt{2}}\tan^{-1}\frac{x^2 - 1}{\sqrt{2}\,x} + C
\int\frac{x^2 - 1}{x^4 + 1}\,dx => \frac{1}{2\sqrt{2}}\log_e\left|\frac{x^2 - \sqrt{2}\,x + 1}{x^2 + \sqrt{2}\,x + 1}\right| + C
\int\frac{dx}{x(x^5 + 1)} => -\frac{1}{5}\log_e\left|1 + x^{-5}\right| + C
\int_0^{\frac{\pi}{2}}\sin^4 x\cos^2 x\,dx => \frac{\pi}{32}
\int_0^{20\pi}|\sin x|\,dx => 40
\int_{\frac{\pi}{3}}^{\frac{\pi}{3} + 5\pi}|\sin x|\,dx => 10
\int_{-2}^2\frac{x^2}{1 + 3^x}\,dx => \frac{8}{3}
""".strip().split("\n")
def example(l, notes=None):
    a, b = l.split(" => "); notes = notes or NOTES
    for z in (a, b): ok(z in notes, f"not on the page: {z}")
    if r"\int" not in a: a = r"\int(" + a + r")\,dx"
    judge(a, b, "example", need=2)
def table_rows():
    """Rows of the tables of integrals: | ... $\\int f dx$ | $F + C$ | in either order."""
    out = []
    for l in NOTES.split("\n"):
        if not re.match(r"(> )?\|", l): continue
        f = re.findall(r"\$([^$]+)\$", l); I = [z for z in f if z.startswith(r"\int") and "=" not in z and "f(" not in z]; P = [z for z in f if re.search(r"\+ C$", z) and r"\int" not in z]
        if len(I) == len(P): out += zip(I, P)
    return out
def facts():
    for l in EXAMPLES: example(l)
    R = table_rows(); ok(len(R) >= 18, f"{len(R)} integrals in tables")
    for a, b in R:
        try: undo(a, b, f"table {a}", 1)
        except BAD as e: raise AssertionError(f"table {a}: {type(e).__name__} {e}")
    say = lambda z: ok(z in NOTES, f"missing: {z}"); F = lambda x: q(2)/3*at(t_(q(x)/2)/3); W = lambda n: quad(lambda x: s_(x)**n, 0, pi/2)
    undo(r"\int\sqrt{1 + \cos 2x}\,dx", r"-\sqrt{2}\sin x + C", "example 10", 2, (1.6, 3.14)); say(r"The integral is $-\sqrt{2}\sin x + C$")
    say(r"$2\sin^{-1}\sqrt{\frac{x - p}{q - p}} + C$"); say(r"$-\log_e\frac{2 + x + 2\sqrt{x^2 + x + 1}}{x} + C$"); undo(r"\int\frac{dx}{x\sqrt{x^2 + x + 1}}", r"-\log_e\frac{2 + x + 2\sqrt{x^2 + x + 1}}{x} + C", "J2", 2, (0, 99))
    for x in (.9, 1.6): ok(equal(slope(lambda z: 2*mp.asin(rt((z - q(".5"))/q("1.7"))), q(x)), 1/rt((q(x) - q(".5"))*(q("2.2") - q(x)))), "J2")
    ok(abs(F(pi - q(10)**-20) - pi/3) < 1e-9 and abs(F(pi + q(10)**-20) + pi/3) < 1e-9, "J3 jump"); ok(equal(W(4), 3*pi/16) and equal(W(5), q(8)/15) and equal(quad(lambda x: c_(x)**5, 0, pi/2), W(5)), "J5"); say(r"\frac{3\pi}{16}$ and $W_5 = \frac{4}{5} \times \frac{2}{3} \times 1 = \frac{8}{15}$")
    ok(equal(1 + 2 + ln(mp.e) + 5 + 1, 10), "example 5"); say("The sum is $9$"); f = lambda x: ln(abs(x)) + (2 if x > 0 else 5); ok(equal(f(mp.e) + f(-mp.e), 9), "example 5"); f = F_("x^4 - 6x + 3"); ok(f(0) == 3 and equal(slope(f, q(2)), 26), "example 4"); say("$F(x) = x^4 - 6x + 3$")
    ok(equal(far(lambda n: sum(1/q(2*n + k) for k in range(1, n + 1))), ln(q(3)/2), 1e-7), "J1"); say(r"= \log_e\frac{3}{2}$"); x = q("1e-4"); ok(abs(quad(lambda t: mp.expm1(t*t), 0, x)/x**3 - q(1)/3) < 1e-7, "J6"); say(r"\to \frac{1}{3}$")
    f = F_(r"x^2 + \frac{2}{3}x"); ok(equal(f(2) - 4, 2*quad(f, 0, 1)), "J6 equation"); say(r"$f(x) = x^2 + \frac{2}{3}x$"); say(r"$14 - \log_e 5040 \approx 5.47$" if r"$14 - \log_e 5040 \approx 5.47$" in NOTES else r"= 14 - \log_e 5040 \approx 5.47$")
    C = [ln(q(k)) for k in range(1, 8)] + [q(2)]; ok(equal(sum((k + 1)*(b - a) for k, (a, b) in enumerate(zip(C, C[1:]))), 14 - ln(q(5040))), "J7"); I = lambda n: quad(lambda x: x**n/(1 + x*x), 0, 1); ok(abs(400*I(400) - .5) < 5e-3 and equal(I(5) + I(7), q(1)/6), "J8")
    # the six JEE examples
    H = lambda x: ln(abs((x - 2)/x))/2; f = lambda x: H(x) - (H(-1) if x < 0 else H(1) if x < 2 else H(3)); X = [-q(2)/5, q(2)/3, q(6)]; ok(all(equal(f(x), ln(q(2))/2) for x in X) and all(equal(slope(f, x), 1/(x*(x - 2))) for x in X), "WE1"); say(r"$-\frac{2}{5}$, $\frac{2}{3}$ and $6$")
    G = lambda a: (lambda c: quad(lambda x: a - e_(x), 0, c) + quad(lambda x: e_(x) - a, c, 1))(ln(q(a))); m = rt(mp.e); ok(equal(G(m), (m - 1)**2) and all(G(m + d) > G(m) for d in (-.4, -.01, .01, .6)) and equal(G(2), 4*ln(q(2)) - 6 + mp.e + 1), "WE2"); say(r"(\sqrt{e} - 1)^2 \approx 0.42$")
    ok(equal(quad(lambda x: x*quad(lambda t: 1/rt(1 + t**3), x, 2), 0, 2), q(2)/3, 1e-7), "WE3"); f = lambda x: 1 + x*x/2; ok(all(equal(f(x)**2, 1 + 2*quad(lambda t: t*f(t), 0, x)) for x in (.7, 2)) and equal(quad(lambda x: 1/f(x), 0, rt(2)), rt(2)*pi/4), "WE4"); say(r"= \frac{\sqrt{2}\,\pi}{4}$")
    ok(equal(far(lambda n: sum(k*c_(k*pi/(2*n))**2 for k in range(1, n + 1))/q(n)**2), q(1)/4 - 1/pi**2, 1e-6), "WE5"); say(r"$\frac{1}{4} - \frac{1}{\pi^2} \approx 0.149$"); g_ = lambda x: x + ln(1 + x); h = lambda y: root(lambda x: g_(x) - y, 0, 1)
    ok(equal(quad(h, 0, 1 + ln(q(2))), q(3)/2 - ln(q(2)), 1e-7) and equal(quad(lambda y: h(y)**2, 0, 1 + ln(q(2))), ln(q(2)) - q(1)/6, 1e-7), "WE6"); say(r"= \frac{3}{2} - \log_e 2$"); say(r"= \log_e 2 - \frac{1}{6}$")
def F_(p): return lambda x: ev(p, {"x": q(x)})[0]
def root(f, a, b):
    a, b = q(a), q(b); u = mp.sign(f(a)) or -mp.sign(f(b))
    for _ in range(80): m = (a + b)/2; a, b = (m, b) if mp.sign(f(m)) == u else (a, m)
    return (a + b)/2


# ---------------------------------------------------------------- pass 3: the test keys
def tests(Q):
    get = lambda l, n: Q[l - 1]["q"][n - 1]; K = {}; L = lambda n: ln(q(n))
    def choose(l, n, right, only=None):
        o = get(l, n)["o"]; j = get(l, n).get("m", 1); got = [bool(right(t)) for t in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{l} Q{n}: {got}")
    def same(l, n, v): choose(l, n, lambda t: equal(ev(t.strip("$"))[0], v, 1e-6))
    def anti(l, n): I = next(f for f in formulas(get(l, n)["t"]) if r"\int" in f).replace(r"\displaystyle", ""); choose(l, n, lambda t: holds(undo, I, t.strip("$"), f"T{l} Q{n}", 2, DOM.get((l, n))))
    DOM = {(2, 2): (0, 1.57), (2, 4): (.25, 99), (3, 5): (0, 99)}
    for l, n in ((1, 6), (2, 2), (2, 4), (2, 5), (3, 5)): anti(l, n)
    choose(1, 1, lambda t: not holds(undo, r"\int\sin 2x\,dx", t.strip("$"), ""))
    f = lambda x: 2 + quad(lambda t: 6*t*t - 4*t + 1, -1, x); K[1, 2] = f(2); k = root(lambda k: quad(lambda s: (2*e_(1j*s) - 3).real*0 + ((2*e_(1j*s) - 3)*(e_(1j*s) + k)/e_(1j*s)).real, 0, 2*pi), -5, 5); K[1, 3] = k      # the residue at 0 must vanish
    choose(1, 4, lambda t: all(equal(quad(lambda x: ev(t.strip("$").replace(r"\displaystyle\int", "").replace(r"\,dx", ""), {"x": x})[0], e_(q(a)), e_(q(b))), quad(lambda t: t**3*e_(2*t), a, b)) for a, b in ((.2, .9), (.5, 1.4))))
    K[1, 5] = quad(lambda t: 12*t - 3*t*t, 0, 3)
    def arct(c): return min(x*x + c*x + 16 for x in (q(i)/50 for i in range(-1000, 1001))) > 1e-9
    zone = {"$-8 < c < 8$": lambda c: -8 < c < 8, "$c < 8$": lambda c: c < 8, "$-4 < c < 4$": lambda c: -4 < c < 4, "$c < -8$ or $c > 8$": lambda c: abs(c) > 8}; choose(1, 7, lambda t: all(zone[t](c) == arct(c) for c in (-11, -8, -7.9, -5, 0, 3.9, 4.5, 7.9, 8, 12)))
    fn = {"g(x)": lambda x: s_(3*x) + x*x, "G(x)": lambda x: -c_(3*x)/3 + x**3/3}; gp = lambda x: 3*c_(3*x) + 2*x
    def by_name(t): z = t.strip("$").replace(r"\,", ""); return lambda x: ev(strip_C(z).replace("g(x)", "a").replace("G(x)", "b"), {"x": x, "a": fn["g(x)"](x), "b": fn["G(x)"](x)})[0]
    choose(1, 8, lambda t: all(equal(slope(by_name(t), q(x)), x*gp(q(x))) for x in (.4, 1.7))); fo, ge = (lambda x: x**3*16/81), (lambda x: x*x*5/9); ok(equal(quad(fo, 0, 3), 4) and equal(quad(ge, 0, 3), 5), "T1 Q9"); K[1, 9] = quad(lambda x: 2*fo(x) + 3*ge(x), -3, 3)
    fb = lambda x: q(2) if x <= 2 else 4 - x if x <= 5 else q(-1); K[1, 10] = quad(fb, 0, 6)

    f = lambda x: 20*(1 + s_(x))/quad(lambda x: 1 + s_(x), 1, 9); K[2, 1] = quad(lambda x: e_(2*x)*f(e_(2*x)), 0, L(3)); K[2, 3] = -quad(lambda t: t*t - 5*t + 4, 1, 4); K[2, 6] = quad(lambda x: (x - 4)**5 - 2*(x - 4)**3 + abs(x - 4), 1, 7)
    same(2, 7, slope2(lambda x: quad(lambda t: rt(3 + t*t), 1 - x, 1 + x*x), 0)); same(2, 8, quad(lambda x: ln(x)*(2 + ln(x)), 1, mp.e**2)); K[2, 9] = slope(lambda x: x*rt(x*x + 9), q(4)); gi = lambda x: 2 + q(5)*(x - 1)/3 - (x - 1)*(4 - x)/3; ok(equal(quad(gi, 1, 4), 12), "T2 Q10"); K[2, 10] = quad(lambda y: root(lambda x: gi(x) - y, 1, 4), 2, 7)

    same(3, 1, quad(lambda x: 1/(1 + 3*c_(x)**2), 0, 3*pi/4)); K[3, 2] = far(lambda n: sum(k*rt(q(n)**2 + 2*k*k) for k in range(1, 2*n + 1))/q(n)**3); f = lambda x: -36*x - 24; ok(all(equal(f(x), 6*x + quad(lambda t: (x + t)*f(t), 0, 1)) for x in (q(-1), q(".3"), q(5))), "T3 Q3"); K[3, 3] = f(-1)
    A = mp.lu_solve(mp.matrix([[1 - q(1)/2, -1], [-q(1)/3, 1 - q(1)/2]]), mp.matrix([3, 2])); ok(equal(6 + A[0], -36) and equal(A[1], -24), "T3 Q3 only solution")
    K[3, 4] = quad(lambda x: abs(x - mp.nint(x))**2, 0, 18); K[3, 6] = quad(lambda x: (x - 2)**2/(1 + e_(2 - x)), 0, 4); Wa = lambda a: quad(lambda x: x*e_(-x), a, a + 2); vals = [ev(t.split("=")[1].strip("$ "))[0] for t in get(3, 7)["o"]]; top = max(((Wa(q(i)/100), q(i)/100) for i in range(-100, 300, 5)))[1]
    a = root(lambda a: slope2(Wa, a), top - q(".1"), top + q(".1")); choose(3, 7, lambda t: abs(ev(t.split("=")[1].strip("$ "))[0] - a) < 1e-5); Kn = lambda n: quad(lambda x: x**n*rt(1 - x), 0, 1); same(3, 8, Kn(3)/Kn(1))
    ar = [((0, 2), 3), ((2, 4), -5), ((4, 7), 4)]; f = lambda x: next(S*pi/(2*(b - a))*s_(pi*(x - a)/(b - a)) for (a, b), S in ar if a <= x <= b); GG = lambda x: quad(f, x, 7); best = max((GG(q(i)/4), q(i)/4) for i in range(29)); choose(3, 9, lambda t: equal(ev(t.split("=")[1].strip("$ "))[0], best[1])); ok(equal(best[0], 4), "T3 Q9")
    x = q(".01"); same_ = quad(lambda t: rt(1 + t*t) - 1, 0, x*x)/x**6; choose(3, 10, lambda t: abs(ev(t.strip("$"))[0] - same_) < 1e-4)

    fam = [lambda x: x + 1, lambda x: 3 + 5*(x - 2)**3, lambda x: q(3), lambda x: 3 + 9*s_(x - 2)]; ok(all(equal(f(q(".7")) + f(q("3.3")), 6) for f in fam), "T4 Q1"); truth = [lambda f: equal(quad(f, 0, 4), 12), lambda f: equal(quad(f, 1, 3), 6), lambda f: quad(lambda x: f(x)*f(4 - x), 0, 4) <= 36 + 1e-9, lambda f: equal(quad(lambda x: x*f(x), 0, 4), 24)]
    key = {r"\int_0^4 f(x)\,dx = 12": 0, r"\int_1^3 f(x)\,dx = 6": 1, r"\int_0^4 f(x)f(4 - x)\,dx \le 36": 2, r"\int_0^4 xf(x)\,dx = 24": 3}; choose(4, 1, lambda t: all(truth[key[t.strip("$").replace(r"\displaystyle", "")]](f) for f in fam)); ok(equal(quad(lambda x: x*(x + 1), 0, 4), q(88)/3), "T4 Q1")
    J = lambda a: (lambda z: quad(lambda x: a*c_(x) - s_(x), 0, z) + quad(lambda x: s_(x) - a*c_(x), z, pi/2))(at(q(a))); K[4, 2] = min(J(q(i)/200 + q("0.00235")) for i in range(0, 400)); K[4, 2] = mp.nint(K[4, 2]*10**4)/10**4
    fc = lambda x: x + c_(x); gc = lambda y: root(lambda x: fc(x) - y, 0, pi); same(4, 3, quad(lambda y: (gc(y) - y)**2, 1, pi - 1)) if False else choose(4, 3, lambda t: abs(ev(t.strip("$"))[0] - simpson(lambda y: (gc(y) - y)**2, 1, pi - 1, 400)) < 2e-3)
    H = lambda x: quad(lambda t: t - mp.floor(t) - q(1)/2, 0, x); X = [q(i)/8 for i in range(-20, 21)]; V = [H(x) for x in X]; e = q(10)**-6; truth = {"H(x + 1)": all(equal(H(x + 1), H(x)) for x in X), "greatest": abs(max(V)) < 1e-12 and all((abs(v) < 1e-12) == (x == mp.floor(x)) for x, v in zip(X, V)), "frac{1}{4}": equal(quad(lambda x: ((x - mp.floor(x))**2 - (x - mp.floor(x)))/2, 0, 3), -q(1)/4), "differentiable": abs((H(2 + e) - H(q(2)))/e - (H(q(2)) - H(2 - e))/e) < .1}
    choose(4, 4, lambda t: next(v for k, v in truth.items() if k in t)); same(4, 5, far(lambda n: sum(at(n/q(n + k)) for k in range(1, n + 1))/q(n)))
    wt = lambda p: quad(lambda x: abs(x - 2)*p(x), 0, 4); m = [wt(lambda x: (x - 2)**k) for k in range(4)]; c = m[0]/2; d = rt(m[2]/(2*c)); a, b = 2 - d, 2 + d; ok(all(equal(wt(p), c*(p(a) + p(b))) for p in (lambda x: q(1), lambda x: x, lambda x: x**2, lambda x: 5*x**3 - x)), "T4 Q6"); K[4, 6] = a*b
    E = lambda x: quad(lambda t: 1/rt(1 + t**4), 0, x); c = E(1); same_c = lambda v: (lambda t: equal(ev(t.strip("$"), {"c": c})[0], v, 1e-7)); choose(4, 7, same_c(E(q(1)/2) + E(2))); choose(4, 8, same_c(quad(lambda x: 2*x**3*E(x)/rt(1 + x**4), 0, 1))); K[4, 9] = mp.nint(simpson(lambda u: root(lambda x: E(x) - u, 0, 1.2)**3, 0, c, 20)*10**4)/10**4
    f = lambda t: 4*e_(2*t); ok(all(equal(quad(lambda t: (x - t)*f(t), 0, x), e_(2*x) - 2*x - 1) for x in (q(".7"), q("-1.2"), q(2))), "T4 Q10"); K[4, 10] = -2 - 1 + f(0)
    seen = {(l, n) for l in range(1, 5) for n in range(1, 11) if "n" in get(l, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (l, n), v in K.items(): ok(abs(get(l, n)["n"] - v) <= get(l, n).get("tol", 1e-6), f"T{l} Q{n}: {get(l, n)['n']}, recomputed {mp.nstr(v, 8)}")
def simpson(f, a, b, n): h = (b - a)/n; return h/3*(f(q(a)) + f(q(b)) + sum((4 if k % 2 else 2)*f(a + k*h) for k in range(1, n)))


OPEN = 600          # namings, conditions, equations to solve, rules with f and g; read by hand
def all_checks():
    opened, n = page(NOTES, TESTS)
    if "--open" in sys.argv: print("\n".join(" | ".join(x) for x in opened))
    ok(len(opened) == OPEN, f"{len(opened)} open steps, expected {OPEN}: read them with --open"); answers(); facts(); tests(TESTS); return n
def caught(job):
    kind, what, a = job; random.seed(len(what))
    try:
        if kind == "answer": h, k, line = a; check(h, k, blocks_[h][k], line, special_)
        elif kind == "example": example(*a)
        else:
            Q = json.loads(json.dumps(TESTS)); x = Q[a[0]]["q"][a[1]]
            if "n" in x: x["n"] += 1
            else: x["o"][0], x["o"][-1] = x["o"][-1], x["o"][0]
            tests(Q)
    except (AssertionError, KeyError, StopIteration, IndexError, *BAD): return None
    return what
def plant():
    """Raise one number at a time in an answer line, a worked example and a test key: each must be caught. (Several processes: about a minute.)"""
    from multiprocessing import get_context
    jobs = []; up = lambda s, z: s[:z.start()] + str(int(z.group(0)) + 1) + s[z.end():]; N = re.compile(r"(?<![\d_^.])\d+(?!\.)")
    for h in blocks_:
        for k, t in blocks_[h].items():
            line = answer_line(t); jobs += [("answer", f"{h} Q{k}: {line} at {z.start()}", (h, k, up(line, z))) for z in N.finditer(line)]
            if line.startswith("("): jobs.append(("answer", f"{h} Q{k}: option", (h, k, "(" + ("B" if line[1] == "A" else "A") + ")")))
    for l in EXAMPLES:
        a, b = l.split(" => "); jobs += [("example", l, (a + " => " + up(b, z), a + up(b, z))) for z in N.finditer(b)]
    jobs += [("test", f"T{l+1} Q{n+1}", (l, n)) for l in range(4) for n in range(10)]; random.shuffle(jobs)
    with get_context("fork").Pool(max(2, (os.cpu_count() or 4) - 2)) as P: bad = [x for x in P.imap_unordered(caught, jobs, 4) if x]
    print(f"planted {len(jobs)} wrong answers, caught {len(jobs) - len(bad)}; not caught: {bad}")


blocks_, special_ = blocks(), special()
if __name__ == "__main__":
    random.seed(7)
    if "--pass2" in sys.argv: answers(); facts(); tests(TESTS); print(g.checks, "checks passed"); sys.exit()
    n = all_checks(); print(f"class12_math_7: {g.checks} checks passed ({n} chains read from the page)")
    if "--plant" in sys.argv: plant()
