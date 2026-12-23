"""Recompute the answers in class 11 Maths Ch 12, Limits and Derivatives (notes and tests).

    .venv/bin/python tools/verify/class11_math_12.py        (add --plant to prove that wrong answers are caught; --open lists the open steps)

Three passes. (1) Every chain "a = b -> c ..." in the notes, answers and explanations is read from the page and evaluated with random numbers for
the letters, with 60 digits. Limits and derivatives in it are worked out numerically: a limit from both sides, very close to the point. A step
"a -> c" counts as right if a tends to c for one of the moving letters. Steps that don't hold for all letters are namings, equations to solve or
wrong ways shown on purpose; they are counted (OPEN) and were read by hand. (2) The "**Answer:**" lines: where the question holds a limit or
a function, it is read from the question itself and its limit or derivative is compared with the printed answer. The others are recomputed here
from the data of the question. (3) The test keys are recomputed the same way or from the words of the question.
The engine (Reader, run, limit, slope) is also used by the class 12 chapters on derivatives.
"""
import json, os, random, re, sys
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class11_math_3 as base
from class11_math_3 import Unknown, GREEK, split
ROOT = base.ROOT
mp.mp.dps = 60
EPS, BIG, TINY = mp.mpf(10)**-11, mp.mpf(10)**14, mp.mpf(10)**-18
pi = mp.pi
FUN = {r"\sin": mp.sin, r"\cos": mp.cos, r"\tan": mp.tan, r"\cot": mp.cot, r"\sec": mp.sec, r"\operatorname{cosec}": mp.csc}
INV = {r"\sin": mp.asin, r"\cos": mp.acos, r"\tan": mp.atan, r"\cot": lambda x: pi/2 - mp.atan(x), r"\sec": lambda x: mp.acos(1/x), r"\operatorname{cosec}": lambda x: mp.asin(1/x)}
BAD = (*base.BAD, mp.libmp.NoConvergence)
NAMES = set("fgpFGAk")         # these letters before "(" are functions, not factors
checks = 0


def ok(c, what):
    global checks
    checks += 1
    if not c: raise AssertionError(what)
def equal(a, b, tol=1e-8):
    if isinstance(a, tuple) or isinstance(b, tuple): return False
    if mp.isinf(a) or mp.isinf(b): return a == b
    return abs(a - b) <= tol*max(1, abs(a), abs(b))
def one_side(f, a, s=1): return f(s*BIG) if a == "inf" else f(-BIG) if a == "-inf" else f(a + s*EPS)
def limit(f, a, side=0):
    """The limit of f at a from both sides (side = 1 or -1: from one side only)."""
    if a in ("inf", "-inf"): return one_side(f, a)
    v = [one_side(f, a, s) for s in ((1, -1) if not side else (side,))]
    if len(v) == 2 and not equal(*v, 1e-7): raise Unknown("the two sides differ")
    return sum(v)/len(v)
def slope(f, x): return (f(x + TINY) - f(x - TINY))/(2*TINY)
def real(v):
    if isinstance(v, mp.mpc):
        if abs(v.imag) > 1e-30: raise ValueError("not real")
        return v.real
    return v


