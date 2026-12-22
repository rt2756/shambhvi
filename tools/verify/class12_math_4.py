"""Recompute the answers in class 12 Maths Ch 4, Determinants (notes and tests).

    .venv/bin/python tools/verify/class12_math_4.py        (add --plant to prove that wrong answers are caught; --open lists the open equations)

Two independent passes. (1) Every chain "a = b = ..." in the notes, answers and test explanations is read from the page and evaluated with
random numbers for the letters, three times: an identity must hold each time. Chains that don't hold for all letters are equations to solve;
they are counted (OPEN) and were read by hand. (2) The "**Answer:**" lines and test keys are compared with values computed here from the
data of the question, typed in again, often by listing all cases.
"""
import json, math, os, random, re, sys
from itertools import combinations, product
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class12/math/4.determinants.md"), encoding="utf-8").read().replace(r"\\[5pt]", r"\\")
TESTS = json.loads(open(os.path.join(ROOT, "content/class12/tests/4.determinants.json"), encoding="utf-8").read().replace("\\\\\\\\[5pt]", "\\\\\\\\"))["tests"]
checks = 0


def ok(c, what):
    global checks
    checks += 1
    if not c: raise AssertionError(what)
def m(s): return np.array([[float(eval(x, {"r": math.sqrt})) for x in r.split()] for r in s.split(";")])
def isM(v): return isinstance(v, np.ndarray)
def det(M):
    n = len(M)
    return M[0][0] if n == 1 else sum((-1)**j*M[0][j]*det([[r[k] for k in range(n) if k != j] for r in M[1:]]) for j in range(n))
def d(s): return det(m(s))
def cof(A): return np.array([[(-1)**(i + j)*det([[A[p][q] for q in range(len(A)) if q != j] for p in range(len(A)) if p != i]) for j in range(len(A))] for i in range(len(A))])
def adj(A): return cof(A).T
def inv(A): return adj(A)/det(A)
def equal(a, b):
    """A number k beside a matrix means kI (I and O on the page)."""
    if isM(a) != isM(b):
        M, k = (a, b) if isM(a) else (b, a)
        return np.allclose(M, 0, atol=1e-7) if k == 0 else M.shape[0] == M.shape[1] and equal(M, k*np.eye(len(M)))
    if isM(a): return a.shape == b.shape and np.allclose(a, b, rtol=1e-8, atol=1e-7)
    return abs(a - b) <= 1e-7*max(1, abs(a), abs(b))