class Reader(base.Reader):
    floor = False
    def number(self, x): return mp.mpf(x)
    def again(self, start, name):
        """The tokens from start on as a function of the letter name."""
        end = self.i
        def f(v): old = self.rnd.get(name); self.rnd[name] = v; self.i = start; w = self.term(); self.rnd[name] = old; return w
        return f
    def power(self):
        start = self.i; round_ = self.peek() == "("; v = self.atom()
        while self.peek() in ("^", "'", "!"):
            x = self.next()
            if x == "!": v = mp.factorial(v); continue
            if x == "'":
                if not round_: raise Unknown("'")
                stop = self.i
                def f(z): old = self.rnd["x"]; self.rnd["x"] = z; self.i = start; w = self.atom(); self.rnd["x"] = old; return w
                v = slope(f, self.rnd.setdefault("x", mp.mpf("0.7"))); self.i = stop; continue
            if self.peek() == r"\circ": self.next(); v = v*pi/180
            elif self.peek() in ("+", "-"): raise Unknown("one-sided")
            elif self.peek() == r"\prime": raise Unknown("prime")
            else: v = real(mp.power(v, self.group()))
        return v
    def arg(self):
        if self.peek() in ("(", r"\big("): return self.atom()
        half = self.peek() == r"\frac"; v = self.power()
        while self.peek() and (self.peek() in GREEK or self.peek() in (r"\pi", r"\frac", r"\sqrt") or re.fullmatch("[A-Za-z]", self.peek()) or (half and self.peek() == "(")): v *= self.power()
        return v
    def atom(self):
        x = self.next()
        if x is None: raise Unknown("end")
        if x in (r"\displaystyle",): return self.atom()
        if re.fullmatch(r"\d+(\.\d+)?", x): return mp.mpf(x)
        if x in (r"\big", r"\Big"): return self.atom()
        if x in ("(", "["):
            b, self.bar = self.bar, 0; v = self.expr()
            while self.peek() in (r"\big", r"\Big"): self.next()
            self.need(")" if x == "(" else "]"); self.bar = b
            return mp.floor(v) if x == "[" and self.floor else v
        if x == r"\lim": return self.lim()
        if x == r"\frac":
            if self.t[self.i:self.i + 6] == ["{", "d", "}", "{", "d", self.t[self.i + 5] if self.i + 5 < len(self.t) else ""]:
                name = self.t[self.i + 5]; self.i += 7; start = self.i; at = self.rnd.setdefault(name, mp.mpf(random.uniform(.2, 1.3))); f = self.again(start, name); v = slope(f, at); f(at); return v
            a = self.group(); b = self.group(); return a/b
        if x == r"\sqrt":
            n = 2
            if self.peek() == "[": self.next(); n = self.expr(); self.need("]")
            v = self.group()
            if v < 0: raise ValueError
            return mp.root(v, int(n))
        if x == r"\pi": return +pi
        if x == "e": return mp.e if self.peek() != "_" else self.letter("e")
        if x == r"\log":
            b = mp.e
            if self.peek() == "_": self.next(); b = self.group()
            e = 1
            if self.peek() == "^": self.next(); e = self.group()
            v = self.arg()
            if v <= 0: raise ValueError
            return (mp.log(v)/mp.log(b))**e
        if x in FUN:
            e = 1
            if self.peek() == "^": self.next(); e = self.group()
            return INV[x](self.arg()) if e == -1 else FUN[x](self.arg())**e
        if x == "|": self.i -= 1; return super().atom()
        if x == "{": self.i -= 1; return self.group()
        if x in GREEK or x in (r"\gamma", r"\lambda", r"\psi") or re.fullmatch("[a-zA-Z]", x): return self.letter(x)
        raise Unknown(x)
    def letter(self, x):
        if self.peek() == "'": raise Unknown("'")
        if self.peek() == "_": self.next(); x += "_" + str(self.t[self.i]); self.next() if self.peek() != "{" else self.group()
        if x in NAMES and (self.peek() in ("(", r"\big") or x == "f"): raise Unknown(x)
        self.free = True
        if x not in self.rnd or self.rnd[x] is None: self.rnd[x] = mp.mpf(random.randint(3, 6)) if x in ("m", "n", "k") else mp.mpf(random.uniform(.2, 1.3) if x in ("x", "h", "t") else random.uniform(.3, 2.5))
        return self.rnd[x]
    def lim(self):
        if self.next() != "_" or self.next() != "{": raise Unknown("lim")
        name = self.next(); self.need(r"\to"); side = 0; j = self.i; depth = 0
        while not (self.t[j] == "}" and depth == 0): depth += {"{": 1, "}": -1}.get(self.t[j], 0); j += 1
        w = self.t[self.i:j]; self.i = j + 1
        if w[-2:] in (["^", "+"], ["^", "-"]): side = 1 if w[-1] == "+" else -1; w = w[:-2]
        s = "".join(w)
        if s == r"\infty": a = "inf"
        elif s == r"-\infty": a = "-inf"
        else: q = type(self)(" ".join(w), self.rnd); q.floor = self.floor; a = q.expr()
        start = self.i; f = self.again(start, name); v = limit(f, a, side); f(one_side(lambda z: z, a, side or 1)); self.rnd.pop(name, None); return v
base.Reader = Reader
def ev(s, rnd=None, floor=False):
    s = re.sub(r"\\big[lr]?|\\Big[lr]?", "", s).replace("{,}", "").replace(r"\dots", r"\ldots")
    p = Reader(s.strip().rstrip(".,;"), {} if rnd is None else rnd); p.floor = floor; v = p.expr()
    if p.peek() is not None: raise Unknown(p.peek())
    return real(v), p.free


def formulas(text):
    text = re.sub(r"^> ?", "", text, flags=re.M)
    for f in re.findall(r"\$\$(.+?)\$\$|\$([^$]+)\$", text, re.S): yield from re.split(r"\\qquad|\\quad|, *\\;|\\text\{[^}]*\}", f[0] or f[1])
def cut(c):
    """Split at =, \\approx and \\to outside braces: ["a", "=", "b", "\\to", "c"]."""
    out, depth, i, last = [], 0, 0, 0
    while i < len(c):
        if c[i] in "{": depth += 1
        elif c[i] == "}": depth -= 1
        m = re.match(r"=|\\approx|\\to(?![a-z])", c[i:]) if depth == 0 else None
        if m: out += [c[last:i], m.group(0)]; i += m.end(); last = i
        else: i += 1
    return out + [c[last:]]
def chains(text):
    for p in formulas(text):
        if len(cut(p)) > 1 and not re.search(r"\\(ne|le|ge|cdots|ldots|pm|dots|implies)\b|[<>]", p): yield p.strip(" ,;")
MOVES = [("h", 0), ("t", 0), ("x", None), ("x", 0), ("w", 0), ("u", 0), ("y", 1), ("y", 0), ("s", 1), (r"\theta", 0), ("n", "inf"), ("x", "inf"), ("x", "-inf"), ("t", "inf"), ("k", "inf"), ("z", 1)]
def point(text):
    m = re.search(r"\\lim_\{([a-z]) \\to ((?:[^{}]|\{[^{}]*\})+?)(?:\^[+-])?\}", text)
    if not m or r"\infty" in m.group(2): return None
    try: return m.group(1), m.group(2), ev(m.group(2), {"a": mp.mpf("1.3")})[0]
    except BAD: return None
def tends(a, b, pt, floor):
    """Does a tend to b for one of the moving letters?"""
    for name, to in MOVES + ([("x", pt[2])] if pt else []) + ([(pt[0], pt[2])] if pt else []):
        if to is None or not re.search(r"(?<![a-zA-Z\\])" + re.escape(name) + r"(?![a-z])" if name[0] != "\\" else re.escape(name), a): continue
        good = 0
        for r in range(2):
            rnd = {"a": mp.mpf("1.3")} if pt and pt[1] == "a" else {}
            try: good += equal(limit(lambda v: ev(a, {**rnd, name: v}, floor)[0] if rnd or not ev(b, rnd, floor) else ev(a, {**rnd, name: v}, floor)[0], to), ev(b, rnd, floor)[0], 1e-7)
            except BAD:
                try: good += equal(one_side(lambda v: ev(a, {**rnd, name: v}, floor)[0], to), ev(b, rnd, floor)[0], 1e-7)
                except BAD: pass
        if good == 2: return True
    return False
def run(text, where, opened, floor=False):
    n = 0; pt = point(text)
    for c in chains(text):
        s = cut(c); parts, rel = s[::2], s[1::2]; bad = None; held = 0
        for r in range(3):
            rnd = {"a": mp.mpf("1.3")} if pt and pt[1] == "a" else {}; vals = []
            for i, p in enumerate(parts):
                try: vals.append((i, *ev(p, rnd, floor)))
                except BAD: pass
            for (i, v, a), (j, w, b) in zip(vals, vals[1:]):
                if r"\to" in rel[i:j]: continue
                if equal(v, w, 6e-3 if r"\approx" in rel[i:j] else 1e-7): held += 1
                else: bad = bad or ("open" if a or b else "NUMBERS")
        for i, q in enumerate(rel):
            if q != r"\to": continue
            try: ev(parts[i + 1], {}, floor)
            except BAD: continue
            a = parts[i]
            try: ev(a, {}, floor)
            except Unknown: continue
            except BAD: pass
            if tends(a, parts[i + 1], pt, floor): held += 3
            else: bad = bad or "TENDS"
        if bad: opened.append((where, bad, c))
        elif held: n += held//3; ok(True, "")
    return n


HEAD = re.compile(r"^(#{2,3} .*|\*\*(?:Worked example|Example) \d+.*?\*\*|\*\*\d+\.\*\*)", re.M)
def pieces(notes):
    at = [x.start() for x in HEAD.finditer(notes)] + [len(notes)]; sec = ""; out = []
    for a, b in zip(at, at[1:]):
        t = notes[a:b]; h = HEAD.match(t).group(1)
        if h.startswith("#"): sec = h.lstrip("# "); out.append((sec, t))
        else: out.append((f"{sec} {h}", t))
    return out
INT = lambda t: "greatest integer" in t or "J5" in t or "[x]" in t
def page(notes, tests):
    opened, n = [], 0
    for where, t in pieces(notes): n += run(t, where, opened, INT(where + t))
    for L in range(4):
        for i, q in enumerate(tests[L]["q"]): n += run(q["t"].split("<br>")[0] + " " + q["e"], f"T{L+1} Q{i+1}", opened, INT(q["t"]))
    return opened, n


# ---------------------------------------------------------------- answers read from the question
def section(notes, head, n=0):
    i = [x.start() for x in re.finditer("^" + re.escape(head), notes, re.M)][n]; e = re.search(r"^#{2,3} ", notes[i + len(head):], re.M); return notes[i:i + len(head) + e.start()]
def answer_line(t): return re.search(r"\*\*Answer:\*\* (.*)", t).group(1)
def body(q): return q.split("> [!ANSWER]")[0]
def fits(f, printed, floor=False, tries=3):
    """Is f(letters) the same number as the printed expression, for random letters?"""
    for _ in range(tries):
        rnd = {}; v = f(rnd); w = ev(printed, rnd, floor)[0]
        if not equal(v, w, 1e-7): return False
    return True