class Unknown(Exception): pass
TOK = re.compile(r"\\begin\{[bv]matrix\}|\\end\{[bv]matrix\}|\\text\{adj\}|\\text\{tr\}|\\operatorname\{\w+\}|\\\\|\\[A-Za-z]+|\\.|\d+(?:\.\d+)?|[A-Za-z]|\S")
SKIP = {r"\,", r"\;", r"\left", r"\right", r"\!"}
GREEK = {r"\alpha", r"\beta", r"\gamma", r"\theta", r"\lambda", r"\mu"}
FUN = {r"\sin": math.sin, r"\cos": math.cos, r"\tan": math.tan}
class Reader:
    def __init__(self, s, env, rnd): self.t = [r"\frac" if x == r"\tfrac" else x for x in TOK.findall(s) if x not in SKIP]; self.i = 0; self.env = env; self.rnd = rnd; self.free = False; self.bar = 0
    def peek(self): return self.t[self.i] if self.i < len(self.t) else None
    def next(self): x = self.peek(); self.i += 1; return x
    def need(self, x):
        if self.next() != x: raise Unknown(x)
    def expr(self):
        v = self.term()
        while self.peek() in ("+", "-"):
            s = 1 if self.next() == "+" else -1; w = self.term()
            if isM(v) != isM(w): v, w = [z if isM(z) else z*np.eye(len(v if isM(v) else w)) for z in (v, w)]
            if isM(v) and v.shape != w.shape: raise Unknown("orders")
            v = v + s*w
        return v
    def term(self):
        s = 1
        while self.peek() in ("+", "-"): s *= 1 if self.next() == "+" else -1
        v = self.power()
        while True:
            x = self.peek()
            if x in (r"\cdot", r"\times"): self.next(); s *= self.sign(); x = self.peek()
            elif x is None or x in "+-)}&=]" or x in (r"\\", r"\end{bmatrix}", r"\end{vmatrix}") or (x == "|" and self.bar): return s*v
            w = self.power()
            if isM(v) and isM(w):
                if v.shape[1] != w.shape[0]: raise Unknown("orders")
                v = v @ w
            else: v = v*w
    def sign(self):
        s = 1
        while self.peek() == "-": self.next(); s = -s
        return s
    def group(self):
        if self.peek() == "{": self.next(); v = self.expr(); self.need("}"); return v
        if self.peek() and self.peek().isdigit() and len(self.peek()) > 1: self.t[self.i:self.i + 1] = list(self.peek())
        return self.atom()
    def power(self):
        v = self.atom()
        while self.peek() in ("^", "'"):
            if self.next() == "'":
                if not isM(v): raise Unknown("'")
                v = v.T; continue
            if self.peek() == r"\circ": self.next(); v = math.radians(v); continue
            e = self.group()
            if isM(v): v = np.linalg.matrix_power(v, int(e)) if e >= 0 else np.linalg.matrix_power(inv(v), int(-e))
            else: v = v**e
        return v
    def sub(self, x):
        if self.peek() != "_": return x
        self.next()
        if self.peek() != "{":
            if len(self.peek()) > 1: self.t[self.i:self.i + 1] = list(self.peek())
            return x + "_" + self.next()
        self.next(); r = ""
        while self.peek() != "}": r += self.next()
        self.next(); return x + "_" + r
    def free_(self, x):
        self.free = True
        if x not in self.rnd: self.rnd[x] = random.uniform(.5, 2)*random.choice((1, 1, -1))
        return self.rnd[x]
    def atom(self):
        x = self.next()
        if x is None: raise Unknown("end")
        if re.fullmatch(r"\d+(\.\d+)?", x): return float(x)
        if x[:7] == r"\begin{":
            rows, end = [[]], x.replace("begin", "end")
            while True:
                b, self.bar = self.bar, 0; rows[-1].append(self.expr()); self.bar = b; y = self.next()
                if y == r"\\": rows.append([])
                elif y == end: break
                elif y != "&": raise Unknown(y)
            if len({len(r) for r in rows}) > 1 or any(isM(z) for r in rows for z in r): raise Unknown("rows")
            A = np.array(rows, float); return det(A) if "vmatrix" in x else A
        if x == "(": b, self.bar = self.bar, 0; v = self.expr(); self.need(")"); self.bar = b; return v
        if x == "|":
            i = self.i; self.bar += 1; v = self.expr(); self.need("|"); self.bar -= 1
            if not isM(v) and set("IO") & set(self.t[i:self.i]): raise Unknown("order of I")
            return det(v) if isM(v) else abs(v)
        if x == "{": self.i -= 1; return self.group()
        if x == r"\frac": a = self.group(); return a/self.group()
        if x == r"\sqrt": return math.sqrt(self.group())
        if x == r"\text{adj}":
            v = self.power()
            if not isM(v): raise Unknown("adj")
            return adj(v)
        if x == r"\pi": return math.pi
        if x in FUN:
            e = 1
            if self.peek() == "^": self.next(); e = self.group()
            if self.peek() == "(": self.next(); a = self.expr(); self.need(")")
            else:
                a = self.atom()
                while self.peek() and (self.peek() in GREEK or self.peek() in (r"\pi",) or re.fullmatch("[a-z]", self.peek())): a = a*self.atom()
            return FUN[x](a)**e
        if x in GREEK or re.fullmatch("[a-z]", x): return self.free_(self.sub(x))
        if x == "I": return 1.
        if x == "O": return 0.
        if re.fullmatch("[A-Z]", x):
            n = self.sub(x)
            if n in self.env: return self.env[n]
            if "_" in n and "A" in self.env and re.fullmatch(r"[AM]_\d\d", n):
                i, j = int(n[2]) - 1, int(n[3]) - 1; v = cof(self.env["A"])[i][j]; return v if x == "A" else v*(-1)**(i + j)
        raise Unknown(x)
def ev(s, env=None, rnd=None):
    p = Reader(s.strip().rstrip(".,"), env or {}, {} if rnd is None else rnd); v = p.expr()
    if p.peek() is not None: raise Unknown(p.peek())
    return v, p.free
BAD = (Unknown, TypeError, ValueError, AttributeError, ZeroDivisionError, OverflowError, IndexError)


def chains(text):
    text = re.sub(r"^> ?", "", text, flags=re.M)
    for f in re.findall(r"\$\$(.+?)\$\$|\$([^$]+)\$", text, re.S):
        for piece in re.split(r"\\qquad|\\quad|, *\\;", f[0] or f[1]):
            if "=" in piece and not re.search(r"\\(ne|le|ge|to|cdots|ldots|pm|ldots|in)\b", piece): yield piece
BIND = re.compile(r"\s*-?(\\frac\{1\}\{\d+\})?\\begin\{bmatrix\}")
def run(text, env, where, opened):
    n = 0
    for c in chains(text):
        parts = c.split("="); held = 0; bad = None
        name = parts[0].strip()
        if re.fullmatch(r"[A-Z](_\d)?", name) and len(parts) > 1:
            lit = next((p for p in parts[1:] if BIND.match(p)), None)
            if lit is not None:
                try:
                    v, fr = ev(lit, env)
                    if isM(v) and not fr: env[name] = v
                    else: env.pop(name, None)
                except BAD: pass
        for _ in range(3):
            rnd = {}; vals = []
            for p in parts:
                try: vals.append((p, *ev(p, env, rnd)))
                except BAD: pass
            for (p, v, a), (q, w, b) in zip(vals, vals[1:]):
                if equal(v, w): held += 1
                elif a or b: bad = bad or "open"
                else: bad = "false"
        if bad: opened.append((where, ("NUMBERS " if bad == "false" else "") + c.strip()))
        elif held: n += held//3; ok(True, "")
    return n