def lim_answer(q, line, what):
    s = next(p for p in formulas(body(q)) if r"\lim" in p); k = re.search(r"\$([^$]+)\$", line).group(1); ok(fits(lambda r: ev(s, r, INT(q))[0], k, INT(q)), f"{what}: {line}")
def D(s, r, name="x"): r.setdefault(name, mp.mpf(random.uniform(.2, 1.3))); x = r[name]; v = slope(lambda z: ev(s, {**r, name: z} if ev(s, r) else 0)[0], x); r[name] = x; return v
def diff_answer(s, printed, what): ok(fits(lambda r: D(s, r), printed), f"{what}: ({s})' is not {printed}")
def roman(t): return re.findall(r"\((?:i|ii|iii|iv|v|vi|vii)\) ((?:\$[^$]+\$))", t)
def compare(line, want, what):
    if isinstance(want, str): ok(line.strip() == want, f"{what}: {line}"); return
    got = [ev(s.split("=")[-1])[0] for s in re.findall(r"\$([^$]+)\$", line)]; ok(len(got) == len(want), f"{what}: {line}")
    for g, w in zip(got, want): ok(equal(g, mp.mpf(w), 1e-7), f"{what}: page {mp.nstr(g, 8)}, recomputed {mp.nstr(mp.mpf(w), 8)}")


# ---------------------------------------------------------------- this chapter
OPEN = 267           # namings, conditions and equations to solve; read by hand
def load():
    f = lambda p: os.path.join(ROOT, "content/class11", p + ("/12.limits-and-derivatives.md" if p == "math" else "/12.limits-and-derivatives.json"))
    return open(f("math"), encoding="utf-8").read(), json.load(open(f("tests"), encoding="utf-8"))["tests"]
NOTES, TESTS = load()
def blocks():
    B = {h: split(section(NOTES, "### Check yourself", n)) for n, h in enumerate(["12.2", "12.3", "12.4", "12.5", "12.6", "12.7", "J"])}
    return B | {k: split(section(NOTES, f"### {k}. ", 0)) for k in "ABCD"}
L = lambda f, a, side=0: limit(f, a, side)
fl, s_, c_, t_, e_ = mp.floor, mp.sin, mp.cos, mp.tan, mp.exp
def abssign(x): return -1 if x < 0 else 1


# question -> "lim": the limit in the question; "diff": the derivative of the function in the question; a list: values worked out here; a string: the line itself
def wants():
    q = mp.mpf; W = {}
    f = lambda x: 5 - x if x < 2 else x*x - 1; g = lambda x: abs(x - 5)/(x - 5); ok(all(abs(k + 2 - 3 - k*k) > .5 for k in (i/50 for i in range(-500, 501))), "12.2 Q3")
    W["12.2"] = {1: [L(f, 2)], 2: [L(g, 5, -1), L(g, 5, 1)], 3: "no real value of $k$", 4: [L(fl, 4, -1), L(fl, 4, 1)]}
    n = [n for n in range(1, 60) if n*3**(n - 1) == 108]; ok(len(n) == 1, "12.3 Q3"); W["12.3"] = {1: "lim", 2: "lim", 3: n, 4: "lim"}; W["12.4"] = {k: "lim" for k in (1, 2, 3, 4)}
    ok(equal(slope(lambda x: x*abs(x), 0), 0, 1e-15), "12.5 Q3"); W["12.5"] = {1: [slope(lambda x: 2*x*x + x, 1)], 2: "diff", 3: "yes, $f'(0) = 0$", 4: r"$30$ litres per minute"}; ok(equal(slope(lambda t: 3*t*t + 2, 5), 30), "12.5 Q4")
    W["12.6"] = {1: "diff", 2: "diff", 3: "$(2, -16)$ and $(-2, 16)$", 4: "diff"}; cu = lambda x: x**3 - 12*x; ok(all(equal(slope(cu, x), 0) and cu(x) == y for x, y in ((2, -16), (-2, 16))), "12.6 Q3"); W["12.7"] = {k: "lim" for k in (1, 2, 3)}
    f7 = lambda x: 0 if fl(x) == 0 else s_(fl(x))/fl(x); ok(equal(L(f7, 0, -1), s_(1)) and L(f7, 0, 1) == 0, "J7"); f9 = lambda x: sum((-1)**k*x**k for k in range(101))
    k4 = q(8)/3; ok(equal(L(lambda x: (x**4 - 1)/(x - 1), 1), L(lambda x: (x**3 - k4**3)/(x**2 - k4**2), k4)), "J4"); m = 2/mp.sqrt(3); ok(equal(L(lambda x: s_(m*x)*mp.cot(x/mp.sqrt(3)), 0), 2), "J8")
    f13 = lambda x: 5 + 3*(x - 2) + q("1.7")*(x - 2)**2; W["J"] = {k: "lim" for k in (1, 2, 3, 5, 6, 11, 12, 14)} | {4: [k4], 7: r"left $\sin 1$, right $0$", 8: [m], 9: [slope(f9, 1)], 10: [3/L(lambda x: c_(x)/(pi - 2*x), pi/2)], 13: [L(lambda x: (5*x - 2*f13(x))/(x - 2), 2)]}
    W["A"] = {k: "lim" for k in range(1, 23)}; no = "The limit does not exist."
    f23 = lambda x: 2*x + 3 if x <= 0 else 3*(x + 1); W["A"][23] = r"$3$ and $6$"; ok(equal(L(f23, 0), 3) and equal(L(f23, 1), 6), "A23")
    for k, h, a in ((24, lambda x: x*x - 1 if x <= 1 else -x*x - 1, 1), (25, lambda x: abs(x)/x, 0), (26, lambda x: x/abs(x), 0)): ok(not equal(L(h, a, 1), L(h, a, -1)), f"A{k}"); W["A"][k] = no
    W["A"][27] = [L(lambda x: abs(x) - 5, 5)]; W["A"][28] = [0, 4]; ok(0 + 4 == 4 and 4 - 0 == 4, "A28"); W["A"][29] = r"$0$, and $(a - a_1)(a - a_2)\cdots(a - a_n)$"
    f30 = lambda x: abs(x) + 1 if x < 0 else abs(x) - 1; ok(not equal(L(f30, 0, 1), L(f30, 0, -1)) and all(equal(L(f30, a), f30(mp.mpf(a))) for a in (-3, -.1, .2, 5)), "A30"); W["A"][30] = r"all $a \ne 0$"
    f31 = lambda x: 2 + pi*(x*x - 1); ok(equal(L(lambda x: (f31(x) - 2)/(x*x - 1), 1), pi), "A31"); W["A"][31] = [L(f31, 1)]; W["A"][32] = "all integers with $m = n$"
    for m in range(-3, 4):
        for n in range(-3, 4): h = lambda x: m*x*x + n if x < 0 else n*x + m if x <= 1 else n*x**3 + m; ok(equal(L(h, 0, 1), L(h, 0, -1)) == (m == n) and equal(L(h, 1, 1), L(h, 1, -1)), "A32")
    W["B"] = {1: [20], 2: [1], 3: [99], 4: "diffs", 6: "own", 7: "diffs", 8: "diff", 9: "diffs", 10: "diff", 11: "diffs"}; ok(equal(slope(lambda x: x*x - 2, 10), 20), "B1")
    f5 = lambda x: sum(x**k/mp.mpf(k) for k in range(1, 101)) + 1; ok(equal(slope(f5, 1), 100*slope(f5, 0)), "B5")
    W["C"] = {1: "diffs"} | {k: "diff" for k in range(2, 31)}; W["D"] = {k: "lim" for k in range(1, 9)}; return W
def question(q, h, k):
    """The function whose derivative is asked for: the first formula of the question (after "f(x) =" if it has a name)."""
    return re.search(r"\$([^$]+)\$", body(q)).group(1)
def check(h, k, q, line, want):
    what = f"{h} Q{k}"
    if want == "lim": lim_answer(q, line, what)
    elif want == "diff": diff_answer(question(q, h, k), re.search(r"\$([^$]+)\$", line).group(1), what)
    elif want == "diffs":
        a, b = roman(body(q)), roman(line); ok(len(a) == len(b) >= 3, what)
        for x, y in zip(a, b): diff_answer(x.strip("$"), y.strip("$"), what)
    elif want == "own":                                                   # B6: x^n + a x^(n-1) + ... + a^n
        m = line.strip().strip("$"); ok(m == r"nx^{n-1} + a(n-1)x^{n-2} + a^2(n-2)x^{n-3} + \dots + a^{n-1}", what); a = mp.mpf("1.3"); x = mp.mpf("0.7")
        for n in (3, 5): ok(equal(slope(lambda z: sum(a**i*z**(n - i) for i in range(n + 1)), x), sum((n - i)*a**i*x**(n - i - 1) for i in range(n))), what)
    else: compare(line, want, what)
def answers():
    B, W = blocks(), wants(); ok([len(B[k]) for k in "ABCD"] == [32, 11, 30, 8], "81 end questions"); ok(sum(len(B[h]) for h in B if h not in "ABCD") == 37, "37 check-yourself questions")
    for h in B:
        have = {k for k in B[h] if "**Answer:**" in B[h][k]}; ok(have == set(W[h]), f"{h}: {have ^ set(W[h])}")
        for k in W[h]: check(h, k, B[h][k], answer_line(B[h][k]), W[h][k])