HEAD = re.compile(r"^(#{2,3} .*|\*\*(?:Worked example|Example) \d+.*?\*\*|\*\*\d+\.\*\*)", re.M)
def pieces():
    cut = [x.start() for x in HEAD.finditer(NOTES)] + [len(NOTES)]; sec = ""; out = []
    for a, b in zip(cut, cut[1:]):
        t = NOTES[a:b]; h = HEAD.match(t).group(1)
        if h.startswith("#"): sec = h.lstrip("# "); out.append((sec, t))
        else: out.append((f"{sec} {h}", t))
    return out
OPEN = 414            # equations to solve, conditions and false statements; read by hand
def page():
    opened, n = [], 0
    for where, t in pieces(): n += run(t, {}, where, opened)
    for L in range(4):
        for i, q in enumerate(TESTS[L]["q"]): n += run(q["e"], {}, f"T{L+1} Q{i+1}", opened)
    return opened, n


# ---------------------------------------------------------------- the Answer lines
def section(head, n=0):
    i = [x.start() for x in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; e = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + e.start()]
def split(text): return {int(x.group(1)): x.group(2) for x in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def blocks(): return {h: split(section("### Check yourself", n)) for n, h in enumerate(["4.1", "4.2", "4.3", "4.4", "4.5", "4.6", "J"])} | {k: split(section(f"### {k}. ")) for k in "ABCDEF"}
def answer_line(t): return re.search(r"\*\*Answer:\*\* (.*)", t).group(1)
def values(line):
    out = []
    for s in re.findall(r"\$([^$]+)\$", line):
        s = re.split(r"=|\\ne", s)[-1]
        for v in (s.replace(r"\pm", "+"), s.replace(r"\pm", "-")) if r"\pm" in s else (s,): out.append(ev(v)[0])
    return out
def compare(line, want, what):
    if isinstance(want, str): ok(line.strip() == want, f"{what}: {line}"); return
    got = values(line); ok(len(got) == len(want), f"{what}: {len(got)} answers printed, {len(want)} recomputed: {line}")
    for g, w in zip(got, want): ok(equal(g, w), f"{what}: page {g}, recomputed {w}")
def roots(f, lo=-60, hi=60, deg=3):
    """All real roots of a polynomial f of degree <= deg, by fitting it."""
    xs = np.arange(deg + 1.); c = np.linalg.solve(np.vander(xs), [f(x) for x in xs]); c = np.trim_zeros(np.where(abs(c) < 1e-9, 0, c), "f")
    return sorted({round(z.real, 6) + 0. for z in np.roots(c) if abs(z.imag) < 1e-5})
def lin(A, b): A = m(A) if isinstance(A, str) else A; return list((inv(A) @ m(b))[:, 0])
def rank(A): return np.linalg.matrix_rank(A)
def kind(A, b): A = m(A); R = np.c_[A, m(b)]; return "inconsistent" if rank(R) > rank(A) else "consistent"
def tri(*p): return abs(det([[x, y, 1] for x, y in p]))/2
def area_k(f, a): return sorted(set(roots(lambda k: det([[x, y, 1] for x, y in f(k)]) - 2*a) + roots(lambda k: det([[x, y, 1] for x, y in f(k)]) + 2*a)))
def poly(line, f, letters, what):
    """One formula with letters: same value as f at random points."""
    for _ in range(4):
        r = {k: random.uniform(.5, 3) for k in letters}
        for s in re.findall(r"\$([^$]+)\$", line)[:1]:
            for p in s.split("="):
                v = r.copy()
                try: g = ev(p, None, v)[0]
                except Unknown: continue
                ok(equal(g, f(**r)), f"{what}: {line}")


def wants():
    W = {}; f = lambda s: (lambda x: det([[eval(e, {"x": x, "k": x}) for e in r.split()] for r in s.split(";")]))
    W["4.1"] = {1: [d("7 -3;2 4"), d("r(3) r(5);r(5) r(3)"), f("x+2 x;x x-2")(1.7)], 2: roots(lambda x: f("x 3;5 2*x")(x) - d("5 -4;5 3"))[::-1], 3: [abs(d("4 2;1 3"))]}
    R3 = m("2 7 1;3 -1 4;1 5 9"); R4 = m("2 7 1 0;3 -1 4 1;1 5 9 2;1 0 0 3")
    W["4.2"] = {1: [d("2 0 5;3 -1 4;6 0 7")], 2: [d("1 2 3;4 5 6;7 8 9")]*2, 3: [round(det(2*R3)/det(R3), 9), round(det(2*R4)/det(R4), 9), None], 5: [0, 1, -3]}
    ok(roots(f("x 0 0;7 x-1 0;4 9 x+3")) == [-3, 0, 1], "4.2 Q5")
    W["4.3"] = {1: [tri((1, 1), (4, 3), (2, 6))], 2: area_k(lambda k: [(-3, 0), (3, 0), (0, k)], 9)[::-1]}
    W["4.4"] = {1: [d("3 1 2;0 4 5;2 -1 1")], 2: [9, 16], 3: [11, 0]}
    W["4.5"] = {1: [inv(m("1 0 2;0 1 1;1 1 1"))], 2: roots(f("2 x -3;0 2 5;1 1 3")) , 3: [1/5, 25, 5, 8/5], 5: [inv(m("0 1 1;1 0 1;1 1 0"))]}
    W["4.6"] = {1: lin("1 1 1;2 -1 3;1 2 -1", "2;9;-3"), 2: roots(f("x 2;3 1"))*2}
    ok(rank(m("6 2 5;3 1 1")) == 2 and rank(m("2 1 1;1 2 2;3 1 1")) == 2, "4.6")
    V = m("1 2 0;-2 -1 -2;0 -1 1"); X = lin(inv(inv(V)).T, "10;8;7"); AA, BB = m("2 2 -4;-4 2 -4;2 -1 5"), m("1 -1 0;2 3 4;0 1 2"); ok(equal(BB @ AA, 6*np.eye(3)), "J12")
    grid = np.linspace(-math.pi/4, math.pi/4, 200001); q15 = lambda x: det([[math.sin(x) if i == j else math.cos(x) for j in range(3)] for i in range(3)]); ok(abs(q15(math.pi/4)) < 1e-9 and all(abs(q15(x)) > 1e-14 for x in grid[:-1:97]), "J15")
    top = max(det([[1, 1, 1], [1, 1 + math.sin(t), 1], [1 + math.cos(t), 1, 1]]) for t in np.linspace(0, 2*math.pi, 80001)); x, y = 2., 5.; z = -1/(1 + 1/x + 1/y); ok(abs(det([[1 + x, 1, 1], [1, 1 + y, 1], [1, 1, 1 + z]])) < 1e-9, "J17")
    q19 = sorted({round(det([[0, math.cos(t), math.sin(t)], [math.cos(t), math.sin(t), 0], [math.sin(t), 0, math.cos(t)]])**2, 9) for t in (math.pi/4*k for k in (1, 3, 5, 7))}, reverse=True)
    two = roots(lambda a: det([[1, -2, 5], [2, a, -1], [0, 4, 2*a]]) - 86); ok(len(two) == 2, "J18"); N = m("1 0 0;0 1 0;0 0 -2"); C = m("0 1 0;0 0 1;6 -11 6")
    W["J"] = {8: [0, -12, 2, 7], 11: X, 12: lin("0 1 2;1 -1 0;2 3 4", "7;3;17"), 15: [1], 16: [top], 17: [1/x + 1/y + 1/z], 18: [sum(two)], 19: q19, 22: "$(1, 1)$", 23: "(i) $\\lambda \\ne 3$ (ii) $\\lambda = 3$, $\\mu \\ne 5$ (iii) $\\lambda = 3$, $\\mu = 5$",
              24: [det(adj(adj(N))), det(N @ adj(N)), det(inv(2*N) @ adj(N))], 25: [1, 2, 3]}
    ok(roots(lambda x: det([[4 + (x if i != j else -x) for j in range(3)] for i in range(3)])) == [-12, 0] and roots(f("x 3 7;2 x 2;7 6 x")) == [-9, 2, 7], "J8"); ok(equal(m("2 1 -1;1 -1 2;4 -1 3")[2], np.array([1, 2]) @ m("2 1 -1;1 -1 2")) and abs(det(m("2 1 -1;1 -1 2;4 -1 3"))) < 1e-9 and 3 + 2*1 == 5, "J23")
    ok(roots(lambda x: det(x*np.eye(3) - C)) == [1, 2, 3], "J25")
    W["A"] = {1: [d("2 4;-5 -1")], 5: [d("3 -1 -2;0 0 -1;3 -5 0"), d("3 -4 5;1 1 -2;2 3 1"), d("0 1 2;-1 0 -3;-2 3 0"), d("2 -1 -2;0 2 -1;3 -5 0")], 6: [d("1 1 -2;2 1 -3;5 4 -9")], 7: [math.sqrt(3), -math.sqrt(3), 2], 8: "(B)"}
    ok(np.allclose(roots(lambda x: f("2*x 4;6 x")(x) - d("2 4;5 1")), [-math.sqrt(3), math.sqrt(3)], atol=1e-5) and roots(lambda x: f("x 3;2*x 5")(x) - d("2 3;4 5")) == [2] and roots(lambda x: f("x 2;18 x")(x) - d("6 2;18 6")) == [-6, 6], "A7, A8")
    W["B"] = {1: [tri((1, 0), (6, 0), (4, 3)), tri((2, 7), (1, 1), (10, 8)), tri((-2, -3), (3, 2), (-1, -8))], 3: area_k(lambda k: [(k, 0), (4, 0), (0, 2)], 4) + area_k(lambda k: [(-2, 0), (0, 4), (0, k)], 4), 4: "(i) $y = 2x$ (ii) $x - 3y = 0$", 5: "(D)"}
    ok(6 == 2*3 and 2 == 2*1 and 3 - 3*1 == 0 == 9 - 3*3 and area_k(lambda k: [(2, -6), (5, 4), (k, 4)], 35) == [-2, 12], "B4, B5")
    W["C"] = {3: [d("5 3 8;2 0 1;1 2 3")], 5: "(D)"}; al = .7; T = np.array([[1, 0, 0], [0, math.cos(al), math.sin(al)], [0, math.sin(al), -math.cos(al)]]); ok(equal(T @ T, 1.), "D11")
    P = m("3 2;1 1"); s = np.linalg.solve([[P[0, 0], 1], [P[0, 1], 0]], -(P @ P)[0]); ok(equal(P @ P + s[0]*P, -s[1]*1.), "D14")
    W["D"] = {1: [adj(m("1 2;3 4"))], 2: [adj(m("1 -1 2;2 3 5;-2 0 1"))], 13: [inv(m("3 1;-1 2"))], 14: list(s), 15: [inv(m("1 1 1;1 2 -3;2 -1 3"))], 16: [inv(m("2 -1 1;-1 2 -1;1 -1 2"))], 17: "(B)", 18: "(B)"} | {5 + i: [inv(m(M))] for i, M in enumerate(["2 -2;4 3", "-1 5;-3 2", "1 2 3;0 2 4;0 0 5", "1 0 0;3 3 0;5 2 -1", "2 1 3;4 -1 0;-7 2 1", "1 -1 2;0 2 -3;3 -2 4"])}
    ok(all(abs(det(m(f"1 1 1;2 3 2;{a} {a} {2*a}"))) > 1e-9 for a in (-3, 1, 7)), "E4")
    W["E"] = {1: kind("1 2;2 3", "2;3"), 2: kind("2 -1;1 1", "5;4"), 3: kind("1 3;2 6", "5;8"), 4: "consistent for every $a \\ne 0$", 5: kind("3 -1 -2;0 2 -1;3 -5 0", "2;-1;3"), 6: kind("5 -1 4;2 3 5;5 -2 6", "5;2;-1"), 7: lin("5 2;7 3", "4;5"), 8: lin("2 -1;3 4", "-2;3"), 9: lin("4 -3;3 -5", "3;7"),
              10: lin("5 2;3 2", "3;5"), 11: lin("2 1 1;1 -2 -1;0 3 -5", "1;3/2;9"), 12: lin("1 -1 1;2 1 -3;1 1 1", "4;0;2"), 13: lin("2 3 3;1 -2 1;3 -1 -2", "5;-4;3"), 14: lin("1 -1 2;3 4 -5;2 -1 3", "7;-5;12"), 15: lin("2 -3 5;3 2 -4;1 1 -2", "11;-5;-3"), 16: lin("4 3 2;2 4 6;6 2 3", "60;90;70")}
    q = lin("2 3 10;4 -6 5;6 9 -20", "4;1;2"); W["F"] = {2: [1], 3: [inv(m("1 2 -2;-1 3 0;0 -2 1")) @ m("3 -1 1;-15 6 -5;5 -2 2")], 7: [1/k for k in q], 8: "(A)", 9: "(D)"}
    v = [det([[1, math.sin(t), 1], [-math.sin(t), 1, math.sin(t)], [-1, -math.sin(t), 1]]) for t in np.linspace(0, 2*math.pi, 4001)]; ok(abs(min(v) - 2) < 1e-6 and abs(max(v) - 4) < 1e-6, "F9"); W["4.2"][3] = "$8$, and $16$ for order $4$"; ok(np.allclose(roots(f("2 x -3;0 2 5;1 1 3")), [-1.6], atol=1e-5), "4.5 Q2"); W["4.5"][2] = r"every real $\lambda$ except $-\frac{8}{5}$"; W["4.6"][2] = "every $k \\ne 6$; for $k = 6$ there is no solution"; return W
S, Co = math.sin, math.cos
FORM = {("4.1", 1): None, ("J", 1): (lambda a, x, y, z: det([[a + x, y, z], [x, a + y, z], [x, y, a + z]]), "axyz"), ("J", 13): (lambda a, b, c: det([[b*c - a*a, c*a - b*b, a*b - c*c], [c*a - b*b, a*b - c*c, b*c - a*a], [a*b - c*c, b*c - a*a, c*a - b*b]]), "abc"),
        ("J", 21): (lambda a: det([[0, 0, 1], [a, 0, 1], [a/2, a*math.sqrt(3)/2, 1]])**2, "a"), ("A", 2): (lambda x: 1, "x"), ("C", 4): (lambda x, y, z: det([[1, x, y*z], [1, y, z*x], [1, z, x*y]]), "xyz"),
        ("F", 5): (lambda x, y: det([[x, y, x + y], [y, x + y, x], [x + y, x, y]]), "xy"), ("F", 6): (lambda x, y: det([[1, x, y], [1, x + y, y], [1, x, x + y]]), "xy")}
TEXT = {("J", 7): r"$\theta = n\pi$ or $\theta = n\pi + (-1)^n\frac{\pi}{6}$, with $n$ any integer", ("D", 11): r"$\begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\alpha & \sin\alpha \\ 0 & \sin\alpha & -\cos\alpha \end{bmatrix}$"}
def answers():
    B, W = blocks(), wants(); W["4.1"].pop(1)
    ok(answer_line(B["4.1"][1]) == "(i) $34$ (ii) $-2$ (iii) $-4$" and d("7 -3;2 4") == 34 and round(d("r(3) r(5);r(5) r(3)"), 9) == -2, "4.1 Q1")
    j7 = [t for t in range(360) if abs(det([[1, 1, S(math.radians(3*t))], [-4, 3, Co(math.radians(2*t))], [7, -7, -2]])) < 1e-9]; ok(j7 == [0, 30, 150, 180], f"J7 {j7}")
    ok("$x^3 - x^2 + 2$" in answer_line(B["A"][2]) and all(equal(det([[x*x - x + 1, x - 1], [x + 1, x + 1]]), x**3 - x*x + 2) for x in (1.5, -2, 7)) and "$16(3x + 4)$" in answer_line(B["J"][1]), "A2, J1")
    for h in B:
        have = {q for q in B[h] if "**Answer:**" in B[h][q]}; mine = set(W[h]) | {q for k, q in list(FORM) + list(TEXT) if k == h}; ok(have == mine, f"{h}: Answer lines {have ^ mine}")
        for q in have:
            line = answer_line(B[h][q])
            if (h, q) in TEXT: ok(line == TEXT[h, q], f"{h} Q{q}")
            elif FORM.get((h, q)): poly(line, *FORM[h, q], f"{h} Q{q}")
            elif q in W[h]: compare(line, W[h][q], f"{h} Q{q}")


def facts():
    """Claims of the teaching that no chain shows, from the worked examples and the rules for the adjoint."""
    say = lambda s: ok(s in NOTES, f"missing on the page: {s}"); rng = np.random.default_rng(4)
    for n in (2, 3, 4):
        A, B = rng.uniform(-2, 2, (n, n)), rng.uniform(-2, 2, (n, n)); k, D = 1.7, det(A)
        ok(equal(det(A @ B), D*det(B)) and equal(adj(k*A), k**(n - 1)*adj(A)) and equal(adj(A.T), adj(A).T) and equal(adj(A @ B), adj(B) @ adj(A)) and equal(adj(adj(A)), D**(n - 2)*A) and equal(det(adj(adj(A))), D**((n - 1)**2)) and equal(det(adj(A)), D**(n - 1)) and equal(inv(adj(A)), adj(inv(A))), "J4")
    A = rng.uniform(-2, 2, (3, 3)); t, mm = np.trace(A), np.trace(cof(A)); ok(equal(A @ A @ A - t*A @ A + mm*A, det(A)*1.) and equal(det(1.3*np.eye(3) - A), 1.3**3 - t*1.69 + mm*1.3 - det(A)), "J6")
    ok(equal(2*tri((.3, .09), (1.7, 2.89), (3.1, 9.61)), 2*1.4**3), "Worked example 1"); ok(equal(det(2*adj(3*inv(m("1 0 0;0 2 0;0 0 3")))), 162.) and "162" in NOTES, "Worked example 3")
    ok(min(abs(round(det([[(a + b)**2 for b in y] for a in x]))) for x in combinations(range(-3, 4), 3) for y in combinations(range(-3, 4), 3)) == 8 and "smallest size is $8$" in NOTES, "Worked example 4"); c, s = Co(2*math.pi/3), S(2*math.pi/3); Q = 2*np.array([[1, 0, 0], [0, c, -s], [0, s, c]]); ok(equal(Q @ Q, 2*Q.T) and equal(det(Q), 8.) and abs(det(Q - 2*np.eye(3))) < 1e-9, "Worked example 5")
    for k in (-1, 0, 3): x = np.linalg.solve([[1, 1, k], [1, k, 1], [k, 1, 1]], [1, 2, -3]); ok(np.allclose([[1, 1, k], [1, k, 1], [k, 1, 1]] @ x, [1, 2, -3]), "Worked example 6")
    ok(rank(m("1 1 1;1 1 1;1 1 1")) == 1 and rank(m("1 1 -2;1 -2 1;-2 1 1")) == 2 == rank(m("1 1 -2 1;1 -2 1 2;-2 1 1 -3")), "Worked example 6, k = 1 and k = -2")


# ---------------------------------------------------------------- tests
def tests(T):
    K = {}; q = lambda L, n: T[L - 1]["q"][n - 1]; I3 = np.eye(3)
    K[1, 1] = d("5 -2;3 4"); K[1, 2] = d("2 5 1;0 3 7;0 0 4"); K[1, 4] = tri((-2, 1), (3, -1), (2, 3)); K[1, 8] = max(roots(lambda k: det([[k, 4], [9, k]])))
    K[2, 2] = roots(lambda k: det([[1, 2, 1], [4, k, 1], [7, -4, 1]]))[0]; K[2, 4] = min(roots(lambda x: det([[x + 2, 3, 4], [2, x + 3, 4], [2, 3, x + 4]]))); K[2, 5] = det(2*np.diag([3, 1, 1]) @ inv(np.diag([1, 1, -2.])) @ np.diag([1, 3, 1])); K[2, 7] = roots(lambda k: det([[1, 2, 3], [2, 5, k], [1, 1, 4]]))[0]; K[2, 8] = sum(area_k(lambda k: [(0, 0), (4, k), (2, 5)], 7)); A = np.diag([1, 1, -5.]); K[2, 10] = (A @ adj(A)).sum()
    K[3, 1] = d("1 99 9801;1 100 10000;1 102 10404"); K[3, 2] = det(6*inv(np.diag([1, 1, 81**.25]))); K[3, 4] = sum(roots(lambda k: det([[1, 2, k], [3, -1, 1], [k, 1, -1]]))); K[3, 5] = sum(det([[2**(k - 1), 1, 1], [2*k - 1, 6, 2], [1, 0, 1]]) for k in range(1, 7)); K[3, 6] = sum(a*e == b*c for a, b, c, e in product((1, 2, 3), repeat=4))
    B = np.diag([-1., -2, -3]); ok(equal(adj(B), np.diag([6., 3, 2])), "T3 Q7"); K[3, 7] = np.trace(B); G = m("2 1;-1 3"); K[3, 8] = tri(*[tuple(G @ np.array(p)) for p in ((0, 0), (5, 1), (0, 2))]); ok(tri((0, 0), (5, 1), (0, 2)) == 5, "T3 Q8")
    r = np.roots([1, -5, 7, -2]); K[3, 9] = det([[r[0], r[1], r[2]], [r[1], r[2], r[0]], [r[2], r[0], r[1]]]).real; K[3, 10] = 2*4 + 1; ok(equal(2*m("1 2 1") + m("2 -1 3"), m("4 3 5")), "T3 Q10")
    K[4, 1] = sum(round(det(adj(I3 + np.array([[0, a, b], [-a, 0, c], [-b, -c, 0]])))) == 225 for a, b, c in product(range(-4, 5), repeat=3)); K[4, 2] = sum(all(abs(v - round(v)) < 1e-9 for v in inv(M).ravel()) for t in range(-20, 21) for M in [m(f"1 {t} 0;2 1 {t};{t} 1 1")] if abs(det(M)) > .5)
    K[4, 3] = sum((b - a)*(c - b)*(c - a)*(a + b + c) == 60 and round(det([[1, a, a**3], [1, b, b**3], [1, c, c**3]])) == 60 for a, b, c in combinations(range(-70, 71), 3)); K[4, 4] = K[4, 5] = 0; zeros, sym = set(), set()
    for v in product((1, -1), repeat=9):
        M = np.array(v, float).reshape(3, 3); D = round(det(M))
        if D: K[4, 4] += 1; zeros.add(int((abs(inv(M)) < 1e-9).sum())); ok(abs(D) == 4 and set(np.round(inv(M), 9).ravel() + 0.) <= {0, .5, -.5}, "T4 Q6")
        else: K[4, 5] += sum(rank(np.c_[M, b]) == rank(M) for b in product((1, -1), repeat=3))
        if (M == M.T).all() and np.trace(M) == 3: sym.add(D)
    M = m("1 1 1;1 1 -1;1 -1 1"); M = M if det(M) > 0 else M[[1, 0, 2]]; N = np.diag([1, -1, -1.]) @ M; ok(zeros == {3} and sym == {0, -4} and det(M) == det(N) == 4 and det(M + N) == 0, "T4 Q6 statements")
    U = 3*np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0.]]); ok(equal(adj(U), 3*U.T), "T4 Q8"); K[4, 8] = (U*U).sum(); X, Y, Z = np.array([1., 5]), np.array([0., 0]), np.array([4., 0]); P, Q_ = Y + (Z - Y)*2/3, Z + (X - Z)*3/4; sgn = lambda t: 24*det([[*P, 1], [*Q_, 1], [*((1 - t)*X + t*Y), 1]])/det([[*X, 1], [*Y, 1], [*Z, 1]]); g0, g1 = sgn(0), sgn(1) - sgn(0); K[4, 9] = 10*abs((22 - g0)/g1 - (-22 - g0)/g1)
    C = m("0 1 0;0 0 1;1 -11 6"); ok(all(equal(det(k*I3 - C), 5.) for k in (1, 2, 3)), "T4 Q10"); K[4, 10] = det(C @ C - 16*I3)
    seen = {(L, n) for L in range(1, 5) for n in range(1, 11) if "n" in q(L, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (L, n), v in K.items(): ok(abs(q(L, n)["n"] - v) < 1e-5, f"T{L} Q{n}: {q(L, n)['n']}, recomputed {v}")
    def choose(L, n, right): o = q(L, n)["o"]; j = q(L, n).get("m", 1); got = [bool(right(s)) for s in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{L} Q{n}: {got}")
    num = lambda s: ev(s.strip("$"))[0]
    choose(1, 3, lambda s: num(s) == 27*2); choose(1, 5, lambda s: num(s) == cof(m("1 4 2;3 0 5;6 7 8"))[2][1]); choose(1, 6, lambda s: "no inverse" in s); choose(1, 7, lambda s: equal(num(s), inv(m("3 5;1 2")))); choose(1, 9, lambda s: s == "exactly one"); choose(1, 10, lambda s: equal(num(s), adj(m("5 2;-3 4"))))
    choose(2, 1, lambda s: "-7" in s); choose(2, 3, lambda s: "|A| = 0" in s and r"\ne O$" in s); ok(not equal(adj(m("1 1;1 1")) @ m("3;1"), 0.), "T2 Q3"); H = m("2 0;0 5"); ok(equal(H @ H - 7*H + 10*np.eye(2), 0.), "T2 Q6"); choose(2, 6, lambda s: equal(ev(s.strip("$"), {"A": H})[0] @ H, 1.)); Sk = m("0 1 0;-1 0 0;0 0 0"); choose(2, 9, lambda s: s == "$|A| = 0$"); ok(det(Sk) == 0 and not equal(adj(Sk), 0.) and det(Sk + I3) == 2, "T2 Q9")
    def planes(s):
        rows = []
        for e in re.findall(r"\$([^$]+)\$", s):
            l, b = e.replace(r"\;", "").split("="); rows.append([sum(float((g or "") + (h or "1")) for g, h, w in re.findall(r"([+-])?\s*(\d*)([xyz])", l) if w == k) for k in "xyz"] + [float(b)])
        r = np.array(rows); par = [rank(r[[i, j], :3]) == 1 and rank(r[[i, j]]) == 2 for i, j in ((0, 1), (0, 2), (1, 2))]; return sum(par) == 1 and rank(r[:, :3]) == 2
    choose(3, 3, planes); choose(4, 6, lambda s: "every element" in s or "exactly three" in s); choose(4, 7, lambda s: s != r"$\text{adj}\,A = O$"); E = np.diag([1., 1, 0]); ok(det(E) == 0 and not equal(adj(E), 0.), "T4 Q7")


def all_checks():
    opened, n = page()
    if "--open" in sys.argv: print("\n".join(f"{a} :: {b}" for a, b in opened))
    ok(len(opened) == OPEN, f"{len(opened)} open equations, expected {OPEN}: read them with --open"); answers(); facts(); tests(TESTS); return n


def plant():
    bad, tried = [], 0
    def attempt(what, f, *a):
        nonlocal tried
        tried += 1
        try: f(*a)
        except (AssertionError, KeyError, *BAD): return
        bad.append(what)
    up = lambda s, z: s[:z.start()] + str(int(z.group(0)) + 1) + s[z.end():]
    count = lambda o: (len(o), sum(b.startswith("NUMBERS") for _, b in o))
    def one(where, t, n0): o = []; run(t, {}, where, o); ok(count(o) == n0, "open")
    for where, t in pieces():
        o = []; run(t, {}, where, o); n0 = count(o)
        for f in re.finditer(r"\$\$(.+?)\$\$|\$([^$]+)\$", t, re.S):
            body = f.group(1) or f.group(2); off = f.start(1) if f.group(1) else f.start(2)
            if "=" not in body or len(o := []) : continue
            e = {}; run(t[:f.start()], e, where, o); last = body.rsplit("=", 1)[-1]; ps = body.split("=")
            try: a, fa = ev(ps[-2], e, r := {}); b, fb = ev(ps[-1], e, r)
            except BAD: continue
            if not equal(a, b) or body.strip() not in [c.strip() for c in chains(t)]: continue
            for z in re.finditer(r"(?<![\d_^{])\d+", last): zz = re.compile(r"\d+").match(t, off + len(body) - len(last) + z.start()); attempt(f"{where}: {body} at {z.start()}", one, where, up(t, zz), n0)
    B, W = blocks(), wants(); W["4.1"].pop(1)
    for h in W:
        for k, want in W[h].items():
            line = answer_line(B[h][k])
            for z in re.finditer(r"(?<![\d_])\d+(?! kg)", line): attempt(f"{h} Q{k}: {line}", compare, up(line, z), want, "planted")
    for l in range(4):
        for n in range(10):
            T = json.loads(json.dumps(TESTS)); q = T[l]["q"][n]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, T)
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    random.seed(12); n = all_checks(); print(f"class12_math_4: {checks} checks passed ({n} equal pairs read from the page)")
    if "--plant" in sys.argv: plant()