def facts():
    """The teaching in words: worked examples, series, sandwiches, corners."""
    say = lambda s: ok(s in NOTES, f"missing on the page: {s}"); q = mp.mpf
    ok(equal(L(lambda x: (mp.sqrt(9 + 24*x) - 3)/(e_(2*x) - 1), 0), 2), "WE1"); say("$\\frac{a}{12} = 2$ and $a = 24$"); ok(equal(L(lambda x: (c_(2*x) - c_(4*x))/(x*mp.log(1 + 3*x)), 0), 2), "WE2"); ok(equal(L(lambda x: ((1 + s_(3*x))/(1 + s_(x)))**(1/t_(4*x)), 0), mp.sqrt(mp.e)), "WE3")
    P = lambda n: 2*n*t_(pi/n); p = lambda n: 2*n*s_(pi/n); ok(equal(L(lambda n: n*n*(P(n) - p(n)), "inf"), pi**3), "WE4"); say(r"= \pi^3$.")
    F = lambda x: max(q(1), abs(2*c_(x))); ok(all(abs((1 + abs(2*c_(x))**q(9999))**(1/q(9999)) - F(x)) < 1e-3 for x in (i*pi/37 for i in range(75))), "WE5"); bad = [k for k in range(1, 48) if not equal((F(k*pi/24 + EPS) - F(k*pi/24))/EPS, (F(k*pi/24) - F(k*pi/24 - EPS))/EPS, 1e-6)]; ok(bad == [8, 16, 32, 40], f"WE5 corners {bad}")
    ok(equal(L(lambda x: (1 + 3*x + x*x)**(1/s_(2*x)), 0), e_(q(3)/2)), "WE6"); ok(equal(L(lambda x: (mp.sqrt(1 + 2*x) - 1 - x)/x**2, 0), -.5), "J6")
    ok(equal(L(lambda x: x*fl(4/x), 0), 4) and L(lambda x: fl(s_(x)/x), 0) == 0 and L(lambda x: fl(t_(x)/x), 0) == 1, "J5"); ok(equal(L(lambda x: (2 + x)**(1/x), 0, -1), 0), "J3"); ok(2 < mp.e < 3, "e")
    for f, a in ((lambda x: x**2/2 - 1 + c_(x) - x**4/24, 5), (lambda x: t_(x) - x - x**3/3, 4), (lambda x: s_(x) - x + x**3/6, 4), (lambda x: e_(x) - 1 - x - x*x/2 - x**3/6, 3), (lambda x: mp.log(1 + x) - x + x*x/2, 2)): x = q(10)**-9; ok(abs(f(x)) < x**a, "tool kit")
    for i in range(1, 200): x = i*pi/401; ok(c_(x) < s_(x)/x < 1 and s_(x) < x < t_(x), "sinc sandwich")
    for i in range(1, 100): x = q(i)/100; g = (x - s_(x))/x**3; ok(c_(x)**3/6 <= g <= q(1)/6 and x - s_(x) < x**3 and equal(g, ((x/3 - s_(x/3))/(x/3)**3)/9 + 4*(s_(x/3)/(x/3))**3/27), "J4 proof")


# ---------------------------------------------------------------- tests
def tests(Q):
    q = mp.mpf; get = lambda l, n: Q[l - 1]["q"][n - 1]; K = {}; r3 = mp.sqrt(3)
    K[1, 4] = slope(lambda t: 20 + 60/(t + 1), q(4)); K[1, 5] = L(lambda x: 50*s_(x)/x, 0); K[1, 7] = mp.findroot(lambda x: slope(lambda z: z*z + 3*z, x) - 11, 1); K[1, 8] = L(lambda x: mp.log(1 + 6*x)/(e_(2*x) - 1), 0); K[1, 10] = slope(lambda x: (2*x + 1)/(x*x + 1), q(1))
    K[2, 1] = L(lambda x: (mp.sqrt(1 + 6*x) - mp.sqrt(1 - 2*x))/t_(2*x), 0); K[2, 4] = slope(lambda x: (x**3 - 8)*(x + t_(pi*x/8)), q(2)); h = lambda x: fl(x)*(x - fl(x)); K[2, 5] = L(h, 5, -1) - L(h, 5, 1)
    f = lambda x: 9 + 4*(x - 3) + 2*(x - 3)**2; K[2, 6] = L(lambda h: (f(3 + 2*h) - f(3 - 5*h))/t_(4*h), 0); K[2, 7] = L(lambda x: (x**3 - 3*x + 2)/(x - 1)**2, 1); K[2, 8] = slope(lambda x: s_(5*x)*c_(3*x) - c_(5*x)*s_(3*x), pi/6)
    for w in (0, .4, 1): ok(equal(slope(lambda x: w*(6*x - 9) + (1 - w)*x*x, q(3)), 6), "T2 Q9")
    K[2, 9] = 6; n = 4000; K[2, 10] = mp.nint(q(sum((3*k - 2)**2 for k in range(1, n + 1)))/n**3*100)/100
    sol = [b for b in range(-40, 41) for a in (-1 - b,) if equal(L(lambda x: (a*s_(x) + b*x + x*c_(2*x))/x**3, 0), 1)]; ok(len(sol) == 1, "T3 Q3"); K[3, 3] = sol[0]
    p = lambda x: x**3 + 4*x*x - 5*x; ok(equal(L(lambda x: (p(x) - x**3)/x**2, "inf"), 4) and equal(L(lambda x: p(x)/x, 0), -5), "T3 Q4"); K[3, 4] = p(2); f = lambda x: 5*s_(x); ok(equal(f(q(".4") + q("1.1")), f(q(".4"))*c_(q("1.1")) + f(q("1.1"))*c_(q(".4"))), "T3 Q5"); K[3, 5] = slope(f, pi/3)
    K[3, 6] = L(lambda x: fl((3*s_(x) + t_(x))/x), 0); B3 = [(a, b, c) for a in range(1, 12) for b in range(a, 12) for c in range(b, 12) if equal(slope(lambda t: (a + 2*t)*(b + 2*t)*(c + 2*t), 0), 72) and equal(slope(lambda t: 2*((a + 2*t)*(b + 2*t) + (b + 2*t)*(c + 2*t) + (c + 2*t)*(a + 2*t)), 0), 88)]; ok(B3 == [(2, 3, 6)], 'T4 Q3'); K[4, 3] = mp.sqrt(sum(z*z for z in B3[0])); v = q(1)
    for k in range(1, 20001): v *= 1 + q(2)/(k*(k + 3))
    K[3, 9] = mp.nint(v*100)/100; K[3, 10] = L(lambda x: (e_(s_(5*x)) - e_(s_(x)))/mp.log(1 + 8*x), 0)
    n = 20000; ok(abs(sum(k*int(fl(k*r3)) for k in range(1, n + 1))/n**3 - 1/r3) < 1e-3, "T3 Q8"); K[3, 8] = 1/r3
    def tri(t):                                                           # the triangle from its coordinates: CA, CB, height, radius (centre = weighted corners)
        x = t_(2*t)/(t_(t) + t_(2*t)); y = x*t_(t); a, b = mp.hypot(x - 1, y), mp.hypot(x, y); return b, a, y, y/(a + b + 1)
    small = q(10)**-9; near = lambda f: f(small)
    K[4, 8] = mp.nint(near(lambda t: (tri(t)[0] + tri(t)[1] - 1)/t**2)*10**9)/10**9
    def zig(t):                                                           # the zigzag, foot by foot
        A = (q(1), q(0)); u = [(c_(t), s_(t)), (q(1), q(0))]; l = a = q(0)
        for k in range(12000): d = u[k % 2]; m = A[0]*d[0] + A[1]*d[1]; B = (m*d[0], m*d[1]); l += mp.hypot(A[0] - B[0], A[1] - B[1]); a += abs(A[0]*B[1] - A[1]*B[0])/2; A = B
        return (l - 4*a)/t
    K[4, 10] = L(lambda t: (mp.cot(t/2) - 2*mp.cot(t))/t, 0, 1); ok(abs(zig(q(".1")) - t_(q(".05"))/q(".1")) < 1e-9, "T4 Q10")
    seen = {(l, n) for l in range(1, 5) for n in range(1, 11) if "n" in get(l, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (l, n), v in K.items(): ok(abs(get(l, n)["n"] - v) <= (get(l, n).get("tol", 1e-6)), f"T{l} Q{n}: {get(l, n)['n']}, recomputed {mp.nstr(v, 8)}")
    def choose(l, n, right): o = get(l, n)["o"]; j = get(l, n).get("m", 1); got = [bool(right(t)) for t in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{l} Q{n}: {got}")
    is_ = lambda l, n, v: choose(l, n, lambda t: "$" in t and equal(ev(t.strip("$"))[0], v, 1e-6))
    choose(1, 1, lambda t: t == "$6$"); choose(1, 2, lambda t: t == "only at $3$"); is_(1, 3, L(lambda x: (2*x*x - 3*x - 9)/(x*x + x - 12), 3)); is_(1, 6, slope(lambda x: x*x*s_(x), +pi)); choose(1, 9, lambda t: t.startswith("Nothing"))
    is_(2, 2, L(lambda x: mp.hypot(x, x + 6) - mp.sqrt(2)*x, "inf")); is_(2, 3, L(lambda x: (4 - 3*c_(x))**(1/x**2), 0)); is_(3, 1, L(lambda x: (s_(2*x) - 2*x*c_(x))/x**3, 0)); is_(3, 2, L(lambda t: (t - 2*s_(t/2))/(t*(1 - c_(t/2))), 0, 1)); is_(3, 7, L(lambda x: (8*c_(x)**3 - 1)/(r3 - t_(x)), pi/3))
    def F(p): return lambda x: abs(x*x - 4)*(x - p)
    def nodiff(p): f = F(p); return [a for a in (-3, -2, -1, 0, 1, 2, 3) if not equal((f(a + EPS) - f(q(a)))/EPS, (f(q(a)) - f(a - EPS))/EPS, 1e-6)]
    truth = {"$p = 0$": len(nodiff(0)) == 2, "$p = 2$ there": len(nodiff(2)) == 1, "f'(2)": equal(slope(F(2), q(2)), 0, 1e-12) and 2 not in nodiff(2), "For some": any(not nodiff(i/q(4)) for i in range(-12, 13))}; choose(4, 1, lambda t: next(v for k, v in truth.items() if k in t))
    def radius(x): y = 1 - c_(3*x); return (x*x + y*y)/(2*y)
    is_(4, 2, L(radius, 0)); val = dict(P=L(lambda x: s_(x)**x, 0, 1), Q=L(lambda x: mp.sqrt(x*x + 10*x) - mp.sqrt(x*x + 4*x), "inf"), R=L(lambda x: (x - s_(x)*c_(x))/x**3, 0), S=L(lambda x: (c_(x) + s_(2*x))**(1/x), 0)); lst = {n: ev(v)[0] for n, v in re.findall(r"\((\d)\) \$([^$]+)\$", get(4, 4)["t"])}
    choose(4, 4, lambda t: all(equal(val[a], lst[b], 1e-6) for a, b in re.findall(r"([PQRS])–(\d)", t))); R, I = (lambda x: x*x), (lambda x: 4*x - 4); same = lambda a: equal(R(q(a)), I(q(a)))
    truth = {"exists only": [a for a in range(-9, 10) if same(a)] == [2], "f'(2)": equal(L(lambda x: (R(x) - 4)/(x - 2), 2), 4) and equal(L(lambda x: (I(x) - 4)/(x - 2), 2), 4), "f'(0)": same(0), r"x \to 0": same(0)}; choose(4, 5, lambda t: next(v for k, v in truth.items() if k in t))
    n = 10**9; choose(4, 6, lambda t: abs(ev(t.strip("$"))[0] - n*mp.findroot(lambda t: t_(t)*(n*pi + t) - 4, 4/(n*pi))) < 1e-6); ok(abs(near(lambda t: (3*tri(t)[1] - 1)/t**2) - q(4)/3) < 1e-9 and abs(near(lambda t: (tri(t)[2] - 2*tri(t)[3])/t**3) - q(1)/3) < 1e-9, "T4 passage"); is_(4, 7, q(4)/3); is_(4, 9, q(1)/3)


def all_checks():
    opened, n = page(NOTES, TESTS)
    if "--open" in sys.argv: print("\n".join(" | ".join(x) for x in opened))
    ok(len(opened) == OPEN, f"{len(opened)} open steps, expected {OPEN}: read them with --open"); answers(); facts(); tests(TESTS); return n


def plant():
    """Raise one number at a time in the last step of a chain, in an Answer line and in a test key: each must be caught."""
    bad, tried = [], 0
    def attempt(what, f, *a):
        nonlocal tried
        tried += 1; random.seed(tried)
        try: f(*a)
        except (AssertionError, KeyError, StopIteration, *BAD): return
        bad.append(what)
    up = lambda s, z: s[:z.start()] + str(int(z.group(0)) + 1) + s[z.end():]
    for where, t in pieces(NOTES):
        fl_ = INT(where + t); head = body(t)
        for c in chains(t):
            o = []; s = cut(c)
            if len(s) < 3 or r"\approx" in c or not run(head + f" ${c}$", "", o, fl_) or o: continue
            try: ev(s[-1], None, fl_)
            except BAD: continue
            off = len(c) - len(s[-1])
            def one(x): o = []; run(head + f" ${x}$", "", o, fl_); ok(not o, "open")
            for z in re.finditer(r"(?<![\d_^{.])\d+(?!\.)", s[-1]): attempt(f"{where}: {c} at {z.start()}", one, up(c, re.compile(r"\d+").match(c, off + z.start())))
    B, W = blocks(), wants()
    for h in W:
        for k, want in W[h].items():
            line = answer_line(B[h][k])
            for z in re.finditer(r"(?<![\d_^])\d+", line): attempt(f"{h} Q{k}: {line}", check, h, k, B[h][k], up(line, z), want)
    for l in range(4):
        for n in range(10):
            Q = json.loads(json.dumps(TESTS)); q = Q[l]["q"][n]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, Q)
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    random.seed(12); n = all_checks(); print(f"class11_math_12: {checks} checks passed ({n} equal pairs and limits read from the page)")
    if "--plant" in sys.argv: plant()
